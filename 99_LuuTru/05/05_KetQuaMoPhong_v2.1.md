# BƯỚC 5 — KẾT QUẢ MÔ PHỎNG · v2.1

> Cập nhật: 2026-11-25 · Mạch: `04_SoDoNguyenLy/KiCad/KhuechDai5W.kicad_sch` **Rev 2.1**
> Tham chiếu: `01_Input_v1.5`, `02_Output_v1.3`, `04_TinhToan_v2.1`
> Công cụ: ngspice 45.2 (libngspice của KiCad 9.0.8), điều khiển bằng `File/05_ChayMoPhong_v2.1.py`
> Bản trước: `99_LuuTru/05/05_KetQuaMoPhong_v2.0.md` (Rev 2.0), `05_KetQuaMoPhong_v1.0.md` (Rev 1.0)

## 0. Thay đổi so với v1.0 và v2.0

| # | Vấn đề Rev 1.0 | Sửa ở Rev 2.0 | Kết quả mô phỏng |
|---|---|---|---|
| A | RV1 phải vặn 96% (sát mép) | R2 6,8k → 7,5k | RV1 = 1 219 Ω (**61%**), khoảng chỉnh 11,52–13,51 V ✅ |
| B | I_q trôi: 25 → 41 mA ở 60 °C; 13–42 mA theo nguồn | Mạch nhân Vbe Q4 BD139 | 60 °C: **16,3 mA** (giảm, an toàn). Theo nguồn: **20,4–29,7 mA** ✅ |
| C | Bật nguồn: xung 9,17 V / 1,15 A trên loa | Relay trễ loa K6 | Đỉnh trên loa **20 mV** ✅ |
| D (Rev 2.1) | Datasheet BZX55C18 (Vz 16,8–19,1 V): relay cần adapter ≥ 22,4 V, dư 0,4 V | D5 → BZX55C16, R15 56k → 68k | Adapter tối thiểu **19,1–20,7 V**, dư ≥ 2,1 V ✅ |

Rev 2.1 chỉ đổi khối K6. Mọi kết quả của tầng khuếch đại (mục 2, 3) **giống hệt** Rev 2.0.

## 1. Cách dựng mô phỏng

| Mục | Cách làm |
|---|---|
| Netlist | `File/05_MachChinh_v2.1.cir`, tên nút giữ như sơ đồ. **Đã đối chiếu tự động với netlist KiCad Rev 2.1: 28/28 nút khớp** (chỉ thừa K1.4 = tiếp điểm NC, không nối) |
| TIP122 / TIP127 | Model chính hãng onsemi: `File/Models/TIP122.lib`, `TIP127.lib` |
| BD139 (Q4) | **Model hiệu chỉnh** trong `05_ThuVienModel_v2.1.lib`. Model onsemi BD139 cho Vbe ≈ 0,32 V ở 2 mA, sai với thực tế (~0,6 V) do được fit ở dòng lớn. Model dùng ở đây: Vbe = 0,60 V @ 2 mA, hệ số nhiệt silic chuẩn ≈ −2 mV/°C |
| BC547C, 1N4148, 1N5822 | Như v1.0 |
| BZX55C16 | Zener 16 V @ 5 mA (datasheet Vishay: 15,3–17,1 V) |
| Relay K1 | Cuộn dây 1 600 Ω + công tắc điều khiển bằng áp cuộn dây: đóng ở ≥ 18 V, nhả ở ≤ 2,4 V. **Đã đối chiếu datasheet Songle** (SRD-24VDC-SL-C: 1 600 Ω, 15 mA). Chưa mô hình thời gian hút/nhả cơ khí (≤ 10 ms) |
| Phân tích AC | Công tắc của ngspice không giữ trạng thái đóng khi tuyến tính hoá, nên file AC thêm điện trở 0,05 Ω song song tiếp điểm (tương đương relay đóng) |
| Nguồn, tải, J1 | Như v1.0: nguồn sine vào Tip và Ring, adapter lý tưởng, loa = 8 Ω |

**Chỉnh trimmer** theo quy trình `04_TinhToan_v2.1` §9:

| Trimmer | Tính toán | Mô phỏng | Ghi chú |
|---|---|---|---|
| RV1 (2 kΩ) | ≈ 1,22 kΩ | **1 219 Ω** (61%) | ✓ |
| RV2 (500 Ω) | ≈ 212 Ω | **212 Ω** (42%) | ✓. RV2 = 500 Ω cho I_q = 0,5 mA (an toàn khi bật lần đầu). RV2 = 0 cho 0,39 A |

