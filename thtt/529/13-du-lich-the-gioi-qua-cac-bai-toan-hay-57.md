---
layout: thtt_article
title: "Du lịch thế giới qua các bài toán hay — Giải bài toán 57 & Đố vui"
slug: "13-du-lich-the-gioi-qua-cac-bai-toan-hay-57"
section: "Du lịch thế giới qua các bài toán hay"
author: "Như Hoàng, Khánh Hữu & Nguyễn Việt Hải"
issue: 529
month: 7
year: 2021
magazine_pages: "46"
pages: "46"
lang: vi
permalink: /thtt/529/13-du-lich-the-gioi-qua-cac-bai-toan-hay-57/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/529/photos/sec-du-lich.webp' | relative_url }}" alt="Chuyên mục Du lịch thế giới qua các bài toán hay">
</figure>

## Giải bài toán 57 (AMC-12, bảng A, 2020)

*Hình bát giác đều $ABCDEFGH$ có diện tích là $n$. Gọi $m$ là diện tích của hình tứ giác $ACEG$. Giá trị của $\dfrac{m}{n}$ là:*

A. $\dfrac{\sqrt{2}}{4}$ &emsp; B. $\dfrac{\sqrt{2}}{2}$ &emsp; C. $\dfrac{3}{4}$ &emsp; D. $\dfrac{3\sqrt{2}}{5}$ &emsp; E. $\dfrac{2\sqrt{2}}{3}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/529/figures/fig-13-1.svg' | relative_url }}" alt="Hình vẽ giải Bài toán 57: Hình bát giác đều ABCDEFGH và hình vuông ACEG">
</figure>

**Lời giải.** Không mất tính tổng quát, ta giả sử cạnh của hình bát giác đều là $2$. Kéo dài các đoạn $AB$ và $DC$ cắt nhau tại $P$. Khi đó ta tính được $BP = CP = \sqrt{2}$.

Theo tính chất đối xứng, ta thấy tứ giác $ACEG$ là hình vuông. Gọi $a$ là cạnh hình vuông đó. Theo định lý Pythagore cho tam giác vuông $APC$ ta có:
$$m = a^2 = (2 + \sqrt{2})^2 + (\sqrt{2})^2 = 8 + 4\sqrt{2}.$$

Diện tích hình bát giác được tính bằng cách lấy diện tích hình vuông lớn bao quanh nó trừ đi bốn lần diện tích tam giác $BCP$:
$$n = (2 + 2\sqrt{2})^2 - 4\cdot\frac{1}{2}(\sqrt{2})^2 = 8 + 8\sqrt{2}.$$

Suy ra:
$$\frac{m}{n} = \frac{8 + 4\sqrt{2}}{8 + 8\sqrt{2}} = \frac{2 + \sqrt{2}}{2 + 2\sqrt{2}} = \frac{\sqrt{2}}{2}.$$

Chọn đáp án **B**.

*Nhận xét (Như Hoàng):* Tuyên dương các bạn Đào Quang Anh (Hà Nội), Nguyễn Hùng Cường (Bình Định), Trần Văn Quân (Hưng Yên) có lời giải tốt.

## Bài tập đề nghị

**BÀI TOÁN 59** *(bản in ghi nhầm là Bài toán 57).* *Tìm tất cả các cặp số nguyên dương $(m; n)$ với $m, n \ge 3$ để tồn tại vô hạn các số nguyên dương $x$ sao cho $\dfrac{x^m + x - 1}{x^n + x^2 - 1}$ là một số nguyên.*

*Khánh Hữu (Hà Nội)*

## Đố vui: Phân chia hình vuông thành 6 đa giác

Cho một miếng bìa hình vuông một mặt màu vàng với độ dài cạnh bằng $6\text{ cm}$ (mặt sau màu trắng). Bạn hãy cắt hình vuông đó thành $6$ đa giác bằng các đường gấp khúc song song với cạnh hình vuông mà mỗi đa giác được cắt ra có không quá $6$ cạnh với số đo cạnh là số nguyên theo $\text{cm}$ và diện tích $6$ đa giác được cắt ra bằng $1\text{ cm}^2,\ 3\text{ cm}^2,\ 5\text{ cm}^2,\ 7\text{ cm}^2,\ 9\text{ cm}^2,\ 11\text{ cm}^2$, sao cho có thể ghép $6$ đa giác đó thành hình chữ nhật màu vàng với kích thước lần lượt bằng $2\text{ cm} \times 18\text{ cm}$, $3\text{ cm} \times 12\text{ cm}$, $4\text{ cm} \times 9\text{ cm}$.

*Nguyễn Việt Hải (Hà Nội)*
