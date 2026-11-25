# BƯỚC 5 — KIỂM TRA MỞ RỘNG · v2.1

> Cập nhật: 2026-11-25 · Mạch: nguyên lý **Rev 2.1** · Bổ sung cho `05_KetQuaMoPhong_v2.1.md`
> Script: `File/05_KiemTraBien_v2.1.py` (chạy sau `05_ChayMoPhong_v2.1.py`, khoảng 50 s) · Số liệu: `KetQua/05_KiemTraBien_v2.1.json`

## 0. Tóm tắt

| # | Hạng mục | Kết quả |
|---|---|---|
| 0 | Chạy lại bộ mô phỏng chính v2.1 | Không lỗi, 168/168 đại lượng trùng bản đã chốt. Netlist KiCad Rev 2.1 vẫn khớp 28/28 nút, ERC 0 lỗi ✅ |
| 1 | Ứng suất linh kiện (xấu nhất) | Mọi linh kiện dưới định mức. Cao nhất: C4 71% áp, R17 60% công suất ✅ |
| 2 | Tụ hoá bị phân cực ngược khi bật/tắt | Không ✅ |
| 3 | Tải thực tế (loa cảm kháng, hở tải, tải có tụ) | Không dao động ✅. Trở kháng ra 1,74 Ω (hệ số damping 4,6), ghi nhận |
| 4 | 5 W ở 20 Hz / 1 kHz / 20 kHz | THD 0,54 / 0,44 / 0,73% ✅ |
| 5 | Gợn nguồn 100 mVpp 100 Hz → ù trên loa | 0,22 mV đỉnh (−47 dB) → không nghe thấy ✅ |
| 6a | Sai số Q4, TIP122/127, R12, R13 → RV2 chỉnh I_q = 25 mA | Đạt 8/8 góc (RV2 cần 67–381 Ω) ✅ |
| **6b** | **Sai số BC547C, R1, R2 → RV1 chỉnh V_M = 12,2 V** | **Không đạt** với BC547C có Vbe thấp ❌ → vấn đề **#15** |

## 1. Ứng suất linh kiện

Điều kiện xấu nhất: nguồn 25,2 V (+5%), vào 1 Vrms âm lượng max (xén nặng) ở 1 kHz và 20 kHz, và trạng thái tĩnh.

| Linh kiện | Giá trị xấu nhất | Định mức (BOM / datasheet) | Tỉ lệ |
|---|---|---|---|
| R17 (150 Ω) | 0,60 W | 1 W | 60% |
| R9, R10 (0,47 Ω) | 0,39 W | 2 W | 20% |
| R11 (Zobel, ở 20 kHz xén) | 0,20 W | 0,5 W | 40% |
| R3, R14 | 64 / 60 mW | 0,25 W | 26 / 24% |
| C4, C5 | 24,9 V | 35 / 50 V | 71 / 50% |
| C2 / C3 / C7 / C1 | 13,2 / 6,8 / 17,2 / 0,76 V | 35 / 35 / 35 / 25 V | ≤ 49% |
| Q1 / Q2 (TIP122 / TIP127) | V_CE 23,5 V · I_C 1,59 A · P tb 0,85 / 1,44 W | 100 V · 5 A · 65 W (Tc 25 °C) | ≤ 32% |
| Q3 (BC547C) | V_CE 25,2 V · 4,6 mA · 35 mW | 45 V · 100 mA · 500 mW | 56% áp |
| Q4 (BD139) | 2,4 V · 4,6 mA · 7 mW | 80 V · 1,5 A | < 5% |
| Q6 (BC547C) | 15 mA · 11 mW | 100 mA · 500 mW | 15% |
| D4 (1N5822) | 0,63 A trung bình | 3 A | 21% |
| D3 / D2 (1N4148) ngược | 24,1 / 7,4 V | 100 V | 24% |
| D5 (BZX55C16) | 1,7 mW | 500 mW | < 1% |

## 2. Tụ hoá khi bật / tắt nguồn

Áp thấp nhất (cực + trừ cực −) trên C1, C2, C3, C4, C7 trong 3 trường hợp bật nguồn, rút adapter, adapter tắt từ từ: **≥ 0 V** ở mọi lúc. Không có tụ nào bị phân cực ngược.

## 3. Tải thực tế — ổn định

Xung vuông 10 kHz, ngõ ra ≈ 2 V đỉnh. Hình: `KetQua/05_KiemTraBien_Tai_v2.1.png`.

| Tải | Đỉnh so với mức phẳng | Năng lượng phổ > 1 MHz | Nhận xét |
|---|---|---|---|
| 8 Ω | +0,4% | 0,9% | Chuẩn |
| Hở tải | +0,2% | 0,8% | Ổn định |
| 8 Ω // 1 µF | +0,4% | 0,1% | Ổn định |
| Mô hình loa (6,5 Ω + 0,5 mH + cộng hưởng 60 Hz) | +7,4% | 0,9% | **Không phải dao động**: không có rung, sườn nghiêng do trở kháng loa đổi theo tần số |

