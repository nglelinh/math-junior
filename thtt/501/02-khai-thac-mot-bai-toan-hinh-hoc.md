---
layout: thtt_article
title: "Khai thác một bài toán hình học"
slug: "02-khai-thac-mot-bai-toan-hinh-hoc"
section: "Dành cho Trung học cơ sở"
author: "Phan Đình Ánh (GV THCS Thạch Kim, Lộc Hà, Hà Tĩnh)"
issue: 501
month: 3
year: 2019
magazine_pages: "3–4"
lang: vi
permalink: /thtt/501/02-khai-thac-mot-bai-toan-hinh-hoc/
---

Việc khai thác các bài toán là thói quen cần thiết giúp học sinh sáng tạo, khám phá và phát hiện thêm những kiến thức mới. Sau đây là một ví dụ.

**Bài toán.** *Cho tam giác $ABC$ có trung tuyến $AM$. Đường thẳng $d$ bất kỳ đi qua trọng tâm $G$ cắt các cạnh $AB$ và $AC$ theo thứ tự tại $E$ và $F$. Chứng minh rằng:*
$$\frac{AB}{AE} + \frac{AC}{AF} = 3.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/501/figures/fig-02-h1.svg' | relative_url }}" alt="Tam giác ABC với trung tuyến AM và đường thẳng EF đi qua trọng tâm G">
</figure>

**Lời giải.** Kẻ $BI \parallel EF$, $CK \parallel EF$ ($I, K$ thuộc $AM$). Khi đó:
$$\frac{AB}{AE} = \frac{AI}{AG}; \qquad \frac{AC}{AF} = \frac{AK}{AG}.$$
Cộng vế theo vế ta được:
$$\frac{AB}{AE} + \frac{AC}{AF} = \frac{AI + AK}{AG}. \quad (1)$$
Mặt khác: $\triangle BIM = \triangle CKM$ (g.c.g) $\Rightarrow MI = MK$ (2).

Từ (1) và (2) suy ra:
$$\frac{AB}{AE} + \frac{AC}{AF} = 2 \cdot \frac{AM}{AG} = 3.$$
Vậy $\dfrac{AB}{AE} + \dfrac{AC}{AF} = 3$ (đpcm).

---

### Khai thác Bài toán

**Bài tập.** *Cho tam giác $ABC$ có trung tuyến $AM$. Đường thẳng bất kỳ đi qua trọng tâm $G$ luôn cắt các cạnh $AB$ và $AC$ theo thứ tự tại $E$ và $F$.*
- a) Tìm giá trị nhỏ nhất và giá trị lớn nhất của $S_{AEF}$.
- b) Tìm giá trị nhỏ nhất và giá trị lớn nhất của $S_{BCFE}$.
- c) Tìm giá trị nhỏ nhất của $S_{BEF} + S_{CEF}$.
- d) Tìm giá trị nhỏ nhất và giá trị lớn nhất của $S_{BCE} + S_{BCF}$.
- e) Tìm giá trị nhỏ nhất và giá trị lớn nhất của $S_{ABF} + S_{ACE}$.
- f) Tìm giá trị nhỏ nhất và giá trị lớn nhất của $S_{BME} + S_{CMF}$.

*($S_{XYZ}$ kí hiệu diện tích tam giác $XYZ$, $S_{XYZT}$ kí hiệu diện tích tứ giác $XYZT$).*

**Lời giải.**

#### a) Tìm giá trị nhỏ nhất của $S_{AEF}$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/501/figures/fig-02-h2.svg' | relative_url }}" alt="Tam giác ABC và đường thẳng EF qua trọng tâm G">
</figure>

Theo bất đẳng thức $(a + b)^2 \ge 4ab$, đẳng thức xảy ra khi và chỉ khi $a = b$ ta có:
$$\left(\frac{AB}{AE} + \frac{AC}{AF}\right)^2 \ge 4\frac{AB}{AE} \cdot \frac{AC}{AF} \iff 9 \ge 4\frac{S_{ABC}}{S_{AEF}} \iff S_{AEF} \ge \frac{4}{9}S_{ABC}.$$
Đẳng thức xảy ra $\iff \dfrac{AB}{AE} = \dfrac{AC}{AF} \iff d \parallel BC$.

Vậy $\min S_{AEF} = \dfrac{4}{9}S_{ABC} \iff d \parallel BC$.

