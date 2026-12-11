---
layout: thtt_article
title: "Ứng dụng tích phân tính giới hạn"
slug: "05-ung-dung-tich-phan-tinh-gioi-han"
section: "Dành cho các bạn chuẩn bị thi vào đại học"
author: "Nguyễn Thanh Giang (Hải Hưng)"
issue: 233
month: "11"
year: 1996
magazine_pages: "10–11, 13"
pages: "10–11, 13"
lang: vi
permalink: /thtt/233/05-ung-dung-tich-phan-tinh-gioi-han/
---

### Nhắc lại: Định nghĩa tích phân (GT12)

Cho $f(x)$ xác định trên $[a, b]$.

1. Chia đoạn $[a, b]$ thành $n$ phần bằng nhau bởi $(n + 1)$ điểm chia $x_i$ ($i = \overline{0, n}$) như sau:
$$x_0 = a < x_1 < x_2 < \dots < x_k < \dots < x_n = b$$
với:
$$x_0 = a; \quad x_1 = a + \frac{b - a}{n}; \quad x_2 = a + \frac{2(b - a)}{n}; \quad \dots; \quad x_n = a + n \cdot \frac{b - a}{n} = b.$$
2. Lấy $\xi_i = x_i \in [x_{i-1}, x_i]$ ($i = \overline{1, n}$), suy ra $\xi_i = a + i\dfrac{b - a}{n}$. Tính $f(\xi_i) = f\left(a + i\dfrac{b - a}{n}\right)$.
3. Lập tổng:
$$\begin{aligned}
S_n &= \sum_{i=1}^n f(\xi_i)(x_i - x_{i-1}) = \sum_{i=1}^n f\left(a + i\frac{b - a}{n}\right) \cdot \frac{b - a}{n} \\
&= \frac{b - a}{n}\left[f\left(a + \frac{b - a}{n}\right) + f\left(a + \frac{2(b - a)}{n}\right) + \dots + f\left(a + n \cdot \frac{b - a}{n}\right)\right].
\end{aligned}$$
($S_n$: Tổng tích phân (tổng Riemann) của hàm $f$ ứng với phân hoạch đều $[a, b]$ và cách chọn $\xi_i$ ở bước 2.)
4. Nếu $f(x)$ liên tục trên $[a, b]$ thì:
$$\lim_{n \to \infty} S_n = \int_a^b f(x)\,dx.$$

### Phương pháp tính giới hạn tổng nhờ tích phân

Để tìm giới hạn tổng $S_n = u_1 + u_2 + \dots + u_n$ ($\lim\limits_{n \to \infty} S_n$) phụ thuộc vào $n \in \mathbb{N}$, trong nhiều trường hợp ta có thể dẫn đến dạng tổng tích phân $\sum\limits_{i=1}^n f(\xi_i)\Delta_i$ rồi tính tích phân tương ứng.

**Bài toán:** Cho $S_n = u_1 + u_2 + \dots + u_n$. Tính $\lim\limits_{n \to \infty} S_n$?

Ngoài cách tính trực tiếp tổng $S_n$ nhờ công thức biến đổi (đặc biệt là công thức cấp số cộng, cấp số nhân) ta rút gọn $S_n$ theo $n$ từ đó suy ra $\lim\limits_{n \to \infty} S_n$, ta có thể tính giới hạn nhờ tích phân theo các bước sau:

- **Bước 1:** Biến đổi $S_n$ thành dạng:
$$S_n = \frac{b - a}{n}\left[f\left(a + 1 \cdot \frac{b - a}{n}\right) + f\left(a + 2 \cdot \frac{b - a}{n}\right) + \dots + f\left(a + n \cdot \frac{b - a}{n}\right)\right] = \frac{b - a}{n}\sum_{i=1}^n f\left(a + i \cdot \frac{b - a}{n}\right).$$
- **Bước 2:** Chỉ ra hàm $f$ và chứng minh $f$ liên tục trên $[a, b]$.
- **Bước 3:** Kết luận $\lim\limits_{n \to \infty} S_n = \displaystyle\int_a^b f(x)\,dx$.

Trong thực hành ta thường gặp trường hợp đơn giản $a = 0$; $b = 1$. Khi đó:
- **Bước 1:** Biến đổi $S_n$ thành dạng $S_n = \dfrac{1}{n}\left[f\left(\dfrac{1}{n}\right) + f\left(\dfrac{2}{n}\right) + \dots + f\left(\dfrac{n}{n}\right)\right] = \dfrac{1}{n}\sum\limits_{i=1}^n f\left(\dfrac{i}{n}\right)$.
- **Bước 2:** Chỉ ra hàm $f$ và chứng minh $f$ liên tục trên $[0, 1]$.
- **Bước 3:** Kết luận $\lim\limits_{n \to \infty} S_n = \displaystyle\int_0^1 f(x)\,dx$.

