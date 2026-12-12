---
layout: thtt_article
title: "Một số bài toán liên quan đến việc tìm diện tích hình phẳng"
slug: "05-mot-so-bai-toan-lien-quan-den-viec-tim-dien-tich-hinh-phang"
section: "Chuẩn bị thi vào đại học"
author: "Nguyễn Trường Sơn (GV THPT chuyên Lương Văn Tụy, Ninh Bình)"
issue: 437
month: "11"
year: 2013
magazine_pages: "5–7, tiếp 27"
pages: "5–7, tiếp 27"
lang: vi
permalink: /thtt/437/05-mot-so-bai-toan-lien-quan-den-viec-tim-dien-tich-hinh-phang/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/437/photos/header-chuan-bi-thi-dai-hoc.webp' | relative_url }}" alt="Chuẩn bị cho kì thi tốt nghiệp THPT và thi vào Đại học">
</figure>

Ứng dụng tích phân để tính diện tích hình phẳng được giới hạn bởi các đường là chuyên đề không thể thiếu của các sĩ tử trên con đường ôn luyện thi vào Đại học và Cao đẳng, bài viết này hi vọng giúp các em một phần trên con đường đó.

## I. Tính diện tích hình phẳng giới hạn bởi đồ thị $(C)$ và trục hoành

**Thí dụ 1.** *Cho hàm số $y = \dfrac{1}{3}x^3 + mx^2 - 2x - 2m - \dfrac{1}{3}$ có đồ thị $(C)$. Tìm $m \in \left(0;\, \dfrac{5}{6}\right)$ sao cho hình phẳng giới hạn bởi đồ thị $(C)$, và các đường thẳng $x = 0, x = 2, y = 0$ có diện tích bằng $4$.*

**Phân tích.** Để làm được dạng toán này, các bạn cần nắm được công thức tính diện tích hình phẳng giới hạn bởi đồ thị hàm số $y = f(x)$, trục hoành, hai đường thẳng $x = a, x = b$ ($a < b$):

$$S = \int_a^b |f(x)|\,\mathrm{d}x.$$

*Chú ý.* Nếu hàm số $f(x)$ không đổi dấu trên $[a; b]$ thì $\displaystyle\int_a^b |f(x)|\,\mathrm{d}x = \left|\int_a^b f(x)\,\mathrm{d}x\right|$.

**Lời giải.** Xét hàm số $y = \dfrac{1}{3}x^3 + mx^2 - 2x - 2m - \dfrac{1}{3}$ trên $[0; 2]$. Ta có $y' = x^2 + 2mx - 2$,

$$y' = 0 \Leftrightarrow \left[\begin{aligned} x &= -m - \sqrt{m^2 + 2} \\ x &= -m + \sqrt{m^2 + 2}. \end{aligned}\right.$$

Do $m \in \left(0;\, \dfrac{5}{6}\right)$ nên $-m - \sqrt{m^2 + 2} < 0$, $0 < -m + \sqrt{m^2 + 2} < 2$ và $y(0) = -2m - \dfrac{1}{3} < 0$, $y(2) = 2m - \dfrac{5}{3} < 0$.

Ta có bảng biến thiên trong $[0; 2]$:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/437/figures/fig-05-bbt-1.svg' | relative_url }}" alt="Bảng biến thiên Thí dụ 1">
</figure>

Dựa vào bảng biến thiên suy ra $y < 0,\; \forall x \in (0; 2)$.

Gọi $S$ là diện tích hình phẳng cần tìm. Ta có

$$S = 4 \Leftrightarrow \int_0^2 \left|\frac{1}{3}x^3 + mx^2 - 2x - 2m - \frac{1}{3}\right|\mathrm{d}x = 4$$

$$\Leftrightarrow -\int_0^2 \left(\frac{1}{3}x^3 + mx^2 - 2x - 2m - \frac{1}{3}\right)\mathrm{d}x = 4 \Leftrightarrow \frac{4m + 10}{3} = 4 \Leftrightarrow m = \frac{1}{2}. \quad \blacksquare$$

