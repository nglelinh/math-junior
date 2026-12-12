---
layout: thtt_article
title: "Hai lời giải câu 3b, đề TST Việt Nam 2021"
slug: "06-hai-loi-giai-cau-3b-de-tst-viet-nam-2021"
section: "Bạn đọc tìm tòi"
author: "Nguyễn Minh Hà – Trịnh Huy Vũ (Hà Nội)"
issue: 528
month: 6
year: 2021
magazine_pages: "17–20, 23"
pages: "17–20, 23"
lang: vi
permalink: /thtt/528/06-hai-loi-giai-cau-3b-de-tst-viet-nam-2021/
---

<figure class="thtt-fig thtt-sec-banner">
  <img src="{{ '/public/thtt/528/photos/sec-tim-toi.webp' | relative_url }}" alt="Bạn đọc tìm tòi">
</figure>

Câu 3b, Đề TST Việt Nam 2021 là một bài toán hình học khó. Trong bài viết này, trước hết chúng tôi sẽ giới thiệu với bạn đọc TH&TT hai lời giải của bài toán trên, sau đó là một vài nhận xét.

Trước hết xin phát biểu lại bài toán.

**Bài toán.** Cho tam giác $ABC$, $N$ là tâm đường tròn Euler. $A_b, A_c$ theo thứ tự là điểm đối xứng của $B, C$ qua $NC, NB$. $B_c, B_a$ theo thứ tự là điểm đối xứng của $C, A$ qua $NA, NC$. $C_a, C_b$ theo thứ tự là điểm đối xứng của $A, B$ qua $NB, NA$. $m_a, m_b, m_c$ là các đường thẳng qua $N$ và theo thứ tự vuông góc với $A_bA_c, B_cB_a, C_aC_b$. Chứng minh rằng ảnh đối xứng của $m_a, m_b, m_c$ theo thứ tự qua $BC, CA, AB$ đồng quy.

---

### Lời giải 1 (TS. Nguyễn Minh Hà, Hà Nội)

Ta cần có một bổ đề.

**Bổ đề 1.** Cho tam giác $ABC$, $N$ là tâm đường tròn Euler. $B_c, B_a$ theo thứ tự là điểm đối xứng của $C, A$ qua $NA, NC$. $C_a, C_b$ theo thứ tự là điểm đối xứng của $A, B$ qua $NB, NA$. Khi đó

$$(B_cB_a, C_bC_a) \equiv (CC_a, BB_a) \pmod{\pi}.$$

*Chứng minh.* Gọi $H$ là trực tâm của tam giác $ABC$; $O_a, O_b, O_c$ theo thứ tự là tâm của các đường tròn $(HBC), (HCA), (HAB)$; $E$ là điểm đối xứng của $C_a$ qua $NA$ (h.1.1).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/528/figures/fig-06-1.svg' | relative_url }}" alt="Hình 1.1 - Chứng minh Bổ đề 1">
  <figcaption>Hình 1.1</figcaption>
</figure>

Vì $B_a, C_a$ theo thứ tự là điểm đối xứng của $A$ qua $NC, NB$ và $E$ là điểm đối xứng của $C_a$ qua $NA$ nên $NB_a = NA = NC_a = NE$.

Do đó $B_a, A, C_a, E$ cùng thuộc một đường tròn, kí hiệu $AA$ là tiếp tuyến tại $A$ của đường tròn này. Dễ thấy $N$ là trung điểm chung của $AO_a, BO_b, CO_c$ và $O_a, O_b, O_c$ theo thứ tự là tâm của các đường tròn $(HBC), (HCA), (HAB)$.

Từ đó, chú ý rằng $B_c, C_b$ theo thứ tự là điểm đối xứng của $C, B$ qua $NA$; $C_a, B_a$ theo thứ tự là điểm đối xứng của $A$ qua $NB, NC$, suy ra $B_c, C_b$ thuộc $(HBC)$; $C_a$ thuộc $(HCA)$; $B_a$ thuộc $(HAB)$.

Vì $AN \perp AA$ và $C_b$ là điểm đối xứng của $B$ qua $NA$ nên $AN \perp AA \parallel BC_b$.

Vậy, chú ý rằng $C, C_a, C_b$ theo thứ tự là điểm đối xứng của $B_c, E, B$ qua $NA$, ta có:

$$\begin{aligned}
(B_aE, B_aB) &\equiv (B_aE, B_aA) + (B_aA, B_aB) \\
&\equiv (AE, AA) + (HA, HB) \pmod{\pi} \\
&\equiv (AE, BC_b) + (HA, HB) \\
&\equiv (BC_b, AC_a) + (HA, HB) \\
&\equiv (BC_b, HB) + (HA, AC_a) \pmod{\pi} \\
&\equiv (CC_b, HC) + (HC, CC_a) \\
&\equiv (CC_b, CC_a) \equiv (B_cE, B_cB) \pmod{\pi}.
\end{aligned}$$

Do đó $B, B_a, B_c, E$ cùng thuộc một đường tròn.

Từ đó, lại chú ý rằng $C, C_a, C_b$ theo thứ tự là điểm đối xứng của $B_c, E, B$ qua $NA$, suy ra:

$$(B_cB_a, BB_a) \equiv (B_cE, BE) \equiv (C_bC_a, CC_a) \pmod{\pi}.$$

Điều đó có nghĩa là

$$(B_cB_a, C_bC_a) \equiv (BB_a, CC_a) \pmod{\pi}.$$

**Trở lại giải bài toán trên.**

Gọi $n_a, n_b, n_c$ theo thứ tự là ảnh đối xứng của $m_a, m_b, m_c$ qua $BC, CA, AB$; $X, Y, Z$ theo thứ tự là điểm đối xứng của $N$ qua $BC, CA, AB$; $K$ là giao điểm của $n_b, n_c$; $K'$ là giao điểm của $n_c, n_a$; $(O)$ là đường tròn ngoại tiếp tam giác $ABC$; $(O_b), (O_c)$ theo thứ tự là ảnh đối xứng của $(O)$ qua $AC, AB$; $U, V$ theo thứ tự là điểm đối xứng của $B_a, C_a$ qua $AB, AC$ (h.1.2).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/528/figures/fig-06-2.svg' | relative_url }}" alt="Hình 1.2 - Lời giải 1">
  <figcaption>Hình 1.2</figcaption>
</figure>

Như phép chứng minh bổ đề 1, $B_a, C_a$ theo thứ tự thuộc $(O_c), (O_b)$. Do đó $U, V$ thuộc $(O)$.

Dễ thấy $B, C$ theo thứ tự là tâm của các đường tròn $(NXZ), (NXY)$.

Vậy, chú ý rằng $n_b, n_c$ theo thứ tự là ảnh đối xứng của $m_b, m_c$ qua $CA, AB$ và $m_b \perp B_cB_a$; $m_c \perp C_bC_a$; $NB \perp AC_a$; $NC \perp AB_a$, theo bổ đề 1, ta có:

$$\begin{aligned}
(KY, KZ) &\equiv (KY, AC) + (AC, AB) + (AB, KZ) \pmod{\pi} \\
&\equiv (AC, m_b) + (AC, AB) + (m_c, AB) \\
&\equiv 2(AC, AB) + (m_c, m_b) \pmod{\pi} \\
&\equiv 2(AC, AB) + \frac{\pi}{2} + \frac{\pi}{2} + (m_c, m_b) \pmod{\pi} \\
&\equiv 2(AC, AB) + (NB, AC_a) + (AB_a, NC) + (C_bC_a, B_cB_a) \pmod{\pi} \\
&\equiv 2(AC, AB) + (NB, NC) + (AB_a, AC_a) + (CC_a, BB_a) \pmod{\pi} \\
&\equiv 2(AC, AB) + (NB, NC) + (AB_a, BB_a) + (CC_a, AC_a) \pmod{\pi} \\
&\equiv 2(AC, AB) + (NB, NC) + (BU, AU) + (AV, CV) \pmod{\pi} \\
&\equiv 2(AC, AB) + (NB, NC) + (BC, AC) + (AB, CB) \pmod{\pi} \\
&\equiv 2(AC, AB) + (NB, NC) + (AB, AC) \\
&\equiv (AC, AB) + (NB, NC) \pmod{\pi} \\
&\equiv (AC, NC) + (NB, AB) \\
&\equiv \frac{1}{2}(\overline{YC}, \overline{NC}) + \frac{1}{2}(\overline{NB}, \overline{ZB}) \pmod{\pi} \\
&\equiv (YX, NX) + (NX, ZX) \equiv (XY, XZ) \pmod{\pi}.
\end{aligned}$$

