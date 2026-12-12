---
layout: thtt_article
title: "Một số gợi ý xác định số hạng tổng quát của dãy số thường gặp để giải các bài toán liên quan"
slug: "xac-dinh-so-hang-tong-quat-day-so-thuong-gap"
section: "Phương pháp giải toán"
author: "Nguyễn Anh Vũ (GV THPT chuyên Chu Văn An, Gia Lai)"
issue: 588
month: 6
year: 2026
magazine_pages: "31–42"
pages: "31–42"
lang: vi
permalink: /thtt/588/xac-dinh-so-hang-tong-quat-day-so-thuong-gap/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/588/photos/sec-phuong-phap.webp' | relative_url }}" alt="Chuyên mục Phương pháp giải toán">
</figure>

Cấp số cộng (CSC), cấp số nhân (CSN) là hai dãy số đặc biệt, việc xác định số hạng tổng quát của hai dãy số này đã được trình bày trong Chương trình Toán THPT. Thực tế, trong các kỳ thi học sinh giỏi các cấp, các kì thi Olympic 30/4, ... thì các bài toán về dãy số cho dưới dạng truy hồi nhưng không là CSC, CSN có yêu cầu cần xác định số hạng tổng quát thì việc xác định số hạng tổng quát không hề dễ. Thông thường, việc xác định số hạng tổng quát của một dãy số người ta dùng các công cụ vượt khỏi chương trình phổ thông hoặc đưa ra các kết quả số hạng tổng quát, rồi chứng minh quy nạp, điều này không tự nhiên. Với mong muốn, trên cơ sở kiến thức mà đối tượng học sinh phổ thông được học, bằng các phép biến đổi cơ bản, ta cũng dễ dàng tìm được số hạng tổng quát của dãy số. Chúng tôi hy vọng bài viết này sẽ cung cấp cho bạn đọc một số gợi ý xác định số hạng tổng quát của một số dãy số thường gặp trong các kỳ thi.

## 1.1. Cấp số cộng (CSC)

a) **Định nghĩa:** $$(u_n)$$ là CSC $$\Leftrightarrow u_{n+1} = u_n + d, \forall n \ge 1$$, trong đó $$d$$ là số không đổi.

b) **Số hạng tổng quát:** $$(u_n)$$ là CSC có số hạng đầu $$u_1$$ và công sai $$d$$ thì số hạng tổng quát của dãy là $$u_n = u_1 + (n - 1)d, \forall n \ge 1$$.

*Chứng minh:* Ta có $$u_{n+1} = u_n + d, \forall n \ge 1$$. Do đó $$u_n = u_{n-1} + d = u_{n-2} + 2d = \dots = u_1 + (n - 1)d$$.

c) **Tổng $$n$$ số hạng đầu tiên:** Nếu $$(u_n)$$ là CSC có số hạng đầu $$u_1$$ và công sai $$d$$ thì:

$$S_n = u_1 + u_2 + \dots + u_n = nu_1 + \frac{n(n - 1)}{2}d = \frac{n(u_1 + u_n)}{2}.$$

## 1.2. Cấp số nhân (CSN)

a) **Định nghĩa:** $$(u_n)$$ là CSN $$\Leftrightarrow u_{n+1} = u_n \cdot q, \forall n \ge 1$$, trong đó $$q$$ là số không đổi.

b) **Số hạng tổng quát:** $$(u_n)$$ là CSN có số hạng đầu $$u_1$$ và công bội $$q$$ thì $$u_n = u_1 \cdot q^{n-1}, \forall n \ge 1$$.

c) **Tổng $$n$$ số hạng đầu tiên:** Nếu $$(u_n)$$ là CSN có số hạng đầu $$u_1$$ và công bội $$q \ne 1$$ thì:

$$S_n = u_1 + u_2 + \dots + u_n = u_1 \frac{1 - q^n}{1 - q}.$$

*Nhận xét.* Cách chứng minh số hạng tổng quát của CSC, CSN ở trên có ý nghĩa định hướng tư duy trong bài toán xác định số hạng tổng quát ở THPT.

## 1.3. Một số kết quả có ý nghĩa gợi ý

### Kết quả 1

*Nếu dãy số $$(u_n)$$ thỏa mãn $$u_{n+1} = au_n + b, \forall n \ge 1$$, trong đó $$a, b$$ là hằng số, $$a \ne 1$$ thì $$u_n = v_n - \dfrac{b}{a - 1}, n = 1, 2, \dots$$ với $$(v_n)$$ là CSN có số hạng đầu $$v_1 = u_1 + \dfrac{b}{a - 1}$$, công bội $$a$$ và*

$$v_n = \left(u_1 + \frac{b}{a - 1}\right) a^{n-1}, \quad \forall n = 1, 2, \dots$$

*Đặc biệt $$a = 1$$ thì $$(u_n)$$ là CSC công sai $$b$$ và $$b = 0$$ thì $$(u_n)$$ là CSN công bội $$a$$.*

