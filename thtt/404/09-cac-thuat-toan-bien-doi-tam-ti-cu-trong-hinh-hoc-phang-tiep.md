---
layout: thtt_article
title: "Các thuật toán biến đổi tâm tỉ cự trong hình học phẳng (Tiếp theo kì trước)"
slug: "09-cac-thuat-toan-bien-doi-tam-ti-cu-trong-hinh-hoc-phang-tiep"
section: "Tìm hiểu sâu thêm Toán học sơ cấp"
author: "Nguyễn Minh Hà (GV THPT chuyên ĐHSP Hà Nội)"
issue: 404
month: "02"
year: 2011
magazine_pages: "13–15"
pages: "13–15"
lang: vi
permalink: /thtt/404/09-cac-thuat-toan-bien-doi-tam-ti-cu-trong-hinh-hoc-phang-tiep/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/404/photos/header-tim-hieu-sau.webp' | relative_url }}" alt="Tìm hiểu sâu thêm Toán học sơ cấp">
</figure>

### V. CÁC BÀI TOÁN

Trong mục này, tiện ích của các thuật toán biến đổi tâm tỉ cự trên mặt phẳng và kĩ thuật sử dụng các thuật toán này được giới thiệu thông qua một số các bài toán và lời giải của chúng.

#### Bài toán 1

*Các điểm $M, N, P, Q, R, S$ theo thứ tự là trung điểm của các cạnh $AB, BC, CD, DE, EF, FA$ của lục giác $ABCDEF$. Chứng minh rằng hai tam giác $MPR, NQS$ có cùng trọng tâm.*

**Lời giải.** *(Hình 1)*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/404/figures/09-hinh-1.svg' | relative_url }}" alt="Hình 1 — Bài toán 1">
  <figcaption>Hình 1</figcaption>
</figure>

Đặt $G \equiv \left[\dfrac{A}{1}, \dfrac{B}{1}, \dfrac{C}{1}, \dfrac{D}{1}, \dfrac{E}{1}, \dfrac{F}{1}\right]$. Theo định lí 6 thì

$$G \equiv \left[\left[\frac{A}{1}, \frac{B}{1}\right], \left[\frac{C}{1}, \frac{D}{1}\right], \left[\frac{E}{1}, \frac{F}{1}\right]\right] = \left[\frac{M}{2}, \frac{P}{2}, \frac{R}{2}\right].$$

Từ đó, theo hệ quả 2 của định lí 10, suy ra $G$ là trọng tâm của tam giác $MPR$. Theo các định lí 1 và 6 thì

$$G \equiv \left[\left[\frac{B}{1}, \frac{C}{1}\right], \left[\frac{D}{1}, \frac{E}{1}\right], \left[\frac{F}{1}, \frac{A}{1}\right]\right] = \left[\frac{N}{2}, \frac{Q}{2}, \frac{S}{2}\right].$$

Từ đó, theo hệ quả 2 của định lí 10, suy ra $G$ là trọng tâm của tam giác $NQS$. Vậy hai tam giác $MPR$ và $NQS$ có cùng trọng tâm. $\blacksquare$

#### Bài toán 2

*Cho tam giác $ABC$ có trọng tâm $G$. $M$ là điểm bất kì. $A', B', C'$ theo thứ tự là điểm đối xứng của $M$ qua trung điểm của các cạnh $BC, CA, AB$. Chứng minh rằng $AA', BB', CC'$ đồng quy tại trung điểm mỗi đoạn và điểm đồng quy này chia đoạn thẳng $GM$ theo tỉ số $\dfrac{1}{3}$.*

**Lời giải.** *(Hình 2)*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/404/figures/09-hinh-2.svg' | relative_url }}" alt="Hình 2 — Bài toán 2">
  <figcaption>Hình 2</figcaption>
</figure>

Đặt $K \equiv \left[\dfrac{A}{1}, \dfrac{B}{1}, \dfrac{C}{1}, \dfrac{M}{-1}\right]$. Dễ thấy tứ giác $MBA'C$ là hình bình hành. Từ đó, theo định lí 6 và hệ quả 3 của định lí 10, suy ra

