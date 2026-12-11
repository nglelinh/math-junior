---
layout: thtt_article
title: "Về một tứ giác \"ĐẸP\""
slug: "01-ve-mot-tu-giac-dep"
section: "Dành cho Trung học cơ sở"
author: "Vũ Hữu Bình (Hà Nội)"
issue: 371
month: "05"
year: 2008
magazine_pages: "1–3"
pages: "1–3"
lang: vi
permalink: /thtt/371/01-ve-mot-tu-giac-dep/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/371/photos/banner-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho Trung học cơ sở">
</figure>

Trong nhiều bài toán, ta gặp tình huống sau: Từ điểm $K$ nằm ngoài đường tròn $(O)$, kẻ các tiếp tuyến $KA, KC$ và cát tuyến $KBD$ với đường tròn đó (h. 1). Tứ giác $ABCD$ ở hình 1 có nhiều tính chất thú vị, ta gọi nó là một "Tứ giác đẹp". Tứ giác đặc biệt này đã được nghiên cứu trên THTT số tháng 1/2001. Sau đây, chúng ta cùng tìm hiểu thêm một số tính chất của "tứ giác đẹp".

## A. Vài tính chất của tứ giác "đẹp"

Tính chất sau đây đã nhận được trên THTT số tháng 1/2001.

**Tính chất 1.** *Trong tứ giác "đẹp", các tích của hai cạnh đối bằng nhau.*

Tính chất 1 có liên quan đến tích của hai cạnh đối của một tứ giác nội tiếp, điều đó làm ta nhớ đến định lí Ptolemy: *Trong một tứ giác nội tiếp, tích của hai đường chéo bằng tổng các tích của hai cạnh đối* (bạn đọc tự chứng minh định lí này).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/371/figures/hinh-01-tu-giac-dep.svg' | relative_url }}" alt="Hình 1 — Tứ giác đẹp ABCD nội tiếp (O)">
  <figcaption>Hình 1</figcaption>
</figure>

Xét tứ giác $ABCD$ (h. 1), ta có $AB \cdot CD = AD \cdot BC$. Theo định lí Ptolemy ta có

$$AB \cdot CD + AD \cdot BC = AC \cdot BD.$$

Từ hai đẳng thức trên suy ra

$$AB \cdot CD = AD \cdot BC = \frac{1}{2} AC \cdot BD.$$

Từ đó ta nhận được tính chất sau.

**Tính chất 2.** *Trong tứ giác "đẹp", tích của hai cạnh đối bằng nửa tích của hai đường chéo.*

Xét tứ giác "đẹp" $ABCD$ nói trên, gọi $M$ là giao điểm của $AC$ và $KO$ (h. 2).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/371/figures/hinh-02-tu-giac-dep.svg' | relative_url }}" alt="Hình 2 — Giao điểm M của AC và KO">
  <figcaption>Hình 2</figcaption>
</figure>

Do $KA$ là tiếp tuyến của đường tròn $(O)$ nên

$$KA^2 = KB \cdot KD \tag{1}$$

Mặt khác, $AM$ là đường cao của tam giác vuông $AKO$ nên

$$KA^2 = KO \cdot KM \tag{2}$$

Từ (1), (2) suy ra $KB \cdot KD = KO \cdot KM$. Từ đó dễ dàng chứng minh được tính chất sau.

**Tính chất 3.** *Tứ giác $BMOD$ là tứ giác nội tiếp.*

Xét tứ giác "đẹp" $ABCD$, gọi $M$ là giao điểm của $AC$ và $KO$, kẻ $OH$ vuông góc với $BD$. Kéo dài $OH$ cắt $CA$ ở $E$ (h. 3).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/371/figures/hinh-03-tu-giac-dep.svg' | relative_url }}" alt="Hình 3 — Đường thẳng OH cắt CA ở E">
  <figcaption>Hình 3</figcaption>
</figure>

Theo tính chất 3, tứ giác $BMOD$ là tứ giác nội tiếp nên $\widehat{BMO} = 180^\circ - \widehat{BDO}$, suy ra

