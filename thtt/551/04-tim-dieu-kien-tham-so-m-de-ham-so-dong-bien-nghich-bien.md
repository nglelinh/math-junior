---
layout: thtt_article
title: "Bài toán tìm điều kiện của tham số m để hàm số đồng biến (nghịch biến) trên một miền"
slug: "04-tim-dieu-kien-tham-so-m-de-ham-so-dong-bien-nghich-bien"
section: "Chuẩn bị cho kỳ thi THPT Quốc gia"
author: "Nguyễn Công Chuẩn (GV THPT chuyên Đại học Vinh, Nghệ An)"
issue: 551
month: 5
year: 2023
magazine_pages: "15–20"
pages: "15–20"
lang: vi
permalink: /thtt/551/04-tim-dieu-kien-tham-so-m-de-ham-so-dong-bien-nghich-bien/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/551/photos/sec-thpt-qg.webp' | relative_url }}" alt="Chuyên mục Chuẩn bị cho kỳ thi Trung học phổ thông Quốc gia">
</figure>

Trong đề minh họa thi tốt nghiệp THPT Quốc gia môn Toán, năm 2023 của Bộ Giáo dục và Đào tạo có câu phân loại (câu 50) đề cập đến dạng toán tìm điều kiện của $m$ để hàm số đồng biến (nghịch biến) trên một miền. Thực tiễn giảng dạy trên lớp tôi thấy các em còn lúng túng và gặp rất nhiều khó khăn khi giải dạng toán này. Để giúp các em ôn tập và chuẩn bị tốt cho kì thi sắp tới, bài viết này xin giới thiệu đến các em phương pháp để giải dạng toán này.

Trước hết, ta nhớ lại nội dung định lí sau: *"Giả sử hàm số $y = f(x)$ có đạo hàm trên $K$. Nếu $f'(x) \ge 0$ ($f'(x) \le 0$), $\forall x \in K$ và $f'(x) = 0$ chỉ xảy ra tại một số hữu hạn điểm thì hàm số đồng biến (nghịch biến) trên $K$, ở đây $K$ là khoảng hoặc đoạn hoặc nửa khoảng."*

Khi gặp dạng toán tìm điều kiện của tham số $m$ để hàm số $y = f(x, m)$ đồng biến (nghịch biến) trên $K$ ta thường làm như sau:
- Tính $y' = f'(x, m)$.
- Hàm số đã cho đồng biến (nghịch biến) trên $K$ khi $f'(x, m) \ge 0$ ($f'(x, m) \le 0$), $\forall x \in K$ (1).
- Biến đổi (1) về dạng toán tìm $m$ để bất phương trình nghiệm đúng trên $K$. Giải bài toán này ta thu được điều kiện $m$ cần tìm.

Sau đây là một số dạng hàm thường gặp.

## 1. Hàm đa thức

**Câu 1 (Đề minh họa năm 2019).** *Tập hợp tất cả các giá trị thực của tham số $m$ để hàm số $y = -x^3 - 6x^2 + (4m - 9)x + 4$ nghịch biến trên khoảng $(-\infty; -1)$ là:*
- **A.** $(-\infty; 0]$
- **B.** $\left[-\dfrac{3}{4}; +\infty\right)$
- **C.** $\left(-\infty; -\dfrac{3}{4}\right]$ *(Đáp án đúng)*
- **D.** $[0; +\infty)$.

**Lời giải.** Ta có $y' = -3x^2 - 12x + 4m - 9$. Hàm số đã cho nghịch biến trên $(-\infty; -1)$ khi:
$$y' = -3x^2 - 12x + 4m - 9 \le 0,\ \forall x \in (-\infty; -1) \Leftrightarrow 4m \le 3x^2 + 12x + 9,\ \forall x \in (-\infty; -1)$$
$$\Leftrightarrow 4m \le \min_{(-\infty; -1)}(3x^2 + 12x + 9) \Leftrightarrow 4m \le -3 \Leftrightarrow m \le -\frac{3}{4}.$$
Chọn **C**.

