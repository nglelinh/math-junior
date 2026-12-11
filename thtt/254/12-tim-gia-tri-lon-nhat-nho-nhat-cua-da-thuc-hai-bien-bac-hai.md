---
layout: thtt_article
title: "Tìm giá trị lớn nhất, nhỏ nhất của đa thức hai biến bậc hai"
slug: "12-tim-gia-tri-lon-nhat-nho-nhat-cua-da-thuc-hai-bien-bac-hai"
section: "Chuyên đề toán học"
author: "Trần Văn Vuông (Hà Nội)"
issue: 254
month: "08"
year: 1998
magazine_pages: "23–24, 18"
pages: "23–24, 18"
lang: vi
permalink: /thtt/254/12-tim-gia-tri-lon-nhat-nho-nhat-cua-da-thuc-hai-bien-bac-hai/
---

**Định nghĩa 1.** Biểu thức

$$f(x, y) = ax^2 + bxy + cy^2 + dx + ey + g \tag{1}$$

trong đó $a, b, c, d, e, g$ là những hằng số mà $a, b, c$ không đồng thời bằng $0$, còn $x, y$ là những biến số, được gọi là **đa thức hai biến bậc hai**. Tam thức bậc hai của một biến là trường hợp riêng của đa thức hai biến bậc hai.

Dưới đây ta quy ước gọi tắt đa thức hai biến bậc hai là đa thức.

**Định nghĩa 2.** Số $M$ được gọi là *giá trị lớn nhất* của đa thức $f(x, y)$ nếu có cặp giá trị $x_1, y_1$ sao cho với mọi cặp giá trị $x, y$ ta đều có

$$f(x, y) \le f(x_1, y_1) = M.$$

Khi đó ta kí hiệu $M = \max f(x, y)$.

Số $m$ được gọi là *giá trị nhỏ nhất* của đa thức $f(x, y)$ nếu có cặp giá trị $x_2, y_2$ sao cho với mọi cặp giá trị $x, y$ ta đều có $f(x, y) \ge f(x_2, y_2) = m$.

Khi đó ta kí hiệu $m = \min f(x, y)$.

**Mệnh đề 1.** *Nếu $f(x, y)$ là đa thức dạng $(1)$ thì với mọi cặp giá trị $x_0, y_0$ ta đều có*

$$f(x, y) - f(x_0, y_0) = a(x - x_0)^2 + b(x - x_0)(y - y_0) + c(y - y_0)^2 + (2ax_0 + by_0 + d)(x - x_0) + (bx_0 + 2cy_0 + e)(y - y_0).$$

Xin dành cho bạn đọc tự chứng minh mệnh đề này.

Đặt $\Delta = b^2 - 4ac$. Ba trường hợp có thể xảy ra.

### Trường hợp 1: $\Delta > 0$

Khi đó hệ phương trình

$$\begin{cases} 2ax + by + d = 0 \\ bx + 2cy + e = 0 \end{cases} \tag{2}$$

có nghiệm duy nhất

$$x_0 = \frac{2cd - be}{\Delta}, \qquad y_0 = \frac{2ae - bd}{\Delta}. \tag{3}$$

Với cặp giá trị $x_0, y_0$ ta có

$$f(x_0, y_0) = g + \frac{ae^2 - bde + cd^2}{\Delta}$$

và

$$f(x, y) - f(x_0, y_0) = a(x - x_0)^2 + b(x - x_0)(y - y_0) + c(y - y_0)^2. \tag{4}$$

Nếu $a \neq 0$ thì vì $\Delta > 0$ nên phương trình $at^2 + bt + c = 0$ có hai nghiệm phân biệt. Gọi hai nghiệm đó là $t_1, t_2$ thì $at^2 + bt + c = a(t - t_1)(t - t_2)$ nên

$$f(x, y) - f(x_0, y_0) = a\bigl[x - x_0 - t_1(y - y_0)\bigr]\bigl[x - x_0 - t_2(y - y_0)\bigr].$$

Nếu $A$ là số bất kì cho trước thì khi chọn

