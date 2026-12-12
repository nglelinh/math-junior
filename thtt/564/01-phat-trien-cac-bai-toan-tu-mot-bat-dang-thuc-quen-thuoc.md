---
layout: thtt_article
title: "Phát triển các bài toán từ một bất đẳng thức quen thuộc"
slug: "phat-trien-cac-bai-toan-tu-mot-bat-dang-thuc-quen-thuoc"
section: "Dành cho Trung học Cơ sở"
author: "Trần Anh Tuấn (GV THCS Cẩm Sơn, Huyện Anh Sơn, Nghệ An)"
issue: 564
month: 6
year: 2024
magazine_pages: "1–5, 21"
pages: "1–5, 21"
lang: vi
permalink: /thtt/564/phat-trien-cac-bai-toan-tu-mot-bat-dang-thuc-quen-thuoc/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/564/photos/sec-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho Trung học Cơ sở">
</figure>

Trước tiên ta nhắc lại một bất đẳng thức quen thuộc:

*Với mọi số $x, y$ dương thì ta có bất đẳng thức:*
$$\frac{1}{x} + \frac{1}{y} \ge \frac{4}{x + y} \quad (*).$$

**Chứng minh.**
- *Cách 1 (Biến đổi tương đương):* Với $x, y > 0$ ta có $\dfrac{1}{x} + \dfrac{1}{y} \ge \dfrac{4}{x + y} \Leftrightarrow \dfrac{x + y}{xy} \ge \dfrac{4}{x + y} \Leftrightarrow (x + y)^2 \ge 4xy \Leftrightarrow (x - y)^2 \ge 0$ luôn đúng.
- *Cách 2 (Xuất phát từ một khẳng định đúng):* Từ $(x - y)^2 \ge 0$ suy ra $x^2 + y^2 \ge 2xy \Rightarrow (x + y)^2 \ge 4xy \Rightarrow \dfrac{x + y}{xy} \ge \dfrac{4}{x + y} \Rightarrow \dfrac{1}{x} + \dfrac{1}{y} \ge \dfrac{4}{x + y}$ với $x, y > 0$ (đpcm).

Sau đây là những ví dụ điển hình về việc sử dụng BĐT (*) và phối hợp một số BĐT khác để đưa ra những kết quả tốt, cần thiết cho việc bồi dưỡng học sinh giỏi các cấp.

**Bài 1.** *Cho $a, b > 0$. Chứng minh rằng $\dfrac{1}{4a^2 + 4b^2} + \dfrac{1}{8ab} \ge \dfrac{1}{(a + b)^2}$.*
*Hướng dẫn.* Vận dụng BĐT (*):
$$\frac{1}{4a^2 + 4b^2} + \frac{1}{8ab} \ge \frac{4}{4a^2 + 4b^2 + 8ab} = \frac{4}{4(a^2 + 2ab + b^2)} = \frac{1}{(a + b)^2}.$$

**Bài 2.** *Cho $a, b, c > 0$. Chứng minh rằng $\dfrac{1}{a} + \dfrac{1}{b} + \dfrac{1}{c} \ge 2\left(\dfrac{1}{a + b} + \dfrac{1}{b + c} + \dfrac{1}{c + a}\right)$.*
*Hướng dẫn.* Vận dụng BĐT (*): $\dfrac{1}{a} + \dfrac{1}{b} \ge \dfrac{4}{a + b}$; $\dfrac{1}{b} + \dfrac{1}{c} \ge \dfrac{4}{b + c}$; $\dfrac{1}{c} + \dfrac{1}{a} \ge \dfrac{4}{c + a}$. Cộng theo vế các BĐT trên rồi chia $2$ ta có điều phải chứng minh.

