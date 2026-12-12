---
layout: thtt_article
title: "Tứ giác điều hòa dưới cách nhìn của phép nghịch đảo"
slug: 08-tu-giac-dieu-hoa-duoi-cach-nhin-cua-phep-nghich-dao
section: "Bạn đọc tìm tòi"
author: "Nguyễn Phi Mãng (GV THPT chuyên Quốc Học Huế, Thừa Thiên Huế)"
issue: 475
month: "01"
year: 2017
magazine_pages: "15, tiếp tr. 27"
pages: [17, 29]
lang: vi
permalink: /thtt/475/08-tu-giac-dieu-hoa-duoi-cach-nhin-cua-phep-nghich-dao/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/475/photos/header-ban-doc-tim-toi.webp' | relative_url }}" alt="Chuyên mục Bạn đọc tìm tòi">
</figure>

Trong tài liệu chuyên Hình học lớp 10, tứ giác điều hòa thường được xây dựng thông qua tỉ số kép của góc định hướng và bốn điểm trên đường tròn — khá phức tạp khi vận dụng trong các kì thi học sinh giỏi Quốc gia THPT. Bài viết này làm rõ mối liên hệ giữa tứ giác điều hòa với hàng điểm/chùm điều hòa và trình bày cách thiết lập ngắn gọn hoàn toàn bằng kiến thức sơ cấp, dựa trên ý tưởng phép nghịch đảo biến đường tròn qua cực thành đường thẳng.

## Bài toán

Cho tứ giác $ABCD$ nội tiếp đường tròn $(O)$ và điểm $S$ bất kì trên $(O)$ khác $A, B, C, D$. Chứng minh rằng tứ giác $ABCD$ có tích hai cặp cạnh đối bằng nhau ($AB \cdot CD = AD \cdot BC$) khi và chỉ khi chùm $(SA, SC, SB, SD)$ là chùm điều hòa.

## Ý tưởng từ phép nghịch đảo

Gọi $S_1$ là điểm đối xứng với $S$ qua $O$, và $\Delta$ là đường thẳng qua $S_1$ vuông góc với $SS_1$ (tiếp tuyến của $(O)$ tại $S_1$). Phép nghịch đảo cực $S$, phương tích $SS_1^2$ biến đường tròn $(O)$ thành đường thẳng $\Delta$, biến bốn điểm $A, B, C, D$ trên $(O)$ thành bốn điểm phân biệt $A_1, B_1, C_1, D_1$ trên $\Delta$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/475/figures/hinh-07-tu-giac-dieu-hoa.svg' | relative_url }}" alt="Phép nghịch đảo cực S biến đường tròn (O) thành tiếp tuyến Delta tại S1">
  <figcaption>Tứ giác $ABCD$ nội tiếp $(O)$ và ảnh $A_1, B_1, C_1, D_1$ trên tiếp tuyến $\Delta$</figcaption>
</figure>

## Lời giải

Gọi $S_1$ là điểm đối xứng của $S$ qua $O$ và $\Delta$ là tiếp tuyến của $(O)$ tại $S_1$. Các đường thẳng $SA, SB, SC, SD$ cắt $\Delta$ lần lượt tại $A_1, B_1, C_1, D_1$ (bốn điểm phân biệt trên $\Delta$).

Ta có:
$$AB \cdot CD = AD \cdot BC \iff \frac{BA}{BC} = \frac{DA}{DC}. \qquad (1)$$

Tam giác $SS_1A_1$ vuông tại $S_1$ có đường cao $S_1A$ nên $SA \cdot SA_1 = SS_1^2$. Tương tự:
$$SB \cdot SB_1 = SS_1^2; \quad SC \cdot SC_1 = SS_1^2; \quad SD \cdot SD_1 = SS_1^2.$$

Xét hai tam giác $SAB$ và $SB_1A_1$: do $SA \cdot SA_1 = SB \cdot SB_1 \Rightarrow \dfrac{SA}{SB} = \dfrac{SB_1}{SA_1}$ và chung góc tại đỉnh $S$ nên $\triangle SAB \sim \triangle SB_1A_1$. Suy ra:
$$\frac{BA}{B_1A_1} = \frac{SA}{SB_1} = \frac{SA \cdot SB}{SB \cdot SB_1} = \frac{SA \cdot SB}{SS_1^2} \implies BA = B_1A_1 \cdot \frac{SB \cdot SA}{SS_1^2}.$$

Tương tự:
$$BC = B_1C_1 \cdot \frac{SB \cdot SC}{SS_1^2}, \qquad DA = D_1A_1 \cdot \frac{SD \cdot SA}{SS_1^2}, \qquad DC = D_1C_1 \cdot \frac{SD \cdot SC}{SS_1^2}.$$

Thay vào (1) ta được:
$$(1) \iff \frac{B_1A_1 \cdot SA \cdot SB}{B_1C_1 \cdot SB \cdot SC} = \frac{D_1A_1 \cdot SD \cdot SA}{D_1C_1 \cdot SD \cdot SC} \iff \frac{B_1A_1}{B_1C_1} = \frac{D_1A_1}{D_1C_1}. \qquad (2)$$

Vì $A_1, B_1, C_1, D_1$ là bốn điểm phân biệt thẳng hàng trên $\Delta$ (theo thứ tự chia trong/ngoài tương ứng với hai cặp đỉnh đối $A, C$ và $B, D$), nên:
$$(2) \iff (A_1C_1B_1D_1) = -1 \iff S(A_1C_1B_1D_1) = -1 \iff S(ACBD) = -1 \quad \text{(đpcm)}.$$

## Hệ thống tính chất cơ bản của tứ giác điều hòa

Từ kết quả trên, ta có thể định nghĩa trực tiếp: *Tứ giác nội tiếp $ABCD$ gọi là tứ giác điều hòa nếu $AB \cdot CD = AD \cdot BC$* (tương đương tồn tại điểm $M \in (O)$ sao cho $M(ACBD) = -1$). Khi đó các tính chất quen thuộc sau được chứng minh hoàn toàn bằng kiến thức sách giáo khoa:

1. Trong tứ giác nội tiếp $ABCD$, $AB \cdot CD = AD \cdot BC$ khi và chỉ khi các đường phân giác của $\widehat{BAD}$ và $\widehat{BCD}$ cắt nhau tại một điểm trên $BD$ (hoặc các đường phân giác của $\widehat{ABC}$ và $\widehat{ADC}$ cắt nhau trên $AC$).
2. Trong tứ giác nội tiếp $ABCD$, nếu đường chéo $AC$ không đi qua tâm đường tròn ngoại tiếp thì $AB \cdot CD = AD \cdot BC$ khi và chỉ khi hai tiếp tuyến của $(O)$ tại $A$ và $C$ cắt nhau trên đường thẳng $BD$ (tương tự cho $BD$ và hai tiếp tuyến tại $B, D$ cắt nhau trên $AC$).

*(Bạn đọc có thể tham khảo thêm tài liệu "Một số chuyên đề hình học phẳng bồi dưỡng học sinh giỏi trung học phổ thông" của tác giả Đỗ Thanh Sơn.)*
