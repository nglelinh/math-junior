---
layout: post
title: "Phương trình mặt phẳng"
chapter: '55'
order: 1
lang: vi
categories:
- chapter55
lesson_type: required
excerpt: "Vector pháp tuyến, phương trình tổng quát Ax + By + Cz + D = 0, phương trình theo đoạn chắn và khoảng cách từ điểm đến mặt phẳng."
---

Nếu một đường thẳng trong mặt phẳng $Oxy$ được xác định bởi phương trình $Ax + By + C = 0$, thì trong không gian $Oxyz$ ta chỉ việc thêm đúng một biến $z$: **$Ax + By + Cz + D = 0$** mô tả một **mặt phẳng**! Bộ ba hệ số $(A; B; C)$ chính là vector pháp tuyến đâm vuông góc vào mặt phẳng đó.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- viết **phương trình tổng quát của mặt phẳng** khi biết $1$ điểm đi qua và $1$ vector pháp tuyến (hoặc $2$ vector chỉ phương);
- viết nhanh **phương trình mặt phẳng theo đoạn chắn** $\dfrac{x}{a} + \dfrac{y}{b} + \dfrac{z}{c} = 1$;
- tính **khoảng cách từ điểm $M_0$ đến mặt phẳng $(P)$** và xét hai mặt phẳng song song, vuông góc.

</div>

## Phương trình tổng quát và khoảng cách

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Phương trình mặt phẳng).** Mặt phẳng $(P)$ đi qua $M_0(x_0; y_0; z_0)$ và nhận $\vec{n} = (A; B; C) \neq \vec{0}$ làm **vector pháp tuyến** có phương trình:

$$A(x - x_0) + B(y - y_0) + C(z - z_0) = 0 \iff Ax + By + Cz + D = 0.$$
</div>

**Mẹo lập VTPT khi biết $3$ điểm $A, B, C$ không thẳng hàng:** Chọn $\vec{n} = [\overrightarrow{AB}, \overrightarrow{AC}]$.

<div class="textbook-theorem" markdown="1">
**Định lí 1 (Khoảng cách từ điểm đến mặt phẳng).** Khoảng cách từ điểm $M_0(x_0; y_0; z_0)$ đến mặt phẳng $(P): Ax + By + Cz + D = 0$ là:

$$d(M_0, (P)) = \dfrac{\lvert A x_0 + B y_0 + C z_0 + D \rvert}{\sqrt{A^2 + B^2 + C^2}}.$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Viết phương trình mặt phẳng $(P)$ đi qua $M(1; -2; 3)$ và song song với $(Q): 2x - y + 2z - 5 = 0$, sau đó tính $d(O, (P))$.

- Vì $(P) \parallel (Q)$ nên $(P)$ nhận $\vec{n} = (2; -1; 2)$ làm VTPT:
  $2(x - 1) - 1(y + 2) + 2(z - 3) = 0 \iff 2x - y + 2z - 10 = 0$.
- Khoảng cách từ $O(0; 0; 0)$ đến $(P)$: $d(O, (P)) = \dfrac{\lvert -10 \rvert}{\sqrt{2^2 + (-1)^2 + 2^2}} = \dfrac{10}{3}$.
</div>

## Bài tập

**Bài tập 1 (Nhận biết).** Chỉ ra một vector pháp tuyến của mặt phẳng $(P): 3x - 4z + 5 = 0$.

<details>
<summary>Đáp án</summary>

$\vec{n} = (3; 0; -4)$ (khuyết biến $y$ nên thành phần thứ hai bằng $0$).

</details>

**Bài tập 2 (Thông hiểu).** Viết phương trình mặt phẳng đi qua ba điểm $A(2; 0; 0)$, $B(0; -3; 0)$, $C(0; 0; 4)$.

<details>
<summary>Đáp án</summary>

Dùng phương trình đoạn chắn: $\dfrac{x}{2} + \dfrac{y}{-3} + \dfrac{z}{4} = 1 \iff 6x - 4y + 3z - 12 = 0$.

</details>

**Bài tập 3 (Vận dụng).** Viết phương trình mặt phẳng trung trực của đoạn $AB$ với $A(1; 2; -1)$ và $B(3; 0; 5)$.

<details>
<summary>Đáp án</summary>

Trung điểm của $AB$ là $I(2; 1; 2)$. VTPT là $\overrightarrow{AB} = (2; -2; 6)$, rút gọn $\vec{n} = (1; -1; 3)$.
Phương trình: $1(x - 2) - 1(y - 1) + 3(z - 2) = 0 \iff x - y + 3z - 7 = 0$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Mặt phẳng $Ax + By + Cz + D = 0$ có VTPT $\vec{n} = (A; B; C)$.
- Khoảng cách: $d(M_0, (P)) = \dfrac{\lvert A x_0 + B y_0 + C z_0 + D \rvert}{\sqrt{A^2 + B^2 + C^2}}$.
</div>
