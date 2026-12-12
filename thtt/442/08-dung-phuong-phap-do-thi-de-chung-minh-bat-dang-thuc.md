---
layout: thtt_article
title: "Dùng phương pháp đồ thị để chứng minh bất đẳng thức và tìm giá trị lớn nhất, giá trị nhỏ nhất"
slug: "08-dung-phuong-phap-do-thi-de-chung-minh-bat-dang-thuc"
section: "Phương pháp giải toán"
author: "Nguyễn Tuấn Ngọc (GV THPT chuyên Tiền Giang)"
issue: 442
month: "04"
year: 2014
magazine_pages: "12–15, 27–28"
pages: "12–15, 27–28"
lang: vi
permalink: /thtt/442/08-dung-phuong-phap-do-thi-de-chung-minh-bat-dang-thuc/
---

*(Bài dự thi Viết chuyên đề Toán chào mừng 50 năm Tạp chí TH&amp;TT)*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/442/photos/header-phuong-phap-giai-toan.webp' | relative_url }}" alt="Phương pháp giải toán">
</figure>

## 1. Cơ sở lí luận của vấn đề

Ta biết rằng nếu hai đồ thị $y = f(x)$ và $y = g(x)$ tiếp xúc nhau tại $x_0$ thì tồn tại một khoảng $(\alpha; \beta)$ chứa $x_0$, sao cho trên khoảng đó, đồ thị này nằm dưới đồ thị kia, tức là $f(x) \ge g(x), \forall x \in (\alpha; \beta)$ hoặc $f(x) \le g(x), \forall x \in (\alpha; \beta)$.

Sử dụng tính chất này, ta có thể chứng minh một số bất đẳng thức có dạng như sau:

*Cho các số thực $a_1, a_2, \dots, a_n \in D$ thỏa mãn $g(a_1) + g(a_2) + \cdots + g(a_n) \ge \text{(hoặc } \le\text{)} \, ng(m)$, với $m \in D$. Chứng minh rằng:*

$$f(a_1) + f(a_2) + \cdots + f(a_n) \ge \text{(hoặc } \le\text{)} \, nf(m).$$

Để giải bài toán này, ta cần tìm các số thực $a, b$ sao cho đồ thị hàm số $y = f(x)$ tiếp xúc với đồ thị hàm số $y = ag(x) + b$ tại $x_0 = m$. Tức là hệ phương trình

$$\begin{cases} f(x) = ag(x) + b \\ f'(x) = ag'(x) \end{cases}$$

có một nghiệm là $x_0 = m$. Dựa vào điều kiện này ta tìm các số thực $a$ và $b$. Sau đó, ta chứng minh đồ thị này nằm dưới (hoặc nằm trên) đồ thị kia trên khoảng $(\alpha; \beta)$ nào đó có thể.

Đôi khi, ta chỉ cần đồ thị hàm số $y = f(x)$ nằm dưới (hoặc nằm trên) đồ thị hàm số $y = ag(x) + b$ trên khoảng $(\alpha; \beta)$ (hoặc đoạn $[\alpha; \beta]$) cần thiết, mà không cần tiếp xúc. Trong trường hợp $g(x)$ là hàm bậc nhất thì đây chính là phương pháp tiếp tuyến như đã biết.

## 2. Các thí dụ áp dụng

### 2.1. Các bài toán có giả thiết tổng bình phương các biến bằng hằng số

**Thí dụ 1.** *Cho $x, y, z$ dương thỏa mãn $x^2 + y^2 + z^2 = 1$. Chứng minh rằng*

$$\frac{1}{x} + \frac{1}{y} + \frac{1}{z} - (x + y + z) \ge 2\sqrt{3}.$$

**Lời giải.** Ta có $x, y, z$ là các số dương và $x^2 + y^2 + z^2 = 1$ nên $x, y, z \in (0; 1)$. Ta cần tìm các số $m$ và $n$ sao cho đồ thị hàm số có dạng $y = mx^2 + n$ nằm phía dưới đồ thị hàm số $y = \dfrac{1}{x} - x$ trong khoảng $(0; 1)$ và tiếp xúc với đồ thị này tại điểm $x_0 = \dfrac{1}{\sqrt{3}}$ (tại điểm mà đẳng thức xảy ra). Như vậy, ta có điều kiện cần là hệ phương trình

