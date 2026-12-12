---
layout: thtt_article
title: "Sử dụng phương pháp hàm số để giải nhanh phương trình mũ – lôgarit"
slug: "08-su-dung-phuong-phap-ham-so-de-giai-nhanh-phuong-trinh-mu-logarit"
section: "Phương pháp giải toán"
author: "Trần Minh Vũ – Nguyễn Vân Trí – Trần Thị Thanh Minh"
issue: 539
month: 5
year: 2022
magazine_pages: "35–42"
pages: "35–42"
lang: vi
permalink: /thtt/539/08-su-dung-phuong-phap-ham-so-de-giai-nhanh-phuong-trinh-mu-logarit/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/539/photos/sec-phuong-phap-giai-toan.webp' | relative_url }}" alt="Chuyên mục Phương pháp giải toán">
</figure>

*TRẦN MINH VŨ (GV THPT Trần Cao Vân, Gia Lai) — NGUYỄN VÂN TRÍ (GV THPT Nguyễn Trường Tộ, Bình Định) — TRẦN THỊ THANH MINH (GV THPT Nguyễn Bỉnh Khiêm, Gia Lai)*

## 1. Định nghĩa và dấu hiệu nhận diện hàm số đơn điệu trên một khoảng

### 1.1. Định nghĩa hàm số đơn điệu
Cho $K$ là một khoảng của $\mathbb{R}$ và hàm số $y = f(x)$ xác định trên $K$:
- $f(x)$ đồng biến (tăng) trên $K$ nếu $\forall x_1, x_2 \in K,\ x_1 < x_2 \Rightarrow f(x_1) < f(x_2)$.
- $f(x)$ nghịch biến (giảm) trên $K$ nếu $\forall x_1, x_2 \in K,\ x_1 < x_2 \Rightarrow f(x_1) > f(x_2)$.

### 1.2. Dấu hiệu nhận diện
1) Dựa vào định nghĩa: Xét $T = \dfrac{f(x_1) - f(x_2)}{x_1 - x_2}$ ($\forall x_1, x_2 \in K, x_1 \ne x_2$); $T > 0$ thì đồng biến, $T < 0$ thì nghịch biến.
2) Dựa vào đạo hàm: Nếu $f'(x) \ge 0,\ \forall x \in K$ (và $f'(x) = 0$ chỉ tại hữu hạn điểm) thì $f$ đồng biến trên $K$; tương tự với $f'(x) \le 0$.

### 1.3. Một số tính chất
1) Tổng các hàm đồng biến (nghịch biến) trên $K$ là hàm đồng biến (nghịch biến) trên $K$.
2) Tích của hai hàm số dương đồng biến (nghịch biến) trên $K$ là hàm đồng biến (nghịch biến) trên $K$.
3) Nếu $f(x)$ đồng biến và dương trên $K$ thì $\sqrt[n]{f(x)}$ đồng biến, còn $\dfrac{1}{f(x)}$ và $-f(x)$ nghịch biến trên $K$.
4) Nếu $f(x)$ nghịch biến và dương trên $K$ thì $\sqrt[n]{f(x)}$ nghịch biến, còn $\dfrac{1}{f(x)}$ và $-f(x)$ đồng biến trên $K$.

## 2. Số nghiệm của hai dạng phương trình

### 2.1. Vế trái là hàm số đơn điệu, vế phải là hằng số
**Định lý 2.1.** *Nếu hàm số $y = f(x)$ đơn điệu trên khoảng $K$ thì phương trình $f(x) = m$ có không quá một nghiệm trên khoảng $K$.*

**Thí dụ 1.** *Tìm các nghiệm của phương trình $7^x = 4^x + 3^x + (2\sqrt{6})^x$.*

**Hướng dẫn giải.** Chia hai vế cho $7^x$: $1 = \left(\dfrac{4}{7}\right)^x + \left(\dfrac{3}{7}\right)^x + \left(\dfrac{2\sqrt{6}}{7}\right)^x$. Vế phải là tổng các hàm nghịch biến, vế trái là hằng số, nên phương trình có tối đa một nghiệm. Nhẩm thấy $x = 2$ là nghiệm duy nhất.

