---
layout: thtt_article
title: "Kĩ thuật chọn hệ số điều chỉnh khi sử dụng phương pháp tích phân từng phần"
slug: "07-ki-thuat-chon-he-so-dieu-chinh-khi-su-dung-phuong-phap-tich-phan-tung-phan"
section: "Diễn đàn dạy học toán"
author: "Phạm Văn Hoằng (GV THPT Kim Liên, Hà Nội)"
issue: 424
month: "10"
year: 2012
magazine_pages: "14–15, tiếp tr. 28"
pages: "14–15, 28"
lang: vi
permalink: /thtt/424/07-ki-thuat-chon-he-so-dieu-chinh-khi-su-dung-phuong-phap-tich-phan-tung-phan/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/424/photos/header-dd.webp' | relative_url }}" alt="Diễn đàn dạy học toán">
</figure>

Phương pháp tích phân từng phần được sử dụng rộng rãi trong chương trình phổ thông và tỏ ra rất hiệu quả khi giải một số tích phân mà hàm số dưới dấu tích phân là tích của hai hàm khác nhau.

$$\int_a^b u\,\mathrm{d}v = (u \cdot v)\Big|_a^b - \int_a^b v\,\mathrm{d}u$$

trong đó $u = f_1(x),\; \mathrm{d}v = f_2(x)\,\mathrm{d}x$.

Suy ra $v = \int f_2(x)\,\mathrm{d}x$ nên $v(x)$ xác định không duy nhất, các hàm số $v(x)$ có thể sai khác một hằng số $\alpha$ ($\alpha \in \mathbb{R}$), $v(x) = v_0(x) + \alpha$. Căn cứ vào mỗi bài toán cụ thể ta có cách xác định $v(x)$ phù hợp sao cho tích phân $\int_a^b v\,\mathrm{d}u$ là đơn giản, dễ dàng tính được. Đây chính là kĩ thuật chọn $v(x)$ thông qua hệ số điều chỉnh $\alpha$.

**Thí dụ 1.** *Tính tích phân $I_1 = \displaystyle\int_1^3 \frac{3 + \ln x}{(x+1)^2}\,\mathrm{d}x$.*

*Phân tích.* Khi gặp bài toán này, học sinh thường giải như sau:

Đặt $\begin{cases} u = 3 + \ln x \\ \mathrm{d}v = \dfrac{1}{(x+1)^2}\,\mathrm{d}x \end{cases} \Rightarrow \begin{cases} \mathrm{d}u = \dfrac{1}{x}\,\mathrm{d}x \\ v = -\dfrac{1}{x+1}. \end{cases}$

Do đó $I_1 = \left(-\dfrac{1}{x+1}(3 + \ln x)\right)\Big|_1^3 + \displaystyle\int_1^3 \frac{1}{x(x+1)}\,\mathrm{d}x$. Việc tính tích phân $\displaystyle\int_1^3 \frac{1}{x(x+1)}\,\mathrm{d}x$ hơi phức tạp.

Dùng hệ số điều chỉnh, ta có thể giải gọn hơn.

**Lời giải.** Dùng hệ số điều chỉnh $\alpha = 1$.

Đặt $\begin{cases} u = 3 + \ln x \\ \mathrm{d}v = \dfrac{1}{(x+1)^2}\,\mathrm{d}x \end{cases} \Rightarrow \begin{cases} \mathrm{d}u = \dfrac{1}{x}\,\mathrm{d}x \\ v = \dfrac{-1}{x+1} + 1 = \dfrac{x}{x+1} \end{cases}$

thì

$$I_1 = \left(\frac{x}{x+1}(3 + \ln x)\right)\Big|_1^3 - \int_1^3 \frac{1}{x+1}\,\mathrm{d}x = \frac{3}{4} + \frac{3}{4}\ln 3 - \ln|x+1|\Big|_1^3 = \frac{3}{4} + \frac{3}{4}\ln 3 - \ln 2. \quad \blacksquare$$

**Thí dụ 2.** *Tính tích phân*

$$I_2 = \int_0^1 x\ln(1 + x^2)\,\mathrm{d}x.$$

