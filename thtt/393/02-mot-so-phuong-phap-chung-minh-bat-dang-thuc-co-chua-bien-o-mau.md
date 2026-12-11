---
layout: thtt_article
title: "Một số phương pháp chứng minh bất đẳng thức có chứa biến ở mẫu"
slug: "02-mot-so-phuong-phap-chung-minh-bat-dang-thuc-co-chua-bien-o-mau"
section: "Dành cho Trung học cơ sở"
author: "Nguyễn Minh Nhiên (GV THPT Quế Võ số 1, Bắc Ninh)"
issue: 393
month: "03"
year: 2010
magazine_pages: "1–3"
pages: "1–3"
lang: vi
permalink: /thtt/393/02-mot-so-phuong-phap-chung-minh-bat-dang-thuc-co-chua-bien-o-mau/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/393/photos/header-thcs.webp' | relative_url }}" alt="Dành cho Trung học cơ sở">
</figure>

Trong các kì thi vào lớp 10 THPT chuyên trong cả nước và các kì thi học sinh giỏi, ta gặp rất nhiều bài toán chứng minh bất đẳng thức (BĐT) có chứa biến ở mẫu. Trong bài viết này, tác giả xin giới thiệu một số kĩ năng giải bài toán dạng này.

### 1. Sử dụng hai bất đẳng thức cơ bản sau

Với $a, b, c$ là ba số thực dương tùy ý, ta có

$$\frac{1}{a} + \frac{1}{b} \ge \frac{4}{a+b} \quad (1); \qquad \frac{1}{a} + \frac{1}{b} + \frac{1}{c} \ge \frac{9}{a+b+c} \quad (2)$$

**★ Thí dụ 1.** *Cho ba số thực dương $a, b, c$ thỏa mãn $a + b + c = 1$. Chứng minh rằng $\dfrac{1}{ac} + \dfrac{1}{bc} \ge 16$.* *(THPT chuyên Hà Tĩnh 2007–2008)*

**Lời giải.** Áp dụng BĐT $(1)$ ta có

$$\frac{1}{ac} + \frac{1}{bc} = \frac{1}{c}\left(\frac{1}{a} + \frac{1}{b}\right) \ge \frac{4}{c(a+b)} \ge \frac{4}{\left(\dfrac{c+a+b}{2}\right)^2} = 16.$$

Đẳng thức xảy ra khi $c = \dfrac{1}{2}, \; a = b = \dfrac{1}{4}$. $\square$

**★ Thí dụ 2.** *Cho ba số thực dương $a, b, c$ thỏa mãn $a + b + c \le 3$. Chứng minh rằng*

$$\frac{1}{a^2+b^2+c^2} + \frac{2009}{ab+bc+ca} \ge 670.$$

*(THPT NK Trần Phú, Hải Phòng, 2009–2010)*

**Lời giải.** Áp dụng BĐT $(2)$ ta có

$$\frac{1}{a^2+b^2+c^2} + \frac{1}{ab+bc+ca} + \frac{1}{ab+bc+ca} \ge \frac{9}{a^2+b^2+c^2+2(ab+bc+ca)} = \frac{9}{(a+b+c)^2} \ge 1 \quad (3)$$

Mặt khác, ta có $3(ab+bc+ca) \le (a+b+c)^2$, suy ra

$$\frac{2007}{ab+bc+ca} \ge \frac{3 \cdot 2007}{(a+b+c)^2} \ge 669 \quad (4)$$

Từ $(3)$ và $(4)$ suy ra điều phải chứng minh. Đẳng thức xảy ra khi $a = b = c = 1$. $\square$

### 2. Đặt mẫu là các biến mới

**★ Thí dụ 3.** *Cho ba số thực dương $x, y, z$. Chứng minh rằng*

$$\frac{25x}{y+z} + \frac{4y}{z+x} + \frac{9z}{x+y} > 12 \quad (5)$$

**Lời giải.** Đặt $a = y+z$, $b = z+x$, $c = x+y$ (với $a > 0, b > 0, c > 0$). Suy ra

$$x = \frac{b+c-a}{2}, \quad y = \frac{c+a-b}{2}, \quad z = \frac{a+b-c}{2}.$$

