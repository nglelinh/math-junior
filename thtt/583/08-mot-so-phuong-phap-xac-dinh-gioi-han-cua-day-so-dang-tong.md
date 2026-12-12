---
layout: thtt_article
title: "Một số phương pháp xác định giới hạn của dãy số dạng tổng"
slug: "mot-so-phuong-phap-xac-dinh-gioi-han-cua-day-so-dang-tong"
section: "Phương pháp giải toán"
author: "Hồ Phạm Quốc Toàn (SV Khoa Sư phạm Toán Tin, Trường Sư phạm, Trường Đại học Đồng Tháp)"
issue: 583
month: 1
year: 2026
magazine_pages: "32–42"
pages: "32–42"
lang: vi
permalink: /thtt/583/mot-so-phuong-phap-xac-dinh-gioi-han-cua-day-so-dang-tong/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/583/photos/sec-phuong-phap-giai-toan.webp' | relative_url }}" alt="Chuyên mục Phương pháp giải toán">
</figure>

Trong các kì thi chọn Đội tuyển HSG các cấp bậc THPT, kiến thức về giới hạn dãy số là một phần nội dung rất quan trọng. Chuyên đề này trình bày ba phương pháp cơ bản để xác định giới hạn của dãy số dạng tổng (dãy tổng) $$S_n = \sum_{i=1}^n u_i$$ thường gặp trong các đề thi chọn HSG và Olympic Toán.

## I. Một số phương pháp xác định giới hạn của dãy tổng

### 1. Phương pháp tìm số hạng tổng quát của dãy tổng

**Ý tưởng:** Tách số hạng $$u_i = \lambda_i - \lambda_{i+1}$$ để rút gọn tổng theo dạng sai phân lồng nhau $$S_n = \lambda_1 - \lambda_{n+1}$$, sử dụng các đồng nhất thức tách phân thức như $$\dfrac{1}{AB} = \dfrac{1}{B - A}\left(\dfrac{1}{A} - \dfrac{1}{B}\right)$$.

**Bài toán 1.** *Cho $$u_n = \dfrac{6n - 1}{(3n - 2)^2(3n + 1)^2}$$ ($$\forall n \ge 1$$). Tìm $$\lim_{n \to +\infty} \sum_{i=1}^n u_i$$.*

**Lời giải.** Ta có:

$$u_n = \frac{6n - 1}{18n - 3}\left[\frac{1}{(3n - 2)^2} - \frac{1}{(3n + 1)^2}\right] = \frac{1}{3}\left[\frac{1}{(3n - 2)^2} - \frac{1}{(3n + 1)^2}\right].$$

Suy ra $$\sum_{i=1}^n u_i = \dfrac{1}{3}\left[1 - \dfrac{1}{(3n + 1)^2}\right]$$, do đó $$\lim_{n \to +\infty} \sum_{i=1}^n u_i = \dfrac{1}{3}$$.

**Bài toán 2.** *Cho dãy $$\{x_n\}$$ xác định bởi $$x_1 = 3$$ và $$x_{n+1} = \dfrac{1}{3}(x_n^2 - x_n + 4)$$ ($$\forall n \ge 1$$). Tìm $$\lim_{n \to +\infty} \sum_{i=1}^n \dfrac{3}{x_i + 1}$$.*

**Lời giải.** Vì $$x_{n+1} - x_n = \dfrac{1}{3}(x_n - 2)^2 \ge 0$$ nên $$\{x_n\}$$ tăng và $$x_n \ge 3$$. Nếu $$\{x_n\}$$ bị chặn trên thì có giới hạn hữu hạn $$l \ge 3$$ thỏa $$l = \dfrac{1}{3}(l^2 - l + 4) \Leftrightarrow l = 2$$ (vô lí), suy ra $$\lim_{n \to +\infty} x_n = +\infty$$.

Biến đổi hệ thức truy hồi thành $$3(x_{n+1} - 2) = (x_n - 2)(x_n + 1)$$, suy ra:

$$\frac{1}{x_{n+1} - 2} = \frac{3}{(x_n - 2)(x_n + 1)} = \frac{1}{x_n - 2} - \frac{1}{x_n + 1} \Leftrightarrow \frac{1}{x_n + 1} = \frac{1}{x_n - 2} - \frac{1}{x_{n+1} - 2}.$$

Do đó $$\sum_{i=1}^n \dfrac{3}{x_i + 1} = 3\left(1 - \dfrac{1}{x_{n+1} - 2}\right) \to 3$$ khi $$n \to +\infty$$.

