# Báo cáo cá nhân — NguyenHuyThienHoa-2A202604035

## 1. Thông tin thành viên

- Họ tên: Nguyen Huy Thien Hoa
- MSSV: 2A202604035
- Email: hoa76lqd@gmail.com
- Bí danh & vai trò trong nhóm: P3 · Trưởng nhật ký (`audit_log.csv`, giữ quỹ 30 lượt; phụ trách giữ CVAT `sequence_03`)

## 2. Phần việc phụ trách và đóng góp cụ thể

- Ngưỡng đã đề xuất và con số làm căn cứ: Đọc độc lập 4 bảng `track_health_01..04.csv` (41 track) để đối chiếu ngưỡng T2: `size_cv` (38/41 track = 0, đuôi là `0.1111` ở `seq01` track 3 và `0.0208`/`0.0210` ở `seq03` track 4, 6); `yaw_jump_deg` (40/41 track = 0°, `seq03` track 2 = `180.0°`); `v_max_car_ms` (bình thường `<= 14.1 m/s`, `seq03` track 4 & 6 nhảy `84.4–84.5 m/s`); `l_mean` (40/41 track `4.21–4.90 m`, `seq04` track 5 = `9.50 m`).
- Một cờ đã xem trên CVAT (seq / frame / track / camera, đúng hay sai, vì sao): Đã xem `sequence_03` tại `cam05` frame `3` (`moving_only`: xe đỗ lệch rất nhẹ, xe chạy càng gần cam càng lệch nặng -> **đúng**); `track 2` frame `6` (`yaw_flip`: kiểm tra mũi tên hướng 3D trong point cloud thấy quay ngược 180° -> **đúng**); `track 4` & `6` frame `12` (`implied_speed` `84 m/s`: thấy 2 xe đổi ID cho nhau -> **đúng**).
- Một lần đổi ý khi thấy số liệu mới: Khi đọc `flags_03.csv` thấy `track 4` và `track 6` bị báo `size_drift` (`1% vs first frames`), ban đầu tưởng trôi kích thước; sau khi đối chiếu số đo trước/sau frame 12 (`track 4`: `4.42×1.93×1.46 m` đổi thành `4.48×1.85×1.49 m` và ngược lại) và mở CVAT thấy tráo ID, xác định đây là cờ nhiễu hệ quả phụ của ID swap chứ không phải lỗi trôi kích thước.
- Dấu hiệu tin nhất để phân biệt calibration và đồng bộ: So sánh độ lệch giữa **xe đỗ** và **xe chạy** trên cùng camera và khung hình — lệch calibration làm cả xe đỗ lẫn xe chạy dời như nhau (vd `seq01` `cam03` từ frame 8: `17.4 px` và `19.3 px`), còn lệch đồng bộ thì xe đỗ khớp (`2.19 px`) và chỉ xe chạy lệch (`8.03 px` ở `seq03` `cam05`).

## 3. Bằng chứng

- Các dòng đã ghi / phụ trách trong `ket-qua/` (`thresholds.yaml`, `audit_log.csv`, `flags_0N.csv`, `qc6.csv`, `decision.md`, `present.pdf`): Phụ trách `ket-qua/audit_log.csv` (`10 / 30` lượt cho `seq 01–04`) và rà soát CVAT `sequence_03`. *(Cập nhật lại nếu mở thêm ở `sequence_05`)*

## 4. Exit ticket (3 câu)

1. **Xe đỗ khớp ảnh nhưng xe chạy lệch 10 px. Lỗi nhiều khả năng ở đâu, mã nguyên nhân gì?**
   - Trả lời: Xe chạy bị lệch px nhiều khả năng do lệch đồng bộ, mã `SNS` (hoặc `PRC`). Nếu là lệch calibration, cả xe đỗ và xe chạy đều lệch. Đằng này xe đỗ không lệch nên không phải lỗi calibration; trong quá trình ghi hình, xe đang di chuyển đã đi thêm một quãng đường khiến hộp bị lệch khỏi thân xe, nên đây là lỗi đồng bộ thời gian.
2. **Vì sao phải khóa ngưỡng trước khi chạy sequence 05?**
   - Trả lời: Để đảm bảo tính khách quan và công bằng khi đánh giá. Nếu thay đổi threshold sau khi xem kết quả `sequence_05`, ta có nguy cơ overfitting vào dữ liệu đánh giá (data leakage), khiến kết quả không phản ánh khả năng tổng quát hóa thực tế của hệ thống.
3. **Cờ `implied_speed` báo 80 m/s ở một xe con. Hai nguyên nhân có thể, và một lượt mở ảnh để phân biệt.**
   - Trả lời: (1) **ID Switch:** Hệ thống tracking nhầm ID giữa hai phương tiện, khiến vị trí xe thay đổi đột ngột. (2) **Sai lệch timestamp hoặc frame rate (hoặc lỗi vị trí cuboid):** Khoảng thời gian giữa hai frame bị tính sai, khiến vận tốc suy ra cao bất thường. **Cách phân biệt:** Mở ảnh ở frame trước và frame sau tại vị trí cảnh báo, kiểm tra xem đối tượng có thực sự là cùng một chiếc xe hay không; nếu ID bị gán sang xe khác thì nghi ID Switch, nếu vẫn cùng xe nhưng khoảng dịch chuyển không hợp lý so với thời gian thì kiểm tra timestamp/frame rate.
