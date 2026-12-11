---
layout: thtt_article
title: "Về mối quan hệ giữa hai bất đẳng thức Côsi và Becnuli"
slug: "09-ve-moi-quan-he-giua-hai-bat-dang-thuc-cosi-va-becnuli"
section: "Diễn đàn dạy học toán"
author: "Lê Hải Khôi"
issue: 264
month: "06"
year: 1999
magazine_pages: "18"
pages: "18"
lang: vi
permalink: /thtt/264/09-ve-moi-quan-he-giua-hai-bat-dang-thuc-cosi-va-becnuli/
---

*Lê Hải Khôi (Hà Nội)*

Bất đẳng thức Côsi:
$$\frac{a_1 + a_2 + \dots + a_n}{n} \ge \sqrt[n]{a_1 a_2 \dots a_n}, \quad \forall a_1, a_2, \dots, a_n \ge 0,\; \forall n \in \mathbb{N}^*. \tag{1}$$

Bất đẳng thức Becnuli:
$$(1 + x)^n \ge 1 + nx, \quad \forall x \ge -1,\; \forall n \in \mathbb{N}^*. \tag{2}$$

Như chúng ta đã biết có nhiều cách chứng minh các bất đẳng thức này: trực tiếp hay gián tiếp, dài hay ngắn, đơn giản hay phức tạp, v.v... Dưới đây trình bày cách chứng minh bất đẳng thức này nhờ bất đẳng thức kia.

## Từ Côsi suy ra Becnuli

Giả sử có bất đẳng thức Côsi, ta cần chứng minh $(2)$. Nếu $1 + nx \le 0$ thì do vế trái của $(2)$ không âm nên bất đẳng thức đúng. Trong trường hợp $1 + nx > 0$, xét $n - 1$ số $1$ và số $1 + nx$, theo bất đẳng thức Côsi ta có:
$$\frac{1 + 1 + \dots + 1 + (1 + nx)}{n} \ge \sqrt[n]{1 \cdot 1 \cdots 1 \cdot (1 + nx)},$$
tức là được $(2)$.

## Từ Becnuli suy ra Côsi

Ngược lại, giả sử có bất đẳng thức Becnuli ta cần chứng minh $(1)$. Đặt $1 + x = t$, ta có thể viết $(2)$ dưới dạng:
$$t^j \ge 1 + j(t - 1), \quad \forall t \ge 0,\; \forall j \in \mathbb{N}^*,$$
hay là:
$$t^j \ge jt - (j - 1), \quad \forall t \ge 0,\; \forall j \in \mathbb{N}^*. \tag{3}$$

Xét $n$ số không âm $a_1, a_2, \dots, a_n$. Trong trường hợp có một số nào đó bằng $0$ bất đẳng thức $(1)$ là hiển nhiên, do đó có thể giả thiết rằng $a_j > 0$, $\forall j = 1, 2, \dots, n$.

Kí hiệu:
$$S_j = \frac{a_1 + a_2 + \dots + a_j}{j}, \quad j = 1, 2, \dots, n.$$

Khi đó các bất đẳng thức $(3)$ với $t = \dfrac{S_j}{S_{j - 1}}$ ($j = 2, \dots, n$) cho ta:
$$\left(\frac{S_j}{S_{j - 1}}\right)^j \ge j \frac{S_j}{S_{j - 1}} - (j - 1).$$

Do đó:
$$S_j^j \ge \bigl[j S_j - (j - 1) S_{j - 1}\bigr] S_{j - 1}^{j - 1} = a_j S_{j - 1}^{j - 1}, \quad j = 2, 3, \dots, n.$$

Vậy là chúng ta có:
$$S_n^n \ge a_n S_{n - 1}^{n - 1} \ge a_n a_{n - 1} S_{n - 2}^{n - 2} \ge \dots \ge a_n a_{n - 1} \dots a_2 S_1 = a_n a_{n - 1} \dots a_2 a_1. \tag{4}$$

Thay $S_n = \dfrac{a_1 + a_2 + \dots + a_n}{n}$ vào $(4)$ và khai căn ta được bất đẳng thức Côsi.
