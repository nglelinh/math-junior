---
layout: thtt_article
title: "Giải toán bằng phương pháp đồ thị"
slug: "01-giai-toan-bang-phuong-phap-do-thi"
section: "Tìm hiểu sâu thêm toán học phổ thông"
author: "Phan Đức Chính"
issue: 133
month: "9–10"
year: 1983
magazine_pages: "1–3"
lang: vi
permalink: /thtt/133/01-giai-toan-bang-phuong-phap-do-thi/
---

Phương pháp đồ thị là một phương pháp rất có hiệu lực để giải một loạt bài toán: có những bài toán cổ điển trong chương trình PTTH và những bài toán không mẫu mực trong phần thực hành ở các lớp PT chuyên toán.

Các bạn đang học ở các lớp PTTH thông thường cần chú ý đến các bài toán cổ điển nêu trong các ví dụ 1, 2, 3 dưới đây: chúng tôi đặc biệt chọn những bài toán liên quan đến việc biện luận tham số, các kiểu toán này thường gặp trong đề thi tuyển vào Đại học và Cao đẳng.

## Ví dụ 1

*Với những giá trị nào của $m$ thì phương trình sau đây có nghiệm:*

$$\cos^4 x + m\sin^2 x + 2 = 0?$$

**Giải.** Đặt $t = \cos^2 x \ (0 \le t \le 1)$ thì phương trình trên trở thành:

$$t^2 - mt + m + 2 = 0. \qquad (1)$$

Như vậy ta cần xác định $m$ để phương trình $(1)$ có ít nhất một nghiệm $t$ với $0 \le t \le 1$.

Kinh nghiệm giảng dạy của tôi cho hay rằng đại đa số các bạn học sinh thường giải bài toán trên bằng cách so sánh các số $0$ và $1$ với các nghiệm của $(1)$, thật là cầu kỳ. Có cách giải trong sáng hơn như sau.

Hiển nhiên $t = 1$ không phải là nghiệm của $(1)$. Vì vậy $(1)$ tương đương với

$$m = \frac{t^2 + 2}{t - 1} = t + 1 + \frac{3}{t - 1},$$

khi đó bài toán đã cho trở thành: *Tìm $m$ để đường thẳng $y = m$ cắt đồ thị của hàm*

$$y = t + 1 + \frac{3}{t - 1} \qquad (2)$$

*tại ít nhất một điểm với hoành độ $0 \le t < 1$.*

Để giải, không cần vẽ đồ thị hàm $(2)$, ta chỉ việc lập bảng biến thiên của nó như sau:

| $t$ | $-\infty$ | | $1 - \sqrt{3}$ | | $1$ | | $1 + \sqrt{3}$ | | $+\infty$ |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| $y'$ | | $+$ | $0$ | $-$ | $\Vert$ | $-$ | $0$ | $+$ | |
| $y$ | $-\infty$ | $\nearrow$ | $2 - 2\sqrt{3}$ | $\searrow$ | $-\infty \Vert +\infty$ | $\searrow$ | $2 + 2\sqrt{3}$ | $\nearrow$ | $+\infty$ |

Như vậy trong khoảng $(0, 1)$, hàm $(2)$ là nghịch biến, và trong khoảng đó, nó lấy mọi giá trị $y \le -2$ (tại $t = 0$ ta có $y = -2$). Thành thử đáp số của bài toán là $m \le -2$.

## Ví dụ 2

*Với những giá trị nào của $a$ thì bất phương trình $2x + 1 \ge a(\sqrt{1 - x} + 1)$ có nghiệm?*

**Giải.** Đặt $t = \sqrt{1 - x} \ (t \ge 0)$, thì $x = 1 - t^2$, bất phương trình trên trở thành

$$-2t^2 + 3 \ge a(t + 1).$$

Ta chỉ xét các $t \ge 0$, vậy nó tương đương với

$$\frac{-2t^2 + 3}{t + 1} \ge a,$$

và bài toán trở thành: *xác định $a$ để hàm số*

