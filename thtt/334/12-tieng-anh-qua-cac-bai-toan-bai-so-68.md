---
layout: thtt_article
title: "Tiếng Anh qua các bài toán — Bài số 68"
slug: "12-tieng-anh-qua-cac-bai-toan-bai-so-68"
section: "Tiếng Anh qua các bài toán"
author: "Ngô Việt Trung"
issue: 334
month: "04"
year: 2005
magazine_pages: "25"
pages: "25"
lang: vi
permalink: /thtt/334/12-tieng-anh-qua-cac-bai-toan-bai-so-68/
---

*Ngô Việt Trung*

**Problem.** The Fibonacci numbers are defined by the following recursion formula:

$$f_0 = f_1 = 1, \qquad f_n = f_{n-1} + f_{n-2} \quad (n \ge 2).$$

Prove that for $n, m \ge 1$ we have

$$f_{n+m} = f_{n-1} f_{m-1} + f_n f_m \qquad (*).$$

**Solution.** We shall prove the formula $(*)$ by induction on $n$. For $n = 1$, the recursion formula implies

$$f_{1+m} = f_{m-1} + f_m = 1\cdot f_{m-1} + 1\cdot f_m = f_0 f_{m-1} + f_1 f_m.$$

Similarly, we can see that $(*)$ holds for $m = 1$. For $n = 2$ and $m \ge 2$ we have

$$f_{2+m} = f_m + f_{m+1} = f_{m-1} + 2f_m = f_1 f_{m-1} + f_2 f_m.$$

For $n \ge 3$ and $m \ge 2$ we may assume that the formula $(*)$ is true for all indices $\le k$ (with $k \ge 2$). In that case,

$$f_{k+1+m} = f_{k+m} + f_{k-1+m} = f_{k-1} f_{m-1} + f_k f_m + f_{k-2} f_{m-1} + f_{k-1} f_m$$

$$= (f_{k-1} + f_{k-2})f_{m-1} + (f_k + f_{k-1})f_m = f_k f_{m-1} + f_{k+1} f_m.$$

This proves that $(*)$ is true for $n = k + 1$. The inductive proof is now complete.

### Từ mới

- **following** = tiếp theo, sau đây *(tính từ)*
- **define** = định nghĩa *(động từ)*
- **recursion** = đệ quy *(danh từ)*
- **formula** = công thức
- **induction** = quy nạp
- **imply** = cho thấy, dẫn đến *(động từ)*
- **similarly** = tương tự *(phó từ)*
- **hold** = đúng, có hiệu lực *(động từ)*
- **inductive** = quy nạp *(tính từ)*
- **complete** = đầy đủ, trọn vẹn, hoàn toàn *(tính từ)*
