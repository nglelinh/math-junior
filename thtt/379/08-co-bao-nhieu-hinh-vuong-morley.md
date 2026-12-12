---
layout: thtt_article
title: "Có bao nhiêu hình vuông Morley?"
slug: "08-co-bao-nhieu-hinh-vuong-morley"
section: "Bạn có biết?"
author: "Trần Đình Viện (Hà Nội)"
issue: 379
month: "01"
year: 2009
magazine_pages: "14–15"
pages: "14–15"
lang: vi
permalink: /thtt/379/08-co-bao-nhieu-hinh-vuong-morley/
---

Chúng ta đã biết kết quả nổi tiếng sau:

**Định lí Morley.** *Cho tam giác $ABC$. Các tia $Aa_1, Aa_2$ chia ba góc $BAC$, các tia $Bb_1, Bb_2$ chia ba góc $ABC$, các tia $Cc_1, Cc_2$ chia ba góc $ACB$ (các tia ở mỗi đỉnh tính theo chiều kim đồng hồ). Gọi $D, E, F$ lần lượt là giao điểm của $Aa_1$ và $Cc_2$, $Aa_2$ và $Bb_1$, $Bb_2$ và $Cc_1$ thì $DEF$ là tam giác đều (Hình 1).*

Tam giác đều $DEF$ được gọi là *tam giác Morley* của tam giác $ABC$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/379/figures/08-hinh-1.svg' | relative_url }}" alt="Hình 1 — Tam giác Morley DEF của tam giác ABC">
  <figcaption>Hình 1</figcaption>
</figure>

Nếu xét thêm các đường chia ba các góc ngoài của tam giác $ABC$ thì giao điểm của chúng tạo thêm nhiều tam giác đều nữa.

Trong cuốn *Lãng mạn toán học* (NXBGD, 1999), GS. Hoàng Quý đã mở rộng khái niệm hình Morley cho các đa giác khác, trong đó có hình vuông:

*Hình vuông Morley của hình vuông $ABCD$ là hình vuông mà các đỉnh là giao điểm của những tia chia ba các góc trong tại bốn đỉnh hình vuông đã cho.*

Vấn đề đặt ra là có tồn tại các hình vuông Morley của hình vuông $ABCD$ hay không, và có tất cả bao nhiêu hình vuông như vậy?

### Cách giải

Trong mặt phẳng tọa độ Descartes vuông góc $Oxy$, chọn $O$ và $a$ lần lượt là tâm và bán kính đường tròn $(O)$ ngoại tiếp hình vuông $ABCD$. Các đỉnh $A, B, C, D$ tương ứng có tọa độ

$$\left(a\cos\left(\frac{\pi}{4} + i\cdot\frac{\pi}{2}\right);\; a\sin\left(\frac{\pi}{4} + i\cdot\frac{\pi}{2}\right)\right)$$

với $i = 0, 1, 2, 3$ (Hình 2).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/379/figures/08-hinh-2.svg' | relative_url }}" alt="Hình 2 — Hình vuông ABCD, tám tia chia ba góc trong và các hình vuông Morley">
  <figcaption>Hình 2</figcaption>
</figure>

Kí hiệu $Aa_1, Aa_2$ là các tia gốc $A$ thỏa mãn $\widehat{DAa_1} = \widehat{BAa_2} = \dfrac{\pi}{6}$. Tương tự lấy các tia $Bb_1, Bb_2$ tại $B$; $Cc_1, Cc_2$ tại $C$; $Dd_1, Dd_2$ tại $D$. Gọi gọn $8$ tia đó là $a_1, a_2, b_1, b_2, c_1, c_2, d_1, d_2$. Tổng số cặp tia không phân biệt thứ tự là $\dfrac{8 \times 7}{2} = 28$ cặp.

Ta có các nhận xét:

- Các đỉnh $A, B, C, D$ là ảnh của $A$ qua các phép quay $(Q_i)$ tâm $O$, góc quay $i\cdot\dfrac{\pi}{2}$ ($i = 0, 1, 2, 3$).
- Các tia $a_1, b_1, c_1, d_1$ lần lượt là ảnh của $a_1$ qua các phép quay $(Q_i)$; tương tự $a_2, b_2, c_2, d_2$ là ảnh của $a_2$ qua $(Q_i)$.
- Trong $28$ cặp tia có $4$ cặp song song: $a_1 \parallel c_1$, $b_1 \parallel d_1$, $a_2 \parallel c_2$, $b_2 \parallel d_2$. Còn lại $24$ cặp tia cắt nhau tạo thành $24$ giao điểm, chia thành $6$ quỹ đạo dưới nhóm phép quay $(Q_i)$.

Vì ảnh của một giao điểm qua các phép quay $(Q_i)$ ($i = 0, 1, 2, 3$) luôn là bốn đỉnh của một hình vuông tâm $O$, ta thu được đúng **$6$ hình vuông Morley** của hình vuông $ABCD$:

1. **Hình vuông $(1)$:** chính là hình vuông $ABCD$ với các đỉnh $A(a_1; a_2)$, $B(b_1; b_2)$, $C(c_1; c_2)$, $D(d_1; d_2)$, bán kính đường tròn ngoại tiếp $r_1 = a$.
2. **Hình vuông $(2)$:** các đỉnh là giao điểm của $(a_2; b_1)$, $(b_2; c_1)$, $(c_2; d_1)$, $(d_2; a_1)$, bán kính ngoại tiếp
   $$r_2 = a\cdot\frac{\sqrt{2}}{6}(3 - \sqrt{3}).$$
3. **Hình vuông $(3)$:** các đỉnh là giao điểm của $(a_2; b_2)$, $(b_2; c_2)$, $(c_2; d_2)$, $(d_2; a_2)$, bán kính ngoại tiếp
   $$r_3 = 0{,}5\,a\sqrt{4 - 2\sqrt{3}}.$$
4. **Hình vuông $(4)$:** các đỉnh là giao điểm của $(a_2; d_1)$, $(b_2; a_1)$, $(c_2; b_1)$, $(d_2; c_1)$ (hoặc bộ giao đối xứng tương ứng), bán kính ngoại tiếp
   $$r_4 = a\tan\frac{\pi}{12} = a(2 - \sqrt{3}).$$
5. **Hình vuông $(5)$:** các đỉnh là giao điểm của $(a_1; d_2)$, $(b_1; a_2)$, $(c_1; b_2)$, $(d_1; c_2)$ (các giao điểm nằm trên hai trục tọa độ), bán kính ngoại tiếp
   $$r_5 = 0{,}5\,a\sqrt{2}(\sqrt{3} - 1).$$
6. **Hình vuông $(6)$:** các đỉnh là giao điểm của $(b_1; c_1)$, $(c_1; d_1)$, $(d_1; a_1)$, $(a_1; b_1)$, bán kính ngoại tiếp
   $$r_6 = 0{,}5\,a\sqrt{4 - 2\sqrt{3}}.$$

### Vài nhận xét về các hình vuông Morley

- Cả $6$ hình vuông đều đồng tâm $O$. Sắp xếp theo thứ tự bán kính đường tròn ngoại tiếp giảm dần:
  $$r_1 = a > r_5 > r_3 = r_6 > r_2 > r_4.$$
- Hai hình vuông $(3)$ và $(6)$ đối xứng nhau qua trục tung.
- Hình vuông $(4)$ là ảnh của hình vuông $(1)$ qua phép vị tự tâm $O$; hình vuông $(2)$ và hình vuông $(5)$ là ảnh của nhau qua phép vị tự tâm $O$; hình vuông $(6)$ là ảnh của hình vuông $(3)$ qua phép quay tâm $O$, góc quay $\dfrac{\pi}{6}$.
