---
layout: post
title: "Đại lượng tỉ lệ thuận"
chapter: '10'
order: 3
lang: vi
categories:
- chapter10
lesson_type: required
excerpt: "Định nghĩa đại lượng tỉ lệ thuận y = kx, tính chất bảo toàn tỉ số và đồ thị tia đi qua gốc toạ độ."
---

Một chiếc ô tô chạy đều với vận tốc $60\text{ km/h}$: đi $1$ giờ được $60\text{ km}$, $2$ giờ được $120\text{ km}$, $3$ giờ được $180\text{ km}$. Khi thời gian tăng gấp bao nhiêu lần thì quãng đường cũng tăng gấp bấy nhiêu lần — hai đại lượng này gọi là **tỉ lệ thuận**.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- nhận biết hai đại lượng tỉ lệ thuận qua công thức $y = kx$ ($k \neq 0$) và tìm hệ số tỉ lệ $k$;
- vận dụng tính chất $\dfrac{y_1}{x_1} = \dfrac{y_2}{x_2}$ và $\dfrac{x_1}{x_2} = \dfrac{y_1}{y_2}$ để giải toán;
- phân biệt đồ thị tỉ lệ thuận (đường thẳng đi qua gốc) với tỉ lệ nghịch.

</div>

## Định nghĩa và tính chất

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Đại lượng tỉ lệ thuận).** Nếu đại lượng $y$ liên hệ với đại lượng $x$ theo công thức $y = kx$ (với $k$ là hằng số khác $0$) thì ta nói **$y$ tỉ lệ thuận với $x$ theo hệ số tỉ lệ $k$**.
Khi đó $x$ cũng tỉ lệ thuận với $y$ theo hệ số tỉ lệ $\dfrac{1}{k}$.
</div>

<div class="textbook-theorem" markdown="1">
**Tính chất 1.** Nếu hai đại lượng $x$ và $y$ tỉ lệ thuận với nhau thì:
1. **Tỉ số hai giá trị tương ứng không đổi:** $\dfrac{y_1}{x_1} = \dfrac{y_2}{x_2} = \dfrac{y_3}{x_3} = \ldots = k$.
2. **Tỉ số hai giá trị bất kì của đại lượng này bằng tỉ số hai giá trị tương ứng của đại lượng kia:** $\dfrac{x_1}{x_2} = \dfrac{y_1}{y_2}$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Cho biết $y$ tỉ lệ thuận với $x$ theo hệ số tỉ lệ $k$. Khi $x = 4$ thì $y = -12$.
a) Tìm $k$ và viết công thức biểu diễn $y$ theo $x$.
b) Tính $y$ khi $x = -5$.

**Lời giải.**
a) $k = \dfrac{y}{x} = \dfrac{-12}{4} = -3$. Công thức: $y = -3x$.
b) Khi $x = -5$, ta có $y = (-3) \cdot (-5) = 15$.
</div>

## Minh hoạ: Đồ thị tỉ lệ thuận và tỉ lệ nghịch

Hãy kéo thanh trượt hệ số $k$ và chuyển đổi giữa hai chế độ để so sánh trực quan đường biểu diễn của tỉ lệ thuận ($y = kx$) và tỉ lệ nghịch ($y = \dfrac{k}{x}$):

{% include interactive-frame.html path="interactives/chapter10/proportion-graph.html" title="Minh hoạ: Tỉ lệ thuận và tỉ lệ nghịch" description="Thay đổi hệ số k để xem đồ thị và bảng giá trị của tỉ lệ thuận và tỉ lệ nghịch." height="450px" %}

## Bài tập

**Bài tập 1 (Nhận biết).** Cho $y = \dfrac{2}{5}x$. Hỏi $y$ tỉ lệ thuận với $x$ theo hệ số tỉ lệ nào, và $x$ tỉ lệ thuận với $y$ theo hệ số tỉ lệ nào?

<details>
<summary>Đáp án</summary>

$y$ tỉ lệ thuận với $x$ theo hệ số $k = \dfrac{2}{5}$; $x$ tỉ lệ thuận với $y$ theo hệ số $\dfrac{1}{k} = \dfrac{5}{2}$.

</details>

**Bài tập 2 (Thông hiểu).** Cứ $100\text{ kg}$ thóc thì cho $65\text{ kg}$ gạo. Hỏi $3{,}2$ tấn thóc thì cho bao nhiêu tấn gạo?

<details>
<summary>Đáp án</summary>

Số gạo tỉ lệ thuận với số thóc.
Gọi $x$ (tấn) là số gạo thu được: $\dfrac{x}{3{,}2} = \dfrac{65}{100} = 0{,}65 \implies x = 3{,}2 \cdot 0{,}65 = 2{,}08$ tấn gạo.

</details>

**Bài tập 3 (Vận dụng).** Ba đội công nhân trồng được tổng cộng $140$ cây xanh. Số cây mỗi đội trồng được tỉ lệ thuận với số công nhân của mỗi đội, biết ba đội có lần lượt $6, 8$ và $14$ người. Tính số cây mỗi đội trồng được.

<details>
<summary>Đáp án</summary>

Gọi số cây ba đội trồng là $a, b, c$. Ta có $\dfrac{a}{6} = \dfrac{b}{8} = \dfrac{c}{14} = \dfrac{a + b + c}{6 + 8 + 14} = \dfrac{140}{28} = 5$.
Suy ra đội 1 trồng $30$ cây, đội 2 trồng $40$ cây, đội 3 trồng $70$ cây.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- $y$ tỉ lệ thuận với $x$ $\iff y = kx$ ($k \neq 0$) $\iff \dfrac{y}{x} = k$ không đổi.
- Tỉ số các giá trị tương ứng bằng nhau: $\dfrac{x_1}{x_2} = \dfrac{y_1}{y_2}$.
</div>
