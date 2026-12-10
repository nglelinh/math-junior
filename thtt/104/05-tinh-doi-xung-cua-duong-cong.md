---
layout: thtt_article
title: "Phương pháp chung khảo sát tính đối xứng của đường cong"
slug: "05-tinh-doi-xung-cua-duong-cong"
section: "Tìm hiểu sâu thêm Toán học phổ thông"
author: "Nguyễn Văn Chân"
issue: 104
month: 10
year: 1978
magazine_pages: "10–12"
lang: vi
permalink: /thtt/104/05-tinh-doi-xung-cua-duong-cong/
---

Trong chương trình Đại số lớp 10, muốn tìm tâm hoặc trục đối xứng của đường cong, ta thường phải phác họa đồ thị để đoán nhận (dựa vào các nhận xét: giao của hai đường tiệm cận có thể là tâm đối xứng, trục đối xứng thường đi qua điểm cực trị,...) và sau đó chứng minh bằng cách chuyển gốc tọa độ đến vị trí thích hợp để nhận được những hàm lẻ hoặc chẵn. Vấn đề này có thể khảo sát chặt chẽ và dưới một dạng chung hơn như sau đây.

## Định nghĩa

Điểm $I$ (đường thẳng $l$) gọi là tâm (trục) đối xứng (viết tắt là t.đ.x hoặc tr.đ.x) của đường cong $(c)$ khi và chỉ khi với mỗi điểm $M$ thuộc $(c)$ ta đều có điểm $N$ đối xứng với $M$ qua $I$ (qua $l$) cũng thuộc $(c)$.

## Tâm đối xứng

Giả sử phương trình của $(c)$ là $y = f(x)$, $x \in D_f$ (miền xác định của hàm $f(x)$). Như vậy điểm $I(x_0, y_0)$ là t.đ.x. của $(c)$ khi và chỉ khi với mọi điểm $(x, y)$ mà $y = f(x)$, ta đều có điểm $(\bar{x}, \bar{y})$ đối xứng với $(x, y)$ qua $I$ cũng thỏa mãn $\bar{y} = f(\bar{x})$. Nhưng $\bar{x} + x = 2x_0$, $\bar{y} + y = 2y_0$. Do đó ta có $2y_0 - y = f(2x_0 - x)$ hay:

$$2y_0 - f(x) = f(2x_0 - x) \quad \text{với mọi } x \in D_f. \tag{1}$$

Đây chính là *điều kiện cần và đủ để điểm $(x_0, y_0)$ là t.đ.x. của đường cong $y = f(x)$*.

Ví dụ với $f(x) = P(x)/Q(x)$, trong đó $P(x), Q(x)$ là các đa thức, $(1)$ sẽ có dạng:

$$2y_0 Q(x)Q(2x_0 - x) - P(x)Q(2x_0 - x) - Q(x)P(2x_0 - x) = 0 \tag{2}$$

với mọi $x$ sao cho $Q(x) \neq 0$.

Vế trái của $(2)$ là một đa thức với các hệ số nói chung phụ thuộc vào $x_0, y_0$. Cho tất cả các hệ số này bằng không, ta sẽ biết được đường cong đã cho có t.đ.x. hay không và nếu có thì sẽ tìm được tọa độ các t.đ.x. đó.

### Ví dụ 1
Chứng minh rằng t.đ.x. của đường cong phải nằm trên các đường tiệm cận xiên và ngang của nó.

*Chứng minh.* Giả sử đường cong $y = f(x)$ có tiệm cận $(\Delta)$ (xiên hoặc ngang) $y = ax + b$ và t.đ.x. $(x_0, y_0)$. Từ $(1)$ ta có

$$2y_0 - f(x) + ax + b = f(2x_0 - x) - a(2x_0 - x) - b + 2ax_0 + 2b.$$

Khi $x \to \infty$ ta có $f(x) - ax - b \to 0$ và vì khi đó $2x_0 - x \to \infty$ nên ta cũng có $f(2x_0 - x) - a(2x_0 - x) - b \to 0$.

Như vậy cho $x \to \infty$ ta được $2y_0 = 2ax_0 + 2b$ hay $y_0 = ax_0 + b$, tức là $(x_0, y_0) \in (\Delta)$ (đpcm).

*Chú ý.* Tiệm cận ta xét ở đây là tiệm cận hai chiều, tức là khi $x \to +\infty$ cũng như khi $x \to -\infty$ ta đều có $f(x) - ax - b \to 0$. Nếu xét cả tiệm cận một chiều thì kết luận trên có thể không đúng. Ví dụ t.đ.x. $(0, 0)$ của đường cong $y = \operatorname{arctg} x$ không nằm trên các đường tiệm cận ngang một chiều $y = \pm \pi/2$ của nó.

Từ $(1)$ cũng suy ra rằng, nếu $(x_0, y_0)$ là t.đ.x. và $x = x_1$ là tiệm cận (đứng) của $(c)$ thì $x = 2x_0 - x_1$ cũng là tiệm cận (đứng) của $(c)$.

