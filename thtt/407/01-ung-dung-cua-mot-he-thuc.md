---
layout: thtt_article
title: "Ứng dụng của một hệ thức"
slug: "01-ung-dung-cua-mot-he-thuc"
section: "Dành cho Trung học cơ sở"
author: "Nguyễn Thanh Hải (GV THCS Nam Cường, Nam Trực, Nam Định)"
issue: 407
month: "05"
year: 2011
magazine_pages: "1–2, 10"
pages: "1–2, 10"
lang: vi
permalink: /thtt/407/01-ung-dung-cua-mot-he-thuc/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/407/photos/header-thcs.webp' | relative_url }}" alt="Dành cho Trung học cơ sở">
</figure>

**Chúng ta bắt đầu từ hai bài toán sau**

**Bài toán 1.** *Cho đường tròn $(O; R)$ và điểm $A$ nằm ngoài đường tròn. Kẻ tiếp tuyến $AB$ ($B$ là tiếp điểm) và các cát tuyến $ACD$, $AEF$ với đường tròn. Chứng minh rằng*

$$AB^2 = AC \cdot AD = AE \cdot AF = AO^2 - R^2 \qquad (*)$$

**Bài toán 2.** *Cho đường tròn $(O; R)$ và một điểm $A$ nằm trong đường tròn ($A \not\equiv O$). Qua $A$ kẻ hai dây cung $CD$ và $EF$. Chứng minh rằng*

$$AC \cdot AD = AE \cdot AF = R^2 - OA^2 \qquad (**)$$

Các hệ thức $(*)$ và $(**)$ được gọi là *hệ thức lượng trong đường tròn*. Bạn đọc có thể chứng minh chúng bằng kiến thức của tam giác đồng dạng. Vận dụng hệ thức lượng đó ta sẽ giải quyết được nhiều bài toán về chứng minh đẳng thức và bất đẳng thức trong đường tròn. Sau đây là một số thí dụ minh họa.

---

### Thí dụ 1

*Cho tam giác $ABC$ với $I, J$ lần lượt là tâm đường tròn nội tiếp, tâm đường tròn bàng tiếp góc $A$. Chứng minh rằng $AI \cdot AJ = AB \cdot AC$.*

**Lời giải.** (h. 1).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/407/figures/01-hinh-1.svg' | relative_url }}" alt="Hình 1 — Tâm nội tiếp I và tâm bàng tiếp J của tam giác ABC">
  <figcaption>Hình 1</figcaption>
</figure>

Ta có $\widehat{IBJ} = \widehat{ICJ} = 90^\circ$. Suy ra tứ giác $IBJC$ nội tiếp đường tròn đường kính $IJ$, tâm $O$ (trung điểm của $IJ$). Trên tia $AB$ lấy điểm $D$ sao cho $AD = AC$.

Tam giác $ACD$ cân tại $A$ nên $AJ$ là trung trực của đoạn $CD$, suy ra $OD = OC$. Vậy $D$ thuộc đường tròn $(O)$.

Áp dụng hệ thức $(*)$, ta có $AI \cdot AJ = AD \cdot AB$, mà $AD = AC$ nên $AI \cdot AJ = AB \cdot AC$ (đpcm). $\blacksquare$

### Thí dụ 2

*Cho tứ giác $ABCD$. Các đường thẳng $AD, BC$ và $AB, CD$ lần lượt cắt nhau tại $E$ và $F$. Chứng minh rằng điều kiện cần và đủ để tứ giác $ABCD$ nội tiếp đường tròn là*

$$EA \cdot ED + FA \cdot FB = EF^2.$$

**Lời giải.** (h. 2).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/407/figures/01-hinh-2.svg' | relative_url }}" alt="Hình 2 — Điều kiện cần và đủ để tứ giác ABCD nội tiếp">
  <figcaption>Hình 2</figcaption>
</figure>

Giả sử đường tròn ngoại tiếp tam giác $ABE$ cắt $EF$ tại $M$, đường tròn ngoại tiếp tam giác $ADF$ cắt $EF$ tại $N$. Áp dụng hệ thức $(*)$ với hai cát tuyến $EAD; ENF$ và hai cát tuyến $FAB; FMN$ ta có

$$EA \cdot ED = EN \cdot EF \qquad (1)$$

$$FA \cdot FB = FM \cdot EF \qquad (2)$$

Từ $(1)$ và $(2)$ có

$$EA \cdot ED + FA \cdot FB = EF(EN + FM) \qquad (3)$$

