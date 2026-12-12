---
layout: thtt_article
title: "Tìm cực trị của một dạng toán thường gặp bằng phương pháp hệ số bất định"
slug: "01-tim-cuc-tri-bang-phuong-phap-he-so-bat-dinh"
section: "Dành cho Trung học cơ sở"
author: "Bùi Xuân Trường (GV THCS Anh Sơn, huyện Anh Sơn, Nghệ An)"
issue: 544
month: 10
year: 2022
magazine_pages: "1–6"
pages: "1–6"
lang: vi
permalink: /thtt/544/01-tim-cuc-tri-bang-phuong-phap-he-so-bat-dinh/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/544/photos/sec-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho Trung học cơ sở">
</figure>

Trong bài viết này tác giả xin chia sẻ đến bạn đọc cách giải dạng toán tìm giá trị lớn nhất (GTLN), giá trị nhỏ nhất (GTNN) của biểu thức
$$\sqrt{ax^2 + bxy + cy^2} + \sqrt{ay^2 + byz + cz^2} + \sqrt{az^2 + bzx + cx^2}$$
(với $x, y, z$ là các biến số, còn $a, b, c$ là các số cho trước) bằng phương pháp hệ số bất định.

## Trường hợp $a = c$

Trước tiên chúng ta cùng phân tích và tìm tòi lời giải từ bài toán sau:

**Bài 1.** *Cho các số thực dương $x, y, z$ thỏa mãn $x + y + z = 2020$. Tìm GTNN của biểu thức:*
$$A = \sqrt{2x^2 + xy + 2y^2} + \sqrt{2y^2 + yz + 2z^2} + \sqrt{2z^2 + zx + 2x^2}.$$

**Phân tích.** Đây là biểu thức các biến đối xứng nhau điểm rơi thường xảy ra tại $x = y = z$. Ta viết biểu thức $2x^2 + xy + 2y^2$ dưới dấu căn dạng:
$$2x^2 + xy + 2y^2 = m(x + y)^2 + n(x - y)^2 = (m + n)x^2 + (2m - 2n)xy + (m + n)y^2.$$

Cân bằng hệ số ta có:
$$\begin{cases} m + n = 2 \\ 2m - 2n = 1 \end{cases} \Leftrightarrow \begin{cases} m = \dfrac{5}{4} \\[6pt] n = \dfrac{3}{4}. \end{cases}$$

**Lời giải.** Ta có:
$$\sqrt{2x^2 + xy + 2y^2} = \sqrt{\frac{5}{4}(x + y)^2 + \frac{3}{4}(x - y)^2} \ge \sqrt{\frac{5}{4}(x + y)^2} = \frac{\sqrt{5} }{2}(x + y).$$

Dấu "$=$" xảy ra khi $x = y$. Tương tự ta có:
$$A \ge \frac{\sqrt{5} }{2}(x + y) + \frac{\sqrt{5} }{2}(y + z) + \frac{\sqrt{5} }{2}(z + x) = \sqrt{5}(x + y + z) = 2020\sqrt{5}.$$

Dấu "$=$" xảy ra khi $x = y = z = \dfrac{2020}{3}$. Vậy GTNN của $A$ là $2020\sqrt{5}$ khi $x = y = z = \dfrac{2020}{3}$.

Quay lại bài toán tổng quát, ta chỉ cần tìm $m, n$ thỏa mãn đồng thời $2$ hệ thức:
$$\begin{cases} m + n = a \\ 2m - 2n = b \end{cases} \Leftrightarrow \begin{cases} m = \dfrac{2a + b}{4} \\[6pt] n = \dfrac{2a - b}{4}. \end{cases}$$

Nếu chọn $a, b$ sao cho $n > 0$ thì ta có bài toán tìm GTNN. Ngược lại nếu chọn $a, b$ sao cho $n < 0$ thì ta có bài toán tìm GTLN.

