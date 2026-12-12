---
layout: thtt_article
title: "Phương pháp chứng minh một điểm là trọng tâm của tam giác"
slug: "02-phuong-phap-chung-minh-mot-diem-la-trong-tam-cua-tam-giac"
section: "Dành cho Trung học cơ sở"
author: "Thái Nhật Phượng (GV THCS Nguyễn Văn Trỗi, Cam Nghĩa, Cam Ranh, Khánh Hòa)"
issue: 398
month: "08"
year: 2010
magazine_pages: "1–2, 7"
pages: "1–2, 7"
lang: vi
permalink: /thtt/398/02-phuong-phap-chung-minh-mot-diem-la-trong-tam-cua-tam-giac/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/398/photos/header-thcs.webp' | relative_url }}" alt="Dành cho Trung học cơ sở">
</figure>

Để chứng minh điểm $G$ là trọng tâm của tam giác $ABC$, ta có thể sử dụng một trong sáu phương pháp sau đây.

### Phương pháp 1. Chứng minh $G$ thuộc trung tuyến $AM$ và $GA = 2GM$

**Thí dụ 1.** *Cho tam giác $ABC$ nhọn với trực tâm $H$. Trên các tia $HA, HB, HC$ lần lượt lấy các điểm $A', B', C'$ sao cho $HA' = BC,\; HB' = AC,\; HC' = AB$. Chứng minh rằng $H$ là trọng tâm của tam giác $A'B'C'$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/398/figures/02-hinh-1.svg' | relative_url }}" alt="Hình 1 — Thí dụ 1">
  <figcaption>Hình 1</figcaption>
</figure>

**Lời giải.** Gọi $D$ là điểm đối xứng của $A'$ qua $H$ và $M$ là giao điểm của $B'C'$ với $HD$. Ta có

$$\triangle DHB' = \triangle BCA = \triangle HDC' \quad (\text{c.g.c}) \implies DB' = HC',\; HB' = DC'.$$

Suy ra $MB' = MC'$ và $HM = MD = \dfrac{1}{2}HD = \dfrac{1}{2}HA'$. Do đó $H$ là trọng tâm của tam giác $A'B'C'$. $\square$

### Phương pháp 2. Chứng minh $G$ nằm trong tam giác $ABC$ và $S_{GAB} = S_{GBC} = S_{GCA}$

**Thí dụ 2.** *Cho $M$ là một điểm nằm trong tam giác $ABC$. Trên các tia $Mx, My, Mz$ theo thứ tự vuông góc với $BC, CA, AB$ lần lượt lấy các điểm $A', B', C'$ sao cho $MA' = BC,\; MB' = AC,\; MC' = AB$. Chứng minh rằng $M$ là trọng tâm của tam giác $A'B'C'$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/398/figures/02-hinh-2.svg' | relative_url }}" alt="Hình 2 — Thí dụ 2">
  <figcaption>Hình 2</figcaption>
</figure>

