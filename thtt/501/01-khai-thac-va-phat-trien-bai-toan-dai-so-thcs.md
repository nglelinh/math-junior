---
layout: thtt_article
title: "Khai thác và phát triển bài toán đại số THCS"
slug: "01-khai-thac-va-phat-trien-bai-toan-dai-so-thcs"
section: "Dành cho Trung học cơ sở"
author: "NGƯT. Nguyễn Tam Sơn (Tiểu khu Nguyễn Du, TTr. Thường Tín, Thường Tín, Hà Nội)"
issue: 501
month: 3
year: 2019
magazine_pages: "1–2, 4"
lang: vi
permalink: /thtt/501/01-khai-thac-va-phat-trien-bai-toan-dai-so-thcs/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/501/photos/sec-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho Trung học cơ sở">
</figure>

Khai thác, tìm tòi và phát triển một bài toán là phương pháp mà các thầy cô giáo giỏi thường sử dụng trong quá trình giảng dạy toán của mình, giúp cho học sinh rèn luyện tư duy sáng tạo, tăng hứng thú, say mê học tập. Bài viết này giới thiệu một số bài toán đại số được khai thác từ một bài toán quen thuộc:

**Bài toán:** *Phân tích đa thức $A$ thành nhân tử:*
$$A = a^3 + b^3 + c^3 - 3abc.$$

**Lời giải.** Ta có:
$$\begin{aligned}
A &= a^3 + b^3 + 3a^2b + 3ab^2 + c^3 - 3a^2b - 3ab^2 - 3abc \\
&= (a + b)^3 + c^3 - 3ab(a + b + c) \\
&= (a + b + c)\left[(a + b)^2 - (a + b)c + c^2\right] - 3ab(a + b + c) \\
&= (a + b + c)(a^2 + 2ab + b^2 - ac - bc + c^2) - 3ab(a + b + c) \\
&= (a + b + c)(a^2 + 2ab + b^2 - ac - bc + c^2 - 3ab) \\
&= (a + b + c)(a^2 + b^2 + c^2 - ab - ac - bc).
\end{aligned}$$

### I. Bằng cách thay thế vai trò của $a, b, c$ trong đa thức ta được các bài toán phân tích đa thức thành nhân tử

1) Thay vai trò của $b$ bằng $-b$, ta có:
$$A_1 = a^3 - b^3 + c^3 + 3abc = (a - b + c)(a^2 + b^2 + c^2 + ab - ac + bc).$$

2) Thay vai trò của $b$ bằng $-b$ và $c$ bằng $-c$, ta có:
$$A_2 = a^3 - b^3 - c^3 - 3abc = (a - b - c)(a^2 + b^2 + c^2 + ab + ac - bc).$$

3) Thay vai trò của $b$ bằng $2b$, ta có:
$$A_3 = a^3 + 8b^3 + c^3 - 6abc = (a + 2b + c)(a^2 + 4b^2 + c^2 - 2ab - ac - 2bc).$$

4) Thay vai trò của $b$ bằng $2b$ và $c$ bằng $3c$, ta có:
$$A_4 = a^3 + 8b^3 + 27c^3 - 18abc = (a + 2b + 3c)(a^2 + 4b^2 + 9c^2 - 2ab - 3ac - 6bc).$$

5) Thay vai trò của $c$ bằng $2$, ta có:
$$A_5 = a^3 + b^3 + 8 - 6ab = (a + b + 2)(a^2 + b^2 + 4 - ab - 2a - 2b).$$

6) Thay vai trò của $a, b, c$ bằng nghịch đảo của chúng, ta có:
$$A_6 = \frac{1}{a^3} + \frac{1}{b^3} + \frac{1}{c^3} - \frac{3}{abc} = \left(\frac{1}{a} + \frac{1}{b} + \frac{1}{c}\right)\left(\frac{1}{a^2} + \frac{1}{b^2} + \frac{1}{c^2} - \frac{1}{ab} - \frac{1}{ac} - \frac{1}{bc}\right).$$

### II. Sử dụng biến đổi trực tiếp của đa thức $A$ để rút gọn các phân thức

Rút gọn các phân thức sau với $a, b, c$ khác $0$ và đôi một khác nhau:

a) $A_7 = \dfrac{a^3 + b^3 + c^3 - 3abc}{a + b + c}$.

b) $A_8 = \dfrac{(a - b)^2 + (b - c)^2 + (c - a)^2}{a^3 + b^3 + c^3 - 3abc}$.