**Bài toán 3.** *Cho dãy $$\{u_n\}$$ xác định bởi $$u_1 = 2024$$ và $$u_{n+1} = \dfrac{u_n^2}{2024} + u_n$$ ($$\forall n \ge 1$$). Đặt $$v_n = \sum_{i=1}^n \dfrac{u_i}{u_{i+1}}$$. Tìm $$\lim_{n \to +\infty} v_n$$.*

**Lời giải.** Dãy $$\{u_n\}$$ dương, tăng và không bị chặn trên (vì nếu $$\lim u_n = a > 0$$ thì $$a = \dfrac{a^2}{2024} + a \Rightarrow a = 0$$, vô lí), nên $$\lim_{n \to +\infty} u_n = +\infty$$.

Từ $$u_{n+1} - u_n = \dfrac{u_n^2}{2024}$$ chia hai vế cho $$u_n u_{n+1}$$ được $$\dfrac{u_n}{u_{n+1}} = 2024\left(\dfrac{1}{u_n} - \dfrac{1}{u_{n+1}}\right)$$. Suy ra $$v_n = 2024\left(\dfrac{1}{2024} - \dfrac{1}{u_{n+1}}\right) \to 1$$.

**Bài toán 4 (HSG THPT chuyên Lê Quý Đôn, Bà Rịa – Vũng Tàu, 2023).** *Cho dãy $$\{x_n\}$$ có $$x_1 = 2$$ và $$5x_{n+1} = x_n^3 + x_n^2 + 3$$. Xét $$y_n = \sum_{k=1}^n \dfrac{x_k + 3}{x_k^2 + 2x_k + 2}$$. Chứng minh $$\{y_n\}$$ hội tụ và tìm giới hạn.*

**Lời giải.** Ta có $$5(x_{n+1} - x_n) = (x_n - 1)^2(x_n + 3) > 0$$, nên $$\{x_n\}$$ tăng và $$\lim x_n = +\infty$$ (vì $$5a = a^3 + a^2 + 3 \Leftrightarrow a = -3$$ hoặc $$a = 1$$, mâu thuẫn $$a \ge 2$$).

Hơn nữa $$5(x_{n+1} - 1) = (x_n - 1)(x_n^2 + 2x_n + 2)$$, suy ra:

$$\frac{x_n + 3}{x_n^2 + 2x_n + 2} = \frac{x_{n+1} - x_n}{(x_n - 1)(x_{n+1} - 1)} = \frac{1}{x_n - 1} - \frac{1}{x_{n+1} - 1}.$$

Từ đó $$y_n = 1 - \dfrac{1}{x_{n+1} - 1} \to 1$$.

**Bài toán 5.** *Cho $$u_1 = 1, u_2 = 2, u_3 = 3$$ và $$u_{n+3} = 6u_{n+2} - 11u_{n+1} + 6u_n$$ ($$\forall n \ge 1$$). Đặt $$v_n = \dfrac{6u_n + 3^n - 6 \cdot 2^n + n^2 + 3n + 5}{\sqrt{2n + 3}}$$. Tính $$\lim_{n \to +\infty} \sum_{i=1}^n \dfrac{1}{v_i^2}$$.*

**Lời giải.** Phương trình đặc trưng $$\lambda^3 - 6\lambda^2 + 11\lambda - 6 = 0$$ có ba nghiệm $$\lambda_1 = 1, \lambda_2 = 2, \lambda_3 = 3$$. Từ điều kiện đầu tìm được $$u_n = -\dfrac{1}{2} + 2^n - \dfrac{1}{6} \cdot 3^n$$.

Thay vào $$v_n$$ được $$v_n = \dfrac{n^2 + 3n + 2}{\sqrt{2n + 3}}$$, nên:

$$\frac{1}{v_n^2} = \frac{2n + 3}{(n + 1)^2(n + 2)^2} = \frac{1}{(n + 1)^2} - \frac{1}{(n + 2)^2}.$$

Suy ra $$\sum_{i=1}^n \dfrac{1}{v_i^2} = \dfrac{1}{4} - \dfrac{1}{(n + 2)^2} \to \dfrac{1}{4}$$.