**Bài 2.** *Cho các số thực dương $x, y, z$ thỏa mãn $x + y + z = 3$. Tìm GTLN của biểu thức:*
$$B = \sqrt{5x^2 + 14xy + 5y^2} + \sqrt{5y^2 + 14yz + 5z^2} + \sqrt{5z^2 + 14zx + 5x^2}.$$

**Phân tích.** Cần tìm $m, n$ thỏa mãn $\begin{cases} m + n = 5 \\ 2m - 2n = 14 \end{cases} \Leftrightarrow \begin{cases} m = 6 \\ n = -1. \end{cases}$

**Lời giải.** Ta có:
$$\sqrt{5x^2 + 14xy + 5y^2} = \sqrt{6(x + y)^2 - (x - y)^2} \le \sqrt{6(x + y)^2} = \sqrt{6}(x + y).$$
Dấu "$=$" xảy ra khi $x = y$. Tương tự:
$$B \le \sqrt{6}(x + y) + \sqrt{6}(y + z) + \sqrt{6}(z + x) = 2\sqrt{6}(x + y + z) = 6\sqrt{6}.$$
Vậy GTLN của $B$ là $6\sqrt{6}$ khi $x = y = z = 1$.

**Bài 3.** *Cho các số thực dương $a, b, c$ thỏa mãn $\sqrt{a + 1} + \sqrt{b + 1} + \sqrt{c + 1} = 6$. Tìm GTNN của biểu thức:*
$$C = \sqrt{a^2 + ab + b^2} + \sqrt{b^2 + bc + c^2} + \sqrt{c^2 + ca + a^2}.$$

**Phân tích.** Ta tìm được $m = \dfrac{3}{4},\ n = \dfrac{1}{4}$.

**Lời giải.** Từ giả thiết ta có:
$$6^2 = (\sqrt{a + 1} + \sqrt{b + 1} + \sqrt{c + 1})^2 \le 3(a + 1 + b + 1 + c + 1) \Leftrightarrow a + b + c \ge 9.$$
Lại có:
$$C = \sqrt{\frac{3}{4}(a + b)^2 + \frac{1}{4}(a - b)^2} + \sqrt{\frac{3}{4}(b + c)^2 + \frac{1}{4}(b - c)^2} + \sqrt{\frac{3}{4}(c + a)^2 + \frac{1}{4}(c - a)^2}$$
$$\ge \frac{\sqrt{3} }{2}(a + b) + \frac{\sqrt{3} }{2}(b + c) + \frac{\sqrt{3} }{2}(c + a) = \sqrt{3}(a + b + c) \ge 9\sqrt{3}.$$
Dấu "$=$" xảy ra khi $a = b = c = 3$. Vậy GTNN của $C$ là $9\sqrt{3}$ khi $a = b = c = 3$.

**Bài 4** *(Trích đề thi vào lớp 10 tỉnh Bắc Ninh năm 2022)*. *Cho các số thực $a, b, c$ sao cho phương trình $ax^2 + bx + c + 2022 = 0$ nhận $x = 1$ là nghiệm. Tìm GTNN của biểu thức:*
$$P = \sqrt{3a^2 - 2ab + 3b^2} + \sqrt{5b^2 - 6bc + 5c^2} + \sqrt{6c^2 - 8ca + 6a^2}.$$

**Lời giải.** Vì $x = 1$ là nghiệm của phương trình $ax^2 + bx + c + 2022 = 0$ nên $a + b + c = -2022$. Lại có:
$$P = \sqrt{(a + b)^2 + 2(a - b)^2} + \sqrt{(b + c)^2 + 4(b - c)^2} + \sqrt{(c + a)^2 + 5(c - a)^2}$$
$$\ge |a + b| + |b + c| + |c + a| \ge |a + b + b + c + c + a| = 2|a + b + c| = 2|-2022| = 4044.$$
Vậy GTNN của $P$ là $4044$ khi $a = b = c = -\dfrac{2022}{3}$.

