---
layout: thtt_article
title: "Sai lầm ở đâu? (Giải đáp kỳ 583 – Lời giải đã đúng chưa?)"
slug: "sai-lam-o-dau"
section: "Sai lầm ở đâu?"
author: "Kihivi – Nguyễn Thanh Giang"
issue: 587
month: 5
year: 2026
magazine_pages: "47, 14"
pages: "47, 14"
lang: vi
permalink: /thtt/587/sai-lam-o-dau/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/587/photos/sec-sai-lam-o-dau.webp' | relative_url }}" alt="Chuyên mục Sai lầm ở đâu?">
</figure>

## Giải đáp: Ai sai, ai đúng?

*(Đề đăng trên TH&TT số 583, tháng 1 năm 2026)*

**Phân tích sai lầm:** Đây là bài toán mà học sinh rất dễ mắc sai lầm.

- Học sinh 1 mới đưa ra điều kiện xác định của $$\log_6 \dfrac{x^2 + x}{x + 4}$$ và chọn đáp án D nên sai.
- Học sinh 2 đưa ra điều kiện xác định của $$\log_6 \dfrac{x^2 + x}{x + 4}$$ và $$\log_{\frac{2025}{2026}}\left(\log_6 \dfrac{x^2 + x}{x + 4}\right)$$ đúng, nhưng chưa giải bất phương trình mà đã chọn đáp án C nên sai.
- Học sinh 3 không tìm điều kiện xác định và đưa ra lời giải bất phương trình và sai ở bước biến đổi:

$$\log_{\frac{2025}{2026}}\left(\log_6 \frac{x^2 + x}{x + 4}\right) < \log_{\frac{2025}{2026}} 1 \Leftrightarrow \log_6 \frac{x^2 + x}{x + 4} < 1,$$

chọn đáp án A nên sai.

Như vậy không có bạn nào đưa ra kết quả đúng cả.

**Lời giải đúng như sau:**

Điều kiện:

$$\begin{cases}
\dfrac{x^2 + x}{x + 4} > 0 \\
\log_6 \dfrac{x^2 + x}{x + 4} > 0
\end{cases}
\Leftrightarrow \begin{cases}
\dfrac{x^2 + x}{x + 4} > 0 \\
\dfrac{x^2 + x}{x + 4} > 1
\end{cases}
\Leftrightarrow \frac{x^2 + x}{x + 4} > 1 \Leftrightarrow \frac{x^2 - 4}{x + 4} > 0 \Leftrightarrow \left[\begin{array}{l} -4 < x < -2 \\ x > 2. \end{array}\right.$$

Bất phương trình đã cho tương đương với:

$$\log_{\frac{2025}{2026}}\left(\log_6 \frac{x^2 + x}{x + 4}\right) < \log_{\frac{2025}{2026}} 1 \Leftrightarrow \log_6 \frac{x^2 + x}{x + 4} > 1 \Leftrightarrow \log_6 \frac{x^2 + x}{x + 4} > \log_6 6$$

$$\Leftrightarrow \frac{x^2 + x}{x + 4} > 6 \Leftrightarrow \frac{x^2 - 5x - 24}{x + 4} > 0 \Leftrightarrow \left[\begin{array}{l} -4 < x < -3 \\ x > 8. \end{array}\right.$$

So với điều kiện ta suy ra $$\left[\begin{array}{l} -4 < x < -3 \\ x > 8. \end{array}\right.$$ Tập nghiệm của bất phương trình đã cho là $$S = (-4; -3) \cup (8; +\infty)$$. Như vậy đáp án đúng là đáp án **B**.

*Nhận xét.* Các bạn Nguyễn Hùng Cường (Gia Lai), Vũ Đức Duy (TP. Hồ Chí Minh) và Trần Gia Phú (Hưng Yên) đã phát hiện được sai lầm và đưa ra lời giải đúng.

*Kihivi*

## Lời giải đã đúng chưa?

Trong giờ bài tập giải phương trình vô tỷ thầy giáo cho bài toán:

*Giải phương trình*

$$\sqrt[4]{x - \sqrt{x^2 - 1}} + \sqrt{x + \sqrt{x^2 - 1}} = 2.$$

**Một học sinh lên bảng và giải như sau:**

Điều kiện:

$$\begin{cases}
x - \sqrt{x^2 - 1} \ge 0 \\
x + \sqrt{x^2 - 1} \ge 0 \\
x^2 - 1 \ge 0
\end{cases}
\Leftrightarrow \begin{cases}
x \ge \sqrt{x^2 - 1} \\
x \ge -\sqrt{x^2 - 1} \\
x \le -1;\; x \ge 1
\end{cases}
\Leftrightarrow \begin{cases}
x^2 \ge x^2 - 1 \\
x \in \mathbb{R} \\
x \ge 1
\end{cases}
\Leftrightarrow x \ge 1.$$

Ta có $$\sqrt{x - \sqrt{x^2 - 1}} \cdot \sqrt{x + \sqrt{x^2 - 1}} = 1$$.

Đặt $$\sqrt[4]{x - \sqrt{x^2 - 1}} = t > 0$$. Suy ra $$\sqrt{x + \sqrt{x^2 - 1}} = \dfrac{1}{t^2}$$. Khi đó:

$$t + \frac{1}{t^2} = 2 \Leftrightarrow t^3 - 2t^2 + 1 = 0 \Leftrightarrow (t - 1)(t^2 - t - 1) = 0 \Leftrightarrow \left[\begin{array}{l} t = 1 \\ t = \dfrac{1 + \sqrt{5}}{2} \\ t = \dfrac{1 - \sqrt{5}}{2}. \end{array}\right.$$

$$t = \dfrac{1 - \sqrt{5}}{2} < 0$$ nên bị loại.

- Với $$t = 1$$, ta có $$x - \sqrt{x^2 - 1} = 1 \Rightarrow x + \sqrt{x^2 - 1} = 1 \Rightarrow 2x = 2 \Rightarrow x = 1$$.
- Với $$t = \dfrac{1 + \sqrt{5}}{2}$$, ta có:

$$x - \sqrt{x^2 - 1} = \frac{7 + 3\sqrt{5}}{2} \Rightarrow x + \sqrt{x^2 - 1} = \frac{2}{7 + 3\sqrt{5}} \Rightarrow 2x = \frac{7 + 3\sqrt{5}}{2} + \frac{2}{7 + 3\sqrt{5}} \Rightarrow x = \frac{(7 + 3\sqrt{5})^2 + 4}{4(7 + 3\sqrt{5})} = \frac{7}{2}.$$

Vậy phương trình có tập nghiệm $$S = \left\{1;\; \dfrac{7}{2}\right\}$$.

*Theo bạn lời giải trên đã đúng chưa?*

*Nguyễn Thanh Giang (GV THPT chuyên Hưng Yên, Hưng Yên)*
