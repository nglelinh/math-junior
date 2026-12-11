---
layout: thtt_article
title: "Thiết kế ao hình vuông & Giải đáp «Sắp xếp đèn trang trí»"
slug: "01-thiet-ke-ao-hinh-vuong"
section: "Toán học muôn màu"
author: "Phi Phi"
issue: 298
month: "04"
year: 2002
magazine_pages: "Bìa 2"
pages: "Bìa 2"
lang: vi
permalink: /thtt/298/01-thiet-ke-ao-hinh-vuong/
---

## Thiết kế ao hình vuông

Trong mảnh vườn của một bác nông dân có $1$ cái ao và $4$ cây lưu niên $A, B, C, D$. Bác nhờ $3$ bạn Định, Khảo, Nghiên thiết kế ao mới hình vuông mà vẫn giữ lại $4$ cây, trong đó có ít nhất $3$ cây trên bờ ao. (Trên bản vẽ cây nằm trên cạnh hình vuông vì chưa tính đến bờ ao).

Bạn Định thiết kế ngay ao hình vuông có $1$ cạnh đi qua $2$ cây $A, D$ như hình 1. Bác nông dân chưa thật vừa ý.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/298/figures/fig-298-01-ao-hinh-vuong.svg' | relative_url }}" alt="Hình 1: Thiết kế ao hình vuông của bạn Định đi qua 4 cây A, B, C, D">
  <figcaption>Hình 1</figcaption>
</figure>

### Dành cho bạn đọc

- **Khảo thiết kế:** cây $A$ là đỉnh, còn $2$ cây $B, C$ nằm trên $2$ cạnh ao.
- **Nghiên thiết kế:** mỗi cây nằm trên một cạnh ao.

Các bạn hãy trình bày thiết kế của Khảo, Nghiên cùng với cách vẽ và gửi về Tòa soạn sớm để nhận tặng phẩm.

## Giải đáp: Sắp xếp đèn trang trí

Để tiện lập luận ta ghi số vị trí các đèn như hình 2 và viết tắt là đỏ (**Đ**); vàng (**V**), lam (**L**), tím (**T**). Khi quay hình đi một bội của $90^\circ$ thì vị trí các đỉnh $(1\;2\;3\;4)$ chuyển thành các vị trí $(2\;3\;4\;1)$, $(3\;4\;1\;2)$, $(4\;1\;2\;3)$ nhưng vẫn là $1$ cách sắp xếp màu đèn nên ta chỉ nêu ra các cách sắp xếp màu đèn ở $(1\;2\;3\;4)$ là đủ.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/298/figures/fig-298-01-den-h2.svg' | relative_url }}" alt="Hình 2: Đánh số vị trí 1, 2, 3, 4 của các đèn trên hình vuông và bát giác">
  <figcaption>Hình 2</figcaption>
</figure>

Xét $3$ trường hợp:

**1) Ở hình vuông $(1\;2\;3\;4)$ có đủ $4$ màu** thì xảy ra $6$ trường hợp:
- $(\text{Đ V L T})$, $(\text{Đ V T L})$, $(\text{Đ L V T})$
- $(\text{Đ L T V})$, $(\text{Đ T L V})$, $(\text{Đ T V L})$

Ở mỗi trường hợp trên có $2$ cách xếp màu như ở hình 3. Vậy có $6 \times 2 = 12$ cách xếp.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/298/figures/fig-298-01-den-h3.svg' | relative_url }}" alt="Hình 3: Hai cách xếp màu đèn khi hình vuông có đủ 4 màu">
  <figcaption>Hình 3</figcaption>
</figure>

**2) Ở hình vuông $(1\;2\;3\;4)$ có đúng $3$ màu** thì xảy ra $12$ trường hợp:
- $(\text{Đ V Đ L})$, $(\text{Đ V Đ T})$, $(\text{Đ L Đ T})$
- $(\text{V L V T})$, $(\text{V L V Đ})$, $(\text{V T V Đ})$
- $(\text{L T L Đ})$, $(\text{L T L V})$, $(\text{L Đ L V})$
- $(\text{T Đ T V})$, $(\text{T Đ T L})$, $(\text{T V T L})$

Ở mỗi trường hợp trên có $4$ cách xếp màu như ở hình 4. Vậy có $12 \times 4 = 48$ cách xếp.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/298/figures/fig-298-01-den-h4.svg' | relative_url }}" alt="Hình 4: Bốn cách xếp màu đèn khi hình vuông có đúng 3 màu">
  <figcaption>Hình 4</figcaption>
</figure>

**3) Ở hình vuông $(1\;2\;3\;4)$ có đúng $2$ màu** thì xảy ra $6$ trường hợp sau:
- $(\text{Đ V Đ V})$, $(\text{Đ L Đ L})$, $(\text{Đ T Đ T})$, $(\text{V L V L})$, $(\text{V T V T})$, $(\text{L T L T})$.

Ở mỗi trường hợp trên có $4$ cách xếp màu như ở hình 5. Vậy có $6 \times 4 = 24$ cách xếp.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/298/figures/fig-298-01-den-h5.svg' | relative_url }}" alt="Hình 5: Bốn cách xếp màu đèn khi hình vuông có đúng 2 màu">
  <figcaption>Hình 5</figcaption>
</figure>

Tổng cộng có: $12 + 48 + 24 = 84$ cách sắp xếp màu đèn.

*Hai bạn có lập luận đúng được nhận tặng phẩm là:*
1) Nguyễn Văn Hoàng, 11A, THPT Hoằng Hóa II, Thanh Hóa.
2) Lương Tiến Dũng, 12A, THPT NK Ngô Sĩ Liên, Bắc Giang.

*PHI PHI*
