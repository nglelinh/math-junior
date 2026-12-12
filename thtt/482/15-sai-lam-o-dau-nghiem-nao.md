---
layout: thtt_article
title: "Sai lầm ở đâu?: Giải đáp «Chọn đáp án nào?» & «Nghiệm nào?»"
slug: 15-sai-lam-o-dau-nghiem-nao
section: "Sai lầm ở đâu?"
author: "Kihivi, Nguyễn Văn Xá"
issue: 482
month: "08"
year: 2017
magazine_pages: "47"
pages: [49]
lang: vi
permalink: /thtt/482/15-sai-lam-o-dau-nghiem-nao/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/482/photos/header-sai-lam-o-dau.webp' | relative_url }}" alt="Mục Sai lầm ở đâu? — THTT Số 482">
  <figcaption>Mục Sai lầm ở đâu? — Số 482 (08/2017)</figcaption>
</figure>

## I. Giải đáp: Chọn đáp án nào?

*(Đề đăng trên THTT Số 478, tháng 4/2017: Tìm giá trị nhỏ nhất của $S = x + y + \dfrac{1}{2x} + \dfrac{2}{y}$ với $x, y > 0$ và $x + y \ge 3$.)*

**Phân tích sai lầm.** Trong lời giải sai ở kỳ trước, sau hai lần áp dụng BĐT Cauchy thì điều kiện xảy ra dấu bằng đòi hỏi:
$$\begin{cases} \dfrac{1}{2x} = \dfrac{2}{y} \\ x = y \end{cases} \iff \begin{cases} y = 4x \\ x = y \end{cases} \iff x = y = 0,$$
không thỏa mãn điều kiện $x, y > 0$ và $x + y \ge 3$.

**Lời giải đúng — Cách 1** *(Nguyễn Thị Thu Trang, 11A1, THPT Dương Quảng Hàm, Văn Giang, Hưng Yên)*:

Áp dụng BĐT Schwarz:
$$S = x + y + \frac{1}{2x} + \frac{4}{2y} \ge x + y + \frac{(1+2)^2}{2x + 2y} = x + y + \frac{9}{2(x+y)}.$$
Xét hàm số $f(t) = t + \dfrac{9}{2t}$ trên $[3; +\infty)$. Ta có $f'(t) = 1 - \dfrac{9}{2t^2} = \dfrac{2t^2 - 9}{2t^2} > 0$ với mọi $t \ge 3$, nên $f(t)$ đồng biến trên $[3; +\infty)$. Suy ra:
$$\min_{[3;+\infty)} f(t) = f(3) = 3 + \frac{9}{6} = \frac{9}{2} = 4\frac{1}{2}.$$
Đẳng thức xảy ra khi $\dfrac{1}{2x} = \dfrac{2}{y}$ và $x + y = 3$, tức $x = 1, y = 2$. Vậy chọn **đáp án E**.

**Lời giải đúng — Cách 2** *(Lê Tri Phú, 11T1, THPT chuyên Long An, Long An)*:

Tách ghép chọn điểm rơi và dùng BĐT Cauchy:
$$S = \left(\frac{x}{2} + \frac{1}{2x}\right) + \left(\frac{y}{2} + \frac{2}{y}\right) + \frac{x+y}{2} \ge 2\sqrt{\frac{x}{2}\cdot\frac{1}{2x}} + 2\sqrt{\frac{y}{2}\cdot\frac{2}{y}} + \frac{3}{2} = 1 + 2 + \frac{3}{2} = \frac{9}{2} = 4\frac{1}{2}.$$
Đẳng thức xảy ra khi và chỉ khi $x = 1, y = 2$. Do đó chọn **đáp án E**.

*(Kihivi)*

## II. Kỳ này: Nghiệm nào?

**Đề bài.** Giải phương trình:
$$\sqrt[3]{2x + 6} + \sqrt[3]{9 - x} = \sqrt[3]{3x - 11}.$$

**Lời giải của bạn An:** Lập phương hai vế của phương trình, ta được:
$$2x + 6 + 9 - x + 3\sqrt[3]{2x+6}\cdot\sqrt[3]{9-x}\left(\sqrt[3]{2x+6} + \sqrt[3]{9-x}\right) = 3x - 11.$$
Kết hợp với phương trình đã cho, thay $\sqrt[3]{2x+6} + \sqrt[3]{9-x} = \sqrt[3]{3x-11}$:
$$x + 15 + 3\sqrt[3]{(2x+6)(9-x)(3x-11)} = 3x - 11 \iff 3\sqrt[3]{(2x+6)(9-x)(3x-11)} = 2x - 26.$$
Lập phương hai vế lần nữa:
$$27(2x+6)(9-x)(3x-11) = (2x - 26)^3 \iff 85x^3 - 939x^2 + 1623x - 796 = 0$$
$$\iff (x - 1)^2(85x - 769) = 0 \iff x = 1 \quad \text{hoặc} \quad x = \frac{769}{85}.$$
Vậy phương trình có hai nghiệm $x = 1$ và $x = \dfrac{769}{85}$.

**Câu hỏi:** Bạn tìm được mấy nghiệm của phương trình này? *(Lưu ý: phép thế phương trình ban đầu vào biểu thức lập phương chỉ là phép biến đổi hệ quả, cần thử lại các nghiệm tìm được!)*

*(Nguyễn Văn Xá — GV THPT Yên Phong Số 2, Bắc Ninh)*
