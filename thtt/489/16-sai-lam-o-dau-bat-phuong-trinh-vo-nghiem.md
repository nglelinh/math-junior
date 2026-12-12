---
layout: thtt_article
title: "Giải đáp «A có giá trị nhỏ nhất không!» & Bất phương trình vô nghiệm!"
slug: 16-sai-lam-o-dau-bat-phuong-trinh-vo-nghiem
section: "Sai lầm ở đâu?"
author: "Kihivi, Cao Ngọc Toản (GV THPT Tam Giang, Phong Điền, Thừa Thiên Huế)"
issue: 489
month: "03"
year: 2018
magazine_pages: "47"
pages: [49]
lang: vi
permalink: /thtt/489/16-sai-lam-o-dau-bat-phuong-trinh-vo-nghiem/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/489/photos/header-sai-lam.webp' | relative_url }}" alt="Chuyên mục Sai lầm ở đâu?">
</figure>

## Giải đáp: *A có giá trị nhỏ nhất không!* *(Số 485, tháng 11/2017)*

**Phân tích.** Sai lầm của bạn *Diệu Linh* ở chỗ khi đặt $t = x^2 - 4x + 3$ đã không đặt điều kiện cho $t$ (mặc nhiên coi miền giá trị của $t$ là $\mathbb{R}$), dẫn đến kết luận $A$ không có GTNN là sai. Cần nhớ: nếu $f(x) \ge m, \forall x \in D$ và $f(x) = m$ vô nghiệm trên $D$ thì **không** kết luận được $f(x)$ không đạt GTNN trên $D$.

**Lời giải đúng.** Ta có $A = (x - 1)(x - 3)(x^2 - 4x + 7) = (x^2 - 4x + 3)(x^2 - 4x + 7)$. Đặt $t = x^2 - 4x + 3 = (x - 2)^2 - 1 \ge -1, \forall x$. Khi đó $A = t(t + 4) = t^2 + 4t$ với $t \ge -1$.

Xét $f(t) = t^2 + 4t$ đồng biến trên $[-1; +\infty)$, suy ra $A \ge f(-1) = -3, \forall t \ge -1$. Đẳng thức xảy ra khi $t = -1 \Leftrightarrow x = 2$. Vậy GTNN của $A$ là $-3$ khi $x = 2$.  
*(Kihivi — Hoan nghênh các bạn ở Thái Bình, Bắc Ninh, Hà Nội, Nghệ An, Hưng Yên, Thừa Thiên Huế, Phú Yên, Vĩnh Long, Cần Thơ, Bến Tre đã tìm đúng sai lầm.)*

## Đề kỳ này: Bất phương trình vô nghiệm!

**Bài toán.** Giải bất phương trình:

$$x^2 + 2\sqrt{x^2 \cdot \log_2 y} + \log_2 y + 1 \le 0.$$

**Lời giải.** ĐK: $x^2 \cdot \log_2 y \ge 0 \Leftrightarrow \log_2 y \ge 0 \Leftrightarrow y \ge 1$. BPT tương đương với:

$$\left(\sqrt{x^2}\right)^2 + 2\sqrt{x^2}\cdot\sqrt{\log_2 y} + \left(\sqrt{\log_2 y}\right)^2 + 1 \le 0 \Leftrightarrow \left(\sqrt{x^2} + \sqrt{\log_2 y}\right)^2 + 1 \le 0.$$

Vì $y \ge 1$ nên $\left(\sqrt{x^2} + \sqrt{\log_2 y}\right)^2 + 1 > 0$. Do đó BPT đã cho vô nghiệm.

*Theo bạn lời giải trên đúng hay sai? Cách giải của bạn thế nào?*  
*Cao Ngọc Toản (GV THPT Tam Giang, Phong Điền, Thừa Thiên Huế)*
