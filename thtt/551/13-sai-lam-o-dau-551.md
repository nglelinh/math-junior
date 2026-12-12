---
layout: thtt_article
title: "Sai lầm ở đâu? (Giải đáp: Đáp án nào? & Kết quả nào?)"
slug: "13-sai-lam-o-dau-551"
section: "Sai lầm ở đâu?"
author: "KIHIVI – Nguyễn Văn Xá"
issue: 551
month: 5
year: 2023
magazine_pages: "47"
pages: "47"
lang: vi
permalink: /thtt/551/13-sai-lam-o-dau-551/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/551/photos/sec-sai-lam.webp' | relative_url }}" alt="Chuyên mục Sai lầm ở đâu?">
</figure>

## Giải đáp: Đáp án nào?
*(Đề đăng trên TH&TT số 547, tháng 1 năm 2023)*

**Phân tích sai lầm.** Lập luận của bạn Cẩm Tú sai ở chỗ *"Do đó, đồ thị hàm số có đúng một tiệm cận đứng khi phương trình (1) có đúng một nghiệm, điều này tương đương với PT (1) có nghiệm kép"*.

**Lời giải đúng.** Ta biết $x = x_0$ là tiệm cận đứng của đồ thị hàm số $y = \dfrac{x - 2}{x^2 - 2x + m}$ khi $\lim_{x \to x_0^+} \dfrac{x - 2}{x^2 - 2x + m} = \pm\infty$ hoặc $\lim_{x \to x_0^-} \dfrac{x - 2}{x^2 - 2x + m} = \pm\infty$, suy ra $x_0$ là nghiệm của phương trình $x^2 - 2x + m = 0$ (1). Ta xét hai trường hợp:

- **TH1: PT (1) có nghiệm kép.** $\Delta' = 1 - m = 0 \Leftrightarrow m = 1$. Khi đó $y = \dfrac{x - 2}{(x - 1)^2}$ và $\lim_{x \to 1} \dfrac{x - 2}{(x - 1)^2} = -\infty \Rightarrow x = 1$ là tiệm cận đứng duy nhất. Nhận $m = 1$.
- **TH2: PT (1) có hai nghiệm phân biệt $x_1, x_2$.** $\Delta' = 1 - m > 0 \Leftrightarrow m < 1$. Để đồ thị có đúng một tiệm cận đứng thì $x = 2$ phải là một nghiệm của (1), tức $2^2 - 2\cdot 2 + m = 0 \Leftrightarrow m = 0$.
  Với $m = 0$, $y = \dfrac{x - 2}{x^2 - 2x}$, ta có $\lim_{x \to 2} \dfrac{x - 2}{x^2 - 2x} = \dfrac{1}{2}$ ($x = 2$ không là tiệm cận đứng) và $\lim_{x \to 0^+} \dfrac{x - 2}{x^2 - 2x} = +\infty$ ($x = 0$ là tiệm cận đứng). Nhận $m = 0$.

Vậy có hai giá trị $m$ thỏa mãn yêu cầu bài toán. Chọn đáp án **B**.

*(KIHIVI — Hoan nghênh hai bạn Nguyễn Hùng Cường ở Bình Định và Trần Thị Thanh Thư ở Thừa Thiên Huế)*

## Kết quả nào?

**Bài toán.** *Tổng bình phương tất cả các giá trị của tham số $m$ để hàm số $f(x) = x^3 - 3x^2 + mx - 1$ có hai điểm cực trị $x_1, x_2$ thỏa mãn $x_1 + x_2 - 2x_1x_2 + 3x_1^2x_2^2 = 3$ bằng:*
- **A.** $2$ · **B.** $10$ · **C.** $1$ · **D.** $9$.

**Bạn Hân đưa ra lập luận như sau:** Hàm số $f(x)$ có hai điểm cực trị $x_1, x_2$ thì $x_1, x_2$ là hai nghiệm của phương trình $f'(x) = 0$, tức là $3x^2 - 6x + m = 0$. Theo định lý Viète ta có $x_1 + x_2 = 2;\ x_1x_2 = \dfrac{m}{3}$. Vì vậy:
$$x_1 + x_2 - 2x_1x_2 + 3x_1^2x_2^2 = 3 \Leftrightarrow 2 - \frac{2m}{3} + \frac{m^2}{3} = 3 \Leftrightarrow m^2 - 2m - 3 = 0 \Leftrightarrow m = -1,\ m = 3.$$
Vì thế $(-1)^2 + 3^2 = 10$. Chọn **B**.

*Các bạn có tìm ra kết quả như vậy không?*

*(Nguyễn Văn Xá — GV THPT Yên Phong số 2, Bắc Ninh)*
