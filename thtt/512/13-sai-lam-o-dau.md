---
layout: thtt_article
title: "Sai lầm ở đâu? – Giải đáp số 508 & Đúng hay sai?"
slug: 13-sai-lam-o-dau
section: "Sai lầm ở đâu?"
author: "KIHIVI & Nguyễn Văn Xá"
issue: 512
month: "02"
year: 2020
magazine_pages: "47"
pages: [49]
lang: vi
permalink: /thtt/512/13-sai-lam-o-dau/
---

<figure class="thtt-fig thtt-header">
<img src="{{ '/public/thtt/512/photos/header-sai-lam-o-dau.webp' | relative_url }}" alt="Chuyên mục Sai lầm ở đâu?">
</figure>

## Giải đáp: Sai ở đâu! (Đề đăng trên TH&TT số 508, tháng 10 năm 2019)

**Phân tích.** Ba lời giải trên đều sai, sai ở cách xác định loại phương trình: phương trình $(1)$ $(x - 2)^{x^2 + 3x} = 1$ không là phương trình mũ và cũng không là phương trình lũy thừa. Giải phương trình $(1)$ cần dựa trên định nghĩa lũy thừa:
- Nếu $n$ nguyên dương thì $a^n$ xác định với mọi $a$.
- Nếu $n = 0$ hoặc nguyên âm thì $a^n$ xác định khi $a \ne 0$, cụ thể $a^0 = 1, a^n = \dfrac{1}{a^{-n}}$.
- Nếu $n$ không là số nguyên thì $a^n$ xác định khi $a > 0$.
- Nếu $a = 1$ thì $a^\alpha = 1^\alpha = 1, \forall \alpha$.

**Lời giải đúng.**
- *TH1:* $x^2 + 3x$ là số nguyên lẻ. Ta có $(1) \Leftrightarrow x - 2 = 1 \Leftrightarrow x = 3$. Với $x = 3$, $x^2 + 3x = 18$ không là số nguyên lẻ. Vậy PT $(1)$ vô nghiệm trong trường hợp này.
- *TH2:* $x^2 + 3x$ là số nguyên chẵn. Khi đó:

$$(1) \Leftrightarrow \left[\begin{array}{l} x - 2 = \pm 1 \\ \begin{cases} x - 2 \ne 0 \\ x^2 + 3x = 0 \end{cases} \end{array}\right. \Leftrightarrow x \in \{3;\; 1;\; 0;\; -3\}.$$

Kiểm tra lại tất cả đều thỏa mãn $x^2 + 3x$ là số nguyên chẵn. Vậy trường hợp này PT $(1)$ có $4$ nghiệm.
- *TH3:* $x^2 + 3x$ không là số nguyên. Khi đó $(1) \Leftrightarrow x - 2 = 1$ hoặc ($0 < x - 2 \ne 1$ và $x^2 + 3x = 0$) $\Leftrightarrow x = 3$. Kiểm tra lại với $x = 3$ thì $x^2 + 3x = 18$ là số nguyên, loại.

**Kết luận.** PT $(1)$ có $4$ nghiệm. Chọn D. *(KIHIVI).*

---

## Đúng hay sai?

<figure class="thtt-fig thtt-portrait">
<img src="{{ '/public/thtt/512/photos/illus-dung-hay-sai.webp' | relative_url }}" alt="Minh họa mục Đúng hay sai?">
</figure>

**Bài toán.** *Cho $2$ số thực $x, y$ thỏa mãn $2x - y - 2 = 0$. Tìm giá trị nhỏ nhất của biểu thức:*

$$F = \sqrt{x^2 + y^2 + 2y + 1} + \sqrt{x^2 + y^2 - 6y + 9}.$$

*Sau đây là lời giải của bạn Toàn lớp 12A5:*

Từ $2x - y - 2 = 0$ suy ra $y = 2x - 2$. Do đó $F = \sqrt{x^2 + y^2 + 2y + 1} + \sqrt{x^2 + y^2 - 6y + 9} = |\vec{u}| + |\vec{v}|$ với $\vec{u} = (x; 2x - 1), \vec{v} = (x; 2x - 5)$. Áp dụng bất đẳng thức $|\vec{u}| + |\vec{v}| \ge |\vec{u} + \vec{v}|$ ta có:

$$F = |\vec{u}| + |\vec{v}| \ge |\vec{u} + \vec{v}| = \sqrt{20x^2 - 48x + 36} \ge \frac{6\sqrt{5}}{5}$$

(vì $20x^2 - 48x + 36 \ge \dfrac{36}{5}, \forall x \in \mathbb{R}$, đẳng thức xảy ra khi $x = \dfrac{6}{5}$). Vậy $\min F = \dfrac{36}{5}$, đạt được khi $x = \dfrac{6}{5}, y = 2x - 2 = \dfrac{2}{5}$.

*Em hãy cho biết lời giải của bạn Toàn đúng hay sai, nếu sai thì lời giải của em thế nào!*

*(Nguyễn Văn Xá – GV THPT Yên Phong số 2, Bắc Ninh)*