### 2.2. Vế trái là hàm số đơn điệu tăng, vế phải là hàm số đơn điệu giảm
**Định lý 2.2.** *Nếu $y = f(x)$ đơn điệu tăng trên $K$ và $y = g(x)$ đơn điệu giảm trên $K$ thì $f(x) = g(x)$ có nhiều nhất một nghiệm trên $K$.*

**Thí dụ 2.** *Tìm tất cả các nghiệm của phương trình $4^x = 7 - 3x$.*

**Hướng dẫn giải.** Vế trái đồng biến, vế phải nghịch biến trên $\mathbb{R}$, nên $x = 1$ là nghiệm duy nhất.

## 3. Kỹ thuật đưa phương trình về sử dụng hàm số để giải

### 3.1. Chỉ xuất hiện hàm đa thức
Cần biến đổi đưa về $f(u) = f(t)$ với $f$ đơn điệu.

**Thí dụ 3.** *Tìm tất cả các giá trị thực của tham số $m$ để phương trình $e^{3m} + e^m = 2\big(x + \sqrt{1 - x^2}\big)\big(1 + x\sqrt{1 - x^2}\big)$ có nghiệm.*

**Hướng dẫn giải.** Điều kiện $x \in [-1; 1]$. Đặt $y = x + \sqrt{1 - x^2} \in [-1; \sqrt{2}]$, có $x\sqrt{1 - x^2} = \dfrac{y^2 - 1}{2}$. Phương trình trở thành $e^{3m} + e^m = y^3 + y$.
Xét $f(u) = u^3 + u$ đồng biến trên $\mathbb{R}$, suy ra $e^m = y$. Phương trình có nghiệm $\Leftrightarrow -1 \le e^m \le \sqrt{2} \Leftrightarrow m \le \ln\sqrt{2}$.

**Thí dụ 4.** *Có bao nhiêu giá trị nguyên dương của tham số $m$ nhỏ hơn $2022$ để phương trình $m + \sqrt{m + 2^x} = 2^{2x}$ có nghiệm thực?*

**Hướng dẫn giải.** Viết lại $m + 2^x + \sqrt{m + 2^x} = 2^x + 2^{2x}$. Với $f(t) = t^2 + t$ đồng biến trên $(0; +\infty)$, ta có $\sqrt{2^x + m} = 2^x \Leftrightarrow m = 2^{2x} - 2^x$. Đặt $a = 2^x > 0$, $\min_{(0; +\infty)}(a^2 - a) = -\dfrac{1}{4}$, nên phương trình có nghiệm khi $m \ge -\dfrac{1}{4}$. Có $2021$ giá trị nguyên dương $m < 2022$.

### 3.2. Chỉ xuất hiện hàm số mũ và đa thức
Cần biến đổi về $a^u + f(u) = a^t + f(t)$ ($f$ tăng nếu $a > 1$, giảm nếu $0 < a < 1$).

**Thí dụ 5.** *Cho phương trình $2^{x^3 + x^2 - 2x + m} - 2^{x^2 + x} + x^3 - 3x + m = 0$. Tìm $m$ để phương trình có ba nghiệm phân biệt.*

**Hướng dẫn giải.** Viết lại $2^{x^3 + x^2 - 2x + m} + (x^3 + x^2 - 2x + m) = 2^{x^2 + x} + (x^2 + x)$. Vì $f(t) = 2^t + t$ đồng biến trên $\mathbb{R}$, suy ra $x^3 + x^2 - 2x + m = x^2 + x \Leftrightarrow m = -x^3 + 3x$. Khảo sát $h(x) = -x^3 + 3x$, phương trình có $3$ nghiệm phân biệt khi và chỉ khi $-2 < m < 2$.

**Thí dụ 6.** *Giải phương trình $\left(\dfrac{1}{16}\right)^{\cos^3 x} - \left(\dfrac{1}{8}\right)^{\cos x} = \cos 3x$.*

