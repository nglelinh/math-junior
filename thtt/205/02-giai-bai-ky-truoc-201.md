---
layout: thtt_article
title: "Giải bài kì trước (Bài T1/201 – Bài T10/201 và L1/201 – L2/201)"
slug: "02-giai-bai-ky-truoc-201"
section: "Giải bài kì trước"
author: "Ban Biên tập"
issue: 205
month: "7"
year: 1994
magazine_pages: "3–8"
pages: "3–8"
lang: vi
permalink: /thtt/205/02-giai-bai-ky-truoc-201/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/205/photos/giai-bai-ky-truoc.webp' | relative_url }}" alt="Mục Giải bài kì trước — THTT Số 205">
</figure>

## Bài T1/201

**Đề bài:** Tìm $x \in \mathbb{Z}$ để số $25x + 46$ là tích của hai số nguyên liên tiếp.

**Lời giải:**

*Cách 1* (của Đàm Khánh Hòa, 9A, PTTH chuyên Lương Văn Chánh, Phú Yên): Giả sử có $x, n \in \mathbb{Z}$ sao cho:

$$25x + 46 = n(n + 1) \iff 100x + 184 = 4n^2 + 4n \iff 100x + 185 = (2n + 1)^2.$$

Tức là $100x + 185$ là số chính phương $(1)$.

Mặt khác ta có: $100x + 185 = 5(20x + 37)$. Tức là $(100x + 185) \mathrel{\vdots} 5$ ($5$ là số nguyên tố) nhưng $\not\vdots\, 25$ (vì $20x + 37 \not\vdots\, 5\; \forall x \in \mathbb{Z}$).

Vậy $100x + 185$ không thể là số chính phương $(2)$.

$(1)$ mâu thuẫn với $(2)$ chứng tỏ rằng: không tồn tại $x \in \mathbb{Z}$ để số $25x + 46$ là tích của hai số nguyên liên tiếp.

*Cách 2:* Giả sử có $x, n \in \mathbb{Z}$ sao cho:

$$25x + 46 = n(n + 1) \iff 25x + 50 = n^2 + n + 4 \iff 25x + 50 = (n + 3)(n - 2) + 10. \quad (3)$$

Ta có $(n + 3) - (n - 2) = 5$ nên $n + 3$ và $n - 2$ hoặc cùng chia hết cho $5$, hoặc cùng không chia hết cho $5$. Song, trong cả hai trường hợp đều dẫn đến vế phải của $(3)$ không chia hết cho $25$, mà vế trái của $(3)$ lại luôn luôn chia hết cho $25$. Mâu thuẫn này cho thấy không tồn tại $x \in \mathbb{Z}$ để số $25x + 46$ là tích của hai số nguyên liên tiếp.

*Nhận xét (Tố Nguyên):* Nhiều học sinh THCS ở Hà Nội, Hải Phòng, Nghệ An, Thanh Hóa, Hải Hưng, Hà Tĩnh, Hà Tây đã gửi lời giải tốt cho bài toán này.

## Bài T2/201

**Đề bài:** Tìm các chữ số $x, y, z, t$ mà $\overline{xy} \cdot \overline{yz} = \overline{ztz}$ ($x \ne y, z \ne 0$).

**Lời giải:** Ta có $\overline{xy} \cdot \overline{yz} > 10x \cdot 10y = 100xy < 1000$, do đó $xy < 10$ $(1)$.

Vì $yz$ có tận cùng là $z$ nên $(y - 1)z \mathrel{\vdots} 10$. Ta có các trường hợp sau:

a) $z = 5$, $y$ lẻ, $\ne 1$. Do $(1)$ nên $y \in \{3, 5, 7, 9\}$. Với $y \in \{5, 7, 9\}$ thì $x = 1$. Với $y = 3$ thì $x \in \{1, 2, 3\}$. Bằng cách thử ta thấy tích $\overline{xy} \cdot \overline{y5}$ trong các trường hợp này đều không có dạng $\overline{5t5}$.

b) $y = 6$, $z$ chẵn. Theo $(1)$ thì điều này không xảy ra (vì $x \ge 1$, nếu $x = 1$ thì $16 \cdot \overline{6z} \ge 16 \cdot 62 = 992$ không thỏa dạng $\overline{ztz}$ với $z$ chẵn).

c) $y = 1$. Ta có $\overline{x1} \cdot \overline{1z} = \overline{ztz}$:

$$\iff 100x + 10(xz + 1) + z = 100z + 10t + z.$$

Nếu $x + 1 \le 9$ (tức $xz + 1 \le 9$) $\Rightarrow x = z \Rightarrow x = z = 2 \Rightarrow t = 5$. Vậy ta được bộ nghiệm $(2, 1, 2, 5)$.

