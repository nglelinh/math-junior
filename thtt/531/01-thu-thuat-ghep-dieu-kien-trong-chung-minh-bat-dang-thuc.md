---
layout: thtt_article
title: "Thủ thuật ghép điều kiện trong chứng minh bất đẳng thức"
slug: "01-thu-thuat-ghep-dieu-kien-trong-chung-minh-bat-dang-thuc"
section: "Dành cho Trung học Cơ sở"
author: "Bùi Minh Trung"
issue: 531
month: 9
year: 2021
magazine_pages: "1–4"
pages: "1–4"
lang: vi
permalink: /thtt/531/01-thu-thuat-ghep-dieu-kien-trong-chung-minh-bat-dang-thuc/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/531/photos/sec-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho Trung học Cơ sở">
</figure>

*BÙI MINH TRUNG (GV THCS Mỹ Long Nam, Cầu Ngang, Trà Vinh)*

Bất đẳng thức mà các biến của nó bị ràng buộc thêm bởi một đẳng thức, bất đẳng thức khác được xem như bất đẳng thức có ràng buộc điều kiện. Khi chứng minh bất đẳng thức dạng này thông thường chúng ta sẽ biến đổi biểu thức cần chứng minh làm xuất hiện điều kiện hoặc biến đổi biểu thức điều kiện đi đến bất đẳng thức cần chứng minh. Sau đây tác giả xin giới thiệu một thủ thuật ghép điều kiện vào biểu thức trong chứng minh bất đẳng thức. Đây là thủ thuật hay và hiệu quả nhằm làm mất đi điều kiện đưa bài toán trở về bài toán chứng minh không điều kiện có thể được dùng để tham khảo.

**Thí dụ 1.** *Cho hai số thực không âm $x$ và $y$ thỏa mãn: $-x - \sqrt{xy} + 4y - 4\sqrt{y} + 16 = 0$. Tìm giá trị nhỏ nhất của biểu thức $P = 2x - 3\sqrt{xy} + y$.*

**Hướng dẫn.** Ta có:
$$\begin{aligned}
P &= -x - \sqrt{xy} + 4y - 4\sqrt{y} + 16 + 2x - 3\sqrt{xy} + y \\
&= x - 4\sqrt{xy} + 5y - 4\sqrt{y} + 16 \\
&= (x - 4\sqrt{xy} + 4y) + (y - 4\sqrt{y} + 4) + 12 \\
&= (\sqrt{x} - 2\sqrt{y})^2 + (\sqrt{y} - 2)^2 + 12 \ge 12.
\end{aligned}$$
Vậy $\min P = 12$ tại $x = 16;\ y = 4$.

**Thí dụ 2.** *Cho các số thực $a, b, c > 0$ và $ab + bc + ca = 1$. Chứng minh rằng:*
$$\sqrt{a^2 + 1} + \sqrt{b^2 + 1} + \sqrt{c^2 + 1} \le 2(a + b + c).$$

**Hướng dẫn.** Ta có:
$$\begin{aligned}
2\sqrt{a^2 + 1} &= 2\sqrt{a^2 + ab + bc + ca} \\
&= 2\sqrt{(a + b)(a + c)} \\
&\le 2a + b + c.
\end{aligned}$$
Tương tự: $2\sqrt{b^2 + 1} \le 2b + a + c$; $2\sqrt{c^2 + 1} \le 2c + a + b$.

Cộng vế theo vế ba bất đẳng thức trên ta được:
$$2(\sqrt{a^2 + 1} + \sqrt{b^2 + 1} + \sqrt{c^2 + 1}) \le 4(a + b + c).$$
Suy ra đpcm.

**Thí dụ 3 (Đề thi chuyên Toán tỉnh Trà Vinh, năm học 2014 – 2015).** *Cho các số thực $a, b, c, d$ thỏa mãn $a + b + c + d = 2$. Chứng minh rằng:*
$$a^2 + b^2 + c^2 + d^2 \ge 1.$$