### Ví dụ 2
Chứng minh rằng giao điểm hai đường tiệm cận của đường cong $y = \dfrac{ax^2 + bx + c}{x - d}$ (với $ad^2 + bd + c \neq 0$) là t.đ.x. duy nhất của nó.

Ở đây $(1)$ có dạng:

$$2y_0 - \frac{ax^2 + bx + c}{x - d} = \frac{a(2x_0 - x)^2 + b(2x_0 - x) + c}{2x_0 - x - d}$$

hay

$$(2y_0 x - 2y_0 d)(2x_0 - x - d) - (ax^2 + bx + c)(2x_0 - x - d) = (x - d)(ax^2 + 4ax_0^2 - 4ax_0 x + 2bx_0 - bx + c), \quad \forall x \neq d.$$

Sau khi triển khai và đồng nhất các hệ số cùng bậc, ta sẽ đi đến các điều kiện:

$$\begin{cases}
y_0 = ax_0 + b + ad \\
(d^2 - 2dx_0)y_0 = cx_0 - cd - bdx_0 - 2adx_0^2.
\end{cases}$$

Từ đây (với điều kiện $ad^2 + bd + c \neq 0$) sẽ suy ra

$$x_0 = d, \qquad y_0 = 2ad + b.$$

Đây chính là giao điểm hai đường tiệm cận $x = d$ và $y = ax + ad + b$.

*Chú ý.* Đối với một đường cong bất kỳ, không phải lúc nào giao của hai đường tiệm cận cũng là t.đ.x. Ví dụ muốn cho giao điểm $(1, a)$ hoặc $(-1, a)$ hai đường tiệm cận của đường cong $y = \dfrac{ax^2 + bx + c}{x^2 - 1}$ là t.đ.x. của nó, cần và đủ là $a - b + c = 0$ (hoặc $a + b + c = 0$). Các bạn hãy tự kiểm tra điều đó.

### Ví dụ 3
Chứng minh rằng điểm uốn của đường cong bậc ba $y = ax^3 + bx^2 + cx + d$, $a \neq 0$, là t.đ.x. duy nhất của nó.

Ở đây $(1)$ sẽ có dạng

$$2y_0 - (ax^3 + bx^2 + cx + d) = a(2x_0 - x)^3 + b(2x_0 - x)^2 + c(2x_0 - x) + d.$$

Sau khi khai triển và đồng nhất các số hạng cùng bậc, ta sẽ tìm ra

$$x_0 = -\frac{b}{3a}, \qquad y_0 = 4ax_0^3 + 2bx_0^2 + cx_0 + d.$$

Có thể thử lại rằng như vậy $y_0 = ax_0^3 + bx_0^2 + cx_0 + d$, tức là $(x_0, y_0)$ trùng với điểm uốn.

## Trục đối xứng

Trước hết ta tìm tọa độ $(x_2, y_2)$ của điểm $N$ đối xứng với điểm $M(x_1, y_1)$ qua đường thẳng $(l)\; y = ax + b$, $a \neq 0$.

Phương trình đường thẳng qua $M$ và vuông góc với $(l)$ là

$$y - y_1 = -\frac{1}{a}(x - x_1)$$

đường thẳng này cắt $(l)$ tại điểm có tọa độ

$$x_0 = \frac{x_1 + ay_1 - ab}{a^2 + 1}, \qquad y_0 = \frac{ax_1 + a^2 y_1 + b}{a^2 + 1}.$$

Đây chính là điểm giữa của đoạn $MN$. Do đó

$$\begin{aligned}
x_2 &= 2x_0 - x_1 = \frac{(1 - a^2)x_1 + 2ay_1 - 2ab}{a^2 + 1}, \\
y_2 &= 2y_0 - y_1 = \frac{(a^2 - 1)y_1 + 2ax_1 + 2b}{a^2 + 1}.
\end{aligned} \tag{3}$$

Theo định nghĩa, $(l)$ là tr.đ.x. của đường cong $y = f(x)$ khi và chỉ khi với mọi điểm $(x_1, y_1)$ mà $y_1 = f(x_1)$ ta đều có $y_2 = f(x_2)$, mà $x_2$ và $y_2$ thì tính theo $x_1, y_1$ qua các công thức $(3)$. Nói cách khác

$$\frac{(a^2 - 1)f(x) + 2(ax + b)}{a^2 + 1} = f\!\left(\frac{(1 - a^2)x + 2af(x) - 2ab}{a^2 + 1}\right) \tag{4}$$

với mọi $x$ thuộc $D_f$.

Ví dụ đường cong $y = f(x)$ muốn nhận đường thẳng $y = x$ (hoặc $y = -x$) làm tr.đ.x. thì cần và đủ là

$$x = f(f(x)) \quad \text{hoặc tương ứng} \quad -x = f(-f(x)), \quad \forall x \in D_f.$$

Trong trường hợp tr.đ.x. đứng, ta có công thức đơn giản hơn nhiều: Điều kiện cần và đủ để đường thẳng $x = x_0$ là tr.đ.x. (đứng) của đường $y = f(x)$ là

