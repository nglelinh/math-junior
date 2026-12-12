---
layout: thtt_article
title: "Giải đáp «Kết quả đã đúng chưa?» (Số 459) & Lập phương trình mặt phẳng"
slug: "14-sai-lam-o-dau-lap-phuong-trinh-mat-phang"
section: "Sai lầm ở đâu?"
author: "Kihivi, Thân Văn Dự (GV THPT Lạng Giang Số 1, Bắc Giang)"
issue: 463
month: "01"
year: 2016
magazine_pages: "39"
pages: "39"
lang: vi
permalink: /thtt/463/14-sai-lam-o-dau-lap-phuong-trinh-mat-phang/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/463/photos/header-sailamodau.webp' | relative_url }}" alt="Sai lầm ở đâu?">
</figure>

## Giải đáp: Kết quả đã đúng chưa? *(Đề đăng trên TH&amp;TT số 459, tháng 9 năm 2015)*

Bài làm của bạn học sinh đó bị sai vì đánh giá sai cận dưới của $xy$, tức không tìm được dấu bằng xảy ra của $x, y$, dẫn đến tìm GTLN–GTNN của hàm $f(t)$ trên đoạn $[-1; 1]$ là không chính xác.

**Lời giải đúng:** Ta có:
- $x^2 + y^2 - xy \ge 2xy - xy \Leftrightarrow 1 \ge xy$
- $1 = (x + y)^2 - 3xy \Rightarrow -3xy \le 1 \Leftrightarrow xy \ge -\dfrac{1}{3}$

Xét hàm $f(t) = -2t^2 + 2t + 1$, $t = xy \in \left[-\dfrac{1}{3}; 1\right]$. Suy ra:

$$\max A = \max_{t \in \left[-\frac{1}{3}; 1\right]} f(t) = f\left(\frac{1}{2}\right) = \frac{3}{2}$$

khi

$$\begin{cases} xy = \dfrac{1}{2} \\ x^2 + y^2 - xy = 1 \end{cases} \Leftrightarrow \left[\begin{aligned} x &= \frac{\sqrt{5} \pm 1}{2\sqrt{2}},\; y = \frac{\sqrt{5} \mp 1}{2\sqrt{2}} \\ x &= -\frac{\sqrt{5} \pm 1}{2\sqrt{2}},\; y = -\frac{\sqrt{5} \mp 1}{2\sqrt{2}}, \end{aligned}\right.$$

$$\min A = \min_{t \in \left[-\frac{1}{3}; 1\right]} f(t) = f\left(-\frac{1}{3}\right) = \frac{1}{9}$$

khi

$$\begin{cases} xy = -\dfrac{1}{3} \\ x^2 + y^2 - xy = 1 \end{cases} \Leftrightarrow \left[\begin{aligned} x &= \frac{\sqrt{3}}{3},\; y = -\frac{\sqrt{3}}{3} \\ x &= -\frac{\sqrt{3}}{3},\; y = \frac{\sqrt{3}}{3}. \end{aligned}\right.$$

*Nhận xét.* Các bài gửi về đều phát hiện được sai lầm và đưa ra lời giải đúng. *(Nhiều bạn ở Nam Định, Hà Nội, Hưng Yên, Bắc Ninh, Thanh Hóa, Cần Thơ, Bến Tre có lời giải ngắn gọn).* — **Kihivi**

## Lập phương trình mặt phẳng

Trong giờ bài tập toán, thầy giáo đưa ra bài toán như sau:

**Đề bài.** *Trong không gian $Oxyz$ cho ba điểm $A(1; 4; 2)$, $B(-1; 6; 6)$, $M(4; 1; -1)$. Viết phương trình mặt phẳng $(P)$ đi qua $A, B$ sao cho khoảng cách từ $M$ đến mặt phẳng $(P)$ là lớn nhất.*

Sau một hồi suy nghĩ bạn Ngọc đã đưa ra lời giải bài toán như sau:

**Lời giải (của bạn Ngọc).**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/463/figures/sai-lam-lap-pt-mat-phang.svg' | relative_url }}" alt="Hình vẽ minh họa bài toán lập phương trình mặt phẳng">
</figure>

$MA = 3\sqrt{3},\; MB = 3\sqrt{11} \Rightarrow MB > MA$. Gọi $H$ là hình chiếu vuông góc của $M$ trên $(P)$.

- Nếu $H$ trùng $B$ thì ta có $d(M, (P)) = MH = MB = 3\sqrt{11}$ $(1)$.
- Nếu $H$ không trùng $B$ thì $\triangle MHB$ vuông tại $H$ và ta có $d(M, (P)) = MH < MB$ $(2)$.

Từ $(1)$ và $(2)$ suy ra $d(M, (P))$ lớn nhất khi và chỉ khi $H$ trùng với $B$ hay mặt phẳng $(P)$ vuông góc với đường thẳng $MB$ tại $B \Rightarrow (P)$ đi qua $B(-1; 6; 6)$ và nhận $\overrightarrow{MB} = (-5; 5; 7)$ là vector pháp tuyến. Vậy phương trình tổng quát của mặt phẳng $(P)$ là:

$$-5x + 5y + 7z - 77 = 0.$$

*Theo bạn lời giải của bạn Ngọc có đúng không? Nếu không thì bạn sẽ giải bài toán trên như thế nào?*

— **Thân Văn Dự** *(GV THPT Lạng Giang Số 1, Bắc Giang)*
