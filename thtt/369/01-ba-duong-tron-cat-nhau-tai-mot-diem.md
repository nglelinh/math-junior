---
layout: thtt_article
title: "Ba đường tròn cắt nhau tại một điểm"
slug: "01-ba-duong-tron-cat-nhau-tai-mot-diem"
section: "Dành cho Trung học cơ sở"
author: "Thái Nhật Phượng (GV THCS Nguyễn Văn Trỗi, Khánh Hòa)"
issue: 369
month: "03"
year: 2008
magazine_pages: "1–2"
pages: "1–2"
lang: vi
permalink: /thtt/369/01-ba-duong-tron-cat-nhau-tai-mot-diem/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/369/photos/banner-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho Trung học cơ sở">
</figure>

Trong chương trình hình học THCS ta hay gặp các bài toán chứng minh ba đường tròn cắt nhau tại một điểm, tức là ba đường tròn có chung một điểm và đôi một cắt nhau (mỗi cặp có thêm một điểm chung khác). Dưới đây là một số phương pháp thường dùng trong bài toán chứng minh ba đường tròn cắt nhau tại một điểm.

### PHƯƠNG PHÁP 1

Dự đoán điểm chung của ba đường tròn (từ hình vẽ) rồi chứng minh điểm đó thuộc mỗi đường tròn. Tiếp theo chứng tỏ rằng ba đường tròn đó đôi một cắt nhau.

**Thí dụ 1.** *Cho tam giác $ABC$ không vuông có ba đường cao $AD, BE, CF$. Chứng minh rằng ba đường tròn ngoại tiếp của ba tam giác $AEF, BDF, CDE$ cắt nhau tại một điểm.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/369/figures/hinh-1-thcs.svg' | relative_url }}" alt="Hình 1 — Ba đường tròn ngoại tiếp tam giác AEF, BDF, CDE cắt nhau tại trực tâm H">
  <figcaption>Hình 1</figcaption>
</figure>

**Lời giải** *(h. 1).* Gọi $H$ là trực tâm của tam giác $ABC$.

Vì $\widehat{AEH} = \widehat{AFH} = 90^\circ$ nên $A, E, H, F$ cùng thuộc đường tròn đường kính $AH$.

Tương tự $B, D, H, F$ cùng thuộc đường tròn đường kính $BH$ và $C, D, H, E$ cùng thuộc đường tròn đường kính $CH$.

Do đó ba đường tròn ngoại tiếp của ba tam giác $AEF, BDF, CDE$ có chung điểm $H$ và đôi một cắt nhau (vì có hai điểm chung) nên chúng cắt nhau tại $H$. $\square$

### PHƯƠNG PHÁP 2

Tìm một điểm thuộc một đường tròn rồi chứng minh điểm đó thuộc hai đường tròn còn lại. Tiếp theo chứng tỏ rằng ba đường tròn đó đôi một cắt nhau.

**Thí dụ 2.** *Từ một điểm $A$ ở ngoài đường tròn $(O; R)$ với $OA \ne 2R$ kẻ hai tiếp tuyến $AB, AC$ với đường tròn đó ($B$ và $C$ là tiếp điểm). Gọi $E$ là trung điểm của $AO$. Chứng minh rằng đường tròn $(O)$, đường tròn đường kính $BE$ và đường tròn ngoại tiếp tam giác $AEC$ cắt nhau tại một điểm.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/369/figures/hinh-2-thcs.svg' | relative_url }}" alt="Hình 2 — Đường tròn (O), đường tròn đường kính BE và đường tròn (AEC) cắt nhau tại I">
  <figcaption>Hình 2</figcaption>
</figure>

**Lời giải** *(h. 2).* Gọi $D$ là trung điểm cạnh $AB$; $I$ là giao điểm thứ hai của $CD$ và $(O)$, suy ra $I \ne E$ (vì $OE \ne R$).

Xét $AO > 2R$ (chứng minh tương tự khi $AO < 2R$). Ta có tứ giác $ABOC$ nội tiếp đường tròn tâm $E$ đường kính $AO$ nên $ED \perp AB$ và

