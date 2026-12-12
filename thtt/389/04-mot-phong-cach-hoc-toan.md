---
layout: thtt_article
title: "Một phong cách học Toán"
slug: "04-mot-phong-cach-hoc-toan"
section: "Dành cho Trung học cơ sở"
author: "Nguyễn Đức Tấn (TP. Hồ Chí Minh)"
issue: 389
month: "11"
year: 2009
magazine_pages: "5–6"
pages: "5–6"
lang: vi
permalink: /thtt/389/04-mot-phong-cach-hoc-toan/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/389/photos/banner-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho Trung học cơ sở">
</figure>

Có được lời giải của một bài toán khó, chúng ta chớ vội vàng thỏa mãn, mà hãy tiếp tục phân tích mối liên hệ giữa giả thiết và kết luận đã được vận dụng trong lập luận của lời giải bài toán. Xoay sở, tìm tòi nhiều khi lại giúp chúng ta có được một lời giải khác, lời giải hay hơn, ngắn gọn hơn. Từ đó giúp học toán hứng thú hơn và đạt được những thành công trong học toán. G. Polya (1887 – 1985), nhà toán học và là nhà sư phạm Hoa Kỳ, gốc Hungary đã khuyên rằng: *"Ngay khi lời giải mà ta tìm được đã là tốt rồi thì tìm được một lời giải khác vẫn có lợi. Thật là sung sướng khi kết quả tìm được xác nhận nhờ hai lí luận khác nhau. Có được một chứng cớ rồi, chúng ta còn muốn tìm thêm một chứng cớ nữa cũng như chúng ta muốn sờ vào một vật mà ta đã trông thấy."*

Chúng tôi cho rằng đây là một phong cách học tốt toán mà các bạn học sinh phải cần thường xuyên rèn luyện. Dưới đây là các thí dụ minh họa.

### Bài toán 1

*Giải phương trình*

$$x^4 + \sqrt{x^2 + 3} = 3 \qquad (1)$$

*(Đề thi chọn HSG Q1, TP. HCM 2005–2006)*

**Một số sách toán và đáp án cho lời giải như sau.**

Đặt $t = \sqrt{x^2 + 3}$ ($t > 0$). Suy ra $t^2 = x^2 + 3$.

Khi đó PT $(1)$ trở thành

$$\begin{aligned}
x^4 + t = t^2 - x^2 &\Leftrightarrow x^4 - t^2 + x^2 + t = 0 \\
&\Leftrightarrow (x^2 + t)(x^2 - t + 1) = 0 \\
&\Leftrightarrow \text{hoặc } x^2 + t = 0 \text{ (vô nghiệm) hoặc } x^2 - t + 1 = 0 \\
&\Leftrightarrow x^2 + 3 - t - 2 = 0 \\
&\Leftrightarrow t^2 - t - 2 = 0 \Leftrightarrow t = -1 \text{ (loại) hoặc } t = 2.
\end{aligned}$$

Vậy $t = 2$, ta có $\sqrt{x^2 + 3} = 2 \Leftrightarrow x^2 = 1 \Leftrightarrow x = \pm 1$.

Vậy PT $(1)$ có hai nghiệm $x = 1$ và $x = -1$. $\square$

Từ lời giải trên, với nhận xét rằng $x^4 \ge 0$, $x^2 \ge 0$ và $1 + \sqrt{1 + 3} = 3$, ta có **lời giải khác** như sau:

- Xét $x^2 > 1$, ta có $x^4 + \sqrt{x^2 + 3} > 1 + \sqrt{1 + 3} = 3$.
- Xét $x^2 < 1$, ta có $x^4 + \sqrt{x^2 + 3} < 1 + \sqrt{1 + 3} = 3$.
- Xét $x^2 = 1$, ta có $x^4 + \sqrt{x^2 + 3} = 3$ (đúng).

Từ đó suy ra PT $(1)$ có hai nghiệm là $1$ và $-1$. $\square$

### Bài toán 2

*Tìm tất cả các số nguyên $x$ thỏa mãn*

$$x^3 + 8 = 7\sqrt{8x + 1} \qquad (2)$$

*(Đề thi vào lớp 10 chuyên Toán trường THPT chuyên Lê Hồng Phong, TP. HCM 2001 – 2002).*

