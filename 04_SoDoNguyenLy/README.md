# BƯỚC 4 — VẼ SƠ ĐỒ NGUYÊN LÝ

**Mục tiêu:** Hiện thực từng khối bằng linh kiện cụ thể, tính toán giá trị.
**Đầu vào:** `03_SoDoKhoi/`, datasheet trong `00_TaiLieu/Datasheet/`.

| Thư mục | Chứa gì |
|---|---|
| (gốc) | File nguyên lý gốc của phần mềm (KiCad/Altium/Proteus…) |
| `TinhToan/` | Tính toán giá trị linh kiện cho từng khối |
| `BOM/` | Danh sách linh kiện |
| `Xuat/` | PDF/PNG xuất từ sơ đồ (dùng cho báo cáo) |

## Đầu ra bắt buộc
- [ ] File nguyên lý `04_NguyenLy_vX.Y.<duoi>`
- [x] `TinhToan/04_TinhToan_vX.Y.md` — công thức → kết quả → giá trị chuẩn chọn (E12/E24)
- [x] `BOM/04_BOM_vX.Y.csv` — cột: `STT, Ky_hieu, Gia_tri, Footprint, So_luong, Ma_LK, Ghi_chu`
- [ ] `Xuat/04_NguyenLy_vX.Y.pdf`

## Checklist hoàn thành (Gate → Bước 5)
- [ ] Chạy ERC (Electrical Rule Check) không còn lỗi
- [ ] Mỗi khối trên sơ đồ nguyên lý ứng với 1 khối ở Bước 3 (đặt nhãn/khung)
- [x] Mọi giá trị linh kiện có tính toán, công suất điện trở/điện áp tụ đã kiểm tra
- [ ] Có tụ lọc nguồn cho IC, có điểm test (TP) cho tín hiệu quan trọng
- [ ] Mọi linh kiện đều có datasheet và **mua được** trên thị trường
