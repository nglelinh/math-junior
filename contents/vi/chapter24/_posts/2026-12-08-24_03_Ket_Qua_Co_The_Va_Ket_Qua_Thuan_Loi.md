---
layout: post
title: "Kết quả có thể và kết quả thuận lợi"
chapter: '24'
order: 3
lang: vi
categories:
- chapter24
lesson_type: required
excerpt: "Liệt kê không gian các kết quả có thể, đếm kết quả thuận lợi cho một biến cố và tính xác suất lí thuyết của biến cố."
---

Khi rút ngẫu nhiên một lá bài từ bộ thẻ hay quay một vòng quay may mắn $8$ ô, bước quan trọng nhất để không tính sai xác suất là **liệt kê đủ** tất cả các kết quả có thể (đồng khả năng) và **nhặt đúng** những kết quả làm biến cố xảy ra.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- liệt kê đầy đủ các kết quả có thể của một phép thử ngẫu nhiên;
- xác định tập hợp các **kết quả thuận lợi** cho một biến cố cho trước;
- tính xác suất của biến cố bằng tỉ số $\dfrac{k}{n}$ khi các kết quả đồng khả năng.

</div>

## Kết quả thuận lợi và xác suất của biến cố

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Kết quả thuận lợi và xác suất).**
- Một kết quả của phép thử làm cho biến cố $E$ xảy ra gọi là một **kết quả thuận lợi** cho $E$.
- Khi mọi kết quả có thể đều đồng khả năng, gọi $n$ là tổng số kết quả có thể và $k$ là số kết quả thuận lợi cho $E$, thì xác suất của $E$ là:
  $$P(E) = \dfrac{k}{n}.$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Một hộp có $12$ chiếc thẻ đánh số $1, 2, \ldots, 12$. Rút ngẫu nhiên $1$ thẻ. Tính xác suất của biến cố $A$: *"Số trên thẻ là hợp số"* và biến cố $B$: *"Số trên thẻ chia hết cho $3$"*.

- Tổng số kết quả có thể: $n = 12$.
- Hợp số trong tập $\{1, \ldots, 12\}$ gồm $\{4, 6, 8, 9, 10, 12\}$ (lưu ý số $1$ không phải hợp số và không phải nguyên tố!): $k_A = 6 \implies P(A) = \dfrac{6}{12} = 0{,}5$.
- Số chia hết cho $3$ gồm $\{3, 6, 9, 12\}$: $k_B = 4 \implies P(B) = \dfrac{4}{12} = \dfrac{1}{3}$.
</div>

## Bài tập

**Bài tập 1 (Nhận biết).** Viết ngẫu nhiên một số tự nhiên có $1$ chữ số khác $0$. Liệt kê các kết quả thuận lợi cho biến cố *"Số viết ra là số nguyên tố"*.

<details>
<summary>Đáp án</summary>

Tập các số có thể: $\{1, 2, 3, 4, 5, 6, 7, 8, 9\}$ ($9$ kết quả).
Các kết quả thuận lợi (số nguyên tố): $\{2, 3, 5, 7\}$ ($4$ kết quả). Xác suất là $\dfrac{4}{9}$.

</details>

**Bài tập 2 (Thông hiểu).** Một vòng quay chia thành $8$ hình quạt bằng nhau ghi các số $1, 2, 3, 4, 5, 6, 7, 8$. Quay vòng quay một lần. Tính xác suất để kim chỉ vào ô ghi số chẵn lớn hơn $3$.

<details>
<summary>Đáp án</summary>

Các kết quả thuận lợi (chẵn và $> 3$): $\{4, 6, 8\}$ gồm $3$ kết quả.
Xác suất: $P = \dfrac{3}{8} = 0{,}375$.

</details>

**Bài tập 3 (Vận dụng).** Chọn ngẫu nhiên một bạn trong danh sách lớp 8A gồm $18$ bạn nam và $22$ bạn nữ để làm trực nhật. Tính xác suất để bạn được chọn là nữ.

<details>
<summary>Đáp án</summary>

Tổng số học sinh: $n = 18 + 22 = 40$. Số kết quả thuận lợi (nữ): $k = 22$.
Xác suất: $P = \dfrac{22}{40} = \dfrac{11}{20} = 0{,}55$ ($55\%$).

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Đếm thật cẩn thận để không sót và không trùng kết quả thuận lợi (nhớ: số $1$ không phải số nguyên tố cũng không phải hợp số!).
</div>
