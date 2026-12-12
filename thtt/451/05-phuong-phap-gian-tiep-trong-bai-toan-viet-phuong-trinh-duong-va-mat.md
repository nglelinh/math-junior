---
layout: thtt_article
title: "Phương pháp gián tiếp trong bài toán viết phương trình đường và mặt"
slug: "05-phuong-phap-gian-tiep-trong-bai-toan-viet-phuong-trinh-duong-va-mat"
section: "Chuẩn bị thi vào đại học"
author: "Kiều Đình Minh (GV THPT chuyên Hùng Vương, Phú Thọ)"
issue: 451
month: "01"
year: 2015
magazine_pages: "7–8, 15"
pages: "7–8, 15"
lang: vi
permalink: /thtt/451/05-phuong-phap-gian-tiep-trong-bai-toan-viet-phuong-trinh-duong-va-mat/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/451/photos/header-daihoc.webp' | relative_url }}" alt="Chuẩn bị cho kì thi tốt nghiệp THPT và thi vào Đại học">
</figure>

*Khi giải các bài toán liên quan đến việc thiết lập phương trình (PT) đường thẳng, đường cong hay mặt phẳng có rất nhiều bạn đã lúng túng khi tiếp cận lời giải bằng cách trực tiếp đi tìm các điểm cụ thể. Để khắc phục điều đó bài viết này sẽ trao đổi với các bạn về việc giải bài toán một cách gián tiếp nhẹ nhàng hơn rất nhiều thông qua một số bài toán cơ bản và quan trọng mà chúng ta thường gặp trong các kì thi tuyển sinh vào Đại học và Cao đẳng.*

**Thí dụ 1.** *Trong mặt phẳng tọa độ $Oxy$ cho đường tròn $(C): x^2 + y^2 = 1$. Đường tròn $(C')$ tâm $I(2; 2)$ cắt $(C)$ tại hai điểm $A, B$ sao cho $AB = \sqrt{2}$. Viết phương trình đường thẳng $AB$.*

*Lời giải.* Giả sử $(C')$ có PT $(x - 2)^2 + (y - 2)^2 = R^2$ hay $x^2 + y^2 - 4x - 4y + 8 - R^2 = 0$. Khi đó PT đường thẳng $AB$:

$$(x^2 + y^2 - 1) - (x^2 + y^2 - 4x - 4y + 8 - R^2) = 0 \Leftrightarrow 4x + 4y - 9 + R^2 = 0.$$

Theo giả thiết thì

$$d^2(O, AB) = 1^2 - \left(\frac{\sqrt{2}}{2}\right)^2 = \frac{1}{2} \Leftrightarrow \frac{|4 \cdot 0 + 4 \cdot 0 - 9 + R^2|}{\sqrt{4^2 + 4^2}} = \frac{1}{\sqrt{2}}$$

$$\Leftrightarrow |R^2 - 9| = 4 \Leftrightarrow R^2 = 13; \; R^2 = 5.$$

- Với $R^2 = 13$ thì $AB: 4x + 4y + 4 = 0 \Leftrightarrow x + y + 1 = 0$.
- Với $R^2 = 5$ thì $AB: 4x + 4y - 4 = 0 \Leftrightarrow x + y - 1 = 0$. $\square$

*Nhận xét:*
- Cho hai đường tròn $(C): x^2 + y^2 + 2ax + 2by + c = 0$; $(C'): x^2 + y^2 + 2a'x + 2b'y + c' = 0$ cắt nhau tại hai điểm phân biệt $A, B$. Khi đó PT đường thẳng $AB$ là $2(a - a')x + 2(b - b')y + (c - c') = 0$. Đây chính là PT trục đẳng phương của hai đường tròn $(C)$ và $(C')$.
- Bài toán này cũng có thể giải trực tiếp bằng cách tìm VTPT của $AB$ rồi lập PT $AB$ và tính khoảng cách như trên ta cũng đi đến kết quả.

**Thí dụ 2.** *Trong mặt phẳng tọa độ $Oxy$ cho elip $(E): \dfrac{x^2}{9} + \dfrac{y^2}{4} = 1$ và điểm $M(m; 4)$. Từ điểm $M$ ta vẽ hai tiếp tuyến phân biệt $MT_1, MT_2$ đến $(E)$ ($T_1, T_2$ là các tiếp điểm).*
a) *Tìm phương trình đường thẳng $T_1T_2$ theo $m$.*
b) *Tìm phương trình đường tròn đi qua ba điểm $M, T_1, T_2$ theo $m$.*

*Lời giải.* a) Giả sử $T_1(x_1; y_1)$ và $d_1$ là tiếp tuyến $MT_1$ thì $d_1: \dfrac{x_1 x}{9} + \dfrac{y_1 y}{4} = 1$. Vì $M(m; 4) \in d_1$ nên $\dfrac{m x_1}{9} + y_1 = 1$, suy ra $T_1$ thuộc đường thẳng $\Delta: \dfrac{mx}{9} + y = 1$. Tương tự $T_2$ cũng thuộc đường thẳng $\Delta: \dfrac{mx}{9} + y = 1$. Vậy PT đường thẳng $T_1T_2$ là $\Delta: \dfrac{mx}{9} + y = 1$.

