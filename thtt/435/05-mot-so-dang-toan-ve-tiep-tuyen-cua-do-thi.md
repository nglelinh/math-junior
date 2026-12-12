---
layout: thtt_article
title: "Một số dạng toán về tiếp tuyến của đồ thị"
slug: "05-mot-so-dang-toan-ve-tiep-tuyen-cua-do-thi"
section: "Chuẩn bị thi vào đại học"
author: "Nguyễn Tuấn Lâm (GV THPT Thành Nhân, TP. Hồ Chí Minh)"
issue: 435
month: "09"
year: 2013
magazine_pages: "8–11"
pages: "8–11"
lang: vi
permalink: /thtt/435/05-mot-so-dang-toan-ve-tiep-tuyen-cua-do-thi/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/435/photos/header-daihoc.webp' | relative_url }}" alt="Chuẩn bị cho kì thi tốt nghiệp THPT và thi vào Đại học">
</figure>

## I. Kiến thức cơ bản

- Cho hàm số $y = f(x)$ có đồ thị $(C)$ và điểm $M(x_0; f(x_0)) \in (C)$. Khi đó:
  - Hệ số góc của tiếp tuyến tại điểm $M$ với đồ thị $(C)$ là $k = f'(x_0)$.
  - Phương trình (PT) tiếp tuyến tại điểm $M$ có dạng

$$y = f'(x_0)(x - x_0) + f(x_0) \qquad (*)$$

- Đường thẳng đi qua hai điểm $A(x_A, y_A)$ và $B(x_B, y_B)$ với $x_A \ne x_B$ có hệ số góc $k_{AB} = \dfrac{y_B - y_A}{x_B - x_A}$.
- Đường thẳng $\Delta$ có hệ số góc $k$ thì:
  - Vectơ pháp tuyến của $\Delta$ là $\overrightarrow{n_\Delta} = (k; -1)$.
  - $|k| = \tan \alpha$, trong đó $\alpha$ là góc tạo bởi $\Delta$ với trục hoành ($0^\circ \le \alpha < 90^\circ$).

## II. Một số dạng toán

### Dạng 1. Viết phương trình tiếp tuyến với đồ thị hàm số

#### 1. Viết phương trình tiếp tuyến bằng cách tìm trực tiếp tọa độ tiếp điểm

*Cách giải.* Gọi $M(x_0; f(x_0))$ là tiếp điểm. Dùng công thức $(*)$ viết PT tiếp tuyến tại $M$ bằng cách tìm $x_0$.

**Thí dụ 1.** *Viết phương trình tiếp tuyến $\Delta$ với đồ thị $(C)$ của hàm số $y = 2x^3 + 3x^2 - 12x - 1$ biết rằng tiếp tuyến $\Delta$ đi qua gốc tọa độ $O$.*

**Lời giải.** Gọi $M(x_0; 2x_0^3 + 3x_0^2 - 12x_0 - 1)$ là tiếp điểm của $\Delta$ và $(C)$.

PT tiếp tuyến $\Delta$ tại $M$ có dạng

$$y = (6x_0^2 + 6x_0 - 12)(x - x_0) + 2x_0^3 + 3x_0^2 - 12x_0 - 1.$$

Điểm $O(0; 0)$ thuộc $\Delta$ nên $-4x_0^3 - 3x_0^2 - 1 = 0 \Leftrightarrow x_0 = -1$, suy ra $M(-1; 12)$.

Vậy PT tiếp tuyến $\Delta$ là $y = -12x$. $\blacksquare$

**Thí dụ 2.** *Cho hàm số $y = \dfrac{2x - 1}{x - 1}$ có đồ thị $(C)$. Viết phương trình tiếp tuyến $\Delta$ với đồ thị $(C)$ sao cho:*

1) *Khoảng cách từ điểm $I(1; 2)$ đến tiếp tuyến $\Delta$ là lớn nhất.*
2) *$\Delta$ cắt trục hoành tại $A$ mà $OA = 1$.*

**Lời giải.** Gọi $M\left(x_0; 2 + \dfrac{1}{x_0 - 1}\right)$ là tiếp điểm của $\Delta$ và $(C)$, với $x_0 \ne 1$.

PT tiếp tuyến $\Delta$ tại điểm $M$ có dạng

$$y = \frac{-1}{(x_0 - 1)^2}(x - x_0) + 2 + \frac{1}{x_0 - 1}, \quad \text{hay} \quad \frac{1}{(x_0 - 1)^2}(x - x_0) + y - 2 - \frac{1}{x_0 - 1} = 0.$$

1) Ta có

$$d(I, \Delta) = \frac{\left|\dfrac{2}{x_0 - 1}\right|}{\sqrt{\dfrac{1}{(x_0 - 1)^4} + 1}} \le \frac{2}{\sqrt{2}} = \sqrt{2}.$$

