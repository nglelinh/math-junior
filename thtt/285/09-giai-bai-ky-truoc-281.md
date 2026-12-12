---
layout: thtt_article
title: "Giải bài kì trước (Các bài của số 281)"
slug: "09-giai-bai-ky-truoc-281"
section: "Giải bài kì trước"
author: "Ban biên tập THTT"
issue: 285
month: "03"
year: 2001
magazine_pages: "14–22"
pages: "14–22"
lang: vi
permalink: /thtt/285/09-giai-bai-ky-truoc-281/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/285/photos/banner-giai-bai-ky-truoc.webp' | relative_url }}" alt="Chuyên mục Giải bài kì trước">
</figure>

## Bài T1/281

*Tìm tất cả các nghiệm nguyên của phương trình:*
$$54x^3 + 1 = y^3.$$

**Lời giải. Cách 1.** Đặt $z = 3x$, phương trình cho ta:
$$2z^3 + 1 = y^3. \qquad (1)$$
Phương trình $(1)$ có vế trái là lẻ, suy ra $y^3$ lẻ và $y$ lẻ. Đặt $y = 2k + 1$ ($k \in \mathbb{Z}$) ta có:
$$2z^3 + 1 = (2k + 1)^3 \iff z^3 = 4k^3 + 6k^2 + 3k \implies z \vdots k.$$
Đặt $z = tk$ ($t \in \mathbb{Z}$) $\iff t^3k^3 = k^3 + 3k(k+1)^2 \iff k\left(t^3k^2 - k^2 - 3(k+1)^2\right) = 0 \iff \left[\begin{aligned} k &= 0 \\ t^3k^2 &= k^2 + 3(k+1)^2. \end{aligned}\right.$

- Xét $k = 0 \implies y = 1,\; z = 0 \implies x = 0$.
- Xét $t^3k^2 = k^2 + 3(k+1)^2 \iff (t^3 - 1)k^2 = 3(k+1)^2$.
  - Nếu $t = 1 \implies k = -1 \implies 3x = z = -1 \implies x$ không nguyên.
  - Nếu $t \ne 1 \implies k \ne -1 \implies 3(k+1)^2 \vdots k^2$. Nhưng $(k, k+1) = 1 \implies 3 \vdots k^2 \implies k^2 = 1 \implies k = 1$. Từ đó có $y = 3$. Nhưng với giá trị này của $y$ thì $x$ không nguyên.

Vậy phương trình $(1)$ có cặp nghiệm nguyên duy nhất là $(x = 0,\; y = 1)$.

**Cách 2.** *(của Trần Thị Lệ Hằng, 9A, THCS Hương Canh, Vĩnh Phúc).*

Ta có $54x^3 + 1 = y^3 \iff 1 = y^3 - 54x^3 \iff 1 = (y - \sqrt[3]{54}\,x)(y^2 + \sqrt[3]{54}\,xy + \sqrt[3]{54^2}\,x^2)$. $(2)$

Nhưng vì $y^2 + \sqrt[3]{54}\,xy + \sqrt[3]{54^2}\,x^2 = \left(y + \dfrac{\sqrt[3]{54}}{2}x\right)^2 + \dfrac{3\sqrt[3]{54^2}}{4}x^2 > 0$ với mọi $(x, y) \ne (0,0)$, và $y - \sqrt[3]{54}\,x$ không phải số nguyên nếu $x \ne 0$; theo bản in xét:
$$\begin{cases} y - \sqrt[3]{54}\,x = 1 \\ y^2 + \sqrt[3]{54}\,xy + \sqrt[3]{54^2}\,x^2 = 1 \end{cases} \iff \begin{cases} y = 1 + \sqrt[3]{54}\,x & (3) \\ y^2 + \sqrt[3]{54}\,xy + \sqrt[3]{54^2}\,x^2 = 1. & (4) \end{cases}$$
Thế giá trị của $y$ ở $(3)$ vào $(4)$ ta được:
$$(1 + \sqrt[3]{54}\,x)^2 + \sqrt[3]{54}(1 + \sqrt[3]{54}\,x)x + \sqrt[3]{54^2}\,x^2 = 1 \iff 3\sqrt[3]{54}\,x(\sqrt[3]{54}\,x + 1) = 0.$$
- Nếu $x = 0 \implies y = 1$.
- Nếu $\sqrt[3]{54}\,x + 1 = 0 \implies x = \dfrac{-1}{\sqrt[3]{54}} \notin \mathbb{Z}$ (loại).

Vậy phương trình có nghiệm nguyên duy nhất là $(x = 0,\; y = 1)$.

*Nhận xét:* Các bạn Lê Thành Công, Nguyễn Trung Hiếu (9A, THCS Vĩnh Tường), Nhâm Tùng Giang (8A, THCS Vĩnh Yên, Vĩnh Phúc) cũng có lời giải như cách 2. — *TỐ NGUYÊN*

## Bài T2/281

*Giải phương trình:*
$$x^3 - 3x^2 + 3x - 16\sqrt[3]{x} - 9 = 0.$$

**Lời giải.** *(của bạn Bùi Danh Nam, lớp 8B, THCS Nam Đàn, Nghệ An).*

Đặt $\sqrt[3]{x} = y$, ta có phương trình sau tương đương với phương trình đã cho:
$$\begin{aligned}
y^9 - 3y^6 + 3y^3 - 16y - 9 = 0 &\iff (y + 1)(y^2 - y - 1)(y^6 + 2y^4 - 2y^3 + 4y^2 - 2y + 9) = 0 \\
&\iff (y + 1)(y^2 - y - 1)\left[(y^3 - 1)^2 + 2y^4 + 3y^2 + (y - 1)^2 + 7\right] = 0 \\
&\iff (y + 1)(y^2 - y - 1) = 0.
\end{aligned}$$
Phương trình cuối có ba nghiệm $y_1 = -1$, $y_2 = \dfrac{1 + \sqrt{5}}{2}$, $y_3 = \dfrac{1 - \sqrt{5}}{2}$, nên phương trình ban đầu có ba nghiệm là $x_1 = -1$, $x_2 = 2 + \sqrt{5}$, $x_3 = 2 - \sqrt{5}$.

*Nhận xét:* Nhiều bạn học sinh ở Nam Định, Bến Tre, Ninh Bình, Nghệ An, Vĩnh Phúc, Phú Thọ, Hà Tây, Hải Dương, Hà Nội, Thanh Hóa, Bắc Ninh đã gửi lời giải chính xác và chặt chẽ. — *VŨ ĐÌNH HÒA*

## Bài T3/281

*Tìm giá trị lớn nhất và giá trị nhỏ nhất của biểu thức*
$$(a_1 + a_2 + a_3)(a_3 + a_4 + a_5)(a_5 + a_6 + a_1),$$
*trong đó các số $a_1, a_2, a_3, a_4, a_5, a_6$ lấy các giá trị khác nhau trong tập hợp $\{1, 2, 3, 4, 5, 6\}$.*

**Lời giải.** Gọi biểu thức là $F = F(a_1, a_2, a_3, a_4, a_5, a_6)$.

a) *Tìm giá trị lớn nhất của $F$:* Áp dụng bất đẳng thức Côsi ta có:
$$F = (a_1 + a_2 + a_3)(a_3 + a_4 + a_5)(a_5 + a_6 + a_1) \le \left[\frac{(a_1+a_2+a_3+a_4+a_5+a_6) + (a_1+a_3+a_5)}{3}\right]^3 = \left[\frac{21 + (a_1+a_3+a_5)}{3}\right]^3 \le \left[\frac{21 + (6+5+4)}{3}\right]^3 = 1728.$$
Khi $a_1 = 6;\; a_2 = 1;\; a_3 = 5;\; a_4 = 3;\; a_5 = 4;\; a_6 = 2$ thì $F = 1728$, vậy $F$ lớn nhất là $1728$.

