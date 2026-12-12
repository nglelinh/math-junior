---
layout: thtt_article
title: "Ứng dụng góc định hướng vào việc giải một số bài toán hình học (Tiếp theo kì trước)"
slug: "08-ung-dung-goc-dinh-huong-vao-viec-giai-mot-so-bai-toan-hinh-hoc-tiep"
section: "Tìm hiểu sâu thêm toán học sơ cấp"
author: "Nguyễn Minh Hà (GV ĐHSP Hà Nội)"
issue: 344
month: "02"
year: 2006
magazine_pages: "11–13"
pages: "11–13"
lang: vi
permalink: /thtt/344/08-ung-dung-goc-dinh-huong-vao-viec-giai-mot-so-bai-toan-hinh-hoc-tiep/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/344/photos/banner-tim-hieu-sau.webp' | relative_url }}" alt="Chuyên mục Tìm hiểu sâu thêm toán học sơ cấp">
</figure>

*(Tiếp theo kì trước)*

### Bài toán 6

*Cho tam giác $ABC$ nội tiếp đường tròn $(O, R)$ và trực tâm $H$. Gọi $A_1, B_1, C_1$ là điểm đối xứng của $A, B, C$ qua $BC, CA, AB$ theo thứ tự. Chứng minh rằng: $A_1, B_1, C_1$ thẳng hàng khi và chỉ khi $OH = 2R$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/344/figures/goc-dinh-huong-hinh-6.svg' | relative_url }}" alt="Hình 6 — Bài toán 6 về đối xứng trực tâm và đường thẳng Simson">
  <figcaption>Hình 6</figcaption>
</figure>

**Lời giải** *(h. 6).* Qua $A_1, B_1, C_1$ theo thứ tự dựng các đường thẳng song song với $BC, CA, AB$. Các đường thẳng này đôi một cắt nhau tại $A_2, B_2, C_2$. Gọi $A_0, B_0, C_0$ là trung điểm của $B_2C_2, C_2A_2, A_2B_2$. Dễ thấy $A, B, C$ theo thứ tự là trung điểm của $B_0C_0, C_0A_0, A_0B_0$ và các tam giác $ABC, A_2B_2C_2, A_0B_0C_0$ có cùng trọng tâm $G$. Ta có:

$$\triangle ABC \xrightarrow{V_G^{-2}} \triangle A_0B_0C_0 \xrightarrow{V_G^{-2}} \triangle A_2B_2C_2 \qquad (1).$$

Giả sử $(O_2, R_2)$ là đường tròn ngoại tiếp tam giác $A_2B_2C_2$. Từ (1) dễ thấy $R_2 = 4R$. Cũng từ (1), kết hợp đường thẳng Euler, ta có $GO_2 = 4GO \Rightarrow O_2H = 2OH$ (vì $OH = 3OG$).

Theo Bài toán 4 (kì trước): $A_1, B_1, C_1$ thẳng hàng $\iff$ các hình chiếu của $H$ trên $B_2C_2, C_2A_2, A_2B_2$ thẳng hàng $\iff H$ thuộc đường tròn $(O_2, R_2)$ $\iff O_2H = R_2 \iff 2OH = 4R \iff OH = 2R$ (đpcm).

### Bài toán 7

*Cho hình bình hành $ABCD$. Hai đường chéo $AC$ và $BD$ cắt nhau tại $E$. Xét hai điểm $M, N$ đối xứng với nhau qua $E$ và $M$ không nằm trên các đường thẳng $AB, CD$ còn $N$ không nằm trên các đường thẳng $AD, BC$. Chứng minh rằng các đường tròn ngoại tiếp bốn tam giác $ABM, CDM, ADN, CBN$ cùng đi qua một điểm.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/344/figures/goc-dinh-huong-hinh-7.svg' | relative_url }}" alt="Hình 7 — Bốn đường tròn đồng quy trong hình bình hành ABCD">
  <figcaption>Hình 7</figcaption>
