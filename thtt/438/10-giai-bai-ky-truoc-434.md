---
layout: thtt_article
title: "Giải bài kì trước (Các bài của số 434)"
slug: "10-giai-bai-ky-truoc-434"
section: "Giải bài kì trước"
author: "Ban Biên tập THTT"
issue: 438
month: "12"
year: 2013
magazine_pages: "18–27"
pages: "18–27"
lang: vi
permalink: /thtt/438/10-giai-bai-ky-truoc-434/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/438/photos/header-giai-bai-ky-truoc.webp' | relative_url }}" alt="Giải bài kỳ trước">
</figure>

## Bài T1/434

*Tìm số chính phương lớn nhất có dạng $4^{27} + 4^{1020} + 4^x$, với $x$ là số tự nhiên.*

**Lời giải.** Ta sẽ chứng tỏ rằng với $x \ge 27$ thì tồn tại số chính phương $A = 4^{27} + 4^{1020} + 4^x$. Ta có

$$A = 4^{27}(1 + 4^{993} + 4^{x - 27}) = (2^{27})^2 \cdot B,$$

trong đó $B = 1 + 4^{993} + 4^{x - 27} = 1 + 2 \cdot 2^{1985} + 2^{2(1985 + x - 2012)}$.

- **Trường hợp 1.** Với $x = 2012$ thì $B = 1 + 2 \cdot 2^{1985} + 2^{1985 \cdot 2} = (1 + 2^{1985})^2$. Lúc đó $A = (2^{27})^2(1 + 2^{1985})^2$ là số chính phương.
- **Trường hợp 2.** Với $x > 2012$. Đặt $x - 2012 = v > 0$, thì có

$$B = 1 + 2 \cdot 2^{1985} + 2^{2(1985 + v)} < 1 + 2 \cdot 2^{1985 + v} + 2^{2(1985 + v)} = (1 + 2^{1985 + v})^2.$$

Mặt khác $B > 2^{2(1985 + v)}$. Nếu $B = b^2$ với số $b$ nguyên thì $2^{1985 + v} < b < 1 + 2^{1985 + v}$, điều này không xảy ra, do đó số $B$ không thể là số chính phương.

Vậy số $A = 4^{27} + 4^{1020} + 4^x$ là số chính phương lớn nhất khi $x = 2012$. $\blacksquare$

*Nhận xét (VIỆT HẢI):* Các bạn có lời giải đúng, lập luận chặt chẽ đến từ Vĩnh Phúc, Nghệ An.

---

## Bài T2/434 (Lớp 7)

*Cho tam giác $ABC$ vuông tại $A$ và $\widehat{ABC} = 54^\circ$. Đường trung tuyến $AM$ và đường phân giác trong $CD$ của tam giác cắt nhau tại $E$. Chứng minh rằng $CE = AB$.*

**Lời giải.** *(Theo bạn Phạm Thiên Trang, 7A, THCS Hành Phước, Nghĩa Hành, Quảng Ngãi)*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/438/figures/fig-10-t2.svg' | relative_url }}" alt="Hình vẽ Bài T2/434">
</figure>