Ta có

$$\begin{aligned}
\text{VT}(5) &= \frac{25(b+c-a)}{2a} + \frac{4(c+a-b)}{2b} + \frac{9(a+b-c)}{2c} \\
&= \left(\frac{25b}{2a} + \frac{4a}{2b}\right) + \left(\frac{25c}{2a} + \frac{9a}{2c}\right) + \left(\frac{4c}{2b} + \frac{9b}{2c}\right) - 19 \\
&\ge 10 + 15 + 6 - 19 = 12.
\end{aligned}$$

Đẳng thức xảy ra khi và chỉ khi

$$\begin{cases} 5b = 2a \\ 5c = 3a \end{cases} \Rightarrow 5b + 5c = 5a \Rightarrow x = 0 \text{ (vô lí).}$$

Vậy BĐT $(5)$ đúng. $\square$

### 3. Đánh giá nghịch đảo

**★ Thí dụ 4.** *Cho $a, b, c$ là độ dài ba cạnh của một tam giác. Chứng minh rằng*

$$\sqrt{\frac{a}{b+c-a}} + \sqrt{\frac{b}{c+a-b}} + \sqrt{\frac{c}{a+b-c}} \ge 3.$$

**Lời giải.** Áp dụng BĐT Cauchy ta có

$$2\sqrt{\frac{b+c-a}{a}} \le \frac{b+c-a}{a} + 1 = \frac{b+c}{a} \Rightarrow \sqrt{\frac{a}{b+c-a}} \ge \frac{2a}{b+c}.$$

Tương tự, $\sqrt{\dfrac{b}{c+a-b}} \ge \dfrac{2b}{a+c}$; $\sqrt{\dfrac{c}{a+b-c}} \ge \dfrac{2c}{a+b}$.

Ta chỉ cần chứng minh $\dfrac{a}{b+c} + \dfrac{b}{c+a} + \dfrac{c}{a+b} \ge \dfrac{3}{2}$. Bài toán quen thuộc này xin dành cho bạn đọc. $\square$

### 4. Đưa về đồng bậc

**★ Thí dụ 5.** *Cho ba số thực dương $a, b, c$ thỏa mãn $ab + bc + ca = 1$. Chứng minh rằng*

$$\frac{a}{\sqrt{1+a^2}} + \frac{b}{\sqrt{1+b^2}} + \frac{c}{\sqrt{1+c^2}} \le \frac{3}{2}.$$

**Lời giải.** Ta có

$$\frac{a}{\sqrt{1+a^2}} = \frac{a}{\sqrt{ab+bc+ca+a^2}} = \frac{a}{\sqrt{(a+b)(a+c)}} \le \frac{1}{2}\left(\frac{a}{a+b} + \frac{a}{a+c}\right).$$

Tương tự có

$$\frac{b}{\sqrt{1+b^2}} \le \frac{1}{2}\left(\frac{b}{a+b} + \frac{b}{b+c}\right), \qquad \frac{c}{\sqrt{1+c^2}} \le \frac{1}{2}\left(\frac{c}{a+c} + \frac{c}{b+c}\right).$$

Cộng theo vế các BĐT trên suy ra điều phải chứng minh. Đẳng thức xảy ra khi $a = b = c$. $\square$

### 5. Thêm bớt biểu thức để khử mẫu

**★ Thí dụ 6.** *Cho ba số thực dương $x, y, z$ thỏa mãn $x + y + z = 3$. Chứng minh rằng*

$$\frac{x^3}{y^3+8} + \frac{y^3}{z^3+8} + \frac{z^3}{x^3+8} \ge \frac{1}{9} + \frac{2}{27}(xy+yz+zx).$$

*(Iran MO 2008)*

**Lời giải.** Ta có

$$\frac{x^3}{y^3+8} + \frac{y+2}{27} + \frac{y^2-2y+4}{27} \ge \frac{x}{3} \Rightarrow \frac{x^3}{y^3+8} \ge \frac{9x+y-y^2-6}{27}.$$

Tương tự ta có

$$\frac{y^3}{z^3+8} \ge \frac{9y+z-z^2-6}{27}; \qquad \frac{z^3}{x^3+8} \ge \frac{9z+x-x^2-6}{27}.$$

