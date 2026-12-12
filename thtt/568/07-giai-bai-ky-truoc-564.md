---
layout: thtt_article
title: "Giải bài kì trước (Kỳ 564 — T1–T12, L1–L2)"
slug: "giai-bai-ky-truoc-564"
section: "Giải bài kì trước"
author: "Nhiều tác giả"
issue: 568
month: 10
year: 2024
magazine_pages: "19–27"
pages: "19–27"
lang: vi
permalink: /thtt/568/giai-bai-ky-truoc-564/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/568/photos/sec-giai-bai-ky-truoc.webp' | relative_url }}" alt="Chuyên mục Giải bài kì trước">
</figure>

## Bài T1/564
*Chứng tỏ rằng*
$$\frac{1}{2^3} + \frac{1}{3^3} + \frac{1}{4^3} + \dots + \frac{1}{2024^3} < \frac{5}{24}.$$

**Lời giải.** Ta giải bài toán tổng quát hơn khi đặt $a = 2024$, tức là cho $S = \dfrac{1}{2^3} + \dfrac{1}{3^3} + \dfrac{1}{4^3} + \dots + \dfrac{1}{a^3}$ với số nguyên dương $a > 3$ và chứng minh rằng $S < \dfrac{5}{24}$ hay $2S < \dfrac{5}{12}$.

Với mỗi số nguyên $n > 1$ ta có:
$$n^3 > n^3 - n = n(n^2 - 1) = n(n - 1)(n + 1).$$
Ta thấy $\dfrac{2}{n^3} < \dfrac{2}{(n - 1)n(n + 1)}$ và
$$\frac{2}{(n - 1)n(n + 1)} = \frac{(n + 1) - (n - 1)}{(n - 1)n(n + 1)} = \frac{1}{(n - 1)n} - \frac{1}{n(n + 1)},$$
từ đó có:
$$\frac{2}{n^3} < \frac{1}{(n - 1)n} - \frac{1}{n(n + 1)} \quad (*).$$

Cho số nguyên dương $n$ lấy các giá trị nguyên liên tiếp từ $3$ đến $a$ ở bất đẳng thức $(*)$, rồi lấy tổng của chúng được:
$$2S = \frac{2}{2^3} + \frac{2}{3^3} + \frac{2}{4^3} + \dots + \frac{2}{a^3} < \frac{1}{4} + \left(\frac{1}{2 \cdot 3} - \frac{1}{3 \cdot 4}\right) + \left(\frac{1}{3 \cdot 4} - \frac{1}{4 \cdot 5}\right) + \dots + \left(\frac{1}{(a - 1)a} - \frac{1}{a(a + 1)}\right).$$
Sau khi giản ước các số hạng trong tổng trên với $a = 2024$, ta có:
$$2S < \frac{1}{4} + \frac{1}{6} - \frac{1}{a(a + 1)} < \frac{1}{4} + \frac{1}{6} = \frac{5}{12}, \quad \text{tức là } S < \frac{5}{24}.$$

*Nhận xét.* Nếu cho $n$ chạy từ $4$ đến $a$ ở $(*)$ rồi lấy tổng thì thu được $S < \dfrac{11}{54} < \dfrac{5}{24}$. *(Bảng vàng ghi nhận nhiều học sinh THCS/Tiểu học tại Vĩnh Phúc, Thái Bình, Nghệ An, Hà Tĩnh, Lâm Đồng, Quảng Ngãi, TP. Hồ Chí Minh và Cộng hòa Áo gửi lời giải đúng.)*
— **Nguyễn Việt Hải**

## Bài T2/564
*Cho các số nguyên dương $a, b, c$. Chứng minh*
$$M = \frac{3a}{3a + 5b} + \frac{2b}{2b + 3c} + \frac{5c}{5c + 2a}$$
*không là số tự nhiên.*

