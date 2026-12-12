---
layout: thtt_article
title: "Điều thú vị từ tính chất của hàm số bậc nhất"
slug: "03-dieu-thu-vi-tu-tinh-chat-cua-ham-so-bac-nhat"
section: "Dành cho Trung học cơ sở"
author: "Hoàng Sỹ Luyện (HV Cao học Toán K19, ĐH Vinh, Nghệ An)"
issue: 423
month: "09"
year: 2012
magazine_pages: "2–4"
pages: "2–4"
lang: vi
permalink: /thtt/423/03-dieu-thu-vi-tu-tinh-chat-cua-ham-so-bac-nhat/
---

Hai tính chất (TC) của hàm số bậc nhất sau hầu như ít được quan tâm trong việc giải toán. Chúng ta thử tìm tòi, sáng tạo để vận dụng chúng vào giải một số bài toán.

## 1. Tính chất

Cho hàm số bậc nhất $f(x) = ax + b \; (a \ne 0)$.

- **TC1.** Khi $a > 0$ hàm số luôn đồng biến; khi $a < 0$ hàm số luôn nghịch biến.
- **TC2.** Đồ thị của hàm số là một đường thẳng cắt trục $Ox$ tại điểm $\left(-\dfrac{b}{a}; 0\right)$ và cắt trục $Oy$ tại điểm $(0; b)$.

Do đó nếu xét trên đoạn $[\alpha; \beta]$ thì đồ thị của nó là một đoạn thẳng có hai đầu mút là $(\alpha; f(\alpha))$ và $(\beta; f(\beta))$.

Từ đó suy ra với mọi $x \in [\alpha; \beta]$ thì

$$f(x) \ge 0 \Leftrightarrow \begin{cases} f(\alpha) \ge 0 \\ f(\beta) \ge 0 \end{cases}, \qquad f(x) \le 0 \Leftrightarrow \begin{cases} f(\alpha) \le 0 \\ f(\beta) \le 0. \end{cases}$$

## 2. Vận dụng giải toán

**Thí dụ 1.** *Chứng minh rằng với mọi $m \le -2$ thì $x^2 - (2m+1)x + 3m + 2 \le 0$ với mọi $x \in [-4; 1]$.*

**Lời giải.** Ta có

$$x^2 - (2m+1)x + 3m + 2 \le 0 \Leftrightarrow f(m) = (-2x+3)m + x^2 - x + 2 \le 0.$$

Ta thấy $f(m)$ là hàm số bậc nhất có hệ số của $m$ là $-2x + 3 > 0$ (do $x \in [-4; 1]$). Theo TC1 thì $f(m)$ là hàm đồng biến nên $f(m) \le f(-2)$ với mọi $m \le -2$. Tức là

$$x^2 - (2m+1)x + 3m + 2 \le (-2x+3)\cdot(-2) + x^2 - x + 2 = x^2 + 3x - 4 = (x+1)(x-4) \le 0$$

(do $-4 \le x \le 1$). $\blacksquare$

---

**Thí dụ 2.** *Chứng minh rằng với mọi $m \le 1$ thì $x^2 - 2(3m-1)x + m + 3 \ge 0$ với mọi $x \ge 1$.*

**Lời giải.** Ta có

$$x^2 - 2(3m-1)x + m + 3 \ge 0 \Leftrightarrow f(m) = (-6x+1)m + x^2 + 2x + 3 \ge 0.$$

Ta thấy $f(m)$ là hàm số bậc nhất có hệ số của $m$ là $-6x + 1 < 0$ (do $x \ge 1$). Theo TC1 thì $f(m)$ là hàm nghịch biến $\Rightarrow f(m) \ge f(1)$ với mọi $m \le 1$. Tức là

$$x^2 - 2(3m-1)x + m + 3 \ge (x-2)^2 \ge 0$$

(đúng với mọi $x \ge 1$). Vậy là ta giải quyết xong bài toán. $\blacksquare$

---

**Thí dụ 3.** *Cho $x, y, z \in [0; 2]$. Chứng minh rằng $2(x+y+z) - (xy+yz+zx) \le 4$.*

**Lời giải.** Ta có

$$2(x+y+z) - (xy+yz+zx) \le 4 \Leftrightarrow f(x) = (2 - y - z)x + 2(y+z) - yz - 4 \le 0.$$

