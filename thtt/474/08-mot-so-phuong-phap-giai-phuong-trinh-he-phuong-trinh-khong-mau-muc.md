---
layout: thtt_article
title: "Một số phương pháp giải phương trình, hệ phương trình không mẫu mực"
slug: 08-mot-so-phuong-phap-giai-phuong-trinh-he-phuong-trinh-khong-mau-muc
section: "Diễn đàn dạy học Toán"
author: "Đặng Thanh Hải & Trần Tuyết Thanh (Học viện PK – KQ, Sơn Tây, Hà Nội)"
issue: 474
month: "12"
year: 2016
magazine_pages: "13–15"
pages: [15, 16, 17]
lang: vi
permalink: /thtt/474/08-mot-so-phuong-phap-giai-phuong-trinh-he-phuong-trinh-khong-mau-muc/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/474/photos/header-dd-day-hoc.webp' | relative_url }}" alt="Chuyên mục Diễn đàn dạy học Toán">
</figure>

Trong bài báo này, chúng tôi trình bày một số phương pháp giải phương trình và hệ phương trình không mẫu mực. Đây là dạng bài toán khó, thường được xuất hiện trong các câu phân loại của đề thi tuyển sinh Đại học, cao đẳng những năm gần đây và trong các kỳ thi chọn học sinh giỏi các cấp.

## I. Phương pháp lượng giác hóa

### Bài toán 1
Giải phương trình:

$$\sqrt{2(1 + \sqrt{1 - x^2})}\left[\sqrt{(1 + x)^3} - \sqrt{(1 - x)^3}\right] = 5x.$$

**Lời giải.** Điều kiện: $-1 \le x \le 1$. Đặt $x = \cos t$ với $0 \le t \le \pi$, khi đó ta có:

$$\sqrt{(1 + x)^3} = \sqrt{(1 + \cos t)^3} = \sqrt{8\cos^6 \frac{t}{2}} = 2\sqrt{2}\cos^3 \frac{t}{2};$$

$$\sqrt{(1 - x)^3} = \sqrt{(1 - \cos t)^3} = \sqrt{8\sin^6 \frac{t}{2}} = 2\sqrt{2}\sin^3 \frac{t}{2};$$

$$\sqrt{1 - x^2} = \sqrt{1 - \cos^2 t} = \sin t \quad (\text{do } 0 \le t \le \pi).$$

Thay vào phương trình ta được:

$$\sqrt{2(1 + \sin t)}\left[2\sqrt{2}\cos^3 \frac{t}{2} - 2\sqrt{2}\sin^3 \frac{t}{2}\right] = 5\cos t$$

$$\Leftrightarrow 4\left(\cos \frac{t}{2} + \sin \frac{t}{2}\right)\left(\cos \frac{t}{2} - \sin \frac{t}{2}\right)\left(\cos^2 \frac{t}{2} + \cos \frac{t}{2}\sin \frac{t}{2} + \sin^2 \frac{t}{2}\right) = 5\cos t$$

$$\Leftrightarrow 4\cos t\left(1 + \frac{1}{2}\sin t\right) = 5\cos t \Leftrightarrow \cos t(2\sin t - 1) = 0$$

