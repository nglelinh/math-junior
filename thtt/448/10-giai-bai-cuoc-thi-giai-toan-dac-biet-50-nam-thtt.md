---
layout: thtt_article
title: "Giải bài Cuộc thi giải toán đặc biệt kỉ niệm 50 năm Tạp chí TH&TT (T9/THCS, T10/THCS, T9/THPT, T10/THPT)"
slug: "10-giai-bai-cuoc-thi-giai-toan-dac-biet-50-nam-thtt"
section: "Giải bài Cuộc thi giải toán đặc biệt"
author: "Ban Biên tập TH&TT"
issue: 448
month: "10"
year: 2014
magazine_pages: "25–27"
pages: "25–27"
lang: vi
permalink: /thtt/448/10-giai-bai-cuoc-thi-giai-toan-dac-biet-50-nam-thtt/
---

## Bài T9/THCS

*Tìm tất cả các bộ ba số nguyên dương $(x, y, p)$ với $p$ là số nguyên tố, thỏa mãn phương trình $8x^3 + y^3 - 6xy = p - 1$.*

**Lời giải** *(Theo bạn Lê Phước Định, 9/1, THCS Kim Đồng, Hội An, Quảng Nam).*

Ta có $p = 8x^3 + y^3 + 1 - 6xy = (2x + y + 1)(4x^2 + y^2 + 1 - 2xy - 2x - y)$.

Vì $p$ là số nguyên tố, $x, y > 0$ nên ta suy ra

$$\begin{cases} 2x + y + 1 = p & (1) \\ 4x^2 + y^2 + 1 - 2xy - 2x - y = 1. & (2) \end{cases}$$

Ta có $(2) \Leftrightarrow (2x - y)^2 + (2x - 1)^2 + (y - 1)^2 = 2$ $(3) \Rightarrow (2x - 1)^2 \le 2 \Rightarrow 2x - 1 = 1 \Rightarrow x = 1$.

Thay vào $(3)$ ta được $(y - 2)^2 + (y - 1)^2 = 1 \Rightarrow y^2 - 3y + 2 = 0 \Rightarrow y = 1$ hoặc $y = 2$.
- Nếu $y = 1$ thay vào $(1)$ ta được $p = 4$ (loại).
- Nếu $y = 2$ thay vào $(1)$ ta được $p = 5$ (chấp nhận).

Thử lại với $(x, y, p) = (1, 2, 5)$ ta thấy thỏa mãn. Đáp số: $(x, y, p) = (1, 2, 5)$. $\square$

*Nhận xét (Đặng Hùng Thắng):* Bài này được đông đảo các bạn học sinh THCS tham gia giải, tất cả các lời giải đều đúng. Tuyên dương các bạn có lời giải tốt ở Thanh Hóa, Quảng Bình, Nghệ An, Thái Bình, Hà Nội.

## Bài T10/THCS

*Cho tam giác $ABC$, $I$ là một điểm nằm trên tia phân giác trong của góc $BAC$. Đường thẳng qua $B$ song song với $CI$ cắt $AC$ tại $D$; đường thẳng qua $C$ song song với $BI$ cắt $AB$ tại $E$. Gọi $M, N$ theo thứ tự là trung điểm của $BD, CE$. Chứng minh rằng $AI$ vuông góc với $MN$.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/448/figures/t10-thcs.svg' | relative_url }}" alt="Hình vẽ Bài T10/THCS">
  <figcaption>Hình vẽ Bài T10/THCS</figcaption>
</figure>

Kết quả bài toán là hiển nhiên với $\triangle ABC$ cân tại $A$. Ta xét trường hợp $\triangle ABC$ không cân tại $A$.

Vì $BI \parallel CE$ nên $S_{EIB} = S_{CBI}$; $CI \parallel BD$ nên $S_{DCI} = S_{BCI}$. Từ đó $S_{EIB} = S_{DCI}$. Do $I$ nằm trên tia phân giác trong của góc $BAC$ nên khoảng cách từ $I$ đến $BE$ bằng khoảng cách từ $I$ đến $CD$. Suy ra $BE = CD$. $(1)$

Gọi $K, J$ theo thứ tự là trung điểm của $BC, DE$. Dựng các hình bình hành $KBEQ, KCDP$. Ta thấy các tứ giác $KCQE, BKDP, EQDP$ đều là các hình bình hành. Do đó $M, N, J$ theo thứ tự là trung điểm các đoạn thẳng $KP, KQ, PQ$.

Từ $(1)$ ta có $KP = CD = BE = KQ$, suy ra tam giác $KPQ$ cân tại $K$, dẫn đến $KJ \perp PQ$. Mà $MN$ là đường trung bình của $\triangle KPQ$, nên $KJ \perp MN$. $(2)$

Lại có $KQ \parallel AB, KP \parallel AC$ và $KJ, AI$ theo thứ tự là phân giác các góc $\widehat{QKP}$ và $\widehat{BAC}$, nên $KJ \parallel AI$. $(3)$

Từ $(2)$ và $(3)$ suy ra $AI \perp MN$ (đpcm). $\square$

