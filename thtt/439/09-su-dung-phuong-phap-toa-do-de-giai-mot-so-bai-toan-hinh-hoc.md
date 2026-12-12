---
layout: thtt_article
title: "Sử dụng phương pháp toạ độ để giải một số bài toán hình học"
slug: "09-su-dung-phuong-phap-toa-do-de-giai-mot-so-bai-toan-hinh-hoc"
section: "Phương pháp giải Toán"
author: "Trần Xuân Đáng (GV THPT chuyên Lê Hồng Phong, Nam Định)"
issue: 439
month: "01"
year: 2014
magazine_pages: "13–15"
pages: "13–15"
lang: vi
permalink: /thtt/439/09-su-dung-phuong-phap-toa-do-de-giai-mot-so-bai-toan-hinh-hoc/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/439/photos/header-phuong-phap-giai-toan.webp' | relative_url }}" alt="Phương pháp giải Toán">
</figure>

Trong kì thi Olympic Toán học Quốc tế (IMO) năm 2013 tại Colombia có bài toán hình học phẳng với nội dung như sau:

**Bài toán 1.** *Cho tam giác nhọn $ABC$ với trực tâm $H$. Cho $W$ là một điểm tuỳ ý trên cạnh $BC$, khác với các điểm $B$ và $C$. Các điểm $M$ và $N$ tương ứng là chân các đường cao hạ từ $B$ và $C$. Kí hiệu $\omega_1$ là đường tròn ngoại tiếp tam giác $BWN$ và gọi $X$ là điểm trên $\omega_1$ sao cho $WX$ là đường kính của $\omega_1$. Tương tự, kí hiệu $\omega_2$ là đường tròn ngoại tiếp tam giác $CWM$ và gọi $Y$ là điểm trên $\omega_2$ sao cho $WY$ là đường kính của $\omega_2$. Chứng minh rằng các điểm $X, Y$ và $H$ thẳng hàng.*

Có nhiều lời giải cho bài toán này. Sau đây là phương án sử dụng phương pháp toạ độ để giải quyết bài toán đó.

**Lời giải.** Gọi $O$ là chân đường cao của tam giác $ABC$ kẻ từ $A$. Chọn hệ trục toạ độ $Oxy$ có điểm gốc là $O$; điểm $A$ thuộc tia $Oy$; điểm $C$ thuộc tia $Ox$ và điểm $B$ thuộc tia đối của tia $Ox$ (h. 1).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/439/figures/fig-09-hinh-1.svg' | relative_url }}" alt="Hình 1 — Bài toán 1 (IMO 2013)">
  <figcaption>Hình 1</figcaption>
</figure>

Giả sử $A(0; a)$, $B(b; 0)$, $C(c; 0)$, $W(m; 0)$ ($a > 0$, $c > 0$, $b < 0$, $b < m < c$). Ta có $\overrightarrow{AC} = (c; -a)$ là VTCP của $AC$. Suy ra $\vec{n} = (a; c)$ là VTPT của $AC$.

Do đó PT $AC: a(x - c) + cy = 0$, hay $AC: ax + cy - ac = 0$.

Vì $\overrightarrow{AC}$ là VTPT của đường thẳng $BM$ nên PT $BM: c(x - b) - ay = 0$ hay $BM: cx - ay - bc = 0$. Từ đó ta thấy

$$H\left(0; -\frac{bc}{a}\right) \quad \text{và} \quad M\left(\frac{a^2 c + b c^2}{a^2 + c^2};\; \frac{a c^2 - abc}{a^2 + c^2}\right).$$

Giả sử $Y(x_1; y_1)$, vì $WY$ là đường kính của $\omega_2$ nên $\widehat{WCY} = 90^\circ$ và $\widehat{YMW} = 90^\circ$. Suy ra $CY \perp WC$ và $MY \perp MW \Rightarrow x_1 = c$. Ta có

$$\overrightarrow{MY} = \left(\frac{c^3 - bc^2}{a^2 + c^2};\; \frac{y_1(a^2 + c^2) - ac^2 + abc}{a^2 + c^2}\right); \qquad \overrightarrow{MW} = \left(\frac{m(a^2 + c^2) - a^2 c - bc^2}{a^2 + c^2};\; \frac{abc - ac^2}{a^2 + c^2}\right).$$

Từ $\overrightarrow{MY} \cdot \overrightarrow{MW} = 0$, suy ra

$$(c^3 - bc^2)\big(m(a^2 + c^2) - a^2 c - bc^2\big) + (abc - ac^2)\big(y_1(a^2 + c^2) - ac^2 + abc\big) = 0.$$

Suy ra $y_1(a^2 + c^2)a(b - c) = (b - c)(mc - bc)(a^2 + c^2) \Rightarrow y_1 = \dfrac{mc - bc}{a}$. Vậy $Y\left(c; \dfrac{mc - bc}{a}\right)$.

Tương tự có $X\left(b; \dfrac{mb - bc}{a}\right)$. Suy ra

