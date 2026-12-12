---
layout: thtt_article
title: "Nhiều cách giải cho một bài toán — Giải bài toán 46 & Đề bài toán 48"
slug: "10-nhieu-cach-giai-cho-mot-bai-toan-46"
section: "Nhiều cách giải cho một bài toán"
author: "Nguyễn Đức Tấn, Lê Mai & Dương Văn Sơn"
issue: 525
month: 3
year: 2021
magazine_pages: "44–45"
pages: "44–45"
lang: vi
permalink: /thtt/525/10-nhieu-cach-giai-cho-mot-bai-toan-46/
---

<figure class="thtt-fig thtt-sec-banner">
  <img src="{{ '/public/thtt/525/photos/sec-nhieu-cach-giai.webp' | relative_url }}" alt="Nhiều cách giải cho một bài toán">
</figure>

## Bài toán 46

*Cho tam giác $ABC$, đường trung tuyến $BM$ và đường phân giác $CN$ của tam giác $ABC$ cắt nhau tại $D$. Chứng minh rằng*
$$\frac{DC}{DN} - \frac{AC}{BC} = 1.$$

### Lời giải (Nguyễn Đức Tấn, TP. Hồ Chí Minh)

**Cách 1 (Hình 1).** Qua $N$ vẽ đường thẳng song song với $BM$ cắt $AC$ tại $E$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/525/figures/fig-10-1.svg' | relative_url }}" alt="Hình 1: Cách 1 kẻ NE song song BM">
  <figcaption>Hình 1</figcaption>
</figure>

Tam giác $ABM$ có $NE \parallel BM \Rightarrow \dfrac{AN}{BN} = \dfrac{AE}{ME}$; tam giác $CNE$ có $DM \parallel NE \Rightarrow \dfrac{DC}{DN} = \dfrac{MC}{ME} = \dfrac{AM}{ME}$.
Tam giác $ABC$ có $CN$ là đường phân giác $\Rightarrow \dfrac{AC}{BC} = \dfrac{AN}{BN}$.
Do đó $\dfrac{DC}{DN} - \dfrac{AC}{BC} = \dfrac{AM}{ME} - \dfrac{AE}{ME} = 1$.

**Cách 2 (Hình 2).** Qua $N$ vẽ đường thẳng song song với $AC$ cắt $BM$ tại $I$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/525/figures/fig-10-2.svg' | relative_url }}" alt="Hình 2: Cách 2 kẻ NI song song AC">
  <figcaption>Hình 2</figcaption>
</figure>

Tam giác $NDI$ có $CM \parallel NI \Rightarrow \dfrac{DC}{DN} = \dfrac{CM}{NI}$; tam giác $ABM$ có $NI \parallel AM \Rightarrow \dfrac{AM}{NI} = \dfrac{AB}{BN}$.
Tam giác $ABC$ có $CN$ là đường phân giác $\Rightarrow \dfrac{AC}{BC} = \dfrac{AN}{BN}$.
Do đó $\dfrac{DC}{DN} - \dfrac{AC}{BC} = \dfrac{AB}{BN} - \dfrac{AN}{BN} = 1$.

**Cách 3 (Hình 3).** Qua $A$ vẽ đường thẳng song song với $BM$ cắt $CN$ tại $K$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/525/figures/fig-10-3.svg' | relative_url }}" alt="Hình 3: Cách 3 kẻ AK song song BM">
  <figcaption>Hình 3</figcaption>
</figure>

Tam giác $CAK$ có $MD \parallel AK,\ AM = CM \Rightarrow DC = DK$; tam giác $ABC$ có $CN$ là đường phân giác $\Rightarrow \dfrac{AC}{BC} = \dfrac{AN}{BN}$; tam giác $NBD$ có $AK \parallel BD \Rightarrow \dfrac{AN}{BN} = \dfrac{KN}{DN}$.
Do đó $\dfrac{DC}{DN} - \dfrac{AC}{BC} = \dfrac{DK}{DN} - \dfrac{KN}{DN} = \dfrac{DN}{DN} = 1$.

**Cách 4 (Hình 4).** Qua $A$ vẽ đường thẳng song song với $CN$ cắt $BM$ tại $H$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/525/figures/fig-10-4.svg' | relative_url }}" alt="Hình 4: Cách 4 kẻ AH song song CN">
  <figcaption>Hình 4</figcaption>
</figure>

$\triangle MAH = \triangle MCD\ (\text{g.c.g}) \Rightarrow AH = DC$. Tam giác $ABH$ có $AH \parallel DN \Rightarrow \dfrac{AH}{DN} = \dfrac{AB}{BN}$.
Kết hợp $\dfrac{AC}{BC} = \dfrac{AN}{BN}$, ta có $\dfrac{DC}{DN} - \dfrac{AC}{BC} = \dfrac{AB}{BN} - \dfrac{AN}{BN} = \dfrac{BN}{BN} = 1$.

