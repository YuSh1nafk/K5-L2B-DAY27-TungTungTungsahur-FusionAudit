# Phiếu ghi nhận lượt mở ảnh CVAT (T3 · Tạm cho thành viên điền)

> **Lưu ý:** Theo phân công nhóm, **P3 (Nguyen Huy Thien Hoa)** là người duy nhất sửa `ket-qua/audit_log.csv` để tránh xung đột Git và giữ đúng quỹ **30 lượt** cho cả nhóm.
> Các thành viên (**P1, P2, P4, P5**) điền kết quả xem CVAT của mình vào bảng ở mục 3 bên dưới rồi `commit` & `push` lên repo để P3 tổng hợp vào `ket-qua/audit_log.csv`.

---

## 1. Quy tắc cần nhớ trước khi mở ảnh trên CVAT
- **1 lượt mở ảnh** = 1 bộ `(seq, frame, cam)` mới, phải gắn với 1 `track_id`.
- **Giới hạn quỹ:** tối đa **30 lượt** cả nhóm (`seq 01–04` giữ tối đa **24 lượt** để dành **6 lượt** cho `seq 05`), tối đa **3 lượt / `track_id`**, tối đa **10 lượt / `sequence`**.
- **Xem lại ảnh đã mở** (cùng `seq`, `frame`, `cam`) **không tốn thêm lượt**.
- Với cờ cấp camera (`calib_step`, `moving_only`), vẫn điền **1 `track_id` cụ thể** có mặt trong khung hình đó để đúng định dạng `audit_log.csv`.

---

## 2. Giải thích chi tiết 7 cột cần điền

| Cột | Ý nghĩa | Cách điền đúng | Ví dụ |
| --- | --- | --- | --- |
| `seq` | Tên sequence đã mở | Ghi đúng dạng `sequence_01` … `sequence_05` | `sequence_01` |
| `frame` | Số thứ tự frame đã mở | Ghi 1 số nguyên (`0`–`19`) | `8` |
| `track_id` | Mã track đang kiểm tra | Ghi 1 số nguyên (`1`, `2`, `3`, …). Với cờ camera, ghi 1 track đại diện trong khung | `3` |
| `cam` | Camera đã bật để xem | Ghi đúng `cam01`, `cam03`, hoặc `cam05` | `cam03` |
| `reviewer` | Bí danh người xem | Ghi đúng bí danh trong `TEAM.md`: `P1`, `P2`, `P3`, `P4`, hoặc `P5` | `P2` |
| `reason` | Lý do mở ảnh | Nêu rõ mở để kiểm cờ/luật nào, khoảng frame nào trong `flags_0N.csv` | `xac nhan co calib_step cam03 frame 8-19` |
| `finding` | Kết quả nhìn thấy bằng mắt | Ghi rõ **đúng hay sai** + mô tả ngắn cái nhìn thấy trên ảnh/3D (tránh ghi chung chung "lỗi"/"ok") | `ca xe do va xe chay deu lech sang trai -> xac nhan lech calib` |

---

## 3. Việc cần xem theo từng người (`flags_01..04.csv`)

- **P2 (`Nguyen The Tung`) · `sequence_01` (2 cờ):**
  1. `calib_step` (`cam03`, frame `8–19`, `1.10 deg`): gợi ý mở frame `8` hoặc `10` trên `cam03` (chọn khung có cả xe đỗ và xe chạy).
  2. `size_drift` (`track_id=3`, frame `10–19`, `25%`): gợi ý mở frame `10` hoặc `15`, xem `track_id=3` có bị phình/co kích thước so với điểm LiDAR không.
- **P1 (`Hoang Duy Vuong`) · `sequence_02` (0 cờ):**
  - `flags_02.csv` không có cờ. Nếu có mở 1 frame kiểm chéo xem có sạch thật không thì ghi vào bảng; nếu không mở thì bỏ qua.
- **P3 (`Nguyen Huy Thien Hoa`) · `sequence_03` (đã xem & ghi vào `audit_log.csv`):**
  - Đã kiểm `cam05` frame `3` (`moving_only` — đúng), `track 2` frame `6` (`yaw_flip` — đúng), `track 4` frame `12` (`implied_speed` — đúng).
- **P4 (`Pham Trung Thanh`) · `sequence_04` (2 cờ):**
  1. `size_plausible` (`track_id=5`, frame `0–19`, `l=9.50 m`): mở frame `0` (hoặc frame rõ xe), xem `track_id=5` có bị kéo dài bất thường không.
  2. `no_support` (`track_id=90`, frame `4–11`, `< 10 pts`): mở frame `5`, xem `track_id=90` có phải box ma không có điểm LiDAR & không có xe thật trên ảnh không.

