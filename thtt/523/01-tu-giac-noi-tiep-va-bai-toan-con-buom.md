---
layout: thtt_article
title: "Tứ giác nội tiếp và bài toán con bướm"
slug: "01-tu-giac-noi-tiep-va-bai-toan-con-buom"
section: "Dành cho Trung học cơ sở"
author: "Lê Bá Hoàng (Phòng GD&ĐT thị xã Hồng Lĩnh, Hà Tĩnh)"
issue: 523
month: 1
year: 2021
magazine_pages: "1–4"
pages: "1–4"
lang: vi
permalink: /thtt/523/01-tu-giac-noi-tiep-va-bai-toan-con-buom/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/523/photos/sec-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho Trung học cơ sở">
</figure>

Ở chương trình THCS, việc khai thác và vận dụng các tính chất cơ bản trong giải toán là hết sức quan trọng. Qua đó nâng cao năng lực, tư duy giải toán, nhất là năng lực giải toán hình học. Bài viết này tôi muốn giới thiệu với bạn đọc vận dụng tính chất cơ bản của tứ giác nội tiếp để chứng minh bài toán con bướm và một số ứng dụng của bài toán con bướm cho học sinh THCS.

## I. Khái niệm và các tính chất của tứ giác nội tiếp

**1. Định nghĩa.** Tứ giác nội tiếp đường tròn là tứ giác có $4$ đỉnh cùng thuộc một đường tròn. Tứ giác nội tiếp đường tròn gọi tắt là tứ giác nội tiếp.

**2. Các tính chất và dấu hiệu cơ bản của tứ giác nội tiếp**

**Tính chất 1.** Tứ giác nội tiếp khi và chỉ khi tổng hai góc đối bằng $180^\circ$.

Tứ giác $ABCD$ nội tiếp $\Leftrightarrow \widehat{A} + \widehat{C} = \widehat{B} + \widehat{D} = 180^\circ$ (h.1).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/523/figures/fig-01-1.svg' | relative_url }}" alt="Hình 1: Tứ giác nội tiếp ABCD có hai đường chéo cắt nhau tại I">
  <figcaption>Hình 1</figcaption>
</figure>

**Tính chất 2.** Tứ giác nội tiếp khi và chỉ khi hai đỉnh liên tiếp cùng nhìn cạnh không chứa hai đỉnh đó các góc bằng nhau.

Tứ giác $ABCD$ nội tiếp $\Leftrightarrow \widehat{A}_1 = \widehat{D}_1$ hoặc $\widehat{B}_1 = \widehat{C}_1$ hoặc $\widehat{A}_2 = \widehat{B}_2$ hoặc $\widehat{D}_2 = \widehat{C}_2$ (h.1).

**Tính chất 3.** Tứ giác $ABCD$ có $I$ là giao điểm hai đường chéo, khi đó tứ giác $ABCD$ nội tiếp khi và chỉ khi $IA \cdot IC = IB \cdot ID$ (h.1).

**Tính chất 4.** Nếu tứ giác $ABCD$ có $AB$ và $CD$ cắt nhau tại $M$ thì $ABCD$ là tứ giác nội tiếp khi và chỉ khi $MA \cdot MB = MC \cdot MD$ (h.2).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/523/figures/fig-01-2.svg' | relative_url }}" alt="Hình 2: Tứ giác nội tiếp ABCD với AB cắt CD tại M">
  <figcaption>Hình 2</figcaption>
</figure>

## II. Bài toán con bướm

*Cho đường tròn tâm $O$ và dây cung $AB$ không đi qua tâm $O$. Gọi $I$ là trung điểm của dây cung $AB$, qua $I$ kẻ hai dây cung tùy ý $DE$ và $CF$ của đường tròn $(O)$. Gọi $M, N$ theo thứ tự là giao điểm của các dây $CD$ và $EF$ với $AB$. Chứng minh $IM = IN$.*

**Chứng minh.**

**Trường hợp 1** (h.3): $C$ và $E$ thuộc cung nhỏ $AB$ của đường tròn $(O)$.

Vẽ đường tròn ngoại tiếp các tam giác $FEI$ và $CDI$ lần lượt cắt đường thẳng $AB$ tại các điểm thứ $2$ là $S$ và $R$. Gọi $K$ là giao điểm của đường tròn $(O)$ với $FS$ ($K$ khác $F$).

Theo định nghĩa ta thấy các tứ giác $DCEF$, $FIES$, $DICR$, $CDKF$ nội tiếp nên suy ra:
$$\widehat{R}_1 = \widehat{C}_1 = \widehat{E}_1 = \widehat{S}_1 = \widehat{K}_1.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/523/figures/fig-01-3.svg' | relative_url }}" alt="Hình 3: Chứng minh bài toán con bướm trường hợp 1">
  <figcaption>Hình 3</figcaption>
