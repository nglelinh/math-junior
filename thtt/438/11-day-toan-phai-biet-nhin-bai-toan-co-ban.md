---
layout: thtt_article
title: "Dạy toán phải biết nhìn bài toán cơ bản"
slug: "11-day-toan-phai-biet-nhin-bai-toan-co-ban"
section: "Diễn đàn dạy học toán"
author: "Võ Hữu Hà (GV THPT Cẩm Xuyên, Hà Tĩnh)"
issue: 438
month: "12"
year: 2013
magazine_pages: "28–30"
pages: "28–30"
lang: vi
permalink: /thtt/438/11-day-toan-phai-biet-nhin-bai-toan-co-ban/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/438/photos/header-dien-dan.webp' | relative_url }}" alt="Diễn đàn dạy học toán">
</figure>

*LTS.* Có một cách giải quyết vấn đề rất quen thuộc trong dạy và học toán là biết xuất phát từ một bài toán cơ bản trong sách giáo khoa, khai thác, mở rộng rồi vận dụng để giải hàng loạt bài toán khó, kể cả các bài thi Olympic quốc gia và quốc tế. Bài viết dưới đây minh họa rõ nét hướng đi đó qua một thí dụ quen thuộc của sách giáo khoa Đại số 10 Nâng cao.

## I. Bài toán xuất phát

**Bài toán** *(Thí dụ 3, trang 105 SGK Đại số 10 Nâng cao).* Chứng minh rằng nếu $a, b, c$ là độ dài ba cạnh của một tam giác thì

$$(a + b - c)(b + c - a)(c + a - b) \le abc. \tag{I}$$

Thực ra bất đẳng thức $(I)$ vẫn đúng với mọi số thực không âm $a, b, c \ge 0$.

**Chứng minh.** Ta xét hai trường hợp:

- **Trường hợp 1:** Có ít nhất một trong ba thừa số $a + b - c$, $b + c - a$, $c + a - b$ mang dấu âm. Không mất tính tổng quát, giả sử $a + b - c < 0$. Khi đó $c > a + b \ge 0$, suy ra $b + c - a > 2b \ge 0$ và $c + a - b > 2a \ge 0$. Do đó vế trái của $(I)$ không dương, còn vế phải $abc \ge 0$, nên $(I)$ hiển nhiên đúng.
- **Trường hợp 2:** Cả ba thừa số đều không âm: $a + b - c \ge 0$, $b + c - a \ge 0$, $c + a - b \ge 0$. Ta có:

$$a^2 \ge a^2 - (b - c)^2 = (a - b + c)(a + b - c) \ge 0.$$

Tương tự:

$$b^2 \ge (b - c + a)(b + c - a) \ge 0, \qquad c^2 \ge (c - a + b)(c + a - b) \ge 0.$$

Nhân ba bất đẳng thức cùng chiều không âm nói trên theo vế, ta thu được

$$a^2b^2c^2 \ge \big[(a + b - c)(b + c - a)(c + a - b)\big]^2.$$

Khai căn bậc hai hai vế không âm, ta được điều phải chứng minh:

$$(a + b - c)(b + c - a)(c + a - b) \le abc.$$

**Dấu đẳng thức xảy ra** khi và chỉ khi:

- $a = b = c$; hoặc
- một số bằng $0$ và hai số còn lại bằng nhau (chẳng hạn $a = 0, b = c$ và các hoán vị); hoặc
- hai số bằng $0$ và số còn lại tùy ý không âm (chẳng hạn $a = b = 0$, $c \ge 0$ và các hoán vị). $\blacksquare$

## II. Một số kết quả suy ra trực tiếp từ bài toán

Khai triển vế trái của $(I)$ và biến đổi tương đương, ta nhận được ngay một loạt bất đẳng thức đối xứng rất hữu ích với mọi $a, b, c \ge 0$:

$$\begin{aligned}
a^2b + b^2c + c^2a + a^2c + b^2a + c^2b &\le a^3 + b^3 + c^3 + 3abc, \tag{I.1} \\
(a + b + c)(ab + bc + ca) &\le a^3 + b^3 + c^3 + 6abc, \tag{I.2} \\
4(a + b + c)(ab + bc + ca) &\le (a + b + c)^3 + 9abc, \tag{I.3} \\
4(a + b)(b + c)(c + a) &\le (a + b + c)^3 + 5abc, \tag{I.4} \\
2(a + b + c)(ab + bc + ca) &\le (a^2 + b^2 + c^2)(a + b + c) + 9abc. \tag{I.5}
\end{aligned}$$

*Ghi chú biến đổi:*
- Từ $(I)$, khai triển vế trái được $-(a^3 + b^3 + c^3) + (a^2b + b^2c + c^2a + a^2c + b^2a + c^2b) - 2abc \le abc$, chuyển vế ta có ngay $(I.1)$ (chính là bất đẳng thức Schur bậc 3).
- Cộng $3abc$ vào hai vế của $(I.1)$ được $(I.2)$.
- Nhắc lại hằng đẳng thức $(a + b + c)^3 = a^3 + b^3 + c^3 + 3(a + b + c)(ab + bc + ca) - 3abc$, thay $a^3 + b^3 + c^3$ vào $(I.2)$ ta thu được $(I.3)$.
- Dùng $(a + b)(b + c)(c + a) = (a + b + c)(ab + bc + ca) - abc$, trừ $4abc$ vào hai vế của $(I.3)$ ta được $(I.4)$.
- Thay $(a + b + c)^2 = a^2 + b^2 + c^2 + 2(ab + bc + ca)$ vào $(I.3)$ và rút gọn ta được $(I.5)$.

## III. Áp dụng giải một số bài toán chọn lọc

### Bài toán 1

*Cho $a, b, c \ge 0$ thỏa mãn $a^3 + b^3 + c^3 = 1$. Chứng minh rằng*

$$2\big(ab\sqrt{ab} + bc\sqrt{bc} + ca\sqrt{ca}\big) \le 1 + 3abc. \tag{1}$$

**Lời giải.** Theo bất đẳng thức Côsi (AM–GM) cho hai số không âm, ta có $\sqrt{ab} \le \dfrac{a + b}{2}$, suy ra $2ab\sqrt{ab} \le ab(a + b) = a^2b + ab^2$. Thiết lập hai bất đẳng thức tương tự rồi cộng lại và áp dụng $(I.1)$, ta được:

$$2\big(ab\sqrt{ab} + bc\sqrt{bc} + ca\sqrt{ca}\big) \le a^2b + ab^2 + b^2c + bc^2 + c^2a + ca^2 \le a^3 + b^3 + c^3 + 3abc = 1 + 3abc.$$

Đẳng thức xảy ra khi và chỉ khi $a = b = c = \dfrac{1}{\sqrt[3]{3}}$ (hoặc hai số bằng $0$, số còn lại bằng $1$). $\blacksquare$

### Bài toán 2

*Cho $a, b, c \ge 0$ thỏa mãn $abc = 1$. Chứng minh rằng*

$$2\big(ab\sqrt{ab} + bc\sqrt{bc} + ca\sqrt{ca}\big) \le 3 + a^3 + b^3 + c^3. \tag{2}$$

**Lời giải.** Tương tự Bài toán 1, sử dụng $2ab\sqrt{ab} \le a^2b + ab^2$ và $(I.1)$, ta có:

$$2\big(ab\sqrt{ab} + bc\sqrt{bc} + ca\sqrt{ca}\big) \le a^2b + ab^2 + b^2c + bc^2 + c^2a + ca^2 \le a^3 + b^3 + c^3 + 3abc = 3 + a^3 + b^3 + c^3.$$

Đẳng thức xảy ra khi $a = b = c = 1$. $\blacksquare$

### Bài toán 3 *(IMO 1984)*

*Cho $a, b, c \ge 0$ thỏa mãn $a + b + c = 1$. Chứng minh rằng*

$$0 \le ab + bc + ca - 2abc \le \frac{7}{27}. \tag{3}$$

