---
layout: thtt_article
title: "Giải phương trình nghiệm nguyên thông qua miền giá trị"
slug: "02-giai-phuong-trinh-nghiem-nguyen-thong-qua-mien-gia-tri"
section: "Dành cho Trung học Cơ sở"
author: "Phan Tiến Dũng (GV THCS Phúc Đồng, Hương Khê, Hà Tĩnh)"
issue: 517
month: 7
year: 2020
magazine_pages: "4–5"
pages: "4–5"
lang: vi
permalink: /thtt/517/02-giai-phuong-trinh-nghiem-nguyen-thong-qua-mien-gia-tri/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/517/photos/sec-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho Trung học Cơ sở">
</figure>

Để giải phương trình nghiệm nguyên có rất nhiều phương pháp, tuy nhiên nếu biết tìm miền giá trị của các biến trong phương trình thì chúng ta sẽ giải được một số phương trình nghiệm nguyên một cách đơn giản.

**Bài toán 1.** *Giải phương trình nghiệm nguyên*
$$x^2 + xy + y^2 = 0 \quad (1).$$

**Lời giải.** Ta có: $\Delta_x = y^2 - 4y^2 = -3y^2$.

Để tồn tại $x$ thì $\Delta_x \ge 0 \Leftrightarrow -3y^2 \ge 0 \Leftrightarrow y^2 \le 0$ (vì $-3 < 0$) $\Leftrightarrow y = 0$. Với $y = 0 \Leftrightarrow x = 0$.

Vậy nghiệm nguyên của phương trình là $(x; y) = (0; 0)$.

**Bài toán 2.** *Giải phương trình nghiệm nguyên*
$$x^2 - 2xy + 3y^2 - 2 = 0 \quad (2).$$

**Lời giải.** Ta có:
$$\Delta'_x = y^2 - 3y^2 + 2 = 2 - 2y^2 = 2(1 - y^2).$$

Để tồn tại $x$ thì $\Delta'_x \ge 0 \Leftrightarrow 2(1 - y^2) \ge 0 \Leftrightarrow y^2 \le 1$.

Vì $y$ nguyên suy ra $y \in \{-1; 0; 1\}$.

- Với $y = -1$ thì $(2) \Leftrightarrow x^2 + 2x + 1 = 0 \Leftrightarrow (x + 1)^2 = 0 \Leftrightarrow x = -1$.
- Với $y = 0$ thì $(2) \Leftrightarrow x^2 - 2 = 0 \Leftrightarrow x = \sqrt{2}$ hoặc $x = -\sqrt{2}$ (không thỏa mãn).
- Với $y = 1$ thì $(2) \Leftrightarrow x^2 - 2x + 1 = 0 \Leftrightarrow x = 1$.

Vậy nghiệm nguyên của phương trình là $(x; y) \in \{(-1; -1); (1; 1)\}$.

**Bài toán 3.** *Giải phương trình nghiệm nguyên*
$$x^2 + (3 - 2y)x + 2y^2 - 3y + 2 = 0 \quad (3).$$

**Lời giải.** Ta có:
$$\Delta_x = (3 - 2y)^2 - 4(2y^2 - 3y + 2) = 9 - 12y + 4y^2 - 8y^2 + 12y - 8 = -4y^2 + 1.$$

Để tồn tại $x$ thì $\Delta_x \ge 0 \Leftrightarrow -4y^2 + 1 \ge 0 \Leftrightarrow 4y^2 \le 1 \Leftrightarrow y^2 \le \frac{1}{4} \Leftrightarrow y^2 = 0 \Leftrightarrow y = 0$.

Với $y = 0$ thì $(3) \Leftrightarrow x^2 + 3x + 2 = 0 \Leftrightarrow x = -1$ hoặc $x = -2$.

Vậy nghiệm nguyên của phương trình là $(x; y) \in \{(-1; 0); (-2; 0)\}$.

**Bài toán 4.** *Giải phương trình nghiệm nguyên*
$$x^2 + 2y^2 + 2xy + y - 2 = 0 \quad (4).$$

**Lời giải.** Ta có:
$$x^2 + 2y^2 + 2xy + y - 2 = 0 \Leftrightarrow x^2 + 2xy + 2y^2 + y - 2 = 0.$$
$$\Delta'_x = y^2 - (2y^2 + y - 2) = y^2 - 2y^2 - y + 2 = -y^2 - y + 2.$$

Để tồn tại $x$ thì $\Delta'_x \ge 0 \Leftrightarrow -y^2 - y + 2 \ge 0$:
$$\Leftrightarrow \frac{9}{4} - \left(y^2 + y + \frac{1}{4}\right) \ge 0 \Leftrightarrow \left(y + \frac{1}{2}\right)^2 \le \frac{9}{4} \Leftrightarrow -\frac{3}{2} \le y + \frac{1}{2} \le \frac{3}{2} \Leftrightarrow -2 \le y \le 1 \Rightarrow y \in \{-2; -1; 0; 1\}.$$

