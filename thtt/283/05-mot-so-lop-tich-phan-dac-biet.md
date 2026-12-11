---
layout: thtt_article
title: "Một số lớp tích phân đặc biệt"
slug: "05-mot-so-lop-tich-phan-dac-biet"
section: "Chuẩn bị thi vào Đại học"
author: "Đặng Thanh Hải (GV khoa cơ bản Học viện Phòng không Không quân, Hà Tây)"
issue: 283
month: "01"
year: 2001
magazine_pages: "5–6"
pages: "5–6"
lang: vi
permalink: /thtt/283/05-mot-so-lop-tich-phan-dac-biet/
---

Trong các kì thi tuyển sinh vào các trường đại học và cao đẳng thường gặp các bài toán về phép tính tích phân. Nếu biết khai thác và mở rộng các bài toán đó ta thu được các kết quả khá đẹp về các tính chất của tích phân và vận dụng các tính chất này giúp ta giải được một số lượng lớn các bài tập về phép tính tích phân cuối cấp THPT. Sau đây là một số tính chất của tích phân và các vận dụng của nó.

### Tính chất 1

*Nếu $f(x)$ liên tục và là hàm lẻ trên $[-a, a]$ thì*
$$I = \int_{-a}^{a} f(x)\,dx = 0.$$

**Lời giải.** Ta có $I = \int_{-a}^{a} f(x)\,dx = \int_{-a}^{0} f(x)\,dx + \int_{0}^{a} f(x)\,dx$.

Đặt $x = -t \implies dx = -dt$, do $f(x)$ là hàm lẻ $\implies f(-t) = -f(t)$.
$$I = \int_{0}^{a} f(-t)\,dt + \int_{0}^{a} f(x)\,dx = -\int_{0}^{a} f(t)\,dt + \int_{0}^{a} f(x)\,dx = 0 \quad (\text{đpcm}).$$

**Vận dụng:** Tính $I = \int_{-1/2}^{1/2} \cos x \cdot \ln\!\left(\dfrac{1 - x}{1 + x}\right) dx$.

*Lời giải.* Rõ ràng $f(x) = \cos x \cdot \ln\!\left(\dfrac{1 - x}{1 + x}\right)$ liên tục trên $\left[-\dfrac{1}{2}, \dfrac{1}{2}\right]$. Có
$$f(x) + f(-x) = \cos x \left[\ln\!\left(\frac{1 - x}{1 + x}\right) + \ln\!\left(\frac{1 + x}{1 - x}\right)\right] = \cos x \cdot \ln 1 = 0$$
$\implies f(x)$ là hàm lẻ trên $\left[-\dfrac{1}{2}, \dfrac{1}{2}\right]$, vậy theo tính chất 1 ta có $I = 0$.

### Tính chất 2

*Nếu $f(x)$ liên tục và là hàm chẵn trên $[-a, a]$ thì*
$$I = \int_{-a}^{a} f(x)\,dx = 2\int_{0}^{a} f(x)\,dx.$$

Chứng minh tương tự như tính chất 1, chú ý $f(-x) = f(x)$.

**Vận dụng:** Tính $I = \int_{-1}^{1} \dfrac{x^4 + \sin x}{x^2 + 1}\,dx$ *(đề thi tuyển sinh ĐH Lâm nghiệp – 1999)*.

*Lời giải.* Ta có:
$$I = \int_{-1}^{1} \frac{x^4}{x^2 + 1}\,dx + \int_{-1}^{1} \frac{\sin x}{x^2 + 1}\,dx.$$

Dễ thấy $\dfrac{\sin x}{x^2 + 1}$ là hàm lẻ trên $[-1, 1]$, từ tính chất 1 $\implies \int_{-1}^{1} \dfrac{\sin x}{x^2 + 1}\,dx = 0$, còn $\dfrac{x^4}{x^2 + 1}$ là hàm chẵn trên $[-1, 1]$ nên theo tính chất 2:
$$\begin{aligned}
I &= 2\int_{0}^{1} \frac{x^4}{x^2 + 1}\,dx = 2\int_{0}^{1} \frac{x^4 - 1 + 1}{x^2 + 1}\,dx \\
&= 2\left[\int_{0}^{1} x^2\,dx - \int_{0}^{1} dx + \int_{0}^{1} \frac{dx}{x^2 + 1}\right] \\
&= 2\left[\left.\left(\frac{1}{3}x^3 - x\right)\right|_{0}^{1} + \left.\operatorname{arctg} x\right|_{0}^{1}\right] = \frac{\pi}{2} - \frac{4}{3}.
\end{aligned}$$

### Tính chất 3

*Nếu $f(x)$ liên tục trên $[0, 1]$ thì*
$$\int_{0}^{\pi/2} f(\sin x)\,dx = \int_{0}^{\pi/2} f(\cos x)\,dx.$$

**Lời giải.** Đặt $t = \dfrac{\pi}{2} - x \implies dx = -dt$:
$$\int_{0}^{\pi/2} f(\sin x)\,dx = -\int_{\pi/2}^{0} f\!\left[\sin\!\left(\frac{\pi}{2} - t\right)\right] dt = \int_{0}^{\pi/2} f(\cos t)\,dt = \int_{0}^{\pi/2} f(\cos x)\,dx \quad (\text{đpcm}).$$

