---
layout: thtt_article
title: "Du lịch thế giới qua các bài toán hay (Giải bài toán 98 – Đề bài toán 100)"
slug: "du-lich-the-gioi-qua-cac-bai-toan-hay-98-100"
section: "Du lịch thế giới qua các bài toán hay"
author: "Như Hoàng – Khánh Hữu"
issue: 570
month: 12
year: 2024
magazine_pages: "46"
pages: "46"
lang: vi
permalink: /thtt/570/du-lich-the-gioi-qua-cac-bai-toan-hay-98-100/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/570/photos/sec-du-lich.webp' | relative_url }}" alt="Chuyên mục Du lịch thế giới qua các bài toán hay">
</figure>

### Bài toán 98
*(101 Problems in Algebra — T. Andreescu and Z. Feng)*

*Cho $n$ là số nguyên dương. Xét dãy số $a_0, a_1, \ldots, a_n$ với $a_0 = \dfrac{1}{2}$ và $a_k = a_{k-1} + \dfrac{a_{k-1}^2}{n},\ k = 1, 2, \ldots, n$. Chứng minh rằng:*
$$1 - \frac{1}{n} < a_n < 1.$$

**Lời giải.** Ta chứng minh mệnh đề mạnh hơn: Với $k = 1, 2, \ldots, n$ thì
$$\frac{n + 1}{2n - k + 2} < a_k < \frac{n}{2n - k}.$$
Ta chứng minh bằng quy nạp:
- **Vế phải ($*$):** Với $k = 1$, $a_1 = \dfrac{1}{2} + \dfrac{1}{4n} = \dfrac{2n + 1}{4n} < \dfrac{n}{2n - 1}$. Giả sử $a_k < \dfrac{n}{2n - k}$ với $k < n$, khi đó:
  $$a_{k+1} = \frac{a_k}{n}(n + a_k) < \frac{1}{2n - k}\left(n + \frac{n}{2n - k}\right) = \frac{n(2n - k + 1)}{(2n - k)^2} < \frac{n}{2n - k - 1}$$
  (vì $(2n - k)^2 > (2n - k)^2 - 1 = (2n - k - 1)(2n - k + 1)$). Đặc biệt với $k = n$ ta được $a_n < \dfrac{n}{2n - n} = 1$.
- **Vế trái ($**$):** Với $k = 1$, $a_1 = \dfrac{2n + 1}{4n} > \dfrac{n + 1}{2n + 1}$. Giả sử $a_k > \dfrac{n + 1}{2n - k + 2}$ với $k < n$, khi đó:
  $$a_{k+1} = a_k + \frac{a_k^2}{n} > \frac{n + 1}{2n - k + 2} + \frac{(n + 1)^2}{n(2n - k + 2)^2}.$$
  Vậy:
  $$a_{k+1} - \frac{n + 1}{2n - k + 1} > -\frac{n + 1}{(2n - k + 1)(2n - k + 2)} + \frac{(n + 1)^2}{n(2n - k + 2)^2}$$
  $$= \frac{n + 1}{(2n - k + 2)^2}\left[\frac{n + 1}{n} - \frac{2n - k + 2}{2n - k + 1}\right] = \frac{n + 1}{(2n - k + 2)^2}\left[\frac{1}{n} - \frac{1}{2n - k + 1}\right] > 0.$$
  Đặc biệt với $k = n$ ta có $a_n > \dfrac{n + 1}{n + 2} = 1 - \dfrac{1}{n + 2} > 1 - \dfrac{1}{n}$.

*Nhận xét.* Rất tiếc là không có bạn nào giải được bài này. *— Như Hoàng*

---

### Bài tập đề nghị — Bài toán 100
*Bạn đọc hãy gửi lời giải về Tòa soạn TH&TT trước ngày 31/1/2025.*

**Bài toán 100.** Cho tam giác đều $ABC$ cạnh bằng $1$. Gọi $O$ là tâm của tam giác. $M$ là điểm di động trên cạnh $AB$, $MO$ cắt $AC$ tại $N$. Chứng minh:
$$\frac{\sqrt{3} }{9} \le S_{\triangle AMN} \le \frac{\sqrt{3} }{8}.$$

*— Khánh Hữu (Hà Nội)*
