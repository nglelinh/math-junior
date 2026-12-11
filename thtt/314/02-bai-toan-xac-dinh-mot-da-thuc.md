---
layout: thtt_article
title: "Bài toán xác định một đa thức"
slug: "02-bai-toan-xac-dinh-mot-da-thuc"
section: "Dành cho Trung học cơ sở"
author: "Ngô Đức Minh (GV THCS Ngô Gia Tự – Hải Phòng)"
issue: 314
month: "08"
year: 2003
magazine_pages: "1–2, tiếp tr. 20"
pages: "1–2, tiếp tr. 20"
lang: vi
permalink: /thtt/314/02-bai-toan-xac-dinh-mot-da-thuc/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/314/photos/banner-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho các bạn Trung học cơ sở">
</figure>

Việc tìm tòi lời giải bài toán xác định một đa thức thường gây lúng túng cho học sinh. Nguyên nhân chính là học sinh được trang bị đầy đủ các kiến thức cần thiết nhưng rời rạc ở các khối lớp và thường thiếu bài tập áp dụng. Bài viết này nhằm củng cố kiến thức về đa thức trong chương trình toán từ lớp 7 đến lớp 9 và rèn luyện kĩ năng giải một số dạng toán trên từ đơn giản đến phức tạp mà kiến thức của nó không vượt quá trình độ THCS.

### 1. Một vài kiến thức cơ bản để giải loại toán này

**Định lí Bơ-du:** Phần dư của phép chia đa thức $f(x)$ cho nhị thức $x - a$ bằng giá trị của đa thức tại $x = a$, tức là $f(x) = (x - a)g(x) + f(a)$.
*Thực vậy*, giả sử $f(x) = (x - a)g(x) + r$ thì $f(a) = r$.

**Phương pháp hệ số bất định:**
Giả sử
$$f(x) = a_3 x^3 + a_2 x^2 + a_1 x + a_0$$
$$g(x) = b_3 x^3 + b_2 x^2 + b_1 x + b_0$$
Nếu $f(x) = g(x)$ với ít nhất $4$ giá trị phân biệt của $x$ thì $a_3 = b_3$, $a_2 = b_2$, $a_1 = b_1$, $a_0 = b_0$.

*Chứng minh:* Giả sử với $4$ giá trị phân biệt $x_1, x_2, x_3, x_4$ có:
$$f(x_1) = g(x_1) \ (1), \quad f(x_2) = g(x_2) \ (2), \quad f(x_3) = g(x_3) \ (3), \quad f(x_4) = g(x_4) \ (4).$$
Đặt $c_3 = a_3 - b_3$, $c_2 = a_2 - b_2$, $c_1 = a_1 - b_1$, $c_0 = a_0 - b_0$.
Trừ theo từng vế của $(1)$ và $(2)$ được $c_3(x_1^3 - x_2^3) + c_2(x_1^2 - x_2^2) + c_1(x_1 - x_2) = 0$.
Vì $x_1 - x_2 \ne 0$ nên:
$$c_3(x_1^2 + x_1 x_2 + x_2^2) + c_2(x_1 + x_2) + c_1 = 0 \qquad (5)$$
Tương tự từ $(1)$ và $(3)$ có:
$$c_3(x_1^2 + x_1 x_3 + x_3^2) + c_2(x_1 + x_3) + c_1 = 0 \qquad (6)$$
Trừ theo từng vế của $(5)$ và $(6)$ rồi chia cho $x_2 - x_3 \ne 0$ được:
$$c_2 + c_3(x_1 + x_2 + x_3) = 0 \qquad (7)$$
Tương tự từ $(1), (2), (4)$ có:
$$c_2 + c_3(x_1 + x_2 + x_4) = 0 \qquad (8)$$
Trừ theo từng vế của $(7)$ và $(8)$ được $c_3(x_3 - x_4) = 0 \Rightarrow c_3 = 0$ vì $x_3 - x_4 \ne 0$. Thay $c_3 = 0$ vào $(8)$ được $c_2 = 0$. Từ đó và $(6)$ được $c_1 = 0$. Thay vào $(1)$ được $a_0 = b_0$, suy ra đpcm.

### 2. Một số dạng toán thường gặp

**Dạng 1: Xác định đa thức bậc $n$ ($n = 2, 3$) khi biết $(n + 1)$ giá trị của đa thức**

**Bài toán 1.** *Xác định đa thức bậc ba biết: $f(0) = 1$; $f(1) = 0$; $f(2) = 5$; $f(3) = 22$.*

*Lời giải.* Gọi đa thức cần tìm là $f(x) = ax^3 + bx^2 + cx + d$. Theo bài ra ta có: $f(0) = 1 \Rightarrow d = 1$;
$$\begin{cases} f(1) = 0 \Rightarrow a + b + c = -1 & (1) \\ f(2) = 5 \Rightarrow 4a + 2b + c = 2 & (2) \\ f(3) = 22 \Rightarrow 9a + 3b + c = 7 & (3) \end{cases}$$
Giải hệ phương trình $(1), (2), (3)$ được $a = 1, b = 0, c = -2$. Vậy $f(x) = x^3 - 2x + 1$.

