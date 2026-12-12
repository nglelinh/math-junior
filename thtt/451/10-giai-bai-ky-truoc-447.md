---
layout: thtt_article
title: "Giải bài kì trước (Các bài của Số 447)"
slug: "10-giai-bai-ky-truoc-447"
section: "Giải bài kì trước"
author: "Ban Biên tập TH&TT"
issue: 451
month: "01"
year: 2015
magazine_pages: "18–27"
pages: "18–27"
lang: vi
permalink: /thtt/451/10-giai-bai-ky-truoc-447/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/451/photos/header-giaibai.webp' | relative_url }}" alt="Giải bài kì trước">
</figure>

## Bài T1/447 (Lớp 6)

*Giải phương trình nghiệm nguyên với $x$ không lớn hơn $100$:* $1 + x + x^2 + x^3 = y^2$.

*Lời giải.* Ta cần đến Bổ đề sau.

**Bổ đề.** *Nếu các số nguyên dương $a, b, c$ thỏa mãn $ab = c^2$ mà $\text{ƯCLN}(a, b) = 1$ thì $a = m^2$ và $b = n^2$, trong đó $m, n$ là các số nguyên dương.*

*Chứng minh.* Đặt $(a, c) = e$ thì $a = em$ và $c = en$ với $(m, n) = 1$. Từ $ab = c^2$ có $emb = e^2 n^2 \Leftrightarrow mb = en^2$. Vì $(a, b) = 1$ nên $(e, b) = 1$, từ đó và $mb = en^2$ nên $b$ là ước của $n^2$. Do $(m, n^2) = 1$ và $mb = en^2$ nên $n^2$ là ước của $b$. Suy ra $b = n^2$ và $e = m$, do đó $a = m^2$. Bổ đề được chứng minh.

Biến đổi giả thiết như sau:

$$y^2 = 1 + x + x^2(1 + x) = (1 + x)(1 + x^2). \tag{1}$$

- Với $x = 0$ thì $y = 1$ và $y = -1$ đều thỏa mãn.
- Với $x = 1$ thì $y = 2$ và $y = -2$ đều thỏa mãn.
- Với $x = -1$ thì $y = 0$ (thỏa mãn).
- Với $x < -1$ thì $y^2 = (1 + x)(1 + x^2) < 0$ (không thỏa mãn).
- Với $x \ge 2$ giả sử PT $y^2 = (1 + x)(1 + x^2)$ có nghiệm. Đặt $\text{ƯCLN}(1 + x, 1 + x^2) = e$ thì $e$ là ước số của $1 + x$ và $1 + x^2$. Từ đó $e$ là ước số của $(1 + x)^2 - (1 + x^2) = 2x$, do đó $e$ là ước số của $2(1 + x) - 2x = 2$. Xét hai trường hợp sau:
  1. Nếu $x$ là số chẵn thì $e = 1$. Sử dụng Bổ đề trên vào đẳng thức $y^2 = (1 + x)(1 + x^2)$ ta có $1 + x = m^2$ và $1 + x^2 = n^2$ với $m, n$ là các số nguyên dương. Từ đó có $1 = n^2 - x^2 = (n - x)(n + x)$, suy ra $n - x = n + x$ nên $x = 0$, trái với $x \ge 2$.
  2. Nếu $x$ là số lẻ thì $e = 2$, lúc đó $1 + x = 2m^2$ và $1 + x^2 = 2n^2$ với $m, n$ là các số nguyên dương và $(m^2, n^2) = 1$ nên $(m, n) = 1$, lúc đó $y = 2mn$. Với $1 < x \le 100$ thì $2 < 2m^2 \le 101$ hay là $m^2 \le 50$. Thử với $m^2 = 4$ được $x = 7$ và $n = 5$, có $1 + x = 2 \cdot 2^2$ và $1 + x^2 = 2 \cdot 5^2$. Ta được $(1 + 7)(1 + 7^2) = 20^2 = (-20)^2$ (thỏa mãn). Lần lượt kiểm tra với $m^2$ bằng $9, 16, 25, 36, 49$ đều không thỏa mãn.

Vậy PT $1 + x + x^2 + x^3 = y^2$ với $x < 100$ có các nghiệm nguyên $(x; y)$ sau: $(-1; 0), (0; 1), (0; -1), (1; 2), (1; -2), (7; 20), (7; -20)$. $\square$

*Nhận xét:* Năm 1877, M. Gerono đã chứng minh được rằng PT (1) không có nghiệm nguyên nào khác các nghiệm đã nêu trên (*Nouvelles Annales de Mathématiques*, Serie 2, No. 6, 1877, question 1177, pp. 230–234). *(Việt Hải)*

## Bài T2/447 (Lớp 7)

*Cho $x, y, z$ là ba số nguyên dương nguyên tố cùng nhau và thỏa mãn $(x - z)(y - z) = z^2$. Chứng minh rằng tích $xyz$ là số chính phương.*

*Lời giải.* Trước hết ta chứng minh $x - z$ và $y - z$ nguyên tố cùng nhau. Giả sử $(x - z, y - z) = d$, ta có $(x - z) \vdots d$, $(y - z) \vdots d \Rightarrow (x - z)(y - z) \vdots d^2$. Từ giả thiết suy ra $z^2 \vdots d^2$ hay $z \vdots d$. Khi đó $x$ và $y$ cùng chia hết cho $d$. Vì $(x, y) = 1$ nên $d = 1$. Vậy $x - z$ và $y - z$ cùng là số chính phương.

