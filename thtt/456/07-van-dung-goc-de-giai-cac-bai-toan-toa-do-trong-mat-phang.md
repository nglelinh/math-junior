---
layout: thtt_article
title: "Vận dụng góc để giải các bài toán tọa độ trong mặt phẳng"
slug: "07-van-dung-goc-de-giai-cac-bai-toan-toa-do-trong-mat-phang"
section: "Chuẩn bị cho kì thi THPT Quốc gia"
author: "Trịnh Ba (GV THPT chuyên Hoàng Lê Kha, Tây Ninh)"
issue: 456
month: "06"
year: 2015
magazine_pages: "6–9, tiếp tr. 10"
pages: "6–10"
lang: vi
permalink: /thtt/456/07-van-dung-goc-de-giai-cac-bai-toan-toa-do-trong-mat-phang/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/456/photos/header-thptqg.webp' | relative_url }}" alt="Chuẩn bị cho kì thi THPT Quốc gia">
</figure>

Bài viết trình bày cách sử dụng góc giữa hai đường thẳng để giải các bài toán hình học tọa độ trong mặt phẳng $Oxy$ thường gặp ở kì thi THPT Quốc gia.

## I. Cơ sở lý thuyết

1. Góc giữa hai vectơ khác $\vec{0}$: $\cos(\vec{a}, \vec{b}) = \dfrac{\vec{a}\cdot\vec{b}}{|\vec{a}||\vec{b}|}$.
2. Góc giữa hai đường thẳng cắt nhau không vượt quá $90^\circ$.
3. Nếu hai đường thẳng $a, b$ có VTPT $\vec{n}_1, \vec{n}_2$ (hoặc VTCP $\vec{u}_1, \vec{u}_2$) thì:

$$\cos(a, b) = \frac{|\vec{n}_1 \cdot \vec{n}_2|}{|\vec{n}_1||\vec{n}_2|} = \frac{|\vec{u}_1 \cdot \vec{u}_2|}{|\vec{u}_1||\vec{u}_2|}.$$

## II. Một số thí dụ

**Thí dụ 1** *(Đề thi mẫu Bộ GD&amp;ĐT năm 2015).* Trong $Oxy$, cho $\triangle OAB$ có $A, B \in \Delta: 4x + 3y - 12 = 0$ và $K(6; 6)$ là tâm đường tròn bàng tiếp góc $O$. Gọi $C \in \Delta$ sao cho $AC = AO$ và $C, B$ khác phía so với $A$. Biết $x_C = \dfrac{24}{5}$, tìm tọa độ $A, B$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/456/figures/toado-h1.svg' | relative_url }}" alt="Hình 1 — Thí dụ 1">
  <figcaption>Hình 1</figcaption>
</figure>

*Lời giải (h.1).* Vì $C \in \Delta$ nên $C\left(\dfrac{24}{5}; -\dfrac{12}{5}\right)$. Trung điểm $CO$ là $M\left(\dfrac{12}{5}; -\dfrac{6}{5}\right)$. Đường trung trực $d$ của $CO$ đi qua $M$ và vuông góc với $CO: x + 2y = 0$, nên $d: 2x - y - 6 = 0$. Giao $d \cap \Delta$ cho $A(3; 0)$. Ta có $\cos\widehat{AOK} = \dfrac{|3\cdot 6 + 0\cdot 6|}{3 \cdot 6\sqrt{2}} = \dfrac{\sqrt{2}}{2} \Rightarrow \widehat{AOK} = 45^\circ \Rightarrow \widehat{AOB} = 90^\circ$. Đường thẳng $OB \perp OA$ có phương trình $x = 0$, giao $\Delta$ cho $B(0; 4)$.

