---
layout: thtt_article
title: "Về một tính chất thú vị của đa thức monic hệ số nguyên"
slug: "07-ve-mot-tinh-chat-thu-vi-cua-da-thuc-monic-he-so-nguyen"
section: "Phương pháp giải toán"
author: "Cao Minh Quang (GV THPT chuyên Nguyễn Bỉnh Khiêm, Vĩnh Long)"
issue: 530
month: 8
year: 2021
magazine_pages: "34–39"
pages: "34–39"
lang: vi
permalink: /thtt/530/07-ve-mot-tinh-chat-thu-vi-cua-da-thuc-monic-he-so-nguyen/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/530/photos/sec-phuong-phap-giai-toan.webp' | relative_url }}" alt="Biểu trưng mục Phương pháp giải toán">
</figure>

Đa thức hệ số nguyên (đa thức có tất cả các hệ số đều là số nguyên) là một đối tượng trung tâm của Đại số và Lí thuyết số. Trong đó, lớp đa thức **monic** (hệ số bậc cao nhất bằng $1$) có một tính chất cực kỳ hữu ích bắt nguồn từ Định lý nghiệm hữu tỉ.

## 1. Định lý nghiệm hữu tỉ

**Định lý.** *Cho đa thức $f(x) = a_n x^n + a_{n-1}x^{n-1} + \dots + a_1 x + a_0$ ($a_n \ne 0$) có tất cả các hệ số nguyên. Nếu $x = \frac{p}{q}$ với $(p, q) = 1$ là nghiệm hữu tỉ của $f$ thì $p \mid a_0$ và $q \mid a_n$.*

**Chứng minh.** Thay $x = \frac{p}{q}$ vào $f(x) = 0$ và nhân hai vế với $q^n$:
$$a_n p^n + a_{n-1} p^{n-1} q + \dots + a_1 p q^{n-1} + a_0 q^n = 0.$$
Từ đó $a_n p^n \vdots q$ và $a_0 q^n \vdots p$. Do $(p, q) = 1$ nên $q \mid a_n$ và $p \mid a_0$.

## 2. Một số hệ quả và nhận xét quan trọng

- **Hệ quả 1.** *Nếu đa thức monic hệ số nguyên $f(x)$ có nghiệm hữu tỉ thì nghiệm đó phải là số nguyên (vì $a_n = 1 \Rightarrow q = \pm 1$).*
- **Nhận xét 1.** *Với $n \in \mathbb{N}^*$ và $m > 1$ nguyên, nếu $\sqrt[m]{n}$ là số hữu tỉ thì $\sqrt[m]{n}$ là số nguyên (xét đa thức monic $x^m - n$).*
- **Hệ quả 2.** *Nếu $a, b \in \mathbb{Q}$ có $a+b, ab \in \mathbb{Z}$ thì $a, b \in \mathbb{Z}$ (xét $f(x) = x^2 - (a+b)x + ab$). Tương tự, nếu $a, b, c \in \mathbb{Q}$ có $a+b+c, ab+bc+ca, abc \in \mathbb{Z}$ thì $a, b, c \in \mathbb{Z}$.*
- **Hệ quả 3.** *Nếu phương trình bậc hai hệ số nguyên $ax^2 + bx + c = 0$ ($a \ne 0$) có nghiệm hữu tỉ thì biệt thức $\Delta = b^2 - 4ac$ là số chính phương (do $\sqrt{\Delta} = |2ax+b| \in \mathbb{Q}$ và $\Delta \in \mathbb{Z}$).*
- **Hệ quả 4.** *Nếu đa thức hệ số nguyên $f(x)$ có nghiệm hữu tỉ $x = \frac{p}{q}$ với $(p, q) = 1$ thì tồn tại đa thức hệ số nguyên $g(x)$ sao cho $f(x) = (qx - p)g(x)$.*
  *(Chứng minh bằng cách đặt $g(x) = \sum_{i=0}^{n-1} b_i x^i$, đồng nhất hệ số được $b_{n-1} = \frac{a_n}{q} \in \mathbb{Z}$ và chứng minh $p^{k+1} \mid (q^k a_0 + pq^{k-1}a_1 + \dots + p^k a_k)$ để suy ra mọi $b_i \in \mathbb{Z}$.)*

