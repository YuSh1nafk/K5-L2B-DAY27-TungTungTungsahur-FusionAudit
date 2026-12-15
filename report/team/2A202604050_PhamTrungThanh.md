# Báo cáo cá nhân — PhamTrungThanh-2A202604050

## 1. Thông tin thành viên

- Họ tên: Pham Trung Thanh
- MSSV: 2A202604050
- Email: thanhpham.tt74@gmail.com
- Bí danh & vai trò trong nhóm: P4 — Trưởng QC (`check_report.md`, `qc6.csv`, `decision.md`, giữ CVAT `sequence_04`, bảng xe đỗ/xe chạy Nhánh B, kiểm soát mỗi nhận định có một con số)

## 2. Phần việc phụ trách và đóng góp cụ thể

- **Ngưỡng đã đề xuất / phản biện và con số làm căn cứ:** Soát chéo `ket-qua/thresholds.yaml` của P1 dựa trên phân bố 41 track (`ket-qua/track_health_01..04.csv`):
  - Xác nhận giữ cố định `calib_deg = 0,5°` (≈ `8,7 px` tại `fx = 1000 px`), `calib_min_frames = 3` (camera sạch `0` frame vượt ngưỡng, `seq01 cam03` lệch 12 frame liền `1,03°–1,16°`), `moving_px = 6,0` (cam sạch `gap ≤ 4,5 px`, `seq03 cam05` f0–9 `gap 6,3–13,8 px`), `yaw_jump_deg = 120°` (40/41 track `0°`, `seq03 track 2 = 180°`), `no_support_frames = 3` (track thật `≥ 336` điểm, `seq04 track 90 = 0` điểm suốt 8 frame).
  - Phản biện ngưỡng `size_cv = 0,015` (luật `size_drift` kích hoạt ở `2 × 0,015 = 3%`): 38/41 track bằng `0`, `seq01 track 3 = 0,1111` (trôi kích thước thật `+25%`), còn `seq03 track 4 (0,0208)` và `track 6 (0,0210)` là hệ quả của vụ đổi ID tại frame `11→12` (`w` đổi `1,93 ↔ 1,85 m`, ~`4,2–4,4%`), đề xuất P1 cân nhắc `0,03–0,05` và bổ sung dẫn chứng đủ 4 sequence vào `# lý do:` để tránh báo nhầm trên hold-out.
- **Hai cờ đã xem trên CVAT (`sequence_04`, task `D27-TUNGTUNGTUNGSAHUR-seq04`, chỉ mở `cam05` — 2 lượt):**
  1. `sequence_04` / `frame 0` / `track 5` / `cam05` (`size_plausible`, `l = 9,50 m, w = 1,77 m, h = 1,50 m`) — **Đúng (`LBL`)**: trên 3D LiDAR (Top/Side/Front), cụm điểm xe thật chỉ dài cỡ sedan thường (~`4,5–4,7 m`, khớp `w = 1,77 m` và `h = 1,50 m`), còn cuboid `9,50 m` bị kéo thừa ~`2,4–2,5 m` khoảng trống ở cả hai đầu trước–sau và trên `cam05` khung chiếu vươn thừa hẳn sang trái đè lên góc xe khác.
  2. `sequence_04` / `frame 5` / `track 90` / `cam05` (`no_support`, `0` điểm LiDAR suốt frame `4–11`) — **Đúng (`LBL`/`MDL`, box ma)**: bên trong cuboid 3D rỗng hoàn toàn (`0` điểm trên mặt đất, chỉ có lưới điểm mặt đường phẳng ở đáy); hình chiếu trên `cam05` nằm giữa khoảng mặt đường trống giữa xe vàng (`track 3`) và xe đỏ (`track 1`), không có xe thật.
- **Một lần đổi ý khi thấy số liệu mới:**
  - Khi tổng hợp bản đầu của `ket-qua/check_report.md` (commit `bed393e`), tôi tạm tính 2 cờ `size_drift` của `seq03 track 4 & 6` (frame `12–19`) là cờ đúng (`10/10`) vì bề rộng `w` thực sự đổi `4,2–4,4%`. Sau khi đối chiếu kỹ với kết quả xem CVAT frame 12 của P3 (xác nhận nguyên nhân gốc là **ID swap** tại frame `11→12` đã được `implied_speed = 84 m/s` bắt, không phải lỗi trôi kích thước cùng một vật), tôi thống nhất với P1 và P3 xếp 2 cờ `size_drift` này là **cờ sai (`correct=no`)**, chốt precision `size_drift = 1/3` và tổng **`8/10`**.
  - Ngoài ra, với nghi vấn `seq01 track 10` (frame `17–19`) do P2 chuyển sang, ban đầu dễ nghi là box ma vì không thấy xe trên ảnh; nhưng khi đối chiếu trực tiếp LiDAR & hình chiếu thấy vẫn có **`544–563` điểm LiDAR** ngay cạnh xe thu dữ liệu (`x = 1,7 → −0,9 m, y = 1,8 m`) và cuboid đã ra khỏi góc nhìn 3 camera (`off-image`), nên bác bỏ giả thuyết lỗi nhãn.
