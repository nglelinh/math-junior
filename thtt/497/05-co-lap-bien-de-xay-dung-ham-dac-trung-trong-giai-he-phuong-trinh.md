---
layout: thtt_article
title: "Cô lập biến để xây dựng hàm đặc trưng trong giải hệ phương trình"
slug: 05-co-lap-bien-de-xay-dung-ham-dac-trung-trong-giai-he-phuong-trinh
section: "Diễn đàn toán học"
author: "Lê Viết Thắng (Phòng GD&ĐT Kỳ Sơn, Nghệ An)"
issue: 497
month: "11"
year: 2018
magazine_pages: "12–15"
pages: [16, 17, 18, 19]
lang: vi
permalink: /thtt/497/05-co-lap-bien-de-xay-dung-ham-dac-trung-trong-giai-he-phuong-trinh/
---

<figure class="thtt-fig">
<img src="{{ '/public/thtt/497/photos/header-dien-dan-toan-hoc.webp' | relative_url }}" alt="Mục Diễn đàn dạy học Toán">
</figure>

Hệ phương trình là một chủ đề hay và khó được sử dụng khai thác nhiều trong các kỳ thi chọn học sinh giỏi đến cả những kỳ thi Đại học, Cao đẳng. Có nhiều cách để giải hệ phương trình đã được đề cập tới. Sau đây tôi xin trình bày kỹ thuật *"cô lập biến xây dựng hàm đặc trưng trong giải hệ phương trình"*.

**Thí dụ 1.** *Giải hệ phương trình:*

$$\begin{cases} 2x^2 + x + \sqrt{x+2} = 2y^2 + y + \sqrt{2y+1} & (1) \\ x^2 + 2y^2 - 2x + y - 2 = 0. & (2) \end{cases}$$

**Phân tích.** Nhìn vào hai phương trình của hệ ta thấy phương trình $(1)$ xuất hiện hai căn thức là $\sqrt{x+2}$ và $\sqrt{2y+1}$. Liệu hai căn thức này có liên quan đến nhau? Mặt khác phương trình thứ $(2)$ xuất hiện dạng tam thức bậc hai nhưng việc phân tích $\Delta$ thành chính phương có vẻ không ổn! Vậy ta có thể dựa vào hai căn thức này để làm điểm tựa chăng? Thật vậy, ta sẽ tìm hàm đặc trưng bằng việc đưa phương trình $(2)$ về sự cô lập giữa các biến: $x^2 - 2x = -2y^2 - y + 2$. Lúc này trừ từng vế của hai phương trình ta được:

$$(x+2)^2 + \sqrt{x+2} - (x+2) = (2y+1)^2 + \sqrt{2y+1} - (2y+1).$$

Rõ ràng hàm đặc trưng đã xuất hiện, đó là: $f(t) = t^4 + t - t^2$.

**Lời giải.** ĐK: $\begin{cases} x \ge -2 \\ y \ge -\dfrac{1}{2}. \end{cases}$ Hệ phương trình đã cho tương đương với

$$\begin{cases} 2x^2 + x + \sqrt{x+2} = 2y^2 + y + \sqrt{2y+1} & (1) \\ x^2 - 2x = -2y^2 - y + 2. & (2) \end{cases}$$

Trừ từng vế hai phương trình ta được:

$$(x+2)^2 + \sqrt{x+2} - (x+2) = (2y+1)^2 + \sqrt{2y+1} - (2y+1). \qquad (3)$$

Xét hàm số $f(t) = t^4 + t - t^2$. Ta có $f'(t) = 4t^3 - 2t + 1$.
Rõ ràng $f'(t) \ge \dfrac{9 - 2\sqrt{6}}{9} > 0 \; \forall t \in (0; +\infty)$, hàm số đồng biến nên

$$(3) \Leftrightarrow \sqrt{x+2} = \sqrt{2y+1} \Leftrightarrow x = 2y - 1.$$

