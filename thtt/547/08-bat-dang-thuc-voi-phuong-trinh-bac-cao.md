---
layout: thtt_article
title: "Bất đẳng thức với phương trình bậc cao"
slug: "08-bat-dang-thuc-voi-phuong-trinh-bac-cao"
section: "Phương pháp giải toán"
author: "Kiều Đình Minh (GV THPT chuyên Hùng Vương, Phú Thọ)"
issue: 547
month: 1
year: 2023
magazine_pages: "34–37"
pages: "34–37"
lang: vi
permalink: /thtt/547/08-bat-dang-thuc-voi-phuong-trinh-bac-cao/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/547/photos/sec-phuong-phap-giai-toan.webp' | relative_url }}" alt="Chuyên mục Phương pháp giải toán">
</figure>

Trong toán học, bất đẳng thức và phương trình là hai phần cơ bản và trung tâm của đại số sơ cấp. Việc sử dụng bất đẳng thức để giải phương trình đã được đề cập rất nhiều trong các tài liệu và sách báo. Trong bài viết này, chúng ta sẽ nói đến một tình huống căn bản khác. Đó là chứng minh các bất đẳng thức về nghiệm cũng như các hệ số của phương trình bậc cao. Loại bài toán này cũng từng xuất hiện trong các kỳ thi chọn học sinh giỏi và gây không ít khó khăn cho các thí sinh.

**Bài toán 1.** *Giả sử phương trình $x^3 - 6x^2 + ax - b = 0$ có ba nghiệm thực không âm (không nhất thiết phân biệt). Chứng minh rằng $8a - 3b \le 72$.*

**Lời giải.** Gọi ba nghiệm của phương trình là $\alpha, \beta, \gamma$. Theo định lý Viète ta có $\alpha + \beta + \gamma = 6;\ \alpha\beta + \beta\gamma + \gamma\alpha = a;\ \alpha\beta\gamma = b$.

Theo bất đẳng thức Cauchy ta có $\beta\gamma \le \dfrac{(\beta + \gamma)^2}{4} = \dfrac{(6 - \alpha)^2}{4}$. Từ đó:
$$8a - 3b = 8(\alpha\beta + \beta\gamma + \gamma\alpha) - 3\alpha\beta\gamma = 8\alpha(\beta + \gamma) + \beta\gamma(8 - 3\alpha) = 8\alpha(6 - \alpha) + \beta\gamma(8 - 3\alpha)$$
$$\le 8\alpha(6 - \alpha) + \frac{(6 - \alpha)^2}{4}(8 - 3\alpha) = -\frac{3\alpha(\alpha - 2)^2}{4} + 72 \le 72.$$
Đẳng thức xảy ra khi và chỉ khi $\alpha = \beta = \gamma = 2$, khi đó $a = 12;\ b = 8$.

**Bài toán 2.** *Giả sử với hai số dương $a, b$ thì phương trình $x^3 - ax^2 + bx - a = 0$ có ba nghiệm lớn hơn $1$. Xác định $a, b$ để biểu thức $P = \dfrac{b^n - 3^n}{a^n}$ (với $n$ là số nguyên dương cho trước) đạt giá trị nhỏ nhất và tìm giá trị đó.*

**Lời giải.** Gọi ba nghiệm của phương trình là $\alpha, \beta, \gamma$. Theo định lý Viète ta có $\alpha + \beta + \gamma = a;\ \alpha\beta + \beta\gamma + \gamma\alpha = b;\ \alpha\beta\gamma = a$.

Theo bất đẳng thức Cauchy, ta có $\alpha + \beta + \gamma \ge 3\sqrt[3]{\alpha\beta\gamma} \Rightarrow a \ge 3\sqrt[3]{a} \Rightarrow a \ge 3\sqrt{3}$. Theo bất đẳng thức $(x + y + z)^2 \ge 3(xy + yz + zx)$, ta có $b^2 = (\alpha\beta + \beta\gamma + \gamma\alpha)^2 \ge 3\alpha\beta\gamma(\alpha + \beta + \gamma) = 3a^2 \Rightarrow b \ge \sqrt{3}a$. Vậy nên:
$$P = \frac{b^n - 3^n}{a^n} \ge \frac{\sqrt{3}^n\cdot a^n - 3^n}{a^n} = \sqrt{3}^n - \frac{3^n}{a^n} \ge 3^{\frac{n}{2} } - \left(\frac{1}{\sqrt{3} }\right)^n = \frac{3^n - 1}{3^{\frac{n}{2} } }.$$
Đẳng thức xảy ra khi và chỉ khi $a = 3\sqrt{3};\ b = \sqrt{3}a = 9$, khi đó phương trình có ba nghiệm bằng nhau và đều bằng $\sqrt{3}$. Vậy $\min P = \dfrac{3^n - 1}{3^{\frac{n}{2} } }$ khi $a = 3\sqrt{3};\ b = 9$.