*Nhận xét (Hồ Quang Vinh):* Điểm mấu chốt trong lời giải bài toán là việc chỉ ra $BE = CD$. Tuyên dương các bạn có lời giải đúng ở Thái Bình, Thanh Hóa, Nghệ An, Quảng Nam, Kon Tum, Bà Rịa – Vũng Tàu.

## Bài T9/THPT

*Tìm tất cả các tập con khác rỗng $A, B$ của tập các số nguyên dương $\mathbb{Z}^+$ sao cho các điều kiện sau được thỏa mãn:*
i) $A \cap B = \varnothing$; $A \cup B = \mathbb{Z}^+$;
ii) *Với mọi phần tử $a \in A; b \in B$ ta có $a + b \in A$ và $2a + b \in B$.*

*(Do sơ suất, điều kiện i) bị in thiếu $A \cup B = \mathbb{Z}^+$. Tòa soạn thành thật xin lỗi bạn đọc.)*

**Lời giải.** Từ giả thiết ta suy ra trong $A$ không có phần tử $a$ mà $2a \in A$. Kí hiệu $c$ là phần tử nhỏ nhất của tập hợp $B$. Từ nhận xét trên ta có $c \in \{1, 2\}$. Ta sẽ chứng minh $c = 2$.

Phản chứng $c = 1$, khi đó $\forall a \in A \Rightarrow a + 1 \in A \Rightarrow a + 2 = (a + 1) + 1 \in A, \dots$ Do đó $a + n \in A, \forall n = 0, 1, 2, \dots$, mâu thuẫn với $2a + 1 = a + (a + 1) \in B$.

Như vậy $c = 2 \Rightarrow 1 \in A \Rightarrow 3 = 1 + 2 \in A \Rightarrow 5 = 3 + 2 \in A, \dots$ Cũng như vậy $4 = 2 \cdot 1 + 2 \in B$, $6 = 2 \cdot 1 + 4 \in B, \dots \Rightarrow$ tất cả các số nguyên dương chẵn $\in B$.

Thử lại thấy hai tập hợp $A = \{1, 3, 5, \dots\}$, $B = \{2, 4, 6, \dots\}$ thỏa mãn các điều kiện của bài toán. $\square$

*Nhận xét (Nguyễn Minh Đức):* Có hai bạn có lời giải đúng: Vũ Hồng Quân (10T, THPT chuyên Nguyễn Tất Thành, Yên Bái) và Trần Bá Trung (11T1, THPT chuyên Hưng Yên, Hưng Yên).

## Bài T10/THPT

*Cho tam giác $ABC$ không cân tại $A$ có $O, H$ lần lượt là tâm đường tròn ngoại tiếp, trực tâm của tam giác. Đường thẳng qua $A$ vuông góc với $OH$ cắt $BC$ tại $K$. Chứng minh rằng $H$ và tâm đường tròn Euler của các tam giác $ABC, ABK, ACK$ cùng thuộc một đường tròn.*

**Lời giải** *(Theo bạn Nguyễn Quang Huy, THPT chuyên ĐHKHTN, ĐHQG Hà Nội).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/448/figures/t10-thpt.svg' | relative_url }}" alt="Hình vẽ Bài T10/THPT">
  <figcaption>Hình vẽ Bài T10/THPT</figcaption>
</figure>

Gọi $E, E_b, E_c$ theo thứ tự là tâm đường tròn Euler của các tam giác $ABC, ABK, ACK$; $X, Y, Z$ theo thứ tự là trung điểm của $AB, AC, AK$; $D$ là giao điểm của $AH$ và $BC$ (hình vẽ).

Đương nhiên $E, E_b, E_c$ theo thứ tự là tâm của các đường tròn $(XYD), (XZD), (YZD)$. $(1)$

Do đó $EE_b, EE_c$ theo thứ tự vuông góc với $XD, YD$. $(2)$

Vậy

$$\begin{aligned} (HE, HD) &\equiv (AZ, XZ) \pmod{\pi} && (\text{vì } HE \perp AK \equiv AZ; \; HD \perp BC \parallel XZ) \\ &\equiv (XZ, DZ) \pmod{\pi} && (\text{vì } A \text{ và } D \text{ đối xứng với nhau qua } X\text{? Thực chất } XZ \text{ song song } BK \perp AD) \\ &\equiv \frac{1}{2}(\overrightarrow{E_b X}, \overrightarrow{E_b D}) \pmod{\pi} && (\text{vì } (1)) \\ &\equiv (E_b E, E_b D) \pmod{\pi} && (\text{vì } (2); \; E_b X = E_b D). \end{aligned}$$

Do đó $H, E, D, E_b$ cùng thuộc một đường tròn. Tương tự $H, E, D, E_c$ cùng thuộc một đường tròn. Vậy $H, E, E_b, E_c$ cùng thuộc một đường tròn. $\square$

*Nhận xét (Nguyễn Minh Hà):* Đây là bài toán hay nhưng không quá khó, tuy nhiên chỉ có $8$ bạn tham gia giải. Tuyên dương $7$ bạn còn lại có lời giải đúng ở Cần Thơ, Thanh Hóa, Nam Định, Nghệ An, Hà Tĩnh.