</figure>

Do $\widehat{S}_1 = \widehat{K}_1$ nên $DK \parallel AB$; $DK \parallel RS$, suy ra các tứ giác $DKSR$, $DKBA$ là hình thang cân, từ đây ta suy ra $\triangle ADR = \triangle BKS$ (c.g.c) nên $AR = BS$.

Áp dụng tính chất 3 của các tứ giác $DICR$, $ADBC$ nội tiếp ta có:
$$MD \cdot MC = RM \cdot MI \quad (1)$$
$$AM \cdot MB = MD \cdot MC \quad (2).$$

Từ (1) và (2) ta suy ra:
$$RM \cdot MI = AM \cdot MB$$
$$\Leftrightarrow (AR + AM) \cdot MI = AM \cdot (MI + IB)$$
$$\Leftrightarrow AR \cdot MI = AM \cdot IB \Rightarrow AR = \frac{AM \cdot BI}{MI} \quad (*).$$

Chứng minh tương tự ta cũng có:
$$BS = \frac{BN \cdot AI}{NI} \quad (**).$$

Do $AR = BS$ nên từ $(*)$ và $(**)$ ta suy ra:
$$\frac{AM \cdot BI}{MI} = \frac{BN \cdot AI}{NI} \quad (***).$$

Mặt khác do $I$ là trung điểm của $AB$ nên $AI = BI$, nên từ $(***)$ ta suy ra:
$$\frac{AM}{MI} = \frac{BN}{NI} \Rightarrow \frac{MI}{MA + MI} = \frac{IN}{NI + NB} \Rightarrow \frac{MI}{AI} = \frac{IN}{IB} \Rightarrow IM = IN \quad (\text{vì } AI = BI).$$

**Trường hợp 2:** $C$ và $D$ thuộc cung nhỏ $AB$ của đường tròn $(O)$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/523/figures/fig-01-4.svg' | relative_url }}" alt="Hình 4: Chứng minh bài toán con bướm trường hợp 2">
  <figcaption>Hình 4</figcaption>
</figure>

Xét $CD$ và $EF$ không song song với $AB$ (h.4).

Kẻ $OH \perp CD$; $OK \perp FE$, vì $I$ là trung điểm của dây $AB$ của đường tròn $(O)$ nên $OI \perp AB$.

Khi đó, dễ thấy các tứ giác $OINK$, $OIHM$ nội tiếp suy ra: $\widehat{K}_1 = \widehat{O}_1 = \widehat{ION}$ (1) (cùng chắn cung $\widehat{NI}$) và $\widehat{H}_1 = \widehat{IOM}$ (2) (cùng phụ với $\widehat{IHM}$). Do $4$ điểm $C, D, F, E$ thuộc đường tròn $(O)$ và $DE, CF$ cắt nhau tại $I$ nên ta có: $\triangle ICD \sim \triangle IEF$ (g.g), mà $H$ và $K$ theo thứ tự là trung điểm của $CD$ và $EF$ suy ra: $\triangle ICH \sim \triangle IEK$ (c.g.c) $\Rightarrow \widehat{H}_1 = \widehat{K}_1$ (3).

Từ (1), (2) và (3) suy ra: $\widehat{ION} = \widehat{IOM}$, mà $OI \perp AB \Rightarrow OI \perp MN \Rightarrow OM = ON$ (nên $IM = IN$).

*Nhận xét.* Vận dụng cách chứng minh ở trường hợp 2 ta cũng chứng minh được trường hợp 1 (h.5). Bài toán con bướm có nhiều cách chứng minh, ở đây tác giả chỉ nêu phương pháp sử dụng tính chất cơ bản của tứ giác nội tiếp nhằm đưa ra cách chứng minh gọn, dễ hiểu cho người học.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/523/figures/fig-01-5.svg' | relative_url }}" alt="Hình 5: Chứng minh trường hợp 1 bằng cách kẻ đường vuông góc từ O">
  <figcaption>Hình 5</figcaption>
</figure>

## III. Ứng dụng của bài toán con bướm

**Thí dụ 1.** *Cho đường tròn $(O)$, có $M$ là trung điểm của dây $PQ$. Gọi $AB$ và $CD$ là hai dây qua $M$ của đường tròn $(O)$. Gọi $H, K$ lần lượt là giao điểm của $PQ$ với $AC$ và $BD$. Chứng minh $HC \cdot HA = KD \cdot KB$.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/523/figures/fig-01-6.svg' | relative_url }}" alt="Hình 6: Minh họa Thí dụ 1">
  <figcaption>Hình 6</figcaption>
</figure>

