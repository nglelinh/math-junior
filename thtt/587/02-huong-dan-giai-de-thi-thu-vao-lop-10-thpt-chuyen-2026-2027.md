---
layout: thtt_article
title: "Hướng dẫn giải đề thi thử vào lớp 10 THPT chuyên, năm học 2026 – 2027"
slug: "huong-dan-giai-de-thi-thu-vao-lop-10-thpt-chuyen-2026-2027"
section: "Chuẩn bị thi vào lớp 10 THPT"
author: "Hà Văn Nhân (GV Trường THCS Hoằng Xuân, Hoằng Hóa, Thanh Hóa)"
issue: 587
month: 5
year: 2026
magazine_pages: "4–6"
pages: "4–6"
lang: vi
permalink: /thtt/587/huong-dan-giai-de-thi-thu-vao-lop-10-thpt-chuyen-2026-2027/
---

**Câu 1.** a) *Giả sử $$a, b, c, x, y, z$$ là các số thực khác $$0$$ thỏa mãn $$\dfrac{a}{x} + \dfrac{b}{y} + \dfrac{c}{z} = 0$$ và $$\dfrac{x}{a} + \dfrac{y}{b} + \dfrac{z}{c} = 1$$. Chứng minh rằng $$\dfrac{x^2}{a^2} + \dfrac{y^2}{b^2} + \dfrac{z^2}{c^2} = 1$$.*

b) *Tìm tất cả các số thực $$x, y, z$$ thỏa mãn:*

$$x\sqrt{1 - y^2} + y\sqrt{2 - z^2} + z\sqrt{3 - x^2} = 3.$$

**Lời giải.** a) Ta có:

$$\begin{aligned}
\frac{x}{a} + \frac{y}{b} + \frac{z}{c} = 1 &\Leftrightarrow \left(\frac{x}{a} + \frac{y}{b} + \frac{z}{c}\right)^2 = 1 \\
&\Leftrightarrow \frac{x^2}{a^2} + \frac{y^2}{b^2} + \frac{z^2}{c^2} + 2\left(\frac{xy}{ab} + \frac{yz}{bc} + \frac{xz}{ac}\right) = 1 \\
&\Leftrightarrow \frac{x^2}{a^2} + \frac{y^2}{b^2} + \frac{z^2}{c^2} + 2\left(\frac{cxy + ayz + bxz}{abc}\right) = 1 \quad (*).
\end{aligned}$$

Ta có:

$$\frac{a}{x} + \frac{b}{y} + \frac{c}{z} = 0 \Leftrightarrow \frac{ayz + bxz + cxy}{xyz} = 0 \Leftrightarrow ayz + bxz + cxy = 0.$$

Thay vào $$(*)$$ ta có:

$$\frac{x^2}{a^2} + \frac{y^2}{b^2} + \frac{z^2}{c^2} = 1.$$

b) Điều kiện xác định: $$\vert x\vert \le \sqrt{3}$$; $$\vert y\vert \le 1$$; $$\vert z\vert \le \sqrt{2}$$.

Áp dụng bất đẳng thức $$AB \le \dfrac{A^2 + B^2}{2}$$ đúng với mọi $$A, B$$ ta có:

$$x\sqrt{1 - y^2} + y\sqrt{2 - z^2} + z\sqrt{3 - x^2} \le \frac{x^2 + 1 - y^2}{2} + \frac{y^2 + 2 - z^2}{2} + \frac{z^2 + 3 - x^2}{2} = 3.$$

Kết hợp với giả thiết ta có dấu "$$=$$" xảy ra khi:

$$\begin{cases}
x = \sqrt{1 - y^2} \\
y = \sqrt{2 - z^2} \\
z = \sqrt{3 - x^2} \\
x, y, z \ge 0
\end{cases}
\Leftrightarrow
\begin{cases}
x^2 + y^2 = 1 \\
y^2 + z^2 = 2 \\
z^2 + x^2 = 3 \\
x, y, z \ge 0
\end{cases}
\Leftrightarrow
\begin{cases}
x^2 = 1 \\
y^2 = 0 \\
z^2 = 2 \\
x, y, z \ge 0
\end{cases}
\Leftrightarrow
\begin{cases}
x = 1 \\
y = 0 \\
z = \sqrt{2}.
\end{cases}$$

