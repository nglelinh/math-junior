---
layout: thtt_article
title: "Từ một số bài toán tích phân gốc"
slug: "08-tu-mot-so-bai-toan-tich-phan-goc"
section: "Diễn đàn dạy học toán"
author: "Lê Ngọc Trường (GV THPT chuyên Nguyễn Bỉnh Khiêm, Vĩnh Long)"
issue: 407
month: "05"
year: 2011
magazine_pages: "13–15"
pages: "13–15"
lang: vi
permalink: /thtt/407/08-tu-mot-so-bai-toan-tich-phan-goc/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/407/photos/header-dien-dan.webp' | relative_url }}" alt="Diễn đàn dạy học toán">
</figure>

Trong các kì thi Tốt nghiệp THPT và thi vào Đại học, Cao đẳng thường gặp bài toán Tính tích phân. Việc nắm vững một số tích phân cơ bản và một số bài toán tích phân gốc sẽ giúp học sinh nhận dạng và giải quyết bài toán nhanh chóng, chính xác. Ngoài ra, nhờ việc nắm vững các bài toán tích phân gốc, học sinh có thể sáng tạo được một số bài toán tích phân mới. Bài viết này sẽ giới thiệu một số bài toán tính tích phân gốc và ứng dụng của nó.

### Bài toán 1

*Cho $f$ là hàm số chẵn và liên tục trên $[-b; b]$ với $b > 0$. Chứng minh rằng*

$$\int_{-b}^{b} \frac{f(x)}{a^x + 1}\,dx = \int_{0}^{b} f(x)\,dx \qquad (\text{với } a > 0 \text{ và } a \ne 1) \qquad (1)$$

**Chứng minh.** Đặt $x = -t$ thì $dx = -dt$; $f(-t) = f(t)$ nên

$$\int_{-b}^{0} \frac{f(x)}{a^x + 1}\,dx = \int_{b}^{0} \frac{-f(-t)}{a^{-t} + 1}\,dt = \int_{0}^{b} \frac{a^t f(t)}{a^t + 1}\,dt = \int_{0}^{b} \frac{a^x f(x)}{a^x + 1}\,dx.$$

Do đó

$$\int_{-b}^{b} \frac{f(x)}{a^x + 1}\,dx = \int_{0}^{b} \frac{a^x f(x)}{a^x + 1}\,dx + \int_{0}^{b} \frac{f(x)}{a^x + 1}\,dx = \int_{0}^{b} f(x)\,dx. \quad \blacksquare$$

**Áp dụng.** *Tính các tích phân*

$$1)\; I_1 = \int_{-1}^{1} \frac{x^4 + x^2}{3^x + 1}\,dx; \qquad 2)\; I_2 = \int_{-\frac{\pi}{2}}^{\frac{\pi}{2}} \frac{\sin^4 x}{2^x + 1}\,dx.$$

**Lời giải.**
1) Nhận thấy $f(x) = x^4 + x^2$ là hàm số chẵn, liên tục trên $[-1; 1]$. Áp dụng $(1)$ ta có

$$I_1 = \int_{-1}^{1} \frac{x^4 + x^2}{3^x + 1}\,dx = \int_{0}^{1} (x^4 + x^2)\,dx = \left.\left(\frac{x^5}{5} + \frac{x^3}{3}\right)\right|_0^1 = \frac{8}{15}.$$

2) Tương tự

$$I_2 = \int_{0}^{\frac{\pi}{2}} \sin^4 x\,dx = \int_{0}^{\frac{\pi}{2}} \left(\frac{3}{8} - \frac{1}{2}\cos 2x + \frac{1}{8}\cos 4x\right)dx = \frac{3\pi}{16}. \quad \blacksquare$$

*Nhận xét.* Bằng cách chọn $f(x)$ là hàm chẵn dễ tìm nguyên hàm, chọn hai cận là hai số đối nhau ta có nhiều bài tính tích phân của $\dfrac{f(x)}{a^x + 1}$.

### Bài toán 2

*Cho $f$ là hàm số liên tục trên đoạn $[a; b]$. Chứng minh rằng*

