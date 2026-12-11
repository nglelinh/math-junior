---
layout: thtt_article
title: "Các số Ramsey"
slug: "07-cac-so-ramsey"
section: "Tìm hiểu sâu thêm toán học phổ thông"
author: "Hoàng Chúng (TP Hồ Chí Minh)"
issue: 230
month: "08"
year: 1996
magazine_pages: "13–14"
pages: "13–14"
lang: vi
permalink: /thtt/230/07-cac-so-ramsey/
---

Ta bắt đầu từ hai bài toán tổ hợp phát biểu rất gần gũi để dẫn tới khái niệm *số Ramsey* trong lí thuyết đồ thị.

## Bài toán 1

Hai vợ chồng mời bạn dự tiệc. Trong số khách mời:

- **(a)** Ông chồng muốn có ít nhất $3$ người từng đôi một quen nhau;
- **(b)** Bà vợ muốn có ít nhất $3$ người từng đôi một không quen nhau.

Hỏi họ cần mời ít nhất bao nhiêu bạn để chắc chắn mong muốn (a) hoặc mong muốn (b) được thỏa mãn?

### Lời giải

Biểu diễn các vị khách $A, B, C, D, E, \dots$ thành các điểm quanh một bàn tròn (Hình 1). Hai người quen nhau được nối bằng đoạn **nét liền**, không quen nhau nối bằng đoạn **nét đứt**. Chẳng hạn ở Hình 1, $A$ quen $B, C, E$ và không quen $D, F$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/230/figures/fig-13-ramsey-h1.svg' | relative_url }}" alt="Mô hình đồ thị bàn tròn 6 người A, B, C, D, E, F">
  <figcaption>Hình 1 — Mô hình hóa quan hệ quen / không quen</figcaption>
</figure>

Ta chứng minh số khách ít nhất cần mời là **$6$**, nghĩa là:

**(i) Với $5$ người thì có thể cả (a) lẫn (b) đều không xảy ra.**
Thật vậy, xét đồ thị $5$ đỉnh $A, B, C, D, E$ như Hình 2: các cạnh ngũ giác nối nét liền, các đường chéo nối nét đứt (mỗi người quen đúng $2$ người và không quen đúng $2$ người). Rõ ràng không tồn tại tam giác nét liền nào (không có $3$ người đôi một quen nhau) và cũng không tồn tại tam giác nét đứt nào (không có $3$ người đôi một không quen nhau).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/230/figures/fig-14-ramsey-h2.svg' | relative_url }}" alt="Ngũ giác ABCDE với 5 cạnh nét liền và 5 đường chéo nét đứt">
  <figcaption>Hình 2 — Trường hợp 5 người không thỏa (a) lẫn (b)</figcaption>
</figure>

**(ii) Với $6$ người $A, B, C, D, E, F$ thì luôn thỏa (a) hoặc (b).**
Xét người $A$ và $5$ người còn lại. Theo nguyên lí Dirichlet, $A$ hoặc quen ít nhất $3$ người, hoặc không quen ít nhất $3$ người.

- Giả sử $A$ quen ít nhất $3$ người, chẳng hạn $B, D, E$. Nếu trong $3$ người này có hai người quen nhau (ví dụ $B, E$ quen nhau, Hình 3a) thì $\{A, B, E\}$ đôi một quen nhau: thỏa (a). Ngược lại, nếu không có cặp nào trong $\{B, D, E\}$ quen nhau (Hình 3b) thì chính $\{B, D, E\}$ đôi một không quen nhau: thỏa (b).
- Trường hợp $A$ không quen ít nhất $3$ người được lập luận hoàn toàn đối xứng (đổi vai trò nét liền và nét đứt).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/230/figures/fig-15-ramsey-h3.svg' | relative_url }}" alt="Hình 3a và Hình 3b chứng minh r(3,3) = 6">
  <figcaption>Hình 3a và Hình 3b — Chứng minh với 6 người luôn thỏa (a) hoặc (b)</figcaption>
</figure>

Vậy đáp số Bài toán 1 là $r = 6$.

## Bài toán 2

Giữ nguyên giả thiết Bài toán 1, chỉ thay điều kiện (b) bởi:

- **(b')** Bà vợ muốn có ít nhất $4$ người từng đôi một không quen nhau.

Hỏi họ phải mời ít nhất bao nhiêu bạn để (a) hoặc (b') chắc chắn được thỏa mãn?

### Lời giải

Ta chứng minh số nhỏ nhất cần tìm là **$9$**.

**(i) Với $8$ người thì có thể cả (a) lẫn (b') đều không xảy ra.**
Xét $8$ đỉnh của bát giác đều (Hình 4), trong đó $8$ cạnh ngoài và $4$ đường chéo chính (nối hai đỉnh đối diện) là nét liền, còn lại là nét đứt. Kiểm tra trực tiếp thấy đồ thị nét liền không có tam giác (không có $3$ người đôi một quen nhau) và đồ thị nét đứt không có tứ giác đầy đủ $K_4$ (không có $4$ người đôi một không quen nhau).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/230/figures/fig-16-ramsey-h4.svg' | relative_url }}" alt="Đồ thị 8 đỉnh chứng minh r(3,4) lớn hơn 8">
  <figcaption>Hình 4 — Cấu hình 8 người không thỏa (a) lẫn (b')</figcaption>
</figure>

**(ii) Với $9$ người thì luôn thỏa (a) hoặc (b').**
Xét hai khả năng:

- **Khả năng 1:** Có một người $A$ quen ít nhất $4$ người khác (chẳng hạn $B, C, D, E$, Hình 5). Nếu trong $4$ người này có hai người quen nhau thì cùng với $A$ tạo thành $3$ người đôi một quen nhau: thỏa (a). Nếu không có hai người nào quen nhau thì chính $4$ người $B, C, D, E$ đôi một không quen nhau: thỏa (b').
- **Khả năng 2:** Mỗi người trong $9$ người đều quen không quá $3$ người khác. Khi đó không thể xảy ra trường hợp cả $9$ người đều quen đúng $3$ người (vì tổng số cạnh nét liền sẽ là $\dfrac{3 \cdot 9}{2} = 13{,}5$, vô lí). Do đó phải tồn tại một người $A$ chỉ quen tối đa $2$ người (ví dụ $B$ và $C$), tức là $A$ không quen ít nhất $6$ người khác ($D, E, F, G, H, I$, Hình 6). Theo Bài toán 1, trong $6$ người này hoặc có $3$ người đôi một quen nhau (thỏa (a)), hoặc có $3$ người đôi một không quen nhau — khi đó $3$ người này ghép cùng $A$ tạo thành $4$ người đôi một không quen nhau (thỏa (b')).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/230/figures/fig-17-ramsey-h5h6.svg' | relative_url }}" alt="Hình 5 và Hình 6 chứng minh r(3,4) = 9">
  <figcaption>Hình 5 và Hình 6 — Hai khả năng khi có 9 người</figcaption>
</figure>

Vậy đáp số Bài toán 2 là $r = 9$.

## Bài toán tổng quát và các số Ramsey

Hai bài toán trên thuộc lớp bài toán do nhà toán học Anh **Frank Ramsey** khởi xướng năm 1930, phát triển thành một chuyên ngành lớn của lí thuyết đồ thị (Graph Theory).

> **Bài toán tổng quát:** Tìm số người ít nhất để trong họ luôn tồn tại $m$ người từng đôi một quen nhau, hoặc $n$ người từng đôi một không quen nhau.

Số nhỏ nhất đó gọi là **số Ramsey $r(m, n)$**. Hai bài toán trên đã chứng minh $r(3, 3) = 6$ và $r(3, 4) = 9$. Với các giá trị $m, n$ lớn hơn, việc xác định chính xác $r(m, n)$ cực kì khó khăn. Tính đến thời điểm bài báo (1996), người ta mới biết rất ít giá trị chính xác:

$$\begin{aligned}
r(3, 3) &= 6, & r(3, 4) &= 9, & r(3, 5) &= 14, & r(3, 6) &= 18, \\
r(3, 7) &= 23, & r(3, 8) &= 28, & r(3, 9) &= 36, & r(4, 4) &= 18.
\end{aligned}$$

Trong đó giá trị $r(3, 8) = 28$ được McKay và Min tìm ra năm 1992. Đối với trường hợp tổng quát, ta có cận trên nổi tiếng theo **Định lí Erdős – Szekeres**:

> Với mọi số nguyên $m \ge 2$ và $n \ge 2$, ta luôn có:
> $$r(m, n) \le r(m-1, n) + r(m, n-1).$$

Chẳng hạn, từ định lí này ta ước lượng được:

$$r(4, 5) \le r(3, 5) + r(4, 4) = 14 + 18 = 32,$$

$$r(4, 6) \le r(3, 6) + r(4, 5) \le 18 + 32 = 50.$$
