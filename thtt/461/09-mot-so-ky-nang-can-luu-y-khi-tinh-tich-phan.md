---
layout: thtt_article
title: "Một số kỹ năng cần lưu ý khi tính tích phân"
slug: "09-mot-so-ky-nang-can-luu-y-khi-tinh-tich-phan"
section: "Diễn đàn dạy học Toán"
author: "Nguyễn Văn Cường (GV THPT Mỹ Đức A, Hà Nội)"
issue: 461
month: "11"
year: 2015
magazine_pages: "27–30"
pages: "27–30"
lang: vi
permalink: /thtt/461/09-mot-so-ky-nang-can-luu-y-khi-tinh-tich-phan/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/461/photos/header-dien-dan-day-hoc.webp' | relative_url }}" alt="Diễn đàn dạy học Toán">
</figure>

Phép tính tích phân là một phần quan trọng của giải tích toán học nói riêng và trong toán học nói chung, không những như là một đối tượng nghiên cứu trọng tâm của giải tích mà còn có đắc lực trong nghiên cứu lý thuyết về phương trình, lý thuyết về hàm số. Trong các kỳ thi tốt nghiệp, Cao đẳng và Đại học thường xuất hiện, gây nhiều khó khăn cho học sinh khi học và thi. Bài viết này xin trình bày *một số kỹ năng cần lưu ý khi tính tích phân*, hy vọng sẽ giúp ích cho học sinh trong kỳ thi sắp tới.

## 1. Kỹ thuật chọn hệ số cho $v$

*Công thức tính tích phân từng phần:*

$$\int_a^b u\,\mathrm{d}v = \left. uv \right|_a^b - \int_a^b v\,\mathrm{d}u.$$

Mục đích khi sử dụng công thức trên là đưa một tích phân phức tạp về một tích phân đơn giản hơn. Khi chọn:

$$\begin{cases} u = p(x) \\ \mathrm{d}v = q(x)\,\mathrm{d}x \end{cases} \Rightarrow \begin{cases} \mathrm{d}u = p'(x)\,\mathrm{d}x \\ v = \int q(x)\,\mathrm{d}x = Q(x) + C \end{cases}$$

với $C$ là hằng số bất kỳ và theo một "thói quen" thì ta thường chọn $C = 0$. Nhưng đôi khi việc chọn $C = 0$ lại làm cho tích phân $\displaystyle\int_a^b v\,\mathrm{d}u$ khó tính toán. Vì $C$ là hằng số bất kỳ nên ta sẽ chọn hệ số $C$ thích hợp để cho $\displaystyle\int_a^b v\,\mathrm{d}u$ dễ tính nhất.

**Thí dụ 1.** *Tính tích phân $I = \displaystyle\int_0^{\frac{\pi}{4}} \frac{\ln(\sin x + 2\cos x)}{\cos^2 x}\,\mathrm{d}x$.*

*Phân tích.* Nếu chọn $\begin{cases} u = \ln(\sin x + 2\cos x) \\ \mathrm{d}v = \dfrac{1}{\cos^2 x}\,\mathrm{d}x \end{cases} \Rightarrow \begin{cases} \mathrm{d}u = \dfrac{\cos x - 2\sin x}{\sin x + 2\cos x}\,\mathrm{d}x \\ v = \tan x \end{cases}$, khi đó $I = \left.\tan x \cdot \ln(\sin x + 2\cos x)\right|_0^{\frac{\pi}{4}} - \displaystyle\int_0^{\frac{\pi}{4}} \frac{(\cos x - 2\sin x)\tan x}{\sin x + 2\cos x}\,\mathrm{d}x$. Tính tích phân sau rất phức tạp.

**Lời giải.** Chọn

$$\begin{cases} u = \ln(\sin x + 2\cos x) \\ \mathrm{d}v = \dfrac{1}{\cos^2 x}\,\mathrm{d}x \end{cases} \Rightarrow \begin{cases} \mathrm{d}u = \dfrac{\cos x - 2\sin x}{\sin x + 2\cos x}\,\mathrm{d}x \\ v = \tan x + 2 = \dfrac{\sin x + 2\cos x}{\cos x}. \end{cases}$$

Khi đó

