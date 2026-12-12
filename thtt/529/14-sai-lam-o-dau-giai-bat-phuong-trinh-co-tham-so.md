---
layout: thtt_article
title: "Sai lầm ở đâu? — Giải đáp số 525 & Giải bất phương trình có tham số!"
slug: "14-sai-lam-o-dau-giai-bat-phuong-trinh-co-tham-so"
section: "Sai lầm ở đâu?"
author: "KIHIVI & Nguyễn Quang Nam"
issue: 529
month: 7
year: 2021
magazine_pages: "47"
pages: "47"
lang: vi
permalink: /thtt/529/14-sai-lam-o-dau-giai-bat-phuong-trinh-co-tham-so/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/529/photos/sec-sai-lam-o-dau.webp' | relative_url }}" alt="Chuyên mục Sai lầm ở đâu?">
</figure>

## Giải đáp: Lời giải có đúng không?

*(Đề đăng trên TH&TT số 525, tháng 3 năm 2021)*

**Phân tích sai lầm của bạn Linh Nhi:** Ta đã biết rằng nếu $y(x) = f(x^2)$ thì khi đó
$$y(x + m) = f((x + m)^2) = f(x^2 + 2mx + m^2).$$
Do đó khi ta tịnh tiến $(C): y = f(x^2)$ theo $\vec{u}(-m; 0)$ sẽ thu được đồ thị $(C''): y = f(x^2 + 2mx + m^2)$ chứ không phải thu được đồ thị hàm số $(C'): y = f(x^2 + m)$ như đã ngộ nhận ở cách làm của bạn Linh Nhi.

**Cách giải đúng (Biện luận theo nghiệm):** Ta có $f'(x) = 0 \Leftrightarrow (x^2 - 1)(x - 2) = 0 \Leftrightarrow \left[\begin{array}{l} x = \pm 1 \\ x = 2 \end{array}\right.$.

Số điểm cực trị của hàm $g(x)$ chính là số nghiệm bội lẻ của phương trình $g'(x) = 0$. Ta có:
$$g'(x) = 0 \Leftrightarrow 2x\cdot f'(x^2 + m) = 0 \Leftrightarrow \left[\begin{array}{l} x = 0 \\ x^2 = -m - 1\ (1) \\ x^2 = -m + 1\ (2) \\ x^2 = -m + 2\ (3) \end{array}\right.$$

- **TH1 (Các trường hợp đặc biệt):**
  - Với $m = -1$: $g'(x) = 0$ có các nghiệm $x = 0$ (bội 3), $x = \pm\sqrt{2},\ x = \pm\sqrt{3}$ ($5$ nghiệm bội lẻ). Chấp nhận $m = -1$.
  - Với $m = 1$: $g'(x) = 0$ có $x = 0$ (bội 3), $x = \pm 1$ ($3$ nghiệm bội lẻ). Loại $m = 1$.
  - Với $m = 2$: $g'(x) = 0$ có $x = 0$ (bội 3). Loại $m = 2$.
- **TH2:** Với $m \in (-\infty; -1)$, $g'(x) = 0$ có $7$ nghiệm: $x = 0,\ x = \pm\sqrt{-m - 1},\ x = \pm\sqrt{-m + 1},\ x = \pm\sqrt{-m + 2}$. Loại.
- **TH3:** Với $m \in (-1; 1)$, $g'(x) = 0$ có $5$ nghiệm: $x = 0,\ x = \pm\sqrt{-m + 1},\ x = \pm\sqrt{-m + 2}$. Nhận giá trị nguyên $m = 0$.
- **TH4:** Với $m \in (1; 2)$, $g'(x) = 0$ có $3$ nghiệm. Loại.
- **TH5:** Với $m \in (2; +\infty)$, $g'(x) = 0$ có $1$ nghiệm $x = 0$. Loại.

Tóm lại có đúng $2$ giá trị nguyên $m$ thỏa mãn yêu cầu bài toán là $m = -1,\ m = 0$. Chọn đáp án **A**.

*Nhận xét (KIHIVI):* Rất tiếc không có bạn nào phát hiện được sai lầm trong lời giải của bạn Linh Nhi.

## Đề kỳ này: Giải bất phương trình có tham số!

Trong giờ luyện tập thầy giáo ra bài toán:

*Tìm tất cả các giá trị tham số $m$ để bất phương trình $|x - m| > -x^2 + 2x + m$ đúng mọi $x \in \mathbb{R}$.*

Bạn Dũng đã đưa ra lời giải như sau:
$$|x - m| > -x^2 + 2x + m \Leftrightarrow |x - m| + (x - 1)^2 > m + 1 \quad (1).$$
Ta có $|x - m| + (x - 1)^2 \ge 0,\ \forall x \in \mathbb{R}$ nên bất phương trình $(1)$ đúng mọi $x \in \mathbb{R} \Leftrightarrow m + 1 < 0 \Leftrightarrow m < -1$.

*Theo bạn lời giải trên đã đúng chưa? Nếu sai bạn hãy chỉ rõ sai lầm và đưa ra lời giải đúng.*

*Nguyễn Quang Nam (GV THPT Quỳ Hợp 2, Nghệ An)*
