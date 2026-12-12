---
layout: thtt_article
title: "Tiếng Anh qua các bài toán — Bài số 27 & Bài dịch số 25"
slug: 11-tieng-anh-qua-cac-bai-toan-bai-so-27
section: "Tiếng Anh qua các bài toán"
author: "Nguyễn Phú Hoàng Lân (ĐHKHTN – ĐHQGHN), Hồ Hải (Hà Nội)"
issue: 487
month: "01"
year: 2018
magazine_pages: "35"
pages: [37]
lang: vi
permalink: /thtt/487/11-tieng-anh-qua-cac-bai-toan-bai-so-27/
---

## Bài số 27

**Problem.** *Find the general term of the sequence $(x_n)$ whose terms satisfy*

$$\begin{cases} x_0 = 1;\; x_1 = 4 \\ x_{n+2} = 3x_{n+1} - 2x_n,\; \forall n \ge 0. \end{cases}$$

**Solution.** We have

$$x_{n+2} - x_{n+1} = 2x_{n+1} - 2x_n = 2(x_{n+1} - x_n),\; \forall n \ge 0.$$

Therefore if we let $y_n = x_n - x_{n-1},\; \forall n \ge 1$ the sequence $(y_n)$ is a geometric progression with the first term $y_1 = x_1 - x_0 = 3$ and the common ratio $r = 2$. More specifically, we have

$$\begin{aligned}
x_n &= (x_n - x_{n-1}) + (x_{n-1} - x_{n-2}) + \dots + (x_1 - x_0) + x_0 \\
&= y_n + y_{n-1} + \dots + y_1 + x_0 \\
&= 3\left(2^{n-1} + 2^{n-2} + \dots + 1\right) + 1 \\
&= 3 \times \frac{2^n - 1}{2 - 1} + 1 = 3 \times 2^n - 2.
\end{aligned}$$

### Từ vựng

| Tiếng Anh | Nghĩa tiếng Việt |
| --- | --- |
| *sequence* | dãy (số, hàm, ...) |
| *term* | số hạng |
| *geometric progression* | cấp số nhân |
| *common ratio* | công sai *(nguyên văn; chính xác là công bội)* |

*Nguyễn Phú Hoàng Lân (College of Science – Vietnam National University, Hanoi)*

## Bài dịch số 25

**Bài toán.** *Cho $f(x) = a_0 + a_1 x + \dots + a_n x^n$ là một đa thức với hệ số nguyên không âm. Biết rằng $f(1) = 6$, $f(8) = 36945$. Tính*

$$a_0 - a_1 + a_2 - \dots + (-1)^n a_n.$$

**Lời giải.** Vì $f(1) = 6$ và các hệ số $a_i$ là những số tự nhiên, nên ta có $0 \le a_i \le 6$. Từ đó, kết hợp với $f(8) = a_0 + a_1 \cdot 8 + \dots + a_n \cdot 8^n = 36945$ ta thấy $a_0 + a_1 \cdot 8 + \dots + a_n \cdot 8^n$ là cách biểu diễn (duy nhất) của số $36945$ trong hệ cơ số $8$.

Chúng ta có thể dễ dàng tìm được cách biểu diễn số $36945$ trong hệ cơ số $8$ như sau:

$$36945 = 8^5 + 8^4 + 8^2 + 2 \cdot 8 + 1.$$

Do đó $f(x) = 1 + 2x + x^2 + x^4 + x^5$, vậy $a_0 - a_1 + a_2 - \dots + (-1)^n a_n = 0$.

**Nhận xét.** Các bạn có bài dịch tốt, gửi bài đến Tòa soạn sớm: **Yên Bái:** *Nguyễn Khánh Linh*, 11A1, THPT Hoàng Văn Thụ, Lục Yên; **Hải Dương:** *Nguyễn Đặng Sơn*, 12A, THPT Nam Sách, Nam Sách; **Hưng Yên:** *Đoàn Phú Thành*, 10 Toán 1, THPT chuyên Hưng Yên; **Thừa Thiên Huế:** *Lê Thị Thu Sương*, 10T2, THPT chuyên Quốc học Huế, TP. Huế; **Phú Yên:** *Nguyễn Kim Phương Trang*, 11 Toán 1, THPT chuyên Lương Văn Chánh, TP. Tuy Hòa.

*Hồ Hải (Hà Nội)*
