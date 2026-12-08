---
layout: post
title: "Phương sai và độ lệch chuẩn của mẫu ghép nhóm"
chapter: '56'
order: 2
lang: vi
categories:
- chapter56
lesson_type: required
excerpt: "Công thức tính phương sai s² và độ lệch chuẩn s của mẫu số liệu ghép nhóm thông qua giá trị đại diện để đánh giá rủi ro và độ ổn định."
---

Khi đầu tư tài chính hay kiểm soát chất lượng công nghiệp, người ta không chỉ quan tâm đến lợi nhuận trung bình mà còn đo mức độ biến động quanh trung bình đó. **Phương sai** và **độ lệch chuẩn** sử dụng toàn bộ các nhóm số liệu (thông qua giá trị đại diện) để đo chính xác độ phân tán này.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- tính số trung bình cộng $\bar{x}$, **phương sai** $s^2$ và **độ lệch chuẩn** $s$ của mẫu số liệu ghép nhóm;
- áp dụng công thức tính nhanh $s^2 = \frac{1}{n}\sum n_i c_i^2 - \bar{x}^2$;
- sử dụng độ lệch chuẩn để so sánh mức độ rủi ro hoặc độ ổn định giữa hai tập dữ liệu.

</div>

## Công thức phương sai và độ lệch chuẩn

Xét mẫu số liệu ghép nhóm gồm $k$ nhóm $[a_i; a_{i+1})$ với tần số $n_i$ ($n = \sum_{i=1}^k n_i$) và **giá trị đại diện** $c_i = \frac{a_i + a_{i+1}}{2}$.

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Phương sai và độ lệch chuẩn).**
1. **Số trung bình cộng:**
   $$\bar{x} = \frac{n_1 c_1 + n_2 c_2 + \dots + n_k c_k}{n}.$$
2. **Phương sai:**
   $$s^2 = \frac{1}{n}\sum_{i=1}^k n_i (c_i - \bar{x})^2 = \left(\frac{1}{n}\sum_{i=1}^k n_i c_i^2\right) - \bar{x}^2.$$
3. **Độ lệch chuẩn:**
   $$s = \sqrt{s^2}.$$
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Đơn vị đo.** Phương sai $s^2$ có đơn vị là bình phương đơn vị gốc, còn **độ lệch chuẩn $s$** có **cùng đơn vị** với dữ liệu ban đầu, nên thường được dùng trực tiếp để so sánh mức độ phân tán.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Thống kê số giờ tự học mỗi tuần của $20$ học sinh:

| Số giờ | $[2; 4)$ | $[4; 6)$ | $[6; 8)$ | $[8; 10)$ |
| :--- | :---: | :---: | :---: | :---: |
| Giá trị đại diện ($c_i$) | $3$ | $5$ | $7$ | $9$ |
| Số học sinh ($n_i$) | $2$ | $8$ | $7$ | $3$ |

Tính số trung bình $\bar{x}$, phương sai $s^2$ và độ lệch chuẩn $s$.

**Lời giải.**
- Số trung bình:
  $$\bar{x} = \frac{2\cdot 3 + 8\cdot 5 + 7\cdot 7 + 3\cdot 9}{20} = \frac{6 + 40 + 49 + 27}{20} = \frac{122}{20} = 6{,}1\text{ (giờ)}.$$
- Trung bình các bình phương:
  $$\frac{1}{20}(2\cdot 3^2 + 8\cdot 5^2 + 7\cdot 7^2 + 3\cdot 9^2) = \frac{18 + 200 + 343 + 243}{20} = \frac{804}{20} = 40{,}2.$$
- Phương sai và độ lệch chuẩn:
  $$s^2 = 40{,}2 - 6{,}1^2 = 40{,}2 - 37{,}21 = 2{,}99, \qquad s = \sqrt{2{,}99} \approx 1{,}73\text{ (giờ)}.$$
</div>

## Minh hoạ: So sánh độ lệch chuẩn hai quỹ đầu tư

Hãy điều chỉnh độ phân tán của hai quỹ đầu tư có cùng mức lợi nhuận trung bình để xem phương sai và độ lệch chuẩn thay đổi ra sao trên biểu đồ phân phối:

{% include interactive-frame.html path="interactives/chapter56/variance-compare.html" title="Minh hoạ: So sánh phương sai hai quỹ" description="Điều chỉnh độ trải rộng của hai quỹ để quan sát thay đổi của phương sai và độ lệch chuẩn." height="450px" %}

## Bài tập

**Bài tập 1 (Nhận biết).** Một mẫu số liệu ghép nhóm có phương sai $s^2 = 12{,}25$. Độ lệch chuẩn $s$ của mẫu đó bằng bao nhiêu?

<details>
<summary>Đáp án</summary>

$s = \sqrt{12{,}25} = 3{,}5$.

</details>

**Bài tập 2 (Thông hiểu).** Điểm kiểm tra môn Toán của $25$ học sinh được cho bởi bảng:

| Điểm | $[4; 6)$ | $[6; 8)$ | $[8; 10)$ |
| :--- | :---: | :---: | :---: |
| Số học sinh | $5$ | $12$ | $8$ |

Tính phương sai và độ lệch chuẩn (làm tròn đến hàng phần trăm).

<details>
<summary>Đáp án</summary>

Giá trị đại diện: $c_1 = 5, c_2 = 7, c_3 = 9$.
- $\bar{x} = \frac{5\cdot 5 + 12\cdot 7 + 8\cdot 9}{25} = \frac{25 + 84 + 72}{25} = \frac{181}{25} = 7{,}24$.
- $\frac{1}{25}(5\cdot 25 + 12\cdot 49 + 8\cdot 81) = \frac{125 + 588 + 648}{25} = \frac{1361}{25} = 54{,}44$.
- $s^2 = 54{,}44 - 7{,}24^2 = 54{,}44 - 52{,}4176 = 2{,}0224 \approx 2{,}02$.
- $s = \sqrt{2{,}0224} \approx 1{,}42$.

</details>

**Bài tập 3 (Vận dụng).** Hai quỹ đầu tư X và Y có lợi nhuận trung bình năm lần lượt là $9{,}5\%$ và $9{,}5\%$, với độ lệch chuẩn lần lượt là $s_X = 2{,}1\%$ và $s_Y = 5{,}4\%$. Nhà đầu tư muốn giảm thiểu rủi ro nên chọn quỹ nào?

<details>
<summary>Đáp án</summary>

Nên chọn **quỹ X**, vì cả hai có cùng lợi nhuận kỳ vọng ($9{,}5\%$) nhưng độ lệch chuẩn của quỹ X nhỏ hơn nhiều ($2{,}1\% < 5{,}4\%$), nghĩa là mức độ biến động rủi ro thấp hơn.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Giá trị đại diện $c_i = \frac{a_i + a_{i+1}}{2}$.
- Phương sai: $s^2 = \frac{1}{n}\sum n_i c_i^2 - \bar{x}^2$.
- Độ lệch chuẩn: $s = \sqrt{s^2}$ (cùng đơn vị với dữ liệu, $s$ càng nhỏ thì dữ liệu càng tập trung).
</div>
