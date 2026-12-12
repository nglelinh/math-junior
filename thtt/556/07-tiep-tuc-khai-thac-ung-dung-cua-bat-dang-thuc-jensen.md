---
layout: thtt_article
title: "Tiếp tục khai thác ứng dụng của bất đẳng thức Jensen"
slug: "tiep-tuc-khai-thac-ung-dung-cua-bat-dang-thuc-jensen"
section: "Phương pháp giải toán"
author: "Cao Minh Quang"
issue: 556
month: 10
year: 2023
magazine_pages: "35–42"
pages: "35–42"
lang: vi
permalink: /thtt/556/tiep-tuc-khai-thac-ung-dung-cua-bat-dang-thuc-jensen/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/556/photos/sec-pp-giai-toan.webp' | relative_url }}" alt="Biểu trưng chuyên mục Phương pháp giải toán">
</figure>

*CAO MINH QUANG (GV THPT chuyên Nguyễn Bỉnh Khiêm, Vĩnh Long)*

Bất đẳng thức Jensen có nhiều ứng dụng trong giải các bài toán bất đẳng thức sơ cấp với nhiều biến số. Trong bài viết này, chúng tôi xin trình bày một số bài toán bất đẳng thức được giải bằng cách áp dụng bất đẳng thức Jensen một cách tinh tế. Bài viết cũng trình bày một tính chất thú vị từ sự kết hợp giữa tính đơn điệu và lồi lõm của hàm số trong việc chứng minh bất đẳng thức.

## 1. Bất đẳng thức Jensen

- Cho $f(x)$ là hàm lồi trên $(a; b)$. Giả sử $x_i \in (a; b)$, $\alpha_i > 0, \; i = 1, \dots, n$ và $\sum_{i=1}^n \alpha_i = 1$. Khi đó:

$$f\left(\sum_{i=1}^n \alpha_i x_i\right) \le \sum_{i=1}^n \alpha_i f(x_i).$$

Đẳng thức xảy ra khi $x_1 = x_2 = \dots = x_n$.

- Cho $f(x)$ là hàm lõm trên $(a; b)$. Giả sử $x_i \in (a; b)$, $\alpha_i > 0, \; i = 1, \dots, n$ và $\sum_{i=1}^n \alpha_i = 1$. Khi đó:

$$f\left(\sum_{i=1}^n \alpha_i x_i\right) \ge \sum_{i=1}^n \alpha_i f(x_i).$$

Đẳng thức xảy ra khi $x_1 = x_2 = \dots = x_n$.

**Hệ quả.** Cho $f(x)$ là hàm lồi (tương ứng, hàm lõm) trên $(a; b)$. Giả sử $x_i \in (a; b)$, $\alpha_i > 0, \; i = 1, \dots, n$. Khi đó:

$$f\left(\frac{\sum_{i=1}^n \alpha_i x_i}{\sum_{i=1}^n \alpha_i}\right) \le \frac{\sum_{i=1}^n \alpha_i f(x_i)}{\sum_{i=1}^n \alpha_i} \qquad \left(\text{tương ứng: } \ge\right).$$

Một điểm cần lưu ý, để sử dụng được bất đẳng thức Jensen trong giải bài toán bất đẳng thức, ta cần chuyển đổi (hoặc đánh giá) để một vế nào đó của bài toán về dạng $\sum_{i=1}^n f(x_i)$. Trên thực tế, ta thường áp dụng cho bài toán bất đẳng thức ba biến:

$$f(a) + f(b) + f(c) \le 3f\left(\frac{a + b + c}{3}\right) \quad \text{hoặc} \quad f(a) + f(b) + f(c) \ge 3f\left(\frac{a + b + c}{3}\right).$$

Sau đây là một số bài toán minh họa.

**Bài toán 1.** *Cho $a, b, c$ là các số thực dương và thỏa mãn điều kiện $a + b + c = 1$. Chứng minh rằng*

$$\frac{a}{\sqrt{1 + a^2} } + \frac{b}{\sqrt{1 + b^2} } + \frac{c}{\sqrt{1 + c^2} } \le \frac{3}{\sqrt{10} }.$$

**Lời giải.** Ta phát biểu lại bài toán dưới dạng $f(a) + f(b) + f(c) \le \dfrac{3}{\sqrt{10} }$, trong đó $f(x) = \dfrac{x}{\sqrt{1 + x^2} }, \; \forall x \in (0; 1)$.

Đạo hàm cấp một và đạo hàm cấp hai của hàm số này lần lượt là:

$$f'(x) = \frac{1}{\left(\sqrt{1 + x^2}\right)^3}, \qquad f''(x) = -\frac{3x}{\left(\sqrt{1 + x^2}\right)^5} < 0, \; \forall x \in (0; 1).$$

Do đó $f$ là một hàm lõm. Sử dụng bất đẳng thức Jensen, ta có:

$$f(a) + f(b) + f(c) \le 3f\left(\frac{a + b + c}{3}\right),$$

hay

$$\frac{a}{\sqrt{1 + a^2} } + \frac{b}{\sqrt{1 + b^2} } + \frac{c}{\sqrt{1 + c^2} } \le 3 \cdot \frac{\dfrac{a + b + c}{3} }{\sqrt{1 + \left(\dfrac{a + b + c}{3}\right)^2} } = \frac{3}{\sqrt{10} }.$$

Đẳng thức xảy ra khi và chỉ khi $a = b = c = \dfrac{1}{3}$.

**Bài toán 2.** *Cho $x, y, z$ là các số thực không âm và thỏa mãn điều kiện $x + y + z = 2$. Tìm giá trị nhỏ nhất của biểu thức*

$$P = \sqrt{x^3 + 1} + \sqrt{y^3 + 1} + \frac{5}{2}\sqrt{z + 1}.$$

**Lời giải.** Ý tưởng chính của bài toán này là đánh giá đại lượng $\sqrt{x^3 + 1} + \sqrt{y^3 + 1}$ qua đại lượng chứa $x + y$. Từ đó đưa về hàm một biến (theo $z$) để tiếp tục khảo sát và tìm giá trị nhỏ nhất.

Xét hàm số $f(t) = \sqrt{t^3 + 1}, \; t \in [0; 2]$. Đạo hàm cấp hai của hàm số này là:

$$f''(t) = \frac{3(t^4 + 4t)}{4\left(\sqrt{t^3 + 1}\right)^3} \ge 0, \quad \forall t \in [0; 2].$$

Vậy hàm số $f(t)$ lồi trên $[0; 2]$. Sử dụng bất đẳng thức Jensen, ta có:

$$\sqrt{x^3 + 1} + \sqrt{y^3 + 1} \ge 2\sqrt{\left(\frac{x + y}{2}\right)^3 + 1} = 2\sqrt{\left(\frac{2 - z}{2}\right)^3 + 1}.$$

Suy ra $P \ge 2\sqrt{\left(\dfrac{2 - z}{2}\right)^3 + 1} + \dfrac{5}{2}\sqrt{z + 1}$. Xét hàm số $g(z) = 2\sqrt{\left(\dfrac{2 - z}{2}\right)^3 + 1} + \dfrac{5}{2}\sqrt{z + 1}$ với $z \in [0; 2]$. Ta có:

$$g'(z) = -\frac{3(2 - z)^2}{2\sqrt{2(2 - z)^3 + 16} } + \frac{5}{4\sqrt{z + 1} } > 0, \quad \forall z \in [0; 2]$$

(BĐT luôn đúng vì nó tương đương với $(2 - z)^3\left[18(2 - z)^2 - 54(2 - z) + 50\right] + 25\left[8 - (2 - z)^3\right] > 0, \; \forall z \in [0; 2]$).

Do đó $g$ là hàm đồng biến trên $[0; 2]$. Suy ra: $P \ge g(0) = \dfrac{5 + 4\sqrt{2} }{2}$. Đẳng thức xảy ra khi và chỉ khi $z = 0$ và $x = y = 1$. Vậy $\min P = \dfrac{5 + 4\sqrt{2} }{2}$.

**Bài toán 3 [Crux problem 3114].** *Cho $a, b, c$ là các số thực dương và thỏa mãn điều kiện $\dfrac{1}{a + 1} + \dfrac{1}{b + 1} + \dfrac{1}{c + 1} = 2$. Chứng minh rằng*

$$\frac{1}{4a + 1} + \frac{1}{4b + 1} + \frac{1}{4c + 1} \ge 1.$$

**Lời giải.** Đặt $x = \dfrac{1}{a + 1}, \; y = \dfrac{1}{b + 1}, \; z = \dfrac{1}{c + 1}$ thì $x + y + z = 2$ và $a = \dfrac{1 - x}{x}, \; b = \dfrac{1 - y}{y}, \; c = \dfrac{1 - z}{z}$. Bất đẳng thức cần chứng minh được viết lại dưới dạng

$$\frac{x}{4 - 3x} + \frac{y}{4 - 3y} + \frac{z}{4 - 3z} \ge 1,$$

trong đó $x + y + z = 2$ và $x, y, z \in (0, 1)$. Xét hàm $f(t) = \dfrac{t}{4 - 3t}, \; t \in (0, 1)$. Ta có:

$$f'(t) = \frac{4}{(4 - 3t)^2}, \qquad f''(t) = \frac{24}{(4 - 3t)^3} > 0, \quad \forall t \in (0; 1).$$

Như vậy $f(t)$ là hàm lồi trên $(0, 1)$. Sử dụng bất đẳng thức Jensen, ta có:

$$f(x) + f(y) + f(z) \ge 3f\left(\frac{x + y + z}{3}\right) = 3f\left(\frac{2}{3}\right) = 1$$

hay $\dfrac{x}{4 - 3x} + \dfrac{y}{4 - 3y} + \dfrac{z}{4 - 3z} \ge 1$. Đẳng thức xảy ra khi và chỉ khi $x = y = z = \dfrac{2}{3}$ hay $a = b = c = \dfrac{1}{2}$.

*Nhận xét.* 1) Có thể giải đơn giản bằng đánh giá $(2t - 1)^2 \ge 0 \Leftrightarrow \dfrac{1}{4t + 1} \ge \dfrac{1}{t + 1} - \dfrac{1}{3}$ với mọi $t > 0$. 2) Kết quả tổng quát do tác giả đề xuất: Cho $x_1, x_2, \dots, x_n > 0 \; (n \ge 3)$ và $\sum_{i=1}^n \dfrac{1}{x_i + 1} \ge 1$. Chứng minh $\sum_{i=1}^n \dfrac{1}{4x_i + 1} \ge \dfrac{n}{4n - 3}$.

**Bài toán 4 [Bosina Hercegovina, 2002].** *Cho $a, b, c$ là các số thực thỏa mãn điều kiện $a^2 + b^2 + c^2 = 1$. Chứng minh rằng*

$$\frac{a^2}{1 + 2bc} + \frac{b^2}{1 + 2ca} + \frac{c^2}{1 + 2ab} \ge \frac{3}{5}.$$

**Lời giải.** Chú ý $1 + 2bc \le 1 + b^2 + c^2 = 2 - a^2$, nên

$$\frac{a^2}{1 + 2bc} + \frac{b^2}{1 + 2ca} + \frac{c^2}{1 + 2ab} \ge \frac{a^2}{2 - a^2} + \frac{b^2}{2 - b^2} + \frac{c^2}{2 - c^2}.$$

Ta cần chứng minh $\dfrac{a^2}{2 - a^2} + \dfrac{b^2}{2 - b^2} + \dfrac{c^2}{2 - c^2} \ge \dfrac{3}{5}$ với $a^2 + b^2 + c^2 = 1$. Xét hàm $f(t) = \dfrac{t}{2 - t}, \; t \in [0; 1]$. Ta có $f'(t) = \dfrac{2}{(2 - t)^2}$ và $f''(t) = \dfrac{4}{(2 - t)^3} > 0, \; \forall t \in [0; 1]$, nên $f(t)$ lồi trên $[0; 1]$. Theo Jensen:

$$f(a^2) + f(b^2) + f(c^2) \ge 3f\left(\frac{a^2 + b^2 + c^2}{3}\right) = \frac{3}{5}.$$

**Bài toán 5.** *Cho $a, b, c, d$ là các số thực dương. Chứng minh rằng*

$$\left(\frac{2b + c + d}{2a + c + d}\right)^3 + \left(\frac{2c + d + a}{2b + d + a}\right)^3 + \left(\frac{2d + a + b}{2c + a + b}\right)^3 + \left(\frac{2a + b + c}{2d + b + c}\right)^3 \ge 4.$$

**Lời giải.** Chuẩn hóa $a + b + c + d = 1$. Đặt $x = a - b, \; y = b - c, \; z = c - d, \; t = d - a$. Khi đó $x + y + z + t = 0$. Bất đẳng thức tương đương với

$$\left(\frac{1 - x}{1 + x}\right)^3 + \left(\frac{1 - y}{1 + y}\right)^3 + \left(\frac{1 - z}{1 + z}\right)^3 + \left(\frac{1 - t}{1 + t}\right)^3 \ge 4.$$

Xét hàm số $f(u) = \left(\dfrac{1 - u}{1 + u}\right)^3, \; u \in (-1; 1)$. Ta có:

$$f'(u) = -6 \cdot \frac{(1 - u)^2}{(1 + u)^4}, \qquad f''(u) = \frac{12(1 - u)(3 - u)}{(1 + u)^5} > 0, \quad \forall u \in (-1; 1).$$

Suy ra $f(u)$ lồi trên $(-1; 1)$. Sử dụng bất đẳng thức Jensen, ta có:

