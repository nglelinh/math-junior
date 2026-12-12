---
layout: thtt_article
title: "Sai lầm ở đâu? (Số 540)"
slug: "12-sai-lam-o-dau-540"
section: "Sai lầm ở đâu?"
author: "Kihivi & Trần Minh Vũ"
issue: 540
month: 6
year: 2022
magazine_pages: "46–47"
pages: "46–47"
lang: vi
permalink: /thtt/540/12-sai-lam-o-dau-540/
---

<figure class="thtt-fig thtt-sec-banner">
  <img src="{{ '/public/thtt/540/photos/sec-sai-lam-o-dau.webp' | relative_url }}" alt="Sai lầm ở đâu?">
</figure>

## I. Giải đáp: Lời giải có đúng không? *(Đề đăng trên TH&TT số 536, tháng 2 năm 2022)*

*(KIHIVI)*

### Phân tích sai lầm

Học sinh đã mắc hai sai lầm khi biến đổi căn thức:

1. Đưa một biểu thức chưa rõ dấu vào trong căn bậc chẵn: $\sqrt[3]{a + \sqrt{2 - a^2}} = \sqrt[6]{(a + \sqrt{2 - a^2})^2}$ (phép biến đổi này chỉ đúng khi $a + \sqrt{2 - a^2} \ge 0$).
2. Rút gọn $\sqrt[6]{(1 - a^2)^2} = \sqrt[3]{1 - a^2}$ (chỉ đúng khi $1 - a^2 \ge 0$).

### Lời giải đúng

Điều kiện xác định của $P$ là $1 \ne |a| \le \sqrt{2}$. Biến đổi:

$$P = \frac{\sqrt[3]{a + \sqrt{2 - a^2}} \cdot \sqrt[6]{1 - a\sqrt{2 - a^2}}}{\sqrt[3]{1 - a^2}} = \frac{\sqrt[3]{a + \sqrt{2 - a^2}} \cdot \sqrt[6]{2 - 2a\sqrt{2 - a^2}}}{\sqrt[6]{2}\sqrt[3]{1 - a^2}}$$

$$= \frac{\sqrt[3]{a + \sqrt{2 - a^2}} \cdot \sqrt[6]{\left(a - \sqrt{2 - a^2}\right)^2}}{\sqrt[6]{2}\sqrt[3]{1 - a^2}} = \frac{\sqrt[3]{a + \sqrt{2 - a^2}} \cdot \sqrt[3]{\left|a - \sqrt{2 - a^2}\right|}}{\sqrt[6]{2}\sqrt[3]{1 - a^2}}.$$

Xét dấu biểu thức $a - \sqrt{2 - a^2}$:

$$a - \sqrt{2 - a^2} \ge 0 \iff \sqrt{2 - a^2} \le a \iff \begin{cases} 0 \le a \le \sqrt{2}\; (a \ne 1) \\ a^2 \ge 1 \end{cases} \iff 1 < a \le \sqrt{2}.$$

Do đó:

$$P = \begin{cases} \dfrac{\sqrt[3]{2(a^2 - 1)}}{\sqrt[6]{2}\sqrt[3]{1 - a^2}} = -\sqrt[6]{2} & \text{khi } 1 < a \le \sqrt{2}, \\[10pt] \dfrac{-\sqrt[3]{2(a^2 - 1)}}{\sqrt[6]{2}\sqrt[3]{1 - a^2}} = \sqrt[6]{2} & \text{khi } -\sqrt{2} \le a < 1,\; a \ne -1. \end{cases}$$

---

## II. Đề kỳ này: Lời giải một hệ bất phương trình vô tỷ!

*(Trần Minh Vũ, GV THPT Trần Cao Vân, Gia Lai)*

Trong một kỳ thi học sinh giỏi cấp tỉnh lớp 12 có bài toán sau:

**Bài toán.** Tìm tất cả các giá trị của tham số $m$ để hệ bất phương trình sau có nghiệm:

$$\begin{cases} |x - 6| \ge |x^2 - 5x + 9| \\ \left(x + 1 - \sqrt{x^2 + 3}\right)(-7x^2 + 2x - 23) \le m\sqrt{(x^2 + 3)^3}. \end{cases}$$

**Lời giải của thí sinh:**

Điều kiện: $x \in \mathbb{R}$. Bình phương hai vế của bất phương trình thứ nhất:

$$(x - 6)^2 \ge (x^2 - 5x + 9)^2 \iff (x^2 - 4x + 3)(x^2 - 6x + 15) \le 0 \iff 1 \le x \le 3$$

(vì $x^2 - 6x + 15 = (x - 3)^2 + 6 > 0$).

Với $1 \le x \le 3$, nhân hai vế của bất phương trình thứ hai với $x + 1 + \sqrt{x^2 + 3} > 0$:

$$2(x - 1)[-7(x^2 + 3) + 2(x - 1)] \le m\sqrt{(x^2 + 3)^3}\left(x + 1 + \sqrt{x^2 + 3}\right)$$

$$\iff \frac{-14\left(\frac{x - 1}{x^2 + 3}\right) + 4\left(\frac{x - 1}{x^2 + 3}\right)^2}{\frac{x + 1}{\sqrt{x^2 + 3}} + 1} \le m.$$

Đặt $t = \frac{x - 1}{x^2 + 3}$ với $x \in [1; 3]$, ta có $t' = \frac{-x^2 + 2x + 3}{(x^2 + 3)^2} \ge 0$ trên $[1; 3]$, nên $t \in \left[0; \frac{1}{6}\right]$.

Xét $f(t) = 4t^2 - 14t$ nghịch biến trên $\left[0; \frac{1}{6}\right]$, suy ra $-\frac{20}{9} \le f(t) \le 0 \Rightarrow 0 \le -f(t) \le \frac{20}{9}$.

Xét $g(x) = \frac{x + 1}{\sqrt{x^2 + 3}} + 1$ có $g'(x) = \frac{3 - x}{\sqrt{(x^2 + 3)^3}} \ge 0$ trên $[1; 3]$, nên $2 \le g(x) \le 1 + \frac{2}{\sqrt{3}}$, suy ra $\frac{\sqrt{3}}{2 + \sqrt{3}} \le \frac{1}{g(x)} \le \frac{1}{2}$.

Đặt $h(x) = f(t(x))$, thí sinh suy ra:

$$0 \le \frac{-h(x)}{g(x)} \le \frac{20}{9} \cdot \frac{1}{2} = \frac{10}{9} \Rightarrow -\frac{10}{9} \le \frac{h(x)}{g(x)} \le 0.$$

Từ đó thí sinh kết luận hệ bất phương trình có nghiệm khi và chỉ khi $m \ge -\frac{10}{9}$.

*Theo em, lời giải trên có đúng không?*