**Hướng dẫn.** Ta có:
$$\begin{aligned}
a^2 + b^2 + c^2 + d^2 &= a^2 + b^2 + c^2 + d^2 - 2 + 2 \\
&= a^2 + b^2 + c^2 + d^2 - a - b - c - d + 2 \\
&= \left(a - \frac{1}{2}\right)^2 + \left(b - \frac{1}{2}\right)^2 + \left(c - \frac{1}{2}\right)^2 + \left(d - \frac{1}{2}\right)^2 + 1 \\
&\ge 1.
\end{aligned}$$
Vậy $a^2 + b^2 + c^2 + d^2 \ge 1$.

Dấu "=" xảy ra khi $a = b = c = d = \dfrac{1}{2}$.

**Thí dụ 4.** *Cho các số thực dương $a, b, c$ thỏa mãn: $a + b + c = 1$. Chứng minh rằng:*
$$\left(1 + \frac{1}{a}\right)\left(1 + \frac{1}{b}\right)\left(1 + \frac{1}{c}\right) \ge 64.$$

**Hướng dẫn.** Ta có:
$$\begin{aligned}
1 + \frac{1}{a} &= \frac{a + 1}{a} = \frac{a + a + b + c}{a} \\
&\ge \frac{2\sqrt{a^2} + 2\sqrt{bc}}{a} \\
&\ge \frac{2 \cdot 2\sqrt{\sqrt{a^2} \cdot \sqrt{bc}}}{a} = \frac{4\sqrt[4]{a^2 bc}}{a}.
\end{aligned}$$
Tương tự:
$$1 + \frac{1}{b} \ge \frac{4\sqrt[4]{b^2 ac}}{b};\qquad 1 + \frac{1}{c} \ge \frac{4\sqrt[4]{c^2 ab}}{c}.$$
Nhân vế theo vế ba bất đẳng thức trên ta được:
$$\left(1 + \frac{1}{a}\right)\left(1 + \frac{1}{b}\right)\left(1 + \frac{1}{c}\right) \ge 64 \frac{\sqrt[4]{(abc)^4}}{abc} = 64.$$
Đẳng thức xảy ra khi $a = b = c = \dfrac{1}{3}$.

**Thí dụ 5 (Đề tuyển sinh vào lớp 10, tỉnh Bắc Ninh, năm học 2018 – 2019).** *Cho các số dương $a, b, c$ thỏa mãn $a + b + c = 3$. Tìm giá trị nhỏ nhất của $A = 4a^2 + 6b^2 + 3c^2$.*

*(Ghi chú: Bản in tạp chí ghi nhầm "giá trị lớn nhất" ở đề bài, phần Hướng dẫn tìm $\min A$.)*

**Hướng dẫn.** Ta có:
$$\begin{aligned}
A &= 4a^2 + 6b^2 + 3c^2 = 4a^2 + 6b^2 + 3c^2 - 24 + 24 \\
&= 4a^2 + 6b^2 + 3c^2 - 8a - 8b - 8c + 24 \\
&= 4(a - 1)^2 + 6\left(b - \frac{2}{3}\right)^2 + 3\left(c - \frac{4}{3}\right)^2 + 12 \ge 12.
\end{aligned}$$
Vậy $\min A = 12$ tại $a = 1;\ b = \dfrac{2}{3};\ c = \dfrac{4}{3}$.

**Thí dụ 6.** *Cho các số dương $x, y, z$ thỏa mãn $x + y + z = 3$. Tìm giá trị lớn nhất của*
$$B = \sqrt{\frac{xy}{xy + 3z}} + \sqrt{\frac{yz}{yz + 3x}} + \sqrt{\frac{zx}{zx + 3y}}.$$

**Hướng dẫn.** Ta thấy con số $3$ xuất hiện trong điều kiện và trong biểu thức $B$. Đây là điểm then chốt cho lời giải bài toán này.

