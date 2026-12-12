---
layout: thtt_article
title: "Nhiều cách giải cho một bài toán — Bài toán 5 & Đề bài toán 7"
slug: 13-nhieu-cach-giai-cho-mot-bai-toan
section: "Nhiều cách giải cho một bài toán"
author: "Cao Ngọc Toản, Lê Mai, Nguyễn Đễ"
issue: 484
month: "10"
year: 2017
magazine_pages: "42–43"
pages: [44, 45]
lang: vi
permalink: /thtt/484/13-nhieu-cach-giai-cho-mot-bai-toan/
---

## Bài toán 5
Cho hình chữ nhật $ABCD$. Gọi $H$ là hình chiếu vuông góc của $B$ trên $AC$; $M, N$ lần lượt là trung điểm của $AH, CD$. Chứng minh rằng $BM \perp MN$.

### Cách giải 1
*(Cao Ngọc Toản — GV THPT Tam Giang, Phong Điền, Thừa Thiên Huế)*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/484/figures/hinh-36-nhieu-cach-giai-h1.svg' | relative_url }}" alt="Hình 1: Cách giải 1 bài toán 5">
  <figcaption>Hình 1</figcaption>
</figure>

Qua $N$ kẻ đường thẳng song song $BC$ cắt $AB$ tại $P$, suy ra $P$ là trung điểm $AB$ và $BCNP$ là hình chữ nhật. Gọi $I = BN \cap CP$ thì $IB = IC = IN = IP$ $(1)$.
Mặt khác $MP$ là đường trung bình $\triangle ABH$ nên $MP \parallel BH \Rightarrow MP \perp AC \Rightarrow \triangle MPC$ vuông tại $M \Rightarrow IM = IP = IC$ $(2)$.
Từ $(1)$ và $(2)$ suy ra $IB = IN = IM \Rightarrow BM \perp MN$.

### Cách giải 2

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/484/figures/hinh-37-nhieu-cach-giai-h2.svg' | relative_url }}" alt="Hình 2: Cách giải 2 bài toán 5">
  <figcaption>Hình 2</figcaption>
</figure>

Qua $M$ kẻ đường song song $BH$ cắt $AB$ tại $P$; kẻ $NQ \perp AC$ tại $Q$. Do $\triangle AMP = \triangle CQN$ nên $AM = MH = QC$ và $PM = QN = \dfrac{BH}{2}$ ($PM \parallel QN$). Ta có:
$$\begin{aligned}
BM^2 + MN^2 &= BH^2 + MH^2 + NQ^2 + MQ^2 = BH^2 + \frac{AH^2}{4} + MP^2 + HC^2 \\
&= BH^2 + HC^2 + \frac{AH^2 + BH^2}{4} = BC^2 + \frac{AB^2}{4} = BC^2 + CN^2 = BN^2.
\end{aligned}$$
Vậy $BM \perp MN$.

### Cách giải 3
Từ $\triangle BHA \backsim \triangle CHB \Rightarrow BH^2 = AH \cdot CH = 2MH \cdot MQ \Rightarrow \dfrac{MH}{BH} = \dfrac{BH}{2MQ} = \dfrac{PM}{QM}$.
Suy ra $\triangle BMH \backsim \triangle QPM \Rightarrow \widehat{MBH} = \widehat{MQP}$. Mà $\widehat{MBH} = \widehat{BMP}$ và $\widehat{MQP} = \widehat{NMQ}$, suy ra $\widehat{BMP} = \widehat{NMQ} \Rightarrow \widehat{BMN} = 90^\circ \Rightarrow BM \perp MN$.

### Cách giải 4 (Vectơ)
$$\begin{aligned}
4\overrightarrow{BM}\cdot\overrightarrow{MN} &= (\overrightarrow{BA} + \overrightarrow{BH})(\overrightarrow{MD} + \overrightarrow{MC}) = \overrightarrow{BA}\cdot\overrightarrow{MD} + \overrightarrow{BA}\cdot\overrightarrow{MC} + \overrightarrow{BH}\cdot\overrightarrow{MD} \\
&= \overrightarrow{BA}\cdot\overrightarrow{MA} + \overrightarrow{BA}\cdot\overrightarrow{MB} + \overrightarrow{BH}\cdot\overrightarrow{CD} = \overrightarrow{BA}\cdot\overrightarrow{MA} + \overrightarrow{BA}(\overrightarrow{MB} + \overrightarrow{BH}) \\
&= \overrightarrow{BA}\cdot\overrightarrow{MA} + \overrightarrow{BA}\cdot\overrightarrow{MH} = \overrightarrow{BA}\cdot\overrightarrow{MA} + \overrightarrow{BA}(-\overrightarrow{MA}) = 0 \Rightarrow BM \perp MN.
\end{aligned}$$

