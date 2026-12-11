---
layout: thtt_article
title: "Sai lầm ở đâu? — Giải đáp số 554 & Kết quả đã đúng chưa?"
slug: "12-sai-lam-o-dau-ket-qua-da-dung-chua"
section: "Sai lầm ở đâu?"
author: "KIHIVI & Nguyễn Thanh Giang"
issue: 558
month: 12
year: 2023
magazine_pages: "47"
lang: vi
permalink: /thtt/558/12-sai-lam-o-dau-ket-qua-da-dung-chua/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/558/photos/sec-sai-lam-o-dau.webp' | relative_url }}" alt="Chuyên mục Sai lầm ở đâu?">
</figure>

### Giải đáp: Sao lại thế nhỉ?

*(Đề đăng trên TH&TT số 554, tháng 8 năm 2023)*

**Phân tích sai lầm.** Lời giải sai ở bước tìm điều kiện của phương trình do đó khi giải đã xét thiếu trường hợp, dẫn đến thiếu nghiệm $x = \dfrac{-9}{8}$.

**Lời giải đúng như sau:**

Điều kiện của phương trình xác định như sau:
$$\begin{cases} x^2 + x \ge 0 \\ x^2 - 2x \ge 0 \end{cases} \Leftrightarrow \begin{cases} x \le -1;\; x \ge 0 \\ x \le 0;\; x \ge 2 \end{cases} \Leftrightarrow \left[\begin{array}{l} x \le -1 \\ x = 0 \\ x \ge 2. \end{array}\right.$$

- Nếu $x = 0$ thì $(1)$ luôn đúng.
- Nếu $x \ge 2$ thì:
$$\begin{aligned}
(1) &\Leftrightarrow \sqrt{x(x + 1)} + \sqrt{x(x - 2)} = 2\sqrt{x \cdot x} \\
&\Leftrightarrow \sqrt{x + 1} + \sqrt{x - 2} = 2\sqrt{x} \\
&\Leftrightarrow 2x - 1 + 2\sqrt{(x + 1)(x - 2)} = 4x \\
&\Leftrightarrow 2\sqrt{x^2 - x - 2} = 2x + 1 \\
&\Leftrightarrow 4(x^2 - x - 2) = (2x + 1)^2 \\
&\Leftrightarrow x = \frac{-9}{8} \quad (\text{loại}).
\end{aligned}$$
- Nếu $x \le -1$ thì:
$$\begin{aligned}
(1) &\Leftrightarrow \sqrt{(-x)(-x - 1)} + \sqrt{(-x)(2 - x)} = 2\sqrt{(-x)\cdot(-x)} \\
&\Leftrightarrow \sqrt{-x - 1} + \sqrt{2 - x} = 2\sqrt{-x} \\
&\Leftrightarrow -2x + 1 + 2\sqrt{(x + 1)(x - 2)} = -4x \\
&\Leftrightarrow 2\sqrt{x^2 - x - 2} = -2x - 1 \ge 1 \\
&\Leftrightarrow 4(x^2 - x - 2) = (2x + 1)^2 \\
&\Leftrightarrow x = \frac{-9}{8} < -1 \quad (\text{thỏa mãn}).
\end{aligned}$$

Vậy tập nghiệm phương trình sẽ là $S = \left\{0; \dfrac{-9}{8}\right\}$.

*Nhận xét.* Chúc mừng bạn Nguyễn Xuân Hồng (9A, THCS Nguyễn Quang Bích, Tam Nông, Phú Thọ) đã phát hiện được sai lầm và đưa ra lời giải đúng.

*KIHIVI*

### Kết quả đã đúng chưa?

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/558/photos/ill-ket-qua-da-dung-chua.webp' | relative_url }}" alt="Minh họa mục Kết quả đã đúng chưa?">
</figure>

Trong giờ luyện tập về tính đơn điệu của hàm số thầy giáo cho bài toán:

*Tìm $m$ để hàm số sau đồng biến trên $(0; +\infty)$:*
$$y = \frac{x^2 - (m + 1)x + 4m^2 - 4m - 2}{x - (m - 1)}.$$

**Bạn Hà lên bảng giải bài toán như sau:**

$\forall x > 0$ ta có:
$$y' = \frac{x^2 - 2(m - 1)x - 3m^2 + 4m + 1}{(x + 1 - m)^2} = \frac{f(x)}{(x + 1 - m)^2}.$$

Để hàm số đồng biến trên $(0; +\infty)$ thì $f(x) \ge 0, \forall x > 0$.

$f(x)$ có $\Delta' = 4m^2 - 6m = 2m(2m - 3)$.

- Nếu $\Delta' \le 0 \Leftrightarrow 0 \le m \le \dfrac{3}{2}$ thì $f(x) \ge 0, \forall x \Rightarrow f(x) \ge 0, \forall x > 0 \Rightarrow m \in \left[0; \dfrac{3}{2}\right]$ là giá trị cần tìm $(1)$.
- Nếu $\Delta' > 0 \Leftrightarrow \left[\begin{array}{l} m < 0 \\ m > \dfrac{3}{2} \end{array}\right.$ thì $f(x)$ có nghiệm $x_1; x_2$ ($x_1 < x_2$). Khi đó $f(x) \ge 0, \forall x > 0 \Leftrightarrow f(x)$ có nghiệm thỏa mãn $x_1 < x_2 \le 0$
$$\Leftrightarrow \begin{cases} m < 0;\; m > \dfrac{3}{2} \\ S = 2(1 - m) > 0 \\ P = -3m^2 + 4m + 1 \ge 0 \end{cases} \Leftrightarrow \begin{cases} m < 0 \\ \dfrac{2 - \sqrt{7}}{3} \le m \le \dfrac{2 + \sqrt{7}}{3} \end{cases} \Leftrightarrow \frac{2 - \sqrt{7}}{3} \le m < 0 \quad (2).$$

Từ $(1)$ và $(2)$ ta có giá trị $m$ cần tìm là:
$$\frac{2 - \sqrt{7}}{3} \le m \le \frac{3}{2}.$$

*Theo bạn kết quả của bạn Hà đã đúng chưa?*

*Nguyễn Thanh Giang (GV THPT chuyên Hưng Yên)*
