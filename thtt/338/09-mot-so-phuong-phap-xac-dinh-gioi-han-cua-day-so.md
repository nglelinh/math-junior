---
layout: thtt_article
title: "Một số phương pháp xác định giới hạn của dãy số"
slug: "09-mot-so-phuong-phap-xac-dinh-gioi-han-cua-day-so"
section: "Phương pháp giải toán"
author: "Nguyễn Lâm Tuyền (SV ĐKTĐ 1, K47, ĐHBK Hà Nội)"
issue: 338
month: "08"
year: 2005
magazine_pages: "11–13"
pages: "11–13"
lang: vi
permalink: /thtt/338/09-mot-so-phuong-phap-xac-dinh-gioi-han-cua-day-so/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/338/photos/banner-phuong-phap.webp' | relative_url }}" alt="Chuyên mục Phương pháp giải toán">
</figure>

Dãy số là một chủ đề quan trọng trong chương trình toán phổ thông, đặc biệt là trong các kì thi học sinh giỏi toán. Bài viết này giới thiệu một số phương pháp hiệu quả để tìm giới hạn của dãy số — ngoài những cách quen thuộc như dùng định nghĩa giới hạn, định nghĩa tích phân, định nghĩa đạo hàm hay chứng minh dãy đơn điệu bị chặn rồi giải phương trình truy hồi. Sau mỗi phương pháp đều có thí dụ áp dụng minh họa.

### 1. Phương pháp dùng định lí Lagrange

Trước hết xin nhắc lại:

**Định lí Lagrange.** *Giả sử hàm số $f(x)$ xác định và có đạo hàm trên đoạn $[a, b]$, khi đó tồn tại một điểm $c \in (a; b)$ sao cho $f'(c)\cdot(a - b) = f(a) - f(b)$.*

Từ đó có hệ quả sau:

**Hệ quả.** *Giả sử hàm số $f(x)$ xác định và có đạo hàm trên miền xác định $D$, thỏa mãn điều kiện $|f'(x)| \le c < 1$ với $c$ là hằng số và phương trình $f(x) = x$ có nghiệm duy nhất $\beta$ thuộc $D$, khi đó dãy số $(x_n)$ ($n = 0, 1, 2, \ldots$), xác định bởi $x_0$ thuộc $D$ và $x_{n+1} = f(x_n)$, có giới hạn là $\beta$ khi $n$ dần tới vô hạn.*

**Chứng minh.** Giả sử $|f'(x)| \le c < 1$. Theo định lí Lagrange, với mỗi $n$ đủ lớn, tồn tại $c_n$ nằm giữa $x_n$ và $\beta$ sao cho $f(x_n) - f(\beta) = (x_n - \beta)\cdot f'(c_n)$, suy ra

$$|x_{n+1} - \beta| = |x_n - \beta|\cdot |f'(c_n)| \le |x_n - \beta|\cdot c.$$

Từ đó $0 \le |x_n - \beta| \le |x_{n-1} - \beta|\cdot c \le \cdots \le |x_0 - \beta|\cdot c^n$. Do $\lim\limits_{n \to +\infty} c^n = 0$ nên $\lim\limits_{n \to +\infty} x_n = \beta$ (đpcm).

Cần lưu ý rằng hàm số $g(x) = f(x) - x$ có $g'(x) = f'(x) - 1 < 0$ nên sự tồn tại của $\beta$ là duy nhất.

**Thí dụ 1.** *Cho số thực $c > 2$. Dãy số $(x_n)$, ($n = 0, 1, 2, \ldots$) được xác định theo cách sau:*

$$x_0 = \sqrt{c}, \quad x_{n+1} = \sqrt{c - \sqrt{c + x_n}} \quad (n = 0, 1, 2, \ldots)$$

*nếu các biểu thức dưới căn là không âm. Chứng minh rằng dãy $(x_n)$ được xác định với mọi giá trị $n$ và tồn tại $\lim\limits_{n \to +\infty} x_n$.*

*(Thi HSG Toán Quốc gia THPT bảng B, 1999 – 2000)*

