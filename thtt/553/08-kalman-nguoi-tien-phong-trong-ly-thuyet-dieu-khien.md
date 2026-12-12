---
layout: thtt_article
title: "Kalman – Người tiên phong trong lý thuyết điều khiển"
slug: "08-kalman-nguoi-tien-phong-trong-ly-thuyet-dieu-khien"
section: "Lịch sử toán học"
author: "Đặng Thị Kiêm Hồng (Đại học Tài chính Kế toán Quảng Ngãi)"
issue: 553
month: 7
year: 2023
magazine_pages: "38–41"
pages: "38–41"
lang: vi
permalink: /thtt/553/08-kalman-nguoi-tien-phong-trong-ly-thuyet-dieu-khien/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/553/photos/sec-lich-su.webp' | relative_url }}" alt="Chuyên mục Lịch sử toán học">
</figure>

Nhân dịp kỷ niệm 133 năm ngày sinh của Chủ tịch Hồ Chí Minh, tôi xin giới thiệu về cuộc đời và sự nghiệp của một kỹ sư điện, nhà toán học, nhà phát minh người Mỹ gốc Hungary **Rudolf Emil Kalman** (tiếng Hungary: *Kálmán Rudolf Emil*) có cùng ngày sinh với Bác Hồ kính yêu. Ông được xem là đồng phát minh và phát triển của *bộ lọc Kalman*, một thuật toán toán học cung cấp một cách tiếp cận đệ quy cho vấn đề lọc, được sử dụng rộng rãi trong xử lý tín hiệu, hệ thống điều khiển và dẫn đường, hoa tiêu và điều khiển. Lý thuyết Kalman, được thiết lập vào đầu những năm 1960, đã mang lại một cải cách cơ bản cho kỹ thuật điều khiển và từ đó đặt nền móng cho sự phát triển nhanh chóng của lý thuyết điều khiển hiện đại. Để ghi nhận đóng góp này, Tổng thống Hoa Kỳ Barack Obama đã trao cho ông *Huân chương Khoa học Quốc gia* ngày 7 tháng 10 năm 2009.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/553/photos/photo-kalman.webp' | relative_url }}" alt="Chân dung Rudolf Emil Kalman (1930–2016)">
  <figcaption>Rudolf Emil Kalman (1930–2016)</figcaption>
</figure>

Rudolf Emil Kalman sinh ngày 19 tháng 5 năm 1930 tại Budapest, thủ đô của Hungary, là con trai của Otto và Ursula Kalman (née Grundmann) – một kỹ sư điện. Gia đình di cư từ Hungary đến Hoa Kỳ trong Thế chiến thứ hai. Năm 1943, khi chiến tranh ở Địa Trung Hải về cơ bản đã kết thúc, họ di cư qua Thổ Nhĩ Kỳ, Châu Phi và cuối cùng đưa họ đến Youngstown, Ohio vào năm 1944. Rudolf theo học trường Cao đẳng Youngstown ở đó trong 3 năm trước khi vào Viện Công nghệ Massachusetts (MIT), Hoa Kỳ. Kalman lần lượt nhận bằng cử nhân và thạc sĩ về kỹ thuật điện tại MIT vào năm 1953 và 1954. Kalman hoàn tất bằng tiến sĩ vào năm 1957 tại Đại học Columbia ở thành phố New York.

Mối quan tâm ban đầu của ông đối với các hệ thống điều khiển được thể hiện rõ ràng qua nghiên cứu của ông tại MIT và đặc biệt là ở Đại học Columbia. Nghiên cứu ban đầu của ông dựa trên khái niệm về các biểu diễn biến trạng thái, được nâng cao về mặt toán học nhưng được thúc đẩy bởi các vấn đề thực tế. Ông cũng đã cho thấy, ngay từ những năm đầu tiên này, cách tiếp cận nghiên cứu mang tính cá nhân cao đã tiếp tục trong suốt phần còn lại cho sự nghiệp rực rỡ của ông. Từ năm 1957 đến năm 1958, Kalman được tuyển dụng với tư cách là kỹ sư nhân viên tại Phòng thí nghiệm nghiên cứu của IBM ở Poughkeepsie, New York. Trong thời gian đó, ông đã có những đóng góp quan trọng trong việc thiết kế các hệ thống kiểm soát dữ liệu lấy mẫu tuyến tính bằng cách sử dụng tiêu chí hiệu suất bậc hai, cũng như trong việc sử dụng Lý thuyết Lyapunov để phân tích và thiết kế các hệ thống điều khiển. Vào thời điểm đó, ông đã thấy trước tầm quan trọng của máy tính kỹ thuật số đối với các hệ thống quy mô lớn.

