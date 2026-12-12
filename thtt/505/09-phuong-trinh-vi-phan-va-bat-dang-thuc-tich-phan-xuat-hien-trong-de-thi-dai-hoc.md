---
layout: thtt_article
title: "Phương trình vi phân và bất đẳng thức tích phân xuất hiện trong đề thi đại học"
slug: 09-phuong-trinh-vi-phan-va-bat-dang-thuc-tich-phan-xuat-hien-trong-de-thi-dai-hoc
section: "Diễn đàn dạy học toán"
author: "Trần Văn Hạnh (GV Đại học Phạm Văn Đồng, Quảng Ngãi)"
issue: 505
month: "07"
year: 2019
magazine_pages: "28–31"
pages: [30, 31, 32, 33]
lang: vi
permalink: /thtt/505/09-phuong-trinh-vi-phan-va-bat-dang-thuc-tich-phan-xuat-hien-trong-de-thi-dai-hoc/
---

<figure class="thtt-fig">
<img src="{{ '/public/thtt/505/photos/header-dd-day-hoc.webp' | relative_url }}" alt="Mục Diễn đàn dạy học toán">
</figure>

Các bài toán tích phân hay và khó trong các đề thi tự luận trước đây thì công cụ máy tính bỏ túi sẽ làm dễ đi. Vì lẽ đó nên trong các đề thi thử đại học ở các trường trung học phổ thông hiện nay có những bài toán tích phân hạn chế sử dụng máy tính bỏ túi. Trong bài viết này, chúng tôi xin đưa ra các dạng toán đó được giải với kiến thức ngoài chương trình phổ thông.

## I. Dạng PT vi phân với biến số phân li

Biến đổi biểu thức cho về dạng $a(f(x))f'(x)\,dx = g(x)\,dx$. Lấy tích phân 2 vế ta được $A(f(x)) = G(x) + C$ với $C \in \mathbb{R}$, trong đó $A(f(x))$ là nguyên hàm của $a(f(x))$ và $G(x)$ là nguyên hàm của $g(x)$.

