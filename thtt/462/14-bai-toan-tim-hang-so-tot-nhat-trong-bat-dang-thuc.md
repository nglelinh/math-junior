---
layout: thtt_article
title: "Bài toán tìm hằng số tốt nhất trong bất đẳng thức"
slug: "14-bai-toan-tim-hang-so-tot-nhat-trong-bat-dang-thuc"
section: "Diễn đàn phương pháp giải toán"
author: "Lê Xuân Đại (GV THPT chuyên Vĩnh Phúc)"
issue: 462
month: "12"
year: 2015
magazine_pages: "35–38"
pages: "35–38"
lang: vi
permalink: /thtt/462/14-bai-toan-tim-hang-so-tot-nhat-trong-bat-dang-thuc/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/462/photos/header-dien-dan-ppgt.webp' | relative_url }}" alt="Diễn đàn phương pháp giải toán">
</figure>

Bài toán tìm hằng số $k$ lớn nhất (hoặc nhỏ nhất) để một bất đẳng thức (BĐT) luôn đúng thường được giải theo hai bước:
- *Bước 1:* Chọn giá trị đặc biệt của các biến (hoặc đánh giá trực tiếp) để tìm điều kiện cần của $k$.
- *Bước 2:* Chứng minh BĐT đúng với giá trị biên của $k$ vừa tìm được.

**Thí dụ 1.** *Tìm số thực $k > 0$ lớn nhất sao cho bất đẳng thức sau đúng với mọi số thực $x, y, z$:*

$$x^4 + y^4 + z^4 + xyz(x + y + z) \ge k(xy + yz + xz)^2 \qquad (1).$$

**Lời giải.** Trong $(1)$ cho $x = y = z = 1 \Rightarrow k \le \dfrac{2}{3}$. Ta chứng minh $(1)$ đúng khi $k = \dfrac{2}{3}$, tức là:

$$x^4 + y^4 + z^4 + xyz(x + y + z) \ge \frac{2}{3}(xy + yz + xz)^2 \quad (1.1)$$

$$\Leftrightarrow 3(x^4 + y^4 + z^4) \ge 2(x^2 y^2 + y^2 z^2 + x^2 z^2) + xyz(x + y + z).$$

Áp dụng BĐT $a^2 + b^2 + c^2 \ge ab + bc + ca$ ($\forall a, b, c \in \mathbb{R}$) ta được $2(x^4 + y^4 + z^4) \ge 2(x^2 y^2 + y^2 z^2 + x^2 z^2)$ và $x^4 + y^4 + z^4 \ge xyz(x + y + z)$. Cộng hai BĐT này suy ra $(1.1)$ đúng. Do đó $\max k = \dfrac{2}{3}$. $\square$

**Thí dụ 2.** *Tìm hằng số $k > 0$ lớn nhất sao cho bất đẳng thức sau đúng với mọi $a, b, c, d$ dương:*

$$(a + b + c)\big[3^4(a + b + c + d)^5 + 2^4(a + b + c + 2d)^5\big] \ge k\cdot abcd^3 \qquad (2).$$

**Lời giải.** Trong $(2)$ cho $a = b = c = 1; d = 3$, suy ra $k \le 3^7\cdot 2^4\cdot 5$. Ta chứng minh $(2)$ đúng với $k = 3^7\cdot 2^4\cdot 5$:

$$T = (a + b + c)\big[3^4(a + b + c + d)^5 + 2^4(a + b + c + 2d)^5\big] \ge 3\sqrt[3]{abc}\big[3^4(3\sqrt[3]{abc} + d)^5 + 2^4(3\sqrt[3]{abc} + 2d)^5\big] = S.$$

Đặt $t = \dfrac{d}{\sqrt[3]{abc}}$, cần chứng minh $S \ge 3^7\cdot 2^4\cdot 5\cdot abcd^3 \Leftrightarrow$

$$3^4(3 + t)^5 + 2^4(3 + 2t)^5 \ge 3^6\cdot 2^4\cdot 5\cdot t^3 \qquad (2.2).$$

