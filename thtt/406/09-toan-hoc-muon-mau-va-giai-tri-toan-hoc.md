---
layout: thtt_article
title: "Mèo đuổi Chuột & Giải đáp: Bài toán Con Rùa chạy trên đường băng bằng cao su"
slug: "09-toan-hoc-muon-mau-va-giai-tri-toan-hoc"
section: "Toán học muôn màu & Giải trí toán học"
author: "Phi Phi, An Minh"
issue: 406
month: "04"
year: 2011
magazine_pages: "15"
pages: "15"
lang: vi
permalink: /thtt/406/09-toan-hoc-muon-mau-va-giai-tri-toan-hoc/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/406/photos/header-toan-muon-mau.webp' | relative_url }}" alt="Toán học muôn màu">
</figure>

### Mèo đuổi Chuột

*Phi Phi*

Trên một sân phẳng hình lục giác đều $ABDEFG$ có tường bao quanh, một con *Chuột* đứng ở điểm $C$ và một chú *Mèo* đứng ở điểm $M$ với $CB = 2CD = 2MD$. *Chuột* chạy trên sân theo đường thẳng $CH$, tạo thành với tường $BC$ một góc $30^\circ$, khi gặp tường $AB$ tại điểm $H$ thì chạy theo đường thẳng $HK$ tạo thành với tường $AH$ một góc $30^\circ$ và cứ chạy như thế. Khi *Chuột* bắt đầu chạy thì *Mèo* cũng bắt đầu chạy đuổi *Chuột* và *Mèo* vừa chạy vừa theo dõi *Chuột* nên tốc độ của *Mèo* chỉ bằng tốc độ của *Chuột*. Hỏi *Mèo* phải chạy theo đường nào để bắt gặp *Chuột* với thời gian ít nhất?

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/406/figures/09-hinh-meo-duoi-chuot.svg' | relative_url }}" alt="Hình vẽ bài Mèo đuổi Chuột trên sân lục giác đều ABDEFG">
  <figcaption>Sân hình lục giác đều $ABDEFG$</figcaption>
</figure>

---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/406/photos/header-giai-tri.webp' | relative_url }}" alt="Giải trí toán học">
</figure>

### Giải đáp: Bài toán Con Rùa chạy trên đường băng bằng cao su

*(Đề đăng trên THTT số 398, tháng 8 năm 2010 — An Minh)*

Gọi $S_n$ là quãng đường Rùa đi được cuối buổi chiều ngày thứ $n$ ($n = 1, 2, 3, \dots$) với $S_1 = 10$. Sau đêm thứ $n$, quãng đường đi được của Rùa dãn theo đường băng với cùng tỉ lệ là

$$\frac{S_{n+1} - 10}{S_n} = \frac{100(n + 1)}{100n} \qquad \text{hay} \qquad \frac{S_{n+1}}{n + 1} = \frac{S_n}{n} + \frac{10}{n + 1}. \qquad (*)$$

Cho $n$ chạy từ $1$ đến $k - 1$ trong $(*)$ rồi cộng theo từng vế được

$$\frac{S_k}{k} = \frac{S_1}{1} + 10\left(\frac{1}{2} + \frac{1}{3} + \frac{1}{4} + \dots + \frac{1}{k}\right) \Rightarrow S_k = 10k \cdot A_k \quad \text{với } A_k = 1 + \frac{1}{2} + \frac{1}{3} + \dots + \frac{1}{k}.$$

Sau $k$ ngày thì đường băng dài $100k$ nên nếu tồn tại số $k$ để $S_k > 100k$ hay $A_k > 10$ thì Rùa sẽ đi đến đích. Dễ thấy

$$\frac{1}{3} + \frac{1}{4} > \frac{2}{2^2} = \frac{1}{2}, \qquad \frac{1}{5} + \frac{1}{6} + \frac{1}{7} + \frac{1}{8} > \frac{2^2}{2^3} = \frac{1}{2},$$

tổng quát $\dfrac{1}{2^n + 1} + \dfrac{1}{2^n + 2} + \dots + \dfrac{1}{2^{n+1}} > \dfrac{2^n}{2^{n+1}} = \dfrac{1}{2}$.

Từ đó khi chọn $k = 2^{18}$ thì $A_k > 10$ hay $S_k > 100k$, nghĩa là *Rùa* sẽ đi đến đích.

*Các bạn có lời giải đúng và gọn, được nhận tặng phẩm:* Nguyễn Văn Hoàng (11T7, THPT Đô Lương I, Nghệ An); Đinh Ngọc Hải (11 Lí, THPT chuyên Biên Hòa, TP. Phủ Lý, Hà Nam).
