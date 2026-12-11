---
layout: thtt_article
title: "Toán học muôn màu: Chuyển chỗ & Giải đáp Quân mã đi theo ô trắng"
slug: "01-toan-hoc-muon-mau-chuyen-cho"
section: "Toán học muôn màu"
author: "Phi Phi"
issue: 308
month: "02"
year: 2003
magazine_pages: "Bìa 2"
pages: "Bìa 2"
lang: vi
permalink: /thtt/308/01-toan-hoc-muon-mau-chuyen-cho/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/308/photos/banner-toan-hoc-muon-mau.webp' | relative_url }}" alt="Chuyên mục Toán học muôn màu">
</figure>

## Chuyển chỗ

Một phòng làm việc cá nhân có thể phân chia thành 9 chỗ bằng nhau, trong đó 8 chỗ đã sắp xếp đồ đạc như hình 1: tủ, bàn, ghế tựa, giá sách, tivi với giá đỡ, máy tính, đi văng, chậu hoa. Bạn muốn chuyển đổi vị trí đồ đạc theo kiểu khác trong điều kiện: cửa khép, mỗi đồ vật chiếm gần hết một chỗ nên không nhấc qua đồ vật khác được mà chỉ có thể xê dịch sang chỗ trống bên cạnh.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/308/photos/chuyen-cho-hinh-1-2-3.webp' | relative_url }}" alt="Hình 1, Hình 2, Hình 3 — Bài toán Chuyển chỗ">
  <figcaption>Hình 1, Hình 2, Hình 3 — Bài toán Chuyển chỗ</figcaption>
</figure>

**Dành cho bạn đọc:**
1) Bạn hãy trình bày cách chuyển đồ đạc từ hình 1 sang hình 2 (càng ít lần chuyển càng tốt).
2) Có thể chuyển đồ đạc từ hình 1 sang hình 3 được không?

## Giải đáp: Quân mã đi theo ô trắng

Trên bàn cờ $6 \times 6$ ô kí hiệu các vị trí ở ô trắng dựa theo cách thức đi của quân mã (h. 4): các vị trí đối xứng qua $MP$ kí hiệu bởi cùng một chữ, các chữ trong $\triangle MNP$ ($\triangle MQP$) có cùng chỉ số $i = 1$ ($i = 2$), hai chữ ở vị trí có thể đến nhau qua 1 bước đi đều có (hoặc đều không có) dấu phẩy, chưa kể các vị trí trên $NQ$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/308/photos/quan-ma-hinh-4-5-6.webp' | relative_url }}" alt="Hình 4, Hình 5, Hình 6 — Quân mã đi theo ô trắng">
  <figcaption>Hình 4, Hình 5, Hình 6 — Đường đi của quân mã qua các ô trắng trên bàn cờ $6 \times 6$ và $8 \times 8$</figcaption>
</figure>

Từ cách đi của quân mã ta lập được sơ đồ 1, trong đó mỗi bước đi từ vị trí này đến vị trí khác được ghi bởi *một* dấu gạch nối. Từ sơ đồ 1 ta tìm được 8 cách đi của quân mã thỏa mãn yêu cầu bài toán: đường đi qua tất cả các vị trí, mỗi vị trí chỉ có 1 lần vào và 1 lần ra.

Trên hình 5 và hình 6 chỉ ra một cách đi của quân mã qua các ô trắng của bàn cờ $6 \times 6$ ô và $8 \times 8$ ô.

**Sơ đồ 1:**
- Hàng trên: $A_1 = C_1,\; C'_1 = B_1,\; B'_1 = E_2 = F_1,\; F'_1 = D_1$
- Hàng dưới: $D_2 = F_2,\; F'_2 = E_1 = B_2,\; B'_2 = C_2,\; C'_2 = A_2$
- Các nối dọc giữa hai hàng: $C_1 \parallel D_2$, $C'_1 \parallel D_2$, $B_1 \parallel F_2$, $B'_1 \parallel F'_2$, $F_1 \parallel B_2$, $F'_1 \parallel B'_2$, $D_1 \parallel C_2$, $D_1 \parallel C'_2$, kèm vòng nối ngoài giữa $C_1$ với $C'_2$ và $C'_1$ với $C_2$.

*Xin gửi tặng phẩm cho các bạn đã chỉ ra cách đi đúng và có chú ý lập luận tuy chưa thật đầy đủ:* Nguyễn Thanh Sơn (Hà Tây), Huỳnh Ngọc Hiển (Quảng Ngãi), Nguyễn Văn Hiển (Nam Định), Trần Quốc Nam (Tp. Hồ Chí Minh), Vũ Thành Long (Hòa Bình), Đỗ Quang Trung B (Phú Thọ).