$$\int_{a}^{b} f(a + b - x)\,dx = \int_{a}^{b} f(x)\,dx \qquad (2)$$

*Đặc biệt*

$$\int_{0}^{b} f(b - x)\,dx = \int_{0}^{b} f(x)\,dx \qquad (3)$$

**Chứng minh.** Đặt $t = a + b - x$ thì $dt = -dx$. Khi đó

$$\int_{a}^{b} f(a + b - x)\,dx = \int_{b}^{a} -f(t)\,dt = \int_{a}^{b} f(x)\,dx.$$

Khi $a = 0$, ta nhận được công thức $(3)$. $\blacksquare$

**Áp dụng.** *Tính tích phân*

$$I_3 = \int_{0}^{\frac{\pi}{4}} \ln(1 + \tan x)\,dx.$$

**Lời giải.** Nhận thấy $f(x) = \ln(1 + \tan x)$ liên tục trên $\left[0; \dfrac{\pi}{4}\right]$, áp dụng $(3)$ với $b = \dfrac{\pi}{4}$ ta có

$$I_3 = \int_{0}^{\frac{\pi}{4}} \ln\left(1 + \tan\left(\frac{\pi}{4} - x\right)\right)dx = \int_{0}^{\frac{\pi}{4}} \ln\frac{2}{1 + \tan x}\,dx = \int_{0}^{\frac{\pi}{4}} \ln 2\,dx - I_3 \Rightarrow I_3 = \frac{\pi}{8}\ln 2. \quad \blacksquare$$

### Bài toán 3

*Cho hàm số $f$ liên tục trên $[0; 1]$. Chứng minh rằng*

$$\int_{0}^{\frac{\pi}{2}} f(\sin x)\,dx = \int_{0}^{\frac{\pi}{2}} f(\cos x)\,dx \qquad (4)$$

**Chứng minh.** Đặt $t = \dfrac{\pi}{2} - x$ thì $dt = -dx$, khi đó

$$\int_{0}^{\frac{\pi}{2}} f(\sin x)\,dx = -\int_{\frac{\pi}{2}}^{0} f(\cos t)\,dt = \int_{0}^{\frac{\pi}{2}} f(\cos x)\,dx. \quad \blacksquare$$

**Áp dụng.** *Tính tích phân*

$$I_4 = \int_{0}^{\frac{\pi}{2}} \frac{\sqrt[2011]{\sin x}}{\sqrt[2011]{\cos x} + \sqrt[2011]{\sin x}}\,dx.$$

**Lời giải.** Sử dụng công thức $(4)$ ta có

$$I_4 = \int_{0}^{\frac{\pi}{2}} \frac{\sqrt[2011]{\cos x}}{\sqrt[2011]{\cos x} + \sqrt[2011]{\sin x}}\,dx$$

nên $2I_4 = \displaystyle\int_0^{\frac{\pi}{2}} 1\,dx \Rightarrow I_4 = \dfrac{\pi}{4}$. $\blacksquare$

### Bài toán 4

*Cho $a > 0$. Chứng minh rằng:*
*1) Nếu $f$ là hàm số lẻ và liên tục trên $[-a; a]$ thì $\displaystyle\int_{-a}^{a} f(x)\,dx = 0$.*
*2) Nếu $f$ là hàm số chẵn và liên tục trên $[-a; a]$ thì $\displaystyle\int_{-a}^{a} f(x)\,dx = 2\int_{0}^{a} f(x)\,dx$.*

**Chứng minh.**
1) Đặt $x = -t$ và chú ý $f(-t) = -f(t)$ nên

$$\int_{-a}^{a} f(x)\,dx = \int_{-a}^{0} f(x)\,dx + \int_{0}^{a} f(x)\,dx = -\int_{0}^{a} f(t)\,dt + \int_{0}^{a} f(x)\,dx = 0.$$

2) Tương tự như 1) với lưu ý $f(-t) = f(t)$. $\blacksquare$

**Áp dụng.** *Tính tích phân*

$$I_5 = \int_{-\frac{\pi}{8}}^{\frac{\pi}{8}} x^7 \sin^8 x\,dx.$$

