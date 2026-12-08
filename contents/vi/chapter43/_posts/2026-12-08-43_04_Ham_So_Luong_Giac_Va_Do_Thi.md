---
layout: post
title: "Hàm số lượng giác và đồ thị"
chapter: '43'
order: 4
lang: vi
categories:
- chapter43
lesson_type: required
excerpt: "Tính chẵn lẻ, tính tuần hoàn và đồ thị hình sin của bốn hàm số lượng giác y = sin x, cos x, tan x, cot x."
---

Sóng âm thanh, dòng điện xoay chiều, nhịp thuỷ triều lên xuống hay dao động của con lắc đồng hồ đều lặp đi lặp lại đều đặn theo thời gian. Những hiện tượng tuần hoàn đó đều được mô tả bằng **hàm số lượng giác** với đường cong hình sin uốn lượn mềm mại.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- xác định **tập xác định**, **tập giá trị**, tính **chẵn – lẻ** và **chu kì tuần hoàn** của $4$ hàm số $\sin x, \cos x, \tan x, \cot x$;
- nhận biết hình dạng đồ thị và khoảng đồng biến, nghịch biến trên một chu kì;
- giải bài toán tìm giá trị lớn nhất, giá trị nhỏ nhất dựa vào $-1 \le \sin x, \cos x \le 1$.

</div>

## Tính chất của bốn hàm số lượng giác

| Hàm số | Tập xác định | Tập giá trị | Chẵn / Lẻ | Chu kì |
|---|---|---|---|---|
| $y = \sin x$ | $\mathbb{R}$ | $[-1; 1]$ | **Lẻ** | $2\pi$ |
| $y = \cos x$ | $\mathbb{R}$ | $[-1; 1]$ | **Chẵn** | $2\pi$ |
| $y = \tan x$ | $\mathbb{R} \setminus \left\{\dfrac{\pi}{2} + k\pi\right\}$ | $\mathbb{R}$ | **Lẻ** | $\pi$ |
| $y = \cot x$ | $\mathbb{R} \setminus \{k\pi\}$ | $\mathbb{R}$ | **Lẻ** | $\pi$ |

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Tìm giá trị lớn nhất và nhỏ nhất của hàm số $y = 3\sin 2x + 5$.

Vì $-1 \le \sin 2x \le 1$ với mọi $x \in \mathbb{R}$, nhân với $3$ rồi cộng $5$:
$$-3 + 5 \le 3\sin 2x + 5 \le 3 + 5 \implies 2 \le y \le 8.$$
Vậy $y_{\max} = 8$ (khi $\sin 2x = 1$) và $y_{\min} = 2$ (khi $\sin 2x = -1$).
</div>

## Minh hoạ: Sóng điều hoà $y = A\sin(\omega x + \varphi)$

Hãy thay đổi biên độ $A$, tần số góc $\omega$ và pha ban đầu $\varphi$ để quan sát sóng chạy mượt mà và thấy chu kì $T = \dfrac{2\pi}{\omega}$ cùng biên độ $[-A; A]$ thay đổi theo:

{% include interactive-frame.html path="interactives/chapter43/sinusoid-sliders.html" title="Minh hoạ: Đồ thị sóng điều hoà" description="Điều chỉnh biên độ A, tần số ω, pha φ để xem đồ thị sóng sin chuyển động." height="310px" %}

## Bài tập

**Bài tập 1 (Nhận biết).** Tìm tập xác định của hàm số $y = \dfrac{1}{\sin x - 1}$.

<details>
<summary>Đáp án</summary>

Điều kiện $\sin x \neq 1 \iff x \neq \dfrac{\pi}{2} + k2\pi$ ($k \in \mathbb{Z}$).

</details>

**Bài tập 2 (Thông hiểu).** Hàm số $y = x \cdot \cos x$ là hàm số chẵn hay hàm số lẻ?

<details>
<summary>Đáp án</summary>

$f(-x) = (-x)\cos(-x) = -x\cos x = -f(x)$, nên đây là **hàm số lẻ**.

</details>

**Bài tập 3 (Vận dụng).** Tìm giá trị lớn nhất và nhỏ nhất của $y = 2\cos^2 x - 1$ trên $\mathbb{R}$.

<details>
<summary>Đáp án</summary>

Vì $0 \le \cos^2 x \le 1$ nên $-1 \le 2\cos^2 x - 1 \le 1$ (hoặc nhận ra $2\cos^2 x - 1 = \cos 2x \in [-1; 1]$). Vậy $y_{\max} = 1$, $y_{\min} = -1$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Chỉ có **$y = \cos x$ là hàm chẵn** (đồ thị đối xứng qua $Oy$), ba hàm còn lại đều là hàm lẻ.
- $\sin x, \cos x$ tuần hoàn chu kì $2\pi$ và luôn bị chặn trong $[-1; 1]$.
</div>