b) Ta có $\begin{cases} \dfrac{x_1^2}{9} + \dfrac{y_1^2}{4} = 1 \\ \dfrac{mx_1}{9} + y_1 = 1. \end{cases}$ Suy ra $y_1 = 1 - \dfrac{mx_1}{9}$

$$\Rightarrow \frac{x_1^2}{9} + \frac{1}{4}\left(1 - \frac{mx_1}{9}\right)^2 = 1 \Rightarrow x_1^2 = \frac{18mx_1 + 243}{36 + m^2}$$

$$\Rightarrow y_1^2 = 4\left(1 - \frac{x_1^2}{9}\right) = \frac{4(m^2 - 2mx_1 + 9)}{36 + m^2}.$$

Do đó

$$x_1^2 + y_1^2 = \frac{10mx_1 + 4m^2 + 279}{36 + m^2} \Leftrightarrow x_1^2 + y_1^2 - \frac{10m}{36 + m^2}x_1 - \frac{4m^2 + 279}{36 + m^2} = 0.$$

Vậy $T_1$ thuộc đường tròn $(C_1)$ có PT là:

$$x^2 + y^2 - \frac{10m}{36 + m^2}x - \frac{4m^2 + 279}{36 + m^2} = 0.$$

Tương tự $T_2 \in (C_1)$. Vì $T_1, T_2 \in (C_1)$ và $T_1, T_2 \in \Delta: \dfrac{mx}{9} + y - 1 = 0$ nên PT đường tròn $(C)$ đi qua $T_1, T_2$ có dạng:

$$x^2 + y^2 - \frac{10m}{36 + m^2}x - \frac{4m^2 + 279}{36 + m^2} + k\left(\frac{mx}{9} + y - 1\right) = 0.$$

Lại do $M(m; 4) \in (C)$ nên

$$m^2 + 4^2 - \frac{10m^2}{36 + m^2} - \frac{4m^2 + 279}{36 + m^2} + k\left(\frac{m^2}{9} + 4 - 1\right) = 0$$

$$\Rightarrow k = \frac{-9(m^4 + 38m^2 + 279)}{(m^2 + 36)(m^2 + 27)} = \frac{-9(m^2 + 11)}{m^2 + 36}.$$

Vậy $(C): (36 + m^2)(x^2 + y^2) - m(m^2 + 21)x - 9(m^2 + 11)y + 5m^2 - 180 = 0$. $\square$

*Nhận xét:* Với bài toán này đã có rất nhiều bạn đi tìm tọa độ của tiếp điểm $T_1, T_2$ để rồi viết PT đường thẳng $T_1T_2$ và đường tròn đi qua $M, T_1, T_2$. Làm như vậy khá dài và phức tạp.

**Thí dụ 3.** *Trong mặt phẳng tọa độ $Oxy$ cho elip $(E): \dfrac{x^2}{9} + y^2 = 1$ và parabol $(P): y = x^2 - 2x$. Chứng minh rằng $(P)$ cắt $(E)$ tại bốn điểm phân biệt cùng nằm trên một đường tròn. Viết phương trình đường tròn đó.*

*Lời giải.* PT hoành độ giao điểm của $(P)$ và $(E)$ là $x^2 + 9(x^2 - 2x)^2 = 9 \Leftrightarrow 9x^4 - 36x^3 + 37x^2 - 9 = 0$ $(*)$.

Xét hàm số $f(x) = 9x^4 - 36x^3 + 37x^2 - 9$ liên tục trên $\mathbb{R}$ và có $f(-2) = 571$, $f(0) = -9$, $f(1) = 1$, $f(2) = -5$, $f(3) = 81$ nên PT $(*)$ có bốn nghiệm phân biệt. Gọi $A(x_0; y_0)$ là một giao điểm của $(P)$ và $(E)$, khi đó:

$$\begin{cases} x_0^2 + 9y_0^2 = 9 \\ x_0^2 - 2x_0 = y_0 \end{cases} \Leftrightarrow \begin{cases} x_0^2 + 9y_0^2 - 9 = 0 \\ x_0^2 - 2x_0 - y_0 = 0. \end{cases}$$

Suy ra

$$\frac{1}{9}(x_0^2 + 9y_0^2 - 9) + \frac{8}{9}(x_0^2 - 2x_0 - y_0) = 0 \Leftrightarrow \left(x_0 - \frac{8}{9}\right)^2 + \left(y_0 - \frac{4}{9}\right)^2 = \left(\frac{\sqrt{161}}{9}\right)^2.$$

Chứng tỏ $A$ thuộc đường tròn $(C): \left(x - \dfrac{8}{9}\right)^2 + \left(y - \dfrac{4}{9}\right)^2 = \dfrac{161}{81}$. Tương tự thì ba giao điểm còn lại cũng thuộc đường tròn $(C)$. $\square$

*Nhận xét:* Hầu hết các bạn đều đi tìm tọa độ bốn giao điểm bằng cách giải hệ trên nhưng điều này là không hề đơn giản. Trong lời giải trên các bạn tự tìm hiểu tại sao lại có được các hệ số $\dfrac{1}{9}, \dfrac{8}{9}$ nhé!

**Thí dụ 4.** *Trong không gian với hệ tọa độ $Oxyz$ cho đường thẳng $\Delta: \dfrac{x - 13}{-1} = \dfrac{y + 1}{1} = \dfrac{z}{4}$ và mặt cầu $(S): x^2 + y^2 + z^2 - 2x - 4y - 6z - 67 = 0$. Qua $\Delta$ dựng các tiếp diện tới $(S)$, tiếp xúc với $(S)$ tại các điểm $T_1, T_2$. Hãy viết phương trình chính tắc của $T_1T_2$.*

*Lời giải.* Đường thẳng $\Delta$ đi qua $A(13; -1; 0)$ và có VTCP là $\vec{u} = (-1; 1; 4)$. Mặt cầu $(S): (x - 1)^2 + (y - 2)^2 + (z - 3)^2 = 9^2$ có tâm $I(1; 2; 3)$ và bán kính $R = 9$.

Giả sử $T_1(x_1; y_1; z_1), T_2(x_2; y_2; z_2)$. Do $T_1(x_1; y_1; z_1)$ là tiếp điểm của tiếp diện chứa $\Delta$ với $(S)$ nên

$$\begin{cases} T_1 \in (S) \\ \overrightarrow{AT_1} \perp \overrightarrow{IT_1} \end{cases} \Leftrightarrow \begin{cases} x_1^2 + y_1^2 + z_1^2 - 2x_1 - 4y_1 - 6z_1 - 67 = 0 \\ (x_1 - 13)(x_1 - 1) + (y_1 + 1)(y_1 - 2) + (z_1 - 0)(z_1 - 3) = 0 \end{cases}$$

$$\Leftrightarrow \begin{cases} x_1^2 + y_1^2 + z_1^2 - 2x_1 - 4y_1 - 6z_1 - 67 = 0 \\ x_1^2 + y_1^2 + z_1^2 - 14x_1 - y_1 - 3z_1 + 11 = 0. \end{cases}$$

Suy ra $T_1(x_1; y_1; z_1)$ có tọa độ thỏa mãn PT

$$(x_1^2 + y_1^2 + z_1^2 - 2x_1 - 4y_1 - 6z_1 - 67) - (x_1^2 + y_1^2 + z_1^2 - 14x_1 - y_1 - 3z_1 + 11) = 0$$

$$\Leftrightarrow 12x_1 - 3y_1 - 3z_1 - 78 = 0. \tag{1}$$

Mặt khác $\overrightarrow{IT_1} \perp \vec{u}$ nên $\overrightarrow{IT_1} \cdot \vec{u} = 0$ hay

$$(x_1 - 1)(-1) + (y_1 - 2) \cdot 1 + (z_1 - 3) \cdot 4 = 0 \Leftrightarrow -x_1 + y_1 + 4z_1 - 13 = 0. \tag{2}$$

Từ (1) và (2) suy ra $T_1$ thuộc giao tuyến của hai mặt phẳng có PT là $(P): 12x - 3y - 3z - 78 = 0$ và $(Q): -x + y + 4z - 13 = 0$. Tương tự $T_2$ cũng thuộc giao tuyến của hai mặt phẳng $(P), (Q)$. Do đó đường thẳng $T_1T_2$ chính là giao tuyến của hai mặt phẳng $(P), (Q)$. Suy ra $T_1T_2$ đi qua điểm $M(0; -39; 13)$ và có VTCP là $\vec{u}' = [\vec{n}_P, \vec{n}_Q] = -9(1; 5; -1)$. Vậy đường thẳng $T_1T_2$ có PT chính tắc là $\dfrac{x}{1} = \dfrac{y + 39}{5} = \dfrac{z - 13}{-1}$. $\square$

