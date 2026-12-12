---
layout: thtt_article
title: "Đa thức không đổi dấu trên một miền"
slug: 09-da-thuc-khong-doi-dau-tren-mot-mien
section: "Phương pháp giải toán"
author: "Cao Minh Quang (GV THPT chuyên Nguyễn Bỉnh Khiêm, Vĩnh Long)"
issue: 498
month: "12"
year: 2018
magazine_pages: "29–35"
pages: [31, 32, 33, 34, 35, 36, 37]
lang: vi
permalink: /thtt/498/09-da-thuc-khong-doi-dau-tren-mot-mien/
---

<figure class="thtt-fig">
<img src="{{ '/public/thtt/498/photos/header-phuong-phap-giai-toan.webp' | relative_url }}" alt="Mục Phương pháp giải toán">
</figure>

Một trong những bất đẳng thức phổ biến nhất trong toán học là bình phương của một số thực thì luôn không âm, cụ thể $x^2 \ge 0$ với mọi số thực $x$, điều này là quá hiển nhiên, và có thể xem đây là đa thức không đổi dấu đơn giản nhất. Ngoài tính chất này, ta còn lưu ý thêm tính chất nhỏ như sau: *Xét đa thức $f(x) = (x - a)(x - b)$. Khi đó, $f(x) \le 0$ với mọi $x \in [a, b]$ và $f(x) \ge 0$ với mọi $x \in \mathbb{R} \setminus (a, b)$.* Với các tính chất cơ bản này, đôi khi, ở một phương diện nào đó, nó là một công cụ tuyệt vời giúp ta giải được một số bài toán hay. Các thí dụ dưới đây sẽ minh chứng cho nhận xét này.

## Bài toán 1

*Cho các số thực $a, b, c, d$ thỏa mãn điều kiện $a + 2b + 3c + 4d \ge 30$. Chứng minh rằng:*

$$a^2 + b^2 + c^2 + d^2 \ge 30.$$

**Lời giải.** Với mọi số thực $a, b, c, d$ ta luôn có

$$(a - 1)^2 + (b - 2)^2 + (c - 3)^2 + (d - 4)^2 \ge 0.$$

Do đó: $a^2 + b^2 + c^2 + d^2 \ge 2(a + 2b + 3c + 4d) - 30 \ge 2\cdot 30 - 30 = 30$. Ta được điều phải chứng minh.

*Bình luận.* Ta thấy $(a-1)^2, (b-2)^2, (c-3)^2, (d-4)^2$ là các đa thức không đổi dấu (luôn không âm) với mọi số thực $a, b, c, d$.

## Bài toán 2 *(Đề thi tuyển sinh lớp 10, năm học 2009 – 2010, Tỉnh Hà Tĩnh)*

*Cho các số thực $x, y, z \in [-2; 5]$ thỏa mãn điều kiện $x + 2y + 3z \le 2$. Chứng minh rằng $x^2 + 2y^2 + 3z^2 \le 66$.*

**Lời giải.** Với mọi $a \in [-2; 5]$, ta có đánh giá $(a + 2)(a - 5) \le 0 \Leftrightarrow a^2 \le 3a + 10$. Do đó

$$x^2 + 2y^2 + 3z^2 \le 3(x + 2y + 3z) + 60 \le 66.$$

Đẳng thức xảy ra khi và chỉ khi $(x, y, z) = (-2, 5, -2)$.

## Bài toán 3

*Cho $a, b, c, d$ là các số thực thỏa điều kiện $a^2 + b^2 + c^2 + d^2 = 4$. Chứng minh rằng $a^3 + b^3 + c^3 + d^3 \le 8$.*

**Phân tích.** Ta cần đánh giá các đại lượng bậc 3 thông qua các đại lượng bậc 2, hơn nữa đẳng thức xảy ra khi có một số bằng $2$ và các số còn lại bằng $0$. Xét đa thức $x^3 + ax^2 + b$ có các nghiệm là $0$ và $2$, từ đó xác định $b = 0$ và $a = -2$. Ta chỉ còn phải đánh giá đa thức $x^3 - 2x^2 = x^2(x - 2) \le 0$ với mọi $x \in [0, 2]$.

