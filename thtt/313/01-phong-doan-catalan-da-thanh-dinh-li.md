---
layout: thtt_article
title: "Phỏng đoán Catalan đã thành định lí"
slug: "01-phong-doan-catalan-da-thanh-dinh-li"
section: "Bìa 2"
author: "Nguyễn Văn Thiêm (Theo Sciences et Vie tháng 9-2002 và La Recherche tháng 1-2003)"
issue: 313
month: "07"
year: 2003
magazine_pages: "Bìa 2 & tr. 6"
pages: "Bìa 2 & tr. 6"
lang: vi
permalink: /thtt/313/01-phong-doan-catalan-da-thanh-dinh-li/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/313/photos/catalan-portrait.webp' | relative_url }}" alt="Charles Eugène Catalan">
  <figcaption>Charles Eugène Catalan</figcaption>
</figure>

Charles Eugène Catalan (1843–1894) là nhà toán học Bỉ, một thời gian dài sống tại Pháp, giáo sư trường Đại học Liège. Phỏng đoán Catalan, thoạt đầu tưởng là một bài toán số học không đáng kể, lại là một thách thức làm hoang mang các chuyên gia số học từ 150 năm nay.

Năm 1844, Eugène Catalan trong một bức thư gửi thầy giáo phụ đạo trường Bách Khoa Paris, có nhận xét: *"Hai số tự nhiên liên tiếp không phải là 8 và 9 thì không thể là những lũy thừa đúng"*.

Để hiểu vấn đề, hãy nhìn bảng những số chính phương ($4 = 2^2$, $9 = 3^2$, $16 = 4^2$, v.v...) thêm vào đó bảng những số lập phương ($8 = 2^3$, $27 = 3^3$, $64$, v.v...), rồi lại thêm những số có thể viết dưới dạng lũy thừa, như $2^8$, $7^9$,... Tất nhiên chuỗi những lũy thừa đó là vô hạn, và dường như không chứa hai số nguyên liên tiếp nào khác $8$ và $9$. Nói khác đi Catalan diễn đạt phỏng đoán của mình theo ngôn ngữ đại số: *phương trình $x^m - y^n = 1$, trong đó các ẩn số $x, y, m, n$ đều nguyên, dương ($m, n$ khác $1$), chỉ có một nghiệm duy nhất*. (Thực vậy $3^2 - 2^3 = 9 - 8 = 1$.) *"Tôi tin điều đó đúng, nhưng chưa chứng minh được hoàn toàn"*.

Năm trăm năm trước, nhà toán học Tây Ban Nha Levi Ben Gerson đã chứng minh rằng chỉ có $8$ và $9$ là những số nguyên liên tiếp trong bảng các lũy thừa của $2$ và $3$, nghĩa là giải quyết được các trường hợp $2^m - 3^n = 1$ và $3^m - 2^n = 1$. Điều đó có còn đúng với những lũy thừa của những số khác $2$ và $3$? Bí mật...

Năm 1850, người Pháp Vitor Lebesgue chứng minh rằng một bình phương (khác $9$) không thể có theo ngay sau nó một lũy thừa (nói khác, phương trình $x^2 - y^n = 1$ không có nghiệm nguyên dương). Nhưng phải chờ đến năm 1964, các công trình của Ko Chao mới biết chắc chắn rằng một bình phương cũng không thể có ngay trước một lũy thừa (phương trình $x^m - y^2 = 1$ chỉ có một nghiệm nguyên dương). Như vậy vẫn còn vô số trường hợp cần nghiên cứu.