Áp dụng BĐT Cauchy ta có $3 + t \ge 2\sqrt{3t} \Rightarrow (3 + t)^5 \ge 2^5\cdot 3^2\cdot t^2\sqrt{3t}$, và $3 + 2t = 3 + t + t \ge 3\sqrt[3]{3t^2} \Rightarrow (3 + 2t)^5 \ge 3^6 t^3 \sqrt[3]{3^2 t}$. Suy ra

$$\text{VT}(2.2) \ge 3^6\cdot 2^4\cdot t^2\big(2\sqrt{3t} + t\sqrt[3]{3^2 t}\big).$$

Do $2\sqrt{3t} + t\sqrt[3]{3^2 t} = \sqrt{3t} + \sqrt{3t} + \dfrac{t\sqrt[3]{3^2 t}}{3} + \dfrac{t\sqrt[3]{3^2 t}}{3} + \dfrac{t\sqrt[3]{3^2 t}}{3} \ge 5\sqrt[5]{3t\cdot t^3\cdot \dfrac{3^2 t}{27}} = 5t$, nên $(2.2)$ đúng. Dấu "$=$" xảy ra khi $t = 3$. Vậy $\max k = 3^7\cdot 2^4\cdot 5$. $\square$

*Một số bài toán tương tự:*
- **Bài 2.1.** Tìm hằng số $k > 0$ lớn nhất sao cho với mọi tam giác $ABC$ vuông tại $C$ với ba cạnh $a, b, c$ ta đều có $a^3 + b^3 + c^3 \ge k(a + b + c)^3$. (*Hướng dẫn:* Cho $a = b = \dfrac{c}{\sqrt{2}} \Rightarrow k \le \dfrac{1}{\sqrt{2}(\sqrt{2} + 1)^2} = t$, sau đó chứng minh $a^3 + b^3 + c^3 \ge t(a + b + c)^3$.)
- **Bài 2.2.** Tìm hằng số $k$ lớn nhất sao cho với mọi $x_1, x_2, \dots, x_5$ dương: $x_1^2 + x_2^2 + \dots + x_5^2 \ge k(x_1 x_2 + x_2 x_3 + x_3 x_4 + x_4 x_5)$. (*Đáp số:* $\max k = \dfrac{2}{\sqrt{3}}$.)
- **Bài 2.3.** Tìm hằng số $k$ nhỏ nhất sao cho với mọi $x_1, x_2, x_3, x_4, x_5$ dương: $k\big[x_1^{2005} + \dots + x_5^{2005}\big] \ge x_1 x_2 \cdots x_5 \big(x_1^{125} + \dots + x_5^{125}\big)^{16}$. (*Đáp số:* $\min k = 5^{15}$.)
- **Bài 2.4.** Tìm số thực $k$ nhỏ nhất sao cho với mọi $a \ge b > 0$: $\sqrt{a^2 + b^2} + \sqrt[3]{a^3 + b^3} \le 2a + kb$. (*Hướng dẫn:* Cho $a = b \Rightarrow k \ge \sqrt{2} + \sqrt[3]{2} - 2$; đặt $x = \dfrac{a}{b} \ge 1$, chứng minh $\sqrt{x^2 + 1} + \sqrt[3]{x^3 + 1} \le 2x + k$ bằng đạo hàm hoặc liên hợp.)

**Thí dụ 3** *(BMO 2012).* *Tìm số thực $k$ lớn nhất để với mọi $a, b, c$ khác $0$ thỏa mãn $\left|\dfrac{1}{a}\right| + \left|\dfrac{1}{b}\right| + \left|\dfrac{1}{c}\right| \le 3$ ta đều có bất đẳng thức*

$$\big[a^2 + 4(b^2 + c^2)\big]\big[b^2 + 4(a^2 + c^2)\big]\big[c^2 + 4(a^2 + b^2)\big] \ge k \qquad (3).$$

