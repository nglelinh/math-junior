---
layout: thtt_article
title: "Nhiều cách giải cho một bài toán — Bài toán 3 & Đề bài toán 6"
slug: 14-nhieu-cach-giai-cho-mot-bai-toan
section: "Nhiều cách giải cho một bài toán"
author: "Nguyễn Việt Hải (Hà Nội); Đậu Công Nho"
issue: 483
month: "09"
year: 2017
magazine_pages: "43–44"
pages: [45, 46]
lang: vi
permalink: /thtt/483/14-nhieu-cach-giai-cho-mot-bai-toan/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/483/photos/header-nhieu-cach-giai.webp' | relative_url }}" alt="Chuyên mục Nhiều cách giải cho một bài toán">
</figure>

## Bài toán 3
*Tìm giá trị lớn nhất và giá trị nhỏ nhất của $F = x + 2y$, với $x, y \in \mathbb{R}$ thỏa mãn $x^2 + y^2 = x + y$ $(1)$.*

### Cách 1 (Tam thức bậc hai)
Thay $x = F - 2y$ vào $(1)$ được $5y^2 - (4F - 1)y + F^2 - F = 0$ $(2)$. Điều kiện có nghiệm $\Delta \ge 0$:
$$(4F - 1)^2 - 20(F^2 - F) \ge 0 \Leftrightarrow 4F^2 - 12F - 1 \le 0 \Leftrightarrow \left(F - \frac{3}{2}\right)^2 \le \frac{10}{4} \Leftrightarrow \frac{3 - \sqrt{10}}{2} \le F \le \frac{3 + \sqrt{10}}{2}.$$
- $\max F = \dfrac{3+\sqrt{10}}{2}$ đạt tại $x = \dfrac{5+\sqrt{10}}{10},\ y = \dfrac{5+2\sqrt{10}}{10}$.
- $\min F = \dfrac{3-\sqrt{10}}{2}$ đạt tại $x = \dfrac{5-\sqrt{10}}{10},\ y = \dfrac{5-2\sqrt{10}}{10}$.

### Cách 2 (Vị trí tương đối đường thẳng và đường tròn)
Viết $(1)$ thành $\left(x-\frac{1}{2}\right)^2 + \left(y-\frac{1}{2}\right)^2 = \frac{1}{2}$ — đường tròn tâm $T\left(\frac{1}{2}; \frac{1}{2}\right)$, bán kính $R = \frac{1}{\sqrt{2}}$. Đường thẳng $\Delta: x + 2y - F = 0$ cắt đường tròn $(T)$ khi và chỉ khi:
$$d(T, \Delta) \le R \Leftrightarrow \frac{\left|\frac{3}{2} - F\right|}{\sqrt{5}} \le \frac{1}{\sqrt{2}} \Leftrightarrow \frac{3-\sqrt{10}}{2} \le F \le \frac{3+\sqrt{10}}{2}.$$

### Cách 3 (Bất đẳng thức Bunyakovsky)
Viết $F = \left(x-\frac{1}{2}\right) + 2\left(y-\frac{1}{2}\right) + \frac{3}{2}$. Áp dụng Bunyakovsky:
$$\left(F - \frac{3}{2}\right)^2 \le (1^2 + 2^2)\left[\left(x-\frac{1}{2}\right)^2 + \left(y-\frac{1}{2}\right)^2\right] = \frac{5}{2} \Leftrightarrow \frac{3-\sqrt{10}}{2} \le F \le \frac{3+\sqrt{10}}{2}.$$

### Cách 4 (Lượng giác hóa)
Đặt $x = \dfrac{1}{2} + \dfrac{\sqrt{2}}{2}\cos\alpha$, $y = \dfrac{1}{2} + \dfrac{\sqrt{2}}{2}\sin\alpha$ ($\alpha \in [0; 2\pi)$). Khi đó $F = \dfrac{3}{2} + \dfrac{\sqrt{2}}{2}(\cos\alpha + 2\sin\alpha)$. Do $|\cos\alpha + 2\sin\alpha| \le \sqrt{1^2+2^2} = \sqrt{5}$, suy ra $\dfrac{3-\sqrt{10}}{2} \le F \le \dfrac{3+\sqrt{10}}{2}$.

### Cách 5 (Tham số hóa $y = xt$)
Nếu $x = 0$ thì $y = 0 \Rightarrow F = 0$. Nếu $x \neq 0$, đặt $y = xt$ suy ra $x = \dfrac{1+t}{1+t^2}$, $y = \dfrac{t+t^2}{1+t^2}$, nên:
$$F = \frac{2t^2 + 3t + 1}{1 + t^2} \Leftrightarrow (F-2)t^2 - 3t + F - 1 = 0.$$
Điều kiện $\Delta = 9 - 4(F-2)(F-1) \ge 0 \Leftrightarrow 4F^2 - 12F - 1 \le 0$ dẫn đến kết quả như trên.

*(Tác giả ra đề Trần Văn Hạnh nêu 4 cách đầu; bạn Nguyễn Anh Vũ nêu cách 5 và tổng quát hóa; bạn Nguyễn Văn Xá nêu cách giao hai đường tròn.)*

## Bài toán 6 *(Gửi lời giải trước 31/10/2017)*
Cho nửa đường tròn tâm $O$ đường kính $AB$ và dây cung $CD$ không là đường kính. Gọi $H = AC \cap BD$. Đường thẳng qua $H$ vuông góc với $HO$ cắt $AD, BC$ lần lượt tại $E, F$. Chứng minh rằng $HE = HF$.
*(Đậu Công Nho, GV THCS Cao Xuân Huy, Diễn Châu, Nghệ An)*