Thay vào phương trình $(2)$ của hệ ta có: $6y^2 - 7y + 1 = 0 \Leftrightarrow \left[\begin{aligned} y &= 1 \\ y &= \frac{1}{6}. \end{aligned}\right.$

Với $y = 1 \Rightarrow x = 1$; với $y = \dfrac{1}{6} \Rightarrow x = -\dfrac{2}{3}$. Các giá trị tìm được thỏa mãn ĐK.
Vậy hệ phương trình có hai nghiệm $(x; y)$ là $(1; 1)$ và $\left(-\dfrac{2}{3}; \dfrac{1}{6}\right)$.

---

**Thí dụ 2.** *Giải hệ phương trình:*

$$\begin{cases} y^3 + 3xy - 17x + 27 = x^3 - 3x^2 + 13y & (1) \\ x^2 + y^2 + xy - 6y - 5x + 10 = 0. & (2) \end{cases}$$

**Phân tích.** Nhìn thoáng qua thì phương trình $(1)$ của hệ có dạng hàm bậc ba quen thuộc. Nhưng chỉ có điều sự xuất hiện của biểu thức $3xy$ làm mất đi sự độc lập giữa hai biến, vậy nên ta tìm cách làm mất đi biểu thức đó. Nhận thấy rằng trong phương trình $(2)$ cũng xuất hiện biểu thức $xy$ và đây chính là chìa khóa của vấn đề.

**Lời giải.** Lấy phương trình $(1)$ trừ đi phương trình $(2)$ đã nhân với $3$ vế theo vế ta được phương trình:

$$y^3 - 3y^2 + 5y - 3 = x^3 + 2x \Leftrightarrow (y-1)^3 + 2(y-1) = x^3 + 2x.$$

Xét hàm số $f(t) = t^3 + 2t$. Ta có $f'(t) = 3t^2 + 2 > 0 \; \forall t \in \mathbb{R}$, do đó $f$ là hàm đồng biến trên $\mathbb{R}$. Vậy phương trình tương đương với $x = y - 1$. Thay vào một trong hai phương trình suy ra nghiệm tìm được là: $(x; y) = (1; 2)$; $\left(\dfrac{5}{3}; \dfrac{8}{3}\right)$.

---

**Thí dụ 3.** *Giải hệ phương trình:*

$$\begin{cases} (y+1)^2 + y\sqrt{y^2+1} = x + \dfrac{3}{2} & (1) \\ x + \sqrt{x^2-2x+5} = 1 + 2\sqrt{2x-4y+2}. & (2) \end{cases}$$

**Phân tích.** Phương trình thứ $(2)$ của hệ có xuất hiện hai căn thức trong đó một căn thức có sự độc lập là $\sqrt{x^2-2x+5}$ và căn thức còn lại không có sự độc lập. Tuy nhiên biểu thức trong căn $2x - 4y + 2$ lại có ẩn $x$ bậc nhất. Ở phương trình $(1)$ mặc dù có sự độc lập biến giữa hai vế của phương trình nhưng sự chênh lệch biến làm cho hệ phương trình trở nên "bí ẩn" hơn. Vậy ẩn $x$ ở phương trình $(1)$ và ẩn $x$ biểu thức $2x - 4y + 2$ có sự liên hệ nào chăng? Liệu rằng dùng phép thế có phát huy được tác dụng?

**Lời giải.** ĐK: $2x - 4y + 2 \ge 0$. Khi đó $(1) \Leftrightarrow 2x = 2y^2 + 4y - 1 + 2y\sqrt{y^2+1}$, thế vào phương trình thứ $(2)$ của hệ ta được:

$$x + \sqrt{x^2-2x+5} = 1 + 2\sqrt{2y^2+1+2y\sqrt{y^2+1}}$$

$$\Leftrightarrow (x-1) + \sqrt{(x-1)^2+4} = 2\sqrt{\left(y+\sqrt{y^2+1}\right)^2}$$

$$\Leftrightarrow (x-1) + \sqrt{(x-1)^2+4} = 2\left(y+\sqrt{y^2+1}\right)$$

$$\Leftrightarrow (x-1) + \sqrt{(x-1)^2+4} = 2y + \sqrt{(2y)^2+4}. \qquad (3)$$

Xét hàm số $f(t) = t + \sqrt{t^2+4}$. Ta có $f'(t) = 1 + \dfrac{t}{\sqrt{t^2+4}} > 0 \; \forall t \in \mathbb{R}$.
Do đó hàm số đồng biến trên $\mathbb{R}$. Vậy $(3) \Leftrightarrow x - 1 = 2y \Leftrightarrow x = 2y + 1$. Thay vào $(1)$ ta được:

$$(y+1)^2 + y\sqrt{y^2+1} = 2y + \frac{5}{2} \Leftrightarrow y\sqrt{y^2+1} = \frac{3}{2} - y^2$$

$$\Rightarrow y^2(y^2+1) = \frac{9}{4} - 3y^2 + y^4 \Rightarrow 4y^2 = \frac{9}{4} \Leftrightarrow y^2 = \frac{9}{16} \Leftrightarrow y = \pm\frac{3}{4}.$$

Với $y = \dfrac{3}{4} \Rightarrow x = \dfrac{5}{2}$; $y = -\dfrac{3}{4} \Rightarrow x = -\dfrac{1}{2}$ (thỏa mãn ĐK). Vậy hệ phương trình có hai nghiệm $(x; y)$ là $\left(\dfrac{5}{2}; \dfrac{3}{4}\right)$ và $\left(-\dfrac{1}{2}; -\dfrac{3}{4}\right)$.

---

**Thí dụ 4.** *Giải hệ phương trình:*

$$\begin{cases} x^3(4y^2+1) + 2(x^2+1)\sqrt{x} = 6 & (1) \\ x^2 y\left(2 + 2\sqrt{4y^2+1}\right) = x + \sqrt{x^2+1}. & (2) \end{cases}$$

**Phân tích.** Phương trình thứ $(2)$ của hệ có hai biểu thức trong căn là $(4y^2+1)$ và $(x^2+1)$ hé lộ hàm đặc trưng cần lập. Tuy nhiên chưa có sự độc lập giữa các biến khi ở vế trái còn nhân thêm một lượng $x^2$. Vậy ta có thể cô lập vế trái bằng việc chia cả hai vế cho $x^2$?

**Lời giải.** ĐK: $x \ge 0$. Nhận thấy rằng $x = 0$ không phải là nghiệm của hệ nên ta chia cả hai vế của phương trình $(2)$ cho $x^2$ ta được:

$$2y + 2y\sqrt{(2y)^2+1} = \frac{1}{x} + \frac{1}{x}\sqrt{\left(\frac{1}{x}\right)^2+1}. \qquad (3)$$

Xét hàm số $f(t) = t + t\sqrt{t^2+1}$. Ta có $f'(t) = 1 + \sqrt{t^2+1} + \dfrac{t^2}{\sqrt{t^2+1}} > 0 \; \forall t \in \mathbb{R}$.
Hàm số đồng biến trên $\mathbb{R}$, nên $(3) \Leftrightarrow 2y = \dfrac{1}{x}$. Thay vào phương trình $(1)$ ta được:

$$x^3\left(\frac{1}{x^2}+1\right) + 2(x^2+1)\sqrt{x} = 6 \Leftrightarrow x + x^3 + 2(x^2+1)\sqrt{x} = 6. \qquad (4)$$

Nếu đặt ẩn phụ $z = \sqrt{x}$ ta sẽ đưa phương trình $(4)$ về dạng bậc $6$, việc xử lí nó không phải là việc dễ dàng. Đến đây dùng phương pháp hàm số cho thấy hiệu quả tối ưu. Xét hàm số $g(x) = x + x^3 + 2(x^2+1)\sqrt{x}, \; x \ge 0$. Ta có

$$g'(x) = 3x^2 + 1 + 4x\sqrt{x} + 2\frac{x^2+1}{\sqrt{x}} > 0 \; \forall x > 0.$$

Do đó hàm số đồng biến trên $[0; +\infty)$. Nhận thấy $g(1) = 6$ suy ra $x = 1$ là nghiệm của phương trình $(4)$. Với $x = 1 \Rightarrow y = \dfrac{1}{2}$. Vậy hệ có nghiệm duy nhất $(x; y) = \left(1; \dfrac{1}{2}\right)$.

---

**Thí dụ 5.** *Giải hệ phương trình:*

$$\begin{cases} \left(\sqrt{x^2+1} - 3x^2 y + 2\right)\left(\sqrt{4y^2+1} + 1\right) = 8x^2 y^3 & (1) \\ x^2 y - x + 2 = 0. & (2) \end{cases}$$

**Phân tích.** Ta nhận thấy hệ phương trình trên có nét khá giống với hệ phương trình trong thí dụ 4, lúc này sự cô lập các ẩn phương trình được đặt lên hàng đầu. Phương trình $(2)$ quá đơn giản nên việc tìm hàm số đặc trưng được ưu tiên hơn cho phương trình $(1)$ bởi nó chứa nhiều phép biến đổi hơn. Vậy cô lập ẩn như thế nào để xuất hiện hàm đặc trưng? Nếu ta thực hiện phép khai triển ở vế trái của phương trình $(1)$ thì sự phụ thuộc giữa các ẩn lại càng "gia tăng" hơn. Bởi vậy ta sẽ biến đổi như sau:

**Lời giải.** Rõ ràng $y = 0$ không là nghiệm của $(1) \Rightarrow y \neq 0 \Rightarrow \sqrt{4y^2+1} - 1 \neq 0$. Vậy

$$(1) \Leftrightarrow \left(\sqrt{x^2+1} - 3x^2 y + 2\right)\frac{4y^2}{\sqrt{4y^2+1}-1} = 8x^2 y^3$$

$$\Leftrightarrow \sqrt{x^2+1} - 3x^2 y + 2 = 2x^2 y\left(\sqrt{4y^2+1} - 1\right).$$

Do $x = 0$ không phải là nghiệm của hệ, chia hai vế của phương trình trên cho $x^2$ ta được:

$$\frac{1}{x^2}\sqrt{x^2+1} + \frac{2}{x^2} = 2y\sqrt{4y^2+1} + y, \qquad (3)$$

suy ra $y > 0$. Các ẩn trong phương trình đã được cô lập nhưng hàm đặc trưng thì vẫn chưa xuất hiện... Phương trình $(2)$ của hệ có vai trò gì chăng?

Ta có $(2) \Leftrightarrow \dfrac{2}{x^2} = -y + \dfrac{1}{x}$, suy ra $x > 0$. Thay vào $(3)$ ta có:

$$\frac{1}{x}\sqrt{\left(\frac{1}{x}\right)^2+1} + \frac{1}{x} = 2y\sqrt{(2y)^2+1} + 2y.$$

Xét hàm số $f(t) = t\sqrt{t^2+1} + t$. Làm tương tự như thí dụ 4 ta được hệ có nghiệm duy nhất $(x; y) = \left(4; \dfrac{1}{8}\right)$.

---

**Thí dụ 6.** *Giải hệ phương trình:*

$$\begin{cases} \left(x+\sqrt{x^2+4}\right)\left(y+\sqrt{y^2+1}\right) = 2 & (1) \\ 27x^6 = x^3 - 8y + 2. & (2) \end{cases}$$

**Phân tích.** Nếu thực hiện phép khai triển trong phương trình $(1)$ thì sự ràng buộc giữa các ẩn lại khá rõ ràng. Nhận thấy rằng $y - \sqrt{y^2+1} \neq 0, \; \forall y \in \mathbb{R}$, do vậy ta có lời giải như sau:

**Lời giải.** Ta có:

$$(1) \Leftrightarrow \left(x+\sqrt{x^2+4}\right) = 2\left(\sqrt{y^2+1}-y\right) \quad \left(\text{do } y - \sqrt{y^2+1} \neq 0, \; \forall y \in \mathbb{R}\right)$$

$$\Leftrightarrow x + \sqrt{x^2+4} = -2y + \sqrt{(-2y)^2+4}.$$

Xét hàm số $f(t) = t + \sqrt{t^2+4}$. Ta có $f'(t) = 1 + \dfrac{t}{\sqrt{t^2+4}} = \dfrac{\sqrt{t^2+4}+t}{\sqrt{t^2+4}} > \dfrac{|t|+t}{\sqrt{t^2+4}} \ge 0$.
Hàm số đồng biến trên $\mathbb{R}$ nên $(1) \Leftrightarrow x = -2y$, thay vào $(2)$ ta được: $27x^6 = x^3 + 4x + 2$ $(3)$.

Đến đây việc nhẩm nghiệm sẽ gặp rất nhiều khó khăn do đó hướng phân tích thành nhân tử để giải phương trình $(3)$ có dấu hiệu khó khăn. Nếu lấy căn bậc ba cả hai vế ta thấy rằng vế trái có bậc hai và biểu thức trong căn ở vế phải có bậc là ba cho phép ta nghĩ tới việc xây dựng hàm đặc trưng để giải quyết bài toán. Thật vậy:

$$(3) \Leftrightarrow 3x^2 = \sqrt[3]{x^3+4x+2} \Leftrightarrow (x+1)^3 + (x+1) = x^3 + 4x + 2 + \sqrt[3]{x^3+4x+2}. \qquad (4)$$

Xét hàm số $g(t) = t^3 + t$. Ta có $g'(t) = 3t^2 + 1 > 0 \; \forall t$. Hàm số đồng biến nên

$$(4) \Leftrightarrow x + 1 = \sqrt[3]{x^3+4x+2} \Leftrightarrow 3x^2 - x - 1 = 0 \Leftrightarrow \left[\begin{aligned} x &= \frac{1+\sqrt{13}}{6} \\ x &= \frac{1-\sqrt{13}}{6}. \end{aligned}\right.$$

- Với $x = \dfrac{1+\sqrt{13}}{6} \Rightarrow y = \dfrac{-1-\sqrt{13}}{12}$.
- Với $x = \dfrac{1-\sqrt{13}}{6} \Rightarrow y = \dfrac{\sqrt{13}-1}{12}$.

Vậy hệ phương trình đã cho có hai nghiệm $(x; y)$ là: $\left(\dfrac{1+\sqrt{13}}{6}; \dfrac{-1-\sqrt{13}}{12}\right)$; $\left(\dfrac{1-\sqrt{13}}{6}; \dfrac{\sqrt{13}-1}{12}\right)$.

---

Việc cô lập ẩn ở các phương trình để tìm hàm đặc trưng trong các thí dụ trên tỏ ra hiệu quả trong việc giải các hệ phương trình mà cách thông thường khó có thể thực hiện được. Sau đây là một số bài tập áp dụng:

**Giải các hệ phương trình sau:**

1. $\begin{cases} \left(x+\sqrt{1+x^2}\right)\left(y+\sqrt{1+y^2}\right) = 1 \\ x\sqrt{x-2xy+1} = 4xy + 6x + 1. \end{cases}$
2. $\begin{cases} x + \sqrt{x^2-2x+5} = 3y + \sqrt{y^2+4} \\ x^2 - y^2 - 3x + 3y + 1 = 0. \end{cases}$
3. $\begin{cases} x^3 - 3x^2 + 2 = \sqrt{y^3+3y^2} \\ 3\sqrt{x-2} = \sqrt{y^2+8y}. \end{cases}$
