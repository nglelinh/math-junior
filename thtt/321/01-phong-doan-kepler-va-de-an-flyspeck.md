---
layout: thtt_article
title: "Phỏng đoán Kepler và đề án Flyspeck"
slug: "01-phong-doan-kepler-va-de-an-flyspeck"
section: "Từ kho tàng Toán học"
author: "Nguyễn Văn Thiêm (theo La Recherche 5.2003)"
issue: 321
month: "03"
year: 2004
magazine_pages: "Bìa 2, tiếp tr. 2"
pages: "Bìa 2, tiếp tr. 2"
lang: vi
permalink: /thtt/321/01-phong-doan-kepler-va-de-an-flyspeck/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/321/photos/banner-kho-tang-toan-hoc.webp' | relative_url }}" alt="Chuyên mục Từ kho tàng Toán học">
</figure>

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/321/photos/nguyen-van-thiem.webp' | relative_url }}" alt="Chân dung Nhà giáo Nguyễn Văn Thiêm">
  <figcaption>Nhà giáo Nguyễn Văn Thiêm</figcaption>
</figure>

*Nhà giáo Nguyễn Văn Thiêm sinh ngày 15.9.1924 tại thành phố Thanh Hóa. Từ 1955 là giáo viên toán trường THPT Chu Văn An, Hà Nội. Từ năm 1961 là chuyên viên Viện Khoa học Giáo dục. Ông xác định báo Toán học và Tuổi trẻ là đất dụng võ để góp phần giới thiệu những thông tin mới về toán học cho các bạn trẻ yêu toán từ nguồn các tạp chí nước ngoài đồng thời coi viết bài cho Toán học và Tuổi trẻ là một hình thức thể dục trí tuệ cần thiết, đi đôi với luyện tập thể chất để sống khỏe cả về vật chất, tinh thần, hòa nhịp cùng xã hội ngày càng phát triển.*

Chồng các hình cầu bằng nhau thành đống sao cho thể tích đống bé nhất là điều đơn giản về mặt trực giác. Còn có được một chứng minh chặt chẽ lại là chuyện khó, thách đố các nhà toán học.

Sau định lí về tô một bản đồ bằng 4 màu được chứng minh một phần nhờ có máy điện toán, nay bài giải phỏng đoán Kepler cũng đi theo con đường như vậy.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/321/photos/johannes-kepler.webp' | relative_url }}" alt="Chân dung Johannes Kepler">
  <figcaption>JOHANNES KEPLER</figcaption>
</figure>

Năm 1609, nhà thiên văn lớn Đức, Johannes Kepler (Giô-han Kê-ple) thường trao đổi thư từ với người Anh Thomas Harriot, giải thích các khối cầu rắn, mà Kepler gọi là "tiểu cầu", được sắp xếp như thế nào với nhau trong một phần không gian.

Kepler kết luận rằng sự phân bố compăc (*compact*: chen chúc, chật ních), nghĩa là chiếm ít không gian nhất, là cách phân bố sao cho mỗi khối cầu có mười hai khối cầu khác bao quanh. Muốn chồng thành đống, lúc đầu người ta tạo ra một tập hợp hình cầu chứa trong một mặt phẳng, trong đó mỗi hình cầu có 6 hình cầu khác bao quanh mà các tâm tạo thành một hình lục giác đều (hình 1). Trên những tam giác tạo thành như vậy, người ta xếp những hình cầu mới để tạo thành một lớp thứ hai giống hoàn toàn lớp thứ nhất. Bằng cách làm lại thao tác trên lớp thứ hai này, người ta tạo ra cái mà người ta gọi là một đống compăc (hình 2), đống này có thể có hai dạng tùy theo lớp thứ ba có xếp chạm lên lớp thứ nhất hay không. Trong tinh thể học, người ta nói đống lục giác compăc (như tinh thể magiê hoặc kẽm) và đống lập phương có các mặt đồng trục (nhôm hoặc đồng).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/321/photos/kepler-hinh-1.webp' | relative_url }}" alt="Hình 1: Cách xếp các hình cầu trên một mặt phẳng tạo thành hình lục giác đều">
  <figcaption>Hình 1.</figcaption>
</figure>

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/321/photos/kepler-hinh-2.webp' | relative_url }}" alt="Hình 2: Đống compăc nhìn trên xuống và nhìn ngang">
  <figcaption>Hình 2: Nhìn trên xuống và Nhìn ngang.</figcaption>
</figure>

Theo Kepler, vấn đề được hiểu là "Không có một cách sắp xếp nào khác cho phép chồng đống nhiều tiểu cầu hơn trong cùng một hình chứa". Về trực giác, điều khẳng định của Kepler không làm ai nghi ngờ khi thử vài lần. Nhưng sự tin chắc tự trong lòng không có thể là chứng cứ. Vì vậy các nhà toán học dấn vào công việc chứng minh chặt chẽ. Nhiều luận chứng sai lầm đã được đưa ra. Lời phát biểu của Kepler có thể là phỏng đoán toán học cổ nhất cho đến nay chưa giải được. Trong những năm 90 thế kỉ trước, Thomas Hale, ở trường đại học Pittsburg (Mỹ) đã công bố một loạt công trình về vấn đề trên và vừa đạt đỉnh cao nhất bằng một bài báo 250 trang, đăng trên tạp chí nổi tiếng *Annals of Mathematics* (Niên san toán học), trong đó công bố phỏng đoán Kepler đã được chứng minh, nhờ sự trợ giúp của máy điện toán. Nói đúng hơn, chứng cứ có giá trị "tới 99%", (theo các từ của tạp chí dùng).

Thomas Hales không bằng lòng với sự đánh giá "về đại thể là xác thực" của cộng đồng các nhà toán học: để bảo đảm rằng chứng cứ của mình không có một thiếu sót nào, T. Hales đã tung ra đề án Flyspeck (vết loang bay), nhằm cho một "chứng cứ dứt khoát" về phỏng đoán Kepler, nghĩa là chứng minh dựa trên sự phát triển lôgic chắc chắn, khó đọc, nhưng không thể bác được, để bảo đảm dứt khoát giá trị của những kết luận của mình.

Để thực hiện tốt đề án của mình, T. Hales đã kêu gọi các nhà toán học và các nhà lập trình hợp tác. Có thể phải mất khoảng 20 năm nữa mới hoàn thành việc kiểm chứng đó, với sự hỗ trợ của nhiều người sẵn sàng tìm kiếm một chân lí khá hiển nhiên về mặt trực giác.

Johannes Kepler sinh ngày 27.12.1571 ở Wÿrttemberg (Wurtemberg) thuộc nước Đức và mất ngày 15.11.1630 ở Regensburg (Ratisbonne) cũng ở Đức. Ông dạy toán và đạo đức ở trường Trung học tại Graz từ 1594. Năm 1595 công bố sách viết về các hành tinh và nổi tiếng với 3 định luật về quỹ đạo các hành tinh. Từ 1960 *(nguyên văn in nhầm, thực tế là 1600)* ông làm Trợ lí Giám đốc, về sau làm Giám đốc Đài thiên văn Benatek gần Pra-ha.

Ông còn có một số phát minh trong lĩnh vực toán học như nghiên cứu về đa diện hình sao đều, thể tích các thùng chứa rượu... Trong đời tư ông gặp nhiều bất hạnh.

*NGUYỄN VĂN THIÊM (theo La Recherche 5.2003)*
