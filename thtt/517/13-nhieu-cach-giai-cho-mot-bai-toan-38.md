---
layout: thtt_article
title: "Nhiều cách giải cho một bài toán — Giải bài toán 38 & Đề bài toán 40"
slug: "13-nhieu-cach-giai-cho-mot-bai-toan-38"
section: "Nhiều cách giải cho một bài toán"
author: "Đoàn Cát Nhơn, Lê Mai & Nguyễn Duy Thái"
issue: 517
month: 7
year: 2020
magazine_pages: "44–45"
pages: "44–45"
lang: vi
permalink: /thtt/517/13-nhieu-cach-giai-cho-mot-bai-toan-38/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/517/photos/sec-nhieu-cach-giai.webp' | relative_url }}" alt="Chuyên mục Nhiều cách giải cho một bài toán">
</figure>

## Giải bài toán 38

**Bài toán 38.** *Cho tam giác $ABC$ nhọn có $AB = AC$, kẻ $BM$ vuông góc với $AC$. Chứng minh rằng:*
$$\frac{AM}{MC} + 1 = 2\left(\frac{AB}{BC}\right)^2.$$

### Cách giải 1. Biến đổi tương đương

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/517/figures/13-bai38-cach1.svg' | relative_url }}" alt="Hình vẽ Bài toán 38 — Cách giải 1">
</figure>

Ta có:
$$\frac{AM}{MC} + 1 = 2\left(\frac{AB}{BC}\right)^2 \Leftrightarrow \frac{AM + MC}{MC} = 2\left(\frac{AB}{BC}\right)^2 \Leftrightarrow \frac{AC}{MC} = 2\left(\frac{AB}{BC}\right)^2 \Leftrightarrow BC^2 = 2MC \cdot AC \quad (1).$$

Theo định lý Pythagore cho tam giác vuông $BMC$ ta có:
$$BC^2 = BM^2 + CM^2 = AB^2 - AM^2 + CM^2.$$

Khi đó:
$$(1) \Leftrightarrow AB^2 - AM^2 + MC^2 = 2MC(MA + MC) = 2AM \cdot MC + 2MC^2 \Leftrightarrow AB^2 = AM^2 + 2AM \cdot MC + MC^2 = AC^2.$$

Đẳng thức cuối luôn đúng vì $AB = AC$ nên ta có điều phải chứng minh.

### Cách giải 2

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/517/figures/13-bai38-cach2.svg' | relative_url }}" alt="Hình vẽ Bài toán 38 — Cách giải 2 và 3">
</figure>

Kẻ $AH$ vuông góc với $BC$, $H$ nằm giữa $B, C$. Áp dụng tỉ số lượng giác trong các tam giác vuông $BMC$ và $AHC$ ta có:
$$\cos C = \frac{MC}{BC} = \frac{HC}{AC} \Rightarrow \frac{BC}{MC} = \frac{2AC}{BC} \quad (\text{vì } BC = 2HC).$$

Suy ra:
$$\frac{BC}{MC} \cdot \frac{AC}{BC} = \frac{2AB}{BC} \cdot \frac{AB}{BC} \Rightarrow \frac{AC}{MC} = 2\left(\frac{AB}{BC}\right)^2 \Rightarrow \frac{AM}{MC} + 1 = 2\left(\frac{AB}{BC}\right)^2 \quad (\text{đpcm}).$$

### Cách giải 3

Xét hình vẽ ở Cách 2. Vì tứ giác $AMHB$ nội tiếp nên:
$$CM \cdot CA = CH \cdot CB \Rightarrow 2CM \cdot CA = BC^2 \quad \left(\text{vì } CH = \frac{CB}{2}\right)$$
$$\Rightarrow \frac{CA}{CM} = 2\left(\frac{CA}{BC}\right)^2 \Rightarrow \frac{AM}{MC} + 1 = 2\left(\frac{AB}{BC}\right)^2 \quad (\text{đpcm}).$$

### Cách giải 4

Gọi $N$ là trung điểm của $BC$, ta có $\triangle MNC \sim \triangle BAC\text{ (g.g)}$ *(với $MN$ hay $AN \perp BC$ suy ra $\triangle ANC \sim \triangle BMC$)*:
$$\frac{MC}{BC} = \frac{NC}{AC} \Rightarrow NC \cdot BC = MC \cdot AC \Rightarrow BC^2 = 2AB \cdot MC \quad \left(\text{vì } NC = \frac{BC}{2};\; AC = AB\right)$$
$$\Rightarrow \frac{AB}{MC} = 2\left(\frac{AB}{BC}\right)^2 \Rightarrow \frac{AM}{MC} + 1 = 2\left(\frac{AB}{BC}\right)^2 \quad (\text{đpcm}).$$

### Cách giải 5

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/517/figures/13-bai38-cach5.svg' | relative_url }}" alt="Hình vẽ Bài toán 38 — Cách giải 5">
</figure>

Đường thẳng vuông góc với $BC$ tại $B$ cắt $AC$ tại $D$, kẻ $AN$ vuông góc với $BD$. Ta có:
$$\triangle ANB \sim \triangle CMB\text{ (g.g)} \Rightarrow \frac{AB}{BC} = \frac{AN}{CM} \Rightarrow AB \cdot CM = AN \cdot BC \quad (1).$$

Vì $\triangle BDC$ vuông tại $B$ có $AB = AC$ nên $AD = AB = AC \Rightarrow ND = NB \Rightarrow AN = \frac{1}{2}BC$ (2).

Từ (1) và (2) suy ra $2AB \cdot CM = BC^2$:
$$\Rightarrow \frac{AB}{MC} = 2\left(\frac{AB}{BC}\right)^2 \Rightarrow \frac{AM}{MC} + 1 = 2\left(\frac{AB}{BC}\right)^2 \quad (\text{đpcm}).$$

— *Đoàn Cát Nhơn (GV THCS P. Bình Định, TX. An Nhơn, Bình Định).*

*Nhận xét:* Ngoài 5 cách giải trên của người giới thiệu bài toán, Tòa soạn còn nhận được nhiều cách giải tốt từ các bạn đọc ở Quảng Ngãi và Thừa Thiên Huế. — *Lê Mai (Hà Nội).*

## Đề bài toán 40

*Mời các bạn gửi lời giải Bài toán 40 về Tòa soạn Tạp chí TH&TT trước ngày 31.8.2020.*

**Bài toán 40.** *Giải phương trình:*
$$(2x + 10)\sqrt{x + 3} = x^2 + 11x + 12.$$
— *Nguyễn Duy Thái (GV THCS Đậu Liêu, TX. Hồng Lĩnh, Hà Tĩnh).*
