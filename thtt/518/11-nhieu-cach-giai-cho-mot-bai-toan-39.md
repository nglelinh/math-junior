---
layout: thtt_article
title: "Nhiều cách giải cho một bài toán — Giải bài toán 39 & Đề bài toán 41"
slug: "11-nhieu-cach-giai-cho-mot-bai-toan-39"
section: "Nhiều cách giải cho một bài toán"
author: "Trần Thanh Hưng, Lê Mai & Trần Đức Phương"
issue: 518
month: 8
year: 2020
magazine_pages: "43–45"
pages: "43–45"
lang: vi
permalink: /thtt/518/11-nhieu-cach-giai-cho-mot-bai-toan-39/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/518/photos/sec-nhieu-cach-giai.webp' | relative_url }}" alt="Chuyên mục Nhiều cách giải cho một bài toán">
</figure>

**Bài toán 39.** *Cho tam giác $ABC$ nội tiếp đường tròn $(O)$. Gọi $D$ là điểm chính giữa cung $BC$ không chứa $A$. Vẽ đường tròn tâm $O'$ qua $A, D$ và đường tròn này cắt $AB$ tại $E$ ($E \ne A, B$), cắt $AC$ tại $G$ ($G \ne A, C$). Gọi trung điểm của $BC, EG$ theo thứ tự là $H, K$. Chứng minh $KH \perp AD$.*

### Cách 1. Chứng minh đường nối tâm $OO'$ song song với $KH$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/518/figures/fig-11-1.svg' | relative_url }}" alt="Hình vẽ Cách 1 Bài toán 39">
</figure>

Dễ thấy ba điểm $O, H, D$ thẳng hàng.

Từ $\overset{\frown}{BD} = \overset{\frown}{DC}$ (giả thiết) suy ra:
$$\widehat{EAD} = \widehat{BAD} = \widehat{DAC} = \widehat{DAG},$$
do đó $D$ là điểm chính giữa $\overset{\frown}{EG}$. Kết hợp với $K$ là trung điểm của $EG$ suy ra $O', K, D$ thẳng hàng.

