---
layout: thtt_article
title: "Lời giải gọn đẹp cho một bài toán rắc rối"
slug: "09-loi-giai-gon-dep-cho-mot-bai-toan-rac-roi"
section: "Chuyên đề toán học"
author: "Phan Thanh Quang"
issue: 250
month: "04"
year: 1998
magazine_pages: "18"
pages: "18"
lang: vi
permalink: /thtt/250/09-loi-giai-gon-dep-cho-mot-bai-toan-rac-roi/
---

Tương tự như khái niệm "phần nguyên" của số $a$, ta có khái niệm "số tự nhiên gần số $a$ nhất" kí hiệu là $]a[$.

Ví dụ: $]3[ = 3;\; ]3{,}2[ = 3;\; ]3{,}6[ = 4$.

Để dễ hình dung ta hãy biểu diễn số $a$ trên trục số. $]a[$ là số mà điểm biểu diễn là "điểm số tự nhiên" gần điểm $a$ nhất.

Ta quy ước $]1{,}5[ = 2$. Tương tự $\left]\dfrac{5}{2}\right[ = 3$, v.v... Dễ chứng minh mệnh đề sau đây:

**Mệnh đề.** *Cho số $a \in \mathbb{N}$. Thế thì $\sqrt{a}$ chỉ có thể là số tự nhiên hoặc là số vô tỉ, chứ không thể là một phân số thực sự dạng $\dfrac{m}{n}$, trong đó $n \in \mathbb{N},\; n \ne 0$ và $n \ne 1$, và $m \in \mathbb{N},\; m \ne 0$.*

Với định nghĩa và mệnh đề đã nói trên, ta hãy giải bài toán thú vị sau đây:

## Bài toán

Gọi $a_n$ là số tự nhiên gần số $\sqrt{n}$ nhất. Hãy tìm tổng:
$$S = \frac{1}{a_1} + \frac{1}{a_2} + \frac{1}{a_3} + \dots + \frac{1}{a_{1980}}.$$

## Lời giải

Ta có nhận xét:
- $a_1 = ]\sqrt{1}[ = 1;\; a_2 = ]\sqrt{2}[ = 1$ (hai số $1$).
- $a_3 = ]\sqrt{3}[ = 2;\; a_4 = ]\sqrt{4}[ = 2;\; a_5 = ]\sqrt{5}[ = 2;\; a_6 = ]\sqrt{6}[ = 2$ (bốn số $2$).
- $a_7 = ]\sqrt{7}[ = 3;\; a_8 = ]\sqrt{8}[ = 3;\; a_9 = ]\sqrt{9}[ = 3;\; a_{10} = ]\sqrt{10}[ = 3;\; a_{11} = ]\sqrt{11}[ = 3;\; a_{12} = ]\sqrt{12}[ = 3$ (sáu số $3$).

Tương tự như vậy ta có tám số $4$, mười số $5$, ..., $2k$ số $k$. Để chứng minh một cách chặt chẽ nhận xét trên ta phải chứng minh mệnh đề:

*Với mọi số tự nhiên $k$ dương, bất phương trình ẩn $x$ sau đây có đúng $2k$ nghiệm nguyên:*
$$k - \frac{1}{2} < \sqrt{x} < k + \frac{1}{2}. \qquad (1)$$

Thật vậy:
$$(1) \Leftrightarrow k^2 - k + \frac{1}{4} < x < k^2 + k + \frac{1}{4}.$$

Bất phương trình này có đúng $2k$ nghiệm nguyên là $k^2 - k + 1;\; k^2 - k + 2;\; k^2 - k + 3;\; \dots;\; k^2 + k$. Đó là điều phải chứng minh.

Bây giờ ta có thể dễ dàng tính tổng phải tìm (chú ý $1980 = 44^2 + 44$):
$$S = \frac{1}{]\sqrt{1}[} + \frac{1}{]\sqrt{2}[} + \dots + \frac{1}{]\sqrt{1980}[} = \left(\frac{1}{1} + \frac{1}{1}\right) + \left(\frac{1}{2} + \frac{1}{2} + \frac{1}{2} + \frac{1}{2}\right) + \dots + \underbrace{\left(\frac{1}{44} + \dots + \frac{1}{44}\right)}_{88\text{ lần}}.$$

Vì tổng các số trong mỗi ngoặc đơn $(\,)$ đều bằng $2$ nên $S = 2 \times 44 = 88$.

Bài toán mới đọc thấy có vẻ rắc rối, không ngờ lời giải lại gọn và đẹp như vậy.
