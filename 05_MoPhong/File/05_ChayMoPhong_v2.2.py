#!/usr/bin/env python3
"""05_ChayMoPhong_v2.2.py - Chay toan bo mo phong Buoc 5 cho mach khuech dai 5 W / 8 ohm, nguyen ly Rev 2.2.

Cach chay (tu thu muc 05_MoPhong/File):
    python3 05_ChayMoPhong_v1.0.py

Can: numpy, matplotlib va libngspice (di kem KiCad). Neu co lenh `ngspice`,
cac file 05_MoPhong_*.cir sinh ra cung chay doc lap duoc: `ngspice 05_MoPhong_xxx.cir`.

Script:
  1. Chinh trimmer RV1 (V_M = 12,2 V) va RV2 (I_q = 25 mA) giong quy trinh cap dien
     lan dau trong 04_TinhToan_v1.0 muc 9.
  2. Sinh file mo phong cho tung truong hop, chay, do dac, ve hinh vao ../KetQua/.
  3. Ghi so lieu ra ../KetQua/05_SoLieu_v1.0.json.
"""
import ctypes
import ctypes.util
import json
import math
import os
from pathlib import Path

import numpy as np
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

HERE = Path(__file__).resolve().parent
KQ = HERE.parent / "KetQua"
VER = "v2.2"

# ---- Thong so lay tu 01_Input_v1.3 / 02_Output_v1.3 / 04_TinhToan_v1.0 ----
VCC_DM = 24.0                    # I2: nguon 24 V
VCC_MIN, VCC_MAX = 22.8, 25.2    # I2: +/-5 %
VIN_DM = 0.5                     # I1: danh dinh 0,5 Vrms
VIN_MIN, VIN_MAX = 0.3, 1.0      # I1: 0,3 - 1 Vrms
RLOAD = 8.0                      # tai 8 ohm
P_YC = 5.0                       # O1: 5 W
VM_DAT = 12.2                    # 04_TinhToan muc 2: diem giua toi uu
IQ_DAT = 0.025                   # 04_TinhToan muc 4: I_q = 25 mA
RE = 0.47
F0 = 1000.0

# ---- Mau (bang mau tham chieu dataviz, che do sang) ----
C_IN, C_OUT, C_3 = "#2a78d6", "#eb6834", "#1baf7a"
TXT, TXT2, GRID, BG = "#0b0b0b", "#52514e", "#e4e3df", "#fcfcfb"
plt.rcParams.update({
    "figure.facecolor": BG, "axes.facecolor": BG, "savefig.facecolor": BG,
    "axes.edgecolor": TXT2, "axes.labelcolor": TXT, "xtick.color": TXT2,
    "ytick.color": TXT2, "text.color": TXT, "axes.grid": True,
    "grid.color": GRID, "grid.linewidth": 0.6, "lines.linewidth": 1.6,
    "axes.spines.top": False, "axes.spines.right": False, "font.size": 10,
    "legend.frameon": False, "figure.dpi": 150,
})


