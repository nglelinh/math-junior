---
layout: thtt_article
title: "Du lịch thế giới qua các bài toán hay — Giải bài toán 98 & Đề bài toán 100"
slug: "12-du-lich-the-gioi-qua-cac-bai-toan-hay-98"
section: "Du lịch thế giới qua các bài toán hay"
author: "Như Hoàng & Khánh Hữu"
issue: 570
month: 12
year: 2024
magazine_pages: "46"
lang: vi
permalink: /thtt/570/12-du-lich-the-gioi-qua-cac-bai-toan-hay-98/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/570/photos/sec-dulich.webp' | relative_url }}" alt="Chuyên mục Du lịch thế giới qua các bài toán hay">
</figure>

### Giải bài toán 98

**Bài toán 98** *(101 Problems in Algebra – T. Andreescu and Z. Feng).* *Cho $n$ là số nguyên dương. Xét dãy số $a_0, a_1, \dots, a_n$ với $a_0 = \frac{1}{2}$ và $a_k = a_{k-1} + \frac{a_{k-1}^2}{n},\; k = 1, 2, \dots, n$. Chứng minh rằng*
$$1 - \frac{1}{n} < a_n < 1.$$

**Lời giải.** Ta chứng minh mệnh đề mạnh hơn: Với $k = 1, 2, \dots, n$ thì
$$\frac{n + 1}{2n - k + 2} \stackrel{(**)}{<} a_k \stackrel{(*)}{<} \frac{n}{2n - k}.$$

Ta chứng minh bằng quy nạp.

**1. Chứng minh BĐT $(*)$ ở vế phải:**
- Với $k = 1$ thì dễ thấy:
  $$a_1 = \frac{1}{2} + \frac{1}{4n} = \frac{2n + 1}{4n} < \frac{n}{2n - 1}.$$
  Vậy $(*)$ đúng với $k = 1$.
- Giả sử $a_k < \frac{n}{2n - k}$ với số nguyên dương $k < n$. Khi đó:
  $$a_{k+1} = \frac{a_k}{n}(n + a_k) < \frac{1}{2n - k}\left(n + \frac{n}{2n - k}\right) = \frac{n(2n - k + 1)}{(2n - k)^2} < \frac{n}{2n - k - 1}$$
  (vì $(2n - k)^2 > (2n - k)^2 - 1 = (2n - k - 1)(2n - k + 1)$).

Như vậy $(*)$ đúng với mọi $k = 1, 2, \dots, n$. Đặc biệt, với $k = n$ thì $(*) \Leftrightarrow a_n < \frac{n}{2n - n} = 1$.

**2. Chứng minh BĐT $(**)$ ở vế trái:**
- Với $k = 1$ thì ta có:
  $$a_1 = \frac{2n + 1}{4n} > \frac{n + 1}{2n + 1}.$$
  Vậy $(**)$ đúng với $k = 1$.
- Giả sử $a_k > \frac{n + 1}{2n - k + 2}$ với số nguyên dương $k < n$. Khi đó:
  $$a_{k+1} = a_k + \frac{a_k^2}{n} > \frac{n + 1}{2n - k + 2} + \frac{(n + 1)^2}{n(2n - k + 2)^2}.$$
  Vậy:
  $$\begin{aligned}
  a_{k+1} - \frac{n + 1}{2n - k + 1} &> -\frac{n + 1}{(2n - k + 1)(2n - k + 2)} + \frac{(n + 1)^2}{n(2n - k + 2)^2} \\
  &= \frac{n + 1}{(2n - k + 2)^2}\left[\frac{n + 1}{n} - \frac{2n - k + 2}{2n - k + 1}\right] \\
  &= \frac{n + 1}{(2n - k + 2)^2}\left[\frac{1}{n} - \frac{1}{2n - k + 1}\right] > 0.
  \end{aligned}$$

Như vậy $(**)$ đúng với mọi $k = 1, 2, \dots, n$. Đặc biệt, với $k = n$ thì
$$(**) \Leftrightarrow a_n > \frac{n + 1}{n + 2} = 1 - \frac{1}{n + 2} > 1 - \frac{1}{n}.$$

**Nhận xét.** Rất tiếc là không có bạn nào giải được bài này.

*Như Hoàng*

---

### Bài tập đề nghị — Bài toán 100

*Bạn đọc hãy gửi lời giải về Tòa soạn TH&TT trước ngày 31/1/2025.*

**Bài toán 100.** *Cho tam giác đều $ABC$ cạnh bằng $1$. Gọi $O$ là tâm của tam giác. $M$ là điểm di động trên cạnh $AB$, $MO$ cắt $AC$ tại $N$. Chứng minh*
$$\frac{\sqrt{3}}{9} \le S_{\triangle AMN} \le \frac{\sqrt{3}}{8}.$$

*Khánh Hữu (Hà Nội)*
