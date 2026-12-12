---
layout: thtt_article
title: "Một số biện pháp rèn luyện tư duy cho học sinh khi giải bài tập hệ phương trình"
slug: "04-mot-so-bien-phap-ren-luyen-tu-duy-giai-he-phuong-trinh"
section: "Diễn đàn dạy học toán"
author: "Trần Như Ngọc (GV THCS Thuận An, TX. Long Mỹ, Hậu Giang), Mai Hoàn Hảo (GV THPT Long Mỹ, TX. Long Mỹ, Hậu Giang)"
issue: 554
month: 8
year: 2023
magazine_pages: "13–19"
pages: "13–19"
lang: vi
permalink: /thtt/554/04-mot-so-bien-phap-ren-luyen-tu-duy-giai-he-phuong-trinh/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/554/photos/sec-dien-dan.webp' | relative_url }}" alt="Chuyên mục Diễn đàn dạy học toán">
</figure>

Bài tập giải hệ phương trình là một nội dung quan trọng trong chương trình Toán phổ thông và thường xuất hiện trong các kỳ thi tuyển sinh vào lớp 10 chuyên, thi học sinh giỏi. Tuy nhiên, nếu chỉ hướng dẫn học sinh áp dụng máy móc các phương pháp quen thuộc (thế, cộng đại số, đặt ẩn phụ) thì các em dễ gặp lúng túng trước các hệ phương trình không mẫu mực. Bài viết trình bày bốn biện pháp sư phạm nhằm rèn luyện tư duy hình học, kỹ năng nhận diện đặc điểm giả thiết, khả năng kết nối kiến thức cũ và tư duy biện chứng, phê phán cho học sinh khi giải bài tập hệ phương trình.

## 1.1. Biện pháp 1: Quan tâm đúng mức đến việc sử dụng hình học trong giải hệ phương trình

Việc liên hệ đại số với hình học giúp học sinh hình dung trực quan nghiệm của hệ phương trình như tọa độ giao điểm của các đường, từ đó phát hiện hướng biến đổi ngắn gọn hoặc loại trừ các trường hợp thừa.

### Thí dụ 1

Giải hệ phương trình:

$$
\begin{cases}
x^4 - x^3 y + x^2 y^2 = 1 \\
x^3 y - x^2 + xy = 1 \quad (*)
\end{cases} \quad (I)
$$

**Phân tích bằng công cụ hình học:** Sử dụng phần mềm GeoGebra 5 vẽ đồ thị $(C_2)$ của phương trình $(*)$: $x^3 y - x^2 + xy = 1$, ta thấy đồ thị có dạng một nhánh hypebol quen thuộc $y = \dfrac{1}{x}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/554/figures/fig-04-1.svg' | relative_url }}" alt="Đồ thị đường cong (C2): x^3 y - x^2 + xy = 1 có dạng hypebol y = 1/x">
  <figcaption>Minh họa đồ thị $(C_2): x^3 y - x^2 + xy = 1$ trùng với đồ thị hàm số $y = \dfrac{1}{x}$.</figcaption>
</figure>

Từ dự đoán trực quan đó, ta biến đổi phương trình $(*)$ nhằm làm xuất hiện nhân tử $xy - 1$:

$$
x^3 y - x^2 + xy - 1 = 0 \iff x^2(xy - 1) + (xy - 1) = 0 \iff (xy - 1)(x^2 + 1) = 0.
$$

Vì $x^2 + 1 > 0$ với mọi $x \in \mathbb{R}$, suy ra $xy = 1$, hay $y = \dfrac{1}{x}$ (với $x \neq 0$).

**Lời giải:** Từ phương trình thứ hai ta được $xy = 1$. Thay $xy = 1$ vào phương trình thứ nhất:

$$
x^4 - x^2(xy) + (xy)^2 = 1 \iff x^4 - x^2 + 1 = 1 \iff x^4 - x^2 = 0 \iff x^2(x^2 - 1) = 0.
$$

Do $xy = 1$ nên $x \neq 0$, suy ra $x^2 = 1 \iff x = 1$ hoặc $x = -1$.
- Với $x = 1 \implies y = 1$.
- Với $x = -1 \implies y = -1$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/554/figures/fig-04-2.svg' | relative_url }}" alt="Giao điểm A(1;1) và B(-1;-1) của hai đồ thị (C1) và (C2)">
  <figcaption>Hai đồ thị $(C_1)$ và $(C_2)$ cắt nhau tại đúng hai điểm $A(1; 1)$ và $B(-1; -1)$.</figcaption>
