---
layout: thtt_article
title: "Một số tính chất đặc biệt của tam giác đều"
slug: "05-mot-so-tinh-chat-dac-biet-cua-tam-giac-deu"
section: "Tìm hiểu sâu thêm Toán học sơ cấp"
author: "Trần Quang Hùng (SV K49A1T ĐHKHTN, ĐHQG Hà Nội)"
issue: 374
month: "08"
year: 2008
magazine_pages: "11–13, 30"
pages: "11–13, 30"
lang: vi
permalink: /thtt/374/05-mot-so-tinh-chat-dac-biet-cua-tam-giac-deu/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/374/photos/banner-toan-hoc-so-cap.webp' | relative_url }}" alt="Chuyên mục Tìm hiểu sâu thêm Toán học sơ cấp">
</figure>

Trong bài báo này chúng ta sẽ phát biểu và chứng minh một số tính chất đẹp của tam giác đều dựa trên một đẳng thức cơ bản của vectơ và sau đó sẽ mở rộng tương tự cho đa giác đều.

### Bài toán 1 (Bài toán cơ bản)

*Cho $O$ là tâm tam giác đều $ABC$ và $M$ là điểm bất kì trên mặt phẳng. Gọi $M_a, M_b, M_c$ lần lượt là hình chiếu của $M$ trên các đường thẳng $BC, CA, AB$. Chứng minh rằng*

$$\overrightarrow{MM_a} + \overrightarrow{MM_b} + \overrightarrow{MM_c} = \frac{3}{2}\overrightarrow{MO}. \qquad (*)$$

**Lời giải.**

**Cách 1.** Chúng ta sẽ dùng các khái niệm diện tích đại số và độ dài đại số. Kí hiệu diện tích đại số các tam giác $MBC, MCA, MAB, ABC$ tương ứng là $[S_a], [S_b], [S_c], [S]$ và $AA', BB', CC'$ là các đường cao của $ABC$ (Hình 1).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/374/figures/05-hinh-1.svg' | relative_url }}" alt="Hình 1 — Hình chiếu của M trên các cạnh tam giác đều ABC">
  <figcaption>Hình 1</figcaption>
</figure>

