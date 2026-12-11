---
layout: thtt_article
title: "Giải bài kì trước (Các bài của số 272)"
slug: "11-giai-bai-ky-truoc-272"
section: "Giải bài kì trước"
author: "Tòa soạn TH&TT"
issue: 276
month: "06"
year: 2000
magazine_pages: "14–21"
pages: "14–21"
lang: vi
permalink: /thtt/276/11-giai-bai-ky-truoc-272/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/276/photos/banner-giai-bai-ky-truoc.webp' | relative_url }}" alt="Chuyên mục Giải bài kì trước">
</figure>

## Bài T1/272

*Giải phương trình nghiệm nguyên:*
$$x^3 + 8 = 7\sqrt{8x + 1}. \qquad (1)$$

**Lời giải.** Để phương trình $(1)$ có nghĩa thì $x \ge 0$. Do $x$ nguyên và $x \ge 0$ nên phương trình $(1)$ tương đương với:
$$\begin{aligned}
(1) &\iff (x^3 + 8)^2 = 49(8x + 1) \\
&\iff x^6 + 16x^3 - 392x + 15 = 0 \\
&\iff (x - 3)(x^5 + 3x^4 + 9x^3 + 43x^2 + 129x - 5) = 0.
\end{aligned}$$
Đặt $P(x) = x^5 + 3x^4 + 9x^3 + 43x^2 + 129x - 5$. Ta có: $P(0) = -5$, với $x \ge 1$ thì $P(x) > 0$. Vậy phương trình $(1)$ chỉ có $1$ nghiệm nguyên $x = 3$.

*Nhận xét (Tố Nguyên):* Có rất nhiều bạn có lời giải đúng như trên.

## Bài T2/272

*Chứng minh bất đẳng thức*
$$\left(\frac{4a}{b + c} + 1\right)\left(\frac{4b}{a + c} + 1\right)\left(\frac{4c}{a + b} + 1\right) > 25$$
*trong $a, b, c$ là các số dương.*

**Lời giải.** Vì vai trò của $a, b, c$ là như nhau cho nên ta có thể giả sử rằng $0 < a \le b \le c$. Đặt $S = a + b + c$. Bất đẳng thức cần chứng minh tương đương với:
$$(S + 3a)(S + 3b)(S + 3c) > 25(S - a)(S - b)(S - c)$$
$$\iff S^3 + 3S^2(a + b + c) + 9S(ab + bc + ca) + 27abc > 25S^3 - 25S^2(a + b + c) + 25S(ab + bc + ca) - 25abc$$
$$\iff 4S^3 - 16S(ab + bc + ca) + 52abc > 0 \iff S\left(S^2 - 4(ab + bc + ca)\right) + 13abc > 0$$
$$\iff S\left((a + b - c)^2 - 4ab\right) + 13abc > 0 \iff S(a + b - c)^2 + ab(13c - 4S) > 0.$$
Bất đẳng thức cuối cùng đúng vì $13c - 4S = 13c - 4(a + b + c) = 9c - 4(a + b) > 0$.

*Nhận xét (Vũ Đình Hòa):* Có một số bạn giải sai khi chứng minh vế trái $\ge 27$. Hầu hết các bạn tham gia giải đã giải rất tốt như lời giải trên.

## Bài T3/272

*Giải bất phương trình:*
$$\sqrt[4]{(x - 2)(4 - x)} + \sqrt[4]{x - 2} + \sqrt[4]{4 - x} + 6x\sqrt{3x} \le x^3 + 30.$$

**Lời giải.** Điều kiện căn thức có nghĩa: $2 \le x \le 4$. Áp dụng bất đẳng thức Côsi ta có:
$$\sqrt[4]{(x - 2)(4 - x)} \le \sqrt{\frac{(x - 2) + (4 - x)}{2}} = 1 \qquad (1)$$
$$6x\sqrt{3x} = 2\sqrt{27x^3} \le 27 + x^3. \qquad (2)$$
Áp dụng liên tiếp bất đẳng thức Bunhiacôpski thì:
$$\left(\sqrt[4]{x - 2} + \sqrt[4]{4 - x}\right)^2 \le 2\left(\sqrt{x - 2} + \sqrt{4 - x}\right) \le 2\sqrt{2(x - 2 + 4 - x)} = 4$$
$$\implies \sqrt[4]{x - 2} + \sqrt[4]{4 - x} \le 2. \qquad (3)$$
Cộng từng vế của $(1)$, $(2)$, $(3)$ ta thấy bất phương trình thỏa mãn với mọi $x$ thuộc $[2; 4]$.

