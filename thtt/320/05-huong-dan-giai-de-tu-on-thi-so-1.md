---
layout: thtt_article
title: "Hướng dẫn giải Đề tự ôn thi số 1"
slug: "05-huong-dan-giai-de-tu-on-thi-so-1"
section: "Chuẩn bị thi vào đại học"
author: "Đặng Vũ Hà"
issue: 320
month: "02"
year: 2004
magazine_pages: "tr. 8–9"
pages: "tr. 8–9"
lang: vi
permalink: /thtt/320/05-huong-dan-giai-de-tu-on-thi-so-1/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/320/photos/banner-chuan-bi-thi-dh.webp' | relative_url }}" alt="Tiêu mục Chuẩn bị thi vào Đại học">
</figure>

*(Đề đã đăng trên THTT số 319, tháng 1 năm 2004)*

## Câu I

1) Bạn đọc tự giải.

2) Hàm số có tiệm cận đứng $x = 1$, tiệm cận xiên $y = x - 1$, giao điểm của chúng là $I(1, 0)$.

Hai đường thẳng cần tìm có PT:
$$y = k_1(x - 1) \; (\Delta_1); \qquad y = k_2(x - 1) \; (\Delta_2); \quad k_1, k_2 \in \mathbb{Z}.$$

Không mất tính tổng quát, giả sử $1 < k_1 < k_2$. Tọa độ các giao điểm $A, B$ của $(\Delta_1)$ và đồ thị hàm số là nghiệm của hệ PT:
$$\begin{cases} y = k_1(x - 1) \\ y = \dfrac{x^2 - 2x + 2}{x - 1} \end{cases} \Rightarrow x = 1 \pm \frac{1}{\sqrt{k_1 - 1}}.$$

Có $A\!\left(1 + \dfrac{1}{\sqrt{k_1 - 1}},\; \dfrac{k_1}{\sqrt{k_1 - 1}}\right)$.

Tương tự nếu gọi $C, D$ là các giao điểm của $(\Delta_2)$ với đồ thị hàm số thì có
$$C\!\left(1 + \frac{1}{\sqrt{k_2 - 1}},\; \frac{k_2}{\sqrt{k_2 - 1}}\right).$$

Do $I$ là tâm đối xứng của đồ thị hàm số nên $ABCD$ luôn là hình bình hành. $ABCD$ là hình chữ nhật khi và chỉ khi $IA^2 = IC^2$
$$\Leftrightarrow \frac{1}{k_1 - 1} + \frac{k_1^2}{k_1 - 1} = \frac{1}{k_2 - 1} + \frac{k_2^2}{k_2 - 1}$$
$$\Leftrightarrow (k_1 - k_2)(k_1 k_2 - k_1 - k_2 - 1) = 0$$
$$\Rightarrow k_1 k_2 - k_1 - k_2 - 1 = 0 \qquad (\text{do } k_2 > k_1 > 1)$$
$$\Rightarrow (k_1 - 1)(k_2 - 1) = 2$$
$$\Rightarrow \begin{cases} k_1 = 2 \\ k_2 = 3 \end{cases} \Rightarrow \begin{cases} (\Delta_1) : y = 2(x - 1) \\ (\Delta_2) : y = 3(x - 1). \end{cases}$$

## Câu II

1) Ta có
$$f'(0) = \lim_{x \to 0} \frac{f(x) - f(0)}{x} = \lim_{x \to 0} \frac{|x|^3 + e^x - 1}{x} = \lim_{x \to 0} x|x| + \lim_{x \to 0} \frac{e^x - 1}{x} = 1.$$
*(Lưu ý bản in ghi dấu $= -1$, giá trị đúng của giới hạn $\lim_{x \to 0} \frac{e^x - 1}{x}$ là $1$.)*

2) Tập xác định (TXĐ) của hàm số là tập các giá trị của đối số $x$ thỏa mãn
$$\begin{cases} x \ne -1 \\ mx^2 + (m + 3)x + 3 \ge 0. \end{cases} \qquad (1)$$

- **TH1:** $m = 0$ thì $(1) \Leftrightarrow \begin{cases} x \ne -1 \\ 3x + 3 \ge 0 \end{cases} \Rightarrow x > -1$, TXĐ của hàm số là $(-1, +\infty)$.