**Cách 5 (Hình 5).** Gọi $S$ là điểm đối xứng của $B$ qua $M$. Tứ giác $ABCS$ là hình bình hành nên $AB \parallel SC,\ AB = SC$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/525/figures/fig-10-5.svg' | relative_url }}" alt="Hình 5: Cách 5 dựng hình bình hành ABCS">
  <figcaption>Hình 5</figcaption>
</figure>

Tam giác $BDN$ có $SC \parallel BN \Rightarrow \dfrac{DC}{DN} = \dfrac{SC}{BN}$. Kết hợp $\dfrac{AC}{BC} = \dfrac{AN}{BN}$:
$$\frac{DC}{DN} - \frac{AC}{BC} = \frac{SC}{BN} - \frac{AN}{BN} = \frac{AB - AN}{BN} = 1.$$

**Cách 6 (Hình 6).** Qua $C$ vẽ đường thẳng song song với $BM$ cắt $AB$ tại $T$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/525/figures/fig-10-6.svg' | relative_url }}" alt="Hình 6: Cách 6 kẻ CT song song BM">
  <figcaption>Hình 6</figcaption>
</figure>

Tam giác $ATC$ có $BM \parallel TC,\ AM = CM \Rightarrow AB = TB$. Tam giác $NCT$ có $BD \parallel TC \Rightarrow \dfrac{DC}{DN} = \dfrac{TB}{BN} = \dfrac{AB}{BN}$.
Do đó $\dfrac{DC}{DN} - \dfrac{AC}{BC} = \dfrac{AB}{BN} - \dfrac{AN}{BN} = \dfrac{BN}{BN} = 1$.

**Cách 7 (Hình 7).** Ta có $\dfrac{DC}{DN} = \dfrac{S_{BCD}}{S_{BND}},\ \dfrac{AB}{BN} = \dfrac{S_{ABD}}{S_{BND}}$. Vì $AM = CM$ nên $S_{ADM} = S_{CDM},\ S_{ABM} = S_{BCM} \Rightarrow S_{ABD} = S_{BCD}$, suy ra $\dfrac{DC}{DN} = \dfrac{AB}{BN}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/525/figures/fig-10-7.svg' | relative_url }}" alt="Hình 7: Cách 7 sử dụng diện tích tam giác">
  <figcaption>Hình 7</figcaption>
</figure>

Do đó $\dfrac{DC}{DN} - \dfrac{AC}{BC} = \dfrac{AB}{BN} - \dfrac{AN}{BN} = 1$.

**Cách 8 (Hình 8).** Gọi $L = AD \cap BC$. Theo định lí Ceva cho $\triangle ABC$ có $AL, BM, CN$ đồng quy và $AM = CM$, ta có $\dfrac{AN}{BN} \cdot \dfrac{BL}{CL} \cdot \dfrac{CM}{AM} = 1 \Rightarrow \dfrac{AN}{BN} = \dfrac{CL}{BL} \Rightarrow NL \parallel AC$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/525/figures/fig-10-8.svg' | relative_url }}" alt="Hình 8: Cách 8 sử dụng định lý Ceva">
  <figcaption>Hình 8</figcaption>
</figure>

Do $AC \parallel NL$ nên $\dfrac{DC}{DN} = \dfrac{AC}{NL}$ và $\dfrac{AC}{NL} = \dfrac{AB}{BN}$. Suy ra $\dfrac{DC}{DN} - \dfrac{AC}{BC} = \dfrac{AB}{BN} - \dfrac{AN}{BN} = 1$.

**Cách 9 (Hình 9).** Áp dụng định lí Menelaus cho $\triangle ACN$ với cát tuyến $BMD$:
$$\frac{DC}{DN} \cdot \frac{BN}{AB} \cdot \frac{AM}{CM} = 1.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/525/figures/fig-10-9.svg' | relative_url }}" alt="Hình 9: Cách 9 sử dụng định lý Menelaus">
  <figcaption>Hình 9</figcaption>
</figure>

Mà $AM = CM$ nên $\dfrac{DC}{DN} = \dfrac{AB}{BN}$, từ đó $\dfrac{DC}{DN} - \dfrac{AC}{BC} = \dfrac{AB}{BN} - \dfrac{AN}{BN} = 1$.

*Nhận xét (Lê Mai, Hà Nội):* Hoan nghênh các bạn đã gửi nhiều cách giải tốt từ Hưng Yên, Thừa Thiên Huế, Bình Định và Đồng Tháp.

---

## Bài toán 48 *(Gửi lời giải trước ngày 30.4.2021)*

*Cho ba số thực không âm $x, y, z$ thỏa mãn $x + y + z = 1$. Chứng minh rằng*
$$\frac{1}{1 + x} + \frac{1}{1 + y} + \frac{1}{1 + z} \le \frac{5}{2}.$$

*Dương Văn Sơn (GV THPT Kim Liên, Nam Đàn, Nghệ An) giới thiệu*
