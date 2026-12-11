---
layout: thtt_article
title: "Giải trí toán học: Giải đáp bài «Hình vuông chia thành bảy hình vuông» — Xóa những chữ số nào?"
slug: "15-giai-tri-toan-hoc"
section: "Giải trí toán học"
author: "Bình Phương, Việt Ngọc"
issue: 275
month: "05"
year: 2000
magazine_pages: "Bìa 3"
pages: "Bìa 3"
lang: vi
permalink: /thtt/275/15-giai-tri-toan-hoc/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/275/photos/banner-giai-tri.webp' | relative_url }}" alt="Chuyên mục Giải trí toán học">
</figure>

## Giải đáp bài «Hình vuông chia thành bảy hình vuông»

Cách giải dựa vào cách ghép hình minh họa định lí Pitago: Nếu $a^2 = b^2 + c^2$ thì hình vuông cạnh $a$ phân chia được thành $2$ hình vuông cạnh bằng $b$ và $c$.

Ta phân chia hình vuông $ABCD$ có cạnh bằng $\sqrt{7}$ (đơn vị), diện tích bằng $7$ theo các bước sau:
- *Bước 1:* Vì $7 = 4 + 3$ nên chia hình vuông cạnh bằng $\sqrt{7}$ thành $2$ hình vuông cạnh bằng $2$ và $\sqrt{3}$.
- *Bước 2:* Chia hình vuông cạnh bằng $2$ thành $4$ hình vuông cạnh bằng $1$.
- *Bước 3:* Vì $3 = 2 + 1$ nên chia hình vuông cạnh bằng $\sqrt{3}$ thành $2$ hình vuông cạnh bằng $\sqrt{2}$ và $1$.
- *Bước 4:* Vì $2 = 1 + 1$ nên chia hình vuông cạnh bằng $\sqrt{2}$ thành $2$ hình vuông cạnh bằng $1$ (cắt theo hai đường chéo).

Dưới đây chỉ trình bày bước 1, bước 3.

### Bước 1 (xem Hình 1)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/275/figures/giai-tri-275-h1.svg' | relative_url }}" alt="Hình 1 — Chia hình vuông cạnh căn 7 thành hai hình vuông cạnh 2 và căn 3">
  <figcaption>Hình 1</figcaption>
</figure>

- Dựng $\triangle AED$ vuông tại đỉnh $E$ ($E$ nằm trong $ABCD$) sao cho $DE = 2$, $AE = \sqrt{3}$.
- Dựng hình vuông $AEHK$ ($H$ thuộc $DE$) cạnh bằng $\sqrt{3}$.
- Dựng hình vuông $DEMN$ ($E$ thuộc $AM$) cạnh bằng $2$.

Dễ dàng thấy $\triangle AKI = \triangle BFP$, $\triangle DIH = \triangle CPM$, $\triangle DCN = \triangle ABF$, ba điểm $N, C, M$ thẳng hàng, nghĩa là hình vuông $ABCD$ phân chia được thành $2$ hình vuông $AEHK$ và $DEMN$.

### Bước 3 (xem Hình 2)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/275/figures/giai-tri-275-h2.svg' | relative_url }}" alt="Hình 2 — Chia hình vuông cạnh căn 3 thành hai hình vuông cạnh căn 2 và 1">
  <figcaption>Hình 2</figcaption>
</figure>

- Dựng $\triangle AKQ$ vuông tại đỉnh $Q$ ($Q$ nằm trong $AEHK$) sao cho $AQ = 1$, $KQ = \sqrt{2}$.
- Dựng hình vuông $AQXS$ ($X$ thuộc $KQ$) cạnh bằng $1$.
- Dựng hình vuông $KQYZ$ ($Q$ thuộc $AY$) cạnh bằng $\sqrt{2}$. Dễ dàng thấy $\triangle AST = \triangle ERV$, $\triangle KTX = \triangle HVY$, $\triangle KHZ = \triangle AER$, ba điểm $Z, H, Y$ thẳng hàng, nghĩa là hình vuông $AEHK$ phân chia được thành $2$ hình vuông $AQXS$ và $KQYZ$.

Có thể phân tích số $7$ theo nhiều kiểu khác nhau, ta nên chọn cách nào để phân chia hình vuông thành ít mảnh nhất. Nhiều bài cho lời giải chưa chặt chẽ. Các bạn Trần Bá Hậu, Nguyễn Lan Tuyết (11 khối PT chuyên Toán – Tin, ĐHSP Vinh) đã ghép được $7$ hình vuông cạnh bằng $1$ thành hình vuông cạnh bằng $\sqrt{7}$ mà đáng lẽ cần phải làm ngược lại. — *Bình Phương*

## Xóa những chữ số nào?

Người ta viết số $123456789$ lên bảng và yêu cầu bạn hãy xóa đi $3$ chữ số để số còn lại trên bảng là số chính phương. Bạn có thực hiện được không? — *Việt Ngọc*
