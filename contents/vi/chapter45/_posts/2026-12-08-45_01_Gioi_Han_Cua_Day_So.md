---
layout: post
title: "Giới hạn của dãy số"
chapter: '45'
order: 1
lang: vi
categories:
- chapter45
lesson_type: required
excerpt: "Giới hạn hữu hạn của dãy số, giới hạn vô cực và tổng của cấp số nhân lùi vô hạn giải quyết nghịch lí Zeno."
---

Khi $n$ tăng lên $100$, $1\,000$, $1\,000\,000$, dãy số $\dfrac{1}{n}$ nhỏ dần về $0$, còn tổng $\dfrac{1}{2} + \dfrac{1}{4} + \dfrac{1}{8} + \ldots$ cộng mãi vô hạn bước lại không vượt quá $1$ mà tiến sát về đúng $1$! Khái niệm **giới hạn** là cánh cửa đầu tiên bước vào thế giới **Giải tích**.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- nhận biết và tính các **giới hạn hữu hạn** cơ bản của dãy số ($\lim \dfrac{1}{n^k} = 0$, $\lim q^n = 0$ khi $\lvert q \rvert < 1$);
- tính giới hạn của phân thức $\dfrac{P(n)}{Q(n)}$ bằng cách chia cả tử và mẫu cho luỹ thừa bậc cao nhất của $n$;
- tính **tổng của cấp số nhân lùi vô hạn** $S = \dfrac{u_1}{1 - q}$ ($\lvert q \rvert < 1$).

</div>

## Giới hạn hữu hạn và vô cực của dãy số

<div class="textbook-theorem" markdown="1">
**Quy tắc 1 (Các giới hạn cơ bản).**
- $\lim_{n \to +\infty} \dfrac{c}{n^k} = 0$ ($k \in \mathbb{N}^*$, $c$ là hằng số).
- $\lim_{n \to +\infty} q^n = 0$ nếu $\lvert q \rvert < 1$; và $\lim q^n = +\infty$ nếu $q > 1$.
- $\lim_{n \to +\infty} c = c$.
</div>

**Mẹo tính giới hạn phân thức khi $n \to +\infty$:** Chia cả tử và mẫu cho $n^k$ với $k$ là **số mũ cao nhất của $n$** ở mẫu (hoặc ở cả tử và mẫu).

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Tính $\lim \dfrac{3n^2 - 5n + 1}{2n^2 + 7}$.

Chia cả tử và mẫu cho $n^2$:

$$\lim \dfrac{3 - \frac{5}{n} + \frac{1}{n^2}}{2 + \frac{7}{n^2}} = \dfrac{3 - 0 + 0}{2 + 0} = \dfrac{3}{2}.$$
</div>

## Cấp số nhân lùi vô hạn

<div class="textbook-theorem" markdown="1">
**Định lí 1 (Tổng cấp số nhân lùi vô hạn).** Cấp số nhân vô hạn $(u_n)$ có công bội $\lvert q \rvert < 1$ gọi là **cấp số nhân lùi vô hạn**, và tổng của nó là:

$$S = u_1 + u_2 + u_3 + \ldots = \dfrac{u_1}{1 - q}.$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Nghịch lí Zeno).** Tính tổng $S = \dfrac{1}{2} + \dfrac{1}{4} + \dfrac{1}{8} + \ldots + \dfrac{1}{2^n} + \ldots$

Đây là cấp số nhân lùi vô hạn với $u_1 = \dfrac{1}{2}$ và $q = \dfrac{1}{2}$ ($\lvert q \rvert < 1$), nên:
$S = \dfrac{1/2}{1 - 1/2} = 1$.
</div>

## Bài tập

**Bài tập 1 (Nhận biết).** Tính $\lim \dfrac{4n - 1}{2n + 3}$.

<details>
<summary>Đáp án</summary>

Chia tử và mẫu cho $n$: $\lim \dfrac{4 - \frac{1}{n}}{2 + \frac{3}{n}} = \dfrac{4}{2} = 2$.

</details>

**Bài tập 2 (Thông hiểu).** Tính $\lim \dfrac{2 \cdot 3^n + 5^n}{5^n - 4^n}$.

<details>
<summary>Đáp án</summary>

Chia cả tử và mẫu cho $5^n$ (cơ số lớn nhất):
$\lim \dfrac{2 \cdot \left(\frac{3}{5}\right)^n + 1}{1 - \left(\frac{4}{5}\right)^n} = \dfrac{0 + 1}{1 - 0} = 1$.

</details>

**Bài tập 3 (Vận dụng).** Viết số thập phân vô hạn tuần hoàn $0{,}272727\ldots = 0{,}(27)$ dưới dạng phân số tối giản bằng tổng cấp số nhân lùi vô hạn.

<details>
<summary>Đáp án</summary>

$0{,}(27) = \dfrac{27}{100} + \dfrac{27}{100^2} + \dfrac{27}{100^3} + \ldots$
Đây là cấp số nhân lùi vô hạn với $u_1 = \dfrac{27}{100}$ và $q = \dfrac{1}{100}$.
Tổng $S = \dfrac{27/100}{1 - 1/100} = \dfrac{27}{99} = \dfrac{3}{11}$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Chia cho $n^k$ bậc cao nhất (hoặc $a^n$ cơ số lớn nhất) để khử dạng vô định $\dfrac{\infty}{\infty}$.
- Tổng cấp số nhân lùi vô hạn ($\lvert q \rvert < 1$): $S = \dfrac{u_1}{1 - q}$.
</div>
