# BƯỚC 7 — THIẾT KẾ PCB

**Mục tiêu:** Vẽ mạch in từ sơ đồ nguyên lý đã kiểm chứng.
**Đầu vào:** Nguyên lý phiên bản cuối (đã qua Bước 6), linh kiện thực tế.

| Thư mục | Chứa gì |
|---|---|
| `File/` | (không dùng) File PCB nằm trong project KiCad `04_SoDoNguyenLy/KiCad/` (xem QUY_TAC §2) |
| `Gerber/` | Gerber + drill, nén thành `07_Gerber_vX.Y.zip` |
| `HinhAnh/` | Ảnh 2D/3D, bản in 1:1 để kiểm tra footprint |

## Đầu ra bắt buộc
- [ ] File PCB `07_PCB_vX.Y.<duoi>`
- [ ] Gerber `07_Gerber_vX.Y.zip` (hoặc bản in film nếu làm thủ công)
- [ ] Ảnh 3D mặt trên/dưới

## Quy tắc thiết kế gợi ý (chỉnh theo nơi gia công)
| Thông số | Gợi ý |
|---|---|
| Đường tín hiệu | ≥ 0.3 mm (làm thủ công: ≥ 0.6 mm) |
| Đường nguồn | ≥ 1 mm (tính theo dòng) |
| Khoảng cách tối thiểu | ≥ 0.3 mm |
| Lỗ khoan | đúng theo datasheet chân linh kiện |

## Checklist hoàn thành (Gate → Bước 8)
- [ ] Chạy DRC không còn lỗi, không còn ratsnest (dây chưa nối)
- [ ] In 1:1 ra giấy, đặt linh kiện thật lên để kiểm tra footprint
- [ ] Có ghi nhãn: tên mạch, phiên bản, chiều tụ/diode, chân nguồn vào
- [ ] Có lỗ bắt vít, có test point
- [ ] Netlist PCB khớp với nguyên lý phiên bản cuối
