---
layout: thtt_article
title: "Ứng dụng định lý Lagrange trong bài toán chứng minh sự tồn tại của các đại lượng toán học"
slug: 05-ung-dung-dinh-ly-lagrange-chung-minh-su-ton-tai
section: "Phương pháp giải toán"
author: "Trần Trung Dũng (B12D48, T31, Bộ Công An)"
issue: 490
month: "04"
year: 2018
magazine_pages: "18–22"
pages: "18–22"
lang: vi
permalink: /thtt/490/05-ung-dung-dinh-ly-lagrange-chung-minh-su-ton-tai/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/490/photos/header-phuong-phap.webp' | relative_url }}" alt="Phương pháp giải toán">
</figure>

Định lý Lagrange là một trong những định lý quan trọng nhất của chương trình giải tích sơ cấp, có ứng dụng rộng rãi trong tìm giới hạn dãy số, biện luận số nghiệm phương trình, chứng minh bất đẳng thức và đặc biệt là các bài toán chứng minh sự tồn tại của các giá trị thỏa mãn đẳng thức hay bất đẳng thức trên khoảng cho trước.

**Định lý Lagrange.** *Cho $f$ là hàm xác định và liên tục trên đoạn $[a; b]$, có đạo hàm trên khoảng $(a; b)$. Khi đó tồn tại $c \in (a; b)$ sao cho*
$$f'(c) = \frac{f(b) - f(a)}{b - a}.$$

**Hệ quả.** *Nếu $f(a) = f(b)$ thì tồn tại $c \in (a; b)$ sao cho $f'(c) = 0$.*

## I. CÁC THÍ DỤ ĐIỂN HÌNH

**Thí dụ 1.** *Cho hàm số $f$ liên tục trên $[0; 1]$, có đạo hàm trên $(0; 1)$ thỏa mãn $f(0) = f(1) = 0$. Chứng minh rằng tồn tại $c \in (0; 1)$ sao cho $f'(c) = \dfrac{c}{c + 1} f(c)$.*

*Phân tích.* Cần tìm $g(x) = f(x)e^{h(x)}$ sao cho $g(0) = g(1) = 0$ và $h'(x) = \dfrac{-x}{x + 1}$. Chọn $h(x) = \ln(x + 1) - x \Rightarrow g(x) = f(x)\dfrac{x + 1}{e^x}$.

*Lời giải.* Đặt $g(x) = f(x)\dfrac{x + 1}{e^x}$. Dễ thấy $g(0) = g(1) = 0$, $g$ liên tục trên $[0; 1]$ và khả vi trên $(0; 1)$. Ta có
$$g'(x) = f'(x)\frac{x + 1}{e^x} + f(x)\frac{e^x - (x + 1)e^x}{(e^x)^2} = \frac{f'(x)(x + 1) - xf(x)}{e^x}.$$
Theo định lý Lagrange, tồn tại $c \in (0; 1)$ để $g'(c) = 0 \Leftrightarrow f'(c) = \dfrac{c}{c + 1}f(c)$.

**Thí dụ 2.** *Cho $f$ liên tục trên $\left[0; \dfrac{\pi}{6}\right]$, có đạo hàm trên $\left(0; \dfrac{\pi}{6}\right)$ thỏa mãn $f(0) = f\left(\dfrac{\pi}{6}\right) = 0$. Chứng minh tồn tại $\delta \in \left(0; \dfrac{\pi}{6}\right)$ sao cho $f'(\delta) = \dfrac{-f(\delta)}{\cos \delta}$.*

*Lời giải.* Đặt $g(x) = f(x)\sqrt{\dfrac{1 + \sin x}{1 - \sin x}}$. Do $0 \le \sin x \le \dfrac{1}{2}$ với $x \in \left[0; \dfrac{\pi}{6}\right]$ nên $g(x)$ liên tục trên $\left[0; \dfrac{\pi}{6}\right]$, khả vi trên $\left(0; \dfrac{\pi}{6}\right)$ và $g(0) = g\left(\dfrac{\pi}{6}\right) = 0$. Ta có
$$g'(x) = \sqrt{\frac{1 + \sin x}{1 - \sin x}}\left[f'(x) + \frac{f(x)}{\cos x}\right].$$
Áp dụng định lý Lagrange, tồn tại $\delta \in \left(0; \dfrac{\pi}{6}\right)$ để $g'(\delta) = 0 \Leftrightarrow f'(\delta) = \dfrac{-f(\delta)}{\cos \delta}$.

