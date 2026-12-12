---
layout: thtt_article
title: "Du lịch thế giới qua các bài toán hay — Bài toán 79 & Đề bài toán 81"
slug: "12-du-lich-the-gioi-qua-cac-bai-toan-hay-79"
section: "Du lịch thế giới qua các bài toán hay"
author: "Như Hoàng, Khánh Hữu (Hà Nội)"
issue: 550
month: 4
year: 2023
magazine_pages: "46"
pages: "46"
lang: vi
permalink: /thtt/550/12-du-lich-the-gioi-qua-cac-bai-toan-hay-79/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/550/photos/sec-du-lich-the-gioi.webp' | relative_url }}" alt="Chuyên mục Du lịch thế giới qua các bài toán hay">
</figure>

### Bài toán 79 (WMSETS, 2000–2001)
*Chứng minh rằng với mọi số thực $w, x, y, z$ ta có:*
$$\sqrt[3]{w^3 + x^3 + y^3 + z^3} \le \sqrt{w^2 + x^2 + y^2 + z^2}.$$

**Lời giải.** Đặt $t = \sqrt{w^2 + x^2 + y^2 + z^2}$.

Nếu $t = 0$ thì $w^2 + x^2 + y^2 + z^2 = 0$, suy ra $w = x = y = z = 0$ và bất đẳng thức hiển nhiên đúng.

Xét $t > 0$. Ta có:
$$\left(\frac{w}{t}\right)^2 + \left(\frac{x}{t}\right)^2 + \left(\frac{y}{t}\right)^2 + \left(\frac{z}{t}\right)^2 = 1.$$
Suy ra:
$$\left(\frac{w}{t}\right)^2 \le 1, \quad \left(\frac{x}{t}\right)^2 \le 1, \quad \left(\frac{y}{t}\right)^2 \le 1, \quad \left(\frac{z}{t}\right)^2 \le 1 \quad (1).$$

*Nhận xét:* Nếu $a$ là số thực thỏa mãn $a^2 \le 1$ thì ta luôn có $a^3 \le a^2$ $(2)$. Thật vậy, $(2) \Leftrightarrow a^2(a - 1) \le 0$. Do $a^2 \ge 0$ và $a - 1 \le 0$ nên $(2)$ đúng.

Do $(1)$ nên $\dfrac{w}{t} \le 1$, $\dfrac{x}{t} \le 1$, $\dfrac{y}{t} \le 1$, $\dfrac{z}{t} \le 1$. Áp dụng $(2)$ ta có:
$$\left(\frac{w}{t}\right)^3 + \left(\frac{x}{t}\right)^3 + \left(\frac{y}{t}\right)^3 + \left(\frac{z}{t}\right)^3 \le \left(\frac{w}{t}\right)^2 + \left(\frac{x}{t}\right)^2 + \left(\frac{y}{t}\right)^2 + \left(\frac{z}{t}\right)^2 = 1.$$
Vì $t > 0$ nên $w^3 + x^3 + y^3 + z^3 \le t^3$, suy ra:
$$\sqrt[3]{w^3 + x^3 + y^3 + z^3} \le t = \sqrt{w^2 + x^2 + y^2 + z^2}.$$
Ta có điều phải chứng minh.

*Nhận xét.* Bạn *Đào Văn Nam* (Hà Nội) có lời giải tương tự. Bạn *Nguyễn Hùng Cường* (Bình Định) và bạn *Nguyễn Văn Cảnh* (Long An) có nhận xét: do $\sqrt[3]{w^3 + x^3 + y^3 + z^3} \le \sqrt[3]{|w|^3 + |x|^3 + |y|^3 + |z|^3}$ nên chỉ cần chứng minh cho trường hợp không âm, khi đó lũy thừa $6$ hai vế ta cần chứng minh $(w^3 + x^3 + y^3 + z^3)^2 \le (w^2 + x^2 + y^2 + z^2)^3$, khai triển và dùng $a^2 + b^2 \ge 2ab$ cũng dẫn đến đpcm. Xin hoan nghênh các bạn.
*— Như Hoàng*

---

### Bài tập đề nghị — Bài toán 81
*Bạn đọc hãy gửi lời giải về Tòa soạn TH&TT trước ngày 31.5.2023.*

**Bài toán 81.** Gọi $I$ là điểm đẳng giác trong tam giác $ABC$ (tức là $I$ nằm trong tam giác $ABC$ thỏa mãn $\widehat{AIB} = \widehat{BIC} = \widehat{CIA} = 120^\circ$). Chứng minh rằng các đường thẳng Euler của các tam giác $ABI$, $BCI$, $CIA$ đồng quy.
*— Khánh Hữu (Hà Nội)*
