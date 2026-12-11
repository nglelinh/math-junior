---
layout: thtt_article
title: "Nhiều cách giải cho một bài toán — Giải bài toán 78 & Đề bài toán 80"
slug: "10-nhieu-cach-giai-cho-mot-bai-toan-78"
section: "Nhiều cách giải cho một bài toán"
author: "Trương Quang An, Lê Mai & Nguyễn Văn Xá"
issue: 558
month: 12
year: 2023
magazine_pages: "44–45"
lang: vi
permalink: /thtt/558/10-nhieu-cach-giai-cho-mot-bai-toan-78/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/558/photos/sec-nhieu-cach-giai.webp' | relative_url }}" alt="Chuyên mục Nhiều cách giải cho một bài toán">
</figure>

### Bài toán 78

*Cho tứ diện $ABCD$ có $AB = CD = a, AC = BD = b, AD = BC = c$ (tứ diện gần đều). Tính thể tích tứ diện $ABCD$.*

**Cách 1.** Dựng hình chóp $D.A'B'C'$ sao cho $A, B, C$ lần lượt là trung điểm của $B'C', C'A', A'B'$. Khi đó hình chóp $D.A'B'C'$ có $DA', DB', DC'$ đôi một vuông góc với nhau.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/558/figures/fig-10-c1.svg' | relative_url }}" alt="Hình vẽ Cách 1 — Dựng hình chóp D.A'B'C'">
  <figcaption>Hình vẽ Cách 1</figcaption>
</figure>

