---
layout: thtt_article
title: "Lời giải mới cho một bài toán của Jack Garfunkel"
slug: "14-loi-giai-moi-cho-mot-bai-toan-cua-jack-garfunkel"
section: "Bạn đọc tìm tòi"
author: "Phạm Ngọc Huy (12T, trường PTNK, ĐHQG TP Hồ Chí Minh)"
issue: 274
month: "04"
year: 2000
magazine_pages: "23"
pages: "23"
lang: vi
permalink: /thtt/274/14-loi-giai-moi-cho-mot-bai-toan-cua-jack-garfunkel/
---

*Sau khi đăng bài «Lời giải một bài toán mở của Jack Garfunkel» (THTT số 8.1999), Tòa soạn nhận được nhiều thư trao đổi thêm về các bài toán được giới thiệu tiếp. Bạn Phạm Ngọc Huy đã có lời giải ngắn gọn và hay hơn lời giải bài toán $(*)$ của C.S. Gardner. TS Nguyễn Minh Hà đã thay bổ đề của bạn Huy bởi một bổ đề khác để lời giải tốt hơn. Trân trọng giới thiệu cùng bạn đọc.*

**Bài toán $(*)$.** *Cho tam giác $ABC$, $M$ là một điểm nằm trong tam giác. $MA, MB, MC$ theo thứ tự cắt $BC, CA, AB$ tại $A_1, B_1, C_1$. Gọi $A_2, B_2, C_2$ lần lượt là hình chiếu của $M$ trên $BC, CA, AB$. Chứng minh rằng:*
$$p(A_1B_1C_1) \ge p(A_2B_2C_2)$$
*trong đó kí hiệu $p$ chỉ chu vi tam giác.*

**Bổ đề.** *Cho góc $xOy$ và điểm $M$ nằm trong nó. $H, K$ lần lượt là hình chiếu của $M$ trên đường thẳng chứa $Ox, Oy$. Các điểm $N, P$ theo thứ tự thuộc các tia $Ox, Oy$. Chứng minh rằng:*
$$p(MNP) \ge 2HK.$$

**Chứng minh.**

*Trường hợp 1:* $\angle xOy < 90^\circ$ (h.1).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/274/figures/fig-14-garfunkel-h1.svg' | relative_url }}" alt="Hình 1: Góc xOy nhọn, các điểm đối xứng X, Y của M qua Ox, Oy">
  <figcaption>Hình 1</figcaption>
</figure>

Gọi $X, Y$ là các điểm đối xứng của $M$ qua $Ox, Oy$. Vì góc $xOy$ nhọn nên đoạn thẳng $XY$ cắt các tia $Ox, Oy$ lần lượt tại $N_0$ và $P_0$. Ta thấy:
$$2HK = XY \le XN + NP + PY = MN + NP + PM = p(MNP).$$
Vậy: $2HK \le p(MNP)$.

Đẳng thức xảy ra $\iff \begin{cases} N \equiv N_0 \\ P \equiv P_0 \end{cases} \iff O$ là tâm đường tròn bàng tiếp đối diện với đỉnh $M$ của tam giác $MNP$.

*Trường hợp 2:* $\angle xOy \ge 90^\circ$ (h.2).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/274/figures/fig-14-garfunkel-h2.svg' | relative_url }}" alt="Hình 2: Góc xOy lớn hơn hoặc bằng 90 độ">
  <figcaption>Hình 2</figcaption>
</figure>

Lập luận tương tự được:
$$2HK < p(MNP).$$
Đẳng thức không xảy ra.

---

Nhờ bổ đề trên, ta có thể giải bài toán $(*)$ như sau:

Qua $M$, kẻ các đường thẳng tương ứng song song với các cạnh của tam giác $A_1B_1C_1$. Chúng cắt các cạnh của tam giác $ABC$ tại $Q, R, S, T, U, V$ (h.3).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/274/figures/fig-14-garfunkel-h3.svg' | relative_url }}" alt="Hình 3: Các đường thẳng qua M song song với các cạnh tam giác A1B1C1">
  <figcaption>Hình 3</figcaption>
</figure>

Dễ thấy các tam giác $MTU, QMV, RSM$ đồng dạng với tam giác $A_1B_1C_1$ với các tỉ số đồng dạng lần lượt là $\dfrac{AM}{AA_1}, \dfrac{BM}{BB_1}, \dfrac{CM}{CC_1}$. Nhờ kết quả quen thuộc $\dfrac{AM}{AA_1} + \dfrac{BM}{BB_1} + \dfrac{CM}{CC_1} = 2$ (điều này suy từ $\dfrac{MA_1}{AA_1} + \dfrac{MB_1}{BB_1} + \dfrac{MC_1}{CC_1} = 1$) ta có:
$$p(MTU) + p(QMV) + p(RSM) = 2p(A_1B_1C_1). \qquad (1)$$

Theo bổ đề ta có:
$$p(MTU) \ge 2B_2C_2, \quad p(QMV) \ge 2C_2A_2, \quad p(RSM) \ge 2A_2B_2. \qquad (2)$$

Từ $(1), (2)$ suy ra:
$$p(A_1B_1C_1) \ge p(A_2B_2C_2).$$

Đẳng thức xảy ra $\iff \triangle ABC$ nhọn và $A, B, C$ là tâm đường tròn bàng tiếp đối diện với đỉnh $M$ của các tam giác $MTU, MVQ, MRS \iff \triangle ABC$ nhọn và $A, B, C$ là tâm đường tròn bàng tiếp đối diện với các đỉnh $A_1, B_1, C_1$ của $\triangle A_1B_1C_1 \iff \triangle ABC$ nhọn và $M$ là trực tâm của tam giác.