Năm 1976, có một đột phá trọng đại: Robert Tijdeman, nhà toán học Hà Lan thành công trong việc làm cho bảng đó hữu hạn! Nhờ có những lí lẽ giải tích phức tạp (giảm giá trị những dạng tuyến tính của logarit những số đại số), ông chứng minh rằng nếu tồn tại hai lũy thừa liên tiếp thì chúng buộc phải nhỏ hơn một giá trị $T$ nào đó. Như vậy chỉ còn phải xác minh từng số một nhỏ hơn $T$ không có hai lũy thừa nào liên tiếp. Có vấn đề là bảng số vẫn có tầm lớn quá chừng, vì nó chứa tất cả những lũy thừa dạng $x^n < T$, trong đó $n$ nhỏ hơn $10^{106}$ và $x$ nhỏ hơn $10$ tỉ lũy thừa $10$ tỉ lũy thừa khoảng $300$.

Cuối những năm 90 thế kỉ trước trong sự bế tắc của những kĩ thuật giải tích, Yann Bugeaud (trường đại học Strasbourg) và Guillaume Hanrot (ở Nancy) khai thác một hướng khác, thuần túy đại số, sử dụng những tính chất căn bậc $n$ của đơn vị trên mặt phẳng phức để chia đường tròn thành nhiều phần bằng nhau (*cyclotomie*).

Gần đây, tiến sĩ Preda Mihailescu công dân Thụy Sĩ, gốc Rumani, 47 tuổi, làm việc ở một hãng nhỏ ở Zurich chuyên phân tích các dấu lăn tay, đã chứng minh được phỏng đoán Catalan. *"Đây là lần đầu tiên một bài toán cổ điển được một nhà toán học không chuyên giải"* — Yuri Bilu, trường đại học Bordeaux (Pháp) bình luận một cách khâm phục.

Mùa hè 1999, Preda Mihailescu dự một buổi nói chuyện ở Paris của Guillaume Hanrot về những công trình của mình. *"Những kết quả đó là kì diệu đối với tôi"*, Mihailescu nhớ lại một cách xúc động. *"Khi về, tôi ở một mình ba ngày ở Paris, để nghiên cứu điều kì diệu đó. Rồi trên chuyến tàu về Zurich tôi vẫn mơ màng về điều đó. Phải chăng đây là bản năng toán học của tôi hay là thần bản mệnh của tôi? Dù sao khi thức tỉnh tôi đã chứng minh được điều mà tôi tìm tòi"*.

Bằng một giấc mơ, nhờ có trực giác thiên tài về *cyclotomie*, Mihailescu chứng minh rằng, nếu tồn tại những lũy thừa liên tiếp khác $8$ và $9$ thì các số mũ của chúng phải là những *"cặp số Wieferich"*, nhưng rất hiếm (chỉ biết có 6 ví dụ). *Cặp số $(m, n)$ gọi là cặp số Wieferich nếu có 2 tính chất: $n^2$ chia cho $m^{n-1}$ có số dư $1$ và $m^2$ chia cho $n^{m-1}$ có số dư $1$.* Như vậy bảng các lũy thừa được rút gọn rất nhiều. Nhưng không vì vậy mà phỏng đoán Catalan đã được giải. Thực vậy không ai biết xác định như thế nào tất cả các cặp số Wieferich. Không một ví dụ nào trong 6 ví dụ đã biết làm cho phỏng đoán của Catalan sai, nhưng không thể kết luận được khi không biết được tất cả các cặp số khác, nhỏ hơn số $T$ của Tijdeman.

Trong năm 2000, Mihailescu xin nghỉ việc ở hãng để vùi đầu vào nghiên cứu. Kết quả là cuối năm, bằng cách dựa vào một định lí về *cyclotomie* đã được người Braxin Francisco Thaine chứng minh năm 1988, Mihailescu tưởng rằng đã chứng minh được phỏng đoán Catalan!

