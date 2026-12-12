---
layout: thtt_article
title: "Một phương pháp chứng minh hình học"
slug: "01-mot-phuong-phap-chung-minh-hinh-hoc"
section: "Dành cho Trung học cơ sở"
author: "Trần Xuân Uy (Nam Định)"
issue: 430
month: "04"
year: 2013
magazine_pages: "1–2, 8"
pages: "1–2, 8"
lang: vi
permalink: /thtt/430/01-mot-phuong-phap-chung-minh-hinh-hoc/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/430/photos/header-thcs.webp' | relative_url }}" alt="Dành cho Trung học cơ sở">
</figure>

Nội dung của phương pháp chứng minh này là: *Để chứng minh hình $H$ có tính chất $T$ thì ta dựng hình $H'$ có tính chất $T$ rồi chứng minh hình $H'$ trùng với hình $H$.*

Trong nhiều trường hợp, cách chứng minh này cho lời giải ngắn gọn, sáng sủa hơn những cách chứng minh khác. Sau đây là một số thí dụ.

**Thí dụ 1. (Lớp 7)** *Cho tam giác $ABC$ có $\widehat{BAC} = 75^\circ$, $\widehat{ABC} = 60^\circ$. Dựng tam giác $DAB$ vuông cân đỉnh $D$ ($D$ nằm trong tam giác $ABC$); giao điểm của $AC$ và $BD$ là $E$. Chứng minh rằng tam giác $CDE$ cân.*

**Phân tích.** Trong thí dụ này, điểm $C$ là hình $H$, $CE = ED$ là tính chất $T$, ta dựng hình $H'$ có tính chất $T$ bằng cách lấy điểm $F$ (hình $H'$) trên tia đối của tia $EA$ sao cho $FE = ED$.

**Lời giải.** (h.1)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/430/figures/fig-01-hinh-1.svg' | relative_url }}" alt="Hình 1 — Thí dụ 1">
  <figcaption>Hình 1</figcaption>
</figure>

Trên tia đối của tia $EA$ lấy điểm $F$ sao cho $EF = ED$ thì tam giác $FDE$ cân. Ta sẽ chứng minh $F \equiv C$. Thật vậy, ta thấy $\widehat{DAB} = \widehat{DBA} = 45^\circ$, $DA = DB$, $\widehat{DAE} = 30^\circ$, $\widehat{DEA} = 60^\circ$, $\widehat{EDF} = \widehat{EFD} = 30^\circ$. Do đó tam giác $DAF$ cân tại $D$, tam giác $DBF$ cân tại $D$, $\widehat{DBF} = 15^\circ$. Suy ra

$$\widehat{ABF} = \widehat{ABD} + \widehat{DBF} = 45^\circ + 15^\circ = 60^\circ.$$

Vậy tia $BF$ trùng với tia $BC$, dẫn đến $F \equiv C$, tức là tam giác $CDE$ cân. $\blacksquare$

**Thí dụ 2. (Lớp 8)** *Cho $M$ là điểm trong hình vuông $ABCD$ thỏa mãn điều kiện $\widehat{MAD} = \widehat{MDA} = 15^\circ$. Chứng minh rằng tam giác $MBC$ đều.*

**Phân tích.** Trong thí dụ này, điểm $M$ là hình $H$, tam giác $MBC$ đều là tính chất $T$ của điểm $M$.

**Lời giải.** (h.2)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/430/figures/fig-01-hinh-2.svg' | relative_url }}" alt="Hình 2 — Thí dụ 2">
  <figcaption>Hình 2</figcaption>
</figure>

Trong hình vuông $ABCD$, vẽ tam giác đều $M'BC$. Ta sẽ chứng minh $M \equiv M'$. Thật vậy, từ $M'B = BC$, $\widehat{M'BC} = 60^\circ$. Suy ra $M'B = AB$, $\widehat{M'BA} = 30^\circ$, $\widehat{M'AB} = 75^\circ$ nên $\widehat{M'AD} = 15^\circ$.

