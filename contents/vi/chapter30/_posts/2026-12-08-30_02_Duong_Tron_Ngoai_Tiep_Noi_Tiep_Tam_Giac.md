---
layout: post
title: "Đường tròn ngoại tiếp và đường tròn nội tiếp tam giác"
chapter: '30'
order: 2
lang: vi
categories:
- chapter30
lesson_type: required
excerpt: "Cách xác định tâm và bán kính đường tròn ngoại tiếp, nội tiếp của tam giác thường, tam giác vuông và tam giác đều."
---

Mọi tam giác đều có hai đường tròn gắn bó mật thiết: một đường tròn đi qua cả ba đỉnh gọi là **đường tròn ngoại tiếp**, và một đường tròn nằm gọn bên trong tiếp xúc cả ba cạnh gọi là **đường tròn nội tiếp**.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- xác định tâm của **đường tròn ngoại tiếp** (giao điểm $3$ đường trung trực) và **đường tròn nội tiếp** (giao điểm $3$ đường phân giác);
- tính nhanh bán kính ngoại tiếp $R$ của **tam giác vuông** ($R = \dfrac{\text{cạnh huyền}}{2}$) và **tam giác đều** ($R = \dfrac{a\sqrt{3}}{3}, r = \dfrac{a\sqrt{3}}{6}$).

</div>

## Đường tròn ngoại tiếp tam giác

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Đường tròn ngoại tiếp).** Đường tròn đi qua ba đỉnh của một tam giác gọi là **đường tròn ngoại tiếp** tam giác đó (tam giác gọi là nội tiếp đường tròn).
- **Tâm** là giao điểm ba đường **trung trực** của tam giác.
- **Trường hợp đặc biệt:** Tâm đường tròn ngoại tiếp **tam giác vuông** chính là **trung điểm cạnh huyền**, và bán kính bằng **nửa cạnh huyền**.
</div>

## Đường tròn nội tiếp tam giác

<div class="textbook-definition" markdown="1">
**Định nghĩa 2 (Đường tròn nội tiếp).** Đường tròn tiếp xúc với cả ba cạnh của một tam giác gọi là **đường tròn nội tiếp** tam giác đó.
- **Tâm** là giao điểm ba đường **phân giác trong** của tam giác.
- **Bán kính $r$** chính là khoảng cách từ tâm đến mỗi cạnh.
</div>

<div class="textbook-theorem" markdown="1">
**Tính chất 1 (Tam giác đều cạnh $a$).** Với tam giác đều cạnh $a$: tâm ngoại tiếp và tâm nội tiếp **trùng nhau** (trùng luôn trọng tâm $G$), với:

$$R = \dfrac{a\sqrt{3}}{3}, \qquad r = \dfrac{a\sqrt{3}}{6} = \dfrac{R}{2}.$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Cho $\triangle ABC$ vuông tại $A$ có $AB = 6\text{ cm}, AC = 8\text{ cm}$. Tính bán kính đường tròn ngoại tiếp $R$ và nội tiếp $r$ của $\triangle ABC$.

- Cạnh huyền $BC = \sqrt{6^2 + 8^2} = 10\text{ cm} \implies R = \dfrac{BC}{2} = 5\text{ cm}$.
- Diện tích $S = \dfrac{1}{2} \cdot 6 \cdot 8 = 24\text{ cm}^2$, nửa chu vi $p = \dfrac{6 + 8 + 10}{2} = 12\text{ cm}$.
  Dùng công thức $S = p \cdot r \implies r = \dfrac{24}{12} = 2\text{ cm}$. *(Hoặc với tam giác vuông: $r = \dfrac{AB + AC - BC}{2} = \dfrac{6 + 8 - 10}{2} = 2\text{ cm}$.)*
</div>

## Bài tập

**Bài tập 1 (Nhận biết).** Tâm đường tròn ngoại tiếp của một tam giác nằm trên một cạnh của tam giác đó thì tam giác ấy là tam giác gì?

<details>
<summary>Đáp án</summary>

Là **tam giác vuông** (cạnh chứa tâm là cạnh huyền).

</details>

**Bài tập 2 (Thông hiểu).** Tính bán kính đường tròn ngoại tiếp và đường tròn nội tiếp của tam giác đều có cạnh $a = 6\text{ cm}$.

<details>
<summary>Đáp án</summary>

$R = \dfrac{6\sqrt{3}}{3} = 2\sqrt{3}\text{ cm}$; $\;r = \dfrac{6\sqrt{3}}{6} = \sqrt{3}\text{ cm}$.

</details>

**Bài tập 3 (Vận dụng).** Một mảnh đất hình tam giác có ba cạnh dài $13\text{ cm}, 14\text{ cm}, 15\text{ cm}$ (vẽ trên bản đồ) và diện tích $84\text{ cm}^2$. Tính bán kính đường tròn nội tiếp tam giác này.

<details>
<summary>Đáp án</summary>

Nửa chu vi: $p = \dfrac{13 + 14 + 15}{2} = 21\text{ cm}$.
Bán kính nội tiếp: $r = \dfrac{S}{p} = \dfrac{84}{21} = 4\text{ cm}$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- **Ngoại tiếp** $\to$ giao $3$ đường trung trực (tam giác vuông: trung điểm cạnh huyền).
- **Nội tiếp** $\to$ giao $3$ đường phân giác; công thức tính nhanh: $r = \dfrac{S}{p}$.
</div>
