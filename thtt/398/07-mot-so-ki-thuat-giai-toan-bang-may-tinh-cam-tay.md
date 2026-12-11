---
layout: thtt_article
title: "Một số kĩ thuật giải toán bằng máy tính cầm tay"
slug: "07-mot-so-ki-thuat-giai-toan-bang-may-tinh-cam-tay"
section: "Diễn đàn dạy học toán"
author: "Phan Tấn Vinh (GV THPT Nguyễn Du, Châu Đức, Bà Rịa – Vũng Tàu)"
issue: 398
month: "08"
year: 2010
magazine_pages: "11–13"
pages: "11–13"
lang: vi
permalink: /thtt/398/07-mot-so-ki-thuat-giai-toan-bang-may-tinh-cam-tay/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/398/photos/header-dien-dan.webp' | relative_url }}" alt="Diễn đàn dạy học toán">
</figure>

Bài viết giới thiệu một số kĩ thuật đặc biệt giải toán trên máy tính cầm tay về Số học, Đại số và Giải tích, với phần lớn thí dụ lấy từ các đề thi học sinh giỏi giải toán trên máy tính cầm tay.

### Vấn đề 1. Kĩ thuật xử lí tràn màn hình

Kết hợp tính máy, tính tay (tách phần lớn và phần nhỏ) hoặc dự đoán quy luật rồi chứng minh bằng quy nạp.

- **Thí dụ 1.** *Tính chính xác $A = 123456789^2$.*
  Ta tách $A = (12345\times 10^4 + 6789)^2 = 12345^2\times 10^8 + 2\cdot 12345\cdot 6789\times 10^4 + 6789^2$. Bấm máy: $12345^2 = 152399025$, $2\cdot 12345\cdot 6789 = 167620410$, $6789^2 = 46090521$. Cộng tay được $A = 15241578750190521$. $\square$
- **Thí dụ 2.** *Tính chính xác $S = 1\times 1! + 2\times 2! + \dots + 16\times 16!$.*
  Vì $n\cdot n! = (n+1)! - n!$ nên $S = 17! - 1$. Tính $17! = 13!\times 57120 = (6227\times 10^6 + 208\times 10^2)\times 5712\times 10 = 355687428096000$, suy ra $S = 355687428095999$. $\square$
- **Thí dụ 3.** *Tính chính xác $A = 999\,999\,999^3$.*
  Từ $9^3 = 729,\; 99^3 = 970299,\; 999^3 = 997002999$, quy nạp được quy luật $(\underbrace{99\dots 9}_{n})^3 = \underbrace{99\dots 9}_{n-1}7\underbrace{00\dots 0}_{n-1}2\underbrace{99\dots 9}_{n-1}$. Vậy $999\,999\,999^3 = 999\,999\,997\,000\,000\,002\,999\,999\,999$. $\square$
- *Bài tập vận dụng:* 1) Tính chính xác $A = 1038471^3$. 2) Tính đúng: a) $M = 2222255555\times 2222266666$; b) $N = 20032003\times 20042004$; c) $A = 1{,}123456789 - 5{,}02122003$; d) $B = 52906279178{,}48 : 565{,}432$.

### Vấn đề 2. Tìm số chữ số của số tự nhiên $N$

Số chữ số của $N$ là $k = [\lg N] + 1$.
- **Thí dụ 1.** $N = 2009^{2008}$ có $k = [2008\lg 2009] + 1 = 6633$ chữ số. $\square$
- **Thí dụ 2.** $N = 19^{9^9}$ có $k = [9^9\lg 19] + 1 = 495415346$ chữ số. $\square$
- *Bài tập vận dụng:* Tìm số chữ số của a) $2009^{2009}$; b) $2009^{9999}$; c) $2009^{2010} + 2009^{9999}$.

### Vấn đề 3. Tìm số ước số của số tự nhiên $N$