**Lời giải.** Ta có:
$$M = \frac{2 \cdot 3a}{2(3a + 5b)} + \frac{5 \cdot 2b}{5(2b + 3c)} + \frac{3 \cdot 5c}{3(5c + 2a)} = \frac{6a}{6a + 10b} + \frac{10b}{10b + 15c} + \frac{15c}{15c + 6a}$$
$$> \frac{6a}{6a + 10b + 15c} + \frac{10b}{10b + 15c + 6a} + \frac{15c}{15c + 6a + 10b} = 1 \Rightarrow M > 1 \quad (1).$$

Ta chứng minh bổ đề: Nếu $a, b, c > 0$ và $a < b$ thì $\dfrac{a}{b} < \dfrac{a + c}{b + c}$ $(2)$. Thật vậy, $\dfrac{a}{b} < \dfrac{a + c}{b + c} \Leftrightarrow a(b + c) < b(a + c) \Leftrightarrow ac < bc \Leftrightarrow a < b$ (đúng).

Áp dụng $(2)$ ta có:
$$M = \frac{6a}{6a + 10b} + \frac{10b}{10b + 15c} + \frac{15c}{15c + 6a} < \frac{6a + 15c}{6a + 10b + 15c} + \frac{10b + 6a}{10b + 15c + 6a} + \frac{15c + 10b}{15c + 6a + 10b} = 2 \Rightarrow M < 2 \quad (3).$$

Từ $(1)$ và $(3)$ suy ra $1 < M < 2$. Vậy $M$ không phải là số tự nhiên.

*Nhận xét.* Đặt $x = 6a, y = 10b, z = 15c$ ta đưa về $M = \dfrac{x}{x + y} + \dfrac{y}{y + z} + \dfrac{z}{z + x}$ và chỉ cần $a, b, c > 0$. *(Ghi nhận lời giải tốt từ bạn đọc tại Quảng Ngãi, Thái Bình và Cộng hòa Áo.)*
— **Nguyễn Anh Dũng**

## Bài T3/564
*Cho $m, n$ là các số nguyên dương thỏa mãn $m \ge n > 1$. Tồn tại hay không $m + n$ số nguyên dương phân biệt sao cho tổng của $m$ số bất kỳ trong chúng chia hết cho tổng của $n$ số còn lại?*

**Lời giải.** Giả sử tồn tại $m + n$ số nguyên dương phân biệt $a_1 < a_2 < \dots < a_{m + n}$ thỏa mãn đề bài. Đặt $S = a_1 + a_2 + \dots + a_{m + n}$. Xét $m$ tổng sau:
$$s_2 = a_2 + a_{m + 2} + a_{m + 3} + \dots + a_{m + n},$$
$$s_3 = a_3 + a_{m + 2} + a_{m + 3} + \dots + a_{m + n},$$
$$\dots$$
$$s_{m + 1} = a_{m + 1} + a_{m + 2} + a_{m + 3} + \dots + a_{m + n}.$$

Nhận thấy $s_2 < s_3 < \dots < s_{m + 1}$ và mỗi $s_i$ là tổng của $n$ số trong $m + n$ số đã cho. Theo giả thiết, $S - s_i$ chia hết cho $s_i$ nên $S$ chia hết cho $s_i$ với mọi $i = 2, \dots, m + 1$ $(1)$.

Mặt khác, do $m \ge n \ge 2$:
$$a_3 + a_4 + \dots + a_{m + 1} \le (m - 1)a_{m + 1} < (m - 1)a_{m + 2} \le (m - 1)(a_{m + 2} + a_{m + 3} + \dots + a_{m + n}).$$
Suy ra:
$$a_1 + a_3 + a_4 + \dots + a_{m + 1} < a_2 + (m - 1)(a_{m + 2} + \dots + a_{m + n}) \le (m - 1)(a_2 + a_{m + 2} + \dots + a_{m + n}) = (m - 1)s_2.$$
Do đó $S = a_1 + a_3 + \dots + a_{m + 1} + s_2 < m s_2$, nên $\dfrac{S}{s_2} < m$ $(2)$.

