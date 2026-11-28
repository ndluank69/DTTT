# BƯỚC 4 — VẼ SƠ ĐỒ NGUYÊN LÝ

**Mục tiêu:** Hiện thực từng khối bằng linh kiện cụ thể, tính toán giá trị.
**Đầu vào:** `03_SoDoKhoi/`, datasheet trong `00_TaiLieu/Datasheet/`.

| Thư mục | Chứa gì |
|---|---|
| `KiCad/` | Project KiCad `KhuechDai5W` (nguyên lý, sau này cả PCB) |
| `TinhToan/` | Tính toán giá trị linh kiện cho từng khối |
| `BOM/` | Danh sách linh kiện |
| `Xuat/` | PDF/PNG xuất từ sơ đồ (dùng cho báo cáo) |

## Đầu ra bắt buộc
- [x] File nguyên lý `KiCad/KhuechDai5W.kicad_sch` (Rev 2.3)
- [x] `TinhToan/04_TinhToan_vX.Y.md` — công thức → kết quả → giá trị chuẩn chọn (E12/E24)
- [x] `BOM/04_BOM_vX.Y.csv` — cột: `STT, Ky_hieu, Gia_tri, Footprint, So_luong, Ma_LK, Ghi_chu`
- [x] `Xuat/04_NguyenLy_v2.3.pdf` (+ `.png`, `04_ERC_v2.3.json`)

## Checklist hoàn thành (Gate → Bước 5)
- [x] Chạy ERC (Electrical Rule Check) không còn lỗi
- [x] Mỗi khối trên sơ đồ nguyên lý ứng với 1 khối ở Bước 3 (đặt nhãn/khung)
- [x] Mọi giá trị linh kiện có tính toán, công suất điện trở/điện áp tụ đã kiểm tra
- [x] Có tụ lọc nguồn cho IC, có điểm test (TP) cho tín hiệu quan trọng
- [x] Mọi linh kiện đều có datasheet và **mua được** trên thị trường — 8/8 bán dẫn + relay có datasheet, đã đối chiếu (2026-11-25). Thụ động: miễn datasheet (người dùng chốt). Mua được: người dùng xác nhận
