---
layout: thtt_article
title: "Bài số 13 & Bài dịch số 10"
slug: 14-tieng-anh-qua-cac-bai-toan-bai-so-13
section: "Tiếng Anh qua các bài toán"
author: "Phan Thị Kim Ngân, Hồ Hải"
issue: 472
month: "10"
year: 2016
magazine_pages: "38"
pages: [40]
lang: vi
permalink: /thtt/472/14-tieng-anh-qua-cac-bai-toan-bai-so-13/
---

## BÀI SỐ 13

**Problem *(1998 APMO)*.** *Let $ABC$ be a triangle and $D$ be the foot of the altitude from $A$. Let $E$ and $F$ be on a line passing through $D$ such that $AE$ is perpendicular to $BE$, $AF$ is perpendicular to $CF$, and $E$ and $F$ are different from $D$. Let $M$ and $N$ be the midpoints of the line segments $BC$ and $EF$, respectively. Prove that $AN$ is perpendicular to $MN$.*

**Solution.** Set the origin at $A$ and $x$-axis parallel to $EF$. Let the coordinates of $D, E, F$ be $(d; m)$, $(e; m)$, $(f; m)$, respectively. The case $m = 0$ leads to $D \equiv E$, which is not allowed.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/472/figures/ta-bai13-apmo1998.svg' | relative_url }}" alt="Hình vẽ Bài số 13 — APMO 1998">
  <figcaption>Hình vẽ Bài số 13 (APMO 1998)</figcaption>
</figure>

So we may assume $m \ne 0$. Since $BE \perp AE$, the line $BE$ passes through $E$ and the slope of it is $\dfrac{-e}{m}$. Thus, the equation of line $BE$ works out to be $ex + my - e^2 - m^2 = 0$. Similarly, the equations of $CF$ and $BC$ are $fx + my - f^2 - m^2 = 0$ and $dx + my - d^2 - m^2 = 0$, respectively.

On the other hand, the lines $BE$ and $BC$ intersect the lines $BC$ and $CF$ at $B$ and $C$, respectively. We find:

$$B\left(d + e;\, m - \frac{de}{m}\right), \qquad C\left(d + f;\, m - \frac{df}{m}\right).$$

Because $M$ and $N$ are the midpoints of the line segments $BC$ and $EF$, respectively, therefore:

$$M\left(d + \frac{e + f}{2};\, m - \frac{de + df}{2m}\right), \qquad N\left(\frac{e + f}{2};\, m\right)$$

and

$$\overrightarrow{MN} = \left(-d;\, \frac{de + df}{2m}\right), \qquad \overrightarrow{AN} = \left(\frac{e + f}{2};\, m\right).$$

Hence $\overrightarrow{MN} \cdot \overrightarrow{AN} = 0 \Leftrightarrow MN \perp AN$.

**Remark.** We can set the origin at $D$ and the $x$-axis on line $BC$. However, the computing of the coordinates of $E$ and $F$ will be a bit messy. A better choice is to set the line through $D, E, F$ horizontal.

### Từ vựng
- **altitude (n):** độ cao, chiều cao, đường cao.
- **coordinate (n):** tọa độ.
- **origin (n):** gốc tọa độ.
- **parallel + to (adj):** song song với.
- **perpendicular + to (adj):** vuông góc với.
- **segments (n):** đoạn thẳng.
- **slope (n):** hệ số góc.

*— PHAN THỊ KIM NGÂN (GV THPT Dương Quảng Hàm, Văn Giang, Hưng Yên)*

---

## BÀI DỊCH SỐ 10

**Bài toán.** *Cho một hình chữ nhật kích thước $18 \times 24$. Hỏi có bao nhiêu hình vuông sẽ đi xuyên qua bởi một đường chéo của hình chữ nhật này?*

**Lời giải.** Xét hình chữ nhật kích thước $3 \times 4$. Một đường chéo của hình chữ nhật này sẽ đi xuyên qua $6$ hình vuông (Hình 1). Khi đó một đường chéo của hình chữ nhật kích thước $18 \times 24$ sẽ đi xuyên qua $6$ hình chữ nhật nhỏ kích thước $3 \times 4$ (Hình 2). Do đó nó sẽ đi xuyên qua $6 \times 6 = 36$ hình vuông.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/472/figures/ta-baidich10-h1.svg' | relative_url }}" alt="Hình 1 — Đường chéo hình chữ nhật 3x4">
  <figcaption>Hình 1</figcaption>
</figure>

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/472/figures/ta-baidich10-h2.svg' | relative_url }}" alt="Hình 2 — Đường chéo hình chữ nhật 18x24 qua 6 khối 3x4">
  <figcaption>Hình 2</figcaption>
</figure>

### Câu hỏi thêm
1. Ở bài toán trên ta đã quy về một hình chữ nhật nhỏ (kích thước $3 \times 4$), từ đó dễ dàng đếm được số hình vuông mà một đường chéo của hình chữ nhật lớn (kích thước $18 \times 24$) đi xuyên qua. Làm thế nào với một hình chữ nhật kích thước $17 \times 25$?
2. *(Gợi ý: Bạn có thể dùng kiến thức hình học giải tích).*
3. Làm thế nào nếu ta thay một hình chữ nhật bởi một hình hộp chữ nhật kích thước $3 \times 4 \times 5$?

*Nhận xét.* Nhiều bạn đọc ở Hà Nội, Hưng Yên và Bình Định gửi bài dịch tốt. *(HỒ HẢI, Hà Nội)*