- Nếu $y + z = 2$ thì BĐT cần chứng minh trở thành $-yz \le 0$ (đúng vì $y \ge 0, z \ge 0$).
- Nếu $y + z \ne 2$ thì $f(x)$ là hàm số bậc nhất. Theo TC2 thì để chứng minh $f(x) \le 0$ với mọi $x \in [0; 2]$ ta chỉ cần chứng minh $f(0) \le 0$ và $f(2) \le 0$.

Dễ thấy $f(0) = -(2-y)(2-z) \le 0$ (vì $y \le 2, z \le 2$) và $f(2) = -yz \le 0$ (vì $y \ge 0, z \ge 0$). $\blacksquare$

---

**Thí dụ 4.** *(IMO 1984)* *Cho $\begin{cases} x \ge 0, y \ge 0, z \ge 0 \\ x + y + z = 1. \end{cases}$ Chứng minh rằng $0 \le xy + yz + zx - 2xyz \le \dfrac{7}{27}$.*

**Lời giải.** Từ giả thiết có $x, y, z \in [0; 1]$, suy ra

$$xy + yz + zx - 2xyz = xy + yz(1-x) + zx(1-y) \ge 0.$$

Cũng từ giả thiết và BĐT Cauchy ta suy ra

$$yz \le \frac{(y+z)^2}{4} = \frac{(1-x)^2}{4}.$$

Ta cần chứng minh

$$xy + yz + zx - 2xyz \le \frac{7}{27} \Leftrightarrow f(yz) = (1 - 2x)yz + x(1-x) - \frac{7}{27} \le 0.$$

- Nếu $x = \dfrac{1}{2}$ thì $f(yz) = -\dfrac{1}{108} \le 0$ (hiển nhiên đúng).
- Nếu $x \ne \dfrac{1}{2}$ thì $f(yz)$ là hàm số bậc nhất. Theo TC2, để chứng minh $f(yz) \le 0$ ta chỉ cần chứng minh $f(0) \le 0$ và $f\!\left(\dfrac{(1-x)^2}{4}\right) \le 0$. Thật vậy:

$$f(0) = x(1-x) - \frac{7}{27} = -\left(x - \frac{1}{2}\right)^2 - \frac{1}{108} < 0$$

và

$$f\!\left(\frac{(1-x)^2}{4}\right) = (1-2x)\cdot\frac{(1-x)^2}{4} + x(1-x) - \frac{7}{27} = -\frac{1}{108}(6x+1)(3x-1)^2 \le 0 \quad (\text{do } 0 \le x \le 1).$$

Vậy trong hai trường hợp ta đều có $f(yz) \le 0$ (đpcm). $\blacksquare$

---

**Thí dụ 5.** *Cho $\begin{cases} x \ge 0, y \ge 0, z \ge 0 \\ x + y + z = 3. \end{cases}$ Chứng minh $x^2 + y^2 + z^2 + xyz \ge 4$.*

**Lời giải.** Từ giả thiết có $x, y, z \in [0; 3]$ và $yz \le \dfrac{(y+z)^2}{4} = \dfrac{(3-x)^2}{4}$. Ta cần chứng minh

$$\begin{aligned}
x^2 + y^2 + z^2 + xyz \ge 4 &\Leftrightarrow x^2 + (y+z)^2 - 2yz + xyz - 4 \ge 0 \\
&\Leftrightarrow x^2 + (3-x)^2 - 2yz + xyz - 4 \ge 0 \\
&\Leftrightarrow f(yz) = (x-2)yz + 2x^2 - 6x + 5 \ge 0.
\end{aligned}$$

- Nếu $x = 2$ thì $f(yz) = 1 \ge 0$ (hiển nhiên đúng).
- Nếu $x \ne 2$ thì $f(yz)$ là hàm số bậc nhất. Theo TC2, để chứng minh $f(yz) \ge 0$ ta chỉ cần chứng minh $f(0) \ge 0$ và $f\!\left(\dfrac{(3-x)^2}{4}\right) \ge 0$.

Dễ thấy

$$f(0) = 2x^2 - 6x + 5 = 2\left(x - \frac{3}{2}\right)^2 + \frac{1}{2} > 0$$

và