Cộng theo vế ba BĐT trên ta có

$$\begin{aligned}
\text{VT} &\ge \frac{10(x+y+z)-(x^2+y^2+z^2)-18}{27} = \frac{12-(x^2+y^2+z^2)}{27} \\
&= \frac{3+(x+y+z)^2-(x^2+y^2+z^2)}{27} = \frac{1}{9} + \frac{2}{27}(xy+yz+zx).
\end{aligned}$$

Từ đó suy ra điều phải chứng minh. Đẳng thức xảy ra khi và chỉ khi $x = y = z = 1$. $\square$

**★ Thí dụ 7.** *Cho ba số thực dương $a, b, c$ thỏa mãn $a + b + c = 3$. Chứng minh rằng*

$$\frac{a}{1+b^2} + \frac{b}{1+c^2} + \frac{c}{1+a^2} \ge \frac{3}{2}.$$

*(THPT chuyên Lê Quý Đôn, Bình Định 2009–2010)*

**Lời giải.** Ta có

$$\frac{a}{1+b^2} = \frac{a(1+b^2)-ab^2}{1+b^2} = a - \frac{ab^2}{1+b^2} \ge a - \frac{ab}{2}.$$

Tương tự có $\dfrac{b}{1+c^2} \ge b - \dfrac{bc}{2}$; $\dfrac{c}{1+a^2} \ge c - \dfrac{ac}{2}$. Do đó, ta chỉ cần chứng minh

$$a + b + c - \frac{1}{2}(ab+bc+ca) \ge \frac{3}{2}.$$

Từ BĐT $3(ab+bc+ca) \le (a+b+c)^2 \Rightarrow ab+bc+ca \le 3$, suy ra

$$a + b + c - \frac{1}{2}(ab+bc+ca) \ge \frac{3}{2}.$$

Đẳng thức xảy ra khi và chỉ khi $a = b = c = 1$. $\square$

### 6. Đánh giá mẫu

**★ Thí dụ 8.** *Cho ba số thực dương $a, b, c$. Chứng minh rằng*

$$\frac{a^2}{\sqrt{3a^2+8b^2+14ab}} + \frac{b^2}{\sqrt{3b^2+8c^2+14bc}} + \frac{c^2}{\sqrt{3c^2+8a^2+14ca}} \ge \frac{1}{5}(a+b+c) \quad (6)$$

*(Khối THPT chuyên ĐHKHTN, ĐHQGHN 2009–2010, vòng 2)*

**Lời giải.** Ta có

$$\sqrt{3a^2+8b^2+14ab} = \sqrt{(a+4b)(3a+2b)} \le \frac{1}{2}(4a+6b) = 2a+3b.$$

Tương tự với các mẫu số còn lại. Từ đó,

$$\text{VT}(6) \ge \frac{a^2}{2a+3b} + \frac{b^2}{2b+3c} + \frac{c^2}{2c+3a} \ge \frac{(a+b+c)^2}{2a+3b+2b+3c+2c+3a} = \frac{1}{5}(a+b+c) = \text{VP}(6).$$

Từ đó, suy ra điều phải chứng minh. Đẳng thức xảy ra khi $a = b = c$. $\square$

**★ Thí dụ 9.** *Cho ba số thực dương $a, b, c$ thỏa mãn $abc = 1$. Chứng minh rằng*

$$\frac{ab}{a^5+b^5+ab} + \frac{bc}{b^5+c^5+bc} + \frac{ca}{c^5+a^5+ca} \le 1 \quad (7)$$

**Lời giải.** Trước hết ta chứng minh BĐT $x^5 + y^5 \ge x^2y^2(x+y) \; (*)$ với mọi $x > 0, y > 0$.

Ta có $(*) \Leftrightarrow x^3(x^2-y^2) + y^3(y^2-x^2) \ge 0 \Leftrightarrow (x^3-y^3)(x^2-y^2) \ge 0 \Leftrightarrow (x-y)^2(x+y)(x^2+xy+y^2) \ge 0, \; \forall x, y > 0$.

Do đó