$$\widehat{BED} = \frac{1}{2}\widehat{BEA} = \widehat{BOA} = \frac{1}{2}\widehat{BOC} = \widehat{BID}.$$

Suy ra tứ giác $BDEI$ nội tiếp đường tròn đường kính $BE$. $\qquad (1)$

Từ đó, $\widehat{DIE} = \widehat{DBE} = \widehat{DAE} = \widehat{EAC}$, suy ra tứ giác $AEIC$ nội tiếp. $\qquad (2)$

Từ $(1)$ và $(2)$ ta thấy đường tròn $(O)$, đường tròn đường kính $BE$ và đường tròn ngoại tiếp tam giác $AEC$ có chung điểm $I$. Hiển nhiên ba đường tròn trên đôi một cắt nhau (vì có hai điểm chung), do đó ba đường tròn trên cắt nhau tại $I$. $\square$

### PHƯƠNG PHÁP 3

Tìm một điểm chung của hai trong ba đường tròn rồi chứng minh điểm đó thuộc đường tròn còn lại. Tiếp theo chứng tỏ rằng ba đường tròn đó đôi một cắt nhau.

**Thí dụ 3.** *Cho hai đường tròn $(O)$ và $(O')$ cắt nhau tại $A$ và $B$ sao cho $\widehat{OAO'} \ne 90^\circ$. Vẽ dây $AC$ của $(O')$ là tiếp tuyến của $(O)$, vẽ dây $AD$ của $(O)$ là tiếp tuyến của $(O')$. Gọi $M$ và $N$ lần lượt là trung điểm của $AC$ và $AD$. Chứng minh rằng ba đường tròn ngoại tiếp của ba tam giác $AMN, BCM$ và $BDN$ cắt nhau tại một điểm.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/369/figures/hinh-3-thcs.svg' | relative_url }}" alt="Hình 3 — Hai đường tròn (O) và (O') cắt nhau tại A và B">
  <figcaption>Hình 3</figcaption>
</figure>

**Lời giải** *(h. 3).* Xét $O$ và $O'$ ở khác phía đối với $AB$ (chứng minh tương tự khi $O$ và $O'$ ở cùng phía đối với $AB$).

Ta có $\triangle ABC \backsim \triangle DBA$ (g.g).

Suy ra $\triangle AMB \backsim \triangle DNB$, nên $\widehat{AMB} = \widehat{DNB}$.

Vậy tứ giác $AMBN$ nội tiếp, do đó ba đường tròn ngoại tiếp của ba tam giác $AMN, BCM$ và $BDN$ có điểm chung $B$. Gọi $I$ và $K$ lần lượt là tâm đường tròn ngoại tiếp các tam giác $BCM$ và $BDN$.

Giả sử $I, B, K$ thẳng hàng, ta có $\widehat{ADB} = \widehat{CAB} = \widehat{MNB}$. Suy ra $MN$ là tiếp tuyến của đường tròn $(K)$, do đó $MN \perp KN$. Tương tự có $MN \perp IM \Rightarrow \widehat{MIK} + \widehat{NKI} = 180^\circ$ mà $\widehat{MIK} = 2\widehat{MCB} = 2\widehat{DAB}$ và $\widehat{NKI} = 2\widehat{NDB} = 2\widehat{CAB}$ nên $\widehat{DAB} + \widehat{CAB} = 90^\circ$ hay $\widehat{CAD} = 90^\circ$, suy ra $N \equiv O$ và $M \equiv O'$. Do đó $\widehat{OAO'} = 90^\circ$ trái giả thiết. Vậy $I, B, K$ không thẳng hàng.

Do đó các đường tròn ngoại tiếp tam giác $BCM$ và $BDN$ cắt nhau. Dễ thấy đường tròn ngoại tiếp tam giác $AMN$ cắt các đường tròn ngoại tiếp các tam giác $BCM$ và $BDN$.

Vậy ba đường tròn ngoại tiếp ba tam giác $AMN, BCM, BDN$ cắt nhau tại $B$. $\square$