Nếu $xz + 1 \ge 10$. Khi đó $xz + 1 = 10a + b$ ($a \ge 1$) và $z = x + a$. Vì $z > x$ nên $z \ge 4$. Ta có $zx + 1 = 10a + b \iff z^2 - za + 1 = 10a + b \iff \dfrac{z^2 - c}{10 + z} = a \in \mathbb{Z}$, ở đó $-1 \le c = b - 1 \le 8$.

Như vậy ta sẽ thử $z \in \{4, 5, \dots, 9\}$ sao cho $z^2 \equiv c \pmod{10 + z}$ với $-1 \le c \le 8$ $(2)$.

Ta có:
- Với $z = 4$: $16 \equiv 2 \pmod{14}$
- Với $z = 5$: $25 \equiv 10 \pmod{15}$
- Với $z = 6$: $36 \equiv 4 \pmod{16}$
- Với $z = 7$: $49 \equiv 15 \pmod{17}$
- Với $z = 8$: $64 \equiv 10 \pmod{18}$
- Với $z = 9$: $81 \equiv 5 \pmod{19}$

Từ bảng trên ta thấy $z = 4, 6, 9$ nghiệm đúng điều kiện $(2)$. Các giá trị của $x$ và $t$ tương ứng sẽ là $x = 3, 4, 5$; $t = 3, 5, 6$.

**Đáp số:** $(2, 1, 2, 5),\; (3, 1, 4, 3),\; (4, 1, 6, 5),\; (5, 1, 9, 6)$.

*Nhận xét (Đặng Hùng Thắng):* Đa số lời giải gửi đến chưa hoàn chỉnh (thiếu nghiệm hoặc thừa nghiệm); một vài bạn ở Thanh Hóa và Thái Bình giải đúng nhưng còn dài.

## Bài T3/201

**Đề bài:** Biết các cạnh của tam giác $ABC$ là $3$ số nguyên liên tiếp. Tìm độ dài các cạnh của tam giác nếu $3\widehat{A} + 2\widehat{B} = 180^\circ$.

**Lời giải:** Từ giả thiết suy ra $\widehat{C} = 2\widehat{A} + \widehat{B} \Rightarrow \widehat{C} > \widehat{A},\; \widehat{C} > \widehat{B}$. Do đó $AB > AC$, $AB > CB$.

Trên cạnh $AB$ lấy điểm $D$ sao cho $AD = AC$. Ta có:

$$\widehat{CDB} = 180^\circ - \widehat{ADC} = 180^\circ - \frac{180^\circ - \widehat{A}}{2} = 180^\circ - (\widehat{A} + \widehat{B}) = \widehat{C}.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/205/figures/fig-01-t3-201.svg' | relative_url }}" alt="Tam giác ABC với điểm D trên AB sao cho AD = AC">
  <figcaption>Minh họa Bài T3/201</figcaption>
</figure>

Từ đó $\triangle ABC \sim \triangle CBD \Rightarrow \dfrac{BC}{AB} = \dfrac{DB}{CB} \Rightarrow BC^2 = AB \cdot DB$, hay:

$$BC^2 = AB(AB - AC). \qquad (*)$$

Theo bài ra $AB - BC = 1$ hoặc $AB - BC = 2$.

a) Nếu $AB - BC = 1 \Rightarrow AB = BC + 1$ và $AC = CB - 1$. Thay vào $(*)$ ta có:

$$BC^2 - 2BC - 2 = 0.$$

Phương trình này không có nghiệm nguyên.

b) Nếu $AB - CB = 2 \Rightarrow AB = CB + 2$ và $AC = CB + 1$. Thay vào $(*)$ ta có:

