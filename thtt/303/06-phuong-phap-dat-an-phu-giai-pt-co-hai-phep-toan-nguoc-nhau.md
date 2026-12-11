---
layout: thtt_article
title: "Phương pháp đặt ẩn phụ để giải phương trình có hai phép toán ngược nhau"
slug: "06-phuong-phap-dat-an-phu-giai-pt-co-hai-phep-toan-nguoc-nhau"
section: "Tìm hiểu sâu thêm toán học sơ cấp"
author: "Phạm Quốc Phong (GV THPT Hồng Lĩnh, Hà Tĩnh)"
issue: 303
month: "09"
year: 2002
magazine_pages: "9–11"
pages: "9–11"
lang: vi
permalink: /thtt/303/06-phuong-phap-dat-an-phu-giai-pt-co-hai-phep-toan-nguoc-nhau/
---

Một trong những bí quyết thành công khi giải phương trình (PT) là việc đặt ẩn phụ. Tuy nhiên với mỗi loại phương trình nên chọn ẩn phụ nào là hợp lí để giải được phương trình là câu hỏi không dễ trả lời. Bài này giới thiệu phương pháp chọn ẩn phụ để giải một số phương trình có hai phép toán ngược nhau.

## I. Phương trình mũ và lôgarit

**Bài toán 1.** *Giải phương trình:*
$$7^{x-1} = 1 + 2\log_7(6x - 5)^3 \qquad (1)$$

**Lời giải.** Điều kiện để PT có nghĩa: $6x - 5 > 0$. Đặt ẩn phụ $y - 1 = \log_7(6x - 5) \implies 7^{y-1} = 6x - 5\;(2)$.

Lúc đó PT $(1)$ trở thành $7^{x-1} = 6y - 5\;(3)$.

Trừ theo từng vế của $(2)$ và $(3)$ ta được:
$$7^{y-1} - 7^{x-1} = 6x - 6y \iff 7^{x-1} + 6(x - 1) = 7^{y-1} + 6(y - 1) \qquad (4)$$
Hàm số $f(t) = 7^t + 6t$ có $f'(t) = 7^t \cdot \ln 7 + 6 > 0$ nên đồng biến trên $\mathbb{R}$, do đó $(4) \iff x = y$.

Theo cách đặt ẩn phụ từ $(2)$ có $7^{x-1} = 6x - 5 \iff 7^{x-1} - 6(x - 1) + 1 = 0\;(5)$. Hàm số $g(t) = 7^t - 6t - 1$ có $g'(t) = 7^t \ln 7 - 6$ và $g'(t) = 0$ có nghiệm $t_0 = \log_7 6 - \log_7 \ln 7$. Hàm số $g(t)$ nghịch biến trong khoảng $(-\infty; t_0)$ và đồng biến trong khoảng $(t_0; +\infty)$ nên $g(t)$ không có quá $2$ nghiệm. Dễ thấy $t_1 = 0$ và $t_2 = 1$ là hai nghiệm của $g(t) \implies$ PT $(5)$ có $2$ nghiệm $x_1 = 1$ và $x_2 = 2$. Hai nghiệm này thỏa mãn điều kiện của PT $(1)$ nên PT $(1)$ có $2$ nghiệm $x_1 = 1$ và $x_2 = 2$.

Vì sao chọn ẩn phụ như trên? Ta hãy xét:

**Bài toán tổng quát.** *Giải phương trình:*
$$s^{ax+b} = r\log_s(ux + v) + dx + e \qquad \text{(I)}$$
*với $a \ne 0,\; u \ne 0,\; 0 < s \ne 1$.*

**Phương pháp giải.** Điều kiện để PT có nghĩa: $ux + v > 0$. Đặt ẩn phụ $ay + b = \log_s(ux + v) \iff s^{ay+b} = ux + v\;(6)$. Lúc đó PT (I) trở thành:
$$s^{ax+b} = ary + dx + br + e \qquad (7)$$
Giả sử các điều kiện sau được thỏa mãn:
$$u = ar + d \quad \text{và} \quad v = br + e$$
hay là: với $b = 0$ thì $v = e$; với $b \ne 0$ thì $r = \dfrac{u - d}{a} = \dfrac{v - e}{b}$.