## 3. Một số bài toán minh họa

### Bài toán 1
Chứng minh rằng $x_0 = \sqrt[3]{2} + \sqrt[3]{4}$ là số vô tỉ.

**Lời giải.** Ta có $x_0^3 = 6 + 6x_0$, tức $x_0$ là nghiệm của đa thức monic $f(x) = x^3 - 6x - 6$. Nếu $x_0 \in \mathbb{Q}$ thì $x_0 \in \mathbb{Z}$ và $x_0 \mid 6$. Do $2 < x_0 < 4$ nên $x_0 = 3$, nhưng $f(3) = 3 \ne 0$ (vô lí). Vậy $x_0$ vô tỉ.

### Bài toán 2 (Australia, 2001)
Xác định tất cả các giá trị nguyên của $m$ để tất cả các nghiệm của $f(x) = 3x^3 - 3x^2 + m$ đều là số hữu tỉ.

**Lời giải.** Với $m = 0$, $f$ có các nghiệm $0, 1$ (thỏa mãn). Giả sử mọi nghiệm đều hữu tỉ, lấy một nghiệm $x = \frac{a}{b}$ ($(a,b)=1, b > 0$). Khi đó $3a^3 - 3a^2b + b^3m = 0 \Rightarrow b \mid 3$, tức $b \in \{1, 3\}$. Nếu $b = 3$ thì $a^3 - 3a^2 + 9m = 0 \Rightarrow 3 \mid a$ (mâu thuẫn). Vậy $b = 1$, $m = 3a^2(1-a)$ và $f(x) = 3(x-a)[x^2 + (a-1)x + a^2 - a]$. Tam thức bậc hai có nghiệm thực khi $\Delta = (1-a)(3a+1) \ge 0 \Leftrightarrow a \in \{0, 1\} \Rightarrow m = 0$.

### Bài toán 3
Có bao nhiêu cặp số nguyên dương $(a, b)$ sao cho $a^2 + b^2 < 2021$ và $a^2b \mid (b^3 - a^3)$?

**Lời giải.** Đặt $k = \frac{b^3-a^3}{a^2b} \in \mathbb{Z}$, suy ra $\left(\frac{a}{b}\right)^3 + k\left(\frac{a}{b}\right)^2 - 1 = 0$. Đa thức monic $x^3 + kx^2 - 1$ có nghiệm hữu tỉ dương $r = \frac{a}{b}$ nên $r \mid (-1) \Rightarrow r = 1 \Rightarrow a = b$. Từ $2a^2 < 2021 \Rightarrow 1 \le a \le 31$, có $31$ cặp $(a, b)$.

### Bài toán 4
Tìm tất cả các số hữu tỉ dương $x$ sao cho $x^2 + x + 6$ là số chính phương.

**Lời giải.** Đặt $x^2 + x + 6 = a^2$ ($a \in \mathbb{N}^*$). Đa thức monic $x^2 + x + 6 - a^2$ có nghiệm hữu tỉ $x$ nên $x \in \mathbb{Z}$. Biến đổi $(2a+2x+1)(2a-2x-1) = 23$, suy ra $2a-2x-1 = 1, 2a+2x+1 = 23 \Rightarrow a = 6, x = 5$.

### Bài toán 5
Cho $x \in \mathbb{R}$ thỏa mãn $x^2 - x$ là số nguyên khác $1$ và $x^3 - 2x$ là số nguyên. Chứng minh $x \in \mathbb{Z}$.

