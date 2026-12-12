---
layout: thtt_article
title: "Về một tính chất của tâm đường tròn nội tiếp tam giác"
slug: "01-ve-mot-tinh-chat-cua-tam-duong-tron-noi-tiep-tam-giac"
section: "Dành cho Trung học cơ sở"
author: "Lê Thị Ngọc Thúy (GV Trường Cao đẳng Sư phạm Nghệ An)"
issue: 344
month: "02"
year: 2006
magazine_pages: "1–2"
pages: "1–2"
lang: vi
permalink: /thtt/344/01-ve-mot-tinh-chat-cua-tam-duong-tron-noi-tiep-tam-giac/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/344/photos/banner-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho Trung học cơ sở">
</figure>

Tính chất sau đây của tâm đường tròn nội tiếp tuy đơn giản, nhưng có nhiều ứng dụng trong giải toán hình học.

**Tính chất.** *Nếu $I$ là tâm đường tròn nội tiếp tam giác $ABC$ thì*

$$\widehat{BIC} = 90^\circ + \frac{\widehat{BAC}}{2}.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/344/figures/thcs-hinh-1.svg' | relative_url }}" alt="Hình 1 — Tâm đường tròn nội tiếp I của tam giác ABC">
  <figcaption>Hình 1</figcaption>
</figure>

Thật vậy, trong tam giác $BIC$ (h. 1) có:

$$\widehat{BIC} = 180^\circ - (\widehat{IBC} + \widehat{ICB}) = 180^\circ - \frac{1}{2}(\widehat{ABC} + \widehat{ACB}) = 180^\circ - \frac{1}{2}(180^\circ - \widehat{BAC}) = 90^\circ + \frac{\widehat{BAC}}{2}.$$

Ta sẽ lần lượt áp dụng tính chất trên vào giải các dạng toán: chứng minh, tìm tập hợp điểm, dựng hình,... để thấy rõ hơn giá trị của tính chất đó.

### Thí dụ 1

*Cho tứ giác $ABCD$ nội tiếp đường tròn tâm $O$. Gọi $O_1, O_2, O_3, O_4$ lần lượt là tâm đường tròn nội tiếp các tam giác $ABC, BCD, CDA, DAB$. Chứng minh tứ giác $O_1O_2O_3O_4$ là hình chữ nhật.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/344/figures/thcs-hinh-2.svg' | relative_url }}" alt="Hình 2 — Tứ giác nội tiếp ABCD và hình chữ nhật O1O2O3O4">
  <figcaption>Hình 2</figcaption>
</figure>

**Lời giải** *(h. 2).* Vì $O_1$ là tâm đường tròn nội tiếp tam giác $ABC$ nên theo tính chất trên, ta có:

$$\widehat{AO_1C} = 90^\circ + \frac{\widehat{ABC}}{2} \qquad (1)$$

và $\widehat{BO_1C} = 90^\circ + \dfrac{\widehat{BAC}}{2}$. Mặt khác, vì $O_2$ là tâm đường tròn nội tiếp tam giác $BCD$ nên $\widehat{BO_2C} = 90^\circ + \dfrac{\widehat{BDC}}{2}$. Do $\widehat{BAC} = \widehat{BDC}$ nên $\widehat{BO_1C} = \widehat{BO_2C}$. Suy ra tứ giác $BO_1O_2C$ nội tiếp, nên:

$$\widehat{CO_1O_2} = \widehat{CBO_2} = \frac{\widehat{CBD}}{2}.$$

Tương tự ta có $\widehat{AO_1O_4} = \widehat{ABO_4} = \dfrac{\widehat{ABD}}{2}$. Từ đó:

$$\widehat{CO_1O_2} + \widehat{AO_1O_4} = \frac{\widehat{CBD} + \widehat{ABD}}{2} = \frac{\widehat{ABC}}{2} \qquad (2).$$

Từ (1) và (2) suy ra $\widehat{O_2O_1O_4} = 90^\circ$. Tương tự, ba góc còn lại của tứ giác $O_1O_2O_3O_4$ đều bằng $90^\circ$ nên tứ giác $O_1O_2O_3O_4$ là hình chữ nhật.

### Thí dụ 2

*Cho góc $\widehat{xOy} = 90^\circ$. Trên tia $Ox$ có một điểm $A$ cố định. Trên tia $Oy$ có một điểm $B$ chuyển động. Đường tròn nội tiếp tam giác $AOB$ tiếp xúc với $AB$ tại $M$ và tiếp xúc với $OB$ tại $N$. Chứng minh đường thẳng $MN$ luôn luôn đi qua một điểm cố định.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/344/figures/thcs-hinh-3.svg' | relative_url }}" alt="Hình 3 — Đường tròn nội tiếp tam giác vuông AOB">
  <figcaption>Hình 3</figcaption>
</figure>

**Lời giải.** Xét trường hợp $OA < OB$ (h. 3). Gọi $I$ là tâm đường tròn nội tiếp tam giác $AOB$ và $H$ là giao điểm của $OI$ với $MN$. Khi đó, theo tính chất trên ta có $\widehat{AIO} = 90^\circ + \dfrac{\widehat{ABO}}{2}$. Ta lại có tam giác $BMN$ cân tại $B$, nên $\widehat{NMB} = 90^\circ - \dfrac{\widehat{ABO}}{2}$. Do đó $\widehat{AIO} + \widehat{NMB} = 180^\circ$.

