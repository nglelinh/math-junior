---
layout: thtt_article
title: "Sắp xếp 12 số & Giải đáp bài «Đường đi ngắn nhất»"
slug: "12-giai-tri-toan-hoc-sap-xep-12-so-va-duong-di-ngan-nhat"
section: "Giải trí toán học"
author: "Đan Quỳnh"
issue: 373
month: "07"
year: 2008
magazine_pages: "29"
pages: "29"
lang: vi
permalink: /thtt/373/12-giai-tri-toan-hoc-sap-xep-12-so-va-duong-di-ngan-nhat/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/373/photos/banner-giai-tri-toan-hoc.webp' | relative_url }}" alt="Chuyên mục Giải trí toán học">
</figure>

## Sắp xếp 12 số

Hãy điền 12 số từ $1$ đến $12$ vào các hình tròn ở hình bên sao cho:

- Tổng bốn số trong bốn hình tròn xếp theo hàng ngang hoặc theo cột dọc đều bằng nhau;
- Tổng bốn số trong bốn hình tròn sao cho mỗi hình tiếp xúc với hai hình trong số đó đều bằng nhau.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/373/figures/fig-12-sap-xep-12-so.svg' | relative_url }}" alt="Hình vẽ bài toán Sắp xếp 12 số">
  <figcaption>Sơ đồ 12 hình tròn cần điền số</figcaption>
</figure>

## Giải đáp bài: Đường đi ngắn nhất

*(Đề đăng trên THTT số 369, tháng 3/2008)*

Với mỗi điểm là đầu mút của một số chẵn ($2n$) đoạn đường (các điểm $B, D, K$) thì số đoạn đường đi vào bằng số đoạn đường đi ra (bằng $n$) nên chỉ cần đi qua một lần các đoạn đường nối với đỉnh đó.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/373/figures/fig-12-duong-di-ngan-nhat.svg' | relative_url }}" alt="Sơ đồ bài toán Đường đi ngắn nhất">
  <figcaption>Sơ đồ các đoạn đường nối 9 điểm $A, B, C, D, E, F, G, H, K$</figcaption>
</figure>

Với mỗi điểm là đầu mút của một số lẻ ($2n - 1$) đoạn đường (các điểm $A, C, E, F, G, H$) thì sau $n$ lần đi vào và $n$ lần đi ra phải đi lặp lại một đoạn đường nào đó. Các cặp điểm có đoạn đường nối liền nhau như thế là $(E, F)$, $(G, H)$, $(A, C)$, do đó ta chọn các đường đi lặp lại là $EF$ và $GH$, còn đoạn $AC$ không cần lặp lại khi xuất phát từ $A$ và kết thúc ở $C$.

Một cách đi là

$$ABCFBEFEKFGKHGHDGCADC.$$

Tổng số độ dài đường đi của cách đi đó là

$$45 \cdot 2 + 50 \cdot 2 + 68 \cdot 2 + 36 \cdot 3 + 60 \cdot 3 + 48 \cdot 3 + 14 \cdot 2 + 32 \cdot 2 + 27$$

$$= 209 \cdot 2 + 144 \cdot 3 + 27 = 877 \text{ (km)}.$$

*Chú ý:* Có nhiều cách chọn đường đi với tổng số độ dài là $877\text{ km}$.

**Các bạn có lập luận đúng là:**
1. Nguyễn Trường Giang, 9A2, THPT Giấy Phong Châu, Phù Ninh, **Phú Thọ**.
2. Nguyễn Hữu Thanh, 10A1 Toán, khối THPT chuyên ĐHKHTN, ĐHQG **Hà Nội**.
3. Vũ Hồng Thái, 11 Toán, THPT chuyên **Bắc Ninh**.
4. Nguyễn Văn Thiệu, 10A4, K62, THPT Ngô Sĩ Liên, TP. **Bắc Giang**.
5. Phạm Minh Khoa, 11A1, THPT Diễn Châu 3, Diễn Châu, **Nghệ An**.
6. Nguyễn Văn Dụng, L10, Thôn Tân Trại 1, Vĩnh Giang, Vĩnh Linh, **Quảng Trị**.