**Thí dụ 2.** *Tìm $m$ để đồ thị hàm số $(C)\; y = x^4 - 2mx^2 + m + 2$ cắt trục hoành tại bốn điểm phân biệt và diện tích hình phẳng nằm trên trục hoành giới hạn bởi $(C)$ và trục hoành bằng diện tích hình phẳng phía dưới trục hoành giới hạn bởi $(C)$ và trục hoành.*

**Lời giải.** Xét hàm số $y = x^4 - 2mx^2 + m + 2$, với $x \in \mathbb{R}$. Ta có $y' = 4x^3 - 4mx$,

$$y' = 0 \Leftrightarrow 4x^3 - 4mx = 0 \Leftrightarrow \left[\begin{aligned} x &= 0 \\ x^2 &= m. \end{aligned}\right.$$

- Nếu $m \le 0$, PT $y = 0$ nếu có nghiệm sẽ có tối đa hai nghiệm. Do đó $m \le 0$ không thỏa mãn yêu cầu bài toán.
- Nếu $m > 0$ ta có $y' = 0 \Leftrightarrow \left[\begin{aligned} x &= 0 \\ x &= \pm\sqrt{m}. \end{aligned}\right.$

Ta có bảng biến thiên:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/437/figures/fig-05-bbt-2.svg' | relative_url }}" alt="Bảng biến thiên Thí dụ 2">
</figure>

Dựa vào bảng biến thiên ta thấy PT $y = 0$ có bốn nghiệm phân biệt khi và chỉ khi

$$y(\sqrt{m})\cdot y(0) < 0 \Leftrightarrow (m + 2)(-m^2 + m + 2) < 0 \Leftrightarrow m > 2 \quad (\text{do } m > 0).$$

Do $y$ là hàm chẵn nên PT $y = 0$ có bốn nghiệm lần lượt là $-b;\, -a;\, a;\, b$ ($0 < a < b$).

Theo yêu cầu bài toán ta có

$$\int_0^a |x^4 - 2mx^2 + m + 2|\,\mathrm{d}x = \int_a^b |x^4 - 2mx^2 + m + 2|\,\mathrm{d}x \Leftrightarrow \int_0^b (x^4 - 2mx^2 + m + 2)\,\mathrm{d}x = 0$$

$$\Leftrightarrow \frac{b^5}{5} - \frac{2mb^3}{3} + (m + 2)b = 0 \Leftrightarrow b^4 = \frac{10mb^2}{3} - 5(m + 2) \quad (\text{vì } b \neq 0).$$

Do $b$ là nghiệm của PT $y = 0$, nên

$$b^4 - 2mb^2 + m + 2 = 0 \tag{1}$$

$$\Rightarrow \frac{10mb^2}{3} - 5(m + 2) - 2mb^2 + m + 2 = 0 \Leftrightarrow b^2 = \frac{3(m + 2)}{m}.$$

Từ PT (1) ta có

$$\frac{9(m + 2)^2}{m^2} - 6(m + 2) + m + 2 = 0 \Leftrightarrow m = 3.$$

Vậy $m = 3$ thỏa mãn yêu cầu bài toán. $\blacksquare$

## II. Tính diện tích hình phẳng giới hạn bởi hai đồ thị hàm số $(C)$ và $(C')$

Cho hàm số $y = f(x)$ có đồ thị $(C)$, hàm số $y = g(x)$ có đồ thị $(C')$. Diện tích hình phẳng giới hạn bởi hai đồ thị $(C), (C')$ và hai đường thẳng $x = a, x = b$ ($a < b$) là

$$S = \int_a^b |f(x) - g(x)|\,\mathrm{d}x.$$

**Thí dụ 3.** *Tìm các giá trị của tham số $m$, sao cho đồ thị hàm số $y = x^3 - 3x^2 + 4$ $(C)$ và đường thẳng $d$ đi qua điểm $A(-1; 0)$ với hệ số góc $m$ giới hạn hai hình phẳng có cùng diện tích.*

**Lời giải.** PT của đường thẳng $d$ là $y = m(x + 1)$. Hoành độ giao điểm của đồ thị $(C)$ và đường thẳng $d$ là nghiệm của PT

$$x^3 - 3x^2 + 4 = m(x + 1) \tag{1}$$