## Trường hợp $a \ne c$

**Bài 1.** *Cho các số thực dương $x, y, z$ thỏa mãn $x + y + z = 2020$. Tìm GTNN của biểu thức:*
$$A = \sqrt{7x^2 - 2xy + 4y^2} + \sqrt{7y^2 - 2yz + 4z^2} + \sqrt{7z^2 - 2zx + 4x^2}.$$

**Phân tích.** Viết $7x^2 - 2xy + 4y^2 = (mx + ny)^2 + p(x - y)^2$, cân bằng hệ số ta có:
$$\begin{cases} m^2 + p = 7 & (1) \\ 2mn - 2p = -2 & (2) \\ n^2 + p = 4 & (3). \end{cases}$$
Cộng $(1), (2), (3)$ theo vế được $(m + n)^2 = 9 \Leftrightarrow m + n = \pm 3$. Giải ra $m = 2, n = 1, p = 3$.

**Lời giải.** Ta có $\sqrt{7x^2 - 2xy + 4y^2} = \sqrt{(2x + y)^2 + 3(x - y)^2} \ge 2x + y$. Tương tự với các căn còn lại, suy ra:
$$A \ge (2x + y) + (2y + z) + (2z + x) = 3(x + y + z) = 6060.$$
Vậy GTNN của $A$ là $6060$ khi $x = y = z = \dfrac{2020}{3}$.

Tổng quát, với $ax^2 + bxy + cy^2 = (mx + ny)^2 + p(x - y)^2$, ta thu được nghiệm:
$$\begin{cases} m = \dfrac{2a + b}{2\sqrt{a + b + c} } \\[8pt] n = \dfrac{2c + b}{2\sqrt{a + b + c} } \\[8pt] p = -\dfrac{b^2 - 4ac}{4(a + b + c)}. \end{cases}$$

Nếu $p > 0$ ta có bài toán tìm GTNN; nếu $p < 0$ ta có bài toán tìm GTLN (nên chọn $a + b + c$ là số chính phương để kết quả đẹp).

**Bài 2.** *Cho các số thực dương $x, y, z$ thỏa mãn $x^2 + y^2 + z^2 = 3$. Tìm GTLN của biểu thức:*
$$B = \sqrt{8x^2 + 14xy + 3y^2} + \sqrt{8y^2 + 14yz + 3z^2} + \sqrt{8z^2 + 14zx + 3x^2}.$$

**Lời giải.** Theo công thức trên ta có $m = 3,\ n = 2,\ p = -1$. Do đó:
$$\sqrt{8x^2 + 14xy + 3y^2} = \sqrt{(3x + 2y)^2 - (x - y)^2} \le 3x + 2y.$$
Tương tự suy ra $B \le 5(x + y + z) \le 5\sqrt{3(x^2 + y^2 + z^2)} = 15$. Vậy GTLN của $B$ là $15$ khi $x = y = z = 1$.

**Bài 3.** *Cho các số thực dương $x, y, z$ thỏa mãn $\dfrac{1}{x} + \dfrac{1}{y} + \dfrac{1}{z} \le 2022$. Chứng minh rằng:*
$$\frac{1}{\sqrt{7x^2 - 2xy + 4y^2} } + \frac{1}{\sqrt{7y^2 - 2yz + 4z^2} } + \frac{1}{\sqrt{7z^2 - 2zx + 4x^2} } \le 674.$$

**Lời giải.** Sử dụng kết quả bài 1: $\sqrt{7x^2 - 2xy + 4y^2} \ge 2x + y$. Suy ra:
$$\frac{1}{\sqrt{7x^2 - 2xy + 4y^2} } \le \frac{1}{x + x + y} \le \frac{1}{9}\left(\frac{1}{x} + \frac{1}{x} + \frac{1}{y}\right).$$
Cộng tương tự ta được $\text{VT} \le \dfrac{1}{3}\left(\dfrac{1}{x} + \dfrac{1}{y} + \dfrac{1}{z}\right) \le 674$. Dấu "$=$" xảy ra khi $x = y = z = \dfrac{1}{674}$.

