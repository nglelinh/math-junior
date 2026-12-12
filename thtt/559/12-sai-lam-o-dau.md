---
layout: thtt_article
title: "Sai lầm ở đâu?"
slug: "12-sai-lam-o-dau"
section: "Sai lầm ở đâu?"
author: "KIHIVI – Nguyễn Văn Xá"
issue: 559
month: 1
year: 2024
magazine_pages: "47, 44"
pages: "47, 44"
lang: vi
permalink: /thtt/559/12-sai-lam-o-dau/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/559/photos/sec-sai-lam.webp' | relative_url }}" alt="Chuyên mục Sai lầm ở đâu?">
</figure>

## Giải đáp: Sao lại thế nhỉ? *(Đề đăng trên TH&TT số 554, tháng 8 năm 2023)*

**Phân tích sai lầm.** Lời giải trên của bạn *Dương* sai do khi $|z - w| = 4 + 2\sqrt{5}$ thì $M, N, I, J$ thẳng hàng, khi đó số phức $w$ không thỏa mãn $w = iz$.

**Lời giải đúng.** Gọi $M$ là điểm biểu diễn số phức $z$. Từ $|z - 1 + 3i| = 2$ suy ra điểm $M$ nằm trên đường tròn tâm $I(1; -3)$ bán kính $R = 2$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/559/figures/fig-12-1.svg' | relative_url }}" alt="Đường tròn tâm I(1; -3) bán kính R = 2 trên mặt phẳng phức">
</figure>

Ta có $OI = \sqrt{10} > 2 \Rightarrow OI > R \Rightarrow$ điểm $O$ nằm ngoài đường tròn tâm $I(1; -3)$ bán kính $R = 2$. Ta có:
$$w = iz \Rightarrow |z - w| = |z - iz| = |(1 - i)z| = |z|\sqrt{2} = OM \cdot \sqrt{2} \le (OI + R)\sqrt{2} \Rightarrow |z - w| \le (\sqrt{10} + 2)\sqrt{2} \Leftrightarrow |z - w| \le 2\sqrt{5} + 2\sqrt{2}.$$
Vậy giá trị lớn nhất của $|z - w|$ bằng $2\sqrt{5} + 2\sqrt{2}$.

*Nhận xét (KIHIVI):* Hoan nghênh bạn Nguyễn Hùng Cường (xã Nhơn Mỹ, TX. An Nhơn, Bình Định) đã phát hiện được sai lầm và đưa ra lời giải đúng.

## Đề kỳ này: Số thuần ảo!

**Đề bài.** *Có bao nhiêu số phức $z$ thỏa mãn $|z - 3i| = 5$ và $\dfrac{z}{z - 4}$ là số thuần ảo?*
- **A.** $0$.
- **B.** Vô số.
- **C.** $1$.
- **D.** $2$.

**Lời giải của bạn Khánh Linh.** Gọi $z = x + iy$ với $x, y \in \mathbb{R}$ và $i$ là đơn vị ảo. Khi đó $|z - 3i| = 5$ trở thành $x^2 + (y - 3)^2 = 25$ $(1)$. Ta lại có:
$$\frac{z}{z - 4} = \frac{x + iy}{x + iy - 4} = \frac{(x + iy)(x - 4 - iy)}{(x - 4 + iy)(x - 4 - iy)} = \frac{(x^2 - 4x + y^2) - 4yi}{(x - 4)^2 + y^2}.$$
Số $\dfrac{z}{z - 4}$ là số thuần ảo khi và chỉ khi $x^2 - 4x + y^2 = 0$ $(2)$. Xét hệ phương trình:
$$\begin{cases} x^2 + (y - 3)^2 = 25 \\ x^2 - 4x + y^2 = 0 \end{cases} \Leftrightarrow \begin{cases} 2x - 3y = 8 \\ x^2 - 4x + y^2 = 0 \end{cases} \Leftrightarrow \begin{cases} y = \dfrac{2x - 8}{3} \\ x^2 - 4x + \left(\dfrac{2x - 8}{3}\right)^2 = 0 \end{cases} \Leftrightarrow \begin{cases} y = \dfrac{2x - 8}{3} \\ 13x^2 - 68x + 64 = 0 \end{cases} \quad (3).$$
Phương trình $(3)$ có hai nghiệm phân biệt nên có hai số phức $z$ thỏa mãn các yêu cầu của bài toán. Chọn đáp án **D**.

**Lời giải của bạn Đăng Vinh.** Gọi $z = x + iy$ với $x, y \in \mathbb{R}$ và $i$ là đơn vị ảo. Khi đó $|z - 3i| = 5$ trở thành $x^2 + (y - 3)^2 = 25$ $(1)$. Ta lại có:
$$\frac{z}{z - 4} = \frac{x + iy}{x + iy - 4} = \frac{(x^2 - 4x + y^2) - 4yi}{(x - 4)^2 + y^2}.$$
Số $\dfrac{z}{z - 4}$ là số thuần ảo khi và chỉ khi $x^2 - 4x + y^2 = 0$ $(2)$. Nhận thấy $(1)$ là phương trình đường tròn tâm $I_1(0; 3)$, bán kính $R_1 = 5$, phương trình $(2)$ là phương trình đường tròn tâm $I_2(2; 0)$, bán kính $R_2 = 2$. Vì $I_1I_2 = \sqrt{13}$ nên $|R_1 - R_2| < I_1I_2 < R_1 + R_2$, chứng tỏ hai đường tròn đó cắt nhau tại hai điểm phân biệt. Vậy có hai số phức $z$ thỏa mãn các yêu cầu của bài toán. Chọn đáp án **D**.

*Các bạn có đồng ý với kết quả hai bạn Khánh Linh, Đăng Vinh tìm được không?*

*Nguyễn Văn Xá (GV THPT Yên Phong số 2, Bắc Ninh)*
