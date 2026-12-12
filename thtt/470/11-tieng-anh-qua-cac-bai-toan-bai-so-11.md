---
layout: thtt_article
title: "Tiếng Anh qua các bài toán — Bài số 11 & Bài dịch số 8"
slug: 11-tieng-anh-qua-cac-bai-toan-bai-so-11
section: "Tiếng Anh qua các bài toán"
author: "Nguyễn Phú Hoàng Lân (Trường ĐHKHTN, ĐHQG Hà Nội) & Hồ Hải (Hà Nội)"
issue: 470
month: "08"
year: 2016
magazine_pages: "38"
pages: [40]
lang: vi
permalink: /thtt/470/11-tieng-anh-qua-cac-bai-toan-bai-so-11/
---

## Bài số 11

**Problem.** *Given a rectangle paper of size $15\text{ cm} \times 20\text{ cm}$, fold it along a diagonal. Determine the area of the common part of two halves of the paper? (Question 12, HOMC 2014 exam)*

**Remark.** We already gave one solution for this problem. We would like to give another solution for this by using analytic geometry.

**Solution.** Choose a coordinate system as in the figure. We need to compute the area of $BFD$. Since we know the height $BA$, the problem is reduced to the problem of computing the base $FD$ which is done if we know the coordinates of $F$. Our proof is as follows. First we find the coordinates of $E$, then we write the equation of the line going through $B$ and $E$. The intersection of that line and the $x$-axis is $F$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/470/figures/tieng-anh-bai-11.svg' | relative_url }}" alt="Hình vẽ hệ trục tọa độ Bài số 11">
</figure>

*Find $E$:* We have $BE$ and $DE$ are perpendicular and so are $BD$ and $CE$. These geometric properties are translated into algebraic properties: $\overrightarrow{BE} \cdot \overrightarrow{DE} = 0$ and $\overrightarrow{CE} \cdot \overrightarrow{BD} = 0$. Assume that the coordinates of $E$ are $(a, b)$. We have a system of equations

$$\begin{cases} a(a - 4) + b(b - 3) = 0 & (1) \\ (a - 4)4 + (b - 3)(-3) = 0. & (2) \end{cases}$$

From $(2)$, we have $b = \dfrac{4a - 7}{3}$. Plug in $b = \dfrac{4a - 7}{3}$ into $(1)$, we get a quadratic equation in the variable $a$. Solve this equation we can get either $a = 4$ or $a = \dfrac{28}{25}$. So $a = \dfrac{28}{25}$ is the $x$-coordinate of $E$ (why don't we choose $a = 4$?). Thus $b = \dfrac{-21}{25}$.

*Equation of the line going through $B$ and $E$:*

$$\frac{x}{\dfrac{28}{25}} = \frac{y - 3}{\dfrac{-21}{25} - 3}. \tag{3}$$

*Find the $x$-coordinate of $F$:* plug in $y = 0$ into $(3)$, we get $x = \dfrac{7}{8}$.

Thus $FD = 4 - \dfrac{7}{8} = \dfrac{25}{8}$. Hence the area of $BFD$ (in the figure) is $\dfrac{1}{2} \cdot 3 \cdot \dfrac{25}{8} = \dfrac{75}{16}$. Therefore the actual area is $25 \cdot \dfrac{75}{16} = \dfrac{1875}{16}$ (why do we need to multiply with 25?).

### Từ vựng

| Tiếng Anh | Nghĩa tiếng Việt |
| --- | --- |
| *analytic geometry* | hình học giải tích (tọa độ) |
| *coordinate system* | hệ tọa độ |
| *is reduced to* | được quy về |
| *coordinates* | các tọa độ |
| *line* | đường thẳng |
| *$x$-axis* | trục tọa độ $Ox$ |
| *perpendicular* | vuông góc |
| *geometric properties* | các tính chất hình học |
| *algebraic properties* | các tính chất đại số |
| *quadratic equation* | phương trình bậc 2 |

**Nguyễn Phú Hoàng Lân** *(Trường ĐHKHTN, ĐHQG Hà Nội)*

---

## Bài dịch số 8

**Problem.** *Cho $m$ và $n$ là các số nguyên dương. Xét tập hợp $S = \{am + bn \mid a, b \in \mathbb{N}\}$. Chứng minh rằng $\operatorname{ƯCLN}(m, n) = 1$ khi và chỉ khi tập hợp $\mathbb{N} \setminus S$ chỉ có hữu hạn các phần tử.*

**Lời giải.** Nếu $|\mathbb{N} \setminus S|$ là hữu hạn, thì tồn tại các số tự nhiên $r, a, b, c$ và $d$ sao cho $r = am + bn$ và $r + 1 = cm + dn$. Do đó $(c - a)m + (d - b)n = 1$. Từ đó $\operatorname{ƯCLN}(m, n) = 1$.

Bây giờ, giả sử rằng $\operatorname{ƯCLN}(m, n) = 1$. Để chứng minh $|\mathbb{N} \setminus S|$ hữu hạn, ta sẽ chỉ ra tập $S$ chứa $m$ hoặc $n$ số tự nhiên liên tiếp. Giả sử rằng $am + bn = 1$, với $a$ và $b$ là các số nguyên. Ta có thể coi $a < 0$ và $b > 0$. Đặt $r = n|a|m \in S$. Ta có:

$$r + 1 = n|a|m + am + bn = (n - 1)|a|m + bn \in S;$$

$$r + 2 = n|a|m + 2am + 2bn = (n - 2)|a|m + 2bn \in S; \dots$$

$$r + (n - 1) = n|a|m + (n - 1)am + (n - 1)bn = |a|m + (n - 1)bn \in S.$$

Vậy ta đã chỉ ra rằng tồn tại $n$ số tự nhiên liên tiếp trong $S$. Phép chứng minh được hoàn tất.

*Chú ý.* Phương pháp trên có thể tổng quát hóa để chứng minh mệnh đề tương tự cho một số hữu hạn các số nguyên dương bất kỳ, không chỉ với hai số nguyên dương $m$ và $n$.

*Nhận xét.* Tòa soạn ghi nhận các bạn có bài dịch tốt ở Hà Nội, Hưng Yên, Nghệ An, Cà Mau, Vĩnh Long.

**Hồ Hải** *(Hà Nội)*
