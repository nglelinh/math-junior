---
layout: post
title: "Định lí cosin, định lí sin và diện tích tam giác"
chapter: '36'
order: 2
lang: vi
categories:
- chapter36
lesson_type: required
excerpt: "Phát biểu và áp dụng định lí cosin (mở rộng Pythagore), định lí sin và năm công thức tính diện tích tam giác thường."
---

Định lí Pythagore $a^2 = b^2 + c^2$ chỉ đúng cho tam giác vuông. Vậy với một tam giác **bất kì** có góc $A$ nhọn hoặc tù, cạnh $a$ đối diện liên hệ thế nào với $b, c$? Câu trả lời nằm ở **định lí cosin** — mở rộng trực tiếp của Pythagore thêm một số hạng điều chỉnh $-2bc\cos A$!

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- áp dụng **định lí cosin** để tính cạnh thứ ba (khi biết $2$ cạnh và góc xen giữa) hoặc tính góc (khi biết $3$ cạnh);
- áp dụng **định lí sin** để tính cạnh còn lại và bán kính đường tròn ngoại tiếp $R$;
- sử dụng linh hoạt các công thức tính **diện tích tam giác** (đặc biệt là $S = \dfrac{1}{2}ab\sin C$ và công thức Heron).

</div>

## Định lí cosin và định lí sin

Cho $\triangle ABC$ có độ dài các cạnh $BC = a$, $AC = b$, $AB = c$; bán kính ngoại tiếp $R$, nội tiếp $r$ và nửa chu vi $p = \dfrac{a + b + c}{2}$:

<div class="textbook-theorem" markdown="1">
**Định lí 1 (Định lí Cosin).**
$$a^2 = b^2 + c^2 - 2bc\cos A \implies \cos A = \dfrac{b^2 + c^2 - a^2}{2bc}.$$
*(Tương tự cho $b^2$ và $c^2$. Khi $\widehat{A} = 90^\circ$ thì $\cos 90^\circ = 0$, ta thu lại đúng định lí Pythagore!)*
</div>

<div class="textbook-theorem" markdown="1">
**Định lí 2 (Định lí Sin).**
$$\dfrac{a}{\sin A} = \dfrac{b}{\sin B} = \dfrac{c}{\sin C} = 2R.$$
</div>

<div class="textbook-theorem" markdown="1">
**Các công thức tính diện tích tam giác:**
1. $S = \dfrac{1}{2}a h_a$; $\quad$ 2. $S = \dfrac{1}{2}ab\sin C$; $\quad$ 3. $S = \dfrac{abc}{4R}$; $\quad$ 4. $S = pr$; $\quad$ 5. **Heron:** $S = \sqrt{p(p - a)(p - b)(p - c)}$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Cho $\triangle ABC$ có $b = 8, c = 5$ và $\widehat{A} = 60^\circ$. Tính cạnh $a$ và diện tích $S$.

- Định lí cosin: $a^2 = 8^2 + 5^2 - 2 \cdot 8 \cdot 5 \cdot \cos 60^\circ = 64 + 25 - 80 \cdot \dfrac{1}{2} = 49 \implies a = 7$.
- Diện tích: $S = \dfrac{1}{2} b c \sin A = \dfrac{1}{2} \cdot 8 \cdot 5 \cdot \dfrac{\sqrt{3}}{2} = 10\sqrt{3}$.
</div>

## Minh hoạ: Kéo đỉnh tam giác kiểm tra định lí Cosin và Sin

Hãy kéo tự do $3$ đỉnh $A, B, C$ để quan sát độ dài cạnh, góc $A$, diện tích $S$ và bán kính đường tròn ngoại tiếp $R$ cập nhật theo thời gian thực:

{% include interactive-frame.html path="interactives/chapter36/triangle-solver.html" title="Minh hoạ: Giải tam giác" description="Kéo các đỉnh A, B, C để theo dõi định lí Cosin, Sin và công thức diện tích." height="280px" %}

## Bài tập

**Bài tập 1 (Nhận biết).** Cho $\triangle ABC$ có $a = 10$ và $\widehat{A} = 30^\circ$. Tính bán kính đường tròn ngoại tiếp $R$ của $\triangle ABC$.

<details>
<summary>Đáp án</summary>

$2R = \dfrac{a}{\sin A} = \dfrac{10}{\sin 30^\circ} = 20 \implies R = 10$.

</details>

**Bài tập 2 (Thông hiểu).** Cho $\triangle ABC$ có ba cạnh $a = 5, b = 6, c = 7$. Tính diện tích tam giác bằng công thức Heron.

<details>
<summary>Đáp án</summary>

Nửa chu vi: $p = \dfrac{5 + 6 + 7}{2} = 9$.
$S = \sqrt{9(9 - 5)(9 - 6)(9 - 7)} = \sqrt{9 \cdot 4 \cdot 3 \cdot 2} = 6\sqrt{6}$.

</details>

**Bài tập 3 (Vận dụng).** Cho $\triangle ABC$ có $a = 7, b = 8, c = 13$. Tính số đo góc $\widehat{C}$.

<details>
<summary>Đáp án</summary>

$\cos C = \dfrac{a^2 + b^2 - c^2}{2ab} = \dfrac{49 + 64 - 169}{2 \cdot 7 \cdot 8} = \dfrac{-56}{112} = -\dfrac{1}{2} \implies \widehat{C} = 120^\circ$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Biết $2$ cạnh + góc xen giữa, hoặc $3$ cạnh $\implies$ dùng **định lí Cosin**.
- Biết $1$ cạnh + góc đối + yếu tố nữa (hoặc tính $R$) $\implies$ dùng **định lí Sin**.
</div>
