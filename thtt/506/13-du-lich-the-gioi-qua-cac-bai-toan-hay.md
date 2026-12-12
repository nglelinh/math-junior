---
layout: thtt_article
title: "Du lịch thế giới qua các bài toán hay (Bài 35 – IMO 2012 & Bài 37)"
slug: 13-du-lich-the-gioi-qua-cac-bai-toan-hay
section: "Du lịch thế giới qua các bài toán hay"
author: "Như Hoàng, Ngô Văn Thái"
issue: 506
month: "08"
year: 2019
magazine_pages: "46"
pages: [49]
lang: vi
permalink: /thtt/506/13-du-lich-the-gioi-qua-cac-bai-toan-hay/
---

<figure class="thtt-fig">
<img src="{{ '/public/thtt/506/photos/header-du-lich-the-gioi.webp' | relative_url }}" alt="Mục Du lịch thế giới qua các bài toán hay">
</figure>

## Giải Bài 35 (IMO 2012)

*(Đề bài đăng ở TH&TT số 504, tháng 6/2019.)*

*Cho $a_2, a_3, \ldots, a_n$ là $n - 1$ số thực dương thỏa mãn $a_2 a_3 \cdots a_n = 1$. Chứng minh rằng*

$$(1 + a_2)^2 (1 + a_3)^3 \cdots (1 + a_n)^n > n^n.$$

**Lời giải.** Áp dụng bất đẳng thức Cauchy cho $2, 3, \ldots, n$ số thực dương ta có:

$$\begin{aligned}
1 + a_2 &\ge 2\sqrt{1 \cdot a_2} \Rightarrow (1 + a_2)^2 \ge 2^2 \cdot a_2, \\
1 + a_3 &= \frac{1}{2} + \frac{1}{2} + a_3 \ge 3\sqrt[3]{\frac{1}{2^2} \cdot a_3} \Rightarrow (1 + a_3)^3 \ge 3^3 \cdot \frac{1}{2^2} \cdot a_3, \\
1 + a_4 &= \frac{1}{3} + \frac{1}{3} + \frac{1}{3} + a_4 \ge 4\sqrt[4]{\frac{1}{3^3} \cdot a_4} \Rightarrow (1 + a_4)^4 \ge 4^4 \cdot \frac{1}{3^3} \cdot a_4, \\
&\;\;\vdots \\
1 + a_n &= \underbrace{\frac{1}{n - 1} + \cdots + \frac{1}{n - 1}}_{n - 1} + a_n \ge n\sqrt[n]{\frac{1}{(n - 1)^{n-1}} \cdot a_n} \Rightarrow (1 + a_n)^n \ge n^n \cdot \frac{1}{(n - 1)^{n-1}} \cdot a_n.
\end{aligned}$$

Nhân theo vế các bất đẳng thức cùng chiều trên:

$$(1 + a_2)^2 (1 + a_3)^3 \cdots (1 + a_n)^n \ge \frac{2^2 \cdot 3^3 \cdot 4^4 \cdots n^n}{2^2 \cdot 3^3 \cdots (n - 1)^{n-1}} \cdot a_2 a_3 \cdots a_n = n^n \cdot 1 = n^n. \qquad (1)$$

Dấu "$=$" xảy ra khi $a_2 = 1, a_3 = \dfrac{1}{2}, \ldots, a_n = \dfrac{1}{n - 1}$ và $a_2 a_3 \cdots a_n = 1 \Rightarrow \dfrac{1}{2 \cdot 3 \cdots (n - 1)} = 1$ (vô lí với $n \ge 3$). Do đó dấu "$=$" không xảy ra, suy ra $(1 + a_2)^2 (1 + a_3)^3 \cdots (1 + a_n)^n > n^n$. $\square$

*Nhận xét.*
1. Dùng phương pháp hàm số: với mỗi $k \ge 2$, xét $f_k(x) = \dfrac{(x + 1)^k}{x}$ trên $(0; +\infty)$, có $f_k'(x) = \dfrac{(x + 1)^{k-1}[(k - 1)x - 1]}{x^2}$, đạt cực tiểu tại $x = \dfrac{1}{k - 1}$ với giá trị $\dfrac{k^k}{(k - 1)^{k-1}}$. Nhân theo vế cho $k = 2, \ldots, n$ ta cũng thu được đpcm.
2. Có hai bạn làm đúng bài này: *Phan Trung Kiên* (9A3, THCS Lê Quang Cường, TP. Bà Rịa, Bà Rịa – Vũng Tàu) và *Trương Quang An* (Tư Nghĩa, Quảng Ngãi).

*NHƯ HOÀNG (Hà Nội)*

*Đính chính:* Trong số 505 (T7.2019), mục *Du lịch thế giới qua các bài toán hay*, có đăng lời giải thứ hai cho bài 34 của bạn T. Q. An, tuy nhiên lời giải này không thật chính xác. Thành thật xin lỗi bạn đọc. (*TH&TT*)

## Bài tập đề nghị – Bài 37

*(Bạn đọc hãy gửi lời giải về Tòa soạn TH&TT trước ngày 30/9/2019.)*

Cho $\begin{cases} a_i > 0,\; b_i > 0,\; \forall i = \overline{1, n} \\ \sum_{i=1}^n a_i = \sum_{i=1}^n b_i. \end{cases}$ Chứng minh rằng

$$\sum_{i=1}^n \frac{a_i^2}{a_i + b_i} \ge \frac{1}{2}\sum_{i=1}^n a_i.$$

*NGÔ VĂN THÁI (GV THPT Phạm Quang Thẩm, Vũ Thư, Thái Bình)*
