---
layout: thtt_article
title: "Thay đổi điều kiện thứ yếu trong bài toán hình học"
slug: "02-thay-doi-dieu-kien-thu-yeu-trong-bai-toan-hinh-hoc"
section: "Dành cho Trung học cơ sở"
author: "Nguyễn Đức Tấn (GV TP. Hồ Chí Minh)"
issue: 306
month: "12"
year: 2002
magazine_pages: "1–2"
pages: "1–2"
lang: vi
permalink: /thtt/306/02-thay-doi-dieu-kien-thu-yeu-trong-bai-toan-hinh-hoc/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/306/photos/banner-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho các bạn Trung học cơ sở">
</figure>

Khi nghiên cứu kĩ chứng minh các bài toán hình học, ta thấy một số điều kiện là thiết yếu, còn một số điều kiện khác đóng vai trò thứ yếu, không ảnh hưởng lớn đến phương pháp giải. Thay đổi những điều kiện thứ yếu này giúp ta hiểu bản chất mối liên hệ giữa giả thiết và kết luận, đồng thời dẫn đến các bài toán tổng quát hơn.

## Bài toán 1 và mở rộng sang hình chữ nhật

**Bài toán 1.** *Cho hình vuông $ABCD$. Lấy điểm $M$ trên cạnh $BC$. Đường thẳng $AM$ cắt $CD$ tại $P$. Đường thẳng $EF$ vuông góc với $AM$ ($E \in AB, F \in CD$). Phân giác góc $DAM$ cắt $CD$ tại $K$. Chứng minh rằng:*
*a) $EF = BM + DK$;*
*b) $\dfrac{1}{AB^2} = \dfrac{1}{AM^2} + \dfrac{1}{AP^2}$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/306/figures/fig-01-hinh-vuong-abcd.svg' | relative_url }}" alt="Hình 1 — Hình vuông ABCD và các đoạn AM, AN, EF, AK">
  <figcaption>Hình 1</figcaption>
</figure>

**Lời giải** *(Hình 1)*.
a) Kẻ $AN \perp AM$ cắt $CD$ tại $N$, khi đó $ANFE$ là hình bình hành nên $EF = AN \;(1)$.

Vì $\widehat{DAN} = \widehat{BAM}$, $AD = AB$, $\widehat{ADN} = \widehat{ABM} = 90^\circ$ nên $\triangle ADN = \triangle ABM \Rightarrow BM = ND$ và $AN = AM \;(2)$.

Mặt khác $\widehat{NAK} = \widehat{KAD} + \widehat{DAN} = \widehat{KAM} + \widehat{BAM} = \widehat{KAB} = \widehat{AKN}$, nên $NA = NK \;(3)$. Kết hợp $(1), (2), (3)$ suy ra $EF = AN = NK = ND + DK = BM + DK$.

b) Trong tam giác vuông $NAP$ (vuông tại $A$) có đường cao $AD$, ta có:
$$\frac{1}{AD^2} = \frac{1}{AN^2} + \frac{1}{AP^2}.$$
Kết hợp với $(2)$ và $AD = AB$ suy ra $\dfrac{1}{AB^2} = \dfrac{1}{AM^2} + \dfrac{1}{AP^2}$.

**Nhận xét mở rộng** *(Hình 2)*. Nếu thay hình vuông $ABCD$ bằng **hình chữ nhật** $ABCD$ với $\dfrac{AD}{AB} = t > 0$, thì $\triangle ADN \sim \triangle ABM \Rightarrow \dfrac{AN}{AM} = \dfrac{DN}{BM} = \dfrac{AD}{AB} = t$. Khi đó:
- a) $EF = AN = NK = ND + DK = t \cdot BM + DK$;
- b) $\dfrac{1}{AD^2} = \dfrac{1}{AN^2} + \dfrac{1}{AP^2} \implies \dfrac{1}{AB^2} = \dfrac{1}{AM^2} + \dfrac{t^2}{AP^2}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/306/figures/fig-02-hinh-chu-nhat-abcd.svg' | relative_url }}" alt="Hình 2 — Mở rộng Bài toán 1 sang hình chữ nhật ABCD">
  <figcaption>Hình 2</figcaption>
</figure>

Ta thu được **Bài toán 1'** tổng quát hơn: *Cho hình chữ nhật $ABCD$ với $AD = t \cdot AB \;(t > 0)$, $M \in BC$, $P = AM \cap CD$, $EF \perp AM$ ($E \in AB, F \in CD$), phân giác $\widehat{DAM}$ cắt $CD$ tại $K$. Chứng minh $EF = t \cdot BM + DK$ và $\dfrac{1}{AB^2} = \dfrac{1}{AM^2} + \dfrac{t^2}{AP^2}$.*

