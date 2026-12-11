---
layout: thtt_article
title: "Toán học muôn màu: Xếp hình — Giải đáp «Chiếc quạt thần diệu»"
slug: "13-toan-hoc-muon-mau-xep-hinh"
section: "Toán học muôn màu"
author: "Phi Phi"
issue: 314
month: "08"
year: 2003
magazine_pages: "Bìa 3"
pages: "Bìa 3"
lang: vi
permalink: /thtt/314/13-toan-hoc-muon-mau-xep-hinh/
---

## XẾP HÌNH

Bạn hãy lấy một miếng bìa hình chữ nhật kích thước $4 \times 5$ ô vuông và cắt thành $6$ miếng như hình 1.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/314/figures/bia3-xep-hinh-6-mieng.svg' | relative_url }}" alt="Hình 1: Miếng bìa 4x5 cắt thành 6 miếng">
  <figcaption>Hình 1</figcaption>
</figure>

**Dành cho bạn đọc:**
1. Bạn hãy xếp đủ $6$ miếng trên thành mỗi hình sau:
   a) Tam giác vuông \qquad b) Hình vuông \qquad c) Hình thang \qquad d) Hình bình hành
2. Bạn có thể xếp thành các hình khác (có ý nghĩa nào đó) không?

## Giải đáp: CHIẾC QUẠT THẦN DIỆU

Ta thay các câu trả lời **có** bởi số **1**, **không** bởi số **0**. Chú ý rằng 2 cột số thuộc cùng một rẻ quạt gồm các số khác nhau nên có thể xếp 2 cột đó thành một cột. Lúc đó 5 rẻ quạt từ trái sang phải gọi là $E, D, C, B, A$ và câu trả lời trong hai cột cùng một rẻ quạt nếu là $0, 0$ thì coi là $0$, nếu là $0, 1$ hoặc $1, 0$ thì coi là $1$.

Mỗi số $n$ từ $1$ đến $31$ được viết trong hệ cơ số $2$ như sau:
$$n = a_4 \cdot 2^4 + a_3 \cdot 2^3 + a_2 \cdot 2^2 + a_1 \cdot 2 + a_0 \cdot 1,$$
trong đó $a_i$ ($0 \le i \le 4$) bằng $0$ hoặc $1$. Chẳng hạn $19 = 1 \cdot 2^4 + 0 \cdot 2^3 + 0 \cdot 2^2 + 1 \cdot 2 + 1 \cdot 1$ ứng với một bộ 5 số ở 5 rẻ quạt từ trái sang phải là $(1, 0, 0, 1, 1)$. Ở dưới mỗi rẻ quạt $E, D, C, B, A$ ta ghi nhớ bộ số $(16, 8, 4, 2, 1)$ thì sau khi có câu trả lời dễ dàng tính được số đang nghĩ là $1 \cdot 16 + 0 \cdot 8 + 0 \cdot 4 + 1 \cdot 2 + 1 \cdot 1 = 19$. Mặt khác khi lập 5 cột số $E, D, C, B, A$ thì số $19$ có mặt ở ba cột $E, B, A$.

Với 6 rẻ quạt từ trái sang phải với các số tương ứng $F(32), E(16), D(8), C(4), B(2), A(1)$, mỗi rẻ quạt chia thành 2 cột số mỗi cột gồm 16 số như ở bảng dưới đây sẽ đoán được số đang nghĩ từ $1$ đến $63$:

| F (32) | | E (16) | | D (8) | | C (4) | | B (2) | | A (1) | |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 32 | 48 | 16 | 48 | 8 | 40 | 4 | 36 | 2 | 34 | 1 | 33 |
| 33 | 49 | 17 | 49 | 9 | 41 | 5 | 37 | 3 | 35 | 3 | 35 |
| 34 | 50 | 18 | 50 | 10 | 42 | 6 | 38 | 6 | 38 | 5 | 37 |
| 35 | 51 | 19 | 51 | 11 | 43 | 7 | 39 | 7 | 39 | 7 | 39 |
| 36 | 52 | 20 | 52 | 12 | 44 | 12 | 44 | 10 | 42 | 9 | 41 |
| 37 | 53 | 21 | 53 | 13 | 45 | 13 | 45 | 11 | 43 | 11 | 43 |
| 38 | 54 | 22 | 54 | 14 | 46 | 14 | 46 | 14 | 46 | 13 | 45 |
| 39 | 55 | 23 | 55 | 15 | 47 | 15 | 47 | 15 | 47 | 15 | 47 |
| 40 | 56 | 24 | 56 | 24 | 56 | 20 | 52 | 18 | 50 | 17 | 49 |
| 41 | 57 | 25 | 57 | 25 | 57 | 21 | 53 | 19 | 51 | 19 | 51 |
| 42 | 58 | 26 | 58 | 26 | 58 | 22 | 54 | 22 | 54 | 21 | 53 |
| 43 | 59 | 27 | 59 | 27 | 59 | 23 | 55 | 23 | 55 | 23 | 55 |
| 44 | 60 | 28 | 60 | 28 | 60 | 28 | 60 | 26 | 58 | 25 | 57 |
| 45 | 61 | 29 | 61 | 29 | 61 | 29 | 61 | 27 | 59 | 27 | 59 |
| 46 | 62 | 30 | 62 | 30 | 62 | 30 | 62 | 30 | 62 | 29 | 61 |
| 47 | 63 | 31 | 63 | 31 | 63 | 31 | 63 | 31 | 63 | 31 | 63 |

Rất nhiều bạn đã gửi lời giải đúng. Các bạn có lời giải thích rõ ràng và gửi bài sớm được nhận tặng phẩm: Trần Thị Thắm Ngọc (Nghệ An), Nguyễn Văn Ngọc (Bắc Ninh), Nguyễn Tiến Dũng (Hải Dương), Trương Hoàng Long (Quảng Bình), Ngô Công Trường (Thừa Thiên – Huế), Lê Tôn Chánh (Bình Định), Nguyễn Lệnh Quân (Hà Nội), Nguyễn Trung Kiên (Hà Nội).

*PHI PHI*
