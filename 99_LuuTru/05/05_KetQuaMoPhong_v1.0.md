# BƯỚC 5 — KẾT QUẢ MÔ PHỎNG · v1.0

> Cập nhật: 2026-11-25 · Mạch: `04_SoDoNguyenLy/KiCad/KhuechDai5W.kicad_sch` Rev 1.0
> Tham chiếu: `01_Input_v1.3`, `02_Output_v1.3`, `04_TinhToan_v1.0`
> Công cụ: ngspice 45.2 (libngspice của KiCad 9.0.8), điều khiển bằng `File/05_ChayMoPhong_v1.0.py`

## 1. Cách dựng mô phỏng

| Mục | Cách làm |
|---|---|
| Netlist | Xuất từ sơ đồ KiCad bằng `kicad-cli`, giữ nguyên tên nút: `File/05_MachChinh_v1.0.cir` |
| TIP122 / TIP127 | **Model chính hãng onsemi** (Darlington macro model): `File/Models/TIP122.lib`, `TIP127.lib` |
| BC547C, 1N4148 | Model chuẩn (Philips / thư viện LTspice): `File/Models/05_ThuVienModel_v1.0.lib` |
| 1N5822 | Model hiệu chỉnh theo datasheet (VF ≈ 0,38 V @ 1 A, 0,525 V @ 3 A) |
| Jack vào J1 | Hai nguồn sine giống nhau vào Tip (L) và Ring (R), trở kháng nguồn 0 Ω |
| Adapter J2 | Nguồn DC lý tưởng 24 V (22,8 / 25,2 V khi thử biên ±5%) |
| Loa | Điện trở **8 Ω** (đúng điều kiện đo O1) |
| Cầu chì F1 | 0,05 Ω. TP, PWR_FLAG bỏ qua |
| Biến trở âm lượng RV3 | `VOL` = tỉ lệ chia áp của con chạy (1 = max) |

**Chỉnh trimmer giống quy trình cấp điện lần đầu** (`04_TinhToan` §9): script tự dò RV1 để V_M = 12,2 V, rồi RV2 để I_q = 25 mA, lặp 4 vòng.

| Trimmer | Tính toán (§4, §5) | Mô phỏng | Ghi chú |
|---|---|---|---|
| RV1 (2 kΩ) | ≈ 1,0 kΩ (giữa hành trình) | **1 921 Ω (96% hành trình)** | ⚠ Sát mép, xem vấn đề A |
| RV2 (500 Ω) | 93–269 Ω | **154 Ω** | ✓ |

**Cách chạy lại:** trong `05_MoPhong/File/` chạy `python3 05_ChayMoPhong_v1.0.py` (cần numpy, matplotlib). Mất khoảng 20 giây. Các file `05_MoPhong_*_v1.0.cir` cũng chạy độc lập được bằng `ngspice` (nếu đã cài) hoặc mở bằng KiCad Simulator.

## 2. Điểm làm việc DC (nguồn 24 V, sau khi chỉnh)

| Đại lượng | Tính toán | Mô phỏng | Sai số |
|---|---|---|---|
| VCC sau D4 | 23,55 V (ở 1 A) | 23,71 V (lúc tĩnh) | dòng nhỏ nên sụt áp ít hơn |
| V_M (điểm giữa) | 12,2 V | 12,20 V | — (đã chỉnh) |
| V_X (bootstrap) | 18,45 V | 18,53 V | +0,4% |
| I_C3 | 2,83 mA | 2,90 mA | +2,5% |
| V_B1 − V_B2 | 2,1–2,6 V | 2,31 V | trong khoảng |
| I_q (dòng tĩnh) | 25 mA | 25,0 / 24,9 mA (Q1 / Q2) | — (đã chỉnh) |
| Dòng tĩnh từ nguồn | 30–40 mA (`01_Input` I2) | 27,8 mA | thấp hơn ước lượng một chút |

Trước khi chỉnh (RV1 ở giữa = 1 kΩ, RV2 = 0): V_M = 13,20 V, I_q = 0,5 mA.

## 3. Bảng kết quả so với Output