*Chứng minh.* Đặt $$v_n = u_n + \dfrac{b}{a - 1} \Rightarrow u_n = v_n - \dfrac{b}{a - 1}$$. Khi đó:

$$u_{n+1} = au_n + b \Leftrightarrow v_{n+1} - \frac{b}{a - 1} = a\left(v_n - \frac{b}{a - 1}\right) + b \Leftrightarrow v_{n+1} = av_n, \quad \forall n \ge 1.$$

Suy ra $$(v_n)$$ là CSN có $$v_1 = u_1 + \dfrac{b}{a - 1}$$ và công bội $$a$$.

#### Thí dụ áp dụng

**Thí dụ 1.1.** *Cho dãy số $$(u_n)$$ xác định bởi $$u_1 = 2$$, $$u_{n+1} = 3u_n + 1, \forall n \ge 1$$. Xác định số hạng tổng quát của dãy số $$(u_n)$$.*

*Lời giải.* Theo kết quả 1, ta có $$\dfrac{b}{a - 1} = \dfrac{1}{3 - 1} = \dfrac{1}{2}$$. Đặt $$v_n = u_n + \dfrac{1}{2}$$. Khi đó $$v_1 = \dfrac{5}{2}$$, $$v_{n+1} = 3v_n \Rightarrow v_n = \dfrac{5}{2} \cdot 3^{n-1} \Rightarrow u_n = \dfrac{5}{2} \cdot 3^{n-1} - \dfrac{1}{2}, n = 1, 2, \dots$$

**Thí dụ 1.2.** *Cho dãy số $$(u_n)$$ xác định bởi $$u_1 = 1$$, $$u_{n+1} = \dfrac{u_n}{u_n + 2}$$ ($$n \in \mathbb{N}^*$$). Tìm số hạng tổng quát $$u_n$$ của dãy.*

*Lời giải.* Dễ thấy $$u_n \ne 0, \forall n \ge 1$$. Khi đó $$\dfrac{1}{u_{n+1}} = 2\dfrac{1}{u_n} + 1$$. Đặt $$x_n = \dfrac{1}{u_n}$$ ta có $$x_1 = 1$$, $$x_{n+1} = 2x_n + 1$$. Theo kết quả 1: $$x_n = 2^n - 1 \Rightarrow u_n = \dfrac{1}{2^n - 1}, \forall n = 1, 2, \dots$$

**Thí dụ 1.3 (HSG lớp 11, Quảng Bình, vòng 2, năm học 2014–2015).** *Cho dãy số $$(u_n)$$ xác định bởi $$u_1 = 3$$, $$u_{n+1} = \dfrac{2n}{n + 1}u_n - \dfrac{1}{n + 1}$$ ($$n \in \mathbb{N}^*$$).*

a) *Tìm số hạng tổng quát $$u_n$$ của dãy.*

b) *Tìm $$n$$ để $$nu_n$$ là số chính phương.*

*Lời giải.* a) Biến đổi $$(n + 1)u_{n+1} = 2nu_n - 1$$. Đặt $$v_n = nu_n$$ ta có $$v_1 = 3$$, $$v_{n+1} = 2v_n - 1$$. Theo kết quả 1: $$v_n = 2^n + 1 \Rightarrow u_n = \dfrac{2^n + 1}{n}, n = 1, 2, \dots$$

b) $$nu_n = 2^n + 1 = m^2 \Leftrightarrow (m - 1)(m + 1) = 2^n$$. Suy ra $$m + 1 = 2^h$$, $$m - 1 = 2^k \Rightarrow 2^h - 2^k = 2 \Leftrightarrow 2^{h-1} - 2^{k-1} = 1 \Leftrightarrow k = 1, h = 2 \Rightarrow m = 3 \Rightarrow n = 3$$.

**Thí dụ 1.4 (HSG lớp 11, Bình Định, năm học 2015–2016).** *Cho dãy số $$(u_n)$$ xác định bởi $$u_1 = 10$$, $$(6 - u_n)(16 + u_{n+1}) = 96$$ ($$n \in \mathbb{N}^*$$).*

a) *Tìm số hạng tổng quát $$u_n$$ và tính $$\lim u_n$$.*

b) *Tính tổng $$S = \dfrac{1}{u_1} + \dfrac{1}{u_2} + \dots + \dfrac{1}{u_{2016}}$$.*

*Lời giải.* a) Ta có $$(6 - u_n)(16 + u_{n+1}) = 96 \Leftrightarrow 6u_{n+1} - 16u_n = u_n u_{n+1} \quad (1)$$. Dễ thấy $$u_n \ne 0, \forall n \ge 1$$. Chia hai vế cho $$u_n u_{n+1}$$: $$\dfrac{1}{u_{n+1}} = \dfrac{3}{8}\dfrac{1}{u_n} - \dfrac{1}{16}$$. Đặt $$v_n = \dfrac{1}{u_n}$$ ta có $$v_1 = \dfrac{1}{10}$$, $$v_{n+1} = \dfrac{3}{8}v_n - \dfrac{1}{16}$$. Theo kết quả 1:

