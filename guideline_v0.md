# Guideline v0 — Road/SVM

Phạm vi: 10 clip, 20 frame/clip, 5 fps, rộng 1280 px. Không gán xe/người.

| Class | Hình học và thuộc tính | Quy tắc và ca khó |
|---|---|---|
| **lane** | Polyline; marking_type: single/double; color: yellow/white/unknown. | Single: 1 polyline. Double: 2 polylines song song, mỗi nét sơn một polyline. Nét đứt: mỗi đoạn sơn là một track riêng. Chỉ vẽ phần sơn nhìn thấy; không nối qua khoảng trống, không kéo ra ngoài mép ảnh. Bị che: dừng ở mép vùng che, bật occluded; nối lại ID nếu xuất hiện lại trong ≤5 frame và nhận diện chắc. Màu unknown nếu sơn mờ/không phân biệt được. c02 mờ, c07 bị xe che, c09–c10 thiếu sáng/nhòe. |
| **drivable** | Polygon; route_role: direct/alternative. | Direct là phần đường tiếp tục theo hướng xe đang đi; alternative là nhánh rẽ/đường nối khác tại giao lộ. Nếu không xác định được nhánh, ghi edge case. Vẽ mặt đường nhìn thấy; loại vỉa hè, dải phân cách, quầy hàng. c02 đường hẹp, c06 lối chợ, c04 đường đèo. |
| **crosswalk** | Polygon tạm; vẽ từng vạch sơn, không tô asphalt giữa các vạch. | c05, c09 ban đêm dễ lóa/nhòe; chỉ gán phần nhận diện được. Hình học cần đối chiếu Road v2.0. |
| **traffic_light** | Box mỗi đầu đèn độc lập; view: front/side/unknown; color: red/yellow/green/unknown. | Front: mặt đèn nhìn rõ; side: nhìn nghiêng nhưng nhận diện được; unknown: không xác định chắc. Màu là tín hiệu đang sáng; dùng unknown nếu không thấy rõ màu do đèn tắt, bị che, lóa hoặc nhòe. Số đếm ngược không phải màu; giữ ID khi màu đổi. c05 có nhiều đầu đèn/trạng thái; c01 chói; c08 bị che. |
| **traffic_sign** | Box mỗi mặt biển; view: front/side/unknown; group theo Road v2.0. | Front/side/unknown theo hướng nhìn và độ nhận diện của mặt biển. Chỉ gán biển giao thông, không gán biển cửa hàng/quảng cáo. Biển xa hoặc bị che thì không đoán group; ghi edge case. c07–c08 gần đèn, c10 biển xa. |

**Quy tắc track:** Giữ ID cho cùng vật. Vật bị che: vẽ phần thấy được, bật occluded; giữ ID tối đa 5 frame nếu chắc chắn cùng vật, nếu không thì kết thúc track và ghi edge case. Dùng keyframe/nội suy, rà đủ 20 frame.

**Giá trị thuộc tính:** Các giá trị lane và view/color theo bảng trên; group của traffic_sign cần lấy từ Road v2.0, tài liệu này chưa có trong repo. Ngưỡng 5 frame và hình học crosswalk là quy ước tạm.

## Xuất nhãn

Sau khi gán và review, vào task → Actions → Export task dataset → chọn COCO 1.1, tải ZIP. Xuất riêng từng clip; c01/c02 giữ riêng theo annotator.

Lưu ý: tài liệu CVAT hiện liệt kê COCO 1.0; nếu menu không có 1.1, ghi lại đúng phiên bản được CVAT cung cấp.
