---
layout: thtt_article
title: "Sử dụng phương pháp thế để giải phương trình"
slug: "su-dung-phuong-phap-the-de-giai-phuong-trinh"
section: "Dành cho Trung học Cơ sở"
author: "Vũ Hồng Phong (GV THPT Tiên Du số 1, Tiên Du, Bắc Ninh)"
issue: 587
month: 5
year: 2026
magazine_pages: "1–3, 18"
pages: "1–3, 18"
lang: vi
permalink: /thtt/587/su-dung-phuong-phap-the-de-giai-phuong-trinh/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/587/photos/sec-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho Trung học Cơ sở">
</figure>

Khi giải một phương trình mà ta biến đổi ra một phương trình mới hoặc phát hiện một đẳng thức có chứa các biểu thức cũng xuất hiện trong phương trình đã cho thì ta có thể sử dụng phương pháp thế để giải tiếp phương trình. Sau đây là một vài thí dụ.

**Thí dụ 1.** *Giải phương trình*

$$\sqrt[3]{\sqrt{x^3 + 5x^2} + \sqrt{5}x} + \sqrt[3]{\sqrt{x^3 + 5x^2} - \sqrt{5}x} = 1 \quad (1).$$

**Lời giải.** Điều kiện: $$x^3 + 5x^2 \ge 0 \Leftrightarrow x \ge -5$$. Khi đó ta có:

$$\begin{aligned}
(1) &\Leftrightarrow \left(\sqrt[3]{\sqrt{x^3 + 5x^2} + \sqrt{5}x} + \sqrt[3]{\sqrt{x^3 + 5x^2} - \sqrt{5}x}\right)^3 = 1 \\
&\Leftrightarrow \sqrt{x^3 + 5x^2} + \sqrt{5}x + \sqrt{x^3 + 5x^2} - \sqrt{5}x \\
&\quad {}+ 3\sqrt[3]{\left(\sqrt{x^3 + 5x^2} + \sqrt{5}x\right)\left(\sqrt{x^3 + 5x^2} - \sqrt{5}x\right)} \cdot \left(\sqrt[3]{\sqrt{x^3 + 5x^2} + \sqrt{5}x} + \sqrt[3]{\sqrt{x^3 + 5x^2} - \sqrt{5}x}\right) = 1 \\
&\Leftrightarrow 2\sqrt{x^3 + 5x^2} + 3\sqrt[3]{x^3 + 5x^2 - 5x^2} \cdot \left(\sqrt[3]{\sqrt{x^3 + 5x^2} + \sqrt{5}x} + \sqrt[3]{\sqrt{x^3 + 5x^2} - \sqrt{5}x}\right) = 1 \\
&\Leftrightarrow 2\sqrt{x^3 + 5x^2} + 3\sqrt[3]{x^3}\left(\sqrt[3]{\sqrt{x^3 + 5x^2} + \sqrt{5}x} + \sqrt[3]{\sqrt{x^3 + 5x^2} - \sqrt{5}x}\right) = 1 \\
&\Leftrightarrow 2\sqrt{x^3 + 5x^2} + 3x\left(\sqrt[3]{\sqrt{x^3 + 5x^2} + \sqrt{5}x} + \sqrt[3]{\sqrt{x^3 + 5x^2} - \sqrt{5}x}\right) = 1 \quad (2).
\end{aligned}$$

Thế $$(1)$$ vào $$(2)$$ ta có:

$$\begin{aligned}
2\sqrt{x^3 + 5x^2} + 3x = 1 &\Leftrightarrow 2\sqrt{x^3 + 5x^2} = 1 - 3x \\
&\Leftrightarrow \begin{cases} 1 - 3x \ge 0 \\ 4(x^3 + 5x^2) = (1 - 3x)^2 \end{cases} \\
&\Leftrightarrow \begin{cases} x \le \dfrac{1}{3} \\ 4x^3 + 11x^2 + 6x - 1 = 0 \end{cases} \\
&\Leftrightarrow \begin{cases} x \le \dfrac{1}{3} \\ (x + 1)(4x^2 + 7x - 1) = 0 \end{cases} \\
&\Leftrightarrow \begin{cases} x \le \dfrac{1}{3} \\ \left[\begin{array}{l} x = -1 \\ x = \dfrac{-7 \pm \sqrt{65}}{8} \end{array}\right. \end{cases}
\Leftrightarrow \left[\begin{array}{l} x = -1 \\ x = \dfrac{-7 \pm \sqrt{65}}{8}. \end{array}\right.
\end{aligned}$$

Thử lại thấy các nghiệm trên đều thỏa mãn $$(1)$$.

Vậy phương trình $$(1)$$ có đúng $$3$$ nghiệm $$x = -1$$; $$x = \dfrac{-7 \pm \sqrt{65}}{8}$$.

**Thí dụ 2.** *Giải phương trình*

$$\sqrt[3]{\sqrt{x^2 - 1} + x} - \sqrt[3]{\sqrt{x^2 - 1} - x} = x + 1 \quad (1).$$

**Lời giải.** Điều kiện: $$x^2 - 1 \ge 0 \Leftrightarrow \left[\begin{array}{l} x \le -1 \\ x \ge 1. \end{array}\right.$$ Khi đó:

$$\begin{aligned}
(1) &\Leftrightarrow \left(\sqrt[3]{\sqrt{x^2 - 1} + x} - \sqrt[3]{\sqrt{x^2 - 1} - x}\right)^3 = (x + 1)^3 \\
&\Leftrightarrow 2x - 3\sqrt[3]{\left(\sqrt{x^2 - 1} + x\right)\left(\sqrt{x^2 - 1} - x\right)} \cdot \left(\sqrt[3]{\sqrt{x^2 - 1} + x} - \sqrt[3]{\sqrt{x^2 - 1} - x}\right) = (x + 1)^3 \\
&\Leftrightarrow 2x - 3\sqrt[3]{-1} \cdot \left(\sqrt[3]{\sqrt{x^2 - 1} + x} - \sqrt[3]{\sqrt{x^2 - 1} - x}\right) = (x + 1)^3 \\
&\Leftrightarrow 2x + 3\left(\sqrt[3]{\sqrt{x^2 - 1} + x} - \sqrt[3]{\sqrt{x^2 - 1} - x}\right) = (x + 1)^3 \quad (2).
\end{aligned}$$

Từ $$(1)$$ và $$(2)$$ sử dụng phương pháp thế ta được:

$$\begin{aligned}
2x + 3(x + 1) = (x + 1)^3 &\Leftrightarrow x^3 + 3x^2 - 2x - 2 = 0 \\
&\Leftrightarrow (x - 1)(x^2 + 4x + 2) = 0 \Leftrightarrow \left[\begin{array}{l} x = 1 \\ x = -2 \pm \sqrt{2}. \end{array}\right.
\end{aligned}$$

Từ điều kiện ta loại $$x = -2 + \sqrt{2}$$. Thử lại ta thấy $$x = 1$$ và $$x = -2 - \sqrt{2}$$ là nghiệm của $$(1)$$.

Vậy phương trình $$(1)$$ có đúng $$2$$ nghiệm $$x = 1$$ và $$x = -2 - \sqrt{2}$$.

**Thí dụ 3.** *Giải phương trình*

$$\sqrt[3]{1 + \sqrt{1 + x^3}} + \sqrt[3]{1 - \sqrt{1 + x^3}} = x \quad (1).$$

**Lời giải.** Điều kiện: $$x^3 + 1 \ge 0 \Leftrightarrow x \ge -1$$. Khi đó:

$$\begin{aligned}
(1) &\Leftrightarrow \left(\sqrt[3]{1 + \sqrt{1 + x^3}} + \sqrt[3]{1 - \sqrt{1 + x^3}}\right)^3 = x^3 \\
&\Leftrightarrow 2 + 3\sqrt[3]{\left(1 + \sqrt{1 + x^3}\right)\left(1 - \sqrt{1 + x^3}\right)} \cdot \left(\sqrt[3]{1 + \sqrt{1 + x^3}} + \sqrt[3]{1 - \sqrt{1 + x^3}}\right) = x^3 \\
&\Leftrightarrow 2 + 3\sqrt[3]{-x^3}\left(\sqrt[3]{1 + \sqrt{1 + x^3}} + \sqrt[3]{1 - \sqrt{1 + x^3}}\right) = x^3 \\
&\Leftrightarrow 2 - 3x\left(\sqrt[3]{1 + \sqrt{1 + x^3}} + \sqrt[3]{1 - \sqrt{1 + x^3}}\right) = x^3 \quad (2).
\end{aligned}$$

Từ $$(1)$$ và $$(2)$$ sử dụng phương pháp thế ta được:

$$2 - 3x^2 = x^3 \Leftrightarrow x^3 + 3x^2 - 2 = 0 \Leftrightarrow (x + 1)(x^2 + 2x - 2) = 0 \Leftrightarrow \left[\begin{array}{l} x = -1 \\ x = -1 \pm \sqrt{3}. \end{array}\right.$$

Từ điều kiện ta loại $$x = -1 - \sqrt{3}$$. Thử lại ta thấy $$x = -1$$ không là nghiệm của $$(1)$$, $$x = -1 + \sqrt{3}$$ là nghiệm của $$(1)$$.

Vậy phương trình $$(1)$$ có đúng $$1$$ nghiệm $$x = -1 + \sqrt{3}$$.

**Thí dụ 4.** *Giải phương trình*

$$\sqrt{x^2 + 4x + 3} = x\sqrt[3]{3x^2 + 6} + 1 \quad (1).$$

**Lời giải.** Ta có đẳng thức:

$$x^2 + 4x + 3 + 3x^2 + 6 = 4x^2 + 4x + 9 \Leftrightarrow \left(\sqrt{x^2 + 4x + 3}\right)^2 + \left(\sqrt[3]{3x^2 + 6}\right)^3 = 4x^2 + 4x + 9 \quad (2).$$

Từ $$(1)$$ và $$(2)$$ dùng phương pháp thế ta được:

$$\begin{aligned}
\left(x\sqrt[3]{3x^2 + 6} + 1\right)^2 + \left(\sqrt[3]{3x^2 + 6}\right)^3 &= 4x^2 + 4x + 9 \quad (3) \\
\Leftrightarrow \left(\sqrt[3]{3x^2 + 6}\right)^3 - 8 + x^2\left(\sqrt[3]{3x^2 + 6}\right)^2 - 4x^2 + 2x\sqrt[3]{3x^2 + 6} - 4x &= 0 \\
\Leftrightarrow \left(\sqrt[3]{3x^2 + 6} - 2\right)\left[\left(\sqrt[3]{3x^2 + 6} + 2\right)x^2 + 2x + \left(\sqrt[3]{3x^2 + 6}\right)^2 + 2\sqrt[3]{3x^2 + 6} + 4\right] &= 0.
\end{aligned}$$

Suy ra $$\sqrt[3]{3x^2 + 6} - 2 = 0$$ $$(4)$$ hoặc

$$\left(\sqrt[3]{3x^2 + 6} + 2\right)x^2 + 2x + \left(\sqrt[3]{3x^2 + 6}\right)^2 + 2\sqrt[3]{3x^2 + 6} + 4 = 0 \quad (5).$$

Ta có: $$(4) \Leftrightarrow \sqrt[3]{3x^2 + 6} - 2 = 0 \Leftrightarrow 3x^2 + 6 = 8 \Leftrightarrow x^2 = \dfrac{2}{3} \Leftrightarrow x = \pm\sqrt{\dfrac{2}{3}}$$.

Do $$\sqrt[3]{3x^2 + 6} > 0$$ nên:

$$\left(\sqrt[3]{3x^2 + 6} + 2\right)x^2 + 2x + \left(\sqrt[3]{3x^2 + 6}\right)^2 + 2\sqrt[3]{3x^2 + 6} + 4 > 2x^2 + 2x + 4 = x^2 + (x + 1)^2 + 3 > 0.$$

Suy ra phương trình $$(5)$$ vô nghiệm. Thay $$x = \pm\sqrt{\dfrac{2}{3}}$$ vào phương trình $$(1)$$ ta thấy chỉ $$x = \sqrt{\dfrac{2}{3}}$$ thỏa mãn.

Vậy phương trình $$(1)$$ có đúng $$1$$ nghiệm $$x = \sqrt{\dfrac{2}{3}}$$.

**Thí dụ 5.** *Giải phương trình*

$$\frac{1 + (x^2 - 1)\sqrt{x^3 - 2x^2 + \dfrac{11}{8}}}{\sqrt{x^4 - x^3 + 2x^2 - \dfrac{3}{8}}} = 1 \quad (1).$$

**Lời giải.** Từ phương trình $$(1)$$ suy ra:

$$\sqrt{x^4 - x^3 + 2x^2 - \frac{3}{8}} = 1 + (x^2 - 1)\sqrt{x^3 - 2x^2 + \frac{11}{8}} \quad (2).$$

Ta có đẳng thức:

$$x^4 - x^3 + 2x^2 - \frac{3}{8} + x^3 - 2x^2 + \frac{11}{8} = x^4 + 1 \Leftrightarrow \left(\sqrt{x^4 - x^3 + 2x^2 - \frac{3}{8}}\right)^2 + x^3 - 2x^2 + \frac{11}{8} = x^4 + 1 \quad (3).$$

Từ $$(2)$$ và $$(3)$$ sử dụng phương pháp thế ta được:

$$\begin{aligned}
\left(1 + (x^2 - 1)\sqrt{x^3 - 2x^2 + \frac{11}{8}}\right)^2 + x^3 - 2x^2 + \frac{11}{8} &= x^4 + 1 \\
\Leftrightarrow \left((x^2 - 1)^2 + 1\right)\left(x^3 - 2x^2 + \frac{11}{8}\right) + 2(x^2 - 1)\sqrt{x^3 - 2x^2 + \frac{11}{8}} - x^4 &= 0 \\
\Leftrightarrow \left(\sqrt{x^3 - 2x^2 + \frac{11}{8}} - 1\right)\left[\left((x^2 - 1)^2 + 1\right)\sqrt{x^3 - 2x^2 + \frac{11}{8}} + x^4\right] &= 0.
\end{aligned}$$

Suy ra $$\sqrt{x^3 - 2x^2 + \dfrac{11}{8}} - 1 = 0$$ $$(4)$$ hoặc

$$\left((x^2 - 1)^2 + 1\right)\sqrt{x^3 - 2x^2 + \frac{11}{8}} + x^4 = 0 \quad (5).$$

Ta có:

$$(4) \Leftrightarrow x^3 - 2x^2 + \frac{11}{8} = 1 \Leftrightarrow (2x - 1)(4x^2 - 6x - 3) = 0 \Leftrightarrow \left[\begin{array}{l} x = \dfrac{1}{2} \\ x = \dfrac{3 \pm \sqrt{21}}{4}. \end{array}\right.$$

Dễ thấy $$x = 0$$ không là nghiệm của $$(5)$$. Với $$x \ne 0$$ thì $$x^4 > 0$$, suy ra $$\text{VT}(5) > 0$$, do đó $$(5)$$ vô nghiệm.

Thử lại ta thấy các nghiệm $$x = \dfrac{1}{2}$$ và $$x = \dfrac{3 \pm \sqrt{21}}{4}$$ đều là nghiệm của $$(1)$$. Vậy phương trình $$(1)$$ có đúng $$3$$ nghiệm $$x = \dfrac{1}{2}$$ và $$x = \dfrac{3 \pm \sqrt{21}}{4}$$.

**Thí dụ 6.** *Giải phương trình*

$$\left(\sqrt[3]{2x^3 - 2x}\right)^2 + \left(\sqrt[3]{3x^2 + 5x + 1}\right)^2 - \sqrt[3]{(2x^3 - 2x)(3x^2 + 5x + 1)} = x^2 + x + 1 \quad (1).$$

**Lời giải.** Ta có đẳng thức:

$$2x^3 - 2x + 3x^2 + 5x + 1 = 2x^3 + 3x^2 + 3x + 1 \Leftrightarrow \left(\sqrt[3]{2x^3 - 2x}\right)^3 + \left(\sqrt[3]{3x^2 + 5x + 1}\right)^3 = 2x^3 + 3x^2 + 3x + 1$$

$$\Leftrightarrow \left(\sqrt[3]{2x^3 - 2x} + \sqrt[3]{3x^2 + 5x + 1}\right)\left[\left(\sqrt[3]{2x^3 - 2x}\right)^2 + \left(\sqrt[3]{3x^2 + 5x + 1}\right)^2 - \sqrt[3]{(2x^3 - 2x)(3x^2 + 5x + 1)}\right] = (2x + 1)(x^2 + x + 1) \quad (2).$$

Từ $$(1)$$ và $$(2)$$ sử dụng phương pháp thế ta được:

$$\left(\sqrt[3]{2x^3 - 2x} + \sqrt[3]{3x^2 + 5x + 1}\right)(x^2 + x + 1) = (2x + 1)(x^2 + x + 1) \Leftrightarrow \sqrt[3]{2x^3 - 2x} + \sqrt[3]{3x^2 + 5x + 1} = 2x + 1 \quad (3).$$

Đặt $$\sqrt[3]{2x^3 - 2x} = a$$; $$\sqrt[3]{3x^2 + 5x + 1} = b$$. Từ $$(1)$$ và $$(3)$$ ta có hệ:

$$\begin{cases} a + b = 2x + 1 \\ a^2 + b^2 - ab = x^2 + x + 1 \end{cases}
\Leftrightarrow \begin{cases} a + b = 2x + 1 \\ (a + b)^2 - 3ab = x^2 + x + 1 \end{cases}
\Leftrightarrow \begin{cases} a + b = 2x + 1 \\ (2x + 1)^2 - 3ab = x^2 + x + 1 \end{cases}
\Leftrightarrow \begin{cases} a + b = 2x + 1 \\ ab = x^2 + x. \end{cases}$$

Theo định lí Viète thì $$a, b$$ là nghiệm của phương trình:

$$t^2 - (2x + 1)t + x^2 + x = 0 \Leftrightarrow (t - x)(t - x - 1) = 0 \Leftrightarrow \left[\begin{array}{l} t = x \\ t = x + 1. \end{array}\right.$$

Với $$a = x$$; $$b = x + 1$$ suy ra:

$$\begin{cases} \sqrt[3]{2x^3 - 2x} = x \\ \sqrt[3]{3x^2 + 5x + 1} = x + 1 \end{cases}
\Leftrightarrow \begin{cases} 2x^3 - 2x = x^3 \\ 3x^2 + 5x + 1 = (x + 1)^3 \end{cases}
\Leftrightarrow x(x^2 - 2) = 0 \Leftrightarrow \left[\begin{array}{l} x = 0 \\ x = \pm\sqrt{2}. \end{array}\right.$$

Với $$a = x + 1$$; $$b = x$$ suy ra:

$$\begin{cases} \sqrt[3]{2x^3 - 2x} = x + 1 \\ \sqrt[3]{3x^2 + 5x + 1} = x \end{cases}
\Leftrightarrow \begin{cases} 2x^3 - 2x = (x + 1)^3 \\ 3x^2 + 5x + 1 = x^3 \end{cases}
\Leftrightarrow x^3 - 3x^2 - 5x - 1 = 0 \Leftrightarrow (x + 1)(x^2 - 4x - 1) = 0 \Leftrightarrow x = -1,\; x = 2 \pm \sqrt{5}.$$

Thử lại ta thấy $$6$$ nghiệm tìm được đều là nghiệm của $$(1)$$. Vậy tập nghiệm của phương trình $$(1)$$ là:

$$S = \left\{-1;\; 0;\; -\sqrt{2};\; \sqrt{2};\; 2 - \sqrt{5};\; 2 + \sqrt{5}\right\}.$$

## Bài tập

*Giải các phương trình sau:*

1. $$\sqrt[3]{3x + \sqrt{9x^2 - 8}} + \sqrt[3]{3x - \sqrt{9x^2 - 8}} = x$$.
2. $$\sqrt[3]{2 + \sqrt{4 + x^3}} + \sqrt[3]{2 - \sqrt{4 + x^3}} = x$$.
3. $$\sqrt[3]{2x + \sqrt{4x^2 + x^3}} + \sqrt[3]{2x - \sqrt{4x^2 - x^3}} = x$$.
4. $$\sqrt[3]{8 + \sqrt{64 - x^3}} + \sqrt[3]{8 - \sqrt{64 - x^3}} = x$$.
5. $$\sqrt[3]{2 + \sqrt{4 + \left(\dfrac{17x}{12}\right)^3}} + \sqrt[3]{2 - \sqrt{4 - \left(\dfrac{17x}{12}\right)^3}} = x$$.
6. $$\sqrt[3]{\sqrt{x^2 - 1} + x} - \sqrt[3]{\sqrt{x^2 - 1} - x} = x$$.
7. $$\sqrt[3]{\sqrt{x^2 - 1} + x} - \sqrt[3]{\sqrt{x^2 - 1} - x} = \dfrac{3}{x}$$.
8. $$\sqrt[3]{\sqrt{5x - x^3} + \sqrt{5}x} + \sqrt[3]{\sqrt{5x - x^3} - \sqrt{5}x} = 1$$.
9. $$\sqrt[3]{\sqrt{x^2 + 1} + x} - \sqrt[3]{\sqrt{x^2 + 1} - x} = \sqrt{x^2 + 1}$$.
10. $$\sqrt[3]{\sqrt{x^2 + 1} + x} - \sqrt[3]{\sqrt{x^2 + 1} - x} = \dfrac{\sqrt{x^2 + 1}}{2}$$.
11. $$\sqrt[3]{\sqrt{x^2 + 1} + x} - \sqrt[3]{\sqrt{x^2 + 1} - x} = \dfrac{3}{\sqrt{x^2 + 1}}$$.
12. $$\sqrt[3]{\sqrt{5x^2 - 1} + \sqrt{5}x} + \sqrt[3]{\sqrt{5x^2 - 1} - \sqrt{5}x} = x$$.
13. $$\sqrt{2x^4 - 4x^2 + 3x} + \sqrt{x^4 - x + 1} = (x - 1)^2$$.
14. $$\sqrt{\dfrac{2}{3}x^2 + 2x + \dfrac{5}{3}} = x\sqrt[3]{\dfrac{x^2 + 1}{3}} + 1$$.
15. $$\sqrt{4 - 2x + \dfrac{3}{x^3}} = x\sqrt[3]{2x - \dfrac{2}{x^3}} + 1$$.
16. $$\sqrt{x^2 + 3x + 2} = x\sqrt[3]{3x^2 + x + 7} + 1$$.
17. $$\sqrt{x^4 - x^3 + 4} = (x^2 - 1)\sqrt{x^3 - 3} + 1$$.
18. $$\dfrac{1 + (x^2 - 1)\sqrt{x^3 - 4x^2 + 9}}{\sqrt{x^4 - x^3 + 4x^2 - 8}} = 1$$.
19. $$\dfrac{1 + (x^2 - 1)\sqrt{x^3 + 3x^2 + \dfrac{1}{8}}}{\sqrt{x^4 - x^3 - 3x^2 + \dfrac{7}{8}}} = 1$$.
20. $$\dfrac{\sqrt[3]{\dfrac{x^3 - 3x + (x^2 - 1)\sqrt{x^2 - 4}}{2}} + \sqrt[3]{\dfrac{x^3 - 3x - (x^2 - 1)\sqrt{x^2 - 4}}{2}}}{\sqrt{(x^2 - 7)^2 + 5}} = 1$$.