*Nhận xét (Lê Thống Nhất):* Nhiều bạn viết $x^3 - 6x\sqrt{3x} + 30 = (x\sqrt{x} - 3\sqrt{3})^2 + 3 \ge 3$ và nhận xét dấu bằng xảy ra $\iff x = 3$. Nhiều bạn trên khắp cả nước trình bày tốt.

## Bài T4/272

*Cho ba đường tròn $(O_1), (O_2), (O_3)$ tiếp xúc ngoài với nhau từng đôi một. Gọi $A, B, C$ lần lượt là tiếp điểm của các cặp đường tròn $(O_1)$ và $(O_3)$, $(O_2)$ và $(O_3)$, $(O_1)$ và $(O_2)$. Tiếp tuyến chung của $(O_1)$ và $(O_2)$ qua $C$ cắt đường tròn $(O_3)$ tại $M$ và $N$. Gọi $D$ là trung điểm của $MN$. Chứng minh rằng $C$ là tâm đường tròn bàng tiếp của $\triangle ABD$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/276/figures/giai-t4-272.svg' | relative_url }}" alt="Ba đường tròn (O1), (O2), (O3) tiếp xúc ngoài bài T4/272">
</figure>

**Lời giải.** Kẻ $2$ tiếp tuyến chung của $(O_1)$ và $(O_3)$, $(O_3)$ và $(O_2)$, chúng cắt nhau tại $S$. Như vậy $S \in CD$.

Năm điểm $A, B, D, S, O_3$ cùng nằm trên một đường tròn đường kính $SO_3$. Ta có $SA = SB$ nên $\angle AO_3S = \angle BO_3S$. Mặt khác $\angle ADS = \angle AO_3S$, $\angle BDS = \angle BO_3S$. Vậy $\angle ADS = \angle BDS$. Do đó $SD$ là phân giác trong của $\angle ADB$.

Trên đoạn $SD$ lấy điểm $I$ sao cho $SI = SA$. Ta có $\angle SAI = \angle SIA$, nên $\angle SAB + \angle BAI = \angle IDA + \angle IAD$. Mà $\angle SAB = \angle SDB = \angle IDA$ nên $\angle IAD = \angle IAB$. Vậy $AI$ là phân giác trong của góc $\angle BAD$.

Do $SA = SC = SI$ nên $\triangle ACI$ vuông ở $A$ hay $AC \perp AI$. Vậy $AC$ là phân giác ngoài của góc $\angle BAD$, suy ra $C$ là tâm đường tròn bàng tiếp $\triangle ABD$.

*Nhận xét (Vũ Kim Thủy):* Nhiều bạn ở Yên Bái, Phú Thọ, Vĩnh Phúc, Hải Dương, Hà Nam, Hải Phòng, Hà Nội, Nam Định, Nghệ An, Hà Tĩnh, Đồng Nai, Bạc Liêu giải tốt bài này.

## Bài T5/272

*Cho tứ giác lồi $ABCD$ với $AB + CD = BC + DA$. Tìm tập hợp các điểm $M$ nằm bên trong tứ giác $ABCD$ sao cho tổng các khoảng cách từ $M$ đến $AB$ và $CD$ bằng tổng các khoảng cách từ $M$ đến $BC$ và $DA$.*

**Lời giải.** Bạn đọc tự chứng minh bổ đề sau (h.1):

*Bổ đề:* Tập hợp những điểm $M$ nằm trong góc $xSy$ có tổng khoảng cách từ $M$ tới hai cạnh của góc bằng $k$ không đổi là đoạn thẳng $BC$, sao cho $k = d(B, Sy) = d(C, Sx) = 2d(I, Sy) = 2d(I, Sx)$, trong đó $I$ là hình chiếu của $M$ lên tia phân giác $St$ của góc $xSy$, còn $d(I, \Delta)$ kí hiệu khoảng cách từ $I$ đến đường thẳng $\Delta$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/276/figures/giai-t5-272-h1.svg' | relative_url }}" alt="Hình 1 — Bổ đề khoảng cách trong góc xSy">
  <figcaption>h.1</figcaption>
</figure>

Trở về bài toán. Gọi $ME, MF, MH, MK$ lần lượt là khoảng cách từ $M$ tới $AD, BC, AB, CD$. Điều kiện $AB + CD = BC + DA$ tương đương với $ABCD$ ngoại tiếp đường tròn tâm $O$ bán kính $r$. Ta xét 3 trường hợp sau:

