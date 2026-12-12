---
layout: thtt_article
title: "Tiếng Anh qua các bài toán — Bài số 46"
slug: "05-tieng-anh-qua-cac-bai-toan-bai-so-46"
section: "Tiếng Anh qua các bài toán"
author: "Ngô Việt Trung"
issue: 292
month: "10"
year: 2001
magazine_pages: "7"
pages: "7"
lang: vi
permalink: /thtt/292/05-tieng-anh-qua-cac-bai-toan-bai-so-46/
---

**Problem.** Prove that a reduced fraction $a/b$ has an infinite number of digits in its decimal expansion if and only if the denominator $b$ has at least one prime factor different from $2$ and $5$.

**Solution.** We may assume that $a/b$ is a reduced fraction such that $0 < a/b < 1$. It suffices to show the equivalent claim that $a/b$ has a finite number in its decimal expansion if and only if the denominator $b$ is of the form $2^m 5^n$ for some non-negative integers $m$ and $n$.

Suppose that $a/b$ has a finite number of digits in its decimal expansion: $a/b = 0.a_1 a_2 \dots a_r$. Then
$$0.a_1 a_2 \dots a_r = \frac{a_1 a_2 \dots a_r}{10^r}$$
where $a_1 a_2 \dots a_r$ denotes the number with the digits $a_1, a_2, \dots, a_r$. The only prime factors of $10^r$ are $2$ and $5$. Therefore
$$\frac{a}{b} = \frac{a}{2^m 5^n}$$
for some $m \ge 0, n \ge 0$.

Conversely, suppose that $a/b$ is a fraction with $b = 2^m 5^n$. Let $s = \max\{m, n\}$. Then
$$\frac{a}{b} = \frac{a 2^{s - m} 5^{s - n}}{2^s 5^s}.$$
Writing $a 2^{s - m} 5^{s - n}$ in the form $a_1 a_2 \dots a_r$ we get $a/b = a_1 a_2 \dots a_r / 10^s$. Therefore, the decimal expansion of $a/b$ has at most $s$ decimal places.

### Từ mới

| Từ tiếng Anh | Nghĩa tiếng Việt |
| :--- | :--- |
| reduced | rút gọn (tính từ) |
| fraction | phân số |
| infinite | vô hạn (tính từ) |
| decimal | thập phân (tính từ) |
| expansion | sự khai triển |
| if and only if | khi và chỉ khi |
| denominator | mẫu số |
| prime | nguyên tố (tính từ) |
| factor | thừa số |
| suffice | đủ, thỏa mãn (động từ) |
| equivalent | tương đương (tính từ) |
| claim | sự khẳng định, mệnh đề |
| finite | hữu hạn |
| conversely | ngược lại (phó từ) |

> **Đón đọc THTT số 293 (11/2001):** Kết quả cuộc thi giải Toán – Lí năm học 2000–2001 trên THTT; Ứng dụng của một hằng đẳng thức; Từ một hệ thức lượng giác cơ bản trong tam giác; Hướng dẫn giải đề thi chọn học sinh giỏi THPT quốc gia năm 2001 (bảng A); Giải toán trên máy tính bỏ túi CASIO và các chuyên mục vui như thường lệ.
