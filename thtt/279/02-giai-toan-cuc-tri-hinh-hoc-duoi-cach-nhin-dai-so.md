---
layout: thtt_article
title: "Giải toán cực trị hình học dưới cách nhìn đại số"
slug: "02-giai-toan-cuc-tri-hinh-hoc-duoi-cach-nhin-dai-so"
section: "Dành cho Trung học cơ sở"
author: "Hồ Công Dũng (GV trường THPT chuyên Bình Thuận)"
issue: 279
month: "09"
year: 2000
magazine_pages: "2–3"
pages: "2–3"
lang: vi
permalink: /thtt/279/02-giai-toan-cuc-tri-hinh-hoc-duoi-cach-nhin-dai-so/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/279/photos/banner-thcs.webp' | relative_url }}" alt="Dành cho các bạn Trung học cơ sở">
</figure>

Sáng tạo các bài toán là việc làm cần thiết của người học toán. Qua bài viết này, xin được trao đổi về vài bài toán cực trị hình học được nhìn từ bài toán cực trị đại số.

Trước hết ta xét vài ví dụ sau:

**Bài toán 1.** Cho hình vuông $ABCD$ cạnh $a$. $M$ là điểm di động trên cạnh $AB$. Dựng các hình vuông có cạnh $MA, MB$ về bên trong $ABCD$. Xác định vị trí của $M$ để diện tích phần còn lại $S$ của hình vuông $ABCD$ là lớn nhất.

*Lời giải.* Đặt $MA = x$, $MB = y$ với $x, y \ge 0$ thỏa mãn $x + y = a$. Gọi $S_1$ và $S_2$ lần lượt là diện tích hình vuông cạnh $MA$ và $MB$ thì $S_1 = x^2$ và $S_2 = y^2$. Dễ thấy $S$ lớn nhất $\iff S_1 + S_2$ nhỏ nhất $\iff P = x^2 + y^2$ nhỏ nhất. Từ bất đẳng thức $2(x^2 + y^2) \ge (x+y)^2 = a^2$ suy ra giá trị nhỏ nhất (GTNN) của $S_1 + S_2$ bằng $\dfrac{a^2}{2}$, lúc đó $M$ là trung điểm $AB$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/279/figures/fig-02-cuc-tri-h1.svg' | relative_url }}" alt="Hình vuông ABCD cạnh a với hai hình vuông nhỏ S1, S2">
</figure>

**Bài toán 2.** Cho đường tròn $(O, R)$. $M$ là điểm di động trên đường kính $AB$. Xác định vị trí của $M$ để tổng diện tích các hình tròn có đường kính $MA$ và $MB$ là nhỏ nhất.

*Lời giải.* Đặt $MA = 2x$, $MB = 2y$ với $x, y \ge 0$ thỏa $x + y = R$ (không đổi). Gọi $S_1$ và $S_2$ lần lượt là diện tích hình tròn có đường kính $MA$ và $MB$. Dễ thấy $S = S_1 + S_2$ nhỏ nhất $\iff P = \pi x^2 + \pi y^2 = \pi(x^2 + y^2)$ nhỏ nhất. Lập luận tương tự như trên suy ra GTNN của $S$ bằng $\dfrac{\pi R^2}{2}$, lúc đó $M$ trùng với tâm $O$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/279/figures/fig-02-cuc-tri-h2.svg' | relative_url }}" alt="Đường tròn (O, R) và hai đường tròn đường kính MA, MB">
</figure>

Lời giải các bài toán trên đều dẫn đến việc xét giá trị nhỏ nhất của biểu thức dạng $x^2 + y^2$ hoặc $x^3 + y^3 \dots$ trong đó $x + y$ là hằng số. Như vậy việc giải các bài toán cực trị hình học có thể chuyển về giải bài toán cực trị đại số.

Ta xét bài toán cực trị đại số tổng quát hơn.

**Bài toán đại số:** Xét $n$ số không âm $x_1, x_2, \dots, x_n$ thỏa mãn: $x_1 + x_2 + \dots + x_n = a$ với $a$ là số dương cho trước.

Tìm giá trị nhỏ nhất của các biểu thức:
a) $P = x_1^2 + x_2^2 + \dots + x_n^2$;
b) $Q = x_1^3 + x_2^3 + \dots + x_n^3$.