Đặt $x - z = k^2, y - z = m^2$ ($k, m \in \mathbb{N}$) ta có $(x - z)(y - z) = k^2 m^2 = z^2 \Rightarrow z = km$. Khi đó $x + y = (x - z) + (y - z) + 2z = k^2 + m^2 + 2km = (k + m)^2$. Mặt khác, từ $(x - z)(y - z) = z^2$ suy ra $xy = z(x + y) \Rightarrow xyz = z^2(k + m)^2 = [z(k + m)]^2$. Vậy $xyz$ là số chính phương. $\square$

*Nhận xét:* Nhiều bạn mắc sai lầm ở bước lập luận $(x - z)(y - z) = z^2$ và $x - z \ne y - z$ suy ra $\begin{cases} x - z = z^2 \\ y - z = 1 \end{cases}$ hoặc $\begin{cases} y - z = z^2 \\ x - z = 1. \end{cases}$ *(Nguyễn Xuân Bình)*

## Bài T3/447

*Giải phương trình:*

$$\frac{1}{\sqrt{3x}} + \frac{1}{\sqrt{9x - 3}} = \frac{1}{\sqrt{5x - 1}} + \frac{1}{\sqrt{7x - 2}}.$$

*Lời giải.* ĐK: $x > \dfrac{1}{3}$. Khi đó PT tương đương với:

$$\left(\frac{1}{\sqrt{3x}} + \frac{1}{\sqrt{9x - 3}}\right)^2 = \left(\frac{1}{\sqrt{5x - 1}} + \frac{1}{\sqrt{7x - 2}}\right)^2$$

$$\Leftrightarrow \frac{12x - 3}{3x(9x - 3)} + \frac{2}{\sqrt{3x(9x - 3)}} = \frac{12x - 3}{(5x - 1)(7x - 2)} + \frac{2}{\sqrt{(5x - 1)(7x - 2)}}$$

$$\Leftrightarrow \left(\frac{1}{\sqrt{3x(9x - 3)}} - \frac{1}{\sqrt{(5x - 1)(7x - 2)}}\right)\left(\frac{12x - 3}{\sqrt{3x(9x - 3)}} + \frac{12x - 3}{\sqrt{(5x - 1)(7x - 2)}} + 2\right) = 0$$

$$\Leftrightarrow \frac{1}{\sqrt{3x(9x - 3)}} - \frac{1}{\sqrt{(5x - 1)(7x - 2)}} = 0 \quad \left(\text{do } x > \frac{1}{3} \text{ nên } 12x - 3 > 0\right)$$

$$\Leftrightarrow 3x(9x - 3) = (5x - 1)(7x - 2) \Leftrightarrow -8x^2 + 8x - 2 = 0 \Leftrightarrow (2x - 1)^2 = 0 \Leftrightarrow x = \frac{1}{2}$$

(thỏa mãn điều kiện). Vậy PT đã cho có nghiệm duy nhất $x = \dfrac{1}{2}$. $\square$ *(Nguyễn Anh Quân)*

## Bài T4/447

*Cho đường tròn $(O; R)$, một dây $AB$ cách $O$ một khoảng $d$ ($0 < d < R$). Hai đường tròn $(I), (K)$ tiếp xúc ngoài nhau tại $C$, cùng tiếp xúc với $AB$ và tiếp xúc trong với đường tròn $(O)$ ($I$ và $K$ cùng nằm trên một nửa mặt phẳng bờ $AB$). Khi hai đường tròn $(I)$ và $(K)$ thay đổi, tìm quỹ tích các điểm $C$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/451/figures/fig-10-t4-447.svg' | relative_url }}" alt="Hình vẽ Bài T4/447">
  <figcaption>Hình vẽ Bài T4/447</figcaption>
</figure>

*Lời giải.* **Trường hợp $I, K, O$ cùng nằm trên một nửa mặt phẳng bờ $AB$.**

- *Thuận:* Gọi tiếp điểm của $(I)$ với $AB$ là $D$, ta có $ID \perp AB$. Gọi tiếp điểm của $(I)$ với $(O)$ là $E$, ta có $O, I, E$ thẳng hàng. Gọi $F$ là điểm chính giữa cung $AB$ không chứa $E$. Dễ thấy $OF \perp AB$. Lại có $\dfrac{EI}{EO} = \dfrac{DI}{FO} \Rightarrow E, D, F$ thẳng hàng. Tương tự, $(K)$ tiếp xúc với $AB$ và $(O)$ lần lượt tại $M, N$ thì $N, M, F$ thẳng hàng. Ta có $\widehat{FDB} = \dfrac{1}{2}\widehat{DIE} = \dfrac{1}{2}\widehat{FOE} = \widehat{FNE}$; $\widehat{FMA} = \dfrac{1}{2}\widehat{MKN} = \dfrac{1}{2}\widehat{FON} = \widehat{FEN}$, nên $\triangle FDM \sim \triangle FNE$, suy ra:

$$FD \cdot FE = FM \cdot FN. \tag{1}$$

Giả sử $FC$ cắt $(I)$ và $(K)$ tại giao điểm thứ hai $C_1, C_2$ tương ứng. Dễ chứng minh:

$$FD \cdot FE = FC \cdot FC_1 \tag{2}; \qquad FM \cdot FN = FC \cdot FC_2. \tag{3}$$

Từ (1), (2) và (3) suy ra $FC_1 = FC_2$, do đó $C_1 \equiv C_2 \equiv C$, hay $FC$ là tiếp tuyến chung tại $C$ của $(I)$ và $(K)$, hơn nữa:

