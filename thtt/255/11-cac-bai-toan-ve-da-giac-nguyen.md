---
layout: thtt_article
title: "Các bài toán về \"đa giác nguyên\""
slug: "11-cac-bai-toan-ve-da-giac-nguyen"
section: "Chuyên đề toán học"
author: "Vũ Quốc Lương (Hà Nội)"
issue: 255
month: "09"
year: 1998
magazine_pages: "24, 18"
pages: "24, 18"
lang: vi
permalink: /thtt/255/11-cac-bai-toan-ve-da-giac-nguyen/
---

Các bài toán về "đa giác nguyên" có lời giải rất súc tích vì kết hợp cả ba mảng kiến thức hình học, đại số và số học. Bài viết giới thiệu một số khái niệm cơ bản và phương pháp giải cho lớp bài toán này.

## Định nghĩa 1

Xét trên mặt phẳng tọa độ, một đa giác lồi gọi là **đa giác nguyên** nếu mỗi đỉnh của nó có tọa độ là số nguyên (hay mỗi đỉnh của đa giác là một *điểm nguyên*).

## Bài toán 1

Tồn tại hay không một tam giác nguyên là tam giác đều?

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/255/figures/fig-11-hinh-1.svg' | relative_url }}" alt="Hai dạng phân bố các đỉnh tam giác đều ABC trên cạnh hình chữ nhật bao ngoài">
  <figcaption>Hình 1: Hai dạng phân bố các đỉnh của $\triangle ABC$ trên các cạnh của hình chữ nhật bao ngoài</figcaption>
</figure>

**Lời giải.** Giả sử tồn tại một tam giác đều $ABC$ là tam giác nguyên. Kẻ qua các đỉnh $A, B, C$ các đường thẳng song song với các trục tọa độ, tạo thành một hình chữ nhật bao tam giác $ABC$. Chú ý rằng $\triangle ABC$ có các góc $60^\circ$ nên các đỉnh của nó được phân bố trên các cạnh của hình chữ nhật theo 2 dạng như Hình 1.

Xét các tam giác vuông có cạnh huyền là cạnh của $\triangle ABC$ còn hai cạnh góc vuông nằm trên cạnh hình chữ nhật thì diện tích mỗi tam giác vuông này là một số tự nhiên hoặc một nửa của số tự nhiên, tức là một số hữu tỉ. Mặt khác diện tích hình chữ nhật là một số nguyên nên $S_{\triangle ABC}$ là một số hữu tỉ.

Nhưng $S_{\triangle ABC} = \dfrac{a^2 \sqrt{3}}{4}$, trong đó $a$ là cạnh của $\triangle ABC$. Theo định lí Pitago thì $a^2 \in \mathbb{N}$ nên $S_{\triangle ABC}$ là một số vô tỉ — mâu thuẫn. Vậy không tồn tại một tam giác đều là tam giác nguyên.

## Định nghĩa 2

Một đa giác gọi là **"đa giác đẹp"** nếu nó là đa giác nguyên và miền trong của đa giác, kể cả biên, không chứa một điểm nguyên nào nữa (ngoài các đỉnh).

## Bài toán 2

a) Đa giác đẹp có nhiều nhất là mấy đỉnh?
b) Tìm dạng của tứ giác đẹp.

**Lời giải.**

**a)** Ta chứng minh một đa giác đẹp có số đỉnh không quá $4$ bằng cách số học như sau:

Giả sử đa giác đẹp $A_1 A_2 \dots A_n$ có số đỉnh $n \ge 5$. Khi đó theo nguyên lí Dirichlet tồn tại ít nhất hai đỉnh $A_i(x_i; y_i)$ và $A_k(x_k; y_k)$ có các tọa độ đồng tính chẵn, lẻ. Xét $M$ là trung điểm của $A_i A_k$:
$$x_M = \frac{x_i + x_k}{2} \in \mathbb{Z}, \quad y_M = \frac{y_i + y_k}{2} \in \mathbb{Z}.$$
Suy ra $M$ là một điểm nguyên; rõ ràng $M$ thuộc miền trong hoặc thuộc biên của đa giác, mâu thuẫn với định nghĩa. Do đó $n \le 4$.

