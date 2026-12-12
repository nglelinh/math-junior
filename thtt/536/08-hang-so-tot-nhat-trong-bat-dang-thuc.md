---
layout: thtt_article
title: "Hằng số tốt nhất trong bất đẳng thức"
slug: "08-hang-so-tot-nhat-trong-bat-dang-thuc"
section: "Phương pháp giải toán"
author: "Hoàng Lê Nhật Tùng (GV THPT Khoa học Giáo dục, ĐHQG Hà Nội)"
issue: 536
month: 2
year: 2022
magazine_pages: "32–35"
pages: "32–35"
lang: vi
permalink: /thtt/536/08-hang-so-tot-nhat-trong-bat-dang-thuc/
---

**Lời mở đầu.** Bất đẳng thức (BĐT) là một mảng toán hay và khó trong chương trình toán THPT. Các bài toán bất đẳng thức thường xuyên xuất hiện trong các đề thi HSG hay thi vào lớp 10 THPT chuyên và thường gây khó khăn cho học sinh. Trong bài viết này, tác giả xin đưa ra một phương pháp để giải quyết một số bài toán yêu cầu về tìm hằng số tốt nhất trong bất đẳng thức.

### Phương pháp
- **Bước 1.** Cho hai hoặc ba biến trong bất đẳng thức bằng nhau (dựa theo điều kiện bài toán).
- **Bước 2.** Biến đổi từ bước 1 để tìm ra hằng số tốt nhất.
- **Bước 3.** Chứng minh bài toán luôn đúng với hằng số tốt nhất đó. Kết thúc chứng minh.

Sau đây xin đi vào một số bài toán cụ thể:

---

### Bài toán 1

*Cho các số thực dương $x, y$. Tìm hằng số $k$ lớn nhất thỏa mãn bất đẳng thức sau luôn đúng:*

$$(x+y)^4 \ge kxy(x^2+y^2) \quad (1).$$

**Lời giải.** Cho $x = y$. Từ (1) ta có:

$$(2x)^4 \ge k\cdot x^2\cdot 2x^2 \iff 16x^4 \ge 2kx^4 \iff k \le 8 \implies k_{\max} = 8.$$

Ta chứng minh $k = 8$ thỏa mãn. Thay $k = 8$ vào (1):

$$\begin{aligned}
(x+y)^4 \ge 8xy(x^2+y^2) &\iff x^4+y^4+4xy(x^2+y^2)+6x^2y^2 \ge 8xy(x^2+y^2) \\
&\iff (x^2+y^2)^2 - 4xy(x^2+y^2) + 4x^2y^2 \ge 0 \\
&\iff (x^2+y^2-2xy)^2 \ge 0 \iff (x-y)^4 \ge 0 \quad \text{(luôn đúng)}.
\end{aligned}$$

Vậy $k = 8$ là giá trị lớn nhất thỏa mãn bài toán.

---

### Bài toán 2

*Tìm hằng số $k$ nhỏ nhất thỏa mãn bất đẳng thức $x^3y^3(x^3+y^3) \le k$ luôn đúng với mọi số thực dương $x, y$ thỏa mãn $x+y=2$ (2).*

**Lời giải.** Cho $x = y = 1$, từ (2) ta có $1^3\cdot 1^3\cdot(1^3+1^3) \le k \iff k \ge 2 \implies k_{\min} = 2$.

Ta chứng minh $x^3y^3(x^3+y^3) \le 2$. Theo bất đẳng thức Cauchy cho bốn số dương:

$$4 = (x+y)^2 = (x^2 - xy + y^2) + xy + xy + xy \ge 4\sqrt[4]{(x^2-xy+y^2)x^3y^3}.$$

Suy ra $x^3y^3(x^2-xy+y^2) \le 1$. Nhân hai vế với $x + y = 2$ ta được:

$$x^3y^3(x^2-xy+y^2)(x+y) \le 2 \iff x^3y^3(x^3+y^3) \le 2.$$

Vậy $k = 2$ là giá trị nhỏ nhất thỏa mãn bài toán.

---

### Bài toán 3

*Tìm hằng số $m$ tốt nhất thỏa mãn bất đẳng thức*

