---
layout: thtt_article
title: "Du lịch thế giới qua các bài toán hay — Bài 31 (Crux 2018) & Bài tập đề nghị"
slug: "14-du-lich-the-gioi-qua-cac-bai-toan-hay-31"
section: "Du lịch thế giới qua các bài toán hay"
author: "Như Hoàng – Khánh Hữu (Hà Nội)"
issue: 502
month: "04"
year: 2019
magazine_pages: "46"
lang: vi
permalink: /thtt/502/14-du-lich-the-gioi-qua-cac-bai-toan-hay-31/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/502/photos/sec-du-lich-the-gioi.webp' | relative_url }}" alt="Chuyên mục Du lịch thế giới qua các bài toán hay">
</figure>

Dưới đây là lời giải bài toán được đưa ra trong phần bài tập đề nghị ở TH&TT số 500, T2.2019.

### Bài 31 *(Crux 2018)*
*Tìm giới hạn:*
$$P = \lim_{n \to +\infty} \left\{(6 + \sqrt{35})^n\right\}, \quad \forall n \in \mathbb{N}^*,$$
*trong đó $\{x\} = x - [x]$ với $[x]$ là số nguyên lớn nhất không vượt quá $x$.*

**Lời giải.** Ta sẽ chứng minh $(6 + \sqrt{35})^n + (6 - \sqrt{35})^n \in \mathbb{N}$, $\forall n \in \mathbb{N}^*$.

Với $n = 1$, ta có $(6 + \sqrt{35})^1 + (6 - \sqrt{35})^1 = 12 \in \mathbb{N}$ (đúng). Giả sử khẳng định đúng đến $n = k$ và $n = k - 1$ ($k \ge 2$). Khi đó:
$$\begin{aligned}
(6 + \sqrt{35})^{k+1} + (6 - \sqrt{35})^{k+1}
&= \bigl((6 + \sqrt{35}) + (6 - \sqrt{35})\bigr)\bigl((6 + \sqrt{35})^k + (6 - \sqrt{35})^k\bigr) \\
&\quad - (6 + \sqrt{35})(6 - \sqrt{35})\bigl((6 + \sqrt{35})^{k-1} + (6 - \sqrt{35})^{k-1}\bigr) \\
&= 12\bigl((6 + \sqrt{35})^k + (6 - \sqrt{35})^k\bigr) - \bigl((6 + \sqrt{35})^{k-1} + (6 - \sqrt{35})^{k-1}\bigr) \in \mathbb{N}.
\end{aligned}$$

Mặt khác, với mọi $n \in \mathbb{N}^*$, do $0 < 6 - \sqrt{35} < 1$ nên $0 < (6 - \sqrt{35})^n < 1$ hay $0 < 1 - (6 - \sqrt{35})^n < 1$. Ta có với mọi $x \in \mathbb{N}$ và $0 < y < 1$ thì $[x + y] = x$. Áp dụng với $x = (6 + \sqrt{35})^n + (6 - \sqrt{35})^n - 1 \in \mathbb{N}$ và $y = 1 - (6 - \sqrt{35})^n$, ta được:
$$\left[(6 + \sqrt{35})^n\right] = (6 + \sqrt{35})^n + (6 - \sqrt{35})^n - 1.$$

Từ đó:
$$\left\{(6 + \sqrt{35})^n\right\} = (6 + \sqrt{35})^n - \left[(6 + \sqrt{35})^n\right] = 1 - (6 - \sqrt{35})^n.$$

Suy ra:
$$P = \lim_{n \to +\infty} \left(1 - (6 - \sqrt{35})^n\right) = 1 - 0 = 1.$$

**Nhận xét.** Để chứng minh $S_n = (6 + \sqrt{35})^n + (6 - \sqrt{35})^n \in \mathbb{N}$, có thể lập hệ thức truy hồi $S_n = 12S_{n-1} - S_{n-2}$, rồi từ $S_1, S_2 \in \mathbb{Z}$ và $S_n > 0$ suy ra $S_n \in \mathbb{N}$. Chỉ có bạn *Hoàng Tùng*, 12T, THPT chuyên KHTN, ĐHQG Hà Nội làm đúng bài này.

*NHƯ HOÀNG (Hà Nội)*

---

### Bài tập đề nghị
*Bạn đọc hãy gửi lời giải về Tòa soạn TH&TT trước ngày 31.5.2019.*

**Bài 31.** Tìm giá trị lớn nhất của biểu thức:
$$A = \frac{1}{m + n + 1} - \frac{1}{(m + 1)(n + 1)}$$
trong đó $m, n$ là các số nguyên dương.

*KHÁNH HỮU (Hà Nội)*
