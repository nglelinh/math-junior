---
layout: thtt_article
title: "Giải phương trình bậc ba"
slug: "07-giai-phuong-trinh-bac-ba"
section: "Tìm hiểu sâu thêm toán học phổ thông"
author: "Quốc Trinh"
issue: 107
month: "3–4"
year: 1979
magazine_pages: "11–14"
lang: vi
permalink: /thtt/107/07-giai-phuong-trinh-bac-ba/
---

Trong chương trình đại số hiện nay ở trường phổ thông, các bạn có học cách giải các phương trình: bậc nhất, bậc hai và bậc bốn (loại phương trình trùng phương) và không được học cách giải phương trình bậc ba.

Tuy thế, gặp các phương trình bậc ba dạng không đầy đủ như $ax^3 + bx^2 + cx = 0$, $ax^3 + bx^2 = 0$, $ax^3 + cx = 0$ và $ax^3 + d = 0$ các bạn cũng có thể giải được. Thật vậy, ta phân tích như sau:

$$\begin{aligned}
ax^3 + bx^2 + cx = 0 &\quad \text{hay} \quad x(ax^2 + bx + c) = 0 \\
ax^3 + bx^2 = 0      &\quad \text{hay} \quad x(ax^2 + bx) = 0 \\
ax^3 + cx = 0        &\quad \text{hay} \quad x(ax^2 + c) = 0.
\end{aligned}$$

Sau đó, ta giải dễ dàng các phương trình tích này. Ở đây, chúng ta tìm cách giải phương trình bậc ba dạng tổng quát.

**Dạng tổng quát** của phương trình bậc ba là

$$ax^3 + bx^2 + cx + d = 0 \tag{1}$$

với $a, b, c, d$ là các số thực bất kỳ và $a \ne 0$.

Nếu chia cả hai vế của phương trình (1) cho $a \ne 0$ và đặt $b/a = r$, $c/a = s$, $d/a = t$ ta có **dạng thường** của phương trình bậc ba (1) là

$$x^3 + rx^2 + sx + t = 0. \tag{2}$$

Đặt $x = y - r/3$ ta có **dạng rút gọn** của phương trình bậc $3$ (1) là

$$y^3 + py + q = 0 \tag{3}$$

trong đó $p = s - r^2/3$, $q = 2r^3/27 - rs/3 + t$.

Ta lại đặt $y = u + v$ và thay $y$ bởi $u + v$ vào (3) thì có:

$$(u + v)^3 + p(u + v) + q = 0$$

hay

$$u^3 + v^3 + q + (u + v)(3uv + p) = 0. \tag{4}$$

Với phương trình này, ta có hai ẩn số mới là $u$ và $v$.

Ta chọn $u, v$ sao cho $3uv + p = 0$ thì số hạng cuối cùng của phương trình (4) cũng triệt tiêu và $u, v$ phải thỏa mãn hệ phương trình:

$$\begin{cases}
u^3 + v^3 = -q & (5) \\
uv = -p/3. & (6)
\end{cases}$$

Giải hệ này ta tìm được $u, v$ rồi sẽ tìm được nghiệm $y = u + v$ của phương trình (3).

Từ (5) ta có:

$$u^6 + 2u^3 v^3 + v^6 = q^2. \tag{7}$$

Từ (6) ta có:

$$4u^3 v^3 = -4(p/3)^3. \tag{8}$$

Từ (7) và (8) ta có:

$$(u^3 - v^3)^2 = q^2 + 4(p/3)^3$$

nên

$$u^3 - v^3 = \pm\sqrt{q^2 + 4(p/3)^3}. \tag{9}$$

Kết hợp (5) và (9) ta có hệ sau:

$$\begin{cases}
u^3 + v^3 = -q \\
u^3 - v^3 = \pm\sqrt{q^2 + 4(p/3)^3}.
\end{cases}$$

Từ đó

$$\begin{aligned}
u^3 &= -q/2 \pm \sqrt{(q/2)^2 + (p/3)^3}, \tag{10} \\
v^3 &= -q/2 \mp \sqrt{(q/2)^2 + (p/3)^3}. \tag{11}
\end{aligned}$$

