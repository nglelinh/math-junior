---
layout: post
title: "Không gian mẫu và biến cố"
chapter: '42'
order: 1
lang: vi
categories:
- chapter42
lesson_type: required
excerpt: "Mô tả không gian mẫu Omega, biến cố là tập con của Omega, biến cố đối, biến cố chắc chắn và biến cố không thể."
---

Ở lớp 9 ta đã làm quen với không gian mẫu $\Omega$ qua các phép thử nhỏ có thể liệt kê hết bằng tay. Nhưng nếu rút $5$ lá bài từ bộ $52$ lá, số kết quả lên tới hơn $2{,}5$ triệu! Bằng ngôn ngữ tập hợp và tổ hợp, ta mô tả gọn gàng cả không gian mẫu khổng lồ đó lẫn **biến cố đối** của bất kì biến cố nào.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- xác định số phần tử không gian mẫu $n(\Omega)$ bằng các quy tắc đếm và tổ hợp;
- mô tả biến cố $A \subset \Omega$ và **biến cố đối $\overline{A} = \Omega \setminus A$**;
- dùng quy tắc đếm phần bù: $n(A) = n(\Omega) - n(\overline{A})$ khi gặp từ khoá *"ít nhất một..."*.

</div>

## Biến cố và biến cố đối

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Biến cố đối).** Cho biến cố $A \subset \Omega$. Tập hợp tất cả các kết quả của $\Omega$ **không** thuộc $A$ gọi là **biến cố đối** của $A$, kí hiệu $\overline{A}$ ("$A$ không xảy ra").

$$\overline{A} = \Omega \setminus A, \qquad n(\overline{A}) = n(\Omega) - n(A).$$
</div>

<div class="content-box insight-box textbook-block" markdown="1">
**Mẹo giải toán "Ít nhất một".** Khi biến cố $A$ có dạng *"Chọn được ít nhất $1$ bi đỏ"* (phải xét nhiều trường hợp: $1$ đỏ, $2$ đỏ, $3$ đỏ...), hãy chuyển ngay sang xét biến cố đối $\overline{A}$: *"Không có bi đỏ nào"* — thường chỉ có đúng $1$ trường hợp!
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Một hộp có $6$ bi xanh và $4$ bi đỏ. Lấy ngẫu nhiên đồng thời $3$ viên bi. Tính $n(\Omega)$ và số kết quả thuận lợi cho biến cố $A$: *"Lấy được ít nhất $1$ bi đỏ"*.

- Tổng số bi là $10$: $n(\Omega) = C_{10}^3 = 120$.
- Xét biến cố đối $\overline{A}$ ("cả $3$ viên đều màu xanh"): $n(\overline{A}) = C_6^3 = 20$.
- Vậy $n(A) = n(\Omega) - n(\overline{A}) = 120 - 20 = 100$.
</div>

## Bài tập

**Bài tập 1 (Nhận biết).** Gieo một đồng xu $3$ lần liên tiếp. Tính $n(\Omega)$ và viết tập hợp biến cố đối của $E$: *"Có ít nhất một lần mặt Ngửa"*.

<details>
<summary>Đáp án</summary>

$n(\Omega) = 2^3 = 8$. Biến cố đối $\overline{E}$ là *"Cả $3$ lần đều ra mặt Sấp"*: $\overline{E} = \{\text{SSS}\}$.

</details>

**Bài tập 2 (Thông hiểu).** Chọn ngẫu nhiên $4$ bạn từ một tổ gồm $10$ bạn. Tính số phần tử không gian mẫu $n(\Omega)$.

<details>
<summary>Đáp án</summary>

$n(\Omega) = C_{10}^4 = \dfrac{10 \cdot 9 \cdot 8 \cdot 7}{24} = 210$.

</details>

**Bài tập 3 (Vận dụng).** Một đề thi trắc nghiệm có $5$ câu hỏi, mỗi câu có $4$ phương án (A, B, C, D). Một bạn chọn ngẫu nhiên đáp án cho cả $5$ câu. Tính số phần tử không gian mẫu và số kết quả thuận lợi cho biến cố *"Không đúng câu nào cả"*.

<details>
<summary>Đáp án</summary>

Mỗi câu có $4$ cách chọn $\implies n(\Omega) = 4^5 = 1\,024$.
Để không đúng câu nào, mỗi câu có $3$ phương án sai $\implies n(A) = 3^5 = 243$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Gặp bài toán *"ít nhất 1"*, lấy toàn bộ trừ đi trường hợp *"không có cái nào"*: $n(A) = n(\Omega) - n(\overline{A})$.
</div>
