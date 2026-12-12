---
layout: thtt_article
title: "Nhiều cách giải cho một bài toán — Bài toán 23 & Bài toán 25"
slug: "13-nhieu-cach-giai-cho-mot-bai-toan-23"
section: "Nhiều cách giải cho một bài toán"
author: "Đậu Công Nho – Lê Mai – Phan Đình Ánh"
issue: 502
month: "04"
year: 2019
magazine_pages: "44–45"
lang: vi
permalink: /thtt/502/13-nhieu-cach-giai-cho-mot-bai-toan-23/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/502/photos/sec-nhieu-cach-giai.webp' | relative_url }}" alt="Chuyên mục Nhiều cách giải cho một bài toán">
</figure>

## Bài toán 23
*Cho tam giác $ABC$, gọi $M$ là trung điểm của $BC$, $G$ là một điểm trên cạnh $AB$ sao cho $GB = 2GA$. Các đường thẳng $MG$ và $CA$ cắt nhau tại $D$. Chứng minh $G$ là trọng tâm của tam giác $BCD$.*

**Phân tích.** Tam giác $BCD$ có $DM$ là trung tuyến và $GB = 2GA$. Do đó $G$ là trọng tâm của tam giác $BCD$ khi $A$ là trung điểm của $CD$ hoặc $\dfrac{DG}{DM} = \dfrac{2}{3}$.

---

### Định hướng 1. Kẻ hình phụ là đường thẳng song song để lập các đoạn thẳng tương ứng tỉ lệ

- **Cách 1.** Kẻ $AE \parallel BC$ ($E \in DM$). Khi đó $\dfrac{AE}{CM} = \dfrac{DA}{DC}$. Lại có $\dfrac{AE}{BM} = \dfrac{GA}{GB} = \dfrac{1}{2}$, mà $BM = CM$ nên $\dfrac{DA}{DC} = \dfrac{1}{2} \Rightarrow DA = AC$. Tam giác $BCD$ có $BA, DM$ là các đường trung tuyến nên $G$ là trọng tâm của $\triangle BCD$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/502/figures/fig-13-c1.svg' | relative_url }}" alt="Minh họa Cách 1 Bài toán 23">
  <figcaption>Cách 1</figcaption>
</figure>

- **Cách 2.** Kẻ $AE \parallel BC$ ($E \in DM$), $AF \parallel DM$ ($F \in BC$). Khi đó $AE = MF$. Mặt khác $\dfrac{AE}{BM} = \dfrac{GA}{GB} = \dfrac{1}{2}$, mà $BM = CM$ nên $\dfrac{MF}{MC} = \dfrac{1}{2} \Rightarrow MF = FC$. Trong $\triangle DMC$ có $MF = FC$, $AF \parallel DM \Rightarrow DA = AC$. Vậy $G$ là trọng tâm của $\triangle BCD$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/502/figures/fig-13-c2.svg' | relative_url }}" alt="Minh họa Cách 2 Bài toán 23">
  <figcaption>Cách 2</figcaption>
</figure>

- **Cách 3.** Từ $M$ kẻ đường thẳng song song với $AC$ cắt $AB$ tại $E$. Vì $MB = MC$ nên $AE = EB$, suy ra $ME$ là đường trung bình của $\triangle ABC \Rightarrow ME = \dfrac{1}{2}AC$ $(1)$. Mặt khác $GB = 2GA \Rightarrow GA = 2GE \Rightarrow \dfrac{ME}{AD} = \dfrac{GE}{GA} = \dfrac{1}{2}$ (do $ME \parallel AD$) $(2)$. Từ $(1)$ và $(2)$ suy ra $AD = AC$, nên $BA$ là trung tuyến của $\triangle BCD$, vậy $G$ là trọng tâm $\triangle BCD$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/502/figures/fig-13-c3.svg' | relative_url }}" alt="Minh họa Cách 3 Bài toán 23">
  <figcaption>Cách 3</figcaption>
</figure>

