---
layout: thtt_article
title: "Sai lầm ở đâu?: Một cách chứng minh bất đẳng thức!"
slug: 15-sai-lam-o-dau-mot-cach-chung-minh-bat-dang-thuc
section: "Sai lầm ở đâu?"
author: "KIHIVI & Thái Nhật Phượng"
issue: 505
month: "07"
year: 2019
magazine_pages: "47"
pages: [49]
lang: vi
permalink: /thtt/505/15-sai-lam-o-dau-mot-cach-chung-minh-bat-dang-thuc/
---

<figure class="thtt-fig">
<img src="{{ '/public/thtt/505/photos/header-sai-lam-o-dau.webp' | relative_url }}" alt="Mục Sai lầm ở đâu?">
</figure>

## Giải đáp: Khi nào diện tích lớn nhất?
*(Đề đăng trên TH&TT số 501, tháng 3 năm 2019 — KIHIVI)*

**Phân tích.** Trong lời giải đã chứng minh được $S \le \dfrac{5}{2}$ và lập luận cho thấy đẳng thức $S = \dfrac{5}{2}$ không xảy ra, nhưng từ đó không thể kết luận được $S$ không có giá trị lớn nhất.

**Lời giải đúng.** Gọi $H$ là trung điểm của $PQ$ thì $IH = d(I, \Delta) \le IA = \sqrt{2}$. Đặt $t = IH^2$, $0 < t \le 2$, thì $HP = \sqrt{IP^2 - IH^2} = \sqrt{5 - t} \Rightarrow PQ = 2\sqrt{5 - t}$. Do đó diện tích tam giác $IPQ$ là $S = \dfrac{1}{2}PQ \cdot IH = \sqrt{5t - t^2}$.

Xét hàm số $f(t) = \sqrt{5t - t^2}$, $t \in (0; 2]$, có $f'(t) = \dfrac{5 - 2t}{2\sqrt{5t - t^2}} > 0$ trên $(0; 2]$ (nghiệm $t = \frac{5}{2} \notin (0; 2]$). Suy ra $f(t)$ đồng biến trên $(0; 2]$, nên $\max f(t) = f(2) = \sqrt{6} \Leftrightarrow t = 2 \Leftrightarrow H \equiv A$. Vậy để diện tích $\triangle IPQ$ lớn nhất thì $\Delta$ đi qua $A$ và nhận $\overrightarrow{IA} = (1; -1)$ là vectơ pháp tuyến, có phương trình $x - y = 0$.

## Một cách chứng minh bất đẳng thức!
*(Thái Nhật Phượng — GV THCS Nguyễn Văn Trỗi, Cam Nghĩa, Cam Ranh, Khánh Hòa)*

**Bài toán.** Cho $x, y, z$ là các số thực dương, chứng minh rằng

$$\frac{x^3}{y} + \frac{y^3}{z} + \frac{z^3}{x} \ge x\sqrt{zx} + y\sqrt{xy} + z\sqrt{yz}.$$

**Lời giải (tìm sai lầm).** Áp dụng bất đẳng thức $a^2 + b^2 + c^2 \ge ab + bc + ca$, ta có:

$$\frac{x^3}{y} + \frac{y^3}{z} + \frac{z^3}{x} = \left(x\sqrt{\frac{x}{y}}\right)^2 + \left(y\sqrt{\frac{y}{z}}\right)^2 + \left(z\sqrt{\frac{z}{x}}\right)^2 \ge xy\sqrt{\frac{x}{z}} + yz\sqrt{\frac{y}{x}} + zx\sqrt{\frac{z}{y}}. \quad (1)$$

Lại có $\dfrac{xy}{z} + \dfrac{yz}{x} + \dfrac{zx}{y} \ge x + y + z \Rightarrow \dfrac{xy}{z}\sqrt{zx} + \dfrac{yz}{x}\sqrt{xy} + \dfrac{zx}{y}\sqrt{yz} \ge x\sqrt{zx} + y\sqrt{xy} + z\sqrt{yz}$

$$\Rightarrow xy\sqrt{\frac{x}{z}} + yz\sqrt{\frac{y}{x}} + zx\sqrt{\frac{z}{y}} \ge x\sqrt{zx} + y\sqrt{xy} + z\sqrt{yz}. \quad (2)$$

Từ (1) và (2) suy ra $\dfrac{x^3}{y} + \dfrac{y^3}{z} + \dfrac{z^3}{x} \ge x\sqrt{zx} + y\sqrt{xy} + z\sqrt{yz}$.

*Bạn có nhận xét gì về lời giải trên? Còn lời giải của bạn?*