**Bài toán 6 (HSG QG 2004, HSG Cà Mau 2022).** *Cho dãy $$\{u_n\}$$ có $$u_1 = 1$$ và $$u_{n+1} = \dfrac{(2 + \cos 2\alpha)u_n + \cos^2\alpha}{(2 - 2\cos 2\alpha)u_n + 2 - \cos 2\alpha}$$. Xét $$v_n = \sum_{i=1}^n \dfrac{1}{2u_i + 1}$$. Tìm $$\alpha$$ để $$\{v_n\}$$ có giới hạn hữu hạn và tính giới hạn đó.*

**Lời giải.** Biến đổi:

$$2u_{n+1} + 1 = \frac{3(2u_n + 1)}{(1 - \cos 2\alpha)(2u_n + 1) + 1} \Rightarrow \frac{1}{2u_{n+1} + 1} = \frac{1}{3}\left(2\sin^2\alpha + \frac{1}{2u_n + 1}\right).$$

Đặt $$x_n = \dfrac{1}{2u_n + 1} - \sin^2\alpha$$ thì $$x_{n+1} = \dfrac{1}{3}x_n$$ với $$x_1 = \dfrac{1}{3} - \sin^2\alpha$$. Suy ra:

$$v_n = \sum_{i=1}^n (x_i + \sin^2\alpha) = \frac{3}{2}\left(\frac{1}{3} - \sin^2\alpha\right)\left(1 - \frac{1}{3^n}\right) + n\sin^2\alpha.$$

Vậy $$\{v_n\}$$ có giới hạn hữu hạn khi và chỉ khi $$\sin\alpha = 0 \Leftrightarrow \alpha = k\pi$$ ($$k \in \mathbb{Z}$$), và khi đó $$\lim_{n \to +\infty} v_n = \dfrac{1}{2}$$.

### 2. Phương pháp tổng tích phân – nguyên lí kẹp

Sử dụng nguyên lí kẹp, định nghĩa tổng tích phân $$\lim_{n \to +\infty} \sum_{i=1}^n \dfrac{1}{n} f\left(\dfrac{i}{n}\right) = \int_0^1 f(x)\,dx$$, cùng các bất đẳng thức sơ cấp thường dùng ($$x - \dfrac{x^3}{6} < \sin x < x - \dfrac{x^3}{6} + \dfrac{x^5}{5!}$$, $$1 - \dfrac{x^2}{2} \le \cos x \le 1 - \dfrac{x^2}{2} + \dfrac{x^4}{24}$$, $$e^x \ge 1 + x$$, $$\dfrac{x}{x+1} < \ln(1+x) < x$$, ...).

**Bài toán 7.** *Cho $$x_1 = \dfrac{1}{2}$$, $$x_{n+1} = \dfrac{1}{2}\left(x_n + \sqrt{x_n^2 + \dfrac{1}{4^n}}\right)$$. Tính $$\lim_{n \to +\infty} \sqrt[n]{x_1^n + x_2^n + \cdots + x_{2024}^n}$$.*

**Lời giải.** Bằng quy nạp chứng minh được $$x_n = \dfrac{1}{2^n}\cot\dfrac{\pi}{2^{n+1}}$$ ($$\forall n \ge 1$$). Vì dãy $$\{x_n\}$$ tăng nên $$x_{2024} < \sqrt[n]{x_1^n + \cdots + x_{2024}^n} < x_{2024}\sqrt[n]{2024}$$. Do $$\lim_{n \to +\infty} \sqrt[n]{2024} = 1$$, theo nguyên lí kẹp giới hạn bằng $$x_{2024} = \dfrac{1}{2^{2024}}\cot\dfrac{\pi}{2^{2025}}$$.

**Bài toán 8.** *Tính giới hạn $$\lim_{n \to +\infty}\left(n - \sum_{k=1}^n \cos\dfrac{1}{\sqrt{n + k}}\right)$$.*

**Lời giải.** Áp dụng $$\dfrac{x^2}{2} - \dfrac{x^4}{24} \le 1 - \cos x \le \dfrac{x^2}{2}$$ với $$x = \dfrac{1}{\sqrt{n + k}}$$ rồi lấy tổng từ $$k = 1$$ đến $$n$$:

$$\frac{1}{2}\sum_{k=1}^n \frac{1}{n + k} - \frac{1}{24}\sum_{k=1}^n \frac{1}{(n + k)^2} \le n - \sum_{k=1}^n \cos\frac{1}{\sqrt{n + k}} \le \frac{1}{2}\sum_{k=1}^n \frac{1}{n + k}.$$

