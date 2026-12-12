---
layout: thtt_article
title: "Ứng dụng về tính chất của dãy tỉ số bằng nhau (Tiếp theo kỳ trước)"
slug: 01-ung-dung-ve-tinh-chat-cua-day-ti-so-bang-nhau
section: "Dành cho Trung học cơ sở"
author: "Vũ Hữu Chín (GV THCS Hồng Bàng, Hải Phòng)"
issue: 471
month: "09"
year: 2016
magazine_pages: "1–4"
pages: [3, 4, 5, 6]
lang: vi
permalink: /thtt/471/01-ung-dung-ve-tinh-chat-cua-day-ti-so-bang-nhau/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/471/photos/header-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho Trung học cơ sở">
</figure>

## Dạng 3. Chứng minh đẳng thức

### Bài toán 3.1
Cho ba số $a, b, c$ thỏa mãn:

$$\frac{a}{2014} = \frac{b}{2015} = \frac{c}{2016}.$$

Chứng minh: $4(a - b)(b - c) = (c - a)^2$.

**Lời giải.**

*Cách 1.* Từ đề bài áp dụng tính chất của dãy tỉ số bằng nhau, ta có:

$$\frac{a}{2014} = \frac{b}{2015} = \frac{c}{2016} = \frac{a - b}{-1} = \frac{b - c}{-1} = \frac{c - a}{2}.$$

Suy ra $a - c = 2(a - b) = 2(b - c)$

$$\Rightarrow (a - c)(a - c) = 2(a - b)\cdot 2(b - c) \Leftrightarrow (c - a)^2 = 4(a - b)(b - c).$$

*Cách 2.* Đặt $\dfrac{a}{2014} = \dfrac{b}{2015} = \dfrac{c}{2016} = k$. Suy ra $a = 2014k$, $b = 2015k$, $c = 2016k$. Từ đó biến đổi được $\text{VT} = \text{VP}$, ta có điều phải chứng minh. $\square$

*Nhận xét.* Từ bài toán 3.1 ta có thể đề xuất bài toán tương tự: Cho ba số $a, b, c$ thỏa mãn $\dfrac{a}{k} = \dfrac{b}{k+1} = \dfrac{c}{k+2}$. Chứng minh rằng $4(a - b)(b - c) = (c - a)^2$.

---

### Bài toán 3.2
Biết $x^2 + xy + \dfrac{y^2}{3} = 2015$; $z^2 + \dfrac{y^2}{3} = 1009$, $x^2 + xz + z^2 = 1006$, $x \neq 0$, $z \neq 0$, $x \neq -z$. Chứng minh rằng: $\dfrac{2z}{x} = \dfrac{y + z}{x + z}$.

**Lời giải.** Vì $1009 + 1006 = 2015$, nên

$$x^2 + xy + \frac{y^2}{3} = z^2 + \frac{y^2}{3} + x^2 + xz + z^2$$

$$\Leftrightarrow x(y - z) = 2z^2 \Rightarrow \frac{2z}{x} = \frac{y - z}{z} \quad (\text{vì } x \neq 0, z \neq 0)$$

$$\Rightarrow \frac{2z}{x} = \frac{y - z}{z} = \frac{2z + y - z}{x + z} = \frac{y + z}{x + z} \quad (\text{vì } x \neq -z).$$

Vậy $\dfrac{2z}{x} = \dfrac{y + z}{x + z}$. $\square$

*Nhận xét.* Từ bài toán trên ta có thể đề xuất bài toán mới: Cho biết $x^2 + xy + \dfrac{y^2}{3} = a + b$, $z^2 + \dfrac{y^2}{3} = a$, $x^2 + xz + z^2 = b$ và $x \neq 0$, $z \neq 0$, $x \neq -z$. Chứng minh rằng $\dfrac{2z}{x} = \dfrac{y + z}{x + z}$.

---

### Bài toán 3.3
Cho $\dfrac{x}{a + 2b + c} = \dfrac{y}{2a + b - c} = \dfrac{z}{4a - 4b + c}$. Chứng minh rằng:

$$\frac{a}{x + 2y + z} = \frac{b}{2x + y - z} = \frac{c}{4x - 4y + z}.$$

**Lời giải.**

- Xét $a = b = c = 0$, không thỏa mãn $a + 2b + c \neq 0$.
- Xét $a, b, c \neq 0$. Đặt

$$k = \frac{x}{a + 2b + c} = \frac{y}{2a + b - c} = \frac{z}{4a - 4b + c}.$$

