---
layout: thtt_article
title: "Một số dạng toán về hàm số khi biết đồ thị hàm số y = f'(x) hoặc bảng xét dấu f'(x)"
slug: "04-mot-so-dang-toan-ve-so-ham-so-khi-biet-do-thi-hoac-bang-xet-dau-dao-ham"
section: "Chuẩn bị cho kỳ thi THPT Quốc gia"
author: "Nguyễn Đức Trung"
issue: 539
month: 5
year: 2022
magazine_pages: "9–17"
pages: "9–17"
lang: vi
permalink: /thtt/539/04-mot-so-dang-toan-ve-so-ham-so-khi-biet-do-thi-hoac-bang-xet-dau-dao-ham/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/539/photos/sec-chuan-bi-thpt-qg.webp' | relative_url }}" alt="Chuyên mục Chuẩn bị cho kỳ thi THPT Quốc gia">
</figure>

*NGUYỄN ĐỨC TRUNG (GV THPT Núi Thành, Quảng Nam)*

## Dạng 1. Các bài toán về hàm số $g(x) = f[u(x)]$ khi biết đồ thị hàm số $y = f'(x)$

**Phương pháp.**
- *Bước 1:* Tính $g'(x) = u'(x) \cdot f'[u(x)]$ và giải phương trình $g'(x) = 0$.
- *Bước 2:* Lập bảng biến thiên của hàm số $g(x)$ hoặc bảng xét dấu của $g'(x)$. Từ đó trả lời các yêu cầu của đề bài.

**Thí dụ 1.** *Cho hàm số $y = f(x)$ có đồ thị $y = f'(x)$ như hình sau. Hàm số $g(x) = f(3 - 2x)$ đồng biến trên khoảng nào dưới đây?*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/539/figures/fig-04-td1.svg' | relative_url }}" alt="Đồ thị y = f'(x) trong Thí dụ 1">
</figure>

A. $(1; +\infty)$ &emsp; B. $\left(\dfrac{1}{2}; 1\right)$ &emsp; C. $\left(0; \dfrac{1}{2}\right)$ &emsp; D. $\left(-\infty; \dfrac{1}{2}\right)$