### Bài tập

1. Cho tam giác $ABC$ vuông cân tại $A$. Hai đường phân giác $BF$ và $CE$. Chứng minh rằng đường tròn đường kính $BF$, đường tròn đường kính $CE$ và đường tròn $(A; AB)$ cắt nhau tại một điểm.
2. Cho tam giác $ABC$ vuông tại $A$, $M$ là trung điểm của $AC$. Đường vuông góc với $MB$ tại $M$ và đường vuông góc với $AC$ tại $C$ cắt nhau tại $D$. Chứng minh rằng ba đường tròn với ba đường kính $MB, MD$ và $AC$ cắt nhau tại một điểm.
3. Hai đường tròn $(O)$ và $(O')$ cắt nhau tại $A$ và $B$ sao cho $\widehat{OAO'} \ne 90^\circ$. Đường $OA$ cắt $(O')$ tại $C \ne A$. Chứng minh rằng ba đường tròn $(O), (O')$ và $(OO'C)$ cắt nhau tại một điểm.
4. Cho nửa đường tròn tâm $O$ đường kính $AB$. Trên tia đối của tia $AB$ lấy điểm $M \ne A$. Vẽ cát tuyến $MCD$ không qua $O$ ($C$ nằm giữa $M$ và $D$). Chứng minh ba đường tròn $(MAD), (OAC)$ và $(OBD)$ cắt nhau tại một điểm.
5. Cho hai đường tròn $(O)$ và $(O')$ cắt nhau tại $A$ và $B$. Về phía nửa mặt phẳng bờ $OO'$ chứa $B$ vẽ tiếp tuyến chung $EF$ ($E \in (O)$ và $F \in (O')$). Qua $A$ vẽ cát tuyến $CD$ ($C \in (O)$ và $D \in (O')$) song song với $EF$. $CE$ và $DF$ cắt nhau tại $I$. Chứng minh rằng ba đường tròn $(O), (O')$ và $(IEF)$ cắt nhau tại một điểm.
6. Từ một điểm $A$ ở ngoài đường tròn $(O)$ kẻ hai tiếp tuyến $AB$ và $AC$ đến đường tròn đó ($B$ và $C$ là tiếp điểm). Trên tia đối của tia $OA$ và ở ngoài $(O)$ lấy điểm $D$. Qua $O$ kẻ đường vuông góc với $CD$ cắt $AC$ ở $F$. Chứng minh rằng ba đường tròn $(BOD), (COF)$ và $(O)$ cắt nhau tại một điểm.
7. Cho tam giác $ABC$ cân tại $A$, nội tiếp đường tròn $(O; R)$. Trên tia đối của tia $OA$ lấy điểm $F$ sao cho $OF = \dfrac{R}{2}$. Gọi $M$ là trung điểm của $AB$. Chứng minh rằng đường tròn ngoại tiếp của các tam giác $AFM, BFC$ và đường tròn $(O)$ cắt nhau tại một điểm.
8. Cho hai đường tròn $(O; R)$ và $(O'; R')$ cắt nhau tại $A$ và $B$ với $R < R'$ và $\widehat{OAO'} \ne 90^\circ$. Tia $OA$ cắt $(O')$ tại $C \ne A$, tia $O'A$ cắt $(O)$ tại $D \ne A$. Trên tia $BD$ lấy $BE = BC$. Chứng minh rằng đường tròn ngoại tiếp tam giác $CED$ và hai đường tròn $(O), (O')$ cắt nhau tại một điểm.
9. Cho hai đường tròn $(O)$ và $(O')$ cắt nhau tại $A$ và $B$. Vẽ tiếp tuyến chung $CD$ ($C \in (O), D \in (O')$) gần điểm $A$ hơn điểm $B$. Vẽ dây $AF$ của đường tròn $(O')$ là tiếp tuyến của đường tròn $(O)$, $CA$ cắt $DF$ tại $I$. Chứng minh rằng ba đường tròn $(CDI), (O)$ và $(O')$ cắt nhau tại một điểm.
