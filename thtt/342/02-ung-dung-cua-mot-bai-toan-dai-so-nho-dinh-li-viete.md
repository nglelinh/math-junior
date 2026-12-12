---
layout: thtt_article
title: "Ứng dụng của một bài toán đại số nhờ định lí Viète"
slug: "02-ung-dung-cua-mot-bai-toan-dai-so-nho-dinh-li-viete"
section: "Dành cho Trung học cơ sở"
author: "Hoàng Ngọc Đan"
issue: 342
month: "12"
year: 2005
magazine_pages: "1–2"
pages: "1–2"
lang: vi
permalink: /thtt/342/02-ung-dung-cua-mot-bai-toan-dai-so-nho-dinh-li-viete/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/342/photos/banner-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho Trung học cơ sở">
</figure>

*Hoàng Ngọc Đan (GV THCS Lê Quý Đôn, Hà Nội)*

Ta đã biết định lí Viète: *Nếu phương trình bậc hai $ax^2 + bx + c = 0$ ($a \ne 0$) có hai nghiệm $x_1, x_2$ thì $x_1 + x_2 = -\dfrac{b}{a}, x_1 x_2 = \dfrac{c}{a}$.*

Nhờ định lí này, ta đã giải được rất nhiều bài toán đại số. Trong bài viết này, chúng tôi xin bắt đầu từ một bài toán sau đây.

### Bài toán mở đầu
*Cho phương trình $ax^2 + bx + c = 0$ ($a \ne 0$) có hai nghiệm $x_1, x_2$. Đặt $S_n = x_1^n + x_2^n$ ($n \in \mathbb{N}^*$). Chứng minh rằng*
$$aS_{n+2} + bS_{n+1} + cS_n = 0. \tag{*}$$

**Lời giải.** Ta có:
$$S_{n+2} = x_1^{n+2} + x_2^{n+2} = (x_1^{n+1} + x_2^{n+1})(x_1 + x_2) - x_1 x_2 (x_1^n + x_2^n) = -\frac{b}{a}S_{n+1} - \frac{c}{a}S_n.$$
Từ đó suy ra hệ thức ($*$).

Dưới đây chúng tôi xin trình bày một số bài toán giải được nhờ ứng dụng bài toán trên.

### Bài toán 1
*Cho $x_1$ và $x_2$ là hai nghiệm của phương trình $x^2 - 2x - 2 = 0$. Hãy tính $x_1^7 + x_2^7$.*

**Lời giải.** Theo bài toán mở đầu ta có $S_{n+2} - 2S_{n+1} - 2S_n = 0$ với $S_1 = 2, S_2 = 8$. Từ đó tính được $S_7 = 1136$.

### Bài toán 2
*Tìm đa thức bậc $7$ có hệ số nguyên và nhận $\alpha = \sqrt[7]{\dfrac{3}{5}} + \sqrt[7]{\dfrac{5}{3}}$ là nghiệm.*

**Lời giải.** Đặt $x_1 = \sqrt[7]{\dfrac{3}{5}}, x_2 = \sqrt[7]{\dfrac{5}{3}}$, ta có $x_1 + x_2 = \alpha, x_1 x_2 = 1$. Do đó $x_1$ và $x_2$ là hai nghiệm của phương trình $x^2 - \alpha x + 1 = 0$.

Theo bài toán mở đầu ta có $S_{n+2} - \alpha S_{n+1} + S_n = 0$ với $S_1 = \alpha, S_2 = \alpha^2 - 2$. Từ đó tính được:
$$S_7 = x_1^7 + x_2^7 = \alpha^7 - 7\alpha^5 + 14\alpha^3 - 7\alpha.$$
Mặt khác $S_7 = \left(\sqrt[7]{\dfrac{3}{5}}\right)^7 + \left(\sqrt[7]{\dfrac{5}{3}}\right)^7 = \dfrac{34}{15}$. Suy ra
$$\alpha^7 - 7\alpha^5 + 14\alpha^3 - 7\alpha = \frac{34}{15} \iff 15\alpha^7 - 105\alpha^5 + 210\alpha^3 - 105\alpha - 34 = 0.$$
Vậy đa thức cần tìm là $15x^7 - 105x^5 + 210x^3 - 105x - 34$.

### Bài toán 3
*Giả sử $x_1$ và $x_2$ là hai nghiệm của phương trình $x^2 - 6x + 1 = 0$. Chứng minh rằng $S_n = x_1^n + x_2^n$ ($n \in \mathbb{N}^*$) là số nguyên không chia hết cho $5$.*

**Lời giải.**
a) Trước hết ta chứng minh $S_n \in \mathbb{Z}$ bằng phương pháp quy nạp: Với $n = 1: S_1 = 6 \in \mathbb{Z}$; với $n = 2: S_2 = 34 \in \mathbb{Z}$. Giả sử $S_k \in \mathbb{Z}$ và $S_{k+1} \in \mathbb{Z}$ ($k \in \mathbb{N}^*$), theo bài toán mở đầu ta có $S_{k+2} = 6S_{k+1} - S_k \in \mathbb{Z}$. Vậy $S_n \in \mathbb{Z}$ với mọi $n \in \mathbb{N}^*$.