**Vận dụng:** Tính $I = \int_{0}^{\pi/2} \dfrac{\cos^n x}{\cos^n x + \sin^n x}\,dx$ ($n \in \mathbb{N}^*$).

*Lời giải.* Áp dụng tính chất 3 $\implies I = \int_{0}^{\pi/2} \dfrac{\sin^n x}{\sin^n x + \cos^n x}\,dx$.
$$\implies 2I = \int_{0}^{\pi/2} \frac{\cos^n x}{\cos^n x + \sin^n x}\,dx + \int_{0}^{\pi/2} \frac{\sin^n x}{\sin^n x + \cos^n x}\,dx = \int_{0}^{\pi/2} dx = \left.x\right|_{0}^{\pi/2} = \frac{\pi}{2} \implies I = \frac{\pi}{4}.$$

### Tính chất 4

*Nếu $a > 0$, $f(x)$ là hàm chẵn, liên tục trên $\mathbb{R}$ thì với mọi số thực dương $\alpha$ ta có:*
$$\int_{-\alpha}^{\alpha} \frac{f(x)\,dx}{a^x + 1} = \int_{0}^{\alpha} f(x)\,dx.$$

**Lời giải.** Đặt $x = -t \implies dx = -dt$, chú ý $f(-t) = f(t)$:
$$I = \int_{-\alpha}^{0} \frac{f(x)\,dx}{a^x + 1} = -\int_{\alpha}^{0} \frac{f(-t)\,dt}{a^{-t} + 1} = \int_{0}^{\alpha} \frac{f(t)\,dt}{\frac{1}{a^t} + 1} = \int_{0}^{\alpha} \frac{a^t f(t)\,dt}{a^t + 1}.$$

Vậy:
$$\int_{-\alpha}^{\alpha} \frac{f(x)\,dx}{a^x + 1} = \int_{0}^{\alpha} \frac{a^x f(x)\,dx}{a^x + 1} + \int_{0}^{\alpha} \frac{f(x)\,dx}{a^x + 1} = \int_{0}^{\alpha} f(x)\,dx \quad (\text{đpcm}).$$

**Vận dụng:** Tính $I = \int_{-1}^{1} \dfrac{x^4}{1 + 2^x}\,dx$ *(Đề thi tuyển sinh Học viện Công nghệ Bưu chính Viễn thông – 1999)*.

*Lời giải.* Vận dụng tính chất 4 với $a = 2 > 0$, $f(x) = x^4$ là hàm chẵn, liên tục trên $\mathbb{R}$ ta có:
$$I = \int_{0}^{1} x^4\,dx = \left.\frac{1}{5}x^5\right|_{0}^{1} = \frac{1}{5}.$$

### Tính chất 5

*Nếu $f(x)$ liên tục trên $[0, 1]$ thì*
$$\int_{0}^{\pi} x f(\sin x)\,dx = \frac{\pi}{2}\int_{0}^{\pi} f(\sin x)\,dx.$$

**Lời giải.** Đặt $x = \pi - t \implies dx = -dt$:
$$\begin{aligned}
I &= \int_{0}^{\pi} x f(\sin x)\,dx = -\int_{\pi}^{0} (\pi - t) f[\sin(\pi - t)]\,dt \\
&= \int_{0}^{\pi} (\pi - t) f(\sin t)\,dt = \int_{0}^{\pi} (\pi - x) f(\sin x)\,dx \\
&= \pi\int_{0}^{\pi} f(\sin x)\,dx - \int_{0}^{\pi} x f(\sin x)\,dx = \pi\int_{0}^{\pi} f(\sin x)\,dx - I \\
\implies 2I &= \pi\int_{0}^{\pi} f(\sin x)\,dx \implies I = \frac{\pi}{2}\int_{0}^{\pi} f(\sin x)\,dx \quad (\text{đpcm}).
\end{aligned}$$

**Vận dụng:** Tính $I = \int_{0}^{\pi} \dfrac{x \sin x}{9 + 4\cos^2 x}\,dx$ *(câu IVa, đề 11, bộ đề thi tuyển sinh)*.

*Lời giải.* Ta có $f(x) = \dfrac{\sin x}{9 + 4\cos^2 x} = \dfrac{\sin x}{9 + 4(1 - \sin^2 x)}$.

Từ tính chất 5 $\implies I = \dfrac{\pi}{2}\int_{0}^{\pi} \dfrac{\sin x}{9 + 4\cos^2 x}\,dx$:
$$\begin{aligned}
I &= \frac{\pi}{2}\left(-\frac{1}{2}\right)\int_{0}^{\pi} \frac{d(2\cos x)}{(2\cos x)^2 + 3^2} = \left.-\frac{\pi}{4}\cdot\frac{1}{3}\operatorname{arctg}\frac{2\cos x}{3}\right|_{0}^{\pi} \\
&= -\frac{\pi}{12}\left[\operatorname{arctg}\!\left(-\frac{2}{3}\right) - \operatorname{arctg}\frac{2}{3}\right] = \frac{\pi}{6}\operatorname{arctg}\frac{2}{3}.
\end{aligned}$$
