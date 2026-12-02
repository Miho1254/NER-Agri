# Nhật ký chuẩn bị corpus

Tài liệu lưu tiến độ và nguồn đã xử lý trước khi chốt bản `raw-v1`. Số liệu tại các mốc trước chỉ dùng để truy vết. Xem số liệu hiện hành trong [README nghiên cứu](../README.md).

## Lịch sử thu thập và rà chất lượng

**Chặng 30.000 câu raw, sau 47 lô.** Corpus nghiên cứu lưu cục bộ có **28.507 câu raw** từ **637 mục nguồn**, còn thiếu **1.493 câu**. Có **23.766 câu sạch ước tính**, với cận dưới một phía 95% khoảng **23.106 câu**.

| Lô | Sầu riêng mới | Xoài mới | Bưởi mới | Raw lũy kế | Mẫu đạt |
|---|---:|---:|---:|---:|---:|
| 1 | 0 | 436 | 342 | 13.841 | 96/110 |
| 2 | 264 | 180 | 942 | 15.227 | 56/72 |
| 3 | 77 | 911 | 288 | 16.503 | 82/90 |
| 4 | 541 | 6 | 390 | 17.440 | 41/50 |
| 5 | 339 | 334 | 515 | 18.628 | 68/81 |
| 6 | 102 | 453 | 166 | 19.349 | 66/72 |
| 7 | 65 | 132 | 391 | 19.937 | 66/75 |
| 8 | 84 | 44 | 56 | 20.121 | 30/36 |
| 9 | 52 | 103 | 193 | 20.469 | 32/36 |
| 10 | 37 | 241 | 87 | 20.834 | 31/36 |
| 11 | 53 | 61 | 222 | 21.170 | 38/48 |
| 12 | 61 | 24 | 50 | 21.305 | 42/48 |
| 13 | 37 | 34 | 518 | 21.894 | 44/57 |
| 14 | 0 | 128 | 192 | 22.214 | 25/32 |
| 15 | 7 | 8 | 114 | 22.343 | 28/31 |
| 16 | 12 | 445 | 102 | 22.902 | 39/48 |
| 17 | 0 | 75 | 538 | 23.515 | 30/40 |
| 18 | 0 | 280 | 25 | 23.820 | 39/44 |
| 19 | 0 | 50 | 68 | 23.938 | 36/40 |
| 20 | 0 | 277 | 170 | 24.385 | 45/50 |
| 21 | 0 | 133 | 166 | 24.684 | 41/50 |
| 22 | 0 | 31 | 81 | 24.796 | 39/50 |
| 23 | 0 | 21 | 132 | 24.949 | 37/50 |
| 24 | 0 | 26 | 106 | 25.081 | 38/50 |
| 25 | 81 | 8 | 41 | 25.211 | 48/66 |
| 26 | 99 | 36 | 64 | 25.410 | 59/75 |
| 27 | 759 | 39 | 33 | 26.241 | 78/105 |
| 28 | 34 | 31 | 4 | 26.310 | 34/48 |
| 29 | 28 | 14 | 115 | 26.467 | 50/70 |
| 30 | 177 | 73 | 1 | 26.718 | 39/51 |
| 31 | 48 | 83 | 22 | 26.871 | 48/75 |
| 32 | 19 | 26 | 39 | 26.955 | 51/75 |
| 33 | 9 | 72 | 3 | 27.039 | 30/52 |
| 34 | 13 | 22 | 131 | 27.205 | 50/78 |
| 35 | 33 | 11 | 16 | 27.265 | 60/88 |
| 36 | 34 | 5 | 17 | 27.321 | 56/103 |
| 37 | 12 | 13 | 27 | 27.373 | 52/105 |
| 38 | 39 | 3 | 40 | 27.455 | 82/121 |
| 39 | 9 | 10 | 65 | 27.539 | 84/179 |
| 40 | 17 | 9 | 49 | 27.614 | 75/106 |
| 41 | 0 | 14 | 36 | 27.664 | 50/127 |
| 42 | 58 | 64 | 42 | 27.828 | 164/323 |
| 43 | 0 | 127 | 49 | 28.004 | 176/257 |
| 44 | 0 | 50 | 61 | 28.115 | 111/196 |
| 45 | 0 | 15 | 224 | 28.354 | 239/346 |
| 46 | 25 | 19 | 16 | 28.414 | 60/116 |
| 47 | 11 | 30 | 52 | 28.507 | 93/150 |

Các lô mở rộng loại tự động **6.218 câu trùng hoặc gần trùng** và loại **1.330 câu khi rà**. Corpus hiện có **10.661 câu (37,40%)** khớp ít nhất một mục từ điển, **7.890 câu (27,68%)** khớp CÂY, **3.247 câu (11,39%)** khớp SÂU BỆNH và **811 câu (2,84%)** khớp THUỐC. Có **78 câu** khớp cả ba loại.

Lô 3 bổ sung quy trình xoài của Viện Cây ăn quả miền Nam và các phần dùng chung từ một sổ tay xoài bản tiếng Việt của cơ quan nông nghiệp Lãnh thổ Bắc Úc. Lô 6 trích ba chương theo cây từ Công báo Tây Ninh và dùng OCR cho chương xoài trong *Bác sĩ cây trồng*, quyển 14 của Nguyễn Mạnh Chinh và Nguyễn Đăng Nghĩa. Lô 7 bổ sung hai quy trình IPHM cho xoài và bưởi theo Quyết định 5114/QĐ-TTTV-TTBVTV. Với hai bản PDF lỗi lớp chữ, lô ghép dùng các câu mà hai bộ OCR đọc khớp theo từ và rà tiếp trên mẫu. Lô 8 bổ sung tài liệu về sâu đục thân xoài, sâu đục trái bưởi và bệnh thối trái sầu riêng.

