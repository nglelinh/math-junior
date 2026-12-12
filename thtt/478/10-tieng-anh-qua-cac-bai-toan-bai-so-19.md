---
layout: thtt_article
title: "Tiếng Anh qua các bài toán — Bài số 19 & Bài dịch số 16"
slug: tieng-anh-qua-cac-bai-toan-bai-so-19
section: "Tiếng Anh qua các bài toán"
author: "Nguyễn Phụ Hoàng Lân & Hồ Hải"
issue: 478
month: "04"
year: 2017
magazine_pages: "38"
pages: [40]
lang: vi
permalink: /thtt/478/tieng-anh-qua-cac-bai-toan-bai-so-19/
---

## Bài số 19

**Nguyễn Phụ Hoàng Lân** *(Trường ĐHKHTN, ĐHQG Hà Nội)*

**Problem.** *Find the loci of the complex numbers $w$ and $z$ which satisfy $|w + 2 + 3i| \le |w - 3 - 2i|$ and $|z - 3 - 2i| \le 1$. For such $w$ and $z$, find the minimum value of $|z - w|$.*

**Solution.** We will identify the complex number $a + bi$ with the point $(a, b)$. By definition, $|w + 2 + 3i|$ is the distance from $w$ to $w_1 = -2 - 3i$ and $|w - 3 - 2i|$ is the distance from $w$ to $w_2 = 3 + 2i$. Therefore, the locus of $w$ such that $|w + 2 + 3i| \le |w - 3 - 2i|$ is the half-plane which contains $w_1$ and is determined by the perpendicular bisector $l$ of $w_1$ and $w_2$. Similarly, $|z - 3 - 2i|$ is the distance from $z$ to $w_2 = 3 + 2i$. Thus, the locus of $z$ such that $|z - 3 - 2i| \le 1$ is the closed disk with center at $w_2 = 3 + 2i$ and with radius $1$.

It is easy to see that the line which goes through $w_1$ and $w_2$, say $l_1$, is perpendicular to $l$ and intersects $l$ at $\left(\dfrac{1}{2}, -\dfrac{1}{2}\right)$. Hence $|z - w|$ obtains its minimum value when $w = \left(\dfrac{1}{2}, -\dfrac{1}{2}\right)$ and $z$ is the lower intersection between $l_1$ and the circle $|z - 3 - 2i| = 1$. And its minimum value is

$$\sqrt{\left(3 - \frac{1}{2}\right)^2 + \left(2 + \frac{1}{2}\right)^2} - 1 = \frac{5}{2}\sqrt{2} - 1.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/478/figures/hinh-18-tieng-anh-bai19.svg' | relative_url }}" alt="Minh họa quỹ tích của w và z trên mặt phẳng phức">
  <figcaption>Quỹ tích của $w$ (nửa mặt phẳng giới hạn bởi đường trung trực $l$) và $z$ (đĩa tròn tâm $(3, 2)$ bán kính $1$).</figcaption>
</figure>

### Từ vựng

- *identify*: đồng nhất
- *locus (loci)*: quỹ tích (*loci* là dạng số nhiều của *locus*)
- *distance*: khoảng cách
- *half-plane*: nửa mặt phẳng
- *perpendicular bisector*: đường trung trực
- *closed disk*: đĩa tròn, kể cả biên

## Bài dịch số 16

**Hồ Hải** *(Hà Nội)*

**Bài toán.** *Có bao nhiêu cách sắp xếp các số $1, 2, 3, 4$ và $5$ để được một số có $5$ chữ số chia hết cho $12$?*

**Lời giải.** Một số chia hết cho $12$ khi và chỉ khi nó chia hết cho cả $3$ và $4$. Số gồm $5$ chữ số $1, 2, 3, 4$ và $5$ luôn chia hết cho $3$ vì $1 + 2 + 3 + 4 + 5$ chia hết cho $3$. Mặt khác, số $\overline{abcde}$ chia hết cho $4$ khi và chỉ khi $\overline{de}$ chia hết cho $4$. Do đó ta có cách chọn $\overline{de}$ là $12, 24, 32$ hoặc $52$.

Với mỗi cách chọn, có $3! = 6$ cách điền vào $3$ vị trí đầu tiên.

Từ đó có $4 \times 6 = 24$ cách sắp xếp các số $1, 2, 3, 4$ và $5$ để được một số có $5$ chữ số mà số đó chia hết cho $12$.

*Nhận xét:* Tòa soạn biểu dương các bạn có bài dịch tốt đến từ Hà Nội, Thừa Thiên Huế, Quảng Nam, Bình Định, Tiền Giang và Vĩnh Long.
