---
layout: post
title: "Xác suất của biến cố trong mô hình đồng khả năng"
chapter: '33'
order: 4
lang: vi
categories:
- chapter33
lesson_type: required
excerpt: "Tính xác suất của biến cố P(A) = n(A) / n(Omega) cho phép thử một hoặc hai giai đoạn (tung 2 đồng xu, gieo 2 xúc xắc, rút 2 thẻ)."
---

Khi đã có không gian mẫu $\Omega$ gồm $n(\Omega)$ kết quả **đồng khả năng**, việc tính xác suất cho mọi biến cố $A$ chỉ còn là hai bước gọn nhẹ: đếm số phần tử $n(A)$ của biến cố $A$, rồi lập tỉ số $\dfrac{n(A)}{n(\Omega)}$.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- áp dụng công thức $P(A) = \dfrac{n(A)}{n(\Omega)}$ cho các phép thử $1$ bước và $2$ bước;
- dùng bảng $2$ chiều hoặc liệt kê có thứ tự để không bỏ sót kết quả khi gieo $2$ xúc xắc, rút $2$ thẻ;
- chuẩn bị nền tảng cho phần xác suất cổ điển ở lớp 10 và khoá Xác suất Thống kê.

</div>

## Công thức xác suất

<div class="textbook-theorem" markdown="1">
**Định nghĩa 1 (Xác suất của biến cố).** Giả sử một phép thử có không gian mẫu $\Omega$ gồm hữu hạn các kết quả **đồng khả năng**. Khi đó, xác suất của biến cố $A$ là:

$$P(A) = \dfrac{n(A)}{n(\Omega)}.$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Gieo đồng thời $2$ con xúc xắc cân đối. Tính xác suất để tổng số chấm trên hai mặt bằng $8$.

- Số phần tử không gian mẫu: $n(\Omega) = 6 \cdot 6 = 36$.
- Các cặp $(i; j)$ có $i + j = 8$: $(2; 6), (3; 5), (4; 4), (5; 3), (6; 2) \implies n(A) = 5$.
- Xác suất: $P(A) = \dfrac{5}{36}$.
</div>

## Bài tập

**Bài tập 1 (Nhận biết).** Tung hai đồng xu cân đối một lần. Tính xác suất để xuất hiện $1$ mặt Sấp và $1$ mặt Ngửa.

<details>
<summary>Đáp án</summary>

$\Omega = \{\text{SS, SN, NS, NN}\}$ ($n(\Omega) = 4$). Kết quả thuận lợi: $\{\text{SN, NS}\}$ ($n(A) = 2$).
$P(A) = \dfrac{2}{4} = \dfrac{1}{2} = 0{,}5$.

</details>

**Bài tập 2 (Thông hiểu).** Một hộp có $4$ tấm thẻ đánh số $1, 2, 3, 4$. Lấy ngẫu nhiên lần lượt $2$ thẻ (không hoàn lại) ghép thành một số có $2$ chữ số (thẻ đầu hàng chục, thẻ sau hàng đơn vị). Tính xác suất để số tạo thành chia hết cho $3$.

<details>
<summary>Đáp án</summary>

Số các số tạo thành: $4 \cdot 3 = 12$ số (`12, 13, 14, 21, 23, 24, 31, 32, 34, 41, 42, 43`).
Các số chia hết cho $3$ (tổng chữ số chia hết cho $3$): `12, 21, 24, 42` ($4$ số).
Xác suất: $P = \dfrac{4}{12} = \dfrac{1}{3}$.

</details>

**Bài tập 3 (Vận dụng).** Chọn ngẫu nhiên một cặp số $(x; y)$ trong đó $x \in \{1; 2; 3\}$ và $y \in \{2; 4; 6\}$. Tính xác suất để $x + y$ là số lẻ.

<details>
<summary>Đáp án</summary>

Tổng số cặp: $n(\Omega) = 3 \cdot 3 = 9$.
Vì $y$ luôn chẵn ($2, 4, 6$), để $x + y$ lẻ thì $x$ phải lẻ $\implies x \in \{1; 3\}$.
Số cặp thuận lợi: $2 \cdot 3 = 6$ cặp. Xác suất: $P = \dfrac{6}{9} = \dfrac{2}{3}$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Luôn đảm bảo các phần tử trong $\Omega$ là **đồng khả năng** trước khi chia $\dfrac{n(A)}{n(\Omega)}$.
</div>
