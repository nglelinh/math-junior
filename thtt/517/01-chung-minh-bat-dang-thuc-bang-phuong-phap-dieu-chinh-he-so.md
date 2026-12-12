---
layout: thtt_article
title: "Chứng minh bất đẳng thức bằng phương pháp điều chỉnh hệ số"
slug: "01-chung-minh-bat-dang-thuc-bang-phuong-phap-dieu-chinh-he-so"
section: "Dành cho Trung học Cơ sở"
author: "Bùi Văn Ngọc (GV THPT chuyên Chu Văn An, Lạng Sơn)"
issue: 517
month: 7
year: 2020
magazine_pages: "1–3"
pages: "1–3"
lang: vi
permalink: /thtt/517/01-chung-minh-bat-dang-thuc-bang-phuong-phap-dieu-chinh-he-so/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/517/photos/sec-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho Trung học Cơ sở">
</figure>

Trong chứng minh bất đẳng thức (BĐT), ta thường gặp trường hợp ở đó các biến có vai trò như nhau hoặc BĐT không thay đổi nếu ta hoán vị vòng quanh các biến và đẳng thức xảy ra khi các biến bằng nhau. Bài viết này giới thiệu một phương pháp khá hiệu quả để chứng minh các BĐT loại đó thông qua một số bài toán sau.

**Bài 1.** *Cho $a, b, c, d$ là các số dương thỏa mãn $a + b + c + d = 4$. Chứng minh rằng:*
$$\frac{1}{a^2 + 1} + \frac{1}{b^2 + 1} + \frac{1}{c^2 + 1} + \frac{1}{d^2 + 1} \ge 2 \quad (1).$$

**Phân tích.** Dấu "$=$" xảy ra ở (1) khi $a = b = c = d = 1$. Ta sẽ tìm $2$ số $m, n$ sao cho:
$$\frac{1}{x^2 + 1} \ge mx + n \quad \text{với } x > 0. \quad (2)$$

Dự đoán dấu "$=$" xảy ra khi $x = 1$, cho nên $m + n = \frac{1}{2} \Leftrightarrow n = \frac{1}{2} - m$. Khi đó:
$$\begin{aligned}
(2) &\Leftrightarrow 1 \ge \left(mx + \frac{1}{2} - m\right)(x^2 + 1) \\
&\Leftrightarrow 2mx^3 + (1 - 2m)x^2 + 2mx - 2m - 1 \le 0 \\
&\Leftrightarrow (x - 1)\left[2mx^2 + x + 2m + 1\right] \le 0. \quad (3)
\end{aligned}$$

Để bất đẳng thức (3) đúng với $x > 0$ thì (3) phải có dạng $(x - 1)^2(\alpha x + \beta) \le 0$, tức là $2mx^2 + x + 2m + 1$ cần có thêm $1$ nghiệm nữa là $1 \Rightarrow 2m + 1 + 2m + 1 = 0 \Rightarrow m = -\frac{1}{2},\; n = 1$.

**Lời giải.** Ta chứng minh:
$$\frac{1}{x^2 + 1} \ge -\frac{1}{2}x + 1,\quad \forall x > 0. \quad (4)$$

Thật vậy:
$$\begin{aligned}
(4) &\Leftrightarrow 1 \ge \left(-\frac{1}{2}x + 1\right)(x^2 + 1) \\
&\Leftrightarrow 2 \ge (-x + 2)(x^2 + 1) \\
&\Leftrightarrow x^3 - 2x^2 + x \ge 0 \\
&\Leftrightarrow (x - 1)^2 x \ge 0 \quad (\text{luôn đúng } \forall x > 0).
\end{aligned}$$

Dấu "$=$" xảy ra khi $x = 1$.

Áp dụng bất đẳng thức (4) ta có:
$$\frac{1}{a^2 + 1} \ge -\frac{1}{2}a + 1;\quad \frac{1}{b^2 + 1} \ge -\frac{1}{2}b + 1;\quad \frac{1}{c^2 + 1} \ge -\frac{1}{2}c + 1;\quad \frac{1}{d^2 + 1} \ge -\frac{1}{2}d + 1.$$

Cộng các bất đẳng thức trên ta được:
$$\frac{1}{a^2 + 1} + \frac{1}{b^2 + 1} + \frac{1}{c^2 + 1} + \frac{1}{d^2 + 1} \ge -\frac{1}{2}(a + b + c + d) + 4 = 2.$$

Dấu "$=$" xảy ra khi $a = b = c = d = 1$.

