---
layout: thtt_article
title: "Sử dụng phương pháp thế biến để chứng minh bất đẳng thức"
slug: "05-su-dung-phuong-phap-the-bien-chung-minh-bat-dang-thuc"
section: "Phương pháp giải toán"
author: "Trịnh Xuân Lưu (GV THPT chuyên Bình Long, Bình Phước)"
issue: 538
month: 4
year: 2022
magazine_pages: "17–20, 24"
pages: "17–20, 24"
lang: vi
permalink: /thtt/538/05-su-dung-phuong-phap-the-bien-chung-minh-bat-dang-thuc/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/538/photos/sec-ppgt.webp' | relative_url }}" alt="Chuyên mục Phương pháp giải toán">
</figure>

Trong nhiều bài toán bất đẳng thức, chính giả thiết ràng buộc giữa các biến lại gợi ý trực tiếp phép đổi biến phù hợp. Bài viết trình bày hai dạng điều kiện quen thuộc cùng cách thế biến tương ứng, kết hợp các bất đẳng thức cổ điển như Cauchy, Bunyakovsky, Schwarz và Schur.

## Dạng 1. Giả thiết có $abc = 1$ (hoặc bất đẳng thức đồng bậc có thể chuẩn hóa $abc = 1$)

Khi gặp điều kiện $abc = 1$ (với $a, b, c > 0$), ta thường định hướng thế biến theo một trong hai cách:
$$a = \frac{x}{y},\ b = \frac{y}{z},\ c = \frac{z}{x} \qquad \text{hoặc} \qquad a = \frac{1}{x},\ b = \frac{1}{y},\ c = \frac{1}{z}.$$

**Thí dụ 1.** Với $a, b, c > 0$, chứng minh rằng:
$$\frac{ac}{ac + 2b^2} + \frac{ba}{ba + 2c^2} + \frac{cb}{cb + 2a^2} \ge 1 \quad (*).$$
*(Bản in ghi mẫu cuối là $cb + a^2$, thực chất theo đối xứng hoán vị và phép biến đổi ngay bên dưới là $cb + 2a^2$.)*

*Hướng dẫn.* Chia cả tử và mẫu từng phân thức cho $b^2, c^2, a^2$ hoặc viết lại:
$$\text{VT}(*) = \frac{\frac{a}{b}}{\frac{a}{b} + 2\frac{b}{c}} + \frac{\frac{b}{c}}{\frac{b}{c} + 2\frac{c}{a}} + \frac{\frac{c}{a}}{\frac{c}{a} + 2\frac{a}{b}} \ge 1 \quad (**).$$
Đặt $x = \dfrac{a}{b},\ y = \dfrac{b}{c},\ z = \dfrac{c}{a}$, bất đẳng thức $(**)$ trở thành
$$\frac{x}{x + 2y} + \frac{y}{y + 2z} + \frac{z}{z + 2x} \ge 1.$$
Theo bất đẳng thức Schwarz:
$$\text{VT} = \frac{x^2}{x^2 + 2xy} + \frac{y^2}{y^2 + 2yz} + \frac{z^2}{z^2 + 2zx} \ge \frac{(x + y + z)^2}{x^2 + y^2 + z^2 + 2xy + 2yz + 2zx} = 1 = \text{VP}.$$
Đẳng thức xảy ra khi và chỉ khi $x = y = z \Leftrightarrow a = b = c$.

**Thí dụ 2.** Cho $a, b, c > 0$ thỏa mãn $abc = 1$. Chứng minh rằng:
$$\frac{1}{a^5(b + 2c)^2} + \frac{1}{b^5(c + 2a)^2} + \frac{1}{c^5(a + 2b)^2} \ge \frac{1}{3}.$$

