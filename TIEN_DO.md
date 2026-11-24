# THEO DÕI TIẾN ĐỘ

Trạng thái: ⬜ Chưa làm · 🟨 Đang làm · ✅ Xong · 🔁 Làm lại

| Bước | Nội dung | Người phụ trách | Bắt đầu | Hạn | Trạng thái | Ghi chú |
|---|---|---|---|---|---|---|
| 1 | Xác định Input | | 2026-11-24 | | 🟨 | Còn thiếu nguồn cấp (I2), chưa đo thực tế mức tín hiệu |
| 2 | Xác định Output | | 2026-11-24 | | 🟨 | v1.2: thêm yêu cầu cho lớp AB (O6–O8). Chờ chốt nguồn (#2) |
| 3 | Vẽ sơ đồ khối | | | | ⬜ | |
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
| 2 | 2026-11-24 | 1 | Chưa chốt nguồn cấp (I2). Op-amp cần tạo ≈ 10,2–10,9 V đỉnh | Dự kiến ±15 V. Chốt cùng transistor và op-amp ở Bước 4 | Mở |
| 3 | 2026-11-24 | 3–4 | ~~Chọn IC công suất ổn định với Av ≈ 15,7~~ | Không còn áp dụng: đề bài yêu cầu tầng đẩy kéo AB rời (R3), không dùng IC công suất | ✅ Đóng |
| 4 | 2026-11-24 | 1 | Mức tín hiệu 0,3–1 Vrms mới là số ước lượng | Đo bằng oscilloscope với file sine 1 kHz trên thiết bị sẽ dùng demo | Mở |
| 5 | 2026-11-24 | 3–4 | Op-amp không đủ dòng kích trực tiếp transistor công suất (cần I_B ≈ 28–45 mA với hFE 25–40) | Chọn ở Bước 3: (a) Darlington bù TIP122/TIP127, hoặc (b) driver BD139/BD140 + công suất TIP41C/TIP42C (hoặc 2SC5200/2SA1943) | Mở |
| 6 | 2026-11-24 | 3–4 | Chọn cách phân cực AB và chống trôi nhiệt | 2–4 diode hoặc mạch nhân Vbe (có biến trở chỉnh dòng tĩnh), Re 0,22–0,47 Ω, diode/transistor nhân Vbe gắn lên tản nhiệt. Chốt ở Bước 3–4 | Mở |
