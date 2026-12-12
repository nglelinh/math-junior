---
layout: thtt_article
title: "Du lịch thế giới qua các bài toán hay — Giải bài 44 (MEMO 2017) & Đề bài 46"
slug: "13-du-lich-the-gioi-qua-cac-bai-toan-hay-44"
section: "Du lịch thế giới qua các bài toán hay"
author: "Như Hoàng & Khánh Hữu (Hà Nội)"
issue: 515
month: 5
year: 2020
magazine_pages: "46"
pages: "46"
lang: vi
permalink: /thtt/515/13-du-lich-the-gioi-qua-cac-bai-toan-hay-44/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/515/photos/sec-du-lich-the-gioi.webp' | relative_url }}" alt="Chuyên mục Du lịch thế giới qua các bài toán hay">
</figure>

## Giải Bài 44 (T-2, MEMO 2017 — Đề nghị ở TH&TT số 513, T3.2020)

**Đề bài.** *Xác định hằng số thực $C$ nhỏ nhất có thể sao cho bất đẳng thức*
$$\left|x^3 + y^3 + z^3 + 1\right| \le C\left|x^5 + y^5 + z^5 + 1\right| \qquad (1)$$
*luôn đúng với mọi số thực $x, y, z$ thỏa mãn $x + y + z = -1$.*

**Lời giải.**

### Cách 1

Thay $1$ bởi $-(x + y + z)^3$ ở vế trái và bởi $-(x + y + z)^5$ ở vế phải của (1):
$$\left|x^3 + y^3 + z^3 - (x + y + z)^3\right| \le C\left|x^5 + y^5 + z^5 - (x + y + z)^5\right| \qquad (2).$$
Khi $z = -x$ thì hai vế của (2) đều bằng $0$, nên biểu thức hai vế chia hết cho $x + z$, tương tự cho $x + y$ và $y + z$. Phân tích thành nhân tử:
$$|3(x + y)(x + z)(y + z)| \le C\left|5(x + y)(x + z)(y + z)(x^2 + y^2 + z^2 + xy + xz + yz)\right|.$$
Nếu $(x + y)(x + z)(y + z) = 0$ thì (1) trở thành đẳng thức. Xét $(x + y)(x + z)(y + z) \ne 0$, ta cần:
$$3 \le 5C \cdot |x^2 + y^2 + z^2 + xy + xz + yz| \qquad (3).$$
Vì $x^2 + y^2 + z^2 + xy + xz + yz = \frac{1}{2}[x^2 + y^2 + z^2 + (x + y + z)^2] = \frac{1}{2}(x^2 + y^2 + z^2 + 1) > 0$, nên:
$$(3) \iff \frac{6}{5C} - 1 \le x^2 + y^2 + z^2.$$
Theo bất đẳng thức Bunyakovsky, $x^2 + y^2 + z^2 \ge \frac{(x + y + z)^2}{3} = \frac{1}{3}$ (dấu bằng khi $x = y = z = -\frac{1}{3}$). Do đó điều kiện cần và đủ là:
$$\frac{6}{5C} - 1 \le \frac{1}{3} \iff C \ge \frac{9}{10}.$$
Vậy hằng số nhỏ nhất cần tìm là $C = \frac{9}{10}$; đẳng thức xảy ra khi $(x + y)(x + z)(y + z) = 0$ hoặc $x = y = z = -\frac{1}{3}$.

### Cách 2

Thay $z = -1 - x - y$ vào hai vế của (1):
$$|3(x + 1)(y + 1)(x + y)| \le 5C|(x + 1)(y + 1)(x + y)|(x^2 + xy + y^2 + 1 + x + y) \qquad (4).$$
Nếu $(x + 1)(y + 1)(x + y) = 0$ thì hai vế bằng $0$. Trái lại, (4) tương đương:
$$3 \le 5C(x^2 + xy + y^2 + 1 + x + y) \qquad (5).$$
Ta có:
$$x^2 + xy + y^2 + 1 + x + y = \left(x + \frac{y}{2} + \frac{1}{2}\right)^2 + \frac{3}{4}\left(y + \frac{1}{3}\right)^2 + \frac{2}{3} \ge \frac{2}{3}.$$
Nên vế phải của (5) có giá trị nhỏ nhất là $\frac{10C}{3}$, suy ra $3 \le \frac{10C}{3} \iff C \ge \frac{9}{10}$.

*Nhận xét (Như Hoàng, Hà Nội):* Rất tiếc Tòa soạn chưa nhận được bài giải nào của bạn đọc cho bài này.

---

## Bài tập đề nghị

*(Gửi lời giải về Tòa soạn trước ngày 31/6/2020)*

**Bài 46.** *Tìm tất cả các đa thức $P(x)$ với hệ số thực sao cho*
$$\sin P(x) = P(\sin x), \quad \forall x \in \mathbb{R}.$$
*(Khánh Hữu — Hà Nội)*
