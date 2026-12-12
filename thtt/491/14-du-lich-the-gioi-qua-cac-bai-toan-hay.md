---
layout: thtt_article
title: "Du lịch thế giới qua các bài toán hay — Bài 20 (USA TST 2003) & Bài 22"
slug: 14-du-lich-the-gioi-qua-cac-bai-toan-hay
section: "Du lịch thế giới qua các bài toán hay"
author: "Như Hoàng (Hà Nội)"
issue: 491
month: "05"
year: 2018
magazine_pages: "45"
pages: [47]
lang: vi
permalink: /thtt/491/14-du-lich-the-gioi-qua-cac-bai-toan-hay/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/491/photos/header-du-lich-the-gioi.webp' | relative_url }}" alt="Chuyên mục Du lịch thế giới qua các bài toán hay">
</figure>

## Bài 20 *(USA TST 2003 — Đề nghị từ Số 489, 3/2018)*
*Tìm tất cả các bộ ba số nguyên tố $(p, q, r)$ sao cho:*

$$p \mid q^r + 1, \quad q \mid r^p + 1, \quad r \mid p^q + 1.$$

**Lời giải.** Xét hai trường hợp:

- **TH1:** $p, q, r$ đều khác $2$. Khi đó $p \nmid q^r - 1$, $q \nmid r^p - 1$, $r \nmid p^q - 1$, nên:
  $$\begin{cases} p \mid q^{2r} - 1 \\ q \mid r^{2p} - 1 \\ r \mid p^{2q} - 1 \end{cases} \Rightarrow \begin{cases} \operatorname{ord}_p(q) \in \{1, 2, 2r\} \mid p - 1 \\ \operatorname{ord}_q(r) \in \{1, 2, 2p\} \mid q - 1 \\ \operatorname{ord}_r(p) \in \{1, 2, 2q\} \mid r - 1. \end{cases}$$
  Nếu $\operatorname{ord}_p(q), \operatorname{ord}_q(r), \operatorname{ord}_r(p) \in \{1, 2\}$ thì $q \equiv \pm 1 \pmod p$, $r \equiv \pm 1 \pmod q$, $p \equiv \pm 1 \pmod r$. Vì $p, q, r$ lẻ và khác nhau nên $q \pm 1 \ge 2p$, $r \pm 1 \ge 2q$, $p \pm 1 \ge 2r$ (vô lí).
  Do đó không mất tính tổng quát giả sử $\operatorname{ord}_p(q) = 2r \Rightarrow 2r \mid p - 1 \Rightarrow p \equiv 1 \pmod r$. Khi đó $p^q + 1 \equiv 2 \not\equiv 0 \pmod r$, mâu thuẫn.

- **TH2:** Không mất tính tổng quát giả sử $p = 2$. Từ $2 \mid q^r + 1 \Rightarrow q$ lẻ; từ $r \mid 2^q + 1 \Rightarrow r$ lẻ. Ta có:
  $$\begin{cases} q \mid r^4 - 1 \\ r \mid 2^{2q} - 1 \end{cases} \Rightarrow \begin{cases} \operatorname{ord}_q(r) \in \{1, 4\} \mid q - 1 \\ \operatorname{ord}_r(2) \in \{1, 2, 2q\} \mid r - 1. \end{cases}$$
  - Nếu $\operatorname{ord}_r(2) = 1$: $2 \equiv 1 \pmod r$, vô lí.
  - Nếu $\operatorname{ord}_r(2) = 2$: $r = 3$, suy ra $q \mid 3^4 - 1 = 80$, thử lại được $q = 5$. Bộ $(2, 5, 3)$ thỏa mãn vì $2 \mid 5^3 + 1 = 126$, $5 \mid 3^2 + 1 = 10$, $3 \mid 2^5 + 1 = 33$.
  - Nếu $\operatorname{ord}_r(2) = 2q$: $2q \mid r - 1 \Rightarrow r \equiv 1 \pmod q \Rightarrow r^p + 1 \equiv 2 \not\equiv 0 \pmod q$, mâu thuẫn.

Vậy các bộ ba số nguyên tố $(p, q, r)$ cần tìm là $(2, 5, 3)$, $(3, 2, 5)$, $(5, 3, 2)$.

## Bài tập đề nghị — Bài 22 *(Gửi lời giải trước ngày 30/6/2018)*
*Chứng minh rằng với mọi số thực $a$, phương trình*

$$x_1^2 + x_2^2 + x_3^2 + x_4^2 = x_1 x_2 x_3 + x_1 x_2 x_4 + x_1 x_3 x_4 + x_2 x_3 x_4$$

*có một nghiệm $(x_1, x_2, x_3, x_4)$ mà $x_1, x_2, x_3, x_4$ là các số nguyên đều lớn hơn $a$.*