$$BC^2 - BC - 2 = 0 \implies \left[\begin{array}{l} BC = 2 \\ BC = -1 \text{ (loại)}. \end{array}\right.$$

Do đó $BC = 2$, $AC = 3$, $AB = 4$.

*Nhận xét (Vũ Kim Thủy):* Nhiều bạn học sinh ở Phú Yên, Nghệ An, Thanh Hóa, Hải Hưng, Vĩnh Phú, Hà Bắc, Hà Nội đã có lời giải gọn và tốt; nhiều bạn khác giải đúng nhưng viết dài dòng.

## Bài T4/201

**Đề bài:** Cho $p$ là một số nguyên dương lẻ khác $5$, $d$ là một số nguyên dương khác $2, p, p + 8$. Chứng minh rằng từ tập hợp $M = \{2, p, p + 8, d\}$ có thể tìm được ít nhất $3$ cặp $(a, b)$ khác nhau trong đó $a, b$ là các phần tử khác nhau thuộc tập hợp $M$ sao cho $ab - 1$ không là bình phương của một số nguyên. Quy ước cặp $(a, b)$ và cặp $(b, a)$ là như nhau.

**Lời giải** *(của Phạm Huy Tùng 8A, Bế Văn Đàn, Đống Đa, Hà Nội; Lê Anh Vũ 10CT, Quốc Học, Huế)*:

- Trước hết ta chọn được cặp $(p, p + 8)$. Thật vậy, nếu $p(p + 8) - 1 = m^2 \Rightarrow (p + 4 - m)(p + 4 + m) = 17 \Rightarrow \begin{cases} p + 4 - m = 1 \\ p + 4 + m = 17 \end{cases}$, suy ra $p = 5$, trái giả thiết.

- Từ hai cặp $(2, p)$ và $(2, p + 8)$ ta luôn chọn được ít nhất một cặp. Thật vậy, nếu trái lại thì $2p - 1 = y^2$, $2(p + 8) - 1 = x^2 \Rightarrow x^2 - y^2 = 16 \iff (x - y)(x + y) = 16$. Vì $x - y$, $x + y$ cùng tính chẵn lẻ và $x - y < x + y$ nên $\begin{cases} x - y = 2 \\ x + y = 8 \end{cases} \Rightarrow p = 5$ (loại).

- Từ $3$ cặp $(2, d)$, $(p, d)$ và $(p + 8, d)$ ta luôn chọn được ít nhất một cặp. Thật vậy, nếu trái lại thì:

$$\begin{cases} 2d - 1 = a^2 \\ pd - 1 = b^2 & (*) \\ (p + 8)d - 1 = c^2. & (**) \end{cases}$$

Vì $2d - 1$ là số chính phương lẻ suy ra $2d - 1 \equiv 1 \pmod 4 \Rightarrow d$ lẻ. Từ $(*)$ và $(**)$ suy ra $b$ chẵn, $c$ chẵn, $b < c$. Đặt $b = 2b_1$, $c = 2c_1$, ta có:

$$8d = 4(c_1 - b_1)(c_1 + b_1) \iff 2d = (c_1 - b_1)(c_1 + b_1) = c_1^2 - b_1^2.$$

Dễ thấy hiệu hai số chính phương chia cho $4$ có dư $0, 1$ hoặc $3$. Vì $d$ lẻ nên $2d \equiv 2 \pmod 4$. Mâu thuẫn. $\Rightarrow$ Đpcm.

*Nhận xét (Đặng Hùng Thắng):* Có nhiều bạn ở Việt Trì, Hải Hưng, Nghệ An, Hải Phòng, Thanh Hóa gửi lời giải tốt.

## Bài T5/201

**Đề bài:** Cho $\alpha \ge \sqrt{2}$ và $q > 0$. Chứng minh rằng $(q^\alpha + q^{-\alpha})^2 \ge 2(q^2 + q^{-2})$.

**Lời giải** *(của Nguyễn Minh Thọ, Vũ Huy Phương, Nguyễn Mạnh Thắng, Đinh Khâm, Nguyễn Thái Hà)*:

Không mất tính tổng quát, coi $q \ge 1$. Viết bất đẳng thức đã cho dưới dạng:

$$(q^\alpha - q^{-\alpha})^2 \ge 2(q - q^{-1})^2 \iff q^\alpha - q^{-\alpha} \ge \sqrt{2}\left(q - \frac{1}{q}\right). \qquad (1)$$

Xét hàm số $f(q) = q^\alpha - q^{-\alpha} - \sqrt{2}\left(q - \dfrac{1}{q}\right)$ với $q \ge 1$. Ta có:

$$f'(q) = \frac{1}{q}\left[\alpha(q^\alpha + q^{-\alpha}) - \sqrt{2}\left(q + \frac{1}{q}\right)\right].$$

Vì $\alpha \ge \sqrt{2}$ và $q \ge 1$ nên:

$$f'(q) \ge \frac{\sqrt{2}}{q}\left[(q^\alpha + q^{-\alpha}) - \left(q + \frac{1}{q}\right)\right] = \frac{\sqrt{2}}{q}\left[(q^\alpha - q) + \frac{q - q^\alpha}{q^{\alpha + 1}}\right] = \frac{\sqrt{2}}{q}(q^\alpha - q)\left(1 - \frac{1}{q^{\alpha + 1}}\right) \ge 0.$$

Vậy $f(q)$ là hàm đồng biến trong $[1, +\infty)$. Do đó $f(q) \ge f(1) = 0$ (đpcm). *(Nguyễn Văn Mậu)*

## Bài T6/201

**Đề bài:** Xét hàm số $P: \mathbb{R} \to \mathbb{R}$ thỏa mãn: Nếu $Q(x)$ là đa thức với hệ số thực có bậc $\ge 2$ thì $P(Q(x))$ cũng là một đa thức. Chứng minh rằng $P$ là một đa thức.

**Lời giải** *(của Nguyễn Thái Hà, 10M Marie-Curie, Hà Nội)*:

Xét đa thức $Q(x) = x^2$. Từ giả thiết của bài ra ta có $P(x^2)$ là đa thức. Đặt:

$$P(x^2) = a_k x^k + a_{k-1} x^{k-1} + \dots + a_1 x + a_0.$$

Dễ thấy, hàm số (biến $x$) $P(x^2)$ là hàm chẵn trên $\mathbb{R}$. Do đó $a_i = 0$ với mọi $i$ lẻ thuộc $\{0; 1; 2; \dots; k\}$. Từ đó suy ra $P(x)$ là đa thức trên $[0, +\infty)$.

Tương tự, từ việc xét đa thức $Q(x) = -x^2$ ta được $P(x)$ là đa thức trên $(-\infty; 0]$.

Như vậy, tồn tại các đa thức $R(x)$ và $S(x)$ sao cho:

$$P(x) = \begin{cases} R(x) & \text{nếu } x \ge 0 \\ S(x) & \text{nếu } x < 0. \end{cases} \qquad (1)$$

Chọn $Q(x) = x^3$, ta được $P(x^3)$ là đa thức. Đặt $T(x) = P(x^3)$. Mặt khác, từ $(1)$ có:

$$T(x) = R(x^3)\; \forall x \ge 0 \quad \text{và} \quad T(x) = S(x^3)\; \forall x \le 0.$$

Suy ra $R(x^3) \equiv T(x) \equiv S(x^3)$. Do đó $R(x) \equiv S(x)$, và điều này chứng tỏ $P(x)$ là đa thức (đpcm).

*Nhận xét (Nguyễn Khắc Minh):* Bạn Vũ Thị Bích Hà (11C, Chuyên Thái Bình) cũng có lời giải đúng.

## Bài T7/201

**Đề bài:** Tìm một hàm số $f(x)$, xác định với mọi giá trị thực của $x$, sao cho với $x$ bất kì $f(f(x)) = -x$ và $f(x)$ nhận giá trị nguyên khi $x$ nguyên.

**Lời giải** *(theo Nguyễn Thái Hà 10M Marie-Curie Hà Nội, Nguyễn Huy Hoàng 11B Chuyên Vĩnh Lạc, Vĩnh Phú và Lê Anh Vũ 10CT Quốc Học, Huế)*:

Với mỗi $n \in \mathbb{N}$ kí hiệu $E_n$ là nửa khoảng $(n; n + 1]$. Dễ thấy, với mỗi $x \in \mathbb{R}^+$ đều tồn tại duy nhất $n \in \mathbb{N}$ sao cho $x \in E_n$. Xét hàm $f(x)$ được xác định bởi:

$$f(x) = \begin{cases} x + 1 & \text{nếu } x \in E_n \text{ với } n \text{ chẵn} \\ -x + 1 & \text{nếu } x \in E_n \text{ với } n \text{ lẻ} \\ 0 & \text{nếu } x = 0 \\ -f(-x) & \text{nếu } x < 0. \end{cases}$$

Ta sẽ chứng minh hàm $f(x)$ thỏa tất cả các điều kiện của đề bài. Thật vậy, trước hết, dễ thấy $f(x)$ xác định trên $\mathbb{R}$ và $f(x)$ nhận giá trị nguyên khi $x$ nguyên. Tiếp theo, ta chứng minh $f(f(x)) = -x\; \forall x \in \mathbb{R}$.

- Với $x = 0$ hiển nhiên có đpcm.
- Với $x > 0$ ta có:
  - Nếu $x \in E_n$ với $n$ chẵn thì $x + 1 \in E_{n+1}$ và $n + 1$ lẻ. Do đó: $f(f(x)) = f(x + 1) = -(x + 1) + 1 = -x$.
  - Nếu $x \in E_n$ với $n$ lẻ thì $-x + 1 < 0$ và $x - 1 \in E_{n-1}$, $n - 1$ chẵn. Do đó: $f(f(x)) = f(-x + 1) = -f(x - 1) = -(x - 1 + 1) = -x$.
- Với $x < 0$ thì $-x > 0$ và do đó $f(f(-x)) = -(-x) = x$. Mặt khác, từ công thức xác định $f(x)$ dễ thấy $f(x)$ là hàm lẻ trên $\mathbb{R}$. Bởi vậy:

$$f(f(x)) = f(-f(-x)) = -f(f(-x)) = -x.$$

*(Nguyễn Khắc Minh)*

## Bài T8/201

**Đề bài:** Kí hiệu $l_a, l_b, l_c$ là độ dài các đường phân giác trong được kẻ tới các cạnh tương ứng $a, b, c$ của tam giác. Chứng minh:

a) $\dfrac{a}{l_b + l_c} + \dfrac{b}{l_c + l_a} + \dfrac{c}{l_a + l_b} \ge \sqrt{3}$;

