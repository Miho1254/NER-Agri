# Hướng dẫn gán nhãn thực thể nông nghiệp

**Phiên bản 0.1 · NER-Agri · Thí điểm trên `raw-v1`**

Mỗi nhãn đánh dấu một cụm từ xuất hiện trong câu tiếng Việt. Văn bản nghiên cứu bao gồm sầu riêng, xoài Cát Hòa Lộc và bưởi da xanh. Trong một câu thuộc phạm vi này, gán cả tên cây khác nếu câu nêu rõ tên đó, chẳng hạn giống đối chứng hoặc gốc ghép. Trường `crop` chỉ dùng để phân nhóm corpus. Các ví dụ bên dưới do nhóm soạn để minh họa quy tắc.

## Bộ nhãn

| Nhãn | Gán cho | Bỏ qua |
|---|---|---|
| `CROP` · CÂY | Tên cây trồng, nhóm cây được gọi tên, tên giống và tên khoa học của cây. Giữ tên giống đi kèm tên cây nếu liền nhau. | Các từ chung như `cây`, `trái`, `vườn` và bộ phận cây khi đứng riêng. |
| `PEST` · SÂU BỆNH | Tên sâu, nhện, sinh vật gây hại, bệnh hại và tác nhân gây bệnh được nêu có vai trò gây hại. Gồm tên thường gọi và tên khoa học. | `sâu bệnh`, `dịch hại`, `nấm bệnh` đứng riêng, thiên địch tự nhiên và triệu chứng mô tả đơn thuần như `lá bị vàng`. |
| `DRUG` · THUỐC | Tên thương phẩm, tên hoạt chất, công thức có tên riêng hoặc tác nhân sinh học được nêu là thuốc, thành phần hoạt tính hay biện pháp phòng trừ đang được áp dụng hoặc thử nghiệm trên đối tượng hại. Bao gồm bả có tên riêng dùng trong phòng trừ. | `thuốc BVTV`, `thuốc sinh học`, `pheromone` đứng chung chung, phân bón và chất điều hòa sinh trưởng dùng trong mục đích canh tác, nguyên liệu phổ thông chưa định danh thành hoạt chất, mã nghiệm thức đứng riêng. |

### Phân biệt các trường hợp dễ nhầm

- **Tên bệnh và triệu chứng.** Trong câu minh họa `Bưởi bị bệnh vàng lá thối rễ và một số lá rụng sớm`, gán `Bưởi` là `CROP` và `bệnh vàng lá thối rễ` là `PEST`. Cụm `lá rụng sớm` chỉ mô tả triệu chứng. Từ `bệnh` được giữ khi đứng ngay trước tên bệnh. Từ `nấm`, `vi khuẩn`, `tuyến trùng` đứng trước tên khoa học như loại mô tả thì bỏ khỏi span, trừ khi là một phần tên thường gọi.
- **Tên giống và tên sâu có cây chủ.** Gán `xoài Cát Hòa Lộc` là một span. Trong `rầy bông xoài gây hại trên xoài`, gán `rầy bông xoài` là một `PEST` và `xoài` sau `trên` là `CROP`. Với `rầy bông trên xoài`, gán riêng `rầy bông` và `xoài`. Thí điểm dùng các span không chồng lấn. Quy tắc span lồng nhau sẽ được thử trên tập riêng trước khi đổi lược đồ.
- **Vi sinh vật có nhiều vai trò.** Gán `Trichoderma` là `DRUG` khi văn bản mô tả dùng để xử lý bệnh hoặc dùng làm thành phần hoạt tính của chế phẩm phòng trừ. Bỏ qua khi câu chỉ mô tả sàng lọc tính đối kháng, phân lập, hoặc sử dụng để ủ phân mà không làm rõ vai trò phòng trừ. Với một chế phẩm có tên cùng các chủng hoạt tính được nêu rõ, gán mỗi tên một span. Dùng câu hoặc đoạn cùng khối nguồn để làm rõ vai trò, rồi chỉ gán các ký tự nằm trong câu được chọn.
- **Chất dùng nhiều mục đích.** Gán tên chất cụ thể trong vai trò thuốc, bả hoặc chế phẩm phòng trừ. Bỏ qua `KNO₃` khi dùng làm phân, `NAA` khi dùng tăng đậu quả, và `NaCl` khi dùng pha dung dịch thí nghiệm. Với lời văn chung như `thuốc có gốc đồng`, chỉ gán khi thấy tên hoạt chất, công thức hoặc sản phẩm cụ thể. Các tên quy ước định danh thuốc như `dầu khoáng` và `Bordeaux` được gán khi có vai trò phòng trừ rõ.
- **Đề cập không đồng nghĩa với hiệu lực.** Gán tên thuốc cả trong nhận định phủ định hiệu lực, so sánh, cảnh báo hoặc dẫn lại tài liệu. Giữ tên như nguồn ghi và đánh dấu nghi vấn trong trường `note`. Việc gán nhãn không xác nhận thuốc được đăng ký, được phép sử dụng hay có hiệu quả.

