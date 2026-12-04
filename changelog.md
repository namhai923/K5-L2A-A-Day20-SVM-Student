# CHANGELOG

## v1 — 2026-12-04

- Giữ nguyên bản hướng dẫn gọn ban đầu tại `guideline_v0.md`.
- Tách bản trình bày đầy đủ thành `guideline_v1.md`, sắp xếp theo phạm vi, taxonomy, định nghĩa class, quy tắc hình học, ca khó, review và xuất nhãn.
- Làm rõ cách vẽ lane single/double, vạch đứt, vùng bị che; quy tắc box, polygon và polyline.
- Bổ sung checklist và tiêu chí reviewer để thống nhất nhãn giữa các annotator.
- Giữ các quy ước tạm của v0: crosswalk polygon và ngưỡng nối ID tối đa 5 frame; cần cập nhật nếu Road v2.0 quy định khác.
- Ghi chú xuất COCO 1.1; nếu CVAT không có tùy chọn này thì lưu đúng phiên bản CVAT cung cấp.

## Xuất PDF - 2026-12-04

- Xuất guideline v0 và v1 thành `output/pdf/guideline_v0.pdf` và `output/pdf/guideline_v1.pdf`.
- Giữ các file Markdown làm bản nguồn có thể chỉnh sửa.

## Làm rõ import prelabel - 2026-12-04

- Bổ sung luồng import track vào task video bằng **CVAT for video 1.1**.
- Phân biệt import prelabel với export nhãn cuối bằng COCO 1.1.
- Ghi rõ CVAT thay thế nhãn đang có khi upload để annotator kiểm tra hoặc sao lưu trước.