$$\begin{aligned}
I &= \left.\frac{\sin x + 2\cos x}{\cos x}\cdot\ln(\sin x + 2\cos x)\right|_0^{\frac{\pi}{4}} - \int_0^{\frac{\pi}{4}} \frac{\cos x - 2\sin x}{\cos x}\,\mathrm{d}x \\
&= 3\ln 3 - \frac{7}{2}\ln 2 - \int_0^{\frac{\pi}{4}} \mathrm{d}x - 2\int_0^{\frac{\pi}{4}} \frac{\mathrm{d}(\cos x)}{\cos x} \\
&= 3\ln 3 - \frac{7}{2}\ln 2 - \frac{\pi}{4} - \left. 2\ln|\cos x| \right|_0^{\frac{\pi}{4}} = 3\ln 3 - \frac{5}{2}\ln 2 - \frac{\pi}{4}. \;\blacksquare
\end{aligned}$$

**Thí dụ 2.** *Tính tích phân $I = \displaystyle\int_0^1 \frac{\ln(4x^2 + 8x + 3)}{(x + 1)^3}\,\mathrm{d}x$.*

*Phân tích.* Theo cách thông thường chọn $v = -\dfrac{1}{2(x + 1)^2}$ sẽ dẫn đến $I = -\dfrac{\ln 15}{8} + \dfrac{\ln 3}{2} + 4J$ với $J = \displaystyle\int_0^1 \frac{\mathrm{d}x}{(x + 1)(4x^2 + 8x + 3)}$, cần đồng nhất thức $\dfrac{1}{(x + 1)(2x + 1)(2x + 3)} = \dfrac{-1}{x + 1} + \dfrac{1}{2x + 1} + \dfrac{1}{2x + 3}$ để ra $J = \dfrac{1}{2}\ln\dfrac{15}{3} - \ln 2$ và $I = \dfrac{15}{8}\ln 15 - \dfrac{3}{2}\ln 3 - 4\ln 2$.

**Lời giải.** Chọn

$$\begin{cases} u = \ln(4x^2 + 8x + 3) \\ \mathrm{d}v = \dfrac{1}{(x + 1)^3}\,\mathrm{d}x \end{cases} \Rightarrow \begin{cases} \mathrm{d}u = \dfrac{8(x + 1)}{4x^2 + 8x + 3}\,\mathrm{d}x \\ v = -\dfrac{1}{2(x + 1)^2} + 2 = \dfrac{4x^2 + 8x + 3}{2(x + 1)^2} \end{cases}$$

$$\Rightarrow I = \left.\left[\frac{4x^2 + 8x + 3}{2(x + 1)^2}\cdot\ln(4x^2 + 8x + 3)\right]\right|_0^1 - \int_0^1 \frac{4\,\mathrm{d}x}{x + 1} = \frac{15}{8}\ln 15 - \frac{3}{2}\ln 3 - \left. 4\ln|x + 1| \right|_0^1 = \frac{15}{8}\ln 15 - \frac{3}{2}\ln 3 - 4\ln 2.$$

**Thí dụ 3.** *Tính tích phân $I = \displaystyle\int_2^3 \ln(x^3 - 3x + 2)\,\mathrm{d}x$.*

**Lời giải.** Chọn $\begin{cases} u = \ln(x^3 - 3x + 2) \\ \mathrm{d}v = \mathrm{d}x \end{cases} \Rightarrow \begin{cases} \mathrm{d}u = \dfrac{3(x^2 - 1)}{(x - 1)^2(x + 2)}\,\mathrm{d}x = \dfrac{3(x + 1)\,\mathrm{d}x}{(x - 1)(x + 2)} \\ v = x - 1. \end{cases}$

$$I = \left.(x - 1)\ln(x^3 - 3x + 2)\right|_2^3 - 3\int_2^3 \frac{x + 1}{x + 2}\,\mathrm{d}x = 2\ln 5 + 2\ln 2 - 3\int_2^3 \left(1 - \frac{1}{x + 2}\right)\mathrm{d}x = 2\ln 5 + 2\ln 2 - \left. 3(x - \ln|x + 2|) \right|_2^3 = 5\ln 5 - 4\ln 2 - 3. \;\blacksquare$$

