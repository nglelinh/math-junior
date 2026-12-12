---
layout: thtt_article
title: "Giải bài kì trước (Các bài của Số 457)"
slug: "08-giai-bai-ky-truoc-457"
section: "Giải bài kì trước"
author: "Ban Biên tập THTT"
issue: 461
month: "11"
year: 2015
magazine_pages: "18–26"
pages: "18–26"
lang: vi
permalink: /thtt/461/08-giai-bai-ky-truoc-457/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/461/photos/header-giai-bai-ky-truoc.webp' | relative_url }}" alt="Giải bài kỳ trước">
</figure>

## Bài T1/457

*Tìm số tự nhiên $n$ thỏa mãn điều kiện $2 \cdot 2^2 + 3 \cdot 2^3 + 4 \cdot 2^4 + \ldots + n \cdot 2^n = 2^{n+34}$.*

**Lời giải.** Đặt $S = 2 \cdot 2^2 + 3 \cdot 2^3 + 4 \cdot 2^4 + \ldots + (n - 1)2^{n-1} + n \cdot 2^n$ thì

$$\begin{aligned}
S = 2S - S &= 2 \cdot 2^3 + 3 \cdot 2^4 + 4 \cdot 2^5 + \ldots + (n - 1)2^n + n \cdot 2^{n+1} \\
&\quad - \left(2 \cdot 2^2 + 3 \cdot 2^3 + 4 \cdot 2^4 + \ldots + (n - 1)2^{n-1} + n \cdot 2^n\right) \\
&= n \cdot 2^{n+1} - 2^3 - \left(2^3 + 2^4 + \ldots + 2^{n-1} + 2^n\right).
\end{aligned}$$

Đặt $T = 2^3 + 2^4 + \ldots + 2^{n-1} + 2^n$ thì $T = 2T - T = 2^4 + 2^5 + \ldots + 2^n + 2^{n+1} - (2^3 + 2^4 + \ldots + 2^{n-1} + 2^n) = 2^{n+1} - 2^3$. Thay vào đẳng thức của $S$ được $S = n \cdot 2^{n+1} - 2^3 - (2^{n+1} - 2^3) = (n - 1)2^{n+1}$.

Theo giả thiết $S = 2^{n+34}$ nên $(n - 1)2^{n+1} = 2^{n+34}$, suy ra $n - 1 = 2^{33}$, hay là $n = 1 + 2^{33} = 8589934593$. $\blacksquare$

*Nhận xét (Việt Hải):* Nhiều bạn ở Phú Thọ, Vĩnh Phúc, Nghệ An, Hà Tĩnh, Quảng Ngãi, Cần Thơ có lời giải đúng.

## Bài T2/457

*Tìm các số nguyên $a, b, c$ để có $|a - b| + |b - c| + |c - a| = 2014^a + 2015^a$.*

**Lời giải.** Với $x \in \mathbb{Z}$ ta có $|x| + x = \begin{cases} 2x & \text{nếu } x > 0 \\ 0 & \text{nếu } x \le 0 \end{cases}$, do đó $|x| + x$ luôn là số chẵn $\forall x \in \mathbb{Z}$. Đặt $A = |a - b| + |b - c| + |c - a|$, ta có

$$A = |a - b| + (a - b) + |b - c| + (b - c) + |c - a| + (c - a)$$

suy ra $A$ là số chẵn. Xét các trường hợp:
- a) Nếu $a$ là số nguyên âm thì $2014^a + 2015^a$ không là số nguyên (không thỏa mãn).
- b) Nếu $a$ là số nguyên dương thì $2014^a + 2015^a$ là số lẻ (không thỏa mãn).
- c) Nếu $a = 0$ thì ta có $|b| + |b - c| + |c| = 2$. Vì $|b| + |b - c| + |c| \ge |b| + |b| = 2|b|$ nên $|b| \le 1$, suy ra $b \in \{-1; 0; 1\}$.
  - Với $b = -1$ ta có $|-1 - c| + |c| = 1 \Rightarrow c = 0,\; c = -1$.
  - Với $b = 0$ ta có $|c| = 1 \Rightarrow c = \pm 1$.
  - Với $b = 1$ ta có $|1 - c| + |c| = 1 \Rightarrow c = 0,\; c = 1$.

Vậy các bộ số nguyên $(a; b; c)$ cần tìm là $(0; -1; 0),\; (0; -1; -1),\; (0; 0; 1),\; (0; 0; -1),\; (0; 1; 0),\; (0; 1; 1)$. $\blacksquare$

*Nhận xét (Nguyễn Xuân Bình):* Bài toán tương đối dễ, nhiều bạn lập luận để dẫn đến $a = 0$ chưa chặt chẽ hoặc xét thiếu trường hợp. Các bạn có lời giải tốt đến từ Vĩnh Phúc, Nghệ An, Hà Tĩnh, Quảng Ngãi.

## Bài T3/457

*Cho $f(x)$ là đa thức có hệ số nguyên và $f(1) = 2$. Chứng minh rằng $f(7)$ không thể là số chính phương.*

**Lời giải.**
- Ta có bổ đề: *"Nếu $f(x)$ là một đa thức có các hệ số nguyên và $a, b$ là hai số nguyên thì $f(a) - f(b)$ chia hết cho $a - b$"*. Thật vậy, đặt $f(x) = \alpha_0 x^n + \alpha_1 x^{n-1} + \ldots + \alpha_{n-1} x + \alpha_n$ với $\alpha_0, \alpha_1, \ldots, \alpha_n$ là các số nguyên. Khi đó

$$f(a) - f(b) = \alpha_0(a^n - b^n) + \alpha_1(a^{n-1} - b^{n-1}) + \ldots + \alpha_{n-1}(a - b).$$

