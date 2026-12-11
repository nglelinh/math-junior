---
layout: thtt_article
title: "Giải đáp bài «Đề ra có vấn đề» & Một tiếp tuyến đi đâu?"
slug: "13-sai-lam-o-dau"
section: "Sai lầm ở đâu?"
author: "Ngọc Hiển, Triệu Văn Hưng"
issue: 366
month: "12"
year: 2007
magazine_pages: "30"
pages: "30"
lang: vi
permalink: /thtt/366/13-sai-lam-o-dau/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/366/photos/banner-sai-lam.webp' | relative_url }}" alt="Chuyên mục Sai lầm ở đâu?">
</figure>

## Giải đáp bài: ĐỀ RA có vấn đề

*(Đề đăng trên THTT số 364, tháng 10 năm 2007 — Dựa theo bạn Mai Hiển Cường, 12A5, THPT C Bình Lục, Hà Nam).*

- Chỗ lập luận sau của bạn học sinh nọ:

  PT $x^5 - x^2 - 1 = 0$ có nghiệm $x \ge 0$. Kết hợp với PT $x^5 - x^2 - 2x - 1 = 0$ (1) được $-2x = 0$, hay $x = 0$ là không đúng!

  Nguyên nhân chính dẫn đến sai lầm là hai PT (1) và PT $x^5 - x^2 - 1 = 0$ không có cùng một tập hợp nghiệm, nên không thể kết hợp hai PT đó để lấy nghiệm đúng của PT (1) được.

- **Giải lại bài toán:** PT (1) tương đương với

$$x^5 = (x + 1)^2. \qquad (2)$$

Do $(x + 1)^2 \ge 0$ nên $x^5 \ge 0$, suy ra $x \ge 0$. Với $0 \le x < 1$, thì vế trái nhỏ hơn vế phải, nên PT (2) vô nghiệm. Do đó chỉ cần xét $x \ge 1$. Xét hàm số $f(x) = x^5 - x^2 - 2x - 1$ ($x \ge 1$). Hàm số $f(x)$ liên tục trên $[1; +\infty)$. Mặt khác

$$f'(x) = 5x^4 - 2x - 2 = 2x(x^3 - 1) + 2(x^4 - 1) + x^4 > 0, \quad \forall x \ge 1.$$

Suy ra hàm $f(x)$ đồng biến trên $[1; +\infty)$ và $f(1) \cdot f(2) < 0$. Vậy PT đã cho có nghiệm duy nhất trong $(1; 2)$. $\square$

*(Ngoài bạn Cường, các bạn Phạm Thị Minh Thu (Ninh Bình), Lê Minh Hiếu, Nguyễn Thị Yến (Thanh Hóa), Lang Văn Thành, Vương Đình Ngọ (Nghệ An) cũng có đáp án đúng. — Ngọc Hiển)*

## Một tiếp tuyến đi đâu?

**Tí:** Tèo ơi! Hai đường tròn cắt nhau thì có bao nhiêu tiếp tuyến chung?

**Tèo:** Có hai tiếp tuyến chung.

**Tí:** Nhưng tớ chỉ tìm được một tiếp tuyến chung với bài toán:

*Trên mặt phẳng tọa độ $Oxy$, tìm tiếp tuyến chung của hai đường tròn có PT:*

$$(C_1): x^2 + y^2 - 4x - 8y + 11 = 0; \qquad (C_2): x^2 + y^2 - 2x - 2y - 2 = 0.$$

Lời giải của tớ như sau: Đường tròn $(C_1)$ có tâm $I_1(2; 4)$, bán kính $R_1 = 3$; $(C_2)$ có tâm $I_2(1; 1)$ và bán kính $R_2 = 2$. Vì $|R_1 - R_2| < I_1 I_2 < R_1 + R_2$ nên $(C_1)$ và $(C_2)$ cắt nhau. Giả sử tiếp tuyến chung của $(C_1)$ và $(C_2)$ có dạng $\Delta: ax - y + b = 0$. Ta có hệ

$$\begin{cases} d(I_1, (\Delta)) = R_1 \\ d(I_2, (\Delta)) = R_2 \end{cases} \Leftrightarrow \begin{cases} |2a - 4 + b| = 3\sqrt{a^2 + 1} \\ |a - 1 + b| = 2\sqrt{a^2 + 1} \end{cases} \Leftrightarrow \begin{cases} 2|2a - 4 + b| = 3|a - 1 + b| & (1) \\ |a - 1 + b| = 2\sqrt{a^2 + 1}. & (2) \end{cases}$$

Từ (1) có $b = a - 5$ hoặc $b = \dfrac{-7a + 11}{5}$.

Với $b = a - 5$, thay vào (2) tìm được $(a; b) = \left(\dfrac{4}{3}; -\dfrac{11}{3}\right)$.

Với $b = \dfrac{-7a + 11}{5}$, thay vào (2) PT bậc hai ẩn $a$ vô nghiệm. Do đó PT tiếp tuyến chung của hai đường tròn là $y = \dfrac{4}{3}x - \dfrac{11}{3}$ (!)

**Tèo:** Lạ thật, đâu mất một tiếp tuyến?

Xin mời bạn đọc cho ý kiến giải thích giúp Tí và Tèo nhé!

*Triệu Văn Hưng (GV THPT Dương Quảng Hàm, Văn Giang, Hưng Yên)*