$$\frac{x^2}{y^2} + \frac{y^2}{x^2} - 2 \ge m\left(\frac{x}{y} + \frac{y}{x} - 2\right) \quad (3)$$

*luôn đúng với mọi số thực dương $x, y$.*

**Lời giải.** Nếu cho $x = y$ vào (3) ta được $0 \ge m\cdot 0$, chưa tìm được $m$. Biến đổi (3):

$$\frac{(x^2-y^2)^2}{x^2y^2} \ge \frac{m(x-y)^2}{xy} \iff \frac{(x-y)^2}{xy}\left(\frac{(x+y)^2}{xy} - m\right) \ge 0.$$

Với mọi $x \ne y$, điều này tương đương $m \le \dfrac{(x+y)^2}{xy}$. Do (3) đúng với mọi $x, y > 0$ nên $m \le \min\dfrac{(x+y)^2}{xy}$. Mặt khác $\dfrac{(x+y)^2}{xy} \ge \dfrac{4xy}{xy} = 4$, nên $m \le 4$.

Chứng minh $m = 4$ thỏa mãn: đặt $t = \dfrac{x}{y} > 0$, bất đẳng thức trở thành:

$$t^2 + \frac{1}{t^2} - 2 \ge 4\left(t + \frac{1}{t} - 2\right) \iff \frac{t^4 - 4t^3 + 6t^2 - 4t + 1}{t^2} \ge 0 \iff \frac{(t-1)^4}{t^2} \ge 0 \quad \text{(luôn đúng)}.$$

Vậy $m = 4$ là giá trị tốt nhất thỏa mãn bài toán.

---

### Bài toán 4

*Cho các số thực dương $a, b, c$. Tìm hằng số $k$ lớn nhất thỏa mãn bất đẳng thức sau luôn đúng:*

$$4(a^3+b^3+c^3) + 15abc \ge k(a+b+c)^3 \quad (4).$$

**Lời giải.** Cho $a = b = c$, từ (4) ta có $27a^3 \ge 27ka^3 \iff k \le 1 \implies k_{\max} = 1$.

Với $k = 1$, (4) tương đương:

$$\begin{aligned}
4(a^3+b^3+c^3) + 15abc \ge a^3+b^3+c^3 + 3(a+b)(b+c)(c+a) \\
\iff a^3+b^3+c^3 + 3abc \ge ab(a+b) + bc(b+c) + ca(c+a) \\
\iff a(a-b)(a-c) + b(b-c)(b-a) + c(c-a)(c-b) \ge 0 \quad (5).
\end{aligned}$$

Không mất tính tổng quát, giả sử $a \ge b \ge c > 0$. Ta có $c(c-a)(c-b) \ge 0$ và

$$a(a-b)(a-c) + b(b-c)(b-a) = (a-b)\big[a(a-c) - b(b-c)\big] = (a-b)^2(a+b-c) \ge 0.$$

Do đó (5) đúng (bất đẳng thức Schur bậc 3). Vậy $k = 1$ là giá trị lớn nhất thỏa mãn bài toán.

Từ bài toán 4, ta xây dựng được 2 bài toán có cấu trúc "nhẹ" hơn:

**Bài toán 5.** *Cho các số thực dương $a, b, c$. Tìm hằng số $k$ nhỏ nhất thỏa mãn bất đẳng thức sau luôn đúng:*

$$2(x+y+z)^3 + kxyz \ge 7(x+y+z)(xy+yz+zx).$$

**Bài toán 6.** *Cho các số thực dương $a, b, c$. Tìm hằng số $k$ nhỏ nhất thỏa mãn bất đẳng thức sau luôn đúng:*

$$(x+y+z)^3 + 9xyz \ge k(x+y+z)(xy+yz+zx).$$

*(Chú ý: trong đề gốc Bài toán 5 và 6 dùng biến $x, y, z > 0$).*

---

### Bài toán 7

*Cho các số thực dương $a, b, c$. Tìm hằng số $h$ nhỏ nhất thỏa mãn bất đẳng thức sau luôn đúng:*

$$a^4 + b^4 + c^4 + habc(a+b+c) \ge (ab+bc+ca)^2 \quad (6).$$

**Lời giải.** Cho $a = b = c$, từ (6) ta có $3a^4 + 3ha^4 \ge 9a^4 \iff h \ge 2 \implies h_{\min} = 2$.