**Lời giải.** Ta có $g'(x) = -2f'(3 - 2x)$.
$$g'(x) = 0 \Leftrightarrow f'(3 - 2x) = 0 \Leftrightarrow \left[\begin{aligned} &3 - 2x = 1 \\ &3 - 2x = 2 \end{aligned}\right. \Leftrightarrow \left[\begin{aligned} &x = 1 \\ &x = \frac{1}{2}. \end{aligned}\right.$$
Bảng xét dấu của $g'(x)$:

| $x$ | $-\infty$ | | $\frac{1}{2}$ | | $1$ | | $+\infty$ |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| $g'(x)$ | | $-$ | $0$ | $+$ | $0$ | $-$ | |

Từ bảng xét dấu của $g'(x)$ suy ra hàm số $g(x) = f(3 - 2x)$ đồng biến trên $\left(\dfrac{1}{2}; 1\right)$. **Chọn B.**

**Thí dụ 2.** *Cho hàm số $f(x)$ có bảng xét dấu $f'(x)$ như sau:*

| $x$ | $-\infty$ | | $-2$ | | $1$ | | $3$ | | $+\infty$ |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| $f'(x)$ | | $-$ | $0$ | $+$ | $0$ | $+$ | $0$ | $-$ | |

*Hàm số $g(x) = f(x^2 + 2x)$ đạt cực tiểu tại điểm:*
A. $x = -3$ &emsp; B. $x = -1$ &emsp; C. $x = 1$ &emsp; D. $x = -2$.

**Lời giải.** Ta có $g'(x) = (2x + 2) \cdot f'(x^2 + 2x)$.
$$g'(x) = 0 \Leftrightarrow (2x + 2) \cdot f'(x^2 + 2x) = 0 \Leftrightarrow \left[\begin{aligned} &2x + 2 = 0 \\ &f'(x^2 + 2x) = 0 \end{aligned}\right. \Leftrightarrow \left[\begin{aligned} &x = -1 \\ &x^2 + 2x = -2 \ (\text{vô nghiệm}) \\ &x^2 + 2x = 1 \\ &x^2 + 2x = 3 \end{aligned}\right. \Leftrightarrow \left[\begin{aligned} &x = -1 \\ &x = -1 - \sqrt{2} \\ &x = -1 + \sqrt{2} \\ &x = 1 \\ &x = -3 \end{aligned}\right.$$
(trong đó $x = -1 - \sqrt{2}$; $x = -1 + \sqrt{2}$ là các nghiệm bội chẵn của phương trình $g'(x) = 0$).

Bảng biến thiên:

| $x$ | $-\infty$ | | $-3$ | | $-1-\sqrt{2}$ | | $-1$ | | $-1+\sqrt{2}$ | | $1$ | | $+\infty$ |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| $g'(x)$ | | $+$ | $0$ | $-$ | $0$ | $-$ | $0$ | $+$ | $0$ | $+$ | $0$ | $-$ | |
| $g(x)$ | | $\nearrow$ | CĐ | $\searrow$ | | $\searrow$ | CT | $\nearrow$ | | $\nearrow$ | CĐ | $\searrow$ | |

Dựa vào bảng biến thiên, suy ra hàm số $g(x) = f(x^2 + 2x)$ đạt cực tiểu tại điểm $x = -1$. **Chọn B.**

*Chú ý:* Cách xét dấu $g'(x)$: Chọn giá trị $x = 0 \in (-1; -1 + \sqrt{2})$, ta có $g'(0) = 2f'(0) > 0$ (dựa theo bảng xét dấu của $f'(x)$), suy ra $g'(x) > 0,\ \forall x \in (-1; -1 + \sqrt{2})$.

**Thí dụ 3.** *Cho hàm số bậc năm $y = f(x)$ có đồ thị $y = f'(x)$ như hình bên. Hàm số $g(x) = f(x^3 + 3x^2)$ có bao nhiêu điểm cực trị?*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/539/figures/fig-04-td3.svg' | relative_url }}" alt="Đồ thị y = f'(x) trong Thí dụ 3">
</figure>

A. $4$ &emsp; B. $7$ &emsp; C. $6$ &emsp; D. $11$.

**Lời giải.** Ta có $g'(x) = (3x^2 + 6x) \cdot f'(x^3 + 3x^2)$. Do đó:
$$g'(x) = 0 \Leftrightarrow \left[\begin{aligned} &3x^2 + 6x = 0 \\ &f'(x^3 + 3x^2) = 0. \end{aligned}\right.$$
Ta có $3x^2 + 6x = 0 \Leftrightarrow \left[\begin{aligned} &x = 0 \\ &x = -2; \end{aligned}\right.$ và
$$f'(x^3 + 3x^2) = 0 \Leftrightarrow \left[\begin{aligned} &x^3 + 3x^2 = a < 0 \\ &x^3 + 3x^2 = 0 \\ &x^3 + 3x^2 = 4 \\ &x^3 + 3x^2 = b > 4. \end{aligned}\right.$$
Ta thấy:
- $x^3 + 3x^2 = 0 \Leftrightarrow x^2(x + 3) = 0 \Leftrightarrow x = 0;\ x = -3$;
- $x^3 + 3x^2 = 4 \Leftrightarrow (x - 1)(x + 2)^2 = 0 \Leftrightarrow x = 1;\ x = -2$.

Xét hàm số $h(x) = x^3 + 3x^2$ trên $\mathbb{R}$, có $h'(x) = 3x^2 + 6x$, $h'(x) = 0 \Leftrightarrow x = 0$ hoặc $x = -2$.
Bảng biến thiên của $h(x)$:

| $x$ | $-\infty$ | | $-3$ | | $-2$ | | $0$ | | $1$ | | $+\infty$ |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| $h'(x)$ | | $+$ | | $+$ | $0$ | $-$ | $0$ | $+$ | | $+$ | |
| $h(x)$ | $-\infty$ | $\nearrow$ | $0$ | $\nearrow$ | $4$ | $\searrow$ | $0$ | $\nearrow$ | $4$ | $\nearrow$ | $+\infty$ |

Dựa vào bảng biến thiên của $h(x)$, ta có:
- Phương trình $x^3 + 3x^2 = a < 0$ có duy nhất một nghiệm $x_1 < -3$.
- Phương trình $x^3 + 3x^2 = b > 4$ có duy nhất một nghiệm $x_2 > 1$.

Do đó, phương trình $g'(x) = 0$ có bốn nghiệm đơn phân biệt ($x_1, -3, 1, x_2$) và hai nghiệm bội ba ($x = 0, x = -2$) nên hàm số $y = g(x)$ có $6$ điểm cực trị. **Chọn C.**

**Thí dụ 4.** *Cho hàm số $y = f(x)$ có đạo hàm liên tục trên $\mathbb{R}$. Đồ thị hàm số $y = f'(x)$ như hình vẽ bên dưới. Có bao nhiêu giá trị nguyên của tham số $m$ để hàm số $g(x) = f(|x^3 + 2x| + m)$ có $5$ điểm cực trị?*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/539/figures/fig-04-td4.svg' | relative_url }}" alt="Đồ thị y = f'(x) trong Thí dụ 4">
</figure>

A. $2$ &emsp; B. $3$ &emsp; C. $4$ &emsp; D. Vô số

