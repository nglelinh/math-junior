---
layout: thtt_article
title: "Sai lầm ở đâu? — Giải đáp số 514 & Tiếp tuyến phân biệt!"
slug: "16-sai-lam-o-dau"
section: "Sai lầm ở đâu?"
author: "KIHIVI & Nguyễn Lái (GV THPT chuyên Lương Văn Chánh, Tuy Hòa, Phú Yên)"
issue: 517
month: 7
year: 2020
magazine_pages: "47"
pages: "47"
lang: vi
permalink: /thtt/517/16-sai-lam-o-dau/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/517/photos/sec-sai-lam-o-dau.webp' | relative_url }}" alt="Chuyên mục Sai lầm ở đâu?">
</figure>

## Giải đáp: Lời giải rõ ràng! *(Đề đăng trên TH&TT số 514, tháng 3 năm 2020)*

**Phân tích sai lầm.** Bạn *Phương* đã mắc sai lầm khi không để ý tứ giác $ABCD$ là hình thang thì hai vectơ $\overrightarrow{DC}$ và $\overrightarrow{AB}$ phải cùng hướng.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/517/figures/16-hinh-thang-abcd.svg' | relative_url }}" alt="Hình thang ABCD với AB song song DC">
</figure>

Ta có $\overrightarrow{DC} = (-6; -4; 8) = -2\overrightarrow{AB}$. Suy ra vectơ $\overrightarrow{DC}$ và $\overrightarrow{AB}$ ngược hướng nên $ABCD$ không là hình thang. Vậy ta chọn đáp án $A$.

**Lời giải đúng.** Tứ giác $ABCD$ là hình thang $\Rightarrow AB \parallel CD$. Suy ra đường thẳng $CD$ đi qua điểm $C(2; 1; 4)$ và nhận vectơ $\overrightarrow{AB} = (3; 2; -4)$ làm vectơ chỉ phương. Phương trình đường thẳng $CD$ là:
$$\begin{cases} x = 2 + 3t \\ y = 1 + 2t \\ z = 4 - 4t \end{cases} \quad (t \in \mathbb{R}).$$

$D \in CD \Rightarrow D(2 + 3t;\; 1 + 2t;\; 4 - 4t)$.

$D \in (P) \Rightarrow -(2 + 3t) + 2(1 + 2t) + (4 - 4t) + 2 = 0 \Leftrightarrow t = 2 \Rightarrow D(8; 5; -4) \Rightarrow \overrightarrow{DC} = (-6; -4; 8) = -2\overrightarrow{AB}$.

Suy ra vectơ $\overrightarrow{DC}$ và $\overrightarrow{AB}$ ngược hướng nên $ABCD$ không là hình thang. Vậy ta chọn đáp án $A$.

*Nhận xét:* Chỉ có bạn Hoàng Bảo Minh Châu (11 Toán 1, THPT chuyên Quốc học Huế, Thừa Thiên Huế) phát hiện được sai lầm. — *KIHIVI.*

## Tiếp tuyến phân biệt!

Trong giờ kiểm tra toán của học sinh lớp 11 Toán, có câu hỏi như sau:

**Đề bài.** *Cho hàm số $y = -\frac{1}{3}x^4 + x^3 - x^2 - 1$ có đồ thị $(C)$. Tìm trên trục tung các điểm $M$, sao cho qua $M$ kẻ đến đồ thị $(C)$ có đủ $4$ tiếp tuyến phân biệt.*

**Lời giải.** Giả sử $M(0; b) \in Oy$, suy ra phương trình tiếp tuyến của $(C)$ qua $M$ có dạng $y = kx + b$ ($d$). Hoành độ tiếp điểm của $(C)$ và $(d)$ thỏa mãn hệ:
$$\begin{cases} -\dfrac{1}{3}x^4 + x^3 - x^2 - 1 = kx + b \\[6pt] -\dfrac{4}{3}x^3 + 3x^2 - 2x = k \end{cases}$$
$$\Rightarrow -\frac{1}{3}x^4 + x^3 - x^2 - 1 = -\frac{4}{3}x^4 + 3x^3 - 2x^2 + b \Rightarrow b = x^4 - 2x^3 + x^2 - 1 \quad (1).$$

Xét hàm số $f(x) = x^4 - 2x^3 + x^2 - 1$ liên tục trên $\mathbb{R}$ và $f'(x) = 4x^3 - 6x^2 + 2x$.

Cho $f'(x) = 0 \Leftrightarrow x = 0,\; x = \frac{1}{2},\; x = 1$. Ta có bảng biến thiên:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/517/figures/16-bbt-tiep-tuyen.svg' | relative_url }}" alt="Bảng biến thiên hàm số f(x) = x^4 - 2x^3 + x^2 - 1">
</figure>

Vậy để qua $M$ kẻ đến $(C)$ có $4$ tiếp tuyến phân biệt thì PT(1) có $4$ nghiệm phân biệt. Dựa vào BBT để PT(1) có $4$ nghiệm phân biệt thì $-1 < b < -\frac{15}{16}$.

Vậy trên trục tung ta có các điểm $M(0; b) \in Oy$ với $-1 < b < -\frac{15}{16}$ thì qua đó ta kẻ đến $(C)$ có $4$ tiếp tuyến phân biệt.

**Hầu hết, tất cả học sinh của lớp đều giải tương tự như trên, lời giải của các bạn có đúng không?**

— *Nguyễn Lái (GV THPT chuyên Lương Văn Chánh, Tuy Hòa, Phú Yên).*