Ta có:
$$\begin{aligned}
\sqrt{\frac{xy}{xy + 3z}} &= \sqrt{\frac{xy}{xy + z(x + y + z)}} \\
&= \sqrt{\frac{xy}{(x + z)(y + z)}} \\
&\le \frac{1}{2}\left(\frac{x}{x + z} + \frac{y}{y + z}\right).
\end{aligned}$$
Tương tự:
$$\sqrt{\frac{yz}{yz + 3x}} \le \frac{1}{2}\left(\frac{y}{y + x} + \frac{z}{z + x}\right);\qquad \sqrt{\frac{zx}{zx + 3y}} \le \frac{1}{2}\left(\frac{z}{z + y} + \frac{x}{x + y}\right).$$
Do đó:
$$B = \sqrt{\frac{xy}{xy + 3z}} + \sqrt{\frac{yz}{yz + 3x}} + \sqrt{\frac{zx}{zx + 3y}} \le \frac{3}{2}.$$
Vậy $\max B = \dfrac{3}{2}$ khi $x = y = z = 1$.

*Nhận xét.* Ở thí dụ trên con số $3$ rất dễ nhận dạng vị trí thay vào trong biểu thức. Nếu điều kiện là số $1$ thì hơi khó nhìn và đòi hỏi người giải phải mất nhiều thời gian hơn trong việc ghép điều kiện.

**Thí dụ 7.** *Cho các số thực dương $a, b, c$ thỏa mãn $abc = 1$. Chứng minh rằng:*
$$\frac{1}{a + b + 1} + \frac{1}{b + c + 1} + \frac{1}{c + a + 1} \le 1.$$

**Hướng dẫn.** Ta thay điều kiện $abc = 1$ bởi điều kiện $\sqrt[3]{abc} = 1$ thì bất đẳng thức cần chứng minh sẽ có dạng:
$$\frac{1}{a + b + \sqrt[3]{abc}} + \frac{1}{b + c + \sqrt[3]{abc}} + \frac{1}{c + a + \sqrt[3]{abc}} \le \frac{1}{\sqrt[3]{abc}}.$$
Đặt $x = \sqrt[3]{a} > 0;\ y = \sqrt[3]{b} > 0;\ z = \sqrt[3]{c} > 0$, ta được:
$$\frac{1}{x^3 + y^3 + xyz} + \frac{1}{y^3 + z^3 + xyz} + \frac{1}{z^3 + x^3 + xyz} \le \frac{1}{xyz}.$$
Mặt khác: $x^3 + y^3 \ge xy(x + y) \Rightarrow x^3 + y^3 + xyz \ge xy(x + y + z)$
$$\Rightarrow \frac{1}{x^3 + y^3 + xyz} \le \frac{1}{xy(x + y + z)} = \frac{1}{xyz} \cdot \frac{z}{x + y + z}.$$
Tương tự:
$$\frac{1}{y^3 + z^3 + xyz} \le \frac{1}{xyz} \cdot \frac{x}{x + y + z};\qquad \frac{1}{z^3 + x^3 + xyz} \le \frac{1}{xyz} \cdot \frac{y}{x + y + z}.$$
Cộng vế theo vế ba bất đẳng thức trên ta được điều phải chứng minh.

**Thí dụ 8.** *Cho các số thực dương $a, b, c$ thỏa mãn $a + b + c = 3$. Chứng minh rằng:*
$$\frac{ab}{\sqrt{c^2 + 3}} + \frac{bc}{\sqrt{a^2 + 3}} + \frac{ac}{\sqrt{b^2 + 3}} \le \frac{3}{2}.$$

**Hướng dẫn.** Ta có:
$$3(ab + bc + ca) \le (a + b + c)^2 = 9 \Rightarrow ab + bc + ca \le 3.$$
Suy ra:
$$\frac{1}{\sqrt{c^2 + 3}} \le \frac{1}{\sqrt{c^2 + ab + bc + ca}} = \frac{1}{\sqrt{(a + c)(b + c)}} \le \frac{1}{2}\left(\frac{1}{a + c} + \frac{1}{b + c}\right).$$
Do đó:
$$\frac{ab}{\sqrt{c^2 + 3}} \le \frac{1}{2}\left(\frac{ab}{a + c} + \frac{ab}{b + c}\right).$$
Tương tự:
$$\frac{bc}{\sqrt{a^2 + 3}} \le \frac{1}{2}\left(\frac{bc}{b + a} + \frac{bc}{c + a}\right);\qquad \frac{ac}{\sqrt{b^2 + 3}} \le \frac{1}{2}\left(\frac{ac}{a + b} + \frac{ac}{c + b}\right).$$
Cộng ba bất đẳng thức trên theo vế ta có:
$$\frac{ab}{\sqrt{c^2 + 3}} + \frac{bc}{\sqrt{a^2 + 3}} + \frac{ac}{\sqrt{b^2 + 3}} \le \frac{1}{2}(a + b + c) = \frac{3}{2}.$$
Dấu đẳng thức xảy ra khi $a = b = c = 1$.

