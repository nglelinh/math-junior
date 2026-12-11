---
layout: thtt_article
title: "Giải phương trình nghiệm nguyên nhờ sử dụng tính chất số nguyên tố"
slug: "02-giai-phuong-trinh-nghiem-nguyen-nho-su-dung-tinh-chat-so-nguyen-to"
section: "Dành cho Trung học cơ sở"
author: "Hoàng Hân (GV THCS Lương Trung, Bá Thước, Thanh Hóa)"
issue: 309
month: "03"
year: 2003
magazine_pages: "1–2"
pages: "1–2"
lang: vi
permalink: /thtt/309/02-giai-phuong-trinh-nghiem-nguyen-nho-su-dung-tinh-chat-so-nguyen-to/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/309/photos/banner-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho các bạn Trung học cơ sở">
</figure>

Trong nhiều trường hợp khi giải phương trình nghiệm nguyên dẫn đến việc xét các ước số nguyên tố của số dạng $n = a^{2^t} + b^{2^t}$.

Xin nêu ra một số tính chất của ước số nguyên tố của số $n$ để sử dụng vào giải phương trình.

**Mệnh đề 1.** *Nếu số nguyên tố $p = 2^t k + 1$ với các số nguyên dương $t, k$ và $k$ lẻ, là ước số của số $n = a^{2^t} + b^{2^t}$ thì $p$ là ước số chung của $a$ và $b$.*

**Chứng minh.** Giả sử $p$ không là ước số của số $a$ thì $p$ cũng không là ước số của số $b \implies (a, p) = (b, p) = 1$. Theo ĐL nhỏ Phecma thì $a^{p-1} \equiv 1 \pmod{p}$ hay $a^{2^t k} \equiv 1 \pmod{p}$. Tương tự $b^{2^t k} \equiv 1 \pmod{p}$ suy ra:
$$a^{2^t k} + b^{2^t k} \equiv 2 \pmod{p}. \qquad (*)$$

Mặt khác sử dụng hằng đẳng thức đáng nhớ ta có:
$$\left(a^{2^t}\right)^k + \left(b^{2^t}\right)^k = \left(a^{2^t} + b^{2^t}\right) \cdot M = n \cdot M$$
trong đó $k$ lẻ và $M$ là số nguyên.

Theo giả thiết $n \;\vdots\; p \implies \left(a^{2^t k} + b^{2^t k}\right) \;\vdots\; p$, mâu thuẫn với $(*)$. Tương tự $p$ không là ước số của $b$ thì $p$ không là ước số của $a$ cũng dẫn đến mâu thuẫn. Vậy số nguyên tố $p$ phải là ước số chung của số $a$ và số $b$.

**Mệnh đề 2.** *Giả sử $a$ và $b$ nguyên tố cùng nhau thì mọi ước số nguyên tố lẻ của $a^2 + b^2$ chỉ có dạng $4m + 1$ (mà không có dạng $4m + 3$) trong đó $m$ là số nguyên dương.*

**Chứng minh.** Xét ước số nguyên tố $p = 4m + 3 = 2(2m + 1) + 1$. Theo MĐ 1 nếu $p$ là ước số nguyên tố của $n = a^2 + b^2$ thì $p$ là ước số chung của $a$ và $b \implies p = 1$, mâu thuẫn. Vì $p$ lẻ nên $p$ chỉ có dạng $p = 4m + 1$.

Ta thử vận dụng các tính chất trên vào giải một số phương trình nghiệm nguyên dưới đây.

**Bài 1.** *Giải phương trình nghiệm nguyên*
$$x^2 - y^3 = 7. \qquad (1)$$

**Lời giải.**
$$\text{PT } (1) \iff x^2 + 1 = y^3 + 2^3 \iff x^2 + 1 = (y + 2)(y^2 - 2y + 4). \qquad (2)$$

Nếu $y$ chẵn thì vế phải của $(2)$ chia hết cho $4 \implies x$ lẻ, $x = 2t + 1 \implies x^2 + 1 = 4t^2 + 4t + 2$ không chia hết cho $4$. Mâu thuẫn.

Vậy $y$ là số lẻ, $y = 2k + 1 \implies y^2 - 2y + 4 = 4k^2 + 3$ nên nó phải có ước số nguyên tố lẻ dạng $4m + 3$ (vì tích các số dạng $4m + 1$ lại có dạng $4k + 1$). Suy ra $x^2 + 1$ có ước số nguyên tố dạng $p = 4m + 3$, trái với MĐ 2. Vậy PT $(1)$ không có nghiệm nguyên.

**Bài 2.** *Tìm tất cả các cặp số nguyên dương $(x, y)$ sao cho $\dfrac{x^2 + y^2}{x - y}$ là số nguyên dương và là ước số của $1995$.*

