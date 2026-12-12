---
layout: thtt_article
title: "Giải bài kì trước (Các bài của số 289)"
slug: "09-giai-bai-ky-truoc-289"
section: "Giải bài kì trước"
author: "Tòa soạn THTT"
issue: 293
month: "11"
year: 2001
magazine_pages: "14–22"
pages: "14–22"
lang: vi
permalink: /thtt/293/09-giai-bai-ky-truoc-289/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/293/photos/banner-giai-bai-ki-truoc.webp' | relative_url }}" alt="Giải bài kì trước">
</figure>

## Bài T1/289
*Tìm mọi số nguyên $n$ thỏa mãn $(n + 5)^2 = (4(n - 2))^3$ $(*)$.*

**Lời giải.** Vế trái của $(*)$ không âm nên $n \ge 2$, nhưng $n = 2$ không thỏa mãn. Vậy $n > 2$.
Ta có:
$$(n + 5)^2 = 64(n - 2)^3 \ge 64(n - 2)^2 \implies n + 5 \ge 8(n - 2) \implies 7n \le 21 \implies n \le 3.$$
Vậy chỉ có thể $n = 3$. Thử lại $n = 3$ thỏa mãn $(*)$ và đó là nghiệm duy nhất.

**Nhận xét.**
1. Đa số các bạn biến đổi $(*)$ tương đương với $(n - 3)(64n^2 - 193n + 179) = 0$ mà $64n^2 - 193n + 179 = 0$ vô nghiệm nên $(*)$ có nghiệm thực duy nhất là $n = 3$.
- Một số bạn có nhận xét $n + 5$ chia hết cho $8$, đặt $n = 8t + 3$, thay vào $(*)$ để suy ra $k = 0$.
- Một số bạn khác khi giải đã sử dụng mệnh đề sau: *Nếu các số nguyên dương $a, b$ thỏa mãn $a^2 = b^3$ thì tồn tại số nguyên dương $c$ để $a = c^3, b = c^2$.*
2. Nhiều bạn ở Thái Nguyên, Phú Thọ, Vĩnh Phúc, Bắc Giang, Bắc Ninh, Hà Nội, Hà Tây, Hà Nam, Hải Dương, Hải Phòng, Thanh Hóa, Nghệ An, Hà Tĩnh có lời giải gọn. — *TỐ NGUYÊN*

## Bài T2/289
*Giải phương trình $x^2 + \sqrt{2 - x} = 2x^2 \sqrt{2 - x}$.*

**Lời giải** *(của nhiều bạn)*. Điều kiện: $x \le 2$ $(1)$.
Đặt $y = \sqrt{2 - x}$ ($y \ge 0$), ta có $x = 2 - y^2$ và thu được phương trình tương đương với phương trình ban đầu:
$$(2 - y^2)^2 + y = 2y(2 - y^2)^2. \qquad (2)$$
Ta có thể biến đổi (2) tương đương như sau:
$$(2) \iff 4 - 7y - 4y^2 + 8y^3 + y^4 - 2y^5 = 0 \iff (1 - y)(2y^4 + y^3 - 7y^2 - 3y + 4) = 0 \iff (1 - y)(y^2 + y - 1)(2y^2 - y - 4) = 0.$$
Phương trình này cho ta ba nghiệm không âm là $y_1 = 1,\; y_2 = \dfrac{\sqrt{5} - 1}{2},\; y_3 = \dfrac{\sqrt{33} + 1}{4}$ *(Ghi chú biên tập: bản in gốc ghi nhầm mẫu $8$, đúng ra từ $2y^2 - y - 4 = 0$ cho $y_3 = \dfrac{1 + \sqrt{33}}{4}$, suy ra $x_3 = 2 - y_3^2 = -\dfrac{1 + \sqrt{33}}{8}$)* và do đó phương trình đã cho có ba nghiệm thỏa mãn (1) là:
$$x_1 = 1, \qquad x_2 = \frac{\sqrt{5} + 1}{2}, \qquad x_3 = -\frac{\sqrt{33} + 1}{8}.$$

**Nhận xét.** Nhiều bạn biến đổi phương trình ban đầu tương đương với $x^2 = \sqrt{2 - x}(2x^2 - 1)$ rồi bình phương hai vế dẫn đến $(x - 1)(x^2 - x - 1)(4x^2 + x - 2) = 0$, nhưng cần đặt thêm điều kiện $2x^2 \ge 1$ và thử lại điều kiện. Nhiều bạn ở Hải Phòng, Nam Định, Quảng Bình, Nghệ An, Thanh Hóa, Bắc Ninh, Quảng Ngãi, Quảng Ninh, Thái Nguyên, Bắc Giang có lời giải chính xác và đầy đủ. — *VŨ ĐÌNH HÒA*

## Bài T3/289
*Tìm giá trị lớn nhất của biểu thức sau, trong đó $x$ là số thực:*
$$\frac{(x^2 + 1)^{2001}}{\left(x^2 + \frac{1}{2}\right)\left(x^2 + \frac{1}{3}\right)\dots\left(x^2 + \frac{1}{2001}\right)(x^2 + 1 \cdot 2 \cdot 3 \cdots 2001)}.$$