$$\Leftrightarrow (x + 1)(x^2 - 4x + 4 - m) = 0 \Leftrightarrow \left[\begin{aligned} x &= -1 \\ x^2 - 4x + 4 - m &= 0. \end{aligned}\right. \tag{2}$$

Theo yêu cầu bài toán PT (2) có hai nghiệm phân biệt khác $-1$. Suy ra $\begin{cases} \Delta' = m > 0 \\ m \neq 9. \end{cases}$ Lúc này PT (1) có các nghiệm $x = -1$ và $x = 2 \pm \sqrt{m}$.

Gọi $S$ và $S'$ lần lượt là diện tích các hình phẳng nhận được theo thứ tự từ trái sang phải. Đồ thị hàm số $(C)$ nhận điểm $I(1; 2)$ làm tâm đối xứng.

**Trường hợp 1.** Đường thẳng $d$ đi qua tâm đối xứng $I$. Suy ra $m = 1$. Khi đó

$$S = \int_{-1}^1 |x^3 - 3x^2 + 4 - (x + 1)|\,\mathrm{d}x = 4, \qquad S' = \int_1^3 |x^3 - 3x^2 - x + 3|\,\mathrm{d}x = 4,$$

nên $S = S'$.

**Trường hợp 2.** Đường thẳng $d$ không đi qua tâm đối xứng $I$.

- Nếu $0 < m < 1$ thì $-1 < 1 < 2 - \sqrt{m} < 2 + \sqrt{m}$. Khi đó $S' < 4 < S$.
- Nếu $1 < m < 9$ thì $-1 < 2 - \sqrt{m} < 1 < 2 + \sqrt{m}$. Khi đó $S < 4 < S'$.
- Nếu $m > 9$ thì $2 - \sqrt{m} < -1 < 2 + \sqrt{m}$. Khi đó

$$S = \int_{2-\sqrt{m}}^{-1} (x^3 - 3x^2 + 4 - m(x + 1))\,\mathrm{d}x, \qquad S' = -\int_{-1}^{2+\sqrt{m}} (x^3 - 3x^2 + 4 - m(x + 1))\,\mathrm{d}x.$$

Suy ra

$$S - S' = \int_{2-\sqrt{m}}^{2+\sqrt{m}} (x^3 - 3x^2 + 4 - m(x + 1))\,\mathrm{d}x = -4m\sqrt{m} < 0.$$

Qua các trường hợp trên ta thấy $m = 1$. $\blacksquare$

**Thí dụ 4.** *Tìm các giá trị của tham số $m$ dương để diện tích hình phẳng giới hạn bởi hai đồ thị của hai hàm số $y = \dfrac{1}{m^4 + 1}(x^2 + 2mx + 3m^2)$ và $y = \dfrac{1}{m^4 + 1}(m^2 - mx)$ đạt giá trị lớn nhất.*

**Lời giải.** Hoành độ giao điểm của hai đồ thị là nghiệm của PT

$$\frac{1}{m^4 + 1}(x^2 + 2mx + 3m^2) = \frac{1}{m^4 + 1}(m^2 - mx) \Leftrightarrow x^2 + 3mx + 2m^2 = 0 \Leftrightarrow \left[\begin{aligned} x &= -m \\ x &= -2m. \end{aligned}\right.$$

Gọi $S(m)$ là diện tích hình phẳng cần tìm. Ta có

$$S(m) = \frac{1}{m^4 + 1}\int_{-2m}^{-m} (x^2 + 3mx + 2m^2)\,\mathrm{d}x = \frac{m^3}{6(1 + m^4)} \quad (\text{do } m > 0);$$

$$S'(m) = \frac{m^2(3 - m^4)}{6(1 + m^4)^2}; \qquad S'(m) = 0 \Leftrightarrow m = \sqrt[4]{3}.$$

Ta có bảng biến thiên:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/437/figures/fig-05-bbt-3.svg' | relative_url }}" alt="Bảng biến thiên Thí dụ 4">
</figure>

Vậy $S(m)$ đạt giá trị lớn nhất tại $m = \sqrt[4]{3}$. $\blacksquare$

**Thí dụ 5.** *Gọi $S$ là diện tích hình phẳng giới hạn bởi hai đồ thị hàm số $(C_1): y = \dfrac{2}{3}x^3 - 3mx^2 - 2m^3$ và $(C_2): y = -\dfrac{x^3}{3} + mx^2 - 5m^2x$ với $m$ là tham số dương.*
*a) Tìm $m$ biết rằng $S = \dfrac{1}{12}$.*
*b) Tìm giá trị lớn nhất và giá trị nhỏ nhất của $S$, biết rằng $m \in [1; 3]$.*

