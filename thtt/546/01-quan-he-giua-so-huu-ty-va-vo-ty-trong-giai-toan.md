---
layout: thtt_article
title: "Quan hệ giữa số hữu tỷ và vô tỷ trong giải toán"
slug: "01-quan-he-giua-so-huu-ty-va-vo-ty-trong-giai-toan"
section: "Dành cho Trung học Cơ sở"
author: "Vũ Hữu Chín (GV THCS Hồng Bàng, Q. Hồng Bàng, Hải Phòng)"
issue: 546
month: 12
year: 2022
magazine_pages: "1–10, 14"
pages: "1–10, 14"
lang: vi
permalink: /thtt/546/quan-he-giua-so-huu-ty-va-vo-ty-trong-giai-toan/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/546/photos/sec-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho Trung học Cơ sở">
</figure>

Trong đề thi vào lớp 10 THPT, THPT chuyên, thi HSG lớp 9, nhiều học sinh còn lúng túng khi gặp những bài toán thuộc dạng toán có liên quan đến quan hệ giữa số hữu tỷ và vô tỷ. Bài viết này giới thiệu với các em cách giải dạng toán này thông qua một số bài toán. Để bắt đầu, trước tiên chúng ta nhắc lại một số tính chất quen thuộc:

1. Với $a \in \mathbb{N}$ thì $\sqrt{a}$ là số nguyên $\Leftrightarrow a$ là bình phương của một số tự nhiên.
2. Tổng, hiệu của một số hữu tỉ và một số vô tỉ là một số vô tỉ.
3. Tích, thương của một số hữu tỉ (khác $0$) và một số vô tỉ là một số vô tỉ.
4. Với $a$ là số hữu tỉ, $b$ là số vô tỉ thì $ab$ là số hữu tỉ $\Leftrightarrow a = 0$.
5. Tổng, hiệu, tích, thương của hai số vô tỉ có thể là số hữu tỉ.
6. Cho phương trình bậc hai ẩn $x$: $ax^2 + bx + c = 0$ ($a, b, c \in \mathbb{Z}, a \ne 0$). Phương trình có nghiệm hữu tỉ khi $\Delta$ là số chính phương.

## Dạng 1. Chứng minh một số là số hữu tỉ hoặc là số vô tỉ

**Bài 1.1.** *Chứng minh số $\sqrt{2} + \sqrt{3} + \sqrt{5}$ là số vô tỉ.*

**Lời giải.** Giả sử $\sqrt{2} + \sqrt{3} + \sqrt{5} = a > 0$, $a$ là số hữu tỉ. Suy ra $\sqrt{2} + \sqrt{3} = a - \sqrt{5}$
$$\Rightarrow 5 + 2\sqrt{6} = a^2 + 5 - 2a\sqrt{5} \Rightarrow \sqrt{6} + a\sqrt{5} = \frac{a^2}{2} \Rightarrow 6 + 5a^2 + 2a\sqrt{30} = \frac{a^4}{4}$$
$$\Rightarrow \sqrt{30} = \frac{\dfrac{a^4}{4} - 5a^2 - 6}{2a} \quad (\text{vì } a > 0).$$
Với $a$ là số hữu tỉ, suy ra $\dfrac{\frac{a^4}{4} - 5a^2 - 6}{2a}$ là số hữu tỉ. Suy ra $\sqrt{30}$ là số hữu tỉ, vô lí. Vậy $\sqrt{2} + \sqrt{3} + \sqrt{5}$ là số vô tỉ.

**Bài 1.2.** *Cho $A = a\sqrt{a} + \sqrt{ab}$, $B = b\sqrt{b} + \sqrt{ab}$ với $a > 0, b > 0$. Chứng tỏ rằng nếu $\sqrt{a} + \sqrt{b}$ và $\sqrt{ab}$ là các số hữu tỉ thì $A + B$ và $AB$ cũng là số hữu tỉ.*

**Lời giải.** Đặt $\sqrt{a} + \sqrt{b} = p$; $\sqrt{ab} = q$ với $p, q$ là số hữu tỷ. Khi đó:
$$A + B = a\sqrt{a} + \sqrt{ab} + b\sqrt{b} + \sqrt{ab} = (\sqrt{a} + \sqrt{b})^3 - 3\sqrt{ab}(\sqrt{a} + \sqrt{b}) + 2\sqrt{ab} = p^3 - 3pq + 2q$$
là số hữu tỷ.
$$AB = (a\sqrt{a} + \sqrt{ab})(b\sqrt{b} + \sqrt{ab}) = \sqrt{ab}(a + \sqrt{b})(b + \sqrt{a}) = \sqrt{ab}(ab + a\sqrt{a} + b\sqrt{b} + \sqrt{ab})$$
$$= \sqrt{ab}\left[ab + \sqrt{ab} + (\sqrt{a} + \sqrt{b})^3 - 3\sqrt{ab}(\sqrt{a} + \sqrt{b})\right] = q(q^2 + q + p^3 - 3pq)$$
là số hữu tỷ. Vậy $A + B$ và $AB$ là số hữu tỷ.