**Lời giải.** Trước hết ta chứng minh: *"Với các số không âm $a_1, a_2, \dots, a_n$ và $b_1, b_2, \dots, b_n$ thì:*
$$\sqrt[n]{(a_1 + b_1)(a_2 + b_2)\dots(a_n + b_n)} \ge \sqrt[n]{a_1 a_2 \dots a_n} + \sqrt[n]{b_1 b_2 \dots b_n}.\text{"}$$

*Thật vậy:* Áp dụng bất đẳng thức Côsi cho $n$ số ta có:
$$\frac{a_1}{a_1 + b_1} + \dots + \frac{a_n}{a_n + b_n} \ge n\sqrt[n]{\frac{a_1 a_2 \dots a_n}{(a_1 + b_1)(a_2 + b_2)\dots(a_n + b_n)}},$$
$$\frac{b_1}{a_1 + b_1} + \dots + \frac{b_n}{a_n + b_n} \ge n\sqrt[n]{\frac{b_1 b_2 \dots b_n}{(a_1 + b_1)(a_2 + b_2)\dots(a_n + b_n)}}.$$
Cộng từng vế của hai bất đẳng thức trên suy ra đpcm.

Gọi biểu thức đã cho là $F$. Áp dụng đối với $a_1 = a_2 = \dots = a_{2001} = x^2$ và $b_1 = \dfrac{1}{2};\; b_2 = \dfrac{1}{3};\; \dots;\; b_{2000} = \dfrac{1}{2001};\; b_{2001} = 2001!$ thì:
$$x^2 + 1 \le \sqrt[2001]{\left(x^2 + \frac{1}{2}\right)\left(x^2 + \frac{1}{3}\right)\dots\left(x^2 + \frac{1}{2001}\right)(x^2 + 2001!)} \implies F \le 1.$$
Với $x = 0$ thì $F = 1$, nên $F$ đạt giá trị lớn nhất bằng $1$.

**Nhận xét.**
1. Các bạn đã đưa ra và chứng minh nhiều bất đẳng thức để áp dụng giải bài toán này. Chẳng hạn:
- Nếu $a \ge 0;\; n \in \mathbb{N}$ và $n \ge 2$ thì $(2a + 1)(3a + 1)\dots(na + 1)(n! + a) \ge n!(a + 1)^n$.
- Với $a_i \ge b_i > 0$ hoặc $0 < a_i \le b_i$ và $n \in \mathbb{N}$ thì $\left(x^2 + \dfrac{a_1}{b_1}\right)\left(x^2 + \dfrac{a_2}{b_2}\right)\dots\left(x^2 + \dfrac{a_n}{b_n}\right)\left(x^2 + \dfrac{b_1 b_2 \dots b_n}{a_1 a_2 \dots a_n}\right) \ge (x^2 + 1)^{n+1}$.
- Với $0 < m < 1 < n$ thì $(x^2 + m)(x^2 + n) \ge (x^2 + 1)(x^2 + mn)$.
2. Nhiều bạn đã chứng minh $F \le 1$ bằng phương pháp quy nạp toán học.
3. Tất cả các bạn đều làm đúng; nhiều bạn ở Quảng Trị, Phú Thọ, Khánh Hòa, Nghệ An, Hải Dương, Thanh Hóa, Bắc Ninh, Hà Tây nêu bài toán tổng quát tốt. — *LTN*

## Bài T4/289
*Cho tam giác $ABC$ vuông cân tại $A$. Gọi $M$ là trung điểm của $BC$, $G$ là điểm trên cạnh $AB$ sao cho $GB = 2GA$. Các đường thẳng $GM$ và $CA$ cắt nhau tại $D$. Đường thẳng qua $M$ vuông góc với $CG$ tại $E$ và cắt $AC$ tại $K$. Gọi $P$ là giao điểm của $DE$ và $GK$. Chứng minh rằng:*
a) $DE = BC$;
b) $PG = PE$.

**Lời giải.** Lấy $Q$ là điểm đối xứng với $G$ qua $M$. Ta có tứ giác $BQCG$ là hình bình hành. Suy ra $CQ \parallel AB$. Mà $AG = \dfrac{1}{2}GB = \dfrac{1}{2}QC$ nên $AG$ là đường trung bình của $\triangle DQC$. Do đó $A$ là trung điểm của $DC$ và $G$ là trọng tâm của $\triangle BCD$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/293/figures/fig-09-t4-289.svg' | relative_url }}" alt="Hình vẽ giải Bài T4/289">
  <figcaption>Hình vẽ Bài T4/289</figcaption>
</figure>

Gọi $J$ là điểm đối xứng của $B$ qua $A$ thì $BCJD$ là hình vuông. Đường thẳng $CG$ cắt $BD$ và đường thẳng $JD$ lần lượt tại $F$ và $I$. Dễ thấy $F$ là trung điểm của $BD$, từ đó suy ra $BC = DI = DJ$.

Mặt khác hai tam giác vuông $JMC$ và $CFB$ bằng nhau. Suy ra $MJ \perp FC$. Do đó $M, E, J$ thẳng hàng.

Vậy $\triangle IEJ$ vuông ở $E$ có $D$ là trung điểm của $IJ$ nên $ID = DJ = DE$. Suy ra $DE = BC$ (a).

Hơn nữa $K$ là trọng tâm của $\triangle BCJ$ nên $AK = \dfrac{1}{2}KC$. Vậy $GK \parallel BC \parallel IJ$. Theo định lí Talét ta có:
$$\frac{GP}{ID} = \frac{EP}{ED} = \frac{PK}{DJ}.$$
Từ đó $PG = PK$. Suy ra $PG = PK = PE$ (b). (a) và (b) là đpcm.

**Nhận xét.** Các bạn ở Phú Thọ, Hòa Bình, Vĩnh Phúc, Hải Phòng, Nam Định, Hà Nội, Nghệ An có lời giải tốt. — *VŨ KIM THỦY*

