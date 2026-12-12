---
layout: thtt_article
title: "Du lịch thế giới qua các bài toán hay — Bài 13 (China MO 1996), Bài 14 (IMO 2012) & Bài 15"
slug: 14-du-lich-the-gioi-qua-cac-bai-toan-hay
section: "Du lịch thế giới qua các bài toán hay"
author: "Vũ Đình Hòa (ĐHSP Hà Nội), Như Hoàng (Hà Nội)"
issue: 487
month: "01"
year: 2018
magazine_pages: "45–46"
pages: [47, 48]
lang: vi
permalink: /thtt/487/14-du-lich-the-gioi-qua-cac-bai-toan-hay/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/487/photos/header-du-lich-the-gioi.webp' | relative_url }}" alt="Chuyên mục Du lịch thế giới qua các bài toán hay">
</figure>

Tạp chí TH&TT số 487, tháng 1/2018 giới thiệu với các bạn hai bài toán nằm trong kì thi China MO, 1996 và IMO, 2012 cùng với các lời giải của chúng.

## Bài 13 (China MO, 1996, bài 2)

*Tìm $k$ nhỏ nhất sao cho trong $k$ số tùy ý của tập hợp $\{1, 2, \dots, 50\}$ luôn tồn tại hai số $a$ và $b$ thỏa mãn điều kiện $ab$ chia hết cho $a + b$.*

**Lời giải.** Đặt $a = d a_1 > b = d b_1$, $(a_1, b_1) = 1$. Khi đó $ab = d^2 a_1 b_1$ là bội của $a + b = d(a_1 + b_1)$ khi và chỉ khi $d a_1 b_1$ chia hết cho $a_1 + b_1$. Do $(a_1, b_1) = 1$ nên $(a_1 + b_1, a_1) = (a_1 + b_1, b_1) = 1$

$$\Rightarrow (a_1 + b_1, a_1 b_1) = 1 \Rightarrow a_1 + b_1 \mid d \Rightarrow d \ge a_1 + b_1$$

$$\Rightarrow 99 \ge a + b = d(a_1 + b_1) \ge (a_1 + b_1)^2$$

$$\Rightarrow a_1 + b_1 \le 9 \text{ và ta có } d a_1 \le 50.$$

Lập bảng, ta có:

| $a_1$ | $2$ | $3$ | $3$ | $4$ | $4$ | $5$ | $5$ | $5$ | $5$ | $6$ |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| $b_1$ | $1$ | $1$ | $2$ | $1$ | $3$ | $1$ | $2$ | $3$ | $4$ | $1$ |

Tương ứng với mỗi cặp $(a_1, b_1)$ này là các $(a, b)$ sau:
- Với $a_1 = 2, b_1 = 1 \Rightarrow 3 \mid d,\; 2d \le 50 \Rightarrow d = 3, 6, 9, 12, 15, 18, 21, 24$, cho ta các cặp: $(6, 3), (12, 6), (18, 9), (24, 12), (30, 15), (36, 18), (42, 21), (48, 24)$.
- Với $a_1 = 3, b_1 = 1 \Rightarrow 4 \mid d,\; 3d \le 50 \Rightarrow d = 4, 8, 12, 16$, cho ta các cặp: $(12, 4), (24, 8), (36, 12), (48, 16)$.
- Với $a_1 = 3, b_1 = 2 \Rightarrow 5 \mid d,\; 3d \le 50 \Rightarrow d = 5, 10, 15$, cho ta các cặp: $(15, 10), (30, 20), (45, 30)$.
- Với $a_1 = 4, b_1 = 1 \Rightarrow 5 \mid d,\; 4d \le 50 \Rightarrow d = 5, 10$, cho ta các cặp: $(20, 5), (40, 10)$.
- Với $a_1 = 4, b_1 = 3 \Rightarrow 7 \mid d,\; 4d \le 50 \Rightarrow d = 7$, cho ta cặp: $(28, 21)$.
- Với $a_1 = 5, b_1 = 1 \Rightarrow 6 \mid d,\; 5d \le 50 \Rightarrow d = 6$, cho ta cặp: $(30, 6)$.
- Với $a_1 = 5, b_1 = 2$ cho $d = 7$ và cặp $(35, 14)$.
- Với $a_1 = 5, b_1 = 3$ cho $d = 8$ và cặp $(40, 24)$.
- Với $a_1 = 5, b_1 = 4$ cho $d = 9$ và cặp $(45, 36)$.
- Với $a_1 = 6, b_1 = 1$ cho $d = 7$ và cặp $(42, 7)$.

