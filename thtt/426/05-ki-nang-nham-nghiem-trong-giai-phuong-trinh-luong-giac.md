---
layout: thtt_article
title: "Kĩ năng nhẩm nghiệm trong giải phương trình lượng giác"
slug: "05-ki-nang-nham-nghiem-trong-giai-phuong-trinh-luong-giac"
section: "Chuẩn bị thi vào đại học"
author: "Trần Quốc Luật (GV Trường THPT chuyên Hà Tĩnh)"
issue: 426
month: "12"
year: 2012
magazine_pages: "9–11"
pages: "9–11"
lang: vi
permalink: /thtt/426/05-ki-nang-nham-nghiem-trong-giai-phuong-trinh-luong-giac/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/426/photos/header-daihoc.webp' | relative_url }}" alt="Chuẩn bị cho kì thi tốt nghiệp THPT và thi vào Đại học">
</figure>

## I. Phương pháp

Trong giải phương trình đại số hoặc vô tỉ, việc nhẩm được một nghiệm $x = a$ giúp ta tách ghép để làm xuất hiện nhân tử $(x - a)$. Với phương trình lượng giác, mỗi họ nghiệm lại có thể tương ứng với nhiều nhân tử khác nhau — chẳng hạn nghiệm $x = \dfrac{\pi}{6}$ có thể gắn với $2\sin x - 1$, $2\cos x - \sqrt{3}$ hoặc $\cos x - \sqrt{3}\sin x$. Thay vì ghi nghiệm cụ thể, ta biểu diễn chúng qua các phương trình lượng giác cơ bản. Bảng dưới đây tổng hợp một số họ biểu thức thường có nghiệm chung:

| Họ biểu thức | Phương trình nghiệm cơ bản |
|---|---|
| $\sin 2x;\; \sin 3x;\; 1 \pm \cos x$ | $\sin x = 0$ |
| $\cos\left(\dfrac{\pi}{4} + \dfrac{x}{2}\right);\; \sin x + \cos 2x$ | $\sin x = 1$ |
| $\cos x;\; \cos\left(\dfrac{\pi}{4} - \dfrac{x}{2}\right)$ | $\sin x = -1$ |
| $\sin 2x;\; \cos 3x$ | $\cos x = 0$ |
| $\sin\dfrac{x}{2};\; \sin x;\; \cos 2x - \cos x$ | $\cos x = 1$ |
| $\cos\dfrac{x}{2};\; \sin x$ | $\cos x = -1$ |
| $\cos 2x;\; 1 \mp \sin 2x;\; \cos^3 x \mp \sin^3 x;\; \cos 3x \pm \sin 3x;\; \cos\left(x \pm \dfrac{\pi}{4}\right);\; \tan x - \cot x$ | $\tan x = \pm 1,\; \sin x \pm \cos x = 0$ |

## II. Thí dụ minh họa

**Thí dụ 1.** *Giải phương trình $2\cos^3 x + \cos 2x + \sin x = 0$. $\quad (1)$*

*Nhận xét.* Sự xuất hiện của $\cos x$ và $\cos 2x + \sin x$ gợi ý nghiệm $\sin x = 1$, nên ta tạo nhân tử $1 - \sin x$.

**Lời giải.**

