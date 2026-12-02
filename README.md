# NER-Agri

NER-Agri nghiên cứu cách đọc tài liệu nông nghiệp tiếng Việt để nhận diện **cây trồng, sâu bệnh và thuốc bảo vệ thực vật**, trích xuất các quan hệ giữa chúng và trả lời câu hỏi có dẫn chứng. Đề tài hướng tới **bài báo khoa học**, với định hướng Scopus Q3. NER và đánh giá thực nghiệm là trọng tâm.

## Phạm vi

| Thành phần | Phạm vi nghiên cứu |
|---|---|
| Cây trồng | Sầu riêng, xoài Cát Hòa Lộc và bưởi da xanh |
| Thực thể | `CROP` (cây trồng), `PEST` (sâu, sinh vật gây hại hoặc bệnh hại), `DRUG` (thuốc BVTV, gồm hoạt chất và tên thương phẩm theo hướng dẫn gán nhãn) |
| Quan hệ | Cây trồng bị sâu bệnh gây hại. Sâu bệnh được phòng hoặc trừ bằng thuốc. |
| Đầu ra ứng dụng | Hỏi đáp có dẫn chứng, truy về tài liệu và vị trí trích xuất |

## Phương pháp và đánh giá

1. **Corpus tiếng Việt.** Thu thập PDF và bài viết có xuất xứ rõ ràng, giữ tài liệu gốc, chuẩn hóa câu, lọc nhiễu và loại trùng. Crawler là công cụ nhập dữ liệu ở bước này.
2. **Dữ liệu Silver.** Dùng từ điển và quy tắc gán nhãn yếu với Snorkel. Đo độ phủ, xung đột giữa các quy tắc và chất lượng nhãn trên mẫu đã rà.
3. **Mô hình.** Dự kiến fine-tune PhoBERT-base-v2. So sánh với từ điển/quy tắc và mô hình gán nhãn chuỗi. Đánh giá đầu biaffine cho thực thể lồng nhau và quan hệ khi có dữ liệu phù hợp.
4. **Đánh giá độc lập.** Xây dựng Gold do người gán nhãn rà soát. Tách dữ liệu theo tài liệu và cụm bản đăng lại để tránh rò rỉ giữa tập huấn luyện và kiểm tra. Báo cáo precision, recall và F1 theo loại thực thể và quan hệ. So sánh baseline, phân tích lỗi và chạy ablation cho các quyết định chính.
5. **Demo hỏi đáp.** Dự kiến dùng GraphRAG để truy xuất bộ ba từ đồ thị Neo4j và đoạn gốc từ chỉ mục vector. LLM diễn đạt câu trả lời từ bằng chứng. Đánh giá độ trung thực với nguồn ở cấp demo.

## Goal dataset

- Raw gom về 30.000–50.000 câu, lọc còn **10.000–15.000 câu** có lexicon hit.
- Silver để train: **5.000–10.000 câu**, lọc bỏ câu độ tin cậy thấp.
- Gold chấm tay: **1.500–2.000 câu** (dev ~500, test ~1.000–1.500), mỗi loại thực thể trong test ít nhất ~300 ví dụ.

Mốc trung gian của bước chuẩn bị dữ liệu là 10.000 câu raw sạch. Quy mô huấn luyện sẽ được quyết định dựa trên đường học F1 ở các mức dữ liệu.

## Tiến độ corpus

**Lô bổ sung 02/12/2026.** Corpus có **13.063 câu raw** từ **224 mục nguồn**. Lô bổ sung đã loại 142 câu trùng hoặc gần trùng, loại 20 câu phát hiện khi rà và giữ **1.628 câu mới**, tập trung vào xoài Cát Hòa Lộc và bưởi da xanh. Trong 130 câu mới được chọn ngẫu nhiên, **110 câu đạt**. Toàn corpus có **10.618 câu sạch ước tính**, với cận dưới một phía 95% xấp xỉ **10.030 câu**.

| Nhóm | Câu raw mới | Câu raw lũy kế | Mẫu lô mới đạt | Câu sạch ước tính lũy kế |
|---|---:|---:|---:|---:|
| Sầu riêng | 0 | 3.999 | — | 3.505 |
| Xoài Cát Hòa Lộc | 813 | 4.469 | 56/65 | 3.522 |
| Bưởi da xanh | 815 | 4.595 | 54/65 | 3.591 |
| **Tổng** | **1.628** | **13.063** | **110/130** | **10.618** |

