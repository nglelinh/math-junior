---
layout: thtt_article
title: "Con kiến của Langton và sự phức tạp sinh ra từ những nguyên lý đơn giản"
slug: "08-con-kien-cua-langton-va-su-phuc-tap-sinh-ra-tu-nhung-nguyen-ly-don-gian"
section: "Bạn có biết?"
author: "Đào Vũ Quang"
issue: 459
month: "09"
year: 2015
magazine_pages: "15"
pages: "15"
lang: vi
permalink: /thtt/459/08-con-kien-cua-langton-va-su-phuc-tap-sinh-ra-tu-nhung-nguyen-ly-don-gian/
---

*ĐÀO VŨ QUANG (Lớp 12 Toán, THPT chuyên Hà Nội – Amsterdam) – Phỏng dịch*

Chúng ta đang sống trong một thế giới thật phức tạp. Từ thị trường chứng khoán cho đến các thảm họa thiên nhiên, mọi thứ dường như là kết quả của những thế lực phức tạp, không thể lường trước được. Nhưng liệu chúng có thể bắt nguồn từ chỉ một vài quy tắc đơn giản không? Hay nói cách khác, liệu một hệ thống đơn giản có thể sinh ra những hành vi hỗn độn, khó tiên đoán được không?

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/459/figures/fig-08-h1.svg' | relative_url }}" alt="Hình 1 — Lưới ô vuông ban đầu của Con kiến Langton">
  <figcaption>Hình 1</figcaption>
</figure>

Một hệ thống điển hình là mô hình con kiến của Langton, được sáng tạo bởi *Christopher Langton* vào năm 1984. Trong mô hình (h.1), một con kiến sống trong lưới vô hạn các ô vuông. Ban đầu tất cả các ô đều màu trắng. Mỗi lần, con kiến đổi màu ô mà nó đang đứng: nếu là màu trắng thì đổi thành màu đen, nếu là màu đen thì đổi thành màu trắng. Sau đó, nếu ô đó màu trắng, con kiến sẽ quay phải $90^\circ$ và bước tiếp, nếu ô đó màu đen, con kiến quay trái $90^\circ$ và tiếp tục hành trình. Cũng như lưới vô hạn các ô vuông, số lượt đi của con kiến là vô hạn.

Ban đầu con kiến vẽ ra những hình khối khá đối xứng (h.2).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/459/figures/fig-08-h2.svg' | relative_url }}" alt="Hình 2 — Hình khối đối xứng ban đầu của Con kiến Langton">
  <figcaption>Hình 2</figcaption>
</figure>

Nhưng càng ngày, hình vẽ càng trở nên rối rắm, dường như là ngẫu nhiên. Và theo lẽ thường tình, chúng ta nghĩ sự hỗn độn này sẽ kéo dài mãi. Chẳng phải khi con kiến di chuyển trong lưới hỗn độn, thì nó chỉ có thể vẽ ra những hình còn hỗn độn hơn hay sao? Thế nhưng, sau hơn $10000$ bước, đột nhiên một quy luật hiện ra: con kiến vẽ ra một hình gồm $104$ bước được lặp đi lặp lại, tạo thành một "xa lộ" trên lưới ô vuông (h.3). Thật là kì diệu!

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/459/figures/fig-08-h3.svg' | relative_url }}" alt="Hình 3 — Xa lộ 104 bước của Con kiến Langton sau hơn 10000 bước">
  <figcaption>Hình 3</figcaption>
</figure>

Mọi chuyện còn trở nên thú vị hơn khi ta đổi một số ô trắng thành ô đen trong lưới ban đầu. Con kiến sẽ gặp những ô đen đó, thay đổi hướng đi, vẽ lên một ma trận hỗn loạn, nhưng rồi thật kì lạ, là "xa lộ" $104$ bước luôn hiện ra, dù là sau một nghìn hay một triệu lượt đi. Dường như "xa lộ" ấy đã "hấp dẫn" con kiến để con kiến dần vẽ nên, bất kể trạng thái ban đầu của các ô.

Sự diệu kì của con kiến Langton đã sớm được các nhà toán học phát hiện, nhưng thật đáng tiếc là đến bây giờ, hiểu biết của chúng ta về mô hình ấy vẫn còn khá hạn hẹp. *Cohen – Kong* đã chứng minh được miền di chuyển của con kiến không bị chặn, tức là con kiến luôn đi xa vô hạn so với điểm xuất phát ban đầu. Tuy nhiên câu hỏi về tính tất yếu của "xa lộ" vẫn chưa có ai trả lời được.

Từ con kiến của Langton, phải chăng ta sắp đến gần với một mô hình miêu tả được thế giới ta đang sống? Và hơn nữa, phải chăng mọi sự kiện, hành động diễn ra đều tuân theo những quy tắc đơn giản nhất có thể, mà ta chưa khám phá ra? Câu trả lời có lẽ sẽ dành cho các bạn đọc và những thế hệ mai sau.
