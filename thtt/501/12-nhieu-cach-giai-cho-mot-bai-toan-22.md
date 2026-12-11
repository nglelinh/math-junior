---
layout: thtt_article
title: "Nhiều cách giải cho một bài toán — Bài toán 22 & Bài toán 24"
slug: "12-nhieu-cach-giai-cho-mot-bai-toan-22"
section: "Nhiều cách giải cho một bài toán"
author: "Nguyễn Đức Tấn, Lê Mai & Đoàn Cát Nhơn"
issue: 501
month: 3
year: 2019
magazine_pages: "44–45"
lang: vi
permalink: /thtt/501/12-nhieu-cach-giai-cho-mot-bai-toan-22/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/501/photos/sec-nhieu-cach-giai.webp' | relative_url }}" alt="Chuyên mục Nhiều cách giải cho một bài toán">
</figure>

### Bài toán 22
*Trên đường tròn $(O, R)$ cho năm điểm phân biệt $A, B, C, D, E$ theo thứ tự đó, sao cho $AB = BC = DE = R$. Gọi $M, N$ lần lượt là trung điểm của $CD$ và $AE$. Hãy xác định giá trị lớn nhất có thể của chu vi tam giác $BMN$.*

*Nhận xét.* Không khó khăn lắm nhận ra tam giác $BMN$ đều. Như vậy mấu chốt của bài toán là xác định giá trị lớn nhất của một cạnh của tam giác $BMN$.

#### Định hướng 1
Đặt góc $\widehat{AON} = \alpha, 0 < \alpha < 90^\circ$. Tam giác $OBN$ có $OB = R$, $\widehat{BON} = \widehat{AON} + \widehat{AOB} = \alpha + 60^\circ$, $ON = OA \cos\alpha = R\cos\alpha$. Ta có $BN^2 = R^2\left(1 + \dfrac{\sqrt{3}}{2}\sin 2\alpha\right)$.

**Cách 1.** Theo giả thiết ta có các tam giác $OAB, OBC, ODE$ đều nên $\widehat{AOE} + \widehat{DOC} = 180^\circ$. Mà $2\widehat{DOC} + \widehat{DOC}$... (từ tổng các góc quanh $O$: $2\widehat{AON} + 2\widehat{COM} + 3 \cdot 60^\circ = 360^\circ \Rightarrow \widehat{AOE} + \widehat{DOC} = 180^\circ$), mặt khác $2\widehat{DCO} + \widehat{DOC} = 180^\circ$, nên $\widehat{AOE} = 2\widehat{DOC} \Rightarrow \widehat{AON} = \widehat{MCO}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/501/figures/fig-12-c1.svg' | relative_url }}" alt="Minh họa Cách 1 Bài toán 22">
</figure>

Từ đó $\triangle NOA = \triangle MCO$ (c.h–g.n) $\Rightarrow ON = CM \Rightarrow \triangle ONB = \triangle CMB$ (c.g.c) $\Rightarrow BN = BM$; $\widehat{OBN} = \widehat{CBM}$, mà $\widehat{OBC} = 60^\circ \Rightarrow \widehat{NBM} = 60^\circ$. Vậy tam giác $MBN$ đều. Áp dụng định lí côsin cho tam giác $OBN$:
$$BN^2 = OB^2 + ON^2 - 2OB \cdot ON \cos\widehat{BON} = R^2 + R^2\cos^2\alpha - 2R^2\cos\alpha\cos(\alpha + 60^\circ) = R^2\left(1 + \frac{\sqrt{3}}{2}\sin 2\alpha\right) \le R^2\left(1 + \frac{\sqrt{3}}{2}\right).$$
Đẳng thức xảy ra khi và chỉ khi $\sin 2\alpha = 1 \iff \alpha = 45^\circ$. Vậy $BN$ lớn nhất bằng $R\sqrt{1 + \dfrac{\sqrt{3}}{2}} = \dfrac{R(1 + \sqrt{3})}{2}$. Chu vi lớn nhất có thể của tam giác $BMN$ là $p = \dfrac{3R(1 + \sqrt{3})}{2}$.

