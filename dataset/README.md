# Dữ liệu NER-Agri

## Corpus `raw-v1`

[`raw-v1/`](raw-v1/) chứa bản chốt **28.507 câu** từ **637 mục nguồn**. Mỗi dòng trong [`raw_sentences.jsonl`](raw-v1/raw_sentences.jsonl) có câu nguyên văn sau chuẩn hóa, nhóm cây và vị trí trích xuất. Ghép `doc_id` với `id` trong [`sources.jsonl`](raw-v1/sources.jsonl) để đối chiếu nguồn và hồ sơ quyền phát hành. Xem [báo cáo chất lượng](raw-v1/report.json), [độ phủ từ điển](raw-v1/lexicon_coverage.json) và [manifest SHA-256](../corpus/snapshot_v1.json).

Các mục trong `raw-v1` có trạng thái quyền phát hành theo từng nguồn. Hồ sơ ghi nhận 3 mục CC BY-NC 4.0, 140 mục có thông báo bản quyền, 270 mục chưa xác minh quyền phát hành lại và 224 mục chưa có trường quyền phát hành theo cấu trúc mới.

## Tập OpenStax theo CC BY 3.0

[`raw_openstax.jsonl`](raw_openstax.jsonl) có 353 câu từ bốn chương của giáo trình *Xử lý ra hoa* do TS. Trần Văn Hâu biên soạn và OpenStax CNX xuất bản. NER-Agri đã trích văn bản từ CNXML, chọn đoạn có liên quan, chuẩn hóa khoảng trắng, tách câu và loại trùng. Văn bản được chia sẻ theo giấy phép Creative Commons Ghi công 3.0 Quốc tế. [Giáo trình gốc](https://archive.org/details/cnx-org-col10800) · [Bản CNXML](https://github.com/cnx-user-books/cnxbook-xu-ly-ra-hoa/tree/e5e587ae47d9dbcfd64f2d92569b5ca4d190de7b) · [CC BY 3.0](https://creativecommons.org/licenses/by/3.0/)

| Nhóm cây | Số câu |
|---|---:|
| Sầu riêng | 165 |
| Xoài Cát Hòa Lộc | 105 |
| Bưởi da xanh | 83 |
| **Tổng** | **353** |

[`sources.jsonl`](sources.jsonl) tại thư mục này là danh mục của mốc 13.063 câu. Bốn mục có trạng thái `verified_cc_by_3_0`. 220 mục có trạng thái `unverified` đang chờ xác minh quyền tái sử dụng hoặc phát hành lại.
