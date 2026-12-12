---
layout: thtt_article
title: "Giải bài kỳ trước (Các bài của Số 474)"
slug: giai-bai-ky-truoc-474
section: "Giải bài kỳ trước"
author: "Ban Biên tập & Cộng tác viên"
issue: 478
month: "04"
year: 2017
magazine_pages: "18-26"
pages: [20, 21, 22, 23, 24, 25, 26, 27, 28]
lang: vi
permalink: /thtt/478/giai-bai-ky-truoc-474/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/478/photos/header-giai-bai-ky-truoc.webp' | relative_url }}" alt="Mục Giải bài kỳ trước">
</figure>

## Bài T1/474

*Chứng minh rằng không tồn tại hai số tự nhiên $a$ và $b$ lớn hơn $1$ và nguyên tố cùng nhau sao cho $a^{2007} + b^{2007}$ chia hết cho $a^{2006} + b^{2006}$.*

**Lời giải (Việt Hải).** Giả sử tồn tại $a, b > 1$ nguyên tố cùng nhau sao cho $a^{2007} + b^{2007} = (a^{2006} + b^{2006})k$ với $k \in \mathbb{Z}, k > 1$. Do tính đối xứng, giả sử $a > b$. Từ đẳng thức trên ta có:

$$a^{2006}(a - k) = b^{2006}(k - b). \tag{1}$$

Nếu $a \le k$ thì $k \le b \Rightarrow a \le b$ (vô lí). Do đó $a > k > b\ (2)$. Vì $(a, b) = 1$ nên $(a^{2006}, b^{2006}) = 1$; từ $(1)$ suy ra $a^{2006} \mid (k - b)$. Vì $k - b > 0$ nên $k - b \ge a^{2006} \Rightarrow k > a^{2006} > a$, mâu thuẫn với $(2)$. Vậy không tồn tại hai số tự nhiên $a, b$ thỏa mãn bài toán.

*Cách giải khác:* Từ $a^{2007} + b^{2007} = a(a^{2006} + b^{2006}) + b^{2006}(b - a)$ và $(b^{2006}, a^{2006} + b^{2006}) = 1$ suy ra $(a^{2006} + b^{2006}) \mid (b - a)$, mâu thuẫn vì $0 < |b - a| < a^{2006} + b^{2006}$.

## Bài T2/474

*Tìm các số nguyên tố $a, b, c, d, e$ sao cho $a^4 + b^4 + c^4 + d^4 + e^4 = abcde$.*

**Lời giải (Nguyễn Xuân Bình).** Với mọi số tự nhiên $n$:
1. $5 \mid n^4 \Leftrightarrow 5 \mid n$.
2. Nếu $5 \nmid n$ thì $n^4 \equiv 1 \pmod{5}$ (vì $1^4, 2^4, 3^4, 4^4$ đều chia $5$ dư $1$).

Nếu không có số nào trong $a, b, c, d, e$ chia hết cho $5$ thì vế trái chia hết cho $5$, suy ra $5 \mid abcde$, vô lí. Do đó có ít nhất một số bằng $5$, giả sử $a = 5$. Khi đó $5^4 + b^4 + c^4 + d^4 + e^4 = 5bcde$, suy ra $5 \mid (b^4 + c^4 + d^4 + e^4)$. Vì mỗi số $b^4, c^4, d^4, e^4$ chia $5$ dư $0$ hoặc $1$, tổng của bốn số chia hết cho $5$ khi và chỉ khi cả bốn số đều chia hết cho $5$. Do là các số nguyên tố nên $b = c = d = e = 5$. Thử lại: $5 \cdot 5^4 = 5^5$ (đúng).

Vậy $a = b = c = d = e = 5$.

## Bài T3/474

*Cho $f(x) = a^{2016}x^2 + bx + a^{2016}c - 1\ (a, b, c \in \mathbb{Z})$. Giả sử phương trình $f(x) = -2$ có hai nghiệm nguyên dương. Chứng minh rằng $A = \dfrac{f^2(1) + f^2(-1)}{2}$ là một hợp số.*