$$\begin{cases} \dfrac{1}{x} - x = mx^2 + n \\ -\dfrac{1}{x^2} - 1 = 2mx \end{cases}$$

có một nghiệm là $x_0 = \dfrac{1}{\sqrt{3}}$. Từ đây ta sẽ có $m = -2\sqrt{3}$ và $n = \dfrac{4}{\sqrt{3}}$. Ta chứng minh

$$\frac{1}{r} - r \ge -2\sqrt{3}r^2 + \frac{4}{\sqrt{3}}, \quad \forall r \in (0; 1). \tag{*}$$

Thật vậy, $(*) \Leftrightarrow (\sqrt{3}r - 1)^2(2\sqrt{3}r + 3) \ge 0$, đúng với mọi $r \in (0; 1)$. Từ đó suy ra

$$\frac{1}{x} + \frac{1}{y} + \frac{1}{z} - (x + y + z) \ge -2\sqrt{3}(x^2 + y^2 + z^2) + 3 \cdot \frac{4}{\sqrt{3}} = -2\sqrt{3} + 4\sqrt{3} = 2\sqrt{3}.$$

Đẳng thức xảy ra $\Leftrightarrow x = y = z = \dfrac{1}{\sqrt{3}}$. $\square$

**Thí dụ 2.** *Cho các số $a, b, c$ dương thỏa mãn $a^2 + b^2 + c^2 = 1$. Chứng minh rằng*

$$\frac{a}{b^2 + c^2} + \frac{b}{a^2 + c^2} + \frac{c}{a^2 + b^2} \ge \frac{3\sqrt{3}}{2}.$$

**Lời giải.** Ta có $a, b, c$ là các số dương và $a^2 + b^2 + c^2 = 1$ nên $a, b, c \in (0; 1)$. Ta có $\dfrac{a}{b^2 + c^2} + \dfrac{b}{a^2 + c^2} + \dfrac{c}{a^2 + b^2} = \dfrac{a}{1 - a^2} + \dfrac{b}{1 - b^2} + \dfrac{c}{1 - c^2}$. Ta cần tìm hai số $m, n$ sao cho đồ thị hàm số có dạng $y = mx^2 + n$ nằm phía dưới đồ thị $y = \dfrac{x}{1 - x^2}$ trong khoảng $(0; 1)$ và tiếp xúc với đồ thị này tại điểm $x_0 = \dfrac{1}{\sqrt{3}}$. Vậy điều kiện cần là hệ phương trình

$$\begin{cases} \dfrac{x}{1 - x^2} = mx^2 + n \\ \dfrac{x^2 + 1}{(1 - x^2)^2} = 2mx \end{cases}$$

có một nghiệm là $x_0 = \dfrac{1}{\sqrt{3}}$. Từ đây sẽ có $m = \dfrac{3\sqrt{3}}{2}$ và $n = 0$. Ta chứng minh

$$\frac{x}{1 - x^2} \ge \frac{3\sqrt{3}}{2} x^2, \quad \forall x \in (0; 1). \tag{*}$$

Thật vậy $(*) \Leftrightarrow (\sqrt{3}x - 1)^2(\sqrt{3}x + 2) \ge 0$, đúng với mọi $x \in (0; 1)$. Từ đó suy ra

$$\frac{a}{b^2 + c^2} + \frac{b}{a^2 + c^2} + \frac{c}{a^2 + b^2} = \frac{a}{1 - a^2} + \frac{b}{1 - b^2} + \frac{c}{1 - c^2} \ge \frac{3\sqrt{3}}{2}(a^2 + b^2 + c^2) = \frac{3\sqrt{3}}{2}.$$

Đẳng thức xảy ra $\Leftrightarrow a = b = c = \dfrac{1}{\sqrt{3}}$. $\square$

### 2.2. Các bài toán có giả thiết tích các biến bằng hằng số

**Thí dụ 3.** *Cho các số $a, b, c$ dương thỏa mãn $abc = 1$. Chứng minh rằng*