**Bài 1.3.** *Cho $2$ số hữu tỉ $a, b$ thỏa mãn đẳng thức $a^3 b + ab^3 + 2a^2 b^2 + 2a + 2b + 1 = 0$. Chứng minh rằng $\sqrt{1 - ab}$ là một số hữu tỉ.*

**Lời giải.** Ta có:
$$a^3 b + ab^3 + 2a^2 b^2 + 2a + 2b + 1 = 0 \Leftrightarrow ab(a^2 + 2ab + b^2) + 2(a + b) + 1 = 0$$
$$\Leftrightarrow ab(a + b)^2 + 2(a + b) + 1 = 0 \Leftrightarrow (ab - 1)(a + b)^2 + (a + b + 1)^2 = 0 \quad (1).$$
Nếu $a + b = 0$, thay vào (1) không xảy ra. Suy ra $a + b \ne 0$. Do đó $1 - ab = \left(\dfrac{a + b + 1}{a + b}\right)^2$. Suy ra $\sqrt{1 - ab} = \left|\dfrac{a + b + 1}{a + b}\right|$. Vậy $\sqrt{1 - ab}$ là một số hữu tỉ.

**Bài 1.4.** *Có tồn tại các số hữu tỉ dương $a, b$ hay không nếu:*
a) $\sqrt{a} + \sqrt{b} = \sqrt{2}$; b) $\sqrt{a} + \sqrt{b} = \sqrt{\sqrt{2} }$.

**Lời giải.**
a) Có tồn tại, chẳng hạn với $a = b = \dfrac{1}{2}$ ta có $\sqrt{a} + \sqrt{b} = \sqrt{\dfrac{1}{2} } + \sqrt{\dfrac{1}{2} } = \dfrac{2}{\sqrt{2} } = \sqrt{2}$.
b) Giả sử tồn tại các số hữu tỉ dương $a, b$ mà $\sqrt{a} + \sqrt{b} = \sqrt{\sqrt{2} }$ $(*)$. Khi đó:
$$(*) \Leftrightarrow a + b + 2\sqrt{ab} = \sqrt{2} \Leftrightarrow 2\sqrt{ab} = \sqrt{2} - (a + b) \Rightarrow 4ab = 2 + (a + b)^2 - 2(a + b)\sqrt{2}$$
$$\Rightarrow 2(a + b)\sqrt{2} = 2 + (a + b)^2 - 4ab \Rightarrow 2(a + b)\sqrt{2} = 2 + (a - b)^2 \quad (**).$$
Với $a, b$ là số hữu tỉ dương, thì $2(a + b)$ là số hữu tỉ, $2(a + b)\sqrt{2}$ là số vô tỉ, mà $2 + (a - b)^2$ là số hữu tỉ, do đó $(**)$ không xảy ra. Vậy không tồn tại các số hữu tỉ dương $a, b$.

**Bài 1.5.** *Cho $n$ là một số tự nhiên và số thực $B$ thỏa mãn $B^3 = \overline{\underbrace{111\ldots 1}_{n\text{ số }1} 0 \underbrace{777\ldots 7}_{n\text{ số }7} 8 \underbrace{111\ldots 1}_{n+1\text{ số }1} }$. Chứng minh rằng $B$ là số vô tỉ.*

**Lời giải.** Ta có:
$$9B^3 = 9 \cdot \overline{\underbrace{111\ldots 1}_{n\text{ số }1} 0 \underbrace{777\ldots 7}_{n\text{ số }7} 8 \underbrace{111\ldots 1}_{n+1\text{ số }1} } = (10^{n+1} - 1)^3 = (\underbrace{999\ldots 9}_{n+1\text{ số }9})^3$$
$$\Rightarrow \sqrt[3]{9} B = \overline{\underbrace{999\ldots 9}_{n+1\text{ số }9} } \Rightarrow B = \sqrt[3]{3} \cdot \overline{\underbrace{333\ldots 3}_{n+1\text{ số }3} },$$
mà $\sqrt[3]{3}$ là số vô tỉ nên $B$ là số vô tỉ.

