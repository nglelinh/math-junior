---
layout: thtt_article
title: "Pôlyminô và các bài toán trên bàn cờ"
slug: "02-polymino-ban-co"
section: "Bài viết chuyên đề"
author: "Lê Thống Nhất"
issue: 106
month: 1
year: 1979
magazine_pages: "3–6"
lang: vi
permalink: /thtt/106/02-polymino-ban-co/
---

Trong số báo 101 (số 2 năm 1978) tôi đã giới thiệu với các bạn một số bài toán trên bàn cờ. Ở bài báo thứ hai này tôi xin giới thiệu với các bạn một khái niệm mới là pôlyminô và một số bài toán thú vị liên quan giữa pôlyminô và bàn cờ Châu Âu.

Trước hết pôlyminô là gì? Ta hãy xét một bàn cờ châu Âu và coi mỗi ô vuông của bàn cờ là một ô vuông đơn vị. Pôlyminô có thể hiểu là một hình ghép bởi các ô vuông đơn vị sao cho mỗi ô vuông kề ít nhất với một ô vuông khác theo một cạnh chung. Pôlyminô tạo thành bằng cách trên do ghép $n$ ô vuông đơn vị được gọi là $n$-minô. Hình chỉ gồm một ô vuông đơn vị gọi là đơn minô. Ngoài ra người ta thường gọi $2$-minô là đôminô.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/106/figures/fig-polymino-h1.svg' | relative_url }}" alt="Hình 1: Một số dạng pôlyminô và tên gọi">
  <figcaption>Hình 1</figcaption>
</figure>

Hình 1 giới thiệu với các bạn một số dạng pôlyminô và tên gọi của chúng. Các pôlyminô sai khác nhau một phép dời (quay hoặc đối xứng qua một trục) được coi là như nhau. Như vậy đơn minô có 1 kiểu, đôminô có 1 kiểu, $3$-minô có 2 kiểu, $4$-minô có 5 kiểu. Các bạn sẽ thấy $5$-minô có 12 kiểu, $6$-minô có 35 kiểu, $7$-minô có 108 kiểu, $8$-minô có 369 kiểu, $9$-minô có 1285 kiểu, $10$-minô có 4466 kiểu. Việc xác định một công thức tính số pôlyminô kiểu của $n$-minô là một vấn đề khó. Cho tới nay với $n > 10$ vấn đề này chưa được giải đáp, ngay trường hợp $n = 9$ và $n = 10$ cũng mới được R.C. Read tìm ra năm 1962. Có nhiều loại toán chung quanh pôlyminô. Rất nhiều nhà toán học trên thế giới đã nghiên cứu về những vấn đề này, chẳng hạn như M. Gardner, S.W. Golomb, J.H. Anderson, J.B. Kelly, v.v... Nhiều tạp chí toán học đã công bố cũng như đã giới thiệu về những vấn đề này. Không những thế, nhiều bài toán về pôlyminô đã được lập chương trình cho máy tính điện tử giải. Ở bài báo này, tôi chỉ giới thiệu một số bài toán thuộc loại dùng các pôlyminô phủ kín bàn cờ châu Âu (hoặc nói theo cách hoàn toàn tương đương là chia bàn cờ châu Âu thành những pôlyminô).

Bài toán 3 ở bài báo trước đã giải quyết vấn đề chia bàn cờ châu Âu thành 21 hình $3$-minô thẳng và 1 hình đơn minô. Bây giờ ta đặt vấn đề thay $3$-minô thẳng bởi $3$-minô vuông góc thì sẽ như thế nào?

Ta có bài toán sau:

**Bài toán 8.** *Một bàn cờ châu Âu có thể chia được thành 21 hình $3$-minô vuông góc và một đơn minô với vị trí của đơn minô này cho trước tùy ý.*

*Lời giải.* Để giải bài toán, ta lần lượt xét:

1) Giả sử ta có một hình vuông kích thước $2 \times 2$. Rõ ràng dù đơn minô ở vị trí nào thì phần còn lại cũng là một $3$-minô vuông góc (hình 2a).