**Lời giải.** Ta có $a^2 + b^2 + c^2 + d^2 = 4$ nên $a^2 \le 4$, suy ra $a \le 2$. Từ đánh giá này, ta có $a^2(a - 2) \le 0$ hay $a^3 \le 2a^2$. Do đó

$$a^3 + b^3 + c^3 + d^3 \le 2(a^2 + b^2 + c^2 + d^2) = 8.$$

## Bài toán 4

*Cho $a, b, c, d$ là các số thực không âm thỏa mãn các điều kiện $a + b + c + d = 4$ và $a^2 + b^2 + c^2 + d^2 = 7$. Chứng minh rằng $a^3 + b^3 + c^3 + d^3 \le 16$.*

**Phân tích.** Dự đoán đẳng thức xảy ra khi có ba số bằng $\dfrac{1}{2}$ và một số bằng $\dfrac{5}{2}$. Xét đa thức bậc 3 $f(x) = x^3 + ax^2 + bx + c$ có hai nghiệm $\dfrac{1}{2}$ và $\dfrac{5}{2}$, trong đó một nghiệm là nghiệm kép:
- Nếu $x = \dfrac{5}{2}$ là nghiệm kép thì $f(x) = \left(x - \dfrac{1}{2}\right)\left(x - \dfrac{5}{2}\right)^2$, tìm được $a = -\dfrac{11}{2}, b = \dfrac{35}{4}, c = -\dfrac{25}{8}$.
- Nếu $x = \dfrac{1}{2}$ là nghiệm kép thì $f(x) = \left(x - \dfrac{1}{2}\right)^2\left(x - \dfrac{5}{2}\right)$, tìm được $a = -\dfrac{7}{2}, b = \dfrac{11}{4}, c = -\dfrac{5}{8}$.

Kiểm tra trực tiếp ta chọn bộ giá trị thứ hai.

**Lời giải.** Sử dụng bất đẳng thức Schwarz, ta có

$$7 = a^2 + b^2 + c^2 + d^2 \ge a^2 + \dfrac{1}{3}(b + c + d)^2 = a^2 + \dfrac{(4 - a)^2}{3}$$

hay $-\dfrac{1}{2} \le a \le \dfrac{5}{2}$. Vì $a \ge 0$ nên $0 \le a \le \dfrac{5}{2}$. Từ đó ta có bất đẳng thức

$$\left(a - \dfrac{1}{2}\right)^2\left(a - \dfrac{5}{2}\right) \le 0 \quad \text{hay} \quad a^3 - \dfrac{7}{2}a^2 + \dfrac{11}{4}a - \dfrac{5}{8} \le 0.$$

Xây dựng các bất đẳng thức tương tự cho $b, c, d$ rồi cộng lại, ta thu được

$$\sum_{\text{cyc}} a^3 \le \dfrac{7}{2}\sum_{\text{cyc}} a^2 - \dfrac{11}{4}\sum_{\text{cyc}} a + 4\cdot\dfrac{5}{8} = 16.$$

## Bài toán 5 *(T3/266, TH&TT)*

*Cho $x, y, z$ là các số thực đều lớn hơn $-1$ và thỏa điều kiện $x^3 + y^3 + z^3 \ge x^2 + y^2 + z^2$. Chứng minh rằng $x^5 + y^5 + z^5 \ge x^2 + y^2 + z^2$.*

**Phân tích.** Xét đa thức $x^2(x + a)(x - 1)^2 = x^5 + (a - 2)x^4 + (1 - 2a)x^3 + ax^2$. Để hệ số của $x^4$ triệt tiêu ta chọn $a = 2$. Khi đó $x^5 - 3x^3 + 2x^2 = x^2(x + 2)(x - 1)^2 \ge 0$ với mọi $x > -1$.

