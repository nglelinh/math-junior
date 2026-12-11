---
layout: thtt_article
title: "Một thuật toán khai triển nhanh tam thức Newton"
slug: "08-mot-thuat-toan-khai-trien-nhanh-tam-thuc-newton"
section: "Tính toán cách nào?"
author: "Phạm Đăng Long (ĐHKHTN, ĐHQG Hà Nội)"
issue: 328
month: "10"
year: 2004
magazine_pages: "10–11"
pages: "10–11"
lang: vi
permalink: /thtt/328/08-mot-thuat-toan-khai-trien-nhanh-tam-thuc-newton/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/328/photos/banner-tinh-toan-cach-nao.webp' | relative_url }}" alt="Chuyên mục Tính toán cách nào?">
</figure>

Từ trước tới nay, ta đã quen biết với *tam giác Pascal* là bảng các hệ số cho khai triển *nhị thức Newton*, cùng với các kí hiệu $C_n^k$ hoặc $\binom{n}{k}$.

Bây giờ, ta sẽ thử mở rộng các thuật toán đó cho trường hợp khai triển biểu thức $(a + b + c)^n$, và gọi là *Tam thức Newton*, trong đó $a, b$ và $c$ là những biến số.

Để dễ hiểu, ta xét trường hợp khai triển $(a + b + c)^2$ dựa vào tam giác Pascal cho nhị thức Newton như sau:

$$\begin{aligned}
(a + b + c)^2 = (a + (b + c))^2 &= 1 \cdot a^2 \cdot (b + c)^0 \\
&\quad + 2 a^1 \cdot (b + c)^1 \\
&\quad + 1 \cdot a^0 \cdot (b + c)^2 \\
&= 1 \cdot a^2 (1) \\
&\quad + 2 \cdot a^1 \cdot (1 \cdot b + 1 \cdot c) \\
&\quad + 1 \cdot a^0 \cdot (1 \cdot b^2 + 2bc + 1 \cdot c^2).
\end{aligned}$$

Hãy chú ý tới các hệ số bên ngoài và bên trong dấu ngoặc! Các bạn thấy có gì đặc biệt không?

Ta xét thêm trường hợp khai triển $(a + b + c)^3$ ứng với số mũ $n = 3$:

$$\begin{aligned}
(a + b + c)^3 = (a + (b + c))^3 &= 1 \cdot a^3 \cdot (b + c)^0 + 3 \cdot a^2 (b + c)^1 + 3 \cdot a^1 \cdot (b + c)^2 + 1 \cdot a^0 \cdot (b + c)^3 \\
&= 1 \cdot a^3 \cdot (1) + 3 \cdot a^2 \cdot (1 \cdot b + 1 \cdot c) + 3 \cdot a^1 (1 \cdot b^2 + 2bc + 1 \cdot c^2) + 1 \cdot a^0 (1 \cdot b^3 + 3 \cdot b^2 \cdot c + 3 \cdot bc^2 + 1 \cdot c^3) \\
&= a^3 + 3a^2b + 3a^2c + 3ab^2 + 6abc + 3ac^2 + b^3 + 3b^2c + 3bc^2 + c^3.
\end{aligned}$$

Ta có thể rút ra thuật toán tìm khai triển của $(a + b + c)^3$ như sau:

- **Bước 1:** Viết bảng các hệ số và biến *bên trong* ngoặc:
  - Các hệ số của dòng thứ $i$ ($i = 0, 1, 2, 3$) của bảng là dòng thứ $i$ của tam giác số Pascal.
  - Các biến của dòng thứ $i$ ($i = 0, 1, 2, 3$) của bảng tương ứng với các hệ số trên là dãy các biến của khai triển $(b + c)^i$.
  - Đặt dấu cộng giữa các đơn thức trên.
- **Bước 2:** Viết các nhân tử *bên ngoài* ngoặc:
  - Các hệ số ở dòng thứ $i$ ($i = 0, 1, 2, 3$) là dãy hệ số của dòng thứ $n = 3$ của tam giác Pascal nghĩa là dòng cuối cùng của bảng số ở bước 1.
  - Các biến ở dòng thứ $i$ ($i = 0, 1, 2, 3$) là dãy biến $a^{3-i} = a^{n-i}$.
  - Đặt dấu cộng bên trái các dòng.
- **Bước 3:** Tìm khai triển $(a + b + c)^3$:
  - Nhân biểu thức trong ngoặc (ở bước 1) với các nhân tử ngoài ngoặc (ở bước 2).
  - Cộng các biểu thức ở các dòng lại được kết quả.

Một cách tổng quát với số tự nhiên $n$ tùy ý:

$$(a + b + c)^n = (a + (b + c))^n = \sum_{p=0}^{n} C_n^p a^{n-p} \cdot (b + c)^p = \sum_{p=0}^{n} C_n^p a^{n-p} \left(\sum_{q=0}^{p} C_p^q b^{p-q} c^q\right) = \sum_{0 \le q \le p \le n} C_n^p C_p^q a^{n-p} b^{p-q} c^q.$$

### Thuật toán khai triển tam thức Newton $(a + b + c)^n$

- **Bước 1.** Viết *tam giác Pascal* đến dòng thứ $n$, để có được các hệ số của nhị thức Newton $(b + c)^n$.
- **Bước 2.** Ở đầu các dòng, ta viết các đơn thức là khai triển nhị thức Newton $(a + 1)^n$, tức là của $a^n, a^{n-1}, \dots, a^0$.
- **Bước 3.** Nhân lần lượt các đơn thức ở đầu dòng với các đơn thức còn lại trên mỗi dòng đó, rồi cộng các kết quả lại, ta thu được kết quả.

$$\begin{array}{c|ccccc}
1 a^n & 1 & & & & \\
C_n^1 a^{n-1} & 1b & 1c & & & \\
C_n^2 a^{n-2} & 1b^2 & 2bc & 1c^2 & & \\
C_n^3 a^{n-3} & 1b^3 & 3b^2c & 3bc^2 & 1c^3 & \\
\vdots & \vdots & \vdots & \ddots & & \\
1 a^0 & 1b^n & C_n^1 b^{n-1}c & \cdots & C_n^{n-1} bc^{n-1} & 1c^n
\end{array}$$

### Ví dụ: Với $n = 4$

$$\begin{array}{c|ccccc}
1a^4 & 1 & & & & \\
4a^3 & 1b & 1c & & & \\
6a^2 & 1b^2 & 2bc & 1c^2 & & \\
4a^1 & 1b^3 & 3b^2c & 3bc^2 & 1c^3 & \\
1a^0 & 1b^4 & 4b^3c & 6b^2c^2 & 4bc^3 & 1c^4
\end{array}$$

Kết quả cuối cùng là:

$$\begin{aligned}
(a + b + c)^4 &= a^4 + 4a^3b + 4a^3c + 6a^2b^2 + 12a^2bc + 6a^2c^2 \\
&\quad + 4ab^3 + 12ab^2c + 12abc^2 + 4ac^3 + b^4 + 4b^3c + 6b^2c^2 + 4bc^3 + c^4.
\end{aligned}$$

Rõ ràng là thuật toán này rất đơn giản và dễ dàng áp dụng rộng rãi, để khai triển một *tam thức Newton* với bậc $n$ tự nhiên tùy ý.
