---
layout: thtt_article
title: "Giải đáp: Đáp án nào! & Giải hệ phương trình!"
slug: 15-sai-lam-o-dau-giai-he-phuong-trinh
section: "Sai lầm ở đâu?"
author: "Kihivi, Võ Hữu Hà (GV THPT Cẩm Xuyên, Hà Tĩnh)"
issue: 481
month: "07"
year: 2017
magazine_pages: "47"
pages: [49]
lang: vi
permalink: /thtt/481/15-sai-lam-o-dau-giai-he-phuong-trinh/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/481/photos/header-sai-lam-o-dau.webp' | relative_url }}" alt="Chuyên mục Sai lầm ở đâu?">
</figure>

## Giải đáp: Đáp án nào! *(Đề đăng trên TH&TT số 477, tháng 3/2017)*

**Phân tích các sai lầm:**
1. Đề bài ghi nhầm biến $t \in \left(0; \dfrac{\pi}{2}\right)$ thay vì $x \in \left(0; \dfrac{\pi}{2}\right)$.
2. Khi xét tính đơn điệu, lời giải viết nhầm $y < 0$ thay vì $y' \le 0$.
3. Quan trọng hơn: khi đặt $t = \cos x$, do $t = \cos x$ nghịch biến trên $\left(0; \dfrac{\pi}{2}\right)$, việc chuyển trực tiếp sang xét hàm nghịch biến theo $t$ là sai (phải đổi chiều thành đồng biến theo $t$).

**Lời giải đúng:**
- Với $m = 2$, hàm số $y = 1$ là hàm hằng (loại).
- Với $m \neq 2$, đạo hàm $y' = \dfrac{(m - 2)\sin x}{(\cos x - m)^2}$. Hàm số nghịch biến trên $\left(0; \dfrac{\pi}{2}\right)$ khi và chỉ khi xác định trên khoảng đó ($m \notin (0; 1)$) và $y' \le 0$ (tức $m - 2 < 0$, do $\sin x > 0$). Kết hợp thu được $m \le 0$ hoặc $1 \le m < 2$. **Chọn đáp án A.**

*(Tuyên dương bạn Trương Xuân Như Ngọc, 11 Toán 2, THPT chuyên Quốc Học Huế. — Kihivi)*

## Đề mới: Giải hệ phương trình!

Thầy giáo gọi bạn Đông giải hệ phương trình:
$$\begin{cases} x^3 = 3y^2 - 3x \quad (1) \\ y^3 = 3x^2 - 3y \quad (2). \end{cases}$$

Bạn Đông trừ vế $(1)$ cho $(2)$ được $(x - y)(x^2 + xy + y^2 + 3x + 3y + 3) = 0$ $(3)$:
- Trường hợp $x = y$: thay vào $(1)$ được $x(x^2 - 3x + 3) = 0 \Leftrightarrow x = 0$, cho nghiệm $(0; 0)$.
- Trường hợp $x^2 + (3 + y)x + y^2 + 3y + 3 = 0$: tính $\Delta_x = -3(y + 1)^2 \le 0 \Rightarrow y = -1, x = -1$, kết luận hệ có thêm nghiệm $(-1; -1)$.

Bạn Bắc nhận xét: $(-1; -1)$ thay vào hệ không thỏa mãn! Bạn hãy chỉ ra sai lầm trong lời giải của Đông và trình bày cách giải đúng. *(Võ Hữu Hà, GV THPT Cẩm Xuyên, Hà Tĩnh)*
