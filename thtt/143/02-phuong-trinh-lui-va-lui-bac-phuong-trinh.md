---
layout: thtt_article
title: "Phương trình lùi và lùi bậc phương trình"
slug: "02-phuong-trinh-lui-va-lui-bac-phuong-trinh"
section: "Phương pháp giải toán"
author: "Lê Đình Thịnh"
issue: 143
month: "5–6"
year: 1985
magazine_pages: "4–6"
lang: vi
permalink: /thtt/143/02-phuong-trinh-lui-va-lui-bac-phuong-trinh/
---

Nhiều bài toán bậc cao ta có thể giải được bằng cách đưa về phương trình bậc hai.

Sau đây là một số phương pháp thường dùng.

## I. Phương trình lùi

Nếu ta có phương trình bậc 4 dạng

$$ax^4 + bx^3 + cx^2 + dx + e = 0, \qquad a \ne 0$$

mà tồn tại một số $\lambda \ne 0$ sao cho $d = b\lambda$, $e = a\lambda^2$ thì ta có thể dẫn về phương trình bậc hai. Phương trình này gọi là *phương trình lùi*, vì nếu đổi biến $x = \lambda / y$ thì phương trình theo $y$ hoàn toàn giống phương trình theo $x$.

Ta giải phương trình lùi như sau:

Vì $x = 0$ không phải là nghiệm của phương trình (nếu trái lại ta có $e = 0$ mất), nên chia 2 vế cho $x^2 \ne 0$ ta được:

$$ax^2 + bx + c + \frac{d}{x} + \frac{e}{x^2} = 0.$$

Thay $d = b\lambda$, $e = a\lambda^2$ và nhóm các số hạng chung:

$$a\!\left(x^2 + \frac{\lambda^2}{x^2}\right) + b\!\left(x + \frac{\lambda}{x}\right) + c = 0.$$

Đặt $t = x + \lambda / x$, khi đó $t^2 = x^2 + \lambda^2 / x^2 + 2\lambda$, ta có $at^2 + bt + c - 2a\lambda = 0$.

*Chú ý:* Nếu phương trình có dạng $f(x^2 + \lambda^2 / x^2,\; x \pm \lambda / x) = 0$, thì đổi biến $t = x \pm \lambda / x$ ta dẫn phương trình về dạng phương trình bậc hai.

**Thí dụ 1.** Giải phương trình $x^4 + 4 = 5x(x^2 - 2)$.

*Giải:* Mở dấu ngoặc và chuyển vế ta được

$$x^4 - 5x^3 + 10x + 4 = 0.$$

Đây là phương trình lùi, vì $d = 10 = -2(-5) = -2b$, $e = 4 = (-2)^2 \cdot 1 = (-2)^2 a$. Do vậy ta giải như sau:

Vì $x = 0$ không phải là nghiệm của phương trình đã cho (nếu trái lại ta có $4 = 0$ vô lý), nên chia hai vế cho $x^2$ và nhóm các số hạng ta được

$$x^2 + \frac{4}{x^2} - 5\!\left(x - \frac{2}{x}\right) = 0.$$

Đặt $t = x - 2/x$, khi đó $t^2 = x^2 + 4/x^2 - 4$ và ta có $t^2 - 5t + 4 = 0$.

Do $a + b + c = 0$ nên phương trình có nghiệm $t = 1$, $t = 4$. Nếu $t = 1$, ta có $x - 2/x = 1 \Rightarrow x^2 - x - 2 = 0$. Vì $a - b + c = 0$, nên phương trình có nghiệm $x = -1$, $x = 2$. Nếu $t = 4$, ta có $x - 2/x = 4 \Rightarrow x^2 - 4x - 2 = 0$, $x = 2 \pm \sqrt{6}$.

**Thí dụ 2** *(Đề thi vào đại học khối A năm 1976)*. Tìm tất cả các góc $\alpha$ sao cho với mọi $x \ne 0$, ta có

$$\left(x^2 + \frac{1}{x^2}\right) + (1 - 3\sin\alpha)\!\left(x + \frac{1}{x}\right) + 3\sin\alpha > 0.$$

*Giải:* Đặt $t = x + 1/x$, khi đó vì $x \cdot (1/x) > 0$ nên

