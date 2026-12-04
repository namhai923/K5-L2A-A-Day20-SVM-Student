# ANNOTATION GUIDELINE — V1
## Bounding Box, Polygon & Polyline

Student Annotation Guideline · CVAT · Version 1

| Hạng mục | Thông tin |
|---|---|
| Dữ liệu | 10 clip c01–c10; 20 frame/clip; 5 fps; rộng 1280 px |
| Công cụ | CVAT |
| Phạm vi | lane, drivable, crosswalk, traffic_light, traffic_sign |
| Nguyên tắc | Theo taxonomy; ca chưa rõ phải ghi lại để reviewer chốt |

## 1. Phạm vi và dữ liệu

Gán nhãn các phần tử đường trong `data/frames/`. c01 và c02 là clip overlap, mỗi annotator làm một bản riêng. Không gán xe, người đi bộ, road_curb, stop_line, road_arrow hoặc road_text trong batch này.

## 2. Taxonomy và shape bắt buộc

| Class | Shape | Thuộc tính trong CVAT |
|---|---|---|
| lane | Polyline | marking_type: single/double; color: yellow/white/unknown |
| drivable | Polygon | route_role: direct/alternative |
| crosswalk | Polygon | Không có thuộc tính |
| traffic_light | Bounding box | view: front/side/unknown; color: red/yellow/green/unknown |
| traffic_sign | Bounding box | view: front/side/unknown; group: prohibitory/warning/mandatory/indication/auxiliary/unknown |

Không tự tạo class hoặc giá trị thuộc tính mới. `unknown` dùng khi có đủ bằng chứng về đối tượng nhưng không xác định được thuộc tính.

## 3. Định nghĩa class và thuộc tính

| Thuộc tính | Quy tắc |
|---|---|
| lane.marking_type | single là một nét sơn; double là hai nét sơn song song. Double được vẽ thành hai polyline, mỗi nét một polyline. |
| lane.color | Chọn yellow hoặc white theo màu vạch. Chọn unknown nếu vạch quá mờ, lóa hoặc không thuộc hai màu này. |
| drivable.route_role = direct | Mặt đường xe đang đi hoặc có thể tiếp tục đi mà không đổi làn hay hướng. |
| drivable.route_role = alternative | Phần đường cùng chiều có thể chọn đi vào nhưng cần chuyển làn hoặc chọn nhánh. Không gán đường ngược chiều là alternative. |
| traffic_light.view / traffic_sign.view | front: mặt đèn/biển nhìn rõ; side: nhìn nghiêng nhưng vẫn nhận diện được; unknown: không xác định chắc. |
| traffic_light.color | Gán màu tín hiệu đang sáng. Dùng unknown nếu đèn tắt, bị che, lóa hoặc nhòe đến mức không phân biệt được. Số đếm ngược không phải màu. |
| traffic_sign.group | Chọn nhóm biển theo taxonomy ở trên. Không đọc hoặc đoán nhóm khi biển quá xa, mờ hay bị che. |

## 4. Quy tắc Bounding Box

- Vẽ box sát mặt từng đầu đèn hoặc từng biển; không đưa cột, giá đỡ hay nền không cần thiết vào box.
- Mỗi đầu đèn độc lập một box. Nếu nhiều bóng thuộc cùng một đầu đèn, dùng chung box và gán màu của tín hiệu đang sáng. Giữ ID khi màu đổi.
- Chỉ gán biển giao thông chính thức; bỏ biển cửa hàng, logo và quảng cáo. Biển phụ chỉ gán theo taxonomy nếu nhận diện được.
- Box có thể chồng lấn khi các đối tượng nằm gần nhau. Khi bị vật thể che, đánh dấu occluded và chỉ vẽ phần có bằng chứng. Khi bị cắt ở mép ảnh, dừng box tại biên frame; không vẽ phần nằm ngoài ảnh.

## 5. Quy tắc Polygon và Polyline

### 5.1 Polygon — Drivable

Vẽ vùng mặt đường nhìn thấy mà xe có thể sử dụng. Loại vỉa hè, dải phân cách, quầy hàng và vật dụng ven đường. Ở hẻm/chợ, bám ranh giới lối xe chạy; không suy diễn phần bị che.

### 5.2 Polygon — Crosswalk