1. **Tứ giác $ABCD$ là hình thoi.** Dễ thấy tập hợp các điểm $M$ thỏa mãn đề bài là tất cả các điểm nằm trong (kể cả các cạnh) hình thoi $ABCD$.

2. **Tứ giác $ABCD$ có $AB \parallel CD$**, hai đường thẳng $AD$ và $BC$ cắt nhau tại $S$ (h.2). Kẻ $MI \perp SO$ thì theo bổ đề có $ME + MF = MH + MK \iff ME + MF = 2r \iff 2d(I, SD) = 2r$, nghĩa là $I$ trùng với $O$. Từ đó suy ra: Tập hợp các điểm $M$ thỏa mãn đề bài là đoạn thẳng $PQ$ ($P \in AD, Q \in BC$) sao cho $PQ$ vuông góc với $SO$ tại $O$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/276/figures/giai-t5-272-h2.svg' | relative_url }}" alt="Hình 2 — Trường hợp AB song song CD">
  <figcaption>h.2</figcaption>
</figure>

3. **Tứ giác $ABCD$ có hai đường thẳng $AD$ và $BC$ cắt nhau tại $S$, hai đường thẳng $AB$ và $CD$ cắt nhau tại $T$** (h.3). Xét $M$ khác $O$. Gọi hình chiếu của $M$ lên $SO$ và $TO$ lần lượt là $I$ và $J$. Từ giả thiết:
$$MH + MK = ME + MF \iff 2d(I, AD) = 2d(J, CD) \iff \frac{IX}{OG} = \frac{JY}{ON} \iff \frac{IS}{OS} = \frac{JT}{OT} \iff \frac{OI}{OS} = \frac{OJ}{OT}. \qquad (1)$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/276/figures/giai-t5-272-h3.svg' | relative_url }}" alt="Hình 3 — Trường hợp tổng quát với giao điểm S, T, V">
  <figcaption>h.3</figcaption>
</figure>

- *Thuận:* Qua $S$ kẻ $SV \perp SO$, hai đường thẳng $SV$ và $OM$ cắt nhau tại $V$. Theo định lí Talet $\dfrac{OI}{OS} = \dfrac{OM}{OV}$ $(2)$. Từ $(1)$ và $(2)$ theo định lí đảo Talet có $\dfrac{OJ}{OT} = \dfrac{OM}{OV} \implies MJ \parallel VT \implies VT \perp OT$. Giao điểm $V$ của $SV$ và $VT$ là điểm cố định và điểm $M$ nằm trên đường thẳng $VO$. Giả sử đường thẳng $VO$ cắt 2 cạnh của $ABCD$ tại $P$ và $Q$ thì tập hợp các điểm $M$ thỏa mãn đề bài thuộc đoạn thẳng $PQ$.
- *Đảo:* Giả sử điểm $M$ thuộc đoạn thẳng $PQ$ xác định như trên. Gọi hình chiếu của $M$ lên $SO$ và $TO$ lần lượt là $I$ và $J$. Do sự xác định điểm $V$ thì $\dfrac{OI}{OS} = \dfrac{OM}{OV} = \dfrac{OJ}{OT}$ thỏa mãn $(1) \implies$ điểm $M$ thỏa mãn đề bài. Kết luận của trường hợp (3): tập hợp điểm $M$ thỏa mãn đề bài là đoạn thẳng $PQ$ xác định như trên.

*Nhận xét (Việt Hải):* Trong trường hợp (3) sau khi có $(1)$, ta có thể xác định thêm điểm $Q \ne O$ (h.4) dựa vào nhận xét: trong $\triangle ADT$ với các đường phân giác $AG$ và $DF$ thì điểm $Q$ bất kì thuộc đoạn thẳng $GF$ có tính chất $d(Q, AT) + d(Q, DT) = d(Q, AD)$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/276/figures/giai-t5-272-h4.svg' | relative_url }}" alt="Hình 4 — Cách xác định khác khi góc B tù">
  <figcaption>h.4</figcaption>
</figure>

## Bài T6/272

*Tìm tất cả các số nguyên tố $p$ sao cho*
$$f(p) = (2 + 3) - (2^2 + 3^2) + (2^3 + 3^3) - \dots - (2^{p - 1} + 3^{p - 1}) + (2^p + 3^p)$$
*chia hết cho $5$.*