b) Do vai trò bình đẳng của $a_2, a_4, a_6$ nên có thể giả sử $a_2 = \min\{a_2, a_4, a_6\}$. Vì $F$ chỉ có không quá $6! = 720$ giá trị nên giá trị nhỏ nhất của $F$ tồn tại. Giả sử $F$ nhỏ nhất khi $a_1 = n_1, a_2 = n_2, a_3 = n_3, a_4 = n_4, a_5 = n_5, a_6 = n_6$ với $\{n_1; n_2; n_3; n_4; n_5; n_6\} = \{1; 2; 3; 4; 5; 6\}$.

- Nếu $n_2 \le 2$ thì trong 2 số $n_1$ và $n_3$ phải có một số lớn hơn $n_2$, giả sử $n_1 > n_2$. Khi đó:
  $$F(n_2, n_1, n_3, n_4, n_5, n_6) < F(n_1, n_2, n_3, n_4, n_5, n_6),$$
  mâu thuẫn với giả thiết.
- Nếu $n_2 = 3$ thì trong 2 số $n_1$ và $n_3$ nếu có số lớn hơn $n_2$ thì sẽ dẫn đến mâu thuẫn như ở trên. Nếu $\{n_1, n_3\} = \{1, 2\}$ thì thử các khả năng ta có $F \ge 720$.
- Nếu $n_2 \ge 4$ thì $n_4 \ge 4$, $n_6 \ge 4$ nên $\{n_2, n_4, n_6\} = \{4, 5, 6\} \implies \{n_1, n_3, n_5\} = \{1, 2, 3\}$. Thử các khả năng ta có $F \ge 693$.

Khi $a_1 = 1,\; a_2 = 4,\; a_3 = 2,\; a_4 = 6,\; a_5 = 3,\; a_6 = 5$ thì $F = 693$. Vậy giá trị nhỏ nhất của $F$ là $693$.

*Nhận xét:* Nhiều bạn giải sai hoặc lập luận cảm tính cho phần GTNN; các bạn ở Hà Nội, Hải Phòng, Thái Bình, Hà Nam, Nam Định có lời giải tốt. — *LÊ THỐNG NHẤT*

## Bài T4/281

*Từ điểm $A$ nằm ngoài đường tròn tâm $O$ kẻ hai tiếp tuyến $AB$ và $AC$ ($B, C$ là các tiếp điểm). Gọi $M$ là điểm nào đó (khác $B, C$) trên đường tròn. Tiếp tuyến qua $M$ cắt $AB$ và $AC$ ở $E$ và $F$. Đường thẳng $BC$ cắt $OE$ và $OF$ ở $P$ và $Q$. Chứng minh rằng tỉ số $\dfrac{PQ}{EF}$ không đổi khi $M$ di chuyển trên đường tròn.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/285/figures/fig-07-t4-281.svg' | relative_url }}" alt="Hình vẽ Bài T4/281">
  <figcaption>Hình vẽ lời giải Bài T4/281</figcaption>
