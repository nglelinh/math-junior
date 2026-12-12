---
layout: thtt_article
title: "Hai kết quả đẹp về tỷ số kép"
slug: "08-hai-ket-qua-dep-ve-ty-so-kep"
section: "Bạn đọc tìm tòi"
author: "Nguyễn Minh Hà (Hà Nội)"
issue: 554
month: 8
year: 2023
magazine_pages: "41–42"
pages: "41–42"
lang: vi
permalink: /thtt/554/08-hai-ket-qua-dep-ve-ty-so-kep/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/554/photos/sec-ban-doc-tim-toi.webp' | relative_url }}" alt="Chuyên mục Bạn đọc tìm tòi">
</figure>

Đó là hai kết quả về tỉ số kép, chưa được chứng minh một cách chi tiết bằng các kiến thức sơ cấp nhưng lại thường xuyên được sử dụng trong việc giải các bài toán mà lời giải của nó sử dụng tỉ số kép.

## Định lí 1

Cho đường tròn $(O)$ và các điểm $A, B, C, D$ cố định trên $(O)$. Điểm $M$ thay đổi trên $(O)$. Khi đó $M(ABCD)$ không đổi.

### Chứng minh

Lấy $M'$ bất kì thuộc $(O)$. Gọi $X, Y, Z, T, X', Y', Z', T', H$ theo thứ tự là hình chiếu của $O$ trên $AM, BM, CM, DM, AM', BM', CM', DM', MM'$.

Đương nhiên $MA, MB, MC, MD, M'A, M'B, M'C, M'D, MM'$ theo thứ tự vuông góc với $OX, OY, OZ, OT, OX', OY', OZ', OT', OH$ $(1)$.

Từ $(1)$ suy ra:

$$
(OX, OX') \equiv (AM, AM') \equiv \dfrac{1}{2}(\overrightarrow{OM}, \overrightarrow{OM'}) \equiv (OM, OH) \pmod \pi.
$$

Tương tự, ta có:

$$
(OX, OX') \equiv (OY, OY') \equiv (OZ, OZ') \equiv (OT, OT') \equiv (OM, OH) \pmod \pi.
$$

Do đó, qua phép quay tâm $O$ biến đường thẳng $OM$ thành đường thẳng $OH$ (về phương diện hình học có hai phép quay như vậy), các đường thẳng $OX, OY, OZ, OT$ theo thứ tự biến thành các đường thẳng $OX', OY', OZ', OT'$ $(2)$.

Từ $(1)$ và $(2)$, chú ý rằng phép quay bảo toàn tỉ số kép, suy ra:

$$
M(ABCD) = O(XYZT) = O(X'Y'Z'T') = M'(ABCD).
$$

Điều đó có nghĩa là $M(ABCD)$ không đổi khi $M$ thay đổi trên $(O)$.

### Định nghĩa

Nhờ Định lí 1 mà ta có định nghĩa sau: Nếu bốn điểm $A, B, C, D$ cùng thuộc đường tròn $(O)$ thì tỉ số kép $M(ABCD)$ với $M$ thuộc $(O)$ được gọi là **tỉ số kép của bốn điểm** $A, B, C, D$ (chú ý đến thứ tự) và được kí hiệu là $(ABCD)$.

### Hệ quả 1

Cho đường tròn $(O)$ và các điểm $A, B, C, D, M$ thuộc $(O)$. $M'$ là điểm bất kỳ. Khi đó $M'$ thuộc $(O)$ khi và chỉ khi

$$
M'(ABCD) = M(ABCD).
$$

*(Phép chứng minh Hệ quả 1 xin dành cho bạn đọc.)*

## Định lí 2

Cho đường tròn $(O)$ và bốn điểm $A, B, C, D$ thuộc $(O)$. Điểm $E$ không thuộc $(O)$. $A', B', C', D'$ theo thứ tự là giao điểm thứ hai của $EA, EB, EC, ED$ và $(O)$. Khi đó:

$$
(ABCD) = (A'B'C'D').
$$

### Chứng minh

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/554/figures/fig-08-1.svg' | relative_url }}" alt="Hình vẽ chứng minh Định lí 2 về bảo toàn tỉ số kép qua phép chiếu xuyên tâm trên đường tròn">
  <figcaption>Hình vẽ minh họa chứng minh Định lí 2.</figcaption>
</figure>

Trong phép chứng minh này, kí hiệu $WW$ chỉ tiếp tuyến với $(O)$ tại điểm $W$ thuộc $(O)$.

Gọi:

$$
S = DD \cap AC; \quad S' = D'D' \cap A'C'; \quad T = AC \cap BD; \quad T' = A'C' \cap B'D'; \quad K = CD' \cap DA'; \quad L = CD' \cap BA'.
$$

- Áp dụng định lí Pascal cho sáu điểm $\begin{pmatrix} A & D & D' \\ D & C & A' \end{pmatrix}$, suy ra $S, E, K$ thẳng hàng.
- Áp dụng định lí Pascal cho sáu điểm $\begin{pmatrix} A' & D' & C \\ D' & C' & D \end{pmatrix}$, suy ra $S', E, K$ thẳng hàng.
  Vậy $S, E, S'$ thẳng hàng $(1)$.
- Áp dụng định lí Pascal cho sáu điểm $\begin{pmatrix} A & B & D' \\ D & C & A' \end{pmatrix}$, suy ra $T, E, L$ thẳng hàng.
- Áp dụng định lí Pascal cho sáu điểm $\begin{pmatrix} A' & B' & C \\ D' & C' & B \end{pmatrix}$, suy ra $T', E, L$ thẳng hàng.
  Vậy $T, E, T'$ thẳng hàng $(2)$.

Từ $(1)$ và $(2)$, sử dụng phép chiếu xuyên tâm $E$, ta thu được:

$$
(ABCD) = D(ABCD) = D(ATCS) = (ATCS) = (A'T'C'S') = D'(A'T'C'S') = D'(A'B'C'D') = (A'B'C'D').
$$

### Hệ quả 2

Nếu qua phép nghịch đảo $N_O^k$ (cực $O$, phương tích $k$) các điểm $A, B, C, D$ (cùng thuộc một đường thẳng hoặc cùng thuộc một đường tròn) theo thứ tự biến thành các điểm $A', B', C', D'$ thì

$$
(ABCD) = (A'B'C'D').
$$

*Chú ý:*
- Các điểm $A', B', C', D'$ cùng thuộc một đường thẳng hoặc cùng thuộc một đường tròn.
- $A, B, C, D$ có thể trùng $O$ hay trùng $\infty$ (điểm vô cùng thuộc mặt phẳng phức mở rộng; xem *Bài tập nâng cao và một số chuyên đề toán 10, Hình học*, tr. 163–171). Phép chứng minh Hệ quả 2 xin dành cho bạn đọc.
