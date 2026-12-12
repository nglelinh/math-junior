---
layout: thtt_article
title: "Một số dạng toán về số chính phương"
slug: 01-mot-so-dang-toan-ve-so-chinh-phuong
section: "Dành cho THCS"
author: "Hà Văn Nhân (GV THCS Hoằng Xuân, Hoằng Hóa, Thanh Hóa)"
issue: 488
month: "02"
year: 2018
magazine_pages: "1–6"
pages: "1–6"
lang: vi
permalink: /thtt/488/01-mot-so-dang-toan-ve-so-chinh-phuong/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/488/photos/header-thcs.webp' | relative_url }}" alt="Dành cho Trung học Cơ sở">
</figure>

## I. KIẾN THỨC CƠ BẢN CẦN CHÚ Ý

1. Số chính phương là số bằng bình phương đúng của một số nguyên.
2. Số chính phương chỉ có thể tận cùng bằng $0, 1, 4, 5, 6, 9$; không thể tận cùng bằng $2, 3, 7, 8$.
3. Khi phân tích ra thừa số nguyên tố, số chính phương chỉ chứa các thừa số nguyên tố với số mũ chẵn.
4. Số chính phương chỉ có thể có dạng $4n$ hoặc $4n + 1$ ($n \in \mathbb{N}$).
5. Số chính phương chỉ có thể có dạng $3n$ hoặc $3n + 1$ ($n \in \mathbb{N}$).
6. Số chính phương tận cùng bằng $1, 4$ hoặc $9$ thì chữ số hàng chục chẵn; tận cùng bằng $5$ thì chữ số hàng chục là $2$; tận cùng bằng $6$ thì chữ số hàng chục lẻ.
7. Số chính phương chia hết cho $2, 3, 5, 8$ thì lần lượt chia hết cho $4, 9, 25, 16$.

## II. CÁC DẠNG BÀI TẬP CƠ BẢN

### Dạng 1. Chứng minh một số là số chính phương

**Bài 1.** a) Chứng minh $N = \underbrace{11\dots 1}_{1995\text{ số }1}\underbrace{0\dots 0}_{1994\text{ số }0}5 + 1$ là số chính phương *(HSG Quốc gia 1994–1995, Bảng A)*. b) Chứng minh tích bốn số tự nhiên liên tiếp cộng $1$ luôn là số chính phương.

*Lời giải.* a) $N = \dfrac{10^{1995} - 1}{9}\cdot(10^{1995} + 5) + 1 = \dfrac{(10^{1995})^2 + 4\cdot 10^{1995} + 4}{9} = \left(\dfrac{10^{1995} + 2}{3}\right)^2$, mà $10^{1995} + 2 \vdots 3$ nên $N$ là số chính phương. b) $K = n(n+1)(n+2)(n+3) + 1 = (n^2 + 3n)(n^2 + 3n + 2) + 1 = (n^2 + 3n + 1)^2$.

**Bài 2.** Cho $n \in \mathbb{N}^*$ thỏa mãn $2 + 2\sqrt{12n^2 + 1}$ là số nguyên. Chứng minh $2 + 2\sqrt{12n^2 + 1}$ là số chính phương *(Vào lớp 10 chuyên Hà Nội 2016–2017)*.

*Lời giải.* Đặt $12n^2 + 1 = (2k + 1)^2 \Leftrightarrow k(k + 1) = 3n^2$. Vì $(k, k + 1) = 1$ nên: TH1 $k = a^2, k + 1 = 3b^2 \Rightarrow a^2 \equiv 2 \pmod 3$ (loại); TH2 $k = 3a^2, k + 1 = b^2 \Rightarrow 2 + 2\sqrt{12n^2 + 1} = 2 + 2(2k + 1) = 4b^2 = (2b)^2$.

**Bài 3.** Chứng minh với mọi $x, y \in \mathbb{Z}$, $A = (x + y)(x + 2y)(x + 3y)(x + 4y) + y^4$ là số chính phương.