**Lời giải.** Từ đồ thị $f'(x)$ ta có $f'(x) = 0 \Leftrightarrow x \in \{-2; 1; 2\}$. Ta có:
$$g'(x) = (|x^3 + 2x| + m)' f'(|x^3 + 2x| + m) = \frac{(3x^2 + 2)(x^3 + 2x)}{|x^3 + 2x|} f'(|x^3 + 2x| + m).$$
Vì $g'(x)$ không xác định tại điểm $x = 0$ (và đổi dấu qua $x = 0$) nên $x = 0$ là một điểm cực trị của $g(x)$.
Ta có:
$$g'(x) = 0 \Leftrightarrow f'(|x^3 + 2x| + m) = 0 \Leftrightarrow \left[\begin{aligned} &|x^3 + 2x| = -2 - m \\ &|x^3 + 2x| = 1 - m \\ &|x^3 + 2x| = 2 - m. \end{aligned}\right.$$
Xét hàm số $h(x) = x^3 + 2x$ trên $\mathbb{R}$, có $h'(x) = 3x^2 + 2 > 0,\ \forall x \in \mathbb{R}$, nên $|h(x)|$ giảm từ $+\infty$ về $0$ trên $(-\infty; 0)$ và tăng từ $0$ lên $+\infty$ trên $(0; +\infty)$.

Từ bảng biến thiên của hàm số $|h(x)|$, ta có hàm số $g(x)$ có $5$ điểm cực trị
$$\Leftrightarrow \begin{cases} 1 - m > 0 \\ -2 - m \le 0 \end{cases} \Leftrightarrow -2 \le m < 1.$$
Vì $m \in \mathbb{Z}$ nên $m \in \{-2; -1; 0\}$. **Chọn B.**

**Thí dụ 5.** *Cho hàm số $f(x)$ có đạo hàm trên $\mathbb{R}$ là $f'(x) = (x - 1)(x + 3)$. Có bao nhiêu giá trị nguyên của tham số $m$ thuộc đoạn $[-5; 15]$ để hàm số $y = f(x^2 + 3x - m)$ đồng biến trên $(0; 2)$?*
A. $8$ &emsp; B. $21$ &emsp; C. $5$ &emsp; D. $6$.

**Lời giải.** Ta có $y' = (2x + 3) f'(x^2 + 3x - m)$; $f'(x) > 0 \Leftrightarrow \left[\begin{aligned} &x < -3 \\ &x > 1 \end{aligned}\right.$ và $f'(x) < 0 \Leftrightarrow -3 < x < 1$.
Hàm số $y = f(x^2 + 3x - m)$ đồng biến trên $(0; 2) \Leftrightarrow y' \ge 0,\ \forall x \in (0; 2)$. Vì $x \in (0; 2)$ nên $2x + 3 > 0$, do đó:
$$f'(x^2 + 3x - m) \ge 0,\ \forall x \in (0; 2) \Leftrightarrow \left[\begin{aligned} &x^2 + 3x - m \le -3 \\ &x^2 + 3x - m \ge 1 \end{aligned}\right.,\ \forall x \in (0; 2)$$
$$\Leftrightarrow \left[\begin{aligned} &m \ge \max_{[0; 2]} (x^2 + 3x + 3) \\ &m \le \min_{[0; 2]} (x^2 + 3x - 1) \end{aligned}\right. \Leftrightarrow \left[\begin{aligned} &m \ge 13 \\ &m \le -1. \end{aligned}\right.$$
Vì $m \in [-5; 15],\ m \in \mathbb{Z}$ nên $m \in \{-5; -4; -3; -2; -1; 13; 14; 15\}$. **Chọn A.**

**Thí dụ 6.** *Cho hàm số $y = f(x)$ có đạo hàm liên tục trên $\mathbb{R}$ và hàm số $y = f'(x)$ có đồ thị như hình vẽ. Tìm tất cả các giá trị của tham số $m$ để hàm số $g(x) = f(x + m)$ đạt cực đại tại điểm $x = 2$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/539/figures/fig-04-td6.svg' | relative_url }}" alt="Đồ thị y = f'(x) trong Thí dụ 6">
</figure>

A. $m = -3$ &emsp; B. $m = 2$ &emsp; C. $m = -2$ &emsp; D. $m = -1$.

**Lời giải.** Ta có $g'(x) = f'(x + m)$. Dựa vào đồ thị hàm số $y = f'(x)$ ta thấy:
$$g'(x) < 0 \Leftrightarrow f'(x + m) < 0 \Leftrightarrow \left[\begin{aligned} &x + m < -1 \\ &1 < x + m < 4 \end{aligned}\right. \Leftrightarrow \left[\begin{aligned} &x < -1 - m \\ &1 - m < x < 4 - m. \end{aligned}\right.$$
Bảng biến thiên:

| $x$ | $-\infty$ | | $-1-m$ | | $1-m$ | | $4-m$ | | $+\infty$ |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| $g'(x)$ | | $-$ | $0$ | $+$ | $0$ | $-$ | $0$ | $+$ | |
| $g(x)$ | | $\searrow$ | CT | $\nearrow$ | CĐ | $\searrow$ | CT | $\nearrow$ | |

Hàm số $g(x) = f(x + m)$ đạt cực đại tại điểm $x = 2 \Leftrightarrow 1 - m = 2 \Leftrightarrow m = -1$. **Chọn D.**

## Dạng 2. Các bài toán về hàm số $g(x) = f[u(x)] + h(x)$ khi biết đồ thị hàm số $y = f'(x)$

**Phương pháp.**
- *Bước 1:* Tính $g'(x) = u'(x) \cdot f'[u(x)] + h'(x)$.
- *Bước 2:* Lập bảng biến thiên của hàm số $g(x)$ hoặc bảng xét dấu của $g'(x)$. Từ đó trả lời các yêu cầu của đề bài.

**Thí dụ 7.** *Cho hàm số $f(x)$. Hàm số $y = f'(x)$ có đồ thị như hình bên. Hàm số $g(x) = f(4 - 2x) + x^2 - 4x$ đồng biến trên khoảng nào dưới đây?*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/539/figures/fig-04-td7a.svg' | relative_url }}" alt="Đồ thị y = f'(x) trong Thí dụ 7">
</figure>

A. $(3; 5)$ &emsp; B. $(2; 3)$ &emsp; C. $(-\infty; -2)$ &emsp; D. $(0; 4)$

**Lời giải.** Ta có $g'(x) = -2f'(4 - 2x) + 2x - 4$;
$$g'(x) = 0 \Leftrightarrow f'(4 - 2x) = -\frac{4 - 2x}{2} \Rightarrow f'(t) = -\frac{t}{2} \quad (\text{với } t = 4 - 2x).$$
Vẽ đường thẳng $y = -\dfrac{t}{2}$ và đồ thị hàm số $f'(t)$ trên cùng một hệ trục.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/539/figures/fig-04-td7b.svg' | relative_url }}" alt="Giao điểm đồ thị f'(t) và y = -t/2 trong Thí dụ 7">
</figure>