**Hướng dẫn giải.** Biến đổi về $3\cos x - \left(\dfrac{1}{2}\right)^{3\cos x} = 4\cos^3 x - \left(\dfrac{1}{2}\right)^{4\cos^3 x}$. Vì $f(t) = t - \left(\dfrac{1}{2}\right)^t$ đồng biến trên $\mathbb{R}$, suy ra $4\cos^3 x - 3\cos x = 0 \Leftrightarrow \cos 3x = 0 \Leftrightarrow x = \dfrac{\pi}{6} + k\dfrac{\pi}{3}$ ($k \in \mathbb{Z}$).

**Thí dụ 7.** *Có bao nhiêu giá trị nguyên của tham số $m \in [-10; 10]$ để tồn tại đúng bốn cặp số $(x; y)$ thỏa mãn $e^{2x + y + 1} - e^{3x + 2y} = x + y - 1$ đồng thời $4^{x^2 + 2y - 1} - m \cdot 2^{x^2 + 2y} + 3m - 2 = 0$?*

**Hướng dẫn giải.** Phương trình đầu tương đương $e^{2x + y + 1} + (2x + y + 1) = e^{3x + 2y} + (3x + 2y) \Leftrightarrow y = 1 - x$. Thay vào phương trình thứ hai: $2^{2(x - 1)^2} - 2m \cdot 2^{(x - 1)^2} + 3m - 2 = 0$. Đặt $t = 2^{(x - 1)^2} \ge 1$, được $m = \dfrac{t^2 - 2}{2t - 3}$ ($t \ne \dfrac{3}{2}$). Khảo sát $f(t) = \dfrac{t^2 - 2}{2t - 3}$ trên $[1; +\infty) \setminus \left\{\dfrac{3}{2}\right\}$ với $f'(t) = 0 \Leftrightarrow t \in \{1; 2\}$: mỗi nghiệm $t > 1$ cho hai giá trị $x$ (tương ứng hai cặp $(x; y)$), nên để có đúng $4$ cặp $(x; y)$ cần có đúng $2$ nghiệm $t > 1 \Leftrightarrow m > 2$. Với $m \in [-10; 10] \cap \mathbb{Z}$, có $8$ giá trị.

**Thí dụ 8.** *Tìm tất cả các giá trị của tham số $m$ để phương trình $(x^4 + 1)3^{x^4 - (x + m)^2} = x^2 + 2mx + m^2 + 1$ có bốn nghiệm phân biệt.*

