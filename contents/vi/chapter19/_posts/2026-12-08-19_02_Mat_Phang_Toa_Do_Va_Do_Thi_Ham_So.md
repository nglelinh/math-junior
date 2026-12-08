---
layout: post
title: "Mặt phẳng toạ độ và đồ thị của hàm số"
chapter: '19'
order: 2
lang: vi
categories:
- chapter19
lesson_type: required
excerpt: "Hệ trục toạ độ Oxy, xác định toạ độ một điểm M(x₀; y₀), bốn góc phần tư và đồ thị hàm số."
---

Để chỉ đúng vị trí một chiếc tàu trên biển hay một con tốt trên bàn cờ vua, ta cần hai thông số: cột dọc và hàng ngang. Nhà toán học Descartes đã dùng ý tưởng đó để tạo ra **hệ trục toạ độ $Oxy$**, biến mọi cặp số $(x; y)$ thành một điểm hình học và biến mọi công thức hàm số thành một **đường vẽ** sống động.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- nhận biết trục hoành $Ox$, trục tung $Oy$, gốc toạ độ $O(0; 0)$ và $4$ góc phần tư;
- đọc toạ độ của một điểm trên mặt phẳng và biểu diễn điểm $M(x_0; y_0)$ khi biết toạ độ;
- hiểu khái niệm **đồ thị của hàm số** $y = f(x)$ và kiểm tra một điểm có thuộc đồ thị hay không.

</div>

## Mặt phẳng toạ độ $Oxy$

Hai trục số vuông góc $Ox$ (nằm ngang, gọi là **trục hoành**) và $Oy$ (thẳng đứng, gọi là **trục tung**) cắt nhau tại gốc $O(0; 0)$ tạo thành **hệ trục toạ độ $Oxy$**.

Mỗi điểm $M$ trên mặt phẳng được xác định bởi một cặp số có thứ tự $(x_0; y_0)$:
- $x_0$ viết trước gọi là **hoành độ** (đọc trên trục $Ox$).
- $y_0$ viết sau gọi là **tung độ** (đọc trên trục $Oy$).

<div class="content-box insight-box textbook-block" markdown="1">
**Đặc biệt trên hai trục:** Điểm nằm trên trục hoành $Ox$ luôn có tung độ $y = 0$; điểm nằm trên trục tung $Oy$ luôn có hoành độ $x = 0$.
</div>

## Đồ thị của hàm số

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Đồ thị hàm số).** **Đồ thị của hàm số** $y = f(x)$ là tập hợp **tất cả các điểm** biểu diễn các cặp giá trị tương ứng $(x; f(x))$ trên mặt phẳng toạ độ $Oxy$.
</div>

Điểm $M(x_0; y_0)$ thuộc đồ thị hàm số $y = f(x)$ khi và chỉ khi $y_0 = f(x_0)$.

## Minh hoạ: Đặt điểm trên mặt phẳng toạ độ $Oxy$

Hãy bấm vào bất kì vị trí nào trên lưới toạ độ để đặt điểm $M(x_0; y_0)$ và xem hoành độ, tung độ cùng góc phần tư tương ứng:

{% include interactive-frame.html path="interactives/chapter19/coordinate-plane.html" title="Minh hoạ: Mặt phẳng toạ độ Oxy" description="Bấm lên lưới để xác định toạ độ điểm M(x₀; y₀) và vị trí góc phần tư." height="340px" %}

## Bài tập

**Bài tập 1 (Nhận biết).** Cho các điểm $A(3; -2)$, $B(0; 5)$, $C(-4; -1)$, $D(-2; 0)$. Điểm nào nằm trên trục tung, điểm nào nằm trên trục hoành?

<details>
<summary>Đáp án</summary>

- Điểm $B(0; 5)$ có hoành độ bằng $0$ nên nằm trên **trục tung $Oy$**.
- Điểm $D(-2; 0)$ có tung độ bằng $0$ nên nằm trên **trục hoành $Ox$**.

</details>

**Bài tập 2 (Thông hiểu).** Trong các điểm $M(1; 3)$, $N(-2; -5)$, $P(2; 5)$, điểm nào thuộc đồ thị hàm số $y = 2x + 1$?

<details>
<summary>Đáp án</summary>

- $M(1; 3)$: $2 \cdot 1 + 1 = 3$ (đúng) $\implies M$ **thuộc** đồ thị.
- $N(-2; -5)$: $2 \cdot (-2) + 1 = -3 \neq -5 \implies N$ không thuộc.
- $P(2; 5)$: $2 \cdot 2 + 1 = 5$ (đúng) $\implies P$ **thuộc** đồ thị.

</details>

**Bài tập 3 (Vận dụng).** Trên mặt phẳng toạ độ $Oxy$, vẽ hình chữ nhật $ABCD$ biết $A(1; 1)$, $B(5; 1)$, $C(5; 4)$. Tìm toạ độ đỉnh $D$ và tính diện tích hình chữ nhật $ABCD$.

<details>
<summary>Đáp án</summary>

Đỉnh $D$ có hoành độ bằng $x_A = 1$ và tung độ bằng $y_C = 4$, nên $D(1; 4)$.
Chiều dài $AB = 5 - 1 = 4$, chiều rộng $BC = 4 - 1 = 3$. Diện tích $ABCD$ bằng $4 \cdot 3 = 12$ (đơn vị diện tích).

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Cặp $(x; y)$ luôn viết **hoành độ $x$ trước, tung độ $y$ sau**.
- $M(x_0; y_0)$ thuộc đồ thị $y = f(x) \iff y_0 = f(x_0)$.
</div>