**Bài toán 3 (VMO 2002).** *Giả sử $a, b, c$ là các số thực sao cho phương trình $x^3 + ax^2 + bx + c = 0$ có ba nghiệm thực (các nghiệm không nhất thiết đôi một phân biệt). Chứng minh rằng*
$$12ab + 27c \le 6a^3 + 10(a^2 - 2b)^{\frac{3}{2} }.$$
*Dấu đẳng thức xảy ra khi nào?*

**Lời giải.** Bất đẳng thức cần chứng minh có dạng $-6a(a^2 - 2b) \le -27c + 10(a^2 - 2b)^{\frac{3}{2} }$ (1).

Gọi $\alpha, \beta, \gamma$ là ba nghiệm thực của phương trình. Theo định lý Viète ta có $\alpha + \beta + \gamma = -a;\ \alpha\beta + \beta\gamma + \gamma\alpha = b;\ \alpha\beta\gamma = -c$ và $\alpha^2 + \beta^2 + \gamma^2 = a^2 - 2b$. Do đó:
$$(1) \Leftrightarrow 6(\alpha + \beta + \gamma)(\alpha^2 + \beta^2 + \gamma^2) \le 27\alpha\beta\gamma + 10(\alpha^2 + \beta^2 + \gamma^2)^{\frac{3}{2} } \quad (2).$$

- *Trường hợp 1:* $\alpha^2 + \beta^2 + \gamma^2 = 0$. Khi đó (2) hiển nhiên đúng.
- *Trường hợp 2:* $\alpha^2 + \beta^2 + \gamma^2 > 0$. Không mất tổng quát, giả sử $|\alpha| \le |\beta| \le |\gamma|$ (*) và $\alpha^2 + \beta^2 + \gamma^2 = 9$ (**). Khi đó $(2) \Leftrightarrow 2(\alpha + \beta + \gamma) - \alpha\beta\gamma \le 10$ (3).

Áp dụng bất đẳng thức Bunyakovsky ta có:
$$\left[2(\alpha + \beta + \gamma) - \alpha\beta\gamma\right]^2 = \left[2(\alpha + \beta) + \gamma(2 - \alpha\beta)\right]^2 \le \left[(\alpha + \beta)^2 + \gamma^2\right]\left[4 + (2 - \alpha\beta)^2\right]$$
$$= (9 + 2\alpha\beta)\left[8 - 4\alpha\beta + (\alpha\beta)^2\right] = 2(\alpha\beta)^3 + (\alpha\beta)^2 - 20\alpha\beta + 72 = (\alpha\beta + 2)^2(2\alpha\beta - 7) + 100 \quad (4).$$
Từ (*) và (**) suy ra $\gamma^2 \ge 3$. Do đó $2\alpha\beta \le \alpha^2 + \beta^2 = 9 - \gamma^2 \le 6$. Vì vậy từ (4) ta có $(2(\alpha + \beta + \gamma) - \alpha\beta\gamma)^2 \le 100 \Rightarrow 2(\alpha + \beta + \gamma) - \alpha\beta\gamma \le 10$.

Bất đẳng thức (3) được chứng minh. Đẳng thức xảy ra khi và chỉ khi $(\alpha, \beta, \gamma)$ là một hoán vị của $(-t; 2t; 2t)$ với $t \ge 0$ (tức $(a, b, c) = (-3t, 0, 4t^3)$).

**Bài toán 4.** *Giả sử phương trình $ax^3 + bx^2 + cx + d = 0$ có ba nghiệm phân biệt lập thành một cấp số nhân. Chứng minh rằng $b^2 \ge \max\{-ac; 3ac\}$.*

**Lời giải.** Nếu $c = 0$ thì $b^2 \ge 0$, suy ra bất đẳng thức đúng. Nếu $c \ne 0$, gọi ba nghiệm là $\dfrac{x}{q}; x; qx$ ($q \ne 0$). Theo định lý Viète ta có:
$$\begin{cases} x\left(\dfrac{1}{q} + 1 + q\right) = -\dfrac{b}{a} \\ x^2\left(\dfrac{1}{q} + 1 + q\right) = \dfrac{c}{a} \end{cases} \Rightarrow \frac{b^2}{ac} = \frac{1}{q} + 1 + q.$$
- Nếu $ac > 0$ thì $q > 0$, suy ra $\dfrac{b^2}{ac} = 3 + \dfrac{(q - 1)^2}{q} \ge 3 \Rightarrow b^2 \ge 3ac$.
- Nếu $ac < 0$ thì $q < 0$, suy ra $\dfrac{b^2}{ac} = -1 + \dfrac{(q + 1)^2}{q} \le -1 \Rightarrow b^2 \ge -ac$.

