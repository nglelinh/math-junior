---
layout: thtt_article
title: "Tính chất hình học trong các bài toán liên quan đến khảo sát hàm số"
slug: "05-tinh-chat-hinh-hoc-trong-khao-sat-ham-so"
section: "Chuẩn bị cho kì thi tốt nghiệp THPT và thi vào Đại học"
author: "Kiều Đình Minh (GV THPT chuyên Hùng Vương, Phú Thọ)"
issue: 411
month: "09"
year: 2011
magazine_pages: "7–9"
pages: "7–9"
lang: vi
permalink: /thtt/411/05-tinh-chat-hinh-hoc-trong-khao-sat-ham-so/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/411/photos/header-dai-hoc.webp' | relative_url }}" alt="Chuẩn bị cho kì thi tốt nghiệp THPT và thi vào Đại học">
</figure>

Khi giải các bài toán liên quan đến khảo sát hàm số nhiều học sinh đã không để ý đến tính chất hình học của nó, trong khi sử dụng những tính chất đó giúp ta giải bài toán nhanh hơn và đơn giản hơn. Để giúp các bạn ôn thi Đại học, Cao đẳng có hiệu quả, chúng tôi xin đưa ra một số thí dụ để minh họa cho các dạng toán mà khi gặp các bạn có thể giải quyết dễ dàng.

**★ Thí dụ 1.** *Viết phương trình tiếp tuyến của đồ thị hàm số $y = \dfrac{x}{x + 1}$, biết rằng tiếp tuyến đó cắt trục hoành, trục tung lần lượt tại hai điểm phân biệt $A, B$ sao cho tam giác $OAB$ cân tại $O$.*

**Lời giải.** Từ giả thiết bài ra, vì tam giác $OAB$ cân tại $O$ nên đường thẳng $AB$ phải song song với một trong hai đường thẳng có PT $y = x$ hoặc $y = -x$.

Ta có $y' = \dfrac{1}{(x + 1)^2} > 0, \forall x \ne -1$. Gọi $M_0(x_0; y_0)$ là tiếp điểm của tiếp tuyến với đồ thị hàm số.

$$y'(x_0) = 1 \Leftrightarrow \frac{1}{(x_0 + 1)^2} = 1 \Leftrightarrow x_0 = -2; \; x_0 = 0.$$

- Với $x_0 = 0$ thì $y_0 = 0$. PT tiếp tuyến là $y = 1\cdot(x - 0) + 0 \Leftrightarrow y = x$ (loại vì khi đó $A \equiv B$).
- Với $x_0 = -2$ thì $y_0 = 2$. PT tiếp tuyến là $y = 1\cdot(x + 2) + 2 \Leftrightarrow y = x + 4$ (thỏa mãn).

*Kết luận.* Tiếp tuyến cần tìm có PT $y = x + 4$. $\blacksquare$

**★ Thí dụ 2.** *Giả sử $\Delta$ là tiếp tuyến tại điểm $M(0; 1)$ của đồ thị hàm số*

$$y = \frac{2x + 1}{1 - x} \quad (C).$$

*Hãy tìm trên $(C)$ những điểm có hoành độ lớn hơn $1$ mà khoảng cách từ đó đến $\Delta$ là ngắn nhất.*

**Lời giải.** Khoảng cách từ một điểm trên $(C)$ tới đường thẳng $\Delta$ là ngắn nhất khi và chỉ khi điểm đó là tiếp điểm của đồ thị $(C)$ với tiếp tuyến song song với $\Delta$.

Ta có $y' = \dfrac{3}{(1 - x)^2}$, $y'(0) = 3$. PT tiếp tuyến của $(C)$ là $\Delta: y = 3x + 1$.

Gọi $N(x_0; y_0) \in (C)$ ($x_0 > 1$) có khoảng cách tới $\Delta$ ngắn nhất, thế thì $x_0$ là nghiệm của PT

$$y'(x_0) = 3 \Leftrightarrow \frac{3}{(1 - x_0)^2} = 3 \Leftrightarrow x_0 = 2; \; x_0 = 0 \text{ (loại)}.$$

Với $x_0 = 2$ thì $y_0 = -5$. Vậy $N(2; -5)$ là điểm cần tìm. $\blacksquare$

