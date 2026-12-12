---
layout: thtt_article
title: "Sai lầm ở đâu? (Giải đáp kỳ 571 – Đáp số nào!)"
slug: "sai-lam-o-dau"
section: "Sai lầm ở đâu?"
author: "Kihivi – Nguyễn Văn Xá (GV THPT Yên Phong số 2, Bắc Ninh)"
issue: 575
month: 5
year: 2025
magazine_pages: "47"
pages: "47"
lang: vi
permalink: /thtt/575/sai-lam-o-dau/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/575/photos/sec-sai-lam.webp' | relative_url }}" alt="Chuyên mục Sai lầm ở đâu?">
</figure>

## Giải đáp: Sai ở đâu nhỉ? (Kỳ 571, tháng 1/2025)

**Phân tích sai lầm.** Lời giải của bạn Hùng bị sai khi viết $\sin^{2025} x = (\sin^2 x)^{\frac{2025}{2}}$, vì đẳng thức này chỉ đúng khi $\sin x \ge 0$.

**Lời giải đúng.** Vì $-1 \le \sin x \le 1$ và $-1 \le \cos x \le 1$ nên $\sin^{2025} x \le \sin^2 x$ và $\cos^{2024} x \le \cos^2 x$.

Do đó $\cos^{2024} x + \sin^{2025} x \le \sin^2 x + \cos^2 x = 1$. Dấu đẳng thức xảy ra khi và chỉ khi:

$$\begin{cases}
\sin^{2025} x = \sin^2 x \\
\cos^{2024} x = \cos^2 x
\end{cases} \Leftrightarrow \left[\begin{aligned}
\sin x &= 0 \\
\sin x &= 1
\end{aligned}\right. \Leftrightarrow \left[\begin{aligned}
x &= k\pi \\
x &= \frac{\pi}{2} + k2\pi
\end{aligned}\right. \quad (k \in \mathbb{Z}).$$

Vậy tập nghiệm là $S = \left\{k\pi;\, \dfrac{\pi}{2} + k2\pi,\, k \in \mathbb{Z}\right\}$.

*Nhận xét (Kihivi):* Hoan nghênh bạn Nguyễn Hùng Cường đã phát hiện sai lầm và đưa ra lời giải đúng.

## Đáp số nào!

**Đề bài.** *Cho các số thực $x, y$ thay đổi và thỏa mãn $x^2 + y^2 + 4x - 8y + 13 = 0$. Tìm giá trị lớn nhất và giá trị nhỏ nhất của biểu thức $P = 3x - y + 9$.*

**Lời giải của bạn Hữu Thắng:**

Ta có:

$$P = 3x - y + 9 + (x^2 + y^2 + 4x - 8y + 13) = \left(x + \frac{7}{2}\right)^2 + \left(y - \frac{9}{2}\right)^2 - \frac{21}{2} \ge -\frac{21}{2},$$

đẳng thức xảy ra khi $x = -\dfrac{7}{2}, y = \dfrac{9}{2}$.

Lại có:

$$P = 3x - y + 9 - (x^2 + y^2 + 4x - 8y + 13) = -\left(x + \frac{1}{2}\right)^2 - \left(y - \frac{7}{2}\right)^2 + \frac{17}{2} \le \frac{17}{2},$$

đẳng thức xảy ra khi $x = -\dfrac{1}{2}, y = \dfrac{7}{2}$.

Vậy $\min P = -\dfrac{21}{2}$ và $\max P = \dfrac{17}{2}$.

*Các bạn có tìm ra đáp số giống như đáp số của bạn Hữu Thắng không?*

*Nguyễn Văn Xá (GV THPT Yên Phong số 2, Bắc Ninh)*