**Câu 2.** *Có bao nhiêu giá trị nguyên $m \in [-10; 10]$ để hàm số $y = \dfrac{1}{3}x^3 + (m - 1)x^2 + 9x - m^2$ nghịch biến trên khoảng $(-4; -1)$?*
- **A.** $6$ · **B.** $8$ · **C.** $7$ · **D.** $5$ *(Đáp án đúng)*.

**Lời giải.** Ta có $y' = x^2 + 2(m - 1)x + 9$. Hàm số nghịch biến trên $(-4; -1)$ khi:
$$x^2 + 2(m - 1)x + 9 \le 0,\ \forall x \in (-4; -1) \Leftrightarrow 2(m - 1)x \le -x^2 - 9 \Leftrightarrow 2(m - 1) \ge -x - \frac{9}{x},\ \forall x \in (-4; -1).$$
Xét hàm $f(x) = -x - \dfrac{9}{x}$ trên $(-4; -1)$, ta có $f'(x) = -1 + \dfrac{9}{x^2} = \dfrac{-x^2 + 9}{x^2} = 0 \Leftrightarrow x = -3$.
Bảng biến thiên trên $(-4; -1)$: $f(x)$ giảm từ $\dfrac{25}{4}$ (tại $x = -4$) xuống $6$ (tại $x = -3$), rồi tăng lên $10$ (tại $x = -1$).
Từ bảng biến thiên ta được $2(m - 1) \ge 10 \Leftrightarrow m \ge 6$. Kết hợp giả thiết được $m \in \{ 6; 7; 8; 9; 10 \}$. Chọn **D**.

## 2. Hàm phân thức