**Trở kháng ra** ở 1 kHz: **1,74 Ω** (hệ số damping 4,6). Mạch hồi tiếp song song một tầng nên độ lợi vòng không lớn. Hệ quả: đáp ứng trên loa thật lệch khoảng −0,3 dB đến +1,2 dB theo trở kháng loa (6,5–30 Ω). Không vi phạm Output nào, chỉ ghi nhận.

## 4. Công suất theo tần số

| Tần số | Vào (âm lượng max) | Ra | THD |
|---|---|---|---|
| 20 Hz | 0,451 Vrms | 4,99 W | 0,54% |
| 1 kHz | 0,412 Vrms | 5,01 W | 0,44% |
| 20 kHz | 0,413 Vrms | 5,01 W | 0,73% |

## 5. Gợn nguồn → tiếng ù (O9)

Adapter 24 V có gợn 100 mVpp ở 100 Hz → trên loa còn **0,22 mV đỉnh** (−47 dB). Với loa 87 dB/W/m, mức này tương đương khoảng 2 dB SPL, không nghe thấy.

## 6. Sai số linh kiện — khả năng chỉnh trimmer

### 6a. Dòng tĩnh (RV2) ✅

Góc thử: Vbe BD139 ±30 mV, Vbe TIP122/127 ±36 mV, R12/R13 ±5%. Cả 8/8 góc chỉnh được I_q = 25 mA, RV2 cần **67–381 Ω** (trong 0–500 Ω). RV2 = 500 Ω luôn cho I_q < 2,3 mA, nên vị trí bật lần đầu vẫn an toàn.

### 6b. Điểm giữa (RV1) ❌ — vấn đề #15

**Phát hiện:** model BC547C (thư viện LTspice) cho **hFE = 273** ở 2 mA. Datasheet ST quy định BC547C có **hFE 420–800, Vbe(on) 0,58–0,70 V**. Thiết kế R2 + RV1 ở Rev 2.0/2.1 được chỉnh theo model này, tức là theo một con BC547C "yếu" hơn thực tế.

Model được hiệu chỉnh (IS, BF) để ra đúng các góc datasheet. Với mỗi góc, tính R2 + RV1 cần để V_M = 12,2 V (R1, R2 sai số ±1%):

| BC547C | R2 + RV1 cần |
|---|---|
| Model gốc (hFE 273) | 8,54–8,90 kΩ |
| Điển hình (0,66 V, hFE 600) | 7,81–8,13 kΩ |
| Vbe 0,58 V, hFE 420 | 7,06–7,36 kΩ |
| Vbe 0,58 V, hFE 800 | **6,83–7,12 kΩ** |
| Vbe 0,70 V | ≤ 8,93 kΩ |
| **Cần phủ** | **6,83–8,93 kΩ** |
| Rev 2.1: R2 7,5k + RV1 2k | 7,43–9,58 kΩ ✗ (thiếu phía dưới) |

→ Với một con BC547C có Vbe thấp, **không chỉnh được V_M lên 12,2 V**. Ví dụ ở góc 0,58 V / hFE 800, vặn RV1 về 0 Ω, V_M cũng chỉ lên được ≈ 11,5 V (thiếu ≈ 0,7 V). Hệ quả: phía âm xén sớm, biên độ đối xứng còn ≈ ±9,1 V, nên P_xén còn ≈ 5,2 W, sát ngưỡng O1 (5 W).

**Đề xuất (Rev 2.2, chỉ đổi giá trị):** **R2 = 6,2 kΩ, RV1 = trimmer 5 kΩ (3296W-502)**. Khoảng chỉnh 6,14–11,26 kΩ phủ hết 6,83–8,93 kΩ. Con điển hình cần RV1 ≈ 1,8 kΩ (35% hành trình), góc xấu nhất 0,7–2,7 kΩ (14–55%).

Phương án không đạt:
- R2 6,8k + RV1 2k: 6,73–8,87 kΩ, thiếu phía trên.
- R2 6,2k + RV1 2k: thiếu phía trên.
- R2 6,8k + RV1 5k: thiếu phía dưới khi tính sai số 1%.

> Ghi chú: các kết quả khác của bộ mô phỏng chính (Av, THD, P_xén) dùng model hFE 273, tức là β thấp hơn thực tế. Với β thật cao hơn, độ lợi vòng hở tăng, nên THD thực tế bằng hoặc thấp hơn mô phỏng. Các kết quả này vẫn ở phía an toàn.
