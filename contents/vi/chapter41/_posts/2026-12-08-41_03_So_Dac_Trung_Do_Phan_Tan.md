---
layout: post
title: "Các số đặc trưng đo mức độ phân tán"
chapter: '41'
order: 3
lang: vi
categories:
- chapter41
lesson_type: required
excerpt: "Khoảng biến thiên, khoảng tứ phân vị (phát hiện giá trị bất thường), phương sai s² và độ lệch chuẩn s."
---

Hai bạn học sinh có cùng điểm trung bình môn Toán là $8{,}0$: bạn An đạt các điểm `8, 8, 8, 8` rất ổn định, còn bạn Bình lúc `5`, lúc `10`, lúc `7`, lúc `10`. Để đo xem dữ liệu **trải rộng hay tụm sát** quanh giá trị trung tâm, ta cần các số đo **mức độ phân tán**.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- tính **khoảng biến thiên ($R$)** và **khoảng tứ phân vị ($\Delta_Q$)**;
- phát hiện **giá trị bất thường (ngoại lai)** nhờ quy tắc $1{,}5 \cdot \Delta_Q$;
- tính **phương sai ($s^2$)** và **độ lệch chuẩn ($s$)** để so sánh độ ổn định giữa hai mẫu số liệu.

</div>

## Khoảng biến thiên, khoảng tứ phân vị và ngoại lai

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Khoảng biến thiên và khoảng tứ phân vị).**
- **Khoảng biến thiên:** $R = x_{\max} - x_{\min}$.
- **Khoảng tứ phân vị:** $\Delta_Q = Q_3 - Q_1$ (đo độ trải của $50\%$ số liệu ở giữa).
- **Giá trị bất thường (ngoại lai):** là những giá trị $x$ nằm ngoài đoạn $[Q_1 - 1{,}5\Delta_Q;\; Q_3 + 1{,}5\Delta_Q]$.
</div>

## Phương sai và độ lệch chuẩn

<div class="textbook-definition" markdown="1">
**Định nghĩa 2 (Phương sai và độ lệch chuẩn).** Cho mẫu số liệu $x_1, x_2, \ldots, x_n$ có số trung bình $\overline{x}$:

$$s^2 = \dfrac{(x_1 - \overline{x})^2 + (x_2 - \overline{x})^2 + \ldots + (x_n - \overline{x})^2}{n}, \qquad s = \sqrt{s^2}.$$
</div>

Phương sai $s^2$ và độ lệch chuẩn $s$ càng **nhỏ** thì số liệu càng **đồng đều, ổn định** (ít phân tán).

## Minh hoạ: Biểu đồ hộp (Boxplot) và độ lệch chuẩn

Hãy nhập dãy số liệu bất kì rồi bấm **Tính toán** để vẽ ngay biểu đồ hộp hiển thị $Q_1, Q_2, Q_3$, khoảng tứ phân vị $\Delta_Q$ và độ lệch chuẩn $s$:

{% include interactive-frame.html path="interactives/chapter41/boxplot-builder.html" title="Minh hoạ: Biểu đồ hộp và độ lệch chuẩn" description="Tính toán trực tiếp tứ phân vị, biểu đồ hộp và độ lệch chuẩn từ dãy số liệu." height="280px" %}

## Bài tập

**Bài tập 1 (Nhận biết).** Tính khoảng biến thiên và khoảng tứ phân vị của mẫu: `2, 4, 6, 8, 10, 12, 14`.

<details>
<summary>Đáp án</summary>

$R = 14 - 2 = 12$.
$Q_2 = 8$, $Q_1 = 4$, $Q_3 = 12 \implies \Delta_Q = 12 - 4 = 8$.

</details>

**Bài tập 2 (Thông hiểu).** Tính phương sai và độ lệch chuẩn của mẫu điểm: `6, 7, 8, 9, 10`.

<details>
<summary>Đáp án</summary>

Số trung bình $\overline{x} = \dfrac{6 + 7 + 8 + 9 + 10}{5} = 8$.
Phương sai: $s^2 = \dfrac{(-2)^2 + (-1)^2 + 0^2 + 1^2 + 2^2}{5} = \dfrac{4 + 1 + 0 + 1 + 4}{5} = 2$.
Độ lệch chuẩn: $s = \sqrt{2} \approx 1{,}41$.

</details>

**Bài tập 3 (Vận dụng).** Một mẫu có $Q_1 = 20, Q_3 = 32$. Hỏi giá trị $x = 55$ có phải là giá trị bất thường (ngoại lai) không?

<details>
<summary>Đáp án</summary>

$\Delta_Q = 32 - 20 = 12$. Ngưỡng trên: $Q_3 + 1{,}5\Delta_Q = 32 + 1{,}5 \cdot 12 = 50$.
Vì $55 > 50$ nên $x = 55$ là **giá trị bất thường**.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- $\Delta_Q = Q_3 - Q_1$ không bị ảnh hưởng bởi giá trị ngoại lai như $R = x_{\max} - x_{\min}$.
- Độ lệch chuẩn $s = \sqrt{s^2}$ có cùng đơn vị với dữ liệu gốc; $s$ càng nhỏ thì mẫu càng ổn định.
</div>