$$FD \cdot FE = FM \cdot FN = FC^2. \tag{4}$$

Mặt khác, do $F$ là điểm chính giữa cung $AB$ nên $\widehat{FAD} = \widehat{FEA} \Rightarrow \triangle FAD \sim \triangle FEA$, ta có:

$$FD \cdot FE = FA^2. \tag{5}$$

Từ (4) và (5), suy ra $FA = FC$. Hơn nữa, dễ thấy $FA = \sqrt{2R(R - d)}$. Do đó $C$ thuộc cung $AB$ của đường tròn $(F; FA = \sqrt{2R(R - d)})$, nằm trong đường tròn $(O)$, trừ hai điểm $A, B$.

- *Đảo:* Gọi $C$ là điểm bất kì trên cung $AB$ nằm trong đường tròn $(O)$ của đường tròn $(F; FA = \sqrt{2R(R - d)})$, trừ hai điểm $A, B$. Qua $C$ kẻ đường thẳng $d \perp FC$. Gọi $S = FC \cap AB$. Đường phân giác trong các góc $\widehat{CSA}, \widehat{CSB}$ cắt $d$ tương ứng tại $I, K$. Khi đó hai đường tròn $(I; IC)$ và $(K; KC)$ tiếp xúc ngoài nhau tại $C$ và cùng tiếp xúc với $AB$ (tại $D, M$ tương ứng). Gọi $E$ là giao điểm thứ hai của $FD$ với $(I)$. Dễ chứng minh $FA^2 = FC^2 = FD \cdot FE$, suy ra $\dfrac{FA}{FD} = \dfrac{FE}{FA}$, do đó $\triangle FAD \sim \triangle FEA \Rightarrow \widehat{FAD} = \widehat{FEA}$. Mặt khác $\widehat{FAD} = \dfrac{1}{2}\text{sđ}\widehat{FB} = \dfrac{1}{2}\text{sđ}\widehat{FA}$, suy ra $E \in (O)$. Vì $DI \parallel OF$ và có $\dfrac{ID}{OF} = \dfrac{IE}{OE}$ nên $O, I, E$ thẳng hàng, do đó $(I)$ tiếp xúc trong với $(O)$ tại $E$. Tương tự $(K)$ tiếp xúc trong với $(O)$.

Vậy quỹ tích $C$ khi hai đường tròn $(I), (K)$ thay đổi là cung $AB$ nằm trong đường tròn $(O)$ của đường tròn $(F; FA = \sqrt{2R(R - d)})$, trừ hai điểm $A, B$.

**Trường hợp $I, K$ nằm khác phía với $O$ so với đường thẳng $AB$.** Tương tự, quỹ tích điểm $C$ là cung $AB$ nằm trong đường tròn $(O)$ của đường tròn $(F; FA = \sqrt{2R(R + d)})$, trừ hai điểm $A, B$. $\square$ *(Nguyễn Thanh Hồng — Nhận xét: Không có bạn nào tham gia giải bài toán trên.)*

## Bài T5/447

*Tìm tất cả các số nguyên dương $a, b$ sao cho các phương trình $x^2 - 2ax - 3b = 0$; $x^2 - 2bx - 3a = 0$ đều có nghiệm nguyên dương.*

*Lời giải.* Phương trình $x^2 - 2ax - 3b = 0$ (1) có $\Delta'_1 = a^2 + 3b$. Phương trình $x^2 - 2bx - 3a = 0$ (2) có $\Delta'_2 = b^2 + 3a$. Hai phương trình (1) và (2) có nghiệm nguyên dương và $a, b$ là các số nguyên dương nên $\Delta'_1$ và $\Delta'_2$ là các số chính phương.

Vai trò của $a, b$ như nhau, không giảm tổng quát giả sử $a \ge b > 0$. Khi đó

$$a^2 < a^2 + 3b < a^2 + 4a + 4 = (a + 2)^2.$$

Suy ra $a^2 + 3b = (a + 1)^2 \Rightarrow 3b = 2a + 1$. Vì $2a + 1$ là số lẻ nên $3b$ lẻ hay $b$ lẻ. Đặt $b = 2k + 1$ ($k \in \mathbb{N}$), khi đó $\Delta'_2 = b^2 + 3a = (2k + 1)^2 + 3(3k + 1) = 4k^2 + 13k + 4$.
- Nếu $k > 5$ thì $(2k + 3)^2 < 4k^2 + 13k + 4 < (2k + 4)^2$, suy ra $\Delta'_2$ không là số chính phương.
- Nếu $k \in \{1, 2, 3, 4\}$ thì thử trực tiếp thấy $\Delta'_2$ không là số chính phương.
- Với $k = 0$ thì $\Delta'_2 = 2^2$, suy ra $a = b = 1$.
- Với $k = 5$ thì $\Delta'_2 = 13^2$, suy ra $a = 16; b = 11$.

Thử lại: với $a = b = 1$ thì (1) và (2) là $x^2 - 2x - 3 = 0$ có nghiệm nguyên dương $x = 3$. Với $a = 16, b = 11$ thì (1) là $x^2 - 32x - 33 = 0$ có $x = 33$; (2) là $x^2 - 22x - 48 = 0$ có $x = 24$. Vậy các cặp số $(a; b)$ phải tìm là: $(1; 1); (16; 11); (11; 16)$. $\square$ *(Phạm Thị Bạch Ngọc)*

## Bài T6/447