</figure>

**Lời giải.** Xét trường hợp $M$ thuộc cung nhỏ $BC$. Trường hợp còn lại chứng minh tương tự. Hạ $OH \perp BC$.

Vì $EB$ và $EM$ là tiếp tuyến nên $\angle OEB = \angle OEM = 90^\circ - \dfrac{\angle AEF}{2}$.

Tương tự $\angle ABC = \angle ACB = 90^\circ - \dfrac{\angle BAC}{2}$.

Do đó:
$$\angle BPE = 180^\circ - \angle ABC - \angle OEB = \frac{\angle AEF + \angle BAC}{2} = 90^\circ - \frac{\angle AFE}{2} = \angle OFE.$$
Hay $\angle OPQ = \angle OFE$. Suy ra $\triangle OPQ \sim \triangle OFE$ (g-g).

Do vậy $\dfrac{PQ}{EF} = \dfrac{OH}{OM} = \dfrac{h}{R}$ không đổi. Vậy tỉ số $\dfrac{PQ}{EF}$ không đổi khi $M$ di chuyển trên đường tròn.

*Nhận xét:* Các bạn ở Hòa Bình, Vĩnh Phúc, Hà Tây, Hải Phòng, Nam Định, Quảng Ngãi, Khánh Hòa có lời giải tốt. — *VŨ KIM THỦY*

## Bài T5/281

*Cho tam giác $ABC$ với $BC = a$, $CA = b$, $AB = c$. Gọi $r$ và $r_a, r_b, r_c$ theo thứ tự là bán kính của đường tròn nội tiếp và các đường tròn bàng tiếp góc $A, B, C$ của tam giác đó. Chứng minh rằng:*
$$\frac{abc}{r} \ge \frac{a^3}{r_a} + \frac{b^3}{r_b} + \frac{c^3}{r_c}. \qquad (*)$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/285/figures/fig-08-t5-281.svg' | relative_url }}" alt="Hình vẽ Bài T5/281">
  <figcaption>Hình vẽ lời giải Bài T5/281</figcaption>
</figure>

**Lời giải.** Dễ thấy rằng với kí hiệu ở hình vẽ ta có $AK = p - a$, $AH = p$ với $2p = a + b + c$.

Ta có $\triangle AKI \sim \triangle AHQ$. Suy ra $\dfrac{r}{r_a} = \dfrac{IK}{HQ} = \dfrac{AK}{AH} = \dfrac{p - a}{p}$.

Xét:
$$T = \frac{abc}{r} - \left(\frac{a^3}{r_a} + \frac{b^3}{r_b} + \frac{c^3}{r_c}\right) = \frac{abc}{r} - \frac{a^3(p-a)}{rp} - \frac{b^3(p-b)}{rp} - \frac{c^3(p-c)}{rp} = \frac{1}{rp}\left[pabc - a^3(p-a) - b^3(p-b) - c^3(p-c)\right].$$
Bất đẳng thức $(*)$ tương đương với $2rpT \ge 0$. Vì vai trò của $a, b, c$ như nhau nên giả sử $a \ge b \ge c$. Xét:
$$\begin{aligned}
2rpT &= (a+b+c)abc - a^3(b+c-a) - b^3(c+a-b) - c^3(a+b-c) \\
&= a^2bc + b^2ca + c^2ab - a^3b - a^3(c-a) - b^3c - b^3(a-b) - c^3a - c^3(b-c) \\
&= a^2b(c-a) - a^3(c-a) + b^2c(a-b) - b^3(a-b) + c^2a(b-c) - c^3(b-c) \\
&= a^2(c-a)(b-a) + b^2(a-b)(c-b) + c^2(b-c)(a-c) \\
&= a^2(c-b+b-a)(b-a) + b^2(a-b)(c-b) + c^2(b-c)(a-c) \\
&= (c-b)(b-a)(a^2 - b^2) + a^2(b-a)^2 + c^2(b-c)(a-c) \ge 0.
\end{aligned}$$
Vậy $2rpT \ge 0 \implies (*)$ đúng. Đẳng thức xảy ra khi $a = b = c \iff \triangle ABC$ đều.

*Nhận xét:* Hầu hết các bạn đều giải đúng, trong đó có rất nhiều bạn lớp 7, lớp 8 ở Yên Bái, Phú Thọ, Vĩnh Phúc, Bắc Ninh, Hà Nam, Hà Tây, Ninh Bình, Hải Dương, Hải Phòng, Hà Tĩnh, Quảng Ngãi, Phú Yên, Đồng Nai, Bến Tre. — *VIỆT HẢI*

## Bài T6/281

*Chứng minh rằng trong dãy số tự nhiên liên tiếp $n, n+1, n+2, \dots, n^k + n^{k-1} + \dots + n^2 + n + 2$ với $k \ge 2$, bao giờ cũng tìm được lũy thừa bậc $k+1$ của một số tự nhiên.*

