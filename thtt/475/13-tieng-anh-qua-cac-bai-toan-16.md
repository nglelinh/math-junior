---
layout: thtt_article
title: "Tiếng Anh qua các bài toán — Bài số 16 & Bài dịch số 13"
slug: "13-tieng-anh-qua-cac-bai-toan-16"
section: "Tiếng Anh qua các bài toán"
author: "Nguyễn Phú Hoàng Lan & Hồ Hải"
issue: 475
month: 1
year: 2017
magazine_pages: "38"
lang: vi
permalink: /thtt/475/13-tieng-anh-qua-cac-bai-toan-16/
---

## Bài số 16

**Problem.** *How many ways can we arrange the numbers $1, 2, 3, 4$, and $5$ to get a $5$-digit number which is divisible by $12$?*

**Solution.** A number is divisible by $12$ if and only if it is divisible by $3$ and $4$. A number with the $5$-digits $1, 2, 3, 4$, and $5$ is always divisible by $3$ since $1 + 2 + 3 + 4 + 5$ is divisible by $3$. On the other hand, a number $\overline{abcde}$ is divisible by $4$ if and only if $\overline{de}$ is divisible by $4$. Hence the choices for $\overline{de}$ are $12, 24, 32$, or $52$. For each choice, there are $3! = 6$ ways to fill in the first $3$ positions. Therefore there are $4 \times 6 = 24$ ways to arrange the numbers $1, 2, 3, 4$, and $5$ to get a $5$-digit number which is divisible by $12$.

### Từ vựng

| Từ tiếng Anh | Nghĩa tiếng Việt |
|---|---|
| *arrange* | sắp xếp |
| *$5$-digit number* | số có $5$ chữ số |
| *divisible by* | chia hết cho |

*NGUYỄN PHÚ HOÀNG LÂN (Trường ĐHKHTN, ĐHQG Hà Nội)*

---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/475/photos/sec-bai-dich.webp' | relative_url }}" alt="Bài dịch số 13">
</figure>

## Bài dịch số 13

**Bài toán (1998 APMO).** *Cho tam giác $ABC$ và $D$ là chân đường cao kẻ từ $A$. Gọi $E$ và $F$ là các điểm nằm trên đường thẳng đi qua $D$ sao cho $AE \perp BE$, $AF \perp CF$ và $E, F$ không trùng với $D$. Giả sử $M$ và $N$ lần lượt là trung điểm của các đoạn thẳng $BC$ và $EF$. Chứng minh rằng $AN \perp MN$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/475/figures/tieng-anh-13.svg' | relative_url }}" alt="Hình minh họa Bài dịch số 13 (1998 APMO)">
</figure>

**Lời giải.** Chọn $A$ làm gốc tọa độ và trục hoành song song với $EF$. Giả sử tọa độ các điểm $D, E, F$ lần lượt là $(d; m), (e; m), (f; m)$ với $m \ne 0$. Do $BE \perp AE$ nên phương trình $BE$ là $ex + my - e^2 - m^2 = 0$; tương tự $CF: fx + my - f^2 - m^2 = 0$ và $BC: dx + my - d^2 - m^2 = 0$.

Giao điểm của $BE, CF$ với $BC$ cho ta:
$$B\left(d + e;\; m - \frac{de}{m}\right), \qquad C\left(d + f;\; m - \frac{df}{m}\right).$$

Trung điểm $M$ của $BC$ và $N$ của $EF$ có tọa độ:
$$M\left(d + \frac{e + f}{2};\; m - \frac{de + df}{2m}\right), \qquad N\left(\frac{e + f}{2};\; m\right).$$

Suy ra $\overrightarrow{MN} = \left(-d;\; \dfrac{de + df}{2m}\right)$ và $\overrightarrow{AN} = \left(\dfrac{e + f}{2};\; m\right)$. Do đó $\overrightarrow{MN} \cdot \overrightarrow{AN} = 0 \Leftrightarrow MN \perp AN$.

*HỒ HẢI (Hà Nội)*