**Thí dụ 3.** *Cho $f: \mathbb{R} \to \mathbb{R}$ có đạo hàm cấp $2$ với $f\left(\dfrac{\pi}{6}\right) = \sqrt{3}\,f\left(\dfrac{\pi}{4}\right) = 3f\left(\dfrac{\pi}{3}\right)$. Chứng minh tồn tại $\delta \in \left(\dfrac{\pi}{6}; \dfrac{\pi}{3}\right)$ sao cho*
$$f''(\delta) = f(\delta)\frac{2(1 + \tan^2\delta)}{\tan^2\delta}.$$

*Phân tích.* Đặt $g(x) = f(x)\tan x$ để $g\left(\dfrac{\pi}{6}\right) = g\left(\dfrac{\pi}{4}\right) = g\left(\dfrac{\pi}{3}\right)$, từ đó có $a \in \left(\dfrac{\pi}{6}; \dfrac{\pi}{4}\right), b \in \left(\dfrac{\pi}{4}; \dfrac{\pi}{3}\right)$ với $g'(a) = g'(b) = 0$. Tiếp theo chọn $p(x) = g'(x)q(x)$ sao cho hệ số của $f'(x)$ trong $p'(x)$ triệt tiêu: $2(1 + \tan^2 x)q(x) + \tan x\, q'(x) = 0 \Rightarrow q(x) = \dfrac{1}{\tan^2 x}$.

*Lời giải.* Đặt $g(x) = f(x)\tan x$, ta có $g\left(\dfrac{\pi}{6}\right) = g\left(\dfrac{\pi}{4}\right) = g\left(\dfrac{\pi}{3}\right) = \sqrt{3}\,f\left(\dfrac{\pi}{3}\right)$, nên tồn tại $a \in \left(\dfrac{\pi}{6}; \dfrac{\pi}{4}\right)$ và $b \in \left(\dfrac{\pi}{4}; \dfrac{\pi}{3}\right)$ sao cho $g'(a) = g'(b) = 0$. Đặt $p(x) = \dfrac{g'(x)}{\tan^2 x}$ trên $\left[\dfrac{\pi}{6}; \dfrac{\pi}{3}\right]$, ta có $p(a) = p(b) = 0$, nên tồn tại $\delta \in (a; b) \subset \left(\dfrac{\pi}{6}; \dfrac{\pi}{3}\right)$ để $p'(\delta) = 0$. Mà
$$p'(x) = \frac{g''(x)\tan^2 x - g'(x)\cdot 2\tan x(1 + \tan^2 x)}{\tan^4 x} = \frac{f''(x)\tan^3 x - 2\tan x(1 + \tan^2 x)f(x)}{\tan^4 x},$$
do đó $f''(\delta) = f(\delta)\dfrac{2(1 + \tan^2\delta)}{\tan^2\delta}$.

**Thí dụ 4.** *Cho $f: \mathbb{R} \to \mathbb{R}$ có đạo hàm cấp hai với $f(0) = 0$. Chứng minh tồn tại $\delta \in \left(-\dfrac{\pi}{2}; \dfrac{\pi}{2}\right)$ sao cho $f''(\delta) = f(\delta)(1 + 2\tan^2\delta)$.*