*Lời giải.* Đặt $t = x^2 + 5xy + 5y^2 \in \mathbb{Z}$, ta có $A = (t - y^2)(t + y^2) + y^4 = t^2$.

**Bài 4.** Cho $P = 1\cdot 2\cdot 3 + 2\cdot 3\cdot 4 + \dots + k(k + 1)(k + 2)$ ($k \in \mathbb{N}^*$). Chứng minh $4P + 1$ là số chính phương.

*Lời giải.* Dùng $4m(m+1)(m+2) = m(m+1)(m+2)(m+3) - (m-1)m(m+1)(m+2)$, cộng lại được $4P = k(k+1)(k+2)(k+3)$, nên $4P + 1 = k(k+1)(k+2)(k+3) + 1$ là số chính phương.

**Bài 5.** Chứng minh mọi số dạng $\underbrace{44\dots 4}_{n}\underbrace{88\dots 8}_{n - 1}9$ đều là số chính phương.

*Lời giải.* Số đó bằng $4\cdot\dfrac{10^n - 1}{9}\cdot 10^n + 8\cdot\dfrac{10^n - 1}{9} + 1 = \left(\dfrac{2\cdot 10^n + 1}{3}\right)^2$, mà $2\cdot 10^n + 1 \vdots 3$.

**Bài 6.** Chứng minh các số sau là số chính phương: a) $A = 224\underbrace{99\dots 9}_{n - 2}1\underbrace{00\dots 0}_{n}9$; b) $B = \underbrace{11\dots 1}_{n}\underbrace{55\dots 5}_{n - 1}6$.

*Lời giải.* a) $A = 224\cdot 10^{2n} + (10^{n-2} - 1)\cdot 10^{n+2} + 10^{n+1} + 9 = 225\cdot 10^{2n} - 90\cdot 10^n + 9 = (15\cdot 10^n - 3)^2$. b) $B = \dfrac{10^n - 1}{9}\cdot 10^n + 5\cdot\dfrac{10^n - 1}{9} + 1 = \left(\dfrac{10^n + 2}{3}\right)^2$.

**Bài 7.** Chứng minh tổng các bình phương của $5$ số tự nhiên liên tiếp không thể là số chính phương.

*Lời giải.* $(n-2)^2 + (n-1)^2 + n^2 + (n+1)^2 + (n+2)^2 = 5(n^2 + 2)$. Vì $n^2$ không tận cùng bởi $3$ hoặc $8$ nên $n^2 + 2 \not\vdots 5$, suy ra $5(n^2 + 2)$ chia hết cho $5$ nhưng không chia hết cho $25$.

**Bài 8.** Chứng minh $n^6 - n^4 + 2n^3 + 2n^2$ ($n \in \mathbb{N}, n > 1$) không phải là số chính phương.

*Lời giải.* $n^6 - n^4 + 2n^3 + 2n^2 = n^2(n + 1)^2(n^2 - 2n + 2)$. Vì $(n - 1)^2 < n^2 - 2n + 2 < n^2$ với mọi $n > 1$ nên không phải số chính phương.

**Bài 9.** Tổng bình phương của hai số lẻ bất kì có dạng $4t + 2$, nên không phải số chính phương.

**Bài 10.** Nếu $p$ là tích $n$ số nguyên tố đầu tiên ($n \ge 2$) thì $p$ chia hết cho $2$ nhưng không chia hết cho $4$, nên $p + 1 \equiv 3 \pmod 4$ không là số chính phương; đồng thời $p \vdots 3 \Rightarrow p - 1 \equiv 2 \pmod 3$ không là số chính phương.

**Bài 11.** Với $N = 1\cdot 3\cdot 5\cdot 7\cdots 2017$: $2N - 1 \equiv 2 \pmod 3$; $2N \equiv 2 \pmod 4$; $2N + 1 \equiv 3 \pmod 4$, nên cả ba số $2N - 1, 2N, 2N + 1$ đều không phải số chính phương.

**Bài 12.** Cho $a = \underbrace{11\dots 1}_{2018}$, $b = 1\underbrace{00\dots 0}_{2017}5$. Chứng minh $\sqrt{ab + 1} \in \mathbb{N}$.

