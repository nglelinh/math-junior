---
layout: thtt_article
title: "Trò chơi đi nối tiếp nhau & Giải đáp bài «Bất đẳng thức đại số theo cách nhìn hình học»"
slug: "01-toan-hoc-muon-mau-tro-choi-di-noi-tiep-nhau"
section: "Toán học muôn màu"
author: "Phi Phi"
issue: 286
month: "04"
year: 2001
magazine_pages: "Bìa 2"
pages: "Bìa 2"
lang: vi
permalink: /thtt/286/01-toan-hoc-muon-mau-tro-choi-di-noi-tiep-nhau/
---

## Trò chơi đi nối tiếp nhau

Hai bạn $A$ và $B$ chơi trò đi nối tiếp nhau trên một bàn chơi hình chữ nhật kích thước $2001 \times 100$ (đơn vị) được kẻ thành $200100$ hình vuông đơn vị. Bạn $A$ đi đầu tiên kẻ một cạnh hình vuông đơn vị nào đó. Bạn $B$ đi tiếp sau theo quy tắc: *Kẻ một cạnh hình vuông đơn vị nào đó sao cho điểm đầu của cạnh đang kẻ phải trùng với điểm cuối cạnh vừa kẻ của bạn đi trước, nhưng không được trùng với các cạnh đã kẻ rồi*. Hai bạn thay phiên nhau kẻ đường đi theo các cạnh hình vuông đơn vị theo quy tắc trên (chẳng hạn như hình bên) cho đến khi không thể kẻ tiếp được nữa. Ai kẻ cạnh cuối cùng là thua, biết rằng hai bạn $A$ và $B$ đều muốn thắng, nghĩa là không ai muốn kẻ lần cuối cùng nếu còn cách đi khác.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/286/figures/fig-01-tro-choi-noi-tiep.svg' | relative_url }}" alt="Minh họa trò chơi đi nối tiếp nhau trên lưới ô vuông">
  <figcaption>Minh họa đường đi nối tiếp nhau trên lưới ô vuông</figcaption>
</figure>

### Dành cho bạn đọc

1. Hãy vẽ hình chỉ ra các trường hợp kẻ lần cuối cùng.
2. Có thể khẳng định rằng bạn $A$ hay bạn $B$ sẽ thắng không? Cách chơi để thắng như thế nào?

*Sẽ có 5 tặng phẩm dành cho câu trả lời tốt nhất.*

## Giải đáp bài: Bất đẳng thức đại số theo cách nhìn hình học

Trên Hình 1 lấy $AC = a$, $BC = b$ với $a \ge b > 0$. Lúc đó:
$$OE = OF = \frac{a - b}{2}, \quad CO = \frac{a + b}{2}, \quad CF = \sqrt{\frac{a^2 + b^2}{2}},$$
$$CE = \sqrt{ab}, \quad CH = \frac{2ab}{a + b} = \frac{2}{(1/a) + (1/b)}.$$
Dễ thấy $CH \le CE \le CO \le CF$. Đẳng thức xảy ra khi $a = b \iff AB = 0$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/286/figures/fig-02-bdt-hinh-hoc-h1.svg' | relative_url }}" alt="Hình 1 — Đường tròn đường kính AB biểu diễn bốn trung bình">
  <figcaption>Hình 1</figcaption>
</figure>

Ta thấy trên Hình 2:
$$2a^2 + 2b^2 \ge (a + b)^2 \iff \sqrt{\frac{a^2 + b^2}{2}} \ge \frac{a + b}{2}.$$

Trên Hình 3:
$$\left(\sqrt{a + b}\right)^2 \ge 4\cdot\frac{\sqrt{a}\cdot\sqrt{b}}{2} \iff \frac{a + b}{2} \ge \sqrt{ab}.$$

Trên Hình 4:
$$\left(\frac{1}{a} + \frac{1}{b}\right)^2 \ge 4\cdot\frac{1}{a}\cdot\frac{1}{b} \iff \frac{1}{a} + \frac{1}{b} \ge \frac{2}{\sqrt{ab}} \iff \sqrt{ab} \ge \frac{2}{(1/a) + (1/b)}.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/286/figures/fig-03-bdt-hinh-hoc-h2-h3-h4.svg' | relative_url }}" alt="Hình 2, Hình 3, Hình 4 — Minh họa hình học các bất đẳng thức trung bình">
  <figcaption>Hình 2, Hình 3 và Hình 4</figcaption>
</figure>

Trong các trường hợp trên đẳng thức xảy ra khi $a = b$. Rất tiếc rằng không có bạn nào trả lời đầy đủ các trường hợp.

*PHI PHI*
