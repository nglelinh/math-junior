---
layout: thtt_article
title: "Phương pháp chứng minh các đẳng thức đại số"
slug: 01-phuong-phap-chung-minh-cac-dang-thuc-dai-so
section: "Dành cho THCS"
author: "Chu Tuấn (GV THCS Nguyễn Thượng Hiền, Ứng Hòa, Hà Nội)"
issue: 507
month: "09"
year: 2019
magazine_pages: "1–7"
pages: [5, 6, 7, 8, 9, 10, 11]
lang: vi
permalink: /thtt/507/01-phuong-phap-chung-minh-cac-dang-thuc-dai-so/
---

<figure class="thtt-fig">
<img src="{{ '/public/thtt/507/photos/header-thcs.webp' | relative_url }}" alt="Mục Dành cho Trung học Cơ sở">
</figure>

Có bốn cách chứng minh một đẳng thức đại số là: Chứng minh vế này bằng vế kia; Chứng minh hai vế bằng nhau; Đặt lại kết luận của bài toán, chứng minh $\text{VT} - \text{VP} = 0$; Suy trực tiếp từ một hằng đẳng thức hoặc từ giả thiết của bài toán.

Ta thường gặp hai dạng toán cơ bản về chứng minh đẳng thức đại số là:

## A. Chứng minh đẳng thức với các biến tự do

Các đẳng thức này thực chất là các hệ quả của các hằng đẳng thức đáng nhớ, được coi như công cụ rất hữu ích khi biến đổi đại số, chứng minh các đẳng thức có điều kiện.

- **HQ 1.** $a^2 + b^2 = (a - b)^2 + 2ab$
- **HQ 2.** $a^2 + b^2 = (a + b)^2 - 2ab$
- **HQ 3.** $(a + b + c)^2 = a^2 + b^2 + c^2 + 2(ab + bc + ca)$
- **HQ 4.** $ab(a - b) + bc(b - c) + ca(c - a) = (a - b)(b - c)(a - c)$.

Đẳng thức trên còn được viết ở các dạng sau:

$$a^2(b - c) + b^2(c - a) + c^2(a - b) = (a - b)(b - c)(a - c) \qquad (1)$$

$$a(b^2 - c^2) + b(c^2 - a^2) + c(a^2 - b^2) = (a - b)(b - c)(a - c) \qquad (2)$$

$$(a - b)(a + b)^2 + (b - c)(b + c)^2 + (c - a)(c + a)^2 = (a - b)(b - c)(a - c) \qquad (3)$$

**Chứng minh.** Biến đổi $\text{VT}$ bằng cách bỏ ngoặc, chọn biến chính $a$ rồi nhóm theo bậc của $a$, ta được:

$$\begin{aligned}
\text{VT} &= a^2(b - c) - a(b^2 - c^2) + bc(b - c) \\
&= (b - c)(a^2 + bc - ab - ac) \\
&= (b - c)[a(a - b) - c(a - b)] \\
&= (a - b)(b - c)(a - c) = \text{VP}.
\end{aligned}$$

- **HQ 5.** $(a + b + c)(ab + bc + ca) - abc = (a + b)(b + c)(c + a)$.
- **HQ 6.** $a^3 + b^3 = (a + b)^3 - 3ab(a + b)$.
- **HQ 7.** $(a + b + c)^3 = a^3 + b^3 + c^3 + 3(a + b)(b + c)(c + a)$.
- **HQ 8.** $(a + b + c)^3 = a^3 + b^3 + c^3 + 3(a + b + c)(ab + bc + ca) - 3abc$.
- **HQ 9.** $a^3 + b^3 + c^3 - 3abc = (a + b + c)(a^2 + b^2 + c^2 - ab - bc - ca)$.
- **HQ 10.** $(x - a)(x - b)(x - c) = x^3 - (a + b + c)x^2 + (ab + bc + ca)x - abc$.

**Bài toán 1.** *Chứng minh rằng*
1) $x^4 + y^4 + (x + y)^4 = 2(x^2 + xy + y^2)^2$;
2) $\dfrac{40^2 + 51^2 + 91^2}{79^2} = \dfrac{40^4 + 51^4 + 91^4}{79^4}$.

**Lời giải.**
1) Biến đổi vế trái bằng cách áp dụng HQ1, ta được

$$\begin{aligned}
\text{VT} &= (x^2 + y^2)^2 - 2x^2y^2 + (x^2 + 2xy + y^2)^2 \\
&= \left[(x^2 + y^2)^2 - x^2y^2\right] + \left[(x^2 + 2xy + y^2)^2 - x^2y^2\right] \\
&= (x^2 + xy + y^2)(x^2 - xy + y^2) + (x^2 + xy + y^2)(x^2 + 3xy + y^2) \\
&= (x^2 + xy + y^2)(2x^2 + 2xy + 2y^2) \\
&= 2(x^2 + xy + y^2)^2 = \text{VP}.
\end{aligned}$$

2) Đặt lại kết luận của bài toán, ta cần chứng minh

$$\frac{40^4 + 51^4 + 91^4}{40^2 + 51^2 + 91^2} = 79^2.$$

