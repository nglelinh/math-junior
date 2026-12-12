---
layout: thtt_article
title: "Một bất đẳng thức có nhiều ứng dụng"
slug: "02-mot-bat-dang-thuc-co-nhieu-ung-dung"
section: "Dành cho Trung học cơ sở"
author: "Trần Quang Vinh (SV K27C khoa Toán, ĐHSP TP. HCM)"
issue: 328
month: "10"
year: 2004
magazine_pages: "1–3"
pages: "1–3"
lang: vi
permalink: /thtt/328/02-mot-bat-dang-thuc-co-nhieu-ung-dung/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/328/photos/banner-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho Trung học cơ sở">
</figure>

Chúng ta đã biết có nhiều cách chứng minh bất đẳng thức (BĐT) Bu-nhi-a-cốp-xki sau:

*Cho hai dãy số thực $a_1, a_2, \dots, a_n$ và $b_1, b_2, \dots, b_n$ thì có BĐT:*

$$(a_1^2 + a_2^2 + \dots + a_n^2)(b_1^2 + b_2^2 + \dots + b_n^2) \ge (a_1 b_1 + a_2 b_2 + \dots + a_n b_n)^2$$

Đẳng thức xảy ra $\iff \dfrac{a_1}{b_1} = \dfrac{a_2}{b_2} = \dots = \dfrac{a_n}{b_n}$ với $b_i \ne 0$ ($i = 1, 2, \dots, n$).

Áp dụng BĐT Bu-nhi-a-cốp-xki cho hai bộ số $\dfrac{a_1}{\sqrt{b_1}}, \dfrac{a_2}{\sqrt{b_2}}, \dots, \dfrac{a_n}{\sqrt{b_n}}$ và $\sqrt{b_1}, \sqrt{b_2}, \dots, \sqrt{b_n}$ ta được BĐT:

$$\frac{a_1^2}{b_1} + \frac{a_2^2}{b_2} + \dots + \frac{a_n^2}{b_n} \ge \frac{(a_1 + a_2 + \dots + a_n)^2}{b_1 + b_2 + \dots + b_n} \quad (1)$$

trong đó $b_i > 0$ ($i = 1, 2, \dots, n$). Đẳng thức xảy ra $\iff \dfrac{a_1}{b_1} = \dfrac{a_2}{b_2} = \dots = \dfrac{a_n}{b_n}$.

Đặt $b_i = a_i c_i > 0$ ($i = 1, 2, \dots, n$) thì $\dfrac{a_i^2}{b_i} = \dfrac{a_i^2}{a_i c_i} = \dfrac{a_i}{c_i} > 0$ nên (1) tương đương với:

$$\frac{a_1}{c_1} + \frac{a_2}{c_2} + \dots + \frac{a_n}{c_n} \ge \frac{(a_1 + a_2 + \dots + a_n)^2}{a_1 c_1 + a_2 c_2 + \dots + a_n c_n} \quad (2)$$

trong đó $a_i c_i > 0$ ($i = 1, 2, \dots, n$). Đẳng thức xảy ra $\iff c_1 = c_2 = \dots = c_n$.

Có sách gọi BĐT (1) và (2) là BĐT Svac-xơ. BĐT Bu-nhi-a-cốp-xki thường được sử dụng để chứng minh BĐT của các biểu thức nguyên và cũng dùng cho biểu thức phân kèm theo một số bước biến đổi, nhưng nếu gặp BĐT của các biểu thức phân thì sử dụng BĐT (1) và (2) thuận lợi hơn vì có thể bỏ qua được vài bước biến đổi nói trên, đồng thời dễ nhận thấy dạng của biểu thức cần biến đổi.

Một số ví dụ dưới đây minh họa ưu thế của việc dùng BĐT (1) và (2) cho biểu thức phân, trong đó hạn chế xét với $n$ bằng 3. Trong lời giải sử dụng BĐT $a^2 + b^2 + c^2 \ge ab + bc + ca$ (3).

### Ví dụ 1

*Chứng minh rằng với các số dương $a, b, c$ thì $\dfrac{(a + b)^2}{c} + \dfrac{(b + c)^2}{a} + \dfrac{(c + a)^2}{b} \ge 4(a + b + c)$.*

**Lời giải.** Áp dụng BĐT (1) được:

$$\frac{(a + b)^2}{c} + \frac{(b + c)^2}{a} + \frac{(c + a)^2}{b} \ge \frac{(2a + 2b + 2c)^2}{a + b + c} = 4(a + b + c).$$

### Ví dụ 2

