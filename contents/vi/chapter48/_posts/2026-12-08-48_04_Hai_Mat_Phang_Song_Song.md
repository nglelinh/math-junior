---
layout: post
title: "Hai mặt phẳng song song và định lí Thalès trong không gian"
chapter: '48'
order: 4
lang: vi
categories:
- chapter48
lesson_type: required
excerpt: "Điều kiện hai mặt phẳng song song, tính chất giao tuyến song song, định lí Thalès trong không gian, hình lăng trụ và hình hộp."
---

Sàn nhà và trần nhà là hai mặt phẳng song song nhau: chúng không có điểm chung nào. Nếu một bức tường phẳng thứ ba cắt cả sàn nhà và trần nhà, hai đường mép tường (hai giao tuyến) chắc chắn song song với nhau. Đó chính là tính chất nền tảng của **hai mặt phẳng song song** và **định lí Thalès trong không gian**.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- chứng minh hai mặt phẳng song song (chứa **hai đường thẳng cắt nhau** cùng song song với mặt phẳng kia);
- tìm giao tuyến song song khi một mặt phẳng thứ ba cắt hai mặt phẳng song song;
- áp dụng **định lí Thalès trong không gian** và nhận biết hình lăng trụ, hình hộp.

</div>

## Hai mặt phẳng song song và định lí Thalès

<div class="textbook-theorem" markdown="1">
**Định lí 1 (Dấu hiệu hai mặt phẳng song song).** Nếu mặt phẳng $(P)$ chứa **hai đường thẳng cắt nhau** $a, b$ và cả $a, b$ đều song song với mặt phẳng $(Q)$ thì $(P) \parallel (Q)$.
</div>

<div class="textbook-theorem" markdown="1">
**Định lí 2 (Giao tuyến song song & Thalès trong không gian).**
1. Cho hai mặt phẳng song song $(P) \parallel (Q)$. Nếu mặt phẳng $(R)$ cắt $(P)$ và $(Q)$ lần lượt theo hai giao tuyến $a$ và $b$ thì **$a \parallel b$**.
2. **Định lí Thalès trong không gian:** Ba mặt phẳng đôi một song song chắn trên hai cát tuyến bất kì những đoạn thẳng tương ứng tỉ lệ:
   $$\dfrac{AB}{A'B'} = \dfrac{BC}{B'C'} = \dfrac{AC}{A'C'}.$$
</div>

- **Hình lăng trụ:** có hai đáy là hai đa giác bằng nhau nằm trên hai mặt phẳng song song, các cạnh bên song song và bằng nhau.
- **Hình hộp:** là hình lăng trụ có đáy là hình bình hành (các cặp mặt đối song song và bằng nhau).

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Cho hình chóp $S.ABCD$ có đáy $ABCD$ là hình bình hành tâm $O$. Gọi $M, N$ lần lượt là trung điểm của $SA$ và $SD$. Chứng minh $(OMN) \parallel (SBC)$.

- Trong $\triangle SAC$: $OM$ là đường trung bình $\implies OM \parallel SC \implies OM \parallel (SBC)$.
- Trong $\triangle SAD$: $MN$ là đường trung bình $\implies MN \parallel AD \parallel BC \implies MN \parallel (SBC)$.
- Trong $(OMN)$, $OM$ và $MN$ cắt nhau tại $M$ và cùng song song với $(SBC)$. Vậy $(OMN) \parallel (SBC)$.
</div>

## Bài tập

**Bài tập 1 (Nhận biết).** Cho hai mặt phẳng $(P) \parallel (Q)$. Đường thẳng $a$ nằm trong $(P)$, khẳng định nào đúng: $a \parallel (Q)$ hay $a$ cắt $(Q)$?

<details>
<summary>Đáp án</summary>

Vì $(P) \parallel (Q)$ không có điểm chung nên mọi đường thẳng $a \subset (P)$ đều không có điểm chung với $(Q)$, tức **$a \parallel (Q)$**.

</details>

**Bài tập 2 (Thông hiểu).** Một hình lăng trụ ngũ giác (đáy là ngũ giác) có bao nhiêu mặt, bao nhiêu cạnh và bao nhiêu đỉnh?

<details>
<summary>Đáp án</summary>

Có $7$ mặt ($2$ đáy ngũ giác + $5$ mặt bên bình hành), $15$ cạnh và $10$ đỉnh.

</details>

**Bài tập 3 (Vận dụng).** Ba mặt phẳng song song $(P) \parallel (Q) \parallel (R)$ chắn trên đường thẳng $d_1$ các điểm $A, B, C$ và trên $d_2$ các điểm $A', B', C'$. Biết $AB = 4\text{ cm}, BC = 6\text{ cm}$ và $A'C' = 15\text{ cm}$. Tính độ dài $A'B'$ và $B'C'$.

<details>
<summary>Đáp án</summary>

Theo định lí Thalès trong không gian: $\dfrac{A'B'}{AB} = \dfrac{B'C'}{BC} = \dfrac{A'C'}{AC}$.
Ta có $AC = 4 + 6 = 10\text{ cm} \implies \dfrac{A'C'}{AC} = \dfrac{15}{10} = 1{,}5$.
Suy ra $A'B' = 4 \cdot 1{,}5 = 6\text{ cm}$ và $B'C' = 6 \cdot 1{,}5 = 9\text{ cm}$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Chứng minh $(P) \parallel (Q)$: tìm **2 đường cắt nhau** trong $(P)$ cùng song song với $(Q)$.
- $(P) \parallel (Q)$ bị $(R)$ cắt $\implies$ $2$ giao tuyến song song nhau.
</div>
