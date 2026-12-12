---
layout: thtt_article
title: "Du lịch thế giới qua các bài toán hay (Giải bài toán 97 – Đề bài toán 99)"
slug: "du-lich-the-gioi-qua-cac-bai-toan-hay-97-99"
section: "Du lịch thế giới qua các bài toán hay"
author: "Như Hoàng – Khánh Hữu"
issue: 569
month: 11
year: 2024
magazine_pages: "46"
pages: "46"
lang: vi
permalink: /thtt/569/du-lich-the-gioi-qua-cac-bai-toan-hay-97-99/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/569/photos/sec-du-lich.webp' | relative_url }}" alt="Chuyên mục Du lịch thế giới qua các bài toán hay">
</figure>

## Giải bài toán 97

*— Như Hoàng*

**BÀI TOÁN 97.** *Cho hệ phương trình của các ẩn số $x_1, x_2, \ldots, x_n$:*
$$\begin{cases} ax_1^2 + bx_1 + c = x_2 \\ ax_2^2 + bx_2 + c = x_3 \\ \cdots\cdots\cdots \\ ax_{n-1}^2 + bx_{n-1} + c = x_n \\ ax_n^2 + bx_n + c = x_1, \end{cases}$$
*trong đó $a, b, c \in \mathbb{R}$ và $a \neq 0$. Chứng minh rằng:*
- a) *Hệ không có nghiệm thực nếu $(b - 1)^2 - 4ac < 0$.*
- b) *Hệ có nghiệm duy nhất nếu $(b - 1)^2 - 4ac = 0$.*
- c) *Hệ có hơn một nghiệm thực nếu $(b - 1)^2 - 4ac > 0$.*

*(Ghi chú: Đề bài ở Số 567 đánh máy nhầm ở ý c) và được đính chính lại như trên.)*

*Lời giải.* Xét tam thức bậc hai $f(z) = az^2 + (b - 1)z + c$. Biến đổi hệ thành:
$$\begin{cases} ax_1^2 + (b - 1)x_1 + c = x_2 - x_1 \\ ax_2^2 + (b - 1)x_2 + c = x_3 - x_2 \\ \cdots\cdots\cdots \\ ax_n^2 + (b - 1)x_n + c = x_1 - x_n \end{cases} \quad (1).$$
Đặt $y_1 = x_2 - x_1,\ y_2 = x_3 - x_2,\ \ldots,\ y_n = x_1 - x_n$, hệ $(1)$ trở thành $f(x_i) = y_i$ ($i = 1, \ldots, n$) $(2)$ với tổng $y_1 + y_2 + \cdots + y_n = 0$ $(3)$.

Xét trường hợp $a > 0$ (trường hợp $a < 0$ lập luận tương tự):
- **a)** Nếu $(b - 1)^2 - 4ac < 0$ thì $f(z) > 0,\ \forall z \in \mathbb{R}$, suy ra $y_i > 0,\ \forall i$, mâu thuẫn với $(3)$. Vậy hệ vô nghiệm thực.
- **b)** Nếu $(b - 1)^2 - 4ac = 0$ thì $f(z) \ge 0,\ \forall z$ và $f(z) = 0 \Leftrightarrow z = z_0 = \dfrac{1 - b}{2a}$. Do $y_i \ge 0$ và tổng bằng $0$, suy ra $y_1 = \cdots = y_n = 0 \Rightarrow x_1 = x_2 = \cdots = x_n = \dfrac{1 - b}{2a}$ là nghiệm duy nhất.
- **c)** Nếu $(b - 1)^2 - 4ac > 0$ thì $f(z) = 0$ có hai nghiệm phân biệt:
  $$z_1 = \frac{1 - b - \sqrt{(b - 1)^2 - 4ac}}{2a}, \qquad z_2 = \frac{1 - b + \sqrt{(b - 1)^2 - 4ac}}{2a}.$$
  Khi đó $(x_1, \ldots, x_n) = (z_1, \ldots, z_1)$ và $(z_2, \ldots, z_2)$ là hai nghiệm thực phân biệt của hệ $(1)$.

*Nhận xét:* Hoan nghênh bạn Nguyễn Hùng Cường (Bình Định) có lời giải đúng.

## Bài tập đề nghị — Bài toán 99

*— Khánh Hữu (Hà Nội)*

**BÀI TOÁN 99.** *Gọi $X, Y, Z$ là chân các đường phân giác của tam giác $ABC$. Đường tròn ngoại tiếp tam giác $XYZ$ cắt các cạnh $AB, BC, CA$ tạo thành ba đoạn thẳng. Chứng minh rằng tổng hai trong số ba độ dài đoạn thẳng này bằng độ dài đoạn thẳng thứ ba.*

*(Gửi lời giải về Tòa soạn trước ngày 31/12/2024.)*
