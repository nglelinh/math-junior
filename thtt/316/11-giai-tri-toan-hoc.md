---
layout: thtt_article
title: "Giải trí toán học: Giải đáp «Thăm khu di tích» — Sắp xếp số theo vòng tròn"
slug: "11-giai-tri-toan-hoc"
section: "Giải trí toán học"
author: "Hồng Quang, Trần Hà"
issue: 316
month: "10"
year: 2003
magazine_pages: "Bìa 3 & tr. 23"
pages: "Bìa 3 & tr. 23"
lang: vi
permalink: /thtt/316/11-giai-tri-toan-hoc/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/316/photos/banner-giai-tri.webp' | relative_url }}" alt="Giải trí toán học">
</figure>

### Giải đáp bài: THĂM KHU DI TÍCH

Giả sử $a_i$ ($1 \le i \le 8$) là số trên lá phiếu đặt như hình vẽ; $a_i \in \{1, 2, \dots, 8\}$, $a_i \ne a_j$, $\forall i \ne j$ ($i, j = 1, 2, \dots, 8$).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/316/figures/giai-tri-tham-khu-di-tich-an.svg' | relative_url }}" alt="Sơ đồ tổng quát bài Thăm khu di tích với 8 nút a1 đến a8">
  <figcaption>Sơ đồ đánh số tổng quát $a_1, \dots, a_8$</figcaption>
</figure>

Từ giả thiết bài ra có:
$$a_1 + a_2 + a_8 = a_2 + a_3 + a_7 = a_3 + a_4 + a_6 = a_1 + a_4 + a_5 = T.$$

Suy ra:
$$4T = 2\sum_{j=1}^{4} a_j + \sum_{k=5}^{8} a_k \implies 4T = \sum_{j=1}^{4} a_j + 36 \qquad (1)$$
$$\implies \sum_{j=1}^{4} a_j \;\vdots\; 4. \qquad (2)$$

Để ý rằng:
$$1 + 2 + 3 + 4 \le \sum_{j=1}^{4} a_j \le 5 + 6 + 7 + 8 \quad \text{hay} \quad 10 \le \sum_{j=1}^{4} a_j \le 26,$$
kết hợp $(2)$ với giả thiết $\sum_{j=1}^{4} a_j$ là nhỏ nhất ta có:
$$\sum_{j=1}^{4} a_j = 12 = 1 + 2 + 4 + 5 = 1 + 2 + 3 + 6.$$

Từ đó và $(1)$ suy ra $T = 12$.

Dễ nhận thấy với trường hợp $a_j \in \{1, 2, 4, 5\}$ thì không thể sắp xếp các số trên các lá phiếu thỏa mãn điều kiện bài ra.

Trường hợp $a_j \in \{1, 2, 3, 6\}$. Không mất tính tổng quát giả sử $a_1 = 1$, do $a_2$ và $a_4$ không thể bằng $2$ nên $a_3 = 2$, $a_2 = 3$, $a_4 = 6$. Vì $T = 12$ nên $a_5 = 5$, $a_6 = 4$, $a_7 = 7$, $a_8 = 8$. Sơ đồ dưới đây chỉ một cách sắp xếp số trên các lá phiếu thỏa mãn điều kiện đặt ra. Nếu lấy đối xứng qua các trục đối xứng của hình vuông ta được các nghiệm khác.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/316/figures/giai-tri-tham-khu-di-tich-dap-an.svg' | relative_url }}" alt="Sơ đồ đáp án bài Thăm khu di tích">
  <figcaption>Một cách điền số thỏa mãn ($T = 12$)</figcaption>
</figure>

*Nhận xét.* Các bạn sau có lời giải đúng, gửi bài sớm về TS được nhận tặng phẩm kì này: *Nguyễn Trọng Kỳ* (ĐHBK Hà Nội), *Nguyễn Đức Minh* (ĐHKHTN – ĐHQG Hà Nội), *Nguyễn Hữu Hoàng* (THPT Thăng Long, Hà Nội), *Phạm Lam Giang* (PTCTT – ĐH Vinh, Nghệ An), *Lê Viết Ân* (THCS Phú Thuận, Phú Vang, Thừa Thiên – Huế). — *HỒNG QUANG*

### SẮP XẾP SỐ THEO VÒNG TRÒN

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/316/figures/giai-tri-vong-tron-12-so.svg' | relative_url }}" alt="Vòng tròn 12 số từ 1 đến 12">
  <figcaption>Hình bài toán «Sắp xếp số theo vòng tròn»</figcaption>
</figure>

Từ hình trên bạn hãy sắp xếp lại các số theo vòng tròn sao cho với ba số $a, b, c$ bất kì xếp theo chiều kim đồng hồ ta đều có $b^2 - ac$ chia hết cho $13$.

*TRẦN HÀ (GV THCS Nguyễn Bỉnh Khiêm, Vĩnh Bảo, Hải Phòng)*