*Chú thích.* Bài toán này là bài toán số 4 trong kỳ thi Olympic 30 tháng 4 năm 2001, toán lớp 10 và lời giải trên là đáp án của kỳ thi.

#### Định hướng 2
Đặt $\widehat{EON} = \alpha$, tam giác $OMN$ có $\widehat{MON} = 150^\circ$, $ON = R\cos\alpha, OM = R\sin\alpha$. Từ $MN^2 = R^2(1 + \sqrt{3}\sin\alpha\cos\alpha)$ suy ra lời giải bài toán.

**Cách 2.** Ta có tam giác $MBN$ đều (xem Cách 1). Đặt $\widehat{EON} = \alpha, 0^\circ < \alpha < 90^\circ$. Ta có $\widehat{MON} = \widehat{EON} + \widehat{DOM} + \widehat{DOE} = 90^\circ + 60^\circ = 150^\circ$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/501/figures/fig-12-c2.svg' | relative_url }}" alt="Minh họa Cách 2 Bài toán 22">
</figure>

Kẻ $NK$ vuông góc với $OM$ tại $K$, ta có $\widehat{NOK} = 180^\circ - 150^\circ = 30^\circ$. Suy ra $NK = \dfrac{1}{2}ON = \dfrac{R\cos\alpha}{2}$, $OK = ON\cos\widehat{NOK} = \dfrac{R\sqrt{3}\cos\alpha}{2}$. Vì $\widehat{AON} + \widehat{COM} = 90^\circ \Rightarrow \cos\widehat{COM} = \sin\widehat{AON}$, từ đó $KM = OK + OM = \dfrac{\sqrt{3}R\cos\alpha}{2} + R\sin\alpha$. Tam giác $KMN$ vuông tại $K$ nên:
$$MN^2 = NK^2 + KM^2 = \left(\frac{R\cos\alpha}{2}\right)^2 + \left(\frac{\sqrt{3}R\cos\alpha}{2} + R\sin\alpha\right)^2 = R^2(1 + \sqrt{3}\sin\alpha\cos\alpha) \le R^2\left(1 + \frac{\sqrt{3}}{2}\right).$$
Suy ra $MN \le \dfrac{R(1 + \sqrt{3})}{2}$, đạt được khi $\alpha = 45^\circ$. Chu vi lớn nhất là $p = \dfrac{3R(1 + \sqrt{3})}{2}$.

#### Định hướng 3
**Cách 3.** Dễ chứng minh được $AC = R\sqrt{3}$. Gọi $I$ là trung điểm của $CE$. Ta có $NI$ là đường trung bình của tam giác $ACE$ nên $NI = \dfrac{AC}{2} = \dfrac{R\sqrt{3}}{2}$ và $NI \parallel AC$. Tương tự $MI$ là đường trung bình của tam giác $CED$ nên $MI = \dfrac{ED}{2} = \dfrac{R}{2}$ và $MI \parallel ED$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/501/figures/fig-12-c3.svg' | relative_url }}" alt="Minh họa Cách 3 Bài toán 22">
</figure>

Xét ba điểm $I, M, N$ ta có $MN \le NI + MI = \dfrac{R(1 + \sqrt{3})}{2}$, từ đó $p \le \dfrac{3R(1 + \sqrt{3})}{2}$. Đẳng thức xảy ra khi và chỉ khi $I$ nằm giữa $M, N \Rightarrow MN \parallel AC \parallel ED$. Vậy chu vi lớn nhất có thể của tam giác $BMN$ là $p = \dfrac{3R(1 + \sqrt{3})}{2}$.

*Nguyễn Đức Tấn (TP. Hồ Chí Minh) & Lê Mai (Hà Nội)*

---

### Bài toán 24 (Mời bạn đọc giải)

*Mời các bạn gửi lời giải Bài toán 24 về Tòa soạn Tạp chí TH&TT trước ngày 30.4.2019.*

**Bài toán 24.** Giải phương trình:
$$2(x^2 + 2) = 5\sqrt{x^3 + 1}.$$
*Đoàn Cát Nhơn (GV THCS P. Bình Định, TX. An Nhơn, Bình Định)*
