---
layout: post
title: "Phương trình đường tròn trong mặt phẳng toạ độ"
chapter: '39'
order: 4
lang: vi
categories:
- chapter39
lesson_type: required
excerpt: "Phương trình chính tắc và phương trình khai triển của đường tròn tâm I(a; b) bán kính R, cùng cách viết phương trình tiếp tuyến."
---

Định nghĩa đường tròn tâm $I(a; b)$ bán kính $R$ là tập hợp các điểm $M(x; y)$ sao cho $IM = R$. Viết khoảng cách $IM = \sqrt{(x - a)^2 + (y - b)^2} = R$ rồi bình phương hai vế, ta có ngay **phương trình đường tròn**!

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- viết phương trình đường tròn biết tâm $I(a; b)$ và bán kính $R$;
- tìm tâm và bán kính từ phương trình khai triển $x^2 + y^2 - 2ax - 2by + c = 0$;
- viết **phương trình tiếp tuyến** của đường tròn tại một điểm $M_0$ cho trước.

</div>

## Phương trình đường tròn và tiếp tuyến

<div class="textbook-theorem" markdown="1">
**Định lí 1 (Phương trình đường tròn).**
1. Đường tròn tâm $I(a; b)$, bán kính $R$ có phương trình:
   $$(x - a)^2 + (y - b)^2 = R^2.$$
2. Phương trình $x^2 + y^2 - 2ax - 2by + c = 0$ là phương trình đường tròn khi và chỉ khi **$a^2 + b^2 - c > 0$**. Khi đó, tâm là $I(a; b)$ và bán kính là $R = \sqrt{a^2 + b^2 - c}$.
</div>

<div class="textbook-theorem" markdown="1">
**Quy tắc 1 (Phương trình tiếp tuyến tại điểm $M_0(x_0; y_0)$ thuộc $(C)$).**
Tiếp tuyến tại $M_0$ đi qua $M_0(x_0; y_0)$ và nhận $\overrightarrow{IM_0} = (x_0 - a; y_0 - b)$ làm **vector pháp tuyến**:

$$(x_0 - a)(x - x_0) + (y_0 - b)(y - y_0) = 0.$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Tìm tâm và bán kính của đường tròn $(C): x^2 + y^2 - 4x + 6y - 3 = 0$, và viết phương trình tiếp tuyến tại $M(5; 0)$.

- Chia hệ số trước $x, y$ cho $-2$: $a = 2, b = -3$, và $c = -3$.
- Tâm $I(2; -3)$, bán kính $R = \sqrt{2^2 + (-3)^2 - (-3)} = \sqrt{4 + 9 + 3} = 4$.
- Kiểm tra $M(5; 0)$: $(5-2)^2 + (0+3)^2 = 9 + 9$ — lưu ý nếu lấy $M(2; 1)$: $(2-2)^2 + (1+3)^2 = 16 = 4^2 \implies M(2; 1) \in (C)$.
- Tiếp tuyến tại $M(2; 1)$ nhận $\overrightarrow{IM} = (0; 4)$ làm VTPT: $0(x - 2) + 4(y - 1) = 0 \iff y = 1$.
</div>

## Bài tập

**Bài tập 1 (Nhận biết).** Viết phương trình đường tròn tâm $I(-2; 3)$ và đi qua điểm $A(1; 7)$.

<details>
<summary>Đáp án</summary>

Bán kính $R = IA = \sqrt{(1 - (-2))^2 + (7 - 3)^2} = \sqrt{9 + 16} = 5$.
Phương trình đường tròn: $(x + 2)^2 + (y - 3)^2 = 25$.

</details>

**Bài tập 2 (Thông hiểu).** Tìm tâm và bán kính đường tròn $x^2 + y^2 + 6x - 8y = 0$.

<details>
<summary>Đáp án</summary>

$a = -3$, $b = 4$, $c = 0$. Tâm $I(-3; 4)$, bán kính $R = \sqrt{(-3)^2 + 4^2 - 0} = 5$.

</details>

**Bài tập 3 (Vận dụng).** Viết phương trình đường tròn có tâm $I(1; 2)$ và tiếp xúc với đường thẳng $\Delta: 3x - 4y + 15 = 0$.

<details>
<summary>Đáp án</summary>

Vì đường tròn tiếp xúc $\Delta$ nên bán kính $R = d(I, \Delta) = \dfrac{\lvert 3 \cdot 1 - 4 \cdot 2 + 15 \rvert}{\sqrt{3^2 + (-4)^2}} = \dfrac{10}{5} = 2$.
Phương trình đường tròn: $(x - 1)^2 + (y - 2)^2 = 4$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Từ $x^2 + y^2 - 2ax - 2by + c = 0$: lấy hệ số của $x, y$ chia cho **$-2$** để ra tâm $I(a; b)$, và $R = \sqrt{a^2 + b^2 - c}$ (với $a^2 + b^2 - c > 0$).
</div>