$$\frac{a}{\sqrt{1 + a}} + \frac{b}{\sqrt{1 + b}} + \frac{c}{\sqrt{1 + c}} \ge \frac{3\sqrt{2}}{2}.$$

**Lời giải.** Ta có $abc = 1 \Leftrightarrow \ln a + \ln b + \ln c = 0$. Ta cần tìm hai số $m, n$ sao cho đồ thị hàm số có dạng $y = m\ln x + n$ nằm phía dưới đồ thị $y = \dfrac{x}{\sqrt{1 + x}}$ trong khoảng $(0; +\infty)$ và tiếp xúc với đồ thị này tại điểm $x_0 = 1$. Vậy điều kiện cần là hệ phương trình

$$\begin{cases} \dfrac{x}{\sqrt{1 + x}} = m\ln x + n \\ \dfrac{2 + x}{2\sqrt{(1 + x)^3}} = \dfrac{m}{x} \end{cases}$$

có một nghiệm là $x_0 = 1$. Từ đây sẽ có $m = \dfrac{3}{4\sqrt{2}}$ và $n = \dfrac{1}{\sqrt{2}}$. Ta chứng minh

$$\frac{x}{\sqrt{1 + x}} \ge \frac{3}{4\sqrt{2}}\ln x + \frac{1}{\sqrt{2}}, \quad \forall x \in (0; +\infty). \tag{*}$$

Thật vậy, đặt $f(x) = \dfrac{x}{\sqrt{1 + x}} - \dfrac{3}{4\sqrt{2}}\ln x - \dfrac{1}{\sqrt{2}}$, $x \in (0; +\infty)$. Ta có

$$f'(x) = \frac{2 + x}{2\sqrt{(1 + x)^3}} - \frac{3}{4\sqrt{2}} \cdot \frac{1}{x} = 0 \Leftrightarrow 8x^4 + 23x^3 + 5x^2 - 27x - 9 = 0$$

$$\Leftrightarrow (x - 1)(8x^3 + 31x^2 + 36x + 9) = 0 \Leftrightarrow x = 1 \quad (\text{do } x > 0).$$

Lập bảng biến thiên ta thấy $f'(x) < 0$ trên $(0; 1)$ và $f'(x) > 0$ trên $(1; +\infty)$, do đó $f(x) \ge f(1) = 0, \forall x > 0$. Suy ra

$$\frac{a}{\sqrt{1 + a}} + \frac{b}{\sqrt{1 + b}} + \frac{c}{\sqrt{1 + c}} \ge \frac{3}{4\sqrt{2}}(\ln a + \ln b + \ln c) + \frac{3\sqrt{2}}{2} = \frac{3\sqrt{2}}{2}.$$

Đẳng thức xảy ra $\Leftrightarrow a = b = c = 1$. $\square$

**Thí dụ 4.** *Cho các số $a, b, c$ dương thỏa mãn $abc = 1$. Chứng minh rằng*

$$\frac{a^2}{1 + bc} + \frac{b^2}{1 + ac} + \frac{c^2}{1 + ab} \ge \frac{3}{2}.$$

**Lời giải.** Ta có $a^2 + b^2 + c^2 \ge 3\sqrt[3]{a^2 b^2 c^2} = 3$ (*), và

$$\frac{a^2}{1 + bc} + \frac{b^2}{1 + ac} + \frac{c^2}{1 + ab} = \frac{a^3}{a + abc} + \frac{b^3}{b + abc} + \frac{c^3}{c + abc} = \frac{a^3}{1 + a} + \frac{b^3}{1 + b} + \frac{c^3}{1 + c} = P.$$

Ta có $\dfrac{x^3}{1 + x} \ge \dfrac{5x^2 - 1}{8} \Leftrightarrow 3x^3 - 5x^2 + x + 1 \ge 0 \Leftrightarrow (x - 1)^2(3x + 1) \ge 0$ (đúng với mọi $x > 0$). Suy ra

$$\frac{a^2}{1 + bc} + \frac{b^2}{1 + ac} + \frac{c^2}{1 + ab} \ge \frac{5(a^2 + b^2 + c^2) - 3}{8} \ge \frac{3}{2}.$$