Áp dụng kết quả câu 1) với $x = 40, y = 51$, ta được $\text{VT} = 40^2 + 40 \cdot 51 + 51^2 = 79^2$.

**Bài toán 2.** *Áp dụng HQ2, chứng minh rằng*
1) $\sqrt{\dfrac{1}{x^2} + \dfrac{1}{y^2} + \dfrac{1}{(x + y)^2}} = \left|\dfrac{1}{x} + \dfrac{1}{y} - \dfrac{1}{x + y}\right|$;
2) $\sqrt{\dfrac{1}{x^2 + y^2} + \dfrac{1}{(x + y)^2} + \sqrt{\dfrac{1}{x^4} + \dfrac{1}{y^4} + \dfrac{1}{(x^2 + y^2)^2}}} = \left|\dfrac{1}{x} + \dfrac{1}{y} - \dfrac{1}{x + y}\right|$.

**Lời giải.**
1) Áp dụng HQ2, ta có:

$$\frac{1}{x^2} + \frac{1}{y^2} = \left(\frac{1}{x} + \frac{1}{y}\right)^2 - \frac{2}{xy} = \frac{(x + y)^2}{x^2y^2} - \frac{2}{xy},$$

do đó:

$$\text{VT} = \sqrt{\left(\frac{1}{x} + \frac{1}{y} - \frac{1}{x + y}\right)^2} = \left|\frac{1}{x} + \frac{1}{y} - \frac{1}{x + y}\right| = \text{VP}.$$

2) Áp dụng kết quả câu 1), ta có

$$\sqrt{\frac{1}{x^4} + \frac{1}{y^4} + \frac{1}{(x^2 + y^2)^2}} = \frac{1}{x^2} + \frac{1}{y^2} - \frac{1}{x^2 + y^2}.$$

Áp dụng kết quả câu 1) một lần nữa ta có đpcm.

**Bài toán 3.** *Áp dụng HQ4, chứng minh rằng $xy + yz + zx = -1$, trong các trường hợp sau:*
1) $x = \dfrac{a}{b - c};\; y = \dfrac{b}{c - a};\; z = \dfrac{c}{a - b}$;
2) $x = \dfrac{a + b}{a - b};\; y = \dfrac{b + c}{b - c};\; z = \dfrac{c + a}{c - a}$;
3) $x = \dfrac{a + m}{b - c};\; y = \dfrac{b + m}{c - a};\; z = \dfrac{c + m}{a - b}$;
4) $x = \dfrac{1 - ab}{a - b};\; y = \dfrac{1 - bc}{b - c};\; z = \dfrac{1 - ca}{c - a}$.

**Lời giải.**
1) Áp dụng HQ4:

$$ab(a - b) + bc(b - c) + ca(c - a) = (a - b)(b - c)(a - c) \qquad (1).$$

Chia hai vế của (1) cho $(a - b)(b - c)(c - a) \neq 0$, ta được:

$$\frac{ab}{(b - c)(c - a)} + \frac{bc}{(a - b)(c - a)} + \frac{ca}{(a - b)(b - c)} = -1$$

hay $xy + yz + zx = -1$. Các câu 2, 3, 4 chứng minh tương tự.

## B. Chứng minh đẳng thức có điều kiện

### I. Tổng bậc nhất bằng 0 và các kĩ thuật hạ bậc, thay giá trị, nhóm đối xứng

**Bài toán 4.** *Cho các số thực $a, b, c$ thỏa mãn điều kiện $a + b + c = 0$. Chứng minh*
1) $a^2 + b^2 + c^2 = -2(ab + bc + ca)$;
2) $a^3 + b^3 + c^3 = 3abc$;
3) $a^4 + b^4 + c^4 = 2(ab + bc + ca)^2$;
4) $a^5 + b^5 + c^5 = \dfrac{5}{2}abc(a^2 + b^2 + c^2)$;
5) $a^5(b^2 + c^2) + b^5(c^2 + a^2) + c^5(a^2 + b^2) = \dfrac{1}{2}(a^3 + b^3 + c^3)(a^4 + b^4 + c^4)$.

**Lời giải.**
1) *Cách 1.* Biến đổi vế trái bằng cách hạ bậc rồi thay giá trị ta được:

$$\text{VT} = a(-b - c) + b(-c - a) + c(-a - b) = -ab - ca - bc - ab - ca - bc = -2(ab + bc + ca) = \text{VP}.$$

*Cách 2.* Bình phương hai vế giả thiết $a + b + c = 0$ ta được: $(a + b + c)^2 = 0$ hay $a^2 + b^2 + c^2 = -2(ab + bc + ca)$.

*Cách 3.* Áp dụng HQ3, thay giá trị $a + b + c = 0$, ta có: $(a + b + c)^2 = a^2 + b^2 + c^2 + 2(ab + bc + ca)$ hay $a^2 + b^2 + c^2 = -2(ab + bc + ca)$.

2) *Cách 1.* Biến đổi vế trái bằng cách hạ bậc, thay giá trị rồi nhóm đối xứng, ta có:

$$\begin{aligned}
\text{VT} &= a^2(-b - c) + b^2(-c - a) + c^2(-a - b) \\
&= (-a^2b - ab^2) + (-b^2c - bc^2) + (-a^2c - ac^2) \\
&= ab(-a - b) + bc(-b - c) + ca(-c - a) = 3abc = \text{VP}.
\end{aligned}$$

