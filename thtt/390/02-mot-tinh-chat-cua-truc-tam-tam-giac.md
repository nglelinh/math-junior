---
layout: thtt_article
title: "Một tính chất của trực tâm tam giác"
slug: "02-mot-tinh-chat-cua-truc-tam-tam-giac"
section: "Dành cho Trung học cơ sở"
author: "Thái Nhật Phượng (GV THCS Nguyễn Văn Trỗi, Cam Nghĩa, Cam Ranh, Khánh Hòa)"
issue: 390
month: "12"
year: 2009
magazine_pages: "2–3"
pages: "2–3"
lang: vi
permalink: /thtt/390/02-mot-tinh-chat-cua-truc-tam-tam-giac/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/390/photos/banner-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho Trung học cơ sở">
</figure>

Trong bài viết này ta sẽ sử dụng một tính chất khá thú vị của trực tâm tam giác để giải một số bài toán. Tính chất thú vị đó như sau:

### Bài toán 1

*Trực tâm của một tam giác luôn nằm trên đường thẳng nối hai tiếp điểm của hai tiếp tuyến kẻ từ một đỉnh đến đường tròn đường kính là cạnh nối hai đỉnh còn lại của tam giác đó.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/390/figures/fig-02-orthocenter-h1.svg' | relative_url }}" alt="Hình 1 — Bài toán 1">
  <figcaption>Hình 1 — Trực tâm $H$ của $\triangle ABC$ thuộc đường thẳng nối hai tiếp điểm $MN$.</figcaption>
</figure>

**Lời giải** *(h. 1).* Giả sử $\triangle ABC$ có ba đường cao $AF, BD, CE$ cắt nhau tại $H$. $AM$ và $AN$ là hai tiếp tuyến ($M, N$ là tiếp điểm) của đường tròn $(O)$ đường kính $BC$. Ta có $M, A, N, F, O$ cùng thuộc đường tròn đường kính $OA$ nên

$$\widehat{ANM} = \widehat{AFN}. \qquad (1)$$

Mặt khác, vì $\triangle ADH \sim \triangle AFC$, $\triangle ADN \sim \triangle ANC \Rightarrow AH \cdot AF = AD \cdot AC = AN^2 \Rightarrow \dfrac{AH}{AN} = \dfrac{AN}{AF}$. Suy ra

$$\triangle ANH \sim \triangle AFN \text{ (c.g.c)} \Rightarrow \widehat{ANH} = \widehat{AFN}. \qquad (2)$$

Từ $(1), (2)$ suy ra $\widehat{ANM} = \widehat{ANH} \Rightarrow H \in MN$.

Nếu $\triangle ABC$ vuông tại $B$ hoặc $C$ thì $H \equiv M$ hoặc $H \equiv N$, ta có điều phải chứng minh. $\square$

Bây giờ ta sẽ sử dụng Bài toán 1 để giải một số bài toán khác.

### Bài toán 2

*Từ một điểm $A$ ở ngoài đường tròn $(O; R)$ kẻ hai tiếp tuyến $AM$ và $AN$ với đường tròn ($M$ và $N$ là hai tiếp điểm). Kẻ đường kính $BC$ không cắt dây cung $MN$. Gọi $H$ là trực tâm tam giác $ABC$.*

a) *Chứng minh rằng $AH < \sqrt{OA^2 - \dfrac{MN^2}{4}}$.*  
b) *Gọi $AF$ là đường cao của tam giác $ABC$. Chứng minh rằng $HA \cdot HF = R^2 - OH^2$.*  
c) *Xác định vị trí của $BC$ để $OH$ ngắn nhất.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/390/figures/fig-02-orthocenter-h2.svg' | relative_url }}" alt="Hình 2 — Bài toán 2">
  <figcaption>Hình 2 — Bài toán 2.</figcaption>
</figure>

**Lời giải** *(h. 2).*

a) Theo Bài toán 1 và do $BC$ không cắt $MN$ nên $H$ nằm giữa $M$ và $N$. Ta có $\widehat{AHN} > \widehat{AMN} = \widehat{ANM}$, suy ra

$$AH < AN = \sqrt{OA^2 - ON^2} = \sqrt{OA^2 - \frac{BC^2}{4}} < \sqrt{OA^2 - \frac{MN^2}{4}} \Rightarrow AH < \sqrt{OA^2 - \frac{MN^2}{4}}.$$

b) Vì các điểm $M, A, N, F, O$ cùng thuộc đường tròn đường kính $OA$ nên

$$HM \cdot HN = HA \cdot HF. \qquad (1)$$

Gọi $I$ là giao điểm của $OA$ và $MN$ thì có

$$HM \cdot HN = (IM + IH)(IM - IH) = IM^2 - IH^2 = OM^2 - OI^2 - (OH^2 - OI^2) = R^2 - OH^2. \qquad (2)$$

Từ $(1)$ và $(2)$ suy ra $HA \cdot HF = R^2 - OH^2$.

c) Ta có $OH \ge OI$. Do đó $OH$ ngắn nhất $\Leftrightarrow OH = OI \Leftrightarrow H \equiv I \Leftrightarrow A, H, O$ thẳng hàng $\Leftrightarrow BC \perp OA$. $\square$

### Bài toán 3

