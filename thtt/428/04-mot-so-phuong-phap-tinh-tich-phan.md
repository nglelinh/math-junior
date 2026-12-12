---
layout: thtt_article
title: "Một số phương pháp tính tích phân"
slug: "04-mot-so-phuong-phap-tinh-tich-phan"
section: "Chuẩn bị thi vào đại học"
author: "Lê Hồ Quý (GV THPT Duy Tân, Kon Tum)"
issue: 428
month: "02"
year: 2013
magazine_pages: "5–7"
pages: "5–7"
lang: vi
permalink: /thtt/428/04-mot-so-phuong-phap-tinh-tich-phan/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/428/photos/header-chuan-bi-thi-dai-hoc.webp' | relative_url }}" alt="Chuẩn bị cho kì thi tốt nghiệp THPT và thi vào Đại học">
</figure>

Trong bài viết này chúng tôi giới thiệu một số phương pháp tính tích phân thường gặp nhằm giúp các bạn học sinh chuẩn bị cho kì thi tốt nghiệp THPT và thi vào các trường Đại học, Cao đẳng.

## I. Sử dụng phép biến đổi vi phân

### 1. Tính tích phân dạng $\int f(u(x))u'(x)\mathrm{d}x = \int f(u(x))\mathrm{d}u(x)$

**Thí dụ 1 (Khối B–2010).** *Tính tích phân $I = \int_1^e \dfrac{\ln x}{x(2 + \ln x)^2}\mathrm{d}x$.*

**Lời giải.**

$$I = \int_1^e \frac{(2 + \ln x) - 2}{x(2 + \ln x)^2}\mathrm{d}x = \int_1^e \frac{\mathrm{d}(2 + \ln x)}{2 + \ln x} - 2\int_1^e \frac{\mathrm{d}(2 + \ln x)}{(2 + \ln x)^2} = \ln|2 + \ln x|\Big|_1^e + \frac{2}{2 + \ln x}\Bigg|_1^e = \ln\frac{3}{2} - \frac{1}{3}. \quad \blacksquare$$

### 2. Tính tích phân dạng $\int (u'v + uv')\mathrm{d}x = \int \mathrm{d}(uv)$ hoặc $\int \dfrac{u'v - uv'}{v^2}\mathrm{d}x = \int \mathrm{d}\left(\dfrac{u}{v}\right)$

**Thí dụ 2.** *Tính tích phân $I = \int_0^1 \dfrac{x^2 e^x}{(x + 2)^2}\mathrm{d}x$.*

**Lời giải.**

$$I = \int_0^1 \left(e^x - \frac{(4x + 4)e^x}{(x + 2)^2}\right)\mathrm{d}x = e^x\Big|_0^1 - 4\int_0^1 \left(\frac{e^x}{x + 2}\right)'\mathrm{d}x = e - 1 - \frac{4e^x}{x + 2}\Bigg|_0^1 = \frac{3 - e}{3}. \quad \blacksquare$$

*Bài luyện tập.* Tính: a) $\int_1^3 \dfrac{\mathrm{d}x}{e^x - 1}$; &emsp; b) $\int_e^{e^2} \left(2\sqrt{\ln x} + \dfrac{1}{\sqrt{\ln x}}\right)\mathrm{d}x$.

## II. Phương pháp đổi biến số

### 1. Tích phân chứa biểu thức dạng $\sqrt[n]{f(x)}$

Đặt $t = \sqrt[n]{f(x)}$.

**Thí dụ 3 (Khối A–2005).** *Tính tích phân $I = \int_0^{\frac{\pi}{2}} \dfrac{\sin 2x + \sin x}{\sqrt{1 + 3\cos x}}\mathrm{d}x$.*

**Lời giải.** Đặt $t = \sqrt{1 + 3\cos x} \Rightarrow t^2 = 1 + 3\cos x \Rightarrow 2t\mathrm{d}t = -3\sin x\mathrm{d}x$, $\cos x = \dfrac{t^2 - 1}{3}$. Đổi cận: $x = 0 \Rightarrow t = 2$; $x = \dfrac{\pi}{2} \Rightarrow t = 1$.

