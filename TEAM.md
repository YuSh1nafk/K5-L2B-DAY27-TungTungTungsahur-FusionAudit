# Team · Day 27

## Thông tin nhóm

- Tên nhóm (mã nhóm): TungTungTungsahur
- Lớp / Level: L2B
- Nhánh thực hiện: B
- Repo nhóm: `K5-L2B-DAY27-TungTungTungsahur-FusionAudit`

## Thành viên

Điền đầy đủ thành viên (4–5 người). Dùng cột `Bí danh` (`P1` … `P5`) khi ghi cột `reviewer` trong `ket-qua/audit_log.csv`.

| STT | Họ tên | MSSV | Email | Bí danh | Vai trò |
| --: | ------ | ---- | ----- | ------- | ------- |
|   1 | Hoang Duy Vuong    | 2A202603350  |  duyvuong12333@gmail.com  | P1      | Trưởng guideline (chốt ngưỡng `thresholds.yaml`, ghi lý do từ phân bố) |
|   2 | Nguyen The Tung    | 2A202603320  | entity-solo@users.noreply.github.com   | P2      | Người chạy lệnh (`labkit`, `fusion_checks_l2.py`, giữ tên tệp) |
|   3 | Nguyen Huy Thien Hoa    | 2A202604035  | hoa76lqd@gmail.com   | P3      | Trưởng nhật ký (`audit_log.csv`, giữ quỹ 30 lượt; kiêm Điều phối nếu nhóm 4) |
|   4 | Pham Trung Thanh    | 2A202604050  | thanhpham.tt74@gmail.com   | P4      | Trưởng QC (`qc6.csv`, kiểm mỗi nhận định có một con số) |
|   5 | Le Tuan Anh    | 2A202604064  | letuananhcntt05-star   | P5      | Điều phối (giữ giờ, 5 slide) |


*(Nếu nhóm 5 người, thêm dòng `5` với bí danh `P5`, vai trò `Điều phối (giữ giờ, 5 slide)`.)*

Chia sequence 01–04 cho các máy: một sequence chỉ nằm trên một máy CVAT; ai mở ảnh của sequence nào thì sang máy đó. Trưởng nhật ký là người duy nhất ghi `audit_log.csv` để quỹ 30 lượt không bị đếm trùng.

## Ghi nhận T1 · Ba nhân chứng (frame 0, sequence 01)

- Xe đỗ track: 1, 2, 3, 4, 5, 6 (tốc độ trung vị 0,36–0,58 m/s)
- Xe chạy track: 7, 8, 9, 10 (6,77–13,36 m/s)
- Nhân chứng đang bất đồng (nếu có): Không. Ở frame 0, điểm LiDAR, ảnh và cuboid khớp nhau trên cả cam01, cam03, cam05 (cam03 chỉ lệch từ frame 8, xem cờ `calib_step` trong `flags_01.csv`).

## Cá nhân

Mỗi thành viên tạo một báo cáo riêng trong `report/team/` theo dạng:

```text
report/team/MSSV_HoTen.md
```

Ví dụ: `report/team/2A20260001_NguyenVanAn.md`.
