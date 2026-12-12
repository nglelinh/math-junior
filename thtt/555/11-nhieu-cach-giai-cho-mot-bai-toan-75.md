---
layout: thtt_article
title: "Nhiều cách giải cho một bài toán — Giải bài toán 75 & Đề bài toán 77"
slug: "11-nhieu-cach-giai-cho-mot-bai-toan-75"
section: "Nhiều cách giải cho một bài toán"
author: "Võ Mộng Trinh – Lê Mai – Ngô Văn Thái"
issue: 555
month: 9
year: 2023
magazine_pages: "44–45"
pages: "44–45"
lang: vi
permalink: /thtt/555/11-nhieu-cach-giai-cho-mot-bai-toan-75/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/555/photos/sec-nhieu-cach-giai.webp' | relative_url }}" alt="Chuyên mục Nhiều cách giải cho một bài toán">
</figure>

**BÀI TOÁN 75.** *Cho tam giác $ABC$ vuông tại $A$, đường cao $AH$, điểm $D$ đối xứng với $A$ qua $B$. Đường thẳng đi qua $A$ và vuông góc với $DH$ cắt $BC$ ở $I$. Chứng minh rằng $IH = IC$.*

## Lời giải *(Võ Mộng Trinh — GV THCS Cát Minh, Phù Cát, Bình Định)*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/555/figures/fig-11-1.svg' | relative_url }}" alt="Hình vẽ Bài toán 75 — Cách 1">
</figure>

**Cách 1.** Gọi $K$ là trung điểm của $AH$ ta có $BK \parallel DH \Rightarrow BK \perp AI$. $\triangle ABI$ có $BK \perp AI,\ AH \perp BI$ suy ra $K$ là trực tâm, do đó $IK \perp AB \Rightarrow IK \parallel AC$. $\triangle AHC$ có $K$ là trung điểm $AH$ mà $IK \parallel AC$ dẫn đến $I$ là trung điểm $HC$.

**Cách 2.** Lấy $L$ đối xứng với $H$ qua $B$ ta có $AHDL$ là hình bình hành $\Rightarrow LA \parallel DH \Rightarrow LA \perp AI$. Áp dụng hệ thức lượng vào các tam giác vuông $ABC$ và $ALI$, ta có $HA^2 = HB \cdot HC$ và $HA^2 = HL \cdot HI$. Suy ra $HL \cdot HI = HB \cdot HC$. Do $HL = 2HB$ dẫn đến $2HB \cdot HI = HB \cdot HC \Rightarrow HC = 2HI \Rightarrow IH = IC$.

**Cách 3.** Gọi $E$ là giao điểm của $DH$ và $AI$. $\triangle AED$ vuông tại $E$ có $EB$ là trung tuyến ứng với cạnh huyền nên $BE = BD = BA$. Suy ra $BE^2 = BA^2 = BH \cdot BC \Rightarrow \dfrac{BE}{BH} = \dfrac{BC}{BE} \Rightarrow \triangle BEH \sim \triangle BCE$ (c.g.c) $\Rightarrow \widehat{ECB} = \widehat{HEB} = \widehat{HDB}$ (1). Ta có $\widehat{CAI} = \widehat{HDB}$ (cùng phụ với $\widehat{EAD}$) (2). Từ (1) và (2) suy ra $\widehat{ECI} = \widehat{CAI} \Rightarrow \triangle EIC \sim \triangle CIA$ (g.g) $\Rightarrow IC^2 = IE \cdot IA$ (3). Mặt khác $\triangle AHI$ vuông tại $H$ có $HE$ là đường cao nên $IH^2 = IE \cdot IA$ (4). Từ (3) và (4) suy ra $IH = IC$.

**Cách 4.** Ta có $BA^2 = BH \cdot BC \Rightarrow BD^2 = BH \cdot BC \Rightarrow \triangle BDH \sim \triangle BCD \Rightarrow \widehat{BDH} = \widehat{BCD}$. Mà $\widehat{BDH} = \widehat{CAI}$, suy ra $\widehat{BCD} = \widehat{CAI}$. Theo tính chất góc ngoài tam giác, $\widehat{AIH} = \widehat{ICA} + \widehat{CAI} = \widehat{ICA} + \widehat{BCD} = \widehat{ACD} \Rightarrow \triangle AHI \sim \triangle DAC \Rightarrow \dfrac{HI}{HA} = \dfrac{AC}{AD} = \dfrac{AC}{2AB} = \dfrac{1}{2}\cdot\dfrac{HC}{HA} \Rightarrow HC = 2HI \Rightarrow IH = IC$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/555/figures/fig-11-2.svg' | relative_url }}" alt="Hình vẽ Bài toán 75 — Cách 5 và 7">
</figure>