*Cách 2.* Đặt lại kết luận của bài toán, chứng minh $a^3 + b^3 + c^3 - 3abc = 0$. Áp dụng HQ9, ta có $a^3 + b^3 + c^3 - 3abc = (a + b + c)(a^2 + b^2 + c^2 - ab - bc - ca) = 0$.

*Cách 3.* Áp dụng HQ8 rồi thay giá trị $a + b + c = 0$, ta có: $(a + b + c)^3 = a^3 + b^3 + c^3 + 3(a + b + c)(ab + bc + ca) - 3abc$ hay $a^3 + b^3 + c^3 = 3abc$.

3) *Cách 1.* Biến đổi vế trái bằng cách hạ bậc, thay giá trị rồi nhóm đối xứng, ta có:

$$\begin{aligned}
\text{VT} &= a^3(-b - c) + b^3(-c - a) + c^3(-a - b) \\
&= (-a^3b - ab^3) + (-b^3c - bc^3) + (-a^3c - ac^3) \\
&= -ab(a^2 + b^2) - bc(b^2 + c^2) - ca(c^2 + a^2) \\
&= -ab(-2ab - bc - ca) - bc(-2bc - ca - ab) - ca(-2ca - ab - bc) \\
&= 2(a^2b^2 + b^2c^2 + c^2a^2) + 4(a^2bc + ab^2c + abc^2) - 2abc(a + b + c) \\
&= 2(ab + bc + ca)^2 = \text{VP}.
\end{aligned}$$

*Cách 2.* Áp dụng HQ3 hai lần rồi thay giá trị $a + b + c = 0$, ta được $\text{VT} = \text{VP}$.

4) *Cách 1.* Biến đổi vế trái bằng cách hạ bậc, thay giá trị rồi nhóm đối xứng, ta có:

$$\begin{aligned}
\text{VT} &= a^4(-b - c) + b^4(-c - a) + c^4(-a - b) \\
&= (-a^4b - ab^4) + (-b^4c - bc^4) + (-a^4c - ac^4) \\
&= -ab(a^3 + b^3) - bc(b^3 + c^3) - ca(c^3 + a^3) \\
&= -ab(a + b)(a^2 + b^2 - ab) - bc(b + c)(b^2 + c^2 - bc) - ca(c + a)(c^2 + a^2 - ca) \\
&= abc\left[2(a^2 + b^2 + c^2) - (ab + bc + ca)\right] \\
&= \frac{5}{2}abc(a^2 + b^2 + c^2) = \text{VP}.
\end{aligned}$$

5) Biến đổi vế trái bằng cách nhóm đối xứng, thêm bớt hạng tử thiếu ta có:

$$\begin{aligned}
\text{VT} &= (a^5b^2 + a^2b^5) + (b^5c^2 + b^2c^5) + (a^5c^2 + a^2c^5) \\
&= a^2b^2(a^3 + b^3) + b^2c^2(b^3 + c^3) + a^2c^2(a^3 + c^3) \\
&= a^2b^2(a^3 + b^3 + c^3) + b^2c^2(a^3 + b^3 + c^3) + a^2c^2(a^3 + b^3 + c^3) - a^2b^2c^2(a + b + c) \\
&= \frac{1}{2}(a^3 + b^3 + c^3)\left[(a^2b^2 + b^2c^2) + (b^2c^2 + c^2a^2) + (c^2a^2 + a^2b^2)\right] \qquad (*).
\end{aligned}$$

Mặt khác $a^2b^2 + b^2c^2 = b^2(a^2 + c^2) = b^2\left[(a + c)^2 - 2ac\right] = b^4 - 2ab^2c$; tương tự $b^2c^2 + c^2a^2 = c^4 - 2abc^2$, $c^2a^2 + a^2b^2 = a^4 - 2a^2bc$.

Do đó ngoặc móc vuông của $(*)$ bằng $a^4 + b^4 + c^4 - 2abc(a + b + c) = a^4 + b^4 + c^4$. Từ đó suy ra đpcm.

### II. Tổng bậc nhất không đổi và kĩ thuật nhân thêm biến số, mô tả kết luận theo giả thiết

**Bài toán 5.** *Nếu các số hữu tỉ $a, b, c, m$ thỏa mãn $a + b + c = m$ thì $P = (am + bc)(bm + ca)(cm + ab)$ là bình phương một số hữu tỉ.*

**Lời giải.** Nhân thêm biến số vào giả thiết ta được: $am = a^2 + ab + ac$, khi đó

$$am + bc = (a^2 + ab) + (ac + bc) = (a + b)(a + c).$$

Tương tự ta cũng có: $bm + ca = (b + c)(b + a)$, $cm + ab = (c + b)(c + a)$. Từ đó ta có đpcm.

**Bài tập 5.** *Cho các số $a, b, c$ dương thỏa mãn $a + b + c = 1$. Chứng minh*

$$\sqrt{\frac{(a + bc)(b + ca)}{c + ab}} + \sqrt{\frac{(b + ca)(c + ab)}{a + bc}} + \sqrt{\frac{(c + ab)(a + bc)}{b + ca}} = 2.$$

