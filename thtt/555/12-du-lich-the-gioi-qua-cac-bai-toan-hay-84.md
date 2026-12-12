---
layout: thtt_article
title: "Du lịch thế giới qua các bài toán hay — Giải bài toán 84 & Đề bài toán 86"
slug: "12-du-lich-the-gioi-qua-cac-bai-toan-hay-84"
section: "Du lịch thế giới qua các bài toán hay"
author: "Như Hoàng – Khánh Hữu"
issue: 555
month: 9
year: 2023
magazine_pages: "46"
pages: "46"
lang: vi
permalink: /thtt/555/12-du-lich-the-gioi-qua-cac-bai-toan-hay-84/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/555/photos/sec-du-lich.webp' | relative_url }}" alt="Chuyên mục Du lịch thế giới qua các bài toán hay">
</figure>

**BÀI TOÁN 84 (IMO 1997).** *Tìm tất cả các cặp $(a; b)$ các số nguyên $a \ge 1,\ b \ge 1$ thỏa mãn:*
$$a^{b^2} = b^a \quad (1).$$

**Lời giải.** *(Như Hoàng)*
Giả sử $(a; b)$ là một nghiệm và $d = (a; b)$. Khi đó $a = du,\ b = dv$ với $u, v \in \mathbb{N}^*,\ (u; v) = 1$. Phương trình (1) trở thành:
$$(du)^{dv^2} = (dv)^u \quad (2).$$
So sánh các số mũ trong (2) ta xét 3 trường hợp:

- **Trường hợp 1:** $dv^2 = u$. Từ (2) suy ra $u = v$. Vì $(u; v) = 1$ nên $u = v = 1$ và từ $dv^2 = u$ có $d = 1$. Suy ra $(a; b) = (1; 1)$ là một nghiệm.
- **Trường hợp 2:** $dv^2 > u$. Viết lại (2) thành $d^{dv^2 - u} \cdot u^{dv^2} = v^u$ (3), suy ra $u^{dv^2} \mid v^u$. Do $(u; v) = 1$ nên $u = 1$, vậy $d^{dv^2 - 1} = v$ (4). Nếu $d = 1$ thì $v = 1$, trái với $dv^2 > u$. Với $d \ge 2$ ta có $d^{dv^2 - 1} \ge 2^{2v^2 - 1} \ge 2^{2v - 1} > v$ với mọi $v \ge 1$ (chứng minh bằng quy nạp), mâu thuẫn với (4). Trường hợp này vô nghiệm.
- **Trường hợp 3:** $dv^2 < u$ (suy ra $u > d$). Viết lại (2) thành $u^{dv^2} = d^{u - dv^2} \cdot v^u$ (6), suy ra $v^u \mid u^{dv^2}$. Do $(u; v) = 1$ nên $v = 1$ và (6) trở thành $u^d = d^{u - d}$ (7). Do $u > d$ nên $d < u - d$.

  Từ (7) thấy mọi ước nguyên tố $p$ của $d$ cũng là ước nguyên tố của $u$. Gọi $\alpha, \beta$ là số mũ lớn nhất với $p^\alpha \mid u,\ p^\beta \mid d$. Từ (7) suy ra $\alpha d = \beta(u - d)$, chứng tỏ $\alpha > \beta$. Vậy $d \mid u$ hay $u = kd\ (k \in \mathbb{Z},\ k \ge 3$ do $u > 2d$). Thay $u = kd$ vào (7) ta được $k = d^{k - 2}$ (8).
  - Nếu $k = 3$ thì $d = 3 \Rightarrow u = 9 \Rightarrow a = 27,\ b = 3$.
  - Nếu $k = 4$ thì $d = 2 \Rightarrow u = 8 \Rightarrow a = 16,\ b = 2$.
  - Nếu $k \ge 5$ thì $d^{k - 2} \ge 2^{k - 2} > k$, không thỏa mãn (8).

Vậy phương trình có $3$ nghiệm $(a; b)$ là $(1; 1),\ (27; 3),\ (16; 2)$.

*Nhận xét:* Hoan nghênh hai bạn Phan Đại Hoàng (10A1, THPT chuyên Phan Bội Châu, Nghệ An) và Võ Hoàng Minh Khôi (10T1, THPT chuyên Nguyễn Quang Diêu, Đồng Tháp) đã giải đúng bài này.

## BÀI TẬP ĐỀ NGHỊ

**BÀI TOÁN 86.** *Chứng minh rằng với mọi số tự nhiên $n$ thì các số $\displaystyle\sum_{k=0}^{n} C_{2n+1}^{2k+1} 2^{3k}$ đều không chia hết cho $5$.*
*Khánh Hữu (Hà Nội)*
