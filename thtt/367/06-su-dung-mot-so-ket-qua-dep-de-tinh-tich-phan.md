---
layout: thtt_article
title: "Sử dụng một số kết quả \"đẹp\" để tính tích phân"
slug: "06-su-dung-mot-so-ket-qua-dep-de-tinh-tich-phan"
section: "Diễn đàn dạy học toán"
author: "Trịnh Tuân (GV trường ĐH Thủy Lợi Hà Nội)"
issue: 367
month: "01"
year: 2008
magazine_pages: "12–13, 30"
pages: "12–13, 30"
lang: vi
permalink: /thtt/367/06-su-dung-mot-so-ket-qua-dep-de-tinh-tich-phan/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/367/photos/banner-diendan.webp' | relative_url }}" alt="Chuyên mục Diễn đàn dạy học toán">
</figure>

Trong nhiều bài toán tính tích phân xác định, việc tìm trực tiếp nguyên hàm của hàm dưới dấu tích phân rất phức tạp hoặc không khả thi. Khi đó, khai thác tính chất đặc biệt của hàm số và cận tích phân để vận dụng các kết quả đối xứng, tuần hoàn giúp lời giải trở nên ngắn gọn và đẹp mắt.

### Kết quả 1

*Nếu $f(x)$ liên tục trên $[-a; a]$ với $a > 0$, thì:*

$$\int_{-a}^{a} f(x)\,\mathrm{d}x = \int_{0}^{a} \left(f(x) + f(-x)\right)\mathrm{d}x.$$

**Thí dụ 1** *(ĐHSP HN 2, 1998).* Cho $f(x)$ liên tục trên $\mathbb{R}$ thỏa mãn $f(x) + f(-x) = \sqrt{2 - 2\cos 2x}$. Tính $I_1 = \displaystyle\int_{-\frac{3\pi}{2}}^{\frac{3\pi}{2}} f(x)\,\mathrm{d}x$.

*Lời giải.* Áp dụng Kết quả 1:

$$I_1 = \int_{0}^{\frac{3\pi}{2}} \sqrt{2 - 2\cos 2x}\,\mathrm{d}x = 2\int_{0}^{\frac{3\pi}{2}} |\sin x|\,\mathrm{d}x = 2\left(\int_{0}^{\pi} \sin x\,\mathrm{d}x - \int_{\pi}^{\frac{3\pi}{2}} \sin x\,\mathrm{d}x\right) = 6. \quad \square$$

### Kết quả 2

*Nếu $f(x)$ liên tục trên $[-a; a]$ với $a > 0$, thì:*

$$\int_{-a}^{a} f(x)\,\mathrm{d}x = \begin{cases} 2\displaystyle\int_{0}^{a} f(x)\,\mathrm{d}x & \text{nếu } f(x) \text{ chẵn trên } [-a; a], \\ 0 & \text{nếu } f(x) \text{ lẻ trên } [-a; a]. \end{cases}$$

**Thí dụ 2** *(HVKT Mật mã, 1999).* Tính $I_2 = \displaystyle\int_{-\frac{\pi}{2}}^{\frac{\pi}{2}} \cos x \ln\!\left(x + \sqrt{x^2 + 1}\right)\mathrm{d}x$.

*Lời giải.* Vì $\cos x$ là hàm chẵn và $\ln\!\left(x + \sqrt{x^2 + 1}\right)$ là hàm lẻ nên tích của chúng là hàm lẻ trên $\left[-\dfrac{\pi}{2}; \dfrac{\pi}{2}\right]$. Theo Kết quả 2, $I_2 = 0$. $\square$

### Kết quả 3

*Nếu $f(x)$ là hàm số chẵn và liên tục trên $[-\alpha; \alpha]$ với $\alpha > 0$, thì với mọi $a > 0$, $a \ne 1$:*

$$\int_{-\alpha}^{\alpha} \frac{f(x)}{a^x + 1}\,\mathrm{d}x = \int_{0}^{\alpha} f(x)\,\mathrm{d}x.$$

*(Chứng minh: tách thành tổng tích phân trên $[-\alpha; 0]$ và $[0; \alpha]$, rồi đổi biến $x = -t$ cho tích phân trên $[-\alpha; 0]$.)*

