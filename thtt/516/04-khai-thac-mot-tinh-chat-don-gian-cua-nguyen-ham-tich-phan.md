---
layout: thtt_article
title: "Khai thác một tính chất đơn giản của nguyên hàm, tích phân"
slug: "04-khai-thac-mot-tinh-chat-don-gian-cua-nguyen-ham-tich-phan"
section: "Chuẩn bị cho kỳ thi THPT Quốc gia"
author: "Lê Thế Thông (GV THPT Lê Quảng Chí, Kỳ Anh, Hà Tĩnh)"
issue: 516
month: 6
year: 2020
magazine_pages: "9–15"
lang: vi
permalink: /thtt/516/04-khai-thac-mot-tinh-chat-don-gian-cua-nguyen-ham-tich-phan/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/516/photos/sec-thptqg.webp' | relative_url }}" alt="Chuyên mục Chuẩn bị cho kỳ thi THPT Quốc gia">
</figure>

Nguyên hàm, tích phân có một tính chất rất đơn giản, song khi ta kết hợp tính chất này với các quy tắc tính đạo hàm, bất đẳng thức, phép đổi biến thì thu được các bài toán khá thú vị mà không hề đơn giản. Trong bài viết này, chúng tôi xây dựng các bài toán đó nhằm giúp độc giả hiểu sâu hơn về nguyên hàm, tích phân. Trước hết ta nhắc lại tính chất.

## I. TÍNH CHẤT

Cho hàm số $y = f(x)$ có đạo hàm, liên tục trên $[a; b]$, khi đó ta có: $\displaystyle \int f'(x)\,dx = f(x) + C$.

Từ đó suy ra: $\displaystyle \int_a^b f'(x)\,dx = f(b) - f(a)$.

*Chứng minh.* Tính chất được suy ra trực tiếp từ định nghĩa.

## II. XÂY DỰNG MỘT SỐ BÀI TOÁN

**Bài toán 1.** *Cho hàm số $y = f(x)$ có đạo hàm, liên tục trên khoảng $K$. Biết $f(x_i) = a$ và $u(x) \cdot f'(x) + u'(x) f(x) = h(x)$. Tính $f(x_j)$ với $x_i, x_j \in K$.*

**Thí dụ 1.** *(Trích đề thi thử THPT chuyên Lê Khiết, Quảng Ngãi lần 2, năm 2018)* *Cho hàm số $y = f(x)$ có đạo hàm, liên tục trên $\mathbb{R}$. Biết $f(0) = -1$ và $f'(x) - f(x) = x^2 e^x + 1$. Tính $f(3)$.*

A. $6e^3 + 3$ &nbsp;&nbsp;&nbsp;&nbsp; B. $6e^2 + 2$ &nbsp;&nbsp;&nbsp;&nbsp; C. $3e^2 - 1$ &nbsp;&nbsp;&nbsp;&nbsp; D. $9e^3 - 1$.

*Lời giải.* Ta có:

$$f'(x) - f(x) = x^2 e^x + 1 \Leftrightarrow e^{-x} f'(x) - e^{-x} f(x) = x^2 + e^{-x} \Leftrightarrow \left[e^{-x} \cdot f(x)\right]' = x^2 + e^{-x}.$$

Lấy nguyên hàm hai vế ta được: $e^{-x} \cdot f(x) = \dfrac{1}{3}x^3 - e^{-x} + C$.

Vì $f(0) = -1$ nên $C = 0$. Suy ra: $f(x) = \dfrac{1}{3}x^3 e^x - 1$. Do đó $f(3) = 9e^3 - 1$. **Chọn D.**

*Nhận xét.* Ở lời giải trên thay vì lấy nguyên hàm hai vế ta có thể lấy tích phân từ $0$ đến $3$.

**Bài toán tổng quát.** *Cho hàm số $y = f(x)$ có đạo hàm, liên tục trên $K$. Biết $f(x_i) = a$ và $m(x) f'(x) + n(x) f(x) = h(x)$. Tính $f(x_j)$ với $x_i, x_j \in K$.*