b) Từ kết quả $S_{n+2} = 6S_{n+1} - S_n = 6(6S_n - S_{n-1}) - S_n = 35S_n - 5S_{n-1} - S_{n-1}$, suy ra $S_{n+2}$ và $-S_{n-1}$ chia cho $5$ có cùng số dư. Ta có $S_n, -S_{n+3}, S_{n+6}, -S_{n+9}, \dots$ chia cho $5$ có cùng số dư. Mà $S_1 = 6, S_2 = 34, S_3 = 198$ đều không chia hết cho $5$ nên $S_n$ ($n \in \mathbb{N}^*$) không chia hết cho $5$.

### Bài toán 4
*Tìm số nguyên lớn nhất không vượt quá $(4 + \sqrt{15})^7$.*

**Lời giải.** Đặt $x_1 = 4 + \sqrt{15}, x_2 = 4 - \sqrt{15}$. Ta có $x_1 x_2 = 1, x_1 + x_2 = 8$, nên $x_1, x_2$ là hai nghiệm của $x^2 - 8x + 1 = 0$. Đặt $S_n = x_1^n + x_2^n$, ta có $S_{n+2} - 8S_{n+1} + S_n = 0$.

Tính lần lượt: $S_1 = 8, S_2 = 62, S_3 = 488, S_4 = 3842, S_5 = 30248, S_6 = 238142, S_7 = 1874888$. Vậy $x_1^7 = 1874888 - x_2^7$. Mà $0 < x_2^7 = (4 - \sqrt{15})^7 < 1$ nên $1874887 < (4 + \sqrt{15})^7 < 1874888$. Vậy số nguyên lớn nhất không vượt quá $(4 + \sqrt{15})^7$ là $1874887$.

### Bài toán 5
*Chứng minh rằng trong biểu diễn thập phân của số $(7 + 4\sqrt{3})^n$ ($n \in \mathbb{N}^*$), có ít nhất $n$ chữ số $9$ ngay sau dấu phẩy.*

**Lời giải.** Đặt $x_1 = 7 + 4\sqrt{3}, x_2 = 7 - 4\sqrt{3}$, ta có $x_1 + x_2 = 14, x_1 x_2 = 1$, nên $x_1, x_2$ là hai nghiệm của $x^2 - 14x + 1 = 0$. Đặt $S_n = x_1^n + x_2^n$, bằng quy nạp suy ra $S_n \in \mathbb{N}^*$.

Vì $0 < 7 - 4\sqrt{3} = \dfrac{1}{7 + 4\sqrt{3}} < \dfrac{1}{11} < \dfrac{1}{10}$ nên $0 < (7 - 4\sqrt{3})^n < \dfrac{1}{10^n}$. Từ đó suy ra
$$S_n - \frac{1}{10^n} < (7 + 4\sqrt{3})^n < S_n,$$
mà $S_n \in \mathbb{N}^*$ nên $(7 + 4\sqrt{3})^n$ có ít nhất $n$ chữ số $9$ ngay sau dấu phẩy.

---

### Bài tập tự luyện

1. Cho phương trình $x^2 + 5(m^2 + 1)x + 1 = 0$.
   a) Chứng minh rằng phương trình luôn có hai nghiệm phân biệt ($x_1$ và $x_2$).
   b) Chứng minh rằng $S_n = x_1^n + x_2^n$ ($n \in \mathbb{N}$) là số nguyên.
   c) Tìm số dư trong phép chia $S_{2005}$ cho $5$.
2. Xét phương trình $x^3 + ax^2 + bx + 1 = 0$ ($a, b \in \mathbb{Q}$).
   a) Chứng minh rằng $a = -5, b = 3$ là cặp số hữu tỉ duy nhất làm cho phương trình đã cho có ba nghiệm trong đó có một nghiệm là $2 + \sqrt{5}$.
   b) Kí hiệu $x_1, x_2, x_3$ là ba nghiệm của phương trình trên. Đặt $S_n = x_1^n + x_2^n + x_3^n$ ($n \in \mathbb{N}^*$), hãy tính $S_1, S_2, S_3$. Chứng minh rằng $S_n \in \mathbb{Z}$.
   c) Tìm số dư của phép chia $S_{2005}$ cho $4$.
3. Giả sử $x_1, x_2$ là hai nghiệm của phương trình $x^2 + px - 1 = 0$ (với $p \in \mathbb{Z}$ và $p$ lẻ). Chứng minh rằng với mọi $n \in \mathbb{N}^*$ thì $S_n = x_1^n + x_2^n$ và $S_{n+1} = x_1^{n+1} + x_2^{n+1}$ là các số nguyên và nguyên tố cùng nhau.
4. Chứng minh rằng trong biểu diễn thập phân của số $(7 + 4\sqrt{3})^n$ với $n \in \mathbb{N}^*$ có ít nhất $n$ chữ số $9$ ngay sau dấu phẩy.
5. Chứng minh rằng phần thập phân của số $(5 + \sqrt{26})^n$ với $n \in \mathbb{N}^*$ bắt đầu bằng $n$ chữ số giống nhau.
6. a) Chứng minh rằng $d_n = \left(\dfrac{3 + \sqrt{5}}{2}\right)^n + \left(\dfrac{3 - \sqrt{5}}{2}\right)^n$ (với $n \in \mathbb{N}$) là số tự nhiên.
   b) Tìm tất cả các giá trị của $n$ để $d_n$ là số chính phương.
7. Tìm chữ số đơn vị trong biểu diễn thập phân của số $(15 + \sqrt{220})^{19} + (15 + \sqrt{220})^{82}$.

*(Các bạn có thể xem thêm bài "Ứng dụng của một hệ thức truy hồi" của tác giả Nguyễn Đức Trường, THTT số 320, tháng 2-2004.)*
