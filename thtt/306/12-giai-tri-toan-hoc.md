---
layout: thtt_article
title: "Giải trí toán học: Kết quả «Năm thứ 39 Toán học và Tuổi trẻ» — Tính góc"
slug: "12-giai-tri-toan-hoc"
section: "Giải trí toán học"
author: "Hồng Quang, Bùi Công Thức"
issue: 306
month: "12"
year: 2002
magazine_pages: "23"
pages: "23"
lang: vi
permalink: /thtt/306/12-giai-tri-toan-hoc/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/306/photos/banner-giai-tri.webp' | relative_url }}" alt="Chuyên mục Giải trí toán học">
</figure>

## Kết quả: Năm thứ 39 Toán học và Tuổi trẻ

Tổng các số từ $1$ đến $39$ là $T = \dfrac{39 \cdot 40}{2} = 780$. Gọi $n_i, r_i, s_i$ ($i = 1, 2, \dots, 13$) là các số trên ba vòng tròn. Theo giả thiết:
- Tổng các số trên mỗi vòng tròn bằng $\dfrac{T}{3} = 260$;
- Tổng ba số trên mỗi tia hướng tâm là $n_i + r_i + s_i = \dfrac{T}{13} = 60$.

Lập bảng phân tích bộ ba $(n_i, r_i, s_i)$ thỏa mãn $r_i + s_i = p_i = 60 - n_i$:

| $n_i$ | 27 | 28 | 29 | 30 | 31 | 32 | 33 | 34 | 35 | 36 | 37 | 38 | 39 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| $p_i = 60 - n_i$ | 33 | 32 | 31 | 30 | 29 | 28 | 27 | 26 | 25 | 24 | 23 | 22 | 21 |
| $r_i$ | 23 | 20 | 22 | 17 | 18 | 25 | 26 | 24 | 21 | 19 | 15 | 16 | 14 |
| $s_i$ | 10 | 12 | 9 | 13 | 11 | 3 | 1 | 2 | 4 | 5 | 8 | 6 | 7 |

Một phương án sắp xếp cụ thể 39 số lên ba vòng tròn đồng tâm được thể hiện trên sơ đồ sau (tổng mỗi vòng bằng $260$ và tổng mỗi tia bằng $60$):

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/306/figures/fig-16-vong-tron-39.svg' | relative_url }}" alt="Sơ đồ xếp 39 số lên 3 vòng tròn đồng tâm">
  <figcaption>Một nghiệm của bài toán «Năm thứ 39 Toán học và Tuổi trẻ».</figcaption>
</figure>

*(Hồng Quang — biểu dương các bạn Phạm Thị Thúy Ngân, Tô Thị Ngọt, Nguyễn Thị Thu Hà, Đặng Xuân Nam, Mai Thanh Vân đưa ra nhiều đáp án đúng và rõ ràng.)*

## Tính góc

Bằng cách cắt đi một hình quạt $OADB$ của tấm bìa hình tròn rồi dán khít hai bán kính $OA, OB$ trùng nhau, ta thu được một vật đựng hàng dạng hình nón. Muốn vật đựng hàng có **thể tích lớn nhất** thì góc ở tâm $\widehat{AOB}$ phải bằng bao nhiêu?

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/306/figures/fig-17-tinh-goc-hinh-non.svg' | relative_url }}" alt="Hình tròn cắt hình quạt OADB để cuộn thành hình nón">
  <figcaption>Tấm bìa hình tròn cắt hình quạt $OADB$.</figcaption>
</figure>

*(Bùi Công Thức, Kho Thành phẩm, Công ty Mabuchi, KCN Biên Hòa 2, Đồng Nai)*