$$\overrightarrow{HY} = \left(c;\; \frac{mc}{a}\right),\quad \overrightarrow{HX} = \left(b;\; \frac{mb}{a}\right) \Rightarrow \overrightarrow{HY} = \frac{c}{b}\overrightarrow{HX}.$$

Nghĩa là các điểm $X, Y$ và $H$ thẳng hàng. $\blacksquare$

**Bài toán 2.** *Cho tam giác $ABC$ có ba góc nhọn và $AB < AC$. Gọi $M$ là trung điểm của cạnh $BC$. Gọi $E, F$ lần lượt là chân các đường cao của tam giác $ABC$ kẻ từ $B$ và $C$. Gọi $K$ là giao điểm của các đường thẳng $EF$ và $BC$. Chứng minh rằng $HK$ vuông góc với $AM$.*

**Lời giải.** Gọi $O$ là chân đường vuông góc hạ từ $A$ đến đường thẳng $BC$. Chọn hệ trục toạ độ $Oxy$ có điểm gốc là $O$ sao cho điểm $A$ thuộc tia $Oy$, điểm $C$ thuộc tia $Ox$ và điểm $B$ thuộc tia đối của tia $Ox$ (h. 2).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/439/figures/fig-09-hinh-2.svg' | relative_url }}" alt="Hình 2 — Bài toán 2">
  <figcaption>Hình 2</figcaption>
</figure>

Giả sử $A(0; a)$, $B(b; 0)$, $C(c; 0)$. Ta có $\overrightarrow{AC} = (c; -a)$ nên $\vec{n} = (a; c)$ là VTPT của đường thẳng $AC$. Suy ra $AC: a(x - c) + cy = 0$ nên $ax + cy - ac = 0$.

Ta có $\overrightarrow{AC} = (c; -a)$ là VTPT của đường thẳng $BE$. Khi đó $BE: c(x - b) - ay = 0 \Leftrightarrow cx - ay - bc = 0$.

Từ đó $E\left(\dfrac{a^2 c + bc^2}{a^2 + c^2};\; \dfrac{ac^2 - abc}{a^2 + c^2}\right)$. Tương tự $F\left(\dfrac{a^2 b + cb^2}{a^2 + b^2};\; \dfrac{ab^2 - abc}{a^2 + b^2}\right)$. Ta có $H\left(0; -\dfrac{bc}{a}\right)$ và

$$\overrightarrow{EF} = \left(\frac{(a^2 - bc)(a^2 + bc)(b - c)}{(a^2 + b^2)(a^2 + c^2)};\; \frac{a(a^2 + bc)(b - c)(b + c)}{(a^2 + b^2)(a^2 + c^2)}\right).$$

Suy ra $\overrightarrow{n_1} = (ab + ac;\; bc - a^2)$ là VTPT của $EF$. Từ đó phương trình $EF$ có dạng

$$EF:\; (ab + ac)\left(x - \frac{a^2 c + bc^2}{a^2 + c^2}\right) + (bc - a^2)\left(y - \frac{ac^2 - abc}{a^2 + c^2}\right) = 0,$$

hay

$$EF:\; (ab + ac)(a^2 + c^2)x + (bc - a^2)(a^2 + c^2)y - (ab + ac)(a^2 c + bc^2) - (ac^2 - abc)(bc - a^2) = 0.$$

Từ đó $K\left(\dfrac{2bc}{b + c};\; 0\right) \Rightarrow \overrightarrow{HK} = \left(\dfrac{2bc}{b + c};\; \dfrac{bc}{a}\right)$.

Mặt khác $\overrightarrow{AM} = \left(\dfrac{b + c}{2};\; -a\right)$, nên $\overrightarrow{HK} \cdot \overrightarrow{AM} = 0$. Vậy $HK \perp AM$. $\blacksquare$

**Bài toán 3.** *Cho tam giác $ABC$ cân tại $A$. Điểm $P$ di động trên cạnh $BC$ ($P$ khác $B$ và $C$). Đường thẳng đi qua $P$ song song với $AC$ cắt $AB$ tại $R$. Đường thẳng đi qua $P$ song song với $AB$ cắt $AC$ tại $Q$. Chứng minh rằng đường tròn ngoại tiếp tam giác $ARQ$ luôn đi qua một điểm cố định khác $A$.*

**Lời giải.** Gọi $O$ là chân đường vuông góc hạ từ $A$ đến đường thẳng $BC$. Chọn hệ trục toạ độ $Oxy$ có điểm gốc là $O$ sao cho điểm $A$ thuộc tia $Oy$, điểm $C$ thuộc tia $Ox$ và điểm $B$ thuộc tia đối của tia $Ox$ (h. 3).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/439/figures/fig-09-hinh-3.svg' | relative_url }}" alt="Hình 3 — Bài toán 3">
  <figcaption>Hình 3</figcaption>
</figure>

