---
layout: post
title: "Các quy tắc tính đạo hàm"
chapter: '47'
order: 2
lang: vi
categories:
- chapter47
lesson_type: required
excerpt: "Bảng đạo hàm các hàm số sơ cấp cơ bản, quy tắc tính đạo hàm tổng, hiệu, tích, thương và đạo hàm của hàm hợp."
---

Tính đạo hàm bằng giới hạn rất tốn công nếu gặp hàm số dài như $y = (2x^3 - 5x)\sin x$. Rất may, chỉ từ định nghĩa giới hạn đó, ta chứng minh được một bộ **công thức và quy tắc tính đạo hàm** siêu tốc — biến mọi bài tính đạo hàm phức tạp thành vài phép biến đổi đại số gọn nhẹ!

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- ghi nhớ bảng đạo hàm của các hàm sơ cấp cơ bản ($x^n, \sqrt{x}, \sin x, \cos x, \tan x, \cot x, e^x, a^x, \ln x, \log_a x$);
- áp dụng thành thạo quy tắc đạo hàm của **tổng, hiệu, tích, thương**;
- vận dụng quy tắc **đạo hàm hàm hợp** $[f(u(x))]' = f'(u) \cdot u'(x)$.

</div>

## Bảng đạo hàm sơ cấp và quy tắc tính

| Hàm sơ cấp | Đạo hàm | Hàm hợp $u = u(x)$ |
|---|---|---|
| $C' = 0$ ($C$ hằng số) | $(x^n)' = n x^{n-1}$ | $(u^n)' = n u^{n-1} \cdot u'$ |
| $(\sqrt{x})' = \dfrac{1}{2\sqrt{x}}$ ($x > 0$) | $\left(\dfrac{1}{x}\right)' = -\dfrac{1}{x^2}$ | $(\sqrt{u})' = \dfrac{u'}{2\sqrt{u}}$ |
| $(\sin x)' = \cos x$ | $(\cos x)' = -\sin x$ | $(\sin u)' = u'\cos u$; $\;(\cos u)' = -u'\sin u$ |
| $(\tan x)' = \dfrac{1}{\cos^2 x}$ | $(\cot x)' = -\dfrac{1}{\sin^2 x}$ | $(\tan u)' = \dfrac{u'}{\cos^2 u}$ |
| $(e^x)' = e^x$ | $(a^x)' = a^x \ln a$ | $(e^u)' = u' e^u$; $\;(a^u)' = u' a^u \ln a$ |
| $(\ln x)' = \dfrac{1}{x}$ ($x > 0$) | $(\log_a x)' = \dfrac{1}{x \ln a}$ | $(\ln u)' = \dfrac{u'}{u}$ |

<div class="textbook-theorem" markdown="1">
**Quy tắc 1 (Tổng, hiệu, tích, thương).**
- $(u \pm v)' = u' \pm v'$; $\quad (k u)' = k u'$.
- **Tích:** $(u \cdot v)' = u'v + u v'$.
- **Thương** ($v \neq 0$): $\left(\dfrac{u}{v}\right)' = \dfrac{u'v - u v'}{v^2}$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Tính đạo hàm của các hàm số sau:
1. $y = x^3 - 4x^2 + 5x - 7 \implies y' = 3x^2 - 8x + 5$.
2. $y = \sin(3x + 1) \implies y' = (3x + 1)'\cos(3x + 1) = 3\cos(3x + 1)$.
3. $y = \dfrac{2x + 1}{x - 1} \implies y' = \dfrac{2(x - 1) - (2x + 1)\cdot 1}{(x - 1)^2} = \dfrac{-3}{(x - 1)^2}$.
</div>

## Bài tập

**Bài tập 1 (Nhận biết).** Tính đạo hàm của hàm số $y = 2x^4 - 3\cos x + e^x$.

<details>
<summary>Đáp án</summary>

$y' = 8x^3 + 3\sin x + e^x$ (chú ý $(\cos x)' = -\sin x$, nên $-3(-\sin x) = +3\sin x$).

</details>

**Bài tập 2 (Thông hiểu).** Tính đạo hàm của $y = x \cdot \ln x$ ($x > 0$).

<details>
<summary>Đáp án</summary>

Áp dụng quy tắc tích: $y' = (x)'\ln x + x(\ln x)' = 1\cdot\ln x + x \cdot \dfrac{1}{x} = \ln x + 1$.

</details>

**Bài tập 3 (Vận dụng).** Tính đạo hàm của hàm hợp $y = \sqrt{x^2 + 4x + 5}$.

<details>
<summary>Đáp án</summary>

$y' = \dfrac{(x^2 + 4x + 5)'}{2\sqrt{x^2 + 4x + 5}} = \dfrac{2x + 4}{2\sqrt{x^2 + 4x + 5}} = \dfrac{x + 2}{\sqrt{x^2 + 4x + 5}}$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- **Tích:** $(uv)' = u'v + uv'$; **Thương:** $\left(\dfrac{u}{v}\right)' = \dfrac{u'v - uv'}{v^2}$.
- **Hàm hợp:** luôn nhớ nhân thêm **$u'(x)$** vào kết quả!
</div>
