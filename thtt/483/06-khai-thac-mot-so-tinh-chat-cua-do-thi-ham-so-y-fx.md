---
layout: thtt_article
title: "Khai thác một số tính chất của đồ thị hàm số y = f'(x)"
slug: 06-khai-thac-mot-so-tinh-chat-cua-do-thi-ham-so-y-fx
section: "Chuẩn bị cho kỳ thi Trung học phổ thông Quốc gia"
author: "Nguyễn Văn Cường (GV THPT Mỹ Đức A, Hà Nội)"
issue: 483
month: "09"
year: 2017
magazine_pages: "12–15, tiếp tr. 34"
pages: [14, 15, 16, 17, 36]
lang: vi
permalink: /thtt/483/06-khai-thac-mot-so-tinh-chat-cua-do-thi-ham-so-y-fx/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/483/photos/header-thptqg.webp' | relative_url }}" alt="Chuyên mục Chuẩn bị cho kỳ thi THPT Quốc gia">
</figure>

Trong kỳ thi THPT Quốc gia năm 2017, nhiều câu hỏi vận dụng cao khai thác các tính chất của hàm số $y = f(x)$ thông qua đồ thị đạo hàm $y = f'(x)$. Dưới đây là các ví dụ tiêu biểu và phương pháp giải.

### Thí dụ 1 *(Thi thử THPT chuyên Lam Sơn, Thanh Hóa)*
Cho $0 < a < b < c < d$ và hàm số $y = f(x)$ có đồ thị $y = f'(x)$ như hình vẽ. Gọi $M, m$ lần lượt là giá trị lớn nhất và nhỏ nhất của $f(x)$ trên $[0; d]$. Khẳng định nào đúng?

A. $M + m = f(0) + f(c)$. &nbsp; B. $M + m = f(d) + f(c)$. &nbsp; C. $M + m = f(b) + f(a)$. &nbsp; D. $M + m = f(0) + f(a)$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/483/figures/hinh-11-fprime-td1.svg' | relative_url }}" alt="Đồ thị y = f'(x) trong Thí dụ 1">
  <figcaption>Đồ thị $y = f'(x)$ trong Thí dụ 1</figcaption>
</figure>

**Lời giải.** Dựa vào dấu của $f'(x)$ trên $[0; d]$ (âm trên $(0; a)$, dương trên $(a; b)$, âm trên $(b; c)$, dương trên $(c; d)$), ta có $M \in \{f(0), f(b), f(d)\}$ và $m \in \{f(a), f(c)\}$. Gọi $S_1, S_2, S_3, S_4$ lần lượt là diện tích hình phẳng giới hạn bởi $y = f'(x)$ và trục hoành trên $[0; a], [a; b], [b; c], [c; d]$. Từ đồ thị:
- $S_1 > S_2 \Rightarrow -\int_0^a f'(x)\,dx > \int_a^b f'(x)\,dx \Leftrightarrow f(0) - f(a) > f(b) - f(a) \Rightarrow f(0) > f(b)$.
- $S_1 > S_4 \Rightarrow f(0) - f(a) > f(d) - f(c) \Rightarrow f(0) > f(d) + f(a) - f(c)$.
- $S_3 > S_2 \Rightarrow f(b) - f(c) > f(b) - f(a) \Rightarrow f(a) > f(c)$.

Suy ra $M = f(0)$ và $m = f(c)$. Chọn **A**.

### Thí dụ 2 *(Đề THPT QG năm 2017)*
Cho hàm số $y = f(x)$ có đồ thị $y = f'(x)$ như hình vẽ. Đặt $g(x) = 2f(x) - (x+1)^2$. Mệnh đề nào đúng?

A. $g(3) > g(-3) > g(1)$. &nbsp; B. $g(-3) > g(3) > g(1)$. &nbsp; C. $g(1) > g(-3) > g(3)$. &nbsp; D. $g(1) > g(3) > g(-3)$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/483/figures/hinh-12-fprime-td2.svg' | relative_url }}" alt="Đồ thị y = f'(x) trong Thí dụ 2">
  <figcaption>Đồ thị $y = f'(x)$ trong Thí dụ 2</figcaption>
</figure>

**Lời giải.**
**Cách 1.** Ta có $g'(x) = 2\left[f'(x) - (x+1)\right]$. Đường thẳng $y = x + 1$ cắt đồ thị $y = f'(x)$ tại $(-3; -2), (1; 2), (3; 4)$. Gọi $S_1, S_2$ là diện tích giữa hai đồ thị trên $[-3; 1]$ và $[1; 3]$. Từ hình vẽ:
- $S_1 > S_2 \Leftrightarrow \int_{-3}^1 [f'(x)-(x+1)]\,dx > \int_1^3 [(x+1)-f'(x)]\,dx \Leftrightarrow g(1) - g(-3) > g(1) - g(3) \Leftrightarrow g(3) > g(-3)$.
- $S_2 = -\left[2f(x)-(x+1)^2\right]_1^3 = g(1) - g(3) > 0 \Leftrightarrow g(1) > g(3)$.

