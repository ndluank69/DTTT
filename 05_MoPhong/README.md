# BƯỚC 5 — MÔ PHỎNG MẠCH

**Mục tiêu:** Kiểm tra mạch đạt Output trước khi làm thật.
**Đầu vào:** `04_SoDoNguyenLy/`, bảng Output (`02_Output/`).

| Thư mục | Chứa gì |
|---|---|
| `File/` | File mô phỏng (Proteus/LTspice/Multisim…) |
| `KetQua/` | Ảnh chụp dạng sóng, số liệu xuất |

## Đầu ra bắt buộc
- [x] File mô phỏng `05_MoPhong_<TruongHop>_vX.Y.<duoi>` (ngspice `.cir`, chạy bằng `File/05_ChayMoPhong_v2.2.py` và `File/05_KiemTraBien_v2.2.py`)
- [x] `05_KetQuaMoPhong_vX.Y.md` — bảng kết quả (mẫu bên dưới) + ảnh trong `KetQua/`

## Mẫu bảng kết quả

| Output | Yêu cầu | Lý thuyết | Mô phỏng | Sai số | Đạt? |
|---|---|---|---|---|---|
| O1 | 5 V ±2% | 5.00 V | 4.97 V | 0.6% | ✅ |

## Các trường hợp nên mô phỏng
- Danh định · Input min · Input max · Tải max · (nếu có) quá độ khi bật nguồn

## Checklist hoàn thành (Gate → Bước 6)
- [x] Mọi Output đều được mô phỏng và **đạt** — v2.2 (Rev 2.2): O1–O7, O9 đạt. O8 (nhiệt độ) không mô phỏng được, đo ở Bước 6/9
- [x] Đã thử ở biên (Input min/max, nguồn ±5%, nhiệt độ, bật/tắt nguồn). Kiểm tra mở rộng (ứng suất, tải thực tế, gợn nguồn, sai số linh kiện): `05_KiemTraBien_v2.2.md`
- [x] Nếu phải sửa nguyên lý ⇒ đã quay lại Bước 4, tăng phiên bản, ghi `NHAT_KY.md` (Rev 1.0 → Rev 2.0)
