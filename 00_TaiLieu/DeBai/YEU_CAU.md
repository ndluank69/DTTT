# YÊU CẦU ĐỀ BÀI / RÀNG BUỘC THIẾT KẾ

| # | Yêu cầu | Ngày ghi nhận | Ảnh hưởng |
|---|---|---|---|
| R1 | Mạch khuếch đại âm thanh, ngõ vào từ điện thoại / máy tính (jack 3.5 mm) | 2026-11-24 | Bước 1 |
| R2 | Công suất 5 W trên loa 8 Ω | 2026-11-24 | Bước 2 |
| R3 | **Tầng công suất phải tự thiết kế: mạch đẩy kéo lớp AB bằng transistor rời. Không dùng IC khuếch đại công suất** (TDA20xx, LM1875, LM386…) | 2026-11-24 | Bước 2–4 |
| R4 | Dựa theo mạch mẫu `00_TaiLieu/ThamKhao/MachMau_DayKeoAB_12V.png`: nguồn đơn, driver E chung 2N3904, phân cực bằng diode, cặp bù, tụ ra. **Không dùng op-amp.** Linh kiện được tự chọn (xác nhận 2026-11-24) | 2026-11-24 | Bước 2–4 |