**Thí dụ 1.1.** *Cho hàm số $y = f(x)$ có đạo hàm liên tục và dương trên $\mathbb{R}$ thỏa mãn $f(0) = 1$ và $\dfrac{f'(x)}{f(x)} = \dfrac{x}{x^2 + 1}$. Tính $f(2\sqrt{2}) - 2f(1)$.*
A. $3 - 2\sqrt{2}$ &emsp; B. $2$ &emsp; C. $4$ &emsp; D. $4 - 2\sqrt{3}$.

**Lời giải.** Lấy nguyên hàm 2 vế: $\ln|f(x)| = \dfrac{1}{2}\ln(x^2 + 1) + C$. Do $f(0) = 1$ nên $C = 0 \Rightarrow f(x) = \sqrt{x^2 + 1}$. Vậy $f(2\sqrt{2}) - 2f(1) = 3 - 2\sqrt{2}$ (Chọn A).

**Thí dụ 1.2 (Đề thi THPT Quốc gia, 2018).** *Cho hàm số $y = f(x)$ thỏa mãn $f(2) = -\dfrac{2}{9}$ và $f'(x) = 2xf^2(x), \forall x \in \mathbb{R}$. Giá trị $f(1)$ bằng:*
A. $-\dfrac{35}{36}$ &emsp; B. $-\dfrac{2}{3}$ &emsp; C. $-\dfrac{19}{36}$ &emsp; D. $-\dfrac{2}{15}$.

**Lời giải.** Ta có $\dfrac{f'(x)}{f^2(x)} = 2x \Rightarrow -\dfrac{1}{f(x)} = x^2 + C$. Do $f(2) = -\dfrac{2}{9}$ nên $C = \dfrac{1}{2} \Rightarrow -\dfrac{1}{f(x)} = x^2 + \dfrac{1}{2}$. Vậy $f(1) = -\dfrac{2}{3}$ (Chọn B).

**Thí dụ 1.3.** *Cho hàm số $y = f(x)$ có đạo hàm liên tục và $f(x) > -1, f(0) = 0$ thỏa mãn $f'(x)\sqrt{x^2 + 1} = 2x\sqrt{f(x) + 1}$. Tính $f(\sqrt{3})$.*
A. $0$ &emsp; B. $3$ &emsp; C. $7$ &emsp; D. $9$.

**Lời giải.** Ta có $\dfrac{f'(x)}{\sqrt{f(x) + 1}} = \dfrac{2x}{\sqrt{x^2 + 1}} \Rightarrow \int_0^{\sqrt{3}} \dfrac{f'(x)}{\sqrt{f(x) + 1}}\,dx = \int_0^{\sqrt{3}} \dfrac{2x}{\sqrt{x^2 + 1}}\,dx \Rightarrow \sqrt{f(\sqrt{3}) + 1} - 1 = 2 - 1 \Rightarrow f(\sqrt{3}) = 3$ (Chọn B).

**Thí dụ 1.4.** *Cho hàm số $f(x)$ có đạo hàm không âm trên $[0; 1]$ thỏa mãn $f^4(x)[f'(x)]^2(x^2 + 1) = 1 + f^3(x)$ và $f(x) > 0, \forall x \in [0; 1]$. Biết $f(0) = 2$, hãy chọn khẳng định đúng:*
A. $3 < f(1) < \dfrac{7}{2}$ &emsp; B. $\dfrac{5}{2} < f(1) < 3$ &emsp; C. $\dfrac{3}{2} < f(1) < 2$ &emsp; D. $2 < f(1) < \dfrac{5}{2}$.

**Lời giải.** Ta có $\dfrac{f^2(x)f'(x)}{\sqrt{1 + f^3(x)}} = \dfrac{1}{\sqrt{1 + x^2}} \Rightarrow \dfrac{2}{3}\sqrt{1 + f^3(x)} = \ln\left|x + \sqrt{1 + x^2}\right| + C$. Thay $x = 0$ được $C = 2$. Thay $x = 1$: $f^3(1) = \left[\dfrac{3}{2}\ln(1 + \sqrt{2}) + 3\right]^2 - 1 \Rightarrow f(1) \approx 2{,}6$ (Chọn B).

## II. Sử dụng bất đẳng thức tích phân

- Nếu $f(x)$ liên tục trên $[a, b]$ và $f(x) \ge 0, \forall x \in [a, b]$ thì $\int_a^b f(x)\,dx \ge 0$.
- Nếu $f(x), g(x)$ liên tục trên $[a, b]$ và $f(x) \ge g(x)$ thì $\int_a^b f(x)\,dx \ge \int_a^b g(x)\,dx$.

**Thí dụ 2.1.** *Cho hàm số $y = f(x)$ có đạo hàm liên tục trên $[0; 1]$ thỏa mãn $3f(x) + xf'(x) \ge x^{2019}, \forall x \in [0; 1]$. Giá trị nhỏ nhất của $\int_0^1 f(x)\,dx$ bằng:*
A. $\dfrac{1}{2021 \cdot 2022}$ &emsp; B. $\dfrac{1}{2018 \cdot 2021}$ &emsp; C. $\dfrac{1}{2019 \cdot 2021}$ &emsp; D. $\dfrac{1}{2020 \cdot 2022}$.

**Lời giải.** Nhân hai vế với $x^2 \ge 0$: $(x^3 f(x))' \ge x^{2021}$. Lấy tích phân từ $0$ đến $t \in [0; 1]$: $t^3 f(t) \ge \dfrac{t^{2022}}{2022} \Rightarrow f(x) \ge \dfrac{x^{2019}}{2022}$. Suy ra $\int_0^1 f(x)\,dx \ge \int_0^1 \dfrac{x^{2019}}{2022}\,dx = \dfrac{1}{2020 \cdot 2022}$ (Chọn D).

**Thí dụ 2.2.** *Cho hàm số $y = f(x)$ nhận giá trị không âm, có đạo hàm liên tục trên $[0; 1]$, đặt $g(x) = 1 + 3\int_0^x f(t)\,dt$. Biết $g(x) \ge f^2(x), \forall x \in [0; 1]$, giá trị lớn nhất của $\int_0^1 \sqrt{g(x)}\,dx$ bằng:*
A. $\dfrac{5}{2}$ &emsp; B. $\dfrac{4}{3}$ &emsp; C. $\dfrac{7}{4}$ &emsp; D. $\dfrac{9}{5}$.

**Lời giải.** Ta có $g(x) \ge 1, g(0) = 1, g'(x) = 3f(x) \le 3\sqrt{g(x)} \Rightarrow \dfrac{g'(x)}{\sqrt{g(x)}} \le 3$. Lấy tích phân từ $0$ đến $t$: $2\sqrt{g(t)} - 2 \le 3t \Rightarrow \sqrt{g(x)} \le \dfrac{3}{2}x + 1$. Vậy $\int_0^1 \sqrt{g(x)}\,dx \le \int_0^1 \left(\dfrac{3}{2}x + 1\right)dx = \dfrac{7}{4}$ (Chọn C).

**Thí dụ 2.3.** *Cho $y = f(x)$ có đạo hàm dương và liên tục trên $[0, 1]$ thỏa mãn $f(0) = 1$ và $3\int_0^1 \left[f'(x)f^2(x) + \dfrac{1}{9}\right]dx \le 2\int_0^1 \sqrt{f'(x)}f(x)\,dx$. Tính $\int_0^1 f^3(x)\,dx$.*
A. $\dfrac{3}{2}$ &emsp; B. $\dfrac{5}{4}$ &emsp; C. $\dfrac{5}{6}$ &emsp; D. $\dfrac{7}{6}$.

**Lời giải.** Chuyển vế ta được $\int_0^1 \left[\sqrt{f'(x)}f(x) - \dfrac{1}{3}\right]^2 dx \le 0 \Rightarrow f^2(x)f'(x) = \dfrac{1}{9} \Rightarrow f^3(x) = \dfrac{1}{3}x + 1$. Vậy $\int_0^1 f^3(x)\,dx = \dfrac{7}{6}$ (Chọn D).

## III. Sử dụng bất đẳng thức Bunyakovsky

Nếu $f(x), g(x)$ liên tục trên $[a; b]$ thì:

$$\left(\int_a^b f(x)g(x)\,dx\right)^2 \le \int_a^b f^2(x)\,dx \int_a^b g^2(x)\,dx. \quad (1)$$

Dấu đẳng thức xảy ra khi $g(x) = -tf(x)$ ($t \in \mathbb{R}$).

**Thí dụ 3.1.** *Cho $y = f(x)$ có đạo hàm liên tục trên $[-1, 1]$ thỏa mãn $\int_{-1}^1 f^2(x)\,dx \le 2$ và $\int_{-1}^1 f(x)\,dx = 0$. Tìm giá trị nhỏ nhất của $I = \int_{-1}^1 x^2 f(x)\,dx$.*
A. $-\dfrac{4\sqrt{5}}{15}$ &emsp; B. $-\dfrac{1}{2}$ &emsp; C. $-\dfrac{\sqrt{5}}{15}$ &emsp; D. $-1$.

**Lời giải.** Với mọi $t \in \mathbb{R}$, $I = \int_{-1}^1 (x^2 - t)f(x)\,dx$, nên

$$I^2 \le \int_{-1}^1 (x^2 - t)^2\,dx \int_{-1}^1 f^2(x)\,dx \le 4\int_0^1 (x^4 - 2x^2 t + t^2)\,dx = 4\left(t^2 - \frac{2}{3}t + \frac{1}{5}\right).$$

Do đó $I^2 \le \min_{t \in \mathbb{R}} 4\left(t^2 - \dfrac{2}{3}t + \dfrac{1}{5}\right) = \dfrac{16}{45} \Rightarrow \min I = -\dfrac{4\sqrt{5}}{15}$ (Chọn A).

**Thí dụ 3.2.** *Cho $y = f(x)$ có đạo hàm liên tục trên $[0, 1]$ thỏa mãn $f(0) = 0, f(1) = 1$ và $\int_0^1 \dfrac{[f'(x)]^2}{e^x}\,dx = \dfrac{1}{e - 1}$. Tính $I = \int_0^1 f(x)\,dx$.*
A. $\dfrac{e - 2}{e - 1}$ &emsp; B. $\dfrac{e - 1}{e - 2}$ &emsp; C. $1$ &emsp; D. $\dfrac{3}{2}$.

**Lời giải.** Áp dụng (1): $\int_0^1 \dfrac{(f'(x))^2}{e^x}\,dx \cdot \int_0^1 e^x\,dx \ge \left(\int_0^1 f'(x)\,dx\right)^2 \Rightarrow \dfrac{1}{e - 1}(e - 1) \ge 1$. Dấu bằng xảy ra nên $f'(x) = te^x \Rightarrow t = \dfrac{1}{e - 1} \Rightarrow f(x) = \dfrac{e^x - 1}{e - 1}$. Vậy $I = \dfrac{e - 2}{e - 1}$ (Chọn A).

**Thí dụ 3.3.** *Cho $y = f(x)$ có đạo hàm liên tục trên $[0, 1]$ thỏa mãn $f(1) = 0$, $\int_0^1 [f'(x)]^2\,dx = \dfrac{1}{11}$ và $\int_0^1 x^4 f(x)\,dx = -\dfrac{1}{55}$. Tính $\int_0^1 f(x)\,dx$.*
A. $-\dfrac{1}{7}$ &emsp; B. $\dfrac{1}{7}$ &emsp; C. $-\dfrac{1}{55}$ &emsp; D. $\dfrac{1}{11}$.

**Lời giải.** Tích phân từng phần: $-\dfrac{1}{55} = \int_0^1 x^4 f(x)\,dx = -\dfrac{1}{5}\int_0^1 x^5 f'(x)\,dx \Rightarrow \int_0^1 x^5 f'(x)\,dx = \dfrac{1}{11}$. Áp dụng (1): $\left(\dfrac{1}{11}\right)^2 \le \int_0^1 x^{10}\,dx \int_0^1 [f'(x)]^2\,dx = \dfrac{1}{11} \cdot \dfrac{1}{11}$. Dấu bằng xảy ra $\Rightarrow f'(x) = tx^5 \Rightarrow t = 1 \Rightarrow f(x) = \dfrac{x^6 - 1}{6}$. Vậy $\int_0^1 f(x)\,dx = -\dfrac{1}{7}$ (Chọn A).

## Bài tập tương tự

1. Cho $y = f(x) \ge 0$ có đạo hàm liên tục trên $\left[0; \dfrac{1}{2}\right]$, đặt $g(x) = 1 + \int_0^x f(t)\,dt$. Biết $g(x) \le \sqrt{f(x)}$, giá trị lớn nhất của $\int_0^{1/2} \dfrac{dx}{g(x)}$ bằng: A. $\frac{1}{8}$ &emsp; B. $\frac{2}{8}$ &emsp; C. $\frac{3}{8}$ &emsp; D. $\frac{\sqrt{2}}{2}$.
2. Cho $y = f(x) \ge 0$ có đạo hàm liên tục trên $[0; 1]$, đặt $g(x) = 1 + 2\int_0^x f(t)\,dt$. Biết $g(x) \ge [f(x)]^3$, giá trị lớn nhất của $\int_0^1 \sqrt[3]{g^2(x)}\,dx$ bằng: A. $\frac{5}{3}$ &emsp; B. $4$ &emsp; C. $\frac{4}{3}$ &emsp; D. $5$.
3. Cho $y = f(x)$ có đạo hàm liên tục trên $[0, 1]$ thỏa mãn $f(1) = 1$, $\int_0^1 [f'(x)]^2\,dx = 9$ và $\int_0^1 x^3 f(x)\,dx = \dfrac{1}{2}$. Tính $\int_0^1 f(x)\,dx$: A. $\frac{2}{3}$ &emsp; B. $\frac{5}{2}$ &emsp; C. $\frac{7}{4}$ &emsp; D. $\frac{6}{5}$.
4. Cho $y = f(x)$ có đạo hàm liên tục thỏa mãn $f\left(\dfrac{\pi}{2}\right) = 0$, $\int_{\pi/2}^{\pi} [f'(x)]^2\,dx = \dfrac{\pi}{4}$ và $\int_{\pi/2}^{\pi} f(x)\cos x\,dx = \dfrac{\pi}{4}$. Tính $f(2018\pi)$: A. $-1$ &emsp; B. $0$ &emsp; C. $\frac{1}{2}$ &emsp; D. $1$.
5. Cho $y = f(x)$ có $f(x), f'(x) > 0$ liên tục trên $[0, 1]$ thỏa mãn $f(0) = 2$ và $\int_0^1 [f'(x)f^2(x) + 1]\,dx = 2\int_0^1 \sqrt{f'(x)}f(x)\,dx$. Tính $\int_0^1 f^3(x)\,dx$: A. $\frac{15}{4}$ &emsp; B. $\frac{15}{2}$ &emsp; C. $\frac{17}{2}$ &emsp; D. $\frac{19}{2}$.
