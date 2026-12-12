---
layout: thtt_article
title: "Phương pháp giải một số bài toán tích phân hàm ẩn"
slug: 05-phuong-phap-giai-mot-so-bai-toan-tich-phan-ham-an
section: "Chuẩn bị cho kì thi THPT Quốc gia"
author: "Trần Văn Đức (GV THPT Cẩm Bình, Cẩm Xuyên, Hà Tĩnh)"
issue: 498
month: "12"
year: 2018
magazine_pages: "9–14"
pages: [11, 12, 13, 14, 15, 16]
lang: vi
permalink: /thtt/498/05-phuong-phap-giai-mot-so-bai-toan-tich-phan-ham-an/
---

<figure class="thtt-fig">
<img src="{{ '/public/thtt/498/photos/header-chuan-bi-thptqg.webp' | relative_url }}" alt="Mục Chuẩn bị cho kì thi THPT Quốc gia">
</figure>

Nguyên hàm, tích phân là hai khái niệm cơ bản, rất quan trọng của giải tích, có liên hệ mật thiết với khái niệm đạo hàm. Hai năm gần đây Bộ Giáo dục và Đào tạo đã đổi hình thức thi môn Toán sang trắc nghiệm, nên hầu hết các bài toán tích phân có thể làm nhờ máy tính bỏ túi. Bài viết này trình bày các phương pháp giải một số bài toán tích phân hàm ẩn.

## I. Tính tích phân hàm ẩn nhờ các tính chất cơ bản

Giả sử $f, g$ liên tục trên $K$ và $a, b, c \in K$. Ta có:
- **Tính chất 1:** $\displaystyle\int_a^b f(x)\,dx = \int_a^c f(x)\,dx + \int_c^b f(x)\,dx$ ($a < c < b$).
- **Tính chất 2:** $\displaystyle\int_a^b f(x)\,dx = -\int_b^a f(x)\,dx$.

**Thí dụ 1.** *Cho $\displaystyle\int_1^3 f(x)\,dx = -2$ và $\displaystyle\int_5^3 f(x)\,dx = -3$. Tính $I = \displaystyle\int_1^5 f(x)\,dx$.*
A. $1$ &nbsp;&nbsp; B. $5$ &nbsp;&nbsp; C. $-1$ &nbsp;&nbsp; D. $-5$.
*Lời giải.* $\displaystyle\int_3^5 f(x)\,dx = -\int_5^3 f(x)\,dx = 3 \Rightarrow I = -2 + 3 = 1$. **Đáp án A.**

## II. Tính tích phân hàm ẩn nhờ phương pháp đổi biến số

Nếu $u = u(x)$ có đạo hàm liên tục trên $K$ và $f$ liên tục thì $\displaystyle\int_a^b f[u(x)]u'(x)\,dx = \int_{u(a)}^{u(b)} f(u)\,du$.
- **Tính chất 1:** $\displaystyle\int_a^b f(t)\,dt = \int_a^b f(x)\,dx$.
- **Tính chất 2:** Nếu $f(x)$ liên tục trên $[-a; a]$ ($a > 0$) thì $\displaystyle\int_{-a}^a f(x)\,dx = 2\int_0^a f(x)\,dx$ nếu $f$ chẵn, và $= 0$ nếu $f$ lẻ.

**Thí dụ 2.** *Cho $\displaystyle\int_0^1 f(2x)\,dx = 8$, tính $I = \displaystyle\int_0^2 f(x)\,dx$.* (A. $16$, B. $4$, C. $8$, D. $2$).
*Lời giải.* Đặt $t = 2x \Rightarrow \dfrac{1}{2}\displaystyle\int_0^2 f(t)\,dt = 8 \Rightarrow I = 16$. **Đáp án A.**

**Thí dụ 3.** *Cho $\displaystyle\int_0^1 f(x)\,dx = 2, \; \displaystyle\int_1^4 f(x)\,dx = 4$. Tính $I = \displaystyle\int_0^2 f(2x)\,dx$.* (A. $1$, B. $4$, C. $3$, D. $2$). *Hướng dẫn:* Đặt $t = 2x$, được $I = 3$.

**Thí dụ 4.** *Cho $f(x)$ là hàm lẻ và liên tục trên $[-4; 4]$. Biết $\displaystyle\int_{-2}^0 f(-x)\,dx = 2$ và $\displaystyle\int_1^2 f(-2x)\,dx = 4$, tính $I = \displaystyle\int_0^4 f(x)\,dx$.* (A. $6$, B. $-6$, C. $-2$, D. $2$).
*Lời giải.* Từ $f$ lẻ suy ra $\displaystyle\int_0^2 f(x)\,dx = 2$ và $\displaystyle\int_2^4 f(x)\,dx = -8 \Rightarrow I = 2 + (-8) = -6$. **Đáp án B.**