**★ Thí dụ 3.** *Lập phương trình đường thẳng $d$ đi qua điểm $A(-2; 0)$ sao cho khoảng cách từ điểm cực đại của đồ thị hàm số $y = -x^3 + 3x - 2$ đến $d$ là lớn nhất.*

**Lời giải.** Ta có $y' = -3x^2 + 3 = -3(x^2 - 1)$, $y' = 0 \Leftrightarrow x = \pm 1$. Điểm cực đại của đồ thị hàm số là $M(1; 0)$. Hạ $MH \perp d$, ta có $MH \le MA$, $MH = MA \Leftrightarrow H \equiv A \Leftrightarrow d \perp MA \Leftrightarrow d \perp Ox$.

Mặt khác $d$ lại đi qua $A(-2; 0)$, vậy PT của đường thẳng $d$ là $x = -2$. $\blacksquare$

**★ Thí dụ 4.** *Tìm tất cả các giá trị $m$ để đồ thị hàm số $y = \dfrac{x - m}{x - 2}$ ($m \ne 2$) có ít nhất một điểm cách đều hai trục tọa độ, đồng thời hoành độ và tung độ của điểm đó trái dấu nhau.*

**Lời giải.** Những điểm cách đều hai trục tọa độ có hoành độ và tung độ trái dấu nhau sẽ nằm trên đường thẳng $y = -x$. Giả sử $M(x; y)$ là điểm thỏa mãn đề bài thì ta có phương trình

$$-x = \frac{x - m}{x - 2} \Leftrightarrow \begin{cases} x^2 - x - m = 0 & (*) \\ x \ne 2. \end{cases}$$

Phương trình $(*)$ có ít nhất một nghiệm khác $2$ khi và chỉ khi

$$\begin{cases} \Delta = 1 + 4m \ge 0 \\ 2 - m \ne 0 \end{cases} \Leftrightarrow \begin{cases} m \ge -\dfrac{1}{4} \\ m \ne 2. \end{cases} \blacksquare$$

**★ Thí dụ 5.** *Tìm các giá trị của $m$ để hàm số $y = x^4 - 2mx^2 + m - 1$ có ba điểm cực trị, đồng thời các điểm cực trị của đồ thị tạo thành một tam giác có bán kính đường tròn ngoại tiếp bằng $1$.*

**Lời giải.** Ta có $y' = 4x^3 - 4mx = 4x(x^2 - m)$, $y' = 0 \Leftrightarrow x = 0, x^2 = m$. Hàm số có ba điểm cực trị khi và chỉ khi $m > 0$.

Gọi $A(-\sqrt{m}; -m^2 + m - 1)$; $B(0; m - 1)$; $C(\sqrt{m}; -m^2 + m - 1)$ là các điểm cực trị của đồ thị hàm số. Dễ thấy tam giác $ABC$ cân tại $B$ và tâm $I$ của đường tròn ngoại tiếp thuộc trục tung. Giả sử $I(0; b)$, ta có

$$IA = IB = 1 \Leftrightarrow \begin{cases} (-\sqrt{m})^2 + (-m^2 + m - 1 - b)^2 = 1 \\ (m - 1 - b)^2 = 1 \end{cases} \Leftrightarrow \begin{cases} (-m^2 + m - 1 - b)^2 = 1 - m \\ (m - 1 - b)^2 = 1 \end{cases}$$