**Lời giải.** Áp dụng kết quả bài toán 5, ta được:

$$\sqrt{\frac{(a + bc)(b + ca)}{c + ab}} = \sqrt{\frac{(a + b)(a + c)(b + c)(b + a)}{(c + a)(c + b)}} = a + b;$$

Tương tự ta cũng có: $\sqrt{\dfrac{(b + ca)(c + ab)}{a + bc}} = b + c$; $\sqrt{\dfrac{(c + ab)(a + bc)}{b + ca}} = c + a$.

Từ đó ta có $\text{VT} = 2(a + b + c) = 2$ (đpcm).

### III. Tổng bậc 2 không đổi và kĩ thuật thay giá trị, mô tả kết luận theo giả thiết

**Bài toán 6.** *Nếu các số hữu tỉ $a, b, c, m$ thỏa mãn $ab + bc + ca = m$ thì*

$$(m + a^2)(m + b^2)(m + c^2) = (a + b)^2(b + c)^2(c + a)^2.$$

**Lời giải.** Biến đổi:

$$m + a^2 = (a^2 + ab) + (bc + ca) = (a + b)(a + c) \qquad (1).$$

Tương tự: $m + b^2 = (b + a)(b + c) \quad (2)$; $m + c^2 = (c + b)(c + a) \quad (3)$.

Nhân theo vế (1), (2), (3) ta có đpcm.

### IV. Tổng bậc hai bằng không và kĩ thuật mô tả kết luận theo giả thiết

**Bài toán 7.** *Cho các số hữu tỉ $a, b, c$ khác $0$ thỏa mãn điều kiện $ab + bc + ca = 0$. Chứng minh:*
1) $M = (a^2 + 2bc)(b^2 + 2ca)(c^2 + 2ab)$ là bình phương một số hữu tỉ.
2) $\dfrac{1}{a^2 + 2bc} + \dfrac{1}{b^2 + 2ca} + \dfrac{1}{c^2 + 2ab} = 0$;
3) $\dfrac{bc}{a^2 + 2bc} + \dfrac{ca}{b^2 + 2ca} + \dfrac{ab}{c^2 + 2ab} = -1$.

**Lời giải.**
1) Ta có: $a^2 + 2bc = a^2 + bc - ab - ca = a(a - b) - c(a - b) = (a - b)(a - c)$.

Tương tự ta cũng có: $b^2 + 2ca = (b - a)(b - c)$, $c^2 + 2ab = (c - a)(c - b)$. Do đó ta có:

$$M = \left[(a - b)(b - c)(c - a)\right]^2.$$

2) Theo kết quả của câu 1) ta có:

$$\text{VT} = \frac{1}{(a - b)(a - c)} + \frac{1}{(b - c)(b - a)} + \frac{1}{(c - a)(c - b)} = -\frac{a - b + b - c + c - a}{(a - b)(b - c)(c - a)} = 0.$$

### V. Tổng nghịch đảo không đổi và kĩ thuật nhóm các hạng tử

**Bài toán 8.** *Nếu $\dfrac{1}{x + y + z} = \dfrac{1}{x} + \dfrac{1}{y} + \dfrac{1}{z} = m$ thì tồn tại một trong ba số $x, y, z$ bằng $\dfrac{1}{m}$ (tạp chí in $m$).*

**Lời giải.** *Cách 1.* Từ giả thiết suy ra

$$\frac{1}{x} + \frac{1}{y} = \frac{1}{x + y + z} - \frac{1}{z} = -\frac{x + y}{z(x + y + z)}$$

hay $(x + y)(zx + yz + z^2) + (x + y)xy = 0 \Rightarrow (x + y)(y + z)(z + x) = 0$.

Điều này chứng tỏ $x + y = 0$ hoặc $y + z = 0$ hoặc $z + x = 0$. Từ đó rút ra $x = \dfrac{1}{m}$ hoặc $y = \dfrac{1}{m}$ hoặc $z = \dfrac{1}{m}$ *(nguyên bản ghi $x = m$ hoặc $y = m$, hoặc $z = m$)*.

*Cách 2.* Từ giả thiết và áp dụng HQ7, HQ8 ta có:

$$(x + y + z)(xy + yz + zx) - xyz = (x + y)(y + z)(z + x) = 0.$$

Suy ra $x = m$ hoặc $y = m$ hoặc $z = m$ *(tương ứng với $\dfrac{1}{x + y + z} = \dfrac{1}{m}$)*.

**Bài tập 8.** *Cho các số thực $x, y, z$ thỏa mãn $\dfrac{1}{x} + \dfrac{1}{y} + \dfrac{1}{z} = \dfrac{1}{x + y + z}$. Chứng minh rằng*
1) Trong ba số $x, y, z$ có ít nhất hai số đối nhau.
2) $\dfrac{1}{x^{2n+1}} + \dfrac{1}{y^{2n+1}} + \dfrac{1}{z^{2n+1}} = \dfrac{1}{x^{2n+1} + y^{2n+1} + z^{2n+1}}$, $\forall n \in \mathbb{N}$.
3)* $\dfrac{1}{\sqrt[3]{x}} + \dfrac{1}{\sqrt[3]{y}} + \dfrac{1}{\sqrt[3]{z}} = \dfrac{1}{\sqrt[3]{x + y + z}}$.

