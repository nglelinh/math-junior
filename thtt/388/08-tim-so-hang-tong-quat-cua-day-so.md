---
layout: thtt_article
title: "Tìm số hạng tổng quát của dãy số"
slug: "08-tim-so-hang-tong-quat-cua-day-so"
section: "Diễn đàn dạy học toán"
author: "Lý Văn Công (GV THPT Thanh Bình, Thanh Hà, Hải Dương)"
issue: 388
month: "10"
year: 2009
magazine_pages: "14–15"
pages: "14–15"
lang: vi
permalink: /thtt/388/08-tim-so-hang-tong-quat-cua-day-so/
---

Vấn đề tìm số hạng tổng quát của một dãy số cho bởi công thức truy hồi dạng tuyến tính đã được giải quyết. Thế nhưng, trong chương trình phổ thông thì vấn đề này còn là một dạng toán khó. Vì vậy, trong bài viết này chúng tôi trình bày một phương pháp tiếp cận việc tìm số hạng tổng quát của dãy số cho bởi công thức truy hồi dạng đơn giản.

Trước hết chúng ta có nhận xét sau: Với mọi dãy số $(u_n)$, ta luôn có

$$u_n = (u_n - u_{n-1}) + (u_{n-1} - u_{n-2}) + (u_{n-2} - u_{n-3}) + \dots + (u_2 - u_1) + u_1.$$

- Nếu $(u_n)$ là cấp số cộng với công sai $d$ thì $S_n = u_1 + u_2 + \dots + u_n = \dfrac{(u_1 + u_n)n}{2}$.
- Nếu $(u_n)$ là cấp số nhân với công bội $q$ ($q \neq 1$) thì $S_n = u_1 + u_2 + \dots + u_n = u_1 \cdot \dfrac{q^n - 1}{q - 1}$.

### Bài toán 1 *(Số hạng tổng quát của cấp số cộng)*

*Cho dãy số $(u_n)$ thỏa mãn điều kiện $u_{n+1} = u_n + d, \forall n \in \mathbb{N}^*$, trong đó $d \in \mathbb{R}$. Tìm $u_n$ theo $u_1$ và $d$.*

**Lời giải.** Ta có

$$u_n = (u_n - u_{n-1}) + (u_{n-1} - u_{n-2}) + \dots + (u_2 - u_1) + u_1 = \underbrace{d + d + \dots + d}_{(n-1)\text{ số hạng}} + u_1.$$

Vậy $u_n = u_1 + (n - 1)d$. $\square$

### Bài toán 2

*Cho dãy số $(u_n)$ thỏa mãn điều kiện $u_{n+1} = u_n + n, \forall n \in \mathbb{N}^*$. Tìm $u_n$ theo $u_1$.*

**Lời giải.** Ta có

$$u_n = (u_n - u_{n-1}) + (u_{n-1} - u_{n-2}) + \dots + (u_2 - u_1) + u_1 = (n - 1) + (n - 2) + \dots + 1 + u_1 = u_1 + \frac{(n - 1)n}{2}. \quad \square$$

### Bài toán 3

*Cho dãy số $(u_n)$ thỏa mãn điều kiện $u_{n+1} = u_n + 2^n, \forall n \in \mathbb{N}^*$. Tìm $u_n$ theo $u_1$.*

**Lời giải.** Ta có

$$u_n = (u_n - u_{n-1}) + (u_{n-1} - u_{n-2}) + \dots + (u_2 - u_1) + u_1 = 2^{n-1} + 2^{n-2} + \dots + 2 + u_1 = u_1 + 2(2^{n-1} - 1). \quad \square$$

### Bài toán 4

*Cho dãy số $(u_n)$ thỏa mãn điều kiện $u_{n+1} = 3u_n + 6, \forall n \in \mathbb{N}^*$. Tìm $u_n$ theo $u_1$.*

