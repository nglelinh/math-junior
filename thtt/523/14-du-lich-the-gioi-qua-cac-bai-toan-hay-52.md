---
layout: thtt_article
title: "Du lịch thế giới qua các bài toán hay — Bài toán 52 & Bài toán 54"
slug: "14-du-lich-the-gioi-qua-cac-bai-toan-hay-52"
section: "Du lịch thế giới qua các bài toán hay"
author: "Như Hoàng & Khánh Hữu"
issue: 523
month: 1
year: 2021
magazine_pages: "46"
pages: "46"
lang: vi
permalink: /thtt/523/14-du-lich-the-gioi-qua-cac-bai-toan-hay-52/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/523/photos/sec-du-lich.webp' | relative_url }}" alt="Chuyên mục Du lịch thế giới qua các bài toán hay">
</figure>

## Bài toán 52 *(Moscow Mathematical Olympiad)*

*Chứng minh rằng với các số thực $a_1, a_2, \dots, a_n$ tùy ý, bất đẳng thức sau luôn đúng*
$$\sqrt{a_1^2 + (1 - a_2)^2} + \sqrt{a_2^2 + (1 - a_3)^2} + \dots + \sqrt{a_{n-1}^2 + (1 - a_n)^2} + \sqrt{a_n^2 + (1 - a_1)^2} \ge \frac{n\sqrt{2}}{2}.$$
*Dấu đẳng thức xảy ra khi nào?*

**Lời giải.** Xét hai trường hợp:

- **$n$ là số chẵn.** Dựng đường gấp khúc nối các điểm $A_1, A_2, \dots, A_n, A_{n+1}, A_{n+2}$ sao cho $A_1 A_2, A_2 A_3, \dots, A_{n+1} A_{n+2}$ có độ dài bằng đơn vị và liên tiếp vuông góc với nhau (như hình vẽ với $n = 4$).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/523/figures/fig-14-1.svg' | relative_url }}" alt="Đường gấp khúc minh họa Bài toán 52 với n = 4">
</figure>

Trên mỗi đoạn $A_i A_{i+1}$ hoặc trên $A_i A_{i+1}$ kéo dài ($i = 1, \dots, n+1$) ta lấy $B_i$ sao cho $B_i A_{i+1} = a_i$ (ta giả sử $a_{n+1} = a_1$, nghĩa là chọn $B_{n+1}$ sao cho $B_{n+1} A_{n+2} = a_1$); $B_i$ phía trái (hoặc phía dưới) của điểm $A_{i+1}$ nếu $a_i > 0$ và $B_i$ phía phải (hoặc phía trên) của điểm $A_{i+1}$ nếu $a_i < 0$. Trong hình vẽ thì $0 < a_1 < 1$, $0 < a_2 < 1$, $a_3 > 1$, $a_4 < 0$. Nối các điểm $B_i$ lập nên đường gấp khúc $B_1 B_2 \dots B_{n+1}$. Theo định lý Pythagore ta có:
$$B_i B_{i+1} = \sqrt{B_i A_{i+1}^2 + B_{i+1} A_{i+1}^2}.$$

Vì $B_i A_{i+1} = a_i$ và $B_{i+1} A_{i+1} = |1 - a_{i+1}|$ nên $B_i B_{i+1} = \sqrt{a_i^2 + (1 - a_{i+1})^2}$.

Do đó tổng $\sqrt{a_1^2 + (1 - a_2)^2} + \sqrt{a_2^2 + (1 - a_3)^2} + \dots + \sqrt{a_{n-1}^2 + (1 - a_n)^2} + \sqrt{a_n^2 + (1 - a_1)^2}$ bằng độ dài của đường gấp khúc $B_1 B_2 \dots B_{n+1}$. Hiển nhiên rằng độ dài của đường gấp khúc $B_1 B_2 \dots B_{n+1}$ không nhỏ hơn độ dài của đoạn $B_1 B_{n+1}$. Ta tìm độ dài của đoạn $B_1 B_{n+1}$ này.

Ta dựng tam giác vuông $B_1 C B_{n+1}$ (như hình vẽ). Khi đó:
$$B_1 C = A_2 A_3 + A_4 A_5 + \dots + A_n A_{n+1} = \frac{n}{2}$$
và
$$C B_{n+1} = A_1 A_2 + A_3 A_4 + \dots + A_{n-1} A_n = \frac{n}{2}$$
(với $A_1 B_1 = A_{n+1} B_{n+1} = |1 - a_1|$). Suy ra:
$$B_1 B_{n+1} = \sqrt{(B_1 C)^2 + (C B_{n+1})^2} = \sqrt{\left(\frac{n}{2}\right)^2 + \left(\frac{n}{2}\right)^2} = \frac{n\sqrt{2}}{2}.$$

Đẳng thức xảy ra khi các điểm $B_2, B_3, \dots, B_n$ nằm trên đoạn thẳng $B_1 B_{n+1}$, điều này nghĩa là $B_i$ phải trùng với giao điểm của các đoạn thẳng $A_i A_{i+1}$ với $B_1 B_{n+1}$. Vì đoạn $B_1 B_{n+1}$ lập một góc $45^\circ$ với $B_1 C$ ($B_1 C = C B_{n+1}$) nên
$$B_1 A_2 = A_2 B_2 = B_3 A_4 = \dots = B_{n-1} A_n = A_n B_n,$$
nghĩa là $a_1 = 1 - a_2 = a_3 = 1 - a_4 = \dots = a_{n-1} = 1 - a_n$. Vậy với $n$ chẵn thì $a_1 = a_3 = \dots = a_{n-1} = a$; $a_2 = a_4 = \dots = a_n = 1 - a$, ở đó $a$ là số tùy ý.

- **$n$ là số lẻ.** Đặt $a_{n+1} = a_1, a_{n+2} = a_2, \dots, a_{2n} = a_n$ và xét tổng
$$\sqrt{a_1^2 + (1 - a_2)^2} + \sqrt{a_2^2 + (1 - a_3)^2} + \dots + \sqrt{a_{2n-1}^2 + (1 - a_{2n})^2} + \sqrt{a_{2n}^2 + (1 - a_1)^2}.$$

Tổng này bằng $2$ lần tổng $\sqrt{a_1^2 + (1 - a_2)^2} + \sqrt{a_2^2 + (1 - a_3)^2} + \dots + \sqrt{a_{n-1}^2 + (1 - a_n)^2} + \sqrt{a_n^2 + (1 - a_1)^2}$. Tuy nhiên tổng thứ nhất không nhỏ hơn $\dfrac{2n\sqrt{2}}{2}$. Suy ra
$$\sqrt{a_1^2 + (1 - a_2)^2} + \sqrt{a_2^2 + (1 - a_3)^2} + \dots + \sqrt{a_{n-1}^2 + (1 - a_n)^2} + \sqrt{a_n^2 + (1 - a_1)^2} \ge \frac{n\sqrt{2}}{2}.$$

Đẳng thức xảy ra khi $a_1 = a_2 = \dots = a_n = \dfrac{1}{2}$.

*Nhận xét.* Rất tiếc là không có bạn nào giải bài này.

— **Như Hoàng** *(Hà Nội)*

## Bài tập đề nghị — Bài toán 54

*Chứng minh rằng với $x, y, z$ là các số thực dương thỏa mãn $x + y + z = 1$ thì ta có bất đẳng thức:*
$$\frac{1 + x}{1 - x} + \frac{1 + y}{1 - y} + \frac{1 + z}{1 - z} \le \frac{2x}{y} + \frac{2y}{z} + \frac{2z}{x}.$$

— **Khánh Hữu** *(Hà Nội)*