Ta có: $V_{ABCD} = \dfrac{1}{4} V_{D.A'B'C'} = \dfrac{1}{24} DA' \cdot DB' \cdot DC'$. Mà
$$\begin{cases} DA'^2 + DC'^2 = 4b^2 \\ DA'^2 + DB'^2 = 4a^2 \\ DB'^2 + DC'^2 = 4c^2 \end{cases} \Rightarrow \begin{cases} DA'^2 = 2(a^2 + b^2 - c^2) \\ DB'^2 = 2(a^2 - b^2 + c^2) \\ DC'^2 = 2(-a^2 + b^2 + c^2). \end{cases}$$

Khi đó:
$$V_{ABCD} = \frac{\sqrt{2}}{12}\sqrt{(-a^2 + b^2 + c^2)(a^2 - b^2 + c^2)(a^2 + b^2 - c^2)}.$$

**Cách 2.** Dựng hình lăng trụ $AMN.BCD$. Từ giả thiết ta có $CDNM$ là hình thoi; các tam giác $ACN, ADM$ là các tam giác cân tại $A$, suy ra:
$$AI \perp NC, \; AI \perp DM \Rightarrow AI \perp (CDNM).$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/558/figures/fig-10-c2.svg' | relative_url }}" alt="Hình vẽ Cách 2 — Dựng hình lăng trụ AMN.BCD">
  <figcaption>Hình vẽ Cách 2</figcaption>
</figure>

Ta có:
$$V_{ABCD} = V_{C.AMN} = \frac{1}{2} V_{A.MNDC} = \frac{1}{2} \cdot 4 V_{A.IMN} = 2 V_{A.IMN} = \frac{1}{3} IA \cdot IM \cdot IN = \frac{1}{3} h \cdot m \cdot n.$$

Mà
$$\begin{cases} h^2 + m^2 = c^2 \\ h^2 + n^2 = b^2 \\ m^2 + n^2 = a^2 \end{cases} \Leftrightarrow \begin{cases} m^2 = \dfrac{a^2 - b^2 + c^2}{2} \\ n^2 = \dfrac{a^2 + b^2 - c^2}{2} \\ h^2 = \dfrac{-a^2 + b^2 + c^2}{2}. \end{cases}$$

Khi đó:
$$V_{ABCD} = \frac{\sqrt{2}}{12}\sqrt{(-a^2 + b^2 + c^2)(a^2 - b^2 + c^2)(a^2 + b^2 - c^2)}.$$

**Cách 3.** Dựng hình hộp chữ nhật $AMCN.PBQD$ có các kích thước là $m, n, p$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/558/figures/fig-10-c3.svg' | relative_url }}" alt="Hình vẽ Cách 3 — Dựng hình hộp chữ nhật AMCN.PBQD">
  <figcaption>Hình vẽ Cách 3</figcaption>
</figure>

Ta có: $V_{PADB} = V_{MABC} = V_{QBCD} = V_{NACD} = \dfrac{1}{6} V_{AMCN.PBQD}$.

Suy ra: $V_{ABCD} = \dfrac{1}{3} V_{AMCN.PBQD} = \dfrac{1}{3} m \cdot n \cdot p$.

Mà
$$\begin{cases} m^2 + n^2 = b^2 \\ m^2 + p^2 = a^2 \\ p^2 + n^2 = c^2 \end{cases} \Leftrightarrow \begin{cases} m^2 = \dfrac{a^2 + b^2 - c^2}{2} \\ n^2 = \dfrac{-a^2 + b^2 + c^2}{2} \\ p^2 = \dfrac{a^2 - b^2 + c^2}{2}. \end{cases}$$

Khi đó:
$$V_{ABCD} = \frac{\sqrt{2}}{12}\sqrt{(-a^2 + b^2 + c^2)(a^2 - b^2 + c^2)(a^2 + b^2 - c^2)}.$$

**Cách 4.** Sử dụng công thức $V_{ABCD} = \dfrac{1}{6} AB \cdot CD \cdot d(AB; CD) \cdot \sin(AB, CD)$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/558/figures/fig-10-c4.svg' | relative_url }}" alt="Hình vẽ Cách 4 — Đoạn vuông góc chung IJ của AB và CD">
  <figcaption>Hình vẽ Cách 4</figcaption>
</figure>

Gọi $I, J$ lần lượt là trung điểm của $AB$ và $CD$.
- $\triangle ABC = \triangle BAD \Rightarrow IC = ID \Rightarrow IJ \perp CD$
- $\triangle ACD = \triangle BDC \Rightarrow JA = JB \Rightarrow IJ \perp AB$
$$IJ^2 = IC^2 - CJ^2 = \frac{AC^2 + BC^2}{2} - \frac{AB^2}{4} - \frac{CD^2}{4} = \frac{b^2 + c^2 - a^2}{2}.$$
$$\cos(AB, CD) = \frac{|AD^2 + BC^2 - AC^2 - BD^2|}{2 AB \cdot CD} = \frac{|c^2 - b^2|}{a^2}.$$

Khi đó:
$$V_{ABCD} = \frac{1}{6} a^2 \cdot \sqrt{\frac{b^2 + c^2 - a^2}{2}} \cdot \sqrt{1 - \frac{(c^2 - b^2)^2}{a^4}} = \frac{\sqrt{2}}{12}\sqrt{(-a^2 + b^2 + c^2)(a^2 - b^2 + c^2)(a^2 + b^2 - c^2)}.$$

**Cách 5.** Gọi $I, J, M, N, P, Q$ lần lượt là trung điểm của $AB, CD, AC, BD, AD, BC$. Ta thấy tứ giác $MINJ$ là hình thoi. Ta chứng minh được $PQ$ vuông góc với $AD$ và $BC$ nên $PQ \perp (MINJ)$. Gọi $G$ là giao điểm của các đường $IJ, MN, PQ$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/558/figures/fig-10-c5.svg' | relative_url }}" alt="Hình vẽ Cách 5 — Bát diện PMINJQ nội tiếp tứ diện ABCD">
  <figcaption>Hình vẽ Cách 5</figcaption>
</figure>

Ta có:
$$V_{PMINJQ} = 2 V_{P.MINJ} = 2 \cdot \frac{1}{3} PG \cdot \frac{1}{2} IJ \cdot MN = \frac{1}{6} PQ \cdot IJ \cdot MN.$$

Vì $V_{AIMP} = V_{BINQ} = V_{CQMJ} = V_{DPNJ} = \dfrac{1}{8} V_{ABCD}$ nên:
$$V_{PMINJQ} = V_{ABCD} - (V_{AIMP} + V_{BINQ} + V_{CQMJ} + V_{DPNJ}) = \frac{1}{2} V_{ABCD}.$$

Suy ra $V_{ABCD} = 2 V_{PMINJQ} = \dfrac{1}{3} PQ \cdot IJ \cdot MN$. Ta tính được:
$$IJ^2 = IC^2 - CJ^2 = \frac{AC^2 + BC^2}{2} - \frac{AB^2}{4} - \frac{CD^2}{4} = \frac{b^2 + c^2 - a^2}{2}.$$
Tương tự: $PQ^2 = \dfrac{b^2 + a^2 - c^2}{2}$; $MN^2 = \dfrac{a^2 - b^2 + c^2}{2}$.

Khi đó:
$$V_{ABCD} = \frac{\sqrt{2}}{12}\sqrt{(-a^2 + b^2 + c^2)(a^2 - b^2 + c^2)(a^2 + b^2 - c^2)}.$$

*Trương Quang An (Xã Nghĩa Thắng, huyện Tư Nghĩa, Quảng Ngãi)*

*Nhận xét.* Kỳ này các bạn từ Nghệ An và Bình Định cũng đóng góp một số cách giải tương tự; đặc biệt thầy Trần Đức Phương (GV THPT Giao Thủy, Nam Định) đưa ra 7 cách giải (thêm hai cách sử dụng công thức tính thể tích khối tứ diện theo các cạnh và góc phẳng tại đỉnh $A$).

*Lê Mai (Hà Nội)*

### Đề bài toán 80

*Mời các bạn gửi lời giải BÀI TOÁN 80 dưới đây về Tòa soạn Tạp chí TH&TT trước ngày 31/1/2024.*

**Bài toán 80.** *Giải phương trình*
$$x + \frac{x}{\sqrt{x^2 - 1}} = 2\sqrt{2}.$$

*Nguyễn Văn Xá (GV THPT Yên Phong số 2, Bắc Ninh)*
