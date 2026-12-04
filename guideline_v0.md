# Guideline v0 — Road/SVM

## Phạm vi và lớp được chọn

Bản này áp dụng cho 10 clip c01–c10 trong `data/`, mỗi clip 20 frame ở 5 fps. Chọn 5 lớp xuất hiện phù hợp với dữ liệu: `lane`, `drivable`, `crosswalk`, `traffic_light`, `traffic_sign`. Không gán xe máy, ô tô, người đi bộ hoặc người đi xe đạp.

| Class / hình học | Quy tắc gán nhãn v0 | Ca khó thấy trong clip và cách xử lý |
|---|---|---|
| **lane** — polyline | Vẽ theo tim phần vạch sơn phân làn nhìn thấy. Mỗi nét sơn liên tục là một instance; không nối qua khoảng trống vốn không sơn. Vạch mép sơn thuộc lane; bó vỉa vật lý không thuộc class này. | `c02`: vạch mờ/khó thấy trong hẻm; chỉ vẽ đoạn xác định được, không suy diễn. `c07`: xe tải và xe máy che vạch. `c09–c10`: ánh sáng đêm và nhòe chuyển động. Khi cùng nét sơn xuất hiện lại sau che khuất, giữ ID nếu nhận diện chắc chắn. |
| **drivable** — polygon | Tô phần mặt đường dành cho xe chạy, kể cả đường không có vạch. Vẽ theo ranh giới nhìn thấy của mặt đường; không gồm vỉa hè, dải phân cách, quầy hàng hay vật dụng ven đường. Chỉ tô phần nhìn thấy, không nội suy vùng bị vật che. | `c02`: đường hẹp, xe máy đỗ sát lề. `c06`: lối đi xuyên chợ; lấy mặt đường còn là lối xe chạy, bỏ quầy/đồ bày bán. `c04`: đường đèo, dùng mép mặt đường nhìn thấy làm ranh giới. |
| **crosswalk** — polygon đề xuất | Vẽ polygon cho từng vạch sơn trắng nhìn thấy; không tô phần asphalt giữa các vạch. Các vạch thuộc cùng một crossing giữ quan hệ/vị trí nhất quán giữa frame. | `c05`, `c09`: vạch qua đường ban đêm, dễ nhòe hoặc lóa đèn. Nếu không phân biệt được vạch với mặt đường thì ghi edge case; không tự đoán. Hình học polygon là đề xuất v0, cần khớp Road v2.0 nếu tài liệu quy định khác. |
| **traffic_light** — bounding box | Một box cho mỗi đầu đèn hướng độc lập; các bóng đèn trong cùng một đầu đèn dùng chung box. Gán thuộc tính màu theo tín hiệu đang sáng. Giữ ID khi màu đổi; không coi số đếm ngược là màu. | `c05`: nhiều đầu đèn gần nhau có thể hiển thị trạng thái khác nhau; tách theo đầu đèn. `c01`: đèn nhỏ, chói nắng. `c08`: đèn đêm có xe/người che. Nếu không xác định được màu ở frame đó, ghi edge case thay vì đoán. |
| **traffic_sign** — bounding box | Box quanh từng mặt biển báo giao thông chính thức; gán `group` theo taxonomy biển báo Việt Nam trong Road v2.0. Không gán biển hiệu cửa hàng, logo hoặc billboard. Không cần OCR nội dung chữ. | `c07–c08`: biển gần đèn và bị phương tiện che; `c10`: biển chỉ dẫn xa, khó đọc. Biển phụ đi kèm: chỉ tách/gán nhóm theo schema Road v2.0; nếu không rõ thì ghi edge case. |

## Quy tắc chung cho chuỗi frame

1. Cùng một vật thể giữ cùng ID qua các frame; kết thúc track khi vật ra khỏi hình hoặc không còn nhận diện được.
2. Khi phần tử đường bị xe/người che, vẽ phần nhìn thấy và bật `occluded`; không vẽ đoán xuyên qua vùng che. Ngưỡng tạm: giữ ID nếu vật xuất hiện lại trong tối đa **5 frame liên tiếp** (1 giây ở 5 fps) và nhận diện chắc chắn. Quá ngưỡng hoặc không chắc thì kết thúc track, tạo ID mới khi xuất hiện lại và ghi edge case.
3. Dùng keyframe và nội suy, sau đó rà toàn bộ 20 frame. Kiểm tra đường/vùng bị nhảy hơn 10 px giữa hai frame nếu không giải thích được bởi chuyển động camera.
4. Thuộc tính chỉ đổi khi cảnh thực sự đổi; không để màu đèn hoặc thuộc tính khác flicker do gán nhãn.
5. Nếu ảnh được đưa vào slide/form/bảng chia sẻ, làm mờ biển số, mặt người nhìn rõ và tọa độ GPS.

## Ca cần ghi vào edge-case log

| Clip/frame | Tình huống | Ghi nhận để nhóm chốt |
|---|---|---|
| `c02`, `c06` | Hẻm/hẻm chợ không có vạch rõ | Ranh giới mặt đường với vỉa hè/quầy hàng; vùng nào còn là drivable. |
| `c01`, `c02`, `c07`, `c08` | Xe máy/ô tô che phần tử đường | Vật nào được nối lại ID; trường hợp nào phải mở ID mới. |
| `c05`, `c08` | Nhiều đầu đèn, màu/đếm ngược, đèn ban đêm | Cách chia box theo đầu đèn và gán màu khi lóa/che. |
| `c07`, `c08`, `c10` | Biển giao thông cạnh biển cửa hàng hoặc ở xa | Xác định biển chính thức, nhóm biển và xử lý biển phụ. |
| `c05`, `c09` | Vạch qua đường ban đêm | Ranh giới từng vạch, mức nhòe/lóa còn đủ để gán. |

## Schema cần đối chiếu

Lab_Day_20.html yêu cầu dùng thuộc tính từ **Guideline Road v2.0**, nhưng tài liệu đó không có trong repo đã clone. Bản này dùng các thuộc tính nêu trong lab (`traffic_light.color`, `traffic_sign.group`) và chưa tự đặt giá trị cho `lane`, `drivable` hoặc `crosswalk`. Hình học `crosswalk` và ngưỡng che khuất 5 frame là quy ước tạm v0; cập nhật nếu Road v2.0 hoặc kết quả gán thử quy định khác.

## Kiểm kê dữ liệu đã xem

Repo có đủ 10 clip c01–c10 và 200 frame; mỗi clip đủ 20 frame, rộng 1280 px, không có frame trùng theo mã băm. c01 và c02 được đánh dấu overlap trong `sources.csv`. c02 cao 724 px; các clip còn lại cao 720 px.