Từ $(1)$ và $(2)$, ta có $m$ số nguyên dương phân biệt $\dfrac{S}{s_{m + 1} }, \dfrac{S}{s_m}, \dots, \dfrac{S}{s_2}$ thỏa mãn
$$1 < \frac{S}{s_{m + 1} } < \frac{S}{s_m} < \dots < \frac{S}{s_2} < m.$$
Điều này vô lí vì trong khoảng $(1; m)$ chỉ có $m - 2$ số nguyên dương phân biệt. Vậy không tồn tại $m + n$ số nguyên dương như vậy.

*Nhận xét.* Bài toán lạ và khó nên không có bạn nào giải đúng.
— **Phạm Thị Bạch Ngọc**

## Bài T4/564
*Cho tam giác $ABC$ vuông tại $A$ với đường cao $AH$. Gọi $r_1, r_2$ theo thứ tự là bán kính các đường tròn nội tiếp các tam giác $AHB, AHC$. Chứng minh $\dfrac{AH}{r_1 + r_2} \ge 1 + \dfrac{\sqrt{2} }{2}$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/568/figures/fig-07-t4.svg' | relative_url }}" alt="Hình vẽ lời giải Bài T4/564">
</figure>

**Lời giải.** Ta dùng bổ đề: *Cho tam giác $ABC$ vuông tại $A$ có bán kính đường tròn nội tiếp $r$, khi đó $2r = AB + AC - BC$.*

Áp dụng vào bài toán:
$$2r + 2r_1 + 2r_2 = (b + c - a) + (AH + BH - c) + (AH + CH - b) = 2AH \Rightarrow AH = r + r_1 + r_2.$$
Mặt khác:
$$2r_1 = AH + BH - c = \frac{bc}{a} + \frac{c^2}{a} - c = \frac{2cr}{a}, \quad \text{tương tự } 2r_2 = \frac{2br}{a} \Rightarrow r^2 = r_1^2 + r_2^2.$$
Dễ thấy $r_1^2 + r_2^2 \ge \dfrac{1}{2}(r_1 + r_2)^2 \Rightarrow r \ge \dfrac{\sqrt{2} }{2}(r_1 + r_2)$. Kết hợp với $AH = r + r_1 + r_2$ ta thu được:
$$AH \ge (r_1 + r_2)\left(1 + \frac{\sqrt{2} }{2}\right) \Rightarrow \frac{AH}{r_1 + r_2} \ge 1 + \frac{\sqrt{2} }{2}.$$
Đẳng thức xảy ra khi và chỉ khi tam giác $ABC$ vuông cân tại $A$. *(Ghi nhận lời giải tốt từ các bạn tại TP. Hồ Chí Minh, Nghệ An, Hải Phòng và Cộng hòa Áo.)*
— **Nguyễn Thanh Hồng**

## Bài T5/564
*Cho $a, b, c$ là ba số dương. Chứng minh rằng $\dfrac{2a^2}{b + c} + \dfrac{2b^2}{b + c} + \dfrac{c^2}{b} \ge 2a + c$.*

**Lời giải.** Sử dụng bất đẳng thức Cauchy cho hai số dương:
$$\frac{2a^2}{b + c} + \frac{b + c}{2} \ge 2a \quad (1);\qquad \frac{2b^2}{b + c} + \frac{b + c}{2} \ge 2b \quad (2);\qquad \frac{c^2}{b} + b \ge 2c \quad (3).$$
Cộng theo vế $(1)$, $(2)$, $(3)$:
$$\frac{2a^2}{b + c} + \frac{2b^2}{b + c} + \frac{c^2}{b} + b + c + b \ge 2(a + b + c) \Leftrightarrow \frac{2a^2}{b + c} + \frac{2b^2}{b + c} + \frac{c^2}{b} \ge 2a + c.$$
Đẳng thức xảy ra khi và chỉ khi $a = b = c$. *(Ghi nhận nhiều học sinh THCS tại Hà Nội, Hải Phòng, Thái Bình, Nghệ An, Hà Tĩnh, Sóc Trăng, TP. Hồ Chí Minh và Cộng hòa Áo giải tốt.)*
— **Hồ Hải**

