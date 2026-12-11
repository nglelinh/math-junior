---
layout: thtt_article
title: "Tiếng Anh qua các bài toán và lời giải — Bài số 6"
slug: "02-tieng-anh-qua-cac-bai-toan-va-loi-giai-bai-so-6"
section: "Tiếng Anh qua các bài toán và lời giải"
author: "Ngô Việt Trung"
issue: 252
month: "06"
year: 1998
magazine_pages: "2"
pages: "2"
lang: vi
permalink: /thtt/252/02-tieng-anh-qua-cac-bai-toan-va-loi-giai-bai-so-6/
---

## Bài số 6

**Problem.** Prove that if a number $n$ is relatively prime to $10$ then the $101\text{th}$ power of the number $n$ has the same last three digits as $n$.

**Solution.** We have to prove that $n^{101} - n = n(n^{100} - 1)$ is divisible by $1000$. Since $n$ is relatively prime to $10$, that means $n^{100} - 1$ is divisible by $1000$. Since $n$ is odd,
$$n^{100} - 1 = (n^{50} - 1)(n^{50} + 1)$$
is divisible by $8$. Since $n$ is not divisible by $5$, $n$ can be written in the form $5k \pm 1$ or $5k \pm 2$. By Newton's binomial formula we have
$$(5k \pm 1)^{100} = (5k)^{100} \pm 100(5k)^{99} + \dots \pm 100(5k) + 1.$$
Therefore, $(5k \pm 1)^{100} - 1$ is divisible by $125$. Similarly,
$$(5k \pm 2)^{100} = (5k)^{100} \pm 100(5k)^{99} \cdot 2 + \dots \pm 100(5k) \cdot 2^{99} + 2^{100}.$$
$$2^{100} = (5 - 1)^{50} = 5^{50} - 50(5)^{49} + \dots - 50 \cdot 5 + 1.$$
Therefore, $(5k \pm 2)^{100} - 1$ is also divisible by $125$. So $n^{100} - 1$ is divisible by $8 \cdot 125 = 1000$. *(Bản in gốc in nhầm dòng cuối là "So $n$ is divisible by $8.15 = 1000$".)*

## Từ mới

| Tiếng Anh | Nghĩa tiếng Việt |
| --- | --- |
| *relatively prime* | nguyên tố cùng nhau |
| *power* | lũy thừa |
| *last* | cuối |
| *as* | như |
| *we have to* | ta phải |
| *that means* | điều này có nghĩa |
| *odd* | lẻ |
| *form* | dạng |
| *binomial* | nhị thức |
| *formula* | công thức |
| *similarly* | tương tự |
| *also* | cũng |
