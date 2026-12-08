---
layout: post
title: "Giá trị lượng giác của một góc lượng giác"
chapter: '43'
order: 2
lang: vi
categories:
- chapter43
lesson_type: required
excerpt: "Định nghĩa sin, cos, tan, cot trên đường tròn lượng giác đơn vị, dấu theo 4 góc phần tư, hệ thức cơ bản và các cung liên kết."
---

Trên đường tròn lượng giác bán kính $1$ tâm $O$, hoành độ điểm $M$ chính là $\cos\alpha$ và tung độ điểm $M$ chính là $\sin\alpha$. Chỉ cần nhớ đúng **trục cos nằm ngang, trục sin thẳng đứng**, ta suy ra được ngay dấu của bốn giá trị lượng giác ở cả bốn góc phần tư và toàn bộ các công thức cung liên kết!

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- xác định $\sin\alpha, \cos\alpha, \tan\alpha, \cot\alpha$ trên đường tròn lượng giác và dấu ở $4$ góc phần tư;
- áp dụng $4$ **hệ thức lượng giác cơ bản** ($\sin^2\alpha + \cos^2\alpha = 1$, $1 + \tan^2\alpha = \dfrac{1}{\cos^2\alpha}$,...);
- ghi nhớ quy tắc cung liên kết (*cos đối, sin bù, phụ chéo, khác pi tan cot*).

</div>

## Hệ thức lượng giác cơ bản và cung liên kết

<div class="textbook-theorem" markdown="1">
**Tính chất 1 (Các hệ thức lượng giác cơ bản).**
1. $\sin^2\alpha + \cos^2\alpha = 1$.
2. $\tan\alpha = \dfrac{\sin\alpha}{\cos\alpha}$ ($\cos\alpha \neq 0$); $\quad \cot\alpha = \dfrac{\cos\alpha}{\sin\alpha}$ ($\sin\alpha \neq 0$); $\quad \tan\alpha \cdot \cot\alpha = 1$.
3. $1 + \tan^2\alpha = \dfrac{1}{\cos^2\alpha}$; $\quad 1 + \cot^2\alpha = \dfrac{1}{\sin^2\alpha}$.
</div>

**Quy tắc nhớ cung liên kết:** *"Cos đối – Sin bù – Phụ chéo – Khác pi tan cot"*:
- **Đối ($\alpha$ và $-\alpha$):** $\cos(-\alpha) = \cos\alpha$, $\sin(-\alpha) = -\sin\alpha$.
- **Bù ($\alpha$ và $\pi - \alpha$):** $\sin(\pi - \alpha) = \sin\alpha$, $\cos(\pi - \alpha) = -\cos\alpha$.
- **Hơn kém $\pi$ ($\alpha$ và $\alpha + \pi$):** $\tan(\alpha + \pi) = \tan\alpha$, $\sin(\alpha + \pi) = -\sin\alpha$.
- **Phụ ($\alpha$ và $\dfrac{\pi}{2} - \alpha$):** $\sin\left(\dfrac{\pi}{2} - \alpha\right) = \cos\alpha$, $\cos\left(\dfrac{\pi}{2} - \alpha\right) = \sin\alpha$.

## Minh hoạ: Đường tròn lượng giác tương tác

Hãy quan sát điểm $M$ quay đều quanh đường tròn đơn vị (hoặc kéo thanh trượt góc $\alpha$) để thấy hình chiếu màu xanh lá ($\cos\alpha$) và màu đỏ ($\sin\alpha$) đổi dấu qua từng góc phần tư:

{% include interactive-frame.html path="interactives/chapter43/unit-circle.html" title="Minh hoạ: Đường tròn lượng giác" description="Quan sát sin α (trục đứng) và cos α (trục ngang) chạy theo điểm M trên đường tròn đơn vị." height="330px" %}

## Bài tập

**Bài tập 1 (Nhận biết).** Cho $\dfrac{\pi}{2} < \alpha < \pi$ (góc phần tư thứ II). Xác định dấu của $\sin\alpha$, $\cos\alpha$, $\tan\alpha$.

<details>
<summary>Đáp án</summary>

Ở góc phần tư II ($x < 0, y > 0$): $\sin\alpha > 0$, $\cos\alpha < 0$, $\tan\alpha < 0$.

</details>

**Bài tập 2 (Thông hiểu).** Cho $\sin\alpha = \dfrac{3}{5}$ và $\dfrac{\pi}{2} < \alpha < \pi$. Tính $\cos\alpha$ và $\tan\alpha$.

<details>
<summary>Đáp án</summary>

$\cos^2\alpha = 1 - \dfrac{9}{25} = \dfrac{16}{25}$. Vì $\dfrac{\pi}{2} < \alpha < \pi$ nên $\cos\alpha < 0 \implies \cos\alpha = -\dfrac{4}{5}$.
Suy ra $\tan\alpha = \dfrac{3/5}{-4/5} = -\dfrac{3}{4}$.

</details>

**Bài tập 3 (Vận dụng).** Cho $\tan\alpha = 2$. Tính giá trị biểu thức $P = \dfrac{3\sin\alpha - 2\cos\alpha}{\sin\alpha + 4\cos\alpha}$.

<details>
<summary>Đáp án</summary>

Vì $\tan\alpha = 2$ nên $\cos\alpha \neq 0$. Chia cả tử và mẫu cho $\cos\alpha$:
$P = \dfrac{3\tan\alpha - 2}{\tan\alpha + 4} = \dfrac{3 \cdot 2 - 2}{2 + 4} = \dfrac{4}{6} = \dfrac{2}{3}$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- **Trục $\cos$** nằm ngang ($Ox$); **trục $\sin$** thẳng đứng ($Oy$).
- Luôn xét **góc phần tư** để chọn đúng dấu `+` hay `-` khi khai căn $\cos\alpha = \pm\sqrt{1 - \sin^2\alpha}$.
</div>
