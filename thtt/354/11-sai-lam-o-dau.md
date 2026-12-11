---
layout: thtt_article
title: "Giải đáp bài «Lời giải một phương trình vô tỉ» & Đề mới «Giá trị nhỏ nhất, \"Quá nhỏ\"?»"
slug: "11-sai-lam-o-dau"
section: "Sai lầm ở đâu?"
author: "Ngọc Hiển, Nguyễn Thanh Hải"
issue: 354
month: "12"
year: 2006
magazine_pages: "29"
pages: "29"
lang: vi
permalink: /thtt/354/11-sai-lam-o-dau/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/354/photos/banner-sai-lam-o-dau.webp' | relative_url }}" alt="Chuyên mục Sai lầm ở đâu?">
</figure>

## Giải đáp bài: Lời giải một phương trình vô tỉ

*(Đề đăng trên THTT số 347, tháng 5.2006)*

Ta thấy khi thay $x = -1$ vào phương trình đã cho thì vế trái khác vế phải, chứng tỏ $x = -1$ không phải là nghiệm. Nguyên nhân sai lầm nằm ở khâu xét điều kiện xảy ra dấu đẳng thức của bất đẳng thức:

$$\sqrt{a^2 + b^2} + \sqrt{c^2 + d^2} \ge \sqrt{(a + c)^2 + (b + d)^2}. \qquad (1)$$

Thật thế, $(1) \iff \sqrt{(a^2 + b^2)(c^2 + d^2)} \ge ac + bd$ (2). Theo BĐT Bunhiacovski thì $\sqrt{(a^2 + b^2)(c^2 + d^2)} \ge |ac + bd| \ge ac + bd$. Đẳng thức xảy ra khi và chỉ khi:

$$\begin{cases} ad = bc \\ ac + bd \ge 0. \end{cases} \qquad (3)$$

*(Bản in ghi nhầm $ac = bd$ ở (3), đúng theo điều kiện Bunhiacovski cho $(a,b)$ và $(c,d)$ là $ad = bc$ và $ac + bd \ge 0$.)* Việc xét thiếu điều kiện cùng dấu (và sai điều kiện tỉ lệ) đã dẫn đến kết luận sai $x = -1$ là nghiệm duy nhất.

**Giải lại bài toán:** Áp dụng BĐT (1) đi đến $f(x) \ge \sqrt{2(x^2 + 9)}$ (4). Đẳng thức ở (4) xảy ra khi và chỉ khi:

$$\begin{cases} 2(x - 1) = x(3 - x) \\ 2 = (x + 2)(1 - x) \\ (x - 1)(3 - x) + 2x \ge 0 \\ 2(1 - x) + x + 2 \ge 0. \end{cases}$$

Dễ thấy hệ này vô nghiệm, nên phương trình đã cho vô nghiệm.

**Các bạn có đáp án đúng, lời bình hay:** Đặng Anh Tuấn (ĐHSP Hà Nội), Lê Thị Nguyệt (Hưng Yên), Trịnh Thị Hằng (Hải Dương), Nguyễn Thanh Long (Hà Tĩnh), Đinh Ngọc Thái (Bà Rịa – Vũng Tàu).

*— Ngọc Hiển*

## Đề mới: Giá trị nhỏ nhất, "Quá nhỏ"?

**Bài toán.** *Tìm giá trị nhỏ nhất của biểu thức $A = 2a + 3b$, với $a, b$ là các số thực thỏa mãn điều kiện $2a^2 + 3b^2 \le 5$.*

**Lời giải.** Đặt $B = 2a^2 + 3b^2$ thì $B \le 5$. Xét:

$$A + B = 2a + 3b + 2a^2 + 3b^2 = 2(a^2 + a) + 3(b^2 + b) = 2\left(a + \frac{1}{2}\right)^2 + 3\left(b + \frac{1}{2}\right)^2 - \frac{5}{4} \ge -\frac{5}{4}. \qquad (1)$$

Ta lại có $B \le 5$ nên $-B \ge -5$ (2). Từ (1) và (2) ta có $A \ge -\dfrac{25}{4}$.

Vậy giá trị nhỏ nhất của $A$ là $-\dfrac{25}{4}$ đạt được khi $a = b = -\dfrac{1}{2}$.

*Theo các bạn $-\dfrac{25}{4}$ có phải giá trị nhỏ nhất của $A$ không? Kết quả của bạn như thế nào?*

*— Nguyễn Thanh Hải (GV THCS Nam Cường, Nam Trực, Nam Định)*
