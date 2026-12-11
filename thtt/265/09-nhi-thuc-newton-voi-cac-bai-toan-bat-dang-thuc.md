---
layout: thtt_article
title: "Nhị thức Newton với các bài toán bất đẳng thức"
slug: "09-nhi-thuc-newton-voi-cac-bai-toan-bat-dang-thuc"
section: "Phương pháp giải toán"
author: "Ngô Văn Thái (Thái Bình)"
issue: 265
month: "07"
year: 1999
magazine_pages: "10–11"
pages: "10–11"
lang: vi
permalink: /thtt/265/09-nhi-thuc-newton-voi-cac-bai-toan-bat-dang-thuc/
---

Trong chương trình đại số lớp 8, các hằng đẳng thức quen thuộc
$$(a+b)^2 = a^2 + 2ab + b^2, \qquad (a+b)^3 = a^3 + 3a^2b + 3ab^2 + b^3$$
không chỉ dùng để biến đổi đồng nhất mà còn rất hữu ích khi chứng minh bất đẳng thức. Mở rộng cho bậc $n$ bất kì, ta có công thức nhị thức Newton với nhiều ứng dụng thú vị.

## 1. Nhị thức Newton

Với mọi $n \in \mathbb{N}^*$, ta có công thức **nhị thức Newton**:
$$(a+b)^n = C_n^0 a^n + C_n^1 a^{n-1}b + C_n^2 a^{n-2}b^2 + \dots + C_n^{n-1}ab^{n-1} + C_n^n b^n \tag{1}$$
trong đó $C_n^k = \dfrac{n!}{k!(n-k)!}$ ($k \in \mathbb{N},\ k \le n$, với $k! = 1\cdot 2\cdot 3 \cdots k$ và quy ước $0! = 1$) là số tổ hợp chập $k$ của $n$ phần tử.

Đẳng thức $(1)$ chứng minh dễ dàng bằng quy nạp toán học dựa trên hai tính chất cơ bản:
$$C_n^k = C_n^{n-k}, \qquad C_n^k + C_n^{k+1} = C_{n+1}^{k+1}.$$

Từ $(1)$ rút ra một số hệ quả quen thuộc:

- Khi $a = b = 1$:
  $$2^n = C_n^0 + C_n^1 + \dots + C_n^n. \tag{2}$$
- Khi $a = 1,\ b = -1$:
  $$0 = C_n^0 - C_n^1 + \dots + (-1)^{n-1}C_n^{n-1} + (-1)^n C_n^n.$$
- Thay $b$ bởi $-b$:
  $$(a-b)^n = C_n^0 a^n - C_n^1 a^{n-1}b + \dots + (-1)^{n-1}C_n^{n-1}ab^{n-1} + (-1)^n C_n^n b^n.$$

## 2. Từ nhị thức Newton rút ra bài toán bất đẳng thức

Từ một hằng đẳng thức, bằng cách bỏ bớt (hoặc thêm) một số hạng không âm ở một vế, ta thu được nhiều bất đẳng thức đẹp.

### Ví dụ 1

Cho $a = 1$ trong $(1)$ ta có:
$$(1+b)^n = 1 + nb + \frac{n(n-1)}{2}b^2 + \dots + b^n. \tag{3}$$
Nếu $b \ge 0$ thì cả $n+1$ số hạng ở vế phải đều không âm; bỏ bớt một số hạng bất kì ta thu được các bất đẳng thức như:
$$(1+b)^n \ge 1 + nb, \qquad (1+b)^n \ge 1 + nb + \frac{n(n-1)}{2}b^2, \qquad (1+b)^n \ge 1 + nb^{n-1} + b^n, \dots$$

### Ví dụ 2

