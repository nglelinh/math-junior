---
layout: thtt_article
title: "Kỹ thuật đổi biến để thiết lập BĐT mới từ các BĐT thường gặp"
slug: 05-ky-thuat-doi-bien-de-thiet-lap-bdt-moi-tu-cac-bdt-thuong-gap
section: "Diễn đàn dạy – học toán"
author: "Bùi Trung Hiếu (GV THPT Hưng Đạo, Tứ Kỳ, Hải Dương)"
issue: 493
month: "07"
year: 2018
magazine_pages: "10–12"
pages: [12, 13, 14]
lang: vi
permalink: /thtt/493/05-ky-thuat-doi-bien-de-thiet-lap-bdt-moi-tu-cac-bdt-thuong-gap/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/493/photos/header-dd-day-hoc.webp' | relative_url }}" alt="Chuyên mục Diễn đàn dạy học Toán">
</figure>

Trong quá trình học toán có thể bạn đã giải được rất nhiều bài toán liên quan đến BĐT và trong đó chắc hẳn cũng có những bài tập rất khó. Trong học tập, có khi nào bạn nghĩ mình sẽ tự đặt ra bài toán về BĐT để "đố" bạn bè chưa? Việc các bạn có thói quen lật đi lật lại vấn đề, suy nghĩ mở rộng đặt ra một bài toán mới sẽ giúp bạn thu được những điều quan trọng hơn lời giải rất nhiều. Điều đó giúp bạn thu nhận ra đâu là kỹ thuật chính để chứng minh BĐT, qua đó giải thích được *"vì sao giải được như vậy"*. Có rất nhiều cách để sáng tạo ra một BĐT mới từ BĐT đã cho trong đó có thể nói đơn giản nhất là sử dụng phương pháp đổi biến số. Bài viết này sẽ chia sẻ với các bạn 8 bài BĐT được sinh ra từ bài toán ban đầu: *"Cho $a, b, c > 0$, chứng minh rằng $(a + b)(b + c)(c + a) \ge 8abc$"* bằng phương pháp đổi biến.

**Bài toán 1.** *Cho $a, b, c > 0$, chứng minh rằng:*

$$(a + b)(b + c)(c + a) \ge 8abc. \qquad (1)$$

Bài toán này chúng ta có thể chứng minh một cách dễ dàng nhờ BĐT Cauchy như sau:

Do $a, b, c > 0$ áp dụng BĐT Cauchy cho 2 số không âm ta có:

$$\begin{cases} a + b \ge 2\sqrt{ab} \\ b + c \ge 2\sqrt{bc} \\ c + a \ge 2\sqrt{ac} \end{cases} \Leftrightarrow (a + b)(b + c)(c + a) \ge 8\sqrt{a^2b^2c^2} = 8abc.$$

Đẳng thức xảy ra khi và chỉ khi $a = b = c$. Từ bài toán này bây giờ ta sẽ tạo ra một số bài toán khác:

**Cách 1:** Từ giả thiết bài toán chia cả 2 vế của BĐT $(1)$ cho vế trái ta được BĐT:

$$1 \ge \frac{8abc}{(a + b)(b + c)(c + a)} = 8 \cdot \frac{a}{b + c} \cdot \frac{b}{c + a} \cdot \frac{c}{a + b}.$$

Để cho BĐT trở nên gọn gàng hơn ta đặt: $x = \dfrac{a}{b + c}$; $y = \dfrac{b}{c + a}$; $z = \dfrac{c}{a + b}$.

Khi đó: $x + 1 = \dfrac{a + b + c}{b + c}$; $y + 1 = \dfrac{a + b + c}{c + a}$; $z + 1 = \dfrac{a + b + c}{a + b}$.

Do đó ta có hệ thức liên hệ giữa $x, y, z$ như sau:

$$\frac{1}{x + 1} + \frac{1}{y + 1} + \frac{1}{z + 1} = 2.$$

Từ đây ta thu được bài toán:

**Bài toán 2.** *Cho $x, y, z > 0$ thỏa mãn điều kiện $\dfrac{1}{x + 1} + \dfrac{1}{y + 1} + \dfrac{1}{z + 1} = 2$. Chứng minh rằng $8xyz \le 1$.*

