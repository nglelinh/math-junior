---
layout: thtt_article
title: "Nhiều cách giải cho một bài toán — Bài toán 21 & Bài toán 23"
slug: "12-nhieu-cach-giai-cho-mot-bai-toan-21"
section: "Nhiều cách giải cho một bài toán"
author: "Trần Xuân Đáng, Lê Mai & Đậu Công Nho"
issue: 500
month: 2
year: 2019
magazine_pages: "44–45"
lang: vi
permalink: /thtt/500/12-nhieu-cach-giai-cho-mot-bai-toan-21/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/500/photos/sec-nhieu-cach-giai.webp' | relative_url }}" alt="Chuyên mục Nhiều cách giải cho một bài toán">
</figure>

**BÀI TOÁN 21.** *Cho tam giác nhọn $ABC$ nội tiếp đường tròn $(O)$, $AB < AC$. Các tiếp tuyến của đường tròn $(O)$ tại $B$ và $C$ cắt nhau tại $P$. Gọi $M$ là trung điểm của đoạn thẳng $BC$. Chứng minh rằng $\widehat{BAP} = \widehat{CAM}$.*

### Cách 1

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/500/figures/fig-12-c1.svg' | relative_url }}" alt="Hình minh họa Cách 1 Bài toán 21">
  <figcaption>Hình minh họa Cách 1</figcaption>
</figure>

Gọi $D$ là giao điểm khác $A$ của $AP$ và đường tròn $(O)$. Trên đoạn thẳng $BC$ lấy điểm $N$ sao cho $\widehat{CAN} = \widehat{BAD}$.

Ta có $\widehat{ACN} = \widehat{ADB}$, suy ra tam giác $CAN$ đồng dạng với tam giác $DAB$ (g.g), dẫn đến
$$\frac{AC}{DA} = \frac{CN}{BD}. \quad (1)$$

Ta có $\widehat{BAN} = \widehat{DAC}$ và $\widehat{ABN} = \widehat{ADC}$ nên tam giác $ABN$ đồng dạng với tam giác $ADC$. Suy ra
$$\frac{AB}{AD} = \frac{BN}{CD}. \quad (2)$$

Từ $(1)$ và $(2)$ suy ra $\dfrac{AC}{AB} = \dfrac{CN}{BN} \cdot \dfrac{CD}{BD}$.

Ta có $\widehat{BAD} = \widehat{DBP}$, suy ra tam giác $BAP$ đồng dạng với tam giác $DBP$, suy ra $\dfrac{AB}{BD} = \dfrac{AP}{BP}$.

Tương tự có $\dfrac{AC}{CD} = \dfrac{AP}{CP}$.

Vì $BP = CP$ nên $\dfrac{AB}{BD} = \dfrac{AC}{CD} \Rightarrow \dfrac{AC}{AB} = \dfrac{CD}{BD}$.

Suy ra $\dfrac{CN}{BN} = 1 \Rightarrow BN = CN$, hay $N$ là trung điểm của đoạn thẳng $BC$, do đó $N \equiv M \Rightarrow \widehat{BAP} = \widehat{CAM}$.

### Cách 2

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/500/figures/fig-12-c2.svg' | relative_url }}" alt="Hình minh họa Cách 2 Bài toán 21">
  <figcaption>Hình minh họa Cách 2</figcaption>
</figure>

Gọi $D$ là giao điểm khác $A$ của $AP$ và đường tròn $(O)$, khi đó $\widehat{BAD} = \widehat{DBP}$, suy ra tam giác $BAP$ đồng dạng với tam giác $DBP$, suy ra $\dfrac{AB}{BD} = \dfrac{AP}{BP}$.

Tương tự có $\dfrac{AC}{CD} = \dfrac{AP}{CP}$.

Vì $BP = CP$ nên
$$\frac{AB}{BD} = \frac{AC}{CD} \Rightarrow AB \cdot CD = AC \cdot BD.$$

Áp dụng định lí Ptolemy cho tứ giác nội tiếp $ABCD$ ta có:
$$AB \cdot CD + AC \cdot BD = AD \cdot BC \Rightarrow 2AC \cdot BD = AD \cdot BC \Rightarrow AC \cdot BD = AD \cdot CM \Rightarrow \frac{AC}{AD} = \frac{CM}{BD}.$$