Theo tính chất dãy tỉ số bằng nhau có:

$$k = \frac{x}{a + 2b + c} = \frac{2y}{2(2a + b - c)} = \frac{z}{4a - 4b + c}$$

$$= \frac{x + 2y + z}{(a + 2b + c) + 2(2a + b - c) + (4a - 4b + c)} = \frac{x + 2y + z}{9a}.$$

Lập luận tương tự:

$$k = \frac{2x + y - z}{2(a + 2b + c) + (2a + b - c) - (4a - 4b + c)} = \frac{2x + y - z}{9b},$$

$$k = \frac{4x - 4y + z}{4(a + 2b + c) - 4(2a + b - c) + (4a - 4b + c)} = \frac{4x - 4y + z}{9c}.$$

Suy ra $\dfrac{x + 2y + z}{9a} = \dfrac{2x + y - z}{9b} = \dfrac{4x - 4y + z}{9c}$ (vì $a, b, c \neq 0$).

Vậy $\dfrac{a}{x + 2y + z} = \dfrac{b}{2x + y - z} = \dfrac{c}{4x - 4y + z}$. $\square$

*Nhận xét.* Áp dụng tính chất dãy tỉ số bằng nhau, tính $\dfrac{x + 2y + z}{9a}$ theo $k$. Tương tự tính được $\dfrac{2x + y - z}{9b}$, $\dfrac{4x - 4y + z}{9c}$ theo $k$. Từ đó suy ra điều chứng minh.

---

### Bài toán 3.4
Cho $\dfrac{x}{a} = \dfrac{y}{b} = \dfrac{z}{c}$ và $a + b + c = a^2 + b^2 + c^2 = 1$. Tìm hệ thức liên hệ giữa $x, y, z$ không phụ thuộc vào $a, b, c$.

**Lời giải.** Áp dụng tính chất dãy tỉ số bằng nhau ta có:

$$\frac{x}{a} = \frac{y}{b} = \frac{z}{c} = \frac{x + y + z}{a + b + c} = x + y + z \quad (\text{do } a + b + c = 1).$$

Suy ra $\dfrac{x^2}{a^2} = (x + y + z)^2$.

Mặt khác

$$\frac{x^2}{a^2} = \frac{y^2}{b^2} = \frac{z^2}{c^2} = \frac{x^2 + y^2 + z^2}{a^2 + b^2 + c^2} = x^2 + y^2 + z^2 \quad (\text{do } a^2 + b^2 + c^2 = 1).$$

Do đó $(x + y + z)^2 = x^2 + y^2 + z^2$. $\square$

*Nhận xét.* Dựa vào tính chất dãy tỉ số bằng nhau và đề bài để giải bài toán.

---

### Bài toán 3.5
Cho

$$\frac{bz + cy}{x(-ax + by + cz)} = \frac{cx + az}{y(ax - by + cz)} = \frac{ay + bx}{z(ax + by - cz)} \quad (1).$$

Chứng minh:

a) $\dfrac{ay + bx}{c} = \dfrac{bz + cy}{a} = \dfrac{cx + az}{b}$;

b) $\dfrac{x}{a(b^2 + c^2 - a^2)} = \dfrac{y}{b(a^2 + c^2 - b^2)} = \dfrac{z}{c(a^2 + b^2 - c^2)}$.

**Lời giải.**

a) Đặt

$$k = \frac{xyz(bz + cy)}{x(-ax + by + cz)} = \frac{xyz(cx + az)}{y(ax - by + cz)} = \frac{xyz(ay + bx)}{z(ax + by - cz)}$$

$$\Rightarrow k = \frac{yz(bz + cy)}{-ax + by + cz} = \frac{xz(cx + az)}{ax - by + cz} = \frac{xy(ay + bx)}{ax + by - cz}.$$

Suy ra

$$k = \frac{yz(bz + cy)}{-ax + by + cz} = \frac{xz(cx + az)}{ax - by + cz} = \frac{yz(bz + cy) + xz(cx + az)}{2cz} = \frac{c(x^2 + y^2) + z(ax + by)}{2c}.$$

Lập luận tương tự có:

$$k = \frac{a(y^2 + z^2) + x(by + cz)}{2a} = \frac{b(z^2 + x^2) + y(cz + ax)}{2b}.$$

Suy ra:

$$\frac{c(x^2 + y^2) + z(ax + by)}{c} = \frac{a(y^2 + z^2) + x(by + cz)}{a} = \frac{b(z^2 + x^2) + y(cz + ax)}{b}.$$

Trừ mỗi tỉ số trên với $(x^2 + y^2 + z^2)$, suy ra

$$\frac{z(ax + by - cz)}{c} = \frac{x(by + cz - ax)}{a} = \frac{y(cz + ax - by)}{b} \quad (2).$$

Nhân các đẳng thức của $(2)$ với các đẳng thức của $(1)$ tương ứng, ta có

$$\frac{ay + bx}{c} = \frac{bz + cy}{a} = \frac{cx + az}{b} = \frac{1}{M}.$$

b) Từ phần a) suy ra:

$$c^2 = (ay + bx)cM, \quad b^2 = (cx + az)bM, \quad a^2 = (bz + cy)aM$$

$$\Rightarrow b^2 + c^2 - a^2 = 2bcxM, \quad c^2 + a^2 - b^2 = 2cayM, \quad a^2 + b^2 - c^2 = 2abzM.$$

$$\Rightarrow \frac{1}{2abcM} = \frac{x}{a(b^2 + c^2 - a^2)} = \frac{y}{b(c^2 + a^2 - b^2)} = \frac{z}{c(a^2 + b^2 - c^2)}.$$

Vậy ta có điều phải chứng minh. $\square$

*Nhận xét.* Bài toán trên là bài toán khó, phải nhân các tỉ số bằng nhau với cùng $xyz \neq 0$, vận dụng tính chất dãy tỉ số bằng nhau đưa dãy số đã cho về dãy số đơn giản, sau đó nhân phù hợp với dãy tỉ số ban đầu để được kết quả cần chứng minh.

---

### Bài toán 3.6
Cho các số thực dương $a, b, c, x, y, z$ và $x^2 - yz \neq 0$; $y^2 - zx \neq 0$; $z^2 - xy \neq 0$ thỏa mãn $\dfrac{x^2 - yz}{a} = \dfrac{y^2 - xz}{b} = \dfrac{z^2 - xy}{c}$. Chứng minh rằng:

$$\frac{a^2 - bc}{x} = \frac{b^2 - ca}{y} = \frac{c^2 - ab}{z}.$$

**Lời giải.** Từ đề bài, đặt $\dfrac{a}{x^2 - yz} = \dfrac{b}{y^2 - zx} = \dfrac{c}{z^2 - xy} = k$.

$$\Rightarrow k^2 = \frac{a^2}{x^4 - 2x^2yz + y^2z^2} = \frac{bc}{y^2z^2 - xy^3 - xz^3 + x^2yz} = \frac{a^2 - bc}{x(x^3 + y^3 + z^3 - 3xyz)} \quad (1).$$

Lập luận tương tự:

$$k^2 = \frac{b^2}{y^4 - 2y^2xz + x^2z^2} = \frac{ac}{x^2z^2 - yx^3 - yz^3 + y^2xz} = \frac{b^2 - ac}{y(x^3 + y^3 + z^3 - 3xyz)} \quad (2),$$

$$k^2 = \frac{c^2}{z^4 - 2z^2xy + x^2y^2} = \frac{ab}{x^2y^2 - zx^3 - zy^3 + z^2xy} = \frac{c^2 - ab}{z(x^3 + y^3 + z^3 - 3xyz)} \quad (3).$$

Từ $(1), (2), (3)$ ta có điều phải chứng minh. $\square$

*Nhận xét.* Từ đề bài để xuất hiện $a^2 - bc$, ta phải xét $k^2$. Từ đó xuất hiện dãy tỉ số bằng nhau, suy ra điều cần chứng minh.

---

## Dạng IV. Giải các bài toán thực tế

### Bài toán 4.1
Một miếng đất hình tam giác có chu vi bằng $99\text{ m}$. Biết rằng nếu cộng lần lượt độ dài từng 2 đường cao của tam giác đó thì tỉ lệ với $5 : 7 : 8$. Tìm độ dài ba cạnh của miếng đất đó.

**Lời giải.** Gọi ba cạnh của miếng đất hình tam giác $ABC$ lần lượt là $a, b, c$ và ba đường cao tương ứng với ba cạnh là $h_a, h_b, h_c$; $S$ là diện tích tam giác $ABC$. Theo đề bài có

$$\frac{h_a + h_b}{5} = \frac{h_b + h_c}{7} = \frac{h_c + h_a}{8} = \frac{h_a + h_b + h_c}{10} = k.$$

