# THEO DÕI TIẾN ĐỘ

Trạng thái: ⬜ Chưa làm · 🟨 Đang làm · ✅ Xong · 🔁 Làm lại

| Bước | Nội dung | Người phụ trách | Bắt đầu | Hạn | Trạng thái | Ghi chú |
|---|---|---|---|---|---|---|
| 1 | Xác định Input | | 2026-11-24 | 2026-11-24 | ✅ | v1.3. Còn đo thực tế mức tín hiệu (#4), làm ở Bước 6 |
| 2 | Xác định Output | | 2026-11-24 | 2026-11-24 | ✅ | v1.3: 5 W / 8 Ω, nguồn 24 V, O1–O9 |
| 3 | Vẽ sơ đồ khối | | 2026-11-24 | 2026-11-24 | ✅ | Sơ đồ khối v1.0 đã duyệt (drawio, png, pdf). Ảnh báo cáo: `10_BaoCao/HinhAnh/Hinh_3_1_SoDoKhoi.png` |
| 4 | Vẽ sơ đồ nguyên lý | | | | ⬜ | |
| 5 | Mô phỏng mạch | | | | ⬜ | |
| 6 | Làm nguyên mẫu (whiteboard) | | | | ⬜ | |
| 7 | Thiết kế PCB | | | | ⬜ | |
| 8 | Đặt mạch → hàn linh kiện | | | | ⬜ | |
| 9 | Kiểm thử | | | | ⬜ | |
| 10 | Viết báo cáo | | | | ⬜ | |

## Vấn đề đang mở

| # | Ngày | Bước | Mô tả vấn đề | Hướng xử lý | Trạng thái |
|---|---|---|---|---|---|
| 1 | 2026-11-24 | 1–2 | Biến trở A10K sau 2 điện trở cộng 10 kΩ làm tín hiệu giảm còn 65%, chỉ đạt ~2,3 W | **Đã chốt:** A100K (còn 91%) + Rg = 1,5 kΩ (Av ≈ 15,7). Đạt ~6,3 W max với nguồn 0,5 Vrms. Cập nhật v1.1 | ✅ Đóng |
| 2 | 2026-11-24 | 1 | Chưa chốt nguồn cấp (I2). Op-amp cần tạo ≈ 10,2–10,9 V đỉnh | **Đã chốt: nguồn đơn 24 V ≥ 1,5 A**, kèm cầu chì và diode chống ngược cực | ✅ Đóng |
| 3 | 2026-11-24 | 3–4 | ~~Chọn IC công suất ổn định với Av ≈ 15,7~~ | Không còn áp dụng: đề bài yêu cầu tầng đẩy kéo AB rời (R3), không dùng IC công suất | ✅ Đóng |
| 4 | 2026-11-24 | 1 | Mức tín hiệu 0,3–1 Vrms mới là số ước lượng | Đo bằng oscilloscope với file sine 1 kHz trên thiết bị sẽ dùng demo | Mở |
| 5 | 2026-11-24 | 3–4 | ~~(kiến trúc op-amp)~~ Op-amp không đủ dòng kích trực tiếp transistor công suất (cần I_B ≈ 28–45 mA với hFE 25–40) | Chọn ở Bước 3: (a) Darlington bù TIP122/TIP127, hoặc (b) driver BD139/BD140 + công suất TIP41C/TIP42C (hoặc 2SC5200/2SA1943) | ✅ Đóng: bỏ op-amp. Thay bằng #7 |
| 6 | 2026-11-24 | 3–4 | Chọn cách phân cực AB và chống trôi nhiệt | Đề xuất: 3 × 1N4148 + biến trở 200 Ω, Re 0,47 Ω, diode áp tản nhiệt (xem `03_PhuongAn_v1.0.md`) | Mở |
| 7 | 2026-11-24 | 1–4 | Mạch mẫu 12 V chỉ đạt ~0,1 W với loa 8 Ω (thiếu bootstrap). Kể cả khi đã sửa, 12 V cũng chỉ được ~0,7 W | **Đã chốt phương án B:** 24 V, TIP122/TIP127, 5 W. Xem `03_PhuongAn_v1.0.md` | ✅ Đóng |
| 8 | 2026-11-24 | 1, 4 | Biến trở A100K (chốt ở v1.1 cho op-amp) có thể không còn phù hợp. Mạch transistor dùng hồi tiếp song song có trở kháng vào ≈ R_vào (vài–vài chục kΩ) | Tính lại biến trở, R_vào, R1, C1 ở Bước 4. Có thể quay về A10K | Mở |