Đối với hàm $y = \dfrac{ax + b}{cx + d}$, ta có $y' = \dfrac{ad - bc}{(cx + d)^2}$. Để hàm số này đồng biến (nghịch biến) trên $K$ thì $y' > 0$ ($y' < 0$), $\forall x \in K$ và $y'$ phải xác định trên $K$.

**Câu 3 (Thi tốt nghiệp THPT năm 2020, mã đề 103).** *Tập hợp tất cả các giá trị thực của tham số $m$ để hàm số $y = \dfrac{x + 2}{x + m}$ đồng biến trên khoảng $(-\infty; -5)$ là:*
- **A.** $(2; 5]$ *(Đáp án đúng)* · **B.** $[2; 5)$ · **C.** $(2; +\infty)$ · **D.** $(2; 5)$.

**Lời giải.** Ta có $y' = \dfrac{m - 2}{(x + m)^2} > 0,\ \forall x \in (-\infty; -5) \Leftrightarrow \begin{cases} m - 2 > 0 \\ -m \ge -5 \end{cases} \Leftrightarrow 2 < m \le 5$. Chọn **A**.

**Câu 4.** *Có bao nhiêu giá trị nguyên $m \in [-2023; 2023]$ để hàm số $y = \dfrac{x + 5}{x + m}$ nghịch biến trên khoảng $(1; 4)$?*
- **A.** $2023$ · **B.** $2025$ · **C.** $2026$ *(Đáp án đúng)* · **D.** $2022$.

**Lời giải.** Ta có $y' = \dfrac{m - 5}{(x + m)^2} < 0,\ \forall x \in (1; 4) \Leftrightarrow \begin{cases} m - 5 < 0 \\ \left[\begin{array}{l} -m \le 1 \\ -m \ge 4 \end{array}\right. \end{cases} \Leftrightarrow \left[\begin{array}{l} -1 \le m < 5 \\ m \le -4. \end{array}\right.$
Kết hợp $m \in \mathbb{Z} \cap [-2023; 2023]$ được $m \in \{ -2023; \dots; -4 \} \cup \{ -1; 0; \dots; 4 \}$ ($2020 + 6 = 2026$ giá trị). Chọn **C**.

## 3. Hàm hợp

**Câu 5.** *Cho hàm số $y = f(x)$ có đạo hàm $f'(x) = x(x - 1)^2(x^2 + mx + 9)$ với mọi $x \in \mathbb{R}$. Có bao nhiêu số nguyên dương $m$ để hàm số $g(x) = f(3 - x)$ đồng biến trên khoảng $(3; +\infty)$?*
- **A.** $5$ · **B.** $6$ *(Đáp án đúng)* · **C.** $7$ · **D.** $8$.

**Lời giải.** Ta có $g'(x) = -f'(3 - x) = (x - 3)(x - 2)^2\left[(x - 3)^2 - m(x - 3) + 9\right] \ge 0,\ \forall x \in (3; +\infty)$
$$\Leftrightarrow (x - 3)^2 - m(x - 3) + 9 \ge 0 \Leftrightarrow m \le x - 3 + \frac{9}{x - 3},\ \forall x \in (3; +\infty) \Leftrightarrow m \le \min_{(3; +\infty)}\left(x - 3 + \frac{9}{x - 3}\right) \Leftrightarrow m \le 6.$$
Kết hợp giả thiết được $m \in \{ 1; 2; 3; 4; 5; 6 \}$. Chọn **B**.

**Câu 6.** *Cho hàm số $y = f(x)$ có bảng biến thiên:* $f'(x) > 0$ trên $(-\infty; 0)$ và $(2; +\infty)$; $f'(x) < 0$ trên $(0; 2)$; $f(0) = 4,\ f(2) = 0$. *Có bao nhiêu số nguyên $m \le 2023$ để hàm số $g(x) = f(x^2 - 2x + m)$ đồng biến trên khoảng $(1; +\infty)$?*
- **A.** $2023$ · **B.** $2021$ *(Đáp án đúng)* · **C.** $2022$ · **D.** $2024$.

**Lời giải.** Ta có $g'(x) = (2x - 2)f'(x^2 - 2x + m) \ge 0,\ \forall x \in (1; +\infty) \Leftrightarrow f'(x^2 - 2x + m) \ge 0,\ \forall x \in (1; +\infty)$.
- TH1: $x^2 - 2x + m \ge 2,\ \forall x \in (1; +\infty) \Leftrightarrow m \ge -x^2 + 2x + 2 = 3 - (x - 1)^2 \Leftrightarrow m \ge 3$, suy ra $m \in \{ 3; 4; \dots; 2023 \}$ ($2021$ giá trị).
- TH2: $x^2 - 2x + m \le 0,\ \forall x \in (1; +\infty)$: không xảy ra vì $\lim_{x \to +\infty}(x^2 - 2x + m) = +\infty$.

Chọn **B**.

## 4. Hàm chứa dấu giá trị tuyệt đối

Khi biết đồ thị hàm số $y = f(x)$, để vẽ đồ thị $y = \lvert f(x) \rvert$ ta giữ nguyên phần nằm trên trục hoành và lấy đối xứng phần nằm dưới trục hoành qua trục hoành. Từ đó suy ra:

a) Để hàm số $y = \lvert f(x) \rvert$ đồng biến trên $(a; +\infty)$ thì:
$$\text{TH1: } \begin{cases} f'(x) \ge 0,\ \forall x \in (a; +\infty) \\ f(a) \ge 0 \end{cases} \qquad \text{TH2: } \begin{cases} f'(x) \le 0,\ \forall x \in (a; +\infty) \\ f(a) \le 0. \end{cases}$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/551/figures/fig-04-1.svg' | relative_url }}" alt="Đồ thị hàm y = |f(x)| đồng biến trên (a; +∞)">
</figure>

b) Để hàm số $y = \lvert f(x) \rvert$ đồng biến trên $(a; b)$ thì:
$$\text{TH1: } \begin{cases} f'(x) \ge 0,\ \forall x \in (a; b) \\ f(a) \ge 0 \end{cases} \qquad \text{TH2: } \begin{cases} f'(x) \le 0,\ \forall x \in (a; b) \\ f(a) \le 0. \end{cases}$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/551/figures/fig-04-2.svg' | relative_url }}" alt="Đồ thị hàm y = |f(x)| đồng biến trên (a; b)">
</figure>