**Lời giải (Nguyễn Anh Dũng).** Phương trình $f(x) = -2$ tương đương với $a^{2016}x^2 + bx + a^{2016}c + 1 = 0\ (1)$, có hai nghiệm nguyên dương $x_1, x_2$. Theo định lý Viète:

$$x_1 x_2 = c + \frac{1}{a^{2016}} \in \mathbb{Z} \Rightarrow a^{2016} = 1 \Rightarrow f(x) = x^2 + bx + c - 1.$$

Do đó $f(1) = b + c$, $f(-1) = -b + c$, và từ $(1)$ có $x_1 + x_2 = -b,\ x_1 x_2 = c + 1$. Suy ra:

$$A = \frac{(b + c)^2 + (-b + c)^2}{2} = b^2 + c^2 = (x_1 + x_2)^2 + (x_1 x_2 - 1)^2 = (x_1^2 + 1)(x_2^2 + 1).$$

Vì $x_1, x_2 \in \mathbb{Z}^+$ nên $x_1^2 + 1 \ge 2$ và $x_2^2 + 1 \ge 2$, suy ra $A$ là hợp số.

## Bài T4/474

*Cho tam giác $ABC$ với $(I)$ là đường tròn nội tiếp, $D$ là tiếp điểm của $(I)$ và $BC$. Đường thẳng qua $D$ vuông góc với $AI$ theo thứ tự cắt $IB, IC$ tại $P, Q$. Chứng minh rằng $B, C, P, Q$ cùng thuộc một đường tròn có tâm thuộc $AD$.*

**Lời giải (Nguyễn Thanh Hồng).** Ta sử dụng hai bổ đề (bạn đọc tự chứng minh):

- *Bổ đề 1:* Nếu $(I)$ tiếp xúc $CA, AB$ tại $E, F$ và $K = BI \cap EF$ thì $\widehat{BKC} = 90^\circ$.
- *Bổ đề 2:* Cho hai đường thẳng $\Delta, \Delta'$ và hai bộ ba đường thẳng đôi một song song $(a, b, c)$ cắt $\Delta$ tại $A, B, C$ và $(a', b', c')$ cắt $\Delta'$ tại $A', B', C'$. Đặt $X = a \cap a',\ Y = b \cap b',\ Z = c \cap c'$. Nếu $\dfrac{\overline{AB}}{\overline{AC}} = \dfrac{\overline{A'B'}}{\overline{A'C'}}$ thì $X, Y, Z$ thẳng hàng.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/478/figures/hinh-10-t4-474.svg' | relative_url }}" alt="Hình vẽ bài T4/474">
  <figcaption>Minh họa lời giải bài T4/474: tứ giác $BCPQ$ nội tiếp đường tròn tâm $S \in AD$.</figcaption>
</figure>

Gọi $M = BI \cap EF,\ N = CI \cap EF$. Theo Bổ đề 1, $\widehat{BMC} = 90^\circ = \widehat{BNC}$ nên $B, C, M, N$ đồng viên. Vì $PQ \parallel EF \equiv MN$ nên $B, C, P, Q$ cùng thuộc một đường tròn $(1)$.

Gọi $S$ là tâm đường tròn $(BCPQ)$; $X, Y$ lần lượt là hình chiếu của $S$ trên $BI, CI$; $Z, T$ là hình chiếu của $A$ trên $BI, CI$; $H, K$ là giao điểm của $BI, CI$ với $DF, DE$. Theo Bổ đề 1, $T \in DF,\ Z \in DE$. Kết hợp $IB \perp DF,\ IC \perp DE$ suy ra tứ giác $HKZT$ nội tiếp, nên $\widehat{BZD} = \widehat{HZK} = \widehat{KTH} = \widehat{QTD}$. Từ $(1)$ có $\widehat{ZBD} = \widehat{PBC} = \widehat{CQP} = \widehat{TQD}$. Vậy $\triangle BDZ \sim \triangle QDT$.

Chú ý $H, K$ là hình chiếu của $D$ trên $BZ, CT$ và $X, Y$ là trung điểm $BP, CQ$, suy ra $\dfrac{\overline{XZ}}{\overline{XH}} = \dfrac{\overline{YT}}{\overline{YK}}$. Kết hợp $XS \parallel ZA \parallel HD$ và $SY \parallel TA \parallel DK$, theo Bổ đề 2 suy ra $S, A, D$ thẳng hàng $(2)$. Từ $(1)$ và $(2)$ có đpcm.

