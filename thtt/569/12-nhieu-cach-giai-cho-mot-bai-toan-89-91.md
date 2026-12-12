---
layout: thtt_article
title: "Nhiều cách giải cho một bài toán (Giải bài toán 89 – Đề bài toán 91)"
slug: "nhieu-cach-giai-cho-mot-bai-toan-89-91"
section: "Nhiều cách giải cho một bài toán"
author: "La Đại Cương – Lê Mai – Trần Văn Hạnh"
issue: 569
month: 11
year: 2024
magazine_pages: "42–45"
pages: "42–45"
lang: vi
permalink: /thtt/569/nhieu-cach-giai-cho-mot-bai-toan-89-91/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/569/photos/sec-nhieu-cach-giai.webp' | relative_url }}" alt="Chuyên mục Nhiều cách giải cho một bài toán">
</figure>

## Giải bài toán 89 (12 cách giải)

*— La Đại Cương (GV THPT Cam Lộ, Quảng Trị)*

**BÀI TOÁN 89.** *Cho tam giác $ABC$ cân tại $A$ với $H$ là trung điểm $BC$. Hình chiếu vuông góc của $H$ trên $AC$ là $D$. Gọi $E$ là trung điểm $HD$. Chứng minh $AE \perp BD$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/569/figures/fig-12-bai89-c1-6.svg' | relative_url }}" alt="Minh họa Cách 1 và Cách 6 của Bài toán 89">
  <figcaption>Minh họa phép dựng phụ cho Cách 1 (trái) và Cách 6 (phải).</figcaption>
</figure>

**Cách 1 (Trực tâm).** Gọi $S$ là trung điểm $DC$. Trong $\triangle AHS$ có $ES \parallel HC \Rightarrow ES \perp AH$ và $HE \perp AS$ (do $HD \perp AC$). Vậy $E$ là trực tâm $\triangle AHS$, suy ra $AE \perp HS$. Mặt khác $HS \parallel BD$ (đường trung bình $\triangle BDC$) nên $AE \perp BD$.

**Cách 2 (Tam giác đồng dạng trực tiếp).** Xét $\triangle AEH$ và $\triangle BDC$: ta có $\widehat{AHE} = 90^\circ - \widehat{HAC} = \widehat{BCD}$ và
$$\frac{HE}{HA} = \frac{HD}{2HA} = \frac{HA\cdot HC}{2HA\cdot AC} = \frac{HC}{2AC} = \frac{HC\cdot DC}{2HC^2} = \frac{DC}{2HC} = \frac{CD}{CB}.$$
Suy ra $\triangle AEH \sim \triangle BDC \Rightarrow \widehat{HAE} = \widehat{CBD}$. Vì $AH \perp BC$ nên $AE \perp BD$.

**Cách 3 (Đối xứng qua $A$).** Gọi $T$ là điểm đối xứng của $D$ qua $A$. Từ $AD = \dfrac{AH^2}{AC}$ suy ra $AD\cdot BH = AH\cdot HD \Leftrightarrow \dfrac{TA}{AH} = \dfrac{HD}{BH}$. Kết hợp $\widehat{TAH} = 180^\circ - \widehat{HAC} = \widehat{BHD}$ suy ra $\triangle TAH \sim \triangle DHB \Rightarrow \widehat{THA} = \widehat{DBH}$. Vì $AH \perp BH$ nên $TH \perp BD$; lại có $AE \parallel TH$ (đường trung bình $\triangle DTH$) nên $AE \perp BD$.

**Cách 4 (Đối xứng qua $D$).** Gọi $J$ là điểm đối xứng của $C$ qua $D$. Hai tam giác $DAE$ và $JBD$ lần lượt vuông tại $D, J$ và có:
$$\frac{JD}{JB} = \frac{DC}{2DH} = \frac{DC}{4DE}, \qquad \frac{DE}{DA} = \frac{DE\cdot DC}{HD^2} = \frac{DE\cdot DC}{4DE^2} = \frac{DC}{4DE}.$$
Suy ra $\triangle DAE \sim \triangle JBD \Rightarrow \widehat{EAD} = \widehat{DBJ}$. Vì $BJ \perp AD$ nên $BD \perp AE$.