Mà với $k \in \mathbb{N}^*$ ta có $a^k - b^k = (a - b)(a^{k-1} + a^{k-2}b + \ldots + ab^{k-2} + b^{k-1})$. Suy ra $f(a) - f(b) \;\vdots\; (a - b)$.
- Áp dụng bổ đề trên ta có $f(7) - f(1) \;\vdots\; (7 - 1)$, suy ra $f(7) - 2 \;\vdots\; 6$ (do $f(1) = 2$) hay $f(7) = 6q + 2$. Mặt khác, ta dễ dàng kiểm tra một số chính phương khi chia cho $6$ chỉ có thể dư $0, 1, 3, 4$. Suy ra $f(7)$ không thể là số chính phương. $\blacksquare$

*Nhận xét (Nguyễn Anh Quân):* Ngoài cách trên, bạn Đồng Xuân Luân (9B, THCS Hợp Tiến, Nam Sách, Hải Dương) viết $f(x) - 2 = (x - 1)q(x)$ suy ra $f(7) = 6q(7) + 2$. Nhiều bạn ở Vĩnh Phúc, Nghệ An, Phú Thọ, Thanh Hóa, Hà Nội, Kon Tum, Hải Phòng được tuyên dương.

## Bài T4/457

*Cho tam giác nhọn $ABC$ với các đường cao $AH, BK$. Gọi $M$ là trung điểm của $AB$. Đường thẳng $CM$ cắt $HK$ tại $D$. Kẻ $AL$ vuông góc với $BD$ tại $L$. Chứng minh rằng đường tròn đi qua ba điểm $C, K, L$ tiếp xúc với đường thẳng $BC$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/461/figures/fig-08-t4-457.svg' | relative_url }}" alt="Hình vẽ Bài T4/457">
</figure>

**Lời giải.**

*Cách 1.* Từ giả thiết suy ra năm điểm $A, B, H, K, L$ cùng thuộc đường tròn tâm $M$ đường kính $AB$. Gọi $E$ là giao điểm thứ hai của $CM$ với đường tròn ngoại tiếp tam giác $MHK$.

Dễ thấy $\triangle DBH \backsim \triangle DKL$, $\triangle DMH \backsim \triangle DKE$. Suy ra $\dfrac{DB}{DK} = \dfrac{DH}{DL}$ và $\dfrac{DM}{DK} = \dfrac{DH}{DE}$, do đó

$$DB \cdot DL = DK \cdot DH = DM \cdot DE \Rightarrow \frac{DB}{DE} = \frac{DM}{DL}.$$

Suy ra $\triangle DBM \backsim \triangle DEL$ (c.g.c), nên $\widehat{DBM} = \widehat{DEL}$. Mặt khác, vì tứ giác $BLKA$ nội tiếp nên $\widehat{LBA} = \widehat{CKL}$, do đó $\widehat{CKL} = \widehat{LED} \Rightarrow$ tứ giác $CKLE$ nội tiếp. Ta có

$$\widehat{CKE} = \widehat{CKH} - \widehat{EKH} = \widehat{ABH} - \widehat{EMH} = \widehat{MHB} - \widehat{CMH} = \widehat{ECH}.$$

Vậy $BC$ là tiếp tuyến của đường tròn ngoại tiếp tam giác $CKE$, hay đường tròn ngoại tiếp tam giác $CKL$ tiếp xúc với $BC$.

*Cách 2.* Gọi $F$ là giao điểm của $BK$ và $HL$. Vì $\widehat{CKF} = \widehat{CLF} = 90^\circ$ nên tứ giác $CLKF$ nội tiếp đường tròn đường kính $CF$. Kết hợp với tứ giác $AKLH$ nội tiếp ta có $\widehat{HAK} = \widehat{KLF} = \widehat{KCF}$. Suy ra $AH \parallel FC$, nên $FC \perp BC$. Do đó $BC$ tiếp xúc với đường tròn ngoại tiếp tam giác $CKL$. $\blacksquare$

*Nhận xét (Nguyễn Thanh Hồng):* Chỉ có ba bạn có lời giải tốt: Trần Quốc Lập, Trần Mạnh Cường (9A3, THCS Lâm Thao, Phú Thọ) và Nguyễn Trọng Bằng (8A2, THCS thị trấn Quán Hành, Nghi Lộc, Nghệ An).

## Bài T5/457

*Giải hệ phương trình:*

$$\begin{cases} 9x^3 + 2x + (y - 1)\sqrt{1 - 3y} = 0 & (1) \\ 9x^2 + y^2 + \sqrt{5 - 6x} = 6 & (2) \end{cases} \quad (x, y \in \mathbb{R}).$$

**Lời giải.** ĐK: $x \le \dfrac{5}{6};\; y \le \dfrac{1}{3}$.

*Cách 1.* Biến đổi PT $(1)$ thành

$$x(9x^2 + 2) = (1 - y)\sqrt{1 - 3y} \Leftrightarrow 3x(9x^2 + 2) = (3 - 3y)\sqrt{1 - 3y} \tag{3}$$

Đặt $a = 3x;\; b = \sqrt{1 - 3y}$ thì PT $(3)$ trở thành $a(a^2 + 2) = b(b^2 + 2) \Leftrightarrow (a - b)(a^2 + ab + b^2 + 2) = 0$. Do $a^2 + ab + b^2 + 2 = \left(a + \dfrac{b}{2}\right)^2 + \dfrac{3}{4}b^2 + 2 > 0$ với mọi $a, b \in \mathbb{R}$; suy ra $a = b$.

Từ đó $3x = \sqrt{1 - 3y}$ $(4)$ $\Rightarrow 9x^2 = 1 - 3y;\; 6x = 2\sqrt{1 - 3y}$. Thay vào PT $(2)$ ta được

