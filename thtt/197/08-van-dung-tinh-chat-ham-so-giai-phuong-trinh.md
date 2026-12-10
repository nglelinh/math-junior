---
layout: thtt_article
title: "Vận dụng những tính chất của hàm số vào việc giải phương trình và bất phương trình"
slug: "08-van-dung-tinh-chat-ham-so-giai-phuong-trinh"
section: "Dành cho các bạn chuẩn bị thi vào đại học"
author: "Ngô Thúc Lanh"
issue: 197
month: 11
year: 1993
magazine_pages: "13–15"
lang: vi
permalink: /thtt/197/08-van-dung-tinh-chat-ham-so-giai-phuong-trinh/
---

Khái niệm hàm số là một trong những khái niệm cơ bản của Toán học. Quan điểm hàm số cần được quán triệt trong toàn bộ chương trình toán ở trường phổ thông trung học.

Theo quan điểm này, SGK Đại số 10 của nhóm tác giả ĐHSPHN1 đã định nghĩa phương trình và bất phương trình một ẩn như sau:

Cho hai hàm số $f(x)$ với tập xác định $D_f$, $g(x)$ với tập xác định $D_g$. Đặt $D = D_f \cap D_g$. Ta đặt vấn đề tìm các giá trị $a \in D$, sao cho ta có

$$f(a) = g(a) \qquad (f(a) > g(a)).$$

Khi đó ta nói đẳng thức $f(x) = g(x)$ là một *phương trình* (bất đẳng thức $f(x) > g(x)$ là một *bất phương trình*) một ẩn.

Số thực $a$ được gọi là một *nghiệm* của phương trình (bất phương trình).

*Giải* phương trình (bất phương trình) là tìm tất cả các nghiệm của nó. Định nghĩa trên đây nêu lên quan hệ hữu cơ giữa các khái niệm hàm số, phương trình và bất phương trình. Trong bài này, trên những thí dụ cụ thể, chúng tôi sẽ chứng tỏ rằng có thể vận dụng một số tính chất của hàm số vào việc giải phương trình và bất phương trình.

---

## 1. Vận dụng các khái niệm tập xác định và tập giá trị vào việc giải phương trình

- Cho phương trình $f(x) = g(x)$. Tập hợp $D = D_f \cap D_g$ được gọi là *tập xác định* của phương trình. Muốn cho phương trình có nghiệm, điều kiện ắt có hiển nhiên là $D \neq \varnothing$. Vậy nếu $D = \varnothing$ thì phương trình vô nghiệm.

**Thí dụ 1.** *Giải phương trình*

$$\log_2(1 - x) = \sqrt{x - 1}.$$

**Giải:** Ở đây ta có:

$$\begin{aligned}
D_f &= \{x \in \mathbb{R} \mid 1 - x > 0\} = (-\infty;\, 1), \\
D_g &= \{x \in \mathbb{R} \mid x - 1 \geqslant 0\} = [1;\, +\infty), \\
D &= D_f \cap D_g = (-\infty;\, 1) \cap [1;\, +\infty) = \varnothing.
\end{aligned}$$

Vậy phương trình đã cho vô nghiệm.

Việc tìm tập xác định của phương trình cho phép loại trừ nghiệm ngoại lai trong quá trình biến đổi để giải phương trình.

**Thí dụ 2.** *Cho phương trình*

$$\sqrt{1 + \log_x\sqrt{8}}\cdot\log_2 x + 1 = 0.$$

*a) Tìm tập xác định của nó.*  
*b) Giải phương trình đã cho.*

**Giải:**

**a)** Để phương trình đã cho có nghĩa, ta phải có:

$$\begin{cases} 0 < x \neq 1, \\ 1 + \log_x\sqrt{8} \geqslant 0, \\ \log_2 x < 0. \end{cases}$$

Ta có $\log_2 x < 0 \iff 0 < x < 1$.

$$1 + \log_x\sqrt{8} = 1 + \log_x 2^{\frac{3}{2}} = 1 + \frac{3}{2}\log_x 2 = 1 + \frac{3}{2}\cdot\frac{1}{\log_2 x} \geqslant 0$$