**Bài 2.** *Cho $a, b, c > \frac{1}{3}$ và $a + b + c = 3$. Chứng minh rằng:*
$$\frac{1}{3a^2 - 3a + 1} + \frac{1}{3b^2 - 3b + 1} + \frac{1}{3c^2 - 3c + 1} \ge 3 \quad (1).$$

**Phân tích.** Dấu "$=$" xảy ra ở (1) khi $a = b = c = 1$. Ta sẽ tìm $2$ số $m, n$ sao cho:
$$\frac{1}{3x^2 - 3x + 1} \ge mx + n \quad \text{với } x > \frac{1}{3}. \quad (2)$$

Dự đoán dấu "$=$" xảy ra khi $x = 1$. Cho nên $m + n = 1 \Leftrightarrow n = 1 - m$. Khi đó:
$$\begin{aligned}
(2) &\Leftrightarrow 1 \ge (mx + 1 - m)(3x^2 - 3x + 1) \\
&\Leftrightarrow 3mx^3 - (6m - 3)x^2 + (4m - 3)x - m \le 0 \\
&\Leftrightarrow (x - 1)\left[3mx^2 + (3 - 3m)x + m\right] \le 0. \quad (3)
\end{aligned}$$

Để bất đẳng thức (3) đúng với $x > \frac{1}{3}$ thì (3) phải có dạng $(x - 1)^2(\alpha x + \beta) \le 0$, tức là $3mx^2 + (3 - 3m)x + m$ cần có thêm $1$ nghiệm nữa là $1 \Rightarrow 3m + 3 - 3m + m = 0 \Rightarrow m = -3,\; n = 4$.

**Lời giải.** Ta chứng minh:
$$\frac{1}{3x^2 - 3x + 1} \ge -3x + 4,\quad \forall x > \frac{1}{3}. \quad (4)$$

Thật vậy:
$$\begin{aligned}
(4) &\Leftrightarrow 1 \ge (-3x + 4)(3x^2 - 3x + 1) \\
&\Leftrightarrow -9x^3 + 21x^2 - 15x + 3 \le 0 \\
&\Leftrightarrow 3x^3 - 7x^2 + 5x - 1 \ge 0 \\
&\Leftrightarrow (x - 1)(3x^2 - 4x + 1) \ge 0 \\
&\Leftrightarrow (x - 1)^2(3x - 1) \ge 0 \quad \left(\text{luôn đúng } \forall x > \frac{1}{3}\right).
\end{aligned}$$

Dấu "$=$" xảy ra khi $x = 1$.

Áp dụng bất đẳng thức (4) ta có:
$$\frac{1}{3a^2 - 3a + 1} \ge -3a + 4;\quad \frac{1}{3b^2 - 3b + 1} \ge -3b + 4;\quad \frac{1}{3c^2 - 3c + 1} \ge -3c + 4.$$

Cộng các bất đẳng thức trên ta được:
$$\frac{1}{3a^2 - 3a + 1} + \frac{1}{3b^2 - 3b + 1} + \frac{1}{3c^2 - 3c + 1} \ge -3(a + b + c) + 12 = 3.$$

Dấu "$=$" xảy ra khi $a = b = c = 1$.

**Bài 3.** *Cho $a, b, c > 0$ và $a + b + c = 6$. Chứng minh rằng:*
$$\frac{1}{a^2 - a + 1} + \frac{1}{b^2 - b + 1} + \frac{1}{c^2 - c + 1} \ge 1 \quad (1).$$

**Phân tích.** Dấu "$=$" xảy ra ở (1) khi $a = b = c = 2$. Ta sẽ tìm $2$ số $m, n$ sao cho:
$$\frac{1}{x^2 - x + 1} \ge mx + n \quad \text{với } x > 0. \quad (2)$$

Dự đoán dấu "$=$" xảy ra khi $x = 2$. Cho nên $2m + n = \frac{1}{3} \Leftrightarrow n = \frac{1}{3} - 2m$. Khi đó:
$$\begin{aligned}
(2) &\Leftrightarrow 3 \ge (3mx + 1 - 6m)(x^2 - x + 1) \\
&\Leftrightarrow 3mx^3 + (1 - 9m)x^2 + (9m - 1)x - 6m - 2 \le 0 \\
&\Leftrightarrow (x - 2)\left[3mx^2 + (1 - 3m)x + 1 + 3m\right] \le 0. \quad (3)
\end{aligned}$$

