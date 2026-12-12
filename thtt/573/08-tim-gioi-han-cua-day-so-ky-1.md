---
layout: thtt_article
title: "Tìm giới hạn của dãy số (Kỳ 1)"
slug: "tim-gioi-han-cua-day-so-ky-1"
section: "Phương pháp giải toán"
author: "Trần Xuân Đáng (5/7/136 Phan Đình Phùng, TP. Nam Định)"
issue: 573
month: 3
year: 2025
magazine_pages: "36–43"
pages: "36–43"
lang: vi
permalink: /thtt/573/tim-gioi-han-cua-day-so-ky-1/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/573/photos/sec-phuongphap.webp' | relative_url }}" alt="Chuyên mục Phương pháp giải toán">
</figure>

## I. Phần thứ nhất. Một số phương pháp chứng minh sự hội tụ của dãy số

### 1. Phương pháp 1: Tìm công thức của số hạng tổng quát của dãy số

**Bài toán 1.** *Cho dãy số $(x_n)\ (n \in \mathbb{N}^*)$ được xác định bởi $x_1 = 5$ và $x_{n + 1} = x_n^2 - 2$ với mọi $n \in \mathbb{N}^*$.*
a) *Tìm $x_n$.*
b) *Tìm $\lim\limits_{n \to +\infty} \dfrac{x_{n + 1} }{x_1 x_2 \dots x_n}$.*
c) *Tìm $\lim\limits_{n \to +\infty} \left(\dfrac{1}{x_1} + \dfrac{1}{x_1 x_2} + \dots + \dfrac{1}{x_1 x_2 \dots x_n}\right)$.*

**Lời giải.**

a) Đặt $a = \dfrac{1}{2}(5 + \sqrt{21})$. Khi đó $a + \dfrac{1}{a} = 5 = x_1$. Ta có $x_2 = x_1^2 - 2 = a^2 + \dfrac{1}{a^2}$.
Bằng quy nạp toán học, ta chứng minh được:
$$x_n = a^{2^{n - 1} } + \frac{1}{a^{2^{n - 1} } },\quad \forall n \in \mathbb{N}^*.$$
Vậy $x_n = \left(\dfrac{5 + \sqrt{21} }{2}\right)^{2^{n - 1} } + \left(\dfrac{5 - \sqrt{21} }{2}\right)^{2^{n - 1} }$.

b) Ta có $x_1 x_2 \dots x_n = \dfrac{a}{a^2 - 1}\left(a^{2^n} - \dfrac{1}{a^{2^n} }\right)$, suy ra:
$$\frac{x_{n + 1} }{x_1 x_2 \dots x_n} = \frac{a^2 - 1}{a} \cdot \frac{a^{2^n} + a^{-2^n} }{a^{2^n} - a^{-2^n} } = \frac{a^2 - 1}{a} \cdot \frac{1 + a^{-2^{n + 1} } }{1 - a^{-2^{n + 1} } } \Rightarrow \lim_{n \to +\infty} \frac{x_{n + 1} }{x_1 x_2 \dots x_n} = \frac{a^2 - 1}{a} = \sqrt{21}.$$

c) Với $k \ge 2$ ta có:
$$\frac{1}{x_1 x_2 \dots x_k} = \frac{1}{2}\left(\frac{x_k}{x_1 x_2 \dots x_{k - 1} } - \frac{x_{k + 1} }{x_1 x_2 \dots x_k}\right).$$
Cộng dồn từ $k = 2$ đến $n$ ta được:
$$\frac{1}{x_1} + \frac{1}{x_1 x_2} + \dots + \frac{1}{x_1 x_2 \dots x_n} = \frac{1}{x_1} + \frac{1}{2}\cdot\frac{x_2}{x_1} - \frac{1}{2}\cdot\frac{x_{n + 1} }{x_1 x_2 \dots x_n}.$$
Vì $\lim\limits_{n \to +\infty} \dfrac{x_{n + 1} }{x_1 x_2 \dots x_n} = \sqrt{21}$ nên giới hạn cần tìm bằng $\dfrac{5 - \sqrt{21} }{2}$.

#### Sử dụng lượng giác để tìm số hạng tổng quát của dãy số