### Một số thí dụ

**Ví dụ 1.** Cho $S_n = \dfrac{n}{n^2 + 1^2} + \dfrac{n}{n^2 + 2^2} + \dots + \dfrac{n}{n^2 + n^2}$. Tính $\lim\limits_{n \to +\infty} S_n$.

*Giải.* Ta có $S_n = \dfrac{1}{n}\sum\limits_{i=1}^n \dfrac{1}{1 + \left(\dfrac{i}{n}\right)^2}$. Xét $f(x) = \dfrac{1}{1 + x^2}$ trên $[0, 1] \Rightarrow f(x)$ liên tục trên $[0, 1]$.

Khi đó $S_n$ là tổng tích phân của $f(x)$ trên $[0, 1]$ với phép chia $[0, 1]$ thành $n$ phần bằng nhau bởi các điểm chia $x_i = \dfrac{i}{n}$ ($i = \overline{0, n}$) với cách chọn $\xi_i = \dfrac{i}{n} \in [x_{i-1}, x_i]$ ($i = \overline{1, n}$), tức là:
$$S_n = \sum_{i=1}^n f(\xi_i)\Delta_i = \sum_{i=1}^n \frac{1}{1 + \left(\dfrac{i}{n}\right)^2} \cdot \frac{1}{n} = \frac{1}{n}\sum_{i=1}^n \frac{1}{1 + \left(\dfrac{i}{n}\right)^2} \quad \left(\Delta_i = x_i - x_{i-1} = \frac{1}{n}\right).$$

Do đó:
$$\lim_{n \to +\infty} S_n = \int_0^1 \frac{dx}{1 + x^2} = \operatorname{arctg} x \Big|_0^1 = \frac{\pi}{4}.$$

**Ví dụ 2.** Tính $\lim\limits_{n \to +\infty} \left[\dfrac{1}{\sqrt{4n^2 - 1}} + \dfrac{1}{\sqrt{4n^2 - 2^2}} + \dots + \dfrac{1}{\sqrt{4n^2 - n^2}}\right]$.

*Giải.* Ta có:
$$S_n = \frac{1}{\sqrt{4n^2 - 1}} + \frac{1}{\sqrt{4n^2 - 2^2}} + \dots + \frac{1}{\sqrt{4n^2 - n^2}} = \frac{1}{n}\left[\frac{1}{\sqrt{4 - \dfrac{1}{n^2}}} + \frac{1}{\sqrt{4 - \left(\dfrac{2}{n}\right)^2}} + \dots + \frac{1}{\sqrt{4 - \left(\dfrac{n}{n}\right)^2}}\right].$$

Xét $f(x) = \dfrac{1}{\sqrt{4 - x^2}}$ trên $[0, 1] \Rightarrow f(x)$ liên tục trên $[0, 1]$. Chia $[0, 1]$ thành $n$ phần bằng nhau bởi các điểm chia $x_i = \dfrac{i}{n}$ ($i = \overline{0, n}$). Trên mỗi đoạn $[x_{i-1}, x_i]$ lấy $\xi_i = \dfrac{i}{n}$ ($i = \overline{1, n}$); $\Delta_i = x_i - x_{i-1} = \dfrac{1}{n}$. Ta có tổng tích phân:
$$\sum_{i=1}^n f(\xi_i)\Delta_i = \sum_{i=1}^n \frac{1}{\sqrt{4 - \left(\dfrac{i}{n}\right)^2}} \cdot \frac{1}{n} = \frac{1}{n}\sum_{i=1}^n \frac{1}{\sqrt{4 - \left(\dfrac{i}{n}\right)^2}} = S_n.$$

Do đó:
$$\lim_{n \to +\infty} S_n = \int_0^1 \frac{dx}{\sqrt{4 - x^2}} = \frac{1}{2}\int_0^1 \frac{dx}{\sqrt{1 - \left(\dfrac{x}{2}\right)^2}} = I.$$