Giả sử tứ giác $ABCD$ nội tiếp, ta có $\widehat{ABC} = \widehat{ADF}$ (cùng bù với góc $\widehat{ADC}$), mà $\widehat{ABC} = \widehat{AME}$ (cùng bù với góc $\widehat{ABE}$) nên $\widehat{AME} = \widehat{ADF}$. Suy ra, tứ giác $AMFD$ nội tiếp, chứng tỏ $M \equiv N$.

Từ $(3)$ suy ra

$$EA \cdot ED + FA \cdot FB = EF^2 \qquad (4)$$

Ngược lại, giả sử có $(4)$, kết hợp với $(3)$, suy ra $EF = EN + FM$. Chứng tỏ $M \equiv N$.

Từ đó $\widehat{AME} = \widehat{ABC}$ và $\widehat{AME} = \widehat{ADF}$, suy ra $\widehat{ADF} = \widehat{ABC}$ nên $\widehat{ADC} + \widehat{ABC} = 180^\circ$ hay tứ giác $ABCD$ nội tiếp đường tròn. $\blacksquare$

### Thí dụ 3

*Từ một điểm $M$ nằm ngoài đường tròn $(O; R)$ vẽ hai tiếp tuyến $MA, MB$ ($A, B$ là các tiếp điểm) và một cát tuyến qua $M$ cắt đường tròn tại $C, D$ ($C$ nằm giữa $M$ và $D$). Gọi $E$ là giao điểm của $AB$ với $OM$. Khi cung $CAD$ nhỏ hơn cung $CBD$. Chứng minh rằng $\widehat{DEC} = 2\widehat{DBC}$.*

**Lời giải.** (h. 3).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/407/figures/01-hinh-3.svg' | relative_url }}" alt="Hình 3 — Hai tiếp tuyến MA, MB và cát tuyến MCD">
  <figcaption>Hình 3</figcaption>
</figure>

Áp dụng hệ thức $(*)$ ta có $MB^2 = MC \cdot MD$.

Trong tam giác vuông $OBM$ có $BE$ là đường cao nên $MB^2 = ME \cdot MO \Rightarrow MC \cdot MD = ME \cdot MO$.

Suy ra $\triangle MEC \sim \triangle MDO$ (c.g.c) $\Rightarrow \widehat{MEC} = \widehat{MDO} \Rightarrow$ tứ giác $CDOE$ nội tiếp $\Rightarrow \widehat{DOC} = \widehat{DEC}$.

Mà $\widehat{DOC} = 2\widehat{DBC}$ (cùng chắn cung $DC$ của đường tròn $(O)$) nên $\widehat{DEC} = 2\widehat{DBC}$. $\blacksquare$

### Thí dụ 4

*Cho tam giác $ABC$ với hai đường phân giác trong và ngoài của góc $BAC$ lần lượt là $AD$ và $AE$. Chứng minh rằng*

$$AB \cdot AC = DB \cdot DC + AD^2 = EB \cdot EC - AE^2.$$

**Lời giải.** (h. 4).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/407/figures/01-hinh-4.svg' | relative_url }}" alt="Hình 4 — Đường phân giác trong AD và phân giác ngoài AE">
  <figcaption>Hình 4</figcaption>
</figure>

Giả sử $O$ là tâm của đường tròn ngoại tiếp tam giác $ABC$. Tia $AD$ cắt đường tròn ở $M$ (điểm chính giữa cung $BC$). Tia đối của tia $AE$ cắt đường tròn tại $N$. Dễ thấy $\widehat{MAN} = 90^\circ$ nên $MN$ là đường kính của đường tròn $(O)$. Suy ra $MN \perp BC$.

Xét hai tam giác $AMB$ và $ADC$ có $\widehat{A_1} = \widehat{A_2}$ (gt), $\widehat{AMB} = \widehat{ACD}$ (góc nội tiếp cùng chắn cung $AB$), suy ra $\triangle AMB \sim \triangle ACD$ (g.g) nên

$$\frac{AB}{AD} = \frac{AM}{AC} \Rightarrow AB \cdot AC = AM \cdot AD$$

hay $AB \cdot AC = (AD + DM) \cdot AD = AD^2 + DM \cdot AD$.

Áp dụng hệ thức $(**)$ với hai dây cung $AM$ và $BC$ ta có $DM \cdot AD = DB \cdot DC$. Do đó

$$AB \cdot AC = DB \cdot DC + AD^2 \qquad (1)$$

Hai tam giác $ANB$ và $ACE$ có $\widehat{A_3} = \widehat{A_4}$ (cùng phụ với hai góc bằng nhau $\widehat{A_1} = \widehat{A_2}$); $\widehat{ABN} = \widehat{AEC}$ ($= \widehat{AMN}$), suy ra $\triangle ANB \sim \triangle ACE$ (g.g) nên