**Lời giải.** Hoành độ giao điểm của hai đồ thị là nghiệm của PT

$$\frac{2}{3}x^3 - 3mx^2 - 2m^3 = -\frac{x^3}{3} + mx^2 - 5m^2x \Leftrightarrow x^3 - 4mx^2 + 5m^2x - 2m^3 = 0 \Leftrightarrow \left[\begin{aligned} x &= m \\ x &= 2m. \end{aligned}\right.$$

Ta có

$$S = -\int_m^{2m} (x^3 - 4mx^2 + 5m^2x - 2m^3)\,\mathrm{d}x = \frac{m^4}{12}.$$

a) Theo yêu cầu bài toán có $\dfrac{m^4}{12} = \dfrac{1}{12} \Leftrightarrow m = 1$ (do $m > 0$).

b) Ta có $1 \le m \le 3 \Rightarrow \dfrac{1}{12} \le \dfrac{m^4}{12} \le \dfrac{27}{4}$. Vậy $S_{\max} = \dfrac{27}{4}$ khi $m = 3$, $S_{\min} = \dfrac{1}{12}$ khi $m = 1$. $\blacksquare$

## BÀI TẬP

**1.** Cho parabol $(P): y = 3x^2$ và đường thẳng $d$ đi qua $M(1; 5)$ có hệ số góc $m$. Tìm $m$ để hình phẳng giới hạn bởi $(P)$ và $d$ có diện tích nhỏ nhất.

**2.** Tìm $m$ để đồ thị hàm số $(C_m)\; y = x^2(m - 1 - x^2) + 2$ có ba điểm cực trị. Khi đó gọi $d$ là tiếp tuyến của $(C_m)$ tại điểm cực tiểu. Tìm $m$ để diện tích hình phẳng giới hạn bởi $(C_m)$ và $d$ bằng $\dfrac{4}{15}$.

**3.** Tìm các giá trị của tham số $m$, sao cho đồ thị hàm số $y = x^3 - 3x + 2$ và đường thẳng $d: y = m(x + 2)$ tạo thành hai hình phẳng có cùng diện tích.

**4.** Cho parabol $(P): y = -x^2 + 2x$ có đỉnh $S$ và $A$ là giao điểm khác $O$ của $(P)$ và trục hoành. $M$ là điểm di động trên $SA$, tiếp tuyến của $(P)$ tại $M$ cắt $Ox, Oy$ thứ tự tại $E, F$. Tìm giá trị nhỏ nhất của tổng diện tích hai tam giác cong $MOE$ và $MAF$.

**5.** Tìm tất cả các tham số $m$ dương để diện tích hình phẳng giới hạn bởi hai đồ thị của hai hàm số $y = \dfrac{1}{m^4 + 1}(4x^2 + 3m^2)$ và $y = \dfrac{1}{m^4 + 1}(m^2 - 6mx)$ đạt giá trị lớn nhất.

**6.** Xác định tham số $a$ dương sao cho diện tích hình phẳng giới hạn bởi hai parabol $(P_1): y = \dfrac{4a^2 - 2ax - x^2}{1 + a^4},\; (P_2): y = \dfrac{x^2}{1 + a^4}$ đạt diện tích lớn nhất, tính diện tích lớn nhất đó.

**7.** Gọi $S$ là diện tích hình phẳng giới hạn bởi hai đồ thị hàm số $(C_1): y = x^3 + 8m^2x + 4m^3$ và $(C_2): y = -2x^3 + 11mx^2$ với $m$ là tham số thực âm. Tìm $m$ biết rằng $S = 7\dfrac{133}{324}$.

**8.** Cho hàm số $y = x^3 - 2x^2 - (m - 1)x + m$ với đồ thị $(C)$. Trong trường hợp hàm số đồng biến trên tập $\mathbb{R}$, tìm $m$ để diện tích hình phẳng giới hạn bởi đồ thị $(C)$ với hai trục $Ox, Oy$ có diện tích bằng $1$.