**Bài 1.6.** *Chứng minh rằng với mọi số $n$ nguyên dương thì giá trị của biểu thức*
$$P = \sqrt{\frac{(1^4 + 4)(2^4 + 4)(3^4 + 4)\cdots(n^4 + 4)}{2} }$$
*luôn là số vô tỉ.*

**Lời giải.**

*Cách 1.* Với $n = 1$ thì $P = \sqrt{\dfrac{5}{2} }$ là số vô tỉ. Với $n > 1$, đặt $A = (1^4 + 4)(2^4 + 4)(3^4 + 4)\cdots(n^4 + 4)$. Ta có $A$ là số chẵn, nên $\dfrac{A}{2}$ là số nguyên dương. Ta chứng minh $\dfrac{A}{2}$ không là số chính phương.

Với số $k \in \mathbb{Z}^+$: Nếu $k$ lẻ thì $k^4 + 4$ là số lẻ. Nếu $k$ chẵn, đặt $k = 2t, t \in \mathbb{Z}^+$ thì $k^4 + 4 = (2t)^4 + 4 = 2^2(4t^4 + 1)$, trong đó $4t^4 + 1$ là số lẻ. Do đó số mũ của $2$ trong phân tích ra thừa số nguyên tố của $A$ luôn là số chẵn. Vì vậy số mũ của $2$ trong phân tích ra thừa số nguyên tố của $\dfrac{A}{2}$ luôn là số lẻ và không thể là số chính phương. Vậy biểu thức $P$ luôn là số vô tỉ.

*Cách 2.* Ta có $k^4 + 4 = (k^2 + 2 - 2k)(k^2 + 2 + 2k) = \left[(k - 1)^2 + 1\right]\left[(k + 1)^2 + 1\right], k \in \mathbb{Z}^+$. Do đó:
$$\frac{A}{2} = (2^2 + 1)^2(3^2 + 1)^2(4^2 + 1)^2\cdots\left[(n - 1)^2 + 1\right]^2 \left[n^2 + 1\right]\left[(n + 1)^2 + 1\right].$$
Xét $B = \left[n^2 + 1\right]\left[(n + 1)^2 + 1\right] = (n^2 + n + 1)^2 + 1$. Ta có $(n^2 + n + 1)^2 < B < (n^2 + n + 2)^2$, do đó $B$ không là số chính phương. Vậy $\dfrac{A}{2} \in \mathbb{Z}^+$ không là số chính phương, nên $P$ luôn là số vô tỉ.

**Bài 1.7.** *Cho $x, y, z, \sqrt{x} + \sqrt{y} + \sqrt{z}$ là các số hữu tỉ. Chứng minh rằng các số $\sqrt{x}, \sqrt{y}, \sqrt{z}$ cũng là số hữu tỉ.*

**Lời giải.**

*Cách 1.* Ta có $x, y, z \ge 0$. Từ $\sqrt{x} + \sqrt{y} + \sqrt{z} \in \mathbb{Q}$ suy ra $\sqrt{xy} + \sqrt{yz} + \sqrt{xz} \in \mathbb{Q} \Rightarrow \sqrt{xy} + \sqrt{yz} + \sqrt{xz} + x \in \mathbb{Q} \Leftrightarrow (\sqrt{x} + \sqrt{y})(\sqrt{x} + \sqrt{z}) \in \mathbb{Q}$ (1). Tương tự $(\sqrt{x} + \sqrt{y})(\sqrt{y} + \sqrt{z}) \in \mathbb{Q}$ (2) và $(\sqrt{x} + \sqrt{z})(\sqrt{y} + \sqrt{z}) \in \mathbb{Q}$ (3).

Từ (1), (2), (3) suy ra $(\sqrt{x} + \sqrt{y})^2 \in \mathbb{Q}$.
- Nếu $\sqrt{x} + \sqrt{y} + \sqrt{z} = 0 \Rightarrow \sqrt{x} = \sqrt{y} = \sqrt{z} = 0 \in \mathbb{Q}$.
- Nếu $\sqrt{x} + \sqrt{y} + \sqrt{z} \ne 0$, ta có $\dfrac{(\sqrt{x} + \sqrt{y})^2 - z}{\sqrt{x} + \sqrt{y} + \sqrt{z} } = \sqrt{x} + \sqrt{y} - \sqrt{z} \in \mathbb{Q}$. Mà $\sqrt{x} + \sqrt{y} + \sqrt{z} \in \mathbb{Q} \Rightarrow 2\sqrt{z} \in \mathbb{Q} \Rightarrow \sqrt{z} \in \mathbb{Q}$. Tương tự $\sqrt{x} \in \mathbb{Q}, \sqrt{y} \in \mathbb{Q}$.

