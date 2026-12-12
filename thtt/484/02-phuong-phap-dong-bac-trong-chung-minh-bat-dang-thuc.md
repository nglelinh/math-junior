---
layout: thtt_article
title: "Phương pháp đồng bậc trong chứng minh bất đẳng thức"
slug: 02-phuong-phap-dong-bac-trong-chung-minh-bat-dang-thuc
section: "Dành cho Trung học cơ sở"
author: "Mai Văn Năm (GV THCS Khánh Hồng, Yên Khánh, Ninh Bình)"
issue: 484
month: "10"
year: 2017
magazine_pages: "1–3, tiếp tr. 6"
pages: [3, 4, 5, 8]
lang: vi
permalink: /thtt/484/02-phuong-phap-dong-bac-trong-chung-minh-bat-dang-thuc/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/484/photos/header-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho Trung học cơ sở">
</figure>

Bất đẳng thức (BĐT) là dạng toán hay và khó, có rất nhiều phương pháp chứng minh như sử dụng các BĐT cổ điển: Cauchy, Bunyakovsky, Schur; phương pháp hàm số... Nhưng nếu chú ý đến bậc của các biến trong BĐT rồi tìm cách cân bằng ta sẽ chứng minh được không mấy khó khăn. Sau đây là một số bài toán BĐT được chứng minh bằng cách đưa về cùng bậc.

## Các bài toán minh họa

**Bài toán 1 (Đề TS 10 THPT chuyên Vĩnh Phúc, 2016–2017).** *Cho $a, b, c$ là các số thực dương thỏa mãn $a + b + c = 3$. Chứng minh rằng*
$$4(a^2 + b^2 + c^2) - (a^3 + b^3 + c^3) \ge 9. \qquad (1)$$

**Lời giải.** Đưa các số hạng về cùng bậc ba. Ta có
$$(1) \Leftrightarrow 4(a^2 + b^2 + c^2)(a + b + c) - 3(a^3 + b^3 + c^3) \ge (a + b + c)^3$$
$$\Leftrightarrow a^3 + b^3 + c^3 + 4(a^2 b + b^2 c + c^2 a + ab^2 + bc^2 + ca^2) \ge (a + b + c)^3.$$
Mặt khác có $(a + b + c)^3 = a^3 + b^3 + c^3 + 3(a^2 b + b^2 c + c^2 a + ab^2 + bc^2 + ca^2) + 6abc$. Do đó
$$(1) \Leftrightarrow a^2 b + b^2 c + c^2 a + ab^2 + bc^2 + ca^2 \ge 6abc.$$
Áp dụng BĐT Cauchy ta có $a^2 b + bc^2 \ge 2abc$; $b^2 c + ca^2 \ge 2abc$; $c^2 a + ab^2 \ge 2abc$. Cộng các BĐT này ta có điều phải chứng minh.

**Bài toán 2 (Đề TS lớp 10 THPT chuyên TP. Hà Nội, 2016–2017).** *Cho $a, b, c$ là các số thực dương thỏa mãn $a^2 + b^2 + c^2 = 3$. Chứng minh*
$$\frac{2a^2}{a + b^2} + \frac{2b^2}{b + c^2} + \frac{2c^2}{c + a^2} \ge a + b + c. \qquad (2)$$

**Lời giải.** *Nhận xét:* Đáp án của đề thi sử dụng BĐT Cauchy ngược nhưng nếu chú ý đến bậc của các biến ta có thể giải nhanh như sau. Ta có:
$$a + b^2 = a \cdot 1 + b^2 \le \frac{a^2 + 1}{2} + b^2 = \frac{a^2 + 2b^2 + 1}{2}.$$
Suy ra $\dfrac{2a^2}{a + b^2} \ge \dfrac{4a^2}{a^2 + 2b^2 + 1} = \dfrac{4a^4}{a^4 + 2a^2 b^2 + a^2}$; tương tự ta có
$$\frac{2b^2}{b + c^2} \ge \frac{4b^4}{b^4 + 2b^2 c^2 + b^2} \quad \text{và} \quad \frac{2c^2}{c + a^2} \ge \frac{4c^4}{c^4 + 2c^2 a^2 + c^2}.$$
Áp dụng BĐT Schwarz ta có:
$$\text{VT}(2) \ge \frac{4(a^2 + b^2 + c^2)^2}{(a^2 + b^2 + c^2)^2 + a^2 + b^2 + c^2} = \frac{4 \cdot 3^2}{3^2 + 3} = 3.$$
Mặt khác $(a + b + c)^2 \le 3(a^2 + b^2 + c^2) = 9 \Rightarrow a + b + c \le 3$. Suy ra $\dfrac{2a^2}{a + b^2} + \dfrac{2b^2}{b + c^2} + \dfrac{2c^2}{c + a^2} \ge a + b + c$.