Trong $(3)$ chọn $b = \dfrac{1}{n}$ ($n > 1$):
$$\left(1 + \frac{1}{n}\right)^n = C_n^0 + C_n^1\left(\frac{1}{n}\right) + C_n^2\left(\frac{1}{n^2}\right) + \dots + C_n^n\left(\frac{1}{n^n}\right).$$
Nhận xét rằng với $k \ge 2$:
$$C_n^k \cdot \frac{1}{n^k} = \frac{n!}{k!(n-k)!n^k} = \frac{1}{k!}\left[\frac{n(n-1)\cdots(n-k+1)}{n^k}\right] < \frac{1}{k!}.$$
Suy ra:
$$\left(1 + \frac{1}{n}\right)^n < 1 + \frac{1}{1!} + \frac{1}{2!} + \dots + \frac{1}{n!}.$$

### Ví dụ 3

Viết nhị thức Newton theo hai cách rồi cộng vế theo vế:
$$\begin{aligned}
(a+b)^n &= C_n^0 a^n + C_n^1 a^{n-1}b + \dots + C_n^{n-1}ab^{n-1} + C_n^n b^n, \\
(a+b)^n &= C_n^0 b^n + C_n^1 b^{n-1}a + \dots + C_n^{n-1}ba^{n-1} + C_n^n a^n, \\
\implies 2(a+b)^n &= C_n^0(a^n+b^n) + C_n^1(a^{n-1}b + b^{n-1}a) + \dots + C_n^n(a^n+b^n).
\end{aligned}$$
Với $a, b \ge 0$ và $0 \le i \le n$, ta luôn có $(a^{n-i} - b^{n-i})(a^i - b^i) \ge 0 \implies a^n + b^n \ge a^{n-i}b^i + a^ib^{n-i}$. Do đó:
$$2(a+b)^n \le (C_n^0 + C_n^1 + \dots + C_n^n)(a^n + b^n) = 2^n(a^n + b^n),$$
tức là:
$$\left(\frac{a+b}{2}\right)^n \le \frac{a^n + b^n}{2}.$$

## 3. Áp dụng nhị thức Newton để chứng minh các bài toán bất đẳng thức

### Bài toán 1

Với $-1 \le x \le 1$ và $n \in \mathbb{N}^*$, chứng minh rằng:
$$2^n \ge (1-x)^n + (1+x)^n.$$

**Chứng minh.** Viết $2^n = \big((1-x) + (1+x)\big)^n$ và khai triển theo nhị thức Newton:
$$2^n = C_n^0(1-x)^n + C_n^1(1-x)^{n-1}(1+x) + \dots + C_n^n(1+x)^n.$$
Vì $|x| \le 1$ nên $1-x \ge 0$ và $1+x \ge 0$, do đó mọi số hạng ở vế phải đều không âm. Giữ lại số hạng đầu và số hạng cuối ta được:
$$2^n \ge C_n^0(1-x)^n + C_n^n(1+x)^n = (1-x)^n + (1+x)^n.$$

### Bài toán 2

Cho $x_1 \ge x_2 \ge 0$, $y_1 \ge y_2 \ge 0$ và $n \in \mathbb{N}^*$. Chứng minh rằng:
$$(x_1 + y_1)^n + (x_2 + y_2)^n \ge (x_1 + y_2)^n + (x_2 + y_1)^n.$$

