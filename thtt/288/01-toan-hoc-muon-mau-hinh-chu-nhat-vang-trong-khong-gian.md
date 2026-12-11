---
layout: thtt_article
title: "Hình chữ nhật vàng trong không gian — Giải đáp «Trò chơi đi nối tiếp nhau»"
slug: "01-toan-hoc-muon-mau-hinh-chu-nhat-vang-trong-khong-gian"
section: "Toán học muôn màu"
author: "Phi Phi"
issue: 288
month: "06"
year: 2001
magazine_pages: "Bìa 2"
pages: "Bìa 2"
lang: vi
permalink: /thtt/288/01-toan-hoc-muon-mau-hinh-chu-nhat-vang-trong-khong-gian/
---

## Hình chữ nhật vàng trong không gian

Hình chữ nhật $ABCD$ có tỉ số các cạnh là tỉ số vàng (xem THTT số 287 tháng 5/2001) gọi là *hình chữ nhật vàng*, trông rất cân đối. Quốc kì của nước ta là hình chữ nhật có tỉ số các cạnh bằng $2 : 3 \approx 0{,}66$, cờ của một số nước có tỉ số $3 : 5 = 0{,}6$, gần bằng tỉ số vàng.

Các cạnh của ngôi sao $5$ cánh đều được chia theo tỉ số vàng (h.1):
$$\frac{AD}{AB} = \frac{EF}{EG} = \frac{EG}{EH} = \frac{EK}{EH} = t = \frac{\sqrt{5} - 1}{2} \approx 0{,}61803.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/288/figures/b2-h1-hinh-chu-nhat-vang.svg' | relative_url }}" alt="Hình 1: Hình chữ nhật vàng ABCD và ngôi sao 5 cánh đều">
  <figcaption>Hình 1</figcaption>
</figure>

Có thể tính gần đúng $\dfrac{1}{t}$ theo công thức:
$$\frac{1}{t} = \frac{\sqrt{5} + 1}{2} = 1 + \frac{1}{1 + \dfrac{1}{1 + \dots}} = \sqrt{1 + \sqrt{1 + \sqrt{1 + \dots}}} \approx 1{,}61803.$$

Khi xếp $3$ hình chữ nhật vàng đồng tâm, vuông góc với nhau từng đôi một thì $12$ đỉnh của chúng chính là $12$ đỉnh của khối đa diện đều $(N)$ có $20$ mặt, $12$ đỉnh, $30$ cạnh (h.2), và cũng là tâm các mặt hình ngũ giác đều của khối đa diện đều $(T)$ có $12$ mặt, $20$ đỉnh, $30$ cạnh (h.3).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/288/figures/b2-h2-nhi-thap-dien-deu.svg' | relative_url }}" alt="Hình 2: Ba hình chữ nhật vàng tạo thành 12 đỉnh của khối nhị thập diện đều">
  <figcaption>Hình 2</figcaption>
</figure>

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/288/figures/b2-h3-thap-nhi-dien-deu.svg' | relative_url }}" alt="Hình 3: Ba hình chữ nhật vàng nội tiếp khối thập nhị diện đều">
  <figcaption>Hình 3</figcaption>
</figure>

### Dành cho bạn đọc

Gọi $R$ và $R_0$ lần lượt là bán kính mặt cầu ngoại tiếp khối đa diện $(N)$ và $(T)$. Gọi $r$ và $R$ lần lượt là bán kính mặt cầu nội tiếp khối đa diện $(N)$ và $(T)$. Gọi $k$ và $k_0$ lần lượt là bán kính đường tròn ngoại tiếp một mặt của $(N)$ và $(T)$. Gọi $c$ và $c_0$ lần lượt là cạnh của $(N)$ và $(T)$.

1) Tính $c, k, r$ theo $R$ của khối đa diện $(N)$.
2) Chứng minh rằng $r R_0 = R^2$. Tính $R, r, k_0, c_0$ theo $R_0$ của khối đa diện $(T)$.

## Giải đáp «Trò chơi đi nối tiếp nhau»

Ta gọi *số bậc* của đỉnh các hình vuông là số cạnh hình vuông *chưa kẻ* có đầu mút là đỉnh đó, dễ thấy $0 \le \text{số bậc} \le 4$. Cạnh cuối cùng phải kết thúc ở đỉnh bậc $1$.

Ta gọi *đỉnh xấu* (màu xanh lam) là đỉnh bậc $1$, hoặc đỉnh bậc $2$ kề với đỉnh tốt, còn *đỉnh tốt* (màu đỏ) là đỉnh bậc $2$ kề với đỉnh xấu. Trong cuộc chơi sẽ xuất hiện đỉnh xấu bậc $1$, từ đó tìm được đỉnh tốt kề với nó, sau đó tìm được đỉnh xấu bậc $2$ kề với đỉnh tốt này v.v...

Có $2$ trường hợp kẻ lần cuối cùng ứng với: (1) đỉnh không nằm trên biên, đó là điểm đầu mũi tên $1$ ở hình 4, (2) đỉnh nằm trên biên, đó là điểm cuối mũi tên $4, 5$ và đầu mũi tên $6$ ở hình 5.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/288/figures/b2-h4-h5-tro-choi-noi-tiep.svg' | relative_url }}" alt="Hình 4 và Hình 5: Các trường hợp kết thúc trò chơi đi nối tiếp nhau">
  <figcaption>Hình 4 và Hình 5</figcaption>
</figure>

Nếu kết thúc cuộc chơi ở đỉnh không nằm trên biên thì người $A$ đi trước thắng cuộc vì có một số chẵn cạnh được kẻ (số cạnh đi bằng số cạnh về). Chiến thuật chơi để thắng là: nhẩm đánh dấu các đỉnh xấu và đỉnh tốt xuất hiện khi chơi, nếu kẻ tới đỉnh tốt thì sẽ thắng, còn kẻ tới đỉnh xấu sẽ thua.

Xin gửi tặng phẩm cho bạn có lời giải tốt: *Nguyễn Tôn Phong*, 12C1, THPT Ngô Gia Tự, huyện Eakar, **Đắc Lắc**.

**PHI PHI**