**Bài 4.** *Cho các số thực dương $x, y, z$ thỏa mãn $xy + yz + zx \ge 3$. Chứng minh rằng:*
$$\frac{x^2}{\sqrt{8x^2 + 14xy + 3y^2} } + \frac{y^2}{\sqrt{8y^2 + 14yz + 3z^2} } + \frac{z^2}{\sqrt{8z^2 + 14zx + 3x^2} } \ge \frac{3}{5}.$$

**Lời giải.** Sử dụng kết quả bài 2: $\sqrt{8x^2 + 14xy + 3y^2} \le 3x + 2y$. Suy ra:
$$\text{VT} \ge \frac{x^2}{3x + 2y} + \frac{y^2}{3y + 2z} + \frac{z^2}{3z + 2x} \ge \frac{(x + y + z)^2}{5(x + y + z)} = \frac{x + y + z}{5}.$$
Lại có $(x + y + z)^2 \ge 3(xy + yz + zx) \ge 9 \Rightarrow x + y + z \ge 3$, suy ra $\text{VT} \ge \dfrac{3}{5}$. Dấu "$=$" xảy ra khi $x = y = z = 1$.

**Bài 5.** *Cho các số thực dương $x, y, z$ thỏa mãn $3x^2 \le 2(y^2 + 4yz + z^2)$. Tìm GTNN của biểu thức:*
$$P = \frac{y^2}{\sqrt{3x^2 + 20xy + 12y^2} } + \frac{z^2}{\sqrt{3x^2 + 20xz + 12z^2} } + \frac{4}{(y + z)^2}.$$

**Lời giải.** Ta có:
$$3x^2 \le 2\left[\frac{3}{2}(y + z)^2 - \frac{1}{2}(y - z)^2\right] = 3(y + z)^2 - (y - z)^2 \le 3(y + z)^2 \Leftrightarrow x \le y + z.$$

Lại có $\sqrt{3x^2 + 20xy + 12y^2} = \sqrt{(2x + 4y)^2 - (x - 2y)^2} \le 2x + 4y$ và tương tự $\sqrt{3x^2 + 20xz + 12z^2} \le 2x + 4z$. Suy ra:
$$P \ge \frac{y^2}{2x + 4y} + \frac{z^2}{2x + 4z} + \frac{4}{(y + z)^2} \ge \frac{(y + z)^2}{4(x + y + z)} + \frac{4}{(y + z)^2} \ge \frac{(y + z)^2}{4(2y + 2z)} + \frac{4}{(y + z)^2}$$
$$= \frac{y + z}{16} + \frac{y + z}{16} + \frac{4}{(y + z)^2} \ge 3\sqrt[3]{\frac{y + z}{16}\cdot\frac{y + z}{16}\cdot\frac{4}{(y + z)^2} } = \frac{3}{4}.$$

Vậy GTNN của $P$ là $\dfrac{3}{4}$, đạt được khi $x = 4,\ y = z = 2$.

**Bài 6** *(Trích đề thi vào lớp 10 chuyên Hoàng Văn Thụ, Hòa Bình, năm 2022)*. *Tìm tất cả các số thực dương $x, y$ thỏa mãn điều kiện:*
$$\sqrt{22x^2 + 36xy + 6y^2} + \sqrt{6x^2 + 36xy + 22y^2} = x^2 + y^2 + 32.$$