Lúc đó hệ PT $(6), (7)$ trở thành hệ PT:
$$\begin{cases} s^{ay+b} = ux + v & (6) \\ s^{ax+b} = ary + (u - ar)x + v & (8) \end{cases}$$
Trừ theo từng vế của $(6)$ và $(8)$ và rút gọn ta được:
$$s^{ax+b} + arx = s^{ay+b} + ary \qquad (9)$$
Nếu hàm số $f(x) = s^{ax+b} + arx$ là đơn điệu trên $\mathbb{R}$ (nghĩa là $s > 1$ và $ar > 0$ hoặc $0 < s < 1$ và $ar < 0$) thì $(9) \iff x = y$. Theo cách đặt ẩn phụ từ $(6)$ có $s^{ax+b} - ux - v = 0$. Khảo sát sự biến thiên của hàm số $g(x) = s^{ax+b} - ux - v$ để biết số các nghiệm của $g(x) = 0$ rồi tìm các nghiệm đó.

**Bài toán 2.** *Giải phương trình:*
$$\left(\frac{1}{2}\right)^{2\sin^2 x} + \sin\frac{\pi}{6} = \cos 2x + \log_4(4\cos^3 x - \cos 6x - 1) \qquad (10)$$

*Hướng dẫn giải.* Điều kiện: $3\cos 2x \ge 1$.
$$(10) \iff 2 \cdot 2^{\cos 2x - 1} + 1 = 2\cos 2x + (\log_2 4)\log_4(3\cos 2x - 1).$$
Đặt ẩn phụ $z = \cos 2x$ có PT $2^z + 1 = 2z + \log_2(3z - 1)\;(11)$. Đặt ẩn phụ $y = \log_2(3z - 1) \iff 2^y = 3z - 1\;(12)$. Lúc đó PT $(11)$ trở thành $2^z = 2z + y - 1\;(13)$. Trừ theo từng vế của $(12)$ và $(13)$ rồi lập luận tương tự cách giải PT $(4)$.

## II. Phương trình $f(f(x)) = x$

**Bài toán tổng quát.** *Giải phương trình $f(f(x)) = x\;\text{(II)}$, trong đó $f(x)$ là hàm đồng biến trên tập xác định $D_x \subset \mathbb{R}$.*

**Phương pháp giải.** Đặt ẩn phụ $y = f(x)$ thì (II) trở thành $x = f(y)$. Vì $y = f(x)$ là hàm đồng biến nên $x = f(y)$ cũng là hàm đồng biến trên tập xác định $D_y \subset \mathbb{R}$.

Giả sử có điều kiện $D_x = D_y$ thì từ hệ PT $y = f(x)$ và $x = f(y)$ có $y - x = f(x) - f(y) \iff f(x) + x = f(y) + y\;(1)$. Vì $f(x)$ và $x$ đều là hàm đồng biến nên $f(x) + x$ cũng là hàm đồng biến trên $D_x = D_y$, do đó $(1) \iff x = y$. Theo cách đặt ẩn phụ ta có $f(x) = x$. Từ đó khảo sát sự biến thiên của hàm số $g(x) = f(x) - x$ để biết số các nghiệm của PT $g(x) = 0$, rồi tìm các nghiệm đó.

**Bài toán 3.** *Giải phương trình $\log_2\left(3\log_2(3x - 1) - 1\right) = x\;(1)$.*

*Hướng dẫn giải.* Điều kiện: $3x - 1 > 0$. Đặt ẩn phụ $y = \log_2(3x - 1) \iff 2^y = 3x - 1\;(2)$. PT $(1)$ trở thành $2^x = 3y - 1\;(3)$. Trừ theo từng vế của $(2), (3)$ và rút gọn được $2^x + 3x = 2^y + 3y$. Tiếp tục giải tương tự PT $(4)$ mục I.

## III. Phương trình chứa căn bậc 2 và lũy thừa bậc 2

**Bài toán tổng quát.** *Giải phương trình $\sqrt{ax + b} = r(ux + v)^2 + dx + e\;\text{(III)}$ với $a \ne 0,\; u \ne 0,\; r \ne 0$.*

**Phương pháp giải.** Điều kiện để PT có nghĩa: $ax + b \ge 0$. Đặt ẩn phụ $uy + v = \sqrt{ax + b} \iff (uy + v)^2 = ax + b\;(1)$ với điều kiện $uy + v \ge 0$. Lúc đó (III) trở thành $r(ux + v)^2 = uy - dx + v - e\;(2)$.

