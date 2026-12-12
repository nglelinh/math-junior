---
layout: thtt_article
title: "Sai lầm ở đâu?: Phương trình tương đương!"
slug: 15-sai-lam-o-dau-phuong-trinh-tuong-duong
section: "Sai lầm ở đâu?"
author: "KIHIVI & Nguyễn Văn Xá"
issue: 495
month: "09"
year: 2018
magazine_pages: "47"
pages: [49]
lang: vi
permalink: /thtt/495/15-sai-lam-o-dau-phuong-trinh-tuong-duong/
---

<figure class="thtt-fig">
<img src="{{ '/public/thtt/495/photos/header-sai-lam-o-dau.webp' | relative_url }}" alt="Mục Sai lầm ở đâu?">
</figure>

## Giải đáp: Phần thưởng được hay không?
*(Đề đăng trên TH&TT số 491, tháng 5 năm 2018)*

**Phân tích.** Lời giải của bạn *Phương Thảo* sai ở lập luận *"Do $0 < x, y \le 1$ và $\dfrac{1}{x} + \dfrac{1}{y} = 3$, suy ra $y = \dfrac{x}{3x-1}$ với $\dfrac{1}{3} < x, y \le 1$"* dẫn đến kết luận $\dfrac{SB'}{SB} + \dfrac{SD'}{SD} \le \dfrac{3}{2}$ là sai. Bạn *Phương Thảo* mặc dù biết vai trò $x, y$ như nhau nhưng đã mắc hai lỗi sau:
1. Chỉ sử dụng điều kiện $x > 0, y > 0$ và $\dfrac{1}{x} + \dfrac{1}{y} = 3$, suy ra $x > \dfrac{1}{3}, y > \dfrac{1}{3}$, rồi kết hợp với điều kiện ban đầu của $x, y$ và kết luận $\dfrac{1}{3} < x, y \le 1$. Lỗi này là lỗi đánh giá không chặt.
2. Khi thử $x = \dfrac{2}{5} > \dfrac{1}{3}$ thì không kiểm tra điều kiện của $y$ (vì lúc này $y = 2$).

<figure class="thtt-fig">
<img src="{{ '/public/thtt/495/figures/hinh-29-sai-lam-hinh-chop.svg' | relative_url }}" alt="Hình chóp S.ABCD với mặt phẳng cắt các cạnh tại B', M, D'">
<figcaption>Hình vẽ lời giải đúng.</figcaption>
</figure>

**Lời giải đúng.** Làm như lời giải của bạn *Phương Thảo* đến $\dfrac{1}{x} + \dfrac{1}{y} = 3$. Từ $\dfrac{1}{x} + \dfrac{1}{y} = 3 \Rightarrow y = \dfrac{x}{3x-1}$, kết hợp với điều kiện $0 < x, y \le 1$ ta có $\dfrac{1}{2} \le x \le 1$. Tương tự, ta cũng có $\dfrac{1}{2} \le y \le 1$.

Với $\dfrac{1}{2} \le x \le 1$, ta suy ra $\dfrac{1}{2} \le 3x - 1 \le 2$. Đặt $t = 3x - 1$ thì $\dfrac{1}{2} \le t \le 2$. Khi đó:

$$\frac{SB'}{SB} + \frac{SD'}{SD} = x + y = x + \frac{x}{3x-1} = \frac{1}{3}\left(3x - 1 + \frac{1}{3x-1}\right) + \frac{2}{3} = \frac{1}{3}\left(t + \frac{1}{t}\right) + \frac{2}{3}.$$

Áp dụng BĐT Cauchy ta có $\dfrac{1}{3}\left(t + \dfrac{1}{t}\right) + \dfrac{2}{3} \ge \dfrac{1}{3}\cdot 2\sqrt{t\cdot\dfrac{1}{t}} + \dfrac{2}{3} = \dfrac{4}{3}$.

Do $\dfrac{1}{2} \le t \le 2$ nên $(2t-1)\left(\dfrac{1}{2} - \dfrac{1}{t}\right) \le 0 \Leftrightarrow t + \dfrac{1}{t} \le \dfrac{5}{2}$, suy ra $\dfrac{1}{3}\left(t + \dfrac{1}{t}\right) + \dfrac{2}{3} \le \dfrac{3}{2}$.

Vậy khẳng định $\dfrac{4}{3} \le \dfrac{SB'}{SB} + \dfrac{SD'}{SD} \le \dfrac{3}{2}$ là đúng.

*KIHIVI*

## Kỳ này: Phương trình tương đương!

Trong giờ bài tập, thầy giáo đưa ra bài tập sau đây:

*Tìm số thực $a$ để hai phương trình (ẩn $x$)*

$$x^2 - 3x - a - 2 = 0 \quad (1), \qquad x^2 + ax + 1 = 0 \quad (2)$$

*tương đương.*

Bạn *Hương* xung phong lên bảng trình bày lời giải.

**Lời giải của Hương như sau:** Hai phương trình $a_1x^2 + b_1x + c_1 = 0$ và $a_2x^2 + b_2x + c_2 = 0$ tương đương khi và chỉ khi hai bộ số $(a_1, b_1, c_1)$ và $(a_2, b_2, c_2)$ tỉ lệ. Do đó PT(1) tương đương với PT(2) khi và chỉ khi

$$\begin{cases} -3 = a \\ -a - 2 = 1 \end{cases} \Leftrightarrow a = -3.$$

Vậy $a = -3$ là giá trị cần tìm.

**Các bạn có đồng ý với kết quả này không?**

*Nguyễn Văn Xá (GV THPT Yên Phong số 2, Bắc Ninh)*