Lô 9 bổ sung ba quy trình từ Công báo Đồng Tháp, gồm một chương riêng cho xoài Cát Hòa Lộc. Lô 10 bổ sung văn bản kỹ thuật từ Công báo Đồng Nai, trong đó quy trình xoài năm 2017 có phần nhận dạng và phòng trừ từng đối tượng sâu bệnh. Các quy trình lưu trong corpus phục vụ nghiên cứu văn bản với ngày và nguồn đi kèm.

Lô 11 bổ sung bài về bọ trĩ trên bưởi từ cơ quan chuyên môn TP. Hồ Chí Minh, bài về sùng đục vỏ và ruồi đục trái xoài, cùng các đoạn chuyên môn từ sách của Đại học Cần Thơ. Một phần dữ liệu bưởi được phục hồi từ bản chép luận văn mã VNI-Windows. Rà mẫu phát hiện lỗi chữ và câu bị ngắt ở một số văn bản cũ.

Lô 12 bổ sung các đoạn nghiên cứu về sâu đục trái bưởi, sâu đục thân xoài, rầy xanh và bệnh hại sầu riêng. Lô này loại 232 câu trùng hoặc gần trùng. Mẫu xoài có sáu câu bị loại vì lỗi tách dòng PDF hoặc lẫn nội dung cây khác.

Lô 13 bổ sung sách *Cách phát hiện và phòng trừ một số sâu bệnh hại cây có múi* của Vũ Khắc Nhượng do Trung tâm Khuyến nông Quốc gia đăng, khảo sát sâu bệnh và hoạt chất trên bưởi da xanh ở Tiền Giang, cùng các nghiên cứu về thán thư trên xoài và sầu riêng. Sách và bài về xoài được trích bằng OCR. Mẫu bưởi đạt 14/19 và mẫu xoài đạt 11/19. Các lỗi gồm ký tự OCR, câu bị ngắt và câu chỉ áp dụng cho cam.

Lô 14 bổ sung các phần canh tác và phòng trừ sâu bệnh từ hai bản dự thảo kỹ thuật về xoài và bưởi ở Lâm Đồng, công văn chuyên môn của Sở Nông nghiệp và PTNT Lai Châu, cùng tài liệu tập huấn và kỷ yếu nghiên cứu. Hai tệp Word chừa trống số và ngày ban hành nên được ghi là bản dự thảo trong hồ sơ nguồn.

Lô 15 bổ sung hai chương xoài và bưởi theo Quyết định 845/QĐ-UBND của Điện Biên, hướng dẫn phòng trừ sâu đục trái của Báo Vĩnh Long và khảo sát ở Kế Sách từ Đại học Cần Thơ. Hai chương Điện Biên dùng các câu có kết quả đọc khớp từ hai bộ OCR. Ba bài báo có lớp chữ PDF lỗi được đọc theo cột và sàng câu trước khi lấy mẫu. Mẫu cuối đạt 28/31, với ba câu bị loại vì câu bị ngắt, lỗi từ nối hoặc mốc tháng không khớp bảng.

Lô 16 mở rộng các mục sâu hại và thiên địch trong *Hướng dẫn thực địa về xoài* bản tiếng Việt của Lãnh thổ Bắc Úc, bổ sung nội dung kỹ thuật từ báo cáo xoài Cam Lâm và sổ tay canh tác bưởi thích ứng biến đổi khí hậu. Bốn mục nguồn mới gồm kỷ yếu của Đại học Huế về bệnh đốm đen, một chương xoài trích từ bản quét và hai bài của cơ quan chuyên môn. Mẫu xoài đạt 16/18, mẫu bưởi đạt 11/18 và mẫu sầu riêng đạt 12/12. Các lỗi của mẫu bưởi gồm mảnh câu và nội dung chỉ nói về cam hoặc giống bưởi khác.

Lô 17 bổ sung các chương về bưởi, sâu bệnh cây có múi và rụng hoa xoài từ tập kỹ thuật do Huỳnh Thị Kim Linh biên soạn năm 2008, bản tin của Trung tâm Khuyến nông Quốc gia và tài liệu về mô hình xoài rải vụ tại Cao Lãnh. Mẫu bưởi đạt 18/20 và mẫu xoài đạt 12/20. Các mẫu loại ở nhóm xoài gồm dòng tiêu đề, nội dung trình chiếu bị ghép dòng và lỗi chữ.

Lô 18 bổ sung báo cáo phòng trừ sâu đục thân xoài tại Bến Tre, tài liệu phòng trừ rầy bông, bọ trĩ, thán thư và ruồi đục quả trên xoài, cùng hướng dẫn về bệnh hại cây ăn quả trong mùa mưa của Viện Cây ăn quả miền Nam. Mẫu xoài đạt 21/22 và mẫu bưởi đạt 18/22. Các mẫu loại gồm mảnh câu, lỗi chữ và câu nói về cây khác.

Lô 19 bổ sung các chương về sâu bệnh xoài trong *Kỹ thuật trồng và chăm sóc xoài* của Thái Hà và Đặng Mai, các đoạn về sâu bệnh có liên quan đến bưởi trong sách của Nguyễn Văn Luật, bài nghiên cứu về tính không hạt của bưởi da xanh và kết quả tập huấn VietGAP ở Khánh Hòa. Hai bộ OCR đối chiếu phần văn bản quét. Một số đoạn có tên thuốc được kiểm trực tiếp trên ảnh gốc. Mẫu đạt 16/20 câu xoài và 20/20 câu bưởi. Bốn câu xoài bị loại vì thiếu đối tượng hoặc biện pháp khi đứng riêng.