## Bài toán 2 và mở rộng góc $\alpha$

**Bài toán 2.** *Cho góc $\widehat{xPy} = 120^\circ$ và điểm $A \in Px$. Dựng tam giác đều $ABC$ sao cho $B \in Py$ và $C$ thuộc tia phân giác góc $xPy$. Gọi $Q = AB \cap PC$. Chứng minh:*
$$\frac{1}{PQ} = \frac{1}{PA} + \frac{1}{PB}.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/306/figures/fig-03-goc-xpy-120.svg' | relative_url }}" alt="Hình 3 — Góc xPy = 120 độ và tam giác đều ABC">
  <figcaption>Hình 3</figcaption>
</figure>

**Lời giải** *(Hình 3)*. Lấy $D$ trên tia đối của tia $Py$ sao cho $PD = PA$. Vì $\widehat{APD} = \widehat{P_1} = 60^\circ$ nên $\triangle APD$ đều $\Rightarrow PD = PA = AD \;(4)$. Do $\widehat{P_1} = \widehat{P_2} = \widehat{P_3} = 60^\circ$ nên $PQ \parallel DA$. Theo định lí Ta-lét trong $\triangle ABD$:
$$\frac{PB}{PQ} = \frac{DB}{DA} = \frac{PB + PD}{DA} \implies \frac{1}{PQ} = \frac{1}{DA} + \frac{PD}{DA \cdot PB} \qquad (5).$$
Từ $(4)$ và $(5)$ suy ra $\dfrac{1}{PQ} = \dfrac{1}{PA} + \dfrac{1}{PB} \qquad (6)$.

**Mở rộng với góc $\widehat{xPy} = \alpha \;(0^\circ < \alpha < 180^\circ)$:**
- *a) Hệ thức độ dài:* Giả sử $C$ nằm trong góc $xPy$. Kẻ $AD \parallel PC$ cắt $PB$ tại $D$. Gọi $AH, DK$ là các đường cao của $\triangle APD$. Ta có:
  $$PA\sin P_1 = AH = DA\sin P_3 = DA\sin(\alpha - P_2) \qquad (7),$$
  $$PD\sin P_1 = DK = DA\sin\widehat{PAD} = DA\sin P_2 \qquad (8).$$
  Thay $(7), (8)$ vào $(5)$ được:
  $$\frac{1}{PQ} = \frac{\sin(\alpha - P_2)}{PA\sin P_1} + \frac{\sin P_2}{PB\sin P_1} \qquad (9).$$
  Khi $\alpha = 90^\circ$, hệ thức $(9)$ trở thành $\dfrac{1}{PQ} = \dfrac{\cos P_2}{PA} + \dfrac{\sin P_2}{PB}$.

- *b) Quỹ tích điểm $C$* *(Hình 4)*: Dựng các tam giác đều $ABC, ABC', PAE, PAE'$ ($E, E'$ cố định). Vì $AC = AB = AC'$, $\widehat{EAC} = \widehat{PAB} = \widehat{E'AC'}$ và $AE = AP = AE'$ nên $\triangle AEC = \triangle APB = \triangle AE'C'$, suy ra $\widehat{AEC} = \widehat{APB} = \widehat{AE'C'} = \alpha$. Do đó khi $B$ chạy trên tia $Py$ thì $C$ chạy trên tia $Et$ và $C'$ chạy trên tia $E't'$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/306/figures/fig-04-quy-tich-diem-c.svg' | relative_url }}" alt="Hình 4 — Quỹ tích điểm C và C' trên hai tia Et và E't'">
  <figcaption>Hình 4</figcaption>
</figure>

Từ đó ta có **Bài toán 2'**: *Cho góc $\widehat{xPy} = \alpha \;(0^\circ < \alpha < 180^\circ)$ và điểm $A \in Px$. Dựng tam giác đều $ABC$ với $B \in Py$, gọi $Q = AB \cap PC$.*
*a) Với $C$ nằm trong góc $xPy$, chứng minh $\dfrac{\sin\widehat{APB}}{PQ} = \dfrac{\sin\widehat{BPC}}{PA} + \dfrac{\sin\widehat{APC}}{PB}$.*
*b) Tìm quỹ tích điểm $C$ khi $B$ di động trên tia $Py$.*
