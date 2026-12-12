---
layout: thtt_article
title: "Xây dựng các bất đẳng thức từ các hằng đẳng thức"
slug: "02-xay-dung-cac-bat-dang-thuc-tu-cac-hang-dang-thuc"
section: "Dành cho Trung học cơ sở"
author: "Mạc Đăng Nghị (GV THPT Nguyễn Trãi, Hải Dương)"
issue: 351
month: "09"
year: 2006
magazine_pages: "2–3"
pages: "2–3"
lang: vi
permalink: /thtt/351/02-xay-dung-cac-bat-dang-thuc-tu-cac-hang-dang-thuc/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/351/photos/banner-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho Trung học cơ sở">
</figure>

Qua bài viết này chúng tôi muốn cung cấp cho bạn đọc một kĩ thuật "nho nhỏ" để thiết lập các bất đẳng thức từ các hằng đẳng thức.

### Bổ đề 1

*Chứng minh rằng*

$$(a+b)^4 + (a-b)^4 = 2(a^4 + b^4 + 6a^2b^2) \qquad (\text{I})$$

*với $a, b$ là hai số thực tùy ý.*

**Chứng minh.** Thật vậy,

$$\begin{aligned}
(a+b)^4 + (a-b)^4 &= \bigl[(a+b)^2 + (a-b)^2\bigr]^2 - 2(a+b)^2(a-b)^2 \\
&= (2a^2 + 2b^2)^2 - 2(a^2 - b^2)^2 \\
&= 4(a^4 + 2a^2b^2 + b^4) - 2(a^4 - 2a^2b^2 + b^4) \\
&= 2(a^4 + b^4 + 6a^2b^2). \quad \square
\end{aligned}$$

Áp dụng hằng đẳng thức $(\text{I})$ với ba số thực $x, y, z$ tùy ý, ta có:

$$(x+y+z)^4 + (x+y-z)^4 = 2\bigl[(x+y)^4 + z^4 + 6z^2(x+y)^2\bigr] \qquad (1)$$

và

$$(z+x-y)^4 + (z-x+y)^4 = 2\bigl[(x-y)^4 + z^4 + 6z^2(x-y)^2\bigr]. \qquad (2)$$

Cộng theo vế của $(1)$ và $(2)$:

$$\begin{aligned}
&(x+y+z)^4 + (y+z-x)^4 + (z+x-y)^4 + (x+y-z)^4 \\
&\quad = 2\bigl[(x+y)^4 + (x-y)^4 + 2z^4 + 6z^2(x+y)^2 + 6z^2(x-y)^2\bigr] \\
&\quad = 4(x^4 + y^4 + z^4 + 6x^2y^2 + 6y^2z^2 + 6z^2x^2).
\end{aligned}$$

Mặt khác $x^2y^2 + y^2z^2 + z^2x^2 \le x^4 + y^4 + z^4$. Suy ra:

$$(x+y+z)^4 + (y+z-x)^4 + (z+x-y)^4 + (x+y-z)^4 \le 28(x^4 + y^4 + z^4).$$

Từ đó ta có bài toán sau đây.

**Bài toán 1.** *Chứng minh rằng*

$$28(x^4 + y^4 + z^4) \ge (x+y+z)^4 + (y+z-x)^4 + (z+x-y)^4 + (x+y-z)^4,$$

*với $x, y, z$ là ba số thực tùy ý.*

Từ bài toán 1 và $(x+y+z)^4 \ge 0$ dẫn đến bài toán 2 sau đây.

**Bài toán 2.** *Chứng minh rằng*

$$28(x^4 + y^4 + z^4) \ge (y+z-x)^4 + (z+x-y)^4 + (x+y-z)^4$$

*với $x, y, z$ là ba số thực tùy ý.*

Trong bài toán 2, nếu ta đặt

$$a = \frac{y+z-x}{2}, \quad b = \frac{z+x-y}{2}, \quad c = \frac{x+y-z}{2}$$

thì ta có bài toán 3 sau đây.

**Bài toán 3.** *Chứng minh rằng*

$$(a+b)^4 + (b+c)^4 + (c+a)^4 \ge \frac{4}{7}(a^4 + b^4 + c^4)$$

*với ba số thực $a, b, c$ tùy ý.*

### Bổ đề 2

*Với hai số thực $a, b$ tùy ý, chứng minh rằng*

$$(a+b)^6 + (a-b)^6 = 2(a^6 + b^6 + 15a^4b^2 + 15a^2b^4). \qquad (\text{II})$$

**Chứng minh.** Thật vậy,

$$\begin{aligned}
(a+b)^6 + (a-b)^6 &= \bigl[(a+b)^4 + (a-b)^4\bigr]\bigl[(a+b)^2 + (a-b)^2\bigr] - (a-b)^2(a+b)^4 - (a+b)^2(a-b)^4 \\
&= (2a^4 + 2b^4 + 12a^2b^2)(2a^2 + 2b^2) - (a^2 - b^2)^2(2a^2 + 2b^2) \\
&= 2(a^2 + b^2)(a^4 + b^4 + 14a^2b^2) \\
&= 2(a^6 + b^6 + 15a^4b^2 + 15a^2b^4). \quad \square
\end{aligned}$$

Áp dụng hằng đẳng thức $(\text{II})$ với ba số thực $x, y, z$ tùy ý, ta có:

$$(x+y+z)^6 + (x+y-z)^6 = 2\bigl[(x+y)^6 + z^6 + 15(x+y)^4z^2 + 15(x+y)^2z^4\bigr] \qquad (3)$$

và