$$f\!\left(\frac{(3-x)^2}{4}\right) = (x-2)\cdot\frac{(3-x)^2}{4} + 2x^2 - 6x + 5 = \frac{1}{4}(x+2)(x-1)^2 \ge 0, \quad \text{với } x \in [0; 3].$$

Vậy trong hai trường hợp ta kết luận $f(yz) \ge 0$ (đpcm). $\blacksquare$

---

**Thí dụ 6.** *(USA MO 1979)* *Cho $\begin{cases} x \ge 0, y \ge 0, z \ge 0 \\ x + y + z = 1. \end{cases}$ Chứng minh rằng $x^3 + y^3 + z^3 + 6xyz \ge \dfrac{1}{4}$.*

**Lời giải.** Từ giả thiết có $x, y, z \in [0; 1]$ và $yz \le \dfrac{(y+z)^2}{4} = \dfrac{(1-x)^2}{4}$. Ta cần chứng minh

$$\begin{aligned}
x^3 + y^3 + z^3 + 6xyz \ge \frac{1}{4} &\Leftrightarrow x^3 + (y+z)^3 - 3yz(y+z) + 6xyz - \frac{1}{4} \ge 0 \\
&\Leftrightarrow x^3 + (1-x)^3 - 3yz(1-x) + 6xyz - \frac{1}{4} \ge 0 \\
&\Leftrightarrow f(yz) = (3x-1)yz + x^2 - x + \frac{1}{4} \ge 0.
\end{aligned}$$

- Nếu $x = \dfrac{1}{3}$ thì $f(yz) = \dfrac{1}{36} \ge 0$ (hiển nhiên đúng).
- Nếu $x \ne \dfrac{1}{3}$ thì $f(yz)$ là hàm số bậc nhất. Theo TC2, để chứng minh $f(yz) \ge 0$ ta chỉ cần chứng minh $f(0) \ge 0$ và $f\!\left(\dfrac{(1-x)^2}{4}\right) \ge 0$. Thật vậy, dễ thấy

$$f(0) = x^2 - x + \frac{1}{4} = \left(x - \frac{1}{2}\right)^2 \ge 0$$

và

$$f\!\left(\frac{(1-x)^2}{4}\right) = (3x-1)\cdot\frac{(1-x)^2}{4} + x^2 - x + \frac{1}{4} = \frac{3}{4}x\left(x^2 - x + \frac{1}{3}\right) \ge 0$$

(đúng, vì $0 \le x \le 1$ và $x^2 - x + \dfrac{1}{3} = \left(x - \dfrac{1}{2}\right)^2 + \dfrac{1}{12} > 0$).

Vậy trong hai trường hợp ta đều có $f(yz) \ge 0$ (đpcm). $\blacksquare$

---

**Thí dụ 7.** *(Italia MO 1993)* *Cho $a, b, c \in [0; 1]$. Chứng minh rằng $a^2 + b^2 + c^2 \le a^2 b + b^2 c + c^2 a + 1$.*

**Lời giải.** Ta có

$$a^2 + b^2 + c^2 \le a^2 b + b^2 c + c^2 a + 1 \Leftrightarrow (b-1)a^2 + b^2 c + c^2 a + 1 - b^2 - c^2 \ge 0.$$

Vì $0 \le a \le 1$ nên $a \ge a^2$. Suy ra

$$(b-1)a^2 + b^2 c + c^2 a + 1 - b^2 - c^2 \ge (b-1)a^2 + b^2 c + c^2 a^2 + 1 - b^2 - c^2 = (c^2 + b - 1)a^2 + b^2 c + 1 - b^2 - c^2 = f(a^2).$$

Ta chỉ cần chứng minh $f(a^2) \ge 0$ là được.

- Nếu $c^2 + b - 1 = 0 \Rightarrow c^2 = 1 - b$, khi đó BĐT cần chứng minh sẽ trở thành $b^2 c + (b - b^2) \ge 0$ (đúng vì $0 \le b, c \le 1$).
- Nếu $c^2 + b - 1 \ne 0$ thì $f(a^2)$ là hàm số bậc nhất. Theo TC2, để chứng minh $f(a^2) \ge 0$ ta chỉ cần chứng minh $f(0) \ge 0$ và $f(1) \ge 0$. Thật vậy:
  - $f(0) = b^2 c + 1 - b^2 - c^2 = (1-c)(1+c-b^2) = (1-c)(c+(1-b^2)) \ge 0$ (đúng, vì $0 \le b, c \le 1$);
  - $f(1) = b^2 c + (b - b^2) \ge 0$ (đúng, vì $0 \le b, c \le 1$).

