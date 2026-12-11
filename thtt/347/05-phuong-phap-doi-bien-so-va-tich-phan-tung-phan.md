---
layout: thtt_article
title: "Phương pháp đổi biến số và tích phân từng phần"
slug: "05-phuong-phap-doi-bien-so-va-tich-phan-tung-phan"
section: "Chuẩn bị thi vào Đại học"
author: "Nguyễn Anh Dũng (Hà Nội)"
issue: 347
month: "05"
year: 2006
magazine_pages: "9–10"
pages: "9–10"
lang: vi
permalink: /thtt/347/05-phuong-phap-doi-bien-so-va-tich-phan-tung-phan/
---

Trong các kì thi tốt nghiệp THPT và tuyển sinh Đại học, Cao đẳng, tích phân luôn là câu hỏi quen thuộc. Bài viết giới thiệu có tính định hướng một số phép đổi biến số và kĩ thuật tích phân từng phần phù hợp với từng dạng hàm dưới dấu tích phân (những bước tính số cuối cùng đơn giản dành cho bạn đọc tự hoàn thiện).

## 1. Phương pháp đổi biến số

### Dạng chứa $\sqrt{a^2 - b^2 x^2}$
Có hai hướng phổ biến:
- *Hướng 1:* Đặt $x = \dfrac{a}{b}\sin t$, $t \in \left[-\dfrac{\pi}{2}; \dfrac{\pi}{2}\right]$, khi đó $\mathrm{d}x = \dfrac{a}{b}\cos t\,\mathrm{d}t$ và $\sqrt{a^2 - b^2 x^2} = a\cos t$.
- *Hướng 2:* Đặt $t = \sqrt{a^2 - b^2 x^2}$.

**Thí dụ 1 (Đổi biến theo $\sin t$).** Tính $I = \displaystyle\int_0^1 x^2 \sqrt{4 - 3x^2}\,\mathrm{d}x$.

*Lời giải.* Đặt $x = \dfrac{2}{\sqrt{3}}\sin t$, $t \in \left[-\dfrac{\pi}{2}; \dfrac{\pi}{2}\right] \implies \mathrm{d}x = \dfrac{2}{\sqrt{3}}\cos t\,\mathrm{d}t$ và $\sqrt{4 - 3x^2} = 2\cos t$. Đổi cận: $x = 0 \Rightarrow t = 0$; $x = 1 \Rightarrow t = \dfrac{\pi}{3}$. Khi đó:

$$I = \frac{4}{3\sqrt{3}}\int_0^{\frac{\pi}{3}} 4\sin^2 t\cos^2 t\,\mathrm{d}t = \frac{4}{3\sqrt{3}}\int_0^{\frac{\pi}{3}} \sin^2 2t\,\mathrm{d}t = \frac{2}{3\sqrt{3}}\int_0^{\frac{\pi}{3}} (1 - \cos 4t)\,\mathrm{d}t = \left.\frac{2}{3\sqrt{3}}\left(t - \frac{1}{4}\sin 4t\right)\right|_0^{\frac{\pi}{3}}.$$

### Dạng $f(x) = \dfrac{1}{(a^2 + b^2 x^2)^n}$ ($n = 1, 2, \dots$)
Đặt $x = \dfrac{a}{b}\tan t$, $t \in \left(-\dfrac{\pi}{2}; \dfrac{\pi}{2}\right)$.

**Thí dụ 2 (Đổi biến theo $\tan t$).** Tính $I = \displaystyle\int_0^1 \frac{\mathrm{d}x}{(1 + 3x^2)^2}$.

*Lời giải.* Đặt $x = \dfrac{1}{\sqrt{3}}\tan t$, $t \in \left(-\dfrac{\pi}{2}; \dfrac{\pi}{2}\right) \implies \mathrm{d}x = \dfrac{1}{\sqrt{3}}(1 + \tan^2 t)\,\mathrm{d}t$, $1 + 3x^2 = 1 + \tan^2 t$. Với $x = 0 \Rightarrow t = 0$, $x = 1 \Rightarrow t = \dfrac{\pi}{3}$, ta được:

$$I = \frac{1}{\sqrt{3}}\int_0^{\frac{\pi}{3}} \frac{\mathrm{d}t}{1 + \tan^2 t} = \frac{1}{\sqrt{3}}\int_0^{\frac{\pi}{3}} \cos^2 t\,\mathrm{d}t = \frac{1}{2\sqrt{3}}\int_0^{\frac{\pi}{3}} (1 + \cos 2t)\,\mathrm{d}t = \left.\frac{1}{2\sqrt{3}}\left(t + \frac{1}{2}\sin 2t\right)\right|_0^{\frac{\pi}{3}}.$$

### Dạng chứa $\sqrt{ae^x + b}$
Đặt $t = \sqrt{ae^x + b}$.

**Thí dụ 3.** Tính $I = \displaystyle\int_{\ln 4}^{\ln 12} \sqrt{e^x - 3}\,\mathrm{d}x$.