$$\begin{aligned}
&y^2 - 3y + 1 + \sqrt{5 - 2\sqrt{1 - 3y}} = 6 \Leftrightarrow (y^2 - 3y - 4) + \left(\sqrt{5 - 2\sqrt{1 - 3y}} - 1\right) = 0 \\
&\Leftrightarrow (y + 1)(y - 4) + \frac{4 - 2\sqrt{1 - 3y}}{\sqrt{5 - 2\sqrt{1 - 3y}} + 1} = 0 \Leftrightarrow (y + 1)\left[y - 4 + \frac{6}{\left(\sqrt{5 - 2\sqrt{1 - 3y}} + 1\right)(2 + \sqrt{1 - 3y})}\right] = 0.
\end{aligned}$$

Do $y \le \dfrac{1}{3}$ nên biểu thức trong ngoặc vuông ở trên không vượt quá $\dfrac{1}{3} - 4 + \dfrac{6}{1 \cdot 2} = -\dfrac{2}{3} < 0$. Suy ra $y + 1 = 0 \Leftrightarrow y = -1$ (thỏa mãn ĐK). Thay vào $(4)$ ta tìm được $x = \dfrac{2}{3}$ (thỏa mãn ĐK). Vậy hệ phương trình có nghiệm duy nhất $(x; y) = \left(\dfrac{2}{3}; -1\right)$.

*Cách 2.* Ta có PT $(1) \Leftrightarrow 27x^3 + 6x + 3(y - 1)\sqrt{1 - 3y} = 0 \Leftrightarrow (3x)^3 - (\sqrt{1 - 3y})^3 + 2(3x - \sqrt{1 - 3y}) = 0 \Leftrightarrow (3x - \sqrt{1 - 3y})(9x^2 + 3x\sqrt{1 - 3y} + 3 - 3y) = 0$. Do $9x^2 + 3x\sqrt{1 - 3y} + 3 - 3y = \left(3x + \dfrac{\sqrt{1 - 3y}}{2}\right)^2 + \dfrac{3}{4}(\sqrt{1 - 3y})^2 + 2 > 0$ suy ra $3x = \sqrt{1 - 3y}$. Đến đây giải tiếp như cách 1. $\blacksquare$

*Nhận xét (Phạm Thị Bạch Ngọc):* Mấu chốt của bài toán là chỉ ra $3x = \sqrt{1 - 3y}$ không dùng đạo hàm (phù hợp bậc THCS). Tuyên dương các bạn có lời giải tốt từ Hà Nội, Hải Dương, Quảng Bình, Nghệ An, Quảng Trị, Quảng Ngãi.

## Bài T6/457

*Cho $f(x)$ là đa thức bậc ba với hệ số cao nhất là $2$ và thỏa mãn: $f(2014) = 2015,\; f(2015) = 2016$. Tính $f(2016) - f(2013)$.*

**Lời giải (Theo đa số các bạn).** Đặt $g(x) = f(x) - x - 1 \Rightarrow f(x) = g(x) + x + 1$. Suy ra $g(2014) = g(2015) = 0$. Vậy $x = 2014$ và $x = 2015$ là hai nghiệm của $g(x)$. Vì $f(x)$ là đa thức bậc ba với hệ số cao nhất là $2$ nên $g(x)$ cũng là đa thức bậc ba với hệ số cao nhất là $2$. Do đó $g(x) = 2(x - 2014)(x - 2015)(x - a)$.

Ta có $f(2016) - f(2013) = g(2016) - g(2013) + 3 = 2 \cdot 2 \cdot 1 \cdot (2016 - a) - 2 \cdot (-1)(-2)(2013 - a) + 3 = 15$. $\blacksquare$

