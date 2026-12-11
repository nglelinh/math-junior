---
layout: thtt_article
title: "Tiếng Anh qua các bài toán — Bài số 29"
slug: "04-tieng-anh-qua-cac-bai-toan-bai-so-29"
section: "Tiếng Anh qua các bài toán"
author: "Ngô Việt Trung"
issue: 275
month: "05"
year: 2000
magazine_pages: "3"
pages: "3"
lang: vi
permalink: /thtt/275/04-tieng-anh-qua-cac-bai-toan-bai-so-29/
---

**Problem.** Let $P$ be a variable point on the arc of a circle cut off by a chord $AB$. Prove that the sum of the chords $AP$ and $PB$ is a maximum when $P$ is at the midpoint $C$ of the arc $AB$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/275/figures/tieng-anh-29.svg' | relative_url }}" alt="Đường tròn với dây cung AB, trung điểm cung C và điểm P">
</figure>

**Solution.** Suppose $P$ lies between $C$ and $B$, and that $AP$ crosses $CB$ at $X$. Then the triangles $ACX$ and $BXP$ are equiangular, and therefore similar, with $ACX$ clearly the bigger of the two. Thus, for some $k > 1$, the sides of $ACX$ are $k$ times the corresponding sides of $PXB$:
$$AC = k \cdot PB, \quad CX = k \cdot PX, \quad AX = k \cdot BX.$$

In this case, the difference
$$\begin{aligned}
(AC + CB) - (AP + PB) &= (AC + CX + XB) - (AX + XP + PB) \\
&= (AC + CX - AX) - (XP + PB - XB) \\
&= (k \cdot PB + k \cdot PX - k \cdot BX) - (XP + PB - XB) \\
&= (k - 1)(PB + PX - BX),
\end{aligned}$$
which, from $k > 1$ and the triangle inequality, is the product of two positive factors. Thus this difference is positive, and we have the desired inequality
$$AC + CB > AP + PB.$$

## Từ mới

| Tiếng Anh | Nghĩa tiếng Việt |
| --- | --- |
| *variable* | biến thiên, biến đổi (tính từ); biến số (danh từ) |
| *arc* | cung |
| *cut off* | cắt rời (động từ) |
| *chord* | dây cung |
| *maximum* | cực đại |
| *suppose* | giả sử |
| *cross* | giao (động từ); sự chéo nhau, sự giao nhau (danh từ) |
| *equiangular* | đẳng giác, có góc bằng nhau (tính từ) |
| *similar* | đồng dạng |
| *clearly* | rõ ràng |
| *corresponding* | tương ứng (tính từ) |
| *difference* | hiệu |
| *factor* | thừa số |
