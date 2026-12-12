---
layout: thtt_article
title: "Quân mã đi trên bàn cờ hình chữ thập & Giải đáp: Đặt bi trên bảng"
slug: "10-toan-hoc-muon-mau-quan-ma-di-tren-ban-co-hinh-chu-thap"
section: "Toán học muôn màu"
author: "Phi Phi"
issue: 340
month: "10"
year: 2005
magazine_pages: "15"
pages: "15"
lang: vi
permalink: /thtt/340/10-toan-hoc-muon-mau-quan-ma-di-tren-ban-co-hinh-chu-thap/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/340/photos/banner-toan-hoc-muon-mau.webp' | relative_url }}" alt="Chuyên mục Toán học muôn màu">
</figure>

## Quân mã đi trên bàn cờ hình chữ thập

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/340/figures/thmm-hinh-1-quan-ma.svg' | relative_url }}" alt="Hình 1 — Bàn cờ hình chữ thập gồm 20 ô vuông và đường đi của quân mã">
  <figcaption>Hình 1</figcaption>
</figure>

Trên bàn cờ hình chữ thập ở hình 1 tạo bởi các ô vuông bằng nhau (cạnh có độ dài $1$), một quân mã đi từ tâm ô vuông này sang tâm ô vuông khác theo quy tắc đường chéo hình chữ nhật kích thước $1 \times 2$ sao cho đi qua mỗi ô vuông không quá một lần và phải đi liên tiếp để đường đi tạo thành một đường gấp khúc (ô xuất phát được chọn tùy ý).

### Dành cho bạn đọc

1. Chứng minh rằng quân mã không thể đi liên tiếp mà qua được tất cả các ô của hình chữ thập.
2. Bạn hãy chỉ ra cách đi liên tiếp của quân mã qua nhiều ô nhất của hình chữ thập.

## Giải đáp: Đặt bi trên bảng

*(Đề đăng trên THTT số 337, tháng 7/2005)*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/340/figures/thmm-hinh-2-dat-bi.svg' | relative_url }}" alt="Hình 2 — Đánh dấu tâm các ô vuông Ai, Bj, Ck trên bảng hình chữ thập">
  <figcaption>Hình 2</figcaption>
</figure>

Gọi tâm các ô vuông trên bảng ở hình 2 là $A_i$ ($i = 1, 2, \dots, 8$), $B_j$ ($j = 1, 2, \dots, 8$), $C_k$ ($k = 1, 2, 3, 4$). Có tất cả 21 hình vuông với các đỉnh nêu trên, gồm 9 hình vuông tạo bởi 4 ô vuông có một đỉnh chung và 12 hình vuông lớn hơn là:

- (1) $A_1 A_3 A_5 A_7$; (2) $A_2 A_4 A_6 A_8$; (3) $B_1 B_3 B_5 B_7$; (4) $B_2 B_4 B_6 B_8$;
- (5) $A_1 A_8 B_6 B_3$; (6) $A_2 B_8 B_5 A_3$; (7) $B_1 A_7 A_6 B_4$; (8) $B_2 B_7 A_5 A_4$;
- (9) $B_1 B_8 C_4 C_2$; (10) $B_2 C_1 C_3 B_3$; (11) $C_1 B_7 B_6 C_3$; (12) $C_2 C_4 B_5 B_4$.

Từ yêu cầu đề bài ta có hai khẳng định sau:

1. **Không thể đặt ít hơn 6 viên bi.** Thật vậy, hình vuông $C_1 C_2 C_3 C_4$ và 4 hình vuông (1), (2), (3), (4) có các đỉnh phân biệt nên phải đặt 5 viên bi vào đỉnh của 5 hình vuông đó. Xét các hình vuông có các đỉnh $B_j$ và $C_k$: chỉ có 1 viên bi ở $C_1 C_2 C_3 C_4$ và 2 viên bi ở (3), (4), trong khi có đến 4 hình vuông (9), (10), (11), (12), do đó ít nhất một trong bốn hình vuông này chưa có viên bi nào.
2. **Có cách đặt 6 viên bi thỏa mãn yêu cầu.** Chẳng hạn đặt 6 viên bi vào các điểm $A_1, A_4, B_4, B_5, B_8, C_1$.

**Các bạn có lời giải tốt:** Nguyễn Mạnh Nhất, Nguyễn Bá Dũng (12A1, THPT Thuận Thành 1, Bắc Ninh), Nguyễn Thị Lan (12 chuyên Anh, THPT chuyên Bắc Ninh), Trần Khắc Dũng (11B, THPT Anh Sơn 1, Nghệ An), Đỗ Thị Thu (9A, THCS Hải Hậu, Nam Định), Trịnh Văn Hoàng (10C1, THPT Hoằng Hóa 2, Thanh Hóa).

*PHI PHI*