$$f(x) + f(y) + f(z) + f(t) \ge 4f\left(\frac{x + y + z + t}{4}\right) = 4f(0) = 4.$$

**Bài toán 6 [Crux problem 3444].** *Cho $a, b, c$ là các số thực dương và thỏa mãn điều kiện $a + b + c = 1$. Chứng minh*

$$\frac{ab}{3a^2 + 2b + 3} + \frac{bc}{3b^2 + 2c + 3} + \frac{ca}{3c^2 + 2a + 3} \le \frac{1}{12}.$$

**Lời giải.** Sử dụng bất đẳng thức Cauchy ta có:

$$\begin{aligned}
\frac{ab}{3a^2 + 2b + 3} &= \frac{3ab}{(3a - 1)^2 + 6a + (6b + 8)} \le \frac{3ab}{6a + (6b + 8)} = \frac{3ab}{2} \cdot \frac{1}{(3a + 2) + (3b + 2)} \\
&\le \frac{3ab}{2} \cdot \frac{1}{4}\left(\frac{1}{3a + 2} + \frac{1}{3b + 2}\right) = \frac{3}{8}\left(\frac{ab}{3a + 2} + \frac{ab}{3b + 2}\right).
\end{aligned}$$

Tương tự cho hai phân thức còn lại rồi cộng vế theo vế:

$$\frac{ab}{3a^2 + 2b + 3} + \frac{bc}{3b^2 + 2c + 3} + \frac{ca}{3c^2 + 2a + 3} \le \frac{3}{8}\left(\frac{a(1 - a)}{3a + 2} + \frac{b(1 - b)}{3b + 2} + \frac{c(1 - c)}{3c + 2}\right) = \frac{3}{8}\big(f(a) + f(b) + f(c)\big),$$

với $f(x) = \dfrac{x(1 - x)}{3x + 2}, \; x \in (0, 1)$. Ta có $f'(x) = \dfrac{-3x^2 - 4x + 2}{(3x + 2)^2}$ và $f''(x) = -\dfrac{20}{(3x + 2)^3} < 0, \; \forall x \in (0, 1)$. Do đó $f$ lõm trên $(0, 1)$, suy ra:

$$f(a) + f(b) + f(c) \le 3f\left(\frac{a + b + c}{3}\right) = 3f\left(\frac{1}{3}\right) = \frac{2}{9} \Rightarrow \text{VT} \le \frac{3}{8} \cdot \frac{2}{9} = \frac{1}{12}.$$

**Bài toán 7 [Bencze, Crux problem 3214].** *Cho $ABC$ là một tam giác nhọn. Chứng minh rằng:*

*a) $\dfrac{\tan A}{A} + \dfrac{\tan B}{B} + \dfrac{\tan C}{C} > \left(\dfrac{6}{\pi}\right)^2$;*

*b) $A\cot A + B\cot B + C\cot C < \left(\dfrac{\pi}{2}\right)^2$.*

**Lời giải.** Trước hết, với mọi $x \in \left(0; \dfrac{\pi}{2}\right)$ ta chứng minh: (i) $\tan x - x > 0$ (vì $f(x) = \tan x - x$ có $f'(x) = \frac{1}{\cos^2 x} - 1 \ge 0$ trên $\left[0; \frac{\pi}{2}\right)$); và (ii) $x\tan^2 x + x - \tan x > 0$ (vì $g(x) = x\tan^2 x + x - \tan x$ có $g'(x) = 2x(\tan^3 x + \tan x) \ge 0$ trên $\left[0; \frac{\pi}{2}\right)$).

a) Xét $h(x) = \dfrac{\tan x}{x}$ với $x \in \left(0; \dfrac{\pi}{2}\right)$. Ta có:

$$h'(x) = \frac{\dfrac{x}{\cos^2 x} - \tan x}{x^2}, \qquad h''(x) = \frac{2x\tan x(x\tan^2 x + x - \tan x) + 2(\tan x - x)}{x^3} > 0.$$

Vậy $h$ lồi trên $\left(0; \dfrac{\pi}{2}\right)$. Theo Jensen:

$$h(A) + h(B) + h(C) \ge 3h\left(\frac{A + B + C}{3}\right) \Rightarrow \frac{\tan A}{A} + \frac{\tan B}{B} + \frac{\tan C}{C} \ge \frac{9\sqrt{3} }{\pi} > \left(\frac{6}{\pi}\right)^2.$$

b) Xét $k(x) = x\cot x$ với $x \in \left(0; \dfrac{\pi}{2}\right)$. Ta có $k''(x) = -\dfrac{2(\tan x - x)}{\tan x \cdot \sin^2 x} < 0$. Theo Jensen:

$$k(A) + k(B) + k(C) \le 3k\left(\frac{A + B + C}{3}\right) \Rightarrow A\cot A + B\cot B + C\cot C \le \frac{\pi}{\sqrt{3} } < \left(\frac{\pi}{2}\right)^2.$$

**Bài toán 8 [Crux problem 4708].** *Cho $\alpha, \beta, \gamma$ là các góc của một tam giác. Chứng minh rằng*

$$\frac{\cot\alpha + \cot\beta + \cot\gamma}{3} \le \cot\left(\frac{3}{\dfrac{1}{\alpha} + \dfrac{1}{\beta} + \dfrac{1}{\gamma} }\right).$$

**Lời giải.** Đặt $s = \dfrac{1}{\alpha} + \dfrac{1}{\beta} + \dfrac{1}{\gamma}$ và $f(x) = x\cot x$ với $x \in (0; \pi)$. Sử dụng $\cos x \le 1$ và $\sin x \le x$ ta có:

$$f'(x) = \frac{\cos x \sin x - x}{\sin^2 x} \le \frac{\sin x - x}{\sin^2 x} \le 0, \quad \forall x \in (0; \pi)$$

$\Rightarrow f$ nghịch biến trên $(0; \pi)$, nên $f(x) \le \lim_{x \to 0^+} f(x) = 1$. Ta cũng có:

$$f''(x) = \frac{-2(1 - x\cot x)}{\sin^2 x} = \frac{-2(1 - f(x))}{\sin^2 x} \le 0, \quad \forall x \in (0; \pi).$$

Do đó $f$ là hàm lõm trên $(0; \pi)$. Theo bất đẳng thức Jensen với bộ trọng số $\dfrac{1}{s\alpha} + \dfrac{1}{s\beta} + \dfrac{1}{s\gamma} = 1$, ta có:

$$\frac{1}{s\alpha}f(\alpha) + \frac{1}{s\beta}f(\beta) + \frac{1}{s\gamma}f(\gamma) \le \left(\frac{1}{s\alpha}\cdot\alpha + \frac{1}{s\beta}\cdot\beta + \frac{1}{s\gamma}\cdot\gamma\right)\cot\left(\frac{1}{s\alpha}\cdot\alpha + \frac{1}{s\beta}\cdot\beta + \frac{1}{s\gamma}\cdot\gamma\right)$$

$$\Leftrightarrow \frac{\cot\alpha + \cot\beta + \cot\gamma}{3} \le \cot\frac{3}{\dfrac{1}{\alpha} + \dfrac{1}{\beta} + \dfrac{1}{\gamma} }.$$

Đẳng thức xảy ra $\Leftrightarrow \alpha = \beta = \gamma \Leftrightarrow$ tam giác đã cho là tam giác đều.

**Bài toán 9 [Crux problem 4805].** *Cho $a, b, c$ là các số thực dương và thỏa mãn điều kiện $ab + bc + ca = 4abc$. Chứng minh rằng*

$$\frac{1}{\sqrt[a]{a} } + \frac{1}{\sqrt[b]{b} } + \frac{1}{\sqrt[c]{c} } \ge 4\sqrt[3]{\frac{4}{3} }.$$

**Lời giải.** Từ điều kiện ta có $\dfrac{1}{a} + \dfrac{1}{b} + \dfrac{1}{c} = 4$. Đặt $x = \dfrac{1}{a}, \; y = \dfrac{1}{b}, \; z = \dfrac{1}{c}$ thì $x, y, z > 0$ và $x + y + z = 4$. Bất đẳng thức trở thành $x^x + y^y + z^z \ge 4\sqrt[3]{\dfrac{4}{3} }$.

Xét hàm số $h(t) = t^t, \; t \in (0; 4)$. Từ $\ln h = t\ln t$, lấy đạo hàm hai vế theo $t$ ta có $h' = (\ln t + 1)h$ và

$$h'' = h'(\ln t + 1) + h \cdot \frac{1}{t} = h\left((\ln t + 1)^2 + \frac{1}{t}\right) > 0, \quad \forall t \in (0; 4).$$

Suy ra $h$ lồi trên $(0; 4)$. Theo Jensen:

$$h(x) + h(y) + h(z) \ge 3h\left(\frac{x + y + z}{3}\right) \Rightarrow x^x + y^y + z^z \ge 3\left(\frac{4}{3}\right)^{4/3} = 4\sqrt[3]{\frac{4}{3} }.$$

Đẳng thức xảy ra $\Leftrightarrow x = y = z = \dfrac{4}{3}$ hay $a = b = c = \dfrac{3}{4}$.

