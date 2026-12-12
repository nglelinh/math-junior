---
layout: thtt_article
title: "Sai lầm ở đâu? — Giải đáp & Lời giải có đúng không?"
slug: "13-sai-lam-o-dau-536"
section: "Sai lầm ở đâu?"
author: "Kihivi – Nguyễn Thanh Giang"
issue: 536
month: 2
year: 2022
magazine_pages: "47"
pages: "47"
lang: vi
permalink: /thtt/536/13-sai-lam-o-dau-536/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/536/photos/sec-sai-lam.webp' | relative_url }}" alt="Sai lầm ở đâu? — Số 536">
</figure>

## Giải đáp: Lời giải đã đúng chưa?

*(Đề đăng trên TH&TT số 532, tháng 10 năm 2021)*

**Phân tích sai lầm.** Lời giải của bạn Mạnh đã sai lầm khi khẳng định: $y''(\pi + k2\pi) = 0 \implies$ hàm số không đạt cực trị tại các điểm $x = \pi + k2\pi$ ($k \in \mathbb{Z}$).

**Lời giải đúng.** Ta có:

$$y' = 2\cos^2 x + \cos x - 1, \qquad y'' = -2\sin 2x - \sin x;$$

$$y' = 0 \iff \left[\begin{aligned} \cos x &= -1 \\ \cos x &= \frac{1}{2} \end{aligned}\right. \iff \left[\begin{aligned} x &= \pi + k2\pi \\ x &= \pm\frac{\pi}{3} + k2\pi \end{aligned}\right. \quad (k \in \mathbb{Z}).$$

- Xét các điểm $x = \pi + k2\pi$ ($k \in \mathbb{Z}$). Vì hàm số có tính chất tuần hoàn với chu kì $2\pi$ nên ta chỉ cần xét cực trị của $1$ điểm bất kì trong các điểm trên, chẳng hạn $x = \pi$ (khi $k = 0$).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/536/figures/fig-13-1.svg' | relative_url }}" alt="Bảng biến thiên quanh điểm x = pi">
  <figcaption>Bảng xét dấu $y'$ trên $\left(\dfrac{\pi}{2}; \dfrac{3\pi}{2}\right)$: $y'$ không đổi dấu khi qua $x = \pi$.</figcaption>
</figure>

Từ bảng biến thiên suy ra hàm số không đạt cực trị tại các điểm $x = \pi + k2\pi$ ($k \in \mathbb{Z}$).
- $y''\left(\dfrac{\pi}{3} + k2\pi\right) = -\dfrac{3\sqrt{3}}{2} < 0 \implies$ hàm số đạt cực đại tại các điểm $x = \dfrac{\pi}{3} + k2\pi$ ($k \in \mathbb{Z}$) và $y_{\text{CĐ}} = y\left(\dfrac{\pi}{3} + k2\pi\right) = \dfrac{3\sqrt{3}}{4}$.
- $y''\left(-\dfrac{\pi}{3} + k2\pi\right) = \dfrac{3\sqrt{3}}{2} > 0 \implies$ hàm số đạt cực tiểu tại các điểm $x = -\dfrac{\pi}{3} + k2\pi$ ($k \in \mathbb{Z}$) và $y_{\text{CT}} = y\left(-\dfrac{\pi}{3} + k2\pi\right) = -\dfrac{3\sqrt{3}}{4}$.

*Nhận xét (Kihivi):* Rất tiếc là không có bạn nào phát hiện ra sai lầm trong lời giải bài toán.

---

## Lời giải có đúng không?

Trong giờ luyện tập biến đổi căn thức thầy giáo cho bài toán: *Rút gọn biểu thức*

$$P = \frac{\sqrt[3]{a + \sqrt{2-a^2}}\cdot\sqrt[6]{1 - a\sqrt{2-a^2}}}{\sqrt[3]{1-a^2}}.$$

Một học sinh đã có lời giải như sau:

Điều kiện để $P$ xác định là:

$$\begin{cases} 2 - a^2 \ge 0 \\ a \ne \pm 1 \\ 1 \ge a\sqrt{2-a^2} \end{cases} \iff \begin{cases} 1 \ne |a| \le \sqrt{2} \\ \left[\begin{aligned} &-\sqrt{2} \le a \le 0 \\ &\begin{cases} 0 < a \le \sqrt{2} \\ 1 \ge a^2(2-a^2) \end{cases} \end{aligned}\right. \end{cases} \iff \begin{cases} 1 \ne |a| \le \sqrt{2} \\ \left[\begin{aligned} &-\sqrt{2} \le a \le 0 \\ &\begin{cases} 0 < a \le \sqrt{2} \\ \forall a \end{cases} \end{aligned}\right. \end{cases} \iff 1 \ne |a| \le \sqrt{2}.$$

Khi đó:

$$\begin{aligned}
P &= \frac{\sqrt[3]{a + \sqrt{2-a^2}}\cdot\sqrt[6]{1 - a\sqrt{2-a^2}}}{\sqrt[3]{1-a^2}} = \frac{\sqrt[6]{(a + \sqrt{2-a^2})^2}\cdot\sqrt[6]{2 - 2a\sqrt{2-a^2}}}{\sqrt[6]{2}\cdot\sqrt[3]{1-a^2}} \\
&= \frac{\sqrt[6]{(a + \sqrt{2-a^2})^2}\cdot\sqrt[6]{(a - \sqrt{2-a^2})^2}}{\sqrt[6]{2}\cdot\sqrt[3]{1-a^2}} = \frac{\sqrt[6]{(a + \sqrt{2-a^2})^2(a - \sqrt{2-a^2})^2}}{\sqrt[6]{2}\cdot\sqrt[3]{1-a^2}} \\
&= \frac{\sqrt[6]{4}\sqrt[6]{(1-a^2)^2}}{\sqrt[6]{2}\cdot\sqrt[3]{1-a^2}} = \frac{\sqrt[6]{2}\sqrt[3]{1-a^2}}{\sqrt[3]{1-a^2}} = \sqrt[6]{2}.
\end{aligned}$$

Vậy $P = \sqrt[6]{2}$.

**Theo em lời giải trên có đúng không?**

*Nguyễn Thanh Giang (GV THPT chuyên Hưng Yên, Hưng Yên).*
