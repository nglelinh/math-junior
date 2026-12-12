---
layout: thtt_article
title: "Du lịch thế giới qua các bài toán hay — Bài 48 (Moscow MO) & Bài toán 50"
slug: "12-du-lich-the-gioi-qua-cac-bai-toan-hay-48"
section: "Du lịch thế giới qua các bài toán hay"
author: "Như Hoàng & Khánh Hữu (Hà Nội)"
issue: 519
month: 9
year: 2020
magazine_pages: "46"
pages: "46"
lang: vi
permalink: /thtt/519/12-du-lich-the-gioi-qua-cac-bai-toan-hay-48/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/519/photos/sec-du-lich-the-gioi.webp' | relative_url }}" alt="Chuyên mục Du lịch thế giới qua các bài toán hay">
</figure>

## Bài 48 (Moscow Mathematical Olympiad)

**Đề bài.** Chứng minh rằng với mọi số nguyên $n \ge 6$ thì:
$$\left(\frac{n}{2}\right)^n > n! > \left(\frac{n}{3}\right)^n. \quad (1)$$

**Lời giải.** Trước hết chứng minh bất đẳng thức phụ:
$$2 \le \left(1 + \frac{1}{n}\right)^n \le 3. \quad (*)$$
Bằng quy nạp theo $k$ ($1 \le k \le n$), ta chứng minh:
$$1 + \frac{k}{n} \le \left(1 + \frac{1}{n}\right)^k < 1 + \frac{k}{n} + \frac{k^2}{n^2}. \quad (**)$$
- Với $k = 1$: $(**)$ hiển nhiên đúng.
- Giả sử $(**)$ đúng với $k < n$, xét $k + 1$:
  - Vế trái:
    $$\left(1 + \frac{1}{n}\right)^{k+1} \ge \left(1 + \frac{k}{n}\right)\left(1 + \frac{1}{n}\right) = 1 + \frac{k + 1}{n} + \frac{k}{n^2} > 1 + \frac{k + 1}{n}.$$
  - Vế phải (chú ý $k + 1 \le n \implies k^2 < n(k + 1)$):
    $$\left(1 + \frac{1}{n}\right)^{k+1} < \left(1 + \frac{k}{n} + \frac{k^2}{n^2}\right)\left(1 + \frac{1}{n}\right) = 1 + \frac{k + 1}{n} + \frac{(k + 1)^2}{n^2} - \frac{n(k + 1) - k^2}{n^3} < 1 + \frac{k + 1}{n} + \frac{(k + 1)^2}{n^2}.$$
Cho $k = n$ vào $(**)$ ta nhận được $(*)$.

Bây giờ chứng minh $(1)$ bằng quy nạp theo $n \ge 6$:
- Với $n = 6$: $\left(\dfrac{6}{2}\right)^6 = 3^6 = 729 > 6! = 720 > 2^6 = 64 = \left(\dfrac{6}{3}\right)^6$ (đúng).
- Giả sử $(1)$ đúng với $n \ge 6$. Để chứng minh $(1)$ đúng với $n + 1$, chỉ cần chỉ ra:
  $$\frac{\left(\dfrac{n + 1}{2}\right)^{n+1}}{\left(\dfrac{n}{2}\right)^n} \ge n + 1 \ge \frac{\left(\dfrac{n + 1}{3}\right)^{n+1}}{\left(\dfrac{n}{3}\right)^n} \iff \frac{1}{2}\left(1 + \frac{1}{n}\right)^n \ge 1 \ge \frac{1}{3}\left(1 + \frac{1}{n}\right)^n.$$
Bất đẳng thức này hiển nhiên đúng theo $(*)$. Vậy $(1)$ được chứng minh.

*Nhận xét (Như Hoàng, Hà Nội):* Rất tiếc là chưa có bạn đọc nào gửi lời giải đúng cho bài này.

---

## Bài tập đề nghị — Bài toán 50

**Bài toán 50.** Tìm các số nguyên $a, b, c$ phân biệt khác $0$ sao cho đa thức bậc $4$ với hệ số nguyên sau có thể viết thành tích của hai đa thức (khác hằng) với hệ số nguyên:
$$x(x - a)(x - b)(x - c) + 1.$$
*Khánh Hữu (Hà Nội)*
*(Hạn gửi lời giải về Tòa soạn trước ngày 31/10/2020.)*
