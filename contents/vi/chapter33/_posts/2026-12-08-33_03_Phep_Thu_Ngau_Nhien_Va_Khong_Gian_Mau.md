---
layout: post
title: "Phép thử ngẫu nhiên và không gian mẫu"
chapter: '33'
order: 3
lang: vi
categories:
- chapter33
lesson_type: required
excerpt: "Mô tả phép thử ngẫu nhiên, không gian mẫu Omega (bằng liệt kê, bảng hoặc sơ đồ cây) và biến cố là tập con của không gian mẫu."
---

Khi tung **hai** đồng xu cùng lúc, có người nghĩ chỉ có $3$ kết quả ("cả hai Sấp", "cả hai Ngửa", "một Sấp một Ngửa") rồi kết luận mỗi trường hợp có xác suất $\dfrac{1}{3}$ — sai lầm! Vì "một Sấp một Ngửa" xảy ra theo $2$ cách khác nhau (`SN` và `NS`). Viết đúng **không gian mẫu $\Omega$** sẽ giúp ta không bao giờ mắc bẫy đếm thiếu như vậy.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- nhận biết **phép thử ngẫu nhiên** và viết đúng **không gian mẫu $\Omega$** bằng liệt kê, bảng $2$ chiều hoặc sơ đồ cây;
- đếm chính xác số phần tử $n(\Omega)$ của không gian mẫu;
- mô tả mỗi biến cố dưới dạng tập con của $\Omega$.

</div>

## Không gian mẫu $\Omega$

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Không gian mẫu).** Tập hợp tất cả các kết quả có thể xảy ra của một phép thử ngẫu nhiên được gọi là **không gian mẫu** của phép thử đó, kí hiệu là $\Omega$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Tung hai đồng xu cân đối (đồng xu 1 và đồng xu 2). Viết không gian mẫu $\Omega$ và tập hợp các kết quả thuận lợi cho biến cố $A$: *"Có ít nhất một mặt Ngửa"*.

- Không gian mẫu gồm $4$ cặp kết quả đồng khả năng:
  $$\Omega = \{\text{SS}, \text{SN}, \text{NS}, \text{NN}\} \implies n(\Omega) = 4.$$
- Biến cố $A$: $A = \{\text{SN}, \text{NS}, \text{NN}\}$ (có $3$ kết quả thuận lợi).
</div>

## Bài tập

**Bài tập 1 (Nhận biết).** Gieo một con xúc xắc cân đối một lần. Viết không gian mẫu $\Omega$ và tập kết quả của biến cố *"Số chấm chia hết cho $2$"*.

<details>
<summary>Đáp án</summary>

$\Omega = \{1; 2; 3; 4; 5; 6\}$ ($n(\Omega) = 6$). Biến cố $E = \{2; 4; 6\}$.

</details>

**Bài tập 2 (Thông hiểu).** Hộp thứ nhất đựng $2$ thẻ ghi số $1, 2$; hộp thứ hai đựng $3$ thẻ ghi số $3, 4, 5$. Rút ngẫu nhiên mỗi hộp $1$ thẻ. Viết không gian mẫu $\Omega$ và tính số phần tử $n(\Omega)$.

<details>
<summary>Đáp án</summary>

$\Omega = \{(1;3), (1;4), (1;5), (2;3), (2;4), (2;5)\}$. Tổng cộng $n(\Omega) = 2 \cdot 3 = 6$ phần tử.

</details>

**Bài tập 3 (Vận dụng).** Gieo đồng thời $2$ con xúc xắc cân đối. Không gian mẫu $\Omega$ có bao nhiêu phần tử? Có bao nhiêu kết quả mà tổng số chấm trên hai mặt bằng $7$?

<details>
<summary>Đáp án</summary>

Mỗi con xúc xắc có $6$ mặt, nên bảng kết quả $(i; j)$ có $n(\Omega) = 6 \cdot 6 = 36$ phần tử.
Các cặp có tổng bằng $7$: $(1;6), (2;5), (3;4), (4;3), (5;2), (6;1)$ $\to$ có **$6$ kết quả**.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- $\Omega$ là tập hợp mọi kết quả có thể (nhớ phân biệt thứ tự khi tung/rút hai vật khác nhau: `(S, N)` khác `(N, S)`!).
</div>
