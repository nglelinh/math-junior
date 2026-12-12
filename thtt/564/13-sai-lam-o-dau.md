---
layout: thtt_article
title: "Sai lầm ở đâu? (Giải đáp kỳ 560 – Có bao nhiêu giá trị?)"
slug: "sai-lam-o-dau"
section: "Sai lầm ở đâu?"
author: "Kihivi, Nguyễn Thanh Giang"
issue: 564
month: 6
year: 2024
magazine_pages: "47"
pages: [49]
lang: vi
permalink: /thtt/564/sai-lam-o-dau/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/564/photos/sec-sai-lam.webp' | relative_url }}" alt="Sai lầm ở đâu?">
</figure>

## Giải đáp: Giá trị nào của $a$ để giới hạn là $-\infty$!

*(Đề đăng trên TH&TT số 560, tháng 2 năm 2024)*

**Phân tích sai lầm.** Cả hai cách giải trên đều khó phát hiện lỗi, lỗi lôgic trình bày không có, chỉ có lỗi về kinh nghiệm trong bài toán giới hạn. Đặc biệt trong cách giải của bạn Anh Quân, rất khó để phát hiện sai.

Dù dạng ban đầu là dạng $\frac{0}{0}$, $\frac{\infty}{\infty}$, $\infty \cdot 0$, $\infty - \infty$, ... thì kết quả giới hạn cũng có thể là vô cùng.

Tóm lại, lỗi của hai bạn ở chỗ không nhìn thấy $\lim_{x \to +\infty}\frac{(a - 2)x - 4}{\sqrt{x^2 + 1} - x}$ có thể là dạng $\frac{0}{0}$ hoặc $\infty \cdot 0$ nên dẫn đến mặc nhiên nhìn nhận $a - 2 \ne 0$.

Khi $a - 2 = 0 \Leftrightarrow a = 2$, ta có:

$$\lim_{x \to +\infty}\frac{(a - 2)x - 4}{\sqrt{x^2 + 1} - x} = \lim_{x \to +\infty}\frac{-4}{\sqrt{x^2 + 1} - x} = \lim_{x \to +\infty}\left(-4\left(\sqrt{x^2 + 1} + x\right)\right)$$

$$= \lim_{x \to +\infty}-4x\left(\sqrt{1 + \frac{1}{x^2}} + 1\right) = -\infty.$$

Vậy $a = 2$ cũng thỏa yêu cầu bài toán. Trong hai lời giải đã trình bày chỉ cần thêm trường hợp $a = 2$ nữa là hoàn chỉnh.

*Nhận xét.* Rất tiếc là không có bạn nào phát hiện được sai lầm trong lời giải bài toán này.

**Kihivi**

---

## Đề kỳ này: Có bao nhiêu giá trị?

Trong một đề thi đánh giá năng lực có câu hỏi sau:

> *Có bao nhiêu giá trị của tham số $m$ để đồ thị hàm số $y = x^3 - 3x^2 + m^2 x + m$ có hai điểm cực trị đối xứng qua đường thẳng $y = \frac{1}{2}x - \frac{5}{2}$?*
>
> **A.** $3$ &emsp; **B.** $2$ &emsp; **C.** $0$ &emsp; **D.** $1$

**Một học sinh chọn phương án B và trình bày lời giải như sau:**

Ta có: $y' = 3x^2 - 6x + m^2, \forall x$;

$$y' = 0 \Leftrightarrow 3x^2 - 6x + m^2 = 0. \tag{1}$$

Đồ thị hàm số có hai điểm cực trị $\Leftrightarrow$ $(1)$ có hai nghiệm phân biệt

$$\Leftrightarrow \Delta' = 9 - 3m^2 > 0 \Leftrightarrow -\sqrt{3} < m < \sqrt{3}. \tag{*}$$

Lại có $y'' = 6x - 6 = 0 \Leftrightarrow x = 1 \Rightarrow$ đồ thị hàm số có điểm uốn là $U(1; m^2 + m - 2)$.

Ta có hai điểm cực trị đối xứng qua điểm uốn. Hai điểm cực trị đối xứng qua đường thẳng $(d) : y = \frac{1}{2}x - \frac{5}{2}$ thì $(d)$ là trung trực đoạn thẳng nối $2$ điểm cực trị $\Rightarrow$ $(d)$ đi qua điểm uốn, hay:

$$m^2 + m - 2 = \frac{1}{2}\cdot 1 - \frac{5}{2} \Leftrightarrow m^2 + m - 2 = -2 \Leftrightarrow m^2 + m = 0 \Leftrightarrow \left[\begin{aligned} m &= 0 \\ m &= -1 \end{aligned}\right.$$

(thỏa mãn $(*)$).

**Theo bạn lời giải trên đã đúng chưa? Có bao nhiêu giá trị tham số $m$ thỏa mãn?**

**Nguyễn Thanh Giang** *(GV trường THPT chuyên Hưng Yên)*