Theo bài toán con bướm ta có $MH = MK$ suy ra $HP = KQ$, $HQ = KP$ nên $HP \cdot HQ = KQ \cdot KP$, mà $HC \cdot HA = HP \cdot HQ$; $KQ \cdot KP = KD \cdot KB$, do đó $HC \cdot HA = KD \cdot KB$.

**Thí dụ 2.** *Cho tứ giác $ABCD$ nội tiếp đường tròn $(O)$, điểm $E$ di chuyển trên cung $AB$. Gọi $M$ và $N$ theo thứ tự là giao điểm của $ED, EC$ với $AB$.*
- *a) Chứng minh rằng đường tròn ngoại tiếp tam giác $EMC$ cắt đường thẳng $AB$ tại một điểm cố định.*
- *b) Đặt $AM = a$; $MN = b$; $NB = c$; chứng minh rằng $\dfrac{ac}{b}$ không đổi.*

**Lời giải** (h.7).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/523/figures/fig-01-7.svg' | relative_url }}" alt="Hình 7: Minh họa Thí dụ 2">
  <figcaption>Hình 7</figcaption>
</figure>

a) Gọi $K$ là giao điểm của đường tròn ngoại tiếp $\triangle EMC$ và $AB$. Do tứ giác $MEKC$ nội tiếp nên $\widehat{E}_1 = \widehat{K}_1$ (cùng chắn cung $MC$).

Mặt khác tứ giác $ABCD$ nội tiếp đường tròn $(O)$, $E$ thuộc cung $AB$ (không chứa điểm $C, D$) suy ra: $\widehat{E}_1 = \dfrac{1}{2}\text{sđ}\;\widehat{CD}$ không đổi, do đó $\widehat{K}_1$ không đổi hay $\widehat{BKC}$ không đổi, mà $K$ thuộc đường thẳng $AB$ cố định, $B, C$ cố định nên $K$ là điểm cố định.

b) Ta có tứ giác $MEKC$ nội tiếp nên suy ra: $MN \cdot NK = EN \cdot CN$ hay $b(c + BK) = EN \cdot CN$ (1).

Tứ giác $AEBC$ nội tiếp nên: $AN \cdot NB = EN \cdot CN$ hay $(a + b) \cdot c = EN \cdot CN$ (2). Từ (1) và (2) suy ra:
$$b(c + BK) = c(a + b) \Leftrightarrow bc + b \cdot BK = ac + cb \Leftrightarrow b \cdot BK = ac \Leftrightarrow \frac{ac}{b} = BK \quad (\text{không đổi, vì } B, K \text{ cố định}).$$

**Thí dụ 3 (Bài toán Napoleon).** *Cho đường tròn tâm $(O)$ và dây $AB$, các điểm $C$ và $E$ thuộc cung $AB$ ($C$ thuộc cung $AE$). Vẽ các dây $CD, EF$ đi qua điểm $I$ của dây $AB$. Gọi $M$ và $N$ theo thứ tự là giao điểm của $CF, ED$ với $AB$. Chứng minh rằng*
$$\frac{1}{AI} + \frac{1}{IN} = \frac{1}{BI} + \frac{1}{IM}.$$

**Lời giải** (h.8).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/523/figures/fig-01-8.svg' | relative_url }}" alt="Hình 8: Minh họa Bài toán Napoleon (Thí dụ 3)">
  <figcaption>Hình 8</figcaption>
</figure>

Vẽ đường tròn ngoại tiếp các tam giác $ICF$ và $IDE$ cắt $AB$ theo thứ tự tại $R$ và $S$. Tương tự như cách chứng minh định lý con bướm ta suy ra:
$$\frac{AM \cdot BI}{MI} = \frac{BN \cdot AI}{NI} \quad (= AR = BS)$$
$$\Leftrightarrow AM \cdot BI \cdot NI = MI \cdot BN \cdot AI$$
$$\Leftrightarrow AM \cdot BI \cdot NI = MI \cdot AI \cdot BN$$
$$\Leftrightarrow (AI - MI) \cdot BI \cdot NI = MI \cdot AI \cdot (BI - NI)$$
$$\Leftrightarrow AI \cdot BI \cdot NI - MI \cdot BI \cdot NI = MI \cdot AI \cdot BI - MI \cdot AI \cdot NI$$
$$\Leftrightarrow AI \cdot BI \cdot NI + MI \cdot AI \cdot NI = MI \cdot AI \cdot BI + MI \cdot BI \cdot NI$$
$$\Leftrightarrow AI \cdot NI(BI + MI) = MI \cdot BI(AI + NI)$$
$$\Leftrightarrow \frac{AI + NI}{AI \cdot IN} = \frac{BI + MI}{MI \cdot BI} \Leftrightarrow \frac{1}{AI} + \frac{1}{NI} = \frac{1}{BI} + \frac{1}{MI}.$$

