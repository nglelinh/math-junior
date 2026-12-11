---
layout: thtt_article
title: "Một vài áp dụng của nhị thức Niutơn"
slug: "02-mot-vai-ap-dung-cua-nhi-thuc-niuton"
section: "Dành cho các bạn PTCS"
author: "Hà Thái Dương"
issue: 192
month: "6"
year: 1993
magazine_pages: "3–4"
lang: vi
permalink: /thtt/192/02-mot-vai-ap-dung-cua-nhi-thuc-niuton/
---

Khai triển nhị thức Niutơn $(x + y)^n$ có nhiều ứng dụng trong nhiều dạng toán khác nhau. Ta sẽ nêu một áp dụng khi sử dụng hai đẳng thức cơ bản sau đây:
$$(a \pm b\sqrt{x})^n = A \pm B\sqrt{x} \tag{1}$$
$$(\sqrt{x} \pm \sqrt{y})^n = \sqrt{A} \pm \sqrt{B} \tag{2}$$
trong đó $a, b, A, B$ là các số nguyên; $n$ là số nguyên dương; $x, y$ là các số nguyên dương không chính phương.

Trong khuôn khổ có hạn của bài viết, chỉ xin nêu một số bài toán có thể sử dụng (1) và (2).

### Bài toán 1
*Tìm nghiệm nguyên của phương trình*
$$(x + y\sqrt{1989})^4 + (z + t\sqrt{1989})^4 = 10000 + 300\sqrt{1989}.$$

**Giải.** Theo (1), tồn tại các số nguyên $A, B, C, D$ sao cho
$$(x \pm y\sqrt{1989})^4 = A \pm B\sqrt{1989},$$
$$(z \pm t\sqrt{1989})^4 = C \pm D\sqrt{1989}.$$
Từ đó suy ra:
$$(x - y\sqrt{1989})^4 + (z - t\sqrt{1989})^4 = 10000 - 300\sqrt{1989},$$
nhưng $10000 - 300\sqrt{1989} < 0$, suy ra phương trình đã cho vô nghiệm.

### Bài toán 2
*Ký hiệu $[x]$ là phần nguyên của $x$, $\{x\} = x - [x]$. Chứng minh rằng:*
a) $\lim\limits_{n \to \infty} \{(2 + \sqrt{2})^n\} = 1$;
b) $[(2 + \sqrt{3})^n]$ là một số lẻ.

**Giải.**
a) Nhận xét rằng $\{x + n\} = \{x\}$ với mọi $n \in \mathbb{Z}$ và $\{-x\} = 1 - \{x\}$ (với $x \notin \mathbb{Z}$). Từ (1) suy ra
$$\{(2 \pm \sqrt{2})^n\} = \{A \pm B\sqrt{2}\}.$$
Vậy:
$$\{(2 + \sqrt{2})^n\} = \{A + B\sqrt{2}\} = 1 - \{-A - B\sqrt{2}\} = 1 - \{A - B\sqrt{2}\} = 1 - \{(2 - \sqrt{2})^n\} = 1 - (2 - \sqrt{2})^n.$$
Vì $0 < 2 - \sqrt{2} < 1$ nên $\lim\limits_{n \to \infty} (2 - \sqrt{2})^n = 0$. Từ đó ta có ngay đpcm.

b) Ta có $(2 \pm \sqrt{3})^n = A \pm B\sqrt{3}$. Suy ra:
$$(2 + \sqrt{3})^n + (2 - \sqrt{3})^n = 2A \text{ là một số chẵn.}$$
Vì $0 < (2 - \sqrt{3})^n < 1$ nên
$$[(2 + \sqrt{3})^n] = (2 + \sqrt{3})^n + (2 - \sqrt{3})^n - 1 = 2A - 1$$
là một số lẻ.

### Bài toán 3
*Chứng minh rằng với $A$ là số tự nhiên không chính phương thì phương trình Pell*
$$x^2 - Ay^2 = 1$$
*sẽ có vô số nghiệm nếu nó có nghiệm (nguyên dương).*

**Giải.** Giả sử $(x, y) = (x_0, y_0)$ là nghiệm. Khi đó
$$(x_0 \pm y_0\sqrt{A})^n = x_n \pm y_n\sqrt{A}.$$
Khi đó
$$x_n^2 - Ay_n^2 = (x_n + y_n\sqrt{A})(x_n - y_n\sqrt{A}) = (x_0 + y_0\sqrt{A})^n (x_0 - y_0\sqrt{A})^n = (x_0^2 - Ay_0^2)^n = 1.$$
Vậy $(x_n, y_n)$ cũng là nghiệm của phương trình Pell.

Áp dụng (1) và (2), dễ dàng giải bài toán sau:

### Bài toán 4 *(Đề thi VĐTQT năm 1974)*
*Chứng minh rằng với mọi số tự nhiên $n$, số*
$$\sum_{k=0}^{n} C_{2n+1}^{2k+1}\, 8^k$$
*không chia hết cho $5$.*

Sử dụng các đẳng thức (1) và (2) ta có thể chứng minh một số đẳng thức khác.

### Bài toán 5
*Cho $a$ và $k$ là các số nguyên dương. Chứng minh rằng với mọi $n \in \mathbb{N}$, tồn tại $m \in \mathbb{N}$ sao cho*
$$(\sqrt{a+k} - \sqrt{a})^n = \sqrt{m+k^n} - \sqrt{m}.$$

**Giải.** Từ hệ thức $(\sqrt{a+k} \pm \sqrt{a})^n = \sqrt{A} \pm \sqrt{B}$, suy ra
$$(\sqrt{a+k} - \sqrt{a})^n(\sqrt{a+k} + \sqrt{a})^n = A - B,$$
hay $k^n = A - B$ và $A = B + k^n$. Đặt $m = B$, ta có điều phải chứng minh.

### Bài toán 6
*Với $m$ và $n$ là các số tự nhiên, ta có biểu diễn:*
$$\sqrt{m} = 1 + \sqrt[n]{\sqrt{N_1} - \sqrt{N_1 - 1}} + \sqrt[n]{\sqrt{N_2} - \sqrt{N_2 - 1}} + \dots + \sqrt[n]{\sqrt{N_{m-1}} - \sqrt{N_{m-1} - 1}},$$
*trong đó $N_1, N_2, \dots, N_{m-1}$ là các số tự nhiên.*

**Giải.** Áp dụng kết quả bài toán 5 (với $k = 1$), ta có
$$(\sqrt{m} - \sqrt{m-1})^n = \sqrt{N_{m-1}} - \sqrt{N_{m-1} - 1}.$$
Do đó:
$$\sqrt{m} - \sqrt{m-1} = \sqrt[n]{\sqrt{N_{m-1}} - \sqrt{N_{m-1} - 1}},$$
$$\sqrt{m-1} - \sqrt{m-2} = \sqrt[n]{\sqrt{N_{m-2}} - \sqrt{N_{m-2} - 1}},$$
$$\dots$$
$$\sqrt{2} - \sqrt{1} = \sqrt[n]{\sqrt{N_1} - \sqrt{N_1 - 1}}.$$
Cộng vế theo vế các đẳng thức trên, ta suy ra:
$$\sqrt{m} - 1 = \sqrt[n]{\sqrt{N_1} - \sqrt{N_1 - 1}} + \dots + \sqrt[n]{\sqrt{N_{m-1}} - \sqrt{N_{m-1} - 1}},$$
suy ra điều phải chứng minh.

### Bài toán 7
*Tìm số mũ bậc cao nhất của $2$ trong phân tích $[(1 + \sqrt{3})^n]$ thành tích của các số nguyên tố.*

**Giải.** Vì $(1 + \sqrt{3})^n + (1 - \sqrt{3})^n$ là số nguyên và $-1 < 1 - \sqrt{3} < 0$ nên
$$[(1 + \sqrt{3})^n] = \begin{cases} (1 + \sqrt{3})^n + (1 - \sqrt{3})^n - 1, & n \text{ chẵn,} \\ (1 + \sqrt{3})^n + (1 - \sqrt{3})^n, & n \text{ lẻ.} \end{cases}$$

- Khi $n$ chẵn thì $[(1 + \sqrt{3})^n] = 2A - 1$ là một số lẻ nên số mũ của $2$ là $0$.
- Khi $n$ lẻ, ta đặt $n = 2m + 1$ thì
$$[(1 + \sqrt{3})^n] = (4 + 2\sqrt{3})^m(1 + \sqrt{3}) + (4 - 2\sqrt{3})^m(1 - \sqrt{3}) = 2^m\big((2 + \sqrt{3})^m(1 + \sqrt{3}) + (2 - \sqrt{3})^m(1 - \sqrt{3})\big).$$
Đặt $(2 \pm \sqrt{3})^m = a_m \pm b_m\sqrt{3}$. Suy ra
$$1 = a_m^2 - 3b_m^2$$
và $a_m^2 - 9b_m^2 = 1 - 6b_m^2$ là một số lẻ (nên $a_m + 3b_m$ là một số lẻ). Do đó
$$[(1 + \sqrt{3})^n] = 2^m\big((a_m + b_m\sqrt{3})(1 + \sqrt{3}) + (a_m - b_m\sqrt{3})(1 - \sqrt{3})\big) = 2^{m+1}(a_m + 3b_m).$$

Vậy số mũ của $2$ là $m + 1 = \left[\dfrac{n + 1}{2}\right]$ (khi $n$ lẻ) và bằng $0$ (khi $n$ chẵn).
