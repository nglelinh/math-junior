---
layout: thtt_article
title: "Toán học muôn màu: Tìm bội số trên bảng số bậc thang — Giải đáp «Đường đi của quân hậu»"
slug: "13-toan-hoc-muon-mau"
section: "Bìa 3"
author: "Phi Phi"
issue: 306
month: "12"
year: 2002
magazine_pages: "Bìa 3"
pages: "Bìa 3"
lang: vi
permalink: /thtt/306/13-toan-hoc-muon-mau/
---

## Tìm bội số trên bảng số bậc thang

Để tìm các bội số và số nguyên tố trong tập số tự nhiên một cách trực quan, ta lập bảng gồm các ô vuông bằng nhau xếp thành hình bậc thang rồi điền các số tự nhiên dương từ trên xuống dưới, từ trái sang phải. Nếu mỗi bậc thang (trừ bậc trên cùng) dài hơn bậc ngay trên nó $p$ ô thì gọi là *bảng số bậc thang kiểu $p$*. Ở đây ta xét **bảng kiểu 2** *(Hình 1)*.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/306/figures/fig-18-bang-so-bac-thang.svg' | relative_url }}" alt="Hình 1 — Bảng số bậc thang kiểu 2 từ 1 đến 49">
  <figcaption>Hình 1 — Bảng số bậc thang kiểu 2.</figcaption>
</figure>

Để tìm bội của số $k > 1$ trên bảng kiểu 2, ta cắt tấm bìa hình vuông $V_k$ kích thước $k \times k$ ô và đục lỗ hổng tại các ô màu xanh như Hình 2 ($k = 2$), Hình 3 ($k = 3$), Hình 4 ($k = 4$), Hình 5 ($k = 5$)... Đặt $V_k$ lên bảng sao cho tia $A_k B_k$ trùng với tia $AB$ thì qua mỗi lỗ hổng sẽ hiện lên một bội số của $k$. Tiếp tục lát kín bảng kiểu 2 bằng các vị trí kế tiếp của $V_k$ (hình mới chung đúng 1 cạnh với hình cũ), ta tìm được mọi bội số của $k$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/306/figures/fig-19-tam-bia-vk.svg' | relative_url }}" alt="Hình 2–5 — Các tấm bìa lưới V2, V3, V4, V5 tìm bội số">
  <figcaption>Hình 2, 3, 4, 5 — Các tấm bìa $V_2, V_3, V_4, V_5$.</figcaption>
</figure>

### Dành cho bạn đọc

Hãy chứng minh các tính chất sau của $V_k$, trong đó ô $(x, y)$ kí hiệu ô ở cột $x$ (từ trái sang phải) và hàng $y$ (từ trên xuống dưới):
1. Các ô $(k - 1, 1)$, $(k - 1, k - 1)$ và $(k, k)$ đều có màu xanh.
2. $V_k$ có và chỉ có đúng $k$ ô màu xanh.
3. Nếu bỏ hàng thứ $k$ của $V_k$ thì hình chữ nhật còn lại cùng các ô màu xanh đối xứng qua một trục nằm ngang.

---

## Giải đáp: Đường đi của quân hậu

1. *Phát biểu hình học:* Cho $64$ điểm là đỉnh của lưới $8 \times 8$ (tạo bởi $8$ đường ngang và $8$ đường dọc). Hãy vẽ các đường gấp khúc khép kín có **số đoạn thẳng ít nhất**, đi qua mỗi điểm ít nhất một lần theo phương ngang, dọc hoặc chéo $45^\circ$ và không vượt ra ngoài hình vuông chứa $64$ điểm đó.
2. *Kết quả:* Đường gấp khúc khép kín ngắn nhất gồm **$14$ đoạn thẳng**. Có tất cả $3$ cách vẽ khác nhau (chưa kể phép đối xứng qua đường chéo hình vuông lớn), minh họa ở Hình 6, 7, 8.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/306/figures/fig-20-duong-di-quan-hau.svg' | relative_url }}" alt="Hình 6, 7, 8 — Ba cách vẽ đường đi khép kín 14 đoạn của quân hậu">
  <figcaption>Hình 6, 7, 8 — Ba đường gấp khúc khép kín 14 đoạn đi qua 64 điểm.</figcaption>
</figure>

*Rất tiếc kì này không có bạn nào tìm được đường đi gồm 14 đoạn.*