**Lời giải.** Do $x^5 \ge 3x^3 - 2x^2$ với mọi $x > -1$, suy ra

$$x^5 + y^5 + z^5 \ge 3(x^3 + y^3 + z^3) - 2(x^2 + y^2 + z^2) = (x^3 + y^3 + z^3) + 2\left[(x^3 + y^3 + z^3) - (x^2 + y^2 + z^2)\right] \ge x^3 + y^3 + z^3 \ge x^2 + y^2 + z^2.$$

## Bài toán 6 *(Russia 2002)*

*Cho $x, y, z$ là các số thực dương thỏa điều kiện $x^2 + y^2 + z^2 = 3$. Chứng minh rằng $x + y + z \ge x^2y^2 + y^2z^2 + z^2x^2$.*

**Phân tích.** Nhận thấy

$$x^2y^2 + y^2z^2 + z^2x^2 = \dfrac{1}{2}\left[(x^2 + y^2 + z^2)^2 - (x^4 + y^4 + z^4)\right] = \dfrac{1}{2}\left[3(x^2 + y^2 + z^2) - (x^4 + y^4 + z^4)\right].$$

Bất đẳng thức cần chứng minh tương đương $x^4 + y^4 + z^4 + 2(x + y + z) \ge 3(x^2 + y^2 + z^2)$. Xét đa thức $(x + a)(x + b)(x - 1)^2 = x^4 + (a + b - 2)x^3 + (1 - 2a - 2b + ab)x^2 + (a + b - 2ab)x + ab$. Chọn $a + b - 2 = 0, ab = 0 \Rightarrow a = 2, b = 0$.

**Lời giải.** Xét đa thức $x(x + 2)(x - 1)^2 \ge 0$ với mọi $x > 0$. Suy ra $x^4 - 3x^2 + 2x \ge 0$ hay $x^4 + 2x \ge 3x^2$. Cộng theo các biến ta được $x^4 + y^4 + z^4 + 2(x + y + z) \ge 3(x^2 + y^2 + z^2)$, suy ra điều phải chứng minh.

## Bài toán 7 *(USAMO 2004)*

*Cho $a, b, c$ là các số thực dương. Chứng minh rằng*

$$(a^5 - a^2 + 3)(b^5 - b^2 + 3)(c^5 - c^2 + 3) \ge (a + b + c)^3.$$

**Lời giải.** Sử dụng bất đẳng thức Holder, ta có

$$(a + b + c)^3 = (a\cdot 1\cdot 1 + 1\cdot b\cdot 1 + 1\cdot 1\cdot c)^3 \le (a^3 + 1^3 + 1^3)(1^3 + b^3 + 1^3)(1^3 + 1^3 + c^3) = (a^3 + 2)(b^3 + 2)(c^3 + 2).$$

Ta chỉ cần chứng minh $x^5 - x^2 + 3 \ge x^3 + 2$ với mọi $x > 0$. Xét $(x^3 + mx^2 + nx + p)(x - 1)^2 = x^5 + (m - 2)x^4 + (1 - 2m + n)x^3 + (m - 2n + p)x^2 + (n - 2p)x + p$. Cho hệ số của $x^4, x$ triệt tiêu và $p = 1$, ta được $m = 2, n = 2, p = 1$. Khi đó

$$(x^3 + 2x^2 + 2x + 1)(x - 1)^2 = (x^3 - 1)(x^2 - 1) \ge 0$$

với mọi $x > 0$, hay $x^5 - x^3 - x^2 + 1 \ge 0 \Leftrightarrow x^5 - x^2 + 3 \ge x^3 + 2$. Nhân ba bất đẳng thức theo $a, b, c$ ta được điều phải chứng minh.

## Bài toán 8

*Tìm cặp giá trị $(x, y)$ thỏa mãn*

$$x^4 + 2y^3 - x = -\dfrac{1}{4} + 3\sqrt{3} \quad \text{và} \quad y^4 + 2x^3 - y = -\dfrac{1}{4} - 3\sqrt{3}.$$