## Ranh giới và tọa độ

1. Chọn cụm ngắn nhất định danh đầy đủ thực thể. Loại bỏ từ dẫn như `cây`, `thuốc`, `hoạt chất`, `chế phẩm`, mạo từ, dấu bao ngoài và liều dùng. Giữ mã hoặc số công thức khi chúng đi liền như một phần tên thương phẩm. Ví dụ gán `Ridomil Gold 68WG` và bỏ phần `2 g/l` trong ngoặc phía sau.
2. Gán riêng từng tên trong danh sách hoạt chất hay sản phẩm, kể cả tên lặp. Giữ một span cho tên thương phẩm liền mạch, gồm dấu nội bộ như gạch nối hoặc ký hiệu thương hiệu. Với tên thường gọi kèm tên khoa học trong ngoặc, gán hai span và bỏ ngoặc. Giữ `sp.` hoặc `spp.` khi là phần của tên khoa học ghi trong nguồn. Bỏ năm và tác giả danh pháp.
3. Ghi `start` và `end` theo ký tự Unicode trên `text` nguyên bản của JSONL, đếm từ 0, không tính ký tự tại `end`. Kiểm tra `text[start:end]`. Khoảng trắng bên trong tên, dấu tiếng Việt và hoa thường giữ nguyên. Đo khớp từ điển có thể chuẩn hóa NFC, còn gán nhãn dùng chính chuỗi đã đóng băng.
4. Một câu đọc được nhưng không nêu thực thể được ghi `annotated` với `entities: []`. Ghi `excluded` với `entities: []` và lý do khi câu là mảnh thiếu thành phần, siêu dữ liệu rời, có lỗi trích làm đổi nghĩa, hoặc nguồn cho thấy lẫn nội dung không đáng dùng. Lỗi đánh máy nhỏ có thể giữ và ghi chú khi vẫn đọc được tên và vai trò.

## Quy trình rà

1. Đọc câu từ đầu đến cuối và gán cả ba loại. Dùng `doc_id`, `page` và `block` tra lại khối nguồn khi cần phân vai. Không điền nhãn theo danh sách khớp từ điển hoặc theo nhóm cây.
2. Rà lần hai theo cụm dễ nhầm, kiểm tra từng tên và ranh giới. Để chuẩn bị Gold, hai người gán độc lập trên cùng mẫu. Lưu lần gán riêng, phân xử bất đồng và chốt phiên bản guideline trước khi mở rộng. Pilot hiện tại do một người gán và kiểm lại.
3. Lưu `id`, `text_sha256`, `stratum`, `status`, `entities` và `note` nếu có. Mỗi thực thể gồm `start`, `end`, `label`. Giữ nguyên mẫu đã rà để có thể tái lập phép đo. Khóa câu bằng SHA-256 của UTF-8.
4. Xử lý quan hệ cây–sâu bệnh và sâu bệnh–thuốc ở bước riêng. Những câu dùng để sửa guideline hoặc từ điển được đánh dấu đã xem và loại khỏi tập test độc lập cùng các tài liệu có liên quan.
