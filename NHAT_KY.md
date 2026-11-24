# NHẬT KÝ THAY ĐỔI & QUYẾT ĐỊNH THIẾT KẾ

Ghi mới nhất lên trên. Mỗi dòng: ngày · bước · file/phiên bản · nội dung · lý do.

| Ngày | Bước | File / Phiên bản | Thay đổi | Lý do |
|---|---|---|---|---|
| 2026-11-24 | 4 | `KiCad/KhuechDai5W.kicad_sch` Rev 1.0, `04_BOM_v1.1.csv` | Vẽ nguyên lý KiCad theo bố cục mạch mẫu (34 linh kiện, 23 nút). ERC 0 lỗi/0 cảnh báo. Netlist đối chiếu khớp 23/23 nút với bảng kết nối trong `04_TinhToan_v1.0` §0. Thêm TP1 (M), TP2 (E1), TP3 (GND). Gán footprint cho mọi linh kiện | TP dùng để chỉnh V(M) và dòng tĩnh. Project KiCad giữ tên cố định (QUY_TAC §2) |
| 2026-11-24 | 3–4 | `04_TinhToan_v1.0.md`, `04_BOM_v1.0.csv`, `03_SoDoKhoi_v1.1`, `03_MoTaKhoi_v1.1` | Tính toán: V_M = 12,2 V (chỉnh bằng RV1), I_C3 = 2,8 mA (R3 = R5 = 1,8k), I_q = 25 mA (RV2 500 Ω), Av ≈ 15,3 (R1 120k, R8 1k). Đổi Q3 2N3904 → **BC547C**, biến trở âm lượng A100K → **A10K**, R4 100 → 22 Ω, C1 → 10 µF. Cầu chì T1,5 A. Sơ đồ khối cập nhật v1.1 | BC547C có β cao nên điểm giữa ổn định hơn. A10K cho đường vặn âm lượng đều. R4 nhỏ để tăng biên độ âm. Chi tiết ở §8 của file tính toán |
| 2026-11-24 | 3 | `03_SoDoKhoi_v1.0.png/.pdf` | Duyệt sơ đồ khối, xuất ảnh, hoàn thành Bước 3 | Người dùng xác nhận "Ổn rồi" |
| 2026-11-24 | 3 | `03_SoDoKhoi_v1.0.drawio`, `03_MoTaKhoi_v1.0.md` | Sơ đồ khối 6 khối K0–K5 + đường hồi tiếp và bootstrap. Bảng mô tả khối, đối chiếu I/O | Theo phương án B |
| 2026-11-24 | 1–3 | `01_Input_v1.3.md`, `02_Output_v1.3.md`, `03_PhuongAn_v1.0.md` | **Chốt phương án B:** nguồn đơn 24 V, TIP122/TIP127, bootstrap, Re 0,47 Ω, 3 × 1N4148 + biến trở 200 Ω, hồi tiếp R1 từ điểm giữa. Bỏ Rf/Rg của op-amp. Output O1–O9 (thêm O4 điểm giữa 12 V, O7 dòng tĩnh 20–30 mA, O9 nghe thử). Input thêm cầu chì, diode chống ngược cực | Người dùng chọn B để giữ 5 W. Linh kiện được tự chọn. Bản cũ ở `99_LuuTru/` |
| 2026-11-24 | 3 | `03_PhuongAn_v0.1.md` | Phân tích mạch mẫu đẩy kéo AB 12 V. Đề xuất phương án B (24 V, Darlington, bootstrap, Re, hồi tiếp từ điểm giữa) và phương án A (12 V) | Đề bài dựa trên mạch mẫu, không dùng op-amp (R4). Kiến trúc op-amp ở v1.2 bị bỏ |
| 2026-11-24 | 1–2 | `01_Input_v1.2.md`, `02_Output_v1.2.md` | Kiến trúc: op-amp + **tầng đẩy kéo lớp AB rời**, hồi tiếp toàn mạch. Thêm O6 (méo giao điểm), O7 (dòng tĩnh), O8 (nhiệt độ). Nguồn dự kiến ±15 V. Rf, Rg, A100K giữ nguyên | Đề bài yêu cầu tự thiết kế tầng công suất, không dùng IC công suất (R3 trong `00_TaiLieu/DeBai/YEU_CAU.md`). Bản v1.1 ở `99_LuuTru/` |
| 2026-11-24 | 2 | `02_Output_v1.1.md` | Rg 1,8 kΩ → **1,5 kΩ**, Av 13,2 → **15,7** (23,9 dB). Fc tụ Rg 4 Hz → 4,8 Hz | Bù suy giảm 0,909 của mạch vào; dư ~13% để đạt 5 W với nguồn 0,5 Vrms. Bản cũ ở `99_LuuTru/02/` |
| 2026-11-24 | 1 | `01_Input_v1.1.md` | Biến trở A10K → **A100K** | A10K + R cộng 10k chỉ còn 65% tín hiệu (~2,3 W); A100K còn 91%, Zin ≈ 18,3 kΩ/kênh. Bản cũ ở `99_LuuTru/01/` |
| 2026-11-24 | 2 | `02_Output_v1.0.md` | Output: 5 W / 8 Ω (8,9 V đỉnh), Av = 1 + 22k/1,8k ≈ 13,2, tụ 22 µF nối tiếp Rg | Tính theo nguồn yếu 0,5 Vrms. Tụ 22 µF giữ hệ số khuếch đại DC = 1 |
| 2026-11-24 | 1 | `01_Input_v1.0.md` | Input: jack 3.5 mm TRS, 0,3–1 Vrms, 20 Hz–20 kHz, mono cộng L+R qua 2 × 10 kΩ, mạch vào A10K + 1 µF + 100 kΩ | Nguồn phát là điện thoại/PC (line-out hoặc tai nghe) |
| 2026-11-24 | — | — | Khởi tạo cấu trúc dự án | |
