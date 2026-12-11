---
layout: thtt_article
title: "Một phương pháp chứng minh một số là hợp số và ứng dụng"
slug: "01-mot-phuong-phap-chung-minh-mot-so-la-hop-so-va-ung-dung"
section: "Dành cho Trung học cơ sở"
author: "Thân Ngọc Thành (GV Đại học Nông nghiệp Hà Nội)"
issue: 409
month: "07"
year: 2011
magazine_pages: "1–2"
pages: "1–2"
lang: vi
permalink: /thtt/409/01-mot-phuong-phap-chung-minh-mot-so-la-hop-so-va-ung-dung/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/409/photos/header-thcs.webp' | relative_url }}" alt="Dành cho Trung học cơ sở">
</figure>

**HỢP SỐ** là một khái niệm cơ bản và đẹp đẽ của số học. Trong quá trình học, chúng ta đã gặp nhiều bài toán chứng minh một số là hợp số. Thông thường, phương pháp chủ yếu dựa vào định nghĩa: *"Hợp số là số tự nhiên lớn hơn $1$ và có số ước số lớn hơn $2$"*. Bài viết này xin giới thiệu một phương pháp khác dựa vào nhận xét sau đây.

**Nhận xét.** *Số $a$ là hợp số nếu tồn tại một tích các số nguyên dương $A = a_1a_2\dots a_n$ ($n \ge 2$) sao cho $a$ là ước số của $A$ và $a > a_i$ với $i = 1, 2, \dots, n$.*

Thật vậy, giả sử $a$ là số nguyên tố và $A \,\vdots\, a$. Suy ra, tồn tại một chỉ số $k$ ($1 \le k \le n$) sao cho $a_k$ chia hết cho $a$. Điều này vô lí, vì $a > a_k$.

---

**Bài toán 1.** *Giả sử $a = x^2 + xy + 3y^2$ là một ước số của $A = x^6 - y^6$, với mọi $x, y$ là các số tự nhiên. Chứng minh rằng $a$ là hợp số.*

**Lời giải.** Ta có

$$A = x^6 - y^6 = (x^2 - y^2)(x^2 - xy + y^2)(x^2 + xy + y^2).$$

Do $a$ là ước số của $A$ và $a > x^2 - y^2$, $a > x^2 + xy + y^2$, $a > x^2 - xy + y^2$, $\forall x, y \in \mathbb{N}$ nên theo nhận xét trên $a$ là hợp số. $\square$

---

**Bài toán 2.** *Cho $a, b, c, d$ là các số nguyên dương thỏa mãn điều kiện $ac = bd$. Chứng minh rằng $a + b + c + d$ là hợp số.*

**Lời giải.** Ta có

$$ac = bd \Leftrightarrow (a + b)(a + d) = a(a + b + c + d) = A.$$

Do $a + d < a + b + c + d$; $a + b < a + b + c + d$ và đều là ước số của $A$ nên theo nhận xét trên ta có đpcm. $\square$

---

**Bài toán 3.** *Cho $a, b, c$ là ba số nguyên dương đôi một phân biệt thỏa mãn $a^3 + b^3 + c^3$ chia hết cho $P = a + b + c$. Chứng minh rằng $P$ là hợp số.*

**Lời giải.** Ta có

$$a^3 + b^3 + c^3 - 3abc = (a + b + c)(a^2 + b^2 + c^2 - ab - bc - ca).$$

Từ giả thiết suy ra $P$ là ước số của $3abc$. Vì $a, b, c$ là ba số tự nhiên đôi một phân biệt nên $P > a$, $P > b$, $P > c$, $P > 3$ và do đó theo nhận xét trên $P$ là hợp số. $\square$

---

**Bài toán 4.** *Cho hai số tự nhiên $m, n$ thỏa mãn $m + n + 1$ là một ước số nguyên tố của $2(m^2 + n^2) - 1$. Chứng minh rằng $m = n$.* *(Thi Quốc gia Thụy Sĩ 2010).*

**Lời giải.** Giả sử $m \ne n$. Vì $m + n + 1$ là ước số của $(m + n)^2 - 1 = (m + n + 1)(m + n - 1)$, kết hợp với giả thiết thì $m + n + 1$ phải là ước số của

$$(2(m^2 + n^2) - 1) - ((m + n)^2 - 1) = (m - n)^2 = |m - n|\cdot|m - n|.$$

Do $m + n + 1 > |m - n|$ nên theo nhận xét trên $m + n + 1$ là hợp số. Điều này mâu thuẫn với giả thiết đề bài hay điều giả sử là sai. Vậy $m = n$. $\square$

---

**Bài toán 5.** *Cho $a, b, c, d, e, f$ là các số nguyên dương. Giả sử $S = a + b + c + d + e + f$ là ước số chung của $abc + def$ và $ab + bc + ca - de - ef - fd$. Chứng minh rằng $S$ là hợp số.* *(Đề dự tuyển IMO 2005).*

**Lời giải.** Xét đa thức

$$f(x) = (x + a)(x + b)(x + c) - (x - d)(x - e)(x - f) = Sx^2 + (ab + bc + ca - de - ef - fd)x + (abc + def).$$

