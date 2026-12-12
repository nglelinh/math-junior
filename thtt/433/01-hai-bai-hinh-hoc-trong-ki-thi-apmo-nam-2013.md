---
layout: thtt_article
title: "Hai bài hình học trong kì thi APMO năm 2013"
slug: "01-hai-bai-hinh-hoc-trong-ki-thi-apmo-nam-2013"
section: "Dành cho Trung học cơ sở"
author: "Nguyễn Bá Đang (Hà Nội)"
issue: 433
month: "7"
year: 2013
magazine_pages: "1–2"
pages: "1–2"
lang: vi
permalink: /thtt/433/01-hai-bai-hinh-hoc-trong-ki-thi-apmo-nam-2013/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/433/photos/header-thcs.webp' | relative_url }}" alt="Dành cho Trung học cơ sở — Hai bài hình học trong kì thi APMO năm 2013">
</figure>

Kì thi Olympic Toán học châu Á – Thái Bình Dương (Asian Pacific Mathematical Olympiad, viết tắt là APMO) được tổ chức lần đầu năm 1989 với bốn nước tham gia là Australia, Hong Kong, Canada, Singapore. Hàng năm, kì thi APMO được tổ chức vào buổi chiều ngày Thứ Hai tuần thứ hai của tháng 3 cho các nước Bắc Mỹ và Nam Mỹ, vào buổi sáng ngày Thứ Ba tuần thứ hai của tháng 3 cho các nước Tây Thái Bình Dương và Châu Á.

Đề thi viết gồm 5 câu, mỗi câu tối đa 7 điểm, thời gian làm bài trong 4 giờ. Thí sinh dự thi không là sinh viên của trường đại học, phải ít hơn 20 tuổi tính đến ngày 1 tháng 7 vào năm cuộc thi được tổ chức. Các nước dự thi APMO, tự tổ chức coi thi và chấm thi sau đó gửi không quá 10 bài thi của thí sinh cho Ban tổ chức để xếp giải. Tổng số Huy chương Vàng, Bạc, và Đồng trong một kì thi APMO không vượt quá $\left[\dfrac{n+1}{2}\right]$, trong đó $n$ là số thí sinh tham dự APMO.

Việt Nam lần đầu tham dự APMO năm 1996, đã giành được 6 Huy chương Vàng (Hoa Kỳ tham gia năm 1998), tính điểm bình quân nhiều năm Việt Nam đứng ở tốp đầu. Từ năm 2002 cho đến nay Việt Nam không tham gia cuộc thi này nữa. Hiện nay đã có trên 30 nước (chính thức lẫn quan sát viên) tham gia kì thi APMO. Đề thi APMO năm 2013 có hai bài hình, chỉ với kiến thức của THCS là có thể giải được, ngoài ra còn có nhiều lời giải khác. Xin giới thiệu cùng bạn đọc tham khảo.

**Bài toán 1.** *(Bài 1 APMO)* *Cho tam giác nhọn $ABC$ nội tiếp đường tròn tâm $O$ với các đường cao $AD, BE, CF$. Chứng minh rằng các đường thẳng $OA, OF, OB, OD, OC, OE$ chia tam giác $ABC$ thành ba cặp tam giác có diện tích bằng nhau.*

**Lời giải.** (h. 1)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/433/figures/fig-01-hinh-1.svg' | relative_url }}" alt="Hình 1 — Bài toán 1 APMO 2013">
  <figcaption>Hình 1</figcaption>
</figure>

Gọi $M, N$ lần lượt là trung điểm cạnh $BC$ và cạnh $CA$.

Khi đó $OM \perp BC$, $ON \perp CA$

$$\Rightarrow \widehat{MOB} = \frac{1}{2}\widehat{BOC} = \widehat{BAC}; \quad \widehat{NOA} = \widehat{CBA}.$$

Theo giả thiết $BE \perp CA$ nên $\triangle MOB \sim \triangle EAB$ (g.g), suy ra

$$\frac{OM}{AE} = \frac{OB}{AB} = \frac{OA}{AB}. \tag{1}$$

Tương tự có $\triangle NAO \sim \triangle DAB$, suy ra

$$\frac{ON}{BD} = \frac{OA}{AB}. \tag{2}$$

Từ (1) và (2) có $\dfrac{OM}{AE} = \dfrac{ON}{BD} \Rightarrow OM \cdot BD = ON \cdot AE$.

Do đó $S_{OBD} = S_{OAE}$.

Chứng minh tương tự ta có $S_{OCD} = S_{OAF}$ và $S_{OCE} = S_{OBF}$. Suy ra điều cần chứng minh. $\blacksquare$

**Bài toán 2.** *(Bài 5 APMO)* *Cho tứ giác $ABCD$ nội tiếp một đường tròn $(\omega)$. Điểm $M$ nằm trên tia đối của tia $BD$ sao cho $MA, MC$ là hai tiếp tuyến của đường tròn $(\omega)$. Tiếp tuyến tại $B$ của đường tròn $(\omega)$ cắt $MC$ tại $N$ và cắt $CD$ tại $P$, $ND$ cắt đường tròn $(\omega)$ tại $E$. Chứng minh rằng ba điểm $A, E, P$ thẳng hàng.*

