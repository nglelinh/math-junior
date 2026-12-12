---
layout: thtt_article
title: "Phương trình có chứa hàm hợp"
slug: 09-phuong-trinh-co-chua-ham-hop
section: "Phương pháp giải toán"
author: "Vũ Hồng Phong (GV THPT Tiên Du 1, Bắc Ninh) & Trần Văn Lâm (TX. Phổ Yên, Thái Nguyên)"
issue: 503
month: "05"
year: 2019
magazine_pages: "30–33"
pages: [32, 33, 34, 35]
lang: vi
permalink: /thtt/503/09-phuong-trinh-co-chua-ham-hop/
---

<figure class="thtt-fig">
<img src="{{ '/public/thtt/503/photos/header-pp-giai-toan.webp' | relative_url }}" alt="Tiêu đề mục Phương pháp giải toán">
</figure>

Khi gặp một phương trình (PT) có chứa các biểu thức dạng hàm hợp $f(f(\dots(f(x))\dots))$ ta cần lưu ý một số hướng sau để có thể giúp giải được PT. Trước hết ta kí hiệu:

$$f_1(x) = f(x);\quad f_n(x) = f(f_{n-1}(x)) \quad (n \ge 2).$$

## I. Hướng 1. Rút gọn $f_n(x)$ bằng phương pháp quy nạp hoặc lượng giác hóa

**Thí dụ 1.** *Cho $f(x) = \dfrac{x}{\sqrt{x^2 + 1}}$. Biết phương trình $f_n(x) = \dfrac{\sqrt{x^2 + 6}}{10}$ có nghiệm $x = \sqrt{2}$. Tìm $n$ và các nghiệm còn lại.*

**Lời giải.** Ta có $f_1(x) = \dfrac{x}{\sqrt{x^2 + 1}}$, $f_2(x) = \dfrac{x}{\sqrt{2x^2 + 1}}$, $f_3(x) = \dfrac{x}{\sqrt{3x^2 + 1}}$. Bằng quy nạp ta được $f_n(x) = \dfrac{x}{\sqrt{nx^2 + 1}}$. Phương trình trở thành $\dfrac{x}{\sqrt{nx^2 + 1}} = \dfrac{\sqrt{x^2 + 6}}{10}$. Vì $x = \sqrt{2}$ là nghiệm nên $\dfrac{\sqrt{2}}{\sqrt{2n + 1}} = \dfrac{\sqrt{8}}{10} \Leftrightarrow \sqrt{2n + 1} = 5 \Leftrightarrow n = 12$.

Thay $n = 12$: $\dfrac{x}{\sqrt{12x^2 + 1}} = \dfrac{\sqrt{x^2 + 6}}{10} \Leftrightarrow \begin{cases} x \ge 0 \\ 12x^4 - 27x^2 + 6 = 0 \end{cases} \Leftrightarrow x = \sqrt{2}$ hoặc $x = \dfrac{1}{2}$. Vậy nghiệm còn lại là $x = \dfrac{1}{2}$.

**Thí dụ 2.** *Cho $f(x) = \dfrac{x}{x + 1}$. Giải phương trình $\displaystyle\sum_{i=1}^5 f_i(x) = 0$. (1)*

**Lời giải.** Bằng quy nạp ta được $f_n(x) = \dfrac{x}{nx + 1}$. PT(1) trở thành:

$$\frac{x}{x + 1} + \frac{x}{2x + 1} + \frac{x}{3x + 1} + \frac{x}{4x + 1} + \frac{x}{5x + 1} = 0. \quad (2)$$

Ta có $x = 0$ là nghiệm. Với $x \neq 0$, đặt $\dfrac{1}{x} = a - 3$, PT(2) trở thành:

$$\frac{1}{a - 2} + \frac{1}{a - 1} + \frac{1}{a} + \frac{1}{a + 1} + \frac{1}{a + 2} = 0 \Leftrightarrow 5a^4 - 15a^2 + 4 = 0 \Leftrightarrow a = \pm\sqrt{\frac{15 \pm \sqrt{145}}{10}}.$$