# ============================================================ libngspice
class NgSpice:
    """Goi libngspice (shared library) qua ctypes."""

    class _VecInfo(ctypes.Structure):
        _fields_ = [("name", ctypes.c_char_p), ("type", ctypes.c_int),
                    ("flags", ctypes.c_short), ("realdata", ctypes.POINTER(ctypes.c_double)),
                    ("compdata", ctypes.POINTER(ctypes.c_double)), ("length", ctypes.c_int)]

    def __init__(self):
        name = ctypes.util.find_library("ngspice") or "libngspice.so.0"
        self.lib = ctypes.CDLL(name)
        self.log = []
        cb = ctypes.CFUNCTYPE
        self._cbs = [
            cb(ctypes.c_int, ctypes.c_char_p, ctypes.c_int, ctypes.c_void_p)(self._out),
            cb(ctypes.c_int, ctypes.c_char_p, ctypes.c_int, ctypes.c_void_p)(lambda *a: 0),
            cb(ctypes.c_int, ctypes.c_int, ctypes.c_bool, ctypes.c_bool, ctypes.c_int,
               ctypes.c_void_p)(lambda *a: 0),
        ]
        self.lib.ngSpice_Init(self._cbs[0], self._cbs[1], self._cbs[2], None, None, None, None)
        self.lib.ngSpice_Command.argtypes = [ctypes.c_char_p]
        self.lib.ngGet_Vec_Info.argtypes = [ctypes.c_char_p]
        self.lib.ngGet_Vec_Info.restype = ctypes.POINTER(self._VecInfo)
        self.lib.ngSpice_CurPlot.restype = ctypes.c_char_p
        self.lib.ngSpice_AllVecs.argtypes = [ctypes.c_char_p]
        self.lib.ngSpice_AllVecs.restype = ctypes.POINTER(ctypes.c_char_p)

    def _out(self, s, _id, _u):
        self.log.append(s.decode(errors="replace"))
        return 0

    def cmd(self, c):
        self.lib.ngSpice_Command(c.encode())

    def run_file(self, path):
        """Nap file mach, chay, tra ve dict ten_vector -> numpy array."""
        self.log.clear()
        self.cmd("destroy all")
        self.cmd("remcirc")
        self.cmd(f"source {path}")
        self.cmd("run")
        err = [l for l in self.log if "error" in l.lower() and "stderr" in l.lower()]
        if err:
            raise RuntimeError(f"{path}:\n" + "\n".join(err[-10:]))
        plot = self.lib.ngSpice_CurPlot()
        names = self.lib.ngSpice_AllVecs(plot)
        res, i = {}, 0
        while names[i]:
            n = names[i].decode()
            info = self.lib.ngGet_Vec_Info(f"{plot.decode()}.{n}".encode()).contents
            ln = info.length
            if ln == 0:
                pass
            elif info.realdata:
                res[n.lower()] = np.ctypeslib.as_array(info.realdata, (ln,)).copy()
            elif info.compdata:
                a =np.ctypeslib.as_array(info.compdata, (ln * 2,)).copy()
                res[n.lower()] = a[0::2] + 1j * a[1::2]
            i += 1
        return res


# ============================================================ sinh file mach
HEADER = """* {title}
* Sinh tu 05_ChayMoPhong_{ver}.py - than mach: 05_MachChinh_{ver}.cir
.param RV1={rv1:.2f} RV2={rv2:.2f} VOL={vol:.5f} RLOAD={rl}
.include 05_MachChinh_{ver}.cir
.include Models/05_ThuVienModel_{ver}.lib
.include Models/TIP122.lib
.include Models/TIP127.lib
.options reltol=1e-4 abstol=1e-10 vntol=1e-7 temp={temp} tnom=25
"""


def deck(name, title, analysis, sources, rv1, rv2, vol=1.0, rl=RLOAD, temp=25, save=True):
    txt = HEADER.format(title=title, ver=VER, rv1=rv1, rv2=rv2, vol=vol, rl=rl, temp=temp)
    txt += sources.strip() + "\n" + analysis.strip() + "\n.end\n"
    fn = HERE / (f"05_MoPhong_{name}_{VER}.cir" if save else f"_tam_{name}.cir")
    fn.write_text(txt)
    return fn.name


def src_dc(vcc):
    return f"VADP J2P 0 DC {vcc}\nVL JT 0 DC 0 AC 1\nVR JR 0 DC 0 AC 1"


def src_sin(vcc, vrms, f=F0):
    pk = vrms * math.sqrt(2)
    return (f"VADP J2P 0 DC {vcc}\n"
            f"VL JT 0 DC 0 SIN(0 {pk:.6f} {f}) AC 1\n"
            f"VR JR 0 DC 0 SIN(0 {pk:.6f} {f}) AC 1")


# ============================================================ do dac
def op_info(v):
    vm = v["m"][0]
    return dict(VCC=v["vcc"][0], VM=vm, VX=v["x"][0],
                Iq1=(v["e1"][0] - vm) / RE, Iq2=(vm - v["e2"][0]) / RE,
                VRe1_mV=(v["e1"][0] - vm) * 1e3,
                IC3=v["e3"][0] / 22.0, Inguon=-v["i(vadp)"][0] if "i(vadp)" in v else
                -v["vadp#branch"][0], VB=v["b"][0],
                VB1B2=v["b1"][0] - v["b2"][0])


