---
layout: thtt_article
title: "Sử dụng phương pháp xác định miền giá trị của hàm số để giải toán"
slug: "03-su-dung-phuong-phap-xac-dinh-mien-gia-tri-cua-ham-so-de-giai-toan"
section: "Diễn đàn dạy học toán"
author: "Hoàng Cường (GV THPT chuyên Hùng Vương, Phú Thọ)"
issue: 296
month: "02"
year: 2002
magazine_pages: "4–5"
pages: "4–5"
lang: vi
permalink: /thtt/296/03-su-dung-phuong-phap-xac-dinh-mien-gia-tri-cua-ham-so-de-giai-toan/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/296/photos/banner-dien-dan.webp' | relative_url }}" alt="Chuyên mục Diễn đàn dạy và học toán">
</figure>

Giả sử hàm số $y = f(x)$ xác định trên tập $X \subseteq \mathbb{R}$. Ta gọi tập $Y = f(X) = \{f(x) \mid x \in X\}$ là tập giá trị hay miền giá trị (MGT) của hàm $y = f(x)$ trên tập $X$. Để tìm MGT của một hàm số có thể sử dụng các phương pháp (PP): sử dụng định nghĩa, PP bảng biến thiên, PP lượng giác. Việc nắm vững bản chất cũng như ý nghĩa của MGT giúp cho học sinh hiểu sâu thêm các tính chất của hàm số và nếu biết sử dụng nó thì có thể dẫn đến những lời giải gọn gàng, dễ hiểu hơn so với một số PP khác. Ở bài báo này chúng tôi muốn minh chứng cho điều đó, thông qua việc khảo sát MGT của hàm số để giải một số dạng toán như: tìm giá trị nhỏ nhất (GTNN), giá trị lớn nhất (GTLN) của một biểu thức; tìm điều kiện của tham số để một phương trình (PT), bất phương trình (BPT) hay một hệ phương trình (HPT) có nghiệm thông qua một số ví dụ.

**Ví dụ 1.** *Tìm GTNN, GTLN của biểu thức*
$$P = \frac{x^2 - xy + y^2}{x^2 + xy + y^2} \quad \text{với } x, y \in \mathbb{R} \text{ và } x^2 + y^2 > 0.$$

**Hướng dẫn giải.** Việc khảo sát GTNN, GTLN của hàm hai biến ở trường phổ thông là vấn đề khó. Ta tìm cách chuyển bài toán về tìm GTNN, GTLN của hàm một biến.

Nhận xét rằng:
- với $y = 0$ thì $P = 1$, $\forall x \ne 0$,
- với $y \ne 0$ đặt $t = \dfrac{x}{y}$ ($t \in (-\infty; +\infty)$), biểu thức $P$ được viết dưới dạng:
$$P = \frac{t^2 - t + 1}{t^2 + t + 1}, \quad t \in \mathbb{R}. \qquad (1)$$

Để tìm GTNN, GTLN của $P = f(t)$, ta coi (1) là phương trình ẩn $t$ với tham số $P$ rồi tìm miền giá trị của tham số $P$. Ta sẽ xét xem với điều kiện nào của $P$ thì $(P - 1)t^2 + (P + 1)t + (P - 1) = 0$ có nghiệm:
- Với $P = 1$ thì $t = 0$ là nghiệm của PT trên.
- Với $P \ne 1$ thì PT trên có nghiệm $\iff \Delta \ge 0 \iff 3P^2 - 10P + 3 \le 0 \iff \dfrac{1}{3} \le P \le 3$.

Tóm lại PT trên có nghiệm $\iff \dfrac{1}{3} \le P \le 3$. Do đó GTNN của $P$ là $\dfrac{1}{3}$, GTLN của $P$ là $3$.

**Ví dụ 2.** *Tìm $m$ để PT:*
$$\sqrt{x + 1} + \sqrt{x - 1} - \sqrt{5 - x} - \sqrt{18 - 3x} = 2m + 1 \qquad (2)$$
*có nghiệm.*

