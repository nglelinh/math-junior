---
layout: thtt_article
title: "Bất đẳng thức hoán vị và một vài áp dụng"
slug: "07-bat-dang-thuc-hoan-vi-va-mot-vai-ap-dung"
section: "Diễn đàn phương pháp giải toán"
author: "Trần Hữu Nam (Hà Nội)"
issue: 455
month: "05"
year: 2015
magazine_pages: "11–15"
pages: "11–15"
lang: vi
permalink: /thtt/455/07-bat-dang-thuc-hoan-vi-va-mot-vai-ap-dung/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/455/photos/header-diendan-ppgt.webp' | relative_url }}" alt="Diễn đàn phương pháp giải toán">
</figure>

Trong bài viết này ta xét một số áp dụng của bất đẳng thức hoán vị — một công cụ đơn giản nhưng mạnh mẽ giúp chứng minh nhiều bất đẳng thức đẹp.

Xét hai dãy các số thực $a_1, a_2, \ldots, a_n$ và $b_1, b_2, \ldots, b_n$. Với mọi hoán vị $(x_1, x_2, \ldots, x_n)$ của $(b_1, b_2, \ldots, b_n)$, ta có $n!$ tổng dạng

$$S = a_1 x_1 + a_2 x_2 + \dots + a_n x_n. \tag{*}$$

Câu hỏi đặt ra: *Trong các tổng dạng $(*)$, tổng nào lớn nhất và tổng nào nhỏ nhất?*

## 1. Khái niệm

Cho hai dãy số thực $a_1, \ldots, a_n$ và $b_1, \ldots, b_n$. Hai dãy gọi là **sắp cùng thứ tự** nếu cả hai cùng tăng ($a_1 \le \dots \le a_n$ và $b_1 \le \dots \le b_n$) hoặc cùng giảm ($a_1 \ge \dots \ge a_n$ và $b_1 \ge \dots \ge b_n$). Hai dãy gọi là **sắp ngược thứ tự** nếu một dãy tăng và một dãy giảm.

**Thí dụ.**
- a) $-2; 3; 5$ và $1; 2; 4$ sắp cùng thứ tự; $-2; 3; 5$ và $4; 2; 1$ sắp ngược thứ tự.
- b) Nếu $0 < a_1 \le \dots \le a_n$ thì $(a_1, \ldots, a_n)$ và $\left(\dfrac{1}{a_1}, \ldots, \dfrac{1}{a_n}\right)$ sắp ngược thứ tự, còn $(a_1, \ldots, a_n)$ và $\left(\dfrac{1}{a_{n-1}+a_n}, \ldots, \dfrac{1}{a_2+a_3}, \dfrac{1}{a_1+a_2}\right)$ sắp cùng thứ tự.
- c) Nếu $0 < a_1 \le \dots \le a_n$ và $m > 0$ thì $(a_1, \ldots, a_n)$ cùng thứ tự với $(a_1^m, \ldots, a_n^m)$ và ngược thứ tự với $\left(\dfrac{1}{a_1^m}, \ldots, \dfrac{1}{a_n^m}\right)$.
- d) Nếu $a_1 \le \dots \le a_n$ và $k$ là số lẻ thì $(a_1, \ldots, a_n)$ và $(a_1^k, \ldots, a_n^k)$ sắp cùng thứ tự.

## 2. Bất đẳng thức hoán vị

Cho $a_1, \ldots, a_n$ và $b_1, \ldots, b_n$ là hai dãy số thực và $(x_1, \ldots, x_n)$ là một hoán vị tùy ý của $(b_1, \ldots, b_n)$.

- Nếu hai dãy sắp cùng thứ tự thì:
  $$a_1 b_1 + a_2 b_2 + \dots + a_n b_n \ge a_1 x_1 + a_2 x_2 + \dots + a_n x_n. \tag{I}$$
- Nếu hai dãy sắp ngược thứ tự thì:
  $$a_1 b_1 + a_2 b_2 + \dots + a_n b_n \le a_1 x_1 + a_2 x_2 + \dots + a_n x_n. \tag{II}$$

Dấu "$=$" xảy ra $\Leftrightarrow a_1 = \dots = a_n$ hoặc $b_1 = \dots = b_n$ hoặc $(x_1, \ldots, x_n) = (b_1, \ldots, b_n)$.

*Chứng minh.* Xét hai dãy cùng tăng và giả sử $x_1 \ge x_2$. Đặt $S = a_1 x_1 + a_2 x_2 + \dots + a_n x_n$ và $S' = a_1 x_2 + a_2 x_1 + \dots + a_n x_n$ (đổi chỗ $x_1, x_2$). Ta có:

$$S' - S = (x_2 - x_1)(a_1 - a_2) \ge 0 \Rightarrow S' \ge S.$$

Lặp lại việc đổi chỗ mọi cặp $(x_i; x_j)$ có $i < j$ và $x_i \ge x_j$, tổng chỉ có thể tăng lên, đạt cực đại khi $(x_1, \ldots, x_n) = (b_1, \ldots, b_n)$. Trường hợp cùng giảm và (II) chứng minh tương tự.

**Hệ quả 1.** Với mọi số thực $a_1, \ldots, a_n$ và hoán vị $(x_1, \ldots, x_n)$ của nó:
$$a_1^2 + a_2^2 + \dots + a_n^2 \ge a_1 x_1 + a_2 x_2 + \dots + a_n x_n.$$

**Hệ quả 2.** Với mọi số thực dương $a_1, \ldots, a_n$ và hoán vị $(x_1, \ldots, x_n)$ của nó:
$$\frac{a_1}{x_1} + \frac{a_2}{x_2} + \dots + \frac{a_n}{x_n} \ge n.$$

*Nhận xét.* Với $n = 3$, Hệ quả 1 cho $a^2 + b^2 + c^2 \ge ab + bc + ca$. Hệ quả 2 từng là bài toán thi Kürschák (Hungary, 1935) và Moscow Olympiad (1940). Khi $f(a_1, \ldots, a_n)$ đối xứng, ta luôn có thể giả sử $a_1 \le \dots \le a_n$ hoặc $a_1 \ge \dots \ge a_n$.

## 3. Một số thí dụ

**Thí dụ 1.** Tìm giá trị nhỏ nhất của $A = \dfrac{\sin^3 x}{\cos x} + \dfrac{\cos^3 x}{\sin x}$ với $0 < x < \dfrac{\pi}{2}$.

*Lời giải.* Giả sử $0 < \sin x \le \cos x$. Hai dãy $\dfrac{1}{\sin x}, \dfrac{1}{\cos x}$ và $\sin^3 x, \cos^3 x$ sắp ngược thứ tự nên theo (II):

$$1 = \sin^2 x + \cos^2 x = \frac{\sin^3 x}{\sin x} + \frac{\cos^3 x}{\cos x} \le \frac{\cos^3 x}{\sin x} + \frac{\sin^3 x}{\cos x} = A.$$

Với $x = \dfrac{\pi}{4}$ thì $A = 1$. Vậy $\min A = 1$. $\blacksquare$

**Thí dụ 2.** Cho $a, b, c > 0$. Chứng minh $\dfrac{a^8 + b^8 + c^8}{a^3 b^3 c^3} \ge \dfrac{1}{a} + \dfrac{1}{b} + \dfrac{1}{c}$.

*Lời giải.* BĐT tương đương với $\dfrac{a^5}{b^3 c^3} + \dfrac{b^5}{a^3 c^3} + \dfrac{c^5}{a^3 b^3} \ge \dfrac{1}{a} + \dfrac{1}{b} + \dfrac{1}{c}$. Giả sử $a \ge b \ge c > 0$. Hai dãy $(a^5, b^5, c^5)$ và $\left(\dfrac{1}{b^3 c^3}, \dfrac{1}{a^3 c^3}, \dfrac{1}{a^3 b^3}\right)$ sắp cùng thứ tự, nên theo (I):

$$\frac{a^5}{b^3 c^3} + \frac{b^5}{a^3 c^3} + \frac{c^5}{a^3 b^3} \ge \frac{a^5}{a^3 c^3} + \frac{b^5}{a^3 b^3} + \frac{c^5}{b^3 c^3} = \frac{a^2}{c^3} + \frac{b^2}{a^3} + \frac{c^2}{b^3}. \tag{1}$$

Hai dãy $(a^2, b^2, c^2)$ và $\left(\dfrac{1}{a^3}, \dfrac{1}{b^3}, \dfrac{1}{c^3}\right)$ sắp ngược thứ tự, nên theo (II):

$$\frac{1}{a} + \frac{1}{b} + \frac{1}{c} = \frac{a^2}{a^3} + \frac{b^2}{b^3} + \frac{c^2}{c^3} \le \frac{a^2}{c^3} + \frac{b^2}{a^3} + \frac{c^2}{b^3}. \tag{2}$$

Từ (1) và (2) suy ra đpcm. $\blacksquare$

**Thí dụ 3.** Cho $a, b, c$ là ba cạnh của một tam giác. Chứng minh $a^2(b + c - a) + b^2(c + a - b) + c^2(a + b - c) \le 3abc$.

