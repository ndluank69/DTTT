# DANH SÁCH MUA LINH KIỆN · v1.1

> Cập nhật: 2026-11-28 (v1.1: J1 → PJ-320E) · Theo `04_SoDoNguyenLy/BOM/04_BOM_v2.3.csv` (nguyên lý **Rev 2.3**) Cột **Cần** = số lượng theo BOM. Cột **Nên mua** = có dự phòng cho linh kiện rẻ hoặc dễ hỏng khi lắp thử. Đánh dấu `[x]` khi đã mua. Ghi giá vào `08_HanLinhKien/08_ChiPhi.csv`.

## ⚠ Dễ mua nhầm — đọc trước khi đi mua

| Linh kiện | Mua đúng | Đừng mua nhầm |
| --- | --- | --- |
| Relay | **SRD-24VDC-SL-C** (cuộn **24 V**, chữ **SL**) | SRD-**12**VDC, SRD-05VDC |
| Zener | **16 V** 0,5 W (BZX55C16 / 1N4745A tương đương) | Zener 18 V (bản cũ Rev 2.0) |
| Trimmer RV1 | **5 kΩ** (mã **502**) | 2 kΩ (bản cũ Rev 2.1) |
| Trimmer RV2 | **500 Ω** (mã **501**) | — |
| Transistor công suất | **TIP122** (NPN) + **TIP127** (PNP) | TIP120 / TIP125 (áp thấp hơn) |
| BC547 | Có chữ **C** ở cuối (**BC547C**) | BC547A / BC547B (hFE thấp) |
| Jack 3.5 mm J1 | **PJ-320E** loại **chân cắm** (4 cực, 5 chân hàn) | PJ-320D (dán SMD), PJ-307, CUI SJ1-3523N — khác chân, không vừa PCB |
| 1N4148 | Loại **chân cắm** (DO-35, thân thủy tinh) | FDLL4148 / LL4148 (dán) |
| Tụ 2200 µF | **≥ 35 V** | 25 V (nguồn chạy tới 25,2 V) |

## 1. Bán dẫn

| ☐ | Linh kiện | Ký hiệu trên mạch | Cần | Nên mua | Ghi chú |
| --- | --- | --- | --- | --- | --- |
| \[ \] | TIP122 (Darlington NPN, TO-220) | Q1 | 1 | **2** |  |
| \[ \] | TIP127 (Darlington PNP, TO-220) | Q2 | 1 | **2** |  |
| \[ \] | BD139 (NPN, TO-126) | Q4 | 1 | **2** | Gắn chung tản nhiệt |
| \[ \] | BC547C (NPN, TO-92) | Q3, Q5, Q6 | 3 | **5** | Thay thế: BC550C, BC549C |
| \[ \] | Diode 1N4148 (DO-35) | D1, D2, D3 | 3 | **5** |  |
| \[ \] | Diode Schottky 1N5822 (3 A 40 V) | D4 | 1 | **2** |  |
| \[ \] | Zener 16 V 0,5 W (BZX55C16) | D5 | 1 | **2** |  |

## 2. Relay

| ☐ | Linh kiện | Ký hiệu | Cần | Nên mua | Ghi chú |
| --- | --- | --- | --- | --- | --- |
| \[ \] | Relay Songle **SRD-24VDC-SL-C** (5 chân) | K1 | 1 | **1** | Hỏi đúng "24 V, loại SL" |

## 3. Điện trở

**Khuyến nghị:** mua tất cả loại **màng kim loại 1%, 1/4 W** (giá gần như loại 5%, nhiều tiệm bán theo vỉ 10 con). **R1, R2 bắt buộc 1%.**

| ☐ | Giá trị | Ký hiệu | Cần | Nên mua |
| --- | --- | --- | --- | --- |
| \[ \] | 22 Ω | R4 | 1 | 2 |
| \[ \] | 560 Ω | R13 | 1 | 2 |
| \[ \] | 1 kΩ | R8 | 1 | 2 |
| \[ \] | 1,8 kΩ | R3, R5 | 2 | 4 |
| \[ \] | 2,2 kΩ | R12 | 1 | 2 |
| \[ \] | **6,2 kΩ (1%)** | R2 | 1 | 2 |
| \[ \] | 10 kΩ | R6, R7, R14 | 3 | 5 |
| \[ \] | 47 kΩ | R16 | 1 | 2 |
| \[ \] | 68 kΩ | R15 | 1 | 2 |
| \[ \] | **120 kΩ (1%)** | R1 | 1 | 2 |

**Điện trở công suất:**

| ☐ | Giá trị | Ký hiệu | Cần | Nên mua | Ghi chú |
| --- | --- | --- | --- | --- | --- |
| \[ \] | 0,47 Ω **2 W** | R9, R10 | 2 | **4** | Loại sứ hoặc màng oxit kim loại |
| \[ \] | 10 Ω **1/2 W** | R11 | 1 | 2 | Zobel |
| \[ \] | 150 Ω **1 W** | R17 | 1 | 2 |  |

## 4. Biến trở / trimmer

