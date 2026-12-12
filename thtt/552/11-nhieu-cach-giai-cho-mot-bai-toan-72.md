---
layout: thtt_article
title: "Nhiều cách giải cho một bài toán — Bài toán 72 & Bài toán 74"
slug: "11-nhieu-cach-giai-cho-mot-bai-toan-72"
section: "Nhiều cách giải cho một bài toán"
author: "Trịnh Văn Cảnh (Bình Dương) & Lê Mai (Hà Nội)"
issue: 552
month: 6
year: 2023
magazine_pages: "43–45"
pages: "43–45"
lang: vi
permalink: /thtt/552/11-nhieu-cach-giai-cho-mot-bai-toan-72/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/552/photos/sec-nhieu-cach-giai.webp' | relative_url }}" alt="Nhiều cách giải cho một bài toán">
</figure>

**BÀI TOÁN 72.** *Cho tam giác $ABC$. Gọi $D$ là trung điểm của $AB$, $E$ là điểm thuộc cạnh $AC$ sao cho $EA = 2EC$. Gọi $F$ là giao điểm của $DE$ và $BC$. Chứng minh rằng $CF = CB$.*

## Lời giải

### Cách 1 (h.1). Sử dụng định lý Menelaus
Theo định lý Menelaus vào tam giác $ABC$ cho ba điểm $D, E, F$ ta có:
$$\frac{AD}{BD} \cdot \frac{BF}{CF} \cdot \frac{CE}{AE} = 1 \iff 1 \cdot \frac{BF}{CF} \cdot \frac{1}{2} = 1 \iff BF = 2CF.$$
Do đó $C$ là trung điểm của $BF$ hay $CF = CB$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/552/figures/fig-11-1.svg' | relative_url }}" alt="Hình 1 — Cách 1 và Cách 2">
  <figcaption>Hình 1</figcaption>
</figure>

### Cách 2 (h.1). Vẽ đường phụ qua $C$ và song song với $AB$
Kẻ $CG \parallel AB$ ($G \in DF$). Theo định lý Thales ta có:
$$\frac{CG}{AD} = \frac{CE}{AE} = \frac{1}{2}.$$
Mà $DA = DB$ nên $\dfrac{CG}{BD} = \dfrac{1}{2}$. Mặt khác $\dfrac{CG}{BD} = \dfrac{FC}{FB}$, do đó $\dfrac{FC}{FB} = \dfrac{1}{2} \iff FB = 2FC$, hay $C$ là trung điểm của $BF$.

### Cách 3 (h.2). Vẽ đường phụ qua $D$ và song song với $BC$
Kẻ $DG \parallel BC$ ($G \in AC$), suy ra $G$ là trung điểm của $AC$. Theo định lý Thales ta có $\dfrac{DG}{CF} = \dfrac{EG}{EC}$. Mặt khác $\dfrac{EG}{EC} = \dfrac{1}{2}$ nên $\dfrac{DG}{CF} = \dfrac{1}{2} \iff 2DG = CF$. Theo tính chất đường trung bình trong tam giác $ABC$ có $2DG = BC$, do đó $BC = CF$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/552/figures/fig-11-2.svg' | relative_url }}" alt="Hình 2 — Cách 3">
  <figcaption>Hình 2</figcaption>
</figure>

### Cách 4 (h.3). Vẽ đường phụ qua $E$ và song song với $AB$
Kẻ $EG \parallel AB$ ($G \in BC$). Theo định lý Thales ta có $\dfrac{EG}{AB} = \dfrac{CE}{CA}$. Theo bài ra $\dfrac{CE}{CA} = \dfrac{1}{3}$ suy ra $\dfrac{EG}{AB} = \dfrac{1}{3} \iff \dfrac{EG}{BD} = \dfrac{2}{3}$. Mặt khác $\dfrac{EG}{BD} = \dfrac{FE}{FD}$ nên $\dfrac{FE}{FD} = \dfrac{2}{3}$. Xét tam giác $ABF$ có trung tuyến $FD$, $E \in FD$ sao cho $\dfrac{FE}{FD} = \dfrac{2}{3}$ nên $E$ là trọng tâm tam giác $ABF$. Do đó $AC$ là đường trung tuyến của $\triangle ABF$ hay $CB = CF$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/552/figures/fig-11-3.svg' | relative_url }}" alt="Hình 3 — Cách 4">
  <figcaption>Hình 3</figcaption>
</figure>