## Bài T6/564
*Giả sử $a, b, c, A, B, C, D$ là các số thực thỏa mãn $(Ax + B)(Cx + D) = ax^2 + bx + c$ với mọi số thực $x$. Chứng minh rằng có ít nhất một trong các số $a, b, c$ không nhỏ hơn $\dfrac{4(A + B)(C + D)}{9}$.*

**Lời giải.** Giả sử phản chứng cả ba số $a, b, c$ đều nhỏ hơn $\dfrac{4}{9}(A + B)(C + D)$. Thay $x = 1$ vào giả thiết ta được $(A + B)(C + D) = a + b + c$.

Khi đó $(A + B)(C + D) = a + b + c < \dfrac{4}{3}(A + B)(C + D) \Rightarrow (A + B)(C + D) > 0$.

Đặt $m = (A + B)(C + D) > 0$, ta có $a + b + c = m$. Vì $a + b < \dfrac{4}{9}m + \dfrac{4}{9}m = \dfrac{8}{9}m$ nên $c > \dfrac{1}{9}m$. Tương tự $a > \dfrac{1}{9}m > 0$ và $b > \dfrac{1}{9}m > 0$.

Từ giả thiết suy ra phương trình $ax^2 + bx + c = 0$ có nghiệm thực, nên $b^2 - 4ac \ge 0$, suy ra $4ac \le b^2 < \dfrac{16}{81}m^2$.

Tuy nhiên, vì $a + c = m - b > m - \dfrac{4}{9}m = \dfrac{5}{9}m$ và $|a - c| < \dfrac{3}{9}m$ nên:
$$4ac = (a + c)^2 - (a - c)^2 > \frac{25}{81}m^2 - \frac{9}{81}m^2 = \frac{16}{81}m^2,$$
mâu thuẫn! Vậy điều giả sử là sai, ta có đpcm. *(Có một bạn gửi lời giải nhưng chưa chặt chẽ.)*
— **Nguyễn Tiến Lâm**

## Bài T7/564
*Giải hệ phương trình*
$$\begin{cases} 3^{y - x^3} = \left(\sqrt{y^2 + 1} + y\right)\left(\sqrt{x^6 + 1} - x^3\right) & (1) \\ 3^{3x} - 3x^3 \ge 2x \cdot 3^{x + 1} + 5y + 1 & (2). \end{cases}$$

**Lời giải.** Ta có:
$$(1) \Leftrightarrow (y - x^3)\ln 3 = \ln\left(\sqrt{y^2 + 1} + y\right) - \ln\left(\sqrt{x^6 + 1} + x^3\right)$$
$$\Leftrightarrow y\ln 3 - \ln\left(\sqrt{y^2 + 1} + y\right) = x^3\ln 3 - \ln\left(\sqrt{x^6 + 1} + x^3\right) \Leftrightarrow f(y) = f(x^3) \quad (*)$$
với $f(t) = t\ln 3 - \ln\left(\sqrt{t^2 + 1} + t\right)$, $\forall t \in \mathbb{R}$.

Ta có $f'(t) = \ln 3 - \dfrac{1}{\sqrt{t^2 + 1} } > 0$, $\forall t \in \mathbb{R}$, nên $f(t)$ đồng biến trên $\mathbb{R}$. Từ $(*)$ suy ra $y = x^3$. Thay vào $(2)$:
$$3^{3x} - 3x^3 \ge 2x \cdot 3^{x + 1} + 5x^3 + 1 \Leftrightarrow 3^{3x} - 8x^3 - 1 - 6x \cdot 3^x \ge 0 \quad (3).$$