**Câu 2.** *Chứng minh rằng với mỗi số nguyên $$n \ge 6$$ thì số $$a_n = 1 + \dfrac{2 \cdot 6 \cdot 10 \cdots (4n - 2)}{(n + 5)(n + 6) \cdots (2n)}$$ là một số chính phương.*

**Lời giải.** Ta có:

$$\begin{aligned}
a_n &= 1 + \frac{2^n [1 \cdot 3 \cdot 5 \cdots (2n - 1)] \cdot (n + 4)!}{(2n)!} \\
&= 1 + \frac{2^n \cdot (n + 4)!}{2 \cdot 4 \cdot 6 \cdots 2n} \\
&= 1 + \frac{2^n \cdot [1 \cdot 2 \cdot 3 \cdots n(n + 1)(n + 2)(n + 3)(n + 4)]}{2^n \cdot [1 \cdot 2 \cdot 3 \cdot 4 \cdots n]} \\
&= 1 + (n + 1)(n + 2)(n + 3)(n + 4)
\end{aligned}$$

$$\Rightarrow a_n = (n^2 + 5n + 5)^2.$$

Vì $$n$$ là số nguyên nên $$(n^2 + 5n + 5)^2$$ cũng là một số nguyên. Do đó, $$a_n$$ luôn là một số chính phương.

**Câu 3.** *Cho $$a, b, c$$ là các số thực dương thỏa mãn $$abc = 1$$. Chứng minh rằng:*

$$\frac{1}{ab + a + 2} + \frac{1}{bc + b + 2} + \frac{1}{ca + c + 2} \le \frac{3}{4}.$$

**Lời giải.** Đặt $$a = \dfrac{x}{y}$$, $$b = \dfrac{y}{z}$$, $$c = \dfrac{z}{x}$$ (với $$x, y, z > 0$$). Khi đó:

$$P = \frac{1}{ab + a + 2} + \frac{1}{bc + b + 2} + \frac{1}{ca + c + 2} = \frac{yz}{xy + xz + 2yz} + \frac{zx}{xy + yz + 2xz} + \frac{xy}{xz + yz + 2xy}.$$

Suy ra:

$$\begin{aligned}
3 - P &= 1 - \frac{yz}{xy + xz + 2yz} + 1 - \frac{zx}{xy + yz + 2xz} + 1 - \frac{xy}{xz + yz + 2xy} \\
&= (xy + yz + xz)\left(\frac{1}{xy + xz + 2yz} + \frac{1}{xy + yz + 2xz} + \frac{1}{xz + yz + 2xy}\right).
\end{aligned}$$

Áp dụng bất đẳng thức Cauchy cho 3 số dương $$A, B, C$$:

$$A + B + C \ge 3\sqrt[3]{ABC}; \qquad \frac{1}{A} + \frac{1}{B} + \frac{1}{C} \ge 3\sqrt[3]{\frac{1}{ABC}}.$$

Nhân theo vế hai bất đẳng thức trên, ta được:

$$(A + B + C)\left(\frac{1}{A} + \frac{1}{B} + \frac{1}{C}\right) \ge 9 \Rightarrow \frac{1}{A} + \frac{1}{B} + \frac{1}{C} \ge \frac{9}{A + B + C}.$$

Khi đó ta có:

$$3 - P \ge (xy + yz + xz) \cdot \frac{9}{4xy + 4yz + 4xz} = \frac{9}{4} \Leftrightarrow P \le 3 - \frac{9}{4} = \frac{3}{4}.$$

Kết hợp với giả thiết, dấu "$$=$$" xảy ra khi:

$$\begin{cases}
xy + yz + 2xz = xy + 2yz + xz = 2xy + yz + xz \\
xyz = 1
\end{cases}
\Leftrightarrow x = y = z = 1 \text{ hay } a = b = c = 1.$$

