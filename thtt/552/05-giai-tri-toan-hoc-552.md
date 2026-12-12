---
layout: thtt_article
title: "Giải trí toán học: Đi xem triển lãm & Tổng độ dài các đoạn thẳng nhỏ nhất"
slug: "05-giai-tri-toan-hoc-552"
section: "Giải trí toán học"
author: "Nguyễn Việt Hải (Hà Nội)"
issue: 552
month: 6
year: 2023
magazine_pages: "18–19"
pages: "18–19"
lang: vi
permalink: /thtt/552/05-giai-tri-toan-hoc-552/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/552/photos/sec-giai-tri.webp' | relative_url }}" alt="Chuyên mục Giải trí toán học">
</figure>

## Giải đáp đố vui: Đi xem triển lãm

*Một khu triển lãm gồm $20$ phòng, mỗi phòng được biểu thị bởi một điểm với các đoạn đường nối các phòng như ở sơ đồ. Hãy chỉ ra một đường đi xem triển lãm bắt đầu từ phòng $A$, chỉ đến mỗi phòng một lần rồi trở về $A$ mà không đi qua đoạn đường nào quá một lần, và chứng tỏ đường đi đó là duy nhất (không kể chiều ngược lại).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/552/figures/fig-05-1.svg' | relative_url }}" alt="Sơ đồ 20 phòng triển lãm và chu trình Hamilton duy nhất">
</figure>

**Lời giải.** Đường đi xem triển lãm duy nhất thỏa mãn đề bài là:
$$A - B - C - D - E - F - G - H - I - K - L - M - N - O - P - Q - R - S - T - V - A.$$

**Chứng minh tính duy nhất:**
- *Nhận xét 1:* Nếu một đỉnh chỉ có bậc $2$ (đầu mút của $2$ đoạn) thì cả $2$ đoạn đó bắt buộc phải chọn (tô màu đỏ).
- *Nhận xét 2:* Khi một đỉnh đã có $2$ đoạn màu đỏ, mọi đoạn khác nối với nó bị loại (tô màu xanh).

Thực hiện tuần tự: (1) $V-A-B$ đỏ; (2) $B-C-D$ đỏ; (3) $E-F-G$ đỏ; (4) $V-T-S$ đỏ; (5) suy ra $BH$ xanh; (6) $G-H-I$ đỏ; (7) $GI, GP$ xanh; (8) $H-I-K$ đỏ; (9) $Q-P-O$ đỏ; (10) $VQ, VO, VN$ xanh; (11) $O-N-M$ đỏ; (12) $OM, OL, OK$ xanh; (13) $N-M-L$ và $M-L-K$ đỏ.
Xét hai phòng $D, E$: nếu $EQ$ đỏ thì $DE, QR, QS$ xanh và $DR, RS$ đỏ, tạo thành hai chu trình rời nhau (loại). Vậy $DE$ đỏ, $DR$ xanh, suy ra $QR, RS$ đỏ, thu được chu trình duy nhất nêu trên.

## Đố vui: Tổng độ dài các đoạn thẳng nhỏ nhất

Trên một bản đồ địa lí mỗi bến xe ô tô được biểu thị bởi một điểm, mỗi tuyến đường nối hai bến xe được biểu thị bởi một đoạn thẳng. Một hệ hữu hạn các điểm và một số đoạn thẳng nối các điểm đó gọi là *liên thông* nếu từ một điểm bất kì có thể đi theo các đoạn thẳng đến mọi điểm khác.

Cho bốn điểm $A, B, C, D$ trên mặt phẳng thỏa mãn $AB = BC = a,\ CD = b$, $AB \perp BC$, $AC \perp BD$ và $2BD > AC$. Hãy xác định bến xe $E$ và chỉ ra các tuyến xe cần xây dựng sao cho hệ năm bến xe $A, B, C, D, E$ liên thông và tổng độ dài các tuyến xe là nhỏ nhất.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/552/figures/fig-05-2.svg' | relative_url }}" alt="Bốn bến xe A, B, C, D trên mặt phẳng">
</figure>
