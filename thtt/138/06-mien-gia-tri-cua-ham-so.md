---
layout: thtt_article
title: "Miền giá trị của hàm số"
slug: "06-mien-gia-tri-cua-ham-so"
section: "Tìm hiểu sâu toán học phổ thông"
author: "Lê Thống Nhất"
issue: 138
month: "7–8"
year: 1984
magazine_pages: "10–12"
lang: vi
permalink: /thtt/138/06-mien-gia-tri-cua-ham-so/
---

Ở phổ thông các bạn học 3 phương pháp cho một hàm số $y = f(x)$: cho bởi đồ thị, cho bởi bảng và cho bởi biểu thức đại số. Miền xác định của hàm số là tất cả các giá trị của đối số $x$ mà tương ứng xác định duy nhất giá trị của hàm số $f(x)$. Việc tìm miền xác định của hàm số, nhất là khi hàm số cho bởi các biểu thức đại số chắc là các bạn đã làm quen nhiều. Thí dụ trong kỳ thi đại học tháng 6 năm 1970:

«Tìm miền xác định của các hàm số:

$$y = \frac{1}{\sqrt{-x^2 + 4x + 5}} + \lg(x^2 - 3x + 2)$$

$$y = \sqrt{\log_{0{,}8}\frac{2x + 1}{x + 5} - 2}.»$$

Thực chất của những bài loại này là các bạn tìm các giá trị của đối số để tất cả các biểu thức đại số đã cho là có nghĩa (xác định).

Trong trường hợp hàm số cho bởi các biểu thức đại số thì còn một vấn đề nữa mà các bạn cần quan tâm đó là *miền giá trị của hàm số*. Miền giá trị của hàm số tức là những giá trị có thể nhận được của hàm số $y$ để có giá trị của đối số $x$ lập tương ứng với nó. Thí dụ hàm số $y = x^2$ thì miền giá trị là $y \ge 0$: vì với mọi giá trị của $x$ đều tương ứng với giá trị của hàm số $y = x^2 \ge 0$ và ngược lại với bất cứ giá trị nào của $y \ge 0$ đều tồn tại giá trị của $x$ sao cho $x^2 = y$. Một thí dụ nữa là hàm số $y = \sin x$ thì miền giá trị là $-1 \le y \le 1$, vì với mọi giá trị của $x$ ta có $-1 \le y = \sin x \le 1$ và với bất cứ giá trị nào của $-1 \le y \le 1$ thì đều tồn tại giá trị của $x$ sao cho $\sin x = y$. Vậy khi hàm số cho bởi biểu thức đại số thì miền giá trị của nó chính là tất cả các giá trị của $y$ để phương trình $y = f(x)$ có nghiệm đối với ẩn $x$. Do đó khi chúng ta đi tìm miền giá trị của hàm số, chính là đưa đến việc tìm tham số $y$ thỏa mãn cho phương trình $y = f(x)$ có nghiệm với ẩn $x$.

**Thí dụ 1.** Tìm miền giá trị của hàm số:

$$y = \frac{x + 1}{x^2 + x + 1}.$$

Do $x^2 + x + 1 > 0$ nên ta có phương trình tương đương:

$$y(x^2 + x + 1) = x + 1 \iff yx^2 - (1 - y)x + y - 1 = 0.$$

Phương trình bậc 2 đối với ẩn $x$ muốn có nghiệm thì:

$$\begin{aligned}
\Delta = (1 - y)^2 - 4y(y - 1) \ge 0 &\iff (y - 1)(-1 - 3y) \ge 0 \\
&\iff (y - 1)\left(y + \frac{1}{3}\right) \le 0 \\
&\iff -\frac{1}{3} \le y \le 1.
\end{aligned}$$

Vậy miền giá trị của hàm số là $-\dfrac{1}{3} \le y \le 1$.

Từ đó các bạn có thể suy ra kết quả của các bài toán sau (các bạn thử suy ra xem!):

- *Bài toán 1a:* Tìm giá trị lớn nhất và nhỏ nhất của hàm số $y = \dfrac{x + 1}{x^2 + x + 1}$.
- *Bài toán 1b:* Tìm các góc $\alpha$ thỏa mãn $\sin\alpha = \dfrac{x + 1}{x^2 + x + 1}$ với giá trị nào đó của $x$.

