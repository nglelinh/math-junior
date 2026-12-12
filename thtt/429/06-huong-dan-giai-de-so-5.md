---
layout: thtt_article
title: "Hướng dẫn giải Đề số 5"
slug: "06-huong-dan-giai-de-so-5"
section: "Thử sức trước kì thi"
author: "Nguyễn Lái (GV THPT chuyên Lương Văn Chánh, Phú Yên)"
issue: 429
month: "03"
year: 2013
magazine_pages: "9–10"
pages: "9–10"
lang: vi
permalink: /thtt/429/06-huong-dan-giai-de-so-5/
---

**Câu I.** 1) Bạn đọc tự giải.

2) Để tiếp tuyến tại $M(x_0; y_0) \in (C_m)$ song song với đường thẳng $y = -3x + 1$ thì

$$y'(x_0) = -3 \Leftrightarrow \frac{-2 - m}{(x_0 - 1)^2} = -3 \Leftrightarrow 3x_0^2 - 6x_0 + 1 - m = 0, \quad m \ne -2.$$

Kết hợp với giả thiết $d(M, d) = \sqrt{10}$, tìm được $m = 1$ hoặc $m = \dfrac{43}{3}$.

**Câu II.** a) ĐK $\cos x \ne 0$, $\cos 4x \ne 0$.

PT đã cho tương đương với

$$\begin{aligned}
8\sqrt{2}\sin x\cos 2x &= (\tan x + \tan 4x) + (\tan x\tan 4x - 1) \\
\Leftrightarrow 8\sqrt{2}\sin x\cos 2x &= \frac{\sin 5x}{\cos x\cos 4x} - \frac{\cos 5x}{\cos x\cos 4x} \\
\Leftrightarrow \sin 8x &= \sin\left(5x - \frac{\pi}{4}\right) \\
\Leftrightarrow x &= -\frac{\pi}{12} + k\frac{2\pi}{3};\quad x = -\frac{5\pi}{52} + k\frac{2\pi}{13}\ (k \in \mathbb{Z}).
\end{aligned}$$

b) Cộng hai vế của hai PT trong hệ, ta có

$$\begin{aligned}
x^2 + (y + 1) + 3(x + \sqrt{y + 1}) + 2x\sqrt{y + 1} - 10 &= 0 \\
\Leftrightarrow (x + \sqrt{y + 1})^2 + 3(x + \sqrt{y + 1}) - 10 &= 0 \\
\Leftrightarrow \left[\begin{array}{l} x + \sqrt{y + 1} = 5 \\ x + \sqrt{y + 1} = 2. \end{array}\right.
\end{aligned}$$

Hệ đã cho có nghiệm $(x; y)$ là $(0; 3)$, $(1; 0)$.

**Câu III.** Ta có

$$I = \int_1^e \frac{\ln(\sqrt{1 + \ln^2 x} + \ln x)}{x}\,dx.$$

Đặt $t = \ln x \Rightarrow dt = \dfrac{dx}{x}$; khi $x = 1 \Rightarrow t = 0$; $x = e \Rightarrow t = 1$. Do đó

$$I = \int_0^1 \ln(t + \sqrt{1 + t^2})\,dt = \left. t\ln(t + \sqrt{1 + t^2}) \right|_0^1 - \int_0^1 \frac{t}{\sqrt{1 + t^2}}\,dt = \ln(1 + \sqrt{2}) - \frac{1}{2}\int_0^1 \frac{d(1 + t^2)}{\sqrt{1 + t^2}} = \ln(1 + \sqrt{2}) + 1 - \sqrt{2}.$$

**Câu IV.** *(Bản in ghi nhầm là Câu VI).* Kẻ $SH \perp (ABCD)$, vì $SA = SB = SD$ nên $HA = HB = HD$, suy ra $H$ là tâm đường tròn ngoại tiếp tam giác $ABD$, mà tam giác $ABD$ đều nên $HD \perp AB$, từ $AB \parallel CD \Rightarrow HD \perp DC$ (1). Theo định lí ba đường vuông góc có $SD \perp DC$ (2). Từ (1) và (2) ta thấy góc nhọn $\widehat{SDH} = 30^\circ$ chính là góc của hai mặt phẳng $(SDC)$ và $(ABCD)$.

Từ $SD = a$, $\widehat{SDH} = 30^\circ \Rightarrow SH = \dfrac{1}{2}a$; $HD = \dfrac{\sqrt{3}}{2}a$, suy ra $AB = \dfrac{3}{2}a$.

Vậy $V_{S.ABCD} = \dfrac{1}{3}S_{ABCD} \cdot SH = \dfrac{3\sqrt{3}a^3}{16}$.

**Câu V.** Áp dụng BĐT Cauchy, ta có

$$\frac{1}{2 + 4a} + \frac{2 + 4a}{16} \ge \frac{1}{2}; \qquad \frac{1}{3 + 9b} + \frac{3 + 9b}{36} \ge \frac{1}{3}; \qquad \frac{1}{6 + 36c} + \frac{6 + 36c}{144} \ge \frac{1}{6}.$$

Suy ra

$$P + \frac{2 + 4a}{16} + \frac{3 + 9b}{36} + \frac{6 + 36c}{144} \ge 1 \Rightarrow P \ge \frac{1}{2}.$$

**Câu VI.a.** 1) PT đường tròn $\left(\dfrac{x - 1}{\sqrt{2}}\right)^2 + \left(\dfrac{y + 2}{\sqrt{2}}\right)^2 = 1$.