## Bài T5/289
*Cho tứ giác lồi $ABCD$. Gọi $M$ và $N$ lần lượt là trung điểm của $AD$ và $BC$, $P$ là giao điểm của $AN$ và $BM$, $Q$ là giao điểm của $DN$ và $CM$. Chứng minh rằng:*
$$\frac{PA}{PN} + \frac{PB}{PM} + \frac{QC}{QM} + \frac{QD}{QN} \ge 4.$$
*Đẳng thức xảy ra khi nào?*

**Lời giải.**

*Cách 1.* Nhận xét: Nếu hai tam giác có cạnh đáy (chiều cao) bằng nhau thì tỉ số diện tích của chúng bằng tỉ số chiều cao (cạnh đáy) của chúng $(1)$.

Từ nhận xét trên và do $M, N$ lần lượt là trung điểm của $AD$ và $BC$ ta có:
$$S(BAD) + S(CAD) = 2S(NAD), \qquad S(ABC) + S(DBC) = 2S(MBC). \qquad (2)$$
Từ (1) và (2) có:
$$\begin{aligned}
\frac{PA}{PN} + \frac{PB}{PM} + \frac{QC}{QM} + \frac{QD}{QN} &= \frac{2S(ABM)}{2S(NBM)} + \frac{2S(BAN)}{2S(MAN)} + \frac{2S(CDN)}{2S(MDN)} + \frac{2S(DCM)}{2S(NCM)} \\
&= \frac{S(BAD)}{S(MBC)} + \frac{S(ABC)}{S(NAD)} + \frac{S(DBC)}{S(NAD)} + \frac{S(CAD)}{S(MBC)} \\
&= 2\left(\frac{S(NAD)}{S(MBC)} + \frac{S(MBC)}{S(NAD)}\right) \ge 4.
\end{aligned}$$
Đẳng thức xảy ra $\iff S(NAD) = S(MBC) \iff 2S(NAM) = 2S(MBN)$ và $2S(NDM) = 2S(MCN) \iff AB \parallel MN$ và $MN \parallel CD \iff AB \parallel CD$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/293/figures/fig-09-t5-289.svg' | relative_url }}" alt="Hình vẽ giải Bài T5/289">
  <figcaption>Hình vẽ Bài T5/289</figcaption>
</figure>

*Cách 2.* $MN$ cắt $PQ$ tại điểm $O$. Các đường thẳng qua $A, B, C, D$ song song với $MN$ lần lượt cắt đường thẳng $PQ$ tại $E, F, H, K$. Sử dụng định lí Talét ta có:
$$\begin{aligned}
\frac{PA}{PN} + \frac{PB}{PM} + \frac{QC}{QM} + \frac{QD}{QN} &= \frac{AE}{ON} + \frac{BF}{OM} + \frac{CH}{OM} + \frac{DK}{ON} \\
&= \frac{AE + DK}{ON} + \frac{BF + CH}{OM} = \frac{2 \cdot OM}{ON} + \frac{2 \cdot ON}{OM} = 2\left(\frac{OM}{ON} + \frac{ON}{OM}\right) \ge 4.
\end{aligned}$$
Đẳng thức xảy ra $\iff OM = ON \iff AE = EA'$ và $DK = KD' \iff EA' + KD' = BF + CH \iff B \equiv A'$ và $C \equiv D' \iff AB \parallel CD \parallel MN$.

**Nhận xét.** Rất nhiều bạn giải đúng bài này. Các bạn Đỗ Việt Cường (Phú Thọ) và Nguyễn Duy Mạnh (Hải Dương) đã chứng minh bài toán tổng quát: *Gọi $D$ là điểm thuộc cạnh $BC$ của $\triangle ABC$ sao cho $\dfrac{DB}{DC} = \dfrac{m}{n}$. Đường thẳng bất kì cắt $AB, AC, AD$ theo thứ tự tại $M, N, P$. Chứng minh rằng $\dfrac{mAC}{AN} + \dfrac{nAB}{AM} = \dfrac{(m+n)AD}{AP}$.* Hoan nghênh nhiều bạn lớp 8 có lời giải tốt. — *VIỆT HẢI*

## Bài T6/289
*Cho các số nguyên dương $a_1, a_2, \dots, a_n$ ($n \ge 2$) lớn hơn $1$. Đặt tích $\prod_{i=1}^n (a_i^2 - 1) = A$. Biết rằng tổng $\sum_{i=1}^n \dfrac{A}{(a_i^2 - 1)(a_i + 1)}$ là một số tự nhiên. Chứng minh rằng số $\dfrac{A}{(a_i^2 - 1)(a_i + 1)}$ cũng là số tự nhiên với mỗi $i = 1, 2, \dots, n$.*

**Lời giải.** Đặt $x_i = \dfrac{A}{(a_i^2 - 1)(a_i + 1)}$ ($i = 1, 2, \dots, n$) và với $k = 1, 2, \dots, n$:
$$S_k = \sum_{1 \le i_1 < i_2 < \dots < i_k \le n} x_{i_1} x_{i_2} \dots x_{i_k}$$
(tức là $S_k$ là tổng các tích bậc $k$ của các số $x_1, x_2, \dots, x_n$).

Do $A^2 = \prod_{i=1}^n (a_i^2 - 1)^2$ chia hết cho $\prod_{i=1}^n ((a_i^2 - 1)(a_i + 1))$ nên $S_k \in \mathbb{Z}$ với mọi $k = 2, 3, \dots, n$ và theo giả thiết $S_1 \in \mathbb{Z}$.