c) Để hàm số $y = \lvert f(x) \rvert$ đồng biến trên $(-\infty; a)$ thì $\begin{cases} f'(x) \ge 0 \\ f(x) > 0 \end{cases}$ trên $(-\infty; a)$ hoặc $\begin{cases} f'(x) \le 0 \\ f(x) < 0 \end{cases}$ trên $(-\infty; a)$.
d) Điều kiện đồng biến trên đoạn hoặc nửa khoảng tương tự.
e) Tương tự rút ra điều kiện để $y = \lvert f(x) \rvert$ nghịch biến trên khoảng, đoạn hoặc nửa khoảng.

**Câu 7 (Đề minh họa năm 2023).** *Có bao nhiêu giá trị nguyên của tham số $a \in (-10; +\infty)$ để hàm số $y = \lvert x^3 + (a + 2)x + 9 - a^2 \rvert$ đồng biến trên khoảng $(0; 1)$?*
- **A.** $12$ · **B.** $11$ *(Đáp án đúng)* · **C.** $6$ · **D.** $5$.

**Lời giải.** Đặt $f(x) = x^3 + (a + 2)x + 9 - a^2 \Rightarrow f'(x) = 3x^2 + a + 2$.
- TH1: $\begin{cases} a \ge -3x^2 - 2,\ \forall x \in (0; 1) \\ 9 - a^2 \ge 0 \end{cases} \Leftrightarrow -2 \le a \le 3$.
- TH2: $\begin{cases} a \le -3x^2 - 2,\ \forall x \in (0; 1) \\ 9 - a^2 \le 0 \end{cases} \Leftrightarrow a \le -5$.

Kết hợp $a \in \mathbb{Z} \cap (-10; +\infty)$ suy ra $a \in \{ -9; -8; -7; -6; -5; -2; -1; 0; 1; 2; 3 \}$ ($11$ giá trị). Chọn **B**.

**Câu 8 (Thi thử lần 2 THPT chuyên ĐH Vinh 2019–2020).** *Gọi $S$ là tập hợp tất cả các giá trị nguyên của $m$ sao cho hàm số $y = \lvert -x^4 + mx^3 + 2m^2x^2 + m - 1 \rvert$ đồng biến trên khoảng $(1; +\infty)$. Tổng tất cả các phần tử của $S$ là:*
- **A.** $-1$ *(Đáp án đúng)* · **B.** $0$ · **C.** $-2$ · **D.** $2$.

**Lời giải.** Xét $f(x) = -x^4 + mx^3 + 2m^2x^2 + m - 1$, $f'(x) = -4x^3 + 3mx^2 + 4m^2x$.
- TH1: $f'(x) \ge 0,\ \forall x \in (1; +\infty)$ không xảy ra vì $\lim_{x \to +\infty} f'(x) = -\infty$.
- TH2: $\begin{cases} -4x^2 + 3mx + 4m^2 \le 0,\ \forall x \in (1; +\infty) \quad (2) \\ m^2 + m - 1 \le 0 \quad (3). \end{cases}$
Giải (3) với $m \in \mathbb{Z}$ được $m \in \{ -1; 0 \}$. Thử lại vào (2) đều thỏa mãn. Vậy tổng bằng $-1$. Chọn **A**.

**Câu 9.** *Có bao nhiêu giá trị nguyên của tham số $m \in (-5; 5)$ để hàm số $y = \lvert \sqrt{x^2 - 3} - 2x - 3m \rvert$ nghịch biến trên khoảng $(2; 3)$?*
- **A.** $2$ · **B.** $3$ *(Đáp án đúng)* · **C.** $5$ · **D.** $9$.

**Lời giải.** Xét $f(x) = \sqrt{x^2 - 3} - 2x - 3m$ trên $(2; 3)$ có $f'(x) = \dfrac{-3(x^2 - 4)}{\sqrt{x^2 - 3}(x + 2\sqrt{x^2 - 3})} < 0$, nên $f(x)$ nghịch biến trên $(2; 3)$. Để $y = \lvert f(x) \rvert$ nghịch biến trên $(2; 3)$ cần $f(3) \ge 0 \Leftrightarrow \sqrt{6} - 6 - 3m \ge 0 \Leftrightarrow m \le \dfrac{\sqrt{6} - 6}{3}$. Kết hợp $m \in (-5; 5)$ nguyên được $m \in \{ -4; -3; -2 \}$. Chọn **B**.

