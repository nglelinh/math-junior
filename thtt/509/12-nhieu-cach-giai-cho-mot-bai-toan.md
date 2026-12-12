---
layout: thtt_article
title: "Nhiều cách giải cho một bài toán (Bài toán 30 & Bài toán 32)"
slug: 12-nhieu-cach-giai-cho-mot-bai-toan
section: "Nhiều cách giải cho một bài toán"
author: "Nguyễn Anh Vũ, Lê Mai & Phạm Duy Khánh"
issue: 509
month: "11"
year: 2019
magazine_pages: "43–45"
pages: [45, 46, 47]
lang: vi
permalink: /thtt/509/12-nhieu-cach-giai-cho-mot-bai-toan/
---

<figure class="thtt-fig">
<img src="{{ '/public/thtt/509/photos/header-nhieu-cach-giai.webp' | relative_url }}" alt="Mục Nhiều cách giải cho một bài toán">
</figure>

**BÀI TOÁN 30.** *Giải hệ phương trình*

$$\begin{cases} \sqrt{x^2 + y^2} - \sqrt{x^2 - y^2} = 3 & (1) \\ \sqrt{x + y} + \sqrt{x - y} = \sqrt{6} & (2). \end{cases}$$

**Cách 1.** ĐK: $\begin{cases} x + y \ge 0 \\ x - y \ge 0. \end{cases}$ Ta có:

$$(2) \Leftrightarrow x + \sqrt{x^2 - y^2} = 3 \Leftrightarrow \sqrt{x^2 - y^2} = 3 - x \Leftrightarrow \begin{cases} x \le 3 \\ x = \dfrac{9 + y^2}{6}. \end{cases}$$

Đặt $t = y^2$, từ $x \le 3 \Rightarrow 0 \le t \le 9$, khi đó (1) $\Leftrightarrow \sqrt{t^2 + 54t + 81} - \sqrt{t^2 - 18t + 81} = 18 \Leftrightarrow \sqrt{t^2 + 54t + 81} = 18 + 9 - t \Leftrightarrow t = 6 \Rightarrow y = \pm\sqrt{6} \Rightarrow x = \dfrac{5}{2}$. Vậy HPT có 2 nghiệm $(x; y)$: $\left(\dfrac{5}{2}; \sqrt{6}\right)$ và $\left(\dfrac{5}{2}; -\sqrt{6}\right)$.

**Cách 2.** ĐK: $x \ge 0,\; |y| \le x$. Dễ thấy $x > 0$. Chia hai vế cho $x$ và $\sqrt{x}$, đặt $t = \dfrac{y}{x} \in [-1; 1]$, ta có:

$$\sqrt{1 + t^2} - \sqrt{1 - t^2} = \frac{1}{2}\left(\sqrt{1 + t} + \sqrt{1 - t}\right)^2 = 1 + \sqrt{1 - t^2} \Leftrightarrow \sqrt{1 + t^2} = 1 + 2\sqrt{1 - t^2}$$

$$\Leftrightarrow 4\sqrt{1 - t^2} = 5t^2 - 4 \Leftrightarrow \begin{cases} t^2 \ge \dfrac{4}{5} \\ 25t^4 - 24t^2 = 0 \end{cases} \Leftrightarrow t = \pm\frac{2\sqrt{6}}{5} \Rightarrow x = \frac{5}{2}.$$

**Cách 3.** Đặt $a = \sqrt{x + y} \ge 0,\; b = \sqrt{x - y} \ge 0$. Khi đó $x = \dfrac{a^2 + b^2}{2},\; y = \dfrac{a^2 - b^2}{2},\; x^2 + y^2 = \dfrac{a^4 + b^4}{2},\; \sqrt{x^2 - y^2} = ab$. Hệ trở thành $\begin{cases} \sqrt{(ab)^2 - 12ab + 18} - ab = 3 \\ a + b = \sqrt{6} \end{cases} \Leftrightarrow ab = \dfrac{1}{2}$ và $a + b = \sqrt{6}$. Từ đó $a, b = \dfrac{\sqrt{6} \pm 2}{2}$, suy ra 2 nghiệm trên.