$$\frac{AB}{AE} = \frac{AN}{AC} \Rightarrow AB \cdot AC = AN \cdot AE = (EN - EA) \cdot AE \Rightarrow AB \cdot AC = EN \cdot AE - AE^2.$$

Áp dụng hệ thức $(*)$ với hai cát tuyến $EAN$ và $ECB$ ta có $EN \cdot AE = EB \cdot EC$, do đó

$$AB \cdot AC = EB \cdot EC - AE^2 \qquad (2)$$

Kết hợp $(1)$ và $(2)$ ta có đpcm. $\blacksquare$

### Thí dụ 5

*Cho tam giác $ABC$ nội tiếp đường tròn $(O; R)$. Gọi $I$ là tâm và $r$ là bán kính đường tròn nội tiếp, $J$ là tâm và $r_a$ là bán kính đường tròn bàng tiếp góc $A$ của tam giác $ABC$. Chứng minh rằng $OI^2 = R^2 - 2Rr$ và $OJ^2 = R^2 + 2Rr_a$.*

**Lời giải.** (h. 5).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/407/figures/01-hinh-5.svg' | relative_url }}" alt="Hình 5 — Hệ thức Euler cho OI và OJ">
  <figcaption>Hình 5</figcaption>
</figure>

Theo thí dụ 1, ta có tứ giác $IBJC$ nội tiếp đường tròn đường kính $IJ$, tâm $M$ là trung điểm của $IJ$ đồng thời là điểm chính giữa của cung nhỏ $BC$ của đường tròn $(O)$ nên $MB = MI = MJ$.

Gọi $D$ và $E$ lần lượt là hình chiếu vuông góc của $I$ và $J$ xuống đường thẳng $AB$, còn $MN$ là đường kính của đường tròn $(O)$.

Xét hai tam giác vuông $IAD$ và $MNB$ có $\widehat{A_1} = \widehat{N}$ (góc nội tiếp cùng chắn cung $MB$) nên đồng dạng, suy ra

$$\frac{IA}{MN} = \frac{ID}{MB} \Leftrightarrow IA \cdot MB = IA \cdot MI = ID \cdot MN = 2Rr.$$

Áp dụng hệ thức $(**)$ đối với dây cung $AIM$ ta có $IA \cdot IM = R^2 - OI^2$, suy ra $R^2 - OI^2 = 2Rr$ hay $OI^2 = R^2 - 2Rr$.

Tương tự, hai tam giác vuông $JAE$ và $MNB$ đồng dạng nên ta có

$$\frac{JA}{MN} = \frac{JE}{MB} \text{ hay } \frac{JA}{MN} = \frac{JE}{MJ} \Leftrightarrow JA \cdot MJ = JE \cdot MN = 2R \cdot r_a.$$

Áp dụng hệ thức $(*)$ đối với cát tuyến $JMA$, ta có $JA \cdot JM = OJ^2 - R^2$. Từ đó, suy ra

$$OJ^2 - R^2 = 2R \cdot r_a \Leftrightarrow OJ^2 = R^2 + 2R \cdot r_a. \quad \blacksquare$$

### Bài tập tự luyện

Cuối cùng, mời bạn đọc tự luyện thông qua các bài toán sau.

1. Cho tam giác $ABC$ (các góc $B, C$ đều nhọn), các đường cao $BD, CE$ cắt nhau tại $H$. Chứng minh rằng $BH \cdot BD + CH \cdot CE = BC^2$.
2. Cho $M$ là một điểm tùy ý thuộc đường thẳng cố định $d$ nằm ngoài đường tròn $(O; R)$. Từ $M$ kẻ hai tiếp tuyến $MP$ và $MQ$ với đường tròn $(O)$ trong đó $P, Q$ là các tiếp điểm. Hạ $OH$ vuông góc với đường thẳng $d$. Dây cung $PQ$ cắt $OH$ ở $I$, cắt $OM$ ở $K$. Chứng minh rằng:
   a) $OI \cdot OH = OK \cdot OM = R^2$.
   b) Khi $M$ thay đổi trên đường thẳng $d$ thì vị trí của điểm $I$ luôn luôn cố định.
3. Cho đường tròn $(O)$ đường kính $AB$. Vẽ đường tròn tâm $A$ cắt đường tròn $(O)$ ở $C$ và $D$. Kẻ dây $BN$ của đường tròn $(O)$, cắt đường tròn $(A)$ tại điểm $E$ ở bên trong đường tròn $(O)$. Chứng minh rằng $NE^2 = NC \cdot ND$.
