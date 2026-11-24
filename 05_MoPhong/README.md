# BƯỚC 5 — MÔ PHỎNG MẠCH

**Mục tiêu:** Kiểm tra mạch đạt Output trước khi làm thật.
**Đầu vào:** `04_SoDoNguyenLy/`, bảng Output (`02_Output/`).

| Thư mục | Chứa gì |
|---|---|
| `File/` | File mô phỏng (Proteus/LTspice/Multisim…) |
| `KetQua/` | Ảnh chụp dạng sóng, số liệu xuất |

## Đầu ra bắt buộc
- [ ] File mô phỏng `05_MoPhong_<TruongHop>_vX.Y.<duoi>`
- [ ] `05_KetQuaMoPhong_vX.Y.md` — bảng kết quả (mẫu bên dưới) + ảnh trong `KetQua/`

## Mẫu bảng kết quả

| Output | Yêu cầu | Lý thuyết | Mô phỏng | Sai số | Đạt? |
|---|---|---|---|---|---|
| O1 | 5 V ±2% | 5.00 V | 4.97 V | 0.6% | ✅ |

## Các trường hợp nên mô phỏng
- Danh định · Input min · Input max · Tải max · (nếu có) quá độ khi bật nguồn

## Checklist hoàn thành (Gate → Bước 6)
- [ ] Mọi Output đều được mô phỏng và **đạt**
- [ ] Đã thử ở biên (Input min/max, tải max)
- [ ] Nếu phải sửa nguyên lý ⇒ đã quay lại Bước 4, tăng phiên bản, ghi `NHAT_KY.md`