*Lời giải.* BĐT tương đương với:

$$a(a^2 + bc) + b(b^2 + ca) + c(c^2 + ab) \ge a(b^2 + ca) + b(a^2 + bc) + c(ac + bc). \tag{1}$$

Giả sử $a \ge b \ge c$, suy ra $a^2 + bc \ge b^2 + ca$. Theo (I) cho $(a, b)$ và $(a^2 + bc, b^2 + ca)$:

$$a(a^2 + bc) + b(b^2 + ca) \ge a(b^2 + ca) + b(a^2 + bc). \tag{2}$$

Lại áp dụng (I) cho $(b, c)$ và $(a, c)$: $ba + c^2 \ge bc + ac \Rightarrow c(c^2 + ab) \ge c(ac + bc)$ (3). Cộng (2) và (3) được (1). Dấu "$=$" $\Leftrightarrow a = b = c$. $\blacksquare$

*Nhận xét.* Cách khác: viết lại thành $\cos A + \cos B + \cos C \le \dfrac{3}{2}$, nhưng cách dùng BĐT hoán vị chứng minh được kết quả đúng cho mọi $a, b, c > 0$.

**Thí dụ 4 (IMO 1975).** Cho $x_1 \ge \dots \ge x_n$, $y_1 \ge \dots \ge y_n$ và $(z_1, \ldots, z_n)$ là hoán vị của $(y_1, \ldots, y_n)$. Chứng minh $\displaystyle\sum_{i=1}^n (x_i - y_i)^2 \le \sum_{i=1}^n (x_i - z_i)^2$.

*Lời giải.* Khai triển hai vế và rút gọn $\sum x_i^2$, $\sum y_i^2 = \sum z_i^2$, BĐT tương đương $\sum x_i y_i \ge \sum x_i z_i$, đúng ngay theo (I). $\blacksquare$

**Thí dụ 5 (IMO 1978).** Cho $a_1, \ldots, a_n$ là $n$ số nguyên dương phân biệt. Chứng minh $a_1 + \dfrac{a_2}{4} + \dots + \dfrac{a_n}{n^2} \ge 1 + \dfrac{1}{2} + \dots + \dfrac{1}{n}$.

*Lời giải.* Gọi $(b_1, \ldots, b_n)$ là hoán vị tăng dần của $(a_1, \ldots, a_n)$ thì $b_i \ge i$. Do $1 > \dfrac{1}{4} > \dots > \dfrac{1}{n^2}$, áp dụng (II):

$$a_1 + \frac{a_2}{4} + \dots + \frac{a_n}{n^2} \ge b_1 + \frac{b_2}{4} + \dots + \frac{b_n}{n^2} \ge 1 + \frac{1}{2} + \dots + \frac{1}{n}. \;\blacksquare$$

**Thí dụ 6.** Cho $A, B, C$ là ba góc (radian) và $a, b, c$ là ba cạnh, $p$ là nửa chu vi một tam giác. Chứng minh $\dfrac{A}{p - a} + \dfrac{B}{p - b} + \dfrac{C}{p - c} \ge \dfrac{3\pi}{p}$.

*Lời giải.* Giả sử $A \le B \le C \Rightarrow a \le b \le c \Rightarrow \dfrac{1}{p-a} \le \dfrac{1}{p-b} \le \dfrac{1}{p-c}$. Áp dụng BĐT Chebyshev (Thí dụ 10) và AM–GM:

$$\text{VT} \ge \frac{A + B + C}{3}\left(\frac{1}{p-a} + \frac{1}{p-b} + \frac{1}{p-c}\right) = \frac{\pi}{3p}(p - a + p - b + p - c)\left(\frac{1}{p-a} + \frac{1}{p-b} + \frac{1}{p-c}\right) \ge \frac{3\pi}{p}. \;\blacksquare$$

**Thí dụ 7 (IMO 1995).** Cho $a, b, c > 0$ và $abc = 1$. Chứng minh $\dfrac{1}{a^3(b+c)} + \dfrac{1}{b^3(c+a)} + \dfrac{1}{c^3(a+b)} \ge \dfrac{3}{2}$.

*Lời giải.* Đặt $x = \dfrac{1}{a}, y = \dfrac{1}{b}, z = \dfrac{1}{c}$ thì $xyz = 1$ và BĐT thành $\dfrac{x^2}{y+z} + \dfrac{y^2}{z+x} + \dfrac{z^2}{x+y} \ge \dfrac{3}{2}$ (2). Giả sử $x \ge y \ge z > 0$, theo (I):

