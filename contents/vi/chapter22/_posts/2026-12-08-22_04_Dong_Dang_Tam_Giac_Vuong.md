---
layout: post
title: "Các trường hợp đồng dạng của tam giác vuông"
chapter: '22'
order: 4
lang: vi
categories:
- chapter22
lesson_type: required
excerpt: "Ba trường hợp đồng dạng của hai tam giác vuông (một góc nhọn, hai cạnh góc vuông, cạnh huyền - cạnh góc vuông) và hệ thức đường cao."
---

Tam giác vuông đã có sẵn một góc $90^\circ$, nên chỉ cần thêm **một cặp góc nhọn bằng nhau** là đủ đồng dạng! Đặc biệt, khi kẻ đường cao ứng với cạnh huyền của một tam giác vuông, ta tạo ra tới ba tam giác vuông đồng dạng với nhau — đẻ ra những hệ thức tính độ dài cực kì tiện lợi.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- nhận biết và chứng minh hai tam giác vuông đồng dạng theo $3$ trường hợp (góc nhọn, hai cạnh góc vuông tỉ lệ, cạnh huyền – cạnh góc vuông tỉ lệ);
- chứng minh hệ thức đường cao và hình chiếu trong tam giác vuông ($AH^2 = HB \cdot HC$, $AB^2 = BH \cdot BC$);
- vận dụng đồng dạng tam giác vuông để tính độ dài đoạn thẳng.

</div>

## Ba trường hợp đồng dạng của tam giác vuông

Xét hai tam giác vuông $\triangle A'B'C'$ ($\widehat{A'} = 90^\circ$) và $\triangle ABC$ ($\widehat{A} = 90^\circ$). Chúng đồng dạng khi có **một trong ba** điều kiện:
1. Một góc nhọn của tam giác vuông này bằng một góc nhọn của tam giác vuông kia ($\widehat{B'} = \widehat{B}$).
2. Hai cạnh góc vuông tỉ lệ ($\dfrac{A'B'}{AB} = \dfrac{A'C'}{AC}$).
3. **Cạnh huyền và một cạnh góc vuông** tỉ lệ ($\dfrac{B'C'}{BC} = \dfrac{A'B'}{AB}$).

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Hệ thức đường cao trong tam giác vuông).** Cho $\triangle ABC$ vuông tại $A$, đường cao $AH$ ($H \in BC$). Chứng minh:
a) $\triangle HBA \backsim \triangle ABC \implies AB^2 = BH \cdot BC$;
b) $\triangle HBA \backsim \triangle HAC \implies AH^2 = HB \cdot HC$.

**Lời giải.**
a) Hai tam giác vuông $\triangle HBA$ ($\widehat{H} = 90^\circ$) và $\triangle ABC$ ($\widehat{A} = 90^\circ$) có chung góc nhọn $\widehat{B}$ nên $\triangle HBA \backsim \triangle ABC$ (góc nhọn).
   Suy ra $\dfrac{HB}{AB} = \dfrac{AB}{BC} \implies AB^2 = BH \cdot BC$.
b) Ta có $\widehat{BAH} = \widehat{C}$ (cùng phụ với $\widehat{B}$). Hai tam giác vuông $\triangle HBA$ và $\triangle HAC$ có $\widehat{BAH} = \widehat{C}$ nên đồng dạng.
   Suy ra $\dfrac{HB}{HA} = \dfrac{HA}{HC} \implies AH^2 = HB \cdot HC$.
</div>

## Bài tập

**Bài tập 1 (Nhận biết).** Hai tam giác vuông có hai cạnh góc vuông lần lượt là $(3; 4)$ và $(9; 12)$ có đồng dạng với nhau không?

<details>
<summary>Đáp án</summary>

Có, vì $\dfrac{9}{3} = \dfrac{12}{4} = 3$ (hai cạnh góc vuông tỉ lệ).

</details>

**Bài tập 2 (Thông hiểu).** Cho $\triangle ABC$ vuông tại $A$, đường cao $AH$. Biết $HB = 4\text{ cm}, HC = 9\text{ cm}$. Tính đường cao $AH$.

<details>
<summary>Đáp án</summary>

Áp dụng kết quả Ví dụ 1: $AH^2 = HB \cdot HC = 4 \cdot 9 = 36 \implies AH = 6\text{ cm}$.

</details>

**Bài tập 3 (Vận dụng).** Cho $\triangle ABC$ vuông tại $A$ có $AB = 6\text{ cm}, AC = 8\text{ cm}$, đường cao $AH$. Tính độ dài $BC, AH, BH$.

<details>
<summary>Đáp án</summary>

- Định lí Pythagore: $BC = \sqrt{6^2 + 8^2} = 10\text{ cm}$.
- Tính $AH$ qua diện tích: $AH \cdot BC = AB \cdot AC \implies AH = \dfrac{6 \cdot 8}{10} = 4{,}8\text{ cm}$.
- Dùng $AB^2 = BH \cdot BC \implies BH = \dfrac{36}{10} = 3{,}6\text{ cm}$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Hai tam giác vuông chỉ cần **1 góc nhọn bằng nhau**, hoặc **cạnh huyền – cạnh góc vuông tỉ lệ** là đồng dạng.
- Trong tam giác vuông đường cao $AH$: $AH^2 = HB \cdot HC$ và $AB^2 = BH \cdot BC$.
</div>
