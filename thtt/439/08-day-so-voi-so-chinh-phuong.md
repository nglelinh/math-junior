---
layout: thtt_article
title: "Dãy số với số chính phương"
slug: "08-day-so-voi-so-chinh-phuong"
section: "Bạn đọc tìm tòi"
author: "Vũ Thị Vân (GV THPT chuyên Bắc Giang)"
issue: 439
month: "01"
year: 2014
magazine_pages: "10–12"
pages: "10–12"
lang: vi
permalink: /thtt/439/08-day-so-voi-so-chinh-phuong/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/439/photos/header-ban-doc-tim-toi.webp' | relative_url }}" alt="Bạn đọc tìm tòi">
</figure>

Chuyên đề dãy số luôn giữ vai trò quan trọng trong chương trình Toán THPT chuyên và các kì thi chọn học sinh giỏi. Dưới đây trình bày cách xây dựng dãy số chính phương và các biểu thức chính phương gắn với một dãy số truy hồi tuyến tính khởi đầu.

## 1. Xây dựng dãy số chính phương

Xét dãy số $(x_n)$ cho bởi công thức truy hồi:

$$\begin{cases} x_0 = a,\; x_1 = b, \\ x_{n+2} = m x_{n+1} - x_n,\; \forall n \in \mathbb{N}, \end{cases}$$

với $a, b, m$ là các số nguyên dương cho trước.

Dãy $(x_n)$ có hai tính chất cơ bản sau với mọi $n \in \mathbb{N}$:

1) $x_{n+2} x_n - x_{n+1}^2 = x_{n+1} x_{n-1} - x_n^2 = \dots = x_2 x_0 - x_1^2 = abm - a^2 - b^2$.

2) $m x_{n+1} x_n = x_{n+1}^2 + x_n^2 - a^2 - b^2 + abm$.

*Chứng minh.*

1) Ta có

$$x_{n+2} x_n - x_{n+1}^2 = (m x_{n+1} - x_n)x_n - x_{n+1}^2 = x_{n+1}(m x_n - x_{n+1}) - x_n^2 = x_{n+1} x_{n-1} - x_n^2.$$

Lặp lại hệ thức này ta thu được

$$x_{n+1} x_{n-1} - x_n^2 = \dots = x_2 x_0 - x_1^2 = (m x_1 - x_0)x_0 - x_1^2 = abm - a^2 - b^2.$$

2) Từ (1) suy ra

$$x_{n+1}^2 + x_n^2 - m x_{n+1} x_n = x_{n+1}^2 + x_n(x_n - m x_{n+1}) = x_{n+1}^2 - x_n x_{n+2} = a^2 + b^2 - abm.$$

Bình phương hệ thức truy hồi và thay tính chất 2):

$$x_{n+2}^2 = (m x_{n+1} - x_n)^2 = m^2 x_{n+1}^2 + x_n^2 - 2m x_{n+1} x_n$$

$$= m^2 x_{n+1}^2 + x_n^2 - 2(x_{n+1}^2 + x_n^2 + abm - a^2 - b^2) = (m^2 - 2) x_{n+1}^2 - x_n^2 + 2(a^2 + b^2 - abm).$$

Đặt $a_n = x_n^2$, ta thu được dãy $(a_n)$ gồm toàn các số chính phương xác định bởi:

$$\begin{cases} a_0 = a^2,\; a_1 = b^2, \\ a_{n+2} = (m^2 - 2) a_{n+1} - a_n + 2(a^2 + b^2 - abm),\; \forall n \in \mathbb{N}. \end{cases} \tag{*}$$

Thay các bộ giá trị cụ thể của $(a, b, m)$ vào $(*)$ ta nhận được nhiều bài toán dãy số chính phương.

**Thí dụ 1.** *Cho dãy $(a_n)$ xác định bởi*

$$\begin{cases} a_0 = 1,\; a_1 = 1, \\ a_{n+2} = 7a_{n+1} - a_n - 2,\; \forall n \in \mathbb{N}. \end{cases}$$

*Chứng minh rằng $a_n$ là số chính phương với mọi $n \in \mathbb{N}$.*

**Nhận xét.** Công thức này ứng với $a = b = 1, m = 3$ trong $(*)$, nên $a_n = x_n^2$ với dãy phụ $x_0 = 1, x_1 = 1, x_{n+2} = 3x_{n+1} - x_n$.

