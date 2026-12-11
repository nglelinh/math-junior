---
layout: thtt_article
title: "Ứng dụng của hai bất đẳng thức"
slug: "03-ung-dung-cua-hai-bat-dang-thuc"
section: "Phương pháp giải toán"
author: "Trần Tuấn Anh (GV Khoa Toán - Tin học ĐHKHTN, ĐHQG TP. HCM)"
issue: 349
month: "07"
year: 2006
magazine_pages: "5–6, 10"
pages: "5–6, 10"
lang: vi
permalink: /thtt/349/03-ung-dung-cua-hai-bat-dang-thuc/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/349/photos/banner-ppgt.webp' | relative_url }}" alt="Chuyên mục Phương pháp giải toán">
</figure>

Bài viết trình bày ứng dụng của hai bất đẳng thức (BĐT) quen thuộc sau trong việc chứng minh nhiều bài toán bất đẳng thức chọn lọc:

- **(i)** $(1 + z)^\alpha \le 1 + \alpha z$ với $z > -1$ và $\alpha \in [0; 1]$. Đẳng thức xảy ra khi và chỉ khi $\alpha = 0$ hoặc $\alpha = 1$ (bất đẳng thức Bernoulli).
- **(ii)** $(1 + z)^\alpha \le 1 + z^\alpha$ với $z > 0$ và $\alpha \le 1$. Đẳng thức xảy ra khi và chỉ khi $\alpha = 1$.

**Chứng minh (ii).** Do $1 > \dfrac{1}{1+z} > 0$, $1 > \dfrac{z}{1+z} > 0$ và $\alpha \le 1$ nên:

$$\left(\frac{1}{1+z}\right)^\alpha \ge \frac{1}{1+z} \qquad \text{và} \qquad \left(\frac{z}{1+z}\right)^\alpha \ge \frac{z}{1+z}.$$

Cộng hai BĐT theo vế thu được $\left(\dfrac{1}{1+z}\right)^\alpha + \left(\dfrac{z}{1+z}\right)^\alpha \ge 1$, suy ra $1 + z^\alpha \ge (1 + z)^\alpha$. $\square$

**Nhận xét.**
1. Thay $z = \dfrac{x}{y}$ ($x, y > 0$) vào (ii) ta được $(x + y)^\alpha \le x^\alpha + y^\alpha$ với $\alpha \le 1$.
2. Bằng quy nạp (hoặc chứng minh tương tự), với $m \ge 2$ số thực dương $x_1, x_2, \dots, x_m$ và $\alpha \le 1$:

$$(x_1 + x_2 + \dots + x_m)^\alpha \le x_1^\alpha + x_2^\alpha + \dots + x_m^\alpha.$$

### Bài 1

*Cho $a \in [0; 1]$. Chứng minh rằng $1 + a \ge 2^a \ge 1 + a^2$.*

**Chứng minh.** Vì $a \in [0; 1]$, áp dụng BĐT (i) ta có:

$$2^a = (1 + 1)^a \le 1 + a \cdot 1 = 1 + a \qquad (1).$$

Vì $1 - a \in [0; 1]$, áp dụng $(1)$ cho $1 - a$:

$$2^{1-a} \le 1 + (1 - a) = 2 - a \Rightarrow 2^a \ge \frac{2}{2 - a} \qquad (2).$$

Mặt khác, BĐT $\dfrac{2}{2 - a} \ge 1 + a^2 \quad (3)$ tương đương với $a(a - 1)^2 \ge 0$ (luôn đúng). Kết hợp $(2)$ và $(3)$ suy ra $2^a \ge 1 + a^2$. $\square$

**Nhận xét.** Từ BĐT $2^a \ge 1 + a^2$ ($a \in [0; 1]$) giải được các bài toán sau:
1. Cho $a_1, a_2, \dots, a_m \ge 0$ ($m \ge 1$) thỏa mãn $a_1^2 + a_2^2 + \dots + a_m^2 = 1$. Chứng minh $2^{a_1} + 2^{a_2} + \dots + 2^{a_m} \ge m + 1$.
2. Cho các số thực $x_1, x_2, \dots, x_m$ ($m \ge 1$). Chứng minh
   $$2^{|\cos x_1|} + 2^{|\sin x_1 \cos x_2|} + \dots + 2^{|\sin x_1 \sin x_2 \cdots \sin x_{m-1} \cos x_m|} + 2^{|\sin x_1 \sin x_2 \cdots \sin x_{m-1} \sin x_m|} \ge m + 1.$$
   *Hướng dẫn:* Tổng bình phương các số mũ ở vế trái bằng $1$.

### Bài 2

*Cho $a, b \in (0; 1)$. Chứng minh rằng:*
1. *$a^a > \dfrac{1}{2}$;*
2. *$a^b + b^a > 1$.*

**Chứng minh.**
1. Do $a > \dfrac{a}{a + 1} > 0$ nên:

$$a^a > \left(\frac{a}{a + 1}\right)^a = \frac{1}{\left(1 + \dfrac{1}{a}\right)^a} \qquad (4).$$

Vì $a \in (0; 1)$, theo BĐT (i): $0 < \left(1 + \dfrac{1}{a}\right)^a \le 1 + a \cdot \dfrac{1}{a} = 2$. Kết hợp với $(4)$ suy ra $a^a > \dfrac{1}{2}$.