Trên tia đối của tia $MA$ lấy $A'$ sao cho $MA' = MA$. Khi đó $\triangle MCA' = \triangle MBA$ (c.g.c), suy ra $CA' = AB$ $(1)$ và $\widehat{MCA'} = \widehat{MBA} = 54^\circ$.

Do đó $\widehat{ACA'} = \widehat{ACB} + \widehat{BCA'} = 36^\circ + 54^\circ = 90^\circ$. Từ $\triangle ABC = \triangle CA'A$ (c.g.c) $\Rightarrow AA' = BC;\; MC = MA = \dfrac{1}{2}BC,\; \widehat{MAC} = \widehat{MCA} = 36^\circ$.

Mặt khác, $CD$ là phân giác $\widehat{ACB}$ nên $\widehat{ECA} = 18^\circ$. $\widehat{A'EC}$ là góc ngoài của tam giác $AEC$ nên

$$\widehat{A'EC} = \widehat{EAC} + \widehat{ECA} = 36^\circ + 18^\circ = 54^\circ = \widehat{EA'C},$$

suy ra tam giác $ECA'$ cân tại $C$, nên $CE = CA'$ $(2)$. Từ (1) và (2) suy ra $CE = AB$. $\blacksquare$

*Nhận xét (NGUYỄN XUÂN BÌNH):* Nhiều bạn ở Thái Nguyên, Phú Thọ, Vĩnh Phúc, Thanh Hóa, Nghệ An, Quảng Ngãi có lời giải ngắn gọn.

---

## Bài T3/434

*Tìm tất cả các số nguyên tố $p$ sao cho hai số $p - 1$ và $p + 1$ cùng có $6$ ước số tự nhiên.*

**Lời giải.** *(Theo bạn Hoàng Thị Minh Anh, 9A1, THCS Yên Lạc, Vĩnh Phúc)*

Rõ ràng $p = 2$ và $p = 3$ không thỏa mãn yêu cầu đề bài. Với $p > 3$ thì $p$ lẻ nên $p - 1$ và $p + 1$ chẵn. Trong ba số tự nhiên liên tiếp $p - 1, p, p + 1$ có một số chia hết cho $3$. Do $p$ nguyên tố, $p > 3$ nên $p$ không chia hết cho $3$. Vậy $p - 1 \;\vdots\; 3$ hoặc $p + 1 \;\vdots\; 3$.

- Nếu $p - 1 \;\vdots\; 3$ thì do $p - 1$ có $6$ ước tự nhiên nên $p - 1 = 2 \cdot 3^2$ hoặc $p - 1 = 2^2 \cdot 3$.
  - Với $p - 1 = 2 \cdot 3^2 = 18$ thì $p = 19;\; p + 1 = 20$ có $6$ ước tự nhiên (thỏa mãn).
  - Với $p - 1 = 2^2 \cdot 3 = 12$ thì $p = 13;\; p + 1 = 14$ có $4$ ước tự nhiên (loại).
- Nếu $p + 1 \;\vdots\; 3$ thì do $p + 1$ có $6$ ước tự nhiên nên $p + 1 = 2 \cdot 3^2$ hoặc $p + 1 = 2^2 \cdot 3$.
  - Với $p + 1 = 2 \cdot 3^2 = 18$ thì $p = 17;\; p - 1 = 16$ có $5$ ước tự nhiên (loại).
  - Với $p + 1 = 2^2 \cdot 3 = 12$ thì $p = 11;\; p - 1 = 10$ có $4$ ước tự nhiên (loại).

Vậy số nguyên tố $p$ cần tìm là $19$. $\blacksquare$

*Nhận xét (TRẦN HỮU NAM):* Lời giải sử dụng công thức số ước tự nhiên của $n = p_1^{\alpha_1}p_2^{\alpha_2}\cdots p_k^{\alpha_k}$ là $(\alpha_1 + 1)(\alpha_2 + 1)\cdots(\alpha_k + 1)$. Nhiều bạn ở Vĩnh Phúc, Phú Thọ, Thanh Hóa, Nghệ An, TP. Hồ Chí Minh có lời giải tốt.

---

## Bài T4/434

*Giải hệ phương trình*

$$\begin{cases} 3\sqrt{x} + 2\sqrt{y} + \sqrt{z} = \dfrac{1}{6}\sqrt{xyz} \\[6pt] 6\sqrt{xy} + 2\sqrt{yz} + 3\sqrt{xz} = 108 + 18\sqrt{x + 4} + 12\sqrt{y + 9} + 6\sqrt{z + 36}. \end{cases}$$

**Lời giải.** *(Theo bạn Nguyễn Hải Toán, 9A, THCS Tây Vinh, Tây Sơn, Bình Định)*

Trước hết, từ các bất đẳng thức $(a - b)^2 + (b - c)^2 + (c - a)^2 \ge 0$ và $a^2(b - c)^2 + b^2(c - a)^2 + c^2(a - b)^2 \ge 0$, ta có

$$3(a^2 + b^2 + c^2) \ge (a + b + c)^2, \tag{1}$$

$$(ab + bc + ca)^2 \ge 3abc(a + b + c). \tag{2}$$

Đẳng thức xảy ra ở (1) và (2) khi và chỉ khi $a = b = c$.

Trở lại bài toán. Điều kiện: $x \ge 0,\; y \ge 0,\; z \ge 0$. Đặt $\sqrt{x} = 2a;\; \sqrt{y} = 3b;\; \sqrt{z} = 6c$ ($a, b, c \ge 0$). Hệ phương trình trở thành

$$\begin{cases} a + b + c = abc & (3) \\ ab + bc + ca = 3 + \sqrt{1 + a^2} + \sqrt{1 + b^2} + \sqrt{1 + c^2}. & (4) \end{cases}$$

Từ (4) và (1) ta có

$$\begin{aligned}
(ab + bc + ca - 3)^2 &= \left(\sqrt{1 + a^2} + \sqrt{1 + b^2} + \sqrt{1 + c^2}\right)^2 \\
&\le 3(1 + a^2 + 1 + b^2 + 1 + c^2) = 3(a^2 + b^2 + c^2 + 3) \\
&\le 3\left((a + b + c)^2 - 2(ab + bc + ca) + 3\right) \\
\Rightarrow (ab + bc + ca)^2 &\le 3(a + b + c)^2 = 3abc(a + b + c) \quad (\text{do (3)}). \tag{5}
\end{aligned}$$

Từ (2) và (5) suy ra $(ab + bc + ca)^2 = 3abc(a + b + c) \Leftrightarrow a = b = c$. Thay vào (3) ta được $a = b = c = \sqrt{3}$, suy ra $x = 12;\; y = 27;\; z = 108$ (thỏa mãn điều kiện). Vậy hệ có nghiệm duy nhất $(x; y; z) = (12; 27; 108)$. $\blacksquare$

*Nhận xét (NGUYỄN ANH QUÂN):* Chỉ có ba bạn có lời giải đúng: Nguyễn Hải Toán (Bình Định), Nguyễn Hữu Hùng và Lê Quang Dũng (Thanh Hóa).

---

## Bài T5/434

*Cho đường tròn $(O)$. Từ một điểm $A$ nằm ngoài đường tròn, kẻ hai tiếp tuyến $AB, AC$ với đường tròn ($B, C$ là các tiếp điểm). Đường trung tuyến $BM$ của tam giác $ABC$ cắt $(O)$ ở $D$. Tia $AD$ cắt $(O)$ tại $E$. Chứng minh rằng $BE \parallel AC$.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/438/figures/fig-10-t5.svg' | relative_url }}" alt="Hình vẽ Bài T5/434">
</figure>

Từ $\widehat{MCD} = \widehat{MBC}$ suy ra $\triangle MCD \sim \triangle MBC$ (g.g), ta được $\dfrac{MC}{MB} = \dfrac{MD}{MC}$.

Vì $MC = MA$, nên $\dfrac{MA}{MB} = \dfrac{MD}{MA}$. Suy ra $\triangle AMD \sim \triangle BMA$ (c.g.c), nên $\widehat{MAD} = \widehat{MBA}$.

Mặt khác $\widehat{AEB} = \widehat{MBA} = \dfrac{1}{2}\operatorname{sđ}\widehat{BD}$. Vậy $\widehat{MAD} = \widehat{AEB}$, nên $AC \parallel BE$. $\blacksquare$

*Nhận xét (NGUYỄN THANH HỒNG):* Các bạn có lời giải tốt đến từ Phú Thọ, Vĩnh Phúc, Bắc Ninh, Đà Nẵng, Quảng Ngãi, Vĩnh Long.

---

## Bài T6/434

*Cho $a, b, c$ là độ dài các cạnh của một tam giác. Chứng minh rằng*

$$\sqrt{a^2 - (b - c)^2} + \sqrt{b^2 - (c - a)^2} + \sqrt{c^2 - (a - b)^2} \le \sqrt{ab} + \sqrt{bc} + \sqrt{ca} \le a + b + c.$$

**Lời giải.** BĐT cần chứng minh tương đương với

$$\sqrt{(a + b - c)(a - b + c)} + \sqrt{(b + c - a)(b - c + a)} + \sqrt{(c + a - b)(c - a + b)} \le \sqrt{ab} + \sqrt{bc} + \sqrt{ca} \le a + b + c. \tag{*}$$

Áp dụng các bất đẳng thức quen thuộc $|ax + by| \le \sqrt{(a^2 + b^2)(x^2 + y^2)}$ và $2\sqrt{ab} \le a + b$, ta có

$$\sqrt{(a + b - c)(a - b + c)} + \sqrt{(b + c - a)(b - c + a)} \le 2\sqrt{ab} \le a + b.$$

Tương tự cho hai cặp còn lại. Cộng theo vế ba BĐT trên và rút gọn, ta được BĐT $(*)$. Đẳng thức xảy ra khi và chỉ khi $a = b = c$. $\blacksquare$

*Nhận xét (NGUYỄN ANH DŨNG):* Bạn Nguyễn Văn Thế (Hà Tĩnh) đưa ra BĐT tổng quát với căn bậc $n$ ($n \ge 2$). Nhiều bạn ở Vĩnh Phúc, Bắc Ninh, Nghệ An, Quảng Ngãi, Quảng Nam, TP. Hồ Chí Minh có bài giải tốt.

---

## Bài T7/434

*Cho đường tròn $(O)$ nội tiếp tam giác $ABC$. Các tiếp tuyến của $(O)$ song song với các cạnh của tam giác, cắt các cạnh của tam giác $ABC$ tại $6$ điểm $M, N, P, Q, R$ và $S$ ($M, S \in AB;\; N, P \in AC;\; Q, R \in BC$). Gọi $l_1, l_2, l_3$ lần lượt là độ dài các đường phân giác trong xuất phát từ các đỉnh $A, B, C$ của các tam giác $AMN, BSR, CPQ$. Chứng minh rằng*

$$\frac{1}{l_1^2} + \frac{1}{l_2^2} + \frac{1}{l_3^2} \ge \frac{81}{p^2}$$

*với $p$ là nửa chu vi tam giác $ABC$.*

**Lời giải.** Giả sử $l_a, l_b, l_c$ theo thứ tự là độ dài các đường phân giác trong kẻ từ $A, B, C$ của tam giác $ABC$. Khi đó $l_a = \dfrac{2AB \cdot AC\cos\frac{A}{2}}{AB + AC}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/438/figures/fig-10-t7.svg' | relative_url }}" alt="Hình vẽ Bài T7/434">
</figure>

Kí hiệu $p_1, p_2, p_3$ lần lượt là nửa chu vi các tam giác $AMN, BSR, CPQ$. Vì $MN \parallel BC$ nên $\dfrac{AM}{AB} = \dfrac{AN}{AC} = \dfrac{MN}{BC} = \dfrac{p_1}{p}$, suy ra $l_a = \dfrac{p}{p_1}l_1$. Tương tự $l_b = \dfrac{p}{p_2}l_2;\; l_c = \dfrac{p}{p_3}l_3$.

Từ tính chất tiếp tuyến ta có $p_1 + p_2 + p_3 = p$, do đó

$$\frac{l_a}{l_1} + \frac{l_b}{l_2} + \frac{l_c}{l_3} = p\left(\frac{1}{p_1} + \frac{1}{p_2} + \frac{1}{p_3}\right) \ge 9. \tag{1}$$

Mặt khác, theo BĐT Bunyakovsky ta có $\left(\dfrac{l_a}{l_1} + \dfrac{l_b}{l_2} + \dfrac{l_c}{l_3}\right)^2 \le (l_a^2 + l_b^2 + l_c^2)\left(\dfrac{1}{l_1^2} + \dfrac{1}{l_2^2} + \dfrac{1}{l_3^2}\right)$.

Lại có $l_a^2 = \dfrac{4bc}{(b + c)^2}p(p - a) \le p(p - a)$, tương tự $l_b^2 \le p(p - b);\; l_c^2 \le p(p - c)$. Vậy

$$l_a^2 + l_b^2 + l_c^2 \le p(p - a + p - b + p - c) = p^2 \Rightarrow \left(\frac{l_a}{l_1} + \frac{l_b}{l_2} + \frac{l_c}{l_3}\right)^2 \le p^2\left(\frac{1}{l_1^2} + \frac{1}{l_2^2} + \frac{1}{l_3^2}\right). \tag{2}$$

Từ (1) và (2) suy ra $\dfrac{1}{l_1^2} + \dfrac{1}{l_2^2} + \dfrac{1}{l_3^2} \ge \dfrac{81}{p^2}$ (đpcm). Đẳng thức xảy ra khi và chỉ khi tam giác $ABC$ đều. $\blacksquare$

*Nhận xét (HỒ QUANG VINH):* Nhiều bạn giải tốt bài toán này (Hà Nội, Vĩnh Phúc, Hòa Bình, Hưng Yên, Nam Định, Thanh Hóa, Nghệ An, Hà Tĩnh, Gia Lai, Long An, TP. Hồ Chí Minh).

---

## Bài T8/434

*Cho tam giác $ABC$ thỏa mãn điều kiện $\tan\dfrac{B}{2}\tan\dfrac{C}{2} = \dfrac{1}{3}$. Giải phương trình $x^2 + x - \cos A - \dfrac{1}{4}\cos(B - C) = 0$.*

**Lời giải.** Ta có $\tan\dfrac{B}{2}\tan\dfrac{C}{2} = \dfrac{1}{3} \Leftrightarrow 3\sin\dfrac{B}{2}\sin\dfrac{C}{2} = \cos\dfrac{B}{2}\cos\dfrac{C}{2}$

$$\Leftrightarrow \frac{3}{2}\left(\cos\frac{B - C}{2} - \cos\frac{B + C}{2}\right) = \frac{1}{2}\left(\cos\frac{B + C}{2} + \cos\frac{B - C}{2}\right) \Leftrightarrow \cos\frac{B - C}{2} = 2\cos\frac{B + C}{2}$$

$$\Rightarrow \cos^2\frac{B - C}{2} = 4\sin^2\frac{A}{2} \Leftrightarrow 1 + \cos(B - C) = 4(1 - \cos A) \Leftrightarrow 4\cos A + \cos(B - C) = 3.$$

Do đó PT đã cho trở thành $x^2 + x - \dfrac{3}{4} = 0 \Leftrightarrow x = \dfrac{1}{2}$ hoặc $x = -\dfrac{3}{2}$. Tập nghiệm là $\left\{-\dfrac{3}{2};\, \dfrac{1}{2}\right\}$. $\blacksquare$

*Nhận xét (PHẠM THỊ BẠCH NGỌC):* Rất nhiều bạn tham gia giải và cho đáp số đúng.

---

## Bài T9/434

*Tìm tất cả các số thực $x$ sao cho $\left\{\dfrac{x^2 + 1}{x^2 + x + 1}\right\} = \dfrac{1}{2}$, trong đó kí hiệu $\{a\}$ là phần lẻ của $a$, tức là $\{a\} = a - [a]$.*

**Lời giải.** *(Theo bạn Đào Xuân Hiệp, 10A1, THPT chuyên Vĩnh Phúc, Vĩnh Phúc)*

Đặt $a = \dfrac{x^2 + 1}{x^2 + x + 1}$. Dễ thấy $0 < a \le 2$. Mà $\{a\} = \dfrac{1}{2}$ nên $a = \dfrac{1}{2}$ hoặc $a = \dfrac{3}{2}$.
- Nếu $a = \dfrac{1}{2}$ thì $\dfrac{x^2 + 1}{x^2 + x + 1} = \dfrac{1}{2} \Leftrightarrow x^2 - x + 1 = 0$, phương trình vô nghiệm.
- Nếu $a = \dfrac{3}{2}$ thì $\dfrac{x^2 + 1}{x^2 + x + 1} = \dfrac{3}{2} \Leftrightarrow x^2 + 3x + 1 = 0 \Leftrightarrow x = \dfrac{-3 \pm \sqrt{5}}{2}$. $\blacksquare$

*Nhận xét (ĐẶNG HÙNG THẮNG):* Đây là bài toán dành cho THCS, tuyên dương các bạn THCS ở Thanh Hóa, Quảng Nam, Phú Thọ, TP. Hồ Chí Minh có lời giải tốt.

---

## Bài T10/434

*Cho dãy số $(x_n)$ được xác định bởi $x_{n+1} = x_n + \dfrac{1}{x_n} + \dfrac{2}{x_n^2} + \dfrac{3}{x_n^3} + \dots + \dfrac{2011}{x_n^{2011}} + \dfrac{2012}{x_n^{2012}}$ ($n \in \mathbb{N}^*$) với $x_1 > 0$ cho trước. Tìm các số $\alpha$ để dãy $(nx_n^\alpha)$ có giới hạn và giới hạn là một số khác không.*

**Lời giải.** Chú ý $x_{n+1} > x_n + \dfrac{1}{x_n},\; \forall n \ge 1$ nên $x_{n+1}^2 > \left(x_n + \dfrac{1}{x_n}\right)^2 = x_n^2 + 2 + \dfrac{1}{x_n^2} > x_n^2 + 2$.

Bởi vậy $\forall n \in \mathbb{N}^*,\; n \ge 2$: $x_n^2 > x_1^2 + 2(n - 1)$. Suy ra $x_n > 1,\; \forall n \ge 2$ và $\lim\limits_{n \to +\infty} x_n = +\infty$ $(1)$.

Đặt $x_{n+1} = x_n + \dfrac{1}{x_n} + k_n$, với $k_n = \dfrac{2}{x_n^2} + \dots + \dfrac{2012}{x_n^{2012}}$. Từ $x_n > 1$ suy ra $0 < k_n < \dfrac{t}{x_n^2}$ với $t = 2 + 3 + \dots + 2012$ $(2)$.

Do đó

$$x_{n+1}^2 - x_n^2 = \left(x_n + \frac{1}{x_n} + k_n\right)^2 - x_n^2 = \frac{1}{x_n^2} + k_n^2 + 2 + 2x_nk_n + \frac{2k_n}{x_n} \to 2 \quad \text{khi } n \to +\infty.$$

Áp dụng Định lí trung bình Cesaro: $\dfrac{x_n^2}{n} = \dfrac{(x_n^2 - x_{n-1}^2) + \dots + (x_2^2 - x_1^2) + x_1^2}{n} \to 2$ khi $n \to +\infty$, tức là $\lim\limits_{n \to +\infty} \dfrac{n}{x_n^2} = \dfrac{1}{2}$.

- Nếu $\alpha > -2$ thì $nx_n^\alpha = x_n^{\alpha + 2} \cdot nx_n^{-2} \to +\infty$.
- Nếu $\alpha < -2$ thì $nx_n^\alpha = x_n^{\alpha + 2} \cdot nx_n^{-2} \to 0$.

Vậy $\alpha = -2$ là số duy nhất thỏa mãn bài toán. $\blacksquare$

*Nhận xét (NGUYỄN MINH ĐỨC):* Trình bày kèm chứng minh định lí trung bình Cesaro. Các bạn có lời giải đúng: Hưng Yên, Hà Nam, Thanh Hóa, Quảng Trị.

---

## Bài T11/434

*Tìm tất cả các hàm số $f : \mathbb{R} \to \mathbb{R}$ thỏa mãn $f(xf(y) + 3y^2) + f(3xy + y) = f(3y^2 + x) + 4xy - x + y$ với mọi $x, y \in \mathbb{R}$.*

**Lời giải.** *(Theo đa số các bạn)* Thay $x = 0$ vào đẳng thức đã cho, ta được

$$f(3y^2) + f(y) = f(3y^2) + y, \quad \forall y \in \mathbb{R}, \quad \text{hay} \quad f(y) = y.$$

Thử lại ta thấy hàm số $f(x) = x$ thỏa mãn điều kiện bài ra. $\blacksquare$

*Nhận xét (NGUYỄN VĂN MẬU):* Rất nhiều bạn trên cả nước có lời giải đúng.

---

## Bài T12/434

*Cho tứ diện $ABCD$ với trọng tâm $G$. Các điểm $X, Y, Z, T$ theo thứ tự thuộc các mặt $(BCD), (CDA), (DAB), (ABC)$ sao cho $XY, YZ, ZT, TX$ theo thứ tự song song với $GA, GB, GC, GD$. Tính tỉ số thể tích của các khối tứ diện $ABCD$ và $XYZT$.*

**Lời giải.** Kí hiệu $\left[\dfrac{A_1}{\alpha_1}, \dots, \dfrac{A_n}{\alpha_n}\right]$ chỉ tâm tỉ cự của hệ điểm $A_1, \dots, A_n$ với các hệ số $\alpha_1, \dots, \alpha_n$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/438/figures/fig-10-t12.svg' | relative_url }}" alt="Hình vẽ Bài T12/434">
</figure>

Giả sử $X = \left[\dfrac{B}{\beta}, \dfrac{C}{\gamma}, \dfrac{D}{\delta}\right]$ ($\beta + \gamma + \delta = 1$) $(1)$. Gọi $A' = AG \cap (BCD)$ là trọng tâm tam giác $BCD$, nên $A' = \left[\dfrac{B}{\beta}, \dfrac{C}{\beta}, \dfrac{D}{\beta}\right]$, suy ra $X = \left[\dfrac{A'}{3\beta}, \dfrac{C}{\gamma - \beta}, \dfrac{D}{\delta - \beta}\right]$.

Thực hiện liên tiếp 4 phép chiếu song song:
- Theo phương $GA$ xuống $(CDA)$: $Y = \left[\dfrac{C}{\gamma - \beta}, \dfrac{D}{\delta - \beta}, \dfrac{A}{3\beta}\right]$.
- Theo phương $GB$ xuống $(DAB)$: $Z = \left[\dfrac{D}{\delta - \gamma}, \dfrac{A}{4\beta - \gamma}, \dfrac{B}{3(\gamma - \beta)}\right]$.
- Theo phương $GC$ xuống $(ABC)$: $T = \left[\dfrac{A}{4\beta - \delta}, \dfrac{B}{4\gamma - 3\beta - \delta}, \dfrac{C}{3(\delta - \gamma)}\right]$.
- Theo phương $GD$ (in nhầm $GA$) xuống $(BCD)$: $X = \left[\dfrac{B}{4\gamma - 7\beta}, \dfrac{C}{4\delta - 3\gamma - 4\beta}, \dfrac{D}{3(4\beta - \delta)}\right]$ $(2)$.

Đồng nhất (1) và (2) tìm được $\beta = \dfrac{1}{6};\; \gamma = \dfrac{1}{3};\; \delta = \dfrac{1}{2}$, từ đó $\dfrac{1}{6}\overrightarrow{XB} + \dfrac{1}{3}\overrightarrow{XC} + \dfrac{1}{2}\overrightarrow{XD} = \vec{0}$ và $\dfrac{1}{6}\overrightarrow{YC} + \dfrac{1}{3}\overrightarrow{YD} + \dfrac{1}{2}\overrightarrow{YA} = \vec{0}$.

Suy ra $\overrightarrow{XY} + \dfrac{1}{6}(\overrightarrow{GB} + \overrightarrow{GC} + \overrightarrow{GD}) - \dfrac{1}{2}\overrightarrow{GA} = \vec{0} \Rightarrow \overrightarrow{XY} = \dfrac{2}{3}\overrightarrow{GA}$. Tương tự $\overrightarrow{YZ} = \dfrac{2}{3}\overrightarrow{GB},\; \overrightarrow{ZT} = \dfrac{2}{3}\overrightarrow{GC}$.

Vậy

$$V_{XYZT} = \frac{1}{6}\left|[\overrightarrow{XY}, \overrightarrow{YZ}] \cdot \overrightarrow{ZT}\right| = \frac{1}{6}\left|\left[\frac{2}{3}\overrightarrow{GA}, \frac{2}{3}\overrightarrow{GB}\right] \cdot \frac{2}{3}\overrightarrow{GC}\right| = \frac{8}{27}V_{GABC} = \frac{8}{27} \cdot \frac{1}{4}V_{ABCD} = \frac{2}{27}V_{ABCD}.$$

Do đó $\dfrac{V_{ABCD}}{V_{XYZT}} = \dfrac{27}{2}$. $\blacksquare$

*Nhận xét (NGUYỄN MINH HÀ):* Bài toán này khó, không có bạn nào tham gia giải.

---

## Bài L1/434

*Hai hòn đá được ném từ cùng một điểm trên một ngọn tháp cao với cùng góc ném $\alpha$ so với phương ngang (ném chếch lên trên) và cùng vận tốc ban đầu $v_0$ nhưng ném cách nhau một khoảng thời gian là $\Delta t$. Xác định khoảng cách nhỏ nhất giữa hai hòn đá và thời điểm đạt khoảng cách đó. Bỏ qua sức cản của không khí.*

**Lời giải.** Chọn gốc tọa độ tại điểm ném, gốc thời gian lúc ném hòn đá 2. Khi hòn đá 2 bắt đầu được ném thì hòn đá 1 có độ dời $\Delta\vec{r}_0 = \vec{v}_0\Delta t + \dfrac{\vec{g}\Delta t^2}{2}$ và vận tốc $\vec{v} = \vec{v}_0 + \vec{g}\Delta t$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/438/figures/fig-10-l1.svg' | relative_url }}" alt="Hình vẽ Bài L1/434">
</figure>

Phương trình độ dời của hai hòn đá: $\Delta\vec{r}_1(t) = \vec{v}_0(t + \Delta t) + \dfrac{\vec{g}(t + \Delta t)^2}{2}$, $\Delta\vec{r}_2(t) = \vec{v}_0t + \dfrac{\vec{g}t^2}{2}$.

Vectơ độ dời của hòn đá 1 so với hòn đá 2 là $\vec{S} = \Delta\vec{r}_1(t) - \Delta\vec{r}_2(t) = \Delta\vec{r}_0 + \vec{g}\Delta t \cdot t$, cho thấy hòn đá 1 chuyển động thẳng đứng với vận tốc $\vec{g}\Delta t$ so với hòn đá 2.

- Nếu $\Delta t < \dfrac{2v_0\sin\alpha}{g}$ thì khoảng cách nhỏ nhất đạt được khi hai hòn đá cùng độ cao ($S_y = 0$), tại thời điểm $t = \dfrac{v_0\sin\alpha}{g} - \dfrac{\Delta t}{2}$, với giá trị $S_1 = v_0\cos\alpha\Delta t$.
- Nếu $\Delta t \ge \dfrac{2v_0\sin\alpha}{g}$ thì khoảng cách nhỏ nhất đạt được lúc $t = 0$:

$$S_2 = |\Delta\vec{r}_0| = \sqrt{(v_0\cos\alpha\Delta t)^2 + \left(v_0\sin\alpha\Delta t - \frac{g\Delta t^2}{2}\right)^2}. \quad \blacksquare$$

*Nhận xét (NGUYỄN XUÂN QUANG):* Các bạn có lời giải đúng: Vĩnh Phúc (Nguyễn Mạnh Dũng, Nguyễn Mạnh Dân), Hưng Yên (Nguyễn Hoài Nam), Nghệ An (Lê Xuân Bảo).

---

## Bài L2/434

*Từ một trạm phát điện đặt tại vị trí $M$, điện năng được truyền tải đến nơi tiêu thụ $N$, cách $M$ $180\text{ km}$. Biết đường dây có điện trở tổng cộng $80\,\Omega$ (coi dây tải điện là đồng chất có điện trở tỉ lệ thuận với chiều dài của dây). Do có sự cố, đường dây bị rò điện tại điểm $Q$ (hai dây tải điện $MN$ và $M'N'$ bị nối tắt bởi một vật có điện trở với giá trị xác định $R$). Để xác định vị trí $Q$, trước tiên người ta ngắt đường dây khỏi máy phát và tải tiêu thụ sau đó dùng nguồn điện không đổi $12\text{ V}$, điện trở trong không đáng kể, nối vào hai đầu $M$ và $M'$ của hai dây tải điện. Khi hai đầu dây $N$ và $N'$ để hở thì cường độ dòng điện qua nguồn là $0{,}40\text{ A}$, còn khi hai đầu dây $N$ và $N'$ được nối tắt bởi một đoạn dây có điện trở không đáng kể thì cường độ dòng điện qua nguồn là $0{,}42\text{ A}$. Khoảng cách $MQ$ bằng bao nhiêu?*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/438/figures/fig-10-l2.svg' | relative_url }}" alt="Sơ đồ mạch điện Bài L2/434">
</figure>

Điện trở đoạn dây $MN$ và $M'N'$ là $R_{MN} = R_{M'N'} = \dfrac{80}{2} = 40\,(\Omega)$. Gọi điện trở đoạn dây $MQ$ và $M'Q'$ là $R_1$ ($R_1 \le 40\,\Omega$), suy ra $R_{QN} = R_{Q'N'} = 40 - R_1$.

a) Khi để hở $N$ và $N'$: $R_{MM'} = 2R_1 + R$, nên $I_{MM'} = \dfrac{12}{2R_1 + R} = 0{,}4 \Rightarrow R = 30 - 2R_1$ $(1)$.

b) Khi nối tắt $N$ và $N'$: $R_{\text{tđ}} = 2R_1 + \dfrac{R(80 - 2R_1)}{R + 80 - 2R_1}$. Từ $I_{\text{tđ}} = \dfrac{12}{R_{\text{tđ}}} = 0{,}42 \Rightarrow R_{\text{tđ}} = \dfrac{200}{7}\,(\Omega)$ $(2)$.

Thay (1) vào (2) thu được $7R_1^2 - 200R_1 + 1300 = 0 \Leftrightarrow R_1 = 10\,(\Omega)$ hoặc $R_1 = \dfrac{130}{7}\,(\Omega)$.

Do $R > 0 \Rightarrow R_1 < 15\,\Omega$, nên nhận $R_1 = 10\,\Omega$. Khoảng cách $MQ = 180 \cdot \dfrac{10}{40} = 45\,(\text{km})$. $\blacksquare$

*Nhận xét (ĐẶNG THANH HẢI):* Các bạn có lời giải đúng đến từ Thái Nguyên, Vĩnh Phúc, Hưng Yên, Thái Bình, Thanh Hóa, Quảng Ngãi.
