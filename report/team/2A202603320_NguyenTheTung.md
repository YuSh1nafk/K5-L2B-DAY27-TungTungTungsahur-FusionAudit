# Báo cáo cá nhân — Nguyễn Thế Tùng · 2A202603320

## 1. Thông tin thành viên

- Họ tên: Nguyễn Thế Tùng
- MSSV: 2A202603320
- Email: entity-solo@users.noreply.github.com
- Bí danh & vai trò: P2 — Người chạy lệnh (`labkit`, `fusion_checks_l2.py`, giữ tên tệp)

## 2. Phần việc phụ trách và đóng góp cụ thể

- Giải nén và kiểm gói dữ liệu: 4 sequence × 83 tệp; `python check_setup.py --data data` báo **Sẵn sàng**.
- Sinh `ket-qua/track_health_01..04.csv` cho **41 track** (10 + 10 + 10 + 11) từ `labels.json`, `detections_2d.json` và LiDAR.
- Đề xuất ngưỡng kèm con số phân bố: `calib_deg=0,5` / 3 frame; `moving_px=6,0`; `size_cv=0,05`; `yaw_jump_deg=120`; `v_max_car_ms=50`; `no_support_frames=3`.
  - 95% chênh xe chạy − xe đỗ theo frame ≤ **4,5 px**; camera lỗi seq03 cam05 lệch **6,3–13,8 px**.
  - 40/41 track có `size_cv` ≤ **0,021**, một track **0,1111**.
  - 40/41 track đổi yaw **0°**, một track nhảy **180°**.
  - Tốc độ thật cao nhất **14,1 m/s**; hai track nhảy **84,5 m/s**.
  - Track thật thấp nhất **336 điểm**/box; track nghi ngờ **0 điểm**.
  - Camera sạch lệch tối đa **0,38°**; cam03 seq01 lệch **1,06–1,16°**.
- P1 chốt lại `size_cv=0,015` và `v_max_car_ms=30` trong `ket-qua/thresholds.yaml`; mình pull commit `bb197bb` rồi chạy lại toàn bộ 4 sequence, thu được **10 cờ**, seq02 sạch.
- Một cờ đã kiểm: **seq03 cam05 f0–9, `moving_only`**. Tại f3: 5 track xe đỗ lệch **0,4–3,3 px**; track chạy T7 lệch **14,7 px**, T8 lệch **16,3 px** (T10 92,3 px ở rìa ảnh do méo ống kính). Đã chiếu cuboid lên ảnh bằng `day27_geometry.py` (cùng công thức CVAT ≥ 2.84) và dựng task CVAT 96: xe đỗ bám box, xe chạy T7/T8 trượt theo hướng chuyển động — **cờ đúng**.
- Một lần đổi ý khi thấy số liệu mới: khi P1 hạ `size_cv` xuống 0,015, seq03 track 4 và 6 bật thêm `size_drift` f12–19. Ban đầu mình coi là nhiễu vì cột `value` chỉ ghi “1%”; kiểm lại thấy `w` hoán đổi **1,93 ↔ 1,85 m** (4,2–4,4%) đúng lúc ID swap f12, nên giữ cờ và ghi rõ đây là hệ quả của cùng một sự kiện.
- Dấu hiệu tin nhất để tách calibration và đồng bộ: so residual **xe đỗ** với **xe chạy** trên cùng camera. Calib lệch đều (seq01 cam03: 18,7 vs 20,5 px, chênh 1,8 px); đồng bộ chỉ lệch xe chạy (seq03 cam05: 1,9 vs 12,5 px, chênh 10,6 px).

### Quan sát review seq01 và việc cần nhóm theo dõi

- Người review kiểm tra **cam03 frame 8 và 19** (hai đầu khoảng cờ) và thấy hình chiếu cuboid của gần như tất cả track bị lệch so với vật trong ảnh. Quan sát này ủng hộ cờ `calib_step`; không có nghĩa là đã xem từng frame ở giữa.
- Tại frame 10, người review thấy box của **track 3** rộng hơn thân xe trong ảnh, phù hợp với nghi vấn `size_drift`. Dữ liệu kích thước cho thấy chiều dài tăng từ 4,352 lên 5,440 m; cảm nhận box rộng trên ảnh không tự xác định chiều nào của cuboid đã thay đổi.
- Ngoài các cờ tự động, người review đính chính đã xem **track 10, frame 17 và 19 trên cam03**: vật không còn thấy rõ nhưng cuboid vẫn xuất hiện; hình chiếu lệch. Đây là **nghi vấn annotation**, chưa kết luận: cần đối chiếu điểm LiDAR và khả năng vật bị che khuất hoặc ra khỏi góc nhìn; frame 18 và các camera khác chưa được xác nhận là đã xem.
- Người review xác nhận hai cờ `calib_step` và `size_drift` đúng; đã ghi `checked=yes`, `correct=yes` trong `flags_01.csv`. Gửi P3 ghi các lượt ảnh thực sự đã mở và quan sát tương ứng vào `audit_log.csv`; gửi P4 theo dõi nghi vấn track 10 trong báo cáo kiểm tra.

## 3. Bằng chứng

- `ket-qua/track_health_01..04.csv` — bảng sức khỏe 41 track (đã push commit `e347c1e`).
- `ket-qua/flags_01..04.csv` — 10 cờ theo ngưỡng P1 đã chốt (commit `4a40fb4`).
- `ket-qua/thresholds.yaml` — P1 chốt tại commit `bb197bb`; flags được regenerate sau commit này.
- CVAT local **v2.85.0**: task 95 (seq01), 96 (seq03), 97 (seq04), 98 (seq02); mỗi task 20 frame, 10–11 track cuboid.
- `local/danh_sach_xem_anh.md`, `local/check_report_de_xuat.md`, `local/bang_xe_do_xe_chay.csv` — hướng dẫn và số liệu cho P3/P4.

## 4. Exit ticket (3 câu)

1. **Xe đỗ khớp ảnh nhưng xe chạy lệch 10 px. Lỗi nhiều khả năng ở đâu, mã nguyên nhân gì?**
   - Trả lời: Lỗi **đồng bộ thời gian** giữa LiDAR và camera (timestamp offset), mã `sync`/`moving_only`. Calibration sai sẽ làm cả xe đỗ lệch gần bằng xe chạy.
2. **Vì sao phải khóa ngưỡng trước khi chạy sequence 05?**
   - Trả lời: Để không chỉnh ngưỡng theo kết quả holdout (data leakage); precision đo được mới trung thực và lần chạy seq05 tái lập được đúng một lần với ngưỡng đã gắn tag `lock-d27`.
3. **Cờ `implied_speed` báo 80 m/s ở một xe con. Hai nguyên nhân có thể, và một lượt mở ảnh để phân biệt.**
   - Trả lời: (a) **ID swap** giữa hai track gần nhau; (b) **mất frame/nhảy timestamp** làm quãng đường chia cho `dt` quá nhỏ. Mở hai frame liền trước/sau chỗ nhảy: nếu hai track đổi chỗ → ID swap; nếu cùng một track nhảy vị trí do thiếu frame → lỗi timestamp.
