# Báo cáo cá nhân — NguyenHuyThienHoa-2A202604035

## 1. Thông tin thành viên

- Họ tên: Nguyen Huy Thien Hoa
- MSSV: 2A202604035
- Email: Mambo
- Bí danh & vai trò trong nhóm: P3 · Trưởng nhật ký (`audit_log.csv`, giữ quỹ 30 lượt; phụ trách giữ CVAT `sequence_03`)

## 2. Phần việc phụ trách và đóng góp cụ thể

- Ngưỡng đã đề xuất và con số làm căn cứ: Đọc độc lập 4 bảng `track_health_01..04.csv` (41 track) để đối chiếu ngưỡng T2: `size_cv` (38/41 track = 0, đuôi là `0.1111` ở `seq01` track 3 và `0.0208`/`0.0210` ở `seq03` track 4, 6); `yaw_jump_deg` (40/41 track = 0°, `seq03` track 2 = `180.0°`); `v_max_car_ms` (bình thường `<= 14.1 m/s`, `seq03` track 4 & 6 nhảy `84.4–84.5 m/s`); `l_mean` (40/41 track `4.21–4.90 m`, `seq04` track 5 = `9.50 m`).
- Một cờ đã xem trên CVAT (seq / frame / track / camera, đúng hay sai, vì sao): ... *(điền sau khi mở CVAT xác nhận ở T3)*
- Một lần đổi ý khi thấy số liệu mới: ... *(điền sau khi đối chiếu số liệu / ảnh)*
- Dấu hiệu tin nhất để phân biệt calibration và đồng bộ: So sánh độ lệch giữa **xe đỗ** và **xe chạy** trên cùng camera và khung hình — lệch calibration làm cả xe đỗ lẫn xe chạy dời như nhau (vd `seq01` `cam03` từ frame 8: `17.4 px` và `19.3 px`), còn lệch đồng bộ thì xe đỗ khớp (`2.19 px`) và chỉ xe chạy lệch (`8.03 px` ở `seq03` `cam05`).

## 3. Bằng chứng

- Các dòng đã ghi / phụ trách trong `ket-qua/` (`thresholds.yaml`, `audit_log.csv`, `flags_0N.csv`, `qc6.csv`, `decision.md`, `present.pdf`): Phụ trách `ket-qua/audit_log.csv` (`... / 30` lượt) và rà soát CVAT `sequence_03`. *(Cập nhật chi tiết sau T3–T5)*

## 4. Exit ticket (3 câu)

1. **Xe đỗ khớp ảnh nhưng xe chạy lệch 10 px. Lỗi nhiều khả năng ở đâu, mã nguyên nhân gì?**
   - Trả lời: ...
2. **Vì sao phải khóa ngưỡng trước khi chạy sequence 05?**
   - Trả lời: ...
3. **Cờ `implied_speed` báo 80 m/s ở một xe con. Hai nguyên nhân có thể, và một lượt mở ảnh để phân biệt.**
   - Trả lời: ...