Bởi vậy $(x - x_1)(x - x_2)\dots(x - x_n) = x^n - S_1 x^{n-1} + S_2 x^{n-2} - \dots + (-1)^n S_n$ là một đa thức với hệ số nguyên, đa thức này có hệ số cao nhất bằng $1$. Do đó theo một tính chất quen thuộc của đa thức: tất cả các nghiệm hữu tỉ của đa thức này là các số nguyên, tức là $x_i \in \mathbb{Z}$ ($\forall i,\; 1 \le i \le n$).

Chú ý: $a_i > 1$ ($\forall i,\; 1 \le i \le n$), nên $x_i \in \mathbb{N}^*$ ($\forall i,\; 1 \le i \le n$) (đpcm).

**Nhận xét.** Một số ít bạn giải bằng cách so sánh số mũ đối với số nguyên tố $p$, hoặc quy nạp theo $n$ với nhận xét *"nếu $a, b$ là các số hữu tỉ mà cả hai tổng $a+b$ và tích $ab$ là các số nguyên thì suy ra $a$ và $b$ là các số nguyên"*. Nhiều bạn ở Nam Định, Hà Nam, Hà Nội, Hà Tây, Hải Dương, Thanh Hóa, Nghệ An, Quảng Ngãi, Khánh Hòa có lời giải gọn gàng. — *NGUYỄN MINH ĐỨC*

## Bài T7/289
*Giải phương trình $3^x + 3^{x^2} = 2^x + 4^{x^2}$.*