$$|t| = \left|x + \frac{1}{x}\right| = |x| + \frac{1}{|x|} \ge 2\sqrt{|x| \cdot \frac{1}{|x|}} = 2.$$

Dấu đẳng thức nhận được khi và chỉ khi $|x| = 1$ hay $x = \pm 1$; $t^2 = x^2 + 1/x^2 + 2$. Thay vào bất đẳng thức ta được

$$t^2 + (1 - 3\sin\alpha)t + 3\sin\alpha - 2 > 0 \qquad \forall\, |t| \ge 2.$$

Vế trái là tam thức bậc hai theo $t$, lại có $a + b + c = 0$, nên tam thức có nghiệm là $t = 1$, $t = 3\sin\alpha - 2$. Bất phương trình đúng với mọi giá trị $t$ nằm ngoài hai nghiệm, nhưng vì $|t| \ge 2$, nên $t = 1$ và $t = 3\sin\alpha - 2$ phải nằm trong khoảng $(-2, 2)$. Hiển nhiên $t = 1$ thuộc khoảng $(-2, 2)$; nghiệm $t = 3\sin\alpha - 2$ thuộc khoảng này nếu $-2 < 3\sin\alpha - 2 < 2$ hay $0 < 3\sin\alpha < 4$, suy ra $\sin\alpha > 0$, $2k\pi < \alpha < (2k + 1)\pi$.

**Thí dụ 3** *(Đề thi khối A, Đại học giáo dục, miền Nam năm học 1975–1976)*. Chứng minh rằng biểu thức

$$3\!\left(\frac{x^2}{y^2} + \frac{y^2}{x^2}\right) - 8\!\left(\frac{x}{y} + \frac{y}{x}\right) + 10$$

không âm với mọi giá trị thực của $x$ và $y$ khác giá trị $0$.

*Giải:* Đặt $Z = 3(x^2/y^2 + y^2/x^2) - 8(x/y + y/x) + 10$. Ta phải chứng minh rằng $Z \ge 0$ $\forall\, x, y \ne 0$. Đặt $t = x/y + y/x$, ta có $|t| \ge 2$, dấu bằng xảy ra khi $x/y = y/x = \pm 1$, tức là $x = \pm y$.

Ta có $Z = 3t^2 - 8t + 4 \ge 0$ $\forall\, |t| \ge 2$.

$Z' = 6t - 8 = 0$ khi $t = \dfrac{4}{3}$. Lập bảng biến thiên:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/143/figures/fig-02-bang-bien-thien.svg' | relative_url }}" alt="Bảng biến thiên hàm Z = 3t^2 - 8t + 4 với |t| >= 2">
  <figcaption>Bảng biến thiên của $Z = 3t^2 - 8t + 4$ trên miền $|t| \ge 2$</figcaption>
</figure>

Do vậy $Z \ge Z_{\min} = 0$ $\forall\, |t| \ge 2$.

## II. Đưa về dạng đối xứng (phương trình trùng phương)

Nếu phương trình có dạng $(f(x) + a)^4 + (f(x) - b)^4 = c$ thì đặt $f(x) + a = t + \alpha$, $f(x) - b = t - \alpha \Rightarrow \alpha = (a + b)/2$, để đưa về dạng đối xứng $(t + \alpha)^4 + (t - \alpha)^4 = c$ hay $2t^4 + 12\alpha^2 t^2 + 2\alpha^4 - c = 0$ (phương trình trùng phương), rồi đưa về phương trình bậc hai $2X^2 + 12\alpha^2 X + 2\alpha^4 - c = 0$, trong đó $X = t^2 \ge 0$.

**Thí dụ 4.** Giải phương trình $\cos^4 x + (1 - \cos x)^4 = 1$.

*Giải:* Vì $(1 - \cos x)^4 = (\cos x - 1)^4$, nên ta có

$$\cos^4 x + (\cos x - 1)^4 = 1.$$

Đặt $\cos x = t + 1/2$, $\cos x - 1 = t - 1/2$, ta được

$$\left(t + \frac{1}{2}\right)^4 + \left(t - \frac{1}{2}\right)^4 = 1 \quad \text{hay} \quad 2t^4 + 3t^2 + \frac{1}{8} = 1.$$

Đặt $t^2 = X$, khi đó $0 \le X \le 9/4$ và ta có

$$2X^2 + 3X - \frac{7}{8} = 0.$$

