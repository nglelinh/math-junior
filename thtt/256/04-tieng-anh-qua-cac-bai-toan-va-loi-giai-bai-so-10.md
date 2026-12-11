---
layout: thtt_article
title: "Tiếng Anh qua các bài toán và lời giải — Bài số 10"
slug: "04-tieng-anh-qua-cac-bai-toan-va-loi-giai-bai-so-10"
section: "Tiếng Anh qua các bài toán và lời giải"
author: "Ngô Việt Trung"
issue: 256
month: "10"
year: 1998
magazine_pages: "4"
pages: "4"
lang: vi
permalink: /thtt/256/04-tieng-anh-qua-cac-bai-toan-va-loi-giai-bai-so-10/
---

**Problem.** Take a chess board of $n$ rows and $n$ columns and put a number $x_{ij}$ on the square of row $i$ and column $j$ for all $i, j = 1, \dots, n$. Suppose that $x_{ij} + x_{jk} + x_{ki} = 0$ for any $i, j, k$. Prove that there exist numbers $t_1, \dots, t_n$ such that $x_{ij} = t_i - t_j$.

**Solution.** Putting $i = j = k$ in the equation $x_{ij} + x_{jk} + x_{ki} = 0$ we get $3x_{ii} = 0$. Hence $x_{ii} = 0$ for $i = 1, \dots, n$. For $i = j \ne k$ we get $x_{ii} + x_{ik} + x_{ki} = 0$. Hence $x_{ik} = -x_{ki}$. Summing up all the equations $x_{ij} + x_{jk} + x_{ki} = 0$ for fixed $i, j$ and $k = 1, \dots, n$ we obtain:
$$n x_{ij} + (x_{j1} + \dots + x_{jn}) + (x_{1i} + \dots + x_{ni}) = n x_{ij} + (x_{j1} + \dots + x_{jn}) - (x_{i1} + \dots + x_{in}) = 0.$$

Now, if we put
$$t_i = \frac{1}{n}(x_{i1} + \dots + x_{in})$$
for $i = 1, \dots, n$, then $x_{ij} = t_i - t_j$.

## Từ mới

| Tiếng Anh | Nghĩa tiếng Việt |
| --- | --- |
| take | lấy (động từ) |
| row | hàng |
| column | cột |
| put | đặt (động từ) |
| suppose | giả sử |
| exist | tồn tại (động từ) |
| get | nhận được (động từ) |
| sum up | lấy tổng toàn bộ (động từ) |
| fixed | cố định (tính từ) |
