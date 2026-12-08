---
layout: post
title: "Tỉ số lượng giác của góc nhọn"
chapter: '28'
order: 1
lang: vi
categories:
- chapter28
lesson_type: required
excerpt: "Định nghĩa sin, cos, tan, cot của góc nhọn trong tam giác vuông, bảng giá trị góc đặc biệt và tính chất hai góc phụ nhau."
---

Một tam giác vuông có một góc nhọn $30^\circ$ dù vẽ to bằng cả sân trường hay nhỏ bằng ngón tay thì tỉ số giữa cạnh đối và cạnh huyền luôn bằng đúng $\dfrac{1}{2}$ (vì mọi tam giác vuông có góc $30^\circ$ đều đồng dạng!). Bốn tỉ số bất biến đó gọi là **tỉ số lượng giác của góc nhọn**.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- định nghĩa đúng $\sin\alpha$, $\cos\alpha$, $\tan\alpha$, $\cot\alpha$ theo ba cạnh **đối, kề, huyền**;
- ghi nhớ bảng giá trị lượng giác của các góc đặc biệt $30^\circ, 45^\circ, 60^\circ$;
- vận dụng tính chất **hai góc phụ nhau** ($\sin\alpha = \cos(90^\circ - \alpha)$) và hệ thức $\sin^2\alpha + \cos^2\alpha = 1$.

</div>

## Định nghĩa bốn tỉ số lượng giác

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Tỉ số lượng giác của góc nhọn $\alpha$).** Trong một tam giác vuông có góc nhọn $\alpha$:

$$\sin\alpha = \dfrac{\text{Cạnh đối}}{\text{Cạnh huyền}}, \qquad \cos\alpha = \dfrac{\text{Cạnh kề}}{\text{Cạnh huyền}},$$

$$\tan\alpha = \dfrac{\text{Cạnh đối}}{\text{Cạnh kề}}, \qquad \cot\alpha = \dfrac{\text{Cạnh kề}}{\text{Cạnh đối}}.$$
</div>

Với mọi góc nhọn $\alpha$ ($0^\circ < \alpha < 90^\circ$), ta luôn có $0 < \sin\alpha < 1$, $0 < \cos\alpha < 1$, $\tan\alpha \cdot \cot\alpha = 1$ và $\sin^2\alpha + \cos^2\alpha = 1$.

## Bảng góc đặc biệt và hai góc phụ nhau

| $\alpha$ | $30^\circ$ | $45^\circ$ | $60^\circ$ |
|---|---|---|---|
| $\sin\alpha$ | $\dfrac{1}{2}$ | $\dfrac{\sqrt{2}}{2}$ | $\dfrac{\sqrt{3}}{2}$ |
| $\cos\alpha$ | $\dfrac{\sqrt{3}}{2}$ | $\dfrac{\sqrt{2}}{2}$ | $\dfrac{1}{2}$ |
| $\tan\alpha$ | $\dfrac{\sqrt{3}}{3}$ | $1$ | $\sqrt{3}$ |
| $\cot\alpha$ | $\sqrt{3}$ | $1$ | $\dfrac{\sqrt{3}}{3}$ |

Nếu hai góc $\alpha$ và $\beta$ **phụ nhau** ($\alpha + \beta = 90^\circ$) thì $\sin\alpha = \cos\beta$ và $\tan\alpha = \cot\beta$ ("chữ cái đổi sang co-").

## Minh hoạ: Quét góc nhọn và đo tỉ số lượng giác

Hãy bấm **Chạy tự động** hoặc kéo thanh trượt góc $\alpha$ để thấy $\sin\alpha$ tăng dần từ $0$ lên $1$, còn $\cos\alpha$ giảm dần từ $1$ về $0$, trong khi $\sin^2\alpha + \cos^2\alpha$ luôn bằng $1$:

{% include interactive-frame.html path="interactives/chapter28/right-triangle-trig.html" title="Minh hoạ: Tỉ số lượng giác của góc nhọn" description="Quan sát tam giác vuông biến đổi theo góc α và các thanh tỉ số sin, cos, tan." height="320px" %}

## Bài tập

**Bài tập 1 (Nhận biết).** Cho $\triangle ABC$ vuông tại $A$ có $AB = 3\text{ cm}, AC = 4\text{ cm}, BC = 5\text{ cm}$. Tính $\sin B, \cos B, \tan B, \cot B$.

<details>
<summary>Đáp án</summary>

Với góc $B$: cạnh đối là $AC = 4$, cạnh kề là $AB = 3$, cạnh huyền là $BC = 5$.
$\sin B = \dfrac{4}{5}$, $\;\cos B = \dfrac{3}{5}$, $\;\tan B = \dfrac{4}{3}$, $\;\cot B = \dfrac{3}{4}$.

</details>

**Bài tập 2 (Thông hiểu).** Không dùng máy tính, hãy tính giá trị biểu thức: $A = \sin^2 25^\circ + \sin^2 65^\circ + \tan 45^\circ$.

<details>
<summary>Đáp án</summary>

Vì $25^\circ + 65^\circ = 90^\circ$ nên $\sin 65^\circ = \cos 25^\circ$.
Do đó $A = (\sin^2 25^\circ + \cos^2 25^\circ) + 1 = 1 + 1 = 2$.

</details>

**Bài tập 3 (Vận dụng).** Cho góc nhọn $\alpha$ biết $\sin\alpha = \dfrac{5}{13}$. Tính $\cos\alpha$ và $\tan\alpha$.

<details>
<summary>Đáp án</summary>

Từ $\sin^2\alpha + \cos^2\alpha = 1 \implies \cos^2\alpha = 1 - \dfrac{25}{169} = \dfrac{144}{169}$.
Vì $\cos\alpha > 0$ nên $\cos\alpha = \dfrac{12}{13}$, và $\tan\alpha = \dfrac{\sin\alpha}{\cos\alpha} = \dfrac{5}{12}$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Nhớ câu thần chú: *"Sin đi học (đối/huyền), Cos không hư (kề/huyền), Tan đoàn kết (đối/kề), Cot kết đoàn (kề/đối)."*
- Hai góc phụ nhau: sin góc này = cos góc kia; $\sin^2\alpha + \cos^2\alpha = 1$.
</div>
