# DỰ ÁN MẠCH ĐIỆN TỬ — DTTT

> **Tên mạch:** Mạch khuếch đại âm thanh 5 W / 8 Ω: đẩy kéo lớp AB bằng transistor rời, nguồn đơn 24 V (ngõ vào: điện thoại qua jack 3.5 mm)
> **Thành viên:** _(điền tên)_
> **Ngày bắt đầu:** 2026-11-24 · **Hạn nộp:** _(điền)_

## Quy trình 10 bước

| Bước | Nội dung | Thư mục | Đầu ra chính |
|---|---|---|---|
| 1 | Xác định Input | `01_Input/` | Bảng thông số đầu vào |
| 2 | Xác định Output | `02_Output/` | Bảng thông số đầu ra |
| 3 | Vẽ sơ đồ khối | `03_SoDoKhoi/` | Sơ đồ khối + mô tả từng khối |
| 4 | Vẽ sơ đồ nguyên lý | `04_SoDoNguyenLy/` | File nguyên lý, tính toán, BOM |
| 5 | Mô phỏng mạch | `05_MoPhong/` | File mô phỏng + kết quả |
| 6 | Làm nguyên mẫu (whiteboard) | `06_NguyenMau/` | Ảnh mạch + số liệu đo |
| 7 | Thiết kế PCB | `07_PCB/` | File PCB + Gerber |
| 8 | Đặt mạch → hàn linh kiện | `08_HanLinhKien/` | Mạch hoàn chỉnh + nhật ký hàn |
| 9 | Kiểm thử | `09_KiemThu/` | Biên bản kiểm thử |
| 10 | Viết báo cáo | `10_BaoCao/` | Báo cáo + slide |

Thư mục phụ:
- `00_TaiLieu/` — đề bài, datasheet, tài liệu tham khảo (dùng chung cho mọi bước).
- `99_LuuTru/` — phiên bản cũ, ý tưởng bị loại bỏ (không xoá, chỉ chuyển vào đây).

## File quản lý ở thư mục gốc

| File | Dùng để |
|---|---|
| `README.md` | Tổng quan dự án (file này) |
| `QUY_TAC.md` | Quy tắc đặt tên, phiên bản, điều kiện chuyển bước — **đọc trước khi làm** |
| `TIEN_DO.md` | Bảng theo dõi tiến độ, cập nhật mỗi khi xong một việc |
| `NHAT_KY.md` | Nhật ký thay đổi / quyết định thiết kế |

Mỗi thư mục bước có `README.md` riêng gồm: **mục tiêu, đầu vào, đầu ra bắt buộc, checklist hoàn thành**.
