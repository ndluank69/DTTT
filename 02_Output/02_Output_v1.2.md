# BƯỚC 2 — THÔNG SỐ OUTPUT · v1.2

> Cập nhật: 2026-11-24 · Tham chiếu Input: `01_Input/01_Input_v1.2.md`

## 0. Kiến trúc bắt buộc

- **Không dùng IC khuếch đại công suất.** Tầng công suất là **mạch đẩy kéo lớp AB** bằng transistor rời (một nhánh NPN, một nhánh PNP bù).
- Op-amp tín hiệu nhỏ làm tầng khuếch đại điện áp. Hồi tiếp âm **toàn mạch**: Rf lấy tín hiệu từ ngõ ra loa (sau tầng đẩy kéo), đưa về chân (−) của op-amp. Vì vậy Av vẫn là 1 + Rf/Rg, và các giá trị Rf, Rg, tụ 22 µF ở dưới vẫn giữ nguyên.

```
chân(+) → [Op-amp] → [Phân cực AB: diode / nhân Vbe] → [Đẩy kéo NPN/PNP + Re] → Loa 8 Ω
              ↑(−)                                                            │
              └──────────────────── Rf 22k ───────────────────────────────────┘
              └─ Rg 1,5k ─ 22µF ─ GND
```

## 1. Tính toán

| Đại lượng | Công thức | Kết quả |
|---|---|---|
| Điện áp ra hiệu dụng | V_rms = √(P·R) = √(5·8) | 6,32 Vrms |
| Điện áp ra đỉnh | V_pk = √(2·P·R) | **≈ 8,9 V** |
| Dòng ra đỉnh | I_pk = V_pk / R | ≈ 1,12 A (mỗi transistor tầng ra phải chịu được) |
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
| O6 | Không méo giao điểm (crossover) | — | Sine liền mạch quanh điểm 0 V, không có "bậc" | 8 Ω | Sine 1 kHz, biên độ ra nhỏ (~0,1–1 V đỉnh) | Phóng to vùng qua 0 trên oscilloscope |
| O7 | Dòng tĩnh tầng ra | DC | Có dòng tĩnh nhỏ, ổn định (giá trị chốt ở Bước 4) | 8 Ω | Không có tín hiệu vào, sau khi chạy 30 phút | Đo điện áp trên Re, tính I = V_Re / Re. Không được tăng dần theo nhiệt (thermal runaway) |
| O8 | Nhiệt độ transistor tầng ra | — | Sờ được tay (< ~60 °C) | 8 Ω | 5 W liên tục 30 phút | Nhiệt kế / đo nhiệt tản nhiệt |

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
- **Công suất tiêu tán trên tầng ra** (lớp AB, nguồn ±15 V, tải 8 Ω): tối đa ≈ Vcc² / (π²·R) ≈ **2,85 W mỗi transistor**. Cần tản nhiệt.
- **Dòng kích từ op-amp:** I_B = 1,12 A / hFE. Với BJT công suất đơn (hFE ~25–40), I_B ≈ 28–45 mA, vượt khả năng ra của op-amp thông thường. Cần **Darlington** hoặc thêm **tầng driver** (xem vấn đề #5 trong `TIEN_DO.md`).
