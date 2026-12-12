---
layout: thtt_article
title: "Giới thiệu phương pháp khử Gauss để giải hệ phương trình bậc nhất nhiều ẩn và áp dụng"
slug: "09-gioi-thieu-phuong-phap-khu-gauss-giai-he-phuong-trinh-bac-nhat"
section: "Phương pháp giải toán"
author: "Trần Minh Vũ (GV THPT Trần Cao Vân, Gia Lai) – Nguyễn Duy Chiến (GV THPT Phan Bội Châu, Bình Định)"
issue: 551
month: 5
year: 2023
magazine_pages: "37–42"
pages: "37–42"
lang: vi
permalink: /thtt/551/09-gioi-thieu-phuong-phap-khu-gauss-giai-he-phuong-trinh-bac-nhat/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/551/photos/sec-phuong-phap.webp' | relative_url }}" alt="Chuyên mục Phương pháp giải toán">
</figure>

**Lời dẫn:** Trong chương trình giáo dục Phổ thông mới năm 2018, phương pháp khử Gauss được giảng dạy vào lớp 10. Bài viết này trình bày chi tiết phương pháp giải hệ phương trình bậc nhất nhiều ẩn bằng phương pháp khử Gauss. Ta thống nhất ký hiệu $(a)\cdot n \pm (b)\cdot m$ là lấy phương trình $(a)$ nhân thêm $n$ cộng hoặc trừ cho phương trình $(b)$ nhân với $m$.

## 1. Phương pháp Gauss

