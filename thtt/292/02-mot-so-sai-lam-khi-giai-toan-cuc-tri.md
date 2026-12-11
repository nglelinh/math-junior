---
layout: thtt_article
title: "Một số sai lầm khi giải toán cực trị"
slug: "02-mot-so-sai-lam-khi-giai-toan-cuc-tri"
section: "Dành cho Trung học cơ sở"
author: "Nguyễn Văn Hiến (GV THCS Quỳnh Châu, Quỳnh Phụ, Thái Bình)"
issue: 292
month: "10"
year: 2001
magazine_pages: "2–3"
pages: "2–3"
lang: vi
permalink: /thtt/292/02-mot-so-sai-lam-khi-giai-toan-cuc-tri/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/292/photos/banner-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho các bạn Trung học cơ sở">
</figure>

Giải bài toán tìm cực trị thường đưa về việc tìm giá trị lớn nhất hoặc nhỏ nhất của một biểu thức đại số, trong đó biến số lấy giá trị trong một tập hợp xác định. Dạng toán này rất hấp dẫn nhưng tương đối khó về cả việc tìm giá trị lớn nhất (GTLN) hoặc giá trị nhỏ nhất (GTNN) và cả về phương pháp giải. Bài viết này xin nêu ra một số sai lầm khi tìm GTLN, GTNN của một biểu thức $f(x)$ (với kiến thức toán ở trường THCS) bằng cách biến đổi đại số biểu thức để đưa về các dạng sau:

- **Dạng 1.** a) Tìm GTLN: $f(x) \le g(x) \le a$. b) Tìm GTNN: $f(x) \ge g(x) \ge a$.
- **Dạng 2.** a) Tìm GTLN: $f(x) = h(x) + g(x)$ với $h(x) \le 0$ rồi xét $g(x) \le a$. b) Tìm GTNN: $f(x) = h(x) + g(x)$ với $h(x) \ge 0$ rồi xét $g(x) \ge a$, trong đó $a$ là hằng số.

Làm tương tự đối với trường hợp có hai biến số trở lên.

### Bài toán 1

*Tìm giá trị lớn nhất của biểu thức*
$$f(x) = \frac{x}{2} + \sqrt{1 - x - 2x^2}.$$

**Lời giải 1.** Biểu thức $f(x)$ có nghĩa khi
$$1 - x - 2x^2 \ge 0 \iff (x + 1)(1 - 2x) \ge 0 \iff -1 \le x \le \frac{1}{2}. \qquad (1)$$
Áp dụng bất đẳng thức (BĐT) Bunhiacôpxki ta có:
$$f(x) = \frac{1}{2}x + 1 \cdot \sqrt{1 - x - 2x^2} \le \sqrt{\frac{1}{4} + 1} \cdot \sqrt{x^2 + (1 - x - 2x^2)} = \sqrt{\frac{5}{4}} \cdot \sqrt{-\left(x + \frac{1}{2}\right)^2 + \frac{5}{4}}. \qquad (2)$$
Từ đó kết luận rằng khi $x = -\dfrac{1}{2}$ thỏa mãn $(2)$ và $(1)$ thì biểu thức $f(x)$ đạt GTLN là $\dfrac{5}{4}$.

*Nhận xét.* Gọi biểu thức cuối cùng của $(2)$ là $g(x)$ thì khi $x = -\dfrac{1}{2}$ có $g\left(-\dfrac{1}{2}\right) = \dfrac{5}{4}$, nhưng $f\left(-\dfrac{1}{2}\right) = -\dfrac{1}{4} + \sqrt{1} = \dfrac{3}{4} < g\left(-\dfrac{1}{2}\right) = \dfrac{5}{4}$. Sở dĩ có điều này vì dấu bằng ở BĐT Bunhiacôpxki xảy ra khi $\sqrt{1 - x - 2x^2} = 2x$. Giải phương trình này với $x \ge 0$ được $1 - x - 2x^2 = 4x^2 \iff 6x^2 + x - 1 = 0$, có $2$ nghiệm $x_1 = -\dfrac{1}{2}$ (loại) và $x_2 = \dfrac{1}{3}$, còn $f\left(\dfrac{1}{3}\right) = \dfrac{5}{6} < \dfrac{5}{4}$. Vậy theo cách trên không tìm được GTLN của $f(x)$.

**Lời giải 2.** Áp dụng BĐT Côsi ta được:
$$f(x) = \frac{x}{2} + \sqrt{1(1 - x - 2x^2)} \le \frac{x}{2} + \frac{1 + (1 - x - 2x^2)}{2} = 1 - x^2 \le 1. \qquad (3)$$
Từ đó kết luận rằng khi $x = 0$ thỏa mãn $(3)$ và $(1)$ thì biểu thức $f(x)$ đạt GTLN là $1$.

*Nhận xét.* Trong $(3)$ đặt $g(x) = 1 - x^2$ thì $g(0) = 1$. Dấu bằng trong BĐT Côsi xảy ra khi $1 - x - 2x^2 = 1 \iff x(2x + 1) = 0$ suy ra $x_1 = 0$ và $x_2 = -\dfrac{1}{2}$. Vì $f\left(-\dfrac{1}{2}\right) = \dfrac{3}{4} < g\left(-\dfrac{1}{2}\right) = \dfrac{5}{4} \implies x_2$ bị loại. Ta đã gặp may khi $f(0) = g(0) = 1$, nghĩa là hai dấu bằng đồng thời xảy ra trong $(3)$, còn cách giải này chấp nhận được sau khi tính được $f(0) = 1$.