$$y = \frac{-2t^2 + 3}{t + 1} = -2t + 2 + \frac{1}{t + 1} \qquad (3)$$

*có phần đồ thị ứng với $t \ge 0$ nằm trên đường thẳng $y = a$.*

Hàm $(3)$ có đạo hàm

$$y' = -2 - \frac{1}{(t + 1)^2} < 0,$$

vậy nó nghịch biến trên các khoảng $(-\infty; -1)$, $(-1; +\infty)$. Với $t = 0$, ta có $y = 3$, từ đó suy ra kết quả phải tìm: $a \le 3$.

## Ví dụ 3

*Tìm các giá trị $m$ sao cho phương trình*

$$x + \sqrt{4x^2 - 1} = mx + \frac{1}{2}$$

*có đúng hai nghiệm.*

**Giải.** Ta phải xác định $m$ sao cho đường thẳng $D$ có phương trình

$$y = mx + \frac{1}{2}$$

cắt đồ thị của hàm số

$$y = x + \sqrt{4x^2 - 1} \qquad (4)$$

tại hai điểm. Đường thẳng $D$ có hệ số góc $m$ và đi qua điểm $\left(0; \frac{1}{2}\right)$. Đồ thị của hàm $(4)$ có tiệm cận xiên về bên phải $y = 3x$ và tiệm cận xiên về bên trái $y = -x$. Hàm $(4)$ được xác định với $|x| \ge \frac{1}{2}$ và có đạo hàm

$$y' = 1 + \frac{4x}{\sqrt{4x^2 - 1}}.$$

Vậy hiển nhiên $y' > 0$ khi $x > \frac{1}{2}$. Với $x < -\frac{1}{2}$, để ý rằng $|2x| > \sqrt{4x^2 - 1}$, vậy $y' < 0$. Từ đó suy ra bảng biến thiên:

| $x$ | $-\infty$ | | $-\frac{1}{2}$ | | $\frac{1}{2}$ | | $+\infty$ |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| $y'$ | | $-$ | | (không xác định) | | $+$ | |
| $y$ | $+\infty$ | $\searrow$ | $-\frac{1}{2}$ | | $\frac{1}{2}$ | $\nearrow$ | $+\infty$ |

Dựa vào đó, ta vẽ được đồ thị:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/133/figures/fig-01-vd3.svg' | relative_url }}" alt="Đồ thị hàm số y = x + sqrt(4x^2 - 1) và miền hệ số góc m">
  <figcaption>Đồ thị hàm số $y = x + \sqrt{4x^2 - 1}$ cùng các đường tiệm cận và miền chấm ứng với $0 \le m \le 2$</figcaption>
</figure>

Nghiên cứu đồ thị và các tiệm cận xiên của nó, ta thấy rằng yêu cầu của bài toán được thỏa mãn nếu đường thẳng $D$ nằm trong miền chấm (hình vẽ), giới hạn bởi các đường thẳng $y = \frac{1}{2}$ và $y = 2x + \frac{1}{2}$, vậy các giá trị phải tìm của $m$ là

$$0 \le m \le 2.$$

Sau đây là hai ví dụ nữa cho các bạn chuyên toán.

## Ví dụ 4

*$a, b, c, h$ là bốn số dương cho trước, $x, y, z$ là ba số thực thay đổi, ràng buộc bởi điều kiện*

$$ax + by + cz = k \quad (k \text{ cố định}).$$

*Tìm giá trị nhỏ nhất của biểu thức*

$$S = a\sqrt{h^2 + x^2} + b\sqrt{h^2 + y^2} + c\sqrt{h^2 + z^2}.$$

*(Bài toán này nảy sinh ra từ một bài toán hình học của tác giả đã đăng trong báo TH và TT, số 5 + 6 – 1980).*

**Giải.** Trên mặt phẳng tọa độ $Oxy$, xét các điểm

