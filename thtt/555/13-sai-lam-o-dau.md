---
layout: thtt_article
title: "Sai lầm ở đâu?"
slug: "13-sai-lam-o-dau"
section: "Sai lầm ở đâu?"
author: "KIHIVI – Thân Văn Dự"
issue: 555
month: 9
year: 2023
magazine_pages: "47"
pages: "47"
lang: vi
permalink: /thtt/555/13-sai-lam-o-dau/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/555/photos/sec-sai-lam.webp' | relative_url }}" alt="Chuyên mục Sai lầm ở đâu?">
</figure>

## GIẢI ĐÁP: LỜI GIẢI CÓ ĐÚNG KHÔNG? *(Đề đăng trên TH&TT số 551, tháng 5 năm 2023)*

*KIHIVI*

**Phân tích sai lầm.** Nếu hàm số $f(x) = x^3 - 3x^2 + mx - 1$ có hai điểm cực trị $x_1, x_2$ thì $x_1, x_2$ là hai nghiệm của phương trình $f'(x) = 0$; nhưng ngược lại, nếu $x_1, x_2$ là hai nghiệm của $f'(x) = 0$ thì chưa chắc $f(x)$ có hai điểm cực trị (có thể hai nghiệm trùng nhau). Với $m = 3$, ta có $f(x) = x^3 - 3x^2 + 3x - 1$ và $f'(x) = 3(x - 1)^2 \ge 0,\ \forall x \in \mathbb{R}$, nên $f(x)$ không có cực trị. Chỉ có $m = -1$ thỏa mãn yêu cầu bài toán. Do đó đáp án bạn Hân đưa ra không chính xác.

**Lời giải đúng.** Ta có $f'(x) = 3x^2 - 6x + m$. Hàm số có hai điểm cực trị $x_1, x_2$ khi và chỉ khi $f'(x) = 0$ có hai nghiệm phân biệt, tức $\Delta' = 9 - 3m > 0 \Leftrightarrow m < 3$. Theo định lí Viète, $x_1 + x_2 = 2,\ x_1 x_2 = \dfrac{m}{3}$, nên:
$$x_1 + x_2 - 2x_1 x_2 + 3x_1^2 x_2^2 = 3 \Leftrightarrow 2 - \frac{2m}{3} + \frac{m^2}{3} = 3 \Leftrightarrow m^2 - 2m - 3 = 0 \Leftrightarrow m = -1 \text{ hoặc } m = 3.$$
Đối chiếu điều kiện $m < 3$, chỉ có $m = -1$ thỏa mãn. Vậy $(-1)^2 = 1$, chọn đáp án **C**.

*Nhận xét:* Bạn Trần Vĩnh Phú (Quận 6, TP. Hồ Chí Minh) đã phát hiện được sai lầm và đưa ra lời giải đúng.

## PHƯƠNG PHÁP HÌNH HỌC!

*Thân Văn Dự (GV THPT Lạng Giang số 1, Bắc Giang)*

Trong giờ ôn tập phần số phức, thầy giáo đưa ra bài toán sau và bạn Dương xung phong lên bảng trình bày:

**Đề bài.** *Cho số phức $z$ thỏa mãn $\lvert z - 1 + 3i \rvert = 2$, số phức $w = iz$. Tìm giá trị lớn nhất của $\lvert z - w \rvert$.*

**Lời giải của bạn Dương:**
Gọi $M, N$ lần lượt là điểm biểu diễn số phức $z, w$. Từ $\lvert z - 1 + 3i \rvert = 2$ suy ra điểm $M$ nằm trên đường tròn tâm $I(1; -3)$ bán kính $R_1 = 2$. Ta có:
$$w = iz \Rightarrow z = \frac{w}{i};\quad \lvert z - 1 + 3i \rvert = 2 \Rightarrow \left\lvert \frac{w}{i} - 1 + 3i \right\rvert = 2 \Rightarrow \left\lvert \frac{w - 3 - i}{i} \right\rvert = 2 \Rightarrow \lvert w - 3 - i \rvert = 2,$$
suy ra điểm $N$ nằm trên đường tròn tâm $J(3; 1)$ bán kính $R_2 = 2$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/555/figures/fig-13-1.svg' | relative_url }}" alt="Hai đường tròn tâm I(1;-3) và J(3;1) bán kính 2">
</figure>

Ta có $IJ = 2\sqrt{5} > 4 = R_1 + R_2$, nên hai đường tròn nằm ngoài nhau. Suy ra:
$$\lvert z - w \rvert = MN \le R_1 + IJ + R_2 \Rightarrow \lvert z - w \rvert \le 4 + 2\sqrt{5}.$$
Vậy $\max\lvert z - w \rvert = 4 + 2\sqrt{5}$.

*Theo em lời giải của bạn Dương đã chính xác chưa? Lời giải của em như thế nào?*
