---
layout: thtt_article
title: "Du lịch thế giới qua các bài toán hay — Giải bài toán 59 & Đề bài toán 61"
slug: "11-du-lich-the-gioi-qua-cac-bai-toan-hay-59"
section: "Du lịch thế giới qua các bài toán hay"
author: "Như Hoàng & Khánh Hữu"
issue: 530
month: 8
year: 2021
magazine_pages: "46"
pages: "46"
lang: vi
permalink: /thtt/530/11-du-lich-the-gioi-qua-cac-bai-toan-hay-59/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/530/photos/sec-du-lich.webp' | relative_url }}" alt="Biểu trưng mục Du lịch thế giới qua các bài toán hay">
</figure>

## Giải bài toán 59 (Bulgaria Winter Mathematical Competitions 1996, Problem 10.2)

**Đề bài.** Cho tam giác $ABC$ có $R$ là bán kính đường tròn ngoại tiếp. Gọi $R_1, R_2$ lần lượt là bán kính của các đường tròn $(k_1)$ và $(k_2)$, hai đường tròn này đi qua $C$ và tiếp xúc với đường thẳng $AB$ tương ứng tại $A$ và $B$.
a) Chứng minh rằng ba số $R_1, R, R_2$ lập thành một cấp số nhân.
b) Tính các góc của tam giác $ABC$ nếu đường tròn tiếp xúc với $(k_1), (k_2)$ và đường thẳng $AB$ có bán kính bằng $\frac{R}{4}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/530/figures/fig-11-1.svg' | relative_url }}" alt="Hình vẽ Bài toán 59">
  <figcaption>Hình vẽ Bài toán 59</figcaption>
</figure>

**Lời giải.**

a) Đặt $AB = c, BC = a, CA = b$. Kí hiệu $O_1, O_2$ lần lượt là tâm của $(k_1), (k_2)$. Khi đó $O_1$ là giao điểm của đường thẳng vuông góc với $AB$ tại $A$ và đường trung trực của $AC$. Gọi $M$ là trung điểm $AC$ thì $\widehat{MAO_1} = |90^\circ - \widehat{A}|$, do đó:
$$R_1 = O_1A = \frac{AM}{\cos(90^\circ - A)} = \frac{AC}{2\sin A}.$$
Theo định lí hàm số sin ta có $R_1 = R \cdot \frac{b}{a} \quad (1)$. Tương tự $R_2 = R \cdot \frac{a}{b} \quad (2)$. Từ $(1)$ và $(2)$ suy ra $R_1 R_2 = R^2$, nên $R_1, R, R_2$ lập thành một cấp số nhân.

b) Gọi $O$ là tâm đường tròn tiếp xúc với $(k_1), (k_2)$ và đường thẳng $AB$, $T$ là tiếp điểm của $(O)$ với $AB$ và $r$ là bán kính của nó. Xét hình thang vuông $ATOO_1$ ta có:
$$AT = \sqrt{(R_1 + r)^2 - (R_1 - r)^2} = 2\sqrt{R_1 r}.$$
Tương tự $BT = 2\sqrt{R_2 r}$. Do đó $c = AT + BT = 2\sqrt{R_1 r} + 2\sqrt{R_2 r}$, suy ra:
$$r = \frac{c^2}{4(\sqrt{R_1} + \sqrt{R_2})^2} = \frac{abc^2}{4R(a+b)^2} \quad (3)$$
(sử dụng $(1)$ và $(2)$). Vì $\frac{ab}{(a+b)^2} \le \frac{1}{4}$ và $c^2 \le 4R^2$ nên từ $(3)$ ta có $r \le \frac{1}{4}R$. Dấu bằng xảy ra khi $a = b$ và $c = 2R$, tức $\widehat{A} = \widehat{B} = 45^\circ, \widehat{C} = 90^\circ$.

*Nhận xét (Như Hoàng):* Rất tiếc là không có bạn nào gửi bài giải này về Tòa soạn.

## Bài tập đề nghị — Bài toán 61

**Bài toán 61.** Một điểm trong mặt phẳng tọa độ Đề Các vuông góc được gọi là điểm "hỗn hợp" (*mixed point*) nếu một trong hai thành phần tọa độ của nó là số hữu tỷ, thành phần kia là số vô tỷ. Tìm tất cả các đa thức với hệ số thực sao cho đồ thị của đa thức đó không chứa bất kỳ điểm hỗn hợp nào.

*Khánh Hữu (Hà Nội) — Gửi lời giải về Tòa soạn trước ngày 30.9.2021.*
