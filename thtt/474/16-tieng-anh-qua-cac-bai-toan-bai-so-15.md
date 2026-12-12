---
layout: thtt_article
title: "Tiếng Anh qua các bài toán — Bài số 15 & Bài dịch số 12"
slug: 16-tieng-anh-qua-cac-bai-toan-bai-so-15
section: "Tiếng Anh qua các bài toán"
author: "Nguyễn Phú Hoàng Lân (Trường ĐHKHTN, ĐHQG Hà Nội) & Hồ Hải (Hà Nội)"
issue: 474
month: "12"
year: 2016
magazine_pages: "38"
pages: [40]
lang: vi
permalink: /thtt/474/16-tieng-anh-qua-cac-bai-toan-bai-so-15/
---

## Bài số 15

**Problem.** *Let $f(x) = a_0 + a_1 x + \dots + a_n x^n$ be a polynomial with real coefficients and $c$ a non-zero real number. Can we rewrite $f(x)$ as $b_0 + b_1(x - c) + \dots + b_n(x - c)^n$? And if yes, how to find $b_i$'s in terms of $a_j$'s?*

**Solution.** The answer is yes. Suppose that:

$$f(x) = b_0 + b_1(x - c) + \dots + b_n(x - c)^n \qquad (1)$$

In $(1)$, let $x = c$, we have $b_0 = f(c)$. Taking derivative both sides of $(1)$, we get:

$$f'(x) = b_1 + 2b_2(x - c) + \dots + nb_n(x - c)^{n-1} \qquad (2)$$

In $(2)$, let $x = c$, we have $b_1 = f'(c)$. Taking derivative both sides of $(2)$, we get:

$$f''(x) = 1\cdot 2\cdot b_2 + 2\cdot 3\cdot b_3(x - c) + \dots + (n - 1)\cdot n\cdot b_n(x - c)^{n-2} \qquad (3)$$

In $(3)$, let $x = c$, we have $b_2 = \dfrac{f''(c)}{2!}$.

Similarly, we get $b_i = \dfrac{f^{(i)}(c)}{i!}$, for $i = 1, \dots, n$.

**Remarks.** The problem has several applications. In high school, it helps you to integrate some functions, e.g., $\dfrac{x^2 - 2x - 2}{(x - 1)^3}$, … First, you can rewrite:

$$\frac{x^2 - 2x - 2}{(x - 1)^3} = \frac{(x - 1)^2 - 3}{(x - 1)^3} = \frac{1}{x - 1} - \frac{3}{(x - 1)^3}.$$

From the final form, you can easily integrate the original function. This kind of problem also appears in some mathematics courses in college.

### Từ vựng

| Tiếng Anh | Tiếng Việt |
|---|---|
| *polynomial* | đa thức |
| *coefficient* | hệ số |
| *derivative* | đạo hàm |
| *application* | áp dụng |
| *integrate* | tính nguyên hàm, tính tích phân |
| *original* | đầu tiên, gốc |
| *college* | đại học |

*Nguyễn Phú Hoàng Lân (Trường ĐHKHTN, ĐHQG Hà Nội)*

## Bài dịch số 12

**Problem.** *Cho một đường cong đóng có phương trình $(x + 2y)^2 + 3(x - y)^2 = 27$. Viết phương trình các đường tiếp tuyến với đường cong tại các giao điểm của đường cong này với trục tung.*

**Solution.** Trước tiên ta tìm tọa độ các giao điểm của đường cong với trục tung. Khi $x = 0$, ta có $4y^2 + 3y^2 = 27$. Vậy tọa độ hai giao điểm của đường cong với trục tung là $\left(0; 3\sqrt{\dfrac{3}{7}}\right)$ và $\left(0; -3\sqrt{\dfrac{3}{7}}\right)$.

Bây giờ chúng ta cần tìm hệ số góc của các đường tiếp tuyến đó. Trong trường hợp này không dễ để biểu diễn $y$ như một hàm của $x$ một cách tường minh, nhưng ta có thể sử dụng một kỹ thuật gọi là quá trình lấy đạo hàm hàm ẩn. Đạo hàm hai vế của phương trình đã cho theo $x$, ta được:

$$2(x + 2y)(1 + 2y') + 6(x - y)(1 - y') = 0$$

(lưu ý rằng ta đã sử dụng quy tắc lấy đạo hàm của hàm hợp). Từ đó $y' = \dfrac{4x - y}{x - 7y}$. Vì thế các giá trị của $y'$ tại các điểm $\left(0; 3\sqrt{\dfrac{3}{7}}\right)$ và $\left(0; -3\sqrt{\dfrac{3}{7}}\right)$ đều bằng $\dfrac{1}{7}$.

Vậy phương trình các đường tiếp tuyến cần tìm là $y = \dfrac{1}{7}x + 3\sqrt{\dfrac{3}{7}}$ và $y = \dfrac{1}{7}x - 3\sqrt{\dfrac{3}{7}}$.

*Nhận xét.* *(Tòa soạn tuyên dương các bạn có bài dịch tốt hơn cả ở Hà Nội, Hải Phòng, Vĩnh Phúc, Hà Nam, Quảng Nam; lưu ý một số bạn quên ghi tên, địa chỉ vào bài làm của mình.)* — **Hồ Hải (Hà Nội)**