Để bất đẳng thức (3) đúng với $x > 0$ thì (3) phải có dạng $(x - 2)^2(\alpha x + \beta) \le 0$, tức là $3mx^2 + (1 - 3m)x + 1 + 3m$ cần có thêm $1$ nghiệm nữa là $2 \Rightarrow 12m + 2 - 6m + 1 + 3m = 0 \Rightarrow m = -\frac{1}{3},\; n = 1$.

**Lời giải.** Ta chứng minh:
$$\frac{1}{x^2 - x + 1} \ge -\frac{1}{3}x + 1,\quad \forall x > 0. \quad (4)$$

Thật vậy:
$$\begin{aligned}
(4) &\Leftrightarrow 3 \ge (-x + 3)(x^2 - x + 1) \\
&\Leftrightarrow x^3 - 4x^2 + 4x \ge 0 \\
&\Leftrightarrow (x - 2)^2 x \ge 0 \quad (\text{luôn đúng } \forall x > 0).
\end{aligned}$$

Dấu "$=$" xảy ra khi $x = 2$.

Áp dụng bất đẳng thức (4) ta có:
$$\frac{1}{a^2 - a + 1} \ge -\frac{1}{3}a + 1;\quad \frac{1}{b^2 - b + 1} \ge -\frac{1}{3}b + 1;\quad \frac{1}{c^2 - c + 1} \ge -\frac{1}{3}c + 1.$$

Cộng các bất đẳng thức trên ta được:
$$\frac{1}{a^2 - a + 1} + \frac{1}{b^2 - b + 1} + \frac{1}{c^2 - c + 1} \ge -\frac{1}{3}(a + b + c) + 3 = 1.$$

Dấu "$=$" xảy ra khi $a = b = c = 2$.

**Bài 4.** *Cho $a, b, c > 2$ và $a + b + c = 9$. Chứng minh rằng:*
$$\frac{1}{a^2 - 4a + 5} + \frac{1}{b^2 - 4b + 5} + \frac{1}{c^2 - 4c + 5} \ge \frac{3}{2} \quad (1).$$

**Phân tích.** Dấu "$=$" xảy ra ở (1) khi $a = b = c = 3$. Ta sẽ tìm $2$ số $m, n$ sao cho:
$$\frac{1}{x^2 - 4x + 5} \ge mx + n \quad \text{với } x > 2. \quad (2)$$

Dự đoán dấu "$=$" xảy ra khi $x = 3$. Cho nên $3m + n = \frac{1}{2} \Leftrightarrow n = \frac{1}{2} - 3m$. Khi đó:
$$\begin{aligned}
(2) &\Leftrightarrow 1 \ge \left(mx + \frac{1}{2} - 3m\right)(x^2 - 4x + 5) \\
&\Leftrightarrow 2 \ge (2mx + 1 - 6m)(x^2 - 4x + 5) \\
&\Leftrightarrow 2mx^3 + (1 - 14m)x^2 + (34m - 4)x - 30m + 3 \le 0 \\
&\Leftrightarrow (x - 3)\left[2mx^2 + (1 - 8m)x + 10m - 1\right] \le 0. \quad (3)
\end{aligned}$$

Để bất đẳng thức (3) đúng với $x > 2$ thì (3) phải có dạng $(x - 3)^2(\alpha x + \beta) \le 0$, tức là $2mx^2 + (1 - 8m)x + 10m - 1$ cần có thêm $1$ nghiệm nữa là $3 \Rightarrow 18m + 3 - 24m + 10m - 1 = 0 \Rightarrow m = -\frac{1}{2},\; n = 2$.

**Lời giải.** Ta chứng minh:
$$\frac{1}{x^2 - 4x + 5} \ge -\frac{1}{2}x + 2,\quad \forall x > 2. \quad (4)$$

Thật vậy:
$$\begin{aligned}
(4) &\Leftrightarrow 2 \ge (4 - x)(x^2 - 4x + 5) \\
&\Leftrightarrow x^3 - 8x^2 + 21x - 18 \ge 0 \\
&\Leftrightarrow (x - 3)(x^2 - 5x + 6) \ge 0 \\
&\Leftrightarrow (x - 3)^2(x - 2) \ge 0 \quad (\text{luôn đúng } \forall x > 2).
\end{aligned}$$

Dấu "$=$" xảy ra khi $x = 3$.

Áp dụng bất đẳng thức (4) ta có:
$$\frac{1}{a^2 - 4a + 5} \ge -\frac{1}{2}a + 2;\quad \frac{1}{b^2 - 4b + 5} \ge -\frac{1}{2}b + 2;\quad \frac{1}{c^2 - 4c + 5} \ge -\frac{1}{2}c + 2.$$