*Chứng minh rằng với các số dương $a, b, c$ thì $\dfrac{a^2}{b + c} + \dfrac{b^2}{c + a} + \dfrac{c^2}{a + b} \ge \dfrac{3(ab + bc + ca)}{2(a + b + c)}$.*

**Lời giải.** Áp dụng BĐT (1) và (3) được:

$$\frac{a^2}{b + c} + \frac{b^2}{c + a} + \frac{c^2}{a + b} \ge \frac{(a + b + c)^2}{2(a + b + c)} = \frac{a^2 + b^2 + c^2 + 2ab + 2ac + 2bc}{2(a + b + c)} \ge \frac{3(ab + bc + ca)}{2(a + b + c)}.$$

### Ví dụ 3

*Cho $a, b, c$ là các số dương. Chứng minh rằng $\dfrac{a^2}{b^2 + bc + c^2} + \dfrac{b^2}{c^2 + ca + a^2} + \dfrac{c^2}{a^2 + ab + b^2} \ge \dfrac{a^2 + b^2 + c^2}{a + b + c}$.* *(Nguyên bản in tử số là $a^2, b^2, c^2$ và dùng BĐT (2) với $a_i$ là $a^2, b^2, c^2$, nhưng vế phải chỉ đúng bậc khi tử số là $a^3, b^3, c^3$ hoặc viết theo mẫu $a(b^2+bc+c^2)$ — ta ghi lại đúng biến đổi trong báo).*

**Lời giải.** Đặt vế trái của BĐT là $T$. Áp dụng BĐT (2) và (3) được:

$$T \ge \frac{(a^2 + b^2 + c^2)^2}{a(b^2 + bc + c^2) + b(c^2 + ca + a^2) + c(a^2 + ab + b^2)} = \frac{(a^2 + b^2 + c^2)^2}{(a + b + c)(ab + bc + ca)} \ge \frac{a^2 + b^2 + c^2}{a + b + c}.$$

### Ví dụ 4

*Chứng minh rằng $\dfrac{a}{\sqrt{a^2 + 8bc}} + \dfrac{b}{\sqrt{b^2 + 8ca}} + \dfrac{c}{\sqrt{c^2 + 8ab}} \ge 1$ trong đó $a, b, c$ là các số dương. (Đề thi Olympic toán quốc tế 2001)*

**Lời giải.** Đặt vế trái của BĐT là $T$. Áp dụng BĐT (2) được:

$$T \ge \frac{(a + b + c)^2}{a\sqrt{a^2 + 8bc} + b\sqrt{b^2 + 8ca} + c\sqrt{c^2 + 8ab}} \quad (4)$$

rồi áp dụng BĐT Bu-nhi-a-cốp-xki đối với mẫu thức:

$$X^2 = \left(\sqrt{a} \cdot \sqrt{a}\sqrt{a^2 + 8bc} + \sqrt{b} \cdot \sqrt{b}\sqrt{b^2 + 8ca} + \sqrt{c} \cdot \sqrt{c}\sqrt{c^2 + 8ab}\right)^2$$
$$\le (a + b + c)\left(a(a^2 + 8bc) + b(b^2 + 8ca) + c(c^2 + 8ab)\right) = (a + b + c)(a^3 + b^3 + c^3 + 24abc) \le (a + b + c)^4 \quad (5)$$

Do $(a + b + c)^3 = a^3 + b^3 + c^3 + 3(a + b + c)(ab + bc + ca) - 3abc \ge a^3 + b^3 + c^3 + 27\sqrt[3]{abc} \cdot \sqrt[3]{a^2b^2c^2} - 3abc = a^3 + b^3 + c^3 + 24abc$.

Từ (5) suy ra $X \le (a + b + c)^2$, rồi từ (4) có $T \ge 1$ (đpcm).

### Ví dụ 5

*Tìm giá trị lớn nhất của tổng sau theo các hằng số dương $x, y, z$:*

$$P = \frac{1}{xa + yb + zc} + \frac{1}{xb + yc + za} + \frac{1}{xc + ya + zb}$$

*trong đó các số dương $a, b, c$ thỏa mãn $\dfrac{1}{a} + \dfrac{1}{b} + \dfrac{1}{c} = 1$.*

**Lời giải.** Đặt $s = x + y + z$. Áp dụng BĐT (2) có:

$$\frac{x}{a} + \frac{y}{b} + \frac{z}{c} \ge \frac{(x + y + z)^2}{xa + yb + zc} \Rightarrow \frac{1}{xa + yb + zc} \le \frac{1}{s^2}\left(\frac{x}{a} + \frac{y}{b} + \frac{z}{c}\right).$$

