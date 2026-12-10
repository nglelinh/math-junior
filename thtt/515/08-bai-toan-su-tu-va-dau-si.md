---
layout: thtt_article
title: "Bài toán Sư tử và Đấu sĩ"
slug: "08-bai-toan-su-tu-va-dau-si"
section: "Bạn có biết?"
author: "Hoàng Đức Tân (Hà Nội) sưu tầm và biên soạn"
issue: 515
month: 5
year: 2020
magazine_pages: "32–33, 36"
lang: vi
permalink: /thtt/515/08-bai-toan-su-tu-va-dau-si/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/515/photos/sec-ban-co-biet.webp' | relative_url }}" alt="Chuyên mục Bạn có biết?">
</figure>

Cuối thập niên 1930, nhà toán học Richard Rado đặt ra bài toán nổi tiếng (được J. E. Littlewood phổ biến rộng rãi): *Sư tử và Đấu sĩ (coi như hai điểm) di chuyển trong một đấu trường hình tròn khép kín với cùng tốc độ tối đa. Liệu Sư tử có thể bắt được Đấu sĩ trong thời gian hữu hạn hay không?*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/515/photos/ill-su-tu-dau-si.webp' | relative_url }}" alt="Minh họa Sư tử và Đấu sĩ trong đấu trường">
</figure>

## "Lời giải" ban đầu của R. Rado

Rado từng đưa ra lập luận: ký hiệu $O$ là tâm đấu trường bán kính $1$, $L$ là Sư tử, $M$ là Đấu sĩ. Nếu $L$ luôn giữ trên bán kính $OM$ và tiến về phía $M$ với tốc độ tối đa, thì trường hợp "xấu nhất" là $M$ chạy dọc theo đường tròn biên bán kính $1$. Khi đó $L$ chạy dọc theo đường tròn bán kính $\frac{1}{2}$ và sẽ bắt được $M$ tại $P$ sau thời gian $\frac{\pi}{2}$ (Hình 1).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/515/figures/fig-08-h1.svg' | relative_url }}" alt="Hình 1: Vị trí của Sư tử và Đấu sĩ khi L luôn trên bán kính OM">
  <figcaption>Hình 1. Vị trí của Sư tử và Đấu sĩ, với Đấu sĩ chạy dọc theo đường tròn và Sư tử luôn ở trên bán kính $OM$</figcaption>
</figure>

Tuy nhiên, giả định $M$ phải chạy dọc theo đường tròn biên là sai lầm. Năm 1952, Abram S. Besicovitch (Đại học Cambridge) đã chứng minh một kết quả bất ngờ: **Đấu sĩ có thể chạy mãi mãi mà không bao giờ bị bắt** nếu chọn một đường gấp khúc thích hợp!

## Lời giải của A. S. Besicovitch

Giả sử ban đầu Đấu sĩ ở điểm $M_0$ bên trong hình tròn bán kính $1$ với $OM_0 = 1 - \varepsilon < 1$. Đã dựng được $M_{k-1}$ và lúc đó Sư tử ở $L_{k-1} \neq M_{k-1}$. Chọn $M_k$ sao cho $M_{k-1}M_k \perp OM_{k-1}$, có độ dài $l_k$, và $L_{k-1}$ không nằm trong nửa mặt phẳng mở bờ $OM_{k-1}$ chứa $M_k$ (Hình 2).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/515/figures/fig-08-h2.svg' | relative_url }}" alt="Hình 2: Đường chạy gấp khúc của Đấu sĩ">
  <figcaption>Hình 2. Đường chạy gấp khúc của Đấu sĩ</figcaption>
</figure>

Trong khi Đấu sĩ chạy từ $M_{k-1}$ đến $M_k$ với tốc độ tối đa, anh ta luôn ở phía xa $L_{k-1}$ hơn đường thẳng $OM_{k-1}$ nên không thể bị bắt. Tổng độ dài đường đi là $\sum_{k=1}^\infty l_k$, trong khi theo định lý Pythagore:
$$OM_n^2 = (1 - \varepsilon)^2 + \sum_{k=1}^n l_k^2 < 1 - \varepsilon + \sum_{k=1}^n l_k^2.$$
Ta chỉ cần chọn dãy $(l_k)$ sao cho $\sum_{k=1}^\infty l_k = +\infty$ nhưng $\sum_{k=1}^\infty l_k^2 < \varepsilon$. Chẳng hạn chọn $l_k = c k^{-3/4}$ với $c$ đủ nhỏ (vì $\sum_{k=1}^\infty k^{-3/2}$ hội tụ và $\sum_{k=1}^\infty k^{-3/4}$ phân kỳ). Khi đó đường gấp khúc luôn nằm gọn trong đấu trường và Đấu sĩ chạy mãi không bị bắt.

## Các biến thể thú vị

H. T. Croft nghiên cứu biến thể **Các con chim bắt một con ruồi** trong hình cầu đơn vị $d$ chiều: với $d - 1$ con chim thì không đủ, nhưng $d$ con chim thì luôn bắt được con ruồi.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/515/photos/ill-chim-bat-ruoi.webp' | relative_url }}" alt="Minh họa các con chim bắt một con ruồi">
</figure>

Một bài toán mở khác do J. E. Littlewood nêu ra: **Hai con Sư tử trên một sân gôn** có nhiều hồ nước (cả Đấu sĩ và Sư tử đều không được bước vào hồ) — liệu hai con Sư tử có luôn bắt được Đấu sĩ hay không?

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/515/photos/ill-su-tu-san-gon.webp' | relative_url }}" alt="Hình 3: Các con Sư tử đang cố bắt một Đấu sĩ trên sân gôn">
  <figcaption>Hình 3. Các con Sư tử đang cố bắt một Đấu sĩ</figcaption>
</figure>