Đặt $\dfrac{x}{2} = \cos t$ ($t \in \left[\dfrac{\pi}{3}; \dfrac{\pi}{2}\right]$) $\Rightarrow dx = -2\sin t\,dt$; $x = 0 \Rightarrow t = \dfrac{\pi}{2}$; $x = 1 \Rightarrow t = \dfrac{\pi}{3}$. Do đó:
$$I = \frac{1}{2}\int_{\pi/2}^{\pi/3} \frac{-2\sin t\,dt}{\sin t} = \int_{\pi/3}^{\pi/2} dt = t\Big|_{\pi/3}^{\pi/2} = \frac{\pi}{2} - \frac{\pi}{3} = \frac{\pi}{6}.$$

Vậy $\lim\limits_{n \to +\infty} S_n = \dfrac{\pi}{6}$.

**Ví dụ 3** *(Đề thi ĐHQG Hà Nội khối D – năm 1995)*. Tìm:
$$\lim_{n \to +\infty} \frac{1}{n}\left(1 + \cos\frac{\pi}{n} + \cos\frac{2\pi}{n} + \dots + \cos\frac{n - 1}{n}\pi\right).$$

*Giải.* Đặt:
$$S_n = \frac{1}{n}\left(1 + \cos\frac{\pi}{n} + \cos\frac{2\pi}{n} + \dots + \cos\frac{n - 1}{n}\pi\right) = \frac{1}{n}\left(\cos\frac{0 \cdot \pi}{n} + \cos\frac{\pi}{n} + \cos\frac{2\pi}{n} + \dots + \cos\frac{n - 1}{n}\pi\right).$$

Xét $f(x) = \cos\pi x$ trên $[0, 1]$. Chia $[0, 1]$ thành $n$ phần bằng nhau bởi các điểm chia $x_i = \dfrac{i}{n}$ ($i = \overline{0, n}$), chọn $\xi_i = \dfrac{i - 1}{n} \in [x_{i-1}, x_i]$ với $i = \overline{1, n}$ và $\Delta_i = \dfrac{1}{n}$:
$$\sum_{i=0}^{n-1} f(\xi_{i+1})\Delta_{i+1} = \frac{1}{n}\sum_{i=0}^{n-1} \cos\left(\pi \cdot \frac{i}{n}\right) = \frac{1}{n}\left(\cos\frac{0 \cdot \pi}{n} + \cos\frac{\pi}{n} + \dots + \cos\frac{n - 1}{n}\pi\right) = S_n.$$

Suy ra:
$$\lim_{n \to +\infty} S_n = \int_0^1 \cos\pi x\,dx = \frac{\sin\pi x}{\pi}\Big|_0^1 = 0.$$

**Ví dụ 4.** Tính:
$$\lim_{n \to +\infty} \left[\left(1 + \frac{1}{n}\right)\left(1 + \frac{2}{n}\right)\cdots\left(1 + \frac{n}{n}\right)\right]^{\frac{1}{n}}.$$

*Giải.* Đặt $P_n = \left[\left(1 + \dfrac{1}{n}\right)\left(1 + \dfrac{2}{n}\right)\cdots\left(1 + \dfrac{n}{n}\right)\right]^{\frac{1}{n}}$ và:
$$S_n = \ln P_n = \frac{1}{n}\left[\ln\left(1 + \frac{1}{n}\right) + \dots + \ln\left(1 + \frac{n}{n}\right)\right].$$

Xét hàm số $y = f(x) = \ln(1 + x)$ liên tục trên $[0, 1]$. Khi đó $S_n$ là tổng tích phân của hàm $f(x)$ trên $[0, 1]$ với phép chia $[0, 1]$ thành $n$ phần bằng nhau bởi các điểm chia $x_i = \dfrac{i}{n}$ và chọn $\xi_i = \dfrac{i}{n} \in [x_{i-1}, x_i]$ ($i = \overline{1, n}$) với $\Delta_i = \dfrac{1}{n}$. Do đó:
$$\lim_{n \to +\infty} S_n = \int_0^1 \ln(1 + x)\,dx = x\ln(1 + x)\Big|_0^1 - \int_0^1 \frac{x\,dx}{x + 1} = \ln 2 - \int_0^1 dx + \int_0^1 \frac{dx}{x + 1} = 2\ln 2 - 1.$$

Suy ra:
$$\lim_{n \to +\infty} P_n = \lim_{n \to +\infty} e^{S_n} = e^{\lim\limits_{n \to +\infty} S_n} = e^{2\ln 2 - 1} = \frac{4}{e}.$$

Ta xét ví dụ mà hàm lấy tích phân xác định trên $[a, b]$ không là $[0, 1]$:

**Ví dụ 5.** Tính:
$$\lim_{n \to +\infty} \frac{\pi^2}{n^2}\left[\frac{\sin\dfrac{\pi}{n}}{1 + \cos^2\dfrac{\pi}{n}} + \frac{2\sin\dfrac{2\pi}{n}}{1 + \cos^2\dfrac{2\pi}{n}} + \dots + \frac{n\sin\dfrac{n\pi}{n}}{1 + \cos^2\dfrac{n\pi}{n}}\right].$$

*Giải.* Đặt:
$$\begin{aligned}
S_n &= \frac{\pi^2}{n^2}\left[\frac{\sin\dfrac{\pi}{n}}{1 + \cos^2\dfrac{\pi}{n}} + \frac{2\sin\dfrac{2\pi}{n}}{1 + \cos^2\dfrac{2\pi}{n}} + \dots + \frac{n\sin\dfrac{n\pi}{n}}{1 + \cos^2\dfrac{n\pi}{n}}\right] \\
&= \frac{\pi}{n}\left[\frac{\dfrac{\pi}{n}\sin\dfrac{\pi}{n}}{1 + \cos^2\dfrac{\pi}{n}} + \frac{\dfrac{2\pi}{n}\sin\dfrac{2\pi}{n}}{1 + \cos^2\dfrac{2\pi}{n}} + \dots + \frac{\dfrac{n\pi}{n}\sin\dfrac{n\pi}{n}}{1 + \cos^2\dfrac{n\pi}{n}}\right] \\
&= \frac{\pi}{n}\sum_{i=1}^n f\left(\frac{i\pi}{n}\right) = \frac{\pi - 0}{n}\sum_{i=1}^n f\left(0 + i\frac{\pi - 0}{n}\right).
\end{aligned}$$

Xét $f(x) = \dfrac{x\sin x}{1 + \cos^2 x}$ liên tục trên $[0, \pi]$. Chia $[0, \pi]$ thành $n$ phần bằng nhau bởi các điểm chia $x_i = \dfrac{i\pi}{n}$ ($i = \overline{0, n}$). Trên mỗi đoạn $[x_{i-1}, x_i]$ chọn $\xi_i = \dfrac{i\pi}{n}$ ($i = \overline{1, n}$) và $\Delta_i = \dfrac{\pi}{n}$. Ta có:
$$\sum_{i=1}^n f(\xi_i)\Delta_i = \sum_{i=1}^n f\left(\frac{i\pi}{n}\right)\frac{\pi}{n} = \frac{\pi}{n}\sum_{i=1}^n f\left(\frac{i\pi}{n}\right) = S_n \Rightarrow \lim_{n \to +\infty} S_n = \int_0^\pi \frac{x\sin x}{1 + \cos^2 x}\,dx = J.$$

Bằng phương pháp đổi biến (đặt $x = \pi - t$), bạn tính được $J = \dfrac{\pi^2}{4}$.

### Bài tập tương tự

Cuối cùng mời bạn làm một số bài tập tương tự sau:

1. Tính $\lim\limits_{n \to +\infty} \left(\dfrac{1}{n + 1} + \dfrac{1}{n + 2} + \dots + \dfrac{1}{n + n}\right)$ *(Đề 56 câu IVa)*.
2. Tính $\lim\limits_{n \to +\infty} \left[\dfrac{1^2}{2^3 + n^3} + \dfrac{2^2}{4^3 + n^3} + \dots + \dfrac{k^2}{(2k)^3 + n^3} + \dots + \dfrac{n^2}{(2n)^3 + n^3}\right]$ *(Đề 134, IVa)*.
3. Tính $\lim\limits_{n \to +\infty} \dfrac{1^5 + 2^5 + \dots + n^5}{n^6}$ *(Đề 24, IVa)*.
4. Tính $\lim\limits_{n \to +\infty} \dfrac{1}{n}\left(\sin\dfrac{\pi}{n} + \sin\dfrac{2\pi}{n} + \dots + \sin\dfrac{n - 1}{n}\pi\right)$ *(Đề 59, IVa)*.
5. Tính $\lim\limits_{n \to +\infty} \dfrac{1}{n}\left(\dfrac{1}{1 + \sin\dfrac{\pi}{2n}} + \dfrac{1}{1 + \sin\dfrac{2\pi}{2n}} + \dots + \dfrac{1}{1 + \sin\dfrac{k\pi}{2n}} + \dots + \dfrac{1}{1 + \sin\dfrac{n\pi}{2n}}\right)$ *(ĐHQG Hà Nội 1995 khối A)*.