$$v_n = \frac{1}{5}\left(\frac{3}{8}\right)^{n-1} - \frac{1}{10} \Rightarrow u_n = \frac{10}{2\left(\dfrac{3}{8}\right)^{n-1} - 1}, \quad \lim u_n = -10.$$

b) $$S_n = \sum_{k=1}^n v_k = \dfrac{8}{25}\left(1 - \left(\dfrac{3}{8}\right)^n\right) - \dfrac{n}{10} \Rightarrow S = \dfrac{8}{25}\left(1 - \left(\dfrac{3}{8}\right)^{2016}\right) - \dfrac{2016}{10}$$.

**Thí dụ 1.5.** *Cho dãy số $$(u_n)$$ xác định bởi $$u_1 = 2016$$, $$u_{n+1} = \dfrac{1 + u_n}{2 + u_n}$$ ($$n \in \mathbb{N}^*$$). Tìm số hạng tổng quát $$u_n$$ của dãy.*

*Lời giải.* Viết $$u_n u_{n+1} + 2u_{n+1} - u_n - 1 = 0$$. Đồng nhất dạng $$(u_n + \alpha)(u_{n+1} + \alpha) + a(u_{n+1} + \alpha) + b(u_n + \alpha) = 0$$, chọn $$\alpha = \dfrac{1 + \sqrt{5}}{2} \Rightarrow a = \dfrac{3 - \sqrt{5}}{2}$$, $$b = \dfrac{-3 - \sqrt{5}}{2}$$. Đặt $$v_n = \dfrac{1}{u_n + \dfrac{1 + \sqrt{5}}{2}}$$, ta có:

$$v_1 = \frac{2}{4033 + \sqrt{5}}, \qquad v_{n+1} = \frac{3 - \sqrt{5}}{3 + \sqrt{5}}v_n + \frac{3 - \sqrt{5}}{2}.$$

Theo kết quả 1:

$$v_n = \left(\frac{\sqrt{5} - 4033}{5 + 4033\sqrt{5}}\right)\left(\frac{3 - \sqrt{5}}{3 + \sqrt{5}}\right)^{n-1} + \frac{1}{\sqrt{5}},$$

$$u_n = \frac{(5 + 4033\sqrt{5})(3 + \sqrt{5})^{n-1}}{(\sqrt{5} - 4033)(3 - \sqrt{5})^{n-1} + (\sqrt{5} + 4033)(3 + \sqrt{5})^{n-1}} - \frac{1 + \sqrt{5}}{2}.$$

**Thí dụ 1.6 (Olympic 30/04/2003).** *Cho dãy số $$(u_n)$$ xác định bởi $$u_1 = \sqrt{3}$$, $$u_{n+1} = \dfrac{u_n + \sqrt{2} - 1}{1 + (1 - \sqrt{2})u_n}$$ ($$n \in \mathbb{N}^*$$). Tìm số hạng $$u_{2003}$$.*

*Lời giải.* Viết $$u_{n+1}u_n - (\sqrt{2} + 1)u_{n+1} + (\sqrt{2} + 1)u_n + 1 = 0$$. Chọn $$\alpha = i$$, đặt $$v_n = \dfrac{1}{u_n + i}$$:

$$v_1 = \frac{1}{\sqrt{3} + i}, \qquad v_{n+1} = \frac{\sqrt{2} + 1 + i}{\sqrt{2} + 1 - i}v_n - \frac{1}{\sqrt{2} + 1 - i}.$$

Theo kết quả 1 và công thức Moivre với $$\sqrt{2} + 1 \pm i = \sqrt{4 + 2\sqrt{2}}\left(\cos\dfrac{\pi}{8} \pm i\sin\dfrac{\pi}{8}\right)$$, rút gọn được:

$$u_n = \tan\left(\frac{(n - 1)\pi}{8} + \frac{\pi}{3}\right), \quad \forall n \ge 1 \Rightarrow u_{2003} = \tan\left(\frac{2002\pi}{8} + \frac{\pi}{3}\right) = -(2 + \sqrt{3}).$$

*(Nhận xét: Ngoài cách trên có thể nhận ra $$\tan\dfrac{\pi}{8} = \sqrt{2} - 1$$ nên $$u_{n+1} = \dfrac{u_n + \tan\frac{\pi}{8}}{1 - u_n\tan\frac{\pi}{8}}$$ rồi quy nạp).*

**Thí dụ 1.7.** *Cho dãy số $$(u_n)$$ xác định bởi $$u_1 = 3$$, $$u_{n+1} = \dfrac{5u_n - 4}{u_n + 1}$$ ($$n \in \mathbb{N}^*$$). Tìm số hạng $$u_{2016}$$.*

*Lời giải.* Biến đổi $$(u_n - 2)(u_{n+1} - 2) + 3(u_{n+1} - 2) - 3(u_n - 2) = 0$$. Dễ thấy $$u_n \ne 2, \forall n$$. Do đó:

$$\frac{1}{u_{n+1} - 2} = \frac{1}{u_n - 2} + \frac{1}{3} \Rightarrow \frac{1}{u_n - 2} = 1 + \frac{n - 1}{3} = \frac{n + 2}{3} \Rightarrow u_n = \frac{2n + 7}{n + 2} \Rightarrow u_{2016} = \frac{4039}{2018}.$$

### Kết quả 2

*Cho dãy số $$(u_n)$$ thỏa mãn $$u_{n+1} = au_n + x_n, \forall n \ge 1$$, trong đó $$a$$ là hằng số và $$x_n$$ là hàm số theo biến $$n$$. Ta có số hạng tổng quát $$u_n = c \cdot a^n + v_n \cdot a^n, \forall n = 1, 2, \dots$$, trong đó*

$$v_n = v_1 + \frac{1}{a}\left(\frac{x_1}{a} + \frac{x_2}{a^2} + \dots + \frac{x_{n-1}}{a^{n-1}}\right), \quad \forall n = 2, 3, \dots$$

*và $$v_1, c$$ là hằng số được xác định dựa vào giả thiết của bài toán.*

*Nhận xét:*
1) Nếu $$a = 1$$ thì cộng sai phân liên tiếp.
2) Nếu $$(x_n)$$ là CSN có số hạng đầu $$x_1$$ và công bội $$q \ne a$$ thì $$u_n = v_n - \dfrac{1}{a - q}x_n$$ với $$(v_n)$$ là CSN công bội $$a$$, $$v_1 = u_1 + \dfrac{x_1}{a - q}$$.
3) Nếu $$(x_n)$$ là CSN có công bội $$q = a$$ thì $$u_n = a^{n-1}u_1 + (n - 1)x_1 a^{n-2}$$.

#### Các ví dụ áp dụng

**Thí dụ 2.1.** *Cho dãy số $$(u_n)$$ xác định bởi $$u_1 = 5$$, $$u_{n+1} = 3u_n - 2^n$$ ($$n \in \mathbb{N}^*$$). Tìm $$u_n$$.*

*Lời giải.* Áp dụng Kết quả 2 với $$a = 3, x_n = -2^n$$, ta tìm được $$u_n = 3^n + 2^n, \forall n \ge 1$$.

**Thí dụ 2.2.** *Cho $$u_1 = 4$$, $$u_{n+1} = u_n + 2n + 3$$ ($$n \in \mathbb{N}^*$$). Chứng minh $$u_n$$ là số chính phương với mọi $$n$$.*

*Lời giải.* Cộng $$n - 1$$ đẳng thức $$u_{k+1} - u_k = 2k + 3$$: $$u_n = 4 + (5 + 7 + \dots + (2n + 1)) = (n + 1)^2$$.

**Thí dụ 2.3 (Olympic Toán Sinh viên, 2013).** *Cho $$x_1 = a$$ và $$(n + 1)^2 x_{n+1} = n^2 x_n + 2n + 1, \forall n \ge 1$$. Tìm $$\lim_{n \to +\infty} x_n$$.*

*Lời giải.* Đặt $$y_n = n^2 x_n$$, ta có $$y_1 = a$$, $$y_{n+1} = y_n + 2n + 1 \Rightarrow y_n = a + n^2 - 1 \Rightarrow x_n = \dfrac{n^2 + a - 1}{n^2} \Rightarrow \lim_{n \to +\infty} x_n = 1$$.

**Thí dụ 2.4 (Olympic Toán Sinh viên Toàn quốc, 2004).** *Cho $$x_1 = 0$$ và $$x_{n+1} = \dfrac{x_n}{2004} + (-1)^{n+1}, \forall n \ge 1$$. Tìm $$\lim_{n \to +\infty} x_n^2$$.*

*Lời giải.* Đặt $$y_n = -(-1)^n$$ (CSN công bội $$q = -1$$). Theo nhận xét 2 của kết quả 2:

$$x_n = \frac{2004}{2005}\left(\frac{1}{2004}\right)^{n-1} + \frac{2004}{2005}(-1)^n \Rightarrow \lim_{n \to +\infty} x_n^2 = \left(\frac{2004}{2005}\right)^2.$$

**Thí dụ 2.5 (Olympic Toán Sinh viên Toàn quốc, 2012).** *Cho $$a_{n+1} = \dfrac{n + 1}{n}a_n - \dfrac{2}{n}$$, $$a_1 = \alpha$$. Tìm $$\alpha$$ để dãy $$(a_n)$$ có giới hạn hữu hạn.*

*Lời giải.* Chia hai vế cho $$n + 1$$, đặt $$u_n = \dfrac{a_n}{n}$$, ta có $$u_{n+1} = u_n - 2\left(\dfrac{1}{n} - \dfrac{1}{n + 1}\right) \Rightarrow u_n = \alpha - \dfrac{2(n - 1)}{n} \Rightarrow a_n = (\alpha - 2)n + 2$$. Dãy có giới hạn hữu hạn $$\Leftrightarrow \alpha = 2$$.

### Kết quả 3