Có tất cả gồm $23$ cặp, chứa $24$ số trong $50$ số đã cho thỏa mãn yêu cầu đầu bài. Vì vậy $k > 26$ và $k = 26 + j,\; j \in \mathbb{N}^*,\; j \ge 2$. Bây giờ ta cần tìm giá trị nhỏ nhất có thể của $j$ trong $24$ số nằm trong $23$ cặp ở trên để khi lấy $j$ số luôn có $2$ số $a$ và $b$ thỏa mãn $ab$ chia hết cho $a + b$. Theo nguyên lý Dirichlet, dễ thấy $j = 13$. Vậy ta được giá trị bé nhất của $k$ là $26 + 13 = 39$.

## Bài 14 (IMO 2012, bài 4)

*Tìm tất cả các hàm số $f: \mathbb{Z} \to \mathbb{Z}$ sao cho với tất cả số nguyên $a, b, c$ thỏa mãn $a + b + c = 0$ đẳng thức sau đây đúng:*

$$f^2(a) + f^2(b) + f^2(c) = 2f(a)f(b) + 2f(b)f(c) + 2f(c)f(a) \qquad (*)$$

*ở đây $\mathbb{Z}$ ký hiệu tập hợp các số nguyên.*

**Lời giải.** Thay $a = b = c = 0$ ta có

$$3f^2(0) = 6f^2(0), \quad \text{và do đó } f(0) = 0. \qquad (1)$$

Thay $b = -a$ và $c = 0$ vào $(*)$ ta thu được

$$\big[f(a) - f(-a)\big]^2 = 0.$$

Suy ra $f(a) = f(-a),\; \forall a \in \mathbb{Z}$. $\qquad (2)$

Thay $b = a$ và $c = -2a$ vào $(*)$ ta có

$$\begin{aligned}
2f(a)^2 + f(2a)^2 &= 2f(a)^2 + 4f(a)f(2a) \\
\Leftrightarrow f(2a)\big[f(2a) - 4f(a)\big] &= 0 \\
\Leftrightarrow f(2a) = 0 \quad \text{hoặc} \quad f(2a) &= 4f(a),\; \forall a \in \mathbb{Z}. \qquad (3)
\end{aligned}$$

Nếu $f(r) = 0$ với $r \ge 1$ nào đó. Khi đó thay $b = r$ và $c = -a - r$ vào $(*)$ ta suy ra

$$\big[f(a + r) - f(a)\big]^2 = 0 \Leftrightarrow f(a + r) = f(a)$$

hay $f$ là hàm tuần hoàn chu kỳ $r$ với mọi $a \in \mathbb{Z}$. Nói riêng, nếu $f(1) = 0$ thì $f$ là hằng số, nghĩa là $f(a) = 0$ cho mọi $a \in \mathbb{Z}$ và hàm số thỏa mãn điều kiện đầu bài.

Bây giờ ta giả sử $f(1) = k \neq 0$. Từ $(3)$ ta có $f(2) = 0$ hoặc $f(2) = 4k$.

Nếu $f(2) = 0$ thì $f$ tuần hoàn với chu kỳ $2$, do đó $f(2t) = 0$ và $f(2t + 1) = k$ với $\forall t \in \mathbb{Z}$. Hàm số này cũng là nghiệm với mọi $k$. Chúng ta hoãn việc kiểm tra lại.

Tiếp theo ta giả sử $f(2) = 4k \neq 0$. Từ $(3)$, ta lại có $f(4) = 0$ hoặc $f(4) = 16k$. Trong trường hợp đầu $f$ tuần hoàn với chu kỳ $4$, và $f(3) = f(-1) = f(1) = k$, khi đó ta có $f(4n) = 0$, $f(4n + 1) = f(4n + 3) = k$ và $f(4n + 2) = 4k$ với $\forall n \in \mathbb{Z}$. Hàm số này cũng là một nghiệm mà chúng ta sẽ kiểm chứng sau.