Đặt $a = 3^x$, $b = -2x$, $c = -1$, $(3)$ trở thành $a^3 + b^3 + c^3 - 3abc \ge 0$ $(4)$. Vì $a^3 + b^3 + c^3 - 3abc = \dfrac{1}{2}(a + b + c)[(a - b)^2 + (b - c)^2 + (c - a)^2]$ và $a = b = c$ vô nghiệm nên $(4) \Leftrightarrow a + b + c \ge 0$, hay $3^x - 2x - 1 \ge 0$ $(5)$.

Xét $g(x) = 3^x - 2x - 1$ có $g'(x) = 3^x \ln 3 - 2 = 0$ có nghiệm duy nhất, nên theo định lý Rolle, $g(x) = 0$ có tối đa hai nghiệm. Vì $g(0) = g(1) = 0$ và $g\left(\dfrac{1}{2}\right) < 0$ nên nghiệm của $(5)$ là $x \le 0$ hoặc $x \ge 1$.

Vậy nghiệm của hệ là $\begin{cases} y = x^3 \\ x \le 0 \text{ hoặc } x \ge 1. \end{cases}$ *(Hai bạn có lời giải tốt: Phan Trung Hiếu – Thái Bình; Nguyễn Hữu Trí – Bình Định.)*
— **Trần Hữu Nam**

## Bài T8/564
*Cho tam giác $ABC$ với $AB = c$, $BC = a$, $CA = b$. Chứng minh*
$$c\cos\left(B + \frac{\pi}{3}\right) - b\cos\left(C + \frac{\pi}{3}\right) = \frac{c^2 - b^2}{2a}.$$

**Lời giải.** Biến đổi vế trái:
$$c\cos\left(B + \frac{\pi}{3}\right) - b\cos\left(C + \frac{\pi}{3}\right) = c\left(\frac{1}{2}\cos B - \frac{\sqrt{3} }{2}\sin B\right) - b\left(\frac{1}{2}\cos C - \frac{\sqrt{3} }{2}\sin C\right)$$
$$= \frac{1}{2}(c\cos B - b\cos C) + \frac{\sqrt{3} }{2}(b\sin C - c\sin B) \quad (1).$$

Theo định lí hàm số sin: $\dfrac{b}{\sin B} = \dfrac{c}{\sin C} \Rightarrow b\sin C - c\sin B = 0$ $(2)$.

Theo định lí hàm số côsin: $\cos B = \dfrac{a^2 + c^2 - b^2}{2ac}$; $\cos C = \dfrac{a^2 + b^2 - c^2}{2ab}$ $(3)$.

Từ $(1)$, $(2)$, $(3)$ suy ra:
$$c\cos\left(B + \frac{\pi}{3}\right) - b\cos\left(C + \frac{\pi}{3}\right) = \frac{1}{2}\left(\frac{a^2 + c^2 - b^2}{2a} - \frac{a^2 + b^2 - c^2}{2a}\right) = \frac{c^2 - b^2}{2a}.$$
*(Ghi nhận lời giải tốt từ nhiều bạn đọc tại Hải Phòng, Điện Biên, Thái Bình, Nghệ An, Quảng Trị, Bình Định, Đồng Tháp, Long An và TP. Hồ Chí Minh.)*
— **Hồ Quang Vinh**

## Bài T9/564
*Cho $d$ là một số thực dương và $f$ là một hàm số xác định và có đạo hàm cấp hai trên $\mathbb{R}$. Chứng minh rằng tồn tại $c \in (-d; d)$ thỏa mãn*
$$d^2 f''(c) = f(d) - 2f(0) + f(-d).$$

**Lời giải.** Xét đa thức nội suy $P(x)$ qua ba mốc $-d, 0, d$:
$$P(x) = \frac{f(d)x(x + d) - 2f(0)(x^2 - d^2) + f(-d)x(x - d)}{2d^2}.$$
Xét hàm số $g(x) = f(x) - P(x)$ trên $\mathbb{R}$. Ta có $g(d) = g(-d) = g(0) = 0$.