*Cách 2.* 1) Nếu $x, y \in \mathbb{Q}_{\ge 0}$ và $\sqrt{x} + \sqrt{y} \in \mathbb{Q}$ thì $\sqrt{x}, \sqrt{y} \in \mathbb{Q}$ (do $\sqrt{x} - \sqrt{y} = \dfrac{x - y}{\sqrt{x} + \sqrt{y} } \in \mathbb{Q}$).
2) Đặt $a = \sqrt{x} + \sqrt{y} + \sqrt{z} \in \mathbb{Q}$. Từ $a - \sqrt{x} = \sqrt{y} + \sqrt{z}$ bình phương hai vế được $\sqrt{yz} + a\sqrt{x} \in \mathbb{Q}$. Áp dụng 1) suy ra $\sqrt{x} \in \mathbb{Q}$, tương tự $\sqrt{y}, \sqrt{z} \in \mathbb{Q}$.

**Bài 1.8.** *Tìm các bộ ba số nguyên $(a, b, c)$ thỏa mãn $a, b, c$ là độ dài ba cạnh của một tam giác và $\sqrt{\dfrac{19}{a + b - c} } + \sqrt{\dfrac{5}{b + c - a} } + \sqrt{\dfrac{79}{c + a - b} }$ là số tự nhiên lẻ khác $1$.*

**Lời giải.** Từ kết quả bài toán 1.7, ta có $\sqrt{\dfrac{19}{a + b - c} }; \sqrt{\dfrac{5}{b + c - a} }; \sqrt{\dfrac{79}{c + a - b} } \in \mathbb{Q}$.

Giả sử $\sqrt{\dfrac{19}{a + b - c} } = \dfrac{m}{n}$ ($m, n \in \mathbb{N}^*, (m, n) = 1$). Suy ra $19n^2 = (a + b - c)m^2 \Rightarrow 19 \ \vdots\ m^2 \Rightarrow m = 1$.

Vậy $\sqrt{\dfrac{19}{a + b - c} } = \dfrac{1}{n}$, tương tự $\sqrt{\dfrac{5}{b + c - a} } = \dfrac{1}{p}$, $\sqrt{\dfrac{79}{c + a - b} } = \dfrac{1}{q}$ ($n, p, q \in \mathbb{N}^*$). Do đó $F = \dfrac{1}{n} + \dfrac{1}{p} + \dfrac{1}{q} \le 3$. Vì $F$ là số tự nhiên lẻ khác $1$ nên $n = p = q = 1 \Rightarrow a + b - c = 19, b + c - a = 5, c + a - b = 79 \Rightarrow (a, b, c) = (49; 12; 42)$.

## Dạng 2. Vận dụng quan hệ giữa số hữu tỉ và số vô tỉ để tìm các số

**Bài 2.1.** *Tìm $x \in \mathbb{Q}$ để số $m = \sqrt{x^2 + 19x + 93}$ là số hữu tỉ.*

**Lời giải.** Với $x \in \mathbb{Q}$ khi đó $m - x \in \mathbb{Q}$. Giả sử $\sqrt{x^2 + 19x + 93} - x = y \in \mathbb{Q}$. Suy ra $x^2 + 19x + 93 = x^2 + 2xy + y^2 \Leftrightarrow x(19 - 2y) = y^2 - 93$.

Nếu $19 - 2y = 0 \Leftrightarrow y = \dfrac{19}{2}$ thì $y^2 = 93$ (vô lí). Do đó $y \ne \dfrac{19}{2}$, suy ra $x = \dfrac{y^2 - 93}{19 - 2y}$. Thử lại ta có $m = \dfrac{y^2 - 19y + 93}{|19 - 2y|} \in \mathbb{Q}$ với mọi $y \in \mathbb{Q}, y \ne \dfrac{19}{2}$. Vậy $x = \dfrac{y^2 - 93}{19 - 2y}, y \in \mathbb{Q}, y \ne \dfrac{19}{2}$.

**Bài 2.2.** *Tìm ba số $x, y, z$ nguyên dương thỏa mãn $2016(x - y\sqrt{2001}) = 2015(y - z\sqrt{2001})$ và $x^2 + y^2 + z^2$ là số nguyên tố.*