$$\Leftrightarrow \left[\begin{array}{l} (-m^2 + 1)^2 = 1 - m \\ (-m^2 - 1)^2 = 1 - m \end{array}\right. \Leftrightarrow \left[\begin{array}{l} m^4 - 2m^2 + 1 = 1 - m \\ m^4 + 2m^2 + 1 = 1 - m \end{array}\right. \Leftrightarrow \left[\begin{array}{l} m(m^3 - 2m + 1) = 0 \\ m(m^3 + 2m + 1) = 0 \end{array}\right.$$

$$\Leftrightarrow m^3 - 2m + 1 = 0 \text{ (do } m > 0\text{)} \Leftrightarrow m = 1; \; m = \frac{-1 + \sqrt{5}}{2}. \blacksquare$$

**★ Thí dụ 6.** *Tìm $m$ để hàm số*

$$y = \frac{1}{3}x^3 - 2x^2 + (10m - 7)x - \frac{8}{3}$$

*có cực đại, cực tiểu, đồng thời các điểm cực trị nằm về hai phía của đường thẳng $\Delta : y = -x - 1$.*

**Lời giải.** Ta có $y' = x^2 - 4x + 10m - 7$. Hàm số đã cho có cực đại, cực tiểu khi và chỉ khi $y'(x) = 0$ có hai nghiệm phân biệt $x_1, x_2 \Leftrightarrow \Delta' = 11 - 10m > 0 \Leftrightarrow m < \dfrac{11}{10}$. Gọi

$$A\left(x_1; \frac{20m - 22}{3}(x_1 + 1)\right); \quad B\left(x_2; \frac{20m - 22}{3}(x_2 + 1)\right)$$

là hai điểm cực trị của đồ thị hàm số.

$A$ và $B$ nằm khác phía nhau đối với đường thẳng $\Delta : x + y + 1 = 0$ khi và chỉ khi

$$\left(x_1 + \frac{20m - 22}{3}(x_1 + 1) + 1\right)\left(x_2 + \frac{20m - 22}{3}(x_2 + 1) + 1\right) < 0$$

$$\Leftrightarrow (x_1 + 1)(x_2 + 1)\left(\frac{20m - 19}{3}\right)^2 < 0 \Leftrightarrow \begin{cases} m \ne \dfrac{19}{20} \\ x_1 x_2 + x_1 + x_2 + 1 < 0 \end{cases} (*)$$

Theo định lí Viète ta có $x_1 + x_2 = 4$; $x_1 x_2 = 10m - 7$, thay vào hệ $(*)$ ta được

$$\begin{cases} m \ne \dfrac{19}{20} \\ 10m - 2 < 0 \end{cases} \Leftrightarrow m < \frac{1}{5}. \blacksquare$$

**★ Thí dụ 7.** *Tính khoảng cách giữa hai nhánh của đồ thị hàm số*

$$y = \frac{2x}{x + 2} \quad (C).$$

**Lời giải.** Giả sử $(C_1)$ và $(C_2)$ là hai nhánh của đồ thị hàm số và $M\left(a; \dfrac{2a}{a + 2}\right) \in (C_1)$ ($a > -2$); $N\left(b; \dfrac{2b}{b + 2}\right) \in (C_2)$ ($b < -2$).

Ta có $y' = \dfrac{4}{(x + 2)^2}$, $\overrightarrow{MN} = \left(b - a; \dfrac{2b}{b + 2} - \dfrac{2a}{a + 2}\right)$, tiếp tuyến với $(C)$ tại $M$ có PT là

$$y = \frac{4}{(a + 2)^2}(x - a) + \frac{2a}{a + 2} \Leftrightarrow 4x - (a + 2)^2 y + 2a^2 = 0.$$

Ta thấy $MN$ là khoảng cách của hai nhánh $(C_1), (C_2)$ khi và chỉ khi tiếp tuyến tại $M, N$ với $(C_1)$ và $(C_2)$ song song với nhau và chúng vuông góc với đường thẳng chứa $MN$. Điều đó tương đương với

$$\begin{cases} \dfrac{4}{(a + 2)^2} = \dfrac{4}{(b + 2)^2} & (1) \\ (b - a)(a + 2)^2 + 4\left(\dfrac{2b}{b + 2} - \dfrac{2a}{a + 2}\right) = 0 & (2) \end{cases}$$

Từ $(1)$ suy ra $b = -4 - a$, thay vào $(2)$ ta có

$$(-4 - 2a)(a + 2)^2 + 4\left(\frac{-8 - 2a}{-2 - a} - \frac{2a}{a + 2}\right) = 0 \Leftrightarrow -2(a + 2)^4 + 32 = 0 \Leftrightarrow a = 0 \text{ (do } a > -2\text{)}.$$

Suy ra $b = -4$ và $\overrightarrow{MN} = (-4; 4)$. Do đó $MN = 4\sqrt{2}$. $\blacksquare$

**★ Thí dụ 8.** *Gọi $A, B$ là giao điểm của đường thẳng $y = \dfrac{1}{6}x$ với đồ thị hàm số $y = \dfrac{x - 1}{x + 1}$. Tìm điểm $M$ thuộc đường phân giác góc phần tư thứ nhất sao cho tổng $MA + MB$ nhỏ nhất.*

**Lời giải.** Tọa độ $A$ và $B$ là nghiệm của hệ PT

$$\begin{cases} y = \dfrac{1}{6}x \\ y = \dfrac{x - 1}{x + 1} \end{cases} \Rightarrow A\left(2; \frac{1}{3}\right); \; B\left(3; \frac{1}{2}\right).$$

Dễ thấy $A$ và $B$ nằm về cùng phía đối với đường phân giác $\Delta : x - y = 0$. Gọi $A'(a; b)$ là điểm đối xứng của $A$ qua $\Delta : x - y = 0$, thế thì

$$\begin{cases} (a - 2)\cdot 1 + \left(b - \dfrac{1}{3}\right)\cdot 1 = 0 \\ \dfrac{a + 2}{2} - \dfrac{b + \dfrac{1}{3}}{2} = 0 \end{cases} \Leftrightarrow \begin{cases} a = \dfrac{1}{3} \\ b = 2 \end{cases} \Rightarrow A'\left(\frac{1}{3}; 2\right) \Rightarrow \overrightarrow{A'B} = \left(\frac{8}{3}; -\frac{3}{2}\right) = \frac{1}{6}(16; -9).$$

PT tham số của $A'B$ là $\begin{cases} x = 3 + 16t \\ y = \dfrac{1}{2} - 9t \end{cases}$ ($t \in \mathbb{R}$).

Khi ấy $M$ là giao điểm của $A'B$ với $\Delta$, tọa độ của $M$ là nghiệm của hệ

$$\begin{cases} x - y = 0 \\ x = 3 + 16t \\ y = \dfrac{1}{2} - 9t \end{cases} \Leftrightarrow \begin{cases} x = y = 3 + 16t \\ 3 + 16t = \dfrac{1}{2} - 9t \end{cases} \Leftrightarrow \begin{cases} x = \dfrac{7}{5} \\ y = \dfrac{7}{5}. \end{cases}$$

Vậy điểm cần tìm là $M\left(\dfrac{7}{5}; \dfrac{7}{5}\right)$. $\blacksquare$

### Bài tập

1. Viết phương trình tiếp tuyến của đồ thị hàm số $y = \dfrac{x + 2}{2x + 3}$ biết tiếp tuyến cắt trục hoành, trục tung lần lượt tại hai điểm phân biệt $A$ và $B$ sao cho tam giác $OAB$ cân tại $O$.
2. Viết phương trình tiếp tuyến của đồ thị hàm số $y = \dfrac{x - 1}{x + 1}$ biết tiếp tuyến cắt tiệm cận đứng, tiệm cận ngang lần lượt tại $A, B$ sao cho tam giác $IAB$ cân, với $I$ là giao điểm của hai đường tiệm cận.
3. Tính khoảng cách giữa hai nhánh của đồ thị hàm số $y = \dfrac{2x + 1}{x - 2}$ $(C)$.
4. Cho hàm số $y = x^4 - 2mx^2 + 2m + m^4$. Tìm tất cả các giá trị của $m$ để hàm số có cực đại, cực tiểu, đồng thời các điểm cực đại, cực tiểu của đồ thị lập thành một tam giác đều.

### Đọc lại cho đúng

Trên Tạp chí TH&TT số 406 (4.2011) trang 5 đề bài ở Thí dụ 1 chưa chính xác. Nhà giáo Trần Trọng Thuyết (Bắc Ninh) đã đề nghị sửa lại đề bài như sau:

*Một tổ học sinh gồm 9 em, trong đó có 3 nữ được chia thành 3 nhóm đều nhau, nhóm học hát, nhóm học đàn, nhóm học múa. Tính xác suất để mỗi nhóm có 1 nữ.*

Xin cảm ơn nhà giáo Trần Trọng Thuyết và thành thật xin lỗi bạn đọc. — *THTT*