**Thí dụ 4.** *Tính tích phân $I = \displaystyle\int_{\frac{\pi}{4}}^{\frac{\pi}{2}} \frac{\log_2(3\sin x + \cos x)}{\sin^2 x}\,\mathrm{d}x$.*

**Lời giải.** Sử dụng công thức $\log_a b = \dfrac{\ln b}{\ln a}$ ta được $I = \dfrac{1}{\ln 2}\displaystyle\int_{\frac{\pi}{4}}^{\frac{\pi}{2}} \frac{\ln(3\sin x + \cos x)}{\sin^2 x}\,\mathrm{d}x$.

Đặt $\begin{cases} u = \ln(3\sin x + \cos x) \\ \mathrm{d}v = \dfrac{1}{\sin^2 x}\,\mathrm{d}x \end{cases} \Rightarrow \begin{cases} \mathrm{d}u = \dfrac{3\cos x - \sin x}{3\sin x + \cos x}\,\mathrm{d}x \\ v = -\cot x - 3 = -\dfrac{3\sin x + \cos x}{\sin x}. \end{cases}$

Khi đó

$$I\ln 2 = \left.(-\cot x - 3)\ln(3\sin x + \cos x)\right|_{\frac{\pi}{4}}^{\frac{\pi}{2}} + \int_{\frac{\pi}{4}}^{\frac{\pi}{2}} \frac{3\cos x - \sin x}{\sin x}\,\mathrm{d}x$$

$$\Rightarrow I\ln 2 = 6\ln 2 - 3\ln 3 + 3\int_{\frac{\pi}{4}}^{\frac{\pi}{2}} \frac{\mathrm{d}(\sin x)}{\sin x} - \int_{\frac{\pi}{4}}^{\frac{\pi}{2}} \mathrm{d}x = \frac{15}{2}\ln 2 - 3\ln 3 - \frac{\pi}{4}.$$

Vậy $I = \dfrac{1}{\ln 2}\left(\dfrac{15}{2}\ln 2 - 3\ln 3 - \dfrac{\pi}{4}\right)$. $\blacksquare$

**Thí dụ 5.** *Tính tích phân $I = \displaystyle\int_0^2 x^3\ln\frac{9 - x^2}{9 + x^2}\,\mathrm{d}x$.*

**Lời giải.** Đặt $\begin{cases} u = \ln\dfrac{9 - x^2}{9 + x^2} \\ \mathrm{d}v = x^3\,\mathrm{d}x \end{cases} \Rightarrow \begin{cases} \mathrm{d}u = \dfrac{36x}{x^4 - 81}\,\mathrm{d}x \\ v = \dfrac{x^4 - 81}{4}. \end{cases}$

Vậy $I = \left.\dfrac{x^4 - 81}{4}\ln\dfrac{9 - x^2}{9 + x^2}\right|_0^2 - \displaystyle\int_0^2 9x\,\mathrm{d}x = \dfrac{65}{4}\ln\dfrac{13}{5} - \left.\left(\dfrac{9x^2}{2}\right)\right|_0^2 = \dfrac{65}{4}\ln\dfrac{13}{5} - 18$.

*Bài tập tương tự.* Tính các tích phân sau:
- $I_1 = \displaystyle\int_{\frac{\pi}{4}}^{\frac{\pi}{2}} \frac{\ln(\sin x + \cos x)}{\cos^2 x}\,\mathrm{d}x$;
- $I_2 = \displaystyle\int_0^2 (x^3 + x)\ln(1 + x^2)\,\mathrm{d}x$.

## 2. Đưa biểu thức dưới dấu tích phân về đạo hàm của một hàm số

- $\displaystyle\int \bigl(u'(x)v(x) + u(x)v'(x)\bigr)\,\mathrm{d}x = \int \mathrm{d}(u(x)v(x)) = u(x)v(x) + C$.
- $\displaystyle\int \frac{u'(x)v(x) - u(x)v'(x)}{v(x)^2}\,\mathrm{d}x = \int \mathrm{d}\left(\frac{u(x)}{v(x)}\right) = \frac{u(x)}{v(x)} + C$.

**Thí dụ 6.** *Tính tích phân $I = \displaystyle\int_e^{e^2} \left(2\sqrt{\ln x} + \frac{1}{\sqrt{\ln x}}\right)\mathrm{d}x$.*