Phương trình có nghiệm $X = 1/4$, $X = -7/4 < 0$ (loại) $\Rightarrow t = \pm 1/2$.

- Nếu $t = 1/2$: $\cos x = 1$, $x = 2m\pi$, $m$ nguyên.
- Nếu $t = -1/2$: $\cos x = 0$, $x = \pi/2 + k\pi$, $k$ nguyên.

## III. Đoán nghiệm hữu tỷ và lùi bậc phương trình

Nhiều khi ta đoán một số nghiệm hữu tỷ rồi lùi bậc phương trình về bậc hai. Chú ý rằng nếu tổng các hệ số của phương trình bằng $0$ thì phương trình có một nghiệm $x = 1$, còn nếu tổng các hệ số bậc chẵn bằng tổng các hệ số bậc lẻ thì phương trình có nghiệm $x = -1$. Nếu không thỏa mãn hai điều kiện trên thì ta đoán nghiệm hữu tỷ như sau:

Tìm $x$ dưới dạng $x = p/q$, $(p, q) = 1$.

Thay vào phương trình $a_0 x^n + a_1 x^{n-1} + \dots + a_{n-1} x + a_n = 0$ và quy đồng mẫu số ta được

$$a_0 p^n + a_1 p^{n-1} q + \dots + a_{n-1} p q^{n-1} + a_n q^n = 0.$$

Vì $n$ số hạng đầu chứa $p$, nên chia hết cho $p$. $0$ cũng chia hết cho $p$, do vậy $a_n q^n \;\vdots\; p$. Do $(p, q) = 1$, suy ra $a_n \;\vdots\; p$. Tương tự ta suy ra $a_0 \;\vdots\; q$. **Vậy** nếu phương trình $a_0 x^n + a_1 x^{n-1} + \dots + a_{n-1} x + a_n = 0$, với $a_0, a_1, \dots, a_n$ nguyên, có nghiệm hữu tỷ $x = p/q$, $(p, q) = 1$ thì $p$ là ước của $a_n$, còn $q$ là ước của $a_0$. Đặc biệt nếu $a_0 = \pm 1$, thì nghiệm hữu tỷ là nghiệm nguyên và là ước của hệ số tự do $a_n$.

Trong thí dụ 1, vì tổng các hệ số bậc chẵn bằng tổng các hệ số bậc lẻ bằng $5$, nên phương trình có nghiệm $x = -1$, và có thể viết

$$(x + 1)(x^3 - 6x^2 + 6x + 4) = 0.$$

Vì $x^3 - 6x^2 + 6x + 4$ không có nghiệm $x = \pm 1$, nên ta xét các nghiệm hữu tỷ là các nghiệm nguyên (vì $a_0 = 1$) và là các ước của $4$, tức là $x = \pm 2, \pm 4$. Do $x = 2$ là nghiệm: $8 - 24 + 12 + 4 = 0$, nên có thể viết

$$(x + 1)(x - 2)(x^2 - 4x - 2) = 0,$$

do vậy phương trình còn có nghiệm $x = 2 \pm \sqrt{6}$.

**Thí dụ 5** *(Đề thi năm 1984)*. Giải hệ phương trình

$$\begin{cases} x^3 - y^3 = 3(x - y) \\ x + y = -1. \end{cases}$$

*Giải:* Nếu các bạn giải bằng phương pháp thế, tức là rút $y = -x - 1$ thay vào phương trình đầu, thì được $2x^3 + 3x^2 - 3x - 2 = 0$. Do $a + b + c + d = 0$, nên phương trình có nghiệm $x = 1$, và có thể viết

$$(x - 1)(2x^2 + 5x + 2) = 0.$$

Do vậy phương trình còn có 2 nghiệm $x = -1/2$ và $x = -2$.

- Nếu $x = -1/2$, ta có $y = -1/2$ và hệ có nghiệm $(-1/2,\; -1/2)$.
- $x = +1$, ta có $y = -2$ và hệ có nghiệm $(1,\; -2)$.
- $x = -2$, ta có $y = 1$ và hệ có nghiệm $(-2,\; 1)$.

**Thí dụ 6** *(Đề thi vào Đại học Sư phạm thành phố Hồ Chí Minh năm học 1976 – 1977)*. Giải phương trình $4x^3 - 3x + 1 = 0$.

