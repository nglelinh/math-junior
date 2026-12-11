---
layout: thtt_article
title: "Sai lầm ở đâu?: Kết quả «Bài toán họ đường thẳng cắt đoạn thẳng» — Tìm tập hợp điểm"
slug: "13-sai-lam-o-dau"
section: "Sai lầm ở đâu?"
author: "Ngọc Hiển – Nguyễn Phúc"
issue: 315
month: "09"
year: 2003
magazine_pages: "tr. 22"
pages: "tr. 22"
lang: vi
permalink: /thtt/315/13-sai-lam-o-dau/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/315/photos/banner-sai-lam-o-dau.webp' | relative_url }}" alt="Tiêu mục Sai lầm ở đâu?">
</figure>

## Kết quả: Bài toán họ đường thẳng cắt đoạn thẳng

Kết luận cuối cùng của lời giải bài toán là không chính xác. Nguyên nhân dẫn đến sai lầm của lời giải là với ĐK: $f(x_A, y_A) \cdot f(x_B, y_B) \le 0$ chỉ mới khẳng định được $(D_m)$ không song song với $AB$. Vẫn có thể xảy ra khả năng: $f(x_A, y_A) = f(x_B, y_B) = 0$ (lúc đó $(D_m)$ chứa đoạn thẳng $AB$ đó). Các bạn cũng dễ nhận thấy rằng với $m = 4$ thì $A(-1, 3)$ và $B(1, -5)$ đều thuộc đường thẳng $(D_4): 4x + y + 1 = 0$, nghĩa là $m = 4$ không thỏa mãn điều kiện đề bài. Một lời giải đúng cho bài này là:

Để $(D_m)$ cắt đoạn $AB$ thì phải có
$$\begin{cases} f(x_A, y_A) \cdot f(x_B, y_B) \le 0 \\ f^2(x_A, y_A) + f^2(x_B, y_B) \ne 0 \end{cases} \Leftrightarrow m \ne 4.$$

*Các bạn sau có lời phân tích sai lầm tốt hơn cả:* Phạm Thế Thịnh (12A1, THPT Kinh Môn, Hải Dương); Trần Văn Giáp (11B2, THPT Hoằng Hóa 4, Thanh Hóa), Trần Văn Thiện (11C5, THPT Như Thanh, Thanh Hóa); Nguyễn Trung Hải, Nguyễn Văn Thư (11/1, THPT Sào Nam, Duy Xuyên, Quảng Nam).

*NGỌC HIỂN*

## Tìm tập hợp điểm

Có một bài toán với nội dung như sau:

*Cho họ đường tròn $C_\alpha \ (\alpha \in [0, \pi])$ có PT:*
$$x^2 + y^2 - 2(\cos\alpha - 1)x - 2y\sin\alpha + 3 = 0.$$
*Hãy tìm tập hợp tâm các đường tròn thuộc họ $C_\alpha$?*

Một học sinh đưa ra lời giải: Gọi $I(x_I, y_I)$ là tâm một đường tròn nào đó thuộc họ $C_\alpha$. PT của $C_\alpha$ được viết lại dưới dạng
$$[x - (\cos\alpha - 1)]^2 + (y - \sin\alpha)^2 = -2\cos\alpha - 1.$$
Từ đó:
$$\begin{cases} x_I = \cos\alpha - 1 & (1) \\ y_I = \sin\alpha & (2) \end{cases}$$
Từ $(1), (2)$ suy ra $(x_I + 1)^2 + y_I^2 = \cos^2\alpha + \sin^2\alpha = 1$. Vậy tập hợp tâm các đường tròn $C_\alpha$ là đường tròn có PT $(x + 1)^2 + y^2 = 1$.

Học sinh đó kêu lên Ơ-rê-ka! (tìm ra rồi!). Bạn có tìm ra đúng như thế không?

*NGUYỄN PHÚC (Hà Nội)*