*Hướng dẫn.* Đặt $a = \dfrac{1}{x},\ b = \dfrac{1}{y},\ c = \dfrac{1}{z} \Rightarrow xyz = 1$. Bất đẳng thức trở thành:
$$\frac{x^3}{(2y + z)^2} + \frac{y^3}{(2z + x)^2} + \frac{z^3}{(2x + y)^2} \ge \frac{1}{3}.$$
Áp dụng bất đẳng thức Cauchy:
$$\frac{x^3}{(2y + z)^2} + \frac{2y + z}{27} + \frac{2y + z}{27} \ge \frac{x}{3}.$$
Cộng ba bất đẳng thức tương tự, suy ra:
$$\frac{x^3}{(2y + z)^2} + \frac{y^3}{(2z + x)^2} + \frac{z^3}{(2x + y)^2} \ge \frac{1}{9}(x + y + z) \ge \frac{1}{3}.$$
Đẳng thức xảy ra khi và chỉ khi $x = y = z = 1 \Leftrightarrow a = b = c = 1$.

**Thí dụ 3.** Cho $a, b, c > 0$ thỏa mãn $abc = 1$. Chứng minh rằng:
$$\frac{a^2}{1 + 2ab} + \frac{b^2}{1 + 2bc} + \frac{c^2}{1 + 2ca} \ge \frac{a}{ab + b + 1} + \frac{b}{bc + c + 1} + \frac{c}{ca + a + 1}.$$

*Hướng dẫn.* Đặt $a = \dfrac{x}{y},\ b = \dfrac{y}{z},\ c = \dfrac{z}{x}$, bất đẳng thức trở thành:
$$\frac{x^2 z}{y^2(2x + z)} + \frac{y^2 x}{z^2(2y + x)} + \frac{z^2 y}{x^2(2z + y)} \ge \frac{\dfrac{xy}{z} + \dfrac{yz}{x} + \dfrac{zx}{y}}{x + y + z}.$$
Theo bất đẳng thức Schwarz:
$$\text{VT} = \frac{\dfrac{x^2 z^2}{y^2}}{2xz + z^2} + \frac{\dfrac{y^2 x^2}{z^2}}{2xy + x^2} + \frac{\dfrac{z^2 y^2}{x^2}}{2yz + y^2} \ge \frac{\left(\dfrac{xy}{z} + \dfrac{yz}{x} + \dfrac{zx}{y}\right)^2}{(x + y + z)^2}.$$
Ta chỉ cần chứng minh $\dfrac{xy}{z} + \dfrac{yz}{x} + \dfrac{zx}{y} \ge x + y + z$, điều này dễ dàng suy ra từ bất đẳng thức Bunyakovsky.

**Thí dụ 4.** Cho $a, b, c > 0$. Chứng minh rằng:
$$\frac{a^3 + b^3 + c^3}{2abc} + \frac{a^2 + b^2}{c^2 + ab} + \frac{b^2 + c^2}{a^2 + bc} + \frac{c^2 + a^2}{b^2 + ac} \ge \frac{9}{2}.$$

*Hướng dẫn.* Viết lại bất đẳng thức:
$$\frac{1}{2}\left(\frac{a}{b}\cdot\frac{a}{c} + \frac{b}{a}\cdot\frac{b}{c} + \frac{c}{a}\cdot\frac{c}{b}\right) + \frac{\dfrac{a}{b} + \dfrac{b}{a}}{\dfrac{c}{a}\cdot\dfrac{c}{b} + 1} + \frac{\dfrac{b}{c} + \dfrac{c}{b}}{\dfrac{a}{b}\cdot\dfrac{a}{c} + 1} + \frac{\dfrac{c}{a} + \dfrac{a}{c}}{\dfrac{b}{a}\cdot\dfrac{b}{c} + 1} \ge \frac{9}{2} \quad (1).$$
Đặt $x = \dfrac{a}{b},\ y = \dfrac{b}{c},\ z = \dfrac{c}{a} \Rightarrow xyz = 1$. Khi đó $(1)$ trở thành:
$$\frac{1}{2}\left(\frac{x}{z} + \frac{y}{x} + \frac{z}{y}\right) + \frac{(x^2 + 1)y}{x(y + z)} + \frac{(y^2 + 1)z}{y(z + x)} + \frac{(z^2 + 1)x}{z(x + y)} \ge \frac{9}{2} \quad (*).$$
Biến đổi vế trái:
$$\text{VT}(*) = \frac{1}{2}\left(\frac{x + z}{z} + \frac{x + y}{x} + \frac{y + z}{y}\right) + \frac{xy}{y + z} + \frac{yz}{x + z} + \frac{zx}{x + y} + \frac{y}{x(y + z)} + \frac{z}{y(x + z)} + \frac{x}{z(x + y)} - \frac{3}{2}$$
$$= \left(\frac{x + z}{4z} + \frac{yz}{x + z}\right) + \left(\frac{x + y}{4x} + \frac{zx}{x + y}\right) + \left(\frac{y + z}{4y} + \frac{xy}{y + z}\right) + \left(\frac{x + z}{4z} + \frac{z}{y(x + z)}\right) + \left(\frac{x + y}{4x} + \frac{x}{z(x + y)}\right) + \left(\frac{y + z}{4y} + \frac{y}{x(y + z)}\right) - \frac{3}{2}$$
$$\ge \sqrt{y} + \sqrt{z} + \sqrt{x} + \sqrt{\frac{1}{y}} + \sqrt{\frac{1}{z}} + \sqrt{\frac{1}{x}} - \frac{3}{2} \ge 6 - \frac{3}{2} = \frac{9}{2} = \text{VP}(*).$$
Đẳng thức xảy ra khi và chỉ khi $x = y = z = 1 \Leftrightarrow a = b = c$.

