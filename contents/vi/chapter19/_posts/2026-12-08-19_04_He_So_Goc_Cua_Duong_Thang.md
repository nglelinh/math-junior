---
layout: post
title: "Hệ số góc của đường thẳng"
chapter: '19'
order: 4
lang: vi
categories:
- chapter19
lesson_type: required
excerpt: "Ý nghĩa hệ số góc a của đường thẳng y = ax + b, điều kiện để hai đường thẳng song song, trùng nhau và cắt nhau."
---

Trên đường thẳng $y = ax + b$, mỗi khi $x$ tăng thêm $1$ đơn vị thì $y$ thay đổi đúng $a$ đơn vị — con số $a$ đo chính xác độ dốc lên hay dốc xuống của đường thẳng, nên được gọi là **hệ số góc**. Hai con đường có cùng độ dốc (cùng hệ số góc $a$) thì chắc chắn song song hoặc trùng nhau!

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- hiểu ý nghĩa hình học của **hệ số góc $a$** ($a > 0$ đường đi lên, $a < 0$ đường đi xuống);
- nhận biết ngay hai đường thẳng **song song**, **trùng nhau** hay **cắt nhau** dựa vào $a$ và $b$;
- tìm phương trình đường thẳng đi qua một điểm và song song với đường thẳng cho trước.

</div>

## Hệ số góc và vị trí tương đối của hai đường thẳng

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Hệ số góc).** Trong phương trình đường thẳng $y = ax + b$ ($a \neq 0$), hệ số $a$ được gọi là **hệ số góc** của đường thẳng đó.
- Khi $a > 0$, đường thẳng đi lên từ trái sang phải (tạo góc **nhọn** với chiều dương trục $Ox$).
- Khi $a < 0$, đường thẳng đi xuống từ trái sang phải (tạo góc **tù** với chiều dương trục $Ox$).
</div>

<div class="textbook-theorem" markdown="1">
**Tính chất 1 (Vị trí tương đối).** Cho hai đường thẳng $d: y = ax + b$ ($a \neq 0$) và $d': y = a'x + b'$ ($a' \neq 0$):
- $d \parallel d' \iff a = a'$ và $b \neq b'$.
- $d \equiv d'$ (trùng nhau) $\iff a = a'$ và $b = b'$.
- $d$ **cắt** $d' \iff a \neq a'$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Viết phương trình đường thẳng $d$ biết $d$ song song với đường thẳng $y = 3x - 2$ và đi qua điểm $A(1; 5)$.

- Vì $d \parallel (y = 3x - 2)$ nên $d$ có dạng $y = 3x + b$ ($b \neq -2$).
- Vì $d$ đi qua $A(1; 5)$ nên $5 = 3 \cdot 1 + b \implies b = 2$ (thoả mãn $2 \neq -2$).
- Vậy phương trình đường thẳng $d$ là $y = 3x + 2$.
</div>

## Minh hoạ: Thay đổi hệ số góc $a$ và tung độ gốc $b$

Hãy kéo hai thanh trượt $a$ và $b$ để quan sát đường thẳng xoay quanh giao điểm $(0; b)$ khi $a$ đổi, và tịnh tiến lên xuống song song khi $b$ đổi:

{% include interactive-frame.html path="interactives/chapter19/line-slope.html" title="Minh hoạ: Hệ số góc của đường thẳng" description="Điều chỉnh hệ số góc a và tung độ gốc b của y = ax + b." height="330px" %}

## Bài tập

**Bài tập 1 (Nhận biết).** Cho ba đường thẳng $d_1: y = 2x + 1$, $d_2: y = 2x - 3$, $d_3: y = -x + 1$. Cặp đường thẳng nào song song với nhau, cặp nào cắt nhau?

<details>
<summary>Đáp án</summary>

- $d_1 \parallel d_2$ (cùng $a = 2$ và $1 \neq -3$).
- $d_3$ cắt cả $d_1$ và $d_2$ (vì $-1 \neq 2$).

</details>

**Bài tập 2 (Thông hiểu).** Tìm toạ độ giao điểm của hai đường thẳng $y = 2x - 1$ và $y = -x + 5$.

<details>
<summary>Đáp án</summary>

Hoành độ giao điểm là nghiệm của $2x - 1 = -x + 5 \implies 3x = 6 \implies x = 2$.
Thay $x = 2$ vào một trong hai phương trình: $y = 2 \cdot 2 - 1 = 3$.
Vậy giao điểm là $I(2; 3)$.

</details>

**Bài tập 3 (Vận dụng).** Tìm $m$ để hai đường thẳng $y = (m + 1)x + 2$ ($m \neq -1$) và $y = 3x + m$ song song với nhau.

<details>
<summary>Đáp án</summary>

Để hai đường thẳng song song: $\begin{cases} m + 1 = 3 \\ 2 \neq m \end{cases} \iff \begin{cases} m = 2 \\ m \neq 2 \end{cases}$ (vô lí!).
Vậy **không có giá trị $m$ nào** để hai đường thẳng đó song song (khi $m = 2$, chúng trùng nhau!).

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Hệ số góc $a$ quyết định độ dốc của đường thẳng ($a > 0$ đi lên, $a < 0$ đi xuống).
- Cùng $a$ khác $b \implies$ song song; khác $a \implies$ cắt nhau.
- Ở lớp 11–12 (và khoá Giải tích), hệ số góc của tiếp tuyến chính là **đạo hàm** của hàm số tại tiếp điểm.
</div>
