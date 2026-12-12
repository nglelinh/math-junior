---
layout: thtt_article
title: "Tiếng Anh qua các bài toán — Bài số 43 & Bài dịch số 40"
slug: "12-tieng-anh-qua-cac-bai-toan-43"
section: "Tiếng Anh qua các bài toán"
author: "Nguyễn Phú Hoàng Lan – Hồ Hải"
issue: 502
month: "04"
year: 2019
magazine_pages: "43"
lang: vi
permalink: /thtt/502/12-tieng-anh-qua-cac-bai-toan-43/
---

## Bài số 43

**Problem.** *Given a (oblique) rectangular prism $ABCDA'B'C'D'$ with $AB = a$, $AD = a\sqrt{3}$. The perpendicular projection of $A'$ on $(ABCD)$ is exactly the point of intersection $O$ between $AC$ and $BD$. Find the distance from $B'$ to $(A'BD)$.*

**Solution.** We can compute the distance via the computations of the volume of the pyramid $B'.A'BD$ and the area of the triangle $A'BD$. And this distance does not depend on the distance from $A'$ to the base $(ABCD)$ and hence we can assume the second distance is equal to $a$.

We have:
$$V_{B'.A'BD} = \frac{1}{6}V_{\text{prism}} = \frac{1}{6} a \times a\sqrt{3} \times a = \frac{a^3\sqrt{3}}{6}.$$

And $S_{A'BD} = \dfrac{1}{2}A'O \times BD = \dfrac{1}{2}a \times (2a) = a^2$.

Therefore:
$$d_{(B', A'BD)} = \frac{3V_{B'.A'BD}}{S_{A'BD}} = \frac{3a^3\sqrt{3}}{6} : a^2 = \frac{a\sqrt{3}}{2}.$$

**Remark.** This exercise is collected from a math test of Nam Dinh province.

### Từ vựng
- **Rectangular prism:** hình hộp chữ nhật
- **Oblique:** xiên, nghiêng
- **Volume:** thể tích
- **Pyramid:** khối chóp

*Translated by NGUYEN PHU HOANG LAN (College of Science – Vietnam National University, Hanoi)*

---

## Bài dịch số 40

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/502/photos/sec-bai-dich-40.webp' | relative_url }}" alt="Tiêu đề Bài dịch số 40">
</figure>

**Bài toán.** *Trong một phép thử xác suất có hai biến cố $A$ và $B$ với $P(A) = \dfrac{1}{3}$, $P(B) = \dfrac{1}{4}$ và $P(A^c \cap B^c) = \dfrac{3}{5}$. Tìm $P(A \cap B)$.*

**Lời giải.** Ta có:
$$P(A \cup B) = 1 - P\bigl[(A \cup B)^c\bigr] = 1 - P(A^c \cap B^c) = 1 - \frac{3}{5} = \frac{2}{5}.$$

Mà $P(A \cup B) = P(A) + P(B) - P(A \cap B)$, suy ra:
$$P(A \cap B) = P(A) + P(B) - P(A \cup B) = \frac{1}{3} + \frac{1}{4} - \frac{2}{5} = \frac{7}{12} - \frac{2}{5} = \frac{11}{60}.$$

*Chú ý:* $A^c$ là biến cố đối của biến cố $A$.

*Nhận xét:* Các bạn có bài dịch tốt, gửi bài về Tòa soạn sớm gồm các bạn đến từ Hà Nội, Thừa Thiên Huế và Bến Tre. — *HỒ HẢI (Hà Nội)*
