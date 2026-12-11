---
layout: thtt_article
title: "Bài toán về giá trị lớn nhất, giá trị nhỏ nhất của hàm số chứa dấu giá trị tuyệt đối (Kỳ 1)"
slug: "05-bai-toan-gtln-gtnn-ham-so-chua-dau-gia-tri-tuyet-doi"
section: "Diễn đàn dạy học toán"
author: "Lê Tài Thắng (GV THPT Yên Phong 1, Bắc Ninh)"
issue: 569
month: 11
year: 2024
magazine_pages: "14–17"
lang: vi
permalink: /thtt/569/05-bai-toan-gtln-gtnn-ham-so-chua-dau-gia-tri-tuyet-doi/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/569/photos/sec-diendan.webp' | relative_url }}" alt="Chuyên mục Diễn đàn dạy học toán">
</figure>

*(Theo chương trình và SGK mới — Kỳ 1)*

Chủ đề tìm giá trị lớn nhất (GTLN) và giá trị nhỏ nhất (GTNN) của hàm số chứa dấu giá trị tuyệt đối có tham số là dạng toán quan trọng trong Giải tích 12 (Chương trình Toán 2018) và thường gặp ở các câu vận dụng cao. Kỳ 1 của bài viết hệ thống lý thuyết nền tảng và Dạng 1.

### I. Kiến thức nền tảng

**1. Định nghĩa và sự tồn tại cực trị trên đoạn.**
Với hàm số $y = f(x)$ xác định trên $D$:
- $M = \max\limits_{D} f(x)$ nếu $f(x) \le M$ ($\forall x \in D$) và tồn tại $x_0 \in D$ thỏa $f(x_0) = M$.
- $m = \min\limits_{D} f(x)$ nếu $f(x) \ge m$ ($\forall x \in D$) và tồn tại $x_0 \in D$ thỏa $f(x_0) = m$.
- Mọi hàm số liên tục trên đoạn $[a; b]$ đều đạt GTLN và GTNN trên đoạn đó.

Để tìm cực trị của hàm liên tục $f(x)$ trên $[a; b]$, ta tính $f'(x)$, tìm các điểm $x_i \in (a; b)$ làm triệt tiêu hoặc không xác định $f'(x)$, rồi so sánh các giá trị $f(a), f(x_i), f(b)$. Đặc biệt, nếu $f(x)$ đồng biến trên $[a; b]$ thì $\max_{[a;b]} f = f(b)$, $\min_{[a;b]} f = f(a)$; nếu nghịch biến thì ngược lại.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/569/figures/fig-05-monotone.svg' | relative_url }}" alt="Minh họa GTLN và GTNN của hàm đơn điệu trên đoạn [a; b]">
  <figcaption>Cực trị của hàm đồng biến và nghịch biến trên $[a; b]$</figcaption>
</figure>

**2. Quy tắc tìm GTLN, GTNN của $y = |f(x)|$ trên $[a; b]$.**
Gọi $M = \max\limits_{[a;b]} f(x)$ và $m = \min\limits_{[a;b]} f(x)$. Xét vị trí đồ thị so với trục $Ox$:
- **TH1 ($Mm \le 0$):** $\min\limits_{[a;b]} y = 0$, $\max\limits_{[a;b]} y = \max\{M; -m\}$.
- **TH2 ($m > 0$):** $\min\limits_{[a;b]} y = m$, $\max\limits_{[a;b]} y = M$.
- **TH3 ($M < 0$):** $\min\limits_{[a;b]} y = -M$, $\max\limits_{[a;b]} y = -m$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/569/figures/fig-05-abs-cases.svg' | relative_url }}" alt="Ba trường hợp tìm GTLN và GTNN của hàm số y = |f(x)|">
  <figcaption>Ba trường hợp xác định cực trị của $y = |f(x)|$ theo dấu của $M, m$</figcaption>
</figure>

