---
layout: thtt_article
title: "Tìm cực trị một biểu thức bằng nhiều cách"
slug: "02-tim-cuc-tri-mot-bieu-thuc-bang-nhieu-cach"
section: "Dành cho Trung học cơ sở"
author: "Nguyễn Ngọc Khoa (GV THPT Huỳnh Thúc Kháng, Sơn Tịnh, Quảng Ngãi)"
issue: 303
month: "09"
year: 2002
magazine_pages: "1–2"
pages: "1–2"
lang: vi
permalink: /thtt/303/02-tim-cuc-tri-mot-bieu-thuc-bang-nhieu-cach/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/303/photos/banner-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho các bạn Trung học cơ sở">
</figure>

Việc giải toán bằng nhiều cách vừa giúp rèn luyện kĩ năng, vừa phát triển tư duy trong học toán. Nó đòi hỏi người làm toán phải nhìn bài toán theo các góc độ khác nhau, biết vận dụng các kiến thức phù hợp với từng tình huống. Ta thử xét việc tìm giá trị nhỏ nhất (GTNN) và giá trị lớn nhất (GTLN) của một số biểu thức với biến số thực dưới đây.

**Bài toán 1.** *Tìm giá trị nhỏ nhất, giá trị lớn nhất của biểu thức $\dfrac{x^2 + 4\sqrt{2}x + 3}{x^2 + 1}$.*

**Lời giải.** Biểu thức này có dạng một phân thức mà tử và mẫu đều là tam thức bậc hai một biến số.

**Cách 1.** Chuyển về xét cực trị của phân thức mà tử là nhị thức bậc nhất rồi so sánh giá trị của tử và mẫu:
$$y = \frac{x^2 + 4\sqrt{2}x + 3}{x^2 + 1} = 1 + \frac{4\sqrt{2}x + 2}{x^2 + 1} = 1 + z \quad \text{với } z = \frac{4\sqrt{2}x + 2}{x^2 + 1}.$$
Vì $x^2 + 1 > 0$ với mọi $x$ nên GTLN $(z)$ đạt được khi tử thức dương và GTNN $(z)$ đạt được khi tử thức âm. Xét $3$ trường hợp:

a) Với $4\sqrt{2}x + 2 = 0 \iff x = \dfrac{-\sqrt{2}}{4}$ thì $z = 0 \implies y = 1$.

b) Với $4\sqrt{2}x + 2 > 0 \iff x > \dfrac{-\sqrt{2}}{4}$ thì $\text{GTLN }(y) = 1 + \text{GTLN }(z)$.

Ta so sánh giá trị của tử thức và mẫu thức nhờ áp dụng bất đẳng thức:
$$(2x^2 + 1) + 1 \ge 2\sqrt{2}x + 1 > 0.$$
Từ đó:
$$z = \frac{2(4\sqrt{2}x + 2)}{2(x^2 + 1)} = \frac{4(2\sqrt{2}x + 1)}{2x^2 + 1 + 1} \le \frac{4(2\sqrt{2}x + 1)}{2\sqrt{2}x + 1} = 4.$$
Đẳng thức xảy ra khi $x = \dfrac{\sqrt{2}}{2}$, lúc đó $\text{GTLN }(y) = 1 + \text{GTLN }(z) = 5$.

c) Với $4\sqrt{2}x + 2 < 0 \iff x < \dfrac{-\sqrt{2}}{4}$. Xét tương tự trên, từ $x^2 + 1 = (x^2 + 2) - 1 \ge -2\sqrt{2}x - 1 = -(2\sqrt{2}x + 1) > 0$ có:
$$z \ge \frac{2(2\sqrt{2}x + 1)}{-(2\sqrt{2}x + 1)} = -2.$$
Đẳng thức xảy ra khi $x = -\sqrt{2}$, lúc đó $\text{GTNN }(y) = 1 + \text{GTNN }(z) = -1$.

**Cách 2.** So sánh giá trị của tử thức và mẫu thức bằng cách sử dụng BĐT Bu-nhi-a-cốp-xki.

Từ $(x^2 + 1)^2 = (1 - x^2)^2 + (2x)^2$ dẫn đến:
$$(1 - x^2 + 2\sqrt{2} \cdot 2x)^2 \le \left(1 + (2\sqrt{2})^2\right)\left((1 - x^2)^2 + (2x)^2\right) \implies |1 - x^2 + 4\sqrt{2}x| \le 3(x^2 + 1).$$
Ta có $y = 2 + \dfrac{1 - x^2 + 4\sqrt{2}x}{x^2 + 1}$.

Đặt $t = \dfrac{1 - x^2 + 4\sqrt{2}x}{x^2 + 1}$ thì $|t| \le 3$ hay $-3 \le t \le 3$, suy ra $-1 \le y \le 5$.

Đẳng thức xảy ra khi $\dfrac{1 - x^2}{1} = \dfrac{2x}{2\sqrt{2}} \iff 2x^2 + \sqrt{2}x - 2 = 0$. Giải phương trình này ta được $x_1 = \dfrac{\sqrt{2}}{2}$ ứng với $\text{GTLN }(y) = 5$; $x_2 = -\sqrt{2}$ ứng với $\text{GTNN }(y) = -1$.

