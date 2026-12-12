---
layout: thtt_article
title: "Phương trình có chứa hàm hợp (tiếp theo kỳ trước)"
slug: phuong-trinh-co-chua-ham-hop-tiep-theo
section: "Phương pháp giải toán"
author: "Vũ Hồng Phong (GV THPT Tiên Du 1, Bắc Ninh) & Trần Văn Lâm (TX. Phổ Yên, Thái Nguyên)"
issue: 504
month: "06"
year: 2019
magazine_pages: "10–12"
pages: [12, 13, 14]
lang: vi
permalink: /thtt/504/phuong-trinh-co-chua-ham-hop-tiep-theo/
---

<figure class="thtt-fig">
<img src="{{ '/public/thtt/504/photos/header-pp-giai-toan.webp' | relative_url }}" alt="Tiêu đề mục Phương pháp giải toán">
</figure>

*(Tiếp theo kỳ trước)*

**Kết quả 2.** *Cho hai hàm số $y = f(x)$ và $y = g(x)$ cùng đồng biến trên miền $H$ thỏa mãn $f(x) > g(x)$ với mọi $x \in H$, tập giá trị của $f$ và $g$ trên $H$ đều là tập con của $H$. Khi đó $f_n(x) > g_n(x),\; \forall x \in H$ ($n \in \mathbb{N}^*$).*

*(Chứng minh bằng quy nạp: $f(x) > g(x) \Rightarrow f_2(x) = f(f(x)) > f(g(x)) > g(g(x)) = g_2(x)$.)*

**Thí dụ 1.** *Giải phương trình $\sqrt{2 + \sqrt{2 + \sqrt{2 + x}}} = \sqrt[3]{6 + \sqrt[3]{6 + \sqrt[3]{6 + x}}}$.*

**Lời giải.** ĐK: $x \ge -2$. Đặt $f(x) = \sqrt{2 + x},\; g(x) = \sqrt[3]{6 + x}$, ta có $f(x) > g(x) \Leftrightarrow x > 2$ và $f(x) < g(x) \Leftrightarrow x < 2$. Áp dụng Kết quả 2 cho $f_3(x) = g_3(x)$ trên $(2; +\infty)$ và $[-2; 2)$, suy ra phương trình có đúng 1 nghiệm $x = 2$.

**Thí dụ 2.** *Giải phương trình $18 + 9\cdot 2^{2^x} = 2\cdot 3^{3^x}$.*

**Lời giải.** Biến đổi về $2^{2^x - 1} - 1 = 3^{3^x - 2} - 2 \Leftrightarrow f_2(x) = g_2(x)$ với $f(x) = 2^x - 1$ và $g(x) = 3^x - 2$. Do $f(x) < g(x) \Leftrightarrow x > 1$, áp dụng Kết quả 2 suy ra phương trình có nghiệm duy nhất $x = 1$.

**Thí dụ 3.** *Giải phương trình*

$$\sqrt{2}\sin\left(\frac{\pi}{3}\sin\left(\frac{\pi}{3}\sin\left(\frac{\pi\sin x}{3\sqrt{2}}\right)\right)\right) = \sin\left(\frac{\pi}{\sqrt{8}}\sin\left(\frac{\pi}{\sqrt{8}}\sin\left(\frac{\pi\sin x}{\sqrt{8}}\right)\right)\right).$$

**Lời giải.** Đặt $t = \sin x \in [-1; 1]$. Dễ thấy $t = 0$ là nghiệm và phương trình lẻ theo $t$, nên xét $t \in (0; 1]$. Phương trình có dạng $f_3(t) = g_3(t)$ với $f(t) = \sqrt{2}\sin\dfrac{\pi t}{3\sqrt{2}},\; g(t) = \sin\dfrac{\pi t}{\sqrt{8}}$ cùng đồng biến trên $(0; 1]$. Giải bất phương trình lượng giác thu được $f(t) > g(t) \Leftrightarrow t > \dfrac{1}{\sqrt{2}}$. Theo Kết quả 2, nghiệm duy nhất trên $(0; 1]$ là $t = \dfrac{1}{\sqrt{2}}$. Vậy $t \in \left\{0;\; \pm\dfrac{1}{\sqrt{2}}\right\} \Rightarrow x = k\pi$ hoặc $x = \pm\dfrac{\pi}{4} + k2\pi$ hoặc $x = \dfrac{3\pi}{4} + k2\pi$ hoặc $x = \dfrac{5\pi}{4} + k2\pi$.

## Bài tập

**Bài tập 1.** Giải các phương trình sau:
1. $\sqrt{2\sqrt{2x + \sqrt{x}} + \sqrt[4]{2x + \sqrt{x}}} = x$.
2. $\sqrt[3]{1 + 7\sqrt{-1 + \sqrt[3]{1 + 7\sqrt{-1 + x}}}} = x$.
3. $\dfrac{x - \sqrt{6\sqrt{6x - 11} + 6\sqrt{x - 1} - 11}}{\sqrt{\sqrt{6x - 11} + \sqrt{x - 1} - 1}} = 1$.
4. $3\sqrt{x^2 + 1} + \sqrt{10x^2 + 2 - 6x\sqrt{x^2 + 1}} = 8x$.
5. $\sqrt[3]{1 + 2\sqrt[3]{1 + 2\sqrt[3]{1 + 2x}}} = x$.
6. $\log_3(1 + 2\log_3(1 + 2x)) = x$.
7. $\log\left(1 + 9\sqrt{\log\left(1 + 9\sqrt{\log(1 + 9x)}\right)}\right) = x^2$.
8. $\log_3\left(1 + 2^{\log_3(1 + 2^x)}\right) = x$.
9. $(2^{x^3} - 1)^3 = \log_2(x + 1)$.
10. $\sin\dfrac{\pi}{2}\left(\sin\dfrac{\pi}{2}\left(\sin\dfrac{\pi}{2}(\sin x)\right)\right) = \sin x$.
11. $\dfrac{1}{\sqrt{2 + \dfrac{1}{\sqrt{2 + \dfrac{1}{\sqrt{2 + \dfrac{1}{\sqrt{1 + 2x}}}}}}}} = 2x - 1$.
12. $2 + \log_3\left(1 + 2^{\log_3(1 + 2^x)}\right) = \log_2\left(3^{\log_2\left(\frac{3^x + 5^x}{4}\right)} + 5^{\log_2\left(\frac{3^x + 5^x}{4}\right)}\right)$.

