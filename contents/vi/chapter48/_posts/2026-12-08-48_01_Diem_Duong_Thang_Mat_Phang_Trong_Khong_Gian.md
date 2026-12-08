---
layout: post
title: "Điểm, đường thẳng và mặt phẳng trong không gian"
chapter: '48'
order: 1
lang: vi
categories:
- chapter48
lesson_type: required
excerpt: "Các tính chất thừa nhận của hình học không gian, cách xác định một mặt phẳng, hình chóp, tứ diện và phương pháp tìm giao tuyến, giao điểm."
---

Bước ra khỏi trang giấy phẳng hai chiều, hai đường thẳng không song song chưa chắc đã cắt nhau — chúng có thể **chéo nhau** như hai cây cầu vượt khác độ cao! Để vẽ và suy luận chính xác trong không gian ba chiều, ta cần nắm năm tính chất nền tảng và hai bài toán kinh điển: tìm **giao tuyến** hai mặt phẳng và **giao điểm** đường thẳng với mặt phẳng.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- nắm vững $3$ cách xác định một mặt phẳng (qua $3$ điểm không thẳng hàng, qua $1$ điểm và $1$ đường thẳng, qua $2$ đường thẳng cắt nhau);
- nhận biết hình chóp và tứ diện;
- tìm **giao tuyến của hai mặt phẳng** (tìm $2$ điểm chung) và **giao điểm của đường thẳng với mặt phẳng**.

</div>

## Xác định mặt phẳng và giao tuyến

<div class="textbook-statement" markdown="1">
**Tính chất 1 (Cách xác định một mặt phẳng).** Một mặt phẳng được xác định duy nhất nếu biết:
1. Ba điểm không thẳng hàng;
2. Một đường thẳng và một điểm không thuộc đường thẳng đó;
3. Hai đường thẳng cắt nhau.
</div>

**Phương pháp tìm giao tuyến của hai mặt phẳng $(P)$ và $(Q)$:** Tìm **hai điểm chung phân biệt** $M, N$ của $(P)$ và $(Q)$; khi đó đường thẳng $MN$ chính là giao tuyến cần tìm.

**Phương pháp tìm giao điểm của đường thẳng $d$ và mặt phẳng $(P)$:** Chọn một mặt phẳng phụ $(Q)$ chứa $d$, tìm giao tuyến $\Delta = (P) \cap (Q)$; khi đó giao điểm $I = d \cap \Delta$ (nếu $d$ và $\Delta$ cắt nhau) chính là $d \cap (P)$!

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Cho hình chóp $S.ABCD$ có đáy $ABCD$ là tứ giác với hai cạnh đối $AB$ và $CD$ không song song. Tìm giao tuyến của $(SAB)$ và $(SCD)$.

- Điểm chung thứ nhất là đỉnh **$S$**.
- Trong mặt phẳng đáy $(ABCD)$, $AB$ và $CD$ không song song nên cắt nhau tại điểm $E$.
- Vì $E \in AB \subset (SAB)$ và $E \in CD \subset (SCD)$ nên $E$ là điểm chung thứ hai.
- Vậy giao tuyến của $(SAB)$ và $(SCD)$ là đường thẳng **$SE$**.
</div>

## Minh hoạ: Hình chóp $S.ABCD$ xoay 3D và thiết diện

Hãy quan sát hình chóp tứ giác xoay mượt trong không gian 3D và bật/tắt mặt phẳng cắt màu vàng để hình dung giao tuyến với bốn mặt bên:

{% include interactive-frame.html path="interactives/chapter48/space-geometry-3d.html" title="Minh hoạ: Hình chóp 3D xoay và thiết diện" description="Xoay hình chóp tứ giác S.ABCD trong không gian 3D và xem thiết diện cắt bởi mặt phẳng." height="320px" %}

## Bài tập

**Bài tập 1 (Nhận biết).** Cho $4$ điểm $A, B, C, D$ không cùng nằm trên một mặt phẳng (tạo thành tứ diện $ABCD$). Có thể xác định được bao nhiêu mặt phẳng từ $4$ điểm này?

<details>
<summary>Đáp án</summary>

Cứ $3$ điểm không thẳng hàng xác định $1$ mặt phẳng: $C_4^3 = 4$ mặt phẳng (chính là $4$ mặt của tứ diện).

</details>

**Bài tập 2 (Thông hiểu).** Cho hình chóp $S.ABCD$ có đáy $ABCD$ là hình thang ($AB \parallel CD$). Giao tuyến của hai mặt phẳng $(SAC)$ và $(SBD)$ là đường thẳng nào?

<details>
<summary>Đáp án</summary>

Điểm chung thứ nhất là $S$. Trong mặt phẳng đáy $(ABCD)$, gọi $O = AC \cap BD$. Khi đó $O$ là điểm chung thứ hai. Vậy giao tuyến là đường thẳng **$SO$**.

</details>

**Bài tập 3 (Vận dụng).** Cho tứ diện $ABCD$. Gọi $M$ là trung điểm của $AB$ và $N$ thuộc cạnh $AC$ sao cho $AN = \dfrac{1}{3}AC$. Tìm giao điểm của đường thẳng $MN$ với mặt phẳng $(BCD)$.

<details>
<summary>Đáp án</summary>

Chọn mặt phẳng phụ $(ABC)$ chứa $MN$. Giao tuyến của $(ABC)$ và $(BCD)$ là đường thẳng $BC$.
Trong $(ABC)$, vì $\dfrac{AM}{AB} = \dfrac{1}{2} \neq \dfrac{1}{3} = \dfrac{AN}{AC}$ nên $MN$ không song song $BC$, do đó $MN$ cắt $BC$ tại một điểm $E$. Điểm $E$ chính là giao điểm $MN \cap (BCD)$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- **Giao tuyến $(P) \cap (Q)$:** tìm $2$ điểm chung phân biệt (chú ý hai đường cùng nằm trong $1$ mặt phẳng đáy mới được cho cắt nhau!).
- **Giao điểm $d \cap (P)$:** nhốt $d$ vào mặt phẳng phụ $(Q)$, tìm $\Delta = (P) \cap (Q)$ rồi cho $d$ cắt $\Delta$.
</div>