def harmonics(t, y, f=F0, n_per=10, nh=10):
    """Bien do hai bac 1..nh tren n_per chu ky cuoi (lay mau deu)."""
    T = 1 / f
    t1 = t[-1]
    t0 = t1 - n_per * T
    N = 4096
    tu = np.linspace(t0, t1, N, endpoint=False)
    yu = np.interp(tu, t, y)
    yu = yu - yu.mean()
    sp = np.fft.rfft(yu) * 2 / N
    amps = np.array([abs(sp[k * n_per]) for k in range(1, nh + 1)])
    thd = math.sqrt((amps[1:] ** 2).sum()) / amps[0]
    return amps, thd


def run_tran(ng, name, title, vcc, vrms, rv1, rv2, vol=1.0, save=True, tstop=60e-3):
    fn = deck(name, title,
              f".tran 1u {tstop} {tstop - 12e-3} 1u",
              src_sin(vcc, vrms), rv1, rv2, vol=vol, save=save)
    v = ng.run_file(fn)
    t = v["time"]
    vout = v["spk"]
    amps, thd = harmonics(t, vout)
    a_in, _ = harmonics(t, v["jt"])
    vpk = amps[0]
    return dict(t=t, vin=v["jt"], vout=vout, vm=v["m"], vpk=vpk, vrms=vpk / math.sqrt(2),
                P=vpk ** 2 / (2 * RLOAD), thd=thd, gain=vpk / a_in[0],
                vmax=vout[t > t[-1] - 10e-3].max(), vmin=vout[t > t[-1] - 10e-3].min(),
                Inguon=-v["vadp#branch"][t > t[-1] - 10e-3].mean(),
                P_Q1=np.mean(((v["vcc"] - v["e1"]) * (v["e1"] - v["m"]) / RE)[t > t[-1] - 10e-3]),
                P_Q2=np.mean(((v["e2"]) * (v["m"] - v["e2"]) / RE)[t > t[-1] - 10e-3]),
                VCCavg=v["vcc"][t > t[-1] - 10e-3].mean()), fn


def cleanup():
    for f in HERE.glob("_tam_*.cir"):
        f.unlink()


def bisect(fun, lo, hi, target, n=20, increasing=True):
    for _ in range(n):
        mid = (lo + hi) / 2
        y = fun(mid)
        if (y < target) == increasing:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


