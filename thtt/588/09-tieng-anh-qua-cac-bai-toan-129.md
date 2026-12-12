---
layout: thtt_article
title: "Tiếng Anh qua các bài toán – Bài số 129 – Bài dịch số 127"
slug: "tieng-anh-qua-cac-bai-toan-129"
section: "Tiếng Anh qua các bài toán"
author: "Trần Trọng Thuyết – Như Hoàng"
issue: 588
month: 6
year: 2026
magazine_pages: "43"
pages: "43"
lang: vi
permalink: /thtt/588/tieng-anh-qua-cac-bai-toan-129/
---

## Bài số 129

**Problem.** *Choosing $$4$$ vertices of a regular dodecagon randomly. Compute the probability that these $$4$$ vertices make a rectangle.*

**Solution.** Inscribing this regular dodecagon in a circle.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/588/figures/art09-fig01.svg' | relative_url }}" alt="Đa giác đều 12 cạnh nội tiếp đường tròn">
</figure>

The number of rectangles is equal to $$6 \times 5 : 2$$ since:
- (i) there are $$6$$ ways to choose the diagonal which must be a diameter of the circle;
- (ii) for each diameter we have $$5$$ ways to choose the remaining diagonal;
- (iii) the $$2$$ diagonals have equal roles.

Therefore the number of favorable outcomes is $$6 \times 5 : 2 = 15$$ (and the required probability is $$15 : C_{12}^4$$).

**Comment:** More generally, choosing $$4$$ ($$3$$) vertices of a regular $$2n$$-sided polygon ($$n \ge 2$$), compute the probability that these $$4$$ ($$3$$) vertices make a rectangle (right triangle).

*Answer:* $$C_n^2 : C_{2n}^4$$ ($$4C_n^2 : C_{2n}^3$$).

*Remark:* This problem is based on problem 114.

### Từ vựng / Kí hiệu

- *dodecagon*: đa giác $$12$$ cạnh
- *diagonal*: đường chéo
- *regular $$2n$$-sided polygon*: đa giác đều $$2n$$ cạnh

*Trần Trọng Thuyết (GV THPT Nguyễn Du, Bắc Ninh)*

## Bài dịch số 127

**Bài toán.** *Cho một lưới ô vuông $$m \times n$$ ($$m \le n$$). Hãy tìm số các hình vuông được tạo bởi hai đường nằm ngang và hai đường thẳng đứng của lưới.*

**Lời giải.** Chúng ta đếm số hình vuông dựa trên độ dài cạnh của chúng:
- Số các hình vuông cỡ $$1 \times 1$$ là $$m \times n$$.
- Số các hình vuông cỡ $$2 \times 2$$ là $$(m - 1) \times (n - 1)$$. *(Bạn có thể giải thích tại sao không?)*
- $$\dots$$
- Số các hình vuông cỡ $$m \times m$$ là $$1 \times (n - m + 1)$$.

Tổng tất cả các hình vuông là:

$$S = m \times n + (m - 1) \times (n - 1) + \dots + 1 \times (n - m + 1).$$

Ta có:

$$S = m \times [m + (n - m)] + (m - 1) \times [(m - 1) + (n - m)] + \dots + 1 \times [1 + (n - m)].$$

Vì vậy:

$$S = \left[m^2 + (m - 1)^2 + \dots + 1^2\right] + [m + (m - 1) + \dots + 1] \times (n - m).$$

Mà $$m^2 + (m - 1)^2 + \dots + 1^2 = \dfrac{m(m + 1)(2m + 1)}{6}$$ và $$m + (m - 1) + \dots + 1 = \dfrac{m(m + 1)}{2}$$. Từ đây ta có thể dễ dàng suy ra:

$$S = \frac{m(m + 1)(3n - m + 1)}{6}.$$

*Nhận xét (Như Hoàng, Hà Nội):* Hoan nghênh bạn Dương Trường Giang (11 Toán 1, THPT chuyên Hưng Yên, Hưng Yên) đã gửi bài sớm và có bài dịch tốt.