*Nhận xét.* Trong thí dụ này ta "linh hoạt" sử dụng giả thiết $abc = 1$ bằng cách dùng bất đẳng thức Cauchy ở (*) và đưa về biểu thức $P$ để ước lượng giá trị hai hàm số $f(x) = \dfrac{x^3}{1 + x}$; $g(x) = \dfrac{5x^2 - 1}{8}$.

### 2.3. Các bài toán có giả thiết khác

**Thí dụ 5.** *Cho các số $a, b, c$ dương thỏa mãn $\dfrac{1}{a} + \dfrac{1}{b} + \dfrac{1}{c} + \dfrac{3}{2}(a + b + c) = \dfrac{15}{2}$. Chứng minh rằng $a^2 + b^2 + c^2 \le 3$.*

**Lời giải.** Ta có

$$\frac{15}{2} = \frac{1}{a} + \frac{1}{b} + \frac{1}{c} + \frac{3}{2}(a + b + c) \ge \frac{9}{a + b + c} + \frac{3}{2}(a + b + c) = \frac{9}{t} + \frac{3}{2}t,$$

với $t = a + b + c > 0 \Rightarrow 3t^2 - 15t + 18 \le 0$ suy ra $2 \le t \le 3 \Rightarrow 0 < a, b, c < 3$. Ta cần tìm hai số $m, n$ sao cho đồ thị hàm số có dạng $y = m\left(\dfrac{1}{x} + \dfrac{3}{2}x\right) + n$ nằm phía trên đồ thị $y = x^2$ trong khoảng $(0; 3)$ và tiếp xúc với đồ thị này tại điểm $x_0 = 1$. Vậy điều kiện cần là hệ phương trình

$$\begin{cases} x^2 = m\left(\dfrac{1}{x} + \dfrac{3}{2}x\right) + n \\ 2x = m\left(-\dfrac{1}{x^2} + \dfrac{3}{2}\right) \end{cases}$$

có một nghiệm là $x_0 = 1$. Từ đây ta sẽ có $m = 4$ và $n = -9$. Ta chứng minh $4\left(\dfrac{1}{x} + \dfrac{3}{2}x\right) - 9 \ge x^2, \forall x \in (0; 3)$ (*). Thật vậy, $(*) \Leftrightarrow (x - 1)^2(x - 4) \le 0$, đúng $\forall x \in (0; 3)$. Từ đó, suy ra

$$a^2 + b^2 + c^2 \le 4\left[\frac{1}{a} + \frac{1}{b} + \frac{1}{c} + \frac{3}{2}(a + b + c)\right] - 27 = 4 \cdot \frac{15}{2} - 27 = 3.$$

Đẳng thức xảy ra $\Leftrightarrow a = b = c = 1$.

**Thí dụ 6.** *Cho các số dương $a, b, c$. Chứng minh*

$$\frac{a^2}{a^2 + b^2 + c^2 + 3bc} + \frac{b^2}{a^2 + b^2 + c^2 + 3ac} + \frac{c^2}{a^2 + b^2 + c^2 + 3ab} \ge \frac{1}{2}.$$

**Lời giải.** Do BĐT có dạng đồng bậc nên có thể giả sử $a^2 + b^2 + c^2 = 3$. BĐT trở thành $\dfrac{a^2}{1 + bc} + \dfrac{b^2}{1 + ac} + \dfrac{c^2}{1 + ab} \ge \dfrac{3}{2}$. Ta có $3 = a^2 + b^2 + c^2 \ge 3\sqrt[3]{a^2 b^2 c^2} \Rightarrow abc \le 1$. Suy ra

$$\frac{a^2}{1 + bc} + \frac{b^2}{1 + ac} + \frac{c^2}{1 + ab} = \frac{a^3}{a + abc} + \frac{b^3}{b + abc} + \frac{c^3}{c + abc} \ge \frac{a^3}{1 + a} + \frac{b^3}{1 + b} + \frac{c^3}{1 + c}.$$