**Lời giải.** Nhận thấy $x^7$ là hàm lẻ, $\sin^8 x$ là hàm chẵn, nên $x^7 \sin^8 x$ là hàm lẻ. Theo BT 4 thì $I_5 = 0$. $\blacksquare$

*Nhận xét.* Khi gặp bài tính tích phân có hai cận đối nhau và hàm số dưới dấu tích phân khá phức tạp ta nên kiểm tra xem hàm số đó có là hàm lẻ không? Nếu là hàm lẻ, ta chỉ cần đổi biến $x = -t$ và giá trị của tích phân bằng $0$. Học sinh có thể tự sáng tác bài tính tích phân của hàm số $f(x)$ lẻ phức tạp với hai cận đối nhau để luyện tập cách giải.

### Bài toán 5

*Cho $f$ là hàm số liên tục trên $\mathbb{R}$. Chứng minh rằng: Với mọi số thực $a$, ta có*

$$\int_{0}^{2a} f(x)\,dx = \int_{0}^{a} \big(f(x) + f(2a - x)\big)\,dx \qquad (5)$$

**Lời giải.**

$$\int_{0}^{2a} f(x)\,dx = \int_{0}^{a} f(x)\,dx + \int_{a}^{2a} f(x)\,dx \qquad (*)$$

Đặt $t = 2a - x$ thì $dt = -dx$, ta có

$$\int_{a}^{2a} f(x)\,dx = \int_{a}^{0} f(2a - t)(-dt) = \int_{0}^{a} f(2a - x)\,dx.$$

Thay vào $(*)$ ta được $(5)$. $\blacksquare$

**Áp dụng.** *Tính $I_6 = \displaystyle\int_0^{3\pi} \sin x \sin 2x \sin 3x\,dx$.*

Thông thường bài này học sinh vận dụng công thức biến đổi lượng giác tích thành tổng. Tuy nhiên, nếu áp dụng $(5)$ với $2a = 3\pi$, ta có

$$I_6 = \int_{0}^{\frac{3\pi}{2}} \big[\sin x \sin 2x \sin 3x + \sin(3\pi - x)\sin 2(3\pi - x)\sin 3(3\pi - x)\big]\,dx$$

$$= \int_{0}^{\frac{3\pi}{2}} (\sin x \sin 2x \sin 3x - \sin x \sin 2x \sin 3x)\,dx = 0. \quad \blacksquare$$

Từ đó học sinh có thể đặt ra nhiều đề tương tự, chẳng hạn tính tích phân

$$I = \int_{0}^{3\pi} \sin x \sin 2x \sin 3x \sin 5x\,dx.$$

Niềm vui trong sự sáng tạo giúp các em khắc sâu kiến thức và cảm thấy yêu thích nhiều hơn đối với môn Toán.

### Bài toán 6

*Cho $f$ là một hàm số liên tục trên $\mathbb{R}$, tuần hoàn có chu kì $T$. Chứng minh rằng*

$$1)\; \int_{a}^{a+T} f(x)\,dx = \int_{0}^{T} f(x)\,dx = \int_{a-T}^{a} f(x)\,dx \qquad (6)$$

*với $a$ là số thực bất kì.*

$$2)\; \int_{0}^{nT} f(x)\,dx = n\int_{0}^{T} f(x)\,dx \qquad (n \in \mathbb{N}^*) \qquad (7)$$

**Chứng minh.**
1) Chú ý rằng $f(t) = f(t + T)$ ta có

$$\int_{a}^{a+T} f(x)\,dx = \int_{a}^{0} f(x)\,dx + \int_{0}^{T} f(x)\,dx + \int_{T}^{a+T} f(x)\,dx.$$

Lại có, nếu đặt $x = t + T$ thì $dx = dt$

$$\int_{T}^{a+T} f(x)\,dx = \int_{0}^{a} f(t + T)\,dt = \int_{0}^{a} f(t)\,dt = -\int_{a}^{0} f(x)\,dx,$$

$$\int_{a}^{a+T} f(x)\,dx = \int_{a-T}^{a} f(t + T)\,dt = \int_{a-T}^{a} f(t)\,dt = \int_{a-T}^{a} f(x)\,dx.$$

Từ đó suy ra $(6)$.

2) Ta có