$$\Leftrightarrow \left[\begin{aligned} &\cos t = 0 \\ &\sin t = \frac{1}{2} \end{aligned}\right. \Leftrightarrow \left[\begin{aligned} &x = \cos t = 0 \\ &x = \cos t = \frac{\sqrt{3}}{2} \\ &x = \cos t = -\frac{\sqrt{3}}{2} \end{aligned}\right.$$

Vậy phương trình có các nghiệm: $x = 0$, $x = \pm\dfrac{\sqrt{3}}{2}$.

### Bài toán 2
Giải hệ phương trình:

$$\begin{cases} 128x^2(4x^2 - 1)(8x^2 - 1)^2 + 1 - 2x = 0 & (1) \\ -\dfrac{1}{2} < x < 0 \end{cases}$$

**Lời giải.** Do $-\dfrac{1}{2} < x < 0 \Rightarrow -1 < 2x < 0$. Đặt $2x = \cos t$ với $\dfrac{\pi}{2} < t < \pi$.

$$\Rightarrow (1) \Leftrightarrow 32\cos^2 t(\cos^2 t - 1)(2\cos^2 t - 1)^2 + 1 - \cos t = 0$$

$$\Leftrightarrow -32\cos^2 t\sin^2 t\cos^2 2t + 1 - \cos t = 0$$

$$\Leftrightarrow -8\sin^2 2t\cos^2 2t + 1 - \cos t = 0$$

$$\Leftrightarrow -2\sin^2 4t + 1 - \cos t = 0 \Leftrightarrow \cos 8t - \cos t = 0$$

$$\Leftrightarrow \cos 8t = \cos t \Rightarrow \left[\begin{aligned} &8t = t + 2k\pi \\ &8t = -t + 2k\pi \end{aligned}\right. \Rightarrow \left[\begin{aligned} &t = \frac{2k\pi}{7} \\ &t = \frac{2k\pi}{9} \end{aligned}\right. \quad (k \in \mathbb{Z}).$$

- Với $$\begin{cases} t = \dfrac{2k\pi}{7} \\ \dfrac{\pi}{2} < t < \pi \end{cases} \Rightarrow \begin{cases} \dfrac{\pi}{2} < \dfrac{2k\pi}{7} < \pi \\ k \in \mathbb{Z} \end{cases} \Rightarrow \begin{cases} \dfrac{7}{4} < k < \dfrac{7}{2} \\ k \in \mathbb{Z} \end{cases} \Rightarrow \left[\begin{aligned} &k = 2 \\ &k = 3 \end{aligned}\right. \Rightarrow \left[\begin{aligned} &t = \frac{4\pi}{7} \\ &t = \frac{6\pi}{7} \end{aligned}\right. \Rightarrow \left[\begin{aligned} &x = \frac{1}{2}\cos \frac{4\pi}{7} \\ &x = \frac{1}{2}\cos \frac{6\pi}{7} \end{aligned}\right.$$
- Với $$\begin{cases} t = \dfrac{2k\pi}{9} \\ \dfrac{\pi}{2} < t < \pi \end{cases} \Rightarrow \begin{cases} \dfrac{\pi}{2} < \dfrac{2k\pi}{9} < \pi \\ k \in \mathbb{Z} \end{cases} \Rightarrow \begin{cases} \dfrac{9}{4} < k < \dfrac{9}{2} \\ k \in \mathbb{Z} \end{cases} \Rightarrow \left[\begin{aligned} &k = 3 \\ &k = 4 \end{aligned}\right. \Rightarrow \left[\begin{aligned} &t = \frac{2\pi}{3} \\ &t = \frac{8\pi}{9} \end{aligned}\right. \Rightarrow \left[\begin{aligned} &x = \frac{1}{2}\cos \frac{2\pi}{3} = -\frac{1}{4} \\ &x = \frac{1}{2}\cos \frac{8\pi}{9} \end{aligned}\right.$$

Vậy hệ có các nghiệm: $x = -\dfrac{1}{4}$, $x = \dfrac{1}{2}\cos\dfrac{4\pi}{7}$, $x = \dfrac{1}{2}\cos\dfrac{6\pi}{7}$, $x = \dfrac{1}{2}\cos\dfrac{8\pi}{9}$.

## II. Phương pháp hàm số

### Bài toán 3
Giải hệ phương trình:

$$\begin{cases} e^{x - y} = \dfrac{\sin x}{\sin y} \\ 10\sqrt{x^6 + 1} = 3(y^4 + 2) \\ \pi < x, y < \dfrac{5\pi}{4} \end{cases}$$

**Lời giải.** Từ phương trình thứ nhất của hệ ta có:

$$\frac{e^x}{e^y} = \frac{\sin x}{\sin y} \Leftrightarrow \frac{\sin x}{e^x} = \frac{\sin y}{e^y} \qquad (1)$$

Xét hàm số $f(t) = \dfrac{\sin t}{e^t}$ với $t \in \left(\pi; \dfrac{5\pi}{4}\right)$:

$$\Rightarrow f'(t) = \frac{e^t(\cos t - \sin t)}{e^{2t}} = \frac{\cos t - \sin t}{e^t} = \frac{\sqrt{2}\cos\left(t + \dfrac{\pi}{4}\right)}{e^t}.$$

Do $\pi < t < \dfrac{5\pi}{4} \Rightarrow \dfrac{5\pi}{4} < t + \dfrac{\pi}{4} < \dfrac{3\pi}{2} \Rightarrow \cos\left(t + \dfrac{\pi}{4}\right) < 0 \Rightarrow f'(t) < 0 \Rightarrow f(t)$ nghịch biến trên khoảng $\left(\pi; \dfrac{5\pi}{4}\right)$.

Vậy $(1) \Leftrightarrow f(x) = f(y) \Leftrightarrow x = y$.

Đặt $\begin{cases} u = \sqrt{x^2 + 1} \\ v = \sqrt{x^4 - x^2 + 1} \end{cases} \Rightarrow u^2 + v^2 = x^4 + 2$. Khi đó từ phương trình thứ hai của hệ ta có:

$$10uv = 3(u^2 + v^2) \Rightarrow 3u^2 - 10uv + 3v^2 = 0 \Rightarrow \left[\begin{aligned} &u = 3v \\ &u = \frac{v}{3} \end{aligned}\right.$$

- Nếu $u = 3v \Rightarrow \sqrt{x^2 + 1} = 3\sqrt{x^4 - x^2 + 1} \Rightarrow 9x^4 - 10x^2 + 8 = 0$: phương trình vô nghiệm.
- Nếu $u = \dfrac{v}{3} \Rightarrow v = 3u \Rightarrow \sqrt{x^4 - x^2 + 1} = 3\sqrt{x^2 + 1} \Rightarrow x^4 - 10x^2 - 8 = 0 \Rightarrow \begin{cases} \pi^2 < x^2 < \dfrac{25\pi^2}{16} \\ x^2 = 5 \pm \sqrt{33} \end{cases} \Rightarrow \begin{cases} \pi < x < \dfrac{5\pi}{4} \\ x^2 = 5 + \sqrt{33} \end{cases} \Rightarrow x = \sqrt{5 + \sqrt{33}}$.

Vậy hệ có nghiệm $x = y = \sqrt{5 + \sqrt{33}}$.

### Bài toán 4
Giải hệ phương trình:

$$\begin{cases} x^3 + 3x - 3 + \ln(x^2 - x + 1) = y \\ y^3 + 3y - 3 + \ln(y^2 - y + 1) = z \\ z^3 + 3z - 3 + \ln(z^2 - z + 1) = x \end{cases} \qquad (1)$$

**Lời giải.** Xét hàm số $f(t) = t^3 + 3t - 3 + \ln(t^2 - t + 1)$ ($t \in \mathbb{R}$). Ta có:

$$f'(t) = 3t^2 + 3 + \frac{2t - 1}{t^2 - t + 1} = 3t^2 + 1 + \frac{2t^2 + 1}{t^2 - t + 1} > 0, \quad \forall t \in \mathbb{R}.$$

Suy ra $f(t)$ là hàm đồng biến trên $\mathbb{R}$. Khi đó ta có:

$$(1) \Leftrightarrow \begin{cases} f(x) = y \\ f(y) = z \\ f(z) = x \end{cases} \Leftrightarrow x = y = z.$$

Khi đó hệ phương trình đã cho trở thành:

$$\begin{cases} x = y = z \\ x^3 + 3x - 3 + \ln(x^2 - x + 1) = x \end{cases} \Leftrightarrow \begin{cases} x = y = z \\ x^3 + 2x - 3 + \ln(x^2 - x + 1) = 0 \end{cases} \qquad (2)$$

Xét hàm số $g(x) = x^3 + 2x - 3 + \ln(x^2 - x + 1)$. Ta có:

$$g'(x) = 3x^2 + 2 + \frac{2x - 1}{x^2 - x + 1} = 3x^2 + \frac{2x^2 + 1}{x^2 - x + 1} > 0, \quad \forall x \in \mathbb{R}.$$

Suy ra hàm $g(x)$ đồng biến trên $\mathbb{R}$. Mặt khác ta có $g(1) = 0$. Suy ra hệ phương trình có nghiệm duy nhất $x = y = z = 1$.

## III. Phương pháp đánh giá bất đẳng thức

### Bài toán 5
Tìm tất cả các giá trị của tham số thực $a$ sao cho hệ phương trình sau có đúng $2017$ nghiệm:

$$\begin{cases} \cos 3x + \sqrt{2 - \cos^2 3x} = 2\left[1 + \sin^2(2a - 2y)\right] \\ \log_2(a - y) + 2\log_4(2\sqrt{y}) = \dfrac{1}{2}\log_2 y + 3\log_8(2x) \end{cases}$$

**Lời giải.** Điều kiện: $x > 0;\; y > 0;\; a - y > 0$.

Áp dụng bất đẳng thức Bunyakovsky ta có:

$$\cos 3x + \sqrt{2 - \cos^2 3x} = 1\cdot\cos 3x + 1\cdot\sqrt{2 - \cos^2 3x} \le \sqrt{1^2 + 1^2}\sqrt{\cos^2 3x + 2 - \cos^2 3x} = 2 \qquad (1)$$

Mặt khác hiển nhiên ta có:

$$2\left[1 + \sin^2(2a - 2y)\right] \ge 2 \qquad (2)$$

Từ $(1)$ và $(2)$ suy ra phương trình thứ nhất của hệ xảy ra khi và chỉ khi:

$$\cos 3x + \sqrt{2 - \cos^2 3x} = 2\left[1 + \sin^2(2a - 2y)\right] = 2 \Leftrightarrow \begin{cases} \cos 3x = 1 \\ \sin(2a - 2y) = 0 \end{cases} \qquad (3)$$

Biến đổi phương trình thứ hai của hệ ta được:

$$\log_2(a - y) + 1 + \frac{1}{2}\log_2 y = \frac{1}{2}\log_2 y + 1 + \log_2 x \Leftrightarrow \log_2(a - y) = \log_2 x \Leftrightarrow a - y = x \qquad (4)$$

Từ $(3), (4)$ và kết hợp với điều kiện suy ra hệ đã cho trở thành:

$$\begin{cases} x > 0;\; y > 0;\; a - y > 0 \\ \cos 3x = 1 \\ \sin(2a - 2y) = 0 \\ x = a - y \end{cases} \Leftrightarrow \begin{cases} x > 0;\; y > 0;\; a - y > 0 \\ x = \dfrac{2k\pi}{3} \; (k \in \mathbb{Z}) \\ a - y = \dfrac{m\pi}{2} \; (m \in \mathbb{Z}) \\ x = a - y \end{cases} \qquad (5)$$

Từ ba điều kiện cuối của $(5)$ ta có $x = \dfrac{2k\pi}{3} = \dfrac{m\pi}{2} > 0 \Rightarrow x = 2n\pi \; (n \in \mathbb{N}^*)$. Từ đó suy ra:

$$(5) \Leftrightarrow \begin{cases} y > 0 \\ x = 2n\pi \; (n \in \mathbb{N}^*) \\ y = a - x \end{cases}$$

Từ đó suy ra hệ phương trình đã cho có đúng $2017$ nghiệm khi và chỉ khi ứng với mỗi $x = 2n\pi$ ($n = \overline{1, 2017}$), $y = a - x > 0$; còn ứng với $x = 2n\pi$ ($n = 2018$) thì $a - x \le 0$.

Do vậy ta có: $2\cdot 2017\pi < a \le 2\cdot 2018\pi \Leftrightarrow 4034\pi < a \le 4036\pi$ là các giá trị cần tìm.

### Bài toán 6
Tìm nghiệm thực không âm của phương trình:

$$\log_4(1 + 4^x) - \log_9(9^x + 2^x) = 0.$$

**Lời giải.** Ta chứng minh khi $x \ge 0$ thì:

$$\log_4(1 + 4^x) > \log_9(9^x + 2^x) \qquad (1)$$

Thật vậy ta có:

$$(1) \Leftrightarrow \log_4(1 + 4^x) > \frac{\log_4(9^x + 2^x)}{\log_4 9} \Leftrightarrow \log_4(1 + 4^x)\cdot\log_4 9 > \log_4(9^x + 2^x)$$

$$\Leftrightarrow \log_4(1 + 4^x)^{\log_4 9} > \log_4(9^x + 2^x) \Leftrightarrow (1 + 4^x)^{\log_4 9} > 9^x + 2^x \qquad (2)$$

Ta có nhận xét sau: Nếu $a > 0, \alpha > 1$ thì:

$$\left(1 + \frac{1}{a}\right)^\alpha > 1 + \frac{1}{a} \Rightarrow \frac{(a + 1)^\alpha}{a^\alpha} > \frac{a + 1}{a} \Rightarrow (a + 1)^\alpha > a^\alpha + a^{\alpha - 1} \qquad (3)$$

Do $\begin{cases} 4^x \ge 4^0 = 1 > 0 \\ \log_4 9 > \log_4 4 = 1 \end{cases}$ nên áp dụng bất đẳng thức $(3)$ ta có:

$$(1 + 4^x)^{\log_4 9} > (4^x)^{\log_4 9} + (4^x)^{\log_4 9 - 1} = (4^{\log_4 9})^x + \frac{(4^{\log_4 9})^x}{4^x} = 9^x + \left(\frac{9}{4}\right)^x \ge 9^x + 2^x.$$

Bất đẳng thức $(2)$ được chứng minh. Vậy phương trình đã cho không có nghiệm không âm.

## Bài tập luyện tập

1. Giải và biện luận hệ phương trình:
   $$x^2 + a^2 = y^2 + b^2 = (x - b)^2 + (y - a)^2.$$
2. Tìm tất cả các giá trị của tham số thực $k$ sao cho phương trình:
   $$4^{-|x - k|}\log_{\sqrt{2}}(x^2 - 2x + 3) + 2^{-x^2 + 2x}\log_{\frac{1}{2}}\left[2|x - k| + 2\right] = 0$$
   có ba nghiệm phân biệt.
3. Giải hệ bất phương trình:
   $$\begin{cases} 4^{|x^2 - 8x + 12| - \log_4 7} = 7^{2y - 1} \\ |y - 3| - 3|y| - 2(y + 1)^2 \ge 1 \end{cases}$$
4. Giải hệ phương trình:
   $$\begin{cases} 2y^3 + 2x^2 + 3x + 3 = 0 \\ 2z^3 + 2y^2 + 3y + 3 = 0 \\ 2x^3 + 2z^2 + 3z + 3 = 0 \end{cases}$$
5. Giải hệ phương trình:
   $$\begin{cases} \dfrac{2x^2}{1 + x^2} = y \\[6pt] \dfrac{3y^3}{y^4 + y^2 + 1} = z \\[6pt] \dfrac{4z^4}{z^6 + z^4 + z^2 + 1} = x \end{cases}$$