**Thí dụ 2** *(Đề ĐH Khối A năm 2014).* Cho hình vuông $ABCD$ có $M(1; 2)$ là trung điểm $AB$, $N(2; -1)$ thuộc $AC$ sao cho $AN = 3NC$. Viết phương trình đường thẳng $CD$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/456/figures/toado-h2.svg' | relative_url }}" alt="Hình 2 — Thí dụ 2">
  <figcaption>Hình 2</figcaption>
</figure>

*Lời giải (h.2).* Gọi $P = MN \cap CD$, $H$ đối xứng $M$ qua tâm hình vuông. Do $\dfrac{MN}{NP} = \dfrac{AM}{PC} = \dfrac{AN}{NC} = 3 \Rightarrow \overrightarrow{MN} = 3\overrightarrow{NP}$, suy ra $P\left(\dfrac{7}{3}; -2\right)$. Với cạnh hình vuông bằng $a$, ta có $MH = a, HP = \dfrac{a}{3}, MP = \dfrac{a\sqrt{10}}{3} \Rightarrow \cos\alpha = \dfrac{HP}{MP} = \dfrac{1}{\sqrt{10}}$ ($\alpha = \widehat{MPH}$).

Gọi $\vec{u} = (a; b) \neq \vec{0}$ là VTCP của $CD$; với $\overrightarrow{MN} = (1; -3)$ ta có $\dfrac{|a - 3b|}{\sqrt{10}\sqrt{a^2 + b^2}} = \dfrac{1}{\sqrt{10}} \Leftrightarrow 4b^2 - 3ab = 0 \Leftrightarrow b = 0$ hoặc $b = \dfrac{3}{4}a$. Thu được hai phương trình tham số của $CD$:
- $\begin{cases} x = \frac{7}{3} + t \\ y = -2 \end{cases}$ hoặc $\begin{cases} x = \frac{7}{3} + 4t \\ y = -2 + 3t. \end{cases}$

**Thí dụ 3** *(Đề ĐH Khối A năm 2012).* Cho hình vuông $ABCD$, $M\left(\dfrac{11}{2}; \dfrac{1}{2}\right)$ là trung điểm $BC$, $N \in CD$ sao cho $CN = 2ND$, và đường thẳng $AN: 2x - y - 3 = 0$. Tìm tọa độ $A$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/456/figures/toado-h3.svg' | relative_url }}" alt="Hình 3 — Thí dụ 3">
  <figcaption>Hình 3</figcaption>
</figure>

*Lời giải (h.3).* Ta có $\tan(\widehat{DAN} + \widehat{BAM}) = \dfrac{\frac{1}{3} + \frac{1}{2}}{1 - \frac{1}{3}\cdot\frac{1}{2}} = 1 \Rightarrow \widehat{DAN} + \widehat{BAM} = 45^\circ \Rightarrow \widehat{MAN} = 45^\circ$. Đường thẳng $AN$ có VTPT $\vec{n} = (2; -1)$. Gọi $\vec{m} = (a; b)$ là VTPT của $AM$, từ $\cos 45^\circ = \dfrac{|2a - b|}{\sqrt{5}\sqrt{a^2 + b^2}}$ suy ra $3a^2 - 8ab - 3b^2 = 0 \Leftrightarrow a = 3b$ hoặc $b = -3a$.
- Với $a = 3b$: $AM: 3x + y - 17 = 0 \Rightarrow A(4; 5)$.
- Với $b = -3a$: $AM: x - 3y - 4 = 0 \Rightarrow A(1; -1)$.

**Thí dụ 4** *(Đề ĐH Khối D năm 2012).* Cho hình chữ nhật $ABCD$ có $AC: x + 3y = 0$, $AD: x - y + 4 = 0$ và $BD$ qua $M\left(-\dfrac{1}{3}; 1\right)$. Tìm tọa độ các đỉnh $A, B, C, D$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/456/figures/toado-h4.svg' | relative_url }}" alt="Hình 4 — Thí dụ 4">
  <figcaption>Hình 4</figcaption>
</figure>