**Lời giải** *(theo bạn Nguyễn Văn Thắng và Trần Thái An Nghĩa, 11T2, THPT chuyên Lê Khiết, Quảng Ngãi và nhiều bạn khác)*.
Ta giải bài toán tổng quát sau: *"Cho $b > a > 1$. Giải phương trình*
$$a^x + b^{x^2} = \left(\frac{a + b}{2}\right)^x + \left(\frac{a + b}{2}\right)^{x^2}.\text{"} \qquad (*)$$

- *Nhận xét 1:* $(*)$ có nghiệm $x = 0$ và $x = 1$.
- *Nhận xét 2:* Hàm số $f(x) = x^{\alpha^2} - x^\alpha$ đồng biến trong khoảng $(1, +\infty)$ với $\alpha$ nằm ngoài $[0, 1]$ và nghịch biến trong khoảng $(1, +\infty)$ khi $\alpha \in (0, 1)$.
  Thật vậy, $f'(x) = \alpha^2 x^{\alpha^2 - 1} - \alpha x^{\alpha - 1} > 0$ khi $\alpha < 0$ hoặc $\alpha > 1$ và $f'(x) = \alpha x^{\alpha - 1}\left(\alpha x^{\alpha^2 - \alpha} - 1\right) < 0$ khi $0 < \alpha < 1$.
- *Nhận xét 3:* Hàm số $g(t) = t^x$ có $g'(t) = x t^{x-1}$; $g''(t) = x(x - 1)t^{x-2}$ nên $g''(t) > 0$ trong $(1, +\infty)$ với $x \notin [0, 1]$ và $g''(t) < 0$ trong $(1, +\infty)$ với $x \in (0, 1)$. Do đó với $t > 1$ thì $g(t)$ là hàm số lõm khi $x \notin [0, 1]$ và $g(t)$ là hàm số lồi khi $x \in (0, 1)$.

Theo các nhận xét trên, với $x$ nằm ngoài $[0, 1]$ thì:
$$a^x + b^{x^2} = \frac{1}{2}(a^x + b^x) + \frac{1}{2}\left(a^{x^2} + b^{x^2}\right) + \frac{1}{2}\left(b^{x^2} - b^x\right) - \frac{1}{2}\left(a^{x^2} - a^x\right) > \left(\frac{a+b}{2}\right)^x + \left(\frac{a+b}{2}\right)^{x^2}.$$
Với $x \in (0, 1)$ thì:
$$a^x + b^{x^2} = \frac{1}{2}(a^x + b^x) + \frac{1}{2}\left(a^{x^2} + b^{x^2}\right) + \frac{1}{2}\left(b^{x^2} - b^x\right) - \frac{1}{2}\left(a^{x^2} - a^x\right) < \left(\frac{a+b}{2}\right)^x + \left(\frac{a+b}{2}\right)^{x^2}.$$

**Kết luận:** Phương trình đã cho có hai nghiệm $x = 0$ và $x = 1$.

**Nhận xét.** Một số bạn giải bằng bất đẳng thức Bernoulli. Rất nhiều bạn trên toàn quốc có lời giải đúng. — *NGUYỄN VĂN MẬU*

## Bài T8/289
*Cho hai dãy số dương $(x_n), (y_n)$ ($n = 1, 2, 3, \dots$) được xác định bởi:*
$$\begin{cases}
x_1 = y_1 = \dfrac{1}{\sqrt{2}} \\
x_{n+1} = \dfrac{x_n}{4y_{n+1}^2 - 1} \\
y_{n+1} = \dfrac{y_n}{1 - 4x_{n+1}^2}
\end{cases} \quad \text{với mọi } n = 1, 2, 3, \dots$$
*Tìm giới hạn của dãy $(x_n)$ và dãy $(y_n)$.*

**Lời giải.**

*Cách 1* *(của bạn Nguyễn Lâm Tuyền, 9B, THCS Lạc Thịnh, Yên Thủy, Hòa Bình và Nguyễn Văn Thảo, 11, THPT Hàn Thuyên, Bắc Ninh)*.
Trước hết ta chứng minh bằng quy nạp rằng:
$$x_n^2 + y_n^2 = 1. \qquad (1)$$
Thật vậy với $n = 1$ hệ thức (1) đúng. Giả sử đúng với $n = k$. Khi đó:
$$1 = x_k^2 + y_k^2 = \left(x_{k+1}(4y_{k+1}^2 - 1)\right)^2 + \left(y_{k+1}(1 - 4x_{k+1}^2)\right)^2 \iff \left(x_{k+1}^2 + y_{k+1}^2 - 1\right)\left(16x_{k+1}^2 y_{k+1}^2 + 1\right) = 0.$$
Vậy $x_{k+1}^2 + y_{k+1}^2 = 1$.

Mặt khác do $x_n > 0$ và $y_n > 0$ với mọi $n$ nên:
$$y_{n+1} = \frac{y_n}{1 - 4x_{n+1}^2} > y_n > \dots > y_1 = \frac{1}{\sqrt{2}}. \qquad (2)$$
Do đó $x_{n+1} = \dfrac{x_n}{4y_{n+1}^2 - 1} < x_n$ (vì $y_{n+1} > \dfrac{1}{\sqrt{2}}$).

Dãy $(x_n)$ giảm và bị chặn ($0 < x_n$) nên tồn tại $\lim x_n = \alpha$. Dãy $(y_n)$ tăng và bị chặn trên bởi $1$ nên tồn tại $\lim y_n = \beta$.

Từ hệ thức truy hồi cho $n \to \infty$ ta được $\alpha = \dfrac{\alpha}{4\beta^2 - 1}$. Nếu $\alpha \ne 0$ thì $\beta = \dfrac{1}{\sqrt{2}}$ song điều này trái với (2). Vậy $\alpha = 0$. Vì $\alpha^2 + \beta^2 = 1$ nên $\beta = 1$.

*Cách 2* *(của đa số các bạn)*. Sau chứng minh được $x_n^2 + y_n^2 = 1$ $(1)$ ta đặt $x_n = \sin\alpha_n,\; y_n = \cos\alpha_n$ và từ hệ thức truy hồi suy ra $\alpha_{n+1} = \dfrac{\alpha_n}{3}$. Do đó $x_n = \sin\dfrac{\pi}{4 \cdot 3^{n-1}},\; y_n = \cos\dfrac{\pi}{4 \cdot 3^{n-1}}$. Suy ra $\lim x_n = 0,\; \lim y_n = 1$.

**Nhận xét.** Nhiều bạn ở Phú Yên, Bạc Liêu, Hòa Bình, Tp. Hồ Chí Minh, Quảng Ngãi, Bắc Ninh, Thanh Hóa, Thái Bình, Đồng Tháp, Vĩnh Phúc có lời giải tốt. — *ĐẶNG HÙNG THẮNG*

## Bài T9/289
*Trên mặt phẳng cho tam giác $ABC$ và một đường thẳng $d$. Gọi $A_1, B_1, C_1$ lần lượt là hình chiếu (vuông góc) của $A, B, C$ trên đường thẳng $d$. Gọi $A_2, B_2, C_2$ là hình chiếu của $A_1, B_1, C_1$ trên đường thẳng $BC, CA, AB$ tương ứng. Chứng minh rằng các đường thẳng $A_1A_2, B_1B_2, C_1C_2$ đồng quy.*

**Lời giải** *(của nhiều bạn)*. Trước hết ta cần hai bổ đề sau:

- **Bổ đề 1:** Cho tam giác $ABC$. $H$ là một điểm trên đường thẳng $BC$. Khi đó $AH \perp BC \iff AB^2 - AC^2 = HB^2 - HC^2$.
- **Bổ đề 2:** Cho tam giác $ABC$. Các điểm $A', B', C'$ lần lượt thuộc các đường thẳng $BC, CA, AB$. Các đường thẳng $\Delta_A, \Delta_B, \Delta_C$ lần lượt đi qua $A', B', C'$ và lần lượt vuông góc với $BC, CA, AB$. Khi đó:
  $$\Delta_A, \Delta_B, \Delta_C \text{ đồng quy} \iff (A'B^2 - A'C^2) + (B'C^2 - B'A^2) + (C'A^2 - C'B^2) = 0.$$

Hai bổ đề trên rất quen thuộc và việc chứng minh chúng khá đơn giản nên dành cho bạn đọc.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/293/figures/fig-09-t9-289.svg' | relative_url }}" alt="Hình vẽ giải Bài T9/289">
  <figcaption>Hình vẽ Bài T9/289</figcaption>
</figure>

Trở lại bài toán ta đang quan tâm. Theo bổ đề 1, ta có:
$$\begin{aligned}
&(A_2B^2 - A_2C^2) + (B_2C^2 - B_2A^2) + (C_2A^2 - C_2B^2) \\
&= (A_1B^2 - A_1C^2) + (B_1C^2 - B_1A^2) + (C_1A^2 - C_1B^2) \\
&= (C_1A^2 - B_1A^2) + (A_1B^2 - C_1B^2) + (B_1C^2 - A_1C^2) \\
&= (C_1A_1^2 - B_1A_1^2) + (A_1B_1^2 - C_1B_1^2) + (B_1C_1^2 - A_1C_1^2) = 0.
\end{aligned}$$
Theo bổ đề 2, $A_1A_2, B_1B_2, C_1C_2$ đồng quy.

**Nhận xét.** Bổ đề 2 thường được gọi là định lí Cacnô (nhà toán học Pháp), rất có lợi trong việc chứng minh sự đồng quy của ba đường thẳng. Bài toán này có thể mở rộng sang không gian cho tứ diện được hay không? Mời các bạn cùng quan tâm. — *NGUYỄN MINH HÀ*

## Bài T10/289
*Cho tứ diện $ABCD$ nội tiếp một mặt cầu tâm $O$. Gọi $M$ là một điểm nằm trong tứ diện. Các tia $AM, BM, CM, DM$ cắt mặt cầu lần nữa ở các điểm $A_1, B_1, C_1, D_1$ tương ứng. Chứng minh rằng:*
$$\frac{V(A_1B_1C_1D_1)}{V(ABCD)} = \frac{MA_1 \cdot MB_1 \cdot MC_1 \cdot MD_1}{MA \cdot MB \cdot MC \cdot MD} \qquad (*)$$
*trong đó kí hiệu $V(XYZT)$ là thể tích khối tứ diện $XYZT$.*

**Lời giải 1** *(Hà Hữu Cao Trình, 11T, THPT NK Hoàng Văn Thụ, Hòa Bình và nhiều bạn khác)*.
Kí hiệu độ dài các cạnh của hai tứ diện $ABCD$ và $A_1B_1C_1D_1$ (cũng nội tiếp mặt cầu $(O)$) như sau: $BC = a, DA = a';\; CA = b, DB = b';\; AB = c, DC = c';\; B_1C_1 = a_1, D_1A_1 = a_1';\; C_1A_1 = b_1, D_1B_1 = b_1';\; A_1B_1 = c_1, D_1C_1 = c_1'$.

Thế thì ta có một kết quả quen thuộc (chẳng hạn, đã nêu trong tạp chí THTT số 282, tháng 12/2000):
- Tồn tại các tam giác $\mathcal{T}$ và $\mathcal{T}_1$ có độ dài các cạnh tương ứng là $aa', bb', cc'$ và $a_1a_1', b_1b_1', c_1c_1'$.
- Gọi $S$ và $S_1$ lần lượt là diện tích các tam giác $\mathcal{T}$ và $\mathcal{T}_1$ thì ta có $S = 6VR$ và $S_1 = 6V_1R$ (Công thức Crelle), trong đó $V$ và $V_1$ lần lượt là thể tích các tứ diện $ABCD$ và $A_1B_1C_1D_1$, còn $R$ là bán kính mặt cầu $(O)$ ngoại tiếp hai tứ diện đó. Từ đó suy ra:
$$\frac{V_1}{V} = \frac{S_1}{S}. \qquad (1)$$
Dễ thấy $\triangle MB_1C_1 \sim \triangle MCB$, từ đó ta được:
$$\frac{B_1C_1}{BC} = \frac{MB_1}{MC} = \frac{MC_1}{MB} \implies \frac{a_1^2}{a^2} = \frac{MB_1 \cdot MC_1}{MB \cdot MC}.$$
Cũng vậy, từ $\triangle MD_1A_1 \sim \triangle MAD \implies \dfrac{a_1'^2}{a'^2} = \dfrac{MA_1 \cdot MD_1}{MA \cdot MD}$.
Từ hai đẳng thức này, ta được:
$$\frac{a_1^2 a_1'^2}{a^2 a'^2} = \frac{MA_1 \cdot MB_1 \cdot MC_1 \cdot MD_1}{MA \cdot MB \cdot MC \cdot MD}$$
hay là $\dfrac{a_1 a_1'}{aa'} = k$, trong đó:
$$\frac{MA_1 \cdot MB_1 \cdot MC_1 \cdot MD_1}{MA \cdot MB \cdot MC \cdot MD} = k^2. \qquad (2)$$
Chứng minh tương tự, ta được $\dfrac{a_1 a_1'}{aa'} = \dfrac{b_1 b_1'}{bb'} = \dfrac{c_1 c_1'}{cc'} = k$.
Điều đó chứng tỏ rằng $\mathcal{T}_1$ đồng dạng với $\mathcal{T}$ theo tỉ số đồng dạng $k$, do đó:
$$\frac{S_1}{S} = k^2. \qquad (3)$$
Từ (1), (3) và (2) ta được hệ thức $(*)$ cần tìm.

**Lời giải 2** *(Nguyễn Xuân Trường, 12A1, THPT chuyên Vĩnh Phúc và nhiều bạn khác)*.
Kí hiệu thể tích các hình chóp tam giác $MBCD, MCDA, MDAB, MABC$ và $MB_1C_1D_1, MC_1D_1A_1, MD_1A_1B_1, MA_1B_1C_1$ lần lượt là $\alpha, \beta, \gamma, \delta;\; \alpha_1, \beta_1, \gamma_1, \delta_1$. Thế thì ta có hệ thức véctơ sau đây:
$$\alpha\overrightarrow{MA} + \beta\overrightarrow{MB} + \gamma\overrightarrow{MC} + \delta\overrightarrow{MD} = \vec{0}. \qquad (4)$$
Lại vì $M$ là điểm chung của các đoạn thẳng $AA_1, BB_1, CC_1, DD_1$ nên $\overrightarrow{MA} = -\dfrac{MA}{MA_1}\overrightarrow{MA_1}$ và các đẳng thức tương tự cho $\overrightarrow{MB}, \overrightarrow{MC}, \overrightarrow{MD}$. Thay vào (4) ta được:
$$\alpha\frac{MA}{MA_1}\overrightarrow{MA_1} + \beta\frac{MB}{MB_1}\overrightarrow{MB_1} + \gamma\frac{MC}{MC_1}\overrightarrow{MC_1} + \delta\frac{MD}{MD_1}\overrightarrow{MD_1} = \vec{0}.$$
Hệ thức này chứng tỏ điểm $M$ cũng nằm trong tứ diện $A_1B_1C_1D_1$, và do đó ta có:
$$\alpha_1\overrightarrow{MA_1} + \beta_1\overrightarrow{MB_1} + \gamma_1\overrightarrow{MC_1} + \delta_1\overrightarrow{MD_1} = \vec{0}. \qquad (5)$$
Đồng thời $\alpha + \beta + \gamma + \delta = V$ và $\alpha_1 + \beta_1 + \gamma_1 + \delta_1 = V_1$.
Đặt $\lambda = \dfrac{MA_1 \cdot MB_1 \cdot MC_1 \cdot MD_1}{MA \cdot MB \cdot MC \cdot MD}$ và $p = MA \cdot MA_1 = MB \cdot MB_1 = MC \cdot MC_1 = MD \cdot MD_1 = R^2 - OM^2 = -\mathcal{P}_{M/(O)}$ $(6)$.
Thế thì:
$$\frac{\alpha_1}{\alpha} = \frac{V(MB_1C_1D_1)}{V(MBCD)} = \frac{MB_1 \cdot MC_1 \cdot MD_1}{MB \cdot MC \cdot MD} = \frac{\lambda}{p} MA^2 \implies \alpha_1 = \frac{\lambda}{p}\alpha MA^2,$$
và các hệ thức tương tự cho $\beta_1, \gamma_1, \delta_1$. Suy ra:
$$V_1 = \alpha_1 + \beta_1 + \gamma_1 + \delta_1 = \frac{\lambda}{p}\left(\alpha MA^2 + \beta MB^2 + \gamma MC^2 + \delta MD^2\right). \qquad (7)$$
Mặt khác $\alpha OA^2 = \alpha(\overrightarrow{OM} + \overrightarrow{MA})^2 = \alpha OM^2 + \alpha MA^2 + 2\overrightarrow{OM}\cdot\alpha\overrightarrow{MA} \implies \alpha MA^2 = \alpha(R^2 - OM^2) - 2\overrightarrow{OM}\cdot\alpha\overrightarrow{MA}$. Cộng theo từng vế và dùng (4), (6) ta được:
$$\alpha MA^2 + \beta MB^2 + \gamma MC^2 + \delta MD^2 = Vp. \qquad (8)$$
Từ (6), (7) và (8) thu được hệ thức $(*)$.

**Nhận xét.** Bài toán này tương tự kết quả hình học phẳng $\dfrac{S(A_1B_1C_1)}{S(ABC)} = \dfrac{MA_1 \cdot MB_1 \cdot MC_1}{MA \cdot MB \cdot MC}$. Nhiều bạn trên toàn quốc có lời giải tốt. — *NGUYỄN ĐĂNG PHÁT*

## Bài L1/289
*Hai khối gỗ hình hộp giống nhau $A$ và $B$ đặt trên mặt phẳng ngang như hình vẽ, góc giữa $2$ mặt bên là $\alpha$. Hệ số ma sát trượt giữa $2$ khối và mặt phẳng ngang đều là $k$. Tìm điều kiện của $\alpha$ theo $a, b$ và $k$ để hệ cân bằng (bỏ qua ma sát giữa hai khối).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/293/figures/fig-09-l1-289-a.svg' | relative_url }}" alt="Hình vẽ đề Bài L1/289">
  <figcaption>Hình vẽ đề Bài L1/289</figcaption>
</figure>

**Lời giải.** Các lực tác dụng vào mỗi vật như trên hình dưới. Điều kiện cân bằng của hệ:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/293/figures/fig-09-l1-289-b.svg' | relative_url }}" alt="Phân tích lực Bài L1/289">
  <figcaption>Phân tích lực Bài L1/289</figcaption>
</figure>

1) $N_1 = mg;\; N = F_{ms};\; F_{ms} \le kN_1$.
2) Xét vật $B$, chọn trục quay đi qua $E$:
$$Nb\cos\alpha = \frac{1}{2}(b\sin\alpha - a\cos\alpha)mg \implies N = \frac{mg}{2}\left(\tan\alpha - \frac{a}{b}\right) = F_{ms} \le kmg \implies \alpha \le \arctan\left(\frac{a}{b} + 2k\right). \qquad (1)$$
Mặt khác phải có $N \ge 0 \implies \alpha \ge \arctan\dfrac{a}{b}$ $(2)$.
3) Xét vật $A$, chọn trục quay đi qua $D$, vật $A$ sẽ đổ sang trái nếu $Nb\cos\alpha > \dfrac{1}{2}mga$. Do đó để $A$ đứng yên phải có:
$$Nb\cos\alpha \le \frac{1}{2}mga \iff \frac{mg}{2}(b\sin\alpha - a\cos\alpha) \le \frac{1}{2}mga \iff \alpha \le 2\arctan\frac{a}{b}. \qquad (3)$$
Từ (1), (2), (3) rút ra:
$$\arctan\frac{a}{b} \le \alpha \le \min\left\{2\arctan\frac{a}{b},\; \arctan\left(\frac{a}{b} + 2k\right)\right\}.$$

