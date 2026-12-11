---
layout: thtt_article
title: "Lời giải đề toán thi tuyển sinh lớp 10 Trường Quốc Học, Thừa Thiên – Huế"
slug: "04-loi-giai-de-toan-thi-tuyen-sinh-lop-10-quoc-hoc-thua-thien-hue"
section: "Các kì thi toán"
author: "Nguyễn Phước"
issue: 311
month: "05"
year: 2003
magazine_pages: "4, tiếp tr. 6"
pages: "4, 6"
lang: vi
permalink: /thtt/311/04-loi-giai-de-toan-thi-tuyen-sinh-lop-10-quoc-hoc-thua-thien-hue/
---

*(Hướng dẫn giải đề thi đã đăng trên THTT số 310, tháng 4/2003)*

## Câu I

a) Xét biểu thức:
$$P = \sqrt{1 + 4x + 4x^2} + \sqrt{4x^2 - 12x + 9} = \sqrt{(1 + 2x)^2} + \sqrt{(3 - 2x)^2} = |1 + 2x| + |3 - 2x|.$$
Áp dụng bất đẳng thức giá trị tuyệt đối $|u| + |v| \ge |u + v|$, ta được:
$$P \ge |(1 + 2x) + (3 - 2x)| = 4.$$
Dấu bằng xảy ra khi và chỉ khi $(1 + 2x)(3 - 2x) \ge 0 \iff -\dfrac{1}{2} \le x \le \dfrac{3}{2}$.
Do đó giá trị nhỏ nhất của $P$ bằng $4$, đạt được khi $-\dfrac{1}{2} \le x \le \dfrac{3}{2}$.

b) Đặt $x_0 = \sqrt[3]{70 - \sqrt{4901}} + \sqrt[3]{70 + \sqrt{4901}}$. Lập phương hai vế, chú ý $(70 - \sqrt{4901})(70 + \sqrt{4901}) = 4900 - 4901 = -1$, nên $x_0$ thỏa mãn phương trình:
$$x^3 = 140 - 3x \iff x^3 + 3x - 140 = 0 \iff (x - 5)(x^2 + 5x + 28) = 0.$$
Vì $x^2 + 5x + 28 > 0$ với mọi $x \in \mathbb{R}$ ($\Delta < 0$), suy ra $x_0 = 5$.

## Câu II

a) Viết phương trình (2) dưới dạng phương trình bậc hai theo $x$:
$$x^2 + (y - 3)x + (y - 2)^2 = 0.$$
Điều kiện có nghiệm theo $x$ là:
$$\Delta_x = (y - 3)^2 - 4(y - 2)^2 = (3y - 7)(1 - y) \ge 0 \iff 1 \le y \le \frac{7}{3}. \qquad (3)$$

b) Tương tự, coi phương trình (2) là phương trình bậc hai theo $y$:
$$y^2 + (x - 4)y + (x^2 - 3x + 4) = 0.$$
Điều kiện có nghiệm theo $y$ là:
$$\Delta_y = (x - 4)^2 - 4(x^2 - 3x + 4) = x(4 - 3x) \ge 0 \iff 0 \le x \le \frac{4}{3}. \qquad (4)$$

Kết hợp (3) và (4) suy ra:
$$x^4 + y^2 \le \left(\frac{4}{3}\right)^4 + \left(\frac{7}{3}\right)^2 = \frac{256}{81} + \frac{49}{9} = \frac{697}{81}.$$
Đẳng thức xảy ra khi và chỉ khi $x = \dfrac{4}{3}$ và $y = \dfrac{7}{3}$. Tuy nhiên, thay trực tiếp cặp giá trị này vào phương trình (2) cho $x^2 + y^2 + xy - 3x - 4y + 4 = 1 \ne 0$. Vậy hệ phương trình vô nghiệm.

## Câu III

Phương trình $3x^2 + 7y^2 = 2002$ tương đương với $3x^2 = 7(286 - y^2)$.
Vì $\gcd(3, 7) = 1$ nên $x \vdots 7 \implies x^2 \vdots 49$, suy ra $(286 - y^2) \vdots 7$.
Do $287 \vdots 7$ nên điều này tương đương với $(y^2 + 1) \vdots 7$.
Mọi số nguyên $y$ đều có dạng $y = 7k + r$ ($0 \le r \le 6$), khi đó $y^2 + 1 \equiv r^2 + 1 \pmod{7}$. Thử lần lượt $r \in \{0, 1, 2, 3, 4, 5, 6\}$ thấy $r^2 + 1 \in \{1, 2, 5, 10, 17, 26, 37\}$, không giá trị nào chia hết cho $7$. Vậy không tồn tại hai số nguyên $x, y$ thỏa mãn phương trình.

## Câu IV

Gọi $A_1, A_2, \dots, A_{12}$ là $12$ đỉnh của đa giác lồi. Vì không có ba đỉnh nào thẳng hàng nên cứ $3$ đỉnh phân biệt tạo thành một tam giác.
- Số bộ có thứ tự $(A_i, A_j, A_k)$ gồm $3$ đỉnh đôi một khác nhau là $12 \times 11 \times 10 = 1320$.
- Mỗi tam giác được đếm $3! = 6$ lần theo các hoán vị của $3$ đỉnh.

Do đó số tam giác tạo thành là $1320 : 6 = 220$ (tam giác).

## Câu V

Từ $\triangle MBH \backsim \triangle ADN$ suy ra:
$$\frac{MB}{AD} = \frac{BH}{DN} \implies MB \cdot DN = BH \cdot AD. \qquad (1)$$
Lại có $\triangle OHB \backsim \triangle AOD$ nên:
$$\frac{BH}{DO} = \frac{OB}{AD} \implies DO \cdot OB = BH \cdot AD. \qquad (2)$$
Từ (1) và (2) suy ra $MB \cdot DN = DO \cdot OB \implies \dfrac{MB}{OB} = \dfrac{DO}{DN}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/311/figures/quoc-hoc-cau-5.svg' | relative_url }}" alt="Hình vẽ Câu V đề Quốc Học Huế">
</figure>

Hơn nữa $\widehat{MBO} = 180^\circ - \widehat{CBD} = 180^\circ - \widehat{CDB} = \widehat{ODN}$, do đó $\triangle MBO \backsim \triangle ODN$ (c.g.c), suy ra $\widehat{OMB} = \widehat{NOD}$.

Từ đó tính được:
$$\widehat{MON} = 180^\circ - (\widehat{MOB} + \widehat{NOD}) = 180^\circ - (\widehat{MOB} + \widehat{OMB}) = 180^\circ - \widehat{OBC} = 110^\circ.$$

*Hướng dẫn giải: NGUYỄN PHƯỚC*
