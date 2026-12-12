---
layout: thtt_article
title: "Cách giải một dạng phương trình hàm đặc biệt"
slug: "07-cach-giai-mot-dang-phuong-trinh-ham-dac-biet"
section: "Phương pháp giải toán"
author: "Kiều Đình Minh (GV THPT chuyên Hùng Vương, Phú Thọ)"
issue: 430
month: "04"
year: 2013
magazine_pages: "11–14"
pages: "11–14"
lang: vi
permalink: /thtt/430/07-cach-giai-mot-dang-phuong-trinh-ham-dac-biet/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/430/photos/header-phuong-phap-giai-toan.webp' | relative_url }}" alt="Phương pháp giải toán">
</figure>

Phương trình hàm (PT hàm) là một loại toán hay và khó. Chính vì lẽ đó mà bài toán PT hàm thường xuất hiện trong các cuộc thi Olympic toán. Trong quá trình giảng dạy tác giả bắt gặp một dạng PT hàm khá đẹp và đặc biệt xin giới thiệu cùng bạn đọc:

*Tìm tất cả các hàm số $f: \mathbb{R} \to \mathbb{R}$ thỏa mãn*

$$f(x^m \pm y^n) = x^k f(x^{m-k}) \pm y^l f(y^{n-l}), \quad \forall x, y \in \mathbb{R}; \quad m, n \in \mathbb{N}^*,\ k, l \in \mathbb{N},\ m > k,\ n > l.$$

Để tiến hành giải bài toán trên ta làm như sau:

- Chứng minh tính chất $f(x + y) = f(x) + f(y)$ cho hàm đã cho.
- Dựa vào đẳng thức $f(x^m) = x^k f(x^{m-k})$ ta tính một trong những biểu thức sau theo hai cách khác nhau: $f((x+1)^m)$; $f((x+1)^m + (x-1)^m)$; $f((x-y)^m)$; $f((x+1)^m - x^m)$, ... Từ đó lập PT rồi suy ra hàm $f(x)$.

Sau đây là một số thí dụ minh họa cho PT hàm đã nói trên.

**Thí dụ 1.** *Tìm tất cả các hàm số $f: \mathbb{R} \to \mathbb{R}$ thỏa mãn*

$$f(x^2 - y) = xf(x) - f(y), \quad \forall x, y \in \mathbb{R}. \tag{1}$$

**Lời giải.** Cho $x = y = 0$, từ (1) suy ra $f(0) = 0$. Cho $y = 0$, từ (1) suy ra $f(x^2) = xf(x)$, $\forall x \in \mathbb{R}$. Cho $x = 0$, từ (1) suy ra $f(-y) = -f(y)$, $\forall y \in \mathbb{R}$, chứng tỏ $f$ là hàm lẻ. PT hàm đã cho trở thành

$$f(x^2 - y) = f(x^2) + f(-y), \quad \forall x, y \in \mathbb{R} \Rightarrow f(x + y) = f(x) + f(y), \quad \forall x \ge 0, \forall y \in \mathbb{R}.$$

Lại có $f(-x^2 + y) = f(-(x^2 - y)) = -f(x^2 - y) = -(f(x^2) - f(y)) = f(-x^2) + f(y)$, $\forall x, y \in \mathbb{R}$, suy ra $f(x + y) = f(x) + f(y)$, $\forall x \le 0, \forall y \in \mathbb{R}$. Tóm lại $f(x + y) = f(x) + f(y)$, $\forall x, y \in \mathbb{R}$.

Tính $f((x + 1)^2)$ theo hai cách. Ta có

$$f((x + 1)^2) = f(x^2 + 2x + 1) = f(x^2) + f(2x) + f(1) = xf(x) + 2f(x) + f(1), \tag{1.1}$$

$$f((x + 1)^2) = (x + 1)f(x + 1) = (x + 1)(f(x) + f(1)) = xf(x) + f(x) + xf(1) + f(1). \tag{1.2}$$

Từ (1.1) và (1.2) suy ra $f(x) = xf(1)$ hay $f(x) = ax$, $\forall x \in \mathbb{R}$, $a$ là hằng số. Thử lại ta thấy hàm $f(x) = ax$ thỏa mãn PT hàm đã cho. Vậy $f(x) = ax$, $\forall x \in \mathbb{R}$. $\blacksquare$

**Thí dụ 2.** *Tìm tất cả các hàm số $f: \mathbb{R} \to \mathbb{R}$ thỏa mãn*

$$f(x^2 + y^2) = xf(x) + yf(y), \quad \forall x, y \in \mathbb{R}. \tag{2}$$

