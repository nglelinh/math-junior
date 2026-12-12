---
layout: thtt_article
title: "Ứng dụng của một hằng đẳng thức bậc hai"
slug: "01-ung-dung-cua-mot-hang-dang-thuc-bac-hai"
section: "Dành cho Trung học Cơ sở"
author: "Nguyễn Khải (GV Language Link Hưng Yên)"
issue: 529
month: 7
year: 2021
magazine_pages: "1–4"
pages: "1–4"
lang: vi
permalink: /thtt/529/01-ung-dung-cua-mot-hang-dang-thuc-bac-hai/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/529/photos/sec-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho Trung học cơ sở">
</figure>

Trong bài viết này, chúng ta sẽ xem xét một số ứng dụng của một hằng đẳng thức bậc hai trong bài toán tìm giá trị lớn nhất và giá trị nhỏ nhất của một biểu thức. Trước tiên chúng ta tìm hiểu một mở rộng của một hằng đẳng thức bậc hai.

## 1. Mở rộng một hằng đẳng thức bậc hai

Từ
$$\begin{cases} (x + y)^2 = (x^2 + y^2) + 2(xy) \\ (x - y)^2 = (x^2 + y^2) - 2(xy) \end{cases} \Leftrightarrow \begin{cases} x^2 + y^2 = \dfrac{1}{2}(x + y)^2 + \dfrac{1}{2}(x - y)^2 \\ xy = \dfrac{1}{4}(x + y)^2 - \dfrac{1}{4}(x - y)^2 \end{cases}$$

suy ra:
$$a(x^2 + y^2) + b(xy) = \frac{2a + b}{4}(x + y)^2 + \frac{2a - b}{4}(x - y)^2.$$

Với $ax^2 + bxy + cy^2$ thì như thế nào?

Để trả lời câu hỏi này ta tìm $m, n, k$ sao cho:
$$(a + b + c)(ax^2 + bxy + cy^2) = (mx + ny)^2 + k(x - y)^2 \quad (1)$$
$\forall x, y$ (với $a + b + c \ne 0$). Vì $(1)$ đúng $\forall x, y$ nên
$$\begin{cases} a(a + b + c) = m^2 + k & (2) \\ b(a + b + c) = 2mn - 2k & (3) \\ c(a + b + c) = n^2 + k & (4) \end{cases}$$

