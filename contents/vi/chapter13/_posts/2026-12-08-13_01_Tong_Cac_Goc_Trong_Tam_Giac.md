---
layout: post
title: "Tổng các góc trong tam giác và bất đẳng thức tam giác"
chapter: '13'
order: 1
lang: vi
categories:
- chapter13
lesson_type: required
excerpt: "Định lí tổng ba góc trong tam giác bằng 180 độ, góc ngoài tam giác và bất đẳng thức bộ ba cạnh tam giác."
---

Xé ba góc của bất kì tam giác giấy nào — dù nhọn hoắt, tù hay vuông — rồi ghép chung đỉnh lại, cả ba góc luôn nằm khít trên một đường thẳng ($180^\circ$). Không chỉ góc, ba cạnh của tam giác cũng không thể chọn tuỳ ý: tổng hai cạnh bất kì luôn phải lớn hơn cạnh thứ ba.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- chứng minh và áp dụng định lí **tổng ba góc trong tam giác bằng $180^\circ$**;
- tính **góc ngoài** của tam giác bằng tổng hai góc trong không kề với nó;
- kiểm tra ba độ dài cho trước có lập thành một tam giác không bằng **bất đẳng thức tam giác**.

</div>

## Tổng ba góc trong một tam giác

<div class="textbook-theorem" markdown="1">
**Định lí 1 (Tổng ba góc của tam giác).** Tổng ba góc của một tam giác bằng $180^\circ$:

$$\widehat{A} + \widehat{B} + \widehat{C} = 180^\circ.$$
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Qua đỉnh $A$ kẻ đường thẳng $xy \parallel BC$.
- Vì $xy \parallel BC$ nên $\widehat{xAB} = \widehat{B}$ (so le trong) và $\widehat{yAC} = \widehat{C}$ (so le trong).
- Vì ba góc tại $A$ tạo thành góc bẹt $xy$ nên $\widehat{xAB} + \widehat{BAC} + \widehat{yAC} = 180^\circ$.
Thay vào, ta được $\widehat{B} + \widehat{A} + \widehat{C} = 180^\circ$.
</div>

**Hệ quả:** Trong tam giác vuông, hai góc nhọn **phụ nhau** (tổng bằng $90^\circ$). Mỗi góc ngoài của tam giác bằng **tổng hai góc trong không kề với nó**.

## Bất đẳng thức tam giác

<div class="textbook-theorem" markdown="1">
**Định lí 2 (Bất đẳng thức tam giác).** Trong một tam giác, độ dài của một cạnh bất kì luôn **nhỏ hơn tổng** độ dài hai cạnh còn lại và **lớn hơn hiệu** độ dài hai cạnh còn lại:

$$\lvert b - c \rvert < a < b + c.$$
</div>

<div class="content-box insight-box textbook-block" markdown="1">
**Mẹo kiểm tra nhanh.** Cho $3$ đoạn thẳng, chỉ cần kiểm tra xem tổng của **hai đoạn ngắn nhất** có **lớn hơn hẳn** đoạn dài nhất hay không. Ví dụ: $3\text{ cm}, 4\text{ cm}, 7\text{ cm}$ không lập thành tam giác vì $3 + 4 = 7$ (bị duỗi thẳng hàng!).
</div>

## Bài tập

**Bài tập 1 (Nhận biết).** Cho $\triangle ABC$ có $\widehat{A} = 65^\circ, \widehat{B} = 45^\circ$. Tính $\widehat{C}$ và góc ngoài tại đỉnh $C$.

<details>
<summary>Đáp án</summary>

$\widehat{C} = 180^\circ - (65^\circ + 45^\circ) = 70^\circ$.
Góc ngoài tại đỉnh $C$ bằng $\widehat{A} + \widehat{B} = 65^\circ + 45^\circ = 110^\circ$.

</details>

**Bài tập 2 (Thông hiểu).** Bộ ba độ dài nào sau đây có thể là độ dài ba cạnh của một tam giác?
a) $4\text{ cm}, 5\text{ cm}, 10\text{ cm}$; $\quad$ b) $5\text{ cm}, 7\text{ cm}, 9\text{ cm}$.

<details>
<summary>Đáp án</summary>

a) Không, vì $4 + 5 = 9 < 10$.
b) Có, vì $5 + 7 = 12 > 9$.

</details>

**Bài tập 3 (Vận dụng).** Một tam giác có hai cạnh dài $3\text{ cm}$ và $8\text{ cm}$. Biết độ dài cạnh thứ ba là một số nguyên lẻ (đơn vị $\text{cm}$). Tìm độ dài cạnh thứ ba đó.

<details>
<summary>Đáp án</summary>

Gọi cạnh thứ ba là $c$. Theo bất đẳng thức tam giác: $8 - 3 < c < 8 + 3 \implies 5 < c < 11$.
Vì $c$ là số nguyên lẻ nên $c \in \{7; 9\}$ (tức $7\text{ cm}$ hoặc $9\text{ cm}$).

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- $\widehat{A} + \widehat{B} + \widehat{C} = 180^\circ$; góc ngoài bằng tổng hai góc trong không kề.
- Ba số dương $a, b, c$ lập thành ba cạnh tam giác khi và chỉ khi tổng hai cạnh nhỏ hơn lớn hơn cạnh lớn nhất.
</div>
