# Dữ liệu công khai của NER-Agri

[`raw_openstax.jsonl`](raw_openstax.jsonl) có 353 câu từ bốn chương của giáo trình *Xử lý ra hoa* do TS. Trần Văn Hâu biên soạn và OpenStax CNX xuất bản. NER-Agri đã trích văn bản từ CNXML, chọn đoạn có liên quan, chuẩn hóa khoảng trắng, tách câu và loại trùng. Văn bản được chia sẻ theo giấy phép Creative Commons Ghi công 3.0 Quốc tế. [Giáo trình gốc](https://archive.org/details/cnx-org-col10800) · [Bản CNXML](https://github.com/cnx-user-books/cnxbook-xu-ly-ra-hoa/tree/e5e587ae47d9dbcfd64f2d92569b5ca4d190de7b) · [CC BY 3.0](https://creativecommons.org/licenses/by/3.0/)

| Nhóm cây | Số câu |
|---|---:|
| Sầu riêng | 165 |
| Xoài Cát Hòa Lộc | 105 |
| Bưởi da xanh | 83 |
| **Tổng** | **353** |

[`sources.jsonl`](sources.jsonl) ghi nguồn gốc của 224 mục nguồn trong corpus nghiên cứu. Ghép `doc_id` trong dữ liệu câu với `id` trong danh mục để tìm tài liệu gốc. Bốn mục có trạng thái `verified_cc_by_3_0`. 220 mục có trạng thái `unverified` đang chờ xác minh quyền tái sử dụng hoặc phát hành lại.