2. Do $a > \dfrac{a}{a + 1} > 0$ và $b > \dfrac{b}{b + 1} > 0$ nên:

$$a^b + b^a > \left(\frac{a}{a + 1}\right)^b + \left(\frac{b}{b + 1}\right)^a = \frac{1}{\left(1 + \dfrac{1}{a}\right)^b} + \frac{1}{\left(1 + \dfrac{1}{b}\right)^a} \qquad (5).$$

Theo BĐT (i) với $a, b \in (0; 1)$:

$$0 < \left(1 + \frac{1}{a}\right)^b \le 1 + b \cdot \frac{1}{a} = \frac{a + b}{a}, \qquad 0 < \left(1 + \frac{1}{b}\right)^a \le 1 + a \cdot \frac{1}{b} = \frac{a + b}{b}.$$

Thay vào $(5)$ thu được $a^b + b^a > \dfrac{a}{a + b} + \dfrac{b}{a + b} = 1$. $\square$

**Nhận xét.** Tổng quát: cho $a_1, a_2, \dots, a_m > 0$ ($m \ge 2$) có tổng bằng $S$. Chứng minh $(S - a_1)^{a_1} + (S - a_2)^{a_2} + \dots + (S - a_m)^{a_m} > m - 1$.
*Hướng dẫn:* Nếu tồn tại $a_k \ge 1$ thì với mọi $i \neq k$, $S - a_i > a_k \ge 1 \Rightarrow (S - a_i)^{a_i} > 1$, suy ra đpcm. Nếu mọi $a_i \in (0; 1)$ thì chứng minh tương tự câu 2.

### Bài 3

*Cho $a_1, a_2, \dots, a_m > 0$ ($m \ge 2$) và $\alpha \ge \beta > 0$. Chứng minh rằng*

$$\left(a_1^\alpha + a_2^\alpha + \dots + a_m^\alpha\right)^{\frac{1}{\alpha}} \le \left(a_1^\beta + a_2^\beta + \dots + a_m^\beta\right)^{\frac{1}{\beta}}.$$

**Chứng minh.** BĐT tương đương với $\left(a_1^\alpha + \dots + a_m^\alpha\right)^{\frac{\beta}{\alpha}} \le a_1^\beta + \dots + a_m^\beta$, hay $(x_1 + x_2 + \dots + x_m)^{\frac{\beta}{\alpha}} \le x_1^{\frac{\beta}{\alpha}} + \dots + x_m^{\frac{\beta}{\alpha}}$ với $x_i = a_i^\alpha > 0$. Vì $\dfrac{\beta}{\alpha} \le 1$, áp dụng BĐT (ii) cho $m$ số dương ta có ngay đpcm. $\square$

### Bài 4

*Cho $a, b, c > 0$ và số nguyên dương $n > 1$. Chứng minh rằng*

$$\sqrt[n]{\frac{a}{b + c}} + \sqrt[n]{\frac{b}{c + a}} + \sqrt[n]{\frac{c}{a + b}} > 2.$$

**Chứng minh.** Vì $0 < \dfrac{2}{n} \le 1$, áp dụng BĐT (ii) có $0 < (b + c)^{\frac{2}{n}} \le b^{\frac{2}{n}} + c^{\frac{2}{n}}$. Kết hợp với BĐT Cauchy cho hai số dương:

$$0 < \sqrt[n]{a(b + c)} \le \frac{a^{\frac{2}{n}} + (b + c)^{\frac{2}{n}}}{2} \le \frac{a^{\frac{2}{n}} + b^{\frac{2}{n}} + c^{\frac{2}{n}}}{2}.$$

Từ đó suy ra:

$$\sqrt[n]{\frac{a}{b + c}} = \frac{a^{\frac{2}{n}}}{\sqrt[n]{a(b + c)}} \ge \frac{2a^{\frac{2}{n}}}{a^{\frac{2}{n}} + b^{\frac{2}{n}} + c^{\frac{2}{n}}}.$$

Đẳng thức xảy ra khi và chỉ khi $n = 2$ và $a = b + c$. Thiết lập hai BĐT tương tự cho $b, c$ rồi cộng theo vế thu được:

$$\sqrt[n]{\frac{a}{b + c}} + \sqrt[n]{\frac{b}{c + a}} + \sqrt[n]{\frac{c}{a + b}} \ge \frac{2\left(a^{\frac{2}{n}} + b^{\frac{2}{n}} + c^{\frac{2}{n}}\right)}{a^{\frac{2}{n}} + b^{\frac{2}{n}} + c^{\frac{2}{n}}} = 2.$$

Dấu bằng xảy ra khi và chỉ khi $n = 2$ và $a = b + c, b = c + a, c = a + b$ (vô lí vì $a, b, c > 0$). Do đó BĐT ngặt được chứng minh. $\square$

**Nhận xét.** Cách chứng minh này mở rộng gọn gàng bài toán trường hợp $n = 3$ từng đăng trên THTT số 341 (11/2005) cho mọi $n > 1$, đồng thời dễ dàng tổng quát cho $m \ge 3$ số dương $a_1, \dots, a_m$ có tổng $S$:

$$\sqrt[n]{\frac{a_1}{S - a_1}} + \sqrt[n]{\frac{a_2}{S - a_2}} + \dots + \sqrt[n]{\frac{a_m}{S - a_m}} > 2.$$