$$x = x_0 + \frac{Aat_1 - t_2}{a(t_1 - t_2)}; \qquad y = y_0 + \frac{Aa - 1}{a(t_1 - t_2)}$$

ta có ngay $f(x, y) - f(x_0, y_0) = A$.

Nếu $a = 0$ thì vì $\Delta = b^2 - 4ac = b^2 > 0$ nên $b \neq 0$ và

$$f(x, y) - f(x_0, y_0) = (y - y_0)\bigl[b(x - x_0) + c(y - y_0)\bigr].$$

Nếu $A$ là số bất kì cho trước thì khi chọn

$$x = x_0 + \frac{A - c}{b}, \qquad y = y_0 + 1,$$

ta có ngay $f(x, y) - f(x_0, y_0) = A$.

Như vậy, ta đã chứng minh được:

**Mệnh đề 2.** *Nếu $\Delta = b^2 - 4ac > 0$ thì đa thức $f(x, y)$ dạng $(1)$ không có $\max f(x, y)$ và cũng không có $\min f(x, y)$.*

### Trường hợp 2: $\Delta < 0$

Khi đó hệ phương trình $(2)$ vẫn có nghiệm duy nhất $(3)$ và với cặp giá trị $x_0, y_0$ đó ta vẫn có $(4)$.

Vì $\Delta = b^2 - 4ac < 0$ nên $4ac > b^2 \ge 0$ và do đó, $a, c$ cùng dấu.

- Nếu $a, c$ cùng dương thì

$$f(x, y) - f(x_0, y_0) = \left[\sqrt{a}(x - x_0) + \frac{b}{2\sqrt{a}}(y - y_0)\right]^2 - \frac{\Delta}{4a}(y - y_0)^2 \ge 0$$

với mọi cặp giá trị $x, y$; dấu bằng xảy ra khi và chỉ khi $x = x_0$ và $y = y_0$. Do đó $\min f(x, y) = f(x_0, y_0)$.

- Nếu $a, c$ cùng âm thì

$$f(x, y) - f(x_0, y_0) = -\left[\sqrt{-a}(x - x_0) - \frac{b}{2\sqrt{-a}}(y - y_0)\right]^2 - \frac{\Delta}{4a}(y - y_0)^2 \le 0$$

với mọi cặp giá trị $x, y$; dấu bằng xảy ra khi và chỉ khi $x = x_0$ và $y = y_0$. Do đó $\max f(x, y) = f(x_0, y_0)$.

Như vậy, ta đã chứng minh được:

**Mệnh đề 3.** *Nếu $\Delta = b^2 - 4ac < 0$ thì đa thức $f(x, y)$ dạng $(1)$ có $\min f(x, y) = g + \dfrac{ae^2 - bde + cd^2}{\Delta}$ khi $a, c$ cùng dương, $\max f(x, y) = g + \dfrac{ae^2 - bde + cd^2}{\Delta}$ khi $a, c$ cùng âm.*

Chú ý rằng $\min f(x, y)$ và $\max f(x, y)$ là giá trị $f(x_0, y_0)$, trong đó $(x_0, y_0)$ là nghiệm duy nhất của hệ phương trình $(2)$.

### Trường hợp 3: $\Delta = 0$

- Nếu $b \neq 0$ thì $4ac = b^2 > 0$ nên $a, c$ cùng dấu và