**Lời giải.** Giả sử $\dfrac{x^2 + y^2}{x - y} = k$ nguyên dương và $k$ là ước số của $1995 = 5 \cdot 3 \cdot 7 \cdot 19 = 5n$ với $n = 3 \cdot 7 \cdot 19$. Các số nguyên tố $3, 7, 19$ đều có dạng $2(2m + 1) + 1 = 4m + 3$.

Gọi ước chung lớn nhất của $x, y$ là $d = (x, y)$ thì $x = du, y = dv$ với $(u, v) = 1$. Theo giả thiết:
$$x^2 + y^2 = k(x - y) \iff d(u^2 + v^2) = k(u - v). \qquad (1)$$

Xét 2 trường hợp:

1) $k$ là ước số của $n \implies k$ có ƯS nguyên tố dạng $4m + 3$.

Áp dụng MĐ 2 vào $(1)$ thì $u^2 + v^2$ không chứa các ước số nguyên tố của $k$ nên $k$ là ước số của $d \implies d = k \cdot t$. Từ $(1)$ có $t(u^2 + v^2) = u - v$, do đó $u^2 < u^2 + v^2 \le u - v < u \implies (1)$ vô nghiệm.

2) $k = 5m$ với $m$ là ước số của $n$. Lúc đó $(1)$ trở thành $d(u^2 + v^2) = 5m(u - v)$. Lập luận như trên thì $m$ là ước số của $d$. Suy ra $d = m \cdot t$. Từ đó có:
$$t(u^2 + v^2) = 5(u - v). \qquad (2)$$

Từ $(2)$ có $u^2 + v^2 \le 5(u - v) \implies A = u^2 + v^2 - 5(u - v) \le 0$. \qquad $(3)$

Mặt khác:
$$4A = 4u^2 - 20u + 25 + 4v^2 + 20v + 25 - 50 = (2u - 5)^2 + (2v + 5)^2 - 50 \ge 1^2 + 7^2 - 50 \ge 0$$
$\implies A \ge 0$. Kết hợp với $(3)$ phải có $A = 0$. Điều này xảy ra chỉ khi $2u - 5 = \pm 1$ và $v = 1$, nghĩa là:
$$\begin{cases} u = 3 \\ v = 1 \end{cases} \quad \text{hoặc} \quad \begin{cases} u = 2 \\ v = 1. \end{cases}$$

Từ $A = 0$ và $(2)$ suy ra $t = 1 \implies d = m$. Các số $x, y$ phải tìm là:
$$\begin{cases} x = 3m \\ y = m \end{cases} \quad \text{hoặc} \quad \begin{cases} x = 2m \\ y = m \end{cases}$$
trong đó $m$ là ước số của $n = 3 \cdot 7 \cdot 19$, nghĩa là $m$ lấy $8$ giá trị sau: $1, 3, 7, 19, 21, 57, 133, 399$.

**Bài 3.** *Tìm số nhỏ nhất trong tập hợp các số chính phương dạng $15a + 16b$ và $16a - 15b$ với $a, b$ là các số nguyên dương nào đó.*

**Lời giải.** Giả sử $15a + 16b = m^2$ và $16a - 15b = n^2$ $(1)$ với $m, n$ là các số nguyên dương. Khi đó:
$$m^4 + n^4 = (15a + 16b)^2 + (16a - 15b)^2 = (15^2 + 16^2)(a^2 + b^2) = 481(a^2 + b^2)$$
hay
$$m^4 + n^4 = 13 \cdot 37(a^2 + b^2). \qquad (2)$$

Các số nguyên tố $13$ và $37$ đều có dạng $p = 2^2 k + 1$ với $k$ lẻ.

Giả sử $(m, n) = d \implies m = du, n = dv$ với $(u, v) = 1$ thì $(2)$ trở thành:
$$d^4(u^4 + v^4) = 481(a^2 + b^2). \qquad (3)$$

Vì $(u, v) = 1$ nên $u^4 + v^4$ không chứa ước số nguyên tố $13$ và $37$ do đó $481$ là ước của $d \implies d = 481 \cdot t$. Để cho $m, n$ nhỏ nhất, ta lấy $t = 1$. Lúc đó $(3)$ trở thành:
$$481^3(u^4 + v^4) = a^2 + b^2. \qquad (4)$$

Từ $(1)$ có $m^2 - n^2 = 31b - a$ hay:
$$481^2(u^2 - v^2) = 31b - a. \qquad (5)$$

Có thể chọn $u = v = 1$ để $m, n$ nhỏ nhất, lúc đó $a = 31b$ và $a^2 + b^2 = 481^3 \cdot 2$. Từ đó có $b = 481$ và $a = 31 \cdot 481$ suy ra $m = n = 481$.

## Bài tập

Các bạn hãy sử dụng các mệnh đề trên để giải các phương trình nghiệm nguyên dương sau:
1) $x^2 + y^2 = 585$
2) $x^2 + y^2 = 1210$