**Bài toán 2.** *Cho hai dãy số thực dương $(x_n), (y_n)\ (n \in \mathbb{N}^*)$ xác định bởi $x_1 = y_1 = \dfrac{1}{\sqrt{2} }$ và*
$$x_{n + 1} = \frac{x_n}{4y_{n + 1}^2 - 1}, \qquad y_{n + 1} = \frac{y_n}{1 - 4x_{n + 1}^2} \quad (\forall n \in \mathbb{N}^*).$$
*Tìm giới hạn của hai dãy số $(x_n), (y_n)$.*

**Lời giải.** Từ giả thiết suy ra $y_n > \dfrac{1}{2},\ \forall n \in \mathbb{N}^*$. Trước hết ta chứng minh quy nạp $x_n^2 + y_n^2 = 1,\ \forall n \in \mathbb{N}^*$.
Với $n = 1$ đẳng thức đúng. Giả sử $x_k^2 + y_k^2 = 1$. Đặt $a = x_{k + 1},\ b = y_{k + 1}$ thì $x_k = a(4b^2 - 1),\ y_k = b(1 - 4a^2)$.
Từ $x_k^2 + y_k^2 = 1$ ta có:
$$a^2(4b^2 - 1)^2 + b^2(1 - 4a^2)^2 = 1 \Leftrightarrow (a^2 + b^2 - 1)(16a^2 b^2 + 1) = 0 \Rightarrow x_{k + 1}^2 + y_{k + 1}^2 = 1.$$

Tiếp theo ta chứng minh quy nạp $y_n = \cos\dfrac{\pi}{4 \cdot 3^{n - 1} },\ \forall n \in \mathbb{N}^*$. Với $n = 1$ đúng. Giả sử đúng với $n = k$. Vì $\dfrac{1}{2} < y_{k + 1} < 1$, tồn tại $\alpha_{k + 1} \in \left(0; \dfrac{\pi}{3}\right)$ sao cho $y_{k + 1} = \cos\alpha_{k + 1}$. Khi đó:
$$y_{k + 1}(1 - 4x_{k + 1}^2) = y_k \Rightarrow 4y_{k + 1}^3 - 3y_{k + 1} = y_k \Rightarrow \cos 3\alpha_{k + 1} = \cos\frac{\pi}{4 \cdot 3^{k - 1} }.$$
Do $0 < 3\alpha_{k + 1} < \pi$ nên $\alpha_{k + 1} = \dfrac{\pi}{4 \cdot 3^k} \Rightarrow y_{k + 1} = \cos\dfrac{\pi}{4 \cdot 3^k}$.
Theo quy nạp, $y_n = \cos\dfrac{\pi}{4 \cdot 3^{n - 1} }$ và $x_n = \sin\dfrac{\pi}{4 \cdot 3^{n - 1} },\ \forall n \in \mathbb{N}^*$. Suy ra $\lim\limits_{n \to +\infty} x_n = 0$ và $\lim\limits_{n \to +\infty} y_n = 1$.

---

**Bài toán 3** *(VMO 2014).* *Cho hai dãy số dương $(x_n), (y_n)$ với $x_1 = y_1 = \sqrt{3}$ và*
$$\begin{cases} x_{n + 1} y_{n + 1} - x_n = 0 \\ x_{n + 1}^2 + y_n = 2 \end{cases} \quad (\forall n = 1, 2, \dots).$$
*Chứng minh hai dãy hội tụ và tìm giới hạn của chúng.*

**Lời giải.** Ta có $x_1 = 2\sin\dfrac{\pi}{6},\ y_1 = 2\cos\dfrac{\pi}{6}$. Chứng minh quy nạp:
$$x_n = 2\sin\frac{\pi}{3 \cdot 2^n}, \qquad y_n = 2\cos\frac{\pi}{3 \cdot 2^n} \quad (\forall n \in \mathbb{N}^*).$$
Với $n = 1$ đúng. Giả sử đúng với $n = k$:
$$x_{k + 1}^2 = 2 - y_k = 2 - 2\cos\frac{\pi}{3 \cdot 2^k} = 4\sin^2\frac{\pi}{3 \cdot 2^{k + 1} } \Rightarrow x_{k + 1} = 2\sin\frac{\pi}{3 \cdot 2^{k + 1} }\ (\text{do } x_{k + 1} > 0),$$
và $y_{k + 1} = \dfrac{x_k}{x_{k + 1} } = \dfrac{2\sin\frac{\pi}{3 \cdot 2^k} }{2\sin\frac{\pi}{3 \cdot 2^{k + 1} } } = 2\cos\dfrac{\pi}{3 \cdot 2^{k + 1} }$.
Theo quy nạp công thức đúng với mọi $n \in \mathbb{N}^*$. Vậy $\lim\limits_{n \to +\infty} x_n = 0$ và $\lim\limits_{n \to +\infty} y_n = 2$.

