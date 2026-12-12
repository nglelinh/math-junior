---
layout: thtt_article
title: "Sai lầm ở đâu? (Số 532)"
issue: 532
order: 11
section: "Sai lầm ở đâu?"
authors: "Kihivi – Nguyễn Quang Nam"
pages: "47"
permalink: /thtt/532/sai-lam-o-dau-532/
---

<figure class="thtt-fig thtt-banner">
  <img src="{{ '/public/thtt/532/photos/sec-sai-lam.webp' | relative_url }}" alt="Sai lầm ở đâu?" loading="lazy">
</figure>

## Giải đáp: Lời giải đã đúng chưa? (Đề đăng trên TH&TT số 528, tháng 6 năm 2021)

**Phân tích sai lầm.** Trong lời giải bạn học sinh đã sai ở chỗ đặt $u = x + y,\ v = xy$ mà quên chưa xét điều kiện để có nghiệm $(x, y)$ là $(x + y)^2 \ge 4xy$ hay $u^2 \ge 4v$.

**Lời giải đúng.** Đặt $u = x + y;\ v = xy$, khi đó $x > 0;\ y > 0 \Leftrightarrow u > 0;\ v > 0$. Ta có:
$$\begin{cases} u + v = m + 1 \\ uv = m \end{cases} \quad (*).$$
Dễ thấy hệ (*) có $(u; v) = (m; 1); (1; m)$.

Để hệ đã cho có ít nhất một nghiệm thỏa mãn $x > 0;\ y > 0$ thì hệ (*) có ít nhất một nghiệm thỏa mãn $u > 0;\ v > 0$ và $u^2 \ge 4v$, hay:
$$
\begin{cases}
(u + v)^2 \ge 4uv \\
u + v > 0 \\
uv > 0 \\
\left[\begin{aligned} & m^2 \ge 4 \\ & 1 \ge 4m \end{aligned}\right.
\end{cases}
\Leftrightarrow
\begin{cases}
(m + 1)^2 \ge 4m \\
m + 1 > 0 \\
m > 0 \\
\left[\begin{aligned} & m \le -2;\ m \ge 2 \\ & m \le \dfrac{1}{4} \end{aligned}\right.
\end{cases}
\Leftrightarrow
\left[\begin{aligned}
& m \ge 2 \\
& 0 < m \le \frac{1}{4}.
\end{aligned}\right.
$$
Vậy hệ có ít nhất một nghiệm thỏa mãn $x > 0;\ y > 0$ khi $0 < m \le \frac{1}{4}$ hoặc $m \ge 2$.

*Nhận xét (Kihivi):* Bạn Nguyễn Hùng Cường, xã Nhơn Mỹ, TX. An Nhơn, Bình Định đã phát hiện đúng sai lầm và đã đưa ra lời giải chính xác. Xin hoan nghênh bạn.

## Lời giải đã đúng chưa?

Trong giờ luyện tập thầy giáo ra bài toán:

*Tìm cực trị của hàm số $y = (1 + \cos x)\sin x$.*

Bạn Mạnh đã đưa ra lời giải như sau:
$$y' = 2\cos^2 x + \cos x - 1 = (2\cos x - 1)(\cos x + 1);$$
$$y'' = -2\sin 2x - \sin x;$$
$$y' = 0 \Leftrightarrow \left[\begin{aligned} & \cos x = -1 \\ & \cos x = \frac{1}{2} \end{aligned}\right. \Leftrightarrow \left[\begin{aligned} & x = \pi + k2\pi \\ & x = \pm \frac{\pi}{3} + k2\pi \end{aligned}\right. \quad (k \in \mathbb{Z}).$$
- $y''(\pi + k2\pi) = 0 \Rightarrow$ hàm số không đạt cực trị tại các điểm $x = \pi + k2\pi$ ($k \in \mathbb{Z}$).
- $y''\!\left(\frac{\pi}{3} + k2\pi\right) = -\frac{3\sqrt{3}}{2} < 0 \Rightarrow$ hàm số đạt cực đại tại các điểm $x = \frac{\pi}{3} + k2\pi$ ($k \in \mathbb{Z}$) và $y_{\text{CĐ}} = y\!\left(\frac{\pi}{3} + k2\pi\right) = \frac{3\sqrt{3}}{4}$.
- $y''\!\left(-\frac{\pi}{3} + k2\pi\right) = \frac{3\sqrt{3}}{2} > 0 \Rightarrow$ hàm số đạt cực tiểu tại các điểm $x = -\frac{\pi}{3} + k2\pi$ ($k \in \mathbb{Z}$) và $y_{\text{CT}} = y\!\left(-\frac{\pi}{3} + k2\pi\right) = -\frac{3\sqrt{3}}{4}$.

*Theo bạn lời giải trên đúng chưa? Nếu sai bạn hãy chỉ ra chỗ sai lầm và đưa ra lời giải đúng.*

*Nguyễn Quang Nam (GV THPT Quỳ Hợp 2, Nghệ An)*
