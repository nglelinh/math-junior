---
layout: thtt_article
title: "Du lịch thế giới qua các bài toán hay (Bài 39 – APMO 2005 & Bài 41)"
issue: 510
volume: 56
month: "12"
year: 2019
section: "Du lịch thế giới qua các bài toán hay"
author: "Như Hoàng, Nguyễn Hữu"
pages: "46"
permalink: /thtt/510/du-lich-the-gioi-qua-cac-bai-toan-hay/
lang: vi
---

<figure class="thtt-fig thtt-fig-banner">
  <img src="{{ '/public/thtt/510/photos/header-du-lich-the-gioi.webp' | relative_url }}" alt="Mục Du lịch thế giới qua các bài toán hay">
</figure>

### Lời giải Bài 39 (APMO 2005)

*Như Hoàng* (Hà Nội) phụ trách

**Đề bài.** Cho các số thực dương $a, b, c$ thỏa mãn $abc = 8$. Chứng minh rằng:
$$\frac{a^2}{\sqrt{(1 + a^3)(1 + b^3)}} + \frac{b^2}{\sqrt{(1 + b^3)(1 + c^3)}} + \frac{c^2}{\sqrt{(1 + c^3)(1 + a^3)}} \ge \frac{4}{3}.$$

**Lời giải.** Với mọi $x > 0$, ta có $1 - x + x^2 > 0$. Áp dụng bất đẳng thức AM–GM:
$$\sqrt{1 + x^3} = \sqrt{(1 + x)(1 - x + x^2)} \le \frac{(1 + x) + (1 - x + x^2)}{2} = \frac{2 + x^2}{2}. \tag{1}$$
Đẳng thức xảy ra khi và chỉ khi $x = 2$. Áp dụng $(1)$ cho các mẫu thức của vế trái (kí hiệu là $A$):
$$A \ge \frac{4a^2}{(2 + a^2)(2 + b^2)} + \frac{4b^2}{(2 + b^2)(2 + c^2)} + \frac{4c^2}{(2 + c^2)(2 + a^2)}.$$
Ta chỉ cần chứng minh:
$$\frac{a^2}{(2 + a^2)(2 + b^2)} + \frac{b^2}{(2 + b^2)(2 + c^2)} + \frac{c^2}{(2 + c^2)(2 + a^2)} \ge \frac{1}{3}.$$
Quy đồng mẫu số và rút gọn, bất đẳng thức tương đương:
$$3\big[a^2(2 + c^2) + b^2(2 + a^2) + c^2(2 + b^2)\big] \ge (2 + a^2)(2 + b^2)(2 + c^2)$$
$$\iff (a^2b^2 + b^2c^2 + c^2a^2) + 2(a^2 + b^2 + c^2) \ge 8 + (abc)^2 = 72.$$
Bất đẳng thức cuối đúng vì theo AM–GM với $abc = 8$:
$$a^2b^2 + b^2c^2 + c^2a^2 \ge 3\sqrt[3]{(abc)^4} = 48, \qquad 2(a^2 + b^2 + c^2) \ge 6\sqrt[3]{(abc)^2} = 24,$$
cộng lại được vế trái $\ge 48 + 24 = 72$. Đẳng thức xảy ra khi và chỉ khi $a = b = c = 2$.

### Bài tập đề nghị

*Nguyễn Hữu* (Hà Nội)

**Bài 41.** Với mọi số nguyên $n \ge 6$, chứng minh rằng:
$$\sum_{k=1}^{n-1} \frac{n}{n - k} \cdot \frac{1}{2^{k-1}} \le \frac{16}{5}.$$
