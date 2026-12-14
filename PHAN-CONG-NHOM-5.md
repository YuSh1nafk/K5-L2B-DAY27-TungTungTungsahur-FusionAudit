# Phân công và workflow nhóm 5 người · Day 27

Mỗi người giữ đúng một vai của đề. Máy chạy số liệu, AI (nếu coach cho phép) hỗ trợ mã và số liệu, còn **mở ảnh, phán đúng/sai, chốt ngưỡng và ra quyết định là việc của người**.

Những chỗ ghi *(đề xuất)* là cách tổ chức của nhóm, không phải yêu cầu của đề.

## 1. Hỏi coach trước khi bắt đầu

| # | Câu hỏi | Vì sao phải hỏi |
| --- | --- | --- |
| 1 | Có được dùng AI không? Có được dùng để sửa câu chữ báo cáo không? | `RULES.md`: AI chỉ dùng khi coach cho phép, chỉ trên số liệu/mã nguồn, không đưa ảnh vào. Văn bản báo cáo không được nhắc tới. |
| 2 | Mở một frame trong CVAT thấy cả 3 camera thì tính 1 hay 3 lượt? | Đề tính lượt theo bộ (sequence, frame, camera). Chưa có câu trả lời thì tính 3, hoặc chỉ bật đúng một camera. |

**Nếu coach không cho dùng AI:** phân công và lịch bên dưới vẫn giữ nguyên, mọi việc ở cột AI trong mục 4 chuyển về người phụ trách.

## 2. Ai làm gì

| Người | Vai | Chịu trách nhiệm | Là người duy nhất sửa |
| --- | --- | --- | --- |
| **P1 · Hoang Duy Vuong** | Trưởng guideline | Chốt 6 ngưỡng có lý do từ dữ liệu; tổng hợp báo cáo nhóm | `thresholds.yaml`, `group_report.md` |
| **P2 · Nguyen The Tung** | Người chạy lệnh | Chạy script, đúng tên tệp, quản lý repo và tag | `track_health_*.csv`, `flags_*.csv` |
| **P3 · Nguyen Huy Thien Hoa** | Trưởng nhật ký | Ghi mọi lượt mở ảnh, giữ quỹ 30 lượt | `audit_log.csv` |
| **P4 · Pham Trung Thanh** | Trưởng QC | Precision, mã nguyên nhân, quyết định; mỗi nhận định có một con số | `check_report.md`, `qc6.csv`, `decision.md` |
| **P5 · Le Tuan Anh** | Điều phối | Canh giờ, liên hệ coach, làm 5 slide | `TEAM.md`, `present.pdf` |

Hai chỗ khác gợi ý trong `SUBMISSION.md`, để chia đều việc *(đề xuất)*: `group_report.md` chuyển từ Điều phối sang P1, `check_report.md` chuyển từ P2 và P3 sang P4.

| Người | Giữ CVAT *(đề xuất)* | Soát chéo *(đề xuất)* | Trình bày *(đề xuất)* |
| --- | --- | --- | --- |
| P1 | sequence 02 | `qc6.csv`, `decision.md` của P4 | Slide 1: ngưỡng và lý do |
| P2 | sequence 01 | `audit_log.csv` của P3 | Slide 4: sequence 05 |
| P3 | sequence 03 | `flags_*.csv` của P2 | Slide 2: một cờ đúng, một cờ sai |
| P4 | sequence 04 | `thresholds.yaml` của P1 | Slide 5: quyết định và điều kiện |
| P5 | sequence 05 | `check_report.md` của P4, `group_report.md` của P1 | Slide 3: calibration hay đồng bộ |

Cả năm người: cài CVAT trên máy mình, tự xem ảnh, tự viết báo cáo cá nhân và Exit ticket, tự nộp link LMS.

**Còn thiếu trong `TEAM.md`:** MSSV của cả năm người, email của P4 và P5, thông tin nhóm, và vai của P5 (điền `Điều phối (giữ giờ, 5 slide)`). Checkpoint `team` báo lỗi nếu còn `...`.

## 3. Workflow theo thời gian

Ký hiệu: 👤 người tự làm · ⚙️ chạy script có sẵn · 🤖 AI hỗ trợ được nếu coach cho phép.

### Trước buổi