Ta có:
$$\widehat{BOH} = \widehat{BOD} = 2\widehat{BAD} = 2\widehat{EAD} = \widehat{EO'D} = \widehat{EO'K}$$
và $\widehat{BHO} = \widehat{EKO'} = 90^\circ$ suy ra:
$$\triangle OBH \sim \triangle O'EK \text{ (g.g)} \Rightarrow \frac{OH}{OD} = \frac{OH}{OB} = \frac{O'K}{O'E} = \frac{O'K}{O'D}.$$
Áp dụng định lí Thales đảo ta có $HK \parallel OO'$. Do $OO' \perp AD$ suy ra $HK \perp AD$.

### Cách 2. Tạo ra đường thẳng $MN$ vuông góc với $AD$ rồi chứng minh nó song song với $HK$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/518/figures/fig-11-2.svg' | relative_url }}" alt="Hình vẽ Cách 2 Bài toán 39">
</figure>

Ta có:
$$\widehat{DCH} = \widehat{DCB} = \widehat{DAB} = \widehat{DAE} = \widehat{DEG} = \widehat{DEK}$$
$$\Rightarrow \triangle DCH \sim \triangle DEK \text{ (g.g)} \Rightarrow \frac{DH}{DK} = \frac{DC}{DE} \quad (1).$$
Vẽ hai đường kính $DM$ của đường tròn $(O)$ và $DN$ của đường tròn $(O')$ ta có $\widehat{DNE} = \widehat{DAG} = \widehat{DAC} = \widehat{DMC}$ suy ra:
$$\triangle DNE \sim \triangle DMC \text{ (g.g)} \Rightarrow \frac{DM}{DN} = \frac{DC}{DE} \quad (2).$$
Từ $(1)$ và $(2)$ suy ra: $\frac{DH}{DK} = \frac{DM}{DN} \Rightarrow MN \parallel HK$. Mặt khác ta có $MN \perp AD$ tại $A$ do đó $HK \perp AD$.

### Cách 3. Chứng minh hai góc của tam giác phụ nhau

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/518/figures/fig-11-3.svg' | relative_url }}" alt="Hình vẽ Cách 3 Bài toán 39">
</figure>

Gọi $M, N$ lần lượt là giao điểm của $BC$ với $AD$ và $EG$; $P$ là giao điểm của $HK$ và $AD$. Dễ thấy các tứ giác $BDNE$ và $DHKN$ nội tiếp. Đặt tia $Ax$ trùng với tia $AB$, ta có: $\widehat{DBx} = \widehat{DHP}$ $(1)$ (cùng bằng $\widehat{DNE}$). Áp dụng tính chất góc ngoài vào các tam giác $ABD, ACM$, ta có:
$$\widehat{DBx} = \widehat{BAD} + \widehat{BDA}, \qquad \widehat{CMP} = \widehat{MAC} + \widehat{MCA}.$$
Do vế phải hai đẳng thức này bằng nhau nên $\widehat{DBx} = \widehat{CMP}$ $(2)$.

Từ $(1)$ và $(2)$ suy ra $\widehat{DHP} = \widehat{CMP}$ hay $\widehat{DHP} = \widehat{HMP}$, mà $\widehat{DHP} + \widehat{PHM} = \widehat{DHM} = 90^\circ$, vậy $\widehat{HMP} + \widehat{PHM} = 90^\circ$. Suy ra: $\widehat{HPM} = 90^\circ$ hay $KH$ vuông góc với $AD$.

### Cách 4. Chứng minh đường phân giác của tam giác cân cũng chính là đường cao

**Bổ đề (Bài toán Simson).** *Cho tam giác $ABC$ nội tiếp trong đường tròn $(O)$. Điểm $D$ thuộc đường tròn $(O)$. Gọi $E, F, G$ lần lượt là chân đường vuông góc hạ từ $D$ đến $BC, AC, AB$. Khi đó $E, F, G$ thẳng hàng.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/518/figures/fig-11-simson.svg' | relative_url }}" alt="Hình vẽ Bổ đề đường thẳng Simson">
</figure>

Đường thẳng đó gọi là đường thẳng Simson ứng với điểm $D$ của tam giác $ABC$ (bổ đề này bạn đọc tự chứng minh).

*Trở lại bài toán:*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/518/figures/fig-11-4.svg' | relative_url }}" alt="Hình vẽ Cách 4 Bài toán 39">
</figure>

Gọi $F, T$ lần lượt là chân đường vuông góc hạ từ $D$ đến $AB, AC$. Vì $D$ nằm trên tia phân giác góc $BAC$ nên dễ thấy $AD$ vuông góc với $FT$.

Bây giờ ta chứng minh $K, H$ nằm trên đường thẳng $FT$. Thật vậy, vì tứ giác $ABDC$ nội tiếp nên ba điểm $T, H, F$ thẳng hàng, đó là đường thẳng Simson ứng với điểm $D$ của tam giác $ABC$. Tương tự, tứ giác $AEDG$ nội tiếp nên ba điểm $F, K, T$ thẳng hàng, đó là đường thẳng Simson ứng với điểm $D$ của tam giác $AEG$. Từ đây suy ra $H, K$ thuộc đường thẳng $FT$ hay $HK$ vuông góc với $AD$.

### Cách 5. Chứng minh tích vô hướng của hai vectơ bằng $0$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/518/figures/fig-11-5.svg' | relative_url }}" alt="Hình vẽ Cách 5 Bài toán 39">
</figure>

Vì các tứ giác $ABDC$ và $AEDG$ nội tiếp nên $\widehat{BDC} = \widehat{EDG} = 180^\circ - \widehat{A}$. Điều này chứng tỏ nếu $E$ nằm trong đoạn $AB$ thì $G$ nằm ngoài đoạn $AC$.

Sử dụng phép quay tâm $D$ một góc $\alpha = 180^\circ - \widehat{A}$ ta có:
$$\begin{cases} Q_D^\alpha(B) = C \\ Q_D^\alpha(E) = G \end{cases} \Rightarrow Q_D^\alpha(BE) = CG \Rightarrow BE = CG.$$
Vì $K, H$ lần lượt là trung điểm của $EG$ và $BC$ nên ta có:
$$\overrightarrow{AK} = \frac{\overrightarrow{AE} + \overrightarrow{AG}}{2}; \qquad \overrightarrow{AH} = \frac{\overrightarrow{AB} + \overrightarrow{AC}}{2}$$
$$\Rightarrow \overrightarrow{KH} = \overrightarrow{AH} - \overrightarrow{AK} = \frac{1}{2}\left[(\overrightarrow{AB} - \overrightarrow{AE}) + (\overrightarrow{AC} - \overrightarrow{AG})\right] = \frac{1}{2}\left(\overrightarrow{EB} + \overrightarrow{GC}\right).$$
Ta có:
$$\overrightarrow{AD} \cdot \overrightarrow{KH} = \frac{1}{2}\overrightarrow{AD} \cdot \left(\overrightarrow{EB} + \overrightarrow{GC}\right) = \frac{1}{2}\left(\overrightarrow{AD} \cdot \overrightarrow{EB} + \overrightarrow{AD} \cdot \overrightarrow{GC}\right).$$
Gọi $P, Q$ lần lượt là hình chiếu của $D$ lên $AB, AC$ thì được $AP = AQ$ và
$$\overrightarrow{AD} \cdot \overrightarrow{EB} + \overrightarrow{AD} \cdot \overrightarrow{GC} = \overrightarrow{AP} \cdot \overrightarrow{EB} + \overrightarrow{AQ} \cdot \overrightarrow{GC} = \overrightarrow{AQ} \cdot \overrightarrow{GC} - \overrightarrow{AP} \cdot \overrightarrow{BE}.$$
Do $BE = CG$ và $AP = AQ$ dẫn đến
$$\overrightarrow{AD} \cdot \overrightarrow{KH} = \frac{1}{2}\left(\overrightarrow{AQ} \cdot \overrightarrow{GC} - \overrightarrow{AP} \cdot \overrightarrow{BE}\right) = \frac{1}{2}(-AQ \cdot GC + AP \cdot BE) = 0.$$
Suy ra $AD \perp KH$.

*TRẦN THANH HƯNG (GV THCS Võ Trứ, Tuy An, Phú Yên)*

*Nhận xét:* Ngoài $5$ cách giải của bạn Trần Thanh Hưng, người giới thiệu đề toán, Tòa soạn Tạp chí TH&TT còn nhận được một số cách giải từ các bạn Nguyễn Văn Bản (Điện Biên), Trương Thị Thu Hà, Lê Thị Mỹ Duyên (Quảng Bình). — *LÊ MAI (Hà Nội)*

## ĐỀ BÀI TOÁN 41

*Mời các bạn gửi lời giải BÀI TOÁN 41 dưới đây về Tòa soạn Tạp chí TH&TT trước ngày 30.9.2020.*

**BÀI TOÁN 41.** *Giải phương trình*
$$3\cos 2x - \sqrt{3}\sin 2x + 2\sin x - 2\sqrt{3}\cos x + 1 = 0.$$
*TRẦN ĐỨC PHƯƠNG (GV THPT Giao Thủy, Nam Định)*