Theo định lý Rolle, tồn tại $c_1 \in (-d; 0)$ và $c_2 \in (0; d)$ sao cho $g'(c_1) = g'(c_2) = 0$. Áp dụng định lý Rolle lần nữa cho $g'(x)$ trên $[c_1; c_2]$, tồn tại $c \in (c_1; c_2) \subset (-d; d)$ sao cho $g''(c) = 0$. Suy ra:
$$f''(c) = P''(c) = \frac{f(d) - 2f(0) + f(-d)}{d^2} \Leftrightarrow d^2 f''(c) = f(d) - 2f(0) + f(-d).$$
*(Rất tiếc Tòa soạn không nhận được lời giải nào cho bài này.)*
— **Như Hoàng**

## Bài T10/564
*Cho $a = \sum_{i = 0}^{[n/2]} 2^i C_n^{2i}$ và $b = \sum_{i = 0}^{[(n - 1)/2]} 2^i C_n^{2i + 1}$, trong đó $C_n^k = \dfrac{n!}{k!(n - k)!}$. Hãy tìm ước số chung lớn nhất của $a$ và $b$.*

**Lời giải** *(dựa trên lời giải của bạn Nguyễn Trí Hiền, 10CT, THPT chuyên Nguyễn Bỉnh Khiêm, Quảng Nam)*.

Ta có:
$$a = \frac{(1 + \sqrt{2})^n + (1 - \sqrt{2})^n}{2};\qquad b = \frac{(1 + \sqrt{2})^n - (1 - \sqrt{2})^n}{2\sqrt{2} }.$$
Vậy $a + \sqrt{2}b = (1 + \sqrt{2})^n$ và $a - \sqrt{2}b = (1 - \sqrt{2})^n$, suy ra:
$$(-1)^n = (1 + \sqrt{2})^n(1 - \sqrt{2})^n = (a + \sqrt{2}b)(a - \sqrt{2}b) = a^2 - 2b^2.$$
Đặt $d = \text{ƯCLN}(a, b)$, viết $a = da'$, $b = db'$, ta có $d^2(a'^2 - 2b'^2) = (-1)^n \Rightarrow d \mid (-1)^n \Rightarrow d = 1$.
— **Đặng Hùng Thắng**

## Bài T11/564
*Tìm tất cả các hàm số liên tục $f: \mathbb{R}^+ \to \mathbb{R}^+$ thỏa mãn:*
$$\begin{cases} f(x) \vdots 2, \; \forall x \in \mathbb{N}^* & (1) \\ f(2x) = 2f(x), \; \forall x \in \mathbb{R}^+ & (2) \\ f(f^2(x)) = 4xf(x), \; \forall x \in \mathbb{R}^+ & (3). \end{cases}$$

**Lời giải** *(theo phương pháp Cauchy)*. Từ $(3)$, $f$ là đơn ánh: nếu $f(x_1) = f(x_2)$ thì $4x_1 f(x_1) = 4x_2 f(x_2) = 4x_2 f(x_1) \Rightarrow x_1 = x_2$. Kết hợp tính liên tục trên $\mathbb{R}^+$, suy ra $f$ đơn điệu thực sự trên $\mathbb{R}^+$. Kết hợp với $(2)$ suy ra $f$ đồng biến trên $\mathbb{R}^+$.

Từ $(2)$ và $(3)$ ta có $f(4x) = 4f(x)$, nên $f(f^2(x)) = xf(4x)$, $\forall x \in \mathbb{R}^+$ $(4)$. Thay $x = 1$: $f(f^2(1)) = f(4) \Leftrightarrow f^2(1) = 4 \Leftrightarrow f(1) = 2$.

