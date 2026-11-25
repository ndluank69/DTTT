#!/usr/bin/env python3
"""05_KiemTraBien_v2.2.py - Kiem tra mo rong cho nguyen ly Rev 2.2 (bo sung cho 05_ChayMoPhong_v2.2.py).

  1. Ung suat linh kien (cong suat dien tro, ap tu, Vce/Ic/P transistor, ap nguoc diode)
     o truong hop xau nhat, so voi dinh muc trong BOM / datasheet.
  2. Tu hoa co bi phan cuc nguoc khi bat / tat nguon khong.
  3. Tai thuc te: loa co cam khang, ho tai, tai co tu -> on dinh (xung vuong).
  4. Cong suat 5 W o 20 Hz va 20 kHz.
  5. Gon nguon 100 Hz tu adapter -> u tren loa (O9).
  6. Sai so linh kien: RV1, RV2 con chinh toi V_M = 12,2 V va I_q = 25 mA khong.

Chay: python3 05_KiemTraBien_v2.2.py  (trong 05_MoPhong/File). Ket qua: ../KetQua/05_KiemTraBien_v2.2.json
"""
import importlib.util
import json
import math
import os
import re
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("chay", HERE / "05_ChayMoPhong_v2.2.py")
M = importlib.util.module_from_spec(spec)
spec.loader.exec_module(M)
plt = M.plt
KQ = HERE.parent / "KetQua"
VER = "v2.2"
RV1, RV2 = None, None
BODY = HERE / f"05_MachChinh_{VER}.cir"
LIB = HERE / "Models" / f"05_ThuVienModel_{VER}.lib"

# Dinh muc (BOM v2.1 + datasheet trong 00_TaiLieu/Datasheet)
RATING_R = {"R1": .25, "R2": .25, "R3": .25, "R4": .25, "R5": .25, "R6": .25, "R7": .25,
            "R8": .25, "R9": 2, "R10": 2, "R11": .5, "R12": .25, "R13": .25, "R14": .25,
            "R15": .25, "R16": .25, "R17": 1}
RATING_C = {"C1": 25, "C2": 35, "C3": 35, "C4": 35, "C5": 50, "C6": 100, "C7": 35}
ELECTRO = {"C1", "C2", "C3", "C4", "C7"}


def parse_body(text):
    """Danh sach phan tu 2 chan (R, C) tu than mach: ten -> (nut1, nut2, gia tri)."""
    el = {}
    for line in text.splitlines():
        if not line.strip() or line[0] in "*.":
            continue
        f = line.split()
        if f[0][0] in "RC" and not f[0].startswith(("RV", "RF", "RL", "RK")):
            el[f[0]] = (f[1], f[2], f[3])
    return el


def val(s):
    s = s.lower().replace("u", "e-6").replace("n", "e-9").replace("k", "e3")
    return float(s)


def write_deck(name, analysis, sources, rv1, rv2, body=BODY, lib=LIB, rl=8, temp=25, extra=""):
    txt = M.HEADER.format(title=name, ver=VER, rv1=rv1, rv2=rv2, vol=1.0, rl=rl, temp=temp)
    txt = txt.replace(f"05_MachChinh_{VER}.cir", body.name).replace(
        f"Models/05_ThuVienModel_{VER}.lib", f"Models/{lib.name}")
    fn = HERE / f"_tam_{name}.cir"
    fn.write_text(txt + sources.strip() + "\n" + extra + analysis + "\n.end\n")
    return fn.name


