---
layout: thtt_article
title: "Hướng dẫn giải đề thi môn Toán trường Đại học Thủy sản Nha Trang năm 1998"
slug: "10-huong-dan-giai-de-thi-toan-dh-thuy-san-nha-trang-1998"
section: "Các kì thi toán"
author: "Mai Thắng (Đại học Thủy sản – Nha Trang)"
issue: 263
month: "05"
year: 1999
magazine_pages: "19–20"
pages: "19–20"
lang: vi
permalink: /thtt/263/10-huong-dan-giai-de-thi-toan-dh-thuy-san-nha-trang-1998/
---

*(Đề thi đăng số 262, tháng 4/1999.)*

## Câu I
*(Bạn đọc tự giải.)*

## Câu II

### 1. Giải phương trình lượng giác
$$\sin^4 x + \cos 2x + 4\cos^6 x = 0. \tag{1}$$

**Cách 1:**
$$(1) \iff (1 - \cos^2 x)^2 + 2\cos^2 x - 1 + 4\cos^6 x = 0 \iff \cos^4 x + 4\cos^6 x = 0 \iff \cos x = 0 \iff x = \frac{\pi}{2} + k\pi \quad (k \in \mathbb{Z}).$$

**Cách 2:** Hạ bậc theo $\cos 2x$:
$$(1) \iff \left(\frac{1 - \cos 2x}{2}\right)^2 + \cos 2x + 4\left(\frac{1 + \cos 2x}{2}\right)^3 = 0 \iff 2\cos^3 2x + 7\cos^2 2x + 8\cos 2x + 3 = 0$$
$$\iff (\cos 2x + 1)^2 (2\cos 2x + 3) = 0 \iff \cos 2x + 1 = 0 \iff \cos x = 0 \iff x = \frac{\pi}{2} + k\pi \quad (k \in \mathbb{Z}).$$

### 2. Giải phương trình lôgarit
$$\sqrt{\log_2 \sqrt[4]{2x} + \log_x \sqrt[4]{2x}} + \sqrt{\log_2 \sqrt[4]{\frac{x}{2}} + \log_x \sqrt[4]{\frac{2}{x}}} = \sqrt{\log_2 x}. \tag{1}$$

Điều kiện: $\begin{cases} 0 < x \ne 1, \\ \log_2 x > 0. \end{cases}$

Khi đó phương trình (1) tương đương với:
$$\begin{aligned} &\sqrt{\log_2 x + \log_x 2 + 2} + \sqrt{\log_2 x + \log_x 2 - 2} = 2\sqrt{\log_2 x} \\ \iff\;& \sqrt{\frac{(\log_2 x + 1)^2}{\log_2 x}} + \sqrt{\frac{(\log_2 x - 1)^2}{\log_2 x}} = 2\sqrt{\log_2 x} \\ \iff\;& \log_2 x + 1 + |\log_2 x - 1| = 2\log_2 x \tag{2} \\ \iff\;& |\log_2 x - 1| = \log_2 x - 1 \iff \log_2 x - 1 \ge 0 \iff \log_2 x \ge 1 \iff x \ge 2. \end{aligned}$$
*Kết luận:* Phương trình có tập nghiệm $x \ge 2$.

*Chú ý:* Có thể giải (2) nhờ tính chất $|a + b| = a + b \iff a \ge 0$ và $b \ge 0$ (khi viết $|\log_2 x + 1| + |\log_2 x - 1| = (\log_2 x + 1) + (\log_2 x - 1)$, suy ra $\log_2 x + 1 \ge 0$ và $\log_2 x - 1 \ge 0 \iff \log_2 x \ge 1$).

## Câu III

Phương trình $\sqrt{2 - x} + \sqrt{2 + x} - \sqrt{(2 - x)(2 + x)} = m$ (1), điều kiện $-2 \le x \le 2$ (2).

**Cách 1:** Đặt $t = \sqrt{2 - x} + \sqrt{2 + x}$, khi đó $\sqrt{(2 - x)(2 + x)} = \dfrac{t^2 - 4}{2}$ và $2 \le t \le 2\sqrt{2}$.
Bài toán chuyển về tìm $m$ để phương trình $f(t) = -t^2 + 2t + 4 = 2m$ có nghiệm $t \in [2, 2\sqrt{2}]$.

Ta có $f'(t) = -2t + 2 = 0 \iff t = 1$. Trên đoạn $[2, 2\sqrt{2}]$, $f'(t) < 0$ nên $f(t)$ nghịch biến từ $f(2) = 4$ xuống $f(2\sqrt{2}) = 4(\sqrt{2} - 1)$.

Do đó phương trình (1) có nghiệm khi và chỉ khi:
$$4(\sqrt{2} - 1) \le 2m \le 4 \iff 2(\sqrt{2} - 1) \le m \le 2.$$

**Cách 2:** Do $-1 \le \dfrac{x}{2} \le 1$, đặt $x = 2\cos\varphi$ với $\varphi \in [0, \pi]$. Phương trình (1) trở thành:
$$\sqrt{2(1 - \cos\varphi)} + \sqrt{2(1 + \cos\varphi)} - 2\sqrt{1 - \cos^2\varphi} = m \iff 2\left(\sin\frac{\varphi}{2} + \cos\frac{\varphi}{2}\right) - 2\sin\varphi = m.$$
Chú ý $\sin\varphi = \cos\left(\dfrac{\pi}{2} - \varphi\right) = \cos 2\left(\dfrac{\varphi}{2} - \dfrac{\pi}{4}\right)$, nên:
$$2\sqrt{2}\cos\left(\frac{\varphi}{2} - \frac{\pi}{4}\right) - 2\left[2\cos^2\left(\frac{\varphi}{2} - \frac{\pi}{4}\right) - 1\right] = m \iff -4\cos^2\left(\frac{\varphi}{2} - \frac{\pi}{4}\right) + 2\sqrt{2}\cos\left(\frac{\varphi}{2} - \frac{\pi}{4}\right) + 2 = m.$$
Đặt $t = \cos\left(\dfrac{\varphi}{2} - \dfrac{\pi}{4}\right) \in \left[\dfrac{\sqrt{2}}{2},\; 1\right]$, bài toán quy về tìm $m$ để $f(t) = -4t^2 + 2\sqrt{2}t + 2 = m$ có nghiệm trên $\left[\dfrac{\sqrt{2}}{2},\; 1\right]$, lập bảng biến thiên thu được cùng kết quả $2(\sqrt{2} - 1) \le m \le 2$.

