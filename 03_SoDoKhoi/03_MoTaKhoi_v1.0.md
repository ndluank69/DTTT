# BƯỚC 3 — MÔ TẢ KHỐI · v1.0

> Cập nhật: 2026-11-24 · Sơ đồ: `03_SoDoKhoi_v1.0.drawio` · Phương án: `03_PhuongAn_v1.0.md`

## Bảng mô tả khối

| Khối | Chức năng | Tín hiệu vào | Tín hiệu ra | Linh kiện chính (sơ bộ) |
|---|---|---|---|---|
| **K0 – Nguồn** | Cấp nguồn 24 V cho K2, K4. Bảo vệ chập mạch và cắm ngược cực, lọc nhiễu | Adapter 24 V DC (I2) | +24 V sạch, GND chung | Cầu chì 2 A, Schottky 1N5822, tụ 2200 µF / 35 V + 100 nF |
| **K1 – Mạch vào** | Nhận tín hiệu từ điện thoại, cộng L+R thành mono, chỉnh âm lượng, chặn DC | 0,3–1 Vrms từ jack 3.5 mm (I1) | Âm thanh mono, không DC | Jack 3.5 mm TRS, 2 × 10 kΩ, biến trở log (chốt ở B4, #8), C1 film, R_vào |
| **K2 – Khuếch đại điện áp** | Khuếch đại điện áp ~15 lần (tính từ jack). Nhận hồi tiếp âm từ điểm giữa. Có bootstrap để đủ dòng kích bán kỳ dương | Âm thanh mono từ K1 + hồi tiếp R1 từ K4 | Áp đã khuếch đại, dao động quanh ~12 V | TR3 2N3904, R1, R2, R4, R3a + R3b, Cbs 100 µF |
| **K3 – Phân cực AB** | Tạo áp lệch ≈ 4 Vbe giữa base hai transistor ra, để cả hai luôn dẫn nhẹ. Loại bỏ méo giao điểm, bù nhiệt | Áp từ K2 | 2 tín hiệu kích cho TIP122 và TIP127 | 3 × 1N4148 + biến trở 200 Ω (áp sát tản nhiệt) |
| **K4 – Đẩy kéo lớp AB** | Khuếch đại dòng. TIP122 đẩy bán kỳ dương, TIP127 kéo bán kỳ âm. Tạo điểm giữa 12 V | 2 tín hiệu kích từ K3 | 12 V DC ± 8,9 V đỉnh, dòng đỉnh 1,12 A | TIP122, TIP127, Re 0,47 Ω / 2 W × 2, tản nhiệt |
| **K5 – Ngõ ra** | Chặn DC 12 V không cho qua loa. Chống dao động cao tần | Điểm giữa từ K4 | 8,9 V đỉnh AC trên loa, tức 5 W (O1) | C2 2200 µF / 35 V, Zobel 10 Ω + 100 nF |
| *Loa* | Phát âm thanh | Từ K5 | Âm thanh | Loa 8 Ω, ≥ 10 W |

## Đường hồi tiếp

| Đường | Từ → Đến | Linh kiện | Mục đích |
|---|---|---|---|
| Hồi tiếp âm | Điểm giữa K4 → base TR3 (K2) | R1 | Giữ điểm giữa ≈ 12 V (O4). Cố định Av ≈ R1 / R_vào. Giảm méo |
| Bootstrap | Điểm giữa K4 → điểm nối R3a–R3b (K2) | Cbs 100 µF | Giữ áp trên R3b gần như không đổi. Nhờ đó luôn đủ dòng kích TIP122 khi ngõ ra lên cao |

## Đối chiếu Input/Output

| Yêu cầu | Khối đảm nhận |
|---|---|
| I1 – Tín hiệu từ điện thoại | K1 |
| I2 – Nguồn 24 V | K0 |
| O1 – 5 W / 8 Ω | K2 (biên độ) + K4 (dòng) + K5 |
| O2 – Av ≈ 15 | K1 (R_vào) + K2 (R1) |
| O3 – 20 Hz – 20 kHz | K1 (C1), K5 (C2) |
| O4 – Điểm giữa 12 V | K2 (hồi tiếp R1) |
| O5 – Xén đối xứng | K2 (bootstrap) + O4 |
| O6 – Không méo giao điểm | K3 |
| O7 – Dòng tĩnh 20–30 mA | K3 (biến trở) + K4 (Re) |
| O8 – Nhiệt độ < 60 °C | K4 (tản nhiệt), K3 (bù nhiệt) |
| O9 – Nghe tốt, không ù | K0 (lọc), K5 (Zobel), mass hình sao |
