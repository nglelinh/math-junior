---
layout: post
title: "Đường thẳng và mặt phẳng song song"
chapter: '48'
order: 3
lang: vi
categories:
- chapter48
lesson_type: required
excerpt: "Ba vị trí tương đối giữa đường thẳng và mặt phẳng, điều kiện để đường thẳng song song mặt phẳng và tính chất tìm giao tuyến."
---

Thanh xà ngang trên khung thành song song với mặt sân cỏ, dù không cắt mặt sân ở bất kì điểm nào. Để chứng minh một đường thẳng $d$ song song với cả một mặt phẳng $(P)$ rộng lớn, ta chỉ cần tìm đúng **một đường thẳng** nằm trong $(P)$ mà song song với $d$!

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- nhận biết $3$ vị trí tương đối giữa đường thẳng và mặt phẳng (nằm trong, cắt nhau, song song);
- chứng minh đường thẳng song song với mặt phẳng bằng dấu hiệu $d \not\subset (P), d' \subset (P), d \parallel d'$;
- vận dụng tính chất chiều ngược lại để tìm giao tuyến của mặt phẳng phụ chứa $d$ với $(P)$.

</div>

## Điều kiện và tính chất

<div class="textbook-theorem" markdown="1">
**Định lí 1 (Dấu hiệu đường thẳng song song mặt phẳng).** Nếu đường thẳng $d$ không nằm trong mặt phẳng $(P)$ và $d$ **song song** với một đường thẳng $d'$ nằm trong $(P)$ thì $d$ **song song** với $(P)$ ($d \parallel (P)$).
</div>

<div class="textbook-theorem" markdown="1">
**Định lí 2 (Tính chất ngược — tìm giao tuyến).** Cho đường thẳng $a \parallel (P)$. Nếu mặt phẳng $(Q)$ chứa $a$ và cắt $(P)$ theo giao tuyến $b$ thì **$b \parallel a$**.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Cho tứ diện $ABCD$, gọi $M, N$ lần lượt là trung điểm của $AB$ và $AC$. Chứng minh $MN \parallel (BCD)$.

- Trong $\triangle ABC$, $MN$ là đường trung bình $\implies MN \parallel BC$.
- Ta có $MN \not\subset (BCD)$, $BC \subset (BCD)$ và $MN \parallel BC$.
- Vậy $MN \parallel (BCD)$.
</div>

## Bài tập

**Bài tập 1 (Nhận biết).** Cho hình chóp $S.ABCD$ có đáy $ABCD$ là hình bình hành. Đường thẳng $AD$ song song với mặt phẳng nào chứa cạnh bên $SB, SC$?

<details>
<summary>Đáp án</summary>

Vì $AD \parallel BC$ và $BC \subset (SBC)$, $AD \not\subset (SBC)$, nên **$AD \parallel (SBC)$**.

</details>

**Bài tập 2 (Thông hiểu).** Cho hình chóp $S.ABCD$ đáy hình bình hành $ABCD$, tâm $O$. Gọi $M$ là trung điểm $SC$. Chứng minh $SA \parallel (MBD)$.

<details>
<summary>Đáp án</summary>

Trong $\triangle SAC$, $O$ là trung điểm $AC$ và $M$ là trung điểm $SC$, nên $OM$ là đường trung bình $\implies OM \parallel SA$.
Vì $OM \subset (MBD)$ và $SA \not\subset (MBD)$ nên $SA \parallel (MBD)$.

</details>

**Bài tập 3 (Vận dụng).** Cho tứ diện $ABCD$. Mặt phẳng $(P)$ qua trung điểm $M$ của $AB$ và song song với cả $AC$ và $BD$, cắt $BC, CD, DA$ lần lượt tại $N, P, Q$. Tứ giác $MNPQ$ là hình gì?

<details>
<summary>Đáp án</summary>

- Vì $AC \parallel (P)$ nên giao tuyến của $(ABC)$ và $(P)$ là $MN \parallel AC$; tương tự giao tuyến của $(ADC)$ và $(P)$ là $PQ \parallel AC \implies MN \parallel PQ$.
- Tương tự $BD \parallel (P)$ nên $MQ \parallel BD$ và $NP \parallel BD \implies MQ \parallel NP$.
Vậy tứ giác $MNPQ$ là **hình bình hành** (thực chất là hình bình hành với các đỉnh là trung điểm các cạnh!).

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Chứng minh $d \parallel (P)$: tìm $d' \subset (P)$ sao cho $d \parallel d'$.
- Dùng $a \parallel (P)$ để tìm giao tuyến của $(Q) \supset a$ với $(P)$: giao tuyến luôn song song với $a$.
</div>
