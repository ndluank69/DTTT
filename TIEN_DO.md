# THEO DÕI TIẾN ĐỘ

Trạng thái: ⬜ Chưa làm · 🟨 Đang làm · ✅ Xong · 🔁 Làm lại

| Bước | Nội dung | Người phụ trách | Bắt đầu | Hạn | Trạng thái | Ghi chú |
|---|---|---|---|---|---|---|
| 1 | Xác định Input | | 2026-11-24 | | 🟨 | Còn thiếu nguồn cấp (I2), chưa đo thực tế mức tín hiệu |
| 2 | Xác định Output | | 2026-11-24 | | 🟨 | v1.1 xong. Chờ chốt IC (vấn đề #3) |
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
| 2 | 2026-11-24 | 1 | Chưa xác định nguồn cấp (I2): cần ≥ ±12 V cho 8,9 V đỉnh + sụt áp IC | Chọn IC công suất ở Bước 3 → chốt nguồn | Mở |
| 3 | 2026-11-24 | 3–4 | Av thấp (~15,7) có thể dưới hệ số khuếch đại ổn định tối thiểu của một số IC công suất (VD: TDA2050 khuyến nghị ≥ 24 dB) | Av = 23,9 dB, sát ngưỡng 24 dB của TDA2050 → ưu tiên LM1875 (ổn định từ Av ≥ 10), hoặc kiểm tra datasheet IC khác | Mở |
| 4 | 2026-11-24 | 1 | Mức tín hiệu 0,3–1 Vrms mới là số ước lượng | Đo bằng oscilloscope với file sine 1 kHz trên thiết bị sẽ dùng demo | Mở |
