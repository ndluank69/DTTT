# BƯỚC 5 — KẾT QUẢ MÔ PHỎNG · v2.2

> Cập nhật: 2026-11-25 · Mạch: `04_SoDoNguyenLy/KiCad/KhuechDai5W.kicad_sch` **Rev 2.2**
> Tham chiếu: `01_Input_v1.5`, `02_Output_v1.3`, `04_TinhToan_v2.2` · Kiểm tra mở rộng: `05_KiemTraBien_v2.2.md`
> Công cụ: ngspice 45.2 (libngspice của KiCad 9.0.8), điều khiển bằng `File/05_ChayMoPhong_v2.2.py`
> Bản trước: `99_LuuTru/05/05_KetQuaMoPhong_v2.1.md`, `v2.0`, `v1.0`

## 0. Lịch sử sửa đổi

| Rev | Vấn đề | Sửa | Kết quả |
|---|---|---|---|
| 2.0 | RV1 sát mép (#11) · I_q trôi nhiệt/nguồn (#12) · bụp 9,2 V (#9) | R2 7,5k · nhân Vbe Q4 · relay trễ loa K6 | ✅ |
| 2.1 | Sai số zener làm relay hẹp biên adapter (#14) | D5 → BZX55C16, R15 → 68k | Adapter tối thiểu 19,1–20,7 V ✅ |
| **2.2** | RV1 không chỉnh được V_M với BC547C có Vbe thấp (#15) | **R2 → 6,2k, RV1 → 5k** | Phủ mọi góc sai số datasheet ✅ |

**Đổi model ở v2.2:** model BC547C (thư viện LTspice) cho hFE = 273, dưới mức tối thiểu 420 của datasheet. Model được hiệu chỉnh về giá trị **điển hình** theo datasheet ST (Vbe 0,66 V, hFE 600 @ 2 mA). Các góc sai số được quét trong `05_KiemTraBien_v2.2`.

## 1. Cách dựng mô phỏng

| Mục | Cách làm |
|---|---|
| Netlist | `File/05_MachChinh_v2.2.cir`. **Đối chiếu tự động với netlist KiCad Rev 2.2: 28/28 nút khớp**, ERC 0 lỗi |
| TIP122 / TIP127 | Model chính hãng onsemi |
| BC547C (Q3, Q5, Q6) | Model LTspice **hiệu chỉnh theo datasheet** (IS = 1,68e-14, BF = 1233 → Vbe 0,66 V, hFE 600) |
| BD139 (Q4) | Model hiệu chỉnh (Vbe 0,60 V @ 2 mA); model onsemi sai ở dòng nhỏ |
| 1N4148, 1N5822, BZX55C16 | Như v2.1 |
| Relay K1 | Cuộn 1 600 Ω, hút ≥ 18 V, nhả ≤ 2,4 V (đã đối chiếu datasheet Songle) |
| Nguồn, tải | Sine vào Tip và Ring, adapter lý tưởng, loa = 8 Ω |

**Chỉnh trimmer** theo quy trình `04_TinhToan_v2.2` §9: **RV1 = 1 770 Ω** (35% hành trình), **RV2 = 212 Ω** (42%).

**Chạy lại:** trong `05_MoPhong/File/` chạy `python3 05_ChayMoPhong_v2.2.py` (khoảng 30 s), rồi `python3 05_KiemTraBien_v2.2.py` (khoảng 50 s).

## 2. Điểm làm việc DC (24 V, sau khi chỉnh)

| Đại lượng | Tính toán | Mô phỏng |
|---|---|---|
| VCC sau D4 | 23,55 V (ở 1 A) | 23,70 V (tĩnh) |
| V_M | 12,2 V | 12,20 V |
| V_X (bootstrap) | 18,45 V | 18,53 V |
| I_C3 | 2,83 mA | 2,89 mA |
| V_B1 − V_B2 | 2,31 V | 2,31 V |
| I_q (Q1 / Q2) | 25 mA | 25,0 / 24,9 mA |
| Dòng tĩnh từ nguồn | ≈ 45 mA | 44,6 mA |

Trước khi chỉnh (RV1 ở giữa = 2,5 kΩ, RV2 = 500 Ω): V_M = 11,45 V, I_q = 0,5 mA. Phạm vi chỉnh V_M: 9,47–14,72 V.

## 3. Bảng kết quả so với Output

| Output | Yêu cầu (`02_Output_v1.3`) | Lý thuyết | Mô phỏng | Sai số | Đạt? |
|---|---|---|---|---|---|
| O1 | 5 W chưa xén, 0,5 Vrms, chỉnh âm lượng | 5 W, P_clip ≈ 6,0 W | **5,00 W**, 8,94 V đỉnh, THD **0,49%** (âm lượng 86%). P_xén (THD 1%) = **6,16 W** | P_xén +2,7% | ✅ |
| O2 | Av ≈ 15 ±20% | 15,3 | **14,9** | −2,7% | ✅ |
| O3 | 20 Hz – 20 kHz, ≤ 3 dB | — | −3 dB: **9,1 Hz – 257 kHz**. 20 Hz: −0,72 dB; 20 kHz: −0,04 dB | — | ✅ |
| O4 | V_M = 12 V ±1 V | 12,2 V | **12,20 V** (RV1 35%). Chưa chỉnh: 11,45 V | — | ✅ |
| O5 | Xén đều hai phía | ±9,8 V | Vào 1 Vrms: **+9,86 / −10,34 V** (lệch 0,48 V) | 4,7% | ✅ (gần đều) |
| O6 | Không méo giao điểm | — | I_q 25 mA: THD **0,36%**. Đối chứng RV2 = 500 Ω: 18,0% | — | ✅ |
| O7 | I_q 20–30 mA, không tăng theo nhiệt | 25 mA | 25 °C **25,0** · 40 °C **20,9** · 60 °C 16,6 · 80 °C 13,5 mA. Nguồn 22,8 / 25,2 V: 20,3 / 29,9 mA | −0,24 mA/°C | ✅ |
| O8 | Transistor < 60 °C | 1,76 W/con | Ở 5 W: Q1 1,49 W, Q2 1,75 W | khớp | ⏸ Đo ở Bước 6/9 |
| O9 | Không "bụp" bật/tắt, không ù | — | Bật: **21 mV** (relay đóng 1,99 s). Rút adapter: nhả 3,3 ms, 0,5 mV. Tắt từ từ: nhả 149 ms, 43 mV. Ù do gợn nguồn: 0,21 mV | — | ✅ |

### Các trường hợp biên

| Trường hợp | Kết quả |
|---|---|
| Input min 0,3 Vrms, âm lượng max | 2,77 W, THD 0,54%, Av 15,7 |
| Input 0,5 Vrms, âm lượng max | 7,08 W, THD 4,3% (bắt đầu xén) → vặn âm lượng ≈ 86% cho 5 W sạch |
| Input max 1 Vrms | Xén, THD 26% → dùng biến trở hạ |
| Nguồn 22,8 V | P_xén **5,17 W** ≥ 5 W ✓ · V_M 12,01 V · I_q 20,3 mA |
| Nguồn 25,2 V | P_xén 6,58 W · V_M 12,39 V · I_q 29,9 mA |
| Adapter tối thiểu cho relay | 19,1–20,7 V theo sai số zener (khối K6 không đổi so với v2.1) |
| Dòng nguồn ở 5 W | 0,396 A, hiệu suất toàn mạch 53% |
| Trở kháng vào / ổn định | 12,6 kΩ mỗi kênh · xung vuông vọt lố 0,4%, không dao động |

## 4. Vấn đề còn lại

- **Xén lệch nhẹ** 0,48 V (phía dương xén trước). Ở nguồn 22,8 V, P_xén còn 5,17 W, chỉ dư 3%. Khi làm nguyên mẫu, nếu adapter yếu, có thể chỉnh V_M ≈ 12,4 V để hai phía xén đều.
- **Model BD139** là giả định, phải đo I_q theo nhiệt ở Bước 6 (#13).
- **Trở kháng ra 1,58 Ω** (ghi nhận, #16).

## 5. Hình kết quả (`KetQua/`)

`05_VaoRa_5W_v2.2.png` · `05_XenDinh_1Vrms_v2.2.png` · `05_DapUngTanSo_v2.2.png` · `05_THD_CongSuat_v2.2.png` · `05_MeoGiaoDiem_v2.2.png` · `05_XungVuong_10kHz_v2.2.png` · `05_BatNguon_v2.2.png` · `05_TatNguon_v2.2.png` · `05_KiemTraBien_Tai_v2.2.png` · số liệu `05_SoLieu_v2.2.json`, `05_KiemTraBien_v2.2.json`

## 6. Giới hạn của mô phỏng

- Tụ lý tưởng, adapter lý tưởng. Nhiệt độ đặt đồng đều cho mọi linh kiện, không mô phỏng tự nóng. O8 phải đo thực tế.
- Relay chưa có thời gian hút/nhả cơ khí và độ nảy tiếp điểm.
