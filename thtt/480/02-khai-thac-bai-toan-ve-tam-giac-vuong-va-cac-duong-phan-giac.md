---
layout: thtt_article
title: "Khai thác bài toán về tam giác vuông và các đường phân giác"
slug: 02-khai-thac-bai-toan-ve-tam-giac-vuong-va-cac-duong-phan-giac
section: "Dành cho Trung học cơ sở"
author: "Vũ Hữu Bình (Hà Nội)"
issue: 480
month: "06"
year: 2017
magazine_pages: "1–3"
pages: [3, 4, 5]
lang: vi
permalink: /thtt/480/02-khai-thac-bai-toan-ve-tam-giac-vuong-va-cac-duong-phan-giac/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/480/photos/header-thcs.webp' | relative_url }}" alt="Dành cho Trung học cơ sở">
</figure>

*Mỗi bài toán – một kho tàng*
*Càng khai thác chúng, ta càng thấy hay.*

## I. Nhiều tính chất phong phú từ một bài toán

**★ Bài 1.** *Cho tam giác $ABC$ vuông tại $A$ có $I$ là giao điểm của các đường phân giác trong. Trên tia $BA$ lấy điểm $D$ sao cho $BD = BC$. Gọi $H$ là giao điểm của $BI$ và $CD$. Hãy kể một số tính chất có trong hình vẽ.*

**Giải tóm tắt** (h.1).

*Tính chất 1 (các góc đặc biệt):* $\widehat{A_1} = \widehat{A_2} = 45^\circ$; $\widehat{BIC} = 135^\circ$; $\widehat{I_1} = \widehat{I_2} = 45^\circ$; $\widehat{CID} = 90^\circ$; $\widehat{DIB} = 135^\circ$; $\widehat{DAI} = 135^\circ$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/480/figures/hinh-02-thcs-hinh1.svg' | relative_url }}" alt="Hình 1 — Bài 1">
  <figcaption>Hình 1</figcaption>
</figure>

*Tính chất 2 (các tam giác đặc biệt):* $\triangle BCD$ cân tại $B$, $\triangle IHC$ và $\triangle IHD$ vuông cân tại $H$, $\triangle CID$ vuông cân tại $I$.

*Tính chất 3 (các quan hệ độ dài):*

$$BC = BD, \quad IC = ID, \quad HC = HD.$$

*Tính chất 4 (tam giác đồng dạng):*

Do $\widehat{DIB} = \widehat{DAI} = 135^\circ$ nên $\triangle DIB \backsim \triangle DAI$ (g.g)

$$\Rightarrow \frac{DI}{DA} = \frac{DB}{DI} \Rightarrow DI^2 = DA \cdot DB.$$

Do $DI = CI$ nên

$$CI^2 = DA \cdot DB.$$

## II. Khai thác bài toán theo hướng tính toán và chứng minh

**★ Bài 2 (lớp 7).** *Cho tam giác $ABC$ vuông tại $A$, các tia phân giác trong của các góc $B$ và $C$ cắt nhau tại $I$. Biết $IB = \sqrt{2}$, $IC = 2$, tính độ dài $BC$.*

**Lời giải** (h.2). Kẻ $CH \perp BI$. Xét tam giác vuông $IHC$ có $HC^2 + HI^2 = IC^2 = 2^2 = 4$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/480/figures/hinh-03-thcs-hinh2.svg' | relative_url }}" alt="Hình 2 — Bài 2">
  <figcaption>Hình 2</figcaption>
</figure>

Do $\widehat{I_1} = 45^\circ$ nên $HC = HI$. Do đó $2HC^2 = 4$. Suy ra $HC = HI = \sqrt{2}$.

Ta có $BC^2 = HB^2 + HC^2 = (2\sqrt{2})^2 + 2 = 10$ nên $BC = \sqrt{10}$.

**★ Bài 3 (lớp 8).** *Cho tam giác $ABC$ vuông tại $A$, các tia phân giác trong của các góc $B$ và $C$ cắt nhau tại $I$. Biết $AB = 7$, $CI = 15\sqrt{2}$, tính độ dài $BC$.*

**Lời giải** (h.3). Kẻ $CH \perp BI$, cắt $BA$ tại $D$. Tam giác $BCD$ có đường cao $BH$ là đường phân giác nên là tam giác cân, suy ra $BD = BC$ và $HD = HC$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/480/figures/hinh-04-thcs-hinh3.svg' | relative_url }}" alt="Hình 3 — Bài 3">
  <figcaption>Hình 3</figcaption>
</figure>

