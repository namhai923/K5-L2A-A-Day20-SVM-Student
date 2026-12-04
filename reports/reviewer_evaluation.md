# Phiếu reviewer: đánh giá annotator và hỗ trợ cập nhật guideline

## 1. Mục đích và phạm vi

Phiếu này giúp reviewer đánh giá gói nhãn của từng annotator theo ba trạng thái **Hold / Rework / Release**, so sánh bản overlap, ghi lại bất đồng và cung cấp bằng chứng để guideline owner cập nhật guideline.

Trạng thái ở phiếu này áp dụng cho phần việc của từng annotator. Quyết định chính thức cho toàn bộ nhóm vẫn được ghi riêng trong `decision.md` theo QC2 của Lab Day 20. Không sửa hoặc ghi đè file export gốc; tạo bản đã chỉnh và `team-gold` riêng.

## 2. Quy trình review

1. **Kiểm tra đầu vào:** xác nhận đúng clip, đủ 20 frame, đúng thứ tự, file mở được và có nguồn/giấy phép hoặc đồng ý sử dụng.
2. **Kiểm overlap Round 1:** so các bản độc lập trên cùng 2 clip và cùng frame. Ghép đối tượng theo class, vị trí và diễn tiến; không dùng `track ID` làm khóa ghép duy nhất.
3. **Đo đồng thuận v0:** dùng cùng phương pháp trên hai clip overlap. Đo trên toàn bộ clip hoặc tính tay trên 10 frame cách đều (5 frame mỗi clip). Ghi F1 theo lớp, độ lệch đường vạch, Cohen's kappa, ID switch và flicker; chọn 3 điểm đồng thuận thấp nhất để xử lý.
4. **Phân loại bất đồng:** ghi từng ca vào edge-case log theo A–D. Mỗi ca cần clip, frame, mô tả và cách gán của từng annotator.
5. **Gửi đề xuất guideline:** lập ít nhất 3 form có bằng chứng, quy tắc hiện tại, vấn đề, câu quy tắc đề xuất và ảnh hưởng đến nhãn. Coach duyệt `Approve`, `Reject` hoặc `Need info`.
6. **Cập nhật và Round 2:** guideline owner cập nhật v1/changelog sau khi đề xuất được duyệt. Theo phân vai Round 2, sửa các track bị ảnh hưởng; reviewer so lại cùng overlap clips bằng cùng chỉ số, chốt `team-gold` và báo cáo v0 → v1.
7. **QC2 và quyết định:** kiểm mẫu ít nhất 60 nhãn trên các clip riêng ở cấp nhóm; kiểm thêm QCD-25…27 trên toàn bộ `sources.csv` và `frames/`. Ghi số liệu, trạng thái và rủi ro còn lại.

> Mốc 60 là yêu cầu mẫu cấp nhóm, không phải 60 nhãn cho từng annotator. Nếu mẫu nhóm chưa đủ 60, lấy thêm mẫu trước khi ra quyết định cuối.

Thư mục overlap hiện có 5 ZIP cho mỗi clip c06/c08: `2A202603037`, `2A202603076`, `2A202603132`, `2A202603154`, `2A202603205`. Metadata xác nhận `2A202603154` là Hà Tiến Trịnh và `2A202603076` là Nguyễn Minh Nam Hải; `2A202603205` là Kiều Quang Trường, guideline owner. Ghi round/role cho từng export và tính IAA riêng cho Round 1, Round 2.

## 3. Chỉ số và mã QC cần ghi

| Chỉ số/mã | Cách dùng khi review |
|---|---|
| F1 theo lớp | Ghép nhãn khi IoU ≥ 0,5 rồi tính precision/recall/F1. Dùng để tìm lớp hoặc clip có bất đồng; gần 1 là giống nhau. |
| Cohen's kappa | Đo đồng thuận thuộc tính sau khi trừ phần giống do ngẫu nhiên. ≥ 0,8 là tốt; < 0,6 là tín hiệu cần xem lại quy tắc. |
| Độ lệch đường vạch | Khoảng cách trung bình giữa hai annotator; ngưỡng tham chiếu của bài lab là ≤ 5 px. |
| ID switch | Ghi số lần một vật bị đổi ID giữa các frame hoặc hai annotator gán ID khác nhau cho cùng vật. |
| Flicker | Ghi lần thuộc tính đổi qua hai frame liền nhau dù cảnh thực tế không đổi. |
| QCV-21 / QCV-22 / QCV-24 | Lỗi chính: tính liên tục và tách biệt ID; thuộc tính không flicker; vòng đời track và đánh dấu occluded. |
| QCV-23 | Lỗi nhẹ: hình vẽ giật giữa hai frame (nhảy >10 px mà không do vật chuyển động). |
| QCD-25 | Lỗi nặng về nguồn: thiếu thông tin thì Hold đến khi bổ sung; nguồn không được phép thì loại clip. |
| QCD-26 | Lỗi chính về quyền riêng tư: ảnh chia sẻ ra ngoài thư mục nhóm phải làm mờ biển số/mặt người và che GPS. |
| QCD-27 | Lỗi nhẹ về quy cách: đủ 20 frame, rộng 1280 px, đúng tên/thứ tự và không trùng frame. |