**Lời giải.** Ta có $\sqrt{2001}(2016y - 2015z) = 2016x - 2015y$. Do $\sqrt{2001}$ vô tỉ nên $2016x = 2015y$ và $2016y = 2015z$, suy ra $xz = y^2$.

Khi đó $x^2 + y^2 + z^2 = (x + z)^2 - 2xz + y^2 = (x + z)^2 - y^2 = (x + y + z)(x - y + z)$. Vì $x^2 + y^2 + z^2$ là số nguyên tố và $x + y + z > 1$ nên $x - y + z = 1 \Rightarrow x^2 + y^2 + z^2 = x + y + z \Rightarrow x = y = z = 1$. Thử lại không thỏa mãn. Vậy không có bộ số $x, y, z$ thỏa mãn.

**Bài 2.3.** *Tìm ba số $x, y, z$ nguyên dương thỏa mãn $\dfrac{x - y\sqrt{2021} }{y - z\sqrt{2021} }$ là số hữu tỉ và $x^2 + y^2 + z^2$ là số nguyên tố.*

**Lời giải.** Đặt $\dfrac{x - y\sqrt{2021} }{y - z\sqrt{2021} } = \dfrac{m}{n}$ ($m, n \in \mathbb{Z}, n > 0, (m, n) = 1$). Suy ra $nx - my = (ny - mz)\sqrt{2021}$, suy ra $nx = my$ và $ny = mz \Rightarrow xz = y^2$. Tương tự Bài 2.2 suy ra $x = y = z = 1$. Thử lại thỏa mãn. Vậy $x = y = z = 1$.

**Bài 2.4.** *Tìm các số hữu tỉ $a, b$ thỏa mãn $\dfrac{3}{a + b\sqrt{3} } - \dfrac{2}{a - b\sqrt{3} } = 7 - 20\sqrt{3}$.*

**Lời giải.** Điều kiện $a \ne \pm\sqrt{3}b$. Quy đồng ta có:
$$\frac{a - 5b\sqrt{3} }{a^2 - 3b^2} = 7 - 20\sqrt{3} \Leftrightarrow 5\sqrt{3}(4a^2 - 12b^2 - b) = 7a^2 - 21b^2 - a.$$
Do $a, b \in \mathbb{Q}$ và $\sqrt{3}$ vô tỉ nên $\begin{cases} 4(a^2 - 3b^2) = b \\ 7(a^2 - 3b^2) = a \end{cases} \Rightarrow b = \dfrac{4}{7}a$. Thay lại được $\dfrac{a}{7}\left(\dfrac{a}{7} - 1\right) = 0 \Rightarrow a = 7, b = 4$ (loại $a = b = 0$). Vậy $a = 7, b = 4$.

**Bài 2.5.** *Tìm các số hữu tỉ $x, y$ thỏa mãn $\sqrt{2\sqrt{3} - 3} = \sqrt{x\sqrt{3} } - \sqrt{y\sqrt{3} }$ (1).*

**Lời giải.** Điều kiện $x > y \ge 0$. Bình phương hai vế: $2\sqrt{3} - 3 = x\sqrt{3} + y\sqrt{3} - 2\sqrt{3xy} \Leftrightarrow (x + y - 2)\sqrt{3} = 2\sqrt{3xy} - 3$ (2).

Bình phương tiếp suy ra $\sqrt{3xy} = \dfrac{-(x + y - 2)^2 + 4xy + 3}{4} \in \mathbb{Q}$. Do đó từ (2) nếu $x + y - 2 \ne 0$ thì $\sqrt{3} \in \mathbb{Q}$ (vô lí). Vậy $x + y = 2$ và $2\sqrt{3xy} = 3 \Leftrightarrow xy = \dfrac{3}{4}$. Do $x > y \ge 0$ nên $x = \dfrac{3}{2}, y = \dfrac{1}{2}$.

**Bài 2.6.** *Tìm các số thực $a$ sao cho $a + \sqrt{2009}$ và $\dfrac{16}{a} - \sqrt{2009}$ đều là số nguyên.*

**Lời giải.** Đặt $x = a + \sqrt{2009}$, $y = \dfrac{16}{a} - \sqrt{2009}$ ($x, y \in \mathbb{Z}$). Thay $a = x - \sqrt{2009}$ vào $y$ ta được $(y - x)\sqrt{2009} = xy - 2025$. Do $\sqrt{2009}$ vô tỉ nên $x = y$ và $xy = 2025 \Rightarrow x = y = \pm 45 \Rightarrow a = \pm 45 - \sqrt{2009}$.

## Dạng 3. Vận dụng quan hệ giữa số hữu tỉ và vô tỉ để giải phương trình