</figure>

Vậy hệ phương trình $(I)$ có hai nghiệm là $(x; y) \in \{(1; 1),\; (-1; -1)\}$.

### Thí dụ 2

Giải hệ phương trình:

$$
\begin{cases}
\sqrt{2x + y + 1} - \sqrt{x + y} = 1 \\
3x + 2y = 4 \quad (*)
\end{cases} \quad (I)
$$

**Lời giải:** Điều kiện xác định: $2x + y + 1 \ge 0$ và $x + y \ge 0$.

Đặt $u = \sqrt{2x + y + 1} \ge 0$ và $v = \sqrt{x + y} \ge 0$. Khi đó:

$$
u^2 + v^2 = (2x + y + 1) + (x + y) = 3x + 2y + 1.
$$

Kết hợp với phương trình $(*)$, ta đưa hệ $(I)$ về hệ đối với $u, v$:

$$
\begin{cases}
u - v = 1 \\
u^2 + v^2 = 5
\end{cases} \quad (u \ge 0,\; v \ge 0).
$$

Trong mặt phẳng tọa độ $Ovu$ (hoành độ $v$, tung độ $u$), nghiệm của hệ là tọa độ giao điểm nằm trong góc phần tư thứ nhất (kể cả trục tọa độ) của đường thẳng $d: u - v = 1$ và đường tròn $(C): u^2 + v^2 = 5$ tâm $O$, bán kính $\sqrt{5}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/554/figures/fig-04-3.svg' | relative_url }}" alt="Giao điểm của đường thẳng d: u - v = 1 và đường tròn (C): u^2 + v^2 = 5 trong góc phần tư thứ nhất">
  <figcaption>Đường thẳng $d: u - v = 1$ cắt đường tròn $(C): u^2 + v^2 = 5$ trong góc phần tư thứ nhất tại duy nhất điểm $A(1; 2)$.</figcaption>
</figure>

Giải đại số: thay $u = v + 1$ vào $u^2 + v^2 = 5$, ta được:

$$
(v + 1)^2 + v^2 = 5 \iff 2v^2 + 2v - 4 = 0 \iff v^2 + v - 2 = 0 \iff \left[\begin{aligned} v &= 1 \text{ (thỏa mãn)} \\ v &= -2 \text{ (loại)} \end{aligned}\right.
$$

Với $v = 1 \implies u = 2$. Khi đó ta có hệ:

$$
\begin{cases}
\sqrt{2x + y + 1} = 2 \\
\sqrt{x + y} = 1
\end{cases}
\iff
\begin{cases}
2x + y = 3 \\
x + y = 1
\end{cases}
\iff
\begin{cases}
x = 2 \\
y = -1.
\end{cases}
$$

Vậy hệ phương trình đã cho có nghiệm duy nhất $(x; y) = (2; -1)$.

## 1.2. Biện pháp 2: Rèn luyện kỹ năng nhận biết điểm đặc biệt ở giả thiết

Nhiều hệ phương trình có cấu trúc biểu thức lặp lại hoặc ẩn chứa phép phân tích nhân tử. Rèn luyện cho học sinh thói quen quan sát, phát hiện các cụm biểu thức giống nhau sẽ giúp tìm ra phép thế hoặc ẩn phụ tối ưu.

### Thí dụ 1

Giải hệ phương trình:

$$
\begin{cases}
x(x + y + 1) - 3 = 0 \\
(x + y)^2 - \dfrac{5}{x^2} + 1 = 0.
\end{cases}
$$

**Lời giải:** Điều kiện $x \neq 0$.

Quan sát hai phương trình đều chứa biểu thức $x + y$ và biến $x$. Từ phương trình thứ nhất, ta rút:

$$
x + y = \dfrac{3}{x} - 1.
$$

Thế vào phương trình thứ hai:

$$
\left(\dfrac{3}{x} - 1\right)^2 - \dfrac{5}{x^2} + 1 = 0 \iff \dfrac{9}{x^2} - \dfrac{6}{x} + 1 - \dfrac{5}{x^2} + 1 = 0 \iff \dfrac{4}{x^2} - \dfrac{6}{x} + 2 = 0.
$$

Giải phương trình bậc hai theo $\dfrac{1}{x}$, ta được $\dfrac{1}{x} = 1$ hoặc $\dfrac{1}{x} = \dfrac{1}{2}$, tức là $x = 1$ hoặc $x = 2$.
- Với $x = 1 \implies 1 + y = 2 \implies y = 1$.
- Với $x = 2 \implies 2 + y = \dfrac{1}{2} \implies y = -\dfrac{3}{2}$.

Vậy hệ phương trình có hai nghiệm là $(1; 1)$ và $\left(2; -\dfrac{3}{2}\right)$.

### Thí dụ 2

Giải hệ phương trình:

$$
\begin{cases}
2\sqrt{2x + y} = 3 - 2x - y \\
x^2 - 2xy - y^2 = 2.
\end{cases}
$$

**Lời giải:** Điều kiện: $0 \le 2x + y \le 3$.

Phương trình thứ nhất chỉ chứa duy nhất biểu thức $2x + y$:

$$
(2x + y) + 2\sqrt{2x + y} - 3 = 0 \iff \left(\sqrt{2x + y} - 1\right)\left(\sqrt{2x + y} + 3\right) = 0.
$$

Vì $\sqrt{2x + y} + 3 > 0$, suy ra $\sqrt{2x + y} = 1 \iff 2x + y = 1$ (thỏa mãn điều kiện).

Thay $2x + y = 1$ vào phương trình thứ hai sau khi viết lại thành $x^2 - (2x + y)y - 2 = 0$:

$$
x^2 - y - 2 = 0 \implies y = x^2 - 2.
$$

Kết hợp với $y = 1 - 2x$, ta có:

$$
x^2 - 2 = 1 - 2x \iff x^2 + 2x - 3 = 0 \iff \left[\begin{aligned} x &= 1 \implies y = -1 \\ x &= -3 \implies y = 7. \end{aligned}\right.
$$

Vậy hệ phương trình có hai nghiệm $(1; -1)$ và $(-3; 7)$.

### Thí dụ 3

Giải hệ phương trình:

$$
\begin{cases}
2x^3 - (y + 2)x^2 + xy = 2 \\
x^2 + x - y = 3.
\end{cases}
$$

**Lời giải:** Quan sát vế trái phương trình thứ nhất là bậc nhất theo $y$, ta nhóm theo $y$ để phân tích nhân tử:

$$
2x^3 - 2x^2 - y(x^2 - x) = 2 \iff 2x^2(x - 1) - xy(x - 1) = 2 \iff x(x - 1)(2x - y) = 2.
$$

Phương trình thứ hai viết lại được thành:

$$
(x^2 - x) + (2x - y) = 3 \iff x(x - 1) + (2x - y) = 3.
$$

Đặt $u = x(x - 1)$ và $v = 2x - y$, ta có hệ đối xứng cơ bản:

$$
\begin{cases}
u + v = 3 \\
uv = 2
\end{cases}
\iff (u; v) \in \{(2; 1),\; (1; 2)\}.
$$

- **Trường hợp 1:** $u = 2,\; v = 1 \implies \begin{cases} x^2 - x - 2 = 0 \\ y = 2x - 1 \end{cases} \implies (x; y) \in \{(2; 3),\; (-1; -3)\}$.
- **Trường hợp 2:** $u = 1,\; v = 2 \implies \begin{cases} x^2 - x - 1 = 0 \\ y = 2x - 2 \end{cases} \implies (x; y) \in \left\{\left(\dfrac{1 + \sqrt{5} }{2};\; -1 + \sqrt{5}\right),\; \left(\dfrac{1 - \sqrt{5} }{2};\; -1 - \sqrt{5}\right)\right\}$.

Vậy hệ phương trình có bốn nghiệm như trên.

### Thí dụ 4

Giải hệ phương trình:

$$
\begin{cases}
x^2 y = 4 \\
xy(x^2 + y^2) + 2 = (x + y)^2.
\end{cases}
$$

**Lời giải:** Khai triển vế phải phương trình thứ hai và chuyển vế:

$$
xy(x^2 + y^2) + 2 - x^2 - 2xy - y^2 = 0 \iff (x^2 + y^2)(xy - 1) - 2(xy - 1) = 0 \iff (xy - 1)(x^2 + y^2 - 2) = 0.
$$

- **Trường hợp 1:** $xy = 1$. Kết hợp với $x^2 y = 4 \implies x(xy) = 4 \implies x = 4 \implies y = \dfrac{1}{4}$.
- **Trường hợp 2:** $x^2 + y^2 = 2$. Khi đó $x^2 \le 2$ và $|y| \le \sqrt{2}$, suy ra $x^2 |y| \le 2\sqrt{2} < 4$, mâu thuẫn với $x^2 y = 4$. (Hoặc theo bất đẳng thức AM–GM cho ba số dương: $2 = \dfrac{x^2}{2} + \dfrac{x^2}{2} + y^2 \ge 3\sqrt[3]{\dfrac{x^4 y^2}{4} } = 3\sqrt[3]{4} > 2$, vô nghiệm.)

Vậy hệ phương trình có nghiệm duy nhất $(x; y) = \left(4; \dfrac{1}{4}\right)$.

## 1.3. Biện pháp 3: Định hướng lời giải trên cơ sở kết nối kiến thức cũ

Khi gặp hệ phương trình có cấu trúc lạ, giáo viên cần gợi mở để học sinh huy động các kỹ thuật quen thuộc như biến đổi về phương trình đẳng cấp bậc hai, phương trình bậc hai theo một cụm ẩn, hay xét dấu trị tuyệt đối.

### Thí dụ 1

Giải hệ phương trình:

$$
\begin{cases}
xy + x + 1 = 7y \\
x^2 y^2 + xy + 1 = 13y^2.
\end{cases}
$$

**Lời giải:** Nhận thấy $y = 0$ không thỏa mãn hệ. Viết lại hai phương trình theo cụm $xy + 1$:

$$
\begin{cases}
(xy + 1) + x = 7y \\
(xy + 1)^2 - xy = 13y^2.
\end{cases}
$$

Nhân hai vế phương trình thứ nhất với $y$ rồi cộng vế theo vế với phương trình thứ hai để khử số hạng $xy$:

$$
(xy + 1)^2 + y(xy + 1) = 20y^2 \iff (xy + 1)^2 + y(xy + 1) - 20y^2 = 0.
$$

Đây là phương trình bậc hai đẳng cấp theo $(xy + 1)$ và $y$, có biệt thức $\Delta = y^2 + 80y^2 = 81y^2 = (9y)^2$, nên phân tích thành:

$$
(xy + 1 + 5y)(xy + 1 - 4y) = 0.
$$

- **Trường hợp 1:** $xy + 1 = -5y$. Thay vào phương trình thứ nhất được $x = 12y$. Thay lại vào $xy + 1 = -5y$ cho $12y^2 + 5y + 1 = 0$, vô nghiệm vì $\Delta = 25 - 48 < 0$.
- **Trường hợp 2:** $xy + 1 = 4y$. Thay vào phương trình thứ nhất được $x = 3y$. Thay lại vào $xy + 1 = 4y$ cho:

$$
3y^2 - 4y + 1 = 0 \iff \left[\begin{aligned} y &= 1 \implies x = 3 \\ y &= \dfrac{1}{3} \implies x = 1. \end{aligned}\right.
$$

Vậy hệ phương trình có hai nghiệm là $(3; 1)$ và $\left(1; \dfrac{1}{3}\right)$.

### Thí dụ 2

Giải hệ phương trình:

$$
\begin{cases}
x^2 + 2xy - 3y^2 = 0 \\
x|x| + y|y| = -2.
\end{cases}
$$

**Lời giải:** Phương trình thứ nhất là phương trình đẳng cấp bậc hai đối với $x$ và $y$:

$$
(x + y)^2 - 4y^2 = 0 \iff (x - y)(x + 3y) = 0 \iff \left[\begin{aligned} x &= y \\ x &= -3y. \end{aligned}\right.
$$

- **Trường hợp 1:** $x = y$. Thay vào phương trình thứ hai:

$$
2y|y| = -2 \iff y|y| = -1 \implies y < 0 \text{ và } -y^2 = -1 \implies y = -1 \implies x = -1.
$$

- **Trường hợp 2:** $x = -3y$. Thay vào phương trình thứ hai:

$$
(-3y)|-3y| + y|y| = -2 \iff -8y|y| = -2 \iff y|y| = \dfrac{1}{4} \implies y > 0 \text{ và } y^2 = \dfrac{1}{4} \implies y = \dfrac{1}{2} \implies x = -\dfrac{3}{2}.
$$

Vậy hệ phương trình có hai nghiệm là $(-1; -1)$ và $\left(-\dfrac{3}{2}; \dfrac{1}{2}\right)$.

## 1.4. Biện pháp 4: Rèn luyện tư duy biện chứng, tư duy phê phán

Tư duy biện chứng giúp học sinh nhìn ra mối liên hệ qua lại, tính đối xứng ẩn giấu giữa các đại lượng; còn tư duy phê phán giúp các em biết kiểm tra điều kiện xác định, đánh giá cách làm tối ưu và tránh các phép biến đổi không tương đương.

### Thí dụ 1

Giải hệ phương trình:

$$
\begin{cases}
(x - y)\left(1 - \dfrac{1}{xy}\right) = 1 \\
(x^2 + y^2)\left(1 + \dfrac{1}{x^2 y^2}\right) = 21.
\end{cases}
$$

**Lời giải:** Điều kiện: $x \neq 0,\; y \neq 0$.

Nhân khai triển hai vế trái rồi nhóm các số hạng theo từng biến $x$ và $y$:

$$
\begin{cases}
x - \dfrac{1}{y} - y + \dfrac{1}{x} = 1 \\
x^2 + \dfrac{1}{y^2} + y^2 + \dfrac{1}{x^2} = 21
\end{cases}
\iff
\begin{cases}
\left(x + \dfrac{1}{x}\right) - \left(y + \dfrac{1}{y}\right) = 1 \\
\left(x^2 + \dfrac{1}{x^2}\right) + \left(y^2 + \dfrac{1}{y^2}\right) = 21.
\end{cases}
$$

Đặt $a = x + \dfrac{1}{x}$ và $b = y + \dfrac{1}{y}$ (điều kiện $|a| \ge 2,\; |b| \ge 2$). Vì $x^2 + \dfrac{1}{x^2} = a^2 - 2$ và $y^2 + \dfrac{1}{y^2} = b^2 - 2$, ta có hệ:

$$
\begin{cases}
a - b = 1 \\
a^2 + b^2 = 25.
\end{cases}
$$

Thay $b = a - 1$ vào phương trình thứ hai:

$$
a^2 + (a - 1)^2 = 25 \iff 2a^2 - 2a - 24 = 0 \iff a^2 - a - 12 = 0 \iff \left[\begin{aligned} a &= 4 \implies b = 3 \\ a &= -3 \implies b = -4. \end{aligned}\right.
$$

Cả hai cặp $(a; b)$ đều thỏa mãn $|a| \ge 2,\; |b| \ge 2$.
- Với $a = 4,\; b = 3$: giải $x + \dfrac{1}{x} = 4$ được $x = 2 \pm \sqrt{3}$; giải $y + \dfrac{1}{y} = 3$ được $y = \dfrac{3 \pm \sqrt{5} }{2}$.
- Với $a = -3,\; b = -4$: giải $x + \dfrac{1}{x} = -3$ được $x = \dfrac{-3 \pm \sqrt{5} }{2}$; giải $y + \dfrac{1}{y} = -4$ được $y = -2 \pm \sqrt{3}$.

Vậy hệ phương trình có 8 nghiệm: $\left(2 \pm \sqrt{3};\; \dfrac{3 \pm \sqrt{5} }{2}\right)$ và $\left(\dfrac{-3 \pm \sqrt{5} }{2};\; -2 \pm \sqrt{3}\right)$.

### Thí dụ 2

Giải hệ phương trình:

$$
\begin{cases}
x\left(1 + \dfrac{1}{x^2 + y^2}\right) = 2 \\
y\left(1 - \dfrac{1}{x^2 + y^2}\right) = 3.
\end{cases}
$$

**Lời giải:** Dễ thấy $x = 0$ hoặc $y = 0$ không là nghiệm của hệ. Chia hai vế phương trình thứ nhất cho $x$, phương trình thứ hai cho $y$:

$$
\begin{cases}
1 + \dfrac{1}{x^2 + y^2} = \dfrac{2}{x} \\
1 - \dfrac{1}{x^2 + y^2} = \dfrac{3}{y}.
\end{cases}
$$

Cộng và trừ vế theo vế hai phương trình trên, ta thu được:

$$
\begin{cases}
\dfrac{2}{x} + \dfrac{3}{y} = 2 \\
\dfrac{2}{x} - \dfrac{3}{y} = \dfrac{2}{x^2 + y^2}.
\end{cases}
$$

Nhân vế theo vế hai phương trình này:

$$
\dfrac{4}{x^2} - \dfrac{9}{y^2} = \dfrac{4}{x^2 + y^2} \iff (4y^2 - 9x^2)(x^2 + y^2) = 4x^2 y^2 \iff 4y^4 - 9x^2 y^2 - 9x^4 = 0.
$$

Phân tích thành nhân tử: $(y^2 - 3x^2)(4y^2 + 3x^2) = 0$. Vì $4y^2 + 3x^2 > 0$, suy ra $y^2 = 3x^2 \iff y = \pm\sqrt{3}x$.

- Với $y = \sqrt{3}x$, thay vào $\dfrac{2}{x} + \dfrac{3}{y} = 2$:

$$
\dfrac{2}{x} + \dfrac{\sqrt{3} }{x} = 2 \implies x = \dfrac{2 + \sqrt{3} }{2} \implies y = \dfrac{2\sqrt{3} + 3}{2}.
$$

- Với $y = -\sqrt{3}x$, thay vào $\dfrac{2}{x} + \dfrac{3}{y} = 2$:

$$
\dfrac{2}{x} - \dfrac{\sqrt{3} }{x} = 2 \implies x = \dfrac{2 - \sqrt{3} }{2} \implies y = \dfrac{-2\sqrt{3} + 3}{2}.
$$

Thử lại cả hai cặp đều thỏa mãn hệ ban đầu. Vậy hệ phương trình có hai nghiệm là $\left(\dfrac{2 + \sqrt{3} }{2};\; \dfrac{2\sqrt{3} + 3}{2}\right)$ và $\left(\dfrac{2 - \sqrt{3} }{2};\; \dfrac{-2\sqrt{3} + 3}{2}\right)$.

### Thí dụ 3

Giải hệ phương trình:

$$
\begin{cases}
x^2 - xy + y = 0 \\
4x^2 - y^2 - 8x + 4y + 4 = 0.
\end{cases}
$$

**Lời giải:** Với $x = 1$, phương trình thứ nhất trở thành $1 = 0$ (vô lý). Vậy $x \neq 1$, từ phương trình thứ nhất rút được:

$$
y = \dfrac{x^2}{x - 1} = x + 1 + \dfrac{1}{x - 1} \implies y - 2 = (x - 1) + \dfrac{1}{x - 1}.
$$

Viết lại phương trình thứ hai theo các bình phương của $x - 1$ và $y - 2$:

$$
4(x - 1)^2 + 4 = (y - 2)^2.
$$

Thay $y - 2 = (x - 1) + \dfrac{1}{x - 1}$ vào phương trình trên:

$$
4(x - 1)^2 + 4 = \left((x - 1) + \dfrac{1}{x - 1}\right)^2 = (x - 1)^2 + 2 + \dfrac{1}{(x - 1)^2}.
$$

Đặt $t = (x - 1)^2 > 0$, ta có:

$$
3t + 2 - \dfrac{1}{t} = 0 \iff 3t^2 + 2t - 1 = 0 \iff (3t - 1)(t + 1) = 0 \implies t = \dfrac{1}{3}.
$$

Do đó $(x - 1)^2 = \dfrac{1}{3} \iff x - 1 = \pm\dfrac{\sqrt{3} }{3} \iff x = \dfrac{3 \pm \sqrt{3} }{3}$.
- Với $x = \dfrac{3 + \sqrt{3} }{3} \implies y = 2 + \dfrac{\sqrt{3} }{3} + \sqrt{3} = \dfrac{6 + 4\sqrt{3} }{3}$.
- Với $x = \dfrac{3 - \sqrt{3} }{3} \implies y = 2 - \dfrac{\sqrt{3} }{3} - \sqrt{3} = \dfrac{6 - 4\sqrt{3} }{3}$.

Vậy hệ phương trình có hai nghiệm là $\left(\dfrac{3 + \sqrt{3} }{3};\; \dfrac{6 + 4\sqrt{3} }{3}\right)$ và $\left(\dfrac{3 - \sqrt{3} }{3};\; \dfrac{6 - 4\sqrt{3} }{3}\right)$.

## Kết luận

Việc rèn luyện tư duy cho học sinh trong dạy học giải bài tập hệ phương trình không chỉ giúp các em giải quyết thành thạo các bài toán khó mà còn phát triển năng lực phân tích, tổng hợp, liên hệ liên môn giữa Đại số và Hình học. Khi học sinh biết đặt câu hỏi, thử nghiệm trực quan và phản biện lời giải của chính mình, việc học Toán sẽ trở nên chủ động và sâu sắc hơn.
