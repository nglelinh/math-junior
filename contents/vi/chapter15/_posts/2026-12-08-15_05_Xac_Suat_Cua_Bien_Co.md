---
layout: post
title: "Xác suất của biến cố"
chapter: '15'
order: 5
lang: vi
categories:
- chapter15
lesson_type: required
excerpt: "Khái niệm khả năng đồng khả năng, cách tính xác suất lí thuyết của biến cố trong trò chơi tung đồng xu, gieo xúc xắc, rút thẻ."
---

Ở lớp 6, ta phải tung đồng xu thật hàng trăm lần mới ước lượng được xác suất thực nghiệm. Nhưng khi đồng xu cân đối hoặc các tấm thẻ giống hệt nhau (**đồng khả năng**), ta có thể **tính ngay xác suất chính xác** bằng cách đếm trước mà không cần tung thử một lần nào!

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- nhận biết khi nào các kết quả có thể là **đồng khả năng** (cùng khả năng xảy ra);
- tính **xác suất của biến cố** theo công thức đếm số kết quả thuận lợi chia cho tổng số kết quả có thể;
- nắm vững xác suất của biến cố chắc chắn ($= 1$), biến cố không thể ($= 0$) và liên hệ với xác suất thực nghiệm.

</div>

## Công thức tính xác suất của biến cố

<div class="textbook-definition" markdown="1">
**Quy tắc 1 (Xác suất trong mô hình đồng khả năng).** Nếu một phép thử có $n$ kết quả có thể **cùng khả năng xảy ra** (đồng khả năng) và có $k$ kết quả thuận lợi cho biến cố $A$, thì **xác suất** của biến cố $A$ là:

$$P(A) = \dfrac{k}{n}.$$
</div>

Từ công thức này suy ra ngay:
- Với mọi biến cố $A$, luôn có $0 \le P(A) \le 1$.
- Biến cố **chắc chắn** có xác suất bằng **$1$**; biến cố **không thể** có xác suất bằng **$0$**.

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Gieo ngẫu nhiên một con xúc xắc cân đối $6$ mặt. Tính xác suất của biến cố $A$: *"Mặt xuất hiện có số chấm là số nguyên tố"*.

- Tập hợp tất cả kết quả có thể: $\{1, 2, 3, 4, 5, 6\}$ gồm $n = 6$ kết quả đồng khả năng.
- Các kết quả thuận lợi cho $A$ (số nguyên tố): $\{2, 3, 5\}$ gồm $k = 3$ kết quả.
- Vậy $P(A) = \dfrac{3}{6} = \dfrac{1}{2} = 0{,}5$.
</div>

## Bài tập

**Bài tập 1 (Nhận biết).** Một hộp có $10$ tấm thẻ giống nhau đánh số từ $1$ đến $10$. Rút ngẫu nhiên $1$ thẻ. Tính xác suất của biến cố *"Rút được thẻ ghi số $7$"*.

<details>
<summary>Đáp án</summary>

Có $n = 10$ kết quả đồng khả năng và $k = 1$ kết quả thuận lợi (số $7$), nên $P = \dfrac{1}{10} = 0{,}1$.

</details>

**Bài tập 2 (Thông hiểu).** Chọn ngẫu nhiên một số tự nhiên trong tập $\{10, 11, 12, \ldots, 19\}$. Tính xác suất để số được chọn chia hết cho $3$.

<details>
<summary>Đáp án</summary>

Từ $10$ đến $19$ có $n = 10$ số. Các số chia hết cho $3$ là $\{12, 15, 18\}$ gồm $k = 3$ số.
Xác suất cần tìm: $P = \dfrac{3}{10} = 0{,}3$.

</details>

**Bài tập 3 (Vận dụng).** Một túi đựng $5$ viên bi xanh, $3$ viên bi đỏ và $2$ viên bi vàng có cùng kích thước và khối lượng. Lấy ngẫu nhiên $1$ viên bi. Tính xác suất của biến cố *"Viên bi lấy ra không phải màu vàng"*.

<details>
<summary>Đáp án</summary>

Tổng số viên bi: $n = 5 + 3 + 2 = 10$ viên.
Số viên bi không phải màu vàng (gồm xanh và đỏ): $k = 5 + 3 = 8$ viên.
Xác suất: $P = \dfrac{8}{10} = \dfrac{4}{5} = 0{,}8$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Khi các kết quả **đồng khả năng**: $P(A) = \dfrac{\text{Số kết quả thuận lợi}}{\text{Tổng số kết quả có thể}}$.
- $P(\text{Không thể}) = 0$, $P(\text{Chắc chắn}) = 1$, và $0 \le P(A) \le 1$.
</div>