Ta có $\dfrac{x^3}{1 + x} \ge \dfrac{5x^2 - 1}{8} \Leftrightarrow 3x^3 - 5x^2 + x + 1 \ge 0 \Leftrightarrow (x - 1)^2(3x + 1) \ge 0$ (đúng với mọi $x > 0$). Suy ra $\dfrac{a^3}{1 + a} + \dfrac{b^3}{1 + b} + \dfrac{c^3}{1 + c} \ge \dfrac{1}{8}[5(a^2 + b^2 + c^2) - 3] = \dfrac{3}{2}$. Từ đó ta có đpcm. $\square$

### 2.4. Các bài toán bất đẳng thức đồng bậc, có hiệu giữa bậc của tử và bậc của mẫu khác 1

**Thí dụ 7.** *Cho các số $a, b, c$ dương. Chứng minh rằng*

$$\frac{a^3 - b^3}{a + 3b} + \frac{b^3 - c^3}{b + 3c} + \frac{c^3 - a^3}{c + 3a} \ge 0.$$

**Lời giải.** Ta cần tìm hai số $m, n$ sao cho đồ thị hàm số có dạng $y = mx^2 + n$ nằm phía dưới đồ thị $y = \dfrac{x^3 - 1}{x + 3}$ trong khoảng $(0; +\infty)$ và tiếp xúc với đồ thị này tại điểm $x_0 = 1$. Vậy điều kiện cần là hệ phương trình

$$\begin{cases} \dfrac{x^3 - 1}{x + 3} = mx^2 + n \\ \dfrac{2x^3 + 9x^2 + 1}{(x + 3)^2} = 2mx \end{cases}$$

có một nghiệm là $x_0 = 1$. Từ đây sẽ có $m = \dfrac{3}{8}$ và $n = -\dfrac{3}{8}$. Ta chứng minh

$$\frac{x^3 - 1}{x + 3} \ge \frac{3}{8}(x^2 - 1), \quad \forall x \in (0; +\infty). \tag{*}$$

Thật vậy $(*) \Leftrightarrow 8x^3 - 8 \ge 3x^3 - 3x + 9x^2 - 9 \Leftrightarrow 5x^3 - 9x^2 + 3x + 1 \ge 0 \Leftrightarrow (x^2 - 2x + 1)(5x + 1) \ge 0$ (đúng với mọi $x > 0$). Thay $x$ lần lượt bởi $\dfrac{a}{b}, \dfrac{b}{c}, \dfrac{c}{a} > 0$ vào (*) ta được

$$\frac{a^3 - b^3}{a + 3b} \ge \frac{3}{8}(a^2 - b^2); \quad \frac{b^3 - c^3}{b + 3c} \ge \frac{3}{8}(b^2 - c^2); \quad \frac{c^3 - a^3}{c + 3a} \ge \frac{3}{8}(c^2 - a^2).$$

Suy ra $\dfrac{a^3 - b^3}{a + 3b} + \dfrac{b^3 - c^3}{b + 3c} + \dfrac{c^3 - a^3}{c + 3a} \ge 0$. Đẳng thức xảy ra $\Leftrightarrow a = b = c$. $\square$

**Thí dụ 8.** *Cho các số $a, b, c$ dương. Chứng minh rằng*

$$\frac{a^4}{a + 4b} + \frac{b^4}{b + 4c} + \frac{c^4}{c + 4a} \ge \frac{a^3 + b^3 + c^3}{5}.$$

**Lời giải.** Ta cần tìm hai số $m, n$ sao cho đồ thị hàm số có dạng $y = mx^3 + n$ nằm phía dưới đồ thị $y = \dfrac{x^4}{x + 4}$ trong khoảng $(0; +\infty)$ và tiếp xúc với đồ thị này tại điểm $x_0 = 1$. Vậy điều kiện cần là hệ phương trình

$$\begin{cases} \dfrac{x^4}{x + 4} = mx^3 + n \\ \dfrac{3x^4 + 16x^3}{(x + 4)^2} = 3mx^2 \end{cases}$$

