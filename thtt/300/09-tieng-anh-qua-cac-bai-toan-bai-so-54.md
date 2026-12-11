---
layout: thtt_article
title: "Tiếng Anh qua các bài toán — Bài số 54"
slug: "09-tieng-anh-qua-cac-bai-toan-bai-so-54"
section: "Tiếng Anh qua các bài toán"
author: "Ngô Việt Trung"
issue: 300
month: "06"
year: 2002
magazine_pages: "9"
pages: "9"
lang: vi
permalink: /thtt/300/09-tieng-anh-qua-cac-bai-toan-bai-so-54/
---

**Problem.** Without using long multiplication, a computer or a pocket calculator, verify that:
$$240^4 + 340^4 + 430^4 + 599^4 = 651^4.$$

**Solution.** The equation suggests that we should try to pull a factor $10^4$ out of the difference $651^4 - 599^4$. So we calculate:
$$651^4 - 599^4 = (651^2 - 599^2)(651^2 + 599^2) = 52 \cdot 1250\left[(625 + 26)^2 + (625 - 26)^2\right] = 10^4 \cdot 13(625^2 + 26^2).$$

Now we may write $651^4 - 599^4 - 430^4 - 340^4 - 240^4 = 10^4 A$ with:
$$\begin{aligned}
A &= 13(25^4 + 26^2) - (43^4 + 34^4 + 24^4) \\
&= 12 \times 25^4 + 4 \times 13^3 - (34^4 + 24^4) - (43^4 - 25^4) \\
&= 12 \times 25^4 + 4 \times 13^3 - 16 \times (17^4 + 12^4) - 18 \times 68 \times 2(34^2 + 9^2) \\
&= 4\left[3 \times 25^4 + 13^3 - 4(17^4 + 12^4) - 18 \times 36(34^2 + 9^2)\right].
\end{aligned}$$

It is easy to check that $A$ is divisible by the numbers $64 = 2^6, 27 = 3^3, 25 = 5^2, 7, 11, 13, 17$ and hence by $64 \times 27 \times 25 \times 7 \times 11 \times 13 \times 17$. Note that:
$$64 \times 27 \times 25 \times 7 \times 11 \times 13 \times 17 > 1600 \times 27 \times 1001 \times 17 > 10^6 \left(\frac{3}{2}\right) 27 \times 17 > 10^6 \times 40 \times 17 > 6 \times 10^8.$$

On the other hand, we have:
$$|A| < \max\left\{13(25^4 + 26^2), \; 43^4 + 34^4 + 24^4\right\} < \max\left\{13 \times 26^2(26^2 + 1), \; 3 \times 50^4\right\} < 13 \times 50^4 = 13 \times 625 \times 10^4 < 13 \times 10^7 < 6 \times 10^8.$$

Thus, $A$ is divisible by a number exceeding itself. Hence $A$ must be zero.

Deduce $240^4 + 340^4 + 430^4 + 599^4 = 651^4$.

## Từ mới

- *multiplication* = phép nhân
- *computer* = máy tính
- *pocket calculator* = máy tính bỏ túi
- *suggest* = gợi ý (động từ)
- *try* = thử, thử xem (động từ)
- *pull (out)* = kéo ra, lôi ra (động từ)
- *calculate* = tính, tính toán (động từ)
- *check* = kiểm tra, kiểm soát (động từ)
- *divisible* = chia hết cho (tính từ)
- *on the other hand* = mặt khác (thành ngữ)
- *thus* = do đó, theo đó, vì vậy (phó từ)
- *exceed* = vượt quá (động từ)
