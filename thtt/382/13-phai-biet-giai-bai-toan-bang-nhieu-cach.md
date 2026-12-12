---
layout: thtt_article
title: "Phải biết giải bài toán bằng nhiều cách"
slug: "13-phai-biet-giai-bai-toan-bang-nhieu-cach"
section: "Diễn đàn dạy học toán"
author: "Nguyễn Ngọc Khoa (GV THPT chuyên Lê Khiết, Quảng Ngãi)"
issue: 382
month: "04"
year: 2009
magazine_pages: "28–30"
pages: "28–30"
lang: vi
permalink: /thtt/382/13-phai-biet-giai-bai-toan-bang-nhieu-cach/
---

Đối với mỗi dạng toán, mỗi câu hỏi khác nhau, mỗi bài toán, ta cần phải chọn lọc từng cách giải thích hợp. Muốn có kĩ năng này, người làm toán cần phải suy nghĩ tìm tòi nhiều phương pháp giải hay, nhiều bài toán mới. Sau đây là một số bài toán minh họa.

Cho $x, y, z$ là các số thực tùy ý thỏa mãn điều kiện

$$\begin{cases} 0 \le x \le 2,\; 0 \le y \le 2,\; 0 \le z \le 2 \\ x + y + z = 3. \end{cases} \qquad (*)$$

### Bài toán 1

*Với điều kiện $(*)$, hãy tìm giá trị lớn nhất và giá trị nhỏ nhất của các biểu thức sau:*
1) $P = x^2 + y^2 + z^2$;
2) $Q = (x - 4)^2 + (y - 1)^2 + (z - 1)^2$.

**Lời giải.**

#### 1) Tìm $\max P$ và $\min P$

**Cách 1.**

a) Vai trò $x, y, z$ như nhau, giả sử $x \ge y \ge z$ suy ra $1 \le x \le 2$. Ta có

$$P = (x + y + z)^2 - 2(y + z)x - 2yz = 9 - 2(3 - x)x - 2yz \le 2x^2 - 6x + 9 = f(x).$$

Khảo sát $f(x)$ trên $[1; 2]$ được $\max_{[1; 2]} f(x) = f(1) = f(2) = 5$. Đẳng thức xảy ra khi $(x; y; z) = (2; 1; 0)$ (và các hoán vị). Vậy $\max P = 5$.

b) $P = 2x^2 - 6x + 9 - 2yz \ge 2x^2 - 6x + 9 - \dfrac{(y + z)^2}{2} = \dfrac{1}{2}(3x^2 - 6x + 9) = g(x)$. Trên $[1; 2]$, $\min g(x) = g(1) = 3$, đạt khi $x = y = z = 1$. (Hoặc dùng nhanh BĐT Bunyakovsky: $P = x^2 + y^2 + z^2 \ge \dfrac{1}{3}(x + y + z)^2 = 3$). Vậy $\min P = 3$.

**Cách 2 (Sử dụng phương pháp hình học).**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/382/figures/13-hinh-lap-phuong.svg' | relative_url }}" alt="Thiết diện lục giác đều A1A2A3A4A5A6 của hình lập phương cạnh 2 với mặt phẳng x + y + z = 3">
  <figcaption>Thiết diện lục giác $(H) = A_1 A_2 A_3 A_4 A_5 A_6$</figcaption>
</figure>

Trong không gian $Oxyz$ lấy $M(x; y; z)$ thỏa mãn $(*)$, khi đó $OM^2 = x^2 + y^2 + z^2$. Tập các điểm $M$ là thiết diện $(H)$ của hình lập phương cạnh $2$ cắt bởi mặt phẳng $(K): x + y + z = 3$ — chính là hình lục giác $A_1 A_2 A_3 A_4 A_5 A_6$ (kể cả miền trong) với các đỉnh $A_1(1; 0; 2)$, $A_2(0; 1; 2)$, $A_3(0; 2; 1)$, $A_4(1; 2; 0)$, $A_5(2; 1; 0)$, $A_6(2; 0; 1)$.