**Hướng dẫn.** Từ giả thiết suy ra

$$\frac{1}{x} + \frac{1}{y} = \frac{1}{x + y + z} - \frac{1}{z} = -\frac{x + y}{z(x + y + z)} \Rightarrow \frac{x + y}{xy} = -\frac{x + y}{zx + yz + z^2}$$

hay $(x + y)(zx + yz + z^2) + (x + y)xy = 0 \Rightarrow (x + y)(y + z)(z + x) = 0$.

Nếu $x + y = 0 \Rightarrow x = -y \Rightarrow x^{2n+1} = -y^{2n+1}$, do đó $x^{2n+1} + y^{2n+1} = 0$, $\dfrac{1}{x^{2n+1}} + \dfrac{1}{y^{2n+1}} = 0$. Tương tự, ta suy ra các đẳng thức cần chứng minh.

### VI. Tích không đổi và các kĩ thuật: thay hằng bằng biến, thay biến bằng hằng, đổi biến số, thay bằng nghịch đảo

**Bài toán 9.** *Cho $xyz = 1$. Chứng minh*

$$\frac{1}{1 + x + xy} + \frac{1}{1 + y + yz} + \frac{1}{1 + z + zx} = 1.$$

**Lời giải.** *Cách 1.* Biến đổi $\text{VT}$ bằng cách thay hằng số $1 = xyz$ vào tử và mẫu của phân thức thứ hai:

$$\frac{1}{1 + y + yz} = \frac{xyz}{xyz + y + yz} = \frac{y \cdot zx}{y(1 + z + zx)} = \frac{zx}{1 + z + zx};$$

Thay $1 = xyz$ hai lần, lần thứ nhất vào tử và mẫu của phân thức thứ nhất, lần thứ hai vào mẫu của phân thức vừa thu được, ta có:

$$\frac{1}{1 + x + xy} = \frac{xyz}{xyz + x + xy} = \frac{x \cdot yz}{x(1 + y + yz)} = \frac{yz}{xyz + y + yz} = \frac{y \cdot z}{y(1 + z + zx)} = \frac{z}{1 + z + zx}.$$

Vậy $\text{VT} = \dfrac{1 + z + zx}{1 + z + zx} = 1 = \text{VP}$.

*Cách 2.* Vì $\text{VP} = 1 = \dfrac{1 + x + xy}{1 + x + xy}$ nên biểu thị các phân thức ở $\text{VT}$ bằng cách nhân thêm biến số. Nhân tử và mẫu của phân thức thứ hai với $x$, phân thức thứ ba với $xy$, ta được:

$$\frac{1}{1 + y + yz} = \frac{x}{x + xy + xyz} = \frac{x}{1 + x + xy}; \qquad \frac{1}{1 + z + zx} = \frac{xy}{xy + xyz + x \cdot xyz} = \frac{xy}{1 + x + xy}.$$

Do đó $\text{VT} = \dfrac{1 + x + xy}{1 + x + xy} = 1 = \text{VP}$.

*Cách 3.* Đổi biến số, đặt $x = \dfrac{a}{b},\; y = \dfrac{b}{c},\; z = \dfrac{c}{a}$, $abc \neq 0$ thì $xyz = 1$. Khi đó

$$\text{VT} = \frac{bc}{ab + bc + ca} + \frac{ca}{ab + bc + ca} + \frac{ab}{ab + bc + ca} = \frac{ab + bc + ca}{ab + bc + ca} = 1 = \text{VP}.$$

*Cách 4.* Thay bằng nghịch đảo $yz = \dfrac{1}{x},\; z = \dfrac{1}{xy}$ vào $\text{VT}$, ta có:

$$\text{VT} = \frac{1}{1 + x + xy} + \frac{1}{1 + y + \dfrac{1}{x}} + \frac{1}{1 + \dfrac{1}{xy} + \dfrac{1}{y}} = \frac{1 + x + xy}{1 + x + xy} = 1 = \text{VP}.$$

### VII. Tỉ số không đổi với tính chất của dãy tỉ số bằng nhau và kĩ thuật tham số hóa, kĩ thuật nhân thêm biến số

**Bài toán 10.**
1) *Cho $\dfrac{a}{b} = \dfrac{b}{c} = \dfrac{c}{d}$. Chứng minh $\left(\dfrac{a + b + c}{b + c + d}\right)^3 = \dfrac{a^3 + b^3 + c^3}{b^3 + c^3 + d^3}$.*
2) *Cho $\dfrac{x^2 - yz}{a} = \dfrac{y^2 - zx}{b} = \dfrac{z^2 - xy}{c}$. Chứng minh $\dfrac{a^2 - bc}{x} = \dfrac{b^2 - ca}{y} = \dfrac{c^2 - ab}{z}$.*

