---
layout: thtt_article
title: "Vận dụng tỉ số lượng giác của góc nhọn để chứng minh một số bài toán hình học phẳng"
slug: 03-van-dung-ti-so-luong-giac-cua-goc-nhon-de-chung-minh-hinh-hoc-phang
section: "Dành cho Trung học cơ sở"
author: "Nguyễn Văn Hiếu (GV THCS Vinh Hưng, Phú Lộc, Thừa Thiên Huế)"
issue: 484
month: "10"
year: 2017
magazine_pages: "4–6"
pages: [6, 7, 8]
lang: vi
permalink: /thtt/484/03-van-dung-ti-so-luong-giac-cua-goc-nhon-de-chung-minh-hinh-hoc-phang/
---

Khai thác tính chất cơ bản trong hình học lớp 9: nếu hai góc nhọn $\alpha, \beta$ có cùng một tỉ số lượng giác ($\sin, \cos, \tan$ hoặc $\cot$) thì $\alpha = \beta$, và hai tam giác vuông có cặp góc nhọn thỏa mãn điều kiện đó sẽ đồng dạng. Vận dụng khéo léo nhận xét này giúp rút gọn nhiều phép chứng minh hình học phẳng. Dưới đây là 13 bài toán minh họa.

## Bài toán 1
*Cho $\triangle ABC$ nhọn, các đường cao $BE, CD$. Chứng minh $\triangle ADE \backsim \triangle ACB$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/484/figures/hinh-01-ti-so-luong-giac.svg' | relative_url }}" alt="Hình 1: Tam giác nhọn ABC với hai đường cao BE, CD">
  <figcaption>Hình 1</figcaption>
</figure>

**Lời giải.** Ta có $\cos\widehat{A} = \dfrac{AE}{AB} = \dfrac{AD}{AC}$ và góc $\widehat{A}$ chung, suy ra $\triangle ADE \backsim \triangle ACB$.

## Bài toán 2
*Cho $\triangle ABC$ có $\widehat{B}, \widehat{C}$ nhọn, đường cao $AH = 12\text{ cm}$, $BH = 9\text{ cm}$, $HC = 16\text{ cm}$. Chứng minh $\triangle ABC$ vuông.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/484/figures/hinh-02-ti-so-luong-giac.svg' | relative_url }}" alt="Hình 2: Tam giác ABC với AH=12, BH=9, HC=16">
  <figcaption>Hình 2</figcaption>
</figure>

**Lời giải.** Các góc $\widehat{A_1}, \widehat{A_2}, \widehat{B}, \widehat{C}$ đều nhọn và
$$\tan\widehat{A_1} = \frac{BH}{AH} = \frac{9}{12} = \frac{3}{4}, \qquad \tan\widehat{C} = \frac{AH}{HC} = \frac{12}{16} = \frac{3}{4} \Rightarrow \widehat{A_1} = \widehat{C}.$$
Do đó $\widehat{A_1} + \widehat{A_2} = \widehat{C} + \widehat{A_2} = 90^\circ$, tức $\triangle ABC$ vuông tại $A$.

## Bài toán 3
*Cho $\triangle ABC$ có $\widehat{B}, \widehat{C}$ nhọn, đường cao $AH$; biết $AB = 15\text{ cm}$, $AC = 20\text{ cm}$, $BH = 9\text{ cm}$. Chứng minh $\triangle ABC$ vuông.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/484/figures/hinh-03-ti-so-luong-giac.svg' | relative_url }}" alt="Hình 3: Tam giác ABC với AB=15, AC=20, BH=9">
  <figcaption>Hình 3</figcaption>
</figure>

**Lời giải.** Trong $\triangle ABH$ vuông tại $H$: $AH^2 = AB^2 - BH^2 = 15^2 - 9^2 = 12^2 \Rightarrow AH = 12\text{ cm}$. Tương tự tính được $HC = 16\text{ cm}$, đưa về Bài toán 2.

## Bài toán 4
*Cho hình vuông $ABCD$, $M, N$ là trung điểm $BC, CD$. Chứng minh $AM \perp BN$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/484/figures/hinh-04-ti-so-luong-giac.svg' | relative_url }}" alt="Hình 4: Hình vuông ABCD với AM vuông góc BN">
  <figcaption>Hình 4</figcaption>
</figure>

**Lời giải.** Hai góc nhọn $\widehat{A_1}, \widehat{B_1}$ có $\tan\widehat{A_1} = \dfrac{BM}{AB} = \dfrac{1}{2} = \dfrac{CN}{BC} = \tan\widehat{B_1} \Rightarrow \widehat{A_1} = \widehat{B_1}$, suy ra $AM \perp BN$.

## Bài toán 5
*Gọi $O$ là tâm hình vuông $ABCD$, $M, N$ lần lượt là trung điểm $OB, CD$. Chứng minh $\widehat{AMN} = 90^\circ$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/484/figures/hinh-05-ti-so-luong-giac.svg' | relative_url }}" alt="Hình 5: Hình vuông ABCD, M trung điểm OB, N trung điểm CD">
  <figcaption>Hình 5</figcaption>
