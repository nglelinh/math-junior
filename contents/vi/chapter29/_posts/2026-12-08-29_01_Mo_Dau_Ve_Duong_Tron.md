---
layout: post
title: "Mở đầu về đường tròn"
chapter: '29'
order: 1
lang: vi
categories:
- chapter29
lesson_type: required
excerpt: "Định nghĩa đường tròn, vị trí của điểm đối với đường tròn, tâm đối xứng và trục đối xứng của đường tròn."
---

Trong muôn vàn hình học phẳng, **đường tròn** là hình cân đối hoàn hảo nhất: quay quanh tâm một góc bất kì hay gấp qua bất kì đường kính nào, đường tròn vẫn trùng khít lên chính nó. Nhờ sự đối xứng tuyệt đối đó, bánh xe lăn êm trên đường và mọi cung đường tròn đều mang những tính chất hình học cực kì đẹp.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- xác định vị trí một điểm nằm trong, trên hay ngoài đường tròn $(O; R)$ qua khoảng cách $OM$ so với $R$;
- nắm vững tính chất **tâm đối xứng** (chính là tâm $O$) và **trục đối xứng** (mọi đường kính) của đường tròn;
- chứng minh ba hay bốn điểm cùng nằm trên một đường tròn.

</div>

## Đường tròn và vị trí tương đối của một điểm

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Đường tròn).** **Đường tròn tâm $O$ bán kính $R$** ($R > 0$), kí hiệu $(O; R)$, là hình gồm tất cả các điểm cách điểm $O$ một khoảng bằng $R$.
</div>

Xét điểm $M$ bất kì trong mặt phẳng và đường tròn $(O; R)$:
- $OM < R \iff M$ nằm **bên trong** đường tròn.
- $OM = R \iff M$ nằm **trên** (thuộc) đường tròn.
- $OM > R \iff M$ nằm **bên ngoài** đường tròn.

## Tính đối xứng của đường tròn

<div class="textbook-theorem" markdown="1">
**Tính chất 1.**
- Đường tròn là hình có **tâm đối xứng**: tâm của đường tròn là tâm đối xứng của nó.
- Đường tròn là hình có **trục đối xứng**: bất kì **đường kính** nào cũng là trục đối xứng của đường tròn.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Cho hình chữ nhật $ABCD$ có $AB = 6\text{ cm}, BC = 8\text{ cm}$. Chứng minh $4$ đỉnh $A, B, C, D$ cùng thuộc một đường tròn và tính bán kính của đường tròn đó.

**Lời giải.** Gọi $O$ là giao điểm hai đường chéo $AC$ và $BD$. Vì $ABCD$ là hình chữ nhật nên $OA = OB = OC = OD = \dfrac{AC}{2}$.
Áp dụng định lí Pythagore trong $\triangle ABC$ vuông tại $B$: $AC = \sqrt{6^2 + 8^2} = 10\text{ cm}$.
Vậy $4$ điểm $A, B, C, D$ cùng thuộc đường tròn tâm $O$, bán kính $R = \dfrac{10}{2} = 5\text{ cm}$.
</div>

## Bài tập

**Bài tập 1 (Nhận biết).** Cho đường tròn $(O; 5\text{ cm})$ và ba điểm $A, B, C$ thoả mãn $OA = 3\text{ cm}, OB = 5\text{ cm}, OC = 7\text{ cm}$. Nêu vị trí của mỗi điểm đối với $(O; 5\text{ cm})$.

<details>
<summary>Đáp án</summary>

$A$ nằm bên trong đường tròn ($3 < 5$); $B$ nằm trên đường tròn ($5 = 5$); $C$ nằm bên ngoài đường tròn ($7 > 5$).

</details>

**Bài tập 2 (Thông hiểu).** Cho hai tam giác vuông $\triangle ABC$ và $\triangle DBC$ có chung cạnh huyền $BC$. Chứng minh bốn điểm $A, B, C, D$ cùng nằm trên một đường tròn.

<details>
<summary>Đáp án</summary>

Gọi $M$ là trung điểm cạnh huyền $BC$.
Trong $\triangle ABC$ vuông tại $A$, trung tuyến $MA = \dfrac{1}{2}BC$.
Trong $\triangle DBC$ vuông tại $D$, trung tuyến $MD = \dfrac{1}{2}BC$.
Suy ra $MA = MB = MC = MD = \dfrac{1}{2}BC$, nên bốn điểm $A, B, C, D$ cùng thuộc đường tròn tâm $M$ đường kính $BC$.

</details>

**Bài tập 3 (Vận dụng).** Cho đường tròn $(O)$ và hai điểm $A, B$ nằm trên $(O)$. Lấy $A'$ đối xứng với $A$ qua $O$. Hỏi $A'$ có nằm trên $(O)$ không? Tam giác $ABA'$ là tam giác gì (nếu $B \neq A, A'$)?

<details>
<summary>Đáp án</summary>

Vì $O$ là tâm đối xứng nên $OA' = OA = R \implies A' \in (O)$, và $AA'$ là đường kính.
Khi đó trong $\triangle ABA'$, trung tuyến $BO = \dfrac{1}{2}AA'$, nên $\triangle ABA'$ **vuông tại $B$**.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Đường tròn nhận tâm $O$ làm tâm đối xứng và mọi đường kính làm trục đối xứng.
- Cách quen thuộc chứng minh $4$ điểm cùng thuộc một đường tròn: chỉ ra chúng cách đều trung điểm cạnh huyền chung (hoặc giao điểm hai đường chéo hình chữ nhật).
</div>
