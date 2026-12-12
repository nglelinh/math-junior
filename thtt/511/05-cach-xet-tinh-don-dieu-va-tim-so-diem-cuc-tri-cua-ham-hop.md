---
layout: thtt_article
title: "Cách xét tính đơn điệu và tìm số điểm cực trị của hàm hợp khi biết đồ thị hàm số hoặc đồ thị của đạo hàm"
slug: 05-cach-xet-tinh-don-dieu-va-tim-so-diem-cuc-tri-cua-ham-hop
section: "Chuẩn bị cho kì thi THPT Quốc gia"
author: "Lê Văn Nam (GV THPT Minh Hòa, Yên Lập, Phú Thọ)"
issue: 511
month: "01"
year: 2020
magazine_pages: "14–17, 45"
pages: [16, 17, 18, 19, 47]
lang: vi
permalink: /thtt/511/05-cach-xet-tinh-don-dieu-va-tim-so-diem-cuc-tri-cua-ham-hop/
---

<figure class="thtt-fig">
<img src="{{ '/public/thtt/511/photos/header-thpt-quoc-gia.webp' | relative_url }}" alt="Mục Chuẩn bị cho kì thi THPT Quốc gia">
</figure>

Câu 33 và Câu 48 (Mã đề 103) cũng như các câu tương tự ở các mã đề khác trong đề thi THPT Quốc gia môn Toán năm 2019 hỏi về số điểm cực đại, số điểm cực tiểu, đồng biến, nghịch biến của hàm hợp $g(x) = [f(h(x))]^n$ ($n \in \mathbb{N}^*$) trong trường hợp $n = 1$ và $h(x)$ là hàm số bậc nhất. Bài viết này mở rộng hơn bài toán trên với một số trường hợp của $n$ và $h(x)$.

Trước hết chúng ta có công thức đạo hàm sau:

$$g(x) = [f(h(x))]^n \Rightarrow g'(x) = n[f(h(x))]^{n-1} \cdot h'(x) \cdot f'(h(x)).$$

## Trường hợp 1: $n = 1$ và $h(x)$ là hàm số bậc 2

**Thí dụ 1.** *Cho hàm số bậc ba $y = f(x)$, hàm số $y = f'(x)$ có đồ thị như hình vẽ. Hỏi hàm số $g(x) = f(-x - x^2)$ nghịch biến trên các khoảng nào?*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/511/figures/hinh-17-ham-hop-td1.svg' | relative_url }}" alt="Đồ thị hàm số y = f'(x) cho Thí dụ 1">
<figcaption>Đồ thị Thí dụ 1.</figcaption>
</figure>

**Lời giải.** Ta có $g(x) = f(-x - x^2) \Rightarrow g'(x) = (-1 - 2x)f'(-x - x^2)$. Để hàm số nghịch biến suy ra:

$$g'(x) = (-1 - 2x)f'(-x - x^2) < 0 \Leftrightarrow \left[\begin{array}{l} \begin{cases} -1 - 2x < 0 \\ f'(-x - x^2) > 0 \end{cases} \quad \text{(I)} \\ \begin{cases} -1 - 2x > 0 \\ f'(-x - x^2) < 0 \end{cases} \quad \text{(II)} \end{array}\right.$$

Ta có:
- $\text{(I)} \Leftrightarrow \begin{cases} x > -\dfrac{1}{2} \\ \left[\begin{array}{l} -x - x^2 < 0 \\ -x - x^2 > 1 \end{array}\right. \end{cases} \Leftrightarrow \begin{cases} x > -\dfrac{1}{2} \\ \left[\begin{array}{l} x < -1 \\ x > 0 \end{array}\right. \end{cases} \Leftrightarrow x > 0$.
- $\text{(II)} \Leftrightarrow \begin{cases} x < -\dfrac{1}{2} \\ 0 < -x - x^2 < 1 \end{cases} \Leftrightarrow \begin{cases} x < -\dfrac{1}{2} \\ -1 < x < 0 \end{cases} \Leftrightarrow -1 < x < -\dfrac{1}{2}$.

Vậy $g(x) = f(-x - x^2)$ nghịch biến trên các khoảng $\left(-1; -\dfrac{1}{2}\right)$ và $(0; +\infty)$.

*Nhận xét:*
- Khi $h(x) = ax + b$ ($a \ne 0$) là hàm số bậc nhất chúng ta chỉ cần xét dấu hàm số $f'(ax + b)$.
- Sau khi xét được tính đơn điệu của hàm số $g(x) = f(-x - x^2)$, bạn đọc sẽ tìm được hàm số $g(x) = f(-x - x^2)$ có $3$ điểm cực trị với $1$ điểm cực tiểu và $2$ điểm cực đại.

## Trường hợp 2: $n = 1$ và $h(x) = f(x)$ hoặc $h(x) = f(x) + a$ ($a \in \mathbb{R} \setminus \{0\}$) hoặc $h(x) = f'(x)$

**Thí dụ 2.** *Cho hàm số $y = f(x)$ có liên tục trên $\mathbb{R}$ và có đồ thị như hình vẽ bên.*
*1) Hỏi hàm số $g(x) = f(f(x))$ có bao nhiêu điểm cực đại?*
*2) Hỏi hàm số $g(x) = f(f(x) + 2)$ có bao nhiêu điểm cực đại?*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/511/figures/hinh-18-ham-hop-td2.svg' | relative_url }}" alt="Đồ thị hàm số y = f(x) cho Thí dụ 2">
<figcaption>Đồ thị Thí dụ 2.</figcaption>
</figure>

**Lời giải.**
1) Ta có $g(x) = f(f(x)) \Rightarrow g'(x) = f'(x) \cdot f'(f(x)) = 0 \Leftrightarrow \left[\begin{array}{l} f'(x) = 0 \\ f'(f(x)) = 0 \end{array}\right.$.