Đặt $\sin\alpha = \dfrac{x - 1}{\sqrt{2}}$, $\cos\alpha = \dfrac{y + 2}{\sqrt{2}}$ thì $x = \sqrt{2}\sin\alpha + 1$, $y = \sqrt{2}\cos\alpha - 2$, $\alpha \in [0; 2\pi]$.

Từ đó $M(\sqrt{2}\sin\alpha + 1; \sqrt{2}\cos\alpha - 2) \in (C)$. PT đường thẳng $AB: x + y - 8 = 0$. Ta có

$$d(M, AB) = \frac{\left|2\cos\left(\alpha - \dfrac{\pi}{4}\right) - 9\right|}{\sqrt{2}}.$$

Để $S_{MAB}$ lớn nhất thì $d(M, AB)$ lớn nhất, nên $\cos\left(\alpha - \dfrac{\pi}{4}\right) = -1 \Rightarrow \alpha = \dfrac{5\pi}{4}$, suy ra $x = 0$; $y = -3$. Vậy điểm $M(0; -3) \in (C)$ thì diện tích tam giác $MAB$ có giá trị lớn nhất.

2) Ta có $\overrightarrow{AB} = (-1; -2; -2)$; $\overrightarrow{AC} = (2; 4; -4)$ nên $AB = 3$; $AC = 6$. Gọi $D$ là trung điểm $AC$, thì $D(2; 3; -1) \in AC \Rightarrow AB = AD$. Gọi $H$ là trung điểm $BD$, thì $H(1; 1; -1)$. PT đường phân giác $AH$ cần tìm là

$$\begin{cases} x = 1 \\ y = 1 \\ z = 1 - 2t \end{cases} \quad (t \in \mathbb{R}).$$

**Câu VII.a.** Xét số phức $z = x + yi$. Từ giả thiết có $(x - 1)^2 + (y + 2)^2 = 5$. Suy ra tập hợp điểm $M(x; y)$ biểu diễn số phức $z$ là đường tròn tâm $I(1; -2)$, bán kính $R = \sqrt{5}$. Ta được $M(\sqrt{5}\sin\alpha + 1; \sqrt{5}\cos\alpha - 2)$ với $\alpha \in [0; 2\pi]$.

Mặt khác $w = z + 1 + i = (x + 1) + (y + 1)i \Rightarrow |w|^2 = (x + 1)^2 + (y + 1)^2 = (\sqrt{5}\sin\alpha + 2)^2 + (\sqrt{5}\cos\alpha - 1)^2 = 10 + 2\sqrt{5}(2\sin\alpha - \cos\alpha)$.

Đặt $t = 2\sin\alpha - \cos\alpha$, để tồn tại $\alpha$ thì $-\sqrt{5} \le t \le \sqrt{5} \Rightarrow 2\sin\alpha - \cos\alpha \le \sqrt{5}$. Do đó $|w|_{\max}^2 = 20 \Leftrightarrow \sin\alpha = \dfrac{2}{\sqrt{5}}$, $\cos\alpha = -\dfrac{1}{\sqrt{5}} \Rightarrow x = 3$; $y = -3$. Vậy số phức đó là $w = 4 - 2i$.

