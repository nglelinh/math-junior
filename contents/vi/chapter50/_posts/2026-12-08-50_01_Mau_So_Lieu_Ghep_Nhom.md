---
layout: post
title: "Mẫu số liệu ghép nhóm"
chapter: '50'
order: 1
lang: vi
categories:
- chapter50
lesson_type: required
excerpt: "Cách xác định giá trị đại diện của mỗi nhóm, quy tắc ghép nhóm mẫu số liệu thô và tính chất bảo toàn thông tin."
---

Ở lớp 9 ta đã làm quen với bảng tần số ghép nhóm $[a_i; a_{i+1})$. Sang lớp 11, để tính toán được số trung bình, trung vị hay phương sai trên bảng ghép nhóm mà không cần nhìn lại dữ liệu thô ban đầu, ta cần quy ước mỗi nhóm bởi một **giá trị đại diện** — chính là trung điểm của nhóm đó!

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- tính **giá trị đại diện $c_i$** và **độ dài nhóm $L_i$** của từng nửa khoảng $[a_i; a_{i+1})$;
- chuyển đổi một mẫu số liệu thô thành bảng tần số ghép nhóm chuẩn xác;
- ghép nhóm các bảng có đầu mút rời rạc (ví dụ số nguyên) bằng cách hiệu chỉnh biên.

</div>

## Giá trị đại diện và quy tắc ghép nhóm

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Giá trị đại diện).** Trong bảng số liệu ghép nhóm, với nhóm thứ $i$ là nửa khoảng $[a_i; a_{i+1})$ có tần số $m_i$:
- **Giá trị đại diện** của nhóm đó là trung bình cộng hai đầu mút:
  $$c_i = \dfrac{a_i + a_{i+1}}{2}.$$
- **Độ dài nhóm** là $a_{i+1} - a_i$.
</div>

Khi hiệu chỉnh số liệu rời rạc (ví dụ điểm nguyên $1$ đến $10$ chia nhóm $1\text{–}3, 4\text{–}6$), ta nới rộng hai đầu mút thêm $0{,}5$ thành $[0{,}5; 3{,}5)$, $[3{,}5; 6{,}5)$,... để các nhóm liên tiếp nhau không có khoảng trống!

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Cho bảng chiều cao (cm) của $30$ cây giống:
$[10; 20)$ ($6$ cây), $[20; 30)$ ($14$ cây), $[30; 40)$ ($10$ cây).
Giá trị đại diện của ba nhóm lần lượt là $c_1 = 15$, $c_2 = 25$, $c_3 = 35$.
</div>

## Bài tập

**Bài tập 1 (Nhận biết).** Tìm giá trị đại diện của nhóm $[150; 160)$ và độ dài của nhóm đó.

<details>
<summary>Đáp án</summary>

Giá trị đại diện: $c = \dfrac{150 + 160}{2} = 155$. Độ dài nhóm: $160 - 150 = 10$.

</details>

**Bài tập 2 (Thông hiểu).** Thời gian truy cập Internet mỗi ngày (phút) của $20$ học sinh:
`15, 25, 32, 40, 45, 50, 55, 62, 68, 70, 72, 75, 80, 85, 92, 95, 105, 110, 115, 118`.
Ghép mẫu trên thành $4$ nhóm: $[0; 30)$, $[30; 60)$, $[60; 90)$, $[90; 120]$.

<details>
<summary>Đáp án</summary>

- $[0; 30)$: `15, 25` $\to 2$.
- $[30; 60)$: `32, 40, 45, 50, 55` $\to 5$.
- $[60; 90)$: `62, 68, 70, 72, 75, 80, 85` $\to 7$.
- $[90; 120]$: `92, 95, 105, 110, 115, 118` $\to 6$. (Tổng $2 + 5 + 7 + 6 = 20$.)

</details>

**Bài tập 3 (Vận dụng).** Hãy hiệu chỉnh các khoảng điểm nguyên `1-2`, `3-4`, `5-6`, `7-8`, `9-10` thành các nhóm nửa khoảng liên tiếp nhau và nêu giá trị đại diện mỗi nhóm.

<details>
<summary>Đáp án</summary>

Hiệu chỉnh mỗi đầu mút $0{,}5$: $[0{,}5; 2{,}5)$, $[2{,}5; 4{,}5)$, $[4{,}5; 6{,}5)$, $[6{,}5; 8{,}5)$, $[8{,}5; 10{,}5)$.
Giá trị đại diện lần lượt là: $1{,}5;\; 3{,}5;\; 5{,}5;\; 7{,}5;\; 9{,}5$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Giá trị đại diện của $[a_i; a_{i+1})$ là trung điểm $\dfrac{a_i + a_{i+1}}{2}$.
</div>