Vì hàm số $g(x)$ đồng biến nên $g'(x) \ge 0$, dựa vào đồ thị ta có:
$$f'(t) \le -\frac{t}{2} \Leftrightarrow \left[\begin{aligned} &t \le -2 \\ &0 \le t \le 4 \end{aligned}\right. \Leftrightarrow \left[\begin{aligned} &4 - 2x \le -2 \\ &0 \le 4 - 2x \le 4 \end{aligned}\right. \Leftrightarrow \left[\begin{aligned} &x \ge 3 \\ &0 \le x \le 2. \end{aligned}\right.$$
Vậy hàm số $g(x) = f(4 - 2x) + x^2 - 4x$ đồng biến trên các khoảng $(0; 2)$ và $(3; +\infty)$. Mà $(3; 5) \subset (3; +\infty)$ nên hàm số đồng biến trên khoảng $(3; 5)$. **Chọn A.**

**Thí dụ 8.** *Cho hàm số $f(x)$ có bảng xét dấu của đạo hàm như sau:*

| $x$ | $-\infty$ | | $1$ | | $2$ | | $3$ | | $4$ | | $+\infty$ |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| $f'(x)$ | | $-$ | $0$ | $-$ | $0$ | $+$ | $0$ | $-$ | $0$ | $+$ | |

*Hàm số $y = 3f(x + 4) - x^3 + 12x$ nghịch biến trên khoảng nào dưới đây?*
A. $(-\infty; -3)$ &emsp; B. $(-3; -2)$ &emsp; C. $(-1; 2)$ &emsp; D. $(1; +\infty)$

**Lời giải.** Ta có $y' = 3\big[f'(x + 4) - x^2 + 4\big]$. Vì $-3 < x < -2$ nên $1 < x + 4 < 2$, suy ra $f'(x + 4) < 0,\ \forall x \in (-3; -2)$. Lại có $-x^2 + 4 < 0,\ \forall x \in (-3; -2)$, do đó $y' < 0,\ \forall x \in (-3; -2)$. Có thể thấy rằng điều kiện $y' < 0$ không thỏa mãn với mọi $x$ thuộc mỗi khoảng còn lại. Vậy hàm số nghịch biến trên khoảng $(-3; -2)$. **Chọn B.**

**Thí dụ 9.** *Cho hàm số $f(x)$ liên tục trên $\mathbb{R}$ và thỏa mãn $f(-1) = \dfrac{7}{4}$, $f(-2) = 0$ có bảng xét dấu của đạo hàm như sau:*

| $x$ | $-\infty$ | | $-3$ | | $-1$ | | $1$ | | $+\infty$ |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| $f'(x)$ | | $-$ | $0$ | $+$ | $0$ | $-$ | $0$ | $+$ | |

*Có bao nhiêu giá trị nguyên của tham số $m$ để phương trình $2f(3 - x) + \sqrt{x^2 + 9} - x = m$ có nghiệm trên khoảng $(4; 5)$?*
A. $3$ &emsp; B. $5$ &emsp; C. $4$ &emsp; D. $6$

**Lời giải.** Xét hàm số $g(x) = 2f(3 - x) + \sqrt{x^2 + 9} - x$ trên khoảng $(4; 5)$. Ta có:
$$g'(x) = -2f'(3 - x) + \frac{x}{\sqrt{x^2 + 9}} - 1.$$
Vì $4 < x < 5$ nên $-2 < 3 - x < -1$. Do đó $f'(3 - x) > 0,\ \forall x \in (4; 5) \Rightarrow -2f'(3 - x) < 0$. Mặt khác $\dfrac{x}{\sqrt{x^2 + 9}} < 1 \Rightarrow \dfrac{x}{\sqrt{x^2 + 9}} - 1 < 0$. Suy ra $g'(x) < 0,\ \forall x \in (4; 5)$.
Ta có:
$$g(4) = 2f(-1) + \sqrt{4^2 + 9} - 4 = 2 \cdot \frac{7}{4} + 1 = \frac{9}{2}; \qquad g(5) = 2f(-2) + \sqrt{5^2 + 9} - 5 = -5 + \sqrt{34}.$$
Phương trình $2f(3 - x) + \sqrt{x^2 + 9} - x = m$ có nghiệm trên khoảng $(4; 5)$
$$\Leftrightarrow g(5) < m < g(4) \Leftrightarrow -5 + \sqrt{34} < m < \frac{9}{2}.$$
Vì $m \in \mathbb{Z}$ nên $m \in \{1; 2; 3; 4\}$. **Chọn C.**