**Thí dụ 4.** *Cho tam giác $ABC$ nhọn không cân nội tiếp đường tròn $(O)$ ($AB > AC$), đường cao $AD$, $H$ là trực tâm của tam giác. Gọi $E$ là điểm đối xứng với $B$ qua $D$, $M$ là giao điểm của $HE$ với $AC$. Chứng minh $\widehat{ODM} = 90^\circ$.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/523/figures/fig-01-9.svg' | relative_url }}" alt="Hình 9: Minh họa Thí dụ 4">
  <figcaption>Hình 9</figcaption>
</figure>

Gọi $K$ là giao điểm của $AD$ với đường tròn $(O)$ (h.9). Theo bài ra ta có: $\widehat{A}_1 = \widehat{B}_1$ (cùng phụ với $\widehat{ACB}$), $\widehat{B}_2 = \widehat{A}_1$ (cùng chắn cung $KC$). Do đó trong tam giác $BHK$ có $BD$ vừa là phân giác cũng là đường cao nên $HD = DK$, mà theo bài ra $BD = DE$, $HK \perp BE$ nên tứ giác $BHEK$ là hình thoi $\Rightarrow HE \parallel BK \Rightarrow \widehat{B}_2 = \widehat{MED}$ (so le trong).

Gọi $P, Q$ lần lượt là giao điểm của $DM$ với đường tròn $(O)$, $N$ là giao điểm của $DM$ với $BK$. Khi đó dễ có $\triangle DEM = \triangle DBN$ (g.c.g) $\Rightarrow DM = DN$. Áp dụng bài toán con bướm ta suy ra $MP = NQ$. Do đó $OD \perp PQ$ hay $OD \perp MN \Rightarrow \widehat{ODM} = 90^\circ$.

*Nhận xét.* Đối với bài toán trên ngoài cách sử dụng bài toán con bướm ta có thể sử dụng tính chất của tứ giác nội tiếp như sau:

Từ chứng minh trên ta thấy $\widehat{A}_1 = \widehat{MEC}$, suy ra tứ giác $AHCE$ nội tiếp và $HM = NK$.

Áp dụng tính chất của tứ giác nội tiếp ta suy ra:
$$QN \cdot (MN + MP) = BN \cdot NK = ME \cdot MH = AM \cdot MC = MP \cdot (MN + QN)$$
$$\Rightarrow QN \cdot (MN + MP) = MP \cdot (MN + QN)$$
$$\Rightarrow QN \cdot MN = PM \cdot MN \Rightarrow QN = MP.$$

## IV. Bài tập áp dụng

**Bài 1.** Cho tam giác nhọn $ABC$ có $H$ là trực tâm và $M$ là trung điểm của $BC$. Kẻ đường thẳng qua $H$ và vuông góc với $MH$ cắt các đoạn thẳng $AB, AC$ theo thứ tự tại $P$ và $Q$. Chứng minh $MP = MQ$.

**Bài 2.** Cho tam giác $ABC$ nội tiếp đường tròn $(O)$, $I$ là tâm đường tròn nội tiếp tam giác ($I$ khác $O$). Đường thẳng $BI, CI$ cắt đường tròn $(O)$ theo thứ tự tại $E, F$. Gọi $K, D$ lần lượt là giao điểm của $AI$ với $EF$ và $BC$. Biết $AB + AC = 2BC$. Chứng minh $IK = ID$.

**Bài 3.** Cho tam giác nhọn $ABC$ nội tiếp đường tròn tâm $O$, đường cao $CD$, $H$ là trực tâm. Đường thẳng đi qua $D$ và vuông góc với $OD$ cắt $BC$ tại $E$. Chứng minh $\widehat{DHE} = \widehat{ABC}$.

**Bài 4.** Cho tứ giác $ABCD$ nội tiếp đường tròn tâm $O$. Các đường chéo $AC$ và $BD$ cắt nhau tại $I$ ($I$ khác $O$). Qua $I$ kẻ đường thẳng vuông góc $OI$ cắt $AB$ và $CD$ lần lượt tại $M$ và $N$. Chứng minh $AB = CD$ khi và chỉ khi $BM = CN$.

**Bài 5.** Cho hai đường tròn $(O, R)$ và $(O', R)$ cắt nhau tại $A$ và $B$. Gọi $I$ là trung điểm của $AB$. Dây $CD$ của đường tròn tâm $O$ đi qua trung điểm $I$. Gọi $M$ là giao điểm của đoạn thẳng $CD$ với đường tròn tâm $O'$, $EF$ là dây qua $I$ của đường tròn tâm $O'$ và đoạn thẳng $EF$ cắt đường tròn tâm $O$ tại $N$. Chứng minh rằng: $AB, CN$ và $EM$ đồng quy.