có một nghiệm là $x_0 = 1$. Từ đây ta sẽ có $m = \dfrac{19}{75}$ và $n = -\dfrac{4}{75}$. Ta chứng minh $\dfrac{x^4}{x + 4} \ge \dfrac{19x^3 - 4}{75}, \forall x \in (0; +\infty)$ (*). Thật vậy $\dfrac{x^4}{x + 4} \ge \dfrac{19x^3 - 4}{75} \Leftrightarrow (x^2 - 2x + 1)(56x^2 + 36x + 16) \ge 0$ (đúng với mọi $x > 0$). Thay $x$ lần lượt bởi $\dfrac{a}{b}, \dfrac{b}{c}, \dfrac{c}{a} > 0$ vào (*) ta được

$$\frac{a^4}{a + 4b} \ge \frac{1}{75}(19a^3 - 4b^3); \quad \frac{b^4}{b + 4c} \ge \frac{1}{75}(19b^3 - 4c^3); \quad \frac{c^4}{c + 4a} \ge \frac{1}{75}(19c^3 - 4a^3).$$

Suy ra $\dfrac{a^4}{a + 4b} + \dfrac{b^4}{b + 4c} + \dfrac{c^4}{c + 4a} \ge \dfrac{a^3 + b^3 + c^3}{5}$. Đẳng thức xảy ra $\Leftrightarrow a = b = c$. $\square$

### 2.5. Các bài toán bất đẳng thức "kẹp" và tìm cả hai giá trị lớn nhất và giá trị nhỏ nhất của biểu thức

Đôi khi, ta chỉ cần đồ thị hàm số $y = f(x)$ nằm dưới (hoặc nằm trên) đồ thị hàm số $y = ag(x) + b$ trên khoảng $(\alpha; \beta)$ (hoặc đoạn $[\alpha; \beta]$) cần thiết, mà không cần tiếp xúc. Ta xét một số thí dụ sau.

**Thí dụ 9.** *Cho các số $a, b, c$ không âm thỏa mãn $a^2 + b^2 + c^2 = 3$. Chứng minh rằng*

$$1 \le \frac{1}{a^2 + a + 1} + \frac{1}{b^2 + b + 1} + \frac{1}{c^2 + c + 1} \le \frac{30 - \sqrt{3}}{13}.$$

**Lời giải.**

- Trước hết ta chứng minh bất đẳng thức trái. Bất đẳng thức này đạt dấu "=" tại "tâm", có nghĩa là ba biến bằng nhau. Trong trường hợp này ta có thể dùng điều kiện hai đồ thị tiếp xúc nhau để tìm đồ thị ước lượng. Ta có $(a + b + c)^2 \le 3(a^2 + b^2 + c^2) = 9 \Rightarrow a + b + c \le 3$. Ta chứng minh $\dfrac{1}{x^2 + x + 1} \ge \dfrac{2 - x}{3}, \forall x > 0$ (*). Thật vậy, $(*) \Leftrightarrow x^3 - x^2 - x + 1 \ge 0 \Leftrightarrow (x - 1)^2(x + 1) \ge 0$ (đúng với mọi $x \ge 0$). Suy ra

$$\frac{1}{a^2 + a + 1} + \frac{1}{b^2 + b + 1} + \frac{1}{c^2 + c + 1} \ge \frac{6 - (a + b + c)}{3} \ge 1.$$

Đẳng thức xảy ra $\Leftrightarrow a = b = c = 1$. $\square$

*Chú ý.* Nếu ước lượng qua đồ thị có dạng $y = mx^2 + n$ thì ta được $\dfrac{1}{x^2 + x + 1} \ge \dfrac{3 - x^2}{6}, \forall x > 0$ (*). Thật vậy, $(*) \Leftrightarrow (x^2 - 2x + 1)(x^2 + 3x + 3) \ge 0$ (đúng $\forall x \ge 0$).

- Tiếp theo, ta chứng minh bất đẳng thức phải. Nhận thấy, khi $a = b = 0, c = \sqrt{3}$ (và các hoán vị) thì dấu "=" của bất đẳng thức xảy ra. Do đó, ta ước lượng đồ thị có dạng $y = mx^2 + n$ nằm trên đồ thị $y = \dfrac{1}{x^2 + x + 1}$ trên đoạn $[0; \sqrt{3}]$ và hai đồ thị cắt nhau tại hai điểm có hoành độ $x = 0$ và $x = \sqrt{3}$. Vậy phương trình hoành độ giao điểm của hai đồ thị $\dfrac{1}{x^2 + x + 1} = mx^2 + n$ có hai nghiệm là $0$ và $\sqrt{3}$. Suy ra