**Nhận xét.** Chỉ có em *Trần Quang Vũ* (11A7, THPT chuyên Phan Bội Châu, Vinh, Nghệ An) có đáp số đúng và đầy đủ; một số em ở Bắc Giang, Hải Dương, Đồng Nai, Nam Định, Nghệ An, Quảng Ngãi, Vĩnh Phúc có lời giải gần đầy đủ. — *MAI ANH*

## Bài L2/289
*Một mạch điện xoay chiều như sơ đồ dưới. Trong mỗi hộp $X$ và $Y$ chỉ có một linh kiện hoặc là điện trở, hoặc là cuộn cảm hoặc là tụ điện. Ampe kế nhiệt $A$ trỏ $1$ ampe, $U_{BD} = U_{DF} = 10\,\text{V}$; $U_{BF} = 10\sqrt{3}\,\text{V}$. Công suất tiêu thụ của đoạn mạch $BF$ là $P = 5\sqrt{6}\,\text{W}$. Hãy xác định linh kiện trong $X$ và $Y$ và độ lớn của các đại lượng đặc trưng của các linh kiện đó. Cho biết tần số dòng điện xoay chiều là $f = 50\,\text{Hz}$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/293/figures/fig-09-l2-289-mach.svg' | relative_url }}" alt="Sơ đồ mạch điện Bài L2/289">
  <figcaption>Sơ đồ mạch điện Bài L2/289</figcaption>
