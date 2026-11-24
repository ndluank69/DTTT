# BƯỚC 9 — KIỂM THỬ

**Mục tiêu:** Xác nhận mạch hoàn chỉnh đạt toàn bộ yêu cầu Output.
**Đầu vào:** Mạch đã hàn, bảng Output (`02_Output/` — cột "Cách đo kiểm").

| Thư mục | Chứa gì |
|---|---|
| `KetQua/` | Số liệu đo, file xuất từ dao động ký |
| `HinhAnh/` | Ảnh/video khi test |

## Đầu ra bắt buộc
- [ ] `09_BienBanKiemThu_vX.Y.md` — bảng test case (mẫu bên dưới)
- [ ] Bảng tổng hợp *Lý thuyết – Mô phỏng – Nguyên mẫu – PCB thực tế*

## Mẫu test case

| TC | Output | Điều kiện | Các bước | Kỳ vọng | Kết quả đo | Đạt? | Ảnh |
|---|---|---|---|---|---|---|---|
| TC01 | O1 | Vin=12V, tải 10Ω | Cấp nguồn, đo tại TP1 | 5 V ±2% | | | |

## Checklist hoàn thành (Gate → Bước 10)
- [ ] Mỗi Output có ít nhất 1 test case
- [ ] Đã test ở điều kiện biên (Input min/max, tải max), test chạy liên tục ≥ 30 phút
- [ ] Lỗi phát hiện được ghi vào `TIEN_DO.md` (Vấn đề đang mở) và đã xử lý
- [ ] Có video mạch hoạt động (dùng cho thuyết trình)
