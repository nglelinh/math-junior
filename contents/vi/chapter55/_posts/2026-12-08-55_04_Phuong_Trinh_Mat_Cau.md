---
layout: post
title: "Phương trình mặt cầu"
chapter: '55'
order: 4
lang: vi
categories:
- chapter55
lesson_type: required
excerpt: "Phương trình chính tắc và khai triển của mặt cầu tâm I(a; b; c) bán kính R trong Oxyz, cùng ứng dụng định vị vùng phủ sóng."
---

Một trạm phát sóng Wi-Fi hoặc một vệ tinh GPS phủ sóng đều ra mọi hướng trong không gian tạo thành một **mặt cầu** tâm $I(a; b; c)$ bán kính $R$. Tương tự phương trình đường tròn $2$D, ta chỉ cần thêm bình phương toạ độ thứ ba $(z - c)^2$ để có ngay **phương trình mặt cầu** trong $Oxyz$!

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- viết **phương trình mặt cầu** tâm $I(a; b; c)$, bán kính $R$;
- tìm tâm và bán kính từ phương trình khai triển $x^2 + y^2 + z^2 - 2ax - 2by - 2cz + d = 0$;
- xác định mặt phẳng tiếp xúc mặt cầu ($d(I, (P)) = R$) hoặc cắt mặt cầu theo một đường tròn.

</div>

## Phương trình mặt cầu trong $Oxyz$

<div class="textbook-theorem" markdown="1">
**Định lí 1 (Phương trình mặt cầu).**
1. Mặt cầu $(S)$ tâm $I(a; b; c)$, bán kính $R$ có phương trình:
   $$(x - a)^2 + (y - b)^2 + (z - c)^2 = R^2.$$
2. Phương trình $x^2 + y^2 + z^2 - 2ax - 2by - 2cz + d = 0$ là phương trình mặt cầu khi và chỉ khi **$a^2 + b^2 + c^2 - d > 0$**. Khi đó tâm là $I(a; b; c)$ và bán kính $R = \sqrt{a^2 + b^2 + c^2 - d}$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Tìm tâm và bán kính mặt cầu $(S): x^2 + y^2 + z^2 - 2x + 4y - 6z - 2 = 0$.

Chia hệ số của $x, y, z$ cho $-2$: $a = 1, b = -2, c = 3$, và $d = -2$.
Tâm $I(1; -2; 3)$, bán kính $R = \sqrt{1^2 + (-2)^2 + 3^2 - (-2)} = \sqrt{1 + 4 + 9 + 2} = \sqrt{16} = 4$.
</div>

## Minh hoạ: Hệ trục $Oxyz$ và mặt cầu xoay 3D

Hãy quan sát mặt cầu tâm $I(1; 1; 1)$ bán kính $R = 1{,}2$ bị cắt bởi mặt phẳng ngang $z = 0{,}8$ trong hệ trục toạ độ $Oxyz$ xoay mượt:

{% include interactive-frame.html path="interactives/chapter55/coordinate-3d.html" title="Minh hoạ: Hệ trục Oxyz và mặt cầu 3D" description="Xoay hệ trục Oxyz để quan sát mặt cầu và đường tròn giao tuyến với mặt phẳng." height="450px" %}

## Bài tập

**Bài tập 1 (Nhận biết).** Viết phương trình mặt cầu tâm $I(2; -1; 3)$ và bán kính $R = 5$.

<details>
<summary>Đáp án</summary>

$(x - 2)^2 + (y + 1)^2 + (z - 3)^2 = 25$.

</details>

**Bài tập 2 (Thông hiểu).** Viết phương trình mặt cầu có đường kính $AB$ với $A(1; 3; -2)$ và $B(3; -1; 4)$.

<details>
<summary>Đáp án</summary>

Tâm là trung điểm $I(2; 1; 1)$.
Bán kính $R = IA = \sqrt{(1-2)^2 + (3-1)^2 + (-2-1)^2} = \sqrt{1 + 4 + 9} = \sqrt{14}$.
Phương trình: $(x - 2)^2 + (y - 1)^2 + (z - 1)^2 = 14$.

</details>

**Bài tập 3 (Vận dụng).** Một trạm thu phát sóng 5G đặt tại vị trí $I(3; -4; 2)$ (đơn vị km) có bán kính phủ sóng $5\text{ km}$. Một người dùng đứng ở vị trí $M(6; -1; 3)$ có nằm trong vùng phủ sóng của trạm đó không?

<details>
<summary>Đáp án</summary>

Khoảng cách từ $I$ đến $M$: $IM = \sqrt{(6-3)^2 + (-1+4)^2 + (3-2)^2} = \sqrt{9 + 9 + 1} = \sqrt{19} \approx 4{,}36\text{ km} < 5\text{ km}$.
Vậy người dùng **nằm trong** vùng phủ sóng!

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- $(x - a)^2 + (y - b)^2 + (z - c)^2 = R^2$.
- Khi mặt phẳng $(P)$ cắt mặt cầu $(S)$ tại khoảng cách $d < R$, bán kính đường tròn giao tuyến là $r = \sqrt{R^2 - d^2}$.
</div>