**Lời giải.** Xét dãy $(x_n)$ cho bởi $x_0 = 1, x_1 = 1, x_{n+2} = 3x_{n+1} - x_n$ ($\forall n \in \mathbb{N}$). Rõ ràng $x_n \in \mathbb{N}$ với mọi $n$. Ta có

$$x_{n+1}^2 + x_n^2 - 3x_{n+1} x_n = x_{n+1}^2 - x_n x_{n+2} = x_n^2 - x_{n+1} x_{n-1} = \dots = x_1^2 - x_2 x_0 = -1. \tag{1}$$

Ta chứng minh $a_n = x_n^2$ với mọi $n \in \mathbb{N}$ (2) bằng quy nạp. Với $n = 0, 1$, (2) đúng. Giả sử (2) đúng đến $n = k + 1$, khi đó

$$a_{k+2} = 7a_{k+1} - a_k - 2 = 7x_{k+1}^2 - x_k^2 + 2(x_{k+1}^2 + x_k^2 - 3x_{k+1} x_k)$$

$$= 9x_{k+1}^2 - 6x_{k+1} x_k + x_k^2 = (3x_{k+1} - x_k)^2 = x_{k+2}^2.$$

Vậy $a_n$ là số chính phương với mọi $n \in \mathbb{N}$. $\blacksquare$

Tương tự, bạn đọc có thể tự giải hai thí dụ sau:

**Thí dụ 2.** *Cho $\begin{cases} a_0 = 1,\; a_1 = 1, \\ a_{n+2} = 14a_{n+1} - a_n - 4,\; \forall n \in \mathbb{N}. \end{cases}$ Chứng minh rằng $a_n$ là số chính phương.*

**Thí dụ 3.** *Cho $\begin{cases} a_0 = 1,\; a_1 = 16, \\ a_{n+2} = 14a_{n+1} - a_n + 2,\; \forall n \in \mathbb{N}. \end{cases}$ Chứng minh rằng $a_n$ là số chính phương.*

## 2. Xây dựng số chính phương trong dãy số

Từ tính chất 2: $m x_{n+1} x_n = x_{n+1}^2 + x_n^2 - a^2 - b^2 + abm$, cộng hoặc trừ hai vế với $2x_{n+1} x_n$, ta được:

$$(m + 2) x_{n+1} x_n + a^2 + b^2 - abm = (x_{n+1} + x_n)^2,$$

$$(m - 2) x_{n+1} x_n + a^2 + b^2 - abm = (x_{n+1} - x_n)^2.$$

Do đó cả hai biểu thức $(m + 2)x_{n+1}x_n + a^2 + b^2 - abm$ và $(m - 2)x_{n+1}x_n + a^2 + b^2 - abm$ đều là số chính phương.

Thay các giá trị nguyên dương cụ thể của $a, b, m$:

- **Thí dụ 4** ($a = 1, b = 1, m = 1$): Cho $x_0 = 1, x_1 = 1, x_{n+2} = x_{n+1} - x_n$. Chứng minh $3x_{n+1}x_n + 1$ và $-x_{n+1}x_n + 1$ là các số chính phương.
- **Thí dụ 5** ($a = 1, b = 1, m = 3$): Cho $x_0 = 1, x_1 = 1, x_{n+2} = 3x_{n+1} - x_n$. Chứng minh $5x_{n+1}x_n - 1$ là số chính phương.
- **Thí dụ 6** ($a = 1, b = 1, m = 2013$): Cho $x_0 = 1, x_1 = 1, x_{n+2} = 2013x_{n+1} - x_n$. Chứng minh $2015x_{n+1}x_n - 2011$ và $2011x_{n+1}x_n - 2011$ là các số chính phương.
- **Thí dụ 7** ($a = 1, b = 1, m = 5$): Cho $x_0 = 1, x_1 = 1, x_{n+2} = 5x_{n+1} - x_n$. Chứng minh $7x_{n+1}x_n - 3$ và $3x_{n+1}x_n - 3$ là các số chính phương.
- **Thí dụ 8** ($a = 1, b = 1, m = 4$): Cho $x_0 = 1, x_1 = 1, x_{n+2} = 4x_{n+1} - x_n$. Chứng minh $6x_{n+1}x_n - 2$ và $2x_{n+1}x_n - 2$ là các số chính phương.
- **Thí dụ 9** ($a = 1, b = 4, m = 4$): Cho $x_0 = 1, x_1 = 4, x_{n+2} = 4x_{n+1} - x_n$. Chứng minh $6x_{n+1}x_n + 1$ và $2x_{n+1}x_n + 1$ là các số chính phương.