**Thí dụ 10.** *Cho hàm số $f(x)$ có đạo hàm liên tục trên $\mathbb{R}$. Hàm số $y = f'(x)$ liên tục trên $\mathbb{R}$ và có đồ thị như hình bên. Bất phương trình $18x^3 + 9x^2 < m - 2f(3x + 1)$ nghiệm đúng với mọi $x \in \left(-\dfrac{2}{3}; \dfrac{1}{3}\right)$ khi và chỉ khi:*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/539/figures/fig-04-td10a.svg' | relative_url }}" alt="Đồ thị y = f'(x) trong Thí dụ 10">
</figure>

A. $m \ge 2f(-1) - \dfrac{4}{3}$ &emsp; B. $m \ge 2f(2) + \dfrac{5}{3}$ &emsp; C. $m \ge 2f(1) + \dfrac{4}{3}$ &emsp; D. $m \ge 2f(1)$.

**Lời giải.** Ta có $18x^3 + 9x^2 < m - 2f(3x + 1) \Leftrightarrow m > 2f(3x + 1) + 18x^3 + 9x^2$.
Xét hàm số $g(x) = 2f(3x + 1) + 18x^3 + 9x^2$, ta có:
$$g'(x) = 6f'(3x + 1) + 54x^2 + 18x; \qquad g'(x) > 0 \Leftrightarrow f'(3x + 1) + 3x(3x + 1) > 0 \quad (*).$$
Đặt $t = 3x + 1$, khi đó $(*)$ trở thành $f'(t) + (t - 1)t > 0 \Leftrightarrow f'(t) > -t^2 + t$.
Vẽ parabol $y = -x^2 + x$ và đồ thị hàm số $f'(x)$ trên cùng một hệ trục.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/539/figures/fig-04-td10b.svg' | relative_url }}" alt="Giao điểm đồ thị f'(t) và parabol y = -t^2 + t trong Thí dụ 10">
</figure>

Dựa vào đồ thị ta thấy $f'(t) > -t^2 + t \Leftrightarrow \left[\begin{aligned} &-1 < t < 1 \\ &t > 2 \end{aligned}\right. \Leftrightarrow \left[\begin{aligned} &-\frac{2}{3} < x < 0 \\ &x > \frac{1}{3}. \end{aligned}\right.$
Từ bảng biến thiên trên $\left(-\dfrac{2}{3}; \dfrac{1}{3}\right)$ (tăng trên $\left(-\dfrac{2}{3}; 0\right)$ và giảm trên $\left(0; \dfrac{1}{3}\right)$), ta có $\max_{\left(-\frac{2}{3}; \frac{1}{3}\right)} g(x) = g(0) = 2f(1)$.
Vậy bất phương trình nghiệm đúng với mọi $x \in \left(-\dfrac{2}{3}; \dfrac{1}{3}\right) \Leftrightarrow m \ge 2f(1)$. **Chọn D.**

**Thí dụ 11.** *Cho hàm số $y = f(x)$ liên tục trên $\mathbb{R}$. Đồ thị của hàm số $y = f'(x)$ như hình vẽ. Giá trị lớn nhất của hàm số $g(x) = 2f(x) - (x + 1)^2$ trên đoạn $[-3; 3]$ bằng:*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/539/figures/fig-04-td11a.svg' | relative_url }}" alt="Đồ thị y = f'(x) trong Thí dụ 11">
</figure>

A. $2f(3) - 16$ &emsp; B. $2f(-3) - 4$ &emsp; C. $2f(0) - 1$ &emsp; D. $2f(1) - 4$

**Lời giải.** Ta có $g'(x) = 2f'(x) - 2(x + 1)$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/539/figures/fig-04-td11b.svg' | relative_url }}" alt="Giao điểm f'(x) và đường thẳng y = x + 1 trong Thí dụ 11">
</figure>

Dựa vào đồ thị ta thấy $g'(x) = 0 \Leftrightarrow f'(x) = x + 1 \Leftrightarrow x \in \{-3; 1; 3\}$.
Trên $[-3; 1]$ có $g'(x) > 0$, trên $[1; 3]$ có $g'(x) < 0$, nên $\max_{[-3; 3]} g(x) = g(1) = 2f(1) - 4$. **Chọn D.**

## Dạng 3. Các bài toán về hàm số $g(x) = \big[f[u(x)]\big]^k$ khi biết đồ thị hàm số $y = f'(x)$