**Thí dụ 9 (Trích đề Toán chuyên tỉnh Quảng Ngãi, năm học 2021 – 2022).** *Cho các số thực $a, b, c$ đôi một khác nhau và thỏa mãn $(c + a)(c + b) = 4$. Chứng minh rằng:*
$$\frac{1}{(a - b)^2} + \frac{1}{(c + a)^2} + \frac{1}{(c + b)^2} \ge 1.$$

**Hướng dẫn.** Khai thác giả thiết $(c + a)(c + b) = 4$ dưới dạng $\dfrac{2}{(c + a)(c + b)} = \dfrac{1}{2}$, ta có:
$$\begin{aligned}
\text{VT} &= \frac{1}{(a - b)^2} + \frac{1}{(c + a)^2} + \frac{1}{(c + b)^2} - \frac{2}{(c + a)(c + b)} + \frac{1}{2} \\
&= \frac{1}{(a - b)^2} + \left(\frac{1}{c + a} - \frac{1}{c + b}\right)^2 + \frac{1}{2} \\
&= \frac{1}{(a - b)^2} + \frac{(a - b)^2}{16} + \frac{1}{2} \\
&\ge 2\sqrt{\frac{1}{(a - b)^2} \cdot \frac{(a - b)^2}{16}} + \frac{1}{2} = 1.
\end{aligned}$$
Dấu bằng xảy ra khi $\begin{cases} \lvert a - b \rvert = 2 \\ (c + a)(c + b) = 4 \end{cases}$.

**Thí dụ 10 (Trích đề HSG Toán tỉnh Bạc Liêu, năm học 2014 – 2015).** *Cho $a, b, c$ là các số thực dương thỏa mãn $a^2 + b^2 + c^2 = 1$. Chứng minh*
$$\sqrt{\frac{ab + 2c^2}{1 + ab - c^2}} + \sqrt{\frac{bc + 2a^2}{1 + bc - a^2}} + \sqrt{\frac{ac + 2b^2}{1 + ac - b^2}} \ge 2 + ab + bc + ca.$$

**Hướng dẫn.** Ta có:
$$\begin{aligned}
\sqrt{\frac{ab + 2c^2}{1 + ab - c^2}} &= \sqrt{\frac{ab + 2c^2}{a^2 + b^2 + c^2 + ab - c^2}} \\
&= \sqrt{\frac{ab + 2c^2}{a^2 + b^2 + ab}} = \frac{ab + 2c^2}{\sqrt{(ab + 2c^2)(a^2 + b^2 + ab)}}.
\end{aligned}$$
Mà
$$\sqrt{(ab + 2c^2)(a^2 + b^2 + ab)} \le \frac{2c^2 + a^2 + b^2 + 2ab}{2} \le \frac{2(a^2 + b^2 + c^2)}{2} = 1,$$
suy ra:
$$\sqrt{\frac{ab + 2c^2}{1 + ab - c^2}} = \frac{ab + 2c^2}{\sqrt{(ab + 2c^2)(a^2 + b^2 + ab)}} \ge ab + 2c^2.$$
Tương tự:
$$\sqrt{\frac{ac + 2b^2}{1 + ac - b^2}} \ge ac + 2b^2;\qquad \sqrt{\frac{bc + 2a^2}{1 + bc - a^2}} \ge bc + 2a^2.$$
Suy ra:
$$\sqrt{\frac{ab + 2c^2}{1 + ab - c^2}} + \sqrt{\frac{bc + 2a^2}{1 + bc - a^2}} + \sqrt{\frac{ac + 2b^2}{1 + ac - b^2}} \ge 2(a^2 + b^2 + c^2) + ab + bc + ca.$$
Vậy
$$\sqrt{\frac{ab + 2c^2}{1 + ab - c^2}} + \sqrt{\frac{bc + 2a^2}{1 + bc - a^2}} + \sqrt{\frac{ac + 2b^2}{1 + ac - b^2}} \ge 2 + ab + bc + ca.$$
Dấu bằng xảy ra khi $a = b = c = \dfrac{\sqrt{3}}{3}$.

