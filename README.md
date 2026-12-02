# NER-Agri

NER-Agri là đề tài nghiên cứu về **nhận diện thực thể và trích xuất quan hệ trong tài liệu nông nghiệp tiếng Việt**. Nghiên cứu tập trung vào sầu riêng, xoài Cát Hòa Lộc và bưởi da xanh. Đầu ra gồm corpus có nguồn gốc truy vết được, bộ gán nhãn và quy trình đánh giá NER, cùng một demo hỏi đáp dẫn về câu và tài liệu gốc.

**Trạng thái hiện tại.** Đã dừng thu thập và chốt corpus `raw-v1` gồm **28.507 câu**. Đang xây dựng hướng dẫn gán nhãn, đã hoàn thành một pilot 36 câu ưu tiên THUỐC. Chưa chạy Snorkel, chưa tạo Silver hay Gold, chưa huấn luyện mô hình. [Báo cáo pilot](docs/ner-pilot.md)

## Câu hỏi nghiên cứu

1. Từ điển và luật theo ngữ cảnh gán nhãn được đến đâu cho ba loại thực thể, đặc biệt với tên thương phẩm, hoạt chất và tác nhân sinh học?
2. PhoBERT huấn luyện trên dữ liệu Silver cải thiện F1 theo từng nhãn đến mức nào so với từ điển và các baseline? Chất lượng thay đổi thế nào theo lượng dữ liệu và ngưỡng tin cậy của nhãn yếu?
3. Các thực thể và quan hệ được trích xuất có cung cấp bằng chứng đúng nguồn cho demo hỏi đáp không?

## Phạm vi và thiết kế đánh giá

| Bài toán | Đầu ra | Đánh giá dự kiến |
|---|---|---|
| Nhận diện thực thể | Span `CROP` (CÂY), `PEST` (SÂU BỆNH), `DRUG` (THUỐC) | Precision, recall và F1 khớp đúng ranh giới và nhãn. Báo cáo micro-F1 và kết quả theo từng nhãn. |
| Trích xuất quan hệ | Cây bị sâu bệnh gây hại và sâu bệnh được phòng trừ bằng thuốc | Precision, recall và F1 theo loại quan hệ. Phân tích lỗi nhận diện thực thể và lỗi gán quan hệ. |
| Hỏi đáp có dẫn chứng | Câu trả lời kèm câu nguồn và vị trí trong tài liệu | Kiểm tra mỗi nhận định có bằng chứng hỗ trợ và trích dẫn có dẫn về đúng tài liệu. |

Baseline NER dự kiến gồm so khớp từ điển, luật ngữ cảnh và mô hình gán nhãn chuỗi dùng PhoBERT-base-v2. Mô hình với đầu biaffine sẽ được đánh giá nếu dữ liệu có span lồng nhau hoặc đủ quan hệ đã xác minh. Tách train, dev và test theo tài liệu và cụm văn bản đăng lại. Các tài liệu từng dùng để sửa hướng dẫn, từ điển hoặc luật được loại khỏi test độc lập. Gold dùng để đo chất lượng theo nhãn và phân tích lỗi. Mô hình hỏi đáp trên đồ thị phục vụ demo, với phần đánh giá riêng.

## Dữ liệu

### Mục tiêu dataset

| Tập | Mục tiêu nghiên cứu |
|---|---|
| Raw | Kế hoạch ban đầu 30.000–50.000 câu, sau lọc có **10.000–15.000 câu** khớp ít nhất một mục từ điển. Vòng thu thập hiện tại chốt ở **28.507 câu raw**. |
| Silver | **5.000–10.000 câu** để huấn luyện, lọc câu có nhãn độ tin cậy thấp. |
| Gold | **1.500–2.000 câu** gán tay, gồm dev khoảng 500 câu và test khoảng 1.000–1.500 câu. Mục tiêu mỗi loại thực thể có ít nhất khoảng 300 lượt xuất hiện trong test. |

### Corpus `raw-v1`

Bản chốt ngày 03/12/2026 sau 47 lô gồm **637 mục nguồn**. Các lô mở rộng đã lọc tự động 6.218 câu trùng hoặc gần trùng và loại thêm 1.330 câu qua rà tay. Số câu sạch là ước tính từ mẫu kiểm tra theo nhóm và theo lô, với cận dưới một phía 95% xấp xỉ **23.106** cho toàn tập. Các cột từ điển đếm số câu có ít nhất một hit trong từng loại. Một câu có thể xuất hiện ở nhiều cột.

| Nhóm cây | Raw | Sạch ước tính | Có hit | `CROP` | `PEST` | `DRUG` |
|---|---:|---:|---:|---:|---:|---:|
| Sầu riêng | 7.235 | 6.196 | 2.891 | 2.037 | 1.098 | 317 |
| Xoài Cát Hòa Lộc | 9.676 | 8.049 | 3.755 | 3.138 | 814 | 210 |
| Bưởi da xanh | 11.596 | 9.521 | 4.015 | 2.715 | 1.335 | 284 |
| **Tổng** | **28.507** | **23.766** | **10.661** | **7.890** | **3.247** | **811** |

