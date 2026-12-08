---
layout: post
title: "Dấu của tam thức bậc hai và bất phương trình bậc hai"
chapter: '38'
order: 3
lang: vi
categories:
- chapter38
lesson_type: required
excerpt: "Định lí về dấu của tam thức bậc hai f(x) = ax² + bx + c đọc trực tiếp từ đồ thị parabola và cách giải bất phương trình bậc hai."
---

Muốn biết khi nào $x^2 - 5x + 4 < 0$, ta không thể chuyển vế chia $x$ như bậc nhất. Chỉ cần nhìn hình ảnh đồ thị parabola $y = x^2 - 5x + 4$: phần đồ thị nằm **phía trên** trục hoành có $y > 0$, phần nằm **phía dưới** có $y < 0$! Quy tắc **"Trong trái, ngoài cùng"** là tóm tắt hoàn hảo cho hiện tượng hình học này.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- nắm vững **định lí về dấu của tam thức bậc hai** $f(x) = ax^2 + bx + c$ ($a \neq 0$) theo ba trường hợp của $\Delta$;
- giải thành thạo **bất phương trình bậc hai** một ẩn;
- tìm điều kiện tham số $m$ để tam thức bậc hai luôn dương hoặc luôn âm trên $\mathbb{R}$.

</div>

## Định lí về dấu của tam thức bậc hai

Cho tam thức bậc hai $f(x) = ax^2 + bx + c$ ($a \neq 0$) có biệt thức $\Delta = b^2 - 4ac$:

<div class="textbook-theorem" markdown="1">
**Định lí 1 (Dấu của tam thức bậc hai).**
1. Nếu **$\Delta < 0$**: $f(x)$ **luôn cùng dấu với hệ số $a$** với mọi $x \in \mathbb{R}$.
2. Nếu **$\Delta = 0$**: $f(x)$ **cùng dấu với hệ số $a$** với mọi $x \neq -\dfrac{b}{2a}$, và $f\left(-\dfrac{b}{2a}\right) = 0$.
3. Nếu **$\Delta > 0$**: $f(x)$ có hai nghiệm phân biệt $x_1 < x_2$. Khi đó quy tắc **"Trong trái, ngoài cùng"**:
   - Trong khoảng $(x_1; x_2)$: $f(x)$ **trái dấu** với $a$;
   - Ngoài khoảng $(-\infty; x_1) \cup (x_2; +\infty)$: $f(x)$ **cùng dấu** với $a$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Giải bất phương trình: $-x^2 + 5x - 6 \ge 0$.

- Tam thức $f(x) = -x^2 + 5x - 6$ có $a = -1 < 0$ và $\Delta = 25 - 24 = 1 > 0$, có hai nghiệm $x_1 = 2, x_2 = 3$.
- Áp dụng "Trong trái, ngoài cùng": trong đoạn $[2; 3]$ thì $f(x)$ trái dấu với $a = -1$, tức $f(x) \ge 0$.
- Vậy tập nghiệm là $S = [2; 3]$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Điều kiện luôn dương trên $\mathbb{R}$).** Với $a \neq 0$:
$$ax^2 + bx + c > 0 \;\forall x \in \mathbb{R} \iff \begin{cases} a > 0 \\ \Delta < 0. \end{cases}$$
</div>

## Bài tập

**Bài tập 1 (Nhận biết).** Giải bất phương trình: $x^2 - 6x + 8 < 0$.

<details>
<summary>Đáp án</summary>

Nghiệm của $x^2 - 6x + 8 = 0$ là $x_1 = 2, x_2 = 4$, có $a = 1 > 0$.
Trong khoảng $(2; 4)$ tam thức trái dấu với $a$ nên âm. Tập nghiệm $S = (2; 4)$.

</details>

**Bài tập 2 (Thông hiểu).** Giải bất phương trình: $2x^2 - 5x + 2 \ge 0$.

<details>
<summary>Đáp án</summary>

Hai nghiệm: $x_1 = \dfrac{1}{2}, x_2 = 2$; $a = 2 > 0$.
Ngoài khoảng hai nghiệm tam thức cùng dấu dương: $S = \left(-\infty; \dfrac{1}{2}\right] \cup [2; +\infty)$.

</details>

**Bài tập 3 (Vận dụng).** Tìm các giá trị của $m$ để $f(x) = x^2 - 2mx + m + 2 > 0$ với mọi $x \in \mathbb{R}$.

<details>
<summary>Đáp án</summary>

Vì $a = 1 > 0$ sẵn có, điều kiện là $\Delta' < 0 \iff (-m)^2 - 1 \cdot (m + 2) < 0 \iff m^2 - m - 2 < 0$.
Giải bất phương trình bậc hai biến $m$ (nghiệm $-1$ và $2$): $-1 < m < 2$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- $\Delta < 0 \implies$ luôn cùng dấu $a$.
- $\Delta > 0 \implies$ **"Trong trái, ngoài cùng"** (trong khoảng $2$ nghiệm trái dấu $a$, ngoài khoảng cùng dấu $a$).
</div>