*Nhận xét (Trần Hữu Nam):* Có thể dùng đa thức nội suy Lagrange với 4 mốc $2013, 2014, 2015, 2016$: $f(x) = \displaystyle\sum_{k=2013}^{2016} \frac{f(x_k)\varphi(x)}{\varphi'(x_k)(x - x_k)}$ với $\varphi(x) = (x - 2013)(x - 2014)(x - 2015)(x - 2016)$. Do hệ số cao nhất của $f(x)$ là $2$ nên $2 = -\dfrac{1}{6}f(2013) + \dfrac{1}{2}f(2014) - \dfrac{1}{2}f(2015) + \dfrac{1}{6}f(2016) \Leftrightarrow f(2016) - f(2013) = 15$. Đông đảo bạn đọc trên cả nước có lời giải ngắn gọn.

## Bài T7/457

*Ký hiệu $S_{tp},\; V$ theo thứ tự là diện tích toàn phần và thể tích của tứ diện $ABCD$. Chứng minh rằng $\left(\dfrac{1}{6}S_{tp}\right)^3 \ge \sqrt{3}V^2$.*

**Lời giải.** Trước hết xin phát biểu không chứng minh một bổ đề quen thuộc:

*Bổ đề.* Với mọi tam giác $ABC$ ($BC = a,\; CA = b,\; AB = c$), ta có $(a + b + c)^2 \ge 12\sqrt{3}S_{ABC}$. Đẳng thức xảy ra khi và chỉ khi tam giác $ABC$ đều.

Trở lại bài toán T7/457. Gọi $H$ là hình chiếu của $D$ trên mặt phẳng $(ABC)$; $E, F, G$ theo thứ tự là hình chiếu của $H$ trên $BC, CA, AB$. Đặt $DH = h;\; HE = x;\; HF = y;\; HG = z$; $S_{BCD} = S_A;\; S_{CDA} = S_B;\; S_{DAB} = S_C;\; S_{ABC} = S_D$. Dễ thấy

$$\begin{aligned}
S_A + S_B + S_C &= \frac{1}{2}(BC \cdot DE + CA \cdot DF + AB \cdot DG) \\
&= \frac{1}{2}\left(a\sqrt{h^2 + x^2} + b\sqrt{h^2 + y^2} + c\sqrt{h^2 + z^2}\right) \quad (\text{theo định lý Pythagoras}) \\
&= \frac{1}{2}\left(\sqrt{(ah)^2 + (ax)^2} + \sqrt{(bh)^2 + (by)^2} + \sqrt{(ch)^2 + (cz)^2}\right) \\
&\ge \frac{1}{2}\sqrt{(a + b + c)^2 h^2 + (ax + by + cz)^2} \quad (\text{theo BĐT Minkowski}) \\
&= \frac{1}{2}\sqrt{(a + b + c)^2 h^2 + 4(S_{HBC} + S_{HCA} + S_{HAB})^2} \\
&\ge \frac{1}{2}\sqrt{12\sqrt{3}S_D h^2 + 4S_D^2} \quad (\text{theo bổ đề trên}).
\end{aligned}$$

Do đó $(S_A + S_B + S_C + S_D)(S_A + S_B + S_C - S_D) \cdot 2S_D \ge 6\sqrt{3}(S_D \cdot h)^2 = 54\sqrt{3}V^2$.

Vậy theo bất đẳng thức Cauchy, ta có

$$S_{tp}\left(\frac{S_A + S_B + S_C - S_D + 2S_D}{2}\right)^2 \ge 54\sqrt{3}V^2.$$

Điều đó có nghĩa là $\left(\dfrac{1}{6}S_{tp}\right)^3 \ge \sqrt{3}V^2$. Đẳng thức xảy ra $\Leftrightarrow \dfrac{ax}{ah} = \dfrac{by}{bh} = \dfrac{cz}{ch}$; $\triangle ABC$ đều; $H$ nằm trong tam giác $ABC$; $S_A + S_B + S_C - 2S_D = S_D \Leftrightarrow ABCD$ là tứ diện đều. $\blacksquare$

*Nhận xét (Nguyễn Minh Hà):* Chỉ có hai bạn tham gia giải bài này: Vũ Bá Sang (11T, THPT chuyên Nguyễn Huệ, Hà Nội) và Phạm Thế Hùng (THPT Cẩm Xuyên, Hà Tĩnh).

## Bài T8/457

*Cho đa giác lồi $n$ cạnh ($n \ge 4$) $A_1 A_2 \ldots A_n$. Chứng minh rằng*

$$n + \sin A_1 + \sin A_2 + \ldots + \sin A_n \le 2\left(\cos\frac{A_1 - A_2}{4} + \cos\frac{A_2 - A_3}{4} + \ldots + \cos\frac{A_n - A_1}{4}\right).$$

*Đẳng thức xảy ra khi nào?*

**Lời giải.** Vì $A_1, A_2 \in (0; \pi)$ nên $0 < \dfrac{A_1 + A_2}{2} < \pi$, $0 \le \dfrac{|A_1 - A_2|}{2} < \dfrac{\pi}{2} \Rightarrow \sin\dfrac{A_1 + A_2}{2} \le 1$, $\cos\dfrac{A_1 - A_2}{2} > 0$.

Do đó $\sin A_1 + \sin A_2 = 2\sin\dfrac{A_1 + A_2}{2}\cos\dfrac{A_1 - A_2}{2} \le 2\cos\dfrac{A_1 - A_2}{2}$. Lại vì $0 < \cos\dfrac{A_1 - A_2}{4} \le 1 \Rightarrow \cos^2\dfrac{A_1 - A_2}{4} \le \cos\dfrac{A_1 - A_2}{4}$, nên

$$1 + \frac{1}{2}(\sin A_1 + \sin A_2) \le 1 + \cos\frac{A_1 - A_2}{2} = 2\cos^2\frac{A_1 - A_2}{4} \le 2\cos\frac{A_1 - A_2}{4} \tag{1}$$

Dấu đẳng thức đạt được khi và chỉ khi $\sin\dfrac{A_1 + A_2}{2} = 1,\; \cos\dfrac{A_1 - A_2}{4} = 1 \Leftrightarrow A_1 = A_2 = \dfrac{\pi}{2}$.

Tương tự: $1 + \dfrac{1}{2}(\sin A_2 + \sin A_3) \le 2\cos\dfrac{A_2 - A_3}{4}$ $(2)$, $\ldots$, $1 + \dfrac{1}{2}(\sin A_n + \sin A_1) \le 2\cos\dfrac{A_n - A_1}{4}$ $(n)$.

Cộng theo vế $n$ bất đẳng thức trên, ta được bất đẳng thức cần chứng minh. Dấu đẳng thức đạt được khi và chỉ khi đa giác có tất cả các góc là vuông, nghĩa là $n = 4$, hay $A_1 A_2 A_3 A_4$ là hình chữ nhật. $\blacksquare$

*Nhận xét (Nguyễn Anh Dũng):* Điều mấu chốt là chứng minh BĐT $(1)$. Các bạn ở Bắc Ninh, Yên Bái, Hưng Yên, Vĩnh Phúc, Nghệ An có lời giải tốt.

## Bài T9/457

*Tìm tất cả các bộ ba $(x; y; p)$ gồm hai số nguyên dương $x, y$ và số nguyên tố $p$ thỏa mãn $p^x - y^p = 1$ $(1)$.*

**Lời giải (Theo đa số các bạn).** Xét hai trường hợp:

1) Khi $p = 2$ thì $(1)$ có dạng $2^x - 2 = y^2 - 1 = (y - 1)(y + 1)$, suy ra $(y - 1)(y + 1)$ chia hết cho $2$. Do $y - 1$ và $y + 1$ cùng tính chẵn lẻ nên $(y - 1)(y + 1)$ chia hết cho $4$, kéo theo $2^x - 2$ chia hết cho $4$. Do đó $x = 1$ và suy ra $y = 1$. Bộ $(x, y, p) = (1, 1, 2)$ thỏa mãn $(1)$.