$$\begin{cases} n = 1 \\ 3m + n = \dfrac{1}{4 + \sqrt{3}} \end{cases} \Leftrightarrow \begin{cases} n = 1 \\ m = \dfrac{-3 - \sqrt{3}}{3(4 + \sqrt{3})} = -\dfrac{9 + \sqrt{3}}{39}. \end{cases}$$

Ta chứng minh $\dfrac{1}{x^2 + x + 1} \le 1 - \dfrac{9 + \sqrt{3}}{39} x^2, \forall x \in [0; \sqrt{3}]$ (*). Thật vậy, $(*) \Leftrightarrow x(x - \sqrt{3})\left[(9 + \sqrt{3})x^2 + (12 + 10\sqrt{3})x + 13\sqrt{3}\right] \le 0$, đúng $\forall x \in [0; \sqrt{3}]$. Suy ra

$$\frac{1}{a^2 + a + 1} + \frac{1}{b^2 + b + 1} + \frac{1}{c^2 + c + 1} \le 3 - \frac{9 + \sqrt{3}}{39}(a^2 + b^2 + c^2) = \frac{30 - \sqrt{3}}{13}.$$

Đẳng thức xảy ra $\Leftrightarrow a = b = 0, c = \sqrt{3}$ và các hoán vị. $\square$

**Thí dụ 10.** *Cho các số không âm $x, y, z$ thỏa mãn $x + y + z = 3$. Tìm giá trị nhỏ nhất và giá trị lớn nhất của*

$$P = \sqrt{x^2 - x + 1} + \sqrt{y^2 - y + 1} + \sqrt{z^2 - z + 1}.$$

**Lời giải.** Phương trình tiếp tuyến của hàm số $f(x) = \sqrt{x^2 - x + 1}$ tại $x_0 = 1$ là $y = \dfrac{1}{2}(x + 1)$. Với $x \ge 0$ ta có $\sqrt{x^2 - x + 1} \ge \dfrac{1}{2}(x + 1) \Leftrightarrow 4x^2 - 4x + 4 \ge x^2 + 2x + 1 \Leftrightarrow 3(x - 1)^2 \ge 0$ (đúng với mọi $x \ge 0$). Do đó

$$P = \sqrt{x^2 - x + 1} + \sqrt{y^2 - y + 1} + \sqrt{z^2 - z + 1} \ge \frac{1}{2}(x + y + z + 3) = 3.$$

Vậy $\min P = 3 \Leftrightarrow x = y = z = 1$.

Ta cần tìm 2 số $a, b$ sao cho đồ thị hàm số $y = \sqrt{x^2 - x + 1}$ nằm dưới đồ thị $y = ax + b$ trên đoạn $[0; 3]$ và hai đồ thị cắt nhau tại hai điểm đầu mút $0$ và $3$. Tức là phương trình hoành độ giao điểm $\sqrt{x^2 - x + 1} = ax + b$ có hai nghiệm là $0$ và $3$. Suy ra $\begin{cases} 1 = b \\ \sqrt{7} = 3a + b \end{cases} \Leftrightarrow \begin{cases} b = 1 \\ a = \dfrac{\sqrt{7} - 1}{3}. \end{cases}$ Ta chứng minh

$$\sqrt{x^2 - x + 1} \le \frac{\sqrt{7} - 1}{3} x + 1, \quad \forall x \in [0; 3]. \tag{*}$$

Thật vậy, $(*) \Leftrightarrow \dfrac{-1 - 2\sqrt{7}}{9} x(x - 3) \ge 0$ (đúng với mọi $x \in [0; 3]$). Đẳng thức xảy ra $\Leftrightarrow x = 0$ hoặc $x = 3$. Suy ra

$$P = \sqrt{x^2 - x + 1} + \sqrt{y^2 - y + 1} + \sqrt{z^2 - z + 1} \le \frac{\sqrt{7} - 1}{3}(x + y + z) + 3 = \sqrt{7} + 2.$$