*Nếu dãy số $$(u_n)$$ thỏa mãn $$u_1 = \alpha, u_2 = \beta, u_{n+2} - (a + b)u_{n+1} + abu_n = 0, \forall n \ge 1$$ ($$a, b$$ là hằng số, $$a \ne b$$, kể cả số phức) thì đặt $$v_n = u_{n+1} - bu_n$$ ta có $$v_{n+1} = av_n$$ và thu được:*

$$u_n = \frac{\beta - \alpha a}{b - a}b^{n-1} - \frac{\beta - \alpha b}{b - a}a^{n-1}, \quad n = 1, 2, \dots$$

*Nếu $$a = b$$ thì $$u_n = \alpha a^{n-1} + (n - 1)(\beta - \alpha a)a^{n-2}, \forall n \ge 1$$.*

#### Các ví dụ áp dụng

**Thí dụ 3.1 (Dãy Fibonacci).** *Cho $$u_1 = u_2 = 1$$, $$u_{n+2} = u_{n+1} + u_n$$. Tìm $$u_n$$.*

*Lời giải.* Chọn $$a = \dfrac{1 - \sqrt{5}}{2}$$, $$b = \dfrac{1 + \sqrt{5}}{2}$$. Theo kết quả 3:

$$u_n = \frac{1}{\sqrt{5}}\left[\left(\frac{1 + \sqrt{5}}{2}\right)^n - \left(\frac{1 - \sqrt{5}}{2}\right)^n\right], \quad \forall n = 1, 2, \dots$$

**Thí dụ 3.2.** *Cho $$u_1 = u_2 = 1$$, $$u_{n+2} = 2u_{n+1} - 2u_n$$. Tìm $$u_n$$.*

*Lời giải.* Chọn $$a = 1 - i, b = 1 + i$$. Theo kết quả 3:

$$u_n = \frac{1}{2}\left[(1 + i)^{n-1} + (1 - i)^{n-1}\right] = (\sqrt{2})^{n-1}\cos\frac{(n - 1)\pi}{4}, \quad \forall n = 1, 2, \dots$$

**Thí dụ 3.3.** *Cho $$x_0 = 0$$, $$x_{n+1} = 5x_n + \sqrt{24x_n^2 + 1}$$.*

a) *Chứng minh mọi số hạng của dãy đều là số nguyên.*

b) *Tìm số hạng tổng quát của dãy số.*

*Lời giải.* a) Bình phương hai vế thu được $$x_{n+1}^2 - 10x_{n+1}x_n + x_n^2 - 1 = 0$$. Tương tự $$x_{n-1}^2 - 10x_{n-1}x_n + x_n^2 - 1 = 0$$. Theo Viète suy ra $$x_{n+1} + x_{n-1} = 10x_n$$, do đó mọi số hạng là số nguyên.

b) Áp dụng kết quả 3 với $$a = 5 - 2\sqrt{6}, b = 5 + 2\sqrt{6}$$:

$$x_n = \frac{1}{4\sqrt{6}}\left((5 + 2\sqrt{6})^n - (5 - 2\sqrt{6})^n\right), \quad n = 0, 1, \dots$$

**Thí dụ 3.4 (HSG Bungari, 2000).** *Cho $$x_1 = 1, x_2 = a > 0$$, $$x_{n+2} = \sqrt[3]{x_{n+1}^2 x_n}$$. Chứng minh dãy hội tụ và tính giới hạn.*

*Lời giải.* Đặt $$u_n = \ln x_n$$, ta có $$u_1 = 0, u_2 = \ln a$$, $$u_{n+2} - \dfrac{2}{3}u_{n+1} - \dfrac{1}{3}u_n = 0$$. Theo kết quả 3:

$$u_n = \frac{9}{4}\ln a \cdot \left(-\frac{1}{3}\right)^n + \frac{3}{4}\ln a \Rightarrow \lim_{n \to +\infty} x_n = a^{\frac{3}{4}}.$$

### Kết quả 4

*Nếu dãy số $$(u_n)$$ thỏa mãn $$u_{n+1} = x_n u_n + y_n, \forall n \ge 1$$ ($$x_n \ne 0, \forall n$$) thì $$u_n = z_n \cdot x_1 x_2 \cdots x_{n-1}, \forall n \ge 2$$, trong đó $$(z_n)$$ thỏa mãn*

$$z_{n+1} - z_n = \frac{y_n}{x_1 x_2 \cdots x_n}, \quad \forall n = 1, 2, \dots$$

#### Các ví dụ áp dụng

**Thí dụ 4.1 (Olympic Toán Sinh viên Toàn quốc, 2012).** *Cho $$a_{n+1} = \dfrac{n + 1}{n}a_n - \dfrac{2}{n}$$, $$a_1 = \alpha$$. Tìm $$\alpha$$ để $$(a_n)$$ có giới hạn hữu hạn.*