Nếu $N = p_1^{a_1}p_2^{a_2}\dots p_k^{a_k}$ thì số ước dương là $\tau(N) = (a_1+1)(a_2+1)\dots(a_k+1)$.
- **Thí dụ 1.** $A = 6227020800 = 2^{10}\cdot 3^5\cdot 5^2\cdot 7\cdot 11\cdot 13 \Rightarrow \tau(A) = 11\cdot 6\cdot 3\cdot 2^3 = 1584$. $\square$
- **Thí dụ 2.** $N = 1890\times 1930\times 1945\times 1954\times 1969\times 1975\times 2004 = 2^5\cdot 3^4\cdot 5^5\cdot 7\cdot 11\cdot 79\cdot 167\cdot 179\cdot 193\cdot 389\cdot 977 \Rightarrow \tau(N) = 6\cdot 5\cdot 6\cdot 2^8 = 46080$. $\square$
- *Bài tập vận dụng:* Tìm số ước tự nhiên của a) $2004\times 2005\times\dots\times 2010$; b) $19051890\times 3021969$.

### Vấn đề 4. Tìm chữ số thứ $k$ sau dấu phẩy của số thập phân vô hạn tuần hoàn

- **Thí dụ 1.** *Tìm chữ số thập phân thứ 2001 của $\dfrac{10}{23}$.*
  Chia liên tiếp theo từng nhóm 9 chữ số, thu được $\dfrac{10}{23} = 0,(4347826086956521739130)$ (chu kì 22 chữ số). Vì $2001 \equiv 21 \pmod{22}$ nên chữ số thứ 2001 là chữ số thứ 21 của chu kì, tức **chữ số 3**. $\square$
- **Thí dụ 2.** *Tìm chữ số thập phân thứ 2010 của $N = \dfrac{1}{42}$.*
  Ta có $\dfrac{1}{42} = 0,0(238095)$ (phần bất thường 1 chữ số, chu kì 6 chữ số). Vì $2010 - 1 \equiv 5 \pmod{6}$ nên chữ số thứ 2010 là **chữ số 9**. $\square$
- *Bài tập vận dụng:* 1) Chữ số thứ 2001 của $1/49$; 2) Chữ số thứ 2001 của $10/51$; 3) Chữ số thứ $13^{2007}$ của $250000/19$.

### Vấn đề 5. Giải phương trình $f(x) = 0$ bằng phương pháp lặp

Đưa $f(x) = 0$ về $x = g(x)$ sao cho $|g'(x)| \le q < 1$ trên khoảng $[a; b]$ chứa nghiệm, khi đó dãy $x_{n+1} = g(x_n)$ hội tụ về nghiệm.

- **Thí dụ 1.** *Tìm nghiệm gần đúng của $e^x + x - 3 = 0$.*
  Hàm $f(x) = e^x + x - 3$ đồng biến, $f(0) = -2 < 0,\; f(1) = e - 2 > 0$, nên có nghiệm duy nhất trong $(0; 1)$. Viết $x = \ln(3-x) = g(x)$, có $|g'(x)| = \left|\dfrac{-1}{3-x}\right| < \dfrac{1}{2}$ trên $(0; 1)$. Khởi tạo $x_0 = \dfrac{1}{2}$, lặp `ln(3 - Ans)` 26 lần được $x \approx 0{,}792059968$. $\square$
- **Thí dụ 2.** *Tìm nghiệm gần đúng của $x^9 + x - 7 = 0$.*
  Nghiệm duy nhất thuộc $(1; 2)$. Viết $x = \sqrt[9]{7-x} = g(x)$, có $|g'(x)| < 1$ trên $(1; 2)$. Khởi tạo $x_0 = \dfrac{3}{2}$, lặp $\sqrt[9]{7 - \text{Ans}}$ 6 lần được $x \approx 1{,}215339304$. $\square$
- *Bài tập vận dụng:* Giải gần đúng các phương trình: a) $x^2 + \sin x - 1 = 0$; b) $2x^5 - 2\cos x + 1 = 0$; c) $x^2 - \tan x - 1 = 0 \; (-\pi/2 < x < 0)$; d) $32x^5 + 32x - 17 = 0$; e) $\sqrt[3]{x+34} - \sqrt[3]{x-3} = 1$; g) $x^6 - 15x - 25 = 0$; h) $x^4 - x^2 + 7x + 2 = 0$; i) $x - \sqrt[6]{x} - 1 = 0$; k) $x^9 + x - 7 = 0$; m) $x^9 + x - 10 = 0$; n) $x^3 - \cos x = 0$; o) $x + \sqrt[7]{x} - 2 = 0$; p) $3x + 2\sqrt[8]{x} - 5 = 0$; q) $2^x + 3^x + 5^x = 11^x$; r) $x - \cot x = 0 \; (0 < x < \pi/2)$. *(Kì sau đăng tiếp)*