**Lời giải.** Ta có $2\sqrt{\ln x} + \dfrac{1}{\sqrt{\ln x}} = 2\sqrt{\ln x}\cdot (x)' + x(2\sqrt{\ln x})' = (2x\sqrt{\ln x})'$.

Do đó $I = \displaystyle\int_e^{e^2} \mathrm{d}(2x\sqrt{\ln x}) = \left. 2x\sqrt{\ln x} \right|_e^{e^2} = 2\sqrt{2}e^2 - 2e$.

**Thí dụ 7.** *Tính tích phân $J = \displaystyle\int_0^{\frac{\pi}{2}} \frac{1 + \sin x}{1 + \cos x}e^x\,\mathrm{d}x$.*

**Lời giải.** Ta có

$$J = \int_0^{\frac{\pi}{2}} \frac{1 + 2\sin\frac{x}{2}\cos\frac{x}{2}}{2\cos^2\frac{x}{2}}e^x\,\mathrm{d}x = \int_0^{\frac{\pi}{2}} \left[\frac{1}{2\cos^2\frac{x}{2}}e^x + e^x\tan\frac{x}{2}\right]\mathrm{d}x = \int_0^{\frac{\pi}{2}} \mathrm{d}\left(e^x\tan\frac{x}{2}\right) = \left. \left(e^x\tan\frac{x}{2}\right) \right|_0^{\frac{\pi}{2}} = e^{\frac{\pi}{2}}.$$

*Nhận xét.* Ngoài cách giải trên ta còn có thể giải theo:
- *Cách 2:* Phân tích $J = \displaystyle\int_0^{\frac{\pi}{2}} \frac{1}{1 + \cos x}e^x\,\mathrm{d}x + \int_0^{\frac{\pi}{2}} \frac{\sin x}{1 + \cos x}e^x\,\mathrm{d}x = K_1 + K_2$. Tính từng phần $K_1 = \displaystyle\int_0^{\frac{\pi}{2}} e^x\,\mathrm{d}\left(\tan\frac{x}{2}\right) = e^{\frac{\pi}{2}} - K_2 \Rightarrow J = e^{\frac{\pi}{2}}$.
- *Cách 3:* Đặt $u = \dfrac{1 + \sin x}{1 + \cos x},\; \mathrm{d}v = e^x\,\mathrm{d}x$, ta có $J = \left.\dfrac{1 + \sin x}{1 + \cos x}e^x\right|_0^{\frac{\pi}{2}} - \displaystyle\int_0^{\frac{\pi}{2}} \left(\frac{e^x}{1 + \cos x}\right)'\mathrm{d}x = 2e^{\frac{\pi}{2}} - \frac{1}{2} - \left.\left(\frac{e^x}{1 + \cos x}\right)\right|_0^{\frac{\pi}{2}} = e^{\frac{\pi}{2}}$.

**Thí dụ 8.** *Tính tích phân $I = \displaystyle\int_0^1 \frac{x^2 e^x}{(x + 2)^2}\,\mathrm{d}x$.*

**Lời giải.** Ta có

$$\begin{aligned}
I &= \int_0^1 \left[e^x - \frac{4x + 4}{(x + 2)^2}e^x\right]\mathrm{d}x = \left. e^x \right|_0^1 - 4\int_0^1 \frac{x + 2 - 1}{(x + 2)^2}e^x\,\mathrm{d}x \\
&= e - 1 - 4\int_0^1 \left[\frac{1}{x + 2}(e^x)' + \left(\frac{1}{x + 2}\right)' e^x\right]\mathrm{d}x = e - 1 - 4\int_0^1 \left(\frac{e^x}{x + 2}\right)'\mathrm{d}x \\
&= e - 1 - \left. 4\frac{e^x}{x + 2} \right|_0^1 = e + 1 - \frac{4e}{3}.
\end{aligned}$$

*Bài tập tương tự.* Tính các tích phân sau:
- $I_3 = \displaystyle\int_0^{\frac{\pi}{4}} \left[4x\tan\frac{x}{2} + x^2\left(1 + \tan^2\frac{x}{2}\right)\right]\mathrm{d}x$;
- $I_4 = \displaystyle\int_0^1 \frac{(x^2 + 1)e^x}{(x + 1)^2}\,\mathrm{d}x$.

