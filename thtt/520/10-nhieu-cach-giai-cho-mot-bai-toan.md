---
layout: thtt_article
title: "Nhiều cách giải cho một bài toán — Bài toán 41 & Đề bài toán 43"
slug: "10-nhieu-cach-giai-cho-mot-bai-toan"
section: "Nhiều cách giải cho một bài toán"
author: "Trần Đức Phương, Lê Mai & Trần Văn Hạnh"
issue: 520
month: 10
year: 2020
magazine_pages: "44–45"
pages: "44–45"
lang: vi
permalink: /thtt/520/10-nhieu-cach-giai-cho-mot-bai-toan/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/520/photos/sec-nhieu-cach-giai.webp' | relative_url }}" alt="Chuyên mục Nhiều cách giải cho một bài toán">
</figure>

## Bài toán 41

**Đề bài.** Giải phương trình
$$3\cos 2x - \sqrt{3}\sin 2x + 2\sin x - 2\sqrt{3}\cos x + 1 = 0 \quad (1).$$

### Lời giải

**Cách 1.** *Sử dụng công thức $\cos 2x = \cos^2 x - \sin^2 x$ đưa về phương trình có dạng bậc hai ẩn là $\sin x$.*

$$(1) \Leftrightarrow 3\sin^2 x + 2(\sqrt{3}\cos x - 1)\sin x - 3\cos^2 x + 2\sqrt{3}\cos x - 1 = 0.$$
Ta có $\Delta' = 4(\sqrt{3}\cos x - 1)^2$. Khi đó:
$$\left[\begin{aligned} \sin x &= -\sqrt{3}\cos x + 1 \\ \sin x &= \frac{\sqrt{3}\cos x - 1}{3} \end{aligned}\right. \Leftrightarrow \left[\begin{aligned} \sin x + \sqrt{3}\cos x &= 1 \\ 3\sin x - \sqrt{3}\cos x &= -1 \end{aligned}\right.$$
$$\Leftrightarrow \left[\begin{aligned} \sin\left(x+\frac{\pi}{3}\right) &= \frac{1}{2} \\ \sin\left(x-\frac{\pi}{6}\right) &= -\frac{1}{2\sqrt{3}} \end{aligned}\right. \Leftrightarrow \left[\begin{aligned} x &= -\frac{\pi}{6} + k2\pi \\ x &= \frac{\pi}{2} + k2\pi \\ x &= \frac{\pi}{6} + \arcsin\left(-\frac{1}{2\sqrt{3}}\right) + k2\pi \\ x &= \frac{7\pi}{6} - \arcsin\left(-\frac{1}{2\sqrt{3}}\right) + k2\pi \end{aligned}\right. \quad (k \in \mathbb{Z}).$$

**Cách 2.** *Sử dụng công thức $\cos 2x = \cos^2 x - \sin^2 x$ đưa về phương trình có dạng bậc hai ẩn là $\cos x$.*

$$(1) \Leftrightarrow 3\cos^2 x - 2\sqrt{3}(\sin x + 1)\cos x - 3\sin^2 x + 2\sin x + 1 = 0.$$
Ta có $\Delta' = 12\sin^2 x$. Khi đó:
$$\left[\begin{aligned} \cos x &= \frac{-\sin x + 1}{\sqrt{3}} \\ \cos x &= \frac{3\sin x + 1}{\sqrt{3}} \end{aligned}\right. \Leftrightarrow \left[\begin{aligned} \sin x + \sqrt{3}\cos x &= 1 \\ 3\sin x - \sqrt{3}\cos x &= -1 \end{aligned}\right.$$
$$\Leftrightarrow \left[\begin{aligned} \sin\left(x+\frac{\pi}{3}\right) &= \frac{1}{2} \\ \sin\left(x-\frac{\pi}{6}\right) &= -\frac{1}{2\sqrt{3}} \end{aligned}\right. \Leftrightarrow \left[\begin{aligned} x &= -\frac{\pi}{6} + k2\pi \\ x &= \frac{\pi}{2} + k2\pi \\ x &= \frac{\pi}{6} + \arcsin\left(-\frac{1}{2\sqrt{3}}\right) + k2\pi \\ x &= \frac{7\pi}{6} - \arcsin\left(-\frac{1}{2\sqrt{3}}\right) + k2\pi \end{aligned}\right. \quad (k \in \mathbb{Z}).$$

**Cách 3.** *Sử dụng công thức $\cos 2x = \cos^2 x - \sin^2 x$ đưa về phương trình có dạng $A^2 = B^2$.*

$$\begin{aligned}
(1) &\Leftrightarrow \sin^2 x - 2\sqrt{3}\sin x\cos x + 3\cos^2 x + 2(\sin x - \sqrt{3}\cos x) + 1 = 4\sin^2 x \\
&\Leftrightarrow (\sin x - \sqrt{3}\cos x + 1)^2 = 4\sin^2 x \\
&\Leftrightarrow \left[\begin{aligned} \sin x - \sqrt{3}\cos x + 1 &= 2\sin x \\ \sin x - \sqrt{3}\cos x + 1 &= -2\sin x \end{aligned}\right. \Leftrightarrow \left[\begin{aligned} \sin x + \sqrt{3}\cos x &= 1 \\ 3\sin x - \sqrt{3}\cos x &= -1 \end{aligned}\right.
\end{aligned}$$
Giải tiếp như trên, thu được cùng bốn họ nghiệm.

**Cách 4.** *Sử dụng $a\cos x - b\sin x = \sqrt{a^2+b^2}\cos(x+\alpha)$.*

$$\begin{aligned}
(1) &\Leftrightarrow \sqrt{3}(\sqrt{3}\cos 2x - \sin 2x) - 2(\sqrt{3}\cos x - \sin x) + 1 = 0 \\
&\Leftrightarrow 2\sqrt{3}\cos\left(2x+\frac{\pi}{6}\right) - 4\cos\left(x+\frac{\pi}{6}\right) + 1 = 0 \\
&\Leftrightarrow 4\cos\frac{\pi}{6}\cos\left(2x+\frac{\pi}{6}\right) - 4\cos\left(x+\frac{\pi}{6}\right) + 1 = 0 \\
&\Leftrightarrow 2\cos 2x + 2\cos\left(2x+\frac{\pi}{3}\right) - 4\cos\left(x+\frac{\pi}{6}\right) + 1 = 0 \\
&\Leftrightarrow 2\cos 2x + 4\cos^2\left(x+\frac{\pi}{6}\right) - 4\cos\left(x+\frac{\pi}{6}\right) - 1 = 0 \\
&\Leftrightarrow \left[2\cos\left(x+\frac{\pi}{6}\right) - 1\right]^2 = 2 - 2\cos 2x = 4\sin^2 x \\
&\Leftrightarrow \left[\begin{aligned} 2\cos\left(x+\frac{\pi}{6}\right) - 1 &= 2\sin x \\ 2\cos\left(x+\frac{\pi}{6}\right) - 1 &= -2\sin x \end{aligned}\right. \Leftrightarrow \left[\begin{aligned} \sin x + \sqrt{3}\cos x &= 1 \\ 3\sin x - \sqrt{3}\cos x &= -1 \end{aligned}\right.
\end{aligned}$$
Giải tiếp như trên, thu được bốn họ nghiệm tương tự.

**Cách 5.** *Đưa về phương trình bậc bốn ẩn $t = \tan\dfrac{x}{2}$.*

- **TH1:** Xét $\cos\dfrac{x}{2} = 0$ không thỏa mãn PT.
- **TH2:** Xét $\cos\dfrac{x}{2} \ne 0$, đặt $t = \tan\dfrac{x}{2}$. PT đã cho trở thành:
$$(4+2\sqrt{3})t^4 + (4\sqrt{3}+4)t^3 - 16t^2 + (4-4\sqrt{3})t + 4-2\sqrt{3} = 0$$
$$\Leftrightarrow \left[\begin{aligned} t &= 1 \\ t &= -2+\sqrt{3} \\ (2+\sqrt{3})t^2 + (3+3\sqrt{3})t - 1 &= 0 \end{aligned}\right. \Leftrightarrow \left[\begin{aligned} t &= 1 \\ t &= -2+\sqrt{3} \\ t_{1,2} &= \frac{-3-3\sqrt{3} \pm \sqrt{44+22\sqrt{3}}}{4+2\sqrt{3}} \end{aligned}\right. \Rightarrow \left[\begin{aligned} x &= \frac{\pi}{2} + k2\pi \\ x &= -\frac{\pi}{6} + k2\pi \\ x &= 2\arctan t_{1,2} + k2\pi \end{aligned}\right.$$

**Cách 6.** *Sử dụng công thức $\cos 2x = 1 - 2\sin^2 x$ và phương trình hệ quả.*

$$\begin{aligned}
(1) &\Leftrightarrow 3 - 6\sin^2 x + 2\sin x + 1 = 2\sqrt{3}\sin x\cos x + 2\sqrt{3}\cos x \\
&\Leftrightarrow (1 - \sin x)(3\sin x + 2) = \sqrt{3}\cos x(\sin x + 1) \quad (*) \\
&\stackrel{\text{bp}}{\Rightarrow} (1 - \sin x)^2(3\sin x + 2)^2 = 3(1 - \sin^2 x)(\sin x + 1)^2 \\
&\Rightarrow \left[\begin{aligned} 1 - \sin x &= 0 \\ 12\sin^3 x + 12\sin^2 x + \sin x - 1 &= 0 \end{aligned}\right. \Rightarrow \left[\begin{aligned} \sin x &= 1 \\ \sin x &= -\frac{1}{2} \\ 6\sin^2 x + 3\sin x - 1 &= 0 \end{aligned}\right. \Rightarrow \left[\begin{aligned} \sin x &= 1 \\ \sin x &= -\frac{1}{2} \\ \sin x &= \frac{-3-\sqrt{33}}{12} \\ \sin x &= \frac{-3+\sqrt{33}}{12} \end{aligned}\right.
\end{aligned}$$

Thử lại vào $(*)$:
- Với $\sin x = 1$ thay vào $(*)$ ta được $\cos x = 0$. Vậy $x = \dfrac{\pi}{2} + k2\pi$.
- Với $\sin x = -\dfrac{1}{2}$ thay vào $(*)$ ta được $\cos x = \dfrac{\sqrt{3}}{2}$. Vậy $x = -\dfrac{\pi}{6} + k2\pi$.
- Với $\sin x = \dfrac{-3+\sqrt{33}}{12}$ thay vào $(*)$ ta được $\cos x = \dfrac{3\sqrt{11}+\sqrt{3}}{12}$. Vậy $x = \alpha + k2\pi$ với $\sin\alpha = \dfrac{-3+\sqrt{33}}{12}$ và $\cos\alpha = \dfrac{3\sqrt{11}+\sqrt{3}}{12}$.
- Với $\sin x = \dfrac{-3-\sqrt{33}}{12}$ thay vào $(*)$ ta được $\cos x = \dfrac{-3\sqrt{11}+\sqrt{3}}{12}$. Vậy $x = \beta + k2\pi$ với $\sin\beta = \dfrac{-3-\sqrt{33}}{12}$ và $\cos\beta = \dfrac{-3\sqrt{11}+\sqrt{3}}{12}$.

— *Trần Đức Phương (GV THPT Giao Thủy, Nam Định)*

*Nhận xét.* Ngoài 6 cách giải của bạn Trần Đức Phương, người giới thiệu bài toán, Tòa soạn Tạp chí không nhận được lời giải nào của các bạn gửi về. — *Lê Mai (Hà Nội)*

---

## Bài toán 43 (Đề bài kỳ này)

Mời các bạn gửi lời giải **Bài toán 43** dưới đây về Tòa soạn Tạp chí TH&TT trước ngày 30.11.2020.

**Bài toán 43.** Cho $x, y$ là các số thực thỏa mãn $x^2 - xy + y^2 = 3$. Tìm giá trị lớn nhất và giá trị nhỏ nhất của biểu thức $P = x^2 + y^2$. *(Đề thi vào lớp 10 chuyên Toán TP. Hồ Chí Minh).*

— *Trần Văn Hạnh (GV ĐH Phạm Văn Đồng, Quảng Ngãi)*