2) Khi $p > 2$ thì $p$ là số nguyên tố lẻ và $y > 1$. Khi đó, viết $(1)$ dưới dạng

$$p^x = y^p + 1 = (y + 1)T,\quad T = y^{p-1} - y^{p-2} + \ldots - y + 1 > 1 \tag{2}$$

Từ $(2)$ suy ra $(y + 1)$ chia hết cho $p$.
- i) Nếu $y + 1 = p$ thì từ $(1)$ suy ra $p^x - (p - 1)^p = 1$ $(3)$.
  - Ta thấy $x = 1$ thì $(p - 1)^p = p - 1$, không xảy ra.
  - Xét $x = 2$ thì từ $(1)$ suy ra $p^2 = (p - 1)^p + 1 \Leftrightarrow (p - 1)^{p-1} = (p - 1) + 2$ nên $2$ chia hết cho $p - 1$. Do đó $p = 3$ và $y = 2$. Ta thấy bộ $(x; y; p) = (2; 2; 3)$ thỏa mãn.
  - Xét $x \ge 3$ thì từ $(3)$ suy ra $(p - 1)^p + 1$ chia hết cho $p^3$. Điều này không xảy ra vì $(p - 1)^p + 1 = p^p - C_p^1 p^{p-1} + \ldots + C_p^{p-3} p^3 - C_p^2 p^2 + p^2$ chỉ chia hết cho $p^2$.
- ii) Nếu $\begin{cases} y + 1 = p^k \\ T = p^{x-k},\; x > k \in \mathbb{N}^* \end{cases}$ thì do $y \equiv -1 \pmod{p^k}$ nên $y^{p-1} - y^{p-2} + \ldots - y + 1 \equiv p \pmod{p^k}$. Suy ra $p^{x-k} = p < y + 1$, vô lí vì $p^{x-k} > y + 1$.

Vậy chỉ có hai bộ số $(x; y; p) \in \{(1; 1; 2),\; (2; 2; 3)\}$ thỏa mãn $(1)$. $\blacksquare$

*Nhận xét (Nguyễn Văn Mậu):* Bạn Vũ Đức Văn (10T1, THPT chuyên ĐHSP Hà Nội) nhận xét đây là câu Số học trong Czech-Slovakia Olympiad 1996. Rất nhiều bạn đọc trên cả nước có lời giải đúng.

## Bài T10/457

*Cho $k$ là số thực lớn hơn $1$. Xét dãy số:*

$$x_1 = \frac{1}{2}\sqrt{k^2 - 1};\; x_2 = \sqrt{\frac{k^2 - 1}{4} + \frac{1}{2}\sqrt{k^2 - 1}};\; \ldots;\; x_n = \underbrace{\sqrt{\frac{k^2 - 1}{4} + \sqrt{\frac{k^2 - 1}{4} + \ldots + \sqrt{\frac{k^2 - 1}{4} + \frac{1}{2}\sqrt{k^2 - 1}}}}}_{n \text{ dấu căn bậc hai}}.$$

*Chứng minh $\{x_n\}$ là dãy hội tụ và tìm $\displaystyle\lim_{n \to \infty} x_n$.*

**Lời giải.** Đặt $a = \dfrac{k^2 - 1}{4},\; a > 0$. Ta có $x_1 = \sqrt{a},\; x_{n+1} = \sqrt{a + x_n},\; \forall n \ge 1$. Nhận xét

$$x_{n+1} = \underbrace{\sqrt{a + \sqrt{a + \ldots + \sqrt{a}}}}_{n+1 \text{ số } a} > \underbrace{\sqrt{a + \sqrt{a + \ldots + \sqrt{a}}}}_{n \text{ số } a} = x_n$$

suy ra $x_1 < x_2 < x_3 < \ldots$. Mặt khác $x_{n+1}^2 = a + x_n < a + x_{n+1} \Rightarrow x_{n+1}^2 - x_{n+1} - a < 0 \Rightarrow x_{n+1} < \dfrac{1 + \sqrt{1 + 4a}}{2}$ (đặt là $b$).

Như vậy $\{x_n\}_{n=1}^\infty$ là dãy số tăng bị chặn trên. Do đó $\{x_n\}_{n=1}^\infty$ là dãy số có giới hạn hữu hạn. Chú ý $b$ là nghiệm dương của phương trình giới hạn $x^2 - x - a = 0$, $b = \dfrac{1 + \sqrt{1 + 4a}}{2} = \dfrac{1 + \sqrt{1 + k^2 - 1}}{2} = \dfrac{1 + k}{2}$. Bởi vậy $\displaystyle\lim_{n \to +\infty} x_n = \frac{1 + k}{2}$. $\blacksquare$

*Nhận xét (Nguyễn Minh Đức):* Đây là bài toán giới hạn dãy số đơn giản; hoan nghênh các bạn học sinh lớp 9, lớp 10 tham gia giải đúng.

## Bài T11/457

*Với mỗi số $n$ nguyên dương, đặt $\psi(n) = \displaystyle\sum_{d \mid n} d^2$.*
1) *Chứng minh rằng $\psi(n)$ là hàm nhân tính, nghĩa là $\psi(ab) = \psi(a)\psi(b)$ nếu $(a, b) = 1$.*
2) *Cho $l$ là số nguyên dương lẻ. Chứng minh rằng $\psi(n) = \psi(n + l)$ chỉ xảy ra tại hữu hạn số nguyên dương $n$.*