**Lời giải.** Cho $x = 0$, từ (2) suy ra $f(y^2) = yf(y)$, $\forall y \in \mathbb{R}$. Cho $y = 0$, từ (2) suy ra $f(x^2) = xf(x)$, $\forall x \in \mathbb{R}$. Do đó PT hàm đã cho trở thành

$$f(x^2 + y^2) = f(x^2) + f(y^2), \quad \forall x, y \in \mathbb{R} \Rightarrow f(x + y) = f(x) + f(y), \quad \forall x, y \ge 0. \tag{2.1}$$

Thay $y$ bởi $-y$ vào (2) ta được $f(x^2 + y^2) = xf(x) - yf(-y)$. Từ đó suy ra $-yf(-y) = yf(y)$, $\forall y \in \mathbb{R} \Rightarrow f(-x) = -f(x)$, $\forall x \in \mathbb{R}$, chứng tỏ $f$ là hàm số lẻ. Do đó với mọi $x \ge 0, y \le 0$ ta có

$$f(x - y) = f(x + (-y)) = f(x) + f(-y) = f(x) - f(y) \Rightarrow f(x) = f(x - y) + f(y) \Rightarrow f((x - y) + y) = f(x - y) + f(y),$$

suy ra $f(x + y) = f(x) + f(y)$, $\forall x \ge 0, \forall y \le 0$ (2.2).

Với mọi $x \le 0, y \le 0$ ta có $f(x + y) = -f(-x - y) = -(f(-x) + f(-y)) = -(-f(x) - f(y)) = f(x) + f(y)$ (2.3).

Kết hợp (2.1), (2.2) và (2.3) ta được $f(x + y) = f(x) + f(y)$, $\forall x, y \in \mathbb{R}$. Tương tự thí dụ 1, tính $f((x + 1)^2)$ theo hai cách suy ra nghiệm $f(x) = ax$, $\forall x \in \mathbb{R}$. $\blacksquare$

**Thí dụ 3. (USAMO 2000).** *Tìm tất cả các hàm số $f: \mathbb{R} \to \mathbb{R}$ thỏa mãn*

$$f(x^2 - y^2) = xf(x) - yf(y), \quad \forall x, y \in \mathbb{R}. \tag{3}$$

**Lời giải.** Cho $x = y$, từ (3) suy ra $f(0) = 0$. Cho $x = 0$, từ (3) suy ra $f(-y^2) = -yf(y)$, $\forall y \in \mathbb{R}$. Cho $y = 0$, từ (3) suy ra $f(x^2) = xf(x)$, $\forall x \in \mathbb{R}$. Do đó PT đã cho trở thành

$$f(x^2 - y^2) = f(x^2) + f(-y^2), \quad \forall x, y \in \mathbb{R} \Rightarrow f(x + y) = f(x) + f(y), \quad \forall x \ge 0, \forall y \le 0. \tag{3.1}$$

Lại thay $x$ bởi $-y$ vào (3.1) ta được $0 = f(0) = f(-y) + f(y)$, $\forall y \le 0$, suy ra $f(-y) = -f(y)$, $\forall y \le 0$. Vậy $f(-y) = -f(y)$, $\forall y \in \mathbb{R}$, chứng tỏ hàm $f$ lẻ. Lại có

$$f(x - y) = f(x + (-y)) = f(x) + f(-y) = f(x) - f(y), \quad \forall x \ge 0, \forall y \ge 0$$

$$\Rightarrow f((x - y) + y) = f(x - y) + f(y), \quad \forall x \ge 0, y \ge 0 \Rightarrow f(x + y) = f(x) + f(y), \quad \forall x \in \mathbb{R}, \forall y \ge 0. \tag{3.2}$$

Kết hợp (3.1), (3.2) và hàm $f$ lẻ suy ra $f(x + y) = f(x) + f(y)$, $\forall x, y \in \mathbb{R}$. Tương tự hai thí dụ trên ta được $f(x) = ax$, $\forall x \in \mathbb{R}$. $\blacksquare$

*Nhận xét.* Từ ba thí dụ trên ta thấy việc chỉ ra tính chất cộng tính của hàm đã cho là khó khăn hơn việc lập PT tìm hàm. Điều đó càng khó khăn hơn khi $m, n$ là các số chẵn.

**Thí dụ 4. (T12/412. TH&amp;TT).** *Tìm tất cả các hàm số $f: \mathbb{R} \to \mathbb{R}$ thỏa mãn*

$$f(x^3 + y^3) = x^2 f(x) + y^2 f(y), \quad \forall x, y \in \mathbb{R}. \tag{4}$$

**Lời giải.** Lần lượt cho $x = 0, y = 0$ ta được $f(y^3) = y^2 f(y)$ và $f(x^3) = x^2 f(x)$. Do đó PT (4) đã cho trở thành