Tiêu chí điểm chất lượng nhãn dùng F1 so với `team-gold`: F1 ≤ 0,50 nhận 0 điểm; F1 ≥ 0,85 nhận đủ điểm; ở giữa tính theo tỷ lệ. Đây là tiêu chí điểm, không thay thế quy tắc QC2 để ra Hold/Rework/Release.

## 4. Trạng thái đánh giá annotator

Áp dụng theo thứ tự dưới đây và ghi lý do kèm số liệu.

### Hold

- Thiếu thông tin nguồn/giấy phép hoặc đồng ý sử dụng thuộc QCD-25; giữ đến khi bổ sung.
- Còn ca chưa rõ đang chờ coach duyệt.
- Thiếu dữ liệu đầu vào làm reviewer chưa thể kết luận; ghi rõ mục còn thiếu và người chịu trách nhiệm bổ sung.

### Rework

- Có ít nhất 1 lỗi nặng trong mẫu QC; ngoại lệ là QCD-25 do thiếu thông tin nguồn, trường hợp đó dùng Hold.
- Tỷ lệ lỗi chính **vượt 5%** số nhãn đã kiểm.
- Nguồn không được phép: loại clip đó, ghi ảnh hưởng đến phạm vi dữ liệu và kiểm lại gói sau khi xử lý.

### Release

- Mẫu QC cấp nhóm đã đủ ít nhất 60 nhãn.
- Không còn lỗi nặng; tỷ lệ lỗi chính ≤ 5%; QCD-25…27 đã được xử lý.
- Không còn ca đang chờ coach duyệt.
- Ghi rõ lỗi nhẹ còn lại và lý do chúng không chặn bàn giao.

## 5. Phân loại bất đồng và hành động

| Loại | Định nghĩa | Hành động reviewer |
|---|---|---|
| A | Một annotator gán sai | Xác định nhãn đúng theo guideline, yêu cầu sửa annotation; không đề xuất đổi guideline chỉ vì lỗi cá nhân. |
| B | Quy tắc chưa rõ, có ít nhất hai cách hiểu | Ghi cả hai cách hiểu và bằng chứng; đề xuất câu quy tắc cụ thể qua form. Sau khi coach duyệt, guideline owner cập nhật v1 và reviewer kiểm lại nhãn bị ảnh hưởng. |
| C | Hình quá mờ/khó, có thể hợp lý nếu không gán | Ghi frame và bằng chứng; đề xuất quy tắc xử lý khả năng quan sát/không gán để coach duyệt. |
| D | Lỗi dữ liệu: chữ in trên hình, chói nắng, kính bẩn, frame trùng do video gốc giật | Ghi vào `sources.csv`/edge-case log và vùng không gán; không thay clip sau 10:05. |

Chỉ B/C là cơ sở đề xuất sửa guideline. Reviewer giúp guideline owner bằng cách tổng hợp bằng chứng và dự thảo câu chữ; reviewer không tự công bố quy tắc mới. Coach duyệt form; guideline owner cập nhật bản chính và changelog sau khi được duyệt.

## 6. Bảng tổng hợp theo annotator

Điền một dòng cho mỗi annotator. Ghi số mẫu trên phần việc của người đó; mẫu QC2 tối thiểu 60 vẫn được tính ở cấp nhóm.