Đẳng thức xảy ra khi và chỉ khi $(x_0 - 1)^4 = 1 \Leftrightarrow x_0 = 0$ hoặc $x_0 = 2$.

Từ đó ta có PT hai tiếp tuyến cần tìm là $\Delta_1 : y = -x + 1, \; \Delta_2 : y = -x + 5$.

2) Ta có $A(2x_0^2 - 2x_0 + 1; 0)$.

$OA = 1 \Leftrightarrow |2x_0^2 - 2x_0 + 1| = 1 \Rightarrow x_0 = 0$ (do $x_0 \ne 1$).

Từ đó PT tiếp tuyến cần tìm là $y = -x + 1$. $\blacksquare$

#### 2. Viết phương trình tiếp tuyến khi biết hệ số góc $k$ của tiếp tuyến

*Cách giải.* Từ đề bài tìm hệ số góc $k$, giải $k = f'(x_0)$ để tìm $x_0$, dùng công thức $(*)$ viết PT tiếp tuyến cần tìm.

**Thí dụ 3.** *Viết phương trình tiếp tuyến $\Delta$ với đồ thị $(C)$ của hàm số $y = f(x) = x^3 - x^2 + x - 1$, biết rằng tiếp tuyến $\Delta$ tạo với đường thẳng $d : 3x + y - 1 = 0$ một góc $45^\circ$.*

**Lời giải.** Gọi hệ số góc tiếp tuyến $\Delta$ là $k$ thì $\overrightarrow{n_\Delta} = (k; -1)$. Ta có $\overrightarrow{n_d} = (3; 1)$ và $\Delta$ tạo với $d$ góc $45^\circ$ nên

$$\frac{|3k - 1|}{\sqrt{1 + k^2} \cdot \sqrt{10}} = \frac{1}{\sqrt{2}} \Leftrightarrow 2k^2 - 3k - 2 = 0 \Leftrightarrow k = -\frac{1}{2} \text{ hoặc } k = 2.$$

Gọi $x_0$ là hoành độ tiếp điểm thì $k = f'(x_0)$.

- Với $k = -\frac{1}{2}$ thì $3x_0^2 - 2x_0 + \frac{3}{2} = 0$ (PT này vô nghiệm).
- Với $k = 2$ thì $3x_0^2 - 2x_0 - 1 = 0 \Leftrightarrow x_0 = 1$ hoặc $x_0 = -\frac{1}{3}$. Khi đó có hai tiếp điểm là $M_1(1; 0), M_2\left(-\frac{1}{3}; -\frac{40}{27}\right)$.

Từ đó có hai tiếp tuyến thỏa mãn đề bài với PT lần lượt là $y = 2x - 2$; $y = 2x - \frac{22}{27}$. $\blacksquare$

**Thí dụ 4.** *Cho hàm số $y = f(x) = x^3 - 3x^2 + 2$ có đồ thị $(C)$. Gọi $M, N$ là hai điểm phân biệt trên $(C)$ sao cho hai tiếp tuyến tại $M, N$ song song với nhau và đường thẳng $MN$ cắt trục hoành, trục tung lần lượt tại $A, B$ khác $O$ sao cho $AB = \sqrt{10}$. Viết phương trình của hai đường tiếp tuyến đó.*

**Lời giải.** Gọi $k$ là hệ số góc tiếp tuyến tại $M, N$ thì $x_M, x_N$ là nghiệm của PT $f'(x) = k \Leftrightarrow 3x^2 - 6x - k = 0$. Để tồn tại hai tiếp điểm $M, N$ thì phải có $\Delta' = 9 + 3k > 0 \Leftrightarrow k > -3$.

Ta có $y = f'(x)\left(\frac{1}{3}x - \frac{1}{3}\right) - 2x + 2$. Từ $f'(x_M) = f'(x_N) = k$, suy ra PT của đường thẳng $MN$ là

$$y = \left(\frac{k}{3} - 2\right)x + 2 - \frac{k}{3}.$$

Khi đó tìm được $A(1; 0), B\left(0; \dfrac{6 - k}{3}\right)$.

Ta có $AB^2 = 10 \Leftrightarrow (k - 6)^2 = 9^2 \Rightarrow k = 15$ (do $k > -3$). Ta được phương trình $3x^2 - 6x - 15 = 0 \Leftrightarrow x = 1 \pm \sqrt{6}$.

Tìm được $M(1 - \sqrt{6}; -3\sqrt{6}); \; N(1 + \sqrt{6}; 3\sqrt{6})$.

Hai tiếp tuyến cần tìm có PT là $y = 15x - 12\sqrt{6} - 15$; $y = 15x + 12\sqrt{6} - 15$. $\blacksquare$

### Dạng 2. Tìm tọa độ điểm thỏa mãn tính chất của tiếp tuyến