**Bài toán 10 [Crux problem 3182].** *Cho $a, b, c$ là các số thực dương và số thực $p \in (0; 1)$. Chứng minh rằng*

$$\frac{a}{(b + c)^p} + \frac{b}{(c + a)^p} + \frac{c}{(a + b)^p} \ge \frac{1}{2^p}\left(a^{1-p} + b^{1-p} + c^{1-p}\right).$$

**Lời giải.** Chuẩn hóa $a + b + c = 1$. Bất đẳng thức trở thành $\dfrac{a}{(1 - a)^p} + \dfrac{b}{(1 - b)^p} + \dfrac{c}{(1 - c)^p} \ge \dfrac{1}{2^p}(a^{1-p} + b^{1-p} + c^{1-p})$.

Giả sử $a \ge b \ge c$ thì $\dfrac{1}{1 - a} \ge \dfrac{1}{1 - b} \ge \dfrac{1}{1 - c}$. Sử dụng bất đẳng thức Chebyshev và Cauchy ta nhận được:

$$\frac{a}{(1 - a)^p} + \frac{b}{(1 - b)^p} + \frac{c}{(1 - c)^p} \ge \frac{1}{3}(a + b + c)\left(\frac{1}{(1 - a)^p} + \frac{1}{(1 - b)^p} + \frac{1}{(1 - c)^p}\right) \ge \frac{1}{\sqrt[3]{\big((1 - a)(1 - b)(1 - c)\big)^p} } \ge \frac{3^p}{2^p}.$$

Để hoàn tất, ta chỉ cần chứng minh $a^{1-p} + b^{1-p} + c^{1-p} \le 3^p$. Xét $f(t) = t^{1-p}$ với $t \in (0; 1)$, có $f'(t) = (1 - p)t^{-p}$ và $f''(t) = -p(1 - p)t^{-p-1} < 0$, nên $f$ lõm trên $(0; 1)$. Theo Jensen: $f(a) + f(b) + f(c) \le 3f\left(\frac{1}{3}\right) = 3^p$. Bài toán được chứng minh.

**Bài toán 11 [IMO 2009].** *Cho $a, b, c$ là các số thực dương và thỏa mãn điều kiện $\dfrac{1}{a} + \dfrac{1}{b} + \dfrac{1}{c} = a + b + c$. Chứng minh rằng*

$$\frac{1}{(2a + b + c)^2} + \frac{1}{(a + 2b + c)^2} + \frac{1}{(a + b + 2c)^2} \le \frac{3}{16}.$$

**Lời giải.** Đưa bất đẳng thức về dạng đồng bậc:

$$\frac{(a + b + c)^2}{(2a + b + c)^2} + \frac{(a + b + c)^2}{(a + 2b + c)^2} + \frac{(a + b + c)^2}{(a + b + 2c)^2} \le \left(\frac{1}{a} + \frac{1}{b} + \frac{1}{c}\right)(a + b + c) \cdot \frac{3}{16}.$$

Chuẩn hóa $a + b + c = 1$. Khi đó ta cần chứng minh: $\dfrac{1}{(1 + a)^2} + \dfrac{1}{(1 + b)^2} + \dfrac{1}{(1 + c)^2} \le \dfrac{3}{16}\left(\dfrac{1}{a} + \dfrac{1}{b} + \dfrac{1}{c}\right)$.

Xét hàm số $f(x) = \dfrac{x}{(1 + x)^2}$ với $x \in (0; 1)$. Ta có $f'(x) = \dfrac{1 - x}{(1 + x)^3} > 0$ và $f''(x) = \dfrac{2x - 4}{(1 + x)^4} < 0, \; \forall x \in (0; 1)$. Vậy $f$ đồng biến và lõm trên $(0; 1)$. Sử dụng hệ quả của bất đẳng thức Jensen, ta có:

$$\frac{1}{a} \cdot \frac{a}{(1 + a)^2} + \frac{1}{b} \cdot \frac{b}{(1 + b)^2} + \frac{1}{c} \cdot \frac{c}{(1 + c)^2} \le \left(\frac{1}{a} + \frac{1}{b} + \frac{1}{c}\right) \cdot \frac{y}{(1 + y)^2},$$

trong đó $y = \dfrac{3}{\dfrac{1}{a} + \dfrac{1}{b} + \dfrac{1}{c} }$. Chú ý rằng $0 < y \le \dfrac{a + b + c}{3} = \dfrac{1}{3}$ và $f$ đồng biến trên $(0; 1)$, nên:

$$\frac{1}{(1 + a)^2} + \frac{1}{(1 + b)^2} + \frac{1}{(1 + c)^2} \le \left(\frac{1}{a} + \frac{1}{b} + \frac{1}{c}\right) f\left(\frac{1}{3}\right) = \frac{3}{16}\left(\frac{1}{a} + \frac{1}{b} + \frac{1}{c}\right).$$

Đẳng thức xảy ra khi $a = b = c = \dfrac{1}{3}$.

*Nhận xét.* Cách tiếp cận bằng bất đẳng thức Jensen giúp sử dụng giả thiết $\frac{1}{a} + \frac{1}{b} + \frac{1}{c} = a + b + c$ gọn hơn; lưu ý tránh lỗi khi chuẩn hóa $a + b + c = 1$ không dẫn đến $\frac{1}{a} + \frac{1}{b} + \frac{1}{c} = 1$.

## 2. Một hướng phát triển

**Định lý.** *Giả sử $(a, b)$ là một khoảng nào đó có chứa các số thực dương. Khi đó:*

1) *Nếu hàm $f$ đồng biến và lồi trên $(a, b)$ thì với mọi $x_i \ge 0, \; x_i \in (a, b), \; i = 1, 2, \dots, n$, ta có:*

$$f(x_1) + f(x_2) + \dots + f(x_n) \ge n f\left(\frac{x_1 + x_2 + \dots + x_n}{n}\right) \ge n f\left(\sqrt[n]{x_1 x_2 \dots x_n}\right).$$

2) *Nếu hàm $f$ nghịch biến và lõm trên $(a, b)$ thì với mọi $x_i \ge 0, \; x_i \in (a, b), \; i = 1, 2, \dots, n$, ta có:*

$$f(x_1) + f(x_2) + \dots + f(x_n) \le n f\left(\frac{x_1 + x_2 + \dots + x_n}{n}\right) \le n f\left(\sqrt[n]{x_1 x_2 \dots x_n}\right).$$

*Đẳng thức xảy ra khi và chỉ khi $x_1 = x_2 = \dots = x_n$.*

**Bài toán 12 [Irish, 2002].** *Cho $a, b, c \in (0, 1)$. Chứng minh rằng $\dfrac{a}{1 - a} + \dfrac{b}{1 - b} + \dfrac{c}{1 - c} \ge \dfrac{3\sqrt[3]{abc} }{1 - \sqrt[3]{abc} }$.*

**Lời giải.** Xét hàm $f(t) = \dfrac{t}{1 - t}, \; t \in (0, 1)$. Ta có $f'(t) = \dfrac{1}{(1 - t)^2} > 0$, $f''(t) = \dfrac{2}{(1 - t)^3} > 0$, nên $f$ đồng biến và lồi trên $(0; 1)$. Sử dụng định lý trên ta có:

$$f(a) + f(b) + f(c) \ge 3f\left(\frac{a + b + c}{3}\right) \ge 3f(\sqrt[3]{abc}) = \frac{3\sqrt[3]{abc} }{1 - \sqrt[3]{abc} }.$$

**Bài toán 13.** *Cho các số thực dương $a, b, c$ thỏa mãn $a^2 + b^2 + c^2 = 3$. Chứng minh rằng*

$$\frac{1}{\sqrt{1 + 8a} } + \frac{1}{\sqrt{1 + 8b} } + \frac{1}{\sqrt{1 + 8c} } \ge 1.$$

**Lời giải.** Xét hàm số $f(x) = \dfrac{1}{\sqrt{1 + 8x} }, \; x \in (0; \sqrt{3})$. Ta có $f'(x) = -\dfrac{4}{\left(\sqrt{1 + 8x}\right)^3} < 0$, $f''(x) = \dfrac{48}{\left(\sqrt{1 + 8x}\right)^5} > 0$. Sử dụng bất đẳng thức Jensen và tính nghịch biến của $f$ kết hợp $a + b + c \le \sqrt{3(a^2 + b^2 + c^2)} = 3$:

$$\frac{1}{\sqrt{1 + 8a} } + \frac{1}{\sqrt{1 + 8b} } + \frac{1}{\sqrt{1 + 8c} } \ge \frac{3}{\sqrt{1 + \dfrac{8(a + b + c)}{3} } } \ge \frac{3}{\sqrt{1 + \dfrac{8\sqrt{3(a^2 + b^2 + c^2)} }{3} } } = 1.$$

Đẳng thức xảy ra khi $a = b = c = 1$.

**Bài toán 14.** *Cho $x_1, x_2, \dots, x_n > 0$ và $\prod_{i=1}^n (3x_i + 1) \le 2^n$. Chứng minh rằng $\sum_{i=1}^n \dfrac{1}{6x_i + 1} \ge \dfrac{n}{3}$.*

