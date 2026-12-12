---
layout: thtt_article
title: "Tiếng Anh qua các bài toán — Bài số 18 & Bài dịch số 15"
slug: 13-tieng-anh-qua-cac-bai-toan-bai-so-18
section: "Tiếng Anh qua các bài toán"
author: "Nguyễn Phú Hoàng Lân (Trường ĐHKHTN, ĐHQG Hà Nội) & Hồ Hải (Hà Nội)"
issue: 477
month: "03"
year: 2017
magazine_pages: "38"
pages: [40]
lang: vi
permalink: /thtt/477/13-tieng-anh-qua-cac-bai-toan-bai-so-18/
---

## Bài số 18
*Nguyễn Phú Hoàng Lân (Trường ĐHKHTN, ĐHQG Hà Nội)*

**Problem.** Compute the integral $I = \displaystyle\int_{\frac{1}{4}}^{\frac{3}{4}} \frac{dx}{\sqrt{x - x^2}}$.

**Solution.** We use substitution method. We need to handle the "radical" part which is $\sqrt{x - x^2} = \sqrt{x(1 - x)}$. The form of the radical part and the range $\left[\dfrac{1}{4}, \dfrac{3}{4}\right]$ of $x$ suggests letting $x = \sin^2(t),\ t \in \left[\dfrac{\pi}{6}, \dfrac{\pi}{3}\right]$. For such substitution, $dx = 2\sin(t)\cos(t)\,dt$, and therefore
$$I = \int_{\frac{\pi}{6}}^{\frac{\pi}{3}} \frac{2\sin(t)\cos(t)\,dt}{\sqrt{\sin^2(t)(1 - \sin^2(t))}} = \int_{\frac{\pi}{6}}^{\frac{\pi}{3}} \frac{2\sin(t)\cos(t)\,dt}{|\sin(t)| \cdot |\cos(t)|} = \int_{\frac{\pi}{6}}^{\frac{\pi}{3}} \frac{2\sin(t)\cos(t)\,dt}{\sin(t)\cos(t)} = 2\left(\frac{\pi}{3} - \frac{\pi}{6}\right) = \frac{\pi}{3}$$
(notice that since we choose $t \in \left[\dfrac{\pi}{6}, \dfrac{\pi}{3}\right]$, both $\sin(t)$ and $\cos(t)$ are positive).

**Remark.** We might use the "completing square" technique and then use the substitution method to reduce the original integral to the form $\displaystyle\int \frac{dt}{\sqrt{1 - t^2}}$ which can be computed via $\sin^{-1}(t)$.

### Từ vựng

| Tiếng Anh | Nghĩa tiếng Việt |
|---|---|
| *integral* | tích phân xác định |
| *range* | phạm vi, khoảng thay đổi |
| *substitution* | phép đổi biến, phép thay thế |
| *radical* | căn thức |
| *completing square* | thêm bớt để thành một bình phương |
| *reduce to* | quy về |
| *via* | qua, thông qua |

## Bài dịch số 15
*Hồ Hải (Hà Nội)*

**Bài toán.** Cho $f(x) = a_0 + a_1x + \dots + a_nx^n$ là một đa thức với hệ số thực và $c$ là một số thực khác không. Chúng ta có thể biểu diễn $f(x)$ dưới dạng $b_0 + b_1(x - c) + \dots + b_n(x - c)^n$ hay không? Nếu có thể thì làm thế nào để tìm được các hệ số $b_i$ theo $a_i$?

**Lời giải.** Câu trả lời là có. Giả sử rằng:
$$f(x) = b_0 + b_1(x - c) + \dots + b_n(x - c)^n \quad (1)$$
Trong $(1)$, cho $x = c$, ta có $b_0 = f(c)$. Lấy đạo hàm hai vế của $(1)$ ta được:
$$f'(x) = b_1 + 2b_2(x - c) + \dots + nb_n(x - c)^{n-1} \quad (2)$$
Trong $(2)$, cho $x = c$, ta có $b_1 = f'(c)$. Lấy đạo hàm hai vế của $(2)$ ta được:
$$f''(x) = 1\cdot 2\cdot b_2 + 2\cdot 3\cdot b_3(x - c) + \dots + (n - 1)\cdot n\cdot b_n(x - c)^{n-2} \quad (3)$$
Trong $(3)$, cho $x = c$, ta có $b_2 = \dfrac{f''(c)}{2!}$. Tương tự như vậy, ta tìm được $b_i = \dfrac{f^{(i)}(c)}{i!}$, với $i = 1, \dots, n$.

**Lưu ý.** Bài toán này có một vài áp dụng. Ở bậc trung học phổ thông nó giúp bạn tính nguyên hàm hay tích phân của một số hàm số, chẳng hạn như hàm $\dfrac{x^2 - 2x - 2}{(x - 1)^3}$. Trước tiên bạn có thể biểu diễn:
$$\frac{x^2 - 2x - 2}{(x - 1)^3} = \frac{(x - 1)^2 - 3}{(x - 1)^3} = \frac{1}{x - 1} - \frac{3}{(x - 1)^3}.$$
Từ biểu thức cuối, bạn có thể dễ dàng tính nguyên hàm hay tích phân của hàm số ban đầu. Những bài toán dạng này cũng thường xuất hiện trong các tiết toán ở các trường đại học.

*Nhận xét.* Tuyên dương các bạn có bài dịch tốt từ Hưng Yên (Lê Thùy Dương), Nghệ An (Mai Thị Kim Chi), Thừa Thiên Huế (Phan Cảnh Minh Phước) và Vĩnh Long (Huỳnh Lý Vân Anh).
