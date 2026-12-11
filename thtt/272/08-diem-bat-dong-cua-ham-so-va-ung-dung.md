---
layout: thtt_article
title: "Điểm bất động của hàm số và ứng dụng"
slug: "08-diem-bat-dong-cua-ham-so-va-ung-dung"
section: "Tìm hiểu sâu thêm toán học sơ cấp"
author: "Quách Giang (GV Trường PTTH Lương Văn Tụy, Ninh Bình)"
issue: 272
month: "02"
year: 2000
magazine_pages: "9, 13"
pages: "9, 13"
lang: vi
permalink: /thtt/272/08-diem-bat-dong-cua-ham-so-va-ung-dung/
---

Ta đã biết rằng: $x = x_0$ được gọi là điểm bất động của hàm số $y = f(x)$ nếu $f(x_0) = x_0$. Như vậy việc tìm điểm bất động của hàm số $f(x)$ thực chất là việc giải phương trình $f(x) = x$ $(*)$.

Trong trường hợp $(*)$ có nghiệm duy nhất $x = x_0$ và nghiệm $x = x_0$ của $(*)$ tìm được chính xác từ biểu thức của hàm số hoặc từ tính chất của hàm số thì đôi khi điểm bất động này giúp chúng ta rất nhiều cho việc giải một số bài toán về hàm số.

## Bài toán 1

Cho hàm số $f(x) = x^2 - 5|x| + 9$. Tìm tất cả các tập hữu hạn các số thực $A$ có tính chất sau: nếu $x \in A$ thì $f(x) \in A$.

**Bài giải.** Nhận thấy rằng: $f(x) \ge x$ $\forall x \in \mathbb{R}$ và $f(x) = x \iff x = 3$ $(1.1)$.

Thật vậy:
$$f(x) - x = x^2 - 5|x| + 9 - x \ge x^2 - 6|x| + 9 = (|x| - 3)^2 \ge 0 \quad \forall x.$$
Đẳng thức xảy ra $\iff \begin{cases} |x| = x \\ (|x| - 3)^2 = 0 \end{cases} \iff x = 3$.

Mặt khác $f(x) = \left(|x| - \dfrac{5}{2}\right)^2 + \dfrac{11}{4} \implies f(x) \ge \dfrac{11}{4}$ $\forall x \in \mathbb{R}$ $(1.2)$.

Với mỗi $x \in \mathbb{R}$ và $n \in \mathbb{N}, n \ge 1$, ta đặt: $f_0(x) = f(x)$, $f_n(x) = f(f_{n-1}(x))$.

Từ $(1.1)$ ta có:
$$f_n(x) \ge f_{n-1}(x) \quad \forall x \in \mathbb{R}, n \ge 1. \tag{1.3}$$

Xét $x_0 \in \mathbb{R}$:
$$f_n(x_0) = f_{n-1}(x_0) \iff f(f_{n-1}(x_0)) = f_{n-1}(x_0). \tag{1.4}$$

Từ $(1.1)$ và $(1.4)$ ta có: $f_{n-1}(x_0) = 3$ $(1.5)$.

- Nếu $n - 1 = 0 \implies f_0(x_0) = 3$.
- Nếu $n \ge 1$ *(tức $n - 1 \ge 1$)* đặt $t = f_{n-2}(x_0) \implies$ từ $(1.5)$ ta có:
$$t^2 - 5|t| + 9 = 3 \iff \left[\begin{array}{l} t = \pm 2 \\ t = \pm 3. \end{array}\right.$$

Từ $(1.2)$ và $(1.3)$ ta có: $t = f_{n-2}(x_0) \ge f_0(x_0) = f(x_0) \ge \dfrac{11}{4}$, do đó $t = 3$ hay $f_{n-2}(x_0) = 3$.

Bằng cách lùi dần cuối cùng ta có $f_0(x_0) = 3 \iff \left[\begin{array}{l} x_0 = \pm 2 \\ x_0 = \pm 3. \end{array}\right.$

Vậy ta có:
$$f_n(x_0) = f_{n-1}(x_0) \iff x_0 \in \{-3, -2, 2, 3\} = B. \tag{1.6}$$

Giả sử $A$ là tập hợp hữu hạn các số thực có tính chất: Nếu $x \in A$ thì $f(x) \in A$. Ta chứng minh $A \subseteq B$.

Thật vậy: Nếu $\exists x \in A$ và $x \notin B$ thì do $(1.6)$ ta có:
$$f_n(x) > f_{n-1}(x) \quad \forall n \ge 1. \tag{1.7}$$
Vì $x \in A \implies f_0(x) = f(x) \in A \implies f_n(x) \in A$ $\forall n \ge 1$ $(1.8)$.

Từ $(1.7)$ và $(1.8) \implies A$ là tập vô hạn, điều này vô lí.

Mà ta lại có $f(\pm 2) = f(\pm 3) = 3 \implies 3 \in A$. Do đó tất cả các tập $A$ cần tìm là $8$ tập sau:
$$A_1 = \{3\},\; A_2 = \{-3, 3\},\; A_3 = \{-2, 3\},\; A_4 = \{2, 3\},$$
$$A_5 = \{-3, -2, 3\},\; A_6 = \{-3, 2, 3\},\; A_7 = \{-2, 2, 3\},\; A_8 = B.$$

**Nhận xét:** Bài toán 1 có thể mở rộng cho lớp hàm $f(x)$ có tính chất:

i) $f(x) \ge x$ $\forall x$ và $f(x) = x \iff x = x_0$.

ii) $\{y \in \mathbb{R} : x_0 = f(y)\} = \{y_1, y_2, \dots, y_k\} = B$.

