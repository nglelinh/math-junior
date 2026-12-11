---
layout: thtt_article
title: "Du lịch thế giới qua các bài toán hay — Giải bài toán 90 & Đề bài toán 92"
slug: "12-du-lich-the-gioi-qua-cac-bai-toan-hay-90"
section: "Du lịch thế giới qua các bài toán hay"
author: "Như Hoàng & Khánh Hữu"
issue: 562
month: 4
year: 2024
magazine_pages: "46"
lang: vi
permalink: /thtt/562/12-du-lich-the-gioi-qua-cac-bai-toan-hay-90/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/562/photos/sec-dulich.webp' | relative_url }}" alt="Chuyên mục Du lịch thế giới qua các bài toán hay">
</figure>

### Bài toán 90 (*101 Problems in Algebra* — T. Andreescu)

*Tìm bộ ba các số hữu tỉ $(a, b, c)$ sao cho $\sqrt[3]{\sqrt[3]{2} - 1} = \sqrt[3]{a} + \sqrt[3]{b} + \sqrt[3]{c}$.*

**Lời giải.** Đặt $x = \sqrt[3]{\sqrt[3]{2} - 1}$ và $y = \sqrt[3]{2}$. Khi đó $y^3 = 2$ và $x = \sqrt[3]{y - 1}$.

Chú ý rằng $1 = y^3 - 1 = (y - 1)(y^2 + y + 1)$ và
$$y^2 + y + 1 = \frac{3y^2 + 3y + 3}{3} = \frac{y^3 + 3y^2 + 3y + 1}{3} = \frac{(y + 1)^3}{3}.$$
Điều này kéo theo:
$$x^3 = y - 1 = \frac{1}{y^2 + y + 1} = \frac{3}{(y + 1)^3} \quad \text{hay} \quad x = \frac{\sqrt[3]{3}}{y + 1} \quad (1).$$
Mặt khác, ta có $3 = y^3 + 1 = (y + 1)(y^2 - y + 1)$ hay
$$\frac{1}{y + 1} = \frac{y^2 - y + 1}{3} \quad (2).$$
Từ $(1)$ và $(2)$ ta có:
$$x = \frac{\sqrt[3]{3}}{y + 1} = \sqrt[3]{3} \cdot \frac{y^2 - y + 1}{3} = \frac{1}{\sqrt[3]{9}}(\sqrt[3]{4} - \sqrt[3]{2} + 1) = \sqrt[3]{\frac{4}{9}} - \sqrt[3]{\frac{2}{9}} + \sqrt[3]{\frac{1}{9}}.$$
Để $x = \sqrt[3]{\sqrt[3]{2} - 1} = \sqrt[3]{a} + \sqrt[3]{b} + \sqrt[3]{c}$ ta cần có:
$$\sqrt[3]{a} + \sqrt[3]{b} + \sqrt[3]{c} = \sqrt[3]{\frac{4}{9}} - \sqrt[3]{\frac{2}{9}} + \sqrt[3]{\frac{1}{9}}.$$
Suy ra $a = \dfrac{4}{9},\; b = -\dfrac{2}{9},\; c = \dfrac{1}{9}$ là bộ ba số hữu tỉ cần tìm.

*Nhận xét (Như Hoàng):* Rất tiếc là Tòa soạn đã không nhận được lời giải nào cho bài toán này.

---

### Bài tập đề nghị

*Bạn đọc hãy gửi lời giải về Tòa soạn TH&TT trước ngày 31/5/2024.*

**Bài toán 92.** *Cho $f: \mathbb{N} \to \mathbb{N}$ là hàm số thỏa mãn $f(n + 1) > f(n)$ và $f(f(n)) = 3n$ với mọi $n \in \mathbb{N}$. Tính $f(2001)$.*

*Khánh Hữu (Hà Nội)*
