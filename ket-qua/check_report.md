# Bảng đúng/sai của bộ kiểm tra · Day 27

> Phụ trách: **P4 · Pham Trung Thanh** (Trưởng QC). Bảng tổng hợp 10 cờ của `flags_01..04.csv` (chạy theo `ket-qua/thresholds.yaml`, bổ sung dòng `yaw_flip` vì `flags_03.csv` có xuất hiện luật này).

## 1. Bảng đúng/sai theo từng luật (sequence 01–04)

| Luật | Sequence | Cờ báo | Đã xem | Đúng | Sai | Precision (đúng/đã xem) | Ghi chú |
| --- | --- | ---: | ---: | ---: | ---: | --- | --- |
| calib_step | sequence_01 | 1 | 1 | 1 | 0 | 1/1 | `cam03` frame 8–19 (`1,10 deg`); P2 xác nhận trên CVAT (cả xe đỗ & xe chạy đều lệch) |
| moving_only | sequence_03 | 1 | 1 | 1 | 0 | 1/1 | `cam05` frame 0–9 (`moving-static 9,7 px`); P3 xác nhận frame 3 (xe đỗ khớp, xe chạy trượt) |
| size_plausible | sequence_04 | 1 | 1 | 1 | 0 | 1/1 | `track 5` frame 0–19 (`l=9,50 w=1,77 h=1,50`); P4 xác nhận frame 0 `cam05` (cuboid kéo thừa 2 đầu trên xe sedan ~4,5–4,7 m → `LBL`) |
| size_drift | sequence_01, sequence_03 | 3 | 3 | 1 | 2 | 1/3 | `seq01` `track 3` f10–19 (`l` tăng `4,35→5,44 m`, +25%, P2 xác nhận); `seq03` `track 4 & 6` f12–19 (`w` đổi `1,93↔1,85 m`, ~4,2–4,4% > `2×0,015=3%`, P3 xem CVAT frame 12 và kết luận **cờ sai**: kích thước đổi là hệ quả của ID swap tại f12, không phải trôi kích thước; lỗi gốc đã do `implied_speed` bắt; code chỉ in `%` của `l` = `1%`) |
| yaw_flip | sequence_03 | 1 | 1 | 1 | 0 | 1/1 | `track 2` frame 6–9 (nhảy `180°`); P3 xác nhận frame 6 `cam01` (mũi tên hướng 3D lật ngược) |
| implied_speed | sequence_03 | 2 | 2 | 2 | 0 | 2/2 | `track 4 & 6` frame 11–12 (`84 m/s`); P3 xác nhận frame 12 `cam01` (2 track đổi ID cho nhau) |
| no_support | sequence_04 | 1 | 1 | 1 | 0 | 1/1 | `track 90` frame 4–11 (`0 pts` LiDAR); P4 xác nhận frame 5 `cam05` (cuboid trống, mặt đường trống trên ảnh → box ma `LBL`/`MDL`) |
| support_drop (nhánh B) | sequence_01–04 | 0 | 0 | 0 | 0 | chưa có cờ | Tỉ lệ điểm LiDAR thấp nhất so với 3 frame trước là `0,716` (`seq02` `track 7` f18), chưa chạm ngưỡng `0,5`; chưa đo được precision |
| height_width_ratio (nhánh B) | sequence_01–04 | 0 | 0 | 0 | 0 | chưa có cờ | `h/w` của 808 box nằm trong `0,754–0,894`, ngưỡng `0,55–1,1`; chưa đo được precision |
| **Tổng (9 luật)** | **sequence 01–04** | **10** | **10** | **8** | **2** | **8/10** | Mọi luật đều đã xem toàn bộ số cờ báo (≤ 3 cờ/luật); đồng bộ `checked/correct` trong `flags_03..04.csv` và `audit_log.csv` do P2/P3 cập nhật |

## 2. Sequence sạch và điều chỉnh ngưỡng

- **Sequence sạch:** `sequence_02` báo **0 cờ** trên cả 9 luật. Đối chiếu `track_health_02.csv` và độ lệch theo camera cho thấy `sequence_02` sạch thật: 10/10 track có `size_cv = 0`, `max_yaw_jump_deg = 0°`, `l_mean ∈ [4,21; 4,63] m`, tốc độ `≤ 13,06 m/s`; cả 3 camera có trung vị xe đỗ `1,6–2,1 px` và xe chạy `2,3–3,1 px` (0 frame vượt `0,5°`, 0 frame có hiệu chạy − đỗ `> 6,0 px`). P1 cũng đã mở kiểm chéo 2 lượt (`frame 0` và `frame 19`, `cam01`, `track 7 & 9`) xác nhận 2 xe tách nhau rõ ở frame 19, không phải lỗi trùng nhãn.
- **Điều chỉnh & kiểm soát ngưỡng:** So với mặc định (`scripts/thresholds.yaml`), nhóm đã siết `size_cv` từ `0,05` xuống `0,015` (kích hoạt lệch `> 3%`) và `v_max_car_ms` từ `50` xuống `30 m/s` dựa trên phân bố 41 track (`track_health_01..04.csv`), đồng thời giữ cố định `calib_deg: 0.5`. Khi chạy qua sequence sạch `sequence_02`, bộ ngưỡng vẫn cho **0 cờ sai**, chứng tỏ ngưỡng không quá chặt trên dữ liệu sạch nên nhóm giữ nguyên bộ ngưỡng trong `ket-qua/thresholds.yaml` để khóa `lock-d27` (ghi chú riêng rằng `size_cv = 0,015` nhạy đến mức sinh 2 cờ `size_drift` sai, hệ quả của vụ ID swap `seq03` track 4 & 6; nhóm chấp nhận để không bỏ sót trôi kích thước nhẹ 3–6%).
- **Hai luật nhánh B:** bật `support_drop` và `height_width_ratio` trong `rules_on`. Chạy lại trên sequence 01–04 vẫn ra đúng 10 cờ cũ, không thêm cờ sai. Giới hạn: hai luật chưa bắt được lỗi nào trên dữ liệu thực hành, nên chưa có bằng chứng về khả năng phát hiện.