**Phương pháp.**
- *Bước 1:* Tính $g'(x) = k u'(x) \cdot f'[u(x)] \cdot \big[f[u(x)]\big]^{k-1}$ (với $k \in \mathbb{N},\ k \ge 2$).
- *Bước 2:* Lập bảng biến thiên của hàm số $g(x)$ hoặc bảng xét dấu của $g'(x)$. Từ đó trả lời các yêu cầu của đề bài.

**Thí dụ 12.** *Cho hàm số $y = f(x)$ liên tục trên $\mathbb{R}$. Đồ thị $y = f'(x)$ như hình dưới. Hàm số $g(x) = \big[f(2x - 4)\big]^3$ nghịch biến trên khoảng nào dưới đây?*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/539/figures/fig-04-td12.svg' | relative_url }}" alt="Đồ thị y = f'(x) trong Thí dụ 12">
</figure>

A. $(1; 2)$ &emsp; B. $(0; 2)$ &emsp; C. $(2; 3)$ &emsp; D. $(-2; 2)$.

**Lời giải.** Ta có $g'(x) = 6f^2(2x - 4) f'(2x - 4)$. Hàm số $g(x)$ nghịch biến
$$\Leftrightarrow g'(x) \le 0 \Leftrightarrow f'(2x - 4) \le 0 \quad (\text{vì } f^2(2x - 4) \ge 0,\ \forall x \in \mathbb{R}).$$
Dựa vào đồ thị hàm số $y = f'(x)$ ta có:
$$f'(2x - 4) \le 0 \Leftrightarrow \left[\begin{aligned} &2x - 4 \le -2 \\ &0 \le 2x - 4 \le 2 \end{aligned}\right. \Leftrightarrow \left[\begin{aligned} &x \le 1 \\ &2 \le x \le 3. \end{aligned}\right.$$
Do đó hàm số nghịch biến trên các khoảng $(-\infty; 1)$, $(2; 3)$. **Chọn C.**

## Dạng 4. Các bài toán về hàm số $g(x) = \big|f[u(x)] + v(x)\big|$ khi biết đồ thị hàm số $y = f'(x)$

**Phương pháp.**
- *Bước 1:* Lập bảng biến thiên của hàm số $h(x) = f[u(x)] + v(x)$.
- *Bước 2:* Lập bảng biến thiên của hàm số $g(x)$ hoặc bảng xét dấu của $g'(x)$. Từ đó trả lời các yêu cầu của đề bài.

**Thí dụ 13.** *(Trích đề thi tốt nghiệp THPT đợt 2 năm 2020).* *Cho hàm số $f(x)$ có $f(0) = 0$. Biết $y = f'(x)$ là hàm số bậc bốn và có đồ thị là đường cong trong hình dưới. Số điểm cực trị của hàm số $g(x) = \big|f(x^4) + x^2\big|$ là:*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/539/figures/fig-04-td13a.svg' | relative_url }}" alt="Đồ thị y = f'(x) trong Thí dụ 13">
</figure>

A. $3$ &emsp; B. $6$ &emsp; C. $5$ &emsp; D. $4$

**Lời giải.** Xét hàm $h(x) = f(x^4) + x^2$. Ta có $h'(x) = 4x^3 f'(x^4) + 2x = 2x\big[2x^2 f'(x^4) + 1\big]$;
$$h'(x) = 0 \Leftrightarrow \left[\begin{aligned} &x = 0 \\ &2x^2 f'(x^4) + 1 = 0 \quad (1). \end{aligned}\right.$$
$$(1) \Leftrightarrow f'(x^4) = -\frac{1}{2x^2} \quad (x \ne 0) \quad (2).$$
Đặt $x^4 = t \Rightarrow x^2 = \sqrt{t}$ ($t > 0$), phương trình $(2)$ trở thành $f'(t) = -\dfrac{1}{2\sqrt{t}}$ ($t > 0$) $(3)$.
Vẽ đồ thị hàm số $y = -\dfrac{1}{2\sqrt{x}}$ trên cùng hệ trục tọa độ với hàm số $y = f'(x)$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/539/figures/fig-04-td13b.svg' | relative_url }}" alt="Giao điểm f'(x) và y = -1/(2*sqrt(x)) trong Thí dụ 13">
</figure>

Dựa vào đồ thị ta có phương trình $(3)$ có nghiệm duy nhất $t = a > 0 \Rightarrow x^4 = a \Leftrightarrow x = \pm\sqrt[4]{a}$.
Vì $h(0) = f(0) + 0 = 0$ và $h$ đạt cực đại $f(a) + \sqrt{a} > 0$ tại $x = \pm\sqrt[4]{a}$, giảm về $-\infty$ khi $x \to \pm\infty$, nên khi lấy trị tuyệt đối $g(x) = |h(x)|$ ta có thêm 2 giao điểm với trục hoành. Do đó hàm số $g(x) = |f(x^4) + x^2|$ có $5$ điểm cực trị. **Chọn C.**

