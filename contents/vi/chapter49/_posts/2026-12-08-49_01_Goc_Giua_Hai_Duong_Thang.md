---
layout: post
title: "Góc giữa hai đường thẳng trong không gian"
chapter: '49'
order: 1
lang: vi
categories:
- chapter49
lesson_type: required
excerpt: "Định nghĩa góc giữa hai đường thẳng chéo nhau trong không gian (từ 0° đến 90°) và cách tính bằng tịnh tiến hoặc tích vô hướng."
---

Hai đường thẳng chéo nhau không cắt nhau thì làm sao đo góc giữa chúng? Rất đơn giản: từ một điểm $O$ bất kì (thường chọn ngay một đỉnh có sẵn trên hình), ta kẻ hai đường thẳng lần lượt song song với hai đường đã cho — góc nhọn hoặc vuông tạo thành chính là **góc giữa hai đường thẳng trong không gian**!

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- xác định đúng **góc giữa hai đường thẳng** $a$ và $b$ ($0^\circ \le (a, b) \le 90^\circ$);
- chứng minh **hai đường thẳng vuông góc** trong không gian (kể cả khi chúng chéo nhau);
- tính góc giữa hai đường thẳng bằng định lí cosin hoặc tích vô hướng.

</div>

## Góc giữa hai đường thẳng

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Góc giữa hai đường thẳng).** Góc giữa hai đường thẳng $a$ và $b$ trong không gian, kí hiệu $(a, b)$, là góc giữa hai đường thẳng $a'$ và $b'$ cùng đi qua một điểm $O$ và lần lượt song song (hoặc trùng) với $a$ và $b$.
- Luôn có **$0^\circ \le (a, b) \le 90^\circ$** (lấy góc nhọn hoặc góc vuông!).
- Nếu $(a, b) = 90^\circ$, ta nói $a$ và $b$ **vuông góc** với nhau ($a \perp b$).
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Cho hình lập phương $ABCD.A'B'C'D'$. Tính góc giữa hai đường thẳng chéo nhau $AB$ và $B'C'$, và góc giữa $AC$ và $B'D'$.

- Vì $B'C' \parallel BC$, nên $(AB, B'C') = (AB, BC) = \widehat{ABC} = 90^\circ$. Vậy $AB \perp B'C'$!
- Vì $B'D' \parallel BD$, nên $(AC, B'D') = (AC, BD) = 90^\circ$ (hai đường chéo hình vuông vuông góc).
</div>

## Bài tập

**Bài tập 1 (Nhận biết).** Cho hình lập phương $ABCD.A'B'C'D'$. Tính góc giữa hai đường thẳng $AA'$ và $C'D'$.

<details>
<summary>Đáp án</summary>

Vì $C'D' \parallel CD$ (hoặc $A'B'$), nên $(AA', C'D') = (AA', A'B') = 90^\circ$.

</details>

**Bài tập 2 (Thông hiểu).** Cho hình lập phương $ABCD.A'B'C'D'$. Tính góc giữa hai đường thẳng $AC$ và $A'D$.

<details>
<summary>Đáp án</summary>

Vì $A'D \parallel B'C$, nên $(AC, A'D) = (AC, B'C) = \widehat{ACB'}$.
Trong $\triangle ACB'$, cả ba cạnh $AC, CB', AB'$ đều là đường chéo các mặt hình vuông bằng nhau nên $\triangle ACB'$ là **tam giác đều** $\implies \widehat{ACB'} = 60^\circ$. Vậy góc cần tìm là $60^\circ$.

</details>

**Bài tập 3 (Vận dụng).** Cho tứ diện đều $ABCD$ cạnh $a$. Gọi $M, N$ lần lượt là trung điểm của $AB$ và $CD$. Tính góc giữa hai đường thẳng $MN$ và $BC$ (hoặc chứng minh $AB \perp CD$).

<details>
<summary>Đáp án</summary>

Chứng minh $AB \perp CD$: Gọi $N$ là trung điểm $CD$. Vì $\triangle ACD$ và $\triangle BCD$ đều nên $AN \perp CD$ và $BN \perp CD$.
Mặt khác $\overrightarrow{AB} \cdot \overrightarrow{CD} = (\overrightarrow{AC} + \overrightarrow{CB}) \cdot \overrightarrow{CD} = \overrightarrow{AC}\cdot\overrightarrow{CD} + \overrightarrow{CB}\cdot\overrightarrow{CD} = -a^2\cos 60^\circ + a^2\cos 60^\circ = 0 \implies AB \perp CD$ (góc $90^\circ$).

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Muốn tính $(a, b)$: chọn đường thẳng song song với $a$ (hoặc $b$) để đưa về **cùng cắt nhau tại một đỉnh**, rồi lấy góc nhọn/vuông ($0^\circ \le \alpha \le 90^\circ$).
</div>