Mặt khác $\widehat{ACM} = \widehat{ADB}$ nên $\triangle ADB \backsim \triangle ACM$, suy ra $\widehat{BAP} = \widehat{CAM}$.

### Cách 3

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/500/figures/fig-12-c3.svg' | relative_url }}" alt="Hình minh họa Cách 3 Bài toán 21">
  <figcaption>Hình minh họa Cách 3</figcaption>
</figure>

Kẻ $PE \perp AB$, $PF \perp AC$ ($E \in AB$, $F \in AC$). Gọi $K$ là giao điểm của $EM$ và $AC$; $H$ là giao điểm của $AM$ và $EF$.

Ta có $PB = PC$ nên tam giác $PBC$ cân tại $P$. Vì $M$ là trung điểm của $BC$ nên $PM \perp BC$. Suy ra tứ giác $BMPE$ nội tiếp được trong một đường tròn, dẫn đến $\widehat{BEM} = \widehat{BPM}$.

Mặt khác $\widehat{BAC} = \widehat{PBC}$ nên
$$\widehat{BEM} + \widehat{BAC} = \widehat{BPM} + \widehat{PBC} = 90^\circ.$$

Suy ra $\widehat{EKA} = 90^\circ$ hay $EK \perp AK$, nên $EM \perp AF$. Tương tự $FM \perp AE$, suy ra $M$ là trực tâm của tam giác $AEF$. Từ đó $AH \perp EF \Rightarrow \widehat{HAF} + \widehat{HFA} = 90^\circ$.

Mặt khác $\widehat{PFE} + \widehat{HFA} = 90^\circ \Rightarrow \widehat{HAF} = \widehat{PFE}$.

Tứ giác $AEPF$ có $\widehat{AEP} + \widehat{AFP} = 180^\circ$ nên tứ giác $AEPF$ nội tiếp được trong một đường tròn. Suy ra $\widehat{BAP} = \widehat{PFE}$.

Mặt khác $\widehat{PFE} = \widehat{CAM} \Rightarrow \widehat{BAP} = \widehat{CAM}$.

### Cách 4

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/500/figures/fig-12-c4.svg' | relative_url }}" alt="Hình minh họa Cách 4 Bài toán 21">
  <figcaption>Hình minh họa Cách 4</figcaption>
</figure>

Gọi $D$ là giao điểm khác $A$ của $AP$ và đường tròn $(O)$. Ta có $PB = PC$ suy ra tam giác $PBC$ cân tại $P$. Mặt khác vì $M$ là trung điểm của $BC$ nên $PM \perp BC$. Ta có $OB = OC$ nên tam giác $OBC$ cân tại $O$. Do $M$ là trung điểm của $BC$ nên $OM \perp BC$. Từ đó ba điểm $O, M, P$ thẳng hàng và $OP \perp BC$.

Tam giác $OBP$ vuông tại $B$ có $BM \perp OP$ nên
$$OB^2 = OM \cdot OP \Rightarrow OA^2 = OM \cdot OP \Rightarrow \frac{AO}{PO} = \frac{OM}{OA}.$$

Từ đó tam giác $AOM$ đồng dạng với tam giác $POA$, suy ra
$$\widehat{OMA} = \widehat{OAP} = \frac{1}{2}(180^\circ - \widehat{AOD}) = \frac{1}{2}(180^\circ - 2\widehat{ACD}) = 90^\circ - \widehat{ACD}.$$

Suy ra $\widehat{AMC} = 90^\circ + \widehat{OMA} = 180^\circ - \widehat{ACD} = \widehat{ABD}$. Do đó
$$\widehat{CAM} = 180^\circ - \widehat{AMC} - \widehat{ACM} = 180^\circ - \widehat{ABD} - \widehat{ADB} = \widehat{BAD}.$$

Vậy $\widehat{BAP} = \widehat{CAM}$.

### Cách 5

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/500/figures/fig-12-c5.svg' | relative_url }}" alt="Hình minh họa Cách 5 Bài toán 21">
  <figcaption>Hình minh họa Cách 5</figcaption>