Vẽ phần vạch qua đường nhìn thấy; không tô khoảng asphalt giữa các vạch. Hình học này là quy ước v0 và cần đối chiếu Road v2.0 nếu tài liệu quy định khác.

### 5.3 Polyline — Lane marking

- Vẽ theo tim nét sơn. Single dùng một polyline; double dùng hai polyline song song, mỗi nét sơn một polyline.
- Với vạch đứt, vẽ từng đoạn sơn riêng; không nối qua khoảng trống không có sơn. Không gán bó vỉa vật lý thành lane.
- Kết thúc nét nơi vạch không còn bằng chứng thị giác hoặc chạm mép ảnh; không kéo dài ra ngoài frame.
- Nếu xe che vạch, dừng ở mép vùng che và đánh dấu occluded. Nối lại ID khi vạch xuất hiện trong tối đa 5 frame và nhận diện chắc chắn; nếu không, kết thúc track và ghi ca khó.

## 6. Ca khó trong dữ liệu

| Clip | Tình huống | Cách xử lý v0 |
|---|---|---|
| c02, c07 | Vạch mờ hoặc bị xe máy/ô tô che | Chỉ vẽ đoạn thấy rõ; không nối qua khoảng trống sơn hoặc vùng khuất. |
| c04 | Đường đèo, ranh mặt đường sát lề | Polygon dừng tại ranh mặt đường nhìn thấy; không gán bó vỉa thành lane. |
| c05, c08 | Nhiều đầu đèn, đếm ngược, ánh sáng đêm | Tách box theo đầu đèn; gán màu tín hiệu, không gán màu theo số đếm. |
| c06 | Lối đi xuyên chợ | Drivable theo lối xe chạy; loại quầy hàng, vỉa hè và đồ bày bán. |
| c07, c08, c10 | Biển xa, bị che hoặc cạnh biển hiệu cửa hàng | Chỉ gán biển giao thông; nếu không rõ nhóm thì dùng unknown hoặc ghi issue. |
| c05, c09 | Vạch qua đường ban đêm, lóa/nhòe | Chỉ vẽ phần vạch còn nhận diện được; không tô vùng suy đoán. |

## 7. Ca chưa rõ và cách gửi review

Ghi mỗi issue gồm: clip, frame, class, mô tả điểm chưa rõ, thuộc tính/ranh giới đang phân vân và cách gán đề xuất. Dùng các loại `UNCERTAIN_BOUNDARY`, `ATTRIBUTE_CHECK` hoặc `LOW_VISIBILITY`. Không tự thống nhất quy tắc mới bằng lời; reviewer chốt rồi cập nhật guideline.

## 8. Checklist trước khi submit

- [ ] Đúng class và shape; không thêm class ngoài scope.
- [ ] Lane có marking_type/color; đèn có view/color; biển có view/group.
- [ ] ID ổn định qua frame; không nối qua khoảng vạch vốn không sơn.
- [ ] Polygon/polyline chỉ theo phần có bằng chứng; ca khó đã ghi issue.
- [ ] Đã rà đủ 20 frame của mỗi clip.

## 9. Tiêu chí reviewer

| Hạng mục | Reviewer kiểm tra |
|---|---|
| Taxonomy | Class, shape và giá trị thuộc tính đúng schema |
| Geometry | Box sát đối tượng; polygon/polyline theo phần nhìn thấy |
| Consistency | Cùng tình huống được gán thống nhất qua frame và annotator |
| Escalation | Ca chưa có quy tắc đã được ghi issue để chốt |

## 10. Import prelabel và xuất nhãn

### 10.1. Import prelabel có track

Với prelabel dạng track, mở task video tương ứng → Actions → Upload annotations → chọn **CVAT for video 1.1** → tải file XML. Task phải khớp thứ tự và số frame, đồng thời có class/attribute tương ứng. CVAT thay thế nhãn hiện có khi upload; chỉ tiếp tục khi task chưa có nhãn cần giữ hoặc đã sao lưu.

### 10.2. Export nhãn đã review

Sau review, vào task → Actions → Export task dataset → chọn **COCO 1.1** và tải ZIP. Xuất riêng từng clip; c01/c02 giữ file riêng theo annotator. Tài liệu CVAT hiện liệt kê COCO 1.0; nếu menu không có 1.1, ghi đúng phiên bản CVAT cung cấp.