**Thí dụ 14.** *Cho hàm số $y = f(x)$ liên tục trên $\mathbb{R}$ có $f(0) = 0$ và đồ thị hàm số $y = f'(x)$ như hình vẽ dưới. Hàm số $y = |12f(x) - 4x^3|$ đồng biến trên khoảng nào dưới đây?*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/539/figures/fig-04-td14a.svg' | relative_url }}" alt="Đồ thị y = f'(x) trong Thí dụ 14">
</figure>

A. $(1; +\infty)$ &emsp; B. $(-\infty; 0)$ &emsp; C. $(2; +\infty)$ &emsp; D. $(1; 2)$.

**Lời giải.** Đặt $g(x) = 12f(x) - 4x^3$. Ta vẽ đồ thị hàm số $y = f'(x)$ và $y = x^2$ trên cùng một hệ trục như hình dưới.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/539/figures/fig-04-td14b.svg' | relative_url }}" alt="Giao điểm f'(x) và y = x^2 trong Thí dụ 14">
</figure>

Ta có $g'(x) = 12f'(x) - 12x^2$, do đó $g'(x) = 0 \Leftrightarrow f'(x) = x^2 \Leftrightarrow x \in \{0; 1; 2\}$.
Vì $g(0) = 12f(0) - 4 \cdot 0^3 = 0$, $g'(x) < 0$ trên $(-\infty; 0)$ và $(2; +\infty)$, $g'(x) \ge 0$ trên $(0; 2)$ nên $g(x) \ge 0$ trên $(-\infty; a]$ (với $a > 2$) và $g(x) < 0$ trên $(a; +\infty)$.
Dựa vào bảng biến thiên suy ra hàm số $y = |g(x)|$ đồng biến trên các khoảng $(0; 2)$ và $(a; +\infty)$ (với $a > 2$). **Chọn D.**

## Bài tập tự luyện

**Câu 1.** Cho hàm số $y = f(x)$. Đồ thị hàm số $y = f'(x)$ như hình bên dưới. Hàm số $g(x) = f\left(\sqrt{x^2 + 2x + 3} - \sqrt{x^2 + 2x + 2}\right)$ đồng biến trên khoảng nào sau đây?

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/539/figures/fig-04-bt1.svg' | relative_url }}" alt="Đồ thị y = f'(x) Câu 1">
</figure>

A. $(-\infty; -1)$ &emsp; B. $\left(-\infty; \dfrac{1}{2}\right)$ &emsp; C. $\left(\dfrac{1}{2}; +\infty\right)$ &emsp; D. $(-1; +\infty)$.

**Câu 2.** Cho hàm số $y = f(x)$ có đạo hàm trên $\mathbb{R}$. Biết đồ thị hàm số $y = f'(x)$ như hình vẽ. Biết $S$ là tập tất cả các giá trị nguyên của tham số $m$ thỏa mãn $m \in (-10; 10)$ sao cho hàm số $g(x) = f(x - m)$ đồng biến trên khoảng $(-2; 0)$. Số phần tử của tập $S$ là:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/539/figures/fig-04-bt2.svg' | relative_url }}" alt="Đồ thị y = f'(x) Câu 2">
</figure>

A. $5$ &emsp; B. $7$ &emsp; C. $6$ &emsp; D. $4$

**Câu 3.** Cho hàm số $f(x)$ có đạo hàm liên tục trên $\mathbb{R}$ và đồ thị hàm số $f'(x)$ như hình vẽ. Có bao nhiêu số nguyên $m$ để hàm số $y = f(x^2 + m)$ có đúng $3$ điểm cực trị?

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/539/figures/fig-04-bt3.svg' | relative_url }}" alt="Đồ thị y = f'(x) Câu 3">
</figure>

A. $2$ &emsp; B. $5$ &emsp; C. $4$ &emsp; D. $3$

**Câu 4.** Cho hàm số $f(x)$ có đạo hàm liên tục trên $\mathbb{R}$. Đồ thị hàm số $y = f'(x)$ như hình bên và $f(-1) = f(2) = 0$. Hàm số $g(x) = \big[f(x^2 - 3)\big]^2$ đồng biến trên các khoảng nào dưới đây?

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/539/figures/fig-04-bt4.svg' | relative_url }}" alt="Đồ thị y = f'(x) Câu 4">
</figure>

A. $(1; 2)$ &emsp; B. $(0; 1)$ &emsp; C. $(-1; 0)$ &emsp; D. $(-2; -1)$

**Câu 5.** Cho hàm số $y = f(x)$ có đạo hàm trên $\mathbb{R}$. Biết đồ thị hàm số $y = f'(x)$ như hình vẽ. Hàm số $g(x) = f(x) + x$ đạt cực tiểu tại điểm:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/539/figures/fig-04-bt5.svg' | relative_url }}" alt="Đồ thị y = f'(x) Câu 5">
</figure>

A. $x = 1$ &emsp; B. $x = 2$ &emsp; C. $x = -1$ &emsp; D. $x = 0$.

**Câu 6.** Cho hàm số $y = f(x)$ có đạo hàm liên tục trên $\mathbb{R}$. Đồ thị của hàm số $y = f'(x)$ như hình vẽ. Hàm số $g(x) = f(1 - 2x) - 2x^2 + 2x + 4$ đồng biến trên khoảng nào dưới đây?

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/539/figures/fig-04-bt6.svg' | relative_url }}" alt="Đồ thị y = f'(x) Câu 6">
</figure>