**Lời giải.** *(của bạn Phùng Văn Thắng, 11 Toán, Lê Hồng Phong, Nam Định).*

Nếu $n = m^{k+1}$ ($m \in \mathbb{N}^*$) thì bài toán được chứng minh. Nếu trái lại tồn tại $m \in \mathbb{N}^*$ sao cho $m^{k+1} < n < (m+1)^{k+1}$. Ta sẽ chứng minh:
$$n^k + n^{k-1} + \dots + n^2 + n + 2 \ge (m+1)^{k+1}. \qquad (1)$$
Thật vậy ta có với $m > 1$:
$$n^k + n^{k-1} + \dots + n + 2 > m^{k(k+1)} + \dots + m^{k+1} + 2 = \frac{m^{(k+1)^2} - 1}{m^{k+1} - 1} + 1 > \frac{m^{(k+1)^2}}{m^{k+1}}.$$
Ta chỉ cần chứng minh:
$$\frac{m^{(k+1)^2}}{m^{k+1}} > (m+1)^{k+1} \iff \frac{m^{k+1}}{m} > m + 1 \iff m^k > m + 1.$$
Bất đẳng thức này đúng với $m > 1,\; k \ge 2$.

Nếu $m = 1$ bất đẳng thức $(1)$ cũng đúng vì:
$$n^k + n^{k-1} + \dots + n + 2 \ge 2^k + 2^{k-1} + \dots + 2^2 + 2 + 2 = 2^{k+1}.$$

*Nhận xét:* Nhiều bạn giải tốt từ Phú Thọ, Hải Dương, Vĩnh Phúc, TP Hồ Chí Minh, Bắc Ninh, Nghệ An, Hà Nội, Quảng Ngãi, Hải Phòng. — *ĐẶNG HÙNG THẮNG*

## Bài T7/281

*Xét dãy số nguyên dương $(a_n)$ ($n = 0, 1, 2, \dots$) thỏa mãn các điều kiện: $a_0 = 1$, $a_n^2 > a_{n-1}a_{n+1}$ với mọi $n = 1, 2, \dots$*
a) *Chứng minh rằng $a_n > n$ với mọi $n \ge 1$.*
b) *Tìm $\displaystyle\lim_{n \to \infty} \frac{1}{n^2}\left(\frac{1}{a_1} + \frac{2}{a_2} + \frac{3}{a_3} + \dots + \frac{n}{a_n}\right)$.*

**Lời giải.** *(của đa số các bạn).*

a) Trước hết ta chứng minh $\{a_n\}$ là dãy số tăng thực sự. Thật vậy, giả sử tồn tại $k \ge 1$ sao cho $a_{k+1} \le a_k$. Từ giả thiết $a_{k+1}^2 > a_k a_{k+2}$ dễ dàng suy ra $a_{k+1} > a_{k+2}$. Cứ như vậy, ta được:
$$a_{k+1} > a_{k+2} > a_{k+3} > \dots$$
Nghĩa là, bắt đầu từ chỉ số $k$, dãy đã cho giảm thực sự. Điều này không xảy ra vì $\{a_n\}$ là dãy vô hạn các số nguyên dương. Như vậy, ta có $a_1 > a_0 = 1$. Bằng quy nạp, ta dễ dàng chứng minh $a_n > n$.

b) Theo kết quả trên, ta có:
$$\frac{1}{a_1} + \frac{2}{a_2} + \dots + \frac{n}{a_n} < 1 + 1 + \dots + 1 = n.$$
Đặt $u_n = \dfrac{1}{n^2}\left(\dfrac{1}{a_1} + \dfrac{2}{a_2} + \dots + \dfrac{n}{a_n}\right)$. Suy ra $0 < u_n < \dfrac{1}{n}$. Do đó, dễ dàng thấy $\displaystyle\lim_{n \to \infty} u_n = 0$.

*Nhận xét:* Đông đảo bạn đọc trên khắp cả nước đã gửi lời giải tốt cho bài toán này. — *NGUYỄN VĂN MẬU*

## Bài T8/281

*Tìm số tất cả các đa thức $P(x)$ bậc không lớn hơn $3$ với các hệ số nguyên không âm và thỏa mãn điều kiện $P(3) = 2000$.*

**Lời giải.** *(của Đặng Đình Khánh, 10A1, PTCT, ĐHSP I, Hà Nội).*

- Xét trường hợp bậc của $P(x) \le 1$. Giả sử $P(x) = ax + b$ ($a, b \in \mathbb{N}$); $P(3) = 3a + b = 2000$. Suy ra $0 \le a \le \left[\dfrac{2000}{3}\right] = 666$. Như vậy có $667$ đa thức $P(x)$ với bậc $\le 1$ thỏa mãn điều kiện đề bài. $\qquad (1)$
- Xét trường hợp bậc của $P(x)$ bằng $2$, $P(x) = ax^2 + bx + c$ ($a, b, c \in \mathbb{N},\; a > 0$). $P(3) = 9a + 3b + c = 2000$. Ta có $0 < a \le \left[\dfrac{2000}{9}\right] = 222$. Do đó $3b + c = 2000 - 9a$. Suy ra $0 \le b \le 666 - 3a$. Tức là có $667 - 3a$ số $b$. Bởi vậy số đa thức $P(x)$ của trường hợp này là:
  $$\sum_{a=1}^{222} (667 - 3a) = 667 \times 222 - 3(1 + 2 + \dots + 222) = 667 \times 222 - \frac{3 \times 222 \times 223}{2} = 73815. \qquad (2)$$
