---
layout: thtt_article
title: "Một vài điểm cần chú ý khi giải phương trình lượng giác"
slug: "05-mot-vai-diem-can-chu-y-khi-giai-phuong-trinh-luong-giac"
section: "Chuẩn bị thi vào đại học"
author: "Nguyễn Tất Thu (GV THPT Lê Hồng Phong, Biên Hòa, Đồng Nai)"
issue: 393
month: "03"
year: 2010
magazine_pages: "6–8, 12"
pages: "6–8, 12"
lang: vi
permalink: /thtt/393/05-mot-vai-diem-can-chu-y-khi-giai-phuong-trinh-luong-giac/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/393/photos/header-dh.webp' | relative_url }}" alt="Chuẩn bị cho kì thi tốt nghiệp THPT và thi vào Đại học">
</figure>

Phương trình lượng giác (PTLG) luôn xuất hiện trong các đề thi đại học và cũng gây không ít khó khăn cho các thí sinh. Trong bài viết này chúng tôi trao đổi với các bạn một số điểm cần chú ý khi giải các PTLG. Về phương pháp chung thì để giải PTLG ta sử dụng các công thức biến đổi lượng giác đưa phương trình ban đầu về PTLG thường gặp.

Chúng ta biến đổi PTLG đã cho theo các hướng sau:

### 1. Đưa về phương trình bậc nhất đối với $\sin$ và côsin

Với dạng này ta cần lưu ý một số biến đổi sau:

$$\sin x \pm \sqrt{3}\cos x = 2\sin\left(x \pm \frac{\pi}{3}\right) = 2\cos\left(x \mp \frac{\pi}{6}\right)$$

$$\sqrt{3}\sin x \pm \cos x = 2\sin\left(x \pm \frac{\pi}{6}\right) = 2\cos\left(x \mp \frac{\pi}{3}\right)$$

$$\sin x \pm \cos x = \sqrt{2}\sin\left(x \pm \frac{\pi}{4}\right) = \sqrt{2}\cos\left(x \mp \frac{\pi}{4}\right)$$

**★ Thí dụ 1.** *Giải phương trình $\sin 3x - \sqrt{3}\cos 3x = 2\sin 2x \quad (1)$*

**Lời giải.** Ta có $\sin 3x - \sqrt{3}\cos 3x = 2\sin\left(3x - \dfrac{\pi}{3}\right)$. Nên PT $(1) \Leftrightarrow \sin\left(3x - \dfrac{\pi}{3}\right) = \sin 2x$

$$\Leftrightarrow \begin{cases} x = \dfrac{\pi}{3} + k2\pi \\[6pt] x = \dfrac{4\pi}{15} + k\dfrac{2\pi}{5} \end{cases} \quad (k \in \mathbb{Z}). \quad \square$$

**★ Thí dụ 2.** *Giải phương trình $\sin x + \cos x \sin 2x + \sqrt{3}\cos 3x = 2(\cos 4x + \sin^3 x)$* *(Đề thi ĐH khối B – 2009)*

**Lời giải.** Phương trình đã cho tương đương với

$$\frac{3}{2}\sin x + \frac{1}{2}\sin 3x + \sqrt{3}\cos 3x = 2\cos 4x + \frac{3}{2}\sin x - \frac{1}{2}\sin 3x$$

