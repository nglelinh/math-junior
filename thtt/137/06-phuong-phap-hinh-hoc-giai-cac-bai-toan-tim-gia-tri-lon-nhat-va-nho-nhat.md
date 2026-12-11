---
layout: thtt_article
title: "Phương pháp hình học giải các bài toán tìm giá trị lớn nhất và nhỏ nhất"
slug: "06-phuong-phap-hinh-hoc-giai-cac-bai-toan-tim-gia-tri-lon-nhat-va-nho-nhat"
section: "Tìm hiểu sâu thêm toán học phổ thông"
author: "Tạ Văn Tự"
issue: 137
month: "5–6"
year: 1984
magazine_pages: "13–16"
pages: "13–16"
lang: vi
permalink: /thtt/137/06-phuong-phap-hinh-hoc-giai-cac-bai-toan-tim-gia-tri-lon-nhat-va-nho-nhat/
---

Từ trước chúng ta đã làm quen với các bài toán cực trị ít biến hoặc ít điều kiện. Trong bài này sẽ trình bày một phương pháp giải dễ hiểu đối với một số bài toán cực trị nhiều biến và nhiều điều kiện.

Để làm rõ nội dung và cách vận dụng phương pháp này, ta trình bày thông qua các ví dụ tiêu biểu dưới đây:

## Ví dụ 1

**Đề bài.** Tìm giá trị lớn nhất và bé nhất của hàm số $y = x_1 - x_2$ trên miền $G$:

$$G = \begin{cases}
(x_1 - 6)^2 + (x_2 - 3)^2 \ge 25 \\
x_1^2 + (x_2 - 4)^2 \le 25 \\
-2x_1 + x_2 \le 4 \\
x_1 \ge 0,\; x_2 \ge 0.
\end{cases}$$

**Lời giải.** Đồ thị biểu diễn miền $G$ là miền gạch chéo trên hình 1. Đồ thị của hàm $x_2 = x_1 - y$, với $y$ là hằng số nào đó, là tịnh tiến đồ thị $\Delta$ của hàm $x_2 = x_1$ một lượng $(-y)$ theo trục $x_2$. Giả sử giá trị lớn nhất $y_{\max}$ (tương tự $y_{\min}$) đạt được tại điểm $(x'_1, x'_2)$ của miền $G$. Điều đó có nghĩa là hệ

$$\begin{cases}
x_1 - x_2 = y_{\max} \\
(x_1 - 6)^2 + (x_2 - 3)^2 \ge 25 \\
x_1^2 + (x_2 - 4)^2 \le 25 \\
-2x_1 + x_2 \le 4 \\
x_1 \ge 0,\; x_2 \ge 0
\end{cases}$$

có ít nhất $1$ nghiệm là $(x'_1, x'_2)$, hay đồ thị hàm $x_2 = x_1 - y_{\max}$ có điểm chung với đồ thị biểu diễn miền $G$. Như vậy để tìm $y_{\max}$ hoặc $y_{\min}$ trên $G$, ta xác định vị trí thích hợp của đồ thị là tịnh tiến của $\Delta$ và có điểm chung với đồ thị biểu diễn miền $G$ mà từ đó ta nhận được giá trị lớn nhất hoặc nhỏ nhất cần tìm. Do $(-y_{\max}) \le -y \le (-y_{\min})$ với $y = x_1 - x_2,\; (x_1, x_2) \in G$, nên $y_{\min}$ tương ứng với vị trí đồ thị cao nhất và $y_{\max}$ tương ứng với vị trí đồ thị thấp nhất trong các đồ thị là tịnh tiến của $\Delta$ mà có điểm chung với đồ thị của miền $G$. Vị trí đồ thị cao nhất là đi qua điểm $A$ và vị trí đồ thị thấp nhất là đi qua điểm $B$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/137/figures/fig-06-h1.svg' | relative_url }}" alt="Hình 1: Biểu diễn hình học miền G và các đường thẳng cực trị trong Ví dụ 1">
  <figcaption>Hình 1</figcaption>