</figure>

Gọi $D$ là giao điểm khác $A$ của $AP$ và đường tròn $(O)$; $K$ là giao điểm của $AD$ và $BC$. Ta có tam giác $KBD$ đồng dạng với tam giác $KCA$ suy ra
$$\frac{KB}{KA} = \frac{BD}{AC}. \quad (1)$$

Ta có $\widehat{BAD} = \widehat{DBP}$, suy ra tam giác $BAP$ đồng dạng với tam giác $DBP$, suy ra $\dfrac{AB}{BD} = \dfrac{AP}{BP}$. Tương tự có $\dfrac{AC}{CD} = \dfrac{AP}{CP}$. Vì $BP = CP$ nên
$$\frac{AB}{BD} = \frac{AC}{CD} \Rightarrow \frac{BD}{CD} = \frac{AB}{AC}. \quad (2)$$

Ta có tam giác $KBA$ đồng dạng với tam giác $KCD$ nên
$$\frac{KA}{KC} = \frac{AB}{CD}. \quad (3)$$

Từ $(1), (2), (3)$ suy ra $\dfrac{KB}{KC} = \left(\dfrac{AB}{AC}\right)^2$.

Kẻ đường thẳng đi qua $C$ song song với $AB$ cắt $AD$, $AM$ theo thứ tự tại $E, N$. Ta có $\triangle MCN = \triangle MBA \Rightarrow CN = AB$.

Vì $AB \parallel CE$ nên theo hệ quả của định lí Thales ta có:
$$\frac{KB}{KC} = \frac{AB}{CE} \Rightarrow \frac{AB^2}{AC^2} = \frac{AB}{CE}.$$

Từ đó $AC^2 = AB \cdot CE \Rightarrow AC^2 = CN \cdot CE \Rightarrow \dfrac{CN}{AC} = \dfrac{AC}{CE}$.

Do đó tam giác $CNA$ đồng dạng với tam giác $CAE \Rightarrow \widehat{CAN} = \widehat{CEA}$. Mặt khác vì $AB \parallel CE$ nên $\widehat{CEA} = \widehat{BAD} \Rightarrow \widehat{BAP} = \widehat{CAM}$.

Bằng cách tương tự bạn đọc có thể giải được bài toán sau:

**Bài toán 21.** *Cho tam giác $ABC$ có $AB < AC$. Đường tròn $(I)$ nội tiếp tam giác $ABC$ tiếp xúc với $BC, CA, AB$ theo thứ tự tại $D, E, F$. Gọi $M$ là trung điểm của đoạn thẳng $EF$. Chứng minh rằng $\widehat{FDA} = \widehat{MDE}$.*

*TRẦN XUÂN ĐÁNG (5/7/136 Phan Đình Phùng, TP. Nam Định)*

**Nhận xét.** Ngoài 5 cách giải nêu trên của tác giả Trần Xuân Đáng, Tòa soạn còn nhận được một số cách giải khác của bạn *Nguyễn Văn Luân*, GV THCS Hợp Tiến, Nam Sách, **Hải Dương**; *Nguyễn Văn Bản*, GV THCS Thanh Yên, h. Điện Biên, **tỉnh Điện Biên**; *Nguyễn Duy Phước*, 10 Toán 1, THPT chuyên Quốc học Huế, **Thừa Thiên Huế**; *Trương Quang An*, xã Nghĩa Thắng, huyện Tư Nghĩa, tỉnh **Quảng Ngãi**. Xin hoan nghênh tất cả các bạn.

*LÊ MAI (Hà Nội)*

---

*Mời các bạn gửi lời giải Bài toán 23 dưới đây về Tòa soạn Tạp chí TH&TT trước ngày 31.3.2019.*

**BÀI TOÁN 23.** *Cho tam giác $ABC$. Gọi $M$ là trung điểm của $BC$; $G$ là một điểm trên cạnh $AB$ sao cho $GB = 2GA$. Các đường $MG$ và $CA$ cắt nhau tại $D$. Chứng minh $G$ là trọng tâm của tam giác $BCD$.*

*ĐẬU CÔNG NHO (GV THCS Cao Xuân Huy, Diễn Châu, Nghệ An)*
