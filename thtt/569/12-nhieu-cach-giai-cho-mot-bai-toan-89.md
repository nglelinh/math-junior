---
layout: thtt_article
title: "Nhiều cách giải cho một bài toán — Giải bài toán 89 & Đề bài toán 91"
slug: "12-nhieu-cach-giai-cho-mot-bai-toan-89"
section: "Nhiều cách giải cho một bài toán"
author: "La Đại Cương, Lê Mai & Trần Văn Hạnh"
issue: 569
month: 11
year: 2024
magazine_pages: "42–45"
lang: vi
permalink: /thtt/569/12-nhieu-cach-giai-cho-mot-bai-toan-89/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/569/photos/sec-nhieucachgiai.webp' | relative_url }}" alt="Chuyên mục Nhiều cách giải cho một bài toán">
</figure>

### Giải bài toán 89

**Bài toán 89.** *Cho $\triangle ABC$ cân tại $A$, $H$ là trung điểm $BC$. Gọi $D$ là hình chiếu vuông góc của $H$ trên $AC$, $E$ là trung điểm $HD$. Chứng minh $AE \perp BD$.*

Dưới đây là các lời giải do thầy *La Đại Cương (GV THPT Cam Lộ, Quảng Trị)* trình bày:

#### Cách 1 (Trực tâm)
<figure class="thtt-fig">
  <img src="{{ '/public/thtt/569/figures/fig-12-c1.svg' | relative_url }}" alt="Hình vẽ Cách 1 Bài toán 89">
  <figcaption>Cách 1: Dựng trung điểm $S$ của $DC$</figcaption>
</figure>

Gọi $S$ là trung điểm $DC$. Trong $\triangle AHS$:
- $ES \parallel HC \Rightarrow ES \perp AH$.
- $HE \perp AS$ (do $HD \perp AC$).

Suy ra $E$ là trực tâm $\triangle AHS$, nên $AE \perp HS$. Mặt khác $HS$ là đường trung bình $\triangle BCD$ nên $HS \parallel BD$. Do đó $AE \perp BD$.

#### Cách 2 (Tam giác đồng dạng trực tiếp)
<figure class="thtt-fig">
  <img src="{{ '/public/thtt/569/figures/fig-12-c2.svg' | relative_url }}" alt="Hình vẽ Cách 2 Bài toán 89">
  <figcaption>Cách 2, 7, 8, 12: Cấu hình cơ bản</figcaption>
</figure>

Xét $\triangle AEH$ và $\triangle BDC$:
- $\widehat{AHE} = 90^\circ - \widehat{HAC} = \widehat{BCD}$.
- $\dfrac{HE}{HA} = \dfrac{HD}{2HA} = \dfrac{HA \cdot HC}{2HA \cdot AC} = \dfrac{HC}{2AC} = \dfrac{HC \cdot DC}{2HC^2} = \dfrac{DC}{2HC} = \dfrac{CD}{CB}$.

Suy ra $\triangle AEH \sim \triangle BDC$ (c.g.c) $\Rightarrow \widehat{HAE} = \widehat{CBD}$. Vì $AH \perp BC$, suy ra $AE \perp BD$.

#### Cách 3 (Đối xứng qua $A$)
<figure class="thtt-fig">
  <img src="{{ '/public/thtt/569/figures/fig-12-c3.svg' | relative_url }}" alt="Hình vẽ Cách 3 Bài toán 89">
  <figcaption>Cách 3: Lấy $T$ đối xứng $D$ qua $A$</figcaption>
</figure>

Gọi $T$ đối xứng $D$ qua $A$. Từ $AD = \dfrac{AH^2}{AC}$ và $BH = HC$, ta có:
$$AD \cdot BH = AH \cdot \frac{AH \cdot HC}{AC} = AH \cdot HD \Leftrightarrow \frac{TA}{AH} = \frac{AD}{AH} = \frac{HD}{BH}.$$
Lại có $\widehat{TAH} = 180^\circ - \widehat{HAC} = 180^\circ - \widehat{DHC} = \widehat{BHD}$, suy ra $\triangle TAH \sim \triangle DHB$ (c.g.c) $\Rightarrow \widehat{THA} = \widehat{DBH}$. Do $AH \perp BH$ nên $TH \perp BD$. Vì $AE$ là đường trung bình $\triangle DTH$ nên $AE \parallel TH \Rightarrow AE \perp BD$.

#### Cách 4 (Đối xứng qua $D$)
<figure class="thtt-fig">
  <img src="{{ '/public/thtt/569/figures/fig-12-c4.svg' | relative_url }}" alt="Hình vẽ Cách 4 Bài toán 89">
  <figcaption>Cách 4: Lấy $J$ đối xứng $C$ qua $D$</figcaption>
</figure>