$$I = \frac{2}{9}\int_1^2 (2t^2 + 1)\mathrm{d}t = \frac{2}{9}\left(\frac{2t^3}{3} + t\right)\Bigg|_1^2 = \frac{34}{27}. \quad \blacksquare$$

### 2. Tích phân chứa biểu thức dạng $\sqrt{a^2 - x^2}$ ($a > 0$)

Đặt $x = a\sin t$ hoặc $x = a\cos t$.

**Thí dụ 4.** *Tính tích phân $I = \int_0^{\frac{1}{2}} \dfrac{x^3\mathrm{d}x}{\sqrt{1 - x^2}}$.*

**Lời giải.** Đặt $x = \cos t$, $t \in [0; \pi] \Rightarrow \mathrm{d}x = -\sin t\mathrm{d}t$.

$$I = \int_{\frac{\pi}{3}}^{\frac{\pi}{2}} \cos^3 t\mathrm{d}t = \int_{\frac{\pi}{3}}^{\frac{\pi}{2}} (1 - \sin^2 t)\mathrm{d}(\sin t) = \left(\sin t - \frac{\sin^3 t}{3}\right)\Bigg|_{\frac{\pi}{3}}^{\frac{\pi}{2}} = \frac{2}{3} - \frac{3\sqrt{3}}{8}. \quad \blacksquare$$

### 3. Tích phân chứa biểu thức dạng $(a^2 + x^2)^k$ ($a > 0$)

Đặt $x = a\tan t$ hoặc $x = a\cot t$.

**Thí dụ 5.** *Tính tích phân $I = \int_{-\sqrt{3}}^{\frac{\sqrt{3}}{3}} \dfrac{\mathrm{d}x}{\sqrt{(1 + x^2)^3}}$.*

**Lời giải.** Đặt $x = \tan t$, $t \in \left(-\dfrac{\pi}{2}; \dfrac{\pi}{2}\right) \Rightarrow \mathrm{d}x = \dfrac{\mathrm{d}t}{\cos^2 t}$.

$$I = \int_{-\frac{\pi}{3}}^{\frac{\pi}{6}} \cos t\mathrm{d}t = \sin t\Big|_{-\frac{\pi}{3}}^{\frac{\pi}{6}} = \frac{1 + \sqrt{3}}{2}. \quad \blacksquare$$

### 4. Tích phân dạng $\int_a^b f(x)\mathrm{d}x = \int_a^b f(a + b - x)\mathrm{d}x$

**Thí dụ 6.** *Tính tích phân $I = \int_0^{\frac{\pi}{4}} \ln(1 + \tan x)\mathrm{d}x$.*

**Lời giải.** Đặt $x = \dfrac{\pi}{4} - t \Rightarrow \mathrm{d}x = -\mathrm{d}t$. Khi đó

$$I = \int_0^{\frac{\pi}{4}} \ln\frac{2}{1 + \tan t}\mathrm{d}t = \ln 2 \int_0^{\frac{\pi}{4}} \mathrm{d}t - I \Rightarrow I = \frac{\pi}{8}\ln 2. \quad \blacksquare$$

*Bài luyện tập.* Tính: a) $\int_1^e \dfrac{\sqrt{1 + 3\ln x}\ln x}{x}\mathrm{d}x$; &emsp; b) $\int_0^{\frac{\sqrt{3}}{2}} (3 - x^2)\sqrt{3 - x^2}\mathrm{d}x$; &emsp; c) $\int_1^{\sqrt{3}} \dfrac{\sqrt{1 + x^2}}{x^2}\mathrm{d}x$; &emsp; d) $\int_0^{\frac{\pi}{2}} \dfrac{\sin^4 x\mathrm{d}x}{\sin^4 x + \cos^4 x}$.

