---
layout: thtt_article
title: "Một cách giải khác bài T5/483 & Math Jokes"
slug: 14-ban-doc-trao-doi
section: "Bạn đọc trao đổi"
author: "Phan Thị Bạch Hường (GV THCS Cao Xuân Huy, Diễn Châu, Nghệ An)"
issue: 493
month: "07"
year: 2018
magazine_pages: "43"
pages: [45]
lang: vi
permalink: /thtt/493/14-ban-doc-trao-doi/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/493/photos/header-ban-doc-trao-doi.webp' | relative_url }}" alt="Chuyên mục Bạn đọc trao đổi">
</figure>

Sau khi đọc cách giải một bài toán trong Tạp chí TH&amp;TT số 487, tôi xin được nêu thêm một cách giải khác đối với học sinh THCS bằng cách áp dụng tính chất đồng biến và nghịch biến của hàm số bậc nhất $y = ax + b$ để bạn đọc tham khảo.

**Bài T5/483.** *Cho các số thực $a, b, c$ thỏa mãn điều kiện $a + b + c = 3$ và $abc \ge -4$. Chứng minh rằng:*

$$3(abc + 4) \ge 5(ab + bc + ca).$$

**Lời giải khác.** Do $a + b + c = 3$ nên trong ba số $a, b, c$ có ít nhất một số dương.

Giả sử $a > 0$, từ giả thiết $abc \ge -4 \Rightarrow bc \ge -\dfrac{4}{a}$.

Ta có: $bc \le \dfrac{(b + c)^2}{4}$ nên $bc \le \dfrac{(3 - a)^2}{4}$ (do $a + b + c = 3$).

Xét $A = (3abc + 4) - 5(ab + bc + ca)$ (tức $A = 3(abc + 4) - 5(ab + bc + ca)$). Đặt $bc = t$ ta có:

$$f(t) = 3at + 12 - 5t - 5a(3 - a) = (3a - 5)t - 15a + 5a^2 + 12,$$

với $\dfrac{-4}{a} \le t \le \dfrac{(3 - a)^2}{4}$.

- Xét $3a - 5 = 0$ hay $a = \dfrac{5}{3}$ thì lúc này $f(t) = -15\cdot\dfrac{5}{3} + 5\cdot\left(\dfrac{5}{3}\right)^2 + 12 = \dfrac{8}{9} > 0$.
- Xét $3a - 5 \neq 0$ khi đó $f(t)$ là hàm số bậc nhất đối với $t$ và $\dfrac{-4}{a} \le t \le \dfrac{(3 - a)^2}{4}$ nên để chứng minh $f(t) \ge 0$ ta cần chứng minh $f\left(\dfrac{-4}{a}\right) \ge 0$ và $f\left(\dfrac{(3 - a)^2}{4}\right) \ge 0$. Thật vậy, ta có:

$$f\left(\frac{-4}{a}\right) = \frac{-4}{a}(3a - 5) - 15a + 5a^2 + 12 = \frac{1}{a}(5a^3 - 15a^2 + 20) = \frac{5}{a}(a + 1)(a - 2)^2 \ge 0;$$

$$f\left(\frac{(3 - a)^2}{4}\right) = (3a - 5)\cdot\frac{(3 - a)^2}{4} - 15a + 5a^2 + 12 = \frac{3a^3 - 3a^2 - 3a + 3}{4} = \frac{3}{4}(a + 1)(a - 1)^2 \ge 0 \quad (\text{do } a > 0).$$

Suy ra $f(t) \ge 0$ với $\dfrac{-4}{a} \le t \le \dfrac{(3 - a)^2}{4}$.

Do vai trò $a, b, c$ trong biểu thức $A$ là bình đẳng nên $A \ge 0 \Leftrightarrow 3(abc + 4) \ge 5(ab + bc + ca)$.

## Math Jokes

**"What is $\pi$?"**

- A mathematician: *"$\pi$ is the ratio of the circumference of a circle to its diameter."*
- A computer programmer: *"$\pi$ is 3.141592653589 in double precision."*
- A physicist: *"$\pi$ is 3.14159 plus or minus 0.000005."*
- An engineer: *"$\pi$ is about 22/7."*
- A nutritionist: *"Pie is a healthy and delicious dessert!"*