**Thí dụ 10** ($a = 20, b = 30, m = 3$). *Cho dãy số $(x_n)$ xác định bởi*

$$\begin{cases} x_0 = 20,\; x_1 = 30, \\ x_{n+2} = 3x_{n+1} - x_n,\; \forall n \in \mathbb{N}. \end{cases}$$

*Chứng minh rằng $5x_{n+1} x_n - 500$ và $x_{n+1} x_n - 500$ là các số chính phương.*

**Lời giải.** Với mọi $n \in \mathbb{N}$ ta có

$$x_{n+1}^2 + x_n^2 - 3x_{n+1} x_n = x_{n+1}^2 - x_n x_{n+2} = x_n^2 - x_{n+1} x_{n-1} = \dots = x_1^2 - x_0 x_2 = -500.$$

Suy ra $3x_{n+1} x_n - 500 = x_{n+1}^2 + x_n^2$, do đó

$$5x_{n+1} x_n - 500 = (x_{n+1} + x_n)^2 \quad \text{và} \quad x_{n+1} x_n - 500 = (x_{n+1} - x_n)^2.$$

Vậy cả hai biểu thức đều là số chính phương. $\blacksquare$ *(Các thí dụ 4–9 chứng minh hoàn toàn tương tự.)*

**Thí dụ 11** *(Balkan MO năm 2002)*. *Cho dãy $(x_n)$ xác định bởi $\begin{cases} x_0 = 20,\; x_1 = 30, \\ x_{n+2} = 3x_{n+1} - x_n,\; \forall n \in \mathbb{N}. \end{cases}$ Tìm $n$ sao cho $5x_{n+1} x_n + 1$ là số chính phương.*

**Lời giải.** Theo Thí dụ 10, $5x_{n+1} x_n - 500 = b^2$ với $b \in \mathbb{N}$. Nếu $5x_{n+1} x_n + 1 = a^2$ ($a \in \mathbb{N}, a > b$) thì

$$a^2 - b^2 = 501 \Leftrightarrow (a - b)(a + b) = 1 \cdot 501 = 3 \cdot 167.$$

Giải hai hệ cho $(a, b) = (251, 250)$ hoặc $(a, b) = (85, 82)$:
- Với $a = 251, b = 250$: $x_n x_{n+1} = 12600 \Rightarrow n = 2$ (vì $x_2 = 70, x_3 = 180, x_2 x_3 = 12600$ và $5x_2 x_3 + 1 = 251^2$).
- Với $a = 85, b = 82$: $x_n x_{n+1} = \dfrac{7224}{5}$ (loại).

Vậy $n = 2$. $\blacksquare$

## Bài tập

1. Cho $\begin{cases} a_0 = a_1 = 5, \\ a_{n+2} = 98a_{n+1} - a_n,\; \forall n \in \mathbb{N}. \end{cases}$ Chứng minh rằng $\dfrac{a_n + 1}{6}$ là số chính phương.
2. Cho $\begin{cases} a_0 = a_1 = -1, \\ a_{n+2} = 14a_{n+1} - a_n + 16,\; \forall n \in \mathbb{N}. \end{cases}$ Chứng minh rằng $2a_n + 3$ là số chính phương.
3. Cho $\begin{cases} a_0 = a_1 = 2004, \\ a_{n+2} = 7a_{n+1} - a_n - 3978,\; \forall n \in \mathbb{N}. \end{cases}$ Chứng minh rằng $\dfrac{a_n + 10}{2014}$ là số chính phương.
4. Cho $\begin{cases} a_0 = 1,\; a_1 = 4, \\ a_{n+1} = \sqrt{a_{n+2} a_n + 1},\; \forall n \in \mathbb{N}. \end{cases}$ Chứng minh rằng:
   a) $a_n$ là số tự nhiên với mọi số tự nhiên $n$.
   b) $2a_n a_{n+1} + 1$ là số chính phương với mọi số tự nhiên $n$.