**Cách 4.** Từ (2) $\Leftrightarrow x + \sqrt{x^2 - y^2} = 3\; (3)$ và (1) $\Leftrightarrow 2y^2 = 9 + 6\sqrt{x^2 - y^2}\; (4)$. Suy ra $x = \dfrac{27 - 2y^2}{6}$. Thay vào (2) được $\sqrt{27 + 6y - 2y^2} + \sqrt{27 - 6y - 2y^2} = 6 \Leftrightarrow \sqrt{27 - 6y - 2y^2} = 3 - y \Leftrightarrow y = \pm\sqrt{6} \Rightarrow x = \dfrac{5}{2}$.

**Cách 5.** Dễ thấy $x \ne 0,\; y \ne 0 \Rightarrow \sqrt{x + y} - \sqrt{x - y} = \dfrac{2y}{\sqrt{6}}$. Kết hợp với (2) tính được $\sqrt{x^2 - y^2} = \dfrac{9 - y^2}{6}\; (3)$. Từ (1) lại có $\sqrt{x^2 - y^2} = \dfrac{2y^2 - 9}{6}\; (4)$. Từ (3) và (4) suy ra $\dfrac{9 - y^2}{6} = \dfrac{2y^2 - 9}{6} \Leftrightarrow y^2 = 6 \Leftrightarrow y = \pm\sqrt{6} \Rightarrow x = \dfrac{5}{2}$.

**Cách 6.** Từ (1) $\Leftrightarrow \sqrt{x^2 - y^2} = \dfrac{2y^2 - 9}{6}$ và (2) $\Leftrightarrow \sqrt{x^2 - y^2} = 3 - x$, suy ra $x = \dfrac{27 - 2y^2}{6}$. Lại có từ (2): $y = 3 - \sqrt{6}\sqrt{x - y}$. Thế $x$ vào giải được $y = \pm\sqrt{6},\; x = \dfrac{5}{2}$.

**Cách 7.** Từ (2) $\Leftrightarrow \sqrt{x^2 - y^2} = 3 - x\; (3) \Rightarrow y^2 = 6x - 9\; (5)$. Thế (3) vào (1) được $\sqrt{x^2 + y^2} = 6 - x \Rightarrow y^2 = 36 - 12x\; (4)$. Từ (4) và (5) suy ra $36 - 12x = 6x - 9 \Leftrightarrow x = \dfrac{5}{2} \Rightarrow y = \pm\sqrt{6}$.

**Cách 8.** Bình phương hai phương trình và kết hợp $\sqrt{x^2 - y^2} = 3 - x,\; \sqrt{x^2 + y^2} = 6 - x$ thu được $2x^2 - 2(6 - x)(3 - x) = 9 \Leftrightarrow 18x = 45 \Leftrightarrow x = \dfrac{5}{2} \Rightarrow y = \pm\sqrt{6}$.

**Cách 9.** Đặt $t = \sqrt{x^2 - y^2} \ge 0 \Rightarrow x^2 = y^2 + t^2$. Từ (1) $\Leftrightarrow y^2 = \dfrac{6t + 9}{2} \Rightarrow x^2 = \dfrac{2t^2 + 6t + 9}{2}$. Thế vào (2) $\Leftrightarrow \sqrt{\dfrac{2t^2 + 6t + 9}{2}} = 3 - t \Leftrightarrow t = \dfrac{1}{2} \Rightarrow x = \dfrac{5}{2},\; y = \pm\sqrt{6}$.

*Nguyễn Anh Vũ (GV THPT chuyên Chu Văn An, Hoài Nhơn, Bình Định) & Lê Mai (Hà Nội)*

## BÀI TOÁN 32 *(Đề ra kỳ này)*

*Giải phương trình*

$$x^2 - 4x - 8 + 4\sqrt{2x + 5} = 0.$$

*Phạm Duy Khánh (GV THPT Quỳ Châu, Nghệ An)*