**Lời giải.** Đặt $u_n = 3^n v_n$ suy ra $v_1 = \dfrac{u_1}{3}$ và $v_{n+1} = v_n + \dfrac{2}{3^n}, \forall n \in \mathbb{N}^*$. Ta có

$$v_n = (v_n - v_{n-1}) + \dots + (v_2 - v_1) + v_1 = \frac{2}{3^{n-1}} + \frac{2}{3^{n-2}} + \dots + \frac{2}{3} + v_1 = v_1 + \frac{3^{n-1} - 1}{3^{n-1}} = \frac{u_1}{3} + \frac{3^{n-1} - 1}{3^{n-1}}.$$

Do đó $u_n = 3^n\left(\dfrac{u_1}{3} + \dfrac{3^{n-1} - 1}{3^{n-1}}\right) = \left(\dfrac{u_1}{3} + 1\right) \cdot 3^n - 3$. $\square$

### Bài toán 5

*Cho dãy số $(u_n)$ thỏa mãn điều kiện $u_{n+1} = 4u_n + n, \forall n \in \mathbb{N}^*$. Tìm $u_n$ theo $u_1$.*

**Lời giải.** Đặt $u_n = 4^n v_n$ suy ra $v_{n+1} = v_n + \dfrac{n}{4^{n+1}}, \forall n \in \mathbb{N}^*$. Ta có

$$v_n = \frac{n - 1}{4^n} + \frac{n - 2}{4^{n-1}} + \dots + \frac{1}{4^2} + v_1 = v_1 - \frac{3n + 1}{9}\left(\frac{1}{4}\right)^n + \frac{1}{9} = \frac{u_1}{4} - \frac{3n + 1}{9}\left(\frac{1}{4}\right)^n + \frac{1}{9}.$$

Do đó $u_n = \left(\dfrac{u_1}{4} + \dfrac{1}{9}\right) \cdot 4^n - \dfrac{3n + 1}{9}$. $\square$

### Bài toán 6

*Cho dãy số $(u_n)$ thỏa mãn điều kiện $u_{n+1} = 5u_n + 3^{n+1}, \forall n \in \mathbb{N}^*$. Tìm $u_n$ theo $u_1$.*

**Lời giải.** Đặt $u_n = 5^n v_n$ suy ra $v_{n+1} = v_n + \left(\dfrac{3}{5}\right)^{n+1}, n \in \mathbb{N}^*$. $(1)$ Từ đó

$$v_n = \frac{u_1}{5} + \left(\frac{3}{5}\right)^n + \left(\frac{3}{5}\right)^{n-1} + \dots + \left(\frac{3}{5}\right)^2 = \frac{u_1}{5} + \frac{9}{2}\left(\frac{5^{n-1} - 3^{n-1}}{5^n}\right).$$

Vậy nên ta có $u_n = \dfrac{u_1}{5} \cdot 5^n + \dfrac{9}{10} \cdot 5^n - \dfrac{3}{2} \cdot 3^n$ hay $u_n = \dfrac{2u_1 + 9}{10} \cdot 5^n - \dfrac{3}{2} \cdot 3^n$. $\square$

### Một số bài tập áp dụng

Tìm số hạng tổng quát của dãy số $(u_n)$ cho bởi công thức truy hồi sau:

1. $u_1 = 1$ và $u_{n+1} = u_n + n^2, \forall n \in \mathbb{N}^*$.
2. $u_1 = 2$ và $u_{n+1} = 4u_n + 3^n, \forall n \in \mathbb{N}^*$.
3. $u_1 = \pi$ và $u_{n+1} = u_n + \sin n, \forall n \in \mathbb{N}^*$.
4. $u_1 = \pi$ và $u_{n+1} = u_n + \cos(3n - 2), \forall n \in \mathbb{N}^*$.
5. $u_0 = 1, u_1 = 2$ và $u_{n+2} - 6u_{n+1} + 8u_n = 0, \forall n \in \mathbb{N}$.