## Dạng 2. Đưa về dạng $\dfrac{a + b}{c}, \dfrac{b + c}{a}, \dfrac{c + a}{b}$ hoặc $\dfrac{a}{b + c}, \dfrac{b}{c + a}, \dfrac{c}{a + b}$ (điều kiện $xyz = x + y + z + 2$ hoặc $xy + yz + zx + 2xyz = 1$)

Dễ kiểm tra được:
- Nếu $x = \dfrac{b + c}{a},\ y = \dfrac{c + a}{b},\ z = \dfrac{a + b}{c}$ thì $xyz = x + y + z + 2$.
- Nếu $x = \dfrac{a}{b + c},\ y = \dfrac{b}{c + a},\ z = \dfrac{c}{a + b}$ thì $xy + yz + zx + 2xyz = 1$.

**Thí dụ 1** *(Bất đẳng thức Nesbitt).* Cho $a, b, c > 0$. Chứng minh rằng $\dfrac{a}{b + c} + \dfrac{b}{c + a} + \dfrac{c}{a + b} \ge \dfrac{3}{2}$.

*Hướng dẫn.* Đặt $x = \dfrac{a}{b + c},\ y = \dfrac{b}{c + a},\ z = \dfrac{c}{a + b} \Rightarrow xy + yz + zx + 2xyz = 1$. Cần chứng minh $x + y + z \ge \dfrac{3}{2}$. Ta có:
$$1 = xy + yz + zx + 2xyz \le \frac{(x + y + z)^2}{3} + 2\left(\frac{x + y + z}{3}\right)^3.$$
Đặt $t = x + y + z$, giải bất phương trình $\dfrac{2t^3}{27} + \dfrac{t^2}{3} \ge 1$ thu được $t \ge \dfrac{3}{2}$.

**Thí dụ 2.** Cho $x, y, z > 0$ thỏa $xy + yz + zx + 2xyz = 1$. Chứng minh rằng:
$$\frac{1}{x} + \frac{1}{y} + \frac{1}{z} \ge 4(x + y + z).$$

*Hướng dẫn.* Đặt $x = \dfrac{a}{b + c},\ y = \dfrac{b}{c + a},\ z = \dfrac{c}{a + b}$, bất đẳng thức trở thành:
$$\frac{b + c}{a} + \frac{c + a}{b} + \frac{a + b}{c} \ge 4\left(\frac{a}{b + c} + \frac{b}{c + a} + \frac{c}{a + b}\right).$$
Cộng theo vế các bất đẳng thức cơ bản $\dfrac{4a}{b + c} \le \dfrac{a}{b} + \dfrac{a}{c},\ \dfrac{4b}{c + a} \le \dfrac{b}{c} + \dfrac{b}{a},\ \dfrac{4c}{a + b} \le \dfrac{c}{a} + \dfrac{c}{b}$ ta có điều phải chứng minh.

**Thí dụ 3.** Chứng minh rằng nếu $x, y, z \ge 0$ thỏa $xy + yz + zx + xyz = 4$ thì $x + y + z \ge xy + yz + zx$.