$$\Leftrightarrow \sin 3x + \sqrt{3}\cos 3x = 2\cos 4x \Leftrightarrow \cos\left(3x - \frac{\pi}{6}\right) = \cos 4x \Leftrightarrow \left[\begin{aligned} x &= -\frac{\pi}{6} + k2\pi \\ x &= \frac{\pi}{42} + k\frac{2\pi}{7} \end{aligned}\right. \quad (k \in \mathbb{Z}). \quad \square$$

### 2. Biến đổi về phương trình chỉ chứa một hàm số lượng giác

Với phương pháp này chúng ta cần lưu ý tới một số đẳng thức sau:

- $\sin^4 x + \cos^4 x = 1 - \dfrac{1}{2}\sin^2 2x$;
- $\sin^6 x + \cos^6 x = 1 - \dfrac{3}{4}\sin^2 2x$;
- $\sin 2x = \dfrac{2\tan x}{1+\tan^2 x}$; $\cos 2x = \dfrac{1-\tan^2 x}{1+\tan^2 x}$.

**★ Thí dụ 3.** *Giải phương trình $\dfrac{2(\sin^6 x + \cos^6 x) - \sin x\cos x}{\sqrt{2} - 2\sin x} = 0 \quad (2)$* *(Đề thi ĐH khối A – 2006)*

**Lời giải.** Điều kiện $\sin x \ne \dfrac{\sqrt{2}}{2}$.

$$\text{PT}(2) \Leftrightarrow 2\left(1 - \frac{3}{4}\sin^2 2x\right) - \frac{1}{2}\sin 2x = 0 \Leftrightarrow 3\sin^2 2x + \sin 2x - 4 = 0 \Leftrightarrow \sin 2x = 1 \Leftrightarrow x = \frac{\pi}{4} + k\pi \; (k \in \mathbb{Z}).$$

Đối chiếu điều kiện ta có $x = \dfrac{5\pi}{4} + 2n\pi, \; n \in \mathbb{Z}$ là nghiệm của PT đã cho. $\square$

**★ Thí dụ 4.** *Giải phương trình $\sin^2 2x \cdot \cos 6x + \sin^2 3x = \dfrac{1}{2}\sin\dfrac{11x}{2} \cdot \sin\dfrac{9x}{2} \quad (3)$*

**Lời giải.** Ta có

$$\begin{aligned}
\text{PT}(3) &\Leftrightarrow (1 - \cos 4x)\cos 6x + 1 - \cos 6x = \sin\frac{11x}{2}\sin\frac{9x}{2} \\
&\Leftrightarrow 1 - \cos 4x \cdot \cos 6x = \sin\frac{11x}{2}\sin\frac{9x}{2} \\
&\Leftrightarrow 1 - \frac{1}{2}(\cos 2x + \cos 10x) = \frac{1}{2}(\cos x - \cos 10x) \\
&\Leftrightarrow \cos 2x + \cos x - 2 = 0 \Leftrightarrow 2\cos^2 x + \cos x - 3 = 0 \Leftrightarrow \cos x = 1 \Leftrightarrow x = k2\pi, \; k \in \mathbb{Z}. \quad \square
\end{aligned}$$

**★ Thí dụ 5.** *Giải phương trình $\tan\left(\dfrac{\pi}{4} - x\right) = 5\sin^2 x + 1 \quad (4)$*

**Lời giải.** Điều kiện $\cos\left(x - \dfrac{\pi}{4}\right) \ne 0 \Leftrightarrow x \ne \dfrac{3\pi}{4} + k\pi$.

$$\text{PT}(4) \Leftrightarrow \frac{1-\tan x}{1+\tan x} = \frac{6\tan^2 x + 1}{1+\tan^2 x} \Leftrightarrow \tan x(7\tan^2 x + 5\tan x + 2) = 0 \Leftrightarrow \tan x = 0 \Leftrightarrow x = k\pi, \; k \in \mathbb{Z}. \quad \square$$

**★ Thí dụ 6.** *Giải phương trình $5\sin x - 2 = 3(1 - \sin x)\tan^2 x \quad (5)$* *(Đề thi ĐH Khối B – 2004)*

**Lời giải.** Điều kiện: $\cos x \ne 0 \Leftrightarrow x \ne \dfrac{\pi}{2} + k\pi$.

$$\begin{aligned}
\text{PT}(5) &\Leftrightarrow 5\sin x - 2 = 3(1-\sin x)\frac{\sin^2 x}{\cos^2 x} \Leftrightarrow 5\sin x - 2 = 3(1-\sin x)\frac{\sin^2 x}{1-\sin^2 x} \\
&\Leftrightarrow 5\sin x - 2 = \frac{3\sin^2 x}{1+\sin x} \Leftrightarrow (5\sin x - 2)(1+\sin x) = 3\sin^2 x \Leftrightarrow 2\sin^2 x + 3\sin x - 2 = 0 \\
&\Leftrightarrow \sin x = \frac{1}{2} = \sin\frac{\pi}{6} \Leftrightarrow \left[\begin{aligned} x &= \frac{\pi}{6} + k2\pi \\ x &= \frac{5\pi}{6} + k2\pi \end{aligned}\right., \; k \in \mathbb{Z}.
\end{aligned}$$

Cả hai họ nghiệm này đều thỏa mãn điều kiện nên là hai họ nghiệm của PT $(5)$. $\square$

**★ Thí dụ 7.** *Giải phương trình $\sqrt{3}(\sin 2x + \sin x) + \cos 2x - \cos x = 2 \quad (6)$*

**Lời giải.**

$$\begin{aligned}
\text{PT}(6) &\Leftrightarrow \cos\left(2x - \frac{\pi}{3}\right) + \sin\left(x - \frac{\pi}{6}\right) = 1 \Leftrightarrow 2\sin^2\left(x - \frac{\pi}{6}\right) - \sin\left(x - \frac{\pi}{6}\right) = 0 \\
&\Leftrightarrow \left[\begin{aligned} \sin\left(x - \frac{\pi}{6}\right) &= 0 \\ \sin\left(x - \frac{\pi}{6}\right) &= \frac{1}{2} \end{aligned}\right. \Leftrightarrow \left[\begin{aligned} x &= \frac{\pi}{6} + k\pi \\ x &= \frac{\pi}{3} + k2\pi \\ x &= \pi + k2\pi \end{aligned}\right., \; k \in \mathbb{Z}. \quad \square
\end{aligned}$$

### 3. Biến đổi về phương trình tích

Để biến đổi về phương trình tích, chúng ta cần tạo ra các thừa số chung. Một số lưu ý khi tìm nhân tử chung: Các biểu thức

- $1 + \sin 2x$; $\cos 2x$; $1 + \tan x$; $1 + \cot x$ có thừa số chung là $\sin x + \cos x$.
- $1 - \sin 2x$; $\cos 2x$; $1 - \tan x$; $1 - \cot x$ có thừa số chung là $\cos x - \sin x$.
- $\sin^2 x$; $\tan^2 x$ có thừa số chung là $(1 - \cos x)(1 + \cos x)$.
- $\cos^2 x$; $\cot^2 x$ có thừa số chung là $(1 - \sin x)(1 + \sin x)$.

**★ Thí dụ 8.** *Giải phương trình $\sin\left(2x - \dfrac{\pi}{4}\right) = \sin\left(x - \dfrac{\pi}{4}\right) + \dfrac{\sqrt{2}}{2} \quad (7)$*

**Lời giải.** Ta có

$$\begin{aligned}
\text{PT}(7) &\Leftrightarrow \sin\left(2x - \frac{\pi}{4}\right) - \sin\frac{\pi}{4} = \sin\left(x - \frac{\pi}{4}\right) \Leftrightarrow 2\cos x \sin\left(x - \frac{\pi}{4}\right) = \sin\left(x - \frac{\pi}{4}\right) \\
&\Leftrightarrow \left[\begin{aligned} \sin\left(x - \frac{\pi}{4}\right) &= 0 \\ \cos x &= \frac{1}{2} \end{aligned}\right. \Leftrightarrow \left[\begin{aligned} x &= \frac{\pi}{4} + k\pi \\ x &= \pm\frac{\pi}{3} + k2\pi \end{aligned}\right., \; k \in \mathbb{Z}. \quad \square
\end{aligned}$$

**★ Thí dụ 9.** *Giải phương trình $\cos 2x - 3\sin 2x + 5\sqrt{2}\sin\left(x + \dfrac{9\pi}{4}\right) = 3 \quad (8)$*

**Lời giải.** Ta có

$$\begin{aligned}
\text{PT}(8) &\Leftrightarrow \cos 2x - 3(1 + \sin 2x) + 5(\sin x + \cos x) = 0 \\
&\Leftrightarrow (\cos x + \sin x)(\cos x - \sin x) - 3(\sin x + \cos x)^2 + 5(\sin x + \cos x) = 0 \\
&\Leftrightarrow (\sin x + \cos x)(4\sin x + 2\cos x - 5) = 0 \\
&\Leftrightarrow \sin x + \cos x = 0 \Leftrightarrow x = -\frac{\pi}{4} + k\pi, \; k \in \mathbb{Z}
\end{aligned}$$

(Do $4^2 + 2^2 < 5^2$ nên PT $4\sin x + 2\cos x - 5 = 0$ vô nghiệm). $\square$

**★ Thí dụ 10.** *Giải phương trình $\sin^2\left(\dfrac{x}{2} - \dfrac{\pi}{4}\right)\tan^2 x - \cos^2\dfrac{x}{2} = 0 \quad (9)$* *(Đề thi ĐH khối D – 2003)*

**Lời giải.** Điều kiện: $\cos x \ne 0 \Leftrightarrow x \ne \dfrac{\pi}{2} + k\pi$.

$$\begin{aligned}
\text{PT}(9) &\Leftrightarrow \left(1 - \cos\left(x - \frac{\pi}{2}\right)\right)\frac{\sin^2 x}{\cos^2 x} - (1 + \cos x) = 0 \\
&\Leftrightarrow (1 - \sin x)\frac{\sin^2 x}{1 - \sin^2 x} - (1 + \cos x) = 0 \Leftrightarrow \frac{\sin^2 x}{1 + \sin x} - (1 + \cos x) = 0 \\
&\Leftrightarrow (1 - \cos^2 x) - (1 + \cos x)(1 + \sin x) = 0 \Leftrightarrow (1 + \cos x)(\cos x + \sin x) = 0 \\
&\Leftrightarrow \left[\begin{aligned} \cos x &= -1 \\ \sin x + \cos x &= 0 \end{aligned}\right. \Leftrightarrow \left[\begin{aligned} x &= \pi + k2\pi \\ x &= -\frac{\pi}{4} + k\pi \end{aligned}\right., \; k \in \mathbb{Z}.
\end{aligned}$$

Kết hợp điều kiện ta có $x = \pi + k2\pi$ và $x = -\dfrac{\pi}{4} + k\pi$ ($k \in \mathbb{Z}$) là tất cả các nghiệm của PT $(9)$. $\square$

**★ Thí dụ 11.** *Giải phương trình $\dfrac{\tan^2 x + \tan x}{\tan^2 x + 1} = \dfrac{\sqrt{2}}{2}\sin\left(x + \dfrac{\pi}{4}\right) \quad (10)$* *(Đề thi dự bị D – 2008)*

**Lời giải.** Điều kiện: $x \ne \dfrac{\pi}{2} + k\pi, \; k \in \mathbb{Z}$. Ta có PT $(10)$ tương đương với

$$\begin{aligned}
\cos^2 x(\tan^2 x + \tan x) = \frac{1}{2}(\sin x + \cos x) &\Leftrightarrow 2(\sin^2 x + \sin x\cos x) = \sin x + \cos x \\
&\Leftrightarrow (\sin x + \cos x)(2\sin x - 1) = 0 \\
&\Leftrightarrow \left[\begin{aligned} x &= -\frac{\pi}{4} + k2\pi \\ x &= \frac{\pi}{6} + k2\pi \\ x &= \frac{5\pi}{6} + k2\pi \end{aligned}\right. \quad (k \in \mathbb{Z}).
\end{aligned}$$

Cả ba họ nghiệm này đều thỏa điều kiện bài toán. $\square$

**★ Thí dụ 12.** *Giải phương trình $2\sin 2x - \cos 2x = 7\sin x + 2\cos x - 4 \quad (11)$*

**Lời giải.** Phương trình $(11)$ tương đương với

$$\begin{aligned}
&4\sin x\cos x - 1 + 2\sin^2 x - 7\sin x - 2\cos x + 4 = 0 \\
\Leftrightarrow \; &2\cos x(2\sin x - 1) + (2\sin x - 1)(\sin x - 3) = 0 \\
\Leftrightarrow \; &(2\sin x - 1)(2\cos x + \sin x - 3) = 0 \\
\Leftrightarrow \; &\sin x = \frac{1}{2} \Leftrightarrow \left[\begin{aligned} x &= \frac{\pi}{6} + k2\pi \\ x &= \frac{5\pi}{6} + k2\pi \end{aligned}\right. \quad (k \in \mathbb{Z}).
\end{aligned}$$

(Vì $2\cos x + \sin x \le \sqrt{5} < 3$ nên $2\cos x + \sin x - 3 \ne 0$ với mọi $x$). $\square$

### Bài tập tự luyện

Cuối cùng chúng tôi xin đưa ra một số bài toán để các bạn tự luyện tập. *Giải các phương trình lượng giác sau:*

1. $\cot x + \sin x\left(1 + \tan x \tan\dfrac{x}{2}\right) = 4$;
2. $\dfrac{(1 - 2\sin x)\cos x}{(1 + 2\sin x)(1 - \sin x)} = \sqrt{3}$;
3. $\sqrt{3}\cos 5x - 2\sin 3x\cos 2x - \sin x = 0$;
4. $3\cot^2 x + 2\sqrt{2}\sin^2 x = (2 + 3\sqrt{2})\cos x$;
5. $\dfrac{\cos^2 x(\cos x - 1)}{\sin x + \cos x} = 2(1 + \sin x)$;
6. $1 + \sin x + \cos x + \sin 2x + \cos 2x = 0$;
7. $\cos^4 x + \sin^4 x + \cos\left(x - \dfrac{\pi}{4}\right)\sin\left(3x - \dfrac{\pi}{4}\right) - \dfrac{3}{2} = 0$;
8. $\sin^6 x + \cos^6 x = \sin 2x$;
9. $\cot x - \tan x + 4\sin 2x = \dfrac{2}{\sin 2x}$;
10. $\cos^2 3x\cos 2x - \cos^2 x = 0$.
