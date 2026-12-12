---
layout: thtt_article
title: "Du lịch thế giới qua các bài toán hay (Bài toán 76 & Bài toán 78)"
slug: "13-du-lich-the-gioi-qua-cac-bai-toan-hay-76"
section: "Du lịch thế giới qua các bài toán hay"
author: "Như Hoàng – Khánh Hữu"
issue: 547
month: 1
year: 2023
magazine_pages: "46"
pages: "46"
lang: vi
permalink: /thtt/547/13-du-lich-the-gioi-qua-cac-bai-toan-hay-76/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/547/photos/sec-du-lich-the-gioi.webp' | relative_url }}" alt="Chuyên mục Du lịch thế giới qua các bài toán hay">
</figure>

## Bài toán 76 (APMO, 2021)
*Tìm số nguyên dương lớn nhất $N$ sao cho tất cả các số trong tập hợp $\{1, 2, 3, \ldots, N\}$ chia hết cho $3$ bằng số tất cả các số chia hết cho $5$ hoặc $7$ hoặc cả hai.*

**Lời giải.** Ta có số các số trong tập hợp $\{1, 2, 3, \ldots, N\}$ chia hết cho $3, 5, 7$ và $35$ tương ứng là $\left[\dfrac{N}{3}\right], \left[\dfrac{N}{5}\right], \left[\dfrac{N}{7}\right], \left[\dfrac{N}{35}\right]$.

Tổng các số chia hết cho $5$, cho $7$ hoặc cả hai là $\left[\dfrac{N}{5}\right] + \left[\dfrac{N}{7}\right] - \left[\dfrac{N}{35}\right]$. Bài toán trở thành tìm nghiệm nguyên dương lớn nhất của phương trình:
$$\left[\frac{N}{3}\right] = \left[\frac{N}{5}\right] + \left[\frac{N}{7}\right] - \left[\frac{N}{35}\right] \quad (1).$$

Giả sử $N$ là nghiệm cần tìm. Chia $N$ cho $35$ ta được $N = 35k + r$, với $k, r \in \mathbb{N}$ và $0 \le r \le 34$. Thay vào (1) ta có:
$$11k + \left[\frac{2k + r}{3}\right] = 7k + \left[\frac{r}{5}\right] + 5k + \left[\frac{r}{7}\right] - k - \left[\frac{r}{35}\right].$$
Vì $0 \le r \le 34$ nên $\left[\dfrac{r}{35}\right] = 0$, do đó $\left[\dfrac{2k + r}{3}\right] = \left[\dfrac{r}{5}\right] + \left[\dfrac{r}{7}\right]$.

Theo định nghĩa phần nguyên, ta có $\dfrac{2k + r - 3}{3} \le \left[\dfrac{2k + r}{3}\right] = \left[\dfrac{r}{5}\right] + \left[\dfrac{r}{7}\right] \le \dfrac{r}{5} + \dfrac{r}{7} = \dfrac{12r}{35}$
$$\Leftrightarrow 70k + 35r - 105 \le 36r \Leftrightarrow 70k \le 105 + r \le 105 + 34 = 139 \Leftrightarrow k \le 1.$$
Vì $k \in \mathbb{N}$ và $N$ lớn nhất nên $k = 1$, khi đó $N = 35 + r \le 69$. Thử lại với $N = 69, 68, 67, \ldots$ ta thấy $N = 65$ là số tự nhiên lớn nhất thỏa mãn yêu cầu của bài toán.

*Nhận xét:* Hoan nghênh bạn Nguyễn Hùng Cường (xã Nhơn Mỹ, TX. An Nhơn, Bình Định) đã có lời giải đúng. — **Như Hoàng**

## Bài tập đề nghị — Bài toán 78
*Tìm tất cả các nghiệm nguyên của phương trình*
$$x^3 + (x + 1)^3 + (x + 2)^3 + \cdots + (x + 7)^3 = y^3.$$

*Bạn đọc gửi lời giải về Tòa soạn trước ngày 28/2/2023.* — **Khánh Hữu (Hà Nội)**