Chứng minh tương tự được $\widehat{M'DA} = 15^\circ$. Do đó $M' \equiv M$. Vậy tam giác $MBC$ đều. $\blacksquare$

**Thí dụ 3.** *Cho đường tròn $(O)$ có bán kính bằng đường cao $AH$ của tam giác cân $ABC$ ($AB = AC$) tiếp xúc với đáy $BC$ của tam giác ($A$ và $O$ cùng nằm trên một nửa mặt phẳng bờ $BC$). Đường tròn $(O)$ cắt các đoạn thẳng $AB, AC$ và tia đối của tia $AB$ theo thứ tự tại $D, E, F$. Chứng minh rằng hai điểm $E$ và $F$ đối xứng nhau qua $AO$.*

**Lời giải.** (h.3)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/430/figures/fig-01-hinh-3.svg' | relative_url }}" alt="Hình 3 — Thí dụ 3">
  <figcaption>Hình 3</figcaption>
</figure>

Gọi $F'$ là điểm đối xứng với $E$ qua $AO$, $I$ là giao của $F'E$ với $AO$. Ta chứng minh $F' \equiv F$. Thật vậy, do $AI$ là đường trung trực của đoạn thẳng $F'E$ và $O \in AI \Rightarrow F'O = EO \Rightarrow F' \in (O)$.

Từ $A \in AI \Rightarrow AF' = AE$. Do đó tam giác $AEF'$ cân tại $A$ nên $\widehat{F'AI} = \widehat{IAE}$. Tam giác $ABC$ cân tại $A$ có $AH \perp BC \Rightarrow \widehat{CAH} = \widehat{HAB}$. Gọi tiếp điểm của $(O)$ với $BC$ là $K$, ta chứng minh được tứ giác $AOKH$ là hình chữ nhật nên $\widehat{OAH} = 90^\circ$.

Suy ra $\widehat{F'AB} = 2(\widehat{IAE} + \widehat{CAH}) = 2\widehat{OAH} = 180^\circ$. Vậy ba điểm $B, A, F'$ thẳng hàng, dẫn đến $F' \in AB$ (tia đối tia $AB$). Như thế $F'$ là giao điểm của đường tròn $(O)$ với tia đối của tia $AB$, do đó $F' \equiv F$. Suy ra $E$ và $F$ đối xứng nhau qua $AO$. $\blacksquare$

**Thí dụ 4.** *Cho hai đường tròn $(O; R)$, $(O'; r)$ có $R > r$, tiếp xúc với nhau tại $A$. Qua $A$ vẽ hai cát tuyến vuông góc với nhau: cát tuyến thứ nhất cắt $(O)$ tại $B$ và cắt $(O')$ tại $C$, cát tuyến thứ hai cắt $(O)$ tại $D$ và cắt $(O')$ tại $E$. Chứng minh rằng ba đường thẳng $BE, OO', DC$ đồng quy.*

**Lời giải.** (h.4)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/430/figures/fig-01-hinh-4.svg' | relative_url }}" alt="Hình 4 — Thí dụ 4">
  <figcaption>Hình 4</figcaption>
</figure>

- **Trường hợp hai đường tròn $(O)$ và $(O')$ tiếp xúc ngoài với nhau.**

Giả sử $I = BE \cap DC$; $O_1 = O'I \cap BD$. Ta cần chứng minh $O_1 \equiv O$. Thật vậy, ta có $\widehat{BAD} = 90^\circ$ (vì $BC \perp DE$) là góc nội tiếp, $\widehat{BOD}$ là góc ở tâm cùng chắn một cung, suy ra $\widehat{BOD} = 90^\circ \cdot 2 = 180^\circ$ nên $B, O, D$ thẳng hàng.

Chứng minh tương tự ta được $E, O', C$ thẳng hàng. Vì $(O), (O')$ tiếp xúc ngoài với nhau tại $A$ nên $A \in OO'$, từ đó $\widehat{ODA} = \widehat{O'EA}$, nên $BD \parallel EC$.

Từ $EO' \parallel BO_1 \Rightarrow \dfrac{EO'}{BO_1} = \dfrac{IO'}{IO_1}$. Từ $O'C \parallel O_1D \Rightarrow \dfrac{O'C}{O_1D} = \dfrac{IO'}{IO_1}$. Vậy $\dfrac{EO'}{BO_1} = \dfrac{O'C}{O_1D}$, mà $EO' = O'C = r$ nên $BO_1 = O_1D$. Do đó $O_1$ là trung điểm của $BD$, dẫn đến $O_1 \equiv O$ suy ra $BE, OO', DC$ đồng quy tại $I$.

- **Trường hợp hai đường tròn $(O)$ và $(O')$ tiếp xúc trong** ta chứng minh tương tự. $\blacksquare$

**Thí dụ 5.** *Các đường kính $AB$ và $CD$ của đường tròn $(O)$ vuông góc với nhau. Điểm $E$ thuộc đường kính $AB$ sao cho $AE : EB = 3 : 1$; $F$ thuộc đường kính $CD$ sao cho $CF : FD = 2 : 1$. $K$ là giao điểm của $AF$ và $CE$. Chứng minh rằng $K$ thuộc đường tròn $(O)$.*

**Lời giải.** (h.5)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/430/figures/fig-01-hinh-5.svg' | relative_url }}" alt="Hình 5 — Thí dụ 5">
  <figcaption>Hình 5</figcaption>
</figure>

Giả sử $AF$ cắt đường tròn $(O)$ tại điểm thứ hai là $I$, $CI$ cắt $AB$ tại $M$. Tam giác $ICD$ vuông tại $I$ có $IF$ là phân giác trong nên $\dfrac{CI}{ID} = \dfrac{CF}{FD} = \dfrac{2}{1}$;

$$\triangle COM \backsim \triangle CID \Rightarrow \frac{CO}{OM} = \frac{CI}{ID} = 2 \Rightarrow CO = 2OM \Rightarrow BO = 2OM,$$

hay $M$ là trung điểm của $OB$. Suy ra $AM : MB = 3 : 1$, do đó $M \equiv E$. Như thế $I$ là giao điểm của $AF$ và $CE$ từ đó $I \equiv K$. Vậy $K$ thuộc đường tròn $(O)$. $\blacksquare$

## Bài tập

Mời bạn đọc giải các bài tập sau đây bằng phương pháp trên:

1. **(Lớp 7)** Cho tam giác $ABC$ với trung tuyến $AM$. Các tia phân giác của các góc $AMB, AMC$ theo thứ tự cắt $AB, AC$ tại $E, F$. Chứng minh rằng $EF \parallel BC$.
2. **(Lớp 7, 8)** Gọi $H, G, O$ theo thứ tự là trực tâm, trọng tâm, giao điểm của ba đường trung trực của tam giác $ABC$. Chứng minh rằng $H, G, O$ thẳng hàng và $GH = 2GO$.
3. **(Lớp 8)** Hai đường chéo $AC, BD$ của hình thang $ABCD$ ($AB \parallel DC$) cắt nhau tại $O$. Hai đường thẳng $AD, BC$ cắt nhau tại $I$. Gọi $M, N$ lần lượt là trung điểm của $AB, DC$. Chứng minh bốn điểm $O, I, M, N$ thẳng hàng.
4. **(Lớp 8)** Cho tam giác đều $ABC$, trên các cạnh $AB, AC$ tương ứng lấy các điểm $M, N$ sao cho chu vi tam giác $AMN$ bằng nửa chu vi tam giác $ABC$; $O$ là trung điểm của $BC$. Chứng minh rằng $\widehat{MON} = 60^\circ$.
5. **(Lớp 8)** Cho hình vuông $ABCD$, qua giao điểm $O$ của $AC$ và $BD$ kẻ đường thẳng $a$ cắt $AD, BC$ lần lượt tại $E, F$. Kẻ $Ex \parallel AC$, $Fy \parallel BD$; $Ex, Fy$ cắt nhau tại $I$. Tìm quỹ tích các điểm $I$ khi đường thẳng $a$ quay xung quanh điểm $O$.
6. Cho tam giác $ABC$ nội tiếp đường tròn $(O)$ và một điểm $M$ thuộc đường tròn. $H, I, K$ theo thứ tự là hình chiếu của $M$ trên các đường thẳng $AB, BC, CA$. Chứng minh rằng ba điểm $H, I, K$ thẳng hàng.
7. Từ điểm $A$ ở ngoài đường tròn $(O)$ vẽ hai tiếp tuyến $AB, AC$ và cát tuyến $AMN$ tới đường tròn. Gọi $I$ là trung điểm của dây $MN$; $BC$ cắt $AO, OI$ theo thứ tự tại $D, E$. Chứng minh năm điểm $M, N, D, O, E$ cùng nằm trên một đường tròn.
8. Trên nửa đường tròn $(O)$ đường kính $AB$ lấy điểm $C$, kẻ $CD \perp AB$. Vẽ đường tròn $(I)$ tiếp xúc với các đoạn thẳng $CD$ và $AD$ tại $E$ và $F$, tiếp xúc với nửa đường tròn $(O)$ tại $K$ ($I$ và $A$ cùng nằm trên một nửa mặt phẳng bờ $CD$). Chứng minh rằng ba điểm $K, E, B$ thẳng hàng.
9. Hai đường tròn $(O; R)$, $(O'; r)$ tiếp xúc trong tại $A$ ($R > r$). Đường nối tâm $OO'$ cắt hai đường tròn ấy lần lượt tại các điểm thứ hai là $B, C$. Chứng minh rằng tiếp tuyến chung ngoài của các đường tròn đường kính $OO', BC$ đi qua $A$.
10. Giả sử đường tròn $(O)$ nội tiếp tam giác $ABC$ tiếp xúc với $BC$ tại $D$; $(I)$ là đường tròn bàng tiếp tam giác $ABC$ tương ứng với đỉnh $A$, $(I)$ tiếp xúc với $BC$ tại $E$.
    a) Chứng minh rằng $BD = CE$.
    b) Vẽ tiếp tuyến với đường tròn $(I)$ song song với $BC$ và tiếp điểm là $F$, tiếp tuyến này cắt $AB, AC$ tại $M, N$. Trên đoạn $MN$ lấy $K$ sao cho $NK = MF$. Chứng minh các đường thẳng $FD, KE$ đều đi qua điểm $A$.
