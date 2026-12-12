---
layout: thtt_article
title: "Những điều kỳ lạ xung quanh câu chuyện phát minh ra phép toán lôgarit"
slug: 08-nhung-dieu-ky-la-xung-quanh-cau-chuyen-phat-minh-ra-phep-toan-logarit
section: "Lịch sử toán học"
author: "Lê Quốc Hán, Lê Thị Ngọc Thúy"
issue: 492
month: "06"
year: 2018
magazine_pages: "22-23, 34"
pages: [24, 25, 36]
lang: vi
permalink: /thtt/492/08-nhung-dieu-ky-la-xung-quanh-cau-chuyen-phat-minh-ra-phep-toan-logarit/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/492/photos/header-lich-su-toan-hoc.webp' | relative_url }}" alt="Chuyên mục Lịch sử toán học">
</figure>

*Lê Quốc Hán (Trường ĐH Vinh) – Lê Thị Ngọc Thúy (Trường CĐSP Nghệ An)*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/492/photos/photo-john-napier.webp' | relative_url }}" alt="Chân dung John Napier (1550–1617)">
  <figcaption>John Napier (1550–1617) — Cha đẻ của phép toán lôgarit.</figcaption>
</figure>

## 1. Cuộc đời kỳ lạ của John Napier

John Napier (1550–1617) là một nhà toán học Scotland sống vào thời kỳ đầy biến động tôn giáo và chính trị của châu Âu thế kỷ XVI–XVII. Ông sinh ra khi cha ông mới 16 tuổi, tại Lâu đài Merchiston gần Edinburgh. Napier là một con người cực kỳ đa tài và lập dị: ông không phải là một nhà toán học chuyên nghiệp mà chỉ xem toán học như một thú tiêu khiển bên cạnh các công việc điền trang, nghiên cứu thần học và sáng chế quân sự.

Năm 1593, Napier xuất bản tác phẩm thần học nổi tiếng *A Plaine Discovery of the whole Revelation of Saint John*, trong đó ông dùng lập luận toán học để bình giải sách Khải huyền. Đương thời, ông nổi tiếng khắp vùng là một "phù thủy" có phép màu kỳ bí. Trong dân gian Scotland còn lưu truyền hai giai thoại thú vị về sự thông minh và óc hài hước của ông:

- **Giai thoại con gà trống đen:** Khi nghi ngờ một trong những người hầu ăn trộm trong lâu đài, Napier bôi muội than lên lưng một con gà trống đen rồi nhốt nó vào phòng tối. Ông gọi từng người hầu vào vuốt lưng con gà, tuyên bố rằng con gà có phép thần sẽ gáy vang khi kẻ trộm chạm vào. Kẻ trộm sợ hãi không dám chạm vào con gà nên đi ra với bàn tay sạch bóng, trong khi tất cả những người vô tội đều dính đầy muội than. Nhờ đó, Napier tìm ra thủ phạm ngay lập tức.
- **Giai thoại đàn bồ câu:** Khi đàn bồ câu của người hàng xóm liên tục sang phá ruộng lúa mì nhà mình, Napier nhiều lần nhắc nhở nhưng người hàng xóm thách thức rằng ông cứ bắt lấy chúng nếu bắt được. Napier liền rải những hạt đậu tẩm rượu mạnh ra ruộng; đàn bồ câu ăn say mèm nằm la liệt trên đồng, và ông chỉ việc thong thả gom chúng vào bao tải.

## 2. Phát minh phép tính lôgarit

Tên tuổi của John Napier gắn liền với bốn thành tựu toán học lớn: phép tính lôgarit, quy tắc các phần vòng tròn trong lượng giác cầu, các công thức tương tự Napier, và bộ thanh tính toán (gọi là "xương Napier").

Trong bối cảnh thiên văn học và hàng hải thế kỷ XVI–XVII đòi hỏi những phép nhân, chia, khai căn các số rất lớn với độ chính xác cao, Napier đã nảy ra ý tưởng thiên tài biến phép nhân thành phép cộng thông qua một mô hình động học.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/492/figures/hinh-13-napier-segments.svg' | relative_url }}" alt="Mô hình động học định nghĩa lôgarit của John Napier">
  <figcaption>Mô hình hai chất điểm chuyển động trên đoạn thẳng $AB$ và tia $DE$ của Napier.</figcaption>
</figure>

Xét một đoạn thẳng $AB$ có độ dài $10^7$ và một tia $DE$ dài vô hạn. Hai chất điểm xuất phát đồng thời từ $A$ (trên đoạn $AB$) và từ $D$ (trên tia $DE$) với cùng vận tốc ban đầu. Chất điểm trên tia $DE$ chuyển động đều, còn chất điểm trên đoạn $AB$ chuyển động chậm dần sao cho vận tốc tại mỗi điểm $C$ tỷ lệ thuận với quãng đường còn lại $CB = y$. Khi chất điểm thứ nhất ở $C$ (cách $B$ một đoạn $y$) thì chất điểm thứ hai ở $F$ (cách $D$ một đoạn $x = DF$). Napier định nghĩa $x$ là **lôgarit của $y$**, ký hiệu $\operatorname{Nap}\log y$.

Theo ngôn ngữ giải tích hiện đại, hệ thức liên hệ giữa $x$ và $y$ là:

$$x = \operatorname{Nap}\log y = 10^7 \ln\left(\frac{10^7}{y}\right) = 10^7 \log_{1/e}\left(\frac{y}{10^7}\right).$$

