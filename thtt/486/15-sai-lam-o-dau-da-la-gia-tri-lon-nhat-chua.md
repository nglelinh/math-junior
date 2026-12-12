---
layout: thtt_article
title: "Sai lầm ở đâu? — Giải đáp: Nghiệm nào? & Đã là giá trị lớn nhất chưa?"
slug: 15-sai-lam-o-dau-da-la-gia-tri-lon-nhat-chua
section: "Sai lầm ở đâu?"
author: "Kihivi – Trần Thanh Hưng (GV THCS Võ Trứ, Tuy An, Phú Yên)"
issue: 486
month: "12"
year: 2017
magazine_pages: "47"
pages: [49]
lang: vi
permalink: /thtt/486/15-sai-lam-o-dau-da-la-gia-tri-lon-nhat-chua/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/486/photos/header-sai-lam-o-dau.webp' | relative_url }}" alt="Biểu trưng chuyên mục Sai lầm ở đâu?">
  <figcaption>Sai lầm ở đâu?</figcaption>
</figure>

## Giải đáp: Nghiệm nào? *(Đề đăng trên TH&TT số 482, tháng 8 năm 2017)*

### Phân tích sai lầm

Lời giải của An có ba lỗi:
1. Nhờ đẳng thức $a^3 + b^3 - c^3 + 3abc = \dfrac{1}{2}(a + b - c)\big[(a - b)^2 + (a + c)^2 + (b + c)^2\big]$, nên khi $a \ne b$ hoặc $a \ne -c$ hoặc $b \ne -c$ thì $a + b = c \Leftrightarrow a^3 + b^3 + 3abc = c^3$. Nếu $a = b = -c$ thì chưa thể khẳng định $a + b = c$ và $a^3 + b^3 + 3abc = c^3$ tương đương.
2. Trong lời giải của An, từ phương trình có dạng $a + b = c$ lập phương hai vế được $a^3 + b^3 + 3ab(a + b) = c^3$, sau đó thế $a + b = c$ vào để được $a^3 + b^3 + 3abc = c^3$. Phương trình $a^3 + b^3 + 3abc = c^3$ chỉ là phương trình *hệ quả* của $a + b = c$. Do đó, sau khi tìm ra $x$ bắt buộc phải thử lại vào phương trình $a + b = c$ mới kết luận.
3. Trong lời giải của An còn có một lỗi diễn đạt/in ấn: dòng $85x^3 - 939x^2 + 1623x - 769 = 0$ đã bị viết thành $85x^3 - 939x^2 + 1623x - 796 = 0$.

### Lời giải đúng

Từ phương trình
$$\sqrt[3]{2x + 6} + \sqrt[3]{9 - x} = \sqrt[3]{3x - 11}, \tag{1}$$
lập phương hai vế ta được:
$$2x + 6 + 9 - x + 3\sqrt[3]{2x + 6}\cdot\sqrt[3]{9 - x}\left(\sqrt[3]{2x + 6} + \sqrt[3]{9 - x}\right) = 3x - 11. \tag{2}$$
Thế (1) vào (2), thu được phương trình hệ quả:
$$x + 15 + 3\sqrt[3]{2x + 6}\cdot\sqrt[3]{9 - x}\cdot\sqrt[3]{3x - 11} = 3x - 11 \iff 3\sqrt[3]{(2x + 6)(9 - x)(3x - 11)} = 2x - 26$$
$$\iff 27(2x + 6)(9 - x)(3x - 11) = (2x - 26)^3 \iff 85x^3 - 939x^2 + 1623x - 769 = 0$$
$$\iff (x - 1)^2(85x - 769) = 0 \iff x = 1 \text{ hoặc } x = \frac{769}{85}.$$
Thử lại vào phương trình (1): $x = 1$ không thỏa mãn (1), còn $x = \dfrac{769}{85}$ thỏa mãn (1). Vậy (1) có nghiệm duy nhất $x = \dfrac{769}{85}$.

*Nhận xét (Kihivi):* Các bạn tham gia bài này đều phát hiện được sai lầm và giải đúng. Biểu dương các bạn đến từ Bắc Giang, Hưng Yên, Thừa Thiên Huế, Quảng Ngãi và Bến Tre.

## Bài toán kỳ mới: Đã là giá trị lớn nhất chưa?

**Bài toán.** Cho tam giác $ABC$ thay đổi, cân tại $A$, nội tiếp đường tròn $(O; R)$ cho trước. Tìm giá trị lớn nhất của đường cao $BD$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/486/figures/hinh-23-sai-lam-o-dau.svg' | relative_url }}" alt="Hình vẽ bài toán Đã là giá trị lớn nhất chưa?">
  <figcaption>Hình vẽ bài toán</figcaption>
</figure>

Một bạn học sinh đã giải như sau:

Vẽ đường kính $AE$, ta có $\triangle BDC \sim \triangle ACE$ (g.g) $\Rightarrow \dfrac{BD}{AC} = \dfrac{BC}{AE}$. Suy ra
$$DB = \frac{AC \cdot BC}{AE} \le \frac{(AC + BC)^2}{4AE}. \tag{1}$$
Đẳng thức xảy ra khi $AC = BC$ hay $\triangle ABC$ đều. Khi đó $\dfrac{EC}{EA} = \sin\widehat{EAC} = \sin 30^\circ = \dfrac{1}{2} \Rightarrow EC = \dfrac{AE}{2} = R$. Trong $\triangle AEC$ có $AC^2 = (2R)^2 - R^2 = 3R^2 \Rightarrow AC = AB = BC = \sqrt{3}R$ (2). Thay (2) vào (1) ta được:
$$DB \le \frac{(2\sqrt{3}R)^2}{8R} = \frac{3R}{2}.$$
Vậy giá trị lớn nhất của $BD$ là $\dfrac{3R}{2}$ khi tam giác $ABC$ đều.

*Theo bạn, kết quả trên đã là giá trị lớn nhất của đường cao $BD$ chưa?*

*(Trần Thanh Hưng — GV THCS Võ Trứ, Tuy An, Phú Yên)*