Vậy trong hai trường hợp ta đều có $f(a^2) \ge 0$ (đpcm). $\blacksquare$

---

**Thí dụ 8.** *(Canada MO 1999)* *Cho $\begin{cases} x \ge 0, y \ge 0, z \ge 0 \\ x + y + z = 1. \end{cases}$ Chứng minh rằng $x^2 y + y^2 z + z^2 x \le \dfrac{4}{27}$.*

**Lời giải.** Giả sử $x = \min\{x, y, z\}$, từ giả thiết suy ra $0 \le x \le \dfrac{1}{3}$. Mặt khác ta lại có

$$x^2 y + y^2 z + z^2 x \le \frac{4}{27} \Leftrightarrow yx^2 + y^2 z + z^2 x - \frac{4}{27} \le 0.$$

Vì $0 \le x \le \dfrac{1}{3} \Rightarrow x^2 \le \dfrac{1}{3}x \Rightarrow$

$$yx^2 + y^2 z + z^2 x - \frac{4}{27} \le \frac{1}{3}yx + y^2 z + z^2 x - \frac{4}{27} = \left(\frac{1}{3}y + z^2\right)x + y^2 z - \frac{4}{27} = f(x).$$

Ta sẽ chứng minh $f(x) \le 0$.

- Nếu $\dfrac{1}{3}y + z^2 = 0$ thì $y = z = 0$, khi đó BĐT cần chứng minh thành $-\dfrac{4}{27} \le 0$ (hiển nhiên đúng).
- Nếu $\dfrac{1}{3}y + z^2 \ne 0$ thì $f(x)$ là hàm số bậc nhất. Theo TC2 thì để chứng minh $f(x) \le 0$ ta chỉ cần chứng minh $f(0) \le 0$ và $f\!\left(\dfrac{1}{3}\right) \le 0$.

Thật vậy, $f(0) = y^2 z - \dfrac{4}{27}$; vì $x \ge 0$, nên từ giả thiết có $y + z = 1$. Theo BĐT Cauchy:

$$y^2 z = \frac{1}{2}\cdot y \cdot y \cdot (2z) \le \frac{1}{2}\left(\frac{2(y+z)}{3}\right)^3 = \frac{4}{27} \Rightarrow y^2 z - \frac{4}{27} \le 0 \Rightarrow f(0) \le 0$$

và $f\!\left(\dfrac{1}{3}\right) = y^2 z + \dfrac{1}{9}y + \dfrac{1}{3}z^2 - \dfrac{4}{27}$; vì $x = \dfrac{1}{3}$ nên $y + z = \dfrac{2}{3} \Rightarrow z = \dfrac{2}{3} - y$. Suy ra

$$f\!\left(\frac{1}{3}\right) = y^2\left(\frac{2}{3}-y\right) + \frac{1}{9}y + \frac{1}{3}\left(\frac{2}{3}-y\right)^2 - \frac{4}{27} = -y^3 + y^2 - \frac{1}{3}y = -y\left(\left(y - \frac{1}{2}\right)^2 + \frac{1}{12}\right) \le 0$$

(đúng vì $y \ge 0$). Vậy trong hai trường hợp ta kết luận $f(x) \le 0$. $\blacksquare$

## Bài tập

Cho $a, b, c$ là độ dài ba cạnh của một tam giác có chu vi bằng $1$. Chứng minh rằng $a^2 + b^2 + c^2 + 2abc < 2$.

1. Cho $a, b, c, d \in [0; 1]$. Chứng minh rằng $(1-a)(1-b)(1-c)(1-d) + a + b + c + d \ge 1$.
2. Cho $\begin{cases} x \ge 0, y \ge 0, z \ge 0 \\ x + y + z = 1. \end{cases}$ Chứng minh rằng $7(xy + yz + zx) \le 2 + 9xyz$. *(Bản in gốc ghi $7(ab+bc+ca) \le 2+9abc$).*
3. Cho $\begin{cases} x \ge 0, y \ge 0, z \ge 0 \\ x + y + z = 1. \end{cases}$ Chứng minh $5(x^2 + y^2 + z^2) \le 6(x^3 + y^3 + z^3) + 1$.