**Câu 4.** *Cho hình bình hành $$ABCD$$ có $$CB = CA$$. Gọi $$M$$ là điểm bất kỳ trên tia đối của tia $$BA$$. Đường tròn ngoại tiếp tam giác $$ACD$$ cắt $$MD$$ tại $$N$$ ($$N$$ khác $$D$$), đường tròn ngoại tiếp tam giác $$AMN$$ cắt $$MC$$ tại $$K$$ ($$K$$ khác $$M$$).*

a) *Chứng minh tứ giác $$ABKC$$ nội tiếp.*

b) *Gọi $$I$$ là giao điểm của đường thẳng $$AN$$ và đường thẳng $$BK$$. Chứng minh $$I$$ luôn thuộc một đường thẳng cố định khi $$M$$ thay đổi.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/587/figures/art02-fig01.svg' | relative_url }}" alt="Hình vẽ Câu 4 — Đề thi thử vào lớp 10 THPT chuyên 2026–2027">
</figure>

**Lời giải.** a) Ta có $$\widehat{ABC} = \widehat{BAC}$$ (tam giác $$ABC$$ cân tại $$C$$) và $$\widehat{BAC} = \widehat{ACD}$$ (so le trong), suy ra $$\widehat{ABC} = \widehat{ACD}$$.

Mặt khác, tứ giác $$ADCN$$ nội tiếp nên $$\widehat{ACD} = \widehat{AND}$$ (cùng chắn cung $$AD$$), suy ra $$\widehat{ABC} = \widehat{AND}$$.

Mà $$\widehat{ADN} = \widehat{MNI}$$ (đối đỉnh — chính xác là $$\widehat{AND} = \widehat{MNI}$$ đối đỉnh) $$\Rightarrow \widehat{ABC} = \widehat{MNI}$$ $$(1)$$.

Mặt khác ta có $$\widehat{AKC} + \widehat{AKM} = 180^\circ$$ (kề bù) và $$\widehat{MNI} + \widehat{ANM} = 180^\circ$$ (kề bù).

Do tứ giác $$AMKN$$ nội tiếp nên $$\widehat{AKM} = \widehat{ANM}$$ (cùng chắn $$\overparen{AM}$$), suy ra $$\widehat{AKC} = \widehat{MNI}$$ $$(2)$$.

Từ $$(1)$$ và $$(2)$$ suy ra $$\widehat{AKC} = \widehat{ABC}$$ (cùng chắn cung $$AC$$). Vậy tứ giác $$ABKC$$ nội tiếp.

b) Do $$I$$ là giao điểm của $$AN$$ và $$BK$$, ta sẽ chứng minh $$C, D, I$$ thẳng hàng.

Tứ giác $$ABKC$$ nội tiếp nên $$\widehat{BAC} = \widehat{IKC}$$ (cùng bù với $$\widehat{BKC}$$).

Tứ giác $$ADCN$$ nội tiếp nên $$\widehat{INC} = \widehat{ADC}$$ (cùng bù với $$\widehat{ANC}$$).

Mà $$\widehat{BAC} = \widehat{ADC}$$ (do $$ABCD$$ là hình bình hành có $$CA = CB$$) nên $$\widehat{IKC} = \widehat{INC}$$ (cùng chắn cung $$IC$$), suy ra tứ giác $$CNKI$$ nội tiếp.

Ta có:

$$\widehat{CIA} = \widehat{CIN} = \widehat{CKN} = 180^\circ - \widehat{MKN} = \widehat{MAN} = \widehat{MAI}.$$

Suy ra $$AM \parallel CI$$. Mà $$AM \parallel CD$$ nên $$C, D, I$$ thẳng hàng. Vậy $$I$$ thuộc đường thẳng $$CD$$ cố định khi $$M$$ thay đổi.

**Câu 5.** a) *Cho bảng ô vuông có kích thước $$4 \times 4$$ như hình bên. Mỗi ô trong bảng này được viết một số nguyên dương sao cho $$16$$ số trên bảng đôi một khác nhau. Trong mỗi hàng, mỗi cột luôn tồn tại một số bằng tổng ba số còn lại trong hàng, trong cột đó. Gọi $$M$$ là số lớn nhất trong $$16$$ số trên bảng. Tìm giá trị nhỏ nhất của $$M$$.*