Đẳng thức xảy ra $\Leftrightarrow x = 3, y = z = 0$ và các hoán vị. Vậy $\max P = \sqrt{7} + 2$. $\square$

## Bài tập

1. Cho $x, y, z$ dương thỏa mãn $x^2 + y^2 + z^2 = 1$. Chứng minh $\dfrac{1}{x} + \dfrac{1}{y} + \dfrac{1}{z} + (x + y + z) \ge 4\sqrt{3}$.
2. Cho $a, b, c, d$ dương thỏa mãn $a^2 + b^2 + c^2 + d^2 = 1$. Chứng minh $\dfrac{1}{a} + \dfrac{1}{b} + \dfrac{1}{c} + \dfrac{1}{d} + 8(a + b + c + d) \ge 24$.
3. Cho các số thực $a, b, c$ dương thỏa mãn $a^2 + b^2 + c^2 = 3$. Chứng minh rằng $\dfrac{4a}{a^2 - 2a + 5} + \dfrac{4b}{b^2 - 2b + 5} + \dfrac{4c}{c^2 - 2c + 5} \ge 3$.
4. Cho $a, b, c$ dương thỏa mãn $a^2 + b^2 + c^2 = 1$. Chứng minh rằng $\dfrac{1}{1 - a} + \dfrac{1}{1 - b} + \dfrac{1}{1 - c} \ge \dfrac{3\sqrt{3} + 9}{2}$.
5. Cho $x, y$ dương thỏa mãn $x + y = 1$. Tìm GTNN của biểu thức $A = \dfrac{x}{\sqrt{1 - x}} + \dfrac{y}{\sqrt{1 - y}}$.
6. Cho $0 < x, y, z < 1$ thỏa mãn $x + y + z = 2$. Tìm GTNN của biểu thức $A = \dfrac{x}{\sqrt{1 - x}} + \dfrac{y}{\sqrt{1 - y}} + \dfrac{z}{\sqrt{1 - z}}$.
7. Cho $a, b, c, d$ dương. Chứng minh rằng $\dfrac{a^3}{(a + b)(a + c)(a + d)} + \dfrac{b^3}{(b + c)(b + d)(b + a)} + \dfrac{c^3}{(c + d)(c + a)(c + b)} + \dfrac{d^3}{(d + a)(d + b)(d + c)} \ge \dfrac{1}{2}$.
8. Cho $a, b, c$ dương thỏa mãn $a^2 + b^2 + c^2 = 3$. Chứng minh rằng $\dfrac{1}{2 - a} + \dfrac{1}{2 - b} + \dfrac{1}{2 - c} \ge 3$.
9. Cho $a, b, c, d$ dương thỏa mãn $a + b + c + d = 1$. Chứng minh rằng $\dfrac{1 + \sqrt{a}}{1 - a} + \dfrac{1 + \sqrt{b}}{1 - b} + \dfrac{1 + \sqrt{c}}{1 - c} + \dfrac{1 + \sqrt{d}}{1 - d} \ge 8$.
10. Cho $a, b, c$ không âm thỏa mãn $a^2 + b^2 + c^2 = 3$. Tìm GTLN và GTNN của biểu thức $P = \dfrac{a^3}{1 + a} + \dfrac{b^3}{1 + b} + \dfrac{c^3}{1 + c}$.
11. Cho các số thực dương $a, b, c$ thỏa mãn $a + b + c = \dfrac{9}{4}$. Tìm GTLN của biểu thức $S = \left(a + \sqrt{a^2 + 1}\right)^b \left(b + \sqrt{b^2 + 1}\right)^c \left(c + \sqrt{c^2 + 1}\right)^a$.
12. Cho $a, b, c$ dương. Chứng minh $\dfrac{(b + c - a)^2}{a^2 + (b + c)^2} + \dfrac{(c + a - b)^2}{b^2 + (c + a)^2} + \dfrac{(a + b - c)^2}{c^2 + (a + b)^2} \ge \dfrac{3}{5}$.
13. Cho hai số thực $x, y$ thỏa mãn $x^2 + y^2 = 2$. Tìm GTLN và GTNN của biểu thức $P = x^3 + y^3 + 10(x + y)$.