Từ đồ thị hàm số $y = f(x)$ nhận thấy $f'(x) = 0 \Leftrightarrow \left[\begin{array}{l} x = a \\ x = 2 \\ x = b \end{array}\right.$ ($1 < a < 2; 2 < b$). PT $f'(f(x)) = 0 \Leftrightarrow \left[\begin{array}{l} f(x) = a \\ f(x) = 2 \\ f(x) = b \end{array}\right.$. Mỗi đường thẳng $y = b, y = 2, y = a$ đều cắt đồ thị hàm số đã cho tại $2$ điểm phân biệt lần lượt tính từ trái qua phải có hoành độ là $x_1$ và $x_6$; $x_2$ và $x_5$; $x_3$ và $x_4$.

Mặt khác từ đồ thị suy ra:

$$f'(f(x)) > 0 \Leftrightarrow \left[\begin{array}{l} a < f(x) < 2 \\ f(x) > b \end{array}\right. \Leftrightarrow \left[\begin{array}{l} x_2 < x < x_3 \\ x_4 < x < x_5 \\ x < x_1 \\ x > x_6 \end{array}\right.$$

Lập bảng xét dấu $g'(x) = f'(x)f'(f(x))$ qua các mốc $x_1 < x_2 < x_3 < a < 2 < b < x_4 < x_5 < x_6$, dấu của $g'(x)$ đổi dấu luân phiên bắt đầu từ âm trên $(-\infty; x_1)$: $-, +, -, +, -, +, -, +, -, +$. Vậy hàm số có $4$ điểm cực đại (tại $x_2, a, b, x_5$).

2) Ta có $g(x) = f(f(x) + 2) \Rightarrow g'(x) = f'(x) \cdot f'(f(x) + 2) = 0$.

PT $f'(f(x) + 2) = 0 \Leftrightarrow \left[\begin{array}{l} f(x) = a - 2 \in (-1; 0) \\ f(x) = 0 \\ f(x) = b - 2 > 0 \end{array}\right.$. PT $f(x) = a - 2$ có $4$ nghiệm phân biệt $x_3, x_4, x_5, x_6$; PT $f(x) = 0$ có $3$ nghiệm phân biệt trong đó có $2$ nghiệm đơn là $x_2, x_7$ và $1$ nghiệm kép là $2$; PT $f(x) = b - 2$ có $2$ nghiệm phân biệt $x_1, x_8$.

Dấu của $f'(f(x) + 2)$ không đổi dấu khi qua $x = 2$. Lập bảng xét dấu của $g'(x)$ qua $x_1 < x_2 < x_3 < a < x_4 < 2 < x_5 < b < x_6 < x_7 < x_8$, ta thu được hàm số có $5$ điểm cực đại.

**Thí dụ 3.** *Cho hàm số $y = f(x)$, hàm số $f'(x) = x^3 + ax^2 + bx + c$ ($a, b, c \in \mathbb{R}$) có đồ thị như hình vẽ bên. Hàm số $g(x) = f(f'(x))$ có bao nhiêu điểm cực tiểu?*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/511/figures/hinh-19-ham-hop-td3.svg' | relative_url }}" alt="Đồ thị hàm số f'(x) = x^3 - x cho Thí dụ 3">
<figcaption>Đồ thị Thí dụ 3.</figcaption>
</figure>

**Lời giải.** Vì các điểm $(-1; 0), (0; 0), (1; 0)$ thuộc đồ thị hàm số $f'(x)$ nên $a = 0, b = -1, c = 0 \Rightarrow f'(x) = x^3 - x \Rightarrow f''(x) = 3x^2 - 1$.