**Lời giải** *(của bạn Hà Minh Cường, 10A, ĐHSP Hà Nội).* Ta có với $k$ lẻ thì $2^k + 3^k \equiv 0 \pmod{5}$. Vậy
$$f(p) \equiv 0 \pmod{5} \iff \sum_{i = 1}^{\frac{p - 1}{2}} (2^{2i} + 3^{2i}) \equiv 0 \pmod{5}.$$
Mà $3^{2i} \equiv (-2)^{2i} \equiv 2^{2i} \pmod{5} \implies f(p) \equiv 0 \pmod{5}$
$$\iff \sum_{i = 1}^{\frac{p - 1}{2}} 2^{2i} \equiv 0 \pmod{5} \iff \sum_{i = 1}^{\frac{p - 1}{2}} (-1)^i \equiv 0 \pmod{5} \iff \frac{p - 1}{2} = 2k \iff p = 4k + 1 \quad (k \in \mathbb{N}^*).$$

*Nhận xét (Đặng Hùng Thắng):* Đây là bài toán tương đối dễ nên rất nhiều bạn giải đúng. Có thể thay $p$ bởi số nguyên dương $n$ bất kì thì kết quả là $n = 4k$ hoặc $n = 4k + 1$.

## Bài T7/272

*Tìm số các nghiệm của phương trình sau theo tham số $k$:*
$$(1 - x)\ln\frac{2k + 1 - 2kx}{2kx - 2k + 1} - 1 = 0.$$

**Lời giải** *(Trần Tất Đạt, 12B Toán, ĐHKHTN–ĐHQG Hà Nội; Nguyễn Hồng Kiên, 10T, THPT Nguyễn Trãi, Hải Dương và nhiều bạn khác).*
- Với $k = 0$ phương trình vô nghiệm.
- Với $k \ne 0$ ta đặt $2k(1 - x) = t$ và được phương trình theo $t$ là $t\ln\dfrac{1 + t}{1 - t} = 2k$ với $-1 < t < 1$.

Xét hàm số $f(t) = t\ln\dfrac{1 + t}{1 - t}$ với $-1 < t < 1$. Nhận xét rằng $f(0) = 0$ và $\displaystyle\lim_{t \to \pm 1} f(t) = +\infty$. Ta có:
$$f'(t) = \ln\frac{1 + t}{1 - t} + \frac{2t}{1 - t^2}, \quad f'(0) = 0, \qquad f''(t) = \frac{4}{(1 - t^2)^2} > 0, \quad \forall t \in (-1, 1).$$
Vậy $t = 0$ là cực tiểu của hàm và hàm $f'(t)$ đồng biến trong $(0, 1)$. Suy ra $f(t)$ nghịch biến trong $(-1, 0)$ và đồng biến trong $(0, 1)$. Do vậy, khi $k \le 0$ phương trình đã cho vô nghiệm và khi $k > 0$ phương trình có $2$ nghiệm phân biệt.

*Nhận xét (Nguyễn Văn Mậu):* Một số bạn giải bằng phương pháp đồ thị cũng cho kết quả đúng.

## Bài T8/272

*Gọi $m$ và $M$ lần lượt là số nhỏ nhất và số lớn nhất trong tập hợp các số dương $a_1, a_2, \dots, a_n$ ($n \ge 2$). Chứng minh bất đẳng thức:*
$$\left(\sum_{i = 1}^n a_i\right)\left(\sum_{i = 1}^n \frac{1}{a_i}\right) \le n^2 + \frac{n(n - 1)}{2}\left(\sqrt{\frac{M}{m}} - \sqrt{\frac{m}{M}}\right)^2. \qquad (*)$$
*Đẳng thức xảy ra khi nào?*

