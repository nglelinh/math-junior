---
layout: thtt_article
title: "Tìm cực trị của biểu thức nhiều biến bằng cách quy về một biến"
slug: "01-tim-cuc-tri-bieu-thuc-nhieu-bien-quy-ve-mot-bien"
section: "Dành cho Trung học cơ sở"
author: "Bùi Tuấn Anh (GV THPT Yên Thuỷ, Hoà Bình)"
issue: 368
month: "02"
year: 2008
magazine_pages: "1–2"
pages: "1–2"
lang: vi
permalink: /thtt/368/01-tim-cuc-tri-bieu-thuc-nhieu-bien-quy-ve-mot-bien/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/368/photos/banner-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho Trung học cơ sở">
</figure>

Để tìm giá trị nhỏ nhất (GTNN), giá trị lớn nhất (GTLN) của một biểu thức chứa nhiều hơn một biến số ta có thể biểu diễn các biến số của biểu thức đó theo một biến số mới, khi đó việc tìm GTNN, GTLN của biểu thức theo biến số mới này (chú ý đến điều kiện của nó) cũng chính là việc tìm GTNN, GTLN của biểu thức ban đầu. Dưới đây là một số thí dụ minh hoạ cho phương pháp tìm GTNN, GTLN bằng cách quy về một biến nói trên.

### Thí dụ 1

*Cho $a, b, c, d$ là các số thực dương. Tìm GTNN của biểu thức*

$$A = \frac{a + b + c + d}{\sqrt[4]{abcd}} + \frac{\sqrt[4]{abcd}}{a + b + c + d}.$$

**Lời giải.** Đặt $t = \dfrac{a + b + c + d}{\sqrt[4]{abcd}}$, áp dụng BĐT Cauchy cho hai số dương ta có

$$a + b + c + d \ge 2\sqrt{ab} + 2\sqrt{cd} \ge 4\sqrt[4]{abcd}.$$

Suy ra $t \ge 4$. Đẳng thức xảy ra khi và chỉ khi $a = b = c = d$.

Khi đó bài toán quy về tìm GTNN của

$$A(t) = t + \frac{1}{t} \quad \text{với } t \ge 4.$$

Xét $t_2 > t_1 \ge 4$ ta có

$$A(t_2) - A(t_1) = \frac{(t_2 - t_1)(t_1 t_2 - 1)}{t_1 t_2} > 0.$$

Vậy khi $t \ge 4$ thì hàm $A(t)$ đồng biến. Do đó GTNN của $A$ bằng $\dfrac{17}{4}$ đạt được tại $t = 4$ khi và chỉ khi $a = b = c = d$. $\square$

### Thí dụ 2

*Tìm GTNN và GTLN của biểu thức $P = x^2 + 2y^2 - 3x^2 y^2$, biết rằng $x, y$ thoả mãn*

$$(x^2 + y^2 + 1)^2 - 4x^2 - 5y^2 + 3x^2 y^2 + 1 = 0 \qquad (1)$$

**Lời giải.** Ta có

$$(1) \Leftrightarrow (x^2 + y^2)^2 - 3(x^2 + y^2) + 2 = -x^2 - 3x^2 y^2 \qquad (2)$$

Dễ thấy $-x^2 - 3x^2 y^2 \le 0$ với mọi $x, y$. Đẳng thức xảy ra khi và chỉ khi $x = 0$.

Đặt $t = x^2 + y^2$, từ (2) ta có

$$t^2 - 3t + 2 \le 0 \Leftrightarrow 1 \le t \le 2$$

và $P$ có dạng $P(t) = t^2 - t + 2$.

Bài toán quy về tìm GTNN và GTLN của $P(t) = t^2 - t + 2$ với $1 \le t \le 2$.

Xét $1 \le t_1 < t_2 \le 2$ ta có

$$P(t_2) - P(t_1) = (t_2 - t_1)(t_1 + t_2 - 1) > 0.$$

Suy ra với $1 \le t \le 2$ thì hàm $P(t)$ đồng biến, do đó:

- $P$ đạt GTNN bằng $2$ tại $t = 1$ khi và chỉ khi $\begin{cases} x = 0 \\ x^2 + y^2 = 1 \end{cases} \Leftrightarrow x = 0 \text{ và } y = \pm 1$;
- $P$ đạt GTLN bằng $4$ tại $t = 2$ khi và chỉ khi $\begin{cases} x = 0 \\ x^2 + y^2 = 2 \end{cases} \Leftrightarrow x = 0 \text{ và } y = \pm \sqrt{2}$. $\square$

### Thí dụ 3

*Cho hai số thực $a, b$ thuộc đoạn $[2007;\, 2008]$. Tìm GTNN của biểu thức*

$$B = \frac{a + b}{ab^2}(a^2 + b^2).$$

**Lời giải.**

- Nếu $2007 \le a \le b \le 2008$, suy ra $\dfrac{2007}{2008} \le t \le 1$, trong đó $t = \dfrac{a}{b}$. Lúc đó $B$ có dạng

$$B(t) = (t + 1)\left(t + \frac{1}{t}\right).$$