**Cách chạy lại:** trong `05_MoPhong/File/` chạy `python3 05_ChayMoPhong_v2.1.py` (cần numpy, matplotlib). Mất khoảng 30 giây.

## 2. Điểm làm việc DC (nguồn 24 V, sau khi chỉnh)

| Đại lượng | Tính toán | Mô phỏng | Sai số |
|---|---|---|---|
| VCC sau D4 | 23,55 V (ở 1 A) | 23,70 V (lúc tĩnh) | dòng nhỏ nên sụt áp ít hơn |
| V_M | 12,2 V | 12,20 V | — (đã chỉnh) |
| V_X (bootstrap) | 18,45 V | 18,53 V | +0,4% |
| I_C3 | 2,83 mA | 2,89 mA | +2% |
| V_B1 − V_B2 | 2,31 V | 2,31 V | — |
| I_q (Q1 / Q2) | 25 mA | 25,0 / 24,9 mA | — (đã chỉnh) |
| Dòng tĩnh từ nguồn | ≈ 45 mA (`01_Input_v1.4`) | 44,5 mA | −1% |
| Áp cuộn relay | ≈ 23 V | 22,94 V (14,3 mA) | ✓ > 18 V |

Trước khi chỉnh (RV1 ở giữa, RV2 = 500 Ω): V_M = 12,44 V, đã nằm trong 12 ±1 V. I_q = 0,5 mA.

## 3. Bảng kết quả so với Output

| Output | Yêu cầu (`02_Output_v1.3`) | Lý thuyết | Mô phỏng | Sai số | Đạt? |
|---|---|---|---|---|---|
| O1 | 5 W chưa xén (8,9 V đỉnh), 0,5 Vrms, chỉnh âm lượng | 5 W, P_clip ≈ 6,0 W | **5,00 W**, 8,95 V đỉnh, THD **0,42%** (âm lượng 88%). P_xén (THD 1%) = **6,34 W** | P_xén +5,6% | ✅ |
| O2 | Av ≈ 15 ±20% (12–18) | 15,3 | **14,5** (AC, 1 kHz, tính cả tiếp điểm relay) | −5,1% | ✅ |
| O3 | 20 Hz – 20 kHz, ≤ 3 dB | — | −3 dB: **8,9 Hz – 245 kHz**. Tại 20 Hz: −0,70 dB, 20 kHz: −0,04 dB | — | ✅ |
| O4 | V_M = 12 V ±1 V | 12,2 V | **12,20 V** (RV1 ở 61%). Chưa chỉnh: 12,44 V | — | ✅ |
| O5 | Xén đều hai phía | ±9,8 V | Vào 1 Vrms: **+9,86 V / −10,33 V** (lệch 0,47 V) | 4,6% | ✅ (gần đều) |
| O6 | Không méo giao điểm | — | I_q = 25 mA: THD **0,39%**. 60 °C (I_q 16 mA): 0,83%. Đối chứng RV2 = 500 Ω (I_q 0,5 mA): 19,5% | — | ✅ |
| O7 | I_q 20–30 mA, **không tăng theo nhiệt** | 25 mA | 25 °C: **25,0** · 40 °C: **20,7** · 60 °C: 16,3 · 80 °C: 13,1 mA. Nguồn 22,8 / 25,2 V: 20,4 / 29,7 mA | −0,24 mA/°C | ✅ (xem ghi chú) |
| O8 | Transistor < 60 °C | 1,76 W/con (max) | Tiêu tán ở 5 W: Q1 1,49 W, Q2 1,76 W | khớp | ⏸ Đo ở Bước 6/9 |
| O9 | Không "bụp" khi bật/tắt | — | Bật: **20 mV** trên loa (relay đóng ở 2,01 s). Rút adapter: relay nhả sau 3,0 ms, **0,4 mV**. Adapter tắt từ từ: nhả sau 147 ms, **49 mV** | — | ✅ (phần nghe thử làm ở Bước 9) |

**Ghi chú O7:** điều kiện đo O7 là "không tín hiệu, lúc mới bật và sau 30 phút". Khi chạy không tải, tản nhiệt chỉ ấm vài độ, nên I_q nằm trong khoảng 23–25 mA ✓. I_q giảm khi nóng là **bù hơi thừa có chủ đích**: không thể chạy nhiệt. Ở thực tế, mối nối Darlington nóng hơn Q4 (gắn trên tản nhiệt), nên I_q sẽ giảm ít hơn mô phỏng.

