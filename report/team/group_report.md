# Báo cáo nhóm · Day 27

## 1. Thông tin nhóm

- Tên nhóm: TungTungTungsahur (K5 · L2B)
- Nhánh thực hiện: B
- Danh sách thành viên, MSSV và phân công vai: xem [TEAM.md](../../TEAM.md)

## 2. Tóm tắt ngưỡng và kết quả kiểm định

Nhóm chọn ngưỡng từ phân bố của 41 track trong sequence 01–04. Lý do đầy đủ nằm trong `ket-qua/thresholds.yaml`.

| Ngưỡng | Giá trị | Con số làm căn cứ |
| --- | ---: | --- |
| `calib_deg` | 0,5 | Tiêu chí lô, giữ nguyên |
| `calib_min_frames` | 3 | seq01 cam03 vượt 0,5° suốt 12 frame liền; hai camera còn lại của seq01 cao nhất 0,21° |
| `moving_px` | 6,0 | Chênh xe chạy − xe đỗ theo frame ở seq01 cao nhất 3,8 px |
| `size_cv` | 0,015 | 38/41 track bằng 0; ba track còn lại 0,0208, 0,021 và 0,1111 |
| `yaw_jump_deg` | 120 | 40/41 track bằng 0°, một track 180° |
| `v_max_car_ms` | 30 | Tốc độ từng frame ở seq01 cao nhất 14,1 m/s |
| `no_support_frames` | 3 | seq01 mọi box ≥ 345 điểm; track nghi ngờ seq04 track 90 có 0 điểm suốt 8 frame |

**Kết quả trên sequence 01–04:** 10 cờ, đã xem 10/10, đúng 8/10. Hai cờ sai đều là `size_drift` ở seq03 track 4 và 6: kích thước đổi vì hai xe đổi ID tại frame 12, không phải box trôi. `sequence_02` có 0 cờ và độ lệch 1,6–3,1 px ở cả 3 camera. Bảng theo từng luật ở `ket-qua/check_report.md`.

**Calibration và đồng bộ**, tách bằng độ lệch trung vị của xe đỗ và xe chạy trên cùng camera:

| Đoạn | Xe đỗ | Xe chạy | Chạy − đỗ | Kết luận |
| --- | ---: | ---: | ---: | --- |
| seq01 · cam03 · frame 8–19 | 18,7 px | 20,5 px | +1,8 px | Calibration (`SNS`) |
| seq03 · cam05 · frame 0–9 | 1,9 px | 12,5 px | +10,6 px | Đồng bộ (`SNS`/`PRC`) |

**Quỹ lượt mở ảnh đã dùng:** `10 / 30` lượt (seq01: 3, seq02: 2, seq03: 3, seq04: 2). Coach xác nhận mở cả 3 camera trong cùng một frame tính 1 lượt. Chi tiết trong `ket-qua/audit_log.csv`.

## 3. Kết quả sequence kiểm tra (sequence 05)

Chạy với ngưỡng và luật tại tag `lock-d27` (commit `9e62f76`), không sửa ngưỡng sau khi có kết quả. `ket-qua/flags_holdout.csv` có 3 cờ:

| Luật | Đối tượng | Frame | Giá trị | Nghi vấn | Đã xem ảnh |
| --- | --- | --- | --- | --- | --- |
| `calib_step` | cam01 | 12–19 | 0,75° | Calibration (`SNS`) | Chưa kiểm |
| `implied_speed` | track 3 | 14–15 | 95 m/s | Đổi ID với track 8 (`LBL`) | Chưa kiểm |
| `implied_speed` | track 8 | 14–15 | 91 m/s | Đổi ID với track 3 (`LBL`) | Chưa kiểm |

Số đo từ `labels.json`, `detections_2d.json` và `calib_log.json` của sequence 05, không chạy lại bộ kiểm tra:

| Camera | Frame | Xe đỗ (px) | Xe chạy (px) | Chạy − đỗ (px) |
| --- | --- | ---: | ---: | ---: |
| cam01 | 0–11 | 2,3 | 2,1 | −0,2 |
| cam01 | 12–19 | 13,4 | 12,4 | −1,0 |
| cam03 | 0–19 | 2,3 | 2,6 | +0,3 |
| cam05 | 0–19 | 2,2 | 2,1 | −0,1 |

- **cam01:** xe đỗ và xe chạy cùng lệch từ frame 12 rồi giữ nguyên, đúng dấu hiệu calibration. Ngoại tham số cam01 trong `calib_log.json` cũng đổi đúng tại frame 12.
- **Track 3 và 8:** vị trí track 8 ở frame 15 chỉ cách track 3 ở frame 14 là 0,04 m; track 3 ở frame 15 cách track 8 ở frame 14 là 0,65 m. Chiều dài hai cuboid cũng hoán đổi (4,40 và 4,31 m). Đây là dấu hiệu hai track đổi ID từ frame 15.
- **cam03, cam05:** không frame nào vượt 0,5° (cao nhất 0,24°).

Chưa cờ nào của sequence 05 được xác nhận bằng ảnh (0/3), nên chưa có precision cho sequence này và vẫn giữ Hold.