#### 1. Điểm cần tìm thuộc đồ thị hàm số

**Thí dụ 5.** *Tìm tọa độ các điểm $M$ (khác gốc tọa độ $O$) thuộc đồ thị $(C)$ của hàm số $y = x^3 - 2x$. Biết rằng tiếp tuyến $\Delta$ của $(C)$ tại $M$ vuông góc với đường thẳng $OM$.*

**Lời giải.** Gọi $M(x_0; x_0^3 - 2x_0) \in (C)$ với $x_0 \ne 0$.

Hệ số góc của tiếp tuyến $\Delta$ tại $M$ là $k_\Delta = y'(x_0) = 3x_0^2 - 2$.

Hệ số góc của đường thẳng $OM$ là $x_0^2 - 2$.

Ta có $OM \perp \Delta \Leftrightarrow (x_0^2 - 2)(3x_0^2 - 2) = -1 \Leftrightarrow 3x_0^4 - 8x_0^2 + 5 = 0 \Leftrightarrow x_0^2 = 1$ hoặc $x_0^2 = \frac{5}{3}$.

Từ đó tìm được bốn điểm thỏa mãn đề bài là

$$M_1(1; -1), \; M_2(-1; 1), \; M_3\left(-\frac{\sqrt{15}}{3}; \frac{\sqrt{15}}{9}\right), \; M_4\left(\frac{\sqrt{15}}{3}; -\frac{\sqrt{15}}{9}\right). \quad \blacksquare$$

**Thí dụ 6.** *Tìm điểm $M$ trên đồ thị $(C)$ của hàm số $y = x^3 - 3x + 2$ sao cho tiếp tuyến với $(C)$ tại $M$ cắt $(C)$ tại $N$ mà $MN = 2\sqrt{6}$.*

**Lời giải.** PT tiếp tuyến $\Delta$ tại $M(x_0; x_0^3 - 3x_0 + 2)$ là $y = (3x_0^2 - 3)(x - x_0) + x_0^3 - 3x_0 + 2$.

Giả sử $N(a; a^3 - 3a + 2) \in (C)$ ($a \ne x_0$). Tiếp tuyến $\Delta$ qua điểm $N$ nên

$$a^3 - 3a + 2 = (3x_0^2 - 3)(a - x_0) + x_0^3 - 3x_0 + 2 \Leftrightarrow (a - x_0)^2(a + 2x_0) = 0 \Rightarrow a = -2x_0 \quad (\text{do } a \ne x_0).$$

Vậy $N(-2x_0; -8x_0^3 + 6x_0 + 2)$.

Ta có $MN = 2\sqrt{6} \Leftrightarrow 9x_0^2 + (9x_0^3 - 9x_0)^2 = 24 \Leftrightarrow 81x_0^6 - 162x_0^4 + 90x_0^2 - 24 = 0 \Leftrightarrow x_0^2 = \frac{4}{3}$.

Tìm được hai điểm $M_1\left(\frac{2\sqrt{3}}{3}; -\frac{10\sqrt{3}}{9} + 2\right); \; M_2\left(-\frac{2\sqrt{3}}{3}; \frac{10\sqrt{3}}{9} + 2\right)$ thỏa mãn đề bài. $\blacksquare$

#### 2. Điểm cần tìm nằm trên một đường thẳng cho trước

**Thí dụ 7.** *Cho hàm số $y = -x^3 + 3x - 2$ có đồ thị $(C)$. Tìm điểm $N$ trên trục hoành mà từ đó kẻ được ba tiếp tuyến đến $(C)$ sao cho ba hoành độ tiếp điểm $x_1, x_2, x_3$ thỏa mãn $x_1^3 + x_2^3 + x_3^3 = 21$.*

**Lời giải.** PT tiếp tuyến $\Delta$ tại $M(x_0; -x_0^3 + 3x_0 - 2)$ là $y = (-3x_0^2 + 3)(x - x_0) - x_0^3 + 3x_0 - 2$.

Gọi $N(a; 0)$ thuộc trục hoành. Tiếp tuyến $\Delta$ đi qua điểm $N$ nên

$$0 = (-3x_0^2 + 3)(a - x_0) - x_0^3 + 3x_0 - 2 \Leftrightarrow (x_0 - 1)\bigl(2x_0^2 + (2 - 3a)x_0 + 2 - 3a\bigr) = 0$$