**Chứng minh.** Với mọi $m, k \in \mathbb{N}$, từ $x_1 \ge x_2 \ge 0$ và $y_1 \ge y_2 \ge 0$ ta có $(x_1^m - x_2^m)(y_1^k - y_2^k) \ge 0$, hay:
$$x_1^m y_1^k + x_2^m y_2^k \ge x_1^m y_2^k + x_2^m y_1^k.$$
Chọn $m = n - k$ ($0 \le k \le n$) ta thu được:
$$x_1^{n-k} y_1^k + x_2^{n-k} y_2^k \ge x_1^{n-k} y_2^k + x_2^{n-k} y_1^k. \tag{4}$$
Lần lượt cho $k = 0, 1, \dots, n$, nhân hai vế của $(4)$ với $C_n^k$:
$$\begin{aligned}
C_n^0(x_1^n + x_2^n) &= C_n^0(x_1^n + x_2^n), \\
C_n^1(x_1^{n-1}y_1 + x_2^{n-1}y_2) &\ge C_n^1(x_1^{n-1}y_2 + x_2^{n-1}y_1), \\
&\;\;\vdots \\
C_n^{n-1}(x_1 y_1^{n-1} + x_2 y_2^{n-1}) &\ge C_n^{n-1}(x_1 y_2^{n-1} + x_2 y_1^{n-1}), \\
C_n^n(y_1^n + y_2^n) &= C_n^n(y_2^n + y_1^n).
\end{aligned}$$
Cộng từng vế cả $n+1$ bất đẳng thức trên và áp dụng công thức nhị thức Newton ta được:
$$(x_1 + y_1)^n + (x_2 + y_2)^n \ge (x_1 + y_2)^n + (x_2 + y_1)^n.$$
Đẳng thức xảy ra khi và chỉ khi $x_1 = x_2$ hoặc $y_1 = y_2$ (với $n \ge 2$). Chú ý nếu lấy $x_1 = y_1$ và $x_2 = y_2$ ta thu lại ngay kết quả Ví dụ 3.

### Bài toán 3

Chứng minh rằng nếu $x_k, y_k \ge 0$ ($k = 1, 2, \dots, m$) thì:
$$\sum_{k=1}^m (x_k + y_k)^n \ge m\left[\sqrt[m]{\prod_{k=1}^m x_k} + \sqrt[m]{\prod_{k=1}^m y_k}\right]^n.$$

**Chứng minh.** Vì $x_k, y_k \ge 0$, theo bất đẳng thức Côsi cho $m$ số không âm:
$$\sum_{k=1}^m x_k^{n-j} y_k^j \ge m\sqrt[m]{\prod_{k=1}^m x_k^{n-j} y_k^j} = m\left(\sqrt[m]{\prod_{k=1}^m x_k}\right)^{n-j}\left(\sqrt[m]{\prod_{k=1}^m y_k}\right)^j.$$
Cho $j$ chạy từ $0$ đến $n$, nhân mỗi bất đẳng thức ứng với $j$ cho $C_n^j$, rồi cộng vế theo vế cả $n+1$ bất đẳng thức và áp dụng công thức nhị thức Newton ta được điều phải chứng minh.

### Bài toán 4

Cho $a_1, a_2, b_1, b_2 \ge 0$. Chứng minh rằng:
$$\sqrt[n]{a_1^n + b_1^n} + \sqrt[n]{a_2^n + b_2^n} \ge \sqrt[n]{(a_1 + a_2)^n + (b_1 + b_2)^n}.$$

**Chứng minh.** Nếu có $2$ trong $4$ số (cùng chỉ số hoặc cùng nhóm) bằng $0$ thì dễ kiểm tra trực tiếp. Với trường hợp tổng quát, áp dụng bất đẳng thức Côsi ta có bổ đề quen thuộc (cho $n$ cặp số không âm $(a_i, b_i)$):
$$\sqrt[n]{\prod_{i=1}^n (a_i^n + b_i^n)} \ge \prod_{i=1}^n a_i + \prod_{i=1}^n b_i.$$
Áp dụng cho $n-k$ số bằng $(a_1, b_1)$ và $k$ số bằng $(a_2, b_2)$ ($0 \le k \le n$), ta được:
$$\sqrt[n]{(a_1^n + b_1^n)^{n-k}(a_2^n + b_2^n)^k} \ge a_1^{n-k}a_2^k + b_1^{n-k}b_2^k.$$
Cho $k = 0, 1, \dots, n$, nhân hai vế với $C_n^k$ rồi cộng từng vế và áp dụng nhị thức Newton:
$$\left(\sqrt[n]{a_1^n + b_1^n} + \sqrt[n]{a_2^n + b_2^n}\right)^n \ge (a_1 + a_2)^n + (b_1 + b_2)^n.$$
Khai căn bậc $n$ hai vế ta có điều phải chứng minh. Đây chính là một trường hợp riêng của bất đẳng thức Minkowski.