*Lời giải.* Đặt $$x_n = \dfrac{n + 1}{n}, y_n = -\dfrac{2}{n} \Rightarrow z_{n+1} - z_n = \dfrac{-2}{n(n + 1)} \Rightarrow z_n = z_1 - \dfrac{2(n - 1)}{n} \Rightarrow a_n = n\alpha - 2(n - 1)$$. Hội tụ $$\Leftrightarrow \alpha = 2$$.

**Thí dụ 4.2 (HSG Gia Lai, năm học 2012–2013, bảng A).** *Cho $$a_1 = \alpha$$, $$a_{n+1} = \dfrac{(n + 2)a_n + 2013}{n}, \forall n \ge 1$$.*

a) *Tìm số hạng tổng quát của dãy $$(a_n)$$.*

b) *Tìm $$\alpha$$ để dãy $$(a_n)$$ có giới hạn hữu hạn và tính giới hạn đó.*

*Lời giải.* a) Đặt $$x_n = \dfrac{n + 2}{n}, y_n = \dfrac{2013}{n}$$. Ta có $$\dfrac{y_n}{x_1 x_2 \cdots x_n} = \dfrac{4026}{n(n + 1)(n + 2)}$$. Suy ra $$z_n = z_1 + \dfrac{2013}{2}\left(\dfrac{n^2 + n - 2}{n(n + 1)}\right)$$ và:

$$a_n = \alpha \cdot \frac{n(n + 1)}{2} + \frac{2013}{4}(n^2 + n - 2) = \frac{(2\alpha + 2013)n(n + 1)}{4} - \frac{2013}{2}.$$

b) Dãy có giới hạn hữu hạn $$\Leftrightarrow 2\alpha + 2013 = 0 \Leftrightarrow \alpha = -\dfrac{2013}{2}$$, khi đó $$\lim_{n \to +\infty} a_n = -\dfrac{2013}{2}$$.

**Thí dụ 4.3.** *Cho $$a_1 = 1, a_2 = 1$$, $$a_{n+2} = \dfrac{2(n + 1)}{n + 2}a_{n+1} - \dfrac{n}{n + 2}a_n + \dfrac{n + 1}{n + 2}, \forall n \ge 1$$. Tìm tất cả các giá trị $$n$$ sao cho $$a_n = n$$.*

*Lời giải.* Đặt $$u_n = (n + 1)a_{n+1} - na_n$$, ta có $$u_1 = 1, u_{n+1} = u_n + n + 1 \Rightarrow u_n = \dfrac{n(n + 1)}{2}$$. Do đó $$a_{n+1} = \dfrac{n}{n + 1}a_n + \dfrac{n}{2}$$. Áp dụng Kết quả 4 thu được $$a_n = \dfrac{n^3 - n + 6}{6n}$$. Giải $$a_n = n \Leftrightarrow (n^2 - 1)(n - 6) = 0 \Leftrightarrow n \in \{1; 6\}$$.

### Kết quả 5

*Cho dãy số $$(x_n)$$ thỏa mãn $$x_1 = \alpha, x_2 = \beta, x_{n+2} x_n = x_{n+1}^2 + a$$ ($$x_n \ne 0, \forall n$$). Trừ hai đẳng thức liên tiếp ta có:*

$$\frac{x_{n+1}}{x_{n+2} + x_n} = \frac{x_n}{x_{n+1} + x_{n-1}} = \dots = \frac{x_2}{x_3 + x_1} = \frac{\alpha\beta}{\alpha^2 + \beta^2 + a} := m.$$

*Suy ra $$m(x_{n+2} + x_n) = x_{n+1}, \forall n \ge 1$$, đưa về Kết quả 3.*

#### Các ví dụ áp dụng

**Thí dụ 5.1 (Spain Mathematical Olympiad 2012).** *Cho $$x_1 = 1, x_2 = 5, x_n = \dfrac{x_{n-1}^2 + 4}{x_{n-2}}, \forall n \ge 3$$. Chứng minh $$x_n \in \mathbb{Z}$$ và tìm $$x_n$$.*

*Lời giải.* Theo Kết quả 5: $$x_{n+2} - 6x_{n+1} + x_n = 0$$ (chú ý dấu truy hồi $$x_{n+2} - 6x_{n+1} - x_n = 0$$ theo đề $$x_n x_{n-2} = x_{n-1}^2 + 4$$ cho $$m = \frac{5}{1+25+4} = \frac{1}{6}$$, tức $$x_{n+2} + x_n = 6x_{n+1}$$). Với $$x_{n+2} - 6x_{n+1} - x_n = 0$$, ta thu được $$x_n = \dfrac{1}{2\sqrt{10}}\left[(2 + \sqrt{10})(3 + \sqrt{10})^{n-1} - (2 - \sqrt{10})(3 - \sqrt{10})^{n-1}\right]$$.

**Thí dụ 5.2 (HSG Quốc gia, năm 1997, bảng A).** *Hỏi có bao nhiêu hàm số $$f: \mathbb{N}^* \to \mathbb{N}^*$$ thỏa mãn: 1) $$f(1) = 1$$; 2) $$f(n)f(n + 2) = (f(n + 1))^2 + 1997, \forall n \in \mathbb{N}^*$$.*

