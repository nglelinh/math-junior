---
layout: thtt_article
title: "Bạn đọc trao đổi — Về dấu bằng trong Định lý Davenport"
slug: 15-ban-doc-trao-doi
section: "Bạn đọc trao đổi"
author: "Phan Thế Hải (GV Cao đẳng Sư phạm Bà Rịa – Vũng Tàu)"
issue: 491
month: "05"
year: 2018
magazine_pages: "46"
pages: [48]
lang: vi
permalink: /thtt/491/15-ban-doc-trao-doi/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/491/photos/header-ban-doc-trao-doi.webp' | relative_url }}" alt="Chuyên mục Bạn đọc trao đổi">
</figure>

Trong tạp chí TH&TT Số 490, tháng 04 năm 2018, tại chuyên mục *"Bạn có biết"* có bài viết về một mối liên hệ giữa các đa thức. Định lý Davenport đặc biệt gây ấn tượng mạnh vì nó cho ta một mối quan hệ đẹp về bậc của 2 đa thức nguyên tố cùng nhau:

**Định lý Davenport.** *Giả sử $f(t)$ và $g(t)$ là các đa thức nguyên tố cùng nhau có bậc khác $0$. Khi đó ta có*

$$\deg(f^3 - g^2) \ge \frac{1}{2}\deg f + 1.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/491/photos/photo-harold-davenport.webp' | relative_url }}" alt="Nhà toán học Anh Harold Davenport (1907–1969)">
  <figcaption>Nhà toán học Anh Harold Davenport (1907–1969)</figcaption>
</figure>

Trong rất nhiều tài liệu viết về định lý này, khi chỉ ra dấu bằng, hầu hết các bài viết đều trích dẫn cặp đa thức khá cồng kềnh:

$$\begin{cases} f(t) = t^6 + 4t^4 + 10t^2 + 6 \\ g(t) = t^9 + 6t^7 + 21t^5 + 35t^3 + \dfrac{63}{2}t. \end{cases}$$

Tuy nhiên, ta có thể thay thế bằng một ví dụ đơn giản hơn nhiều: chọn cặp đa thức

$$\begin{cases} f(t) = t^2 + 2 \\ g(t) = t^3 + 3t. \end{cases}$$

Khi đó $f^3 - g^2 = (t^6 + 6t^4 + 12t^2 + 8) - (t^6 + 6t^4 + 9t^2) = 3t^2 + 8$, nên

$$\deg(f^3 - g^2) = \frac{1}{2}\deg f + 1 = 2.$$