**Lời giải.**
- *Vế trái:* Vì $a + b + c = 1$ và $a, b, c \ge 0$ nên
  $$ab + bc + ca - 2abc = (ab + bc + ca)(a + b + c) - 2abc = a^2b + ab^2 + b^2c + bc^2 + c^2a + ca^2 + abc \ge 0.$$
  Đẳng thức xảy ra khi $(a; b; c) = (0; 0; 1)$ và các hoán vị.
- *Vế phải:* Nhân hai vế với $4$ rồi áp dụng $(I.3)$ với $a + b + c = 1$, ta có:
  $$4(ab + bc + ca - 2abc) = 4(a + b + c)(ab + bc + ca) - 8abc \le (a + b + c)^3 + 9abc - 8abc = 1 + abc.$$
  Theo bất đẳng thức AM–GM cho ba số không âm, $abc \le \left(\dfrac{a + b + c}{3}\right)^3 = \dfrac{1}{27}$. Do đó
  $$4(ab + bc + ca - 2abc) \le 1 + \frac{1}{27} = \frac{28}{27} \implies ab + bc + ca - 2abc \le \frac{7}{27}.$$
  Đẳng thức xảy ra khi và chỉ khi $a = b = c = \dfrac{1}{3}$. $\blacksquare$

### Bài toán 4 *(IMO 2000)*

*Cho các số thực dương $x, y, z$ thỏa mãn $xyz = 1$. Chứng minh rằng*

$$\left(x - 1 + \frac{1}{y}\right)\left(y - 1 + \frac{1}{z}\right)\left(z - 1 + \frac{1}{x}\right) \le 1. \tag{4}$$

**Lời giải.** Vì $xyz = 1$ nên tồn tại các số dương $a, b, c$ sao cho $x = \dfrac{a}{b}$, $y = \dfrac{b}{c}$, $z = \dfrac{c}{a}$. Thay vào vế trái của $(4)$, bất đẳng thức trở thành:

$$\left(\frac{a}{b} - 1 + \frac{c}{b}\right)\left(\frac{b}{c} - 1 + \frac{a}{c}\right)\left(\frac{c}{a} - 1 + \frac{b}{a}\right) \le 1 \iff (a + c - b)(b + a - c)(c + b - a) \le abc.$$

Đây chính là bất đẳng thức $(I)$, luôn đúng với mọi $a, b, c > 0$. Đẳng thức xảy ra khi $x = y = z = 1$. $\blacksquare$

### Bài toán 5 *(Olympic Ba Lan 2005)*

*Cho $a, b, c > 0$ thỏa mãn $ab + bc + ca = 3$. Chứng minh rằng*

$$a^3 + b^3 + c^3 + 6abc \ge 9.$$

**Lời giải.** Áp dụng $(I.2)$, ta có:

$$a^3 + b^3 + c^3 + 6abc \ge (a + b + c)(ab + bc + ca) = 3(a + b + c).$$

Mặt khác $(a + b + c)^2 \ge 3(ab + bc + ca) = 9 \implies a + b + c \ge 3$. Vậy

$$a^3 + b^3 + c^3 + 6abc \ge 3 \cdot 3 = 9.$$

Đẳng thức xảy ra khi $a = b = c = 1$. $\blacksquare$

### Bài toán 6

*Cho $a, b, c \ge 0$ thỏa mãn $a + b + c = 1$ và $k$ là số thực cho trước. Tìm giá trị lớn nhất và giá trị nhỏ nhất của biểu thức*

$$F = ab + bc + ca - kabc.$$

**Lời giải.**

**a) Tìm giá trị nhỏ nhất của $F$.**

Từ bất đẳng thức $(a + b + c)(ab + bc + ca) \ge 9abc$ và $a + b + c = 1$, ta có $ab + bc + ca \ge 9abc$, suy ra

$$F = ab + bc + ca - kabc \ge (9 - k)abc.$$

