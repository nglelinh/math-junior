---
layout: thtt_article
title: "Tỷ số diện tích của hai tam giác"
slug: 01-ty-so-dien-tich-cua-hai-tam-giac
section: "Dành cho Trung học cơ sở"
author: "Nguyễn Anh Tuấn (GV THCS Hoà Hiếu 2, TX. Thái Hoà, Nghệ An)"
issue: 486
month: "12"
year: 2017
magazine_pages: "1–3, tiếp tr. 11"
pages: [3, 4, 5, 13]
lang: vi
permalink: /thtt/486/01-ty-so-dien-tich-cua-hai-tam-giac/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/486/photos/header-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho Trung học cơ sở">
</figure>

Việc vận dụng tỉ số diện tích của hai tam giác có hai góc bằng nhau hoặc bù nhau, giúp chúng ta có được lời giải tương đối tự nhiên cho một số bài toán liên quan đến tỉ số của hai đoạn thẳng.

### Bài toán 1
*Cho tam giác $ABC$ và tam giác $DEF$ có $\widehat{A} = \widehat{D}$ hoặc $\widehat{A} + \widehat{D} = 180^\circ$. Chứng minh rằng:*
$$\frac{S_{ABC}}{S_{DEF}} = \frac{AB \cdot AC}{DE \cdot DF}.$$

**Chứng minh.**

*Trường hợp 1:* $\widehat{A} = \widehat{D}$ (h.1).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/486/figures/hinh-01-thcs-h1-h2.svg' | relative_url }}" alt="Hình 1 và Hình 2 minh họa Bài toán 1">
  <figcaption>Hình 1 ($\widehat{A} = \widehat{D}$) và Hình 2 ($\widehat{A} + \widehat{D} = 180^\circ$)</figcaption>
</figure>

Trên các tia $AB, AC$ lần lượt lấy các điểm $M$ và $N$ sao cho $AM = DE, AN = DF$. Khi đó $\triangle AMN = \triangle DEF$ (c.g.c). Ta có:
$$\frac{S_{ABC}}{S_{DEF}} = \frac{S_{ABC}}{S_{AMN}} = \frac{S_{ABC}}{S_{ABN}} \cdot \frac{S_{ABN}}{S_{AMN}} = \frac{AC}{AN} \cdot \frac{AB}{AM} = \frac{AB \cdot AC}{DE \cdot DF}.$$

*Trường hợp 2:* $\widehat{A} + \widehat{D} = 180^\circ$ (h.2).

Trên tia $AC$ và tia đối của tia $AB$ lần lượt lấy các điểm $N$ và $M$ sao cho $AM = DE, AN = DF$. Khi đó $\triangle AMN = \triangle DEF$ (c.g.c). Ta có:
$$\frac{S_{ABC}}{S_{DEF}} = \frac{S_{ABC}}{S_{AMN}} = \frac{S_{ABC}}{S_{ABN}} \cdot \frac{S_{ABN}}{S_{AMN}} = \frac{AC}{AN} \cdot \frac{AB}{AM} = \frac{AB \cdot AC}{DE \cdot DF}.$$

Bây giờ chúng ta sẽ vận dụng bài toán 1 để chứng minh một số hệ thức hình học sau đây.

### Bài toán 2
*Cho tam giác nhọn $ABC$, các đường cao $AD, BE, CF$ cắt nhau tại $H$. Chứng minh rằng:*
a) $\dfrac{HB \cdot HC}{AB \cdot AC} + \dfrac{HC \cdot HA}{AB \cdot BC} + \dfrac{HA \cdot HB}{AC \cdot BC} = 1$;
b) $\dfrac{BC}{AH} + \dfrac{AC}{HB} = \dfrac{AB}{FH}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/486/figures/hinh-02-thcs-h3.svg' | relative_url }}" alt="Hình 3 minh họa Bài toán 2">
  <figcaption>Hình 3 (Bài toán 2)</figcaption>
</figure>

**Lời giải (h.3).**

a) Xét tứ giác $CEHD$ có $\widehat{CEH} = \widehat{CDH} = 90^\circ \Rightarrow \widehat{ACB} + \widehat{EHD} = 180^\circ \Rightarrow \widehat{ACB} + \widehat{AHB} = 180^\circ$. Tương tự: $\widehat{BAC} + \widehat{BHC} = 180^\circ$ và $\widehat{ABC} + \widehat{AHC} = 180^\circ$.