Do đó $K$ thuộc đường tròn $(XYZ)$. Tương tự $K'$ cũng thuộc đường tròn $(XYZ)$.

Vậy, chú ý rằng $Z, K, K'$ cùng thuộc $n_c$, $K, K'$ cùng thuộc đường tròn $(XYZ)$ và $K, K'$ cùng khác $Z$, suy ra $K$ trùng $K'$.

Tóm lại $n_a, n_b, n_c$ đồng quy tại $K$ (đpcm).

---

### Lời giải 2 (Trịnh Huy Vũ, SV khoa Toán ĐHKHTN, ĐHQG Hà Nội)

Ta cần có ba bổ đề.

**Bổ đề 2.** Cho tam giác $ABC$, $O$ là tâm đường tròn ngoại tiếp. $B_1, C_1$ theo thứ tự là điểm đối xứng của $B, C$ qua $AC, AB$. $O_a$ là điểm đối xứng của $O$ qua $BC$. Khi đó tâm của đường tròn $(AB_1C_1)$ thuộc $AO_a$.

*Chứng minh.* Gọi $K$ là tâm của đường tròn $(AB_1C_1)$ (h.2.1). Vì $O$ là tâm đường tròn ngoại tiếp tam giác $ABC$ và $B_1$ là điểm đối xứng của $B$ qua $AC$ nên:

$$\frac{AB}{AB_1} = 1 = \frac{OB}{OC}; \qquad (\overline{AB}, \overline{AB_1}) \equiv 2(AB, AC) \equiv (\overline{OB}, \overline{OC}) \pmod{2\pi}.$$

Do đó các tam giác $ABB_1, OBC$ đồng dạng cùng hướng $(1)$. Từ đó, chú ý rằng $C_1$ là điểm đối xứng của $C$ qua $AB$ và $O_a$ là điểm đối xứng của $O$ qua $BC$, suy ra:

$$\frac{BA}{BO_a} = \frac{BA}{BO} = \frac{BB_1}{BC} = \frac{BB_1}{BC_1};$$

$$\begin{aligned}
(\overline{BA}, \overline{BO_a}) &\equiv (\overline{BA}, \overline{BC}) + (\overline{BC}, \overline{BO_a}) \\
&\equiv (\overline{BC_1}, \overline{BA}) + (\overline{BO}, \overline{BC}) \pmod{2\pi} \\
&\equiv (\overline{BC_1}, \overline{BA}) + (\overline{BA}, \overline{BB_1}) \equiv (\overline{BC_1}, \overline{BB_1}) \\
&\equiv -(\overline{BB_1}, \overline{BC_1}) \pmod{2\pi}.
\end{aligned}$$

Vậy các tam giác $BAO_a, BB_1C_1$ đồng dạng ngược hướng.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/528/figures/fig-06-3.svg' | relative_url }}" alt="Hình 2.1 - Chứng minh Bổ đề 2">
  <figcaption>Hình 2.1</figcaption>
</figure>

Từ đó, chú ý rằng $K$ là tâm đường tròn $(AB_1C_1)$, suy ra:

$$\begin{aligned}
(AK, AO_a) &\equiv (AK, AC_1) + (AC_1, AO_a) \\
&\equiv \frac{1}{2}(\overline{AK}, \overline{KC_1}) + (AC_1, AO_a) \pmod{\pi} \\
&\equiv \frac{1}{2}(\overline{AK}, \overline{KA}) + \frac{1}{2}(\overline{KA}, \overline{KC_1}) + (AC_1, AO_a) \\
&\equiv \frac{\pi}{2} + (B_1A, B_1C_1) + (AC_1, AO_a) \pmod{\pi} \\
&\equiv \frac{\pi}{2} + (B_1A, B_1B) + (B_1B, B_1C_1) + (AC_1, AO_a) \pmod{\pi} \\
&\equiv \frac{\pi}{2} + (BB_1, BA) - (AB, AO_a) + (AC_1, AO_a) \pmod{\pi} \\
&\equiv \frac{\pi}{2} + (BB_1, BA) + (AC_1, AB) \pmod{\pi} \\
&\equiv \frac{\pi}{2} + (BB_1, BA) + (AO_a, AB) + (AC_1, AO_a) \\
&\equiv \frac{\pi}{2} + (BB_1, BA) + (AB, AC) \\
&\equiv \frac{\pi}{2} + (BB_1, AC) \\
&\equiv \frac{\pi}{2} + \frac{\pi}{2} \equiv 0 \pmod{\pi}.
\end{aligned}$$