Tiếp tục cho phần còn lại ta giả sử $f(4) = 16k \neq 0$. Bây giờ ta sẽ chỉ ra rằng $f(3) = 9k$ bằng hai thay thế sau:

- $a = 1,\; b = 2,\; c = -3 \Rightarrow f^2(3) - 10kf(3) + 9k^2 = 0 \Rightarrow f(3) \in \{k, 9k\}$;
- $a = 1,\; b = 3,\; c = -4 \Rightarrow f^2(3) - 34kf(3) + 225k^2 = 0 \Rightarrow f(3) \in \{9k, 25k\}$.

Do đó $f(3) = 9k$. Bằng quy nạp ta chứng minh rằng hàm số còn lại chỉ có thể là: $f(x) = kx^2,\; x \in \mathbb{Z}$. Ta đã chứng minh điều này với $x = 0, 1, 2, 3, 4$. Giả sử rằng với $n \ge 4$ ta có $f(x) = kx^2$ với mọi $x \in [0, n]$. Khi đó với $a = n,\; b = 1,\; c = -n - 1$ và $a = n - 1,\; b = 2,\; c = -n - 1$ tương ứng ta có:

$$f(n + 1) \in \{k(n + 1)^2, k(n - 1)^2\} \quad \text{và} \quad f(n + 1) \in \{k(n + 1)^2, k(n - 3)^2\}.$$

Do $k(n - 1)^2 \neq k(n - 3)^2$ với $n \neq 2$, nên chỉ có khả năng là $f(n + 1) = k(n + 1)^2$, do đó $f(x) = kx^2$ với $\forall x \ge 0$. Cho giá trị âm của $x$ ta cũng có kết quả tương tự do $f$ là hàm chẵn. Để khẳng định $f(x) = kx^2$ là nghiệm, ta cần kiểm tra đẳng thức

$$a^4 + b^4 + (a + b)^4 = 2a^2 b^2 + 2a^2(a + b)^2 + 2b^2(a + b)^2,$$

điều này là dễ thấy khi khai triển đồng thời hai vế đẳng thức.

Vậy tất cả nghiệm có thể là các hàm số:

$$f_1(x) = 0 \quad \text{và} \quad f_2(x) = kx^2,$$

$$f_3(x) = \begin{cases} 0 & \text{nếu } x \text{ chẵn} \\ k & \text{nếu } x \text{ lẻ}, \end{cases} \qquad f_4(x) = \begin{cases} 0 & \text{nếu } x \equiv 0 \pmod{4} \\ k & \text{nếu } x \equiv 1 \pmod{2} \\ 4k & \text{nếu } x \equiv 2 \pmod{4} \end{cases}$$

với mọi $k$ nguyên khác $0$.

Việc kiểm tra hai hàm số đầu thỏa mãn đầu bài là dễ dàng. Với hàm $f_3$ ta lưu ý là nếu $a + b + c = 0$ thì hoặc $a, b, c$ cùng chẵn, trong trường hợp này thì $f(a) = f(b) = f(c) = 0$, hoặc một trong chúng là chẵn và hai giá trị còn lại là lẻ, khi đó hai vế của phương trình là $2k^2$. Với hàm $f_4$, sử dụng tính chẵn lẻ và tính đối xứng của phương trình, ta quy về kiểm tra các bộ ba $(0, k, k)$, $(4k, k, k)$, $(0, 0, 0)$, $(0, 4k, 4k)$. Các bộ này đều thỏa mãn phương trình.

*Vũ Đình Hòa (GV Khoa Công nghệ Thông tin, ĐHSP Hà Nội)*

## Bài tập đề nghị

*Sau đây là bài tập đề nghị, các bạn hãy thử giải chúng với nhiều lời giải nhất có thể và gửi lời giải về Tòa soạn TH&TT trước ngày 28.2.2018.*

**Bài 15.** *Giả sử $a$ và $b$ là các số tự nhiên sao cho*

$$p = \frac{b}{4}\sqrt{\frac{2a - b}{2a + b}}$$

*là một số nguyên tố. Giá trị lớn nhất có thể của $p$ là bao nhiêu?*

*Như Hoàng (Hà Nội)*