**Lời giải.** Đặt $y_i = \dfrac{1}{3x_i + 1}$ thì $x_i = \dfrac{1 - y_i}{3y_i}$ ($i = 1, 2, \dots, n$) và $\prod_{i=1}^n y_i \ge \dfrac{1}{2^n}$. Ta cần chứng minh $\sum_{i=1}^n \dfrac{y_i}{2 - y_i} \ge \dfrac{n}{3}$. Xét hàm $f(u) = \dfrac{u}{2 - u}, \; u \in (0; 1)$, có $f'(u) = \dfrac{2}{(2 - u)^2} > 0$ và $f''(u) = \dfrac{4}{(2 - u)^3} > 0$, nên $f$ đồng biến và lồi trên $(0; 1)$. Kết hợp Jensen và Cauchy:

$$\sum_{i=1}^n \frac{y_i}{2 - y_i} = \sum_{i=1}^n f(y_i) \ge n f\left(\frac{1}{n}\sum_{i=1}^n y_i\right) \ge n f\left(\sqrt[n]{\prod_{i=1}^n y_i}\right) \ge n f\left(\frac{1}{2}\right) = \frac{n}{3}.$$

## Bài tập

1. Cho $x, y, z$ là các số thực dương có tổng bằng $1$. Tìm giá trị nhỏ nhất của biểu thức $P = \dfrac{x}{\sqrt{1 - x} } + \dfrac{y}{\sqrt{1 - y} } + \dfrac{z}{\sqrt{1 - z} }$.
2. **[Crux problem 4007].** Cho $a, b, c$ là các số thực dương và thỏa mãn điều kiện $a^2 + b^2 + c^2 = 12$. Chứng minh rằng $(a^3 + 4a + 8)(b^3 + 4b + 8)(c^3 + 4c + 8) \le 24^3$.
3. Cho $a, b, c$ là các số thực dương. Chứng minh rằng $\dfrac{a}{(b + c)^2} + \dfrac{b}{(c + a)^2} + \dfrac{c}{(a + b)^2} \ge \dfrac{9}{4(a + b + c)}$.
4. **[Poland 1996].** Cho $a, b, c \ge -\dfrac{3}{4}$ và thỏa mãn điều kiện $a + b + c = 1$. Chứng minh rằng $\dfrac{a}{a^2 + 1} + \dfrac{b}{b^2 + 1} + \dfrac{c}{c^2 + 1} \le \dfrac{9}{10}$.
5. Cho $a, b, c \in (0, 1)$ và thỏa mãn điều kiện $abc = \dfrac{1}{8}$. Chứng minh $\dfrac{a}{1 - a^2} + \dfrac{b}{1 - b^2} + \dfrac{c}{1 - c^2} \ge 2$.
6. Cho $n \ge 2$ và $x_1, x_2, \dots, x_n$ là các số thực dương và thỏa mãn điều kiện $\sum_{i=1}^n \dfrac{1}{2x_i + 1} \ge 1$. Chứng minh rằng $\sum_{i=1}^n \dfrac{1}{6x_i + 1} \ge \dfrac{n}{3n - 2}$.
7. Cho $n \ge 2$ và $x_1, x_2, \dots, x_n$ là các số thực dương và thỏa mãn điều kiện $\sum_{i=1}^n \dfrac{x_i}{x_i + 2} \le 1$. Chứng minh rằng $\sum_{i=1}^n \dfrac{1}{x_i + 1} \ge \dfrac{n(n - 1)}{n}$ *(theo nguyên bản tạp chí)*.
8. Cho $a, b, c$ là các số thực dương và thỏa mãn điều kiện $a + b + c = 3$. Tìm giá trị lớn nhất của biểu thức $P = (a + \sqrt{1 + a^2})^b (b + \sqrt{1 + b^2})^c (c + \sqrt{1 + c^2})^a$.
9. **[Crux problem 4044].** Cho $x, y, z$ là các số thực dương và thỏa mãn điều kiện $x + y + z = 1$. Chứng minh rằng $\dfrac{x + 1}{x^3 + 1} + \dfrac{y + 1}{y^3 + 1} + \dfrac{z + 1}{z^3 + 1} \le \dfrac{27}{7}$.
10. **[Crux problem 4857].** Cho $a, b, c$ là các số thực dương thỏa mãn điều kiện $a + b + c = \dfrac{3}{2}$. Chứng minh rằng $a^a b^b + b^b c^c + c^c a^a \ge \dfrac{3}{2}$.
