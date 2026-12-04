# CHANGELOG

## v1 — 2026-12-04

- Giữ nguyên bản hướng dẫn gọn ban đầu tại `guideline_v0.md`.
- Tách bản trình bày đầy đủ thành `guideline_v1.md`, sắp xếp theo phạm vi, taxonomy, định nghĩa class, quy tắc hình học, ca khó, review và xuất nhãn.
- Làm rõ cách vẽ lane single/double, vạch đứt, vùng bị che; quy tắc box, polygon và polyline.
- Bổ sung checklist và tiêu chí reviewer để thống nhất nhãn giữa các annotator.
- Giữ các quy ước tạm của v0: crosswalk polygon và ngưỡng nối ID tối đa 5 frame; cần cập nhật nếu Road v2.0 quy định khác.
- Hướng dẫn import annotations bằng CVAT 1.1 và export bằng CVAT for video 1.1.

## Xuất PDF - 2026-12-04

- Xuất guideline v0 và v1 thành `output/pdf/guideline_v0.pdf` và `output/pdf/guideline_v1.pdf`.
- Giữ các file Markdown làm bản nguồn có thể chỉnh sửa.

## Cập nhật định dạng import/export - 2026-12-04

- Đặt định dạng import annotations là **CVAT 1.1**.
- Đặt định dạng export annotations đã review là **CVAT for video 1.1**.
- Ghi rõ CVAT thay thế nhãn đang có khi upload để annotator kiểm tra hoặc sao lưu trước.
- Cập nhật `output/pdf/guideline_v1.pdf` để đồng bộ với bản Markdown.

## Cập nhật overlap và mã học viên - 2026-12-04

- Đồng bộ c06/c08 thành cặp clip overlap theo thư mục export hiện có.
- Chuẩn hoá tên file overlap của Nguyễn Minh Nam Hải từ `2A20260376.zip` thành `2A202603076.zip`.
- Bổ sung mã 2A202603154 cho Hà Tiến Trịnh theo metadata của overlap export.
