# Báo cáo cá nhân — Hoang Duy Vuong · 2A202603350

## 1. Thông tin thành viên

- Họ tên: Hoang Duy Vuong
- MSSV: 2A202603350
- Email: duyvuong12333@gmail.com (GitHub `YuSh1nafk`)
- Bí danh & vai trò trong nhóm: P1 — Trưởng guideline (chốt ngưỡng `ket-qua/thresholds.yaml` có lý do từ phân bố, phụ trách `report/team/group_report.md`, giữ CVAT `sequence_02`, đứng kiểm lệnh khi chạy sequence 05)

## 2. Phần việc phụ trách và đóng góp cụ thể

- **Ngưỡng đã đề xuất và con số làm căn cứ** (41 track trong `track_health_01..04.csv`, số theo frame tính từ `sequence_01`):
  - `size_cv = 0,015`: 38/41 track bằng 0, ba track vượt hẳn là 0,0208, 0,021 và 0,1111. Luật báo khi lệch > 2 × 0,015 = 3%.
  - `yaw_jump_deg = 120`: 40/41 track bằng 0°, một track 180° (seq03 track 2); 120° nằm giữa khoảng trống.
  - `v_max_car_ms = 30`: tốc độ từng frame ở seq01 cao nhất 14,1 m/s; 30 m/s hơn gấp đôi, bắt cú nhảy > 3 m trong 0,1 s.
  - `moving_px = 6,0`: chênh xe chạy − xe đỗ theo frame ở seq01 cao nhất 3,8 px.
  - `calib_min_frames = 3` và `no_support_frames = 3`: 0,3 s để bỏ nhiễu 1–2 frame; seq01 cam03 vượt 0,5° suốt 12 frame, seq04 track 90 có 0 điểm suốt 8 frame nên vẫn bị bắt.
  - Hai luật nhánh B: `support_drop_ratio = 0,5` vì tỉ lệ điểm LiDAR so với 3 frame trước thấp nhất là 0,716 (seq02 track 7 frame 18, n = 680); `car_height_width_ratio = [0,55; 1,1]` vì 808 box có h/w từ 0,754 đến 0,894.
  - `calib_deg = 0,5` giữ nguyên theo tiêu chí lô.
- **Lượt xem trên CVAT** (`sequence_02` · track 7 và 9 · `cam01`, 2 lượt, `audit_log.csv` dòng 5–6). Đây không phải cờ của bộ kiểm tra: seq02 có 0 cờ, nên tôi chọn kiểm chỗ đáng ngờ nhất mà không luật nào báo. Hai cuboid chồng nhau 71% thể tích box nhỏ ở frame 0, giảm còn 1% ở frame 17 và 0 ở frame 18–19. Frame 0 nhìn ảnh **không phân định được**; frame 19 thấy **hai xe tách nhau**, nên đây không phải trùng nhãn và seq02 vẫn Release.
- **Một lần đổi ý khi thấy số liệu mới:** Khi thấy hai cuboid seq02 track 7 và 9 chồng nhau 71% ở frame 0, tôi nghĩ đây là một xe bị gán hai nhãn, tức một lỗi `LBL` mà bộ luật bỏ sót. Sau khi tính độ chồng theo từng frame (giảm dần về 0 từ frame 18) và mở frame 19 thấy hai xe riêng, tôi đổi kết luận: đó là hai xe đi sát nhau rồi tách ra. Một lần khác: P4 đề xuất nới `size_cv` lên 0,03–0,05 vì 2 cờ `size_drift` sai ở seq03. Tôi giữ 0,015 vì hai cờ sai đó là hệ quả của vụ đổi ID đã có `implied_speed` bắt, còn nới ngưỡng sẽ bỏ sót trôi kích thước nhẹ 3–6%. Lý do ghi trong `check_report.md`.
- **Dấu hiệu tin nhất để phân biệt calibration và đồng bộ:** so độ lệch trung vị của xe đỗ và xe chạy trên cùng camera, cùng đoạn frame. Calibration làm cả hai lệch gần bằng nhau: seq01 cam03 frame 8–19 có xe đỗ 18,7 px, xe chạy 20,5 px, chênh +1,8 px. Đồng bộ chỉ làm xe chạy lệch: seq03 cam05 frame 0–9 có xe đỗ 1,9 px, xe chạy 12,5 px, chênh +10,6 px.