Năm 1958, Kalman gia nhập Viện Nghiên cứu Cao cấp (RIAS) do Solomon Lefschetz quá cố thành lập. Ông bắt đầu với tư cách là một nhà nghiên cứu toán học và sau đó được thăng chức Phó Giám đốc Nghiên cứu. Năm 1958, Văn phòng Nghiên cứu Khoa học Không quân (AFOSR) đã tài trợ cho Kalman và Bucy để thực hiện nghiên cứu nâng cao về ước lượng và kiểm soát tại RIAS. Cuối tháng 11 năm 1958, không lâu sau khi đến RIAS, Kalman bắt chuyến tàu trở về Baltimore sau chuyến thăm Princeton. Vào khoảng 11 giờ tối, đoàn tàu đã dừng lại khoảng một giờ ngay bên ngoài Baltimore. Đã muộn, ông mệt mỏi và đau đầu. Trong khi bị mắc kẹt trên tàu trong giờ đó, một ý tưởng nảy ra trong đầu ông: *Tại sao không áp dụng khái niệm biến trạng thái cho bài toán bộ lọc Wiener–Kolmogorov.* Ông đã quá mệt mỏi để nghĩ nhiều hơn về điều đó vào buổi tối hôm đó, nhưng nó đánh dấu sự khởi đầu của một số đóng góp tiên phong thực sự cho lý thuyết điều khiển hiện đại.

Ý tưởng của Kalman đã được phản hồi với một số sự hoài nghi giữa các đồng nghiệp của mình và ông ấy đã chọn một tạp chí kỹ thuật cơ khí (chứ không phải là một tạp chí kỹ thuật điện) để xuất bản. Bài báo thứ hai của ông, về trường hợp thời gian liên tục và đồng tác giả với Bucy, đã từng bị từ chối bởi vì – như một phản biện đã nói – một bước trong chứng minh "không thể là sự thật" (trong khi đó là sự thật). Ông kiên trì trình bày bộ lọc của mình và ngay lập tức có nhiều sự chấp nhận hơn ở những nơi khác. Nó nhanh chóng trở thành cơ sở cho các đề tài nghiên cứu tại nhiều trường đại học và là chủ đề của hàng trăm luận án tiến sĩ về kỹ thuật điện trong khoảng một thập kỷ sau đó.

Các bài giảng và ấn phẩm của ông trong khoảng thời gian đó cho thấy khả năng sáng tạo to lớn của ông và việc ông tìm kiếm một lý thuyết điều khiển thống nhất. Nghiên cứu của ông về các khái niệm hệ thống cơ bản, chẳng hạn như khả năng kiểm soát và khả năng quan sát, đã giúp đặt nền tảng lý thuyết vững chắc cho một số khía cạnh cấu trúc hệ thống kỹ thuật quan trọng nhất. Ông đã thống nhất, trong cả trường hợp thời gian rời rạc và thời gian liên tục, lý thuyết và thiết kế của các hệ thống tuyến tính đối với các tiêu chí bậc hai. Ông đã có công giới thiệu công trình của Caratheodory trong lý thuyết điều khiển tối ưu và làm rõ mối tương quan giữa nguyên lý cực đại của Pontryagin và phương trình Hamilton–Jacobi–Bellman, cũng như phép tính biến phân nói chung. Nghiên cứu của ông không chỉ nhấn mạnh tính tổng quát của toán học mà còn được hướng dẫn bởi việc sử dụng máy tính kỹ thuật số như một phần không thể thiếu trong quá trình thiết kế và triển khai hệ thống điều khiển.