Vậy PT(1) có 5 nghiệm là $0$ và $\dfrac{1}{\pm\sqrt{\frac{15 \pm \sqrt{145}}{10}} - 3}$.

**Thí dụ 3.** *Cho $f(x) = 2x^2 - 1$. Tìm số nghiệm của phương trình $f_5(x) = \dfrac{x - \sqrt{3 - 3x^2}}{2}$. (1)*

**Lời giải.** Điều kiện: $-1 \le x \le 1$. Đặt $x = \cos t$ với $t \in [0; \pi]$. Bằng quy nạp ta được $f_5(x) = \cos 2^5 t = \cos 32t$. Vế phải bằng $\cos\left(t + \dfrac{\pi}{3}\right)$. Phương trình trở thành:

$$\cos 32t = \cos\left(t + \frac{\pi}{3}\right) \Leftrightarrow \left[\begin{array}{l} t = \dfrac{\pi}{93} + \dfrac{2\pi}{31}k \\ t = -\dfrac{\pi}{99} + \dfrac{2\pi}{33}m. \end{array}\right.$$

Với $t \in [0; \pi]$ ta có $k \in \{0; 1; \dots; 15\}$ (16 nghiệm) và $m \in \{1; 2; \dots; 16\}$ (16 nghiệm). Hơn nữa $\dfrac{\pi}{93} + \dfrac{2\pi}{31}k = -\dfrac{\pi}{99} + \dfrac{2\pi}{33}m \Leftrightarrow 3(31m - 33k) = 32$ vô nghiệm nguyên. Vậy PT(1) có đúng $32$ nghiệm.

## II. Hướng 2. Sử dụng tính đơn điệu của hàm số

**Kết quả 1.** *Cho hàm số $y = f(x)$ xác định trên miền $D$ và có tập giá trị là tập con của $D$.*
- a) *Nếu $y = f(x)$ đồng biến trên $D$ thì $f_n(x) = x \Leftrightarrow f(x) = x$ ($\forall n \in \mathbb{N}^*$).*
- b) *Nếu $y = f(x)$ nghịch biến trên $D$ thì $f_{2k}(x) = x \Leftrightarrow f_2(x) = x$ ($\forall k \in \mathbb{N}^*$) và $f_{2k+1}(x) = x \Leftrightarrow f(x) = x$ ($\forall k \in \mathbb{N}$).*

*(Chứng minh: Dùng quy nạp và phản chứng theo tính đơn điệu; với $f_{2k+1}(x) = x$ khi $f$ nghịch biến có thể chuyển về hệ hoán vị vòng quanh $y_1 = f(x), y_2 = f(y_1), \dots, x = f(y_{2k})$ rồi chọn giá trị nhỏ nhất $x = \min\{y_1, \dots, y_{2k}, x\}$ để suy ra $x = y_1 = \dots = y_{2k}$.)*

**Thí dụ 1.** *Cho phương trình $\dfrac{1}{3}\left(\dfrac{1}{3}\left(\dfrac{1}{3}x^3 + m\right)^3 + m\right)^3 + m = x$. (1)*
a) *Giải phương trình khi $m = \dfrac{2}{3}$.*
b) *Tìm $m$ để phương trình có đúng 3 nghiệm phân biệt.*

**Lời giải.** Hàm $g(x) = \dfrac{1}{3}x^3 + m$ đồng biến trên $\mathbb{R}$ nên $(1) \Leftrightarrow g_3(x) = x \Leftrightarrow \dfrac{1}{3}x^3 + m = x$.
a) Với $m = \dfrac{2}{3}$: $x^3 - 3x + 2 = 0 \Leftrightarrow x = 1$ hoặc $x = -2$.
b) $m = x - \dfrac{1}{3}x^3$. Khảo sát hàm $y = x - \dfrac{1}{3}x^3$ (cực tiểu $-\dfrac{2}{3}$ tại $x = -1$, cực đại $\dfrac{2}{3}$ tại $x = 1$), suy ra phương trình có 3 nghiệm phân biệt $\Leftrightarrow m \in \left(-\dfrac{2}{3}; \dfrac{2}{3}\right)$.

