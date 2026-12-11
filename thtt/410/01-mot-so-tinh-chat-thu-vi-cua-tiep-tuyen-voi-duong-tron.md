---
layout: thtt_article
title: "Một số tính chất thú vị của tiếp tuyến với đường tròn"
slug: "01-mot-so-tinh-chat-thu-vi-cua-tiep-tuyen-voi-duong-tron"
section: "Dành cho Trung học cơ sở"
author: "Dương Bửu Lộc (GV THPT chuyên Trần Đại Nghĩa, TP. Hồ Chí Minh)"
issue: 410
month: "08"
year: 2011
magazine_pages: "1–2"
pages: "1–2"
lang: vi
permalink: /thtt/410/01-mot-so-tinh-chat-thu-vi-cua-tiep-tuyen-voi-duong-tron/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/410/photos/header-thcs.webp' | relative_url }}" alt="Dành cho Trung học cơ sở">
</figure>

Trong các đề thi tuyển sinh vào lớp 10, dạng toán về đường tròn với hai tiếp tuyến cắt nhau xuất hiện khá phổ biến. Bài viết giới thiệu ba tính chất đẹp xoay quanh dây nối hai tiếp điểm $AB$.

**Tính chất 1.** *Từ điểm $M$ ngoài đường tròn $(O)$, vẽ hai tiếp tuyến $MA, MB$ và một cát tuyến $MCD$ tới $(O)$. Khi đó dây nối tiếp điểm $AB$ luôn đi qua giao điểm $N$ của hai tiếp tuyến với $(O)$ tại $C$ và $D$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/410/figures/01-hinh-1.svg' | relative_url }}" alt="Hình 1 — Tính chất 1">
  <figcaption>Hình 1</figcaption>
</figure>

**Chứng minh.** (Hình 1). Kẻ $OH \perp CD$ tại $H$, cắt $AB$ tại $N'$. Do $OM \perp AB$ tại $K$ nên tứ giác $MKHN'$ nội tiếp, kéo theo

$$OH \cdot ON' = OK \cdot OM = OB^2 = OC^2 = OD^2 \Rightarrow N'D \perp OD,\; N'C \perp OC \Rightarrow N' \equiv N.$$

Vậy $A, B, N$ thẳng hàng. $\square$

---

**Tính chất 2.** *Với giả thiết như trên, đường thẳng $AB$ cắt cát tuyến $MCD$ tại $I$ thỏa mãn $\dfrac{IC}{ID} = \dfrac{MC}{MD}$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/410/figures/01-hinh-2.svg' | relative_url }}" alt="Hình 2 — Tính chất 2">
  <figcaption>Hình 2</figcaption>
</figure>

**Chứng minh.** (Hình 2). Từ các cặp tam giác đồng dạng $\triangle MAC \backsim \triangle MDA$, $\triangle MBC \backsim \triangle MDB$, $\triangle IAC \backsim \triangle IDB$ và $\triangle IBC \backsim \triangle IDA$, ta có

$$\frac{MC}{MD} = \frac{MC \cdot MD}{MD^2} = \frac{MA^2}{MD^2} = \frac{MA}{MD}\cdot\frac{MB}{MD} = \frac{AC}{AD}\cdot\frac{BC}{BD} = \frac{AC}{BD}\cdot\frac{BC}{AD} = \frac{IC}{IB}\cdot\frac{IB}{ID} = \frac{IC}{ID}. \quad \square$$

---

**Tính chất 3.** *Từ điểm $M$ ngoài $(O)$, vẽ hai tiếp tuyến $MA, MB$ và hai cát tuyến $MCD, MEF$ với $(O)$. Khi đó đường thẳng $AB$ đi qua giao điểm (nếu có) của các cặp đường thẳng $(DE, CF)$ và $(CE, DF)$.*

**Bổ đề.** *Cho hai đường thẳng $CD$ và $EF$ cắt nhau tại $M$; $DE$ và $CF$ cắt nhau tại $P$. Một đường thẳng qua $P$ cắt $CD, EF$ lần lượt tại $I, J$. Nếu $\dfrac{MC}{MD} = \dfrac{IC}{ID}$ thì $\dfrac{ME}{MF} = \dfrac{JE}{JF}$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/410/figures/01-hinh-3.svg' | relative_url }}" alt="Hình 3 — Chứng minh bổ đề">
  <figcaption>Hình 3</figcaption>