**Lời giải.** Trong $(3)$ cho $a = b = c = 1 \Rightarrow k \le 729$. Ta chứng minh $(3)$ đúng với $k = 729$.

Từ giả thiết ta có $3|abc| \ge |ab| + |bc| + |ca| \ge 3\sqrt[3]{(abc)^2} \Rightarrow |abc| \ge 1$. Do đó

$$\big[a^2 + 4(b^2 + c^2)\big]\big[b^2 + 4(a^2 + c^2)\big]\big[c^2 + 4(a^2 + b^2)\big] \ge (a^2 + 8|bc|)(b^2 + 8|ac|)(c^2 + 8|ab|) \ge 9^3(abc)^2 \ge 729$$

(sử dụng BĐT Cauchy cho 9 số: $a^2$ và 8 số $|bc|$). Vậy $\max k = 729$. $\square$

**Thí dụ 4** *(IMO 2006).* *Tìm hằng số $M$ nhỏ nhất sao cho với mọi số thực $a, b, c$ ta đều có*

$$\big|ab(a^2 - b^2) + bc(b^2 - c^2) + ca(c^2 - a^2)\big| \le M(a^2 + b^2 + c^2)^2 \qquad (4).$$

**Lời giải.** Biến đổi ta có $\big|ab(a^2 - b^2) + bc(b^2 - c^2) + ca(c^2 - a^2)\big| = \big|(b - c)(a - b)(a - c)(a + b + c)\big|$.

Giả sử $a = \max(a, b, c)$, ta có

$$\begin{aligned}
9(a^2 + b^2 + c^2)^2 &= \big[(a + b + c)^2 + 2(b - c)^2 + 2(a - b)(a - c)\big]^2 \\
&\ge \big[2\sqrt{2}\,|(a + b + c)(b - c)| + 2|(a - b)(a - c)|\big]^2 \\
&\ge 16\sqrt{2}\,\big|(b - c)(a - b)(a - c)(a + b + c)\big|.
\end{aligned}$$

Vậy $\big|(b - c)(a - b)(a - c)(a + b + c)\big| \le \dfrac{9\sqrt{2}}{32}(a^2 + b^2 + c^2)^2$. Dấu bằng xảy ra khi chọn $b = 1$, $a = 1 + \dfrac{3\sqrt{2}}{2}$, $c = 1 - \dfrac{3\sqrt{2}}{2}$. Vậy $\min M = \dfrac{9\sqrt{2}}{32}$. $\square$

**Thí dụ 5.** *Cho $a_1, a_2, \dots, a_n$ là các số thực bất kì có tổng bằng $0$. Tìm hằng số $c = c(n)$ lớn nhất sao cho bất đẳng thức sau đúng:*

$$c\sum_{i=1}^{n} |a_i| \le \sum_{1 \le i < j \le n} |a_i - a_j| \qquad (5).$$

**Lời giải.** Trong $(5)$ cho $a_1 = 1; a_2 = \dots = a_n = -\dfrac{1}{n - 1}$ ta được $c \le \dfrac{n}{2}$. Ta chứng minh $(5)$ đúng với $c = \dfrac{n}{2}$:

$$\sum_{1 \le i < j \le n} |a_i - a_j| \ge \frac{n}{2}\sum_{i=1}^{n} |a_i| \qquad (5.1).$$

Giả sử $a_1 \ge a_2 \ge \dots \ge a_n$, tồn tại $k$ ($1 \le k \le n - 1$) sao cho $a_1 \ge \dots \ge a_k \ge 0 \ge a_{k+1} \ge \dots \ge a_n$. Khi đó $a_1 + \dots + a_k = -(a_{k+1} + \dots + a_n)$, $\displaystyle\sum_{1 \le i < j \le n} |a_i - a_j| = \sum_{i=1}^{n} (n + 1 - 2i)a_i$, và $\displaystyle\sum_{i=1}^{n} |a_i| = 2\sum_{i=1}^{k} a_i$. BĐT $(5.1)$ trở thành:

$$\sum_{i=1}^{k} (n + 1 - 2i)a_i + \sum_{i=k+1}^{n} (n + 1 - 2i)a_i \ge n\sum_{i=1}^{k} a_i \qquad (5.2).$$

Áp dụng BĐT Chebyshev cho hai dãy đơn điệu cùng chiều:

$$\sum_{i=1}^{k} (n + 1 - 2i)a_i \ge \frac{1}{k}\left(\sum_{i=1}^{k} (n + 1 - 2i)\right)\left(\sum_{i=1}^{k} a_i\right) = (n - k)\sum_{i=1}^{k} a_i \qquad (5.3),$$

$$\sum_{i=k+1}^{n} (n + 1 - 2i)a_i \ge \frac{1}{n - k}\left(\sum_{i=k+1}^{n} (n + 1 - 2i)\right)\left(\sum_{i=k+1}^{n} a_i\right) = -k\sum_{i=k+1}^{n} a_i = k\sum_{i=1}^{k} a_i \qquad (5.4).$$

Cộng $(5.3)$ và $(5.4)$ suy ra $(5.2)$ đúng. Vậy $\max c(n) = \dfrac{n}{2}$. $\square$

**Thí dụ 6.** *Tìm hằng số $M$ lớn nhất sao cho với mỗi $n$ nguyên dương tồn tại các số $a_1, a_2, \dots, a_n > 0$ và $b_1, b_2, \dots, b_n > 0$ thỏa mãn đồng thời các điều kiện:*
*i) $\displaystyle\sum_{k=1}^{n} b_k = 1$; $2b_k \ge b_{k-1} + b_{k+1}$, $\forall k = 2, \dots, n - 1$;*
*ii) $a_k^2 \le 1 + \displaystyle\sum_{i=1}^{k} a_i b_i$, $\forall k = \overline{1, n}$;*
*iii) $a_n = M$.*

**Lời giải.** Ta chứng minh $\max\limits_{k=\overline{1,n}} a_k < 2$ và $\max\limits_{k=\overline{1,n}} b_k < \dfrac{2}{n - 1}$.

Đặt $L = \max\limits_{k=\overline{1,n}} a_k$, từ ii) suy ra $L^2 \le 1 + L \Rightarrow L < 2$. Đặt $b_m = \max\limits_{k=\overline{1,n}} b_k$, từ i) (tính lõm) ta có $b_k \ge \dfrac{(k - 1)b_m + (m - k)b_1}{m - 1} > \dfrac{(k - 1)b_m}{m - 1}$ nếu $1 \le k \le m$, và $b_k \ge \dfrac{(k - m)b_n + (n - k)b_m}{n - m} \ge \dfrac{(n - k)b_m}{n - m}$ nếu $m \le k \le n$. Do đó

$$1 = \sum_{k=1}^{n} b_k = \sum_{k=1}^{m} b_k + \sum_{k=m+1}^{n} b_k > \frac{1}{m - 1}\left(\sum_{k=1}^{m} (k - 1)\right)b_m + \frac{1}{n - m}\left(\sum_{k=m+1}^{n} (n - k)\right)b_m = \frac{n - 1}{2}b_m \Rightarrow b_m < \frac{2}{n - 1}.$$

Đặt $x_0 = 1$; $x_k = 1 + \displaystyle\sum_{i=1}^{k} a_i b_i$ ($k = \overline{1, n}$) thì $x_k - x_{k-1} = a_k b_k$, $a_k \le \sqrt{x_k}$, và $x_k - x_{k-1} < 2b_k$. Với mọi $k = \overline{1, n}$:

$$\sqrt{x_k} - \sqrt{x_{k-1}} < b_k\frac{\sqrt{x_k}}{\sqrt{x_k} + \sqrt{x_{k-1}}} = b_k\left(\frac{1}{2} + \frac{x_k - x_{k-1}}{2(\sqrt{x_k} + \sqrt{x_{k-1}})^2}\right) < b_k\left(\frac{1}{2} + \frac{b_k}{4}\right) < b_k\left(\frac{1}{2} + \frac{1}{2(n - 1)}\right).$$