**Bài 3.1.** *Cho $a, b, c, m, n$ là các số hữu tỉ và $a \ne 0$. Chứng minh rằng nếu $x = m + n\sqrt{2}$ là nghiệm của phương trình $ax^2 + bx + c = 0$ (1) thì $x = m - n\sqrt{2}$ cũng là nghiệm của phương trình đó.*

**Lời giải.** Thay $x = m + n\sqrt{2}$ vào (1): $(am^2 + 2an^2 + bm + c) + (2amn + bn)\sqrt{2} = 0$. Do các hệ số hữu tỉ nên $am^2 + 2an^2 + bm + c = 0$ và $2amn + bn = 0$. Suy ra $a(m - n\sqrt{2})^2 + b(m - n\sqrt{2}) + c = 0$, đpcm.

**Bài 3.2.** *Cho phương trình $ax^2 + bx + c = 0$ có các hệ số $a, b, c$ là các số nguyên lẻ. Chứng minh nếu phương trình có nghiệm thì các nghiệm đó không thể là số hữu tỉ.*

**Lời giải.** Số chính phương lẻ chia $8$ dư $1$. Do $b$ lẻ nên $b^2 = 8k + 1$; $a, c$ lẻ nên $ac = 2t - 1$. Khi đó $\Delta = b^2 - 4ac = 8(k - t) + 5$, chia $8$ dư $5$ nên $\Delta$ không là số chính phương. Suy ra phương trình không có nghiệm hữu tỉ.

**Bài 3.3.** *Tìm $a, b \in \mathbb{Q}$, biết $x = 1 + \sqrt{2}$ là nghiệm của phương trình $x^5 + ax^3 + bx^2 + 5x + 2 = 0$. Khi đó hãy tìm các nghiệm còn lại.*

**Lời giải.** Ta có $(1 + \sqrt{2})^2 = 3 + 2\sqrt{2}$; $(1 + \sqrt{2})^3 = 7 + 5\sqrt{2}$; $(1 + \sqrt{2})^5 = 41 + 29\sqrt{2}$. Thay vào phương trình được $(5a + 2b + 34)\sqrt{2} = -7a - 3b - 48$, suy ra $\begin{cases} 5a + 2b = -34 \\ 7a + 3b = -48 \end{cases} \Leftrightarrow \begin{cases} a = -6 \\ b = -2 \end{cases}$.

Phương trình trở thành $x^5 - 6x^3 - 2x^2 + 5x + 2 = 0 \Leftrightarrow (x^2 - 1)(x + 2)(x^2 - 2x - 1) = 0$. Tập nghiệm $S = \{\pm 1; -2; 1 \pm \sqrt{2}\}$.

**Bài 3.4.** *Tìm nghiệm nguyên của phương trình:*
a) $\sqrt{x} + \sqrt{y} = \sqrt{1980}$ (1).
b) $13\sqrt{x} - 7\sqrt{y} = \sqrt{2000}$ (2).

**Lời giải.**
a) ĐK: $0 \le x, y \le 1980$. $(1) \Leftrightarrow y = 1980 + x - 12\sqrt{55x}$. Do $x, y \in \mathbb{Z}$ nên $\sqrt{55x} \in \mathbb{N} \Rightarrow x = 55a^2$, tương tự $y = 55b^2$ ($a, b \in \mathbb{N}$). Thay vào (1): $a + b = 6$.

| $a$ | $b$ | $x = 55a^2$ | $y = 55b^2$ |
|---|---|---|---|
| $0$ | $6$ | $0$ | $1980$ |
| $1$ | $5$ | $55$ | $1375$ |
| $2$ | $4$ | $220$ | $880$ |
| $3$ | $3$ | $495$ | $495$ |

Các nghiệm nguyên $(x, y)$ là: $(1980; 0), (0; 1980), (55; 1375), (1375; 55), (220; 880), (880; 220), (495; 495)$.

b) ĐK: $x, y \ge 0$. $(2) \Leftrightarrow 169x = 49y + 2000 + 280\sqrt{5y} \Rightarrow y = 5b^2, x = 5a^2$ ($a, b \in \mathbb{N}$). Thay vào: $13a - 7b = 20 \Rightarrow b = 13t - 1, a = 7t + 1$ ($t \in \mathbb{N}^*$). Nghiệm: $\begin{cases} x = 5(7t + 1)^2 \\ y = 5(13t - 1)^2 \end{cases}, t \in \mathbb{N}^*$.