**Lời giải.**
1) Áp dụng tính chất của dãy tỉ số bằng nhau, ta có: $\dfrac{a}{b} = \dfrac{b}{c} = \dfrac{c}{d} = \dfrac{a + b + c}{b + c + d}$, suy ra: $\dfrac{a}{b} \cdot \dfrac{b}{c} \cdot \dfrac{c}{d} = \left(\dfrac{a + b + c}{b + c + d}\right)^3$. Do đó:

$$\frac{a}{d} = \left(\frac{a + b + c}{b + c + d}\right)^3 \qquad (1)$$

Lại có $\dfrac{a}{b} \cdot \dfrac{b}{c} \cdot \dfrac{c}{d} = \dfrac{a^3}{b^3} = \dfrac{b^3}{c^3} = \dfrac{c^3}{d^3} = \dfrac{a^3 + b^3 + c^3}{b^3 + c^3 + d^3}$ hay

$$\frac{a}{d} = \frac{a^3 + b^3 + c^3}{b^3 + c^3 + d^3} \qquad (2)$$

Từ (1) và (2) suy ra đpcm.

2) Đặt $\dfrac{x^2 - yz}{a} = \dfrac{y^2 - zx}{b} = \dfrac{z^2 - xy}{c} = t$ thì $t^2 = \dfrac{(x^2 - yz)^2}{a^2} = \dfrac{(y^2 - zx)(z^2 - xy)}{bc}$.

Áp dụng tính chất của dãy tỉ số bằng nhau, ta có:

$$t^2 = \frac{x^4 - 2x^2yz + y^2z^2 - y^2z^2 + xy^3 + xz^3 - x^2yz}{a^2 - bc} = \frac{x(x^3 + y^3 + z^3 - 3xyz)}{a^2 - bc},$$

suy ra $\dfrac{x}{a^2 - bc} = \dfrac{t^2}{x^3 + y^3 + z^3 - 3xyz}$ (1). Tương tự như trên, ta cũng có:

$$\frac{y}{b^2 - ca} = \frac{t^2}{x^3 + y^3 + z^3 - 3xyz} \quad (2); \qquad \frac{z}{c^2 - ab} = \frac{t^2}{x^3 + y^3 + z^3 - 3xyz} \quad (3).$$

Từ (1), (2), (3) ta có đpcm.

**Bài toán 11.** *Cho $\dfrac{a}{b} = \dfrac{c}{d}$. Chứng minh các đẳng thức sau:*
1) $\dfrac{(a - b)^2}{(c - d)^2} = \dfrac{ab}{cd}$;
2) $\dfrac{ac}{bd} = \dfrac{a^2 - c^2}{b^2 - d^2}$;
3) $\dfrac{ab}{a^2 - b^2} = \dfrac{cd}{c^2 - d^2}$;
4) $\dfrac{(a + b)^2}{(c + d)^2} = \dfrac{a^2 + b^2}{c^2 + d^2}$;
5) $\dfrac{(a + b)^3}{(c + d)^3} = \dfrac{a^3 + b^3}{c^3 + d^3}$.

**Lời giải.**
1) Từ giả thiết $\dfrac{a}{b} = \dfrac{c}{d}$, suy ra $\begin{cases} a = ct \\ b = dt \end{cases} (t \neq 0)$. Biến đổi hai vế bằng cách thay $a = ct, b = dt$ ta có:

$$\text{VT} = \frac{t^2(c - d)^2}{(c - d)^2} = t^2; \qquad \text{VP} = \frac{t^2cd}{cd} = t^2.$$

Từ đó ta có đpcm.
2) Các câu còn lại làm tương tự.

### VIII. Tổng các lũy thừa đồng bậc không đổi và kĩ thuật biến đổi tương đương

**Bài toán 12.**
1) *Cho các số thực $a, b, x, y$ thỏa mãn hệ điều kiện: $x + y = a + b$ (1) và $x^2 + y^2 = a^2 + b^2$ (2). Chứng minh $x^n + y^n = a^n + b^n$ (3), $\forall n \in \mathbb{N}^*$.*
2) *Chứng minh rằng nếu đẳng thức $x^n + y^n + z^n = a^n + b^n + c^n$ đúng với $n = 1, 2, 3$ thì cũng đúng $\forall n \in \mathbb{N}^*$.*
3) *Cho các số thực $a, b, x, y$ thỏa mãn hệ điều kiện: $x^2 + y^2 = 1$ (1) và $\dfrac{x^4}{a} + \dfrac{y^4}{b} = \dfrac{1}{a + b}$ (2). Chứng minh $\dfrac{x^{2n}}{a^n} + \dfrac{y^{2n}}{b^n} = \dfrac{2}{(a + b)^n}$.*

**Lời giải.**
1) Biến đổi giả thiết, từ (1) ta có: $x - a = b - y \; (i)$, $x - b = a - y \; (i')$; từ (2) ta có: $x^2 - a^2 = b^2 - y^2$ hay $(x - a)(x + a) = (b - y)(b + y) \; (ii)$ và $x^2 - b^2 = a^2 - y^2$ hay $(x - b)(x + b) = (a - y)(a + y) \; (ii')$.

Từ $(i'), (ii')$ suy ra: $x - a = y - b = 0 \Leftrightarrow x = a;\; y = b$. Từ $(i), (ii)$ suy ra: $x - b = y - a = 0 \Leftrightarrow x = b;\; y = a$. Vậy ta luôn có (3) $\forall n \in \mathbb{N}^*$.