### 2. Phương pháp 2: Chứng minh dãy đơn điệu và bị chặn

**Bài toán 4.** *Cho dãy số $(x_n)\ (n \ge 1)$ thỏa mãn $0 < x_1 < 1$ và $x_{n + 1} = x_n + \dfrac{x_n^2}{n^2},\ \forall n \ge 1$. Chứng minh $(x_n)$ có giới hạn hữu hạn khi $n \to +\infty$.*

**Lời giải.** Dễ thấy $x_n > 0$ và $x_{n + 1} > x_n,\ \forall n \in \mathbb{N}^*$ nên $(x_n)$ là dãy tăng. Hơn nữa $x_2 < 2x_1,\ x_3 = x_2 + \dfrac{x_2^2}{4} < 2x_1 + x_1^2 < 3x_1$; bằng quy nạp suy ra $x_n < nx_1,\ \forall n \ge 2$.
Chọn số nguyên dương $m \ge 2$ sao cho $mx_1 < m - 1$, suy ra $x_m < m - 1$. Với mỗi $k \in \mathbb{N}^*$:
$$\frac{1}{x_k} - \frac{1}{x_{k + 1} } = \frac{1}{x_k} - \frac{k^2}{k^2 x_k + x_k^2} = \frac{1}{x_k + k^2} < \frac{1}{k^2}.$$
Với mọi $n > m \ge 2$, cộng từ $k = m$ đến $n - 1$:
$$\frac{1}{x_m} - \frac{1}{x_n} < \sum_{k = m}^{n - 1} \frac{1}{k^2} < \sum_{k = m}^{n - 1} \frac{1}{k(k - 1)} < \frac{1}{m - 1} \Rightarrow \frac{1}{x_n} > \frac{1}{x_m} - \frac{1}{m - 1} > 0 \Rightarrow x_n < \frac{(m - 1)x_m}{m - 1 - x_m}.$$
Do $(x_n)$ tăng và bị chặn trên nên có giới hạn hữu hạn khi $n \to +\infty$.
*(Chú ý: ta cũng có thể chứng minh $x_n + n^2 \ge \sqrt{x_1}\,n(n + 1),\ \forall n \in \mathbb{N}^*$.)*

---

**Bài toán 5.** *Cho dãy thực $(x_n)$ xác định bởi $x_1 = 1$ và $x_n = \dfrac{2n}{(n - 1)^2}\sum_{i = 1}^{n - 1} x_i,\ \forall n \ge 2$. Đặt $y_n = x_{n + 1} - x_n$. Chứng minh $(y_n)$ có giới hạn hữu hạn khi $n \to +\infty$.*