$$f(x, y) = a\left(x + \frac{b}{2a}y\right)^2 + d\left(x + \frac{b}{2a}y\right) + \frac{2ae - bd}{2a}y + g.$$

  - Nếu $2ae = bd$ thì $f(x, y)$ là tam thức bậc hai của một biến $t = x + \dfrac{b}{2a}y$ và

  $$\begin{aligned}
  \min f(x, y) &= f\left(x_1, -\frac{2ax_1 + d}{b}\right) = g - \frac{d^2}{4a} \quad \text{khi } a > 0, \\
  \max f(x, y) &= f\left(x_1, -\frac{2ax_1 + d}{b}\right) = g - \frac{d^2}{4a} \quad \text{khi } a < 0,
  \end{aligned}$$

  trong đó $x_1$ là giá trị tùy ý.

  Chú ý rằng vì $4ac = b^2 > 0$ nên điều kiện $2ae = bd$ tương đương với điều kiện $2cd = be$ và ta có $g - \dfrac{d^2}{4a} = g - \dfrac{e^2}{4c}$.

  - Nếu $2ae \neq bd$ (tương đương với $2cd \neq be$) thì $f(x, y)$ là tổng của một tam thức bậc hai của một biến $t = x + \dfrac{b}{2a}y$ và một đơn thức bậc nhất của biến $y$ nên không có $\max f(x, y)$ và không có $\min f(x, y)$.

- Nếu $b = 0$ thì $a = 0 \neq c$ hoặc $a \neq 0 = c$ (do giả thiết $b^2 = 4ac$ mà $a, b, c$ không đồng thời bằng $0$).

  - Nếu $a = 0 \neq c$ thì

  $$f(x, y) = cy^2 + dx + ey + g = c\left(y + \frac{e}{2c}\right)^2 + g - \frac{e^2}{4c} + dx$$

  nên

  $$\begin{aligned}
  \min f(x, y) &= f\left(x_1, -\frac{e}{2c}\right) = g - \frac{e^2}{4c} \quad \text{khi } c > 0,\; d = 0, \\
  \max f(x, y) &= f\left(x_1, -\frac{e}{2c}\right) = g - \frac{e^2}{4c} \quad \text{khi } c < 0,\; d = 0,
  \end{aligned}$$

  trong đó $x_1$ là giá trị tùy ý; không có $\max f(x, y)$, không có $\min f(x, y)$ khi $cd \neq 0$.

  - Nếu $a \neq 0 = c$ thì

  $$f(x, y) = ax^2 + dx + ey + g = a\left(x + \frac{d}{2a}\right)^2 + g - \frac{d^2}{4a} + ey$$

  nên

  $$\begin{aligned}
  \min f(x, y) &= f\left(-\frac{d}{2a}, y_1\right) = g - \frac{d^2}{4a} \quad \text{khi } a > 0,\; e = 0, \\
  \max f(x, y) &= f\left(-\frac{d}{2a}, y_1\right) = g - \frac{d^2}{4a} \quad \text{khi } a < 0,\; e = 0,
  \end{aligned}$$

  trong đó $y_1$ là giá trị tùy ý; không có $\max f(x, y)$, không có $\min f(x, y)$ khi $ae \neq 0$.

Như vậy, ta đã chứng minh được:

**Mệnh đề 4.** *Nếu $\Delta = b^2 - 4ac = 0$ thì đa thức $f(x, y)$ dạng $(1)$ có*

- *$\min f(x, y) = g - \dfrac{d^2}{4a}$ khi $a > 0,\; 2ae = bd$,*
- *$\max f(x, y) = g - \dfrac{d^2}{4a}$ khi $a < 0,\; 2ae = bd$,*
- *$\min f(x, y) = g - \dfrac{e^2}{4c}$ khi $c > 0,\; 2cd = be$,*
- *$\max f(x, y) = g - \dfrac{e^2}{4c}$ khi $c < 0,\; 2cd = be$,*
- *không có $\max f(x, y)$, không có $\min f(x, y)$ khi $2ae \neq bd$ hoặc khi $2cd \neq be$.*

### Ứng dụng

Ta hãy sử dụng các mệnh đề trên vào việc giải các bài toán sau đây.

**Bài toán 1.** Tìm giá trị lớn nhất, nhỏ nhất của đa thức

$$f(x, y) = 2x^2 - 3xy + y^2 + 5x - 7y + 1.$$

*Giải.* Vì $\Delta = (-3)^2 - 4 \cdot 2 \cdot 1 = 1 > 0$ nên không có $\max f(x, y)$, không có $\min f(x, y)$.

**Bài toán 2.** Tìm giá trị lớn nhất, nhỏ nhất của đa thức

