---
layout: post
title: "Hệ trục toạ độ trong không gian Oxyz"
chapter: '54'
order: 2
lang: vi
categories:
- chapter54
lesson_type: required
excerpt: "Hệ trục toạ độ vuông góc Oxyz, ba vector đơn vị i, j, k, cách xác định toạ độ điểm và vector trong không gian."
---

Để xác định vị trí một chiếc flycam đang bay giữa trời, ngoài kinh độ ($x$) và vĩ độ ($y$), ta cần thêm **độ cao** ($z$). Gắn ba trục số đôi một vuông góc $Ox, Oy, Oz$ cắt nhau tại gốc $O(0; 0; 0)$, ta có **hệ trục toạ độ $Oxyz$** biến toàn bộ hình học không gian thành những bộ ba số gọn gàng!

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- nhận biết hệ trục toạ độ $Oxyz$ và ba vector đơn vị $\vec{i}, \vec{j}, \vec{k}$;
- xác định toạ độ của một điểm $M(x; y; z)$ và toạ độ của một vector $\vec{u} = (a; b; c)$;
- tìm hình chiếu vuông góc của điểm $M(x_0; y_0; z_0)$ lên các trục và các mặt phẳng toạ độ.

</div>

## Toạ độ điểm và toạ độ vector trong $Oxyz$

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Toạ độ trong $Oxyz$).** Trên ba trục đôi một vuông góc $Ox, Oy, Oz$, lấy ba vector đơn vị $\vec{i}, \vec{j}, \vec{k}$ ($\lvert \vec{i} \rvert = \lvert \vec{j} \rvert = \lvert \vec{k} \rvert = 1$):
- Điểm $M$ có toạ độ $(x; y; z)$ $\iff \overrightarrow{OM} = x\vec{i} + y\vec{j} + z\vec{k}$.
- Vector $\vec{u}$ có toạ độ $(a; b; c)$ $\iff \vec{u} = a\vec{i} + b\vec{j} + c\vec{k}$.
</div>

**Quy tắc tìm hình chiếu cực nhanh:** Chiếu điểm $M(x_0; y_0; z_0)$ lên đâu thì **giữ nguyên thành phần đó**, các thành phần khuyết cho bằng $0$!
- Chiếu lên $Ox$: $(x_0; 0; 0)$; lên $Oy$: $(0; y_0; 0)$; lên $Oz$: $(0; 0; z_0)$.
- Chiếu lên $(Oxy)$: $(x_0; y_0; 0)$; lên $(Oyz)$: $(0; y_0; z_0)$; lên $(Oxz)$: $(x_0; 0; z_0)$.

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Cho $\vec{u} = 2\vec{i} - 3\vec{k} + \vec{j}$ (chú ý thứ tự $\vec{i}, \vec{j}, \vec{k}$!). Khi đó $\vec{u} = (2; 1; -3)$.
Hình chiếu của điểm $A(3; -4; 5)$ lên mặt phẳng $(Oxz)$ là $A'(3; 0; 5)$.
</div>


## Minh hoạ tương tác

{% include interactive-frame.html path="interactives/chapter54/vector-3d-sum.html" title="Minh hoạ: Quy tắc hình hộp Vectơ trong Oxyz" description="Thay đổi toạ độ (x; y; z) để quan sát vectơ tổng OM trong không gian 3D xoay mượt." height="450px" %}

## Bài tập

**Bài tập 1 (Nhận biết).** Tìm toạ độ của các vector $\vec{a} = -\vec{i} + 4\vec{k}$ và $\overrightarrow{OM}$ biết $M(0; -2; 7)$.

<details>
<summary>Đáp án</summary>

$\vec{a} = (-1; 0; 4)$ (khuyết $\vec{j}$ nên tung độ bằng $0$); $\overrightarrow{OM} = (0; -2; 7)$.

</details>

**Bài tập 2 (Thông hiểu).** Tìm toạ độ điểm $M'$ đối xứng với $M(2; -3; 5)$ qua mặt phẳng $(Oxy)$ và qua trục $Oz$.

<details>
<summary>Đáp án</summary>

- Đối xứng qua $(Oxy)$: giữ $x, y$, đổi dấu $z \implies (2; -3; -5)$.
- Đối xứng qua trục $Oz$: giữ $z$, đổi dấu $x, y \implies (-2; 3; 5)$.

</details>

**Bài tập 3 (Vận dụng).** Một hình hộp chữ nhật $OABC.O'A'B'C'$ đặt vào hệ trục $Oxyz$ sao cho $O(0;0;0)$, $A(3;0;0)$, $C(0;4;0)$, $O'(0;0;5)$. Tìm toạ độ đỉnh $B'$.

<details>
<summary>Đáp án</summary>

Ta có $\overrightarrow{OB'} = \overrightarrow{OA} + \overrightarrow{OC} + \overrightarrow{OO'} = (3; 4; 5)$, nên $B'(3; 4; 5)$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Luôn sắp xếp đúng thứ tự $(\vec{i}; \vec{j}; \vec{k}) \leftrightarrow (x; y; z)$.
- Chiếu lên trục/mặt phẳng nào thì **giữ nguyên** toạ độ cùng tên, thành phần còn lại bằng $0$.
</div>