**Lời giải.** Từ công thức truy hồi ta có:
$$x_n\left[1 + \frac{2n}{(n - 1)^2}\right] = \frac{2n}{(n - 1)^2}\sum_{i = 1}^n x_i \Rightarrow x_n\frac{n^2 + 1}{2n} = \sum_{i = 1}^n x_i.$$
Mặt khác $x_{n + 1}\dfrac{n^2}{2(n + 1)} = \sum_{i = 1}^n x_i$, nên với mọi $n \ge 2$:
$$\frac{x_{n + 1} }{x_n} = \frac{(n + 1)(n^2 + 1)}{n^3} = \left(1 + \frac{1}{n^2}\right)\left(1 + \frac{1}{n}\right).$$
Từ đó với $n \ge 3$:
$$y_n = x_{n + 1} - x_n = \frac{n^2 + n + 1}{n^3}x_n = \frac{2(n^2 + n + 1)}{n^2}\prod_{k = 2}^{n - 1}\left(1 + \frac{1}{k^2}\right) = \frac{2(n^2 + n + 1)}{n^2}z_n,$$
với $z_1 = \dfrac{1}{2},\ z_2 = 1,\ z_n = \prod_{k = 2}^{n - 1}\left(1 + \dfrac{1}{k^2}\right)\ (n \ge 3)$.
Rõ ràng $(z_n)$ là dãy tăng dương. Dùng bất đẳng thức $\ln(1 + x) < x\ (\forall x > 0)$ (chứng minh qua đạo hàm $f(x) = x - \ln(1 + x)$ có $f'(x) = \dfrac{x}{1 + x} > 0$ trên $(0; +\infty)$):
$$\ln z_n < \sum_{k = 2}^{n - 1} \frac{1}{k^2} < \sum_{k = 2}^{n - 1} \frac{1}{(k - 1)k} < 1 \Rightarrow z_n < e,\ \forall n \ge 3.$$
Do $(z_n)$ tăng và bị chặn trên nên tồn tại $\lim\limits_{n \to +\infty} z_n = a > 0$, suy ra $\lim\limits_{n \to +\infty} y_n = 2a$.

---

**Bài toán 6** *(VMO 2011–2012).* *Cho dãy số $(x_n)$ xác định bởi $x_1 = 3$ và $x_n = \dfrac{n + 2}{3n}(x_{n - 1} + 2)$ với mọi $n \ge 2$. Chứng minh dãy có giới hạn hữu hạn và tìm giới hạn đó.*

**Lời giải.** Ta có $x_1 = 3,\ x_2 = \dfrac{10}{3}$. Ta chứng minh quy nạp $x_n > 1 + \dfrac{3}{n}\ (1)$ với mọi $n \ge 2$.
Với $n = 2$: $\dfrac{10}{3} > \dfrac{5}{2}$ (đúng). Giả sử đúng với $n = k \ge 2$:
$$x_{k + 1} = \frac{k + 3}{3(k + 1)}(x_k + 2) > \frac{k + 3}{3(k + 1)}\left(3 + \frac{3}{k}\right) = \frac{k + 3}{k} > 1 + \frac{3}{k + 1}.$$
Theo quy nạp $(1)$ đúng với mọi $n \ge 2$. Với $n \ge 3$:
$$x_{n - 1} - x_n = \frac{2n - 2}{3n}x_{n - 1} - \frac{2(n + 2)}{3n} > \frac{2n - 2}{3n}\left(1 + \frac{3}{n - 1}\right) - \frac{2(n + 2)}{3n} = 0.$$
Vậy $(x_n)$ giảm kể từ $n = 2$ và bị chặn dưới bởi $1$, nên có giới hạn $a \ge 1$. Chuyển qua giới hạn: $a = \dfrac{1}{3}(a + 2) \Rightarrow a = 1$.

---

**Bài toán 7** *(VMO 2013).* *Cho dãy thực $(a_n)$ xác định bởi $a_1 = 1$ và $a_{n + 1} = 3 - \dfrac{a_n + 2}{2^{a_n} },\ \forall n \ge 1$. Chứng minh $(a_n)$ hội tụ và tìm giới hạn.*

**Lời giải.** Xét hàm $f(x) = 3 - \dfrac{2 + x}{2^x}$ trên $[0; +\infty)$. Ta có $f'(x) = \dfrac{2^x(x + 2)\ln 2 - 2^x}{2^{2x} } > 0,\ \forall x > 0$, nên $f$ đồng biến trên $[0; +\infty)$.
Vì $a_1 = 1 < a_2 = \dfrac{3}{2}$, bằng quy nạp ta được $0 < a_n < a_{n + 1}$ và $a_n < 2,\ \forall n \ge 1$. Vậy $(a_n)$ tăng và bị chặn trên nên hội tụ về $b \in \left(\dfrac{7}{4}; 2\right]$ (do $a_3 = 3 - \dfrac{7}{4\sqrt{2} } > \dfrac{7}{4}$).
Giới hạn $b$ là nghiệm của $g(x) = 2^x(3 - x) - x - 2 = 0$ trên $\left(\dfrac{7}{4}; 2\right]$. Ta có $g'(x) = 2^x[(3 - x)\ln 2 - 1] - 1 < 0$ trên $\left(\dfrac{7}{4}; 2\right]$ (do $(3 - x)\ln 2 < \dfrac{5}{4}\ln 2 < 1$), nên $g$ nghịch biến và có nghiệm duy nhất $x = 2$. Vậy $\lim\limits_{n \to +\infty} a_n = 2$.

### 3. Phương pháp 3: Xét sự hội tụ của các dãy con

**Bài toán 8.** *Cho dãy số $(x_n)$ thỏa mãn $0 < x_1 < 1$ và $x_{n + 1} = \sqrt{1 - x_n},\ \forall n \ge 1$. Chứng minh dãy có giới hạn hữu hạn và tìm $\lim\limits_{n \to +\infty} x_n$.*

**Lời giải.** Quy nạp cho ta $0 < x_n < 1,\ \forall n \in \mathbb{N}^*$. Hàm $f(x) = \sqrt{1 - x}$ nghịch biến trên $(0; 1)$ và $x_{k + 1} = f(x_k)$.
- **TH1:** $0 < x_1 < \dfrac{\sqrt{5} - 1}{2}$. Khi đó $x_3 > x_1 \Rightarrow x_4 < x_2$. Bằng quy nạp, dãy $(x_{2k - 1})$ tăng và bị chặn trên bởi $\dfrac{\sqrt{5} - 1}{2}$, còn dãy $(x_{2k})$ giảm và bị chặn dưới bởi $\dfrac{\sqrt{5} - 1}{2}$. Đặt $a = \lim x_{2k - 1}$ và $b = \lim x_{2k}$ ($0 < a \le \dfrac{\sqrt{5} - 1}{2} \le b < 1$). Ta có $b = \sqrt{1 - a}$ và $a = \sqrt{1 - b} \Rightarrow a = \sqrt{1 - \sqrt{1 - a} } \Rightarrow a = b = \dfrac{\sqrt{5} - 1}{2}$. Vậy $\lim\limits_{n \to +\infty} x_n = \dfrac{\sqrt{5} - 1}{2}$.
- **TH2:** $\dfrac{\sqrt{5} - 1}{2} < x_1 < 1$. Chứng minh tương tự cũng cho $\lim\limits_{n \to +\infty} x_n = \dfrac{\sqrt{5} - 1}{2}$.
- **TH3:** $x_1 = \dfrac{\sqrt{5} - 1}{2} \Rightarrow x_n = \dfrac{\sqrt{5} - 1}{2},\ \forall n \in \mathbb{N}^*$.

### 4. Phương pháp 4: Sử dụng định lí $\lim\limits_{n \to +\infty} q^n = 0\ (|q| < 1)$

**Bài toán 9.** *Cho dãy số $(x_n)\ (n \in \mathbb{N}^*)$ xác định bởi $x_1 = -\dfrac{1}{3}$ và $x_{n + 1} = \dfrac{x_n^2}{2} - 1,\ \forall n \in \mathbb{N}^*$. Chứng minh $(x_n)$ có giới hạn hữu hạn và tìm $\lim\limits_{n \to +\infty} x_n$.*

**Lời giải.** Bằng quy nạp ta dễ thấy $-1 < x_n < 0,\ \forall n \ge 1$. Nếu $\lim x_n = a \in \mathbb{R}$ thì $a$ là nghiệm âm của phương trình $t = \dfrac{t^2}{2} - 1$, tức là $a = 1 - \sqrt{3}$.
Ta chứng minh $a = 1 - \sqrt{3}$ là giới hạn của dãy:
$$|x_{n + 1} - a| = \left|\frac{x_n^2}{2} - 1 - \left(\frac{a^2}{2} - 1\right)\right| = \frac{1}{2}|x_n - a||x_n + a|.$$
Vì $-1 < x_n < 0$ nên $-\sqrt{3} < x_n + a < 1 - \sqrt{3} \Rightarrow |x_n + a| < \sqrt{3}$, suy ra $|x_{n + 1} - a| \le \dfrac{\sqrt{3} }{2}|x_n - a|$.
Theo quy nạp: $0 \le |x_{n + 1} - a| \le \left(\dfrac{\sqrt{3} }{2}\right)^n |x_1 - a|,\ \forall n \in \mathbb{N}^*$.
Vì $0 < \dfrac{\sqrt{3} }{2} < 1$ nên $\lim\limits_{n \to +\infty} \left(\dfrac{\sqrt{3} }{2}\right)^n = 0$, kéo theo $\lim\limits_{n \to +\infty} x_n = 1 - \sqrt{3}$.

### 5. Phương pháp 5: Sử dụng định lí kẹp

**Bài toán 10.** *Cho dãy số $(x_n)\ (n \ge 1)$ xác định bởi $x_n = \dfrac{1}{n^n}\sum_{k = 1}^n k^k,\ \forall n \ge 1$. Chứng minh $(x_n)$ có giới hạn hữu hạn và tìm $\lim\limits_{n \to +\infty} x_n$.*

**Lời giải.** Với mọi $n \ge 2$ ta có:
$$1 = \frac{n^n}{n^n} < x_n < \frac{1}{n^n}\sum_{k = 1}^n n^k = \frac{n^{n + 1} - n}{n^n(n - 1)} = \frac{n^n - 1}{n^n} \cdot \frac{n}{n - 1} < \frac{n}{n - 1}.$$
Vì $\lim\limits_{n \to +\infty} \dfrac{n}{n - 1} = 1$, theo định lí kẹp ta có $\lim\limits_{n \to +\infty} x_n = 1$.

---

**Bài toán 11.** *Cho dãy số $(x_n)\ (n \in \mathbb{N}^*)$ thỏa mãn $1 < x_1 < \dfrac{3}{2}$ và $x_{n + 1} = 1 + x_n - \dfrac{x_n^2}{2}\ (n \ge 1)$. Chứng minh $(x_n)$ có giới hạn hữu hạn và tìm $\lim\limits_{n \to +\infty} x_n$.*

**Lời giải.** Xét hàm $f(x) = 1 + x - \dfrac{x^2}{2}$ trên $\left[1; \dfrac{3}{2}\right]$. Ta có $f'(x) = 1 - x < 0$ trên $\left(1; \dfrac{3}{2}\right)$, nên $f$ nghịch biến và $1 < f\left(\dfrac{3}{2}\right) < f(x) < f(1) = \dfrac{3}{2}$ với mọi $x \in \left(1; \dfrac{3}{2}\right)$.
Quy nạp cho ta $1 < x_n < \dfrac{3}{2}$ và $x_{n + 1} = f(x_n),\ \forall n \in \mathbb{N}^*$. Lại có $|f'(x)| < \dfrac{1}{2}$ trên $\left(1; \dfrac{3}{2}\right)$.
Theo định lí Lagrange, tồn tại $c \in \left(1; \dfrac{3}{2}\right)$ sao cho:
$$|x_{n + 1} - \sqrt{2}| = |f(x_n) - f(\sqrt{2})| = |f'(c)||x_n - \sqrt{2}| \le \frac{1}{2}|x_n - \sqrt{2}|,\quad \forall n \in \mathbb{N}^*.$$
Quy nạp suy ra $|x_n - \sqrt{2}| \le \left(\dfrac{1}{2}\right)^{n - 1}|x_1 - \sqrt{2}| \to 0$, do đó $\lim\limits_{n \to +\infty} x_n = \sqrt{2}$.

### 6. Phương pháp 6: Phương pháp "min, max"

**Bài toán 12.** *Cho dãy số $(x_n)\ (n \ge 0)$ thỏa mãn $x_0 > 0,\ x_1 > 0$ và $x_{n + 1} = \sqrt{x_n} + \sqrt{x_{n - 1} }\ (n \ge 1)$. Chứng minh $(x_n)$ hội tụ và tìm $\lim\limits_{n \to +\infty} x_n$.*

**Lời giải.** Xây dựng hai dãy $(a_n)$ và $(b_n)$ như sau:
$$a_0 = \min\{x_0, x_1, 4\},\quad a_n = 2\sqrt{a_{n - 1} }\ (n \ge 1); \qquad b_0 = \max\{x_0, x_1, 4\},\quad b_n = 2\sqrt{b_{n - 1} }\ (n \ge 1).$$
Dễ thấy $a_n \le a_{n + 1} \le 4$ và $4 \le b_{n + 1} \le b_n$ với mọi $n \in \mathbb{N}$. Ta chứng minh quy nạp $a_n \le \min(x_{2n}, x_{2n + 1}),\ \forall n \in \mathbb{N}$.
Với $n = 0$ đúng. Giả sử $a_k \le x_{2k}$ và $a_k \le x_{2k + 1}$, khi đó:
$$x_{2k + 2} = \sqrt{x_{2k + 1} } + \sqrt{x_{2k} } \ge 2\sqrt{a_k} = a_{k + 1}, \qquad x_{2k + 3} = \sqrt{x_{2k + 2} } + \sqrt{x_{2k + 1} } \ge \sqrt{a_{k + 1} } + \sqrt{a_k} \ge 2\sqrt{a_k} = a_{k + 1}.$$
Tương tự $b_n \ge \max(x_{2n}, x_{2n + 1}),\ \forall n \in \mathbb{N}$. Do đó $a_n \le x_{2n} \le b_n$ và $a_n \le x_{2n + 1} \le b_n,\ \forall n \in \mathbb{N}$.
Mặt khác dễ dàng chứng minh $\lim\limits_{n \to +\infty} a_n = \lim\limits_{n \to +\infty} b_n = 4$. Vậy $\lim\limits_{n \to +\infty} x_{2n} = \lim\limits_{n \to +\infty} x_{2n + 1} = 4 \Rightarrow \lim\limits_{n \to +\infty} x_n = 4$.

### 7. Phương pháp 7: Sử dụng định lí Stolz

**Định lí Stolz về giới hạn của dãy số.** *Cho hai dãy số $(x_n), (y_n)\ (n \in \mathbb{N}^*)$ thỏa mãn đồng thời:*
i) $\lim\limits_{n \to +\infty} y_n = +\infty$;
ii) $y_{n + 1} > y_n > 0,\ \forall n \in \mathbb{N}^*$;
iii) $\lim\limits_{n \to +\infty} \dfrac{x_{n + 1} - x_n}{y_{n + 1} - y_n} = a \in \mathbb{R}$.
*Khi đó $\lim\limits_{n \to +\infty} \dfrac{x_n}{y_n} = a$.*