## Câu IV
*(Bạn đọc tự giải.)*

## Câu Va

1. Tính tích phân:
   $$\int_0^1 x(1 + x^2)^n\,dx = \frac{1}{2}\int_0^1 (1 + x^2)^n\,d(1 + x^2) = \left.\frac{(1 + x^2)^{n+1}}{2(n + 1)}\right|_0^1 = \frac{2^{n+1} - 1}{2(n + 1)}.$$
   *(Hoặc đổi biến $t = 1 + x^2 \implies dt = 2x\,dx$, cận $t$ từ $1$ đến $2$, ta có $\dfrac{1}{2}\int_1^2 t^n\,dt = \dfrac{2^{n+1} - 1}{2(n + 1)}$.)*

2. Khai triển nhị thức Niutơn:
   $$\begin{aligned} \int_0^1 x(1 + x^2)^n\,dx &= \int_0^1 x\left(C_n^0 + C_n^1 x^2 + C_n^2 x^4 + \dots + C_n^n x^{2n}\right)dx \\ &= \left.\left(\frac{1}{2}C_n^0 x^2 + \frac{1}{4}C_n^1 x^4 + \frac{1}{6}C_n^2 x^6 + \dots + \frac{1}{2n + 2}C_n^n x^{2n+2}\right)\right|_0^1 \\ &= \frac{1}{2} + \frac{1}{4}C_n^1 + \frac{1}{6}C_n^2 + \dots + \frac{1}{2n + 2}C_n^n. \end{aligned}$$
   Đối chiếu với kết quả phần 1 và nhân hai vế với $2$, ta được:
   $$1 + \frac{1}{2}C_n^1 + \frac{1}{3}C_n^2 + \frac{1}{4}C_n^3 + \dots + \frac{1}{n + 1}C_n^n = \frac{2^{n+1} - 1}{n + 1} \quad \text{(đpcm)}.$$
   *(Cách khác: lấy tích phân từ $0$ đến $1$ hai vế khai triển $(1 + x)^n = \sum_{k=0}^n C_n^k x^k$.)*

## Câu Vb

1. Tính tích phân:
   $$\int_0^1 x^2(1 + x^3)^n\,dx = \frac{1}{3}\int_0^1 (1 + x^3)^n\,d(1 + x^3) = \left.\frac{(1 + x^3)^{n+1}}{3(n + 1)}\right|_0^1 = \frac{2^{n+1} - 1}{3(n + 1)}.$$
   *(Hoặc đổi biến $t = 1 + x^3 \implies dt = 3x^2\,dx$, cận $t$ từ $1$ đến $2$.)*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/263/figures/fig-10-cau5b.svg' | relative_url }}" alt="Hình vẽ Câu Vb phần 2">
  <figcaption>Hình vẽ minh họa Câu Vb.2 (các đường thẳng $d_1, d_2$, phân giác $t_1, t_2$ và $\Delta_1, \Delta_2$)</figcaption>
</figure>

2. **Nhận xét:** Đường thẳng qua $M(1, 0)$ tạo với $d_1, d_2$ một tam giác cân phải vuông góc với một trong hai đường phân giác của góc tạo bởi $d_1, d_2$ (tức song song với đường phân giác còn lại).

   Phương trình hai đường phân giác của góc tạo bởi $d_1: 2x - y + 1 = 0$ và $d_2: x + 2y - 2 = 0$:
   $$\frac{2x - y + 1}{\sqrt{4 + 1}} = \pm \frac{x + 2y - 2}{\sqrt{1 + 4}} \iff \left[\begin{aligned} x - 3y + 3 &= 0 \quad (t_1), \\ 3x + y - 1 &= 0 \quad (t_2). \end{aligned}\right.$$

   - Đường thẳng qua $M(1, 0)$ có hệ số góc $K = K_{t_1} = \dfrac{1}{3}$ là:
     $$y = \frac{1}{3}(x - 1) \iff x - 3y - 1 = 0 \quad (\Delta_1).$$
   - Đường thẳng qua $M(1, 0)$ có hệ số góc $K = K_{t_2} = -3$ là:
     $$y = -3(x - 1) \iff 3x + y - 3 = 0 \quad (\Delta_2).$$

   *Kết luận:* Có hai đường thẳng thỏa yêu cầu là $(\Delta_1)$ và $(\Delta_2)$.

   *Cách khác:* Vì $d_1 \perp d_2$ (do $K_{d_1}\cdot K_{d_2} = -1$) nên đường thẳng cần tìm tạo với $d_1$ (và $d_2$) góc $45^\circ$. Hệ số góc $K$ thỏa mãn:
   $$\tan 45^\circ = \left|\frac{K - K_{d_1}}{1 + K \cdot K_{d_1}}\right| = \left|\frac{K - 2}{1 + 2K}\right| = 1 \iff \left[\begin{aligned} K &= \frac{1}{3}, \\ K &= -3, \end{aligned}\right.$$
   cho lại đúng hai đường thẳng $(\Delta_1)$ và $(\Delta_2)$.