*Tìm các số thực dương $x, y, z$ thỏa mãn hệ phương trình:*

$$\begin{cases} \dfrac{1}{x + 1} + \dfrac{1}{y + 1} + \dfrac{1}{z + 1} = 1 \quad (1) \\ xyz(x + y + z)(x + 1)(y + 1)(z + 1) = 1296 \quad (2). \end{cases}$$

*Lời giải (Theo đa số các bạn).* Ta có

$$(1) \Leftrightarrow (x + 1)(y + 1) + (y + 1)(z + 1) + (z + 1)(x + 1) = (x + 1)(y + 1)(z + 1) \Leftrightarrow x + y + z + 2 = xyz. \tag{*}$$

Áp dụng BĐT Cauchy ta có:
- $1 = \dfrac{1}{x + 1} + \dfrac{1}{y + 1} + \dfrac{1}{z + 1} \ge \dfrac{3}{\sqrt[3]{(x + 1)(y + 1)(z + 1)}} \Leftrightarrow (x + 1)(y + 1)(z + 1) \ge 27$ (3).
- $x + 1 + y + 1 + z + 1 \ge 3\sqrt[3]{(x + 1)(y + 1)(z + 1)} \ge 3\sqrt[3]{27} \Leftrightarrow x + y + z \ge 6$ (4). Do $(*)$ nên $xyz \ge 8$ (5).

Nhân các vế của (3), (4), (5) ta được $xyz(x + y + z)(x + 1)(y + 1)(z + 1) \ge 27 \cdot 6 \cdot 8 = 1296$. Dấu "=" xảy ra $\Leftrightarrow x = y = z = 2$. Vậy HPT có nghiệm $(x; y; z) = (2; 2; 2)$. $\square$ *(Trần Hữu Nam)*

## Bài T7/447

*Cho tứ diện $ABCD$ với độ dài các cạnh $AB = BD = DC = x$, $BC = CA = AD = y$. Chứng minh rằng $\dfrac{3}{5} < \dfrac{x}{y} < \dfrac{5}{3}$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/451/figures/fig-10-t7-447.svg' | relative_url }}" alt="Hình vẽ Bài T7/447">
  <figcaption>Hình vẽ Bài T7/447</figcaption>
</figure>

*Lời giải.* Gọi $M, N, P, Q, R, S$ theo thứ tự là trung điểm của các cạnh $AB, AC, AD, BD, CD, BC$. Xét hình bình hành $MNRQ$, từ công thức đường trung tuyến trong tam giác có:

$$MR^2 + NQ^2 = 2(MN^2 + NR^2) \ge (MN + NR)^2.$$

Từ đó $(MP + PR)^2 + (NP + PQ)^2 > (MN + NR)^2$. Nghĩa là

$$\left(\frac{x + y}{2}\right)^2 + \left(\frac{x + x}{2}\right)^2 > \left(\frac{y + y}{2}\right)^2 \Leftrightarrow 5x^2 + 2xy - 3y^2 > 0 \Leftrightarrow (x + y)(5x - 3y) > 0.$$

Vậy $\dfrac{x}{y} > \dfrac{3}{5}$ (1). Xét tương tự đối với hình bình hành $NPQS$, ta cũng có $\dfrac{y}{x} > \dfrac{3}{5} \Leftrightarrow \dfrac{x}{y} < \dfrac{5}{3}$ (2). Từ (1) và (2) suy ra $\dfrac{3}{5} < \dfrac{x}{y} < \dfrac{5}{3}$ (đpcm). $\square$ *(Hồ Quang Vinh)*

## Bài T8/447

*Tìm giá trị lớn nhất của biểu thức $P = |(a^2 - b^2)(b^2 - c^2)(c^2 - a^2)|$, trong đó $a, b, c$ là các số không âm thỏa mãn $a + b + c = \sqrt{5}$.*

*Lời giải.* Không mất tính tổng quát, có thể giả thiết $a = \min\{a, b, c\}$. Ta có $b + c = \sqrt{5} - a \le \sqrt{5}$;

$$P = |(a^2 - b^2)(b^2 - c^2)(c^2 - a^2)| = (b^2 - a^2)(c^2 - a^2)|(b - c)(b + c)| \le \sqrt{5}\, b^2 c^2 |b - c| \Rightarrow P^2 \le 5b^4 c^4 (b - c)^2.$$

Áp dụng bất đẳng thức Cauchy cho $5$ số không âm, ta có

$$\sqrt[5]{b^4 c^4 (b - c)^2} \le \frac{bc + bc + bc + bc + (b - c)^2}{5} = \frac{(b + c)^2}{5} \le 1 \Rightarrow P^2 \le 5b^4 c^4 (b - c)^2 \le 5 \Rightarrow P \le \sqrt{5}.$$

Dấu đẳng thức xảy ra khi và chỉ khi $\begin{cases} a = 0 \\ b + c = \sqrt{5} \\ bc = (b - c)^2 \end{cases} \Leftrightarrow \begin{cases} a = 0 \\ b + c = \sqrt{5} \\ bc = 1 \end{cases}$ ($b, c$ là các nghiệm của $x^2 - \sqrt{5}x + 1 = 0 \Leftrightarrow x = \dfrac{\sqrt{5} \pm 1}{2}$).

Vậy $\max P = \sqrt{5}$ khi $a = 0; b = \dfrac{\sqrt{5} - 1}{2}; c = \dfrac{\sqrt{5} + 1}{2}$ và các hoán vị của chúng. $\square$ *(Nguyễn Anh Dũng)*