- **Dấu hiệu tin nhất để phân biệt calibration và đồng bộ:** So sánh độ lệch hình chiếu trung vị giữa **xe đỗ** và **xe chạy** trên cùng camera và cùng khoảng frame (bảng Nhánh B 12 camera × sequence trong `ket-qua/check_report.md`):
  - **Calibration (`SNS`)** làm cả xe đỗ lẫn xe chạy lệch gần như nhau và nhảy bậc từ một frame: `sequence_01 · cam03` frame `8–19` có xe đỗ trung vị `18,7 px` (`n = 48`), xe chạy `20,5 px` (`n = 37`), hiệu chạy − đỗ chỉ `+1,8 px` (`1,10° > 0,5°`).
  - **Đồng bộ thời gian (`SNS`/`PRC`)** giữ xe đỗ khớp, chỉ làm xe chạy trượt theo hướng chuyển động: `sequence_03 · cam05` frame `0–9` có xe đỗ trung vị `1,9 px` (`n = 50`), xe chạy `12,5 px` (`n = 35`), hiệu chạy − đỗ `+10,6 px` (tại frame 3: 5 xe đỗ `0,44–3,27 px`, trung vị `1,7 px`; 4 xe chạy `8,37–92,26 px`, trung vị `15,5 px`).

## 3. Bằng chứng

- `PHIEU-MO-ANH-CVAT.md` (commit `b8b5a28`) và `ket-qua/audit_log.csv` dòng 7–8: 2 lượt mở ảnh `sequence_04` (`cam05` frame 0 `track 5` và frame 5 `track 90`).
- `ket-qua/check_report.md` (commit `bed393e`, đồng bộ `8/10` tại `2f2b516` và 2 luật Nhánh B tại `9e62f76`): bảng precision 9 luật (`8/10`), phân tích sequence sạch `sequence_02`, bảng độ lệch xe đỗ/xe chạy 12 camera × sequence (Nhánh B), và giải mã `seq01 track 10`.
- `ket-qua/qc6.csv`: Phiếu QC 6 đầy đủ **15 dòng** (`5 sequence × 3 camera`), nhất quán với `flags_01..04.csv`, `flags_holdout.csv` và `audit_log.csv` (`10/30` lượt).
- `ket-qua/decision.md`: Quyết định `Release` / `Hold` / `Rework` theo đơn vị nhỏ nhất (camera từ frame F, từng track lỗi, sequence sạch `sequence_02`, và `Hold` kèm điều kiện cho `sequence_05` chưa kiểm ảnh).
- Ghi nhận kiểm chứng công cụ hỗ trợ: dùng script cục bộ (`local/p4_qc_helper.py`, không commit) để tính thống kê phân bố, bảng trung vị xe đỗ/xe chạy và soát mâu thuẫn giữa các CSV; đã đối chiếu lại số đo từng track tại `sequence_03 · cam05 · frame 3` và chạy `python -m labkit --checkpoint` để kiểm cấu trúc.

## 4. Exit ticket (3 câu)

1. **Xe đỗ khớp ảnh nhưng xe chạy lệch 10 px. Lỗi nhiều khả năng ở đâu, mã nguyên nhân gì?**
   - Trả lời: Lỗi nhiều khả năng là **lệch đồng bộ thời gian (time-sync / timestamp offset)** giữa camera và LiDAR. Trong khoảng trễ `Δt`, xe đỗ đứng yên nên hình chiếu cuboid vẫn khớp thân xe; còn xe chạy đã dịch chuyển thêm quãng đường `v · Δt` theo hướng chạy nên khung chiếu bị trượt khỏi thân xe trên ảnh (ngược lại, nếu sai calibration thì cả xe đỗ lẫn xe chạy đều phải lệch như nhau). **Mã nguyên nhân gốc:** `SNS` (cảm biến/đồng bộ thời gian) hoặc `PRC` (quy trình ghép timestamp dữ liệu).
2. **Vì sao phải khóa ngưỡng trước khi chạy sequence 05?**
   - Trả lời: Để giữ `sequence_05` là tập kiểm tra độc lập (**hold-out**), tránh rò rỉ dữ liệu (**data leakage**) và tránh tinh chỉnh ngưỡng ăn khớp riêng theo lỗi của `sequence_05` (**overfitting**). Nếu sửa ngưỡng sau khi thấy kết quả `sequence_05`, đánh giá khả năng bắt lỗi và tỉ lệ cờ sai sẽ bị sai lệch, không còn phản ánh chất lượng thật của bộ auto-QC trên dữ liệu mới; khóa ngưỡng bằng tag `lock-d27` đảm bảo `sequence_05` được chạy đúng một lần và tái lập được.
3. **Cờ `implied_speed` báo 80 m/s ở một xe con. Hai nguyên nhân có thể, và một lượt mở ảnh để phân biệt.**
   - Trả lời:
     - **Hai nguyên nhân có thể:** (1) **Đổi ID (ID swap)** hoặc gộp nhầm nhãn (`LBL`) giữa hai xe cách nhau khoảng `8 m` giữa hai frame liên tiếp (`Δt = 0,1 s` → `80 m/s`); (2) **Mất frame / nối track qua khoảng trống hoặc sai timestamp** (`PRC`), hoặc **đặt sai vị trí cuboid / box nhảy tọa độ bất thường** (`LBL`) trên cùng một xe.
     - **Một lượt mở ảnh để phân biệt:** Mở CVAT tại **đúng frame xảy ra cú nhảy** (đối chiếu vị trí 3D và ảnh camera so với frame liền trước): nếu thấy **hai chiếc xe thật ở hai vị trí khác nhau và `track_id` bị tráo đổi giữa hai xe** → **ID swap (`LBL`)**; nếu chỉ có **một chiếc xe duy nhất** nhưng cuboid bị dịch lệch hẳn khỏi cụm điểm LiDAR hoặc mốc thời gian/chuyển động nhảy cóc qua khoảng trống → lỗi đặt box (`LBL`) hoặc mất frame/sai timestamp (`PRC`).