$$f(x^3 + y^3) = f(x^3) + f(y^3), \quad \forall x, y \in \mathbb{R} \Rightarrow f(x + y) = f(x) + f(y), \quad \forall x, y \in \mathbb{R}.$$

Tính $f((x + 1)^3 + (x - 1)^3)$ theo hai cách như sau:

$$f((x + 1)^3 + (x - 1)^3) = f(2x^3 + 6x) = f(2x^3) + f(6x) = 2f(x^3) + 6f(x) = 2x^2 f(x) + 6f(x), \tag{4.1}$$

$$\begin{aligned}
f((x + 1)^3 + (x - 1)^3) &= f((x + 1)^3) + f((x - 1)^3) = (x + 1)^2 f(x + 1) + (x - 1)^2 f(x - 1) \\
&= (x^2 + 2x + 1)(f(x) + f(1)) + (x^2 - 2x + 1)(f(x) - f(1)) \\
&= (2x^2 + 2)f(x) + 4xf(1).
\end{aligned} \tag{4.2}$$

Từ (4.1) và (4.2) ta có $2x^2 f(x) + 6f(x) = (2x^2 + 2)f(x) + 4xf(1) \Rightarrow f(x) = f(1)x = ax$, $a \in \mathbb{R}$. Thử lại ta thấy hàm $f(x) = ax$ thỏa mãn PT hàm đã cho. Kết luận $f(x) = ax$, $\forall x \in \mathbb{R}$. $\blacksquare$

**Thí dụ 5.** *Tìm tất cả các hàm số $f: \mathbb{R} \to \mathbb{R}$ thỏa mãn*

$$f(x + y^4) = f(x) + yf(y^3), \quad \forall x, y \in \mathbb{R}. \tag{5}$$

**Lời giải.** Cho $x = 0, y = 1$, từ (5) suy ra $f(0) = 0$. Cho $x = 0$, từ (5) suy ra $f(y^4) = yf(y^3)$, $\forall y \in \mathbb{R} \Rightarrow -yf((-y)^3) = f((-y)^4) = f(y^4) = yf(y^3)$, $\forall y \in \mathbb{R} \Rightarrow f(-y^3) = -f(y^3)$, $\forall y \ne 0$. Vậy $f$ là hàm lẻ. PT hàm đã cho được viết lại dưới dạng

$$f(x + y^4) = f(x) + f(y^4), \quad \forall x, y \in \mathbb{R} \Rightarrow f(x + y) = f(x) + f(y), \quad \forall x \in \mathbb{R}, \forall y \ge 0. \tag{5.1}$$

Ta có $f(x + y) = f(-(-x - y)) = -f((-x) + (-y)) = -(f(-x) + f(-y)) = -(-f(x) - f(y)) = f(x) + f(y)$, $\forall x \in \mathbb{R}, \forall y \le 0$ (5.2).

Kết hợp (5.1) và (5.2) được $f(x + y) = f(x) + f(y)$, $\forall x, y \in \mathbb{R}$. Tính $f((x + 1)^4 + (x - 1)^4)$ theo hai cách:

$$f((x + 1)^4 + (x - 1)^4) = f(2x^4 + 12x^2 + 2) = 2f(x^4) + 12f(x^2) + 2f(1) = 2xf(x^3) + 12f(x^2) + 2f(1), \tag{5.3}$$

$$\begin{aligned}
f((x + 1)^4 + (x - 1)^4) &= f((x + 1)^4) + f((x - 1)^4) = (x + 1)f((x + 1)^3) + (x - 1)f((x - 1)^3) \\
&= (x + 1)f(x^3 + 3x^2 + 3x + 1) + (x - 1)f(x^3 - 3x^2 + 3x - 1) \\
&= 2xf(x^3) + 6f(x^2) + 6xf(x) + 2f(1).
\end{aligned} \tag{5.4}$$

Từ (5.3) và (5.4) ta có $f(x^2) = xf(x)$, $\forall x \in \mathbb{R}$ (5.5). Tiếp tục thay $x$ bởi $x + 1$ vào (5.5) ta được

$$f(x^2 + 2x + 1) = (x + 1)(f(x) + f(1)) \Rightarrow f(x^2) + 2f(x) + f(1) = (x + 1)f(x) + (x + 1)f(1) \Rightarrow f(x^2) = (x - 1)f(x) + xf(1). \tag{5.6}$$

Từ (5.5), (5.6) suy ra $xf(x) = (x - 1)f(x) + xf(1) \Rightarrow f(x) = xf(1) = ax$, $\forall x \in \mathbb{R}$. Thử lại, ta thấy hàm này thỏa mãn phương trình đã cho. Vậy hàm cần tìm là $f(x) = ax$, $\forall x \in \mathbb{R}$. $\blacksquare$