Suy ra $h_a + h_b = 5k$; $h_b + h_c = 7k$; $h_c + h_a = 8k$; $h_a + h_b + h_c = 10k$.

Suy ra $h_c = 5k$; $h_b = 2k$; $h_a = 3k$. Ta có

$$2S = ah_a = bh_b = ch_c \Rightarrow a \cdot 3k = b \cdot 2k = c \cdot 5k$$

$$\Rightarrow \frac{a}{10} = \frac{b}{15} = \frac{c}{6} = \frac{a + b + c}{31} = \frac{99}{31}.$$

Suy ra $a = \dfrac{990}{31}$; $b = \dfrac{1485}{31}$; $c = \dfrac{594}{31}$.

Vậy các cạnh của miếng đất là: $\dfrac{990}{31}\text{ (m)}$; $\dfrac{1485}{31}\text{ (m)}$; $\dfrac{594}{31}\text{ (m)}$. $\square$

*Nhận xét.* Trong bài toán trên sử dụng hệ thức giữa cạnh và đường cao tương ứng trong tam giác, suy ra quan hệ giữa ba cạnh của tam giác. Vận dụng tính chất dãy tỉ số bằng nhau để giải được bài toán.

---

### Bài toán 4.2
Một hỗn hợp gồm 5 chất và nặng $5327156605\text{ gam}$ *(trong bài in nhầm $5327256605$ ở đề, lời giải dùng $5327156605$)*. Biết rằng tỉ lệ về khối lượng giữa các chất như sau: tỉ lệ giữa chất thứ nhất với chất thứ hai là $2 : 3$, tỉ lệ giữa chất thứ hai với chất thứ ba là $4 : 5$, tỉ lệ giữa chất thứ ba với chất thứ tư là $7 : 6$, tỉ lệ giữa chất thứ tư với chất thứ năm là $11 : 7$. Hãy tìm và cho biết mỗi chất có trong hỗn hợp này nặng bao nhiêu gam?

**Lời giải.** Gọi tên các chất từ thứ nhất đến thứ năm trong hợp chất đó tương ứng là $x, y, z, t, u$ ($x, y, z, t, u > 0$).

Ta có $x + y + z + t + u = 5327156605$, và

$$\frac{x}{y} = \frac{2}{3}, \quad \frac{y}{z} = \frac{4}{5}, \quad \frac{z}{t} = \frac{7}{6}, \quad \frac{t}{u} = \frac{11}{7}.$$

Từ đó ta suy ra:

$$\begin{cases} \dfrac{x}{2} = \dfrac{y}{3}, \; \dfrac{y}{4} = \dfrac{z}{5} \\ \dfrac{z}{7} = \dfrac{t}{6}, \; \dfrac{t}{11} = \dfrac{u}{7} \end{cases} \Rightarrow \begin{cases} \dfrac{x}{8} = \dfrac{y}{12} = \dfrac{z}{15} \\ \dfrac{z}{77} = \dfrac{t}{66} = \dfrac{u}{42} \end{cases}$$

$$\Rightarrow \frac{x}{616} = \frac{y}{924} = \frac{z}{1155} = \frac{t}{990} = \frac{u}{630} = \frac{x + y + z + t + u}{616 + 924 + 1155 + 990 + 630} = \frac{5327156605}{4315} = 1234567.$$

Vậy $x = 760493272$, $y = 1140739908$, $z = 1425924885$, $t = 1222221330$, $u = 777777210$. $\square$

*Nhận xét.* Bài toán trên là bài toán khó, phải lập được dãy tỉ số bằng nhau. Trong quá trình tính toán cần sử dụng thêm máy tính thì kết quả sẽ nhanh hơn.

---

### Bài toán 4.3
Một nông trường dự định phân chia diện tích đất cho ba đội I, II, III tỉ lệ với $8 : 7 : 6$. Nhưng sau đó vì số người các đội thay đổi nên đã chia lại tỉ lệ với $7 : 6 : 5$. Như vậy có một đội làm nhiều hơn so với dự định là $8\text{ m}^2$ đất. Tính diện tích đất đã phân chia cho mỗi đội.

**Lời giải.** Gọi diện tích đất dự định chia cho đội I, II, III lần lượt là $x_1, y_1, z_1\text{ (m}^2)$.

Gọi diện tích đất đã chia cho đội I, II, III lần lượt là $x_2, y_2, z_2\text{ (m}^2)$.