Bằng quy nạp từ $(2)$: $f(2^n x) = 2^n f(x)$ và $f(2^n) = 2^{n + 1}$. Ta chứng minh $f(n) = 2n$, $\forall n \in \mathbb{N}^*$ $(5)$. Đúng với $n = 1, 2$. Giả sử đúng với $n = k$: khi đó $f(2k) = 2f(k) = 4k$. Nếu $f(k + 1) > 2(k + 1)$ thì do $(1)$ và $f$ đồng biến ta có $f(k + 1) \ge 2(k + 2)$, $f(k + 2) \ge 2(k + 3)$, $\dots$, $f(2k) \ge 2(2k + 1) > 4k$, vô lý! Do đó $f(k + 1) = 2(k + 1)$.

Với mọi $m, n \in \mathbb{N}^*$: $2m = f(m) = 2^n f\left(\dfrac{m}{2^n}\right) \Rightarrow f\left(\dfrac{m}{2^n}\right) = 2\dfrac{m}{2^n}$ $(6)$. Vì tập $E = \left\{\dfrac{m}{2^n} \mid m, n \in \mathbb{N}^*\right\}$ trù mật trong $\mathbb{R}^+$ và $f$ liên tục, chuyển qua giới hạn ta được $f(x) = 2x$ với mọi $x \in \mathbb{R}^+$. Thử lại thấy thỏa mãn.
— **Nguyễn Văn Mậu**

## Bài T12/564
*Cho tứ giác $ABCD$. Điểm $E$ thuộc $AB$. Điểm $F$ thay đổi trên $CD$. Các điểm $M, N$ theo thứ tự là hình chiếu vuông góc của $C, D$ trên $EF$. $P$ là giao điểm của đường thẳng qua $M$ vuông góc với $AD$ và đường thẳng qua $N$ vuông góc với $BC$. Chứng minh rằng tâm đường tròn ngoại tiếp tam giác $MNP$ chạy trên một đường tròn cố định.*

**Lời giải** *(của bạn Phùng Thu Thảo, SV khoa Toán, ĐHSP Hà Nội)*.

**Bổ đề.** *Cho hai đường tròn $(O), (O')$ cắt nhau tại $A, B$. Một đường thẳng bất kỳ qua $B$ theo thứ tự cắt lại $(O), (O')$ tại $M, M'$. Khi đó các tam giác $AMM', AOO'$ đồng dạng cùng hướng.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/568/figures/fig-07-t12-bo-de.svg' | relative_url }}" alt="Hình vẽ Bổ đề Bài T12/564">
</figure>

*Trở lại bài toán T12/564.* Gọi $S$ là tâm đường tròn ngoại tiếp tam giác $MNP$; $H$ là hình chiếu của $E$ trên $CD$; $K, L, U, V$ theo thứ tự là trung điểm của $CD, MN, EC, EK$; $(U), (V)$ theo thứ tự là các đường tròn đường kính $EC, EK$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/568/figures/fig-07-t12.svg' | relative_url }}" alt="Hình vẽ lời giải Bài T12/564">
</figure>

Vì $CM \perp EM$ nên $M \in (U)$. Vì $CM \perp EF$, $DN \perp EF$ nên $CM \parallel DN$. Do $K, L$ là trung điểm $CD, MN$, suy ra $KL \perp EF$, do đó $L \in (V)$ $(1)$.

Dễ thấy $E, H$ là hai giao điểm của $(U)$ và $(V)$. Áp dụng bổ đề cho $(U), (V)$ và đường thẳng $EML$, suy ra $\triangle HML \sim \triangle HUV$ cùng hướng; tức là $\triangle HML$ luôn đồng dạng cùng hướng với chính nó $(2)$.