A. $\left(-2; -\dfrac{1}{2}\right)$ &emsp; B. $(-\infty; -2)$ &emsp; C. $\left(-\dfrac{1}{2}; +\infty\right)$ &emsp; D. $\left(-\dfrac{1}{2}; 2\right)$

**Câu 7.** Cho hàm $y = f(x)$ có đạo hàm liên tục trên $\mathbb{R}$ và đồ thị của hàm số $y = f'(x)$ như hình vẽ. Đặt $g(x) = f(x - m) - \dfrac{1}{2}(x - m - 1)^2 + 2021$ với $m$ là tham số thực. Gọi $S$ là tập các giá trị nguyên dương của $m$ để hàm số $y = g(x)$ đồng biến trên khoảng $(5; 6)$. Tổng các phần tử của $S$ bằng:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/539/figures/fig-04-bt7.svg' | relative_url }}" alt="Đồ thị y = f'(x) Câu 7">
</figure>

A. $4$ &emsp; B. $11$ &emsp; C. $14$ &emsp; D. $21$

**Câu 8.** Cho hàm số $y = f(x)$ có đạo hàm liên tục trên $\mathbb{R}$. Đồ thị hàm $y = f'(x)$ như hình vẽ. Đặt $h(x) = 3f(x) - x^3 + 3x$. Mệnh đề nào dưới đây đúng?

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/539/figures/fig-04-bt8.svg' | relative_url }}" alt="Đồ thị y = f'(x) Câu 8">
</figure>

A. $\max_{[-\sqrt{3}; \sqrt{3}]} h(x) = 3f(1)$ &emsp; B. $\max_{[-\sqrt{3}; \sqrt{3}]} h(x) = 3f(-\sqrt{3})$
C. $\max_{[-\sqrt{3}; \sqrt{3}]} h(x) = 3f(\sqrt{3})$ &emsp; D. $\max_{[-\sqrt{3}; \sqrt{3}]} h(x) = 3f(0)$.

**Câu 9.** Cho hàm số $y = f(x)$ có đạo hàm liên tục trên $\mathbb{R}$, $f(-6) < 0$ và bảng xét dấu đạo hàm như sau:

| $x$ | $-\infty$ | | $-2$ | | $2$ | | $+\infty$ |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| $f'(x)$ | | $-$ | $0$ | $+$ | $0$ | $-$ | |

Hàm số $y = \big|3f(-x^4 + 4x^2 - 6) + 2x^6 - 3x^4 - 12x^2\big|$ có tất cả bao nhiêu điểm cực trị?
A. $7$ &emsp; B. $4$ &emsp; C. $1$ &emsp; D. $5$

**Câu 10.** Cho hàm số $y = f(x)$ có đạo hàm liên tục trên $\mathbb{R}$ và $f(0) = 0$; $f(4) > 4$. Biết hàm số $y = f'(x)$ có đồ thị như hình vẽ. Số điểm cực tiểu của hàm số $g(x) = \big|f(x^2) - 2x\big|$ là:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/539/figures/fig-04-bt10.svg' | relative_url }}" alt="Đồ thị y = f'(x) Câu 10">
</figure>

A. $2$ &emsp; B. $1$ &emsp; C. $3$ &emsp; D. $0$

**Câu 11.** Cho hàm đa thức $y = f(x)$ đạo hàm trên $\mathbb{R}$, $f(0) < 0$ và có đồ thị hàm số $f'(x)$ như hình vẽ. Số điểm cực trị của hàm số $g(x) = |f(x) + 3x|$ là:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/539/figures/fig-04-bt11.svg' | relative_url }}" alt="Đồ thị y = f'(x) Câu 11">
</figure>

A. $5$ &emsp; B. $6$ &emsp; C. $4$ &emsp; D. $3$

**Câu 12.** Cho hàm số $y = f(x)$ liên tục trên $\mathbb{R}$ và hàm số $y = f'(x)$ có đồ thị như hình vẽ. Bất phương trình $f(1 - 2\sin x) + \cos 2x + 2\sin x - 1 > m$ có nghiệm trên đoạn $[0; \pi]$ khi và chỉ khi:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/539/figures/fig-04-bt12.svg' | relative_url }}" alt="Đồ thị y = f'(x) Câu 12">
</figure>

A. $m < f(-1)$ &emsp; B. $m < f(1)$ &emsp; C. $m > f(-1)$ &emsp; D. $m > f(1)$

**Câu 13.** *(Trích đề tham khảo tốt nghiệp THPT năm 2022 của Bộ GD&ĐT).* Cho hàm số $f(x)$ có đạo hàm là $f'(x) = x^2 + 10x,\ \forall x \in \mathbb{R}$. Có bao nhiêu giá trị nguyên của tham số $m$ để hàm số $y = f(x^4 - 8x^2 + m)$ có đúng $9$ điểm cực trị?
A. $16$ &emsp; B. $9$ &emsp; C. $15$ &emsp; D. $10$