- 👤 Cả năm: cài CVAT từ v2.84.0, chạy `pip install -r requirements.txt` và `check_setup.py`.
- 👤 P2: kiểm repo là **fork từ repo đề**, để public, tên theo mẫu `K5-<Level>-DAY27-<TenNhom>-FusionAudit`, mời bốn bạn làm collaborator. Repo hiện tại tên `K5-L2B-Day27-HoangDuyVuong-03350-Fusion-Audit`, chưa đúng mẫu.
- 👤 P5: hỏi coach hai câu ở mục 1, ghi lại câu trả lời, thu MSSV của mọi người.
- 👤 Cả nhóm: chọn nhánh. Đề xuất **nhánh B**: P2 viết 2 luật mới, P4 làm bảng xe đỗ / xe chạy. Nếu không ai quen Python thì làm nhánh A.

### T1 · 0–15′ · Ba nhân chứng

| Ai | Việc | Loại |
| --- | --- | --- |
| P1–P4 | Giải nén dữ liệu vào `data/`, đóng gói và tạo task CVAT cho sequence mình giữ | ⚙️ |
| Cả năm | Xem frame 0 của sequence 01 trên máy P2: một xe đỗ, một xe chạy; ảnh, LiDAR và cuboid có khớp không? (không tính lượt) | 👤 |
| P5 | Điền `TEAM.md`, chạy checkpoint `team` | 👤 ⚙️ |

### T2 · 15–40′ · Chọn ngưỡng

| Ai | Việc | Loại |
| --- | --- | --- |
| P2 | Chạy `--health` cho sequence 01–04; sau đó viết luật mới nếu chọn nhánh B | ⚙️ 🤖 |
| P5 | Vẽ phân bố, liệt kê track ở đuôi của từng cột | 🤖 |
| P1 | Nhìn phân bố, tìm chỗ gãy, **chốt 6 ngưỡng và viết lý do** | 👤 |
| P3 | Đọc 4 bảng độc lập, lập danh sách track nghi ngờ | 👤 |
| P4 | Phản biện từng ngưỡng: lý do có con số chưa, có đặt sát trung vị không | 👤 |
| P1 | Chạy checkpoint `thresholds` | ⚙️ |

Sáu ngưỡng cần lý do: `calib_min_frames`, `moving_px`, `size_cv`, `yaw_jump_deg`, `v_max_car_ms`, `no_support_frames`. Giữ nguyên `calib_deg: 0.5`.

### T3 · 40–80′ · Xác nhận cờ

| Phút | Ai | Việc | Loại |
| --- | --- | --- | --- |
| 40–45 | P2 | Chạy bộ kiểm tra cho 01–04 | ⚙️ |
| 45–50 | P1 + P3 | Chọn cờ cần mở và chia quỹ lượt | 👤, 🤖 có thể xếp hạng ứng viên |
| 50–70 | P1–P4 | Mở ảnh trên máy giữ sequence đó, **tự phán đúng hay sai**; P5 làm người xem thứ hai khi còn phân vân | 👤 |
| 50–70 | P3 | Duyệt và ghi `audit_log.csv` cho từng lượt, đủ `reason` và `finding` | 👤 |
| 50–70 | P2 | Điền `checked`, `correct` vào `flags_0N.csv` | 👤 |
| 60–77 | P4 | Viết `check_report.md`: đúng/đã xem, số px xe đỗ / xe chạy | 👤, 🤖 tính số px và đếm |
| 77–80 | P2 | Checkpoint `flags`, commit, tag `lock-d27`, push; P5 xác nhận tag đã lên GitHub | 👤 ⚙️ |

Không ai mở ảnh mới trước khi báo P3: năm người cùng mở rất dễ vượt quỹ.

Chia quỹ *(đề xuất)*: tối đa 24 lượt cho sequence 01–04, **để dành 6 lượt cho sequence 05**. Trần của đề vẫn là 3 lượt/track, 10 lượt/sequence, 30 lượt/nhóm.

Mỗi luật xem ít nhất 3 cờ, hoặc tất cả nếu ít hơn. Cờ `calib_step` và `moving_only` chỉ báo camera, không có `track_id`: chọn khung hình có cả xe đỗ lẫn xe chạy để một lượt trả lời được hai câu hỏi.

