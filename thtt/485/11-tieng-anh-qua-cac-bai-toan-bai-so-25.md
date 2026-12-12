---
layout: thtt_article
title: "Tiếng Anh qua các bài toán — Bài số 25 & Bài dịch số 23"
slug: 11-tieng-anh-qua-cac-bai-toan-bai-so-25
section: "Tiếng Anh qua các bài toán"
author: "Hồ Hải (Hà Nội)"
issue: 485
month: "11"
year: 2017
magazine_pages: "35"
pages: [37]
lang: vi
permalink: /thtt/485/11-tieng-anh-qua-cac-bai-toan-bai-so-25/
---

## BÀI SỐ 25

**Problem.** Let $(C)$ be the graph of the function $f(x) = x^4 + 2x^3 + nx^2 + 8x + 16$. Find the parameter $n$ such that there exists a line which intersects $(C)$ at $4$ distinct points.

**Solution:** First, we observe that finding the intersections between $(C)$ and the line $y = ax + b$ is equivalent to finding the intersections between the graph of $y = x^4 + 2x^3 + nx^2$ and the line $y = ax + b - (8x + 16)$. Therefore we can assume that $f(x) = x^4 + 2x^3 + nx^2$. And similarly, for this problem, we can ignore any linear part "$px + q$" whenever it arises.

Second, by changing variable and ignoring the linear part, we can transform $f(x) = x^4 + 2x^3 + nx^2$ into a biquadratic form of which we understand very well. More specifically, we have

$$(x + a)^4 + 2(x + a)^3 + n(x + a)^2 = x^4 + 4ax^3 + 6a^2 x^2 + \dots + 2x^3 + 6ax^2 + \dots + nx^2.$$

Therefore if we change the variable $x := x - \dfrac{1}{2}$ and ignore the linear part, we can assume that

$$f(x) = x^4 + \left(n - \frac{3}{2}\right)x^2.$$

Notice that, changing variable means translating the graphs left or right. And for our problem, we can do any graph translation without loss of generality.

For the last function $f(x) = x^4 + \left(n - \dfrac{3}{2}\right)x^2$, we can check that its graph has W-shape or V-shape depending on $n - \dfrac{3}{2}$ is negative or not (more carefully, we can investigate the sign of derivative $f'(x)$). From the information about the graph, we see that those required lines in the problem exist if and only if $n - \dfrac{3}{2} < 0$ or $n < \dfrac{3}{2}$.

*Remark:* I learnt about the problem and the above solution via some online material.

### Từ vựng
- *graph*: đồ thị
- *parameter*: tham số
- *ignore*: bỏ qua, không tính đến
- *linear*: tuyến tính
- *biquadratic form*: dạng trùng phương
- *translate*: tịnh tiến
- *generality*: sự tổng quát
- *investigate*: khảo sát

## BÀI DỊCH SỐ 23

**Bài toán.** Cho $f : \mathbb{R} \to \mathbb{R}$ là hàm số tuần hoàn và có đạo hàm. Chứng minh rằng:
(i) Hàm $f$ bị chặn, nghĩa là tồn tại số $M$ sao cho $f(x) \le M, \forall x$.
(ii) $f'$ cũng là hàm số tuần hoàn.

**Lời giải.** Vì $f$ là hàm tuần hoàn nên tồn tại số $T > 0$ sao cho $f(x) = f(x + T)$, với mọi $x$.

Trong trường hợp đặc biệt, tập giá trị của hàm $f$ bằng $f([0; T])$. Ở đây, kí hiệu $f([0; T])$ là tập hợp: $\{f(x) \mid x \text{ thuộc đoạn } [0; T]\}$.

Mặt khác $f$ là hàm liên tục trên đoạn $[0; T]$ nên $f$ đạt giá trị lớn nhất trên $[0; T]$. Từ đó (i) được chứng minh.

Để chứng minh phần (ii), chúng ta sử dụng định nghĩa của đạo hàm. Thật vậy với mọi $x_0$, ta có

$$f'(x_0) = \lim_{x \to x_0} \frac{f(x) - f(x_0)}{x - x_0} = \lim_{x + T \to x_0 + T} \frac{f(x + T) - f(x_0 + T)}{(x + T) - (x_0 + T)} = f'(x_0 + T),$$

trong đó đẳng thức thứ hai có được là do $f$ là hàm tuần hoàn.

*Chú ý:* Chúng ta có thể sử dụng các tính chất trên để chỉ ra một hàm số không tuần hoàn, chẳng hạn bạn có thể áp dụng phương pháp này để chứng tỏ rằng các hàm số $f(x) = \sin x^2$, $f(x) = \cos x^2, \dots$ là không tuần hoàn.

*Nhận xét.* Các bạn có bài dịch tốt, gửi bài đến Toà soạn sớm: Đoàn Phú Thành (Hưng Yên), Phan Cảnh Minh Phước (Thừa Thiên Huế), Nguyễn Thanh Hùng (Quảng Nam).
