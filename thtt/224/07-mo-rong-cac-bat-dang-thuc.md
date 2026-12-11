---
layout: thtt_article
title: "Mở rộng các bất đẳng thức"
slug: "07-mo-rong-cac-bat-dang-thuc"
section: "Dành cho các bạn chuẩn bị thi vào Đại học"
author: "Phạm Tấn Phước (Phú Khánh)"
issue: 224
month: "02"
year: 1996
magazine_pages: "15–16"
pages: "15–16"
lang: vi
permalink: /thtt/224/07-mo-rong-cac-bat-dang-thuc/
---

Ta đã gặp các bất đẳng thức tổng quát như bất đẳng thức Cauchy, Bunhiacopski, Bécnuili, Jensen, Trêbưsép; hôm nay chúng tôi xin giới thiệu cách mở rộng một số bất đẳng thức từ các bài toán thi vào đại học các tỉnh miền Nam.

### Bài số 1

Cho $x, y, z \in [0, 1]$. Chứng minh bất đẳng thức:
$$(2^x + 2^y + 2^z)(2^{-x} + 2^{-y} + 2^{-z}) \le \frac{81}{8}.$$
*(Đề thi vào ĐHBK 1990)*

**Lời giải.** Đặt $a = 2^x$, $b = 2^y$, $c = 2^z$, bất đẳng thức phải chứng minh tương đương với:
$$(a + b + c)\left(\frac{1}{a} + \frac{1}{b} + \frac{1}{c}\right) \le \frac{81}{8} \quad \text{với } a, b, c \in [1, 2].$$

Xét tam thức $f(x) = x^2 - 3x + 2$ có nghiệm số $1, 2$. Vì $a, b, c \in [1, 2]$ nên $f(a) \le 0$, $f(b) \le 0$, $f(c) \le 0$. Suy ra:
$$\begin{cases} a^2 - 3a + 2 \le 0 \Rightarrow a + \dfrac{2}{a} \le 3 \\ b^2 - 3b + 2 \le 0 \Rightarrow b + \dfrac{2}{b} \le 3 \\ c^2 - 3c + 2 \le 0 \Rightarrow c + \dfrac{2}{c} \le 3 \end{cases} \Rightarrow (a + b + c) + \left(\frac{2}{a} + \frac{2}{b} + \frac{2}{c}\right) \le 9.$$

Theo bất đẳng thức Cauchy ta có:
$$9 \ge (a + b + c) + \left(\frac{2}{a} + \frac{2}{b} + \frac{2}{c}\right) \ge 2\sqrt{(a + b + c)\left(\frac{2}{a} + \frac{2}{b} + \frac{2}{c}\right)}.$$
Vậy ta có $(a + b + c)\left(\dfrac{1}{a} + \dfrac{1}{b} + \dfrac{1}{c}\right) \le \dfrac{81}{8}$.

### Mở rộng — Bài số 1'

Cho $n$ số dương $x_i$ nằm trong đoạn $[a, b]$, $c$ là một số dương lớn hơn $1$. Chứng minh bất đẳng thức tổng quát sau:
$$(c^{x_1} + c^{x_2} + \dots + c^{x_n})(c^{-x_1} + c^{-x_2} + \dots + c^{-x_n}) \le \frac{\bigl[n(c^a + c^b)\bigr]^2}{4 c^{a+b}}.$$

**Lời giải.** Đặt $t_i = c^{x_i}$ thì $t_i \in [c^a, c^b]$ (vì $x_i \in [a, b]$ và $c > 1$), bất đẳng thức phải chứng minh viết lại thành:
$$(t_1 + t_2 + \dots + t_n)\left(\frac{1}{t_1} + \frac{1}{t_2} + \dots + \frac{1}{t_n}\right) \le \frac{\bigl[n(c^a + c^b)\bigr]^2}{4 c^{a+b}}.$$

Xét tam thức $f(x) = x^2 - (c^a + c^b)x + c^{a+b}$ có $2$ nghiệm số là $c^a, c^b$; mà $t_i \in [c^a, c^b]$ nên $f(t_i) \le 0$. Vậy ta có $t_i^2 - (c^a + c^b)t_i + c^{a+b} \le 0$. Vì $t_i > 0$ nên ta suy ra $t_i + c^{a+b}\dfrac{1}{t_i} \le c^a + c^b$.

Khi $i$ thay đổi từ $1$ đến $n$ ta có được $n$ bất đẳng thức, cộng từng vế $n$ bất đẳng thức cùng chiều đó ta sẽ có:
$$(c^{x_1} + c^{x_2} + \dots + c^{x_n}) + c^{a+b}(c^{-x_1} + c^{-x_2} + \dots + c^{-x_n}) \le n(c^a + c^b). \tag{1}$$