**Bài tập 2.** Giải phương trình:
1. $\left(3(3x^5 - 2)^5 - 2\right)^5 = \dfrac{1 + 2\left(2(2x^3 - 1)^3 - 1\right)^3}{3}$.
2. $\sqrt[3]{\dfrac{1}{2} + \dfrac{1}{2}\sqrt[3]{\dfrac{1}{2} + \dfrac{x}{2}}} = \sqrt[5]{\dfrac{1}{3} + \dfrac{2}{3}\sqrt[5]{\dfrac{1}{3} + \dfrac{2x}{3}}}$.
3. $1 + (\sqrt[3]{2})^{1 + 2^x} = (\sqrt[3]{3})^{3^x}$.
4. $\sqrt{\dfrac{\sqrt{x + 2} + \sqrt{x - 2} + 2}{3\sqrt{3x - 2} - 2}} + \sqrt{\dfrac{\sqrt{x + 2} + \sqrt{x - 2} - 2}{3\sqrt{3x - 2} - 2}} = 1$.
5. $x^3 + 4x + 6 + 4\sqrt[3]{x^3 + 4x + 4} = 3\sqrt[3]{2 + 3x}$.
6. $\tan\left(\dfrac{\pi}{4}\tan\left(\dfrac{\pi}{4}\tan\left(\dfrac{\pi}{4}\sin x\right)\right)\right) = \sin\left(\dfrac{\pi}{2}\sin\left(\dfrac{\pi}{2}\sin\left(\dfrac{\pi}{2}\sin x\right)\right)\right)$.
7. $\sin\left(\dfrac{\pi}{2}\sin\left(\dfrac{\pi}{2}\sin\left(\dfrac{\pi}{2}\sin x\right)\right)\right) = \dfrac{\pi}{4}\sin\left(\dfrac{\pi^2}{16}\sin\left(\dfrac{\pi^2}{16}\sin\left(\dfrac{\pi}{4}\sin x\right)\right)\right)$.
8. $1 + \log_3(\log_3 3x) = \log_5(4 + \log_5(4 + x))$.
9. $\sqrt{1 + 2^{\sqrt{1 + 2^x}}} = (\sqrt[3]{3})^{(\sqrt[3]{3})^x}$.
10. $(\sqrt[5]{2})^{2^x + 3^x} + (\sqrt[5]{3})^{2^x + 3^x} = (\sqrt[5]{5})^{5^x}$.
11. $(\sqrt{2})^{(\sqrt{2})^x} = \dfrac{2^{2^x}}{4} - 2$.

**Bài tập 3.** Giải các hệ phương trình sau:
1. $\begin{cases} \sqrt{2^{2^x}} = 2(y + 1) \\ 2^{2^y} = 2x. \end{cases}$
2. $\begin{cases} 3\sqrt{3\sqrt{3x - 2} - 2} - y = 2 \\ 2\sqrt[3]{2\sqrt[3]{2x - 1} - 1} - y\sqrt{y} = 1. \end{cases}$
3. $\begin{cases} x = 2 + \log_2\log_2 y \\ y = 2\log_2 z \\ z = 2 + \log_2\log_2 x. \end{cases}$
4. $\begin{cases} x = 1 - \dfrac{1}{1 - \sqrt{1 - \dfrac{1}{1 - \sqrt{1 - \dfrac{1}{1 - \sqrt{1 - y}}}}}} \\ 1 + y\sqrt{x} = y. \end{cases}$

**Bài tập 4.** Cho $f(x) = 2x^2 - 1;\; g(x) = 4x^3 - 3x;\; h(x) = \sqrt{\dfrac{1 + \sqrt{1 - x^2}}{2}};\; k(x) = x(x - 3)^2$. Tìm số nghiệm phương trình:
1) $f_5(x) = h(x)$; &ensp; 2) $g_4(x) = h(x)$; &ensp; 3) $f_4(x) = \dfrac{\sqrt{3}x + \sqrt{1 - x^2}}{2}$; &ensp; 4) $k_7(x) = 0$; &ensp; 5) $f_3(x) = h_3(x)$; &ensp; 6) $g_3(x) = h_2(x)$; &ensp; 7) $h_4(x) = \dfrac{\sqrt{3}}{2}$; &ensp; 8) $h_5(x) = h_4(x)$.

**Bài tập 5.** Cho $f(x) = \dfrac{\sqrt{3} + x}{1 - \sqrt{3}x};\; g(x) = \dfrac{2x}{1 - x^2}$. Giải phương trình $f_{100}(x) = g_4(x)$.

**Bài tập 6.** Cho $f(x) = \dfrac{x}{2x + 1}$. Giải các phương trình: a) $\displaystyle\sum_{i=1}^5 f_i(x) = 0$; b) $\displaystyle\prod_{k=1}^4 f_k(x) = -\dfrac{1}{7}$.