| Annotator | Mã học viên | Clip đã review | n mẫu | Lỗi nặng | Lỗi chính / % | F1 vs team-gold | Kappa | Lệch vạch (px) | ID switch / flicker | Ca chờ coach | Hold/Rework/Release | Lý do và việc tiếp theo |
|---|---|---|---:|---:|---:|---:|---:|---:|---|---|---|---|
| Trần Xuân Bắc | 2A202603132 | c04, c05, c07; overlap c06, c08 | 5 |  | polygon (driveable) đè lên vật thể khác / 100%, | N/A | N/A | N/A | False | N/A | Rework | chú ý chi tiết polygon để không lặp lại lỗi |
| Nguyễn Minh Nam Hải | 2A202603076 | c01, c02, c03; overlap c06, c08 | 5 |  | polygon (driveable) đè lên vật thể khác / 100% | N/A | N/A | N/A | False | N/A | Rework | sửa lại do lỗi cẩu thả |
| Hà Tiến Trịnh | 2A202603154 | c10, c09; overlap c06, c08 | 4 | N/A | N/A | N/A | False | c09: lỗi crosswalk cần sửa; còn mở câu hỏi direct/alternative khi dashcam chạy giữa vạch phân cách hai làn cùng chiều | Rework | sửa crosswalk; giữ Hold riêng cho cách gán direct/alternative đến khi reviewer/coach chốt |

## 7. Mẫu ghi một bất đồng

- **Issue ID:**
- **Annotator(s):**
- **Clip / frame(s):**
- **Class / track reviewer đã ghép:**
- **Nhãn của từng người:**
- **Loại A/B/C/D:**
- **Bằng chứng từ frame/video:**
- **Quy tắc hiện hành:**
- **Đề xuất sửa annotation hoặc câu quy tắc:**
- **Ảnh hưởng (lớp, số track/frame cần rà lại):**
- **Form ID / trạng thái coach:**
- **Kết quả team-gold:**
- **Reviewer / ngày:**

## 8. Mẫu memo quyết định

- **Nhóm / ngày / guideline:** …
- **Dữ liệu:** … clip / … frame
- **Mẫu kiểm:** … nhãn (≥60 cấp nhóm) · lỗi nặng: … · lỗi chính: …% · lỗi nhẹ: … · lỗi QCD: …
- **Đồng thuận trên 2 overlap clips:** F1 … → … · kappa … → … · ID switch … → …
- **Quyết định:** Release / Hold / Rework — lý do: …
- **Rủi ro còn lại / người phụ trách / hạn xử lý:** …

## 9. Kết quả review các clip còn trống trong log lỗi

**Ngày review:** 2026-12-04 · **Guideline đối chiếu:** `guideline_v1.md` · **Log nguồn:** `Log lỗi.xlsx`, `Sheet1!A1:D15`.

Đã xem overview đủ 20 frame cho từng clip c02, c03, c04, c05, c07, c09, c10; mở full-resolution các frame đại diện tại vùng nghi vấn và kiểm tra class/shape/attribute trong CVAT XML. Đây là review một bản gán theo guideline, chưa phải phép đo đồng thuận với `team-gold`; chưa tính F1, kappa, độ lệch polyline hoặc tỷ lệ QC2 cấp nhóm. Workbook nguồn được giữ nguyên.