**Lời giải.**
- Ta chứng minh $(x_n)$ xác định với mọi $n$ bằng quy nạp:

  Từ giả thiết $c > 2 \Rightarrow c - \sqrt{c + x_0} = c - \sqrt{c + \sqrt{c}} > c - \sqrt{2c} > 0 \Rightarrow x_1$ được xác định.

  Giả sử $x_k$ ($k \ge 1$) đã được xác định. Khi đó $0 < x_k < \sqrt{c} < c \Rightarrow c - \sqrt{c + x_k} > c - \sqrt{2c} > 0 \Rightarrow x_{k+1}$ được xác định $\Rightarrow$ đpcm.

- Ta có $0 \le x_n \le \sqrt{c}$, $\forall n$.

  Xét hàm số $f(x) = \sqrt{c - \sqrt{c + x}}$ trên $[0; \sqrt{c}]$. Ta có:

  $$f'(x) = \frac{-1}{4\sqrt{c - \sqrt{c + x}}\cdot \sqrt{c + x}}.$$

  Chú ý: $c > 2$

  $$\Rightarrow c(c - 2) + \frac{3}{4}\sqrt{c}\left(\sqrt{c} - \frac{4}{3}\right) + \frac{1}{64} > 0$$

  $$\Rightarrow \left(c - \frac{1}{8}\right)^2 > c + \sqrt{c} \Rightarrow c - \sqrt{c + \sqrt{c}} > \frac{1}{8}.$$

  Vậy $4\sqrt{c - \sqrt{c + x}}\cdot \sqrt{c + x} > 4\cdot\sqrt{c - \sqrt{c + \sqrt{c}}}\cdot\sqrt{c} > 4\sqrt{\dfrac{1}{8}}\cdot\sqrt{2} = 2 \Rightarrow |f'(x)| < \dfrac{1}{2}$.

  Xét hàm số $g(x) = f(x) - x$ trên $[0; \sqrt{c}]$. Ta có $g'(x) = f'(x) - 1 < 0$ và $g(0) > 0$, $g(\sqrt{c}) < 0 \Rightarrow$ phương trình $f(x) = x$ có nghiệm duy nhất trên $[0; \sqrt{c}]$. Gọi nghiệm đó là $\alpha$, khi đó theo hệ quả trên ta có $\lim\limits_{n \to +\infty} x_n = \alpha$ (đpcm).

### 2. Phương pháp sử dụng định lí Stolz – Cesaro

**Định lí Stolz.** *Cho các dãy số $(x_n)$ và $(y_n)$ với $n = 1, 2, 3, \ldots$ Giả sử rằng $(y_n)$ là dãy dương tăng, $\lim\limits_{n \to +\infty} y_n = +\infty$ và $\lim\limits_{n \to +\infty} \dfrac{x_{n+1} - x_n}{y_{n+1} - y_n} = L$, khi đó ta cũng có $\lim\limits_{n \to +\infty} \dfrac{x_n}{y_n} = L$.*

**Chứng minh.** Từ định nghĩa giới hạn và giả thiết $\lim\limits_{n \to +\infty} \dfrac{x_{n+1} - x_n}{y_{n+1} - y_n} = L$, suy ra với mỗi $\varepsilon > 0$ bất kì tồn tại số tự nhiên $N_0$ sao cho với mọi $k \ge N_0$ luôn có:

$$\left|\frac{x_{k+1} - x_k}{y_{k+1} - y_k} - L\right| < \frac{\varepsilon}{2}$$

$$\Leftrightarrow -(y_{k+1} - y_k)\cdot\frac{\varepsilon}{2} < x_{k+1} - x_k - L(y_{k+1} - y_k) < (y_{k+1} - y_k)\cdot\frac{\varepsilon}{2}.$$

Cho $k = N_0, N_0 + 1, \ldots, n - 1$ rồi cộng theo từng vế các BĐT đó ta được:

$$-(y_n - y_{N_0})\cdot\frac{\varepsilon}{2} < x_n - x_{N_0} - L(y_n - y_{N_0}) < (y_n - y_{N_0})\cdot\frac{\varepsilon}{2}$$

$$\Rightarrow -\frac{\varepsilon}{2} < \frac{x_n}{y_n} - L - z_n < \frac{\varepsilon}{2} \tag{1}$$

trong đó $z_n = \dfrac{x_{N_0} - L\cdot y_{N_0}}{y_n}$.

Vì $\lim\limits_{n \to +\infty} y_n = +\infty$ nên $\lim\limits_{n \to +\infty} z_n = 0 \Rightarrow$ tồn tại số tự nhiên $M_0$ sao cho với mọi $n > M_0$ thì:

$$-\frac{\varepsilon}{2} < z_n < \frac{\varepsilon}{2} \tag{2}$$

Từ (1) và (2) suy ra với mọi $n \ge \max\{N_0, M_0\}$ luôn có: $-\varepsilon < \dfrac{x_n}{y_n} - L < \varepsilon$

$$\Leftrightarrow \left|\frac{x_n}{y_n} - L\right| < \varepsilon \Leftrightarrow \lim_{n \to +\infty} \frac{x_n}{y_n} = L \text{ (đpcm)}.$$

Trường hợp đặc biệt, với $x_n = v_1 + v_2 + \cdots + v_n$ và $y_n = n$, ta có định lí:

**Định lí Cesaro về trung bình của một dãy số.** *Cho dãy $(v_n)$ ($n = 1, 2, \ldots$). Đặt $w_n = \dfrac{v_1 + v_2 + \cdots + v_n}{n}$. Khi đó, nếu dãy $(v_n)$ hội tụ đến $L$ khi $n$ tăng lên vô hạn thì dãy $(w_n)$ cũng hội tụ đến $L$ khi $n$ tăng lên vô hạn.*

*Lưu ý.* Định lí Cesaro có thể chứng minh trực tiếp bằng định nghĩa như sau:

**Chứng minh.** Do $(v_n)$ hội tụ đến $L$ nên với mỗi $\varepsilon > 0$ bất kì, tồn tại số tự nhiên $N_0$ sao cho với mọi $n \ge N_0$ ta có $|v_n - L| < \varepsilon$.

Xét hiệu:

$$w_n - L = \frac{(v_1 + v_2 + \cdots + v_{N_0}) + (v_{N_0 + 1} + \cdots + v_n) - n\cdot L}{n} = \frac{v_1 + v_2 + \cdots + v_{N_0} - N_0 L}{n} + \frac{(v_{N_0 + 1} - L) + \cdots + (v_n - L)}{n}.$$

Nhận thấy rằng $\lim\limits_{n \to +\infty} \left(\dfrac{v_1 + v_2 + \cdots + v_{N_0} - N_0 L}{n}\right) = 0$; còn

$$\left|\frac{(v_{N_0 + 1} - L) + \cdots + (v_n - L)}{n}\right| \le \frac{(n - N_0)\varepsilon}{n} < \varepsilon,$$

suy ra $\lim\limits_{n \to +\infty} \dfrac{(v_{N_0 + 1} - L) + \cdots + (v_n - L)}{n} = 0$.

Do đó $\lim\limits_{n \to +\infty} (w_n - L) = 0$ hay $\lim\limits_{n \to +\infty} w_n = L$.

**Thí dụ 2.** *Cho dãy số $(T_n)$ với $n = 1, 2, \ldots$ được xác định bởi $T_1 > 0$ cho trước và thỏa mãn điều kiện: $T_{n+1} = T_n + \dfrac{1}{\sqrt{T_n}}$, với mọi $n = 1, 2, \ldots$ Chứng minh rằng dãy số $U_n = \dfrac{T_n^{3/2}}{n}$ với $n = 1, 2, \ldots$ có giới hạn hữu hạn khi $n$ tăng lên vô hạn và tìm giới hạn đó.*

**Lời giải.**
- Trước hết ta chứng minh $\lim\limits_{n \to +\infty} T_n = +\infty$.

  Giả sử ngược lại, dãy $(T_n)$ bị chặn. Khi đó, do $(T_n)$ là dãy dương, tăng nên tồn tại $\lim\limits_{n \to +\infty} T_n = \beta$ hữu hạn, từ đó $\beta = \beta + \dfrac{1}{\sqrt{\beta}}$, vô lí.