b) *Có bao nhiêu tập con $$A$$ của tập hợp $$\{1; 2; 3; 4; \dots; 2014\}$$ thỏa mãn điều kiện $$A$$ có ít nhất $$2$$ phần tử và nếu $$x \in A$$, $$y \in A$$, $$x > y$$ thì $$\dfrac{y^2}{x - y} \in A$$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/587/figures/art02-fig02.svg' | relative_url }}" alt="Bảng ô vuông 4x4 — Câu 5a">
</figure>

**Lời giải.** a) Gọi $$a_1, a_2, a_3, a_4$$ là các số lớn nhất trong các cột $$1, 2, 3, 4$$ và gọi $$b_1, b_2, \dots, b_{12}$$ là các số trong các ô còn lại. Khi đó:

$$a_1 + a_2 + a_3 + a_4 = b_1 + b_2 + \dots + b_{12}.$$

Do các số trong $$16$$ ô vuông đôi một khác nhau nên:

$$b_1 + b_2 + \dots + b_{12} \ge 1 + 2 + \dots + 12 = 78$$

và

$$a_1 + a_2 + a_3 + a_4 \le M + (M - 1) + (M - 2) + (M - 3) = 4M - 6.$$

Suy ra $$4M - 6 \ge 78 \Leftrightarrow M \ge 21$$.

Xây dựng một bảng ô vuông ứng với $$M = 21$$ (ta tìm được cấu hình thỏa mãn, do đó giá trị nhỏ nhất của $$M$$ là $$21$$).

b) Với mỗi tập $$A$$ là tập con của $$S = \{1; 2; 3; 4; \dots; 2014\}$$ thỏa mãn đề bài, gọi $$a$$ và $$b$$ lần lượt là phần tử nhỏ nhất và lớn nhất của $$A$$ ($$a, b \in S$$, $$a < b$$).

Ta chứng minh $$b \le 2a$$. Thật vậy, giả sử $$b > 2a$$. Theo giả thiết $$c = \dfrac{a^2}{b - a} \in A$$.

Mà $$b > 2a \Rightarrow b - a > a > 0 \Rightarrow c = \dfrac{a^2}{b - a} < \dfrac{a^2}{a} = a$$, mâu thuẫn với $$a$$ là phần tử nhỏ nhất của tập $$A$$. Vậy $$b \le 2a$$.

Gọi $$d$$ là phần tử lớn nhất của tập $$B = A \setminus \{b\}$$. Ta chứng minh $$b \ge 2d$$.

Thật vậy, giả sử $$b < 2d$$, theo giả thiết thì:

$$d < b \Rightarrow e = \frac{d^2}{b - d} \in A; \quad \text{mà } b < 2d \Rightarrow 0 < b - d < d \Rightarrow e > \frac{d^2}{d} = d.$$

Suy ra $$e \in A$$ nhưng $$e \notin B$$ nên $$e = b$$, suy ra:

$$\frac{d^2}{b - d} = b \Rightarrow d^2 = b^2 - bd \Rightarrow 5d^2 = 4b^2 - 4bd + d^2 = (2b - d)^2$$

(mâu thuẫn vì vế phải là số chính phương, vế trái không là số chính phương).

Vậy $$b \ge 2d \Rightarrow 2d \le b \le 2a \Rightarrow d \le a$$.

Khi $$a \le d$$ ($$a$$ và $$d$$ lần lượt là phần tử nhỏ nhất và lớn nhất của tập con $$B$$) nên $$a = d$$, hay $$b = 2a$$.

Vậy $$A = \{a; 2a\}$$. Kiểm tra lại ta thấy $$A$$ thỏa mãn đề bài. Vì $$a \in S$$ và $$2a \in S$$ nên $$2 \le 2a \le 2014$$ hay $$1 \le a \le 1007$$.

Vậy số tập con $$A$$ thỏa mãn đề bài là $$1007$$ tập con.