**Thí dụ 6.** *Tìm tất cả các hàm số $f: \mathbb{R} \to \mathbb{R}$ thỏa mãn*

$$f(x^5 + y^5) = x^2 f(x^3) + y^2 f(y^3), \quad \forall x, y \in \mathbb{R}. \tag{6}$$

**Lời giải.** Dễ chứng minh được $f(x + y) = f(x) + f(y)$, $\forall x, y \in \mathbb{R}$ và $f(x^5) = x^2 f(x^3)$, $\forall x \in \mathbb{R}$. Bây giờ ta tính $f((x + 1)^5 + (x - 1)^5)$ theo hai cách. Đặt $t = (x + 1)^5 + (x - 1)^5 = 2x^5 + 20x^3 + 10x$. Ta có

$$f(t) = 2f(x^5) + 20f(x^3) + 10f(x) = 2x^2 f(x^3) + 20f(x^3) + 10f(x). \tag{6.1}$$

Mặt khác

$$\begin{aligned}
f(t) &= f((x + 1)^5) + f((x - 1)^5) = (x + 1)^2 f((x + 1)^3) + (x - 1)^2 f((x - 1)^3) \\
&= 2x^2 f(x^3) + 6x^2 f(x) + 12xf(x^2) + 4xf(1) + 2f(x^3) + 6f(x).
\end{aligned} \tag{6.2}$$

Từ (6.1), (6.2) suy ra

$$9f(x^3) + 2f(x) = 3x^2 f(x) + 6xf(x^2) + 2xf(1), \quad \forall x \in \mathbb{R}. \tag{6.3}$$

Trong (6.3) thay $x$ bởi $x + 1$ ta được

$$9f((x + 1)^3) + 2f(x + 1) = 3(x + 1)^2 f(x + 1) + 6(x + 1)f((x + 1)^2) + 2(x + 1)f(1)$$

$$\Leftrightarrow 9f(x^3) + 27f(x^2) + 29f(x) + 11f(1) = 9f(x^3) + 17f(x) + 3f(1)x^2 + 18xf(x) + 12f(1)x + 11f(1) + 6f(x^2)$$

$$\Leftrightarrow 4f(x) + 7f(x^2) = f(1)x^2 + 6xf(x) + 4f(1)x. \tag{6.4}$$

Trong (6.4) lại thay $x$ bởi $x + 1$ thì được

$$4f(x + 1) + 7f((x + 1)^2) = f(1)(x + 1)^2 + 6(x + 1)f(x + 1) + 4f(1)(x + 1)$$

$$\Leftrightarrow 7f(x^2) + 12f(x) = f(1)x^2 + 12f(1)x + 6xf(x). \tag{6.5}$$

Từ (6.4) và (6.5) suy ra $f(x) = f(1)x = ax$, $\forall x \in \mathbb{R}$. Thử lại ta thấy hàm số này thỏa mãn PT đã cho. Vậy nghiệm của PT là $f(x) = ax$, $\forall x \in \mathbb{R}$. $\blacksquare$

**Bình luận.** Qua các thí dụ trên chúng ta thấy nghiệm của PT hàm đã nêu có dạng $f(x) = ax$, $\forall x \in \mathbb{R}$. Từ PT tổng quát với việc chọn các giá trị cụ thể của các lũy thừa thì ta được các bài toán tương ứng.

## Bài tập

Tìm tất cả các hàm số $f: \mathbb{R} \to \mathbb{R}$ thỏa mãn một trong các phương trình sau:

1. $f(x - y^2) = f(x) - yf(y)$, $\forall x, y \in \mathbb{R}$.
2. $f(x^3 + y) = xf(x^2) + f(y)$, $\forall x, y \in \mathbb{R}$.
3. $f(x^3 - y^3) = xf(x^2) - yf(y^2)$, $\forall x, y \in \mathbb{R}$.
4. $f(x^3 - y^3) = x^2 f(x) - yf(y^2)$, $\forall x, y \in \mathbb{R}$.
5. $f(x - y^4) = f(x) - yf(y^3)$, $\forall x, y \in \mathbb{R}$.
6. $f(x + y^4) = f(x) + y^3 f(y)$, $\forall x, y \in \mathbb{R}$.
7. $f(x^5 - y^5) = x^2 f(x^3) - y^2 f(y^3)$, $\forall x, y \in \mathbb{R}$.
8. $f(x^6 - y^6) = x^3 f(x^3) - y^3 f(y^3)$, $\forall x, y \in \mathbb{R}$.
9. $f(x^7 + y^7) = x^4 f(x^3) + y^4 f(y^3)$, $\forall x, y \in \mathbb{R}$.
10. $f(x^7 - y^7) = x^5 f(x^2) - y^5 f(y^2)$, $\forall x, y \in \mathbb{R}$.