Do đó theo bài toán 1, ta có:
$$\frac{HB \cdot HC}{AB \cdot AC} + \frac{HC \cdot HA}{AB \cdot BC} + \frac{HA \cdot HB}{AC \cdot BC} = \frac{S_{HBC}}{S_{ABC}} + \frac{S_{HAC}}{S_{ABC}} + \frac{S_{HAB}}{S_{ABC}} = 1.$$

b) *Phân tích:* Nhân hai vế của hệ thức cần chứng minh với $\dfrac{HA \cdot HB \cdot HF}{AB \cdot BC \cdot AC}$ ta được
$$\frac{BC}{AH} + \frac{AC}{HB} = \frac{AB}{FH} \Leftrightarrow \frac{HB \cdot HF}{AB \cdot AC} + \frac{HA \cdot HF}{AB \cdot BC} = \frac{HA \cdot HB}{AC \cdot BC}.$$

*Lời giải:* Theo tính chất của hai góc kề bù ta có $\widehat{BHF} + \widehat{EHF} = 180^\circ$ và $\widehat{AHF} + \widehat{FHD} = 180^\circ$. Kết hợp với $\widehat{BAC} + \widehat{BHC} = 180^\circ$ và $\widehat{ABC} + \widehat{AHC} = 180^\circ$ (đã chứng minh ở câu a) suy ra $\widehat{BAC} = \widehat{BHF}$ và $\widehat{ABC} = \widehat{AHF}$.

Vì $\widehat{ACB} + \widehat{AHB} = 180^\circ$ và $\widehat{BAC} = \widehat{BHF}$; $\widehat{ABC} = \widehat{AHF}$ nên theo bài toán 1, ta có:
$$S_{HBF} + S_{HAF} = S_{HAB} \Rightarrow \frac{S_{HBF}}{S_{ABC}} + \frac{S_{HAF}}{S_{BAC}} = \frac{S_{HAB}}{S_{CAB}} \Rightarrow \frac{HB \cdot HF}{AB \cdot AC} + \frac{HA \cdot HF}{AB \cdot BC} = \frac{HA \cdot HB}{AC \cdot BC} \Rightarrow \frac{BC}{AH} + \frac{AC}{HB} = \frac{AB}{FH}.$$

### Bài toán 3
*Cho tam giác $ABC$ nội tiếp đường tròn $(O)$. Điểm $M$ thuộc cung $BC$ không chứa điểm $A$, gọi $MH, MI, MK$ theo thứ tự là các đường vuông góc kẻ từ $M$ đến $BC, AB, AC$. Chứng minh rằng:*
$$\frac{BC}{MH} = \frac{AB}{MI} + \frac{AC}{MK}.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/486/figures/hinh-03-thcs-h4.svg' | relative_url }}" alt="Hình 4 minh họa Bài toán 3">
  <figcaption>Hình 4 (Bài toán 3 — Đường thẳng Simson)</figcaption>
</figure>

**Lời giải (h.4).** Ta có ba điểm $I, H, K$ thẳng hàng (đường thẳng $IHK$ chính là đường thẳng Simson ứng với điểm $M$ của tam giác $ABC$). Vì các tứ giác $MHKC, MHBI, MKAI$ nội tiếp nên ta suy ra $\widehat{HMI} = \widehat{ABC}$; $\widehat{HMK} = \widehat{BCA}$; $\widehat{IMK} + \widehat{BAC} = 180^\circ$.

Theo bài toán 1, ta có:
$$S_{MIK} = S_{MHK} + S_{MHI} \Rightarrow \frac{S_{MIK}}{S_{ABC}} = \frac{S_{MHK}}{S_{ABC}} + \frac{S_{MHI}}{S_{ABC}} \Rightarrow \frac{MI \cdot MK}{AB \cdot AC} = \frac{MK \cdot MH}{BC \cdot AC} + \frac{MH \cdot MI}{AB \cdot BC} \Rightarrow \frac{BC}{MH} = \frac{AB}{MI} + \frac{AC}{MK}.$$

### Bài toán 4
*Cho tam giác $ABC$ nội tiếp đường tròn $(O)$. $M, N$ lần lượt là trung điểm của các cạnh $AC, BC$. Gọi $I$ là giao điểm của tia $NM$ với đường tròn $(O)$. Chứng minh rằng:*
$$\frac{BC}{IA} = \frac{CA}{IB} + \frac{AB}{IC}.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/486/figures/hinh-04-thcs-h5.svg' | relative_url }}" alt="Hình 5 minh họa Bài toán 4">
  <figcaption>Hình 5 (Bài toán 4)</figcaption>
</figure>

**Lời giải (h.5).** Vì $M, N$ lần lượt là trung điểm của $AC$ và $BC$ nên $MN$ là đường trung bình của $\triangle ABC \Rightarrow MN \parallel AB \Rightarrow S_{IAB} = S_{NAB} = \dfrac{1}{2} S_{ABC}$ (1).

