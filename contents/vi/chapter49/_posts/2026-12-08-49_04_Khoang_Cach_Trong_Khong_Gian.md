---
layout: post
title: "Khoảng cách trong không gian"
chapter: '49'
order: 4
lang: vi
categories:
- chapter49
lesson_type: required
excerpt: "Khoảng cách từ một điểm đến mặt phẳng, khoảng cách giữa đường thẳng song song mặt phẳng và khoảng cách giữa hai đường thẳng chéo nhau."
---

Độ dài đoạn vuông góc hạ từ một điểm xuống mặt sàn hay chiều dài đoạn vuông góc chung nối hai đường ống nước bắt chéo nhau là bài toán **khoảng cách trong không gian**. Chỉ cần nắm vững mẫu hình dựng $2$ nét vuông góc kinh điển từ chân đường cao, mọi bài khoảng cách đều trở nên gọn gàng!

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- dựng và tính **khoảng cách từ điểm đến mặt phẳng** $d(M, (P))$ (đặc biệt từ chân đường cao $A$);
- sử dụng kĩ thuật **dời điểm** dựa vào tỷ lệ song song hoặc cắt nhau;
- tính **khoảng cách giữa hai đường thẳng chéo nhau** bằng đường vuông góc chung hoặc mặt phẳng song song.

</div>

## Khoảng cách từ điểm đến mặt phẳng và giữa hai đường chéo nhau

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Khoảng cách).**
- **Từ điểm $M$ đến $(P)$:** là độ dài đoạn $MH$ với $H$ là hình chiếu vuông góc của $M$ lên $(P)$.
- **Giữa đường thẳng $a$ song song $(P)$:** $d(a, (P)) = d(M, (P))$ với $M \in a$ bất kì.
- **Giữa hai đường chéo nhau $a, b$:** là độ dài **đoạn vuông góc chung** $MN$ ($M \in a, N \in b, MN \perp a, MN \perp b$), cũng bằng $d(a, (P))$ với $(P)$ chứa $b$ và song song $a$.
</div>

**Mẫu dựng $d(A, (SBC))$ khi $SA \perp (ABCD)$ (kĩ thuật $2$ nét kẻ):**
1. Từ $A$ kẻ $AM \perp BC$ ($M \in BC$) $\implies BC \perp (SAM)$.
2. Trong $\triangle SAM$ vuông tại $A$, kẻ $AH \perp SM$ ($H \in SM$). Khi đó $AH \perp (SBC)$, nên **$d(A, (SBC)) = AH$** và tính nhanh bằng:

$$\dfrac{1}{AH^2} = \dfrac{1}{SA^2} + \dfrac{1}{AM^2}.$$

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Cho hình chóp $S.ABC$ có $SA \perp (ABC)$, $SA = a$, đáy $\triangle ABC$ vuông tại $B$ có $AB = a, BC = 2a$. Tính $d(A, (SBC))$.

- Vì $AB \perp BC$ sẵn rồi nên nét kẻ 1 chính là $AB$!
- Nét kẻ 2: trong $\triangle SAB$ vuông tại $A$, kẻ $AH \perp SB \implies AH \perp (SBC)$.
- Ta có $\dfrac{1}{AH^2} = \dfrac{1}{SA^2} + \dfrac{1}{AB^2} = \dfrac{1}{a^2} + \dfrac{1}{a^2} = \dfrac{2}{a^2} \implies AH = \dfrac{a\sqrt{2}}{2}$.
</div>

## Bài tập

**Bài tập 1 (Nhận biết).** Cho hình lập phương $ABCD.A'B'C'D'$ cạnh $a$. Tính khoảng cách giữa hai mặt phẳng đáy $(ABCD)$ và $(A'B'C'D')$, và khoảng cách từ $A$ đến $(BCC'B')$.

<details>
<summary>Đáp án</summary>

Cả hai khoảng cách đều bằng độ dài cạnh **$a$** (vì $AA' \perp (ABCD)$ và $AB \perp (BCC'B')$).

</details>

**Bài tập 2 (Thông hiểu).** Cho hình chóp $S.ABCD$ đáy hình vuông cạnh $a$, $SA \perp (ABCD)$ và $SA = a\sqrt{3}$. Tính $d(A, (SBD))$.

<details>
<summary>Đáp án</summary>

Gọi $O = AC \cap BD$. Vì $AO \perp BD$ và $AO = \dfrac{a\sqrt{2}}{2}$:
Kẻ $AH \perp SO \implies AH \perp (SBD)$.
$\dfrac{1}{AH^2} = \dfrac{1}{SA^2} + \dfrac{1}{AO^2} = \dfrac{1}{3a^2} + \dfrac{2}{a^2} = \dfrac{7}{3a^2} \implies AH = \dfrac{a\sqrt{21}}{7}$.

</details>

**Bài tập 3 (Vận dụng).** Cho hình chóp $S.ABC$ có $SA \perp (ABC)$, $SA = a$, $\triangle ABC$ vuông tại $B$ với $AB = a$. Tính khoảng cách giữa hai đường thẳng chéo nhau $SA$ và $BC$.

<details>
<summary>Đáp án</summary>

Ta có $AB \perp SA$ (vì $SA \perp$ đáy) và $AB \perp BC$ (GT). Vậy $AB$ chính là **đoạn vuông góc chung** của $SA$ và $BC$!
Khoảng cách $d(SA, BC) = AB = a$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Nhớ công thức thần tốc từ chân đường cao $A$: $\dfrac{1}{h^2} = \dfrac{1}{SA^2} + \dfrac{1}{d_{\text{đáy}}^2}$.
- Dời điểm: nếu $MN$ cắt $(P)$ tại $I$ thì $\dfrac{d(M, (P))}{d(N, (P))} = \dfrac{IM}{IN}$.
</div>