### Bài toán 2

*Tìm giá trị lớn nhất của biểu thức*
$$f(x) = 3 - 2x + \sqrt{5 - x^2 + 4x}.$$

**Lời giải 1.** Biểu thức $f(x)$ có nghĩa khi
$$5 - x^2 + 4x \ge 0 \iff (x + 1)(5 - x) \ge 0 \iff -1 \le x \le 5. \qquad (4)$$
Áp dụng BĐT Côsi ta được:
$$f(x) = 3 - 2x + \sqrt{1(5 - x^2 + 4x)} \le 3 - 2x + \frac{1 + (5 - x^2 + 4x)}{2} = 6 - \frac{x^2}{2} \le 6. \qquad (5)$$
Biểu thức $g(x) = 6 - \dfrac{x^2}{2}$ đạt GTLN là $6$ khi $x = 0$ thỏa mãn $(4)$. Từ đó kết luận rằng GTLN của $f(x)$ là $6$.

*Nhận xét.* Kết luận này không đúng vì $f(0) = 3 + \sqrt{5} \approx 5{,}23 < 6$. Dấu bằng ở BĐT Côsi xảy ra khi $5 - x^2 + 4x = 1 \iff (x - 2)^2 = 8$, tức $x = 2 \pm 2\sqrt{2}$; hai dấu bằng trong $(5)$ không đồng thời xảy ra.

**Lời giải 2.** Áp dụng BĐT Bunhiacôpxki ta được:
$$\begin{aligned}
f(x) &= -1 + (-2)(x - 2) + \sqrt{1(5 - x^2 + 4x)} \\
&\le -1 + \sqrt{4 + 1} \cdot \sqrt{(x^2 - 4x + 4) + (5 - x^2 + 4x)} \\
&= -1 + \sqrt{45} = 3\sqrt{5} - 1 \approx 5{,}71. \qquad (6)
\end{aligned}$$
Đẳng thức xảy ra trong $(6)$ khi $(-2)\sqrt{5 - x^2 + 4x} = x - 2$. Giải phương trình này với $x - 2 \le 0$ được $5x^2 - 20x - 16 = 0$, có $2$ nghiệm $x_1 = 2 + \dfrac{6\sqrt{5}}{5}$ (loại vì $x_1 > 2$) và $x_2 = 2 - \dfrac{6\sqrt{5}}{5} \approx -0{,}68$, thỏa mãn $(4)$.

Vậy GTLN của $f(x)$ là $f\left(2 - \dfrac{6\sqrt{5}}{5}\right) = 3\sqrt{5} - 1$.

*Nhận xét.* Cách giải ở đây là áp dụng BĐT Bunhiacôpxki sao cho biểu thức trong căn không còn biến số $x$. Có thể vận dụng BĐT Bunhiacôpxki để giải Bài toán 1 bằng cách thay $\dfrac{x}{2}$ bởi $-\dfrac{1}{8} + \dfrac{\sqrt{2}}{4}\cdot\sqrt{2}\left(x + \dfrac{1}{4}\right)$.

### Bài toán 3

*Tìm giá trị nhỏ nhất của biểu thức:*
$$f(x, y) = 4x^2 + 4y^2 - 4xy - 3x.$$

**Lời giải 1.** Biến đổi như sau:
$$f(x, y) = x^2 - 4xy + 4y^2 + 2x^2 - 4x + 2 + x^2 + x - 2 = (x - 2y)^2 + 2(x - 1)^2 + x^2 + x - 2 \ge x^2 + x - 2 \quad \forall x. \qquad (7)$$
Vì $g(x) = x^2 + x - 2 = \left(x + \dfrac{1}{2}\right)^2 - \dfrac{9}{4} \ge -\dfrac{9}{4}$ (8) khi $x = -\dfrac{1}{2}$ nên kết luận rằng $f(x, y)$ có giá trị nhỏ nhất là $-\dfrac{9}{4}$ khi $x = -\dfrac{1}{2}$ và $y = -\dfrac{1}{4}$.

*Nhận xét.* Dấu bằng xảy ra ở $(7)$ khi $x = 2y$ và $x = 1$, còn dấu bằng xảy ra ở $(8)$ khi $x = -\dfrac{1}{2}$, không đồng thời xảy ra nên GTNN của $g(x)$ không phải là GTNN của $f(x, y)$.

**Lời giải 2.**
$$f(x, y) = 4y^2 - 4xy + x^2 + 3(x^2 - x) = (2y - x)^2 + 3\left(x - \frac{1}{2}\right)^2 - \frac{3}{4} \ge -\frac{3}{4}.$$
Đẳng thức xảy ra khi $x = \dfrac{1}{2}$ và $y = \dfrac{x}{2} = \dfrac{1}{4}$, lúc đó $f\left(\dfrac{1}{2}, \dfrac{1}{4}\right) = -\dfrac{3}{4}$ là GTNN của $f(x, y)$.

### Bài tập tự luyện

Các bạn hãy giải các bài tập sau đây và nhớ là đừng sai nhé!

**Bài tập 1.** Tìm giá trị nhỏ nhất của biểu thức: $f(x) = \dfrac{3x}{2} - \sqrt{3 + 2x - x^2}$.

**Bài tập 2.** Tìm giá trị lớn nhất của biểu thức: $f(x, y) = -5x^2 - 2xy - 2y^2 + 14x + 10y - 1$.