## Bài T9/447

*Giải phương trình $x^4 + ax^3 + bx^2 + 2ax + 4 = 0$ (1), biết rằng $9(a^2 + b^2) = 16$.*

*Lời giải (Theo đa số các bạn).* Giả sử $x = x_0$ là nghiệm của phương trình (1), khi đó $x_0 \ne 0$. Ta có $x_0^4 + ax_0^3 + bx_0^2 + 2ax_0 + 4 = 0$

$$\Leftrightarrow x_0^2 + \frac{4}{x_0^2} + a\left(x_0 + \frac{2}{x_0}\right) + b = 0 \quad \text{hay} \quad y_0^2 - 4 = -(ay_0 + b),$$

với $y_0 = x_0 + \dfrac{2}{x_0}$ và $|y_0| \ge 2\sqrt{2}$. Theo bất đẳng thức Bunyakovsky, ta có $(y_0^2 - 4)^2 = (ay_0 + b)^2 \le (a^2 + b^2)(y_0^2 + 1)$ nên

$$a^2 + b^2 \ge \frac{(y_0^2 - 4)^2}{y_0^2 + 1} = \frac{16}{9} + \frac{(y_0^2 - 8)(9y_0^2 - 16)}{9(y_0^2 + 1)} \ge \frac{16}{9} \tag{2}$$

do $y_0^2 \ge 8$. Theo giả thiết thì $a^2 + b^2 = \dfrac{16}{9}$ nên

$$(2) \Leftrightarrow \begin{cases} (ay_0 + b)^2 = (a^2 + b^2)(y_0^2 + 1) \\ \dfrac{(y_0^2 - 8)(9y_0^2 - 16)}{9(y_0^2 + 1)} = 0 \end{cases} \Leftrightarrow \begin{cases} a = by_0 \\ y_0 = \pm 2\sqrt{2}. \end{cases}$$

- Khi $y_0 = 2\sqrt{2}$ thì $a = 2\sqrt{2}b$ và $x_0 = \sqrt{2}$. Thế vào (1), ta được $a = -\dfrac{8\sqrt{2}}{9}, b = -\dfrac{4}{9}$ và (1) có dạng $(x - \sqrt{2})^2\left(x^2 + \dfrac{10\sqrt{2}}{9}x + 2\right) = 0$ nên có nghiệm duy nhất là $x = \sqrt{2}$.
- Khi $y_0 = -2\sqrt{2}$ thì $a = -2\sqrt{2}b$ và $x_0 = -\sqrt{2}$. Thế vào (1), ta được $a = \dfrac{8\sqrt{2}}{9}, b = -\dfrac{4}{9}$ và (1) có dạng $(x + \sqrt{2})^2\left(x^2 - \dfrac{10\sqrt{2}}{9}x + 2\right) = 0$ nên có nghiệm duy nhất là $x = -\sqrt{2}$. $\square$ *(Nguyễn Văn Mậu)*

## Bài T10/447

*Tìm tất cả các cặp số nguyên dương $(a; b)$ thỏa mãn $4a + 1$ và $4b - 1$ nguyên tố cùng nhau và $a + b$ là ước của $16ab + 1$.*

*Lời giải.* Giả sử $(a, b)$ là cặp các số nguyên dương thỏa mãn bài toán, tức là $(4a + 1, 4b - 1) = 1$ và $16ab + 1 \vdots (a + b)$ (1). Ta có

$$(4a + 1)(4b + 1) = (16ab + 1) + 4(a + b) \vdots (a + b). \tag{2}$$

Chú ý $(4a + 1, 4b - 1) = 1$ và $(4a + 1) + (4b - 1) = 4(a + b) \vdots (a + b)$. Suy ra $(4a + 1, a + b) = 1$ (vì nếu hai số $4a + 1, a + b$ cùng chia hết cho số nguyên tố $p$ thì $4b - 1 \vdots p$, mâu thuẫn với $(4a + 1, 4b - 1) = 1$). Do đó từ (2) suy ra $4b + 1 \vdots (a + b)$ (3).

Ngược lại giả sử $(a, b)$ là cặp các số nguyên dương thỏa mãn (3). Từ (2) ta có $16ab + 1 \vdots (a + b)$. Ta thấy $(4a + 1, 4b - 1) = 1$ vì nếu hai số $4a + 1, 4b - 1$ cùng chia hết cho số nguyên tố $p \Rightarrow p$ là số nguyên tố lẻ. Ta lại có $(4a + 1) + (4b - 1) = 4(a + b) \Rightarrow (a + b) \vdots p \Rightarrow 4b + 1 \vdots (a + b) \vdots p$, mâu thuẫn với $(4b + 1) - (4b - 1) = 2 \not\vdots p$.

Như vậy (1) tương đương với (3). Chú ý $4b + 1$ lẻ và $4b + 1 < 4(a + b)$, ta suy ra