Cộng các bất đẳng thức trên ta được:
$$\frac{1}{a^2 - 4a + 5} + \frac{1}{b^2 - 4b + 5} + \frac{1}{c^2 - 4c + 5} \ge -\frac{1}{2}(a + b + c) + 6 = \frac{3}{2}.$$

Dấu "$=$" xảy ra khi $a = b = c = 3$. *(Bản in gốc ghi nhầm $a = b = c = 2$).*

**Bài 5.** *Cho $a, b, c > 1$ và $a + b + c = 6$. Chứng minh rằng:*
$$\frac{a}{a^2 - a + 1} + \frac{b}{b^2 - b + 1} + \frac{c}{c^2 - c + 1} \ge 2 \quad (1).$$

**Phân tích.** Dấu "$=$" xảy ra ở (1) khi $a = b = c = 2$. Ta sẽ tìm $2$ số $m, n$ sao cho:
$$\frac{x}{x^2 - x + 1} \ge mx + n \quad \text{với } x > 1. \quad (2)$$

Dự đoán dấu "$=$" xảy ra khi $x = 2$. Cho nên $2m + n = \frac{2}{3} \Leftrightarrow n = \frac{2}{3} - 2m$. Khi đó:
$$\begin{aligned}
(2) &\Leftrightarrow x \ge \left(mx + \frac{2}{3} - 2m\right)(x^2 - x + 1) \\
&\Leftrightarrow 3x \ge (3mx + 2 - 6m)(x^2 - x + 1) \\
&\Leftrightarrow 3mx^3 + (2 - 9m)x^2 + (9m - 5)x - 6m + 2 \le 0 \\
&\Leftrightarrow (x - 2)\left[3mx^2 + (2 - 3m)x + 3m - 1\right] \le 0.
\end{aligned}$$

Để bất đẳng thức (3) đúng với $x > 1$ thì (3) phải có dạng $(x - 2)^2(\alpha x + \beta) \le 0$, tức là $3mx^2 + (2 - 3m)x + 3m - 1$ cần có thêm $1$ nghiệm nữa là $2 \Rightarrow 12m + 4 - 6m + 3m - 1 = 0 \Rightarrow m = -\frac{1}{3},\; n = \frac{4}{3}$.

**Lời giải.** Ta chứng minh:
$$\frac{x}{x^2 - x + 1} \ge \frac{4 - x}{3},\quad \forall x > 1. \quad (4)$$

Thật vậy:
$$\begin{aligned}
(4) &\Leftrightarrow 3x \ge (4 - x)(x^2 - x + 1) \\
&\Leftrightarrow x^3 - 5x^2 + 8x - 4 \ge 0 \\
&\Leftrightarrow (x - 2)^2(x - 1) \ge 0 \quad (\text{luôn đúng } \forall x > 1).
\end{aligned}$$

Dấu "$=$" xảy ra khi $x = 2$.

Áp dụng bất đẳng thức (4) ta có:
$$\frac{a}{a^2 - a + 1} \ge -\frac{1}{3}a + \frac{4}{3};\quad \frac{b}{b^2 - b + 1} \ge -\frac{1}{3}b + \frac{4}{3};\quad \frac{c}{c^2 - c + 1} \ge -\frac{1}{3}c + \frac{4}{3}.$$

Cộng các bất đẳng thức trên ta được:
$$\frac{a}{a^2 - a + 1} + \frac{b}{b^2 - b + 1} + \frac{c}{c^2 - c + 1} \ge -\frac{1}{3}(a + b + c) + 4 = 2.$$

Dấu "$=$" xảy ra khi $a = b = c = 2$.

### Bài tập tương tự

**Bài 1.** Cho $a, b, c > \frac{4}{3}$ và $a + b + c = 6$. Chứng minh rằng:
$$\frac{a}{a^2 + 1} + \frac{b}{b^2 + 1} + \frac{c}{c^2 + 1} \ge \frac{6}{5}.$$

**Bài 2.** Cho $a, b, c > 0$ và $a + b + c = 3$. Chứng minh rằng:
$$\frac{1}{2a^2 + 1} + \frac{1}{2b^2 + 1} + \frac{1}{2c^2 + 1} \ge 1.$$

**Bài 3.** Cho $a, b, c > 0$ và $a + b + c = 3$. Chứng minh rằng:
$$\frac{1}{3a^2 + 1} + \frac{1}{3b^2 + 1} + \frac{1}{3c^2 + 1} \ge \frac{3}{4}.$$
