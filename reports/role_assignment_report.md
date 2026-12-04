# Báo cáo phân vai trò - Lab Day 20

**Ngày:** 2026-12-04  
**Trạng thái:** Bản phân công theo thông tin guideline owner; các điểm cần xác nhận được ghi riêng bên dưới.

## Căn cứ phân vai

`Lab_Day_20.html` mô tả nhóm 5 người gồm 3 annotator, 1 reviewer và 1 guideline owner. Ở Round 1, các annotator gán độc lập trên cùng 2 clip overlap khó, không trao đổi với nhau cho đến Task 5. Reviewer kiểm chéo, chốt `team-gold` và làm QC; guideline owner giữ guideline và changelog. Task 6 yêu cầu đổi vai cho Round 2.

Tên và mã học viên bên dưới lấy theo phân công của guideline owner, không lấy từ HTML.

## Phân công Round 1

| Vai trò | Thành viên | Mã học viên | Clip được nêu trong phân công | Trách nhiệm chính |
|---|---|---|---|---|
| Guideline owner | Bạn | Chưa cung cấp | Không có clip riêng được nêu | Giữ guideline v0/v1 và changelog; tổng hợp form/edge case; quản lý tên file, thư mục và Sheet; cập nhật v1 sau khi đề xuất được coach duyệt. |
| Annotator | Trần Xuân Bắc | 2A202603132 | c04, c05, c07 | Gán độc lập, xuất nhãn từng clip và ghi ca khó có bằng chứng. |
| Annotator | Nguyễn Minh Nam Hải | 2A202603076 | c01, c02, c03 | Gán độc lập, xuất nhãn từng clip và ghi ca khó có bằng chứng. |
| Annotator | Hà Tiến Trịnh | Chưa biết | c07, c09 | Gán độc lập, xuất nhãn từng clip và ghi ca khó có bằng chứng. Bổ sung mã học viên trước khi chốt tên file/thư mục. |
| Reviewer | Nguyễn An Phú | 2A202603037 | Clip kiểm chéo chưa nêu | So sánh overlap, chốt `team-gold`, kiểm tra mẫu QC2 và nguồn dữ liệu; gửi bằng chứng/đề xuất cho guideline owner. |

Tên clip được chuẩn hoá thành hai chữ số (`c01`–`c10`) để khớp tên thư mục hiện có.

## Overlap và bàn giao

- HTML yêu cầu chọn 2 clip khó nhất: ít nhất một giao lộ có đèn và một đoạn vạch mờ hoặc bị xe máy che nhiều. Mỗi annotator cần có một bản độc lập cho từng clip overlap.
- HTML không chỉ định mã clip. `guideline_v1.md` hiện ghi c01 và c02 là overlap; dùng c01/c02 làm cặp tạm thời cho đến khi xác nhận chúng đáp ứng tiêu chí chọn clip trong HTML.
- Trong danh sách bạn gửi, c01/c02 chỉ xuất hiện dưới Hải. Xác nhận Bắc và Hà cũng có bản riêng cho cả hai clip nếu c01/c02 là cặp overlap dùng chung. Nếu các danh sách là clip riêng, hãy ghi overlap trong một mục phân công chung riêng.
- c07 xuất hiện trong phân công của cả Bắc và Hà. Ghi nhận đây là lượt gán trùng giữa hai người; xác nhận đó là overlap phụ có chủ đích hay lỗi ghi danh sách. Không tính c07 là overlap chung của cả nhóm nếu các annotator còn lại không có bản.
- Reviewer so các bản theo cùng frame và đối tượng, không dựa vào số `track ID` của từng người. Lưu file gốc riêng; reviewer tạo một bản `team-gold` sau khi thống nhất.
- Không thảo luận về nhãn overlap trước Task 5. Với mọi bất đồng, ghi clip, frame, cách gán của từng annotator và loại A–D.

## Bàn giao guideline

Reviewer chuẩn bị bằng chứng, phân loại bất đồng và có thể đề xuất câu quy tắc cụ thể. Thay đổi thuộc loại B/C đi qua form và chờ coach duyệt; guideline owner cập nhật guideline v1 và changelog, mỗi dòng ghi mã form. Reviewer kiểm lại các nhãn bị ảnh hưởng ở Round 2 theo guideline đã duyệt.

## Việc cần chốt

1. Xác nhận cặp overlap chính và kiểm tra đủ bản độc lập của từng annotator cho cả hai clip.
2. Xác nhận c07 là phân công trùng có chủ đích hay cần sửa danh sách.
3. Bổ sung mã học viên của Hà Tiến Trịnh.
4. Lập phân vai Round 2 riêng theo yêu cầu đổi vai của HTML.