**Ví dụ 11 (Trích đề tuyển sinh chuyên Toán, tỉnh Nam Định, năm học 2021 – 2022).** *Cho $a, b, c > 0$ và $a + b + c = 1$. Chứng minh*
$$\frac{a + bc}{b + c} + \frac{b + ca}{c + a} + \frac{c + ab}{a + b} \ge 2.$$

**Hướng dẫn.** Thay giả thiết vào vế trái bất đẳng thức cần chứng minh ta được:
$$\frac{a(a + b + c) + bc}{b + c} + \frac{b(a + b + c) + ca}{c + a} + \frac{c(a + b + c) + ab}{a + b} \ge 2$$
$$\Leftrightarrow \frac{(a + b)(a + c)}{b + c} + \frac{(b + a)(b + c)}{c + a} + \frac{(c + a)(c + b)}{a + b} \ge 2.$$
Quan sát thấy rằng:
$$\frac{(a + b)(a + c)}{b + c} + \frac{(b + c)(b + a)}{c + a} \ge 2\sqrt{\frac{(a + b)(a + c)}{b + c} \cdot \frac{(b + c)(b + a)}{c + a}} = 2(a + b),$$
vì thế:
$$2\left(\frac{(a + b)(a + c)}{b + c} + \frac{(b + a)(b + c)}{c + a} + \frac{(c + a)(c + b)}{a + b}\right) \ge 4(a + b + c) = 4.$$
Suy ra:
$$\frac{a + bc}{b + c} + \frac{b + ca}{c + a} + \frac{c + ab}{a + b} \ge 2.$$
Dấu đẳng thức xảy ra khi $a = b = c = \dfrac{1}{3}$.

**Thí dụ 12 (Trích đề tuyển sinh chuyên Toán, tỉnh Hà Nam, năm học 2021 – 2022).** *Cho ba số thực dương $x, y, z$ thỏa mãn $x + y + z \le 1$. Chứng minh rằng:*
$$\left(\frac{1}{x^2} - 1\right)\left(\frac{1}{y^2} - 1\right)\left(\frac{1}{z^2} - 1\right) \ge 512.$$

**Hướng dẫn.** Ta có:
$$\begin{aligned}
\frac{1}{x^2} - 1 &\ge \frac{(x + y + z)^2}{x^2} - 1 \\
&= \frac{[(x + y) + (x + z)](y + z)}{x^2} \\
&\ge \frac{2\sqrt{(x + y)(x + z)} \cdot (y + z)}{x^2}.
\end{aligned}$$
Tương tự:
$$\frac{1}{y^2} - 1 \ge \frac{2\sqrt{(y + x)(y + z)} \cdot (x + z)}{y^2};\qquad \frac{1}{z^2} - 1 \ge \frac{2\sqrt{(z + x)(z + y)} \cdot (x + y)}{z^2}.$$
Nhân vế theo vế ba bất đẳng thức ta thu được:
$$\left(\frac{1}{x^2} - 1\right)\left(\frac{1}{y^2} - 1\right)\left(\frac{1}{z^2} - 1\right) \ge \frac{8(x + y)^2 (y + z)^2 (x + z)^2}{x^2 y^2 z^2}.$$
Mặt khác: $(x + y)^2 \ge 4xy;\ (y + z)^2 \ge 4yz;\ (x + z)^2 \ge 4xz$.

Suy ra:
$$\left(\frac{1}{x^2} - 1\right)\left(\frac{1}{y^2} - 1\right)\left(\frac{1}{z^2} - 1\right) \ge \frac{8 \cdot 4^3 x^2 y^2 z^2}{x^2 y^2 z^2} = 512.$$
Dấu đẳng thức xảy ra khi $x = y = z = \dfrac{1}{3}$.