**Lời giải (Dựa theo lời giải của Trần Bá Khôi, 11T2, THPT chuyên ĐHSP Hà Nội).**

1) Gọi $\{a_1, \ldots, a_m\}$ là tất cả các ước của $a$ và $\{b_1, \ldots, b_n\}$ là tất cả các ước của $b$. Do $(a, b) = 1$ nên $\{a_i b_j\; (1 \le i \le m,\; 1 \le j \le n)\}$ là tập hợp tất cả các ước của $ab$. Vậy

$$\psi(ab) = \sum_{i=1}^m \sum_{j=1}^n a_i^2 b_j^2 = \left(\sum_{i=1}^m a_i^2\right)\left(\sum_{j=1}^n b_j^2\right) = \psi(a)\psi(b).$$

2) Dễ thấy $\psi(n) = \displaystyle\sum_{d \mid n} \frac{n^2}{d^2}$.

*Bổ đề:* $S_k = \dfrac{1}{1^2} + \dfrac{1}{3^2} + \ldots + \dfrac{1}{(2k + 1)^2} < \alpha\; (\forall k \in \mathbb{N})$, trong đó $\alpha = \dfrac{1}{1^2} + \dfrac{1}{3^2} + \dfrac{1}{5^2} + \dfrac{1}{7^2} + \dfrac{1}{14} < \dfrac{5}{4}$.

Thật vậy, vì $\dfrac{1}{(2i + 1)^2} < \dfrac{1}{(2i - 1)(2i + 1)} = \dfrac{1}{2}\left(\dfrac{1}{2i - 1} - \dfrac{1}{2i + 1}\right)$, nên $\displaystyle\sum_{i=4}^k \frac{1}{(2i + 1)^2} < \frac{1}{2}\left(\frac{1}{7} - \frac{1}{9} + \ldots + \frac{1}{2k - 1} - \frac{1}{2k + 1}\right) < \frac{1}{2} \cdot \frac{1}{7}$. Do đó $S_k < \dfrac{1}{1^2} + \dfrac{1}{3^2} + \dfrac{1}{5^2} + \dfrac{1}{7^2} + \dfrac{1}{2} \cdot \dfrac{1}{7} = \alpha$.

Ta chứng minh rằng:
- a) Với mọi $n$ lẻ thì $\psi(n) \ne \psi(n + l)$. Thật vậy, giả sử $\psi(n) = \psi(n + l)$, vì $n + l,\; \dfrac{n + l}{2},\; 1$ là ước của $n + l$ nên ta thấy

$$(n + l)^2 + \left(\frac{n + l}{2}\right)^2 + 1^2 \le \psi(n + l) = \psi(n) = n^2 \sum_{d \mid n} \frac{1}{d^2} \le n^2\left(\frac{1}{1^2} + \frac{1}{3^2} + \ldots + \frac{1}{n^2}\right) < \alpha n^2 < \frac{5}{4}n^2$$

$$\Leftrightarrow \frac{5}{4}n^2 + \frac{5}{2}nl + \frac{5}{4}l^2 + 1 < \frac{5}{4}n^2 \quad (\text{vô lý}).$$

- b) $\psi(n) = \psi(n + l)$ với chỉ hữu hạn $n$ chẵn. Thật vậy, giả sử $A = \{n \in \mathbb{N}^*,\; n \text{ chẵn}: \psi(n) = \psi(n + l)\}$. Với $n \in A$: do $n,\; \dfrac{n}{2},\; 1$ là ước của $n$ nên

$$n^2 + \left(\frac{n}{2}\right)^2 + 1 \le \psi(n) = \psi(n + l) = (n + l)^2 \sum_{d \mid n + l} \frac{1}{d^2} \le (n + l)^2\left(\frac{1}{1^2} + \frac{1}{3^2} + \ldots + \frac{1}{(n + l)^2}\right) < \alpha(n + l)^2$$

$$\Leftrightarrow \left(\frac{5}{4} - \alpha\right)n^2 + Bn + C < 0 \quad \text{ở đó } B = -2\alpha l;\; C = 1 - \alpha l^2.$$

Do $\dfrac{5}{4} - \alpha > 0$ nên bất phương trình trên chỉ có một số hữu hạn nghiệm nguyên dương. Do đó $|A| < \infty$. $\blacksquare$

*Nhận xét (Đặng Hùng Thắng):* Ngoài bạn Khôi chỉ có hai bạn tham gia giải bài này nhưng chưa hoàn chỉnh.

## Bài T12/457

*Cho tam giác $ABC$ nội tiếp đường tròn $(O)$ và ngoại tiếp đường tròn $(I)$. Các tiếp tuyến với $(O)$ tại $B$ và $C$ cắt nhau tại $T$. Gọi $M$ là trung điểm của $BC$; $D$ là điểm chính giữa cung $BC$ không chứa điểm $A$; $AM$ cắt lại $(O)$ tại $E$; $AT$ cắt cạnh $BC$ tại $F$; $J$ là trung điểm của đoạn $IF$. Chứng minh rằng $\widehat{AEI} = \widehat{ADJ}$.*

**Lời giải.**

*Bổ đề.* Cho tam giác $ABC$ nội tiếp đường tròn $(O)$. Các tiếp tuyến với đường tròn $(O)$ tại $B$ và $C$ cắt nhau tại $T$. Chứng minh rằng $AT$ chứa đường đối trung của tam giác $ABC$ kẻ từ đỉnh $A$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/461/figures/fig-08-t12-457-h1.svg' | relative_url }}" alt="Hình 1 Bài T12/457">
  <figcaption>Hình 1</figcaption>
</figure>

