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
| Trần Xuân Bắc | 2A202603132 | c04, c05, c07; overlap c06, c08 | 5 |  | polygon `drivable` đè lên vật thể khác / 100% (trước sửa) | N/A | N/A | N/A | False | N/A | Release* | Guideline owner xác nhận các mục rework đã sửa và hoàn thành; giữ số liệu ban đầu làm lịch sử. |
| Nguyễn Minh Nam Hải | 2A202603076 | c01, c02, c03; overlap c06, c08 | 5 |  | polygon `drivable` đè lên vật thể khác / 100% (trước sửa) | N/A | N/A | N/A | False | N/A | Release* | Guideline owner xác nhận các mục rework đã sửa và hoàn thành; giữ số liệu ban đầu làm lịch sử. |
| Hà Tiến Trịnh | 2A202603154 | c10, c09; overlap c06, c08 | 4 | N/A | N/A | N/A | False | c09: crosswalk đã sửa; làn phải mặc định `direct`; ghi chú biển c10 để bổ sung sau | Release* | Rework hoàn tất theo xác nhận guideline owner; ghi chú biển c10 được để lại cho đợt sau. |

`*` Trạng thái Release ở đây ghi nhận hoàn tất các mục trong report theo xác nhận của guideline owner; số lỗi trong bảng là số liệu trước sửa. Quyết định Release chính thức cấp nhóm vẫn theo mẫu QC2 tối thiểu 60 nhãn và các bước QCD trong mục 2.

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

**Cập nhật hoàn tất:** theo chỉ đạo của guideline owner ngày 2026-12-04, các rework c02, c04, c09 được ghi nhận đã sửa và hoàn thành. Trạng thái dưới đây đã cập nhật theo chỉ đạo; chưa nhận export mới để reviewer kiểm lại sau sửa. Với c09, làn bên phải theo hướng di chuyển mặc định là `direct`; làn cùng chiều bên cạnh là `alternative`. Ghi chú biển c10 được hoãn sang đợt sau và không chặn trạng thái hiện tại.

| Clip | Annotator theo log | Trạng thái đề xuất | Loại | Kết quả và bằng chứng | Việc tiếp theo |
|---|---|---|---|---|---|
| c02 | Nguyễn Minh Nam Hải · 2A202603076 | **Release** (đã sửa theo xác nhận owner) | A · đã đóng | Lỗi cũ: polygon `drivable` lấn lên xe máy của camera, gồm cụm đồng hồ/điện thoại/gương và phần tay lái; track chạy suốt 20 frame. | Ghi rework hoàn tất theo xác nhận guideline owner; export sau sửa chưa được reviewer kiểm lại trong lượt này. |
| c03 | Nguyễn Minh Nam Hải · 2A202603076 | **Release** (clip-level) | — | Chưa thấy lỗi guideline rõ trong overview và các frame mẫu. Các lane đứt được tách thành đoạn; class và thuộc tính bắt buộc có trong XML. | Không còn Hold riêng cho clip; đưa vào tổng mẫu QC2 cấp nhóm. |
| c04 | Trần Xuân Bắc · 2A202603132 | **Release** (đã sửa theo xác nhận owner) | A · đã đóng | Lỗi cũ: polygon `drivable` lấn lên gương, điện thoại, cụm đồng hồ/tay lái của xe máy camera; thấy rõ ở frame 1 và 8, track kéo dài gần toàn clip. | Ghi rework hoàn tất theo xác nhận guideline owner; export sau sửa chưa được reviewer kiểm lại trong lượt này. |
| c05 | Trần Xuân Bắc · 2A202603132 | **Release** (clip-level) | — | Chưa thấy lỗi guideline rõ trong overview và frame mẫu. Các sọc crosswalk được tách riêng; box đèn bám theo mặt đèn nhìn thấy; thuộc tính bắt buộc có. | Không còn Hold riêng cho clip; đưa vào tổng mẫu QC2 cấp nhóm. |
| c07 | Trần Xuân Bắc · 2A202603132 | **Release** (clip-level) | — | Chưa thấy lỗi guideline rõ trong overview và frame mẫu. Polygon drivable bám phần đường và né các xe; thuộc tính hiện diện, trường hợp không rõ dùng `unknown`. | Không còn Hold riêng cho clip; đưa vào tổng mẫu QC2 cấp nhóm. |
| c09 | Hà Tiến Trịnh · 2A202603154 | **Release** (đã sửa theo xác nhận owner) | A + B · đã đóng | Lỗi cũ: polygon `crosswalk` tô cả asphalt giữa các sọc (thấy ở frame 9, 18; pattern ở frame 1–13, 18–20). Câu hỏi `direct`/`alternative` được chốt: làn phải theo hướng đi là `direct`; làn cùng chiều bên cạnh là `alternative`. | Ghi rework và quyết định lane-role hoàn tất theo xác nhận guideline owner; export sau sửa chưa được reviewer kiểm lại trong lượt này. |
| c10 | Hà Tiến Trịnh · 2A202603154 | **Release** (biển để note sau) | C · theo dõi sau | Sáu track `traffic_sign` bắt đầu từ frame 14; frame 1–13 có bảng/đốm sáng xa chưa đủ chắc để kết luận là biển giao thông nhận diện được. Không ghi đây là lỗi bỏ sót đã xác nhận. | Không chặn trạng thái hiện tại; bổ sung ghi chú về ngưỡng biển xa ở đợt sau. |

### Tổng hợp theo annotator trong phạm vi review này

- **Nguyễn Minh Nam Hải — Release*:** c02 được ghi nhận rework hoàn tất; c03 không có lỗi rõ.
- **Trần Xuân Bắc — Release*:** c04 được ghi nhận rework hoàn tất; c05 và c07 không có lỗi rõ.
- **Hà Tiến Trịnh — Release*:** c09 được ghi nhận rework hoàn tất và `direct` đã chốt theo quy ước bên phải; biển c10 được ghi chú cho đợt sau.

Workbook và bảng reviewer hiện ghi c10 cho mã `2A202603154`, trong khi `role_assignment_report.md` vẫn liệt kê Trịnh ở c07/c09. Review c10 ở đây theo người/mã trong workbook; cần đồng bộ danh sách phân công trước khi chốt roster. Workbook cũng chưa có dòng cho câu hỏi `direct`/`alternative` ở c09; cần thêm frame cụ thể từ reviewer vào log.

### Hỗ trợ cập nhật guideline

Lỗi chồng polygon ở c02/c04 và hình học crosswalk c09 thuộc loại A; guideline owner xác nhận rework đã hoàn tất. Bất đồng `direct`/`alternative` ở c09 đã được giải quyết theo quy ước của guideline owner: làn phải theo hướng đi là `direct`. Câu hỏi biển xa ở c10 được chuyển thành ghi chú theo dõi ở đợt sau, không còn Hold trong báo cáo này.