Theo bất đẳng thức Cauchy cho $2$ số dương $(c^{x_1} + \dots + c^{x_n})$ và $c^{a+b}(c^{-x_1} + \dots + c^{-x_n})$ ta có:
$$2\sqrt{(c^{x_1} + \dots + c^{x_n})c^{a+b}(c^{-x_1} + \dots + c^{-x_n})} \le (c^{x_1} + \dots + c^{x_n}) + c^{a+b}(c^{-x_1} + \dots + c^{-x_n}). \tag{2}$$

Từ $(1)$ và $(2)$ ta sẽ có:
$$4(c^{x_1} + c^{x_2} + \dots + c^{x_n}) \cdot c^{a+b}(c^{-x_1} + c^{-x_2} + \dots + c^{-x_n}) \le \bigl[n(c^a + c^b)\bigr]^2.$$
Vậy ta được bất đẳng thức phải chứng minh:
$$(c^{x_1} + c^{x_2} + \dots + c^{x_n})(c^{-x_1} + c^{-x_2} + \dots + c^{-x_n}) \le \frac{\bigl[n(c^a + c^b)\bigr]^2}{4 c^{a+b}}.$$

### Bài số 2

Cho $4$ số dương $a, b, c, d$ thỏa mãn:
$$\frac{1}{1 + a} + \frac{1}{1 + b} + \frac{1}{1 + c} + \frac{1}{1 + d} \ge 3.$$
Chứng minh bất đẳng thức $abcd \le \dfrac{1}{81}$.

**Lời giải.** Từ giả thiết ta có:
$$\frac{1}{1 + a} \ge \left(1 - \frac{1}{1 + b}\right) + \left(1 - \frac{1}{1 + c}\right) + \left(1 - \frac{1}{1 + d}\right) \Rightarrow \frac{1}{1 + a} \ge \frac{b}{1 + b} + \frac{c}{1 + c} + \frac{d}{1 + d}.$$

Theo bất đẳng thức Cauchy cho ba số dương $\dfrac{b}{1 + b}, \dfrac{c}{1 + c}, \dfrac{d}{1 + d}$ ta có:
$$\frac{b}{1 + b} + \frac{c}{1 + c} + \frac{d}{1 + d} \ge 3\sqrt[3]{\frac{b}{1 + b} \cdot \frac{c}{1 + c} \cdot \frac{d}{1 + d}}.$$
Nên:
$$\frac{1}{1 + a} \ge 3\sqrt[3]{\frac{bcd}{(1 + b)(1 + c)(1 + d)}}.$$

Tương tự:
$$\frac{1}{1 + b} \ge 3\sqrt[3]{\frac{cad}{(1 + c)(1 + a)(1 + d)}}, \quad \frac{1}{1 + c} \ge 3\sqrt[3]{\frac{abd}{(1 + a)(1 + b)(1 + d)}}, \quad \frac{1}{1 + d} \ge 3\sqrt[3]{\frac{abc}{(1 + a)(1 + b)(1 + c)}}.$$

Nhân từng vế $4$ bất đẳng thức cùng chiều và cùng dương trên ta có:
$$\frac{1}{(1 + a)(1 + b)(1 + c)(1 + d)} \ge 81 \frac{abcd}{(1 + a)(1 + b)(1 + c)(1 + d)}.$$
Suy ra bất đẳng thức phải chứng minh là $abcd \le \dfrac{1}{81}$.

### Mở rộng đề toán và phương pháp chứng minh — Bài số 2'

Cho $n$ số dương $x_i$ thỏa bất đẳng thức:
$$\sum_{i=1}^{n} \frac{1}{1 + x_i} \ge n - 1.$$
Chứng minh bất đẳng thức:
$$x_1 x_2 x_3 \cdots x_n \le \frac{1}{(n - 1)^n}.$$

**Lời giải.** Từ giả thiết ta có:
$$\frac{1}{1 + x_1} \ge \frac{x_2}{1 + x_2} + \dots + \frac{x_n}{1 + x_n}.$$

Theo bất đẳng thức Cauchy cho $n - 1$ số dương $\dfrac{x_2}{1 + x_2}, \dfrac{x_3}{1 + x_3}, \dots, \dfrac{x_n}{1 + x_n}$ ta có:
$$\frac{x_2}{1 + x_2} + \frac{x_3}{1 + x_3} + \dots + \frac{x_n}{1 + x_n} \ge (n - 1)\sqrt[n-1]{\frac{x_2}{1 + x_2} \cdot \frac{x_3}{1 + x_3} \cdots \frac{x_n}{1 + x_n}}.$$

Đặt $A = (1 + x_1)(1 + x_2)\cdots(1 + x_n)$ và $B = x_1 x_2 \cdots x_n$. Vậy ta có:
$$\frac{1}{1 + x_1} \ge (n - 1)\sqrt[n-1]{\frac{B(1 + x_1)}{A x_1}}.$$
Tương tự:
$$\frac{1}{1 + x_2} \ge (n - 1)\sqrt[n-1]{\frac{B(1 + x_2)}{A x_2}}, \quad \dots, \quad \frac{1}{1 + x_n} \ge (n - 1)\sqrt[n-1]{\frac{B(1 + x_n)}{A x_n}}.$$

