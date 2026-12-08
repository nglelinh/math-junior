---
layout: post
title: "Mẫu số liệu ghép nhóm"
chapter: '33'
order: 2
lang: vi
categories:
- chapter33
lesson_type: required
excerpt: "Cách chia nhóm nửa khoảng [a; b), lập bảng tần số ghép nhóm, tần số tương đối ghép nhóm và vẽ biểu đồ cột ghép nhóm."
---

Khi đo chiều cao của $500$ học sinh hay thời gian hoàn thành bài thi của cả khối, các giá trị lẻ như $152{,}3\text{ cm}$, $153{,}1\text{ cm}$, $154{,}8\text{ cm}$ gần như khác nhau hoàn toàn. Nếu liệt kê từng giá trị riêng lẻ, bảng tần số sẽ dài hàng trăm dòng! Giải pháp là **gom các giá trị gần nhau vào các nhóm nửa khoảng $[a; b)$**.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- hiểu quy ước nhóm nửa khoảng $[a; b)$ (chứa đầu mút trái $a$, không chứa đầu mút phải $b$);
- lập bảng tần số ghép nhóm và tần số tương đối ghép nhóm từ dữ liệu thô;
- đọc và vẽ biểu đồ tần số ghép nhóm (các cột kề sát nhau).

</div>

## Bảng tần số ghép nhóm

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Nhóm số liệu $[a; b)$).** Các nhóm số liệu thường chọn dạng nửa khoảng $[a_1; a_2), [a_2; a_3), \ldots, [a_k; a_{k+1})$ với độ dài bằng nhau, trong đó:
- Giá trị $x \in [a; b) \iff a \le x < b$ (ví dụ $6{,}0$ thuộc nhóm $[6; 8)$ chứ không thuộc $[4; 6)$).
- **Tần số ghép nhóm** của nhóm $[a_i; a_{i+1})$ là số các số liệu thuộc nhóm đó.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Thời gian chạy $100\text{ m}$ (giây) của $20$ học sinh được ghép thành $3$ nhóm:
$[12; 14)$ có $6$ bạn ($30\%$); $[14; 16)$ có $10$ bạn ($50\%$); $[16; 18]$ có $4$ bạn ($20\%$).
Nhóm có nhiều học sinh nhất (nhóm chứa mốt) là $[14; 16)$ chiếm một nửa mẫu số liệu.
</div>

## Minh hoạ: Tự ghép nhóm dãy số liệu

Hãy chỉnh sửa dãy điểm số bên trên hoặc giữ nguyên mẫu rồi bấm **Ghép nhóm** để xem bảng tần số ghép nhóm và biểu đồ cột tự động dựng lại:

{% include interactive-frame.html path="interactives/chapter33/frequency-table.html" title="Minh hoạ: Bảng và biểu đồ tần số ghép nhóm" description="Nhập dãy số liệu thô để ghép nhóm vào các khoảng và xem biểu đồ tần số." height="450px" %}

## Bài tập

**Bài tập 1 (Nhận biết).** Điểm kiểm tra của một học sinh là $8{,}0$. Với các nhóm $[4; 6)$, $[6; 8)$, $[8; 10]$, điểm $8{,}0$ được xếp vào nhóm nào?

<details>
<summary>Đáp án</summary>

Xếp vào nhóm **$[8; 10]$** (vì $[6; 8)$ không chứa đầu mút $8$).

</details>

**Bài tập 2 (Thông hiểu).** Một mẫu số liệu ghép nhóm có $3$ nhóm $[10; 20)$, $[20; 30)$, $[30; 40]$ với tần số lần lượt là $8; 12; 5$. Tính tần số tương đối của nhóm $[20; 30)$.

<details>
<summary>Đáp án</summary>

Tổng cỡ mẫu $N = 8 + 12 + 5 = 25$. Tần số tương đối của $[20; 30)$ là $\dfrac{12}{25} \cdot 100\% = 48\%$.

</details>

**Bài tập 3 (Vận dụng).** Đo chiều cao ($\text{cm}$) của $12$ cây non: `11, 14, 15, 18, 19, 20, 21, 23, 25, 26, 28, 30`. Hãy ghép mẫu số liệu thành $3$ nhóm có độ dài bằng nhau: $[10; 17)$, $[17; 24)$, $[24; 31)$ và tìm tần số từng nhóm.

<details>
<summary>Đáp án</summary>

- $[10; 17)$: `11, 14, 15` $\to$ tần số **$3$**.
- $[17; 24)$: `18, 19, 20, 21, 23` $\to$ tần số **$5$**.
- $[24; 31)$: `25, 26, 28, 30` $\to$ tần số **$4$**.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Chú ý ranh giới nửa khoảng $[a; b)$: lấy $a \le x < b$ để không đếm trùng hay bỏ sót giá trị nằm ngay biên!
</div>