## III. Tính tích phân hàm ẩn nhờ phương pháp tích phân từng phần

$$\int_a^b u(x)v'(x)\,dx = \bigl.u(x)v(x)\bigr|_a^b - \int_a^b v(x)u'(x)\,dx.$$

**Thí dụ 5.** *Cho $\displaystyle\int_0^2 (x-2)f'(x)\,dx = 5$ và $f(0) = 1$. Tính $I = \displaystyle\int_0^2 f(x)\,dx$.* (A. $6$, B. $4$, C. $10$, D. $-3$).
*Lời giải.* Đặt $u = x-2, \; dv = f'(x)\,dx$, ta có $5 = \bigl.(x-2)f(x)\bigr|_0^2 - I = 2f(0) - I = 2 - I \Rightarrow I = -3$. **Đáp án D.**

**Thí dụ 6.** *Cho $\displaystyle\int_1^e \dfrac{f(x)}{x}\,dx = 1$ và $f(e) = 1$. Tính $I = \displaystyle\int_1^e f'(x)\ln x\,dx$.* (A. $2$, B. $-2$, C. $0$, D. $1$).
*Lời giải.* Đặt $u = \ln x, \; dv = f'(x)\,dx \Rightarrow I = \bigl.f(x)\ln x\bigr|_1^e - \displaystyle\int_1^e \dfrac{f(x)}{x}\,dx = 1 - 1 = 0$. **Đáp án C.**

## IV. Sử dụng một số tính chất đặc biệt

- **Tính chất 1:** Nếu $f(x)$ là hàm chẵn, liên tục trên $[-m; m]$ ($m > 0, k \in \mathbb{R}, a > 0$) thì $\displaystyle\int_{-m}^m \dfrac{f(x)}{a^{kx}+1}\,dx = \int_0^m f(x)\,dx$.
  - **Thí dụ 7.** *Cho hàm chẵn $y = f(x)$ liên tục trên $\mathbb{R}$ và $\displaystyle\int_{-1}^1 \dfrac{f(2x)}{2^x+1}\,dx = 8$. Tính $\displaystyle\int_0^2 f(x)\,dx$.* (A. $2$, B. $4$, C. $8$, D. $16$). Áp dụng Tính chất 1 và đổi biến $t = 2x$ được $16$. **Đáp án D.**
- **Tính chất 2:** $\displaystyle\int_{-a}^a f(x)\,dx = \int_0^a [f(x) + f(-x)]\,dx$.
  - **Thí dụ 8.** *Cho $f(x)$ liên tục trên $\mathbb{R}$ thỏa mãn $f(x) + f(-x) = \cos x$. Tính $I = \displaystyle\int_{-\pi/2}^{\pi/2} f(x)\,dx$.* Ta có $I = \displaystyle\int_0^{\pi/2} \cos x\,dx = 1$. **Đáp án B.**
- **Tính chất 3:** Nếu $f(x) = f(a+b-x)$ trên $[a; b]$ thì $\displaystyle\int_a^b xf(x)\,dx = \dfrac{a+b}{2}\int_a^b f(x)\,dx$.
  - **Thí dụ 9.** *Cho $f(x) = f(3-x)$ trên $[1; 2]$ và $\displaystyle\int_1^2 f(x)\,dx = 8$. Tính $\displaystyle\int_1^2 xf(x)\,dx$.* Được $\dfrac{1+2}{2}\cdot 8 = 12$. **Đáp án D.**
- **Tính chất 4:** $\displaystyle\int_0^a f(x)\,dx = \int_0^a f(a-x)\,dx$.
  - **Thí dụ 10.** *Cho $f(x) + f\left(\dfrac{\pi}{2}-x\right) = \sin x\cos x, \; \forall x \in \mathbb{R}$ và $f(0) = 0$. Tính $I = \displaystyle\int_0^{\pi/2} xf'(x)\,dx$.* Ta có $f(\pi/2) = 0$, từng phần cho $I = -\displaystyle\int_0^{\pi/2} f(x)\,dx = -\dfrac{1}{2}\int_0^{\pi/2}\sin x\cos x\,dx = -\dfrac{1}{4}$. **Đáp án D.**
- **Tính chất 5:** Nếu $f(x) > 0$ và $f(x)f(a-x) = 1$ trên $[0; a]$ thì $\displaystyle\int_0^a \dfrac{dx}{1+f(x)} = \dfrac{a}{2}$.
  - **Thí dụ 11.** *Cho $f(x) > 0, \; f(x)f(a-x) = 1$ và $\displaystyle\int_0^a \dfrac{dx}{1+f(x)} = \dfrac{ba}{c}$ ($b/c$ tối giản). Khi đó $b+c$ thuộc khoảng nào?* (A. $(11; 22)$, B. $(0; 9)$, C. $(7; 21)$, D. $(2017; 2020)$). Có $b = 1, c = 2 \Rightarrow b+c = 3 \in (0; 9)$. **Đáp án B.**

