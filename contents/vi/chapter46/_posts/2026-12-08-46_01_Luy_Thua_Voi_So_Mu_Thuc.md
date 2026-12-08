---
layout: post
title: "Luỹ thừa với số mũ thực"
chapter: '46'
order: 1
lang: vi
categories:
- chapter46
lesson_type: required
excerpt: "Mở rộng khái niệm luỹ thừa sang số mũ nguyên âm, số mũ hữu tỉ (căn bậc n) và số mũ thực, cùng các tính chất phép tính."
---

Ở cấp THCS ta đã biết $2^3 = 8$. Nhưng $2^{-3}$, $2^{1/2}$ hay $2^{\sqrt{2}}$ có nghĩa là gì? Bằng cách ghép dần từ số mũ nguyên âm $\to$ phân số (căn bậc $n$) $\to$ giới hạn dãy số hữu tỉ, toán học định nghĩa nhất quán luỹ thừa $a^\alpha$ cho **mọi số mũ thực $\alpha \in \mathbb{R}$** mà vẫn giữ nguyên toàn bộ năm quy tắc nhân, chia, luỹ thừa tầng!

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- tính được luỹ thừa với số mũ nguyên âm ($a^{-n} = \dfrac{1}{a^n}$) và số mũ hữu tỉ ($a^{m/n} = \sqrt[n]{a^m}$);
- nắm vững điều kiện cơ số $a$ tương ứng với từng loại số mũ;
- rút gọn các biểu thức chứa luỹ thừa số mũ thực và căn thức.

</div>

## Mở rộng khái niệm luỹ thừa

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Các loại số mũ).**
- **Số mũ $0$ và nguyên âm** ($a \neq 0, n \in \mathbb{N}^*$): $a^0 = 1$, $\;a^{-n} = \dfrac{1}{a^n}$.
- **Số mũ hữu tỉ** ($a > 0, m \in \mathbb{Z}, n \in \mathbb{N}^*, n \ge 2$): $a^{\frac{m}{n}} = \sqrt[n]{a^m}$.
- **Số mũ thực $\alpha$** ($a > 0$): xác định bằng giới hạn $a^\alpha = \lim_{n \to \infty} a^{r_n}$ với $(r_n)$ là dãy số hữu tỉ tiến về $\alpha$.
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Chú ý điều kiện cơ số $a$!** Khi số mũ là số hữu tỉ không nguyên (như $x^{1/2}$) hay số vô tỉ ($x^\pi$), biểu thức chỉ xét với **cơ số dương $a > 0$**. Tất cả các quy tắc $a^\alpha a^\beta = a^{\alpha + \beta}$, $\dfrac{a^\alpha}{a^\beta} = a^{\alpha - \beta}$, $(a^\alpha)^\beta = a^{\alpha\beta}$ đều giữ nguyên!
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Tính:
1. $27^{\frac{2}{3}} = \left(3^3\right)^{\frac{2}{3}} = 3^2 = 9$.
2. $\left(\dfrac{1}{16}\right)^{-0{,}75} = \left(2^{-4}\right)^{-\frac{3}{4}} = 2^3 = 8$.
3. Rút gọn với $a > 0$: $a^{\frac{1}{3}} \cdot \sqrt{a} = a^{\frac{1}{3}} \cdot a^{\frac{1}{2}} = a^{\frac{1}{3} + \frac{1}{2}} = a^{\frac{5}{6}}$.
</div>

## Bài tập

**Bài tập 1 (Nhận biết).** Tính giá trị biểu thức: $P = 8^{\frac{1}{3}} + 16^{-\frac{1}{2}}$.

<details>
<summary>Đáp án</summary>

$8^{\frac{1}{3}} = 2$; $\;16^{-\frac{1}{2}} = \dfrac{1}{\sqrt{16}} = \dfrac{1}{4}$. Vậy $P = 2 + \dfrac{1}{4} = \dfrac{9}{4}$.

</details>

**Bài tập 2 (Thông hiểu).** Viết biểu thức $\sqrt{a \sqrt[3]{a}}$ ($a > 0$) dưới dạng luỹ thừa với số mũ hữu tỉ.

<details>
<summary>Đáp án</summary>

$\sqrt{a \cdot a^{1/3}} = \sqrt{a^{4/3}} = \left(a^{4/3}\right)^{1/2} = a^{2/3}$.

</details>

**Bài tập 3 (Vận dụng).** Rút gọn biểu thức ($a > 0$): $Q = \dfrac{a^{\sqrt{3}+1} \cdot a^{2-\sqrt{3}}}{\left(a^{\sqrt{2}-1}\right)^{\sqrt{2}+1}}$.

<details>
<summary>Đáp án</summary>

Tử số: $a^{(\sqrt{3}+1) + (2-\sqrt{3})} = a^3$.
Mẫu số: $a^{(\sqrt{2}-1)(\sqrt{2}+1)} = a^{2-1} = a^1 = a$.
Vậy $Q = \dfrac{a^3}{a} = a^2$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- $a^{-n} = \dfrac{1}{a^n}$; $\;a^{m/n} = \sqrt[n]{a^m}$ ($a > 0$).
- Luỹ thừa mũ thực vẫn giữ nguyên $5$ quy tắc cộng, trừ, nhân số mũ như ở cấp 2.
</div>