$$\int_{0}^{nT} f(x)\,dx = \int_{0}^{T} f(x)\,dx + \int_{T}^{2T} f(x)\,dx + \dots + \int_{(n-1)T}^{nT} f(x)\,dx = \underbrace{\int_{0}^{T} f(x)\,dx + \dots + \int_{0}^{T} f(x)\,dx}_{n \text{ lần}} = n\int_{0}^{T} f(x)\,dx. \quad \blacksquare$$

**Áp dụng.** *Tính các tích phân*

$$1)\; I_7 = \int_{\pi}^{3\pi} \sin^5 x\,dx; \qquad 2)\; I_8 = \int_{0}^{100\pi} \sqrt{1 - \cos 2x}\,dx.$$

**Lời giải.**
1) $f(x) = \sin^5 x$ là hàm tuần hoàn có chu kì $T = 2\pi$, theo $(6)$ với $a = \pi$ ta có

$$I_7 = \int_{\pi}^{3\pi} \sin^5 x\,dx = \int_{\pi - 2\pi}^{\pi} \sin^5 x\,dx = \int_{-\pi}^{\pi} \sin^5 x\,dx = 0.$$

2) $f(x) = \sqrt{1 - \cos 2x}$ là hàm tuần hoàn với chu kì $T = \pi$, theo $(7)$ với $n = 100$ ta có

$$I_8 = 100\int_{0}^{\pi} \sqrt{1 - \cos 2x}\,dx = 100\int_{0}^{\pi} \sqrt{2}\sin x\,dx = 200\sqrt{2}. \quad \blacksquare$$

### Bài toán 7

*Cho $f$ là hàm số liên tục trên $[a; b]$ thỏa mãn $f(x) = f(a + b - x)$. Chứng minh rằng*

$$\int_{a}^{b} x f(x)\,dx = \frac{a + b}{2} \int_{a}^{b} f(x)\,dx \qquad (8)$$

*Đặc biệt*

$$\int_{0}^{\pi} x f(\sin x)\,dx = \frac{\pi}{2} \int_{0}^{\pi} f(\sin x)\,dx \qquad (9)$$

**Chứng minh.** Thực hiện phép đổi biến $x = a + b - t$ thì

$$\int_{a}^{b} x f(x)\,dx = \int_{b}^{a} (a + b - t)f(t)(-dt) = (a + b)\int_{a}^{b} f(x)\,dx - \int_{a}^{b} x f(x)\,dx.$$

Từ đó suy ra $(8)$. Chọn $a = 0, b = \pi$ ta có $(9)$. $\blacksquare$

**Áp dụng.** *Tính $I_9 = \displaystyle\int_0^\pi x \sin x \cos^4 x\,dx$.*

**Lời giải.** Nhận thấy $I_9$ có dạng $(9)$ với $f(\sin x) = \sin x \cos^4 x = \sin x(1 - \sin^2 x)^2$ nên

$$I_9 = \frac{\pi}{2}\int_{0}^{\pi} \sin x \cos^4 x\,dx = -\frac{\pi}{2} \cdot \left.\frac{\cos^5 x}{5}\right|_0^\pi = \frac{\pi}{5}. \quad \blacksquare$$

---

Như vậy, nhờ nắm vững một số bài toán gốc học sinh sẽ tự tin khi làm bài toán tính tích phân. Mời các bạn cùng tham gia giải một vài bài tập sau và cùng sáng tạo thêm các bài toán tính tích phân khác. Chúc các bạn thành công.

### Bài tập

Tính các tích phân sau:

$$1)\; \int_{-\frac{\pi}{6}}^{\frac{\pi}{6}} \frac{\sin^6 x + \cos^6 x}{6^x + 1}\,dx; \qquad 2)\; \int_{0}^{\frac{\pi}{2}} \frac{\sin^{2011} x}{\sin^{2011} x + \cos^{2011} x}\,dx;$$

$$3)\; \int_{-2}^{2} \left(\ln\left(x + \sqrt{x^2 + 1}\right)\right)^3 dx; \qquad 4)\; \int_{0}^{\pi} \frac{x \sin x}{1 + \cos^2 x}\,dx.$$
