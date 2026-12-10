---
layout: thtt_article
title: "Sai lầm ở đâu? — Giải đáp: Đường tiệm cận! & Lời giải rõ ràng!"
slug: 13-sai-lam-o-dau-loi-giai-ro-rang
section: "Sai lầm ở đâu?"
author: "KIHIVI & Thân Văn Dự"
issue: 513
month: 3
year: 2020
magazine_pages: "47"
lang: vi
permalink: /thtt/513/13-sai-lam-o-dau-loi-giai-ro-rang/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/513/photos/sec-sai-lam.webp' | relative_url }}" alt="Minh họa chuyên mục Sai lầm ở đâu?">
  <figcaption>Chuyên mục Sai lầm ở đâu? — Số 513 (3/2020)</figcaption>
</figure>

## Giải đáp: Đường tiệm cận! *(Đề đăng THTT số 509, tháng 11/2019)*

**Phân tích sai lầm.** Bạn Ngọc Anh đã nhầm khi khẳng định số tiệm cận đứng (TCĐ) của đồ thị $y = \dfrac{mx^3 - 2}{x^3 - 3x + 2}$ bằng số nghiệm $x_0$ của mẫu $x^3 - 3x + 2 = 0$ nhưng không là nghiệm của tử $mx^3 - 2 = 0$ (bỏ sót khả năng $x_0$ là nghiệm bội hai của mẫu và nghiệm đơn của tử).

**Lời giải đúng.** Mẫu số $x^3 - 3x + 2 = (x-1)^2(x+2) = 0$ có hai nghiệm $x = 1$ và $x = -2$.
- **Trường hợp $m \ne 2$ và $m \ne -\dfrac{1}{4}$:** Cả $1$ và $-2$ đều không là nghiệm của tử thức, nên đồ thị có hai TCĐ là $x = 1$ và $x = -2$.
- **Trường hợp $m = 2$:** Ta có $y = \dfrac{2(x-1)(x^2+x+1)}{(x-1)^2(x+2)} = \dfrac{2(x^2+x+1)}{(x-1)(x+2)}$. Khi $x \to 1^{\pm}$ giới hạn là $\pm\infty$, khi $x \to -2^{\pm}$ giới hạn là $\mp\infty$, nên đồ thị vẫn có **hai** TCĐ là $x = 1$ và $x = -2$.
- **Trường hợp $m = -\dfrac{1}{4}$:** Ta có $y = \dfrac{-\frac{1}{4}(x+2)(x^2-2x+4)}{(x-1)^2(x+2)} = \dfrac{-\frac{1}{4}(x^2-2x+4)}{(x-1)^2}$. Khi $x \to -2$ giới hạn hữu hạn bằng $-\dfrac{1}{3}$ (không là TCĐ), còn khi $x \to 1^{\pm}$ giới hạn là $-\infty$, nên đồ thị chỉ có một TCĐ $x = 1$.

Vậy đồ thị hàm số có hai đường tiệm cận đứng khi và chỉ khi $m \ne -\dfrac{1}{4}$.

*Nhận xét (KIHIVI):* Kỳ này chưa có bạn đọc phát hiện ra sai lầm trên.

## Đề kỳ này: Lời giải rõ ràng!

Trong giờ ôn tập lớp 12A1, thầy giáo nêu bài toán:

> Trong không gian $Oxyz$, cho $A(1; -2; 3)$, $B(4; 0; -1)$, $C(2; 1; 4)$ và mặt phẳng $(P): -x + 2y + z + 2 = 0$. Hỏi có bao nhiêu điểm $D \in (P)$ để tứ giác $ABCD$ là hình thang đáy $CD$?
> **A.** $0$ &emsp; **B.** $1$ &emsp; **C.** $2$ &emsp; **D.** Vô số

Bạn Phương lên bảng giải như sau:
Vì $ABCD$ là hình thang đáy $CD$ nên $AB \parallel CD$. Đường thẳng $CD$ qua $C(2; 1; 4)$ nhận $\overrightarrow{AB} = (3; 2; -4)$ làm vectơ chỉ phương, có phương trình tham số $x = 2 + 3t$, $y = 1 + 2t$, $z = 4 - 4t$ ($t \in \mathbb{R}$). Do $D \in (P)$ nên
$$-(2 + 3t) + 2(1 + 2t) + (4 - 4t) + 2 = 0 \iff t = 2 \implies D(8; 5; -4).$$
Vậy có $1$ điểm $D$ thỏa mãn, chọn đáp án **B**.

*Câu hỏi dành cho bạn đọc:* Lời giải tưởng chừng rất rõ ràng trên đã đúng chưa? Nếu sai, hãy chỉ ra chỗ sai và trình bày lời giải đúng.
*(Thân Văn Dự — GV THPT Lạng Giang số 1, Bắc Giang)*
