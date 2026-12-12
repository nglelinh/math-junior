---
layout: thtt_article
title: "Sai lầm ở đâu? — Giải đáp «Xác suất âm!» (Số 464) & Lời giải «hoàn hảo»!"
slug: 14-sai-lam-o-dau-loi-giai-hoan-hao
section: "Sai lầm ở đâu?"
author: "Kihivi & Nguyễn Văn Xá (GV THPT Yên Phong Số 2, Bắc Ninh)"
issue: 468
month: "06"
year: 2016
magazine_pages: "39"
pages: [41]
lang: vi
permalink: /thtt/468/14-sai-lam-o-dau-loi-giai-hoan-hao/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/468/photos/header-sai-lam-o-dau.webp' | relative_url }}" alt="Chuyên mục Sai lầm ở đâu?">
</figure>

## GIẢI ĐÁP: XÁC SUẤT ÂM!
*(Đề đăng trên TH&TT số 464, tháng 2 năm 2016)*

**Nhận xét.** Khi tính số phần tử của $\overline{A}$ ta chú ý, lấy ra $4$ viên bi thuộc ba màu khác nhau thì có $2$ viên bi mỗi viên một màu và $2$ viên còn lại cùng màu, $2$ viên cùng màu này không tính thứ tự. Cách giải đã đưa coi $2$ viên bi cùng màu này có thứ tự, dẫn đến kết quả không đúng.

**Lời giải đúng.** Số phần tử của không gian mẫu là

$$n(\Omega) = C_{15}^4 = 1365.$$

Gọi $A$ là biến cố cần tính xác suất. Khi đó $\overline{A}$ là biến cố: "$4$ viên bi được chọn ra có đủ cả $3$ màu". Ta xét các khả năng sau:

- **TH1:** $4$ viên bi chọn ra có $2$ bi đỏ, $1$ bi trắng, $1$ bi vàng, số cách chọn là: $C_4^2 C_5^1 C_6^1$.
- **TH2:** $4$ viên bi chọn ra có $1$ bi đỏ, $2$ bi trắng, $1$ bi vàng, số cách chọn là: $C_4^1 C_5^2 C_6^1$.
- **TH3:** $4$ viên bi chọn ra có $1$ bi đỏ, $1$ bi trắng, $2$ bi vàng, số cách chọn là: $C_4^1 C_5^1 C_6^2$.

Vậy $n(\overline{A}) = C_4^2 C_5^1 C_6^1 + C_4^1 C_5^2 C_6^1 + C_4^1 C_5^1 C_6^2 = 720$.

Dẫn tới $P(\overline{A}) = \dfrac{n(\overline{A})}{n(\Omega)} = \dfrac{720}{1365} = \dfrac{48}{91}$.

Vậy $P(A) = 1 - P(\overline{A}) = 1 - \dfrac{48}{91} = \dfrac{43}{91}$.

*Nhận xét.* Nhiều bạn ở Hưng Yên, Thanh Hóa, Bến Tre đã tìm đúng sai lầm và đưa ra lời giải đúng. *(KIHIVI)*

---

## LỜI GIẢI "HOÀN HẢO"!

Tuấn trao đổi với Nghĩa bài toán: *"Tìm $m$ để hệ phương trình*

$$\begin{cases} 2x - 3y - 8xy = -1 \\ 4x^2 + y^2 - 2xy + 4x - y = m \end{cases}$$

*có nghiệm $(x; y)$ thỏa mãn $-\dfrac{1}{2} \le x \le 0 \le y \le 1$."*

Nghĩa đưa ra cách giải như sau: Biến đổi

$$\begin{cases} 2x - 3y - 8xy = -1 \\ 4x^2 + y^2 - 2xy + 4x - y = m \end{cases} \Leftrightarrow \begin{cases} (2x + 1) + y = 4(2x + 1)y \\ (2x + 1)^2 + y^2 - (2x + 1)y = m + 1 \end{cases}$$

$$\Leftrightarrow \begin{cases} (2x + 1) + y = 4(2x + 1)y & (1) \\ (2x + 1 + y)^2 - 3(2x + 1)y = m + 1. & (2) \end{cases}$$

Đặt $u = (2x + 1) + y \ge 0$ (vì $-\dfrac{1}{2} \le x \le 0 \le y \le 1$) thì từ $(1)$ suy ra $(2x + 1)y = \dfrac{u}{4}$. Vì $((2x + 1) + y)^2 \ge 4(2x + 1)y$ nên $u^2 \ge u$ dẫn tới $u \ge 1$. Mặt khác, do $-\dfrac{1}{2} \le x \le 0 \le y \le 1$ nên $(1 - y)x \le 0 \Leftrightarrow 1 + y(2x + 1) \ge y + (2x + 1)$ hay $1 + \dfrac{u}{4} \ge u \Leftrightarrow u \le \dfrac{4}{3}$. Chứng tỏ $1 \le u \le \dfrac{4}{3}$.

PT $(2)$ trở thành $u^2 - \dfrac{3}{4}u = m + 1$ $(3)$. Bài toán trở thành: Tìm $m$ để PT $(3)$ có nghiệm $u \in \left[1; \dfrac{4}{3}\right]$. Xét hàm số $f(u) = u^2 - \dfrac{3}{4}u$ trên đoạn $\left[1; \dfrac{4}{3}\right]$. Ta thấy $f'(u) = 2u - \dfrac{3}{4} > 0,\; \forall u \in \left[1; \dfrac{4}{3}\right]$ *(nguyên văn trên báo in là $f'(u) = 2u^2 - \frac{3}{4}$)* và có bảng biến thiên:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/468/figures/sai-lam-bbt.svg' | relative_url }}" alt="Bảng biến thiên của f(u) trên đoạn [1; 4/3]">
</figure>

Do đó $(3)$ có nghiệm trên $\left[1; \dfrac{4}{3}\right]$ khi $\dfrac{1}{4} \le m + 1 \le \dfrac{7}{9} \Leftrightarrow -\dfrac{3}{4} \le m \le -\dfrac{2}{9}$. Vậy với $-\dfrac{3}{4} \le m \le -\dfrac{2}{9}$ thì hệ đã cho có nghiệm thỏa mãn $-\dfrac{1}{2} \le x \le 0 \le y \le 1$.

*Tuấn cảm ơn Nghĩa về lời giải thật hoàn hảo. Các bạn có đồng ý với suy nghĩ của Tuấn và Nghĩa không?*

*NGUYỄN VĂN XÁ (GV THPT Yên Phong Số 2, Bắc Ninh)*
