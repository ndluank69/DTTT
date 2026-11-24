# BƯỚC 4 — TÍNH TOÁN LINH KIỆN · v1.0

> Cập nhật: 2026-11-24 · Tham chiếu: `01_Input_v1.3`, `02_Output_v1.3`, `03_SoDoKhoi_v1.0`, `03_PhuongAn_v1.0`
> Script tính toán: tính bằng mô hình tay (tín hiệu nhỏ + DC). **Phải kiểm chứng lại bằng mô phỏng ở Bước 5.**

## 0. Sơ đồ nguyên lý dạng bảng kết nối

| Nút | Nối với |
|---|---|
| **VCC** (≈ 23,55 V) | J2(+) → F1 → D4 (1N5822) → VCC · C4 (+), C5 · R3 · Q1 (C) |
| **X** (bootstrap) | R3 ↔ R5 · C3 (+) |
| **B1** (base Q1) | R5 · Q1 (B) · anode D1 |
| Chuỗi phân cực | B1 → D1 → D2 → D3 → RV2 (biến trở chỉnh dòng tĩnh) → **B2** |
| **B2** (base Q2) | RV2 · Q2 (B) · Q3 (C) |
| **M** (điểm giữa ≈ 12,2 V) | R9 (→ Q1 E) · R10 (→ Q2 E) · C3 (−) · R1 · C2 (+) |
| **OUT** | C2 (−) · J3 (+) loa · R11 → C6 → GND (Zobel) |
| **B** (base Q3) | R1 (từ M) · R2 + RV1 (xuống GND) · R8 |
| Q3 (E) | R4 → GND |
| **IN** | J1 Tip → R6, J1 Ring → R7 → nút cộng → RV3 (âm lượng) đầu trên. RV3 đầu dưới → GND. RV3 con chạy → C1 (−) · C1 (+) → R8 → B |
| **GND** | J2(−), J1 Sleeve, C4 (−), C5, R2/RV1, R4, Q2 (C), J3 (−), C6. **Mass hình sao tại C4** |

## 1. Nguồn

| Đại lượng | Tính | Kết quả |
|---|---|---|
| Vcc sau diode chống ngược cực | 24 − 0,45 (1N5822 @ ~1 A) | **≈ 23,55 V** |
| Cầu chì F1 | Dòng trung bình ở 5 W ≈ 0,36 A, đỉnh 1,12 A | **T1,5 A** (loại chậm) |
| C4 lọc nguồn | Bù đỉnh dòng nhạc | **2200 µF / 35 V** + C5 100 nF |

## 2. Giới hạn biên độ và chọn điểm giữa

Giả định: Vce(sat) Darlington ≈ 1,0 V ở 1,1 A. Vbe Darlington ≈ 1,6 V ở 1,1 A.

| Phía | Giới hạn | Kết quả |
|---|---|---|
| Dương | V_M max = Vcc − Vce(sat) − I_pk·Re = 23,55 − 1,0 − 0,53 | 22,0 V |
| Âm | V_M min = (V_E,Q3 + Vce(sat),Q3) + Vbe,Q2 + I_pk·Re = 0,29 + 1,6 + 0,53 | 2,4 V |
| **Điểm giữa tối ưu** | (22,0 + 2,4) / 2 | **V_M = 12,2 V** |
| Biên độ đối xứng | ± 9,8 V (cần 8,9 V) | **P_clip ≈ 6,0 W** (dư ~20%) |
| Trường hợp xấu (Vbe = 2 V) | ± 9,4 V | ≈ 5,5 W, vẫn ≥ 5 W ✓ |

> Lệch điểm giữa 0,5 V sẽ làm mất 0,5 V biên độ. Vì vậy cần **biến trở RV1 để chỉnh V_M = 12,2 V** (mục 5).

## 3. Tầng khuếch đại điện áp Q3 + bootstrap