*Lời giải (h.4).* Giao $AC \cap AD$ cho $A(-3; 1)$. Ta có $\cos\widehat{DAC} = \dfrac{|1\cdot 1 + 3\cdot(-1)|}{\sqrt{10}\cdot\sqrt{2}} = \dfrac{1}{\sqrt{5}}$. Vì $\widehat{ADB} = \widehat{DAC}$, gọi $\vec{n} = (a; b)$ là VTPT của $BD$, ta được $\dfrac{|a - b|}{\sqrt{2(a^2 + b^2)}} = \dfrac{1}{\sqrt{5}} \Leftrightarrow 3a^2 - 10ab + 3b^2 = 0 \Leftrightarrow a = 3b$ hoặc $b = 3a$ (loại vì song song/trùng $AC$). Với $a = 3b$, $BD: 3x + y = 0$. Suy ra tâm $I = AC \cap BD = (0; 0)$, $D = AD \cap BD = (-1; 3)$, $B(1; -3)$ và $C(3; -1)$.

**Thí dụ 5** *(Đề ĐH Khối B năm 2013).* Cho hình thang cân $ABCD$ có $AC \perp BD$ và $AD = 3BC$. Biết $BD: x + 2y - 6 = 0$ và trực tâm $\triangle ABD$ là $H(-3; 2)$. Tìm tọa độ $C, D$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/456/figures/toado-h5.svg' | relative_url }}" alt="Hình 5 — Thí dụ 5">
  <figcaption>Hình 5</figcaption>
</figure>

*Lời giải (h.5).* Gọi $I = AC \cap BD$. Do $\triangle IBC$ và $\triangle BHC$ vuông cân nên $I$ là trung điểm $HC$, còn $H$ là trung điểm $AC$ (vì $AD = 3BC \Rightarrow IA = 3IC$). Đường thẳng $AC$ qua $H$ vuông góc $BD$ có phương trình $2x - y + 8 = 0$, giao $BD$ tại $I(-2; 4)$. Suy ra $C(-1; 6)$ và $A(-5; -2)$.

Góc giữa $AD$ và $BD$ là $\widehat{ADB} = 45^\circ$. Gọi $\vec{n} = (a; b)$ là VTPT của $AD$, ta có $\dfrac{|a + 2b|}{\sqrt{5(a^2 + b^2)}} = \dfrac{1}{\sqrt{2}} \Leftrightarrow 3a^2 - 8ab - 3b^2 = 0 \Leftrightarrow a = 3b$ hoặc $b = -3a$.
- Với $a = 3b$: $AD: 3x + y + 17 = 0 \Rightarrow D(-9; 7)$.
- Với $b = -3a$: $AD: x - 3y - 1 = 0 \Rightarrow D(4; 1)$.

## Bài luyện tập

**1** *(Đề ĐH Khối D năm 2014).* Cho $\triangle ABC$ có chân phân giác trong góc $A$ là $D(1; -1)$, $AB: 3x + 2y - 9 = 0$, tiếp tuyến tại $A$ của $(ABC)$ là $x + 2y - 7 = 0$. Viết phương trình đường thẳng $BC$.

**2** *(Đề thi thử 2015, THPT Lương Thế Vinh – Hà Nội).* Cho hình chữ nhật $ABCD$ có diện tích $15$, $AB: x - 2y = 0$, trọng tâm $\triangle BCD$ là $G\left(\dfrac{16}{3}; \dfrac{13}{3}\right)$. Tìm tọa độ bốn đỉnh biết $y_B > 3$.

**3.** Cho hình vuông $ABCD$, $F\left(\dfrac{11}{2}; 3\right)$ là trung điểm $AD$, $E$ là trung điểm $AB$, $K \in DC$ sao cho $KD = 3KC$. Đường thẳng $EK: 19x - 8y - 18 = 0$. Tìm tọa độ đỉnh $C$ biết $x_E < 3$.