2) Giả sử ta có hình vuông kích thước $4 \times 4$, ta chia nó làm 4 phần kích thước $2 \times 2$ (hình 2b). Do tính đối xứng ta giả sử vị trí đơn minô ở 1 trong 4 ô vuông ở phần gạch sọc, theo phần 1, thì phần còn lại của phần có gạch sọc là một hình $3$-minô vuông góc. Còn ba phần không gạch sọc ta cho đơn minô ở vị trí đánh dấu như hình 2b và ba đơn minô này tạo thành một hình $3$-minô vuông góc.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/106/figures/fig-polymino-h2ab.svg' | relative_url }}" alt="Hình 2a và 2b: Chia hình vuông 2x2 và 4x4 bằng 3-minô vuông góc">
  <figcaption>Hình 2a và Hình 2b</figcaption>
</figure>

3) Đối với bàn cờ châu Âu (kích thước $8 \times 8$) ta chia bàn cờ thành 4 phần kích thước $4 \times 4$ (hình 2c). Các bạn thấy ngay lập luận tương tự phần 2, ta sẽ đi đến kết quả.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/106/figures/fig-polymino-h2c.svg' | relative_url }}" alt="Hình 2c: Chia bàn cờ 8x8 bằng 3-minô vuông góc">
  <figcaption>Hình 2c</figcaption>
</figure>

Như vậy dùng phương pháp qui nạp ta có thể chia hình vuông kích thước $2^n \times 2^n$ thành $(2^n \times 2^n - 1) : 3$ hình $3$-minô vuông góc và 1 đơn minô ở vị trí tùy ý.

Đối với các hình $4$-minô ta có các bài toán:

**Bài toán 9.** *Bàn cờ châu Âu có thể chia được thành 16 hình $4$-minô cùng kiểu, trừ kiểu $4$-minô xiên.*

Các bạn thấy ngay lời giải nhờ hình 3. Còn đối với kiểu $4$-minô xiên các bạn hãy tự chứng minh kết quả mạnh hơn:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/106/figures/fig-polymino-h3.svg' | relative_url }}" alt="Hình 3: Chia bàn cờ bằng 4 kiểu 4-minô T, thẳng, vuông, L">
  <figcaption>Hình 3</figcaption>
</figure>

**Bài toán 10.** *Không phủ kín được tất cả các ô vuông kề một cạnh của bàn cờ bằng các hình $4$-minô xiên.*

Bây giờ ta xét bài toán:

**Bài toán 11.** *Không thể chia bàn cờ châu Âu thành 15 hình $4$-minô T và một hình $4$-minô vuông.*

*Lời giải:* Trên bàn cờ châu Âu, bất cứ một hình $4$-minô T nào đều chứa số lẻ số ô đen và số lẻ số ô trắng. Giả sử chia được bàn cờ châu Âu thành 15 hình $4$-minô T và một hình $4$-minô vuông thì với 15 hình $4$-minô T sẽ chiếm một số lẻ ô đen và một số lẻ ô trắng, còn một hình $4$-minô vuông bao giờ cũng chiếm 2 ô đen và 2 ô trắng, vậy suy ra số ô đen của bàn cờ là lẻ và số ô trắng của bàn cờ cũng lẻ, vô lý.

Bây giờ các bạn hãy nghĩ cách tô màu lại bàn cờ để dùng lập luận tương tự bài toán 11 giải bài toán sau (vẫn tô màu đen 32 ô):

**Bài toán 12.** *Không thể chia bàn cờ châu Âu thành 15 hình $4$-minô L và một hình $4$-minô vuông.*

Với lập luận như hai bài trên và tô màu lại bàn cờ như hình 4 các bạn sẽ giải được bài toán sau đây:

**Bài toán 13.** *Không thể chia bàn cờ châu Âu thành 1 hình $4$-minô vuông và 15 hình $4$-minô, trong đó gồm một số (có thể tất cả) hình $4$-minô thẳng còn lại là các hình $4$-minô xiên.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/106/figures/fig-polymino-h4.svg' | relative_url }}" alt="Hình 4: Cách tô màu bàn cờ 8x8 cho Bài toán 13">
  <figcaption>Hình 4</figcaption>
</figure>

Trước khi xét các bài toán về $5$-minô, xin giới thiệu với các bạn tất cả 12 kiểu $5$-minô và tên gọi chúng (theo hình dáng) ở hình 5.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/106/figures/fig-polymino-h5.svg' | relative_url }}" alt="Hình 5: Tất cả 12 kiểu 5-minô và tên gọi">
  <figcaption>Hình 5</figcaption>