**Lời giải** *(của bạn Vũ Nhật Huy, 9A, THCS Vĩnh Tường, Vĩnh Phúc và một số bạn).* Ta có:
$$\left(\sum_{i = 1}^n a_i\right)\left(\sum_{i = 1}^n \frac{1}{a_i}\right) = \frac{1}{2}\sum_{i, j = 1}^n \left(\frac{a_i}{a_j} + \frac{a_j}{a_i}\right) = \frac{1}{2}\sum_{i, j = 1}^n \left(2 + \left(\sqrt{\frac{a_i}{a_j}} - \sqrt{\frac{a_j}{a_i}}\right)^2\right) = n^2 + \frac{1}{2}\sum_{i, j = 1}^n \left(\sqrt{\frac{a_i}{a_j}} - \sqrt{\frac{a_j}{a_i}}\right)^2. \qquad (1)$$
Chú ý với mọi $i, j = 1, 2, \dots, n$ có $m \le a_i \le M, m \le a_j \le M \implies \dfrac{m}{M} \le \dfrac{a_i}{a_j} \le \dfrac{M}{m}$, $\dfrac{m}{M} \le \dfrac{a_j}{a_i} \le \dfrac{M}{m}$
$$\implies \left(\sqrt{\frac{a_i}{a_j}} - \sqrt{\frac{a_j}{a_i}}\right)^2 \le \left(\sqrt{\frac{M}{m}} - \sqrt{\frac{m}{M}}\right)^2. \qquad (2)$$
Với $i = j$ thì $\sqrt{\dfrac{a_i}{a_j}} - \sqrt{\dfrac{a_j}{a_i}} = 0$, còn với $i \ne j$ (có $n(n - 1)$ cặp $i, j$ như thế) thì ta dùng bất đẳng thức $(2)$. Do đó, từ $(1)$ và $(2)$ ta nhận được bất đẳng thức $(*)$ cần phải chứng minh. Trong bất đẳng thức $(2)$ dấu đẳng thức xảy ra khi và chỉ khi $\dfrac{a_i}{a_j} = \dfrac{m}{M}$ hoặc $\dfrac{a_i}{a_j} = \dfrac{M}{m}$. Bởi vậy bất đẳng thức $(*)$ trở thành đẳng thức khi và chỉ khi $n = 2$ hoặc $a_1 = a_2 = \dots = a_n$.

*Nhận xét (Nguyễn Minh Đức):* Tòa soạn nhận được lời giải của gần 350 bạn, đa số các bạn giải đúng.

## Bài T9/272

*Gọi $r, r_b, r_c$ lần lượt là bán kính đường tròn nội tiếp, đường tròn bàng tiếp tương ứng với góc $B$ và góc $C$ của tam giác $ABC$. Chứng minh rằng nếu $r + r_b + r_c = p$ (nửa chu vi của tam giác $ABC$) thì tam giác $ABC$ vuông ở $A$.*

**Lời giải.**

*Cách 1* *(của bạn Võ Huy Phương, 10T, THPT chuyên Thoại Ngọc Hầu, Long Xuyên, An Giang).* Từ giả thiết:
$$r + r_b + r_c = p \implies \frac{S}{p} + \frac{S}{p - b} + \frac{S}{p - c} = \frac{S}{r} \implies \frac{1}{p - b} + \frac{1}{p - c} = \frac{1}{r} - \frac{1}{p} \implies \frac{a}{(p - b)(p - c)} = \frac{p - r}{pr}$$
$$\implies \frac{S}{(p - a)(p - b)} = \frac{p - r}{a} \implies \sqrt{\frac{p(p - a)}{(p - b)(p - c)}} = \frac{p - r}{a} \implies \operatorname{cotg}\frac{A}{2} = \frac{p - r}{a}. \qquad (1)$$
Mà $\operatorname{cotg}\dfrac{A}{2} = \dfrac{p - a}{r}$, nên:
$$\frac{p - a}{r} = \frac{p - r}{a} \implies a(p - a) = r(p - r) \implies ap - a^2 = rp - r^2 \implies (a - r)(p - a - r) = 0.$$
Vì $a \ge h_b > r \implies a - r > 0$ nên từ đẳng thức trên suy ra $p - a - r = 0 \implies \dfrac{p - r}{a} = 1$. Kết hợp với $(1)$, ta có $\operatorname{cotg}\dfrac{A}{2} = 1 \implies \dfrac{A}{2} = 45^\circ \implies A = 90^\circ$ (đpcm).