Từ bài toán này nếu lặp đi lặp lại nhiều lần ta sẽ có bài toán tổng quát như sau:

**Bài toán 3.** *Cho $x_1, x_2, \dots, x_n > 0$ thỏa mãn điều kiện $\dfrac{1}{x_1 + 1} + \dfrac{1}{x_2 + 1} + \dots + \dfrac{1}{x_n + 1} = n - 1$. Chứng minh rằng: $x_1 x_2 \dots x_n \le \dfrac{1}{(n - 1)^n}$.*

Thoạt nhìn, ta thấy đây không phải là một bài toán dễ nhưng nếu biết nguồn gốc xuất phát của nó thì việc chứng minh sẽ dễ dàng hơn.

**Cách 2:** Từ bài toán ban đầu ta đặt $\begin{cases} a = x + y \\ b = y + z \\ c = z + x \end{cases}$, khi đó $x, y, z > 0$ và

$$(x + y + z + y)(y + z + x + z)(z + x + y + x) \ge 8(x + y)(y + z)(z + x).$$

Để BĐT bớt cồng kềnh ta đặt $p = x + y + z$, thì BĐT trở thành:

$$(p + x)(p + y)(p + z) \ge 8(p - x)(p - y)(p - z) \qquad (*)$$

Mặt khác, từ bài toán 1 ta có:

$$(x + y)(y + z)(z + x) \ge 8xyz \Leftrightarrow (p - x)(p - y)(p - z) \ge 8xyz \qquad (2)$$

Từ $(*)$ và $(2)$ suy ra

$$(p + x)(p + y)(p + z) \ge 8^2 xyz \qquad (3)$$

Từ $(2)$ và $(3)$ ta có bài toán 4 như sau:

**Bài toán 4.** *Cho $x, y, z > 0$ thỏa mãn điều kiện $x + y + z = p$. Chứng minh rằng:*

$$(p^2 - x^2)(p^2 - y^2)(p^2 - z^2) \ge 8^3 x^2 y^2 z^2$$

*hay:* $\left(\dfrac{p^2}{x^2} - 1\right)\left(\dfrac{p^2}{y^2} - 1\right)\left(\dfrac{p^2}{z^2} - 1\right) \ge 8^3$.

Để rút bớt ẩn $p$ ta cho điều kiện $p \ge 1$ và thu được bài toán mới như sau:

**Bài toán 5.** *Cho $x, y, z > 0$ thỏa mãn điều kiện $x + y + z \ge 1$. Chứng minh rằng:*

$$\left(\frac{1}{x^2} - 1\right)\left(\frac{1}{y^2} - 1\right)\left(\frac{1}{z^2} - 1\right) \ge 8^3.$$

Bản thân bài toán 5 đã là một bài toán hay nhưng ta sẽ thấy nó hay hơn qua mối quan hệ với bài toán dưới đây:

**Bài toán 6 (IMO - 2001).** *Cho $a, b, c > 0$, chứng minh rằng:*

$$\frac{a}{\sqrt{a^2 + 8bc}} + \frac{b}{\sqrt{b^2 + 8ca}} + \frac{c}{\sqrt{c^2 + 8ab}} \ge 1.$$

Bài toán này có thể giải như sau:

Đặt $\begin{cases} x = \dfrac{a}{\sqrt{a^2 + 8bc}} \\[6pt] y = \dfrac{b}{\sqrt{b^2 + 8ca}} \\[6pt] z = \dfrac{c}{\sqrt{c^2 + 8ab}}, \end{cases}$ khi đó BĐT cần chứng minh trở thành: $x + y + z \ge 1$. Ta đi tìm mối liên hệ giữa $x, y, z$:

Ta thấy $\begin{cases} x^2 = \dfrac{a^2}{a^2 + 8bc} \Rightarrow \dfrac{1}{x^2} = 1 + \dfrac{8bc}{a^2} \\[6pt] y^2 = \dfrac{b^2}{b^2 + 8ca} \Rightarrow \dfrac{1}{y^2} = 1 + \dfrac{8ca}{b^2} \\[6pt] z^2 = \dfrac{c^2}{c^2 + 8ab} \Rightarrow \dfrac{1}{z^2} = 1 + \dfrac{8ab}{c^2} \end{cases}$