- **Cách 4.** Qua $D$ kẻ đường thẳng song song với $BC$, cắt $BA$ tại $F$, cắt $CG$ tại $E$. Gọi $K$ là giao điểm của $CE$ và $BD$. Ta có $\dfrac{BM}{DF} = \dfrac{CM}{DE} = \dfrac{MG}{GD}$, mà $BM = CM$ nên $DE = DF$. Lại có $\dfrac{DE}{BC} = \dfrac{DK}{KB}$ và $\dfrac{DF}{BC} = \dfrac{DA}{AC} \Rightarrow \dfrac{DK}{KB} = \dfrac{DA}{AC} \Rightarrow AK \parallel BC \Rightarrow \dfrac{GA}{GB} = \dfrac{AK}{BC} = \dfrac{DA}{DC} = \dfrac{1}{2} \Rightarrow DA = AC$. Vậy $G$ là trọng tâm $\triangle BCD$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/502/figures/fig-13-c4.svg' | relative_url }}" alt="Minh họa Cách 4 Bài toán 23">
  <figcaption>Cách 4</figcaption>
</figure>

---

### Định hướng 2. Dựng các điểm đối xứng với nhau qua một điểm để thiết lập các đoạn thẳng tương ứng tỉ lệ

- **Cách 5.** Trên tia đối của tia $MG$ lấy điểm $E$ sao cho $ME = MG$. Vì $MB = MC$ nên tứ giác $BECG$ là hình bình hành, suy ra $BG = CE$, $BG \parallel CE$. Do $GB = 2GA$ nên $CE = 2GA \Rightarrow \dfrac{DA}{DC} = \dfrac{AG}{CE} = \dfrac{1}{2} \Rightarrow DA = AC$. Vậy $G$ là trọng tâm $\triangle BCD$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/502/figures/fig-13-c5.svg' | relative_url }}" alt="Minh họa Cách 5 Bài toán 23">
  <figcaption>Cách 5</figcaption>
</figure>

- **Cách 6.** Trên tia đối của tia $MD$ lấy điểm $E$ sao cho $ME = MD$. Vì $MB = MC$ nên tứ giác $BECD$ là hình bình hành $\Rightarrow BE = CD$, $BE \parallel CD$. Suy ra $\dfrac{DA}{BE} = \dfrac{GA}{GB} = \dfrac{1}{2} \Rightarrow DA = \dfrac{1}{2}BE = \dfrac{1}{2}DC \Rightarrow DA = AC$. Vậy $G$ là trọng tâm $\triangle BCD$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/502/figures/fig-13-c6.svg' | relative_url }}" alt="Minh họa Cách 6 Bài toán 23">
  <figcaption>Cách 6</figcaption>
</figure>

---

### Định hướng 3. Dựng tam giác nhận $BA$ là trung tuyến, chứng minh hai hình trùng nhau

- **Cách 7.** Trên tia đối của tia $AC$ lấy điểm $D'$ sao cho $D'A = AC$ thì $BA$ là đường trung tuyến của $\triangle BD'C$. Mà $GB = 2GA$ nên $G$ là trọng tâm của $\triangle BD'C$. Lại có $MB = MC$, suy ra $M, G, D'$ thẳng hàng $\Rightarrow D' \equiv D$. Vậy $G$ là trọng tâm của $\triangle BCD$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/502/figures/fig-13-c7.svg' | relative_url }}" alt="Minh họa Cách 7 Bài toán 23">
  <figcaption>Cách 7</figcaption>
</figure>

---

### Định hướng 4. Sử dụng tỉ số diện tích