*Hướng dẫn.* Viết lại giả thiết: $\dfrac{x}{2}\cdot\dfrac{y}{2} + \dfrac{y}{2}\cdot\dfrac{z}{2} + \dfrac{z}{2}\cdot\dfrac{x}{2} + 2\cdot\dfrac{x}{2}\cdot\dfrac{y}{2}\cdot\dfrac{z}{2} = 1$. Đặt $x = \dfrac{2a}{b + c},\ y = \dfrac{2b}{c + a},\ z = \dfrac{2c}{a + b}$. Bất đẳng thức trở thành:
$$\frac{a}{b + c} + \frac{b}{c + a} + \frac{c}{a + b} \ge \frac{2ab}{(c + a)(c + b)} + \frac{2bc}{(a + b)(a + c)} + \frac{2ca}{(b + c)(b + a)}$$
$$\Leftrightarrow a(a - b)(a - c) + b(b - a)(b - c) + c(c - a)(c - b) \ge 0,$$
đúng theo bất đẳng thức Schur.

**Thí dụ 4.** Chứng minh rằng nếu $x, y, z > 0$ và $xyz = x + y + z + 2$ thì
$$2(\sqrt{xy} + \sqrt{yz} + \sqrt{zx}) \le x + y + z + 6.$$

*Hướng dẫn.* Biến đổi tương đương thành $\sqrt{x} + \sqrt{y} + \sqrt{z} \le \sqrt{2(x + y + z + 3)} \quad (*)$. Đặt $x = \dfrac{b + c}{a},\ y = \dfrac{c + a}{b},\ z = \dfrac{a + b}{c}$, bất đẳng thức $(*)$ trở thành:
$$\sqrt{b + c}\cdot\frac{1}{\sqrt{a}} + \sqrt{c + a}\cdot\frac{1}{\sqrt{b}} + \sqrt{a + b}\cdot\frac{1}{\sqrt{c}} \le \sqrt{2(a + b + c)\left(\frac{1}{a} + \frac{1}{b} + \frac{1}{c}\right)},$$
hiển nhiên đúng theo bất đẳng thức Bunyakovsky.

**Thí dụ 5.** Cho $x, y, z > 0$ thỏa $xyz = x + y + z + 2$. Chứng minh rằng:
$$xyz - 2\left(\frac{1}{x} + \frac{1}{y} + \frac{1}{z}\right) \ge 5.$$

*Hướng dẫn.* Bất đẳng thức tương đương $x + y + z - 2\left(\dfrac{1}{x} + \dfrac{1}{y} + \dfrac{1}{z}\right) \ge 3$. Đặt $x = \dfrac{b + c}{a},\ y = \dfrac{c + a}{b},\ z = \dfrac{a + b}{c}$, biến đổi đưa về:
$$(a + b + c)\left(\frac{1}{a} + \frac{1}{b} + \frac{1}{c}\right) \ge 2(a + b + c)\left(\frac{1}{b + c} + \frac{1}{c + a} + \frac{1}{a + b}\right) \Leftrightarrow \frac{1}{a} + \frac{1}{b} + \frac{1}{c} \ge \frac{2}{b + c} + \frac{2}{c + a} + \frac{2}{a + b},$$
đúng do $\dfrac{1}{a} + \dfrac{1}{b} \ge \dfrac{4}{a + b}$ và hai bất đẳng thức tương tự.

**Thí dụ 6.** Chứng minh rằng với $a, b, c > 0$ ta có:
$$\frac{(2a + b + c)^2}{2a^2 + (b + c)^2} + \frac{(2b + c + a)^2}{2b^2 + (c + a)^2} + \frac{(2c + a + b)^2}{2c^2 + (a + b)^2} \le 8.$$