## 5. Hàm số cho bởi đồ thị

**Câu 10.** *Cho hàm số $y = f(x)$ liên tục trên $\mathbb{R}$. Hàm số $y = f'(x)$ có đồ thị như hình vẽ. Gọi $S$ là tập hợp các giá trị nguyên của tham số $m$ để hàm số $y = \lvert f(\ln x) + 3\ln x + m^2 - 2m \rvert$ nghịch biến trên khoảng $(1; e^2)$, biết $f(2) = -9$. Tổng các phần tử của $S$ bằng:*
- **A.** $4$ · **B.** $3$ · **C.** $5$ *(Đáp án đúng)* · **D.** $6$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/551/figures/fig-04-3.svg' | relative_url }}" alt="Đồ thị hàm số y = f'(x) trong Câu 10">
</figure>

**Lời giải.** Xét $g(x) = f(\ln x) + 3\ln x + m^2 - 2m$. Ta có $g'(x) = \dfrac{1}{x}(f'(\ln x) + 3)$.
Với $x \in (1; e^2)$ thì $\ln x \in (0; 2)$, từ đồ thị suy ra $f'(\ln x) > -3$, do đó $g'(x) > 0$, nên $g(x)$ đồng biến trên $(1; e^2)$.
Để $y = \lvert g(x) \rvert$ nghịch biến trên $(1; e^2)$ ta cần $g(e^2) \le 0 \Leftrightarrow f(2) + 6 + m^2 - 2m \le 0 \Leftrightarrow m^2 - 2m - 3 \le 0 \Leftrightarrow -1 \le m \le 3$.
Với $m \in \mathbb{Z}$ được $m \in \{ -1; 0; 1; 2; 3 \}$, tổng bằng $5$. Chọn **C**.

**Câu 11.** *Cho hàm số $y = f(x)$ liên tục trên $\mathbb{R}$. Hàm số $y = f'(x)$ có đồ thị như hình vẽ. Có bao nhiêu giá trị nguyên của tham số $m$ để hàm số $y = \lvert f(2x - 1) + x^2 - x + m^2 \rvert$ đồng biến trên khoảng $\left(\dfrac{1}{2}; \dfrac{5}{2}\right)$, biết $f(0) = -4$?*
- **A.** $5$ *(Đáp án đúng)* · **B.** $3$ · **C.** $4$ · **D.** $6$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/551/figures/fig-04-4.svg' | relative_url }}" alt="Đồ thị hàm số y = f'(t) và đường thẳng y = -t/2 trong Câu 11">
</figure>

**Lời giải.** Xét $g(x) = f(2x - 1) + x^2 - x + m^2$ có $g'(x) = 2f'(2x - 1) + 2x - 1$. Đặt $t = 2x - 1 \in (0; 4)$. Từ đồ thị ta thấy $f'(t) < -\dfrac{t}{2},\ \forall t \in (0; 4) \Leftrightarrow 2f'(t) + t < 0$, nên $g(x)$ nghịch biến trên $\left(\dfrac{1}{2}; \dfrac{5}{2}\right)$.
Do đó để $y = \lvert g(x) \rvert$ đồng biến trên $\left(\dfrac{1}{2}; \dfrac{5}{2}\right)$ cần:
$$g\left(\frac{1}{2}\right) \le 0 \Leftrightarrow f(0) + \frac{1}{4} - \frac{1}{2} + m^2 \le 0 \Leftrightarrow m^2 - \frac{17}{4} \le 0 \Leftrightarrow -\frac{\sqrt{17} }{2} \le m \le \frac{\sqrt{17} }{2}.$$
Kết hợp $m \in \mathbb{Z}$ được $m \in \{ -2; -1; 0; 1; 2 \}$. Chọn **A**.