*Từ một điểm $A$ nằm ngoài đường tròn tâm $O$ đường kính $BC = 2R$ kẻ hai tiếp tuyến $AM$ và $AN$ với đường tròn ($M$ và $N$ là tiếp điểm). Xác định vị trí điểm $A$ để tâm đường tròn ngoại tiếp tam giác $ABC$ nằm trên đường thẳng $MN$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/390/figures/fig-02-orthocenter-h3.svg' | relative_url }}" alt="Hình 3 — Bài toán 3">
  <figcaption>Hình 3 — Đường thẳng Euler $O'GH$ trùng với $MN$.</figcaption>
</figure>

**Lời giải** *(h. 3).* Gọi $O', G, H$ lần lượt là tâm đường tròn ngoại tiếp, trọng tâm và trực tâm của tam giác $ABC$. Khi đó ba điểm $O', G, H$ thẳng hàng (đường thẳng Euler) và theo Bài toán 1 ta có $H \in MN$. Do đó $O' \in MN \Leftrightarrow G \in MN$.

Từ hệ thức lượng trong tam giác vuông $AOM$ ta có

$$OM^2 = OG \cdot OA = \frac{1}{3}OA^2 \Leftrightarrow OA = R\sqrt{3}.$$

Vậy $A$ thuộc đường tròn $(O, R\sqrt{3})$. $\square$

### Bài toán 4

*Từ một điểm $D$ ở ngoài đường tròn $(O)$ đường kính $BC$ kẻ hai tiếp tuyến $DE$ và $DF$ với đường tròn ($E, F$ là tiếp điểm). Trên đường thẳng $EF$ lấy điểm $A$ ở phía ngoài $(O)$. Kẻ tiếp tuyến $AN$ với đường tròn $(O)$ ($N$ là tiếp điểm). Chứng minh rằng $DN$ đi qua trực tâm $H$ của tam giác $ABC$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/390/figures/fig-02-orthocenter-h4.svg' | relative_url }}" alt="Hình 4 — Bài toán 4">
  <figcaption>Hình 4 — Đường thẳng $DN$ đi qua trực tâm $H$ của $\triangle ABC$.</figcaption>
</figure>

**Lời giải** *(h. 4).* Kẻ tiếp tuyến thứ hai $AM$ ($M \in (O)$). Gọi $I = AO \cap MN$. Ta có $AE \cdot AF = AN^2$ và $AI \cdot AO = AN^2$. Suy ra

$$AE \cdot AF = AI \cdot AO \Rightarrow \frac{AE}{AO} = \frac{AI}{AF}.$$

Từ đó $\triangle AIE \sim \triangle AFO$ (c.g.c) $\Rightarrow \widehat{AIE} = \widehat{AFO}$. Vậy tứ giác $EIOF$ nội tiếp. Suy ra các điểm $D, E, I, O, F$ cùng thuộc đường tròn đường kính $DO$.

Do đó $\widehat{DIO} = \widehat{MIO} = 90^\circ \Rightarrow D, M, I, N$ thẳng hàng. Áp dụng Bài toán 1 suy ra $H \in MN$, do đó $DN$ đi qua $H$. $\square$

### Bài toán 5

*Cho điểm $A$ cố định nằm ngoài đường tròn $(O)$. $BC$ là một đường kính của đường tròn $(O)$. Tìm quỹ tích trực tâm $H$ của tam giác $ABC$ khi $BC$ thay đổi.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/390/figures/fig-02-orthocenter-h5.svg' | relative_url }}" alt="Hình 5 — Bài toán 5">
  <figcaption>Hình 5 — Quỹ tích trực tâm $H$ của $\triangle ABC$ là đường thẳng $MN$.</figcaption>
</figure>

**Lời giải** *(h. 5).*

- *Thuận.* Kẻ hai tiếp tuyến $AM, AN$ của đường tròn $(O)$. Theo Bài toán 1 suy ra $H$ thuộc đường $MN$ cố định.
- *Đảo.* Lấy điểm $H$ bất kì thuộc $MN$. Kẻ đường kính $BC \perp AH$. Gọi $D$ là giao điểm thứ hai của $AC$ với $(O)$ và $H' = AH \cap BD$. Khi đó $H'$ là trực tâm $\triangle ABC$. Theo phần thuận thì $H' \in MN \Rightarrow H' \equiv H$. Vậy $H$ là trực tâm $\triangle ABC$.

Do đó quỹ tích trực tâm $H$ của $\triangle ABC$ là đường thẳng $MN$. $\square$

### Bài tập tự luyện

1. Từ điểm $A$ cố định nằm ngoài đường tròn $(O)$ đường kính $BC$, kẻ hai tiếp tuyến $AM$ và $AN$ với đường tròn ($M, N \in (O)$). Gọi $H$ là trực tâm tam giác $ABC$. Xác định vị trí của $BC$ để $HM = 2HN$.
2. Từ một điểm $A$ nằm ngoài đường tròn $(O)$ kẻ hai tiếp tuyến $AM$ và $AN$ với đường tròn ($M, N \in (O)$). $H$ là điểm nằm giữa $M$ và $N$. Kẻ đường kính $BC$ vuông góc với $AH$ tại $F$. $BH$ và $CH$ lần lượt cắt $(O)$ tại giao điểm thứ hai $D, E$. Chứng minh rằng $\widehat{MFE} = \widehat{NFD}$.