Từ kết quả phân tích đa thức $A$ ta thấy ngay:
$$A_7 = a^2 + b^2 + c^2 - ab - ac - bc; \qquad A_8 = \frac{2}{a + b + c}.$$

### III. Phát triển bài toán

#### 1. Bài toán PT1
*Cho $a + b + c = 0$. Chứng minh $a^3 + b^3 + c^3 = 3abc$.*

**Lời giải.** Ta có $a^3 + b^3 + c^3 - 3abc = (a + b + c)(a^2 + b^2 + c^2 - ab - ac - bc) = 0$. Vì $a + b + c = 0$, suy ra $a^3 + b^3 + c^3 = 3abc$.

*(Có thể chứng minh cách khác: Từ $a + b = -c \Rightarrow (a + b)^3 = -c^3 \Rightarrow a^3 + b^3 + 3ab(a + b) = -c^3 \Rightarrow a^3 + b^3 + c^3 = 3abc$.)*

Từ bài toán PT1 này ta khai thác phát triển thành nhiều bài toán (viết tắt là B) sau:

- **$\text{B}_1$.** Cho $a + b + c = 0$ và $a, b, c \in \mathbb{Z}$. Chứng minh $a^3 + b^3 + c^3 \;\vdots\; abc$.
- **$\text{B}_2$.** Cho $a + b + c \ge 0$. Chứng minh $a^3 + b^3 + c^3 \ge 3abc$.
- **$\text{B}_3$.** Phân tích thành nhân tử: $(x - y)^3 + (y - z)^3 + (z - x)^3$.
- **$\text{B}_4$.** Phân tích thành nhân tử: $(2x - y - z)^3 + (2y - x - z)^3 + (2z - x - y)^3$.
- **$\text{B}_5$.** Cho $x, y, z$ đôi một khác nhau. Chứng minh:
$$\frac{3xy(y - x) + 3yz(z - y) + 3zx(x - z)}{3(x - y)(y - z)(z - x)} = 1.$$
- **$\text{B}_6$.** Cho $a + b + c = 2$. Chứng minh:
$$a^3 + b^3 + c^3 - 3abc = (a - b)^2 + (b - c)^2 + (c - a)^2.$$
- **$\text{B}_7$.** Cho $(x + y + z)^2 = x^2 + y^2 + z^2$ và $x, y, z \ne 0$. Chứng minh rằng:
$$\frac{1}{x^3} + \frac{1}{y^3} + \frac{1}{z^3} = \frac{3}{xyz}.$$
- **$\text{B}_8$.** Cho $a + b + c = 0$ và $abc \ne 0$. Rút gọn các biểu thức:
  a) $M = \dfrac{a^2}{bc} + \dfrac{b^2}{ac} + \dfrac{c^2}{ab}$;
  b) $N = \dfrac{a^2}{a^2 - b^2 - c^2} + \dfrac{b^2}{b^2 - c^2 - a^2} + \dfrac{c^2}{c^2 - a^2 - b^2}$.
- **$\text{B}_9$.** Cho $\dfrac{1}{a} + \dfrac{1}{b} + \dfrac{1}{c} = 0$ và $abc \ne 0$. Tính giá trị biểu thức: $P = \dfrac{bc}{a^2} + \dfrac{ac}{b^2} + \dfrac{ab}{c^2}$.
- **$\text{B}_{10}^*$.** Cho $a + b + c = 0$ và $abc \ne 0$; $a, b, c$ đôi một khác nhau. Tính giá trị biểu thức:
$$Q = \left(\frac{a - b}{c} + \frac{b - c}{a} + \frac{c - a}{b}\right)\left(\frac{c}{a - b} + \frac{a}{b - c} + \frac{b}{c - a}\right).$$

#### 2. Bài toán PT2
*Cho $a^3 + b^3 + c^3 = 3abc$. Chứng minh rằng $a + b + c = 0$ hoặc $a = b = c$.*

**Lời giải.** Do $a^3 + b^3 + c^3 = 3abc$ nên ta có:
$$a^3 + b^3 + c^3 - 3abc = (a + b + c)(a^2 + b^2 + c^2 - ab - ac - bc) = 0.$$
Suy ra $a + b + c = 0$, hoặc $a^2 + b^2 + c^2 - ab - ac - bc = 0 \Rightarrow 2(a^2 + b^2 + c^2 - ab - ac - bc) = 0 \Rightarrow (a - b)^2 + (b - c)^2 + (c - a)^2 = 0$. Điều này chỉ xảy ra khi $a = b = c$.