*Tìm giá trị lớn nhất của $S_{AEF}$.* Từ kết quả bài toán ban đầu, đặt $\dfrac{AB}{AE} = x$ ($1 \le x \le 2$) thì $\dfrac{AC}{AF} = 3 - x$. Ta có:
$$\frac{S_{ABC}}{S_{AEF}} = \frac{AB \cdot AC}{AE \cdot AF} = x(3 - x) = (x - 1)(2 - x) + 2 \ge 2 \Rightarrow S_{AEF} \le \frac{1}{2}S_{ABC}.$$
Vậy $\max S_{AEF} = \dfrac{1}{2}S_{ABC} \iff \left[\begin{array}{l} E \equiv B \\ F \equiv C. \end{array}\right.$

#### b) Tìm giá trị nhỏ nhất và giá trị lớn nhất của $S_{BCFE}$

Ta có $S_{BCFE} = S_{ABC} - S_{AEF} \ge S_{ABC} - \dfrac{1}{2}S_{ABC} = \dfrac{1}{2}S_{ABC}$.

Vậy $\min S_{BCFE} = \dfrac{1}{2}S_{ABC} \iff \left[\begin{array}{l} E \equiv B \\ F \equiv C. \end{array}\right.$

Và $S_{BCFE} = S_{ABC} - S_{AEF} \le S_{ABC} - \dfrac{4}{9}S_{ABC} = \dfrac{5}{9}S_{ABC}$.

Vậy $\max S_{BCFE} = \dfrac{5}{9}S_{ABC} \iff d \parallel BC$.

#### c) Tìm giá trị nhỏ nhất của $S_{BEF} + S_{CEF}$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/501/figures/fig-02-h3.svg' | relative_url }}" alt="Các đường vuông góc AH, BP, MI, CN xuống đường thẳng EF">
</figure>

Kẻ $AH, BP, MI, CN$ cùng vuông góc với đường thẳng $EF$. Khi đó $BP + CN = 2MI$ (tính chất đường trung bình của hình thang).

Từ $\triangle AHG \backsim \triangle MIG$ (g.g) $\Rightarrow \dfrac{AH}{MI} = \dfrac{AG}{GM} = 2 \Rightarrow AH = 2MI$. (1)

Ta có:
$$S_{BEF} + S_{CEF} = \frac{1}{2}EF(BP + CN) = \frac{1}{2}EF \cdot 2MI = EF \cdot MI = \frac{1}{2}EF \cdot AH = S_{AEF}. \quad (2)$$
Lại có $S_{AEF} \ge \dfrac{4}{9}S_{ABC}$. (3)

Từ (1), (2), (3) suy ra $S_{BEF} + S_{CEF} \ge \dfrac{4}{9}S_{ABC}$.

Vậy $\min(S_{BEF} + S_{CEF}) = \dfrac{4}{9}S_{ABC} \iff d \parallel BC$.

#### d) Tìm giá trị nhỏ nhất và giá trị lớn nhất của $S_{BCE} + S_{BCF}$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/501/figures/fig-02-h4.svg' | relative_url }}" alt="Diện tích các tam giác BCE và BCF">
</figure>

Ta có:
$$S_{BCE} + S_{BCF} = 2S_{ABC} - 2S_{AEF} - (S_{BEF} + S_{CEF}) = 2S_{ABC} - 3S_{AEF}.$$
Do đó:
$$S_{BCE} + S_{BCF} \le 2S_{ABC} - 3 \cdot \frac{4}{9}S_{ABC} = \frac{2}{3}S_{ABC};$$
$$S_{BCE} + S_{BCF} \ge 2S_{ABC} - 3 \cdot \frac{1}{2}S_{ABC} = \frac{1}{2}S_{ABC}.$$
Vậy $\max(S_{BCE} + S_{BCF}) = \dfrac{2}{3}S_{ABC} \iff d \parallel BC$; $\min(S_{BCE} + S_{BCF}) = \dfrac{1}{2}S_{ABC} \iff \left[\begin{array}{l} E \equiv B \\ F \equiv C. \end{array}\right.$

#### e) Tìm $\min(S_{ABF} + S_{ACE})$

Ta có $S_{ABF} + S_{ACE} = S_{AEF} + S_{BEF} + S_{CEF} = 2S_{AEF}$. Đến đây trở lại câu a.

#### f) Tìm giá trị nhỏ nhất và giá trị lớn nhất của $S_{BME} + S_{CMF}$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/501/figures/fig-02-h5.svg' | relative_url }}" alt="Tam giác BME, CMF và các đường cao AH, MK">
</figure>

Kẻ $AH, MK$ cùng vuông góc với $EF$. Khi đó hai tam giác $AGH, MGK$ đồng dạng với nhau theo tỉ số $\dfrac{AH}{MK} = 2$, suy ra $S_{AEF} = 2S_{MEF}$.

Từ đó:
$$S_{BME} + S_{CMF} = S_{ABC} - \frac{3}{2}S_{AEF} \ge S_{ABC} - \frac{3}{2} \cdot \frac{1}{2}S_{ABC} = \frac{1}{4}S_{ABC};$$
$$S_{BME} + S_{CMF} = S_{ABC} - \frac{3}{2}S_{AEF} \le S_{ABC} - \frac{3}{2} \cdot \frac{4}{9}S_{ABC} = \frac{1}{3}S_{ABC}.$$
Vậy $\min(S_{BME} + S_{CMF}) = \dfrac{1}{4}S_{ABC} \iff \left[\begin{array}{l} E \equiv B \\ F \equiv C; \end{array}\right.$ $\max(S_{BME} + S_{CMF}) = \dfrac{1}{3}S_{ABC} \iff d \parallel BC$.

Mời các bạn khai thác thêm các bài toán mới từ bài toán xuất phát ban đầu.