### T4 · 80–95′ · Sequence 05

| Ai | Việc | Loại |
| --- | --- | --- |
| P5 | Báo coach đã có tag, nhận dữ liệu, gửi cho P2; tạo task CVAT sequence 05 trên máy mình | 👤 ⚙️ |
| P2 | Chạy **đúng một lần** với ngưỡng đã khóa, rồi checkpoint `holdout` | 👤 ⚙️ |
| P1 | Đứng cạnh kiểm lệnh trước khi P2 nhấn Enter: đúng `--seq`, `--thresholds`, `--out` | 👤 |
| P5 + P4 | Xác nhận cờ bằng phần quỹ còn lại, trên máy P5 | 👤 |
| P3 | Ghi nhật ký các lượt của sequence 05 | 👤 |

Không sửa ngưỡng sau khi thấy kết quả, kể cả khi kết quả xấu.

### T5 · 95–135′ · Quyết định và báo cáo

| Phút | P1 | P2 | P3 | P4 | P5 |
| --- | --- | --- | --- | --- | --- |
| 95–115 | 👤 Viết `group_report.md` | 👤 Soát `audit_log.csv`; 🤖 vẽ biểu đồ cho slide | 👤 Soát `flags_*.csv`, gom bằng chứng từng camera cho P4 | 👤 Điền `qc6.csv` (5 sequence × 3 camera = 15 dòng), viết `decision.md` | 👤 Làm 5 slide |
| 115–120 | 👤 Soát `qc6.csv`, `decision.md` | 👤 Báo cáo cá nhân | 👤 Báo cáo cá nhân | 👤 Soát số trên slide | 👤 Soát `group_report.md` |
| 120–130 | 👤 Báo cáo cá nhân | 👤 Báo cáo cá nhân | 👤 Báo cáo cá nhân | 👤 Sửa theo góp ý, báo cáo cá nhân | 👤 Xuất `present.pdf`, báo cáo cá nhân |
| 130–135 | 👤 Sửa lỗi của tệp mình | ⚙️ Checkpoint `submit`, commit, push | 👤 Sửa lỗi của tệp mình | 👤 Sửa lỗi của tệp mình | 👤 Kiểm repo trên GitHub |

Báo cáo cá nhân gồm cả 3 câu Exit ticket. Ghi nháp từ T2 vào `local/` để lúc này chỉ việc chép lại.

Lỗi của riêng một track thì ghi quyết định ở đơn vị track trong `decision.md`, đừng Hold cả sequence.

### T6 · 135–180′ · Trình bày

👤 Mỗi người một slide, cả nhóm 6 phút, rồi chất vấn 3 phút. Chưa kiểm thì nói "chưa kiểm". Sau đó **từng người** nộp URL fork lên LMS: ca sáng trước 23h59 cùng ngày, ca chiều/tối trước 11h59 hôm sau (GMT+7), trừ khi coach báo mốc khác.

## 4. Việc nào dùng AI, việc nào tự làm

### 🤖 AI làm được, người kiểm lại

| Việc | Cách kiểm |
| --- | --- |
| Giải thích mã trong `scripts/`, sửa lỗi cài đặt và lệnh | Chạy lại lệnh, đọc kết quả |
| Vẽ phân bố, lọc track ở đuôi từ `track_health_0N.csv` | Mở CSV, đối chiếu ít nhất 3 dòng |
| Tính trung vị px của xe đỗ / xe chạy theo camera và frame | Tính tay một camera × frame |
| Đếm cờ, đếm lượt theo track và sequence | So với checkpoint `flags` |
| Viết luật mới, CUSUM, hồi quy (nhánh B/C) | Chạy trên sequence nghi là sạch, không được báo sai |
| Vẽ biểu đồ cho slide từ số tổng hợp | Từng số trỏ được về một dòng trong `ket-qua/` |

### 🤝 AI gợi ý, người quyết định

| Việc | Phần của người |
| --- | --- |
| Đề xuất khoảng ngưỡng | P1 tự nhìn chỗ gãy, chọn số, viết lý do bằng lời mình |
| Xếp hạng cờ đáng mở | P1 và P3 chọn, vì mỗi lượt đều tốn quỹ |
| Nêu giả thuyết nguyên nhân từ số liệu | Nhóm xác nhận bằng ảnh và phép so xe đỗ / xe chạy |
| Tìm mâu thuẫn giữa `flags`, `qc6`, `decision` | P4 tự sửa và chịu trách nhiệm |