Ta có $$0 < \sum_{k=1}^n \dfrac{1}{(n + k)^2} \le \dfrac{n}{(n + 1)^2} \to 0$$ và $$\lim_{n \to +\infty}\sum_{k=1}^n \dfrac{1}{n + k} = \int_0^1 \dfrac{dx}{1 + x} = \ln 2$$. Theo nguyên lí kẹp, giới hạn bằng $$\dfrac{\ln 2}{2}$$.

**Bài toán 9.** *Cho $$h, m \in \mathbb{N}^*$$ và đa thức $$P(x) = a_0 x^{m+1} + a_1 x^m + \cdots + a_m x$$ ($$a_0 \ne 0$$). Tìm $$\lim_{n \to +\infty} u_n$$ với $$u_n = \sum_{i=0}^{hn} P\left(\dfrac{1}{2n + i}\right)$$.*

**Lời giải.** Với mọi $$j \ge 2$$, ta có $$0 < \sum_{i=0}^{hn} \left(\dfrac{1}{2n + i}\right)^j < \dfrac{hn + 1}{(2n)^j} \to 0$$. Do đó:

$$\lim_{n \to +\infty} u_n = a_m \lim_{n \to +\infty}\left(\frac{1}{2n} + \sum_{i=1}^{hn} \frac{1}{n} \cdot \frac{1}{2 + \dfrac{i}{n}}\right) = a_m \int_0^h \frac{dx}{2 + x} = a_m \ln\left(1 + \frac{h}{2}\right).$$

### 3. Phương pháp sử dụng định lí Stolz – định lí trung bình Cesàro

**Bài toán 10.** *Cho dãy $$\{x_n\}$$ có $$\lim_{n \to +\infty} x_n = 2$$. Tính $$\lim_{n \to +\infty} \dfrac{1}{\sqrt{n}}\left(x_1 + \dfrac{x_2}{\sqrt{2}} + \cdots + \dfrac{x_n}{\sqrt{n}}\right)$$.*

**Lời giải.** Đặt $$u_n = \sum_{i=1}^n \dfrac{x_i}{\sqrt{i}}$$ và $$v_n = \sqrt{n}$$ (tăng thực sự ra $$+\infty$$). Áp dụng định lí Stolz:

$$\lim_{n \to +\infty}\frac{u_{n+1} - u_n}{v_{n+1} - v_n} = \lim_{n \to +\infty} \frac{x_{n+1}}{\sqrt{n+1}(\sqrt{n+1} - \sqrt{n})} = \lim_{n \to +\infty} x_{n+1}\left(1 + \sqrt{\frac{n}{n+1}}\right) = 2 \cdot 2 = 4.$$

Suy ra giới hạn bằng $$4$$.

**Bài toán 11.** *Cho $$u_1 = 1$$, $$u_{n+1} = u_n + \dfrac{1}{u_n}$$. Tính $$\lim_{n \to +\infty} \dfrac{u_1 + u_2 + \cdots + u_n}{n\sqrt{n}}$$.*

**Lời giải.** Dãy $$\{u_n\}$$ tăng ra $$+\infty$$ và $$\lim_{n \to +\infty}(u_{n+1}^2 - u_n^2) = \lim\left(2 + \dfrac{1}{u_n^2}\right) = 2$$, nên theo định lí Stolz $$\lim \dfrac{u_n^2}{n} = 2 \Rightarrow \lim \dfrac{u_n}{\sqrt{n}} = \sqrt{2}$$.

Đặt $$x_n = \sum_{i=1}^n u_i$$, $$y_n = n\sqrt{n}$$. Theo định lí Stolz:

$$\lim_{n \to +\infty}\frac{x_{n+1} - x_n}{y_{n+1} - y_n} = \lim_{n \to +\infty}\frac{u_{n+1}[(n+1)\sqrt{n+1} + n\sqrt{n}]}{3n^2 + 3n + 1} = \frac{2}{3}\lim_{n \to +\infty}\frac{u_n}{\sqrt{n}} = \frac{2\sqrt{2}}{3}.$$

**Bài toán 12 (Đề nghị OLP 30/04/2017).** *Cho $$x_1 = a > 1, x_2 = 1$$ và $$x_{n+2} = x_n - \ln x_n$$. Đặt $$S_n = \sum_{k=1}^{n-1} \ln x_{2k-1}^{n-k}$$. Tính $$\lim_{n \to +\infty} \dfrac{S_n}{n}$$.*

