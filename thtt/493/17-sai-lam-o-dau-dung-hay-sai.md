---
layout: thtt_article
title: "Giải đáp «Bất phương trình vô nghiệm!» (Số 489) & Đúng hay sai!"
slug: 17-sai-lam-o-dau-dung-hay-sai
section: "Sai lầm ở đâu?"
author: "Kihivi, Nguyễn Ngọc Tú (GV THPT chuyên Hà Giang)"
issue: 493
month: "07"
year: 2018
magazine_pages: "47"
pages: [49]
lang: vi
permalink: /thtt/493/17-sai-lam-o-dau-dung-hay-sai/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/493/photos/header-sai-lam-o-dau.webp' | relative_url }}" alt="Chuyên mục Sai lầm ở đâu?">
</figure>

## Giải đáp: Bất phương trình vô nghiệm!
*(Đề đăng trên TH&amp;TT số 489, tháng 3 năm 2018)*

**Phân tích.** Lời giải đã cho mắc sai lầm ở chỗ đặt điều kiện: $x^2\cdot\log_2 y \ge 0 \Leftrightarrow \log_2 y \ge 0$ là chưa chính xác vì khi $x = 0$ thì không cần biết dấu của $\log_2 y$ (chỉ cần $\log_2 y$ có nghĩa) thì điều kiện vẫn đúng. Do đó cần xét thêm trường hợp $x = 0$.

**Lời giải đúng.** Điều kiện: $\begin{cases} y > 0 \\ x^2\log_2 y \ge 0 \end{cases} \quad (1)$. Xét hai trường hợp:

- **TH1:** $x = 0$. BPT trở thành: $\log_2 y + 1 \le 0 \Leftrightarrow \log_2 y \le -1 \Leftrightarrow 0 < y \le \dfrac{1}{2}$.
- **TH2:** $x \neq 0$. ĐK $(1) \Leftrightarrow \begin{cases} y > 0 \\ \log_2 y \ge 0 \end{cases} \Leftrightarrow y \ge 1$. Với ĐK này BPT tương đương với:

$$\left(\sqrt{x^2}\right)^2 + 2\sqrt{x^2}\cdot\sqrt{\log_2 y} + \left(\sqrt{\log_2 y}\right)^2 + 1 \le 0 \Leftrightarrow \left(\sqrt{x^2} + \sqrt{\log_2 y}\right)^2 + 1 \le 0.$$

Vì $y \ge 1$ nên $\left(\sqrt{x^2} + \sqrt{\log_2 y}\right)^2 + 1 > 0$. Do đó BPT đã cho vô nghiệm.

Vậy nghiệm của BPT đã cho là $\begin{cases} x = 0 \\ 0 < y \le \dfrac{1}{2}. \end{cases}$

*Nhận xét (Kihivi):* Các bạn gửi về (từ Hà Nội, Hưng Yên, Thừa Thiên Huế, Bến Tre) đều tìm đúng sai lầm và đưa ra cách giải đúng.

## Đúng hay sai!

**Bài toán.** *Giải phương trình*

$$x^3 - 3x^2 + 2(\sqrt{x + 2})^3 - 6x = 0. \qquad (1)$$

Một học sinh giải như sau: ĐK: $x \ge -2$. Khi đó

$$(1) \Leftrightarrow x^3 - 3x^2 - 6x + 16 = 16 - 2(\sqrt{x + 2})^3 \Leftrightarrow (x - 2)(x^2 - x - 8) = \frac{2(2 - x)(x + 6 + 2\sqrt{x + 2})}{\sqrt{x + 2} + 2}$$

$$\Leftrightarrow \left[\begin{array}{l} x = 2 \\ x^2 - x - 8 = -\dfrac{2(x + 6 + 2\sqrt{x + 2})}{\sqrt{x + 2} + 2} \qquad (2) \end{array}\right.$$

$$(2) \Leftrightarrow x^2 - x - 2 = -2\left(\frac{x + 6 + 2\sqrt{x + 2}}{\sqrt{x + 2} + 2} - 3\right) \Leftrightarrow x^2 - x - 2 = -2\left(\frac{x - \sqrt{x + 2}}{\sqrt{x + 2} + 2}\right)$$

$$\Leftrightarrow x^2 - x - 2 = \frac{-2(x^2 - x - 2)}{(\sqrt{x + 2} + 2)(x + \sqrt{x + 2})} \Leftrightarrow \left[\begin{array}{l} x^2 - x - 2 = 0 & (3) \\ (\sqrt{x + 2} + 2)(x + \sqrt{x + 2}) = -2 & (4) \end{array}\right.$$

$(3)$ có nghiệm $x = -1, x = 2$.

Giải $(4)$. Đặt $\sqrt{x + 2} = t \ge 0 \Rightarrow x = t^2 - 2$. Khi đó $(4)$ trở thành: $(t^2 + t - 2)(t + 2) = -2 \Leftrightarrow (t + 1)(t^2 + 2t - 2) = 0 \Leftrightarrow t = -1 + \sqrt{3}$ (do $t \ge 0$). Với $t = -1 + \sqrt{3}$ suy ra $x = 2(1 - \sqrt{3})$.

Vậy PT $(1)$ có ba nghiệm: $x = -1, x = 2, x = 2(1 - \sqrt{3})$.

*Theo bạn lời giải trên có đúng không? Nếu sai, hãy sửa cho đúng!*

*Nguyễn Ngọc Tú (GV THPT chuyên Hà Giang)*