*Cách 2* *(của bạn Võ Trần Thành, 10T, THPT Năng Khiếu, Quảng Bình).* Ta có $r = p\operatorname{tg}\frac{A}{2}\operatorname{tg}\frac{B}{2}\operatorname{tg}\frac{C}{2}$, $r_b = p\operatorname{tg}\frac{B}{2}$, $r_c = p\operatorname{tg}\frac{C}{2}$, $\operatorname{tg}\frac{B}{2}\operatorname{tg}\frac{C}{2} + \operatorname{tg}\frac{C}{2}\operatorname{tg}\frac{A}{2} + \operatorname{tg}\frac{A}{2}\operatorname{tg}\frac{B}{2} = 1$ $(1)$.
Vì vậy, từ giả thiết $r + r_b + r_c = p$ suy ra:
$$\operatorname{tg}\frac{A}{2}\operatorname{tg}\frac{B}{2}\operatorname{tg}\frac{C}{2} + \operatorname{tg}\frac{B}{2} + \operatorname{tg}\frac{C}{2} = \operatorname{tg}\frac{B}{2}\operatorname{tg}\frac{C}{2} + \operatorname{tg}\frac{C}{2}\operatorname{tg}\frac{A}{2} + \operatorname{tg}\frac{A}{2}\operatorname{tg}\frac{B}{2}$$
$$\implies \left(\operatorname{tg}\frac{A}{2} - 1\right)\left(\operatorname{tg}\frac{B}{2}\operatorname{tg}\frac{C}{2} - \operatorname{tg}\frac{B}{2} - \operatorname{tg}\frac{C}{2}\right) = 0. \qquad (2)$$
Nếu $\operatorname{tg}\frac{B}{2}\operatorname{tg}\frac{C}{2} - \operatorname{tg}\frac{B}{2} - \operatorname{tg}\frac{C}{2} = 0$ thì $\operatorname{tg}\frac{B}{2}\operatorname{tg}\frac{C}{2} = \operatorname{tg}\frac{B}{2} + \operatorname{tg}\frac{C}{2} \ge 2\sqrt{\operatorname{tg}\frac{B}{2}\operatorname{tg}\frac{C}{2}} \implies \operatorname{tg}\frac{B}{2}\operatorname{tg}\frac{C}{2} \ge 4$, mâu thuẫn với $(1)$. Vậy từ $(2)$ ta có $\operatorname{tg}\frac{A}{2} - 1 = 0 \implies A = 90^\circ$ (đpcm).

*Cách 3* *(của bạn Nguyễn Văn Thích, Ngũ Kiên, Vĩnh Tường, Vĩnh Phúc).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/276/figures/giai-t9-272.svg' | relative_url }}" alt="Tam giác ABC với tâm nội tiếp I và hai tâm bàng tiếp J, K">
</figure>

Gọi $I$ là tâm đường tròn nội tiếp, $J, K$ là tâm các đường tròn bàng tiếp tương ứng với các đỉnh $B, C$ của tam giác $ABC$ (xem hình), $H, F, E$ lần lượt là hình chiếu của $I, J, K$ trên $BC$. Dễ thấy $BF = CE (= p) \implies BE = CF$ $(1)$; $\triangle KEB \sim \triangle BHI$; $\triangle JFC \sim \triangle CHI$, suy ra $\dfrac{KE}{BH} = \dfrac{BE}{IH}$ $(2)$; $\dfrac{JF}{CH} = \dfrac{CF}{IH}$ $(3)$. Từ $(1)$, $(2)$, $(3)$ và theo tính chất của tỉ lệ thức ta có:
$$\frac{KE}{BH} = \frac{BE}{IH} = \frac{CF}{IH} = \frac{JF}{CH} = \frac{KE + JF - BE}{BH + CH - IH} = \frac{r_b + r_c - BE}{p - r - BE} = 1$$
(vì theo giả thiết $r + r_b + r_c = p \implies r_b + r_c = p - r$) $\implies KE = BH \implies KB = IB \implies \triangle KBI$ vuông cân tại $B \implies \angle CIB = 135^\circ \implies \dfrac{A}{2} + 90^\circ = 135^\circ \implies A = 90^\circ$ (đpcm).

*Nhận xét (Nguyễn Minh Hà):* Nhiều bạn giải tốt, tuy nhiên một số bạn ngộ nhận khi chứng minh $r + r_b + r_c = p \implies r_a = p$ mà lại dựa vào giả thiết $\widehat{A} = 90^\circ$.

## Bài T10/272

*Xét các tứ diện $A_1A_2A_3A_4$ cùng ngoại tiếp một mặt cầu cho trước. Mỗi tiếp diện của mặt cầu, song song với một mặt của mỗi tứ diện này, cắt ra khỏi tứ diện đó một tứ diện nhỏ. Gọi $v_i$ ($i = 1, 2, 3, 4$) là thể tích của tứ diện nhỏ có đỉnh $A_i$ và $V$ là thể tích của tứ diện $A_1A_2A_3A_4$. Tính giá trị nhỏ nhất của $\dfrac{v_1 + v_2 + v_3 + v_4}{V}$ và xác định dạng của những tứ diện $A_1A_2A_3A_4$ như thế.*

