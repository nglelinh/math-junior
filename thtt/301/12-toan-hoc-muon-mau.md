---
layout: thtt_article
title: "Hình nào nhiều cạnh nhất? — Giải đáp: Thiết kế ao hình vuông"
slug: "12-toan-hoc-muon-mau"
section: "Toán học muôn màu"
author: "Phi Phi"
issue: 301
month: "07"
year: 2002
magazine_pages: "Bìa 3"
pages: "Bìa 3"
lang: vi
permalink: /thtt/301/12-toan-hoc-muon-mau/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/301/photos/banner-toan-hoc-muon-mau.webp' | relative_url }}" alt="Toán học muôn màu">
</figure>

## Hình nào nhiều cạnh nhất?

Trên mặt phẳng xét hình $H_n$ gồm $n$ điểm (gọi là đỉnh), trong đó có ít nhất 3 điểm không thẳng hàng, với các cạnh là các đoạn thẳng nối các cặp đỉnh có thể nối được (tức là không để sót) sao cho hai cạnh bất kì không có điểm chung ngoài các đỉnh.

Các cạnh của hình $H_n$ chia mặt phẳng thành các miền (không biên) rời nhau, gồm các miền tam giác và một miền là phần mặt phẳng còn lại (h. 1, 2, 3, 4).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/301/figures/hinh-thmm-1-4.svg' | relative_url }}" alt="Các hình phẳng H_n (Hình 1 đến Hình 4)">
  <figcaption>Các hình phẳng $H_n$: Hình 1 ($n = 4$), Hình 2, Hình 3 và Hình 4 ($n = 5$)</figcaption>
</figure>

Trong các hình $H_n$, nếu có $n - 1$ điểm thẳng hàng thì hình đó có số cạnh ít nhất và số cạnh đó bằng $s(n) = 2n - 3$.

Gọi $S(n)$ là số cạnh nhiều nhất trong các hình $H_n$. Dễ thấy $S(4) = 6$ (h.1) và $S(5) = 9$ (h.3, h.4).

Hai hình $H_n$ và $K_n$ gọi là *tương đương $\mathscr{D}$* nếu có thể nhận được $K_n$ từ $H_n$ sau khi thực hiện một số lần giữ $n - 1$ điểm cố định và di chuyển 1 điểm đến vị trí mới cùng thuộc một miền sao cho số cạnh xuất phát từ đỉnh cũ và từ đỉnh mới là bằng nhau.

Chẳng hạn: hình 2 và hình 3 là không tương đương $\mathscr{D}$, còn hình 3 và hình 4 là tương đương $\mathscr{D}$.

**Dành cho bạn đọc:** Số cạnh lớn nhất của các hình $H_6$ là bao nhiêu? Hãy vẽ các hình $H_6$ nhiều cạnh nhất mà không tương đương $\mathscr{D}$.

## Giải đáp: Thiết kế ao hình vuông

### Thiết kế của Khảo (h.5)

Vì $AB$ và $AC$ đều đi qua ao nên không thể lấy cạnh hình vuông trên $AB, AC$.

- *Cách 1:* Kẻ $BE \perp AC$ và lấy $BE = AC$. Dựng $AE$. Kẻ $CP \perp AE$, cắt $AE$ tại $P$. Kẻ $AM \perp AE$ và $AM = AP$. Kẻ $BM$ cắt $CP$ tại $N$. Từ $BK \perp AE$ có $\triangle APC = \triangle BKE \implies AP = BK = AM$ nên $AMNP$ là hình vuông cần dựng.
- *Cách 2:* Kẻ $AF \perp AC$ và lấy $AF = AC$. Dựng hình bình hành $AFBE$ rồi dựng tiếp như cách 1 ta được hình vuông $AMNP$ cần dựng.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/301/figures/hinh-thmm-5-ao-khao.svg' | relative_url }}" alt="Hình 5: Thiết kế ao hình vuông của Khảo">
  <figcaption>Hình 5: Thiết kế của Khảo</figcaption>
</figure>

### Thiết kế của Nghiên (h.6)

- *Cách 1:* Kẻ $BE \perp AC$ và lấy $BE = AC$. Dựng $DE$. Dựng $AQ \perp DE$ và $CH \perp DE$. Dựng $BG \perp AQ$ và $BG$ cắt $CH$ tại $J$. Chứng minh tương tự trên, $\triangle APC = \triangle BKE$, ta được $QGJH$ là hình vuông phải dựng.
- *Cách 2:* Kẻ $AF \perp AC$ và lấy $AF = AC$. Dựng hình bình hành $AFBE$ rồi dựng tiếp như cách 1.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/301/figures/hinh-thmm-6-ao-nghien.svg' | relative_url }}" alt="Hình 6: Thiết kế ao hình vuông của Nghiên">
  <figcaption>Hình 6: Thiết kế của Nghiên</figcaption>
</figure>

Các bạn có lời giải đúng được nhận tặng phẩm: 1. Phạm Toàn Thắng (8B, THCS Trần Mai Ninh, Tp. Thanh Hóa); 2. Nguyễn Văn Hoàng (11A, THPT Hoằng Hóa II, Thanh Hóa). *(Phi Phi)*