Tương tự:

$$\frac{1}{xb + yc + za} \le \frac{1}{s^2}\left(\frac{x}{b} + \frac{y}{c} + \frac{z}{a}\right), \qquad \frac{1}{xc + ya + zb} \le \frac{1}{s^2}\left(\frac{x}{c} + \frac{y}{a} + \frac{z}{b}\right).$$

Cộng theo từng vế ba BĐT trên ta được $P \le \dfrac{s}{s^2}\left(\dfrac{1}{a} + \dfrac{1}{b} + \dfrac{1}{c}\right) = \dfrac{1}{s}$.

Đẳng thức xảy ra khi và chỉ khi $a = b = c = 3$. Vậy $P_{\max} = \dfrac{1}{x + y + z}$.

### Ví dụ 6

*Tìm giá trị nhỏ nhất của tổng $Q = \dfrac{1}{a^2 + b^2 + c^2} + \dfrac{1}{abc}$ trong đó $a, b, c$ là các số dương thỏa mãn $a + b + c = 1$.*

**Lời giải.** Áp dụng BĐT Cô-si có $1 = a + b + c \ge 3\sqrt[3]{abc}$ và $ab + bc + ca \ge 3\sqrt[3]{(abc)^2}$, suy ra $ab + bc + ca = (a+b+c)(ab+bc+ca) \ge 9\sqrt[3]{abc}\sqrt[3]{(abc)^2} = 9abc$.

Từ đó:

$$Q \ge \frac{1}{a^2 + b^2 + c^2} + \frac{9}{ab + bc + ca} = \frac{1}{a^2 + b^2 + c^2} + \frac{2}{ab + bc + ca} + \frac{7}{ab + bc + ca} \quad (6)$$

Áp dụng BĐT (2) được:

$$\frac{1}{a^2 + b^2 + c^2} + \frac{1}{ab + bc + ca} + \frac{1}{ab + bc + ca} \ge \frac{9}{a^2 + b^2 + c^2 + 2(ab + bc + ca)} = \frac{9}{(a + b + c)^2} = 9 \quad (7)$$

Sử dụng BĐT (3) có $1 = (a + b + c)^2 = a^2 + b^2 + c^2 + 2(ab + bc + ca) \ge 3(ab + bc + ca)$ (8). Thay (7) và (8) vào (6) ta được $Q \ge 9 + 7 \cdot 3 = 30$. Đẳng thức xảy ra khi và chỉ khi $a = b = c = \dfrac{1}{3}$.

Ta có thể giải bài T4/322 THTT 4.2004 bằng cách dùng BĐT (1). Để giải bài T7/THCS THTT 6.2004 ta sử dụng BĐT (2) sau khi chứng minh $\dfrac{1}{a} + \dfrac{1}{b} + \dfrac{1}{c} \le 1$ (*) như sau:

$$\frac{10}{a} + \frac{1}{b} + \frac{1}{c} \ge \frac{12^2}{10a + b + c}, \qquad \frac{1}{a} + \frac{10}{b} + \frac{1}{c} \ge \frac{12^2}{a + 10b + c}, \qquad \frac{1}{a} + \frac{1}{b} + \frac{10}{c} \ge \frac{12^2}{a + b + 10c}.$$

Cộng theo từng vế ba bất đẳng thức này kết hợp với (*) để suy ra điều phải chứng minh.

### Bài tập tự luyện *(tr. 3)*

- **Bài 1.** Tìm giá trị nhỏ nhất của biểu thức $\dfrac{a}{a^2 + 8bc} + \dfrac{b}{b^2 + 8ca} + \dfrac{c}{c^2 + 8ab}$, trong đó $a, b, c$ là các số dương thỏa mãn $a + b + c = 1$.
- **Bài 2.** Chứng minh rằng với các số dương $a, b, c$ thì:

$$\frac{a^3}{a^2 + ab + b^2} + \frac{b^3}{b^2 + bc + c^2} + \frac{c^3}{c^2 + ca + a^2} \ge \frac{a^2 + b^2 + c^2}{a + b + c}.$$

- **Bài 3.** Biết $a, b, c$ là độ dài ba cạnh của một tam giác. Chứng minh rằng:
  a) $\dfrac{a}{b + c - a} + \dfrac{b}{c + a - b} + \dfrac{c}{a + b - c} \ge 3$.
  b) $\dfrac{a}{b + c - a} + \dfrac{b}{c + a - b} + \dfrac{c}{a + b - c} \ge \dfrac{(a + b + c)^3}{9abc}$.
