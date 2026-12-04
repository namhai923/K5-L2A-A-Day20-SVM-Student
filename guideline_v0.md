# Guideline v0 — Road/SVM

Phạm vi: 10 clip, mỗi clip 20 frame ở 5 fps, rộng 1280 px. Chọn 5 class:

| Class | Cách gán | Ca khó trong data |
|---|---|---|
| lane — polyline | Vẽ phần vạch sơn nhìn thấy; không nối qua khoảng sơn đứt. | c02 vạch mờ; c07 bị xe che; c09–c10 thiếu sáng/nhòe. |
| drivable — polygon | Vẽ mặt đường nhìn thấy; loại vỉa hè, quầy hàng và vật dụng ven đường. | c02 đường hẹp; c06 lối chợ; c04 ranh đường đèo. |
| crosswalk — polygon tạm | Vẽ phần vạch qua đường nhìn thấy, không tô khoảng asphalt. | c05, c09: ban đêm, lóa và nhòe. |
| traffic_light — box | Một box mỗi đầu đèn; gán màu đang sáng, giữ ID khi màu đổi. | c01 chói; c05 nhiều đầu đèn/đếm ngược; c08 bị che. |
| traffic_sign — box | Chỉ gán biển giao thông; nhóm theo Road v2.0, bỏ biển cửa hàng/quảng cáo. | c07–c08 biển gần đèn; c10 biển xa, khó đọc. |

**Quy tắc chung:** Giữ ID cho cùng vật. Khi bị che, đánh dấu occluded và chỉ giữ ID tối đa 5 frame nếu nhận diện chắc chắn; nếu không, ghi edge case. Dùng keyframe và nội suy, rà lại đủ 20 frame. Không gán xe/người.

**Cần xác nhận:** Road v2.0 chưa có trong repo; hình học crosswalk và ngưỡng 5 frame là quy ước tạm. Làm mờ biển số, mặt người và GPS trước khi chia sẻ ảnh.

Kiểm tra dữ liệu: đủ 200 frame, mỗi clip đủ 20 ảnh, rộng 1280 px, không trùng.

## Xuất nhãn

Sau khi gán và review xong, vào task → Actions → Export task dataset → chọn **COCO 1.1** và tải file ZIP. Xuất riêng từng clip; c01/c02 giữ file riêng theo từng annotator. Kiểm tra JSON có đủ class, hình học và track ID.

Lưu ý: tài liệu CVAT hiện liệt kê **COCO 1.0**, chưa thấy COCO 1.1. Nếu menu không có COCO 1.1, ghi lại đúng phiên bản được CVAT cung cấp.
