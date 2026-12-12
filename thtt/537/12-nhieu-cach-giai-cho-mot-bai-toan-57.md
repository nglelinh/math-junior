---
layout: thtt_article
title: "Nhiều cách giải cho một bài toán — Giải bài toán 57 & Đề bài toán 59"
slug: "12-nhieu-cach-giai-cho-mot-bai-toan-57"
section: "Nhiều cách giải cho một bài toán"
author: "Nguyễn Anh Tuấn, Lê Mai & Nguyễn Văn Bản"
issue: 537
month: 3
year: 2022
magazine_pages: "44–45, 43"
pages: "44–45, 43"
lang: vi
permalink: /thtt/537/12-nhieu-cach-giai-cho-mot-bai-toan-57/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/537/photos/sec-nhieu-cach-giai.webp' | relative_url }}" alt="Chuyên mục Nhiều cách giải cho một bài toán">
</figure>

## BÀI TOÁN 57

*Cho $\triangle ABC$ có $\widehat{A} = 2\widehat{B} = 4\widehat{C}$. Chứng minh rằng $\dfrac{1}{AB} = \dfrac{1}{BC} + \dfrac{1}{AC}$.*

### Cách 1

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/537/figures/fig-12-1.svg' | relative_url }}" alt="Hình vẽ Cách 1 Bài toán 57">
</figure>

Vẽ đường phân giác $AD$ của tam giác $ABC \Rightarrow \widehat{A_1} = \widehat{A_2} = \dfrac{1}{2}\widehat{BAC} = \widehat{B} \Rightarrow \triangle DAB$ cân tại $D \Rightarrow DA = DB$.

Ta có $\triangle BAC \sim \triangle ADC$ (g.g), suy ra:
$$\frac{BC}{AC} = \frac{AB}{AD} = \frac{AC}{DC} = \frac{AB + AC}{AD + DC} = \frac{AB + AC}{DB + DC} = \frac{AB + AC}{BC} \Rightarrow BC^2 = AC(AC + AB) \quad (1).$$
Tương tự ta có $AC^2 = AB(AB + BC) \ (2)$.

Từ $(1)$ và $(2)$ suy ra $BC^2 = AC^2 + AB \cdot AC = AB(AB + BC + AC) \Rightarrow \dfrac{AB}{BC} = \dfrac{BC}{AB + BC + AC} \ (3)$.

Từ $(2)$ suy ra $AC(AC + AB) = AB(AB + BC + AC) \Rightarrow \dfrac{AB}{AC} = \dfrac{AC + AB}{AB + BC + AC} \ (4)$.

Cộng $(3)$ và $(4)$ ta có $\dfrac{AB}{BC} + \dfrac{AB}{AC} = 1 \Rightarrow \dfrac{1}{AB} = \dfrac{1}{BC} + \dfrac{1}{AC}$.

### Cách 2

**Bổ đề 1.** *Cho hình thang $ABCD$ ($AB \parallel CD$). Hai đường chéo $AC$ và $BD$ cắt nhau tại $O$. Đường thẳng qua $O$ và song song với đáy của hình thang cắt cạnh bên $BC$ tại $E$. Chứng minh rằng $\dfrac{1}{OE} = \dfrac{1}{AB} + \dfrac{1}{CD}$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/537/figures/fig-12-2.svg' | relative_url }}" alt="Hình vẽ Bổ đề 1">
</figure>

*Chứng minh.* Theo hệ quả định lí Thales: $\dfrac{OE}{AB} = \dfrac{CE}{BC}$ và $\dfrac{OE}{CD} = \dfrac{BE}{BC}$. Cộng theo vế ta được $\dfrac{OE}{AB} + \dfrac{OE}{CD} = 1 \Rightarrow \dfrac{1}{OE} = \dfrac{1}{AB} + \dfrac{1}{CD}$.

*Trở lại bài toán.* Đặt $\widehat{ACB} = x\ (x > 0) \Rightarrow \widehat{ABC} = 2x,\ \widehat{BAC} = 4x$, suy ra $7x = 180^\circ$. Vẽ hình thang $BACM$ sao cho $BM \parallel AC$ và $BM = BC$. Gọi $O = AM \cap BC$, kẻ $ON \parallel BM\ (N \in AB)$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/537/figures/fig-12-3.svg' | relative_url }}" alt="Hình vẽ Cách 2 Bài toán 57">
</figure>

Theo Bổ đề 1: $\dfrac{1}{ON} = \dfrac{1}{AC} + \dfrac{1}{BM} = \dfrac{1}{AC} + \dfrac{1}{BC} \ (1)$.

Do $BM \parallel AC \Rightarrow \widehat{CBM} = x \Rightarrow \widehat{ABM} = 3x$. Vì $\triangle BCM$ cân tại $B$ nên $\widehat{BMC} = \dfrac{7x - x}{2} = 3x$. Suy ra $BACM$ là hình thang cân $\Rightarrow AM = BC = BM \Rightarrow \triangle AMB$ cân tại $M \Rightarrow \widehat{MAB} = \widehat{ABM} = 3x$. Lại có $\widehat{ONA} = \widehat{ABM} = 3x \Rightarrow \triangle OAN$ cân tại $O \Rightarrow OA = ON$. Xét $\triangle OAB$ có $\widehat{OAB} = 3x,\ \widehat{ABO} = 2x \Rightarrow \widehat{AOB} = 2x \Rightarrow OA = AB$. Từ $(1)$ suy ra $\dfrac{1}{AB} = \dfrac{1}{AC} + \dfrac{1}{BC}$.