**Bài toán 3.** *Với $a, b, c$ là các số thực thỏa mãn $a^2 + b^2 + c^2 = 3$. Chứng minh rằng:*
$$a^3(b + c) + b^3(c + a) + c^3(a + b) \le 6. \qquad (3)$$

**Lời giải.** Nhận xét rằng các biểu thức trong VT của $(3)$ có bậc là $4$, do đó ta đưa VP về bậc $4$. Từ giả thiết ta có $(a^2 + b^2 + c^2)^2 = 9$, do đó:
$$(3) \Leftrightarrow 3(a^3 b + a^3 c + b^3 a + b^3 c + c^3 a + c^3 b) \le 2(a^2 + b^2 + c^2)^2$$
$$\Leftrightarrow 2(a^4 + b^4 + c^4) + 4(a^2 b^2 + b^2 c^2 + c^2 a^2) - 3(a^3 b + a^3 c + b^3 a + b^3 c + c^3 a + c^3 b) \ge 0.$$
Xét:
$$\begin{aligned}
a^4 + b^4 + 4a^2 b^2 - 3ab(a^2 + b^2) &= (a^2 + b^2)^2 + 2a^2 b^2 - 3ab(a^2 + b^2) \\
&= (a^2 + b^2)\left[(a - b)^2 - ab\right] + 2a^2 b^2 \\
&= (a - b)^2(a^2 + b^2) - ab(a - b)^2 = (a - b)^2(a^2 + b^2 - ab) \ge 0.
\end{aligned}$$
Tương tự có $b^4 + c^4 + 4b^2 c^2 - 3bc(b^2 + c^2) = (b - c)^2(b^2 + c^2 - bc) \ge 0$ và $c^4 + a^4 + 4a^2 c^2 - 3ac(a^2 + c^2) = (c - a)^2(c^2 + a^2 - ac) \ge 0$. Cộng các BĐT lại ta được điều phải chứng minh.

**Bài toán 4.** *Cho $x, y, z$ là các số thực dương thỏa mãn $x + y + z = 3$. Chứng minh rằng:*
$$x^3 + y^3 + z^3 + \frac{15}{4}xyz \ge \frac{27}{4}. \qquad (4)$$

**Lời giải.** Nhận xét VT của $(4)$ là bậc $3$ nên ta đưa VP lên bậc $3$. Ta có
$$(4) \Leftrightarrow x^3 + y^3 + z^3 + \frac{15}{4}xyz \ge \frac{(x + y + z)^3}{4}$$
$$\Leftrightarrow 4(x^3 + y^3 + z^3) + 15xyz \ge x^3 + y^3 + z^3 + 3(x + y)(y + z)(z + x)$$
$$\Leftrightarrow x^3 + y^3 + z^3 + 3xyz \ge x^2 y + x^2 z + y^2 z + y^2 x + z^2 x + z^2 y$$
$$\Leftrightarrow x(x - y)(x - z) + y(y - z)(y - x) + z(z - x)(z - y) \ge 0. \qquad (*)$$
Giả sử $x \ge y \ge z > 0$, khi đó $x(x - y)(x - z) \ge y(x - y)(y - z) \Rightarrow x(x - y)(x - z) + y(y - x)(y - z) \ge 0$, mà $z(z - y)(z - x) \ge 0$, nên $(*)$ đúng (đpcm). *(Chú ý: $(*)$ chính là một dạng của BĐT Schur.)*

**Bài toán 5.** *Cho $x, y, z$ là các số thực không âm thỏa mãn $x + y + z = 3$. Chứng minh rằng:*
$$x^2 + y^2 + z^2 + xyz \ge 4. \qquad (5)$$