$$\iff \frac{2\log_2 x + 3}{2\log_2 x} \geqslant 0 \iff \log_2 x \leqslant -\frac{3}{2} \quad \text{hoặc} \quad \log_2 x > 0.$$

Vì $\log_2 x < 0$, nên ta phải có:

$$\log_2 x \leqslant -\frac{3}{2} = \log_2 2^{-\frac{3}{2}} \iff x \leqslant 2^{-\frac{3}{2}} = \frac{1}{2\sqrt{2}}.$$

Vậy tập xác định của phương trình đã cho (với điều kiện thu gọn theo vế phải âm) là:

$$D = \left(0;\; \frac{1}{2\sqrt{2}}\right].$$

**b)** Ta viết phương trình đã cho dưới dạng:

$$\sqrt{1 + \log_x\sqrt{8}}\cdot\log_2 x = -1.$$

Với điều kiện $x \in D$, hai vế của phương trình trên đều âm. Bình phương lên, ta được:

$$(1 + \log_x\sqrt{8})\log_2^2 x = 1 \quad \text{hay} \quad \left(1 + \frac{3}{2}\cdot\frac{1}{\log_2 x}\right)\log_2^2 x = 1$$

hay $2\log_2^2 x + 3\log_2 x - 2 = 0$.

Vì $\Delta = 9 + 16 = 25$ nên ta tìm được $2$ nghiệm:

$$\log_2 x_1 = \frac{-3 - 5}{4} = -2 \iff x_1 = 2^{-2} = \frac{1}{4},$$

$$\log_2 x_2 = \frac{-3 + 5}{4} = \frac{1}{2} \iff x_2 = 2^{\frac{1}{2}} = \sqrt{2}.$$

Chỉ nghiệm $x_1 \in D$, nên phương trình đã cho có nghiệm duy nhất $x = \dfrac{1}{4}$.

- Cho phương trình $f(x) = g(x)$. Ta kí hiệu tập giá trị của $f(x)$ là $Y_f$, tập giá trị của $g(x)$ là $Y_g$. Ta có:

$$Y_f = \{y \in \mathbb{R} \mid \exists x \in D_f : y = f(x)\}, \qquad Y_g = \{y \in \mathbb{R} \mid \exists x \in D_g : y = g(x)\}.$$

Nếu $a$ là một nghiệm của phương trình đã cho thì ta có $f(a) = g(a)$. Vậy nếu phương trình đã cho có nghiệm thì ta phải có:

$$Y_f \cap Y_g \neq \varnothing.$$

Do đó nếu $Y_f \cap Y_g = \varnothing$ thì phương trình đã cho vô nghiệm. Điều kiện chỉ là ắt có mà không là đủ, vì từ điều kiện $Y_f \cap Y_g \neq \varnothing$ đó không suy ra được phương trình đã cho có nghiệm.

Tuy nhiên việc xét các tập giá trị đôi khi cũng có ích trong việc giải phương trình.

**Thí dụ 3.** *Giải phương trình*

$$2^x = -2x^2 + 6x - 9.$$

**Giải:** Ở đây ta có $D = D_f = D_g = \mathbb{R}$.

$f(x) = 2^x$ luôn luôn dương. Vậy $Y_f = (0;\, +\infty)$.

$g(x) = -2x^2 + 6x - 9$ là một tam thức có $\Delta' = 9 - 18 = -9 < 0$.

Vậy nó luôn luôn cùng dấu với hệ số đầu, tức là $g(x)$ luôn luôn âm, vậy $Y_g \subset (-\infty;\, 0)$.

Vì $Y_f \cap Y_g = (0;\, +\infty) \cap (-\infty;\, 0) = \varnothing$, nên phương trình đã cho vô nghiệm.

**Thí dụ 4.** *Giải phương trình*

$$2\cos(2x^2 - x) = 2^x + 2^{-x}.$$

**Giải:** Tập xác định của phương trình rõ ràng là $\mathbb{R}$.