Vì $S$ là tâm ngoại tiếp $\triangle MNP$ và $L$ là trung điểm $MN$ nên $SL \perp ML$ và
$$(SL, SM) \equiv \frac{1}{2}(SM, SN) \equiv (PM, PN) \equiv (AD, BC) \pmod{\pi}.$$
Do đó $\triangle SML$ luôn đồng dạng cùng hướng với chính nó $(3)$. Từ $(2)$ và $(3)$ suy ra $\triangle HLS$ luôn đồng dạng cùng hướng với chính nó. Vậy tồn tại hằng số $k, \alpha$ sao cho $S = V_H^k \circ Q_H^\alpha(L)$ $(4)$. Từ $(1)$ và $(4)$ suy ra $S$ luôn thuộc đường tròn cố định $(W) = V_H^k \circ Q_H^\alpha((V))$. *(Dễ kiểm tra $S, K, L$ thẳng hàng và $(W)$ đi qua $K$.)*
— **Nguyễn Minh Hà**

## Bài L1/564
*Một chất điểm dao động điều hòa theo phương trình $x = 4\cos\dfrac{2\pi}{3}t$ ($x$ tính bằng $\text{cm}$; $t$ tính bằng $\text{s}$). Kể từ $t = 0$, chất điểm đi qua vị trí có li độ $x = -2\text{ cm}$ lần thứ $2011$ tại thời điểm nào?*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/568/figures/fig-07-l1.svg' | relative_url }}" alt="Vòng tròn lượng giác Bài L1/564">
</figure>

**Lời giải.** Tại $t = 0$: $x_0 = 4\text{ cm}$, $v_0 = 0$ (vị trí $M_0$). Vật qua $x = -2\text{ cm}$ tương ứng với $M_1, M_2$ trên vòng tròn (mỗi vòng $2$ lần). Để qua lần thứ $2011$, bán kính quay $1005$ vòng ($2010$ lần) rồi đi tiếp từ $M_0$ đến $M_1$ (góc $\dfrac{2\pi}{3}$).

Góc quét tổng cộng: $\Delta\varphi = 1005 \cdot 2\pi + \dfrac{2\pi}{3} = \dfrac{6032\pi}{3}$.

Thời điểm cần tìm:
$$t = \frac{\Delta\varphi}{\omega} = \frac{\dfrac{6032\pi}{3} }{\dfrac{2\pi}{3} } = 3016\text{ s}.$$
*(Chúc mừng các bạn tại Thừa Thiên Huế và Đồng Tháp có lời giải đúng.)*
— **Đinh Thị Thái Quỳnh**

## Bài L2/564
*Bằng một đường dây truyền tải, điện năng từ một nhà máy phát điện có công suất không đổi được đưa đến một xưởng sản xuất. Nếu tại nhà máy điện, dùng máy biến áp có tỉ số vòng dây cuộn thứ cấp và sơ cấp là $4$ thì cung cấp đủ cho $80$ máy hoạt động; nếu tỉ số là $10$ thì cung cấp đủ cho $95$ máy hoạt động. Nếu đặt xưởng sản xuất tại nhà máy điện thì cung cấp đủ điện năng cho bao nhiêu máy?*

**Lời giải.** Gọi $\mathcal{P}$, $\Delta\mathcal{P}$ và $\mathcal{P}_1$ lần lượt là công suất nhà máy điện, công suất hao phí đường dây khi chưa dùng máy biến áp và công suất tiêu thụ của mỗi máy. Theo đề bài:
$$\begin{cases} \mathcal{P} - \dfrac{\Delta\mathcal{P} }{16} = 80\mathcal{P}_1 \\ \mathcal{P} - \dfrac{\Delta\mathcal{P} }{100} = 95\mathcal{P}_1 \end{cases} \Rightarrow \mathcal{P} \approx 97{,}8\mathcal{P}_1.$$
Vậy nếu đặt xưởng sản xuất tại nhà máy điện thì cung cấp đủ điện năng cho $97$ máy. *(Chúc mừng các bạn tại Thừa Thiên Huế, Nghệ An và TP. Hồ Chí Minh có lời giải đúng.)*
— **Nguyễn Xuân Quang**