Gọi $J$ đối xứng $C$ qua $D$. Hai tam giác $DAE$ và $JBD$ lần lượt vuông tại $D, J$ và có:
$$\frac{JD}{JB} = \frac{DC}{2DH} = \frac{DC}{4DE}, \qquad \frac{DE}{DA} = \frac{DE \cdot DC}{HD^2} = \frac{DE \cdot DC}{4DE^2} = \frac{DC}{4DE}.$$
Suy ra $\triangle DAE \sim \triangle JBD \Rightarrow \widehat{EAD} = \widehat{DBJ}$. Vì $BJ \perp AD$, suy ra $BD \perp AE$.

#### Cách 5 (Đối xứng qua $H$)
<figure class="thtt-fig">
  <img src="{{ '/public/thtt/569/figures/fig-12-c5.svg' | relative_url }}" alt="Hình vẽ Cách 5 Bài toán 89">
  <figcaption>Cách 5: Lấy $D'$ đối xứng $D$ qua $H$</figcaption>
</figure>

Gọi $D'$ đối xứng $D$ qua $H$. Tứ giác $BD'CD$ là hình bình hành nên $\triangle BD'D$ vuông tại $D'$. Ta có $\dfrac{D'B}{D'D} = \dfrac{DC}{2DH}$.
Vì $\triangle DHC \sim \triangle DAH$, $\dfrac{DC}{DH} = \dfrac{DH}{DA} = \dfrac{2DE}{DA}$, suy ra $\dfrac{D'B}{D'D} = \dfrac{DE}{DA}$. Do đó $\triangle BD'D \sim \triangle EDA$. Vì $D'D \perp DA$, suy ra $BD \perp AE$.

#### Cách 6 (Tứ giác nội tiếp)
<figure class="thtt-fig">
  <img src="{{ '/public/thtt/569/figures/fig-12-c6.svg' | relative_url }}" alt="Hình vẽ Cách 6 Bài toán 89">
  <figcaption>Cách 6: Trung điểm $F$ của $BH$ và tứ giác nội tiếp $AFHE$</figcaption>
</figure>

Gọi $F$ là trung điểm $BH$. Vì $\triangle AHB \sim \triangle ADH$ có hai đường trung tuyến tương ứng $AF, AE$, nên $\triangle ABF \sim \triangle AHE$. Suy ra $\widehat{AFH} = 180^\circ - \widehat{AFB} = 180^\circ - \widehat{AEH} = \widehat{AED}$, tức tứ giác $AFHE$ nội tiếp.
Do đó $\widehat{AEF} = \widehat{AHF} = 90^\circ \Rightarrow AE \perp EF$. Vì $EF \parallel BD$ (đường trung bình $\triangle HBD$), suy ra $AE \perp BD$.

#### Cách 7 (Tích vô hướng vectơ)
Ta có:
$$\overrightarrow{BD} \cdot \overrightarrow{AE} = (\overrightarrow{BH} + \overrightarrow{HD}) \cdot \frac{\overrightarrow{AH} + \overrightarrow{AD}}{2} = \frac{1}{2}\left(\overrightarrow{BH} \cdot \overrightarrow{AD} + \overrightarrow{HD} \cdot \overrightarrow{AH}\right) = \frac{\cos C}{2}\big(BH \cdot AD - HD \cdot AH\big).$$
Vì $\triangle HBA \sim \triangle DHA$ nên $\dfrac{HB}{HA} = \dfrac{DH}{DA} \Leftrightarrow HB \cdot DA = DH \cdot HA$, suy ra $\overrightarrow{BD} \cdot \overrightarrow{AE} = 0$, hay $BD \perp AE$.

#### Cách 8 (Cơ sở vectơ vuông góc)
Chọn cơ sở $\overrightarrow{HA}, \overrightarrow{HC}$ và đặt $m = HA^2$, $n = HC^2$. Từ $\dfrac{AD}{AC} = \dfrac{AH^2}{AC^2} = \dfrac{m}{m + n}$ suy ra $\overrightarrow{HD} = \dfrac{n\overrightarrow{HA} + m\overrightarrow{HC}}{n + m}$. Từ đó:
$$\overrightarrow{BD} = \overrightarrow{HD} + \overrightarrow{HC} = \frac{n\overrightarrow{HA} + (2m + n)\overrightarrow{HC}}{n + m}, \qquad \overrightarrow{AE} = \frac{1}{2}\overrightarrow{HD} - \overrightarrow{HA} = \frac{(-2m - n)\overrightarrow{HA} + m\overrightarrow{HC}}{2(n + m)}.$$
Suy ra $\overrightarrow{BD} \cdot \overrightarrow{AE} = \dfrac{2m + n}{2(n + m)^2}\big(-n\cdot HA^2 + m\cdot HC^2\big) = \dfrac{2m + n}{2(n + m)^2}(-nm + mn) = 0 \Rightarrow AE \perp BD$.