**Bài 3.** *Cho $a, b, c > 0$. Chứng minh rằng $\dfrac{1}{a} + \dfrac{1}{b} + \dfrac{1}{c} \ge \dfrac{4}{2a + b + c} + \dfrac{4}{a + 2b + c} + \dfrac{4}{a + b + 2c}$.*
*Hướng dẫn.* Ta có:
$$\frac{2}{a} + \frac{1}{b} + \frac{1}{c} = \left(\frac{1}{a} + \frac{1}{b}\right) + \left(\frac{1}{a} + \frac{1}{c}\right) \ge 4\left(\frac{1}{a + b} + \frac{1}{a + c}\right) \ge 4\cdot\frac{4}{2a + b + c} = \frac{16}{2a + b + c}.$$
Chứng minh tương tự cho hai bất đẳng thức còn lại rồi cộng vế theo vế và chia cho $4$ ta có đpcm.

**Bài 4.** *Cho $a, b, c > 0$. Chứng minh rằng*
$$\frac{1}{a + b} + \frac{1}{b + c} + \frac{1}{c + a} \ge 2\left(\frac{1}{2a + b + c} + \frac{1}{a + 2b + c} + \frac{1}{a + b + 2c}\right).$$
*Hướng dẫn.* Vận dụng BĐT (*): $\dfrac{1}{a + b} + \dfrac{1}{b + c} \ge \dfrac{4}{a + 2b + c}$, tương tự cho hai cặp còn lại, cộng vế theo vế rồi chia cho $2$.

**Bài 5.** *Cho $a, b, c$ là độ dài ba cạnh của tam giác. Chứng minh*
$$\frac{1}{a + b - c} + \frac{1}{a - b + c} + \frac{1}{-a + b + c} \ge \frac{1}{a} + \frac{1}{b} + \frac{1}{c}.$$
*Hướng dẫn.* Với $a, b, c$ là ba cạnh tam giác, các mẫu đều dương. Theo BĐT (*):
$$\frac{1}{a + b - c} + \frac{1}{a - b + c} \ge \frac{4}{2a} = \frac{2}{a}.$$
Tương tự cho $b, c$, cộng theo vế và chia cho $2$. Dấu "=" xảy ra khi và chỉ khi $a = b = c$.

**Bài 6.** *Cho $a, b, c, d > 0$. Chứng minh rằng $A = \dfrac{a + c}{a + b} + \dfrac{b + d}{b + c} + \dfrac{c + a}{c + d} + \dfrac{d + b}{d + a} \ge 4$.*
*Hướng dẫn.* Nhóm $A = (a + c)\left(\dfrac{1}{a + b} + \dfrac{1}{c + d}\right) + (b + d)\left(\dfrac{1}{b + c} + \dfrac{1}{d + a}\right) \ge (a + c)\dfrac{4}{a + b + c + d} + (b + d)\dfrac{4}{a + b + c + d} = 4$.

**Bài 7.** *Cho $a, b > 0$ và $a + b = 1$. Chứng minh rằng $A = \dfrac{a^2}{a + 1} + \dfrac{b^2}{b + 1} \ge \dfrac{1}{3}$.*
*Hướng dẫn.* Biến đổi $A = (a + b - 2) + \dfrac{1}{a + 1} + \dfrac{1}{b + 1} \ge (1 - 2) + \dfrac{4}{a + b + 2} = -1 + \dfrac{4}{3} = \dfrac{1}{3}$.

**Bài 8.** *Chứng minh rằng với $a, b > 0$ thỏa mãn $a + b = 1$ thì $\dfrac{1}{ab} + \dfrac{1}{a^2 + b^2} \ge 6$.*
*Hướng dẫn.* $\dfrac{1}{ab} + \dfrac{1}{a^2 + b^2} = \dfrac{1}{2ab} + \left(\dfrac{1}{2ab} + \dfrac{1}{a^2 + b^2}\right) \ge \dfrac{2}{(a + b)^2} + \dfrac{4}{(a + b)^2} = \dfrac{6}{(a + b)^2} = 6$.

**Bài 9.** *Cho $a, b$ là các số thực dương thỏa mãn $a + b < ab$. Chứng minh rằng $a + b > 4$.*
*Hướng dẫn.* $a + b < ab \Rightarrow \dfrac{1}{a} + \dfrac{1}{b} < 1 \Rightarrow 1 > \dfrac{1}{a} + \dfrac{1}{b} \ge \dfrac{4}{a + b} \Rightarrow a + b > 4$.