Điều đó có nghĩa là $K$ thuộc $AO_a$.

**Bổ đề 3.** Cho bốn điểm $A, B, C, D$, không có ba điểm nào thẳng hàng và không có ba điểm nào là ba đỉnh của một tam giác nhận điểm còn lại là trực tâm. Khi đó đường tròn Euler của các tam giác $BCD, CDA, DAB, ABC$ cùng đi qua một điểm.

*Chứng minh.* Gọi $X, Y, Z, U, V, W$ theo thứ tự là trung điểm của $BC, CA, AB, AD, BD, CD$ (h.2.2). Dễ thấy $(XWV), (YUW), (ZVU), (XYZ)$ theo thứ tự là đường tròn Euler của các tam giác $BCD, CDA, DAB, ABC$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/528/figures/fig-06-4.svg' | relative_url }}" alt="Hình 2.2 - Chứng minh Bổ đề 3">
  <figcaption>Hình 2.2</figcaption>
</figure>

Vì trong bốn điểm $A, B, C, D$ không có ba điểm nào là ba đỉnh của một tam giác nhận điểm còn lại là trực tâm nên các đường tròn $(XWV), (YUW), (ZVU), (XYZ)$ đôi một khác nhau.

Gọi $K$ là giao điểm thứ hai của các đường tròn $(XWV), (YUW)$. Chú ý rằng $YW \parallel AD \parallel ZV$; $XW \parallel BD \parallel ZU$; $XV \parallel CD \parallel YU$, ta có:

$$\begin{aligned}
(KV, KU) &\equiv (KV, KW) + (KW, KU) \\
&\equiv (XV, XW) + (YW, YU) \pmod{\pi} \\
&\equiv (CD, ZU) + (ZV, CD) \\
&\equiv (ZV, ZU) \pmod{\pi}.
\end{aligned}$$

Do đó $K$ thuộc $(ZUV)$. Tương tự $K$ thuộc $(XYZ)$. Vậy $(XWV), (YUW), (ZVU), (XYZ)$ cùng đi qua $K$.

**Bổ đề 4.** Cho tam giác $ABC$, $N$ là tâm đường tròn Euler. $N_b, N_c$ theo thứ tự là tâm đường tròn Euler của các tam giác $NAC, NAB$. Khi đó

$$(NN_b, NN_c) \equiv (AB, AC) \pmod{\pi}.$$

*Chứng minh.* Gọi $(N), (N_b), (N_c)$ theo thứ tự là đường tròn Euler của các tam giác $ABC, NAC, NAB$; $X, Y, Z$ theo thứ tự là trung điểm của $BC, CA, AB$ (h.2.3).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/528/figures/fig-06-5.svg' | relative_url }}" alt="Hình 2.3 - Chứng minh Bổ đề 4">
  <figcaption>Hình 2.3</figcaption>
</figure>

Dễ thấy $X, Y, Z$ thuộc $(N)$ và $Y, Z$ theo thứ tự thuộc $(N_b), (N_c)$.

Theo bổ đề 3, $(N), (N_b), (N_c)$ có chung điểm $K$. Vậy $NN_b \perp KY$; $NN_c \perp KZ$.

Từ đó, chú ý rằng $XY \parallel AB$; $XZ \parallel AC$, suy ra:

$$(NN_b, NN_c) \equiv (KY, KZ) \equiv (XY, XZ) \equiv (AB, AC) \pmod{\pi}.$$

**Trở lại giải bài toán trên.**

Gọi $n_a, n_b, n_c$ theo thứ tự là ảnh đối xứng của $m_a, m_b, m_c$ qua $BC, CA, AB$; $X, Y, Z$ theo thứ tự là điểm đối xứng của $N$ qua $BC, CA, AB$; $P_a, P_b, P_c$ theo thứ tự là tâm của các đường tròn $(NBC), (NCA), (NAB)$; $Q_a, Q_b, Q_c$ theo thứ tự là điểm đối xứng của $P_a, P_b, P_c$ qua $BC, CA, AB$; $S_a, S_b, S_c$ theo thứ tự là tâm của các đường tròn $(NA_bA_c), (NB_cB_a), (NC_aC_b)$; $K$ là giao điểm của $n_b, n_c$; $K'$ là giao điểm của $n_c, n_a$ (h.2.4).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/528/figures/fig-06-6.svg' | relative_url }}" alt="Hình 2.4 - Lời giải 2">
  <figcaption>Hình 2.4</figcaption>
