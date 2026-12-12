---
layout: thtt_article
title: "Một số bài toán về tích số đo hai đoạn thẳng"
slug: "02-mot-so-bai-toan-ve-tich-so-do-hai-doan-thang"
section: "Dành cho Trung học cơ sở"
author: "Đặng Văn Biểu (GV THCS Đông Dư, Gia Lâm, Hà Nội)"
issue: 316
month: "10"
year: 2003
magazine_pages: "1–2"
pages: "1–2"
lang: vi
permalink: /thtt/316/02-mot-so-bai-toan-ve-tich-so-do-hai-doan-thang/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/316/photos/banner-thcs.webp' | relative_url }}" alt="Dành cho các bạn Trung học cơ sở">
</figure>

Đa số các học sinh thường lúng túng khi gặp các bài toán hình học yêu cầu chứng minh các hệ thức hình học bậc hai, hoặc tìm giá trị các biểu thức hình học bậc hai.

Bài viết này trình bày cách giải một số bài toán chứng minh một hệ thức hoặc tìm giá trị biểu thức hình học dạng $ab \pm cd$ dành cho học sinh lớp 8 khi chưa học đến đường tròn.

### I. Các bài toán cơ bản

Để giải quyết bài toán dạng nêu trên ta thường dùng đến: định lí Pi-ta-go, định lí Ta-lét, định nghĩa và tính chất của hai tam giác đồng dạng.

Ngoài ra các bài toán cơ bản sau có thể giúp tìm ra phương hướng giải.

**Bài toán 1.** *Cho tam giác $ABC$. Dựng góc $\widehat{ABD} = \widehat{ACB}$ với $D$ trên tia $AC$ thì $AC \cdot AD = AB^2$.*

*Chứng minh.* (h. 1) $\triangle ADB \backsim \triangle ABC$ nên $\dfrac{AD}{AB} = \dfrac{AB}{AC} \implies AC \cdot AD = AB^2$.

Tương tự nếu $\widehat{ACE} = \widehat{ABC}$ với $E$ thuộc tia $AB$ thì ta có $AB \cdot AE = AC^2$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/316/figures/thcs-hinh-1.svg' | relative_url }}" alt="Hình 1: Tam giác ABC với D trên tia AC và E trên tia AB">
  <figcaption>Hình 1</figcaption>
</figure>

**Bài toán 2.** *Cho tam giác $ABC$. Dựng góc $\widehat{ACD} = \widehat{ABE}$ với $D$ trên tia $AB$ và $E$ trên tia $AC$ thì $AB \cdot AD = AC \cdot AE$.*

*Chứng minh.* (h. 2) $\triangle ABE \backsim \triangle ACD$ nên $\dfrac{AB}{AE} = \dfrac{AC}{AD} \implies AB \cdot AD = AC \cdot AE$.

Hệ thức trên vẫn đúng nếu cho tam giác $ADE$ và dựng góc $\widehat{AEB} = \widehat{ADC}$ như ở hình 2.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/316/figures/thcs-hinh-2.svg' | relative_url }}" alt="Hình 2: Tam giác ABC với D trên AB và E trên AC">
  <figcaption>Hình 2</figcaption>
</figure>

Trường hợp riêng của BT2 là BT3 sau (h. 3):

**Bài toán 3.** *Nếu trên các cạnh của góc $BAC$ kẻ $BE \perp AC$ và $CD \perp AB$ thì $AB \cdot AD = AC \cdot AE$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/316/figures/thcs-hinh-3.svg' | relative_url }}" alt="Hình 3: Góc BAC với BE vuông góc AC và CD vuông góc AB">
  <figcaption>Hình 3</figcaption>
</figure>

### II. Các bài toán tìm biểu thức hình học dạng $ab \pm cd$

Ta sử dụng các bài toán cơ bản nêu trên để giải các bài toán phức tạp hơn có chứa biểu thức dạng $ab \pm cd$.

**Bài toán 4.** *Cho tam giác $ABC$ vuông ở $A$ với đường cao $AH$. Gọi $E, F$ lần lượt là chân đường vuông góc kẻ từ $H$ đến $AB, AC$ thì $AB \cdot AE + AC \cdot AF = 2EF^2$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/316/figures/thcs-hinh-4.svg' | relative_url }}" alt="Hình 4: Tam giác ABC vuông tại A, đường cao AH, hình chiếu E, F">
  <figcaption>Hình 4</figcaption>
