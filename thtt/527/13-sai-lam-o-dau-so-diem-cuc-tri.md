---
layout: thtt_article
title: "Sai lầm ở đâu? — Giải đáp số 520 & Số điểm cực trị của hàm f(|x|)!"
slug: "13-sai-lam-o-dau-so-diem-cuc-tri"
section: "Sai lầm ở đâu?"
author: "KIHIVI & Nguyễn Văn Xá"
issue: 527
month: 5
year: 2021
magazine_pages: "47"
pages: "47"
lang: vi
permalink: /thtt/527/13-sai-lam-o-dau-so-diem-cuc-tri/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/527/photos/sec-sai-lam.webp' | relative_url }}" alt="Chuyên mục Sai lầm ở đâu?">
</figure>

## Giải đáp: Lời giải đã chính xác chưa?

*(Đề đăng trên TH&TT số 520, tháng 10 năm 2020)*

**Phân tích sai lầm.**
1) Bạn học sinh đã hiểu nhầm giả thiết đã cho của bài toán: bài toán đã cho $f(x)$ đạt cực tiểu tại $x = 0$ nhưng trong lời giải của bạn $f(x)$ đạt cực đại tại $x = 0$.
2) Ngay trong trường hợp nếu bài toán cho $f(x)$ đạt cực đại tại $x = 0$ thì cách giải của bạn học sinh đó cũng không đúng vì đã nhầm lẫn về điều kiện cần và điều kiện đủ để hàm số đạt cực trị.

Để bài toán hay hơn và để dễ nhìn thấy sai lầm trong lời giải của bạn học sinh đó, ta giả thiết yêu cầu của bài toán là: *Tìm giá trị của $m$ để hàm số*
$$f(x) = -x^4 + (m^2 - 4)x^2 + (m + 2)x - 3m + 5$$
*đạt cực đại tại $x = 0$.*

**Lời giải đúng.** Tập xác định $D = \mathbb{R}$. Ta có: $f'(x) = -4x^3 + 2(m^2 - 4)x + m + 2$.
- *Điều kiện cần.* Giả sử hàm số $f(x)$ đạt cực đại tại $x = 0$. Khi đó: $f'(0) = 0 \Leftrightarrow m = -2$.
- *Điều kiện đủ.* Với $m = -2$ ta có: $f(x) = -x^4 + 11$, $f'(x) = -4x^3 = 0 \Leftrightarrow x = 0$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/527/figures/fig-13-1.svg' | relative_url }}" alt="Bảng xét dấu và bảng biến thiên của f(x) = -x^4 + 11">
  <figcaption>Bảng xét dấu của $f'(x)$ và chiều biến thiên của $f(x)$</figcaption>
</figure>

Do khi qua $x = 0$, $f'(x)$ đổi dấu từ $+$ sang $-$ nên $x = 0$ là điểm cực đại của hàm số. Vậy $m = -2$.

*Nhận xét.*
1) Lời giải trên đã sử dụng quy tắc 1. Một số bạn đã phát hiện được sai lầm của bạn học sinh đó là nhầm giả thiết cực tiểu thành cực đại, nhưng lời giải vẫn không đúng vì $f''(0)$ có chứa tham số nên nếu với giá trị của tham số làm $f''(0) = 0$ thì cần quay về quy tắc 1 để xét cực trị; nếu không sẽ mắc sai lầm cho rằng $\begin{cases} f'(0) = 0 \\ f''(0) < 0 \end{cases} \Leftrightarrow \begin{cases} m = -2 \\ -2 < m < 2 \end{cases} \Leftrightarrow m \in \varnothing$, bỏ sót $m = -2$.
2) Tuyên dương hai bạn đã phát hiện được sai lầm và đưa ra lời giải đúng: Nguyễn Vĩnh Trí (Thừa Thiên Huế) và Nguyễn Huy Hoàng (Bình Định).

*KIHIVI*

## Đề bài mới: Số điểm cực trị của hàm $f(\lvert x \rvert)$!

Trong giờ Toán thầy giáo ra đề bài như sau:

**Bài toán.** *Cho hàm số $f(x)$ có đạo hàm*
$$f'(x) = (x + 1)^4(x - 2)^5(x + 3)^3,\quad \forall x \in \mathbb{R}.$$
*Số điểm cực trị của hàm số $f(\lvert x \rvert)$ là:*

- **A.** $5$
- **B.** $3$
- **C.** $1$
- **D.** $2$

Sau đây là lời giải của bạn *Ánh*:

Đạo hàm của hàm số $f(\lvert x \rvert)$ là:
$$f'(\lvert x \rvert) = (\lvert x \rvert + 1)^4(\lvert x \rvert - 2)^5(\lvert x \rvert + 3)^3,\quad \forall x \in \mathbb{R}.$$
Ta có: $f'(\lvert x \rvert) = 0 \Leftrightarrow \lvert x \rvert = 2 \Leftrightarrow x = \pm 2$, và $f'(\lvert x \rvert)$ đổi dấu mỗi khi $x$ đi qua các giá trị $x = 2$ và $x = -2$. Vậy $f(\lvert x \rvert)$ có $2$ điểm cực trị. Chọn đáp án D.

*Theo em, lời giải của bạn Ánh có đúng không. Nếu không, lời giải của em thế nào!*

*NGUYỄN VĂN XÁ (GV THPT Yên Phong số 2, Bắc Ninh)*