**Lời giải.** Đặt $x^2 - x = a \in \mathbb{Z} \setminus \{1\}$ và $x^3 - 2x = b \in \mathbb{Z}$. Ta có $b = x(x^2 - x - 1) + (x^2 - x) = x(a-1) + a \Rightarrow x = \frac{b-a}{a-1} \in \mathbb{Q}$. Vì $x$ là nghiệm hữu tỉ của đa thức monic $x^2 - x - a = 0$ nên $x \in \mathbb{Z}$.

### Bài toán 6 (George Stoica, Crux 4579 / Austria MO 2016)
Cho $a, b, c$ nguyên khác $0$ sao cho $\frac{ab}{c} + \frac{bc}{a} + \frac{ca}{b} \in \mathbb{Z}$. Chứng minh $\frac{ab}{c}, \frac{bc}{a}, \frac{ca}{b}$ đều nguyên.

**Lời giải.** Đa thức monic $f(x) = \left(x-\frac{ab}{c}\right)\left(x-\frac{bc}{a}\right)\left(x-\frac{ca}{b}\right) = x^3 - \left(\frac{ab}{c}+\frac{bc}{a}+\frac{ca}{b}\right)x^2 + (a^2+b^2+c^2)x - abc$ có tất cả các hệ số nguyên nên theo Hệ quả 2, cả ba nghiệm hữu tỉ của nó đều là số nguyên.

### Bài toán 7
Tìm tất cả các số nguyên dương $a, b, c$ sao cho $\frac{a}{b}+\frac{b}{c}+\frac{c}{a}$ và $\frac{b}{a}+\frac{c}{b}+\frac{a}{c}$ đều nguyên.

**Lời giải.** Xét đa thức monic hệ số nguyên $f(x) = \left(x-\frac{a}{b}\right)\left(x-\frac{b}{c}\right)\left(x-\frac{c}{a}\right) = x^3 - \left(\frac{a}{b}+\frac{b}{c}+\frac{c}{a}\right)x^2 + \left(\frac{b}{a}+\frac{c}{b}+\frac{a}{c}\right)x - 1$. Theo Hệ quả 2, $\frac{a}{b}, \frac{b}{c}, \frac{c}{a}$ đều là số nguyên dương có tích bằng $1$, suy ra $a = b = c$.

### Bài toán 8 (Việt Nam MO, 2007)
Cho $x, y$ là các số nguyên khác $-1$ sao cho $\frac{x^4-1}{y+1} + \frac{y^4-1}{x+1} \in \mathbb{Z}$. Chứng minh $x^4y^{44} - 1$ chia hết cho $x + 1$.

**Lời giải.** Đặt $a = \frac{x^4-1}{y+1}, b = \frac{y^4-1}{x+1} \in \mathbb{Q}$. Ta có $a + b \in \mathbb{Z}$ và $ab = (x-1)(x^2+1)(y-1)(y^2+1) \in \mathbb{Z}$. Theo Hệ quả 2 thì $a, b \in \mathbb{Z}$, suy ra $y^4 \equiv 1 \pmod{x+1} \Rightarrow y^{44} \equiv 1 \pmod{x+1}$. Kết hợp với $x^4 \equiv 1 \pmod{x+1}$ suy ra $x^4y^{44} \equiv 1 \pmod{x+1}$.

### Bài toán 9 (Balkan, 2006)
Tìm tất cả các bộ ba số hữu tỉ dương $(m, n, p)$ sao cho $m + \frac{1}{np}, n + \frac{1}{pm}, p + \frac{1}{mn}$ đều nguyên.

**Lời giải.** Đặt $a = mnp$. Khi đó $\frac{a+1}{np}, \frac{a+1}{pm}, \frac{a+1}{mn}$ nguyên nên tích $\frac{(a+1)^3}{a^2} = k \in \mathbb{Z}$, suy ra $a$ là nghiệm hữu tỉ dương của đa thức monic $g(x) = x^3 + (3-k)x^2 + 3x + 1$. Theo Hệ quả 1, $a = 1$. Khi đó $2m = \frac{2}{np}, 2n, 2p$ đều là số nguyên dương có tích bằng $8mnp = 8 = 1 \cdot 1 \cdot 8 = 1 \cdot 2 \cdot 4 = 2 \cdot 2 \cdot 2$. Suy ra các bộ ba là $(1, 1, 1), \left(2, \frac{1}{2}, 1\right), \left(4, \frac{1}{2}, \frac{1}{2}\right)$ và các hoán vị.