Khi đó $\dfrac{[S_a]}{[S]} = \dfrac{\overline{MM_a}}{\overline{AA'}}$. Vì vậy $\overrightarrow{MM_a} = \dfrac{\overline{MM_a}}{\overline{AA'}}\overrightarrow{AA'} = \dfrac{3[S_a]}{2[S]}\overrightarrow{AO}$.

Tương tự $\overrightarrow{MM_b} = \dfrac{3[S_b]}{2[S]}\overrightarrow{BO}$, $\overrightarrow{MM_c} = \dfrac{3[S_c]}{2[S]}\overrightarrow{CO}$.

Kí hiệu $\overrightarrow{MM_a} + \overrightarrow{MM_b} + \overrightarrow{MM_c} = \sum \overrightarrow{MM_a}$. Tương tự với các tổng của những số hạng được lấy hoán vị vòng quanh. Lúc đó sử dụng các hệ thức cơ bản về diện tích đại số: $[S_a]\overrightarrow{MA} + [S_b]\overrightarrow{MB} + [S_c]\overrightarrow{MC} = \vec{0}$, $[S_a] + [S_b] + [S_c] = [S]$, ta có

$$\sum \overrightarrow{MM_a} = \sum \frac{3[S_a]}{2[S]}\overrightarrow{AO} = \frac{3}{2[S]}\left(\sum [S_a]\left(\overrightarrow{AM} + \overrightarrow{MO}\right)\right)$$

$$= \frac{3}{2[S]}\left(\sum [S_a]\overrightarrow{AM}\right) + \frac{3}{2[S]}\left(\sum [S_a]\overrightarrow{MO}\right) = \frac{3}{2}\overrightarrow{MO}. \quad \square$$

**Cách 2.** Ta sẽ đưa ra lời giải bằng công cụ số phức. Chọn hệ tọa độ phức sao cho $A(a), B(b), C(c)$, với các tọa độ $a, b, c$ là ba nghiệm của PT $x^3 = 1$ (Hình 2).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/374/figures/05-hinh-2.svg' | relative_url }}" alt="Hình 2 — Biểu diễn tam giác đều ABC trên đường tròn đơn vị phức">
  <figcaption>Hình 2</figcaption>
</figure>

Chúng ta đều biết công thức tìm tọa độ hình chiếu $S(s)$ của điểm $M(m)$ tới đường thẳng qua $A(a), B(b)$ trên đường tròn đơn vị là $s = \dfrac{1}{2}(a + b + m - ab\bar{m})$.

Sử dụng công thức đó, ta thấy nếu $M_a(m_a), M_b(m_b), M_c(m_c)$ theo thứ tự là các hình chiếu của $M(m)$ tới các đường thẳng $BC, CA, AB$ tương ứng thì

$$m_a = \frac{1}{2}(b + c + m - bc\bar{m}); \quad m_b = \frac{1}{2}(c + a + m - ca\bar{m}); \quad m_c = \frac{1}{2}(a + b + m - ab\bar{m}).$$

Như vậy

$$\sum \overrightarrow{MM_a} = \sum (m_a - m) = \left(\sum m_a\right) - 3m = a + b + c - \frac{1}{2}\bar{m}(ab + bc + ca) - \frac{3}{2}m.$$

Dễ thấy $a + b + c = 0$ và $ab + bc + ca = 0$, vì $a, b, c$ là các nghiệm của phương trình $x^3 = 1$. Do đó $\overrightarrow{MM_a} + \overrightarrow{MM_b} + \overrightarrow{MM_c} = -\dfrac{3}{2}m = \dfrac{3}{2}\overrightarrow{MO}$. $\square$

**Nhận xét.** *Nếu lấy $A', B', C'$ theo thứ tự là các điểm đối xứng của $M$ qua các đường thẳng $BC, CA, AB$ ta thấy hai tam giác $ABC$ và $A'B'C'$ có cùng trọng tâm.*

Với lời giải bằng số phức ta có thể mở rộng bài toán tương tự cho đa giác đều $n$ cạnh như sau:

**Mệnh đề 1.** *Cho $O$ là tâm của đa giác đều $A_1 A_2 \dots A_n$ và $M$ là điểm bất kì trên mặt phẳng. Gọi $M_i$ lần lượt là các hình chiếu của $M$ trên đường thẳng $A_i A_{i+1}$ ($i = 1, 2, \dots, n$; $A_{n+1} \equiv A_1$). Khi đó ta có hệ thức*

$$\overrightarrow{MM_1} + \overrightarrow{MM_2} + \dots + \overrightarrow{MM_n} = \frac{n}{2}\overrightarrow{MO}.$$

**Mệnh đề 2.** *Nếu gọi $A'_i$ là điểm đối xứng của $M$ qua các đường thẳng $A_i A_{i+1}$ ($i = 1, 2, \dots, n$; $A_{n+1} \equiv A_1$) thì trọng tâm của hai đa giác $A'_1 A'_2 \dots A'_n$ và $A_1 A_2 \dots A_n$ trùng nhau.*

Bây giờ ta sẽ chỉ ra một vài ứng dụng đẹp từ hệ thức $(*)$.

### Bài toán 2

*Cho tam giác đều $ABC$ và $M, N$ là hai điểm bất kì trên mặt phẳng. Gọi $M_a, N_a$ theo thứ tự là hình chiếu của $M, N$ trên đường thẳng $BC$. Các điểm $M_b, N_b, M_c, N_c$ được xác định một cách tương tự. Chứng minh rằng*

$$\overrightarrow{M_a N_a} + \overrightarrow{M_b N_b} + \overrightarrow{M_c N_c} = \frac{3}{2}\overrightarrow{MN}.$$

**Lời giải** (Hình 3).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/374/figures/05-hinh-3.svg' | relative_url }}" alt="Hình 3 — Hình chiếu của hai điểm M và N trên các cạnh tam giác đều ABC">
  <figcaption>Hình 3</figcaption>
</figure>

Từ hệ thức $(*)$ ta có

$$\overrightarrow{MM_a} + \overrightarrow{MM_b} + \overrightarrow{MM_c} = \frac{3}{2}\overrightarrow{MO}; \qquad \overrightarrow{NN_a} + \overrightarrow{NN_b} + \overrightarrow{NN_c} = \frac{3}{2}\overrightarrow{NO}.$$

Từ đó

$$\sum \overrightarrow{M_a N_a} = \sum \left(\overrightarrow{M_a M} + \overrightarrow{MN} + \overrightarrow{NN_a}\right) = \sum \overrightarrow{M_a M} + 3\overrightarrow{MN} + \sum \overrightarrow{NN_a}$$

$$= -\frac{3}{2}\overrightarrow{MO} + 3\overrightarrow{MN} + \frac{3}{2}\overrightarrow{NO} = \frac{3}{2}\overrightarrow{MN}. \quad \square$$

Hoàn toàn tương tự ta có thể mở rộng kết quả trên cho đa giác đều $n$ cạnh.

### Bài toán 3

*Cho đa giác đều $A_1 A_2 \dots A_n$ và $M, N$ là hai điểm bất kì trên mặt phẳng. Gọi $M_i, N_i$ theo thứ tự là hình chiếu của $M, N$ trên đường thẳng $A_i A_{i+1}$ ($i = 1, 2, \dots, n$; $A_{n+1} \equiv A_1$). Khi đó ta có hệ thức*

$$\overrightarrow{M_1 N_1} + \overrightarrow{M_2 N_2} + \dots + \overrightarrow{M_n N_n} = \frac{n}{2}\overrightarrow{MN}.$$

### Bài toán 4

*Gọi $O$ là tâm tam giác đều $ABC$ có bán kính đường tròn ngoại tiếp $R$ và $M$ là điểm bất kì trên mặt phẳng. Gọi $M_a, M_b, M_c$ theo thứ tự là hình chiếu của $M$ trên các đường thẳng $BC, CA, AB$ tương ứng. Chứng minh hệ thức*

$$MM_a^2 + MM_b^2 + MM_c^2 = \frac{3}{2}MO^2 + \frac{3}{4}R^2.$$

**Lời giải.** Gọi $A', B', C'$ theo thứ tự là trung điểm của $BC, CA, AB$, ta có

$$MM_a^2 + MM_b^2 + MM_c^2 = \sum \left(\overrightarrow{MO} + \overrightarrow{OA'} + \overrightarrow{A'M_a}\right)^2$$

$$= \sum \left(MO^2 + OA'^2 + A'M_a^2 + 2\overrightarrow{MO}\cdot\overrightarrow{OA'} + 2\overrightarrow{OA'}\cdot\overrightarrow{A'M_a} + 2\overrightarrow{A'M_a}\cdot\overrightarrow{MO}\right)$$

$$= 3MO^2 + \frac{3}{4}R^2 + \sum A'M_a^2 + 2\overrightarrow{MO}\cdot\left(\sum \overrightarrow{OA'}\right) + 2\sum \overrightarrow{OA'}\cdot\overrightarrow{A'M_a} + 2\sum \overrightarrow{A'M_a}\cdot\overrightarrow{MO}. \qquad (1)$$

Ở đây $\sum \overrightarrow{OA'} = \vec{0}$ và $A', M_a$ theo thứ tự là các hình chiếu của các điểm $O, M$ trên $BC$. Vì vậy $\overrightarrow{A'M_a}\cdot\overrightarrow{MO} = -A'M_a^2$ và $\overrightarrow{OA'} \perp \overrightarrow{A'M_a}$ suy ra $\overrightarrow{OA'}\cdot\overrightarrow{A'M_a} = 0$. Tương tự với các đỉnh $B, C$ chúng ta sẽ nhận được từ $(1)$:

$$MM_a^2 + MM_b^2 + MM_c^2 = 3MO^2 + \frac{3}{4}R^2 + \left(\sum \overrightarrow{A'M_a}\right)\cdot\overrightarrow{MO} = 3MO^2 + \frac{3}{4}R^2 - \frac{3}{2}MO^2 = \frac{3}{2}MO^2 + \frac{3}{4}R^2.$$

Ở đây chú ý rằng $A', B', C'$ là các hình chiếu của $O$ tới các đường thẳng tương ứng $BC, CA, AB$. Từ đó theo Bài toán 2 ta có $\sum \overrightarrow{A'M_a} = -\dfrac{3}{2}\overrightarrow{MO}$. $\square$

Chúng ta có ba kết quả đẹp từ bài toán này.

**Mệnh đề 3.** *Với giả thiết Bài toán 4, khi $M$ thuộc đường tròn tâm $O$ bán kính $r$ tùy ý thì ta có hệ thức*

$$MM_a^2 + MM_b^2 + MM_c^2 = \frac{3}{2}r^2 + \frac{3}{4}R^2.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/374/figures/05-hinh-4.svg' | relative_url }}" alt="Hình 4 — Điểm M thuộc đường tròn tâm O bán kính r">
  <figcaption>Hình 4</figcaption>
</figure>

**Mệnh đề 4.** *Với giả thiết Bài toán 4, quỹ tích các điểm $M$ sao cho $MM_a^2 + MM_b^2 + MM_c^2 = k$ (với $k \ge \dfrac{3}{4}R^2$) là một đường tròn tâm $O$ bán kính bằng $\sqrt{\dfrac{2}{3}\left(k - \dfrac{3}{4}R^2\right)}$.*

**Mệnh đề 5.** *Với giả thiết Bài toán 4, ta có bất đẳng thức $MM_a^2 + MM_b^2 + MM_c^2 \ge \dfrac{3}{4}R^2$ với mọi điểm $M$ trên mặt phẳng. Đẳng thức xảy ra khi và chỉ khi $M \equiv O$.*

Bằng cách chứng minh tương tự Bài toán 4 ta sẽ có bài toán tổng quát đối với đa giác đều.

### Bài toán 5

*Gọi $O$ là tâm đa giác đều $A_1 A_2 \dots A_n$ với bán kính đường tròn ngoại tiếp $R$ và $M$ là điểm bất kì trên mặt phẳng. Gọi $M_i$ là hình chiếu của $M$ trên đường thẳng $A_i A_{i+1}$ ($i = 1, 2, \dots, n$; $A_{n+1} \equiv A_1$), chứng minh rằng*

$$MM_1^2 + MM_2^2 + \dots + MM_n^2 = \frac{n}{2}MO^2 + n\left(\cos^2\frac{\pi}{n}\right)R^2.$$

**Mệnh đề 6.** *Khi $M$ thuộc đường tròn tâm $O$ bán kính $r$ tùy ý thì*

$$MM_1^2 + MM_2^2 + \dots + MM_n^2 = \frac{n}{2}r^2 + n\left(\cos^2\frac{\pi}{n}\right)R^2.$$

**Mệnh đề 7.** *Với giả thiết Bài toán 5, quỹ tích các điểm $M$ trên mặt phẳng sao cho $MM_1^2 + MM_2^2 + \dots + MM_n^2 = k$ (với $k \ge n\left(\cos^2\dfrac{\pi}{n}\right)R^2$) là một đường tròn tâm $O$ bán kính bằng $\sqrt{\dfrac{2}{n}\left(k - n\left(\cos^2\dfrac{\pi}{n}\right)R^2\right)}$.*

**Mệnh đề 8.** *Với giả thiết Bài toán 5, ta có bất đẳng thức*

$$MM_1^2 + MM_2^2 + \dots + MM_n^2 \ge n\left(\cos^2\frac{\pi}{n}\right)R^2,$$

*với mọi điểm $M$ trên mặt phẳng. Đẳng thức xảy ra khi và chỉ khi $M \equiv O$.*

### Bài toán 6

*Cho tam giác đều $ABC$ với $M, N$ là hai điểm bất kì trên mặt phẳng. Gọi $M_a, N_a$ theo thứ tự là hình chiếu của $M, N$ trên đường thẳng $BC$. Các điểm $M_b, N_b, M_c, N_c$ được xác định cách tương tự. Chứng minh hệ thức*

$$M_a N_a^2 + M_b N_b^2 + M_c N_c^2 = \frac{3}{2}MN^2.$$

**Lời giải.** Vì $M_a, N_a$ là các hình chiếu của $M, N$ trên đường thẳng $BC$, nên theo định lí hình chiếu $\overrightarrow{M_a N_a}\cdot\overrightarrow{MN} = M_a N_a^2$. Do đó

$$\sum M_a N_a^2 = \sum \overrightarrow{MN}\cdot\overrightarrow{M_a N_a} = \overrightarrow{MN}\cdot\left(\sum \overrightarrow{M_a N_a}\right) = \overrightarrow{MN}\cdot\frac{3}{2}\overrightarrow{MN} = \frac{3}{2}MN^2. \quad \square$$

Lời giải Bài toán 6 tuy đơn giản song chúng ta có thể nhận được một kết quả đẹp sau đây:

Cho $N \equiv O$ (Hình 5, Hình 6) và gọi $A', B', C'$ theo thứ tự là hình chiếu của $O$ tới $BC, CA, AB$ (đây cũng là các chân đường cao của tam giác $ABC$). Từ kết quả trên ta có $\sum M_a A'^2 = \dfrac{3}{2}MO^2$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/374/figures/05-hinh-5.svg' | relative_url }}" alt="Hình 5 — Trường hợp điểm M nằm trong tam giác đều ABC">
  <figcaption>Hình 5</figcaption>
</figure>

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/374/figures/05-hinh-6.svg' | relative_url }}" alt="Hình 6 — Trường hợp điểm M nằm ngoài tam giác đều ABC">
  <figcaption>Hình 6</figcaption>
</figure>

Từ định lí Pythagore ta thấy $M_a A'^2 = OM_a^2 - OA'^2$ và tương tự cho các đỉnh $B, C$. Ta có

$$\sum (OM_a^2 - OA'^2) = \frac{3}{2}MO^2 \Leftrightarrow OM_a^2 + OM_b^2 + OM_c^2 = \frac{3}{2}MO^2 + 3\left(\frac{R}{2}\right)^2 = \frac{3}{2}MO^2 + \frac{3}{4}R^2.$$

Kết hợp với Bài toán 4 ta thu được:

**Mệnh đề 9.** $MM_a^2 + MM_b^2 + MM_c^2 = OM_a^2 + OM_b^2 + OM_c^2$.

Từ Bài toán 6 ta lại nhận được một bài toán tương tự và kết quả tương tự cho đa giác đều:

### Bài toán 7

*Cho đa giác đều $A_1 A_2 \dots A_n$ và $M, N$ là hai điểm bất kì trên mặt phẳng. Gọi $M_i, N_i$ là hình chiếu của $M, N$ trên đường thẳng $A_i A_{i+1}$ ($i = 1, 2, \dots, n$; $A_{n+1} \equiv A_1$). Khi đó*

$$M_1 N_1^2 + M_2 N_2^2 + \dots + M_n N_n^2 = \frac{n}{2}MN^2.$$

**Mệnh đề 10.** $MM_1^2 + MM_2^2 + \dots + MM_n^2 = OM_1^2 + OM_2^2 + \dots + OM_n^2$, *với $O$ là tâm đa giác đều $A_1 A_2 \dots A_n$.*

Rất mong bạn đọc tìm kiếm thêm các kết quả khác trong tam giác đều và đa giác đều $n$-cạnh. Chúc các bạn thành công!