**Lời giải.** Điều kiện $8x + 1 \ge 0 \Leftrightarrow x \ge -\dfrac{1}{8}$.

Mà $x \in \mathbb{Z}$, do đó $x \ge 0$. Ta có

$$\begin{aligned}
(2) &\Leftrightarrow (x^3 + 8)^2 = 49(8x + 1) \\
&\Leftrightarrow x^6 + 16x^3 + 64 = 392x + 49 \\
&\Leftrightarrow x^6 + 16x^3 - 392x + 15 = 0 \\
&\Leftrightarrow (x - 3)(x^5 + 3x^4 + 9x^3 + 43x^2 + 129x - 5) = 0 \\
&\Leftrightarrow \text{hoặc } x = 3
\end{aligned}$$

hoặc $x^5 + 3x^4 + 9x^3 + 43x^2 + 129x - 5 = 0 \quad (3)$.

Dễ thấy $x = 0$ không là nghiệm của PT $(3)$, suy ra $x \ge 1$. Do đó Vế trái của $(3)$ lớn hơn $0$, hay PT $(3)$ không có nghiệm nguyên.

Vậy PT $(2)$ chỉ có một nghiệm nguyên $x = 3$. $\square$

**Cách khác.** Để ý rằng với $x \ge 5$ ta có

$$7\sqrt{8x + 1} < 7\sqrt{8x + x} = 21\sqrt{x} < 21x < x^3 < x^3 + 8.$$

Từ đó suy ra $x$ chỉ có thể là các giá trị nguyên $0;\; 1;\; 2;\; 3;\; 4$. Thử lại ta nhận được $x = 3$ thỏa mãn PT $(2)$. $\square$

### Bài toán 3

*Cho $a, b$ là hai số không âm. Chứng minh rằng*

$$3a^3 + 7b^3 \ge 9ab^2 \qquad (4)$$

**Một số sách toán về bất đẳng thức có lời giải như sau.**

- Khi $a = 0$ thì BĐT $(4)$ có dạng $7b^3 \ge 0$ (luôn đúng do $b \ge 0$).
- Khi $a > 0$, chia cả hai vế BĐT $(4)$ cho $a^3$ ta có

$$(4) \Leftrightarrow 3 + 7\left(\frac{b}{a}\right)^3 \ge 9\left(\frac{b}{a}\right)^2 \Leftrightarrow 7\left(\frac{b}{a}\right)^3 - 9\left(\frac{b}{a}\right)^2 + 3 \ge 0. \qquad (5)$$

Xét hàm số $f(x) = 7x^3 - 9x^2 + 3$, với $x \ge 0$. Ta có

$$\begin{aligned}
7f(x) &= 49x^3 - 63x^2 + 21 \\
&= (49x^3 - 84x^2 + 36x) + \left(21x^2 - 36x + \frac{108}{7}\right) + \frac{39}{7} \\
&= x(7x - 6)^2 + \frac{(7x - 18)^2}{7} + \frac{39}{7} > 0, \quad \text{với } \forall x \ge 0.
\end{aligned}$$

Vậy $f(x) > 0$, $\forall x \ge 0$, suy ra BĐT $(5)$ đúng, hay BĐT $(4)$ đúng.

Đẳng thức xảy ra khi và chỉ khi $a = b = 0$. $\square$

Việc chứng minh BĐT $(5)$ là không đơn giản. Tuy nhiên, bằng kĩ thuật "làm giảm" ta có được **lời giải mới** sau đây.

Vì $b \ge 0$ nên $3a^3 + 7b^3 \ge 3a^3 + 6b^3$.

Áp dụng BĐT Cauchy cho các số không âm ta có

$$3a^3 + 6b^3 = 3a^3 + 3b^3 + 3b^3 \ge 3\sqrt[3]{3a^3 \cdot 3b^3 \cdot 3b^3} = 9ab^2.$$

Vậy $3a^3 + 7b^3 \ge 9ab^2$.

Đẳng thức xảy ra khi và chỉ khi $a = b = 0$. $\square$

Các bạn hãy suy nghĩ xem, các bài toán trên còn lời giải nào khác nữa chăng?