</figure>

**Bài toán 14.** *Một bàn cờ châu Âu có thể chia được thành 12 hình $5$-minô và 4 hình đơn minô, trong đó các hình $5$-minô đều khác kiểu nhau.*

Lời giải bài toán 14 rất đa dạng thể hiện ở bằng rất nhiều phương pháp chia, chỉ xin giới thiệu với các bạn 3 cách chia ở hình 6.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/106/figures/fig-polymino-h6.svg' | relative_url }}" alt="Hình 6: Ba cách chia bàn cờ 8x8 thành 12 hình 5-minô khác kiểu và 4 đơn minô">
  <figcaption>Hình 6</figcaption>
</figure>

Đặc biệt, 4 hình đơn minô lại có thể nhập lại thành một hình $4$-minô vuông ở vị trí tùy ý:

**Bài toán 15.** *Một bàn cờ châu Âu có thể chia được thành 12 hình $5$-minô gồm các kiểu khác nhau và một hình $4$-minô vuông, với vị trí của $4$-minô vuông này là tùy ý.*

*Lời giải.* Ta thấy có 49 vị trí có thể có của tâm hình $4$-minô vuông (hình 7); nhưng do tính đối xứng của bàn cờ ta chỉ cần chứng minh cho 10 vị trí (có khoanh tròn ở hình 7).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/106/figures/fig-polymino-h7.svg' | relative_url }}" alt="Hình 7: 49 vị trí có thể có của tâm hình 4-minô vuông và 10 vị trí đại diện">
  <figcaption>Hình 7</figcaption>
</figure>

10 vị trí tâm hình $4$-minô đang xét ta chia làm 3 loại mỗi loại cho nằm trong một hình vuông kích thước $3 \times 3$ (hình 8). Trong mỗi hình vuông kích thước $3 \times 3$ dù tâm hình $4$-minô vuông ở vị trí khoanh tròn nào thì phần còn lại của hình vuông $3 \times 3$ cũng là một hình $5$-minô V. Còn phần bên ngoài hình vuông $3 \times 3$ ta chia thành 11 hình $5$-minô gồm các kiểu khác nhau và khác kiểu $5$-minô V như ở hình 8.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/106/figures/fig-polymino-h8.svg' | relative_url }}" alt="Hình 8: Ba cách chia bàn cờ 8x8 thành hình vuông 3x3 và 11 hình 5-minô khác kiểu V">
  <figcaption>Hình 8</figcaption>
</figure>

Bây giờ các bạn hãy suy nghĩ vấn đề sau đây của $5$-minô không gắn với bàn cờ châu Âu nữa:

**Bài toán 16.** *Trong các hình chữ nhật kích thước $6 \times 10$, $5 \times 12$, $4 \times 15$, và $3 \times 20$ có hình chữ nhật nào chia được thành 12 hình $5$-minô gồm các kiểu khác nhau?*

Các bạn chú ý kết quả được trả lời là cả 4 loại hình chữ nhật trên đều chia được.

Cuối cùng xin giới thiệu với các bạn bài toán về sự nhân gấp ba do giáo sư R. M. Rôbinsơn (Mĩ) nêu ra:

**Bài toán 17.** *Hãy chọn một trong 12 kiểu $5$-minô để với 9 trong số 11 kiểu $5$-minô còn lại có thể xếp thành một hình đồng dạng với kiểu $5$-minô đã chọn.* (Tất nhiên hình ghép bởi 9 kiểu $5$-minô sẽ đồng dạng với hình $5$-minô đã chọn theo tỷ số $3 : 1$).

Bài toán được giải với tất cả 12 kiểu $5$-minô; xin giới thiệu lời giải của 2 kiểu (hình 9), còn các lời giải khác mong các bạn tìm tòi; chúc các bạn gặp nhiều lý thú.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/106/figures/fig-polymino-h9.svg' | relative_url }}" alt="Hình 9: Nhân gấp ba (tỉ số 3:1) cho 5-minô V và 5-minô X">
  <figcaption>Hình 9</figcaption>
</figure>

---

> ### THÔNG BÁO
>
> *Vì nhiều lý do nên cuộc thi giải toán kỷ niệm 15 năm xuất bản báo THvTT không tiến hành được nữa. Mong các bạn thông cảm.*
