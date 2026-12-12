---
layout: thtt_article
title: "Tiếng Anh qua các bài toán – Bài số 55 & Bài dịch số 52"
slug: 11-tieng-anh-qua-cac-bai-toan-bai-55
section: "Tiếng Anh qua các bài toán"
author: "Nguyễn Phú Hoàng Lan & Hồ Hải"
issue: 514
month: "04"
year: 2020
magazine_pages: "45"
pages: [47]
lang: vi
permalink: /thtt/514/11-tieng-anh-qua-cac-bai-toan-bai-55/
---

## Bài số 55

*(Translated by Nguyen Phu Hoang Lan, College of Science – Vietnam National University, Hanoi)*

**Problem.** Find the remainder when we divide $3^{2020}$ by $5$.

**Solution.** Consider the following table:

| Power | Remainders | Power | Remainders |
| :---: | :---: | :---: | :---: |
| $3$ | $3$ | $3^5$ | $3$ |
| $3^2$ | $4$ | $3^6$ | $4$ |
| $3^3$ | $2$ | $3^7$ | $2$ |
| $3^4$ | $1$ | $3^8$ | $1$ |

From the above pattern we see that when we divide $3^4, 3^8, 3^{12}, \dots$ by $5$ we always get the remainder $1$. Therefore the remainder when we divide $3^{2020}$ by $5$ is $1$.

### Từ vựng

- *remainder*: phần dư
- *divide*: chia
- *pattern*: quy luật

## Bài dịch số 52

**Bài toán.** *Tìm tất cả các số nguyên dương $n$ sao cho $n! + 2019$ là một số chính phương (trong đó $n!$ là kí hiệu tích tất cả các số nguyên dương từ $1$ đến $n$).*

**Lời giải.** Với $n = 1, 2$ tương ứng có $n! + 2019$ bằng $2020, 2021$, chúng đều không phải là số chính phương.

Với $n = 3$, ta có $n! + 2019 = 2025 = 45^2$.

Với $n \ge 4$ thì rõ ràng $n!$ chia hết cho $4$. Điều này chứng tỏ $n! + 2019$ chia cho $4$ dư $3$ và do đó $n! + 2019$ không thể là số chính phương. Kết luận, nghiệm duy nhất của bài toán là $n = 3$.

*Chú thích:* Bài toán và lời giải được sưu tầm từ Kỳ thi IMSO 2019 tổ chức tại Hà Nội.

*Nhận xét (Hồ Hải, Hà Nội):* Tuyên dương các bạn có bài dịch tốt, gửi sớm về Tòa soạn (Hải Phòng, Thừa Thiên Huế, Bình Định).

## Math Jokes

<figure class="thtt-fig thtt-header">
<img src="{{ '/public/thtt/514/photos/header-math-jokes.webp' | relative_url }}" alt="Math Jokes">
</figure>

- **Theorem:** A cat has nine tails.
  **Proof:** No cat has eight tails. Since one cat has one more tail than no cat, it must have nine tails.
- **Q:** What is non-orientable and lives in the ocean?
  **A:** Möbius Dick...