**Phân tích.** Cộng hai đẳng thức ta nhận được $\left(x^4 + 2x^3 - x + \dfrac{1}{4}\right) + \left(y^4 + 2y^3 - y + \dfrac{1}{4}\right) = 0$. Đồng nhất $Q(x) = x^4 + 2x^3 - x + \dfrac{1}{4}$ với $(x - a)^2(x - b)^2$, ta tìm được $a = \dfrac{-1 + \sqrt{3}}{2}$ và $b = \dfrac{-1 - \sqrt{3}}{2}$.

**Lời giải.** Xét đa thức

$$P(x) = \left(x - \dfrac{-1 + \sqrt{3}}{2}\right)^2 \left(x - \dfrac{-1 - \sqrt{3}}{2}\right)^2 \ge 0, \quad \forall x \in \mathbb{R}.$$

Suy ra

$$0 \le P(x) + P(y) = \left(x^4 + 2x^3 - x + \dfrac{1}{4}\right) + \left(y^4 + 2y^3 - y + \dfrac{1}{4}\right) = \left(x^4 + 2y^3 - x\right) + \left(y^4 + 2x^3 - y\right) + \dfrac{1}{2} = 0.$$

Dấu bằng xảy ra khi và chỉ khi $P(x) = P(y) = 0$, tức là $x, y \in \left\{\dfrac{-1 + \sqrt{3}}{2};\; \dfrac{-1 - \sqrt{3}}{2}\right\}$. Thử trực tiếp vào hệ ta nhận được nghiệm duy nhất $x = \dfrac{-1 - \sqrt{3}}{2},\; y = \dfrac{-1 + \sqrt{3}}{2}$.

## Bài toán 9

*Tìm các số thực $-2 \le a, b, c, d, e \le 2$ thỏa mãn đồng thời các điều kiện sau:*

$$a + b + c + d + e = 0; \qquad a^3 + b^3 + c^3 + d^3 + e^3 = 0; \qquad a^5 + b^5 + c^5 + d^5 + e^5 = 10.$$

**Phân tích.** Xét $P(x) = (x + m)(x^2 + nx + p)^2 = x^5 + (2n + m)x^4 + (2p + n^2 + 2mn)x^3 + (2np + 2mp + mn^2)x^2 + (p^2 + 2mnp)x + mp^2$, với $m = \pm 2$, $2n + m = 0$, $2np + 2mp + mn^2 = 0$.
- Nếu $m = 2 \Rightarrow n = p = -1 \Rightarrow P(x) = (x + 2)(x^2 - x - 1)^2 = x^5 - 5x^3 + 5x + 2 \ge 0$ với $x \ge -2$, cho $\sum P(a) = 20$ (không có giá trị tìm nghiệm).
- Nếu $m = -2 \Rightarrow n = 1, p = -1 \Rightarrow P(x) = (x - 2)(x^2 + x - 1)^2 = x^5 - 5x^3 + 5x - 2$.

**Lời giải.** Xét đa thức $P(x) = (x - 2)(x^2 + x - 1)^2 = x^5 - 5x^3 + 5x - 2$. Với $x \le 2$, ta có $P(x) \le 0$. Cho $x$ lần lượt nhận các giá trị $a, b, c, d, e$ ta có

$$0 \ge \sum_{\text{cyc}} P(a) = \sum_{\text{cyc}} a^5 - 5\sum_{\text{cyc}} a^3 + 5\sum_{\text{cyc}} a - 2\cdot 5 = 10 - 10 = 0.$$

Đẳng thức xảy ra khi và chỉ khi $P(a) = P(b) = P(c) = P(d) = P(e) = 0$. Khi đó mỗi số thuộc $\left\{2;\; \dfrac{-1 + \sqrt{5}}{2};\; \dfrac{-1 - \sqrt{5}}{2}\right\}$. Kết hợp các điều kiện ban đầu, trong 5 số $a, b, c, d, e$ có 2 số bằng $\dfrac{-1 + \sqrt{5}}{2}$, 2 số bằng $\dfrac{-1 - \sqrt{5}}{2}$ và 1 số bằng $2$.