Tóm lại ta có $b^2 \ge \max\{-ac; 3ac\}$.

**Bài toán 5.** *Cho phương trình $x^3 - ax^2 + bx - a = 0$ với $a > 0;\ b > 0$. Chứng minh rằng nếu phương trình có ba nghiệm đều không nhỏ hơn $1$ thì $a \ge \left(\dfrac{1}{4} + \dfrac{\sqrt{2} }{8}\right)(b + 3)$.*

**Lời giải.** Gọi ba nghiệm của phương trình đã cho là $1 \le \alpha \le \beta \le \gamma$. Theo định lý Viète ta có $\alpha + \beta + \gamma = a;\ \alpha\beta + \beta\gamma + \gamma\alpha = b;\ \alpha\beta\gamma = a$. Tồn tại tam giác $ABC$ sao cho $\alpha = \tan A;\ \beta = \tan B;\ \gamma = \tan C$ ($\dfrac{\pi}{4} \le A \le B \le C < \dfrac{\pi}{2}$). Khi đó bất đẳng thức cần chứng minh trở thành:
$$\tan A\tan B\tan C \ge \left(\frac{1}{4} + \frac{\sqrt{2} }{8}\right)(\tan A\tan B + \tan B\tan C + \tan C\tan A + 3)$$
$$\Leftrightarrow \cot A + \cot B + \cot C + 3\cot A\cot B\cot C \le 8 - 4\sqrt{2}.$$
Ta có $\text{VT} = \cot A + \dfrac{2\sin A}{\cos(B - C) + \cos A} + 3\cot A\cdot\dfrac{\cos(B - C) - \cos A}{\cos(B - C) + \cos A}$. Xét hàm số $h(x) = \dfrac{2\sin A}{x + \cos A} + 3\cot A\cdot\dfrac{x - \cos A}{x + \cos A}$ với $x = \cos(B - C) \in \left(\dfrac{\sqrt{2} }{2}; 1\right]$. Ta có:
$$h'(x) = \frac{6 - 8\sin^2 A}{(x + \cos A)^2} > 0, \quad \forall x \in \left(\frac{\sqrt{2} }{2}; 1\right], \ \frac{\pi}{4} \le A \le B \le C \le \frac{\pi}{2}.$$
Suy ra $h(x) \le h(1) = 2\tan\dfrac{A}{2} + \dfrac{3}{2}\tan\dfrac{A}{2} - \dfrac{3}{2}\tan^3\dfrac{A}{2}$. Do đó $\text{VT} \le \dfrac{1}{2\tan\frac{A}{2} } + 3\tan\dfrac{A}{2} - \dfrac{3}{2}\tan^3\dfrac{A}{2}$.

Đặt $t = \tan\dfrac{A}{2} \in \left[\sqrt{2} - 1; \dfrac{1}{\sqrt{3} }\right]$. Xét hàm số $f(t) = \dfrac{1}{2t} + 3t - \dfrac{3}{2}t^3$ có $f'(t) = -\dfrac{1}{2t^2} + 3 - \dfrac{9}{2}t^2 \le 0$. Suy ra $f(t) \le f(\sqrt{2} - 1) = 8 - 4\sqrt{2}$.

**Bài toán 6.** *Cho phương trình $x^4 + ax^3 + bx^2 + cx + 1 = 0$ có các hệ số $a \ge 0;\ b \ge 0;\ c \ge 0$. Giả sử phương trình trên có bốn nghiệm. Chứng minh bất đẳng thức $a + \dfrac{b}{2} + \dfrac{c}{4} \ge 8$.*

**Lời giải.** Đặt $f(x) = x^4 + ax^3 + bx^2 + cx + 1 = 0$ (1). Gọi $-x_1; -x_2; -x_3; -x_4$ là bốn nghiệm của (1). Do $a, b, c \ge 0$ nên $x_1, x_2, x_3, x_4 > 0$ và $x_1x_2x_3x_4 = 1$. Ta có $f(x) = (x + x_1)(x + x_2)(x + x_3)(x + x_4)$, suy ra:
$$f(2) = (1 + 1 + x_1)(1 + 1 + x_2)(1 + 1 + x_3)(1 + 1 + x_4) \ge 3\sqrt[3]{x_1}\cdot 3\sqrt[3]{x_2}\cdot 3\sqrt[3]{x_3}\cdot 3\sqrt[3]{x_4} = 81\sqrt[3]{x_1x_2x_3x_4} = 81.$$
Mặt khác $f(2) = 8a + 4b + 2c + 17$, suy ra $8a + 4b + 2c + 17 \ge 81 \Leftrightarrow a + \dfrac{b}{2} + \dfrac{c}{4} \ge 8$.