</figure>

Theo bổ đề 2, $S_b, S_c$ theo thứ tự thuộc $NQ_b, NQ_c$. Từ đó, chú ý rằng $N_b, N_c$ theo thứ tự thuộc $NQ_b, NQ_c$, suy ra $S_b, S_c$ theo thứ tự thuộc $NN_b, NN_c$.

Vì $m_b, m_c$ theo thứ tự vuông góc với $B_cB_a, C_aC_b$ nên các cặp đường thẳng $(m_b, NS_b), (m_c, NS_c)$ theo thứ tự đẳng giác đối với các góc $(NB_c, NB_a), (NC_a, NC_b)$. Vậy các cặp đường thẳng $(m_b, NN_b), (m_c, NN_c)$ theo thứ tự đẳng giác đối với các góc $(NB_c, NB_a), (NC_a, NC_b)$.

Từ đó, chú ý rằng các cặp đường thẳng $(NB_c, NB_a), (NC_a, NC_b)$ theo thứ tự đẳng giác đối với các góc $(NC, NA), (NA, NB)$, suy ra các cặp đường thẳng $(m_b, NN_b), (m_c, NN_c)$ theo thứ tự đẳng giác đối với các góc $(NC, NA), (NA, NB)$.

Dễ thấy $B, C$ theo thứ tự là tâm của các đường tròn $(NZX), (NXY)$.

Vậy, chú ý rằng $n_b, n_c$ theo thứ tự là ảnh đối xứng của $m_b, m_c$ qua $CA, AB$ và $AC, AB$ theo thứ tự là trung trực của $NY, NZ$, theo bổ đề 4, ta có:

$$\begin{aligned}
(KY, KZ) &\equiv (n_b, n_c) \\
&\equiv (n_b, AC) + (AC, AB) + (AB, n_c) \pmod{\pi} \\
&\equiv (AC, m_b) + (AC, AB) + (m_c, AB) \\
&\equiv (AC, NC) + (NC, m_b) + (NN_c, NN_b) + (m_c, NB) + (NB, AB) \pmod{\pi} \\
&\equiv \frac{1}{2}(\overline{YC}, \overline{NC}) + (NN_b, NA) + (NN_c, NN_b) + (NA, NN_c) + \frac{1}{2}(\overline{NB}, \overline{ZB}) \pmod{\pi} \\
&\equiv \frac{1}{2}(\overline{YC}, \overline{NC}) + \frac{1}{2}(\overline{NB}, \overline{ZB}) \\
&\equiv (YX, NX) + (NX, ZX) \\
&\equiv (XY, XZ) \pmod{\pi}.
\end{aligned}$$

Do đó $K$ thuộc đường tròn $(XYZ)$. Tương tự $K'$ cũng thuộc đường tròn $(XYZ)$.

Vậy, chú ý rằng $Z, K, K'$ cùng thuộc $n_c$, $K, K'$ cùng thuộc đường tròn $(XYZ)$ và $K, K'$ cùng khác $Z$, suy ra $K$ trùng $K'$.

Tóm lại $n_a, n_b, n_c$ đồng quy tại $K$ (đpcm).

---

**Nhận xét.** Trong lời giải 1, bổ đề 1 là cái chốt quan trọng, bổ đề này chính là bài toán 90, trang 213, 214, 215, trong cuốn sách *Hình học phẳng định hướng*. Tuy nhiên không dễ gì có thể nghĩ ra bổ đề 1 trong khi thi.

Trong lời giải 2, bổ đề 2 là cái chốt quan trọng, bổ đề này chính là bài toán 7 trong cuộc thi *Tuymaada 2009* (Senior league first day). Việc nghĩ ra bổ đề 2 là khá tự nhiên. Phải chăng câu 3b, TST Việt Nam 2021 được bắt đầu từ bài toán này. Lời giải 1 ngắn hơn lời giải 2 nhưng có lẽ những thí sinh làm được câu 3b, TST Việt Nam 2021 sẽ làm theo hướng của lời giải 2.
