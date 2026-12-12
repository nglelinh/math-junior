---
layout: thtt_article
title: "Sử dụng tính đối xứng trong giải phương trình"
slug: 01-su-dung-tinh-doi-xung-trong-giai-phuong-trinh
section: "Dành cho Trung học cơ sở"
author: "Vũ Hồng Phong (GV THPT Tiên Du 1, Bắc Ninh)"
issue: 482
month: "08"
year: 2017
magazine_pages: "1–3"
pages: [3, 4, 5]
lang: vi
permalink: /thtt/482/01-su-dung-tinh-doi-xung-trong-giai-phuong-trinh/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/482/photos/header-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho Trung học cơ sở">
</figure>

**Định nghĩa.** Phương trình $f(x) = 0$ xác định trên miền $D$ được gọi là có *tính đối xứng* trên $D$ nếu với mọi $x \in D$ thì $-x \in D$ và $f(-x) = f(x)$.

**Nhận xét.** Nếu $x_0$ là nghiệm của phương trình đối xứng $f(x) = 0$ thì $-x_0$ cũng là nghiệm. Do đó ta chỉ cần giải trên nửa miền $x \ge 0$ rồi suy ra các nghiệm $x \le 0$.

## Các thí dụ minh họa

**Thí dụ 1.** Giải phương trình
$$\bigl(\sqrt{5 + x} - \sqrt{5 - x}\bigr)\left(\sqrt[3]{\frac{13}{4}x + 14} + \sqrt[3]{\frac{13}{4}x - 14}\right) = 4.$$

**Lời giải.** Miền xác định $D = [-5; 5]$. Đặt vế trái trừ $4$ là $f(x)$, kiểm tra được $f(-x) = f(x)$ nên phương trình đối xứng. Xét $x \in [0; 5]$: hai nhân tử đều không âm và đồng biến trên $[0; 5]$.
- Tại $x = 4$: $(\sqrt{9} - \sqrt{1})(\sqrt[3]{27} + \sqrt[3]{-1}) = 2 \cdot 2 = 4$, nên $x = 4$ là nghiệm.
- Với $x \in [0; 4)$: tích nhỏ hơn $4$; với $x \in (4; 5]$: tích lớn hơn $4$.

Do đó trên $[0; 5]$ phương trình có nghiệm duy nhất $x = 4$. Theo tính đối xứng, phương trình có hai nghiệm $x = 4$ và $x = -4$.

**Thí dụ 2.** Giải phương trình
$$\left(\frac{2}{\sqrt[3]{x - \sqrt{x^2 - 1}} + \sqrt[3]{x + \sqrt{x^2 - 1}}}\right)^4 + \left(\frac{2 + |x|}{3}\right)^4 = 2.$$

**Lời giải.** Miền xác định $D = (-\infty; -1] \cup [1; +\infty)$. Hàm $f(x) = \text{VT} - 2$ thỏa $f(-x) = f(x)$. Xét $x \ge 1$: áp dụng BĐT Cauchy cho ba số dương $x - \sqrt{x^2 - 1}, 1, 1$ và $x + \sqrt{x^2 - 1}, 1, 1$:
$$\sqrt[3]{x - \sqrt{x^2 - 1}} \le \frac{x + 2 - \sqrt{x^2 - 1}}{3}, \quad \sqrt[3]{x + \sqrt{x^2 - 1}} \le \frac{x + 2 + \sqrt{x^2 - 1}}{3}.$$
Cộng lại suy ra $\dfrac{2}{\sqrt[3]{x - \sqrt{x^2 - 1}} + \sqrt[3]{x + \sqrt{x^2 - 1}}} \ge \dfrac{3}{x + 2}$. Khi đó theo BĐT Cauchy:
$$\text{VT} \ge \left(\frac{3}{x + 2}\right)^4 + \left(\frac{x + 2}{3}\right)^4 \ge 2.$$
Dấu bằng xảy ra khi $x = 1$. Theo tính đối xứng, phương trình có hai nghiệm $x = 1$ và $x = -1$.

**Thí dụ 3.** Giải phương trình
$$\frac{\dfrac{1}{(6x + 1)^8} + \dfrac{1}{(7x + 2)^8} + \dfrac{1}{(8x + 3)^8}}{\dfrac{1}{2^8} + \dfrac{1}{3^8} + \dfrac{1}{4^8}} = \frac{1}{(x + 1)^8}.$$