Nhân từng vế $n$ bất đẳng thức cùng chiều và cùng dương trên ta sẽ có:
$$\frac{1}{A} \ge (n - 1)^n \sqrt[n-1]{\frac{(1 + x_1)(1 + x_2)\cdots(1 + x_n) B^n}{x_1 x_2 \cdots x_n A^n}} = (n - 1)^n \frac{B}{A} \Rightarrow B \le \frac{1}{(n - 1)^n}.$$

### Bài số 3

Cho $3$ số $a, b, c$ thuộc đoạn $[0, 1]$. Chứng minh:
$$\frac{a}{b + c + 1} + \frac{b}{c + a + 1} + \frac{c}{a + b + 1} + (1 - a)(1 - b)(1 - c) \le 1.$$

**Lời giải.** Không mất tính tổng quát ta có thể giả sử $a$ là số lớn nhất trong $3$ số $a, b, c$. Theo bất đẳng thức Côsi cho $3$ số $1 - b$, $1 - c$, $b + c + 1$ ta có:
$$(1 - b)(1 - c)(b + c + 1) \le \left(\frac{1 - b + 1 - c + b + c + 1}{3}\right)^3 = 1 \Rightarrow (1 - a)(1 - b)(1 - c) \le \frac{1 - a}{b + c + 1}.$$

Vậy:
$$\frac{a}{b + c + 1} + \frac{b}{c + a + 1} + \frac{c}{a + b + 1} + (1 - a)(1 - b)(1 - c) \le \frac{a}{b + c + 1} + \frac{b}{c + a + 1} + \frac{c}{a + b + 1} + \frac{1 - a}{b + c + 1}.$$

Trong các mẫu số $c + a + 1$, $a + b + 1$ lần lượt thay $a$ bằng $b, c$ ta sẽ có các mẫu số nhỏ hơn (vì $a \ge b, c$), suy ra:
$$\frac{a}{b + c + 1} + \frac{b}{c + a + 1} + \frac{c}{a + b + 1} + \frac{1 - a}{b + c + 1} \le \frac{a}{b + c + 1} + \frac{b}{c + b + 1} + \frac{c}{c + b + 1} + \frac{1 - a}{b + c + 1} = 1.$$

### Mở rộng đề toán — Bài số 3'

Cho $n$ số $a_1, a_2, \dots, a_n \in [0, 1]$. Chứng minh:
$$\frac{a_1}{a_2 + a_3 + \dots + a_n + 1} + \frac{a_2}{a_3 + \dots + a_n + a_1 + 1} + \dots + \frac{a_n}{a_1 + a_2 + \dots + a_{n-1} + 1} + (1 - a_1)(1 - a_2)\cdots(1 - a_n) \le 1.$$

**Lời giải.** Không mất tính tổng quát ta có thể giả sử $a_1$ là số lớn nhất trong $n$ số $a_i$. Tương tự như Bài 3, theo bất đẳng thức Côsi cho $n$ số $1 - a_2, \dots, 1 - a_n, a_2 + a_3 + \dots + a_n + 1$ ta có:
$$(1 - a_2)(1 - a_3)\cdots(1 - a_n)(a_2 + a_3 + \dots + a_n + 1) \le 1 \Rightarrow (1 - a_1)(1 - a_2)\cdots(1 - a_n) \le \frac{1 - a_1}{a_2 + a_3 + \dots + a_n + 1}.$$

Vậy vế trái của bất đẳng thức không vượt quá:
$$\frac{a_1}{a_2 + \dots + a_n + 1} + \frac{a_2}{a_3 + \dots + a_n + a_1 + 1} + \dots + \frac{a_n}{a_1 + \dots + a_{n-1} + 1} + \frac{1 - a_1}{a_2 + \dots + a_n + 1}.$$

Trong các mẫu số $a_3 + \dots + a_n + a_1 + 1$, ..., $a_1 + \dots + a_{n-1} + 1$ lần lượt thay $a_1$ bằng $a_2, a_3, \dots, a_n$ ta sẽ có các mẫu số nhỏ hơn và cùng bằng $a_2 + a_3 + \dots + a_n + 1$, suy ra tổng trên nhỏ hơn hoặc bằng:
$$\frac{a_1 + a_2 + \dots + a_n + (1 - a_1)}{a_2 + a_3 + \dots + a_n + 1} = 1.$$

### Các đề toán đề nghị

**Bài 4.** Cho $n$ số $a_i \in [\alpha, \beta]$ với $\displaystyle\sum_{i=1}^{n} a_i = k$. Chứng minh $\displaystyle\sum_{i=1}^{n} a_i^2 \le k(\alpha + \beta) - n\alpha\beta$.

**Bài 5.** Cho $a, b, c \in [\alpha, \beta]$ với $\alpha \ge 0$ và $a + b + c = k$. Chứng minh:
$$a^2 + b^2 + c^2 \le (k - \beta)^2 + \beta^2 - \frac{2\alpha^3}{\beta}.$$