Lô 20 bổ sung ba tài liệu Word gốc do Sở Khoa học và Công nghệ TP.HCM đăng. Hai tài liệu mô tả canh tác và phòng trừ sâu bệnh trên xoài và bưởi da xanh. Tài liệu còn lại bổ sung quy trình xử lý xoài sau thu hoạch. Lô giữ phần dùng chung cho xoài và phần riêng cho Cát Hòa Lộc, bỏ đoạn riêng cho giống khác, bảng và chú thích ảnh. Ký hiệu nhiệt độ được khôi phục từ định dạng chỉ số trên của bản Word. Mẫu đạt 21/25 câu xoài và 24/25 câu bưởi. [Tài liệu xoài](https://dost.hochiminhcity.gov.vn/mo-hinh-ung-dung-trong-nong-nghiep/ky-thuat-trong-cham-soc-cay-xoai-va-bao-quan-san-pham-sau-thu-hoach/) · [Tài liệu bưởi](https://dost.hochiminhcity.gov.vn/mo-hinh-ung-dung-trong-nong-nghiep/ky-thuat-trong-va-cham-soc-buoi-da-xanh/) · [Quy trình sau thu hoạch](https://dost.hochiminhcity.gov.vn/mo-hinh-ung-dung-trong-nong-nghiep/quy-trinh-xu-ly-dong-goi-va-bao-quan-trai-cay-xoai-thanh-long-bang-cong-nghe-xu-ly-hoi-nuoc-nong/)

Lô 21 bổ sung phần phòng trừ sâu bệnh trong *Kỹ thuật trồng xoài* của Nguyễn Phước Tuyên và Võ Hùng Nhiệm, bài về dư lượng paclobutrazol trong đất trồng xoài tại Đồng Tháp và bản sao khóa luận về bưởi da xanh chiết, ghép tại Thái Nguyên. Các đoạn trong sách được đối chiếu bằng hai bộ OCR hoặc kiểm trực tiếp với ảnh gốc. Mẫu đạt 20/25 câu xoài và 21/25 câu bưởi. Các lỗi bị loại gồm mảnh câu, tiêu đề dính văn bản và kết quả riêng cho giống xoài khác. [Bản quét sách](https://media.metaisach.com/2025/04/ky-thuat-trong-xoai-fda5a044.pdf) · [Kỷ yếu hội nghị](https://huib.hueuni.edu.vn/hoi-nghi/nam-2020/bao-cao-khoa-hoc/toan-van/)

Lô 22 bổ sung tư vấn phòng trừ rầy bông xoài từ Trung tâm Khuyến nông Quốc gia, kỹ thuật phòng trừ rầy chổng cánh trên bưởi da xanh tại Khánh Vĩnh và bài về phục hồi cây có múi bị vàng lá thối rễ đăng trên trang Đại học Trà Vinh. Các đoạn dùng chung cho cây có múi mô tả rầy chổng cánh và bệnh vàng lá gân xanh. Mẫu đạt 17/25 câu xoài và 22/25 câu bưởi. Các lỗi bị loại gồm sai chính tả tên hoạt chất hoặc tên bệnh, mảnh lời dẫn và nội dung chỉ nói về thương mại. [Bản tin Khuyến nông](https://khuyennongvn.gov.vn/portals/0/tailieu/2017/07/nguyetkn/knvn_so32017.pdf) · [Bưởi da xanh Khánh Vĩnh](https://thuongmaibiengioimiennui.gov.vn/su-kien/2019/9/khanh-hoa-buoi-da-xanh-khanh-vinh-tao-dung-thuong-hieu-va-huong-toi-thi-truong-cao-cap) · [Đại học Trà Vinh](https://www.tvu.edu.vn/san-pham-huu-co-sinh-hoc-phuc-hoi-cay-co-mui-bi-vang-la-thoi-re/)

Lô 23 bổ sung các đoạn về thán thư, đốm đen và bao trái từ dự án ACIAR về xoài ở Nam Bộ, cùng tài liệu của CABI về kiến dệt tơ và báo cáo CARD về quản lý dịch hại trên cây có múi. Các đoạn từ slide được nối dòng và sửa khoảng trắng bị dính. Sau vòng rà đầu, phạm vi tài liệu kiến dệt tơ được thu hẹp và lấy mẫu lại. Mẫu cuối đạt 21/25 câu xoài và 16/25 câu bưởi. Các mẫu bị loại gồm lỗi chữ, dư dấu câu và câu cần đọc đoạn liền kề mới xác định được đối tượng. [Báo cáo ACIAR](https://research.aciar.gov.au/vietnammangonet/wp-content/uploads/2022/08/Disease-VN.pdf) · [Tài liệu CABI](https://antbase.net/pdf/ants_as_friends_vietnamese.pdf)

Lô 24 bổ sung bài về bọ trĩ hại xoài tại Cam Lâm, các đoạn quản lý rệp vảy đỏ từ Chi cục Trồng trọt và Bảo vệ thực vật TP.HCM và hướng dẫn phòng trừ sâu bệnh trên cây có múi từ Sở Khoa học và Công nghệ Hải Phòng. Phần rệp vảy đỏ dùng các đoạn văn bản tách theo ngắt dòng gốc trong một ô HTML. Mẫu đạt 18/25 câu xoài và 20/25 câu bưởi. Các lỗi bị loại gồm mệnh đề bị ngắt, tên hoạt chất bị viết sai và câu thiếu đối tượng khi đọc riêng. [Hội Nông dân Khánh Hòa](https://hoinongdankhanhhoa.org.vn/article/tin-tuc-su-kien/dau-dau-vi-bo-tri-hai-xoai.html) · [Chi cục TP.HCM](https://www.chicucttbvtvhcm.gov.vn/thong-tin-hoat-dong/quan-ly-rep-vay-do-aonidiella-aurantii-gay-hai-tren-cay-buoi-1844.html) · [Sở KH&CN Hải Phòng](https://dost.haiphong.gov.vn/trong-trot/bian-phap-phang-tra-mat-sa-sau-banh-hai-tran-cay-an-qua-ca-mai-10456.html)

Lô 25 bổ sung đoạn về bệnh phấn trắng và đốm đen từ bản xem trực tuyến của giáo trình trồng xoài, hướng dẫn quản lý sâu đục trái bưởi ở Bến Tre và Phú Thọ, cùng tài liệu sầu riêng. Các ngắt dòng giữa mệnh đề trong HTML được nối lại theo đoạn gốc. Mẫu đạt 8/16 câu xoài, 22/25 câu bưởi và 18/25 câu sầu riêng. Các câu bị loại có lỗi chữ, thiếu đối tượng khi đọc riêng hoặc nằm ngoài phạm vi giống. [Giáo trình xoài MĐ02](https://ebook.net.vn/ebook/giao-trinh-trong-va-cham-soc-xoai-ma-so-md-02-nghe-trong-xoai-oi-chom-chom-10823/) · [Sở NN&MT Phú Thọ](https://sonnmt.phutho.gov.vn/vi/trong-trot-bao-ve-thuc-vat/chu-dong-phong-tru-sau-duc-qua-buoi?language_content_entity=vi) · [Dự báo sinh vật gây hại Quảng Ngãi](https://iachim.quangngai.gov.vn/upload/2007057/20260518/DB16-31-5-2026_9b99d.pdf)

Lô 26 bổ sung hai chương xoài và bưởi từ phụ lục Quyết định 103/2025/QĐ-UBND của Tuyên Quang, cùng tài liệu về quản lý dịch hại sầu riêng ở Tây Nguyên và phục hồi vườn sau ngập tại Lâm Đồng. Ký hiệu độ C được chuẩn hóa sau khi đối chiếu chữ số mũ trong PDF. Mẫu đạt 22/25 câu xoài, 19/25 câu bưởi và 18/25 câu sầu riêng. Các câu bị loại gồm câu dính tiêu đề, lặp ý và câu thiếu đối tượng khi đọc riêng. [Phụ lục Tuyên Quang](https://www.tuyenquang.gov.vn/vi/post/quy-trinh-san-xuat-mot-so-cay-trong-vat-nuoi-co-gia-tri-kinh-te-cao-tren-dia-ban-tinh-tuyen-quang?id=162966&type=NEWS) · [Viện KHKT Nông Lâm nghiệp Tây Nguyên](https://wasi.org.vn/dinh-huong-mot-so-giai-phap-quan-ly-ky-thuat-tong-hop-cho-san-xuat-sau-rieng-ben-vung-o-tay-nguyen/) · [Bản tin Khuyến nông Lâm Đồng](https://khuyennong.lamdong.gov.vn/UpLoaded/files/2026/Ban%20tin%20khuyen%20nong%202.2025%20%28final%29%20%281%29%20%281%29.pdf)

Lô 27 bổ sung các chương về canh tác và quản lý dịch hại sầu riêng từ kỷ yếu Đại học Cần Thơ, bài về IPHM trên xoài ở Cam Lâm và các đoạn kỹ thuật bưởi từ tài liệu đã lưu. Mẫu đạt 24/35 câu sầu riêng, 26/35 câu xoài và 28/35 câu bưởi. Các câu bị loại có lỗi tên hoạt chất, tên khoa học hoặc phụ thuộc vào bảng, hình hay câu trước. [Kỷ yếu Đại học Cần Thơ](https://coa.ctu.edu.vn/nghien-cuu/tai-lieu-bvtv/1735-tai-lieu-hoi-thao-sau-rieng-2024.html) · [Hội Nông dân Khánh Hòa](https://hoinongdankhanhhoa.org.vn/article/nha-nong-can-biet/bi-kip-trong-xoai-giam-chi-phi-tang-nang-suat-chat-luong.html)

Lô 28 bổ sung các đoạn về bệnh dị dạng xoài, đánh giá tình trạng dinh dưỡng cây xoài tại Sơn La và kỹ thuật chăm sóc, quản lý bệnh hại sầu riêng. Nhóm bưởi giữ 4 câu sau khi loại 50 câu trùng hoặc gần trùng và rà toàn bộ 8 câu ứng viên còn lại. Mẫu xoài và sầu riêng mỗi nhóm đạt 15/20 câu. [Sổ tay thực địa xoài](https://ntfarmers.org.au/wp-content/uploads/2024/12/Mango-Field-Guide-2024_Vietnamese-Version_WEB.pdf) · [Cẩm nang Trung tâm Khuyến nông TP.HCM](https://khuyennongtphcm.vn/wp-content/uploads/2020/08/CN-TRONG-CAY-AN-TRAI.pdf)

Lô 29 bổ sung hướng dẫn trồng, chăm sóc và phòng trừ sâu bệnh cho bưởi da xanh tại Lâm Đồng, nghiên cứu về dinh dưỡng của xoài Cát Hòa Lộc vụ nghịch và hướng dẫn quản lý vườn sầu riêng khi mưa lớn. Rà toàn bộ 20 ứng viên xoài, giữ 14 câu. Mẫu bưởi đạt 16/25 và sầu riêng đạt 20/25. Các câu bị loại có lỗi chính tả, dính phần tài liệu tham khảo hoặc thiếu đối tượng sâu bệnh khi đọc riêng. [Hướng dẫn bưởi da xanh](https://sieuthinhanong.com.vn/nong-nghiep-xanh/ky-thuat-trong-va-cham-soc-cay-buoi-da-xanh-tai-tinh-lam-dong.html) · [Nghiên cứu xoài Cát Hòa Lộc](https://tapchi.vaas.vn/vi/tap-chi/anh-huong-cua-lieu-luong-phan-n-p-k-den-nang-suat-va-chat-luong-qua-xoai-cat-hoa-loc-vu)

Lô 30 bổ sung dự thảo kỹ thuật trồng, chăm sóc và phòng trừ sâu bệnh sầu riêng tại Lâm Đồng, cùng tài liệu về quản lý dịch hại và bảo quản xoài hữu cơ. Mẫu sầu riêng đạt 20/25 và mẫu xoài đạt 18/25. Nhóm bưởi loại 93 câu trùng và giữ một câu về thoát nước sau khi rà. Các câu bị loại khi rà gồm câu dính danh sách, lỗi chữ và câu thiếu đối tượng. [Dự thảo kỹ thuật sầu riêng](https://danhmuc.thuocbvtv.com/quytrinh/detail/16/cay-cong-nghiep-cay-an-qua-quy-trinh-ky-thuat-trong-va-cham-soc-cay-sau-rieng) · [Viện Khoa học Kỹ thuật Nông nghiệp miền Nam](https://iasvn.org/xoai-huu-co-duoc-san-xuat-nhu-the-nao)

Lô 31 bổ sung các đoạn về sâu bệnh cây có múi, bệnh loét vi khuẩn trên bưởi và chương kỹ thuật trồng xoài, cùng các bài tư vấn về rụng quả xoài và chăm sóc sầu riêng. Mẫu bưởi đạt 10/25, xoài đạt 18/25 và sầu riêng đạt 20/25. Các lỗi chính là câu thiếu tên đối tượng khi đọc riêng, lỗi chữ và câu dính tiêu đề. Nhóm bưởi loại 321 câu trùng hoặc gần trùng. [Sổ tay của Trung tâm Khuyến nông Quốc gia](https://khuyennongvn.gov.vn/thu-vien-khuyen-nong/thu-vien-sach-kn/huong-dan-nhan-biet-sau-benh-hai-tren-cay-an-qua-co-mui-va-bien-phap-phong-tru-10954.html)

Lô 32 bổ sung hướng dẫn kỹ thuật xoài lưu tại Đại học Nông Lâm TP.HCM, tư vấn xử lý ra hoa xoài, hướng dẫn canh tác bưởi hữu cơ, bài về bệnh xì mủ và vàng lá thối rễ, cùng tài liệu về canh tác sầu riêng. Mẫu xoài đạt 14/25, bưởi 19/25, sầu riêng 18/25. Nhóm xoài loại 109 câu trùng, chủ yếu trong tài liệu kỹ thuật đã được trích ở nguồn khác. Mẫu loại có lỗi chữ, mảnh câu hoặc tham chiếu thiếu khi đọc riêng. [Đại học Nông Lâm TP.HCM](https://rttc.hcmuaf.edu.vn/en/tin-tuc/cay-xoai-58730) · [Hướng dẫn phòng trừ trên cây có múi của Hà Tĩnh](https://nongthonmoi.hatinh.gov.vn/thoi-tiet-nong-vu/Huong-dan-phong-tru-benh-nut-than-xi-mu-vang-la-thoi-re-tren-cay-an-qua-co-mui-54244.html)

Lô 33 bổ sung hướng dẫn canh tác và bao trái xoài, bài về bệnh thán thư trên xoài và rệp vảy đỏ trên bưởi, cùng tư vấn hạn chế cháy múi và sượng cơm sầu riêng. Nội dung bài rệp vảy đỏ nằm trong một ô bảng dùng để trình bày. Các đoạn được tách theo dấu xuống dòng có sẵn trong HTML. Mẫu xoài đạt 18/25, bưởi 3/4 và sầu riêng 9/23. Nhóm bưởi loại 85 câu trùng. Nhóm sầu riêng loại các đoạn về chỉ tiêu sản lượng, quy hoạch hoặc mô tả hoạt động tập huấn thiếu chi tiết kỹ thuật. [Thán thư trên xoài](https://www.chicucttbvtvhcm.gov.vn/chuyen-de-ky-thuat/benh-than-thu-hai-xoai-407.html) · [Rệp vảy đỏ trên bưởi](https://www.chicucttbvtvhcm.gov.vn/chuyen-de-ky-thuat/quan-ly-rep-vay-do-aonidiella-aurantii-gay-hai-tren-cay-buoi-1844.html)

Lô 34 bổ sung hướng dẫn bưởi da xanh theo VietGAP, các đoạn về kiến vàng và phòng trừ sâu bệnh dùng chung cho bưởi, cùng bài về quản lý bệnh xì mủ và thối rễ sầu riêng. Các đoạn đặc tính cây xoài trong khóa luận dùng ánh xạ ký tự từ lớp chữ PDF. Mẫu xoài đạt 18/30, bưởi 19/30 và sầu riêng 13/18. Các câu loại gồm mảnh câu, tham chiếu thiếu, lỗi ký tự và câu về giá bán. [Trồng và chăm sóc bưởi da xanh theo VietGAP](https://tuoitre.vn/khoahocphothong/trong-va-cham-soc-buoi-da-xanh-theo-mo-hinh-vietgap-104204054.htm) · [Kiến vàng trong vườn bưởi](https://khuyennongvn.gov.vn/guong-san-xuat-gioi/nuoi-kien-vang-trong-vuon-buoi-huong-di-ben-vung-tu-vung-dat-tan-chau-31132.html)

Thử nghiệm với tám bài tiếng Việt của Plantix có 12/40 câu mẫu đạt. Rà mẫu phát hiện lỗi dịch tên dịch hại và giai đoạn phát triển, câu có thể làm ngược nghĩa hướng dẫn và bài về một loài ruồi chưa xác định được liên quan tới xoài tại Việt Nam. Kết quả thử được lưu trong `data/corpus-30k-work/batch-35-plantix-pilot/`. [Thư viện Plantix](https://www.plantix.net/vi/library/plant-diseases/)

Lô 35 ghép lại các dòng PDF trong báo cáo Quảng Ninh để lấy các đoạn về vàng lá và rầy chổng cánh dùng chung cho cây có múi. Lô bổ sung nội dung về bao trái và thán thư xoài, rầy xanh bốn chấm hại sầu riêng tại Bến Tre và phục hồi vườn sau hạn mặn. Rà toàn bộ 88 câu sau lọc tự động, giữ 11/22 câu xoài, 16/25 câu bưởi và 33/41 câu sầu riêng. [Báo cáo Quảng Ninh](https://www.quangninh.gov.vn/PublishingImages/Lists/ThongTinTraCuu/NewForm/Baocaotonghopvabaocaotomtatvanglacam.pdf) · [Nghiên cứu rầy xanh bốn chấm](https://scholar.dlu.edu.vn/thuvienso/bitstream/DLU123456789/155331/1/CVv215S032021003.pdf)

Lô 36 bổ sung báo cáo kỹ thuật xoài tại Cam Lâm, nội dung phòng sâu đục quả và canh tác hữu cơ cho bưởi, cùng hướng dẫn tưới và bón phân sầu riêng. Rà toàn bộ 103 câu sau lọc tự động, giữ 56 câu. Bốn câu được chọn từ bản quét quy trình Phytophthora sau đối chiếu hai bộ OCR đã có trong corpus. [Báo cáo Cam Lâm](https://asisov.org.vn/den-nam-2024/hoan-thien-qtct-bao-quan-03-giong-xoai-cat-hoa-loc-uc-va-canh-nong-tai-cam-lam-khanh-hoa-802.html) · [Sâu đục quả bưởi](https://baocantho.com.vn/khuyen-cao-nha-vuon-ap-dung-cac-bien-phap-khan-cap-phong-chong-sau-duc-qua-buoi-a63501.html) · [Quy trình Phytophthora](https://wasi.org.vn/quy-trinh-ky-thuat-quan-ly-benh-phytophthora-hai-sau-rieng/)

Lô 37 bổ sung mô tả dấu vết bọ cắt lá và vòi voi đục ngọn trên xoài, tác dụng của bao trái xoài, chăm sóc bưởi giai đoạn quả non và kỹ thuật giảm hư hỏng sau thu hoạch. Phần sầu riêng có thêm nghiên cứu theo dõi độ ẩm đất tại vườn. Sau khi loại 113 câu trùng, rà toàn bộ 105 ứng viên và giữ 52 câu, trong đó có 40 câu xoài và bưởi. [Sâu hại xoài](https://nongthonmoi.hatinh.gov.vn/Nha-nong-can-biet/Phong-tru-sau-hai-xoai-33173.html) · [Chăm sóc bưởi giai đoạn quả non](https://sonnmt.phutho.gov.vn/vi/trong-trot-bao-ve-thuc-vat/ky-thuat-cham-soc-va-phong-tru-sau-benh-gay-hai-buoi-thoi-ky-qua-non) · [Bảo quản quả bưởi](https://vnua.edu.vn/tin-tuc-su-kien/tin-hoat-dong-khac/tap-huan-ky-thuat-bao-quan-qua-buoi-sau-thu-hoach-tai-xa-tran-phu-chuong-my-ha-noi-56314)

Lô 38 bổ sung nội dung tư vấn nhận diện bệnh và phòng trừ sâu hại xoài, phục hồi vườn bưởi sau ngập, cùng các đoạn về triệu chứng sâu bệnh trên sầu riêng. Với trang hỏi đáp, hồ sơ chỉ lưu phần trả lời chuyên môn và URL bài gốc. Sau khi loại 196 câu trùng hoặc gần trùng, rà toàn bộ 121 ứng viên và giữ 82 câu. [Tư vấn kỹ thuật xoài](https://www.bannhanong.vn/cauhoi/NTI4/index.bnn) · [Bản tin Khuyến nông số 4/2024](https://khuyennongvn.gov.vn/data/documents/0/2024/10/22/hangweb/so-4-da-nen.pdf#page=27) · [Thư viện Thực hành Nông nghiệp Tốt](https://gap.org.vn/gioi-thieu-ve-cay-sau-rieng/)

Lô 39 thu thêm câu từ các tài liệu đã có trong danh mục. Nội dung gồm nghiên cứu cắt tỉa xoài Cát Hòa Lộc ở Phù Cát, nhận diện sâu đục trái và nhện hại bưởi, cùng nghiên cứu bệnh xì mủ sầu riêng. Phần nghiên cứu xoài giữ vị trí khối chữ gốc khi ghép văn bản bị ngắt giữa các cột. Rà toàn bộ 179 ứng viên, giữ 84 câu. [Nghiên cứu cắt tỉa xoài](https://tapchi.vaas.vn/vi/tap-chi/nghien-cuu-bien-phap-cat-tia-thich-hop-cho-xoai-cat-hoa-loc-tai-huyen-phu-cat-tinh-binh) · [Các chuyên đề sâu hại bưởi](https://vietlinh.net/ky-thuat-trong-cay-buoi-buoi-da-xanh-buoi-dien-buoi-nam-roi/)

Lô 40 bổ sung ghi nhận thử nghiệm dầu khoáng phòng trừ bọ trĩ trên xoài Cát Hòa Lộc ở Cam Lâm, các đoạn về sâu bệnh bưởi và kỹ thuật chăm sóc vườn cây ăn quả khi hạn mặn hoặc ngập úng, cùng bài về IPHM và phục hồi sầu riêng của cán bộ chuyên môn Khánh Hòa. Phần văn bản SOFRI được trích theo đoạn HTML gốc, bỏ bảng. Sau khi loại 28 câu trùng hoặc gần trùng, rà toàn bộ 106 ứng viên và giữ 75 câu. [Thử nghiệm trên xoài Cát Hòa Lộc](https://baokhanhhoa.vn/kinh-te/202204/de-trai-xoai-nang-suat-chat-luong-8247981/) · [Hướng dẫn của SOFRI](https://sofri.org.vn/vi/cac-giai-phap-phong-chong-han-man-cho-cay-an-qua-vung-dong-bang-song-cuu-long-mua-kho-2025-2026.html) · [Bản tin Khánh Hòa số 4/2025](https://tamnongkhanhhoa.vn/tenants/tamnong/mods/doc/files/KHCN%20sang%20tao%20so%204%20-%202025.pdf#page=57)

Lô 41 bổ sung các đoạn về phòng trừ ruồi đục quả trên xoài, xử lý sâu bệnh trước và sau thu hoạch, sử dụng kiến vàng trên cây có múi và thử nghiệm chế phẩm sinh học trên bưởi da xanh. Tài liệu tập huấn kiểm dịch được lưu theo thời điểm xuất bản. Lô loại 371 câu trùng, rồi rà toàn bộ 127 ứng viên và giữ 50 câu. [Đề tài quản lý ruồi hại quả](https://baodongthap.vn/nghiem-thu-de-tai-bien-phap-quan-ly-ruoi-hai-qua-tren-dien-rong-a41364.html) · [Tài liệu tập huấn của Cục Bảo vệ thực vật](https://sansangxuatkhau.ppd.gov.vn/FileUpload/Documents/220624_tap_huan_msvt_finalpdf.pdf) · [Bản tin Khuyến nông số 11/2022](https://khuyennongvn.gov.vn/data/documents/0/2022/12/30/hangweb/ban-tin-khuyen-nong-so-11-th.pdf#page=17)

Lô 42 trích các chương phòng trừ dịch hại xoài và cây có múi, cùng nội dung quản lý ra hoa, tỉa quả và hạn chế sượng cơm trên sầu riêng, từ phần giáo trình đọc công khai. Các đoạn được ghép theo dòng và số trang in. Rà toàn bộ 323 ứng viên sau lọc trùng, giữ 164 câu. Các lỗi thường gặp là dòng tiêu đề dính câu, chữ bị lỗi và câu chỉ nói về cây ngoài phạm vi. [Giáo trình xoài](https://www.zun.vn/tai-lieu/giao-trinh-trong-va-cham-soc-xoai-54496/) · [Giáo trình quản lý dịch hại cây có múi](https://www.zun.vn/tai-lieu/giao-trinh-quan-ly-dich-hai-cay-co-mui-54370/) · [Giáo trình chăm sóc sầu riêng](https://www.zun.vn/tai-lieu/giao-trinh-cham-soc-sau-rieng-54613/)

Lô 43 bổ sung đoạn kỹ thuật về rầy xoài, sâu đục trái và bệnh hại xoài từ bản trích sách của Nguyễn Phước Tuyền và Võ Hùng Nhiệm, cùng các đoạn về nhận diện sâu đục trái bưởi và quản lý dịch hại cây có múi. Sau khi loại 19 câu trùng hoặc gần trùng, rà toàn bộ 257 ứng viên và giữ 176 câu. Các câu bị loại gồm lỗi chữ, câu về giống ngoài phạm vi và đoạn quảng bá vật tư. [Bản trích kỹ thuật trồng xoài](https://doc.edu.vn/tai-lieu/ky-thuat-trong-xoai-49373/) · [Tài liệu nhận diện sâu đục trái bưởi](https://www.dichvukhuyennong.com/r/BIEN-PHAP-K%E1%BB%B8-THUAT-PHONG-TRU-HIEU-QUA-SAU-DUC-TRAI-BUOI-DA-XANH.html) · [Kỹ thuật canh tác cây có múi](https://kongchro.vista.gov.vn/science-technology/trong-trot/ap-dung-tien-bo-ky-thuat-trong-canh-tac-cay-an-qua-co-mui-9.html)

Lô 44 bổ sung các đoạn về khảo nghiệm thuốc trừ bệnh thán thư trên xoài theo quy phạm năm 2002, nghiên cứu nấm đối kháng của Học viện Nông nghiệp Việt Nam và giáo trình chuẩn bị đất trồng cây có múi. Lô loại 268 câu trùng hoặc gần trùng, rồi rà toàn bộ 196 ứng viên và giữ 111 câu. Các lỗi gồm tiêu đề dính câu và ký hiệu độ dốc bị mất khi trích văn bản. [Quy phạm khảo nghiệm năm 2002](https://dulieuphapluat.vn/van-ban/nong-nghiep-van-ban/tieu-chuan-nganh-10-tcn-5162002-ve-quy-pham-khao-nghiem-tren-dong-ruong-hieu-luc-phong-tru-benh-than-thu-hai-cay-xoai-cua-cac-thuoc-tru-benh-do-bo-nong-nghiep-va-phat-trien-nong-thon-ban-hanh-635384.html) · [Nghiên cứu nấm đối kháng](https://vnua.edu.vn/tin-tuc-su-kien/nghien-cuu-khoa-hoc/tuyen-chon-nam-trichoderma-spp.-co-kha-nang-doi-khang-voi-tac-nhan-gay-benh-than-thu-tren-cay-xoai-52157) · [Giáo trình chuẩn bị đất](https://www.zun.vn/tai-lieu/giao-trinh-chuan-bi-dat-trong-cay-co-mui-54329/)

Lô 45 bổ sung nghiên cứu về sâu đục trái bưởi ở Tiền Giang, các đoạn canh tác và quản lý dịch hại từ một bài tổng hợp về bưởi, cùng kết quả nghiên cứu về bao trái và bệnh thán thư trên xoài. Sau khi loại 592 câu trùng hoặc gần trùng, rà toàn bộ 346 ứng viên và giữ 239 câu. Lô loại các danh sách thương phẩm trong bài tổng hợp khi thiếu nguồn kỹ thuật gốc để đối chiếu. [Nghiên cứu sâu đục trái bưởi](https://www.thuvientailieu.vn/tai-lieu/nghien-cuu-dac-diem-hinh-thai-sinh-hoc-sau-duc-trai-buoi-citripestis-sagittiferella-moore-lepidoptera-pyralidae-tai-tien-64629/) · [Bài tổng hợp về bưởi](https://baokhuyennong.com/cay-buoi/) · [Nghiên cứu xoài rải vụ](https://www.thuvientailieu.vn/tai-lieu/de-tai-san-xuat-xoai-rai-vu-theo-huong-gap-tai-huyen-cao-lanh-tinh-dong-thap-27182/)

Lô 46 bổ sung kết quả quản lý mọt và sâu đục thân, cành trên xoài và sầu riêng tại Vĩnh Long, các đoạn nghiên cứu của Viện Cây ăn quả miền Nam và kỹ thuật canh tác bưởi trong Quyết định 30/2024/QĐ-UBND của Thái Bình. Sau khi loại 58 câu trùng, rà toàn bộ 116 ứng viên và giữ 60 câu. Các đoạn thủ tục truy xuất chung, thống kê thị trường và câu có ký hiệu sai trong bản trích bị loại khi rà. [Nghiên cứu quản lý mọt và sâu đục thân](https://www.thuvientailieu.vn/tai-lieu/xay-dung-mo-hinh-quan-ly-tong-hop-mot-xyleborus-fornicatus-xyleborus-similis-va-sau-duc-thancanh-plocaederus-ruficornis-63554/) · [Báo cáo của Viện Cây ăn quả miền Nam](https://doc.edu.vn/tai-lieu/bao-cao-ket-qua-nghien-cuu-va-chuyen-giao-cong-nghe-cua-vien-cay-an-qua-mien-nam-nam-2006-2007-52193/) · [Quy trình sản xuất cây bưởi](https://dulieuphapluat.vn/van-ban/linh-vuc-khac-van-ban/quyet-dinh-302024qd-ubnd-ve-quy-trinh-san-xuat-mot-so-cay-trong-thuy-san-tren-dia-ban-tinh-thai-binh-1202198.html)

Lô 47 trích các đoạn nhận diện bệnh hại cây có múi và sầu riêng trong giáo trình, hướng dẫn trồng bưởi da xanh của Trạm Khuyến nông Cù Lao Dung và kỹ thuật chăm sóc xoài giai đoạn ra hoa. Một số mục liệt kê đủ câu được bổ sung dấu chấm cuối câu và lưu chỉ số khối gốc. Sau khi loại 88 câu trùng hoặc gần trùng, rà toàn bộ 150 ứng viên và giữ 93 câu. Lô loại những đoạn có tên tác nhân sai, tiêu đề dính câu hoặc nội dung giới thiệu thương phẩm. [Giáo trình bệnh cây chuyên khoa](https://tailieu.tv/tai-lieu/giao-trinh-benh-cay-chuyen-khoa-phan-2-54101/) · [Tài liệu trồng bưởi](https://www.thuvientailieu.vn/tai-lieu/cai-tao-dat-trong-buoi-tren-vung-dat-chuyen-doi-64824/) · [Kỹ thuật chăm sóc xoài ra hoa](https://camnangcaytrong.com/bien-phap-dong-bo-xu-ly-xoai-ra-hoa-dong-loat-dau-nhieu-qua-bang-hoa-chat-nd4306.html)

Cả 413 mục nguồn bổ sung có hồ sơ đối chiếu. Ba mục ghi giấy phép CC BY-NC 4.0, 140 mục có thông báo bản quyền và 270 mục chưa xác minh quyền phát hành lại. Danh mục 224 mục nguồn ban đầu chưa có trường quyền phát hành theo cấu trúc này. Hồ sơ nguồn, báo cáo rà và phép đo nằm trong `data/corpus-30k-work/batch-47/`. Quyết định rà của từng lô lưu trong các tệp `batch-*-audit.jsonl` ở thư mục cha.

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

## Tái lập lô cuối từ dữ liệu lưu cục bộ

Lệnh dưới đây cần lô 46, khối nguồn đã trích xuất và quyết định rà của lô 47. Dùng thư mục đầu ra mới để giữ nguyên `raw-v1`. Lệnh xử lý các tệp cục bộ.

```sh
.venv/bin/python extend_raw_corpus.py \
  --baseline data/corpus-30k-work/batch-46 \
  --input data/corpus-10k/input \
  --scope data/corpus-30k-work/batch-47-scopes.json \
  --out data/corpus-30k-work/replay-47 \
  --audit data/corpus-30k-work/batch-47-audit.jsonl \
  --sample-size 400 --target 30000 --require-rights --audit-seed raw-30k-47
```

Đã kiểm lại lô cuối bằng lệnh này với đầu ra tạm. Corpus, danh mục nguồn, báo cáo và mẫu rà có nội dung trùng khớp từng byte với lô đã chốt. Mã băm của bản chốt nằm trong [snapshot manifest](../corpus/snapshot_v1.json).