| Clip | Annotator theo log | Trạng thái đề xuất | Loại | Kết quả và bằng chứng | Việc tiếp theo |
|---|---|---|---|---|---|
| c02 | Nguyễn Minh Nam Hải · 2A202603076 | **Rework** | A | Polygon `drivable` lấn lên xe máy của camera, gồm cụm đồng hồ/điện thoại/gương và phần tay lái ở các frame đã kiểm tra. Track drivable chạy suốt 20 frame nên cần rà cả clip. | Vẽ lại vùng mặt đường có bằng chứng, loại phần thiết bị/xe của camera khỏi polygon ở frame 1–20. |
| c03 | Nguyễn Minh Nam Hải · 2A202603076 | **Hold** (chờ QC2 nhóm) | — | Chưa thấy lỗi guideline rõ trong overview và các frame mẫu. Các lane đứt được tách thành đoạn; class và thuộc tính bắt buộc có trong XML. | Không có rework riêng theo review này; chưa kết luận Release trước khi hoàn tất mẫu QC2 và kiểm nguồn cấp nhóm. |
| c04 | Trần Xuân Bắc · 2A202603132 | **Rework** | A | Các polygon `drivable` chồng lên thiết bị xe máy của camera: gương, điện thoại, cụm đồng hồ/tay lái. Thấy rõ ở frame 1 và 8; các track liên quan kéo dài gần như toàn clip. | Rà và cắt phần xe/thiết bị khỏi polygon `drivable` trên toàn bộ 20 frame; giữ ranh mặt đường nhìn thấy. |
| c05 | Trần Xuân Bắc · 2A202603132 | **Hold** (chờ QC2 nhóm) | — | Chưa thấy lỗi guideline rõ trong overview và frame mẫu. Các sọc crosswalk được tách riêng; box đèn bám theo mặt đèn nhìn thấy; thuộc tính bắt buộc có. | Không có rework riêng theo review này; chờ QC2 và kiểm nguồn cấp nhóm trước Release. |
| c07 | Trần Xuân Bắc · 2A202603132 | **Hold** (chờ QC2 nhóm) | — | Chưa thấy lỗi guideline rõ trong overview và frame mẫu. Polygon drivable bám phần đường và né các xe; thuộc tính hiện diện, trường hợp không rõ dùng `unknown`. | Không có rework riêng theo review này; chờ QC2 và kiểm nguồn cấp nhóm trước Release. |
| c09 | Hà Tiến Trịnh · 2A202603154 | **Rework**; giữ Hold cho câu hỏi còn mở | A + B | Polygon `crosswalk` tô liền cả vùng qua đường, gồm asphalt giữa các sọc sơn. Thấy rõ ở frame 9 và 18; kiểu polygon lặp ở những frame có crosswalk (frame 1–13 và 18–20), vi phạm mục 5.2. Reviewer trước đó cũng ghi nhận dashcam chạy giữa vạch phân cách hai làn cùng chiều, chưa rõ vùng nào là `direct`/`alternative`; đây là điểm B cần chốt. | Sửa crosswalk theo từng sọc sơn; ghi frame cụ thể cho câu hỏi lane role và giữ phần quyết định `direct`/`alternative` đến khi reviewer/coach thống nhất. |
| c10 | Hà Tiến Trịnh · 2A202603154 | **Hold** (cần chốt độ nhìn thấy) | C · `LOW_VISIBILITY` | Sáu track `traffic_sign` chỉ bắt đầu từ frame 14. Ở frame 1–13 có các bảng/đốm sáng xa phía trước nhưng chưa đủ chắc để kết luận tất cả đã là biển giao thông nhận diện được. Đây là điểm `LOW_VISIBILITY`, không kết luận là bỏ sót chắc chắn. | Reviewer xác định frame sớm nhất có bằng chứng nhận diện biển; nếu đã nhận diện được biển nhưng chưa rõ nhóm thì dùng `unknown`/ghi issue theo guideline. Ghi rõ quyết định trước khi Release. |

### Tổng hợp theo annotator trong phạm vi review này

- **Nguyễn Minh Nam Hải — Rework:** sửa c02; c03 chưa thấy lỗi cụ thể nhưng vẫn chờ QC2 nhóm.
- **Trần Xuân Bắc — Rework:** sửa c04; c05 và c07 chưa thấy lỗi cụ thể nhưng vẫn chờ QC2 nhóm.
- **Hà Tiến Trịnh — Rework:** sửa crosswalk c09; giữ Hold riêng cho cách gán `direct`/`alternative` ở c09 và thời điểm biển c10 đủ nhận diện.

Workbook và bảng reviewer hiện ghi c10 cho mã `2A202603154`, trong khi `role_assignment_report.md` vẫn liệt kê Trịnh ở c07/c09. Review c10 ở đây theo người/mã trong workbook; cần đồng bộ danh sách phân công trước khi chốt roster. Workbook cũng chưa có dòng cho câu hỏi `direct`/`alternative` ở c09; cần thêm frame cụ thể từ reviewer vào log.

### Hỗ trợ cập nhật guideline

Lỗi chồng polygon ở c02/c04 và hình học crosswalk c09 thuộc loại A: sửa annotation theo quy tắc hiện hành. c09 còn một bất đồng loại B về cách xác định `direct` khi xe camera chạy giữa vạch hai làn cùng chiều; cần frame cụ thể và quyết định coach trước khi áp dụng. Dự thảo để coach xem xét: “Khi xe camera nằm trên vạch phân làn, gán `direct` cho làn theo hướng đi tiếp thể hiện rõ qua quỹ đạo phía trước; làn cùng chiều kế bên cần chuyển làn mới vào là `alternative`. Nếu không xác định chắc làn theo quỹ đạo, ghi `UNCERTAIN_BOUNDARY` và giữ Hold để reviewer/coach chốt.” c10 là ca C về ngưỡng nhận diện biển ở xa. Dự thảo để coach xem xét: “Bắt đầu track ở frame đầu tiên đủ bằng chứng xác định là biển giao thông. Trước ngưỡng đó không gán; khi đã nhận diện được biển nhưng chưa rõ nhóm, dùng `group=unknown` và ghi `LOW_VISIBILITY`.” Chờ coach duyệt trước khi guideline owner cập nhật bản chính.