| Linh kiện | Tính | Chọn |
|---|---|---|
| Dòng Q3 | Phải ≥ 2 × dòng kích Q1 max (1,12 A / hFE 1000 = 1,12 mA) | **I_C3 ≈ 2,8 mA** |
| R3 + R5 | (Vcc − V_B1) / I_C3 = (23,55 − 13,35) / 2,9 mA = 3,5 kΩ | **R3 = R5 = 1,8 kΩ** → I_C3 = 2,83 mA |
| Áp trên C3 (bootstrap) | V_X − V_M = 18,45 − 12,2 | 6,3 V → **C3 = 100 µF / 35 V** |
| Tần số cắt bootstrap | 1 / (2π · (R3∥R5) · 100 µF) | 1,8 Hz ✓ |
| R4 (emitter Q3) | Nhỏ để V_E thấp (tăng biên độ âm), vẫn ổn định | **22 Ω** → V_E ≈ 0,06 V |
| Q3 | β cao để dòng base ít ảnh hưởng điểm giữa | **BC547C** (hFE 420–800, 45 V). Thay cho 2N3904 (hFE 100–300) |
| Công suất Q3 | 2,83 mA × 11 V | 31 mW ✓ (max 500 mW) |

Bootstrap: khi ngõ ra lên, C3 "kéo" điểm X lên theo, nên áp trên R5 gần như không đổi. Dòng ≈ 2,8 mA luôn sẵn để kích Q1, nhiều gấp 2,5 lần mức cần.

## 4. Phân cực AB (dòng tĩnh)

| Đại lượng | Tính | Kết quả |
|---|---|---|
| Dòng tĩnh mục tiêu | O7 | **I_q = 25 mA** |
| Áp cần giữa B1 và B2 | 2 × Vbe Darlington (@ 25 mA) + 2 × I_q × Re | 2,1–2,6 V (Vbe = 1,05–1,3 V tuỳ con) |
| 3 × 1N4148 @ 2,8 mA | 3 × 0,62 V | 1,86 V |
| RV2 cần | (2,1…2,6 − 1,86) / 2,83 mA | 93–269 Ω → **RV2 = trimmer 500 Ω** |
| Kiểm tra | V_Re = 25 mA × 0,47 Ω | **≈ 11,8 mV trên mỗi Re** |

> ⚠ **Khi cấp điện lần đầu, RV2 phải ở 0 Ω.** Sau đó tăng dần đến khi V_Re ≈ 11,8 mV. Đặt D1–D3 áp sát tản nhiệt để bù nhiệt.

## 5. Điểm giữa (hồi tiếp DC qua R1, R2)

Công thức: V_M = V_B · (1 + R1 / R2) + R1 · I_B3, với V_B = Vbe3 + I_C3 · R4 ≈ 0,71 V.

| Chọn | Giá trị | Lý do |
|---|---|---|
| R1 | **120 kΩ** | Đặt Av ≈ 15 (mục 6) |
| R2 cần | 120k × 0,71 / (12,2 − 0,71 − 0,57) ≈ 7,8 kΩ | |
| R2 + RV1 | **R2 = 6,8 kΩ + RV1 = trimmer 2 kΩ** (6,8–8,8 kΩ) | Bù sai số Vbe ± 30 mV và β 420–800 |
| Phạm vi chỉnh | V_M chỉnh được từ ~10,4 V đến ~14,7 V | Luôn chỉnh được về 12,2 V ✓ |

## 6. Hệ số khuếch đại và mạch vào

Mô hình: hồi tiếp song song qua R1. Nguồn L = R qua 2 × 10 kΩ (Thevenin 5 kΩ), biến trở RV3, R8 = 1 kΩ, độ lợi vòng hở A_ol ≈ 240.

| Phương án biến trở | Av (jack → loa) | P với 0,5 Vrms | Vặn 75% | Vặn 50% |
|---|---|---|---|---|
| A100K, R1 = 100k | 14,3 | 6,4 W | −18 dB | −25 dB |
| **A10K, R1 = 120k** ✅ | **15,3** (15,1–17,1) | 7,3 W | **−5,5 dB** | **−14 dB** |

→ **Chọn RV3 = A10K (log).** A100K tuy đủ hệ số khuếch đại nhưng âm lượng giảm gần hết chỉ trong 1/4 vòng vặn đầu, rất khó chỉnh. Vấn đề #8 đã xử lý xong.

