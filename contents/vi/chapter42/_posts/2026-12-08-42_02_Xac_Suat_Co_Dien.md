---
layout: post
title: "Xác suất của biến cố theo định nghĩa cổ điển"
chapter: '42'
order: 2
lang: vi
categories:
- chapter42
lesson_type: required
excerpt: "Tính xác suất cổ điển bằng công thức tổ hợp, quy tắc tính xác suất biến cố đối P(Ā) = 1 - P(A) và liên hệ khoá Xác suất Thống kê."
---

Kết hợp công thức xác suất cổ điển $P(A) = \dfrac{n(A)}{n(\Omega)}$ với các công cụ đếm $P_n, A_n^k, C_n^k$, ta có thể tính chính xác xác suất của những bài toán phức tạp: rút ngẫu nhiên nhiều thẻ, chọn ban chấp hành, hay kiểm tra chất lượng sản phẩm trong dây chuyền sản xuất.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- dùng quy tắc đếm và tổ hợp để tính xác suất cổ điển $P(A) = \dfrac{n(A)}{n(\Omega)}$;
- vận dụng công thức **xác suất biến cố đối** $P(\overline{A}) = 1 - P(A)$;
- nắm vững các tính chất cơ bản: $0 \le P(A) \le 1$, $P(\varnothing) = 0$, $P(\Omega) = 1$.

</div>

## Công thức xác suất cổ điển và biến cố đối

<div class="textbook-theorem" markdown="1">
**Định lí 1 (Tính chất xác suất).** Trong mô hình đồng khả năng:
1. $P(A) = \dfrac{n(A)}{n(\Omega)}$, luôn thoả mãn $0 \le P(A) \le 1$.
2. **Xác suất biến cố đối:** $P(\overline{A}) = 1 - P(A)$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Một hộp có $5$ viên bi đỏ và $7$ viên bi xanh. Lấy ngẫu nhiên đồng thời $3$ viên bi. Tính xác suất để lấy được ít nhất $1$ viên bi đỏ.

- Tổng số bi $12 \implies n(\Omega) = C_{12}^3 = 220$.
- Gọi $A$: *"Lấy được ít nhất $1$ bi đỏ"* $\implies \overline{A}$: *"Cả $3$ viên đều màu xanh"*.
- $n(\overline{A}) = C_7^3 = 35 \implies P(\overline{A}) = \dfrac{35}{220} = \dfrac{7}{44}$.
- Suy ra $P(A) = 1 - P(\overline{A}) = 1 - \dfrac{7}{44} = \dfrac{37}{44}$.
</div>


## Minh hoạ tương tác

{% include interactive-frame.html path="interactives/chapter42/classical-prob.html" title="Minh hoạ: Không gian mẫu 2 xúc xắc (36 ô)" description="Kéo tổng k để đếm ngay số kết quả thuận lợi n(A) và xác suất P(A) = n(A)/36." height="450px" %}

## Bài tập

**Bài tập 1 (Nhận biết).** Từ một hộp gồm $4$ bi trắng và $6$ bi đen, lấy ngẫu nhiên đồng thời $2$ bi. Tính xác suất để cả $2$ bi đều màu trắng.

<details>
<summary>Đáp án</summary>

$n(\Omega) = C_{10}^2 = 45$; $n(A) = C_4^2 = 6 \implies P(A) = \dfrac{6}{45} = \dfrac{2}{15}$.

</details>

**Bài tập 2 (Thông hiểu).** Xếp ngẫu nhiên $4$ bạn nam và $2$ bạn nữ thành một hàng dọc. Tính xác suất để $2$ bạn nữ đứng cạnh nhau.

<details>
<summary>Đáp án</summary>

$n(\Omega) = 6! = 720$.
Coi $2$ bạn nữ là $1$ "khối" (có $2!$ cách hoán vị nội bộ), xếp khối này cùng $4$ bạn nam có $5!$ cách.
Vậy $n(A) = 5! \cdot 2! = 240 \implies P(A) = \dfrac{240}{720} = \dfrac{1}{3}$.

</details>

**Bài tập 3 (Vận dụng).** Chọn ngẫu nhiên $3$ đỉnh từ $8$ đỉnh của một bát giác đều. Tính xác suất để $3$ đỉnh được chọn tạo thành một tam giác vuông.

<details>
<summary>Đáp án</summary>

$n(\Omega) = C_8^3 = 56$.
Bát giác đều nội tiếp đường tròn có $4$ đường kính đi qua $8$ đỉnh. Để tạo thành tam giác vuông, ta chọn $1$ đường kính (trong $4$ đường kính) làm cạnh huyền, rồi chọn $1$ trong $6$ đỉnh còn lại làm đỉnh góc vuông: $n(A) = 4 \cdot 6 = 24$.
Xác suất: $P(A) = \dfrac{24}{56} = \dfrac{3}{7}$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- $P(A) = \dfrac{n(A)}{n(\Omega)}$ và $P(A) = 1 - P(\overline{A})$.
- Trong khoá **Xác suất và Thống kê**, định nghĩa cổ điển này là bước đệm cho xác suất có điều kiện, biến ngẫu nhiên và phân phối nhị thức!
</div>