Lúc đầu, các nhà chuyên môn về đề tài này đều nghi ngờ, vì các công trình của Mihailescu ghi theo cách của người làm toán không chuyên, rất khó đọc. Chỉ có Yuri Bilu, ở trường đại học Bordeaux nhận lao vào những tình tiết lắt léo trong lập luận của Mihailescu. Chính Bilu cũng thấy rằng *"Công trình của Mihailescu đầy bí ẩn, mỗi ngày không thể đọc quá nửa trang"*. Trong một năm, Bilu chăm chú đọc các bản chứng minh khác nhau mà Mihailescu gửi. Nhưng mỗi lần đọc Bilu lại tìm ra một sai lầm. Đến cuối năm 2001 bản chứng minh mới vẫn có nhiều bí ẩn, nhưng không có sai lầm nghiêm trọng nào. Tháng 2-2002, Bilu mời Mihailescu đến Bordeaux ba ngày để giải thích chi tiết. Dần dần Mihailescu thuyết phục được Bilu và Bilu biên tập lại bản chứng minh cho có tính kinh viện hơn.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/313/photos/mihailescu-portrait.webp' | relative_url }}" alt="Preda Mihailescu">
  <figcaption>Preda Mihailescu</figcaption>
</figure>

Chứng minh của Mihailescu đã được trình bày ở cuộc hội thảo Bourbaki ngày 17-11-2002. Còn bài viết 24 trang của Mihailescu được đăng trên báo toán học ở Đức *Journal für die reine und angewandte Mathematik*, còn gọi là báo Crelle (cũng báo này năm 1844 công bố phỏng đoán Catalan). Maurice Mignotte, nhà nghiên cứu ở Trường đại học Strasbourg, từng nghiên cứu về phỏng đoán Catalan, nói: *"Đây là một sự kiện lớn trong giới các nhà số học"*.

Cũng như với phỏng đoán Fermat, kết quả chính của định lí Catalan không quan trọng lắm cả về ứng dụng thực tế lẫn về lí thuyết. Quan trọng là những khái niệm đưa ra để chứng minh phỏng đoán. Những khái niệm này sẽ có thể có tác động lên những chủ đề khác, như những khái niệm số học đã gợi ý cho những phương pháp hiện đại viết mật ước.

Bạn đọc có thể xem thêm trên trang web sau: `http://www.math.uni-paderborn.de/preda/papers/caterelle.ps`

*NGUYỄN VĂN THIÊM (Theo Sciences et Vie tháng 9-2002 và La Recherche tháng 1-2003)*

## Đón đọc Tuyển tập 5 năm Tạp chí Toán học và Tuổi trẻ

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/313/photos/tuyen-tap-5-nam.webp' | relative_url }}" alt="Bìa sách Tuyển tập 5 năm Tạp chí Toán học và Tuổi trẻ">
  <figcaption>Tuyển tập 5 năm Tạp chí Toán học và Tuổi trẻ (1991–1995)</figcaption>
</figure>

Toán học và Tuổi trẻ là tạp chí có truyền thống, có uy tín trong nhà trường. Số lượng phát hành đã đạt 30 nghìn bản và tiếp tục tăng. *Tuyển tập 30 năm tạp chí Toán học và Tuổi trẻ* đã được bạn đọc chào đón và hoan nghênh. Nhiều bạn tỏ ý muốn được đọc các tuyển tập tiếp theo.

Thể theo nguyện vọng của độc giả, nhân dịp kỷ niệm 40 năm ngày ra số báo Toán học và Tuổi trẻ đầu tiên, *Tuyển tập 5 năm tạp chí Toán học và Tuổi trẻ* sẽ ra mắt bạn đọc vào đầu năm học mới. Tuyển tập bao gồm các bài viết chọn lọc trong các số Tạp chí đã in ra từ 1991 đến 1995. Sách dày 300 trang, khổ $19 \times 27$ gồm có 2 phần:
- *Phần thứ nhất:* Các bài viết tuyển chọn.
- *Phần thứ hai:* Các đề toán hay và lời giải.

Bạn đọc có nhu cầu hãy đặt mua tại các Công ty Sách và thiết bị trường học tại địa phương, các cơ sở Bưu điện tỉnh, thành phố và các quận, huyện. Các đơn vị đặt mua nhiều xin liên hệ theo địa chỉ: Tạp chí Toán học và Tuổi trẻ, 187B Giảng Võ – Hà Nội (ĐT – Fax: 04.5144272).
