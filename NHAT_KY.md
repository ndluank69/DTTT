# NHẬT KÝ THAY ĐỔI & QUYẾT ĐỊNH THIẾT KẾ

Ghi mới nhất lên trên. Mỗi dòng: ngày · bước · file/phiên bản · nội dung · lý do.

| Ngày | Bước | File / Phiên bản | Thay đổi | Lý do |
|---|---|---|---|---|
| 2026-11-24 | 1–2 | `01_Input_v1.2.md`, `02_Output_v1.2.md` | Kiến trúc: op-amp + **tầng đẩy kéo lớp AB rời**, hồi tiếp toàn mạch. Thêm O6 (méo giao điểm), O7 (dòng tĩnh), O8 (nhiệt độ). Nguồn dự kiến ±15 V. Rf, Rg, A100K giữ nguyên | Đề bài yêu cầu tự thiết kế tầng công suất, không dùng IC công suất (R3 trong `00_TaiLieu/DeBai/YEU_CAU.md`). Bản v1.1 ở `99_LuuTru/` |
| 2026-11-24 | 2 | `02_Output_v1.1.md` | Rg 1,8 kΩ → **1,5 kΩ**, Av 13,2 → **15,7** (23,9 dB). Fc tụ Rg 4 Hz → 4,8 Hz | Bù suy giảm 0,909 của mạch vào; dư ~13% để đạt 5 W với nguồn 0,5 Vrms. Bản cũ ở `99_LuuTru/02/` |
| 2026-11-24 | 1 | `01_Input_v1.1.md` | Biến trở A10K → **A100K** | A10K + R cộng 10k chỉ còn 65% tín hiệu (~2,3 W); A100K còn 91%, Zin ≈ 18,3 kΩ/kênh. Bản cũ ở `99_LuuTru/01/` |
| 2026-11-24 | 2 | `02_Output_v1.0.md` | Output: 5 W / 8 Ω (8,9 V đỉnh), Av = 1 + 22k/1,8k ≈ 13,2, tụ 22 µF nối tiếp Rg | Tính theo nguồn yếu 0,5 Vrms. Tụ 22 µF giữ hệ số khuếch đại DC = 1 |
| 2026-11-24 | 1 | `01_Input_v1.0.md` | Input: jack 3.5 mm TRS, 0,3–1 Vrms, 20 Hz–20 kHz, mono cộng L+R qua 2 × 10 kΩ, mạch vào A10K + 1 µF + 100 kΩ | Nguồn phát là điện thoại/PC (line-out hoặc tai nghe) |
| 2026-11-24 | — | — | Khởi tạo cấu trúc dự án | |