**Thí dụ 5.** *Trong không gian với hệ tọa độ $Oxyz$ cho mặt cầu $(S): (x + 1)^2 + (y - 2)^2 + (z + 3)^2 = 25$ và điểm $M(-1; 5; 2)$. Qua $M$ kẻ ba tiếp tuyến bất kì đến $(S)$. Gọi $T_1, T_2, T_3$ là các tiếp điểm. Lập phương trình mặt phẳng qua $T_1, T_2, T_3$.*

*Lời giải.* Gọi $T_1(x_1; y_1; z_1), T_2(x_2; y_2; z_2), T_3(x_3; y_3; z_3)$. Mặt cầu $(S)$ có tâm $I(-1; 2; -3)$ và bán kính $R = 5$. Tiếp diện của $(S)$ tại $T_1$ nhận vectơ $\overrightarrow{IT_1} = (x_1 + 1; y_1 - 2; z_1 + 3)$ làm VTPT nên tiếp diện có PT:

$$(x_1 + 1)(x - x_1) + (y_1 - 2)(y - y_1) + (z_1 + 3)(z - z_1) = 0$$

$$\Leftrightarrow (x_1 + 1)(x + 1) + (y_1 - 2)(y - 2) + (z_1 + 3)(z + 3) = (x_1 + 1)^2 + (y_1 - 2)^2 + (z_1 + 3)^2 = 25$$

(do $T_1 \in (S)$). Do tiếp diện tại $T_1$ đi qua điểm $M(-1; 5; 2)$ nên

$$(x_1 + 1)(-1 + 1) + (y_1 - 2)(5 - 2) + (z_1 + 3)(2 + 3) = 25 \Leftrightarrow 3(y_1 - 2) + 5(z_1 + 3) = 25 \Leftrightarrow 3y_1 + 5z_1 - 16 = 0.$$

Chứng tỏ $T_1$ thuộc mặt phẳng $(P): 3y + 5z - 16 = 0$. Tương tự $T_2, T_3$ thuộc $(P): 3y + 5z - 16 = 0$. Vậy PT mặt phẳng đi qua ba tiếp điểm $T_1, T_2, T_3$ là $(P): 3y + 5z - 16 = 0$. $\square$

## Bài tập

1. Cho đường tròn $(C): (x - 4)^2 + y^2 = 4$ và điểm $E(4; 1)$. Tìm tọa độ điểm $M$ trên trục tung sao cho từ $M$ kẻ được hai tiếp tuyến $MA, MB$ đến $(C)$, với $A, B$ là các tiếp điểm và đường thẳng $AB$ đi qua điểm $E$.
2. Cho đường tròn $(C): (x - 1)^2 + y^2 = 4$ và đường thẳng $\Delta: x - 2y + \sqrt{5} - 1 = 0$ cắt nhau tại $A, B$. Lập phương trình đường tròn đi qua $A, B$ và $K(0; 2)$.
3. Cho elip $(E): x^2 + 4y^2 = 4$. Qua điểm $M(1; 2)$ kẻ hai đường thẳng lần lượt tiếp xúc với $(E)$ tại $A, B$. Lập phương trình đường thẳng đi qua hai điểm $A, B$.
4. Cho parabol $(P): y = x^2 - 2x - 3$ và elip $(E): \dfrac{x^2}{16} + \dfrac{y^2}{9} = 1$. Chứng minh rằng $(P)$ cắt $(E)$ tại bốn điểm phân biệt và viết phương trình đường tròn đi qua bốn điểm đó.
5. Cho parabol $(P): y = 4x^2 - 2x - 3$ và elip $(E): \dfrac{x^2}{4} + y^2 = 1$. Chứng minh rằng $(P)$ và $(E)$ cắt nhau tại bốn điểm phân biệt cùng thuộc một đường tròn. Viết phương trình đường tròn đó.
6. Cho mặt cầu $(S): (x - 1)^2 + (y + 2)^2 + (z - 3)^2 = 16$ và điểm $M(4; -5; 10)$. Qua $M$ kẻ ba tiếp tuyến bất kì tới $(S)$. Gọi $T_1, T_2, T_3$ là các tiếp điểm. Lập phương trình mặt phẳng đi qua ba điểm $T_1, T_2, T_3$.
