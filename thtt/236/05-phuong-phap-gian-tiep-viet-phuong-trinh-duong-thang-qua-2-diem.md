---
layout: thtt_article
title: "Phương pháp gián tiếp để viết phương trình đường thẳng qua 2 điểm"
slug: "05-phuong-phap-gian-tiep-viet-phuong-trinh-duong-thang-qua-2-diem"
section: "Dành cho các bạn chuẩn bị thi vào Đại học"
author: "Mỵ Duy Thọ (Thanh Hóa)"
issue: 236
month: "02"
year: 1997
magazine_pages: "11–12"
pages: "11–12"
lang: vi
permalink: /thtt/236/05-phuong-phap-gian-tiep-viet-phuong-trinh-duong-thang-qua-2-diem/
---

Thông thường để viết phương trình đường thẳng qua $2$ điểm $A, B$, ta đi tìm tọa độ của $A, B$:
$$A = (x_1, y_1), \qquad B = (x_2, y_2)$$
và áp dụng công thức:
$$\frac{x - x_1}{x_2 - x_1} = \frac{y - y_1}{y_2 - y_1}.$$

Nhưng trong nhiều trường hợp cứ đi theo suy nghĩ đó mà tiến hành thì công việc khá phức tạp, thậm chí ở nhiều bài toán với tham số thì có thể không thực hiện nổi đến kết quả.

Xin giới thiệu với các bạn một con đường khác không cần tìm tọa độ $2$ điểm $A, B$ mà vẫn tìm được phương trình đường thẳng qua $A, B$. Ta hãy xem lời giải ở một vài ví dụ dưới đây:

### Ví dụ 1
Cho elíp $\dfrac{x^2}{a^2} + \dfrac{y^2}{b^2} = 1$, $a, b > 0$ và điểm $M(2a, 2b)$. Biết rằng qua $M$ có $2$ tiếp tuyến đến elíp. Hãy viết phương trình đường thẳng qua $2$ tiếp điểm.

**Giải.** Gọi $2$ tiếp điểm là $A(x_1, y_1)$ và $B(x_2, y_2)$.

Ta có phương trình tiếp tuyến tại $A$ là:
$$\frac{x_1 x}{a^2} + \frac{y_1 y}{b^2} = 1 \quad (d_1).$$

Tiếp tuyến tại $B$ có phương trình là:
$$\frac{x_2 x}{a^2} + \frac{y_2 y}{b^2} = 1 \quad (d_2).$$

Do $2$ tiếp tuyến này đều đi qua $M$ nên ta có:
$$\begin{cases} \dfrac{x_1 \cdot 2a}{a^2} + \dfrac{y_1 \cdot 2b}{b^2} = 1 \\ \dfrac{x_2 \cdot 2a}{a^2} + \dfrac{y_2 \cdot 2b}{b^2} = 1 \end{cases} \Leftrightarrow \begin{cases} \dfrac{2x_1}{a} + \dfrac{2y_1}{b} = 1 & (1) \\ \dfrac{2x_2}{a} + \dfrac{2y_2}{b} = 1 & (2) \end{cases}$$

Xét đường thẳng:
$$\frac{2x}{a} + \frac{2y}{b} = 1 \quad (d).$$

Hệ thức $(1)$ chứng tỏ đường thẳng $(d)$ qua $A$. Hệ thức $(2)$ chứng tỏ đường thẳng $(d)$ đi qua $B$. Vậy phương trình đường thẳng cần tìm là:
$$\frac{2x}{a} + \frac{2y}{b} = 1.$$

