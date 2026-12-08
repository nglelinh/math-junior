---
layout: post
title: "Công thức lượng giác"
chapter: '43'
order: 3
lang: vi
categories:
- chapter43
lesson_type: required
excerpt: "Công thức cộng, công thức nhân đôi, công thức hạ bậc, biến đổi tích thành tổng và tổng thành tích."
---

Làm sao tính chính xác $\cos 15^\circ$ không dùng máy tính? Tách $15^\circ = 45^\circ - 30^\circ$! Nhờ **công thức cộng**, từ ba góc đặc biệt $30^\circ, 45^\circ, 60^\circ$ ta tính được giá trị lượng giác của hàng loạt góc khác, đồng thời đẻ ra bộ công thức **nhân đôi**, **hạ bậc** và **biến đổi tổng – tích** dùng xuyên suốt lớp 11–12.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- ghi nhớ và áp dụng **công thức cộng** ($\sin(a \pm b), \cos(a \pm b), \tan(a \pm b)$);
- suy ra và sử dụng **công thức nhân đôi** và **công thức hạ bậc**;
- thực hiện biến đổi **tích thành tổng** và **tổng thành tích** để rút gọn biểu thức, giải phương trình.

</div>

## Công thức cộng, nhân đôi và hạ bậc

<div class="textbook-theorem" markdown="1">
**Định lí 1 (Công thức cộng).**
$$\cos(a - b) = \cos a\cos b + \sin a\sin b, \qquad \cos(a + b) = \cos a\cos b - \sin a\sin b.$$
$$\sin(a + b) = \sin a\cos b + \cos a\sin b, \qquad \sin(a - b) = \sin a\cos b - \cos a\sin b.$$
$$\tan(a \pm b) = \dfrac{\tan a \pm \tan b}{1 \mp \tan a\tan b}.$$
</div>

*(Mẹo nhớ: "Sin thì sin cos, cos sin; Cos thì cos cos, sin sin dấu trừ!")*

<div class="textbook-theorem" markdown="1">
**Định lí 2 (Công thức nhân đôi và hạ bậc).** Cho $b = a$ vào công thức cộng:
- **Nhân đôi:** $\sin 2a = 2\sin a\cos a$; $\quad \cos 2a = \cos^2 a - \sin^2 a = 2\cos^2 a - 1 = 1 - 2\sin^2 a$; $\quad \tan 2a = \dfrac{2\tan a}{1 - \tan^2 a}$.
- **Hạ bậc:** $\cos^2 a = \dfrac{1 + \cos 2a}{2}$; $\quad \sin^2 a = \dfrac{1 - \cos 2a}{2}$.
</div>

## Biến đổi tích thành tổng và tổng thành tích

- **Tích thành tổng:** $\cos a\cos b = \dfrac{1}{2}[\cos(a - b) + \cos(a + b)]$; $\;\sin a\sin b = \dfrac{1}{2}[\cos(a - b) - \cos(a + b)]$; $\;\sin a\cos b = \dfrac{1}{2}[\sin(a + b) + \sin(a - b)]$.
- **Tổng thành tích:** $\cos u + \cos v = 2\cos\dfrac{u+v}{2}\cos\dfrac{u-v}{2}$; $\;\cos u - \cos v = -2\sin\dfrac{u+v}{2}\sin\dfrac{u-v}{2}$; $\;\sin u \pm \sin v = 2\sin\dfrac{u \pm v}{2}\cos\dfrac{u \mp v}{2}$.

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Tính $\cos 15^\circ = \cos(45^\circ - 30^\circ)$:

$$\cos 15^\circ = \cos 45^\circ\cos 30^\circ + \sin 45^\circ\sin 30^\circ = \dfrac{\sqrt{2}}{2}\cdot\dfrac{\sqrt{3}}{2} + \dfrac{\sqrt{2}}{2}\cdot\dfrac{1}{2} = \dfrac{\sqrt{6} + \sqrt{2}}{4}.$$
</div>

## Bài tập

**Bài tập 1 (Nhận biết).** Cho $\sin a = \dfrac{3}{5}$ và $\cos a = \dfrac{4}{5}$. Tính $\sin 2a$ và $\cos 2a$.

<details>
<summary>Đáp án</summary>

$\sin 2a = 2 \cdot \dfrac{3}{5} \cdot \dfrac{4}{5} = \dfrac{24}{25}$; $\;\cos 2a = \left(\dfrac{4}{5}\right)^2 - \left(\dfrac{3}{5}\right)^2 = \dfrac{7}{25}$.

</details>

**Bài tập 2 (Thông hiểu).** Rút gọn biểu thức: $A = \dfrac{\sin 3x + \sin x}{\cos 3x + \cos x}$.

<details>
<summary>Đáp án</summary>

Áp dụng công thức tổng thành tích:
$A = \dfrac{2\sin 2x\cos x}{2\cos 2x\cos x} = \tan 2x$ (với $\cos x \neq 0, \cos 2x \neq 0$).

</details>

**Bài tập 3 (Vận dụng).** Chứng minh $\sin^4 x + \cos^4 x = 1 - \dfrac{1}{2}\sin^2 2x$.

<details>
<summary>Đáp án</summary>

$\sin^4 x + \cos^4 x = (\sin^2 x + \cos^2 x)^2 - 2\sin^2 x\cos^2 x = 1 - \dfrac{1}{2}(2\sin x\cos x)^2 = 1 - \dfrac{1}{2}\sin^2 2x$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Nhớ công thức cộng $\to$ suy ra ngay **nhân đôi** (đặt $b = a$) và **hạ bậc** (rút $\cos^2 a, \sin^2 a$ từ $\cos 2a$).
</div>