</figure>

**Lời giải.** Kẻ $NK \perp DB$. Ta có $\tan\widehat{A_1} = \dfrac{OM}{OA} = \dfrac{1}{2}$ và $\tan\widehat{M_1} = \dfrac{NK}{KM} = \dfrac{1}{2}$, nên $\widehat{A_1} = \widehat{M_1}$, kéo theo $\widehat{AMN} = 90^\circ$.

## Bài toán 6 (Bài 9 SGK Toán 9, tr. 70)
*Cho hình vuông $ABCD$, $I$ nằm giữa $A$ và $B$, $DI \cap CB = K$. Đường thẳng qua $D$ vuông góc với $DI$ cắt $BC$ tại $L$. Chứng minh $\triangle DIL$ vuông cân.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/484/figures/hinh-06-ti-so-luong-giac.svg' | relative_url }}" alt="Hình 6: Hình vuông ABCD và tam giác vuông cân DIL">
  <figcaption>Hình 6</figcaption>
</figure>

**Lời giải.** Có $\widehat{D_1} = \widehat{D_3}$ (cùng phụ $\widehat{D_2}$), suy ra $\cos\widehat{D_1} = \cos\widehat{D_3} \Rightarrow \dfrac{DA}{DI} = \dfrac{DC}{DL}$. Vì $DA = DC$ nên $DI = DL$, vậy $\triangle DIL$ vuông cân tại $D$.

## Bài toán 7
*Cho $\triangle ABC$ vuông cân tại $A$, trung tuyến $BD$. Đường thẳng qua $A$ vuông góc với $BD$ cắt $BC$ tại $E$. Chứng minh $EB = 2EC$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/484/figures/hinh-07-ti-so-luong-giac.svg' | relative_url }}" alt="Hình 7: Tam giác vuông cân ABC, trung tuyến BD">
  <figcaption>Hình 7</figcaption>
</figure>

**Lời giải.** Lấy $K$ trên tia đối của $CA$ sao cho $CK = CA$, kéo dài $AH$ cắt $BK$ tại $M$. Đặt $AB = 2a \Rightarrow AD = DC = a$, $CK = 2a$, $AK = 4a$. Ta có $\widehat{B_1} = \widehat{A_1}$ (cùng phụ $\widehat{ADB}$) và
$$\tan\widehat{B_1} = \frac{AD}{AB} = \frac{1}{2}, \qquad \tan\widehat{K} = \frac{AB}{AK} = \frac{2a}{4a} = \frac{1}{2} \Rightarrow \widehat{B_1} = \widehat{K} = \widehat{A_1}.$$
Suy ra $\triangle MAK$ cân tại $M$; vì $CA = CK$ nên $MC \perp AK \Rightarrow MC \parallel AB$, suy ra $MB = MK$. Khi đó $E$ là trọng tâm $\triangle ABK$, do đó $EB = 2EC$.

## Bài toán 8
*Cho $\triangle ABC$ nhọn có các đường cao $BD, CE$ cắt nhau tại $H$. Lấy $M \in HB$, $N \in HC$ sao cho $\widehat{AMC} = \widehat{ANB} = 90^\circ$. Chứng minh $\triangle AMN$ cân.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/484/figures/hinh-08-ti-so-luong-giac.svg' | relative_url }}" alt="Hình 8: Tam giác nhọn ABC và tam giác cân AMN">
  <figcaption>Hình 8</figcaption>
</figure>

**Lời giải.** Ta có $\cos\widehat{A} = \dfrac{AD}{AB} = \dfrac{AE}{AC} \Rightarrow AD \cdot AC = AE \cdot AB \Rightarrow AM^2 = AN^2 \Rightarrow AM = AN$. Vậy $\triangle AMN$ cân tại $A$.

## Bài toán 9
*Cho hình chữ nhật $ABCD$ có $AB = a > BC = b$. Lấy $M \in AB$ sao cho $BM = b$; kẻ $MN \perp AB$ ($N \in CD$). Kẻ $BK \perp AC$ ($K \in MN$). Chứng minh $\widehat{NDK} = 45^\circ$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/484/figures/hinh-09-ti-so-luong-giac.svg' | relative_url }}" alt="Hình 9: Hình chữ nhật ABCD và góc NDK = 45 độ">
  <figcaption>Hình 9</figcaption>
</figure>

**Lời giải.** Do $\widehat{A_1} = \widehat{K_1}$ (cùng phụ $\widehat{B_1}$) nên $\tan\widehat{A_1} = \tan\widehat{K_1} \Rightarrow \dfrac{b}{a} = \dfrac{b}{MK} \Rightarrow MK = a = DC$. Vì $MBCN$ là hình vuông nên $DN = DC - NC = KM - NM = NK$. Suy ra $\triangle NDK$ vuông cân tại $N$, hay $\widehat{NDK} = 45^\circ$.

