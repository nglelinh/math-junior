---
layout: thtt_article
title: "Bước nhảy Viète"
slug: buoc-nhay-viete
section: "Phương pháp giải toán"
author: "Hà Tuấn Dũng"
issue: 478
month: "04"
year: 2017
magazine_pages: "32-37"
pages: [34, 35, 36, 37, 38, 39]
lang: vi
permalink: /thtt/478/buoc-nhay-viete/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/478/photos/header-phuong-phap-giai-toan.webp' | relative_url }}" alt="Mục Phương pháp giải toán">
</figure>

**Hà Tuấn Dũng** *(Khoa Toán, ĐHSP Hà Nội 2)*

Phương trình nghiệm nguyên (phương trình Diophant) là chủ đề quen thuộc trong các kỳ thi học sinh giỏi Quốc gia và Quốc tế. Bài viết giới thiệu phương pháp **Bước nhảy Viète** — một công cụ mạnh để giải quyết nhiều bài toán phương trình Diophant bậc hai.

## 1. Mở đầu

Năm 1879, nhà toán học Nga **Andrei Andreevich Markov (1856–1922)** bảo vệ thành công luận án tiến sĩ tại Đại học Saint Petersburg với đề tài *"Dạng toàn phương xác định dương"*, mở ra hướng nghiên cứu *Lý thuyết xấp xỉ Diophant*. Trung tâm của nghiên cứu này là phương trình Markov:

$$x^2 + y^2 + z^2 = 3xyz.$$

