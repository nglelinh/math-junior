---
layout: post
title: "Luỹ thừa với số mũ tự nhiên của một số hữu tỉ"
chapter: '08'
order: 3
lang: vi
categories:
- chapter08
lesson_type: required
excerpt: "Định nghĩa luỹ thừa số hữu tỉ, các quy tắc nhân chia hai luỹ thừa cùng cơ số, luỹ thừa của luỹ thừa, tích và thương."
---

Ở lớp 6 ta đã quen với $2^5$ hay $10^3$. Khi cơ số không còn là số nguyên mà là phân số như $\left(\dfrac{1}{2}\right)^{10}$ hay $\left(-0{,}5\right)^4$, các quy tắc luỹ thừa giúp rút gọn phép tính hàng chục bước xuống còn vài dòng.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- tính luỹ thừa với số mũ tự nhiên của một số hữu tỉ âm hoặc dương;
- vận dụng năm công thức luỹ thừa: nhân/chia cùng cơ số, luỹ thừa của luỹ thừa, luỹ thừa của một tích và một thương;
- rút gọn các biểu thức phân số chứa nhiều luỹ thừa bằng cách đưa về cùng cơ số nhỏ nhất.

</div>

## Định nghĩa luỹ thừa của số hữu tỉ

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Luỹ thừa bậc $n$).** Với số hữu tỉ $x$ và số tự nhiên $n > 1$:

$$x^n = \underbrace{x \cdot x \cdot \ldots \cdot x}_{n\text{ thừa số}}.$$

Quy ước: $x^1 = x$, và với $x \neq 0$ thì $x^0 = 1$.
</div>

Nếu $x = \dfrac{a}{b}$ ($b \neq 0$), thì $\left(\dfrac{a}{b}\right)^n = \dfrac{a^n}{b^n}$. Chú ý dấu của cơ số âm: luỹ thừa bậc **chẵn** của số âm là số **dương**, còn bậc **lẻ** là số **âm**.

<div class="textbook-example" markdown="1">
**Ví dụ 1.**
$$\left(-\dfrac{2}{3}\right)^2 = \dfrac{(-2)^2}{3^2} = \dfrac{4}{9}, \qquad \left(-\dfrac{2}{3}\right)^3 = \dfrac{(-2)^3}{3^3} = -\dfrac{8}{27}, \qquad \left(-2026\right)^0 = 1.$$
</div>

## Các phép tính với luỹ thừa

<div class="textbook-theorem" markdown="1">
**Tính chất 1 (Năm quy tắc luỹ thừa).** Với $x, y \in \mathbb{Q}$ và $m, n \in \mathbb{N}$:

1. **Nhân cùng cơ số:** $x^m \cdot x^n = x^{m + n}$.
2. **Chia cùng cơ số** ($x \neq 0, m \ge n$): $x^m : x^n = x^{m - n}$.
3. **Luỹ thừa của luỹ thừa:** $\left(x^m\right)^n = x^{m \cdot n}$.
4. **Luỹ thừa của một tích:** $(x \cdot y)^n = x^n \cdot y^n$.
5. **Luỹ thừa của một thương** ($y \neq 0$): $\left(\dfrac{x}{y}\right)^n = \dfrac{x^n}{y^n}$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2.** Rút gọn biểu thức:

1. $\left[\left(-\dfrac{1}{2}\right)^2\right]^3 = \left(-\dfrac{1}{2}\right)^6 = \dfrac{1}{64}$.
2. $\dfrac{4^5 \cdot 9^4}{6^8} = \dfrac{(2^2)^5 \cdot (3^2)^4}{(2 \cdot 3)^8} = \dfrac{2^{10} \cdot 3^8}{2^8 \cdot 3^8} = 2^{10 - 8} \cdot 1 = 2^2 = 4$.
</div>

## Bài tập

**Bài tập 1 (Nhận biết).** Viết kết quả dưới dạng một luỹ thừa: a) $\left(\dfrac{3}{5}\right)^4 \cdot \left(\dfrac{3}{5}\right)^3$; b) $\left(-0{,}2\right)^7 : \left(-0{,}2\right)^5$.

<details>
<summary>Đáp án</summary>

a) $\left(\dfrac{3}{5}\right)^{4 + 3} = \left(\dfrac{3}{5}\right)^7$.
b) $\left(-0{,}2\right)^{7 - 5} = \left(-0{,}2\right)^2 = 0{,}04$.

</details>

**Bài tập 2 (Thông hiểu).** Tính nhanh: $8^4 \cdot \left(\dfrac{1}{4}\right)^4$.

<details>
<summary>Đáp án</summary>

Dùng quy tắc $(x \cdot y)^n = x^n \cdot y^n$ theo chiều ngược lại:
$8^4 \cdot \left(\dfrac{1}{4}\right)^4 = \left(8 \cdot \dfrac{1}{4}\right)^4 = 2^4 = 16$.

</details>

**Bài tập 3 (Vận dụng).** Tìm số tự nhiên $n$ biết $\left(\dfrac{1}{2}\right)^n = \dfrac{1}{64}$.

<details>
<summary>Đáp án</summary>

Vì $64 = 2^6$ nên $\dfrac{1}{64} = \left(\dfrac{1}{2}\right)^6$. Suy ra $n = 6$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Nhớ cặp quy tắc cùng cơ số: nhân thì **cộng** số mũ, chia thì **trừ** số mũ, luỹ thừa tầng thì **nhân** số mũ.
- Khi có tích/thương hai luỹ thừa **cùng số mũ**, có thể gộp chung vào một ngoặc: $a^n b^n = (ab)^n$.
</div>
