---
layout: thtt_article
title: "Sai lầm ở đâu?: Giải đáp «Phân vân» — Phải chăng là... đúng!"
slug: "17-sai-lam-o-dau"
section: "Sai lầm ở đâu?"
author: "Ngọc Hiển, Nguyễn Đức Tấn"
issue: 321
month: "03"
year: 2004
magazine_pages: "27"
pages: "27"
lang: vi
permalink: /thtt/321/17-sai-lam-o-dau/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/321/photos/banner-sai-lam-o-dau.webp' | relative_url }}" alt="Chuyên mục Sai lầm ở đâu?">
</figure>

### Giải đáp bài: PHÂN VÂN
*(THTT số 318, tháng 12 năm 2003)*

Nhận xét rằng với hai hàm $y = f(x)$ và $y = g(x)$ xác định trên $\mathbb{R}$ thì từ $\min_{x \in \mathbb{R}} f(x) \ge \max_{x \in \mathbb{R}} g(x) \Rightarrow f(x) \ge g(x) \ (\forall x \in \mathbb{R})$ là đúng (nghĩa là $f(x_0) \ge g(x_0)$ với mọi giá trị xác định $x_0$ thuộc $\mathbb{R}$), nhưng điều ngược lại chưa chắc đúng. Đây là nguyên nhân chính dẫn đến sai lầm. Có thể đưa ra phản ví dụ sau:

Với hai hàm $f(x) = \sin x$; $g(x) = -\sqrt{2} + \cos x$ xác định trên $\mathbb{R}$, ta có: $f(x) \ge g(x) \ (\forall x \in \mathbb{R})$, nhưng $\min_{x \in \mathbb{R}} f(x) = -1 < \max_{x \in \mathbb{R}} g(x) = 1 - \sqrt{2}$. Như vậy ta thấy rằng ĐK $m \ge 1 + \sqrt{2}$ ở lời giải đã đăng chỉ là ĐK đủ mà chưa là ĐK cần. Vì vậy kết quả trên chưa phải là tập tất cả các giá trị của tham số $m$ để bất phương trình đã cho nghiệm đúng với mọi $x$.

**Giải lại bài toán:** Xét hàm
$$f(x) = \sin x + \cos x - \sin 2x = \frac{5}{4} - \left(\sin x + \cos x - \frac{1}{2}\right)^2 \le \frac{5}{4}.$$
Tồn tại $x_0$ để $\sin x_0 + \cos x_0 = \dfrac{1}{2}$.

Suy ra $\max_{x \in \mathbb{R}} f(x) = \dfrac{5}{4}$. Vậy để BPT đã cho nghiệm đúng với mọi $x \in \mathbb{R}$ thì ĐK cần và đủ là $m \ge \max_{x \in \mathbb{R}} f(x)$, hay $m \ge \dfrac{5}{4}$.

Rất nhiều bạn đã chỉ đúng chỗ sai của lời giải bài toán và hầu hết các bạn đều giải lại bằng PP đạo hàm: tìm giá trị lớn nhất của hàm $f(x) = \sin x + \cos x - \sin 2x$ trên $\mathbb{R}$, hay hàm $f(t) = -t^2 + t + 1$ trên $[-\sqrt{2}, \sqrt{2}]$ để suy ra kết quả đúng là $m \ge \dfrac{5}{4}$. Sau đây là các bạn có đáp án tốt hơn cả: Nguyễn Minh Tháp (10A1 Toán, ĐHKHTN – ĐHQG Hà Nội), Đỗ Xuân Chi (11A4, THPT Xuân Đỉnh, Từ Liêm, Hà Nội); Nguyễn Văn Ngọc (10 Lí, THPT chuyên Bắc Ninh, Bắc Ninh); Nguyễn Tiến Dũng (10A1, THPT Thanh Hà, Hải Dương); Nguyễn Hoàng Minh (10A1, THPT Lê Quý Đôn, Tp. Quy Nhơn, Bình Định).

*NGỌC HIỂN*

### PHẢI CHĂNG LÀ... ĐÚNG!

**Bài toán:** *Cho $a, b$ là hai số dương và $x, y, z$ là các số dương tùy ý. Tìm giá trị nhỏ nhất của biểu thức:*
$$M = \frac{x^2}{(ay + bz)(az + by)} + \frac{y^2}{(az + bx)(ax + bz)} + \frac{z^2}{(ax + by)(ay + bx)}.$$

Một bạn học sinh đã giải như sau:

Dễ dàng chứng minh được:
$$(ay + bz)^2 \le (a^2 + b^2)(y^2 + z^2)$$
Tương tự $(az + by)^2 \le (a^2 + b^2)(z^2 + y^2)$.

Vậy $\dfrac{x^2}{(ay + bz)(az + by)} \ge \dfrac{x^2}{(a^2 + b^2)(y^2 + z^2)}$.

Tương tự:
$$\frac{y^2}{(az + bx)(ax + bz)} \ge \frac{y^2}{(a^2 + b^2)(z^2 + x^2)}; \qquad \frac{z^2}{(ax + by)(ay + bx)} \ge \frac{z^2}{(a^2 + b^2)(x^2 + y^2)}.$$

Do đó:
$$M \ge \frac{1}{a^2 + b^2}\left(\frac{x^2}{y^2 + z^2} + \frac{y^2}{z^2 + x^2} + \frac{z^2}{x^2 + y^2}\right).$$

Mặt khác ta chứng minh được:
$$\frac{x^2}{y^2 + z^2} + \frac{y^2}{z^2 + x^2} + \frac{z^2}{x^2 + y^2} \ge \frac{3}{2}.$$
Suy ra $M \ge \dfrac{3}{2(a^2 + b^2)}$.

Dấu đẳng thức xảy ra $\Leftrightarrow x = y = z$.

Vậy giá trị nhỏ nhất của $M$ là $\dfrac{3}{2(a^2 + b^2)}$.

Cách trình bày trên phải chăng là... đúng! Bạn giải bài toán này như thế nào?

*NGUYỄN ĐỨC TẤN (Tp. Hồ Chí Minh)*