Từ BĐT (*) ta mở rộng thành các BĐT với $a_i > 0$:
$$\frac{1}{a_1} + \frac{1}{a_2} + \frac{1}{a_3} \ge \frac{3^2}{a_1 + a_2 + a_3} \quad (1), \qquad \frac{1}{a_1} + \frac{1}{a_2} + \dots + \frac{1}{a_n} \ge \frac{n^2}{a_1 + a_2 + \dots + a_n}.$$

**Bài 10.** *Cho $a, b, c > 0$. Chứng minh rằng $\dfrac{1}{2a + b} + \dfrac{1}{2b + c} + \dfrac{1}{2c + a} \ge \dfrac{3}{a + b + c}$.*
*Hướng dẫn.* Áp dụng BĐT (1): $\text{VT} \ge \dfrac{9}{(2a + b) + (2b + c) + (2c + a)} = \dfrac{9}{3(a + b + c)} = \dfrac{3}{a + b + c}$.

**Bài 11.** *Cho $a, b, c > 0$. Chứng minh rằng $\dfrac{1}{2a + b + c} + \dfrac{1}{a + 2b + c} + \dfrac{1}{a + b + 2c} \ge \dfrac{9}{4(a + b + c)}$.*
*Hướng dẫn.* Áp dụng trực tiếp BĐT (1) cho ba phân thức dương ở vế trái.

**Bài 12.** *Cho $x$ thỏa mãn $\dfrac{2}{3} < x < \dfrac{13}{2}$. Chứng minh rằng $\dfrac{1}{3x - 2} - \dfrac{1}{x - 10} + \dfrac{1}{13 - 2x} \ge \dfrac{3}{7}$.*
*Hướng dẫn.* Vì $3x - 2 > 0,\ 10 - x > 0,\ 13 - 2x > 0$, áp dụng BĐT (1):
$$\frac{1}{3x - 2} + \frac{1}{10 - x} + \frac{1}{13 - 2x} \ge \frac{9}{(3x - 2) + (10 - x) + (13 - 2x)} = \frac{9}{21} = \frac{3}{7}.$$

**Bài 13.** *Cho $a, b, c > 0$ và $a + b + c = 1$. Chứng minh rằng $\dfrac{1}{a^2 + 2bc} + \dfrac{1}{b^2 + 2ac} + \dfrac{1}{c^2 + 2ab} \ge 9$.*
*Hướng dẫn.* Áp dụng BĐT (1): $\text{VT} \ge \dfrac{9}{(a + b + c)^2} = 9$.

**Bài 14.** *Cho $a, b, c > 0$. Chứng minh rằng $\dfrac{1}{a} + \dfrac{1}{b} + \dfrac{1}{c} \ge 3\left(\dfrac{1}{2a + b} + \dfrac{1}{2b + c} + \dfrac{1}{2c + a}\right)$.*
*Hướng dẫn.* Theo BĐT (1): $\dfrac{1}{a} + \dfrac{1}{a} + \dfrac{1}{b} \ge \dfrac{9}{2a + b}$. Tương tự cho hai hoán vị còn lại, cộng vế theo vế và chia cho $3$.

**Bài 15.** *Cho $a, b, c > 0$. Chứng minh rằng $\dfrac{a}{b + c} + \dfrac{b}{c + a} + \dfrac{c}{a + b} \ge \dfrac{3}{2}$.*
*Hướng dẫn.* Theo BĐT (1): $\dfrac{1}{b + c} + \dfrac{1}{c + a} + \dfrac{1}{a + b} \ge \dfrac{9}{2(a + b + c)}$. Nhân hai vế với $a + b + c$ rồi trừ $3$ ở cả hai vế ta được đpcm.

