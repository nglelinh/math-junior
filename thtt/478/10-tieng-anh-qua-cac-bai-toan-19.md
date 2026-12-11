---
layout: thtt_article
title: "Tiếng Anh qua các bài toán — Bài số 19 & Bài dịch số 16"
slug: "10-tieng-anh-qua-cac-bai-toan-19"
section: "Tiếng Anh qua các bài toán"
author: "Nguyễn Phú Hoàng Lan (Trường ĐHKHTN, ĐHQG Hà Nội) & Hồ Hải (Hà Nội)"
issue: 478
month: 4
year: 2017
magazine_pages: "38"
lang: vi
permalink: /thtt/478/10-tieng-anh-qua-cac-bai-toan-19/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/478/photos/sec-tieng-anh.webp' | relative_url }}" alt="Chuyên mục Tiếng Anh qua các bài toán">
</figure>

### Bài số 19 (*Nguyễn Phú Hoàng Lan*)

**Problem.** Find the loci of the complex numbers $w$ and $z$ which satisfy $|w + 2 + 3i| \le |w - 3 - 2i|$ and $|z - 3 - 2i| \le 1$. For such $w$ and $z$, find the minimum value of $|z - w|$.

**Solution.** We will identify the complex number $a + bi$ with the point $(a, b)$. By definition, $|w + 2 + 3i|$ is the distance from $w$ to $w_1 = -2 - 3i$ and $|w - 3 - 2i|$ is the distance from $w$ to $w_2 = 3 + 2i$. Therefore, the locus of $w$ such that $|w + 2 + 3i| \le |w - 3 - 2i|$ is the half-plane which contains $w_1$ and is determined by the perpendicular bisector $l$ of $w_1$ and $w_2$. Similarly, $|z - 3 - 2i|$ is the distance from $z$ to $w_2 = 3 + 2i$. Thus, the locus of $z$ such that $|z - 3 - 2i| \le 1$ is the closed disk with center at $w_2 = 3 + 2i$ and with radius $1$.

It is easy to see that the line which goes through $w_1$ and $w_2$, say $l_1$, is perpendicular to $l$ and intersects $l$ at $\left(\frac{1}{2}, -\frac{1}{2}\right)$. Hence $|z - w|$ obtains its minimum value when $w = \left(\frac{1}{2}, -\frac{1}{2}\right)$ and $z$ is the lower intersection between $l_1$ and the circle $|z - 3 - 2i| = 1$. And its minimum value is
$$\sqrt{\left(3 - \frac{1}{2}\right)^2 + \left(2 + \frac{1}{2}\right)^2} - 1 = \frac{5}{2}\sqrt{2} - 1.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/478/figures/tienganh-b19.svg' | relative_url }}" alt="Hình minh họa Bài số 19">
</figure>

#### Từ vựng
- **identify**: đồng nhất
- **locus (loci)**: quỹ tích (*loci* là dạng số nhiều của *locus*)
- **distance**: khoảng cách
- **half-plane**: nửa mặt phẳng
- **perpendicular bisector**: đường trung trực
- **closed disk**: đĩa tròn, kể cả biên

---

### Bài dịch số 16 (*Hồ Hải*)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/478/photos/bai-dich-so-16.webp' | relative_url }}" alt="Bài dịch số 16">
</figure>

**Bài toán.** *Có bao nhiêu cách sắp xếp các số $1, 2, 3, 4$ và $5$ để được một số có $5$ chữ số chia hết cho $12$?*

**Lời giải.** Một số chia hết cho $12$ khi và chỉ khi nó chia hết cho cả $3$ và $4$. Số gồm $5$ chữ số $1, 2, 3, 4$ và $5$ luôn chia hết cho $3$ vì $1 + 2 + 3 + 4 + 5$ chia hết cho $3$. Mặt khác, số $\overline{abcde}$ chia hết cho $4$ khi và chỉ khi $\overline{de}$ chia hết cho $4$. Do đó ta có cách chọn $\overline{de}$ là $12, 24, 32$ hoặc $52$.

Với mỗi cách chọn, có $3! = 6$ cách điền vào $3$ vị trí đầu tiên. Từ đó có $4 \times 6 = 24$ cách sắp xếp các số $1, 2, 3, 4$ và $5$ để được một số có $5$ chữ số mà số đó chia hết cho $12$.
