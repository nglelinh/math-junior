---
layout: thtt_article
title: "Du lịch thế giới qua các bài toán hay (Bài 17 – Iran 1998 & Bài tập đề nghị 20)"
slug: 15-du-lich-the-gioi-qua-cac-bai-toan-hay
section: "Du lịch thế giới qua các bài toán hay"
author: "Như Hoàng (Hà Nội), Trần Hữu Nam (Hà Nội)"
issue: 489
month: "03"
year: 2018
magazine_pages: "45–46"
pages: [47, 48]
lang: vi
permalink: /thtt/489/15-du-lich-the-gioi-qua-cac-bai-toan-hay/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/489/photos/header-du-lich.webp' | relative_url }}" alt="Chuyên mục Du lịch thế giới qua các bài toán hay">
</figure>

### Bài 17 *(Iran 1998 — Giải bài tập đề nghị ở THTT số 487, T1/2018)*
Giả sử $a, b$ là các số tự nhiên sao cho $p = \dfrac{b}{4}\sqrt{\dfrac{2a - b}{2a + b}}$ là số nguyên tố. Giá trị lớn nhất có thể của $p$ là bao nhiêu?

**Lời giải.** Nếu $b$ lẻ thì $2a - b$ lẻ nên $p$ không nguyên. Vậy $b$ chẵn ($b \neq 0$), có hai trường hợp: $b = 4k$ ($k \in \mathbb{N}^*$) và $b = 2m$ ($m$ lẻ).

- **TH1: $b = 4k$.** Ta có $p = k\sqrt{\dfrac{a - 2k}{a + 2k}} \Rightarrow \left(\dfrac{p}{k}\right)^2 = \dfrac{a - 2k}{a + 2k} \Rightarrow a = \dfrac{2k(k^2 + p^2)}{k^2 - p^2}$.
  + Nếu $p \mid k$, đặt $k = mp$ ($m \in \mathbb{N}^*$) thì $a = \dfrac{2mp(m^2 + 1)}{m^2 - 1}$. Do $(m, m^2 - 1) = 1$ nên $\dfrac{4p}{m^2 - 1} \in \mathbb{N}$.
    - Khi $m$ chẵn: $(m^2 - 1) \mid p \Rightarrow p = m^2 - 1 = (m - 1)(m + 1) \Rightarrow m - 1 = 1 \Rightarrow (p, m) = (3, 2)$, được $(a, b, p) = (20, 24, 3)$.
    - Khi $m$ lẻ: $\dfrac{m^2 - 1}{4} \mid p \Rightarrow \dfrac{m^2 - 1}{2} = p$ (vô nghiệm) hoặc $\dfrac{m^2 - 1}{4} = p \Rightarrow (p, m) = (2, 3)$, được $(a, b, p) = (15, 24, 2)$.
  + Nếu $p \nmid k$: do $(k, k^2 - p^2) = 1$ và $(p^2, k^2 - p^2) = 1$ nên $\dfrac{4}{k^2 - p^2} \in \mathbb{N}$, nhưng $k^2 - p^2 \in \{1, 2, 4\}$ đều vô nghiệm nguyên dương.

- **TH2: $b = 2m$ với $m$ lẻ.** Ta có $p = \dfrac{m}{2}\sqrt{\dfrac{a - m}{a + m}} \Rightarrow \left(\dfrac{2p}{m}\right)^2 = \dfrac{a - m}{a + m} \Rightarrow a = \dfrac{m(m^2 + n^2)}{m^2 - n^2}$ với $n = 2p$. Do $(m, 2) = 1$, có hai khả năng:
  + $(m, n) = 1 \Rightarrow \dfrac{2}{m^2 - n^2} \in \mathbb{N}$, vô nghiệm.
  + $p \mid m$: đặt $m = pk$ ($k$ lẻ), ta có $a = \dfrac{pk(k^2 + 4)}{k^2 - 4}$. Do $(k(k^2 + 4), k^2 - 4) = 1$ nên $(k^2 - 4) \mid p \Rightarrow p = k^2 - 4 = (k - 2)(k + 2)$. Vì $p$ nguyên tố nên $k - 2 = 1 \Rightarrow k = 3 \Rightarrow p = 5$ (ứng với $a = 39, b = 30$).

**Kết luận:** Giá trị lớn nhất của $p$ là $5$.  
*(Như Hoàng, Hà Nội)*

### Bài tập đề nghị *(gửi lời giải về Tòa soạn trước ngày 30/4/2018)*
**Bài 20.** Tìm tất cả các bộ ba số nguyên tố $(p, q, r)$ sao cho $p \mid q^r + 1$, $q \mid r^p + 1$, $r \mid p^q + 1$.  
*Trần Hữu Nam (Hà Nội)*
