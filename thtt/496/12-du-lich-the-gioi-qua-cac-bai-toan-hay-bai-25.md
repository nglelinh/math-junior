---
layout: thtt_article
title: "Du lịch thế giới qua các bài toán hay (Giải đáp Bài 25 & Bài 27)"
slug: "12-du-lich-the-gioi-qua-cac-bai-toan-hay-bai-25"
section: "Du lịch thế giới qua các bài toán hay"
author: "Như Hoàng (Hà Nội) & Hoàng Chi (Hà Nội)"
issue: 496
month: 10
year: 2018
magazine_pages: "46"
lang: vi
permalink: /thtt/496/12-du-lich-the-gioi-qua-cac-bai-toan-hay-bai-25/
---

<figure class="thtt-fig thtt-emblem">
  <img src="{{ '/public/thtt/496/photos/hdr-thu-thach.webp' | relative_url }}" alt="Du lịch thế giới qua các bài toán hay">
</figure>

Trong bài kỳ này là lời giải bài toán được đưa ra trong phần bài tập đề nghị ở TH&TT số 494, T8.2018.

## Bài 25

*Tìm tất cả các ước số nguyên tố $p$ của $A = 2^{2017} - 1$, biết $p \le 9000$.*

**Lời giải.** Trước hết ta chứng minh bổ đề sau:

> **Bổ đề.** Nếu $2^m - 1,\; 2^n - 1$ đều chia hết cho số nguyên tố $p$, mà $n$ là số nguyên dương nhỏ nhất thì $m$ chia hết cho $n$.

*Chứng minh bổ đề.* Giả sử $m = nt + r$ với $t, r$ là các số nguyên không âm, $0 \le r < n$. Ta có:

$$2^m - 1 = 2^{nt+r} - 1 = 2^r(2^{nt} - 1) + 2^r - 1. \tag{1}$$

Vì $n$ là số nguyên dương nhỏ nhất nên $m \ge n$. Dựa vào hằng đẳng thức $a^k - b^k = (a - b)(a^{k-1} + a^{k-2}b + \dots + b^{k-1}) \;\vdots\; (a - b)$, suy ra $(2^{nt} - 1) \;\vdots\; (2^n - 1)$.

Theo giả thiết $(2^n - 1) \;\vdots\; p$ nên từ (1) ta đi đến $(2^r - 1) \;\vdots\; p$. Theo giả thiết $n$ là số nguyên dương nhỏ nhất mà $(2^n - 1) \;\vdots\; p$, kết hợp với $0 \le r < n$ suy ra $r = 0$. Từ đó ta thu được $m = nt$ (2), hay $m \;\vdots\; n$. Bổ đề được chứng minh.

**Quay lại bài toán.** Giả sử $p$ là ước số nguyên tố của $A = 2^{2017} - 1$ ($p \le 9000$). Chọn $m = 2017$. Gọi $n$ là số nguyên dương nhỏ nhất mà $(2^n - 1) \;\vdots\; p \Rightarrow p$ là số nguyên tố lẻ. Theo bổ đề ta có $m = 2017 = nt$. Nhưng do $2017$ là số nguyên tố nên $n = 2017$ ($n \ne 1$ vì nếu $n = 1$ thì $2^1 - 1 = 1 \not\vdots\; p$).

Do $p$ là số nguyên tố lẻ, nên theo định lí Fermat nhỏ ta có $(2^{p-1} - 1) \;\vdots\; p$ (3). Từ (3) và áp dụng bổ đề với $m = p - 1,\; n = 2017$, ta có $p - 1 = 2017t$. Vì $p$ là số nguyên tố lẻ nên $p = 4034t_1 + 1$, với số nguyên dương $t_1$.

Do $p \le 9000$ nên $4034t_1 + 1 \le 9000$, suy ra $4034t_1 \le 8999$ (4). Do $t_1$ nguyên dương nên từ (4) suy ra $t_1 \in \{1, 2\}$:
- Nếu $t_1 = 1 \Rightarrow p = 4034 \cdot 1 + 1 = 4035$ (không là nguyên tố).
- Nếu $t_1 = 2 \Rightarrow p = 4034 \cdot 2 + 1 = 8069$ là số nguyên tố: thỏa mãn bài toán.

Tóm lại, chỉ có một ước số nguyên tố $p \le 9000$ của $A = 2^{2017} - 1$ là số $8069$.

*Như Hoàng (Hà Nội)*

---

## Bài tập đề nghị

*Bạn đọc hãy gửi lời giải về Tòa soạn TH&TT trước ngày 30.11.2018:*

- **Bài 27.** Cho các số thực dương $x_1, x_2, x_3$. Chứng minh rằng:

$$\frac{(x_1^3 + x_2^3 + x_3^3)^2}{(x_1^2 + x_2^2 + x_3^2)^3} \le 1.$$

*Hoàng Chi (Hà Nội)*