2) Với $n = 1, 2$ ta có:

$$\begin{cases} x + y + z = a + b + c \\ x^2 + y^2 + z^2 = a^2 + b^2 + c^2 \end{cases} \Rightarrow (x + y + z)^2 = (a + b + c)^2$$

hay $x^2 + y^2 + z^2 + 2(xy + yz + zx) = a^2 + b^2 + c^2 + 2(ab + bc + ca) \Rightarrow xy + yz + zx = ab + bc + ca$.

Với $n = 3$ ta có: $x^3 + y^3 + z^3 = a^3 + b^3 + c^3$

$$\Rightarrow (x + y + z)(x^2 + y^2 + z^2 - xy - yz - zx) + 3xyz = (a + b + c)(a^2 + b^2 + c^2 - ab - bc - ca) + 3abc \Rightarrow xyz = abc.$$

Do đó $x, y, z$ là nghiệm của PT: $X^3 - (a + b + c)X^2 + (ab + bc + ca)X - abc = 0 \Leftrightarrow (X - a)(X - b)(X - c) = 0 \Leftrightarrow X = a, X = b, X = c$. Do đó $(x, y, z)$ là hoán vị của $(a, b, c)$. Vậy $x^n + y^n + z^n = a^n + b^n + c^n$.

3) Biến đổi giả thiết:

$$\frac{1}{a + b} = \frac{x^4}{a} + \frac{y^4}{b} = \frac{(bx^2 - ay^2)^2}{ab(a + b)} + \frac{(x^2 + y^2)^2}{a + b}.$$

Kết hợp với $x^2 + y^2 = 1$, thu được:

$$\frac{(bx^2 - ay^2)^2}{ab(a + b)} = 0 \Leftrightarrow bx^2 = ay^2 \Leftrightarrow \frac{x^2}{a} = \frac{y^2}{b} = \frac{x^2 + y^2}{a + b} = \frac{1}{a + b}.$$

Từ đó rút ra:

$$\left(\frac{x^2}{a}\right)^n = \left(\frac{y^2}{b}\right)^n = \frac{1}{(a + b)^n} \Rightarrow \frac{x^{2n}}{a^n} + \frac{y^{2n}}{b^n} = \frac{2}{(a + b)^n}.$$

## Bài tập áp dụng

**1.** Áp dụng HQ1, HQ2. Chứng minh các đẳng thức:
1) $\sqrt{x^2 + y^2 + \dfrac{x^2y^2}{(x + y)^2}} = \left|x + y - \dfrac{xy}{x + y}\right|$;
2) $\sqrt{x^2 + \dfrac{1}{y^2} + \dfrac{x^2}{(xy + 1)^2}} = \left|x + \dfrac{1}{y} - \dfrac{x}{xy + 1}\right|$;
3) $\sqrt{\dfrac{1}{(a - b)^2} + \dfrac{1}{(b - c)^2} + \dfrac{1}{(c - a)^2}} = \left|\dfrac{1}{a - b} + \dfrac{1}{b - c} - \dfrac{1}{c - a}\right|$;
4) $\sqrt{1 + 2013^2 + \dfrac{2013^2}{2012^2}} = 2013\dfrac{1}{2012}$;
5) $\sqrt{0{,}6^4 + 0{,}8^4 + 0{,}6^4 \cdot 0{,}8^4} = 0{,}7696$;
6) $\sqrt{2006^2 + 2007^2 + 4026042^2} = 2006^2 + 2006 + 1$.

**2.** Áp dụng HQ3, chứng minh các đẳng thức:
1) $\dfrac{b - c}{(a - b)(a - c)} + \dfrac{c - a}{(b - c)(b - a)} + \dfrac{a - b}{(c - a)(c - b)} = \dfrac{2}{a - b} + \dfrac{2}{b - c} + \dfrac{2}{c - a}$;
2) $\dfrac{a^2 - bc}{(a + b)(a + c)} + \dfrac{b^2 - ca}{(b + c)(b + a)} + \dfrac{c^2 - ba}{(c + a)(c + b)} = 0$;
3) $M = N$, với $M = \dfrac{a^2}{(a + b)(a + c)} + \dfrac{b^2}{(b + c)(b + a)} + \dfrac{c^2}{(c + a)(c + b)}$; $N = \dfrac{bc}{(a + b)(a + c)} + \dfrac{ca}{(b + c)(b + a)} + \dfrac{ba}{(c + a)(c + b)}$;
4) $\dfrac{(b + c)^2}{(a - b)(c - a)} + \dfrac{(c + a)^2}{(b - c)(a - b)} + \dfrac{(a + b)^2}{(c - a)(b - c)} = -1$;
5) $\dfrac{(a + b)(a + c)}{(a - b)(c - a)} + \dfrac{(b + c)(b + a)}{(b - c)(a - b)} + \dfrac{(c + a)(c + b)}{(c - a)(b - c)} = -1$;
6) $\dfrac{mbc + n}{(a - b)(a - c)} + \dfrac{mca + n}{(b - c)(b - a)} + \dfrac{mab + n}{(c - a)(c - b)} = m$.