Lấy tổng $k$ từ $1$ đến $n$:

$$a_n \le \sqrt{x_n} < \sqrt{x_0} + \sum_{k=1}^{n} b_k\left(\frac{1}{2} + \frac{1}{2(n - 1)}\right) = \frac{3}{2} + \frac{1}{2(n - 1)}.$$

Cho $n \to +\infty$ ta được $M = a_n \le \dfrac{3}{2}$. Chọn bộ $a_k = 1 + \dfrac{k}{2n}$; $b_k = \dfrac{1}{n}$ thỏa mãn các điều kiện đề bài. Vậy $\max M = \dfrac{3}{2}$. $\square$

### Bài tập

1. Tìm hằng số $k$ lớn nhất sao cho với mọi $x, y, z$ đôi một phân biệt ta đều có:
   $$\frac{1}{(x - y)^2} + \frac{1}{(y - z)^2} + \frac{1}{(x - z)^2} \ge \frac{k}{xy + yz + zx}.$$
2. Tìm hằng số $k$ lớn nhất sao cho với mọi số dương $a, b, c$ thỏa mãn $abc = 1$ ta đều có:
   $$\frac{1}{a^2} + \frac{1}{b^2} + \frac{1}{c^2} + 3k \ge (k + 1)(a + b + c).$$
3. Tìm hằng số $k > 0$ lớn nhất sao cho với mọi số thực $x, y, z$ thỏa mãn $x^2 + y^2 + z^2 = 1$ ta đều có $|kxy + yz| \le \dfrac{\sqrt{5}}{2}$.
4. *(Iran 2007)* Tìm số $C$ lớn nhất sao cho với mọi $a, b, c, d, e \ge 0$ thỏa mãn $a + b = c + d + e$ ta đều có:
   $$\sqrt{a^2 + b^2 + c^2 + d^2 + e^2} \ge C(\sqrt{a} + \sqrt{b} + \sqrt{c} + \sqrt{d} + \sqrt{e})^2.$$
5. *(IMO 1992)* Cho $n$ số không âm $x_1, x_2, \dots, x_n$, $n \ge 2$. Tìm hằng số $C$ nhỏ nhất sao cho
   $$\sum_{1 \le i < j \le n} x_i x_j(x_i^2 + x_j^2) \le C\left(\sum_{i=1}^{n} x_i\right)^4.$$
6. *(TH&TT T10/2007)* Tìm số thực $m$ lớn nhất sao cho tồn tại số thực $k$ thuộc đoạn $[1; 2]$ để bất đẳng thức sau đúng với mọi $a, b, c > 0$:
   $$\left(\frac{a}{b} + \frac{b}{c} + \frac{c}{a}\right)^{2k} \ge (k + 1)(a + b + c)\left(\frac{1}{a} + \frac{1}{b} + \frac{1}{c}\right) + m.$$
7. *(TH&TT 2012)* Cho trước các số $a \ge b \ge c \ge d$ và $abcd = 1$. Tìm hằng số $k$ nhỏ nhất sao cho bất đẳng thức sau đúng:
   $$\frac{1}{a + 1} + \frac{1}{b + 1} + \frac{1}{c + 1} + \frac{k}{d + 1} \ge \frac{3 + k}{2}.$$
8. Tìm giá trị lớn nhất của số thực $k > 0$ sao cho với mọi số thực $a, b, c, d$ ta có bất đẳng thức:
   $$2\sqrt{(1 + a^2)(1 + b^2)(1 + c^2)} + 2\sqrt{(1 + b^2)(1 + c^2)(1 + d^2)} + 2\sqrt{(1 + c^2)(1 + d^2)(1 + a^2)} + 2\sqrt{(1 + d^2)(1 + a^2)(1 + b^2)} \ge k(ab + bc + cd + ac + bd + da - 2).$$
