---
layout: thtt_article
title: "Một chút suy nghĩ về một bài toán diện tích đa giác"
slug: "01-mot-chut-suy-nghi-ve-mot-bai-toan-dien-tich-da-giac"
section: "Dành cho các bạn Trung học cơ sở"
author: "Nguyễn Đức Tấn (TP. Hồ Chí Minh)"
issue: 251
month: "05"
year: 1998
magazine_pages: "1–2"
pages: "1–2"
lang: vi
permalink: /thtt/251/01-mot-chut-suy-nghi-ve-mot-bai-toan-dien-tich-da-giac/
---

Qua bài viết này, tôi xin trao đổi cùng bạn đọc một chút suy nghĩ về một bài toán diện tích đa giác (bài số 16 — Bài tập ôn chương I sách giáo khoa Hình học 8, NXB Giáo dục 1997).

## Bài toán (*)

Cho hình bình hành $ABCD$. Vẽ bốn đường thẳng nối lần lượt các đỉnh $A, B, C, D$ với các trung điểm $P, Q, R, S$ của các cạnh $CD, AD, AB, BC$. Chứng minh rằng tứ giác tạo bởi các đường thẳng này có diện tích bằng $\dfrac{1}{5}$ diện tích hình bình hành $ABCD$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/251/figures/fig-01-bai-toan-sao.svg' | relative_url }}" alt="Hình bình hành ABCD nối đỉnh tới trung điểm cạnh tạo tứ giác EFGH có diện tích bằng 1/5 diện tích ABCD">
  <figcaption>Hình bài toán (*)</figcaption>
</figure>

### Hướng dẫn giải

Chứng minh $HE = EB$, $EF = FC$, $FG = GD$, $GH = HA$.

Ta có:
$$S_{ABH} = 2 S_{AHE} = 2 S_{HEG}.$$

Tương tự $S_{DFC} = 2 S_{EGF}$. Do đó:
$$S_{ABH} + S_{DFC} = 2 S_{EFGH}.$$

Tương tự:
$$S_{ADG} + S_{BCE} = 2 S_{EFGH}.$$

Suy ra $S_{ABCD} = 5 S_{EFGH}$. Do đó:
$$S_{EFGH} = \frac{1}{5} S_{ABCD}.$$

Ta nhận thấy rằng tứ giác $EFGH$ cũng là hình bình hành. Bài toán trên có thể sửa lại thành:

## Bài 1

Cho hình bình hành $EFGH$. Trên các tia đối của các tia $FE, GF, HG, EH$ lần lượt lấy các điểm $C, D, A, B$ sao cho $E, F, G, H$ lần lượt là trung điểm của các đoạn thẳng $HB, EC, FD, GA$.

Chứng minh rằng diện tích tứ giác $EFGH$ bằng $\dfrac{1}{5}$ diện tích tứ giác $ABCD$.

Lời giải của bài toán (*) là lời giải của bài toán 1 và cũng thấy rằng lời giải không cần đến $ABCD$ là hình bình hành, $EFGH$ là hình bình hành. Như vậy ta có bài toán tổng quát hơn.

## Bài 2

Cho tứ giác $EFGH$. Trên các tia đối của các tia $FE, GF, HG, EH$ lần lượt lấy các điểm $C, D, A, B$ sao cho $E, F, G, H$ lần lượt là trung điểm của các đoạn thẳng $HB, EC, FD, GA$.

Chứng minh rằng diện tích tứ giác $EFGH$ bằng $\dfrac{1}{5}$ diện tích tứ giác $ABCD$.

Và... từ bài toán 2 ta cũng nhận ra rằng khi:
$$\frac{EB}{HE} = \frac{FC}{EF} = \frac{GD}{FG} = \frac{HA}{GH} = 1 \quad \text{thì} \quad \frac{S_{ABCD}}{S_{EFGH}} = 5.$$

Thay "$1$" bởi "$m$" thì "$5$" được thay bởi số nào? Ta đi tìm câu trả lời.

Nếu:
$$\frac{EB}{HE} = \frac{FC}{EF} = \frac{GD}{FG} = \frac{HA}{GH} = m \quad (m > 0,\; m \text{ cho trước})$$
thì $EB = m \cdot HE$, $FC = m \cdot EF$, $GD = m \cdot FG$, $HA = m \cdot GH$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/251/figures/fig-01-tong-quat.svg' | relative_url }}" alt="Tứ giác tổng quát EFGH mở rộng thành ABCD theo tỉ số m">
  <figcaption>Trường hợp tổng quát với tỉ số $m$</figcaption>
</figure>

Do đó:
$$S_{ABH} = (m + 1) S_{AHE} = (m + 1)(m S_{HEG}) = m(m + 1) S_{HEG}.$$

Tương tự:
$$S_{DFC} = m(m + 1) S_{EGF}.$$

Do đó:
$$S_{ABH} + S_{DFC} = m(m + 1) S_{EFGH}.$$

Tương tự:
$$S_{ADG} + S_{BCE} = m(m + 1) S_{EFGH}.$$

Suy ra:
$$S_{ABCD} = [2m(m + 1) + 1] \cdot S_{EFGH}.$$

Như vậy "$5$" được thay bởi "$2m(m + 1) + 1$". Như vậy, chúng ta đã tìm được và giải được bài toán tổng quát hơn:

## Bài 3

Cho tứ giác $EFGH$. Trên các tia đối của các tia $FE, GF, HG, EH$ lần lượt lấy các điểm $C, D, A, B$ sao cho:
$$\frac{EB}{HE} = \frac{FC}{EF} = \frac{GD}{FG} = \frac{HA}{GH} = m \quad (m > 0,\; m \text{ cho trước}).$$
Tính tỉ số $S_{ABCD} : S_{EFGH}$ theo $m$.

Đặt $2m(m + 1) + 1 = p > 1$, ta có thể đề ra bài toán sau.

## Bài 4

Cho tứ giác $EFGH$. Trên các tia đối của các tia $FE, GF, HG, EH$ lần lượt hãy xác định các điểm $C, D, A, B$ sao cho thỏa mãn hai điều kiện sau:

a) $\dfrac{EB}{HE} = \dfrac{FC}{EF} = \dfrac{GD}{FG} = \dfrac{HA}{GH}$;

b) $\dfrac{S_{ABCD}}{S_{EFGH}} = p$ ($p$ cho trước, $p > 1$).

**Giải.** Ta có:
$$2m(m + 1) + 1 = p \iff 2m^2 + 2m + 1 - p = 0.$$

Phương trình bậc hai ẩn $m$ có $a \cdot c = 2(1 - p) < 0$ (vì $p > 1$), nên có hai nghiệm $m_1, m_2$ trái dấu nhau, tức là luôn tìm được giá trị $m > 0$.

**Ví dụ:** Cho $p = 61$, phương trình $2m(m + 1) + 1 = 61$ cho nghiệm $m = 5 > 0$, và các điểm $C, D, A, B$ được xác định bởi:
$$\frac{FC}{EF} = \frac{GD}{FG} = \frac{HA}{GH} = \frac{EB}{HE} = 5.$$
