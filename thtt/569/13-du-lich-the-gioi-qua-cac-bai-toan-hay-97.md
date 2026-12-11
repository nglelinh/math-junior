---
layout: thtt_article
title: "Du lịch thế giới qua các bài toán hay — Giải bài toán 97 & Đề bài toán 99"
slug: "13-du-lich-the-gioi-qua-cac-bai-toan-hay-97"
section: "Du lịch thế giới qua các bài toán hay"
author: "Như Hoàng & Khánh Hữu"
issue: 569
month: 11
year: 2024
magazine_pages: "46"
lang: vi
permalink: /thtt/569/13-du-lich-the-gioi-qua-cac-bai-toan-hay-97/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/569/photos/sec-dulich.webp' | relative_url }}" alt="Chuyên mục Du lịch thế giới qua các bài toán hay">
</figure>

### Giải bài toán 97

**Bài toán 97.** *Cho hệ phương trình $n$ ẩn $x_1, x_2, \ldots, x_n$:*
$$\begin{cases}
ax_1^2 + bx_1 + c = x_2 \\
ax_2^2 + bx_2 + c = x_3 \\
\cdots \\
ax_{n-1}^2 + bx_{n-1} + c = x_n \\
ax_n^2 + bx_n + c = x_1,
\end{cases}$$
*trong đó $a, b, c \in \mathbb{R}$ và $a \neq 0$. Chứng minh rằng:*
a) *Hệ vô nghiệm thực nếu $(b - 1)^2 - 4ac < 0$.*
b) *Hệ có nghiệm thực duy nhất nếu $(b - 1)^2 - 4ac = 0$.*
c) *Hệ có hơn một nghiệm thực nếu $(b - 1)^2 - 4ac > 0$.* *(Đính chính lỗi in ở ý c của số 567).*

**Lời giải.** Xét tam thức bậc hai $f(z) = az^2 + (b - 1)z + c$. Trừ hai vế mỗi phương trình cho $x_i$ rồi đặt $y_i = x_{i+1} - x_i$ (với $x_{n+1} \equiv x_1$), hệ trở thành:
$$f(x_i) = y_i \quad (i = 1, 2, \ldots, n) \qquad (2),$$
với điều kiện tổng $y_1 + y_2 + \dots + y_n = 0$ $(3)$.

Xét trường hợp $a > 0$ (trường hợp $a < 0$ làm tương tự):
- a) Nếu $(b - 1)^2 - 4ac < 0$ thì $f(z) > 0,\; \forall z \in \mathbb{R}$, suy ra $y_i > 0,\; \forall i$, mâu thuẫn với $(3)$. Vậy hệ vô nghiệm thực.
- b) Nếu $(b - 1)^2 - 4ac = 0$ thì $f(z) \ge 0,\; \forall z$ và $f(z) = 0 \Leftrightarrow z = z_0 = \dfrac{1 - b}{2a}$. Từ $(2)$ có $y_i \ge 0$, kết hợp $(3)$ suy ra $y_1 = y_2 = \dots = y_n = 0$, tức $x_1 = x_2 = \dots = x_n = \dfrac{1 - b}{2a}$ là nghiệm duy nhất.
- c) Nếu $(b - 1)^2 - 4ac > 0$ thì $f(z) = 0$ có hai nghiệm phân biệt $z_{1,2} = \dfrac{1 - b \mp \sqrt{(b - 1)^2 - 4ac}}{2a}$. Khi đó hai bộ $x_1 = \dots = x_n = z_1$ và $x_1 = \dots = x_n = z_2$ là hai nghiệm thực phân biệt của hệ.

*Nhận xét (Như Hoàng):* Bạn Nguyễn Hùng Cường (TX. An Nhơn, Bình Định) đã có lời giải đúng tương tự.

---

### Bài tập đề nghị — Bài toán 99

**Bài toán 99.** *Gọi $X, Y, Z$ là chân các đường phân giác trong của $\triangle ABC$. Đường tròn ngoại tiếp $\triangle XYZ$ cắt các cạnh $AB, BC, CA$ tạo thành ba đoạn thẳng. Chứng minh rằng tổng độ dài hai đoạn thẳng trong số đó bằng độ dài đoạn thẳng thứ ba.*
*(Gửi lời giải về Tòa soạn TH&TT trước ngày 31/12/2024).*
— *Khánh Hữu (Hà Nội)*
