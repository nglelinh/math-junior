---
layout: thtt_article
title: "Mối liên quan giữa các bài toán chứng minh, quỹ tích, dựng hình"
slug: "02-moi-lien-quan-giua-cac-bai-toan-chung-minh-quy-tich-dung-hinh"
section: "Dành cho Trung học cơ sở"
author: "Lê Quốc Hán (Đại học Sư phạm Vinh - Nghệ An)"
issue: 260
month: "02"
year: 1999
magazine_pages: "2–3"
pages: "2–3"
lang: vi
permalink: /thtt/260/02-moi-lien-quan-giua-cac-bai-toan-chung-minh-quy-tich-dung-hinh/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/260/photos/banner-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho các bạn Trung học cơ sở">
</figure>

Trong chương trình hình học ở bậc phổ thông THCS, ba loại toán: chứng minh, quỹ tích, dựng hình là các bài toán cơ bản. Trong bài báo này, chúng ta thử tìm hiểu một khía cạnh nhỏ về sự liên quan giữa chúng: Xuất phát từ một trong ba bài toán đó, phát hiện các kết quả thú vị thuộc hai loại toán còn lại.

Trước hết, ta xét bài toán quen thuộc sau đây.

**Bài toán 1.** Cho tam giác $ABC$ ($AB \ne AC$). Trên các cạnh $AB$ và $AC$ lấy các điểm $M$ và $N$ tương ứng sao cho $BM = CN$. Đường thẳng đi qua các trung điểm của $BC$ và $MN$ cắt các đường thẳng $AB$ và $AC$ lần lượt tại $D$ và $E$. Chứng minh: $AD = AE$.

Có không ít hơn năm cách giải khác nhau của bài toán 1, trong đó cách giải sau đây là quen thuộc nhất.

Gọi $I, O, J$ là trung điểm của $BC, BN, MN$. Trước hết chứng minh tam giác $IOJ$ cân tại $O$ (sử dụng đường trung bình của các tam giác $BNC$ và $BMN$), sau đó chứng minh tam giác $ADE$ cân tại $A$. Suy ra điều phải chứng minh (xem hình vẽ).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/260/figures/fig-02-bai-toan-1.svg' | relative_url }}" alt="Hình vẽ minh họa Bài toán 1">
  <figcaption>Hình vẽ Bài toán 1: Tam giác $ABC$ với $BM = CN$ và các trung điểm $I, O, J$</figcaption>
</figure>

Bài toán 1 thuộc loại toán *chứng minh*. Từ kết quả của bài toán 1, ta suy ra các bài toán chứng minh sau đây:

**Bài toán 2.** Cho tam giác $ABC$ ($AB \ne AC$). Trên các cạnh $AB$ và $AC$ có các điểm $M, N$ tương ứng sao cho $BM = CN$. Chứng minh đường thẳng đi qua các trung điểm của $BC$ và $MN$ song song với phân giác góc $\angle BAC$.

**Bài toán 3.** Cho tam giác $ABC$ ($AB \ne AC$). $AD$ và $AM$ lần lượt là phân giác trong và trung tuyến của tam giác $ABC$. Đường tròn ngoại tiếp tam giác $ADM$ cắt các đường thẳng $AB$ và $AC$ lần lượt tại $E$ và $F$. Gọi $N$ là trung điểm $EF$. Chứng minh $MN \parallel AD$.

*(Hướng dẫn: Chứng minh $BE \cdot BA = BD \cdot BM$ và $CF \cdot CA = CM \cdot CD$.)*

Từ bài toán 2 ta suy ra bài toán tìm tập hợp điểm (*quỹ tích*) sau đây:

**Bài toán 4.** Cho góc $\angle xOy$. Trên $Ox$ lấy điểm $M$ và trên $Oy$ lấy điểm $N$ sao cho $OM \cdot ON = a$ *(bản gốc in nhầm dấu nhân, theo lời giải ngay bên dưới là $OM + ON = a$)* ($a$ là độ dài cho trước). Tìm tập hợp $I$, trung điểm của $MN$ khi $M, N$ chuyển động.

Có thể giải bài toán này như sau: Trên $Ox$ lấy điểm $A$ sao cho $OA = a$. Khi đó $A$ cố định và $AM = ON$. Gọi $J$ là trung điểm của $OA$. Theo kết quả bài toán 2, ta suy ra $JI$ song song với phân giác góc $\angle xOy$. Từ đó suy ra tập hợp $I$ phải tìm là tia $Jt$ song song với phân giác của góc $\angle xOy$.

Từ bài toán 4, ta suy ra bài toán chứng minh sau:

**Bài toán 5.** Cho góc $\angle xOy$. Trên cạnh $Ox$ lấy cặp điểm $A, B$ và trên cạnh $Oy$ lấy cặp điểm $C, D$ sao cho $AB = CD$. Gọi $M$ và $N$ lần lượt là trung điểm của $AC$ và $BD$. Chứng minh $MN$ song song với phân giác của góc $\angle xOy$.

Từ bài toán 1 và bài toán 4, có thể đề xuất các bài toán *dựng hình* sau đây:

**Bài toán 6.** Dựng tam giác $ABC$ biết $\widehat{A} = \alpha$, $n = |AB - AC|$, độ dài trung tuyến $AM = m$.

Có thể giải bài này theo hướng sau: Dựng tam giác $ADE$ cân tại $A$ sao cho $\angle DAE = 180^\circ - \alpha$, $AD = AE = \frac{n}{2}$, $\alpha$ là độ lớn góc $\widehat{A}$, sau đó dựng đường tròn tâm $A$, bán kính bằng $m$, đường tròn này cắt đường thẳng $DE$ tại $M$. Qua $M$ dựng đường thẳng cắt đường thẳng $AD$ và $AE$ tại $B$ và $C$ sao cho $BM = MC$. Khi đó tam giác $ABC$ là tam giác phải dựng. Phần biện luận dành cho bạn đọc.

**Bài toán 7.** Dựng tam giác $ABC$ biết $\widehat{A} = \alpha$, tổng $AB + AC = n$ và trung tuyến $AM = m$.

Như vậy, từ một bài toán chứng minh, ta có thể suy ra các bài toán quỹ tích và dựng hình. Bạn hãy thử từ các bài toán sau, suy ra các bài toán thuộc loại khác.

**Bài toán 8.** Cho nửa đường tròn đường kính $AB$ và điểm $C$ chuyển động trên nửa đường tròn. Kéo dài $AC$ một đoạn $CM = CB$. Tìm tập hợp điểm $M$.

**Bài toán 9.** Dựng hình vuông ngoại tiếp tứ giác $ABCD$ cho trước nghĩa là mỗi cạnh của hình vuông chứa một và chỉ một đỉnh của tứ giác $ABCD$.

**Bài toán 10.** Cho đường tròn và dây $AB$ cố định. $C$ là một điểm chuyển động trên đường tròn. Chứng minh rằng đường thẳng đi qua trung điểm của $AC$ và vuông góc với $BC$ luôn luôn đi qua một điểm cố định.
