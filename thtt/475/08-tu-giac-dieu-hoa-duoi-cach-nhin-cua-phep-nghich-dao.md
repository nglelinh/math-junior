---
layout: thtt_article
title: "Tứ giác điều hòa dưới cách nhìn của phép nghịch đảo"
slug: "08-tu-giac-dieu-hoa-duoi-cach-nhin-cua-phep-nghich-dao"
section: "Bạn đọc tìm tòi"
author: "Nguyễn Phi Mãng (GV THPT chuyên Quốc Học Huế, Thừa Thiên Huế)"
issue: 475
month: 1
year: 2017
magazine_pages: "15, 27"
lang: vi
permalink: /thtt/475/08-tu-giac-dieu-hoa-duoi-cach-nhin-cua-phep-nghich-dao/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/475/photos/sec-ban-doc-tim-toi.webp' | relative_url }}" alt="Chuyên mục Bạn đọc tìm tòi">
</figure>

Trong tài liệu chuyên Hình học lớp 10, khái niệm tứ giác điều hòa thường được xây dựng thông qua tỉ số kép góc định hướng khá phức tạp. Bài viết này giới thiệu cách tiếp cận ngắn gọn hơn chỉ bằng kiến thức sơ cấp quen thuộc, lấy ý tưởng từ tính chất cơ bản của phép nghịch đảo: *"Phép nghịch đảo biến đường tròn đi qua cực nghịch đảo thành đường thẳng không đi qua cực nghịch đảo"*.

**Bài toán.** *Cho tứ giác $ABCD$ nội tiếp đường tròn $(O)$ và $S$ là một điểm bất kì trên $(O)$ khác $A, B, C, D$. Chứng minh rằng tứ giác $ABCD$ có tích độ dài các cặp cạnh đối diện bằng nhau khi và chỉ khi chùm $(SA, SC, SB, SD)$ là chùm điều hòa.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/475/figures/tugiac-nghich-dao.svg' | relative_url }}" alt="Hình minh họa phép nghịch đảo cực S với tứ giác điều hòa ABCD">
</figure>

**Lời giải.** Gọi $S_1$ là điểm đối xứng của $S$ qua $O$ và $\Delta$ là đường thẳng qua $S_1$ vuông góc với $SS_1$ (tiếp tuyến của $(O)$ tại $S_1$). Các đường thẳng $SA, SB, SC, SD$ cắt $\Delta$ lần lượt tại $A_1, B_1, C_1, D_1$ phân biệt.

Ta có:
$$AB \cdot CD = AD \cdot BC \Leftrightarrow \frac{BA}{BC} = \frac{DA}{DC}. \quad (1)$$

Tam giác $SS_1A_1$ vuông tại $S_1$ có đường cao $S_1A$ nên $SA \cdot SA_1 = SS_1^2$. Tương tự:
$$SB \cdot SB_1 = SS_1^2; \quad SC \cdot SC_1 = SS_1^2; \quad SD \cdot SD_1 = SS_1^2.$$

Xét $\triangle SAB$ và $\triangle SB_1A_1$ có $\dfrac{SA}{SB} = \dfrac{SB_1}{SA_1}$ và góc $S$ chung nên đồng dạng, suy ra:
$$\frac{BA}{B_1A_1} = \frac{SA}{SB_1} = \frac{SA \cdot SB}{SB \cdot SB_1} = \frac{SA \cdot SB}{SS_1^2} \Rightarrow BA = B_1A_1 \cdot \frac{SB \cdot SA}{SS_1^2}.$$

Tương tự:
$$BC = B_1C_1 \cdot \frac{SB \cdot SC}{SS_1^2}, \quad DA = D_1A_1 \cdot \frac{SD \cdot SA}{SS_1^2}, \quad DC = D_1C_1 \cdot \frac{SD \cdot SC}{SS_1^2}.$$

Thay vào $(1)$ ta được:
$$(1) \Leftrightarrow \frac{B_1A_1 \cdot SA \cdot SB}{B_1C_1 \cdot SB \cdot SC} = \frac{D_1A_1 \cdot SD \cdot SA}{D_1C_1 \cdot SD \cdot SC} \Leftrightarrow \frac{B_1A_1}{B_1C_1} = \frac{D_1A_1}{D_1C_1}. \quad (2)$$

Do $A_1, B_1, C_1, D_1$ là bốn điểm phân biệt thẳng hàng nên $(2) \Leftrightarrow (A_1C_1B_1D_1) = -1 \Leftrightarrow S(A_1C_1B_1D_1) = -1 \Leftrightarrow S(ACBD) = -1$ (đpcm).

### Các tính chất cơ bản suy ra từ định nghĩa
Từ kết quả trên, tứ giác nội tiếp $ABCD$ được gọi là **tứ giác điều hòa** nếu $AB \cdot CD = AD \cdot BC$. Một số hệ quả quen thuộc hay dùng trong giải toán:
- $AB \cdot CD = AD \cdot BC$ khi và chỉ khi các đường phân giác của $\widehat{BAD}$ và $\widehat{BCD}$ cắt nhau tại một điểm trên $BD$ (hoặc phân giác của $\widehat{ABC}$ và $\widehat{ADC}$ cắt nhau tại một điểm trên $AC$).
- Nếu $AC$ không đi qua $O$ thì $AB \cdot CD = AD \cdot BC$ khi và chỉ khi hai tiếp tuyến của $(O)$ tại $A$ và $C$ cắt nhau trên đường thẳng $BD$ (tương tự cho hai tiếp tuyến tại $B, D$ cắt nhau trên $AC$).
