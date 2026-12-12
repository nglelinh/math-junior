---
layout: thtt_article
title: "Du lịch thế giới qua các bài toán hay (Giải bài toán 96 – Đề bài toán 98)"
slug: "du-lich-the-gioi-qua-cac-bai-toan-hay-96-98"
section: "Du lịch thế giới qua các bài toán hay"
author: "Như Hoàng – Khánh Hữu"
issue: 568
month: 10
year: 2024
magazine_pages: "46, 45"
pages: "46, 45"
lang: vi
permalink: /thtt/568/du-lich-the-gioi-qua-cac-bai-toan-hay-96-98/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/568/photos/sec-du-lich.webp' | relative_url }}" alt="Chuyên mục Du lịch thế giới qua các bài toán hay">
</figure>

## Giải bài toán 96

**BÀI TOÁN 96 (AIME, 1988).** *Tìm tất cả các cặp số nguyên $(a; b)$ sao cho đa thức $ax^{17} + bx^{16} + 1$ chia hết cho đa thức $x^2 - x - 1$.*

### Cách 1
Gọi $p$ và $q$ là hai nghiệm của $x^2 - x - 1 = 0$. Theo định lý Viète: $p + q = 1$, $pq = -1$. Vì $ax^{17} + bx^{16} + 1$ chia hết cho $x^2 - x - 1$ nên:
$$\begin{cases} ap^{17} + bp^{16} = -1 \\ aq^{17} + bq^{16} = -1. \end{cases}$$
Nhân phương trình đầu với $q^{16}$, phương trình hai với $p^{16}$ và dùng $(pq)^{16} = 1$:
$$\begin{cases} ap + b = -q^{16} \\ aq + b = -p^{16} \end{cases} \quad (1).$$
Suy ra:
$$a = \frac{p^{16} - q^{16} }{p - q} = (p^8 + q^8)(p^4 + q^4)(p^2 + q^2)(p + q).$$
Ta tính lần lượt: $p + q = 1$; $p^2 + q^2 = (p + q)^2 - 2pq = 3$; $p^4 + q^4 = 9 - 2 = 7$; $p^8 + q^8 = 49 - 2 = 47$. Do đó:
$$a = 47 \cdot 7 \cdot 3 \cdot 1 = 987.$$

Tương tự, khử $a$ trong $(1)$ ta được:
$$-b = \frac{p^{17} - q^{17} }{p - q} = p^{16} + p^{15}q + \dots + q^{16} = (p^{16} + q^{16}) - (p^{14} + q^{14}) + (p^{12} + q^{12}) - \dots - (p^2 + q^2) + 1.$$
Đặt $k_{2n} = p^{2n} + q^{2n}$ ($n \ge 1$). Ta có $k_2 = 3$, $k_4 = 7$ và $k_{2n + 4} = 3k_{2n + 2} - k_{2n}$, suy ra $k_6 = 18$, $k_8 = 47$, $k_{10} = 123$, $k_{12} = 322$, $k_{14} = 843$, $k_{16} = 2207$. Vậy:
$$-b = 2207 - 843 + 322 - 123 + 47 - 18 + 7 - 3 + 1 = 1597 \Rightarrow b = -1597.$$
Do đó $(a; b) = (987; -1597)$.

### Cách 2
Viết $ax^{17} + bx^{16} + 1 = (c_{15}x^{15} - c_{14}x^{14} + \dots + c_1 x - c_0)(x^2 - x - 1)$. Đồng nhất hệ số:
- $x^0$: $c_0 = 1$,
- $x^1$: $c_0 - c_1 = 0 \Rightarrow c_1 = 1$,
- $x^2$: $-c_0 - c_1 + c_2 = 0 \Rightarrow c_2 = 2$,
- $x^k$ ($3 \le k \le 15$): $-c_{k - 2} - c_{k - 1} + c_k = 0$.

Do đó với $k \le 15$ thì $c_k = F_{k + 1}$ (số Fibonacci). Vì vậy $a = c_{15} = F_{16} = 987$ và $b = -c_{14} - c_{15} = -F_{17} = -1597$.

*Nhận xét.* Kết hợp hai cách giải ta thu được hệ thức $k_{2n} = F_{2n - 1} + F_{2n + 1}$ và $F_{2n + 1} = k_{2n} - k_{2n - 2} + k_{2n - 4} - \dots + (-1)^{n - 1}k_2 + (-1)^n$. Rất tiếc Tòa soạn không nhận được lời giải nào cho bài toán này.
— **Như Hoàng**

## Bài tập đề nghị — Bài toán 98

*(Bạn đọc gửi lời giải về Tòa soạn TH&TT trước ngày 30/11/2024.)*

**BÀI TOÁN 98.** *Cho dãy số $a_0, a_1, \dots, a_n$ với $a_0 = \dfrac{1}{2}$ và $a_k = a_{k - 1} + \dfrac{a_{k - 1}^2}{n}$, $k = 1, 2, \dots, n$. Chứng minh rằng*
$$1 - \frac{1}{n} < a_n < 1.$$
— **Khánh Hữu** *(Hà Nội)*
