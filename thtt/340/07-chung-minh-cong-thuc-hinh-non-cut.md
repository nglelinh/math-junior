---
layout: thtt_article
title: "Chứng minh các công thức tính diện tích xung quanh và thể tích của hình nón cụt"
slug: "07-chung-minh-cong-thuc-hinh-non-cut"
section: "Diễn đàn dạy học toán"
author: "Vũ Hữu Bình"
issue: 340
month: "10"
year: 2005
magazine_pages: "9"
pages: "9"
lang: vi
permalink: /thtt/340/07-chung-minh-cong-thuc-hinh-non-cut/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/340/photos/banner-dien-dan-day-hoc-toan.webp' | relative_url }}" alt="Chuyên mục Diễn đàn dạy học toán">
</figure>

*VŨ HỮU BÌNH (Hà Nội)*

Trong chương *Hình trụ, hình nón, hình cầu* của SGK Toán 9 mới, các công thức tính diện tích xung quanh và thể tích của hình nón cụt được công nhận:

$$S_{xq} = \pi l(r_1 + r_2), \qquad V = \frac{1}{3}\pi h(r_1^2 + r_2^2 + r_1 r_2)$$

trong đó $r_1, r_2$ là các bán kính đáy, $l$ là độ dài đường sinh, $h$ là chiều cao của hình nón cụt. Dưới đây là cách chứng minh hai công thức này dựa trên công thức của hình nón.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/340/figures/dddh-hinh-non-cut.svg' | relative_url }}" alt="Hình nón cụt với hai bán kính đáy r1, r2, đường sinh l và chiều cao h">
  <figcaption>Hình nón cụt và hình nón đầy đủ tương ứng</figcaption>
</figure>

### 1. Chứng minh công thức tính diện tích xung quanh của hình nón cụt

Diện tích xung quanh của hình nón cụt là hiệu diện tích xung quanh của hình nón lớn ($\pi r_2 l_2$) và hình nón nhỏ cắt ra từ hình nón lớn ($\pi r_1 l_1$). Do đó:

$$S_{xq} = \pi r_2 l_2 - \pi r_1 l_1 = \pi\left[r_2(l + l_1) - r_1(l_2 - l)\right] = \pi(r_2 l + r_2 l_1 - r_1 l_2 + r_1 l). \qquad (1)$$

Mặt khác ta có $\dfrac{r_1}{r_2} = \dfrac{l_1}{l_2}$ nên $r_2 l_1 = r_1 l_2$ $(2)$. Từ $(1)$ và $(2)$ suy ra:

$$S_{xq} = \pi(r_2 l + r_1 l) = \pi l(r_1 + r_2).$$

### 2. Chứng minh công thức tính thể tích của hình nón cụt

Thể tích hình nón cụt là hiệu thể tích hình nón lớn ($\dfrac{1}{3}\pi r_2^2 h_2$) và hình nón nhỏ ($\dfrac{1}{3}\pi r_1^2 h_1$), trong đó $h_1$ là đường cao hình nón nhỏ, $h_2$ là đường cao hình nón lớn. Do đó:

$$V = \frac{1}{3}\pi(r_2^2 h_2 - r_1^2 h_1) = \frac{1}{3}\pi\left[r_2^2(h + h_1) - r_1^2(h_2 - h)\right] = \frac{1}{3}\pi(r_2^2 h + r_2^2 h_1 - r_1^2 h_2 + r_1^2 h). \qquad (3)$$

Mặt khác ta có $\dfrac{r_1}{r_2} = \dfrac{h_1}{h_2}$ nên $r_2 h_1 = r_1 h_2$, suy ra $r_2^2 h_1 = r_1 r_2 h_2$ và $r_1 r_2 h_1 = r_1^2 h_2$, do đó:

$$r_2^2 h_1 - r_1^2 h_2 = r_1 r_2(h_2 - h_1) = r_1 r_2 h. \qquad (4)$$

Từ $(3)$ và $(4)$ suy ra:

$$V = \frac{1}{3}\pi h(r_1^2 + r_2^2 + r_1 r_2).$$