**Thí dụ 3** *(ĐH Bách khoa, 1999).* Tính $I_3 = \displaystyle\int_{-\frac{\pi}{2}}^{\frac{\pi}{2}} \frac{\sin x \sin 2x \cos 5x}{e^x + 1}\,\mathrm{d}x$.

*Lời giải.* Hàm $f(x) = \sin x \sin 2x \cos 5x$ chẵn và liên tục trên $\left[-\dfrac{\pi}{2}; \dfrac{\pi}{2}\right]$. Theo Kết quả 3:

$$I_3 = \int_{0}^{\frac{\pi}{2}} \sin x \sin 2x \cos 5x\,\mathrm{d}x = 0. \quad \square$$

**Thí dụ 4** *(ĐH Dược, 1996).* Tính $I_4 = \displaystyle\int_{-\frac{\pi}{2}}^{\frac{\pi}{2}} \frac{x^2}{1 + 2^x} |\sin x|\,\mathrm{d}x$.

*Lời giải.* Vì $f(x) = x^2|\sin x|$ là hàm chẵn, áp dụng Kết quả 3 thu được $I_4 = \displaystyle\int_{0}^{\frac{\pi}{2}} x^2\sin x\,\mathrm{d}x$. Tích phân từng phần hai lần cho $I_4 = \dfrac{\pi^2}{4} - 2$ *(bản in gốc ghi $\dfrac{\pi + 4}{2}$ — có thể do nhầm lẫn khi lấy cận; kiểm tra lại: $\int_0^{\pi/2} x^2\sin x\,\mathrm{d}x = \left[-x^2\cos x + 2x\sin x + 2\cos x\right]_0^{\pi/2} = \pi - 2$)*. $\square$

### Kết quả 4

*Nếu $f(x)$ liên tục trên $[0; a]$ ($a > 0$) thì $\displaystyle\int_{0}^{a} f(x)\,\mathrm{d}x = \int_{0}^{a} f(a - x)\,\mathrm{d}x$.* *(Đổi biến $t = a - x$.)*

**Thí dụ 5** *(ĐH Thủy lợi, 2001).* Tính $I_5 = \displaystyle\int_{0}^{\frac{\pi}{4}} \ln(1 + \tan x)\,\mathrm{d}x$.

*Lời giải.* Áp dụng Kết quả 4:

$$I_5 = \int_{0}^{\frac{\pi}{4}} \ln\!\left(1 + \tan\!\left(\frac{\pi}{4} - x\right)\right)\mathrm{d}x = \int_{0}^{\frac{\pi}{4}} \ln\!\left(\frac{2}{1 + \tan x}\right)\mathrm{d}x = \int_{0}^{\frac{\pi}{4}} \ln 2\,\mathrm{d}x - I_5 = \frac{\pi}{4}\ln 2 - I_5.$$

Suy ra $I_5 = \dfrac{\pi}{8}\ln 2$. $\square$

### Kết quả 5

*Nếu $f(x)$ liên tục trên $[a; b]$ thỏa mãn $f(x) = f(a + b - x)$, thì:*

$$\int_{a}^{b} x f(x)\,\mathrm{d}x = \frac{a + b}{2}\int_{a}^{b} f(x)\,\mathrm{d}x.$$

Đổi biến $t = a + b - x$ để chứng minh. Khi chọn $a = 0$, $b = \pi$ và hàm $f(\sin x)$, ta thu được các hệ quả hữu ích:

$$\int_{0}^{\pi} x f(\sin x)\,\mathrm{d}x = \frac{\pi}{2}\int_{0}^{\pi} f(\sin x)\,\mathrm{d}x, \tag{1}$$

$$\int_{0}^{\pi} f(\sin x)\,\mathrm{d}x = 2\int_{0}^{\frac{\pi}{2}} f(\sin x)\,\mathrm{d}x, \tag{2}$$

$$\int_{0}^{\frac{\pi}{2}} f(\sin x)\,\mathrm{d}x = \int_{0}^{\frac{\pi}{2}} f(\cos x)\,\mathrm{d}x. \tag{3}$$

**Thí dụ 6** *(HV Ngân Hàng, 1998).* Tính $I_6 = \displaystyle\int_{0}^{\pi} x \sin x \cos^2 x\,\mathrm{d}x$.

*Lời giải.* Vì $\sin x \cos^2 x = \sin x(1 - \sin^2 x) = f(\sin x)$, theo (1):