**Lời giải.** Dễ thấy $$x_{2n} = 1$$ và dãy $$\{x_{2k-1}\}$$ giảm, bị chặn dưới bởi $$1$$ nên hội tụ về $$1$$ (nghiệm của $$t = t - \ln t$$). Do đó $$\lim x_n = 1$$.

Ta có $$S_n = \sum_{k=1}^{n-1}(n - k)\ln x_{2k-1} = \sum_{k=1}^{n-1}(n - k)(x_{2k-1} - x_{2k+1}) = nx_1 - (x_1 + x_3 + \cdots + x_{2n-1})$$.

Theo định lí trung bình Cesàro: $$\lim_{n \to +\infty} \dfrac{x_1 + x_2 + \cdots + x_{2n}}{2n} = 1 \Rightarrow \lim_{n \to +\infty} \dfrac{nx_1 - S_n + n}{2n} = 1$$, suy ra $$\lim_{n \to +\infty} \dfrac{S_n}{n} = a - 1$$.

**Bài toán 13.** *Cho $$u_n = 2^n \underbrace{\sqrt{2 - \sqrt{2 + \sqrt{2 + \cdots + \sqrt{2}}}}}_{n+1 \text{ dấu căn bậc hai}}$$. Đặt $$v_n = \dfrac{1}{\ln n}\left(\dfrac{u_1}{1} + \dfrac{u_2}{2} + \cdots + \dfrac{u_n}{n}\right)$$. Tính $$\lim_{n \to +\infty} v_n$$.*

**Lời giải.** Bằng quy nạp chứng minh $$\underbrace{\sqrt{2 + \sqrt{2 + \cdots + \sqrt{2}}}}_{n \text{ dấu căn}} = 2\cos\dfrac{\pi}{2^{n+1}}$$, suy ra $$u_n = 2^{n+1}\sin\dfrac{\pi}{2^{n+2}} \to \dfrac{\pi}{2}$$.

Đặt $$a_n = \sum_{i=1}^n \dfrac{u_i}{i}$$ và $$b_n = \ln n$$. Áp dụng định lí Stolz:

$$\lim_{n \to +\infty}\frac{a_{n+1} - a_n}{b_{n+1} - b_n} = \lim_{n \to +\infty}\left[u_{n+1} \cdot \frac{n}{n+1} \cdot \frac{\frac{1}{n}}{\ln\left(1 + \frac{1}{n}\right)}\right] = \frac{\pi}{2}.$$

Vậy $$\lim_{n \to +\infty} v_n = \dfrac{\pi}{2}$$.

## II. Bài tập rèn luyện