$$K \equiv \left[\frac{A}{1}, \left[\frac{B}{1}, \frac{C}{1}, \frac{M}{-1}\right]\right] = \left[\frac{A}{1}, \frac{A'}{1}\right].$$

Do đó, theo hệ quả của định lí 9, $K$ là trung điểm của $AA'$. Tương tự, $K$ là trung điểm của $BB', CC'$. Vậy $AA', BB', CC'$ đồng quy tại trung điểm $K$ của mỗi đoạn $(1)$.

Theo định lí 6 và hệ quả 2 của định lí 10, ta có

$$K \equiv \left[\left[\frac{A}{1}, \frac{B}{1}, \frac{C}{1}\right], \frac{M}{-1}\right] = \left[\frac{G}{3}, \frac{M}{-1}\right].$$

Vậy, theo định lí 9, điểm $K$ chia đoạn thẳng $GM$ theo tỉ số $\dfrac{1}{3}$ $(2)$. Từ $(1)$ và $(2)$ suy ra điều phải chứng minh. $\blacksquare$

#### Bài toán 3

*Cho tứ giác $ABCD$ ngoại tiếp đường tròn $(I)$. Các điểm $E, F$ theo thứ tự là trung điểm của $AC, BD$. Chứng minh rằng ba điểm $I, E, F$ thẳng hàng.*

**Lời giải.**

**Bổ đề.** *Cho đa giác $A_1 A_2 \ldots A_n$. Nếu các vectơ $\vec{e}_1, \vec{e}_2, \ldots, \vec{e}_n$ có độ dài bằng nhau và $(\vec{e}_i, \overrightarrow{A_i A_{i+1}}) = \dfrac{\pi}{2}$, $\forall i = 1, 2, \ldots, n$ thì $\displaystyle\sum_{1 \le i \le n} A_i A_{i+1} \cdot \vec{e}_i = \vec{0}$ (xem $A_{n+1} \equiv A_1$).*

Bổ đề trên là quen thuộc, phép chứng minh xin dành cho bạn đọc.

*Trở lại giải bài toán 3* *(Hình 3)*.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/404/figures/09-hinh-3.svg' | relative_url }}" alt="Hình 3 — Bài toán 3">
  <figcaption>Hình 3</figcaption>
</figure>

Gọi $M, N, P, Q$ theo thứ tự là tiếp điểm của đường tròn $(I)$ với $AB, BC, CD, DA$. Đặt $AM = AQ = x$; $BN = BM = y$; $CP = CN = z$; $DQ = DP = t$. Chú ý rằng $IM = IN = IP = IQ$ và $AB = x + y$; $BC = y + z$; $CD = z + t$; $DA = t + x$. Từ bổ đề trên, ta có

$$I \equiv \left[\frac{M}{x + y}, \frac{N}{y + z}, \frac{P}{z + t}, \frac{Q}{t + x}\right].$$

Từ đó, theo các định lí 9, 6, 1, 3 và hệ quả của định lí 9, suy ra

$$I \equiv \left[\left[\frac{A}{y}, \frac{B}{x}\right], \left[\frac{B}{z}, \frac{C}{y}\right], \left[\frac{C}{t}, \frac{D}{z}\right], \left[\frac{D}{x}, \frac{A}{t}\right]\right] = \left[\left[\frac{A}{y}, \frac{A}{t}\right], \left[\frac{B}{x}, \frac{B}{z}\right], \left[\frac{C}{y}, \frac{C}{t}\right], \left[\frac{D}{z}, \frac{D}{x}\right]\right]$$

$$= \left[\left[\frac{A}{y + t}, \frac{C}{y + t}\right], \left[\frac{B}{x + z}, \frac{D}{x + z}\right]\right] = \left[\frac{E}{2(y + t)}, \frac{F}{2(x + z)}\right].$$

Vậy theo định lí 9, điểm $I$ thuộc đoạn $EF$. $\blacksquare$

#### Bài toán 4

*Cho tam giác $ABC$. Điểm $M$ di động ở miền trong tam giác. $H, I, K$ theo thứ tự là hình chiếu của điểm $M$ trên các đường thẳng $BC, CA, AB$. Tìm quỹ tích trọng tâm của tam giác $HIK$.*

**Lời giải.** *(Hình 4)*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/404/figures/09-hinh-4.svg' | relative_url }}" alt="Hình 4 — Bài toán 4">
  <figcaption>Hình 4</figcaption>
</figure>

Gọi $AA', BB', CC'$ là các đường cao của tam giác $ABC$. Đặt

$$X \equiv \left[\frac{A}{2}, \frac{A'}{1}\right]; \qquad Y \equiv \left[\frac{B}{2}, \frac{B'}{1}\right]; \qquad Z \equiv \left[\frac{C}{2}, \frac{C'}{1}\right]. \qquad (1)$$

*Phần thuận.* Giả sử $G$ là trọng tâm của tam giác $HIK$. Vì $M$ nằm trong tam giác $ABC$ nên theo hệ quả 1 của định lí 10, tồn tại các số dương $\alpha, \beta, \gamma$ sao cho $\dfrac{M}{\alpha + \beta + \gamma} = \left[\dfrac{A}{\alpha}, \dfrac{B}{\beta}, \dfrac{C}{\gamma}\right]$.

Từ đó, qua các phép chiếu song song: phương $AA'$ xuống đường thẳng $BC$; phương $BB'$ xuống đường thẳng $CA$; phương $CC'$ xuống đường thẳng $AB$, theo định lí 8, ta có

$$\frac{H}{\alpha + \beta + \gamma} = \left[\frac{A'}{\alpha}, \frac{B}{\beta}, \frac{C}{\gamma}\right]; \qquad \frac{I}{\alpha + \beta + \gamma} = \left[\frac{A}{\alpha}, \frac{B'}{\beta}, \frac{C}{\gamma}\right]; \qquad \frac{K}{\alpha + \beta + \gamma} = \left[\frac{A}{\alpha}, \frac{B}{\beta}, \frac{C'}{\gamma}\right]. \qquad (2)$$

Vì $G$ là trọng tâm của tam giác $HIK$ nên theo hệ quả 2 của định lí 10, chú ý tới $(2)$, theo các định lí 6, 1, chú ý tới $(1)$, theo định lí 2 và hệ quả 1 của định lí 10, ta có

$$G \equiv \left[\frac{H}{\alpha + \beta + \gamma}, \frac{I}{\alpha + \beta + \gamma}, \frac{K}{\alpha + \beta + \gamma}\right] = \left[\frac{A'}{\alpha}, \frac{B}{\beta}, \frac{C}{\gamma}, \frac{A}{\alpha}, \frac{B'}{\beta}, \frac{C}{\gamma}, \frac{A}{\alpha}, \frac{B}{\beta}, \frac{C'}{\gamma}\right]$$

$$= \left[\left[\frac{A}{2\alpha}, \frac{A'}{\alpha}\right], \left[\frac{B}{2\beta}, \frac{B'}{\beta}\right], \left[\frac{C}{2\gamma}, \frac{C'}{\gamma}\right]\right] = \left[\frac{X}{3\alpha}, \frac{Y}{3\beta}, \frac{Z}{3\gamma}\right] \equiv \left[\frac{X}{\alpha}, \frac{Y}{\beta}, \frac{Z}{\gamma}\right] \in \triangle XYZ.$$

*Phần đảo.* Dành cho bạn đọc.

*Kết luận.* Quỹ tích trọng tâm tam giác $HIK$ là miền tam giác $XYZ$. $\blacksquare$

#### Bài toán 5

*Cho tam giác $ABC$, trọng tâm $G$, tâm đường tròn nội tiếp $I$. Các đường tròn bàng tiếp theo thứ tự tiếp xúc với các cạnh $BC, CA, AB$ tại $M, N, P$. Chứng minh rằng $AM, BN, CP$ đồng quy tại điểm $K \equiv \left[\dfrac{A}{p - a}, \dfrac{B}{p - b}, \dfrac{C}{p - c}\right]$ và $K$ chia đoạn thẳng $IG$ theo tỉ số $\dfrac{3}{2}$ (trong đó $p$ là nửa chu vi tam giác, $BC = a, CA = b, AB = c$).*

**Lời giải.** *(Hình 5)*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/404/figures/09-hinh-5.svg' | relative_url }}" alt="Hình 5 — Bài toán 5">
  <figcaption>Hình 5</figcaption>
</figure>

Gọi $E$ và $F$ theo thứ tự là tiếp điểm của đường tròn bàng tiếp đối diện với đỉnh $A$ với các tia $AB$ và $AC$. Ta thấy $2AE = 2AF = 2p$. Suy ra $BM = BE = AE - AB = p - c$. Tương tự $BM = AN = p - c$; $CN = BP = p - a$; $AP = CM = p - b$.

Từ đó theo định lí 9 ta có

$$M \equiv \left[\frac{B}{p - b}, \frac{C}{p - c}\right]; \qquad N \equiv \left[\frac{C}{p - c}, \frac{A}{p - a}\right]; \qquad P \equiv \left[\frac{A}{p - a}, \frac{B}{p - b}\right].$$

Vậy chú ý rằng $p - a + p - b + p - c = p \ne 0$, theo định lí 11, $AM, BN, CP$ đồng quy tại điểm $K \equiv \left[\dfrac{A}{p - a}, \dfrac{B}{p - b}, \dfrac{C}{p - c}\right]$.

Mặt khác, theo các định lí 3, 6, 1, các hệ quả 2, 4 của định lí 10 và theo định lí 2, ta có

$$K \equiv \left[\left[\frac{A}{p}, \frac{A}{-a}\right], \left[\frac{B}{p}, \frac{B}{-b}\right], \left[\frac{C}{p}, \frac{C}{-c}\right]\right] = \left[\left[\frac{A}{p}, \frac{B}{p}, \frac{C}{p}\right], \left[\frac{A}{-a}, \frac{B}{-b}, \frac{C}{-c}\right]\right] = \left[\frac{G}{3p}, \frac{I}{-2p}\right].$$

Vậy theo định lí 9 thì điểm $K$ chia đoạn thẳng $IG$ theo tỉ số $\dfrac{3}{2}$. $\blacksquare$

---

### BÀI TẬP THAM KHẢO

1. Cho tam giác $ABC$, trọng tâm $G$. Điểm $M$ nằm trong tam giác. $AM, BM, CM$ theo thứ tự cắt $BC, CA, AB$ tại $A_1, B_1, C_1$. Các điểm $X, X_1, Y, Y_1, Z, Z_1$ theo thứ tự là trung điểm của các đoạn $BC, B_1C_1, CA, C_1A_1, AB, A_1B_1$. Chứng minh rằng $XX_1, YY_1, ZZ_1$ đồng quy tại một điểm và điểm đó chia đoạn thẳng $GM$ theo tỉ số $-\dfrac{1}{3}$.
2. Cho tam giác $ABC$ và điểm $M$ nằm trong tam giác. $AM, BM, CM$ theo thứ tự cắt các đoạn $BC, CA, AB$ tại $A_1, B_1, C_1$ và theo thứ tự cắt các đoạn $B_1C_1, C_1A_1, A_1B_1$ tại $A_2, B_2, C_2$. Chứng minh rằng:
   a) $S_{A_1B_1C_1} \le \dfrac{1}{4}S_{ABC}$.
   b) $S_{A_1B_1C_1}^2 \le S_{ABC} \cdot S_{A_2B_2C_2}$.
3. Cho tam giác $ABC$, các đường tròn $(O_1), (O_2), (O_3)$ nằm trong tam giác, đôi một tiếp xúc ngoài với nhau và theo thứ tự tiếp xúc với hai cạnh của các góc $\widehat{BAC}, \widehat{CBA}, \widehat{ACB}$. Gọi $T_1, T_2, T_3$ theo thứ tự là tiếp điểm của các cặp đường tròn $(O_2), (O_3)$; $(O_3), (O_1)$; $(O_1), (O_2)$. Chứng minh rằng $AT_1, BT_2, CT_3$ đồng quy.
4. Cho tam giác $ABC$. Đường tròn nội tiếp tâm $I$ của tam giác theo thứ tự tiếp xúc với các cạnh $BC, CA, AB$ tại $X, Y, Z$. Đặt $M = BY \cap XZ$; $N = CZ \cap XY$. Gọi $E, F$ theo thứ tự là trung điểm của $MY, NZ$. Chứng minh rằng $AI, YF, ZE$ đồng quy.
