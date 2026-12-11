---
layout: thtt_article
title: "Giai điệu Parabol"
slug: "09-giai-dieu-parabol"
section: "Tìm hiểu sâu toán học phổ thông"
author: "Lê Hữu Dũng (Trường PTTH Lê Quý Đôn, Đà Nẵng)"
issue: 262
month: "04"
year: 1999
magazine_pages: "19"
pages: "19"
lang: vi
permalink: /thtt/262/09-giai-dieu-parabol/
---

## 1. Bài toán 1

Từ điểm $A$ ngoài parabol $(P)$ vẽ các tiếp tuyến $AM, AN$ ($M, N$ là các tiếp điểm). Một đường thẳng tiếp xúc với $(P)$ tại $T$ và cắt các tia $AM, AN$ lần lượt tại $B$ và $C$. Chứng minh rằng:
$$\frac{BM}{BA} = \frac{CA}{CN} = \frac{TB}{TC}.$$

**Giải.** Ta sử dụng tính chất tiếp tuyến của $(P)$: *Hình chiếu của tiêu điểm của parabol lên một tiếp tuyến thì nằm trên tiếp tuyến qua đỉnh của parabol* $(1)$ *(Bạn đọc tự chứng minh).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/262/figures/parabol-hinh1.svg' | relative_url }}" alt="Hình 1: Parabol (P) với tiêu điểm F, đường chuẩn Delta và các tiếp tuyến AM, AN, BC">
  <figcaption>Hình 1</figcaption>
</figure>

Xem hình 1. Gọi $F$ là tiêu điểm. Gọi $Q, S, V$ lần lượt là hình chiếu vuông góc của $M, T, N$ lên đường chuẩn $\Delta$.

Theo $(1)$ thì $MA \perp FQ$ tại $H$, $TC \perp FS$ tại $I$, $NA \perp FV$ tại $K$ và ba điểm $H, I, K$ đều nằm trên tiếp tuyến $d$ đi qua đỉnh parabol $(P)$. Từ đó từng bộ 4 điểm sau nằm trên đường tròn: $(B, F, H, I)$, $(A, H, F, K)$ *(bản in ghi $(A, T, F, K)$)*, $(C, I, F, K)$. Áp dụng tính chất của các góc nội tiếp và các góc có cạnh tương ứng vuông góc ta có:
$$\angle FMH = \angle HMQ = \angle SQF = \angle IHF = \angle FAK \quad \text{và} \quad \angle IHF = \angle IBF. \qquad (2)$$

Tương tự có:
$$\angle FTC = \angle CTS = \angle FSV = \angle FIK = \angle FCK \quad \text{và} \quad \angle FIK = \angle FBH.$$

Từ đây suy ra:
$$\angle FBM = \angle FTB = \angle FCA. \qquad (3)$$

Từ $(2)$ và $(3)$ suy ra $\triangle FBM \sim \triangle FTB \sim \triangle FCA$ nên:
$$\frac{BM}{BF} = \frac{TB}{TF} = \frac{CA}{CF}. \qquad (4)$$

Tương tự có $\triangle ABF \sim \triangle CTF \sim \triangle NCF$ nên:
$$\frac{BA}{BF} = \frac{TC}{TF} = \frac{CN}{CF}. \qquad (5)$$

Từ $(4)$ và $(5)$ có $\dfrac{BM}{BA} = \dfrac{TB}{TC} = \dfrac{CA}{CN}$ (đpcm).

## 2. Bài toán 2

Với giả thiết như bài toán 1, một cát tuyến tùy ý qua $A$ cắt $(P)$ ở $R, Q$ và cắt $MN$ ở $D$. Chứng minh $(ADRQ)$ là một hàng điểm điều hòa (tức là $\dfrac{\overline{RA}}{\overline{RD}} = -\dfrac{\overline{QA}}{\overline{QD}}$, kí hiệu $(ADRQ) = -1$).

**Giải.** Xem hình 2. Chọn hệ trục tọa độ $Oxy$ sao cho phương trình của $(P)$ là $y = ax^2$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/262/figures/parabol-hinh2.svg' | relative_url }}" alt="Hình 2: Cát tuyến AQ cắt parabol tại R, Q và cắt MN tại D">
  <figcaption>Hình 2</figcaption>
</figure>

Phương trình đường thẳng $AQ$ qua $A(x_0, y_0)$ là $y = k(x - x_0) + y_0$. Vì $R, Q \in (P) \cap AQ$ nên $x_R, x_Q$ là nghiệm của phương trình:
$$ax^2 - kx + kx_0 - y_0 = 0. \qquad (6)$$

Gọi $D'$ là điểm sao cho $(AD'RQ) = -1 \implies \overline{AR} \cdot \overline{D'Q} = \overline{RD'} \cdot \overline{AQ}$
$$\implies 2(x_0 x_{D'} + x_R x_Q) = (x_0 + x_{D'})(x_R + x_Q)$$
$$\implies 2\left(x_0 x_{D'} + \frac{kx_0 - y_0}{a}\right) = (x_0 + x_{D'})\frac{k}{a} \quad (\text{do } (6))$$
$$\implies k(x_{D'} - x_0) = 2(ax_0 x_{D'} - y_0). \qquad (7)$$

$D' \in AQ \implies y_{D'} = k(x_{D'} - x_0) + y_0$. Từ đó và $(7)$ có $y_{D'} = 2ax_0 x_{D'} - y_0$.

Vậy $D' \in$ đường thẳng $y = 2ax_0 x - y_0$ $(8)$. Dễ thấy điểm $M(x_M, y_M)$ nằm trên tiếp tuyến tại $M$, đi qua $A(x_0, y_0)$ nên tọa độ thỏa mãn $(8)$. Tương tự, tọa độ $N(x_N, y_N)$ cũng thỏa mãn $(8)$, nghĩa là đường thẳng $(8)$ đi qua $M, N$.

$\implies D'$ là giao điểm của $MN$ và $AQ \implies D' \equiv D \implies$ Đpcm.

## 3. Bình luận

Cuộc hòa tấu của bài toán 1 và 2 cho ta 1 giai điệu đẹp ngất:
$$\begin{cases} \dfrac{BM}{BA} = \dfrac{CA}{CN} = \dfrac{TB}{TC} \\ (ADRQ) = -1 \end{cases} \qquad (*)$$

Xin tạm dịch $(*)$ thành lời:
> *Ba dây hòa điệu nhịp nhàng,*  
> *Một dây, bốn ngón chạy hàng nốt hoa.*

## 4. Áp dụng

Với giả thiết bài toán 1, chứng minh:
a) Trực tâm của $\triangle ABC$ thuộc đường chuẩn của $(P)$.
b) Nếu $A$ thuộc trục của $(P)$ thì $AB + AC$ không đổi.
c) Nếu $A$ chạy trên đường thẳng không cắt $(P)$ thì $MN$ đi qua 1 điểm cố định.
d) Tìm quỹ tích tâm đường tròn nội tiếp $\triangle CBF$.