- Trường hợp còn lại bậc của $P(x)$ bằng $3$, $P(x) = ax^3 + bx^2 + cx + d$ ($a, b, c, d \in \mathbb{N},\; a > 0$). $P(3) = 27a + 9b + 3c + d = 2000$. Tương tự như các đánh giá ở trên ta có:
  - $1 \le a \le \left[\dfrac{2000}{27}\right] = 74$,
  - $0 \le b \le \left[\dfrac{2000 - 27a}{9}\right] = 222 - 3a$, có $223 - 3a$ giá trị $b$,
  - $0 \le c \le \left[\dfrac{2000 - 27a - 9b}{3}\right] = 666 - 9a - 3b$, có $667 - 9a - 3b$ giá trị $c$.

  Từ đó số đa thức của trường hợp này là:
  $$\begin{aligned}
  \sum_{a=1}^{74} \sum_{b=0}^{222-3a} (667 - 9a - 3b)
  &= \sum_{a=1}^{74} \left[(667 - 9a)(223 - 3a) - 3(0 + 1 + \dots + (222 - 3a))\right] \\
  &= \sum_{a=1}^{74} \left[(667 - 9a)(223 - 3a) - \frac{3(222 - 3a)(223 - 3a)}{2}\right] \\
  &= \sum_{a=1}^{74} \left(74482 - \frac{4011}{2}a + \frac{27}{2}a^2\right) = 1807043. \qquad (3)
  \end{aligned}$$

Từ $(1)$, $(2)$ và $(3)$ ta suy ra số đa thức $P(x)$ thỏa mãn đề bài là:
$$667 + 73815 + 1807043 = 1881525.$$

*Nhận xét:* Tòa soạn nhận được lời giải của 90 bạn, có 20 bạn cho đáp số đúng. — *NGUYỄN MINH ĐỨC*

## Bài T9/281

*Cho tam giác $ABC$ với đường tròn ngoại tiếp tâm $O$ và đường tròn nội tiếp tâm $I$. Các tia $AI, BI, CI$ lần lượt cắt đường tròn tâm $O$ lần nữa tại $A_1, B_1, C_1$. Chứng minh rằng:*
a) $AB^2 + BC^2 + CA^2 \le A_1B_1^2 + B_1C_1^2 + C_1A_1^2$;
b) $IA^2 + IB^2 + IC^2 \le IA_1^2 + IB_1^2 + IC_1^2$.

**Lời giải.** *(của bạn Trần Thế Hiển, 11T, THPT Nguyễn Trãi, Hải Dương).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/285/figures/fig-09-t9-281.svg' | relative_url }}" alt="Hình vẽ Bài T9/281">
  <figcaption>Hình 1 — Bài T9/281</figcaption>
</figure>

a) Dễ thấy $\angle B_1A_1C_1 = \dfrac{\hat{B} + \hat{C}}{2}$; $\angle C_1B_1A_1 = \dfrac{\hat{C} + \hat{A}}{2}$; $\angle A_1C_1B_1 = \dfrac{\hat{A} + \hat{B}}{2}$ (Hình 1).

Theo định lí hàm số sin ta có:
$$\begin{aligned}
AB^2 + BC^2 + CA^2 \le A_1B_1^2 + B_1C_1^2 + C_1A_1^2
&\iff \sin^2 A + \sin^2 B + \sin^2 C \le \sin^2\frac{B+C}{2} + \sin^2\frac{C+A}{2} + \sin^2\frac{A+B}{2} \\
&\iff 2(1 + \cos A\cos B\cos C) \le 2\left(1 + \cos\frac{B+C}{2}\cos\frac{C+A}{2}\cos\frac{A+B}{2}\right) \\
&\iff \cos A\cos B\cos C \le \cos\frac{B+C}{2}\cos\frac{C+A}{2}\cos\frac{A+B}{2}. \qquad (1)
\end{aligned}$$
- Nếu $\triangle ABC$ có góc không nhọn thì $\cos A\cos B\cos C \le 0$. Suy ra $(1)$ đúng.
- Nếu $\triangle ABC$ có 3 góc nhọn thì $\cos B\cos C \le \left(\dfrac{\cos B + \cos C}{2}\right)^2 \le \cos^2\dfrac{B+C}{2}$. Tương tự $\cos C\cos A \le \cos^2\dfrac{C+A}{2}$; $\cos A\cos B \le \cos^2\dfrac{A+B}{2}$. Từ đó suy ra $(1)$ đúng.

Tóm lại $(1)$ đúng với mọi tam giác $ABC$. Đẳng thức xảy ra $\iff$ tam giác $ABC$ đều.

b) Dễ thấy $IA = \dfrac{r}{\sin\frac{A}{2}} = \dfrac{4R\sin\frac{A}{2}\sin\frac{B}{2}\sin\frac{C}{2}}{\sin\frac{A}{2}} = 4R\sin\dfrac{B}{2}\sin\dfrac{C}{2}$. Tương tự $IB = 4R\sin\dfrac{C}{2}\sin\dfrac{A}{2}$; $IC = 4R\sin\dfrac{A}{2}\sin\dfrac{B}{2}$.