Chú ý rằng để xác định đa thức bậc $n$ thì cần biết $n + 1$ giá trị đa thức, còn nếu chỉ biết $n$ giá trị thì đa thức tìm được có hệ số phụ thuộc một tham số. Chẳng hạn ở bài toán 1 nếu bỏ đi điều kiện $f(3) = 22$ thì khi giải hệ phương trình $(1), (2)$ và $d = 1$ ta được $f(x) = ax^3 + (3 - 3a)x^2 + (2a - 4)x + 1$ với $a$ là tham số.

**Dạng 2: Xác định đa thức dư khi biết một số phép chia khác**

**Bài toán 2.** *Đa thức $f(x)$ khi chia cho $x + 1$ dư $4$, khi chia cho $x^2 + 1$ dư $2x + 3$. Tìm đa thức dư khi chia $f(x)$ cho $(x + 1)(x^2 + 1)$.*

*Lời giải.* Theo định lí Bơ-du ta có $f(-1) = 4 \ (4)$. Do bậc của đa thức chia $(x + 1)(x^2 + 1)$ là $3$ nên đa thức dư có dạng bậc hai $ax^2 + bx + c$. Giả sử:
$$f(x) = (x + 1)(x^2 + 1)\cdot q(x) + ax^2 + bx + c = [(x + 1)\cdot q(x) + a](x^2 + 1) + bx + c - a \qquad (5)$$
Mà $f(x)$ chia cho $x^2 + 1$ dư $2x + 3 \ (6)$. Từ $(4), (5), (6)$ có $b = 2 \ (7)$, $c - a = 3 \ (8)$, $a - b + c = 4 \ (9)$. Giải hệ phương trình $(7), (8), (9)$ suy ra đa thức dư cần tìm là $\dfrac{3}{2}x^2 + 2x + \dfrac{9}{2}$. Chú ý rằng để tìm đa thức dư khi chia $f(x)$ cho $g(x)$ ở điều kiện đề bài ta biết phép chia $f(x)$ cho các đa thức thừa số của $g(x)$.

**Dạng 3: Xác định đa thức khi biết điều kiện của các hệ số**

**Bài toán 3.** *Tìm các đa thức $f(x)$ có tất cả các hệ số đều là số nguyên không âm nhỏ hơn $8$ và thỏa mãn: $f(8) = 2003$.*

*Lời giải.* Xét đa thức $f(x) = a_n x^n + a_{n-1} x^{n-1} + \dots + a_1 x + a_0$ với $a_0, a_1, \dots, a_{n-1}, a_n$ đều là các số nguyên không âm và nhỏ hơn $8$. Do $f(8) = 2003$ nên $a_n 8^n + a_{n-1} 8^{n-1} + \dots + a_1 8 + a_0 = 2003$. Ở đây $a_0, a_1, \dots, a_{n-1}, a_n$ là các chữ số của $2003$ được viết trong hệ ghi số cơ số $8$. Thực hiện việc chia $2003$ cho $8$ được dư $a_0 = 3$, lại lấy thương chia cho $8$, liên tiếp như thế, ta được đa thức cần tìm là:
$$f(x) = 3x^3 + 7x^2 + 2x + 3.$$
*Bài toán tổng quát là:* Tìm các đa thức $f(x)$ sao cho tất cả các hệ số đều là số nguyên không âm nhỏ hơn $a$ và biết $f(a) = b$, trong đó $a, b$ là các số đã cho.

**Dạng 4: Xác định đa thức $f(x)$ thỏa mãn một hệ thức đối với $f(x)$**

**Bài toán 4.** *Tìm các đa thức $f(x)$ bậc nhỏ hơn $4$ và thỏa mãn hệ thức sau với ít nhất $4$ giá trị phân biệt của $x$:*
$$3f(x) - f(1 - x) = x^2 + 1 \qquad (10)$$

*Lời giải.* Giả sử $f(x) = a_3 x^3 + a_2 x^2 + a_1 x + a_0$. Sử dụng phương pháp hệ số bất định ta có:
$4a_3 x^3 = 0 \Rightarrow a_3 = 0$, suy ra $2a_2 x^2 = x^2 \Rightarrow a_2 = \dfrac{1}{2}$, từ đó có $(4a_1 + 1)x = 0 \Rightarrow a_1 = -\dfrac{1}{4}$ và $2a_0 - \dfrac{1}{4} = 1 \Rightarrow a_0 = \dfrac{5}{8}$.
Vậy $f(x) = \dfrac{1}{2}x^2 - \dfrac{1}{4}x + \dfrac{5}{8}$.

Các bạn hãy chứng minh phương pháp hệ số bất định đối với hai đa thức có bậc $4$, bậc $5$ và tìm thêm các dạng khác của bài toán xác định đa thức. Các bạn có thể tham khảo thêm bài viết *Phương pháp nội suy và các bài toán về xác định đa thức* của tác giả Nguyễn Văn Vĩnh trên THTT số 229 (7/1996).

### BÀI TẬP

1. Xác định đa thức $f(x)$ có các hệ số nguyên không âm và nhỏ hơn $9$. Biết rằng $f(9) = 613756$.
2. Đa thức $f(x)$ có bậc $3$, khi chia cho $x - 1$ có dư là $2001$ và khi chia cho $x - 2$ dư là $2002$. Tìm đa thức dư khi chia $f(x)$ cho $(x - 1)(x - 2)$.
3. Tìm tất cả các đa thức $P(x)$ bậc nhỏ hơn $4$ và thỏa mãn hệ thức sau với ít nhất $4$ giá trị phân biệt của $x$: $xP(x - 1) = (x - 2)P(x)$.