## 3. Phân biệt đồng bộ và calibration (có số px — Nhánh B)

- **Calibration (`SNS`) — `sequence_01 · cam03` frame 8–19:** xe đỗ `track 4` lệch `18,9 px` (trung vị 4 xe đỗ `18,7 px`, `n = 48`), xe chạy `track 7` lệch `21,7 px` (trung vị 4 xe chạy `20,5 px`, `n = 37`; hiệu chạy − đỗ chỉ `+1,8 px`). Frame 0–7 khớp (`1,2–3,0 px`, `0,07°–0,17°`), từ frame 8 nhảy bậc đồng loạt ở cả xe đỗ lẫn xe chạy lên `17,0–22,2 px` (`1,03°–1,16° > 0,5°`) và giữ nguyên đến frame 19.
- **Đồng bộ thời gian (`SNS`/`PRC`) — `sequence_03 · cam05` frame 0–9:** xe đỗ `track 4` lệch `2,1 px` (trung vị 5 xe đỗ `1,9 px`, `n = 50`), xe chạy `track 8` lệch `20,1 px` và `track 10` lệch `79,8 px` (trung vị 4 xe chạy `12,5 px`, `n = 35`; hiệu chạy − đỗ `+10,6 px`). Xe đỗ khớp suốt cả 20 frame (`1,4–3,5 px`), chỉ xe chạy bị trượt theo hướng chuyển động và giảm dần khi xe chạy xa camera ở frame 10–19 (`3,0–7,3 px`). *(Đã đối chiếu từng track tại `sequence_03 · cam05 · frame 3`: 5 xe đỗ `0,44–3,27 px`, trung vị `1,7 px`; 4 xe chạy `8,37–92,26 px`, trung vị `15,5 px`, hiệu `+13,8 px`.)*

### Bảng độ lệch trung vị xe đỗ / xe chạy theo từng camera (Nhánh B)

| Sequence | Camera | n_đỗ | Trung vị xe đỗ (px) | n_chạy | Trung vị xe chạy (px) | Hiệu chạy − đỗ (px) | Số frame > 0,5° | Chữ ký lỗi |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| sequence_01 | cam01 | 120 | 2,4 | 69 | 2,0 | −0,4 | 0 | Khớp |
| sequence_01 | cam03 | 80 | 15,8 *(f8–19: 18,7)* | 69 | 13,3 *(f8–19: 20,5)* | −2,6 *(f8–19: +1,8)* | 12 | Calibration từ frame 8 (`SNS`) |
| sequence_01 | cam05 | 100 | 2,4 | 60 | 2,2 | −0,3 | 0 | Khớp |
| sequence_02 | cam01 | 100 | 1,7 | 70 | 2,3 | +0,6 | 0 | Khớp |
| sequence_02 | cam03 | 60 | 1,6 | 71 | 3,1 | +1,5 | 0 | Khớp |
| sequence_02 | cam05 | 80 | 2,1 | 60 | 2,5 | +0,4 | 0 | Khớp |
| sequence_03 | cam01 | 120 | 2,2 | 69 | 1,7 | −0,5 | 0 | Khớp |
| sequence_03 | cam03 | 80 | 2,1 | 69 | 2,2 | +0,2 | 0 | Khớp |
| sequence_03 | cam05 | 100 | 2,1 *(f0–9: 1,9)* | 61 | 9,6 *(f0–9: 12,5)* | +7,5 *(f0–9: +10,6)* | 0 | Đồng bộ frame 0–9 (`SNS`/`PRC`) |
| sequence_04 | cam01 | 120 | 2,6 | 76 | 2,1 | −0,5 | 0 | Khớp |
| sequence_04 | cam03 | 60 | 1,8 | 76 | 2,9 | +1,1 | 0 | Khớp |
| sequence_04 | cam05 | 80 | 3,1 | 63 | 2,3 | −0,8 | 0 | Khớp |

## 4. Theo dõi nghi vấn ngoài cờ tự động

- **`sequence_01 · track 10` (frame 17–19, P2 chuyển P4 kiểm tra):** Đối chiếu trực tiếp điểm LiDAR và hình chiếu cho thấy `track 10` vẫn có **`544–563` điểm LiDAR** dày đặc ở vị trí `x = 1,7 → −0,9 m, y = 1,8 m` (đang vượt ngang thân xe thu dữ liệu), và đã đi **ra ngoài trường nhìn (`off-image`) của cả 3 camera trước**. Kết luận: **không phải lỗi nhãn hay box ma**; độ lệch ở frame 15–16 là méo phối cảnh khi xe trượt sát mép ảnh.
- **`sequence_02 · track 7 & track 9` (frame 0 & 19, P1 kiểm chéo):** Đã xác nhận là 2 xe riêng biệt tách nhau ở frame 19, không phải trùng nhãn.
