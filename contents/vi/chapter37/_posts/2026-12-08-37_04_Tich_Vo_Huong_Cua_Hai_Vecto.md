---
layout: post
title: "Tích vô hướng của hai vector"
chapter: '37'
order: 4
lang: vi
categories:
- chapter37
lesson_type: required
excerpt: "Góc giữa hai vector, định nghĩa tích vô hướng u.v, điều kiện vuông góc và ứng dụng tính công cơ học trong Vật lí."
---

Khi kéo một chiếc va-li bằng lực $\vec{F}$ hợp với mặt sàn một góc $\alpha$ đi quãng đường $\vec{d}$, công cơ học sinh ra là $A = \lvert \vec{F} \rvert \cdot \lvert \vec{d} \rvert \cdot \cos\alpha$. Toán học gọi phép nhân tạo ra một **con số** (thay vì vector) như vậy là **tích vô hướng** — thước đo chuẩn xác nhất cho góc và sự vuông góc!

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- xác định **góc giữa hai vector** $(\vec{a}, \vec{b})$ (nhớ đưa về **chung điểm đầu**!);
- tính **tích vô hướng** $\vec{a} \cdot \vec{b} = \lvert \vec{a} \rvert \cdot \lvert \vec{b} \rvert \cdot \cos(\vec{a}, \vec{b})$;
- chứng minh hai vector (hay hai đường thẳng) **vuông góc** nhờ điều kiện $\vec{a} \cdot \vec{b} = 0$.

</div>

## Góc và tích vô hướng của hai vector

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Tích vô hướng).** Cho hai vector $\vec{a}, \vec{b}$ khác $\vec{0}$. Góc giữa chúng, kí hiệu $(\vec{a}, \vec{b})$, nằm trong $[0^\circ; 180^\circ]$ (xác định bằng cách tịnh tiến cho hai vector chung gốc).
**Tích vô hướng** của $\vec{a}$ và $\vec{b}$ là một số thực:

$$\vec{a} \cdot \vec{b} = \lvert \vec{a} \rvert \cdot \lvert \vec{b} \rvert \cdot \cos(\vec{a}, \vec{b}).$$
</div>

<div class="textbook-theorem" markdown="1">
**Tính chất 1 (Điều kiện vuông góc và bình phương vô hướng).**
- $\vec{a} \perp \vec{b} \iff \vec{a} \cdot \vec{b} = 0$ (vì $\cos 90^\circ = 0$).
- **Bình phương vô hướng:** $\vec{a}^2 = \vec{a} \cdot \vec{a} = \lvert \vec{a} \rvert^2$.
- Các tính chất đại số vẫn đúng: giao hoán, phân phối với phép cộng $(\vec{a} + \vec{b})\cdot\vec{c} = \vec{a}\cdot\vec{c} + \vec{b}\cdot\vec{c}$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Cho $\triangle ABC$ đều cạnh $a$. Tính $\overrightarrow{AB} \cdot \overrightarrow{AC}$ và $\overrightarrow{AB} \cdot \overrightarrow{BC}$.

- Hai vector $\overrightarrow{AB}$ và $\overrightarrow{AC}$ chung gốc $A$, góc $(\overrightarrow{AB}, \overrightarrow{AC}) = 60^\circ$:
  $$\overrightarrow{AB} \cdot \overrightarrow{AC} = a \cdot a \cdot \cos 60^\circ = \dfrac{a^2}{2}.$$
- Với $\overrightarrow{AB}$ và $\overrightarrow{BC}$: tịnh tiến $\overrightarrow{AB}$ tới đỉnh $B$ (hoặc dùng $\overrightarrow{AB} = -\overrightarrow{BA}$), góc giữa $\overrightarrow{AB}$ và $\overrightarrow{BC}$ là góc ngoài $180^\circ - 60^\circ = 120^\circ$:
  $$\overrightarrow{AB} \cdot \overrightarrow{BC} = a \cdot a \cdot \cos 120^\circ = -\dfrac{a^2}{2}.$$
</div>

## Bài tập

**Bài tập 1 (Nhận biết).** Cho $\lvert \vec{u} \rvert = 4$, $\lvert \vec{v} \rvert = 5$ và $(\vec{u}, \vec{v}) = 120^\circ$. Tính $\vec{u} \cdot \vec{v}$.

<details>
<summary>Đáp án</summary>

$\vec{u} \cdot \vec{v} = 4 \cdot 5 \cdot \cos 120^\circ = 20 \cdot \left(-\dfrac{1}{2}\right) = -10$.

</details>

**Bài tập 2 (Thông hiểu).** Cho hình vuông $ABCD$ cạnh $a$. Tính $\overrightarrow{AB} \cdot \overrightarrow{BD}$.

<details>
<summary>Đáp án</summary>

$\overrightarrow{AB} \cdot \overrightarrow{BD} = -\overrightarrow{BA} \cdot \overrightarrow{BD} = - a \cdot a\sqrt{2} \cdot \cos 45^\circ = -a^2\sqrt{2} \cdot \dfrac{\sqrt{2}}{2} = -a^2$.

</details>

**Bài tập 3 (Vận dụng).** Một lực $\vec{F}$ có độ lớn $50\text{ N}$ kéo một vật trượt thẳng một đoạn $20\text{ m}$ theo hướng hợp với hướng của lực một góc $30^\circ$. Tính công cơ học $A$ do lực $\vec{F}$ sinh ra (làm tròn đến đơn vị Jun).

<details>
<summary>Đáp án</summary>

$A = \vec{F} \cdot \vec{d} = 50 \cdot 20 \cdot \cos 30^\circ = 1\,000 \cdot \dfrac{\sqrt{3}}{2} = 500\sqrt{3} \approx 866\text{ J}$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Nhớ đưa về **chung gốc** trước khi đọc góc $(\vec{a}, \vec{b})$!
- $\vec{a} \perp \vec{b} \iff \vec{a} \cdot \vec{b} = 0$.
</div>