Ta có: $S_{IBC} = S_{IABC} - S_{IAB} = S_{ABC} + S_{IAC} - S_{IAB} = \dfrac{1}{2} S_{ABC} + S_{IAC} + \left(\dfrac{1}{2} S_{ABC} - S_{IAB}\right)$ (2).

Từ (1) và (2) suy ra $S_{IBC} = S_{IAB} + S_{IAC} + (S_{IAB} - S_{IAB}) = S_{IAB} + S_{IAC}$.

Ta có $\widehat{BIC} = \widehat{BAC} \; (= \frac{1}{2}\text{sđ}\widehat{BC})$; $\widehat{AIB} = \widehat{BCA} \; (= \frac{1}{2}\text{sđ}\widehat{AB})$ và $\widehat{AIC} + \widehat{ABC} = 180^\circ$ (vì tứ giác $AICB$ nội tiếp). Theo bài toán 1, ta có:
$$S_{IBC} = S_{IAB} + S_{IAC} \Rightarrow \frac{S_{IBC}}{S_{ABC}} = \frac{S_{IAC}}{S_{ABC}} + \frac{S_{IAB}}{S_{ABC}} \Rightarrow \frac{IB \cdot IC}{AB \cdot AC} = \frac{IA \cdot IC}{BC \cdot AB} + \frac{IA \cdot IB}{BC \cdot AC} \Rightarrow \frac{BC}{IA} = \frac{AC}{IB} + \frac{AB}{IC}.$$

### Bài toán 5
*Cho tam giác $ABC$ có $BC = a, CA = b, AB = c$. Gọi $(I)$ là đường tròn nội tiếp tam giác. Chứng minh rằng:*
$$\frac{IA^2}{bc} + \frac{IB^2}{ca} + \frac{IC^2}{ab} = 1.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/486/figures/hinh-05-thcs-h6.svg' | relative_url }}" alt="Hình 6 minh họa Bài toán 5">
  <figcaption>Hình 6 (Bài toán 5)</figcaption>
</figure>

**Lời giải (h.6).** Kẻ $ID \perp AB, IE \perp AC, IF \perp BC$ ($D \in AB, E \in AC, F \in BC$) $\Rightarrow D, E, F \in (I)$. Theo tính chất của hai tiếp tuyến cắt nhau và định lí Pythagore ta có $AD = AE$ và $AI^2 = AD^2 + ID^2 = AD \cdot AE + ID \cdot IE$.

Xét tứ giác $ADIE$ có $\widehat{ADI} = \widehat{AEI} = 90^\circ \Rightarrow \widehat{BAC} + \widehat{DIE} = 180^\circ$. Vì $\widehat{BAC} + \widehat{DIE} = 180^\circ$ và $\widehat{DAE} = \widehat{BAC}$ nên theo bài toán 1 ta có:
$$\frac{S_{ADIE}}{S_{ABC}} = \frac{S_{ADE}}{S_{ABC}} + \frac{S_{DIE}}{S_{ABC}} = \frac{AD \cdot AE}{AB \cdot AC} + \frac{ID \cdot IE}{AB \cdot AC} = \frac{IA^2}{bc}.$$

Chứng minh tương tự, ta có: $\dfrac{S_{BDIF}}{S_{ABC}} = \dfrac{IB^2}{ca}$; $\dfrac{S_{CEIF}}{S_{ABC}} = \dfrac{IC^2}{ab}$. Suy ra
$$\frac{IA^2}{bc} + \frac{IB^2}{ca} + \frac{IC^2}{ab} = \frac{S_{ADIE}}{S_{ABC}} + \frac{S_{BDIF}}{S_{ABC}} + \frac{S_{CEIF}}{S_{ABC}} = 1.$$

### Bài toán 6
*Từ điểm $M$ nằm bên ngoài đường tròn $(O)$ kẻ hai tiếp tuyến $MA, MC$ và cát tuyến $MBD$ ($A, C$ là các tiếp điểm và $MB < MD$). Gọi $I$ là trung điểm của $AC$; $F$ là giao điểm của tia $BI$ với đường tròn $(O)$. Chứng minh rằng $DF \parallel AC$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/486/figures/hinh-06-thcs-h7-h8.svg' | relative_url }}" alt="Hình 7 và Hình 8 minh họa Bài toán 6">
  <figcaption>Hình 7 và Hình 8 (Bài toán 6)</figcaption>
</figure>

