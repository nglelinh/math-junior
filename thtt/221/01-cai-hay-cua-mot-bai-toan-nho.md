---
layout: thtt_article
title: "Cái hay của một bài toán nhỏ"
slug: "01-cai-hay-cua-mot-bai-toan-nho"
section: "Dành cho các bạn Trung học cơ sở"
author: "Trần Bá Sĩ (Thiệu Yên – Thanh Hóa)"
issue: 221
month: "11"
year: 1995
magazine_pages: "1"
pages: "1"
lang: vi
permalink: /thtt/221/01-cai-hay-cua-mot-bai-toan-nho/
---

Trong tập sách Toán (của Liên Xô) có bài toán sau:

> «Trong tam giác $ABC$ ($AB > AC$) có góc $\widehat{A} = \alpha$. Trên cạnh $AB$ lấy điểm $D$ sao cho $BD = AC$. Lấy điểm $E$ là trung điểm $AD$, $F$ là trung điểm $BC$. Tính góc $\widehat{BEF}$.»

Nghiên cứu kĩ bài toán này bạn sẽ thấy có hai điều đáng chú ý sau:

Thứ nhất, bài toán rất phong phú về lời giải. Sau đây xin trình bày các lời giải đó.

### Cách 1

Gọi $A'$ là điểm đối xứng của $A$ qua tâm $F$. Thế thì $ACA'B$ là hình bình hành $\Rightarrow AC \parallel BA' \Rightarrow AC = DB = BA' \Rightarrow \triangle DBA'$ cân tại $B$.

Từ đó chú ý rằng $EF \parallel DA'$ và $\widehat{A}$ bù với góc $\widehat{ABA'}$ nên:

$$\widehat{BEF} = \widehat{BDA'} = \frac{\widehat{A}}{2} = \frac{\alpha}{2}.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/221/figures/fig-01-bai-toan-nho-c1.svg' | relative_url }}" alt="Cách 1 — Gọi A' là điểm đối xứng của A qua tâm F">
  <figcaption>Cách 1: Lấy $A'$ đối xứng với $A$ qua $F$</figcaption>
</figure>

### Cách 2

Gọi $C'$ là điểm đối xứng của $C$ qua tâm $E$. Thế thì $ACDC'$ là hình bình hành $\Rightarrow AC \parallel DC'$ và $DB = DC' = AC$.

Suy ra $\triangle DBC'$ cân tại $D$, do đó $\widehat{B}_1 = \widehat{C}'_2$ và $\widehat{B}_1 + \widehat{C}'_2 = \widehat{C'DA}$.

Nhưng $\widehat{C'DA} = \widehat{A}$ (vì $C'D \parallel AC$), nên:

$$\widehat{B}_1 = \frac{1}{2}\widehat{C'DA} = \frac{1}{2}\widehat{A} = \frac{\alpha}{2}.$$

Chú ý trong $\triangle CBC'$ thì $EF$ là đường trung bình $\Rightarrow EF \parallel BC' \Rightarrow \widehat{BEF} = \widehat{B}_1 = \dfrac{\alpha}{2}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/221/figures/fig-02-bai-toan-nho-c2.svg' | relative_url }}" alt="Cách 2 — Gọi C' là điểm đối xứng của C qua tâm E">
  <figcaption>Cách 2: Lấy $C'$ đối xứng với $C$ qua $E$</figcaption>
</figure>

### Cách 3

Gọi $D'$ là điểm đối xứng với $D$ qua tâm $F$.

Tứ giác $DBD'C$ là hình bình hành $\Rightarrow DB = AC = CD' \Rightarrow \triangle ACD'$ cân tại $C$.

Xét tương tự như cách 1, ta cũng có $\widehat{BEF} = \dfrac{\alpha}{2}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/221/figures/fig-03-bai-toan-nho-c3.svg' | relative_url }}" alt="Cách 3 — Gọi D' là điểm đối xứng của D qua tâm F">
  <figcaption>Cách 3: Lấy $D'$ đối xứng với $D$ qua $F$</figcaption>
</figure>

### Cách 4

Nối $DC$, gọi $I$ là trung điểm $DC$.

Dễ thấy $EI \parallel AC$ và $EI = \dfrac{1}{2}AC$; $FI \parallel DB$ và $FI = \dfrac{1}{2}DB$.

Mà $AC = DB \Rightarrow EI = FI$. Do đó $\triangle EIF$ cân tại $I \Rightarrow \widehat{IEF} = \widehat{IFE}$.

Dễ thấy $\widehat{A}$ bù với $\widehat{EIF} \Rightarrow \widehat{EFI} = \dfrac{\widehat{A}}{2} = \dfrac{\alpha}{2}$.

Chú ý $IF \parallel AB \Rightarrow \widehat{BEF} = \widehat{EFI} = \dfrac{\alpha}{2}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/221/figures/fig-04-bai-toan-nho-c4.svg' | relative_url }}" alt="Cách 4 — Gọi I là trung điểm của DC">
  <figcaption>Cách 4: Lấy trung điểm $I$ của $DC$</figcaption>
</figure>

### Cách 5

Đặt $AC = b$, $AB = c$. Kẻ $FK \parallel AC$ ($K \in AB$) $\Rightarrow FK = \dfrac{AC}{2} = \dfrac{b}{2}$ và $BK = \dfrac{c}{2}$.

Ta có:

$$KE = BE - BK = \frac{c + b}{2} - \frac{c}{2} = \frac{b}{2}.$$

Suy ra $KE = KF \Rightarrow \triangle FKE$ cân tại $K \Rightarrow \widehat{BEF} = \dfrac{\alpha}{2}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/221/figures/fig-05-bai-toan-nho-c5.svg' | relative_url }}" alt="Cách 5 — Kẻ FK song song với AC">
  <figcaption>Cách 5: Kẻ $FK \parallel AC$</figcaption>
</figure>

### Cách 6

Kẻ phân giác $AK$ của góc $A$ ($K \in BC$). Đặt $BC = a$, $AB = c$, $AC = b$.

Ta có:

$$\frac{KB}{KC} = \frac{c}{b} \Rightarrow \frac{KB}{KB + KC} = \frac{c}{c + b} \Rightarrow \frac{KB}{a} = \frac{c}{c + b} \Rightarrow KB = \frac{ac}{c + b}.$$

Vậy:

$$\frac{KB}{AB} = \frac{\dfrac{ac}{b + c}}{c} = \frac{a}{b + c}. \tag{1}$$

Mặt khác, $BE = b + \dfrac{c - b}{2} = \dfrac{b + c}{2}$ và $BF = \dfrac{a}{2}$, vậy:

$$\frac{BF}{BE} = \frac{\dfrac{a}{2}}{\dfrac{b + c}{2}} = \frac{a}{b + c}. \tag{2}$$

Từ (1) và (2) $\Rightarrow \dfrac{KB}{AB} = \dfrac{BF}{BE} \Rightarrow \triangle EBF \sim \triangle ABK \Rightarrow \widehat{BEF} = \widehat{BAK} = \dfrac{\alpha}{2}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/221/figures/fig-06-bai-toan-nho-c6.svg' | relative_url }}" alt="Cách 6 — Kẻ đường phân giác AK">
  <figcaption>Cách 6: Kẻ đường phân giác $AK$</figcaption>
</figure>

---

Thứ hai, bài toán ta vừa giải ở trên là trường hợp đặc biệt của bài toán sau đây, mà có lẽ bạn học sinh nào cũng đã một lần gặp:

> «Tứ giác $ABCD$ có $AD = BC$, gọi $E, F$ lần lượt là trung điểm của $DC$ và $AB$. Đường thẳng $EF$ cắt $AD, BC$ kéo dài tại $K$ và $I$. Chứng minh rằng $\widehat{AKF} = \widehat{BIF}$.»

Bài toán ta vừa giải là trường hợp của bài toán này khi $A, D, C$ thẳng hàng. Cách giải của bài toán ta vừa nêu có phong phú như bài toán suy biến của nó không? Điều này xin dành cho các bạn suy nghĩ.