**Bài 3.5.** *Tìm nghiệm nguyên của phương trình $\sqrt{x + \sqrt{x + \sqrt{x + \sqrt{x} } } } = y$.*

**Lời giải.** ĐK: $x \ge 0, y \ge 0$. Bình phương liên tiếp ta thu được $x + \sqrt{x} = m^2$ ($m \in \mathbb{N}$). Do đó $\sqrt{x} \in \mathbb{N}$ và $\sqrt{x}(\sqrt{x} + 1) = m^2 \Rightarrow \sqrt{x} = 0 \Rightarrow x = 0, y = 0$. Nghiệm $(x, y) = (0; 0)$.

**Bài 3.6.** *Tìm nghiệm nguyên dương của phương trình $y = \sqrt[3]{2 + \sqrt{x} } + \sqrt[3]{2 - \sqrt{x} }$ (1).*

**Lời giải.** Lập phương hai vế: $y^3 = 4 + 3\sqrt[3]{4 - x}\cdot y \Leftrightarrow y(y^2 - 3\sqrt[3]{4 - x}) = 4$ $(*)$. Suy ra $3\sqrt[3]{4 - x} \in \mathbb{Z}$ và $y$ là ước dương của $4$, nên $y \in \{1, 2, 4\}$.

| $y$ | $1$ | $2$ | $4$ |
|---|---|---|---|
| $y^2 - 3\sqrt[3]{4 - x}$ | $4$ | $2$ | $1$ |
| $3\sqrt[3]{4 - x}$ | $-3$ | $2$ | $15$ |
| $\sqrt[3]{4 - x}$ | $-1$ | loại | $5$ |
| $4 - x$ | $-1$ | | $125$ |
| $x$ | $5$ | | $-121$, loại |

Thử lại $(x, y) = (5; 1)$ thỏa mãn.

**Bài 3.7.** *Tìm nghiệm nguyên dương của phương trình $\sqrt{x + y} + 2 = \sqrt{x} + \sqrt{y}$ (1).*

**Lời giải.** Bình phương hai vế: $2\sqrt{x + y} + 2 = \sqrt{xy}$ (2) $\Leftrightarrow 4(x + y) + 8\sqrt{x + y} + 4 = xy$. Suy ra $\sqrt{x + y} \in \mathbb{N}^*$, nên $\sqrt{xy} \in \mathbb{N}^*$ và chẵn. Đặt $\sqrt{xy} = 2a$ ($a \in \mathbb{N}^*$), suy ra $xy = 4a^2, x + y = (a - 1)^2$.

Theo định lí Viète, $x, y$ là nghiệm của $t^2 - (a - 1)^2 t + 4a^2 = 0$ có $\Delta = (a + 1)^2(a^2 - 6a + 1)$. Để $\Delta$ chính phương với $a \ge 2$: $a^2 - 6a + 1 = b^2 \Leftrightarrow (a + b - 3)(a - b - 3) = 8 \Rightarrow a = 6, b = 1$. Khi đó $t_1 = 9, t_2 = 16$. Nghiệm $(x, y) \in \{(9; 16), (16; 9)\}$.

**Bài 3.8.** *Tìm nghiệm nguyên của phương trình $(\sqrt{x} - \sqrt{y})^4 = 3361 - \sqrt{11296320}$ (1).*

**Lời giải.** ĐK: $x, y \ge 0$. $(1) \Leftrightarrow (x + y)^2 + 4xy - 3361 = 4(x + y)\sqrt{xy} - 328\sqrt{105}$. Do $\sqrt{105}$ vô tỉ nên $\sqrt{xy}$ vô tỉ, suy ra $\begin{cases} (x + y)^2 + 4xy = 3361 \\ (x + y)^2 \cdot 4xy = 2824080 \end{cases}$.

Đặt $a = (x + y)^2, b = 4xy$ giải được $(a, b) = (1681, 1680)$ (loại $(1680, 1681)$), suy ra $x + y = 41, xy = 420 \Rightarrow (x, y) \in \{(21; 20), (20; 21)\}$.

**Bài 3.9.** *Tìm nghiệm nguyên của các phương trình:*
a) $\dfrac{11x}{5} - \sqrt{2x + 1} = 3y - \sqrt{4y - 1} + 2$.
b) $\dfrac{5x}{3} - y = \sqrt{3x + 2} - \sqrt{2y - 1} - 1$.

