---
layout: thtt_article
title: "Du lịch thế giới qua các bài toán hay (Bài 32 MEMO 2017 & Bài 34)"
slug: 14-du-lich-the-gioi-qua-cac-bai-toan-hay
section: "Du lịch thế giới qua các bài toán hay"
author: "Như Hoàng & Phạm Duy Khánh"
issue: 503
month: "05"
year: 2019
magazine_pages: "46"
pages: [48]
lang: vi
permalink: /thtt/503/14-du-lich-the-gioi-qua-cac-bai-toan-hay/
---

<figure class="thtt-fig">
<img src="{{ '/public/thtt/503/photos/header-du-lich-the-gioi.webp' | relative_url }}" alt="Tiêu đề mục Du lịch thế giới qua các bài toán hay">
</figure>

**Bài 32 (MEMO 2017).** *Xác định giá trị nhỏ nhất có thể của biểu thức $A = |2^m - 181^n|$ với $m$ và $n$ là các số nguyên dương.*

**Lời giải.** Ta có $181^2 = 32761$ và $2^{15} = 32768 \Rightarrow 2^{15} - 181^2 = 7$. Vì $2^m - 181^n$ lẻ nên $A$ là số lẻ dương; ta chứng minh $A \notin \{1, 3, 5\}$.

- Xét modulo $15$: $2^m \equiv 1, 2, 4, 8 \pmod{15}$ và $181^n \equiv 1 \pmod{15}$, suy ra $A \equiv 0, 1, 3, 7, 8, 12, 14 \pmod{15}$, do đó $A \neq 5$.
- Rõ ràng $m \ge 4$ nếu $A < 7$. Khi đó:
  - $2^m - 181^n = -1 \Rightarrow 2^m = 181^n - 1 \equiv 0 \pmod{3}$: vô lý.
  - $2^m - 181^n = 1 \Rightarrow 2^m = 181^n + 1 \equiv 2 \pmod{4}$: vô lý với $m \ge 2$.
  - $2^m - 181^n = -3 \Rightarrow 2^m = 181^n - 3 \equiv 2 \pmod{4}$: vô lý với $m \ge 2$.
  - $2^m - 181^n = 3 \Rightarrow 2^m = 181^n + 3 \equiv 4 \pmod{15} \Rightarrow m = 4k + 2$. Xét modulo $13$: $4 \cdot 3^k \equiv (-1)^n + 3 \pmod{13}$. Vì $4 \cdot 3^k \equiv 4, 12, 10 \pmod{13}$ còn $(-1)^n + 3 \equiv 2, 4 \pmod{13}$ nên $n = 2q$ chẵn. Khi đó $A = |2^{4k+2} - 181^{2q}| = |(2^{2k+1} - 181^q)(2^{2k+1} + 181^q)| \ge 183 > 3$.

Vậy $\min_{m, n \in \mathbb{N}^*} |2^m - 181^n| = 7$ khi $m = 15, n = 2$.
— *Như Hoàng (Hà Nội)*

## Bài tập đề nghị

**Bài 34.** *Cho các số dương $a, b, c$ thỏa mãn $a + b + c = 3$. Chứng minh rằng*

$$\frac{1}{a^2} + \frac{1}{b^2} + \frac{1}{c^2} \ge a^2 + b^2 + c^2.$$
— *Phạm Duy Khánh (GV THPT Quỳ Châu, Nghệ An)*
