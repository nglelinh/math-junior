---
layout: thtt_article
title: "Hướng dẫn giải đề tự ôn thi số 2"
slug: "09-huong-dan-giai-de-tu-on-thi-so-2"
section: "Chuẩn bị thi vào đại học"
author: "Nguyễn Thanh Giang"
issue: 322
month: "04"
year: 2004
magazine_pages: "12–13"
pages: "12–13"
lang: vi
permalink: /thtt/322/09-huong-dan-giai-de-tu-on-thi-so-2/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/322/photos/banner-chuan-bi-thi-dh.webp' | relative_url }}" alt="Chuyên mục Chuẩn bị thi vào đại học">
</figure>

*(Đề đã đăng trên THTT số 320, tháng 2 năm 2004)*

### Câu I

1. Tập xác định: $D = \mathbb{R} \setminus \{0\}$.
   $$y = |x + 2| + \frac{1}{x} = \begin{cases} -x - 2 + \dfrac{1}{x} \quad (C_1) & \text{với } x \le -2, \\ x + 2 + \dfrac{1}{x} \quad (C_2) & \text{với } x \ge -2. \end{cases}$$
   Khảo sát từng hàm số ứng với $(C_1), (C_2)$.

   **Bảng biến thiên:**

   | $x$ | $-\infty$ | | $-2$ | | $-1$ | | $0$ | | $1$ | | $+\infty$ |
   |---|---|---|---|---|---|---|---|---|---|---|---|
   | $y'$ | | $-$ | $\Vert$ | $+$ | $0$ | $-$ | $\Vert$ | $-$ | $0$ | $+$ | |
   | $y = f(x)$ | $+\infty$ | $\searrow$ | $-\dfrac{1}{2}$ | $\nearrow$ | $0$ | $\searrow$ | $-\infty \;\Vert\; +\infty$ | $\searrow$ | $4$ | $\nearrow$ | $+\infty$ |

   *(Bạn đọc tự vẽ đồ thị.)*