Tam giác $CIH$ vuông cân tại $H$ nên $CI = HC\sqrt{2} \Rightarrow 15\sqrt{2} = HC\sqrt{2} \Rightarrow HC = 15 \Rightarrow CD = 30$.

Đặt $BC = BD = x$ thì

$$AD = x - 7, \quad AC^2 = BC^2 - AB^2 = x^2 - 49.$$

Từ $AD^2 + AC^2 = CD^2$ ta có

$$(x - 7)^2 + (x^2 - 49) = 30^2.$$

Rút gọn được

$$x^2 - 7x - 450 = 0 \Leftrightarrow (x - 25)(x + 18) = 0.$$

Suy ra $x = 25$, vậy $BC = 25$.

**★ Bài 4 (lớp 8).** *Cho tam giác $ABC$ vuông tại $A$ có $AB = 18$, $AC = 24$, các đường phân giác trong $BE$ và $CF$ cắt nhau tại $I$. Tính độ dài các đoạn thẳng $AE, EC, AF, FB, IE, IB, IF, IC$.*

**Hướng dẫn** (h.4). Dùng tính chất đường phân giác của tam giác.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/480/figures/hinh-05-thcs-hinh4.svg' | relative_url }}" alt="Hình 4 — Bài 4 và Bài 5">
  <figcaption>Hình 4</figcaption>
</figure>

*Đáp số:* $AE = 9$, $EC = 15$, $AF = 8$, $FB = 10$, $IE = 3\sqrt{5}$, $IB = 6\sqrt{5}$, $IF = 2\sqrt{10}$, $IC = 6\sqrt{10}$.

**★ Bài 5 (lớp 8).** *Cho tam giác $ABC$ vuông tại $A$, các đường phân giác trong $BE$ và $CF$ cắt nhau tại $I$. Chứng minh hệ thức $BE \cdot CF = 2IB \cdot IC$.*

**Lời giải** (h.4). Đặt $BC = a$, $AC = b$, $AB = c$. Ta tính được

$$\frac{CE}{AE} = \frac{a}{c}, \quad \frac{CE}{AC} = \frac{a}{a + c}, \quad CE = \frac{ab}{a + c},$$

$$\frac{IB}{IE} = \frac{a}{CE} = \frac{a + c}{b}, \quad \frac{IB}{BE} = \frac{a + c}{a + b + c}.$$

Tương tự ta cũng có $\dfrac{IC}{CF} = \dfrac{a + b}{a + b + c}$.

Ta lại có $b^2 + c^2 = a^2$ nên

$$\frac{IB}{BE} \cdot \frac{IC}{CF} = \frac{(a + c)(a + b)}{(a + b + c)^2} = \frac{a^2 + ab + ac + bc}{a^2 + b^2 + c^2 + 2(ab + ac + bc)} = \frac{a^2 + ab + ac + bc}{2(a^2 + ab + ac + bc)} = \frac{1}{2}.$$

Vậy $BE \cdot CF = 2IB \cdot IC$ (đpcm).

## III. Khai thác bài toán theo hướng tìm quỹ tích và dựng hình

**★ Bài 6 (lớp 9).** *Tìm quỹ tích giao điểm $I$ các tia phân giác trong các góc của tam giác $ABC$ vuông tại $A$ có cạnh $BC$ cố định.*

**Đáp án.** Quỹ tích của điểm $I$ là $2$ cung chứa góc $135^\circ$ đối xứng nhau dựng trên cạnh $BC$ (trừ $2$ điểm $B, C$) (h.5). Khai thác bài 2, ta có bài toán sau.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/480/figures/hinh-06-thcs-hinh5.svg' | relative_url }}" alt="Hình 5 — Bài 6 và Bài 7">
  <figcaption>Hình 5</figcaption>
</figure>

**★ Bài 7 (lớp 7 – 8).** *Dựng tam giác $ABC$ vuông tại $A$ biết $IB = a$, $IC = b$, trong đó $I$ là giao điểm các đường phân giác trong của tam giác $ABC$.*

**Cách dựng** (xem h.5):

- Dựng $\triangle IBC$ có $\widehat{BIC} = 135^\circ$, $IB = a$, $IC = b$.
- Dựng các tia $Bx$, $Cy$ sao cho $\widehat{IBx} = \widehat{IBC}$, $\widehat{ICy} = \widehat{ICB}$.
- Dựng $A$ là giao điểm của $Bx$ và $Cy$.

Khai thác bài 3, ta có bài toán sau.

**★ Bài 8 (Lớp 9).** *Dựng tam giác $ABC$ vuông tại $A$ biết $AB = a$, $CI = b$, trong đó $I$ là giao điểm các đường phân giác trong của tam giác $ABC$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/480/figures/hinh-07-thcs-hinh6.svg' | relative_url }}" alt="Hình 6 — Phân tích Bài 8">
  <figcaption>Hình 6</figcaption>
