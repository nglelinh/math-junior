---
layout: thtt_article
title: "Du lịch thế giới qua các bài toán hay (Bài toán 93 – Bài toán 95)"
slug: "du-lich-the-gioi-qua-cac-bai-toan-hay-93-95"
section: "Du lịch thế giới qua các bài toán hay"
author: "Như Hoàng – Khánh Hữu"
issue: 565
month: 7
year: 2024
magazine_pages: "46"
pages: "46"
lang: vi
permalink: /thtt/565/du-lich-the-gioi-qua-cac-bai-toan-hay-93-95/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/565/photos/sec-du-lich.webp' | relative_url }}" alt="Chuyên mục Du lịch thế giới qua các bài toán hay">
</figure>

### GIẢI BÀI TOÁN 93 (USAMO, 1974)
*Cho $a, b, c$ là ba số nguyên phân biệt và $P$ là một đa thức với hệ số nguyên. Chứng minh rằng không thể xảy ra đồng thời $P(a) = b$, $P(b) = c$, $P(c) = a$.*

**Lời giải.**

- **Cách 1.** Giả sử xảy ra đồng thời $P(a) = b, P(b) = c, P(c) = a$. Khi đó tồn tại các đa thức hệ số nguyên $P_1, P_2, P_3$ sao cho:
  $$P(x) - b = (x - a)P_1(x) \ (1), \quad P(x) - c = (x - b)P_2(x) \ (2), \quad P(x) - a = (x - c)P_3(x) \ (3).$$
  Trong ba số $a, b, c$, chọn hai số có giá trị tuyệt đối hiệu lớn nhất; không mất tổng quát giả sử là $a$ và $c$, khi đó $|a - b| < |a - c| \ (4)$.
  Thay $x = c$ vào $(1)$ được $a - b = (c - a)P_1(c)$. Do $P_1(c) \in \mathbb{Z}$ và $a \ne b$ nên $|a - b| \ge |c - a|$, mâu thuẫn với $(4)$. Vậy điều giả sử là sai (đpcm).

- **Cách 2** *(của bạn Đặng Đinh Minh Tri, 8C2, THCS Lạc Viên, Ngô Quyền, Hải Phòng).*
  Dùng bổ đề: với hai số nguyên phân biệt $a, b$ và đa thức hệ số nguyên $P(x)$ thì $P(a) - P(b) \vdots (a - b)$.
  Áp dụng bổ đề ta có $b - c \vdots (a - b)$, $c - a \vdots (b - c)$, $a - b \vdots (c - a)$. Vì $a, b, c$ phân biệt nên $|a - b| \le |b - c| \le |c - a| \le |a - b| \Rightarrow |a - b| = |b - c| = |c - a|$. Nếu giả sử $a$ là số lớn nhất trong $3$ số thì suy ra $b = c$, mâu thuẫn. Vậy điều phải chứng minh đúng.

*Nhận xét (Như Hoàng):* Ngoài bạn Tri, bạn Vũ Minh Quang (10T2, THPT chuyên Lam Sơn, Thanh Hóa) cũng có lời giải đúng.

### BÀI TẬP ĐỀ NGHỊ — BÀI TOÁN 95
*(Gửi lời giải về Tòa soạn TH&TT trước ngày 31/8/2024)*

*Cho các số nguyên dương $a, b, c$ đều lớn hơn $1$ thỏa mãn*
$$\sqrt[a]{N\sqrt[b]{N\sqrt[c]{N}}} = \sqrt[36]{N^{25}}$$
*với mọi $N > 1$ (lưu ý: bản in có ký tự thừa $\sin A\sin B \le \sin^2\frac{C}{2}$ ở đầu dòng). Giá trị của $b$ bằng bao nhiêu?*
- **A.** $2$
- **B.** $3$
- **C.** $4$
- **D.** $5$
- **E.** $6$

*Khánh Hữu (Hà Nội)*