$$\widehat{BME} = \widehat{BMO} - 90^\circ = 180^\circ - \widehat{BDO} - 90^\circ = 90^\circ - \widehat{BDO} \tag{3}$$

Ta lại có

$$\widehat{BOE} = \widehat{DOE} = 90^\circ - \widehat{BDO} \tag{4}$$

Từ (3) và (4) suy ra $\widehat{BME} = \widehat{BOE}$, do đó ta có:

**Tính chất 4.** *Tứ giác $BMOE$ là tứ giác nội tiếp.*

Từ các tính chất 3 và 4, ta suy ra năm điểm $E, B, M, O, D$ thuộc cùng một đường tròn, do đó ta chứng minh được $\widehat{OBE} = 90^\circ$, $\widehat{ODE} = 90^\circ$, hay $EB$ và $ED$ là các tiếp tuyến của đường tròn $(O)$.

**Tính chất 5.** *$EB$ và $ED$ là các tiếp tuyến của đường tròn $(O)$.*

*Nhận xét.* Có thể diễn đạt tính chất 5 như sau: *Nếu tứ giác nội tiếp $ABCD$ có các tiếp tuyến tại $A$ và $C$ đồng quy với đường thẳng $BD$ thì các tiếp tuyến tại $B$ và $D$ cũng đồng quy với đường thẳng $AC$.*

## B. Khai thác các tính chất của tứ giác "đẹp"

Tứ giác "đẹp" còn nhiều tính chất lí thú thể hiện trong các bài toán sau.

### Bài toán 1

*Xét tứ giác "đẹp" $ABCD$. Gọi $N$ là giao điểm của $AC$ và $BD$. Chứng minh rằng*

$$\frac{NA}{NC} = \left(\frac{AB}{BC}\right)^2 = \left(\frac{AD}{CD}\right)^2.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/371/figures/hinh-04-tu-giac-dep.svg' | relative_url }}" alt="Hình 4 — Giao điểm N của AC và BD">
  <figcaption>Hình 4</figcaption>
</figure>

**Lời giải (h. 4).** Theo tính chất 1 ta có $AB \cdot CD = AD \cdot BC$, suy ra $\dfrac{AB}{BC} = \dfrac{AD}{CD} = k$.

Dễ thấy:
- $\triangle AND \backsim \triangle BNC$ (g.g) nên $\dfrac{NA}{NB} = \dfrac{AD}{BC}$ *(5)*
- $\triangle ANB \backsim \triangle DNC$ (g.g) nên $\dfrac{NB}{NC} = \dfrac{AB}{CD}$ *(6)*

Nhân theo vế (5) với (6) có $\dfrac{NA}{NB} \cdot \dfrac{NB}{NC} = \dfrac{AD}{BC} \cdot \dfrac{AB}{CD}$ hay $\dfrac{NA}{NC} = \dfrac{AB}{BC} \cdot \dfrac{AD}{CD} = k \cdot k = k^2$.

Vậy $\dfrac{NA}{NC} = \left(\dfrac{AB}{BC}\right)^2 = \left(\dfrac{AD}{CD}\right)^2$. $\square$

### Bài toán 2

*Xét tứ giác "đẹp" $ABCD$. Gọi $M$ là trung điểm của $AC$. Chứng minh rằng $\widehat{ADB} = \widehat{MDC}$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/371/figures/hinh-05-tu-giac-dep.svg' | relative_url }}" alt="Hình 5 — Cách 1 Bài toán 2">
  <figcaption>Hình 5</figcaption>
</figure>

**Lời giải.**

*Cách 1 (h. 5).* Ta có $\widehat{ABD} = \widehat{ACD}$ (góc nội tiếp cùng chắn cung $\widehat{AD}$). Từ tính chất 2 ta có $AB \cdot CD = \dfrac{1}{2} AC \cdot BD = MC \cdot BD$. Suy ra $\dfrac{AB}{BD} = \dfrac{MC}{CD}$. Từ đó $\triangle ABD \backsim \triangle MCD$ (c.g.c), suy ra $\widehat{ADB} = \widehat{MDC}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/371/figures/hinh-06-tu-giac-dep.svg' | relative_url }}" alt="Hình 6 — Cách 2 Bài toán 2">
  <figcaption>Hình 6</figcaption>