### Cách 3

**Bổ đề 2.** *Cho tam giác $ABC$ có đường phân giác trong $AD$. Qua $D$ kẻ đường thẳng song song với $AC$ cắt cạnh $AB$ tại $E$. Chứng minh rằng $\dfrac{1}{AB} + \dfrac{1}{AC} = \dfrac{1}{AE}$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/537/figures/fig-12-4.svg' | relative_url }}" alt="Hình vẽ Bổ đề 2">
</figure>

*Chứng minh.* Theo định lí Thales $\dfrac{AE}{AB} = \dfrac{DC}{BC}$ và $\dfrac{DE}{AC} = \dfrac{BD}{BC}$, mà $\triangle EAD$ cân tại $E$ ($AE = ED$), cộng lại ta được $\dfrac{AE}{AB} + \dfrac{AE}{AC} = 1 \Rightarrow \dfrac{1}{AB} + \dfrac{1}{AC} = \dfrac{1}{AE}$.

*Trở lại bài toán.* Qua $A$ kẻ đường thẳng song song với $BC$ cắt tia phân giác của $\widehat{ABC}$ tại $M$. Gọi $N = AB \cap CM$, $O = BM \cap AC$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/537/figures/fig-12-5.svg' | relative_url }}" alt="Hình vẽ Cách 3 Bài toán 57">
</figure>

Theo Bổ đề 2: $\dfrac{1}{AB} = \dfrac{1}{BC} + \dfrac{1}{BN}$. Dễ thấy $ABCM$ là hình thang cân có $BM = AC$ và $\widehat{NMB} = \widehat{BNM} = 3x$, nên $\triangle BMN$ cân tại $B \Rightarrow BN = BM = AC$. Suy ra đpcm.

### Cách 4

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/537/figures/fig-12-6.svg' | relative_url }}" alt="Hình vẽ Cách 4 và Cách 5 Bài toán 57">
</figure>

Trên cùng nửa mặt phẳng bờ $AC$ không chứa $B$ lấy $D$ sao cho $CA = CD$ và $CA$ là tia phân giác $\widehat{DCB}$. Khi đó $\widehat{CAD} = 3x \Rightarrow \widehat{CAD} + \widehat{CAB} = 7x = 180^\circ$, nên $B, A, D$ thẳng hàng. Kẻ $AM \parallel BC\ (M \in CD)$, theo Bổ đề 2: $\dfrac{1}{BC} + \dfrac{1}{CD} = \dfrac{1}{CM}$. Hình thang $ABCM$ cân nên $AB = CM$ và $CD = AC$, suy ra $\dfrac{1}{BC} + \dfrac{1}{AC} = \dfrac{1}{AB}$.

### Cách 5

*(Sử dụng hình vẽ Cách 4)* Trên tia đối của tia $AB$ lấy $D$ sao cho $CA$ là tia phân giác $\widehat{BCD}$. Khi đó $\triangle BCD$ cân tại $D$ ($BD = CD$) và $\triangle CAD$ cân tại $C$ ($CA = CD$). Áp dụng tính chất đường phân giác trong $\triangle CBD$:
$$\frac{AB}{BC} = \frac{AD}{CD} = \frac{BD - AB}{CD} = 1 - \frac{AB}{CD} = 1 - \frac{AB}{AC} \Rightarrow \frac{1}{BC} + \frac{1}{AC} = \frac{1}{AB}.$$

### Cách 6

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/537/figures/fig-12-7.svg' | relative_url }}" alt="Hình vẽ Cách 6 Bài toán 57">
</figure>

Trên nửa mặt phẳng bờ $BC$ không chứa $A$ lấy $D$ sao cho $CD = CB$ và $CB$ là tia phân giác $\widehat{ACD}$. Lấy $E \in CD$ sao cho $CE = CA$; gọi $M = AD \cap BC$ và $N$ thuộc $CD$ sao cho $MN \parallel AC$. Ta chứng minh được $BD = BE = AB$, $\triangle BAD$ cân tại $B$ ($\widehat{BAD} = \widehat{BDA} = x$), $CA = CM = DA$, và hai tam giác cân $BAD, NCM$ bằng nhau nên $AB = CN$. Áp dụng Bổ đề 2 cho $\triangle CAD$ có phân giác $CM$:
$$\frac{1}{CA} + \frac{1}{CB} = \frac{1}{CA} + \frac{1}{CD} = \frac{1}{CN} = \frac{1}{AB}.$$

*NGUYỄN ANH TUẤN (GV THCS Hòa Hiếu 2, TX. Thái Hòa, Nghệ An) & LÊ MAI (Hà Nội)*

---

## ĐỀ BÀI TOÁN 59

*Cho $(O)$ là đường tròn ngoại tiếp tam giác $ABC$. Các điểm $D, E$ lần lượt nằm trong các đoạn thẳng $AB$ và $BC$ sao cho $AD = AE$. Các đường trung trực của $BD$ và $CE$ cắt các cung nhỏ $AB$ và $AC$ của $(O)$ tại các điểm $F$ và $G$ tương ứng. Chứng minh $DE$ song song với $FG$.*

*NGUYỄN VĂN BẢN (GV THCS Thanh Yên, H. Điện Biên, Điện Biên)*