| Linh kiện | Giá trị | Kiểm tra |
|---|---|---|
| R6, R7 (cộng L+R) | 10 kΩ | Trở kháng vào mỗi kênh ≥ 10 kΩ ✓ |
| R8 (R_vào) | 1 kΩ | Giới hạn dòng, cách ly C1 |
| C1 | **10 µF / 25 V** điện phân, cực (+) về phía R8 (vì nút B có DC ≈ 0,7 V) | f_c = 1/(2π·4,3k·10µ) ≈ 3,7 Hz ✓ |
| Av ở 0,3 Vrms | 0,3 × 15,3 = 4,6 Vrms | ≈ 2,6 W |

## 7. Tầng công suất và ngõ ra

| Linh kiện | Tính | Chọn |
|---|---|---|
| Q1 / Q2 | 1,12 A đỉnh, Vce ≤ 24 V, hFE ≥ 1000 | **TIP122 / TIP127** (100 V, 5 A, 65 W) |
| R9, R10 (Re) | P = (I_pk/2)² · 0,47 = 0,15 W | **0,47 Ω / 2 W** |
| Tiêu tán max mỗi con | (Vcc/2)² / (π²·8) | **1,76 W** |
| Tản nhiệt | Vỏ < 60 °C ở 35 °C | **Riêng mỗi con ≤ 14 °C/W**, hoặc **chung ≤ 7 °C/W** |
| Nhiệt độ mối nối | 60 + 1,76 × (1,92 + 1,0) | ≈ 65 °C ✓ (max 150 °C) |
| C2 (tụ ra) | f_c = 1/(2π·8·C2) | **2200 µF / 35 V** → 9 Hz |
| Zobel R11 + C6 | | **10 Ω / 0,5 W + 100 nF film** |

> ⚠ Vỏ (tab) của TIP122 nối Vcc, vỏ TIP127 nối GND. Nếu dùng **chung một tản nhiệt** thì **bắt buộc có đệm cách điện** (mica/silicon) và ống lót nhựa cho vít.

## 8. Tổng hợp thay đổi so với `03_PhuongAn_v1.0` (giá trị sơ bộ)

| Mục | Sơ bộ | Chốt sau tính toán | Lý do |
|---|---|---|---|
| Q3 | 2N3904 | **BC547C** | β cao, điểm giữa ít lệch |
| R3a, R3b | 1 kΩ | **1,8 kΩ** (R3, R5) | Chọn I_C3 = 2,8 mA, giảm tiêu tán |
| Phân cực | 3 × 1N4148 + 200 Ω | 3 × 1N4148 + **500 Ω** (RV2) | 200 Ω không đủ nếu Vbe Darlington lớn |
| R2 | — | **6,8 kΩ + trimmer 2 kΩ** (RV1) | Chỉnh điểm giữa đúng 12,2 V |
| Biến trở âm lượng | A100K | **A10K** | Đường vặn đều hơn |
| R1 / R_vào | Av ≈ 15 | **120 kΩ / 1 kΩ** | Av ≈ 15,3 |
| C1 | 1 µF film | **10 µF điện phân** | Trở kháng nút vào thấp (vài kΩ) |
| R4 | 100 Ω | **22 Ω** | Tăng biên độ âm và độ lợi vòng hở |

## 9. Quy trình cấp điện lần đầu (dùng cho Bước 6, 9)

1. RV2 (dòng tĩnh) ở **0 Ω**. RV1 ở giữa. Tải là **điện trở 8 Ω / 10 W**, chưa gắn loa.
2. Đo VCC–GND bằng đồng hồ: không được chạm mạch.
3. Cấp nguồn qua bóng đèn 12 V/21 W nối tiếp (hoặc nguồn có hạn dòng 0,3 A).
4. Chỉnh **RV1** sao cho **V_M = 12,2 V**.
5. Tăng **RV2** dần đến khi **V_Re ≈ 11,8 mV** (I_q ≈ 25 mA).
6. Chạy 30 phút, đo lại V_Re. Nếu tăng dần thì là trôi nhiệt: kiểm tra tiếp xúc nhiệt của D1–D3.
7. Bỏ bóng đèn, thử sine 1 kHz, rồi mới gắn loa.

## 10. Vấn đề còn mở

- **#9 – Tiếng "bụp" khi bật nguồn:** C2 nạp qua loa khi V_M tăng từ 0 lên 12 V. Kiểm tra bằng mô phỏng quá độ ở Bước 5. Nếu lớn thì thêm mạch khởi động mềm hoặc relay trễ cho loa.
