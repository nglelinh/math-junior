---
layout: thtt_article
title: "Du lịch thế giới qua các bài toán hay — Bài 44 (T-2, MEMO 2017) & Bài tập đề nghị"
slug: "13-du-lich-the-gioi-qua-cac-bai-toan-hay-44"
section: "Du lịch thế giới qua các bài toán hay"
author: "Như Hoàng – Khánh Hữu (Hà Nội)"
issue: 515
month: 5
year: 2020
magazine_pages: "46"
lang: vi
permalink: /thtt/515/13-du-lich-the-gioi-qua-cac-bai-toan-hay-44/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/515/photos/sec-du-lich-the-gioi.webp' | relative_url }}" alt="Chuyên mục Du lịch thế giới qua các bài toán hay">
</figure>

**Bài 44 (T-2, MEMO 2017).** *Xác định hằng số thực $C$ nhỏ nhất có thể sao cho bất đẳng thức*
$$\left|x^3 + y^3 + z^3 + 1\right| \le C\left|x^5 + y^5 + z^5 + 1\right| \tag{1}$$
*luôn đúng với mọi số thực $x, y, z$ thỏa mãn $x + y + z = -1$.*

**Lời giải.**

*Cách 1.* Thay $1$ bởi $-(x + y + z)^3$ và $-(x + y + z)^5$ vào hai vế của $(1)$:
$$\left|x^3 + y^3 + z^3 - (x + y + z)^3\right| \le C\left|x^5 + y^5 + z^5 - (x + y + z)^5\right|. \tag{2}$$
Phân tích thành nhân tử, $(2)$ trở thành:
$$\left|3(x+y)(x+z)(y+z)\right| \le C\left|5(x+y)(x+z)(y+z)(x^2 + y^2 + z^2 + xy + xz + yz)\right|.$$
Nếu $(x+y)(x+z)(y+z) = 0$ thì $(1)$ trở thành đẳng thức. Xét $(x+y)(x+z)(y+z) \neq 0$, ta cần chứng minh:
$$3 \le 5C\left(x^2 + y^2 + z^2 + xy + xz + yz\right) \iff \frac{6}{5C} \le x^2 + y^2 + z^2 + (x+y+z)^2 \iff \frac{6}{5C} - 1 \le x^2 + y^2 + z^2.$$
Theo BĐT Bunyakovsky: $x^2 + y^2 + z^2 \ge \frac{(x+y+z)^2}{3} = \frac{1}{3}$ (dấu bằng khi $x = y = z = -\frac{1}{3}$).
Do đó $\frac{6}{5C} - 1 \le \frac{1}{3} \iff C \ge \frac{9}{10}$. Vậy giá trị nhỏ nhất là $C = \frac{9}{10}$.

*Cách 2.* Thay $z = -1 - x - y$ vào $(1)$ rồi rút gọn về:
$$3 \le 5C\left(x^2 + xy + y^2 + 1 + x + y\right).$$
Vì $x^2 + xy + y^2 + 1 + x + y = \left(x + \frac{y}{2} + \frac{1}{2}\right)^2 + \frac{3}{4}\left(y + \frac{1}{3}\right)^2 + \frac{2}{3} \ge \frac{2}{3}$, nên $3 \le 5C \cdot \frac{2}{3} \iff C \ge \frac{9}{10}$.

*Như Hoàng (Hà Nội)*

---

## Bài tập đề nghị

**Bài 46.** *Tìm tất cả các đa thức $P(x)$ với hệ số thực sao cho $\sin P(x) = P(\sin x), \; x \in \mathbb{R}$.*

*Khánh Hữu (Hà Nội)*