## Bài toán 10

*Tìm tất cả các số thực $x_1, x_2, \dots, x_8$ thuộc đoạn $[1, 3]$ sao cho tổng của chúng là $10$ và tổng các bình phương của chúng là $16$.*

**Lời giải.** Xét đa thức $Q(x) = (x - 1)(x - 3) = x^2 - 4x + 3 \le 0$ với mọi $x \in [1, 3]$. Ta có

$$0 \ge \sum_{i=1}^8 Q(x_i) = \sum_{i=1}^8 x_i^2 - 4\sum_{i=1}^8 x_i + 24 = 16 - 4\cdot 10 + 24 = 0.$$

Suy ra $Q(x_i) = 0$ hay $x_i \in \{1, 3\}$ với mọi $i = 1, \dots, 8$. Do tổng bằng $10$, phải có một số bằng $3$ và bảy số còn lại đều bằng $1$.

## Bài toán 11

*Cho $n$ số thực $x_1, x_2, \dots, x_n \ge -1$ và $\sum\limits_{i=1}^n x_i^3 = 0$. Chứng minh rằng $\sum\limits_{i=1}^n x_i \le \dfrac{n}{3}$.*

**Phân tích.** Xét $P(x) = (x + 1)(x + a)^2 = x^3 + (2a + 1)x^2 + (a^2 + 2a)x + a^2$. Chọn $2a + 1 = 0 \Leftrightarrow a = -\dfrac{1}{2}$ để triệt tiêu hệ số của $x^2$.

**Lời giải.** Xét đa thức $P(x) = (x + 1)\left(x - \dfrac{1}{2}\right)^2 = x^3 - \dfrac{3}{4}x + \dfrac{1}{4}$. Vì $x_i \ge -1$ nên $P(x_i) \ge 0$ với mọi $i$. Do đó

$$\sum_{i=1}^n P(x_i) = \sum_{i=1}^n x_i^3 - \dfrac{3}{4}\sum_{i=1}^n x_i + \dfrac{1}{4}n = -\dfrac{3}{4}\sum_{i=1}^n x_i + \dfrac{1}{4}n \ge 0 \Leftrightarrow \sum_{i=1}^n x_i \le \dfrac{n}{3}.$$

## Bài toán 12

*Cho $n \in \mathbb{N}^*$ và $x_1, x_2, \dots, x_n \le 2$ là các số thực thỏa điều kiện $\sum\limits_{i=1}^n x_i = 0$. Chứng minh rằng $\sum\limits_{i=1}^n x_i^3 \le 2n$.*

**Lời giải.** Xét đa thức $P(x) = (x - 2)(x + 1)^2 = x^3 - 3x - 2$. Vì $x_i \le 2$ nên $P(x_i) \le 0$ với mọi $i = 1, \dots, n$. Do đó

$$\sum_{i=1}^n P(x_i) \le 0 \Leftrightarrow \sum_{i=1}^n x_i^3 - 3\sum_{i=1}^n x_i - 2n \le 0 \Leftrightarrow \sum_{i=1}^n x_i^3 \le 2n.$$

## Bài toán 13

*Cho 40 số nguyên dương có tổng bằng 58. Tìm giá trị lớn nhất và giá trị nhỏ nhất của tổng các bình phương của chúng.*

**Lời giải.** Xét $a_1, a_2, \dots, a_{40} \in \mathbb{N}^*$ thỏa $a_1 + \dots + a_{40} = 58$, đặt $P = \sum_{i=1}^{40} a_i^2$. Không mất tính tổng quát giả sử $a_1 = \max\{a_1, \dots, a_{40}\}$. Vì $a_i \ge 1$ nên $a_1 = 58 - (a_2 + \dots + a_{40}) \le 58 - 39 = 19$.

Do đó $1 \le a_i \le 19$ với mọi $i$, suy ra $(a_i - 1)(a_i - 19) \le 0 \Leftrightarrow a_i^2 \le 20a_i - 19$. Vậy

