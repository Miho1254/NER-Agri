# Pilot gán nhãn NER v0.1

**Ngày rà 03/12/2026 · Corpus `raw-v1` · Một lượt gán và một lượt kiểm lại**

## Thiết kế mẫu

Pilot dùng để thử ranh giới span và tìm lỗi của từ điển THUỐC trước khi viết các luật gán nhãn yếu. Mỗi nhóm cây lấy 12 câu từ 12 mục nguồn. Trong mỗi nhóm, lấy 6 câu khớp từ điển THUỐC, 3 câu không khớp nhưng có từ gợi ngữ cảnh như `phun` hoặc `chế phẩm`, và 3 câu còn lại. Câu được chọn theo thứ tự băm của seed `ner-pilot-v1` và ID câu. Cả mẫu có 36 câu từ 36 mục nguồn.

Một người rà cả ba loại thực thể theo [guideline v0.1](annotation-guidelines.md) và đối chiếu đoạn nguồn ở các trường hợp khó. [Kết quả JSONL](../corpus/ner_pilot_v1.jsonl) lưu ID, mã băm, trạng thái, tọa độ span và ghi chú. [Công cụ kiểm](../ner_pilot.py) tái chọn mẫu từ [bản corpus đã chốt](../corpus/snapshot_v1.json), xác minh nhãn khớp văn bản và tính lại thống kê.

## Kết quả

| Nhóm cây | Đã rà | Giữ để gán nhãn | Loại | Câu có THUỐC | Span CÂY | Span SÂU BỆNH | Span THUỐC |
|---|---:|---:|---:|---:|---:|---:|---:|
| Sầu riêng | 12 | 10 | 2 | 5 | 1 | 1 | 9 |
| Xoài Cát Hòa Lộc | 12 | 10 | 2 | 4 | 2 | 3 | 13 |
| Bưởi da xanh | 12 | 12 | 0 | 5 | 5 | 4 | 17 |
| **Tổng** | **36** | **32** | **4** | **14** | **8** | **8** | **39** |

| Tầng chọn mẫu | Đã rà | Giữ | Câu có THUỐC |
|---|---:|---:|---:|
| Khớp từ điển THUỐC | 18 | 16 | 14 |
| Có dấu hiệu ngữ cảnh, không khớp từ điển THUỐC | 9 | 9 | 0 |
| Các câu còn lại | 9 | 7 | 0 |

## Phân tích lỗi

- **Thiếu tên và thiếu ranh giới.** Trong 39 span THUỐC gán tay, 13 khớp từ điển đúng ranh giới, 5 chỉ chồng lấn và 21 không có hit nào chồng lấn. Các trường hợp chồng lấn thường là từ điển bắt tên gốc nhưng thiếu mã thương phẩm. Các trường hợp bỏ sót gồm tên thương phẩm, bả có tên riêng và hoạt chất chưa có trong từ điển. Các tên dự kiến bổ sung cần được đối chiếu trước khi chuẩn hóa.
- **Vai trò của vi sinh vật.** Hai câu khớp `Trichoderma` chỉ nói về nghiên cứu đối kháng và không có nhãn THUỐC. Câu mô tả sử dụng `Trichoderma` trong nghiệm thức xử lý bệnh được gán nhãn. Quy tắc tương tự áp dụng cho vi sinh vật được nêu là thành phần hoạt tính của chế phẩm phòng trừ.
- **Bốn câu bị loại khỏi pilot.** Các lỗi gồm một mảnh câu thiếu thành phần, một câu chỉ ghi mốc thời gian, một câu có nhiệt độ ghi sai định dạng và một khối nguồn có lời mời xuất bảng kiểu hội thoại. Nguồn có dấu hiệu lẫn nội dung hội thoại là `durian_doc31`, có 239 câu trong `raw-v1`. Giữ nguyên snapshot và đánh dấu mục nguồn này để rà cả tài liệu trước khi tạo Silver hoặc Gold.

Các số đếm trên dùng để chẩn đoán trên mẫu làm giàu THUỐC. Pilot có một người gán nên chưa đo độ đồng thuận. Mẫu và các tài liệu đã dùng để phát triển guideline cần được loại khỏi test độc lập. Chưa chạy Snorkel.
