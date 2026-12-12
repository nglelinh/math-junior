---
layout: thtt_article
title: "Kĩ thuật tìm nghiệm của phương trình lượng giác có điều kiện"
slug: "08-ki-thuat-tim-nghiem-cua-phuong-trinh-luong-giac-co-dieu-kien"
section: "Diễn đàn dạy học toán"
author: "Phan Tuấn Cộng (GV THPT chuyên Nguyễn Trãi, Hải Dương)"
issue: 389
month: "11"
year: 2009
magazine_pages: "12–14, 28"
pages: "12–14, 28"
lang: vi
permalink: /thtt/389/08-ki-thuat-tim-nghiem-cua-phuong-trinh-luong-giac-co-dieu-kien/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/389/photos/banner-dien-dan.webp' | relative_url }}" alt="Chuyên mục Diễn đàn dạy học toán">
</figure>

*Phương trình (PT) lượng giác có điều kiện (chủ yếu là phương trình có chứa ẩn ở mẫu số hoặc chứa ẩn trong hàm số tang, cotang) là dạng toán cơ bản, hay và khá phức tạp, thường xuyên được đề cập trong các đề thi Tuyển sinh vào Đại học và Cao đẳng. Đối với giáo viên, việc dạy cho học sinh hiểu và có cách diễn đạt rõ cách đối chiếu nghiệm tìm được với điều kiện không hề dễ dàng. Điểm khó khăn cơ bản là số nghiệm của PT lượng giác thường là vô hạn và được biểu diễn dưới dạng họ $\alpha + \dfrac{k2\pi}{n}$ ($k \in \mathbb{Z}, n \in \mathbb{N}^*$). Hơn nữa, cùng một PT lượng giác, nếu dùng các phép biến đổi khác nhau có thể thu được các PT cơ bản khác nhau và từ đó thu được số họ nghiệm cũng như hình thức các họ nghiệm rất khác nhau. Bài viết này giới thiệu với các thầy cô giáo và các em học sinh một số kĩ thuật (phương pháp) đối chiếu điều kiện để kết luận nghiệm của phương trình lượng giác có điều kiện thông qua một số thí dụ cụ thể.*

### 1. Phương pháp biểu diễn điều kiện và nghiệm thông qua cùng một hàm số lượng giác

#### Thí dụ 1
*Giải phương trình*

$$\cos 2x - \tan^2 x = \frac{\cos^2 x - \cos^3 x - 1}{\cos^2 x}. \qquad (1)$$

**Lời giải.** ĐK: $\cos x \ne 0$. Khi đó