$$P = \sum_{i=1}^{40} a_i^2 \le 20\sum_{i=1}^{40} a_i - 40\cdot 19 = 400.$$

Giá trị lớn nhất của $P$ là $400$, đạt được khi có 1 số bằng $19$ và 39 số bằng $1$.

Để tìm giá trị nhỏ nhất: vì $a_1 + \dots + a_{40} = 58$ và $a_i \ge 1$ nên có ít nhất 22 số bằng $1$ (nếu chỉ có tối đa 21 số bằng $1$ thì tổng $\ge 21 + 2\cdot 19 = 59$, vô lý). Giả sử $a_1 = \dots = a_{22} = 1$ và $a_{23}, \dots, a_{40} \ge 2$. Khi đó

$$P = 22 + a_{23}^2 + \dots + a_{40}^2 \ge 22 + \dfrac{1}{18}(a_{23} + \dots + a_{40})^2 = 22 + \dfrac{1}{18}(58 - 22)^2 = 94.$$

Giá trị nhỏ nhất của $P$ là $94$, đạt được khi có 22 số bằng $1$ và 18 số bằng $2$.

## Bài toán 14

*Tìm tất cả các giá trị $n \in \mathbb{N}^*$ sao cho tồn tại số thực $x_1, x_2, \dots, x_n$ trong đoạn $[-4, 2]$ sao cho đồng thời các điều kiện sau được thỏa mãn:*
*(i) Tổng của chúng không bé hơn $n$;*
*(ii) Tổng bình phương của chúng không lớn hơn $4n$;*
*(iii) Tổng các bậc bốn của chúng không bé hơn $34n$.*

**Lời giải.** Xét đa thức $P(x) = (x + 4)(x - 2)(x - 1)^2 = x^4 - 11x^2 + 18x - 8$. Vì $-4 \le x \le 2$ nên $P(x) \le 0$. Thay $x$ bởi $x_1, \dots, x_n$ rồi cộng lại ta thu được

$$0 \ge \sum_{i=1}^n x_i^4 - 11\sum_{i=1}^n x_i^2 + 18\sum_{i=1}^n x_i - 8n \ge 34n - 11\cdot 4n + 18n - 8n = 0.$$

Đẳng thức xảy ra nên $P(x_i) = 0$ với mọi $i$, suy ra $x_i \in \{-4, 1, 2\}$. Gọi $a, b, c$ lần lượt là số lần xuất hiện của $-4, 1, 2$ ($a + b + c = n$). Dữ kiện đề bài trở thành:

$$\begin{cases} -4a + b + 2c \ge a + b + c \\ 16a + b + 4c \le 4(a + b + c) \\ 256a + b + 16c \ge 34(a + b + c) \end{cases} \Leftrightarrow \begin{cases} c \ge 5a \\ b \ge 4a \\ 33(4a - b) + 18(5a - c) \ge 0 \end{cases}$$

Từ hệ trên ta được $b = 4a$ và $c = 5a$. Vậy $n = 10a$ với $a \in \mathbb{N}^*$ (trong đó số $-4$ xuất hiện $a$ lần, số $1$ xuất hiện $4a$ lần và số $2$ xuất hiện $5a$ lần).

## Bài toán 15

*Xác định số tự nhiên lẻ nhỏ nhất ($n \ge 3$), sao cho tồn tại $n$ số hữu tỉ $x_1, x_2, \dots, x_n$ thỏa mãn các điều kiện:*
*(i) $\sum\limits_{i=1}^n x_i = 0,\; \sum\limits_{i=1}^n x_i^2 = 1$;*
*(ii) $x_i x_j \ge -\dfrac{1}{n}$ với mọi $i, j$ thỏa mãn $1 \le i, j \le n$.*