**Về tag:** `lock-d27` ban đầu trỏ tới commit `2f2b516`, sau đó được chuyển sang `9e62f76` để bật hai luật nhánh B (`support_drop`, `height_width_ratio`). Coach đồng ý trước khi dời tag, và tag được dời trước khi chạy sequence 05 (`flags_holdout.csv` commit ở `6ea1db8`, sau `9e62f76`). Giữa hai commit, `thresholds.yaml` chỉ thêm 4 tham số của hai luật mới và hai tên luật trong `rules_on`; sáu ngưỡng và `calib_deg` giữ nguyên. Chạy lại 8 luật trên sequence 01–04 vẫn ra đúng 10 cờ cũ. Hai luật mới không báo cờ nào trên sequence 05.

## 4. Quyết định bàn giao và điều kiện

Phiếu QC có 15 dòng camera × sequence: **4 Release, 8 Rework, 3 Hold**. Tám dòng Rework đến từ 7 đơn vị lỗi:

| Đơn vị | Quyết định | Mã | Điều kiện mở lại |
| --- | --- | --- | --- |
| seq01 · cam03 · frame 8–19 | Rework | `SNS` | Hiệu chuẩn lại, độ lệch trung vị ≤ 0,5° và `calib_step` ra 0 cờ |
| seq01 · track 3 · frame 10–19 | Rework | `LBL` | Sửa chiều dài cuboid (4,35 → 5,44 m) và `size_drift` ra 0 cờ |
| seq03 · cam05 · frame 0–9 | Rework | `SNS`/`PRC` | Sửa timestamp, hiệu chạy − đỗ ≤ 6,0 px và `moving_only` ra 0 cờ |
| seq03 · track 2 · frame 6–9 | Rework | `LBL` | Xoay lại hướng 180° và `yaw_flip` ra 0 cờ |
| seq03 · track 4 và 6 · frame 12–19 | Rework | `LBL` | Gán lại ID, `implied_speed` và `size_drift` ra 0 cờ |
| seq04 · track 5 · frame 0–19 | Rework | `LBL` | Thu cuboid từ 9,50 m về khoảng 4,5–4,7 m và `size_plausible` ra 0 cờ |
| seq04 · track 90 · frame 4–11 | Rework | `LBL`/`MDL` | Xóa box ma và `no_support` ra 0 cờ |
| seq05 · cam01, cam03, cam05 | Hold | chưa kiểm | Xác nhận 3 cờ bằng ảnh trong CVAT |
| seq02 · cả 3 camera; seq04 · cam03 | Release | không có | Không có |

Các camera và track còn lại của sequence 01, 03 và 04 được Release sau khi tách riêng các đơn vị lỗi. Chi tiết trong `ket-qua/qc6.csv` và `ket-qua/decision.md`.

## 5. Tổng hợp đóng góp và phần nâng cao

- Đóng góp cá nhân và Exit ticket nằm trong từng tệp `report/team/<MSSV>_<HoTen>.md`.
- **Nhánh B:** hai luật `support_drop` và `height_width_ratio` trong `scripts/fusion_checks_l2.py`, có kiểm thử trong `tests/test_branch_b_rules.py`; bảng xe đỗ / xe chạy cho 12 camera × sequence trong `ket-qua/check_report.md`. Hai luật chưa bắt được lỗi nào trên cả 5 sequence, nên chưa có bằng chứng về khả năng phát hiện.
- **Xưởng tính năng CVAT:** nhóm không làm.

### Nhật ký dùng AI

Coach cho phép dùng AI trên số liệu và mã nguồn, không đưa ảnh vào. Thành viên khác có dùng AI thì thêm một dòng vào bảng.

| Ai | Công cụ | Dùng vào việc gì | Kiểm lại bằng cách nào |
| --- | --- | --- | --- |
| P1 | Claude Code | Đọc 4 bảng `track_health_0N.csv` và gợi ý khoảng ngưỡng; tính số theo frame từ `labels.json` (độ chồng cuboid seq02 track 7 và 9, tỉ lệ điểm LiDAR, tỉ lệ h/w); soát `qc6.csv`, `decision.md`, báo cáo nhóm; soạn nháp báo cáo cá nhân P1 | P1 tự chọn từng ngưỡng theo chỗ gãy trong phân bố; chạy `fusion_checks_l2.py` trên seq 01–04 ra đúng 10 cờ; tự mở 2 lượt CVAT seq02 để kiểm số độ chồng; đếm lại 15 dòng `qc6.csv` (4 Release, 8 Rework, 3 Hold); đọc và sửa lại báo cáo cá nhân bằng lời của mình. Không đưa ảnh camera hay ảnh chụp CVAT vào AI |
| P5 | Claude Code | Vẽ phân bố track_health, dựng 5 slide, soạn báo cáo nhóm từ các tệp trong `ket-qua/`, đo độ lệch sequence 05 và bổ sung số đo này vào `qc6.csv`, `decision.md` | Chạy lại bộ kiểm tra trên sequence 01–04: trùng 10 cờ, 4 bảng track_health và bảng xe đỗ / xe chạy |