Bây giờ các bạn xét thí dụ phức tạp hơn:

**Thí dụ 2.** Tìm miền giá trị của hàm số:

$$y = \cos 2x - \sin^2 x + \cos x.$$

Ta biến đổi:

$$\begin{aligned}
y &= \cos 2x - \sin^2 x + \cos x \\
&= 2\cos^2 x - 1 - 1 + \cos^2 x + \cos x \\
&= 3\cos^2 x + \cos x - 2.
\end{aligned}$$

Đến đây tôi hướng dẫn các bạn theo 2 phương pháp.

*Phương pháp 1:* Tìm giá trị của $y$ để phương trình đối với $x$ có nghiệm:

$$3\cos^2 x + \cos x - 2 - y = 0.$$

Đặt $X = \cos x$ thì dẫn đến bài toán tìm giá trị của $y$ để phương trình bậc 2 đối với ẩn $X$ có nghiệm thỏa mãn $-1 \le X \le 1$. Ta có phương trình:

$$3X^2 + X - (2 + y) = 0.$$

Xét tam thức bậc 2: $f(X) = 3X^2 + X - (2 + y)$. Điều kiện để $f(X) = 0$ có nghiệm thỏa mãn $-1 \le X \le 1$ (lưu ý hoành độ đỉnh $-\dfrac{1}{6} \in [-1, 1]$) là:

$$\left[\begin{aligned}
&\begin{cases} \Delta \ge 0 \\ f(-1) \ge 0 \\ f(1) \ge 0 \end{cases} \\
&f(-1)\cdot f(1) \le 0
\end{aligned}\right.
\iff
\left[\begin{aligned}
&\begin{cases} 1 + 12(2 + y) \ge 0 \\ -y \ge 0 \\ 2 - y \ge 0 \end{cases} \\
&-y(2 - y) \le 0
\end{aligned}\right.
\iff
\left[\begin{aligned}
&\begin{cases} 25 + 12y \ge 0 \\ y \le 0 \\ y \le 2 \end{cases} \\
&0 \le y \le 2
\end{aligned}\right.
\iff
\left[\begin{aligned}
&-\frac{25}{12} \le y \le 0 \\
&0 \le y \le 2
\end{aligned}\right.
\iff -\frac{25}{12} \le y \le 2.$$

Vậy miền giá trị của hàm số là $-\dfrac{25}{12} \le y \le 2$.

*Phương pháp 2:* Đặt $X = \cos x$ ta có $y = 3X^2 + X - 2$.

Vẽ đồ thị của $y = 3X^2 + X - 2$ ta được một parabol như hình vẽ, từ đó miền giá trị của $y = 3X^2 + X - 2$ chính là $y \ge -\dfrac{25}{12}$ nếu $X$ nhận mọi giá trị tùy ý. Nhưng ở đây $X = \cos x$ nên $-1 \le X \le 1$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/138/figures/fig-06-h1.svg' | relative_url }}" alt="Đồ thị parabol y = 3X^2 + X - 2 giới hạn trên đoạn [-1, 1]">
  <figcaption>Đồ thị hàm số $y = 3X^2 + X - 2$ trên đoạn $-1 \le X \le 1$</figcaption>
</figure>

Ta xét đồ thị giới hạn trên đoạn $-1 \le X \le 1$. Từ đó ta thấy ngay khi $-1 \le X \le 1$ thì $-\dfrac{25}{12} \le y \le 2$. Vậy miền giá trị của hàm số là $-\dfrac{25}{12} \le y \le 2$.

Những vấn đề xoay quanh phương pháp 2 tôi có dịp sẽ trở lại với các bạn ở một bài báo sau. Từ đó các bạn có thể thấy kết quả và phương pháp làm các bài toán:

- *Bài toán 2a:* Tìm giá trị lớn nhất và nhỏ nhất của hàm số $y = \cos 2x - \sin^2 x + \cos x$.
- *Bài toán 2b:* Chứng minh rằng $-\dfrac{25}{12} \le \cos 2x - \sin^2 x + \cos x \le 2$.
- *Bài toán 2c:* Biết rằng góc $\alpha$ của một tam giác thỏa mãn $\tan\alpha + \cot\alpha = \cos 2x - \sin^2 x + \cos x$ với $x$ là một góc nào đó. Chứng minh $\alpha$ là một góc tù.

Bây giờ các bạn làm quen với cách phát biểu khác của bài toán tìm miền giá trị của hàm số.

**Thí dụ 3.** Cho hàm số:

$$y = \frac{x + m + 1}{x^2 + m^2 + x + m + 1}.$$

Tìm những điểm trên trục tung mà đồ thị của hàm số không đi qua với mọi giá trị của tham số $m$.

Ta hãy tìm những điểm của trục tung mà đồ thị của hàm số có thể đi qua. Đó chính là những điểm có hoành độ $x = 0$ (vì điểm nằm trên trục tung) và có tung độ là $y = \dfrac{m + 1}{m^2 + m + 1}$ (vì điểm nằm trên đồ thị của hàm số $y = \dfrac{x + m + 1}{x^2 + m^2 + x + m + 1}$). Ta thấy miền giá trị của $y = \dfrac{m + 1}{m^2 + m + 1}$ là $-\dfrac{1}{3} \le y \le 1$ (xem thí dụ 1). Vậy tung độ của những điểm trên trục tung mà đồ thị có thể đi qua phải thỏa mãn $-\dfrac{1}{3} \le y \le 1$. Nên những điểm của trục tung mà đồ thị hàm số không đi qua với mọi giá trị của $m$ là: $y > 1$ hoặc $y < -\dfrac{1}{3}$.

Vậy bài toán này thực chất bắt ta phải tìm được miền giá trị của hàm số $y = \dfrac{m + 1}{m^2 + m + 1}$ (đối số $m$) để từ đó suy ra kết quả bài toán ban đầu.

**Thí dụ 4.** Giải phương trình:

$$\cos\pi x = x^2 - 4x + 5.$$

Ở đây ta xét 2 hàm số: $y_1 = \cos\pi x$ và $y_2 = x^2 - 4x + 5$.

Ta có: $y_1 = \cos\pi x \le 1$ và $y_2 = x^2 - 4x + 5 = (x - 2)^2 + 1 \ge 1$. Ta thấy ngay miền giá trị của chúng là $y_1 \le 1$ và $y_2 \ge 1$. Đề cho $y_1 = y_2$ suy ra chỉ có thể là $y_1 = y_2 = 1$.

Vậy phương trình tương đương với:

$$\begin{cases} \cos\pi x = 1 \\ x^2 - 4x + 5 = 1 \end{cases} \iff x = 2.$$

Tóm lại nghiệm của phương trình là $x = 2$.

---

Cuối cùng xin các bạn hãy luyện tập bằng các bài tập sau:

- **Bài tập 1.** Tìm miền giá trị của hàm số $y = \dfrac{-\cos x}{2\cos^2 x - 1}$.
- **Bài tập 2.** Giải hệ phương trình:
  $$\begin{cases} \tan^2 x + \cot^2 x = 2\sin^2 y \\ \sin^2 y + \cos^2 z = 1. \end{cases}$$
- **Bài tập 3.** Giải phương trình: $\sqrt{2 + \cos^2 2x} = \sin 3x - \cos 3x$.
- **Bài tập 4.** Đường tiệm cận đứng của đồ thị hàm số $y = \dfrac{x + 1}{x - 1}$ chỉ có thể bị parabol $y = x^2 + 4mx + m^2$ cắt ở những điểm nào? Với $m$ là tham số tùy ý.
- **Bài tập 5.** Với $x \ge 0$ thì hàm số $y = \dfrac{1 + x^2}{1 + x}$ đạt giá trị nhỏ nhất bằng bao nhiêu?
- **Bài tập 6.** Chứng minh rằng với mọi $x$ thì $\dfrac{x^2}{x^4 + 1} \le \dfrac{1}{2}$.

Chúc các bạn thành công.