Giả sử các điều kiện sau được thỏa mãn: $u = ar + d$ và $v = br + e$. Lúc đó hệ PT $(1), (2)$ trở thành hệ PT:
$$\begin{cases} r(uy + v)^2 = arx + br & (3) \\ r(ux + v)^2 = uy + (ar - u)x + br & (4) \end{cases}$$
Trừ theo từng vế của $(3)$ và $(4)$ được:
$$r(uy + v)^2 - r(ux + v)^2 = ux - uy \iff ru(y - x)(uy + ux + 2v) = u(x - y)$$
$$\iff u(y - x)(ruy + rux + 2rv + 1) = 0 \qquad (5)$$
Xét $2$ trường hợp:
- a) Với $x = y$. Theo cách đặt ẩn phụ từ $(1)$ có $(ux + v)^2 = ax + b$. Đây là PT bậc $2$ ẩn $x$ nên giải được.
- b) Với $x \ne y$ thì từ $(5)$ có $uy = -ux - 2v - \dfrac{1}{r}$. Thay vào PT $(1)$ dẫn đến PT bậc $2$ ẩn $x$ nên giải được.

**Bài toán 4.** *Giải phương trình $\sqrt{2x + 15} = 32x^2 + 32x - 20\;(6)$.*

**Lời giải.** Điều kiện $2x + 15 \ge 0$. $(6) \iff \sqrt{2x + 15} = 2(4x + 2)^2 - 28\;(7)$.

Đặt ẩn phụ $4y + 2 = \sqrt{2x + 15} \iff (4y + 2)^2 = 2x + 15\;(8)$ với điều kiện $4y + 2 \ge 0$.

Lúc đó PT $(7)$ trở thành $(4x + 2)^2 = 2y + 15\;(9)$. Trừ theo từng vế của $(8), (9)$ và rút gọn được $(x - y)(8x + 8y + 9) = 0$. Xét $2$ trường hợp:

a) Với $x = y$. Thay vào $(8)$ và rút gọn được $16x^2 + 14x - 11 = 0$. Giải PT này được $2$ nghiệm $x = \dfrac{1}{2},\; x = \dfrac{-11}{8}$. So sánh với điều kiện của $x$ và $y$ chỉ có nghiệm $x = \dfrac{1}{2}$ thỏa mãn.

b) Với $8x + 8y + 9 = 0$. Thay $8y = -8x - 9$ vào $(8)$ và rút gọn được $64x^2 + 72x - 35 = 0$. Giải PT này được $2$ nghiệm $x = \dfrac{-9 \pm \sqrt{221}}{16}$. So sánh với điều kiện của $x$ và $y$ chỉ có nghiệm $x = \dfrac{-9 - \sqrt{221}}{16}$ thỏa mãn. Vậy PT $(6)$ có $2$ nghiệm là $x_1 = \dfrac{1}{2}$ và $x_2 = \dfrac{-9 - \sqrt{221}}{16}$.

**Bài toán 5.** *Giải phương trình $\sqrt{3x + 1} = -4x^2 + 13x - 5\;(10)$.*

**Lời giải.** Điều kiện $3x + 1 \ge 0$. $(10) \iff \sqrt{3x + 1} = -(2x - 3)^2 + x + 4\;(11)$.

Đặt ẩn phụ $-2y + 3 = \sqrt{3x + 1} \iff (-2y + 3)^2 = 3x + 1\;(12)$ với điều kiện $-2y + 3 \ge 0$. Lúc đó PT $(11)$ trở thành $(2x - 3)^2 = 2y + x + 1\;(13)$.

Trừ theo từng vế của $(12), (13)$ và rút gọn được $(x - y)(2x + 2y - 5) = 0$. Xét $2$ trường hợp:

a) Với $x = y$. Thay vào $(12)$ và rút gọn được $4x^2 - 15x + 8 = 0$. Giải PT này được $2$ nghiệm $x = \dfrac{15 \pm \sqrt{97}}{8}$. So sánh với điều kiện của $x$ và $y$ chỉ có nghiệm $x_1 = \dfrac{15 - \sqrt{97}}{8}$ thỏa mãn.

b) Với $2x + 2y - 5 = 0$. Thay $-2y = 2x - 5$ vào $(12)$ và rút gọn được $4x^2 - 11x + 3 = 0$. Giải PT này được $2$ nghiệm $x = \dfrac{11 \pm \sqrt{73}}{8}$. So sánh với điều kiện của $x$ và $y$ chỉ có nghiệm $x_2 = \dfrac{11 - \sqrt{73}}{8}$ thỏa mãn. Vậy PT $(10)$ có $2$ nghiệm $x_1$ và $x_2$ như trên.