**Bài toán 7.** *Cho phương trình $x^5 + ax^4 + bx^3 + cx^2 + dx + 1 = 0$ có năm nghiệm thực phân biệt. Chứng minh rằng $2(a^2 + d^2) > 5(b + c)$.*

**Lời giải.** Đặt $P(x) = x^5 + ax^4 + bx^3 + cx^2 + dx + 1$. Ta có $P'(x) = 5x^4 + 4ax^3 + 3bx^2 + 2cx + d$, $P''(x) = 20x^3 + 12ax^2 + 6bx + 2c$, $P'''(x) = 60x^2 + 24ax + 6b$. Do $P(x)$ có năm nghiệm thực phân biệt nên $P'''(x)$ có hai nghiệm phân biệt, vì vậy $\Delta' = 144a^2 - 360b > 0 \Rightarrow 2a^2 > 5b$ (1).

Khi đó $Q(x) = x^5 + dx^4 + cx^3 + bx^2 + ax + 1$ cũng có năm nghiệm phân biệt. Tương tự ta có $2d^2 > 5c$ (2). Từ (1) và (2) suy ra $2(a^2 + d^2) > 5(b + c)$.

## Bài tập luyện tập

1. Biết phương trình $ax^3 + bx^2 + cx + d = 0$ ($a \ne 0$) có ba nghiệm số dương $\alpha, \beta, \gamma$. Chứng minh rằng $\alpha^7 + \beta^7 + \gamma^7 \ge -\dfrac{b^3c^2}{81a^5}$. Đẳng thức xảy ra khi nào?
2. Giả sử phương trình $x^3 + (6a^2 - 5)x^2 - x - 2a^3 = 0$ ($a \ge 0$) có ba nghiệm $\alpha, \beta, \gamma$. Chứng minh rằng $\alpha\beta\gamma(\alpha + \beta + \gamma) + \alpha\beta + \beta\gamma + \gamma\alpha \le \sqrt{2} - 1$.
3. *(VMO 1999)* Xét các số thực $a, b$ sao cho phương trình $ax^3 - x^2 + bx - 1 = 0$ có ba nghiệm thực dương (các nghiệm có thể bằng nhau). Tìm giá trị nhỏ nhất của biểu thức $P = \dfrac{5a^2 - 3ab + 2}{a^2(b - a)}$.
4. Gọi $\alpha, \beta, \gamma$ là ba nghiệm thực của phương trình $ax^3 + bx^2 + cx - a = 0$ ($a \ne 0$). Chứng minh $\dfrac{\sqrt{2} }{\alpha} + \dfrac{\sqrt{3} }{\beta} - \dfrac{\sqrt{2 + \sqrt{3} } }{\gamma} \le \alpha^2 + \beta^2 + \gamma^2$. Dấu bằng xảy ra khi nào?
5. Chứng minh rằng nếu $x_0$ là nghiệm của phương trình $x^3 + ax^2 + bx + c = 0$ thì $x_0^2 \le 1 + a^2 + b^2 + c^2$.
6. Cho phương trình $x^4 + ax^3 + bx^2 + cx + 1 = 0$ có nghiệm. Chứng minh rằng $a^2 + b^2 + c^2 \ge \dfrac{4}{3}$.
7. Giả sử phương trình $x^4 + bx^3 + cx^2 + bx + 1 = 0$ có nghiệm. Chứng minh rằng $b^2 + (c - 2)^2 > 3$.
8. Cho bốn số dương $a, b, c, d$. Giả sử phương trình $ax^4 - ax^3 + bx^2 - cx + d = 0$ có bốn nghiệm thuộc khoảng $\left(0; \dfrac{1}{2}\right)$ (không nhất thiết phân biệt). Chứng minh $21a + 164c \ge 80b + 320d$.
9. *(Chinese Girls' Mathematics Olympiad 2009)* Giả sử phương trình $ax^3 + bx^2 + cx + d = 0$ có ba nghiệm thực dương và $d < 0$. Chứng minh bất đẳng thức $2b^3 + 9a^2d - 7abc < 0$.
10. Giả sử phương trình $x^n + a_1x^{n-1} + a_2x^{n-2} + \cdots + a_n = 0$ ($n \ge 2$) có các nghiệm thực $\alpha_1, \alpha_2, \ldots, \alpha_n$. Cho $x_0 > \max\{\alpha_1; \alpha_2; \ldots; \alpha_n\}$. Chứng minh rằng $f(x_0 + 1)\left(\dfrac{1}{x_0 - \alpha_1} + \dfrac{1}{x_0 - \alpha_2} + \cdots + \dfrac{1}{x_0 - \alpha_n}\right) \ge 2n^2$ trong đó $f(x) = x^n + a_1x^{n-1} + a_2x^{n-2} + \cdots + a_n$.
