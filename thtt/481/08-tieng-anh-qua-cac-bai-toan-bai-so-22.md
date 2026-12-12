---
layout: thtt_article
title: "Tiếng Anh qua các bài toán — Bài số 22 & Bài dịch số 19"
slug: 08-tieng-anh-qua-cac-bai-toan-bai-so-22
section: "Tiếng Anh qua các bài toán"
author: "Nguyễn Phú Hoàng Lân (ĐHKHTN, ĐHQG Hà Nội), Hồ Hải (Hà Nội)"
issue: 481
month: "07"
year: 2017
magazine_pages: "23"
pages: [25]
lang: vi
permalink: /thtt/481/08-tieng-anh-qua-cac-bai-toan-bai-so-22/
---

## Bài số 22

**Problem.** Let $S$ be the set of all complex numbers satisfying
$$|z - 2 + 3i| = 2. \quad (1)$$
Find the minimal and maximal values of the expression $P(z) = |z + 3 - i|, \; z \in S$. $(2)$

**Solution.** We solve this problem geometrically. Let $A(-3; 1)$ and $Q(2; -3)$ represent the complex numbers $-3 + i$ and $2 - 3i$ respectively *(nguyên bản in đảo thứ tự hai số phức)*. Let $M(a; b)$ correspond to the complex number $z$. Then $(1)$ means that the distance $MQ$ always equals $2$ when $M$ varies. Equivalently, the geometric picture of the set $S$ is the circle $(Q; 2)$. The problem now becomes finding the smallest and biggest distances $AM$ when $M$ is moving on the circle $(Q; 2)$.

Suppose that the line which goes through $A$ and $Q$ intersects the circle $(Q; 2)$ at $B$ and $C$ where $B$ is closer to $A$ than $C$. It's not difficult to see that $AM$ obtains its smallest (resp. biggest) value when $M$ is at $B$ (resp. $C$). Thus the minimal value of $P(z) = |z + 3 - i|, \; z \in S$ is $AB = AQ - QB = \sqrt{41} - 2$, and the maximal value is $AC = AQ + QC = \sqrt{41} + 2$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/481/figures/hinh-12-tieng-anh-bai-22.svg' | relative_url }}" alt="Đường tròn (Q; 2) và điểm A(-3; 1) trong mặt phẳng phức">
  <figcaption>Minh họa hình học Bài số 22</figcaption>
</figure>

**Từ vựng:**
- *complex number*: số phức
- *correspond to*: tương ứng với

*Nguyễn Phú Hoàng Lân (Trường ĐHKHTN, ĐHQG Hà Nội)*

## Bài dịch số 19

**Bài toán.** Tìm tập hợp (vùng diện tích) các số phức $w$ và $z$ thỏa mãn $|w + 2 + 3i| \le |w - 3 - 2i|$ và $|z - 3 - 2i| \le 1$. Với mỗi $w$ và $z$, hãy tìm giá trị nhỏ nhất của $|z - w|$.

**Lời giải.** Đồng nhất số phức $a + bi$ với điểm $(a; b)$. Theo định nghĩa, $|w + 2 + 3i|$ là khoảng cách từ $w$ đến $w_1 = -2 - 3i$, và $|w - 3 - 2i|$ là khoảng cách từ $w$ đến $w_2 = 3 + 2i$. Do đó tập hợp các số phức $w$ thỏa mãn $|w + 2 + 3i| \le |w - 3 - 2i|$ là nửa mặt phẳng chứa $w_1$ xác định bởi đường trung trực $l$ của đoạn $w_1 w_2$. Tập hợp các số phức $z$ thỏa mãn $|z - 3 - 2i| \le 1$ là đĩa tròn (kể cả biên) tâm $w_2 = 3 + 2i$, bán kính $1$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/481/figures/hinh-13-tieng-anh-bai-dich-19.svg' | relative_url }}" alt="Nửa mặt phẳng và đĩa tròn trong mặt phẳng phức">
  <figcaption>Minh họa hình học Bài dịch số 19</figcaption>
</figure>

Đường thẳng $l_1$ qua $w_1, w_2$ vuông góc với $l$ và cắt $l$ tại $\left(\dfrac{1}{2}; -\dfrac{1}{2}\right)$. Do đó $|z - w|$ đạt giá trị nhỏ nhất khi $w = \left(\dfrac{1}{2}; -\dfrac{1}{2}\right)$ và $z$ là giao điểm phía dưới của $l_1$ với đường tròn $|z - 3 - 2i| = 1$. Giá trị nhỏ nhất là
$$\sqrt{\left(3 - \frac{1}{2}\right)^2 + \left(2 + \frac{1}{2}\right)^2} - 1 = \frac{5}{2}\sqrt{2} - 1.$$

*Bạn đọc có bài dịch tốt:* Nguyễn Hương Giang (Hà Nội), Nguyễn Khánh Linh (Yên Bái), Huỳnh Lý Vân Anh & Lê Minh Quân (Vĩnh Long). — *Hồ Hải (Hà Nội)*