### 👤 Phải tự làm

| Việc | Lý do |
| --- | --- |
| Mở ảnh trong CVAT, điền `correct`, viết `finding` | Đề cấm đưa ảnh cho AI; đây là bằng chứng của người xem |
| Ghi nhận T1 "ba nhân chứng" | Cần nhìn ảnh |
| Chốt ngưỡng, gắn `lock-d27`, chạy sequence 05 | Không làm lại được, nhóm chịu trách nhiệm |
| Chốt mã nguyên nhân và Release / Hold / Rework | Nhóm phải bảo vệ được khi chất vấn |
| Báo cáo cá nhân, 3 câu Exit ticket | Bài đánh giá cá nhân |
| Trả lời chất vấn, nhập mật khẩu CVAT, nộp LMS | Chỉ người thật làm được |

### Không bao giờ đưa cho AI

- Ảnh camera, ảnh chụp màn hình CVAT.
- Dữ liệu VinFast dưới mọi dạng, nếu coach phát thêm.
- Mật khẩu CVAT, API key, tệp `.env`.

Công cụ AI đọc được cả thư mục (Claude Code, Cursor, Copilot) cũng tính: dặn nó không mở `data/**/cameras/`, và chỉ cho làm việc với CSV trong `ket-qua/` và mã nguồn.

### Nhật ký dùng AI *(đề xuất đặt ở mục 5 của `group_report.md`)*

`RULES.md` yêu cầu ghi rõ cách nhóm kiểm lại gợi ý của AI. Mỗi lần dùng ghi một dòng:

| Ai | Công cụ | Dùng vào việc gì | Kiểm lại bằng cách nào | Giữ hay bỏ |
| --- | --- | --- | --- | --- |
| (điền tên) | Claude Code | Soạn bản phân công và workflow này | (nhóm đối chiếu với README, RULES, RUBRIC) | |

## 5. Năm lỗi dễ mất điểm

1. **Chạy lại `fusion_checks_l2.py` sẽ ghi đè `flags_0N.csv`**, mất hết cột `checked` và `correct` đã điền. Chốt ngưỡng xong mới điền; nếu phải chạy lại thì sao lưu trước.
2. **`size_cv` trong ngưỡng không so trực tiếp với cột `size_cv`.** Luật `size_drift` báo cờ khi kích thước lệch quá **2 × `size_cv`** so với 3 frame đầu. Đặt 0,05 nghĩa là báo khi lệch trên 10%.
3. **`calib_min_frames` dùng cho cả `calib_step` lẫn `moving_only`.** Đổi một số là đổi hai luật.
4. **`yaw_flip` là tên luật riêng trong tệp cờ**, nhưng mẫu `check_report.md` không có dòng này. Nếu xuất hiện thì thêm dòng.
5. **Hai người sửa cùng một tệp.** Mỗi tệp một chủ theo mục 2, `git pull --rebase` trước khi push, chỉ P2 tạo tag.

Trên Windows, nếu lệnh in tiếng Việt báo `UnicodeEncodeError` thì chạy dòng này trước:

```powershell
$env:PYTHONUTF8 = "1"
```

## 6. Chốt trước mỗi mốc

- [ ] **Phút 15:** `TEAM.md` đủ 5 MSSV, không còn `...`; checkpoint `team` không còn dòng ✗.
- [ ] **Phút 40:** 6 ngưỡng, mỗi ngưỡng một lý do có con số.
- [ ] **Phút 80:** không quá 30 lượt, mọi lượt đủ `reason` và `finding`; tag `lock-d27` đã thấy trên GitHub.
- [ ] **Phút 95:** `flags_holdout.csv` chạy một lần, ngưỡng không đổi từ tag.
- [ ] **Phút 135:** 15 dòng QC, mọi Hold/Rework có điều kiện; 5 báo cáo cá nhân; `present.pdf` không có ảnh dữ liệu.
- [ ] **Sau buổi:** mở URL fork ở cửa sổ ẩn danh xem được; cả 5 người đã nộp LMS.
