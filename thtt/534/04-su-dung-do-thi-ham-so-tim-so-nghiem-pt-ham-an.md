---
layout: thtt_article
title: "Phương pháp sử dụng đồ thị hàm số để tìm số nghiệm của phương trình hàm ẩn"
slug: su-dung-do-thi-ham-so-tim-so-nghiem-pt-ham-an
section: "Chuẩn bị cho kỳ thi THPTQG"
author: "Trần Văn Đức (GV THPT Cẩm Bình, Cẩm Xuyên, Hà Tĩnh)"
issue: 534
month: 12
year: 2021
magazine_pages: "9–12"
pages: "9–12"
lang: vi
permalink: /thtt/534/su-dung-do-thi-ham-so-tim-so-nghiem-pt-ham-an/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/534/photos/sec-thptqg.webp' | relative_url }}" alt="Chuẩn bị cho kỳ thi Trung học phổ thông Quốc gia">
</figure>

Khai thác các chủ đề liên quan đến đồ thị rất phù hợp với hình thức thi trắc nghiệm nhằm phát triển tư duy của học sinh. Có rất nhiều kỹ thuật để giải các bài toán phương trình nhưng kỹ thuật dùng đồ thị để tìm số nghiệm của phương trình hàm ẩn là một trong những kỹ thuật hay và ngắn gọn.

Đối với những bài toán tìm số nghiệm phương trình hàm ẩn liên quan đồ thị thì nói chung học sinh không giải ngay được bằng cách sử dụng máy tính bỏ túi mà các em phải nắm được phương pháp giải dạng toán này thì mới giải quyết được bài toán. Thông qua các thí dụ cụ thể, bài viết này sẽ giúp học sinh nắm được phương pháp dùng đồ thị để tìm số nghiệm của phương trình hàm ẩn.

### Câu 1 (Đề thi chính thức THPT Quốc Gia 2021)

Cho hàm số bậc ba $y = f(x)$ có đồ thị là đường cong trong hình dưới.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/534/figures/fig-04-1.svg' | relative_url }}" alt="Đồ thị hàm số bậc ba Câu 1">
</figure>

Số nghiệm thực phân biệt của phương trình $f\big(f(x)\big) = 1$ là

**A.** $9$ &emsp; **B.** $7$ &emsp; **C.** $3$ &emsp; **D.** $6$.

**Lời giải.**

*Cách 1. Dùng đồ thị*

Từ đồ thị ta có:

$$f\big(f(x)\big) = 1 \Leftrightarrow \left[\begin{array}{l} f(x) = 0 \\ f(x) = a \quad (a < -1) \\ f(x) = b \quad (1 < b < 2) \end{array}\right.$$

- Phương trình $f(x) = 0$ có $3$ nghiệm phân biệt.
- Phương trình $f(x) = a$ có $1$ nghiệm.
- Phương trình $f(x) = b$ có $3$ nghiệm phân biệt.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/534/figures/fig-04-1-sol.svg' | relative_url }}" alt="Minh họa tương giao đồ thị Câu 1">
</figure>

Do các nghiệm trên đôi một khác nhau nên phương trình $f\big(f(x)\big) = 1$ có $7$ nghiệm phân biệt. **Chọn B.**

*Cách 2. Dùng bảng biến thiên*

Đặt $t = f(x)$, lúc đó ta có bảng biến thiên của hàm số $y = f(t)$ với $a > 3$:

| $x$ | $-\infty$ | | | $-1$ | | $1$ | | $+\infty$ |
|---|---|---|---|---|---|---|---|---|
| $t = f(x)$ | $-\infty$ | $-1$ | $1$ | $3$ | $1$ | $-1$ | $1$ | $+\infty$ |
| $y = f(t)$ | $-\infty \nearrow$ | $3 \searrow$ | $-1 \nearrow$ | $a \searrow$ | $-1 \nearrow$ | $3 \searrow$ | $-1 \nearrow$ | $+\infty$ |

Dựa vào bảng biến thiên (kẻ đường thẳng $y = 1$), ta thấy phương trình $f\big(f(x)\big) = 1$ có $7$ nghiệm thực phân biệt.

**Nhận xét.** Đây là bài toán hàm ẩn đòi hỏi học sinh biết vận dụng kiến thức đồ thị để tìm sự tương giao của hai đồ thị và từ đó suy ra số nghiệm của phương trình. Qua bài toán trên ta có thể khái quát các bước giải bài toán: *"Cho đồ thị hàm số $y = f(x)$. Tìm số nghiệm của phương trình $f(u) = g(m)$"* như sau:

- **Bước 1:** Biến đổi đưa phương trình về dạng $f(u) = g(m)$.
- **Bước 2:** Dựa vào đồ thị hàm số để xét sự tương giao $y = f(u)$ và $y = g(m)$, giả sử chúng cắt nhau tại các điểm có hoành độ $x_1; x_2; x_3; \dots$
- **Bước 3:** Xét sự tương giao của đồ thị hàm số $y = u$ và $y = x_1, y = x_2, y = x_3, \dots$ để kết luận yêu cầu của bài toán.

Sau đây là các bài toán phát triển từ bài toán trên.

### Câu 2

Cho hàm số bậc ba $f(x) = ax^3 + bx^2 + cx + d$ với $a, b, c, d \in \mathbb{R}$ và $a \neq 0$ có đồ thị như hình vẽ. Hỏi phương trình $f\big(f(x)\big) = 1$ có bao nhiêu nghiệm?

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/534/figures/fig-04-2.svg' | relative_url }}" alt="Đồ thị hàm số Câu 2">
</figure>

**A.** $5$ &emsp; **B.** $6$ &emsp; **C.** $7$ &emsp; **D.** $9$.

**Lời giải.** Dựa vào đồ thị ta có:

$$f\big(f(x)\big) = 1 \Leftrightarrow \left[\begin{array}{l} f(x) = m_1, \quad m_1 \in (-1; 0) \\ f(x) = m_2, \quad m_2 \in (0; 1) \\ f(x) = m_3, \quad m_3 \in (2; +\infty) \end{array}\right.$$

- Phương trình $f(x) = m_1, \; m_1 \in (-1; 0)$ có $3$ nghiệm phân biệt.
- Phương trình $f(x) = m_2, \; m_2 \in (0; 1)$ có $3$ nghiệm phân biệt.
- Phương trình $f(x) = m_3, \; m_3 \in (2; +\infty)$ có $1$ nghiệm duy nhất.

Do các nghiệm trên đôi một khác nhau nên phương trình $f\big(f(x)\big) = 1$ có $7$ nghiệm. **Chọn C.**

### Câu 3

Cho hàm số bậc ba $f(x) = ax^3 + bx^2 + cx + d$ ($a, b, c, d \in \mathbb{R}$ và $a \neq 0$) có đồ thị như hình vẽ. Hỏi phương trình $f\big(2 - f(x)\big) = 0$ có bao nhiêu nghiệm?

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/534/figures/fig-04-3.svg' | relative_url }}" alt="Đồ thị hàm số Câu 3">
</figure>

**A.** $5$ &emsp; **B.** $6$ &emsp; **C.** $7$ &emsp; **D.** $9$.

**Lời giải.** Theo đồ thị ta có:

$$f\big(2 - f(x)\big) = 0 \Leftrightarrow \left[\begin{array}{l} 2 - f(x) = a \\ 2 - f(x) = b \\ 2 - f(x) = c \end{array}\right. \Leftrightarrow \left[\begin{array}{ll} f(x) = 2 - a & (1) \\ f(x) = 2 - b & (2) \\ f(x) = 2 - c & (3) \end{array}\right.$$

Nghiệm của các phương trình $(1), (2), (3)$ lần lượt là hoành độ giao điểm của các đường thẳng $y = 2 - a$; $y = 2 - b$; $y = 2 - c$ với đồ thị hàm số $f(x)$.

- $a \in (-2; -1) \Rightarrow 2 - a \in (3; 4)$, suy ra phương trình $(1)$ có đúng $1$ nghiệm.
- $b \in (0; 1) \Rightarrow 2 - b \in (1; 2)$, suy ra phương trình $(2)$ có đúng $1$ nghiệm.
- $c \in (1; 2) \Rightarrow 2 - c \in (0; 1)$, suy ra phương trình $(3)$ có $3$ nghiệm phân biệt.

**Kết luận:** Có tất cả $5$ nghiệm phân biệt. **Chọn A.**

### Câu 4

Cho hàm số bậc ba $f(x) = ax^3 + bx^2 + cx + d$ với $a, b, c, d \in \mathbb{R}$ và $a \neq 0$ có đồ thị như hình vẽ. Hỏi phương trình $f\big(f(x)\big) = 0$ có bao nhiêu nghiệm thực phân biệt?

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/534/figures/fig-04-4.svg' | relative_url }}" alt="Đồ thị hàm số Câu 4">
</figure>

**A.** $5$ &emsp; **B.** $6$ &emsp; **C.** $7$ &emsp; **D.** $9$.

**Lời giải.** Dựa vào đồ thị của hàm số ta có:

$$f\big(f(x)\big) = 0 \Leftrightarrow \left[\begin{array}{l} f(x) = 0 \\ f(x) = 3 \end{array}\right.$$

Dựa vào đồ thị ta có: phương trình $f(x) = 0$ có $2$ nghiệm phân biệt ($1$ nghiệm đơn, $1$ nghiệm kép). Phương trình $f(x) = 3$ có ba nghiệm phân biệt. Vậy phương trình $f\big(f(x)\big) = 0$ có $5$ nghiệm phân biệt. **Chọn A.**

### Câu 5

Cho hàm số $y = f(x)$ liên tục trên $\mathbb{R}$ và có đồ thị như hình vẽ. Số nghiệm thực phân biệt của phương trình $f\big(2 + f(e^x)\big) = 1$ là

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/534/figures/fig-04-5.svg' | relative_url }}" alt="Đồ thị hàm số Câu 5">
</figure>

**A.** $1$ &emsp; **B.** $2$ &emsp; **C.** $3$ &emsp; **D.** $4$.

**Lời giải.** Ta có:

$$f\big(2 + f(e^x)\big) = 1 \Leftrightarrow \left[\begin{array}{l} 2 + f(e^x) = -1 \\ 2 + f(e^x) = a, \quad (a > 2) \end{array}\right. \Leftrightarrow \left[\begin{array}{l} f(e^x) = -3 \\ f(e^x) = a - 2, \quad (a - 2 > 0) \end{array}\right.$$

- Xét phương trình $f(e^x) = -3$:

$$\Leftrightarrow \left[\begin{array}{l} e^x = 1 \\ e^x = b, \; b < -1 \text{ (vô nghiệm)} \end{array}\right. \Leftrightarrow x = 0.$$

- Xét phương trình $f(e^x) = a - 2 > 0$:
  - **TH1:** $0 < a - 2 < 1 \Leftrightarrow 2 < a < 3$. Khi đó:
    $$f(e^x) = a - 2 \Leftrightarrow \left[\begin{array}{l} e^x = b_1, \; b_1 < -1 \text{ (vô nghiệm)} \\ e^x = b_2, \; -1 < b_2 < 0 \text{ (vô nghiệm)} \\ e^x = b_3, \; b_3 > 2 \end{array}\right. \Leftrightarrow x = \ln b_3.$$
    Vậy phương trình chỉ có $2$ nghiệm là $x = 0$ và $x = \ln b_3$.
  - **TH2:** $a - 2 = 1 \Leftrightarrow a = 3$. Khi đó:
    $$f(e^x) = 1 \Leftrightarrow \left[\begin{array}{l} e^x = -1 \text{ (VN)} \\ e^x = b_4, \; b_4 > 2 \end{array}\right. \Leftrightarrow x = \ln b_4.$$
    Vậy phương trình chỉ có $2$ nghiệm là $x = 0$ và $x = \ln b_4$.
  - **TH3:** $a - 2 > 1 \Leftrightarrow a > 3$. Khi đó:
    $$f(e^x) = a - 2 \Leftrightarrow e^x = b_5 \Leftrightarrow x = \ln b_5 \text{ với } b_5 > 2.$$
    Vậy phương trình chỉ có $2$ nghiệm là $x = 0$ và $x = \ln b_5$.

**Kết luận:** Với các trường hợp thì phương trình chỉ có thể có $2$ nghiệm thực phân biệt. **Chọn B.**

### Câu 6

Cho hàm số bậc ba $y = ax^3 + bx^2 + cx + d$ ($a, b, c, d \in \mathbb{R}; \; a \neq 0$) có đồ thị như hình vẽ.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/534/figures/fig-04-6.svg' | relative_url }}" alt="Đồ thị hàm số Câu 6">
</figure>

Phương trình $\big[f(x^2 + 1)\big]^2 - f(x^2 + 1) - 2 = 0$ có bao nhiêu nghiệm?

**A.** $1$ &emsp; **B.** $3$ &emsp; **C.** $4$ &emsp; **D.** $5$.

**Lời giải.** Ta có:

$$\big[f(x^2 + 1)\big]^2 - f(x^2 + 1) - 2 = 0 \Leftrightarrow \left[\begin{array}{l} f(x^2 + 1) = -1 \\ f(x^2 + 1) = 2 \end{array}\right.$$

- $f(x^2 + 1) = -1 \Leftrightarrow \left[\begin{array}{l} x^2 + 1 = -1 \text{ (vô nghiệm)} \\ x^2 + 1 = 2 \end{array}\right. \Leftrightarrow x = \pm 1.$
- $f(x^2 + 1) = 2 \Leftrightarrow \left[\begin{array}{l} x^2 + 1 = a \in (-1; 0) \text{ (vô nghiệm)} \\ x^2 + 1 = b \in (0; 1) \text{ (vô nghiệm)} \\ x^2 + 1 = c \in (2; +\infty) \end{array}\right. \Leftrightarrow x^2 = c - 1 \in (1; +\infty) \Leftrightarrow x = \pm\sqrt{c - 1}.$

Vậy phương trình đã cho có $4$ nghiệm. **Chọn C.**

## Bài tập tương tự

**Câu 1.** Cho hàm số bậc bốn $y = f(x)$ có đồ thị là đường cong trong hình dưới.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/534/figures/fig-04-bt1.svg' | relative_url }}" alt="Đồ thị Bài tập tương tự Câu 1">
</figure>

Số nghiệm thực phân biệt của phương trình $f\big(f(x)\big) = 0$ là

**A.** $9$ &emsp; **B.** $12$ &emsp; **C.** $6$ &emsp; **D.** $7$.

**Câu 2.** Cho hàm số bậc bốn $y = f(x)$ có đồ thị là đường cong trong hình vẽ.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/534/figures/fig-04-bt2.svg' | relative_url }}" alt="Đồ thị Bài tập tương tự Câu 2">
</figure>

Gọi $S$ là tập hợp các nghiệm thực của phương trình $f\big(\log_2 f(x)\big) = 3$. Số phần tử của tập $S$ là

**A.** $4$ &emsp; **<u>B.</u>** $6$ &emsp; **C.** $8$ &emsp; **D.** $10$.

**Câu 3.** Cho hàm số $y = f(x)$ liên tục trên $\mathbb{R}$ và có đồ thị như hình vẽ.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/534/figures/fig-04-bt3.svg' | relative_url }}" alt="Đồ thị Bài tập tương tự Câu 3">
</figure>

Số nghiệm thực phân biệt của phương trình $f\big(f(x)\big) = f(x)$ bằng

**<u>A.</u>** $7$ &emsp; **B.** $3$ &emsp; **C.** $6$ &emsp; **D.** $9$.

**Câu 4.** Cho hàm số $f(x)$ liên tục trên $\mathbb{R}$ có đồ thị $y = f(x)$ như hình vẽ.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/534/figures/fig-04-bt4.svg' | relative_url }}" alt="Đồ thị Bài tập tương tự Câu 4">
</figure>

Phương trình $f\big(2 - f(x)\big) = 0$ có tất cả bao nhiêu nghiệm thực phân biệt?

**A.** $4$ &emsp; **<u>B.</u>** $5$ &emsp; **C.** $6$ &emsp; **D.** $7$.

**Câu 5.** Cho hàm số $y = f(x)$ liên tục trên $\mathbb{R}$ và có đồ thị như hình vẽ, có bao nhiêu giá trị nguyên của tham số $m$ để phương trình $f\big(f(x) + 2\big) = m$ có nghiệm $x \in (0; 1)$?

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/534/figures/fig-04-bt5.svg' | relative_url }}" alt="Đồ thị Bài tập tương tự Câu 5">
</figure>

**A.** $2$ &emsp; **<u>B.</u>** $4$ &emsp; **C.** $3$ &emsp; **D.** $5$.

**Câu 6.** Cho hàm số $y = f(x)$ có đồ thị như hình vẽ bên. Số nghiệm thực phân biệt của phương trình $f\big[f(x^2 + 2x)\big] = 3$ là

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/534/figures/fig-04-bt6.svg' | relative_url }}" alt="Đồ thị Bài tập tương tự Câu 6">
</figure>

**A.** $0$ &emsp; **B.** $1$ &emsp; **C.** $3$ &emsp; **<u>D.</u>** $2$.

**Câu 7.** Cho hàm số $y = f(x)$ liên tục trên $\mathbb{R}$ có đồ thị như hình vẽ dưới đây.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/534/figures/fig-04-bt7.svg' | relative_url }}" alt="Đồ thị Bài tập tương tự Câu 7">
</figure>

Số nghiệm thực phân biệt của phương trình $f\big(2 - f(x)\big) = 1$ là

**A.** $5$ &emsp; **B.** $6$ &emsp; **<u>C.</u>** $3$ &emsp; **D.** $4$.

**Câu 8.** Cho hàm số $f(x)$ liên tục trên $\mathbb{R}$ có đồ thị như hình vẽ.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/534/figures/fig-04-bt8.svg' | relative_url }}" alt="Đồ thị Bài tập tương tự Câu 8">
</figure>

Có bao nhiêu giá trị nguyên dương của tham số $m$ nhỏ hơn $10$ để phương trình $m^2 \cdot f^2(x) - (m^2 - 2) \cdot f(x) - 2 = 0$ có $6$ nghiệm phân biệt?

**A.** $10$ &emsp; **B.** $9$ &emsp; **C.** $7$ &emsp; **<u>D.</u>** $8$.