def main():
    os.chdir(HERE)
    ng = M.NgSpice()
    sol = json.loads((KQ / f"05_SoLieu_{VER}.json").read_text())
    rv1, rv2 = sol["trimmer"]["RV1"], sol["trimmer"]["RV2"]
    body_txt = BODY.read_text()
    els = parse_body(body_txt)
    out = {}

    # ------------------------------------------------ 1. Ung suat (25,2 V; tin hieu xau nhat)
    def stress(v, tmask):
        res = {"R": {}, "C": {}, "Q": {}, "D": {}}
        g = lambda n: np.zeros(tmask.sum()) if n == "0" else v[n.lower()][tmask]
        for n, (a, b, x) in els.items():
            dv = g(a) - g(b)
            if n[0] == "R":
                res["R"][n] = float(np.mean(dv ** 2) / val(x))
            else:
                res["C"][n] = (float(dv.max()), float(dv.min()))
        vcc, m = g("VCC"), g("M")
        i1 = (g("E1") - m) / 0.47
        i2 = (m - g("E2")) / 0.47
        res["Q"]["Q1"] = dict(Vce=float((vcc - g("E1")).max()), Ic=float(i1.max()),
                              P=float(np.mean((vcc - g("E1")) * np.clip(i1, 0, None))))
        res["Q"]["Q2"] = dict(Vce=float(g("E2").max()), Ic=float(i2.max()),
                              P=float(np.mean(g("E2") * np.clip(i2, 0, None))))
        ic3 = g("E3") / 22
        res["Q"]["Q3"] = dict(Vce=float((g("B2") - g("E3")).max()), Ic=float(ic3.max()),
                              P=float(np.mean((g("B2") - g("E3")) * ic3)))
        res["Q"]["Q4"] = dict(Vce=float((g("B1") - g("B2")).max()), Ic=float(ic3.max()),
                              P=float(np.mean((g("B1") - g("B2")) * ic3)))
        ik = (vcc - g("N_RC")) / 1600
        res["Q"]["Q6"] = dict(Vce=float(g("N_RC").max()), Ic=float(ik.max()),
                              P=float(np.mean(g("N_RC") * ik)))
        res["D"]["D4_Ia"] = float((-v["vadp#branch"][tmask]).mean())
        res["D"]["D5_P"] = float(np.mean((g("T") - g("N_Q5B")) * ((g("S") - g("T")) / 68e3)))
        res["D"]["D1_Vr"] = float((g("S") - g("N_F1")).max())
        res["D"]["D2_Vr"] = float((g("S") - g("T")).max())
        res["D"]["D3_Vr"] = float((vcc - g("N_RC")).max())
        return res

    cases = {
        "TinhHieuMax_1Vrms_25V2": (25.2, 1.0, 1e3),
        "Xen_1Vrms_20kHz_25V2": (25.2, 1.0, 20e3),
    }
    out["ungsuat"] = {}
    for name, (vcc, vin, f) in cases.items():
        pk = vin * math.sqrt(2)
        tstop = 60e-3
        fn = write_deck(name, f".tran {min(1e-6, 1/f/200):.3g} {tstop} {tstop-10e-3} {min(1e-6, 1/f/200):.3g}",
                        f"VADP J2P 0 DC {vcc}\nVL JT 0 DC 0 SIN(0 {pk} {f})\nVR JR 0 DC 0 SIN(0 {pk} {f})",
                        rv1, rv2)
        v = ng.run_file(fn)
        out["ungsuat"][name] = stress(v, np.ones(len(v["time"]), bool))
    # Tinh 25,2 V khong tin hieu (Q4, Q6, R14... o trang thai tinh)
    fn = write_deck("Tinh_25V2", ".op", M.src_dc(25.2), rv1, rv2)
    v = ng.run_file(fn)
    out["ungsuat"]["Tinh_25V2"] = stress(v, np.ones(1, bool))

    # tong hop: lay max theo moi truong hop
    worst = {"R": {}, "C": {}, "Q": {}}
    for c in out["ungsuat"].values():
        for n, p in c["R"].items():
            worst["R"][n] = max(worst["R"].get(n, 0), p)
        for n, (vmax, vmin) in c["C"].items():
            a, b = worst["C"].get(n, (-1e9, 1e9))
            worst["C"][n] = (max(a, vmax), min(b, vmin))
        for n, q in c["Q"].items():
            w = worst["Q"].setdefault(n, {"Vce": 0, "Ic": 0, "P": 0})
            for k in w:
                w[k] = max(w[k], q[k])
    out["ungsuat_xaunhat"] = worst

    # ------------------------------------------------ 2. Phan cuc nguoc tu hoa khi bat/tat
    out["tuhoa_nguoc"] = {}
    for name, src, an in (
            ("BatNguon", "VADP J2P 0 PWL(0 0 1m 24)", ".tran 50u 3 0 50u uic"),
            ("RutAdapter", "VADPS J2S 0 DC 24\nSADP J2S J2P NCT 0 SWADP\nVCT NCT 0 PWL(0 1 0.2 1 0.2001 0)\n"
                           ".model SWADP SW(VT=0.5 VH=0.1 RON=0.01 ROFF=1E9)", ".tran 50u 3 0 50u"),
            ("TatTuTu", "VADP J2P 0 PWL(0 24 0.2 24 0.7 0)", ".tran 50u 3 0 50u")):
        fn = write_deck(name, an, src + "\nVL JT 0 DC 0\nVR JR 0 DC 0", rv1, rv2)
        v = ng.run_file(fn)
        g = lambda n: np.zeros(len(v["time"])) if n == "0" else v[n.lower()]
        out["tuhoa_nguoc"][name] = {c: float((g(els[c][0]) - g(els[c][1])).min()) for c in ELECTRO}

    # ------------------------------------------------ 3. Tai thuc te: on dinh
    loads = {
        "8ohm": "RL    SPK   0     8",
        "HoTai": "RL    SPK   0     1MEG",
        "8ohm_song_song_1uF": "RL    SPK   0     8\nCLX   SPK   0     1u",
        "Loa_mo_hinh": "RLE   SPK   NL1   6.5\nLLE   NL1   NL2   0.5m\nRES   NL2   0     30\n"
                       "LCES  NL2   0     10m\nCMES  NL2   0     700u",
    }
    out["taithucte"] = {}
    fig, ax = plt.subplots(figsize=(7.5, 4))
    cols = (M.C_IN, M.C_OUT, M.C_3, "#eda100")
    g1k = sol["ac"]["Av_1k"]
    pk = 2.0 / g1k
    for (name, rl), col in zip(loads.items(), cols):
        body = HERE / f"_tam_body_{name}.cir"
        body.write_text(re.sub(r"^RL\s+SPK\s+0\s+\{RLOAD\}\s*$", rl, body_txt, flags=re.M))
        fn = write_deck(f"Tai_{name}", ".tran 10n 2.2m 2m 10n",
                        f"VADP J2P 0 DC 24\nVL JT 0 DC 0 PULSE(-{pk:.5f} {pk:.5f} 0 100n 100n 49.9u 100u)\n"
                        f"VR JR 0 DC 0 PULSE(-{pk:.5f} {pk:.5f} 0 100n 100n 49.9u 100u)", rv1, rv2, body=body)
        v = ng.run_file(fn)
        t = (v["time"] - v["time"][0]) * 1e6
        y = v["out"] - v["out"].mean()
        flat = np.median(y[(t > 30) & (t < 48)])
        half = y[(t > 0) & (t < 48)]
        peak = half.min() if flat < 0 else half.max()
        # dao dong ky sinh: nang luong tren 1 MHz
        tu = np.linspace(t[0], t[-1], 20000)
        yu = np.interp(tu, t, y)
        sp = np.abs(np.fft.rfft(yu - yu.mean()))
        fr = np.fft.rfftfreq(len(yu), (tu[1] - tu[0]) * 1e-6)
        hf = float(np.sqrt((sp[fr > 1e6] ** 2).sum() / (sp ** 2).sum()))
        out["taithucte"][name] = dict(vot_lo_pct=float((abs(peak) - abs(flat)) / abs(flat) * 100),
                                      HF_ratio=hf, vpk=float(abs(flat)))
        ax.plot(t, y, color=col, label=f"{name.replace('_', ' ')}: đỉnh/mức phẳng "
                                         f"+{out['taithucte'][name]['vot_lo_pct']:.1f} %")
        body.unlink()
    ax.set_xlabel("Thời gian (µs)")
    ax.set_ylabel("V sau C2 (V, bỏ DC)")
    ax.set_title("Xung vuông 10 kHz với các loại tải", loc="left", fontsize=11)
    ax.legend(fontsize=8, loc="center right")
    fig.tight_layout()
    fig.savefig(KQ / f"05_KiemTraBien_Tai_{VER}.png")
    plt.close(fig)

    # tro khang ra (1 kHz): so sanh ho tai va 8 ohm
    vac = {}
    for rlx in (8, 1e6):
        fn = write_deck(f"Zout{int(rlx)}", ".ac lin 1 1k 1k",
                        M.src_dc(24) + "\nRK1AC OUT SPK 0.05", rv1, rv2, rl=rlx)
        vac[rlx] = abs(ng.run_file(fn)["spk"][0])
    out["Zout_1k_ohm"] = float(8 * (vac[1e6] / vac[8] - 1))
    print("Zout 1 kHz =", round(out["Zout_1k_ohm"], 3), "ohm; damping factor =", round(8 / out["Zout_1k_ohm"], 1))

    # ------------------------------------------------ 4. 5 W o 20 Hz va 20 kHz
    out["5W_tanso"] = {}
    vpk5 = math.sqrt(2 * 5 * 8)
    for f in (20.0, 1000.0, 20e3):
        def run(vin, keep=False):
            per = 1 / f
            tstop = max(60e-3, 30 * per) if f < 100 else 40e-3
            step = per / 400
            fn = write_deck(f"F{int(f)}", f".tran {step:.3g} {tstop} {tstop - 10*per} {step:.3g}",
                            f"VADP J2P 0 DC 24\nVL JT 0 DC 0 SIN(0 {vin*math.sqrt(2)} {f})\n"
                            f"VR JR 0 DC 0 SIN(0 {vin*math.sqrt(2)} {f})", rv1, rv2)
            v = ng.run_file(fn)
            amps, thd = M.harmonics(v["time"], v["spk"], f=f, n_per=10)
            return amps[0], thd
        vin = M.bisect(lambda x: run(x)[0], 0.1, 1.0, vpk5, n=10)
        a, thd = run(vin)
        out["5W_tanso"][str(int(f))] = dict(vin_rms=vin, vpk=float(a), P=float(a ** 2 / 16), THD=float(thd))

    # ------------------------------------------------ 5. Gon nguon 100 Hz -> u
    fn = write_deck("GonNguon", ".tran 20u 1.2 0.8 20u",
                    "VADP J2P 0 DC 24 SIN(24 0.05 100)\nVL JT 0 DC 0\nVR JR 0 DC 0", rv1, rv2)
    v = ng.run_file(fn)
    amps, _ = M.harmonics(v["time"], v["spk"], f=100, n_per=20, nh=3)
    out["gonnguon"] = dict(ripple_vao_mVpp=100, u_tren_loa_uV=float(amps[0] * 1e6),
                           PSRR_dB=float(20 * math.log10(amps[0] / 0.05)))

    # ------------------------------------------------ 6. Sai so linh kien: kha nang chinh trimmer
    lib0 = LIB.read_text()
    tipl = {n: (HERE / "Models" / f"{n}.lib").read_text() for n in ("TIP122", "TIP127")}

    def corner_lib(tag, bc_bf=1233, bc_is=1.0, bd_is=1.0, tip_is=1.0):
        s = lib0
        base = "IS=1.68E-14 VAF=73.4 BF=1233"
        assert base in s
        s = s.replace(base, f"IS={1.68e-14*bc_is:.3e} VAF=73.4 BF={bc_bf}")
        s = s.replace("IS=1.7E-13 NF=1 BF=222.7", f"IS={1.7e-13*bd_is:.3e} NF=1 BF=222.7")
        out_lib = HERE / "Models" / f"_tam_{tag}.lib"
        for n, t in tipl.items():
            t2 = re.sub(r"\+IS=([0-9.eE+-]+)", lambda mm: f"+IS={float(mm.group(1))*tip_is:.4e}", t)
            (HERE / "Models" / f"_tam_{tag}_{n}.lib").write_text(t2)
            s += f"\n.include {HERE / 'Models' / f'_tam_{tag}_{n}.lib'}\n"
        out_lib.write_text(s)
        return out_lib

    def op_corner(lib, r_scale, rv1x, rv2x):
        body = HERE / "_tam_body_corner.cir"
        b = body_txt
        for r, k in r_scale.items():
            b = re.sub(rf"^({r}\s+\S+\s+\S+\s+)(\S+)", lambda mm: mm.group(1) + f"{val(mm.group(2))*k:.6g}",
                       b, flags=re.M)
        body.write_text(b)
        fn = write_deck("corner", ".op", M.src_dc(24), rv1x, rv2x, body=body, lib=lib)
        txt = (HERE / fn).read_text().replace(".include Models/TIP122.lib\n", "").replace(
            ".include Models/TIP127.lib\n", "")
        (HERE / fn).write_text(txt)
        return M.op_info(ng.run_file(fn))

    out["saiso"] = {"V_M": [], "I_q": []}
    # V_M: goc BC547C theo datasheet ST (Vbe(on) 0,58-0,70 V, hFE 420-800 @ Ic = 2 mA, Vce = 5 V).
    # IS, BF duoc fit bang quet .dc cho dung Vbe/hFE (model goc chi cho hFE = 273 < 420).
    # Goc Vbe 0,70 V: model khong dat duoc hFE 420 (gioi han ISE) -> hFE 333, cho R2+RV1 lon nhat
    # (lech ve phia an toan). Tim R2 + RV1 can de V_M = 12,2 V, voi R1, R2 +/-1 %.
    GOC = [("model LTspice goc (hFE 273)", 7.59e-15, 480), ("dien hinh 0,66 V / 600", 1.68e-14, 1233),
           ("0,58 V / 420", 3.71e-13, 417), ("0,58 V / 800", 3.68e-13, 820),
           ("0,70 V / >=333", 3.61e-15, 50000)]

    def r2t_can(lib, r1s, r2s):
        def vm(x):
            sc = {"R1": r1s}
            body = HERE / "_tam_body_corner.cir"
            b = body_txt
            b = re.sub(r"^(R2\s+\S+\s+\S+\s+)\S+", lambda mm: mm.group(1) + f"{x:.1f}", b, flags=re.M)
            b = re.sub(r"^(R1\s+\S+\s+\S+\s+)(\S+)", lambda mm: mm.group(1) + f"{120e3*r1s:.1f}", b, flags=re.M)
            body.write_text(b)
            fn = write_deck("corner", ".op", M.src_dc(24), 0, rv2, body=body, lib=lib)
            return M.op_info(ng.run_file(fn))["VM"]
        return M.bisect(vm, 3000, 30000, 12.2, n=18, increasing=False)

    for name, isv, bf in GOC:
        lib = corner_lib("vm", bc_bf=bf, bc_is=isv / 1.68e-14)
        r = [r2t_can(lib, r1s, 1.0) for r1s in (0.99, 1.0, 1.01)]
        out["saiso"]["V_M"].append(dict(goc=name, R2tong_can=r[1], R2tong_can_min=min(r) * 0.99,
                                        R2tong_can_max=max(r) * 1.01))
    out["saiso"]["khoang_hien_tai"] = [6200 * 0.99, 6200 * 1.01 + 5000]
    # I_q: BD139 Vbe +/-30 mV (IS x0.3..x3), TIP Vbe +/-36 mV (IS x0.5..x2 moi tang), R12, R13 +/-5 %
    for bdi in (0.3, 3):
        for tpi in (0.5, 2):
            for r12, r13 in ((0.95, 1.05), (1.05, 0.95)):
                lib = corner_lib("iq", bd_is=bdi, tip_is=tpi)
                sc = {"R12": r12, "R13": r13}
                # chinh V_M truoc de diem lam viec giong thuc te
                rv1c = M.bisect(lambda r: op_corner(lib, sc, r, 250)["VM"], 0, 5000, 12.2, n=16,
                                increasing=False)
                iq_hi = op_corner(lib, sc, rv1c, 0)["Iq1"]
                iq_lo = op_corner(lib, sc, rv1c, 500)["Iq1"]
                rv2c = M.bisect(lambda r: op_corner(lib, sc, rv1c, r)["Iq1"], 0, 500, 0.025, n=16,
                                increasing=False) if iq_lo <= 0.025 <= iq_hi else None
                out["saiso"]["I_q"].append(dict(BD_IS_x=bdi, TIP_IS_x=tpi, R12=r12, R13=r13,
                                                Iq_RV2_500_mA=iq_lo * 1e3, Iq_RV2_0_mA=iq_hi * 1e3,
                                                RV2_can=rv2c, dat=rv2c is not None))
    for f in list(HERE.glob("_tam_*")) + list((HERE / "Models").glob("_tam_*")):
        f.unlink()

    def conv(o):
        if isinstance(o, dict):
            return {str(k): conv(x) for k, x in o.items()}
        if isinstance(o, (list, tuple)):
            return [conv(x) for x in o]
        if isinstance(o, (np.floating, np.integer)):
            return float(o)
        return o

    (KQ / f"05_KiemTraBien_{VER}.json").write_text(json.dumps(conv(out), indent=1, ensure_ascii=False))

    # ------------------------------------------------ bao cao nhanh ra man hinh
    print("== 1. Ung suat xau nhat (so voi dinh muc)")
    for n, p in sorted(out["ungsuat_xaunhat"]["R"].items(), key=lambda x: -x[1] / RATING_R[x[0]]):
        print(f"  {n:4s} P = {p*1e3:8.1f} mW / {RATING_R[n]*1e3:.0f} mW ({p/RATING_R[n]*100:5.1f} %)")
    for n, (a, b) in out["ungsuat_xaunhat"]["C"].items():
        print(f"  {n:4s} V = {b:7.2f} .. {a:6.2f} V / {RATING_C[n]} V ({max(abs(a), abs(b))/RATING_C[n]*100:5.1f} %)")
    for n, q in out["ungsuat_xaunhat"]["Q"].items():
        print(f"  {n:4s} Vce max {q['Vce']:6.2f} V, Ic max {q['Ic']*1e3:8.1f} mA, P tb {q['P']*1e3:8.1f} mW")
    for k, x in out["ungsuat"]["TinhHieuMax_1Vrms_25V2"]["D"].items():
        print(f"  {k}: {x:.4g}")
    print("== 2. Ap thap nhat tren tu hoa (am = phan cuc nguoc)")
    for k, x in out["tuhoa_nguoc"].items():
        print(" ", k, {c: round(y, 3) for c, y in x.items()})
    print("== 3. Tai thuc te:", {k: (round(x["vot_lo_pct"], 2), round(x["HF_ratio"], 4)) for k, x in out["taithucte"].items()})
    print("== 4. 5 W theo tan so:", {k: (round(x["vin_rms"], 3), round(x["P"], 2), round(x["THD"] * 100, 2)) for k, x in out["5W_tanso"].items()})
    print("== 5. Gon nguon:", out["gonnguon"])
    print("== 6. Sai so: khoang R2+RV1 hien tai", out["saiso"]["khoang_hien_tai"],
          "; I_q dat", sum(c["dat"] for c in out["saiso"]["I_q"]), "/", len(out["saiso"]["I_q"]))
    for c in out["saiso"]["V_M"]:
        print("   VM", c)
    for c in out["saiso"]["I_q"]:
        print("   Iq", c)


if __name__ == "__main__":
    main()