$$\text{VT}(2) \ge \frac{x^2}{x+y} + \frac{y^2}{y+z} + \frac{z^2}{z+x}, \qquad \text{VT}(2) \ge \frac{x^2}{x+z} + \frac{y^2}{y+x} + \frac{z^2}{z+y}.$$

Cộng hai BĐT trên và dùng $m^2 + n^2 \ge \dfrac{(m+n)^2}{2}$, ta được:

$$\text{VT}(2) \ge \frac{1}{2}\left(\frac{x^2+y^2}{x+y} + \frac{y^2+z^2}{y+z} + \frac{z^2+x^2}{z+x}\right) \ge \frac{x+y+z}{2} \ge \frac{3}{2}\sqrt[3]{xyz} = \frac{3}{2}. \;\blacksquare$$

**Thí dụ 8 (BĐT Nesbitt).** Với $a, b, c > 0$, chứng minh $\dfrac{a}{b+c} + \dfrac{b}{c+a} + \dfrac{c}{a+b} \ge \dfrac{3}{2}$.

*Lời giải.* Giả sử $0 < a \le b \le c$. Theo (I) cho $(a, b, c)$ và $\left(\dfrac{1}{b+c}, \dfrac{1}{c+a}, \dfrac{1}{a+b}\right)$:

$$\frac{a}{b+c} + \frac{b}{c+a} + \frac{c}{a+b} \ge \frac{a}{a+b} + \frac{b}{b+c} + \frac{c}{c+a}, \qquad \frac{a}{b+c} + \frac{b}{c+a} + \frac{c}{a+b} \ge \frac{a}{a+c} + \frac{b}{b+a} + \frac{c}{c+b}.$$

Cộng hai BĐT trên suy ra $\text{VT} \ge \dfrac{3}{2}$. Dấu "$=$" $\Leftrightarrow a = b = c$. $\blacksquare$

**Thí dụ 9 (BĐT hoán vị dạng lũy thừa).** Cho $a, b, c \ge 1$. Chứng minh $a^a b^b c^c \ge a^b b^c c^a$ (III).

*Lời giải.*
- *Cách 1:* Giả sử $a = \max\{a, b, c\}$. Nếu $a \ge b \ge c \ge 1$ thì (III) $\Leftrightarrow a^{a-b} b^{b-c} \ge c^{a-b} c^{b-c}$ (đúng). Nếu $a \ge c \ge b \ge 1$ thì (III) $\Leftrightarrow a^{a-c} a^{c-b} \ge c^{a-c} b^{c-b}$ (đúng).
- *Cách 2:* Lấy logarit, (III) $\Leftrightarrow a\ln a + b\ln b + c\ln c \ge b\ln a + c\ln b + a\ln c$, đúng ngay theo (I). $\blacksquare$

*Nhận xét.* Mở rộng cho $n$ số dương $a_1, \ldots, a_n$: $a_1^{a_1} a_2^{a_2} \cdots a_n^{a_n} \ge a_1^{a_2} a_2^{a_3} \cdots a_{n-1}^{a_n} a_n^{a_1}$.

**Thí dụ 10 (BĐT Chebyshev).** Cho hai dãy thực $a_1, \ldots, a_n$ và $b_1, \ldots, b_n$. Chứng minh:
- a) Nếu hai dãy sắp cùng thứ tự thì $\dfrac{a_1 b_1 + \dots + a_n b_n}{n} \ge \dfrac{a_1 + \dots + a_n}{n} \cdot \dfrac{b_1 + \dots + b_n}{n}$.
- b) Nếu hai dãy sắp ngược thứ tự thì đổi chiều $\le$.

*Lời giải.* Áp dụng (I) cho $n$ phép hoán vị vòng quanh của $(b_1, \ldots, b_n)$ rồi cộng $n$ bất đẳng thức lại thu được $n(a_1 b_1 + \dots + a_n b_n) \ge (a_1 + \dots + a_n)(b_1 + \dots + b_n)$. Câu b) tương tự. $\blacksquare$

**Thí dụ 11 (BĐT AM–GM / Cauchy).** Với $a_1, \ldots, a_n \ge 0$, chứng minh $\dfrac{a_1 + \dots + a_n}{n} \ge \sqrt[n]{a_1 a_2 \cdots a_n}$.

*Lời giải.* Nếu có số bằng $0$, BĐT hiển nhiên đúng. Với các số dương, đặt $M = \sqrt[n]{a_1 \cdots a_n}$, $x_1 = \dfrac{a_1}{M}, x_2 = \dfrac{a_1 a_2}{M^2}, \ldots, x_n = \dfrac{a_1 \cdots a_n}{M^n} = 1$. Theo Hệ quả 2:

$$\frac{x_1}{x_n} + \frac{x_2}{x_1} + \dots + \frac{x_n}{x_{n-1}} \ge n \Leftrightarrow \frac{a_1 + a_2 + \dots + a_n}{M} \ge n \Leftrightarrow \frac{a_1 + \dots + a_n}{n} \ge \sqrt[n]{a_1 \cdots a_n}. \;\blacksquare$$

**Thí dụ 12 (BĐT Bunyakovsky).** Với $2n$ số thực $a_i, b_i$, chứng minh $(a_1 b_1 + \dots + a_n b_n)^2 \le (a_1^2 + \dots + a_n^2)(b_1^2 + \dots + b_n^2)$.

*Lời giải.* Với $M = \sqrt{\sum a_i^2} > 0$, $N = \sqrt{\sum b_i^2} > 0$, đặt $x_i = \dfrac{a_i}{M}, x_{n+i} = \dfrac{b_i}{N}$ ($i = 1, \ldots, n$). Theo Hệ quả 1:

$$2 = \sum_{i=1}^{2n} x_i^2 \ge \sum_{i=1}^n (x_i x_{n+i} + x_{n+i} x_i) = \frac{2\sum a_i b_i}{MN}. \;\blacksquare$$

**Thí dụ 13 (BĐT trung bình cộng – trung bình bình phương).** Với $a_1, \ldots, a_n \in \mathbb{R}$, chứng minh $\dfrac{a_1 + \dots + a_n}{n} \le \sqrt{\dfrac{a_1^2 + \dots + a_n^2}{n}}$.

*Lời giải.* Áp dụng Hệ quả 1 cho $n$ hoán vị vòng quanh của $(a_1, \ldots, a_n)$ rồi cộng lại được $n\sum a_i^2 \ge (\sum a_i)^2$. $\blacksquare$

**Thí dụ 14 (BĐT trung bình nhân – trung bình điều hòa).** Với $a_1, \ldots, a_n > 0$, chứng minh $\sqrt[n]{a_1 \cdots a_n} \ge \dfrac{n}{\dfrac{1}{a_1} + \dots + \dfrac{1}{a_n}}$.

*Lời giải.* Đặt $N = \sqrt[n]{a_1 \cdots a_n}$, $x_k = \dfrac{a_1 \cdots a_k}{N^k}$. Theo Hệ quả 2:

$$n \le \frac{x_1}{x_2} + \frac{x_2}{x_3} + \dots + \frac{x_n}{x_1} = \frac{N}{a_1} + \frac{N}{a_2} + \dots + \frac{N}{a_n} \Leftrightarrow N \ge \frac{n}{\sum \frac{1}{a_i}}. \;\blacksquare$$

## Bài tập

1. Chứng minh rằng nếu $a > 0, b > 0$ thì:
   - a) $2(a^5 + b^5) \ge (a^3 + b^3)(a^2 + b^2)$.
   - b) $a^9 + b^9 \ge a^2 b^2 (a^5 + b^5)$.
   - c) $a^n + b^n \le 2^{n-1}(a^n + b^n)$ *(nguyên văn trên báo; dạng chuẩn: $(a + b)^n \le 2^{n-1}(a^n + b^n)$)*, $n \in \mathbb{N}^*$.
2. Chứng minh rằng nếu $a, b, c > 0$ thì:
   - a) $ab + bc + ca \ge a\sqrt{bc} + b\sqrt{ca} + c\sqrt{ab}$.
   - b) $\dfrac{a + b + c}{3} \le \sqrt[n]{\dfrac{a^n + b^n + c^n}{3}}$.
3. *(Đánh số 4 trên báo — IMO 1983)* Biết $a, b, c$ là độ dài ba cạnh của một tam giác. Chứng minh $a^2 b(a - b) + b^2 c(b - c) + c^2 a(c - a) \ge 0$.
4. *(Đánh số 5 trên báo — USA MO 1974)* Chứng minh nếu $a, b, c > 0$ thì $a^a b^b c^c \ge (abc)^{\frac{a+b+c}{3}}$.

**Tài liệu tham khảo:**
1. Dragos Hrimiuc. *The Rearrangement Inequality — $\pi$ in the sky*, PISM, issue 2, pp. 21–23, 2000.
2. Phan Huy Khải và Trần Hữu Nam. *Bất đẳng thức và ứng dụng*, NXBGD Việt Nam, 2009.