**Lời giải (h.7).** Xét $\triangle MAB$ và $\triangle MDA$ có $\widehat{AMB}$ chung; $\widehat{MAB} = \widehat{MDA} \; (= \frac{1}{2}\text{sđ}\widehat{AB}) \Rightarrow \triangle MAB \backsim \triangle MDA$ (g.g) $\Rightarrow \dfrac{AB}{AD} = \dfrac{MA}{MD}$ (1).

Tương tự $\triangle MBC \backsim \triangle MCD$ (g.g) $\Rightarrow \dfrac{BC}{CD} = \dfrac{MC}{MD}$ (2).

Từ (1), (2) và $MA = MC$ (theo tính chất của hai tiếp tuyến cắt nhau) $\Rightarrow \dfrac{AB}{AD} = \dfrac{BC}{CD} \Rightarrow \dfrac{AB}{BC} = \dfrac{AD}{CD}$ (3).

Kẻ $AH \perp BF; CK \perp BF \; (H, K \in BF) \Rightarrow \triangle AIH = \triangle CIK$ (cạnh huyền – góc nhọn) $\Rightarrow AH = CK \Rightarrow S_{ABF} = S_{BCF}$.

Vì tứ giác $ABCF$ nội tiếp đường tròn $(O) \Rightarrow \widehat{BAF} + \widehat{BCF} = 180^\circ$, theo bài toán 1 ta có:
$$S_{ABF} = S_{BCF} \Rightarrow 1 = \frac{S_{ABF}}{S_{BCF}} = \frac{AB \cdot AF}{BC \cdot CF}. \quad (4)$$

Từ (3) và (4) $\Rightarrow \dfrac{AD \cdot AF}{CD \cdot CF} = 1 \Rightarrow \dfrac{AD}{CF} = \dfrac{CD}{AF}$ *(kết hợp $\widehat{ADC} = \widehat{AFC}$)* $\Rightarrow \triangle ADC \backsim \triangle CFA$ (c.g.c) $\Rightarrow \widehat{ACD} = \widehat{CAF}$.

Mà $\widehat{CAF} = \widehat{CDF} \; (= \frac{1}{2}\text{sđ}\widehat{CF})$, do đó $\widehat{ACD} = \widehat{CDF} \Rightarrow AC \parallel DF$.

*Chú ý (h.8).* Ta có thể giải đơn giản hơn: từ $\triangle MAB \backsim \triangle MDA \Rightarrow MA^2 = MB \cdot MD$ (5). Vì $MA = MC$ và $OA = OC$ nên $MO$ là đường trung trực của $AC \Rightarrow I \in MO$. Gọi $N$ là giao điểm của tia $MI$ với $(O)$ ($O$ nằm giữa $I$ và $N$), trong $\triangle AMO$ vuông tại $A$ có $MA^2 = MI \cdot MO$ (6). Từ (5) và (6) suy ra $MD \cdot MB = MI \cdot MO \Rightarrow \dfrac{MD}{MO} = \dfrac{MI}{MB} \Rightarrow \triangle DMO \backsim \triangle IMB$ (c.g.c) $\Rightarrow \widehat{BIM} = \widehat{ODM}$ nên tứ giác $BIOD$ nội tiếp $\Rightarrow \widehat{FBD} = \widehat{DON}$. Mặt khác $\widehat{FBD} = \dfrac{1}{2}\widehat{FOD} \Rightarrow \widehat{DON} = \dfrac{1}{2}\widehat{FOD} \Rightarrow ON$ là tia phân giác góc $DOF$, nên $ON \perp DF \Rightarrow AC \parallel DF$.

### Bài toán 7
*Qua điểm $A$ ở bên ngoài đường tròn $(O)$ vẽ cát tuyến $ABC$. Gọi $E$ là điểm chính giữa của cung $BC$, $DE$ là đường kính của đường tròn $(O)$, $AD$ cắt đường tròn $(O)$ tại $I$, $IE$ cắt $BC$ tại $K$. Chứng minh rằng $AC \cdot BK = AB \cdot KC$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/486/figures/hinh-07-thcs-h9.svg' | relative_url }}" alt="Hình 9 minh họa Bài toán 7">
  <figcaption>Hình 9 (Bài toán 7)</figcaption>
</figure>

**Lời giải (h.9).** Vì $\widehat{BE} = \widehat{EC}$ nên $\widehat{BIE} = \widehat{CIE}$, mà $\widehat{EID} = 90^\circ$ (góc nội tiếp chắn nửa đường tròn), do đó $\widehat{AIB} = \widehat{CID}$. Theo bài toán 1, ta có:
$$\frac{BK}{KC} = \frac{S_{BIK}}{S_{CIK}} = \frac{IB \cdot IK}{CI \cdot IK} = \frac{IB}{CI}. \quad (1)$$