- $OM^2$ lớn nhất khi $M$ trùng với đỉnh $A_i$, có $OA_i^2 = 5 \Rightarrow \max P = 5$.
- Hình chiếu vuông góc của $O$ lên $(K)$ là $T(1; 1; 1) \in (H)$, nên $\min P = OT^2 = 3$.

#### 2) Tìm $\max Q$ và $\min Q$

- Bằng phương pháp hình học với điểm $A(4; 1; 1)$: $\max Q = \max\{AA_1^2, \dots, AA_6^2\} = 17$, đạt tại $(0; 1; 2)$ hoặc $(0; 2; 1)$.
- Để tìm $\min Q$ (hình chiếu của $A$ lên $(K)$ nằm ngoài $(H)$), nhận xét $Q$ đối xứng theo $y, z$:

$$Q = (x - 4)^2 + (y - 1)^2 + (z - 1)^2 \ge (x - 4)^2 + \frac{(y + z - 2)^2}{2} = (x - 4)^2 + \frac{(1 - x)^2}{2} = \frac{1}{2}(3x^2 - 18x + 33) = h(x).$$

Khảo sát $h(x)$ trên $[0; 2]$ được $\min_{[0; 2]} h(x) = h(2) = \dfrac{9}{2}$, đạt khi $x = 2$, $y = z = \dfrac{1}{2}$ (chính là hình chiếu của $A(4; 1; 1)$ lên cạnh $A_6 A_5$). Vậy $\min Q = \dfrac{9}{2}$.

### Bài toán 2

*Với điều kiện $(*)$:*
1) *Tìm giá trị nhỏ nhất của biểu thức $E = (x - 1)^2 + \left(y - \dfrac{1}{2}\right)^2 + (z - 4)^2$.*
2) *Tìm giá trị lớn nhất và giá trị nhỏ nhất của biểu thức $F = (x - 1)^2 + 2y^2 + 3(z - 4)^2$.*

**Lời giải câu 1.**

**Cách 1 (Đổi biến tạo đối xứng).** Đặt $t = x - \dfrac{1}{2}$, điều kiện $(*)$ trở thành $-\dfrac{1}{2} \le t \le \dfrac{3}{2}$, $0 \le y, z \le 2$, $t + y + z = \dfrac{5}{2}$ và $E = \left(t - \dfrac{1}{2}\right)^2 + \left(y - \dfrac{1}{2}\right)^2 + (z - 4)^2$, đối xứng theo $t, y$, giải tương tự Bài toán 1 câu 2.

**Cách 2 (Đạo hàm theo từng biến).** Từ $z = 3 - x - y$ và $0 \le z \le 2$ suy ra $1 - y \le x \le 3 - y$, và

$$f(x) = (x - 1)^2 + \left(y - \frac{1}{2}\right)^2 + (1 + x + y)^2.$$

Xem $y \in [0; 2]$ là tham số: $f'(x) = 4x + 2y = 0 \iff x = -\dfrac{y}{2} \le 1 - y$, nên $f(x)$ đồng biến trên $[1 - y; 3 - y]$. Do đó

$$\min_{[1-y; 3-y]} f(x) = f(1 - y) = y^2 + \left(y - \frac{1}{2}\right)^2 + 4 = g(y).$$

Xét $g'(y) = 2y + 2\left(y - \dfrac{1}{2}\right) = 0 \iff y = \dfrac{1}{4} \in (0; 2)$, suy ra $\min_{[0; 2]} g(y) = g\!\left(\dfrac{1}{4}\right) = \dfrac{33}{8}$. Vậy $\min E = \dfrac{33}{8}$, đạt tại $x = \dfrac{3}{4}, y = \dfrac{1}{4}, z = 2$ (hình chiếu vuông góc của $S\!\left(1; \dfrac{1}{2}; 4\right)$ lên cạnh $A_1 A_2$ của lục giác).

**Nhận xét.** Cách 2 (đạo hàm theo từng biến) đặc biệt phát huy tác dụng cho câu 2 khi vai trò $x, y, z$ hoàn toàn không đối xứng. Bạn đọc tự hoàn thiện câu 2 như bài tập luyện tập.
