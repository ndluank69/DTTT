# BƯỚC 6 — LÀM NGUYÊN MẪU (WHITEBOARD / BREADBOARD)

**Mục tiêu:** Lắp thử mạch thật trên bo cắm để xác nhận hoạt động trước khi làm PCB.
**Đầu vào:** Sơ đồ nguyên lý + BOM (`04_SoDoNguyenLy/`), kết quả mô phỏng.

| Thư mục | Chứa gì |
|---|---|
| `HinhAnh/` | Ảnh mạch cắm, ảnh dao động ký |
| `DoDac/` | Bảng số liệu đo (`06_DoDac_YYYY-MM-DD.xlsx/.csv`) |
| `File/` | Script, file thử: `06_TaoSineThu_v1.0.m` (MATLAB, tạo WAV sine 50 Hz / 100 Hz / 1 kHz để đo mức vào I1) |

## Đầu ra bắt buộc
- [ ] Ảnh mạch nguyên mẫu đang hoạt động
- [ ] `06_KetQuaNguyenMau.md` — bảng so sánh *Lý thuyết – Mô phỏng – Thực tế*
- [ ] Ghi lại mọi chỗ phải sửa so với nguyên lý (nếu có)

## Mẫu ghi đo

| Ngày | Output | Lý thuyết | Mô phỏng | Đo thực tế | Dụng cụ | Điều kiện | Đạt? |
|---|---|---|---|---|---|---|---|
| | O1 | 5.00 V | 4.97 V | 4.95 V | VOM | Vin=12V, tải 10Ω | ✅ |

## Checklist hoàn thành (Gate → Bước 7)
- [ ] Mạch nguyên mẫu đạt tất cả Output
- [ ] Mọi thay đổi trên bo cắm đã được **cập nhật ngược lại** vào sơ đồ nguyên lý (Bước 4)
- [ ] Đã chốt linh kiện thực tế (kiểu chân, kích thước) để chọn footprint cho PCB