### Các trường hợp biên

| Trường hợp | Điều kiện | Kết quả | Nhận xét |
|---|---|---|---|
| Input min | 0,3 Vrms, âm lượng max | 2,66 W, THD 0,54%, Av 15,4 | Khớp `02_Output` §3 (≈ 2,5 W) |
| Input danh định | 0,5 Vrms, âm lượng max | 6,93 W, THD 3,5% (bắt đầu xén) | Vặn âm lượng về ≈ 88% để có 5 W sạch |
| Input max | 1 Vrms, âm lượng max | Xén, THD 25% | Dùng biến trở để hạ |
| Nguồn min 22,8 V | | P_xén **5,48 W** · V_M 11,98 V · I_q 20,4 mA | ≥ 5 W ✓ |
| Nguồn max 25,2 V | | P_xén 6,80 W · V_M 12,42 V · I_q 29,7 mA | ✓ |
| Adapter tối thiểu cho relay | Quét DC, Vz 15,3 / 16 / 17,1 V | Relay đóng khi adapter ≥ **19,1 / 19,6 / 20,7 V** | Dư ≥ 2,1 V so với 22,8 V |
| Trễ relay theo sai số zener | Vz 15,3 / 16 / 17,1 V | 1,84 / 2,01 / 2,33 s · đỉnh trên loa 34 / 20 / 7 mV | ✓ |
| Dòng nguồn ở 5 W | | 0,396 A, hiệu suất toàn mạch 53% | Khớp `01_Input_v1.4` |
| Trở kháng vào | Mỗi kênh, 1 kHz | **12,6 kΩ** | ≥ 10 kΩ ✓ |
| Ổn định | Xung vuông 10 kHz | Vọt lố 0,4%, không dao động | ✓ |
| R17 khi bật nguồn | Nút OUT trước relay | Đỉnh 19,7 V trong ~0,3 s (≈ 2,6 W tức thời) | R17 1 W chịu được xung ngắn |

## 4. Vấn đề còn lại

- **Xén lệch nhẹ:** phía dương xén trước 0,47 V. Khi làm nguyên mẫu có thể chỉnh V_M ≈ 12,4 V để hai phía xén đều.
- **Thời gian trễ relay** phụ thuộc điện áp zener ở dòng nhỏ (~50 µA). Mô phỏng theo sai số datasheet: 1,84–2,33 s. Đo ở Bước 6.
- **Model BD139 là giả định** (xem §1). Datasheet ST không cho Vbe ở dòng nhỏ, phải đo I_q theo nhiệt ở Bước 6.

## 5. Hình kết quả (`KetQua/`)

| File | Nội dung |
|---|---|
| `05_VaoRa_5W_v2.1.png` | Tín hiệu vào (jack) và ra (loa) ở 5 W, 1 kHz |
| `05_XenDinh_1Vrms_v2.1.png` | Vào 1 Vrms: xén hai phía |
| `05_DapUngTanSo_v2.1.png` | Đáp ứng tần số 1 Hz – 1 MHz |
| `05_THD_CongSuat_v2.1.png` | THD theo công suất ở 22,8 / 24 / 25,2 V |
| `05_MeoGiaoDiem_v2.1.png` | Biên độ nhỏ: I_q = 25 mA và RV2 = 500 Ω |
| `05_XungVuong_10kHz_v2.1.png` | Đáp ứng xung vuông |
| `05_BatNguon_v2.1.png` | Bật nguồn: VCC, V_M, cuộn relay; điện áp trước relay và trên loa |
| `05_TatNguon_v2.1.png` | Tắt nguồn: rút adapter và adapter tắt từ từ |
| `05_SoLieu_v2.1.json` | Toàn bộ số liệu thô |

## 6. Giới hạn của mô phỏng

- Tụ lý tưởng (không ESR). Adapter lý tưởng (không gợn, không trở kháng ra).
- Mô phỏng nhiệt đặt cùng một nhiệt độ cho mọi linh kiện, không mô phỏng tự nóng hay chênh nhiệt giữa tản nhiệt và mối nối. O8 phải đo thực tế.
- Relay chưa có thời gian hút/nhả cơ khí và độ nảy tiếp điểm.
- Model BC547C, 1N4148 là giá trị điển hình. Sai lệch giữa các con linh kiện thật chưa được quét.