Tóm gọn:
$$\max\limits_{[a;b]} |f(x)| = \max\{|M|;\; |m|\}, \qquad \min\limits_{[a;b]} |f(x)| = \begin{cases} \min\{|M|;\; |m|\} & \text{khi } Mm > 0, \\ 0 & \text{khi } Mm \le 0. \end{cases}$$

**3. Các công thức đại số bổ trợ.** Với mọi $a, b \in \mathbb{R}$:
$$\max\{|a|; |b|\} = \frac{|a + b| + |a - b|}{2} \quad \text{(I)}, \qquad \min\{|a|; |b|\} = \frac{\big||a + b| - |a - b|\big|}{2} \quad \text{(II)}.$$
*Chứng minh (I):* Không mất tổng quát giả sử $|a| \ge |b|$, suy ra $(a + b)(a - b) = a^2 - b^2 \ge 0$, nên
$$(|a + b| + |a - b|)^2 = (a + b)^2 + (a - b)^2 + 2(a^2 - b^2) = 4a^2 \Rightarrow \frac{|a + b| + |a - b|}{2} = |a| = \max\{|a|; |b|\}.$$
Công thức (II) chứng minh tương tự. Ngoài ra, luôn có $|a| + |b| \ge |a + b|$ (dấu bằng khi $ab \ge 0$).

---

### II. Dạng 1: Bài toán cực trị của hàm số $y = |f(x)|$

**Câu 1.** Cho $S$ là tập tất cả các giá trị thực của $m$ sao cho $\max\limits_{[0;3]} |x^3 - 3x + m| = 16$. Tính tổng các phần tử của $S$.
- **A.** $-16$ &emsp; **B.** $16$ &emsp; **C.** $-12$ &emsp; **D.** $-2$

*Cách 1 (Cô lập tham số theo định nghĩa).*
Điều kiện $|x^3 - 3x + m| \le 16,\; \forall x \in [0; 3]$ tương đương với
$$\max\limits_{[0;3]} (-x^3 + 3x - 16) \le m \le \min\limits_{[0;3]} (-x^3 + 3x + 16).$$
Phân tích $-x^3 + 3x + 16 = (-x^2 - 3x - 6)(x - 3) - 2 \ge -2$ và $-x^3 + 3x - 16 = -(x - 1)^2(x + 2) - 14 \le -14$ trên $[0; 3]$, suy ra $-14 \le m \le -2$. Để dấu bằng đạt được tại ít nhất một điểm thuộc $[0; 3]$ thì $m \in \{-14; -2\}$. Tổng bằng $-16$. **Đáp án: A.**

*Cách 2 (Dùng công thức (I)).*
Đặt $g(x) = x^3 - 3x + m$ trên $[0; 3]$. Ta có $g'(x) = 3x^2 - 3 = 0 \Rightarrow x = 1 \in [0; 3]$.
So sánh $g(0) = m$, $g(1) = m - 2$, $g(3) = m + 18$ cho $M = m + 18$ và $m_{\min} = m - 2$. Khi đó:
$$\max\limits_{[0;3]} |g(x)| = \frac{|(m - 2) + (m + 18)| + |(m + 18) - (m - 2)|}{2} = \frac{|2m + 16| + 20}{2} = 16 \Leftrightarrow |m + 8| = 6,$$
thu được $m = -2$ hoặc $m = -14$.

---

**Câu 2.** Có bao nhiêu số nguyên $m$ để $\max\limits_{[0;1]} \big|x^3 - x^2 + (m^2 + 1)x + 2m - 4\big| \le 32$?
- **A.** $12$ &emsp; **B.** $13$ &emsp; **C.** $14$ &emsp; **D.** $15$

*Giải.* Đặt $f(x) = x^3 - x^2 + (m^2 + 1)x + 2m - 4$. Vì $f'(x) = 3x^2 - 2x + m^2 + 1 > 0$ trên $[0; 1]$ nên $f$ đồng biến, suy ra $f(0) = 2m - 4 \le f(x) \le m^2 + 2m - 3 = f(1)$.
Áp dụng nhận xét $\max\{|u|; |v|\} \le 32 \Leftrightarrow -32 \le u, v \le 32$:
$$\begin{cases} -32 \le 2m - 4 \le 32 \\ -32 \le m^2 + 2m - 3 \le 32 \end{cases} \Leftrightarrow \begin{cases} -14 \le m \le 18 \\ m^2 + 2m - 35 \le 0 \\ m^2 + 2m + 29 \ge 0 \end{cases} \Leftrightarrow -7 \le m \le 5.$$
Có $5 - (-7) + 1 = 13$ giá trị nguyên. **Đáp án: B.**

