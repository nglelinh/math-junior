---
layout: thtt_article
title: "Sử dụng một tính chất của tam giác cân để giải toán"
slug: "02-su-dung-mot-tinh-chat-cua-tam-giac-can-de-giai-toan"
section: "Dành cho Trung học cơ sở"
author: "Phạm Văn Binh (GV THCS Vũ Hữu, Bình Giang, Hải Dương)"
issue: 432
month: "06"
year: 2013
magazine_pages: "1–2, tiếp tr. 26"
pages: "1–2, 26"
lang: vi
permalink: /thtt/432/02-su-dung-mot-tinh-chat-cua-tam-giac-can-de-giai-toan/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/432/photos/header-thcs.webp' | relative_url }}" alt="Dành cho Trung học cơ sở">
</figure>

**Tính chất.** *Trong tam giác $ABC$ cân tại $A$ ($AB = AC$), ta có*

$$\widehat{ABC} = \widehat{ACB} = \frac{180^\circ - \widehat{BAC}}{2}.$$

Vận dụng linh hoạt hệ thức đơn giản này giúp nhiều bài toán hình học trở nên ngắn gọn và đôi khi không cần dựng thêm đường phụ.

**Bài toán 1 (Lớp 7).** *Cho tam giác nhọn $ABC$ có $O$ là giao điểm ba đường trung trực. Kẻ đường cao $AH$ ($H \in BC$). Chứng minh rằng $\widehat{BAH} = \widehat{OAC}$.*

**Lời giải.** *(Hình 1)* Do $O$ là tâm ngoại tiếp $\triangle ABC$ nên $OA = OB = OC$, các tam giác $OBC, OAB, OAC$ đều cân tại $O$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/432/figures/fig-02-hinh-1.svg' | relative_url }}" alt="Hình 1 — Bài toán 1">
  <figcaption>Hình 1</figcaption>
</figure>

Vì $\triangle ABC$ nhọn nên $O$ nằm trong tam giác, suy ra

$$\widehat{BAH} = 90^\circ - \widehat{ABC} = 90^\circ - (\widehat{OBC} + \widehat{OBA}) = 90^\circ - \left(\frac{180^\circ - \widehat{BOC}}{2} + \frac{180^\circ - \widehat{AOB}}{2}\right) = 90^\circ - \frac{\widehat{AOC}}{2} = \frac{180^\circ - \widehat{AOC}}{2} = \widehat{OAC}. \quad \blacksquare$$

**Bài toán 2 (Lớp 7).** *Cho tam giác nhọn $ABC$ có các đường cao $BE, CF$. Chứng minh rằng $\widehat{BEF} = \widehat{BCF}$.*

**Lời giải.** *(Hình 2)* Trên $BC$ lấy điểm $M$ sao cho $\widehat{MFB} = \widehat{MBF}$. Do $\widehat{MFB} + \widehat{MFC} = 90^\circ = \widehat{MBF} + \widehat{MCF}$ nên $\widehat{MFC} = \widehat{MCF}$, suy ra $MC = MF = MB$. Tương tự $ME = MB = MC$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/432/figures/fig-02-hinh-2.svg' | relative_url }}" alt="Hình 2 — Bài toán 2">
  <figcaption>Hình 2</figcaption>
</figure>

Các tam giác $MBF, MEF, MCE$ đều cân tại $M$, nên

$$\widehat{CBF} + \widehat{CEF} = \widehat{MBF} + \widehat{MEC} + \widehat{MEF} = \frac{180^\circ - \widehat{BMF}}{2} + \frac{180^\circ - \widehat{CME}}{2} + \frac{180^\circ - \widehat{EMF}}{2} = 180^\circ.$$

Từ đó $\widehat{CBF} + \widehat{BEF} = 90^\circ$, mà $\widehat{CBF} + \widehat{BCF} = 90^\circ$ nên $\widehat{BEF} = \widehat{BCF}$. $\blacksquare$

**Bài toán 3 (Lớp 7).** *Cho tam giác nhọn $ABC$. Trên nửa mặt phẳng bờ $AC$ không chứa $B$, lấy $D$ sao cho $\widehat{ADB} = \widehat{ACB}$. Chứng minh rằng $\widehat{BAC} = \widehat{BDC}$.*

**Lời giải.** *(Hình 3)* Gọi $O$ là giao điểm ba đường trung trực của $\triangle ABC$ ($O$ nằm trong tam giác, $OA = OB = OC$). Ta có

$$\widehat{ACB} = \widehat{OCA} + \widehat{OCB} = \frac{180^\circ - \widehat{AOC}}{2} + \frac{180^\circ - \widehat{BOC}}{2} = \frac{\widehat{AOB}}{2} \implies \widehat{ADB} = \frac{\widehat{AOB}}{2}. \tag{1}$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/432/figures/fig-02-hinh-3.svg' | relative_url }}" alt="Hình 3 — Bài toán 3">
  <figcaption>Hình 3</figcaption>
</figure>

Trên tia $OD$ lấy điểm $H$ sao cho $OH = OA$. Khi đó

$$\widehat{AHB} = \widehat{AHO} - \widehat{BHO} = \frac{180^\circ - \widehat{AOH}}{2} - \frac{180^\circ - \widehat{BOH}}{2} = \frac{\widehat{AOB}}{2}. \tag{2}$$