## Bài T5/474

*Tìm tất cả các số thực $k$ sao cho với mọi $a, b, c \ge 0$ ta luôn có bất đẳng thức*

$$[a + k(b - c)][b + k(c - a)][c + k(a - b)] \le abc.$$

**Lời giải (Trần Hữu Nam).** Rõ ràng $k = 0$ thỏa mãn. Xét hai trường hợp:

- *Trường hợp $k > 0$:* Chọn $c = 0$, ta có $(a + kb)(b - ka)k(a - b) \le 0$ với mọi $a, b \ge 0$, suy ra $(b - ka)(a - b) \le 0\ (\forall a, b \ge 0)$. Chọn $a = 2, b = k + 1$ được $(1 - k)^2 \le 0 \Rightarrow k = 1$.
- *Trường hợp $k < 0$:* Đặt $k' = -k > 0$ và hoán vị $b \leftrightarrow c$, bất đẳng thức trở thành $[a + k'(b - c)][b + k'(c - a)][c + k'(a - b)] \le abc$. Theo trên ta được $k' = 1 \Rightarrow k = -1$.

Chứng minh $k = 1$ và $k = -1$ thỏa mãn, tức chứng minh $(a + b - c)(b + c - a)(c + a - b) \le abc$ với mọi $a, b, c \ge 0$. Giả sử $a \ge b \ge c$. Khi đó $a + b - c \ge 0,\ c + a - b \ge 0$:
- Nếu $b + c - a \le 0$ thì vế trái $\le 0 \le abc$.
- Nếu $b + c - a \ge 0$ thì $(a - b)(a - c) \ge 0 \Rightarrow bc \ge a(b + c - a) \ge 0$, do đó $abc \ge a^2(b + c - a) \ge [a^2 - (b - c)^2](b + c - a) = (a + b - c)(a + c - b)(b + c - a)$.

*Kết luận:* $k \in \{0, -1, 1\}$.

## Bài T6/474

*Với $x$ là số thực thay đổi, tìm giá trị nhỏ nhất của biểu thức:*

$$f(x) = \sqrt{x^2 - 2x + 2} + \sqrt{x^2 - 8x + 32} + \sqrt{x^2 - 6x + 25} + \sqrt{x^2 - 4x + 20} + \sqrt{x^2 - 10x + 26}.$$

**Lời giải (Phạm Thị Bạch Ngọc).** Viết lại:

$$f(x) = \sqrt{(x - 1)^2 + 1} + \sqrt{(x - 4)^2 + 4^2} + \sqrt{(x - 3)^2 + 4^2} + \sqrt{(2 - x)^2 + 4^2} + \sqrt{(5 - x)^2 + 1}.$$

*Cách 1.* Sử dụng bất đẳng thức Minkowski $\sqrt{a^2 + b^2} + \sqrt{c^2 + d^2} \ge \sqrt{(a + c)^2 + (b + d)^2}$ (dấu bằng khi $ad = bc$ và $ac + bd \ge 0$):

$$\begin{aligned}
f(x) &= \left(\sqrt{(x - 1)^2 + 1} + \sqrt{(5 - x)^2 + 1}\right) + \left(\sqrt{(x - 4)^2 + 4^2} + \sqrt{(2 - x)^2 + 4^2}\right) + \sqrt{(x - 3)^2 + 4^2} \\
&\ge \sqrt{(x - 1 + 5 - x)^2 + (1 + 1)^2} + \sqrt{(x - 4 + 2 - x)^2 + (4 + 4)^2} + 4 \\
&= 2\sqrt{5} + 2\sqrt{17} + 4 = 2(\sqrt{5} + \sqrt{17} + 2).
\end{aligned}$$

Đẳng thức xảy ra khi và chỉ khi $x - 1 = 5 - x$, $x - 3 = 0$, $x - 4 = 2 - x \Leftrightarrow x = 3$.