## IV. Phương trình chứa căn bậc 3 và lũy thừa bậc 3

**Bài toán tổng quát.** *Giải phương trình $\sqrt[3]{ax + b} = r(ux + v)^3 + dx + e\;\text{(IV)}$.*

**Phương pháp giải.** Đặt ẩn phụ $uy + v = \sqrt[3]{ax + b} \iff (uy + v)^3 = ax + b\;(1)$. Lúc đó PT (IV) trở thành $r(ux + v)^3 = uy - dx + v - e\;(2)$.

Giả sử các điều kiện sau được thỏa mãn: $u = ar + d$ và $v = br + e$. Lúc đó hệ PT $(1), (2)$ trở thành hệ PT:
$$\begin{cases} r(uy + v)^3 = arx + br & (3) \\ r(ux + v)^3 = uy + (ar - u)x + br & (4) \end{cases}$$
Trừ theo từng vế của $(3), (4)$ được:
$$r(uy + v)^3 - r(ux + v)^3 = ux - uy \iff ru(y - x)(P^2 + PQ + Q^2) + u(y - x) = 0$$
$$\iff u(y - x)\left(rP^2 + rPQ + rQ^2 + 1\right) = 0,$$
trong đó $P = uy + v$ và $Q = ux + v$. Xét $2$ trường hợp:
- a) Với $y = x$. Theo cách đặt ẩn phụ từ $(1)$ có $(ux + v)^3 = ax + b\;(5)$.
- b) Với $r(P^2 + PQ + Q^2) + 1 = 0\;(6)$. Chú ý rằng $P^2 + PQ + Q^2 = \left(P + \dfrac{Q}{2}\right)^2 + \dfrac{3Q^2}{4} \ge 0$ nên PT $(6)$ vô nghiệm khi $r > 0$. Khi $r < 0$ phải giải PT $(6)$ tìm $y$ rồi thay vào PT $(1)$ để được PT $(7)$ ẩn $x$ bậc không vượt quá $3$. Giải PT $(5), (7)$ tìm được nghiệm của PT (IV).

**Bài toán 6.** *Giải phương trình $\sqrt[3]{3x - 5} = 8x^3 - 36x^2 + 53x - 25\;(8)$.*

**Lời giải.** $\text{PT }(8) \iff \sqrt[3]{3x - 5} = (2x - 3)^3 - x + 2\;(9)$. Đặt ẩn phụ $2y - 3 = \sqrt[3]{3x - 5} \iff (2y - 3)^3 = 3x - 5\;(10)$. Lúc đó PT $(9)$ trở thành $(2x - 3)^3 = 2y + x - 5\;(11)$.

Trừ theo từng vế của $(10), (11)$, với chú ý rằng $r = 1 > 0$, dẫn đến $y = x$. Thay vào $(10)$ được:
$$(2x - 3)^3 = 3x - 5 \iff (x - 2)(8x^2 - 20x + 11) = 0.$$
PT này có $3$ nghiệm $x_1 = 2,\; x_2 = \dfrac{5 + \sqrt{3}}{4},\; x_3 = \dfrac{5 - \sqrt{3}}{4}$.

Để sử dụng phương pháp đặt ẩn phụ cần phải khéo léo chọn các tham số sao cho các điều kiện $u = ar + d,\; v = br + e$ được thỏa mãn, chẳng hạn ở bài toán 4 không thể chọn $r$ bằng $1$ hoặc $4$, còn ở bài toán 5 không thể chọn $uy + v = 2y - 3$.

Mặt khác, từ các điều kiện đã nêu có thể sáng tạo ra các phương trình hóc búa khác có hai phép toán ngược nhau mà giải bằng phương pháp này. Các bạn hãy thử sử dụng phương pháp trên để giải các bài T7/288 (THTT 6/2001), T2/295 (THTT 1/2002), T7/298 (THTT 4/2002) và giải các phương trình sau:

1) $x^2 = \sqrt{2 - x} + 2$
2) $x^2 - 4x - 3 = \sqrt{x + 5}$
3) $x^3 + 2 = 3\sqrt[3]{3x - 2}$
4) $(8\cos^3 x + 1)^3 = 162\cos 2x - 27$
5) $6^x = 1 + 2x + 3\log_6(5x + 1)$
6) $f(f(x)) = x$ với: a) $f(x) = \sin x,\; x \in [-1, 1]$; b) $f(x) = x^2 + 5x + 3$ với $x \ge 0$.
