---
layout: thtt_article
title: "Đường chuyển hàng & Giải đáp «Cắt hình vuông được các hình tròn bằng nhau»"
issue: 346
order: 15
section: "Toán học muôn màu"
author: "Phi Phi"
magazine_pages: "Bìa 4, 30"
lang: vi
permalink: /thtt/346/15-toan-hoc-muon-mau/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/346/photos/banner-toan-hoc-muon-mau.webp' | relative_url }}" alt="Biểu trưng Toán học muôn màu">
</figure>

## Đường chuyển hàng

Trong một nhà máy người ta thiết lập một hệ thống đường chuyển hàng tự động từ các cửa trong $A, B, D, C$ đi qua một số vị trí để hoàn thiện sản phẩm rồi đến các cửa ngoài $E, F, G, H$. Hàng được chuyển theo các đường chính $AE, BF, CG, DH$ và các đường nhánh $a_i$ ($i = 1, 2, 3, 4$), $b_j$ ($j = 1, 2, 3, 4$), $c_h$ ($h = 1, 2, 3, 4$), $d_k$ ($k = 1, 2, 3, 4, 5$) mà không có ngã tư nào như ở hình 1 và theo các quy tắc sau:

1. Trên các đường chính phải chuyển theo một chiều từ trong ra ngoài và nếu gặp đường nhánh đầu tiên thì phải rẽ ngay theo đường nhánh đó.
2. Trên các đường nhánh được chuyển theo một trong hai chiều (hoặc đi hoặc về nhưng không quay lại).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/346/figures/thmm-duong-chuyen-hang.svg' | relative_url }}" alt="Hình 1 Hệ thống đường chuyển hàng tự động">
  <figcaption>Hình 1 — Hệ thống đường chuyển hàng tự động</figcaption>
</figure>

Chẳng hạn đường chuyển hàng xuất phát từ cửa trong $B$ được ghi theo công thức $a_1 d_2 c_2 b_3 b_4 c_4$ và hàng đến cửa $H$ (h. 1).

### Dành cho bạn đọc

Giả sử hệ thống đường chuyển hàng ở hình 1 phát triển thêm các đường nhánh $a_i, b_j, c_h, d_k$ với $i, j, h, k$ chạy từ $1$ đến $7$.

1. Biết công thức một đường chuyển hàng (không ghi chỉ số) là `dabcdddabcdabcdabb`. Hãy xác định xem hàng xuất phát từ cửa nào và đến cửa nào? Giải thích cách tìm.
2. Chứng minh rằng nếu hàng xuất phát từ hai cửa trong khác nhau thì đến hai cửa ngoài khác nhau.

## Giải đáp: Cắt hình vuông được các hình tròn bằng nhau

Để giảm bớt khoảng trống thì các hình tròn phải tiếp xúc nhau. Xảy ra hai kiểu sắp xếp:

a) Ba hình tròn tiếp xúc nhau từng đôi một, lúc đó các đoạn nối các cặp tâm tạo thành tam giác đều.

b) Bốn hình tròn tiếp xúc nhau từng đôi một, lúc đó các đoạn nối các cặp tâm đường tròn tiếp xúc nhau tạo thành hình thoi, trường hợp riêng là hình vuông.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/346/figures/thmm-cat-hinh-vuong-h2.svg' | relative_url }}" alt="Hình 2 Cách xếp 18 hình tròn trong hình vuông">
  <figcaption>Hình 2 — Cách xếp cho trường hợp $n = 18$</figcaption>
</figure>

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/346/figures/thmm-cat-hinh-vuong-h3.svg' | relative_url }}" alt="Hình 3 Cách xếp 12 hình tròn trong hình vuông">
  <figcaption>Hình 3 — Cách xếp cho trường hợp $n = 12$</figcaption>
</figure>

**1) Với $n = 18$** thì sắp xếp theo kiểu (b) tốt hơn (h. 2). Chọn $d = 2r = 23\text{ mm}$.

Đặt $GE = 2r + 2t = d + 2t$. Kẻ $FH \perp GE$. Có

$$a = AB \ge 3GE + 2r = 4d + 6t \Rightarrow 6t \le a - 4d = 100 - 92 = 8\text{ (mm)}.$$

Chọn $t = 1{,}3\text{ mm}$. Tính được $FH^2 = GF^2 - GH^2 = d^2 - (r + t)^2 = 23^2 - 12{,}8^2 = 365{,}16 \Rightarrow FH \approx 19{,}109$.

Từ đó $d + 4FH < 23 + 76{,}44 = 99{,}44 < a = AD$.

Nếu sắp xếp theo kiểu (a) gồm 2 hàng ba hình tròn xen giữa 3 hàng bốn hình tròn thì chỉ được $d = 22\text{ mm}$. Nếu sắp xếp theo kiểu (b) (với tâm bốn hình tròn tiếp xúc nhau đôi một tạo thành hình vuông) gồm 6 hàng ba hình tròn thì cũng chỉ được $d = 22\text{ mm}$.

**2) Với $n = 12$** thì sắp xếp theo kiểu (a) tốt hơn (h. 3). Kẻ $FH \perp GE$.

$$a = AD = 3FH + 2r = (3\sqrt{3} + 2)r.$$

$$d = 2r = \frac{2a}{3\sqrt{3} + 2} = \frac{2(3\sqrt{3} - 2)a}{23} \approx 0{,}277a.$$

Với $a = 100\text{ mm}$ thì chọn được $d = 27\text{ mm}$. Nếu sắp xếp theo kiểu (b) chỉ được $d = 26\text{ mm}$.

*Phi Phi*
