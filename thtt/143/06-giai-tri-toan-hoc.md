---
layout: thtt_article
title: "Giải đáp bài «Bảng nhảy m bậc k»"
slug: "06-giai-tri-toan-hoc"
section: "Giải trí toán học"
author: "N. X. H."
issue: 143
month: "5–6"
year: 1985
magazine_pages: "13"
lang: vi
permalink: /thtt/143/06-giai-tri-toan-hoc/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/143/photos/giai-tri-toan-hoc.webp' | relative_url }}" alt="Minh họa tiêu đề chuyên mục Giải trí toán học">
</figure>

## Giải đáp bài BẢNG NHẢY $m$ BẬC $k$

Nếu $n \le k$ thì ta viết bình thường.

Nếu $n > k$ thì ta viết dãy số nguyên liên tiếp bắt đầu bằng số $1 - m$, kết thúc bằng số $n$ và nhớ bỏ qua (không viết) $m$ số là $n - k - m + 1$, $n - k - m + 2, \dots, n - k$. Cụ thể là sau khi viết dãy

$$1 - m,\; 1 - m + 1, \dots,\; 0, \dots,\; n - k - m,\; n - k + 1, \dots,\; n$$

ta sẽ nhận được dãy $1, 2, \dots, n$. Vì kể từ số $k - m + 1$ trở đi, các số $1 - m,\; 1 - m + 1, \dots,\; n - k - m$ sẽ lần lượt tự động nhảy thêm $m$ đơn vị để trở thành dãy con $1, 2, \dots, n - k$. Còn các số $n - k + 1, \dots, n$ thì vẫn chưa kịp nhảy vì $n - (n - k + 1) = k - 1 < k$.

*Thí dụ*, với $k = 4$, $m = 3$, $n = 13$ thì sau khi viết dãy:

$$-2,\; -1,\; 0,\; 1,\; 2,\; 3,\; 4,\; 5,\; 6,\; 10,\; 11,\; 12,\; 13$$

ta sẽ thấy trên bảng xuất hiện dãy:

$$1,\; 2,\; 3,\; 4,\; 5,\; 6,\; 7,\; 8,\; 9,\; 10,\; 11,\; 12,\; 13.$$

*N. X. H.*