*Cách 2.* Trên mặt phẳng $Oxy$, đặt $\vec{u} = (x - 1; 1),\ \vec{v} = (5 - x; 1),\ \vec{m} = (x - 4; 4),\ \vec{n} = (2 - x; 4)$. Khi đó $|\vec{u}| + |\vec{v}| + |\vec{m}| + |\vec{n}| \ge |\vec{u} + \vec{v}| + |\vec{m} + \vec{n}| = \sqrt{4^2 + 2^2} + \sqrt{(-2)^2 + 8^2} = 2\sqrt{5} + 2\sqrt{17}$, cùng với $\sqrt{(x - 3)^2 + 4^2} \ge 4$. Dấu bằng đạt tại $x = 3$.

Vậy $\min f(x) = 2(\sqrt{5} + \sqrt{17} + 2)$.

## Bài T7/474

*Phương trình $\log_{\frac{5\pi}{2}} x = \cos x$ có bao nhiêu nghiệm?*

**Lời giải (Nguyễn Minh Đức).** Điều kiện: $x > 0$. Đặt $a = \dfrac{5\pi}{2}$, $f(x) = \log_a x$, $g(x) = \cos x$.

- Trên $(0; \pi]$: $f$ đồng biến, $g$ nghịch biến, $f(1) = 0 < g(1)$, $f(\pi) > 0 > g(\pi) = -1 \Rightarrow$ có duy nhất nghiệm $x_1 \in (0; \pi]$.
- Trên $\left(\pi; \dfrac{3\pi}{2}\right]$: $f(x) > 0 \ge g(x) \Rightarrow$ vô nghiệm.
- Trên $\left(\dfrac{3\pi}{2}; 6\right]$: đặt $h(x) = f(x) - g(x)$. Khi đó $h'(x) = \dfrac{1}{x\ln a} + \sin x < 0$ trên $\left(\dfrac{3\pi}{2}; 6\right)$ nên $h$ nghịch biến. Lại có $h(5)\cdot h(6) < 0 \Rightarrow$ có duy nhất nghiệm $x_2 \in \left(\dfrac{3\pi}{2}; 6\right]$.
- Trên $(6; 2\pi]$: $\log_a x \le \log_a 2\pi < \cos 6 < \cos x \Rightarrow$ vô nghiệm.
- Trên $\left(2\pi; \dfrac{5\pi}{2}\right]$: $f$ đồng biến, $g$ nghịch biến, $f(2\pi) < 1 = g(2\pi)$ và $f\left(\dfrac{5\pi}{2}\right) = 1 > 0 = g\left(\dfrac{5\pi}{2}\right) \Rightarrow$ có duy nhất nghiệm $x_3 \in \left(2\pi; \dfrac{5\pi}{2}\right]$.
- Trên $\left(\dfrac{5\pi}{2}; +\infty\right)$: $f(x) > 1 \ge g(x) \Rightarrow$ vô nghiệm.

Vậy phương trình có đúng $3$ nghiệm phân biệt.

## Bài T8/474

*Cho tứ diện $SABC$ có $SA, SB, SC$ đôi một vuông góc với nhau. Một mặt phẳng $(P)$ thay đổi đi qua trọng tâm của tứ diện cắt các cạnh $SA, SB, SC$ lần lượt tại $A_1, B_1, C_1$. Chứng minh rằng $\dfrac{1}{SA_1^2} + \dfrac{1}{SB_1^2} + \dfrac{1}{SC_1^2} \ge \dfrac{4}{R^2}$, với $R$ là bán kính mặt cầu ngoại tiếp tứ diện $SABC$.*

**Lời giải (Hồ Quang Vinh).** Gọi $G$ là trọng tâm tứ diện $SABC$. Từ $\overrightarrow{GA} + \overrightarrow{GB} + \overrightarrow{GC} + \overrightarrow{GS} = \vec{0}$ suy ra:

$$\overrightarrow{SG} = \frac{1}{4}\left(\overrightarrow{SA} + \overrightarrow{SB} + \overrightarrow{SC}\right) = \frac{1}{4}\left(\frac{SA}{SA_1}\overrightarrow{SA_1} + \frac{SB}{SB_1}\overrightarrow{SB_1} + \frac{SC}{SC_1}\overrightarrow{SC_1}\right).$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/478/figures/hinh-11-t8-474.svg' | relative_url }}" alt="Tứ diện vuông SABC bài T8/474">
  <figcaption>Tứ diện $S.ABC$ vuông tại $S$ và mặt phẳng $(A_1B_1C_1)$ đi qua trọng tâm $G$.</figcaption>
</figure>

Vì bốn điểm $A_1, B_1, C_1, G$ đồng phẳng nên $\dfrac{SA}{SA_1} + \dfrac{SB}{SB_1} + \dfrac{SC}{SC_1} = 4$. Áp dụng bất đẳng thức Bunyakovsky:

$$16 = \left(\frac{SA}{SA_1} + \frac{SB}{SB_1} + \frac{SC}{SC_1}\right)^2 \le \left(SA^2 + SB^2 + SC^2\right)\left(\frac{1}{SA_1^2} + \frac{1}{SB_1^2} + \frac{1}{SC_1^2}\right).$$

Lại có $R^2 = \dfrac{SA^2 + SB^2 + SC^2}{4}$, suy ra $\dfrac{1}{SA_1^2} + \dfrac{1}{SB_1^2} + \dfrac{1}{SC_1^2} \ge \dfrac{4}{R^2}$. Đẳng thức xảy ra khi và chỉ khi $SA_1 = \dfrac{R^2}{SA},\ SB_1 = \dfrac{R^2}{SB},\ SC_1 = \dfrac{R^2}{SC}$.

## Bài T9/474

*Tìm phần nguyên của biểu thức*

$$T = \frac{2}{1}\cdot\frac{4}{3}\cdot\frac{6}{5}\cdot\frac{8}{7}\cdots\frac{2016}{2015}. \tag{1}$$

**Lời giải (Nguyễn Văn Mậu).** Viết lại $T = \displaystyle\prod_{k=0}^{1007}\frac{2k + 2}{2k + 1}$. Trước hết chứng minh bất đẳng thức:

$$\frac{2k + 2}{2k + 1} < \sqrt[4]{\frac{k + 1}{k}\cdot\frac{2k + 3}{2k + 1}}. \tag{2}$$

Thật vậy, $(2)$ tương đương với:

$$\frac{2\sqrt{k(k + 1)}}{2k + 1} < \frac{\sqrt{(2k + 1)(2k + 3)}}{2k + 2} \Leftrightarrow \sqrt{1 - \frac{1}{(2k + 1)^2}} < \sqrt{1 - \frac{1}{(2k + 2)^2}},$$

đúng vì $(2k + 1)^2 < (2k + 2)^2$. Tương tự ta cũng có:

$$\frac{2k + 2}{2k + 1}\cdot\frac{2k}{2k - 1} > \sqrt{\frac{k + 1}{k}\cdot\frac{2k + 1}{2k - 1}} \tag{3}$$

(tương đương $1 - \dfrac{1}{(2k + 1)^2} > 1 - \dfrac{1}{(2k)^2}$, đúng).

Áp dụng $(2)$ cho $k = 2, 3, \ldots, 1007$:

$$T = \frac{2}{1}\cdot\frac{4}{3}\prod_{k=2}^{1007}\frac{2k + 2}{2k + 1} < \frac{8}{3}\sqrt[4]{\frac{3}{2}\cdot\frac{4}{3}\cdots\frac{1008}{1007}\times\frac{7}{5}\cdot\frac{9}{7}\cdots\frac{2017}{2015}} = \frac{8}{3}\sqrt[4]{\frac{1008 \times 2017}{2 \times 5}} < 57. \tag{4}$$

Áp dụng $(3)$ cho $k = 3, 4, \ldots, 1007$:

$$\frac{8}{7}\cdot\frac{6}{5}\cdot\frac{10}{9}\cdot\frac{8}{7}\cdots\frac{2014}{2013} > \sqrt{\frac{1008 \times 2015}{3 \times 5}} \Rightarrow \left(\frac{6}{5}\cdot\frac{8}{7}\cdots\frac{2016}{2015}\right)^2 > \sqrt{\frac{1008 \times 2015}{3 \times 5}}\cdot\frac{6}{5}\cdot\frac{2016}{2015}.$$