b) $\dfrac{l_a}{b + c} + \dfrac{l_b}{c + a} + \dfrac{l_c}{a + b} \le \dfrac{3}{4}\sqrt{3}$.

**Lời giải:** Do hàm số $\cos x$ lồi (lõm lên trên) trên đoạn $\left[0; \dfrac{\pi}{2}\right]$ và trong $\triangle ABC$, $0 < \dfrac{A}{2}, \dfrac{B}{2}, \dfrac{C}{2} < \dfrac{\pi}{2}$ nên:

$$\cos\frac{A}{2} + \cos\frac{B}{2} + \cos\frac{C}{2} \le 3\cos\frac{\pi}{6} = \frac{3\sqrt{3}}{2}$$

(dấu "$=$" xảy ra khi và chỉ khi $\triangle ABC$ đều).

Mặt khác áp dụng công thức $S = \dfrac{1}{2}bc\sin A$ và $\sin A = 2\sin\dfrac{A}{2}\cos\dfrac{A}{2}$ ta dễ dàng có:

$$\cos\frac{A}{2} = \frac{l_a}{2}\left(\frac{1}{b} + \frac{1}{c}\right), \quad \cos\frac{B}{2} = \frac{l_b}{2}\left(\frac{1}{c} + \frac{1}{a}\right), \quad \cos\frac{C}{2} = \frac{l_c}{2}\left(\frac{1}{a} + \frac{1}{b}\right). \qquad (1)$$