## Một số bài tập có lời giải tương tự

- **Câu 1 (TNTHPT 2018, mã đề 101).** Có bao nhiêu giá trị nguyên của tham số $m$ để hàm số $y = \dfrac{x + 2}{x + 5m}$ đồng biến trên khoảng $(-\infty; -10)$?
  **A.** $2$ · **B.** Vô số · **C.** $1$ · **D.** $3$.
- **Câu 2 (Đề minh họa 2018).** Có bao nhiêu giá trị nguyên âm của tham số $m$ để hàm số $y = x^3 + mx - \dfrac{1}{5x^5}$ đồng biến trên khoảng $(0; +\infty)$?
  **A.** $5$ · **B.** $3$ · **C.** $0$ · **D.** $4$.
- **Câu 3.** Cho hàm số $y = f(x)$ có đạo hàm $f'(x) = x(x - 1)^2(3x^4 + mx^3 + 1)$ với mọi $x \in \mathbb{R}$. Có bao nhiêu số nguyên âm $m$ để hàm số $g(x) = f(x^2)$ đồng biến trên khoảng $(0; +\infty)$?
  **A.** $3$ · **B.** $4$ · **C.** $5$ · **D.** $6$.
- **Câu 4 (Đề minh họa 2017).** Tìm tất cả các giá trị thực của tham số $m$ sao cho hàm số $y = \dfrac{\tan x - 2}{\tan x - m}$ đồng biến trên khoảng $\left(0; \dfrac{\pi}{4}\right)$.
  **A.** $m \le 0$ hoặc $1 \le m < 2$ · **B.** $m \le 0$ · **C.** $1 \le m < 2$ · **D.** $m \ge 2$.
- **Câu 5.** Có bao nhiêu giá trị nguyên của tham số $m$ để hàm số $y = \lvert x^5 - 5x^2 + 5(m - 1)x - 8 \rvert$ nghịch biến trên khoảng $(-\infty; 1)$?
  **A.** $2$ · **B.** $0$ · **C.** $4$ · **D.** $1$.
- **Câu 6.** Có bao nhiêu giá trị nguyên của $m$ để hàm số $y = \left\lvert \dfrac{x - m}{x + m + 1} \right\rvert$ đồng biến trên khoảng $(0; +\infty)$?
  **A.** $0$ · **B.** $1$ · **C.** $2$ · **D.** $3$.
- **Câu 7.** Có bao nhiêu giá trị nguyên của $m \in [-2023; 2023]$ để hàm số $y = \lvert \sqrt{x^2 + 1} - mx - 1 \rvert$ đồng biến trên khoảng $(1; 2)$?
  **A.** $4045$ · **B.** $4048$ · **C.** $4046$ · **D.** $4047$.
- **Câu 8.** Cho hàm số $y = f(x)$ có bảng biến thiên: $f'(x) > 0$ trên $(-\infty; -3)$ và $(1; +\infty)$, $f'(x) < 0$ trên $(-3; 1)$, $f(-3) = 2,\ f(1) = -2$. Có bao nhiêu số nguyên $m \in [-10; 20]$ để hàm số $g(x) = f(x^2 + 3x - m)$ đồng biến trên khoảng $(0; 2)$?
  **A.** $18$ · **B.** $17$ · **C.** $16$ · **D.** $20$.
- **Câu 9.** Cho hàm số $y = f(x)$ liên tục trên $\mathbb{R}$. Hàm số $y = f'(x)$ có đồ thị như hình vẽ. Có bao nhiêu giá trị nguyên của tham số $m$ để hàm số $y = \lvert f(2x) - 2x^2 + m^2 \rvert$ nghịch biến trên khoảng $\left(-\dfrac{1}{2}; 0\right)$, biết $f(0) = -1$?
  **A.** $1$ · **B.** $3$ · **C.** $4$ · **D.** $2$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/551/figures/fig-04-5.svg' | relative_url }}" alt="Đồ thị hàm số y = f'(x) trong Câu 9 phần bài tập tương tự">
</figure>
