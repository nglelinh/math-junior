---
layout: thtt_article
title: "Du lịch thế giới qua các bài toán hay (Bài 25 & Bài 27)"
issue: 496
section: "Du lịch thế giới qua các bài toán hay"
author: "Như Hoàng & Hoàng Chi"
pages: "46"
permalink: /thtt/496/12-du-lich-the-gioi-qua-cac-bai-toan-hay/
lang: vi
---

<figure class="thtt-fig thtt-fig-banner">
  <img src="{{ '/public/thtt/496/photos/header-du-lich-the-gioi.webp' | relative_url }}" alt="Du lịch thế giới qua các bài toán hay">
</figure>

Trong bài kỳ này là lời giải bài toán được đưa ra trong phần bài tập đề nghị ở TH&TT số 494, tháng 8-2018.

## Bài 25

Tìm tất cả các ước số nguyên tố $p$ của $A = 2^{2017} - 1$, biết $p \le 9000$.

**Lời giải.** Trước hết ta chứng minh bổ đề sau:

*Bổ đề.* Nếu $2^m - 1, 2^n - 1$ đều chia hết cho số nguyên tố $p$, mà $n$ là số nguyên dương nhỏ nhất (thỏa mãn $p \mid 2^n - 1$), thì $m$ chia hết cho $n$.

*Chứng minh bổ đề.* Giả sử $m = nt + r$ với $t, r$ là các số nguyên không âm, $0 \le r < n$. Ta có:
$$2^m - 1 = 2^{nt + r} - 1 = 2^r(2^{nt} - 1) + 2^r - 1. \quad (1)$$
Vì $n$ là số nguyên dương nhỏ nhất nên $m \ge n$. Dựa vào hằng đẳng thức $a^t - b^t = (a - b)(a^{t-1} + a^{t-2}b + \cdots + b^{t-1}) \;\vdots\; (a - b)$, suy ra $(2^{nt} - 1) \;\vdots\; (2^n - 1)$. Theo giả thiết $(2^m - 1) \;\vdots\; p$ và $(2^n - 1) \;\vdots\; p$ nên từ $(1)$ ta đi đến $(2^r - 1) \;\vdots\; p$. Do $n$ là số nguyên dương nhỏ nhất mà $(2^n - 1) \;\vdots\; p$ và $0 \le r < n$, suy ra $r = 0$. Từ đó $m = nt$ $(2)$, tức $m \;\vdots\; n$.

*Quay lại bài toán.* Giả sử $p$ là ước nguyên tố của $A = 2^{2017} - 1$ ($p \le 9000$). Chọn $m = 2017$. Gọi $n$ là số nguyên dương nhỏ nhất mà $(2^n - 1) \;\vdots\; p \Rightarrow p$ là số nguyên tố lẻ. Theo bổ đề ta có $m = 2017 = nt$. Nhưng do $2017$ là số nguyên tố nên $n = 2017$ ($n \ne 1$ vì nếu $n = 1$ thì $2^1 - 1 = 1 \not\vdots\; p$).

Do $p$ là số nguyên tố lẻ, theo định lý Fermat nhỏ ta có $(2^{p-1} - 1) \;\vdots\; p$ $(3)$. Từ $(3)$ và áp dụng bổ đề với $m = p - 1, n = 2017$, ta có $p - 1 = 2017 t$. Vì $p$ là số nguyên tố lẻ nên $p = 4034 t_1 + 1$, với số nguyên dương $t_1$.

Do $p \le 9000$ nên $4034 t_1 + 1 \le 9000$, suy ra:
$$4034 t_1 \le 8999. \quad (4)$$
Do $t_1$ nguyên dương nên từ $(4)$ suy ra $t_1 \in \{1, 2\}$:
- Nếu $t_1 = 1 \Rightarrow p = 4034 \cdot 1 + 1 = 4035$ (không là nguyên tố).
- Nếu $t_1 = 2 \Rightarrow p = 4034 \cdot 2 + 1 = 8069$ là số nguyên tố, thỏa mãn bài toán.

Tóm lại, chỉ có một ước số nguyên tố $p \le 9000$ của $A = 2^{2017} - 1$ là số $8069$. $\blacksquare$

*Nhận xét:* Đa số các bạn tham gia giải bài này có lời giải đúng. Tuyên dương các bạn Lê Thị Thu Sương, Lê Thị Thúy Nga, Nguyễn Đình Thông, Đỗ Trung Thái (THPT chuyên Quốc học Huế, Thừa Thiên Huế). — *Như Hoàng (Hà Nội)*

---

## BÀI TẬP ĐỀ NGHỊ

*Bạn đọc hãy gửi lời giải về Tòa soạn TH&TT trước ngày 30.11.2018.*

**Bài 27.** Cho các số thực dương $x_1, x_2, x_3$. Chứng minh rằng:
$$\frac{(x_1^2 + x_2^2 + x_3^2)^3}{(x_1^3 + x_2^3 + x_3^3)^2} \le 3.$$

*Hoàng Chi (Hà Nội)*