</figure>

**Phân tích và lời giải.** Đây là một bài toán dựng hình tương đối khó. Ta sẽ dựng được $\triangle ABC$ nếu dựng được đoạn thẳng $BC$. Trên tia $BA$ lấy điểm $D$ sao cho $BD = BC$ (h.6), cần dựng đoạn thẳng $BD$. Liên hệ với bài 1, ta có $DA \cdot DB = CI^2$ (tính chất 4 của bài 1), lại có $CI = b$ nên nếu dựng được điểm $D$ sao cho $DA \cdot DB = b^2$ thì giải được bài toán.

Ta xét *bài toán phụ* sau:

*Cho đoạn thẳng $BA$. Dựng điểm $D$ thuộc tia đối của tia $AB$ sao cho $DA \cdot DB = b^2$ ($b$ là độ dài cho trước).*

**Cách dựng** (h.7). Dựng $AE \perp AB$ và lấy $AE = b$. Gọi $O$ là trung điểm của $AB$. Trên tia $OA$ dựng điểm $D$ sao cho $OD = OE$.

**Chứng minh.** Gọi $K, M$ là giao điểm của $EO$ với đường tròn đường kính $AB$ ($K$ nằm giữa $E$ và $O$).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/480/figures/hinh-08-thcs-hinh7.svg' | relative_url }}" alt="Hình 7 — Bài toán phụ">
  <figcaption>Hình 7</figcaption>
</figure>

Ta có $AE$ là tiếp tuyến, $EKM$ là cát tuyến của đường tròn đường kính $AB$, nên $EK \cdot EM = AE^2$ (dùng hệ thức lượng trong đường tròn hoặc $\triangle EAK \backsim \triangle EMA$). Ta lại có $EK = DA$, $KM = AB$ nên $DA \cdot DB = EK \cdot EM = AE^2 = b^2$.

Bài toán phụ được chứng minh xong. Trở lại với bài 8.

**Cách dựng** (h.8):

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/480/figures/hinh-09-thcs-hinh8.svg' | relative_url }}" alt="Hình 8 — Cách dựng Bài 8">
  <figcaption>Hình 8</figcaption>
</figure>

- Dựng đoạn thẳng $BA = a$.
- Dựng điểm $D$ trên tia đối của tia $AB$ sao cho $DA \cdot DB = b^2$ (xem cách dựng ở bài toán phụ, nét dựng thể hiện trên hình).
- Dựng cung tròn tâm $B$ bán kính $BD$, cung này cắt đường thẳng $EA$ ở $C$.

**Chứng minh.** Gọi $I$ là giao điểm các đường phân giác trong của tam giác vuông $ABC$. Ta sẽ chứng minh $CI = b$. Thật vậy, ta có $CI^2 = DA \cdot DB$ (tính chất 4 của bài 1), $DA \cdot DB = b^2$ (theo cách dựng) nên $CI^2 = b^2$, suy ra $CI = b$ (đpcm).

## IV. Khai thác bài toán theo hướng tìm cực trị

**★ Bài 9 (lớp 9).** *Trong các tam giác vuông $ABC$ có cạnh huyền $BC$ cố định, $I$ là giao điểm các đường phân giác trong, tam giác nào có độ dài đoạn thẳng $AI$ lớn nhất?*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/480/figures/hinh-10-thcs-hinh9.svg' | relative_url }}" alt="Hình 9 — Bài 9">
  <figcaption>Hình 9</figcaption>
</figure>

**Lời giải** (h.9). Kẻ $IH \perp BC$, $IN \perp AB$, ta có $IH = IN$. Tam giác $ANI$ vuông cân tại $N$ nên $AI = IN\sqrt{2} = IH\sqrt{2}$. Do đó độ dài đoạn $AI$ lớn nhất $\Leftrightarrow IH$ lớn nhất. Do $\widehat{BIC} = 135^\circ$ nên $I$ chuyển động trên cung chứa góc $135^\circ$ dựng trên cạnh $BC$ cố định. Do đó $IH$ lớn nhất $\Leftrightarrow I$ là điểm chính giữa của cung chứa góc. Khi đó $IB = IC$ và $AB = AC$. Vậy $AI$ có độ dài lớn nhất khi tam giác $ABC$ vuông cân tại $A$.

Các thí dụ trên cho ta nhiều bài toán hay khi khai thác bài toán về tam giác vuông và các đường phân giác. Các bạn hãy khai thác bài toán đó để tìm thêm cho mình những kết quả mới nhé!