---

## 4. Bảng điền kết quả (mỗi người điền nối tiếp bên dưới)

*(3 dòng đầu là ví dụ đã chốt của P3 — **không sửa 3 dòng này**, các bạn điền thêm dòng mới ở dưới)*

| seq | frame | track_id | cam | reviewer | reason | finding |
| --- | ---: | ---: | --- | --- | --- | --- |
| sequence_03 | 3 | 10 | cam05 | P3 | xac nhan co moving_only cam05 frame 0-9 (xe chay vs xe do) | xe do lech rat nhe; xe chay cang gan cam cang lech nang -> xac nhan lech dong bo |
| sequence_03 | 6 | 2 | cam01 | P3 | xac nhan co yaw_flip track 2 frame 6-9 | xac nhan mui ten huong 3D trong point cloud bi quay nguoc 180 do tu frame 6-9 |
| sequence_03 | 12 | 4 | cam01 | P3 | xac nhan co implied_speed 84 m/s track 4 va 6 frame 11-12 | xac nhan track 4 va track 6 bi doi ID cho nhau tai frame 12 |
|sequence_02 | 0 | 7 | cam01 | P1 | kiem hai cuboid track 7 va 9 chong nhau 71% o frame 0 - khong luat nao bao | Khong ro |
|sequence_02 | 19 | 7 | cam01 | P1 | kiem track 7 va 9 co phai hai xe rieng khi da tach nhau | Hai xe tach nhau |
| sequence_04 | 0 | 5 | cam05 | P4 | xac nhan co size_plausible track 5 frame 0-19 (l=9.50 m) | co dung: cum diem LiDAR va than xe chi co sedan thuong (~4.5-4.7 m), nhung cuboid 9.50 m bi keo thua khoang trong o ca 2 dau truoc sau va chieu thua sang trai tren cam05 -> loi nhan LBL |
| sequence_04 | 5 | 90 | cam05 | P4 | xac nhan co no_support track 90 frame 4-11 (< 10 pts) | co dung: 0 diem LiDAR tren mat dat trong cuboid 3D va hinh chieu tren cam05 nam giua khoang mat duong trong giua xe vang va xe do, khong co xe that -> box ma LBL/MDL |
| sequence_01 | 8 | 2 | cam03 | P2 | kiem co calib_step cam03 frame 8-19 | gan nhu tat ca track lech tren anh; track 2 duoc chon dai dien |
| sequence_01 | 17 | 10 | cam01 | P2 | kiem track 10 cuoi sequence | vat khong con thay ro nhung cuboid con hien; nghi annotation, chua doi chieu LiDAR |
| sequence_01 | 17 | 10 | cam03 | P2 | kiem track 10 cuoi sequence | vat khong con thay ro nhung cuboid con hien; nghi annotation, chua doi chieu LiDAR |
| sequence_01 | 17 | 10 | cam05 | P2 | kiem track 10 cuoi sequence | vat khong con thay ro nhung cuboid con hien; nghi annotation, chua doi chieu LiDAR |
| sequence_01 | 19 | 10 | cam01 | P2 | kiem track 10 cuoi sequence | vat khong con thay ro nhung cuboid con hien; nghi annotation, chua doi chieu LiDAR |
| sequence_01 | 19 | 10 | cam03 | P2 | kiem track 10 va co calib_step | vat track 10 khong con thay ro; nhieu cuboid tren cam03 bi lech |
| sequence_01 | 19 | 10 | cam05 | P2 | kiem track 10 cuoi sequence | vat khong con thay ro nhung cuboid con hien; nghi annotation, chua doi chieu LiDAR |

**P2 — cần P3 đối chiếu:** Track 2 được chọn làm đại diện cho lượt kiểm nhiều track trên cam03 frame 8. Track 3 frame 10 đã xem box 3D; chưa xác nhận có mở ảnh camera nào cho lượt này. Tổng tối thiểu 7 tổ hợp ảnh seq01, không tính trùng cam03 frame 19. Sáu lượt gắn track 10 vượt giới hạn 3 lượt/track; báo P3 và coach xử lý, không tự đổi track hoặc bỏ lượt. Người xem xác nhận hai cờ `calib_step`, `size_drift` đúng; nghi vấn track 10 chưa xác minh LiDAR.
