---
layout: thtt_article
title: "Giải đáp bài «Đã chuẩn chưa?» & Lời giải một phương trình vô tỉ"
slug: "12-sai-lam-o-dau"
section: "Sai lầm ở đâu?"
author: "Ngọc Hiền & Bùi Tuấn Anh (GV THPT Yên Thủy A, Hòa Bình)"
issue: 347
month: "05"
year: 2006
magazine_pages: "30"
pages: "30"
lang: vi
permalink: /thtt/347/12-sai-lam-o-dau/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/347/photos/banner-sai-lam-o-dau.webp' | relative_url }}" alt="Chuyên mục Sai lầm ở đâu?">
</figure>

## Giải đáp bài: Đã chuẩn chưa?
*(Đề đăng trên THTT số 343, tháng 1.2006 — Ngọc Hiền)*

Vế trái bất đẳng thức đã cho có tính **hoán vị vòng quanh**, nên chỉ được giả sử một biến nào đó lớn nhất hoặc nhỏ nhất chứ không được giả sử đồng thời $x \ge y \ge z \ge 0$. Do đó đoạn lập luận *"Tương tự có $\dfrac{1+y^2}{1+z+x^2} \ge \dfrac{2}{3}$ và $\dfrac{1+z^2}{1+x+y^2} \ge \dfrac{2}{3}$"* là không chính xác vì vai trò của $x, y, z$ không bình đẳng.

**Lời giải đúng** *(theo bạn Nguyễn Thị Hạnh Dung, 11 Toán, THPT chuyên Hà Tĩnh):*

Ta có:

$$\frac{1+x^2}{1+y+z^2} + \frac{1+y^2}{1+z+x^2} + \frac{1+z^2}{1+x+y^2} \ge \frac{2(1+x^2)}{2(1+z^2)+(1+y^2)} + \frac{2(1+y^2)}{2(1+x^2)+(1+z^2)} + \frac{2(1+z^2)}{2(1+y^2)+(1+x^2)} = M.$$

Đặt $a = 1 + x^2$, $b = 1 + y^2$, $c = 1 + z^2$ ($a, b, c > 0$). Khi đó:

$$M = \frac{2a}{2c+b} + \frac{2b}{2a+c} + \frac{2c}{2b+a}.$$

Đặt $N = \dfrac{c}{2c+b} + \dfrac{a}{2a+c} + \dfrac{b}{2b+a}$ và $P = \dfrac{b}{2c+b} + \dfrac{c}{2a+c} + \dfrac{a}{2b+a}$, thì $2N + P = 3$. Áp dụng BĐT Cauchy:

$$M + N = \frac{2a+c}{2c+b} + \frac{2b+a}{2a+c} + \frac{2c+b}{2b+a} \ge 3 \implies 2M + 2N \ge 6, \qquad (4)$$

$$2P + \frac{M}{2} = \frac{2b+a}{2c+b} + \frac{2c+b}{2a+c} + \frac{2a+c}{2b+a} \ge 3 \implies P + \frac{M}{4} \ge \frac{3}{2}. \qquad (5)$$

Cộng vế theo vế $(4)$ và $(5)$ thu được $\dfrac{9M}{4} + (2N + P) \ge \dfrac{15}{2}$. Do $2N + P = 3$ nên $M \ge 2$. Đẳng thức xảy ra khi và chỉ khi $x = y = z = 1$.

Ngoài bạn Dung, hai bạn có đáp án đúng là: Đỗ Văn Đức (9A1, THCS Tế Tiêu, Mỹ Đức, Hà Tây) và Hoàng Đức Ý (10T, THPT chuyên Lam Sơn, Thanh Hóa).

## Lời giải một phương trình vô tỉ
*(Bùi Tuấn Anh — GV THPT Yên Thủy A, Hòa Bình)*

**Đề bài.** Giải phương trình:

$$\sqrt{2x^2 - 2x + 1} + \sqrt{x^2 - 6x + 13} + \sqrt{x^2 - 2x + 2} = \sqrt{2(x^2 + 9)}.$$

**Lời giải.** Với mọi số thực $a, b, c, d$ ta có bất đẳng thức Minkowski:

$$\sqrt{a^2 + b^2} + \sqrt{c^2 + d^2} \ge \sqrt{(a + c)^2 + (b + d)^2}, \qquad (1)$$

đẳng thức xảy ra khi và chỉ khi $ad = bc$.

Gọi $f(x)$ là vế trái phương trình:

$$f(x) = \sqrt{(x - 1)^2 + x^2} + \sqrt{(3 - x)^2 + 2^2} + \sqrt{(1 - x)^2 + 1}.$$

Áp dụng $(1)$ hai lần:

$$\sqrt{(x - 1)^2 + x^2} + \sqrt{(3 - x)^2 + 2^2} \ge \sqrt{2^2 + (x + 2)^2}, \qquad (2)$$

đẳng thức khi $2(x - 1) = x(3 - x)$; và:

$$\sqrt{2^2 + (x + 2)^2} + \sqrt{(1 - x)^2 + 1} \ge \sqrt{(3 - x)^2 + (x + 3)^2} = \sqrt{2(x^2 + 9)}, \qquad (3)$$

đẳng thức khi $2 = (x + 2)(1 - x)$.

Từ đó $f(x) \ge \sqrt{2(x^2 + 9)}$. Đẳng thức xảy ra khi và chỉ khi:

$$\begin{cases}
2(x - 1) = x(3 - x) \\
2 = (x + 2)(1 - x)
\end{cases} \iff x = -1.$$

Vậy phương trình có nghiệm duy nhất $x = -1$. *Mời các bạn cho biết ý kiến của mình: lời giải trên đã chuẩn xác chưa? Lời giải của bạn như thế nào?*
