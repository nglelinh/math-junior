---
layout: thtt_article
title: "Hình hoa năm cánh & Giải đáp «Phủ hình vuông bằng ba hình nhỏ bằng nhau»"
slug: "16-toan-hoc-muon-mau"
section: "Toán học muôn màu"
author: "Phi Phi"
issue: 345
month: "03"
year: 2006
magazine_pages: "Bìa 3, 5"
pages: "Bìa 3, 5"
lang: vi
permalink: /thtt/345/16-toan-hoc-muon-mau/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/345/photos/banner-toan-hoc-muon-mau.webp' | relative_url }}" alt="Chuyên mục Toán học muôn màu">
</figure>

## Hình hoa năm cánh

Để chuẩn bị cho ngày hội (FESTIVAL), một nhóm thanh niên dự định làm một hình hoa năm cánh từ năm hình tròn bằng nhau tâm $O_i$ bán kính $r$ ($i = 1, 2, 3, 4, 5$) để năm hình tròn này tạo nên các cánh hoa của một hình tròn lớn tâm $O$, nghĩa là từng cặp đường tròn $(O_i)$ và $(O_{i+1})$ ($i = 1, 2, 3, 4$), $(O_1)$ và $(O_5)$ có điểm chung $A_i$ và $B_i$ tương ứng, với $OA_i \ge OB_i$ ($i = 1, 2, 3, 4, 5$), sao cho năm điểm $A_1, A_2, A_3, A_4, A_5$ cùng nằm trên đường tròn lớn tâm $O$ như ở hình 1. Gọi $S$ là diện tích hình tròn lớn tâm $O$ bán kính $OA_1$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/345/figures/thmm-hinh-1.svg' | relative_url }}" alt="Hình 1 — Hình hoa năm cánh">
  <figcaption>Hình 1</figcaption>
</figure>

**Dành cho bạn đọc:**

1) Cần sắp xếp năm hình tròn tâm $O_i$ ($i = 1, 2, 3, 4, 5$) như thế nào để $S$ lớn nhất và tính $S$ lúc đó theo $r$ (lấy ba chữ số thập phân)?

2) Xét trường hợp $OO_i = OA_i$ với $i = 1, 2, 3, 4, 5$. Gọi $S_c$ là diện tích của năm cánh hoa hình trăng khuyết, nghĩa là phần mặt phẳng bị giới hạn bởi đường tròn tâm $O$ và các cung tròn $A_i C_{i+1} A_{i+1}$ ($i = 1, 2, 3, 4$), cung tròn $A_1 C_1 A_5$ (xem bìa 1). Tính tỉ số $\dfrac{S_c}{S}$.

## Giải đáp: Phủ hình vuông bằng ba hình nhỏ bằng nhau

*(Đề đăng trên THTT số 342 tháng 12.2005)*

Giả sử cửa sổ là hình vuông $ABCD$. Để ba hình nhỏ phủ kín cửa sổ thì cần sắp xếp sao cho một hình nhỏ phủ một góc của hình vuông $ABCD$ (chẳng hạn góc chứa đỉnh $A$), và phần còn lại dọc theo cạnh $BC$ và dọc theo cạnh $CD$ được phủ nốt bởi hai hình nhỏ còn lại. *(Bạn đọc tự xét nếu phủ theo cách khác thì không tốt bằng).*

### 1) Phủ $ABCD$ bằng ba hình vuông nhỏ $AEFG$, $CHKP$ và $CMNQ$ (h. 2)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/345/figures/thmm-hinh-2.svg' | relative_url }}" alt="Hình 2 — Phủ hình vuông bằng ba hình vuông nhỏ">
  <figcaption>Hình 2</figcaption>
</figure>

Đặt $AB = BC = a$ và $AE = AG = KH = HC = CM = xa$ (với $0 < x < 1$). Ta có $\widehat{BCH} = \widehat{EBK}$ (hai góc có cạnh tương ứng vuông góc) nên hai tam giác vuông $BCH$ và $EBK$ đồng dạng, suy ra:

$$\frac{KB}{HC} = \frac{EB}{BC} = \frac{a - xa}{a} = 1 - x,$$

$$\frac{BH}{KH} = \frac{KH - KB}{KH} = 1 - \frac{KB}{KH} = 1 - \frac{KB}{HC} = x \implies BH = x \cdot KH = x^2 a.$$

Trong tam giác vuông $BCH$ ta có $BH^2 + HC^2 = BC^2$ hay $x^4 a^2 + x^2 a^2 = a^2 \Rightarrow x^4 + x^2 - 1 = 0$.

Giải ra được $x = \sqrt{\dfrac{\sqrt{5} - 1}{2}} \approx 0{,}7861$. Với $AB = a = 100\text{ (cm)}$ thì $AE = KH = xa \approx 79\text{ (cm)}$.

### 2) Phủ $ABCD$ bằng ba hình tròn nhỏ đường kính $GE, CE, CG$ (h. 3)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/345/figures/thmm-hinh-3.svg' | relative_url }}" alt="Hình 3 — Phủ hình vuông bằng ba hình tròn nhỏ">
  <figcaption>Hình 3</figcaption>
</figure>

Đặt $AB = BC = a$ và $d = GE = CE = CG$, $AE = ya$ (với $0 < y < 1$).

- Trong $\triangle AGE$ vuông cân có $d^2 = 2y^2 a^2$.
- Trong $\triangle EBC$ vuông có $d^2 = a^2 + (1 - y)^2 a^2$.

Từ đó $a^2 + (1 - y)^2 a^2 = 2y^2 a^2 \Rightarrow y^2 + 2y - 2 = 0$. Giải ra được $y = \sqrt{3} - 1 \approx 0{,}7321$. Với $AB = a = 100\text{ (cm)}$ thì:

$$d = GE = AE\sqrt{2} = \sqrt{2}\,ya = \sqrt{2}(\sqrt{3} - 1)a \approx 104\text{ (cm)}.$$

*Phi Phi*