$$I_6 = \frac{\pi}{2}\int_{0}^{\pi} \sin x \cos^2 x\,\mathrm{d}x = \left.-\frac{\pi}{6}\cos^3 x\right|_{0}^{\pi} = \frac{\pi}{3}. \quad \square$$

**Thí dụ 7.** Tính $I_7 = \displaystyle\int_{0}^{\frac{\pi}{2}} \left(\frac{1}{\cos^2(\cos x)} - \tan^2(\sin x)\right)\mathrm{d}x$.

*Lời giải.* Ta viết lại $I_7 = \displaystyle\int_{0}^{\frac{\pi}{2}} \left(1 + \tan^2(\cos x) - \tan^2(\sin x)\right)\mathrm{d}x$. Theo (3), $\displaystyle\int_{0}^{\frac{\pi}{2}} \tan^2(\cos x)\,\mathrm{d}x = \int_{0}^{\frac{\pi}{2}} \tan^2(\sin x)\,\mathrm{d}x$, nên $I_7 = \displaystyle\int_{0}^{\frac{\pi}{2}} \mathrm{d}x = \frac{\pi}{2}$. $\square$

### Kết quả 6

*Nếu $f(x)$ liên tục và tuần hoàn với chu kì $T$, thì với mọi $a \in \mathbb{R}$:*

$$\int_{a}^{a+T} f(x)\,\mathrm{d}x = \int_{0}^{T} f(x)\,\mathrm{d}x = \int_{-\frac{T}{2}}^{\frac{T}{2}} f(x)\,\mathrm{d}x.$$

*(Chứng minh: tách $J_1 = \int_a^0 + \int_0^T + \int_T^{a+T}$ và đổi biến $x = t + T$ cho tích phân cuối để được $J_1 = J_2$; chọn $a = -\dfrac{T}{2}$ suy ra $J_1 = J_3$.)*

**Thí dụ 8** *(Olympic SV Toàn quốc, 2007).* Tính $I_8 = \displaystyle\int_{0}^{2\pi} \ln\!\left(\sin x + \sqrt{1 + \sin^2 x}\right)\mathrm{d}x$.

*Lời giải.* Hàm $f(x) = \ln\!\left(\sin x + \sqrt{1 + \sin^2 x}\right)$ liên tục, tuần hoàn chu kì $T = 2\pi$ và là hàm lẻ. Nhờ Kết quả 6 và Kết quả 2:

$$I_8 = \int_{-\pi}^{\pi} f(x)\,\mathrm{d}x = 0. \quad \square$$

**Thí dụ 9.** Tính $I_9 = \displaystyle\int_{0}^{2008\pi} \sin^{2007} x\,\mathrm{d}x$.

*Lời giải.* Hàm $f(x) = \sin^{2007} x$ tuần hoàn chu kì $2\pi$ và lẻ. Tách thành 1004 tích phân trên các đoạn độ dài $2\pi$ và dùng Kết quả 6 cùng Kết quả 2:

$$I_9 = 1004\int_{0}^{2\pi} \sin^{2007} x\,\mathrm{d}x = 1004\int_{-\pi}^{\pi} \sin^{2007} x\,\mathrm{d}x = 0. \quad \square$$

### Bài tập tự luyện

Tính các tích phân sau:

$$I_{10} = \int_{-1}^{1} \frac{x^4 + \sin x}{x^2 + 1}\,\mathrm{d}x, \qquad I_{11} = \int_{-\frac{\pi}{2}}^{\frac{\pi}{2}} \frac{x + \cos x}{4 - \sin^2 x}\,\mathrm{d}x, \qquad I_{12} = \int_{-1}^{1} \frac{x^{2008}}{2007^x + 1}\,\mathrm{d}x,$$

$$I_{13} = \int_{-\frac{\pi}{4}}^{\frac{\pi}{4}} \frac{\sin^6 x + \cos^6 x}{6^x + 1}\,\mathrm{d}x, \qquad I_{14} = \int_{0}^{\frac{\pi}{4}} \log_{2008}(1 + \tan x)\,\mathrm{d}x, \qquad I_{15} = \int_{0}^{\pi} \frac{x\sin x}{2 + \cos^2 x}\,\mathrm{d}x.$$