Từ bài toán PT2 này ta khai thác phát triển thành nhiều bài toán (viết tắt là T) sau:

- **$\text{T}_1$.** Cho $a^3 + b^3 + c^3 = 3abc$ và $a + b + c \ne 0$. Tính số trị biểu thức $D = \dfrac{a^2 + b^2 + c^2}{(a + b + c)^2}$.
- **$\text{T}_2$.** Cho $a^3 + b^3 + c^3 = 3abc$ và $abc \ne 0$. Tính số trị biểu thức: $E = \left(1 + \dfrac{a}{b}\right)\left(1 + \dfrac{b}{c}\right)\left(1 + \dfrac{c}{a}\right)$.
- **$\text{T}_3$.** Cho $a + b + c = 4038$ và $a, b, c$ đôi một khác nhau. Tính số trị biểu thức:
$$F = \frac{a^3 + b^3 + c^3 - 3abc}{(a - b)^2 + (b - c)^2 + (c - a)^2}.$$
- **$\text{T}_4$.** Cho $x^3y^3 + y^3z^3 + z^3x^3 = 3x^2y^2z^2$ và $xyz \ne 0$. Chứng minh rằng: $\dfrac{1}{x} + \dfrac{1}{y} + \dfrac{1}{z} = 0$ hoặc $x = y = z$.
- **$\text{T}_5$.** Giải phương trình với ẩn $x$:
$$x^3 + 3ax^2 + 3(a^2 - bc)x + a^3 + b^3 + c^3 - 3abc = 0.$$
- **$\text{T}_6$.** Tìm nghiệm nguyên dương của hệ phương trình:
$$\begin{cases} x^3 + y^3 + 3xyz = z^3 \\ z^3 = (2x + 2y)^2. \end{cases}$$

Các bài toán trên bạn đọc sử dụng kết quả bài toán nêu trên và các bài toán PT có thể dễ dàng giải được.

### IV. Một số bài tập tổng hợp và nâng cao

- **Bài 1.** Chứng minh rằng $(a^3 + b^3 + c^3 - 3abc)^2 \le (a^2 + b^2 + c^2)^3$ với mọi số thực $a, b, c$.
- **Bài 2.** Cho $x, y, z$ là các số nguyên khác $0$. Chứng minh rằng, nếu $x^2 - yz = a$; $y^2 - zx = b$; $z^2 - xy = c$ thì tổng $ax + by + cz$ chia hết cho $a + b + c$. *(Đề thi học sinh giỏi Quốc gia năm học 1992–1993).*
- **Bài 3.** Chứng minh rằng, nếu $a + b + c = 0$ thì $2(a^5 + b^5 + c^5) = 5abc(a^2 + b^2 + c^2)$.
- **Bài 4.** Chứng minh rằng, nếu $a + b + c = 0$ và $abc \ne 0$ thì:
  a) $(a^2 + b^2 + c^2)^2 = 2(a^4 + b^4 + c^4)$;
  b) $10(a^7 + b^7 + c^7) = 7(a^2 + b^2 + c^2)(a^5 + b^5 + c^5)$.
- **Bài 5.** Chứng minh rằng, nếu $a + b + c = 0$ thì:
$$a^5(b^2 + c^2) + b^5(c^2 + a^2) + c^5(a^2 + b^2) = \frac{1}{2}(a^3 + b^3 + c^3)(a^4 + b^4 + c^4).$$
- **Bài 6.** Cho ba số thực $x, y, z$ thỏa mãn $x + y + z = 0$ và $xyz \ne 0$. Tính giá trị biểu thức:
$$P = \frac{x^2}{y^2 + z^2 - x^2} + \frac{y^2}{z^2 + x^2 - y^2} + \frac{z^2}{x^2 + y^2 - z^2}.$$
*(Đề thi vào THPT chuyên TP. Hồ Chí Minh năm học 2014–2015).*
- **Bài 7.** Phân tích thành nhân tử: $(a + b + c)^3 - a^3 - b^3 - c^3$.
- **Bài 8.** Phân tích thành nhân tử: $8(x + y + z)^3 - (x + y)^3 - (y + z)^3 - (z + x)^3$.
- **Bài 9.** Phân tích thành nhân tử: $(x + y + z)^3 - (x + y - z)^3 - (y + z - x)^3 - (z + x - y)^3$.
- **Bài 10.** Phân tích thành nhân tử: $(x - y)^3 + (y - z)^3 + (z - x)^3$.