**Thí dụ 2.** *Giải phương trình $\sqrt{1 - \sqrt{1 - \sqrt{1 - \dots - \sqrt{1 - \sqrt{1 - x}}}}} = x$ (vế trái có $100$ dấu căn).*

**Lời giải.** Điều kiện $x \in [0; 1]$. Do $f(x) = \sqrt{1 - x}$ nghịch biến trên $[0; 1]$ nên PT $\Leftrightarrow f_{100}(x) = x \Leftrightarrow f_2(x) = x \Leftrightarrow \sqrt{1 - \sqrt{1 - x}} = x \Leftrightarrow x(x - 1)(x^2 + x - 1) = 0$. Đối chiếu $x \in [0; 1]$ có 3 nghiệm: $x = 0;\; x = 1;\; x = \dfrac{-1 + \sqrt{5}}{2}$.

**Thí dụ 3.** *Giải phương trình $1 + \dfrac{1}{\sqrt{4 + \dfrac{3}{\sqrt{4 + \dfrac{3}{\sqrt{1 + 3x}}}}}} = x$. (1)*

**Lời giải.** Điều kiện $x > 1$. Hàm $f(x) = 1 + \dfrac{1}{\sqrt{1 + 3x}}$ nghịch biến trên $(1; +\infty)$ nên $(1) \Leftrightarrow f_3(x) = x \Leftrightarrow 1 + \dfrac{1}{\sqrt{1 + 3x}} = x \Leftrightarrow x(3x^2 - 5x + 1) = 0$. Do $x > 1$ nên phương trình có đúng 1 nghiệm $x = \dfrac{5 + \sqrt{13}}{6}$.

**Thí dụ 4.** *Giải phương trình $x^2 + x = \sqrt[4]{1 + 4\sqrt[4]{1 + 4\sqrt[4]{1 + 4\sqrt[4]{1 + 2x}}}}$.*

**Lời giải.** Điều kiện $x \ge 0$. Đặt $t = x^2 + x \ge 0$, phương trình trở thành $f_4(t) = t$ với $f(t) = \sqrt[4]{1 + 4t}$ đồng biến trên $[0; +\infty)$. Do đó $f(t) = t \Leftrightarrow t^4 = 4t + 1 \Leftrightarrow ((x^2 + x)^2)^2 = (2x + 1)^2 \Leftrightarrow (x^2 + x)^2 = 2x + 1 \Leftrightarrow (x^2 + x + 1)^2 = 2(x + 1)^2 \Leftrightarrow x^2 + (1 - \sqrt{2})x + 1 - \sqrt{2} = 0$. Vậy nghiệm duy nhất là $x = \dfrac{-1 + \sqrt{2} + \sqrt{2\sqrt{2} - 1}}{2}$.

**Thí dụ 5.** *Giải hệ phương trình $\begin{cases} x = \log_2 y \\ (\sqrt[3]{2})^{x + y} = \dfrac{8x - y}{3}. \end{cases}$*

**Lời giải.** Từ PT(1) có $y = 2^x$, thay vào PT(2) biến đổi thành $f_2(x) = x$ với $f(x) = \dfrac{2^x + x}{3}$ đồng biến trên $\mathbb{R}$. Suy ra $f(x) = x \Leftrightarrow 2^x - 2x = 0$. Xét $h(x) = 2^x - 2x$ có $h'(x) = 0$ tại duy nhất 1 điểm nên $h(x) = 0$ có tối đa 2 nghiệm, đó là $x = 1$ và $x = 2$. Vậy hệ có 2 nghiệm $(1; 2)$ và $(2; 4)$. *(Kỳ sau đăng tiếp)*