**Cách 5 (Đối xứng qua $H$).** Gọi $D'$ là điểm đối xứng của $D$ qua $H$, khi đó $BD'CD$ là hình bình hành nên $\triangle BD'D$ vuông tại $D'$. Ta có $\dfrac{D'B}{D'D} = \dfrac{DC}{2DH}$ và từ $\triangle DHC \sim \triangle DAH$ có $\dfrac{DC}{DH} = \dfrac{DH}{DA} = \dfrac{2DE}{DA}$, suy ra $\dfrac{D'B}{D'D} = \dfrac{DE}{DA}$. Do đó $\triangle BD'D \sim \triangle EDA$; vì $D'D \perp DA$ nên $BD \perp AE$.

**Cách 6 (Tứ giác nội tiếp).** Gọi $F$ là trung điểm $BH$. Ta có $\triangle AHB \sim \triangle ADH$ nên với các trung tuyến tương ứng $AF, AE$, suy ra $\triangle ABF \sim \triangle AHE \Rightarrow \widehat{AFH} = 180^\circ - \widehat{AFB} = 180^\circ - \widehat{AEH} = \widehat{AED}$. Vậy tứ giác $AFHE$ nội tiếp, kéo theo $\widehat{AEF} = \widehat{AHF} = 90^\circ \Rightarrow AE \perp EF$. Vì $EF \parallel BD$ (đường trung bình $\triangle HBD$) nên $AE \perp BD$.

**Cách 7 (Tích vô hướng vectơ).** Ta có:
$$\overrightarrow{BD}\cdot\overrightarrow{AE} = (\overrightarrow{BH} + \overrightarrow{HD})\cdot\frac{\overrightarrow{AH} + \overrightarrow{AD}}{2} = \frac{1}{2}\left(\overrightarrow{BH}\cdot\overrightarrow{AD} + \overrightarrow{HD}\cdot\overrightarrow{AH}\right) = \frac{\cos C}{2}(BH\cdot AD - HD\cdot AH).$$
Vì $\triangle HBA \sim \triangle DHA$ nên $\dfrac{HB}{HA} = \dfrac{DH}{DA} \Leftrightarrow BH\cdot AD = HD\cdot AH$. Do đó $\overrightarrow{BD}\cdot\overrightarrow{AE} = 0 \Rightarrow BD \perp AE$.

**Cách 8 (Phân tích theo cơ sở trực giao).** Chọn cơ sở $\overrightarrow{HA}, \overrightarrow{HC}$ và đặt $m = AH^2,\ n = HC^2$. Vì $\dfrac{DA}{DC} = \dfrac{m}{n}$ nên $\overrightarrow{HD} = \dfrac{n\overrightarrow{HA} + m\overrightarrow{HC}}{n + m}$, suy ra:
$$\overrightarrow{BD} = \frac{n\overrightarrow{HA} + (2m + n)\overrightarrow{HC}}{n + m}, \qquad \overrightarrow{AE} = \frac{(-2m - n)\overrightarrow{HA} + m\overrightarrow{HC}}{2(n + m)}.$$
Nhân vô hướng (do $\overrightarrow{HA}\cdot\overrightarrow{HC} = 0$):
$$\overrightarrow{BD}\cdot\overrightarrow{AE} = \frac{2m + n}{2(n + m)^2}\left(-n\cdot HA^2 + m\cdot HC^2\right) = \frac{2m + n}{2(n + m)^2}(-nm + mn) = 0 \Rightarrow AE \perp BD.$$