Ta lại biết rằng: trong trường số phức khai căn bậc ba của $1$ ta được ba giá trị: $1$ và hai số phức liên hợp $(-1/2 + i\sqrt{3}/2)$ và $(-1/2 - i\sqrt{3}/2)$.

Tổng quát, khai căn bậc ba một số phức $A$, ta được ba giá trị: ngoài giá trị $x_1$ còn có hai giá trị nữa dạng $e_2 x_1$ và $e_3 x_1$, mà $e_2 = -1/2 + i\sqrt{3}/2$ và $e_3 = -1/2 - i\sqrt{3}/2$.

Do đó, từ (10) ta có ba giá trị của $u$ là:

$$u_1 = \sqrt[3]{-q/2 + \sqrt{(q/2)^2 + (p/3)^3}}, \quad u_2 = u_1 e_2 \quad \text{và} \quad u_3 = u_1 e_3.$$

Từ (11), ta có ba giá trị của $v$ là:

$$v_1 = \sqrt[3]{-q/2 - \sqrt{(q/2)^2 + (p/3)^3}}, \quad v_2 = v_1 e_2 \quad \text{và} \quad v_3 = v_1 e_3.$$

Trên kia ta đã đặt $y = u + v$.

Với $y = u_i + v_j$ (mà $i = 1, 2, 3$; $j = 1, 2, 3$) thì có đến $9$ giá trị của $y$. Nhưng $u_i$ và $v_j$ còn phải thỏa mãn điều kiện $u_i v_j = -p/3$ nữa nên $y$ chỉ lấy được ba giá trị thôi. Đó là các giá trị:

$$y_1 = u_1 + v_1, \quad y_2 = u_2 + v_3 \quad \text{và} \quad y_3 = u_3 + v_2$$

(do $u_i v_j = -p/3$ nên ngoài $u_1 v_1$ chỉ có $u_2 v_3$ và $u_3 v_2$ thỏa mãn nó, vì $e_2 e_3 = (-1/2 + i\sqrt{3}/2)\times(-1/2 - i\sqrt{3}/2) = 1/4 + 3/4 = 1$).

### 1) Trường hợp $(q/2)^2 + (p/3)^3 > 0$

Với điều kiện $(q/2)^2 + (p/3)^3 > 0$, phương trình $y^3 + py + q = 0$ có một nghiệm thực:

$$y_1 = \sqrt[3]{-q/2 + \sqrt{(q/2)^2 + (p/3)^3}} + \sqrt[3]{-q/2 - \sqrt{(q/2)^2 + (p/3)^3}} \tag{*}$$

và hai nghiệm ảo liên hợp là:

$$\begin{aligned}
y_2 &= u_1 e_2 + v_1 e_3 = -\frac{u_1 + v_1}{2} + \frac{u_1 - v_1}{2} i\sqrt{3}, \tag{**} \\
y_3 &= u_1 e_3 + v_1 e_2 = -\frac{u_1 + v_1}{2} - \frac{u_1 - v_1}{2} i\sqrt{3}. \tag{***}
\end{aligned}$$

### 2) Trường hợp $(q/2)^2 + (p/3)^3 = 0$

Khi $(q/2)^2 + (p/3)^3 = 0$ thì $u_1 = v_1$ và

$$y_1 = 2\sqrt[3]{-q/2},$$

còn $y_2$ và $y_3$ thì bằng nhau và ta có nghiệm kép là:

$$y_2 = y_3 = -\frac{u_1 + v_1}{2} = -\sqrt[3]{-q/2}.$$

**Ví dụ 1.** Giải phương trình

$$x^3 - 9x^2 + 36x - 80 = 0.$$

Ở đây là phương trình bậc ba dạng thường $x^3 + rx^2 + sx + t = 0$ mà $r = -9$, $s = 36$, $t = -80$.

Ta đặt $x = y - r/3$ để đưa (1) về dạng rút gọn $y^3 + py + q = 0$ với $p = s - r^2/3$, $q = 2r^3/27 - rs/3 + t$.

Thay các giá trị của $r, s, t$ vào ta có $p = 9$, $q = -26$. Vậy phương trình tương đương với

$$y^3 + 9y - 26 = 0.$$

Lập $(q/2)^2 + (p/3)^3 = 196 = 14^2 > 0$. Vậy phương trình có nghiệm thực là:

$$\begin{aligned}
y_1 &= \sqrt[3]{-q/2 + \sqrt{(q/2)^2 + (p/3)^3}} + \sqrt[3]{-q/2 - \sqrt{(q/2)^2 + (p/3)^3}} \\
    &= \sqrt[3]{13 + 14} + \sqrt[3]{13 - 14} = 3 + (-1) = 2.
\end{aligned}$$

*(Từ đó $x_1 = y_1 + 3 = 5$.)* Nếu muốn lấy cả hai nghiệm ảo nữa thì dựa vào (\*\*) (\*\*\*) mà tính tiếp.

**Ví dụ 2.** Giải phương trình

$$y^3 - 15y - 126 = 0.$$

Phương trình bậc ba này thuộc dạng rút gọn $y^3 + py + q = 0$ trong đó $p = -15$, $q = -126$, $(q/2)^2 + (p/3)^3 > 0$.

Thay giá trị của $p$ và $q$ vào các công thức (\*), (\*\*), (\*\*\*) ta tính được ba nghiệm của phương trình:

Nghiệm thực là:

$$y_1 = \sqrt[3]{63 + \sqrt{63^2 - 5^3}} + \sqrt[3]{63 - \sqrt{63^2 - 5^3}} = \sqrt[3]{125} + \sqrt[3]{1} = 5 + 1 = 6.$$

Hai nghiệm ảo là:

$$\begin{aligned}
y_2 &= -\frac{5 + 1}{2} + \frac{5 - 1}{2} i\sqrt{3} = -3 + 2i\sqrt{3}, \\
y_3 &= -\frac{5 + 1}{2} - \frac{5 - 1}{2} i\sqrt{3} = -3 - 2i\sqrt{3}.
\end{aligned}$$

### 3) Trường hợp $(q/2)^2 + (p/3)^3 < 0$

Nếu $(q/2)^2 + (p/3)^3 < 0$ ta sử dụng phương pháp giải mà nhà toán học F. Viét đã dùng năm 1600. Vì $(q/2)^2 + (p/3)^3 < 0$ nên $p < 0$. Ta đặt $p = -p'$ thì $p' > 0$, nên phương trình bậc ba dạng rút gọn $y^3 + py + q = 0$ trở thành

$$y^3 - p'y + q = 0 \quad (\text{mà } p'^3/27 - q^2/4 > 0).$$

Lũy thừa bậc ba của $u_1$ (và tương tự của $v_1$) là

$$u_1^3 = -q/2 \pm \sqrt{-p'^3/27 + q^2/4} = -q/2 \pm i\sqrt{p'^3/27 - q^2/4}.$$

Đó là giá trị ảo mà ta có thể biến đổi ra dạng lượng giác:

$$-q/2 \pm i\sqrt{p'^3/27 - q^2/4} = r(\cos\varphi \pm i\sin\varphi),$$

trong đó

$$r = \sqrt{p'^3/27}, \qquad \cos\varphi = \frac{-q/2}{\sqrt{p'^3/27}}, \qquad \sin\varphi = \frac{\sqrt{p'^3/27 - q^2/4}}{\sqrt{p'^3/27}}.$$

Nhờ công thức Moa-vrơ ta tính được $u_1$:

$$\begin{aligned}
u_1 &= \sqrt[3]{r}\bigl[\cos(\varphi/3 + k\cdot 360^\circ/3) \pm i\sin(\varphi/3 + k\cdot 360^\circ/3)\bigr] \\
    &= \sqrt[3]{r}\bigl[\cos(\varphi/3 + k\cdot 120^\circ) \pm i\sin(\varphi/3 + k\cdot 120^\circ)\bigr]
\end{aligned}$$

nên với $k = 0$ thì

$$u_1 = \sqrt[3]{r}\left(\cos\frac{\varphi}{3} \pm i\sin\frac{\varphi}{3}\right) \quad \text{và} \quad v_1 = \sqrt[3]{r}\left(\cos\frac{\varphi}{3} \mp i\sin\frac{\varphi}{3}\right).$$

Do đó:

$$y_1 = u_1 + v_1 = 2\sqrt[3]{r}\cos\frac{\varphi}{3}.$$

Ta tính tiếp được:

- với $k = 1$, $y_2 = 2\sqrt[3]{r}\cos(\varphi/3 + 120^\circ)$,
- với $k = 2$, $y_3 = 2\sqrt[3]{r}\cos(\varphi/3 + 240^\circ)$.

**Ví dụ 3.** Giải phương trình

$$y^3 - 981y - 11340 = 0.$$

Phương trình này thuộc dạng phương trình bậc ba rút gọn $y^3 + py + q = 0$ mà $p = -981$, $q = -11340$.

Lập $(q/2)^2 + (p/3)^3 = (-5670)^2 + (-327)^3 < 0$. Phương trình có ba nghiệm thực được tính theo các công thức:

$$\begin{aligned}
y_1 &= 2\sqrt[3]{r}\cos\frac{\varphi}{3}, \tag{1} \\
y_2 &= 2\sqrt[3]{r}\cos\left(\frac{\varphi}{3} + 120^\circ\right), \tag{2} \\
y_3 &= 2\sqrt[3]{r}\cos\left(\frac{\varphi}{3} + 240^\circ\right). \tag{3}
\end{aligned}$$

(Ở đây ta tính $\varphi$ theo độ).

Ta tính $r$ và $\cos\varphi$:

$$r = \sqrt{p'^3/27} \quad \text{mà } p' = -p = 981 \text{ nên } r = \sqrt{981^3/27} = \sqrt{327^3},$$

$$\cos\varphi = \frac{-q/2}{\sqrt{p'^3/27}} = \frac{5670}{\sqrt{327^3}}.$$

Ta được: $\varphi \approx 16^\circ 30'$ (số đã làm tròn). Vậy $\varphi/3 \approx 5^\circ 30'$.

Lôgarit hóa các biểu thức (1), (2), (3) ta tính được $y_1 \approx 36$, $y_2 \approx -21$, $y_3 \approx -15$.

### Bảng tổng kết: Phương trình bậc ba

| Dạng / Điều kiện | Phương trình / Công thức nghiệm | Hệ số / Ghi chú |
| --- | --- | --- |
| **Dạng tổng quát** | $ax^3 + bx^2 + cx + d = 0$ | $a \ne 0$ |
| **Dạng thường** | $x^3 + rx^2 + sx + t = 0$ | $r = b/a,\; s = c/a,\; t = d/a$ |
| **Dạng rút gọn** | $y^3 + py + q = 0$ | $p = s - r^2/3,\; q = 2r^3/27 - rs/3 + t$ |
| **$(q/2)^2 + (p/3)^3 > 0$** | $u_1 = \sqrt[3]{-q/2 + \sqrt{(q/2)^2 + (p/3)^3}}$, $v_1 = \sqrt[3]{-q/2 - \sqrt{(q/2)^2 + (p/3)^3}}$; $y_1 = u_1 + v_1$; $y_{2,3} = -\dfrac{u_1 + v_1}{2} \pm \dfrac{u_1 - v_1}{2}i\sqrt{3}$ | $y_1$ nghiệm thực; $y_2, y_3$ hai nghiệm ảo liên hợp |
| **$(q/2)^2 + (p/3)^3 = 0$** | $y_1 = 2\sqrt[3]{-q/2}$, $y_{2,3} = -\sqrt[3]{-q/2}$ | $3$ nghiệm thực (có nghiệm kép) |
| **$(q/2)^2 + (p/3)^3 < 0$** | $r = \sqrt{-p^3/27}$, $\cos\varphi = \dfrac{-q/2}{\sqrt{-p^3/27}}$; $y_1 = 2\sqrt[3]{r}\cos\dfrac{\varphi}{3}$, $y_2 = 2\sqrt[3]{r}\cos\left(\dfrac{\varphi}{3} + 120^\circ\right)$, $y_3 = 2\sqrt[3]{r}\cos\left(\dfrac{\varphi}{3} + 240^\circ\right)$ | $3$ nghiệm thực phân biệt |

Chú ý rằng với phương trình bậc ba dạng thường $x^3 + rx^2 + sx + t = 0$, ta có **công thức Viét** để kiểm tra lại các nghiệm $x_1, x_2, x_3$:

$$\begin{aligned}
x_1 + x_2 + x_3 &= -r \\
x_1 x_2 + x_2 x_3 + x_3 x_1 &= s \\
x_1 x_2 x_3 &= -t.
\end{aligned}$$