## III. Phương pháp tích phân từng phần

### 1. Dạng $\int_a^b p(x)q(x)\mathrm{d}x$ ($p(x)$ đa thức, $q(x)$ lượng giác)

**Thí dụ 7.** *Tính $I = \int_0^{\frac{\pi}{2}} x\cos x\cos 2x\mathrm{d}x$.*

**Lời giải.** Viết $I = \int_0^{\frac{\pi}{2}} \dfrac{x}{2}(\cos 3x + \cos x)\mathrm{d}x$. Đặt $u = \dfrac{x}{2}$, $\mathrm{d}v = (\cos 3x + \cos x)\mathrm{d}x$, ta tính được

$$I = \frac{x}{2}\left(\frac{1}{3}\sin 3x + \sin x\right)\Bigg|_0^{\frac{\pi}{2}} - \frac{1}{2}\int_0^{\frac{\pi}{2}} \left(\frac{1}{3}\sin 3x + \sin x\right)\mathrm{d}x = \frac{\pi}{6} - \frac{5}{9}. \quad \blacksquare$$

### 2. Dạng $\int_a^b p(x)q(e^x)\mathrm{d}x$ ($p(x)$ đa thức)

**Thí dụ 8.** *Tính $I = \int_0^1 (x^2 - 3x)e^x\mathrm{d}x$.*

**Lời giải.** Tích phân từng phần hai lần thu được $I = -2e - (5 - 3e) = e - 5$. $\blacksquare$

### 3. Dạng $\int_a^b p(x)q(e^x)\mathrm{d}x$ ($p(x)$ hàm lượng giác)

**Thí dụ 9.** *Tính $I = \int_0^{\frac{\pi}{2}} e^{2x}\cos 3x\mathrm{d}x$.*

**Lời giải.** Tích phân từng phần hai lần thu được $I = -\dfrac{e^\pi}{3} - \dfrac{2}{3}\left(\dfrac{1}{3} + \dfrac{2}{3}I\right) \Rightarrow I = \dfrac{-3e^\pi - 2}{13}$. $\blacksquare$

### 4. Dạng $\int_a^b p(x)\ln^k q(x)\mathrm{d}x$

**Thí dụ 10.** *Tính $I = \int_0^1 \dfrac{\ln(x + 1)}{(x + 2)^2}\mathrm{d}x$.*

**Lời giải.** Đặt $u = \ln(x + 1)$, $\mathrm{d}v = \dfrac{\mathrm{d}x}{(x + 2)^2} \Rightarrow \mathrm{d}u = \dfrac{\mathrm{d}x}{x + 1}$, chọn $v = \dfrac{-1}{x + 2} + 1 = \dfrac{x + 1}{x + 2}$. Khi đó

$$I = \frac{x + 1}{x + 2}\ln(x + 1)\Bigg|_0^1 - \int_0^1 \frac{\mathrm{d}x}{x + 2} = \frac{2}{3}\ln 2 - \ln|x + 2|\Big|_0^1 = \frac{5}{3}\ln 2 - \ln 3. \quad \blacksquare$$

*Nhận xét.* Chọn hằng số điều chỉnh $C = 1$ giúp rút gọn $\dfrac{x + 1}{x + 2}\cdot\dfrac{1}{x + 1} = \dfrac{1}{x + 2}$ (xem thêm THTT số 424, tháng 10/2012).

*Bài luyện tập.* Tính: a) $\int_0^{\frac{\pi}{4}} x(2\cos^2 x - 1)\mathrm{d}x$; &emsp; b) $\int_0^1 (x - 2)e^{2x}\mathrm{d}x$; &emsp; c) $\int_0^{\frac{\pi}{2}} e^{\sin x}\sin 2x\mathrm{d}x$; &emsp; d) $I = \int_1^3 \dfrac{3 + \ln x}{(x + 1)^2}\mathrm{d}x$.