*Lời giải.* $b = 10^{2018} + 5 = 9a + 6 \Rightarrow ab + 1 = a(9a + 6) + 1 = (3a + 1)^2 \Rightarrow \sqrt{ab + 1} = 3a + 1 \in \mathbb{N}$.

### Dạng 2. Tìm giá trị của biến để biểu thức là số chính phương

**Bài 1.** Tìm $n \in \mathbb{N}$ để các số sau là số chính phương:
- a) $n^2 + 2n + 12 = k^2 \Leftrightarrow (k + n + 1)(k - n - 1) = 11 \Rightarrow n = 4$.
- b) $n(n + 3) = a^2 \Leftrightarrow (2n + 3 + 2a)(2n + 3 - 2a) = 9 \Rightarrow n \in \{0; 1\}$.
- c) $13n + 3 = y^2 \Leftrightarrow 13(n - 1) = (y + 4)(y - 4) \Rightarrow y = 13k \pm 4 \Rightarrow n = 13k^2 \pm 8k + 1$ ($k \in \mathbb{N}$).
- d) $n^2 + n + 1589 = m^2 \Leftrightarrow (2m + 2n + 1)(2m - 2n - 1) = 6355 = 6355\cdot 1 = 1271\cdot 5 = 205\cdot 31 = 155\cdot 41 \Rightarrow n \in \{1588; 316; 43; 28\}$.

**Bài 2.** Tìm $n \ge 1$ để $1! + 2! + \dots + n!$ là số chính phương. Với $n \ge 4$, tổng tận cùng bằng $3$ (loại); thử $n = 1, 2, 3$ được $n = 1, n = 3$.

**Bài 3.** Giả sử $2018 + n^2 = m^2 \Leftrightarrow (m + n)(m - n) = 2018$. Vì $m + n, m - n$ cùng tính chẵn lẻ nên tích chia hết cho $4$, vô lí vì $2018 \not\vdots 4$. Không tồn tại $n$.

**Bài 4.** Tìm chữ số $x > 2$ sao cho $\overline{x(x - 1)}\cdot\overline{x(x - 1)} = \overline{(x - 2)xx(x - 1)}$. Chữ số tận cùng $x - 1 \in \{0, 1, 4, 5, 6, 9\} \Rightarrow x \in \{5, 6, 7\}$; thử được $x = 7$ ($76^2 = 5776$).

**Bài 5.** Tìm $n$ có $2$ chữ số sao cho $2n + 1$ và $3n + 1$ đều là số chính phương. Vì $21 \le 2n + 1 \le 199$ và $2n + 1$ lẻ, thử $2n + 1 \in \{25, 49, 81, 121, 169\} \Rightarrow n = 40$ ($3n + 1 = 121$).

**Bài 6.** Nếu $n + 1 = k^2$ và $2n + 1 = m^2$ thì $m = 2a + 1 \Rightarrow n = 2a(a + 1)$ chẵn $\Rightarrow k = 2b + 1 \Rightarrow n = 4b(b + 1) \vdots 8$. Lại có $k^2 + m^2 = 3n + 2 \equiv 2 \pmod 3 \Rightarrow k^2 \equiv m^2 \equiv 1 \pmod 3 \Rightarrow m^2 - k^2 = n \vdots 3$. Vậy $n \vdots 24$.

**Bài 7.** Tìm $n \in \mathbb{N}$ để $2^8 + 2^{11} + 2^n = a^2$. Ta có $2^n = (a + 48)(a - 48) \Rightarrow a + 48 = 2^p, a - 48 = 2^q \Rightarrow 2^q(2^{p - q} - 1) = 96 = 2^5\cdot 3 \Rightarrow q = 5, p = 7 \Rightarrow n = 12$.

### Dạng 3. Tìm số chính phương