**Lời giải.** Gọi $r$ là bán kính mặt cầu $(\mathscr{C})$ đã cho, $h_i$ là chiều cao của tứ diện $A_1A_2A_3A_4$ hạ từ đỉnh $A_i$ xuống mặt đối diện $A_jA_kA_l$ (với $\{i, j, k, l\} = \{1, 2, 3, 4\}$) và $h'_i$ là chiều cao của tứ diện nhỏ $A_iA'_jA'_kA'_l$ hạ từ đỉnh $A_i$ đến mặt đối diện $A'_jA'_kA'_l$. Vì $A'_jA'_kA'_l$ là tiếp diện của mặt cầu $(\mathscr{C})$ và song song với $A_jA_kA_l$ nên $d(A'_jA'_kA'_l, A_jA_kA_l) = 2r$ và do đó $h'_i = h_i - 2r$, đồng thời $A_iA'_jA'_kA'_l \sim A_iA_jA_kA_l$ với tỉ số đồng dạng (vị tự) $k_i = \dfrac{h'_i}{h_i} = 1 - \dfrac{2r}{h_i}$ ($i = 1, 2, 3, 4$) $(1)$. Từ đó ta được:
$$\sum_{i = 1}^4 \frac{v_i}{V} = \sum_{i = 1}^4 k_i^3 = \sum_{i = 1}^4 \left(1 - \frac{2r}{h_i}\right)^3. \qquad (2)$$
Mặt khác, ta có hệ thức:
$$k_1^3 + k_2^3 = (k_1 + k_2)(k_1^2 - k_1k_2 + k_2^2) = \frac{1}{4}(k_1 + k_2)\left[(k_1 + k_2)^2 + 3(k_1 - k_2)^2\right] \ge \frac{1}{4}(k_1 + k_2)^3. \qquad (a)$$
Chứng minh tương tự: $k_3^3 + k_4^3 \ge \dfrac{1}{4}(k_3 + k_4)^3$ $(b)$. Từ $(a)$ và $(b)$ ta được:
$$\sum_{i = 1}^4 k_i^3 \ge \frac{1}{16}\left(\sum_{i = 1}^4 k_i\right)^3. \qquad (3)$$
Mặt khác, lại có:
$$\sum_{i = 1}^4 k_i = \sum_{i = 1}^4 \left(1 - \frac{2r}{h_i}\right) = 4 - 2r\sum_{i = 1}^4 \frac{1}{h_i} = 4 - 2 = 2 \qquad (4)$$
(vì $\sum_{i = 1}^4 \dfrac{1}{h_i} = \dfrac{1}{r}$, chứng minh bằng phương pháp thể tích).

Từ $(2)$, $(3)$ và $(4)$ ta được $\min \sum_{i = 1}^4 \dfrac{v_i}{V} = \dfrac{1}{2}$. Dấu đẳng thức đạt được khi và chỉ khi $k_1 = k_2 = k_3 = k_4 \iff h_1 = h_2 = h_3 = h_4 \iff S_1 = S_2 = S_3 = S_4$, tức là $A_1A_2A_3A_4$ là **tứ diện gần đều** (có các cặp cạnh đối diện bằng nhau).

*Nhận xét (Nguyễn Đăng Phát):* Khá nhiều bạn kết luận nhầm là tứ diện đều thay vì tứ diện gần đều.

## Bài L1/272

*Một vật $M$ lăn từ chân của một mặt phẳng nghiêng lên phía trên với vận tốc ban đầu $v_0$. Điểm $B$ ở trên mặt phẳng nghiêng cách $A$ là $30\text{ cm}$. Điểm $C$ ở chính giữa của điểm $B$ và điểm cao nhất $D$ mà vật $M$ sẽ đạt được nếu không có va chạm. Tại điểm $C$ người ta giữ một vật $M_1$ cùng khối lượng với vật $M$. Khi lăn đến $C$ vật $M$ va chạm xuyên tâm, đàn hồi với vật $M_1$ (khi bắt đầu va chạm vật $M_1$ coi là hoàn toàn tự do). Sau đó vật $M$ đi xuống qua điểm $B$ trước vật $M_1$ là $2\text{ s}$ và qua điểm $A$ trước vật $M_1$ là $1{,}9\text{ s}$. Tìm $v_0$ và gia tốc của vật $M$. Bỏ qua ma sát.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/276/figures/giai-l1-272.svg' | relative_url }}" alt="Mặt phẳng nghiêng góc alpha với vật M và M1 bài L1/272">
</figure>

**Hướng dẫn giải.** Trong quá trình chuyển động trên mặt phẳng nghiêng các vật $M$ và $M_1$ chỉ chịu tác dụng của trọng lực và phản lực của mặt nghiêng; hai vật có cùng khối lượng và cùng gia tốc với độ lớn $a = g\sin\alpha$. Kí hiệu $D$ là điểm cao nhất mà $M$ đạt được nếu không có va chạm, ta có:
$$AD = \frac{v_0^2}{2a} = AB + 2BC \implies v_0^2 = 2a(AB + 2BC). \qquad (1)$$
Kí hiệu $v, v'$ lần lượt là các vận tốc của $M$ trước và sau va chạm, $v_1$ là vận tốc của $M_1$ sau va chạm. Áp dụng các định luật bảo toàn động lượng và bảo toàn cơ năng suy ra $v' = 0$; $v_1 = v$ (hai vật trao đổi vận tốc cho nhau).

