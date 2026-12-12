---
layout: thtt_article
title: "Một số dạng toán về số nghiệm của phương trình có chứa hàm hợp"
slug: "04-mot-so-dang-toan-ve-so-nghiem-phuong-trinh-chua-ham-hop"
section: "Chuẩn bị cho kỳ thi THPT Quốc gia"
author: "Lê Thế Thông (GV THPT Lê Quảng Chí, Kỳ Anh, Hà Tĩnh)"
issue: 538
month: 4
year: 2022
magazine_pages: "10–16"
pages: "10–16"
lang: vi
permalink: /thtt/538/04-mot-so-dang-toan-ve-so-nghiem-phuong-trinh-chua-ham-hop/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/538/photos/sec-thptqg.webp' | relative_url }}" alt="Chuyên mục Chuẩn bị cho kỳ thi Trung học phổ thông Quốc gia">
</figure>

Các câu hỏi xác định số nghiệm của phương trình chứa hàm hợp xuất hiện thường xuyên trong các đề thi THPT Quốc gia và thường gây lúng túng khi ôn luyện. Bài viết này hệ thống ba dạng bài cơ bản kèm ví dụ minh họa và bài tập tự luyện.

## Dạng 1. Xác định số nghiệm của phương trình $f(u(x)) = a$ với $a$ là hằng số

