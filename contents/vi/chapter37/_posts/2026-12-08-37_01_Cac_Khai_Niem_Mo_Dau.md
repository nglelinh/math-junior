---
layout: post
title: "Các khái niệm mở đầu về vector"
chapter: '37'
order: 1
lang: vi
categories:
- chapter37
lesson_type: required
excerpt: "Định nghĩa vector (đoạn thẳng có hướng), độ dài vector, hai vector cùng phương, cùng hướng, bằng nhau và vector-không."
---

Nói một chiếc máy bay đang bay với tốc độ $800\text{ km/h}$ là chưa đủ — đài kiểm soát không lưu cần biết cả **hướng bay** (từ Nam ra Bắc hay ngược lại). Đại lượng vừa có **độ lớn** vừa có **hướng** như vận tốc, lực hay độ dịch chuyển được toán học mô hình hoá bằng một mũi tên gọi là **vector**.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- nhận biết **vector**, điểm đầu, điểm cuối, **giá** và **độ dài** của vector;
- phân biệt hai vector **cùng phương**, **cùng hướng**, **ngược hướng** và **bằng nhau**;
- sử dụng vector để chứng minh hai đoạn thẳng bằng nhau và song song (hình bình hành).

</div>

## Vector và hai vector bằng nhau

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Vector).** **Vector** là một đoạn thẳng có hướng (đã chỉ rõ điểm đầu $A$ và điểm cuối $B$), kí hiệu $\overrightarrow{AB}$ (hoặc $\vec{a}, \vec{b}, \ldots$).
- Đường thẳng đi qua $A$ và $B$ gọi là **giá** của vector $\overrightarrow{AB}$.
- **Độ dài** vector $\overrightarrow{AB}$, kí hiệu $\lvert \overrightarrow{AB} \rvert$, chính là độ dài đoạn thẳng $AB$.
- **Vector-không** $\vec{0}$ có điểm đầu và điểm cuối trùng nhau ($\overrightarrow{AA}$), độ dài bằng $0$, cùng hướng với mọi vector.
</div>

<div class="textbook-definition" markdown="1">
**Định nghĩa 2 (Cùng phương, cùng hướng, bằng nhau).**
- Hai vector **cùng phương** nếu giá của chúng song song hoặc trùng nhau. Hai vector cùng phương chỉ có thể **cùng hướng** hoặc **ngược hướng**.
- Hai vector **bằng nhau** ($\vec{a} = \vec{b}$) nếu chúng **cùng hướng** và **cùng độ dài**.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Cho hình bình hành $ABCD$. Khi đó:
- $\overrightarrow{AB} = \overrightarrow{DC}$ (cùng hướng từ trái sang phải, cùng độ dài $AB = DC$).
- $\overrightarrow{AB}$ và $\overrightarrow{CD}$ có cùng độ dài nhưng **ngược hướng**, nên $\overrightarrow{AB} \neq \overrightarrow{CD}$ (chúng là hai vector **đối nhau**).
</div>

## Bài tập

**Bài tập 1 (Nhận biết).** Cho $3$ điểm phân biệt $A, B, C$. Có thể lập được bao nhiêu vector khác $\vec{0}$ có điểm đầu và điểm cuối là $2$ trong $3$ điểm đó?

<details>
<summary>Đáp án</summary>

Có $6$ vector: $\overrightarrow{AB}, \overrightarrow{BA}, \overrightarrow{AC}, \overrightarrow{CA}, \overrightarrow{BC}, \overrightarrow{CB}$.

</details>

**Bài tập 2 (Thông hiểu).** Cho hình vuông $ABCD$ cạnh $a$. Tính độ dài các vector $\overrightarrow{AB}$ và $\overrightarrow{AC}$.

<details>
<summary>Đáp án</summary>

$\lvert \overrightarrow{AB} \rvert = a$; $\;\lvert \overrightarrow{AC} \rvert = AC = a\sqrt{2}$.

</details>

**Bài tập 3 (Vận dụng).** Cho tứ giác $ABCD$. Chứng minh rằng $\overrightarrow{AB} = \overrightarrow{DC}$ khi và chỉ khi $ABCD$ là hình bình hành (giả sử $A, B, C, D$ không thẳng hàng).

<details>
<summary>Đáp án</summary>

$\overrightarrow{AB} = \overrightarrow{DC} \iff AB = DC$ và hai tia $AB, DC$ cùng hướng (tức $AB \parallel DC$ với $A, D$ cùng phía so với đường nối, không bị cắt chéo) $\iff$ tứ giác $ABCD$ có một cặp cạnh đối song song và bằng nhau $\iff ABCD$ là hình bình hành.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- **Cùng phương:** giá song song hoặc trùng nhau.
- **Bằng nhau:** cùng hướng **và** cùng độ dài.
</div>
