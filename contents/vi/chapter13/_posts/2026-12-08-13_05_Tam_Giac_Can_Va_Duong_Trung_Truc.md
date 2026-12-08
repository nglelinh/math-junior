---
layout: post
title: "Tam giác cân và đường trung trực của đoạn thẳng"
chapter: '13'
order: 5
lang: vi
categories:
- chapter13
lesson_type: required
excerpt: "Tính chất và dấu hiệu nhận biết tam giác cân, tam giác đều; định nghĩa và tính chất đường trung trực của một đoạn thẳng."
---

Mái nhà chữ A hay tháp Eiffel đều mang hình dáng **tam giác cân** — hai cạnh bên bằng nhau tạo nên sự đối xứng vững chãi. Và đường thẳng đứng chia đôi đáy mái nhà một góc $90^\circ$ chính là **đường trung trực** của cạnh đáy.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- nắm vững định nghĩa, tính chất góc ở đáy và dấu hiệu nhận biết tam giác cân, tam giác đều;
- tính các góc của tam giác cân khi biết góc ở đỉnh hoặc một góc ở đáy;
- hiểu định nghĩa và tính chất cách đều hai đầu mút của **đường trung trực**.

</div>

## Tam giác cân và tam giác đều

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Tam giác cân).** **Tam giác cân** là tam giác có **hai cạnh bằng nhau**. Hai cạnh bằng nhau gọi là **hai cạnh bên**, cạnh còn lại gọi là **cạnh đáy**, góc đối diện cạnh đáy là **góc ở đỉnh**, hai góc kề cạnh đáy là **hai góc ở đáy**.
</div>

<div class="textbook-theorem" markdown="1">
**Tính chất 1 (Tam giác cân).**
- Trong một tam giác cân, **hai góc ở đáy bằng nhau**.
- Ngược lại, nếu một tam giác có **hai góc bằng nhau** thì tam giác đó là tam giác cân.
</div>

**Hệ quả cho tam giác đều:** Tam giác đều là tam giác có $3$ cạnh bằng nhau, cũng là tam giác có $3$ góc bằng $60^\circ$. Một tam giác cân có một góc bằng $60^\circ$ (ở đỉnh hoặc ở đáy) thì trở thành tam giác đều!

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Cho $\triangle ABC$ cân tại $A$ biết $\widehat{A} = 50^\circ$. Tính $\widehat{B}$ và $\widehat{C}$.

Vì $\triangle ABC$ cân tại $A$ nên $\widehat{B} = \widehat{C}$.
Ta có $\widehat{B} + \widehat{C} = 180^\circ - \widehat{A} = 130^\circ \implies \widehat{B} = \widehat{C} = 65^\circ$.
</div>

## Đường trung trực của đoạn thẳng

<div class="textbook-definition" markdown="1">
**Định nghĩa 2 (Đường trung trực).** Đường thẳng **vuông góc** với một đoạn thẳng tại **trung điểm** của nó gọi là **đường trung trực** của đoạn thẳng ấy.
</div>

<div class="textbook-theorem" markdown="1">
**Tính chất 2 (Tính chất đường trung trực).**
- Điểm nằm trên đường trung trực của một đoạn thẳng thì **cách đều hai mút** của đoạn thẳng đó ($MA = MB$).
- Ngược lại, điểm cách đều hai mút của một đoạn thẳng thì **nằm trên đường trung trực** của đoạn thẳng đó.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2.** Muốn đặt một trạm phát Wi-Fi trên hành lang thẳng $d$ sao cho khoảng cách tới hai phòng học $A$ và $B$ bằng nhau, ta chỉ cần dựng **đường trung trực** của đoạn $AB$ rồi lấy giao điểm của nó với hành lang $d$!
</div>

## Bài tập

**Bài tập 1 (Nhận biết).** Cho $\triangle MNP$ cân tại $M$, biết $\widehat{N} = 70^\circ$. Tính góc ở đỉnh $\widehat{M}$.

<details>
<summary>Đáp án</summary>

Vì $\triangle MNP$ cân tại $M$ nên $\widehat{P} = \widehat{N} = 70^\circ$.
Suy ra $\widehat{M} = 180^\circ - (70^\circ + 70^\circ) = 40^\circ$.

</details>

**Bài tập 2 (Thông hiểu).** Một tam giác vuông cân có góc ở đỉnh bằng $90^\circ$. Tính hai góc nhọn ở đáy.

<details>
<summary>Đáp án</summary>

Hai góc ở đáy bằng nhau và có tổng bằng $90^\circ$, nên mỗi góc bằng $45^\circ$.

</details>

**Bài tập 3 (Vận dụng).** Cho $\triangle ABC$ cân tại $A$, $M$ là trung điểm của $BC$. Chứng minh $AM$ là đường trung trực của $BC$ và là tia phân giác của $\widehat{BAC}$.

<details>
<summary>Đáp án</summary>

Vì $AB = AC$ nên điểm $A$ cách đều $B$ và $C$, suy ra $A$ nằm trên đường trung trực của $BC$.
Mà $M$ là trung điểm $BC$ nên đường thẳng $AM$ chính là đường trung trực của $BC$ (do đó $AM \perp BC$).
Hơn nữa $\triangle ABM = \triangle ACM$ (c.c.c) $\implies \widehat{BAM} = \widehat{CAM}$, vậy $AM$ là tia phân giác của $\widehat{BAC}$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Tam giác cân $\iff$ $2$ cạnh bằng nhau $\iff$ $2$ góc ở đáy bằng nhau.
- Đường trung trực của $AB$: đi qua trung điểm của $AB$ và vuông góc với $AB$. Mọi điểm trên đó đều cách đều $A$ và $B$.
</div>
