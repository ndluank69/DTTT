# BƯỚC 2 — THÔNG SỐ OUTPUT · v1.1

> Cập nhật: 2026-11-24 · Tham chiếu Input: `01_Input/01_Input_v1.1.md`

## 1. Tính toán

| Đại lượng | Công thức | Kết quả |
|---|---|---|
| Điện áp ra hiệu dụng | V_rms = √(P·R) = √(5·8) | 6,32 Vrms |
| Điện áp ra đỉnh | V_pk = √(2·P·R) | **≈ 8,9 V** |
| Dòng ra đỉnh | I_pk = V_pk / R | ≈ 1,12 A |
| Tín hiệu tại jack | 0,5 Vrms (nguồn yếu) | 0,5 Vrms |
| Hệ số suy giảm mạch vào | Cầu phân áp 5k / 50k (xem Bước 1, mục 4) | 0,909 |
| Tín hiệu tại chân (+) | 0,5 × 0,909 | ≈ 0,455 Vrms (0,64 V đỉnh) |
| Hệ số khuếch đại cần | 6,32 / 0,455 | **≈ 13,9 lần** |
| Hệ số khuếch đại chọn | Av = 1 + Rf/Rg = 1 + 22k/1,5k | **≈ 15,7 lần (23,9 dB)**, dư ≈ 13% |
| Công suất max với nguồn 0,5 Vrms | (0,455 × 15,7)² / 8 | ≈ 6,3 W (7,12 Vrms). Giảm biến trở để tín hiệu còn ~89% (≈ −1 dB) là được 5 W |

## 2. Bảng thông số Output

| # | Tên đầu ra | Loại | Giá trị yêu cầu | Tải | Điều kiện | Cách đo kiểm |
|---|---|---|---|---|---|---|
| O1 | Công suất ra | AC | **5 W** (6,32 Vrms / 8,9 V đỉnh) | Loa hoặc điện trở công suất 8 Ω | Sine 1 kHz, nguồn 0,5 Vrms, giảm biến trở đến khi đạt 8,9 V đỉnh | Oscilloscope đo V_pk trên tải, tính P = V_pk² / (2R) |
| O2 | Hệ số khuếch đại | — | ≈ 15,7 lần (23,9 dB) | 8 Ω | Sine 1 kHz, biên độ nhỏ (không xén) | Đo V_ra / V_vào ở chân (+) |
| O3 | Dải tần | — | 20 Hz – 20 kHz | 8 Ω | Biên độ nhỏ | Quét sine, kiểm tra suy giảm ≤ 3 dB ở hai đầu dải |
| O4 | Điện áp DC ngõ ra | DC | Gần 0 V | 8 Ω | Không có tín hiệu vào | Đồng hồ VOM đo DC trên tải |
| O5 | Không xén đỉnh | — | Dạng sóng sine không bị cắt | 8 Ω | Nguồn mạnh 1 Vrms, chỉnh biến trở hợp lý | Quan sát trên oscilloscope |

## 3. Các phần tử quyết định Output

| Linh kiện | Giá trị | Chức năng |
|---|---|---|
| Rf | 22 kΩ | Điện trở hồi tiếp |
| Rg | **1,5 kΩ** | Điện trở xuống mass, xác định Av |
| Tụ nối tiếp Rg | 22 µF | Hệ số khuếch đại DC = 1, giữ ngõ ra gần 0 V. Tần số cắt f = 1/(2π·1,5k·22µ) ≈ 4,8 Hz |

## 4. Ghi chú

- Với nguồn mạnh như card âm thanh PC (1 Vrms), ở biến trở max sẽ cho ra ≈ 20 V đỉnh, vượt mức nguồn cấp và bị **xén đỉnh**. Biến trở âm lượng ở ngõ vào dùng để hạ tín hiệu xuống.
- Mục tiêu 5 W được tính cho nguồn **≥ 0,5 Vrms**. Với nguồn 0,3 Vrms, công suất ra tối đa chỉ khoảng 2,3 W (0,3 × 0,909 × 15,7 = 4,27 Vrms).
- Nguồn cấp chỉ cần đủ cho **8,9 V đỉnh (5 W)**. Phần vượt quá do Av dư sẽ được biến trở hạ xuống, không cần nâng nguồn.
- Av = 23,9 dB nằm sát ngưỡng ổn định khuyến nghị của TDA2050 (≥ 24 dB). Xem vấn đề #3 trong `TIEN_DO.md`.