**Hướng dẫn giải.** Viết lại $(x^4 + 1)3^{x^4} = \big[(x + m)^2 + 1\big]3^{(x + m)^2}$. Vì $f(t) = (t + 1)3^t$ đồng biến trên $[0; +\infty)$, ta được $x^4 = (x + m)^2 \Leftrightarrow \left[\begin{aligned} &x^2 - x - m = 0 \ (1) \\ &x^2 + x + m = 0 \ (2). \end{aligned}\right.$
Để có $4$ nghiệm phân biệt: $\Delta_1 = 1 + 4m > 0$, $\Delta_2 = 1 - 4m > 0$ và hai phương trình không có nghiệm chung ($m \ne 0$). Vậy $m \in \left(-\dfrac{1}{4}; \dfrac{1}{4}\right) \setminus \{0\}$.

### 3.3. Chỉ xuất hiện hàm số lôgarit và đa thức
Cần biến đổi về $\log_a u + f(u) = \log_a t + f(t)$.

**Thí dụ 9.** *Tìm nghiệm của phương trình $\log_7\left(\dfrac{4x^2 - 4x + 1}{2x}\right) + 4x^2 + 1 = 6x$.*

**Hướng dẫn giải.** Điều kiện $x > 0,\ x \ne \dfrac{1}{2}$. Viết lại $\log_7(4x^2 - 4x + 1) + (4x^2 - 4x + 1) = \log_7(2x) + 2x$. Do $f(t) = \log_7 t + t$ đồng biến trên $(0; +\infty)$, ta có $4x^2 - 4x + 1 = 2x \Leftrightarrow 4x^2 - 6x + 1 = 0 \Leftrightarrow x = \dfrac{3 \pm \sqrt{5}}{4}$ (thỏa mãn).

**Thí dụ 10.** *Giải phương trình $\ln\dfrac{x^2 + 3x + 4}{-x + 2} + x^2 + 4x + 2 = 0$.*

**Hướng dẫn giải.** Điều kiện $x < 2$. Biến đổi về $\ln(x^2 + 3x + 4) + x^2 + 3x + 4 = \ln(-x + 2) + (-x + 2) \Leftrightarrow x^2 + 3x + 4 = -x + 2 \Leftrightarrow x = -2 \pm \sqrt{2}$ (thỏa mãn).

**Thí dụ 11.** *Giải phương trình $\log_2\left(\dfrac{x^2 + 2}{2x + 5}\right) = -x^2 + 4x + 9$.*

**Hướng dẫn giải.** Điều kiện $x > -\dfrac{5}{2}$. Tách $1 = \log_2 2$: $\log_2\left(\dfrac{x^2 + 2}{2(2x + 5)}\right) = -x^2 + 4x + 8 \Leftrightarrow \log_2(x^2 + 2) + (x^2 + 2) = \log_2(4x + 10) + (4x + 10) \Leftrightarrow x^2 + 2 = 4x + 10 \Leftrightarrow x = 2 \pm 2\sqrt{3}$ (thỏa mãn).

**Thí dụ 12.** *Giải phương trình $\log_2\dfrac{x^2 + 3x + 2}{3x^2 - 5x + 8} = x^2 - 4x + 3$.*

**Hướng dẫn giải.** Điều kiện $x < -2$ hoặc $x > -1$. Vì $x^2 - 4x + 3 = \dfrac{1}{2}\big[(3x^2 - 5x + 8) - (x^2 + 3x + 2)\big]$, đưa về $\log_2(x^2 + 3x + 2) + \dfrac{1}{2}(x^2 + 3x + 2) = \log_2(3x^2 - 5x + 8) + \dfrac{1}{2}(3x^2 - 5x + 8) \Leftrightarrow 2x^2 - 8x + 6 = 0 \Leftrightarrow x = 1$ hoặc $x = 3$ (thỏa mãn).

**Thí dụ 13.** *Tìm điều kiện của tham số $m$ để phương trình $\log_2\left(\dfrac{3x^2 - 2x + 3}{x^2 + m^2}\right) = -x^2 + 2x + 2m^2 - 2$ luôn có nghiệm.*

**Hướng dẫn giải.** Điều kiện $x^2 + m^2 > 0$. Viết lại $\log_2(3x^2 - 2x + 3) + (3x^2 - 2x + 3) = \log_2\big[2(x^2 + m^2)\big] + 2(x^2 + m^2) \Leftrightarrow 3x^2 - 2x + 3 = 2(x^2 + m^2) \Leftrightarrow x^2 - 2x + 3 = 2m^2$. Phương trình có nghiệm $\Leftrightarrow 2m^2 \ge 2 \Leftrightarrow |m| \ge 1$.

**Thí dụ 14.** *Cho $a, b > 0$ thỏa mãn $\log_5\left(\dfrac{4a + 2b + 5}{a + b}\right) = a + 3b - 4$. Tìm giá trị nhỏ nhất của $T = a^2 + b^2$.*

**Hướng dẫn giải.** Biến đổi về $\log_5(4a + 2b + 5) + (4a + 2b + 5) = \log_5\big[5(a + b)\big] + 5(a + b) \Leftrightarrow 4a + 2b + 5 = 5(a + b) \Leftrightarrow a + 3b = 5$.
Áp dụng Cauchy–Schwarz: $25 = (a + 3b)^2 \le (1^2 + 3^2)(a^2 + b^2) \Rightarrow T \ge \dfrac{5}{2}$, đạt tại $a = \dfrac{1}{2},\ b = \dfrac{3}{2}$.

**Thí dụ 15.** *Có bao nhiêu số nguyên $m$ để phương trình $\log_2\dfrac{3x^2 + 3x + m + 1}{2x^2 - x + 1} = x^2 - 5x + 2 - m$ có hai nghiệm phân biệt lớn hơn $1$?*

**Hướng dẫn giải.** Trừ $1$ hai vế: $\log_2(3x^2 + 3x + m + 1) + (3x^2 + 3x + m + 1) = \log_2(4x^2 - 2x + 2) + (4x^2 - 2x + 2) \Leftrightarrow x^2 - 5x = m - 1$. Khảo sát $g(x) = x^2 - 5x$ với $x > 1$: phương trình có hai nghiệm phân biệt lớn hơn $1 \Leftrightarrow -\dfrac{25}{4} < m - 1 < -4 \Leftrightarrow -\dfrac{21}{4} < m < -3$. Vì $m \in \mathbb{Z}$ nên $m \in \{-5; -4\}$.

### 3.4. Xuất hiện cả mũ và lôgarit
Cần biến đổi về $\log_a t + b^{f(t)} = \log_a u + b^{f(u)}$, thường kết hợp $t = a^{\log_a t}$.

**Thí dụ 16.** *Giải phương trình $\log_2\left(\dfrac{2x^2 + 1}{2x}\right) + 2^{x + \frac{1}{2x}} = 5$.*

**Hướng dẫn giải.** Điều kiện $x > 0$. Đặt $t = x + \dfrac{1}{2x} > 0$, phương trình trở thành $\log_2 t + 2^t = 5$, có nghiệm duy nhất $t = 2$. Suy ra $2x^2 - 4x + 1 = 0 \Leftrightarrow x = \dfrac{2 \pm \sqrt{2}}{2}$ (thỏa mãn).

**Thí dụ 17.** *Trong hệ tọa độ $Oxy$, cho điểm $M(x; y)$ với $x, y \in \mathbb{Z}$; $-6 < x < 6$; $y \ne 0$ thỏa mãn $3^{9y^2} - \dfrac{3^{36}}{3^{x^2}} + 2 = \log_3\left(\dfrac{36 - x^2}{y^2}\right)$. Hỏi có bao nhiêu điểm $M$ thỏa mãn?*

**Hướng dẫn giải.** Biến đổi về $3^{9y^2} + \log_3(9y^2) = 3^{36 - x^2} + \log_3(36 - x^2) \Leftrightarrow 9y^2 = 36 - x^2 \Leftrightarrow x^2 + 9y^2 = 36$. Suy ra $3 \mid x$, kết hợp $-6 < x < 6,\ y \ne 0$ chỉ nhận $x = 0, y = \pm 2$. Có $2$ điểm $M_1(0; 2), M_2(0; -2)$.

**Thí dụ 18.** *Cho phương trình $5^x + m = \log_5(x - m)$. Có bao nhiêu giá trị nguyên của $m \in (-20; 20)$ để phương trình có nghiệm?*

**Hướng dẫn giải.** Đặt $t = 5^x + m$, ta được hệ đối xứng $\begin{cases} t = 5^x + m \\ x = 5^t + m \end{cases} \Rightarrow x + 5^x = t + 5^t \Leftrightarrow x = t \Leftrightarrow x - 5^x = m$. Khảo sát $y = x - 5^x$, đạt cực đại tại $x_0 = \log_5\left(\dfrac{1}{\ln 5}\right)$ với $y(x_0) \in (-1; 0)$. Vậy $m \in \{-19; -18; \dots; -1\}$, có $19$ giá trị.

**Thí dụ 19.** *Tìm các giá trị nguyên của tham số $m$ để phương trình $2^{x - 1} = \log_4(x + 2m) + m$ có nghiệm trong khoảng $(-3; 3)$.*

**Hướng dẫn giải.** Điều kiện $x + 2m > 0$. Viết lại $2^x + x = \log_2(x + 2m) + 2^{\log_2(x + 2m)} \Leftrightarrow x = \log_2(x + 2m) \Leftrightarrow 2m = 2^x - x$. Khảo sát $g(x) = 2^x - x$ trên $(-3; 3)$: cực tiểu tại $x_0 = \log_2\left(\dfrac{1}{\ln 2}\right)$ với $\dfrac{1}{2}g(x_0) \approx 0{,}456$, $g(-3) = \dfrac{25}{8}$, $g(3) = 5$. Phương trình có nghiệm khi $\dfrac{1}{2}g(x_0) \le m < \dfrac{5}{2}$ *(bản in ghi $5 > m \ge 0{,}456 \Rightarrow m \in \{1; 2; 3; 4\}$)*.

**Thí dụ 20.** *Tìm tất cả các giá trị thực của tham số $m$ để phương trình $3^{x^2 - 3|x - m|} = \log_{x^2 + 3}(3|x - m| + 3)$ có nghiệm.*

**Hướng dẫn giải.** Biến đổi về $3^{x^2 + 3}\log_3(x^2 + 3) = 3^{3|x - m| + 3}\log_3(3|x - m| + 3)$. Vì $f(t) = 3^t\log_3 t$ đồng biến trên $[3; +\infty)$, ta có $x^2 = 3|x - m|$. Xét hai trường hợp $x \ge m$ (có nghiệm khi $m \le \dfrac{3}{4}$) và $x < m$ (có nghiệm khi $m \ge -\dfrac{3}{4}$). Kết hợp hai trường hợp, phương trình luôn có nghiệm với mọi $m \in \mathbb{R}$.

## Các bài tập áp dụng

1. Cho phương trình $e^{m\sin x - \cos x} - e^{2(1 - \cos x)} = 2 - \cos x - m\sin x$ $(*)$. Tìm tổng tất cả các giá trị nguyên của $m \in (-5; 10)$ để phương trình $(*)$ có nghiệm.
2. Tìm tất cả các nghiệm thuộc khoảng $(0; \pi)$ của phương trình $2020^{\sin^2 x} - 2020^{\cos^2 x} = \cos 2x$.
3. Cho $0 \le x \le 2020$ và $\log_2(2x + 2) + x - 3y = 8^y$. Có bao nhiêu cặp $(x; y)$ nguyên thỏa mãn các điều kiện trên?
4. Tìm tổng tất cả các giá trị của tham số $m$ để phương trình $3^{x^2 - 2x + 1 - 2|x - m|} = \log_{x^2 - 2x + 3}(2|x - m| + 2)$ có đúng ba nghiệm phân biệt.
5. Có bao nhiêu số nguyên $a$ ($a \ge 1$) sao cho tồn tại số thực $x$ thỏa mãn $(a^{\ln x} + 5)^{\ln a} = x - 5$?
6. Có bao nhiêu số nguyên dương $x \le 2021$ sao cho tồn tại số nguyên $y$ thỏa mãn $x(2^y + y - 1) = 2 - \log_2 x^x$?
7. Tìm tất cả các giá trị nguyên của tham số $m \le 10$ để phương trình $3^{1 + \sqrt{1 - x^2}} + (2m + 1) \cdot 3^{-1 - \sqrt{1 - x^2}} - m - 2 = 0$ có nghiệm thực.
8. Có bao nhiêu giá trị nguyên dương của tham số $m$ để phương trình $\log_2\dfrac{x^2 - 2mx + 2m - 5}{2} + x^2 - 2mx + 2m - 7 = 0$ có hai nghiệm trái dấu?
9. Tìm tất cả các giá trị nguyên dương của tham số $m$ để phương trình $4^{x^2 + (m - 3)x} - 2^{x^2 - 2(m - 3)x - m} + \dfrac{1}{4}x^2 + (m - 3)x + \dfrac{m}{4} = 0$ có $2$ nghiệm dương phân biệt.