**Bài 1.** Tìm $(x, y) \in (\mathbb{N}^*)^2$ để $x^2 + 8y$ và $y^2 + 8x$ là số chính phương *(HSG Toán 9 Hà Nội 2016–2017)*.
*Lời giải.* Giả sử $x \ge y$: $x^2 < x^2 + 8y \le x^2 + 8x < (x + 4)^2$. Chỉ có $x^2 + 8y = (x + 2)^2 \Rightarrow x = 2y - 1$ khả dĩ (hai trường hợp kia vô lí về tính chẵn lẻ). Khi đó $y^2 + 16y - 8$ là số chính phương. Với $y = 1 \Rightarrow x = 1$. Với $y \ge 2$, $(y + 3)^2 < y^2 + 16y - 8 < (y + 8)^2$, thử các trường hợp được $y = 3$ ($x = 5$) và $y = 11$ ($x = 21$). Các cặp nghiệm: $(1, 1), (5, 3), (3, 5), (21, 11), (11, 21)$.

**Bài 2.** Tìm số chính phương $\overline{abcd} = k^2$ có $\overline{ab} - \overline{cd} = 1$. Ta có $101\overline{cd} = k^2 - 100 = (k - 10)(k + 10)$ với $32 \le k < 100 \Rightarrow k + 10 = 101 \Rightarrow k = 91 \Rightarrow 8281$.

**Bài 3.** Tìm số chính phương $\overline{aabb} = n^2$. Ta có $n^2 = 11(99a + a + b) \Rightarrow a + b = 11 \Rightarrow n^2 = 11^2(9a + 1)$; thử $a \in \{1..9\}$ được $a = 7, b = 4 \Rightarrow 7744$.

**Bài 4.** Số $4$ chữ số vừa chính phương vừa lập phương: $\overline{abcd} = x^2 = y^3 \Rightarrow y$ là số chính phương trong $[10, 21] \Rightarrow y = 16 \Rightarrow 4096$.

**Bài 5.** Số chính phương $4$ chữ số có chữ số cuối nguyên tố ($d = 5$), căn bậc hai $k$ ($32 \le k < 100$) tận cùng $5$ và có tổng chữ số là số chính phương $\Rightarrow k = 45 \Rightarrow 2025$.

**Bài 6.** Số $\overline{ab}$ thỏa $(\overline{ab})^2 = (a + b)^3 \Rightarrow \overline{ab} = t^3 \in \{27, 64\}$ và $a + b = l^2 \Rightarrow \overline{ab} = 27$.

## BÀI TẬP

1. Chứng minh các số sau là số chính phương: $A = \underbrace{11\dots 1}_{2n} + \underbrace{44\dots 4}_{n} + 1$; $B = \underbrace{11\dots 1}_{2n} + \underbrace{11\dots 1}_{n+1} + \underbrace{66\dots 6}_{n} + 8$; $C = \underbrace{44\dots 4}_{2n} + \underbrace{22\dots 2}_{n+1} + \underbrace{88\dots 8}_{n} + 7$.
2. Cho $5$ số chính phương có chữ số hàng chục khác nhau và hàng đơn vị đều là $6$. Chứng minh tổng các chữ số hàng chục là số chính phương.
3. Tìm $a$ để các số sau là số chính phương: a) $a^2 + a + 43$; b) $a^2 + 81$; c) $a^2 + 31a + 1984$.
4. Tìm $n \in \mathbb{N}$ để các số sau là số chính phương: a) $n^2 + 2014$; b) $(23 - n)(23 + n)$; c) $n^2 + 4n + 97$; d) $2^n + 15$.
5. Tìm số chính phương có $4$ chữ số biết thêm $3$ vào mỗi chữ số cũng được số chính phương.
6. Tìm số có $2$ chữ số sao cho tích của số đó với tổng các chữ số bằng tổng lập phương các chữ số của nó.
7. Tìm số chính phương $A$ có $4$ chữ số sao cho thêm $1$ vào mỗi chữ số của $A$ được số chính phương $B$.
8. Tìm $3$ số lẻ liên tiếp mà tổng các bình phương của chúng là số có $4$ chữ số giống nhau.