</figure>

**Lời giải.** Hệ số công suất toàn mạch:
$$\cos\varphi = \frac{P}{UI} = \frac{5\sqrt{6}}{10\sqrt{3}\cdot 1} = \frac{\sqrt{2}}{2} \implies \varphi = \pm\frac{\pi}{4} \implies U_{BF} \text{ có thể sớm hoặc trễ pha góc } \frac{\pi}{4} \text{ so với } i.$$

**Trường hợp 1:** $U_{BF}$ sớm pha góc $\dfrac{\pi}{4}$ so với $i$.
Ta có giản đồ véctơ như trên hình 1, 2 ($\overrightarrow{BF}$ biểu diễn $U_{BF}$, $\overrightarrow{BD}$ biểu diễn $U_{BD}$ và $\overrightarrow{DF}$ biểu diễn $U_{DF}$). Vì $U_{BD} = U_{DF}$ và $U_{BF} = U_{BD}\sqrt{3}$ nên tam giác $DBF$ là tam giác cân và góc $\widehat{FBD} = \widehat{DFB} = 30^\circ$. Ở đây có 2 trường hợp:

a) $U_{BD}$ trễ pha hơn $U_{BF}$ góc $30^\circ$ (hình 1), nghĩa là $U_{BD}$ sớm pha hơn $i$ góc $\varphi_X = \varphi - 30^\circ = 15^\circ$. Như vậy $X$ là một cuộn cảm có tổng trở $Z_X$, điện trở thuần $R_X$ và độ tự cảm $L_X$. Ta có:
$$Z_X = \frac{U_{BD}}{I} = 10\,\Omega \implies R_X = Z_X\cos\varphi_X \approx 9{,}66\,\Omega, \quad Z_{LX} = Z_X\sin\varphi_X \approx 2{,}59\,\Omega \implies L_X \approx 8{,}24\,\text{mH}.$$
Ngoài ra, vì lí do đối xứng nên $\widehat{DFH} = 15^\circ \implies U_{DF}$ sớm pha góc $\varphi_Y = 90^\circ - 15^\circ = 75^\circ$ so với $i$; như vậy $Y$ là một cuộn cảm. Dễ dàng thấy rằng $R_Y = Z_{LX} \approx 2{,}59\,\Omega$ và $Z_{LY} = R_X \approx 9{,}66\,\Omega \implies L_Y \approx 30{,}7\,\text{mH}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/293/figures/fig-09-l2-289-h1.svg' | relative_url }}" alt="Giản đồ véc-tơ Hình 1">
  <figcaption>Hình 1</figcaption>