### Ví dụ 2
Giả sử hàm số:
$$y = f(x) = \frac{ax^2 + bx + c}{a'x + b'} \quad (a, a' \ne 0)$$
có cực đại, cực tiểu. Viết phương trình đường thẳng qua điểm cực đại, cực tiểu.

*(Chú thích: bản in gốc in thiếu dấu phẩy ở mẫu $ax + b$ trong đề bài, nhưng lời giải bên dưới dùng $a'$ ở mẫu đúng như hàm hữu tỉ bậc hai trên bậc nhất $y = \dfrac{ax^2 + bx + c}{a'x + b'}$.)*

**Giải.** Giả sử $A(x_1, y_1)$ và $B(x_2, y_2)$ là $2$ điểm cực trị của hàm số. Suy ra $f'(x_1) = 0$ và $y_1 = f(x_1)$.

Nhưng ta dễ chứng minh rằng: nếu $f(x) = \dfrac{u(x)}{v(x)}$ mà $f'(x) = 0$ thì $f(x) = \dfrac{u'(x)}{v'(x)}$. Do đó:
$$y_1 = \frac{2ax_1 + b}{a'} \quad (1).$$
Tương tự ta có:
$$y_2 = \frac{2ax_2 + b}{a'} \quad (2).$$

Xét đường thẳng $y = \dfrac{2a}{a'}x + \dfrac{b}{a'}$ $(d)$. Các hệ thức $(1), (2)$ chứng tỏ đường thẳng $(d)$ đi qua cả $A$, cả $B$. Vậy phương trình đường thẳng qua điểm cực đại, cực tiểu là:
$$y = \frac{2a}{a'}x + \frac{b}{a'}.$$

Ở cả $2$ thí dụ trên bạn thử tưởng tượng ta đặt vấn đề tìm tọa độ $2$ điểm thì công việc sẽ như thế nào và có đến kết quả được không.

Phương pháp gián tiếp này có thể khái quát như sau:

Tọa độ $2$ điểm $A(x_1, y_1)$ và $B(x_2, y_2)$ cần viết phương trình đường thẳng đi qua được xác định bởi một hệ điều kiện nào đó mà ta xác lập được từ đề bài. Ta hãy gọi đó là *hệ đặc trưng* của $A$ và $B$. Nếu ta giải hệ đặc trưng để tìm tọa độ $A, B$ thì sẽ viết được phương trình đường thẳng $AB$ một cách trực tiếp. Còn ở đây phương pháp gián tiếp là: Nếu từ hệ đặc trưng ta nhận ra được phương trình một đường thẳng mà tọa độ của $2$ điểm $A, B$ đều thỏa mãn thì đường thẳng đó là đường thẳng cần tìm.

Nhưng không phải khi nào trong hệ đặc trưng cũng có ngay cho ta phương trình đường thẳng như ở hai ví dụ trên, khi đó ta cần phải biến đổi hệ đặc trưng để làm xuất hiện các đường thẳng đó.

### Ví dụ 3
Cho hàm số:
$$y = \frac{x + m}{x^2 + 1}.$$
Chứng minh rằng nếu đồ thị hàm số có $3$ điểm uốn thì $3$ điểm uốn thẳng hàng. Viết phương trình đường thẳng qua $3$ điểm uốn.

**Giải.** Ta có:
$$y' = \frac{-x^2 - 2mx + 1}{(x^2 + 1)^2}, \qquad y'' = \frac{2(x^3 + 3mx^2 - 3x - m)}{(x^2 + 1)^3}.$$

Do đồ thị hàm số có $3$ điểm uốn nên phương trình $x^3 + 3mx^2 - 3x - m = 0$ có $3$ nghiệm phân biệt và $3$ điểm uốn $A, B, C$ có tọa độ là nghiệm của hệ:
$$(*)\ \begin{cases} x^3 + 3mx^2 - 3x - m = 0 & (1) \\ y = \dfrac{x + m}{x^2 + 1} & (2) \end{cases}$$

Nếu ta biến đổi tương đương để hệ trên xuất hiện một phương trình đường thẳng thì bài toán giải xong.

Ta có:
$$(1) \Leftrightarrow x^3 + x + 3mx^2 + 3m - 4x - 4m = 0 \Leftrightarrow x(x^2 + 1) + 3m(x^2 + 1) - 4(x + m) = 0 \Leftrightarrow x + 3m - 4\frac{x + m}{x^2 + 1} = 0.$$

Vậy hệ:
$$(*) \Leftrightarrow \begin{cases} x + 3m - 4y = 0 \\ y = \dfrac{x + m}{x^2 + 1} \end{cases}$$

$x - 4y + 3m = 0$ là $1$ phương trình đường thẳng mà $A, B, C$ thỏa mãn hệ $(*)$ nên $A, B, C$ thỏa mãn phương trình đường thẳng $\Rightarrow A, B, C$ cùng nằm trên đường thẳng $x - 4y + 3m = 0$.

Tương tự với đường thẳng, ta còn có thể viết phương trình parabol một cách gián tiếp.

### Ví dụ 4
Cho hàm số:
$$y = x^4 - x^3 - 5x^2 + 1.$$
Chứng minh hàm số có $3$ cực trị. Viết phương trình parabol $y = ax^2 + bx + c$ đi qua $3$ điểm cực trị đó.

**Giải.** Ta có:
$$y' = 4x^3 - 3x^2 - 10x = x(4x^2 - 3x - 10).$$
$y' = 0$ có $3$ nghiệm phân biệt và đổi dấu liên tiếp qua $3$ nghiệm nên hàm số có $3$ điểm cực trị.

Giả sử $3$ điểm cực trị là $A, B, C$. Tọa độ $A, B, C$ là nghiệm của hệ:
$$\begin{cases} y' = 0 \\ y = f(x) \end{cases} \Leftrightarrow \begin{cases} 4x^3 - 3x^2 - 10x = 0 & (1) \\ y = x^4 - x^3 - 5x^2 + 1 & (2) \end{cases}$$

Ta có:
$$(2) \Leftrightarrow 4y = 4x^4 - 4x^3 - 20x^2 + 4 \Rightarrow 4y = x(4x^3 - 3x^2 - 10x) - x^3 - 10x^2 + 4.$$

Do $(1) \Rightarrow 4y = -x^3 - 10x^2 + 4$, suy ra:
$$16y = (-4x^3 + 3x^2 + 10x) + (-43x^2 - 10x + 16).$$
Do $(1) \Rightarrow 16y = -43x^2 - 10x + 16$.

Vậy hệ tương đương với:
$$\begin{cases} 4x^3 - 3x^2 - 10x = 0 \\ y = -\dfrac{43}{16}x^2 - \dfrac{5}{8}x + 1 \end{cases}$$

Do đó parabol đi qua các điểm cực trị là:
$$y = -\frac{43}{16}x^2 - \frac{5}{8}x + 1.$$

## Bài tập rèn luyện

Sau đây là một số bài tập để các bạn rèn luyện:

1. Cho hàm số $y = ax^3 + bx^2 + cx + d$. Chứng minh rằng nếu hàm số có cực đại, cực tiểu thì phương trình đường thẳng qua điểm cực đại, cực tiểu là:
   $$y = f(x) - \frac{1}{18a} \cdot f'(x) \cdot f''(x).$$
   *(Chú thích: bản in gốc in nhầm $f'(x) \cdot f'(x)$ thay vì $f'(x) \cdot f''(x)$.)*
2. Cho parabol $y = ax^2 + bx + c$ và $M(x_0, y_0)$ là điểm có thể kẻ đến parabol $2$ tiếp tuyến. Viết phương trình đường thẳng đi qua $2$ tiếp điểm.
   *Đáp số:* $(2ax_0 + b)x - y + 2c + bx_0 - y_0 = 0$.
3. Cho $2$ hàm số $y = -x^4 + 2ax^2$ và $y = x^2 + b$. Biết đồ thị $2$ hàm số cắt nhau tại $4$ điểm phân biệt. Chứng minh $4$ điểm đó nằm trên $1$ đường tròn. Viết phương trình đường tròn đó.
   *Đáp số:* $x^2 + (y - a - b)^2 = a^2 - b$. *(Với $y = x^2 + b \Rightarrow x^2 = y - b$, thay vào $y = -(y-b)^2 + 2a(y-b)$.)*