*Lời giải.*
a) Áp dụng bất đẳng thức Bunhiacốpxki ta có:
$$(x_1 + x_2 + \dots + x_n)^2 \le n(x_1^2 + x_2^2 + \dots + x_n^2)$$
$$\iff a^2 \le n(x_1^2 + x_2^2 + \dots + x_n^2) \iff x_1^2 + x_2^2 + \dots + x_n^2 \ge \frac{a^2}{n}. \qquad (1)$$
Dấu đẳng thức xảy ra khi $x_1 = x_2 = \dots = x_n$.

Vậy GTNN của $P$ là $\dfrac{a^2}{n}$ khi $x_1 = x_2 = \dots = x_n = \dfrac{a}{n}$.

b) Đặt $\sqrt{x_i} = t_i \ge 0$ với $i = 1, 2, \dots, n$ thì $x_i = t_i^2$ và $x_i^2 = t_i t_i^3$.

Áp dụng bất đẳng thức Bunhiacốpxki ta có:
$$(t_1 t_1^3 + t_2 t_2^3 + \dots + t_n t_n^3)^2 \le (t_1^2 + t_2^2 + \dots + t_n^2)(t_1^6 + t_2^6 + \dots + t_n^6)$$
hay
$$(x_1^2 + x_2^2 + \dots + x_n^2)^2 \le a(x_1^3 + x_2^3 + \dots + x_n^3). \qquad (2)$$
Từ $(1)$, $(2)$ ta có
$$a(x_1^3 + x_2^3 + \dots + x_n^3) \ge \frac{a^4}{n^2} \iff x_1^3 + x_2^3 + \dots + x_n^3 \ge \frac{a^3}{n^2}.$$
Dấu đẳng thức xảy ra khi $(1)$ và $(2)$ cùng xảy ra dấu đẳng thức, khi đó $x_1 = x_2 = \dots = x_n$.

Vậy GTNN của $Q$ là $\dfrac{a^3}{n^2}$ khi $x_1 = x_2 = \dots = x_n = \dfrac{a}{n}$.

**Bài toán 3.** Cho đường tròn tâm $O$. Góc $\angle xMy = \alpha$ không đổi ($90^\circ < \alpha < 180^\circ$) quay quanh điểm $M$ cố định trên đường tròn. Gọi $I$ là hình chiếu vuông góc của $M$ lên dây cung nối $2$ giao điểm của $Mx, My$ với đường tròn. Hãy xác định vị trí góc $xMy$ sao cho giá trị $IA^3 + IB^3$ là nhỏ nhất.

*Lời giải.* Giả sử $Mx$ và $My$ cắt đường tròn lần lượt ở $A$ và $B$. Vì $\angle AMB = \alpha$ không đổi nên độ dài $AB$ bằng hằng số $a$, từ đó $IA + IB = a$. Áp dụng kết quả bài toán đại số thì giá trị $IA^3 + IB^3$ là nhỏ nhất khi độ dài $IA = IB = \dfrac{a}{2}$, lúc đó góc $xMy$ nhận $MO$ là đường phân giác.

**Bài toán 4.** Chia đoạn thẳng $AB$ cho trước bởi các điểm chia theo thứ tự $A = M_1, M_2, \dots, M_{n+1} = B$. Gọi $S_1, S_2, \dots, S_n$ là diện tích của $n$ hình vuông có các cạnh lần lượt là $M_1 M_2, M_2 M_3, \dots, M_n M_{n+1}$. Tìm giá trị nhỏ nhất của tổng $S = S_1 + S_2 + \dots + S_n$.

**Bài toán 5.** Chia đường kính $AB$ của đường tròn $(O, R)$ cho trước lần lượt thành $n$ đoạn $x_1, x_2, \dots, x_n$ chỉ chung nhau điểm đầu mút sao cho $x_1 + x_2 + \dots + x_n = AB$. Tìm giá trị nhỏ nhất của tổng diện tích $n$ hình tròn có đường kính là các đoạn $x_1, x_2, \dots, x_n$.

**Bài toán 6.** Xét $n$ hình lập phương với các cạnh $x_1, x_2, \dots, x_n$ sao cho tổng $x_1 + x_2 + \dots + x_n = a$ dương không đổi. Tìm giá trị nhỏ nhất của tổng thể tích của chúng.

**Bài toán 7.** Xét $n$ hình cầu với các bán kính $r_1, r_2, \dots, r_n$ sao cho tổng $r_1 + r_2 + \dots + r_n = k$ dương không đổi. Tìm giá trị nhỏ nhất của tổng các diện tích và của tổng các thể tích của chúng.

Hi vọng rằng giải bài toán bằng các cách nhìn khác nhau, các bạn sẽ sáng tạo nhiều bài toán hay hơn, hấp dẫn hơn.