**Bài 16** *(Trích đề thi HSG cấp tỉnh lớp 9 tỉnh Nghệ An năm học 2010–2011)*. *Cho $x, y, z > 0$ và $\dfrac{1}{x} + \dfrac{1}{y} + \dfrac{1}{z} = 4$. Chứng minh rằng*
$$\frac{1}{2x + y + z} + \frac{1}{x + 2y + z} + \frac{1}{x + y + 2z} \le 1.$$
*Hướng dẫn.* Áp dụng BĐT (*) hai lần:
$$\frac{1}{2x + y + z} \le \frac{1}{4}\left(\frac{1}{2x} + \frac{1}{y + z}\right) \le \frac{1}{4}\left(\frac{1}{2x} + \frac{1}{4y} + \frac{1}{4z}\right).$$
Tương tự cho hai phân thức còn lại rồi cộng vế theo vế: $\text{VT} \le \dfrac{1}{4}\left(\dfrac{1}{x} + \dfrac{1}{y} + \dfrac{1}{z}\right) = 1$. Dấu "=" xảy ra khi $x = y = z = \dfrac{3}{4}$.

Biến đổi BĐT $(x + y)^2 \ge 4xy$ về dạng $\dfrac{1}{xy} \ge \dfrac{4}{(x + y)^2}$ (**), với $x, y > 0$:

**Bài 17.** *Cho $a, b, c > 0$. Chứng minh rằng*
$$\frac{1}{(2a + b)(2c + b)} + \frac{1}{(2b + c)(2a + c)} + \frac{1}{(2c + a)(2b + a)} \ge \frac{3}{(a + b + c)^2}.$$
*Hướng dẫn.* Theo BĐT (**): $\dfrac{1}{(2a + b)(2c + b)} \ge \dfrac{4}{(2a + 2b + 2c)^2} = \dfrac{1}{(a + b + c)^2}$. Tương tự cho hai số hạng còn lại rồi cộng vế theo vế.

**Bài 18.** *Cho $a, b, c, d > 0$. Chứng minh rằng $\dfrac{a + c}{(a + b)(c + d)} + \dfrac{b + d}{(a + d)(b + c)} \ge \dfrac{4}{a + b + c + d}$.*
*Hướng dẫn.* Theo BĐT (**): $\dfrac{a + c}{(a + b)(c + d)} \ge \dfrac{4(a + c)}{(a + b + c + d)^2}$ và $\dfrac{b + d}{(a + d)(b + c)} \ge \dfrac{4(b + d)}{(a + b + c + d)^2}$. Cộng vế theo vế được đpcm.

**Bài 19.** *Cho $a, b, c, d > 0$. Chứng minh rằng $\dfrac{3}{a + b} + \dfrac{2}{c + d} + \dfrac{a + b}{(a + c)(b + d)} \ge \dfrac{12}{a + b + c + d}$.*
*Hướng dẫn.* Áp dụng BĐT (**):
$$\frac{3}{a + b} + \frac{2}{c + d} = \frac{3(c + d) + 2(a + b)}{(a + b)(c + d)} \ge \big(3(c + d) + 2(a + b)\big)\frac{4}{(a + b + c + d)^2};$$
$$\frac{a + b}{(a + c)(b + d)} \ge (a + b)\frac{4}{(a + b + c + d)^2}.$$
Cộng hai BĐT theo vế ta được $\text{VT} \ge \dfrac{12(a + b + c + d)}{(a + b + c + d)^2} = \dfrac{12}{a + b + c + d}$.

**Bài 20.** *Cho $a, b, c$ là độ dài ba cạnh của một tam giác. Chứng minh rằng*
$$\frac{(a + b)^2}{a + b - c} + \frac{(b + c)^2}{-a + b + c} + \frac{(c + a)^2}{a - b + c} \ge 4(a + b + c).$$
*Hướng dẫn.* Áp dụng BĐT (**):
$$\frac{(a + b)^2}{a + b - c} = \frac{c(a + b)^2}{c(a + b - c)} \ge c(a + b)^2\cdot\frac{4}{(c + a + b - c)^2} = 4c.$$
Chứng minh tương tự $\dfrac{(b + c)^2}{-a + b + c} \ge 4a$ và $\dfrac{(c + a)^2}{a - b + c} \ge 4b$. Cộng vế theo vế ta có đpcm.
