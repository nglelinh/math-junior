---
layout: thtt_article
title: "Giải đáp «Lập phương trình mặt phẳng» (Số 463) & Sai ở đâu?"
slug: 15-sai-lam-o-dau-lap-phuong-trinh-mat-phang
section: "Sai lầm ở đâu?"
author: "Kihivi, Võ Trọng Trí (GV THPT Anh Sơn 1, Nghệ An)"
issue: 467
month: "05"
year: 2016
magazine_pages: "39"
pages: [41]
lang: vi
permalink: /thtt/467/15-sai-lam-o-dau-lap-phuong-trinh-mat-phang/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/467/photos/header-sai-lam-o-dau.webp' | relative_url }}" alt="Chuyên mục Sai lầm ở đâu?">
</figure>

## Giải đáp: Lập phương trình mặt phẳng

*(Đề đăng trên TH&TT số 463, tháng 1 năm 2016)*

**Phân tích sai lầm:** Ta có $-5 \cdot 1 + 5 \cdot 4 + 7 \cdot 2 - 77 = -48 \ne 0$ nên $A(1; 4; 2)$ không thuộc mặt phẳng $(P): -5x + 5y + 7z - 77 = 0$. Vậy kết quả của bạn Ngọc là sai. Cách lập luận của bạn Ngọc chỉ đúng khi $MB \perp AB$ vì $MB \perp (P)$ mà $AB \subset (P) \Rightarrow MB \perp AB$. Điều này không đúng vì $\overrightarrow{MB} \cdot \overrightarrow{AB} \ne 0$.

**Lời giải đúng:**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/467/figures/sai-lam-mat-phang.svg' | relative_url }}" alt="Hình vẽ minh họa khoảng cách từ M đến mặt phẳng (P) chứa AB">
  <figcaption>Hình minh họa</figcaption>
</figure>

Gọi $H'$ là hình chiếu vuông góc của $M$ trên đường thẳng $AB$. Ta có $\overrightarrow{AB} = (-2; 2; 4)$, $H'(x; y; z) \in AB$

$$\Rightarrow \overrightarrow{AH'} = t \cdot \overrightarrow{AB} \ (t \in \mathbb{R}) \Rightarrow \begin{cases} x - 1 = -2t \\ y - 4 = 2t \\ z - 2 = 4t \end{cases} \Leftrightarrow \begin{cases} x = 1 - 2t \\ y = 4 + 2t \\ z = 2 + 4t \end{cases} \Rightarrow H'(1 - 2t; 4 + 2t; 2 + 4t)$$

$$\Rightarrow \overrightarrow{MH'} = (-2t - 3; 2t + 3; 4t + 3).$$

$H'$ là hình chiếu vuông góc của $M$ trên đường thẳng $AB$ nên $\overrightarrow{MH'} \perp \overrightarrow{AB} \Leftrightarrow \overrightarrow{MH'} \cdot \overrightarrow{AB} = 0 \Leftrightarrow 24t + 24 = 0 \Leftrightarrow t = -1 \Rightarrow H'(3; 2; -2)$. Gọi $H$ là hình chiếu vuông góc của $M$ lên mặt phẳng $(P)$.
- Nếu $H$ trùng với $H' \Rightarrow d(M, (P)) = MH' = \sqrt{3}$.
- Nếu $H$ không trùng $H' \Rightarrow \triangle MHH'$ vuông tại $H \Rightarrow d(M, (P)) = MH < MH'$.

Do đó $d(M, (P))$ lớn nhất bằng $MH' = \sqrt{3}$. Khi đó $(P)$ đi qua $H'(3; 2; -2)$ và nhận $\overrightarrow{MH'} = (-1; 1; -1)$ làm vectơ pháp tuyến. Suy ra phương trình tổng quát của $(P)$ là: $-x + y - z - 1 = 0$.

*Nhận xét (Kihivi):* Các bạn tham gia bài này đều phát hiện đúng sai lầm và đưa ra lời giải đúng (tiêu biểu là các bạn ở Hưng Yên và Bến Tre).

---

## Sai ở đâu?

Trong giờ bài tập toán, thầy giáo đưa ra bài toán:

**Đề bài:** Trong khai triển $P(x) = (2x^2 + 1)^6(x + 1)^n$ ($n \in \mathbb{N}^*$) thành đa thức, hệ số của $x^3$ bằng $12$. Tìm $n$?

Một bạn đã giải bài toán này như sau:

**Lời giải.** Ta có

$$P(x) = (2x^2 + 1)^6(x + 1)^n = \left(C_6^0 + C_6^1 \cdot 2x^2 + C_6^2 \cdot 4x^4 + \dots + C_6^6 \cdot 2^6 x^{12}\right)\left(C_n^0 + C_n^1 x + C_n^2 x^2 + C_n^3 x^3 + \dots + C_n^n x^n\right).$$

Hệ số của $x^3$ trong khai triển là: $C_6^0 \cdot C_n^3 + C_6^1 \cdot 2 \cdot C_n^1$. Theo bài ra ta có:

$$C_6^0 \cdot C_n^3 + C_6^1 \cdot 2 \cdot C_n^1 = 12 \Leftrightarrow \frac{n(n - 1)(n - 2)}{6} + 12n = 12 \Leftrightarrow (n - 1)(n^2 - 2n + 72) = 0 \Leftrightarrow n = 1.$$

Vậy đáp số bài toán là $n = 1$.

*Theo bạn lời giải trên có đúng không? Nếu không thì bạn sẽ giải bài toán trên như thế nào?*

*Võ Trọng Trí (GV THPT Anh Sơn 1, Nghệ An)*