Vậy:
$$\begin{aligned}
AB^2 = (\overrightarrow{IB} - \overrightarrow{IA})^2 &= IA^2 + IB^2 - 2\overrightarrow{IA}\cdot\overrightarrow{IB} = IA^2 + IB^2 - 2IA\cdot IB\cos\angle AIB \\
&= IA^2 + IB^2 - 2\cdot 4R\sin\frac{B}{2}\sin\frac{C}{2}\cdot 4R\sin\frac{C}{2}\sin\frac{A}{2}\cos\left(90^\circ + \frac{C}{2}\right) \\
&= IA^2 + IB^2 + 32R^2\sin\frac{A}{2}\sin\frac{B}{2}\sin\frac{C}{2}\cdot \sin^2\frac{C}{2}.
\end{aligned}$$
Tính $BC^2, CA^2$ tương tự như vậy ta có:
$$AB^2 + BC^2 + CA^2 = 2(IA^2 + IB^2 + IC^2) + 32R^2\sin\frac{A}{2}\sin\frac{B}{2}\sin\frac{C}{2}\left(\sin^2\frac{A}{2} + \sin^2\frac{B}{2} + \sin^2\frac{C}{2}\right).$$
Chú ý rằng $\sin^2\dfrac{A}{2} + \sin^2\dfrac{B}{2} + \sin^2\dfrac{C}{2} \ge \dfrac{3}{4}$. Ta có:
$$AB^2 + BC^2 + CA^2 \ge 2(IA^2 + IB^2 + IC^2) + 24R^2\sin\frac{A}{2}\sin\frac{B}{2}\sin\frac{C}{2}. \qquad (2)$$

Dễ thấy $IA_1 = BA_1 = 2R\sin\dfrac{A}{2}$. Tương tự $IB_1 = 2R\sin\dfrac{B}{2}$; $IC_1 = 2R\sin\dfrac{C}{2}$. Vậy:
$$\begin{aligned}
A_1B_1^2 = (\overrightarrow{IB_1} - \overrightarrow{IA_1})^2 &= IA_1^2 + IB_1^2 - 2IA_1\cdot IB_1\cos\angle A_1IB_1 \\
&= IA_1^2 + IB_1^2 - 2\cdot 2R\sin\frac{A}{2}\cdot 2R\sin\frac{B}{2}\cos\left(90^\circ + \frac{C}{2}\right) \\
&= IA_1^2 + IB_1^2 + 8R^2\sin\frac{A}{2}\sin\frac{B}{2}\sin\frac{C}{2}.
\end{aligned}$$
Tương tự như vậy ta có:
$$A_1B_1^2 + B_1C_1^2 + C_1A_1^2 = 2(IA_1^2 + IB_1^2 + IC_1^2) + 24R^2\sin\frac{A}{2}\sin\frac{B}{2}\sin\frac{C}{2}. \qquad (3)$$
Từ câu a) và $(2)$, $(3)$ suy ra $IA_1^2 + IB_1^2 + IC_1^2 \ge IA^2 + IB^2 + IC^2$. Đẳng thức xảy ra $\iff$ tam giác $ABC$ đều.

*Nhận xét:* Bất đẳng thức câu b) tương đương với nhiều bất đẳng thức tam giác đẹp như $h_a + h_b + h_c \le 2R + 5r$ hay $\dfrac{p-a}{a} + \dfrac{p-b}{b} + \dfrac{p-c}{c} \le \dfrac{1}{4}\left(\dfrac{a}{p-a} + \dfrac{b}{p-b} + \dfrac{c}{p-c}\right)$. — *NGUYỄN MINH HÀ*

## Bài T10/281

*Tứ diện $A_1A_2A_3A_4$ có diện tích mặt $A_2A_3A_4$ bằng $S$ và diện tích mỗi mặt còn lại đều bằng $1$, các góc phẳng nhị diện cạnh $A_1A_2, A_1A_3, A_1A_4$ có số đo tương ứng bằng $\alpha, 2\alpha, 3\alpha$. Chứng minh rằng $2 - \sqrt{3} < S^2 < 3$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/285/figures/fig-10-t10-281.svg' | relative_url }}" alt="Hình vẽ Bài T10/281 — Tứ diện A1A2A3A4">
  <figcaption>Hình vẽ lời giải Bài T10/281</figcaption>
</figure>

**Lời giải 1.** *(Phạm Tuấn Anh, 12T, PTNK-ĐHQG TP Hồ Chí Minh; Phạm Quang Nhật Minh, 11A1, PTCT-T, ĐHSP Hà Nội; Nguyễn Hoài Vũ, 12A1, THPT chuyên Vĩnh Phúc; Nguyễn Đức Dân, 11 Toán, THPT chuyên Thái Nguyên).*