Vì $\widehat{AIC} + \widehat{CID} = 180^\circ$ và $\widehat{AIB} = \widehat{CID} \Rightarrow \widehat{AIC} + \widehat{AIB} = 180^\circ$ nên theo bài toán 1, ta có:
$$\frac{AB}{AC} = \frac{S_{IAB}}{S_{IAC}} = \frac{IA \cdot IB}{IC \cdot IA} = \frac{IB}{IC}. \quad (2)$$

Từ (1) và (2) suy ra $\dfrac{KB}{KC} = \dfrac{AB}{AC} \Rightarrow AC \cdot KB = AB \cdot KC$.

### Bài toán 8
*Cho đường tròn $(O)$, vẽ hai dây cung $AB, EF$ cắt nhau tại $I$ ($I$ nằm bên trong đường tròn). Gọi $M$ là trung điểm của $BF$, $MI$ cắt $AE$ tại $N$. Chứng minh rằng $\dfrac{AN}{EN} = \left(\dfrac{AI}{EI}\right)^2$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/486/figures/hinh-08-thcs-h10.svg' | relative_url }}" alt="Hình 10 minh họa Bài toán 8">
  <figcaption>Hình 10 (Bài toán 8)</figcaption>
</figure>

**Lời giải (h.10).** Vì $M$ là trung điểm của $BF \Rightarrow S_{FIM} = S_{BIM}$. Ta có $\triangle AIE \backsim \triangle FIB$ (g.g) $\Rightarrow \dfrac{FI}{BI} = \dfrac{AI}{EI}$ (1).

Mặt khác, theo tính chất của hai góc đối đỉnh ta có $\widehat{AIN} = \widehat{BIM}$ và $\widehat{EIN} = \widehat{FIM}$ nên theo bài toán 1, ta có:
$$\frac{AN}{EN} = \frac{S_{IAN}}{S_{IEN}} = \frac{S_{IAN}}{S_{MIB}} \cdot \frac{S_{FIM}}{S_{IEN}} = \frac{IA \cdot IN}{MI \cdot BI} \cdot \frac{IF \cdot IM}{EI \cdot IN} = \frac{IA}{EI} \cdot \frac{IF}{BI}. \quad (2)$$

Từ (1) và (2) $\Rightarrow \dfrac{AN}{EN} = \left(\dfrac{AI}{EI}\right)^2$.

## BÀI TẬP

1. Cho tam giác $ABC$ nhọn, có trực tâm $H$ và nội tiếp trong đường tròn tâm $O$. Gọi $D, E, F$ tương ứng là chân các đường cao của tam giác $ABC$ kẻ từ $A, B, C$; gọi $M$ là giao điểm của tia $AO$ và cạnh $BC$; gọi $N, P$ tương ứng là hình chiếu vuông góc của $M$ trên các cạnh $CA, AB$. Chứng minh rằng:
   a) $HE \cdot MN = HF \cdot MP$;
   b) Tứ giác $EFPN$ là tứ giác nội tiếp;
   c) $\dfrac{BD \cdot CM}{CD \cdot BM} = \left(\dfrac{AB}{AC}\right)^2$. *(Đề thi vào lớp 10 THPT chuyên Vĩnh Phúc – năm học 2015–2016, vòng 2).*
2. Cho hình bình hành $ABCD$, một đường thẳng $d$ bất kì cắt các cạnh $AB, AD$ và đoạn thẳng $AC$ lần lượt tại $M, N$ và $P$. Chứng minh rằng $\dfrac{AB}{AM} + \dfrac{AD}{AN} = \dfrac{AC}{AP}$.
3. Cho tam giác $ABC$ có trọng tâm $G$, một đường thẳng $d$ quay quanh $G$ và cắt các cạnh $AB, AC$ lần lượt tại $E$ và $F$. Chứng minh rằng $\dfrac{AB}{AE} + \dfrac{AC}{AF} = 3$.
4. Cho tam giác nhọn $ABC$ với trực tâm $H$. Chứng minh rằng tam giác $ABC$ là tam giác đều khi và chỉ khi $\dfrac{AH}{BC} = \dfrac{BH}{CA} = \dfrac{CH}{AB}$. *(Bài T5/418, tạp chí TH&TT tháng 4/2012).*
5. Cho tứ giác $ABCD$ nội tiếp đường tròn $(O)$, chứng minh rằng $AB \cdot CD + AD \cdot BC = AC \cdot BD$ (Định lí Ptolemy).
