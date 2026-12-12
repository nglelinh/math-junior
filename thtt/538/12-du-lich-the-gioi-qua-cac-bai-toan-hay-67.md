---
layout: thtt_article
title: "Du lịch thế giới qua các bài toán hay — Giải bài toán 67 & Đề bài toán 69"
slug: "12-du-lich-the-gioi-qua-cac-bai-toan-hay-67"
section: "Du lịch thế giới qua các bài toán hay"
author: "Như Hoàng, Khánh Hữu"
issue: 538
month: 4
year: 2022
magazine_pages: "46"
pages: "46"
lang: vi
permalink: /thtt/538/12-du-lich-the-gioi-qua-cac-bai-toan-hay-67/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/538/photos/sec-dltg.webp' | relative_url }}" alt="Chuyên mục Du lịch thế giới qua các bài toán hay">
</figure>

## Giải Bài toán 67 (IMO 1994)

**Bài toán 67.** *Tìm tất cả các cặp số nguyên dương $(m; n)$ sao cho $\dfrac{n^3 + 1}{mn - 1}$ là số nguyên.*

### Cách 1

Nhận xét $\gcd(mn - 1, m^3) = 1$, nên $mn - 1 \mid n^3 + 1 \Rightarrow mn - 1 \mid m^3(n^3 + 1) = (m^3 n^3 - 1) + (m^3 + 1) \Rightarrow mn - 1 \mid m^3 + 1$ (tính đối xứng giữa $m$ và $n$).

- **Trường hợp $m = n$:** $\dfrac{n^3 + 1}{n^2 - 1} = \dfrac{n^2 - n + 1}{n - 1} = n + \dfrac{1}{n - 1} \in \mathbb{Z} \Leftrightarrow n = 2$, cho cặp $(2; 2)$.
- **Trường hợp $m > n$:**
  - Nếu $n = 1$: $\dfrac{2}{m - 1} \in \mathbb{Z} \Rightarrow m \in \{2; 3\}$, cho $(2; 1)$ và $(3; 1)$.
  - Nếu $n \ge 2$: Do $n^3 + 1 \equiv 1 \pmod n$ và $mn - 1 \equiv -1 \pmod n$, ta đặt $\dfrac{n^3 + 1}{mn - 1} = kn - 1$ ($k \in \mathbb{Z}^+$). Vì $m > n$ nên:
    $$kn - 1 < \frac{n^3 + 1}{n^2 - 1} = n + \frac{1}{n - 1} \Leftrightarrow (k - 1)n < 1 + \frac{1}{n - 1} \Rightarrow k = 1.$$
    Khi đó $n^3 + 1 = (n - 1)(mn - 1) \Rightarrow m = \dfrac{n^2 + 1}{n - 1} = n + 1 + \dfrac{2}{n - 1} \in \mathbb{Z} \Leftrightarrow n \in \{2; 3\}$. Cả hai đều cho $m = 5$, thu được $(5; 2)$ và $(5; 3)$.

Kết hợp tính đối xứng, có tất cả **9 cặp** $(m; n)$ thỏa mãn:
$$(2; 2),\ (2; 1),\ (3; 1),\ (5; 2),\ (5; 3),\ (1; 2),\ (1; 3),\ (2; 5),\ (3; 5).$$

### Cách 2 (Trần Việt Anh, THCS & THPT Archimedes Đông Anh, Hà Nội)

Đặt $\dfrac{n^3 + 1}{mn - 1} = k \Rightarrow k(mn - 1) = n^3 + 1 \Rightarrow n \mid k + 1 \Rightarrow k = nx - 1\ (x \in \mathbb{Z}^+)$. Thay vào được:
$$n^3 + 1 = (nx - 1)(mn - 1) \Rightarrow n^2 - mxn + m + x = 0.$$
Phương trình bậc hai $t^2 - mxt + m + x = 0$ có một nghiệm nguyên dương $n$, gọi nghiệm thứ hai là $p \in \mathbb{Z}^+$. Theo định lý Viète:
$$\begin{cases} n + p = mx \\ np = m + x. \end{cases} \quad (1)$$
- Nếu $m = n = p = x = 2$: thỏa mãn $(1)$.
- Nếu cả $4$ số $m, n, p, x > 1$ (không đồng thời bằng $2$): từ $np \ge n + p$ và $mx \ge m + x$ dẫn tới vô lý trừ trường hợp cả bốn đều bằng $2$.
- Do đó ít nhất một trong $4$ số bằng $1$:
  - **TH1:** $x = 1 \Rightarrow np = n + p + 1 \Rightarrow (n - 1)(p - 1) = 2 \Rightarrow \{n, p\} = \{2, 3\} \Rightarrow m = 5$. Tương tự khi $m = 1$ có $x = 5$.
  - **TH2:** $n = 1 \Rightarrow mx = m + x + 1 \Rightarrow (m - 1)(x - 1) = 2 \Rightarrow \{m, x\} = \{2, 3\} \Rightarrow p = 5$. Tương tự khi $p = 1$ có $n = 5$.

Tổng hợp lại ta tìm đủ $9$ cặp nghiệm như Cách 1.

*Nhận xét:* Ngoài bạn Trần Việt Anh, bạn Trần Thị Thanh Thư (THPT chuyên Quốc học Huế) cũng giải đúng bài này. — *Như Hoàng*

## Bài tập đề nghị — Bài toán 69

**Bài toán 69.** Giả sử $x$ là nghiệm của phương trình $(3 + 2\sqrt{2})^x = (\sqrt{2} - 1)^x + 3$. Chứng minh rằng khi đó $x$ cũng là nghiệm của phương trình
$$(\sqrt{2} + 1)^x = 2\cos\frac{\pi}{9}.$$
*Khánh Hữu (Hà Nội)* — Hạn gửi lời giải: trước ngày 31/5/2022.
