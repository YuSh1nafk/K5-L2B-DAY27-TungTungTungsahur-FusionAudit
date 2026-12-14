# Phân bố track_health · 41 track · sequence_01, sequence_02, sequence_03, sequence_04

| Cột | n | min | trung vị | p90 | p95 | max | Chỗ gãy lớn nhất trên trung vị |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| size_cv | 41 | 0 | 0 | 0 | 0.0208 | 0.1111 | giữa 0.021 và 0.1111 (1 track ở trên) |
| max_yaw_jump_deg | 41 | 0 | 0 | 0 | 0 | 180 | giữa 0 và 180 (1 track ở trên) |
| speed_ms | 41 | 0 | 0.58 | 12.88 | 13.06 | 13.36 | giữa 0.75 và 6.77 (16 track ở trên) |
| median_residual_px | 40 | 1.4 | 2.55 | 4.6 | 4.89 | 8.5 | giữa 6.6 và 8.5 (1 track ở trên) |
| l_mean | 41 | 4.21 | 4.48 | 4.78 | 4.79 | 9.5 | giữa 4.9 và 9.5 (1 track ở trên) |
| frames | 41 | 8 | 20 | 20 | 20 | 20 | không rõ |

## 3 track lớn nhất mỗi cột

- **size_cv** (size_cv — luật size_drift báo khi lệch > 2 × size_cv so với 3 frame đầu): sequence_01/track 3 = 0.1111, sequence_03/track 6 = 0.021, sequence_03/track 4 = 0.0208
- **max_yaw_jump_deg** (yaw_jump_deg): sequence_03/track 2 = 180, sequence_04/track 90 = 0, sequence_04/track 9 = 0
- **speed_ms** (v_max_car_ms (implied_speed xét từng cặp frame, cột này là trung vị) / moving_speed_ms): sequence_01/track 10 = 13.36, sequence_04/track 9 = 13.14, sequence_02/track 7 = 13.06
- **median_residual_px** (moving_px; calib_deg 0,5° ≈ 8,7 px (fx = 1000)): sequence_04/track 5 = 8.5, sequence_03/track 10 = 6.6, sequence_03/track 1 = 4.8
- **l_mean** (car_size_range.l (size_plausible), tham khảo): sequence_04/track 5 = 9.5, sequence_01/track 3 = 4.9, sequence_04/track 3 = 4.79
- **frames** (độ dài track, tham khảo cho calib_min_frames / no_support_frames): sequence_04/track 9 = 20, sequence_04/track 8 = 20, sequence_04/track 7 = 20

Theo từng sequence (trung vị):

| Sequence | n | size_cv | max_yaw_jump_deg | speed_ms | median_residual_px | l_mean | frames |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| sequence_01 | 10 | 0 | 0 | 0.58 | 3.1 | 4.38 | 20 |
| sequence_02 | 10 | 0 | 0 | 0.55 | 2.5 | 4.495 | 20 |
| sequence_03 | 10 | 0 | 0 | 0.57 | 2.1 | 4.445 | 20 |
| sequence_04 | 11 | 0 | 0 | 0.63 | 2.45 | 4.58 | 20 |

Nhắc: ngưỡng tốt tách được đuôi, không đặt sát trung vị. Đổi px sang độ: deg = atan(px / 1000), ví dụ 9 px ≈ 0.52°.

![Phân bố track_health](phan_bo.svg)