**Cách 9 (Định lí Menelaus & lượng giác).** Gọi $K$ là hình chiếu của $D$ trên $BC$ và $I = AE \cap BC$. Áp dụng định lí Menelaus cho $\triangle HDC$ với cát tuyến $A, E, I$:
$$\frac{IH}{IC}\cdot\frac{AC}{AD}\cdot\frac{ED}{EH} = 1 \Rightarrow \frac{IH}{IC} = \frac{AD}{AC} = \frac{AH^2}{AC^2} \Rightarrow \tan\widehat{IAH} = \frac{IH}{AH} = \frac{AH\cdot HC}{AC^2 + AH^2}.$$
Mặt khác $DK = \dfrac{HC^2\cdot HA}{AC^2}$ và $BK = BH + HK = \dfrac{AC^2 + AH^2}{AC^2}\cdot HC \Rightarrow \tan\widehat{DBK} = \dfrac{DK}{BK} = \dfrac{HC\cdot HA}{AC^2 + AH^2}$. Vậy $\widehat{IAH} = \widehat{DBK} \Rightarrow AI \perp BD$.

**Cách 10 (Tọa độ $Oxy$).** Chọn hệ trục sao cho $H(0; 0),\ B(-1; 0),\ C(1; 0),\ A(0; h)$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/569/figures/fig-12-bai89-oxy.svg' | relative_url }}" alt="Hệ trục tọa độ Oxy cho Cách 10 của Bài toán 89">
  <figcaption>Thiết lập hệ tọa độ $Oxy$ trong Cách 10.</figcaption>
</figure>

Khi đó $D\!\left(\dfrac{h^2}{h^2 + 1}; \dfrac{h}{h^2 + 1}\right)$ và $E\!\left(\dfrac{h^2}{2(h^2 + 1)}; \dfrac{h}{2(h^2 + 1)}\right)$, suy ra:
$$\overrightarrow{BD} = \left(\frac{2h^2 + 1}{h^2 + 1}; \frac{h}{h^2 + 1}\right), \qquad \overrightarrow{AE} = \left(\frac{h^2}{2(h^2 + 1)}; \frac{-h(2h^2 + 1)}{2(h^2 + 1)}\right).$$
Tích vô hướng $\overrightarrow{BD}\cdot\overrightarrow{AE} = 0 \Rightarrow BD \perp AE$.

**Cách 11 (Biến thể đối xứng qua $A$).** Tương tự Cách 3, lấy $T$ đối xứng $D$ qua $A$, chứng minh $\triangle TAH \sim \triangle DHB$ để suy ra $TH \perp BD$ và dùng $AE \parallel TH$.

**Cách 12 (Định lí côsin).** Chuẩn hóa $BC = 2,\ AH = h$. Tính được $AC = \sqrt{h^2 + 1},\ HD = \dfrac{h}{\sqrt{h^2 + 1}},\ CD = \dfrac{1}{\sqrt{h^2 + 1}},\ AD = \dfrac{h^2}{\sqrt{h^2 + 1}}$, trung tuyến $AE = \dfrac{h}{2}\sqrt{\dfrac{4h^2 + 1}{h^2 + 1}}$ và $BD = \sqrt{\dfrac{4h^2 + 1}{h^2 + 1}}$. Áp dụng định lí côsin trong $\triangle AHE$ và $\triangle BCD$:
$$\cos\widehat{HAE} = \frac{2h^2 + 1}{\sqrt{h^2 + 1}\cdot\sqrt{4h^2 + 1}} = \cos\widehat{DBC} \Rightarrow \widehat{HAE} = \widehat{DBC} \Rightarrow AE \perp BD.$$

*Nhận xét (Lê Mai):* Hoan nghênh các bạn Đặng Đình Minh Trí (Hải Phòng), Nguyễn Hùng Cường (Bình Định), Huỳnh Phúc Vĩnh Nguyên và Nguyễn Thanh Anh Thư (Đồng Tháp) đã gửi các lời giải tương tự Cách 1 và Cách 10.

## Đề bài toán 91

*— Trần Văn Hạnh (GV Đại học Phạm Văn Đồng, Quảng Ngãi)*

**BÀI TOÁN 91.** *Cho các số thực $x, y$ thỏa mãn $x + y \neq 0$. Chứng minh bất đẳng thức:*
$$x^2 + y^2 + \left(\frac{xy + 1}{x + y}\right)^2 \ge 2.$$

*(Mời bạn đọc gửi lời giải về Tòa soạn trước ngày 31/12/2024.)*