Từ giả thiết suy ra $S$ là ước số của $f(x)$ với mọi $x$ là số tự nhiên. Do vậy, $S$ là ước của $f(d) = (a + d)(b + d)(c + d)$. Lại do $S > a + d$; $S > b + d$; $S > c + d$ nên theo nhận xét trên, $S$ phải là hợp số. $\square$

---

**Bài toán 6.** *Cho $a, b, c, d$ là các số tự nhiên đôi một phân biệt thỏa mãn*

$$a^2 + d^2 = b^2 + c^2 = P.$$

*Chứng minh rằng:*
1) *$P$ là hợp số.*
2) *$ab + cd$ và $ac + bd$ không thể đồng thời là số nguyên tố.*

**Lời giải.** Từ giả thiết, ta có

$$(ab + cd)(ac + bd) = ad(b^2 + c^2) + bc(a^2 + d^2) = (ad + bc)(a^2 + d^2). \quad (*)$$

Suy ra $P$ là một ước số của $(ab + cd)(ac + bd)$ $(**)$.

1) Lại có

$$2(a^2 + d^2 - ab - cd) = (a - b)^2 + (c - d)^2 > 0.$$

Suy ra $a^2 + d^2 > ab + cd$. Tương tự $a^2 + d^2 > bd + ac$.

Từ $(**)$, kết hợp với nhận xét trên ta được $P$ là hợp số.

2) Do $a^2 + d^2 > ab + cd$, $a^2 + d^2 > ac + bd$ và theo $(*)$, suy ra $ab + cd > ad + bc$, $ac + bd > ad + bc$. Giả sử $ab + cd$, $ac + bd$ đều là số nguyên tố. Khi đó $ad + bc$ phải là ước của $ab + cd$ hoặc $ac + bd$. Điều này là vô lí. Ta có điều phải chứng minh. $\square$

---

**Bài toán 7.** *Cho $a > b > c > d$ là các số tự nhiên thỏa mãn*

$$ac + bd = (b + d + a - c)(b + d - a + c).$$

*Chứng minh rằng $ab + cd$ là hợp số.*

**Lời giải.** Đẳng thức đã cho tương đương với

$$a^2 - ac + c^2 = b^2 + bd + d^2.$$

Do vậy

$$\begin{aligned}
(ab + cd)(ad + bc) &= ac(b^2 + d^2) + bd(a^2 + c^2) \\
&= ac(b^2 - bd + d^2) + bd(a^2 + ac + c^2) \\
&= (ac + bd)(a^2 - ac + c^2). \quad (*)
\end{aligned}$$

Ta có $(ab + cd) - (ac + bd) = (a - d)(b - c) > 0$, và $(ac + bd) - (ad + bc) = (a - b)(c - d) > 0$. Nên $ab + cd > ac + bd > ad + bc$.

Giả sử $ab + cd$ là số nguyên tố. Suy ra $(ab + cd, ac + bd) = 1$, do đó theo $(*)$, $ac + bd$ là ước số của $ad + bc$ (vô lí vì $ac + bd > ad + bc$). Vậy $ab + cd$ là hợp số. $\square$

---

### Bài tập luyện tập

Cuối cùng, mời bạn đọc cùng luyện tập thông qua các bài toán sau đây:

**Bài 1.** Cho các số nguyên dương $a, b, c, d$ với $a \ge b \ge c$ thỏa mãn các điều kiện sau:
a) $abc = d^3$,
b) $a + b + c - d$ là ước số nguyên tố của $ab + bc + ca - d^2$.

Chứng minh rằng $b = d$.

*HD.* Tương tự **Bài toán 5**, xét đa thức sau

$$f(x) = (x + a)(x + b)(x + c) - (x^2 + d^2)(x + d).$$

Vậy $a + b + c - d$ là một ước nguyên tố của $f(-d) = (a - d)(b - d)(c - d)$.

Theo điều kiện a) và áp dụng BĐT Cauchy, suy ra $a + b + c \ge 3d$. Do đó, $a + b + c - d > |a - d|$; $a + b + c - d > |b - d|$; $a + b + c - d > |c - d| \Rightarrow f(-d) = 0$. Từ đó, suy ra $b = d$.

**Bài 2.** Cho ba số tự nhiên $a, b, c$ là độ dài các cạnh của một tam giác. Chứng minh rằng nếu $a + b$ là một ước số lẻ của

$$a(b - c)^2 + b(a - c)^2 + c(a - b)^2$$

thì nó là hợp số.

*HD.* Tương tự **Bài toán 3**, sử dụng hằng đẳng thức

$$a(b - c)^2 + b(a - c)^2 + c(a - b)^2 = (a + b)(b + c)(c + a) - 8abc.$$

Kết hợp điều kiện bài toán, suy ra $a + b$ là ước số lẻ của $abc$. Do điều kiện $a, b, c$ là độ dài ba cạnh của tam giác nên $a + b > a$, $a + b > b$, $a + b > c$, suy ra $a + b$ là hợp số.

**Bài 3.** Cho $n$ là số tự nhiên thỏa mãn $n^2 + 2$ là ước nguyên tố của $n^8 - 1$. Chứng minh rằng $n = 1$.

*HD.* Dựa vào phân tích $n^8 - 1 = (n^2 - 1)(n^2 + 1)(n^4 + 1)$.