**Lời giải.** (h. 2)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/433/figures/fig-01-hinh-2.svg' | relative_url }}" alt="Hình 2 — Bài toán 2 APMO 2013">
  <figcaption>Hình 2</figcaption>
</figure>

Do $MC$ là tiếp tuyến của đường tròn $(\omega)$ nên $\widehat{NCB} = \widehat{BDC} \Rightarrow \triangle MCB \sim \triangle MDC$ (g.g). Suy ra $\dfrac{MC}{MD} = \dfrac{BC}{CD}$.

Do $MA$ là tiếp tuyến của đường tròn $(\omega)$ nên tương tự có $\triangle MAB \sim \triangle MDA$ (g.g). Suy ra $\dfrac{MA}{MD} = \dfrac{AB}{DA}$. Do $MA = MC$ suy ra

$$\frac{BC}{CD} = \frac{AB}{DA} \Leftrightarrow BC \cdot DA = AB \cdot CD.$$

Áp dụng định lí Ptolemy với tứ giác $ABCD$ nội tiếp ta có $AB \cdot CD + BC \cdot DA = AC \cdot DB$

$$\Rightarrow BC \cdot DA = \frac{1}{2} AC \cdot DB \Rightarrow \frac{AC}{DA} = \frac{2BC}{DB}. \tag{1}$$

Do $NB, NC$ là tiếp tuyến của đường tròn $(\omega)$ nên $\triangle NBE \sim \triangle NDB$ và $\triangle NCE \sim \triangle NDC$ (g.g) suy ra $\dfrac{NB}{ND} = \dfrac{BE}{DB}$, $\dfrac{NC}{ND} = \dfrac{CE}{DC}$. Kết hợp với $NB = NC$ suy ra $\dfrac{BE}{DB} = \dfrac{CE}{DC} \Rightarrow BE \cdot DC = CE \cdot DB$.

Lại áp dụng định lí Ptolemy với tứ giác nội tiếp $BECD$ ta được $BE \cdot DC = CE \cdot DB = \dfrac{1}{2} BC \cdot DE$

$$\Rightarrow \frac{BC}{DB} = \frac{2CE}{DE}. \tag{2}$$

Vì $PB$ là tiếp tuyến của đường tròn $(\omega)$ nên $\triangle PCB \sim \triangle PBD$ (g.g)

$$\Rightarrow \frac{PC}{PB} = \frac{PB}{PD} = \frac{CB}{DB} \Rightarrow PC \cdot PD = PB^2.$$

Mặt khác $\dfrac{PC}{PD} = \dfrac{PC \cdot PD}{PD^2} = \left(\dfrac{PB}{PD}\right)^2 = \left(\dfrac{CB}{DB}\right)^2$, kết hợp với (2) ta có

$$\frac{PC}{PD} = \left(\frac{CB}{DB}\right)^2 = \left(\frac{2CE}{DE}\right)^2. \tag{3}$$

Giả sử $AE$ cắt đường thẳng $CD$ tại $Q$ thì

$$\triangle QEC \sim \triangle QDA \text{ (g.g)} \Rightarrow \frac{QC}{QA} = \frac{EC}{DA},$$

$$\triangle QDE \sim \triangle QAC \text{ (g.g)} \Rightarrow \frac{QD}{QA} = \frac{DE}{AC}.$$

Từ đó $\dfrac{QC}{QA} : \dfrac{QD}{QA} = \dfrac{EC}{DA} : \dfrac{DE}{AC}$.

Kết hợp với (1), (2) ta được

$$\frac{QC}{QD} = \frac{EC \cdot AC}{DE \cdot DA} = \frac{EC}{DE} \cdot \frac{4EC}{DE} = \left(\frac{2CE}{DE}\right)^2. \tag{4}$$

Từ (3) và (4) suy ra $\dfrac{PC}{PD} = \dfrac{QC}{QD} \Rightarrow P \equiv Q$.

Do đó ba điểm $A, E, P$ thẳng hàng. $\blacksquare$

## Bài tập

1. Cho tam giác $ABC$ ($AC > AB$) có $BD, CE$ là hai đường cao cắt nhau tại $H$ và $M$ là trung điểm cạnh $BC$. Đường thẳng $DE$ cắt $BC$ tại $P$. Chứng minh rằng $PH$ vuông góc với $AM$.
2. Cho tam giác nhọn $ABC$ nội tiếp đường tròn $(O)$, và điểm $D$ thuộc cung $BC$ không chứa điểm $A$. Đường thẳng $\Delta$ thay đổi luôn đi qua trực tâm $H$ của tam giác $ABC$ cắt các đường tròn ngoại tiếp tam giác $ABH, ACH$ lần lượt tại $M$ và $N$ ($M \ne H, N \ne H$). Xác định vị trí của đường thẳng $\Delta$ để diện tích tam giác $AMN$ lớn nhất *(VMO 2013)*.
3. Cho tam giác $ABC$ có $AC = 2AB$. Tiếp tuyến tại $A$ và $C$ của đường tròn ngoại tiếp tam giác $ABC$ cắt nhau tại $D$, $BD$ cắt đường tròn ngoại tiếp tam giác $ABC$ tại $E$. Chứng minh rằng tam giác $BCE$ cân.