# ============================================================ chuong trinh chinh
def main():
    os.chdir(HERE)
    KQ.mkdir(exist_ok=True)
    ng = NgSpice()
    out = {}

    def op(rv1, rv2, vcc=VCC_DM, temp=25, name="op", save=False, title="Diem lam viec DC"):
        fn = deck(name, title, ".op", src_dc(vcc), rv1, rv2, temp=temp, save=save)
        return op_info(ng.run_file(fn))

    # ---------- 1. Truoc khi chinh: RV1 giua (2,5k), RV2 = 500 (an toan) ----------
    out["truoc_chinh"] = op(2500, 500)

    # ---------- 2. Chinh trimmer giong quy trinh thuc te ----------
    rv1, rv2 = 2500.0, 500.0
    for _ in range(4):
        rv1 = bisect(lambda r: op(r, rv2)["VM"], 0, 5000, VM_DAT, n=22,
                     increasing=False)  # tang RV1 -> V_M giam
        rv2 = bisect(lambda r: op(rv1, r)["Iq1"], 0, 500, IQ_DAT, n=22,
                     increasing=False)  # tang RV2 -> R_BE Q4 tang -> I_q giam
    out["trimmer"] = dict(RV1=rv1, RV2=rv2)
    out["op_24V"] = op(rv1, rv2, name="DC_DiemLamViec", save=True,
                       title="DC: diem lam viec sau khi chinh RV1, RV2 (O4, O7)")
    print(f"RV1 = {rv1:.1f} ohm, RV2 = {rv2:.1f} ohm ->", out["op_24V"])
    # Pham vi chinh: RV1 -> V_M ; RV2 -> I_q (RV2 = 500 la vi tri an toan khi bat lan dau)
    out["pham_vi_RV1"] = [op(0, rv2)["VM"], op(5000, rv2)["VM"]]
    out["pham_vi_RV2_Iq"] = [op(rv1, 0)["Iq1"], op(rv1, 500)["Iq1"]]
    out["pham_vi_RV2_Iq"] = [float(x) for x in out["pham_vi_RV2_Iq"]]
    print("Pham vi V_M:", out["pham_vi_RV1"], "Pham vi I_q:", out["pham_vi_RV2_Iq"])

    # ---------- 3. Nhiet do (O7: dong tinh khong troi theo nhiet) ----------
    out["nhiet"] = {T: op(rv1, rv2, temp=T) for T in (25, 40, 60, 80)}
    # ---------- 4. Nguon +/-5 % ----------
    out["op_nguon"] = {v: op(rv1, rv2, vcc=v) for v in (VCC_MIN, VCC_DM, VCC_MAX)}

    # ---------- 5. AC: he so khuech dai (O2) va dai tan (O3) ----------
    fn = deck("AC_DaiTan", "AC: dap ung tan so jack -> loa (O2, O3)",
              ".ac dec 100 1 1meg",
              src_dc(VCC_DM) + "\n* Phan tich AC: cong tac SW cua ngspice khong giu trang thai dong khi\n"
              "* tuyen tinh hoa, nen dat dien tro tiep diem relay (dong) song song SK1\n"
              "RK1AC OUT SPK 0.05", rv1, rv2)
    v = ng.run_file(fn)
    f = np.real(v["frequency"])
    H = v["spk"] / v["jt"]
    Zin = v["jt"] / (-v["vl#branch"])
    gdb = 20 * np.log10(abs(H))
    g1k = np.interp(F0, f, abs(H))
    ref = 20 * math.log10(g1k)
    below = gdb < ref - 3
    i_lo = np.where(below & (f < F0))[0]
    i_hi = np.where(below & (f > F0))[0]
    f_lo = f[i_lo[-1]] if len(i_lo) else None
    f_hi = f[i_hi[0]] if len(i_hi) else None
    out["ac"] = dict(Av_1k=g1k, Av_1k_dB=ref, f_lo=f_lo, f_hi=f_hi,
                     dB_20=np.interp(20, f, gdb) - ref, dB_20k=np.interp(20e3, f, gdb) - ref,
                     Zin_1k=abs(np.interp(F0, f, np.abs(Zin))), peak_dB=gdb.max() - ref,
                     f_peak=f[gdb.argmax()])
    print("AC:", out["ac"])

    fig, ax = plt.subplots(figsize=(7.5, 3.6))
    ax.semilogx(f, gdb - ref, color=C_IN)
    ax.axhline(-3, color=TXT2, lw=0.8, ls="--")
    ax.axvspan(20, 20e3, color=C_IN, alpha=0.06, lw=0)
    ax.text(25, -3.6, "−3 dB", color=TXT2, va="top", fontsize=9)
    ax.text(200, 1.0, "Dải yêu cầu 20 Hz – 20 kHz", color=TXT2, fontsize=9)
    ax.set_xlim(1, 1e6)
    ax.set_ylim(-20, 3)
    ax.set_xlabel("Tần số (Hz)")
    ax.set_ylabel("Độ lợi so với 1 kHz (dB)")
    ax.set_title(f"Đáp ứng tần số jack → loa (Av @1 kHz = {g1k:.1f} lần = {ref:.1f} dB)",
                 loc="left", fontsize=11)
    fig.tight_layout()
    fig.savefig(KQ / f"05_DapUngTanSo_{VER}.png")
    plt.close(fig)

    # ---------- 6. O1: chinh am luong de ra dung 5 W, kiem tra chua xen ----------
    vpk5 = math.sqrt(2 * P_YC * RLOAD)
    vol5 = bisect(lambda a: run_tran(ng, "tmp", "tmp", VCC_DM, VIN_DM, rv1, rv2, vol=a,
                                     save=False, tstop=30e-3)[0]["vpk"],
                  0.3, 1.0, vpk5, n=12)
    r5, _ = run_tran(ng, "Tran_5W_DanhDinh",
                     "Tran: 1 kHz, 0,5 Vrms, chinh am luong ra 5 W (O1)",
                     VCC_DM, VIN_DM, rv1, rv2, vol=vol5)
    out["5W"] = {k: r5[k] for k in ("vpk", "vrms", "P", "thd", "gain", "vmax", "vmin",
                                    "Inguon", "P_Q1", "P_Q2", "VCCavg")}
    out["5W"]["VOL"] = vol5
    print("5W:", out["5W"])

    def plot_inout(r, fname, title, note):
        t = (r["t"] - r["t"][0]) * 1e3
        m = t <= 3.0
        fig, (a1, a2) = plt.subplots(2, 1, figsize=(7.5, 4.8), sharex=True,
                                     gridspec_kw=dict(height_ratios=[1, 1.6]))
        a1.plot(t[m], r["vin"][m], color=C_IN)
        a1.set_ylabel("V vào jack (V)")
        a1.set_title(title, loc="left", fontsize=11)
        a2.plot(t[m], r["vout"][m], color=C_OUT)
        a2.set_ylabel("V trên loa 8 Ω (V)")
        a2.set_xlabel("Thời gian (ms)")
        a2.set_title(note, loc="left", fontsize=9, color=TXT2)
        lim = max(abs(r["vout"][m]).max() * 1.15, 1)
        a2.set_ylim(-lim, lim)
        fig.tight_layout()
        fig.savefig(KQ / fname)
        plt.close(fig)

    plot_inout(r5, f"05_VaoRa_5W_{VER}.png",
               "Tín hiệu vào và ra: sine 1 kHz, công suất ra 5 W",
               f"V_ra đỉnh = {r5['vpk']:.2f} V · P = {r5['P']:.2f} W · THD = {r5['thd']*100:.2f} %")

    # ---------- 7. Input min / danh dinh / max, am luong max ----------
    out["vin"] = {}
    for vin, name in ((VIN_MIN, "VaoMin_0V3"), (VIN_DM, "VaoDanhDinh_0V5"),
                      (VIN_MAX, "VaoMax_1V0")):
        r, _ = run_tran(ng, f"Tran_{name}",
                        f"Tran: 1 kHz, {vin} Vrms, am luong max (Input bien)",
                        VCC_DM, vin, rv1, rv2)
        out["vin"][vin] = {k: r[k] for k in ("vpk", "P", "thd", "gain", "vmax", "vmin")}
        out["vin"][vin]["VM_tb"] = float(np.mean(r["vm"]))
        if vin == VIN_MAX:
            rmax = r
    print("Vin:", out["vin"])
    vm_avg = float(np.mean(rmax["vm"]))
    plot_inout(rmax, f"05_XenDinh_1Vrms_{VER}.png",
               "Quá tải: vào 1 Vrms, âm lượng max (kiểm tra xén đối xứng)",
               f"Đỉnh + = {rmax['vmax']:.2f} V · đỉnh − = {rmax['vmin']:.2f} V · "
               f"THD = {rmax['thd']*100:.1f} %")

    # ---------- 8. THD theo cong suat, o 3 muc nguon ----------
    out["thd_P"] = {}
    curves = {}
    for vcc in (VCC_MIN, VCC_DM, VCC_MAX):
        pts = []
        for vin in np.linspace(0.05, 0.62, 16):
            r, _ = run_tran(ng, "tmp", "tmp", vcc, vin, rv1, rv2, save=False, tstop=40e-3)
            pts.append((r["P"], r["thd"]))
        pts = np.array(pts)
        curves[vcc] = pts
        # P_xen: cong suat tai do THD vuot 1 % tren nhanh xen dinh (tim tu cong suat
        # lon nhat di xuong; o cong suat nho THD co the > 1 % do meo giao diem)
        ok = np.where(pts[:, 1] <= 0.01)[0]
        p1 = None
        if len(ok) and ok[-1] < len(pts) - 1:
            i = ok[-1]
            p1 = float(np.interp(math.log(0.01), np.log(pts[i:i + 2, 1]), pts[i:i + 2, 0]))
        out["thd_P"][vcc] = dict(P_thd1=p1, diem=pts.tolist())
    print("P@THD1%:", {k: v["P_thd1"] for k, v in out["thd_P"].items()})

    fig, ax = plt.subplots(figsize=(7.5, 4))
    for vcc, col in zip((VCC_MIN, VCC_DM, VCC_MAX), (C_IN, C_OUT, C_3)):
        p = curves[vcc]
        ax.loglog(p[:, 0], p[:, 1] * 100, color=col, marker="o", ms=3.5,
                  label=f"Nguồn {vcc:g} V")
    ax.axhline(1, color=TXT2, lw=0.8, ls="--")
    ax.axvline(P_YC, color=TXT2, lw=0.8, ls=":")
    ax.text(P_YC * 1.03, 12, "5 W", color=TXT2, fontsize=9)
    ax.text(0.12, 1.15, "THD 1 %", color=TXT2, fontsize=9)
    ax.set_xlabel("Công suất ra trên 8 Ω (W)")
    ax.set_ylabel("THD (%)")
    ax.set_title("Méo hài tổng (THD) theo công suất ra, 1 kHz", loc="left", fontsize=11)
    ax.legend(loc="upper left")
    fig.tight_layout()
    fig.savefig(KQ / f"05_THD_CongSuat_{VER}.png")
    plt.close(fig)

    # ---------- 9. O6: meo giao diem (bien do nho), co / khong co dong tinh ----------
    vin_small = 0.5 / g1k / math.sqrt(2)  # ra ~0,5 V dinh
    out["giaodiem"] = {}
    rr = {}
    for rv2x, lab in ((rv2, "Iq25mA"), (500.0, "RV2_500")):
        r, _ = run_tran(ng, f"Tran_GiaoDiem_{lab}",
                        f"Tran: bien do nho ~0,5 V dinh, RV2 = {rv2x:.0f} ohm (O6)",
                        VCC_DM, vin_small, rv1, rv2x)
        if lab == "RV2_500":
            iq0 = op(rv1, 500.0)["Iq1"]
        out["giaodiem"][lab] = dict(vpk=r["vpk"], thd=r["thd"], RV2=rv2x)
        rr[lab] = r
    out["giaodiem"]["RV2_500"]["Iq"] = iq0
    print("Giao diem:", out["giaodiem"])

    fig, ax = plt.subplots(figsize=(7.5, 4))
    for lab, col, txt in (("Iq25mA", C_OUT, f"I_q = 25 mA (RV2 = {rv2:.0f} Ω), "
                                            f"THD {rr['Iq25mA']['thd']*100:.2f} %"),
                          ("RV2_500", C_IN, f"RV2 = 500 Ω (I_q = {iq0*1e3:.1f} mA), "
                                            f"THD {rr['RV2_500']['thd']*100:.2f} %")):
        r = rr[lab]
        t = (r["t"] - r["t"][0]) * 1e3
        m = t <= 2.0
        ax.plot(t[m], r["vout"][m], color=col, label=txt)
    ax.axhline(0, color=TXT2, lw=0.8)
    ax.set_ylim(-0.65, 0.9)
    ax.set_xlabel("Thời gian (ms)")
    ax.set_ylabel("V trên loa 8 Ω (V)")
    ax.set_title("Méo giao điểm ở biên độ nhỏ (~0,5 V đỉnh)", loc="left", fontsize=11)
    ax.legend(loc="upper right", fontsize=9)
    fig.tight_layout()
    fig.savefig(KQ / f"05_MeoGiaoDiem_{VER}.png")
    plt.close(fig)

    # ---------- 10. On dinh: xung vuong 10 kHz bien do nho ----------
    pk = 1.0 / g1k
    fn = deck("Tran_XungVuong_10kHz", "Tran: xung vuong 10 kHz, ra ~1 V dinh (on dinh)",
              ".tran 10n 2.2m 2m 10n",
              f"VADP J2P 0 DC {VCC_DM}\n"
              f"VL JT 0 DC 0 PULSE(-{pk:.5f} {pk:.5f} 0 100n 100n 49.9u 100u)\n"
              f"VR JR 0 DC 0 PULSE(-{pk:.5f} {pk:.5f} 0 100n 100n 49.9u 100u)",
              rv1, rv2)
    v = ng.run_file(fn)
    t = (v["time"] - v["time"][0]) * 1e6
    y = v["spk"] - v["spk"].mean()
    # vot lo: so dinh voi muc phang
    seg = (t > 30) & (t < 48)
    flat = np.median(y[seg])
    # mach dao pha (Q3 phat chung): do vot lo theo chieu cua muc phang
    half = y[(t > 0) & (t < 48)]
    peak = half.min() if flat < 0 else half.max()
    over = (abs(peak) - abs(flat)) / abs(flat) * 100
    out["xungvuong"] = dict(vot_lo_pct=over)
    fig, ax = plt.subplots(figsize=(7.5, 3.6))
    ax.plot(t, y, color=C_OUT)
    ax.set_xlabel("Thời gian (µs)")
    ax.set_ylabel("V trên loa (V, bỏ DC)")
    ax.set_title(f"Xung vuông 10 kHz: vọt lố ≈ {over:.1f} %", loc="left", fontsize=11)
    fig.tight_layout()
    fig.savefig(KQ / f"05_XungVuong_10kHz_{VER}.png")
    plt.close(fig)
    print("Xung vuong:", out["xungvuong"])

    # ---------- 11. Bat / tat nguon voi relay tre loa (van de #9, O9) ----------
    def relay_t(t, v, after=0.0, close=True):
        """Thoi diem relay dong (ap cuon day > 18 V) hoac nha (< 2,4 V)."""
        vk = v["vcc"] - v["n_rc"]
        m = (vk > 18.0) if close else (vk < 2.4)
        idx = np.where(m & (t > after))[0]
        return float(t[idx[0]]) if len(idx) else None

    def pop(t, y, t0=0.0):
        m = t >= t0
        i = np.argmax(abs(y[m]))
        return float(y[m][i]), float(t[m][i]), float(np.trapezoid(y[m] ** 2 / RLOAD, t[m]) * 1e3)

    cases = {
        "BatNguon": ("Tran: bat nguon 0 -> 24 V trong 1 ms, khong tin hieu (#9, O9)",
                     ".tran 50u 3 0 50u uic",
                     f"VADP J2P 0 PWL(0 0 1m {VCC_DM})"),
        "TatNguon_RutAdapter": ("Tran: dang chay on dinh, rut adapter tai t = 0,2 s (O9)",
                                ".tran 50u 1.5 0 50u",
                                f"VADPS J2S 0 DC {VCC_DM}\nSADP J2S J2P NCT 0 SWADP\n"
                                "VCT NCT 0 PWL(0 1 0.2 1 0.2001 0)\n"
                                ".model SWADP SW(VT=0.5 VH=0.1 RON=0.01 ROFF=1E9)"),
        "TatNguon_TuTu": ("Tran: adapter tat tu tu 24 -> 0 V trong 0,5 s, tu t = 0,2 s (O9)",
                          ".tran 50u 1.5 0 50u",
                          f"VADP J2P 0 PWL(0 {VCC_DM} 0.2 {VCC_DM} 0.7 0)"),
    }
    out["batnguon"] = {}
    res = {}
    for name, (title, an, srcs) in cases.items():
        fn = deck(f"Tran_{name}", title, an, srcs + "\nVL JT 0 DC 0\nVR JR 0 DC 0", rv1, rv2)
        v = ng.run_file(fn)
        t = v["time"]
        t0 = 0.0 if name == "BatNguon" else 0.2
        vs, ts, es = pop(t, v["spk"], t0)
        vo, to_, eo = pop(t, v["out"], t0)
        d = dict(Vpk_loa=vs, t_pk_loa_ms=ts * 1e3, E_loa_mJ=es, Vpk_truocRelay=vo,
                 t_pk_truocRelay_ms=to_ * 1e3)
        if name == "BatNguon":
            d["t_relay_dong_s"] = relay_t(t, v, close=True)
            d["VM_cuoi"] = float(v["m"][-1])
        else:
            tr = relay_t(t, v, after=0.2, close=False)
            d["t_relay_nha_ms"] = (tr - 0.2) * 1e3 if tr else None
            if tr:
                d["VCC_luc_nha"] = float(np.interp(tr, t, v["vcc"]))
                d["VM_luc_nha"] = float(np.interp(tr, t, v["m"]))
        out["batnguon"][name] = d
        res[name] = (t, v)
        print(name, d)

    # Hinh bat nguon
    t, v = res["BatNguon"]
    d = out["batnguon"]["BatNguon"]
    fig, (a1, a2) = plt.subplots(2, 1, figsize=(7.5, 5), sharex=True)
    a1.plot(t, v["vcc"], color=C_IN, label="VCC")
    a1.plot(t, v["m"], color=C_3, label="V_M (điểm giữa)")
    a1.plot(t, v["vcc"] - v["n_rc"], color=C_OUT, label="Áp cuộn dây relay")
    a1.set_ylabel("Điện áp (V)")
    a1.legend(loc="lower center", bbox_to_anchor=(0.45, 0.06), fontsize=9)
    a1.set_title("Bật nguồn 0 → 24 V, không có tín hiệu vào", loc="left", fontsize=11)
    a2.plot(t, v["out"], color=TXT2, lw=1.2, label="Trước relay (sau C2)")
    a2.plot(t, v["spk"], color=C_OUT, label="Trên loa")
    a2.axvline(d["t_relay_dong_s"], color=TXT2, lw=0.8, ls=":")
    a2.text(d["t_relay_dong_s"] + 0.04, 6, f"Relay đóng\nt = {d['t_relay_dong_s']:.2f} s",
            color=TXT2, fontsize=9)
    a2.set_ylabel("Điện áp (V)")
    a2.set_xlabel("Thời gian (s)")
    a2.legend(loc="upper right", fontsize=9)
    a2.set_title(f"Đỉnh trên loa {d['Vpk_loa']*1e3:.0f} mV "
                 f"(Rev 1.0: 9,17 V) · trước relay: {d['Vpk_truocRelay']:.1f} V",
                 loc="left", fontsize=9, color=TXT2)
    fig.tight_layout()
    fig.savefig(KQ / f"05_BatNguon_{VER}.png")
    plt.close(fig)

    # Hinh tat nguon (2 cot)
    fig, axs = plt.subplots(2, 2, figsize=(9, 5), sharex="col")
    for j, (name, lab) in enumerate((("TatNguon_RutAdapter", "Rút adapter"),
                                      ("TatNguon_TuTu", "Adapter tắt từ từ (0,5 s)"))):
        t, v = res[name]
        d = out["batnguon"][name]
        a1, a2 = axs[0, j], axs[1, j]
        a1.plot(t, v["vcc"], color=C_IN, label="VCC")
        a1.plot(t, v["m"], color=C_3, label="V_M")
        a1.plot(t, v["vcc"] - v["n_rc"], color=C_OUT, label="Cuộn relay")
        a1.set_title(lab, loc="left", fontsize=11)
        a2.plot(t, v["out"], color=TXT2, lw=1.2, label="Trước relay")
        a2.plot(t, v["spk"], color=C_OUT, label="Trên loa")
        if d.get("t_relay_nha_ms") is not None:
            for a in (a1, a2):
                a.axvline(0.2 + d["t_relay_nha_ms"] / 1e3, color=TXT2, lw=0.8, ls=":")
            a2.set_title(f"Relay nhả sau {d['t_relay_nha_ms']:.0f} ms · đỉnh trên loa "
                         f"{abs(d['Vpk_loa'])*1e3:.1f} mV", loc="left", fontsize=9, color=TXT2)
        a2.set_xlabel("Thời gian (s)")
        if j == 0:
            a1.set_ylabel("Điện áp (V)")
            a2.set_ylabel("Điện áp ra (V)")
            a1.legend(loc="lower left", fontsize=8)
            a2.legend(loc="lower left", fontsize=8)
    fig.tight_layout()
    fig.savefig(KQ / f"05_TatNguon_{VER}.png")
    plt.close(fig)

    cleanup()
    for f in HERE.glob("05_MoPhong_tmp*.cir"):
        f.unlink()

    def conv(o):
        if isinstance(o, dict):
            return {str(k): conv(v) for k, v in o.items()}
        if isinstance(o, (list, tuple)):
            return [conv(x) for x in o]
        if isinstance(o, (np.floating, np.integer)):
            return float(o)
        return o

    (KQ / f"05_SoLieu_{VER}.json").write_text(json.dumps(conv(out), indent=1, ensure_ascii=False))
    print("Xong. Ket qua trong", KQ)


if __name__ == "__main__":
    main()