</figure>

Giải hệ phương trình

$$\begin{cases}
-2x_1 + x_2 = 4 \\
x_1^2 + (x_2 - 4)^2 = 25
\end{cases}$$

với chú ý tọa độ của điểm $A$ đều dương ta có tọa độ của $A$ là $\bigl(\sqrt{5},\; 4 + 2\sqrt{5}\bigr)$.

Vậy $y_{\min} = \sqrt{5} - (4 + 2\sqrt{5}) = -4 - \sqrt{5}$.

Đường tròn $(x_1 - 6)^2 + (x_2 - 3)^2 = 25$ cắt trục hoành tại các điểm $B$ và $C$ với các tọa độ tương ứng là $(2, 0)$ và $(10, 0)$. Vậy $y_{\max} = 2 - 0 = 2$.

### Nhận xét

Muốn làm tốt phương pháp này cần vẽ đồ thị nhanh, chính xác và phải biết cách lập luận trên đồ thị. Các hàm số thường gặp là:

1) $y = ax + b$ — có đồ thị là đường thẳng.
2) $y = (x_1 - a)^2 + (x_2 - b)^2,\; y \ge 0$ — có đồ thị là đường tròn tâm $(a, b)$ bán kính $\sqrt{y}$.
3) $y = ax^2 + bx + c,\; a \ne 0$ — có đồ thị là Parabol.
4) $xy = b,\; b \ne 0$ — có đồ thị là đường Hypecbol.

Các tính chất thường dùng là:

1. Đồ thị hàm số $y = f(x + a)$ là tịnh tiến đồ thị của hàm $y = f(x)$ theo trục $x$ một lượng $(-a)$.
2. Đồ thị hàm số $y = f(x) + b$ là tịnh tiến đồ thị của hàm $y = f(x)$ theo trục $y$ một lượng là $b$.

---

## Ví dụ 2

**Đề bài.** Tìm giá trị nhỏ nhất và lớn nhất của hàm số $F = 4x_1 + 6x_2$ với các điều kiện:

$$G = \begin{cases}
x_1 + x_2 \le 10 \\
x_1 + 4x_2 \ge 8 \\
0 \le x_1 \le 6 \\
0 \le x_2 \le 5.
\end{cases}$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/137/figures/fig-06-h2.svg' | relative_url }}" alt="Hình 2: Biểu diễn hình học miền G và các đường thẳng Fmax, Fmin trong Ví dụ 2">
  <figcaption>Hình 2</figcaption>
</figure>

**Lời giải.** Đồ thị miền $G$ được biểu diễn bằng miền gạch chéo trên hình 2. Hàm $x_2 = -\dfrac{2}{3}x_1 + \dfrac{F}{6}$ với $F$ là hằng số, có đồ thị là tịnh tiến đồ thị $\Delta$ của hàm $x_2 = -\dfrac{2}{3}x_1$ theo trục $x_2$ một lượng $F/6$. Do $F_{\min} \le F \le F_{\max}$ với $F = 4x_1 + 6x_2,\; (x_1, x_2) \in G$, nên $F_{\max}$ tương ứng với vị trí cao nhất, còn $F_{\min}$ tương ứng với vị trí đồ thị thấp nhất trong các đồ thị là tịnh tiến của $\Delta$ mà có điểm chung với miền gạch chéo.

Hệ số góc của các đường thẳng $x_2 = -\dfrac{2}{3}x_1$, $x_2 = -x_1 + 10$, $x_2 = -\dfrac{1}{4}x_1 + 2$ lần lượt là $\operatorname{tg}\alpha = -2/3$, $\operatorname{tg}\beta = -1$, $\operatorname{tg}\gamma = -1/4$. Vậy các góc $\alpha, \beta, \gamma$ đều tù và $\beta < \alpha < \gamma$ do hàm $y = \operatorname{tg} x$ tăng trong khoảng $(\pi/2, \pi)$. Từ đó vị trí đồ thị cao nhất là đi qua điểm $A$, vị trí đồ thị thấp nhất là đi qua điểm $B$. Dễ có tọa độ của điểm $A$ là $(5, 5)$, tọa độ của điểm $B$ là $(0, 2)$, nên:

$$F_{\max} = 4 \cdot 5 + 6 \cdot 5 = 50 \quad \text{và} \quad F_{\min} = 4 \cdot 0 + 6 \cdot 2 = 12.$$

---

## Ví dụ 3

**Đề bài.** Tìm giá trị lớn nhất và nhỏ nhất của hàm $y = |x_1 - 1| - x_2$ trên miền $G$:

$$G = \begin{cases}
x_1 + x_2 \ge 3 \\
3x_1 + 2x_2 \le 12 \\
x_1 \ge 0,\; x_2 \ge 0.
\end{cases}$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/137/figures/fig-06-h3.svg' | relative_url }}" alt="Hình 3: Biểu diễn hình học miền G và các đường gấp khúc x2 = |x1 - 1| - y trong Ví dụ 3">
  <figcaption>Hình 3</figcaption>
</figure>

**Lời giải.** Đồ thị miền $G$ là miền gạch chéo trên hình 3. Ứng với mỗi $y$, đồ thị hàm số $x_2 = |x_1 - 1| - y$ là tịnh tiến đồ thị $\Delta$ của hàm $x_2 = |x_1 - 1|$ theo trục $x_2$ đi một lượng $(-y)$. Do $(-y_{\max}) \le -y \le (-y_{\min})$ với $y = |x_1 - 1| - x_2,\; (x_1, x_2) \in G$, nên $y_{\min}$ tương ứng với vị trí đồ thị cao nhất, $y_{\max}$ tương ứng với vị trí đồ thị thấp nhất so với trục $x_2$ trong các đồ thị là tịnh tiến của $\Delta$ mà có điểm chung với miền gạch chéo. Vị trí đồ thị cao nhất là đi qua điểm $A$, vị trí đồ thị thấp nhất là đi qua điểm $B$. Tọa độ của các điểm $A$ và $B$ dễ dàng tìm được là $(0, 6)$ và $(4, 0)$. Do vậy:

$$y_{\min} = |0 - 1| - 6 = -5, \qquad y_{\max} = |4 - 1| - 0 = 3.$$

---

## Ví dụ 4

**Đề bài.** Tìm giá trị lớn nhất và nhỏ nhất của hàm $Z = x^2 + y^2$ với hệ điều kiện:

$$G = \begin{cases}
(x - 1)y \le 1 \\
x + y \ge 4 \\
0 \le x \le 5 \\
0 \le y \le 5.
\end{cases}$$

*(Chú thích: nguyên bản viết $(x-1)y < 1$, xét biên đóng để đạt cực trị.)*

**Lời giải.** Đồ thị miền $G$ là miền gạch chéo trên hình 4. Ứng với mỗi $Z \ge 0$, đồ thị $x^2 + y^2 = Z$ là đường tròn tâm $O(0, 0)$ bán kính $\sqrt{Z}$. Để tìm $Z_{\max}$, ta xác định đường tròn tâm $O(0, 0)$ bán kính lớn nhất và có điểm chung với miền gạch chéo. Dễ dàng thấy đường tròn như thế là đi qua điểm $A$ hoặc $N$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/137/figures/fig-06-h4.svg' | relative_url }}" alt="Hình 4: Biểu diễn hình học miền G giới hạn bởi hypebol và các đường thẳng trong Ví dụ 4">
  <figcaption>Hình 4</figcaption>
</figure>

Giải hệ

$$\begin{cases}
y = 5 \\
(x - 1)y = 1
\end{cases}$$

ta có tọa độ của điểm $A$ là $(6/5,\, 5)$. Tương tự tọa độ của $N$ là $(5,\, 1/4)$.

Có $Z_A = (6/5)^2 + 5^2 = 26,44$ và $Z_N = 5^2 + (1/4)^2 = 25\dfrac{1}{16}$. Vậy đường tròn cần tìm là đi qua điểm $A$ và có:

$$Z_{\max} = Z_A = 26,44.$$

Để tìm $Z_{\min}$ ta xác định đường tròn tâm $(0, 0)$ có điểm chung với miền gạch chéo và có bán kính bé nhất. Để xác định tọa độ của các điểm $B$ và $M$ ta giải hệ phương trình

$$\begin{cases}
x + y = 4 \\
(x - 1)y = 1.
\end{cases}$$

Với chú ý hoành độ của $B$ bé hơn hoành độ của điểm $M$ ta có

$$B\left(\frac{5 - \sqrt{5}}{2},\; \frac{3 + \sqrt{5}}{2}\right) \quad \text{và} \quad M\left(\frac{5 + \sqrt{5}}{2},\; \frac{3 - \sqrt{5}}{2}\right).$$

Gọi $O_1$ là điểm giữa của đoạn $CQ$, tọa độ của $C$ và $Q$ là $(0, 4)$ và $(4, 0)$ nên $O_1$ có tọa độ là $(2, 2)$. Do $\dfrac{5 - \sqrt{5}}{2} < 2$, nên điểm $C$ và $B$ nằm cùng phía đối với điểm $O_1$. Lại do $\triangle OCQ$ cân, nên $OO_1 \perp CQ$, và theo định lý về hình chiếu và đường xiên, ta có trong miền $ABCD$ điểm $B$ gần gốc tọa độ nhất. Lý luận tương tự, ta có trong miền $QMNP$ thì điểm $M$ gần gốc tọa độ nhất. Nhưng có $Z_B = 11 - \sqrt{5}$, $Z_M = 11 + \sqrt{5}$, nên đường tròn cần xác định là đi qua điểm $B$ và có

$$Z_{\min} = Z_B = 11 - \sqrt{5}.$$

---

## Ví dụ 5

**Đề bài.** Tìm giá trị bé nhất và lớn nhất của hàm số $y = -2x_1 - x_2 + x_1^2$ với hệ điều kiện:

$$G = \begin{cases}
2x_1 + 3x_2 \le 6 \\
2x_1 + x_2 \le 4 \\
x_1 \ge 0,\; x_2 \ge 0.
\end{cases}$$

*(Bài 8 trong mục «Đề ra kỳ này» – Báo THVTT số 101).*

**Lời giải.** Đồ thị của $G$ là miền gạch chéo trên hình 5. Với mỗi hằng số $y$, đồ thị hàm số $x_2 = x_1^2 - 2x_1 - y$ là tịnh tiến đồ thị parabol $\Delta$ của hàm $x_2 = x_1^2 - 2x_1$ theo trục $x_2$ một lượng $(-y)$. Để tìm $y_{\min}$ ta xác định vị trí đồ thị cao nhất trong các đồ thị là tịnh tiến của $\Delta$ mà có điểm chung với đồ thị của miền $G$. Đồ thị cần tìm tiếp xúc với đường thẳng $2x_1 + 3x_2 = 6$ tại điểm $A$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/137/figures/fig-06-h5.svg' | relative_url }}" alt="Hình 5: Biểu diễn hình học miền G và các parabol cực trị trong Ví dụ 5">
  <figcaption>Hình 5</figcaption>
</figure>

Để tìm giá trị hoành độ của $A$ ta giải phương trình có nghiệm kép:

$$-\frac{2}{3}x_1 + 2 = x_1^2 - 2x_1 - y_{\min}.$$

Ta có $x_1 = 2/3$ và đồng thời có $y_{\min} = -22/9$. Do $A$ thuộc đường thẳng $2x_1 + 3x_2 = 6$, nên ta có tung độ của $A$ là $x_2 = 14/9$. Để tìm $y_{\max}$ ta xác định vị trí đồ thị thấp nhất trong các đồ thị là tịnh tiến của $\Delta$ và có điểm chung với miền gạch chéo. Dễ thấy vị trí đồ thị cần tìm là đi qua điểm $O(0, 0)$ hoặc $B(2, 0)$ và có $y_{\max} = 0$.