Suy ra:

$$\frac{l_b + l_c}{a} + \frac{l_c + l_a}{b} + \frac{l_a + l_b}{c} = 2\left(\cos\frac{A}{2} + \cos\frac{B}{2} + \cos\frac{C}{2}\right) \le 3\sqrt{3}.$$

Suy ra:

$$9 \le \left(\frac{l_b + l_c}{a} + \frac{l_c + l_a}{b} + \frac{l_a + l_b}{c}\right)\left(\frac{a}{l_b + l_c} + \frac{b}{l_c + l_a} + \frac{c}{l_a + l_b}\right) \le 3\sqrt{3}\left(\frac{a}{l_b + l_c} + \frac{b}{l_c + l_a} + \frac{c}{l_a + l_b}\right),$$

và ta có đpcm ở a).

Từ các công thức $(1)$, ta lại có:

$$\frac{l_a}{b + c} + \frac{l_b}{c + a} + \frac{l_c}{a + b} = \frac{2bc\cos\dfrac{A}{2}}{(b + c)^2} + \frac{2ca\cos\dfrac{B}{2}}{(c + a)^2} + \frac{2ab\cos\dfrac{C}{2}}{(a + b)^2} \le \frac{1}{2}\left(\cos\frac{A}{2} + \cos\frac{B}{2} + \cos\frac{C}{2}\right) \le \frac{1}{2} \cdot \frac{3\sqrt{3}}{2} = \frac{3}{4}\sqrt{3}$$

(đpcm ở b, vì ta luôn có $(x + y)^2 \ge 4xy$). Đồng thời ta cũng đã chứng minh dấu "$=$" trong a) và b) đều xảy ra được khi $\triangle ABC$ đều.

*Nhận xét (Đặng Viễn):* Hầu hết các bạn đều giải theo hướng trên; nhiều bạn ở Thanh Hóa, Hải Phòng, Sơn Tây, Vinh, Ninh Bình, Hải Hưng, Đà Nẵng có lời giải tốt.

## Bài T9/201

**Đề bài:** Trên parabol $\mathcal{P}: y = x^2$ ta lấy $6$ điểm $A_1, A_2, A_3, A_4, A_5, A_6$. $A_1 A_5$ cắt $A_2 A_4$ tại $\alpha$, $A_2 A_6$ cắt $A_3 A_5$ tại $\beta$, $A_3 A_4$ cắt $A_6 A_1$ tại $\gamma$. Chứng minh rằng $\alpha, \beta, \gamma$ thẳng hàng.

**Lời giải:** Kí hiệu $l_{ij} = l_{ij}(x, y) = 0$ là phương trình đường thẳng qua $A_i, A_j$ ($i, j = 1, 2, 3, 4, 5, 6$ sao cho $i \ne j$). Đặt:

$$P(x, y) = l_{15} l_{26} l_{34} + k l_{16} l_{24} l_{35}$$

trong đó $k$ là một số tùy chọn. Đây là một đa thức bậc $3$ đối với $x, y$ và với mọi điểm $A_i(x_i, y_i)$ thuộc $\mathcal{P}$ ta đều có $P(x_i, y_i) = 0$ ($i = 1; 2; 3; 4; 5; 6$). Bây giờ, ta lấy điểm $A_0(x_0, y_0)$ nào đó trên $\mathcal{P}$ sao cho $A_0 \ne A_i$ ($i = 1, 2, 3, 4, 5, 6$), đồng thời cho $k$ lấy giá trị:

$$k_0 = \left.\frac{-l_{15} \cdot l_{26} \cdot l_{34}}{l_{16} \cdot l_{24} \cdot l_{35}}\right|_{\substack{x = x_0 \\ y = y_0}}.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/205/figures/fig-02-t9-201.svg' | relative_url }}" alt="Parabol y = x^2 với 6 điểm A1..A6 và đường thẳng Pascal đi qua alpha, beta, gamma">
  <figcaption>Minh họa Bài T9/201 — Định lí Pascal trên parabol $y = x^2$</figcaption>
</figure>

Hiển nhiên ta có $P(x_0, y_0) = 0$. Như vậy, ta có $7$ điểm thuộc $\mathcal{P}$ sao cho $P(x, y) = 0$ $(1)$. Thế $y$ bằng $x^2$ vào vế trái của $(1)$, ta có $P(x, x^2) = 0$. Đây là một phương trình đa thức nguyên bậc $6$ đối với $x$ thỏa mãn với $7$ giá trị khác nhau của $x$ nên $P(x, x^2) \equiv 0$, hay mọi điểm thuộc $\mathcal{P}$ đều thỏa mãn $P(x, y) = 0$.

Lại coi $P(x, y)$ là một đa thức nguyên biến $y$, ta có thể viết:

$$P(x, y) = (y - x^2) Q(x, y) + R(x) \qquad (2)$$

trong đó $Q(x, y)$ là thương và $R(x)$ là phần dư. Mọi điểm của $\mathcal{P}: y - x^2 = 0$ đều thỏa mãn $P(x, y) = 0$ nên $R(x) \equiv 0$, hay $(2)$ trở thành $P(x, y) = (y - x^2) Q(x, y)$.

Do $P(x, y)$ là đa thức bậc $3$ đối với $x, y$ nên $Q(x, y)$ là một đa thức bậc nhất đối với $x, y$, hay có dạng $ax + by + c$, và $P(x, y) = (y - x^2)(ax + by + c)$. Các điểm $\alpha, \beta, \gamma$ không thuộc $\mathcal{P}$ nên tại đó $y - x^2 \ne 0$, suy ra $ax + by + c = 0$, hay chúng thuộc đường thẳng $ax + by + c = 0$ (đpcm).

*Nhận xét (Đặng Viễn):* 1. Bài toán vẫn đúng với mọi hình cônic. 2. Có $5$ bạn giải bài này và giải đúng.

## Bài T10/201

**Đề bài:** Tứ diện $OABC$ vuông ở $O$ có đường cao $OH$ cố định, còn các đỉnh $A, B, C$ chuyển động. Gọi $A', B'$ và $C'$ lần lượt là hình chiếu của $H$ trên $OA, OB$ và $OC$. Chứng minh rằng $6$ điểm $A, B, C, A', B', C'$ cùng nằm trên một mặt cầu và mặt cầu này luôn luôn đi qua hai điểm cố định.

**Lời giải:** Từ các tam giác $OAH, OBH$ và $OCH$ vuông ở $H$, ta có:

$$\overline{OA} \cdot \overline{OA'} = \overline{OB} \cdot \overline{OB'} = \overline{OC} \cdot \overline{OC'} = \overline{OH}^2 = h^2 \quad (\text{đặt } \overline{OH} = h). \qquad (1)$$

Qua bốn điểm $A, B, C$ và $A'$ không đồng phẳng có một mặt cầu $(\mathcal{C})$ duy nhất. Mặt cầu này chứa đường tròn $(AA'B)$ nên cũng đi qua $B'$ vì $ABB'A'$ là một tứ giác nội tiếp. Cũng vậy $(\mathcal{C})$ chứa đường tròn $(AA'C)$ nên đi qua $C'$. Tóm lại, $6$ điểm $A, B, C, A', B'$ và $C'$ cùng nằm trên một mặt cầu $(\mathcal{C})$ nào đó. $(\mathcal{C})$ thay đổi vì các điểm $A, B$ và $C$ chuyển động trên mặt phẳng $(\pi)$ vuông góc với $OH$ ở $H$.