### Cách 5 (h.4). Vẽ đường phụ qua $D$ và song song với $AC$
Kẻ $DG \parallel AC$ ($G \in BC$). Suy ra $DG$ là đường trung bình của tam giác $ABC$, do đó $DG = \dfrac{1}{2}AC$. Mặt khác theo bài ra ta có $AC = 3EC$ nên $DG = \dfrac{3}{2}EC \iff \dfrac{EC}{DG} = \dfrac{2}{3}$. Xét tam giác $FDG$ có $EC \parallel DG$, do đó:
$$\frac{EC}{DG} = \frac{FC}{FG} \implies \frac{FC}{FG} = \frac{2}{3} \implies \frac{FC}{FG - FC} = \frac{2}{3 - 2} \iff FC = 2CG = 2 \cdot \frac{1}{2}CB \iff FC = CB.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/552/figures/fig-11-4.svg' | relative_url }}" alt="Hình 4 — Cách 5">
  <figcaption>Hình 4</figcaption>
</figure>

### Cách 6 (h.5). Dựng trung điểm của $BD$ (hoặc qua $C$ kẻ song song với $DE$ cắt $AB$ tại $G$)
Gọi $G$ là trung điểm của $BD$. Ta có $\dfrac{AD}{AG} = \dfrac{2}{3}$, $\dfrac{AE}{AC} = \dfrac{2}{3}$. Suy ra $\dfrac{AD}{AG} = \dfrac{AE}{AC} \implies DE \parallel CG$ (định lý Thales đảo). Xét tam giác $BDF$ có $G$ là trung điểm của $BD$ và $DF \parallel CG$. Suy ra $CG$ là đường trung bình của tam giác $BDF$. Do đó $C$ là trung điểm của $BF$ hay $BC = CF$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/552/figures/fig-11-5.svg' | relative_url }}" alt="Hình 5 — Cách 6">
  <figcaption>Hình 5</figcaption>
</figure>

### Cách 7 (h.6). Vẽ đường phụ qua $E$ và song song với $BC$
Kẻ $EG \parallel BC$ ($G \in AB$). Theo định lý Thales ta có:
$$\frac{GB}{AB} = \frac{EC}{AC} = \frac{1}{3} \iff \frac{GB}{2BD} = \frac{1}{3} \iff \frac{GB}{BD} = \frac{2}{3}.$$
Mà $\dfrac{GB}{BD} = \dfrac{EF}{DF}$ nên $\dfrac{EF}{DF} = \dfrac{2}{3}$. Xét tam giác $ABF$ có $DF$ là trung tuyến và $\dfrac{EF}{DF} = \dfrac{2}{3}$ nên $E$ là trọng tâm $\triangle ABF$. Do đó $C$ là trung điểm của $BF$ hay $CB = CF$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/552/figures/fig-11-6.svg' | relative_url }}" alt="Hình 6 — Cách 7">
  <figcaption>Hình 6</figcaption>
</figure>

### Cách 8 (h.7). Vẽ đường phụ qua $A$ và song song với $BC$
Qua $A$ kẻ đường thẳng song song với $BC$ cắt $DE$ tại $I$. Áp dụng định lý Thales ta có $\dfrac{EC}{EA} = \dfrac{CF}{AI}$, mà $\dfrac{EC}{EA} = \dfrac{1}{2}$ nên $CF = \dfrac{1}{2}AI$. Vì $D$ là trung điểm của $AB$ và $AI \parallel BC$ nên dễ dàng chứng minh được $IA = BF$. Suy ra $CF = \dfrac{1}{2}BF$ hay $C$ là trung điểm của $BF$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/552/figures/fig-11-7.svg' | relative_url }}" alt="Hình 7 — Cách 8">
  <figcaption>Hình 7</figcaption>
</figure>

### Cách 9 (h.8). Vẽ đường phụ qua $B$ và song song với $AC$
Qua $B$ kẻ đường thẳng song song với $AC$ cắt $DE$ tại $G$. Dễ dàng chứng minh được $\triangle DBG = \triangle DAE$ (g.c.g). Suy ra $BG = AE$. Áp dụng định lý Thales cho tam giác $BGF$ ta có $\dfrac{FC}{FB} = \dfrac{EC}{BG} = \dfrac{EC}{AE} = \dfrac{1}{2}$. Do đó $C$ là trung điểm của $BF$ hay $CF = CB$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/552/figures/fig-11-8.svg' | relative_url }}" alt="Hình 8 — Cách 9">
  <figcaption>Hình 8</figcaption>
</figure>