**Lời giải.** Dùng hệ số điều chỉnh $\alpha = \dfrac{1}{2}$, ta có thể giải gọn như sau:

Đặt $\begin{cases} u = \ln(x^2 + 1) \\ \mathrm{d}v = x\,\mathrm{d}x \end{cases} \Rightarrow \begin{cases} \mathrm{d}u = \dfrac{2x}{x^2+1}\,\mathrm{d}x \\ v = \dfrac{x^2}{2} + \dfrac{1}{2} = \dfrac{x^2+1}{2} \end{cases}$

thì

$$I_2 = \left(\frac{x^2+1}{2}\ln(x^2+1)\right)\Big|_0^1 - \int_0^1 x\,\mathrm{d}x = \ln 2 - \frac{x^2}{2}\Big|_0^1 = \ln 2 - \frac{1}{2}. \quad \blacksquare$$

**Thí dụ 3.** *Tính tích phân*

$$I_3 = \int_0^1 \frac{\ln(2x^2 + 4x + 1)}{(x+1)^3}\,\mathrm{d}x.$$

**Lời giải.** Dùng hệ số điều chỉnh $\alpha = 1$, ta có thể giải ngắn gọn như sau:

Đặt $\begin{cases} u = \ln(2x^2 + 4x + 1) \\ \mathrm{d}v = \dfrac{1}{(x+1)^3}\,\mathrm{d}x \end{cases} \Rightarrow \begin{cases} \mathrm{d}u = \dfrac{4x+4}{2x^2+4x+1}\,\mathrm{d}x \\ v = \dfrac{-1}{2(x+1)^2} + 1 = \dfrac{2x^2+4x+1}{2(x+1)^2}. \end{cases}$

Khi đó

$$I_3 = \left(\frac{2x^2+4x+1}{2(x+1)^2}\ln(2x^2+4x+1)\right)\Big|_0^1 - \int_0^1 \frac{2}{x+1}\,\mathrm{d}x = \frac{7}{8}\ln 7 - \int_0^1 \frac{2}{x+1}\,\mathrm{d}x = \frac{7}{8}\ln 7 - 2\ln|x+1|\Big|_0^1 = \frac{7}{8}\ln 7 - 2\ln 2. \quad \blacksquare$$

**Thí dụ 4.** *Tính tích phân*

$$I_4 = \int_{\frac{\pi}{4}}^{\frac{\pi}{2}} \frac{\ln(\sin x + \cos x)}{\sin^2 x}\,\mathrm{d}x.$$

*Phân tích.* Thông thường học sinh làm như sau:

Đặt $\begin{cases} u = \ln(\sin x + \cos x) \\ \mathrm{d}v = \dfrac{1}{\sin^2 x}\,\mathrm{d}x \end{cases} \Rightarrow \begin{cases} \mathrm{d}u = \dfrac{\cos x - \sin x}{\sin x + \cos x}\,\mathrm{d}x \\ v = -\cot x. \end{cases}$

Khi đó

$$I_4 = \bigl(-\cot x \ln(\sin x + \cos x)\bigr)\Big|_{\frac{\pi}{4}}^{\frac{\pi}{2}} + \int_{\frac{\pi}{4}}^{\frac{\pi}{2}} \frac{\cot x(\cos x - \sin x)}{\sin x + \cos x}\,\mathrm{d}x.$$

Sau đó để tính $\displaystyle\int_{\frac{\pi}{4}}^{\frac{\pi}{2}} \frac{\cot x(\cos x - \sin x)}{\sin x + \cos x}\,\mathrm{d}x$ ta phải dùng phương pháp đổi biến và rất phức tạp khi tính toán. Trong trường hợp này, kĩ thuật điều chỉnh hệ số giúp bài toán gọn hơn và đơn giản trong tính toán.

**Lời giải.** Sử dụng hệ số điều chỉnh $\alpha = -1$, ta có lời giải gọn như sau:

Đặt $\begin{cases} u = \ln(\sin x + \cos x) \\ \mathrm{d}v = \dfrac{1}{\sin^2 x}\,\mathrm{d}x \end{cases} \Rightarrow \begin{cases} \mathrm{d}u = \dfrac{\cos x - \sin x}{\sin x + \cos x}\,\mathrm{d}x \\ v = -\cot x - 1 = \dfrac{-\cos x - \sin x}{\sin x}. \end{cases}$

Ta có

$$\begin{aligned}
I_4 &= \bigl(-(\cot x + 1)\ln(\sin x + \cos x)\bigr)\Big|_{\frac{\pi}{4}}^{\frac{\pi}{2}} + \int_{\frac{\pi}{4}}^{\frac{\pi}{2}} \frac{\cos x - \sin x}{\sin x}\,\mathrm{d}x \\
&= 2\ln\sqrt{2} + (\ln|\sin x| - x)\Big|_{\frac{\pi}{4}}^{\frac{\pi}{2}} = 2\ln\sqrt{2} + \left(-\frac{\pi}{2}\right) - \left(\ln\frac{1}{\sqrt{2}} - \frac{\pi}{4}\right) = -\frac{\pi}{4} + 3\ln\sqrt{2}. \quad \blacksquare
\end{aligned}$$

*Nhận xét.* Kĩ thuật trên rất có hiệu quả khi tính các tích phân dạng

$$\int_\alpha^\beta \frac{\ln(a\sin x + b\cos x)}{\sin^2 x}\,\mathrm{d}x; \qquad \int_\alpha^\beta \frac{\ln(a\sin x + b\cos x)}{\cos^2 x}\,\mathrm{d}x$$

với cách chọn $\alpha = \dfrac{-a}{b}$ hoặc $\dfrac{a}{b}$.

**Thí dụ 5.** *Tính tích phân*

$$I_5 = \int_0^1 \frac{3x + 4}{(2x+1)^2(5x+3)}\,\mathrm{d}x.$$

**Lời giải.** Sử dụng hệ số điều chỉnh $\alpha = -\dfrac{5}{2}$.

Đặt $\begin{cases} u = \dfrac{3x+4}{5x+3} \\ \mathrm{d}v = \dfrac{1}{(2x+1)^2}\,\mathrm{d}x \end{cases} \Rightarrow \begin{cases} \mathrm{d}u = \dfrac{-11}{(5x+3)^2}\,\mathrm{d}x \\ v = -\dfrac{1}{2(2x+1)} - \dfrac{5}{2} = -\dfrac{5x+3}{2x+1}. \end{cases}$

Suy ra

$$\begin{aligned}
I_5 &= \left(-\frac{3x+4}{2x+1}\right)\Big|_0^1 - \int_0^1 \frac{11}{(2x+1)(5x+3)}\,\mathrm{d}x \\
&= \frac{5}{3} + 11\int_0^1 \left(\frac{5}{5x+3} - \frac{2}{2x+1}\right)\mathrm{d}x \\
&= \frac{5}{3} + \bigl(\ln|5x+3| - \ln|2x+1|\bigr)\Big|_0^1 = \frac{5}{3} + 11\ln\frac{8}{9}. \quad \blacksquare
\end{aligned}$$

Cuối cùng là một số bài tập với ý tưởng sử dụng kĩ thuật điều chỉnh hệ số giúp các bạn tự luyện tập.

## Bài tập tự luyện

Tính các tích phân sau:

1. $\displaystyle\int_2^3 \ln(x^2 - x)\,\mathrm{d}x$.
2. $\displaystyle\int_0^{\frac{\pi}{4}} \frac{\ln(\sin x + \cos x)}{\cos^2 x}\,\mathrm{d}x$.
3. $\displaystyle\int_0^{\frac{\pi}{4}} \frac{\ln(2\sin x + \cos x)}{\cos^2 x}\,\mathrm{d}x$.
4. $\displaystyle\int_1^e \frac{\ln(x^3 + 3x^2 + 3x - 2)}{(x+1)^4}\,\mathrm{d}x$.
5. $\displaystyle\int_{-1}^0 \frac{3x+1}{4x^3 + 28x^2 + 65x + 50}\,\mathrm{d}x$.