**Câu VI.b.** 1) Đặt $\sin\alpha = \dfrac{x}{2\sqrt{2}} \Rightarrow x = 2\sqrt{2}\sin\alpha$, $\cos\alpha = \dfrac{y}{\sqrt{2}} \Rightarrow y = \sqrt{2}\cos\alpha$, trong đó $\alpha \in [0; 2\pi]$.

Do đó $M(2\sqrt{2}\sin\alpha; \sqrt{2}\cos\alpha) \in (E)$. PT đường thẳng $AB: x + 2y - 11 = 0$. Ta có

$$d(M, AB) = \frac{\left|4\cos\left(\alpha - \dfrac{\pi}{4}\right) - 11\right|}{\sqrt{5}}.$$

Để $S_{MAB}$ nhỏ nhất thì $d(M, AB)$ nhỏ nhất, nên $\cos\left(\alpha - \dfrac{\pi}{4}\right) = 1 \Rightarrow \alpha = \dfrac{\pi}{4} \Rightarrow x = 2$; $y = 1$. Vậy $M(2; 1)$.

2) Ta thấy $(d_1), (d_2)$ cắt nhau tại $I(1; 1; 1)$. Chọn trên $(d_1)$ điểm $M(2; 3; 3)$ thì $IM = 3$.

PT tham số của $(d_2)$:

$$\begin{cases} x = t \\ y = -1 + 2t \\ z = 3 - 2t \end{cases} \quad (t \in \mathbb{R})$$

nên $N(t; -1 + 2t; 3 - 2t) \in (d_2)$. Ta thấy

$$IN = IM = 3 \Leftrightarrow IN^2 = 9 \Leftrightarrow \left[\begin{array}{l} t = 0 \\ t = 2. \end{array}\right.$$

Suy ra $N_1(0; -1; 3)$, $N_2(2; 3; -1)$. Ta có $\overrightarrow{IM} = (1; 2; 2)$, $\overrightarrow{IN_1} = (-1; -2; 2)$, $\overrightarrow{IN_2} = (1; 2; -2)$.

Mà $\overrightarrow{IM} \cdot \overrightarrow{IN_2} = 1 > 0 \Rightarrow \widehat{MIN_2} < 90^\circ$; nên góc nhọn của $(d_1), (d_2)$ chính là góc $\widehat{MIN_2}$. Gọi $K(2; 3; 1)$ là trung điểm của $MN_2$ thì đường thẳng qua hai điểm $I, K$ là đường phân giác của góc tạo bởi $(d_1), (d_2)$ và PT $IK$:

$$\begin{cases} x = 1 + t \\ y = 1 + 2t \\ z = 1. \end{cases}$$

**Câu VII.b.** Vì $x > 0, y > 0$, từ PT thứ nhất của hệ suy ra

$$\log_{2013}\frac{1 + x}{1 + y} = x - y \Leftrightarrow y - \log_{2013}(1 + y) = x - \log_{2013}(1 + x). \tag{1}$$

Đặt $f(t) = t - \log_{2013}(1 + t)$, $t \in (0; +\infty)$, suy ra hàm số $f(t)$ đồng biến trong $(0; +\infty)$. Do đó PT (1) có dạng $f(x) = f(y) \Leftrightarrow x = y$.

Từ PT thứ hai của hệ suy ra

$$4^y \cdot \log_2 x = -2 \Leftrightarrow \log_{\frac{1}{4}} x = \left(\frac{1}{4}\right)^y. \tag{2}$$

Thế $x = y$ vào PT (2) được $\log_{\frac{1}{4}} x = \left(\dfrac{1}{4}\right)^x$. Bằng cách vẽ hai đồ thị $z = \log_{\frac{1}{4}} x$ và $z = \left(\dfrac{1}{4}\right)^x$ trên cùng một hệ trục tọa độ $Oxz$ ta thấy PT có nghiệm duy nhất $x = \dfrac{1}{2}$. Thử lại thì hệ PT có nghiệm $(x; y)$ là $\left(\dfrac{1}{2}; \dfrac{1}{2}\right)$.