Gọi $P$ và $Q$ là hai giao điểm của $(\mathcal{C})$ và đường thẳng $OH$, $D = (AH) \cap (BC)$ và $E$ là giao điểm thứ hai của $(\mathcal{C})$ với đường thẳng $AH$, thế thì ta được:

$$\overline{OP} \cdot \overline{OQ} = \overline{OA} \cdot \overline{OA'} = h^2 = \mathcal{P}_{O/(\mathcal{C})}, \qquad (2)$$

$$\overline{HP} \cdot \overline{HQ} = \overline{HA} \cdot \overline{HE} = \mathcal{P}_{H/(\mathcal{C})}, \qquad (3)$$

trong đó $\mathcal{P}_{M/(\mathcal{C})}$ là phương tích của điểm $M$ đối với mặt cầu $(\mathcal{C})$.

Dễ dàng chứng minh được rằng $H$ là trực tâm của tam giác $ABC$ và $E$ đối xứng với $H$ qua $BC$, nghĩa là $\overline{HE} = 2\overline{HD}$, do đó:

$$\overline{HP} \cdot \overline{HQ} = 2\overline{HA} \cdot \overline{HD}. \qquad (4)$$

Lại vì tam giác $OAD$ vuông ở $O$, nên ta được:

$$\overline{HA} \cdot \overline{HD} = -\overline{OH}^2 = -h^2. \qquad (5)$$

Suy ra:

$$\overline{HP} \cdot \overline{HQ} = -2h^2 = \mathcal{P}_{H/(\mathcal{C})} \iff (\overline{OP} - \overline{OH})(\overline{OQ} - \overline{OH}) = -2\overline{OH}^2. \qquad (6)$$

Sau khi thay $\overline{OH} = h$ và $\overline{OP} \cdot \overline{OQ} = h^2$ vào $(6)$, ta được:

$$\overline{OP} + \overline{OQ} = 4\overline{OH} = 4h. \qquad (7)$$

Các hệ thức $(2)$ và $(7)$ chứng tỏ rằng $\overline{OP} = x_1$ và $\overline{OQ} = x_2$ là hai nghiệm dương phân biệt của phương trình bậc hai sau đây:

$$x^2 - 4hx + h^2 = 0. \qquad (8)$$

Phương trình này cho ta $2$ nghiệm $x_{1,2} = h(2 \mp \sqrt{3})$. Các hệ thức:

$$\begin{cases} \overline{OP} = (2 - \sqrt{3})\overline{OH} \\ \overline{OQ} = (2 + \sqrt{3})\overline{OH} \end{cases}$$

chứng tỏ rằng $P$ và $Q$ là hai điểm cố định. Đó là đpcm.

*Nhận xét (Nguyễn Đăng Phát):* Chưa có lời giải nào thật hoàn chỉnh; lời giải tương đối đạt hơn cả là của Đào Thu Hương và Phạm Đình Trường (10 chuyên toán Trần Phú, Hải Phòng); bạn Nguyễn Thái Hà (10M Marie-Curie, Hà Nội) giải đúng song trình bày còn quá tắt.

## Bài L1/201

**Đề bài:** Một mạch điện gồm một nguồn điện (suất điện động $E_0$, điện trở trong $r$) và $3$ điện trở $x, y, z$.

a) Trong $3$ cách mắc sau đây: $3$ điện trở nối tiếp nhau, $3$ điện trở song song, $2$ điện trở $y$ và $z$ song song nhau rồi nối tiếp với $x$, người ta đều thấy công suất tiêu thụ bởi $z$ là không đổi. Hãy tính $y, z$, tỉ số $\dfrac{E_0}{I_0}$ ($I_0$ là cường độ dòng điện qua $z$) theo $r$ và $x$.

b) Áp dụng số: Cho $r = 1\,\Omega$; $x = 2\,\Omega$; $I_0 = 5\,\text{A}$, tính $y, z, E_0$.

**Lời giải:** Vì $z$ không đổi, trong $3$ cách mắc công suất tiêu thụ đều bằng $P_0 = U_0 I_0 = \dfrac{U_0^2}{z}$; vậy $U_0$ và $I_0$ cũng không đổi và tỉ số $E = \dfrac{E_0}{I_0}$ cũng không đổi.

- Khi $x, y, z$ nối tiếp nhau thì $E_0 = I_0(r + x + y + z) \Rightarrow E = r + x + y + z$ $(1)$.
- Khi $x, y, z$ song song nhau, hiệu điện thế chung của mạch $U_0 = z I_0$ và dòng điện chính là:

$$I = I_0 + \frac{I_0 z}{y} + \frac{I_0 z}{x},$$

từ đó $E_0 = I_0 r\left(1 + \dfrac{z}{y} + \dfrac{z}{x}\right) + I_0 z \Rightarrow E = r + \dfrac{rz}{y} + \dfrac{rz}{x} + z$ $(2)$.

- Khi $(y \parallel z)$ nối tiếp với $x$, hiệu điện thế chung của $y$ và $z$ là $U_0 = z I_0$; dòng điện chính:

$$I = \frac{z I_0}{y} + I_0 = I_0\left(1 + \frac{z}{y}\right);$$

ta có $E_0 = I_0\left(1 + \dfrac{z}{y}\right)(r + x) + z I_0 \Rightarrow E = r + x + \dfrac{rz}{y} + \dfrac{xz}{y} + z$ $(3)$.

Từ $(1), (2), (3)$ suy ra:

$$y = \frac{x(r + x)}{r}, \qquad z = \frac{x^2(r + x)}{r^2}, \qquad \frac{E_0}{I_0} = E = \frac{(x^2 + rx + r^2)(r + x)}{r^2}.$$

Với $r = 1\,\Omega$, $x = 2\,\Omega$, $I_0 = 5\,\text{A}$ ta có $y = 6\,\Omega$; $z = 12\,\Omega$ và $E_0 = 105\,\text{V}$.

*Nhận xét (OK):* Có $42$ em gửi bài giải, trong đó $33$ em giải đúng.

## Bài L2/201

**Đề bài:** Chùm tia tới một kính hiển vi song song với trục chính, sau khi qua kính hiển vi, hội tụ tại $F$ trên trục chính sau kính mắt ($F$ gọi là tiêu điểm sau của hệ "kính vật – kính mắt"). Mắt người quan sát đặt tại $M$ trên trục chính ở trước $F$ một đoạn $a$ để quan sát một vật phẳng cực nhỏ $AB$ đặt trước kính vật sao cho ảnh của $AB$ mà mắt nhìn thấy ở cách mắt một đoạn $l$ (xem hình). Hãy chứng minh là độ bội giác thu được là:

$$G = \frac{\Delta \text{Đ}}{f_1 f_2}\left(1 + \frac{a}{l}\right).$$

$\text{Đ}$ là khoảng nhìn rõ ngắn nhất của mắt người quan sát, $\Delta$ là độ dài quang học của kính hiển vi (khoảng cách từ tiêu điểm ảnh của kính vật đến tiêu điểm vật của kính mắt), $f_1$ và $f_2$ lần lượt là tiêu cự của kính vật và của kính mắt. Từ đó suy ra có mấy trường hợp mà độ bội giác sẽ bằng $\dfrac{\Delta \text{Đ}}{f_1 f_2}$?

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/205/figures/fig-03-l2-201.svg' | relative_url }}" alt="Sơ đồ đường đi tia sáng qua kính hiển vi Bài L2/201">
  <figcaption>Minh họa Bài L2/201 — Đường đi tia sáng qua kính hiển vi</figcaption>
</figure>

**Hướng dẫn giải:** Vẽ $2$ tia sáng đi từ $B$, một tia song song với trục chính và một tia qua $O_1$, đi qua kính vật và kính mắt, $2$ tia ló khỏi kính mắt có đường kéo dài cắt nhau tại $B''$. Dựa vào công thức tính độ bội giác:

$$G = \frac{\alpha'}{\alpha} \quad \text{với } \alpha = \frac{AB}{\text{Đ}},\quad \alpha' = \frac{A''B''}{l}.$$

Dựa vào các tam giác đồng dạng suy ra:

$$\alpha' = \frac{l + a}{l} \cdot \frac{\Delta}{f_1 f_2} \cdot AB.$$

Từ đó rút ra:

$$G = \frac{\Delta \text{Đ}}{f_1 f_2}\left(1 + \frac{a}{l}\right).$$

$G$ có giá trị $\dfrac{\Delta \text{Đ}}{f_1 f_2}$ trong hai trường hợp là $a = 0$ (mắt đặt tại tiêu điểm $F$) và $l = \infty$ (ngắm chừng ở vô cực; bản in gốc viết nhầm $l = 0$).

*Nhận xét (MT):* Có $7$ bài giải đúng, đặc biệt $2$ em có lời giải tốt là Vũ Thị Bích Hà (11C, Chuyên Thái Bình) và Trần Hồng Quang (12A, PT dân lập Xuân Hòa, Mê Linh, Vĩnh Phú).