**Cách 5.** Qua $I$ kẻ đường thẳng vuông góc với $CH$ cắt $AC$ tại $K$. Vì tứ giác $ABIK$ nội tiếp nên $\widehat{KBI} = \widehat{KAI}$. Theo Cách 3 ta có $\widehat{BCD} = \widehat{KAI}$, do đó $\widehat{BCD} = \widehat{KBI} = \widehat{KBC} \Rightarrow BK \parallel CD \Rightarrow KA = KC$. Tam giác $AHC$ có $KA = KC$ và $KI \parallel AH \Rightarrow IH = IC$.

**Cách 6.** Gọi $P$ là trung điểm của $DH$. Ta có $\triangle PBH \sim \triangle IEH \sim \triangle IHA \Rightarrow \dfrac{HP}{AI} = \dfrac{PB}{HI} = \dfrac{1}{2}\cdot\dfrac{AH}{HI} \Rightarrow \dfrac{HD}{AI} = \dfrac{HA}{HI} = \dfrac{AE}{HE} \Rightarrow HD \cdot HE = AE \cdot AI = AH^2 = HB \cdot HC$ (1). Ta lại có $HP \cdot HE = HB \cdot HI$ (2). Chia (1) cho (2) ta được $\dfrac{HC}{HI} = \dfrac{HD}{HP} = 2 \Rightarrow HC = 2HI \Rightarrow IH = IC$.

**Cách 7.** Ta có $\widehat{CAI} = \widehat{ADH}$ (cùng phụ $\widehat{DAI}$) và $\widehat{ACB} = \widehat{BAH}$ (cùng phụ $\widehat{HAC}$), nên $\triangle ICA \sim \triangle HAD$ (g.g). Kẻ trung tuyến $IK$ của $\triangle ICA$. Do $IK$ và $HB$ là hai trung tuyến tương ứng nên $\widehat{CIK} = \widehat{AHB} = 90^\circ$. $\triangle HAC$ có $AK = KC,\ KI \parallel AH$ nên suy ra $IH = IC$.

**Cách 8.** Lấy $K$ đối xứng với $A$ qua $H$ ta có $DK \perp HK \Rightarrow \triangle DKH \sim \triangle AEH \sim \triangle AHI \Rightarrow \dfrac{HD}{IA} = \dfrac{HK}{IH} = \dfrac{HA}{IH} \Rightarrow \dfrac{HD}{HA} = \dfrac{IA}{IH}$ (1). Mặt khác $\triangle ICA \sim \triangle HAD \Rightarrow \dfrac{HD}{HA} = \dfrac{IA}{IC}$ (2). Từ (1) và (2) suy ra $IH = IC$.

**Cách 9.** Lấy $K$ đối xứng với $A$ qua $I$ ta có $DK \parallel HI \Rightarrow \dfrac{IK}{HD} = \dfrac{IE}{HE} = \dfrac{IH}{AH}$ (1). Lại có $\widehat{AHE} = \widehat{HIE} \Rightarrow \widehat{AHD} = \widehat{HIK}$ (2). Từ (1) và (2) suy ra $\triangle AHD \sim \triangle HIK \Rightarrow \widehat{HKI} = \widehat{ADH} = \widehat{CAI} \Rightarrow \triangle HKI = \triangle CAI$ (g.c.g) $\Rightarrow IH = IC$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/555/figures/fig-11-3.svg' | relative_url }}" alt="Hình vẽ Bài toán 75 — Cách 10">
</figure>

**Cách 10.** Vẽ $DJ \parallel BC\ (J \in AC)$; $AH, AI$ cắt $DJ$ lần lượt tại $Q, K$. Vì $DE \perp AK,\ AQ \perp DJ$ nên $H$ là trực tâm $\triangle ADK$, suy ra $HK \perp AD \Rightarrow HK \parallel AC$ (1). Do $B$ là trung điểm $AD$ nên $H, C$ lần lượt là trung điểm $AQ, AJ$; mà $HK \parallel AC$ dẫn đến $K$ là trung điểm $QJ$. Kết hợp $C$ là trung điểm $AJ$ suy ra $KC \parallel AH$ (2). Từ (1) và (2) suy ra $AHKC$ là hình bình hành, suy ra $I$ là trung điểm $HC$.

*Nhận xét (Lê Mai, Hà Nội):* Kỳ này các bạn Nguyễn Văn Lâm, Thái Bá Nhân (9A, THCS Lý Nhật Quang, Đô Lương, Nghệ An) và thầy Nguyễn Văn Cảnh (GV THCS Long Hậu, Cần Giuộc, Long An) cũng đóng góp nhiều cách giải tương tự.

## ĐỀ BÀI TOÁN 77

**BÀI TOÁN 77.** *Cho ba số thực dương $a, b, c$ và các số thực không âm $\alpha, \beta$. Chứng minh rằng:*
$$\frac{a^\alpha}{b^\beta + c^\beta} + \frac{b^\alpha}{c^\beta + a^\beta} + \frac{c^\alpha}{a^\beta + b^\beta} \ge \frac{3(a^\alpha + b^\alpha + c^\alpha)}{2(a^\beta + b^\beta + c^\beta)}.$$
*Ngô Văn Thái (Thái Bình)*