*Lời giải.* Đặt $t = \sqrt{e^x - 3} \Rightarrow e^x = t^2 + 3 \Rightarrow e^x\,\mathrm{d}x = 2t\,\mathrm{d}t \Rightarrow \mathrm{d}x = \dfrac{2t\,\mathrm{d}t}{t^2 + 3}$. Đổi cận: $x = \ln 4 \Rightarrow t = 1$; $x = \ln 12 \Rightarrow t = 3$. Ta có:

$$I = \int_1^3 \frac{2t^2\,\mathrm{d}t}{t^2 + 3} = 2\int_1^3 \mathrm{d}t - 6\int_1^3 \frac{\mathrm{d}t}{t^2 + 3} = 4 - 6I_1,$$

với $I_1 = \displaystyle\int_1^3 \frac{\mathrm{d}t}{t^2 + 3}$ tính được bằng cách đặt $t = \sqrt{3}\tan u$, $u \in \left(-\dfrac{\pi}{2}; \dfrac{\pi}{2}\right)$.

## 2. Phương pháp tích phân từng phần

### Dạng $p(x)f(x)$ với $p(x)$ là đa thức, $f(x)$ là hàm lượng giác
Đặt $\begin{cases} u = p(x) \\ \mathrm{d}v = f(x)\,\mathrm{d}x \end{cases} \Rightarrow \begin{cases} \mathrm{d}u = p'(x)\,\mathrm{d}x \\ v = \int f(x)\,\mathrm{d}x. \end{cases}$

**Thí dụ 4.** Tính $I = \displaystyle\int_0^{\frac{\pi}{2}} x\sin x\cos 2x\,\mathrm{d}x$.

*Lời giải.* Viết $I = \dfrac{1}{2}\displaystyle\int_0^{\frac{\pi}{2}} x(\sin 3x - \sin x)\,\mathrm{d}x$. Đặt $u = \dfrac{x}{2}$, $\mathrm{d}v = (\sin 3x - \sin x)\,\mathrm{d}x \Rightarrow \mathrm{d}u = \dfrac{\mathrm{d}x}{2}$, $v = -\dfrac{1}{3}\cos 3x + \cos x$:

$$I = \left.\frac{x}{2}\left(-\frac{1}{3}\cos 3x + \cos x\right)\right|_0^{\frac{\pi}{2}} - \frac{1}{2}\int_0^{\frac{\pi}{2}} \left(-\frac{1}{3}\cos 3x + \cos x\right)\mathrm{d}x = 0 + \left.\left(\frac{1}{18}\sin 3x - \frac{1}{2}\sin x\right)\right|_0^{\frac{\pi}{2}} = -\frac{5}{9}.$$

### Dạng $p(x)f(e^x)$ với $p(x)$ là đa thức
Đặt $u = p(x)$, $\mathrm{d}v = f(e^x)\,\mathrm{d}x$.

**Thí dụ 5.** Tính $I = \displaystyle\int_0^1 (2x - 1)e^x\,\mathrm{d}x$.

*Lời giải.* Đặt $u = 2x - 1$, $\mathrm{d}v = e^x\,\mathrm{d}x \Rightarrow \mathrm{d}u = 2\,\mathrm{d}x$, $v = e^x$:

$$I = \left.(2x - 1)e^x\right|_0^1 - \int_0^1 2e^x\,\mathrm{d}x = e + 1 - \left.2e^x\right|_0^1 = -e + 3.$$

### Dạng $p(x)\ln(f(x))$ với $p(x)$ là đa thức hoặc hàm lượng giác
Đặt $u = \ln(f(x))$, $\mathrm{d}v = p(x)\,\mathrm{d}x$.

**Thí dụ 6.** Tính $I = \displaystyle\int_0^1 \frac{\ln(x + 1)\,\mathrm{d}x}{(x + 2)^2}$.

*Lời giải.* Đặt $u = \ln(x + 1)$, $\mathrm{d}v = \dfrac{\mathrm{d}x}{(x + 2)^2} \Rightarrow \mathrm{d}u = \dfrac{\mathrm{d}x}{x + 1}$, $v = \dfrac{-1}{x + 2}$:

$$I = \left.-\frac{\ln(x + 1)}{x + 2}\right|_0^1 + \int_0^1 \frac{\mathrm{d}x}{(x + 1)(x + 2)} = -\frac{1}{3}\ln 2 + I_1,$$

trong đó:

$$I_1 = \int_0^1 \left(\frac{1}{x + 1} - \frac{1}{x + 2}\right)\mathrm{d}x = \left.\ln\frac{x + 1}{x + 2}\right|_0^1 = \ln\frac{4}{3}.$$

## Bài tập luyện tập

Tính các tích phân sau:

1. $\displaystyle\int_0^{\frac{\pi}{2}} \frac{x\,\mathrm{d}x}{1 + \sin 2x}$
2. $\displaystyle\int_{\ln 3}^{\ln 8} \frac{x e^x}{\sqrt{e^x + 1}}\,\mathrm{d}x$
3. $\displaystyle\int_0^1 \frac{\mathrm{d}x}{\sqrt{x^2 - x + 1}}$
4. $\displaystyle\int_{\sqrt{3}}^{2\sqrt{2}} \frac{\mathrm{d}x}{x\sqrt{x^2 + 1}}$