</figure>

b) $U_{BD}$ sớm pha hơn $U_{BF}$ góc $30^\circ$ (hình 2). Lập luận tương tự tìm được: $X$ là một cuộn cảm có $R'_X \approx 2{,}59\,\Omega,\; L'_X \approx 30{,}7\,\text{mH}$, và $Y$ là một cuộn cảm có $R'_Y \approx 9{,}66\,\Omega,\; L'_Y \approx 8{,}24\,\text{mH}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/293/figures/fig-09-l2-289-h2.svg' | relative_url }}" alt="Giản đồ véc-tơ Hình 2">
  <figcaption>Hình 2</figcaption>
</figure>

**Trường hợp 2:** $U_{BF}$ trễ pha góc $\dfrac{\pi}{4}$ so với $i$ (hình 3). Khi đó $U_{BD}$ và $U_{DF}$ cũng trễ pha hơn $i$ (góc $15^\circ$ và góc $75^\circ$). Như vậy trong mỗi hộp phải chứa ít ra là một tụ điện và một điện trở; trường hợp này không phù hợp với đề bài. Như vậy bài toán chỉ có 2 cặp nghiệm như trường hợp 1.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/293/figures/fig-09-l2-289-h3.svg' | relative_url }}" alt="Giản đồ véc-tơ Hình 3">
  <figcaption>Hình 3</figcaption>
</figure>

**Nhận xét.** Nhiều em ở Đà Nẵng, Hưng Yên, Quảng Ngãi, Hà Nội, Tiền Giang, Yên Bái, Bắc Ninh, Vĩnh Phúc, Nghệ An có lập luận chặt chẽ và đáp số đúng. — *MAI ANH*