- Với $y = -2$ thì $(4) \Leftrightarrow x^2 - 4x + 4 = 0 \Leftrightarrow (x - 2)^2 = 0 \Leftrightarrow x = 2$.
- Với $y = -1$ thì $(4) \Leftrightarrow x^2 - 2x - 1 = 0 \Leftrightarrow (x - 1)^2 = 2 \Leftrightarrow \left[\begin{aligned} x - 1 &= \sqrt{2} \\ x - 1 &= -\sqrt{2} \end{aligned}\right. \Leftrightarrow \left[\begin{aligned} x &= 1 + \sqrt{2} \\ x &= 1 - \sqrt{2} \end{aligned}\right.$ (không thỏa mãn).
- Với $y = 0$ thì $(4) \Leftrightarrow x^2 - 2 = 0 \Leftrightarrow x = \sqrt{2}$ hoặc $x = -\sqrt{2}$ (không thỏa mãn).
- Với $y = 1$ thì $(4) \Leftrightarrow x^2 + 2x + 1 = 0 \Leftrightarrow (x + 1)^2 = 0 \Leftrightarrow x = -1$.

Vậy nghiệm nguyên của phương trình (4) là $(x; y) \in \{(2; -2); (-1; 1)\}$.

**Bài toán 5.** *Giải phương trình nghiệm nguyên*
$$x^2 + 2y^2 + 3xy - x - y + 2 = 0 \quad (5).$$

**Lời giải.** Ta có:
$$x^2 + 2y^2 + 3xy - x - y + 2 = 0 \Leftrightarrow x^2 + x(3y - 1) + 2y^2 - y + 2 = 0.$$
$$\Delta_x = (3y - 1)^2 - 4(2y^2 - y + 2) = 9y^2 - 6y + 1 - 8y^2 + 4y - 8 = y^2 - 2y - 7.$$

Để tồn tại $x$ nguyên thì $\Delta_x \ge 0$ và $\Delta_x$ là số chính phương.

Đặt $\Delta_x = y^2 - 2y - 7 = k^2 \Leftrightarrow (y - 1)^2 = k^2 + 8 \Leftrightarrow (y + k - 1)(y - k - 1) = 8$ (với $k \in \mathbb{N}$).

Ta thấy $y + k - 1 \ge y - k - 1$ nên ta có các trường hợp sau:

- **TH1:** $\begin{cases} y + k - 1 = 8 \\ y - k - 1 = 1 \end{cases} \Rightarrow 2y = 11 \Rightarrow y = \frac{11}{2}$: loại.
- **TH2:** $\begin{cases} y + k - 1 = 4 \\ y - k - 1 = 2 \end{cases} \Rightarrow 2y = 8 \Rightarrow y = 4$, ta có $(5) \Leftrightarrow x^2 + 11x + 30 = 0 \Leftrightarrow x = -5$ hoặc $x = -6$.
- **TH3:** $\begin{cases} y + k - 1 = -1 \\ y - k - 1 = -8 \end{cases} \Rightarrow 2y = -7 \Rightarrow y = \frac{-7}{2}$: loại.
- **TH4:** $\begin{cases} y + k - 1 = -2 \\ y - k - 1 = -4 \end{cases} \Rightarrow 2y = -4 \Rightarrow y = -2$, ta có $(5) \Leftrightarrow x^2 - 7x + 12 = 0 \Leftrightarrow x = 3$ hoặc $x = 4$.

Vậy nghiệm nguyên của phương trình là $(x; y) \in \{(-5; 4); (-6; 4); (3; -2); (4; -2)\}$.

**Bài toán 6.** *Giải phương trình nghiệm nguyên*
$$y = \frac{x^2 - x + 1}{x^2 + x + 1} \quad (6).$$

**Lời giải.** Vì $x^2 + x + 1 \neq 0$ với mọi $x$, nên phương trình (6) tương đương với phương trình:
$$y(x^2 + x + 1) = x^2 - x + 1 \Leftrightarrow (y - 1)x^2 + (y + 1)x + y - 1 = 0 \quad (6.1).$$

- Với $y = 1$ thì $(6.1) \Leftrightarrow x = 0$.
- Với $y \neq 1$ thì $(6.1)$ là phương trình bậc 2 có:
$$\Delta_x = (y + 1)^2 - 4(y - 1)^2 = -3y^2 + 10y - 3.$$

Để tồn tại $x$ nguyên thì
$$\Delta_x \ge 0 \Leftrightarrow \begin{cases} \frac{1}{3} \le y \le 3 \\ y \neq 1 \end{cases} \Rightarrow y \in \{2; 3\}.$$

- Với $y = 2$ thì $(6.1)$ trở thành:
$$x^2 + 3x + 1 = 0 \Leftrightarrow \left[\begin{aligned} x &= \frac{-3 - \sqrt{5}}{2} \\ x &= \frac{-3 + \sqrt{5}}{2} \end{aligned}\right. \text{ : loại.}$$
- Với $y = 3$ thì $(6.1)$ trở thành:
$$x^2 + 2x + 1 = 0 \Leftrightarrow x = -1.$$

Vậy nghiệm nguyên của phương trình là $(x; y) \in \{(0; 1); (-1; 3)\}$.

### Bài tập áp dụng

**Bài 1.** Giải phương trình nghiệm nguyên $x^2 - 3xy + 3y^2 = 3y$.

**Bài 2.** Giải phương trình nghiệm nguyên $x^2 - xy + 3y^2 = x + y$.

**Bài 3.** Giải phương trình nghiệm nguyên $x^2 - xy - y^2 + 2x - y = 0$.

**Bài 4.** Giải phương trình nghiệm nguyên $y = \frac{x^2 + 1}{x^2 - x + 1}$.