Suy ra $\widehat{AIH} + \widehat{AMH} = 180^\circ$, nên tứ giác $AIHM$ nội tiếp. Suy ra $\widehat{IHA} = \widehat{IMA} = 90^\circ$ hay $\widehat{OHA} = 90^\circ$. Ta lại có $\widehat{AOI} = 45^\circ$ hay $\widehat{AOH} = 45^\circ$, nên tam giác $AOH$ vuông cân tại $H$ và $H$ thuộc nửa mặt phẳng bờ $AO$ có chứa $B$.

Vì $A, O$ cố định nên $H$ cố định và do đó đường thẳng $MN$ luôn luôn đi qua điểm $H$ cố định. Trường hợp $OA \ge OB$ chứng minh tương tự.

### Thí dụ 3

*Cho nửa đường tròn tâm $O$, đường kính $AB$ và $C$ là một điểm chuyển động trên nửa đường tròn ấy. Gọi $H$ là chân đường vuông góc hạ từ $C$ xuống $AB$ và $I$ là tâm đường tròn nội tiếp tam giác $COH$. Tìm tập hợp điểm $I$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/344/figures/thcs-hinh-4.svg' | relative_url }}" alt="Hình 4 — Tập hợp tâm nội tiếp I của tam giác COH">
  <figcaption>Hình 4</figcaption>
</figure>

**Lời giải** *(h. 4).*

- *Phần thuận.* Gọi $M$ là trung điểm của cung $AB$. Xét trường hợp $C$ chuyển động trên cung nhỏ $AM$. Khi đó, vì $I$ là tâm đường tròn nội tiếp tam giác $COH$ nên:

$$\widehat{CIO} = 90^\circ + \frac{\widehat{CHO}}{2} = 90^\circ + \frac{90^\circ}{2} = 135^\circ.$$

Do $\triangle AIO = \triangle CIO$ (c.g.c) nên $\widehat{AIO} = \widehat{CIO} = 135^\circ$. Vậy $I$ nằm trên cung chứa góc $135^\circ$ dựng trên đoạn $AO$. Tương tự, nếu $C$ chuyển động trên cung nhỏ $MB$ thì $I$ nằm trên cung chứa góc $135^\circ$ dựng trên đoạn $OB$.

- *Phần đảo.* Bạn đọc tự chứng minh.
- *Kết luận.* Vậy tập hợp điểm $I$ khi $C$ chuyển động trên nửa đường tròn đường kính $AB$ là hai cung chứa góc $135^\circ$ dựng trên hai đoạn $AO$ và $OB$ (cùng thuộc nửa mặt phẳng bờ $AB$ chứa nửa đường tròn đường kính $AB$ đã cho).

Tương tự như tính chất trên, bạn đọc hãy chứng minh tính chất sau đây liên quan đến tâm đường tròn bàng tiếp của tam giác: *"Nếu $J$ là tâm đường tròn bàng tiếp góc $A$ của tam giác $ABC$ thì $\widehat{BJC} = 90^\circ - \dfrac{\widehat{BAC}}{2}$."*

### Bài tập áp dụng

**Bài 1.** Giả sử điểm $C$ chuyển động trên nửa đường tròn đường kính $AB$, $H$ là chân đường vuông góc hạ từ $C$ xuống $AB$. Phân giác các góc $ACH$ và $BCH$ thứ tự cắt $AB$ tại $E$ và $F$. Gọi $I$ là tâm đường tròn ngoại tiếp tam giác $CEF$. Chứng minh góc $AIB$ không đổi và đường thẳng $CI$ luôn luôn đi qua một điểm cố định.

**Bài 2.** Cho tam giác $ABC$ có $\widehat{A} - \widehat{C} = 90^\circ$. Chứng minh các đường phân giác trong và phân giác ngoài góc $B$ bằng nhau.

**Bài 3.** Cho đường tròn tâm $O$ đường kính $AB$ cố định và một điểm $C$ chuyển động trên đường tròn. Tìm tập hợp các điểm $I$ và $J$ lần lượt là tâm đường tròn nội tiếp và tâm đường tròn bàng tiếp góc $C$ của tam giác $ABC$.

**Bài 4.** Cho $AB$ là một dây cố định của đường tròn tâm $O$ và $C$ chuyển động trên cung lớn $AB$. Gọi $M$ là trung điểm $AC$ và $H$ là chân đường vuông góc hạ từ $M$ xuống $BC$.
a) Chứng minh đường thẳng $MH$ luôn luôn đi qua một điểm cố định. Tìm tập hợp điểm $H$.
b) Gọi $I$ là tâm đường tròn nội tiếp tam giác $AHB$. Chứng minh góc $AIB$ không đổi. Tìm tập hợp điểm $I$.
c) Chứng minh đường thẳng $HI$ luôn luôn đi qua một điểm cố định.

**Bài 5.** Dựng tam giác $ABC$ biết vị trí các tâm đường tròn ngoại tiếp, đường tròn nội tiếp và đường tròn bàng tiếp góc $A$ của tam giác đó.