Suy ra $g(1) > g(3) > g(-3)$. Chọn **D**.

**Cách 2.** Đếm số ô vuông (mỗi ô diện tích $1$): $\int_1^3 f'(x)\,dx < 6 = \int_1^3 (x+1)\,dx \Rightarrow g(1) > g(3)$, và $\int_{-3}^3 f'(x)\,dx > 6 = \int_{-3}^3 (x+1)\,dx \Rightarrow g(3) > g(-3)$. Chọn **D**.

### Thí dụ 3 *(Thi thử THPT Chu Văn An, Hà Nội, 2017)*
Cho $y = f(x)$ có đạo hàm cấp hai trên $\mathbb{R}$. Đồ thị của $y = f(x), y = f'(x), y = f''(x)$ lần lượt là các đường cong nào?

A. $(C_3), (C_1), (C_2)$. &nbsp; B. $(C_1), (C_2), (C_3)$. &nbsp; C. $(C_3), (C_2), (C_1)$. &nbsp; D. $(C_1), (C_3), (C_2)$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/483/figures/hinh-13-fprime-td3.svg' | relative_url }}" alt="Ba đường cong (C1), (C2), (C3) trong Thí dụ 3">
  <figcaption>Ba đường cong trong Thí dụ 3</figcaption>
</figure>

**Lời giải.** Hình chiếu các điểm cực trị của $(C_3)$ lên $Ox$ trùng với giao điểm của $(C_1)$ với $Ox$; tương tự cực trị của $(C_1)$ ứng với giao điểm của $(C_2)$ với $Ox$. Vậy thứ tự là $(C_3), (C_1), (C_2)$. Chọn **A**.

### Thí dụ 4 *(Thi thử THPT chuyên Thái Bình)*
Đồ thị $y = f'(x)$ cắt $Ox$ tại ba điểm có hoành độ $a < b < c$ như hình vẽ. Mệnh đề nào đúng?

A. $f(c) > f(a) > f(b)$. &nbsp; B. $f(c) > f(b) > f(a)$. &nbsp; C. $f(a) > f(b) > f(c)$. &nbsp; D. $f(b) > f(a) > f(c)$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/483/figures/hinh-14-fprime-td4.svg' | relative_url }}" alt="Đồ thị y = f'(x) trong Thí dụ 4">
  <figcaption>Đồ thị $y = f'(x)$ trong Thí dụ 4</figcaption>
</figure>

**Lời giải.** Diện tích $S_1 = -\int_a^b f'(x)\,dx = f(a) - f(b) > 0 \Rightarrow f(a) > f(b)$, và $S_2 = \int_b^c f'(x)\,dx = f(c) - f(b) > 0 \Rightarrow f(c) > f(b)$. Vì $S_1 < S_2$ nên $f(a) - f(b) < f(c) - f(b) \Rightarrow f(c) > f(a) > f(b)$. Chọn **A**.

### Thí dụ 5 *(Thi thử Sở GD&ĐT Long An, 2017)*
Từ đồ thị $y = f'(x)$ trên khoảng $K$ như hình vẽ, hỏi phương trình $f(x) = m$ ($m \in \mathbb{R}$) có nhiều nhất bao nhiêu nghiệm trên $K$?

A. $5$. &nbsp; B. $2$. &nbsp; C. $4$. &nbsp; D. $3$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/483/figures/hinh-15-fprime-td5.svg' | relative_url }}" alt="Đồ thị y = f'(x) trong Thí dụ 5">
  <figcaption>Đồ thị $y = f'(x)$ trong Thí dụ 5</figcaption>
</figure>

**Lời giải.** Ta thấy $f'(x) < 0$ trên $(-\infty; -1)$ và $f'(x) \ge 0$ trên $(-1; +\infty)$ (chỉ bằng $0$ tại $x = 0, 2$). Hàm $f(x)$ giảm trên $(-\infty; -1)$ và tăng trên $(-1; +\infty)$, đạt cực tiểu duy nhất tại $x = -1$. Do đó $f(x) = m$ có tối đa $2$ nghiệm. Chọn **B**.

