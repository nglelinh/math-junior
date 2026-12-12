---
layout: thtt_article
title: "Bài toán về số điểm cực trị của đồ thị hàm số chứa dấu giá trị tuyệt đối"
slug: "04-so-diem-cuc-tri-cua-ham-so-chua-dau-gia-tri-tuyet-doi"
section: "Chuẩn bị cho kỳ thi THPTQG"
author: "Nguyễn Văn Cường (GV THPT Mỹ Đức A, Hà Nội)"
issue: 533
month: 11
year: 2021
magazine_pages: "11–16"
pages: "11–16"
lang: vi
permalink: /thtt/533/04-so-diem-cuc-tri-cua-ham-so-chua-dau-gia-tri-tuyet-doi/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/533/photos/sec-thptqg.webp' | relative_url }}" alt="Chuẩn bị cho kỳ thi Trung học phổ thông Quốc gia">
</figure>

Bài toán về tìm số cực trị của đồ thị hàm số có chứa dấu giá trị tuyệt đối thường xuất hiện trong kỳ thi tốt nghiệp Trung học phổ thông. Dạng toán gây nhiều khó khăn cho học sinh. Bài viết này xin trình bày một cách tiếp cận hai bài toán cơ bản thường được đề cập trong kỳ thi nói trên. Tác giả hy vọng bài viết sẽ có tác dụng thiết thực đối với học sinh trong việc ôn thi tốt nghiệp THPT và là tư liệu tham khảo hữu ích cho các thầy cô giáo.

## Bài toán 1. Tìm số điểm cực trị của đồ thị hàm số $g(x) = |f(x)|$

Ta có: $g(x) = |f(x)| = \sqrt{f^2(x)}$;
$$g'(x) = \frac{f(x) \cdot f'(x)}{\sqrt{f^2(x)}}, \quad \forall f(x) \ne 0.$$

Để tìm cực trị của đồ thị hàm số $g(x) = |f(x)|$ ta giải các PT: $f(x) = 0\ (1)$ và $f'(x) = 0\ (2)$.

Số điểm cực trị của đồ thị hàm số $g(x) = |f(x)|$ bằng tổng số nghiệm bội lẻ của hai phương trình $(1)$ và $(2)$. Nói cách khác, nếu gọi $m$ là số điểm cực trị của hàm số $y = f(x)$, $n$ là số giao điểm của đồ thị $y = f(x)$ với trục hoành (không tính điểm tiếp xúc) thì số điểm cực trị của đồ thị hàm số $g(x) = |f(x)|$ là $m + n$.

**Nhận xét.** Số điểm cực trị của đồ thị hàm số $y = f(x)$ bằng số điểm cực trị của đồ thị các hàm số $y = f(x \pm m)$, $y = f(x) \pm m$ với $m \in \mathbb{R}$.

**Thí dụ 1** *(Đề thi Quốc gia năm 2017)*. Cho hàm số $y = f(x)$ có bảng biến thiên như sau:

| $x$ | $-\infty$ | | $-1$ | | $3$ | | $+\infty$ |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| $y'$ | | $+$ | $0$ | $-$ | $0$ | $+$ | |
| $y$ | $-\infty$ | $\nearrow$ | $5$ | $\searrow$ | $1$ | $\nearrow$ | $+\infty$ |

Đồ thị của hàm số $y = |f(x)|$ có bao nhiêu điểm cực trị?

**A.** $5$ &emsp; **B.** $3$ &emsp; **C.** $4$ &emsp; **D.** $2$.

**Lời giải.** Dựa vào bảng biến thiên ta thấy phương trình $f(x) = 0$ có một nghiệm đơn duy nhất, phương trình $f'(x) = 0$ có hai nghiệm (đồ thị hàm số $y = f(x)$ có hai cực trị) nên đồ thị hàm số $y = |f(x)|$ có ba điểm cực trị. Chọn **B**.

**Thí dụ 2.** Tìm số điểm cực trị của hàm số $y = |(x - 2)^3 (x - 1)(x + 1)|$.

**A.** $5$ &emsp; **B.** $6$ &emsp; **C.** $7$ &emsp; **D.** $3$.

