---
layout: thtt_article
title: "Tiếng Anh qua các bài toán và lời giải — Bài số 16"
slug: "11-tieng-anh-qua-cac-bai-toan-va-loi-giai-bai-so-16"
section: "Tiếng Anh qua các bài toán và lời giải"
author: "Ngô Việt Trung"
issue: 262
month: "04"
year: 1999
magazine_pages: "21"
pages: "21"
lang: vi
permalink: /thtt/262/11-tieng-anh-qua-cac-bai-toan-va-loi-giai-bai-so-16/
---

**Problem.** Let $C(n, m)$ denote the binomial coefficient $\dfrac{n!}{m!(n-m)!}$ for $n \ge m$. Evaluate the following expression:
$$C(n, 0) - C(n, 1) + C(n, 2) - \dots + (-1)^m C(n, m).$$

**Solution.** Notice that $(-1)^i C(n, i)$ is the coefficient of $x^i$ in the expansion of the polynomial $(1 - x)^n$ for $0 \le i \le n$. Then the above expression is the coefficient of $x^n$ in the polynomial
$$x^n(1 - x)^n + x^{n-1}(1 - x)^n + \dots + x^{n-m}(1 - x)^n.$$

Simplifying the above polynomial we obtain:
$$\begin{aligned}
x^n(1 - x)^n + x^{n-1}(1 - x)^n + \dots + x^{n-m}(1 - x)^n &= x^{n-m}(x^m + x^{m-1} + \dots + 1)(1 - x)^n \\
&= x^{n-m}(x^{m+1} - 1)(1 - x)^n / (x - 1) \\
&= -x^{n-m}(x^{m+1} - 1)(1 - x)^{n-1} \\
&= x^{n-m}(1 - x)^{n-1} - x^{n+1}(1 - x)^{n-1}.
\end{aligned}$$

The coefficient of $x^n$ of the last polynomial is the one of the polynomial $x^{n-m}(1 - x)^{n-1}$. Consequently, it is $(-1)^m C(n - 1, m)$ if $m < n$ and it is zero if $m = n$.

## Từ mới

- **denote** = ký hiệu (động từ)
- **binomial** = nhị thức
- **evaluate** = xác định giá trị, tính giá trị (động từ)
- **following** = sau đây, tiếp theo (tính từ)
- **expression** = biểu thức (danh từ)
- **notice** = chú ý (động từ)
- **expansion** = sự khai triển
- **simplify** = đơn giản hóa, rút gọn (động từ)
- **above** = phía trên (tính từ)
- **the one** = ám chỉ cụm từ *the coefficient of $x^n$* (có thể dùng cho câu khác với cụm từ khác).