iii) $f_n(y) = f_{n-1}(y) \iff y \in B$.

Với $f_n(x)$ được xác định như ở lời giải trên.

Vấn đề đặt ra là các bạn hãy xây dựng lớp các hàm $f(x)$ thỏa mãn i, ii, và iii, thì ta sẽ xây dựng được lớp các đề toán mới về hàm số.

## Bài toán 2

Tìm hàm $f : \mathbb{R}^+ \to \mathbb{R}^+$ thỏa mãn đồng thời $2$ điều kiện sau:

i) $f(x \cdot f(y)) = y \cdot f(x)$ $\forall x, y \in \mathbb{R}^+$.

ii) $\displaystyle\lim_{x \to +\infty} f(x) = 0$.

**Bài giải.** Từ i), cho $x = y$ ta có $f(x \cdot f(x)) = x \cdot f(x)$ $(1.1)$.

Giả sử $a \in \mathbb{R}^+$ mà $f(a) = a$, ta chứng minh:
$$f(a^n) = a^n \quad \forall n \ge 1, n \in \mathbb{N}. \tag{1.2}$$

- $n = 2 \implies f(a^2) = f(a \cdot f(a)) = a \cdot f(a) = a^2 \implies (1.2)$ đúng với $n = 2$.
- Giả sử $(1.2)$ đúng với $n$, ta có:
$$f(a^{n+1}) = f(a \cdot a^n) = f(a \cdot f(a^n)) = a^n \cdot f(a) = a^{n+1}.$$

Nếu $a > 1$ ta có $a^n \to +\infty$ khi $n \to +\infty$. Do vậy $f(a^n) \to +\infty$ khi $n \to +\infty$, điều này vô lí do ii), vậy:
$$0 < a \le 1. \tag{1.3}$$

Mặt khác từ $a = f(a) = f(1 \cdot f(a)) = a \cdot f(1) \implies f(1) = 1$. Vậy ta có
$$1 = f(1) = f(a \cdot a^{-1}) = f(a^{-1} \cdot f(a)) = a \cdot f(a^{-1}) \implies f(a^{-1}) = a^{-1}. \tag{1.4}$$

Từ $(1.4)$ bằng quy nạp dễ dàng suy ra:
$$f(a^{-n}) = a^{-n} \quad \forall n \ge 1, n \in \mathbb{N}. \tag{1.5}$$

Do ii), nên từ $(1.5)$ ta lại có $a \ge 1$ $(1.6)$. Từ $(1.3)$ và $(1.6)$ ta nhận được $a = 1$.

Vậy:
$$f(a) = a \iff a = 1. \tag{1.7}$$

Từ $(1.1)$ và $(1.7)$ ta có $x \cdot f(x) = 1 \implies f(x) = \dfrac{1}{x}$. Thử lại: Dễ thấy $f(x) = \dfrac{1}{x}$ thỏa mãn i), ii).

**Kết luận:** Hàm số cần tìm là $f(x) = \dfrac{1}{x}$.

**Nhận xét.** Từ bài toán 2 ta có thể xây dựng được lớp các phương trình hàm với cặp biến tự do. Lớp phương trình này có đặc điểm từ phương trình hàm và điều kiện của biến cho phép ta tìm được điểm bất động $x = a$ của hàm số. Vấn đề còn lại là chọn các giá trị đặc biệt của cặp biến tự do để từ phương trình hàm đã cho ta có $p(f(x))$ là bất biến qua hàm $f(x)$. Cuối cùng là giải phương trình $p(f(x)) = a$ để xác định biểu thức hàm $f(x)$.

Bằng cách tương tự, có thể xây dựng khái niệm điểm bất động của các phép biến đổi hình học và ứng dụng để giải các bài toán hình học, dưới đây là một trong các bài toán đó (bạn đọc tự giải):

## Bài toán 3

Giả sử $l_1, l_2, \dots, l_n$ là các đường thẳng nằm trên một mặt phẳng trong đó có ít nhất hai đường thẳng cắt nhau. Chứng minh rằng tồn tại duy nhất một bộ các điểm $x_1, x_2, \dots, x_n$ nằm tương ứng trên các đường thẳng $l_1, l_2, \dots, l_n$ có tính chất đường vuông góc dựng tại $x_i$ với đường thẳng $l_i$ đi qua điểm $x_{i+1}$ (trong đó $x_{n+1} = x_1$).