2. Phương trình $|x + 2| + \dfrac{1}{x} = \log_2(\log_{1/2} m)$ có đúng 3 nghiệm phân biệt $\iff$ đường thẳng $y = \log_2(\log_{1/2} m)$ cùng phương trục hoành cắt đồ thị $(C_1)$ và $(C_2)$ tại 3 điểm phân biệt
   $$\iff \begin{cases} \left[\begin{array}{l} -\dfrac{1}{2} < \log_2(\log_{1/2} m) < 0 \\ \log_2(\log_{1/2} m) > 4 \end{array}\right. \\ m > 0 \end{cases} \iff \left[\begin{array}{l} \dfrac{1}{2} < m < \left(\dfrac{1}{2}\right)^{1/\sqrt{2}} \\ 0 < m < \left(\dfrac{1}{2}\right)^{16} \end{array}\right.$$

### Câu II

1. Ta có:
   $$(1) \iff \frac{1}{2}(\sin 5x - \sin x) - \frac{1}{2}(\sin 5x - \sin 3x) = \frac{1}{2}\sin 3x + \sqrt{1 + \cos x}$$
   $$\iff -\sin x = 2\sqrt{1 + \cos x} \iff \begin{cases} \sin x \le 0 \\ \sin^2 x = 4(1 + \cos x) \end{cases} \iff \begin{cases} \sin x \le 0 \\ \cos x = -1 \end{cases}$$
   $$\iff x = \pi + k2\pi\ (k \in \mathbb{Z}).$$

2. Đặt $u = 2^{\sqrt{3 - x}} \ge 1$. Điều kiện:
   $$\begin{cases} u \ge 1 \\ 8u + 2u - u^2 \ge 0 \end{cases} \iff \begin{cases} u \ge 1 \\ -2 \le u \le 4 \end{cases} \iff 1 \le u \le 4.$$
   Ta có $(2) \iff \sqrt{8 + 2u - u^2} > 5 - 2u$.

   Xét vế phải BĐT âm hoặc không âm đều dẫn đến $1 < u \le 4$.

   Vậy $1 < 2^{\sqrt{3 - x}} \le 4 \iff -1 \le x < 3$.

### Câu III

Ta phải có $0 \le x, y \le 1$. Đặt $\widehat{ABM} = \alpha$, $\widehat{CBN} = \beta \implies \alpha + \beta = 45^\circ \implies \operatorname{tg}(\alpha + \beta) = 1 \implies \operatorname{tg}\alpha + \operatorname{tg}\beta = 1 - \operatorname{tg}\alpha \cdot \operatorname{tg}\beta \implies x + y = 1 - xy$ ($\operatorname{tg}\alpha = x$; $\operatorname{tg}\beta = y$).

Xét $\triangle BMN, \triangle BCN, \triangle BAM$. Ta có:
$$S_{\triangle BMN} = \frac{1}{2}BM \cdot BN \cdot \sin 45^\circ = \frac{1}{2}\cdot \frac{x}{\sin\alpha}\cdot \frac{y}{\sin\beta}\sin(\alpha + \beta) = \frac{1}{2}xy\left(\frac{1}{x} + \frac{1}{y}\right) = \frac{1}{2}(x + y) = \frac{1}{2}(1 - xy).$$

$S_{\triangle BMN}$ lớn nhất (nhỏ nhất) $\iff xy$ nhỏ nhất (lớn nhất). Đặt $xy = m$. Ta có:
$$\begin{cases} x + y = 1 - m \\ xy = m \end{cases} \implies x, y \text{ là nghiệm PT } f(t) = t^2 - (1 - m)t + m = 0.$$
Yêu cầu trên được thỏa mãn $\iff f(t) = 0$ có nghiệm $t_1, t_2$ thỏa mãn $0 \le t_1 \le t_2 \le 1$. Điều kiện này dẫn đến $0 \le m \le 3 - 2\sqrt{2}$.

- $\max S_{\triangle BMN} = \dfrac{1}{2}$ khi $(x, y)$ bằng $(0, 1)$ hoặc $(1, 0)$.
- $\min S_{\triangle BMN} = \sqrt{2} - 1$ khi $\begin{cases} x + y = 2(\sqrt{2} - 1) \\ xy = 3 - 2\sqrt{2} \end{cases} \iff x = y = \sqrt{2} - 1$.

### Câu IV

1. Mặt phẳng $(\beta) \parallel (\alpha)$ có dạng: $2x + 2y - z + D = 0$ ($D \ne 17$).

   Mặt cầu $(I, R)$ có tâm $I(1; -2; 3)$ và bán kính $R = 5$. Khoảng cách từ $I$ đến mặt phẳng $(\beta)$ là $d = \sqrt{25 - 9} = 4$. Lại có:
   $$d = \frac{|2\cdot 1 - 2\cdot 2 - 3 + D|}{\sqrt{2^2 + (-2)^2 + (-1)^2}} \implies D = -7.$$
   PT mặt phẳng $(\beta)$ là $2x + 2y - z - 7 = 0$.

2. Gọi $N$ là trung điểm $BC \implies AN \perp BC$, $AN = a$. Lại có $\triangle BMA = \triangle CMA \implies BM = CM \implies MN \perp BC \implies \widehat{MNA} = \beta$ và $\widehat{CMN} = \widehat{BMN} = \dfrac{\alpha}{2}$. $\triangle MAN$ có $AM^2 = MN^2 - AN^2$.
   - a) Trong $\triangle AMN$ có:
     $$\operatorname{tg}^2\beta = \frac{AM^2}{AN^2} = \frac{a^2\cotg^2(\alpha/2) - a^2}{a^2} = \frac{\cos\alpha}{\sin^2(\alpha/2)}$$
     $$\implies \frac{2}{\operatorname{tg}^2\beta} = \frac{2\sin^2(\alpha/2)}{\cos\alpha} = \frac{1 - \cos\alpha}{\cos\alpha} = \frac{1}{\cos\alpha} - 1.$$
   - b) $AA' = 2AM = 2a\sqrt{\cotg^2(\alpha/2) - 1}$. Mà $S_{\triangle ABC} = \dfrac{1}{2}AN \cdot BC = a^2 \implies$:
     $$V = AA' \cdot S_{\triangle ABC} = 2a^3\sqrt{\cotg^2(\alpha/2) - 1} = 2a^3\frac{\sqrt{\cos\alpha}}{\sin(\alpha/2)}.$$

### Câu V

$$A = \left(\frac{a^{1/3}}{b^{1/6}} + \frac{b^{1/2}}{a^{1/6}}\right)^{21} = \sum_{k=0}^{21} C_{21}^k \left(\frac{a^{1/3}}{b^{1/6}}\right)^k \left(\frac{b^{1/2}}{a^{1/6}}\right)^{21-k} = \sum_{k=0}^{21} C_{21}^k \, a^{\frac{k}{3} - \frac{21-k}{6}} \cdot b^{\frac{21-k}{2} - \frac{k}{6}}.$$
Số mũ của $a$ và $b$ trong khai triển là bằng nhau nên:
$$\frac{k}{3} - \frac{21 - k}{6} = \frac{21 - k}{2} - \frac{k}{6} \iff k = 12.$$
Vậy số hạng cần tìm: $C_{21}^{12} a^{5/2} \cdot b^{5/2}$.