**Chứng minh.** Với mọi $\varepsilon > 0$, theo (iii) tồn tại $n_0 \in \mathbb{N}^*$ sao cho với mọi $k \ge n_0$:
$$(y_{k + 1} - y_k)\left(a - \frac{\varepsilon}{2}\right) < x_{k + 1} - x_k < \left(a + \frac{\varepsilon}{2}\right)(y_{k + 1} - y_k).$$
Cộng các bất đẳng thức này từ $k = n_0$ đến $n - 1$ (với $n \ge n_0 + 1$) rồi chia hai vế cho $y_n > 0$:
$$\left(a - \frac{\varepsilon}{2}\right)\left(1 - \frac{y_{n_0} }{y_n}\right) + \frac{x_{n_0} }{y_n} < \frac{x_n}{y_n} < \left(a + \frac{\varepsilon}{2}\right)\left(1 - \frac{y_{n_0} }{y_n}\right) + \frac{x_{n_0} }{y_n}.$$
Do $\lim\limits_{n \to +\infty} y_n = +\infty$, vế trái tiến tới $a - \dfrac{\varepsilon}{2}$ và vế phải tiến tới $a + \dfrac{\varepsilon}{2}$. Suy ra tồn tại $n_1, n_2 \in \mathbb{N}^*$ sao cho với mọi $n \ge n_3 = \max\{n_0 + 1, n_1, n_2\}$ ta có $a - \varepsilon < \dfrac{x_n}{y_n} < a + \varepsilon$, tức là $\left|\dfrac{x_n}{y_n} - a\right| < \varepsilon$. Vậy $\lim\limits_{n \to +\infty} \dfrac{x_n}{y_n} = a$.

Sử dụng định lí Stolz chúng ta có thể giải được bài toán sau:

**Bài toán 13.** *Cho dãy số $(x_n)\ (n \in \mathbb{N}^*)$ được xác định bởi $x_1 = \dfrac{1}{2}$ và $x_{n + 1} = x_n - x_n^2,\ \forall n \ge 1$. Chứng minh rằng $\lim\limits_{n \to +\infty} (nx_n) = 1$.*

*(Kỳ sau đăng tiếp)*