$$\frac{ab}{a^5+b^5+ab} \le \frac{ab}{a^2b^2(a+b)+ab} = \frac{1}{ab(a+b)+abc} = \frac{1}{ab(a+b+c)}.$$

Tương tự ta có $\dfrac{bc}{b^5+c^5+bc} \le \dfrac{1}{bc(a+b+c)}$; $\dfrac{ca}{c^5+a^5+ca} \le \dfrac{1}{ca(a+b+c)}$.

Suy ra

$$\text{VT}(7) \le \frac{1}{ab(a+b+c)} + \frac{1}{bc(a+b+c)} + \frac{1}{ca(a+b+c)} = \frac{a+b+c}{abc(a+b+c)} = 1.$$

### Bài tập tự luyện

Hi vọng qua các thí dụ trên các bạn nắm được phần nào các kĩ năng chứng minh BĐT chứa biến ở mẫu. Sau đây là một số bài tập tự luyện.

1. Cho ba số thực dương $a, b, c$. Chứng minh rằng $\dfrac{2a^3}{a^6+bc} + \dfrac{2b^3}{b^6+ca} + \dfrac{2c^3}{c^6+ab} \le \dfrac{a}{bc} + \dfrac{b}{ca} + \dfrac{c}{ab}$.
2. Cho $x, y, z$ dương, $x + 2y + 3z = 18$. Chứng minh rằng $\dfrac{2y+3z+5}{1+x} + \dfrac{3z+x+5}{1+2y} + \dfrac{x+2y+5}{1+3z} \ge \dfrac{51}{7}$. *(Khối THPT chuyên, ĐH Vinh, 2009–2010)*
3. Cho $a, b$ dương. Tìm giá trị nhỏ nhất của $P = \dfrac{a+b}{\sqrt{a(4a+5b)} + \sqrt{b(4b+5a)}}$. *(Khối THPT chuyên, ĐHKHTN, ĐHQGHN 2009–2010, vòng 1)*
4. Cho ba số thực dương $a, b, c$ thỏa mãn $a + b + c = 2$. Chứng minh rằng $\dfrac{ab}{\sqrt{2c+ab}} + \dfrac{bc}{\sqrt{2a+bc}} + \dfrac{ca}{\sqrt{2b+ca}} \le 1$.
5. Cho ba số thực dương $a, b, c$. Chứng minh rằng $1 + \dfrac{3}{ab+bc+ca} \ge \dfrac{6}{a+b+c}$. *(Macedonia TST 2007)*
6. Cho $a, b, c$ là các số dương thỏa mãn $a^2 + b^2 + c^2 = 3$. Tìm giá trị nhỏ nhất của $M = \dfrac{a^5}{b^3+c^2} + \dfrac{b^5}{c^3+a^2} + \dfrac{c^5}{a^3+b^2} + a^4 + b^4 + c^4$.
7. Cho $a, b, c$ là các số thực dương thỏa mãn $ab + bc + ca = 3$. Chứng minh rằng $\dfrac{1}{1+a^2(b+c)} + \dfrac{1}{1+b^2(c+a)} + \dfrac{1}{1+c^2(a+b)} \le \dfrac{1}{abc}$. *(Rumania TST 2008)*
8. Cho $a, b, c$ là các số thực dương thỏa mãn $a^2 + b^2 + c^2 = 1$. Chứng minh rằng $\dfrac{a^5+b^5}{ab(a+b)} + \dfrac{b^5+c^5}{bc(b+c)} + \dfrac{c^5+a^5}{ca(c+a)} \ge 3(ab+bc+ca) - 2$.
9. Cho $a, b, c$ là các số thực dương thỏa mãn $abc \ge 1$. Chứng minh rằng $\left(a+\dfrac{1}{a+1}\right)\left(b+\dfrac{1}{b+1}\right)\left(c+\dfrac{1}{c+1}\right) \ge \dfrac{27}{8}$. *(Ukraine Mathematic Festival 2007)*
10. Cho ba số thực dương $a, b, c$. Chứng minh rằng $\dfrac{a^2+bc}{b+c} + \dfrac{b^2+ca}{c+a} + \dfrac{c^2+ab}{a+b} \ge a + b + c$.