**Lời giải.** Trên tia đối của tia $Mx$, lấy điểm $D$ sao cho $MD = MA' = BC$. Khi đó $\triangle DMB' = \triangle BCA$ (c.g.c) $\Rightarrow S_{DMB'} = S_{A'MB'} = S_{BCA}$. Tương tự có $S_{B'MC'} = S_{C'MA'} = S_{BCA}$. Do đó $S_{A'MB'} = S_{B'MC'} = S_{C'MA'}$ (đpcm). $\square$

### Phương pháp 3. Chứng minh $G$ trùng với trọng tâm $G'$ của tam giác $ABC$

**Thí dụ 3.** *Cho tam giác $ABC$ thỏa mãn $\dfrac{1}{AB} + \dfrac{1}{AC} = \dfrac{1}{BC}$. Gọi $BD, CE$ là các đường phân giác trong và $AM$ là trung tuyến của nó. Chứng minh rằng giao điểm $G$ của $AM$ và $DE$ là trọng tâm của tam giác $ABC$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/398/figures/02-hinh-3.svg' | relative_url }}" alt="Hình 3 — Thí dụ 3">
  <figcaption>Hình 3</figcaption>
</figure>

**Lời giải.** Gọi $G'$ là trọng tâm tam giác $ABC$. Trên tia $G'M$ lấy hai điểm $N, P$ sao cho $BN \parallel EG'$ và $CP \parallel DG'$ (1). Theo định lí Thales và tính chất đường phân giác:

$$\frac{G'N}{G'A} = \frac{EB}{EA} = \frac{CB}{CA}, \qquad \frac{G'P}{G'A} = \frac{DC}{DA} = \frac{BC}{BA}.$$

Suy ra $\dfrac{G'N}{G'A} + \dfrac{G'P}{G'A} = \dfrac{BC}{CA} + \dfrac{BC}{BA} = 1 \Rightarrow G'N + G'P = G'A = 2G'M \Rightarrow MN = MP$.

Do đó $\triangle NMB = \triangle PMC$ (c.g.c) $\Rightarrow \widehat{BNM} = \widehat{CPM} \Rightarrow BN \parallel CP$ (2). Từ (1) và (2) suy ra $D, E, G'$ thẳng hàng, nên $G' \equiv G$ (đpcm). $\square$

### Phương pháp 4. Chứng minh $G$ nằm trong $\triangle ABC$ và $\dfrac{GP}{AP} = \dfrac{GQ}{BQ} = \dfrac{GR}{CR} = \dfrac{1}{3}$

**Thí dụ 4.** *Cho $G$ là một điểm nằm trong tam giác $ABC$. Các tia $AG, BG, CG$ cắt các cạnh $BC, CA, AB$ lần lượt tại $P, Q, R$ sao cho $\dfrac{AP}{GP} + \dfrac{BQ}{GQ} + \dfrac{CR}{GR} = 9$. Chứng minh rằng $G$ là trọng tâm của tam giác $ABC$.*

**Lời giải.** Dễ thấy $\dfrac{GP}{AP} + \dfrac{GQ}{BQ} + \dfrac{GR}{CR} = \dfrac{S_{BGC} + S_{CGA} + S_{AGB}}{S_{ABC}} = 1$. Theo BĐT Bunyakovsky:

$$\left(\frac{GP}{AP} + \frac{GQ}{BQ} + \frac{GR}{CR}\right)\left(\frac{AP}{GP} + \frac{BQ}{GQ} + \frac{CR}{GR}\right) \ge 9 \implies \frac{AP}{GP} + \frac{BQ}{GQ} + \frac{CR}{GR} \ge 9.$$

Đẳng thức xảy ra khi và chỉ khi $\dfrac{GP}{AP} = \dfrac{GQ}{BQ} = \dfrac{GR}{CR} = \dfrac{1}{3}$, chứng tỏ $G$ là trọng tâm tam giác $ABC$. $\square$

### Phương pháp 5. Chứng minh $G$ là giao điểm của một trung tuyến với đường thẳng $OH$

**Thí dụ 5.** *Cho tam giác $ABC$ và hai điểm $D, E$ lần lượt thuộc các cạnh $BC, AB$ sao cho $AD$ và $CE$ cắt nhau tại $F$. Gọi $M, N$ lần lượt là trung điểm của $BF$ và $DE$. Gọi $O, H$ lần lượt là tâm đường tròn ngoại tiếp và trực tâm của tam giác $AMC$. Chứng minh rằng giao điểm của $MN$ và $OH$ là trọng tâm của tam giác $AMC$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/398/figures/02-hinh-4.svg' | relative_url }}" alt="Hình 4 — Thí dụ 5">
  <figcaption>Hình 4</figcaption>
</figure>

**Lời giải.** Dễ thấy

$$S_{AMN} = S_{ABD} - (S_{AMB} + S_{BMD}) - (S_{AND} + S_{MND}) = \frac{1}{4}(S_{BEF} + S_{BDF}) = \frac{1}{4}S_{BEFD}.$$

Tương tự $S_{CMN} = \dfrac{1}{4}S_{BEFD} \Rightarrow S_{AMN} = S_{CMN}$. Do đó khoảng cách từ $A$ và $C$ đến $MN$ bằng nhau, suy ra $MN$ đi qua trung điểm $AC$. Vậy giao điểm của $MN$ và $OH$ là trọng tâm tam giác $AMC$. $\square$

### Phương pháp 6. Chứng minh $G$ là giao điểm của hai đường trung tuyến

**Thí dụ 6.** *Cho tam giác $ABC$ có $AB < AC,\; AB < BC$. Các đường cao $AA', BB', CC'$ cắt nhau tại $H$. Gọi $K$ là giao điểm của $B'C'$ và $BC$, $I$ là giao điểm của $A'C'$ và $AC$. Chứng minh rằng giao điểm của đường thẳng qua $A$ vuông góc với $KH$ và đường thẳng qua $B$ vuông góc với $IH$ là trọng tâm của tam giác $ABC$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/398/figures/02-hinh-5.svg' | relative_url }}" alt="Hình 5 — Thí dụ 6">
  <figcaption>Hình 5</figcaption>
</figure>