Tỷ lệ có hit là **37,40%** và tỷ lệ có hit THUỐC là **2,84%**. Các hit là so khớp từ điển trước gán nhãn. Mỗi câu có ID nguồn, URL và vị trí trích xuất; `crop` là nhóm theo ngữ cảnh tài liệu. [Manifest và mã băm](corpus/snapshot_v1.json) · [Lịch sử các lô và nguồn](docs/corpus-history.md)

### Dữ liệu công khai và quyền phát hành

`raw-v1` lưu cục bộ trong `data/corpus-30k-work/batch-47/`. Trong 413 mục nguồn bổ sung có hồ sơ quyền phát hành, 3 mục ghi CC BY-NC 4.0, 140 mục có thông báo bản quyền và 270 mục chưa xác minh quyền phát hành lại. 224 mục nguồn ban đầu chưa có hồ sơ theo cùng cấu trúc. Repo cung cấp 353 câu theo CC BY 3.0 và danh mục nguồn của mốc 13.063 câu. [Dữ liệu công khai và ghi công](dataset/README.md)

## Tiến độ thực nghiệm

| Bước | Trạng thái |
|---|---|
| Thu thập, lọc OCR và câu dính bảng, hợp nhất nối tiếp, khử trùng | Đã chốt `raw-v1` và đo độ phủ. Mốc này dùng làm đầu vào cho thí điểm. |
| Hướng dẫn gán nhãn và pilot ưu tiên THUỐC | Đã có guideline v0.1. Rà 36 câu, giữ 32 câu, gán 8 span CÂY, 8 SÂU BỆNH và 39 THUỐC. Từ điển THUỐC khớp đúng ranh giới 13/39 span, chồng lấn 5/39 và bỏ sót 21/39 trong mẫu này. |
| Đối chiếu người gán nhãn và hoàn thiện từ điển | Tiếp theo. Rà độc lập một lô nhỏ, phân xử bất đồng, đối chiếu tên thuốc và đánh dấu nguồn cần rà trước khi chọn tập huấn luyện, đánh giá. |
| Luật Snorkel, Silver, Gold, mô hình, quan hệ và hỏi đáp | Dự kiến theo thiết kế đánh giá. Chưa có kết quả thực nghiệm của các bước này. |

Pilot có một người gán nhãn và được lấy mẫu thiên về THUỐC để tìm lỗi. Báo cáo trình bày thiết kế mẫu, trường hợp `Trichoderma` cần ngữ cảnh và các câu không đủ chất lượng để gán nhãn. [Guideline](docs/annotation-guidelines.md) · [Báo cáo pilot](docs/ner-pilot.md) · [Nhãn pilot JSONL](corpus/ner_pilot_v1.jsonl)

## Tái lập kết quả hiện tại

Cần Python 3.10 trở lên. Pipeline PDF có thể dùng Tesseract với dữ liệu ngôn ngữ `vie+eng` cho tài liệu quét. Các lệnh dưới đây chạy trên dữ liệu sẵn có và không gửi yêu cầu crawl.

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python -m unittest discover -s tests
.venv/bin/python measure_lexicon_coverage.py dataset/raw_openstax.jsonl \
  --output data/openstax-lexicon-coverage.json
```

Nếu có bản `raw-v1` nội bộ, đặt bốn tệp theo manifest vào `data/corpus-30k-work/batch-47/` hoặc dùng `--data-dir` để trỏ đến bản sao. Có thể xuất lại mẫu, kiểm nhãn và tính độ phủ bằng các lệnh sau.

```sh
.venv/bin/python ner_pilot.py --sample-out data/ner-pilot-v1/sample.jsonl
.venv/bin/python ner_pilot.py --reviews corpus/ner_pilot_v1.jsonl
.venv/bin/python measure_lexicon_coverage.py \
  data/corpus-30k-work/batch-47/raw_sentences.jsonl \
  --output data/raw-v1-lexicon-recheck.json
```

Xem thêm cách tái lập lô cuối từ khối nguồn, trạng thái lô trước và quyết định rà đã lưu. [Tái lập lô 47](docs/corpus-history.md#tái-lập-lô-cuối-từ-dữ-liệu-lưu-cục-bộ)

| Tệp hoặc thư mục | Vai trò |
|---|---|
| [`crawl.py`](crawl.py), [`raw_pilot.py`](raw_pilot.py) | Trích xuất văn bản, tách câu và lọc chất lượng. |
| [`assemble_raw_corpus.py`](assemble_raw_corpus.py), [`extend_raw_corpus.py`](extend_raw_corpus.py) | Ghép corpus và bổ sung từng lô từ khối văn bản đã lưu, với phạm vi nguồn và quyết định rà. |
| [`measure_lexicon_coverage.py`](measure_lexicon_coverage.py), [`ner_pilot.py`](ner_pilot.py) | Đo khớp từ điển, tái tạo mẫu và kiểm tọa độ nhãn NER. |
| [`corpus/`](corpus/) | Manifest, phạm vi trích xuất, kết quả rà, từ điển và nhãn pilot. |
| [`dataset/`](dataset/), [`docs/`](docs/) | Dữ liệu được công bố, guideline, báo cáo pilot và lịch sử thu thập. |