**Hướng dẫn giải.** Đây là một loại PT dạng "không mẫu mực", tức là nó không thể giải được theo cách lũy thừa từng vế nhiều lần. Đối với loại PT này người ta thường giải bằng cách đánh giá giá trị hai vế của PT đó. Ở bài này chúng ta sẽ tìm MGT của hàm số $y = \sqrt{x + 1} + \sqrt{x - 1} - \sqrt{5 - x} - \sqrt{18 - 3x}$ trên tập xác định $[1, 5]$, từ đó suy ra GTNN, GTLN của hàm đó trên $[1, 5]$. Việc tìm $m$ để PT (2) có nghiệm đến đây là hoàn toàn thực hiện được.

Ta có:
$$y' = \frac{1}{2\sqrt{x + 1}} + \frac{1}{2\sqrt{x - 1}} + \frac{1}{2\sqrt{5 - x}} + \frac{3}{2\sqrt{18 - 3x}} > 0, \quad \forall x \in (1, 5).$$
Do hàm $y$ liên tục và đồng biến trên $[1, 5]$ nên MGT của hàm số đó là $[y(1), y(5)]$ hay $[\sqrt{2} - 2 - \sqrt{15},\; 2 + \sqrt{6} - \sqrt{3}]$, suy ra $y_{\min} = \sqrt{2} - 2 - \sqrt{15}$, $y_{\max} = 2 + \sqrt{6} - \sqrt{3}$, $\forall x \in [1, 5]$. Tóm lại để PT (2) có nghiệm thì:
$$\sqrt{2} - 2 - \sqrt{15} \le 2m + 1 \le 2 + \sqrt{6} - \sqrt{3} \iff \frac{\sqrt{2} - 3 - \sqrt{15}}{2} \le m \le \frac{1 + \sqrt{6} - \sqrt{3}}{2}.$$

**Ví dụ 3.** *Tìm $m$ để BPT*
$$\sqrt{x - 1} - \sqrt{2 - x} + (m + 1)\sqrt{(x - 1)(2 - x)} \ge m \qquad (3)$$
*có nghiệm.*