## 3. Biến đổi tử số theo mẫu số và đạo hàm của mẫu số

*Lưu ý:* $\mathrm{d}x = \dfrac{1}{a}\,\mathrm{d}(ax + b)$; $\dfrac{\mathrm{d}x}{x} = \mathrm{d}(\ln x)$; $\cos x\,\mathrm{d}x = \mathrm{d}(\sin x + c)$; $\dfrac{\mathrm{d}x}{\cos^2 x} = \mathrm{d}(\tan x)$; ...

**Thí dụ 9.** *Tính tích phân $I = \displaystyle\int_e^{e^2} \frac{\mathrm{d}x}{x\ln x \ln(ex)}$.*

**Lời giải.** Ta có

$$I = \int_e^{e^2} \frac{\mathrm{d}(\ln x)}{\ln x(\ln x + 1)} = \int_e^{e^2} \frac{\mathrm{d}(\ln x)}{\ln x} - \int_e^{e^2} \frac{\mathrm{d}(1 + \ln x)}{1 + \ln x} = \left. \ln(\ln x) \right|_e^{e^2} - \left. \ln(1 + \ln x) \right|_e^{e^2} = 2\ln 2 - \ln 3.$$

**Thí dụ 10.** *Tính tích phân $I = \displaystyle\int_0^{\frac{\pi}{6}} \frac{2\sin^2\left(\frac{\pi}{4} - x\right)}{\cos 2x}\,\mathrm{d}x$.*

**Lời giải.** Ta có

$$I = \int_0^{\frac{\pi}{6}} \frac{1 - \sin 2x}{\cos 2x}\,\mathrm{d}x = \int_0^{\frac{\pi}{6}} \frac{(\cos x - \sin x)^2}{\cos^2 x - \sin^2 x}\,\mathrm{d}x = \int_0^{\frac{\pi}{6}} \frac{\cos x - \sin x}{\cos x + \sin x}\,\mathrm{d}x = \int_0^{\frac{\pi}{6}} \frac{\mathrm{d}(\cos x + \sin x)}{\cos x + \sin x} = \left. \ln|\cos x + \sin x| \right|_0^{\frac{\pi}{6}} = \ln\frac{1 + \sqrt{3}}{2}.$$

**Thí dụ 11.** *Tính tích phân $I = \displaystyle\int_0^{\frac{\pi}{6}} \frac{\tan\left(x - \frac{\pi}{4}\right)}{\cos 2x}\,\mathrm{d}x$.*

**Lời giải.** Ta có

$$I = \int_0^{\frac{\pi}{6}} \frac{\dfrac{\tan x - 1}{1 + \tan x}}{\cos^2 x - \sin^2 x}\,\mathrm{d}x = \int_0^{\frac{\pi}{6}} \frac{\tan x - 1}{(1 + \tan x)(1 - \tan^2 x)} \cdot \frac{\mathrm{d}x}{\cos^2 x} = -\int_0^{\frac{\pi}{6}} \frac{\mathrm{d}(\tan x)}{(1 + \tan x)^2} = \left. \frac{1}{1 + \tan x} \right|_0^{\frac{\pi}{6}} = \frac{1 - \sqrt{3}}{2}.$$

**Thí dụ 12.** *Tính tích phân $I = \displaystyle\int_0^{\frac{\pi}{4}} \frac{x\sin x + (x + 1)\cos x}{x\sin x + \cos x}\,\mathrm{d}x$.*

**Lời giải.** Ta có

$$I = \int_0^{\frac{\pi}{4}} \mathrm{d}x + \int_0^{\frac{\pi}{4}} \frac{x\cos x}{x\sin x + \cos x}\,\mathrm{d}x = \left. x \right|_0^{\frac{\pi}{4}} + \int_0^{\frac{\pi}{4}} \frac{\mathrm{d}(x\sin x + \cos x)}{x\sin x + \cos x} = \frac{\pi}{4} + \left. \ln|x\sin x + \cos x| \right|_0^{\frac{\pi}{4}} = \frac{\pi}{4} + \ln\left[\frac{\sqrt{2}}{2}\left(\frac{\pi}{4} + 1\right)\right].$$