$$(3) \Leftrightarrow \left[\begin{array}{l} 4b + 1 = a + b \\ 4b + 1 = 3(a + b) \end{array}\right. \Leftrightarrow \left[\begin{array}{l} a = 3b + 1 \\ b = 3a - 1. \end{array}\right.$$

Bởi vậy tất cả các số nguyên dương thỏa mãn bài toán là $(a, b) \in \{(3c + 1, c), (c, 3c - 1), c \in \mathbb{N}^*\}$. $\square$ *(Nguyễn Minh Đức)*

## Bài T11/447

*Cho hai dãy số: $a_1 = 0, a_2 = 16, a_3 = 18, a_{n+2} = 8a_n + 6a_{n-1}$ và $b_1 = 3, b_2 = 19, b_3 = 69, b_{n+2} = 3b_{n+1} + 5b_n - b_{n-1}$, $n \ge 2$. Chứng minh rằng:*

$$b_n = C_n^0 a_n + C_n^1 a_{n-1} + \dots + C_n^{n-1} a_1 + 3C_n^n;$$

$$a_n = C_n^0 b_n - C_n^1 b_{n-1} + C_n^2 b_{n-2} - \dots + (-1)^{n-1} C_n^{n-1} b_1 + (-1)^n 3C_n^n.$$

*Lời giải (Theo bạn Nguyễn Ngọc Gia Văn, 10CT, THPT chuyên Nguyễn Du, Đắk Lắk).* Ta dễ kiểm tra được nhận xét sau: Cho ba số thực hoặc phức $u, v, w$. Xét dãy $x_n = u^n + v^n + w^n$. Khi đó ta có $x_{n+2} = (u + v + w)x_{n+1} - (uv + vw + wu)x_n + uvw x_{n-1}$.

Trở lại bài toán, gọi $\lambda_1, \lambda_2, \lambda_3$ là ba nghiệm của phương trình $x^3 - 8x - 6 = 0$. Theo định lí Viète ta có $\lambda_1 + \lambda_2 + \lambda_3 = 0$, $\lambda_1\lambda_2 + \lambda_2\lambda_3 + \lambda_3\lambda_1 = -8$, $\lambda_1\lambda_2\lambda_3 = 6$, suy ra $\lambda_1 + \lambda_2 + \lambda_3 = 0 = a_1$, $\lambda_1^2 + \lambda_2^2 + \lambda_3^2 = 16 = a_2$, $\lambda_1^3 + \lambda_2^3 + \lambda_3^3 = 18 = a_3$. Xét dãy $x_n = \lambda_1^n + \lambda_2^n + \lambda_3^n$, theo nhận xét trên $x_{n+2} = 8x_n + 6x_{n-1}$, nên $a_n = \lambda_1^n + \lambda_2^n + \lambda_3^n$.

Đặt $r_1 = \lambda_1 + 1, r_2 = \lambda_2 + 1, r_3 = \lambda_3 + 1$. Dễ thấy $r_1, r_2, r_3$ là ba nghiệm của phương trình $x^3 - 3x^2 - 5x + 1 = 0$. Theo định lí Viète ta có $r_1 + r_2 + r_3 = 3 = b_1$, $r_1^2 + r_2^2 + r_3^2 = 19 = b_2$, $r_1^3 + r_2^3 + r_3^3 = 69 = b_3$. Xét dãy $y_n = r_1^n + r_2^n + r_3^n$, ta có $y_{n+2} = 3y_{n+1} + 5y_n - y_{n-1}$, suy ra $b_n = r_1^n + r_2^n + r_3^n = (\lambda_1 + 1)^n + (\lambda_2 + 1)^n + (\lambda_3 + 1)^n$. Thành thử:

$$b_n = \sum_{k=0}^n C_n^k (\lambda_1^{n-k} + \lambda_2^{n-k} + \lambda_3^{n-k}) = \sum_{k=0}^{n-1} C_n^k a_{n-k} + 3C_n^n;$$

$$a_n = (r_1 - 1)^n + (r_2 - 1)^n + (r_3 - 1)^n = \sum_{k=0}^n C_n^k (-1)^k (r_1^{n-k} + r_2^{n-k} + r_3^{n-k}) = \sum_{k=0}^{n-1} C_n^k (-1)^k b_{n-k} + (-1)^n 3C_n^n. \quad \square$$

*(Đặng Hùng Thắng)*

## Bài T12/447

*Cho tam giác $ABC$ và đường tròn tâm $O$ ngoại tiếp tam giác. Các điểm $A_1, B_1, C_1$ theo thứ tự thuộc các đoạn $BC, CA, AB$. Các đường tròn $(AB_1C_1), (BC_1A_1), (CA_1B_1)$ theo thứ tự cắt $(O)$ tại $A_2, B_2, C_2$. Tìm vị trí của các điểm $A_1, B_1, C_1$ sao cho $\dfrac{S_{A_1B_1C_1}}{S_{A_2B_2C_2}}$ nhỏ nhất.*

*Lời giải.* Kí hiệu $R(XYZ), r(XYZ)$ theo thứ tự bán kính đường tròn ngoại tiếp và bán kính đường tròn nội tiếp của $\triangle XYZ$. Ta cần có ba bổ đề.

**Bổ đề 1.** *Cho tam giác $ABC$. Các điểm $A_1, B_1, C_1$ theo thứ tự thuộc các đoạn $BC, CA, AB$. Các điểm $A_2, B_2, C_2$ theo thứ tự là điểm đối xứng của $A_1, B_1, C_1$ qua trung điểm của $BC, CA, AB$. Khi đó $S_{A_1B_1C_1} = S_{A_2B_2C_2}$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/451/figures/fig-10-t12-hinh-1.svg' | relative_url }}" alt="Hình 1 — Bổ đề 1 Bài T12/447">
  <figcaption>Hình 1</figcaption>
</figure>

*Chứng minh.* Đặt $\dfrac{BA_1}{BC} = \dfrac{CA_2}{CB} = x$; $\dfrac{CB_1}{CA} = \dfrac{AB_2}{AC} = y$; $\dfrac{AC_1}{AB} = \dfrac{BC_2}{BA} = z$. Ta thấy:

$$S_{A_1B_1C_1} = S_{ABC}\left(1 - \frac{AC_1}{AB}\cdot\frac{AB_1}{AC} - \frac{BA_1}{BC}\cdot\frac{BC_1}{BA} - \frac{CB_1}{CA}\cdot\frac{CA_1}{CB}\right) = S_{ABC}(1 - x - y - z + yz + zx + xy).$$

Tương tự $S_{A_2B_2C_2} = S_{ABC}(1 - x - y - z + yz + zx + xy)$. Vậy $S_{A_1B_1C_1} = S_{A_2B_2C_2}$.

**Bổ đề 2.** *Cho tam giác $ABC$, $(O)$ là đường tròn ngoại tiếp. Các điểm $A_1, B_1, C_1$ theo thứ tự thuộc các đường thẳng $BC, CA, AB$. $A_2, B_2, C_2$ theo thứ tự là giao điểm thứ hai của các đường tròn $(AB_1C_1), (BC_1A_1), (CA_1B_1)$ và đường tròn $(O)$. $A_3, B_3, C_3$ theo thứ tự là điểm đối xứng với $A_1, B_1, C_1$ qua trung điểm của $BC, CA, AB$. Khi đó các tam giác $A_2B_2C_2, A_3B_3C_3$ đồng dạng cùng hướng.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/451/figures/fig-10-t12-hinh-2.svg' | relative_url }}" alt="Hình 2 — Bổ đề 2 Bài T12/447">
  <figcaption>Hình 2</figcaption>
</figure>

*Chứng minh.* Dễ thấy $(BA_2, BC_1) \equiv (BA_2, BA) \equiv (CA_2, CA) \equiv (CA_2, CB_1) \pmod{\pi}$. Tương tự $(C_1A_2, C_1B) \equiv (B_1C, B_1A_2) \pmod{\pi}$, nên $\triangle A_2BC_1$ và $\triangle A_2CB_1$ đồng dạng cùng hướng (1). Vì $C_3, B_3$ đối xứng với $C_1, B_1$ qua trung điểm của $AB, AC$ nên $\overrightarrow{BC_1} = -\overrightarrow{AC_3}; \overrightarrow{CB_1} = -\overrightarrow{AB_3}$ (2), suy ra $(\overrightarrow{BC_1}, \overrightarrow{CB_1}) \equiv (\overrightarrow{AC_3}, \overrightarrow{AB_3}) \pmod{2\pi}$ (3). Từ (1), (2), (3) suy ra $\triangle A_2BC$ và $\triangle AC_3B_3$ đồng dạng cùng hướng. Tương tự $B_2CA \sim BA_3C_3$, $C_2AB \sim CB_3A_3$ (4). Vậy $(A_2B_2, A_2C_2) \equiv (A_2B_2, A_2A) + (A_2A, A_2C_2) \equiv (CB_2, CA) + (BA, BC_2) \equiv (A_3B, A_3C_3) + (A_3B_3, A_3C) \equiv (A_3B_3, A_3C_3) \pmod{\pi}$. Tương tự $(B_2C_2, B_2A_2) \equiv (B_3C_3, B_3A_3) \pmod{\pi}$, nên $\triangle A_2B_2C_2$ và $\triangle A_3B_3C_3$ đồng dạng cùng hướng.

**Bổ đề 3.** *Cho tam giác $ABC$. Các điểm $A_1, B_1, C_1$ theo thứ tự thuộc các đường thẳng $BC, CA, AB$. Khi đó $R(A_1B_1C_1) \ge r(ABC)$. Đẳng thức xảy ra khi và chỉ khi $A_1, B_1, C_1$ theo thứ tự là tiếp điểm của đường tròn nội tiếp tam giác $ABC$ và $BC, CA, AB$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/451/figures/fig-10-t12-hinh-3.svg' | relative_url }}" alt="Hình 3 — Bổ đề 3 Bài T12/447">
  <figcaption>Hình 3</figcaption>
</figure>

*Chứng minh.* Dựng $\triangle A'B'C'$ nhận đường tròn ngoại tiếp $\triangle A_1B_1C_1$ là đường tròn nội tiếp và $B'C', C'A', A'B'$ theo thứ tự song song với $BC, CA, AB$. Dễ thấy $\triangle ABC$ và $\triangle A'B'C'$ đồng dạng cùng hướng và $\triangle ABC$ nằm trong $\triangle A'B'C'$, suy ra:

$$R(A_1B_1C_1) = r(A'B'C') = r(ABC)\cdot\frac{r(A'B'C')}{r(ABC)} = r(ABC)\sqrt{\frac{S_{A'B'C'}}{S_{ABC}}} \ge r(ABC).$$

**Trở lại giải bài toán T12/447.** Gọi $A_0, B_0, C_0$ đối xứng với $A_1, B_1, C_1$ qua trung điểm của $BC, CA, AB$; $D_0, E_0, F_0$ là tiếp điểm của đường tròn nội tiếp $\triangle ABC$ với $BC, CA, AB$; $D_1, E_1, F_1$ đối xứng với $D_0, E_0, F_0$ qua trung điểm của $BC, CA, AB$. Theo các bổ đề 1, 2, 3:

$$\frac{S_{A_1B_1C_1}}{S_{A_2B_2C_2}} = \frac{S_{A_0B_0C_0}}{S_{A_2B_2C_2}} = \left(\frac{R(A_0B_0C_0)}{R(ABC)}\right)^2 \ge \left(\frac{r(ABC)}{R(ABC)}\right)^2.$$

Đẳng thức xảy ra $\Leftrightarrow A_0, B_0, C_0$ trùng $D_0, E_0, F_0 \Leftrightarrow A_1, B_1, C_1$ theo thứ tự trùng $D_1, E_1, F_1$. $\square$ *(Nguyễn Minh Hà)*

## Bài L1/447

*Một thấu kính mỏng hai mặt lồi có bán kính bằng nhau. Khoảng cách giữa hai tiêu điểm chính khi đặt thấu kính trong không khí và đặt trong nước lần lượt là $2f_1$ và $2f_2$. Cho chiết suất tuyệt đối của không khí bằng $1$, chiết suất tuyệt đối của nước bằng $n_n$.*
1) *Tìm chiết suất tuyệt đối của chất làm thấu kính.*
2) *Đặt thấu kính ngập một nửa trong nước sao cho trục chính vuông góc với mặt phẳng phân cách giữa nước và không khí. Tìm khoảng cách giữa hai tiêu điểm chính.*

*Lời giải.*
1) Khi đặt thấu kính trong không khí: $\dfrac{1}{f_1} = (n - 1)\cdot \dfrac{2}{R}$ (1) ($R$ là bán kính mặt cong). Khi đặt thấu kính trong nước: $\dfrac{1}{f_2} = \left(\dfrac{n}{n_n} - 1\right)\cdot \dfrac{2}{R}$ (2). Lấy (1) chia cho (2) ta có $\dfrac{f_2}{f_1} = \dfrac{n - 1}{\dfrac{n}{n_n} - 1} \Rightarrow n = \dfrac{f_1 - f_2}{f_1 - \dfrac{f_2}{n_n}}$.

2) Khi thấu kính nằm ở mặt phân cách của nước và không khí:
- Xét môi trường tới là không khí, áp dụng công thức lưỡng chất cầu: $\dfrac{n - 1}{R} = \dfrac{1}{d_1} + \dfrac{n}{d'_1}$ (3); $\dfrac{n_n - n}{-R} = \dfrac{n}{d_2} + \dfrac{n_n}{d'_2}$ (4). Vì thấu kính mỏng nên $d'_1 = -d_2$ và $d_1 = \infty$. Cộng (3) và (4): $\dfrac{n_n}{f'_1} = \dfrac{n - 1}{R} + \dfrac{n - n_n}{R} = \dfrac{1}{2f_1} + \dfrac{n_n}{2f_2}$, suy ra $f'_1 = \dfrac{2f_1 f_2 n_n}{f_2 + n_n f_1}$.
- Môi trường tới là nước, làm tương tự: $\dfrac{1}{f'_2} = \dfrac{n_n}{2f_2} + \dfrac{1}{2f_1} \Rightarrow f'_2 = \dfrac{2f_1 f_2}{f_2 + n_n f_1}$.

Khoảng cách giữa hai tiêu điểm là $l = f'_1 + f'_2 = \dfrac{2f_1 f_2 (n_n + 1)}{f_2 + n_n f_1}$. $\square$ *(Nguyễn Xuân Quang)*

## Bài L2/447

*Điện năng được truyền từ nơi phát điện đến một khu dân cư bằng đường dây một pha với hiệu suất truyền tải là $90\%$. Coi hao phí điện năng chỉ do tỏa nhiệt trên đường dây và không vượt quá $20\%$. Nếu công suất sử dụng điện của khu dân cư này tăng $20\%$ và giữ nguyên điện áp ở nơi phát điện thì hiệu suất truyền tải điện năng trên chính đường dây khi đó là bao nhiêu?*

*Lời giải.* Gọi $U$ là điện áp tại nơi phát; $R$ là điện trở đường dây tải điện; $r_1, I_1$ và $r_2, I_2$ lần lượt là điện trở và cường độ dòng điện nơi tiêu thụ trước và sau khi tăng công suất sử dụng điện. Gọi $P_1$ là công suất sử dụng điện ban đầu, công suất lúc sau là $1{,}2P_1$. Ta có:

$$H_1 = \frac{r_1 I_1^2}{(R + r_1)I_1^2} = \frac{r_1}{R + r_1} = 0{,}9 \Rightarrow r_1 = 9R; \tag{1}$$

$$H_2 = \frac{r_2 I_2^2}{(R + r_2)I_2^2} = \frac{r_2}{R + r_2} \Rightarrow r_2 = \frac{R H_2}{1 - H_2}. \tag{2}$$

Vì $U$ không đổi nên $\dfrac{I_1}{I_2} = \dfrac{R + r_2}{R + r_1}$ (3). Thay (1) và (2) vào (3) ta có $\dfrac{I_1}{I_2} = \dfrac{1}{10(1 - H_2)}$ (4). Mặt khác từ (1) và (2) ta có $\dfrac{H_2}{H_1} = 1{,}2 \dfrac{I_1}{I_2}$ (5). Từ (4) và (5) suy ra:

$$\frac{H_2}{H_1} = \frac{1{,}2}{10(1 - H_2)} \Rightarrow \left[\begin{array}{l} H_2 = 0{,}8768 \\ H_2 = 0{,}1232. \end{array}\right.$$

Theo dữ kiện đầu bài, ta chọn $H_2 = 0{,}8768$. Vậy hiệu suất sau khi tăng công suất ở khu dân cư lên $20\%$ là $87{,}68\%$. $\square$ *(Đặng Thanh Hải)*