## V. Sử dụng các giả thiết cho sẵn để xác định hàm ẩn

**Thí dụ 12.** *Cho $y = f(x)$ có đạo hàm liên tục trên $(0; +\infty)$ thỏa mãn $f'(x) + \dfrac{f(x)}{x} = 4x^2 + 3x$ và $f(1) = 2$. Tính $I = \displaystyle\int_0^1 f(x)\,dx$.* (A. $\frac{9}{20}$, B. $\frac{29}{20}$, C. $\frac{7}{12}$, D. $\frac{19}{12}$).
*Lời giải.* $(xf(x))' = 4x^3 + 3x^2 \Rightarrow xf(x) = x^4 + x^3 + c$. Từ $f(1) = 2 \Rightarrow c = 0 \Rightarrow f(x) = x^3 + x^2 \Rightarrow I = \dfrac{7}{12}$. **Đáp án C.**

**Thí dụ 13.** *Cho $y = f(x)$ có đạo hàm liên tục trên $[0; 1]$ thỏa mãn $f(1) = 0$, $\displaystyle\int_0^1 (f'(x))^2\,dx = 7$ và $\displaystyle\int_0^1 x^2 f(x)\,dx = \dfrac{1}{3}$. Tính $I = \displaystyle\int_0^1 f(x)\,dx$.* (A. $1$, B. $\frac{7}{5}$, C. $\frac{7}{4}$, D. $4$).
*Lời giải.* Từng phần cho $\displaystyle\int_0^1 x^3 f'(x)\,dx = -1$. Xét $\displaystyle\int_0^1 (f'(x) + 7x^3)^2\,dx = 7 + 14(-1) + 49\cdot\dfrac{1}{7} = 0 \Rightarrow f'(x) = -7x^3 \Rightarrow f(x) = -\dfrac{7}{4}x^4 + \dfrac{7}{4} \Rightarrow I = \dfrac{7}{5}$. **Đáp án B.**

## Bài tập tự luyện

1. Cho $\displaystyle\int_0^1 f(x)\,dx = -1$ và $\displaystyle\int_0^3 f(x)\,dx = 5$. Tính $I = \displaystyle\int_1^3 f(x)\,dx$. (A. $1$, B. $6$, C. $4$, D. $5$)
2. Cho $\displaystyle\int_a^b f(x)\,dx = 5$ và $\displaystyle\int_c^b f(x)\,dx = 2$ ($a < b < c$). Tính $I = \displaystyle\int_a^c f(x)\,dx$. (A. $8$, B. $0$, C. $-2$, D. $3$)
3. Cho $\displaystyle\int_1^3 [f(x)+3g(x)]\,dx = 10$; $\displaystyle\int_1^3 [2f(x)-g(x)]\,dx = 6$. Tính $I = \displaystyle\int_1^3 [f(x)+g(x)]\,dx$. (A. $6$, B. $9$, C. $7$, D. $8$)
4. *(Đề thi THPT Quốc gia năm 2018)* Cho hàm số $f(x)$ thỏa mãn $f(2) = -\dfrac{2}{9}, \; f'(x) = 2x[f(x)]^2 \; \forall x \in \mathbb{R}$. Giá trị $f(1)$ bằng: (A. $-\frac{35}{36}$, B. $-\frac{2}{3}$, C. $-\frac{19}{36}$, D. $-\frac{2}{15}$)
5. *(Đề thi THPT Quốc gia năm 2017)* Cho $\displaystyle\int_0^6 f(x)\,dx = 12$. Tính $I = \displaystyle\int_0^2 f(3x)\,dx$. (A. $6$, B. $36$, C. $2$, D. $4$)
6. *(Đề thi thử Sở GD&ĐT TP. Hồ Chí Minh)* Cho $y = f(x)$ liên tục trên $\mathbb{R}$ thỏa mãn $f(x) + f(-x) = 3 - 2\cos x \; \forall x \in \mathbb{R}$. Tính $I = \displaystyle\int_{-\pi/2}^{\pi/2} f(x)\,dx$. (A. $\frac{3\pi}{2}-2$, B. $\pi$, C. $\frac{3\pi}{4}$, D. $\frac{3\pi}{4}-2$)
7. Cho $y = f(x)$ liên tục trên $\mathbb{R}$ thỏa mãn $f(x) = f(10-x) \; \forall x \in \mathbb{R}$ và $\displaystyle\int_2^7 f(x)\,dx = 4$. Tính $I = \displaystyle\int_2^7 xf(x)\,dx$. (A. $40$, B. $80$, C. $20$, D. $60$)