---

**Câu 3.** Có bao nhiêu số nguyên $m$ để hàm $f(x) = |x^3 - 3x^2 + m|$ thỏa $\min\limits_{[1;3]} f(x) \le 3$?
- **A.** $4$ &emsp; **B.** $10$ &emsp; **C.** $6$ &emsp; **D.** $11$

*Giải.* Xét $g(x) = x^3 - 3x^2 + m$ trên $[1; 3]$. Có $g'(x) = 3x^2 - 6x = 0 \Rightarrow x = 2 \in [1; 3]$.
Các giá trị $g(1) = m - 2$, $g(2) = m - 4$, $g(3) = m$ cho $\max_{[1;3]} g = m$ và $\min_{[1;3]} g = m - 4$.
- Khi $m(m - 4) \le 0 \Leftrightarrow 0 \le m \le 4$: $\min_{[1;3]} f = 0 \le 3$, nhận $m \in \{0, 1, 2, 3, 4\}$ ($5$ giá trị).
- Khi $m(m - 4) > 0$: theo công thức (II),
  $$\min\limits_{[1;3]} f(x) = \frac{\big||2m - 4| - 4\big|}{2} = \big||m - 2| - 2\big| \le 3 \Leftrightarrow |m - 2| \le 5 \Leftrightarrow -3 \le m \le 7.$$
  Kết hợp $m < 0$ hoặc $m > 4$ được $m \in \{-3, -2, -1, 5, 6, 7\}$ ($6$ giá trị).

Tổng cộng có $11$ giá trị nguyên. **Đáp án: D.**

---

**Câu 4.** Cho $f(x) = x^2 - 2x - 1$. Có bao nhiêu số nguyên $m$ sao cho $\max\limits_{[-1;3]} \big|f^2(x) - 2f(x) + m\big| = 8$?
- **A.** $5$ &emsp; **B.** $4$ &emsp; **C.** $3$ &emsp; **D.** $2$

*Giải.* Đặt $t = f(x) = x^2 - 2x - 1$ ($t' = 2x - 2 = 0 \Leftrightarrow x = 1$) và $h(t) = t^2 - 2t + m$ ($h'(t) = 2t - 2 = 0 \Leftrightarrow t = 1$).

Bảng biến thiên của $t = f(x)$ trên $[-1; 3]$:

| $x$ | $-1$ | | $1$ | | $3$ |
| :---: | :---: | :---: | :---: | :---: | :---: |
| $t'$ | | $-$ | $0$ | $+$ | |
| $t$ | $2$ | $\searrow$ | $-2$ | $\nearrow$ | $2$ |

Với $t \in [-2; 2]$, bảng biến thiên của $h(t)$:

| $t$ | $-2$ | | $1$ | | $2$ |
| :---: | :---: | :---: | :---: | :---: | :---: |
| $h'(t)$ | | $-$ | $0$ | $+$ | |
| $h(t)$ | $m + 8$ | $\searrow$ | $m - 1$ | $\nearrow$ | $m$ |

Do đó $m - 1 \le h(t) \le m + 8$, suy ra:
$$\max\limits_{[-1;3]} g(x) = \max\{|m - 1|;\; |m + 8|\} = \frac{|2m + 7| + 9}{2} = 8 \Leftrightarrow |2m + 7| = 7 \Leftrightarrow m \in \{0; -7\}.$$
Có $2$ giá trị nguyên thỏa mãn. **Đáp án: D.** *(Phương pháp ghép trục cũng cho kết quả tương tự rất nhanh.)*

*(Kỳ sau đăng tiếp)*