### Thí dụ 6 *(Thi thử THPT chuyên ĐH Vinh, lần 4 năm 2017)*
Cho đồ thị $y = f'(x)$ như hình vẽ và biết $f(0) + f(3) = f(2) + f(5)$. Giá trị nhỏ nhất và lớn nhất của $f(x)$ trên $[0; 5]$ lần lượt là:

A. $f(0), f(5)$. &nbsp; B. $f(2), f(0)$. &nbsp; C. $f(1), f(5)$. &nbsp; D. $f(2), f(5)$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/483/figures/hinh-16-fprime-td6.svg' | relative_url }}" alt="Đồ thị y = f'(x) trong Thí dụ 6">
  <figcaption>Đồ thị $y = f'(x)$ trong Thí dụ 6</figcaption>
</figure>

**Lời giải.** Trên $[0; 5]$, $f'(x) < 0$ trên $(0; 2)$ và $f'(x) > 0$ trên $(2; 5)$, nên $\min_{[0; 5]} f(x) = f(2)$ và $f(3) > f(2)$. Từ giả thiết $f(0) - f(5) = f(2) - f(3) < 0 \Rightarrow f(5) > f(0)$. Vậy $\max_{[0; 5]} f(x) = f(5)$. Chọn **D**.

### Thí dụ 7
Cho đồ thị $y = f'(x)$ trên khoảng $K$ như hình vẽ. Hàm số $f(x)$ có bao nhiêu điểm cực trị?

A. $0$. &nbsp; B. $1$. &nbsp; C. $2$. &nbsp; D. $3$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/483/figures/hinh-17-fprime-td7.svg' | relative_url }}" alt="Đồ thị y = f'(x) trong Thí dụ 7">
  <figcaption>Đồ thị $y = f'(x)$ trong Thí dụ 7</figcaption>
</figure>

**Lời giải.** Phương trình $f'(x) = 0$ có ba nghiệm $x = -1, 0, 2$, nhưng $f'(x)$ chỉ đổi dấu (từ âm sang dương) khi qua $x = -1$. Vậy $f(x)$ có đúng $1$ điểm cực trị. Chọn **B**.

### Thí dụ 8
Cho đồ thị $f'(x)$ như hình vẽ. Hàm số $f(x)$ có mấy điểm cực trị?

A. $1$. &nbsp; B. $2$. &nbsp; C. $3$. &nbsp; D. $4$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/483/figures/hinh-18-fprime-td8.svg' | relative_url }}" alt="Đồ thị y = f'(x) trong Thí dụ 8">
  <figcaption>Đồ thị $y = f'(x)$ trong Thí dụ 8</figcaption>
</figure>

**Lời giải.** $f'(x) = 0$ có $4$ nghiệm nhưng chỉ đổi dấu $3$ lần (tiếp xúc trục hoành tại nghiệm lớn nhất). Vậy $f(x)$ có $3$ điểm cực trị. Chọn **C**.

### Thí dụ 9 *(Thi thử THPT chuyên ĐH Vinh, lần 3 năm 2017)*
Cho đồ thị $y = f'(x)$ trên $[-2; 6]$ như hình vẽ. Tìm khẳng định đúng:

A. $\max_{[-2;6]} f(x) = f(-2)$. &nbsp; B. $\max_{[-2;6]} f(x) = f(2)$. &nbsp; C. $\max_{[-2;6]} f(x) = f(6)$. &nbsp; D. $\max_{[-2;6]} f(x) = f(-1)$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/483/figures/hinh-19-fprime-td9.svg' | relative_url }}" alt="Đồ thị y = f'(x) trong Thí dụ 9">
  <figcaption>Đồ thị $y = f'(x)$ trong Thí dụ 9</figcaption>
</figure>

**Lời giải.** $f(x)$ tăng trên $[-2; -1]$, giảm trên $[-1; 2]$, tăng trên $[2; 6]$, nên giá trị lớn nhất đạt tại $x = -1$ hoặc $x = 6$. So sánh hai phần diện tích: $S_1 = f(-1) - f(2)$ trên $[-1; 2]$ và $S_2 = f(6) - f(2)$ trên $[2; 6]$. Từ hình vẽ thấy $S_2 > S_1 \Rightarrow f(6) > f(-1)$. Chọn **C**.

### Thí dụ 10 *(Thi thử Sở GD&ĐT Hà Nội, tháng 3/2017)*
Cho $y = f(x) = ax^3 + bx^2 + cx + d$ có đồ thị $(C)$ tiếp xúc đường thẳng $y = 4$ tại điểm có hoành độ âm, và đồ thị $y = f'(x)$ như hình vẽ. Tính diện tích $S$ giới hạn bởi $(C)$ và trục hoành.

