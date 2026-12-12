---
layout: thtt_article
title: "Phương pháp lùi vô hạn"
slug: "02-phuong-phap-lui-vo-han"
section: "Dành cho Trung học cơ sở"
author: "Phan Thanh Quang (Tp. Hồ Chí Minh)"
issue: 310
month: "04"
year: 2003
magazine_pages: "1–2"
pages: "1–2"
lang: vi
permalink: /thtt/310/02-phuong-phap-lui-vo-han/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/310/photos/banner-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho các bạn Trung học cơ sở">
</figure>

Phương pháp lùi vô hạn là một kĩ thuật chứng minh do nhà toán học Pháp Phec-ma (Fermat: 1601–1665) tìm ra khi ông chứng minh rằng phương trình $x^4 + y^4 = z^4$ $(1)$ không có nghiệm nguyên dương. Ý tưởng như sau: giả sử có $3$ số nguyên dương $x_0, y_0, z_0$ thỏa mãn $(1)$, ta sẽ tìm được $3$ số nguyên dương $x_1, y_1, z_1$ cũng thỏa mãn $(1)$ mà $z_1 < z_0$. Tiếp tục như thế ta có dãy vô hạn các số nguyên dương $z_0 > z_1 > z_2 > \dots$ nhưng từ $1$ đến $z_0$ chỉ có hữu hạn số nguyên dương. Điều mâu thuẫn này chứng tỏ PT $(1)$ không có nghiệm nguyên dương.

## 1. Chứng minh phương trình $x^4 + y^4 = t^2$ vô nghiệm nguyên dương

Dưới đây trình bày tóm tắt chứng minh PT $x^4 + y^4 = t^2$ $(2)$ vô nghiệm nguyên dương bằng phương pháp lùi vô hạn.

**a)** Trước hết đặt $x^2 = u, y^2 = v$ để giải PT $u^2 + v^2 = t^2$ $(3)$. Ta chỉ xét các nghiệm nguyên tố cùng nhau, nghĩa là $(u, v) = (u, t) = (v, t) = 1 \iff (x, y) = (x, t) = (y, t) = 1$. Viết PT $(3)$ dưới dạng:
$$\frac{u}{t - v} = \frac{t + v}{u} \qquad (4) \quad (\text{dễ thấy } 0 < t - v < u < t + v).$$

Giả sử $\dfrac{u}{t - v} = \dfrac{m}{n}$ tối giản, nghĩa là $(m, n) = 1$, $m > n$. Lúc đó $u = mk, t - v = nk$ ($k$ nguyên dương), thay vào $(4)$ và giản ước suy ra $u : v : t = 2mn : (m^2 - n^2) : (m^2 + n^2)$. Đặt $d = (m^2 - n^2, m^2 + n^2) \implies d$ là ước của $(2m^2, 2n^2) = 2(m, n) = 2 \implies d = 1$ hoặc $d = 2$. Nếu trong $2$ số $m, n$ có một chẵn, một lẻ thì $d = 1$; nếu cả hai số lẻ ta đặt $m + n = 2m', m - n = 2n'$ thì có $(m', n') = 1$ và $u = m'^2 - n'^2$, $v = 2m'n'$, $t = m'^2 + n'^2$, trong đó $m', n'$ một chẵn một lẻ.

Tóm lại PT $(3)$ có các nghiệm nguyên tố cùng nhau là $u = 2mn$, $v = m^2 - n^2$, $t = m^2 + n^2$ với $(m, n) = 1$, một chẵn một lẻ.

**b)** Xét PT $(2)$. Nếu $m$ chẵn, $n$ lẻ thì $y^2 = v = m^2 - n^2$ có dạng $4k + 3$, không xảy ra $\implies$ chỉ có thể $m$ lẻ, $n$ chẵn. Từ $x^2 = u = 2mn$ với $(m, n) = 1$, suy ra $m = a^2, n = 2b^2$ với $(a, b) = 1$. Từ $y^2 = v = m^2 - n^2$ có:
$$y^2 + (2b^2)^2 = (a^2)^2.$$
Theo trên, PT dạng $(3)$ này có nghiệm $2b^2 = 2pq$, $y = p^2 - q^2$, $a^2 = p^2 + q^2$ với $(p, q) = 1$. Từ $b^2 = pq$ và $(p, q) = 1$ có $p = c^2, q = e^2 \implies c, e, a$ là nghiệm của PT $c^4 + e^4 = a^2$ mà $a < a^2 = m < m^2 < t$. Cứ lập luận như thế tồn tại dãy số nguyên dương giảm vô hạn $t > t_1 = a > \dots$, dẫn đến mâu thuẫn.

Vậy PT $(2)$ vô nghiệm nguyên dương $\implies$ PT $(1)$ vô nghiệm nguyên dương.

## 2. Áp dụng vào bài toán hình học trên lưới ô vuông

*Bài toán:* Trên một tờ giấy kẻ ô vuông có thể vẽ được những đa giác đều nào mà mọi đỉnh đều là giao điểm của các đường kẻ?