Giả sử $A(0; a)$, $C(c; 0)$, $B(b; 0)$, $P(p; 0)$ ($a > 0, c > 0, b < 0, b < p < c$). Khi đó $b = -c$.

Từ $\overrightarrow{AB} = (b; -a) \Rightarrow \overrightarrow{n_1} = (a; b)$ là VTPT của đường thẳng $AB$. Suy ra $AB: a(x - b) + by = 0$ hay $AB: ax + by = ab$.

Tương tự $\overrightarrow{n_2} = (a; c)$ là VTPT của đường thẳng $AC \Rightarrow \overrightarrow{n_2} = (a; c)$ là VTPT của đường thẳng $PR$. Suy ra $PR: a(x - p) + cy = 0 \Leftrightarrow ax + cy = ap$.

Từ đó $R\left(\dfrac{b(p - c)}{b - c};\; \dfrac{a(b - p)}{b - c}\right)$. Gọi $E$ là trung điểm của $AR$, ta có $E\left(\dfrac{b(p - c)}{2(b - c)};\; \dfrac{a(2b - p - c)}{2(b - c)}\right)$.

Gọi $d_1$ là đường trung trực của đoạn thẳng $AR$ và $d_2$ là đường trung trực của đoạn thẳng $AQ$. Khi đó phương trình của $d_1$ là

$$b\left(x - \frac{b(p - c)}{2(b - c)}\right) - a\left(y - \frac{a(2b - p - c)}{2(b - c)}\right) = 0 \Leftrightarrow bx - ay - \frac{p(a^2 + b^2)}{2(b - c)} + \frac{b^2 c + a^2(2b - c)}{2(b - c)} = 0.$$

Tương tự phương trình của $d_2$ là

$$cx - ay - \frac{p(a^2 + c^2)}{2(c - b)} + \frac{c^2 b + a^2(2c - b)}{2(c - b)} = 0.$$

Gọi $I$ là giao điểm của $d_1$ và $d_2$. Khi đó $I\left(\dfrac{p(a^2 + c^2)}{4c^2};\; \dfrac{3a}{4} - \dfrac{c^2}{4a}\right)$ và $I$ là tâm đường tròn ngoại tiếp tam giác $ARQ$. Suy ra $I$ thuộc đường thẳng $d$ cố định có PT $y = \dfrac{3a}{4} - \dfrac{c^2}{4a}$.

Hiển nhiên $A \notin d$. Gọi $K$ là điểm đối xứng với điểm $A$ qua đường thẳng $d$. Khi đó điểm $K$ thuộc đường tròn ngoại tiếp tam giác $ARQ$ và $K$ là điểm cố định ($K \in Oy$). Mặt khác $K \ne A$ (vì $A \notin d$). Vậy đường tròn ngoại tiếp tam giác $ARQ$ luôn đi qua một điểm cố định khác $A$. $\blacksquare$

## Bài tập

1. *(VMO – 2008)* Cho tam giác $ABC$. Gọi $D$ là trung điểm của cạnh $BC$. Cho đường thẳng $d$ vuông góc với $AD$. Xét điểm $M$ nằm trên $d$. Gọi $E, F$ lần lượt là trung điểm của $MB$ và $MC$. Đường thẳng đi qua $E$ và vuông góc với $d$ cắt đường thẳng $AB$ tại $P$. Đường thẳng đi qua $F$ và vuông góc với $d$ cắt đường thẳng $AC$ tại $Q$. Chứng minh rằng đường thẳng đi qua $M$ và vuông góc với đường thẳng $PQ$ luôn đi qua một điểm cố định khi điểm $M$ di động trên đường thẳng $d$.
2. Cho hình vuông $ABCD$. Gọi $E$ là giao điểm của $AC$ và $BD$. Một đường thẳng đi qua $A$ cắt cạnh $BC$ tại $M$ ($M$ khác $B$ và $C$) và cắt đường thẳng $CD$ tại $N$. Gọi $K$ là giao điểm của $EM$ và $BN$. Chứng minh rằng $CK$ vuông góc với $BN$.
3. Cho hình vuông $ABCD$. Gọi $E$ là trung điểm của cạnh $BC$. Điểm $M$ di động trên cạnh $AB$. Gọi $N, P$ lần lượt là giao điểm của $MD, MC$ với $AE$. Gọi $H$ là giao điểm của $NC$ và $DP$. Chứng minh rằng điểm $H$ luôn nằm trên một đường thẳng cố định.
4. Cho tam giác $ABC$ có ba góc nhọn. Điểm $M$ di động trên đường thẳng $BC$ ($M$ khác $B$ và $C$). Đường trung trực của đoạn thẳng $MB$ cắt đường thẳng $AB$ tại $E$. Đường trung trực của đoạn thẳng $MC$ cắt đường thẳng $AC$ tại $F$. Chứng minh rằng đường thẳng đi qua $M$ vuông góc với đường thẳng $EF$ luôn đi qua một điểm cố định.