**Lời giải.** Nhận xét VT của $(5)$ có bậc cao nhất là bậc $3$, ta tìm cách đưa tất cả các số hạng về bậc $3$. Ta có:
$$(5) \Leftrightarrow 9(x + y + z)(x^2 + y^2 + z^2) + 27xyz \ge 4(x + y + z)^3$$
$$\Leftrightarrow 5(x^3 + y^3 + z^3) + 3xyz \ge 3(x^2 y + x^2 z + y^2 x + y^2 z + z^2 x + z^2 y).$$
Mặt khác ta luôn có $x^3 + y^3 + z^3 + 3xyz \ge x^2 y + x^2 z + y^2 x + y^2 z + z^2 x + z^2 y$ (BĐT Schur — bài 4), do đó ta cần chứng minh:
$$4(x^3 + y^3 + z^3) \ge 2(x^2 y + x^2 z + y^2 x + y^2 z + z^2 x + z^2 y)$$
$$\Leftrightarrow (x - y)^2(x + y) + (y - z)^2(y + z) + (z - x)^2(z + x) \ge 0 \qquad (\text{đpcm}).$$

**Bài toán 6 (IMO 1984).** *Cho $x, y, z$ là các số thực dương thỏa mãn $x + y + z = 1$. Chứng minh:*
$$xy + yz + zx - 2xyz \le \frac{7}{27}. \qquad (6)$$

**Lời giải.** Đưa cả hai vế về cùng bậc $3$ ta được:
$$(6) \Leftrightarrow (xy + yz + zx)(x + y + z) - 2xyz \le \frac{7}{27}(x + y + z)^3$$
$$\Leftrightarrow 27(x^2 y + x^2 z + y^2 x + y^2 z + z^2 x + z^2 y) + 27xyz \le 7(x^3 + y^3 + z^3) + 21(x + y)(y + z)(z + x)$$
$$\Leftrightarrow 7(x^3 + y^3 + z^3) + 15xyz \ge 6(x^2 y + x^2 z + y^2 x + y^2 z + z^2 x + z^2 y).$$
Mặt khác có $5(x^3 + y^3 + z^3 + 3xyz) \ge 5(x^2 y + x^2 z + y^2 x + y^2 z + z^2 x + z^2 y)$ (theo BĐT Schur), nên ta chỉ cần chứng minh:
$$2(x^3 + y^3 + z^3) \ge x^2 y + x^2 z + y^2 x + y^2 z + z^2 x + z^2 y \Leftrightarrow (x - y)^2(x + y) + (y - z)^2(y + z) + (z - x)^2(z + x) \ge 0.$$
BĐT cuối luôn đúng, suy ra đpcm.

**Bài toán 7.** *Cho các số dương $a, b, c$ thỏa mãn $a^2 + b^2 + c^2 = 3$. Chứng minh rằng:*
$$\frac{ab}{c} + \frac{bc}{a} + \frac{ca}{b} \ge 3. \qquad (7)$$

**Lời giải.** Nhận xét các biểu thức của VT có bậc $1$, còn VP có bậc $0$. Bình phương hai vế của BĐT $(7)$ ta được:
$$\frac{a^2 b^2}{c^2} + \frac{b^2 c^2}{a^2} + \frac{c^2 a^2}{b^2} + 2(a^2 + b^2 + c^2) \ge 9 = 3(a^2 + b^2 + c^2) \Leftrightarrow \frac{a^2 b^2}{c^2} + \frac{b^2 c^2}{a^2} + \frac{c^2 a^2}{b^2} \ge a^2 + b^2 + c^2.$$
Ta có $\dfrac{a^2 b^2}{c^2} + \dfrac{b^2 c^2}{a^2} \ge 2b^2$; $\dfrac{a^2 b^2}{c^2} + \dfrac{c^2 a^2}{b^2} \ge 2a^2$; $\dfrac{c^2 a^2}{b^2} + \dfrac{b^2 c^2}{a^2} \ge 2c^2$. Cộng các BĐT này lại ta có đpcm.

**Bài toán 8.** *Cho các số dương $a, b, c$ thỏa mãn $a + b + c = 3$. Chứng minh rằng:*
$$\frac{a^2}{a + 2b^2} + \frac{b^2}{b + 2c^2} + \frac{c^2}{c + 2a^2} \ge 1. \qquad (8)$$