$f(x) = 2\cos(2x^2 - x)$ có tập giá trị là $Y_f = [-2;\, 2]$; $g(x) = 2^x + 2^{-x}$ có tập giá trị là $Y_g = [2;\, +\infty)$. Ta có:

$$Y_f \cap Y_g = [-2;\, 2] \cap [2;\, +\infty) = \{2\}.$$

Do đó nếu phương trình có nghiệm thì nghiệm đó phải là những giá trị $a$ sao cho $f(a) = g(a) = 2$.

Vì $g(x) = 2^x + 2^{-x} = 2$ khi và chỉ khi $x = 0$, và vì $f(0) = 2$, nên phương trình đã cho có nghiệm duy nhất $x = 0$.

**Thí dụ 5.** *Giải phương trình*

$$\cos^{10} x - \sin^{10} x = 1.$$

**Giải:** Tập xác định của phương trình đã cho là $\mathbb{R}$. Ta viết phương trình đã cho dưới dạng:

$$\cos^{10} x = 1 + \sin^{10} x.$$

$f(x) = \cos^{10} x$ có tập giá trị là $Y_f = [0;\, 1]$.  
$g(x) = 1 + \sin^{10} x$ có tập giá trị là $Y_g = [1;\, 2]$.

Ta có $Y_f \cap Y_g = [0;\, 1] \cap [1;\, 2] = \{1\}$.

Do đó, nếu phương trình đã cho có nghiệm thì nghiệm đó phải là những giá trị $a$ sao cho $f(a) = g(a) = 1$:

$$\cos^{10} x = 1 \iff x = k\pi.$$

Vì $g(k\pi) = 1$, nên nghiệm của phương trình đã cho là $x = k\pi\; (k \in \mathbb{Z})$.

---

## 2. Vận dụng các tính chất chẵn, lẻ, tuần hoàn của hàm số vào việc giải phương trình và bất phương trình

Vì mọi phương trình (bất phương trình) đều có thể viết dưới dạng

$$F(x) = 0 \qquad (F(x) > 0)$$

nên giả thiết phương trình (bất phương trình) đã cho được viết dưới dạng đó.

- **Trường hợp $F(x)$ là một hàm số chẵn hoặc lẻ.**

Ta biết rằng tập xác định của một hàm số chẵn hoặc lẻ là đối xứng đối với gốc $0$, và với mọi cặp giá trị đối xứng của đối số nằm trong tập xác định thì một hàm số chẵn lấy những giá trị bằng nhau, một hàm số lẻ lấy những giá trị đối nhau.

a) Muốn giải phương trình $F(x) = 0$, trong đó $F(x)$ là một *hàm số chẵn hoặc lẻ*, ta chỉ việc tìm các nghiệm dương, và lấy những số đối của chúng là được các nghiệm âm. Đối với hàm số lẻ, nếu $0$ thuộc tập xác định, thì nó ắt là một nghiệm. Đối với hàm số chẵn thì ta thử trực tiếp xem $x = 0$ có phải là nghiệm không.

b) Muốn giải bất phương trình $F(x) > 0$, trong đó $F(x)$ là một *hàm số chẵn*, ta chỉ việc tìm các nghiệm $x$ sao cho $x \geqslant 0$. Thật vậy, nếu $x_1$ và $x_2$ dương hoặc nếu một trong hai bằng $0$ và nếu $(x_1;\, x_2)$ là một khoảng nghiệm thì khoảng $(-x_2;\, -x_1)$ cũng là một khoảng nghiệm.

c) Muốn giải bất phương trình $F(x) > 0$ trong đó $F(x)$ là một *hàm số lẻ*, ta chỉ việc tìm các nghiệm $x$ sao cho $x > 0$. Thật vậy, với mọi $x \geqslant 0$ thuộc tập xác định của hàm số $F(x)$ thì $F(x)$ chỉ có thể bằng, hoặc lớn hơn, hoặc nhỏ hơn $0$. Do đó nếu ta biết với những giá trị $x$ nào $F(x) \geqslant 0$ thì ta cũng biết với những giá trị nào của $x$ thì $F(x) < 0$ (đó là các giá trị $x$ còn lại trong tập xác định). Nhưng nếu ta biết các khoảng đan dấu của hàm số $F(x)$ với $x > 0$ thì ta dễ dàng suy ra các khoảng đan dấu với $x < 0$.