### Bài toán 10 (Kvant M1740)
Cho $a, b, c \in \mathbb{N}^*$ thỏa mãn $a^2 + b^2 + c^2 = (a-b)^2 + (b-c)^2 + (c-a)^2$. Chứng minh $ab, bc, ca$ và $ab+bc+ca$ đều là số chính phương.

**Lời giải.** Viết lại thành $a^2 - 2(b+c)a + (b-c)^2 = 0$. Xem đây là phương trình bậc hai ẩn $a$, có $\Delta = 16bc$. Do có nghiệm nguyên $a$, theo Hệ quả 3 thì $16bc$ là số chính phương, suy ra $bc = x^2$ ($x \in \mathbb{N}$). Tương tự $ab, ca$ chính phương. Hơn nữa $a = b + c \pm 2x \Rightarrow b+c = a \pm 2x$, nên $ab+bc+ca = x^2 + a(a \pm 2x) = (a \pm x)^2$ là số chính phương.

### Bài toán 11
Cho $f(x) = ax^2 + bx + c$ có các hệ số đều là số nguyên lẻ. Chứng minh $f$ không có nghiệm hữu tỉ.

**Lời giải.** Nếu $f$ có nghiệm hữu tỉ thì $\Delta = b^2 - 4ac$ là số chính phương lẻ nên $\Delta \equiv 1 \pmod{8}$. Tuy nhiên với $a, b, c$ lẻ, $b^2 \equiv 1 \pmod{8}$ và $4ac \equiv 4 \pmod{8}$ nên $\Delta \equiv 5 \pmod{8}$ (mâu thuẫn).

### Bài toán 12
Cho đa thức hệ số nguyên $f$ thỏa mãn $|f(a)| = |f(b)| = 1$ với hai số nguyên phân biệt $a, b$.
a) Chứng minh nếu $|a-b| > 2$ thì $f$ không có nghiệm hữu tỉ.
b) Chứng minh nếu $|a-b| = 2$ thì nghiệm hữu tỉ (nếu có) của $f$ là $\frac{a+b}{2}$.

**Lời giải.** Giả sử $x = \frac{p}{q}$ ($(p,q)=1$) là nghiệm hữu tỉ. Theo Hệ quả 4, $f(x) = (qx-p)g(x)$ với $g \in \mathbb{Z}[x]$. Từ $|f(a)| = |f(b)| = 1$ suy ra $|qa-p| = |qb-p| = 1$. Do đó $|q||a-b| = |(qa-p)-(qb-p)| \le 2$.
a) Vì $|q| \ge 1$ nên $|a-b| \le 2$; nếu $|a-b| > 2$ thì vô lí.
b) Khi $|a-b| = 2$ buộc $|q| = 1$ và $qa - p = p - qb \Rightarrow \frac{p}{q} = \frac{a+b}{2}$.

### Bài toán 13
Cho $f(x) = ax^3 + bx^2 + cx + d \in \mathbb{Z}[x]$ với $ad$ lẻ và $abc$ chẵn. Chứng minh $f$ có nghiệm vô tỉ.

**Lời giải.** Nếu cả $3$ nghiệm $x_i = \frac{p_i}{q_i}$ ($(p_i, q_i) = 1$) đều hữu tỉ thì $p_i \mid d$ và $q_i \mid a$. Do $ad$ lẻ nên mọi $p_i, q_i$ đều lẻ. Theo định lý Viète, $-\frac{b}{a} = \frac{p_1q_2q_3 + p_2q_1q_3 + p_3q_1q_2}{q_1q_2q_3}$ và $\frac{c}{a} = \frac{p_1p_2q_3 + p_2p_3q_1 + p_3p_1q_2}{q_1q_2q_3}$ đều có tử và mẫu lẻ, suy ra $a, b, c$ đều lẻ, mâu thuẫn $abc$ chẵn.

