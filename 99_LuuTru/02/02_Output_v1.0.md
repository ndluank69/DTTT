# BƯỚC 2 — THÔNG SỐ OUTPUT · v1.0

> Cập nhật: 2026-11-24 · Tham chiếu Input: `01_Input/01_Input_v1.0.md`

## 1. Tính toán

| Đại lượng | Công thức | Kết quả |
|---|---|---|
| Điện áp ra hiệu dụng | V_rms = √(P·R) = √(5·8) | 6,32 Vrms |
| Điện áp ra đỉnh | V_pk = √(2·P·R) | **≈ 8,9 V** |
| Dòng ra đỉnh | I_pk = V_pk / R | ≈ 1,12 A |
| Tín hiệu vào tính toán | 0,5 Vrms × √2 | ≈ 0,7 V đỉnh |
| Hệ số khuếch đại cần | 8,9 V / 0,7 V | **≈ 13 lần** |
| Hệ số khuếch đại chọn | Av = 1 + Rf/Rg = 1 + 22k/1,8k | **≈ 13,2 lần (22,4 dB)** |

## 2. Bảng thông số Output

| # | Tên đầu ra | Loại | Giá trị yêu cầu | Tải | Điều kiện | Cách đo kiểm |
|---|---|---|---|---|---|---|
| O1 | Công suất ra | AC | **5 W** (6,32 Vrms / 8,9 V đỉnh) | Loa hoặc điện trở công suất 8 Ω | Sine 1 kHz, nguồn 0,5 Vrms, biến trở max | Oscilloscope đo V_pk trên tải, tính P = V_pk² / (2R) |
| O2 | Hệ số khuếch đại | — | ≈ 13,2 lần | 8 Ω | Sine 1 kHz, biên độ nhỏ (không xén) | Đo V_ra / V_vào ở chân (+) |
| O3 | Dải tần | — | 20 Hz – 20 kHz | 8 Ω | Biên độ nhỏ | Quét sine, kiểm tra suy giảm ≤ 3 dB ở hai đầu dải |
| O4 | Điện áp DC ngõ ra | DC | Gần 0 V | 8 Ω | Không có tín hiệu vào | Đồng hồ VOM đo DC trên tải |
| O5 | Không xén đỉnh | — | Dạng sóng sine không bị cắt | 8 Ω | Nguồn mạnh 1 Vrms, chỉnh biến trở hợp lý | Quan sát trên oscilloscope |

## 3. Các phần tử quyết định Output

| Linh kiện | Giá trị | Chức năng |
|---|---|---|
| Rf | 22 kΩ | Điện trở hồi tiếp |
| Rg | 1,8 kΩ | Điện trở xuống mass, xác định Av |
| Tụ nối tiếp Rg | 22 µF | Hệ số khuếch đại DC = 1, giữ ngõ ra gần 0 V. Tần số cắt f = 1/(2π·1,8k·22µ) ≈ 4 Hz |

## 4. Ghi chú

- Với nguồn mạnh như card âm thanh PC (1 Vrms), Av = 13,2 sẽ cho ra ≈ 18,7 V đỉnh, vượt mức nguồn cấp và bị **xén đỉnh**. Biến trở âm lượng ở ngõ vào dùng để hạ tín hiệu xuống.
- Mục tiêu 5 W được tính cho nguồn **≥ 0,5 Vrms**. Với nguồn 0,3 Vrms, công suất ra tối đa chỉ khoảng 2 W (0,3 × 13,2 = 3,96 Vrms → 1,96 W).