**Cách tiếp cận.** Sử dụng tính chất: Giả sử $u(x)$ xác định trên $(a; b)$ nhận giá trị trên $(c; d)$, và $y = f(u(x))$ xác định trên $(c; d)$ nhận giá trị trên $\mathbb{R}$. Khi đó nếu
$$f(x) = a \Leftrightarrow \left[\begin{array}{l} x = x_1 \\ x = x_2 \\ \dots \\ x = x_k \end{array}\right. \quad \text{thì} \quad f(u(x)) = a \Leftrightarrow \left[\begin{array}{l} u(x) = x_1 \\ u(x) = x_2 \\ \dots \\ u(x) = x_k. \end{array}\right.$$

**Thí dụ 1** *(Đề thi thử THPT chuyên Hà Tĩnh, 2020).* Cho hàm số $y = f(x)$ có bảng biến thiên:

| $x$ | $-\infty$ | | $-2$ | | $2$ | | $+\infty$ |
|---|---|---|---|---|---|---|---|
| $f'(x)$ | | $+$ | $0$ | $-$ | $0$ | $+$ | |
| $f(x)$ | $-\infty$ | $\nearrow$ | $2$ | $\searrow$ | $-2$ | $\nearrow$ | $+\infty$ |

Biết $f(0) = 0$, số nghiệm thuộc đoạn $\left[-\dfrac{\pi}{6}; \dfrac{7\pi}{3}\right]$ của phương trình $f\!\left(f(\sqrt{3}\sin x + \cos x)\right) = 1$ là:
**A.** $4$ &emsp; **B.** $3$ &emsp; **C.** $2$ &emsp; **D.** $5$.

*Lời giải.* Đặt $t = \sqrt{3}\sin x + \cos x = 2\sin\!\left(x + \dfrac{\pi}{6}\right)$. Với $x \in \left[-\dfrac{\pi}{6}; \dfrac{7\pi}{3}\right]$ thì $x + \dfrac{\pi}{6} \in \left[0; \dfrac{5\pi}{2}\right]$, suy ra $t \in [-2; 2]$. Từ đường tròn lượng giác thấy: mỗi $t \in [0; 2)$ cho $3$ nghiệm $x$, mỗi $t \in (-2; 0) \cup \{2\}$ cho $2$ nghiệm $x$, và $t = -2$ cho $1$ nghiệm $x$. Ta có:
$$f\!\left(f(\sqrt{3}\sin x + \cos x)\right) = 1 \Leftrightarrow \left[\begin{array}{l} f(\sqrt{3}\sin x + \cos x) = a > 2 \\ f(\sqrt{3}\sin x + \cos x) = b \in (-2; 0) \\ f(\sqrt{3}\sin x + \cos x) = c < -2 \end{array}\right. \Leftrightarrow \left[\begin{array}{l} \sqrt{3}\sin x + \cos x = t_1 > 2 \\ \sqrt{3}\sin x + \cos x = t_2 > 2 \\ \sqrt{3}\sin x + \cos x = t_3 \in (0; 2) \\ \sqrt{3}\sin x + \cos x = t_4 < -2 \\ \sqrt{3}\sin x + \cos x = t_5 < -2. \end{array}\right.$$
Do đó phương trình có $3$ nghiệm. **Chọn B.**

**Thí dụ 2** *(Đề thi thử THPT chuyên Quang Trung, Bình Phước, lần 3, 2020).* Cho hàm số $y = f(x)$ liên tục trên $\mathbb{R}$ có bảng biến thiên:

| $x$ | $-\infty$ | | $-\frac{1}{4}$ | | $0$ | | $\frac{1}{4}$ | | $+\infty$ |
|---|---|---|---|---|---|---|---|---|---|
| $f(x)$ | $+\infty$ | $\searrow$ | $-1$ | $\nearrow$ | $3$ | $\searrow$ | $2$ | $\nearrow$ | $+\infty$ |

Hỏi phương trình $2f(x^2 - |x|) = 5$ có bao nhiêu nghiệm?
**A.** $4$ &emsp; **B.** $6$ &emsp; **C.** $8$ &emsp; **D.** $5$.

*Lời giải.* Ta có:
$$2f(x^2 - |x|) = 5 \Leftrightarrow f(x^2 - |x|) = \frac{5}{2} \Leftrightarrow \left[\begin{array}{l} x^2 - |x| = a \in \left(-\infty; -\dfrac{1}{4}\right) \\ x^2 - |x| = b \in \left(-\dfrac{1}{4}; 0\right) \\ x^2 - |x| = c \in \left(0; \dfrac{1}{4}\right) \\ x^2 - |x| = d \in \left(\dfrac{1}{4}; +\infty\right). \end{array}\right.$$
Xét $u(x) = x^2 - x$ trên $\mathbb{R}$ có $u'(x) = 2x - 1$. Bảng biến thiên của $y = u(|x|)$:

| $x$ | $-\infty$ | | $-\frac{1}{2}$ | | $0$ | | $\frac{1}{2}$ | | $+\infty$ |
|---|---|---|---|---|---|---|---|---|---|
| $u(\lvert x \rvert)$ | $+\infty$ | $\searrow$ | $-\frac{1}{4}$ | $\nearrow$ | $0$ | $\searrow$ | $-\frac{1}{4}$ | $\nearrow$ | $+\infty$ |

Từ bảng biến thiên suy ra phương trình đã cho có $8$ nghiệm. **Chọn C.**

## Dạng 2. Tìm điều kiện của tham số $m$ để phương trình $f(u(x)) = m$ có nghiệm, có $k$ nghiệm

**Cách tiếp cận:**
- Đặt $t = u(x)$, khảo sát tìm miền giá trị của $t$ và số nghiệm $x$ ứng với mỗi giá trị $t$ (nếu cần đếm $k$ nghiệm).
- Lập bảng biến thiên (hoặc đọc đồ thị) cho hàm $f(u)$ trên miền giá trị vừa tìm và kết luận.

**Thí dụ 3.** Cho $y = f(x)$ liên tục trên $\mathbb{R}$ thỏa $\lim_{x \to -\infty} f(x) = \lim_{x \to +\infty} f(x) = -\infty$ có đồ thị như hình vẽ. Với giả thiết phương trình $f\!\left(1 - \sqrt{x^3 + x}\right) = a$ có nghiệm, gọi $m$ và $n$ là số nghiệm lớn nhất và ít nhất khi $a$ thay đổi. Giá trị của $m + n$ bằng:
**A.** $4$ &emsp; **B.** $6$ &emsp; **C.** $3$ &emsp; **D.** $5$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/538/figures/fig-04-ex3.svg' | relative_url }}" alt="Đồ thị hàm số Thí dụ 3">
</figure>

*Lời giải.* Điều kiện $x \ge 0$. Xét $u(x) = 1 - \sqrt{x^3 + x}$ trên $[0; +\infty)$, ta có $u'(x) = -\dfrac{3x^2 + 1}{2\sqrt{x^3 + x}} < 0\ (\forall x > 0)$, $u(0) = 1$, $\lim_{x \to +\infty} u(x) = -\infty$. Mỗi $u \in (-\infty; 1]$ ứng với đúng một $x \in [0; +\infty)$. Bảng biến thiên của $f(u)$ trên $(-\infty; 1]$:

| $u$ | $-\infty$ | | $-1$ | | $1$ |
|---|---|---|---|---|---|
| $f'(u)$ | | $+$ | $0$ | $-$ | |
| $f(u)$ | $-\infty$ | $\nearrow$ | $1$ | $\searrow$ | $-3$ |

Từ bảng biến thiên, phương trình có nhiều nhất $2$ nghiệm và ít nhất $1$ nghiệm, nên $m + n = 3$. **Chọn C.**

**Thí dụ 4** *(Đề thi thử THPT chuyên ĐH Vinh, lần 2, 2020).* Cho $y = f(x)$ liên tục trên $\mathbb{R}$ có đồ thị như hình vẽ. Có bao nhiêu giá trị nguyên của $m$ để phương trình $f(|x^3 - 3x|) = m$ có đúng $12$ nghiệm phân biệt thuộc $[-2; 2]$?
**A.** $4$ &emsp; **B.** $3$ &emsp; **C.** $1$ &emsp; **D.** $2$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/538/figures/fig-04-ex4.svg' | relative_url }}" alt="Đồ thị hàm số Thí dụ 4">
</figure>

*Lời giải.* Xét $u(x) = x^3 - 3x$ trên $[-2; 2]$, có $u'(x) = 3x^2 - 3$. Bảng biến thiên của $|u(x)|$ trên $[-2; 2]$:

| $x$ | $-2$ | | $-\sqrt{3}$ | | $-1$ | | $0$ | | $1$ | | $\sqrt{3}$ | | $2$ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| $\lvert u(x) \rvert$ | $2$ | $\searrow$ | $0$ | $\nearrow$ | $2$ | $\searrow$ | $0$ | $\nearrow$ | $2$ | $\searrow$ | $0$ | $\nearrow$ | $2$ |

Mỗi $|u| \in (0; 2)$ cho $6$ nghiệm $x \in [-2; 2]$, $|u| = 2$ cho $4$ nghiệm, $|u| = 0$ cho $3$ nghiệm. Để phương trình có đúng $12$ nghiệm thì $f(|u|) = m$ phải có đúng $2$ nghiệm $|u| \in (0; 2)$. Từ đồ thị $f(x)$ trên $[0; 2]$ suy ra $-2 < m < 0$ hoặc $2 < m < 3$. Do $m \in \mathbb{Z}$ nên $m = -1$ (có $1$ giá trị). **Chọn C.**

Khi thay $m$ bởi $f(m)$ (dạng $f(u(x)) = f(m)$), ta có hai cách tiếp cận: sử dụng tính đơn điệu ($f(u(x)) = f(v(x)) \Leftrightarrow u(x) = v(x)$ trên miền đơn điệu), hoặc đọc đồ thị hai lần (tìm điều kiện của $f(u)$ rồi suy ra điều kiện của $m$).

**Thí dụ 5.** Cho $y = f(x)$ liên tục trên $\mathbb{R}$ có đồ thị như hình vẽ. Có bao nhiêu giá trị nguyên của $m$ để phương trình
$$f\!\left(\left|\frac{3\sin x - \cos x - 1}{2\cos x - \sin x + 4}\right|\right) = f(m^2 + 4m + 4)$$
có nghiệm? **A.** $3$ &emsp; **B.** $4$ &emsp; **C.** $5$ &emsp; **D.** Vô số.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/538/figures/fig-04-ex5.svg' | relative_url }}" alt="Đồ thị hàm số Thí dụ 5">
</figure>

*Lời giải.* Ta có $m^2 + 4m + 4 \ge 0\ (\forall m \in \mathbb{R})$. Đặt $u(x) = \dfrac{3\sin x - \cos x - 1}{2\cos x - \sin x + 4} \Rightarrow (u + 3)\sin x - (2u + 1)\cos x = 4u + 1$. Điều kiện có nghiệm cho $-\dfrac{9}{11} \le u \le 1$, suy ra $0 \le |u| \le 1$. Trên $(0; +\infty)$ hàm $f$ đồng biến, nên phương trình tương đương $|u(x)| = m^2 + 4m + 4$, có nghiệm khi $0 \le m^2 + 4m + 4 \le 1$. Với $m \in \mathbb{Z}$ suy ra $m \in \{-3; -2; -1\}$. **Chọn A.**

**Thí dụ 6.** Cho hàm bậc ba $y = f(x)$ có đồ thị như hình vẽ. Số giá trị nguyên dương của $m$ để phương trình $f\!\left(x - \sqrt{x^2 + 1}\right) = f(m)$ có nghiệm là:
**A.** $3$ &emsp; **B.** $0$ &emsp; **C.** $2$ &emsp; **D.** $1$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/538/figures/fig-04-ex6.svg' | relative_url }}" alt="Đồ thị hàm số Thí dụ 6">
</figure>

*Lời giải.* Xét $u(x) = x - \sqrt{x^2 + 1}$ có $u'(x) = \dfrac{\sqrt{x^2 + 1} - x}{\sqrt{x^2 + 1}} > 0\ (\forall x \in \mathbb{R})$, $\lim_{x \to -\infty} u(x) = -\infty$, $\lim_{x \to +\infty} u(x) = 0$. Vậy $u \in (-\infty; 0)$. Từ đồ thị suy ra $f(u) \le 3$ với mọi $u \in (-\infty; 0)$, kéo theo $f(m) \le 3 \Rightarrow m \le 2$. Vì $m$ nguyên dương nên $m \in \{1; 2\}$. **Chọn C.**

## Dạng 3. Phương trình $f(u(x)) = g(u(x)) + m$

**Cách tiếp cận:** Đặt $t = u(x)$ rồi khảo sát $h(t) = f(t) - g(t)$ trên miền giá trị của $t$, hoặc xét tương giao giữa đồ thị $y = f(t)$ và $y = g(t)$.

**Thí dụ 7** *(Đề thi thử THPT chuyên Quang Trung, Bình Phước, lần 4, 2019–2020).* Cho $y = f(x)$ có đồ thị như hình vẽ. Có bao nhiêu giá trị nguyên của $m$ để phương trình $\dfrac{1}{3}f\!\left(\dfrac{x}{2} + 1\right) + x = m$ có nghiệm thuộc $[-2; 2]$?
**A.** $7$ &emsp; **B.** $6$ &emsp; **C.** $8$ &emsp; **D.** $5$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/538/figures/fig-04-ex7.svg' | relative_url }}" alt="Đồ thị hàm số Thí dụ 7">
</figure>

*Lời giải.* Viết lại phương trình: $\dfrac{1}{3}f\!\left(\dfrac{x}{2} + 1\right) + 2\left(\dfrac{x}{2} + 1\right) = m + 2$. Đặt $t = \dfrac{x}{2} + 1 \in [0; 2]$ khi $x \in [-2; 2]$. Xét $g(t) = \dfrac{1}{3}f(t) + 2t$ trên $[0; 2]$ có $g'(t) = \dfrac{1}{3}f'(t) + 2 > 0\ (\forall t \in [0; 2])$. Điều kiện có nghiệm là $g(0) \le m + 2 \le g(2) \Leftrightarrow -\dfrac{10}{3} \le m \le 4$. Với $m \in \mathbb{Z}$ có $8$ giá trị $m \in \{-3; -2; -1; 0; 1; 2; 3; 4\}$. **Chọn C.**

**Thí dụ 8.** Cho $y = f(x)$ liên tục trên $\mathbb{R}$ có đồ thị như hình vẽ. Có bao nhiêu giá trị nguyên của $m$ để phương trình $f(f(x) + m) + 1 = f(x) + m$ có đúng $3$ nghiệm phân biệt trên $[-1; 1]$?
**A.** $1$ &emsp; **B.** $2$ &emsp; **C.** $3$ &emsp; **D.** $4$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/538/figures/fig-04-ex8.svg' | relative_url }}" alt="Đồ thị hàm số Thí dụ 8">
</figure>

*Lời giải.* Đặt $t = f(x) + m$, ta có $f(t) = t - 1$. Từ tương giao của $y = f(t)$ và $y = t - 1$ thu được $t \in \{-2; 0; 2\}$, tức là $f(x) \in \{-m - 2;\ -m;\ -m + 2\}$. Trên $[-1; 1]$, $f(x)$ đơn điệu nên mỗi giá trị của $f(x)$ trong miền giá trị trên $[-1; 1]$ cho duy nhất một $x$. Dựa vào đồ thị suy ra có đúng $3$ nghiệm phân biệt khi $m = 1$. **Chọn A.**

## Bài tập đề nghị

**1.** *(Đề thi thử Sở GD&ĐT Nam Định, 2020)* Cho $y = f(x)$ có bảng biến thiên:

| $x$ | $-\infty$ | | $-\frac{1}{4}$ | | $0$ | | $2$ | | $+\infty$ |
|---|---|---|---|---|---|---|---|---|---|
| $y'$ | | $-$ | $0$ | $+$ | $0$ | $-$ | $0$ | $+$ | |
| $y$ | $+\infty$ | $\searrow$ | $-2$ | $\nearrow$ | $2$ | $\searrow$ | $-4$ | $\nearrow$ | $+\infty$ |

Số nghiệm thuộc $\left[-\dfrac{\pi}{2}; \dfrac{5\pi}{2}\right]$ của phương trình $5f(\cos^2 x - \cos x) = 1$ là:
**A.** $11$ &emsp; **B.** $10$ &emsp; **C.** $9$ &emsp; **D.** $12$.

**2.** Cho hàm bậc ba $y = f(x)$ có đồ thị như hình dưới đây. Tìm số nghiệm thực của phương trình $f\!\left(\sqrt{-x^2 + 4x - 3}\right) = -2$.
**A.** $4$ &emsp; **B.** $1$ &emsp; **C.** $3$ &emsp; **D.** $5$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/538/figures/fig-04-bt2.svg' | relative_url }}" alt="Đồ thị Bài tập 2">
</figure>

**3.** Cho $y = f(x)$ liên tục trên $\mathbb{R}$ có đồ thị như hình dưới đây. Có bao nhiêu giá trị nguyên của $m \in [-10; 10]$ để phương trình $f(x^3 - 3x^2 + 2) = m^2 - 3m$ có nghiệm thuộc $[1; 3)$?
**A.** $4$ &emsp; **B.** $6$ &emsp; **C.** $21$ &emsp; **D.** $5$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/538/figures/fig-04-bt3.svg' | relative_url }}" alt="Đồ thị Bài tập 3">
</figure>

**4.** *(Đề thi thử Sở GD&ĐT Hà Tĩnh, 2020)* Cho $y = f(x)$ liên tục trên $\mathbb{R}$ có đồ thị như hình vẽ. Có bao nhiêu giá trị nguyên của $m$ để phương trình $f(f(\cos x)) = m$ có nghiệm thuộc $\left(\dfrac{\pi}{2}; \dfrac{3\pi}{2}\right)$?
**A.** $4$ &emsp; **B.** $2$ &emsp; **C.** $3$ &emsp; **D.** $5$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/538/figures/fig-04-bt4.svg' | relative_url }}" alt="Đồ thị Bài tập 4">
</figure>

**5.** Cho $y = f(x)$ liên tục trên $\mathbb{R}$ có đồ thị như hình dưới đây. Có bao nhiêu giá trị nguyên của $m$ để phương trình $f(2\log_2 x) = m$ có nghiệm duy nhất trên $\left[\dfrac{1}{2}; 2\right)$?
**A.** $4$ &emsp; **B.** $6$ &emsp; **C.** $9$ &emsp; **D.** $5$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/538/figures/fig-04-bt5.svg' | relative_url }}" alt="Đồ thị Bài tập 5">
</figure>

**6.** *(Đề thi thử Sở GD&ĐT Phú Thọ, lần 2, 2019)* Cho $y = f(x)$ thỏa $f(0) < \dfrac{7}{6}$ và có bảng biến thiên:

| $x$ | $-\infty$ | | $1$ | | $3$ | | $+\infty$ |
|---|---|---|---|---|---|---|---|
| $y'$ | | $-$ | $0$ | $+$ | $0$ | $-$ | |
| $y$ | $+\infty$ | $\searrow$ | $1$ | $\nearrow$ | $\frac{15}{13}$ | $\searrow$ | $-\infty$ |

Giá trị lớn nhất của tham số $m$ để phương trình $e^{2f^3(x) - \frac{13}{2}f^2(x) + 7f(x) - \frac{1}{2}} = m$ có nghiệm trên $[0; 2]$ là:
**A.** $e^2$ &emsp; **B.** $e^{\frac{15}{13}}$ &emsp; **C.** $e^4$ &emsp; **D.** $e^3$.

**7.** Cho $y = f(x)$ có đồ thị như hình vẽ. Tìm tất cả các giá trị nguyên của $m$ để phương trình $f(1 + \sin x) = f(m)$ có nghiệm:
**A.** $m \in \{-1; 0; 1; 2\}$ &emsp; **B.** $m \in \{0; 1; 2\}$ &emsp; **C.** $m \in \varnothing$ &emsp; **D.** $m \in \{0; 1\}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/538/figures/fig-04-bt7.svg' | relative_url }}" alt="Đồ thị Bài tập 7">
</figure>

**8.** *(Đề thi thử THPT chuyên Lê Hồng Phong, Nam Định, lần 1, 2020)* Cho $y = f(x)$ có đồ thị như hình vẽ. Có bao nhiêu giá trị nguyên không âm của $m$ để phương trình $f\!\left(\sqrt{f(\sin 2x) + 2}\right) = f\!\left(\dfrac{m}{2}\right)$ có nghiệm thuộc $\left(-\dfrac{\pi}{4}; \dfrac{\pi}{4}\right]$?
**A.** $4$ &emsp; **B.** $2$ &emsp; **C.** $3$ &emsp; **D.** $1$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/538/figures/fig-04-bt8.svg' | relative_url }}" alt="Đồ thị Bài tập 8">
</figure>

**9.** Cho $y = f(x)$ liên tục trên $\mathbb{R}$ có đồ thị như hình vẽ. Có bao nhiêu giá trị nguyên của $m$ để phương trình $f\!\left(\sqrt{2f(\cos x)}\right) = m$ có nghiệm thuộc $\left[\dfrac{\pi}{2}; \pi\right)$?
**A.** $5$ &emsp; **B.** $3$ &emsp; **C.** $2$ &emsp; **D.** $4$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/538/figures/fig-04-bt9.svg' | relative_url }}" alt="Đồ thị Bài tập 9">
</figure>

**10.** Cho $y = f(x)$ liên tục trên $\mathbb{R}$ có đồ thị như hình vẽ. Có bao nhiêu giá trị nguyên của $m$ để phương trình $f(6\sin x + 8\cos x) = f(m(m + 1))$ có nghiệm thực?
**A.** $5$ &emsp; **B.** $6$ &emsp; **C.** $2$ &emsp; **D.** $4$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/538/figures/fig-04-bt10.svg' | relative_url }}" alt="Đồ thị Bài tập 10">
</figure>

**11.** Cho $y = f(x)$ liên tục trên $\mathbb{R}$ có đồ thị như hình vẽ. Gọi $S$ là tập các giá trị nguyên của $m$ để phương trình $f(\sin x) = 3\sin x + m$ có nghiệm thuộc $(0; \pi)$. Tổng các phần tử của $S$ bằng:
**A.** $-5$ &emsp; **B.** $-8$ &emsp; **C.** $-10$ &emsp; **D.** $-6$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/538/figures/fig-04-bt11.svg' | relative_url }}" alt="Đồ thị Bài tập 11">
</figure>

**12.** Cho hàm bậc ba $y = f(x)$ có bảng biến thiên:

| $x$ | $-\infty$ | | $-1$ | | $1$ | | $+\infty$ |
|---|---|---|---|---|---|---|---|
| $y'$ | | $+$ | $0$ | $-$ | $0$ | $+$ | |
| $y$ | $-\infty$ | $\nearrow$ | $2$ | $\searrow$ | $-2$ | $\nearrow$ | $+\infty$ |

Phương trình $f^2(\sin x + \cos x) + 1 + \sin 2x = 2\sqrt{2}\sin\!\left(x + \dfrac{\pi}{4}\right)f(\sin x + \cos x)$ có bao nhiêu nghiệm thuộc $\left[-\dfrac{5\pi}{4}; \dfrac{5\pi}{4}\right]$?
**A.** $1$ &emsp; **B.** $3$ &emsp; **C.** $4$ &emsp; **D.** $6$.