Ta có $v_0^2 - v^2 = 2a(AB + BC) \implies v = \sqrt{2a\cdot BC}$ (chú ý đến $(1)$) $(2)$. Thời gian vật $M$ đi xuống qua $B$ và $A$ lần lượt là:
$$t_1 = \sqrt{\frac{2BC}{a}}; \qquad t'_1 = \sqrt{\frac{2(BC + AB)}{a}}.$$
Sau va chạm vật $M_1$ đi lên được quãng đường là $\dfrac{v^2}{2a} = BC$ (theo $(2)$), nghĩa là nó lên tới được điểm $D$, trong khoảng thời gian $t' = \dfrac{v}{a} = \sqrt{\dfrac{2BC}{a}}$. Thời gian vật $M_1$ đi xuống qua $B$ và $A$ lần lượt là:
$$t_2 = t' + \sqrt{\frac{2\cdot 2BC}{a}}; \qquad t'_2 = t' + \sqrt{\frac{2(2BC + AB)}{a}}. \qquad (3)$$
Theo đề bài ta có: $t_2 - t_1 = 2$ và $t'_2 - t'_1 = 1{,}9$ $(4)$. Từ các phương trình đó tìm được: $BC \approx 0{,}46\text{ m}$; $a = 0{,}46\text{ m/s}^2$; $v_0 \approx 1{,}07\text{ m/s}$.

*Nhận xét (Mai Anh):* Nhiều bạn ở Thái Nguyên, Hà Nam, Hà Tây, Hà Nội, Ninh Bình, Hà Tĩnh, Đồng Tháp, Yên Bái, Đồng Nai, Nghệ An, Thanh Hóa, Bắc Ninh, Vĩnh Phúc có lời giải đúng và gọn.

## Bài L2/272

*Một dây dẫn bằng đồng, tiết diện tròn được uốn thành một vòng tròn đường kính $d = 40\text{ cm}$. Thả vòng rơi vào một từ trường. Mặt phẳng của vòng dây luôn luôn nằm ngang. Biết rằng độ lớn của vectơ cảm ứng từ biến thiên với độ cao theo quy luật: $|B| = B_0(1 + \alpha H)$ ($\text{T}$), với $B_0 = 0{,}2\text{ T}$, $\alpha = 0{,}8$. Tìm vận tốc rơi đều của vòng. Bỏ qua sức cản của không khí.*

**Hướng dẫn giải.** Suất điện động cảm ứng xuất hiện trong vòng:
$$E_C = \left|\frac{\Delta\varphi}{\Delta t}\right| = \frac{\pi d^2}{4}B_0\alpha\cdot\frac{\Delta H}{\Delta t}.$$
Kí hiệu $v = \dfrac{\Delta H}{\Delta t}$ là vận tốc rơi đều của vòng, ta có $E_C = \dfrac{\pi d^2}{4}B_0\alpha v$. Dòng điện chạy trong vòng:
$$I = \frac{E_C}{R} = \frac{\pi d^2 B_0\alpha v}{4R}. \qquad (1)$$
Khi vòng rơi đều, động năng của nó không thay đổi, độ biến thiên thế năng bằng nhiệt lượng tỏa ra của vòng: $mgh = I^2 Rt$, với $h$ là độ cao mà vòng rơi được trong thời gian $t$. Vì $\dfrac{h}{t} = v$, nên $mgv = I^2 R$. Thay biểu thức $(1)$ của $I$ vào rút ra:
$$v = \frac{16mgR}{\pi^2 d^4 B_0^2 \alpha^2} = \frac{16gD\rho}{d^2 B_0^2 \alpha^2},$$
với $D, \rho$ là khối lượng riêng và điện trở suất của đồng ($D = 8{,}9\cdot 10^3\text{ kg/m}^3$ và $\rho = 1{,}7\cdot 10^{-8}\,\Omega\cdot\text{m}$). Suy ra $v \approx 5{,}9\text{ m/s}$.

*Nhận xét (Mai Anh):* Các bạn ở Đồng Tháp, Quảng Nam, Nghệ An, Vĩnh Phúc có lời giải đầy đủ và đúng.