| ☐ | Linh kiện | Ký hiệu | Cần | Nên mua | Ghi chú |
| --- | --- | --- | --- | --- | --- |
| \[ \] | Trimmer **3296W-502 (5 kΩ)**, 25 vòng | RV1 | 1 | **2** | Loại "W" (vít vặn trên đỉnh) |
| \[ \] | Trimmer **3296W-501 (500 Ω)**, 25 vòng | RV2 | 1 | **2** |  |
| \[ \] | Biến trở **A10K** (log), 3 chân | RV3 | 1 | 1 | Kèm **1 núm vặn** |

## 5. Tụ điện

| ☐ | Giá trị | Loại | Ký hiệu | Cần | Nên mua |
| --- | --- | --- | --- | --- | --- |
| \[ \] | **2200 µF / 35 V** | Điện phân (Ø16) | C2, C4 | 2 | **2** |
| \[ \] | 100 µF / 35 V | Điện phân | C3 | 1 | 2 |
| \[ \] | 22 µF / 35 V | Điện phân | C7 | 1 | 2 |
| \[ \] | 10 µF / 25 V (hoặc 35 V) | Điện phân | C1 | 1 | 2 |
| \[ \] | 100 nF (104) | Gốm | C5 | 1 | 3 |
| \[ \] | 100 nF / 100 V | **Film** (polyester, chữ 104) | C6 | 1 | 2 |

## 6. Kết nối, cầu chì

| ☐ | Linh kiện | Ký hiệu | Cần | Nên mua | Ghi chú |
| --- | --- | --- | --- | --- | --- |
| \[ \] | Jack 3.5 mm cái **PJ-320E** chân cắm (4 cực) | J1 | 1 | 1 |  |
| \[ \] | Jack DC cái 5.5 × 2.1 (DC-005) | J2 | 1 | 1 | Khớp jack adapter |
| \[ \] | Domino 2 chân, bước 5,08 mm | J3 | 1 | 1 | Nối loa |
| \[ \] | Cầu chì ống 5 × 20 **T1,5 A (chậm)** | F1 | 1 | **3** |  |
| \[ \] | Đế (kẹp) cầu chì 5 × 20 | F1 | 1 | 1 |  |
| \[ \] | Điểm đo (test point) | TP1–TP3 | 3 | 3 | Có thể thay bằng khuyên dây đồng |

## 7. Tản nhiệt và phụ kiện cách điện

| ☐ | Linh kiện | Cần | Ghi chú |
| --- | --- | --- | --- |
| \[ \] | Tản nhiệt nhôm **≤ 7 °C/W**, đủ chỗ bắt 3 con (2 × TO-220 + 1 × TO-126) | 1 | Thanh nhôm có cánh, dài ≥ 6–8 cm |
| \[ \] | Đệm mica (hoặc silicon) cách điện TO-220 | **2** (nên 4) | Tab TIP122 nối VCC, tab TIP127 nối GND, **bắt buộc cách điện** |
| \[ \] | Đệm mica cách điện TO-126 | **1** (nên 2) | Cho BD139 |
| \[ \] | Ống lót nhựa cách điện cho vít M3 | **3** (nên 5) |  |
| \[ \] | Vít M3 + ốc + long đen | 3 bộ |  |
| \[ \] | Keo tản nhiệt | 1 tuýp nhỏ | Không cần nếu dùng đệm silicon |

## 8. Ngoài mạch

| ☐ | Linh kiện | Cần | Ghi chú |
| --- | --- | --- | --- |
| \[ \] | Adapter **24 V ≥ 1,5 A**, jack 5.5 × 2.1 **dương giữa** | 1 |  |
| \[ \] | Loa **8 Ω ≥ 10 W** | 1 |  |
| \[ \] | Cáp AUX 3.5 mm đực – đực | 1 | Nối điện thoại vào mạch |

## 9. Đồ thử nghiệm (Bước 6, 9)

| ☐ | Vật tư | Cần | Dùng để |
| --- | --- | --- | --- |
| \[ \] | Điện trở tải **8 Ω 10 W** (sứ, hoặc 2 con 4 Ω 5 W nối tiếp) | 1 | Thay loa khi chỉnh và đo công suất (O1). **Không gắn loa khi bật lần đầu** |
| \[ \] | Bóng đèn **12 V / 21 W** + đui (bóng xi nhan ô tô) | 1 | Nối tiếp nguồn khi bật lần đầu để hạn dòng. Không cần nếu có nguồn lab hạn dòng |
| \[ \] | Bo cắm (breadboard) + dây cắm | 1 bộ | Lắp thử phần tín hiệu nhỏ |
| \[ \] | Bo đục lỗ (perfboard) + dây điện 0,5 mm² | 1 | **Tầng công suất** (Q1, Q2, R9, R10, C2, C4, loa): dòng đỉnh 1,1–1,6 A, vượt khả năng tiếp xúc của breadboard. Nên hàn |

## Tổng số

| Nhóm | Số loại | Số con (nên mua) |
| --- | --- | --- |
| Bán dẫn + relay | 8 | 21 |
| Điện trở | 13 | 33 |
| Trimmer / biến trở | 3 | 5 |
| Tụ | 6 | 13 |
| Kết nối, cầu chì | 6 | 10 |