</figure>

*Cách 2 (h. 6).* Kẻ $OH \perp BD$, cắt $CA$ ở $E$. Theo tính chất 5, $BE$ là tiếp tuyến của đường tròn $(O)$ nên

$$\widehat{BCD} = \widehat{EBD} \tag{7}$$

Theo các tính chất 3 và 4, các điểm $E, B, M, D$ thuộc cùng một đường tròn nên

$$\widehat{EMD} = \widehat{EBD} \tag{8}$$

Từ (7) và (8) suy ra $\widehat{BCD} = \widehat{EMD}$, dẫn đến $\widehat{BAD} = \widehat{CMD}$.

Xét hai tam giác $BAD$ và $CMD$ có $\widehat{BAD} = \widehat{CMD}$ (chứng minh trên), $\widehat{ABD} = \widehat{MCD}$ (góc nội tiếp). Do đó $\widehat{ADB} = \widehat{MDC}$. $\square$

**Nhận xét.**
a) Trong bài toán trên $\widehat{ADB} = \widehat{MDC}$, tức là góc tạo bởi $DB$ và cạnh $DA$ bằng góc tạo bởi trung tuyến $DM$ và cạnh $DC$, ta gọi $DB$ là *đường đối trung* của tam giác $DAC$. Bằng cách chứng minh tương tự như chứng minh bài toán 2, ta cũng có các kết quả sau:
- $BD$ là đường đối trung của tam giác $BAC$;
- $AC$ là đường đối trung của tam giác $ABD$;
- $CA$ là đường đối trung của tam giác $CBD$.

b) Có thể diễn đạt bài toán 2 như sau: *Trong một tứ giác "đẹp", đường chéo này là đường đối trung của tam giác có một cạnh là đường chéo kia, hai cạnh còn lại là hai cạnh của tứ giác.*

### Bài toán 3

*Xét tứ giác "đẹp" $ABCD$. Gọi $M$ là trung điểm của $AC$, $F$ là giao điểm của $BM$ và đường tròn $(O)$. Chứng minh rằng $DF$ song song với $AC$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/371/figures/hinh-07-tu-giac-dep.svg' | relative_url }}" alt="Hình 7 — Chứng minh DF song song với AC">
  <figcaption>Hình 7</figcaption>
</figure>

**Lời giải.**

*Cách 1 (h. 7).* Kẻ $OH \perp BD$. Theo tính chất 3, $BMOD$ là tứ giác nội tiếp nên $\widehat{KMB} = \widehat{D_1}$. Suy ra hai góc phụ với hai góc trên bằng nhau, tức là $\widehat{AMB} = \widehat{DOH}$. Ta lại có $\widehat{DOH} = \widehat{DFB}$ (cùng bằng nửa số đo cung $BD$). Do đó $\widehat{AMB} = \widehat{DFB}$, vậy $DF \parallel AC$.

*Cách 2 (h. 7).* Theo tính chất của góc nội tiếp ta có $\widehat{CDF} = \widehat{CBF}$, $\widehat{ACD} = \widehat{ABD}$. Theo bài toán 2, ta có $\widehat{ABD} = \widehat{CBF}$. Suy ra $\widehat{ACD} = \widehat{CDF}$, vậy $DF \parallel AC$. $\square$

Tiếp tục khai thác tứ giác "đẹp", chắc chắn bạn đọc sẽ còn phát hiện thêm nhiều kết quả lí thú. Bạn đọc yêu thích tứ giác "đẹp" có thể làm thêm bài tập sau.

### Bài tập

Cho đường tròn $(O)$, dây $AB$. Gọi $C$ là điểm đối xứng với $A$ qua $B$. Kẻ tiếp tuyến tại $A$ cắt $CD$ ở $E$. Gọi $I$ là giao điểm của $EB$ với đường tròn $(O)$. Chứng minh rằng:
a) $\triangle AID \backsim \triangle CBD$;
b) $ID$ song song với $AB$.