- Nếu $k \le 9$: khi đó $(9 - k)abc \ge 0$, nên $F \ge 0$. Dấu bằng đạt được tại $(a; b; c) = (0; 0; 1)$ và các hoán vị. Vậy $\min F = 0$.
- Nếu $k > 9$: khi đó $9 - k < 0$. Vì $abc \le \left(\dfrac{a + b + c}{3}\right)^3 = \dfrac{1}{27}$ nên
  $$F \ge (9 - k)abc \ge \frac{9 - k}{27}.$$
  Dấu bằng xảy ra khi $a = b = c = \dfrac{1}{3}$. Vậy $\min F = \dfrac{9 - k}{27}$.

**b) Tìm giá trị lớn nhất của $F$.**

Áp dụng $(I.3)$ với $a + b + c = 1$, ta có $ab + bc + ca \le \dfrac{1 + 9abc}{4}$, suy ra:

$$F = ab + bc + ca - kabc \le \frac{1}{4} + \left(\frac{9}{4} - k\right)abc.$$

- Nếu $k \le \dfrac{9}{4}$: khi đó $\dfrac{9}{4} - k \ge 0$. Kết hợp với $abc \le \dfrac{1}{27}$, ta thu được
  $$F \le \frac{1}{4} + \left(\frac{9}{4} - k\right)\frac{1}{27} = \frac{1}{3} - \frac{k}{27}.$$
  Dấu bằng xảy ra khi $a = b = c = \dfrac{1}{3}$. Vậy $\max F = \dfrac{1}{3} - \dfrac{k}{27}$.
- Nếu $k > \dfrac{9}{4}$: khi đó $\dfrac{9}{4} - k < 0$, nên $\left(\dfrac{9}{4} - k\right)abc \le 0$, suy ra $F \le \dfrac{1}{4}$.
  Dấu bằng xảy ra tại $(a; b; c) = \left(\dfrac{1}{2}; \dfrac{1}{2}; 0\right)$ và các hoán vị. Vậy $\max F = \dfrac{1}{4}$. $\blacksquare$

### Bài toán 7

*Cho $a, b, c \ge 0$ thỏa mãn $a + b + c = 1$. Chứng minh rằng*

$$4(a^3 + b^3 + c^3) + 15abc \ge 1.$$

**Lời giải.** Ta dùng hằng đẳng thức $a^3 + b^3 + c^3 = (a + b + c)^3 - 3(a + b + c)(ab + bc + ca) + 3abc$. Với $a + b + c = 1$, vế trái trở thành:

$$4\big[1 - 3(ab + bc + ca) + 3abc\big] + 15abc = 4 - 12(ab + bc + ca) + 27abc.$$

Bất đẳng thức cần chứng minh tương đương với:

$$4 - 12(ab + bc + ca) + 27abc \ge 1 \iff 3 + 27abc \ge 12(ab + bc + ca) \iff 1 + 9abc \ge 4(ab + bc + ca).$$

Bất đẳng thức cuối đúng theo $(I.3)$ vì $a + b + c = 1$. Đẳng thức xảy ra khi $a = b = c = \dfrac{1}{3}$ hoặc $(a; b; c) = \left(\dfrac{1}{2}; \dfrac{1}{2}; 0\right)$ và các hoán vị. $\blacksquare$

## Bài tập tự luyện

1. Cho $a, b, c \ge 0$ thỏa mãn $a + b + c = 1$. Chứng minh rằng:
   - a) $4(a^3 + b^3 + c^3) + 24abc \ge 1$;
   - b) $7(ab + bc + ca) \le 2 + 9abc$;
   - c) $\dfrac{2}{9} \le a^3 + b^3 + c^3 + 3abc \le 1$.
2. Cho tam giác $ABC$ có độ dài ba cạnh $a, b, c$ và chu vi bằng $1$. Chứng minh rằng
   $$\frac{2}{9} \le a^3 + b^3 + c^3 + 3abc \le \frac{1}{4}.$$
3. Cho $a, b, c > 0$ thỏa mãn $abc = 1$. Chứng minh rằng
   $$a^3 + b^3 + c^3 + 6 \ge (a + b + c)^2.$$
