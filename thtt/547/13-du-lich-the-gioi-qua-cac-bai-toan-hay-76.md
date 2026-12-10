---
layout: thtt_article
title: "Du lịch thế giới qua các bài toán hay — Bài toán 76 (APMO 2021) & Bài tập đề nghị (Bài toán 78)"
slug: "13-du-lich-the-gioi-qua-cac-bai-toan-hay-76"
section: "Du lịch thế giới qua các bài toán hay"
author: "Như Hoàng & Khánh Hữu"
issue: 547
month: 1
year: 2023
magazine_pages: "46"
lang: vi
permalink: /thtt/547/13-du-lich-the-gioi-qua-cac-bai-toan-hay-76/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/547/photos/sec-du-lich-the-gioi.webp' | relative_url }}" alt="Chuyên mục Du lịch thế giới qua các bài toán hay">
</figure>

### BÀI TOÁN 76 *(APMO, 2021)*
*Tìm số nguyên dương lớn nhất $N$ sao cho tất cả các số trong tập hợp $\{1, 2, 3, \ldots, N\}$ chia hết cho $3$ bằng số tất cả các số chia hết cho $5$ hoặc $7$ hoặc cả hai.*

**Lời giải.** Ta có số các số trong tập hợp $\{1, 2, 3, \ldots, N\}$ chia hết cho $3, 5, 7$ và $35$ tương ứng là:
$$\left[\frac{N}{3}\right],\ \left[\frac{N}{5}\right],\ \left[\frac{N}{7}\right],\ \left[\frac{N}{35}\right].$$

Vì $\left[\dfrac{N}{5}\right]$ là các số chia hết cho $5$, trong đó có cả các số chia hết cho $7$ nên số các số chia hết cho $5$ mà không chia hết cho $7$ là $\left[\dfrac{N}{5}\right] - \left[\dfrac{N}{35}\right]$.

Tương tự, số các số chia hết cho $7$ mà không chia hết cho $5$ là $\left[\dfrac{N}{7}\right] - \left[\dfrac{N}{35}\right]$.

Vậy tổng các số chia hết cho $5$, cho $7$ hoặc cả hai là:
$$\left(\left[\frac{N}{5}\right] - \left[\frac{N}{35}\right]\right) + \left(\left[\frac{N}{7}\right] - \left[\frac{N}{35}\right]\right) + \left[\frac{N}{35}\right] = \left[\frac{N}{5}\right] + \left[\frac{N}{7}\right] - \left[\frac{N}{35}\right].$$

Bài toán trở thành: Tìm nghiệm nguyên dương lớn nhất của phương trình:
$$\left[\frac{N}{3}\right] = \left[\frac{N}{5}\right] + \left[\frac{N}{7}\right] - \left[\frac{N}{35}\right]. \quad (1)$$

Giả sử $N$ là nghiệm cần tìm. Chia $N$ cho $35$ ta được $N = 35k + r$, với $k, r \in \mathbb{N}$ và $0 \le r \le 34$. Thay vào $(1)$ ta có:
$$\left[\frac{35k + r}{3}\right] = \left[\frac{35k + r}{5}\right] + \left[\frac{35k + r}{7}\right] - \left[\frac{35k + r}{35}\right]$$
$$\iff 11k + \left[\frac{2k + r}{3}\right] = 7k + \left[\frac{r}{5}\right] + 5k + \left[\frac{r}{7}\right] - k - \left[\frac{r}{35}\right].$$

Vì $0 \le r \le 34$ nên $\left[\dfrac{r}{35}\right] = 0$, do đó:
$$\left[\frac{2k + r}{3}\right] = \left[\frac{r}{5}\right] + \left[\frac{r}{7}\right].$$

Theo định nghĩa phần nguyên, ta có:
$$\left[\frac{r}{5}\right] \le \frac{r}{5};\quad \left[\frac{r}{7}\right] \le \frac{r}{7};\quad \frac{2k + r}{3} - 1 \le \left[\frac{2k + r}{3}\right] \Rightarrow \frac{2k + r - 3}{3} \le \left[\frac{2k + r}{3}\right].$$

Từ đây ta có đánh giá:
$$\frac{2k + r - 3}{3} \le \left[\frac{2k + r}{3}\right] = \left[\frac{r}{5}\right] + \left[\frac{r}{7}\right] \le \frac{r}{5} + \frac{r}{7}$$
$$\iff \frac{2k + r - 3}{3} \le \frac{12r}{35} \iff 70k + 35r - 105 \le 36r \iff 70k \le 105 + r \le 105 + 34 = 139 \iff k \le 1.$$

Vì $k$ là số nguyên không âm và số $N$ cần tìm là số lớn nhất nên $k = 1$. Khi đó:
$$N = 35k + r = 35 + r \le 35 + 34 = 69.$$

Thử lại với $N = 69, 68, 67, \ldots$ ta thấy $N = 65$ là số tự nhiên lớn nhất thỏa mãn yêu cầu của bài toán.

*Nhận xét.* Hoan nghênh bạn Nguyễn Hùng Cường (xã Nhơn Mỹ, TX. An Nhơn, Bình Định) đã có lời giải đúng.
— *Như Hoàng*

---

### BÀI TẬP ĐỀ NGHỊ *(Gửi lời giải về Tòa soạn TH&TT trước ngày 28/2/2023)*

**BÀI TOÁN 78.** *Tìm tất cả các nghiệm nguyên của phương trình:*
$$x^3 + (x + 1)^3 + (x + 2)^3 + \cdots + (x + 7)^3 = y^3.$$

— *Khánh Hữu (Hà Nội)*