*Chứng minh (Hình 1).* Gọi $M$ là trung điểm của $BC$; $N$ là giao điểm thứ hai của $AT$ với đường tròn $(O)$. Vì $ABNC$ là tứ giác điều hòa nên $BN \cdot AC = AB \cdot NC$ $(1)$. Sử dụng định lý Ptolemy cho tứ giác nội tiếp $ABNC$ ta thấy $BN \cdot AC + AB \cdot NC = AN \cdot BC$ $(2)$. Từ $(1)$ và $(2)$ suy ra $BN \cdot AC = \dfrac{1}{2}AN \cdot BC = AN \cdot CM$ hay $\dfrac{BN}{AN} = \dfrac{AC}{CM}$, kết hợp với $\widehat{ANB} = \widehat{ACM}$ ta thấy $\triangle ABN \backsim \triangle AMC$ (c.g.c) $\Rightarrow \widehat{BAN} = \widehat{MAC}$. Từ đó lưu ý rằng $M$ là trung điểm của $BC$, ta suy ra $AN$, hay $AT$ chứa đường đối trung của tam giác $ABC$ kẻ từ đỉnh $A$. Bổ đề được chứng minh.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/461/figures/fig-08-t12-457-h2.svg' | relative_url }}" alt="Hình 2 Bài T12/457">
  <figcaption>Hình 2</figcaption>
</figure>

*Trở lại bài toán (Hình 2).* Từ giả thiết bài ra ta thấy $AF$ là đường đối trung của tam giác $ABC$ (theo Bổ đề). Do đó $AF$ và $AM$ là hai đường đẳng giác đối với góc $\widehat{BAC}$. Gọi $I_a$ là tâm đường tròn bàng tiếp tương ứng với đỉnh $A$ của tam giác $ABC$ thế thì ta có kết quả quen thuộc sau: $DI = DB = DC = DI_a$. Suy ra $DJ$ là đường trung bình của tam giác $IFI_a$. Khi đó $\widehat{ADJ} = \widehat{AI_a F}$.

Ta sẽ chứng minh rằng $\widehat{AI_a F} = \widehat{AEI}$. Thật vậy, do $\widehat{ABF} = \widehat{AEC}$; $\widehat{BAF} = \widehat{EAC}$, nên $\triangle ABF \backsim \triangle AEC$ (g.g), suy ra $\dfrac{AF}{AC} = \dfrac{AB}{AE}$ hay $AE \cdot AF = AB \cdot AC$ $(3)$.

Mặt khác $\widehat{ABI_a} = \widehat{ABI} + \widehat{IBI_a} = 90^\circ + \dfrac{\widehat{ABC}}{2} = \widehat{AIC}$. Kết hợp với $\widehat{BAI_a} = \widehat{CAI} \Rightarrow \triangle ABI_a \backsim \triangle AIC \Rightarrow \dfrac{AI}{AB} = \dfrac{AC}{AI_a}$ hay $AI \cdot AI_a = AB \cdot AC$ $(4)$.

Từ $(3)$ và $(4)$ suy ra $AE \cdot AF = AI \cdot AI_a \Rightarrow \dfrac{AE}{AI} = \dfrac{AI_a}{AF}$. Kết hợp với $\widehat{IAE} = \widehat{I_a AF} \Rightarrow \triangle AI_a F \backsim \triangle AEI$ (c.g.c). Do đó $\widehat{AI_a F} = \widehat{AEI}$ (đpcm). $\blacksquare$

*Nhận xét (Hồ Quang Vinh):* Các lời giải gửi về khá phong phú (tứ giác điều hòa, hàng điểm điều hòa, định lý Menelaus...). Nhiều bạn từ Hà Nội, Yên Bái, Phú Thọ, Vĩnh Phúc, Hưng Yên, Nam Định, Thanh Hóa, Nghệ An, Hà Tĩnh, Bình Phước, Phú Yên, Cần Thơ, TP. Hồ Chí Minh có lời giải tốt.

## Bài L1/457

*Để đo điện trở $R$ và độ tự cảm $L$ của cuộn dây, ta dùng cầu xoay chiều nối vào nguồn điện xoay chiều có tần số góc $\omega$ (Hình vẽ). $C$ là một tụ điện có điện dung đã biết, $R_3$ là điện trở có giá trị đã biết, $R_2$ và $r$ là hai biến trở, $r$ lắp nối tiếp với $C$. Biến đổi $R_2$ và $r$ để cầu cân bằng (không có dòng điện qua $T$), ta đọc được $R_2$ và $r$. Gọi các tổng trở của đoạn $AB, BD, AE, ED$ lần lượt là $Z_1, Z_2, Z_3, Z_4$.*
- a) *Vẽ giản đồ Frê-nen. Suy ra mối liên hệ giữa $R, L$ và $C, r, \omega$.*
- b) *Tính tổng trở $Z_i$ và tìm liên hệ giữa chúng. Suy ra mối liên hệ giữa $R, L$ và $C, r, R_3, R_2$.*
- c) *Tính $R$ và $L$ theo các giá trị đã biết $R_3, R_2, C, r, \omega$.*
*Áp dụng số: $R_2 = R_3 = 1000\;\Omega;\; r = 5000\;\Omega;\; C = 0{,}2\;\mu\text{F};\; \omega = 1000\text{ rad/s}$, tính $R$ và $L$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/461/figures/fig-08-l1-457-mach.svg' | relative_url }}" alt="Mạch cầu xoay chiều Bài L1/457">
</figure>

**Lời giải.**

a) Vì cầu cân bằng, $E$ và $B$ có cùng điện áp. Ta có giản đồ như hình dưới. Ta thấy $AF \parallel BD$ vì $Ri_1$ và $R_2 i_1$ đều đồng pha với $i_1$, $\widehat{EDM} = \widehat{AEF}$ (góc có cạnh tương ứng vuông góc). Tam giác $AFB$ đồng dạng với tam giác $BMD$, nên ta có:

$$\frac{\omega L}{R} = \frac{1}{\omega C r} \quad \text{hay } \omega^2 L C r = R \tag{1}$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/461/figures/fig-08-l1-457-fresnel.svg' | relative_url }}" alt="Giản đồ Fresnel Bài L1/457">
</figure>

b) $Z_1 = \sqrt{R^2 + (L\omega)^2};\; Z_2 = R_2;\; Z_3 = R_3;\; Z_4 = \sqrt{r^2 + \dfrac{1}{C^2\omega^2}}$ $(2)$.

$U_{AB} = U_{AE}$ cho $Z_1 I_1 = Z_3 I_3$ $(3)$; $U_{BD} = U_{ED}$ cho $Z_2 I_1 = Z_4 I_3$ $(4)$.

Từ $(3)$ và $(4)$ ta có $Z_1 Z_4 = Z_2 Z_3$ $(5)$. Thay $Z_i$ vào $(5)$ bằng các biểu thức $(2)$ ta có:

$$(R^2 + L^2\omega^2)\left(r^2 + \frac{1}{C^2\omega^2}\right) = (R_2 R_3)^2 \text{ hay } R^2 r^2 + \frac{L^2}{C^2} + \frac{R^2}{C^2\omega^2} + (L\omega r)^2 = (R_2 R_3)^2 \tag{6}$$

Từ $(1)$ và $(6)$ ta có: $\left(Rr + \dfrac{L}{C}\right)^2 = (R_2 R_3)^2 \Rightarrow Rr + \dfrac{L}{C} = R_2 R_3$ $(7)$.

c) Từ các phương trình $(1)$ và $(7)$ ta thấy $L\left(Cr^2\omega^2 + \dfrac{1}{C}\right) = R_2 R_3 \Rightarrow L = \dfrac{R_2 R_3}{Cr^2\omega^2 + \dfrac{1}{C}} \Rightarrow R = \dfrac{Cr^2\omega^2 R_2 R_3}{C^2 r^2 \omega^2 + 1}$.

Áp dụng bằng số, ta có: $L = 0{,}1\text{ (H)};\; R = 100\;(\Omega)$. $\blacksquare$

*Nhận xét (Đinh Thị Thái Quỳnh):* Chúc mừng các bạn Nguyễn Nam Khánh, Phạm Ngọc Nam, Nguyễn Văn Quân (12 Lí, THPT chuyên Lê Hồng Phong, Nam Định) và Nguyễn Đắc Nam (12 Lí, THPT chuyên Bắc Ninh) có lời giải đúng.

## Bài L2/457

*Trên một đoạn sông thẳng và bằng phẳng, vận tốc chảy của nước ổn định $v_n$. Một ca-nô xuất phát từ $A$ với tốc độ không đổi $v_c$ ($v_c > v_n$) và luôn hướng về $B$ ở phía bờ đối diện như hình vẽ. Tìm quy luật chuyển động của ca-nô khi $\theta_0 = 120^\circ$? Bỏ qua mọi ma sát và xem kích thước ca-nô không đáng kể.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/461/figures/fig-08-l2-457-h1.svg' | relative_url }}" alt="Hình đề bài L2/457">
</figure>

**Lời giải.** Kí hiệu bề rộng của sông là $d$. Xét bài toán trong hệ tọa độ cực $(\vec{r}; \theta)$, trong đó $\vec{r}$ là vectơ vị trí gốc ở $B$, còn $\theta$ là góc lập bởi $\vec{r}$ và trục $Bx$. Trong hệ tọa độ này thì điểm $A$ có tọa độ $A(r_0; \theta_0) = \left(\dfrac{2\sqrt{3}d}{3}; \dfrac{2\pi}{3}\right)$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/461/figures/fig-08-l2-457-h2.svg' | relative_url }}" alt="Hệ tọa độ cực Bài L2/457">
</figure>

Khi ca-nô có vị trí $(r, \theta)$ thì

$$\begin{cases} v_r = \dfrac{\mathrm{d}r}{\mathrm{d}t} = -v_c + v_n \cos\theta \\ v_\theta = r\dfrac{\mathrm{d}\theta}{\mathrm{d}t} = -v_n \sin\theta \end{cases} \Rightarrow \frac{\mathrm{d}r}{r} = \left(\frac{v_c}{v_n \sin\theta} - \cot\theta\right)\mathrm{d}\theta.$$

Nguyên hàm hai vế được

$$\ln r = \frac{v_c}{v_n}\ln\left(\tan\frac{\theta}{2}\right) - \ln(\sin\theta) + C \tag{1}$$

Tọa độ $A$ thỏa mãn $(1)$ tức là $C = \ln r_0 - \dfrac{v_c}{v_n}\ln\left(\tan\dfrac{\theta_0}{2}\right) + \ln(\sin\theta_0)$

$$\Rightarrow \ln\frac{r}{r_0} = \frac{v_c}{v_n}\ln\left(\frac{\tan\frac{\theta}{2}}{\tan\frac{\theta_0}{2}}\right) + \ln\left(\frac{\sin\theta_0}{\sin\theta}\right) \Rightarrow r = r_0 \cdot \frac{\sin\theta_0}{\sin\theta} \cdot \left(\frac{\tan\frac{\theta}{2}}{\tan\frac{\theta_0}{2}}\right)^{\frac{v_c}{v_n}} \tag{2}$$

Thay số ta được $r = \dfrac{d}{\sin\theta}\cdot\left(\dfrac{\tan\frac{\theta}{2}}{\sqrt{3}}\right)^{\frac{v_c}{v_n}}$. $\blacksquare$

*Nhận xét (Nguyễn Xuân Quang):* Rất tiếc, không có bạn nào gửi lời giải cho bài vật lý này.