**Lời giải.** Xét hàm số $g(x) = (x - 2)^3(x - 1)(x + 1)$, ta có $g(x) = 0$ có ba nghiệm bội lẻ là $x = 2$, $x = \pm 1$. Mặt khác:
$$\begin{aligned}
g'(x) &= 3(x - 2)^2(x^2 - 1) + 2x(x - 2)^3 \\
&= (x - 2)^2 \bigl[3(x^2 - 1) + 2x(x - 2)\bigr] \\
&= (x - 2)^2 (5x^2 - 4x - 3);
\end{aligned}$$
$g'(x) = 0$ có hai nghiệm bội lẻ. Do đó hàm số $y = |(x - 2)^3(x - 1)(x + 1)|$ có $5$ điểm cực trị. Chọn **A**.

**Thí dụ 3** *(Đề tham khảo của Bộ GD&ĐT, năm 2018)*. Có bao nhiêu giá trị nguyên của tham số $m$ để hàm số $y = |3x^4 - 4x^3 - 12x^2 + m|$ có bảy điểm cực trị?

**A.** $5$ &emsp; **B.** $6$ &emsp; **C.** $7$ &emsp; **D.** $3$.

**Lời giải.** Xét hàm $f(x) = 3x^4 - 4x^3 - 12x^2 + m$. Ta có: $f'(x) = 12x^3 - 12x^2 - 24x = 12x(x^2 - x - 2)$; $f'(x) = 0$ có ba nghiệm $x = 0$, $x = -1$, $x = 2$.

Bảng biến thiên:

| $x$ | $-\infty$ | | $-1$ | | $0$ | | $2$ | | $+\infty$ |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| $y'$ | | $-$ | $0$ | $+$ | $0$ | $-$ | $0$ | $+$ | |
| $y$ | $+\infty$ | $\searrow$ | $m - 5$ | $\nearrow$ | $m$ | $\searrow$ | $m - 32$ | $\nearrow$ | $+\infty$ |

Dựa vào bảng biến thiên ta thấy hàm số có ba điểm cực trị. Để hàm số $y = |3x^4 - 4x^3 - 12x^2 + m|$ có bảy điểm cực trị thì đồ thị hàm số $y = f(x)$ cắt trục hoành tại $4$ điểm phân biệt. Từ bảng biến thiên ta suy ra
$$\begin{cases} m > 0 \\ m - 5 < 0 \end{cases} \Leftrightarrow 0 < m < 5.$$
Vậy có $4$ giá trị nguyên là $m = 1, m = 2, m = 3, m = 4$.

**Thí dụ 4** *(Đề thi TNTHPT, năm 2020)*. Cho hàm số $f(x)$ có $f(0) = 0$. Biết $y = f'(x)$ là hàm số bậc bốn và có đồ thị như hình vẽ.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/533/figures/fig-04-1.svg' | relative_url }}" alt="Đồ thị hàm số y = f'(x) trong Thí dụ 4">
</figure>

Số điểm cực trị của hàm số $g(x) = |f(x^4) - x^2|$ là:

**A.** $5$ &emsp; **B.** $6$ &emsp; **C.** $7$ &emsp; **D.** $3$.

**Lời giải.** Xét hàm số $h(x) = f(x^4) - x^2$ có:
$$h'(x) = 4x^3 f'(x^4) - 2x;$$
$$h'(x) = 0 \Leftrightarrow \left[\begin{array}{l} x = 0 \\ f'(x^4) = \dfrac{1}{2x^2} \quad (1) \end{array}\right.$$

Xét phương trình $(1)$: Đặt $t = x^4$ thì $(1)$ thành $f'(t) = \dfrac{1}{2\sqrt{t}}$ với $t > 0$. Ta thấy hàm $y = f'(t)$ có đồ thị như hình dưới.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/533/figures/fig-04-2.svg' | relative_url }}" alt="Đồ thị y = f'(t) và y = 1/(2 sqrt(t)) trong lời giải Thí dụ 4">
</figure>

Hàm $y = \dfrac{1}{2\sqrt{t}}$ nghịch biến trên $(0; +\infty)$ và $\lim\limits_{t \to +\infty} \dfrac{1}{2\sqrt{t}} = 0$, $\lim\limits_{t \to 0^+} \dfrac{1}{2\sqrt{t}} = +\infty$.

Từ đồ thị ta thấy phương trình $f'(t) = \dfrac{1}{2\sqrt{t}}$ có nghiệm duy nhất $t = a > 0$, khi đó $x = \pm\sqrt[4]{a}$. Ta có bảng biến thiên của hàm số $h(x) = f(x^4) - x^2$:

| $x$ | $-\infty$ | | $-\sqrt[4]{a}$ | | $0$ | | $\sqrt[4]{a}$ | | $+\infty$ |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| $y'$ | | $-$ | $0$ | $+$ | $0$ | $-$ | $0$ | $+$ | |
| $y$ | $+\infty$ | $\searrow$ | | $\nearrow$ | $0$ | $\searrow$ | | $\nearrow$ | $+\infty$ |

Dựa vào BBT ta thấy hàm $h(x)$ có ba điểm cực trị đồng thời đồ thị hàm số $h(x)$ cắt trục hoành tại hai điểm đơn (một điểm tiếp xúc) vì vậy số điểm cực trị của hàm số $g(x) = |f(x^4) - x^2|$ là $5$. Chọn **A**.

**Thí dụ 5.** Có bao nhiêu giá trị nguyên dương của tham số $m$ để hàm số $y = |2x^4 - 4(m + 8)x^2 + m - 2021|$ có năm điểm cực trị?

**A.** $2019$ &emsp; **B.** $2020$ &emsp; **C.** $2021$ &emsp; **D.** $0$.

**Lời giải.** Xét hàm số $f(x) = 2x^4 - 4(m + 8)x^2 + m - 2021$ có:
$$f'(x) = 8x^3 - 8(m + 8)x = 8x\bigl[x^2 - (m + 8)\bigr];$$
$$f'(x) = 0 \Leftrightarrow \left[\begin{array}{l} x = 0 \\ x^2 = m + 8 \end{array}\right.$$

- **TH1:** Nếu $m + 8 \le 0 \Leftrightarrow m \le -8$ thì hàm số $y = f(x)$ có một điểm cực trị nên đồ thị hàm số $y = f(x)$ cắt trục hoành nhiều nhất tại hai điểm. Từ đó suy ra hàm số $y = |2x^4 - 4(m + 8)x^2 + m - 2021|$ có nhiều nhất ba điểm cực trị.
- **TH2:** Nếu $m + 8 > 0 \Leftrightarrow m > -8$ thì hàm số $y = f(x)$ có ba điểm cực trị là $x = 0, x = x_1, x = x_2$.

Bảng biến thiên:

| $x$ | $-\infty$ | | $x_1$ | | $0$ | | $x_2$ | | $+\infty$ |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| $f'(x)$ | | $-$ | $0$ | $+$ | $0$ | $-$ | $0$ | $+$ | |
| $f(x)$ | $+\infty$ | $\searrow$ | $f(x_1)$ | $\nearrow$ | $m - 2021$ | $\searrow$ | $f(x_2)$ | $\nearrow$ | $+\infty$ |

Để hàm số $y = |2x^4 - 4(m + 8)x^2 + m - 2021|$ có năm điểm cực trị thì đồ thị hàm số $y = f(x)$ cắt trục hoành tại hai điểm phân biệt (không tính điểm tiếp xúc). Dựa vào bảng biến thiên ta suy ra $m - 2021 \le 0 \Leftrightarrow m \le 2021$. Vì $m$ nguyên dương nên có $2021$ giá trị thỏa mãn. Chọn **C**.

**Thí dụ 6.** Cho hàm số $y = f(x)$ có bảng biến thiên:

| $x$ | $-\infty$ | | $-2$ | | $3$ | | $+\infty$ |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| $y'$ | | $+$ | $0$ | $-$ | $0$ | $+$ | |
| $y$ | $-\infty$ | $\nearrow$ | $2022$ | $\searrow$ | $-2021$ | $\nearrow$ | $+\infty$ |

Đồ thị hàm số $y = |f(x - 2020) + 2021|$ có bao nhiêu điểm cực trị?

**A.** $5$ &emsp; **B.** $3$ &emsp; **C.** $2$ &emsp; **D.** $1$.

**Lời giải.** Xét hàm số $g(x) = f(x - 2020) + 2021$. Đồ thị hàm số $y = g(x)$ có được bằng cách tịnh tiến đồ thị $y = f(x)$ sang phải theo phương trục hoành $2020$ đơn vị rồi tịnh tiến lên trên theo phương trục tung $2021$ đơn vị. Ta có bảng biến thiên của hàm số $y = g(x)$ như sau:

| $x$ | $-\infty$ | | $2018$ | | $2023$ | | $+\infty$ |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| $y'$ | | $+$ | $0$ | $-$ | $0$ | $+$ | |
| $y$ | $-\infty$ | $\nearrow$ | $4043$ | $\searrow$ | $0$ | $\nearrow$ | $+\infty$ |

Dựa vào bảng biến thiên ta thấy đồ thị hàm số $g(x) = f(x - 2020) + 2021$ cắt trục hoành tại một điểm, tiếp xúc tại một điểm. Từ đó suy ra đồ thị hàm số $y = |f(x - 2020) + 2021|$ có ba điểm cực trị. Chọn **B**.

**Thí dụ 7.** Cho hàm số $y = f(x)$ có đồ thị $(C)$ như hình vẽ.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/533/figures/fig-04-3.svg' | relative_url }}" alt="Đồ thị (C) của hàm số y = f(x) trong Thí dụ 7">
</figure>

Tìm số giá trị nguyên dương của $m$ để đồ thị hàm số $y = |f(x - 2020) + m|$ có $5$ điểm cực trị?

**A.** $3$ &emsp; **B.** $5$ &emsp; **C.** $2$ &emsp; **D.** $1$.

**Lời giải.** Dựa vào đồ thị ta thấy hàm số $y = f(x)$ có ba điểm cực trị nên đồ thị hàm số $y = f(x - 2020)$ cũng có ba điểm cực trị. Vậy để đồ thị hàm số $y = |f(x - 2020) + m|$ có năm điểm cực trị thì phương trình $f(x - 2020) + m = 0$ phải có hai nghiệm bội lẻ, hay đường thẳng $y = -m$ cắt đồ thị $(C'): y = f(x - 2020)$ tại hai điểm phân biệt. Dựa vào đồ thị ta có:
$$\left[\begin{array}{l} -6 < -m \le -3 \\ -m \ge 2 \end{array}\right. \Leftrightarrow \left[\begin{array}{l} 3 \le m < 6 \\ m \le -2 \end{array}\right.$$
Do $m$ nguyên dương nên $m \in \{3, 4, 5\}$. Vậy có ba giá trị của $m$ thỏa mãn bài toán. Chọn **A**.

**Thí dụ 8.** Cho hàm số $y = f(x) = x^3 + bx^2 + cx + d$ với $b, c, d \in \mathbb{R}$ và thỏa mãn $\begin{cases} d > 2021 \\ b + c + d - 2020 < 0 \end{cases}$. Hàm số $y = |f(x) - 2021|$ có bao nhiêu điểm cực trị?

**A.** $3$ &emsp; **B.** $5$ &emsp; **C.** $2$ &emsp; **D.** $1$.

**Lời giải.** Ta có hàm số $g(x) = f(x) - 2021$ là hàm số bậc $3$ nên liên tục trên $\mathbb{R}$. Mặt khác
$$\lim_{x \to +\infty} g(x) = \lim_{x \to +\infty} (x^3 + bx^2 + cx + d - 2021) = +\infty$$
nên $\exists \alpha > 1$ để $g(\alpha) > 0$, $g(1) = b + c + d - 2020 < 0$, suy ra $g(1) \cdot g(\alpha) < 0$ nên phương trình $g(x) = 0$ có ít nhất một nghiệm thuộc $(1; \alpha)$. Tương tự:
$$\lim_{x \to -\infty} g(x) = \lim_{x \to -\infty} (x^3 + bx^2 + cx + d - 2021) = -\infty$$
$\Rightarrow \exists \beta < 0$ để $g(\beta) < 0$, $g(0) = d - 2021 > 0$, suy ra $g(\beta) \cdot g(0) < 0$, $g(0) \cdot g(1) < 0$ nên phương trình $g(x) = 0$ có ít nhất một nghiệm trên mỗi khoảng $(\beta; 0)$, $(0; 1)$. Kết hợp lại ta có phương trình $g(x) = 0$ có ba nghiệm phân biệt đồng thời đồ thị $g(x)$ có hai điểm cực trị (tính chất hàm bậc ba). Vậy hàm số $y = |f(x) - 2021|$ có $5$ điểm cực trị. Chọn **B**.

**Thí dụ 9.** Cho hàm số $y = f(x) = (m^8 + 1)x^4 - 2(m^4 \cdot 3^m + 1)x^2 + 9^m + 2022$ với $m$ là tham số. Hàm số $y = |f(x) - 2020|$ có bao nhiêu điểm cực trị?

**A.** $4$ &emsp; **B.** $3$ &emsp; **C.** $2$ &emsp; **D.** $1$.

**Lời giải.** Ta có:
$$y = |f(x) - 2020| = \sqrt{\bigl[f(x) - 2020\bigr]^2}, \quad y' = \frac{f'(x)\bigl[f(x) - 2020\bigr]}{|f(x) - 2020|}$$
với mọi $x$ thỏa mãn $f(x) - 2020 \ne 0$.

Mặt khác $-2(m^4 \cdot 3^m + 1)(m^8 + 1) < 0,\ \forall m$ nên hàm số $y = f(x)$ có ba điểm cực trị hay phương trình $f'(x) = 0$ có ba nghiệm (hàm số $y = ax^4 + bx^2 + c$ có $ab < 0$ thì có ba điểm cực trị). Xét phương trình:
$$(m^8 + 1)t^2 - 2(m^4 \cdot 3^m + 1)t + 9^m + 2 = 0 \quad (t = x^2)$$
có
$$\begin{aligned}
\Delta' &= (3^m \cdot m^4 + 1)^2 - (m^8 + 1)(9^m + 2) \\
&= -(9^m - 2 \cdot 3^m \cdot m^4 + m^8) - m^8 - 1 \\
&= -(3^m - m^4)^2 - m^8 - 1 < 0.
\end{aligned}$$
Từ đó suy ra phương trình $f(x) - 2020 = 0$ vô nghiệm. Vậy hàm số $y = |f(x) - 2020|$ có ba cực trị. Chọn **B**.

**Thí dụ 10.** Cho hàm số $y = f(x)$ có đồ thị như hình vẽ.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/533/figures/fig-04-4.svg' | relative_url }}" alt="Đồ thị hàm số y = f(x) trong Thí dụ 10">
</figure>

Có bao nhiêu giá trị nguyên $m \le 10$ để hàm số $g(x) = |f^2(x) + 2f(x) + m|$ có $3$ điểm cực trị?

**A.** $3$ &emsp; **B.** $5$ &emsp; **C.** $7$ &emsp; **D.** $10$.

**Lời giải.** Xét $h(x) = f^2(x) + 2f(x) + m$,
$$h'(x) = 2f(x) \cdot f'(x) + 2f'(x) = 2f'(x)\bigl[f(x) + 1\bigr];$$
$$h'(x) = 0 \Leftrightarrow \left[\begin{array}{l} f'(x) = 0 \quad (1) \\ f(x) = -1 \quad (2) \end{array}\right.$$

Dựa vào đồ thị ta thấy PT $(1)$ có $2$ nghiệm là $x = \pm 1$, PT $(2)$ có một nghiệm $x = a < -1$. Ta có:
$$\begin{aligned}
h(1) &= f^2(1) + 2f(1) + m = m, \\
h(-1) &= f^2(-1) + 2f(-1) + m = 24 + m, \\
h(a) &= f^2(a) + 2f(a) + m = 1 - 2 + m = m - 1.
\end{aligned}$$

Bảng biến thiên của hàm $h(x)$:

| $x$ | $-\infty$ | | $a$ | | $-1$ | | $1$ | | $+\infty$ |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| $h'(x)$ | | $-$ | $0$ | $+$ | $0$ | $-$ | $0$ | $+$ | |
| $h(x)$ | $+\infty$ | $\searrow$ | $m - 1$ | $\nearrow$ | $m + 24$ | $\searrow$ | $m$ | $\nearrow$ | $+\infty$ |

Dựa vào bảng biến thiên ta thấy hàm số $h(x) = f^2(x) + 2f(x) + m$ có ba điểm cực trị. Vậy để hàm số $g(x) = |f^2(x) + 2f(x) + m|$ có ba điểm cực trị thì đồ thị hàm $h(x)$ nằm trên trục hoành (có thể tiếp xúc). Ta cần có $m - 1 \ge 0 \Leftrightarrow m \ge 1$. Vậy có $10$ giá trị của $m$ thỏa mãn. Chọn **D**.

## Bài toán 2. Tìm số điểm cực trị của đồ thị hàm số $g(x) = f(|x|)$

Ta có: $y = f(|x|) \Rightarrow y' = \dfrac{x}{|x|} \cdot f'(|x|),\ \forall x \ne 0$.

Nhận thấy $x = 0$ là một điểm cực trị của hàm số. Để tìm cực trị của hàm số $g(x) = f(|x|)$ ta giải phương trình $f'(t) = 0\ (t = |x| > 0)$. Mỗi nghiệm $t > 0$ cho ta hai nghiệm của $x$. Vì vậy nếu hàm số $y = f(x)$ có $m$ điểm cực trị dương thì hàm số $g(x) = f(|x|)$ có $2m + 1$ điểm cực trị.

**Thí dụ 1.** Hàm số $(C): y = f(x)$ liên tục trên $\mathbb{R}$ và có bảng biến thiên như sau:

| $x$ | $-\infty$ | | $2$ | | $4$ | | $+\infty$ |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| $y'$ | | $+$ | $0$ | $-$ | $0$ | $+$ | |
| $y$ | $-\infty$ | $\nearrow$ | $5$ | $\searrow$ | $1$ | $\nearrow$ | $+\infty$ |

Hỏi hàm số $g(x) = f(|2x + 2| - 4) - 5$ có bao nhiêu điểm cực trị?

**A.** $3$ &emsp; **B.** $4$ &emsp; **C.** $5$ &emsp; **D.** $7$.

**Lời giải.** Dựa vào bảng biến thiên, ta thấy $y = f(x)$ có $2$ điểm cực trị $x = 2; x = 4$. Ta có:
$$g'(x) = (|2x + 2| - 4)' f'(|2x + 2| - 4) = \frac{2x + 2}{|2x + 2|} \cdot f'(|2x + 2| - 4), \quad \forall x \ne -1.$$

Nhận thấy hàm số $g(x)$ có một điểm cực trị $x = -1$. Ta có:
$$f'(|2x + 2| - 4) = 0 \Leftrightarrow \left[\begin{array}{l} |2x + 2| - 4 = 2 \\ |2x + 2| - 4 = 4 \end{array}\right. \Leftrightarrow \left[\begin{array}{l} |x + 1| = 3 \\ |x + 1| = 4 \end{array}\right. \Leftrightarrow \left[\begin{array}{l} x = 2,\ x = -4 \\ x = 3,\ x = -5 \end{array}\right.$$
Vậy hàm số $g(x) = f(|2x + 2| - 4) - 5$ có $5$ điểm cực trị. Chọn **C**.

**Thí dụ 2.** Cho hàm số $y = f(x) = \dfrac{2}{3}x^3 - (m + 2)x^2 + 2(m^2 - 16)x + 2021$. Có bao nhiêu giá trị nguyên dương của tham số $m$ để hàm số $f(|x|)$ có đúng $3$ điểm cực trị?

**A.** $4$ &emsp; **B.** $6$ &emsp; **C.** $7$ &emsp; **D.** $3$.

**Lời giải.** Ta có:
$$f'(x) = 2x^2 - 2(m + 2)x + 2(m^2 - 16);$$
$$f'(x) = 0 \Leftrightarrow x^2 - (m + 2)x + m^2 - 16 = 0 \quad (1).$$

Để hàm số $f(|x|)$ có đúng $3$ điểm cực trị thì hàm số $y = f(x)$ phải có đúng $1$ điểm cực trị có hoành độ dương.

- **TH1:** PT $(1)$ có $2$ nghiệm trái dấu $\Leftrightarrow m^2 - 16 < 0 \Leftrightarrow -4 < m < 4$.
- **TH2:** PT $(1)$ có $1$ nghiệm bằng $0$ và $1$ nghiệm dương $\Leftrightarrow \begin{cases} m^2 - 16 = 0 \\ m + 2 > 0 \end{cases} \Leftrightarrow m = 4$.

Do $m$ nguyên dương, kết hợp hai trường hợp ta có $m \in \{1, 2, 3, 4\}$. Vậy có $4$ giá trị $m$ cần tìm. Chọn **A**.

**Thí dụ 3** *(Đề thi TNTHPT, năm 2021)*. Cho hàm số $y = f(x)$ có đạo hàm $f'(x) = (x - 8)(x^2 - 9)$ với $\forall x \in \mathbb{R}$. Hỏi có bao nhiêu giá trị nguyên dương của $m$ để hàm số $f(|x^3 + 6x| + m)$ có ít nhất $3$ cực trị?

**A.** $5$ &emsp; **B.** $7$ &emsp; **C.** $8$ &emsp; **D.** $6$.

**Lời giải.** Từ giả thiết $f'(x) = (x - 8)(x^2 - 9)$ đạt cực trị tại $x = 8, x = \pm 3$. Đặt $g(x) = f(|x^3 + 6x| + m)$. Ta có:
$$g'(x) = \bigl[f(|x^3 + 6x| + m)\bigr]' = \frac{(3x^2 + 6)(x^3 + 6x)}{|x^3 + 6x|} \cdot f'(|x^3 + 6x| + m)$$
với $x \ne 0$. Nhận thấy $x = 0$ là $1$ điểm cực trị của hàm số $g(x)$. Để hàm số $g(x)$ có ít nhất $3$ cực trị thì $g'(x)$ phải có ít nhất $3$ nghiệm bội lẻ hay $f'(|x^3 + 6x| + m) = 0$ có ít nhất $2$ nghiệm bội lẻ khác $0$. Ta có:
$$f'(|x^3 + 6x| + m) = 0 \Leftrightarrow \left[\begin{array}{l} |x^3 + 6x| + m = -3 \\ |x^3 + 6x| + m = 3 \\ |x^3 + 6x| + m = 8 \end{array}\right. \Leftrightarrow \left[\begin{array}{l} |x^3 + 6x| = -m - 3 \\ |x^3 + 6x| = -m + 3 \\ |x^3 + 6x| = -m + 8 \end{array}\right.$$

Để $f'(|x^3 + 6x| + m) = 0$ có ít nhất $2$ nghiệm bội lẻ khác $0$ thì $8 - m > 0 \Leftrightarrow m < 8$. Do $m$ nguyên dương nên $m \in [1; 7]$. Vậy có $7$ giá trị $m$ cần tìm. Chọn **B**.

## Bài tập tự luyện

**Bài tập 1.** Cho hàm số $f(x) = x^4 + bx^2 + c$ với $b, c \in \mathbb{R}$ và thỏa mãn $\begin{cases} c > 2021 \\ b + c - 2020 < 0 \end{cases}$. Hàm số $y = |f(x) - 2021|$ có bao nhiêu điểm cực trị?

**A.** $7$ &emsp; **B.** $5$ &emsp; **C.** $3$ &emsp; **D.** $1$.

**Bài tập 2.** Cho hàm số $y = f(x)$ có bảng biến thiên như sau:

| $x$ | $-\infty$ | | $-1$ | | $2$ | | $+\infty$ |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| $y'$ | | $+$ | $0$ | $-$ | $0$ | $+$ | |
| $y$ | $-\infty$ | $\nearrow$ | $2$ | $\searrow$ | $-2$ | $\nearrow$ | $+\infty$ |

Hỏi hàm số $g(x) = |f^2(x) - 4f(x) + 1|$ có bao nhiêu điểm cực trị?

**A.** $7$ &emsp; **B.** $6$ &emsp; **C.** $5$ &emsp; **D.** $4$.

**Bài tập 3** *(Đề TNTHPT, năm 2020)*. Cho hàm số $f(x)$ có $f(0) = 0$. Biết $y = f'(x)$ là hàm số bậc bốn và có đồ thị là đường cong trong hình vẽ.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/533/figures/fig-04-5.svg' | relative_url }}" alt="Đồ thị hàm số y = f'(x) trong Bài tập 3">
</figure>

Số điểm cực trị của hàm số $g(x) = |f(x^4) + x^2|$ là:

**A.** $3$ &emsp; **B.** $6$ &emsp; **C.** $5$ &emsp; **D.** $4$.

**Bài tập 4** *(Đề TNTHPT, năm 2021)*. Cho hàm số $y = f(x)$ có đạo hàm $f'(x) = (x - 9)(x^2 - 16),\ \forall x \in \mathbb{R}$. Có bao nhiêu giá trị nguyên dương của tham số $m$ để hàm số $g(x) = f(|x^3 + 7x| + m)$ có ít nhất $3$ điểm cực trị?

**A.** $16$ &emsp; **B.** $9$ &emsp; **C.** $4$ &emsp; **D.** $8$.