$$\Rightarrow \left(\frac{1}{x^2} - 1\right)\left(\frac{1}{y^2} - 1\right)\left(\frac{1}{z^2} - 1\right) = \frac{8bc}{a^2} \cdot \frac{8ca}{b^2} \cdot \frac{8ab}{c^2} = 8^3.$$

Như vậy, ta cần chứng minh bài toán:

**Bài toán 7.** *Cho $x, y, z > 0$ thỏa mãn điều kiện $\left(\dfrac{1}{x^2} - 1\right)\left(\dfrac{1}{y^2} - 1\right)\left(\dfrac{1}{z^2} - 1\right) \ge 8^3$. Chứng minh rằng: $x + y + z \ge 1$.*

Rõ ràng, đây chỉ là một phát biểu theo dạng "ngược" của bài toán 5. Nếu bây giờ ta thay $x, y, z$ bởi nghịch đảo của chúng thì bài toán trở thành:

**Bài toán 8.** *Cho $x, y, z > 0$ thỏa mãn điều kiện $(x^2 - 1)(y^2 - 1)(z^2 - 1) \ge 8^3$. Chứng minh rằng: $xy + yz + zx \ge xyz$.*

Trên đây là một số cách biến đổi để đưa ra BĐT mới từ một BĐT đơn giản ban đầu. Các bạn có thể suy nghĩ thêm về các bài tập sau:

## Bài tập rèn luyện

**1.** *Cho $a, b, c > 0$, chứng minh rằng:* $(a + b)\left(\dfrac{1}{a} + \dfrac{1}{b}\right) \ge 4$.

*Hướng dẫn.* Đây là một bài toán khá quen thuộc với nhiều bạn. Cách chứng minh đơn giản nhất cho bài toán này là sử dụng BĐT Cauchy cho 2 số không âm. Ta có: $a + b \ge 2\sqrt{ab}$ và $\dfrac{1}{a} + \dfrac{1}{b} \ge 2\sqrt{\dfrac{1}{a} \cdot \dfrac{1}{b}}$. Do đó: $(a + b)\left(\dfrac{1}{a} + \dfrac{1}{b}\right) \ge 4$. Đẳng thức xảy ra khi và chỉ khi $a = b$. Từ đây bạn đọc hãy nghĩ cách để đưa ra các bất đẳng thức sau:

a) Cho $a, b, c > 0$, chứng minh rằng:

$$\frac{1}{a + b} + \frac{1}{b + c} + \frac{1}{c + a} \ge \frac{2}{2a + b + c} + \frac{2}{a + 2b + c} + \frac{2}{a + b + 2c}.$$

b) Cho $a, b, c > 0$ thỏa mãn $a + b + c = 1$. Chứng minh rằng:

$$\frac{1}{1 - a} + \frac{1}{1 - b} + \frac{1}{1 - c} \ge \frac{2}{1 + a} + \frac{2}{1 + b} + \frac{2}{1 + c}.$$

c) Cho $a, b, c > 0$, chứng minh rằng:

$$\frac{1}{a + b + 2c} + \frac{1}{a + 2b + c} + \frac{1}{2a + b + c} \le \frac{1}{4}\left(\frac{1}{a} + \frac{1}{b} + \frac{1}{c}\right).$$

d) Cho $a, b, c > 0$ thỏa mãn $\dfrac{1}{a} + \dfrac{1}{b} + \dfrac{1}{c} = 4$. Chứng minh rằng:

$$\frac{1}{a + b + 2c} + \frac{1}{a + 2b + c} + \frac{1}{2a + b + c} \le 1.$$

e) Cho $a, b, c > 0$, chứng minh rằng:

$$\frac{1}{a + 3b + 2c} + \frac{1}{2a + b + 3c} + \frac{1}{3a + 2b + c} \le \frac{3}{16}\left(\frac{1}{a} + \frac{1}{b} + \frac{1}{c}\right).$$

f) Cho $a, b, c > 0$ thỏa mãn ĐK: $ab + bc + ca = abc$. Chứng minh rằng:

$$\frac{1}{a + 3b + 2c} + \frac{1}{2a + b + 3c} + \frac{1}{3a + 2b + c} \le \frac{3}{16}.$$