Với mọi hệ phương trình $n$ ẩn $x_1, x_2, \dots, x_n$:
$$\begin{cases} a_{11}x_1 + a_{12}x_2 + \dots + a_{1n}x_n = b_1 \\ a_{21}x_1 + a_{22}x_2 + \dots + a_{2n}x_n = b_2 \\ \dots \\ a_{n1}x_1 + a_{n2}x_2 + \dots + a_{nn}x_n = b_n \end{cases} \quad (I)$$
ta luôn biến đổi bằng phương pháp khử Gauss về dạng tam giác tương đương:
$$\begin{cases} a'_{11}x_1 + a'_{12}x_2 + \dots + a'_{1n}x_n = b'_1 \\ \phantom{a'_{11}x_1 + {} } a'_{22}x_2 + \dots + a'_{2n}x_n = b'_2 \\ \dots \\ \phantom{a'_{11}x_1 + a'_{12}x_2 + \dots + {} } a'_{nn}x_n = b'_n. \end{cases} \quad (II)$$

**Định lý.** *Hệ phương trình (II) có nghiệm duy nhất khi và chỉ khi $a'_{11}a'_{22}\cdots a'_{nn} \neq 0$. Ngược lại nếu $a'_{11}a'_{22}\cdots a'_{nn} = 0$ thì hệ (II) vô nghiệm hoặc vô số nghiệm.*

**Thí dụ 1.** *Giải hệ phương trình* $\begin{cases} 2x - 3y = 1 \quad (1) \\ x + 2y = 3 \quad (2). \end{cases}$
**Lời giải.** Thực hiện $(1)\cdot 1 - (2)\cdot 2$ được $\begin{cases} 2x - 3y = 1 \\ -7y = -5 \end{cases} \Leftrightarrow \begin{cases} x = \dfrac{11}{7} \\ y = \dfrac{5}{7}. \end{cases}$

**Thí dụ 2.** *Giải hệ phương trình* $\begin{cases} -4x + 5y = -3 \quad (1) \\ 7x + 3y = 8 \quad (2). \end{cases}$
**Lời giải.** Thực hiện $(1)\cdot 7 + (2)\cdot 4$ được $\begin{cases} -4x + 5y = -3 \\ 47y = 11 \end{cases} \Leftrightarrow \begin{cases} x = \dfrac{49}{47} \\ y = \dfrac{11}{47}. \end{cases}$

**Thí dụ 3.** *Tìm $m$ để hệ phương trình* $\begin{cases} (m - 1)x - y = m + 2 \quad (1) \\ (m + 1)x + 2y = m - 5 \quad (2) \end{cases}$ *có nghiệm duy nhất.*
**Lời giải.** Thực hiện $(1)\cdot(m + 1) - (2)\cdot(m - 1)$ được $\begin{cases} (m - 1)x - y = m + 2 \\ -(3m - 1)y = 3(3m - 1). \end{cases}$
Hệ có nghiệm duy nhất khi $(m - 1)(3m - 1) \neq 0 \Leftrightarrow m \neq 1$ và $m \neq \dfrac{1}{3}$.

**Thí dụ 4.** *Tìm $m$ để hệ phương trình* $\begin{cases} mx + 2y = m \quad (1) \\ (m - 1)x + (m - 1)y = 1 \quad (2) \end{cases}$ *có nghiệm nguyên.*
**Lời giải.** Thực hiện $(1)\cdot(m - 1) - (2)\cdot m$ được $\begin{cases} mx + 2y = m \\ (-m^2 + 3m - 2)y = m^2 - 2m \quad (3). \end{cases}$
- Nếu $m = 0$: hệ có vô số nghiệm $(x; 0)$ (có nghiệm nguyên).
- Nếu $m = 1$: (3) vô nghiệm.
- Nếu $m = 2$: (3) đúng với mọi $y$, từ (1) có $x = 1 - y$, hệ có nghiệm nguyên $(1 - y; y),\ y \in \mathbb{Z}$.
- Nếu $m(-m^2 + 3m - 2) \neq 0$: $y = \dfrac{m}{-m + 1} = -1 + \dfrac{1}{-m + 1} \in \mathbb{Z} \Rightarrow -m + 1 \in \{ \pm 1 \} \Rightarrow m \in \{ 0; 2 \}$.
Vậy $m = 0$ hoặc $m = 2$.

**Thí dụ 5.** *Tìm tất cả các cặp $(a; b)$ sao cho hệ* $\begin{cases} ax + y = 2 \quad (1) \\ 6x + by = 4 \quad (2) \end{cases}$ *có vô số nghiệm.*
**Lời giải.** Thực hiện $(1)\cdot 6 - (2)\cdot a$ được $\begin{cases} ax + y = 2 \\ (6 - ab)y = 4(3 - a) \quad (3). \end{cases}$
- Nếu $a = 0$: $y = 2,\ x = \dfrac{2 - b}{3}$ (nghiệm duy nhất).
- Nếu $ab = 6$: để vô số nghiệm cần $3 - a = 0 \Leftrightarrow a = 3,\ b = 2$.
Vậy $(a; b) = (3; 2)$.

**Thí dụ 6.** *Xác định $a$ để $x_0^2 + y_0^2$ đạt giá trị nhỏ nhất biết $(x_0; y_0)$ là nghiệm của* $\begin{cases} 3x - y = 2 - a \quad (1) \\ x + 2y = a + 1 \quad (2). \end{cases}$
**Lời giải.** Thực hiện $(1)\cdot 1 - (2)\cdot 3$ được $y_0 = \dfrac{4a + 1}{7},\ x_0 = \dfrac{5 - a}{7}$.
Suy ra $x_0^2 + y_0^2 = \dfrac{17a^2 - 2a + 26}{49} = \dfrac{\left(\sqrt{17}a - \dfrac{1}{\sqrt{17} }\right)^2 + 26 - \dfrac{1}{17} }{49}$, đạt GTNN khi $a = \dfrac{1}{17}$.

**Thí dụ 7.** *Giải hệ* $\begin{cases} -x + 5y + z = 2 \quad (1) \\ 2x - 9y + 2z = 8 \quad (2) \\ 3x - 4y + z = 5 \quad (3). \end{cases}$
**Lời giải.** Thực hiện $(1)\cdot 2 + (2)\cdot 1$ và $(1)\cdot 3 + (3)\cdot 1$ được $\begin{cases} -x + 5y + z = 2 \\ y + 4z = 12 \quad (4) \\ 11y + 4z = 11 \quad (5). \end{cases}$
Thực hiện $(4)\cdot 11 - (5)\cdot 1$ được $40z = 121 \Rightarrow z = \dfrac{121}{40},\ y = -\dfrac{1}{10},\ x = \dfrac{21}{40}$.

**Thí dụ 8.** *Giải hệ* $\begin{cases} 5x + y - 4z = 2 \\ x - y - z = -1 \\ 3x + 3y - 2z = 4. \end{cases}$
**Lời giải.** Đổi chỗ phương trình 1 và 2, rồi khử $x$ ta thu được $\begin{cases} x - y - z = -1 \\ 6y + z = 7. \end{cases}$
Hệ có vô số nghiệm $S = \{ (-5t + 6; t; 7 - 6t) \mid t \in \mathbb{R} \}$.

**Thí dụ 9.** *Tìm tất cả các giá trị của tham số $m$ để hệ* $\begin{cases} x + y + 3z = m \quad (1) \\ mx + y + 5z = 4 \quad (2) \\ x + my + 4z = m \quad (3) \end{cases}$ *vô nghiệm.*
**Lời giải.** Khử $x$ bằng $(1)\cdot m - (2)\cdot 1$ và $(1)\cdot 1 - (3)\cdot 1$, rồi cộng hai phương trình cuối được:
$$\begin{cases} x + y + 3z = m \\ (m - 1)y + (3m - 5)z = m^2 - 4 \\ 3(m - 2)z = m^2 - 4. \end{cases}$$
- Với $m = 1$: từ $(1 - m)y - z = 0 \Rightarrow z = 0$, thay vào phương trình thứ hai được $0 = -3$ (vô nghiệm). Nhận $m = 1$.
- Với $m = 2$: hệ có vô số nghiệm $(-2t + 2; -t; t)$.
Vậy $m = 1$.

## 2. Áp dụng để giải các dạng toán khác

**Thí dụ 10.** *Cho $a, b > 0$. Chứng minh rằng $\dfrac{a}{3a + 5b} + \dfrac{b}{3b + 5a} \ge \dfrac{1}{4}$.*
**Lời giải.** Đặt $x = 3a + 5b,\ y = 3b + 5a > 0$. Giải hệ bằng khử Gauss được $a = \dfrac{-3x + 5y}{16},\ b = \dfrac{5x - 3y}{16}$.
BĐT trở thành $\dfrac{-3x + 5y}{16x} + \dfrac{-3y + 5x}{16y} \ge \dfrac{1}{4} \Leftrightarrow \dfrac{5}{16}\left(\dfrac{y}{x} + \dfrac{x}{y}\right) \ge \dfrac{5}{8}$, đúng theo BĐT Cauchy. Dấu "=" khi $a = b$.

**Thí dụ 11.** *Cho $a, b, c > 0$. Chứng minh $\dfrac{a}{b + c} + \dfrac{b}{c + a} + \dfrac{c}{a + b} \ge \dfrac{3}{2}$.*
**Lời giải.** Đặt $a + b = x,\ b + c = y,\ c + a = z$. Giải hệ bằng khử Gauss được $a = \dfrac{x - y + z}{2},\ b = \dfrac{x + y - z}{2},\ c = \dfrac{-x + y + z}{2}$.
BĐT tương đương $\dfrac{x}{2y} + \dfrac{z}{2y} + \dfrac{x}{2z} + \dfrac{y}{2z} + \dfrac{y}{2x} + \dfrac{z}{2x} \ge 3$, đúng theo BĐT Cauchy cho $6$ số dương.

**Thí dụ 12.** *Cho $a, b, c$ là độ dài $3$ cạnh của một tam giác. Chứng minh $abc \ge (a + b - c)(b + c - a)(c + a - b)$.*
**Lời giải.** Đặt $x = a + b - c,\ y = b + c - a,\ z = c + a - b > 0$. Giải hệ được $a = \dfrac{z + x}{2},\ b = \dfrac{x + y}{2},\ c = \dfrac{y + z}{2}$. BĐT trở thành $(x + y)(y + z)(z + x) \ge 8xyz$, đúng theo Cauchy.

**Thí dụ 13.** *Cho $\triangle ABC$ có $BC = a, AC = b, AB = c$ và $r$ là bán kính đường tròn nội tiếp. Biết $\cot^2\dfrac{A}{2}\cdot\cot\dfrac{B}{2}\cdot\cot\dfrac{C}{2} = \dfrac{b^2c^2}{16r^4}$, chứng minh $\triangle ABC$ đều.*
**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/551/figures/fig-09-1.svg' | relative_url }}" alt="Tam giác ABC với đường tròn nội tiếp (I; r)">
</figure>

Đặt $AM = AN = x,\ BN = BP = y,\ CM = CP = z$. Giải hệ $x + y = c,\ y + z = a,\ z + x = b$ bằng khử Gauss được $x = \dfrac{b + c - a}{2},\ y = \dfrac{a + c - b}{2},\ z = \dfrac{a + b - c}{2}$.
Từ $\cot\dfrac{A}{2} = \dfrac{x}{r},\ \cot\dfrac{B}{2} = \dfrac{y}{r},\ \cot\dfrac{C}{2} = \dfrac{z}{r}$, giả thiết cho $(b + c - a)^2(a + c - b)(a + b - c) = b^2c^2$.
Theo BĐT Cauchy: $(b + c - a)(a + c - b) \le c^2$ và $(b + c - a)(a + b - c) \le b^2$. Nhân lại suy ra dấu "=" phải xảy ra, tức $a = b = c$ ($\triangle ABC$ đều).

**Thí dụ 14.** *Tìm hàm $f : \mathbb{R} \to \mathbb{R}$ thỏa mãn $f(x) + xf(-x) = x + 1,\ \forall x \in \mathbb{R}$ (1).*
**Lời giải.** Thay $x$ bởi $-x$ được $-xf(x) + f(-x) = -x + 1$ (2). Lấy $(1) - (2)\cdot x$ được $(1 + x^2)f(x) = 1 + x^2 \Rightarrow f(x) = 1,\ \forall x \in \mathbb{R}$. Thử lại thỏa mãn.

**Thí dụ 15.** *Tìm hàm số $f : \mathbb{R} \setminus \{ 0; 1 \} \to \mathbb{R}$ thỏa mãn $f(x) + f\left(\dfrac{x - 1}{x}\right) = 1 + x$ (1).*
**Lời giải.** Lần lượt đặt $u = \dfrac{x - 1}{x}$ và $v = \dfrac{1}{1 - x}$ ta thu được thêm hai phương trình:
$$f(x) + f\left(\frac{1}{1 - x}\right) = \frac{2 - x}{1 - x} \quad (3), \qquad f\left(\frac{x - 1}{x}\right) + f\left(\frac{1}{1 - x}\right) = \frac{2x - 1}{x} \quad (5).$$
Đặt $a = f(x),\ b = f\left(\dfrac{1}{1 - x}\right),\ c = f\left(\dfrac{x - 1}{x}\right)$. Giải hệ $3$ phương trình bằng khử Gauss được:
$$f(x) = \frac{1}{2}\left(x + \frac{1}{x} + \frac{1}{1 - x}\right),\ \forall x \in \mathbb{R} \setminus \{ 0; 1 \}.$$
Thử lại thỏa mãn.
