# THEO DÕI TIẾN ĐỘ

Trạng thái: ⬜ Chưa làm · 🟨 Đang làm · ✅ Xong · 🔁 Làm lại

| Bước | Nội dung | Người phụ trách | Bắt đầu | Hạn | Trạng thái | Ghi chú |
|---|---|---|---|---|---|---|
| 1 | Xác định Input | | 2026-11-24 | 2026-11-25 | ✅ | v1.5 (dòng tiêu thụ tính cả relay; adapter tối thiểu cho relay). Còn đo thực tế mức tín hiệu (#4), làm ở Bước 6 |
| 2 | Xác định Output | | 2026-11-24 | 2026-11-24 | ✅ | v1.3: 5 W / 8 Ω, nguồn 24 V, O1–O9 |
| 3 | Vẽ sơ đồ khối | | 2026-11-24 | 2026-11-25 | ✅ | Sơ đồ khối v1.3 (K3 nhân Vbe, K6 relay trễ loa). Ảnh báo cáo: `10_BaoCao/HinhAnh/Hinh_3_1_SoDoKhoi.png` |
| 4 | Vẽ sơ đồ nguyên lý | | 2026-11-24 | 2026-11-25 | ✅ | Nguyên lý KiCad **Rev 2.3** (Rev 2.3: J1 → jack PJ-320E 4 cực chân cắm, ERC 0 lỗi, #19 · Rev 2.2: R2 6,2k + RV1 5k, nhân Vbe Q4, relay trễ loa K6, zener 16 V): ERC 0 lỗi, netlist khớp 28/28 nút với mô phỏng. Datasheet 8/8 (thụ động miễn). Rev 2.1 người dùng chốt; Rev 2.2 sửa #15 theo đồng ý của người dùng |
| 5 | Mô phỏng mạch | | 2026-11-25 | 2026-11-25 | ✅ | Mô phỏng v2.2 trên Rev 2.2: **O1–O7, O9 đạt** (5 W THD 0,49%, P_xén 6,16 W / 5,17 W @ 22,8 V, bụp 21 mV). Kiểm tra mở rộng v2.2 đạt hết (ứng suất, tải thực tế, gợn nguồn, sai số linh kiện). O8 đo ở Bước 6/9. Xem `05_KetQuaMoPhong_v2.2.md`, `05_KiemTraBien_v2.2.md` |
| 6 | Làm nguyên mẫu (whiteboard) | | | | ⬜ | Đã chuẩn bị script tạo sine thử `06_NguyenMau/File/06_TaoSineThu_v1.0.m` (đo #4) |
| 7 | Thiết kế PCB | | 2026-11-28 | | 🟨 | **Bản thử v0.4** (làm trước Bước 6 theo yêu cầu người dùng; theo nguyên lý Rev 2.3): bo 2 lớp **122 × 64 mm** (v0.1: 130 × 88, gọn hơn 32%), 46 linh kiện + 4 lỗ M3, phủ GND 2 mặt. **DRC: 0 vi phạm, 0 dây thiếu.** Sẽ cập nhật sau khi có kết quả Bước 6. Ảnh: `07_PCB/HinhAnh/07_PCB_*_v0.4.png` |
| 8 | Đặt mạch → hàn linh kiện | | | | ⬜ | |
| 9 | Kiểm thử | | | | ⬜ | |
| 10 | Viết báo cáo | | | | ⬜ | |

## Vấn đề đang mở

| # | Ngày | Bước | Mô tả vấn đề | Hướng xử lý | Trạng thái |
|---|---|---|---|---|---|
| 1 | 2026-11-24 | 1–2 | Biến trở A10K sau 2 điện trở cộng 10 kΩ làm tín hiệu giảm còn 65%, chỉ đạt ~2,3 W | **Đã chốt:** A100K (còn 91%) + Rg = 1,5 kΩ (Av ≈ 15,7). Đạt ~6,3 W max với nguồn 0,5 Vrms. Cập nhật v1.1 | ✅ Đóng |
| 2 | 2026-11-24 | 1 | Chưa chốt nguồn cấp (I2). Op-amp cần tạo ≈ 10,2–10,9 V đỉnh | **Đã chốt: nguồn đơn 24 V ≥ 1,5 A**, kèm cầu chì và diode chống ngược cực | ✅ Đóng |
| 3 | 2026-11-24 | 3–4 | ~~Chọn IC công suất ổn định với Av ≈ 15,7~~ | Không còn áp dụng: đề bài yêu cầu tầng đẩy kéo AB rời (R3), không dùng IC công suất | ✅ Đóng |
| 4 | 2026-11-24 | 1 | Mức tín hiệu 0,3–1 Vrms mới là số ước lượng | Đo bằng oscilloscope (sine 1 kHz) hoặc VOM (sine 100 Hz, kiểm chéo 50 Hz) trên thiết bị sẽ dùng demo, hở mạch và có tải. File thử tạo bằng `06_NguyenMau/File/06_TaoSineThu_v1.0.m`. Đạt nếu ≥ khoảng 0,42 Vrms (mô phỏng v2.2) | Mở |
| 5 | 2026-11-24 | 3–4 | ~~(kiến trúc op-amp)~~ Op-amp không đủ dòng kích trực tiếp transistor công suất (cần I_B ≈ 28–45 mA với hFE 25–40) | Chọn ở Bước 3: (a) Darlington bù TIP122/TIP127, hoặc (b) driver BD139/BD140 + công suất TIP41C/TIP42C (hoặc 2SC5200/2SA1943) | ✅ Đóng: bỏ op-amp. Thay bằng #7 |
| 6 | 2026-11-24 | 3–4 | Chọn cách phân cực AB và chống trôi nhiệt | **Đã chốt:** 3 × 1N4148 + trimmer 500 Ω (RV2), Re 0,47 Ω, I_q = 25 mA (V_Re ≈ 11,8 mV). Xem `04_TinhToan_v1.0.md` §4 | ✅ Đóng |
| 7 | 2026-11-24 | 1–4 | Mạch mẫu 12 V chỉ đạt ~0,1 W với loa 8 Ω (thiếu bootstrap). Kể cả khi đã sửa, 12 V cũng chỉ được ~0,7 W | **Đã chốt phương án B:** 24 V, TIP122/TIP127, 5 W. Xem `03_PhuongAn_v1.0.md` | ✅ Đóng |
| 8 | 2026-11-24 | 1, 4 | Biến trở A100K (chốt ở v1.1 cho op-amp) có thể không còn phù hợp. Mạch transistor dùng hồi tiếp song song có trở kháng vào ≈ R_vào (vài–vài chục kΩ) | **Đã chốt: A10K**, R1 = 120k, R8 = 1k, C1 = 10 µF → Av ≈ 15,3. A100K vặn quá gắt (−18 dB ở 75%). Xem `04_TinhToan_v1.0.md` §6 | ✅ Đóng |
| 9 | 2026-11-24 | 5–6 | Tiếng "bụp" khi bật nguồn do C2 nạp qua loa (V_M 0 → 12 V) | Mô phỏng Rev 1.0: xung 9,2 V / 1,15 A trên loa. **Rev 2.0: thêm K6 relay trễ loa** (đóng sau 2,16 s, nhả 2,5 ms khi rút adapter) → còn 13 mV | ✅ Đóng (nghe thử lại ở Bước 9) |
| 10 | 2026-11-24 | 4–5 | Các giá trị Vbe, Vce(sat) Darlington là ước lượng, P_clip ≈ 6 W chỉ là tính tay | Kiểm chứng bằng mô phỏng (Bước 5) với model SPICE TIP122/TIP127 | ✅ Đóng: model onsemi cho P_xén (THD 1%) = 6,30 W @ 24 V, 5,54 W @ 22,8 V |
| 11 | 2026-11-25 | 4–5 | RV1 phải vặn 96% (1 921 / 2 000 Ω) mới đạt V_M = 12,2 V; khoảng chỉnh 12,13–14,47 V | **Rev 2.0: R2 = 7,5k** → RV1 = 1 219 Ω (61%), khoảng chỉnh 11,52–13,51 V | ✅ Đóng |
| 12 | 2026-11-25 | 4–5 | Dòng tĩnh trôi: 25 → 41 mA ở 60 °C (+0,47 mA/°C); 13–42 mA khi nguồn ±5%. O7 không đạt | **Rev 2.0: nhân Vbe Q4 BD139** + R12 2,2k + R13 560 + RV2 500. I_q: 60 °C = 16,3 mA (giảm, an toàn); nguồn ±5% = 20,4–29,7 mA | ✅ Đóng (đo lại ở Bước 6) |
| 13 | 2026-11-25 | 4–5 | Model BD139 của onsemi sai Vbe ở dòng nhỏ (0,32 V @ 2 mA); thông số relay SRD-24VDC (cuộn 1 600 Ω, hút 18 V) chưa đối chiếu datasheet | **2026-11-25 đối chiếu datasheet:** relay SRD-24VDC-SL-C (loại L 0,36 W) đúng 1 600 Ω / 15 mA, hút ≤ 75% = 18 V, nhả ≥ 10% = 2,4 V, sơ đồ chân khớp footprint KiCad (chân 3 = NO, 4 = NC) ✓. Datasheet BD139 (ST) không cho Vbe ở dòng nhỏ → vẫn phải đo ở Bước 6 | Mở → đo ở Bước 6 (I_q theo nhiệt) |
| 14 | 2026-11-25 | 4–5 | Zener BZX55C18 có Vz = 16,8–19,1 V (datasheet Vishay). Mô phỏng: Vz 19,1 V thì relay cần adapter ≥ 22,4 V mới đóng, chỉ dư 0,4 V so với 22,8 V (−5%), adapter sụt áp khi tải nặng có thể làm relay nhả. Trễ bật 1,8–2,6 s | **Rev 2.1: D5 → BZX55C16, R15 56k → 68k.** Adapter tối thiểu 19,1–20,7 V (dư ≥ 2,1 V), trễ 1,84–2,33 s | ✅ Đóng |
| 15 | 2026-11-25 | 4–5 | Kiểm tra sai số (`05_KiemTraBien_v2.1`): model BC547C cho hFE 273 < datasheet 420–800. Theo góc datasheet (Vbe 0,58–0,70 V), R2 + RV1 cần 6,83–8,93 kΩ; Rev 2.1 chỉ có 7,43–9,58 kΩ → BC547C Vbe thấp không chỉnh được V_M lên 12,2 V (còn ≈ 11,5 V, P_xén ≈ 5,2 W) | **Rev 2.2: R2 = 6,2k, RV1 = 5k (3296W-502)** → 6,14–11,26 kΩ phủ mọi góc. Model BC547C chính đổi sang giá trị điển hình datasheet (hFE 600). RV1 điển hình 1,77 kΩ (35%) | ✅ Đóng |
| 17 | 2026-11-28 | 7 | PCB v0.1–v0.3 làm trước khi có nguyên mẫu (Bước 6 chưa xong, QUY_TAC §1). Kết quả đo #4, #12, #13, O8 có thể làm đổi giá trị/footprint | Sau Bước 6: cập nhật nguyên lý (nếu có), `update_pcb_from_schematic`, sửa bo, nâng v1.0 | Mở |
| 18 | 2026-11-28 | 7 | DRC (v0.2) còn 26 cảnh báo silkscreen: chữ tên tràn mép trên, đè pad, đè nhau. Nguyên nhân chính: Freerouting dời chữ tên vào giữa linh kiện ("text_fields_fixed") | **v0.3:** chừa 2 mm mép trên, lùi J3 vào 1 mm, nhích C3, C4, C5, D4, R2, RV2, R11, C6, Q5; chỉ chép đường mạch của Freerouting về bo gốc (giữ vị trí chữ). 6 cảnh báo cuối (footprint J1 cũ) hết ở v0.4 sau khi đổi jack (#19) | ✅ Đóng |
| 19 | 2026-11-28 | 4, 7 | Footprint J1 trên sơ đồ là `Jack_3.5mm_CUI_SJ1-3523N_Horizontal`, nhưng BOM v2.2 và danh sách mua ghi **PJ-320 / PJ-307** — khác kích thước và vị trí chân | **Người dùng chọn đổi sang PJ-320 → Rev 2.3:** ký hiệu `AudioJack4`, footprint `Jack_3.5mm_PJ320E_Horizontal` (chân cắm). T → R7 (nhãn IN_L), R1 → R6, R2 + S → GND (cắm dây 3 cực bình thường). ERC 0 lỗi, netlist đã kiểm tra. BOM v2.3, tính toán v2.3, danh sách mua v1.1. Khung tên đã sửa (Rev 2.3, 2026-11-28) | ✅ Đóng |
| 20 | 2026-11-28 | 7 | Khi lưu sơ đồ trong KiCad, net class "Nguon" (1,5 mm) và "CongSuat" (1,2 mm) bị xoá khỏi `.kicad_pro`: công cụ MCP ghi kiểu *assignment*, KiCad 9 chỉ giữ kiểu *pattern*. PCB v0.4 không ảnh hưởng (độ rộng nằm sẵn trên từng đường, clearance các class đều 0,2 mm; DRC lại 0 lỗi) | Trước PCB v1.0: mở Board Setup → Net Classes, tạo lại 2 class và gán bằng pattern (VCC, GND, /VADP, Net-(F1-Pad1) → Nguon; /M, /OUT, /SPK, Net-(Q1-E), Net-(Q2-E) → CongSuat) | Mở |
| 16 | 2026-11-25 | 5 | Trở kháng ra 1,74 Ω (hệ số damping 4,6) do hồi tiếp song song một tầng | Rev 2.2: 1,58 Ω (DF 5,1). Không vi phạm Output (lệch −0,3…+1,1 dB trên loa thật). Ghi nhận, không sửa | Ghi nhận |
