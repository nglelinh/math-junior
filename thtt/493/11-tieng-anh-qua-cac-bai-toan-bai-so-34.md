---
layout: thtt_article
title: "Tiếng Anh qua các bài toán — Bài số 34 & Bài dịch số 31"
slug: 11-tieng-anh-qua-cac-bai-toan-bai-so-34
section: "Tiếng Anh qua các bài toán"
author: "Nguyễn Phú Hoàng Lân, Hồ Hải"
issue: 493
month: "07"
year: 2018
magazine_pages: "37"
pages: [39]
lang: vi
permalink: /thtt/493/11-tieng-anh-qua-cac-bai-toan-bai-so-34/
---

## Bài số 34

**Problem.** *Find the coefficient of $x^5$ in the expansion of $(1 + x + 3x^2 + 4x^3)^{10}$.*

**Solution.** We have

$$x^5 = x\cdot x\cdot x\cdot x\cdot x = x\cdot x\cdot x\cdot x^2 = x\cdot x\cdot x^3 = x\cdot x^2\cdot x^2 = x^2\cdot x^3.$$

That means to form $x^5$, we can choose $5$ among $10$ factors $(1 + x + 3x^2 + 4x^3)$'s to use $x$; or we can choose $3$ among $10$ factors $(1 + x + 3x^2 + 4x^3)$'s to use $x$ and then we choose $1$ among $7$ remaining factors $(1 + x + 3x^2 + 4x^3)$'s to use $x^2$; and so on...

The number of the terms of the form $x\cdot x\cdot x\cdot x\cdot x$ is $C_{10}^5$. The number of the terms of the form $x\cdot x\cdot x\cdot x^2$ is $C_{10}^3 \times 3 C_7^1$ (notice that number $3$ is for $3x^2$).

The number of the terms of the form $x\cdot x\cdot x^3$ is $C_{10}^2 \times 4 C_8^1$ (notice that number $4$ is for $4x^3$).

The number of the terms of the form $x\cdot x^2\cdot x^2$ is $C_{10}^1 \times 3^2 C_9^2$ (notice that number $3^2$ is for $3x^2 \times 3x^2$).

The number of the terms of the form $x^2\cdot x^3$ is $3 \times C_{10}^1 \times 4 C_9^1$ (notice that number $3$ is for $3x^2$ and number $4$ is for $4x^3$). Add all of these numbers we get the answer is $8532$.

### Từ vựng
- **Coefficient:** hệ số
- **Expansion:** khai triển
- **Factor:** thừa số

*Translated by Nguyen Phu Hoang Lan (College of Science – Vietnam National University, Hanoi)*

## Bài dịch số 31

**Bài toán.** *Giả sử $f: \mathbb{R} \to \mathbb{R}$ là hàm số liên tục thỏa mãn điều kiện $f(x + y) = f(x) + f(y), \forall x, y \in \mathbb{R}$. Chứng minh rằng $f(x) = ax$, với $a$ là hằng số nào đó.*

**Lời giải.** Ta có $f(2) = f(1) + f(1) = f(1) \times 2$ và tiếp theo $f(3) = f(2) + f(1) = f(1) \times 3, \dots$. Từ đó, có $f(n) = a\cdot n$, với mọi số nguyên dương $n$ ($a = f(1)$). Mặt khác $f(0) = f(0 + 0) = 2f(0)$, vì vậy $f(0) = 0$.

Từ đây kết hợp với đẳng thức $f[n + (-n)] = f(n) + f(-n)$ suy ra $f(n) = a\cdot n$, với mọi số nguyên $n$.

Ta có $f(1) = f\left(\dfrac{1}{2} + \dfrac{1}{2}\right) = 2f\left(\dfrac{1}{2}\right)$ và $f\left(\dfrac{1}{2}\right) = f(1)\cdot\left(\dfrac{1}{2}\right) = a\left(\dfrac{1}{2}\right)$. Tương tự trên, ta có $f\left(\dfrac{1}{n}\right) = a\left(\dfrac{1}{n}\right)$, với mọi số nguyên $n$ khác $0$. Ta có thể chỉ ra $f\left(\dfrac{m}{n}\right) = a\left(\dfrac{m}{n}\right)$ với mọi số nguyên $m, n$ ($n$ khác $0$) (ví dụ $f\left(\dfrac{2}{3}\right) = f\left(\dfrac{1}{3}\right) + f\left(\dfrac{1}{3}\right) = 2af\left(\dfrac{1}{3}\right) = a\left(\dfrac{2}{3}\right), \dots$). Như vậy dễ dàng chứng minh được rằng $f(r) = a\cdot r$, với mọi số hữu tỷ $r$.

Xét hàm số $g(x) = f(x) - ax$. Khi đó $g(x)$ là hàm số liên tục và bằng $0$ tại mọi điểm hữu tỷ. Sử dụng định nghĩa về tính liên tục của hàm số và kết quả: bất kỳ số vô tỷ nào đều là giới hạn của một dãy số hữu tỷ, ta được $g(x) = 0, \forall x \in \mathbb{R}$. Nói cách khác $f(x) = a\cdot x$, với mọi số thực $x$ ($a = f(1)$). $\square$

*Nhận xét (Hồ Hải, Hà Nội):* Các bạn Đoàn Phú Thành và Trần Thị Phương Linh (10 Toán 1, THPT chuyên Hưng Yên) có bài dịch tương đối tốt, gửi sớm về Tòa soạn.