Từ $(1)$ và $(2)$ suy ra $\widehat{ADB} = \widehat{AHB}$, do đó $H \equiv D$ và $OD = OA = OB = OC$. Tương tự ta có $\widehat{BAC} = \dfrac{\widehat{BOC}}{2} = \widehat{BDC}$. $\blacksquare$

**Bài toán 4 (Lớp 9).** *Cho tam giác nhọn $ABC$ nội tiếp $(O)$. Phân giác góc $BAC$ cắt $BC$ tại $D$ và cắt $(O)$ tại $E$ ($E \ne A$). Chứng minh $BE$ là tiếp tuyến của đường tròn ngoại tiếp $\triangle ADB$.*

**Lời giải.** *(Hình 4)* Gọi $K$ là tâm ngoại tiếp $\triangle ADB$. Trong $\triangle KBD$ cân tại $K$ có

$$\widehat{KBD} = \frac{180^\circ - \widehat{BKD}}{2} = \frac{180^\circ - 2\widehat{BAD}}{2} = 90^\circ - \widehat{BAD}.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/432/figures/fig-02-hinh-4.svg' | relative_url }}" alt="Hình 4 — Bài toán 4">
  <figcaption>Hình 4</figcaption>
</figure>

Lại có $\widehat{EAB} = \widehat{EAC} \implies \widehat{EBC} = \widehat{EAB} = \widehat{BAD}$, nên $\widehat{KBE} = \widehat{KBD} + \widehat{EBC} = 90^\circ$, tức $BE \perp KB$ (đpcm). $\blacksquare$

**Bài toán 5 (Lớp 9).** *Cho nửa đường tròn tâm $O$ đường kính $AB$ và hai tiếp tuyến $Ax, By$ cùng nửa mặt phẳng chứa nửa đường tròn. Lấy $C$ giữa $O$ và $A$, $M$ trên nửa đường tròn ($M \ne A, B$). Đường thẳng qua $M$ vuông góc $MC$ cắt $Ax$ tại $P$; đường thẳng qua $C$ vuông góc $CP$ cắt $By$ tại $Q$. Gọi $D = CP \cap MA$, $E = CQ \cap MB$. Chứng minh đường tròn ngoại tiếp $\triangle MDP$ và $\triangle MEQ$ tiếp xúc nhau.*

**Lời giải.** *(Hình 5)* Gọi $I, K$ lần lượt là tâm ngoại tiếp $\triangle MDP$ và $\triangle MEQ$. Ta có $\widehat{KME} = 90^\circ - \widehat{MQE}$ và $\widehat{IMD} = 90^\circ - \widehat{MPD}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/432/figures/fig-02-hinh-5.svg' | relative_url }}" alt="Hình 5 — Bài toán 5">
  <figcaption>Hình 5</figcaption>
</figure>

Tứ giác $MPAC$ nội tiếp nên $\widehat{MCD} = \widehat{MAP} = \widehat{MBC} \implies \widehat{MCQ} = \widehat{MBQ}$, suy ra tứ giác $MCBQ$ nội tiếp và $\widehat{MQE} = \widehat{MBC}$. Do đó

$$\widehat{IMD} + \widehat{DME} + \widehat{KME} = (90^\circ - \widehat{MPD}) + 90^\circ + (90^\circ - \widehat{MQE}) = 270^\circ - (\widehat{MAC} + \widehat{MBC}) = 180^\circ.$$

Suy ra $I, M, K$ thẳng hàng, tức hai đường tròn $(I)$ và $(K)$ tiếp xúc nhau tại $M$. $\blacksquare$

### Bài tập

1. *(Lớp 7)* Cho $\triangle ABC$ cân tại $A$. Các tia phân giác của $\widehat{ABC}$ và $\widehat{ACB}$ cắt $AC, AB$ tại $F, E$. Chứng minh $EF \parallel BC$.
2. *(Lớp 7)* Cho $\triangle ABC$. Trên nửa mặt phẳng bờ $BC$ không chứa $A$ lấy $D$ sao cho $\widehat{BDC} + \widehat{BAC} = 180^\circ$ *(bản in ghi $\widehat{BFC}$ do lỗi in)*. Chứng minh $\widehat{BCA} = \widehat{BDA}$.
3. *(Lớp 7)* Cho góc nhọn $xOy$. Vẽ tia $Oz$ trong góc $xOy$ sao cho $\widehat{xOz} = \dfrac{\widehat{yOz}}{2}$. Qua $A \in Ox$ kẻ $AH \perp Ox$ cắt $Oz$ tại $B$. Trên tia $Bz$ lấy $D$ sao cho $BD = BA$. Chứng minh $\triangle AOD$ cân.
4. *(Lớp 7)* Cho tam giác đều $ABC$. Trên cạnh $AB, BC$ lấy $E, F$ sao cho $AE = \dfrac{1}{2}EB$, $BF = \dfrac{1}{2}FC$. Gọi $I = AF \cap CE$, $H = BI \cap EF$. Chứng minh $CH \perp AB$.
5. *(Lớp 9)* Cho hình thang $ABCD$ ($AB \parallel CD$) có hai đường chéo cắt nhau tại $O$. Chứng minh hai đường tròn ngoại tiếp $\triangle OAB$ và $\triangle OCD$ tiếp xúc nhau.