$$\begin{aligned}
\text{(1)} &\Leftrightarrow 2\cos x(1 + \sin x)(1 - \sin x) + (1 - \sin x)(1 + 2\sin x) = 0 \\
&\Leftrightarrow (1 - \sin x)\bigl((\cos x + \sin x)^2 + 2(\cos x + \sin x)\bigr) = 0 \\
&\Leftrightarrow (1 - \sin x)(\cos x + \sin x)(\cos x + \sin x + 2) = 0 \\
&\Leftrightarrow \left[\begin{array}{l} \sin x = 1 \\ \sin x + \cos x = 0 \end{array}\right. \Leftrightarrow \left[\begin{array}{l} x = \dfrac{\pi}{2} + k2\pi \\ x = -\dfrac{\pi}{4} + k\pi,\; k \in \mathbb{Z}. \end{array}\right. \quad \square
\end{aligned}$$

**Thí dụ 2.** *Giải phương trình $\dfrac{\sqrt{\sin^3 x} + 1}{\cos x} + \sin x = \dfrac{1}{2}\sin 2x + \cos x$. $\quad (2)$*

*Nhận xét.* Dễ thấy $\sin x = 0$ thỏa mãn hai vế, nên ta biến đổi xuất hiện nhân tử $\sin x$.

**Lời giải.** Điều kiện $\cos x \ne 0$ và $\sin x \ge 0$. Phương trình (2) tương đương với:

$$\begin{aligned}
&\sin x\sqrt{\sin x} + 1 + \sin x\cos x - \sin x\cos^2 x - \cos^2 x = 0 \\
&\Leftrightarrow \sin x\bigl(\sqrt{\sin x} + \sin x + \cos x - \cos^2 x\bigr) = 0 \\
&\Leftrightarrow \sin x\left(\left(\sqrt{\sin x} + \frac{1}{2}\right)^2 - \left(\cos x - \frac{1}{2}\right)^2\right) = 0 \\
&\Leftrightarrow \sin x(\sqrt{\sin x} + \cos x)(\sqrt{\sin x} - \cos x + 1) = 0 \\
&\Leftrightarrow \left[\begin{array}{l} \sin x = 0 \\ \cos x = 1 \\ \sin x = \dfrac{-1 + \sqrt{5}}{2}. \end{array}\right. \quad \square
\end{aligned}$$

**Thí dụ 3.** *Giải phương trình $\ln\bigl(1 + (\sin x + \cos x)^2\bigr) = 2\cos^2\left(x - \dfrac{\pi}{4}\right)$. $\quad (3)$*

**Lời giải.** Ta có $2\cos^2\left(x - \dfrac{\pi}{4}\right) = 1 + \cos\left(2x - \dfrac{\pi}{2}\right) = (\sin x + \cos x)^2$. Đặt $t = (\sin x + \cos x)^2 \ge 0$ và xét $f(t) = \ln(1 + t) - t$. Vì $f'(t) = \dfrac{-t}{1 + t} \le 0$ với mọi $t \ge 0$ và $f(0) = 0$, nên $f(t) = 0 \Leftrightarrow t = 0$. Do đó

$$\text{(3)} \Leftrightarrow \sin x + \cos x = 0 \Leftrightarrow x = -\frac{\pi}{4} + k\pi,\; k \in \mathbb{Z}. \quad \square$$

**Thí dụ 4.** *Giải phương trình $\sqrt{3}(2\cos^2 x + \cos x - 2) + \sin x(3 - 2\cos x) = 0$. $\quad (4)$*

**Lời giải.** Nhẩm được nghiệm $\sin x = \dfrac{\sqrt{3}}{2}$, ta phân tích (4) thành

$$\sqrt{3}\cos x + 3\sin x - 2\sqrt{3}\sin^2 x - 2\sin x\cos x = 0 \Leftrightarrow (2\sin x - \sqrt{3})(\sqrt{3}\sin x + \cos x) = 0$$

$$\Leftrightarrow \left[\begin{array}{l} \sin x = \dfrac{\sqrt{3}}{2} \\ \cos\left(x - \dfrac{\pi}{3}\right) = 0 \end{array}\right. \Leftrightarrow \left[\begin{array}{l} x = \dfrac{\pi}{3} + k2\pi \\ x = \dfrac{2\pi}{3} + k2\pi \\ x = \dfrac{5\pi}{6} + k\pi,\; k \in \mathbb{Z}. \end{array}\right. \quad \square$$

**Thí dụ 5.** *Giải phương trình $2\left(\sin x + \sin\left(x - \dfrac{\pi}{4}\right)\right)\left(\sin x - \sin\left(x - \dfrac{\pi}{4}\right)\right) = \tan x$. $\quad (5)$*

**Lời giải.** Biến đổi (5) về

$$2\left(\sin^2 x - \sin^2\left(x - \frac{\pi}{4}\right)\right) = \tan x \Leftrightarrow 2\sin^2 x = \tan x + 1 - \sin 2x$$

$$\Leftrightarrow \left(2\sin x + \frac{1}{\cos x}\right)(\sin x + \cos x) = 0 \Leftrightarrow x = -\frac{\pi}{4} + k\pi,\; k \in \mathbb{Z}. \quad \square$$

**Thí dụ 6.** *Giải phương trình $\cos^3 x - \sin^3 x = 2\cos 2x(\sqrt{\sin x} + \sqrt{\cos x})$. $\quad (6)$*

**Lời giải.** Điều kiện $\sin x \ge 0$ và $\cos x \ge 0$. Phương trình (6) tương đương với

$$(\cos x - \sin x)(1 + \cos x\sin x) = 2(\cos x - \sin x)(\cos x + \sin x)(\sqrt{\cos x} + \sqrt{\sin x}).$$

Vì $2(\cos x + \sin x)(\sqrt{\cos x} + \sqrt{\sin x}) \ge 2(\cos x + \sin x)^2 > 1 + \cos x\sin x$, nên ta chỉ có $\cos x - \sin x = 0$. Đối chiếu điều kiện được $x = \dfrac{\pi}{4} + k2\pi,\; k \in \mathbb{Z}$. $\square$

**Thí dụ 7.** *Giải phương trình $\left(\dfrac{\cos 4x + \sin 2x}{\cos 3x + \sin 3x}\right)^2 + 2\sqrt{2}\sin\left(x + \dfrac{\pi}{4}\right) = 3$. $\quad (7)$*

**Lời giải.** Điều kiện $\cos x - \sin x \ne 0$ và $\sin 2x \ne -\dfrac{1}{2}$. Nhận thấy $\cos 4x + \sin 2x = (1 - \sin 2x)(1 + 2\sin 2x)$ và $\cos 3x + \sin 3x = (\cos x - \sin x)(1 + 2\sin 2x)$, rút gọn nhân tử chung $1 + 2\sin 2x$ ta đưa về phương trình bậc hai theo $\cos x - \sin x$:

$$(\cos x - \sin x)^2 - 2(\cos x - \sin x) - 3 = 0 \Leftrightarrow (\cos x - \sin x + 1)(\cos x - \sin x - 3) = 0$$

$$\Leftrightarrow \left[\begin{array}{l} x = \dfrac{\pi}{2} + k2\pi \\ x = \pi + k2\pi,\; k \in \mathbb{Z} \end{array}\right. \quad (\text{thỏa mãn ĐK}). \quad \square$$

**Thí dụ 8.** *Giải phương trình $\dfrac{\sin 3x}{\cos 2x} - \dfrac{\cos x}{\cos 2x} = \sqrt{2}\cdot \dfrac{\tan^2 x + 2\tan x - 1}{1 - \tan^2 x}$. $\quad (8)$*

**Lời giải.** Điều kiện $\cos x\cos 2x \ne 0$, $\tan x \ne \pm 1$. Khi đó (8) trở thành

$$\sin 3x - \cos x = \sqrt{2}(\sin 2x - \cos 2x) \Leftrightarrow \sin 3x - \sin\left(\frac{\pi}{2} - x\right) = 2\sin\left(2x - \frac{\pi}{4}\right)$$

$$\Leftrightarrow \cos\left(x + \frac{\pi}{4}\right)\sin\left(2x - \frac{\pi}{4}\right) = \sin\left(2x - \frac{\pi}{4}\right) \Leftrightarrow \sin\left(2x - \frac{\pi}{4}\right) = 0$$

(do $\cos 2x \ne 0$ nên $\cos\left(x + \dfrac{\pi}{4}\right) \ne 1$). Suy ra $x = \dfrac{\pi}{8} + k\dfrac{\pi}{2},\; k \in \mathbb{Z}$ (thỏa mãn ĐK). $\square$

## Bài tập

Giải các phương trình sau:

1. $3 - 4\sin^2 4x = 2\cos 4x(1 + 4\sin x\cos x)$.
2. $\cos 3x + 11\cos x = 2(2\sin 2x + 3\cos 2x + 4)$.
3. $2\sin 2x - \cos 2x = 7\sin x + 2\cos x - 4$.
4. $\cos x(2\sin^2 x + 2\sin x + 1) = 2\cos^3 x + \sin x + 1$.
5. $\sin^3 x + \cos^3 x = \sin x - \cos x$.
6. $\sin x(2\cos^3 x + \sin x + \cos x) = 1 + 2\sin^2 x\cos^2 x$.
7. $\dfrac{\cos^2 x(\cos x - 1)}{\cos x + \sin x} = 2(1 + \sin x)$.
8. $\dfrac{(1 + \sin x + \cos 2x)\sin\left(x + \dfrac{\pi}{4}\right)}{1 + \tan x} = \dfrac{1}{\sqrt{2}}\cos x$. *(Khối A – 2010)*
9. $(\sin 2x + \cos 2x)\cos x + 2\cos 2x - \sin x = 0$. *(Khối B – 2010)*
10. $\dfrac{1 + \sin 2x + \cos 2x}{1 + \cot^2 x} = \sqrt{2}\sin x\sin 2x$. *(Khối A – 2011)*
11. $\sqrt{2}\sin 2x + \cos 2x = 2\cos x - 1$. *(Khối A – 2012)*