Gọi $I$ là tâm mặt cầu nội tiếp tứ diện, $A'_i$ là tiếp điểm của mặt cầu trên mặt (có diện tích $S_i$) đối diện với đỉnh $A_i$ ($i = 1, 2, 3, 4$). Đặt $\overrightarrow{IA'_i} = \overrightarrow{n_i}$ và $|\overrightarrow{n_i}| = IA'_i = r = 1$; theo định lí "con nhím" ta có hệ thức:
$$S_1\overrightarrow{n_1} + S_2\overrightarrow{n_2} + S_3\overrightarrow{n_3} + S_4\overrightarrow{n_4} = \overrightarrow{0}.$$
Từ đó và theo giả thiết, $S_1 = S$, $S_2 = S_3 = S_4 = 1$, ta được $S\overrightarrow{n_1} = -(\overrightarrow{n_2} + \overrightarrow{n_3} + \overrightarrow{n_4})$. Suy ra:
$$S^2 = 3 + 2(\overrightarrow{n_2}\cdot\overrightarrow{n_3} + \overrightarrow{n_2}\cdot\overrightarrow{n_4} + \overrightarrow{n_3}\cdot\overrightarrow{n_4}).$$
Mặt khác, $(\overrightarrow{n_3}, \overrightarrow{n_4}) = \angle A'_3IA'_4 = \pi - \angle A_1A_2 = \pi - \alpha$; $(\overrightarrow{n_2}, \overrightarrow{n_4}) = \pi - 2\alpha$; $(\overrightarrow{n_2}, \overrightarrow{n_3}) = \pi - 3\alpha$. Do đó ta được:
$$S^2 = 3 - 2(\cos\alpha + \cos 2\alpha + \cos 3\alpha) = 3 - 2\cos 2\alpha(2\cos\alpha + 1). \qquad (1)$$
Lại theo tính chất các mặt của góc tam diện, ta được:
$$\angle A'_2IA'_3 + \angle A'_3IA'_4 + \angle A'_4IA'_2 = (\pi - 3\alpha) + (\pi - \alpha) + (\pi - 2\alpha) < 2\pi;$$
$$\angle A'_2IA'_3 + \angle A'_2IA'_4 > \angle A'_3IA'_4 \implies (\pi - 3\alpha) + (\pi - 2\alpha) > \pi - \alpha$$
$$\implies \begin{cases} 3\pi - 6\alpha < 2\pi \\ 2\pi - 5\alpha > \pi - \alpha \end{cases} \implies \frac{\pi}{6} < \alpha < \frac{\pi}{4}. \qquad (2)$$
Suy ra:
$$\begin{cases} 0 < \cos 2\alpha < \dfrac{1}{2} \\ \dfrac{\sqrt{2}}{2} < \cos\alpha < \dfrac{\sqrt{3}}{2}. \end{cases} \qquad (3)$$
Từ $(1)$ và $(3)$ ta được:
$$3 - 2\left(\frac{1}{2}\right)\left(2\cdot\frac{\sqrt{3}}{2} + 1\right) < S^2 < 3 \implies 2 - \sqrt{3} < S^2 < 3 \quad (\text{đpcm}).$$

**Lời giải 2.** *(Lưu Hoài Nam, 11A8 THPT Phụ Dực, Quỳnh Phụ, Thái Bình; Nguyễn Hoài Vũ và nhiều bạn khác).*