Năm 1964, Kalman đến Đại học Stanford, nơi ông được liên kết với các khoa Kỹ thuật Điện, Cơ học và hoạt động nghiên cứu. Trong thời kỳ đó, những nỗ lực nghiên cứu của ông chuyển hướng sang các vấn đề cơ bản liên quan đến lý thuyết thực chứng và lý thuyết hệ thống đại số. Một lần nữa, ông đã mở ra những con đường nghiên cứu mới trong một lĩnh vực mới và những đóng góp của ông đã giúp định hình một lĩnh vực nghiên cứu mới trong lý thuyết hệ thống hiện đại. Kalman không chỉ định hình lĩnh vực lý thuyết điều khiển hiện đại mà còn thúc đẩy việc sử dụng rộng rãi nó. Với cách trình bày cuốn hút, các bài giảng của ông tại các trường đại học, hội nghị và ngành công nghiệp đã thu hút vô số nhà nghiên cứu chịu ảnh hưởng lớn từ ý tưởng của ông.

Năm 1971, Kalman được bổ nhiệm làm giáo sư nghiên cứu sau đại học tại Khoa Toán học, Kỹ thuật điện, Kỹ thuật công nghiệp và Hệ thống, Đại học Florida ở Gainesville. Ông cũng trở thành Giám đốc của Trung tâm lý thuyết hệ thống toán học, các hoạt động giáo dục và nghiên cứu của ông liên quan đến các khoa kỹ thuật điện, kỹ thuật công nghiệp và toán học. Hai năm sau, trong khi tiếp tục giữ các vị trí này tại Đại học Florida, ông cũng trở thành Giáo sư tại Eidgenössische Technische Hochschule ở Zürich, Thụy Sĩ. Kalman thôi giữ chức vụ tại Đại học Florida năm 1992 và tại Eidgenössische Technische Hochschule ở Zürich năm 1997. Ông cũng đóng vai trò cố vấn khoa học cho các trung tâm nghiên cứu ở Ecole des Mines de Paris, Pháp.

Kalman đã xuất bản hơn 50 bài báo kỹ thuật, đồng tác giả cuốn sách *"Chủ đề trong lý thuyết hệ thống toán học"* (McGraw-Hill, 1969) với Peter L. Falb, Michael A. Arbib và có nhiều bài giảng. Ông là thành viên của nhiều hội nghề nghiệp và phục vụ trong ban biên tập của nhiều tạp chí. Năm 1962, ông được Viện Hàn lâm Khoa học Maryland vinh danh là Nhà khoa học trẻ xuất sắc của năm. Ông trở thành thành viên của IEEE năm 1964. Năm 1974, ông nhận Huân chương Danh dự của IEEE, *"Vì đã đi tiên phong trong các phương pháp hiện đại trong lý thuyết hệ thống, bao gồm các khái niệm về khả năng kiểm soát, khả năng quan sát, lọc và cấu trúc đại số."* Ông cũng nhận được Huy chương Thế kỷ của IEEE năm 1984, giải thưởng Steele của Hiệp hội Toán học Hoa Kỳ năm 1987 và giải thưởng Bellman của Hội đồng Điều khiển Tự động Hoa Kỳ năm 1997.

Năm 1985, năm đầu tiên Quỹ Inamori trao giải thưởng Kyoto, Kalman được trao giải thưởng Kyoto về Công nghệ tiên tiến. Trong chuyến thăm Nhật Bản để nhận giải thưởng Kyoto, ông đã nói với báo chí về một biểu tượng mà ông đã nhìn thấy lần đầu tiên trong một quán rượu ở Colorado Springs vào năm 1962 và nó đã gây ấn tượng với ông:

> *Người nhỏ bé bàn luận về người khác.*
> *Người bình thường thảo luận về các sự kiện.*
> *Người lớn thảo luận về ý tưởng.*

