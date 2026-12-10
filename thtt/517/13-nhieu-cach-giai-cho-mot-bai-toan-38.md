---
layout: thtt_article
title: "Nhiều cách giải cho một bài toán — Bài toán 38 & Bài toán 40"
slug: "13-nhieu-cach-giai-cho-mot-bai-toan-38"
section: "Nhiều cách giải cho một bài toán"
author: "Đoàn Cát Nhơn – Lê Mai – Nguyễn Duy Thái"
issue: 517
month: 7
year: 2020
magazine_pages: "44–45"
lang: vi
permalink: /thtt/517/13-nhieu-cach-giai-cho-mot-bai-toan-38/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/517/photos/sec-nhieu-cach-giai.webp' | relative_url }}" alt="Chuyên mục Nhiều cách giải cho một bài toán">
</figure>

### Bài toán 38
*Cho tam giác $ABC$ nhọn có $AB = AC$, kẻ $BM$ vuông góc với $AC$. Chứng minh rằng:*
$$\frac{AM}{MC} + 1 = 2\left(\frac{AB}{BC}\right)^2.$$

**Lời giải.**

**Cách giải 1 (Biến đổi tương đương).**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/517/figures/fig-13-c1.svg' | relative_url }}" alt="Hình vẽ Cách giải 1 Bài toán 38">
</figure>

Ta có:
$$\frac{AM}{MC} + 1 = 2\left(\frac{AB}{BC}\right)^2 \Leftrightarrow \frac{AM + MC}{MC} = 2\left(\frac{AB}{BC}\right)^2 \Leftrightarrow \frac{AC}{MC} = 2\left(\frac{AB}{BC}\right)^2 \Leftrightarrow BC^2 = 2MC \cdot AC \quad (1).$$
Theo định lý Pythagore cho tam giác vuông $BMC$: $BC^2 = BM^2 + CM^2 = AB^2 - AM^2 + CM^2$. Khi đó:
$$(1) \Leftrightarrow AB^2 - AM^2 + MC^2 = 2MC(MA + MC) = 2AM \cdot MC + 2MC^2 \Leftrightarrow AB^2 = AM^2 + 2AM \cdot MC + MC^2 = AC^2.$$
Đẳng thức cuối luôn đúng vì $AB = AC$ nên ta có điều phải chứng minh.

---

**Cách giải 2.** Kẻ $AH$ vuông góc với $BC$ ($H$ nằm giữa $B, C$).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/517/figures/fig-13-c2.svg' | relative_url }}" alt="Hình vẽ Cách giải 2 Bài toán 38">
</figure>

Áp dụng tỉ số lượng giác trong các tam giác vuông $BMC$ và $AHC$ ta có:
$$\cos C = \frac{MC}{BC} = \frac{HC}{AC} \Rightarrow \frac{BC}{MC} = \frac{2AC}{BC} \quad (\text{vì } BC = 2HC)$$
$$\Rightarrow \frac{BC}{MC} \cdot \frac{AC}{BC} = \frac{2AB}{BC} \cdot \frac{AB}{BC} \Rightarrow \frac{AC}{MC} = 2\left(\frac{AB}{BC}\right)^2 \Rightarrow \frac{AM}{MC} + 1 = 2\left(\frac{AB}{BC}\right)^2 \quad (\text{đpcm}).$$

---

**Cách giải 3.** Xét hình vẽ ở cách 2. Vì tứ giác $AMHB$ nội tiếp nên
$$CM \cdot CA = CH \cdot CB \Rightarrow 2CM \cdot CA = BC^2 \quad \left(\text{vì } CH = \frac{CB}{2}\right) \Rightarrow \frac{CA}{CM} = 2\left(\frac{CA}{BC}\right)^2 \Rightarrow \frac{AM}{MC} + 1 = 2\left(\frac{AB}{BC}\right)^2 \quad (\text{đpcm}).$$

---

**Cách giải 4.** Gọi $N$ là trung điểm của $BC$, ta có $\triangle MNC \sim \triangle BAC$ (g.g) $\Rightarrow \frac{MC}{BC} = \frac{NC}{AC} \Rightarrow NC \cdot BC = MC \cdot AC \Rightarrow BC^2 = 2AB \cdot MC$ (vì $NC = \frac{BC}{2}$, $AC = AB$) $\Rightarrow \frac{AB}{MC} = 2\left(\frac{AB}{BC}\right)^2 \Rightarrow \frac{AM}{MC} + 1 = 2\left(\frac{AB}{BC}\right)^2$ (đpcm).

---

**Cách giải 5.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/517/figures/fig-13-c5.svg' | relative_url }}" alt="Hình vẽ Cách giải 5 Bài toán 38">
</figure>

Đường thẳng vuông góc với $BC$ tại $B$ cắt $AC$ tại $D$, kẻ $AN$ vuông góc với $BD$.
Ta có $\triangle ANB \sim \triangle CMB$ (g.g) $\Rightarrow \frac{AB}{BC} = \frac{AN}{CM} \Rightarrow AB \cdot CM = AN \cdot BC \quad (1)$.
Vì $\triangle BDC$ vuông tại $B$ có $AB = AC$ nên $AD = AB = AC \Rightarrow ND = NB \Rightarrow AN = \frac{1}{2}BC \quad (2)$.
Từ $(1)$ và $(2)$ suy ra $2AB \cdot CM = BC^2 \Rightarrow \frac{AB}{MC} = 2\left(\frac{AB}{BC}\right)^2 \Rightarrow \frac{AM}{MC} + 1 = 2\left(\frac{AB}{BC}\right)^2$ (đpcm).

*ĐOÀN CÁT NHƠN (GV THCS P. Bình Định, TX. An Nhơn, Bình Định) — LÊ MAI (Hà Nội)*

---

### Bài toán 40 (Mời bạn đọc giải)
*Giải phương trình:*
$$(2x + 10)\sqrt{x + 3} = x^2 + 11x + 12.$$

*NGUYỄN DUY THÁI (GV THCS Đậu Liêu, TX. Hồng Lĩnh, Hà Tĩnh)*