$$\begin{aligned}
(1) &\Leftrightarrow 2\cos^2 x - 1 - \tan^2 x = 1 - \cos x - 1 - \tan^2 x \\
&\Leftrightarrow 2\cos^2 x + \cos x - 1 = 0 \Leftrightarrow \left[\begin{array}{l} \cos x = -1 \\ \cos x = \dfrac{1}{2}. \end{array}\right.
\end{aligned}$$

Đối chiếu với ĐK $\cos x \ne 0$ ta thấy cả hai giá trị trên đều thỏa mãn. Vậy PT $(1)$ có nghiệm là

$$x = \pi + 2k\pi; \qquad x = \pm\frac{\pi}{3} + 2k\pi \quad (k \in \mathbb{Z}). \quad \square$$

*Nhận xét.* Trong PT $(1)$, ta đã biến đổi ĐK và nghiệm tìm được thông qua hàm số $y = \cos x$. Từ đó chuyển việc đối chiếu điều kiện của $x$ về đối chiếu điều kiện của $y$ đơn giản hơn nhiều (giống như trong PT đại số).

#### Thí dụ 2
*Giải phương trình*

$$\frac{1}{\cos x} + \frac{1}{\sin 2x} = \frac{2}{\sin 4x}. \qquad (2)$$

**Lời giải.** ĐK:

$$\begin{cases} \cos x \ne 0 \\ \sin 2x \ne 0 \\ \sin 4x \ne 0 \end{cases} \Leftrightarrow \begin{cases} \sin x \ne \pm 1 \\ \sin x \ne 0 \\ \sin x \ne \pm\dfrac{\sqrt{2}}{2}. \end{cases}$$

Khi đó PT $(2) \Leftrightarrow 4\sin x\cos 2x + 2\cos 2x = 2 \Leftrightarrow \sin x(2\sin^2 x + \sin x - 1) = 0 \Leftrightarrow \sin x \in \left\{-1;\; 0;\; \dfrac{1}{2}\right\}$.

Đối chiếu với ĐK, ta chọn được $\sin x = \dfrac{1}{2}$. Vậy PT $(2)$ có nghiệm là

$$x = \frac{\pi}{6} + 2k\pi; \qquad x = \frac{5\pi}{6} + 2k\pi \quad (k \in \mathbb{Z}). \quad \square$$

### 2. Phương pháp sử dụng phép biến đổi lượng giác

#### Thí dụ 3
*Giải phương trình*

$$\tan^4 x + 1 = \frac{(2 - \sin^2 2x)\sin 3x}{\cos^4 x}. \qquad (3)$$

**Lời giải.** ĐK: $\cos x \ne 0 \Leftrightarrow \sin x \ne \pm 1$. Ta có

$$\begin{aligned}
(3) &\Leftrightarrow \sin^4 x + \cos^4 x = (2 - \sin^2 2x)\sin 3x \\
&\Leftrightarrow (2 - \sin^2 2x)(1 - 2\sin 3x) = 0 \\
&\Leftrightarrow \sin 3x = \frac{1}{2} \quad (*) \qquad (\text{do } 2 - \sin^2 2x \ge 1 \text{ với mọi } x) \\
&\Leftrightarrow 3\sin x - 4\sin^3 x = \frac{1}{2}. \qquad (**)
\end{aligned}$$

Thay $\sin x = \pm 1$ vào $(**)$ đều không thỏa mãn nên các nghiệm của $(*)$ chính là nghiệm của PT $(3)$. Vậy nghiệm của PT $(3)$ là

$$x = \frac{\pi}{18} + \frac{2k\pi}{3}; \qquad x = \frac{5\pi}{18} + \frac{2k\pi}{3} \quad (k \in \mathbb{Z}). \quad \square$$

*Nhận xét.* Trong PT $(3)$, ĐK $\cos x \ne 0$ biến đổi thành $\sin x \ne \pm 1$, rồi thay $\sin x = \pm 1$ vào PT $(**)$ đều không thỏa mãn dẫn đến nghiệm của PT $(**)$ chính là nghiệm của PT $(3)$. Như vậy, không cần phải tìm nghiệm cụ thể, ta vẫn có thể đối chiếu được với điều kiện.

### 3. Phương pháp thử trực tiếp

Đối với những PT mà ĐK và nghiệm tìm được khó đưa về cùng một hàm số lượng giác, ta có thể tìm nghiệm cụ thể, rồi thay vào ĐK để kiểm tra lại.

#### Thí dụ 4
*Giải phương trình*

$$\cos 3x\tan 5x = \sin 7x. \qquad (4)$$

**Lời giải.** ĐK: $\cos 5x \ne 0$. Khi đó

$$\text{PT } (4) \Leftrightarrow 2\sin 5x\cos 3x = 2\sin 7x\cos 5x \Leftrightarrow \sin 8x = \sin 12x.$$

Tìm được $x = \dfrac{k\pi}{2}$; $x = \dfrac{\pi}{20} + \dfrac{k\pi}{10}$ ($k \in \mathbb{Z}$).

- Với $x = \dfrac{k\pi}{2}$ thì $\cos 5x = \cos\dfrac{5k\pi}{2} = \cos\dfrac{k\pi}{2} \ne 0 \Leftrightarrow k = 2m$ ($m \in \mathbb{Z}$).
- Với $x = \dfrac{\pi}{20} + \dfrac{k\pi}{10}$ thì $\cos 5x = \cos\left(\dfrac{\pi}{4} + \dfrac{k\pi}{2}\right) \ne 0$.

Vậy PT $(4)$ có nghiệm là $x = m\pi$; $x = \dfrac{\pi}{20} + \dfrac{k\pi}{10}$ ($m, k \in \mathbb{Z}$). $\square$

#### Thí dụ 5
*Giải phương trình*

$$\frac{1}{\tan x + \cot 2x} = \frac{\sqrt{2}(\sin x - \cos x)}{\cot x - 1}. \qquad (5)$$

**Lời giải.** ĐK:

$$\begin{cases} \tan x + \cot 2x \ne 0 \\ \cot x - 1 \ne 0 \end{cases} \Leftrightarrow \begin{cases} \cos x \ne 0 \\ \sin 2x \ne 0 \\ \sin x \ne 0 \\ \sin x - \cos x \ne 0. \end{cases}$$

Khi đó $(5) \Leftrightarrow \sin 2x = -\sqrt{2}\sin x \Leftrightarrow \sin x(2\cos x + \sqrt{2}) = 0 \Leftrightarrow \left[\begin{array}{l} \sin x = 0 \\ \cos x = -\dfrac{\sqrt{2}}{2}. \end{array}\right.$

- Rõ ràng $\sin x = 0$ vi phạm ĐK của bài toán.
- Với $\cos x = -\dfrac{\sqrt{2}}{2} \Leftrightarrow \left[\begin{array}{l} x = x_1 = \dfrac{3\pi}{4} + 2k\pi \\ x = x_2 = -\dfrac{3\pi}{4} + 2k\pi. \end{array}\right.$

Dễ thấy ĐK $\sin x \ne 0, \cos x \ne 0$ thỏa mãn. Thay trực tiếp các nghiệm $x_1, x_2$ vào hệ $\begin{cases} \sin 2x \ne 0 \\ \sin x - \cos x \ne 0, \end{cases}$ ta thấy chỉ có $x_1$ thỏa mãn.

Vậy nghiệm của PT $(5)$ là $x = \dfrac{3\pi}{4} + 2k\pi$. $\square$

### 4. Phương pháp biểu diễn trên đường tròn lượng giác

Ta biểu diễn trên đường tròn những điểm không thỏa mãn ĐK (đánh dấu "x") và những điểm nghiệm tìm được (được đánh dấu "o"). Những điểm đánh dấu "o" mà không trùng với điểm đánh dấu "x" chính là những điểm thỏa mãn ĐK. Phương pháp này có hiệu quả khi số điểm không thỏa mãn ĐK là ít và ở vị trí đặc biệt, đồng thời các phương pháp đã nêu tỏ ra không hiệu quả.

*Nhận xét.* Mỗi cung (hoặc góc) lượng giác được biểu diễn bởi một điểm trên đường tròn lượng giác (quy định gọi tắt là đường tròn).

i) $x = \alpha + 2k\pi$ được biểu diễn trên đường tròn bởi một điểm.  
ii) $x = \alpha + k\pi$ được biểu diễn trên đường tròn bởi hai điểm đối xứng nhau qua gốc $O$.  
iii) $x = \alpha + \dfrac{k2\pi}{3}$ biểu diễn trên đường tròn bởi ba điểm cách đều nhau, tạo thành ba đỉnh một tam giác đều nội tiếp đường tròn.  
*Tổng quát.* $x = \alpha + \dfrac{k2\pi}{n}$ ($n \ge 3$) biểu diễn trên đường tròn bởi $n$ điểm cách đều nhau, tạo thành $n$ đỉnh một đa giác đều nội tiếp đường tròn.

