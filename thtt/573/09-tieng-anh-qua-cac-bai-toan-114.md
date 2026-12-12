---
layout: thtt_article
title: "Tiếng Anh qua các bài toán (Bài số 114 – Bài dịch số 112)"
slug: "tieng-anh-qua-cac-bai-toan-114"
section: "Tiếng Anh qua các bài toán"
author: "Nguyễn Phú Hoàng Lan – Hồ Hải"
issue: 573
month: 3
year: 2025
magazine_pages: "44"
pages: "44"
lang: vi
permalink: /thtt/573/tieng-anh-qua-cac-bai-toan-114/
---

### Bài số 114

**Problem.** *Choosing $3$ vertices of a regular decagon randomly. Compute the probability that these $3$ vertices make a right triangle.*

**Solution.** Inscribing this regular decagon in a circle.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/573/figures/fig-09-decagon.svg' | relative_url }}" alt="Hình vẽ Bài số 114 — Đa giác đều 10 cạnh nội tiếp đường tròn">
</figure>

The number of right triangles is equal to $5 \times 8$ since there are $5$ ways to choose the hypotenuse which must be a diameter of the circle, and for each chosen diameter we have $8$ ways to choose the right angle vertex.

Therefore the required probability is $\dfrac{5 \times 8}{C_{10}^3} = \dfrac{1}{3}$.

*Remark:* This problem is based on a problem on a Math contest of Bac Giang province (2017–2018).

#### Từ vựng

| Tiếng Anh | Nghĩa tiếng Việt |
|---|---|
| *regular decagon* | đa giác đều 10 cạnh |
| *randomly* | một cách ngẫu nhiên |
| *hypotenuse* | cạnh huyền |

*Nguyễn Phú Hoàng Lan (University of Education, VNU, Hanoi)*

---

### Bài dịch số 112

**Bài toán.** *Tính tổng vô hạn*
$$\sum_{n = 0}^{\infty} \left(\frac{3}{4}\right)^n \cos(n\pi).$$

**Lời giải.** Ta có:
$$\sum_{n = 0}^{\infty} \left(\frac{3}{4}\right)^n \cos(n\pi) = 1 - \frac{3}{4} + \left(\frac{3}{4}\right)^2 - \left(\frac{3}{4}\right)^3 + \left(\frac{3}{4}\right)^4 - \dots$$
Đây là tổng các số hạng của một cấp số nhân lùi vô hạn với công bội $r = -\dfrac{3}{4}$. Do đó:
$$\sum_{n = 0}^{\infty} \left(\frac{3}{4}\right)^n \cos(n\pi) = \frac{1}{1 - \left(-\dfrac{3}{4}\right)} = \frac{4}{7}.$$

*Nhận xét (Hồ Hải, Hà Nội):* Rất tiếc là Tòa soạn không nhận được bài dịch nào của bài này gửi về Tòa soạn.