- **Cách 8.** Vì $M$ là trung điểm của $BC$ nên $S_{DBM} = S_{DCM} \Rightarrow S_{DBG} = S_{DCG}$. Lại có $GB = 2GA \Rightarrow \dfrac{S_{DAG}}{S_{DBG}} = \dfrac{1}{2} \Rightarrow \dfrac{S_{DAG}}{S_{DCG}} = \dfrac{1}{2}$. Mặt khác $\dfrac{S_{DAG}}{S_{DCG}} = \dfrac{DA}{DC} \Rightarrow \dfrac{DA}{DC} = \dfrac{1}{2} \Rightarrow DA = AC$. Vậy $G$ là trọng tâm $\triangle BCD$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/502/figures/fig-13-c8.svg' | relative_url }}" alt="Minh họa Cách 8 Bài toán 23">
  <figcaption>Cách 8</figcaption>
</figure>

- **Cách 9.** Kẻ $GI \perp DC$, $BK \perp DC$ thì $GI \parallel BK$, suy ra $\dfrac{GI}{BK} = \dfrac{AG}{AB} = \dfrac{1}{3} \Rightarrow S_{GDC} = \dfrac{1}{3}S_{BCD}$. Lại có $S_{DBM} = S_{DCM} \Rightarrow S_{BCD} = 2S_{DCM} \Rightarrow \dfrac{S_{GDC}}{S_{DCM}} = \dfrac{2}{3} \Rightarrow \dfrac{DG}{DM} = \dfrac{2}{3}$. Tam giác $BCD$ có $DM$ là trung tuyến và $DG = \dfrac{2}{3}DM$ nên $G$ là trọng tâm $\triangle BCD$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/502/figures/fig-13-c9.svg' | relative_url }}" alt="Minh họa Cách 9 Bài toán 23">
  <figcaption>Cách 9</figcaption>
</figure>

---

### Định hướng 5. Sử dụng định lí Menelaus

- **Cách 10.** Áp dụng định lí Menelaus cho $\triangle ABC$ với cát tuyến $MGD$, ta có:
$$\frac{DA}{DC} \cdot \frac{MC}{MB} \cdot \frac{GB}{GA} = 1.$$
Mà $\dfrac{GB}{GA} = 2$, $\dfrac{MC}{MB} = 1$ nên $\dfrac{DA}{DC} = \dfrac{1}{2} \Rightarrow DA = AC$. Vậy $G$ là trọng tâm $\triangle BCD$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/502/figures/fig-13-c10.svg' | relative_url }}" alt="Minh họa Cách 10 Bài toán 23">
  <figcaption>Cách 10</figcaption>
</figure>

---

### Định hướng 6. Sử dụng mặt phẳng tọa độ

- **Cách 11.** Chọn hệ trục tọa độ $Oxy$ với $A(0; 0)$, $B(b; c)$, $C(a; 0)$ ($c \ne 0$). Khi đó $M\left(\dfrac{a + b}{2}; \dfrac{c}{2}\right)$, $G\left(\dfrac{b}{3}; \dfrac{c}{3}\right)$. Phương trình đường thẳng $MG$: $(3a + b)y - cx - ac = 0$. Giao điểm với $y = 0$ cho $D(-a; 0)$. Suy ra $A$ là trung điểm $DC$, nên $G$ là trọng tâm $\triangle BCD$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/502/figures/fig-13-c11.svg' | relative_url }}" alt="Minh họa Cách 11 Bài toán 23">
  <figcaption>Cách 11</figcaption>
</figure>

*ĐẬU CÔNG NHO (GV THCS Cao Xuân Huy, Diễn Châu, Nghệ An)* &middot; *Nhận xét: LÊ MAI (Hà Nội)*

---

## Bài toán 25 *(Đề nghị)*
*Mời các bạn gửi lời giải Bài toán 25 dưới đây về Tòa soạn Tạp chí TH&TT trước ngày 31.5.2019.*

Cho hình vuông $ABCD$ và điểm $M$ trên cạnh $CD$ sao cho $CM = 2DM$. Gọi $E$ là giao điểm của $AM$ với $BD$, $N$ là trung điểm của $BC$. Chứng minh rằng $AM \perp EN$.

*PHAN ĐÌNH ÁNH (GV THCS Thạch Kim, Lộc Hà, Hà Tĩnh)*
