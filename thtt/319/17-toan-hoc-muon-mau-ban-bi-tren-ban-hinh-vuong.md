---
layout: thtt_article
title: "Toán học muôn màu: Bắn bi trên bàn hình vuông — Giải đáp «Phân chia hình vuông thành các hình vuông»"
slug: "17-toan-hoc-muon-mau-ban-bi-tren-ban-hinh-vuong"
section: "Toán học muôn màu"
author: "Phi Phi"
issue: 319
month: "01"
year: 2004
magazine_pages: "Bìa 3"
pages: "Bìa 3"
lang: vi
permalink: /thtt/319/17-toan-hoc-muon-mau-ban-bi-tren-ban-hinh-vuong/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/319/photos/banner-toan-hoc-muon-mau.webp' | relative_url }}" alt="Chuyên mục Toán học muôn màu">
</figure>

### BẮN BI TRÊN BÀN HÌNH VUÔNG

Trên một bàn gỗ phẳng nhẵn hình vuông $ABCD$ kích thước $9 \times 9$ ô vuông, xung quanh có thành phẳng cao hơn viên bi, người ta bắn bi từ $A$ theo hướng $AC$ để cuối cùng viên bi rơi vào hố $C$. Viên bi (nhẹ) đập vào thành bàn hoặc đập vào vật chắn $E, F$ (rất nặng) nằm theo chiều ngang thì đổi hướng sao cho góc tới bằng góc phản xạ như ở hình 1 (nhưng chưa đi qua hết các ô vuông).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/319/figures/thmm-hinh1-ban-bi.svg' | relative_url }}" alt="Bàn hình vuông 9x9 với hai vật chắn ngang E, F và đường đi của viên bi từ A đến C">
  <figcaption>Hình 1</figcaption>
</figure>

**Dành cho bạn đọc:** Phải đặt ít nhất là bao nhiêu vật chắn nằm ngang sao cho viên bi đi từ $A$ đến $C$ và đi qua một đường chéo của tất cả các ô vuông? Cách đặt các vật chắn đó như thế nào?

### Giải đáp: PHÂN CHIA HÌNH VUÔNG THÀNH CÁC HÌNH VUÔNG

Có nhiều cách phân chia hình vuông $ABCD$ kích thước $13 \times 13$ ô vuông thành $k = 12$ hình vuông, chẳng hạn như ở hình 2 (ô vuông lớn nhất $a^2 = 9^2$), hình 3 ($a^2 = 8^2$).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/319/figures/thmm-hinh2-13x13.svg' | relative_url }}" alt="Hình 2: Phân chia hình vuông 13x13 thành 12 hình vuông với ô lớn nhất 9x9">
  <figcaption>Hình 2 ($k = 12$, ô vuông lớn nhất $9^2$)</figcaption>
</figure>

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/319/figures/thmm-hinh3-13x13.svg' | relative_url }}" alt="Hình 3: Phân chia hình vuông 13x13 thành 12 hình vuông với ô lớn nhất 8x8">
  <figcaption>Hình 3 ($k = 12$, ô vuông lớn nhất $8^2$)</figcaption>
</figure>

Chú ý rằng nếu ô vuông lớn nhất $a^2$ với $a \ge 7$ thì chỉ có $1$ ô vuông lớn nhất và nó phải nằm ở một góc của $ABCD$ vì nếu không thì $k > 11$. Sau khi xếp $1$ ô vuông $a^2 = 7^2$, $2$ ô $b^2 = 6^2$ ở ba góc hình vuông $ABCD$ thì còn hình diện tích $48$ ô vuông (hình vuông $7^2 = 49$ ô nhưng khuyết một góc) mà ta có thể phân chia thành $8$ ô vuông (có thể $9$ ô vuông) như ở hình 4 (hoặc lấy đối xứng qua $AC$), lúc đó $k = 11$ nhỏ nhất và:
$$13^2 = 1\cdot 7^2 + 2\cdot 6^2 + 1\cdot 4^2 + 2\cdot 3^2 + 3\cdot 2^2 + 2\cdot 1^2.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/319/figures/thmm-hinh4-13x13.svg' | relative_url }}" alt="Hình 4: Phân chia hình vuông 13x13 thành 11 hình vuông nhỏ nhất">
  <figcaption>Hình 4 ($k = 11$ nhỏ nhất)</figcaption>
</figure>

*Các bạn được nhận tặng phẩm:*
1. Phạm Anh Tuấn, 11A3, THPT số 3 Quảng Trạch, Quảng Bình.
2. Nguyễn Viết Dũng, 11B, THPT Hoàng Mai, Quỳnh Thiện, Quỳnh Lưu, Nghệ An.

*Phi Phi*