Suy ra $\dfrac{6}{5}\cdot\dfrac{8}{7}\cdots\dfrac{2016}{2015} > 21$ và $T > \dfrac{2}{1}\cdot\dfrac{4}{3}\times 21 = 56\ (5)$. Từ $(4)$ và $(5)$ có $56 < T < 57$, nên $[T] = 56$.

## Bài T10/474

*Một số nguyên dương được gọi là "số HV 2015" nếu trong biểu diễn thập phân của nó có $2015$ chữ số $9$ đứng cạnh nhau liên tiếp. Xét $(a_n),\ n = 1, 2, 3, \ldots$ là dãy tăng nghiêm ngặt các số nguyên dương sao cho dãy $\left(\dfrac{a_n}{n}\right)$ bị chặn. Chứng minh rằng dãy số $(a_n)$ chứa vô hạn số HV 2015.*

**Lời giải (Vũ Đình Hòa).** Chỉ cần chứng minh dãy $\{a_n\}$ chứa ít nhất một số HV 2015 (cắt bỏ số đó và các số đứng trước sẽ thu được dãy con thỏa mãn cùng giả thiết, suy ra có vô hạn số HV 2015). Ta sử dụng hai bổ đề:

- *Bổ đề 1:* $\displaystyle\lim_{n \to +\infty}\left(1 + \frac{1}{2} + \cdots + \frac{1}{n}\right) = +\infty$. *(Chứng minh: nhóm theo lũy thừa của $2$ cho $1 + \frac{1}{2} + \cdots + \frac{1}{2^n - 1} > 1 + \frac{n}{2} \to +\infty$.)*
- *Bổ đề 2:* Nếu trong hệ đếm cơ số $m\ (m \in \mathbb{N}, m > 1)$, dãy tăng $\{a_n\}$ không chứa chữ số $m - 1$ thì tổng $\displaystyle\sum_{i=1}^n \frac{1}{a_i}$ bị chặn khi $n \to +\infty$. *(Chứng minh: số các số có $k$ chữ số trong hệ cơ số $m$ không chứa chữ số $m - 1$ là $(m - 2)(m - 1)^{k-1}$, mỗi số $\ge m^{k-1}$, nên tổng nghịch đảo bị chặn trên bởi $m(m - 1)$.)*

Theo giả thiết tồn tại hằng số $M$ sao cho $\dfrac{a_n}{n} \le M\ (\forall n \ge 1)$, do đó $\displaystyle\sum_{i=1}^n \frac{1}{a_i} \ge \frac{1}{M}\sum_{i=1}^n \frac{1}{i}$ không bị chặn theo Bổ đề 1. Áp dụng Bổ đề 2 với cơ số $m = 10^{2015}$, phải có ít nhất một số hạng $a_i$ chứa chữ số $m - 1 = \underbrace{99\ldots 9}_{2015\text{ chữ số}}$, tức là một số HV 2015.

## Bài T11/474

*Cho $n$ ô vuông $1 \times 1$ sắp xếp thành hình chữ nhật $1 \times n$. Mỗi ô được điền số $0$ hoặc số $1$. Một cách điền gọi là "thỏa mãn" nếu không có ba ô liên tiếp nào chứa ba số giống nhau. Với mỗi $n \ge 3$, gọi $a_n$ là số cách điền "thỏa mãn". Tính $a_n$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/478/figures/hinh-12-t11-474-grid.svg' | relative_url }}" alt="Băng ô vuông 1 x n bài T11/474">
  <figcaption>Băng ô vuông kích thước $1 \times n$ (Bài T11/474).</figcaption>
</figure>