Ta có $g'(x) = f''(x) \cdot f'(f'(x)) = (3x^2 - 1)f'(x^3 - x) = 0$:

$$\Leftrightarrow \left[\begin{array}{l} x^3 - x = 0 \\ x^3 - x = 1 \\ x^3 - x = -1 \\ 3x^2 - 1 = 0 \end{array}\right. \Leftrightarrow \left[\begin{array}{l} x = 0;\; x = \pm 1 \\ x = \pm \left(\dfrac{1}{6}\sqrt[3]{108 + 12\sqrt{69}} + \dfrac{2}{\sqrt[3]{108 + 12\sqrt{69}}}\right) \approx \pm 1{,}325 \\ x = \pm \dfrac{\sqrt{3}}{3} \end{array}\right.$$

Lập bảng xét dấu $g'(x)$ qua $7$ nghiệm đơn $-1{,}325 < -1 < -\dfrac{\sqrt{3}}{3} < 0 < \dfrac{\sqrt{3}}{3} < 1 < 1{,}325$: dấu $g'(x)$ lần lượt là $-, +, -, +, -, +, -, +$. Vậy hàm số $g(x) = f(f'(x))$ có $4$ điểm cực tiểu.

## Trường hợp 3: $n = 2$ và $h(x)$ là hàm số bậc nhất hoặc $h(x)$ là hàm số bậc hai

**Thí dụ 4.** *Cho hàm số $y = f(x)$. Đồ thị hàm số $y = f'(x)$ như hình vẽ bên và $f(-2) = f(2) = 0$. Hàm số $g(x) = [f(-x - x^2)]^2$ nghịch biến trên các khoảng nào?*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/511/figures/hinh-20-ham-hop-td4.svg' | relative_url }}" alt="Đồ thị hàm số y = f'(x) cho Thí dụ 4">
<figcaption>Đồ thị Thí dụ 4.</figcaption>
</figure>

**Lời giải.** Dựa vào đồ thị hàm số $y = f'(x)$, suy ra bảng biến thiên của $y = f(x)$: tăng trên $(-\infty; -2)$ đến $0$, giảm trên $(-2; 1)$ đến $f(1) < 0$, tăng trên $(1; 2)$ đến $0$, giảm trên $(2; +\infty)$ về $-\infty$. Do đó $f(x) \le 0, \forall x \in \mathbb{R}$.

Ta có $g'(x) = 2(-1 - 2x)f'(-x - x^2)f(-x - x^2) < 0$ (1). Vì $f(x) \le 0, \forall x \in \mathbb{R}$ nên:

$$(1) \Leftrightarrow (-1 - 2x)f'(-x - x^2) > 0 \Leftrightarrow \left[\begin{array}{l} -\dfrac{1}{2} < x < 1 \\ x < -2 \end{array}\right.$$

Suy ra hàm số $g(x)$ nghịch biến trên các khoảng $(-\infty; -2)$ và $\left(-\dfrac{1}{2}; 1\right)$.

**Thí dụ 5.** *Cho hàm số $y = f(x)$ có đạo hàm liên tục trên $\mathbb{R}$ và đồ thị hàm số $y = f(x)$ như hình vẽ. Hàm số $g(x) = f^2(x)$ có bao nhiêu điểm cực tiểu?*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/511/figures/hinh-21-ham-hop-td5.svg' | relative_url }}" alt="Đồ thị hàm số y = f(x) cho Thí dụ 5">
<figcaption>Đồ thị Thí dụ 5.</figcaption>
</figure>

**Lời giải.** Ta có $g'(x) = 2f'(x)f(x) = 0 \Leftrightarrow f'(x) = 0$ hoặc $f(x) = 0$. Từ đồ thị nhận thấy $f'(x) = 0 \Leftrightarrow x \in \{a, b, c, 5\}$ và $f(x) = 0 \Leftrightarrow x \in \{-1, 2, 3, 5\}$ (trong đó $-1 < a < 2 < b < 3 < c < 5$).

Lập bảng xét dấu $g'(x)$ qua các điểm $-1 < a < 2 < b < 3 < c < 5$, dấu $g'(x)$ lần lượt là $-, +, -, +, -, +, -, +$. Vậy hàm số có $4$ điểm cực tiểu.

**Nhận xét chung:**
- Trong trường hợp $n = 2k + 1$ ($k \in \mathbb{N}^*$) khi đó $[f(h(x))]^{n-1} \ge 0, \forall x$, như vậy việc xét dấu của $g'(x)$ là xét dấu của $h'(x)f'(h(x))$ và không phụ thuộc vào $n$.
- Trong trường hợp $n = 2k$ ($k \in \mathbb{N}^*$) việc xét dấu của $g'(x)$ là xét dấu của $h'(x)f'(h(x))f(h(x))$ và cũng không phụ thuộc vào $n$.
- Khi đề bài cho bảng biến thiên của $y = f(x)$ hoặc $y = f'(x)$ bằng cách làm giống trên ta hoàn toàn xét được tính đơn điệu và điểm cực trị của các hàm hợp trên.
- Hơn nữa việc nghiên cứu bài toán trên sẽ cho chúng ta tìm được số nghiệm của phương trình $[f(h(x))]^n = g(m)$ ($n \in \mathbb{N}^*$) với $m$ là tham số.

## Bài tập

1. Câu 33 và Câu 48 (Mã đề 103) và các câu tương tự ở các mã đề khác trong đề thi THPT Quốc gia môn Toán 2019.
2. Như thí dụ 4 nhưng $h(x) = 3 - x$.
3. Như thí dụ 5 nhưng $h(x) = x^2$.
