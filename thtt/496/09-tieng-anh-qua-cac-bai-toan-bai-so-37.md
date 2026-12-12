---
layout: thtt_article
title: "Tiếng Anh qua các bài toán — Bài số 37"
issue: 496
section: "Tiếng Anh qua các bài toán"
author: "Nguyễn Phú Hoàng Lan & Hồ Hải"
pages: "36"
permalink: /thtt/496/09-tieng-anh-qua-cac-bai-toan-bai-so-37/
lang: vi
---

<figure class="thtt-fig thtt-fig-banner">
  <img src="{{ '/public/thtt/496/photos/header-tieng-anh.webp' | relative_url }}" alt="Tiếng Anh qua các bài toán">
</figure>

## Bài số 37

**Problem.** Compute $\lim\left(\dfrac{1}{2} + \dfrac{2}{4} + \dfrac{3}{8} + \cdots + \dfrac{n}{2^n}\right)$.

**Solution.** We have $\dfrac{n}{2^n} = \dfrac{n + 1}{2^{n - 1}} - \dfrac{n + 2}{2^n}$. Thus
$$\frac{1}{2} + \frac{2}{4} + \cdots + \frac{n}{2^n} = \left(\frac{2}{2^0} - \frac{3}{2^1}\right) + \left(\frac{3}{2^1} - \frac{4}{2^2}\right) + \cdots + \left(\frac{n + 1}{2^{n - 1}} - \frac{n + 2}{2^n}\right) = \left(\frac{2}{2^0} - \frac{n + 2}{2^n}\right).$$
Therefore
$$\lim\left(\frac{1}{2} + \frac{2}{4} + \frac{3}{8} + \cdots + \frac{n}{2^n}\right) = \lim\left(\frac{2}{2^0} - \frac{n + 2}{2^n}\right) = 2.$$

### Từ vựng

| Tiếng Anh | Nghĩa tiếng Việt |
| --- | --- |
| *Thus* | do đó, vì vậy |
| *Therefore* | do đó, vì vậy |

*Translated by NGUYEN PHU HOANG LAN (College of Science – Vietnam National University, Hanoi)*

## Bài dịch số 34

**Bài toán.** Tìm hệ số của $x^5$ trong khai triển của $(1 + x + 3x^2 + 4x^3)^{10}$.

**Lời giải.** Ta có $x^5 = x \cdot x \cdot x \cdot x \cdot x = x \cdot x \cdot x \cdot x^2 = x \cdot x \cdot x^3 = x \cdot x^2 \cdot x^2 = x^2 \cdot x^3$.

Điều đó có nghĩa là để viết $x^5$ ta có thể chọn $5$ trong $10$ thừa số của $(1 + x + 3x^2 + 4x^3)$ để sử dụng sự biểu diễn của $x^5$ qua $x$, hoặc chọn $3$ trong $10$ thừa số của $(1 + x + 3x^2 + 4x^3)$ để sử dụng sự biểu diễn của $x^3$ qua $x$ và sau đó chọn $1$ trong $7$ thừa số còn lại của $(1 + x + 3x^2 + 4x^3)$ để sử dụng $x^2$; ...

- Số các số hạng có dạng $x \cdot x \cdot x \cdot x \cdot x$ là $C_{10}^5$.
- Số các số hạng có dạng $x \cdot x \cdot x \cdot x^2$ là $C_{10}^3 \times 3 C_7^1$ (lưu ý rằng số $3$ là của $3x^2$).
- Số các số hạng có dạng $x \cdot x \cdot x^3$ là $C_{10}^2 \times 4 C_8^1$ (lưu ý rằng số $4$ là của $4x^3$).
- Số các số hạng có dạng $x \cdot x^2 \cdot x^2$ là $C_{10}^1 \times 3^2 C_9^2$ (lưu ý rằng số $3^2$ là của $3x^2 \times 3x^2$).
- Số các số hạng có dạng $x^2 \cdot x^3$ là $3 \times C_{10}^1 \times 4 C_9^1$ (lưu ý rằng số $3$ là của $3x^2$ và số $4$ là của $4x^3$).

Cộng tất cả các số trên ta được kết quả là $8532$. $\blacksquare$

*Nhận xét:* Tuyên dương các bạn có bài dịch tốt, gửi về Tòa soạn sớm: Đoàn Phú Thành (Hưng Yên), Nguyễn Đình Thông, Đỗ Trung Thái (Thừa Thiên Huế). — *Hồ Hải (Hội Toán học)*

## Đính chính (số 495)

Trên TH&TT số 495, tháng 9-2018 trong mục Đề ra kỳ này:
- **Bài T6/495** đã viết: *"... thỏa mãn $xyz = 1$..."*. Xin được sửa thành: *"... thỏa mãn $xyz = 1$; $xy, yz, zx$ khác $-1$..."*.
- **Bài T8/495** đã viết: *"$SA = SB = SC = a$... $SD = x$ ($0 < x < a\sqrt{14}$)..."*. Xin được sửa thành: *"$SA = SB = SC = 2a$... $SD = x$ ($0 < x < a\sqrt{15}$)..."*.

*Thành thật xin lỗi bạn đọc. — TH&TT.*