#### Thí dụ 6
*Giải phương trình*

$$\frac{\sin x + \sin 2x + \sin 3x}{\cos x + \cos 2x + \cos 3x} = \sqrt{3}. \qquad (6)$$

**Lời giải.** ĐK: $\cos x + \cos 2x + \cos 3x \ne 0 \Leftrightarrow \begin{cases} x \ne \dfrac{\pi}{4} + \dfrac{k\pi}{2} \\ x \ne \pm\dfrac{2\pi}{3} + 2k\pi. \end{cases}$

Khi đó PT $(6) \Leftrightarrow \tan 2x = \sqrt{3} \Leftrightarrow x = \dfrac{\pi}{6} + \dfrac{n\pi}{2}$ ($n \in \mathbb{Z}$).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/389/figures/fig-08-trig-h1.svg' | relative_url }}" alt="Hình 1 — Biểu diễn nghiệm và điều kiện Thí dụ 6 trên đường tròn lượng giác">
  <figcaption>Hình 1 — Biểu diễn 4 điểm nghiệm ("o") và 6 điểm loại ("x") của PT $(6)$.</figcaption>
</figure>

Trên đường tròn lượng giác: biểu diễn $x = \dfrac{\pi}{6} + \dfrac{n\pi}{2}$ bởi $4$ điểm (đánh dấu "o"); biểu diễn $x = \dfrac{\pi}{4} + \dfrac{k\pi}{2}$ và $x = \pm\dfrac{2\pi}{3} + 2k\pi$ bởi $6$ điểm (đánh dấu "x") (h. 1). Ta thấy có $3$ điểm đánh dấu "o" không trùng với dấu "x". Vậy PT $(6)$ có nghiệm là