**Lời giải.**
$$(8) \Leftrightarrow \frac{a^4}{a^3 + 2a^2 b^2} + \frac{b^4}{b^3 + 2b^2 c^2} + \frac{c^4}{c^3 + 2c^2 a^2} \ge 1. \qquad (8')$$
$$\text{VT}(8') \ge \frac{(a^2 + b^2 + c^2)^2}{a^3 + b^3 + c^3 + 2(a^2 b^2 + b^2 c^2 + c^2 a^2)}.$$
Ta cần chứng minh:
$$(a^2 + b^2 + c^2)^2 \ge a^3 + b^3 + c^3 + 2(a^2 b^2 + b^2 c^2 + c^2 a^2) \Leftrightarrow a^4 + b^4 + c^4 \ge a^3 + b^3 + c^3$$
$$\Leftrightarrow 3(a^4 + b^4 + c^4) \ge (a + b + c)(a^3 + b^3 + c^3) \quad (\text{do } a + b + c = 3)$$
$$\Leftrightarrow 2(a^4 + b^4 + c^4) - (a^3 b + a^3 c + b^3 a + b^3 c + c^3 a + c^3 b) \ge 0.$$
Xét $a^4 - a^3 b + b^4 - ab^3 = (a - b)(a^3 - b^3) = (a - b)^2(a^2 + b^2 + ab) \ge 0$. Tương tự $b^4 - b^3 c + c^4 - c^3 b \ge 0$ và $c^4 - c^3 a + a^4 - a^3 c \ge 0$. Cộng các BĐT lại ta có đpcm. *(Chú ý: Ta cũng có thể áp dụng cách ở bài 2 đưa cả tử và mẫu về bậc 2.)*

**Bài toán 9.** *Cho $a, b, c$ là các số thực dương thỏa mãn $a + b + c = 2$. Chứng minh rằng:*
$$\frac{a^3}{a^2 + ab + b^2} + \frac{b^3}{b^2 + bc + c^2} + \frac{c^3}{c^2 + ca + a^2} \ge \frac{2}{3}. \qquad (9)$$

**Lời giải.** Nhận xét rằng VT của $(9)$ các biểu thức có bậc $1$, nên VP ta đưa về bậc $1$. Ta có:
$$(9) \Leftrightarrow \left(\frac{a^3}{a^2 + ab + b^2} - \frac{a}{3}\right) + \left(\frac{b^3}{b^2 + bc + c^2} - \frac{b}{3}\right) + \left(\frac{c^3}{c^2 + ac + a^2} - \frac{c}{3}\right) \ge 0.$$
Xét hiệu:
$$\frac{a^3}{a^2 + ab + b^2} - \frac{a}{3} = \frac{2a^3 - a^2 b - ab^2}{3(a^2 + ab + b^2)} = \frac{a^3 - b^3}{3(a^2 + ab + b^2)} + \frac{a^3 + b^3 - a^2 b - ab^2}{3(a^2 + ab + b^2)} = \frac{a - b}{3} + \frac{(a + b)(a - b)^2}{3(a^2 + ab + b^2)}.$$
Tương tự cho hai phân thức còn lại rồi cộng theo vế ta có:
$$\frac{(a + b)(a - b)^2}{3(a^2 + ab + b^2)} + \frac{(b + c)(b - c)^2}{3(b^2 + bc + c^2)} + \frac{(c + a)(c - a)^2}{3(c^2 + ca + a^2)} \ge 0 \qquad (\text{đpcm}).$$

## Bài tập tự luyện

1. Cho $x, y, z$ là các số thực dương thỏa mãn $x + y + z = 1$. Chứng minh rằng:
   $$5(x^2 + y^2 + z^2) \le 6(x^3 + y^3 + z^3) + 1.$$
2. Với $a, b, c$ là các số thực dương thỏa mãn $a + b + c = 1$. Chứng minh rằng:
   $$a^3 + b^3 + c^3 + \frac{15}{4}abc \ge \frac{1}{4}.$$
3. Cho các số dương $a, b, c$ thỏa mãn $a + b + c = 3$. Chứng minh rằng:
   $$\frac{a^2}{a + b^2} + \frac{b^2}{b + c^2} + \frac{c^2}{c + a^2} \ge \frac{3}{2}.$$
4. Cho $x, y, z$ là các số thực dương thỏa mãn $x + y + z = 1$. Chứng minh rằng:
   $$7(xy + yz + zx) \le 2 + 9xyz.$$
5. Cho $a, b, c$ là các số không âm thỏa mãn $a^2 + b^2 + c^2 = 3$. Chứng minh rằng:
   $$a^3 + b^3 + c^3 \ge a + b + c.$$
6. Cho $a, b, c$ là các số dương thỏa mãn $a + b + c = 3$. Chứng minh rằng: $ab + bc + ca \le 3$.
7. Cho $a, b, c$ là các số thực dương thỏa mãn $a + b + c = 2$. Chứng minh rằng:
   $$a^4 + b^4 + c^4 + abc \ge a^3 + b^3 + c^3.$$
8. Cho $x, y, z$ là các số thực dương thỏa mãn $x + y + z = 3$. Chứng minh rằng:
   $$2(x^2 + y^2 + z^2) + 3xyz \le 9.$$