A. $S = 9$. &nbsp; B. $S = \dfrac{27}{4}$. &nbsp; C. $S = \dfrac{21}{4}$. &nbsp; D. $S = \dfrac{5}{4}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/483/figures/hinh-20-fprime-td10.svg' | relative_url }}" alt="Đồ thị y = f'(x) trong Thí dụ 10">
  <figcaption>Đồ thị $y = f'(x)$ trong Thí dụ 10</figcaption>
</figure>

**Lời giải.** Parabol $y = f'(x)$ qua $(-1; 0), (1; 0), (0; -3)$ nên $f'(x) = 3x^2 - 3 \Rightarrow f(x) = x^3 - 3x + C$. Tiếp xúc $y = 4$ tại $x_0 < 0$ cho $f'(x_0) = 0 \Rightarrow x_0 = -1$ và $f(-1) = 4 \Rightarrow C = 2$. Vậy $f(x) = x^3 - 3x + 2 = (x-1)^2(x+2)$, có nghiệm $x = -2, x = 1$. Diện tích cần tìm là:
$$S = \int_{-2}^1 (x^3 - 3x + 2)\,dx = \frac{27}{4}.$$
Chọn **B**.

### Thí dụ 11 *(Thi thử Sở GD&ĐT Hà Nội, tháng 3/2017)*
Cho $f'(x) = x(x-1)^2(x+1)^3$. Hàm số $y = f(x)$ có bao nhiêu điểm cực trị?

A. $3$. &nbsp; B. $0$. &nbsp; C. $2$. &nbsp; D. $1$.

**Lời giải.** $f'(x) = 0$ tại $x = -1, 0, 1$, đổi dấu khi qua các nghiệm bội lẻ $x = -1$ và $x = 0$ (không đổi dấu qua nghiệm bội chẵn $x = 1$). Vậy $f(x)$ có $2$ điểm cực trị. Chọn **C**.

### Thí dụ 12
Cho $y = f(x) = ax^3 + bx^2 + cx + d$ đi qua gốc tọa độ và có đồ thị $y = f'(x)$ như hình vẽ. Giá trị $f(3) - f(1)$ là:

A. $24$. &nbsp; B. $26$. &nbsp; C. $28$. &nbsp; D. $30$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/483/figures/hinh-21-fprime-td12.svg' | relative_url }}" alt="Đồ thị y = f'(x) trong Thí dụ 12">
  <figcaption>Đồ thị $y = f'(x)$ trong Thí dụ 12</figcaption>
</figure>

**Lời giải.** Đồ thị $f'(x)$ nhận trục tung làm trục đối xứng nên $b = 0$, tức $f'(x) = 3ax^2 + c$. Đi qua $(0; 2)$ và $(1; 5)$ cho $c = 2, a = 1 \Rightarrow f'(x) = 3x^2 + 2 \Rightarrow f(x) = x^3 + 2x$ (vì $f(0) = 0$). Suy ra $f(3) - f(1) = 33 - 3 = 30$. Chọn **D**.

## Bài tập vận dụng

**Bài 1.** Đồ thị của ba hàm số $y = f(x), y = f'(x), y = f''(x)$ được vẽ như hình dưới. Thứ tự tương ứng là:

A. $(C_3); (C_2); (C_1)$. &nbsp; B. $(C_2); (C_1); (C_3)$. &nbsp; C. $(C_2); (C_3); (C_1)$. &nbsp; D. $(C_1); (C_3); (C_2)$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/483/figures/hinh-22-fprime-bt1.svg' | relative_url }}" alt="Bài tập vận dụng 1">
  <figcaption>Hình vẽ Bài tập vận dụng 1</figcaption>
</figure>

**Bài 2.** *(Thi thử THPT chuyên Lào Cai)* Cho hàm số $y = f(x)$ có đồ thị $y = f'(x)$ cắt trục $Ox$ tại ba điểm có hoành độ $a < b < c$ như hình vẽ. Mệnh đề nào đúng?

A. $(f(b)-f(a))(f(b)-f(c)) < 0$. &nbsp; B. $f(c) > f(b) > f(a)$. &nbsp; C. $f(c) + f(a) - 2f(b) > 0$. &nbsp; D. $f(a) > f(b) > f(c)$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/483/figures/hinh-23-fprime-bt2.svg' | relative_url }}" alt="Bài tập vận dụng 2">
  <figcaption>Hình vẽ Bài tập vận dụng 2</figcaption>
</figure>

**Bài 3.** Cho hàm số $y = f(x)$ có đạo hàm $f'(x) = (x-1)(x^2-2)(x^4-4)$. Số điểm cực trị của hàm số $y = f(x)$ là:

A. $3$. &nbsp; B. $2$. &nbsp; C. $4$. &nbsp; D. $1$.