$$f(x, y) = x^2 - 2xy + 3y^2 - 4x + 8y - 7.$$

*Giải.* Vì $\Delta = (-2)^2 - 4 \cdot 1 \cdot 3 = -8$ và $a = 1 > 0$ nên $\min f(x, y) = f(1, -1) = -13$.

**Bài toán 3.** Tìm giá trị lớn nhất, nhỏ nhất của đa thức

$$f(x, y) = -4x^2 + 12xy - 9y^2 - 4x + 6y + 8.$$

*Giải.* Vì $\Delta = 12^2 - 4(-4)(-9) = 0$ và $a = -4$, $2ae = bd = -48$ nên

$$\max f(x, y) = f\left(x_1, \frac{2x_1 + 1}{3}\right) = 9.$$

**Bài toán 4.** Chứng minh rằng với mọi $a, b$ thì

$$3a^2 + 4ab + 2b^2 + 2a + 3b + \frac{11}{8} \ge 0.$$

*Giải.* Đặt $f(a, b) = 3a^2 + 4ab + 2b^2 + 2a + 3b$ thì vì $\Delta = 4^2 - 4 \cdot 3 \cdot 2 < 0$ mà hệ số của $a^2$ là $3$ nên

$$\min f(a, b) = f\left(\frac{1}{2}, -\frac{5}{4}\right) = -\frac{11}{8}$$

và do đó $3a^2 + 4ab + 2b^2 + 2a + 3b + \dfrac{11}{8} \ge 0$.

**Bài toán 5.** Giải phương trình

$$5x^2 + 7xy + 3y^2 = 24x + 19y - 31.$$

*Giải.* Đặt $f(x, y) = 5x^2 + 7xy + 3y^2 - 24x - 19y + 31$ thì $\Delta = 7^2 - 4 \cdot 5 \cdot 3 < 0$, $a = 5$ nên $\min f(x, y) = f(1, 2) = 0$ và chỉ có cặp số duy nhất $(1, 2)$ để $f(1, 2) = \min f(x, y)$. Vậy phương trình đã cho có nghiệm duy nhất là $x = 1,\; y = 2$.

**Bài toán 6.** Chứng minh rằng với mọi cặp số $a, b$ cho trước luôn luôn tìm được số $c$ sao cho với mọi cặp số $x, y$ ta đều có

$$x^2 + 2y^2 + c \ge xy + ax + by.$$

*Giải.* Đặt $f(x, y) = x^2 + 2y^2 - xy - ax - by$ thì $\Delta = (-1)^2 - 4 \cdot 1 \cdot 2 < 0$ và hệ số của $x^2$ là $1$ nên

$$\min f(x, y) = -\frac{2a^2 + ab + b^2}{7}.$$

Chọn $c = \dfrac{2a^2 + ab + b^2}{7}$ thì $\min f(x, y) = -c$ nên $x^2 + 2y^2 - xy - ax - by \ge -c$ và do đó $x^2 + 2y^2 + c \ge xy + ax + by$.

**Bài toán 7.** Chứng minh rằng với mọi bộ ba số $a, b, c$ cho trước luôn luôn tìm được cặp số $x, y$ sao cho

$$x^2 + y^2 + a \le 3xy + bx + cy.$$

*Giải.* Đặt $f(x, y) = x^2 + y^2 - 3xy - bx - cy + a$ thì $\Delta = (-3)^2 - 4 \cdot 1 \cdot 1 = 5 > 0$ nên không có $\max f(x, y)$, không có $\min f(x, y)$ và do đó có cặp số $x, y$ sao cho $f(x, y) \le 0$. Với cặp số $x, y$ đó ta có $x^2 + y^2 + a \le 3xy + bx + cy$.

**Chú ý:** Vì trong chương trình phổ thông các bạn không được học các mệnh đề nêu trên cho nên việc vận dụng nội dung các mệnh đề đó vào giải các bài toán đã nêu chỉ giúp các bạn "đoán nhận nhanh" các kết quả cần tìm mà thôi.
