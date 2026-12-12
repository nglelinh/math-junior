---
layout: thtt_article
title: "Nhiều cách giải cho một bài toán (Bài toán 22 & Bài toán 24)"
slug: 12-nhieu-cach-giai-cho-mot-bai-toan
section: "Nhiều cách giải cho một bài toán"
author: "Nguyễn Đức Tấn, Lê Mai & Đoàn Cát Nhơn"
issue: 501
month: "03"
year: 2019
magazine_pages: "44–45"
pages: [46, 47]
lang: vi
permalink: /thtt/501/12-nhieu-cach-giai-cho-mot-bai-toan/
---

<figure class="thtt-fig">
<img src="{{ '/public/thtt/501/photos/header-nhieu-cach-giai.webp' | relative_url }}" alt="Mục Nhiều cách giải cho một bài toán">
</figure>

### Bài toán 22

*Trên đường tròn $(O, R)$ cho năm điểm phân biệt $A, B, C, D, E$ theo thứ tự đó, sao cho $AB = BC = DE = R$. Gọi $M, N$ lần lượt là trung điểm của $CD$ và $AE$. Hãy xác định giá trị lớn nhất có thể của chu vi tam giác $BMN$.*

**Nhận xét.** Ta dễ dàng chứng minh được $\triangle BMN$ đều; mấu chốt bài toán là tìm giá trị lớn nhất của một cạnh tam giác $BMN$.

#### Cách 1 *(Đáp án Olympic 30/4 năm 2001, lớp 10)*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/501/figures/hinh-38-nhieu-cach-1.svg' | relative_url }}" alt="Đường tròn (O, R) với 5 điểm A, B, C, D, E và trung điểm M, N - Cách 1">
<figcaption>Hình vẽ Cách 1.</figcaption>
</figure>

Theo giả thiết, $\triangle OAB, \triangle OBC, \triangle ODE$ đều nên $\widehat{AOE} + \widehat{DOC} = 180^\circ$. Mà $2\widehat{DOC} + \widehat{DOC}$ (nhầm in ở bản gốc: $2\widehat{OCD} + \widehat{DOC} = 180^\circ$) nên $\widehat{AOE} = 2\widehat{MCO} \Rightarrow \widehat{AON} = \widehat{MCO}$.

Suy ra $\triangle NOA = \triangle MCO$ (c.h–g.n) $\Rightarrow ON = CM \Rightarrow \triangle ONB = \triangle CMB$ (c.g.c) $\Rightarrow BN = BM$ và $\widehat{OBN} = \widehat{CBM}$, mà $\widehat{OBC} = 60^\circ \Rightarrow \widehat{NBM} = 60^\circ$. Vậy $\triangle MBN$ đều.

Đặt $\widehat{AON} = \alpha$ ($0^\circ < \alpha < 90^\circ$). Trong $\triangle OBN$ có $OB = R, ON = R\cos\alpha, \widehat{BON} = \alpha + 60^\circ$. Áp dụng định lí côsin:

$$BN^2 = R^2 + R^2\cos^2\alpha - 2R^2\cos\alpha\cos(\alpha + 60^\circ) = R^2\left(1 + \frac{\sqrt{3}}{2}\sin 2\alpha\right) \le R^2\left(1 + \frac{\sqrt{3}}{2}\right).$$

Đẳng thức xảy ra khi $\sin 2\alpha = 1 \Leftrightarrow \alpha = 45^\circ$. Khi đó $BN_{\max} = \dfrac{R(1 + \sqrt{3})}{2}$, nên chu vi lớn nhất của $\triangle BMN$ là $p = \dfrac{3R(1 + \sqrt{3})}{2}$.

#### Cách 2

<figure class="thtt-fig">
<img src="{{ '/public/thtt/501/figures/hinh-39-nhieu-cach-2.svg' | relative_url }}" alt="Đường tròn (O, R) với đường vuông góc NK xuống OM - Cách 2">
<figcaption>Hình vẽ Cách 2.</figcaption>
</figure>

Đặt $\widehat{EON} = \alpha$ ($0^\circ < \alpha < 90^\circ$). Ta có $\widehat{MON} = \widehat{EON} + \widehat{DOM} + \widehat{DOE} = 90^\circ + 60^\circ = 150^\circ$.

Kẻ $NK \perp OM$ tại $K$, có $\widehat{NOK} = 30^\circ$, nên $NK = \dfrac{R\cos\alpha}{2}$, $OK = \dfrac{R\sqrt{3}\cos\alpha}{2}$, $OM = R\sin\alpha \Rightarrow KM = \dfrac{\sqrt{3}R\cos\alpha}{2} + R\sin\alpha$.

Theo định lí Pythagore trong $\triangle KMN$:

$$MN^2 = NK^2 + KM^2 = R^2(1 + \sqrt{3}\sin\alpha\cos\alpha) \le R^2\left(1 + \frac{\sqrt{3}}{2}\right) \Rightarrow MN \le \frac{R(1 + \sqrt{3})}{2}.$$

Đẳng thức xảy ra khi $\alpha = 45^\circ$, suy ra $p_{\max} = \dfrac{3R(1 + \sqrt{3})}{2}$.

#### Cách 3

<figure class="thtt-fig">
<img src="{{ '/public/thtt/501/figures/hinh-40-nhieu-cach-3.svg' | relative_url }}" alt="Đường tròn (O, R) với trung điểm I của CE - Cách 3">
<figcaption>Hình vẽ Cách 3.</figcaption>
</figure>

Dễ chứng minh $AC = R\sqrt{3}$. Gọi $I$ là trung điểm của $CE$. Ta có $NI$ là đường trung bình của $\triangle ACE$ nên $NI = \dfrac{AC}{2} = \dfrac{R\sqrt{3}}{2}$ và $NI \parallel AC$; $MI$ là đường trung bình của $\triangle CED$ nên $MI = \dfrac{ED}{2} = \dfrac{R}{2}$ và $MI \parallel ED$.

Theo bất đẳng thức tam giác: $MN \le NI + MI = \dfrac{R(1 + \sqrt{3})}{2}$, suy ra $p \le \dfrac{3R(1 + \sqrt{3})}{2}$. Đẳng thức xảy ra khi $I$ nằm giữa $M, N$ (tức $MN \parallel AC \parallel ED$).

*Nguyễn Đức Tấn (TP. Hồ Chí Minh) — Nhận xét: Lê Mai (Hà Nội)*

---

### Bài toán 24 *(Đề xuất)*

*Giải phương trình:*

$$2(x^2 + 2) = 5\sqrt{x^3 + 1}.$$

*Đoàn Cát Nhơn (GV THCS P. Bình Định, TX. An Nhơn, Bình Định)*