#### Cách 9 (Định lý Menelaus và lượng giác)
<figure class="thtt-fig">
  <img src="{{ '/public/thtt/569/figures/fig-12-c9.svg' | relative_url }}" alt="Hình vẽ Cách 9 Bài toán 89">
  <figcaption>Cách 9: Hình chiếu $K$ của $D$ trên $BC$ và giao điểm $I = AE \cap BC$</figcaption>
</figure>

Gọi $K$ là hình chiếu của $D$ lên $BC$ và $I = AE \cap BC$. Theo định lý Menelaus cho $\triangle HDC$ và cát tuyến $AIE$:
$$\frac{IH}{IC} \cdot \frac{AC}{AD} \cdot \frac{ED}{EH} = 1 \Rightarrow \frac{IH}{IC} = \frac{AD}{AC} = \frac{AH^2}{AC^2} \Rightarrow \frac{IH}{HC} = \frac{AH^2}{AC^2 + AH^2} \Rightarrow \tan\widehat{IAH} = \frac{AH \cdot HC}{AC^2 + AH^2}.$$
Mặt khác $DK = \dfrac{HC^2 \cdot HA}{AC^2}$ và $BK = BH + HK = \dfrac{AC^2 + AH^2}{AC^2}HC$, nên $\tan\widehat{DBK} = \dfrac{DK}{BK} = \dfrac{HC \cdot HA}{AC^2 + AH^2}$. Suy ra $\widehat{IAH} = \widehat{DBK} \Rightarrow AI \perp BD$.

#### Cách 10 (Tọa độ phẳng $Oxy$)
<figure class="thtt-fig">
  <img src="{{ '/public/thtt/569/figures/fig-12-c10.svg' | relative_url }}" alt="Hình vẽ Cách 10 Bài toán 89">
  <figcaption>Cách 10: Chọn hệ trục tọa độ $Oxy$ gốc $H(0;0)$</figcaption>
</figure>

Chọn $H(0; 0)$, $B(-1; 0)$, $C(1; 0)$, $A(0; h)$. Tính được $D\left(\dfrac{h^2}{h^2 + 1};\; \dfrac{h}{h^2 + 1}\right)$ và $E\left(\dfrac{h^2}{2(h^2 + 1)};\; \dfrac{h}{2(h^2 + 1)}\right)$.
Khi đó $\overrightarrow{BD} = \left(\dfrac{2h^2 + 1}{h^2 + 1};\; \dfrac{h}{h^2 + 1}\right)$ và $\overrightarrow{AE} = \left(\dfrac{h^2}{2(h^2 + 1)};\; \dfrac{-h(2h^2 + 1)}{2(h^2 + 1)}\right)$, suy ra $\overrightarrow{BD} \cdot \overrightarrow{AE} = 0 \Rightarrow BD \perp AE$.

#### Cách 11 *(Ghi chú bản in)*
*(Trên trang 44 của tạp chí in, mục "Cách 11" vô tình in trùng nội dung và hình vẽ của Cách 3.)*

#### Cách 12 (Tính độ dài và định lý Côsin)
Chuẩn hóa $BC = 2$, $AH = h$. Khi đó $AC = \sqrt{h^2 + 1}$, $HD = \dfrac{h}{\sqrt{h^2 + 1}}$, $CD = \dfrac{1}{\sqrt{h^2 + 1}}$, $AD = \dfrac{h^2}{\sqrt{h^2 + 1}}$.
Tính theo công thức đường trung tuyến và định lý Côsin:
$$AE = \sqrt{\frac{AH^2 + AD^2}{2} - \frac{HD^2}{4}} = \frac{h}{2}\sqrt{\frac{4h^2 + 1}{h^2 + 1}}, \qquad BD = \sqrt{CB^2 + CD^2 - 2CB \cdot CD\cos C} = \sqrt{\frac{4h^2 + 1}{h^2 + 1}}.$$
Từ đó:
$$\cos\widehat{HAE} = \frac{AH^2 + AE^2 - HE^2}{2AH \cdot AE} = \frac{2h^2 + 1}{\sqrt{h^2 + 1}\sqrt{4h^2 + 1}} = \frac{BD^2 + BC^2 - DC^2}{2BD \cdot BC} = \cos\widehat{DBC}.$$
Suy ra $\widehat{HAE} = \widehat{DBC}$, hay $AE \perp BD$.

*Nhận xét (Lê Mai, Hà Nội):* Ngoài thầy La Đại Cương, nhiều bạn đọc ở Hải Phòng, Bình Định và Đồng Tháp cũng gửi các lời giải tương tự Cách 1 và Cách 10.

---

### Đề bài toán 91

**Bài toán 91.** *Cho các số thực $x, y$ thỏa mãn $x + y \neq 0$. Chứng minh bất đẳng thức*
$$x^2 + y^2 + \left(\frac{xy + 1}{x + y}\right)^2 \ge 2.$$
*(Hạn gửi lời giải về Tòa soạn TH&TT trước ngày 31/12/2024).*
— *Trần Văn Hạnh (GV Đại học Phạm Văn Đồng, Quảng Ngãi)*