Thay $h = 2$ vào (6):

$$\begin{aligned}
a^4+b^4+c^4+2abc(a+b+c) &\ge a^2b^2+b^2c^2+c^2a^2+2abc(a+b+c) \\
\iff a^4+b^4+c^4 - a^2b^2 - b^2c^2 - c^2a^2 &\ge 0 \\
\iff \frac{1}{2}(a^2-b^2)^2 + \frac{1}{2}(b^2-c^2)^2 + \frac{1}{2}(c^2-a^2)^2 &\ge 0 \quad \text{(luôn đúng)}.
\end{aligned}$$

Vậy $h = 2$ là giá trị nhỏ nhất thỏa mãn bài toán.

Trong bài toán 7, ta có thể "làm mạnh" bất đẳng thức hơn:

**Bài toán 8.** *Cho các số thực dương $a, b, c$. Tìm hằng số $t$ nhỏ nhất thỏa mãn bất đẳng thức sau luôn đúng:*

$$a^4 + b^4 + c^4 + tabc(a+b+c) \ge 2(a^2b^2 + b^2c^2 + c^2a^2).$$

*(Việc tìm hằng số $t$ và chứng minh xin dành cho bạn đọc).*

---

### Bài toán 9

*Tìm hằng số $k$ tốt nhất thỏa mãn bất đẳng thức sau luôn đúng với mọi $x, y, z > 0$:*

$$\frac{x}{y+z} + \frac{y}{z+x} + \frac{z}{x+y} \ge \frac{kxy}{(x+z)(y+z)} + \frac{kyz}{(y+x)(z+x)} + \frac{kzx}{(z+y)(x+y)} \quad (7).$$

**Lời giải.** Cho $x = y = z$, từ (7) ta có $\dfrac{3}{2} \ge \dfrac{3k}{4} \iff k \le 2 \implies k_{\max} = 2$.

Thay $k = 2$ vào (7), quy đồng mẫu chung $(x+y)(y+z)(z+x) > 0$, bất đẳng thức tương đương:

$$\begin{aligned}
x(x+z)(x+y) + y(y+z)(y+x) + z(z+x)(z+y) &\ge 2xy(x+y) + 2yz(y+z) + 2zx(z+x) \\
\iff x^3+y^3+z^3+3xyz &\ge xy(x+y) + yz(y+z) + zx(z+x) \\
\iff x(x-y)(x-z) + y(y-z)(y-x) + z(z-x)(z-y) &\ge 0.
\end{aligned}$$

Đây chính là bất đẳng thức (5) trong Bài toán 4 đã được chứng minh. Vậy $k = 2$ là giá trị lớn nhất thỏa mãn bài toán.

---

## Bài tập

**Bài 1.** Tìm hằng số $k$ nhỏ nhất thỏa mãn BĐT

$$\frac{1}{a} + \frac{1}{b} + \frac{1}{c} + \frac{k}{a+b+c} \ge 4\left(\frac{1}{a+b} + \frac{1}{b+c} + \frac{1}{c+a}\right)$$

luôn đúng với mọi số thực dương $a, b, c$.

**Bài 2.** Tìm hằng số $m$ tốt nhất thỏa mãn BĐT

$$\frac{x^2+y^2+z^2}{xy+yz+zx} + \frac{mxyz}{(x+y)(y+z)(z+x)} \ge 2$$

luôn đúng với mọi số thực dương $x, y, z$.

**Bài 3.** Cho $x, y, z > 0$. Tìm hằng số $k$ lớn nhất thỏa mãn bất đẳng thức sau luôn đúng:

$$\frac{1}{(x+y)^2} + \frac{1}{(y+z)^2} + \frac{1}{(z+x)^2} \ge \frac{k}{xy+yz+zx}.$$

**Bài 4.** Cho $a, b, c > 0$. Tìm hằng số $k$ tốt nhất (bài báo ghi $h$) thỏa mãn bất đẳng thức sau luôn đúng:

$$\frac{a^2}{2a^2 + k(b+c)^2} + \frac{b^2}{2b^2 + k(c+a)^2} + \frac{c^2}{2c^2 + k(a+b)^2} \ge \frac{1}{2}.$$