### Bài toán 14
Cho $n \ge 2$ nguyên dương. Chứng minh $f(x) = x^n + 2x^{n-1} + 3x^{n-2} + \dots + nx + n + 1$ không có nghiệm hữu tỉ.

**Lời giải.** Mọi nghiệm hữu tỉ của $f$ đều nguyên và khác $1$. Biến đổi $f(x) = \frac{x^{n+2} - (n+2)x + n + 1}{(x-1)^2}$, nên mọi nghiệm $r \ne 1$ của $f$ là nghiệm nguyên của $g(x) = x^{n+2} - (n+2)x + n + 1$. Dễ thấy $r \notin \{-1, 0\}$. Nếu $|r| \ge 2$ thì $2^{n+1}|r| \le |r|^{n+2} = |(n+2)r - (n+1)| < (2n+3)|r| \Rightarrow 2^{n+1} < 2n+3$, vô lí với mọi $n \ge 2$. Vậy $|r| < 2 \Rightarrow r \in \{-1, 0\}$ (vô lí).

### Bài toán 15 (Japan MO, 2009)
Cho $P(x) \in \mathbb{Z}[x]$ và $n \ne 0$ nguyên sao cho $P(n^2) = 0$. Chứng minh với mọi số hữu tỉ dương $a$, ta có $P(a^2) \ne 1$.

**Lời giải.** Viết $P(x) = (x - n^2)Q(x)$ với $Q \in \mathbb{Z}[x]$, $\deg P = d$. Nếu tồn tại $a = \frac{p}{q} > 0$ ($(p,q)=1$) sao cho $P(a^2) = 1$, nhân hai vế với $q^{2d}$ được $\left(q^{2d-2}Q\left(\frac{p^2}{q^2}\right)\right)(p^2 - q^2n^2) = q^{2d}$. Do $(p, q) = 1$ nên $(q^{2d}, p^2 - q^2n^2) = 1$, suy ra $(p-qn)(p+qn) = p^2 - q^2n^2 = \pm 1$, vô lí vì $p, q, |n| \ge 1$.

## 4. Bài tập tự luyện

1. Tìm các nghiệm hữu tỉ của đa thức $f(x) = 3x^4 + 5x^3 + x^2 + 5x - 2$.
2. Chứng minh rằng số $\alpha = \sqrt[3]{3 + \sqrt{3} + \sqrt[3]{3}}$ là số vô tỉ *(hoặc dạng căn lồng $\sqrt[3]{3+\sqrt{3+\sqrt{3}}}$)*.
3. Cho $f(x)$ là đa thức bậc chẵn và các hệ số đều là số nguyên lẻ. Chứng minh $f$ không có nghiệm hữu tỉ.
4. *(Ukraina MC, 2016)* Có tồn tại hay không số thực $x$ để $x + \sqrt{2}$ và $x^4 + \sqrt{2}$ đều hữu tỉ?
5. Cho $\overline{abc}$ là một số nguyên tố. Chứng minh đa thức $f(x) = ax^2 + bx + c$ không có nghiệm hữu tỉ.
6. Cho $x, y$ là các số nguyên khác $-1$ thỏa mãn $\frac{x^3+1}{y+1} + \frac{y^3+1}{x+1} \in \mathbb{Z}$. Chứng minh $x^{30} - 1$ chia hết cho $y + 1$.
7. *(Belarus, 2017)* Cho $k \ge 2$ nguyên. Giả sử $\overline{a_0a_1\dots a_n}$ là biểu diễn thập phân của $65^k$. Chứng minh đa thức $P(x) = a_0x^n + a_1x^{n-1} + \dots + a_{n-1}x + a_n$ không có nghiệm hữu tỉ.