| Output | Yêu cầu (`02_Output_v1.3`) | Lý thuyết | Mô phỏng | Sai số | Đạt? |
|---|---|---|---|---|---|
| O1 | 5 W chưa xén (8,9 V đỉnh), 0,5 Vrms, chỉnh âm lượng | 5 W, P_clip ≈ 6,0 W | **5,00 W**, 8,94 V đỉnh, THD 0,53% (âm lượng 87%). P_xén (THD 1%) = **6,30 W** | P_xén +5% | ✅ |
| O2 | Av ≈ 15 ±20% (12–18) | 15,3 | **14,8** (AC, 1 kHz) | −3,3% | ✅ |
| O3 | 20 Hz – 20 kHz, ≤ 3 dB | f_c ≈ 3,7 Hz (C1), 9 Hz (C2) | −3 dB: **8,7 Hz – 245 kHz**. Tại 20 Hz: −0,67 dB, 20 kHz: −0,04 dB | — | ✅ |
| O4 | V_M = 12 V ±1 V | 12,2 V | **12,20 V** sau chỉnh RV1. Nhưng RV1 phải vặn tới 96% | — | ⚠ Đạt, biên chỉnh quá hẹp |
| O5 | Xén đều hai phía | ±9,8 V | Vào 1 Vrms: **+9,96 V / −10,42 V** (lệch 0,46 V) | 4,5% | ✅ (gần đều) |
| O6 | Không méo giao điểm | — | I_q = 25 mA: THD **0,61%**, sine liền mạch. Đối chứng RV2 = 0: THD 18,2%, thấy rõ "bậc" | — | ✅ |
| O7 | I_q 20–30 mA, **không tăng theo nhiệt** | 25 mA | 25 °C: **25,0 mA** · 40 °C: 31,5 · 60 °C: **41,0** · 80 °C: 51,1 mA | +0,47 mA/°C | ❌ |
| O8 | Transistor < 60 °C | 1,76 W/con (max) | Tiêu tán ở 5 W: Q1 1,44 W, Q2 1,68 W | khớp | ⏸ Đo ở Bước 6/9 |
| O9 | Không "bụp" lớn khi bật/tắt | — | Bật nguồn: **9,17 V đỉnh (1,15 A) trên loa** tại t = 33 ms, năng lượng 279 mJ | — | ❌ (vấn đề #9) |

### Các trường hợp biên

| Trường hợp | Điều kiện | Kết quả | Nhận xét |
|---|---|---|---|
| Input min | 0,3 Vrms, âm lượng max | 2,74 W, THD 0,62%, Av 15,6 | Khớp ghi chú `02_Output` §3 (≈ 2,5 W) |
| Input danh định | 0,5 Vrms, âm lượng max | 7,10 W, THD 3,7% (bắt đầu xén) | Cần vặn âm lượng về ≈ 87% để có 5 W sạch |
| Input max | 1 Vrms, âm lượng max | Xén nặng, THD 25,5% | Đúng như dự kiến, dùng biến trở để hạ |
| Nguồn min 22,8 V | | P_xén **5,54 W** · V_M 11,98 V · I_q **13,2 mA** | Vẫn ≥ 5 W ✓. I_q thấp, THD ở công suất nhỏ ≈ 1,5% |
| Nguồn max 25,2 V | | P_xén 6,85 W · V_M 12,42 V · I_q **42,1 mA** | I_q vượt 30 mA |
| Dòng nguồn ở 5 W | | 0,361 A, hiệu suất 58% | Khớp `01_Input` (0,36 A, 59%) ✓ |
| Trở kháng vào | Mỗi kênh, 1 kHz | **12,6 kΩ** | ≥ 10 kΩ ✓ (`01_Input` §2) |
| Ổn định | Xung vuông 10 kHz, ~1 V đỉnh | Vọt lố 0,4%, không dao động. AC không có đỉnh cộng hưởng | ✓ Không cần tụ bù |

## 4. Vấn đề phát hiện — cần quay lại Bước 4

**A. RV1 không đủ biên chỉnh điểm giữa (mới).** Với R2 = 6,8 kΩ, RV1 chỉ chỉnh được V_M trong khoảng 12,13–14,47 V. Mức 12,2 V nằm sát mép dưới. Nếu BC547C thực tế có β thấp hơn model (480) hoặc Vbe lớn hơn, có thể **không chỉnh xuống được 12,2 V**. Nguyên nhân: công thức §5 ước lượng thấp số hạng R1·I_B3.
→ Đề xuất **R2 = 7,5 kΩ**. Khi đó khoảng chỉnh là 11,52–13,53 V, và 12,2 V nằm ở khoảng giữa hành trình. Chỉ đổi giá trị nên lên Rev 1.1.

**B. Dòng tĩnh trôi theo nhiệt độ và điện áp nguồn (O7 không đạt).**
- *Theo nhiệt độ:* 3 diode 1N4148 bù khoảng −6 mV/°C, nhưng 2 Darlington có 4 mối B-E, trôi khoảng −8 đến −9 mV/°C. Phần bù thiếu nên I_q tăng 0,47 mA/°C, lên ≈ 41 mA khi tản nhiệt 60 °C. Mô phỏng coi mọi linh kiện cùng nhiệt độ, tức là trường hợp diode bám nhiệt lý tưởng. Thực tế còn xấu hơn.
- *Theo điện áp nguồn:* I_C3 đổi theo VCC, đi qua RV2 làm điện áp phân cực đổi theo, nên I_q dao động 13–42 mA khi nguồn đổi ±5%. Phần này giảm được bằng cách chỉnh RV2 với chính adapter sẽ dùng, nhưng không hết.
- → Đề xuất thay D1–D3 + RV2 bằng **mạch nhân Vbe** (1 transistor BD139 gắn trên tản nhiệt + 2 điện trở + 1 trimmer). Mạch này chỉnh được hệ số bù nhiệt và có trở kháng động thấp. Đây là đổi cấu trúc khối K3, nên lên Rev 2.0 và cần tính toán lại §4.

**C. Tiếng "bụp" khi bật nguồn (vấn đề #9, O9 không đạt).** Khi bật nguồn, V_M vọt lên ≈ 20 V ở khoảng 45 ms rồi mới về 12,2 V. C2 nạp qua loa tạo một xung **9,2 V / 1,15 A**, gần bằng biên độ khi phát 5 W.
→ Đề xuất thêm **relay trễ cho loa** (đóng sau 1–2 s, ngắt ngay khi mất nguồn). Phương án khác là mạch khởi động mềm cho nút B. Đây là thêm khối, cần tính toán ở Bước 4.

**Nhỏ:** Xén lệch 0,46 V (phía dương xén trước). Có thể chỉnh V_M ≈ 12,4 V khi làm nguyên mẫu để hai phía xén đều.

**Vấn đề #10 (giá trị Darlington ước lượng):** đã kiểm chứng bằng model onsemi. P_xén = 6,30 W, sát với tính tay 6,0 W. Ở nguồn 22,8 V vẫn đạt 5,54 W. → Đóng.

## 5. Hình kết quả (`KetQua/`)

| File | Nội dung |
|---|---|
| `05_VaoRa_5W_v1.0.png` | Tín hiệu vào (jack) và ra (loa) ở 5 W, 1 kHz |
| `05_XenDinh_1Vrms_v1.0.png` | Vào 1 Vrms: xén hai phía |
| `05_DapUngTanSo_v1.0.png` | Đáp ứng tần số 1 Hz – 1 MHz |
| `05_THD_CongSuat_v1.0.png` | THD theo công suất ở 22,8 / 24 / 25,2 V |
| `05_MeoGiaoDiem_v1.0.png` | Biên độ nhỏ: I_q = 25 mA và RV2 = 0 |
| `05_XungVuong_10kHz_v1.0.png` | Đáp ứng xung vuông (ổn định) |
| `05_BatNguon_v1.0.png` | Quá độ khi bật nguồn: VCC, V_M, điện áp loa |
| `05_SoLieu_v1.0.json` | Toàn bộ số liệu thô |

## 6. Giới hạn của mô phỏng

- Tụ điện lý tưởng (không ESR), nguồn adapter lý tưởng (không gợn, không trở kháng ra).
- Mô phỏng nhiệt chỉ đặt cùng một nhiệt độ cho mọi linh kiện, không mô phỏng tự nóng hay tản nhiệt. O8 phải đo thực tế.
- Model BC547C và 1N4148 là giá trị điển hình. Sai lệch giữa các con linh kiện thật (β, Vbe) chưa được quét.
