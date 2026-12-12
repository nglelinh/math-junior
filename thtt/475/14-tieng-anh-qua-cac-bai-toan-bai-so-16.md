---
layout: thtt_article
title: "Tiếng Anh qua các bài toán — Bài số 16 & Bài dịch số 13"
slug: 14-tieng-anh-qua-cac-bai-toan-bai-so-16
section: "Tiếng Anh qua các bài toán"
author: "Nguyễn Phú Hoàng Lân (ĐHKHTN, ĐHQG Hà Nội) & Hồ Hải (Hà Nội)"
issue: 475
month: "01"
year: 2017
magazine_pages: "38"
pages: [40]
lang: vi
permalink: /thtt/475/14-tieng-anh-qua-cac-bai-toan-bai-so-16/
---

## Bài số 16

**Problem.** *How many ways can we arrange the numbers $1, 2, 3, 4$, and $5$ to get a $5$-digit number which is divisible by $12$?*

**Solution.** A number is divisible by $12$ if and only if it is divisible by $3$ and $4$. A number with the $5$-digits $1, 2, 3, 4$, and $5$ is always divisible by $3$ since $1 + 2 + 3 + 4 + 5$ is divisible by $3$. On the other hand, a number $\overline{abcde}$ is divisible by $4$ if and only if $\overline{de}$ is divisible by $4$. Hence the choices for $\overline{de}$ are $12, 24, 32$, or $52$. For each choice, there are $3! = 6$ ways to fill in the first $3$ positions. Therefore there are $4 \times 6 = 24$ ways to arrange the numbers $1, 2, 3, 4$, and $5$ to get a $5$-digit number which is divisible by $12$.

**Từ vựng:**
- *arrange*: sắp xếp
- *5-digit number*: số có 5 chữ số
- *divisible by*: chia hết cho

*— Nguyễn Phú Hoàng Lân (Trường ĐHKHTN, ĐHQG Hà Nội)*

## Bài dịch số 13

**Bài toán (1998 APMO).** Cho tam giác $ABC$ và $D$ là chân đường cao kẻ từ $A$. Gọi $E$ và $F$ là các điểm nằm trên đường thẳng đi qua $D$ sao cho $AE \perp BE$, $AF \perp CF$ và $E, F$ không trùng với $D$. Giả sử $M$ và $N$ lần lượt là trung điểm của các đoạn thẳng $BC$ và $EF$. Chứng minh rằng $AN \perp MN$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/475/figures/hinh-13-bai-dich-13-apmo1998.svg' | relative_url }}" alt="Hình vẽ Bài dịch số 13 (1998 APMO)">
  <figcaption>Hình vẽ lời giải Bài dịch số 13 (1998 APMO)</figcaption>
</figure>

**Lời giải.** Chọn điểm $A$ làm gốc tọa độ và trục hoành song song với $EF$. Giả sử tọa độ của $D, E, F$ lần lượt là $(d; m)$, $(e; m)$, $(f; m)$. Nếu $m = 0$ thì $D \equiv E$, mâu thuẫn giả thiết nên $m \neq 0$.

Do $BE \perp AE$ nên đường thẳng $BE$ qua $E$ có hệ số góc $-\dfrac{e}{m}$, phương trình $BE$: $ex + my - e^2 - m^2 = 0$. Tương tự, phương trình $CF$ là $fx + my - f^2 - m^2 = 0$ và phương trình $BC$ là $dx + my - d^2 - m^2 = 0$.

Tìm giao điểm $B = BE \cap BC$ và $C = CF \cap BC$:
$$B\left(d + e;\; m - \frac{de}{m}\right), \qquad C\left(d + f;\; m - \frac{df}{m}\right).$$

Vì $M, N$ là trung điểm $BC, EF$ nên:
$$M\left(d + \frac{e + f}{2};\; m - \frac{de + df}{2m}\right), \qquad N\left(\frac{e + f}{2};\; m\right).$$
Suy ra $\overrightarrow{MN} = \left(-d;\; \dfrac{de + df}{2m}\right)$ và $\overrightarrow{AN} = \left(\dfrac{e + f}{2};\; m\right)$, do đó:
$$\overrightarrow{MN} \cdot \overrightarrow{AN} = -\frac{d(e + f)}{2} + \frac{d(e + f)}{2} = 0 \iff MN \perp AN.$$

*Lưu ý (Hồ Hải):* Chọn đường thẳng qua $D, E, F$ song song trục hoành giúp tính tọa độ gọn hơn nhiều so với chọn $BC$ làm trục hoành. Tuyên dương các bạn có bản dịch tốt ở Hà Nội, Hải Dương, Nghệ An, Thừa Thiên Huế, Vĩnh Long.