### Cách giải 5 (Tọa độ)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/484/figures/hinh-38-nhieu-cach-giai-h3.svg' | relative_url }}" alt="Hình 3: Cách giải 5 bằng hệ tọa độ">
  <figcaption>Hình 3</figcaption>
</figure>

Chọn hệ trục tọa độ với $B \equiv O(0; 0)$, $A(0; a)$, $C(b; 0)$, $D(b; a)$, $N\!\left(b; \dfrac{a}{2}\right)$.
Phương trình $AC: ax + by - ab = 0$ và $BH: bx - ay = 0$ cho $H\!\left(\dfrac{a^2b}{a^2 + b^2}; \dfrac{ab^2}{a^2 + b^2}\right)$, suy ra trung điểm $M\!\left(\dfrac{a^2b}{2(a^2 + b^2)}; \dfrac{a^3 + 2ab^2}{2(a^2 + b^2)}\right)$.
Tính tích vô hướng:
$$\overrightarrow{BM}\cdot\overrightarrow{MN} = \frac{a^4b^2 + 2a^2b^4}{4(a^2 + b^2)^2} - \frac{a^4b^2 + 2a^2b^4}{4(a^2 + b^2)^2} = 0 \Rightarrow BM \perp MN.$$

### Cách giải 6
*(Lê Nguyễn Huyền Châu — 12 Toán 2, THPT chuyên Quốc học Huế)*

Chuẩn hóa $BA = 1, BC = a$. Khi đó $BH = \dfrac{a}{\sqrt{a^2 + 1}}$, $AH = \dfrac{1}{\sqrt{a^2 + 1}}$, nên:
$$BM^2 = BH^2 + \frac{AH^2}{4} = \frac{4a^2 + 1}{4(a^2 + 1)}, \qquad BN^2 = a^2 + \frac{1}{4}, \qquad CM = \frac{2a^2 + 1}{2\sqrt{a^2 + 1}}.$$
Áp dụng định lí côsin cho $\triangle MCN$:
$$MN^2 = CM^2 + CN^2 - 2CM \cdot CN \cos\widehat{ACD} = \frac{4a^4 - 1}{4(a^2 + 1)} + \frac{1}{4}.$$
Cộng lại được $BM^2 + MN^2 = \dfrac{4a^2(a^2 + 1)}{4(a^2 + 1)} + \dfrac{1}{4} = a^2 + \dfrac{1}{4} = BN^2 \Rightarrow BM \perp MN$.

### Cách giải 7
*(Đoàn Phú Thành, THPT chuyên Hưng Yên; Trương Quang An, Quảng Ngãi)*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/484/figures/hinh-39-nhieu-cach-giai-h4.svg' | relative_url }}" alt="Hình 4: Cách giải 7 dùng trực tâm tam giác BMC">
  <figcaption>Hình 4</figcaption>
</figure>

Gọi $I$ là trung điểm $BH$. Đường trung bình $MI$ của $\triangle HAB$ thỏa $MI \parallel AB$ và $MI = \dfrac{1}{2}AB = NC$ ($MI \parallel NC$), nên $MNCI$ là hình bình hành $\Rightarrow MN \parallel IC$.
Vì $MI \perp BC$ và $BI \perp MC$, $I$ là trực tâm $\triangle BMC \Rightarrow CI \perp BM$. Kết hợp $MN \parallel IC$ suy ra $BM \perp MN$.
*(Lê Mai — Hà Nội tổng kết và hoan nghênh các bạn đã gửi lời giải.)*

---

## Đề Bài toán 7
*(Hạn gửi lời giải về Tòa soạn trước ngày 30/11/2017)*

**Bài toán 7.** Cho $\triangle ABC$ ($BC = a, AC = b, AB = c$) thỏa mãn $\cos B = \dfrac{R - r}{R}$ (trong đó $R, r$ lần lượt là bán kính đường tròn ngoại tiếp và nội tiếp tam giác). Tìm hệ thức liên hệ giữa các cạnh $a, b, c$.
*(Nguyễn Đễ — Hải Phòng)*
