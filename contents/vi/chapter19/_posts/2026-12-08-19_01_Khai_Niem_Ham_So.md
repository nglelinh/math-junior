---
layout: post
title: "Khái niệm hàm số"
chapter: '19'
order: 1
lang: vi
categories:
- chapter19
lesson_type: required
excerpt: "Định nghĩa hàm số, biến số, cách cho hàm số bằng bảng và công thức, tính giá trị hàm số f(x)."
---

Tiền cước taxi phụ thuộc vào số kilômét đi được; nhiệt độ trong ngày thay đổi theo từng giờ; diện tích hình vuông $S = a^2$ phụ thuộc vào độ dài cạnh $a$. Khi mỗi giá trị của đại lượng đầu vào $x$ cho **duy nhất một** giá trị đầu ra $y$, ta nói $y$ là **hàm số** của $x$.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- nhận biết khi nào một bảng số liệu hoặc công thức xác định một **hàm số**;
- phân biệt **biến số** ($x$) và **hàm số** ($y = f(x)$);
- tính được giá trị $f(a)$ khi biết công thức của hàm số $y = f(x)$.

</div>

## Định nghĩa hàm số

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Hàm số).** Nếu đại lượng $y$ phụ thuộc vào đại lượng thay đổi $x$ sao cho với **mỗi giá trị của $x$** ta luôn xác định được **chỉ một giá trị tương ứng của $y$** thì $y$ được gọi là **hàm số** của $x$, và $x$ gọi là **biến số**.
Kí hiệu: $y = f(x)$, $y = g(x)$,...
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Quy tắc "1 đầu vào $\to$ tối đa 1 đầu ra".** Nếu cùng một giá trị $x$ mà cho ra $2$ giá trị $y$ khác nhau (ví dụ $x = 4$ ứng với cả $y = 2$ và $y = -2$) thì $y$ **không** phải hàm số của $x$. Ngược lại, nhiều giá trị $x$ khác nhau có thể cho cùng một giá trị $y$ (như $f(2) = 4$ và $f(-2) = 4$ với $f(x) = x^2$).
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Cho hàm số $y = f(x) = 2x^2 - 3$. Tính $f(0)$, $f(2)$ và $f(-2)$.

- $f(0) = 2 \cdot 0^2 - 3 = -3$.
- $f(2) = 2 \cdot 2^2 - 3 = 5$.
- $f(-2) = 2 \cdot (-2)^2 - 3 = 5$.
</div>

## Bài tập

**Bài tập 1 (Nhận biết).** Bảng dưới đây có cho $y$ là hàm số của $x$ không?

| $x$ | $-2$ | $-1$ | $0$ | $1$ | $2$ |
|---|---|---|---|---|---|
| $y$ | $4$ | $1$ | $0$ | $1$ | $4$ |

<details>
<summary>Đáp án</summary>

**Có**, vì ứng với mỗi giá trị của $x$ chỉ có **duy nhất một** giá trị tương ứng của $y$. (Dù $x = -2$ và $x = 2$ cùng cho $y = 4$, điều đó vẫn hoàn toàn hợp lệ.)

</details>

**Bài tập 2 (Thông hiểu).** Cho hàm số $y = f(x) = \dfrac{12}{x}$ ($x \neq 0$). Tính $f(-3)$, $f(4)$ và tìm $x$ để $f(x) = 6$.

<details>
<summary>Đáp án</summary>

$f(-3) = \dfrac{12}{-3} = -4$; $\;f(4) = \dfrac{12}{4} = 3$.
Để $f(x) = 6 \implies \dfrac{12}{x} = 6 \implies x = 2$.

</details>

**Bài tập 3 (Vận dụng).** Một hãng taxi tính giá mở cửa $12\,000$ đồng và thêm $15\,000$ đồng cho mỗi kilômét di chuyển. Viết công thức tính tổng tiền $T$ (nghìn đồng) theo số kilômét $x$ ($x > 0$) và tính tiền cho chuyến đi $8\text{ km}$.

<details>
<summary>Đáp án</summary>

Công thức: $T(x) = 15x + 12$ (nghìn đồng).
Với $x = 8$: $T(8) = 15 \cdot 8 + 12 = 132$ (nghìn đồng), tức $132\,000$ đồng.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- $y$ là hàm số của $x \iff$ mỗi giá trị $x$ cho **duy nhất một** giá trị $y$.
- $f(a)$ là giá trị của hàm số $y = f(x)$ tại $x = a$.
</div>