Phương trình có nghiệm hiển nhiên $(1, 1, 1)$. Đặt $S = \{(x, y, z) \in (\mathbb{Z}^+)^3 \mid x^2 + y^2 + z^2 = 3xyz\} \ne \varnothing$. Do vai trò bình đẳng của $x, y, z$, không mất tính tổng quát giả sử $x \le y \le z$. Ta định nghĩa thứ tự $(x, y, z) > (x', y', z') \Leftrightarrow x + y + z > x' + y' + z'$.

Với mỗi nghiệm $(x_n, y_n, z_n) \in S$, coi $x_n$ là ẩn và $y_n, z_n$ là tham số trong phương trình bậc hai $x^2 - 3y_n z_n x + y_n^2 + z_n^2 = 0$. Gọi nghiệm thứ hai là $x'$. Theo định lí Viète:

$$x_n + x' = 3y_n z_n \quad \text{và} \quad x_n x' = y_n^2 + z_n^2. \tag{1}$$

Suy ra $x' \in \mathbb{Z}^+$ và với $x_n \le y_n \le z_n$:

$$x' = \frac{y_n^2 + z_n^2}{x_n} \ge \frac{2x_n^2}{x_n} = 2x_n > x_n.$$

Đặt $(x_{n+1}, y_{n+1}, z_{n+1}) = (x', y_n, z_n) \in S$, ta thu được dãy vô hạn các nghiệm tăng dần theo thứ tự trên, chứng tỏ phương trình Markov có vô số nghiệm nguyên dương.

Tổng quát, với phương trình Diophant bậc hai theo một biến $x_1$: $x_1^2 + G(x_2, \ldots, x_n) = 0$, từ một nghiệm $(a_1, a_2, \ldots, a_n)$ ta xây dựng nghiệm mới $(a_1', a_2, \ldots, a_n)$ bằng định lí Viète. Đó chính là tư tưởng của phương pháp **Bước nhảy Viète**.

## 2. Bước nhảy Viète qua các bài toán

### Bài toán 1

*Hãy tìm tất cả các số nguyên dương $k$ sao cho phương trình $x^2 + y^2 + z^2 = kxyz$ có nghiệm nguyên dương.*

**Lời giải.** Viết lại phương trình dưới dạng $x^2 - kxyz + y^2 + z^2 = 0\ (1)$. Giả sử $k \in \mathbb{Z}^+$ thỏa mãn đề bài. Xét tập khác rỗng

$$S = \{(x, y, z) \in (\mathbb{Z}^+)^3 \mid x^2 - kxyz + y^2 + z^2 = 0\}.$$

Theo nguyên lý sắp thứ tự tốt, tồn tại $(x_0, y_0, z_0) \in S$ có $x_0 + y_0 + z_0$ nhỏ nhất. Do tính đối xứng, giả sử $x_0 \ge y_0 \ge z_0$. Xét tam thức $f(x) = x^2 - k y_0 z_0 x + y_0^2 + z_0^2 = 0$ có một nghiệm là $x_0$ và nghiệm còn lại là $x_1$. Theo định lí Viète:

$$x_0 + x_1 = k y_0 z_0, \qquad x_0 x_1 = y_0^2 + z_0^2.$$

Suy ra $x_1 \in \mathbb{Z}^+$, nên $(x_1, y_0, z_0) \in S$. Theo tính nhỏ nhất của $x_0 + y_0 + z_0$ ta có $x_1 \ge x_0$, do đó

$$x_1 \ge x_0 \ge y_0 \ge z_0. \tag{2}$$

Theo định lý về dấu của tam thức bậc hai và $(2)$, ta được:

$$0 \le f(y_0) \le y_0^2 - k y_0^2 z_0 + 2y_0^2 = y_0^2(3 - kz_0).$$

Suy ra $k \le kz_0 \le 3 \Rightarrow k \in \{1, 2, 3\}$.

- Với $k = 1$: phương trình có nghiệm $x = y = z = 3$.
- Với $k = 2$: từ $kz_0 \le 3$ suy ra $z_0 = 1$, khi đó $(x_0 - y_0)^2 + 1 = 0$ (vô lí).
- Với $k = 3$: phương trình có nghiệm $x = y = z = 1$.

Vậy $k \in \{1, 3\}$.

*Nhận xét 1.* Bằng cách tương tự (kết hợp nguyên lý sắp thứ tự tốt và bước nhảy Viète), ta có thể giải bài VMO 2002: *Tìm tất cả các số nguyên dương $n$ sao cho phương trình $x + y + u + v = n\sqrt{xyuv}$ có nghiệm nguyên dương $x, y, u, v$.*

### Bài toán 2 (IMO 2003)

*Hãy tìm tất cả các cặp số nguyên dương $(a, b)$ sao cho $\dfrac{a^2}{2ab^2 - b^3 + 1}$ là một số nguyên dương.*

**Lời giải.** Đặt $k = \dfrac{a^2}{2ab^2 - b^3 + 1} \in \mathbb{Z}^+$ và xét tập

$$S = \{(a, b) \in (\mathbb{Z}^+)^2 \mid a^2 - 2akb^2 + k(b^3 - 1) = 0\} \ne \varnothing.$$

Vì $k \in \mathbb{Z}^+$ nên $2ab^2 - b^3 + 1 > 0 \Rightarrow b^2(2a - b) \ge 0 \Rightarrow 2a = b$ hoặc $2a > b$. Nếu $2a > b$ thì $a^2 \ge 2ab^2 - b^3 + 1 > b^2(2a - b) \ge b^2 \Rightarrow a > b$. Vậy mọi $(a, b) \in S$ đều thỏa mãn $2a = b$ hoặc $a > b$.

Lấy $(a_0, b_0) \in S$. Xét phương trình $T^2 - 2Tkb_0^2 + k(b_0^3 - 1) = 0$ có hai nghiệm $a_0, a_1$. Theo định lí Viète:

$$a_0 + a_1 = 2kb_0^2, \qquad a_0 a_1 = k(b_0^3 - 1). \tag{1}$$

Suy ra $a_1 \in \mathbb{Z}$ và $a_1 \ge 0$.

- Nếu $a_1 = 0$: từ $(1)$ có $b_0 = 1$ và $a_0 = 2k$, cho cặp $(2k, 1)$.
- Nếu $a_1 \in \mathbb{Z}^+$: khi đó $(a_1, b_0) \in S$. Không giảm tính tổng quát giả sử $a_1 \ge a_0$. Nếu $a_0 > b_0$ thì $a_1 \ge a_0 > b_0$, kết hợp $(1)$ suy ra

$$kb_0^2 \le a_1 = \frac{k(b_0^3 - 1)}{a_0} \le \frac{k(b_0^3 - 1)}{b_0} < kb_0^2,$$

mâu thuẫn. Do đó $2a_0 = b_0$, suy ra $a_0 = k,\ b_0 = 2k$, cho cặp $(k, 2k)$. Từ $a_0 a_1 = k(b_0^3 - 1)$ suy ra thêm cặp $(8k^3 - 1, 2k)$.

Vậy các cặp $(a, b)$ cần tìm là $(2k, 1)$, $(k, 2k)$ và $(8k^3 - 1, 2k)$ với $k \in \mathbb{Z}^+$.

*Nhận xét 2.* Phương trình bậc $3$ theo $b$ nhưng bậc $2$ theo $a$, nên vẫn áp dụng được bước nhảy Viète theo ẩn $a$. Chú ý từ nghiệm $(a_0, b_0) = (k, 2k)$ phải tính nghiệm nhảy $a_1$ để không bỏ sót họ nghiệm $(8k^3 - 1, 2k)$.

### Bài toán 3 (IMO 2007)

*Cho trước $a, b$ là hai số nguyên dương. Chứng minh rằng nếu số $4ab - 1$ là ước số của $(4a^2 - 1)^2$ thì $a = b$.*

**Lời giải.** Do $(4ab - 1) \mid (4a^2 - 1)^2$ nên $4ab - 1$ chia hết

$$b^2(4a^2 - 1)^2 - (4ab - 1)(4a^3 b - 2ab + a^2) = (a - b)^2.$$

Đặt $k = \dfrac{(a - b)^2}{4ab - 1} \in \mathbb{Z}^+$ (nếu $a \ne b$). Xét tập

$$S = \{(a, b) \in (\mathbb{Z}^+)^2,\ a \ne b \mid a^2 - 2ab(2k + 1) + b^2 + k = 0\}.$$

Giả sử $S \ne \varnothing$, chọn $(a_0, b_0) \in S$ có $a_0 + b_0$ nhỏ nhất và giả sử $a_0 > b_0$. Phương trình $T^2 - 2Tb_0(2k + 1) + b_0^2 + k = 0$ có nghiệm $a_0$ và nghiệm thứ hai $a_1$ thỏa mãn

$$a_0 + a_1 = 2b_0(2k + 1), \qquad a_0 a_1 = b_0^2 + k. \tag{1}$$

Suy ra $a_1 \in \mathbb{Z}^+$ và $(a_1, b_0) \in S$, nên $a_1 \ge a_0$. Kết hợp $(1)$:

$$a_0 = \frac{b_0^2 + k}{a_1} \le \frac{b_0^2 + k}{a_0} \Leftrightarrow k \ge a_0^2 - b_0^2.$$

Do đó $\dfrac{(a_0 - b_0)^2}{4a_0 b_0 - 1} = k \ge (a_0 - b_0)(a_0 + b_0)$. Vì $a_0 > b_0$ nên $a_0 - b_0 \ge (a_0 + b_0)(4a_0 b_0 - 1) > a_0 + b_0$, mâu thuẫn. Vậy $S = \varnothing$, tức là $a = b$.

*Nhận xét 3.* Đề bài ban đầu cho phương trình bậc $4$ theo $a$, nhưng sau khi biến đổi thành $(4ab - 1) \mid (a - b)^2$ ta đưa về phương trình bậc $2$ để áp dụng bước nhảy Viète và nguyên lý cực hạn.

### Bài toán 4 (IMO 1988 — Bài 6)

*Tìm tất cả các giá trị nguyên dương của $k$ để phương trình $a^2 + b^2 - kab - k = 0$ có nghiệm nguyên dương.*

**Lời giải.** Cố định $k$ và xét $S = \{(a, b) \in (\mathbb{Z}^+)^2 \mid a^2 + b^2 - kab - k = 0\} \ne \varnothing$. Chọn $(a_0, b_0) \in S$ có $a_0 + b_0$ nhỏ nhất với $a_0 \ge b_0$. Phương trình $T^2 - kTb_0 + b_0^2 - k = 0$ có nghiệm $a_0$ và nghiệm thứ hai $a_1$ thỏa mãn

$$a_0 + a_1 = kb_0, \qquad a_0 a_1 = b_0^2 - k. \tag{1}$$

Rõ ràng $a_1 \in \mathbb{Z}$. Nếu $a_1 < 0$ thì $0 = a_1^2 - ka_1 b_0 + b_0^2 - k \ge a_1^2 + k + b_0^2 - k = a_1^2 + b_0^2 > 0$, vô lí. Vậy $a_1 \ge 0$. Nếu $a_1 > 0$ thì $(a_1, b_0) \in S \Rightarrow a_1 \ge a_0$, suy ra $b_0^2 > b_0^2 - k = a_0 a_1 \ge a_0^2 \Leftrightarrow b_0 > a_0$, mâu thuẫn.

Do đó $a_1 = 0$, dẫn đến $k = b_0^2$ là số chính phương. Đảo lại, với $k = m^2\ (m \in \mathbb{Z}^+)$ thì phương trình có nghiệm nguyên dương $(m, m^3)$. Vậy $k$ là số chính phương.

*Nhận xét 4.* Đây là một trong những ứng dụng nổi tiếng nhất của phương pháp bước nhảy Viète (IMO 1988, chỉ có 11 thí sinh giải trọn vẹn).

### Bài toán 5

*Cho $a, b$ là các số nguyên dương với $ab \ne 1$. Giả sử rằng $ab - 1$ chia hết $a^2 + b^2$. Chứng minh rằng $\dfrac{a^2 + b^2}{ab - 1} = 5$.*

**Lời giải.** Đặt $k = \dfrac{a^2 + b^2}{ab - 1} \in \mathbb{Z}^+$. Theo bất đẳng thức Cauchy:

$$k = \frac{a^2 + b^2}{ab - 1} \ge \frac{2ab}{ab - 1} = 2 + \frac{2}{ab - 1} > 2 \Rightarrow k \ge 3.$$

Nếu $a = b$ thì $k = 2 + \dfrac{2}{a^2 - 1} < 3$ (vì $a \ge 2$), mâu thuẫn. Cố định $k$ và xét $S = \left\{(a, b) \in (\mathbb{Z}^+)^2 \;\middle|\; k = \dfrac{a^2 + b^2}{ab - 1}\right\} \ne \varnothing$. Chọn $(a_0, b_0) \in S$ có $a_0 + b_0$ nhỏ nhất, giả sử $a_0 > b_0$. Phương trình $T^2 - kTb_0 + b_0^2 + k = 0$ có hai nghiệm $a_0, a_1$:

$$a_0 + a_1 = kb_0, \qquad a_0 a_1 = b_0^2 + k.$$

Suy ra $a_1 \in \mathbb{Z}^+$, $(a_1, b_0) \in S$, nên $a_1 \ge a_0 \ge b_0 + 1$. Từ đó:

$$b_0^2 + k - kb_0 = a_0 a_1 - a_0 - a_1 = (a_0 - 1)(a_1 - 1) - 1 \ge b_0^2 - 1 \Rightarrow k(b_0 - 1) \le 1.$$

Vì $k \ge 3$ nên $b_0 = 1$. Khi đó $a_0 + a_1 = k$ và $a_0 a_1 = k + 1$, suy ra $(a_0 - 1)(a_1 - 1) = 2$. Do $a_1 \ge a_0$ nên $a_0 = 2, a_1 = 3$, suy ra $k = a_0 + a_1 = 5$.

*Nhận xét 5.* Từ chứng minh trên, $(a, b) = (2, 1)$ là nghiệm nhỏ nhất theo tổng $a + b$. Bài toán tiếp theo (VNTST 1992) sẽ mô tả toàn bộ tập nghiệm của một phương trình cùng dạng.

### Bài toán 6 (VNTST 1992)

*Tìm tất cả các nghiệm nguyên dương $(x, y)$ của phương trình*

$$x^2 - 5xy + y^2 + 5 = 0. \tag{1}$$

**Lời giải.** Trước hết ta chứng minh bổ đề sau.

*Bổ đề.* Xét hai dãy số $\{u_n\}$ và $\{v_n\}$ xác định bởi:

$$\begin{aligned}
u_0 &= 1,\ u_1 = 2,\ u_{n+2} = 5u_{n+1} - u_n \quad (\forall n \ge 0), \\
v_0 &= 1,\ v_1 = 3,\ v_{n+2} = 5v_{n+1} - v_n \quad (\forall n \ge 0).
\end{aligned}$$

Khi đó với mọi $n \in \mathbb{N}$, các cặp $(u_n, u_{n+1})$ và $(v_n, v_{n+1})$ là nghiệm nguyên dương của $(1)$.

*Chứng minh bổ đề.* Quy nạp theo $n$: với $n = 0$, $u_1^2 + u_0^2 - 5u_0 u_1 = -5$, đúng. Giả sử $u_k^2 + u_{k+1}^2 - 5u_k u_{k+1} + 5 = 0$. Khi đó

$$u_{k+1}^2 + u_{k+2}^2 - 5u_{k+1} u_{k+2} = u_{k+2}(u_{k+2} - 5u_{k+1}) + u_{k+1}^2 = u_{k+1}^2 + u_k^2 - 5u_k u_{k+1} = -5.$$

Tương tự cho dãy $\{v_n\}$. Mọi số hạng của hai dãy đều nguyên dương, nên bổ đề được chứng minh.

Quay lại bài toán, xét $S = \{(a, b) \in (\mathbb{Z}^+)^2 \mid a^2 - 5ab + b^2 + 5 = 0\}$. Nếu $a = b$ thì $3a^2 = 5$ (vô lí). Không giảm tính tổng quát giả sử $a < b$. Với $(a, b) \in S$, xây dựng dãy $\{a_n\}$ bởi:

$$a_0 = b,\quad a_1 = a,\quad a_{n+2} = 5a_{n+1} - a_n \quad (\forall n \in \mathbb{N}).$$

Ta có $b(5a - b) = a^2 + 5 > 0 \Rightarrow 5a > b$. Quy nạp cho thấy $(a_n, a_{n+1}) \in S$ với mọi $n \in \mathbb{N}$ và $a_n \in \mathbb{Z}^+$.

- Nếu $a = 1$: từ $(1)$ có $b^2 - 5b + 6 = 0 \Leftrightarrow b \in \{2, 3\}$, cho $(a, b) = (u_0, u_1)$ hoặc $(v_0, v_1)$.
- Nếu $a > 1$: khi đó $(4a - b)(a - b) = 3a^2 - 5 > 0$, mà $a < b$ nên $4a < b$, suy ra $a_n > a_{n+1}$ với mọi $n$ miễn còn $a_{n+1} > 1$. Dãy $\{a_n\}$ giảm ngặt nên tồn tại chỉ số $k$ sao cho $a_0 > a_1 > \cdots > a_{k+1} = 1$. Vì $(a_k, a_{k+1}) \in S$ nên $a_k \in \{2, 3\}$.
  - Với $a_k = 2$: $a_{k+1} = u_0,\ a_k = u_1 \Rightarrow a_i = u_{k+1-i}$, nên $(a, b) = (u_k, u_{k+1})$.
  - Với $a_k = 3$: tương tự, $(a, b) = (v_k, v_{k+1})$.

Vậy tất cả các nghiệm nguyên dương của $(1)$ là $(u_n, u_{n+1}), (u_{n+1}, u_n), (v_n, v_{n+1}), (v_{n+1}, v_n)$ với $n \in \mathbb{N}$.

*Nhận xét 6.* Công thức truy hồi $a_{n+2} = 5a_{n+1} - a_n$ xuất phát trực tiếp từ bước nhảy Viète của phương trình $T^2 - 5Ta_{n+1} + a_{n+1}^2 + 5 = 0$: hai nghiệm $a_n, a_{n+2}$ thỏa mãn $a_n + a_{n+2} = 5a_{n+1}$.

### Bài toán 7 (VMO 2012)

*Xét các số tự nhiên lẻ $a, b$ mà $a$ là ước số của $b^2 + 2$ và $b$ là ước số của $a^2 + 2$. Chứng minh rằng $a$ và $b$ là các số hạng của dãy số tự nhiên $\{v_n\}$ được xác định bởi*

$$v_0 = v_1 = 1,\qquad v_n = 4v_{n-1} - v_{n-2},\quad \forall n \ge 2.$$

**Lời giải.** Đặt $d = (a, b)$. Vì $d \mid a,\ d \mid b$ và $b \mid (a^2 + 2)$ nên $d \mid 2$. Do $a, b$ lẻ nên $d = 1$. Từ $a \mid (a^2 + b^2 + 2)$ và $b \mid (a^2 + b^2 + 2)$ với $(a, b) = 1$, ta có $ab \mid (a^2 + b^2 + 2)$ (và ngược lại). Vậy tồn tại $k \in \mathbb{Z}^+$ sao cho $a^2 - kab + b^2 + 2 = 0$.

Xét $S = \{(a, b) \in (\mathbb{Z}^+)^2;\ a, b \text{ lẻ} \mid a^2 - akb + b^2 + 2 = 0\} \ne \varnothing$. Chọn $(a_0, b_0) \in S$ có $a_0 + b_0$ nhỏ nhất, giả sử $a_0 \ge b_0$. Phương trình $T^2 - Tkb_0 + b_0^2 + 2 = 0$ có nghiệm $a_0$ và nghiệm thứ hai $a_1$ thỏa mãn

$$a_0 + a_1 = kb_0, \qquad a_0 a_1 = b_0^2 + 2. \tag{1}$$

Suy ra $a_1 \in \mathbb{Z}^+$ (và $a_1$ lẻ vì $b_0^2 + 2$ lẻ), nên $(a_1, b_0) \in S$ và $a_1 \ge a_0$. Từ $(1)$:

$$a_0 = \frac{b_0^2 + 2}{a_1} \le \frac{b_0^2 + 2}{a_0} \Rightarrow (a_0 - b_0)(a_0 + b_0) \le 2. \tag{2}$$

Nếu $a_0 \ne b_0$ thì $a_0 - b_0 \ge 1 \Rightarrow a_0 + b_0 \le 2 \Rightarrow a_0 = b_0 = 1$, mâu thuẫn. Vậy $a_0 = b_0$; từ $(1)$ có $a_0(a_1 - a_0) = 2$, vì $a_0$ lẻ nên $a_0 = 1, a_1 = 3$, suy ra $k = 4$. Phương trình trở thành

$$a^2 + b^2 - 4ab + 2 = 0. \tag{3}$$

Bằng quy nạp, mọi cặp $(v_n, v_{n+1})$ đều thuộc $S$ và các $v_n$ đều lẻ. Ngược lại, với $(a, b) \in S$ bất kì (giả sử $a \le b$), nếu $a = 1$ thì $b^2 - 4b + 3 = 0 \Rightarrow b \in \{1, 3\}$, cho $(v_0, v_1)$ hoặc $(v_1, v_2)$. Nếu $a > 1$ (thì $a < b$), xét dãy $a_0 = b,\ a_1 = a,\ a_{n+2} = 4a_{n+1} - a_n$. Khi đó $(3a - b)(a - b) = 2a^2 - 2 > 0 \Rightarrow 3a < b$, nên dãy $\{a_n\}$ giảm ngặt đến khi tồn tại $k$ sao cho $a_0 > a_1 > \cdots > a_{k-1} = 1$. Vì $(a_{k-2}, a_{k-1}) \in S$ và $a_{k-2} > a_{k-1}$ nên $a_{k-2} = 3$, suy ra $a_k = 4a_{k-1} - a_{k-2} = 1$. Do đó $a_k = v_0,\ a_{k-1} = v_1,\ a_{k-2} = v_2$, và quy nạp ngược cho $v_i = a_{k-i}$, suy ra $a, b$ là hai số hạng liên tiếp của dãy $\{v_n\}$.

*Nhận xét 7.* Bài toán tương tự (Olympic Toán Canada 1998): *Cho $m \in \mathbb{Z}^+$, dãy $\{u_n\}_{n \ge 0}$ xác định bởi $u_0 = 0,\ u_1 = m,\ u_{n+1} = m^2 u_n - u_{n-1}\ (\forall n \ge 1)$. Chứng minh rằng các cặp $(a, b) \in (\mathbb{Z}^+)^2$ với $a \ge b$ là nghiệm của phương trình $\dfrac{a^2 + b^2}{ab + 1} = m^2$ khi và chỉ khi $(a, b) = (u_{n+1}, u_n)$ với $n \in \mathbb{N}$.*

## 3. Một số bài tập dành cho độc giả

1. Tìm tất cả các số nguyên dương $k$ sao cho phương trình $x^2 + y^2 + x + y = kxy$ có nghiệm nguyên dương. *(Olympic 30-4 lớp 10 năm 2014)*
2. Cho phương trình $x^2 + y^2 + z^2 + t^2 - Nxyzt - N = 0$, trong đó $N$ là số nguyên dương cho trước.
   - a) Chứng tỏ rằng có vô số giá trị nguyên dương $N$ để phương trình trên có nghiệm nguyên dương $(x, y, z, t)$.
   - b) Cho $N = 4^k(8m + 7)$ với $k, m$ là các số nguyên không âm. Chứng minh rằng khi đó phương trình trên không có nghiệm nguyên dương. *(VNTST 1994)*
3. Tìm tất cả các số nguyên dương $n$ sao cho phương trình $x^2 + y^2 = n(x + 1)(y + 1)$ có nghiệm nguyên dương.
4. Cho $m, n$ là hai số lẻ với $m > n > 1$ thỏa mãn $(m^2 - n^2 + 1) \mid (n^2 - 1)$. Chứng minh rằng $m^2 - n^2 + 1$ là số chính phương. *(Olympic Taiwan 1998)*
5. Chứng minh rằng tất cả các nghiệm nguyên dương của phương trình $x^2 + y^2 + 1 = 3xy$ là $(x, y) = (F_{2k-1}, F_{2k+1})$ (và hoán vị) với $F_n$ là số Fibonacci.
6. Tìm tất cả các số nguyên dương $k$ sao cho phương trình $x^2 - (k^2 - 4)y^2 + 24 = 0$ có nghiệm nguyên dương. *(Đề thi trường Đông phía Bắc 2015)*
7. Tìm tất cả các cặp số $(a, b)$ mà $ab \mid (a^2 + b^2 + 3)$. *(Olympic Turkey 1994)*
8. Giả sử $a, b$ là các số nguyên dương thỏa mãn $(b + 1) \mid (a^2 + 1)$ và $(a + 1) \mid (b^2 + 1)$. Chứng minh rằng $a, b$ đều là các số lẻ.
9. Chứng minh rằng với mỗi số thực $N$ thì phương trình $x_1^2 + x_2^2 + x_3^2 + x_4^2 = x_1 x_2 x_3 + x_1 x_2 x_4 + x_1 x_3 x_4 + x_2 x_3 x_4$ có nghiệm $(a_1, a_2, a_3, a_4)$ với $a_1, a_2, a_3, a_4$ là các số nguyên lớn hơn $N$. *(Putnam 1998)*
10. Cho các số nguyên dương $a, b$ thỏa mãn $\dfrac{ab(5a^2 + 5b^2 - 2)}{5ab - 1} \in \mathbb{Z}$. Chứng minh rằng $a = b$.
11. Cho $a, b, k$ là các số nguyên dương thỏa mãn $k = \dfrac{a^2 + ab + b^2}{ab + 1}$. Chứng minh rằng $k$ là một số chính phương.
12. Chứng minh rằng phương trình $(x + y + z)^2 = 7xyz$ không có nghiệm nguyên dương.
13. Cho số nguyên dương $x, y, A$ thỏa mãn hệ thức $A = \dfrac{x^2 + y^2 + 30}{xy}$. Chứng minh rằng $A$ là lũy thừa bậc $5$ của một số nguyên.
14. Cho phương trình $(x + y + z)^2 = nxyz$, với $n$ là số tự nhiên khác $0$. Tìm $n$ để phương trình có nghiệm nguyên dương.