- **Trường hợp $F(x)$ là một hàm số tuần hoàn với chu kì $T$.**

Trong trường hợp này để giải phương trình $F(x) = 0$ hoặc bất phương trình $F(x) > 0$, ta chỉ việc giải chúng trên một khoảng có độ dài bằng chu kì, rồi sau đó viết nghiệm tổng quát.

Nếu hàm số tuần hoàn $F(x)$ còn là chẵn hoặc lẻ thì chỉ cần giải chúng trên một khoảng có độ dài bằng nửa chu kì.

Sau đây là những thí dụ.

**Thí dụ 6.** *Giải phương trình*

$$8^{|x|} - 2^{|x+2| + |x-2|} = 0.$$

**Giải:** Tập xác định của phương trình là $\mathbb{R}$. Thông thường để giải phương trình này, người ta tìm cách khử dấu giá trị tuyệt đối bằng cách lập bảng rồi giải bốn phương trình tương ứng trong bốn khoảng:

| $x$ | $(-\infty;\, -2)$ | $(-2;\, 0)$ | $(0;\, 2)$ | $(2;\, +\infty)$ |
| :---: | :---: | :---: | :---: | :---: |
| $\|x\|$ | $-x$ | $-x$ | $x$ | $x$ |
| $\|x + 2\|$ | $-x - 2$ | $x + 2$ | $x + 2$ | $x + 2$ |
| $\|x - 2\|$ | $-x + 2$ | $-x + 2$ | $-x + 2$ | $x - 2$ |
| $8^{\|x\|} - 2^{\|x+2\|+\|x-2\|} = 0$ | $8^{-x} - 2^{-2x} = 0$ | $8^{-x} - 2^4 = 0$ | $8^x - 2^4 = 0$ | $8^x - 2^{2x} = 0$ |

Như vậy phép tính sẽ dài.

Nếu ta để ý rằng hàm số $F(x) = 8^{|x|} - 2^{|x+2| + |x-2|}$ ở vế trái là một hàm số chẵn, thì phép giải sẽ đơn giản hơn nhiều.

Thật vậy ta hãy tìm các nghiệm sao cho $x > 0$ ($x = 0$ không phải là nghiệm của phương trình). Ta xét hai khoảng $(0;\, 2],\; (2;\, +\infty)$:

- a) Trong $(0;\, 2]$ phương trình là:
  $$2^{3x} - 2^4 = 0 \iff x = \frac{4}{3}.$$
- b) Trong $(2;\, +\infty)$ phương trình là:
  $$2^{3x} - 2^{2x} = 0 \iff 2^{3x} = 2^{2x} \iff 3x = 2x \iff x = 0.$$
  Nhưng $0$ không phải là nghiệm.

Vậy trong $(0;\, +\infty)$ phương trình có nghiệm là $\dfrac{4}{3}$. Vì $F(x)$ là chẵn nên $-\dfrac{4}{3}$ cũng là nghiệm.

Phương trình đã cho có hai nghiệm là $\dfrac{4}{3}$ và $-\dfrac{4}{3}$.

**Thí dụ 7.** *Giải bất phương trình*

$$\cos 4x - \cos 12x < 0.$$

**Giải:** Tập xác định của bất phương trình là $\mathbb{R}$.

Hàm số $F(x) = \cos 4x - \cos 12x$ là một hàm số tuần hoàn. Chu kì của nó là $\dfrac{2\pi}{\text{USCLN}(4, 12)} = \dfrac{2\pi}{4} = \dfrac{\pi}{2}$. Vậy ta chỉ cần tìm các nghiệm của bất phương trình đã cho trong một chu kì, chẳng hạn $\left[-\dfrac{\pi}{4};\; \dfrac{\pi}{4}\right)$. Mặt khác vì $F(x)$ là một hàm số chẵn nên ta chỉ cần giải bất phương trình đã cho trong khoảng $\left[0;\; \dfrac{\pi}{4}\right)$.

