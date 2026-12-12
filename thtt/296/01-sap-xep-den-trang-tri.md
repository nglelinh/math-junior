---
layout: thtt_article
title: "Sắp xếp đèn trang trí & Giải đáp: Đo diện tích hình đa giác"
slug: "01-sap-xep-den-trang-tri"
section: "Toán học muôn màu"
author: "Phi Phi"
issue: 296
month: "02"
year: 2002
magazine_pages: "Bìa 2"
pages: "Bìa 2"
lang: vi
permalink: /thtt/296/01-sap-xep-den-trang-tri/
---

## Sắp xếp đèn trang trí

Có $8$ chiếc đèn với các màu Đỏ, Vàng, Lam, Tím, mỗi màu có $2$ chiếc đèn. Để đón mừng năm mới bạn cần sắp xếp $8$ chiếc đèn vào các đỉnh của một khung hình bát giác đều sao cho $2$ đèn kề nhau (nghĩa là có đoạn thẳng nối chúng như ở Hình 1) thì không cùng màu. Hai cách sắp xếp màu đèn coi là giống nhau nếu như khi quay cách sắp xếp này đi một bội của $45^\circ$ quanh tâm hình bát giác thì được cách sắp xếp kia.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/296/figures/fig-01-bat-giac-den.svg' | relative_url }}" alt="Hình 1: Khung bát giác đều 8 đèn trang trí">
  <figcaption>Hình 1</figcaption>
</figure>

**Dành cho bạn đọc**

Có tất cả bao nhiêu cách sắp xếp màu đèn khác nhau? Bạn hãy mô tả hoặc vẽ các cách sắp xếp màu đèn như thế.

## Giải đáp: Đo diện tích hình đa giác

Để chỉ có rất ít phép đo và tính toán ta chuyển việc đo diện tích hình đa giác $ABCDEFGH$ về đo diện tích hình tam giác $DC'E'$ (Hình 2) như sau:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/296/figures/fig-01-do-dien-tich.svg' | relative_url }}" alt="Hình 2: Quy đổi diện tích đa giác ABCDEFGH về tam giác DC'E'">
  <figcaption>Hình 2</figcaption>
</figure>

Kẻ $DK \perp AH$. Nối $CA$. Kẻ $BB' \parallel CA$ với $B'$ thuộc đường thẳng $AH$ thì $S(ABC) = S(AB'C) \implies S(KDCBA) = S(KDCB')$. Nối $DB'$. Kẻ $CC' \parallel DB'$ với $C'$ thuộc đường thẳng $AH$ thì $S(DCB') = S(DC'B') \implies S(KDCB') = S(KDC')$.

Vậy $S(KDCBA) = S(KDC')$ (1).

Làm tương tự ta có $S(KDEFGH) = S(KDEFG') = S(KDEF') = S(KDE')$ (2).

Từ (1) và (2) có $S(ABCDEFGH) = S(KDCBA) + S(KDEFGH) = S(KDC') + S(KDE') = S(DC'E')$.

Tính $S(DC'E') = \dfrac{1}{2}DK \cdot C'E' \approx \dfrac{1}{2}\cdot 16{,}5 \cdot 96 = 792\text{ (mm}^2\text{)}$.

Vì $1\text{ mm}$ trên bản đồ bằng $1000\text{ mm} = 1\text{ m}$ trên thực tế nên diện tích thửa đất $ABCDEFGH$ trên thực tế bằng khoảng $792\text{ m}^2$.

Trong số nhiều bạn gửi lời giải chỉ có $1$ bạn nêu đúng phương pháp đo như trên và được nhận tặng phẩm: **Nguyễn Bá Thành**, 9A1, THCS Chu Văn An, Thanh Hà, Hải Dương.

**PHI PHI**