**Lời giải.** Ta có:
$$\sqrt{22x^2 + 36xy + 6y^2} = \sqrt{(5x + 3y)^2 - 3(x - y)^2} \le 5x + 3y;$$
$$\sqrt{6x^2 + 36xy + 22y^2} = \sqrt{(3x + 5y)^2 - 3(x - y)^2} \le 3x + 5y.$$
Suy ra $\text{VT} \le 8(x + y)$. Xét vế phải: $\text{VP} = (x^2 + 16) + (y^2 + 16) \ge 8x + 8y = 8(x + y)$. Dấu "$=$" xảy ra khi $x = y = 4$. Đáp số: $x = y = 4$.

## Bài tập

1. *(Đề thi vào lớp 10 chuyên Hoàng Văn Thụ, Hòa Bình 2022)* Cho $x, y > 0$ thỏa mãn $x + y = 2$. Tìm GTNN của $A = \sqrt{10x^2 + 4xy + 2y^2} + \sqrt{2x^2 + 4xy + 10y^2}$.
2. *(Đề thi vào lớp 10 tỉnh Thái Bình 2022)* Cho $a, b, c > 0$ thỏa mãn $a + b + c = 2022$. Tìm GTNN của $B = \sqrt{2a^2 + ab + 2b^2} + \sqrt{2b^2 + bc + 2c^2} + \sqrt{2c^2 + ca + 2a^2}$.
3. *(Đề thi vào lớp 10 chuyên Nguyễn Chí Thanh, Đăk Nông 2022)* Cho $x, y, z > 0$ thỏa mãn $x + y + z = 3$. Tìm GTNN của $C = \dfrac{x^2}{\sqrt{15x^2 + 26xy + 8y^2} } + \dfrac{y^2}{\sqrt{15y^2 + 26yz + 8z^2} } + \dfrac{z^2}{\sqrt{15z^2 + 26zx + 8x^2} }$.
4. Cho $x, y, z > 0$ thỏa mãn $x + y + z = 2022$. Tìm GTLN của $D = \sqrt{2x^2 + 7xy + 2y^2} + \sqrt{2y^2 + 7yz + 2z^2} + \sqrt{2z^2 + 7zx + 2x^2}$.
5. Cho $a, b, c > 0$ thỏa mãn $\sqrt{a} + \sqrt{b} + \sqrt{c} = 3$. Tìm GTNN của $E = \sqrt{3a^2 + 2ab + 3b^2} + \sqrt{3b^2 + 2bc + 3c^2} + \sqrt{3c^2 + 2ca + 3a^2}$.
6. Cho $x, y, z > 0$ thỏa mãn $x^2 + y^2 + z^2 \le 12$. Tìm GTLN của $F = \sqrt{3x^2 + 12xy + y^2} + \sqrt{3y^2 + 12yz + z^2} + \sqrt{3z^2 + 12zx + x^2}$.
7. Cho $x, y, z > 0$ thỏa mãn $xy + yz + zx \ge 3$. Tìm GTNN của $G = \dfrac{x^2}{\sqrt{7x^2 + 28xy + 14y^2} } + \dfrac{y^2}{\sqrt{7y^2 + 28yz + 14z^2} } + \dfrac{z^2}{\sqrt{7z^2 + 28zx + 14x^2} }$.
8. Cho $x, y, z > 0$ thỏa mãn $\dfrac{1}{x^2} + \dfrac{1}{y^2} + \dfrac{1}{z^2} \le 12$. Tìm GTLN của $H = \dfrac{1}{\sqrt{8x^2 + 14xy + 13y^2} } + \dfrac{1}{\sqrt{8y^2 + 14yz + 13z^2} } + \dfrac{1}{\sqrt{8z^2 + 14zx + 13x^2} }$.
9. *(Đề thi chọn HSG tỉnh Yên Bái, 2022–2023)* Cho $a, b, c > 0$ thỏa mãn $a + b + c = 3$. Tìm GTNN của $P = \dfrac{25a^2}{\sqrt{2a^2 + 16ab + 7b^2} } + \dfrac{25b^2}{\sqrt{2b^2 + 16bc + 7c^2} } + \dfrac{c^2(3 + a)}{a}$.
