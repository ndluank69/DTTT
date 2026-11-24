# QUY TẮC QUẢN LÝ DỰ ÁN

## 1. Quy tắc chuyển bước (Gate)

1. **Làm tuần tự.** Chỉ chuyển sang bước N+1 khi checklist trong `0N_.../README.md` của bước N đã tick đủ.
2. **Được quay lại.** Nếu bước sau phát hiện lỗi của bước trước (VD: mô phỏng sai → sửa nguyên lý):
   - Quay về bước gốc, sửa, **tăng phiên bản** file.
   - Ghi lý do vào `NHAT_KY.md`.
   - Chạy lại các bước bị ảnh hưởng (sửa nguyên lý ⇒ mô phỏng lại ⇒ cập nhật PCB…).
3. **Nguồn sự thật duy nhất:** thông số Input/Output chỉ được định nghĩa ở `01_Input/` và `02_Output/`. Các bước sau chỉ tham chiếu, không tự đặt lại số khác.
4. **Không bắt đầu đặt mạch PCB (bước 8) khi nguyên mẫu (bước 6) chưa chạy đúng.**

## 2. Quy tắc đặt tên file

```
<Buoc>_<NoiDung>_v<PhienBan>.<duoi>
```

| Ví dụ | Ý nghĩa |
|---|---|
| `04_NguyenLy_v1.0.kicad_sch` | Sơ đồ nguyên lý, phiên bản 1.0 |
| `05_MoPhong_TaiDinhMuc_v1.1.asc` | Mô phỏng trường hợp tải định mức |
| `06_DoDac_2026-12-01.xlsx` | Số liệu đo ngày 01/12/2026 |
| `09_KiemThu_TC03_v1.0.png` | Ảnh kết quả test case 03 |

- **Không dấu tiếng Việt, không khoảng trắng** trong tên file/thư mục (phần mềm EDA và mô phỏng hay lỗi với Unicode). Dùng `_` hoặc `-`.
- Ngày viết dạng `YYYY-MM-DD` để sắp xếp đúng thứ tự.
- Ảnh chụp: `<Buoc>_<MoTa>_<YYYY-MM-DD>_<STT>.jpg`, VD `08_HanXong_MatTren_2026-12-10_01.jpg`.
- **Ngoại lệ: project KiCad** (`04_SoDoNguyenLy/KiCad/KhuechDai5W.*`) giữ **tên cố định**, vì KiCad liên kết file nguyên lý với file PCB theo tên. Phiên bản ghi ở ô **Rev** trong khung tên của bản vẽ, lịch sử quản lý bằng git. File xuất (PDF, PNG, Gerber) vẫn đặt tên theo quy tắc, VD `04_NguyenLy_v1.0.pdf`. File PCB ở Bước 7 nằm **cùng thư mục KiCad** này, không chép sang `07_PCB/File/`.

## 3. Quy tắc phiên bản

| Thay đổi | Tăng | Ví dụ |
|---|---|---|
| Sửa nhỏ (giá trị linh kiện, nhãn, chú thích) | số phụ | v1.0 → v1.1 |
| Đổi cấu trúc mạch (thêm/bỏ khối, đổi IC) | số chính | v1.3 → v2.0 |

- Chỉ giữ **phiên bản mới nhất** trong thư mục bước; bản cũ chuyển vào `99_LuuTru/<Buoc>/`.
- Mỗi lần tăng phiên bản ⇒ thêm 1 dòng vào `NHAT_KY.md`.
- Khuyến nghị dùng **git** để có lịch sử đầy đủ (đã có sẵn `.gitignore`).

## 4. Quy tắc tài liệu & số liệu

- **Datasheet** của mọi linh kiện trong BOM phải có trong `00_TaiLieu/Datasheet/`, tên file = mã linh kiện (VD `LM7805.pdf`).
- **Mọi giá trị linh kiện phải có tính toán** trong `04_SoDoNguyenLy/TinhToan/` (công thức + kết quả + giá trị chuẩn chọn).
- **Số liệu đo** (bước 6, 9) ghi kèm: ngày, dụng cụ đo, điều kiện (nguồn, tải), người đo.
- **So sánh 3 cột** cho mỗi thông số quan trọng: *Lý thuyết – Mô phỏng – Thực tế* → dùng trực tiếp trong báo cáo.
- Ảnh/hình dùng cho báo cáo: chép (hoặc trỏ) vào `10_BaoCao/HinhAnh/`.

## 5. Quy tắc an toàn khi làm phần cứng

- Kiểm tra ngắn mạch nguồn–GND bằng đồng hồ **trước khi cấp điện lần đầu**.
- Cấp nguồn có giới hạn dòng (nếu có nguồn lab), tăng dần.
- Kiểm tra chiều linh kiện phân cực (tụ hoá, diode, LED, IC) trước khi hàn.
- Không chạm vào mạch khi đang cấp điện áp cao.

## 6. Nhịp cập nhật

- Xong một việc ⇒ tick vào `TIEN_DO.md`.
- Ra quyết định thiết kế / gặp lỗi / sửa lỗi ⇒ ghi `NHAT_KY.md`.
- Cuối mỗi tuần: rà `TIEN_DO.md`, cập nhật cột "Trạng thái" và "Hạn".
