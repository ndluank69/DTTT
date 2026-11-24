# BƯỚC 8 — ĐẶT MẠCH → HÀN LINH KIỆN

**Mục tiêu:** Gia công PCB và hàn hoàn chỉnh.
**Đầu vào:** Gerber (`07_PCB/Gerber/`), BOM.

| Thư mục | Chứa gì |
|---|---|
| `MuaLinhKien/` | Đơn đặt mạch, hoá đơn mua linh kiện, bảng chi phí |
| `HinhAnh/` | Ảnh PCB trần, ảnh từng giai đoạn hàn, ảnh mạch hoàn chỉnh |

## Đầu ra bắt buộc
- [ ] `08_ChiPhi.csv` — cột: `Hang_muc, So_luong, Don_gia, Thanh_tien, Noi_mua`
- [ ] `08_NhatKyHan.md` — ngày, việc làm, sự cố
- [ ] Ảnh mạch hoàn chỉnh mặt trên + mặt dưới

## Thứ tự hàn khuyến nghị
1. Kiểm tra PCB trần: đứt mạch / chạm mạch (đo thông mạch)
2. Linh kiện thấp → cao: điện trở, diode → đế IC → tụ → transistor → jack, connector
3. Hàn khối nguồn trước, cấp điện thử, rồi mới hàn các khối sau

## Checklist hoàn thành (Gate → Bước 9)
- [ ] Đo ngắn mạch Nguồn–GND: **không chạm** trước khi cấp điện
- [ ] Đối chiếu chiều linh kiện phân cực với PCB
- [ ] Mối hàn bóng, không hàn nguội, không dính chân
- [ ] Đã vệ sinh nhựa thông