Theo đề bài và áp dụng tính chất dãy tỉ số bằng nhau, ta có:

$$\frac{x_1}{8} = \frac{y_1}{7} = \frac{z_1}{6} = \frac{x_1 + y_1 + z_1}{8 + 7 + 6} = \frac{k}{21} \Rightarrow x_1 = \frac{8k}{21}, \; y_1 = \frac{k}{3}, \; z_1 = \frac{2k}{7};$$

$$\frac{x_2}{7} = \frac{y_2}{6} = \frac{z_2}{5} = \frac{x_2 + y_2 + z_2}{7 + 6 + 5} = \frac{k}{18} \Rightarrow x_2 = \frac{7k}{18}, \; y_2 = \frac{k}{3}, \; z_2 = \frac{5k}{18}.$$

Ta có $x_2 - x_1 = \dfrac{7k}{18} - \dfrac{8k}{21} = \dfrac{k}{126} > 0 \Rightarrow \dfrac{k}{126} = 8 \Rightarrow k = 1008$ *(trong bài in nhầm $k = 1024$ dẫn đến kết quả $3584/9, 1024/3, 2560/9$; với $k = 1008$ thì diện tích đất đã chia cho ba đội là $392\text{ m}^2, 336\text{ m}^2, 280\text{ m}^2$)*.

*Theo bản in gốc:* Vậy diện tích đất đã chia cho đội I, II, III lần lượt là:

$$\frac{3584}{9} = 398\frac{2}{9}\text{ (m}^2), \quad \frac{1024}{3} = 341\frac{1}{3}\text{ (m}^2), \quad \frac{2560}{9} = 284\frac{4}{9}\text{ (m}^2).$$

*Nhận xét.* Bài toán trên là bài toán thực tế khi chia tỉ lệ có sự thay đổi.

---

## Một số bài tập tương tự

1. Tìm các số $x, y, z$ thỏa mãn đồng thời các điều kiện sau:

$$\frac{x}{y} = \frac{y}{z}, \quad x + y + z = 2 \quad \text{và} \quad x = 4z.$$

2. Cho tỉ lệ thức $\dfrac{\overline{ab}}{\overline{bc}} = \dfrac{a}{c}$, chứng minh rằng:

$$\frac{\overline{a\underbrace{bbb\ldots b}_{n\text{ số } b}}}{\overline{\underbrace{bbb\ldots b}_{n\text{ số } b}c}} = \frac{a}{c} \quad (\text{với } n \text{ là số tự nhiên}).$$

3. Cho dãy tỉ số $\dfrac{a_1}{a_2} = \dfrac{a_2}{a_3} = \dfrac{a_3}{a_4} = \dots = \dfrac{a_{2015}}{a_{2016}}$. Chứng minh:

$$\frac{a_1}{a_{2016}} = \left(\frac{a_1 + 2a_2 + 3a_3 + \dots + 2015a_{2015}}{a_2 + 2a_3 + 3a_4 + \dots + 2015a_{2016}}\right)^{2015}.$$

4. Cho $\dfrac{x}{3y} = \dfrac{y}{2x - 5y} = \dfrac{6x - 15y}{x}$. Tìm giá trị $(x + y)$ khi $-4x^2 + 36y - 8$ đạt giá trị lớn nhất.

5. Cho tam giác $ABC$ với ba cạnh $a = BC$, $b = CA$, $c = AB$ thỏa mãn $a \ge b \ge c$. Gọi $h_a, h_b, h_c$ lần lượt là chiều cao xuất phát từ các đỉnh $A, B, C$ của tam giác $ABC$. Chứng minh rằng:

$$\frac{h_c - h_b}{h_a} + \frac{h_b - h_a}{h_c} + \frac{h_a - h_c}{h_b} \ge 0.$$

6. Cho tam giác $ABC$. Có góc ngoài của tam giác tại đỉnh $A, B, C$ tỉ lệ với $7 : 6 : 5$. Tính các góc trong của tam giác $ABC$.

7. Cho $\dfrac{a}{b} > \dfrac{x}{y} > \dfrac{c}{d}$ với $x, y, a, b, c, d \in \mathbb{Z}^+$. Nếu $ad - bc = 1$. Chứng minh: $x \ge a + c$; $y \ge b + d$.

8. Tìm giá trị $x, y, z$ để biểu thức $A = |7x - 5y| + |2z - 3x| + |xy + yz + zx - 2000| + 2016$ đạt giá trị nhỏ nhất.
