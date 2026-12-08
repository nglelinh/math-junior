---
layout: post
title: "Hệ thức giữa cạnh và góc trong tam giác vuông"
chapter: '28'
order: 2
lang: vi
categories:
- chapter28
lesson_type: required
excerpt: "Công thức tính cạnh góc vuông qua cạnh huyền và cạnh góc vuông còn lại; bài toán giải tam giác vuông."
---

Khi đã biết định nghĩa $\sin, \cos, \tan, \cot$, chỉ cần biết một cạnh và một góc nhọn của tam giác vuông (hoặc hai cạnh), ta có thể tìm ra **toàn bộ các cạnh và các góc còn lại** — phép tính đó gọi là **giải tam giác vuông**.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- viết và áp dụng đúng $4$ hệ thức liên hệ giữa cạnh và góc trong tam giác vuông;
- giải tam giác vuông khi biết $2$ cạnh hoặc $1$ cạnh và $1$ góc nhọn;
- dùng máy tính cầm tay để tìm góc nhọn khi biết giá trị lượng giác.

</div>

## Hệ thức giữa cạnh và góc

<div class="textbook-theorem" markdown="1">
**Định lí 1.** Trong một tam giác vuông ($\triangle ABC$ vuông tại $A$, cạnh huyền $a$, hai cạnh góc vuông $b = AC, c = AB$):
1. Mỗi **cạnh góc vuông** bằng cạnh huyền nhân $\sin$ góc đối hoặc nhân $\cos$ góc kề:
   $$b = a \sin B = a \cos C, \qquad c = a \sin C = a \cos B.$$
2. Mỗi **cạnh góc vuông** bằng cạnh góc vuông kia nhân $\tan$ góc đối hoặc nhân $\cot$ góc kề:
   $$b = c \tan B = c \cot C, \qquad c = b \tan C = b \cot B.$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Giải tam giác vuông).** Cho $\triangle ABC$ vuông tại $A$ biết cạnh huyền $BC = 10\text{ cm}$ và $\widehat{B} = 30^\circ$. Tính $\widehat{C}$, $AB$ và $AC$.

- $\widehat{C} = 90^\circ - 30^\circ = 60^\circ$.
- $AC = BC \cdot \sin B = 10 \cdot \sin 30^\circ = 10 \cdot \dfrac{1}{2} = 5\text{ cm}$.
- $AB = BC \cdot \cos B = 10 \cdot \cos 30^\circ = 10 \cdot \dfrac{\sqrt{3}}{2} = 5\sqrt{3}\text{ cm} \approx 8{,}66\text{ cm}$.
</div>

## Bài tập

**Bài tập 1 (Nhận biết).** Cho $\triangle ABC$ vuông tại $A$ có $AB = 6\text{ cm}$ và $\widehat{B} = 60^\circ$. Tính cạnh $AC$ và $BC$.

<details>
<summary>Đáp án</summary>

$AC = AB \cdot \tan 60^\circ = 6\sqrt{3}\text{ cm}$.
$BC = \dfrac{AB}{\cos 60^\circ} = \dfrac{6}{0{,}5} = 12\text{ cm}$.

</details>

**Bài tập 2 (Thông hiểu).** Giải tam giác vuông $\triangle MNP$ vuông tại $M$ biết $MN = 4\text{ cm}, MP = 4\sqrt{3}\text{ cm}$.

<details>
<summary>Đáp án</summary>

- Định lí Pythagore: $NP = \sqrt{4^2 + (4\sqrt{3})^2} = \sqrt{16 + 48} = 8\text{ cm}$.
- $\tan P = \dfrac{MN}{MP} = \dfrac{4}{4\sqrt{3}} = \dfrac{\sqrt{3}}{3} \implies \widehat{P} = 30^\circ$.
- $\widehat{N} = 90^\circ - 30^\circ = 60^\circ$.

</details>

**Bài tập 3 (Vận dụng).** Tính diện tích $\triangle ABC$ biết $AB = 8\text{ cm}, AC = 10\text{ cm}$ và $\widehat{A} = 30^\circ$.

<details>
<summary>Đáp án</summary>

Kẻ đường cao $BH \perp AC$. Trong tam giác vuông $\triangle ABH$: $BH = AB \cdot \sin 30^\circ = 8 \cdot 0{,}5 = 4\text{ cm}$.
Diện tích $\triangle ABC$: $S = \dfrac{1}{2} BH \cdot AC = \dfrac{1}{2} \cdot 4 \cdot 10 = 20\text{ cm}^2$.
*(Tổng quát: $S_{\triangle ABC} = \dfrac{1}{2} ab \sin C$!)*

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Muốn tính **cạnh góc vuông** từ cạnh huyền: đối dùng $\sin$, kề dùng $\cos$.
- Muốn tính **cạnh góc vuông** từ cạnh góc vuông kia: đối dùng $\tan$, kề dùng $\cot$.
</div>