**3.** Cho các số thực $a, b, c$ thỏa mãn điều kiện $a + b + c = 0$. Chứng minh rằng:
1) $a^5 + b^5 + c^5 = -5abc(ab + bc + ca)$;
2) $a^5 + b^5 + c^5 = \dfrac{5}{6}(a^2 + b^2 + c^2)(a^3 + b^3 + c^3)$;
3) $a^7 + b^7 + c^7 = 7abc(a^2b^2 + b^2c^2 + c^2a^2)$;
4) $a^7 + b^7 + c^7 = \dfrac{7}{10}(a^2 + b^2 + c^2)(a^5 + b^5 + c^5)$;
5) $a^7 + b^7 + c^7 = \dfrac{7}{12}(a^3 + b^3 + c^3)(a^4 + b^4 + c^4)$;
6) Tổng $Q = a^5(b^2 + c^2) + b^5(c^2 + a^2) + c^5(a^2 + b^2)$ bằng các biểu thức sau:
   - a) $3abc(a^2b^2 + b^2c^2 + c^2a^2)$;
   - b) $3abc(ab + bc + ca)^2$;
   - c) $\dfrac{3abc}{4}(a^2 + b^2 + c^2)^2$.
7) $M \cdot N \cdot P = 1$, với $M = \dfrac{4bc - a^2}{bc + 2a^2}$; $N = \dfrac{4ca - b^2}{ca + 2b^2}$; $P = \dfrac{4ab - c^2}{ab + 2c^2}$;
8) $\dfrac{a^2 + b^2}{a + b} + \dfrac{b^2 + c^2}{b + c} + \dfrac{c^2 + a^2}{c + a} = \dfrac{a^3}{bc} + \dfrac{b^3}{ca} + \dfrac{c^3}{ab}$;
9) $\dfrac{(ab + 2c^2)(bc + 2a^2)(ca + 2b^2)}{(2ab^2 + 2bc^2 + 2ca^2 + 3abc)^2} = -1$.

**4.** Chứng minh rằng, nếu:
1) $\sqrt[3]{a} + \sqrt[3]{b} + \sqrt[3]{c} = \sqrt[3]{a + b + c}$ thì $\sqrt[2n+1]{a} + \sqrt[2n+1]{b} + \sqrt[2n+1]{c} = \sqrt[2n+1]{a + b + c}$ với $n \in \mathbb{N}^*$;
2) $\dfrac{1}{\sqrt[3]{a}} + \dfrac{1}{\sqrt[3]{b}} + \dfrac{1}{\sqrt[3]{c}} = \dfrac{1}{3}$ và $\sqrt[3]{a} + \sqrt[3]{b} + \sqrt[3]{c} = \sqrt{6 + 2\sqrt{5}} - \sqrt{29 - 12\sqrt{5}}$ thì trong ba số $a, b, c$ ít nhất có một số bằng $27$;
3) $\dfrac{1}{\sqrt[3]{a}} + \dfrac{1}{\sqrt[3]{b}} + \dfrac{1}{\sqrt[3]{c}} = \dfrac{1}{2}$ và $\sqrt[3]{a} + \sqrt[3]{b} + \sqrt[3]{c} = 2$ thì trong ba số $a, b, c$ ít nhất có một số bằng $8$;
4) $\sqrt[3]{a} + \sqrt[3]{b} + \sqrt[3]{c} = \dfrac{4}{\sqrt[3]{a}} + \dfrac{4}{\sqrt[3]{b}} + \dfrac{4}{\sqrt[3]{c}}$ và $\sqrt[3]{abc} = 8$ thì trong ba số $a, b, c$ ít nhất có một số bằng $8$.

**5.** Nếu các số thực $a, b, c$ khác $0$ thỏa mãn đẳng thức $a^2(b - c) + b^2(c - a) + c^2(a - b) = 0$ thì tồn tại hai số bằng nhau.

**6.** Chứng minh rằng nếu $a, b, c$ là các số hữu tỉ thỏa mãn $abc = 1$ thì một trong ba số $a, b, c$ bằng:
1) Bình phương một số hữu tỉ khi $\dfrac{a}{b^2} + \dfrac{b}{c^2} + \dfrac{c}{a^2} = \dfrac{b^2}{a} + \dfrac{a^2}{c} + \dfrac{c^2}{b}$;
2) Lập phương một số hữu tỉ khi $\dfrac{a}{b^3} + \dfrac{b}{c^3} + \dfrac{c}{a^3} = \dfrac{b^3}{a} + \dfrac{a^3}{c} + \dfrac{c^3}{b}$;
3) Lũy thừa bậc 4 một số hữu tỉ khi $\dfrac{a}{b^4} + \dfrac{b}{c^4} + \dfrac{c}{a^4} = \dfrac{b^4}{a} + \dfrac{a^4}{c} + \dfrac{c^4}{b}$;
4) Lũy thừa bậc 5 một số hữu tỉ khi $\dfrac{a}{b^5} + \dfrac{b}{c^5} + \dfrac{c}{a^5} = \dfrac{b^5}{a} + \dfrac{a^5}{c} + \dfrac{c^5}{b}$.