- Tiếp theo, xét dãy $v_n = T_{n+1}^{3/2} - T_n^{3/2}$ với $n = 1, 2, \ldots$

  Ta sẽ chứng minh $\lim\limits_{n \to +\infty} v_n = \dfrac{3}{2}$. Thật vậy, đặt $x_n = \dfrac{1}{T_n^{3/2}}$. Có:

  $$v_n = \left(T_n + \frac{1}{\sqrt{T_n}}\right)^{3/2} - T_n^{3/2} = \left(\frac{x_n + 1}{x_n \sqrt{T_n}}\right)^{3/2} - T_n^{3/2}$$

  $$= \frac{(1 + x_n)^{3/2} - 1}{x_n} = \frac{(1 + x_n)^3 - 1}{x_n\left[(1 + x_n)^{3/2} + 1\right]} = \frac{x_n^2 + 3x_n + 3}{(1 + x_n)^{3/2} + 1}.$$

  Vì $\lim\limits_{n \to +\infty} T_n = +\infty$ nên $\lim\limits_{n \to +\infty} x_n = 0$

  $$\Rightarrow \lim_{n \to +\infty} v_n = \lim_{n \to +\infty} \frac{x_n^2 + 3x_n + 3}{(1 + x_n)^{3/2} + 1} = \frac{3}{2}.$$

- Cuối cùng, áp dụng định lí Cesaro với $v_n = T_{n+1}^{3/2} - T_n^{3/2}$ ta được:

  $$\lim_{n \to +\infty} w_n = \lim_{n \to +\infty} \frac{T_{n+1}^{3/2} - T_1^{3/2}}{n} = \frac{3}{2} \Rightarrow \lim_{n \to +\infty} \frac{T_n^{3/2}}{n} = \frac{3}{2}.$$

---

### BÀI TẬP

**Bài 1.** Giả sử $0 < \alpha < \dfrac{\pi}{2}$. Xét dãy số $(u_n)$ ($n = 1, 2, 3, \ldots$) được xác định bởi: $u_1 > 0$ và

$$u_{n+1} = u_n \sin^2 \alpha + \frac{2002 \cdot \cos^2 \alpha}{u_n^{\tan^2 \alpha}}$$

với $n = 1, 2, 3, \ldots$ Chứng minh rằng dãy số $(u_n)$ có giới hạn khi $n$ tăng lên vô hạn và tìm giới hạn đó. *(Bài T7/296 – THTT 2/2002)*

**Bài 2.** Dãy số $(x_n)$ với $n = 1, 2, \ldots$ được xác định bởi $x_1 \in \mathbb{R}$ và $x_{n+1} = \dfrac{2}{3}\arctan \dfrac{x_n^2}{\sqrt{3}} - \left(1 + \dfrac{\pi}{9}\right)$, với $n = 1, 2, 3, \ldots$ Chứng minh rằng dãy số này có giới hạn hữu hạn khi $n$ tăng lên vô hạn. Tìm giới hạn đó.

**Bài 3.** Dãy số $(y_n)$ với $n = 1, 2, \ldots$ có $y_1$ tùy ý, thỏa mãn $y_{n+1} = \dfrac{\sqrt{1 + y_n^2}}{3} - \ln \sqrt{y_n + \sqrt{y_n^2 + 1}}$ với $n = 1, 2, \ldots$ Chứng minh rằng tồn tại $\lim\limits_{n \to +\infty} y_n$.

**Bài 4.** Cho dãy số $(z_n)$ với $n = 1, 2, \ldots$ thỏa mãn:

$$16z_{n+1} = 6\cos z_n + 3\cos 2z_n + 2\cos 3z_n - 3(8\pi - 1)$$

với mọi $n = 1, 2, \ldots$ Tìm $\lim\limits_{n \to +\infty} z_n$.

**Bài 5.** Cho số thực $a$ không thuộc $\left(-\dfrac{1}{2}; 0\right)$ và số thực $b$ tùy ý. Dãy số $(x_n)$ với $n = 1, 2, \ldots$ được xác định như sau: $x_1 = b$,

$$x_{n+1} = \frac{a}{3}\cdot \ln(x_n^2 + a^2) - a^2, \quad \text{với mọi } n = 1, 2, \ldots$$

Chứng minh rằng dãy số $(x_n)$ có giới hạn hữu hạn khi $n \to +\infty$.

**Bài 6.** Cho $a > -1$. Lập dãy số $(v_n)$ với $n = 1, 2, \ldots$ như sau: $v_1 = a$, $v_{n+1} = \dfrac{n\cdot v_n^3 + 1}{v_n^2 \cdot \sqrt[3]{n^3 + n^2}}$ với $n = 1, 2, \ldots$ Tìm $\lim\limits_{n \to +\infty} \sqrt[n]{C_{2n}^n}\cdot v_n$, trong đó $C_n^k$ là số tổ hợp chập $k$ của $n$ phần tử. *(ĐS: $4\sqrt[3]{3}$.)*
