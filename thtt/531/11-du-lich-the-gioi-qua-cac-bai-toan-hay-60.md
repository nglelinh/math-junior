---
layout: thtt_article
title: "Du lịch thế giới qua các bài toán hay — Giải bài toán 60 & Đề bài toán 62"
slug: "11-du-lich-the-gioi-qua-cac-bai-toan-hay-60"
section: "Du lịch thế giới qua các bài toán hay"
author: "Như Hoàng & Khánh Hữu"
issue: 531
month: 9
year: 2021
magazine_pages: "46"
pages: "46"
lang: vi
permalink: /thtt/531/11-du-lich-the-gioi-qua-cac-bai-toan-hay-60/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/531/photos/sec-du-lich.webp' | relative_url }}" alt="Chuyên mục Du lịch thế giới qua các bài toán hay">
</figure>

## Giải Bài toán 60

**Bài toán 60 (Bài 3, 43rd IMO, 2002).** *Tìm tất cả các cặp số nguyên dương $(m; n)$ với $m, n \ge 3$ để tồn tại vô hạn các số nguyên dương $x$ sao cho $\dfrac{x^m + x - 1}{x^n + x^2 - 1}$ là một số nguyên.*

**Lời giải.**

**Cách 1.** Hiển nhiên $m > n$. Gọi $q(x), r(x)$ là các đa thức có hệ số nguyên và $\deg(r(x)) < n$ sao cho $x^m + x - 1 = q(x)(x^n + x^2 - 1) + r(x)$.

Khi đó $x^n + x^2 - 1$ chia hết $r(x)$ với vô hạn các số nguyên dương $x$. Nhưng với $x$ đủ lớn thì $x^n + x^2 - 1 > \lvert r(x) \rvert$ (vì $\deg(r(x)) < n$). Do đó $r(x) = 0$. Vậy
$$x^m + x - 1 = q(x)(x^n + x^2 - 1),$$
ở đây $q(x) = x^{m-n} + a_{m-n-1}x^{m-n-1} + \dots + a_0$.

Ta có $x^m + x - 1 = x^{m-n}(x^n + x^2 - 1) + (1 - x)(x^{m-n+1} + x^{m-n} - 1)$, do đó $x^n + x^2 - 1$ phải chia hết $x^{m-n+1} + x^{m-n} - 1$. Vì vậy, đặc biệt, với $m \ge 2n - 1$ thì $x^n + x^2 - 1$ phải chia hết
$$(x^{m-n+1} + x^{m-n} - 1) - x^{m-2n+1}(x^n + x^2 - 1) = x^{m-n} - x^{m-2n+3} + x^{m-2n+1} - 1 \quad (*).$$
Ta có thể viết $(*)$ thành
$$x^{m-2n+3}(x^{n-3} - 1) + (x^{m-(2n-1)} - 1),$$
biểu thức này âm với mọi $x \in (0; 1)$, trừ khi $n - 3 = 0$ và $m - (2n - 1) = 0$. Như vậy, trừ khi $n = 3, m = 5$ thì $(*)$ không có nghiệm thuộc khoảng $(0; 1)$. Thế nhưng $x^n + x^2 - 1$ (ước của $(*)$) lại có nghiệm trong khoảng $(0; 1)$ bởi vì nó nhận giá trị $-1$ tại $x = 0$ và $1$ tại $x = 1$. Vậy ta phải có $m = 5,\ n = 3$. Dễ thấy các giá trị $m = 5, n = 3$ thỏa mãn đầu bài.

**Cách 2.** Tiến hành như cách 1 cho tới $(*)$.
- Nếu $m = 2n - 1$ thì $(*)$ trở thành $x^{n-1} - x^2$. Lúc đó nếu $n = 3$ thì $(*) = 0$ và ta tìm được $m = 5, n = 3$ thỏa mãn đề bài. Khi $n > 3$, ta viết $x^{n-1} - x^2 = x^2(x^{n-3} - 1)$. Đa thức này không có nghiệm trong khoảng $(0; 1)$ trong khi $x^n + x^2 - 1$ lại có nghiệm trong khoảng $(0; 1)$, do đó $x^n + x^2 - 1$ không thể là ước của $(*)$.
- Nếu $m > 2n - 1$, thì $(*)$ có thể viết thành:
  $$(x - 1)\left(x^{m-n+1} + x^{m-n-2} + \dots + x^{m-2n+3} + x^{m-2n} + x^{m-2n+1} + \dots + 1\right).$$
  Như trên, đa thức này vô nghiệm trong khoảng $(0; 1)$ mà $x^n + x^2 - 1$ lại có nghiệm trong khoảng $(0; 1)$, nên $x^n + x^2 - 1$ không thể là ước của $(*)$.

Tóm lại ta chỉ tìm được $m = 5,\ n = 3$ thỏa mãn đề bài.

*Nhận xét.* Các bạn Trần Văn Quân (Hưng Yên) và Nguyễn Thị Mỹ Lệ (Thừa Thiên Huế) cũng đưa ra cách giải tương tự như trên. — *NHƯ HOÀNG*

## Bài tập đề nghị — Bài toán 62

Bạn đọc hãy gửi lời giải về Tòa soạn TH&TT trước ngày 30.10.2021.

**Bài toán 62.** *Cho $a, b$ là hai số nguyên dương sao cho $ab + 1$ chia hết $a^2 + b^2$. Chứng minh rằng $\dfrac{a^2 + b^2}{ab + 1}$ là một số chính phương.*

*KHÁNH HỮU (Hà Nội)*