**2.** *Cho $a, b, c > 0$, chứng minh rằng:* $(a + b + c)\left(\dfrac{1}{a} + \dfrac{1}{b} + \dfrac{1}{c}\right) \ge 9$.

*Hướng dẫn.* Đây là một bài toán khá quen thuộc với nhiều bạn. Cách chứng minh đơn giản nhất cho bài toán này là sử dụng BĐT Cauchy cho 3 số không âm. Ta có: $a + b + c \ge 3\sqrt[3]{abc}$ và $\dfrac{1}{a} + \dfrac{1}{b} + \dfrac{1}{c} \ge 3\sqrt[3]{\dfrac{1}{a}\cdot\dfrac{1}{b}\cdot\dfrac{1}{c}}$. Do đó $(a + b + c)\left(\dfrac{1}{a} + \dfrac{1}{b} + \dfrac{1}{c}\right) \ge 3\sqrt[3]{abc}\cdot 3\sqrt[3]{\dfrac{1}{a}\cdot\dfrac{1}{b}\cdot\dfrac{1}{c}} = 9$. Đẳng thức xảy ra khi và chỉ khi $a = b = c$.

Từ đây bạn hãy nghĩ cách để đưa ra các BĐT sau:

a) Cho $a, b, c > 0$, chứng minh rằng: $\dfrac{a}{b + c} + \dfrac{b}{c + a} + \dfrac{c}{a + b} \ge \dfrac{3}{2}$.

b) Cho $a, b, c > 0$ thỏa mãn $abc \le \dfrac{1}{8}$. Chứng minh rằng: $a + b + c \ge \dfrac{3}{2}$.

c) Cho $a, b, c > 0$ thỏa mãn $\dfrac{1}{1 + a} + \dfrac{1}{1 + b} + \dfrac{1}{1 + c} = 2$. Chứng minh rằng: $a + b + c \ge \dfrac{3}{2}$.

**3.** *Cho $a, b, c > 0$. Chứng minh rằng:*

$$\frac{1}{a^3 + b^3 + abc} + \frac{1}{b^3 + c^3 + abc} + \frac{1}{c^3 + a^3 + abc} \le \frac{1}{abc}.$$

*Hướng dẫn.* Đây là một bài toán khá quen thuộc với nhiều bạn. Cách chứng minh đơn giản nhất cho bài toán này là sử dụng phương pháp đánh giá. Ta có: $a^3 + b^3 \ge ab(a + b) \Rightarrow a^3 + b^3 + abc \ge ab(a + b + c)$. Tương tự ta có: $a^3 + c^3 + abc \ge ac(a + b + c)$, $b^3 + c^3 + abc \ge bc(a + b + c)$. Do đó:

$$\frac{1}{a^3 + b^3 + abc} + \frac{1}{b^3 + c^3 + abc} + \frac{1}{c^3 + a^3 + abc} \le \left(\frac{1}{ab} + \frac{1}{bc} + \frac{1}{ca}\right)\frac{1}{a + b + c} \le \frac{a + b + c}{abc(a + b + c)} = \frac{1}{abc}.$$

Đẳng thức xảy ra khi và chỉ khi $a = b = c$.

Từ đây bạn đọc hãy nghĩ cách để đưa ra các bất đẳng thức sau:

a) Cho $x, y, z > 1$ thỏa mãn $(x + y - z - 1)(x - y + z - 1)(-x + y + z - 1) = 8$. Chứng minh rằng: $\dfrac{1}{x} + \dfrac{1}{y} + \dfrac{1}{z} \le 1$.

b) Cho $x, y, z > 1$ thỏa mãn $xy + yz + zx = xyz$. Chứng minh rằng: $(x + y - z - 1)(x - y + z - 1)(-x + y + z - 1) \le 8$.

Có lẽ qua vài ví dụ nhỏ ở trên, các bạn đã hình dung ra cách để "đưa ra một bài toán mới". Từ *bài toán 1* có vẻ đơn giản nhưng qua phương pháp đổi biến đã dẫn tới những bài toán không tầm thường chút nào. Đổi biến là một kỹ thuật tinh tế mà bài viết trên chỉ chia sẻ những ý tưởng đơn giản nhất, điều đó có nghĩa là sáng tạo là vô cùng phong phú và điều đó phụ thuộc chủ yếu vào chính các bạn!