*Giải:* Ta lùi bậc phương trình bằng cách tìm 1 nghiệm hữu tỷ $x = p/q$, $(p, q) = 1$; ước của $p$ là $\pm 1$, của $q$ là $\pm 1, \pm 2, \pm 4$, nên nếu phương trình có nghiệm hữu tỷ, thì chỉ có thể là $x = \pm 1, \pm 1/2, \pm 1/4$. Phương trình không có nghiệm $x = 1$, vì tổng các hệ số bằng $2 \ne 0$, còn tổng các hệ số bậc chẵn là $1$, bằng tổng các hệ số bậc lẻ là $1$, nên phương trình có nghiệm $x = -1$ và có thể viết

$$(x + 1)(4x^2 - 4x + 1) = 0 \quad \text{hay} \quad (x + 1)(2x - 1)^2 = 0.$$

Vậy phương trình có nghiệm $x = -1$, $x = 1/2$ (kép).

**Thí dụ 7.** Giải phương trình

$$\cos^2 x + \cos^2 3x = 3\cos^2 2x.$$

*Giải:* Theo công thức $\cos^2 \alpha = (1 + \cos 2\alpha)/2$ và $\cos 3\alpha = 4\cos^3 \alpha - 3\cos\alpha$, ta có

$$\begin{aligned}
\frac{1 + \cos 2x}{2} + \frac{1 + \cos 6x}{2} &= 3\cos^2 2x \\
1 + \frac{1}{2}\cos 2x + \frac{1}{2}\cos(3 \cdot 2x) &= 3\cos^2 2x \\
2\cos^3 2x - 3\cos^2 2x - \cos 2x + 1 &= 0.
\end{aligned}$$

Đặt $\cos 2x = t$, $-1 \le t \le 1$, ta được

$$2t^3 - 3t^2 - t + 1 = 0.$$

Vì ước của $1$ là $\pm 1$, của $2$ là $\pm 1, \pm 2$ nên nếu phương trình có nghiệm hữu tỷ, thì chỉ có thể là $\pm 1, \pm 1/2$. Khi $t = 1/2$ ta có $1/4 - 3/4 - 1/2 + 1 = 0$, nên phương trình có nghiệm $t = 1/2$ và có thể viết

$$2\!\left(t - \frac{1}{2}\right)(t^2 - t - 1) = 0$$

và phương trình còn có nghiệm $t = (1 - \sqrt{5})/2$, $t = (1 + \sqrt{5})/2$ (loại).

- Nếu $t = 1/2$, $\cos 2x = 1/2 = \cos(\pi/3)$; $2x = \pm \pi/3 + 2k\pi$

$$x = \pm \frac{\pi}{6} + k\pi, \qquad k \text{ nguyên}.$$

- Nếu $t = (1 - \sqrt{5})/2$, $\cos 2x = (1 - \sqrt{5})/2 = \cos\alpha \Rightarrow 2x = \pm\alpha + 2k\pi$

$$x = \pm \frac{\alpha}{2} + l\pi, \qquad l \text{ nguyên}, \; 0 \le \alpha \le \pi, \text{ mà } \cos\alpha = \frac{1 - \sqrt{5}}{2}.$$

---

Cuối cùng mời các bạn tự giải một số bài sau đây:

1. Giải phương trình:
   a) $x^4 + 9 = 5x(x^2 - 3)$.
   b) $x^4 - 6x^3 + 4x^2 + 12x + 4 = 0$.
2. $\cos^2 x + \dfrac{1}{\cos^2 x} = \cos x - \dfrac{1}{\cos x}$.
3. $\dfrac{x^2}{y^2} + \dfrac{y^2}{x^2} - 3\!\left(\dfrac{x}{y} + \dfrac{y}{x}\right) + 4 \ge 0 \quad \forall\, x, y \ne 0$.
4. $\sin^4 x + (1 - \sin x)^4 = 17$.
5. $\sin^2 x + \sin^2 3x = 5\sin^2 2x$.
6. Cho hàm số $y = \dfrac{1}{3}x^3 - mx^2 - x + \dfrac{2}{3} + m$. Với $m$ nào đồ thị cắt trục hoành tại ba điểm khác nhau?
7. Giải phương trình $-4x^3 + 3x + 1 = 0$.
