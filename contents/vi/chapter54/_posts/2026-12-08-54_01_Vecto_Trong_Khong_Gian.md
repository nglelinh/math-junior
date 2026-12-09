---
layout: post
title: "Vector trong không gian"
chapter: '54'
order: 1
lang: vi
categories:
- chapter54
lesson_type: required
excerpt: "Phép cộng, trừ, nhân số với vector trong không gian, quy tắc hình hộp và tích vô hướng của hai vector trong không gian."
---

Mọi quy tắc cộng, trừ, nhân số và tích vô hướng của vector trong mặt phẳng $2$D đều mở rộng nguyên vẹn sang không gian $3$ chiều! Ngoài quy tắc ba điểm và hình bình hành, không gian $3$D có thêm một quy tắc cực kì mạnh mẽ là **quy tắc hình hộp** để cộng ba vector xuất phát từ cùng một đỉnh.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- áp dụng **quy tắc hình hộp** ($\overrightarrow{AB} + \overrightarrow{AD} + \overrightarrow{AA'} = \overrightarrow{AC'}$) trong không gian;
- sử dụng công thức trung điểm, trọng tâm tam giác và **trọng tâm tứ diện**;
- tính **tích vô hướng** của hai vector trong không gian và chứng minh vuông góc.

</div>

## Quy tắc hình hộp và tích vô hướng

<div class="textbook-theorem" markdown="1">
**Quy tắc 1 (Quy tắc hình hộp).** Cho hình hộp $ABCD.A'B'C'D'$. Tổng ba vector cạnh cùng xuất phát từ đỉnh $A$ bằng vector đường chéo xuất phát từ $A$:

$$\overrightarrow{AB} + \overrightarrow{AD} + \overrightarrow{AA'} = \overrightarrow{AC'}.$$
</div>

<div class="textbook-theorem" markdown="1">
**Tính chất 1 (Tích vô hướng trong không gian).**
$$\vec{u} \cdot \vec{v} = \lvert \vec{u} \rvert \cdot \lvert \vec{v} \rvert \cdot \cos(\vec{u}, \vec{v}), \qquad \vec{u} \perp \vec{v} \iff \vec{u} \cdot \vec{v} = 0.$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Cho tứ diện đều $ABCD$ cạnh $a$. Chứng minh $AB \perp CD$ bằng tích vô hướng.

Ta có: $\overrightarrow{AB} \cdot \overrightarrow{CD} = \overrightarrow{AB} \cdot (\overrightarrow{AD} - \overrightarrow{AC}) = \overrightarrow{AB}\cdot\overrightarrow{AD} - \overrightarrow{AB}\cdot\overrightarrow{AC} = a^2\cos 60^\circ - a^2\cos 60^\circ = 0$.
Vậy $AB \perp CD$.
</div>

## Bài tập

**Bài tập 1 (Nhận biết).** Cho hình lập phương $ABCD.A'B'C'D'$ cạnh $a$. Tính $\lvert \overrightarrow{AB} + \overrightarrow{AD} + \overrightarrow{AA'} \rvert$.

<details>
<summary>Đáp án</summary>

Theo quy tắc hình hộp: $\overrightarrow{AB} + \overrightarrow{AD} + \overrightarrow{AA'} = \overrightarrow{AC'}$.
Độ dài đường chéo hình lập phương cạnh $a$ là $AC' = a\sqrt{3}$.

</details>

**Bài tập 2 (Thông hiểu).** Cho hình lập phương $ABCD.A'B'C'D'$ cạnh $a$. Tính tích vô hướng $\overrightarrow{AB} \cdot \overrightarrow{AC'}$.

<details>
<summary>Đáp án</summary>

$\overrightarrow{AB} \cdot \overrightarrow{AC'} = \overrightarrow{AB} \cdot (\overrightarrow{AB} + \overrightarrow{AD} + \overrightarrow{AA'}) = \overrightarrow{AB}^2 + \overrightarrow{AB}\cdot\overrightarrow{AD} + \overrightarrow{AB}\cdot\overrightarrow{AA'} = a^2 + 0 + 0 = a^2$.

</details>

**Bài tập 3 (Vận dụng).** Cho tứ diện $ABCD$ có $G$ là trọng tâm $\triangle BCD$. Chứng minh $\overrightarrow{AB} + \overrightarrow{AC} + \overrightarrow{AD} = 3\overrightarrow{AG}$.

<details>
<summary>Đáp án</summary>

Vì $G$ là trọng tâm $\triangle BCD$ nên $\overrightarrow{GB} + \overrightarrow{GC} + \overrightarrow{GD} = \vec{0}$.
Chèn điểm $G$: $\overrightarrow{AB} + \overrightarrow{AC} + \overrightarrow{AD} = (\overrightarrow{AG} + \overrightarrow{GB}) + (\overrightarrow{AG} + \overrightarrow{GC}) + (\overrightarrow{AG} + \overrightarrow{GD}) = 3\overrightarrow{AG}$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- **Quy tắc hình hộp:** $\overrightarrow{AB} + \overrightarrow{AD} + \overrightarrow{AA'} = \overrightarrow{AC'}$.
- Để tính $\vec{u} \cdot \vec{v}$ trên hình khối, hãy phân tích $\vec{u}, \vec{v}$ theo $3$ cạnh vuông góc chung gốc!
</div>
