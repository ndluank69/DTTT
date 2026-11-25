# BƯỚC 5 — KIỂM TRA MỞ RỘNG · v2.2

> Cập nhật: 2026-11-25 · Mạch: nguyên lý **Rev 2.2** · Bổ sung cho `05_KetQuaMoPhong_v2.2.md`
> Script: `File/05_KiemTraBien_v2.2.py` (chạy sau `05_ChayMoPhong_v2.2.py`, khoảng 50 s) · Số liệu: `KetQua/05_KiemTraBien_v2.2.json`
> Bản trước: `99_LuuTru/05/05_KiemTraBien_v2.1.md` (Rev 2.1, phát hiện #15)

## 0. Tóm tắt

| # | Hạng mục | Kết quả |
|---|---|---|
| 0 | Bộ mô phỏng chính v2.2 | Không lỗi. Netlist KiCad Rev 2.2 khớp 28/28 nút, ERC 0 lỗi ✅ |
| 1 | Ứng suất linh kiện (xấu nhất) | Mọi linh kiện dưới định mức. Cao nhất: C4 71% áp, R17 60% công suất ✅ |
| 2 | Tụ hoá bị phân cực ngược khi bật/tắt | Không ✅ |
| 3 | Tải thực tế (loa cảm kháng, hở tải, tải có tụ) | Không dao động ✅. Trở kháng ra 1,58 Ω (hệ số damping 5,1), ghi nhận |
| 4 | 5 W ở 20 Hz / 1 kHz / 20 kHz | THD 0,58 / 0,51 / 0,76% ✅ |
| 5 | Gợn nguồn 100 mVpp 100 Hz → ù trên loa | 0,21 mV đỉnh (−48 dB) → không nghe thấy ✅ |
| 6a | Sai số Q4, TIP122/127, R12, R13 → RV2 chỉnh I_q = 25 mA | Đạt 8/8 góc (RV2 cần 67–381 Ω) ✅ |
| 6b | Sai số BC547C, R1, R2 → RV1 chỉnh V_M = 12,2 V | Rev 2.2 (R2 6,2k + RV1 5k): phủ mọi góc ✅ (Rev 2.1 không đạt → #15, đã sửa) |

## 1. Ứng suất linh kiện

Điều kiện xấu nhất: nguồn 25,2 V (+5%), vào 1 Vrms âm lượng max (xén nặng) ở 1 kHz và 20 kHz, và trạng thái tĩnh.

| Linh kiện | Giá trị xấu nhất | Định mức (BOM / datasheet) | Tỉ lệ |
|---|---|---|---|
| R17 (150 Ω) | 0,60 W | 1 W | 60% |
| R9, R10 (0,47 Ω) | 0,39 W | 2 W | 20% |
| R11 (Zobel, ở 20 kHz xén) | 0,21 W | 0,5 W | 41% |
| R3, R14 | 64 / 60 mW | 0,25 W | 26 / 24% |
| C4, C5 | 24,9 V | 35 / 50 V | 71 / 50% |
| C2 / C3 / C7 / C1 | 13,2 / 6,8 / 17,1 / 0,74 V | 35 / 35 / 35 / 25 V | ≤ 49% |
| Q1 / Q2 (TIP122 / TIP127) | V_CE 23,5 V · I_C 1,59 A · P tb 0,84 / 1,43 W | 100 V · 5 A · 65 W (Tc 25 °C) | ≤ 32% |
| Q3 (BC547C) | V_CE 25,2 V · 4,6 mA · 35 mW | 45 V · 100 mA · 500 mW | 56% áp |
| Q4 (BD139) | 2,4 V · 4,6 mA · 7 mW | 80 V · 1,5 A | < 5% |
| Q6 (BC547C) | 15 mA · 11 mW | 100 mA · 500 mW | 15% |
| D4 (1N5822) | 0,62 A trung bình | 3 A | 21% |
| D3 / D2 (1N4148) ngược | 24,1 / 7,4 V | 100 V | 24% |
| D5 (BZX55C16) | 1,7 mW | 500 mW | < 1% |

## 2. Tụ hoá khi bật / tắt nguồn

Áp thấp nhất (cực + trừ cực −) trên C1, C2, C3, C4, C7 trong 3 trường hợp bật nguồn, rút adapter, adapter tắt từ từ: **≥ 0 V** ở mọi lúc. Không có tụ nào bị phân cực ngược.

## 3. Tải thực tế — ổn định

Xung vuông 10 kHz, ngõ ra ≈ 2 V đỉnh. Hình: `KetQua/05_KiemTraBien_Tai_v2.2.png`.

| Tải | Đỉnh so với mức phẳng | Năng lượng phổ > 1 MHz | Nhận xét |
|---|---|---|---|
| 8 Ω | +0,4% | 0,9% | Chuẩn |
| Hở tải | +0,2% | 0,8% | Ổn định |
| 8 Ω // 1 µF | +0,4% | 0,1% | Ổn định |
| Mô hình loa (6,5 Ω + 0,5 mH + cộng hưởng 60 Hz) | +6,7% | 0,9% | **Không phải dao động**: không có rung, sườn nghiêng do trở kháng loa đổi theo tần số |

**Trở kháng ra** ở 1 kHz: **1,58 Ω** (hệ số damping 5,1). Mạch hồi tiếp song song một tầng nên độ lợi vòng không lớn. Hệ quả: đáp ứng trên loa thật lệch khoảng −0,3 dB đến +1,1 dB theo trở kháng loa (6,5–30 Ω). Không vi phạm Output nào, chỉ ghi nhận.

## 4. Công suất theo tần số

| Tần số | Vào (âm lượng max) | Ra | THD |
|---|---|---|---|
| 20 Hz | 0,443 Vrms | 5,00 W | 0,58% |
| 1 kHz | 0,403 Vrms | 4,99 W | 0,51% |
| 20 kHz | 0,405 Vrms | 5,00 W | 0,76% |

## 5. Gợn nguồn → tiếng ù (O9)

Adapter 24 V có gợn 100 mVpp ở 100 Hz → trên loa còn **0,21 mV đỉnh** (−48 dB). Với loa 87 dB/W/m, mức này tương đương khoảng 2 dB SPL, không nghe thấy.

## 6. Sai số linh kiện — khả năng chỉnh trimmer

### 6a. Dòng tĩnh (RV2) ✅

Góc thử: Vbe BD139 ±30 mV, Vbe TIP122/127 ±36 mV, R12/R13 ±5%. Cả 8/8 góc chỉnh được I_q = 25 mA, RV2 cần **67–381 Ω** (trong 0–500 Ω). RV2 = 500 Ω luôn cho I_q < 2,3 mA, nên vị trí bật lần đầu vẫn an toàn.

### 6b. Điểm giữa (RV1) ✅ (đã sửa ở Rev 2.2, vấn đề #15)

Model BC547C được hiệu chỉnh (IS, BF) để ra đúng các góc datasheet ST (Vbe(on) 0,58–0,70 V, hFE 420–800 @ 2 mA). Với mỗi góc, tính R2 + RV1 cần để V_M = 12,2 V (R1, R2 sai số ±1%):

| BC547C | R2 + RV1 cần |
|---|---|
| Model LTspice gốc (hFE 273, dùng đến v2.1) | 8,54–8,90 kΩ |
| Điển hình (0,66 V, hFE 600, model chính từ v2.2) | 7,81–8,13 kΩ |
| Vbe 0,58 V, hFE 420 | 7,06–7,36 kΩ |
| Vbe 0,58 V, hFE 800 | **6,83**–7,12 kΩ |
| Vbe 0,70 V (model chỉ đạt hFE 333, lệch về phía an toàn) | ≤ **8,93** kΩ |
| **Cần phủ** | **6,83–8,93 kΩ** |
| Rev 2.1: R2 7,5k + RV1 2k | 7,43–9,58 kΩ ✗ |
| **Rev 2.2: R2 6,2k + RV1 5k** | **6,14–11,26 kΩ ✓** (dư 0,7 kΩ phía dưới, 2,3 kΩ phía trên) |

BC547C điển hình cần RV1 ≈ 1,77 kΩ (35% hành trình). Góc xấu cần 0,7–2,7 kΩ (14–55%).
