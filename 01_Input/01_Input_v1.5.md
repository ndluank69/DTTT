# BƯỚC 1 — THÔNG SỐ INPUT · v1.5

> Cập nhật: 2026-11-25 (v1.4: dòng tiêu thụ tính cả relay trễ loa; v1.5: adapter tối thiểu theo nguyên lý Rev 2.1) · Mạch: Khuếch đại âm thanh 5 W / 8 Ω, đẩy kéo lớp AB bằng transistor rời, nguồn đơn 24 V
> Phương án: `03_SoDoKhoi/03_PhuongAn_v1.0.md` (phương án B)

## 1. Nguồn tín hiệu

- **Nguồn phát chính:** file WAV phát từ **điện thoại**, qua cổng tai nghe. Máy tính cũng dùng được nhưng có thể bị ù (xem mục 5).
- **Đầu nối:** jack 3.5 mm TRS.

| Chân | Tín hiệu |
|---|---|
| Tip | Kênh trái (L) |
| Ring | Kênh phải (R) |
| Sleeve | Mass (GND) |

## 2. Bảng thông số Input

| # | Tên đầu vào | Loại | Dải giá trị | Danh định (tính toán) | Tần số | Trở kháng | Ghi chú |
|---|---|---|---|---|---|---|---|
| I1 | Tín hiệu âm thanh L/R | Analog AC | 0,3–1 Vrms (≈ 0,42–1,41 V đỉnh) ở âm lượng tối đa | **0,5 Vrms** (nguồn yếu) | 20 Hz – 20 kHz | Trở kháng ra của nguồn: vài Ω – ~100 Ω | Điện thoại ở mức thấp, card âm thanh PC ở mức cao |
| I2 | Nguồn cấp | DC **nguồn đơn** | 24 V ±5% | **24 V** | — | — | Adapter 24 V, **≥ 1,5 A** |

- **Trở kháng vào của mạch:** mục tiêu **≥ 10 kΩ**, tối thiểu chấp nhận được **≥ 2 kΩ**. Cổng tai nghe điện thoại được thiết kế để kéo tai nghe 16–32 Ω, nên tải vài kΩ vẫn không làm giảm mức tín hiệu.
- **Cách đo kiểm I1:** phát file sine 1 kHz ở âm lượng tối đa, đo bằng oscilloscope tại jack. Phải đo với chính điện thoại sẽ dùng khi demo (vấn đề #4).

### Dòng tiêu thụ từ nguồn (I2)

| Trạng thái | Dòng | Công suất vào |
|---|---|---|
| Không tín hiệu (dòng tĩnh) | ≈ 45 mA (tầng khuếch đại ≈ 28 mA + relay ≈ 14 mA + mạch trễ ≈ 3 mA) | ≈ 1,1 W |
| Ra 5 W sine | ≈ 0,40 A trung bình | ≈ 9,5 W (hiệu suất toàn mạch ≈ 53%) |

Adapter 1,5 A dư khoảng 4 lần cho các đỉnh nhạc. Số liệu theo mô phỏng `05_KetQuaMoPhong_v2.2` (nguyên lý Rev 2.2).

- **Adapter tối thiểu:** relay trễ loa chỉ đóng khi adapter ≥ 19,1–20,7 V (tuỳ sai số zener BZX55C16, danh định 19,6 V). Dải I2 (22,8–25,2 V) dư ≥ 2,1 V.

### Bảo vệ nguồn vào

| Linh kiện | Giá trị | Chức năng |
|---|---|---|
| Cầu chì | 1,5–2 A | Bảo vệ khi chập mạch |
| Diode chống ngược cực | Schottky 1N5822 nối tiếp (sụt ≈ 0,4 V) | Bảo vệ khi cắm ngược adapter |
| Tụ lọc nguồn | 2200 µF / 35 V + 100 nF | Giữ nguồn ổn định khi có đỉnh dòng, lọc nhiễu cao tần |

## 3. Mono / Stereo

- Mạch làm **1 kênh (mono)**: cộng L và R qua **2 điện trở 10 kΩ**.
- **Không** nối tắt trực tiếp L với R, vì hai ngõ ra sẽ chập nhau.

## 4. Giao tiếp ngõ vào (định hướng cho Bước 3–4)

```
Jack 3.5mm ─ L ─[10k]─┐
           ─ R ─[10k]─┴─ Biến trở âm lượng (log) ─ wiper ─┤├ C1 ─[R_vào]─→ cực B của TR3 (2N3904)
           ─ GND                                                              ▲
                                                       R1 hồi tiếp từ điểm giữa ngõ ra
```

| Linh kiện | Giá trị | Ghi chú |
|---|---|---|
| R cộng kênh | 2 × 10 kΩ | Cộng L+R thành mono |
| Biến trở âm lượng | **Chốt ở Bước 4** (A10K hoặc A100K) | Xem vấn đề #8 |
| Tụ ghép C1 | ≈ 1–4,7 µF film | Chặn DC từ điện thoại. Tính lại theo R_vào sao cho tần số cắt ≤ 5 Hz |
| R_vào, R1 | Av ≈ R1 / R_vào ≈ 15 | Hồi tiếp âm song song. Tính ở Bước 4 |

> ⚠ Biến trở **A100K** chốt ở v1.1 được tính cho ngõ vào op-amp có trở kháng 100 kΩ. Mạch transistor dùng hồi tiếp song song có trở kháng vào ≈ R_vào, chỉ khoảng vài–vài chục kΩ, nên phải tính lại giá trị biến trở ở Bước 4.

## 5. Lưu ý thực tế

- **Vòng lặp mass (ground loop):** nếu máy tính đang cắm điện lưới, loa có thể ù. Điện thoại chạy pin và không cắm sạc thường không gặp lỗi này, nên ưu tiên dùng điện thoại để demo.
- **Cách chỉnh âm lượng:** để điện thoại ở khoảng 80–100%, chỉnh âm lượng chính bằng biến trở trên mạch.
- **Mạch ngõ vào không có DC:** mạch dùng nguồn đơn, cực B của TR3 có DC khoảng 1 V. C1 bắt buộc phải có để DC này không đi ngược về điện thoại.
