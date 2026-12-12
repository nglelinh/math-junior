---
layout: thtt_article
title: "Sai lầm ở đâu? (Giải đáp kỳ 564 – Đáp án nào?)"
slug: "sai-lam-o-dau"
section: "Sai lầm ở đâu?"
author: "Kihivi – Nguyễn Thanh Hải"
issue: 568
month: 10
year: 2024
magazine_pages: "47, 11"
pages: "47, 11"
lang: vi
permalink: /thtt/568/sai-lam-o-dau/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/568/photos/sec-sai-lam.webp' | relative_url }}" alt="Chuyên mục Sai lầm ở đâu?">
</figure>

## Giải đáp: Có bao nhiêu giá trị?
*(Đề đăng trên TH&TT số 564, tháng 6 năm 2024)*

**Phân tích sai lầm.** Hai điểm cực trị đối xứng qua đường thẳng $(d)$ thì $(d)$ là đường trung trực đoạn thẳng nối hai điểm cực trị $\Rightarrow$ $(d)$ đi qua điểm uốn, nhưng điều ngược lại không đúng. Do đó sau khi tìm được $m = 0$ hoặc $m = -1$ cần kiểm tra lại xem hai điểm cực trị có thật sự đối xứng qua $(d)$ không.

**Lời giải bổ sung.** Khi hàm số có hai cực trị, thực hiện phép chia $y$ cho $y'$ ta có:
$$y = (3x^2 - 6x + m^2)\left(\frac{1}{3}x - \frac{1}{3}\right) + 2\left(\frac{1}{3}m^2 - 1\right)x + \frac{1}{3}m^2 + m.$$
Do đó phương trình đường thẳng $(\Delta)$ đi qua hai điểm cực trị là:
$$y = 2\left(\frac{1}{3}m^2 - 1\right)x + \frac{1}{3}m^2 + m.$$
- Với $m = 0$: $(\Delta): y = -2x$. Vì $(\Delta) \perp (d)$ và trung điểm của hai điểm cực trị thuộc $(d)$ nên $m = 0$ thỏa mãn.
- Với $m = -1$: $(\Delta): y = -\dfrac{4}{3}x - \dfrac{2}{3}$. Đường thẳng $(\Delta)$ không vuông góc với $(d)$ nên $m = -1$ không thỏa mãn.

Vậy chỉ có một giá trị $m$ thỏa mãn bài toán. Chọn **D**.

**Cách giải khác.** Ta có $y' = 3x^2 - 6x + m^2 = 0$ $(1)$. Đồ thị có hai điểm cực trị $\Leftrightarrow \Delta' = 9 - 3m^2 > 0 \Leftrightarrow -\sqrt{3} < m < \sqrt{3}$ $(*)$. Hai điểm cực trị đối xứng qua $(d)$ thì $(\Delta) \perp (d) \Rightarrow 2\left(\dfrac{1}{3}m^2 - 1\right)\cdot\dfrac{1}{2} = -1 \Leftrightarrow m^2 = 0 \Leftrightarrow m = 0$ (thỏa mãn $(*)$). Khi $m = 0$, hàm số $y = x^3 - 3x^2$ có hai điểm cực trị $A(0; 0)$ và $B(2; -4)$, trung điểm $I(1; -2) \in (d)$. Vậy có một giá trị $m$ thỏa mãn.

*Nhận xét.* Hoan nghênh bạn **Nguyễn Hùng Cường** (xã Nhơn Mỹ, TX. An Nhơn, Bình Định) đã phát hiện được sai lầm và đưa ra lời giải đúng.
— **Kihivi**

## Đề kỳ này: Đáp án nào?

Trong giờ luyện tập về đường tiệm cận của đồ thị hàm số, thầy giáo cho bài toán:

*Có bao nhiêu giá trị nguyên của tham số $m$ để đồ thị hàm số*
$$y = \frac{5 + 6\sqrt{x + 1} }{\sqrt{x^2 - (1 - m)x + 2m} }$$
*có hai đường tiệm cận đứng?*
**A.** $1$ &emsp; **B.** $2$ &emsp; **C.** $3$ &emsp; **D.** $4$

Bạn Thanh Huyền lên bảng giải như sau:
- Điều kiện xác định: $\begin{cases} x + 1 \ge 0 \\ x^2 - (1 - m)x + 2m > 0. \end{cases}$
- Do $5 + 6\sqrt{x + 1} > 0$, $\forall x \ge -1$ nên đồ thị hàm số có hai đường tiệm cận đứng khi và chỉ khi phương trình $x^2 - (1 - m)x + 2m = 0$ có hai nghiệm phân biệt $x_1, x_2 \in [-1; +\infty)$:
$$\Leftrightarrow \begin{cases} \Delta > 0 \\ (x_1 + 1) + (x_2 + 1) \ge 0 \\ (x_1 + 1)(x_2 + 1) \ge 0 \end{cases} \Leftrightarrow \begin{cases} m^2 - 10m + 1 > 0 \\ 1 - m + 2 \ge 0 \\ 2m + 1 - m + 1 \ge 0 \end{cases} \Leftrightarrow \begin{cases} m > 5 + 2\sqrt{6} \text{ hoặc } m < 5 - 2\sqrt{6} \\ m \le 3 \\ m \ge -2 \end{cases} \Leftrightarrow -2 \le m < 5 - 2\sqrt{6}.$$
- Suy ra $m$ có $3$ giá trị nguyên, chọn đáp án **C**.

*Theo bạn lời giải của Thanh Huyền đã đúng chưa?*
— **Nguyễn Thanh Hải** *(GV THPT Triệu Sơn, Thanh Hóa)*