$$(z+x-y)^6 + (z-x+y)^6 = 2\bigl[(x-y)^6 + z^6 + 15(x-y)^4z^2 + 15(x-y)^2z^4\bigr]. \qquad (4)$$

Cộng theo vế của $(3)$ và $(4)$, đồng thời áp dụng các hằng đẳng thức $(\text{I})$ và $(\text{II})$ dẫn đến:

$$\begin{aligned}
&(x+y+z)^6 + (y+z-x)^6 + (z+x-y)^6 + (x+y-z)^6 \\
&\quad = 2\Bigl\{\bigl[(x+y)^6 + (x-y)^6\bigr] + 2z^6 + 15z^2\bigl[(x+y)^4 + (x-y)^4\bigr] + 15z^4\bigl[(x+y)^2 + (x-y)^2\bigr]\Bigr\} \\
&\quad = 2\bigl[2(x^6 + y^6 + 15x^4y^2 + 15x^2y^4) + 2z^6 + 15z^2(2x^4 + 2y^4 + 12x^2y^2) + 15z^4(2x^2 + 2y^2)\bigr] \\
&\quad = 4(x^6 + y^6 + z^6) + 360x^2y^2z^2 + 60(x^4y^2 + y^4z^2 + z^4x^2 + x^2y^4 + y^2z^4 + z^2x^4).
\end{aligned}$$

Mặt khác:

$$\begin{aligned}
x^2y^4 + y^2z^4 + z^2x^4 &\le x^6 + y^6 + z^6, \\
x^4y^2 + y^4z^2 + z^4x^2 &\le x^6 + y^6 + z^6, \\
3x^2y^2z^2 &\le x^6 + y^6 + z^6.
\end{aligned}$$

Suy ra:

$$(x+y+z)^6 + (y+z-x)^6 + (z+x-y)^6 + (x+y-z)^6 \le 244(x^6 + y^6 + z^6).$$

Từ đó ta có các bài toán sau đây.

**Bài toán 4.** *Chứng minh rằng với mọi số thực $x, y, z$, luôn có:*

$$(x+y+z)^6 + (y+z-x)^6 + (z+x-y)^6 + (x+y-z)^6 \le 244(x^6 + y^6 + z^6).$$

**Bài toán 5.** *Chứng minh rằng với mọi số thực $x, y, z$, luôn có:*

$$(y+z-x)^6 + (z+x-y)^6 + (x+y-z)^6 \le 244(x^6 + y^6 + z^6).$$

**Bài toán 6.** *Chứng minh rằng với mọi số thực $a, b, c$, luôn có:*

$$(a+b)^6 + (b+c)^6 + (c+a)^6 \ge \frac{16}{61}(a^6 + b^6 + c^6).$$

### Bổ đề 3

*Chứng minh rằng*

$$(a+b)^8 + (a-b)^8 = 2(a^8 + b^8 + 28a^6b^2 + 28a^2b^6 + 70a^4b^4) \qquad (\text{III})$$

*với hai số thực $a, b$ tùy ý.*

**Chứng minh.** Ta có:

$$\begin{aligned}
(a+b)^8 + (a-b)^8 &= \bigl[(a-b)^4 + (a+b)^4\bigr]^2 - 2(a+b)^4(a-b)^4 \\
&= (2a^4 + 2b^4 + 12a^2b^2)^2 - 2(a^2 - b^2)^4 \\
&= (2a^4 + 2b^4 + 12a^2b^2)^2 - 2(a^4 + b^4 - 2a^2b^2)^2 \\
&= 2a^8 + 2b^8 + 140a^4b^4 + 56a^6b^2 + 56a^2b^6 \\
&= 2(a^8 + b^8 + 28a^6b^2 + 28a^2b^6 + 70a^4b^4). \quad \square
\end{aligned}$$

Từ đó, tương tự như trên ta thiết lập được các bài toán sau đây.

**Bài toán 7.** *Chứng minh rằng với mọi số $x, y, z \in \mathbb{R}$ thì:*

$$(x+y+z)^8 + (y+z-x)^8 + (z+x-y)^8 + (x+y-z)^8 \le 2188(x^8 + y^8 + z^8).$$

**Bài toán 8.** *Chứng minh rằng với mọi số $x, y, z \in \mathbb{R}$ thì:*

$$(y+z-x)^8 + (z+x-y)^8 + (x+y-z)^8 \le 2188(x^8 + y^8 + z^8).$$

**Bài toán 9.** *Chứng minh rằng với mọi số $a, b, c \in \mathbb{R}$ thì:*

$$(a+b)^8 + (b+c)^8 + (c+a)^8 \ge \frac{64}{547}(a^8 + b^8 + c^8).$$

Hoàn toàn tương tự ta thu được các bài toán bất đẳng thức sau đây.

**Bài toán 10.** *Cho tam giác $ABC$ với ba cạnh $a, b, c$ và nửa chu vi $p$. Chứng minh rằng:*

$$a^4 + b^4 + c^4 \ge \frac{4}{7}\bigl[p^4 + (p-a)^4 + (p-b)^4 + (p-c)^4\bigr].$$

**Bài toán 11.** *Chứng minh rằng với mọi số $a, b, c \in \mathbb{R}$ luôn có:*

a) $(a+b)^{10} + (b+c)^{10} + (c+a)^{10} \ge \dfrac{256}{4921}(a^{10} + b^{10} + c^{10})$;

b) $(a+b)^{12} + (b+c)^{12} + (c+a)^{12} \ge \dfrac{1024}{44287}(a^{12} + b^{12} + c^{12})$.

Các bạn hãy tự xét xem trong mỗi bài toán trên khi nào có đẳng thức?