Ta có $F(x) = \cos 4x - \cos 12x = 2\sin 8x \sin 4x$. Phương trình $F(x) = 0$ trong $\left[0;\; \dfrac{\pi}{4}\right)$ có hai nghiệm là $0$ và $\dfrac{\pi}{8}$. Chúng chia khoảng $\left[0;\; \dfrac{\pi}{4}\right)$ thành hai khoảng $\left(0;\; \dfrac{\pi}{8}\right),\; \left(\dfrac{\pi}{8};\; \dfrac{\pi}{4}\right)$.

$F(x) < 0$ với mọi $x \in \left(\dfrac{\pi}{8};\; \dfrac{\pi}{4}\right)$. Vì $F(x)$ là chẵn nên ta cũng có $F(x) < 0$ với mọi $x \in \left(-\dfrac{\pi}{4};\; -\dfrac{\pi}{8}\right)$. Vì chu kì của $F(x)$ là $\dfrac{\pi}{2}$, nên nghiệm tổng quát là:

$$\left(-\frac{\pi}{4} + k\frac{\pi}{2};\; -\frac{\pi}{8} + k\frac{\pi}{2}\right) \cup \left(\frac{\pi}{8} + k\frac{\pi}{2};\; \frac{\pi}{4} + k\frac{\pi}{2}\right), \quad k \in \mathbb{Z}.$$

**Thí dụ 8.** *Giải bất phương trình*

$$\cos x \cos\frac{5x}{2} \sin\frac{x}{2} > 0.$$

**Giải:** Hàm số $F(x) = \cos x \cos\dfrac{5x}{2} \sin\dfrac{x}{2}$ là lẻ và tuần hoàn với chu kì $2\pi$. Vì vậy chỉ cần giải bất phương trình trong khoảng $[0;\, \pi)$.

Ta giải phương trình $F(x) = \cos x \cos\dfrac{5x}{2} \sin\dfrac{x}{2} = 0$ trong khoảng $[0;\, \pi)$ ta có:
- a) $\cos x = 0 \implies x = \dfrac{\pi}{2}$.
- b) $\cos\dfrac{5x}{2} = 0 \implies x = \dfrac{\pi}{5},\; \dfrac{3\pi}{5}$.
- c) $\sin\dfrac{x}{2} = 0 \implies x = 0$.

Các khoảng đan dấu của hàm số $F(x)$ là $\left(0;\, \dfrac{\pi}{5}\right),\; \left(\dfrac{\pi}{5};\, \dfrac{\pi}{2}\right),\; \left(\dfrac{\pi}{2};\, \dfrac{3\pi}{5}\right),\; \left(\dfrac{3\pi}{5};\, \pi\right)$.

Ta có $F(x) > 0$ trong các khoảng $\left(0;\, \dfrac{\pi}{5}\right),\; \left(\dfrac{\pi}{2};\, \dfrac{3\pi}{5}\right)$.

Vì $F(x)$ là lẻ, nên ta cũng có $F(x) > 0$ trong các khoảng $\left(-\pi;\, -\dfrac{3\pi}{5}\right),\; \left(-\dfrac{\pi}{2};\, -\dfrac{\pi}{5}\right)$. Nghiệm tổng quát của bất phương trình là:

$$\begin{aligned}
&\left(-\pi + k2\pi;\; -\frac{3\pi}{5} + k2\pi\right) \cup \left(-\frac{\pi}{2} + k2\pi;\; -\frac{\pi}{5} + k2\pi\right) \\
&\cup \left(k2\pi;\; \frac{\pi}{5} + k2\pi\right) \cup \left(\frac{\pi}{2} + k2\pi;\; \frac{3\pi}{5} + k2\pi\right), \quad k \in \mathbb{Z}.
\end{aligned}$$
