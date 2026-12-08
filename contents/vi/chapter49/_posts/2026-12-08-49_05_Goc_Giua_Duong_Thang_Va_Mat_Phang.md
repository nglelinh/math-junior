---
layout: post
title: "Góc giữa đường thẳng và mặt phẳng"
chapter: '49'
order: 5
lang: vi
categories:
- chapter49
lesson_type: required
excerpt: "Định nghĩa góc giữa đường thẳng và mặt phẳng (từ 0° đến 90°) qua hình chiếu vuông góc và ứng dụng trong bài toán thực tế."
---

Một mái nhà nghiêng hoặc một tia nắng chiếu xuống mặt sân tạo với mặt sân một góc xác định. Để đo góc giữa đường thẳng $d$ và mặt phẳng $(P)$, ta chỉ cần hạ bóng vuông góc của $d$ xuống $(P)$ — góc nhọn tạo bởi $d$ và **hình chiếu vuông góc $d'$** của nó chính là góc cần tìm!

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- xác định đúng **góc giữa đường thẳng và mặt phẳng** qua **hình chiếu vuông góc** ($0^\circ \le (d, (P)) \le 90^\circ$);
- thực hành quy trình $3$ bước tìm góc giữa cạnh bên $SB$ và mặt đáy $(ABCD)$ khi biết chân đường cao;
- tính số đo góc trong hình chóp, hình lăng trụ và các bài toán thực tế.

</div>

## Quy tắc xác định góc giữa đường thẳng và mặt phẳng

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Góc giữa đường thẳng $d$ và mặt phẳng $(P)$).**
- Nếu $d \perp (P)$ thì góc giữa $d$ và $(P)$ bằng $90^\circ$.
- Nếu $d$ không vuông góc với $(P)$, gọi $d'$ là **hình chiếu vuông góc** của $d$ lên $(P)$. Góc giữa $d$ và $(P)$ chính là **góc giữa $d$ và $d'$** (luôn nằm trong $[0^\circ; 90^\circ]$).
</div>

**Quy trình $3$ bước tìm góc giữa $SB$ và mặt đáy $(P)$:**
1. Tìm **giao điểm** của $SB$ với $(P)$: chính là điểm $B$.
2. Từ điểm còn lại $S$, tìm **hình chiếu vuông góc $H$** của $S$ lên $(P)$ (tức $SH \perp (P)$).
3. Nối $H$ với $B$, góc cần tìm là góc nhọn **$\widehat{SBH}$** (tính qua $\tan\widehat{SBH} = \dfrac{SH}{BH}$ hoặc $\sin\widehat{SBH} = \dfrac{SH}{SB}$).

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Cho hình chóp $S.ABCD$ có đáy $ABCD$ là hình vuông cạnh $a$, $SA \perp (ABCD)$ và $SA = a\sqrt{2}$. Tính góc giữa đường thẳng $SC$ và mặt phẳng $(ABCD)$.

- Giao điểm của $SC$ và $(ABCD)$ là $C$; hình chiếu của $S$ lên $(ABCD)$ là $A$.
- Vậy hình chiếu của $SC$ là $AC$, và góc cần tìm là $\widehat{SCA}$.
- Trong $\triangle SAC$ vuông tại $A$ có $AC = a\sqrt{2}$ (đường chéo hình vuông) và $SA = a\sqrt{2}$:
  $\tan\widehat{SCA} = \dfrac{SA}{AC} = \dfrac{a\sqrt{2}}{a\sqrt{2}} = 1 \implies \widehat{SCA} = 45^\circ$.
</div>

## Bài tập

**Bài tập 1 (Nhận biết).** Cho hình chóp $S.ABC$ có $SA \perp (ABC)$, $SA = a$ và $AB = a\sqrt{3}$. Tính góc giữa $SB$ và $(ABC)$.

<details>
<summary>Đáp án</summary>

Góc cần tìm là $\widehat{SBA}$. Ta có $\tan\widehat{SBA} = \dfrac{SA}{AB} = \dfrac{a}{a\sqrt{3}} = \dfrac{1}{\sqrt{3}} \implies \widehat{SBA} = 30^\circ$.

</details>

**Bài tập 2 (Thông hiểu).** Cho hình chóp tứ giác đều $S.ABCD$ có tất cả các cạnh đều bằng $a$. Tính góc giữa cạnh bên $SA$ và mặt đáy $(ABCD)$.

<details>
<summary>Đáp án</summary>

Gọi $O = AC \cap BD \implies SO \perp (ABCD)$, nên góc là $\widehat{SAO}$.
Ta có $AO = \dfrac{AC}{2} = \dfrac{a\sqrt{2}}{2}$, $SA = a$.
$\cos\widehat{SAO} = \dfrac{AO}{SA} = \dfrac{\sqrt{2}}{2} \implies \widehat{SAO} = 45^\circ$.

</details>

**Bài tập 3 (Vận dụng).** Cho hình lập phương $ABCD.A'B'C'D'$ cạnh $a$. Tính $\sin$ của góc giữa đường thẳng $AC'$ và mặt đáy $(ABCD)$.

<details>
<summary>Đáp án</summary>

Hình chiếu của $C'$ lên $(ABCD)$ là $C$, nên góc là $\widehat{C'AC}$.
Trong $\triangle ACC'$ vuông tại $C$: $CC' = a$, $AC' = \sqrt{a^2 + a^2 + a^2} = a\sqrt{3}$.
Vậy $\sin\widehat{C'AC} = \dfrac{CC'}{AC'} = \dfrac{a}{a\sqrt{3}} = \dfrac{\sqrt{3}}{3}$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- **Giao điểm ($B$) + Chân đường cao ($H$) $\implies$ Góc $\widehat{SBH}$** trong tam giác vuông $\triangle SHB$!
</div>
