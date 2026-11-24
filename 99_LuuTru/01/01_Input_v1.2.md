# BƯỚC 1 — THÔNG SỐ INPUT · v1.2

> Cập nhật: 2026-11-24 · Mạch: Khuếch đại công suất âm thanh 5 W / 8 Ω — op-amp + tầng đẩy kéo lớp AB rời

## 1. Nguồn tín hiệu

- **Nguồn phát:** file WAV phát từ điện thoại hoặc máy tính, qua cổng line-out hoặc cổng tai nghe.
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
| I2 | Nguồn cấp cho mạch | Nguồn DC đối xứng | _dự kiến_ ±15 V | _chốt ở Bước 4_ | — | — | Cấp cho op-amp và tầng đẩy kéo AB (xem mục 5) |

- **Yêu cầu trở kháng vào của mạch:** ≥ 10 kΩ, đủ lớn so với trở kháng ra của nguồn.
- **Cách đo kiểm I1:** phát file sine 1 kHz ở âm lượng tối đa, đo bằng oscilloscope tại jack. Phải đo với chính điện thoại hoặc máy tính sẽ dùng khi demo.

## 3. Mono / Stereo

- Mạch làm **1 kênh (mono)**: cộng L và R qua **2 điện trở 10 kΩ**.
- **Không** nối tắt trực tiếp L với R, vì hai ngõ ra sẽ chập nhau.

## 4. Giao tiếp ngõ vào (định hướng cho Bước 3–4)

```
Jack 3.5mm ─ L ─[10k]─┐
           ─ R ─[10k]─┴─ Biến trở A100K (log) ─ wiper ─┤├ 1µF film ─┬─→ chân (+) op-amp
           ─ GND                                                     [100k]
                                                                      │
                                                                     GND
```

| Linh kiện | Giá trị | Chức năng |
|---|---|---|
| R cộng kênh | 2 × 10 kΩ | Cộng L+R thành mono |
| Biến trở | **A100K (log)** | Chỉnh âm lượng, chống xén đỉnh khi nguồn mạnh |
| Tụ ghép | 1 µF film | Chặn DC từ nguồn phát |
| R phân cực | 100 kΩ xuống mass | Đặt mức DC 0 V cho chân (+) |

- Tần số cắt của tụ ghép: f = 1/(2π·100 kΩ·1 µF) ≈ **1,6 Hz**, nên không mất âm trầm.

### Lý do chọn A100K (v1.1, thay cho A10K)

Hai điện trở cộng 10 kΩ mắc song song tương đương 5 kΩ. Điện trở này cùng với tải phía sau tạo thành cầu phân áp. Tính ở vị trí biến trở max:

| | A10K (v1.0) | **A100K (v1.1)** |
|---|---|---|
| Tải tại nút cộng | 10k ∥ 100k = 9,1 kΩ | 100k ∥ 100k = 50 kΩ |
| Tín hiệu còn lại | 9,1 / (9,1 + 5) = 65% | 50 / (50 + 5) = **91%** |
| Trở kháng vào mỗi kênh | ≈ 14,8 kΩ | **≈ 18,3 kΩ** (≥ 10 kΩ ✓) |

Hệ số 0,91 này được dùng để tính Av ở Bước 2.

## 5. Lưu ý thực tế

- **Vòng lặp mass (ground loop):** nếu máy tính đang cắm điện lưới, loa có thể ù. Điện thoại chạy pin và không cắm sạc thường không gặp lỗi này, nên ưu tiên dùng điện thoại để demo.
- **Cách chỉnh âm lượng:** để phần mềm và điện thoại ở khoảng 80–100%, chỉnh âm lượng chính bằng biến trở trên mạch.
- **Nguồn cấp (I2) dự kiến ±15 V.** Ước lượng biên độ op-amp phải tạo ra để loa nhận đủ 8,9 V đỉnh:

  | Thành phần | Giá trị |
  |---|---|
  | Biên độ trên loa | 8,9 V |
  | Sụt áp trên Re (giả sử 0,47 Ω × 1,12 A) | ≈ 0,5 V |
  | Vbe tầng ra (Darlington ≈ 1,4 V, BJT đơn ≈ 0,75 V) | ≈ 0,75–1,4 V |
  | **Op-amp phải tạo ra** | **≈ 10,2–10,9 V đỉnh** |

  Op-amp thường xuất được đến khoảng (Vcc − 1,5…2 V), nên ±15 V còn dư khoảng 2 V. Chốt giá trị cùng với transistor và op-amp ở Bước 4.