</figure>

*Chứng minh.* Vì $\widehat{ABH} = \widehat{H_1}$ và $\widehat{ACH} = \widehat{H_2}$ (h. 4) nên áp dụng BT1 có $AB \cdot AE + AC \cdot AF = AH^2 + AH^2 = 2AH^2$. Vì $AEHF$ là hình chữ nhật nên $AH = EF$, suy ra đpcm.

**Bài toán 5.** *Cho hình bình hành $ABCD$. Gọi $E, F$ lần lượt là hình chiếu của $C$ lên $AB, AD$. Chứng minh rằng $AB \cdot AE + AD \cdot AF = AC^2$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/316/figures/thcs-hinh-5.svg' | relative_url }}" alt="Hình 5: Hình bình hành ABCD với hình chiếu E, F của C lên AB, AD">
  <figcaption>Hình 5</figcaption>
</figure>

*Chứng minh.* Để vận dụng được BT3, kẻ $BH \perp AC$ và $DK \perp AC$ (h. 5), có
$$AB \cdot AE = AH \cdot AC; \qquad AD \cdot AF = AK \cdot AC.$$
Cộng theo từng vế hai đẳng thức này và chú ý rằng $AH = CK$ ta có điều phải chứng minh.

**Bài toán 6.** *Cho hình thang cân $ABCD$ với $AD \parallel BC$, $AB = CD$. Chứng minh rằng:*
$$AB^2 + AD \cdot BC = AC^2.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/316/figures/thcs-hinh-6.svg' | relative_url }}" alt="Hình 6: Hình thang cân ABCD với E thuộc AC">
  <figcaption>Hình 6</figcaption>
</figure>

*Chứng minh.* Dựng góc $\widehat{ABE} = \widehat{ACB}$ (h. 6) với $E$ thuộc $AC$ để vận dụng được BT1. Ta có
$$AB^2 = AE \cdot AC. \qquad (1)$$
Dễ thấy $\widehat{B_1} = \widehat{C_1}$ và $\widehat{C_2} = \widehat{A_1}$ nên $\triangle CBE \backsim \triangle ACD \implies \dfrac{CB}{CE} = \dfrac{AC}{AD} \implies AD \cdot BC = AC \cdot CE$ $(2)$.

Từ $(1)$ và $(2)$ có $AB^2 + AD \cdot BC = AC(AE + CE) = AC^2$ (đpcm).

**Bài toán 7.** *Cho tam giác $ABC$ vuông ở $C$. Lấy điểm $E$ trên đường cao $CH$. Kẻ $BD \perp AE$ tại $D$. Chứng minh rằng:*
*a) $AE \cdot AD + BA \cdot BH = AB^2$*
*b) $AE \cdot AD - HA \cdot HB = AH^2$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/316/figures/thcs-hinh-7.svg' | relative_url }}" alt="Hình 7: Tam giác ABC vuông tại C, E trên đường cao CH, BD vuông góc AE tại D">
  <figcaption>Hình 7</figcaption>
</figure>

*Chứng minh.* Áp dụng BT3 có $AE \cdot AD = AH \cdot AB$ $(3)$.

Từ $(3)$ có
$$AE \cdot AD + BA \cdot BH = AB(AH + BH) = AB^2.$$

Từ $(3)$ cũng có
$$AE \cdot AD - HA \cdot HB = AH(AB - HB) = AH^2.$$

Các hệ thức hình học rất đa dạng. Việc tìm ra chúng tùy thuộc vào điều kiện cụ thể của bài toán và sự linh hoạt, sáng tạo của người giải.

Mời các bạn thử sức với các bài tập sau:

- **Bài 1.** *Cho tam giác $ABC$ với các đường cao $BE, CF$ cắt nhau tại $H$. Chứng minh rằng: $BE \cdot BH + CF \cdot CH = BC^2$.*
- **Bài 2.** *Cho tam giác $ABC$ vuông tại $A$ với đường cao $AH$. Gọi $HD, HE$ lần lượt là các đường cao của tam giác $ABH, ACH$. Chứng minh rằng: $AH^3 = AD \cdot AE \cdot BC$.*