$$A(ah;\ ax), \quad B((a + b)h;\ ax + by), \quad C((a + b + c)h;\ ax + by + cz).$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/133/figures/fig-01-vd4.svg' | relative_url }}" alt="Đường gấp khúc OABC trên mặt phẳng tọa độ Oxy">
  <figcaption>Minh họa đường gấp khúc $OABC$ và đoạn thẳng $OC$</figcaption>
</figure>

Có thể thấy ngay rằng

$$OA = a\sqrt{h^2 + x^2}, \qquad AB = b\sqrt{h^2 + y^2}, \qquad BC = c\sqrt{h^2 + z^2}.$$

Vì vậy $S$ là độ dài đường gấp khúc $OABC$: $S$ nhỏ nhất nếu đường gấp khúc ấy trùng với đoạn thẳng $OC$ (do $C$ là điểm cố định), điều này xảy ra khi

$$\frac{ax}{ah} = \frac{ax + by}{ah + bh} = \frac{ax + by + cz}{ah + bh + ch},$$

tức là

$$x = y = z = \frac{k}{a + b + c}.$$

Khi đó

$$S_{\min} = OC = \sqrt{k^2 + (a + b + c)^2 h^2}.$$

## Ví dụ 5

*100 số thực $a_1, a_2, \dots, a_{100}$ có tổng bằng $0$. Người ta viết các số ấy theo thứ tự trên một đường tròn định hướng (hình vẽ). Chứng minh rằng tồn tại một chỉ số $i$ sao cho tất cả các tổng*

$$\begin{aligned}
S_1 &= a_{i+1}, \\
S_2 &= a_{i+1} + a_{i+2}, \\
S_3 &= a_{i+1} + a_{i+2} + a_{i+3}, \\
&\;\vdots \\
S_{99} &= a_{i+1} + a_{i+2} + \dots + a_{i-1}, \\
S_{100} &= a_{i+1} + a_{i+2} + \dots + a_{i-1} + a_i
\end{aligned}$$

*đều không âm.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/133/figures/fig-01-vd5-circle.svg' | relative_url }}" alt="100 số thực xếp trên đường tròn định hướng">
  <figcaption>100 số thực viết theo thứ tự trên đường tròn định hướng</figcaption>
</figure>

**Giải.** Nếu $n$ là một số tự nhiên $> 100$, thì $n = 100m + r$ với $0 \le r \le 99$, và ta đặt

$$a_n = a_r \text{ nếu } r > 0, \qquad a_n = a_{100} \text{ nếu } r = 0.$$

Chẳng hạn $a_{172} = a_{72}$, $a_{200} = a_{100}$. Với $k$ là một số nguyên không âm, ta đặt

$$f(0) = 0, \qquad f(k) = a_1 + a_2 + \dots + a_k.$$

Trên mặt phẳng tọa độ, xem các điểm $A_k(k;\ f(k))$ ($k = 0, 1, \dots$). Nối các điểm $A_k$ với $A_{k+1}$ ($k = 0, 1, \dots$), ta được một đường gấp khúc, tuần hoàn với chu kỳ $100$ (hình vẽ). Xét một chu kỳ, chẳng hạn từ $0$ đến $100$. Gọi $i$ là giá trị sao cho $f(i)$ nhỏ nhất: đồ thị của $f(x)$ chứng tỏ rằng đó là chỉ số $i$ phải tìm (có thể có nhiều chỉ số $i$ như vậy).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/133/figures/fig-01-vd5-graph.svg' | relative_url }}" alt="Đồ thị đường gấp khúc tuần hoàn chu kỳ 100 của hàm f(k)">
  <figcaption>Đồ thị đường gấp khúc tuần hoàn chu kỳ $100$ đạt cực tiểu tại $i$</figcaption>
</figure>

Hiển nhiên trong ví dụ này, cũng như cả trong 4 ví dụ trên, có thể đưa ra một lời giải không dùng đến đồ thị. Nhưng các lời giải đã nêu dùng phương pháp đồ thị chắc chắn có đủ sức thuyết phục để các bạn tự rút ra kết luận cần thiết.