### Cách 10 (h.9). Vẽ đường phụ qua $B$ và song song với $DE$
Qua $B$ kẻ đường thẳng song song với $DE$ cắt $AC$ tại $G$. Xét tam giác $ABG$ có $DE \parallel BG$ và $D$ là trung điểm của $AB$ nên $DE$ là đường trung bình của tam giác $ABG$. Do đó $EA = EG$. Mặt khác theo giả thiết $AE = 2EC$, do đó $EG = 2EC$ hay $CE = CG$. Khi đó dễ chứng minh được $\triangle CBG = \triangle CFE$ (g.c.g). Do đó $CB = CF$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/552/figures/fig-11-9.svg' | relative_url }}" alt="Hình 9 — Cách 10">
  <figcaption>Hình 9</figcaption>
</figure>

### Cách 11 (h.10). Vẽ đường phụ qua $A$ và song song với $DE$
Qua $A$ kẻ đường thẳng song song với $DE$ cắt đường thẳng $BC$ tại $G$. Xét $\triangle ABG$ có $D$ là trung điểm của $AB$ và $DF \parallel AG$. Suy ra $DF$ là đường trung bình của $\triangle ABG$. Do đó $F$ là trung điểm của $BG$ hay $FB = FG$. Áp dụng định lý Thales ta có $\dfrac{CF}{FG} = \dfrac{CE}{EA} = \dfrac{1}{2}$ (vì $EA = 2EC$). Suy ra $CF = \dfrac{1}{2}FG = \dfrac{1}{2}FB$ hay $CB = CF$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/552/figures/fig-11-10.svg' | relative_url }}" alt="Hình 10 — Cách 11">
  <figcaption>Hình 10</figcaption>
</figure>

### Cách 12 (h.1). Sử dụng vectơ
Đặt $\overrightarrow{AB} = \vec{b}$, $\overrightarrow{AC} = \vec{c}$. Giả sử $\overrightarrow{BF} = x\overrightarrow{BC}$. Biểu diễn $\overrightarrow{DE}$ và $\overrightarrow{DF}$ theo các vectơ $\vec{b}$ và $\vec{c}$ ta có:
$$\overrightarrow{DE} = \overrightarrow{DA} + \overrightarrow{AE} = -\frac{1}{2}\vec{b} + \frac{2}{3}\vec{c};$$
$$\overrightarrow{DF} = \overrightarrow{DB} + \overrightarrow{BF} = \frac{1}{2}\vec{b} + x\overrightarrow{BC} = \frac{1}{2}\vec{b} + x(\overrightarrow{AC} - \overrightarrow{AB}) = \left(\frac{1}{2} - x\right)\vec{b} + x\vec{c}.$$
Vì ba điểm $D, E, F$ thẳng hàng nên $\overrightarrow{DE}$, $\overrightarrow{DF}$ cùng phương. Do đó:
$$\frac{\frac{1}{2} - x}{-\frac{1}{2} } = \frac{x}{\frac{2}{3} } \iff \frac{2}{3}\left(\frac{1}{2} - x\right) = -\frac{x}{2} \iff \frac{1}{3} - \frac{2x}{3} = -\frac{x}{2} \iff \frac{1}{3} = \frac{x}{6} \iff x = 2.$$
Suy ra $\overrightarrow{BF} = 2\overrightarrow{BC}$ hay $CB = CF$.

*TRỊNH VĂN CẢNH (GV THCS và THPT Nguyễn Khuyến, TP. Thủ Dầu Một, Bình Dương).*

*Nhận xét.* Bạn Hà Phương Anh (9A, THCS Nguyễn Quang Bích, Tam Nông, Phú Thọ) đóng góp 4 cách giải; bạn Nguyễn Văn Cảnh (GV THCS Long Hậu, Cần Giuộc, Long An) đóng góp 2 cách giải (trong đó có phương pháp tọa độ); bạn Nguyễn Hùng Cường (TX. An Nhơn, Bình Định) và bạn Trần Thị Thanh Thư (12T1, THPT chuyên Quốc học Huế, Thừa Thiên Huế) mỗi bạn đóng góp 2 cách giải. Xin hoan nghênh các bạn. *(Lê Mai, Hà Nội)*

---

## BÀI TOÁN ĐỀ NGHỊ

Mời các bạn gửi lời giải **BÀI TOÁN 74** dưới đây về Tòa soạn Tạp chí TH&TT trước ngày 31/7/2023.

**BÀI TOÁN 74.** *Giải phương trình*
$$3\sqrt{4x + 1} + 4x\sqrt{3x - 2} = 3x^2 + 4x + 5.$$

*(Nguyễn Văn Xá, GV THPT Yên Phong số 2, Bắc Ninh)*