Sau hơn 20 năm miệt mài tính toán, năm 1614 Napier công bố kiệt tác *Mirifici logarithmorum canonis descriptio* (Mô tả quy tắc kỳ diệu của lôgarit), mở ra một kỷ nguyên mới trong tính toán khoa học. Khác với các nhà toán học khác, Napier không dừng lại mà cùng các cộng sự không ngừng bổ sung cải tiến cho lý thuyết mới này ngày một hoàn thiện hơn.

## 3. Những cố gắng cải tiến tiếp theo

Ngay trong năm 1614, khi cuốn sách *Descriptio* xuất hiện, **Henry Briggs** (1561–1631), giáo sư hình học của trường Cao đẳng Gresham ở London mà về sau là giáo sư ở Oxford, đã đến Edinburgh để tỏ lòng ngưỡng mộ trước phát minh vĩ đại ra lôgarit. Chính trong cuộc viếng thăm này mà Napier và Briggs đã nhất trí rằng các bảng sẽ hữu hiệu hơn nếu chúng được thay đổi sao cho lôgarit của $1$ sẽ bằng $0$ và lôgarit của $10$ sẽ bằng một lũy thừa thích hợp của $10$. Thế là ra đời các lôgarit mà ngày nay gọi là **lôgarit Briggs** hay **lôgarit thập phân**. Các lôgarit loại này chủ yếu là các lôgarit cơ số $10$, hữu ích hơn cả trong việc tính toán là do hệ thống số của chúng ta cũng có cơ số $10$. Đối với một hệ thống có cơ số $b$ khác thì tất nhiên thuận tiện nhất cho các mục đích tính toán là phải có các bảng lôgarit cũng có cơ số $b$.

Briggs đã dành nhiều sức lực của mình vào việc soạn một bảng theo kế hoạch mới, và năm 1624 đã cho công bố *Arithmetica logarithmica* (Số học lôgarit) bao gồm một bảng $14$ chữ số cho các lôgarit thập phân của các số từ $1$ đến $20\,000$ và từ $90\,000$ đến $100\,000$. Phần còn lại từ $20\,000$ đến $90\,000$ để trống sau này được thực hiện tiếp với sự trợ giúp của **Adriaen Vlacq** (1600–1666), một nhà xuất bản và phát hành sách người Hà Lan. Năm 1620, **Edmund Gunter** (1581–1626), một đồng nghiệp của Briggs đã công bố một bảng lôgarit thập phân bảy chữ số lẻ của sin và tang các góc của các cung cách nhau một phút một. Chính Gunter là người đưa ra các từ *cosin* và *cotang*, các kỹ sư biết ông qua "xích Gunter". Briggs và Vlacq đã công bố bốn bảng lôgarit cơ bản mà những kết quả chỉ bị thế chỗ mới đây khi giữa năm 1924 và 1949 các bảng mở rộng $20$ số đã được tính toán ở Anh để kỷ niệm $400$ năm ngày tìm ra lôgarit.

Từ *lôgarit* có nghĩa là "số tỷ lệ" đã được Napier chấp nhận sau khi dùng lúc đầu một nhóm từ là *số nhân tạo*. Briggs đưa ra từ *mantissa* — phần định trị là một từ Latin về sau, và có nguồn gốc Etruscan, lúc đầu có nghĩa là "cộng", hoặc "cân" và đến thế kỷ XVI có nghĩa là "phụ lục". Từ *Characteristic* — phần đặc tính cũng được Briggs gợi ý và Vlacq sử dụng. Có điều kỳ lạ là trong các bảng lôgarit thập phân thời trước thì in cả phần đặc tính lẫn phần định trị và mãi đến thế kỷ XVIII mới có thói quen hiện nay là chỉ in phần định trị mà thôi.

Phát minh kỳ diệu của Napier đã được đón nhận nhiệt tình khắp châu Âu. Nói riêng trong thiên văn học, một khám phá như vậy quả thật xuất hiện đúng lúc. **Laplace** — một nhà thiên văn học vĩ đại — đã xác nhận rằng việc phát minh ra lôgarit đã *"giảm lao động cho nhà thiên văn được một nửa cuộc đời của mình"*. **Bonaventura Cavalieri** (1598–1647) đã làm rất nhiều để lôgarit trở thành một cái mốt ở Italia. Tương tự như vậy có **Johann Kepler** ở Đức và **Edmund Wingate** ở Pháp. J. Kepler (1571–1630) là cha đẻ ba Định luật nổi tiếng về chuyển động của hành tinh trong thiên văn học. Còn Wingate (1596–1656) đã sống nhiều năm ở Pháp và đã trở thành một tác giả viết sách giáo khoa về số học sơ cấp nổi tiếng nhất của Anh ở thế kỷ XVII.

## 4. Một hướng tiếp cận khác

Một người Thụy Sĩ làm nhạc cụ tên là **Jobst Bürgi** (1552–1632) độc lập với Napier đã xây dựng được một bảng các lôgarit rồi cho công bố vào năm 1620, nghĩa là $6$ năm sau khi Napier đã công bố khám phá của mình với thế giới. Tuy nhiên điều thú vị là hai người tiếp cận theo hai hướng khác nhau. Trong khi cách tiếp cận của Napier là theo **hình học** thì cách tiếp cận của Bürgi theo **đại số**. Mặc dù sau này giới toán học xem Napier là cha đẻ của lôgarit, nhưng công trình của Bürgi cũng rất đáng trân trọng vì cách tiếp cận của ông gần với cách tiếp cận hiện đại sau này. Câu chuyện này làm ta liên tưởng đến các câu chuyện Newton và Leibniz cùng phát minh ra phép toán vi tích phân, hay Lobachevsky, Bolyai và Gauss đều độc lập với nhau tìm ra hình học phi Euclid vậy.