Từ $(2), (3), (4)$ suy ra: $(m + n)^2 = (a + b + c)^2 \Leftrightarrow \left[\begin{array}{l} m + n = a + b + c \\ m + n = -a - b - c \end{array}\right.$.

- *Trường hợp 1:* $m + n = a + b + c$. Từ $(2), (3)$ suy ra: $2m(m + n) = (2a + b)(a + b + c) \Rightarrow m = \dfrac{2a + b}{2}$. Dễ dàng tính được $n = \dfrac{2c + b}{2}$ và $k = \dfrac{4ac - b^2}{4}$.
- *Trường hợp 2:* $m + n = -a - b - c$, ta cũng tìm được: $m = -\dfrac{2a + b}{2}$, $n = -\dfrac{2c + b}{2}$ và $k = \dfrac{4ac - b^2}{4}$.

Kết hợp cả hai trường hợp, ta có kết luận:

Nếu $a + b + c \ne 0$ thì
$$ax^2 + bxy + cy^2 = \frac{[(2a + b)x + (2c + b)y]^2}{4(a + b + c)} + \frac{4ac - b^2}{4(a + b + c)}(x - y)^2.$$

Đặc biệt, nếu $\begin{cases} a + b + c \ne 0 \\ 4ac - b^2 \ge 0 \end{cases}$ thì
$$(a + b + c)\cdot f(x; y) \ge 0,\ \forall x, y$$
trong đó $f(x; y) = ax^2 + bxy + cy^2$.

## 2. Một số thí dụ áp dụng

**Thí dụ 1 (Thi HSG lớp 9, TP. Hồ Chí Minh, năm học 1996–1997).**
*Cho các số thực $x, y$ thỏa mãn $x^2 + y^2 - xy = 4$. Tìm giá trị nhỏ nhất và giá trị lớn nhất của biểu thức $K = x^2 + y^2$.*

**Lời giải.** Ta có:
- $x^2 + y^2 - xy = 4 \Leftrightarrow \dfrac{1}{4}(x + y)^2 + \dfrac{3}{4}(x - y)^2 = 4 \Leftrightarrow (x + y)^2 + 3(x - y)^2 = 16$;
- $K = x^2 + y^2 = \dfrac{1}{2}(x + y)^2 + \dfrac{1}{2}(x - y)^2$.

Do đó:
$$2K = \left[(x + y)^2 + 3(x - y)^2\right] - 2(x - y)^2 = 16 - 2(x - y)^2 \le 16 \Rightarrow K \le 8.$$
Khi $x = y = 2$ (thỏa mãn điều kiện đề bài) thì $K = 8$. Vậy giá trị lớn nhất của $K$ bằng $8$.

- $6K = \left[(x + y)^2 + 3(x - y)^2\right] + 2(x + y)^2 = 16 + 2(x + y)^2 \ge 16 \Rightarrow K \ge \dfrac{8}{3}$.

Khi $x = \dfrac{2\sqrt{3}}{3},\ y = -\dfrac{2\sqrt{3}}{3}$ (thỏa mãn điều kiện đề bài) thì $K = \dfrac{8}{3}$. Vậy giá trị nhỏ nhất của $K$ bằng $\dfrac{8}{3}$.

**Thí dụ 2 (ĐH khối A, 2006).**
*Cho hai số thực $x, y$ thay đổi thỏa mãn $xy(x + y) = x^2 + y^2 - xy$. Tìm giá trị lớn nhất của biểu thức $A = \dfrac{1}{x^3} + \dfrac{1}{y^3}$.*

**Lời giải.** Vì $xy \ne 0$ nên $x^2 + y^2 > 0 \Leftrightarrow (x + y)^2 + (x - y)^2 > 0$
$$\Rightarrow \frac{1}{4}(x + y)^2 + \frac{3}{4}(x - y)^2 > 0 \Leftrightarrow x^2 + y^2 - xy > 0 \Rightarrow xy(x + y) > 0 \Leftrightarrow \frac{x + y}{xy} > 0.$$

Ta có:
$$xy(x + y) = x^2 + y^2 - xy = \frac{1}{4}(x + y)^2 + \frac{3}{4}(x - y)^2 \ge \frac{1}{4}(x + y)^2$$
$$\Rightarrow \frac{(x + y)^2}{xy(x + y)} \le 4 \Leftrightarrow \frac{x + y}{xy} \le 4 \quad (\text{chú ý } x + y \ne 0).$$

Như vậy: $0 < \dfrac{x + y}{xy} \le 4 \Rightarrow \left(\dfrac{x + y}{xy}\right)^2 \le 16$.

Do đó:
$$A = \frac{x^3 + y^3}{x^3 y^3} = \frac{(x + y)(x^2 - xy + y^2)}{x^3 y^3} = \frac{xy(x + y)^2}{x^3 y^3} = \left(\frac{x + y}{xy}\right)^2 \le 16.$$

Khi $x = y = \dfrac{1}{2}$ (thỏa mãn điều kiện đề bài) thì $A = 16$. Vậy giá trị lớn nhất của $A$ bằng $16$.

**Thí dụ 3 (ĐH khối A, 2009).**
*Chứng minh rằng với mọi số thực dương $x, y, z$ thỏa mãn $x(x + y + z) = 3yz$, ta có:*
$$(x + y)^3 + (x + z)^3 + 3(x + y)(x + z)(y + z) \le 5(y + z)^3.$$

**Lời giải.** Đặt $a = x + y,\ b = y + z,\ c = z + x$, ta có:
$$x = \frac{a + c - b}{2},\quad y = \frac{a + b - c}{2},\quad z = \frac{b + c - a}{2}.$$

Khi đó điều kiện $x(x + y + z) = 3yz$ trở thành:
$$\frac{a + c - b}{2}\cdot\frac{a + b + c}{2} = 3\cdot\frac{b + c - a}{2}\cdot\frac{a + b - c}{2}$$
$$\Leftrightarrow [(a + c) - b][(a + c) + b] = 3[b + (c - a)][b - (c - a)] \Leftrightarrow b^2 = a^2 + c^2 - ac \quad (1).$$

Bất đẳng thức phải chứng minh có dạng
$$a^3 + c^3 + 3abc \le 5b^3 \quad (2)$$
với $a, b, c$ là các số thực dương thỏa mãn điều kiện $(1)$.

Ta có:
$$b^2 = a^2 + c^2 - ac = \frac{1}{4}(a + c)^2 + \frac{3}{4}(a - c)^2 \ge \frac{1}{4}(a + c)^2 \Rightarrow b \ge \frac{a + c}{2} \ge \sqrt{ac} \Rightarrow b^2 \ge ac.$$

Như vậy ta có: $2b - a - c \ge 0$ và $b^2 - ac \ge 0$.

Ta cũng có:
$$(2) \Leftrightarrow 5b^3 \ge (a + c)(a^2 + c^2 - ac) + 3abc \Leftrightarrow 5b^3 \ge (a + c)b^2 + 3abc \Leftrightarrow 3(b^2 - ac) + b(2b - a - c) \ge 0.$$

Từ đây ta suy ra điều phải chứng minh.

**Thí dụ 4.**
*Cho hai số thực $x, y$ thỏa mãn $3x^2 + xy + 2y^2 \le 2$. Tìm giá trị lớn nhất và giá trị nhỏ nhất của biểu thức $K = x^2 + 3xy - y^2$.*

**Lời giải.** Đặt $A = 3x^2 + xy + 2y^2$ thì $A \le 2$. Ta có:
$$K + A = (2x + y)^2 \ge 0 \Rightarrow K \ge -A \ge -2 \Rightarrow K \ge -2.$$
Khi $x = \dfrac{\sqrt{2}}{3},\ y = -\dfrac{2\sqrt{2}}{3}$ (thỏa mãn điều kiện đề bài) thì $K = -2$. Vậy giá trị nhỏ nhất của $K$ bằng $-2$.

Ta cũng có:
$$K - \frac{13}{23}A = x^2 + 3xy - y^2 - \frac{13}{23}(3x^2 + xy + 2y^2) = -\frac{(4x - 7y)^2}{23} \le 0$$
$$\Rightarrow K \le \frac{13}{23}A \le \frac{26}{23} \Rightarrow K \le \frac{26}{23}.$$
Khi $x = \dfrac{7\sqrt{46}}{69},\ y = \dfrac{4\sqrt{46}}{69}$ (thỏa mãn điều kiện đề bài) thì $K = \dfrac{26}{23}$. Vậy giá trị lớn nhất của $K$ bằng $\dfrac{26}{23}$.

*Nhận xét.* Ta có thể tìm số $-\dfrac{13}{23}$ bằng cách xét $K + \alpha A = (3\alpha + 1)x^2 + (\alpha + 3)xy + (2\alpha - 1)y^2$ và giải phương trình $4(3\alpha + 1)(2\alpha - 1) - (\alpha + 3)^2 = 0$.

**Thí dụ 5 (ĐH khối B, 2008).**
*Cho hai số thực $x, y$ thay đổi thỏa mãn hệ thức $x^2 + y^2 = 1$. Tìm giá trị nhỏ nhất và giá trị lớn nhất của biểu thức $P = \dfrac{2(x^2 + 6xy)}{1 + 2xy + 2y^2}$.*

**Lời giải.** Ta có:
- $P - 3 = \dfrac{2(x^2 + 6xy)}{x^2 + 2xy + 3y^2} - 3 = -\dfrac{(x - 3y)^2}{x^2 + 2xy + 3y^2} \le 0 \Rightarrow P \le 3$.
  Khi $x = \dfrac{3\sqrt{10}}{10},\ y = \dfrac{\sqrt{10}}{10}$ (thỏa mãn điều kiện đề bài) thì $P = 3$. Vậy giá trị lớn nhất của $P$ là $3$.
- $P + 6 = \dfrac{2(x^2 + 6xy)}{x^2 + 2xy + 3y^2} + 6 = \dfrac{2(2x + 3y)^2}{x^2 + 2xy + 3y^2} \ge 0 \Rightarrow P \ge -6$.
  Khi $x = \dfrac{3\sqrt{13}}{13},\ y = -\dfrac{2\sqrt{13}}{13}$ (thỏa mãn điều kiện đề bài) thì $P = -6$. Vậy giá trị nhỏ nhất của $P$ là $-6$.

*Nhận xét.* Số $-3$ và số $6$ được tìm bằng cách xét
$$P + \alpha = \frac{(\alpha + 2)x^2 + 2(\alpha + 6)xy + 3\alpha y^2}{x^2 + 2xy + 3y^2}$$
và giải phương trình $4(\alpha + 2)\cdot 3\alpha - [2(\alpha + 6)]^2 = 0$.

**Thí dụ 6 (Bài 4 (143) báo Toán Tuổi thơ).**
*Cho các số thực dương $x, y, z$ thỏa mãn $\sqrt{xy} + \sqrt{yz} + \sqrt{zx} = 1$. Tìm giá trị nhỏ nhất của biểu thức*
$$P = \sqrt{2x^2 + 3xy + 4y^2} + \sqrt{2y^2 + 3yz + 4z^2} + \sqrt{2z^2 + 3zx + 4x^2}.$$

**Lời giải.** Ta có:
$$\sqrt{2x^2 + 3xy + 4y^2} = \sqrt{\frac{(7x + 11y)^2}{36} + \frac{23}{36}(x - y)^2} \ge \sqrt{\frac{(7x + 11y)^2}{36}} = \frac{7x + 11y}{6}.$$

Chứng minh tương tự cũng có:
$$\sqrt{2y^2 + 3yz + 4z^2} \ge \frac{7y + 11z}{6} \quad \text{và} \quad \sqrt{2z^2 + 3zx + 4x^2} \ge \frac{7z + 11x}{6}.$$

Từ đây suy ra:
$$P \ge 3(x + y + z) \ge 3(\sqrt{xy} + \sqrt{yz} + \sqrt{zx}) = 3 \Rightarrow P \ge 3.$$

Khi $x = y = z = \dfrac{1}{3}$ (thỏa mãn điều kiện đề bài) thì $P = 3$. Vậy giá trị nhỏ nhất của $P$ bằng $3$.

**Thí dụ 7.**
*Cho ba số thực dương $x, y, z$ thỏa mãn $xy + yz + zx = 3xyz$. Tìm giá trị lớn nhất của biểu thức*
$$P = \frac{11x + 4y}{4x^2 - xy + 2y^2} + \frac{11y + 4z}{4y^2 - yz + 2z^2} + \frac{11z + 4x}{4z^2 - zx + 2x^2}.$$

**Lời giải.** Ta có:
$$\frac{11x + 4y}{4x^2 - xy + 2y^2} \le \frac{9}{2x + y},\ \forall x, y \in \mathbb{R}^+ \quad (1).$$

Thật vậy:
$$(1) \Leftrightarrow (2x + y)(11x + 4y) \le 9(4x^2 - xy + 2y^2),\ \forall x, y \in \mathbb{R}^+ \Leftrightarrow 14(x - y)^2 \ge 0,\ \forall x, y \in \mathbb{R}^+ \quad (2).$$

Rõ ràng $(2)$ đúng, vậy $(1)$ đúng. Mặt khác:
$$\frac{9}{2x + y} = \frac{(1 + 1 + 1)^2}{x + x + y} \le \frac{1^2}{x} + \frac{1^2}{x} + \frac{1^2}{y} = \frac{2}{x} + \frac{1}{y}.$$

Từ đây suy ra:
$$\frac{11x + 4y}{4x^2 - xy + 2y^2} \le \frac{2}{x} + \frac{1}{y}.$$

Chứng minh tương tự cũng có:
$$\frac{11y + 4z}{4y^2 - yz + 2z^2} \le \frac{2}{y} + \frac{1}{z};\quad \frac{11z + 4x}{4z^2 - zx + 2x^2} \le \frac{2}{z} + \frac{1}{x}.$$

Suy ra:
$$P \le 3\left(\frac{1}{x} + \frac{1}{y} + \frac{1}{z}\right) = 3\left(\frac{xy + yz + zx}{xyz}\right) = 9.$$

Khi $x = y = z = 1$ (thỏa mãn điều kiện đề bài) thì $P = 9$. Vậy giá trị lớn nhất của $P$ bằng $9$.

*Nhận xét.* BĐT $(1)$ có được bằng cách: Tìm $\alpha, \beta$ sao cho $\dfrac{11x + 4y}{4x^2 - xy + 2y^2} \le \dfrac{1}{\alpha x + \beta y}$ đúng với $\forall x, y \in \mathbb{R}^+$ đồng thời dấu "$=$" xảy ra khi và chỉ khi $x = y$.

**Thí dụ 8 (Thi vào 10, THPT chuyên Lê Quý Đôn, Vũng Tàu, 2020).**
*Cho các số thực dương $a, b$. Tìm giá trị lớn nhất của biểu thức*
$$P = (a + b)\left(\frac{1}{\sqrt{a^2 - ab + 2b^2}} + \frac{1}{\sqrt{2a^2 - ab + b^2}}\right).$$

**Lời giải.** Với mọi số thực dương $a, b$ ta có:
$$\begin{aligned}
P &= \sqrt{2}(a + b)\left(\frac{1}{\sqrt{a^2 + 3b^2 + (a - b)^2}} + \frac{1}{\sqrt{3a^2 + b^2 + (a - b)^2}}\right) \\
&\le \sqrt{2}(a + b)\left(\frac{1}{\sqrt{a^2 + 3b^2}} + \frac{1}{\sqrt{3a^2 + b^2}}\right) \\
&= \sqrt{2}\left(\sqrt{\frac{(b + a)^2}{(a^2 + b^2) + 2b^2}} + \sqrt{\frac{(a + b)^2}{(a^2 + b^2) + 2a^2}}\right) \\
&\le \sqrt{2}\left(\sqrt{\frac{a^2}{a^2 + b^2} + \frac{b^2}{2b^2}} + \sqrt{\frac{b^2}{a^2 + b^2} + \frac{a^2}{2a^2}}\right) \\
&\le \sqrt{2}\sqrt{2\left(\frac{a^2}{a^2 + b^2} + \frac{b^2}{2b^2} + \frac{b^2}{a^2 + b^2} + \frac{a^2}{2a^2}\right)} = 2\sqrt{2}.
\end{aligned}$$

Khi $a = b = 1$ thì $P = 2\sqrt{2}$. Vậy $\max P = 2\sqrt{2}$.

## 3. Bài tập vận dụng

**Bài 1 (ĐH khối A, 2003).** Cho ba số thực dương thỏa mãn $x + y + z = 1$. Chứng minh rằng
$$\sqrt{x^2 + \frac{1}{x^2}} + \sqrt{y^2 + \frac{1}{y^2}} + \sqrt{z^2 + \frac{1}{z^2}} \ge \sqrt{82}.$$

**Bài 2 (Bài T9/419 Tạp chí Toán học & Tuổi trẻ).** Cho ba số thực dương $a, b, c$ thỏa mãn
$$15\left(\frac{1}{a^2} + \frac{1}{b^2} + \frac{1}{c^2}\right) = 10\left(\frac{1}{ab} + \frac{1}{bc} + \frac{1}{ca}\right) + 2012.$$
Tìm giá trị nhỏ nhất của biểu thức
$$P = \frac{1}{\sqrt{5a^2 + 2ab + 2b^2}} + \frac{1}{\sqrt{5b^2 + 2bc + 2c^2}} + \frac{1}{\sqrt{5c^2 + 2ca + 2a^2}}.$$

**Bài 3 (Bài T11/423 Tạp chí Toán học & Tuổi trẻ).** Giải hệ phương trình
$$\begin{cases} \sqrt{5x^2 + 2xy + 2y^2} + \sqrt{2x^2 + 2xy + 5y^2} = 3(x + y) \\ \sqrt{2x + y + 1} + 2\sqrt[3]{7x + 12y + 8} = 2xy + y + 5 \end{cases}.$$

**Bài 4 (Thi vào 10 chuyên KHTN, ĐHQG Hà Nội, 2009–2010, vòng 2).** Chứng minh rằng với mọi số thực dương $a, b, c$ ta có
$$\frac{a^2}{\sqrt{3a^2 + 8b^2 + 14ab}} + \frac{b^2}{\sqrt{3b^2 + 8c^2 + 14bc}} + \frac{c^2}{\sqrt{3c^2 + 8a^2 + 14ca}} \ge \frac{a + b + c}{5}.$$

**Bài 5.** Cho hai số thực $x, y$ thỏa mãn $x^2 + 2xy + 4y^2 = 3$. Tìm giá trị lớn nhất và giá trị nhỏ nhất của biểu thức $K = x^2 + 6xy + 12y^2$.

**Bài 6.** Cho hai số thực $x, y$ thỏa mãn $x^2 + y^2 > 0$. Tìm giá trị lớn nhất và giá trị nhỏ nhất của biểu thức $A = \dfrac{2x^2 - 2xy + 9y^2}{x^2 + 2xy + 5y^2}$.

**Bài 7 (Thi HSG TP. Bắc Ninh, lớp 8, 2020–2021).** Cho ba số thực $a, b, c$ đôi một khác nhau. Chứng minh
$$\frac{a^2 + b^2}{(a - b)^2} + \frac{b^2 + c^2}{(b - c)^2} + \frac{c^2 + a^2}{(c - a)^2} \ge \frac{5}{2}.$$

**Bài 8.** Với hai số thực $x, y$ thỏa mãn $x^2 + y^2 > 0$. Tìm giá trị nhỏ nhất của biểu thức
$$A = \frac{2x + 4y + 3}{x^2 + 2xy + 4y^2}.$$