Có vô số tam giác đẹp, chẳng hạn $\triangle ABC$ với $A(0, 0), B(1, 0), C(k, 1)$ ($k \in \mathbb{Z}$ tùy ý). Cũng tồn tại vô số tứ giác đẹp, chẳng hạn các hình bình hành $ABCD$ có $AD \parallel BC \parallel Ox$, $AD = BC = 1$ và khoảng cách giữa hai đường thẳng song song $AD, BC$ là $1$.

**b)** Ta chứng minh mọi tứ giác đẹp đều là hình bình hành.

> **Bổ đề.** Nếu $\triangle ABC$ đẹp thì khi lấy đối xứng một đỉnh tam giác qua trung điểm cạnh đối diện ta được một hình bình hành đẹp (Hình 2).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/255/figures/fig-11-hinh-2.svg' | relative_url }}" alt="Hình bình hành ABCD tạo bởi đối xứng đỉnh B qua trung điểm E của AC">
  <figcaption>Hình 2: Lấy đối xứng đỉnh $B$ qua trung điểm $E$ của $AC$</figcaption>
</figure>

*Chứng minh bổ đề.* Xét $\triangle ABC$ là tam giác đẹp. Lấy $D$ đối xứng với $B$ qua trung điểm $E$ của $AC$. Ta có:
$$x_E = \frac{x_B + x_D}{2} \Rightarrow x_D = 2x_E - x_B.$$
Thay $x_E = \dfrac{x_A + x_C}{2}$ ta được $x_D = x_A + x_C - x_B \in \mathbb{Z}$. Tương tự $y_D = y_A + y_C - y_B \in \mathbb{Z}$, suy ra $D$ là điểm nguyên.

Mặt khác, nếu miền $\triangle ACD$ chứa một điểm nguyên $M$ nào đó thì $M'$ là điểm đối xứng với $M$ qua $E$ cũng là điểm nguyên (chứng minh tương tự trên) nằm trong miền $\triangle ABC$, mâu thuẫn với giả thiết $\triangle ABC$ đẹp. Vậy hình bình hành $ABCD$ là đẹp.

*Áp dụng:* Nếu tứ giác $ABCD$ là đẹp (Hình 3) thì mỗi đường chéo chia tứ giác thành hai tam giác đẹp. Khi lấy đối xứng mỗi đỉnh qua trung điểm một đường chéo ta được một hình bình hành đẹp. Nếu $ABCD$ không phải hình bình hành thì có thể chọn được đỉnh thích hợp để điểm đối xứng với nó nằm ở miền trong tứ giác, mâu thuẫn với giả thiết $ABCD$ là tứ giác đẹp. Vậy $ABCD$ là hình bình hành.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/255/figures/fig-11-hinh-3.svg' | relative_url }}" alt="Tứ giác ABCD và điểm đối xứng I qua trung điểm E của đường chéo">
  <figcaption>Hình 3: Chứng minh tứ giác đẹp phải là hình bình hành</figcaption>
</figure>

**Nhận xét.**
- Sử dụng phần b) có thể chứng minh phần a) một cách dễ dàng.
- Có thể chứng minh được kết quả mạnh hơn:
  - Một tam giác là đẹp khi và chỉ khi nó là tam giác nguyên và có diện tích bằng $0,5$.
  - Một tứ giác là đẹp khi và chỉ khi nó là hình bình hành nguyên có diện tích bằng $1$.

## Bài tập tự luyện

1. Nếu $\triangle ABC$ là đẹp thì khi tịnh tiến đỉnh $C$ theo vectơ $n\overrightarrow{AB}$ ($n \in \mathbb{Z}$) tới $C'$ ta cũng có $\triangle ABC'$ là đẹp.
2. Các đỉnh của một đa giác (không nhất thiết phải lồi) nằm ở các điểm nguyên. Bên trong nó có $n$ điểm nguyên, còn trên biên có $m$ điểm nguyên. Chứng minh rằng diện tích của nó bằng $n + \dfrac{m}{2} - 1$ *(Công thức Píc)*.
3. Các đỉnh của $\triangle ABC$ nằm ở các điểm nguyên sao cho trên biên của nó không có điểm nguyên nào khác còn bên trong nó có đúng một điểm nguyên $O$. Chứng minh rằng $O$ là trọng tâm của $\triangle ABC$.
