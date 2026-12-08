---
layout: post
title: "Quan hệ giữa góc và cạnh, đường xiên và đường vuông góc"
chapter: '13'
order: 6
lang: vi
categories:
- chapter13
lesson_type: required
excerpt: "Trong một tam giác, góc lớn hơn đối diện với cạnh lớn hơn; đường vuông góc là đường ngắn nhất từ một điểm đến đường thẳng."
---

Muốn bơi từ bờ sông ra một cái cọc cắm giữa đường thẳng đối diện sao cho **ngắn nhất**, ai cũng chọn bơi vuông góc với bờ chứ không bơi xiên chéo. Trong tam giác cũng vậy: cạnh dài nhất luôn nằm đối diện với góc lớn nhất!

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- so sánh độ dài hai cạnh dựa vào hai góc đối diện (và ngược lại);
- phân biệt **đường vuông góc** và **đường xiên** kẻ từ một điểm đến một đường thẳng;
- vận dụng định lí đường vuông góc luôn ngắn hơn mọi đường xiên.

</div>

## Quan hệ giữa góc và cạnh đối diện trong tam giác

<div class="textbook-theorem" markdown="1">
**Định lí 1 (Góc và cạnh đối diện).** Trong một tam giác:
1. Góc đối diện với **cạnh lớn hơn** là **góc lớn hơn**.
2. Cạnh đối diện với **góc lớn hơn** là **cạnh lớn hơn**.
</div>

**Hệ quả:** Trong tam giác vuông, góc vuông là góc lớn nhất nên **cạnh huyền** là cạnh dài nhất. Trong tam giác tù, cạnh đối diện góc tù là cạnh dài nhất.

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Cho $\triangle ABC$ có $\widehat{A} = 80^\circ, \widehat{B} = 45^\circ$. Hãy sắp xếp độ dài ba cạnh theo thứ tự tăng dần.

Ta tính được $\widehat{C} = 180^\circ - (80^\circ + 45^\circ) = 55^\circ$.
Vì $\widehat{B} < \widehat{C} < \widehat{A}$ ($45^\circ < 55^\circ < 80^\circ$) nên các cạnh đối diện tương ứng thoả mãn: $AC < AB < BC$.
</div>

## Đường vuông góc và đường xiên

Từ điểm $A$ nằm ngoài đường thẳng $d$, kẻ $AH \perp d$ ($H \in d$) và lấy điểm $B \in d$ ($B \neq H$). Khi đó:
- Đoạn $AH$ là **đường vuông góc** kẻ từ $A$ đến $d$ (độ dài $AH$ là **khoảng cách** từ $A$ đến $d$).
- Đoạn $AB$ là **đường xiên** kẻ từ $A$ đến $d$.

<div class="textbook-theorem" markdown="1">
**Định lí 2 (Đường vuông góc ngắn nhất).** Trong các đường xiên và đường vuông góc kẻ từ một điểm ở ngoài một đường thẳng đến đường thẳng đó, **đường vuông góc là đường ngắn nhất**:

$$AH < AB \quad (\forall B \in d, B \neq H).$$
</div>

*(Chứng minh nhanh: Trong tam giác vuông $\triangle AHB$ vuông tại $H$, $AB$ là cạnh huyền nên $AB > AH$.)*

## Bài tập

**Bài tập 1 (Nhận biết).** Cho $\triangle MNP$ có $MN = 5\text{ cm}, NP = 8\text{ cm}, MP = 6\text{ cm}$. Góc nào là góc lớn nhất của $\triangle MNP$?

<details>
<summary>Đáp án</summary>

Cạnh dài nhất là $NP = 8\text{ cm}$, nên góc đối diện là **$\widehat{M}$** là góc lớn nhất.

</details>

**Bài tập 2 (Thông hiểu).** Cho $\triangle ABC$ vuông tại $A$. Trên cạnh $AC$ lấy điểm $M$ nằm giữa $A$ và $C$. So sánh $AB$ và $BM$.

<details>
<summary>Đáp án</summary>

Xét $\triangle ABM$ vuông tại $A$, $BM$ là cạnh huyền nên $BM > AB$. (Hoặc $AB$ là đường vuông góc, $BM$ là đường xiên kẻ từ $B$ đến $AC$.)

</details>

**Bài tập 3 (Vận dụng).** Cho $\triangle ABC$ có $M$ là trung điểm của $BC$, biết $AB < AC$. Giải thích tại sao $\widehat{AMB} < \widehat{AMC}$ (hoặc so sánh đường cao với $AM$). Thử với bài toán khác: cho $\triangle ABC$ vuông tại $A$, tia phân giác của $\widehat{B}$ cắt $AC$ tại $D$. So sánh $DA$ và $DC$.

<details>
<summary>Đáp án</summary>

Kẻ $DH \perp BC$ ($H \in BC$). Vì $BD$ là tia phân giác $\widehat{ABC}$ nên $DA = DH$ (tính chất điểm thuộc tia phân giác cách đều hai cạnh góc).
Trong tam giác vuông $\triangle DHC$ ($\widehat{H} = 90^\circ$), $DC$ là cạnh huyền nên $DC > DH$.
Suy ra $DC > DA$ (hay $DA < DC$).

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Trong một tam giác: góc lớn hơn $\iff$ cạnh đối diện lớn hơn.
- Đường vuông góc ngắn hơn mọi đường xiên kẻ từ cùng một điểm đến đường thẳng.
</div>
