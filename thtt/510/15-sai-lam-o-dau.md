---
layout: thtt_article
title: "Sai lầm ở đâu? — Giải đáp Lời giải nào đúng? & Góc giữa hai mặt phẳng!"
issue: 510
volume: 56
month: "12"
year: 2019
section: "Sai lầm ở đâu?"
author: "Kihivi, Nguyễn Văn Xá"
pages: "47"
permalink: /thtt/510/sai-lam-o-dau/
lang: vi
---

<figure class="thtt-fig thtt-fig-banner">
  <img src="{{ '/public/thtt/510/photos/header-sai-lam-o-dau.webp' | relative_url }}" alt="Mục Sai lầm ở đâu?">
</figure>

## Giải đáp: Lời giải nào đúng? (Số 506)

*Kihivi*

**Phân tích sai lầm.** Góc $\varphi$ giữa hai mặt phẳng $(P)$ và $(Q)$ nằm trong đoạn $[0^\circ; 90^\circ]$, nhưng giá trị nhỏ nhất của $\varphi$ phụ thuộc vào vị trí tương đối giữa $(P)$ và đường thẳng $d \subset (Q)$, chứ không nhất thiết đạt được $0^\circ$. Cả hai bạn Trà My và Bân Bân đều ngộ nhận $\min\varphi = 0^\circ$ nên cả hai lời giải đều sai.

**Lời giải đúng.** Mặt phẳng $(P)$ có vectơ pháp tuyến $\vec{n}_P = (-2; 1; 2)$ và đường thẳng $d$ có vectơ chỉ phương $\vec{u} = (1; -2; -1)$. Do $d \subset (Q)$ nên $\vec{u} \perp \vec{n}_Q$, suy ra với $\vec{n}_Q = (a; b; -1)$ ta có:
$$a - 2b + 1 = 0 \iff a = 2b - 1.$$
Khi đó:
$$\cos\varphi = |\cos(\vec{n}_P, \vec{n}_Q)| = \frac{|-2a + b - 2|}{3\sqrt{a^2 + b^2 + 1}} = \frac{|b|}{\sqrt{5b^2 - 4b + 2}}.$$
Vì $\cos\varphi$ nghịch biến trên $\left[0; \frac{\pi}{2}\right]$, góc $\varphi$ đạt giá trị nhỏ nhất khi và chỉ khi $\cos\varphi$ đạt giá trị lớn nhất. Xét hàm số $f(t) = \frac{t}{\sqrt{5t^2 - 4t + 2}}$ trên $\mathbb{R}$, có đạo hàm:
$$f'(t) = \frac{-2t + 2}{(5t^2 - 4t + 2)^{3/2}} = 0 \iff t = 1.$$
Từ bảng biến thiên (với $\lim_{t \to -\infty} f(t) = -\frac{1}{\sqrt{5}}$, $\lim_{t \to +\infty} f(t) = \frac{1}{\sqrt{5}}$ và $f(1) = \frac{1}{\sqrt{3}}$), suy ra $\max_{\mathbb{R}} |f(t)| = f(1) = \frac{1}{\sqrt{3}}$. Do đó $\varphi$ nhỏ nhất khi $b = 1,\; a = 1$ (đáp án C).

## Đề mới: Góc giữa hai mặt phẳng!

*Nguyễn Văn Xá* (GV Trường THPT Yên Phong số 2, Bắc Ninh)

**Đề bài kiểm tra lớp 11A15.** Cho hình chóp tứ giác đều $S.ABCD$ có góc giữa hai mặt phẳng $(SAB)$ và $(SCD)$ bằng $60^\circ$. Tính góc giữa hai mặt phẳng $(SAD)$ và $(ABCD)$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/510/figures/hinh-18-sai-lam-o-dau-chop.svg' | relative_url }}" alt="Hình chóp tứ giác đều S.ABCD">
  <figcaption>Hình chóp tứ giác đều $S.ABCD$ trong lời giải của bạn Thu.</figcaption>
</figure>

**Lời giải của bạn Thu.** Gọi $d = (SAB) \cap (SCD)$. Vì $AB \parallel CD$ nên $d$ là đường thẳng đi qua $S$ và song song với $AB, CD$. Gọi $M, N$ lần lượt là trung điểm của $AB, CD$. Do các tam giác $SAB, SCD$ cân tại $S$ nên $SM \perp AB \Rightarrow SM \perp d$ và $SN \perp CD \Rightarrow SN \perp d$. Vì vậy góc giữa $(SAB)$ và $(SCD)$ là góc giữa hai đường thẳng $SM, SN$ và chính là góc $\widehat{MSN}$ trong tam giác $SMN$.

Vì $S.ABCD$ là hình chóp tứ giác đều nên $\triangle SMN$ cân tại $S$, lại có $\widehat{MSN} = 60^\circ$ nên $\triangle SMN$ đều, suy ra $\widehat{SMN} = 60^\circ$. Mặt khác $(SAB) \cap (ABCD) = AB$, $SM \perp AB$ và $MN \perp AB$ nên góc giữa $(SAB)$ và $(ABCD)$ là $\widehat{SMN} = 60^\circ$. Do tính đối xứng của hình chóp đều, góc giữa $(SAD)$ và $(ABCD)$ cũng bằng $60^\circ$.

*Theo các bạn, lời giải của bạn Thu có được điểm tối đa không? Sai lầm (nếu có) nằm ở đâu?*