*Lời giải.* Đặt $$f(2) = \beta \in \mathbb{N}^*$$ và $$x_n = f(n)$$. Theo Kết quả 5: $$x_{n+2} - \left(\dfrac{1998}{\beta} + \beta\right)x_{n+1} + x_n = 0$$. Do $$x_n \in \mathbb{N}^*$$ nên $$\beta$$ là ước tự nhiên của $$1998 = 2 \cdot 3^3 \cdot 37$$. Ứng với mỗi ước $$\beta$$ của $$1998$$ ta có một hàm $$f$$ thỏa mãn. Vậy có $$2 \cdot 4 \cdot 2 = 16$$ hàm số thỏa mãn yêu cầu bài toán.

**Thí dụ 5.3 (Bulgaria 1978).** *Cho dãy số $$(a_n)$$ xác định như sau: $$a_1, a_2, \dfrac{a_1^2 + a_2^2 + a}{a_1 a_2} \in \mathbb{Z}$$, $$a_n \ne 0$$, $$a_{n+2} = \dfrac{a_{n+1}^2 + a}{a_n}$$. Chứng minh dãy gồm toàn số nguyên.*

*Lời giải.* Theo Kết quả 5: $$a_{n+2} = \dfrac{a_1^2 + a_2^2 + a}{a_1 a_2}a_{n+1} - a_n, \forall n \ge 1$$. Suy ra $$a_n \in \mathbb{Z}, \forall n \in \mathbb{N}^*$$.

## Bài tập rèn luyện