**Lời giải.** Gọi số lớn nhất và nhỏ nhất trong các số $x_i$ ($i = 1, \dots, n$) lần lượt là $\alpha, \beta$. Theo đề bài ta có $\alpha\beta \ge -\dfrac{1}{n}$. Xét đa thức $P(x) = (x - \alpha)(x - \beta) \le 0$ trên $[\beta, \alpha]$. Do đó

$$0 \ge \sum_{i=1}^n P(x_i) = \sum_{i=1}^n x_i^2 - (\alpha + \beta)\sum_{i=1}^n x_i + n\alpha\beta = 1 + n\alpha\beta \ge 1 - n\cdot\dfrac{1}{n} = 0.$$

Suy ra $P(x_i) = 0$ với mọi $i$, tức là $x_i \in \{\alpha, \beta\}$. Gọi $k$ là số các số bằng $\alpha$ và $l$ là số các số bằng $\beta$ ($1 \le k, l \le n - 1;\; k + l = n$). Hệ điều kiện trở thành

$$\begin{cases} k\alpha + l\beta = 0 \\ k\alpha^2 + l\beta^2 = 1 \end{cases} \Rightarrow \begin{cases} \alpha^2 = \dfrac{l}{k(l + k)} \\ \beta^2 = \dfrac{k}{l(l + k)} \end{cases}$$

Ta tìm số tự nhiên lẻ $n = k + l$ nhỏ nhất sao cho $\alpha, \beta \in \mathbb{Q}$. Nếu $n$ là số nguyên tố thì $\dfrac{l}{kn}$ không thể là bình phương của một số hữu tỉ, do đó loại $3, 5, 7, 11, 13, 17, 19, 23$. Với $n \in \{9, 15, 21\}$ cũng không tồn tại $k, l$ thỏa mãn. Với $n = 25$ ta thu được $k = 9, l = 16$, khi đó $\alpha = \dfrac{4}{15};\; \beta = -\dfrac{3}{20}$. Vậy đáp án là $n = 25$.

## Bài tập

1. Cho các số thực $x, y, z \in [-1; 2]$ thỏa mãn điều kiện $x + y + z = 0$. Chứng minh rằng $x^2 + y^2 + z^2 \le 6$.
2. Cho $a, b, c, d$ là các số thực thỏa điều kiện $a^2 + b^2 + c^2 + d^2 = 9$. Chứng minh rằng $a^3 + b^3 + c^3 + d^3 \le 27$.
3. Cho $a, b, c, d$ là các số thực không âm thỏa điều kiện $a + b + c + d = a^3 + b^3 + c^3 + d^3 = 2$. Chứng minh rằng $a^2 + b^2 + c^2 + d^2 \ge \dfrac{7}{4}$.
4. *[HOMC 2014, Q15, Junior section]* Cho $a_1, a_2, \dots, a_9 \ge -1$ và $a_1^3 + a_2^3 + \dots + a_9^3 = 0$. Xác định giá trị lớn nhất của biểu thức $M = a_1 + a_2 + \dots + a_9$.
5. *[Hong Kong 1998]* Cho $a, b, c, d$ là các số thực dương thỏa điều kiện $a + b + c + d = 1$. Chứng minh rằng: $6(a^3 + b^3 + c^3 + d^3) \ge (a^2 + b^2 + c^2 + d^2) + \dfrac{1}{8}$.
6. *[Crux Problem 4325, Alessandro Ventullo]* Tìm cặp giá trị $(x, y)$ thỏa mãn

$$x^4 - 2y^3 - x^2 + 2y = -1 + 2\sqrt{5}, \qquad y^4 - 2x^3 - y^2 + 2x = -1 - 2\sqrt{5}.$$

7. Cho $n$ là số tự nhiên, $n \ge 2$. Xác định tất cả $n + 2$ số thực $x_1, x_2, \dots, x_{n+2} \ge 1$ thỏa điều kiện: (i) Tổng của chúng không lớn hơn $n^2 + 2$; (ii) Tổng các bình phương của chúng không nhỏ hơn $n^3 + 2$; (iii) Tổng các lập phương của chúng không lớn hơn $n^4 + 2$.
