# PHƯƠNG ÁN TRIỂN KHAI · v1.0. ĐÃ CHỐT: PHƯƠNG ÁN B

> Cập nhật: 2026-11-24 · Mạch mẫu: `00_TaiLieu/ThamKhao/MachMau_DayKeoAB_12V.png`

## 1. Nhắc lại bài toán

| | Nội dung |
|---|---|
| **Đầu vào** | Tín hiệu âm thanh từ **điện thoại** qua jack 3.5 mm (L, R, GND), khoảng 0,3–1 Vrms |
| **Đầu ra** | Âm thanh đã khuếch đại, phát ra **loa** (8 Ω) |
| **Ràng buộc** | Tầng công suất là **mạch đẩy kéo lớp AB bằng transistor rời**, theo mạch mẫu. Không dùng IC công suất, không dùng op-amp. **Linh kiện được tự chọn** |

## 2. Phân tích mạch mẫu (12 V, TIP31A/TIP32A, tải 16 Ω)

Cấu trúc mạch mẫu:
- **TR3 (2N3904):** tầng khuếch đại điện áp, mắc E chung, Av ≈ R3/R4 ≈ 9,5.
- **D1, D2:** phân cực AB, loại bỏ méo giao điểm.
- **TR1/TR2:** cặp bù NPN/PNP, mắc C chung (đẩy kéo).
- **C2:** tụ xuất âm thanh ra loa, vì mạch dùng nguồn đơn.

Mạch mẫu đúng về nguyên lý, nhưng là **mạch minh hoạ**. Lắp nguyên mẫu với loa 8 Ω sẽ gặp các vấn đề sau:

| # | Vấn đề | Số liệu tính | Hậu quả |
|---|---|---|---|
| P1 | **Không có bootstrap.** Dòng base cho TR1 chỉ đi qua R3 = 1 kΩ. Khi ngõ ra lên cao, áp trên R3 giảm, không đủ dòng kích TR1 | Bán kỳ dương chỉ lên được ~0,9–1,3 V (loa 8 Ω) | Chỉ được **~0,1 W**, méo nặng, hai bán kỳ không đối xứng |
| P2 | **Điểm giữa phụ thuộc β của TR3.** Mạch không có hồi tiếp DC | β = 100 → 7,4 V; β = 300 → 5,0 V (lý tưởng: 6 V) | Xén đỉnh sớm một phía. Mỗi con 2N3904 cho kết quả khác nhau |
| P3 | **Không có điện trở Re ở cực E của TR1, TR2** | Dòng tĩnh không kiểm soát được | Nguy cơ **trôi nhiệt** (thermal runaway), cháy transistor |
| P4 | **Nguồn 12 V quá thấp cho mục tiêu 5 W / 8 Ω** | 5 W cần 8,9 V đỉnh, tức biên độ 17,9 V đỉnh-đỉnh | Ở 12 V, kể cả khi đã sửa P1–P3, chỉ đạt **~0,6–0,8 W** |
| P5 | **Trở kháng vào thấp** (R1 ∥ R2 ∥ β·R4) | ≈ 6–9 kΩ | Tải nặng cho biến trở âm lượng. Cần tính lại mạch vào |

## 3. Công suất đạt được theo nguồn (loa 8 Ω, đã sửa P1–P3)

| Nguồn | Transistor ra BJT đơn | Darlington | Ghi chú |
|---|---|---|---|
| 12 V | ~0,8 W | ~0,6 W | Adapter 12 V phổ biến |
| 15 V | ~1,6 W | ~1,3 W | |
| 19 V | ~3,1 W | ~2,6 W | Adapter laptop |
| **24 V** | **~5,6 W** | **~5,1 W** | **Đạt 5 W.** Adapter 24 V phổ biến |

Ước lượng: mỗi phía mất khoảng 2,5–3 V (Vbe tầng ra + sụt áp trên Re + khoảng chừa cho driver). P = (Vcc/2 − mất mát)² / (2·8).

## 4. Phương án đề xuất

### ✅ Phương án B — 24 V, 5 W / 8 Ω (ĐÃ CHỐT 2026-11-24)

Giữ **nguyên cấu trúc mạch mẫu**, sửa 6 điểm:

| # | Thay đổi so với mạch mẫu | Giá trị sơ bộ | Giải quyết |
|---|---|---|---|
| 1 | Nguồn 12 V → **24 V** | Adapter 24 V ≥ 1,5 A + tụ lọc 2200 µF/35 V + 100 nF | P4 |
| 2 | TIP31A/TIP32A → **Darlington bù TIP122 / TIP127** | 100 V, 5 A, hFE ≥ 1000 | Cần I_B chỉ ~1,1 mA, so với ~45 mA nếu dùng TIP31. TR3 không phải gánh dòng lớn |
| 3 | **Thêm bootstrap:** tách R3 thành R3a + R3b, tụ Cbs nối từ điểm giữa R3a–R3b về điểm giữa ngõ ra | R3a = R3b ≈ 1 kΩ, Cbs = 100 µF/35 V | P1 |
| 4 | **Thêm Re** ở cực E của TR1 và TR2 | 0,47 Ω / 2 W × 2 | P3 |
| 5 | Phân cực: 2 diode → **3 × 1N4148 + biến trở tinh chỉnh 200 Ω** nối tiếp. Diode áp sát tản nhiệt | Chỉnh dòng tĩnh khoảng 20–30 mA | Darlington cần khoảng 4 Vbe. Chỉnh được dòng tĩnh, bù nhiệt |
| 6 | **Hồi tiếp âm:** R1 lấy từ **điểm giữa ngõ ra** (thay vì từ +Vcc) về cực B của TR3. Thêm R_vào nối tiếp C1 | Av ≈ R1 / R_vào ≈ 14–16 | P2: điểm giữa tự giữ ≈ Vcc/2. Av ổn định, giảm méo |

Thêm (nên có):
- **C2 1000 µF → 2200 µF / 35 V**: tần số cắt với loa 8 Ω giảm từ 20 Hz xuống **9 Hz**.
- **Mạch Zobel** 10 Ω + 100 nF song song loa, chống dao động.
- **Tản nhiệt** cho TR1, TR2: mỗi con tiêu tán tối đa ≈ (Vcc/2)² / (π²·8) ≈ **1,8 W**. Một miếng tản nhỏ cho TO-220 là đủ.
- **Loa 8 Ω, công suất định mức ≥ 8–10 W.**

### ~~Phương án A — 12 V, ~0,7 W / 8 Ω~~ (không chọn)

Giữ nguồn 12 V và TIP31/TIP32, chỉ sửa điểm 3, 4, 6 (bootstrap, Re, hồi tiếp). Mạch đơn giản và rẻ, nhưng **phải hạ mục tiêu O1 từ 5 W xuống khoảng 0,5–0,7 W**.

## 5. Sơ đồ khối (theo phương án B)

```
 Điện thoại ──► [K1 Mạch vào] ──► [K2 Khuếch đại điện áp] ──► [K3 Phân cực AB] ──► [K4 Đẩy kéo AB] ──► [K5 Tụ ra] ──► Loa 8 Ω
  (jack 3.5)    cộng L+R,          TR3 2N3904, bootstrap      3×1N4148 + VR      TIP122/TIP127       2200 µF      + Zobel
                biến trở âm lượng,          ▲                                     + Re 0,47 Ω
                tụ C1                       └────────── Hồi tiếp R1 (từ điểm giữa) ◄──┘
                                    [K0 Nguồn 24 V DC] cấp cho K2, K3, K4
```

## 6. Kế hoạch triển khai

| Bước | Việc cụ thể |
|---|---|
| 1–2 | Chốt Input/Output **v1.3**: bỏ op-amp, nguồn đơn 24 V, giữ 5 W / 8 Ω, sửa lại O6–O8 |
| 3 | Vẽ sơ đồ khối như mục 5, viết bảng mô tả khối |
| 4 | Tính chi tiết: R1/R2/R_vào (điểm giữa 12 V, Av), R3a/R3b/Cbs, dòng tĩnh, mạch vào + biến trở. Lập BOM |
| 5 | **Mô phỏng** (LTspice hoặc Proteus). Kiểm tra: điểm giữa ≈ 12 V, dòng tĩnh, 5 W chưa xén, méo giao điểm, đáp ứng 20 Hz–20 kHz. Thử β min/max |
| 6 | Nguyên mẫu. ⚠ Breadboard chịu dòng kém, mà tầng ra có dòng đỉnh 1,1 A. Nên **hàn tầng công suất trên board đục lỗ**, phần tín hiệu nhỏ mới cắm breadboard. Thử với **điện trở tải 8 Ω / 10 W** trước khi gắn loa |
| 7–8 | PCB: đường nguồn và ngõ ra ≥ 1,5 mm. Mass hình sao. Đặt diode phân cực sát tản nhiệt |
| 9 | Test theo O1–O8. Cấp điện lần đầu: biến trở dòng tĩnh để **min**, nguồn hạn dòng (hoặc nối tiếp bóng đèn). Đo điểm giữa ≈ 12 V trước, rồi mới chỉnh dòng tĩnh |

## 7. Quyết định

- [x] Chọn **phương án B (24 V, 5 W)**, ngày 2026-11-24.
- [x] Linh kiện được tự chọn, không bắt buộc giữ TIP31/TIP32. Dùng **TIP122/TIP127** cho tầng ra và **2N3904** cho TR3.
- [ ] Các giá trị sơ bộ ở mục 4 sẽ được tính chính xác ở Bước 4 và kiểm tra bằng mô phỏng ở Bước 5.