## 3. Bằng chứng

- `ket-qua/thresholds.yaml`: toàn bộ ngưỡng và dòng `# lý do:` (khóa tại tag `lock-d27`, commit `9e62f76`).
- `ket-qua/audit_log.csv` dòng 5–6: 2 lượt mở ảnh seq02 của P1.
- `ket-qua/flags_03.csv`: ghi 2 cờ `size_drift` seq03 track 4 và 6 là `checked=yes, correct=no` sau khi P3 xác nhận (commit `2f2b516`).
- `ket-qua/check_report.md`: số precision 8/10, ghi chú vì sao giữ `size_cv = 0,015`, dòng hai luật nhánh B.
- Tag `lock-d27`: gắn ở `2f2b516`, rồi dời sang `9e62f76` để bật hai luật nhánh B, có coach đồng ý, trước khi chạy sequence 05.
- `report/team/group_report.md`: soát số liệu (15 dòng QC 6: 4 Release, 8 Rework, 3 Hold), bổ sung đoạn về việc dời tag và dòng nhật ký dùng AI của P1.

## 4. Exit ticket (3 câu)

1. **Xe đỗ khớp ảnh nhưng xe chạy lệch 10 px. Lỗi nhiều khả năng ở đâu, mã nguyên nhân gì?**
   - Trả lời: Lệch đồng bộ thời gian giữa camera và LiDAR. Xe đỗ không di chuyển trong khoảng trễ nên vẫn khớp; xe chạy đã đi thêm một đoạn v × Δt nên hộp trượt theo hướng chạy. Nếu là calibration thì xe đỗ cũng lệch như xe chạy. Mã nguyên nhân là `SNS` (đồng hồ cảm biến) hoặc `PRC` (bước ghép timestamp). Luật bắt được là `moving_only`, như seq03 cam05 của nhóm.
2. **Vì sao phải khóa ngưỡng trước khi chạy sequence 05?**
   - Trả lời: Sequence 05 là dữ liệu kiểm tra chưa nhìn thấy. Nếu xem kết quả rồi mới chỉnh ngưỡng, ngưỡng sẽ khớp riêng với lỗi của sequence 05 và con số trên đó không còn cho biết bộ kiểm tra làm tốt thế nào trên dữ liệu mới. Tag `lock-d27` ghi lại chính xác ngưỡng đã dùng để ai cũng chạy lại được, và nhóm chỉ chạy sequence 05 một lần. Khi cần bật thêm luật, nhóm dời tag trước khi chạy và có coach đồng ý.
3. **Cờ `implied_speed` báo 80 m/s ở một xe con. Hai nguyên nhân có thể, và một lượt mở ảnh để phân biệt.**
   - Trả lời: (1) Đổi ID: hai xe cách nhau khoảng 8 m bị tráo `track_id` giữa hai frame liền nhau (`LBL`). (2) Một box bị đặt sai chỗ ở một frame, hoặc mất frame / sai timestamp làm vị trí nhảy xa (`LBL` hoặc `PRC`). Mở một lượt ở frame ngay sau cú nhảy: nếu thấy hai xe thật và nhãn của chúng đổi chỗ cho nhau thì là đổi ID; nếu chỉ có một xe và box lệch khỏi cụm điểm LiDAR của nó thì là box đặt sai hoặc lỗi thời gian. Gợi ý thêm: nếu có hai track cùng báo tốc độ cao ở cùng cặp frame, như seq03 track 4 và 6, hay seq05 track 3 và 8, thì nhiều khả năng là đổi ID.