**Lời giải.**
a) ĐK: $x \ge 0, y \ge 1$. Vì $4y - 1$ không thể là số chính phương nên $\sqrt{4y - 1}$ vô tỉ. Đặt $\dfrac{11x}{5} - 3y - 2 = q \in \mathbb{Q}$, ta có $\sqrt{2x + 1} - \sqrt{4y - 1} = q \Rightarrow 2q\sqrt{4y - 1} = 2x - q^2 - 4y + 2 \Rightarrow q = 0$. Giải hệ $\begin{cases} x - 2y = -1 \\ 11x - 15y = 10 \end{cases}$ được $(x, y) = (5; 3)$.

b) ĐK: $x \ge 0, y \ge 1$. Tương tự $\sqrt{3x + 2}$ vô tỉ, đặt $\dfrac{5x}{3} - y + 1 = q \in \mathbb{Q}$ suy ra $q = 0$. Giải hệ $\begin{cases} 3x - 2y = -3 \\ 5x - 3y = -3 \end{cases}$ được $(x, y) = (3; 6)$.

**Bài 3.10.** *Tìm nghiệm nguyên của mỗi phương trình:*
a) $y = \sqrt{6x + \sqrt{5x + \sqrt{4x + \sqrt{x} } } }$.
b) $y = 2 + \sqrt{x + \dfrac{1}{2} + \sqrt{x + \dfrac{1}{4} } }$.

**Lời giải.**
a) ĐK: $x, y \ge 0$. Bình phương liên tiếp dẫn đến $4x + \sqrt{x} = m^2$ ($m \in \mathbb{N}$). Đặt $\sqrt{x} = a \in \mathbb{N}$, ta có $4a^2 + a - m^2 = 0$, có $\Delta = 1 + 4m^2 = n^2 \Leftrightarrow (n + 2m)(n - 2m) = 1 \Rightarrow n = 1, m = 0 \Rightarrow a = 0, x = y = 0$. Nghiệm $(0, 0)$.

b) ĐK: $x, y \ge 0$. Biến đổi $y = 2 + \sqrt{\left(\sqrt{x + \dfrac{1}{4} } + \dfrac{1}{2}\right)^2} = 2 + \sqrt{x + \dfrac{1}{4} } + \dfrac{1}{2} \Leftrightarrow y - \dfrac{5}{2} = \sqrt{x + \dfrac{1}{4} } \Leftrightarrow y^2 - 5y - (x - 6) = 0$ ($y \ge 3$). Để phương trình có nghiệm nguyên thì $\Delta = 4x + 1 = (2t + 1)^2 \Leftrightarrow x = t(t + 1), y = t + 3$ ($t \in \mathbb{N}$).

## Một số bài toán tương tự

1. Cho hai thùng $A$ và $B$ đựng nước với dung tích lớn tùy ý và hai gáo múc nước với dung tích lần lượt là $\sqrt{2}$ lít và $2 - \sqrt{2}$ lít. Hỏi có thể dùng hai gáo đó để chuyển $1$ lít nước từ thùng này sang thùng kia được hay không? Vì sao?
2. Cho $x, y$ là các số hữu tỉ thỏa mãn $x^2 + y^2 + \left(\dfrac{xy + 1}{x + y}\right)^2 = 2$. Chứng minh rằng $\sqrt{1 + xy}$ là một số hữu tỉ.
3. Tìm các số nguyên dương $a, b, c$ thỏa mãn $\dfrac{a - b\sqrt{5} }{b - c\sqrt{5} }$ là số hữu tỉ và $a^2 + b^2 + c^2$ là số nguyên tố.
4. Cho bát giác lồi có các góc bằng nhau, độ dài các cạnh là những số nguyên dương. Chứng minh rằng các cạnh đối của bát giác bằng nhau.
5. Chứng minh rằng số $99999 + 111111\sqrt{3}$ không thể biểu diễn được dưới dạng $(a + b\sqrt{3})^2$ với $a, b \in \mathbb{Z}$.
6. Tìm các hệ số $a, b$ của phương trình $x^2 + ax + b = 0$, biết $a, b$ là các số hữu tỷ và phương trình có một nghiệm là $\dfrac{\sqrt{2} - \sqrt{3} }{\sqrt{2} + \sqrt{3} }$.
7. Phương trình sau có bao nhiêu nghiệm nguyên: $\sqrt{x} + \sqrt{y} = 2000$.
8. Tìm $x, y$ là các số nguyên thỏa mãn $1 + \sqrt{x + y + 3} = \sqrt{x} + \sqrt{y}$.
9. Tìm đa thức $f(x)$ và $g(x)$ với các hệ số nguyên sao cho $\dfrac{f(\sqrt{2} + \sqrt{7})}{g(\sqrt{2} + \sqrt{7})} = \sqrt{2}$.
