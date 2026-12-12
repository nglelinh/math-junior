---
layout: thtt_article
title: "Du lịch thế giới qua các bài toán hay (Giải bài toán 105 – Đề bài toán 107)"
slug: "du-lich-the-gioi-qua-cac-bai-toan-hay-105-107"
section: "Du lịch thế giới qua các bài toán hay"
author: "Như Hoàng – Khánh Hữu (Hà Nội)"
issue: 577
month: 7
year: 2025
magazine_pages: "46, 43"
pages: "46, 43"
lang: vi
permalink: /thtt/577/du-lich-the-gioi-qua-cac-bai-toan-hay-105-107/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/577/photos/sec-dulich.webp' | relative_url }}" alt="Chuyên mục Du lịch thế giới qua các bài toán hay">
</figure>

## Giải Bài toán 105 (China 1988 and 1993)

**Đề bài.** Xét hai đường tròn đồng tâm bán kính $$R$$ và $$R_1$$ ($$R_1 > R$$) và một tứ giác lồi $$ABCD$$ nội tiếp đường tròn nhỏ. Các tia $$AB, BC, CD, DA$$ thứ tự cắt đường tròn lớn tại $$C_1, D_1, A_1, B_1$$. Chứng minh rằng

$$a)\;\frac{C_{A_1B_1C_1D_1}}{C_{ABCD}} \ge \frac{R_1}{R}; \qquad b)\;\frac{S_{A_1B_1C_1D_1}}{S_{ABCD}} \ge \left(\frac{R_1}{R}\right)^2,$$

trong đó $$C_{MNPQ}, S_{MNPQ}$$ lần lượt là chu vi và diện tích tứ giác $$MNPQ$$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/577/figures/art11-fig01.svg' | relative_url }}" alt="Hình vẽ Bài toán 105: hai đường tròn đồng tâm và tứ giác ABCD, A1B1C1D1">
</figure>

**Lời giải.**

a) Áp dụng bất đẳng thức Ptolemy cho các tứ giác $$OAB_1C_1$$, $$OBC_1D_1$$, $$OCD_1A_1$$, $$ODA_1B_1$$:

$$\begin{cases} AC_1 \cdot R_1 \le B_1C_1 \cdot R + AB_1 \cdot R_1 \\ BD_1 \cdot R_1 \le C_1D_1 \cdot R + BC_1 \cdot R_1 \\ CA_1 \cdot R_1 \le D_1A_1 \cdot R + CD_1 \cdot R_1 \\ DB_1 \cdot R_1 \le A_1B_1 \cdot R + DA_1 \cdot R_1. \end{cases}$$

Cộng vế theo vế với chú ý $$AC_1 = AB + BC_1$$, $$BD_1 = BC + CD_1$$, $$CA_1 = CD + DA_1$$, $$DB_1 = DA + AB_1$$, triệt tiêu $$R_1(AB_1 + BC_1 + CD_1 + DA_1)$$ ở hai vế ta được $$R_1 \cdot C_{ABCD} \le R \cdot C_{A_1B_1C_1D_1}$$, hay $$\dfrac{C_{A_1B_1C_1D_1}}{C_{ABCD}} \ge \dfrac{R_1}{R}$$.

b) Đặt $$AB = a, BC = b, CD = c, DA = d$$ và $$AB_1 = x, BC_1 = y, CD_1 = z, DA_1 = w$$. Do $$ABCD$$ nội tiếp nên $$\sin A = \sin C$$ và $$\sin B = \sin D$$:

$$S_{ABCD} = \frac{\sin A}{2}(ad + bc) = \frac{\sin B}{2}(ab + cd), \qquad S_{AB_1C_1} = \frac{x(a+y)\sin A}{2}.$$

Từ đó suy ra

$$\frac{S_{A_1B_1C_1D_1}}{S_{ABCD}} = 1 + \frac{x(a+y) + z(w+c)}{ad+bc} + \frac{y(b+z) + w(d+x)}{ab+cd}.$$

Phương tích của $$A_1, B_1, C_1, D_1$$ đối với đường tròn nhỏ bằng nhau: $$R_1^2 - R^2 = w(w+c) = x(x+d) = y(y+a) = z(z+b)$$. Do đó theo AM–GM:

$$\frac{S_{A_1B_1C_1D_1}}{S_{ABCD}} = 1 + (R_1^2 - R^2)\left[\frac{x}{y(ad+bc)} + \frac{z}{w(ad+bc)} + \frac{y}{z(ab+cd)} + \frac{w}{x(ab+cd)}\right] \ge 1 + \frac{4(R_1^2 - R^2)}{\sqrt{(ad+bc)(ab+cd)}}.$$

Lại có $$2\sqrt{(ad+bc)(ab+cd)} \le (a+c)(b+d) \le \dfrac{(a+b+c+d)^2}{4} \le \dfrac{(4\sqrt{2}R)^2}{4} = 8R^2$$, suy ra

$$\frac{S_{A_1B_1C_1D_1}}{S_{ABCD}} \ge 1 + \frac{4(R_1^2 - R^2)}{4R^2} = \left(\frac{R_1}{R}\right)^2.$$

Đẳng thức xảy ra khi $$ABCD$$ là hình vuông.

## Bài tập đề nghị — Bài toán 107

**Bài toán 107.** Cho tam giác $$ABC$$ và các điểm $$L, M, N$$ thứ tự thuộc các cạnh $$BC, CA, AB$$. Gọi $$P, Q, R$$ lần lượt là giao điểm của $$AL, BM, CN$$ với đường tròn ngoại tiếp tam giác $$ABC$$. Chứng minh rằng

$$\frac{AL}{LP} + \frac{BM}{MQ} + \frac{CN}{NR} \ge 9.$$

*Khánh Hữu (Hà Nội)*