Ông cảm thấy công việc của mình liên quan đến các ý tưởng. Kalman là thành viên của Viện Hàn lâm Khoa học Quốc gia Hoa Kỳ, Viện Hàn lâm Kỹ thuật Quốc gia Hoa Kỳ, Viện Hàn lâm Khoa học và Nghệ thuật Hoa Kỳ, đồng thời là thành viên nước ngoài của Viện Hàn lâm Khoa học Pháp, Hungary và Nga. Năm 1990, nhân dịp sinh nhật lần thứ sáu mươi của Kalman, một hội nghị chuyên đề quốc tế đặc biệt đã được triệu tập với mục đích tôn vinh những thành tựu tiên phong của ông trong lý thuyết hệ thống toán học. Vào ngày 19 tháng 2 năm 2008, Học viện Kỹ thuật Quốc gia Hoa Kỳ đã trao cho Kalman Giải thưởng Draper, giải thưởng uy tín nhất của Quốc gia về kỹ thuật, tại Washington, DC. Trong một buổi lễ tại Nhà Trắng vào ngày 7 tháng 10 năm 2009, Kalman đã được Tổng thống Hoa Kỳ Barack Obama trao tặng Huân chương Khoa học Quốc gia. Ông đã được trao nhiều bằng tiến sĩ danh dự từ các trường đại học khác. Năm 2012, ông trở thành một thành viên của Hội Toán học Hoa Kỳ. Ông mất vào một buổi sáng ngày 2 tháng 7 năm 2016 tại nhà riêng ở Gainesville, Florida. Kalman qua đời vài tuần trước khi trao bằng tiến sĩ danh dự của Politecnico di Milano, vì vậy vợ ông là Dina đã thay mặt ông tham dự buổi lễ được tổ chức tại Politecnico di Milano vào ngày 12 tháng 9 năm 2016.

Có thể nói Kalman là người đi đầu trong việc phát triển một lý thuyết chặt chẽ về các hệ thống điều khiển. Trong số nhiều đóng góp nổi bật của ông là việc xây dựng và nghiên cứu hầu hết các khái niệm không gian trạng thái cơ bản (bao gồm khả năng điều khiển, khả năng quan sát, tính tối thiểu, khả năng thực hiện được từ dữ liệu đầu vào/đầu ra, phương trình Riccati, điều khiển bậc hai tuyến tính và nguyên tắc phân tách) phổ biến ngày nay trong kiểm soát. Tác động của bộ lọc Kalman đối với tất cả các lĩnh vực toán học, kỹ thuật và khoa học ứng dụng là rất lớn: từ hướng dẫn của tàu vũ trụ Apollo và máy bay thương mại, đến xử lý dữ liệu địa chấn, thiết bị nhà máy điện hạt nhân, mô hình nhân khẩu học và kinh tế lượng.

Những ý tưởng về thống kê của Kalman rất kích thích tư duy và ông đã viết một số bài báo thú vị về chủ đề này kể từ khi nghỉ hưu. Ví dụ, ông đã có một bài giảng không chính thức được xuất bản dưới tên *Xác suất và khoa học* (1993), trong đó ông (trích dẫn từ một bài phê bình của Zeno G. Swijtink) than thở về sự phát triển bùng nổ của các ứng dụng xác suất sau Thế chiến thứ hai và đặt câu hỏi liệu xác suất có tồn tại trong thế giới thực hay không. Năm 1995, ông đã xuất bản *Tính ngẫu nhiên và xác suất*, và vào năm 2002, ông đã thảo luận về *Mô hình thống kê là gì?* Ông tin rằng khái niệm hiện được chấp nhận về một mô hình thống kê là không khoa học; đúng hơn, đó là sự phỏng đoán về những gì có thể cấu thành thực tế mà không có yếu tố phản hồi quan trọng. Như Bertrand Russell đã nói: *"Nói một cách đại khái, những gì chúng ta biết là khoa học và những gì chúng ta không biết là triết học."* Trong bối cảnh khoa học, nhưng có lẽ không phải trong lĩnh vực ứng dụng, ông e rằng mô hình thống kê ngày nay thuộc về lĩnh vực triết học.

## Tài liệu tham khảo

1. Grewal, M. S., & Andrews, A. P. (2014). *Kalman filtering: Theory and Practice with MATLAB.* John Wiley & Sons.
2. Wikipedia: *Rudolf E. Kálmán*.
3. ETH Zürich: *Rudolf E. Kalman*.
4. MacTutor History of Mathematics: *Biographies / Kalman*.
5. UNC Chapel Hill: *The Kalman Filter — Rudolf Kalman*.
