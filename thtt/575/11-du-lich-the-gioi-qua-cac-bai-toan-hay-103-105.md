---
layout: thtt_article
title: "Du lịch thế giới qua các bài toán hay (Bài toán 103 – Đề bài toán 105)"
slug: "du-lich-the-gioi-qua-cac-bai-toan-hay-103-105"
section: "Du lịch thế giới qua các bài toán hay"
author: "Như Hoàng – Khánh Hữu (Hà Nội)"
issue: 575
month: 5
year: 2025
magazine_pages: "46"
pages: "46"
lang: vi
permalink: /thtt/575/du-lich-the-gioi-qua-cac-bai-toan-hay-103-105/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/575/photos/sec-du-lich.webp' | relative_url }}" alt="Chuyên mục Du lịch thế giới qua các bài toán hay">
</figure>

## Giải Bài toán 103

**Bài toán 103 (Korean Mathematics Competition 2000).** *Cho $\dfrac{3}{4} < a < 1$. Chứng minh rằng phương trình $x^3(x + 1) = (x + a)(2x + a)$ có $4$ nghiệm thực phân biệt và tìm các nghiệm này ở dạng chi tiết.*

**Lời giải.** Viết phương trình dưới dạng phương trình bậc hai theo $a$:

$$a^2 + 3xa + 2x^2 - x^3 - x^4 = 0.$$

Biệt thức $\Delta_a = 9x^2 - 8x^2 + 4x^3 + x^4 = (x + 2x^2)^2$, suy ra:

$$a = \frac{-3x \pm (x + 2x^2)}{2} \Rightarrow \begin{cases} a = x^2 - x \\ \text{hoặc } a = -x^2 - 2x. \end{cases}$$

- Từ $x^2 - x - a = 0$ (với $a > \dfrac{3}{4} > 0$) thu được $x = \dfrac{1 \pm \sqrt{1 + 4a}}{2}$.
- Từ $x^2 + 2x + a = 0$ (với $a < 1$) thu được $x = -1 \pm \sqrt{1 - a}$.

Ta có $-1 - \sqrt{1 - a} < -1 + \sqrt{1 - a}$ và $\dfrac{1 - \sqrt{1 + 4a}}{2} < \dfrac{1 + \sqrt{1 + 4a}}{2}$. Cần chứng minh $-1 + \sqrt{1 - a} < \dfrac{1 - \sqrt{1 + 4a}}{2} \Leftrightarrow 2\sqrt{1 - a} < 3 - \sqrt{1 + 4a}$.

Với $\dfrac{3}{4} < a < 1$ thì $2 < \sqrt{1 + 4a} < \sqrt{5} < 3$, nên hai vế đều dương. Bình phương hai vế:

$$4(1 - a) < 10 + 4a - 6\sqrt{1 + 4a} \Leftrightarrow 3\sqrt{1 + 4a} < 3 + 4a \Leftrightarrow 9(1 + 4a) < 9 + 24a + 16a^2 \Leftrightarrow a > \frac{3}{4}$$

(đúng). Vậy phương trình có $4$ nghiệm thực phân biệt nêu trên.

*Nhận xét (Như Hoàng):* Hoan nghênh bạn Nguyễn Phạm Minh Phú (10E1, TH-THCS-THPT Lê Thánh Tông, TP. Hồ Chí Minh) có lời giải đúng.

## Bài tập đề nghị — Bài toán 105

*Bạn đọc gửi lời giải về Tòa soạn trước ngày 30/6/2025.*

**Bài toán 105.** *Xét hai đường tròn đồng tâm bán kính $R$ và $R_1$ ($R_1 > R$) và một tứ giác lồi $ABCD$ nội tiếp đường tròn nhỏ. Các tia $AB, BC, CD, DA$ thứ tự cắt đường tròn lớn tại $C_1, D_1, A_1, B_1$. Chứng minh rằng:*

a) $\dfrac{C_{A_1 B_1 C_1 D_1}}{C_{ABCD}} \ge \dfrac{R_1}{R}$;

b) $\dfrac{S_{A_1 B_1 C_1 D_1}}{S_{ABCD}} \ge \left(\dfrac{R_1}{R}\right)^2$,

*trong đó $C_{MNPQ}, S_{MNPQ}$ lần lượt kí hiệu là chu vi và diện tích của tứ giác $MNPQ$.*

*Khánh Hữu (Hà Nội)*