**Thí dụ 13.** *Tính tích phân $I = \displaystyle\int_0^{\frac{\pi}{2}} \frac{(x + 1)(\sin x + \cos x) + \cos x}{(x + 1)\sin x + \cos x}\,\mathrm{d}x$.*

**Lời giải.** Ta có

$$I = \int_0^{\frac{\pi}{2}} \mathrm{d}x + \int_0^{\frac{\pi}{2}} \frac{(x + 1)\cos x\,\mathrm{d}x}{(x + 1)\sin x + \cos x} = \left. x \right|_0^{\frac{\pi}{2}} + \int_0^{\frac{\pi}{2}} \frac{\mathrm{d}\bigl((x + 1)\sin x + \cos x\bigr)}{(x + 1)\sin x + \cos x} = \frac{\pi}{2} + \left. \ln\bigl((x + 1)\sin x + \cos x\bigr) \right|_0^{\frac{\pi}{2}} = \frac{\pi}{2} + \ln\frac{\pi + 2}{2}.$$

**Thí dụ 14.** *Tính tích phân $I = \displaystyle\int_0^1 \frac{x^2 + e^x + 2x^2 e^x}{1 + 2e^x}\,\mathrm{d}x$.*

**Lời giải.** Ta có

$$I = \int_0^1 \frac{x^2(1 + 2e^x) + e^x}{1 + 2e^x}\,\mathrm{d}x = \int_0^1 x^2\,\mathrm{d}x + \int_0^1 \frac{e^x}{1 + 2e^x}\,\mathrm{d}x = \left. \frac{x^3}{3} \right|_0^1 + \frac{1}{2}\int_0^1 \frac{\mathrm{d}(1 + 2e^x)}{1 + 2e^x} = \frac{1}{3} + \left. \frac{1}{2}\ln(1 + 2e^x) \right|_0^1 = \frac{1}{3} + \frac{1}{2}\ln\frac{2e + 1}{3}.$$

**Thí dụ 15.** *Tính tích phân $I = \displaystyle\int_1^e \frac{1 + x^2\ln x}{x + x^2\ln x}\,\mathrm{d}x$.*

**Lời giải.** Ta có

$$I = \int_1^e \frac{(x + x^2\ln x) + (1 - x)}{x + x^2\ln x}\,\mathrm{d}x = \int_1^e \mathrm{d}x + \int_1^e \frac{1 - x}{x + x^2\ln x}\,\mathrm{d}x = \left. x \right|_1^e + \int_1^e \frac{\dfrac{1}{x^2} - \dfrac{1}{x}}{\dfrac{1}{x} + \ln x}\,\mathrm{d}x = e - 1 - \int_1^e \frac{\mathrm{d}\left(\dfrac{1}{x} + \ln x\right)}{\dfrac{1}{x} + \ln x} = e - 1 - \left. \ln\left(\frac{1}{x} + \ln x\right) \right|_1^e = e - \ln(e + 1).$$

**Thí dụ 16.** *Tính tích phân $I = \displaystyle\int_0^1 \frac{2xe^x - 1}{1 + x^2 e^x}\,\mathrm{d}x$.*

**Lời giải.** Ta có

$$I = \int_0^1 \frac{(2x + x^2)e^x - (1 + x^2 e^x)}{1 + x^2 e^x}\,\mathrm{d}x = \int_0^1 \frac{(2x + x^2)e^x}{1 + x^2 e^x}\,\mathrm{d}x - \int_0^1 \mathrm{d}x = \int_0^1 \frac{\mathrm{d}(1 + x^2 e^x)}{1 + x^2 e^x} - 1 = \left. \ln(1 + x^2 e^x) \right|_0^1 - 1 = \ln(e + 1) - 1.$$

*Bài tập tương tự.* Tính các tích phân sau:
- $I = \displaystyle\int_0^{\frac{\pi}{2}} \frac{\sin^2 x - \sin x + x^2}{x + \cos x}\,\mathrm{d}x$;
- $J = \displaystyle\int_{\frac{\pi}{4}}^{\frac{\pi}{2}} \frac{2x\cos x + (x - 2)\sin x}{x\cos x - \sin x}\,\mathrm{d}x$;
- $K = \displaystyle\int_0^1 \frac{(x^2 e^x + 2x + 1)e^x}{xe^x + 1}\,\mathrm{d}x$.