Để thiết lập hệ thức $(1)$, có thể không cần sử dụng định lí "con nhím". Kí hiệu $S_i$ là diện tích mặt (tam giác) $A_jA_kA_l$ đối diện với đỉnh $A_i$ (theo giả thiết $S_1 = S$, $S_2 = S_3 = S_4 = 1$); $x, y, z$ lần lượt là các góc phẳng nhị diện cạnh $A_3A_4, A_4A_2, A_2A_3$. Áp dụng công thức diện tích hình chiếu ($S' = S\cos\varphi$) vào tứ diện:
$$S_i = S_j\cos\angle A_kA_l + S_k\cos\angle A_lA_j + S_l\cos\angle A_jA_k,$$
ta được:
$$\begin{cases}
S = \cos x + \cos y + \cos z \\
1 = \cos 2\alpha + \cos 3\alpha + S\cos x \\
1 = \cos\alpha + \cos 3\alpha + S\cos y \\
1 = \cos\alpha + \cos 2\alpha + S\cos z.
\end{cases}$$
Từ đó suy ra hệ thức $(1)$: $S^2 = 3 - 2(\cos\alpha + \cos 2\alpha + \cos 3\alpha)$.

*Nhận xét:* Có thể khảo sát hàm số $S^2 = F(x) = -8x^3 - 4x^2 + 4x + 5$ với $x = \cos\alpha \in \left(\dfrac{\sqrt{2}}{2}; \dfrac{\sqrt{3}}{2}\right)$ để suy ra đpcm. — *NGUYỄN ĐĂNG PHÁT*

## Bài L1/281

*Vật có khối lượng $m_0 = 0{,}5\,\text{kg}$ chuyển động với $v_0 = 10\,\text{m/s}$ tới va chạm đàn hồi với vật có khối lượng $m$ đang đứng yên. Bỏ qua mọi ma sát, biết rằng sau khi va chạm thì vật $m_0$ bị lệch khỏi phương ban đầu một góc $\alpha = 30^\circ$ (cực đại). Hãy xác định $m$ và vận tốc của hai vật sau khi va chạm.*

**Hướng dẫn giải.** Kí hiệu $\overrightarrow{v_1}, \overrightarrow{v_2}$ là vận tốc của $m_0$ và $m$ sau va chạm và $\varphi$ là góc giữa $\overrightarrow{v_2}$ và $\overrightarrow{v_0}$. Áp dụng định luật bảo toàn động lượng và bảo toàn cơ năng:
$$m_0\overrightarrow{v_0} = m_0\overrightarrow{v_1} + m\overrightarrow{v_2} \qquad (1)$$
và
$$\frac{m_0v_0^2}{2} = \frac{m_0v_1^2}{2} + \frac{mv_2^2}{2}. \qquad (2)$$
Chiếu $(1)$ lên phương của $\overrightarrow{v_0}$ và phương vuông góc với $\overrightarrow{v_0}$ tìm được:
$$m^2v_2^2 = 25 - \frac{5\sqrt{3}}{2}v_1 + \frac{v_1^2}{4}. \qquad (3)$$
Từ $(3)$ và $(2)$ rút ra phương trình:
$$\left(\frac{2m + 1}{4}\right)v_1^2 - \frac{5\sqrt{3}}{2}v_1 + 25(1 - 2m) = 0.$$
Phương trình này chỉ có $1$ nghiệm $v_1$ duy nhất, suy ra $m = 0{,}25\,\text{kg}$, từ đó:
$$v_1 = \frac{10}{\sqrt{3}} \approx 5{,}77\,\text{m/s} \quad \text{và} \quad v_2 = \frac{20}{\sqrt{3}} \approx 11{,}55\,\text{m/s}.$$

*Nhận xét:* Các bạn ở Bắc Ninh, Hải Phòng, Nghệ An, Hải Dương có lời giải đúng và gọn. — *MAI ANH*

## Bài L2/281

*Cho mạch điện như hình vẽ. Biết $r = 6\,\Omega$; $C_1 = 7\,\mu\text{F}$; $C_2 = 3\,\mu\text{F}$; $R_G \approx 0$; $R_1$ là vật dẫn đồng chất, tiết diện đều dài $MN = 30\,\text{cm}$. Nếu mở $K$, nối chốt $(1)$ với $(3)$, rồi tháo ra, sau đó nối chốt $(2)$ với $(3)$ và đóng $K$ thì thấy nhiệt lượng tỏa ra trên $R_1$ bằng $\dfrac{1}{4}$ nhiệt lượng tỏa ra trên $r$. Nếu nối chốt $(1)$ với $(2)$ và $(2)$ với $(3)$ thì thấy dù đóng $K$ hay mở $K$ công suất mạch ngoài vẫn không đổi; ngoài ra nếu mở $K$ và cho con chạy $C$ di chuyển từ $M$ đến $N$ với vận tốc $v = 3\,\text{cm/s}$ thì thấy dòng qua $G$ là $12\,\mu\text{A}$. Hãy tìm $E, R_1$ và $R_2$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/285/figures/fig-11-l2-281-mach-dien.svg' | relative_url }}" alt="Sơ đồ mạch điện Bài L2/281">
  <figcaption>Sơ đồ mạch điện Bài L2/281</figcaption>
</figure>

**Hướng dẫn giải.**

a) Mở $K$ và nối $(1)$ với $(3)$: nhiệt lượng tỏa ra trên $r$ là:
$$Q_r = W - W_{12} = C_{12}E^2 - \frac{1}{2}C_{12}E^2 = \frac{1}{2}C_{12}E^2$$
($C_{12}$ là điện dung bộ tụ $C_1, C_2$).

b) Nối $(2)$ với $(3)$ và đóng $K$: ta có $\dfrac{Q_{R_2}}{Q_{R_1}} = \dfrac{R_1}{R_2}$ và $Q_{R_1} + Q_{R_2} = \dfrac{1}{2}C_{12}E^2 = Q_r$ (vì tụ phóng điện), suy ra $R_1 = 3R_2$. $\qquad (1)$

c) Nối $(1)$ với $(2)$ và $(2)$ với $(3)$: vì công suất mạch ngoài không đổi nên suy ra:
$$R_1\cdot\left(\frac{R_1R_2}{R_1 + R_2}\right) = r^2. \qquad (2)$$
Từ $(1)$ và $(2)$ tìm được: $R_1 = 2r = 12\,\Omega$; $R_2 = \dfrac{2}{3}r = 4\,\Omega$.

Ngoài ra, mở $K$ và cho con chạy $C$ di chuyển từ $M$ đến $N$ thì tổng điện tích di chuyển qua $G$ là:
$$Q = |q'_1 - q_1| + |q'_2 - q_2| = (C_1 + C_2)U_{MN} \quad \text{với } U_{MN} = \frac{E}{R_1 + r}\cdot R_1.$$
Dòng điện trung bình qua $G$:
$$\overline{I} = \frac{Q}{t} = \frac{(C_1 + C_2)U_{MN}}{t} = \frac{U_{MN}(C_1 + C_2)}{MN/v} = 12\,\mu\text{A}.$$
Từ đó suy ra $E = 18\,\text{V}$.

*Nhận xét:* Các bạn ở Hà Tây, Vĩnh Phúc, Đà Nẵng, Nghệ An, Nam Định, Phú Thọ, Đồng Nai, Hải Phòng có lời giải đúng. — *MAI ANH*