**Lời giải (Đặng Hùng Thắng — dựa trên lời giải của Lê Cẩm Thanh Hà, THPT chuyên Quốc học Huế).** Xét một dãy nhị phân "thỏa mãn" độ dài $n + 2$:
1. Nếu hai bít cuối giống nhau: bỏ đi hai bít này ta được dãy "thỏa mãn" độ dài $n$ có bít cuối khác hai bít đã bỏ. Ngược lại, mỗi dãy "thỏa mãn" độ dài $n$ cho duy nhất một cách thêm hai bít cuối giống nhau và khác bít cuối cùng. Có $a_n$ dãy loại này.
2. Nếu hai bít cuối khác nhau: bỏ đi bít cuối cùng ta được dãy "thỏa mãn" độ dài $n + 1$. Ngược lại, mỗi dãy "thỏa mãn" độ dài $n + 1$ cho duy nhất một cách thêm một bít khác bít cuối cùng. Có $a_{n+1}$ dãy loại này.

Do đó $a_{n+2} = a_{n+1} + a_n$ với $a_3 = 6,\ a_4 = 10$. Giải phương trình đặc trưng thu được:

$$a_n = \frac{5 + \sqrt{5}}{5}\left(\frac{1 + \sqrt{5}}{2}\right)^n + \frac{5 - \sqrt{5}}{5}\left(\frac{1 - \sqrt{5}}{2}\right)^n = \frac{1}{2^n\sqrt{5}}\left[(1 + \sqrt{5})^{n+1} - (1 - \sqrt{5})^{n+1}\right].$$

## Bài T12/474

*Cho tam giác $ABC$, chứng minh rằng*

$$\sqrt{2}\left(\sin\frac{A}{2} + \sin\frac{B}{2} + \sin\frac{C}{2}\right) \ge \sqrt{\sin\frac{A}{2}} + \sqrt{\sin\frac{B}{2}} + \sqrt{\sin\frac{C}{2}}.$$

**Lời giải (Nguyễn Minh Hà).** Đặt $x = 2\sin\dfrac{A}{2},\ y = 2\sin\dfrac{B}{2},\ z = 2\sin\dfrac{C}{2} > 0$. Ta có đẳng thức quen thuộc:

$$x^2 + y^2 + z^2 + xyz = 4\left(\sin^2\frac{A}{2} + \sin^2\frac{B}{2} + \sin^2\frac{C}{2} + 2\sin\frac{A}{2}\sin\frac{B}{2}\sin\frac{C}{2}\right) = 4.$$

Bất đẳng thức cần chứng minh tương đương với $x + y + z \ge \sqrt{x} + \sqrt{y} + \sqrt{z}$. Bình phương hai vế và thay $x^2 + y^2 + z^2 = 4 - xyz$, bất đẳng thức trở thành:

$$(1 - x)(1 - y)(1 - z) + (1 - \sqrt{yz})^2 + (1 - \sqrt{zx})^2 + (1 - \sqrt{xy})^2 \ge 0. \tag{*}$$

Không mất tính tổng quát giả sử $z = \max\{x, y, z\}$. Khi đó $\dfrac{C}{2} \ge \dfrac{\pi}{6} \Rightarrow 1 \le z < 2$. Ta có $1 - z \le 0$ và $1 - x - y + xy \le 1 - 2\sqrt{xy} + xy = (1 - \sqrt{xy})^2$, nên:

$$\begin{aligned}
\text{VT}(*) &= (1 - x - y + xy)(1 - z) + (1 - \sqrt{yz})^2 + (1 - \sqrt{zx})^2 + (1 - \sqrt{xy})^2 \\
&\ge (1 - \sqrt{xy})^2(1 - z) + (1 - \sqrt{xy})^2 = (1 - \sqrt{xy})^2(2 - z) \ge 0.
\end{aligned}$$

Vậy $(*)$ đúng. Đẳng thức xảy ra khi và chỉ khi $x = y = z \Leftrightarrow \triangle ABC$ đều.

## Bài L1/474

*Cho đoạn mạch $AB$ như hình a: $u_{AB} = U_0\cos 100\pi t\text{ (V)}$, điện trở thuần $R = 70\,\Omega$, cuộn dây có độ tự cảm $L$ và điện trở thuần $r$, tụ điện có điện dung $C$ thay đổi từ $0 \to \infty$. Điện áp $U_{MN}$ phụ thuộc vào dung kháng $Z_C$ như đồ thị hình b. Tính giá trị của $L, r$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/478/figures/hinh-13-l1-474-mach-dothi.svg' | relative_url }}" alt="Mạch điện và đồ thị U_MN theo Z_C bài L1/474">
  <figcaption>Mạch điện $AB$ (hình a) và đồ thị $U_{MN}(Z_C)$ (hình b) của bài L1/474.</figcaption>