**Lời giải.** Nhân chéo và đặt $t = \dfrac{7x + 2}{x + 1}$ ($D = \mathbb{R}\setminus\{0; \pm 1\}$), phương trình trở thành
$$\frac{1}{(t - 1)^8} + \frac{1}{t^8} + \frac{1}{(t + 1)^8} = \frac{1}{2^8} + \frac{1}{3^8} + \frac{1}{4^8}. \quad (1)$$
Phương trình $(1)$ đối xứng theo $t$. Xét $t > 0, t \neq 1$: dễ thấy $t = 3$ là nghiệm. Trên $(0; 1)$ và $(1; 3)$ vế trái lớn hơn vế phải; trên $(3; +\infty)$ vế trái nhỏ hơn vế phải. Vậy $t = \pm 3$, giải ra hai nghiệm $x = -\dfrac{1}{2}$ và $x = \dfrac{1}{4}$.

## Bài tập

Giải các phương trình sau:
1. $\sqrt[4]{40x^2 - 40x + 1} + \sqrt[4]{40x^2 + 40x + 1} = 4$.
2. $\dfrac{\sqrt[4]{41 + x} - \sqrt[4]{41 - x}}{\sqrt{41 + x} + \sqrt{41 - x}} = \dfrac{8}{x}$.
3. $\dfrac{\sqrt[3]{\dfrac{13}{2}x + 14} + \sqrt[3]{\dfrac{13}{2}x - 14}}{\sqrt{10 + 3x} + \sqrt{10 - 3x}} = \dfrac{8}{3x^3}$.
4. $\dfrac{32}{(\sqrt[3]{x + 5} + \sqrt[3]{x - 3})^6} + \dfrac{8}{(x + 1)^2} = 1$.
5. $\dfrac{\sqrt{5 + x} + \sqrt{5 - x}}{x} + \dfrac{2}{\sqrt[3]{x + 4} + \sqrt[3]{x - 4}} = \dfrac{x}{2}$.
6. $(2x + 1)\sqrt[3]{14x + 13} + (2x - 1)\sqrt[3]{14x - 13} = 10$.
7. $(\sqrt[3]{7x - 6} + \sqrt[3]{7x + 20})(\sqrt[3]{2x - 2} + \sqrt[3]{2x + 6}) = 8$.
8. $\dfrac{2 - \left(\left(\sqrt[4]{\dfrac{2 - x}{4}} + \sqrt[4]{\dfrac{2 + x}{4}}\right)\left(\dfrac{x^3}{32} + \dfrac{x}{8} + \dfrac{1}{x}\right)\right)^4}{\left(\dfrac{2\sqrt{2 - x} + 2\sqrt{2 + x}}{2 + |x|}\right)^4} = 1$.
9. $\left(\dfrac{4\sqrt{2 - x} + 4\sqrt{2 + x}}{2 + |x|}\right)^3 + 3\left(\dfrac{x^3}{32} + \dfrac{x}{8} + \dfrac{1}{x}\right)^4 = 11$.
10. $\dfrac{2 - \left(\dfrac{2}{\sqrt[3]{7x - 6} + \sqrt[3]{7x + 20}} + \dfrac{1}{\sqrt[3]{4x + 4}}\right)^4}{\left(\sqrt[3]{7x - 6} + \sqrt[3]{7x + 20} + \sqrt[3]{32x + 32}\right)^4} = \dfrac{1}{2^{12}}$.
11. $\dfrac{1}{\sqrt[3]{(2x - 1)^8}} + \dfrac{1}{\sqrt[3]{x^8}} + \dfrac{1}{\sqrt[3]{(2x + 1)^8}} = 2 + \dfrac{1}{9\sqrt[3]{9}}$.
12. $\left(x + \dfrac{1}{x^3}\right)^4 + \left[\dfrac{(2x + \sqrt{x^2 - 1})^9 + (2x - \sqrt{x^2 - 1})^9}{512}\right]^4 = 32$.
13. $\left(\dfrac{2}{\sqrt[3]{(x - \sqrt{x^2 - 1})^2} + \sqrt[3]{(x + \sqrt{x^2 - 1})^2}}\right)^4 + \left(\dfrac{x^2 + 2}{3}\right)^4 = 2$.
