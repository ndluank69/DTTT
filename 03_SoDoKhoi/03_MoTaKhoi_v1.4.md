# BƯỚC 3 — MÔ TẢ KHỐI · v1.4

> Cập nhật: 2026-11-25 (v1.2: K3 đổi sang nhân Vbe, thêm K6 relay trễ loa — theo mô phỏng `05_KetQuaMoPhong_v1.0` §4; v1.3: K6 zener 16 V, R15 68k; v1.4: K2 R2 6,2k + RV1 5k) · Sơ đồ: `03_SoDoKhoi_v1.4.drawio` · Giá trị: `04_SoDoNguyenLy/TinhToan/04_TinhToan_v2.2.md` · Phương án: `03_PhuongAn_v1.0.md`

## Bảng mô tả khối

| Khối | Chức năng | Tín hiệu vào | Tín hiệu ra | Linh kiện chính (sơ bộ) |
|---|---|---|---|---|
| **K0 – Nguồn** | Cấp nguồn 24 V cho K2, K4, K6. Bảo vệ chập mạch và cắm ngược cực, lọc nhiễu | Adapter 24 V DC (I2) | +24 V sạch, GND chung, VADP (áp adapter trước diode) cho K6 | Cầu chì T1,5 A, Schottky 1N5822, tụ 2200 µF / 35 V + 100 nF |
| **K1 – Mạch vào** | Nhận tín hiệu từ điện thoại, cộng L+R thành mono, chỉnh âm lượng, chặn DC | 0,3–1 Vrms từ jack 3.5 mm (I1) | Âm thanh mono, không DC | Jack 3.5 mm TRS, 2 × 10 kΩ, RV3 A10K (log), C1 10 µF, R8 1 kΩ |
| **K2 – Khuếch đại điện áp** | Khuếch đại điện áp ~15 lần (tính từ jack). Nhận hồi tiếp âm từ điểm giữa. Có bootstrap để đủ dòng kích bán kỳ dương | Âm thanh mono từ K1 + hồi tiếp R1 từ K4 | Áp đã khuếch đại, dao động quanh ~12 V | Q3 BC547C, R1 120k, R2 6,2k + RV1 5k, R4 22 Ω, R3 = R5 = 1,8k, C3 100 µF |
| **K3 – Phân cực AB** | Tạo áp lệch ≈ 4 Vbe giữa base hai transistor ra, để cả hai luôn dẫn nhẹ. Loại bỏ méo giao điểm, bù nhiệt | Áp từ K2 | 2 tín hiệu kích cho TIP122 và TIP127 | Mạch nhân Vbe: Q4 BD139 (gắn chung tản nhiệt), R12 2,2k, R13 560 Ω + RV2 trimmer 500 Ω |
| **K4 – Đẩy kéo lớp AB** | Khuếch đại dòng. TIP122 đẩy bán kỳ dương, TIP127 kéo bán kỳ âm. Tạo điểm giữa 12 V | 2 tín hiệu kích từ K3 | 12 V DC ± 8,9 V đỉnh, dòng đỉnh 1,12 A | Q1 TIP122, Q2 TIP127, R9 = R10 = 0,47 Ω / 2 W, tản nhiệt |
| **K5 – Ngõ ra** | Chặn DC 12 V không cho qua loa. Chống dao động cao tần | Điểm giữa từ K4 | ± 8,9 V đỉnh AC (đã chặn DC) | C2 2200 µF / 35 V, Zobel R11 10 Ω + C6 100 nF, R17 150 Ω (nạp C2 khi relay hở) |
| **K6 – Trễ loa** | Chỉ nối loa sau ≈ 2 s khi bật nguồn. Ngắt loa ngay khi mất adapter. Chống tiếng "bụp" | Tín hiệu từ K5, VADP từ K0 | 8,9 V đỉnh trên loa, tức 5 W (O1) | Relay K1 SRD-24VDC-SL-C (tiếp điểm NO), Q5 + Q6 BC547C, zener D5 BZX55C16, R15 68k + C7 22 µF, D1–D3 1N4148, R14, R16 |
| *Loa* | Phát âm thanh | Từ K6 | Âm thanh | Loa 8 Ω, ≥ 10 W |

## Đường hồi tiếp

| Đường | Từ → Đến | Linh kiện | Mục đích |
|---|---|---|---|
| Hồi tiếp âm | Điểm giữa K4 → base Q3 (K2) | R1 120k | Giữ điểm giữa ≈ 12 V (O4). Cố định Av ≈ R1 / R_vào. Giảm méo |
| Bootstrap | Điểm giữa K4 → điểm nối R3–R5 (K2) | C3 100 µF | Giữ áp trên R3b gần như không đổi. Nhờ đó luôn đủ dòng kích TIP122 khi ngõ ra lên cao |

## Đối chiếu Input/Output

| Yêu cầu | Khối đảm nhận |
|---|---|
| I1 – Tín hiệu từ điện thoại | K1 |
| I2 – Nguồn 24 V | K0 |
| O1 – 5 W / 8 Ω | K2 (biên độ) + K4 (dòng) + K5 + K6 (tiếp điểm relay) |
| O2 – Av ≈ 15 | K1 (R_vào) + K2 (R1) |
| O3 – 20 Hz – 20 kHz | K1 (C1), K5 (C2) |
| O4 – Điểm giữa 12 V | K2 (hồi tiếp R1, chỉnh bằng RV1) |
| O5 – Xén đối xứng | K2 (bootstrap) + O4 |
| O6 – Không méo giao điểm | K3 |
| O7 – Dòng tĩnh 20–30 mA | K3 (RV2) + K4 (Re) |
| O8 – Nhiệt độ < 60 °C | K4 (tản nhiệt), K3 (bù nhiệt bằng Q4) |
| O9 – Nghe tốt, không ù, không "bụp" | K0 (lọc), K5 (Zobel), K6 (trễ loa), mass hình sao |