*Hướng dẫn.* Chia tử và mẫu mỗi phân thức cho $a^2, b^2, c^2$ rồi đặt $x = \dfrac{b + c}{a},\ y = \dfrac{c + a}{b},\ z = \dfrac{a + b}{c} \Rightarrow xyz = x + y + z + 2$. Bất đẳng thức trở thành:
$$\frac{(2 + x)^2}{2 + x^2} + \frac{(2 + y)^2}{2 + y^2} + \frac{(2 + z)^2}{2 + z^2} \le 8 \Leftrightarrow \frac{(x - 1)^2}{x^2 + 2} + \frac{(y - 1)^2}{y^2 + 2} + \frac{(z - 1)^2}{z^2 + 2} \ge \frac{1}{2} \quad (**).$$
Theo bất đẳng thức Schwarz: $\text{VT}(**) \ge \dfrac{(x + y + z - 3)^2}{x^2 + y^2 + z^2 + 6}$. Cần chứng minh $2(x + y + z - 3)^2 \ge x^2 + y^2 + z^2 + 6 \Leftrightarrow (x + y + z - 6)^2 + 2(xy + xz + yz) \ge 24$. Ta chỉ cần chứng minh $xy + xz + yz \ge 12$. Từ $xyz = x + y + z + 2 \ge 3\sqrt[3]{xyz} + 2$, đặt $t = \sqrt[3]{xyz}$ giải $t^3 \ge 3t + 2$ được $t \ge 2 \Rightarrow xyz \ge 8$, suy ra $xy + yz + zx \ge 3\sqrt[3]{x^2 y^2 z^2} \ge 12$ (đpcm).

## Bài tập rèn luyện

**Bài 1.** Cho $a, b, c > 0$ thỏa $abc = 1$. Chứng minh rằng:
$$\frac{b + c}{\sqrt{a}} + \frac{c + a}{\sqrt{b}} + \frac{a + b}{\sqrt{c}} \ge \sqrt{a} + \sqrt{b} + \sqrt{c} + 3.$$

**Bài 2.** Cho $a, b, c > 0$ thỏa $abc = 1$. Chứng minh rằng:
$$\frac{a^2}{1 + 2ab} + \frac{b^2}{1 + 2bc} + \frac{c^2}{1 + 2ca} \ge \frac{a}{ab + b + 1} + \frac{b}{bc + c + 1} + \frac{c}{ca + a + 1}.$$

**Bài 3.** Cho $a, b, c > 0$. Chứng minh rằng:
$$\frac{a^3 b}{a^4 + a^2 b^2 + b^4} + \frac{b^3 c}{b^4 + b^2 c^2 + c^4} + \frac{c^3 a}{c^4 + c^2 a^2 + a^4} \le 1.$$

**Bài 4.** Cho $x, y, z > 0$ thỏa $xy + yz + zx + 2xyz = 1$. Chứng minh rằng:
a) $xyz \le \dfrac{1}{8}$; &emsp; b) $xy + yz + zx \ge \dfrac{3}{4}$.

**Bài 5.** Cho $x, y, z > 0$ thỏa $xy + yz + zx + xyz = 4$. Chứng minh rằng:
a) $\sqrt{\dfrac{x + 2}{3}} + \sqrt{\dfrac{y + 2}{3}} + \sqrt{\dfrac{z + 2}{3}} \ge 3$; &emsp; b) $\dfrac{x}{\sqrt{y + z}} + \dfrac{y}{\sqrt{z + x}} + \dfrac{z}{\sqrt{x + y}} \ge \dfrac{x + y + z}{\sqrt{2}}$.

**Bài 6.** Cho $a, b, c > 0$. Chứng minh rằng:
$$\frac{(a + b)^2}{c(2c + a + b)} + \frac{(b + c)^2}{a(2a + b + c)} + \frac{(c + a)^2}{b(2b + c + a)} \ge 2\left(\frac{a}{b + c} + \frac{b}{c + a} + \frac{c}{a + b}\right).$$

**Bài 7.** Cho $x, y, z > 0$ thỏa $xyz = x + y + z + 2$. Chứng minh rằng:
a) $xyz(x - 1)(y - 1)(z - 1) \le 8$; &emsp; b) $xy + yz + zx \ge 2(x + y + z)$; &emsp; c) $\sqrt{x} + \sqrt{y} + \sqrt{z} \le \dfrac{3}{2}\sqrt{xyz}$.

**Bài 8.** Chứng minh rằng với $a, b, c > 0$ thì:
$$\frac{(b + c - a)^2}{(b + c)^2 + a^2} + \frac{(c + a - b)^2}{(c + a)^2 + b^2} + \frac{(a + b - c)^2}{(a + b)^2 + c^2} \ge \frac{3}{5}.$$
