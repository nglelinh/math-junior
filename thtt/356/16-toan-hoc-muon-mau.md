---
layout: thtt_article
title: "Sắp xếp 2007 đèn ba màu & Giải đáp bài «Phân chia hình vuông thành các tam giác có diện tích bằng nhau»"
slug: "16-toan-hoc-muon-mau"
section: "Toán học muôn màu"
author: "Phi Phi"
issue: 356
month: "02"
year: 2007
magazine_pages: "30"
pages: "30"
lang: vi
permalink: /thtt/356/16-toan-hoc-muon-mau/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/356/photos/banner-muon-mau.webp' | relative_url }}" alt="Chuyên mục Toán học muôn màu">
</figure>

## Sắp xếp 2007 đèn ba màu

Để chào mừng xuân mới 2007 người ta dự định sắp xếp $2007$ chiếc đèn theo một vòng tròn lớn ở một quảng trường, mỗi đèn có một trong ba màu Tím, Đỏ, Lam sao cho màu Tím là ít nhất. Hai cách sắp xếp đèn coi là như nhau nếu qua một phép quay quanh tâm vòng tròn một góc là bội nào đó của $\dfrac{360^\circ}{2007}$ thì cách xếp này giống hệt cách xếp kia.

**Dành cho bạn đọc**

1) Có bao nhiêu cách sắp xếp đèn màu nếu có không quá ba đèn cùng màu liền nhau?
2) Có bao nhiêu cách sắp xếp đèn màu nếu có không quá bốn đèn cùng màu liền nhau?

## Giải đáp bài «Phân chia hình vuông thành các tam giác có diện tích bằng nhau» *(Đề đăng trên THTT số 353 tháng 11.2006)*

1) Chia cạnh $AB$ và cạnh $CD$ của hình vuông $ABCD$ thành $n$ đoạn bằng nhau bởi các điểm theo thứ tự $A_0 \equiv A, A_1, A_2, \dots, A_n \equiv B$ và $D_0 \equiv D, D_1, D_2, \dots, D_n \equiv C$ (hình 1 ứng với $n = 5$). Nối $A_iD_i$ và $A_{i-1}D_i$ ($i = 1, 2, \dots, n$) ta được $2n$ tam giác bằng nhau.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/356/figures/muon-mau-hinh-1.svg' | relative_url }}" alt="Hình 1 — Phân chia hình vuông ABCD thành 2n tam giác bằng nhau (n = 5)">
  <figcaption>Hình 1</figcaption>
</figure>

2) Có bốn đỉnh hình vuông thuộc ba tam giác nên phải có ít nhất hai đỉnh cùng thuộc một tam giác, chẳng hạn là $C, D$. Giả sử tam giác cần tìm là $MCD$, có $\dfrac{ED \cdot DC}{AD \cdot DC} = \dfrac{S_{MCD}}{S_{ABCD}} = \dfrac{1}{3}$, suy ra điểm $M$ phải thuộc đoạn $EF$ thỏa mãn $ED = \dfrac{2}{3}AD$ và $EF \parallel AB$. Để phân chia đa giác $MDABC$ thành hai tam giác thì hoặc $M$ thuộc đường chéo $BD$ (hay $AC$), hoặc $M$ trùng với $F$ (hay $E$).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/356/figures/muon-mau-hinh-2.svg' | relative_url }}" alt="Hình 2 — Chứng minh không thể chia hình vuông thành 3 tam giác có diện tích bằng nhau">
  <figcaption>Hình 2</figcaption>
</figure>

- Nếu $M$ thuộc $BD$ thì $S_{ADB} = \dfrac{S_{ABCD}}{2} > \dfrac{S_{ABCD}}{3}$.
- Nếu $M$ trùng với $F$ thì không thể kẻ $BD$ (theo trên) nên chỉ kẻ được $AF$, nhưng $S_{ADF} = \dfrac{AD \cdot EF}{2} = \dfrac{S_{ABCD}}{2} > \dfrac{S_{ABCD}}{3}$.

Vậy không thể phân chia một hình vuông thành ba tam giác có diện tích bằng nhau. Người ta đã chứng minh rằng không thể phân chia một hình vuông thành một số lẻ các tam giác có diện tích bằng nhau *(Định lí Monsky)*.

**Nhận xét.** Các bạn giải bài đều có kết luận đúng nhưng phần lớn lập luận không chặt chẽ. Các bạn có lời giải tốt: 1) *Đỗ Thị Thu Thảo* (11T1, THPT chuyên Nguyễn Trãi, Hải Dương); 2) *Dương Văn An* (11A1, THPT Châu Thành, Bà Rịa – Vũng Tàu); 3) *Lương Xuân Huy* (10A1, THPT Tiên Lữ, Hưng Yên).

*PHI PHI*
