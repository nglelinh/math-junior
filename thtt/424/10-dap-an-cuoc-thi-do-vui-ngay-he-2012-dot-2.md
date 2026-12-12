---
layout: thtt_article
title: "Đáp án Cuộc thi Đố vui ngày hè 2012 – Đợt 2"
slug: "10-dap-an-cuoc-thi-do-vui-ngay-he-2012-dot-2"
section: "Đáp án Cuộc thi Đố vui ngày hè 2012"
author: "Tuấn Minh, Gia Linh, Đan Quỳnh"
issue: 424
month: "10"
year: 2012
magazine_pages: "29"
pages: "29"
lang: vi
permalink: /thtt/424/10-dap-an-cuoc-thi-do-vui-ngay-he-2012-dot-2/
---

## Bài 4. Hình nào phù hợp

Vì ở mỗi dòng và mỗi cột, tất cả các hình tròn (to, nhỏ), các hình vuông (to, nhỏ) đều được tô đen một lần. Ở cột thứ nhất, ta có hình tròn nhỏ, hình tròn to và hình vuông nhỏ đã được bôi đen một lần nên hình phù hợp để đặt vào vị trí số **1** là hình **A** (có hình vuông to được bôi đen). Ở dòng thứ nhất tương tự như vậy, ta được hình **B** là phù hợp để đặt vào vị trí số **2**.

*TUẤN MINH*

---

## Bài 5. Đường đi tuần

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/424/figures/fig-10-bai-5.svg' | relative_url }}" alt="Sơ đồ đường đi tuần — Bài 5">
  <figcaption>Sơ đồ đường đi tuần trong nhà máy</figcaption>
</figure>

Tổng độ dài của các con đường đi trong nhà máy là

$$75 \times 6 + 60 \times 9 + 45 \times 3 = 1125 \text{ mét.}$$

Từ phòng trực $A$, bác bảo vệ phải đi tuần đêm đến hết mọi con đường rồi sau cùng trở về đúng phòng trực thì bác không thể đi qua tất cả các con đường chỉ một lần được, vì có $6$ địa điểm có số lẻ đường đi đến ($A, C, E, G, H, I$) phải có con đường đi lại lần nữa. Do vậy, ta chỉ ra một lộ trình đi sao cho có $3$ con đường phải đi hai lần đều có độ dài là $45$ mét để quãng đường đi của bác bảo vệ là ngắn nhất:

$$1125 + 3 \times 45 = 1260 \text{ mét.}$$

Có nhiều lộ trình đi, chẳng hạn:
- $A \to B \to C \to D \to E \to F \to A \to G \to B \to I \to C \to I \to D \to H \to E \to H \to F \to G \to H \to I \to G \to A$.
- Hoặc $A \to F \to H \to E \to F \to G \to H \to E \to D \to H \to I \to D \to C \to I \to G \to B \to I \to C \to B \to A \to G \to A$.
- Hoặc $A \to B \to I \to D \to H \to F \to G \to B \to C \to I \to G \to H \to I \to C \to D \to E \to H \to E \to F \to A \to G \to A\dots$

*GIA LINH*

---

## Bài 6. Phân chia mảnh vườn

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/424/figures/fig-10-bai-6.svg' | relative_url }}" alt="Hình vẽ Bài 6 — Phân chia mảnh vườn">
  <figcaption>Hình vẽ Bài 6</figcaption>
</figure>

Theo giả thiết (xem hình vẽ) có $S_{DEF} = 25$, $S_{AFE} = 15$, $S_{CED} = 12$, $S_{BDF} = 8$ với cùng đơn vị diện tích. Từ đó $S_{ABC} = 60$.

Đặt $\dfrac{AF}{AB} = x,\; \dfrac{BD}{BC} = y,\; \dfrac{CE}{CA} = z$ thì

$$\frac{8}{60} = \frac{S_{BDF}}{S_{BCA}} = \frac{BF \cdot BD}{BA \cdot BC} = \frac{AB - AF}{BA} \cdot \frac{BD}{BC} = (1 - x)y$$

hay là

$$(1 - x)y = \frac{2}{15}. \tag{1}$$

Tương tự từ $\dfrac{S_{CED}}{S_{CAB}} = \dfrac{12}{60}$ suy ra

$$(1 - y)z = \frac{1}{5}. \tag{2}$$

Từ $\dfrac{S_{AFE}}{S_{ABC}} = \dfrac{15}{60}$ suy ra

$$(1 - z)x = \frac{1}{4}. \tag{3}$$

Từ (2) và (3), rút $y$ và $x$ theo $z$ rồi thay vào (1) được phương trình bậc hai của $z$. Giải phương trình này được hai nghiệm $z_1 = \dfrac{1}{4}$ và $z_2 = \dfrac{9}{13}$.

Từ đó tính được $x_1 = \dfrac{1}{3},\; y_1 = \dfrac{1}{5}$ và $x_2 = \dfrac{13}{16},\; y_2 = \dfrac{32}{45}$. Bài toán có hai nghiệm.

*ĐAN QUỲNH*