## Bài toán 10
*Cho $\widehat{xOy} = 90^\circ$ và điểm $M$ cố định trên tia phân giác $Oz$. Đường thẳng thay đổi qua $M$ cắt $Ox, Oy$ tại $A, B$. Chứng minh $Q = \dfrac{1}{OA} + \dfrac{1}{OB}$ không đổi.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/484/figures/hinh-10-ti-so-luong-giac.svg' | relative_url }}" alt="Hình 10: Góc vuông xOy và điểm M trên tia phân giác Oz">
  <figcaption>Hình 10</figcaption>
</figure>

**Lời giải.** Kẻ $MH \perp Ox$, đặt $MH = OH = a$. Ta có $\tan\widehat{A} = \dfrac{OB}{OA} = \dfrac{HM}{HA} = \dfrac{a}{OA - a} \Rightarrow OA \cdot OB = a(OA + OB)$, suy ra $\dfrac{1}{OA} + \dfrac{1}{OB} = \dfrac{1}{a}$ không đổi.

## Bài toán 11
*Cho $\triangle ABC$ cân tại $A$, $M$ là trung điểm $BC$. Kẻ $MH \perp AC$, gọi $I$ là trung điểm $MH$. Chứng minh $AI \perp BH$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/484/figures/hinh-11-ti-so-luong-giac.svg' | relative_url }}" alt="Hình 11: Tam giác cân ABC với AI vuông góc BH">
  <figcaption>Hình 11</figcaption>
</figure>

**Lời giải.** Kẻ $BD \perp AC$. Vì $\widehat{C} = \widehat{M_2}$ (cùng phụ $\widehat{M_1}$) nên
$$\cos\widehat{C} = \cos\widehat{M_2} \Rightarrow \frac{DC}{BC} = \frac{MH}{AM} \Rightarrow \frac{DC}{2BC} = \frac{MH}{2AM} \Rightarrow \frac{HC}{BC} = \frac{IM}{AM}.$$
Suy ra $\triangle HCB \backsim \triangle IMA \Rightarrow \widehat{B_1} = \widehat{A_1}$, do đó $AI \perp BH$ tại $S$.

## Bài toán 12
*Cho hình vuông $ABCD$, $M \in BC$. Tia phân giác $\widehat{DAM}$ cắt $CD$ tại $S$. Kẻ $MH \perp AS$ cắt $AD$ tại $E$. Chứng minh $AS \le 2MS$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/484/figures/hinh-12-ti-so-luong-giac.svg' | relative_url }}" alt="Hình 12: Hình vuông ABCD và bất đẳng thức AS <= 2MS">
  <figcaption>Hình 12</figcaption>
</figure>

**Lời giải.** Kẻ $MK \perp AD$. Vì $AH \perp ME$ và $\widehat{A_1} = \widehat{A_2}$ nên $\triangle AEM$ cân tại $A$, suy ra $EM = 2HM \le 2MS$ $(1)$. Lại có $\widehat{A_1} = \widehat{M_1} \Rightarrow \cos\widehat{A_1} = \cos\widehat{M_1} \Rightarrow \dfrac{AD}{AS} = \dfrac{MK}{ME} \Rightarrow AS = ME$ (vì $AD = MK$) $(2)$. Từ $(1)$ và $(2)$ suy ra $AS \le 2MS$.

## Bài toán 13
*Cho $\triangle ABC$ vuông tại $A$, đường cao $AH$; $D, E$ là hình chiếu của $H$ lên $AB, AC$. Chứng minh:*
a) $\left(\dfrac{AB}{AC}\right)^3 = \dfrac{BD}{CE}$;
b) $AH^3 = HD \cdot HE \cdot BC$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/484/figures/hinh-13-ti-so-luong-giac.svg' | relative_url }}" alt="Hình 13: Tam giác vuông ABC với đường cao AH">
  <figcaption>Hình 13</figcaption>
</figure>

**Lời giải.**
a) Từ $AB^2 = BH \cdot BC$ và $AC^2 = CH \cdot BC$ suy ra $\left(\dfrac{AB}{AC}\right)^2 = \dfrac{BH}{CH}$, kéo theo
$$\left(\frac{AB}{AC}\right)^4 = \frac{BH^2}{CH^2} = \frac{BD \cdot AB}{CE \cdot AC} \Rightarrow \left(\frac{AB}{AC}\right)^3 = \frac{BD}{CE}.$$
b) Vì $\widehat{H_1} = \widehat{B}$ và $\widehat{H_2} = \widehat{C}$ nên $\cos\widehat{H_1} = \dfrac{HD}{AH} = \dfrac{AB}{BC}$ và $\cos\widehat{H_2} = \dfrac{HE}{AH} = \dfrac{AC}{BC}$. Nhân theo vế:
$$\frac{HD \cdot HE}{AH^2} = \frac{AB \cdot AC}{BC^2} = \frac{AH \cdot BC}{BC^2} = \frac{AH}{BC} \Rightarrow AH^3 = HD \cdot HE \cdot BC.$$