$$f(x) = f(2x_0 - x), \quad \forall x \in D_f. \tag{5}$$

### Ví dụ 4
Chứng minh rằng nếu đường cong $(c)\; y = f(x)$ có tr.đ.x. xiên $(l)\; y = ax + b$ cắt $(c)$ ở $P(x_0, y_0)$ thì tiếp tuyến của $(c)$ ở $P$ phải trùng hoặc vuông góc với $(l)$ (giả sử $f'(x_0)$ có).

*Chứng minh.* Ta có $f'(x_0) = \displaystyle\lim_{x \to x_0} \frac{f(x) - f(x_0)}{x - x_0}$.

Xét điểm $(\bar{x}, \bar{y})$ đối xứng với $(x, y)$, $y = f(x)$ qua $(l)$. Vì $(l)$ là tr.đ.x. của $(c)$ nên $\bar{y} = f(\bar{x})$ và do đó ($\bar{x} \to x_0$ khi $x \to x_0$):

$$f'(x_0) = \lim_{x \to x_0} \frac{\bar{y} - f(x_0)}{\bar{x} - x_0}.$$

Nhưng $\bar{x}, \bar{y}$ tính qua $x, y = f(x)$ theo các công thức $(3)$. Vì vậy ta có

$$\begin{aligned}
f'(x_0) &= \lim_{x \to x_0} \frac{\dfrac{(a^2 - 1)f(x) + 2(ax + b)}{a^2 + 1} - f(x_0)}{\dfrac{(1 - a^2)x + 2af(x) - 2ab}{a^2 + 1} - x_0} \\
&= \lim_{x \to x_0} \frac{a^2[f(x) - f(x_0)] + 2ax + 2b - f(x) - f(x_0)}{x - x_0 - a^2(x + x_0) + 2af(x) - 2ab}.
\end{aligned}$$

Lưu ý là $f(x_0) = ax_0 + b$, từ đây ta được

$$\begin{aligned}
f'(x_0) &= \lim_{x \to x_0} \frac{(a^2 - 1)[f(x) - f(x_0)] + 2a(x - x_0)}{(1 - a^2)(x - x_0) + 2a[f(x) - f(x_0)]} \\
&= \frac{(a^2 - 1)f'(x_0) + 2a}{1 - a^2 + 2af'(x_0)}.
\end{aligned}$$

Từ đây rút ra $f'(x_0) = a$ hoặc $f'(x_0) = -\dfrac{1}{a}$ (đpcm).

Ví dụ đường thẳng vừa là tr.đ.x. vừa là tiếp tuyến (tại bất cứ điểm nào) của chính nó, đồng thời bất kỳ đường thẳng nào vuông góc với nó cũng là tr.đ.x. của nó.

Dựa vào $(5)$ các bạn sẽ thấy ngay là: Nếu đường cong $y = f(x)$ có tr.đ.x. đứng cắt nó ở $(x_0, y_0)$ thì $f'(x_0) = 0$. Thật vậy:

$$f'(x_0) = \lim_{x \to x_0} \frac{f(x) - f(x_0)}{x - x_0} = \lim_{x \to x_0} \frac{f(2x_0 - x) - f(x_0)}{-[(2x_0 - x) - x_0]} = -f'(x_0).$$

Hơn nữa, nếu $(x_1, 0)$ và $(\bar{x}_1, 0)$ là hai điểm đối xứng nhau qua $(x_0, 0)$ thì vì

$$\frac{f(\bar{x}) - f(\bar{x}_1)}{\bar{x} - \bar{x}_1} = \frac{f(x) - f(x_1)}{(2x_0 - x) - (2x_0 - x_1)} = -\frac{f(x) - f(x_1)}{x - x_1}$$

nên $f'(\bar{x}_1) = -f'(x_1)$, tức là đạo hàm bậc nhất đổi chiều khi qua $x_0$. Như vậy ở đây $f(x)$ phải có cực trị.

### Ví dụ 5
Tìm $m, n, p, q$ ($pq \neq 0$) để đường $(c)\; y = \dfrac{mx + n}{px + q}$ nhận đường thẳng $y = 2x$ làm tr.đ.x.

Ở đây $a = 2, b = 0$ nên $(4)$ có dạng

$$\frac{3f(x) + 4x}{5} = f\!\left(\frac{4f(x) - 3x}{5}\right).$$

Thay $f(x) = \dfrac{mx + n}{px + q}$, ta được (chỉ viết các số hạng với số mũ cao nhất):

$$\frac{4px^2 + \dots}{5px + 5q} = \frac{-3mpx^2 + \dots}{-3p^2 x^2 + \dots}.$$

Như vậy $-12p^3 x^4 + \dots = -15mp^2 x^3 + \dots$. Suy ra $p = 0$, tức là $(c)$ phải là đường thẳng $y = mx/q + n/q$. Do đó muốn có đường thẳng $y = 2x$ là tr.đ.x. thì phải có $m/q = 2, n = 0$ hoặc $m/q = -1/2$ ($n$ bất kỳ).