*Lời giải.* Đặt $g(x) = f(x)\cos x$, ta có $g\left(-\dfrac{\pi}{2}\right) = g(0) = g\left(\dfrac{\pi}{2}\right) = 0$, nên tồn tại $a \in \left(-\dfrac{\pi}{2}; 0\right)$ và $b \in \left(0; \dfrac{\pi}{2}\right)$ sao cho $g'(a) = g'(b) = 0$. Đặt $p(x) = \dfrac{g'(x)}{\cos^2 x}$ trên $\left(-\dfrac{\pi}{2}; \dfrac{\pi}{2}\right)$, ta có $p(a) = p(b) = 0$, nên tồn tại $\delta \in (a; b)$ để $p'(\delta) = 0$. Vì
$$p'(x) = \frac{f''(x)\cos^3 x - f(x)(\cos^3 x + 2\sin^2 x\cos x)}{\cos^4 x},$$
suy ra $f''(\delta) = f(\delta)(1 + 2\tan^2\delta)$.

**Thí dụ 5.** *Cho hàm số $f$ liên tục và có đạo hàm trên $[0; 1]$, thỏa mãn $f(0) = 0, f(1) = 1$. Chứng minh tồn tại các số $c_1, c_2, \dots, c_{2018} \in (0; 1)$ sao cho*
$$\frac{1}{f'(c_1)} + \frac{1}{f'(c_2)} + \dots + \frac{1}{f'(c_{2018})} = 2018.$$

*Lời giải.* Do $f$ liên tục trên $[0; 1]$ với $f(0) = 0, f(1) = 1$, ta chọn được dãy $0 = x_1 < x_2 < \dots < x_{2019} = 1$ sao cho $f(x_i) = \dfrac{i - 1}{2018}$ ($i = \overline{1; 2019}$). Áp dụng định lý Lagrange trên mỗi khoảng $(x_i; x_{i+1})$ ($i = \overline{1; 2018}$), tồn tại $c_i \in (x_i; x_{i+1})$ sao cho
$$f'(c_i) = \frac{f(x_{i+1}) - f(x_i)}{x_{i+1} - x_i} = \frac{1}{2018(x_{i+1} - x_i)} \Rightarrow \frac{1}{f'(c_i)} = 2018(x_{i+1} - x_i).$$
Cộng vế theo vế: $\displaystyle\sum_{i=1}^{2018} \frac{1}{f'(c_i)} = 2018(x_{2019} - x_1) = 2018$.

## II. MỘT SỐ BÀI TOÁN KHÁC

**Thí dụ 1.** *Cho $f(x)$ liên tục trên $[a; b]$, có đạo hàm trên $(a; b)$ thỏa mãn $f(a) = -f(b) = \dfrac{a - b}{2}$ và $f\left(\dfrac{a + b}{2}\right) \ne 0$. Chứng minh tồn tại $c_1, c_2, c_3 \in (a; b)$ không đồng thời bằng nhau sao cho $f'(c_1)f'(c_2)f'(c_3) = 1$.*

*Lời giải.* Áp dụng định lý Lagrange trên $[a; b]$, tồn tại $c_1 \in (a; b)$ sao cho $f'(c_1) = \dfrac{f(b) - f(a)}{b - a} = 1$. Xét $g(x) = f(x) - \dfrac{b + a - 2x}{2}$ trên $[a; b]$; ta có $g(a) = a - b < 0$ và $g(b) = b - a > 0$, nên tồn tại $c \in (a; b)$ sao cho $g(c) = 0 \Leftrightarrow f(c) = \dfrac{b + a - 2c}{2}$. Áp dụng định lý Lagrange trên $(a; c)$ và $(c; b)$, tồn tại $c_2 \in (a; c), c_3 \in (c; b)$ sao cho
$$f'(c_2) = \frac{f(c) - f(a)}{c - a} = \frac{b - c}{c - a}, \qquad f'(c_3) = \frac{f(b) - f(c)}{b - c} = \frac{c - a}{b - c}.$$
Suy ra $f'(c_2)f'(c_3) = 1$, do đó $f'(c_1)f'(c_2)f'(c_3) = 1$ với $c_2 < c < c_3$.

**Thí dụ 2.** *Cho $f(x)$ liên tục trên $[a; b]$ và có đạo hàm trong $(a; b)$ với $0 < a < b$. Chứng tỏ tồn tại $c \in (a; b)$ sao cho*
$$f'(c) = \frac{1}{a - c} + \frac{1}{b - c} + \frac{1}{a + b}.$$

*Lời giải.* Xét $g(x) = (x - a)(x - b)e^{f(x) - \frac{x}{a+b}}$ trên $[a; b]$. Ta có $g(a) = g(b) = 0$, nên tồn tại $c \in (a; b)$ để $g'(c) = 0$. Vì
$$g'(x) = e^{f(x) - \frac{x}{a+b}}\left[(x - a) + (x - b) + (x - a)(x - b)\left(f'(x) - \frac{1}{a + b}\right)\right],$$
nên $(c - a) + (c - b) + (c - a)(c - b)\left(f'(c) - \dfrac{1}{a + b}\right) = 0 \Rightarrow f'(c) = \dfrac{1}{a - c} + \dfrac{1}{b - c} + \dfrac{1}{a + b}$.

**Thí dụ 3.** *Cho $\alpha, \beta > 1$ và hàm $f(x)$ có đạo hàm trên $[0; 1]$ thỏa mãn $f(0) = 0$, $f(x) > 0, \forall x \in (0; 1]$. Chứng minh tồn tại $c \in (0; 1)$ sao cho*
$$\alpha \frac{f'(c)}{f(c)} = \beta \frac{f'(1 - c)}{f(1 - c)}.$$

*Lời giải.* Xét $g(x) = (f(x))^\alpha (f(1 - x))^\beta$ trên $[0; 1]$. Ta có $g(0) = g(1) = 0$, nên tồn tại $c \in (0; 1)$ để $g'(c) = 0$:
$$\alpha (f(c))^{\alpha - 1} f'(c)(f(1 - c))^\beta = (f(c))^\alpha \beta (f(1 - c))^{\beta - 1} f'(1 - c).$$
Chia hai vế cho $(f(c))^\alpha (f(1 - c))^\beta > 0$, ta được điều phải chứng minh.

## III. BÀI TẬP ĐỀ NGHỊ

**Bài 1.** Cho hàm $f(x)$ liên tục trên $[0; 1]$, có đạo hàm trong $(0; 1)$ thỏa mãn: a) $f(0) = 0, f(1) = 1$; b) Tồn tại $k \in (0; 1)$ sao cho $\left|f\left(\dfrac{1}{2}\right) - \dfrac{1}{2}\right| \ge \dfrac{\sqrt{1 - k}}{2}$. Chứng minh tồn tại $x_1, x_2 \in (0; 1)$ và $x_1 \ne x_2$ sao cho $f'(x_1)f'(x_2) = k$.