- **TH2:** $m \ne 0$. Xét biệt thức $\Delta$ của tam thức bậc hai $mx^2 + (m + 3)x + 3$:
$$\Delta = (m + 3)^2 - 12m = (m - 3)^2 \ge 0.$$
  - Nếu $m = 3$ thì $(1) \Leftrightarrow \begin{cases} x \ne -1 \\ 3x^2 + 6x + 3 \ge 0 \end{cases} \Rightarrow x \ne -1$. TXĐ của hàm số đã cho là $\mathbb{R} \setminus \{-1\}$.
  - Nếu $m > 3$ thì từ (1) suy ra TXĐ của hàm số là $(-\infty, -1) \cup \left[-\dfrac{3}{m}, +\infty\right)$.
  - Nếu $0 < m < 3$ thì từ (1) suy ra TXĐ của hàm số là $\left(-\infty, -\dfrac{3}{m}\right] \cup (-1, +\infty)$.
  - Nếu $m < 0$ thì từ (1) suy ra TXĐ là $\left(-1, -\dfrac{3}{m}\right]$.

3) **Cách 1.** Từ $x^2 + y^2 + z^2 - 4x + 2z \le 0 \Rightarrow (x - 2)^2 + y^2 + (z + 1)^2 \le 5 \quad (1)$.

$$F = 2x + 3y - 2z = 2(x - 2) + 3y + (-2)(z + 1) + 6.$$

Áp dụng BĐT Bu-nhi-a-cốp-xki cho 2 bộ số $(2, 3, -2)$ và $(x - 2, y, z + 1)$ ta có:
$$|2(x - 2) + 3y + (-2)(z + 1)| \le \sqrt{2^2 + 3^2 + (-2)^2} \cdot \sqrt{(x - 2)^2 + y^2 + (z + 1)^2} \le \sqrt{17} \cdot \sqrt{5} = \sqrt{85}, \quad \text{do } (1). \qquad (2)$$

Từ (1), (2) suy ra $6 - \sqrt{85} \le F \le 6 + \sqrt{85}$.

- $F = 6 - \sqrt{85} < 0$ khi dấu bằng xảy ra ở (1) và (2), lúc đó
$$\frac{x - 2}{2} = \frac{y}{3} = \frac{z + 1}{-2} < 0 \quad \text{và} \quad 2x + 3y - 2z = 6 - \sqrt{85},$$
suy ra
$$(x, y, z) = \left(2 - \frac{2}{17}\sqrt{85},\; -\frac{3}{17}\sqrt{85},\; -1 + \frac{2}{17}\sqrt{85}\right).$$

- Tương tự: $F = 6 + \sqrt{85} > 0$ khi dấu bằng xảy ra ở (1) và (2), lúc đó
$$\frac{x - 2}{2} = \frac{y}{3} = \frac{z + 1}{-2} > 0 \quad \text{và} \quad 2x + 3y - 2z = 6 + \sqrt{85},$$
suy ra
$$(x, y, z) = \left(2 + \frac{2}{17}\sqrt{85},\; \frac{3}{17}\sqrt{85},\; -1 - \frac{2}{17}\sqrt{85}\right).$$

**Cách 2.** Trong hệ tọa độ $Oxyz$ xét mặt cầu $(\mathscr{C})$ có PT $(x - 2)^2 + y^2 + (z + 1)^2 = 5$. Mặt cầu $(\mathscr{C})$ có tâm $I(2, 0, -1)$, bán kính $R = \sqrt{5}$. Xét họ mặt phẳng $(\alpha)$ có PT $2x + 3y - 2z - F = 0$. Gọi $M(x, y, z)$ với $x, y, z$ thỏa mãn $x^2 + y^2 + z^2 - 4x + 2z \le 0$, lúc đó $M$ nằm trong $(\mathscr{C})$ (kể cả mặt cầu $(\mathscr{C})$). Do đó $(\mathscr{C})$ và $(\alpha)$ có điểm chung
$$\Leftrightarrow d(I, \alpha) \le R \Leftrightarrow \frac{|6 - F|}{\sqrt{17}} \le \sqrt{5} \Leftrightarrow 6 - \sqrt{85} \le F \le 6 + \sqrt{85}.$$
Vậy $\min F = 6 - \sqrt{85}$ và $\max F = 6 + \sqrt{85}$.

Có thể tìm các điểm cực trị bằng cách lập PT đường thẳng qua $I$ vuông góc với mp$(\alpha)$, sau đó tìm giao điểm của đường thẳng này với mặt cầu $(\mathscr{C})$.

*(Kì sau đăng tiếp)*
