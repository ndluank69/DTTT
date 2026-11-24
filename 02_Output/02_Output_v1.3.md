# BƯỚC 2 — THÔNG SỐ OUTPUT · v1.3

> Cập nhật: 2026-11-24 · Tham chiếu Input: `01_Input/01_Input_v1.3.md` · Phương án: `03_SoDoKhoi/03_PhuongAn_v1.0.md` (B)

## 0. Kiến trúc

- **Ngõ ra:** âm thanh đã khuếch đại, phát ra **loa 8 Ω**.
- **Tầng công suất:** mạch đẩy kéo lớp AB bằng transistor rời, nguồn đơn 24 V, xuất ra loa qua tụ. Không dùng IC công suất, không dùng op-amp.

```
Điện thoại → Mạch vào → TR3 (khuếch đại điện áp, bootstrap) → Phân cực AB → TIP122/TIP127 + Re → C2 → Loa 8 Ω
                              ▲                                                  │ (điểm giữa ≈ 12 V)
                              └──────────────── R1 hồi tiếp âm ──────────────────┘
```

## 1. Tính toán

| Đại lượng | Công thức | Kết quả |
|---|---|---|
| Điện áp ra hiệu dụng | V_rms = √(P·R) = √(5·8) | 6,32 Vrms |
| Điện áp ra đỉnh | V_pk = √(2·P·R) | **≈ 8,9 V** (17,9 V đỉnh-đỉnh) |
| Dòng ra đỉnh | I_pk = V_pk / R | ≈ 1,12 A (mỗi transistor tầng ra phải chịu) |
| Điểm giữa (DC) | Vcc / 2 | **12 V** |
| Biên độ còn dư mỗi phía | 12 − 8,9 | ≈ 3,1 V (chừa cho Vbe Darlington ≈ 1,5 V, Re ≈ 0,5 V, driver ≈ 1 V) |
| Hệ số khuếch đại cần (jack → loa) | 6,32 / 0,5 | ≈ 12,6 lần |
| Hệ số khuếch đại thiết kế | Av ≈ R1 / R_vào | **≈ 15 lần** (dư ~20% bù suy hao mạch vào). Chốt ở Bước 4 |
| Tiêu tán max mỗi transistor ra | (Vcc/2)² / (π²·R) | ≈ 1,8 W, cần tản nhiệt |
| Hiệu suất ở 5 W | P_ra / (Vcc · V_pk / (π·R)) | ≈ 59% |
| Tần số cắt của tụ ra C2 | 1 / (2π · 8 Ω · 2200 µF) | ≈ 9 Hz |

## 2. Bảng thông số Output

| # | Tên đầu ra | Loại | Giá trị yêu cầu | Tải | Điều kiện | Cách đo kiểm |
|---|---|---|---|---|---|---|
| O1 | Công suất ra | AC | **5 W** (6,32 Vrms / 8,9 V đỉnh), chưa xén | Điện trở 8 Ω / 10 W (sau đó mới thử loa) | Sine 1 kHz, nguồn 0,5 Vrms, chỉnh biến trở | Oscilloscope đo V_pk trên tải, tính P = V_pk² / (2R) |
| O2 | Hệ số khuếch đại (jack → loa) | — | ≈ 15 lần ±20% | 8 Ω | Sine 1 kHz, biên độ nhỏ, biến trở max | Đo V_loa / V_jack |
| O3 | Dải tần | — | 20 Hz – 20 kHz (suy giảm ≤ 3 dB) | 8 Ω | Biên độ nhỏ | Quét sine, đo biên độ ra |
| O4 | Điện áp DC điểm giữa | DC | **12 V ±1 V** | 8 Ω | Không tín hiệu, sau 5 phút | VOM đo DC tại điểm nối hai Re |
| O5 | Xén đỉnh đối xứng | — | Khi tăng quá 5 W, sóng bị cắt **đều cả hai phía** | 8 Ω | Tăng biên độ vào | Quan sát trên oscilloscope |
| O6 | Không méo giao điểm (crossover) | — | Sine liền mạch quanh trục, không có "bậc" | 8 Ω | Sine 1 kHz, biên độ ra nhỏ (~0,1–1 V đỉnh) | Phóng to vùng qua trục trên oscilloscope |
| O7 | Dòng tĩnh tầng ra | DC | **20–30 mA**, không tăng dần theo nhiệt | 8 Ω | Không tín hiệu, đo lúc mới bật và sau 30 phút | Đo áp trên một Re 0,47 Ω: 9,4–14 mV |
| O8 | Nhiệt độ transistor tầng ra | — | < 60 °C | 8 Ω | 5 W liên tục 30 phút | Nhiệt kế đo tản nhiệt |
| O9 | Âm thanh thực tế | — | Nghe rõ, không ù, không rè, không "bụp" lớn khi bật/tắt | Loa 8 Ω | Phát nhạc từ điện thoại | Nghe thử, quay video demo |

## 3. Ghi chú

- Nguồn yếu 0,3 Vrms với Av ≈ 15 chỉ đạt khoảng **2,5 W**. Để đạt 5 W cần nguồn ≥ 0,42 Vrms.
- Nguồn mạnh 1 Vrms ở biến trở max sẽ bị xén đỉnh. Lúc này dùng biến trở âm lượng để hạ tín hiệu.
- **Loa** phải có trở kháng 8 Ω và công suất định mức ≥ 8–10 W.