**Bài 2.** Cho hàm $f$ có đạo hàm trên $[0; 1]$ và thỏa mãn $f(0) = 0, f(1) = 1$. Chứng minh rằng với $\alpha, \beta > 0$ tồn tại $c_1, c_2 \in (0; 1), c_1 \ne c_2$ sao cho $\dfrac{\alpha}{f'(c_1)} + \dfrac{\beta}{f'(c_2)} = \alpha + \beta$.

**Bài 3.** Cho hàm số $f(x)$ liên tục trên $[a; b]$ ($a < b$), có đạo hàm trong $(a; b)$. Chứng minh tồn tại $c \in (a; b)$ sao cho $\dfrac{2}{a - c} < f'(c) < \dfrac{2}{b - c}$.

**Bài 4.** Cho hàm số $f(x)$ liên tục trên $[a; b]$ ($a < b$), có đạo hàm trong $(a; b)$. Chứng minh tồn tại $c \in (a; b)$ sao cho $\dfrac{f'(c)}{f(c)} = \dfrac{1}{a - c} + \dfrac{1}{b - c}$.

**Bài 5.** Cho hàm số $f(x)$ có đạo hàm cấp hai trên $[0; \pi]$, $f''(x)$ liên tục trên $[0; \pi]$ thỏa mãn $f(0) = f(\pi) = 0$. Chứng minh tồn tại $c \in (0; \pi)$ sao cho $f''(c) = -f(c)$.