Bài toán quy về tìm GTNN của $B(t) = t^2 + t + 1 + \dfrac{1}{t}$ với $\dfrac{2007}{2008} \le t \le 1$.

Xét $\dfrac{2007}{2008} \le t_1 \le t_2 \le 1$ ta có

$$B(t_2) - B(t_1) = (t_2 - t_1)\left(t_2 + t_1 + 1 - \frac{1}{t_1 t_2}\right) > 0.$$

Vậy với $\dfrac{2007}{2008} \le t \le 1$ thì hàm $B(t)$ đồng biến, do đó GTNN của $B$ bằng $\dfrac{2007 + 2008}{2007 \cdot 2008^2}(2007^2 + 2008^2)$, đạt được khi và chỉ khi $\dfrac{a}{b} = \dfrac{2007}{2008}$.

- Nếu $2007 \le b \le a \le 2008$, lập luận tương tự thì $B$ đạt GTNN bằng $4$ khi và chỉ khi $a = b$.

Kết hợp hai trường hợp, $B$ đạt GTNN bằng $\dfrac{2007 + 2008}{2007 \cdot 2008^2}(2007^2 + 2008^2)$ khi và chỉ khi $\dfrac{a}{b} = \dfrac{2007}{2008}$ và $2007 \le a, b \le 2008$. $\square$

### Thí dụ 4

*Cho hai số $x, y$ khác $0$ thay đổi thoả mãn $(x + y)xy = x^2 + y^2 - xy$. Tìm GTLN của biểu thức $C = \dfrac{1}{x^3} + \dfrac{1}{y^3}$.*

**Lời giải.**

**Cách 1.** Đặt $u = x + y$, $v = xy$ (điều kiện $u^2 \ge 4v$). Khi đó theo giả thiết của bài toán ta có $uv = u^2 - 3v$, dễ thấy $u \ne 0$, $u \ne -3$ do đó $v = \dfrac{u^2}{u + 3}$ và điều kiện trở thành

$$u^2 \ge \frac{4u^2}{u + 3} \Leftrightarrow \frac{u - 1}{u + 3} \ge 0 \Leftrightarrow u \ge 1 \text{ hoặc } u < -3 \qquad (*)$$

Sử dụng giả thiết ta biểu diễn được $C$ theo $u$:

$$C = \frac{(x + y)(x^2 + y^2 - xy)}{x^3 y^3} = \frac{u^2 + 6u + 9}{u^2} = C(u).$$

Từ đây và $(*)$, để tìm GTLN của $C$ ta chỉ cần xét trên khoảng $u \ge 1$. Với $u_2 > u_1 \ge 1$ ta có

$$C(u_2) - C(u_1) = -(u_2 - u_1)\frac{u_1 + u_2 + 6u_1 u_2}{u_1^2 u_2^2} < 0.$$

Suy ra khi $u \ge 1$ thì hàm $C(u)$ nghịch biến, do đó GTLN của $C$ bằng $16$ đạt được khi và chỉ khi $u = 1$ hay $x = y = \dfrac{1}{2}$.

**Cách 2.** Đặt $t = \dfrac{1}{x} + \dfrac{1}{y}$. Từ giả thiết có $\dfrac{1}{x} + \dfrac{1}{y} = \dfrac{1}{x^2} + \dfrac{1}{y^2} - \dfrac{1}{xy}$ (chia cả hai vế cho $x^2 y^2$). Suy ra $C = t^2$ và

$$\frac{1}{x} + \frac{1}{y} = \frac{1}{4}\left(\frac{1}{x} + \frac{1}{y}\right)^2 + \frac{3}{4}\left(\frac{1}{x} - \frac{1}{y}\right)^2 \ge \frac{1}{4}\left(\frac{1}{x} + \frac{1}{y}\right)^2$$

(đẳng thức xảy ra khi $x = y$)

$$\Rightarrow 4t \ge t^2 \Rightarrow 0 \le t \le 4 \text{ nên } t^2 \le 16.$$

Từ đó suy ra $C$ đạt GTLN bằng $16$ khi và chỉ khi $x = y = \dfrac{1}{2}$. $\square$

---

### Bài tập tự luyện

Các bạn hãy sử dụng phương pháp trên để giải các bài toán sau đây.

**Bài toán 1.** Cho $x, y, z$ là ba số thực dương thay đổi thoả mãn điều kiện $x + y + z \le \dfrac{20}{11}$. Tìm GTNN của biểu thức

$$T_1 = x + y + z + \frac{1}{x} + \frac{1}{y} + \frac{1}{z}.$$

**Bài toán 2.** Cho $x, y$ là hai số thực thay đổi thoả mãn điều kiện $2(x^2 + y^2) = xy + 1$. Tìm GTLN, GTNN của biểu thức

$$T_2 = 7(x^4 + y^4) + 4x^2 y^2.$$

**Bài toán 3.** Cho ba số thực $x, y, z$ thuộc đoạn $[a;\, b]$ với $0 < a < b$. Tìm GTLN của biểu thức

$$T_3 = (x + y + z)\left(\frac{1}{x} + \frac{1}{y} + \frac{1}{z}\right).$$
