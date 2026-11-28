# BƯỚC 4 — TÍNH TOÁN LINH KIỆN · v2.3

> Cập nhật: 2026-11-25 (v2.1: D5 → BZX55C16, R15 → 68k, #14 · v2.2: R2 → 6,2k, RV1 → 5k, #15 · v2.3: J1 → jack PJ-320E 4 cực chân cắm, #19) · Tham chiếu: `01_Input_v1.5`, `02_Output_v1.3`, `03_SoDoKhoi_v1.4`, `03_PhuongAn_v1.0`
> Nguyên lý: `KiCad/KhuechDai5W.kicad_sch` **Rev 2.3** · Kiểm chứng: `05_MoPhong/05_KetQuaMoPhong_v2.2.md`, `05_KiemTraBien_v2.2.md` · Datasheet: `00_TaiLieu/Datasheet/`
> Bản trước: `99_LuuTru/04/04_TinhToan_v2.2.md`, `v2.1`, `v2.0`, `v1.0`

## Thay đổi so với v1.0 (theo kết quả mô phỏng `05_KetQuaMoPhong_v1.0` §4)

| # | Vấn đề ở Rev 1.0 | Sửa ở Rev 2.0 | Mục |
|---|---|---|---|
| A | RV1 phải vặn 96% mới đạt V_M = 12,2 V | R2 6,8k → **7,5k** | §5 |
| B | I_q trôi theo nhiệt (25 → 41 mA ở 60 °C) và theo nguồn (13–42 mA) | Thay D1–D3 + RV2 bằng **mạch nhân Vbe Q4 (BD139)** | §4 |
| C | Bật nguồn: xung 9,2 V / 1,15 A trên loa | Thêm **khối K6: relay trễ loa** | §7 |
| D (v2.1) | Datasheet BZX55C18: Vz 16,8–19,1 V → relay cần adapter ≥ 22,4 V (dư 0,4 V) | D5 → **BZX55C16**, R15 → **68k** | §7 |
| E (v2.2) | Theo datasheet BC547C (Vbe 0,58–0,70 V, hFE 420–800), R2 + RV1 cần 6,83–8,93 kΩ; R2 7,5k + RV1 2k không phủ phía dưới | R2 → **6,2k**, RV1 → **5k** | §5 |

## 0. Sơ đồ nguyên lý dạng bảng kết nối

| Nút | Nối với |
|---|---|
| **VCC** (≈ 23,7 V) | J2(+) → F1 → **VADP** → D4 (1N5822) → VCC · C4 (+), C5 · R3 · Q1 (C) · cuộn K1 (chân 5) · D3 (K) |
| **VADP** (adapter, trước D4) | F1 · D4 (A) · D1 (A) |
| **X** (bootstrap) | R3 ↔ R5 · C3 (+) |
| **B1** (base Q1) | R5 · Q1 (B) · Q4 (C) · R12 |
| Nhân Vbe | Q4 (B) ← R12 (từ B1) · Q4 (B) → R13 → RV2 → **B2** · Q4 (E) → B2 |
| **B2** (base Q2) | Q4 (E) · RV2 (chân 2, 3) · Q2 (B) · Q3 (C) |
| **M** (điểm giữa ≈ 12,2 V) | R9 (→ Q1 E) · R10 (→ Q2 E) · C3 (−) · R1 · C2 (+) |
| **OUT** (sau C2) | C2 (−) · R11 → C6 → GND (Zobel) · R17 → GND · K1 COM (chân 1) |
| **SPK** (loa) | K1 NO (chân 3) · J3 (+) |
| **B** (base Q3) | R1 (từ M) · R2 + RV1 (xuống GND) · R8 |
| Q3 (E) | R4 → GND |
| **IN** | J1 T (Tip) → R7 (nhãn IN_L), J1 R1 (Ring) → R6 → SUM → RV3 (hai kênh cộng thành mono nên đảo L/R không ảnh hưởng). Con chạy RV3 → C1 (−) · C1 (+) → R8 → B |
| Trễ relay | VADP → D1 → **S** · S → R14 → GND · S → R15 → **T** · T → C7 → GND · T → D2 → S · T → D5 (zener 16 V, K) → base Q5 · base Q5 → R16 → GND · Q5 (E) → base Q6 · Q5 (C), Q6 (C) → cuộn K1 (chân 2) · Q6 (E) → GND |
| **GND** | J2(−), J1 S + R2 (PJ-320E 4 cực: dây 3 cực cắm vào thì đuôi jack chạm cả R2 và S), C4 (−), C5, R2/RV1, R4, Q2 (C), J3 (−), C6, R14, C7, R16, Q6 (E), R17. **Mass hình sao tại C4** |

## 1. Nguồn

| Đại lượng | Tính | Kết quả |
|---|---|---|
| Vcc sau diode chống ngược cực | 24 − 0,45 (1N5822 @ ~1 A) | **≈ 23,55 V** (mô phỏng tĩnh: 23,70 V) |
| Cầu chì F1 | Dòng trung bình ở 5 W ≈ 0,40 A (kể cả relay), đỉnh 1,12 A | **T1,5 A** (loại chậm) |
| C4 lọc nguồn | Bù đỉnh dòng nhạc | **2200 µF / 35 V** + C5 100 nF |
| Dòng tĩnh toàn mạch | Tầng khuếch đại ≈ 28 mA + relay ≈ 14 mA + R14 ≈ 2,3 mA | **≈ 45 mA** (mô phỏng 44,6 mA) |

## 2. Giới hạn biên độ và chọn điểm giữa

Giả định: Vce(sat) Darlington ≈ 1,0 V ở 1,1 A. Vbe Darlington ≈ 1,6 V ở 1,1 A.

| Phía | Giới hạn | Kết quả |
|---|---|---|
| Dương | V_M max = Vcc − Vce(sat) − I_pk·Re = 23,55 − 1,0 − 0,53 | 22,0 V |
| Âm | V_M min = (V_E,Q3 + Vce(sat),Q3) + Vbe,Q2 + I_pk·Re = 0,29 + 1,6 + 0,53 | 2,4 V |
| **Điểm giữa tối ưu** | (22,0 + 2,4) / 2 | **V_M = 12,2 V** |
| Biên độ đối xứng | ± 9,8 V (cần 8,9 V) | **P_clip ≈ 6,0 W** (mô phỏng: 6,16 W; 5,17 W ở nguồn 22,8 V) |

## 3. Tầng khuếch đại điện áp Q3 + bootstrap (không đổi)

| Linh kiện | Tính | Chọn |
|---|---|---|
| Dòng Q3 | ≥ 2 × dòng kích Q1 max (1,12 A / hFE 1000 = 1,12 mA) | **I_C3 ≈ 2,8 mA** (mô phỏng 2,89 mA) |
| R3 + R5 | (Vcc − V_B1) / I_C3 = (23,55 − 13,35) / 2,9 mA = 3,5 kΩ | **R3 = R5 = 1,8 kΩ** |
| C3 (bootstrap) | Áp trên C3 = V_X − V_M ≈ 6,3 V; f_c = 1/(2π·900 Ω·100 µF) = 1,8 Hz | **100 µF / 35 V** |
| R4 | V_E thấp để tăng biên độ âm | **22 Ω** |
| Q3 | β cao để điểm giữa ít lệch | **BC547C** |

## 4. Phân cực AB — mạch nhân Vbe (Q4)

**Nguyên lý:** Q4 giữ V_CE = Vbe4 · (1 + R12 / R_BE), với R_BE = R13 + RV2. Q4 gắn trên **cùng tản nhiệt** với Q1, Q2 nên Vbe4 giảm khi tản nhiệt nóng lên, kéo I_q xuống theo.

| Đại lượng | Tính | Kết quả |
|---|---|---|
| Áp cần giữa B1 và B2 | 2 × Vbe Darlington (@ 25 mA) + 2 × I_q × Re | **2,31 V** (mô phỏng, model onsemi) |
| Vbe Q4 | BD139 ở I_C4 ≈ 2,1 mA | ≈ 0,60 V |
| Hệ số nhân | 2,31 / 0,60 | 3,85 |
| R12 | Chọn để dòng qua bộ chia ≈ 0,8 mA, còn ≈ 2,1 mA cho Q4 | **2,2 kΩ** |
| R_BE cần | 2 200 / (3,85 − 1) | 772 Ω |
| R13 + RV2 | **R13 = 560 Ω + RV2 = trimmer 500 Ω** (560–1 060 Ω) | RV2 ≈ 212 Ω (mô phỏng), ở 42% hành trình |
| Phạm vi I_q | RV2 = 500 Ω: V = 1,85 V → I_q ≈ 0,5 mA. RV2 = 0: V = 2,96 V → I_q ≈ 0,39 A | **Bật lần đầu ở RV2 = 500 Ω** |
| Hệ số nhiệt | −2,0 mV/°C × 3,85 | **≈ −7,7 mV/°C** (3 diode cũ: −6 mV/°C) |
| Công suất Q4, điện trở | 2,31 V × 2,1 mA ≈ 5 mW · R12: 1 mW | Trở 1/4 W, BD139 không cần thêm tản nhiệt riêng |

**Kiểm chứng mô phỏng:**

| | Rev 1.0 (3 diode) | Rev 2.0 (nhân Vbe) |
|---|---|---|
| I_q 25 → 40 → 60 °C | 25 → 31,5 → 41 mA ↑ | 25 → 20,9 → 16,6 mA ↓ (bù hơi thừa, an toàn) |
| I_q khi nguồn 22,8 / 25,2 V | 13,2 / 42,1 mA | 20,3 / 29,9 mA |

> Bù hơi thừa được chọn cố ý: thực tế mối nối Darlington luôn nóng hơn tản nhiệt (nơi gắn Q4), nên độ trôi thật nằm giữa hai trường hợp. Ở 60 °C, THD tín hiệu nhỏ là 0,83%, chưa thấy méo giao điểm.
>
> ⚠ **RV2 cùng chiều an toàn:** nếu con chạy RV2 hở thì R_BE tăng lên 1 060 Ω, I_q giảm về ≈ 0. **Không được nối tắt RV2**, vì RV2 = 0 Ω cho I_q ≈ 0,39 A.

## 5. Điểm giữa (hồi tiếp DC qua R1, R2)

Công thức: V_M = V_B · (1 + R1 / R_2tổng) + R1 · I_B3, với V_B = Vbe3 + I_C3 · R4 ≈ 0,73 V.

V_M rất nhạy với Q3: 1 mV Vbe làm V_M lệch ≈ 15 mV (hệ số 1 + R1/R_2tổng), hFE đổi làm số hạng R1·I_B3 đổi. Vì vậy **R_2tổng phải chỉnh được trên toàn dải sai số của BC547C**, không chỉ ở một giá trị.

**Dải cần phủ** (mô phỏng, `05_KiemTraBien_v2.2` §6b). BC547C theo datasheet ST: Vbe(on) 0,58–0,70 V, hFE 420–800 @ 2 mA, kèm R1, R2 sai số ±1%:

| BC547C | R_2tổng cần để V_M = 12,2 V |
|---|---|
| Điển hình (0,66 V, hFE 600) | 7,81–8,13 kΩ |
| Vbe 0,58 V, hFE 420 / 800 | 7,06–7,36 / **6,83**–7,12 kΩ |
| Vbe 0,70 V | ≤ **8,93** kΩ |

| Chọn | Giá trị | Khoảng R_2tổng | Phủ 6,83–8,93 kΩ? |
|---|---|---|---|
| R1 | **120 kΩ** (1%) | — | — |
| Rev 1.0: R2 6,8k + RV1 2k | | 6,73–8,87 kΩ | ✗ thiếu phía trên |
| Rev 2.0/2.1: R2 7,5k + RV1 2k | | 7,43–9,58 kΩ | ✗ thiếu phía dưới (BC547C Vbe thấp: V_M chỉ lên ≈ 11,5 V) |
| **Rev 2.2: R2 = 6,2k + RV1 = trimmer 5 kΩ** | 3296W-502 | **6,14–11,26 kΩ** | ✓ dư 0,7 kΩ dưới, 2,3 kΩ trên |

- BC547C điển hình: RV1 ≈ **1,77 kΩ** (35% hành trình, mô phỏng). Các góc xấu cần 0,7–2,7 kΩ (14–55%).
- Phạm vi V_M với BC547C điển hình: **9,47–14,72 V**. RV1 ở giữa (2,5 kΩ) cho V_M ≈ 11,45 V.
- Độ phân giải: trimmer 25 vòng → ≈ 0,2 kΩ/vòng ≈ 0,3 V/vòng. Đủ mịn để chỉnh chính xác 12,2 V.
- Điện trở R1, R2 nên dùng loại **màng kim loại 1%** (loại phổ biến).

## 6. Hệ số khuếch đại và mạch vào (không đổi)

| Linh kiện | Giá trị | Kiểm tra (mô phỏng Rev 2.0) |
|---|---|---|
| RV3 | **A10K (log)** | — |
| R6, R7 | 10 kΩ | Trở kháng vào mỗi kênh 12,6 kΩ ≥ 10 kΩ ✓ |
| R8 / R1 | 1 kΩ / 120 kΩ | Av = 14,9 (tính 15,3) ✓ |
| C1 | 10 µF / 25 V, cực (+) về R8 | f_c −3 dB toàn mạch 8,9 Hz ✓ |

## 7. Khối K6 — relay trễ loa (mới)

**Chức năng:** loa chỉ được nối vào sau khi mạch ổn định (≈ 2 s). Loa được ngắt ngay khi mất điện áp adapter, trước khi VCC tụt đủ làm V_M sụp.

| Linh kiện | Tính | Chọn |
|---|---|---|
| K1 | Cuộn 24 V. Tiếp điểm ≥ 1,12 A đỉnh | **SRD-24VDC-SL-C** (Songle, loại L 0,36 W). Cuộn 1 600 Ω / 15 mA, hút ≤ 75% = 18 V, nhả ≥ 10% = 2,4 V, tiếp điểm 10 A, hút/nhả ≤ 10 ms. *Đã đối chiếu datasheet* |
| Dòng cuộn dây | (23,7 − 0,75) / 1 600 | **≈ 14 mA** (mô phỏng 14,3 mA) |
| Q5 + Q6 | Darlington 2 × BC547C, I_C = 14 mA ≪ 100 mA | Dòng base ≈ 0,2 µA. R15 cấp đủ |
| D1 (lấy mẫu) | Lấy áp **trước D4**: khi rút adapter, S tụt ngay, không bị C4 giữ. Chặn áp ngược khi cắm ngược adapter | **1N4148** |
| R14 | Xả nút S khi rút adapter. P = 23,4² / 10k = 55 mW | **10 kΩ** |
| Ngưỡng đóng | V_T = Vz + 2·Vbe ≈ 16 + 1,2 | ≈ 17,2 V (Vz 15,3–17,1 V theo datasheet → 16,5–18,3 V) |
| D5 | Đủ cao để relay **nhả trước** khi V_M sụp lúc adapter tắt từ từ, đủ thấp để relay vẫn đóng khi adapter −5% | **BZX55C16** (16 V). v2.0 dùng BZX55C18: Vz tối đa 19,1 V làm relay cần adapter ≥ 22,4 V, chỉ dư 0,4 V |
| R15 · C7 | t = R15·C7·ln(S / (S − V_T)) = 68k · 22 µF · ln(23,4 / 6,2) | **68 kΩ, 22 µF / 35 V** → **2,0 s** (mô phỏng 1,99 s; theo sai số Vz: 1,84–2,33 s) |
| R16 | Kéo base Q5 về GND, để dòng rò zener không làm Q5 dẫn | **47 kΩ** |
| D2 | Xả C7 nhanh về S khi mất nguồn | **1N4148** |
| D3 | Dập xung cảm ứng khi cuộn dây ngắt | **1N4148** |
| R17 | Nạp C2 khi relay còn hở: τ = 150 × 2200 µF = 0,33 s ≪ 2,1 s. P ở 5 W = 6,32² / 150 = 0,27 W (0,5 W khi xén) | **150 Ω / 1 W** |
| Adapter tối thiểu để relay đóng | Mô phỏng, theo sai số Vz | **19,1–20,7 V** (danh định 19,6 V). Adapter −5% = 22,8 V, dư ≥ 2,1 V ✓ |

**Kiểm chứng mô phỏng (O9):**

| Trường hợp | Rev 1.0 | Rev 2.2 |
|---|---|---|
| Bật nguồn: đỉnh trên loa | 9,17 V / 1,15 A | **21 mV** (relay đóng ở t = 1,99 s); 7–34 mV theo sai số Vz |
| Rút adapter | — | Relay nhả sau 3,3 ms, đỉnh trên loa 0,5 mV |
| Adapter tắt từ từ (0,5 s) | — | Relay nhả sau 149 ms (VCC = 21,2 V, V_M = 11,88 V chưa sụp), đỉnh 43 mV |

> Ngưỡng zener ở dòng nhỏ (~50 µA) thấp hơn giá trị đo ở 5 mA, nên trễ thực tế có thể ngắn hơn một chút. Đo lại ở Bước 6.

## 8. Tầng công suất và ngõ ra (không đổi)

| Linh kiện | Chọn | Kiểm tra (mô phỏng Rev 2.0, 5 W) |
|---|---|---|
| Q1 / Q2 | **TIP122 / TIP127** | Tiêu tán 1,49 / 1,75 W (tính max 1,76 W) ✓ |
| R9, R10 | **0,47 Ω / 2 W** | — |
| Tản nhiệt | **Chung ≤ 7 °C/W**, gắn Q1, Q2, Q4 | Bắt buộc đệm mica + ống lót cho cả 3 con |
| C2 | **2200 µF / 35 V** | — |
| Zobel R11 + C6 | **10 Ω / 0,5 W + 100 nF film** | Xung vuông vọt lố 0,4%, không dao động ✓ |

> ⚠ Tab của TIP122 nối Vcc, tab TIP127 nối GND, tab BD139 nối collector (B1). Cả ba phải **cách điện** với tản nhiệt.

## 9. Quy trình cấp điện lần đầu (dùng cho Bước 6, 9)

1. **RV2 ở 500 Ω (tối đa)**. Đo bằng đồng hồ giữa chân 1 và chân 3 của RV2 trước khi cấp điện. RV1 ở giữa (≈ 2,5 kΩ). Tải là **điện trở 8 Ω / 10 W**.
2. Đo VCC–GND bằng đồng hồ: không được chạm mạch.
3. Cấp nguồn qua bóng đèn 12 V/21 W nối tiếp (hoặc nguồn hạn dòng 0,3 A).
4. Chờ relay đóng (≈ 2 s, nghe tiếng "tách").
5. Chỉnh **RV1** sao cho **V_M = 12,2 V** (TP1–TP3).
6. **Giảm RV2** dần đến khi **V_Re ≈ 11,8 mV** (TP1–TP2, I_q ≈ 25 mA). Vùng chỉnh khá nhạy (≈ 150–250 Ω), vặn chậm.
7. Chạy 30 phút, đo lại V_Re. I_q giảm nhẹ khi nóng là bình thường. Nếu I_q **tăng** dần thì kiểm tra tiếp xúc nhiệt của Q4.
8. Rút adapter: relay phải nhả ngay. Bỏ bóng đèn, thử sine 1 kHz, rồi mới gắn loa.

## 10. Tổng hợp thay đổi

| Mục | v1.0 | v2.0 | Lý do |
|---|---|---|---|
| R2, RV1 | 6,8 kΩ + 2 kΩ | **6,2 kΩ + trimmer 5 kΩ** (v2.0: 7,5k + 2k) | Chỉnh được V_M với mọi BC547C theo datasheet (#15) |
| Phân cực AB | D1–D3 (1N4148) + RV2 500 Ω | **Q4 BD139 + R12 2,2k + R13 560 + RV2 500 Ω** | Bù nhiệt đủ, ít phụ thuộc nguồn |
| Bảo vệ loa | — | **K1 SRD-24VDC + Q5, Q6 + D1, D2, D3, D5 (BZX55C16) + R14–R17 (R15 = 68k) + C7** | Chống "bụp" bật/tắt nguồn (O9). v2.1: đổi D5, R15 theo datasheet zener (#14) |
| Ký hiệu D1–D3 | Diode phân cực | Diode trong khối K6 | Đánh số lại theo Rev 2.0 |