**Hướng dẫn giải.** Điều kiện $1 \le x \le 2$. Để ý rằng $(\sqrt{x - 1})^2 + (\sqrt{2 - x})^2 = 1$, chúng ta nghĩ tới việc lượng giác hóa bài toán bằng cách đặt $\sqrt{x - 1} = \cos\varphi$, $\sqrt{2 - x} = \sin\varphi$ ($0 \le \varphi \le \dfrac{\pi}{2}$). BPT (3) trở thành $\cos\varphi - \sin\varphi + (m + 1)\cos\varphi\sin\varphi \ge m$. Lại đặt $y = \cos\varphi - \sin\varphi = \sqrt{2}\cos\left(\varphi + \dfrac{\pi}{4}\right)$. BPT trên trở thành:
$$(m + 1)y^2 - 2y + m - 1 \le 0 \iff m \le \frac{-y^2 + 2y + 1}{y^2 + 1}. \qquad (4)$$
Vì $\dfrac{\pi}{4} \le \varphi + \dfrac{\pi}{4} \le \dfrac{3\pi}{4}$, suy ra $-\dfrac{\sqrt{2}}{2} \le \cos\left(\varphi + \dfrac{\pi}{4}\right) \le \dfrac{\sqrt{2}}{2}$ hay $-1 \le y \le 1$. Vậy BPT (3) có nghiệm $x \iff$ BPT (4) có nghiệm $y \in [-1, 1]$. Ta đi tìm MGT của hàm số $f(y) = \dfrac{-y^2 + 2y + 1}{y^2 + 1}$ trên $[-1; 1]$. Nhận thấy:
$$f'(y) = \frac{-2(y^2 + 2y - 1)}{(y^2 + 1)^2}, \qquad f'(y) = 0 \iff \left[\begin{array}{l} y = -1 - \sqrt{2} \\ y = -1 + \sqrt{2}. \end{array}\right.$$
Lập bảng biến thiên của hàm $f(y)$ trên $[-1, 1]$ chúng ta thấy MGT của hàm $f(y)$ trên đoạn đó là $[-1, \sqrt{2}]$, suy ra $f(y)_{\min} = -1$, $f(y)_{\max} = \sqrt{2}$. Do đó BPT (3) có nghiệm khi và chỉ khi $m \le \sqrt{2}$.

**Ví dụ 4.** *Tìm các giá trị của $m$ để hệ phương trình*
$$\begin{cases} 2x^2 + xy - y^2 = 1 \\ x^2 + xy + y^2 = m \end{cases} \qquad (5)$$
*có nghiệm.*

**Hướng dẫn giải.** Với $y = 0$, hệ trở thành $\begin{cases} 2x^2 = 1 \\ x^2 = m. \end{cases}$ Hệ có nghiệm khi $m = \dfrac{1}{2}$.

Với $y \ne 0$, đặt $\dfrac{x}{y} = t$, hệ PT (5) trở thành:
$$\begin{cases} 2t^2 + t - 1 = \dfrac{1}{y^2} \\ t^2 + t + 1 = \dfrac{m}{y^2} \end{cases} \iff \begin{cases} 2t^2 + t - 1 = \dfrac{1}{y^2} \\ t^2 + t + 1 = m(2t^2 + t - 1). \end{cases} \qquad (6)$$
Vậy hệ PT (5) có nghiệm $(x, y)$ khi và chỉ khi hệ PT (6) có nghiệm $(t, y)$.

Xét hệ (6), từ $2t^2 + t - 1 = \dfrac{1}{y^2}$ suy ra $2t^2 + t - 1 > 0 \iff t < -1$ hoặc $t > \dfrac{1}{2}$. Do đó hệ (6) có nghiệm $(t, y) \iff m = \dfrac{t^2 + t + 1}{2t^2 + t - 1}$ có nghiệm $t$ thuộc $(-\infty, -1) \cup \left(\dfrac{1}{2}, +\infty\right)$. Xét hàm $f(t) = \dfrac{t^2 + t + 1}{2t^2 + t - 1}$ trên $(-\infty, -1) \cup \left(\dfrac{1}{2}, +\infty\right)$.

Ta có $f'(t) = -\dfrac{t^2 + 6t + 2}{(2t^2 + t - 1)^2}$, $f'(t) = 0 \iff \left[\begin{array}{l} t = -3 - \sqrt{7} \\ t = -3 + \sqrt{7}. \end{array}\right.$

Lập bảng biến thiên:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/296/figures/fig-03-bbt-vd4.svg' | relative_url }}" alt="Bảng biến thiên của hàm f(t) trong Ví dụ 4">
</figure>

Từ bảng biến thiên ta có MGT của hàm $f(t)$ trên $(-\infty, -1) \cup \left(\dfrac{1}{2}, +\infty\right)$ là $\left[\dfrac{14 + 5\sqrt{7}}{28 + 11\sqrt{7}}, +\infty\right)$.

Do đó hệ có nghiệm khi và chỉ khi:
$$m \ge \frac{14 + 5\sqrt{7}}{28 + 11\sqrt{7}}.$$

### Bài tập rèn luyện

Các bạn hãy thử rèn luyện phương pháp MGT bởi hai bài toán sau:

**Bài 1.** Tìm các giá trị của $m$ để PT:
$$\sqrt{x + 3} + \sqrt{6 - x} - \sqrt{(x + 3)(6 - x)} = m$$
có nghiệm.

**Bài 2.** Cho các số thực không âm $a, b$ sao cho $a^2 + b^2 = 1$. Tìm GTNN, GTLN của biểu thức:
$$P = \frac{4b^2 + 2ab - 1}{2ab - 2a^2 + 3}.$$