1. Cho $$u_1 = 2, u_{n+1} = \dfrac{2u_n + 1}{u_n + 1}$$ ($$n \in \mathbb{N}^*$$). Tìm số hạng tổng quát $$u_n$$ của dãy.
2. *(HSG TP. Hà Nội 2011–2012)* Cho $$u_1 = 1, u_{n+1} = u_n + n$$. Tìm $$\lim\dfrac{u_n}{u_{n+1}}$$.
3. *(Đề đề nghị Olympic 30/04/2013)* Cho $$x_1 = 1, x_{n+1} = \dfrac{-14x_n - 51}{5x_n + 18}$$. Tìm $$x_{2013}$$ và tính $$\lim x_n$$.
4. *(HSG Toán 12 Bình Định 2015–2016)* Xác định công thức tổng quát của dãy $$u_1 = 1, u_n = 3u_{n-1} - 2^n + n, n \ge 2$$.
5. *(Đề đề nghị Olympic 30/04/2013)* Tìm giới hạn của dãy $$x_1 > 0, 3(n + 2)x_{n+1}^2 = 2(n + 1)x_n^2 + n + 4, n \ge 1$$.
6. *(HSG Quốc gia 2000–2001, bảng B)* Cho $$x_1 = \dfrac{2}{3}, x_{n+1} = \dfrac{x_n}{2(2n + 1)x_n + 1}$$. Tính tổng $$2001$$ số hạng đầu tiên của $$(x_n)$$.
7. *(HSG Quốc gia 2004, bảng A)* Cho $$x_1 = 1, x_{n+1} = \dfrac{(2 + \cos 2\alpha)x_n + \cos^2\alpha}{(2 - 2\cos 2\alpha)x_n + 2 - \cos 2\alpha}$$. Tìm $$\alpha$$ để $$y_n = \sum_{k=1}^{n} \dfrac{1}{2x_k + 1}$$ có giới hạn hữu hạn khi $$n \to +\infty$$ và tính giới hạn đó.
8. *(HSG Quốc gia 1984)* Cho $$u_1 = 1, u_2 = 2, u_{n+1} = 3u_n - u_{n-1}$$. Tìm giới hạn $$v_n = \operatorname{arccot} u_1^2 + \dots + \operatorname{arccot} u_n^2$$.
9. *(Đề đề nghị Olympic 30/04/2000)* Cho $$u_1 = 2, u_2 = 8, u_{n+1} = 4u_n - u_{n-1}$$. Tìm giới hạn $$S_n = \operatorname{arccot} u_1^2 + \dots + \operatorname{arccot} u_n^2$$.
10. *(Đề đề nghị vô địch Sinh viên Moskva 1982)* Cho $$x_0 = 1982, x_{n+1} = \dfrac{1}{4 - 3x_n}$$. Tìm $$\lim_{n \to +\infty} x_n$$.
11. *(HSG Quốc gia 2002–2003, bảng B)* Cho $$\alpha \ne 0$$ và $$x_1 = 0, x_{n+1}(x_n + \alpha) = \alpha + 1$$. a) Tìm $$x_n$$. b) Chứng minh $$(x_n)$$ có giới hạn hữu hạn và tính giới hạn đó.
12. *(Đề đề nghị Olympic 30/04/2011)* Cho $$a_0 = \dfrac{1}{\cos 2\alpha}, a_n = \dfrac{a_{n-1} + 1 - \tan^2\alpha}{\cos 2\alpha \cdot a_{n-1} + 1}$$ ($$-\dfrac{\pi}{2} < \alpha < \dfrac{\pi}{2}$$). Tìm $$a_n$$ và giới hạn của dãy.
13. *(Đề vô địch Kiev)* Cho $$a_1 = 2, a_{n+1} = 4 - \dfrac{3}{a_n}$$. Chứng minh $$(a_n)$$ có giới hạn hữu hạn và tính giới hạn đó.
14. *(Đề HSG Gia Lai 2008–2009)* Cho $$x_0 = 2, x_{n+1} = \dfrac{2x_n + 1}{x_n + 2}$$. a) Tìm $$\lim_{n \to +\infty} x_n$$. b) Chứng minh $$x_1 + x_2 + \dots + x_{2008} < 2009$$.
15. *(Olympic Toán Sinh viên Toàn quốc 2001)* Cho $$p > 0, q > 0, p + q < 1$$ và dãy không âm $$(x_n)$$ thỏa $$x_{n+2} \le px_{n+1} + qx_n$$. Chứng minh $$(x_n)$$ hội tụ và tìm giới hạn.
16. *(Đề đề nghị Olympic 30/04/2003)* Cho $$u_0 = 2003, 2^n u_{n+1} = \lvert 2^n u_n - 1 \rvert$$. Chứng minh dãy hội tụ và tìm giới hạn.
17. *(HSG Quốc gia 1998, bảng B)* Cho $$a, b \in \mathbb{Z}$$, $$a_0 = a, a_1 = b, a_2 = 2b - a + 2, a_{n+3} = 3a_{n+2} - 3a_{n+1} + a_n$$. a) Tìm $$a_n$$. b) Tìm $$a, b$$ để $$a_n$$ là số chính phương với mọi $$n \ge 1998$$.
18. *(HSG Quốc gia 1997, bảng B)* Cho $$a_0 = 1, a_1 = 45, a_{n+2} = 45a_{n+1} - 7a_n$$. a) Tính số ước dương của $$a_{n+1}^2 - a_n a_{n+2}$$ theo $$n$$. b) Chứng minh $$1997a_n^2 + 4 \cdot 7^{n+1}$$ là số chính phương với mọi $$n$$.
19. *(HSG Quốc gia 1999, bảng A)* Cho $$x_0 = 1, x_1 = 4, x_{n+2} = 3x_{n+1} - x_n$$; $$y_0 = 1, y_1 = 2, y_{n+2} = 3y_{n+1} - y_n$$. 1) Chứng minh $$x_n^2 - 5y_n^2 + 4 = 0$$. 2) Nếu $$a, b \in \mathbb{N}^*$$ thỏa $$a^2 - 5b^2 + 4 = 0$$ thì tồn tại $$k \in \mathbb{N}$$ sao cho $$x_k = a, y_k = b$$.
20. Cho $$x_1 = x_2 = 1, x_3 = 2, x_{n+3} = x_{n+2} - \dfrac{2}{3}x_{n+1} + \dfrac{1}{2}x_n$$. Xác định $$x_n$$.
21. Cho $$u_0 = 0, u_{n+1} = 2u_n + \sqrt{3u_n^2 - 2}$$. Tìm số hạng tổng quát.
22. Cho $$u_1 = 2, u_{n+1} = 3u_n + 2n^3 - 9n^2 + 9n - 3$$. Chứng minh với mọi số nguyên tố $$p$$ thì $$u_1 + u_2 + \dots + u_{p-1} \;\vdots\; p$$.
23. *(HSG Quốc gia 2011)* Cho $$u_0 = 1, u_1 = -1, u_n = 6u_{n-1} + 5u_{n-2}$$. Chứng minh $$u_{2012} - 2010$$ chia hết cho $$2011$$.
24. Cho $$a_n \in (0; 1)$$ và $$a_{n+1}(1 - a_n) = \dfrac{1}{4}, \forall n \in \mathbb{Z}^+$$. a) Chứng minh $$a_n > \dfrac{1}{2} - \dfrac{1}{2n}$$. b) Chứng minh $$(a_n)$$ có giới hạn và tìm giới hạn đó.
25. *(Đề đề nghị Olympic 30/4/2012)* Cho $$x_1 = 1, x_2 = 2012, x_{n+2} = \sqrt[3]{x_{n+1}^2 x_n}$$. Chứng minh $$(x_n)$$ hội tụ và tính giới hạn.
26. *(Bulgaria 1999)* Cho dãy số nguyên $$(x_n)$$ thỏa $$(n - 1)x_{n+1} = (n + 1)x_n - 2(n - 1)$$ và $$x_{1999} \;\vdots\; 2000$$. Tìm $$n \ge 2$$ nhỏ nhất sao cho $$x_n \;\vdots\; 2000$$.
27. Cho $$a_1 = a_2 = 1$$ và $$a_{n+2} = \dfrac{a_{n+1}^2 + 1}{a_n}$$. Xác định số hạng tổng quát của dãy.