</figure>

**Lời giải** *(h. 7).* Nếu hai đường tròn $(ABM)$ và $(CDM)$ cắt nhau thì gọi điểm chung khác $M$ của chúng là $K$. Nếu chúng tiếp xúc tại $M$ thì đặt $K \equiv M$ (đường thẳng $MK$ là tiếp tuyến chung). Với quy ước đó, ta có:

$$(KA, KD) \equiv (KA, KM) + (KM, KD) \equiv (BA, BM) + (CM, CD) \equiv (CD, DN) + (AN, CD) \pmod{\pi}$$

(vì $AB \parallel CD, BM \parallel DN, CM \parallel AN$). Suy ra $(KA, KD) \equiv (NA, ND) \pmod{\pi}$ nên $K$ thuộc đường tròn $(ADN)$ (1). Tương tự $K$ thuộc đường tròn $(CBN)$ (2). Từ (1) và (2) suy ra đpcm.

### Bài toán 8

*Cho tứ giác $ABCD$. Chứng minh rằng các đường tròn Euler của bốn tam giác $BCD, CDA, DAB, ABC$ cùng đi qua một điểm.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/344/figures/goc-dinh-huong-hinh-8.svg' | relative_url }}" alt="Hình 8 — Tứ giác ABCD và 6 trung điểm X, Y, Z, T, U, V">
  <figcaption>Hình 8</figcaption>
</figure>

**Lời giải** *(h. 8).* Gọi $X, Y, Z, T, U, V$ lần lượt là trung điểm của $AB, CD, AC, DB, AD, BC$. Khi đó $XY, ZT, UV$ đồng quy tại trung điểm chung $O$ của mỗi đoạn. Áp dụng Bài toán 7 cho hình bình hành $XUYV$ và hai điểm $Z, T$ đối xứng qua $O$, ta thấy các đường tròn $(YTV), (UZV), (XTU), (VZX)$ cùng đi qua một điểm (1).

Mặt khác, bốn đường tròn đó chính là đường tròn Euler của các tam giác $BCD, CDA, DAB, ABC$ (2). Từ (1) và (2) suy ra đpcm.

*Nhận xét.* Có thể thay giả thiết "tứ giác $ABCD$" bằng "bốn điểm $A, B, C, D$ không có ba điểm nào thẳng hàng".

### Bài toán 9

*Cho tam giác $ABC$ và điểm $M$ không thuộc các đường thẳng $BC, CA, AB$. Gọi $(\omega_A), (\omega_B), (\omega_C)$ theo thứ tự là ảnh của các đường tròn $(MBC), (MCA), (MAB)$ qua các phép đối xứng trục $BC, CA, AB$. Chứng minh rằng các đường tròn $(\omega_A), (\omega_B), (\omega_C)$ cùng đi qua một điểm và trung điểm của đoạn thẳng nối điểm đó với $M$ thuộc đường tròn Euler của tam giác $ABC$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/344/figures/goc-dinh-huong-hinh-9.svg' | relative_url }}" alt="Hình 9 — Hình chiếu H, K, L và trung điểm E, F, G trong Bài toán 9">
  <figcaption>Hình 9</figcaption>
</figure>

**Lời giải** *(h. 9).* Gọi $H, K, L$ là hình chiếu của $M$ trên $BC, CA, AB$ và $E, F, G$ là trung điểm của $MA, MB, MC$. Qua phép vị tự tâm $M$, tỉ số $1/2$:

$$V_M^{1/2}: (\omega_A) \to (HGF); \quad (\omega_B) \to (KEG); \quad (\omega_C) \to (LFE) \qquad (1).$$

