---
layout: thtt_article
title: "Du lịch thế giới qua các bài toán hay (Bài toán 89 & Bài toán 91)"
slug: "12-du-lich-the-gioi-qua-cac-bai-toan-hay-89"
section: "Du lịch thế giới qua các bài toán hay"
author: "Như Hoàng – Khánh Hữu"
issue: 561
month: 3
year: 2024
magazine_pages: "46"
pages: "46"
lang: vi
permalink: /thtt/561/12-du-lich-the-gioi-qua-cac-bai-toan-hay-89/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/561/photos/sec-du-lich-the-gioi.webp' | relative_url }}" alt="Chuyên mục Du lịch thế giới qua các bài toán hay">
</figure>

## Giải Bài toán 89

*(Cuộc thi toán học mùa đông tại Bulgaria, 1995).* *Tìm tất cả các tham số thực $p$ để miền giá trị của hàm số $\dfrac{2(1 - p) + \cos x}{p - \sin^2 x}$ chứa đoạn $[1; 2]$.*

**Lời giải.** Đặt $y = \cos x \in [-1; 1]$ và $q = 1 - p$. Bài toán trở thành: tìm $q \in \mathbb{R}$ sao cho với mọi $k \in [1; 2]$, phương trình
$$\frac{2q + y}{y^2 - q} = k \Leftrightarrow ky^2 - y - q(k + 2) = 0$$
có ít nhất một nghiệm $y_0 \in [-1; 1]$ với $y_0^2 \ne q$.

Nếu $y_0^2 = q$ thì $-y_0 - 2q = 0 \Leftrightarrow y_0 = -2q \Rightarrow 4q^2 = q \Leftrightarrow q = 0$ hoặc $q = \dfrac{1}{4}$.
- Với $q = 0$: phương trình $ky^2 - y = 0$ có nghiệm $y_2 = \dfrac{1}{k} \in [-1; 1]$ và $y_2^2 \ne 0$. Vậy $q = 0$ thỏa mãn.
- Với $q = \dfrac{1}{4}$: phương trình có nghiệm $y_1 = -\dfrac{1}{2}$ (vi phạm $y_0^2 = q$) và $y_2 = \dfrac{1}{2} + \dfrac{1}{k} \in [-1; 1]$ chỉ khi $k = 2$. Vậy $q = \dfrac{1}{4}$ không thỏa mãn.

Xét $q \ne 0$ và $q \ne \dfrac{1}{4}$. Phương trình $g(y) = ky^2 - y - q(k + 2) = 0$ có nghiệm khi và chỉ khi
$$\Delta = 1 + 4qk(k + 2) \ge 0 \Leftrightarrow q \ge -\frac{1}{4k(k + 2)},\ \forall k \in [1; 2] \Rightarrow q \ge -\frac{1}{32}.$$

Đỉnh parabol $g(y)$ có hoành độ $x_S = \dfrac{1}{2k} \in (0; 1] \subset [-1; 1]$, nên $g(y) = 0$ có ít nhất một nghiệm $y_0 \in [-1; 1]$ khi và chỉ khi $\max\{g(-1), g(1)\} \ge 0$ (tức $g(-1) \ge 0$ hoặc $g(1) \ge 0$, và vì $g(-1) = k + 1 - q(k + 2) > g(1)$ nên điều kiện là $g(-1) \ge 0$):
$$q \le \frac{k + 1}{k + 2},\ \forall k \in [1; 2] \Rightarrow q \le \frac{2}{3}.$$

Vậy $q \in \left[-\dfrac{1}{32}; \dfrac{2}{3}\right] \setminus \left\{\dfrac{1}{4}\right\}$, suy ra $p = 1 - q \in \left[\dfrac{1}{3}; \dfrac{33}{32}\right]$ và $p \ne \dfrac{3}{4}$.

— *Như Hoàng*

## Bài tập đề nghị — Bài toán 91

*Hãy tìm tất cả các bộ ba số hữu tỷ $(a, b, c)$ là những nghiệm của phương trình*
$$x^3 + ax^2 + bx + c = 0.$$

— *Khánh Hữu (Hà Nội)*