$$x = \frac{\pi}{6} + n\pi; \qquad x = \frac{5\pi}{3} + 2n\pi \quad (\text{tức } -\frac{\pi}{3} + 2n\pi). \quad \square$$

#### Thí dụ 7
*Giải phương trình*

$$|\cos x| + \sin 3x = 0. \qquad (7)$$

**Lời giải.**

- Khi $\cos x \ge 0$ thì $(7) \Leftrightarrow \cos x + \sin 3x = 0 \Leftrightarrow \left[\begin{array}{l} x = -\dfrac{\pi}{4} + k\pi \\ x = \dfrac{3\pi}{8} + \dfrac{k\pi}{2}. \end{array}\right. \quad (*)$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/389/figures/fig-08-trig-h2.svg' | relative_url }}" alt="Hình 2 — Biểu diễn (*) khi cos x >= 0">
  <figcaption>Hình 2 — Ba điểm nghiệm nằm bên phải trục $Oy$ ($\cos x \ge 0$).</figcaption>
</figure>

Biểu diễn $(*)$ trên đường tròn lượng giác ta được $6$ điểm đánh dấu "o", trong đó chỉ có $3$ điểm nằm bên phải trục $Oy$ ($\cos x \ge 0$) (h. 2) ứng với

$$x_1 = -\frac{\pi}{4} + 2k\pi; \qquad x_2 = -\frac{\pi}{8} + 2k\pi; \qquad x_3 = \frac{3\pi}{8} + 2k\pi \quad (k \in \mathbb{Z}).$$

- Khi $\cos x < 0$ thì $(7) \Leftrightarrow -\cos x + \sin 3x = 0$ tìm được

$$\left[\begin{array}{l} x = \dfrac{\pi}{4} + k\pi \\ x = \dfrac{\pi}{8} + \dfrac{k\pi}{2}. \end{array}\right. \qquad (**)$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/389/figures/fig-08-trig-h3.svg' | relative_url }}" alt="Hình 3 — Biểu diễn (**) khi cos x < 0">
  <figcaption>Hình 3 — Ba điểm nghiệm nằm bên trái trục $Oy$ ($\cos x < 0$).</figcaption>
</figure>

Biểu diễn $(**)$ trên đường tròn lượng giác ta được $6$ điểm trong đó chỉ có $3$ điểm nằm bên trái trục $Oy$ ($\cos x < 0$) (h. 3) ứng với

$$x_4 = \frac{5\pi}{8} + 2k\pi; \qquad x_5 = \frac{9\pi}{8} + 2k\pi; \qquad x_6 = \frac{5\pi}{4} + 2k\pi.$$

Vậy PT $(7)$ có nghiệm là $x_1, x_2, x_3, x_4, x_5, x_6$ như trên. $\square$

### 5. Phương pháp tổng hợp

Khi từng phương pháp riêng khó thực hiện, ta có thể phối hợp các phương pháp lại để đối chiếu điều kiện với nghiệm tìm được làm cho bài toán đỡ phức tạp hơn.

#### Thí dụ 8
*Giải phương trình*

$$\log_3\left(\sin\frac{x}{2} - \sin x\right) + \log_{\frac{1}{3}}\left(\sin\frac{x}{2} + \cos 2x\right) = 0. \qquad (8)$$

**Lời giải.**

$$\text{PT } (8) \Leftrightarrow \begin{cases} \sin\dfrac{x}{2} - \sin x = \sin\dfrac{x}{2} + \cos 2x & (*) \\ \sin\dfrac{x}{2} - \sin x > 0. & (**) \end{cases}$$

Ta có $(*) \Leftrightarrow 2\sin^2 x - \sin x - 1 = 0 \Leftrightarrow \left[\begin{array}{l} \sin x = 1 \\ \sin x = -\dfrac{1}{2} \end{array}\right. \Leftrightarrow \left[\begin{array}{l} x = x_1 = \dfrac{\pi}{2} + 2k\pi \\ x = x_2 = -\dfrac{\pi}{6} + 2k\pi \\ x = x_3 = \dfrac{7\pi}{6} + 2k\pi. \end{array}\right.$

Nhận thấy:

- $\sin\dfrac{x_1}{2} - \sin x_1 < 0$ (không thỏa mãn $(**)$).
- $\sin\dfrac{x_2}{2} - \sin x_2 = \sin\left(-\dfrac{\pi}{12} + k\pi\right) + \dfrac{1}{2}$. Biểu diễn $\alpha = -\dfrac{\pi}{12} + k\pi$ trên đường tròn lượng giác ta được $2$ điểm đều có $\sin\alpha > -\dfrac{1}{2}$ (h. 4). Do đó $x_2$ thỏa mãn $(**)$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/389/figures/fig-08-trig-h4.svg' | relative_url }}" alt="Hình 4 — Biểu diễn alpha = -pi/12 + k*pi">
  <figcaption>Hình 4 — Cả hai điểm biểu diễn $\alpha = -\dfrac{\pi}{12} + k\pi$ đều có $\sin\alpha > -\dfrac{1}{2}$.</figcaption>
</figure>

- $\sin\dfrac{x_3}{2} - \sin x_3 = \sin\left(\dfrac{7\pi}{12} + k\pi\right) + \dfrac{1}{2}$. Biểu diễn $\beta = \dfrac{7\pi}{12} + k\pi$ trên đường tròn ta được hai điểm (h. 5). Tại điểm $\dfrac{7\pi}{12} + \pi = \dfrac{19\pi}{12}$ không thỏa mãn $\sin\beta > -\dfrac{1}{2}$. Vậy $x_3$ không thỏa mãn ĐK khi $k$ lẻ.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/389/figures/fig-08-trig-h5.svg' | relative_url }}" alt="Hình 5 — Biểu diễn beta = 7*pi/12 + k*pi">
  <figcaption>Hình 5 — Điểm $\dfrac{19\pi}{12}$ bị loại do $\sin\beta \le -\dfrac{1}{2}$.</figcaption>
</figure>

Tóm lại, PT $(8)$ có nghiệm là

$$x = -\frac{\pi}{6} + 2k\pi; \qquad x = \frac{7\pi}{6} + 4n\pi \quad (k, n \in \mathbb{Z}).$$

### BÀI TẬP VẬN DỤNG

Giải các phương trình sau:

1. $2\tan x + \cot 2x = 2\sin 2x + \dfrac{1}{2\sin 2x}$.
2. $\dfrac{3(\sin x + \tan x)}{\tan x - \sin x} - 2\cos x = 2$.
3. $2\sin x + \cot x = 2\sin 2x + 1$.
4. $3\tan^3 x - \tan x + \dfrac{3(1 + \sin x)}{\cos^2 x} - 8\cos^2\left(\dfrac{\pi}{4} - \dfrac{x}{2}\right) = 0$.
5. $2\sin\left(3x + \dfrac{\pi}{4}\right) = \sqrt{1 + 8\sin 2x\cos^2 2x}$.
6. $\dfrac{\sqrt{1 - \cos x} + \sqrt{1 + \cos x}}{\cos x} = 4\sin x$.