</figure>

**Lời giải (Đinh Thị Thái Quỳnh).** Ta có:

$$U_{MN} = I Z_{MN} = \frac{U_{AB}\sqrt{r^2 + (Z_L - Z_C)^2}}{\sqrt{(R + r)^2 + (Z_L - Z_C)^2}} = \frac{U_{AB}}{\sqrt{\dfrac{R^2 + 2rR}{r^2 + (Z_L - Z_C)^2} + 1}}. \tag{1}$$

Từ $(1)$ suy ra $U_{MN}$ đạt cực tiểu khi $Z_L = Z_C$. Theo đồ thị hình b: $Z_L = Z_C = 150\,\Omega \Rightarrow L = \dfrac{150}{100\pi} = \dfrac{1{,}5}{\pi}\text{ (H)}$, và $U_{MN\min} = 45{,}3\text{ V} = \dfrac{r}{R + r}U_{AB}\ (2)$.

Khi $Z_C \to \infty$ thì $U_{MN} \to U_{AB} = 85\text{ V}$. Thay $U_{AB} = 85\text{ V}$ và $R = 70\,\Omega$ vào $(2)$ tìm được $r \approx 80\,\Omega$.

## Bài L2/474

*Hai vật đồng thời xuất phát ở $A$ và $C$, vật ở $A$ được ném xiên góc $\alpha$, vật ở $C$ bắt đầu trượt xuống không vận tốc đầu trên mặt phẳng nghiêng góc $\beta$. Bỏ qua mọi ma sát, xác định cặp góc $(\alpha, \beta)$ để $2$ vật đến $B$ cùng lúc và cùng tốc độ.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/478/figures/hinh-14-l2-474-mpn.svg' | relative_url }}" alt="Mặt phẳng nghiêng và quỹ đạo ném xiên bài L2/474">
  <figcaption>Chuyển động của hai vật trên mặt phẳng nghiêng $CB$ và quỹ đạo parabol từ $A$ đến $B$ (Bài L2/474).</figcaption>
</figure>

**Lời giải (Nguyễn Xuân Quang).** Kí hiệu $h$ là độ cao của $C$ so với $A$. Tốc độ vật 1 khi trượt tới $B$ là $v_0 = \sqrt{2gh}$, đây cũng là tốc độ ném của vật 2 tại $A$ (và tốc độ khi rơi xuống $B$). Thời gian chuyển động của hai vật lần lượt là:

$$t_1 = \sqrt{\frac{2h}{g\sin^2\beta}} = \sqrt{\frac{2h}{g}}\cdot\frac{1}{\sin\beta}, \qquad t_2 = \frac{2v_0\sin\alpha}{g} = \sqrt{\frac{2h}{g}}\cdot 2\sin\alpha.$$

Hai vật gặp nhau tại $B$ cùng lúc nên $t_1 = t_2 \Leftrightarrow \sin\beta = \dfrac{1}{2\sin\alpha}\ (1)$. Tầm bay xa của vật 2 bằng $AB = h\cot\beta$:

$$\frac{v_0^2\sin 2\alpha}{g} = h\cot\beta \Leftrightarrow 2h\sin 2\alpha = h\frac{\sqrt{1 - \sin^2\beta}}{\sin\beta}. \tag{2}$$

Thay $(1)$ vào $(2)$ ta được:

$$4\sin\alpha\cos\alpha = 2\sin\alpha\sqrt{1 - \frac{1}{4\sin^2\alpha}} \Leftrightarrow 16\sin^4\alpha - 12\sin^2\alpha - 1 = 0.$$

Giải phương trình thu được:

$$\sin\alpha = \frac{1}{2}\sqrt{\frac{3 + \sqrt{13}}{2}} \ (\alpha \approx 65{,}3^\circ), \qquad \sin\beta = \sqrt{\frac{2}{3 + \sqrt{13}}} \ (\beta \approx 33{,}4^\circ).$$