**Cách 3.** Chuyển về xét điều kiện để phương trình (PT) bậc hai có nghiệm. Với mỗi giá trị $x_0$ ta có giá trị $y_0$ của biểu thức thỏa mãn:
$$y_0 = \frac{x_0^2 + 4\sqrt{2}x_0 + 3}{x_0^2 + 1} \iff (y_0 - 1)x_0^2 - 4\sqrt{2}x_0 + y_0 - 3 = 0.$$
Có thể coi $x_0$ là nghiệm của PT $(y_0 - 1)x^2 - 4\sqrt{2}x + y_0 - 3 = 0$, trong đó $y_0$ là *tham số*. Ta thấy $y_0 = 1 \iff x = \dfrac{-\sqrt{2}}{4}\;(1)$. Nếu $y_0 \ne 1$ thì điều kiện để PT bậc hai *luôn luôn có nghiệm* là:
$$\Delta' = -y_0^2 + 4y_0 + 5 \ge 0 \iff (y_0 - 5)(1 + y_0) \le 0 \iff -1 \le y_0 \le 5.$$
Dễ thấy $y_0 = -1 \iff x_0 = -\sqrt{2}$ và $y_0 = 5 \iff x_0 = \dfrac{\sqrt{2}}{2}\;(2)$. Từ $(1)$ và $(2)$ suy ra $\text{GTNN }(y) = -1$ khi $x = -\sqrt{2}$ và $\text{GTLN }(y) = 5$ khi $x = \dfrac{\sqrt{2}}{2}$.

**Bài toán 2.** *Tìm giá trị nhỏ nhất, giá trị lớn nhất của biểu thức $\dfrac{x + 2y + 1}{x^2 + y^2 + 7}$.*

**Lời giải.** Đặt $z = \dfrac{x + 2y + 1}{x^2 + y^2 + 7}$. Biểu thức này có dạng một phân thức mà tử là hàm $2$ biến bậc nhất và mẫu là hàm $2$ biến bậc hai. Có thể giải bài này tương tự cách 1 và cách 3 nói trên.

**Cách 1.** Mẫu thức $x^2 + y^2 + 7 > 0$ với mọi $x, y$ nên GTLN và GTNN của $z$ tương ứng với giá trị dương và âm của tử thức. Xét $3$ trường hợp:

a) Với $x + 2y + 1 = 0$ thì $z = 0$.

b) Với $x + 2y + 1 > 0$. Ta có BĐT:
$$(x^2 + 1) + (y^2 + 4) + 2 \ge 2x + 4y + 2 > 0.$$
Từ đó:
$$z = \frac{x + 2y + 1}{x^2 + y^2 + 7} = \frac{x + 2y + 1}{x^2 + 1 + y^2 + 4 + 2} \le \frac{x + 2y + 1}{2(x + 2y + 1)} = \frac{1}{2}.$$
Đẳng thức xảy ra khi $x = 1, y = 2$, lúc đó $\text{GTLN }(z) = \dfrac{1}{2}$.

c) Với $x + 2y + 1 < 0$. Ta có BĐT:
$$(25x^2 + 49) + (25y^2 + 196) - 70 \ge (-70x) + (-140y) - 70 = -70(x + 2y + 1) > 0.$$
Từ đó:
$$z = \frac{25(x + 2y + 1)}{25(x^2 + y^2 + 7)} = \frac{25(x + 2y + 1)}{25x^2 + 49 + 25y^2 + 196 - 70} \ge \frac{25(x + 2y + 1)}{-70(x + 2y + 1)} = \frac{-5}{14}.$$
Đẳng thức xảy ra khi $x = \dfrac{-7}{5}, y = \dfrac{-14}{5}$, lúc đó $\text{GTNN }(z) = \dfrac{-5}{14}$.

**Cách 2.** Chuyển về xét điều kiện có nghiệm của PT $z = \dfrac{x + 2y + 1}{x^2 + y^2 + 7}$
$$\iff zx^2 - x + zy^2 - 2y + 7z - 1 = 0 \qquad (3)$$
trong đó $x$ là ẩn số, coi $y$ là *tham số tùy ý*, còn $z$ là *tham số có điều kiện*. Xét $2$ trường hợp:

a) $z = 0 \implies x + 2y + 1 = 0$.

b) $z \ne 0$ thì PT $(3)$ luôn có nghiệm $x$ khi biệt thức không âm:
$$1 - 4z(zy^2 - 2y + 7z - 1) \ge 0 \iff -4z^2y^2 + 8zy - 28z^2 + 4z + 1 \ge 0 \qquad (4)$$
Coi $(4)$ là bất phương trình ẩn $y$, BPT này xảy ra với *mọi giá trị $y$* khi:
$$16z^2 + 4z^2(-28z^2 + 4z + 1) \ge 0 \iff -28z^2 + 4z + 5 \ge 0 \implies \frac{-5}{14} \le z \le \frac{1}{2}.$$
Khi $z$ nhận các giá trị này thì đẳng thức xảy ra ở $(4)$ và ở $(3)$, khi đó $y = \dfrac{1}{z}$ và $x = \dfrac{1}{2z}$.

Vậy $\text{GTLN }(z) = \dfrac{1}{2}$ khi $y = 2$ và $x = 1$; $\text{GTNN }(z) = \dfrac{-5}{14}$ khi $y = \dfrac{-14}{5}$ và $x = \dfrac{-7}{5}$.

### Bài tập rèn luyện

Các bạn hãy rèn luyện giải các bài tập dưới đây bằng nhiều cách:

**BT1:** Tìm GTNN, GTLN của biểu thức $\dfrac{x^2 + 4x}{x^2 + 2x + 2}$.

**BT2:** Tìm GTNN, GTLN của biểu thức $\dfrac{x^4 + y^4 + 4\sqrt{2}xy + 4}{x^4 + y^4 + 2}$.

**BT3:** Tìm giá trị $m, n$ để biểu thức $\dfrac{x^2 + mx + n}{x^2 + 1}$ đạt GTNN là $-1$ và GTLN là $5$.
