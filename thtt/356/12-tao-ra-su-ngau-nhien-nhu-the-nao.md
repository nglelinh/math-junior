---
layout: thtt_article
title: "Tạo ra sự ngẫu nhiên như thế nào?"
slug: "12-tao-ra-su-ngau-nhien-nhu-the-nao"
section: "Toán học và Đời sống"
author: "Nguyễn Văn Thiêm (Theo La Recherche tháng 4-2006)"
issue: 356
month: "02"
year: 2007
magazine_pages: "15"
pages: "15"
lang: vi
permalink: /thtt/356/12-tao-ra-su-ngau-nhien-nhu-the-nao/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/356/photos/banner-toan-hoc-doi-song.webp' | relative_url }}" alt="Chuyên mục Toán học và Đời sống">
</figure>

Để thực hiện những phép tính phức tạp, người ta nhờ đến các phương pháp Monte Carlo (Mongte Cáclô) và các sự kéo bấp bênh những mũi tên. Nhưng mối liên hệ giữa số các sự kéo mũi tên với độ chính xác của các phép tính là như thế nào?

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/356/photos/minh-hoa-monte-carlo.webp' | relative_url }}" alt="Minh họa phương pháp Monte Carlo với hình tròn nội tiếp hình vuông">
  <figcaption>Nếu kéo một số lớn những mũi tên nhỏ ở trong hình vuông, thì tỉ lệ những mũi tên đi đến hình tròn so với cả hình vuông có khả năng gần với tỉ số các diện tích, tức $\dfrac{\pi}{4}$, khi hình tròn nội tiếp hình vuông.</figcaption>
</figure>

Để làm tốt một phép tính toán học, hoặc người ta nhờ đến một lí thuyết hiện có, hoặc sáng tạo ra một lí thuyết mới cần thiết. Thí dụ, để tính giá trị của số $\pi$, tức tỉ số giữa chu vi một đường tròn và bán kính của đường tròn đó *(đường kính)*, ngày nay người ta sử dụng nhiều công thức. Nhưng nói chung, những yêu cầu tính toán đã đến mức không thể sử dụng tất cả những lí thuyết cần thiết. Để vượt qua khó khăn này, từ vài thập niên gần đây, người ta sử dụng phương pháp gọi là *phương pháp Monte Carlo*. Phương pháp này, được Stanislaw Ulam lập ra trong thập kỉ bốn mươi của thế kỉ trước, cầu cứu đến sự ngẫu nhiên. Ví dụ, muốn tính $\pi$, người ta cho một hình tròn nội tiếp một hình vuông. Người ta tung ngẫu nhiên các mũi tên vào hình vuông với số lượng lớn. Các mũi tên có xu hướng thuộc về vòng tròn nhiều hơn được gọi là bấp bênh. Ta kéo những mũi tên nhỏ một cách bấp bênh ở trong hình vuông đó. Nếu kéo đủ các mũi tên nhỏ thì có thể hi vọng rằng tỉ lệ những mũi tên nhỏ đã thuộc về hình tròn so với cả hình vuông là gần với tỉ số các diện tích. Tỉ số này là $\dfrac{\pi r^2}{4r^2} = \dfrac{\pi}{4}$.

Để thực hành một phương pháp như vậy, phải *tạo ra sự ngẫu nhiên*, tức là theo thí dụ trên, kéo những mũi tên nhỏ một cách thực sự bấp bênh. Có những phương pháp để cho máy tính làm điều đó: Cho máy tính kéo ra những số, những số này theo sau những số khác, theo một quy tắc định trước sao cho những số đó không có tính đều đặn. Khi đã có một dãy số như vậy, cần phải xác định bằng máy tính là phải kéo bao nhiêu mũi tên nhỏ để cho kết quả của sự ước tính đó là đáng tin cậy. Do vậy, một vấn đề cần biết là từ bao nhiêu sự kéo người ta có thể dừng lại một cách hợp lí và có thể hi vọng độ chính xác của phép tính.

Những phương pháp đã sử dụng luôn luôn có nhược điểm. Đó là hoặc không cho sự ước lượng sai số, hoặc không cho phép biết trước số mũi tên nhỏ cần phải kéo. Galin Jones, ở trường đại học Minnesota, và các cộng tác viên, đề xuất những phương pháp mới để ước lượng khoảng cách giữa một giá trị thực và giá trị xấp xỉ theo phương pháp Monte Carlo. Phương pháp này kết thúc sau một thời gian định trước, lại bảo đảm được một độ chính xác nào đó mà máy tính đã chọn lúc đầu. Các ý tưởng của họ liên quan đến hai loại phương pháp hình thành các số bấp bênh: một phương pháp có lợi thế dễ thực hiện trên máy tính và phương pháp kia có lợi thế là một tính chất lí thuyết tốt hơn. Sự nghiên cứu kết thúc bằng sự phân tích một số thí dụ dùng để so sánh tính hiệu quả của hai phương pháp theo quan điểm thống kê. Muốn vậy, các nhà nghiên cứu ước lượng các khả năng tương ứng của các phương pháp đó trong việc mô phỏng một sự kéo bấp bênh trong các tập hợp dữ liệu khác nhau, liên quan cả đến bóng chày trong thể thao hoặc sự dò tìm các khối u trong y học.