1. *(HSG Tây Ninh, 2023)* Cho $$u_1 = 1$$, $$u_{n+1} = u_n\sqrt{1 + u_n^2}$$. Tìm $$\lim_{n \to +\infty} \sum_{k=1}^n \dfrac{u_k^2}{u_{k+1}^2}$$.
2. *(HSG QG 2001, Bảng B)* Cho $$u_1 = \dfrac{2}{3}$$, $$u_{n+1} = \dfrac{u_n}{2(2n+1)u_n + 1}$$. Tính $$\lim_{n \to +\infty} \sum_{i=1}^n u_i$$.
3. *(Chọn ĐT HSG QG Tuyên Quang, 2022)* Cho $$u_1 = 3$$, $$u_{n+1} = \dfrac{1}{3}(u_n^3 - 2)$$. Chứng minh $$u_n > 2$$ và tính $$\lim_{n \to +\infty} \sum_{i=1}^n \dfrac{(u_i + 1)^2(u_i - 2)}{u_{i+1}u_i}$$.
4. *(HSG QG, 2009)* Cho $$x_1 = \dfrac{1}{2}$$, $$x_n = \dfrac{\sqrt{x_{n-1}^2 + 4x_{n-1}} + x_{n-1}}{2}$$. Tìm $$\lim_{n \to +\infty} \sum_{i=1}^n \dfrac{1}{x_i^2}$$.
5. *(OLP TSV ĐH Ngân hàng TP.HCM, 2016)* Tính $$\lim_{n \to +\infty}\left(n - \sum_{k=1}^n \dfrac{1}{\sqrt[n+k]{e}}\right)$$.
6. Cho $$x_1 = 1$$, $$x_{n+1} = \dfrac{(8x_n - 1)^{2024}}{2024} + x_n$$. Tính $$\lim_{n \to +\infty} \sum_{k=1}^n \dfrac{(8x_k - 1)^{2023}}{8x_{k+1} - 1}$$.
7. *(Chọn ĐT HSG PTNK TP.HCM, 2022)* Cho $$u_1 = 1, u_{n+1} = \sqrt{2 + u_n}$$. Tìm $$\lim_{n \to +\infty}\dfrac{1}{\ln n}\sum_{k=1}^n \dfrac{u_k}{k}$$.
8. *(T9/405, TH&TT)* Cho $$k \in \mathbb{N}^*, \alpha \in \mathbb{R}$$. Tìm $$\lim_{n \to +\infty} \dfrac{\lfloor 1^k\alpha \rfloor + \lfloor 2^k\alpha \rfloor + \cdots + \lfloor n^k\alpha \rfloor}{n^{k+1}}$$.
9. *(Trường Đông Toán học, 2020)* Cho $$x_1 = 2020$$, $$x_{n+1} = \dfrac{\sqrt{n}x_n^2}{1 + \sqrt{n+1}x_n}$$. Tìm $$\lim_{n \to +\infty} \sum_{k=1}^n \dfrac{x_{k+1}}{x_k}$$.
10. *(Chọn ĐT HSG TP. Đà Nẵng, 2023)* Cho $$x_1 = 1, x_{n+1} = x_n + \dfrac{1}{x_n^3}$$. Tính $$\lim_{n \to +\infty} \dfrac{1}{\log_{2023} n}\sum_{k=1}^n \dfrac{x_k^4}{k^2}$$.
11. *(HSG Lâm Đồng, 2024)* Cho $$u_0 = 1, u_{n+1} = \dfrac{u_n + 4}{6 - u_n}$$. Tìm $$\lim u_n$$ và $$\lim_{n \to +\infty} \dfrac{1}{8n + 2024}\sum_{k=1}^n \dfrac{1}{u_k - 4}$$.
12. *(HSG Quảng Nam, 2023)* Cho $$u_1 = 2023, u_{n+1} = \dfrac{2022u_n^3 + 2022u_n}{2022u_n^2 - u_n + 2022}$$. Tính $$\lim_{n \to +\infty} \dfrac{1}{2n+1}\sum_{i=1}^n \dfrac{u_i^2}{1 + u_i^2}$$.
13. *(HSG Thừa Thiên Huế, 2023)* Cho $$x_1 = x_2 = 1$$, $$x_{n+1} = x_n^2\left(1 + \dfrac{1}{x_{n-1}}\right)$$. Chứng minh $$x_n \ge 2^{n-2}$$ và tính $$\lim_{n \to +\infty}\left[\dfrac{x_n}{2x_{n+1} + 2}\sum_{i=1}^n x_i\right]$$.
14. *(HSG Cà Mau, 2024)* Cho $$u_1 = 1, u_{n+1} = \dfrac{6u_n}{\sqrt{2u_n + 9} + 3}$$. Tìm $$\lim_{n \to +\infty} \sum_{k=1}^n u_k^2$$.
15. *(Olympic TSV Quốc tế, 1995)* Cho $$x_0 = 1$$, $$x_n = 2 + \sqrt{x_{n-1}} - 2\sqrt{1 + \sqrt{x_{n-1}}}$$. Tìm $$\lim_{n \to +\infty} \sum_{k=1}^n 2^k x_k$$.
16. *(Kỷ yếu Olympic TSV 2019, ĐH Đồng Tháp)* Cho $$u_1 = 1$$, $$u_{n+1} = u_n^{2020} + 2018u_n^{2019} + u_n$$. Chứng minh $$\{u_n\}$$ không bị chặn trên và tính $$\lim_{n \to +\infty} \sum_{k=1}^n \dfrac{u_k^{2019}}{u_{k+1} + 2018}$$.

### Tài liệu tham khảo

1. Nguyễn Tài Chung, *Bồi dưỡng HSG Chuyên khảo dãy số*, NXB ĐHQG Hà Nội, 2014.
2. Văn Phú Quốc, *Bồi dưỡng HSG môn Toán II*, NXB ĐHQG Hà Nội, 2014.
3. Phan Huy Khải, *Các bài toán về dãy số BD HSG*, NXBGD, 2007.
4. Nguyễn Tất Thu, *Dãy số và giới hạn của dãy số*.
5. Tuyển tập đề thi Olympic 30/04 lần thứ XX, XXI, XXII, XXIII.
6. Kỷ yếu Olympic Toán Sinh viên 2014 – 2019.
7. TS. Lê Phương (chủ biên), *Hướng dẫn ôn thi Olympic Toán sinh viên (Giải tích)*.