Vì $(HGF), (KEG), (LFE)$ chính là đường tròn Euler của các tam giác $MBC, MCA, MAB$ nên theo nhận xét cuối Bài toán 8 (cho bộ bốn điểm $A, B, C, M$), chúng cùng đi qua một điểm $P$ thuộc đường tròn Euler của tam giác $ABC$. Đặt $Q = V_M^2(P)$ (2). Từ (1) và (2) suy ra $(\omega_A), (\omega_B), (\omega_C)$ cùng đi qua $Q$ và trung điểm của $MQ$ là $P$ thuộc đường tròn Euler của $\triangle ABC$.

### Bài tập tự luyện

**Bài tập 1.** Cho tam giác $ABC$ và các điểm $A_1, B_1, C_1$ thỏa mãn $A_1B = A_1C; B_1C = B_1A; C_1A = C_1B$ và $(\overrightarrow{A_1C}, \overrightarrow{A_1B}) + (\overrightarrow{B_1A}, \overrightarrow{B_1C}) + (\overrightarrow{C_1B}, \overrightarrow{C_1A}) \equiv 0 \pmod{2\pi}$. Chứng minh rằng:
$$(A_1B_1, A_1C_1) \equiv \frac{1}{2}(\overrightarrow{A_1C}, \overrightarrow{A_1B}) \pmod{\pi}; \quad (B_1C_1, B_1A_1) \equiv \frac{1}{2}(\overrightarrow{B_1A}, \overrightarrow{B_1C}) \pmod{\pi}; \quad (C_1A_1, C_1B_1) \equiv \frac{1}{2}(\overrightarrow{C_1B}, \overrightarrow{C_1A}) \pmod{\pi}.$$

**Bài tập 2.** Cho tứ giác $ABCD$. Về phía ngoài dựng các tam giác đồng dạng $ADE, BCF$. Các điểm $M, N, P$ lần lượt thuộc các đoạn $AB, DC, EF$ sao cho $\dfrac{MA}{MB} = \dfrac{ND}{NC} = \dfrac{PE}{PF} = \dfrac{AD}{BC}$. Chứng minh rằng $M, N, P$ thẳng hàng.

**Bài tập 3.** Cho tam giác $ABC$ nội tiếp đường tròn tâm $O$. Đường thẳng $\Delta$ đi qua $O$. Gọi $A_1, B_1, C_1$ là hình chiếu của $A, B, C$ trên $\Delta$. Các đường thẳng $\Delta_A, \Delta_B, \Delta_C$ đi qua $A_1, B_1, C_1$ và vuông góc với $BC, CA, AB$. Chứng minh rằng $\Delta_A, \Delta_B, \Delta_C$ đồng quy tại một điểm thuộc đường tròn Euler của tam giác $ABC$.

**Bài tập 4.** Cho tam giác $ABC$ nội tiếp đường tròn $(O)$. Phân giác trong các góc $\widehat{BAC}, \widehat{CBA}, \widehat{ACB}$ cắt $(O)$ tại $A_1, B_1, C_1$. $M$ là một điểm thuộc $(O)$. Giả sử $\Delta, \Delta_1$ là đường thẳng Simson của các tam giác $ABC, A_1B_1C_1$ ứng với $M$. Chứng minh rằng $\Delta \perp \Delta_1$.

**Bài tập 5.** Cho tam giác $ABC$. Các điểm $M, N, P$ (khác $A, B, C$) lần lượt thuộc các đường thẳng $BC, CA, AB$. Chứng minh rằng các đường tròn $(ANP), (BPM), (CMN)$ cùng đi qua một điểm.

**Bài tập 6.** Cho tam giác $ABC$ và điểm $P$ không thuộc các đường thẳng $BC, CA, AB$. Các đường thẳng $AP, BP, CP$ cắt $BC, CA, AB$ tại $A', B', C'$. Chứng minh rằng tâm các đường tròn ngoại tiếp các tam giác $APB', APC', BPC', BPA', CPA', CPB'$ cùng thuộc một đường tròn khi và chỉ khi $P$ là trọng tâm hoặc trực tâm của tam giác $ABC$.