*Nhận xét.* Dự đoán giả thiết có dạng $(u \cdot f)' = u \cdot f' + u' \cdot f$, ta cần thêm bớt một lượng phù hợp để xuất hiện đạo hàm tích. Để tìm lượng đó ta xét $\dfrac{u'(x)}{u(x)} = \dfrac{n(x)}{m(x)}$. Lấy nguyên hàm hai vế ta được $\displaystyle \int \frac{u'(x)}{u(x)}\,dx = \int \frac{n(x)}{m(x)}\,dx \Rightarrow u(x) = e^{\int \frac{n(x)}{m(x)}\,dx}$. Khi đó cần nhân vào hai vế với $\dfrac{u(x)}{m(x)}$.

**Bài toán 2.** *Cho hàm số $y = f(x)$ có đạo hàm đến cấp hai, liên tục trên $K$. Biết $f(x_i) = a$ và $n f^{n-1}(x) \cdot [f'(x)]^2 + f^n(x) f''(x) = g(x)$ ($n \in \mathbb{N}^*$). Tính $f^{n+1}(x_j)$ với $x_i, x_j \in K$.*

**Thí dụ 2.** *Cho hàm số $y = f(x)$ liên tục trên $\mathbb{R}$, có đạo hàm đến cấp hai trên $\mathbb{R}$ và thỏa mãn $f^3(x)\left[4(f'(x))^2 + f(x) \cdot f''(x)\right] = e^x, \forall x \in \mathbb{R}$, biết $f(0) = 0$. Khi đó tích phân $\displaystyle \int_0^{5\ln 2} f^5(x)\,dx$ bằng*

A. $5\left(31 - \dfrac{25\ln^2 2}{2} - 5\ln 2\right)$ &nbsp;&nbsp;&nbsp;&nbsp; B. $\dfrac{1}{5}\left(31 - \dfrac{355\ln 2}{2}\right)$
C. $\dfrac{1}{5}\left(31 - \dfrac{25\ln^2 2}{2} - 5\ln 2\right)$ &nbsp;&nbsp;&nbsp;&nbsp; D. $5\left(31 - \dfrac{355\ln 2}{2}\right)$.

*Lời giải.* Ta có:

$$f^3(x)\left[4(f'(x))^2 + f(x) \cdot f''(x)\right] = e^x \Leftrightarrow 4f^3(x)(f'(x))^2 + f^4(x) \cdot f''(x) = e^x \Leftrightarrow \left[f^4(x) \cdot f'(x)\right]' = e^x.$$

Lấy nguyên hàm hai vế ta được $f^4(x) \cdot f'(x) = e^x + C_1$. Vì $f(0) = 0$ nên $C_1 = -1$.

Suy ra: $f^4(x) \cdot f'(x) = e^x - 1 \Leftrightarrow f^5(x) = 5(e^x - x + C_2)$.

Vì $f(0) = 0$ nên $C_2 = -1$. Do đó $f^5(x) = 5(e^x - x - 1)$. Vậy

$$\int_0^{5\ln 2} f^5(x)\,dx = 5\left(31 - \frac{25\ln^2 2}{2} - 5\ln 2\right).$$

**Chọn A.**

**Bài toán 3.** *Cho hàm số $y = f(x)$ có đạo hàm, liên tục trên $K$, $f(x) \ne 0, \forall x \in K$. Biết $f(x_i) = a$ và $m(x) f'(x) + n(x)[f(x)]^2 = 0$. Tính $f(x_j)$ với $x_i, x_j \in K$.*

**Thí dụ 3.** *(Trích đề thi thử của Sở GD&ĐT Nam Định lần 2, năm 2018)* *Cho hàm số $f(x)$ có đạo hàm liên tục trên $(0; +\infty)$. Biết $f'(x) + (2x + 4) f^2(x) = 0$, $f(x) > 0, \forall x > 0$, $f(2) = \dfrac{1}{15}$. Tính $f(1) + f(2) + f(3)$.*

A. $\dfrac{7}{15}$ &nbsp;&nbsp;&nbsp;&nbsp; B. $\dfrac{11}{15}$ &nbsp;&nbsp;&nbsp;&nbsp; C. $\dfrac{11}{30}$ &nbsp;&nbsp;&nbsp;&nbsp; D. $\dfrac{7}{30}$.

*Lời giải.* Ta có:

$$f'(x) + (2x + 4)f^2(x) = 0 \Leftrightarrow -\frac{f'(x)}{f^2(x)} = 2x + 4 \Leftrightarrow \left(\frac{1}{f(x)}\right)' = 2x + 4.$$

Lấy nguyên hàm hai vế ta được $\dfrac{1}{f(x)} = x^2 + 4x + C$. Vì $f(2) = \dfrac{1}{15}$ nên ta có $C = 3$. Suy ra $f(x) = \dfrac{1}{x^2 + 4x + 3}$. **Chọn D.**

**Thí dụ 4.** *(Trích đề thi thử THPT Đặng Thúc Hứa, Nghệ An năm 2018)* *Cho hàm số $f(x)$ có đạo hàm xác định, liên tục trên đoạn $[0; 1]$ đồng thời thỏa mãn các điều kiện $f'(0) = -1$ và $[f'(x)]^2 = f''(x)$. Đặt $T = f(1) - f(0)$, hãy chọn khẳng định đúng.*

A. $-2 \le T < -1$ &nbsp;&nbsp;&nbsp;&nbsp; B. $-1 \le T < 0$ &nbsp;&nbsp;&nbsp;&nbsp; C. $0 \le T < 1$ &nbsp;&nbsp;&nbsp;&nbsp; D. $1 \le T < 2$.

*Lời giải.* Ta có: $[f'(x)]^2 = f''(x) \Leftrightarrow -\dfrac{f''(x)}{[f'(x)]^2} = -1 \Leftrightarrow \left(\dfrac{1}{f'(x)}\right)' = -1$.

Lấy nguyên hàm hai vế ta được $\dfrac{1}{f'(x)} = -x + C$. Vì $f'(0) = -1$ nên $C = -1$. Suy ra $f'(x) = \dfrac{1}{-x - 1}$. Vậy

$$T = f(1) - f(0) = \int_0^1 f'(x)\,dx = \int_0^1 \frac{1}{-x - 1}\,dx = -\ln 2 \approx -0{,}69.$$

**Chọn B.**

**Bài toán 4.** *Cho hàm số $y = f(x)$ có đạo hàm đến cấp hai, liên tục trên $K$, $f(x) \ne 0, \forall x \in K$. Biết $f(x_i) = a$ và $f''(x) \cdot f(x) - n[f'(x)]^2 - g(x)[f(x)]^{n+1} = 0$ ($n \in \mathbb{N}^*$). Tính $f(x_j)$ nếu $n = 1$, tính $f^{n-1}(x_j)$ nếu $n \ge 2$ với $x_i, x_j \in K$.*

**Thí dụ 5.** *(Trích đề thi thử Sở GD&ĐT Hà Tĩnh, năm 2018)* *Cho hàm số $y = f(x)$ đồng biến, có đạo hàm đến cấp hai trên đoạn $[0; 2]$ và thỏa mãn $[f(x)]^2 - f(x) \cdot f''(x) + [f'(x)]^2 = 0$. Biết $f(0) = 1, f(2) = e^6$. Khi đó $f(1)$ bằng*

A. $e^{\frac{3}{2}}$ &nbsp;&nbsp;&nbsp;&nbsp; B. $e^3$ &nbsp;&nbsp;&nbsp;&nbsp; C. $e^{\frac{5}{2}}$ &nbsp;&nbsp;&nbsp;&nbsp; D. $e^2$.

*Lời giải.* Ta có $y = f(x)$ đồng biến trên đoạn $[0; 2]$ suy ra $f(x) \ge f(0) = 1 > 0, \forall x \in [0; 2]$. Do đó

$$[f(x)]^2 - f(x) \cdot f''(x) + [f'(x)]^2 = 0 \Leftrightarrow \frac{f(x) \cdot f''(x) - [f'(x)]^2}{[f(x)]^2} = 1 \Leftrightarrow \left(\frac{f'(x)}{f(x)}\right)' = 1.$$

Lấy nguyên hàm hai vế ta được $\dfrac{f'(x)}{f(x)} = x + C_1 \Leftrightarrow \ln|f(x)| = \dfrac{1}{2}x^2 + C_1 x + C_2 \Leftrightarrow f(x) = e^{\frac{1}{2}x^2 + C_1 x + C_2}$.

Vì $f(0) = 1, f(2) = e^6$ nên ta có hệ: $\begin{cases} 2 + 2C_1 + C_2 = 6 \\ C_2 = 0 \end{cases} \Leftrightarrow \begin{cases} C_1 = 2 \\ C_2 = 0 \end{cases}$.

Suy ra $f(x) = e^{\frac{1}{2}x^2 + 2x}$. Vậy $f(1) = e^{\frac{5}{2}}$. **Chọn C.**

**Thí dụ 6.** *Cho hàm số $y = f(x)$ nhận giá trị dương trên $[0; +\infty)$ có đạo hàm liên tục đến cấp hai trên $[0; +\infty)$ và thỏa mãn*

$$\begin{cases} f'(0) = 0; f(0) = 1 \\ f''(x)f(x) - 2[f'(x)]^2 + x f^3(x) = 0 \end{cases}, \quad \forall x \in [0; +\infty).$$

*Tính $f(1)$.*

A. $\dfrac{2}{3}$ &nbsp;&nbsp;&nbsp;&nbsp; B. $\dfrac{3}{2}$ &nbsp;&nbsp;&nbsp;&nbsp; C. $\dfrac{6}{7}$ &nbsp;&nbsp;&nbsp;&nbsp; D. $f(2)$.

*Lời giải.* Ta có:

$$f''(x)f(x) - 2[f'(x)]^2 + x f^3(x) = 0 \Leftrightarrow \frac{f''(x) \cdot f(x) - 2[f'(x)]^2}{[f(x)]^3} = -x$$

$$\Leftrightarrow \frac{f''(x) \cdot f^2(x) - 2f(x)[f'(x)]^2}{[f(x)]^4} = -x \Leftrightarrow \left(\frac{f'(x)}{f^2(x)}\right)' = -x.$$

Lấy nguyên hàm hai vế ta được: $\dfrac{f'(x)}{f^2(x)} = -\dfrac{x^2}{2} + C_1$. Vì $f'(0) = 0, f(0) = 1$ nên $C_1 = 0$.

Do đó $\dfrac{f'(x)}{f^2(x)} = -\dfrac{x^2}{2} \Leftrightarrow \dfrac{1}{f(x)} = \dfrac{x^3}{6} + C_2$. Vì $f(0) = 1 \Rightarrow C_2 = 1$. Vậy $f(1) = \dfrac{6}{7}$. **Chọn C.**

**Bài toán 5.** *Cho hàm số $y = f(x)$ có đạo hàm đến cấp hai, liên tục trên $K$. Biết $f(x_i) = a$ và $f^{2n-2}[f'(x)]^2 = g(x)(A + B f^n(x))$, $A + B f^n(x) > 0, \forall x \in K, n \in \mathbb{N}^*, g(x) \ge 0, \forall x \in K$. Tính $f(x_j)$ với $x_i, x_j \in K$.*

**Thí dụ 7.** *Cho hàm số $f(x)$ có đạo hàm không âm trên $[0; 1]$ thỏa mãn $\dfrac{[f(x)]^2[f'(x)]^2}{e^{2x}} = 1 + [f(x)]^2$ và $f(x) > 0, \forall x \in [0; 1]$, biết $f(0) = 1$. Chọn khẳng định đúng trong các khẳng định sau.*

A. $\dfrac{5}{2} < f(1) < 3$ &nbsp;&nbsp;&nbsp;&nbsp; B. $3 < f(1) < \dfrac{7}{2}$ &nbsp;&nbsp;&nbsp;&nbsp; C. $2 < f(1) < \dfrac{5}{2}$ &nbsp;&nbsp;&nbsp;&nbsp; D. $\dfrac{3}{2} < f(1) < 2$.

*Lời giải.* Vì $f(x) > 0, f'(x) \ge 0, \forall x \in [0; 1]$ nên ta có:

$$\frac{[f(x)]^2[f'(x)]^2}{e^{2x}} = 1 + [f(x)]^2 \Leftrightarrow \frac{f(x)f'(x)}{e^x} = \sqrt{1 + [f(x)]^2}$$

$$\Leftrightarrow \frac{2f(x)f'(x)}{2\sqrt{1 + [f(x)]^2}} = e^x \Leftrightarrow \left(\sqrt{1 + [f(x)]^2}\right)' = e^x.$$

Lấy nguyên hàm hai vế ta được: $\sqrt{1 + [f(x)]^2} = e^x + C$.

Vì $f(0) = 1$ nên $C = \sqrt{2} - 1 \Rightarrow f(1) \approx 2{,}9$. **Chọn A.**

**Bài toán 6.** *Cho hàm số $y = f(x)$ có đạo hàm, liên tục trên $K$. Biết $f(x_i) = a$ và $m(x) f'(x) + n(x) f(x) = 0$, $f(x) > 0, \forall x \in K$. Tính $f(x_j)$ với $x_i, x_j \in K$.*

**Thí dụ 8.** *Cho hàm số $y = f(x)$ liên tục và nhận giá trị dương trên đoạn $\left[0; \dfrac{\pi}{4}\right]$ thỏa mãn $f'(x) = \tan x \cdot f(x), \forall x \in \left[0; \dfrac{\pi}{4}\right]$, $f(0) = 1$. Khi đó $\displaystyle \int_0^{\frac{\pi}{4}} \cos x \cdot f(x)\,dx$ bằng*

A. $\dfrac{1 + \pi}{4}$ &nbsp;&nbsp;&nbsp;&nbsp; B. $\dfrac{\pi}{4}$ &nbsp;&nbsp;&nbsp;&nbsp; C. $\ln\dfrac{\pi + 1}{4}$ &nbsp;&nbsp;&nbsp;&nbsp; D. $0$.

*Lời giải.* Ta có $f'(x) = \tan x \cdot f(x) \Leftrightarrow \dfrac{f'(x)}{f(x)} = \tan x$.

Lấy nguyên hàm hai vế ta được $\ln f(x) = -\ln|\cos x| + C$. Vì $f(0) = 1$ nên $C = 0 \Rightarrow f(x) = \dfrac{1}{\cos x}$.

Vậy $\displaystyle \int_0^{\frac{\pi}{4}} \cos x \cdot f(x)\,dx = \dfrac{\pi}{4}$. **Chọn B.**

**Bài toán 7.** *Cho hàm số $y = f(x)$ có đạo hàm, liên tục trên $K$. Biết $f(x_i) = \alpha$ và $f^{n-1}(x) f'(x) a^{A + B \cdot f^n(x)} = g(x), n \in \mathbb{N}^*, 0 < a \ne 1$. Tính $f(x_j)$ với $x_i, x_j \in K$.*

**Thí dụ 9.** *Cho hàm số $y = f(x)$ có đạo hàm dương và liên tục trên $(0; +\infty)$ và thỏa mãn $f(1) = 3$, $\ln\dfrac{f'(x)}{2x} + f(x) = x^2 + 2, \forall x \in (0; +\infty)$. Tính $f(3)$.*

A. $1$ &nbsp;&nbsp;&nbsp;&nbsp; B. $11$ &nbsp;&nbsp;&nbsp;&nbsp; C. $3 + \ln 2$ &nbsp;&nbsp;&nbsp;&nbsp; D. $2 + \ln 3$.

*Lời giải.* Ta có

$$\ln\frac{f'(x)}{2x} + f(x) = x^2 + 2 \Leftrightarrow \ln\frac{f'(x)}{2x} = x^2 + 2 - f(x) \Leftrightarrow \frac{f'(x)}{2x} = e^{x^2 + 2 - f(x)} \Leftrightarrow f'(x) e^{f(x)} = 2x e^{x^2 + 2} \Leftrightarrow \left(e^{f(x)}\right)' = 2x e^{x^2 + 2}.$$

Lấy nguyên hàm hai vế ta được $e^{f(x)} = e^{x^2 + 2} + C$. Vì $f(1) = 3 \Rightarrow C = 0 \Rightarrow f(x) = x^2 + 2$. **Chọn B.**

**Thí dụ 10.** *Cho hàm số $y = f(x)$ có đạo hàm khác $0$ và liên tục đến cấp hai trên đoạn $[1; 2]$ và thỏa mãn*

$$\begin{cases} \ln 2 \cdot f'(1) = f(1) = 1 \\ f'(x) = \sqrt[3]{\dfrac{f'(x) - x f''(x)}{2^{f(x) - 1} \ln^2 2}}, \quad \forall x \in [1; 2]. \end{cases}$$

*Biết tích phân $\displaystyle \int_1^2 x f(x)\,dx = a\log_2 5 + \dfrac{b}{\ln 2} + c$, với $a, b, c \in \mathbb{Q}$, tính $T = 4a^2 + 12b^2 + 2c^2$.*

A. $56$ &nbsp;&nbsp;&nbsp;&nbsp; B. $32$ &nbsp;&nbsp;&nbsp;&nbsp; C. $45$ &nbsp;&nbsp;&nbsp;&nbsp; D. $54$.

*Lời giải.* Ta có:

$$f'(x) = \sqrt[3]{\frac{f'(x) - x f''(x)}{2^{f(x) - 1} \ln^2 2}} \Leftrightarrow [f'(x)]^3 = \frac{f'(x) - x f''(x)}{2^{f(x) - 1} \ln^2 2}$$

$$\Leftrightarrow f'(x) \cdot 2^{f(x) - 1} \ln^2 2 = \frac{f'(x) - x f''(x)}{[f'(x)]^2} \Leftrightarrow \left[2^{f(x) - 1} \ln 2\right]' = \left(\frac{x}{f'(x)}\right)' \Leftrightarrow 2^{f(x) - 1} \ln 2 = \frac{x}{f'(x)} + C_1.$$

Vì $\ln 2 \cdot f'(1) = f(1) = 1$ nên $C_1 = 0$. Suy ra:

$$2^{f(x) - 1} \ln 2 = \frac{x}{f'(x)} \Leftrightarrow f'(x) \cdot 2^{f(x) - 1} \ln 2 = x \Leftrightarrow \left[2^{f(x) - 1}\right]' = x \Leftrightarrow 2^{f(x) - 1} = \frac{1}{2}x^2 + C_2.$$

Vì $f(1) = 1$ nên $C_2 = \dfrac{1}{2}$. Suy ra:

$$2^{f(x) - 1} = \frac{1}{2}x^2 + \frac{1}{2} \Leftrightarrow f(x) = \frac{1}{\ln 2}\ln\left(\frac{1}{2}x^2 + \frac{1}{2}\right) + 1.$$

Do đó $\displaystyle \int_1^2 x f(x)\,dx = \int_1^2 x\left[\frac{1}{\ln 2}\ln\left(\frac{1}{2}x^2 + \frac{1}{2}\right) + 1\right]\,dx = \frac{5}{2}\log_2 5 - \frac{3}{2\ln 2} - 1$.

Vậy $T = 4a^2 + 12b^2 + 2c^2 = 54$. **Chọn D.**

*Nhận xét.* Nếu kết hợp tính chất trên với bất đẳng thức quen thuộc $e^x \ge x + 1, \forall x \in \mathbb{R}$ và thay $x$ bởi $f'(x)$ hoặc $f^n(x)f'(x), \dots$ ta thu được bài toán sau đây.

**Bài toán 8.** *Cho hàm số $y = f(x)$ có đạo hàm không âm, liên tục trên $[a; b]$. Biết $\displaystyle \int_a^b e^{f'(x)}\,dx \le A$, $A = \displaystyle \int_a^b [f'(x) + 1]\,dx$. Tính $f(x_i)$ với $x_i \in [a; b]$.*

**Thí dụ 11.** *Cho hàm số $y = f(x)$ đồng biến trên đoạn $[1; 3]$ và thỏa mãn $f\left(\dfrac{2}{3}\right) = e^{-3}$, $f(3) = \sqrt[3]{f(1)}$ và $\displaystyle \int_1^3 f(x) \cdot e^{\frac{x f'(x)}{f(x)}}\,dx = 2$. Khẳng định nào sau đây đúng?*

A. $f(2) \in \left(\dfrac{4}{10}; \dfrac{6}{10}\right)$ &nbsp;&nbsp;&nbsp;&nbsp; B. $f(2) \in \left(\dfrac{1}{10}; \dfrac{2}{10}\right)$
C. $f(2) \in \left(\dfrac{2}{10}; \dfrac{3}{10}\right)$ &nbsp;&nbsp;&nbsp;&nbsp; D. $f(2) \in \left(\dfrac{3}{10}; \dfrac{4}{10}\right)$.

*Lời giải.* Ta có:

$$f(x) \cdot e^{\frac{x f'(x)}{f(x)}} = e^{\ln f(x) + \frac{x f'(x)}{f(x)}} \ge \ln f(x) + \frac{x f'(x)}{f(x)} + 1.$$

Do đó

$$\int_1^3 f(x) e^{\frac{x f'(x)}{f(x)}}\,dx \ge \int_1^3 \left(\ln f(x) + \frac{x f'(x)}{f(x)} + 1\right)\,dx = \int_1^3 (x \ln f(x) + x)'\,dx = (x \ln f(x) + x)\Big|_1^3 = 2.$$

Dấu "$=$" xảy ra khi $\ln f(x) + \dfrac{x f'(x)}{f(x)} = 0 \Leftrightarrow x \ln f(x) = C$. Vì $f\left(\dfrac{2}{3}\right) = e^{-3}$ nên $C = -2$.

Suy ra $f(x) = e^{-\frac{2}{x}}$. Do đó $f(2) = \dfrac{1}{e}$. **Chọn D.**

*Nhận xét.* Bằng việc thay hàm số $f(x)$ trong các bài toán được xây dựng ở trên bởi hàm tích hợp giữa $x$ và $f(x)$ hay $f(x)$ và $g(x), \dots$ ta thu được các bài toán phức tạp hơn mà việc giải chúng được thực hiện bằng phép đổi biến để đưa về các bài toán gốc. Sau đây là một ví dụ.

**Thí dụ 12.** *(Trích đề thi thử trường THPT chuyên Lam Sơn, Thanh Hóa lần 3, năm 2018)* *Cho hàm số $y = f(x)$ xác định và liên tục trên $\mathbb{R} \setminus \{0\}$ thỏa mãn*

$$x^2 f^2(x) + (2x - 1)f(x) = x f'(x) - 1, \quad \forall x \in \mathbb{R} \setminus \{0\}$$

*và $f(1) = -2$. Tính $\displaystyle \int_1^2 f(x)\,dx$.*

A. $-\dfrac{1}{2} - \ln 2$ &nbsp;&nbsp;&nbsp;&nbsp; B. $-\dfrac{3}{2} - \ln 2$ &nbsp;&nbsp;&nbsp;&nbsp; C. $-1 - \dfrac{\ln 2}{2}$ &nbsp;&nbsp;&nbsp;&nbsp; D. $-\dfrac{3}{2} - \dfrac{\ln 2}{2}$.

*Lời giải.* Ta có:

$$x^2 f^2(x) + (2x - 1)f(x) = x f'(x) - 1 \Leftrightarrow (x f(x) + 1)^2 = x f'(x) + f(x).$$

Đặt $g(x) = x f(x) + 1 \Leftrightarrow g'(x) = x f'(x) + f(x)$. Khi đó $(g(x))^2 = g'(x)$. Đây là bài toán 4, xin nhường cho bạn đọc giải tiếp. **Chọn A.**

## BÀI TẬP ĐỀ NGHỊ

**1.** *(Trích đề thi thử trường THPT An Nhơn, Bình Định lần 2, năm 2018)* Cho hàm số $f(x)$ có đạo hàm trên $\mathbb{R}$ và thỏa mãn $(x + 3)f(x) + (x + 2)(f'(x) - e^x) = 0$ và $f(0) = \dfrac{3}{8}$. Tính $f(2)$.
A. $\dfrac{17}{3}e^2$ &nbsp;&nbsp;&nbsp;&nbsp; B. $\dfrac{11}{16}e^2$ &nbsp;&nbsp;&nbsp;&nbsp; C. $\dfrac{14}{3}e^2$ &nbsp;&nbsp;&nbsp;&nbsp; D. $\dfrac{7}{16}e^2$.

**2.** Cho hàm số $y = f(x)$ có đạo hàm và đồng biến trên $\mathbb{R}$ thỏa mãn $f(0) = 1$, $[f'(x)]^2 = e^x f(x), \forall x \in \mathbb{R}$. Tích phân $\displaystyle \int_0^1 f(x)\,dx$ bằng
A. $e - 2$ &nbsp;&nbsp;&nbsp;&nbsp; B. $e - 1$ &nbsp;&nbsp;&nbsp;&nbsp; C. $e^2 - 2$ &nbsp;&nbsp;&nbsp;&nbsp; D. $e^2 - 1$.

**3.** *(Trích đề thi thử trường THPT Sóc Sơn, Hà Nội lần 2, năm 2018)* Cho hàm số $y = f(x)$ có đạo hàm liên tục trên $[1; 4]$ và thỏa mãn $2x f'(x) - f(x) = 2x\sqrt{x}, \forall x \in [1; 4]$. Biết rằng $f(1) = 0$. Tính $I = \displaystyle \int_1^4 \frac{f(x)}{x}\,dx$.
A. $I = \dfrac{22}{3}$ &nbsp;&nbsp;&nbsp;&nbsp; B. $I = \dfrac{20}{3}$ &nbsp;&nbsp;&nbsp;&nbsp; C. $I = \dfrac{8}{3}$ &nbsp;&nbsp;&nbsp;&nbsp; D. $I = \dfrac{14}{3}$.

**4.** *(Trích đề thi thử trường THPT Quảng Xương 1, Thanh Hóa lần 4, năm 2018)* Cho hàm số $f(x)$ xác định, có đạo hàm, liên tục và đồng biến trên $[1; 4]$ thỏa mãn $x + 2x f(x) = [f'(x)]^2, \forall x \in [1; 4]$, $f(1) = \dfrac{3}{2}$. Giá trị $f(4)$ bằng
A. $\dfrac{391}{18}$ &nbsp;&nbsp;&nbsp;&nbsp; B. $\dfrac{361}{18}$ &nbsp;&nbsp;&nbsp;&nbsp; C. $\dfrac{381}{18}$ &nbsp;&nbsp;&nbsp;&nbsp; D. $\dfrac{371}{18}$.

**5.** *(Trích đề thi thử trường THPT Quỳnh Lưu 2, Nghệ An lần 2, năm 2018)* Cho hàm số $f(x)$ có đạo hàm, liên tục trên $[0; 1]$ và thỏa mãn $4f(x) + x f'(x) = x^{2017}$ với $\forall x \in [0; 1]$. Tính $I = \displaystyle \int_0^1 f(x)\,dx$.
A. $I = \dfrac{1}{2018 \cdot 2021}$ &nbsp;&nbsp;&nbsp;&nbsp; B. $I = \dfrac{1}{2018 \cdot 2020}$ &nbsp;&nbsp;&nbsp;&nbsp; C. $I = \dfrac{1}{2018 \cdot 2019}$ &nbsp;&nbsp;&nbsp;&nbsp; D. $I = \dfrac{1}{2019 \cdot 2021}$.

**6.** Cho hàm số $y = f(x)$ liên tục và nhận giá trị dương trên $[0; 4]$, có $f'(x) > -1, \forall x \in [0; 4]$ và thỏa mãn $f(1) = 3$, $[f'(x) + 1]^2 = x^2 + x f(x)$. Tính $f(4)$.
A. $\dfrac{4}{3}$ &nbsp;&nbsp;&nbsp;&nbsp; B. $\dfrac{13}{9}$ &nbsp;&nbsp;&nbsp;&nbsp; C. $\dfrac{10}{9}$ &nbsp;&nbsp;&nbsp;&nbsp; D. $\dfrac{10}{3}$.

**7.** Cho hàm số $y = f(x)$ liên tục, không âm trên $\left[0; \dfrac{\pi}{2}\right]$ thỏa mãn $f(0) = \sqrt{3}$ và $f(x) \cdot f'(x) = \cos x \cdot \sqrt{1 + [f(x)]^2}, \forall x \in \left[0; \dfrac{\pi}{2}\right]$. Tổng giá trị lớn nhất và giá trị nhỏ nhất của hàm số $f^2(x)$ trên $\left[\dfrac{\pi}{6}; \dfrac{\pi}{2}\right]$ là
A. $\dfrac{21}{4}$ &nbsp;&nbsp;&nbsp;&nbsp; B. $8$ &nbsp;&nbsp;&nbsp;&nbsp; C. $7$ &nbsp;&nbsp;&nbsp;&nbsp; D. $\dfrac{47}{4} + 2\sqrt{3}$.

**8.** Cho hàm số $f(x)$ có đạo hàm liên tục trên $(0; +\infty)$ và $f(x) \ne 0$ với mọi $x \in (0; +\infty)$, $f'(x) = \dfrac{3x^4 + x^2 - 1}{x^2} f^2(x)$ và $f(1) = -\dfrac{1}{3}$. Biết rằng $f(1) + f(2) + f(3) + \dots + f(2017) = \dfrac{1}{2}\left(\dfrac{a}{b} - 1\right)$ với $\dfrac{a}{b}$ tối giản. Tổng $a + b$ bằng
A. $4070307$ &nbsp;&nbsp;&nbsp;&nbsp; B. $4070308$ &nbsp;&nbsp;&nbsp;&nbsp; C. $4066273$ &nbsp;&nbsp;&nbsp;&nbsp; D. $40662241$.

**9.** Cho hàm số $f(x)$ có đạo hàm liên tục trên $[0; 1]$ và thỏa mãn điều kiện $f(0) = -1$; $f'(x) - 2018 f(x) = x \cdot e^{2019x}$. Giá trị $f(1)$ bằng
A. $e^{2019}$ &nbsp;&nbsp;&nbsp;&nbsp; B. $e^{2018}$ &nbsp;&nbsp;&nbsp;&nbsp; C. $0$ &nbsp;&nbsp;&nbsp;&nbsp; D. $-1$.

**10.** Cho hàm số $f(x)$ xác định và có đạo hàm trên khoảng $(0; +\infty)$ đồng thời thỏa mãn điều kiện $f(1) = 1 + e$; $f(x) = e^{\frac{1}{x}} + x \cdot f'(x), \forall x \in (0; +\infty)$. Giá trị $f(2)$ bằng
A. $1 + 2\sqrt{e}$ &nbsp;&nbsp;&nbsp;&nbsp; B. $1 + \sqrt{e}$ &nbsp;&nbsp;&nbsp;&nbsp; C. $2 + 2\sqrt{e}$ &nbsp;&nbsp;&nbsp;&nbsp; D. $2 + \sqrt{e}$.

**11.** Cho hàm số $f(x)$ có đạo hàm liên tục trên $(0; +\infty)$ và $f(x) \ne 0$ với mọi $x \in (0; +\infty)$, $f'(x) = (2x + 1) f^2(x)$ và $2f(1) = -1$. Biết rằng $\displaystyle \int_1^2 x f(x)\,dx = \ln\frac{a}{b}$ ($a, b \in \mathbb{N}^*$) với $\dfrac{a}{b}$ tối giản. Mệnh đề nào dưới đây đúng?
A. $\dfrac{a}{b} > 1$ &nbsp;&nbsp;&nbsp;&nbsp; B. $b - a = 5$ &nbsp;&nbsp;&nbsp;&nbsp; C. $a + b = 5$ &nbsp;&nbsp;&nbsp;&nbsp; D. $ab = 2018$.

**12.** Cho hàm số $y = f(x)$ luôn dương và có đạo hàm liên tục trên đoạn $[1; 4]$ thỏa mãn $f'(x) = e^{\sqrt{x}} f(x), \forall x \in [1; 4]$ và $f(1) = 1$. Tính diện tích hình phẳng giới hạn bởi đồ thị hàm số $y = f'(x) + 1$, trục hoành và hai đường thẳng $x = 1, x = 4$.
A. $e^{2e^2} + 1$ &nbsp;&nbsp;&nbsp;&nbsp; B. $e^{2e^2} + 2$ &nbsp;&nbsp;&nbsp;&nbsp; C. $e^{e^2} + 1$ &nbsp;&nbsp;&nbsp;&nbsp; D. $e^{e^2} + 2$.

**13.** Cho hàm số $f(x)$ và $g(x)$ thỏa mãn

$$\begin{cases} f'(1) = g(1) = 1; f(2) \cdot g(2) = f(1) \\ 1 - f'(x) g'(x) = g(x)\left[f''(x) + \dfrac{1}{x} f'(x)\right], \quad \forall x \ne 0. \end{cases}$$

Tính tích phân $I = \displaystyle \int_1^2 f(x) g'(x)\,dx$.
A. $I = \dfrac{3}{4} + \dfrac{1}{2}\ln 2$ &nbsp;&nbsp;&nbsp;&nbsp; B. $I = -\dfrac{3}{4} + \dfrac{1}{2}\ln 2$ &nbsp;&nbsp;&nbsp;&nbsp; C. $I = \dfrac{3}{4} - \dfrac{1}{2}\ln 2$ &nbsp;&nbsp;&nbsp;&nbsp; D. $I = -\dfrac{3}{4} - \dfrac{1}{2}\ln 2$.

**14.** Giả sử hàm số $f(x)$ liên tục, nhận giá trị dương trên khoảng $(0; +\infty)$, thỏa mãn $f(3) = \dfrac{2}{3}$ và $f'(x) = \sqrt{(x + 1)f(x)}$. Mệnh đề nào sau đây đúng?
A. $2613 < f^2(8) < 2614$ &nbsp;&nbsp;&nbsp;&nbsp; B. $2614 < f^2(8) < 2615$
C. $2616 < f^2(8) < 2617$ &nbsp;&nbsp;&nbsp;&nbsp; D. $2618 < f^2(8) < 2619$.

**15.** Cho hàm số $f(x)$ có đạo hàm liên tục trên khoảng $(0; +\infty)$, $f(1) = \dfrac{1}{6}$ và $f'(x) + (2x + 3) f^2(x) = 0$, $f(x) > 0, \forall x > 0$. Tính giá trị của $P = 1 + f(1) + f(2) + \dots + f(2017)$.
A. $\dfrac{6059}{4038}$ &nbsp;&nbsp;&nbsp;&nbsp; B. $\dfrac{6055}{4038}$ &nbsp;&nbsp;&nbsp;&nbsp; C. $\dfrac{6053}{4038}$ &nbsp;&nbsp;&nbsp;&nbsp; D. $\dfrac{6047}{4038}$.