</figure>

**Chứng minh bổ đề.** (Hình 3). Qua $C$ kẻ đường thẳng song song với $DE$, cắt $MP, IJ$ tại $R, S$. Qua $F$ kẻ đường thẳng song song với $DE$, cắt $MP, IJ$ tại $U, T$. Khi đó

$$\frac{JE}{JF} = \frac{PE}{TF} = \frac{PE}{FU}\cdot\frac{FU}{TF} = \frac{ME}{MF}\cdot\frac{CR}{CS} = \frac{ME}{MF}\cdot\frac{CR}{PD}\cdot\frac{PD}{CS} = \frac{ME}{MF}\cdot\frac{MC}{MD}\cdot\frac{ID}{IC} = \frac{ME}{MF}.$$

**Chứng minh tính chất 3.** (Hình 4).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/410/figures/01-hinh-4.svg' | relative_url }}" alt="Hình 4 — Chứng minh tính chất 3">
  <figcaption>Hình 4</figcaption>
</figure>

Gọi $P = DE \cap CF$, $Q = CE \cap DF$ và $J = AB \cap EF$. Theo Tính chất 2 có $\dfrac{ME}{MF} = \dfrac{JE}{JF}$ $(1)$. Đặt $J' = IP \cap EF$; theo bổ đề trên có $\dfrac{ME}{MF} = \dfrac{J'E}{J'F}$ $(2)$. Từ $(1)$ và $(2)$ suy ra $J \equiv J'$, tức $P \in AB$. Tương tự suy ra $Q \in AB$. $\square$

---

### Bài tập áp dụng

1. Từ $M$ ngoài $(O)$ kẻ hai tiếp tuyến $MA, MB$ và cát tuyến $MCD$. Chứng minh giao điểm hai tiếp tuyến tại $C, D$ nằm trên $AB$. *(Đề thi vào lớp 10 TP. Hồ Chí Minh 2008)*
2. Tam giác nhọn $ABC$ có đường tròn đường kính $BC$ cắt $AB, AC$ tại $E, D$; $H = BD \cap CE$. Kẻ hai tiếp tuyến $AM, AN$ tới đường tròn này ($M, N$ là tiếp điểm). Chứng minh $M, H, N$ thẳng hàng. *(Đề thi vào lớp 10 TP. Hồ Chí Minh 2006)*
3. Tứ giác $ABCD$ ngoại tiếp một đường tròn với các tiếp điểm trên $AB, BC, CD, DA$ lần lượt là $M, N, P, Q$. Chứng minh bốn đường thẳng $AC, BD, MP, NQ$ đồng quy.
4. Từ $A$ ngoài $(O)$ vẽ hai tiếp tuyến $AB, AC$ và cát tuyến $AMN$ ($M$ nằm giữa $A$ và $N$). Qua $M$ kẻ đường vuông góc với $OB$ cắt $BC, BN$ tại $D, E$. Chứng minh $DM = DE$.
5. Tứ giác nội tiếp $ABCD$ có $M = AB \cap CD$, $N = AD \cap BC$, $P = AC \cap BD$. Chứng minh $OP \perp MN$.
6. Tứ giác $ABCD$ nội tiếp $(O)$, $P = AD \cap BC$, $Q = AB \cap DC$. Từ $Q$ vẽ hai tiếp tuyến $QE, QF$ tới $(O)$. Chứng minh $P, E, F$ thẳng hàng.
7. Cho sáu điểm phân biệt $A, B, C, D, E, F$ theo thứ tự trên $(O)$. Biết hai tiếp tuyến tại $A, D$ và hai đường thẳng $BF, CE$ đồng quy. Chứng minh $AD, BC, EF$ đôi một song song hoặc đồng quy.
8. Tứ giác $ABCD$ ngoại tiếp $(O)$ với các tiếp điểm $G, H, K, L$ trên $AB, BC, CD, DA$. Gọi $E = AB \cap CD$, $F = AD \cap BC$, $P = GK \cap HL$. Chứng minh $OP \perp EF$.