**Lời giải.** *(Tiếp trang 7)* Gọi giao điểm của đường thẳng qua $A$ vuông góc với $KH$ với các đường thẳng $KH, BC$ lần lượt là $F$ và $M$. Năm điểm $A, C', H, F, B'$ cùng thuộc một đường tròn, suy ra

$$\widehat{MFB'} + \widehat{AC'B'} = 180^\circ,\qquad \widehat{C'FK} = \widehat{C'B'B}. \tag{1}$$

Vì tứ giác $BCB'C'$ nội tiếp nên

$$\widehat{AC'B'} = \widehat{MCB'},\qquad \widehat{C'CK} = \widehat{C'B'B}. \tag{2}$$

Từ (1) và (2) suy ra $\widehat{MFB'} + \widehat{MCB'} = 180^\circ$ và $\widehat{C'FK} = \widehat{C'CK}$, nên các tứ giác $MFB'C$ và $KC'FC$ nội tiếp, dẫn đến $\widehat{KC'C} = \widehat{KFC} \Rightarrow \widehat{KC'B} = \widehat{MFC}$, mà $\widehat{KC'B} = \widehat{MCB'}$ và $\widehat{MFC} = \widehat{MB'C}$ nên $\widehat{MCB'} = \widehat{MB'C}$.

Vì tam giác $BB'C$ vuông tại $B'$, suy ra $M$ là trung điểm $BC$. Tương tự đường thẳng qua $B$ vuông góc với $IH$ đi qua trung điểm $N$ của $AC$ (đpcm). $\square$

### Bài tập tự luyện

1. Cho tam giác $ABC$ nhọn có $H$ là trực tâm, $O$ là tâm đường tròn ngoại tiếp và $D$ là điểm đối xứng của $A$ qua $O$. Chứng minh rằng hai tam giác $AHD$ và $ABC$ có cùng trọng tâm.
2. Cho tam giác $ABC$ nội tiếp đường tròn tâm $O$. Trên các đoạn $OA, OB, OC$ lấy $A', B', C'$ thỏa mãn $\dfrac{OA}{OA'} = \dfrac{OB}{OB'} = \dfrac{OC}{OC'} = 3$. Chứng minh rằng trực tâm của tam giác $A'B'C'$ là trọng tâm tam giác $ABC$.
3. Cho điểm $M$ nằm trong tam giác đều $ABC$ và các điểm $X, Y, Z$ lần lượt đối xứng với $M$ qua các cạnh $AB, BC, CA$. Chứng minh rằng hai tam giác $ABC$ và $XYZ$ có cùng trọng tâm.
4. Từ điểm $G$ nằm trong tam giác $ABC$, kẻ các đường thẳng vuông góc và cắt $BC, CA, AB$ lần lượt tại $D, E, F$. Trên các tia $GD, GE, GF$ lấy $A', B', C'$ sao cho $\dfrac{GA'}{BC} = \dfrac{GB'}{CA} = \dfrac{GC'}{AB}$. Chứng minh rằng $G$ là trọng tâm tam giác $A'B'C'$.
5. Gọi $D, E, F$ là hình chiếu vuông góc của điểm $G$ nằm trong tam giác $ABC$ lên các cạnh. Chứng minh rằng nếu $GD\cdot GE\cdot GF = \dfrac{2S^2}{27R}$ thì $G$ là trọng tâm tam giác $ABC$.
6. Các điểm $A', B', C'$ lần lượt thuộc $BC, CA, AB$ sao cho $AA', BB', CC'$ đồng quy tại $G$. Chứng minh rằng nếu $G$ là trọng tâm $\triangle A'B'C'$ thì $G$ cũng là trọng tâm $\triangle ABC$.
7. Cho hai đường tròn đồng tâm $O$, $AM$ là dây cung bất kì của đường tròn nhỏ. Vẽ dây cung $BC$ của đường tròn lớn qua $M$ và vuông góc với $MA$. Trên đoạn $OM$ lấy $G$ sao cho $OG = \dfrac{1}{3}OM$. Chứng minh rằng $G$ là trọng tâm tam giác $ABC$.
8. Cho tam giác $ABC$ có $BC = 3,\; \widehat{B} = 75^\circ,\; \widehat{C} = 45^\circ$. Gọi $O, H$ là tâm ngoại tiếp và trực tâm $\triangle ABC$. Trên đoạn $HO$ lấy $G$ sao cho $HG = \dfrac{\sqrt{6}-\sqrt{2}}{\sqrt{3}}$. Chứng minh rằng $G$ là trọng tâm tam giác $ABC$.