$$\Leftrightarrow \left[\begin{aligned} x_0 &= 1 \\ g(x_0) &= 2x_0^2 + (2 - 3a)x_0 + 2 - 3a = 0. \end{aligned}\right.$$

Để từ $N$ kẻ được ba tiếp tuyến đến $(C)$ thì PT $g(x_0) = 0$ phải có hai nghiệm phân biệt khác $1$. Điều này tương đương với

$$\begin{cases} \Delta = (2 - 3a)^2 - 8(2 - 3a) > 0 \\ g(1) = 6 - 6a \ne 0 \end{cases} \Leftrightarrow \left[\begin{aligned} a &< -2 \\ a &> \frac{2}{3} \text{ và } a \ne 1. \end{aligned}\right. \qquad (*)$$

Giả sử $x_3 = 1$ thì $x_1, x_2$ là nghiệm của PT $g(x_0) = 0$ nên $x_1 + x_2 = \dfrac{3a - 2}{2}; \; x_1 x_2 = \dfrac{2 - 3a}{2}$.

Ta có $x_1^3 + x_2^3 + x_3^3 = 21 \Leftrightarrow (x_1 + x_2)^3 - 3x_1 x_2(x_1 + x_2) = 20 \Leftrightarrow (3a - 2)^3 + 6(3a - 2)^2 - 160 = 0 \Leftrightarrow 3a - 2 = 4 \Leftrightarrow a = 2$, thỏa mãn điều kiện $(*)$.

Vậy ta có $N(2; 0)$. $\blacksquare$

### Dạng 3. Điều kiện để đường thẳng tiếp xúc với đường cong

Đường thẳng $y = kx + b$ tiếp xúc với đường cong có PT $y = f(x)$ khi và chỉ khi hệ

$$\begin{cases} f(x) = kx + b \\ f'(x) = k \end{cases}$$

có nghiệm. Nghiệm của hệ này cũng chính là hoành độ tiếp điểm của hai đường trên.

**Thí dụ 8.** *Cho hàm số $y = \dfrac{(2m - 1)x - 1}{x + m}$ có đồ thị $(C)$. Tìm $m$ để đường thẳng $d : y = x$ tiếp xúc với $(C)$.*

**Lời giải.** Ta có $y = 2m - 1 + \dfrac{-2m^2 + m - 1}{x + m}$ nên $y' = \dfrac{2m^2 - m + 1}{(x + m)^2}$.

Đồ thị $(C)$ tiếp xúc đường thẳng $d$ khi và chỉ khi hệ sau có nghiệm

$$\begin{cases} 2m - 1 + \dfrac{-2m^2 + m - 1}{x + m} = x \\ \dfrac{2m^2 - m + 1}{(x + m)^2} = 1 \end{cases} \Leftrightarrow \begin{cases} \dfrac{2m^2 - m + 1}{x + m} = -x + 2m - 1 \\ \dfrac{-x + 2m - 1}{x + m} = 1. \end{cases}$$

Từ đó sử dụng phương pháp thế ta tìm được $m = -1$ hoặc $m = 3$. $\blacksquare$

### Bài tập

1. Tìm điểm $M$ trên đồ thị $(C)$ của hàm số $y = \dfrac{2x}{x + 1}$, biết rằng tiếp tuyến với đồ thị $(C)$ tại điểm $M$ cắt trục hoành và trục tung lần lượt tại $A, B$ sao cho diện tích tam giác $OAB$ bằng $\dfrac{1}{4}$, với $O$ là gốc tọa độ.
2. Tìm hai điểm $A, B$ thuộc đồ thị $(C)$ của hàm số $y = x^3 - 3x^2 + 1$ sao cho tiếp tuyến của $(C)$ tại $A$ và $B$ song song với nhau và độ dài đoạn $AB = 4\sqrt{2}$.
3. Tìm điểm $A$ trên trục hoành để từ đó kẻ được ba tiếp tuyến đến đồ thị $(C)$ của hàm số $y = x^4 - 2x^2 + 1$.
4. Viết phương trình tiếp tuyến với đồ thị $(C)$ của hàm số $y = \dfrac{2x}{x - 2}$, biết tiếp tuyến cắt trục hoành và trục tung lần lượt tại $A, B$ sao cho $AB = \sqrt{2} \cdot OA$.
5. Viết phương trình tiếp tuyến tại điểm $M$ thuộc đồ thị $(C)$ của hàm số $y = \dfrac{2x - 3}{x - 2}$, biết rằng tiếp tuyến đó cắt các đường tiệm cận đứng và tiệm cận ngang lần lượt tại $A, B$ sao cho $\cos \widehat{ABI} = \dfrac{4\sqrt{17}}{17}$, với $I$ là giao điểm hai đường tiệm cận.
6. Cho hàm số $y = \dfrac{2x - 1}{x - 1}$ có đồ thị $(C)$. Viết phương trình tiếp tuyến $\Delta$ với đồ thị $(C)$ sao cho $\Delta \perp IM$, với $M$ là tiếp điểm và $I$ là giao điểm của hai đường tiệm cận.
7. Tìm $m$ để đồ thị $(C)$ của hàm số $y = x^3 + (2m - 1)x^2 + (m + 1)x - m + 3$ tiếp xúc với đường thẳng $d : y = x + 1$.