Nếu lấy hai trục tọa độ nằm trên $2$ đường kẻ vuông góc thì giao điểm các đường kẻ là các *điểm nguyên*. Bài toán phát biểu lại: *Trên mặt phẳng tọa độ có thể vẽ được các đa giác đều nào mà mọi đỉnh đều là điểm nguyên?*

**a) Mệnh đề 1.** *Với hai điểm nguyên $A, B$ cho trước bao giờ cũng vẽ được một hình vuông có cạnh là $AB$.*

Dễ thấy MĐ 1 đúng khi $AB$ nằm trên hoặc không nằm trên đường kẻ: trên Hình 1 dựng $\triangle ADG, \triangle BCK$ vuông sao cho $\triangle ADG = \triangle BAH = \triangle BCK$, được hình vuông $ABCD$.

**b) Mệnh đề 2.** *Nếu tam giác $ABC$ có $3$ đỉnh nguyên thì vẽ được hình bình hành $ABCD$ có $4$ đỉnh nguyên.*

Trên Hình 2 dựng $\triangle BAH, \triangle CDK$ vuông sao cho $\triangle BAH = \triangle CDK$, được hình bình hành $ABCD$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/310/figures/fig-lui-hinh1-2.svg' | relative_url }}" alt="Hình 1 và Hình 2: dựng hình vuông và hình bình hành trên lưới ô vuông">
  <figcaption>Hình 1 và Hình 2</figcaption>
</figure>

**c) Mệnh đề 3.** *Không thể vẽ được đa giác đều $n$ đỉnh với $n = 5$ và $n \ge 7$ sao cho mọi đỉnh đều là điểm nguyên.*

Ta sử dụng phương pháp lùi vô hạn: Giả sử tồn tại một đa giác đều $n$ đỉnh nguyên $A, B, C, D, E, \ldots$ thì luôn vẽ được đa giác đều $n$ đỉnh nguyên nhỏ hơn nằm bên trong đa giác ban đầu; cứ như thế có vô hạn đa giác đều mọi đỉnh nguyên nhỏ dần, nhưng bên trong đa giác đều ban đầu chỉ có hữu hạn điểm nguyên, dẫn đến mâu thuẫn.

- **Với $n = 5$:** Giả sử có ngũ giác đều $ABCDE$ mọi đỉnh nguyên (Hình 3), dựng các hình bình hành $ABCM, BCDN, CDEP, DEAQ, EABR$ có mọi đỉnh nguyên theo MĐ 2, do đó tồn tại ngũ giác đều $MNPQR$ có mọi đỉnh nguyên nằm bên trong $ABCDE$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/310/figures/fig-lui-hinh3.svg' | relative_url }}" alt="Hình 3: Ngũ giác đều ABCDE và ngũ giác đều MNPQR bên trong">
  <figcaption>Hình 3</figcaption>
</figure>

- **Với $n \ge 7$:** Giả sử có đa giác đều $n$ đỉnh nguyên $A, B, C, D, E, F, \ldots$ (Hình 4), dựng các hình bình hành $ABCM, BCDN, CDEP, DEFQ, \ldots$ có mọi đỉnh nguyên theo MĐ 2. Vì $n > 6$ nên $\widehat{CBM} > 60^\circ > \widehat{CBN} \implies CBMN$ là tứ giác lồi và là hình thang. Suy ra đa giác $M, N, P, Q, \ldots$ cũng là đa giác đều $n$ đỉnh nguyên nằm bên trong đa giác ban đầu. Theo phương pháp lùi vô hạn ta có MĐ 3.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/310/figures/fig-lui-hinh4.svg' | relative_url }}" alt="Hình 4: Đa giác đều n đỉnh (n >= 7) và đa giác đều nhỏ hơn bên trong">
  <figcaption>Hình 4</figcaption>
</figure>

**Mệnh đề 4.** *Không tồn tại tam giác đều, lục giác đều có mọi đỉnh nguyên.*

- **a)** Giả sử tồn tại tam giác đều $MNO$ (Hình 5) thì bằng cách dựng hình bình hành ta có lục giác đều $MNPQRS$ có mọi đỉnh nguyên.
- **b)** Giả sử tồn tại lục giác đều $MNPQRS$ có mọi đỉnh nguyên (Hình 5). Trên các cạnh của lục giác dựng về phía ngoài $6$ hình vuông (dễ thấy $\triangle BCN$ là tam giác đều và áp dụng MĐ 1), ta được đa giác $12$ cạnh đều có mọi đỉnh nguyên $A, B, C, D, E, \ldots$, trái với MĐ 3 (đpcm).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/310/figures/fig-lui-hinh5.svg' | relative_url }}" alt="Hình 5: Lục giác đều MNPQRS với 6 hình vuông bên ngoài tạo thành đa giác đều 12 cạnh">
  <figcaption>Hình 5</figcaption>
</figure>

Tóm lại, **chỉ có thể vẽ được đa giác đều $n$ đỉnh nguyên với $n = 4$** (hình vuông).

*Bạn hãy tìm những bài toán có thể giải bằng phương pháp lùi vô hạn.*