Ước tính cộng theo lô và theo cây. Trong mỗi nhóm, số câu sau lọc tự động và trước rà tay được nhân với tỷ lệ đạt của mẫu ngẫu nhiên. Lô trước đạt 132/165 câu, ước tính 9.224 câu sạch. Lô này đóng góp khoảng 1.394 câu sạch. Cận dưới dùng xấp xỉ chuẩn từ sai số lấy mẫu của các nhóm. Tiêu chí rà gồm câu hoàn chỉnh, tiếng Việt đọc được và đúng ngữ cảnh cây trồng. Những lỗi bị loại gồm chữ dính khi trích PDF, chú thích ảnh, mảnh câu và đoạn nói riêng về giống khác.

### Độ phủ từ điển

Đo trên 13.063 câu đã xuất bằng cùng từ điển của lô trước. Phép đo so khớp nguyên cụm từ và bỏ qua khác biệt hoa thường. Một câu có thể khớp nhiều loại. Số câu có ít nhất một hit tăng từ 4.693 lên 5.212. Việc đánh giá precision và recall của nhãn thực thể dùng tập Gold.

| Nhóm | Có ít nhất một hit | CÂY | SÂU BỆNH | THUỐC |
|---|---:|---:|---:|---:|
| Sầu riêng | 1.582 (39,56%) | 1.184 (29,61%) | 478 (11,95%) | 181 (4,53%) |
| Xoài Cát Hòa Lộc | 2.005 (44,86%) | 1.856 (41,53%) | 209 (4,68%) | 74 (1,66%) |
| Bưởi da xanh | 1.625 (35,36%) | 1.375 (29,92%) | 270 (5,88%) | 65 (1,41%) |
| **Tổng** | **5.212 (39,90%)** | **4.415 (33,80%)** | **957 (7,33%)** | **320 (2,45%)** |

### Dữ liệu trên GitHub

Repo có [353 câu raw theo CC BY 3.0](dataset/raw_openstax.jsonl) và [danh mục 224 mục nguồn](dataset/sources.jsonl). Thông tin ghi công và phạm vi giấy phép nằm trong [README của dữ liệu](dataset/README.md). Các số liệu tiến độ ở trên được đo trên corpus nghiên cứu 13.063 câu lưu cục bộ.

| Tệp | Nội dung |
|---|---|
| `data/corpus-10k-expanded/raw_sentences.jsonl` | Corpus raw gộp lưu cục bộ, mỗi dòng một câu |
| `data/corpus-10k-expanded/by-crop/` | Ba tệp JSONL lưu cục bộ, phân theo nhóm cây |
| `data/corpus-10k-expanded/added_sentences.jsonl` | Các câu giữ lại từ lô bổ sung |
| `data/corpus-10k-expanded/report.json` | Số câu giữ, số trùng, số loại và kết quả rà theo nhóm |
| [`raw_topup_scopes.json`](corpus/raw_topup_scopes.json) | Phạm vi trang, khối được lấy và sửa OCR đã đối chiếu ở lô mới |
| [`raw_topup_audit.jsonl`](corpus/raw_topup_audit.jsonl) | Quyết định rà lô mới, kèm lý do và mã băm câu |
| `data/corpus-10k-expanded/lexicon_coverage.json` | Độ phủ từng nhóm, kèm mã băm corpus và từ điển |
| [`coverage_lexicon.json`](corpus/coverage_lexicon.json) | Từ điển ba loại thực thể dùng để đo độ phủ |

## Tái lập bước chuẩn bị dữ liệu

Cần Python 3.10 trở lên.

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python -m unittest discover -s tests
.venv/bin/python assemble_raw_corpus.py \
  --input data/corpus-10k/input --out data/corpus-10k-refined \
  --scope corpus/raw_refined_scopes.json --refine --sample-size 55 \
  --audit corpus/raw_refined_audit.jsonl
.venv/bin/python extend_raw_corpus.py \
  --baseline data/corpus-10k-refined --input data/corpus-10k/input \
  --scope corpus/raw_topup_scopes.json --out data/corpus-10k-expanded \
  --audit corpus/raw_topup_audit.jsonl
.venv/bin/python measure_lexicon_coverage.py data/corpus-10k-expanded/raw_sentences.jsonl \
  --output data/corpus-10k-expanded/lexicon_coverage.json
```

`crawl.py --raw-only` tải và trích xuất khối văn bản theo manifest. Lệnh ghép corpus ở trên dùng bản gốc và các khối đã lưu trong `data/corpus-10k/input/`, gồm khối OCR, đoạn Word và giáo trình CNXML. Dữ liệu gốc và corpus raw lưu cục bộ trong thư mục `data/` đã được loại khỏi Git.

Mỗi câu raw lưu ID tài liệu, URL và vị trí nguồn như trang PDF, khối HTML hoặc đoạn Word. Trường `crop` cho biết nhóm theo ngữ cảnh tài liệu, gồm cả các đoạn kỹ thuật dùng chung có áp dụng cho giống tương ứng. Tập này đang ở giai đoạn raw. Nhãn thực thể và quan hệ sẽ thuộc các bước sau.
