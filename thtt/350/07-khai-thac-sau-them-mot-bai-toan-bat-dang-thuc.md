---
layout: thtt_article
title: "Khai thác sâu thêm một bài toán bất đẳng thức"
slug: "07-khai-thac-sau-them-mot-bai-toan-bat-dang-thuc"
section: "Tìm hiểu sâu thêm Toán học sơ cấp"
author: "Phạm Kim Hùng (SV K9, hệ CNTN ngành Toán, ĐHKHTN – ĐHQG Hà Nội)"
issue: 350
month: "08"
year: 2006
magazine_pages: "12–14"
pages: "12–14"
lang: vi
permalink: /thtt/350/07-khai-thac-sau-them-mot-bai-toan-bat-dang-thuc/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/350/photos/banner-thst.webp' | relative_url }}" alt="Chuyên mục Tìm hiểu sâu thêm Toán học sơ cấp">
</figure>

Xuất phát từ bài toán bất đẳng thức T10/346 (THTT số 346, tháng 4/2006), bài viết mở rộng theo hai hướng: tăng số biến và nâng bậc các số hạng, đồng thời xác định các hằng số tốt nhất.

### Bài toán 1 (T10/346)

*Với mọi số thực không âm $a, b, c$ thỏa mãn $a + b + c = 1$, chứng minh rằng*

$$\frac{ab + bc + ca}{a^2 b^2 + b^2 c^2 + c^2 a^2} \ge 8(a^2 + b^2 + c^2) \qquad (1).$$

**Bổ đề.** Với hai số thực không âm $a, b$ thỏa mãn $a + b \le 2$ ta luôn có $ab(a + b) \ge a^2 b^2 (a^2 + b^2)$ *(kiểm tra bằng dấu tam thức bậc hai theo $t = ab$)*.

### Bài toán 2 (Mở rộng cho $n$ số)

*Với các số thực không âm $a_1, a_2, \dots, a_n$ có tổng bằng $1$, chứng minh rằng*

$$\frac{\sum\limits_{1 \le i < j \le n} a_i a_j}{\sum\limits_{1 \le i < j \le n} a_i^2 a_j^2} \ge 8\left(\sum_{i=1}^n a_i^2\right) \qquad (2).$$

*(Cách chứng minh tương tự lời giải bài T10/346 đăng trong số báo này.)*

Một câu hỏi tự nhiên: với $a, b, c \ge 0, a + b + c = 1$, bất đẳng thức $\dfrac{ab + bc + ca}{a^3 b^3 + b^3 c^3 + c^3 a^3} \ge 8^2(a^3 + b^3 + c^3)$ có còn đúng không? Câu trả lời là **không** (xem Bài toán 5). Ngoài ra, nếu cộng thêm đại lượng $kabc$ vào mẫu số vế trái của $(1)$ thì hằng số lớn nhất là $k = 2$.

### Bài toán 3

*Chứng minh rằng với $a, b, c \ge 0$ có tổng bằng $1$:*

$$\frac{ab + bc + ca}{a^2 + b^2 + c^2 + 16abc} \ge 8(a^2 b^2 + b^2 c^2 + c^2 a^2) \qquad (3),$$

*và chứng minh $16$ là hằng số tốt nhất.*

**Lời giải.** Đặt $x = 4(ab + bc + ca)$ và $y = 8abc$. Khi đó $a^2 + b^2 + c^2 = 1 - \dfrac{x}{2}$ và $a^2 b^2 + b^2 c^2 + c^2 a^2 = \dfrac{x^2}{16} - \dfrac{y}{4}$. BĐT $(3)$ tương đương với:

$$x \ge (2 - x + 4y)(x^2 - 4y) \Leftrightarrow x(x - 1)^2 + 16y^2 \ge 4y(x - 1)(x + 2).$$

Từ BĐT quen thuộc $(1 - 2a)(1 - 2b)(1 - 2c) \le abc$ ta có $8(x - 1) \le 9y$, đồng thời $x \le \dfrac{4}{3}$. Xét $f(y) = 16y^2 - 4y(x - 1)(x + 2) + x(x - 1)^2$:
- Nếu $0 \le x \le 1$: dễ thấy $f(y) \ge 0$.
- Nếu $1 \le x \le \dfrac{4}{3}$: ta có

$$f'(y) = 32y - 4(x - 1)(x + 2) \ge 32 \cdot \frac{8(x - 1)}{9} - 4(x - 1)(x + 2) \ge \frac{256(x - 1)}{9} - \frac{40(x - 1)}{9} \ge 0.$$

Do $f(y)$ đồng biến nên chỉ cần kiểm tra tại $y = \dfrac{8(x - 1)}{9}$, tức chứng minh $\dfrac{1024}{81} - \dfrac{32}{9}(x + 2) + x \ge 0$, hiển nhiên đúng vì $x \le \dfrac{4}{3}$. Đẳng thức xảy ra khi $(a, b, c) = \left(\dfrac{1}{2}, \dfrac{1}{2}, 0\right)$ và các hoán vị. $\square$

### Bài toán 4

*Giả sử $a, b, c$ là độ dài ba cạnh của một tam giác có chu vi bằng $1$. Chứng minh rằng*

$$\frac{ab + bc + ca}{a^2 b^2 + b^2 c^2 + c^2 a^2 + \dfrac{19}{8}abc} \le 8(a^2 + b^2 + c^2).$$

*Hơn nữa, không thể thay $\dfrac{19}{8}$ bằng số nhỏ hơn và không thể bỏ điều kiện ba cạnh tam giác.* (Lưu ý đẳng thức đạt tại cả $a = b = \dfrac{1}{2}, c = 0$ lẫn $a = b = c = \dfrac{1}{3}$.)

### Bài toán 5

*Chứng minh rằng với $a, b, c \ge 0$ có tổng bằng $3$ thì*

$$\frac{ab + bc + ca}{a^3 b^3 + b^3 c^3 + c^3 a^3} \ge \frac{a^3 + b^3 + c^3}{36}.$$

**Lời giải.** Không mất tính tổng quát giả sử $a \ge b \ge c$. Đặt $f(a, b, c) = 36(ab + bc + ca) - (a^3 + b^3 + c^3)(a^3 b^3 + b^3 c^3 + c^3 a^3)$.

Vì $ab + bc + ca \ge a(b + c)$, $a^3 + b^3 + c^3 \le a^3 + (b + c)^3$ và $a^3 b^3 + b^3 c^3 + c^3 a^3 \le a^3(b + c)^3$, ta có $f(a, b, c) \ge f(a, b + c, 0)$.

Do đó chỉ cần chứng minh khi $c = 0$ (với $a + b = 3$), tức $36 \ge a^2 b^2 (a^3 + b^3)$. Đặt $t = ab$, vì $a^3 + b^3 = 27 - 9t$, BĐT trở thành:

$$t^2(27 - 9t) \le 36 \Leftrightarrow t^3 + 4 \ge 3t^2,$$

đúng theo BĐT AM–GM cho ba số $\dfrac{t^3}{2}, \dfrac{t^3}{2}, 4$. Đẳng thức xảy ra khi $(a, b, c) = (2, 1, 0)$ và các hoán vị — một trường hợp đặc biệt khi BĐT hoàn toàn đối xứng nhưng đạt dấu bằng tại các biến lệch nhau! $\square$

### Bài toán 6 (Mở rộng mở)

*Cho $a, b, c \ge 0$ có tổng bằng $1$ và hằng số thực dương $k$. Tìm giá trị nhỏ nhất (bản in ghi GTLN) của biểu thức*

$$P = \frac{ab + bc + ca}{(a^k b^k + b^k c^k + c^k a^k)(a^k + b^k + c^k)}.$$

Khi $k \ge 2$, tương tự trên có thể đưa về $abc = 0$ (tìm GTLN của $Q = (ab)^{k-1}(a^k + b^k)$ với $a + b = 2$). Tác giả dự đoán $P \ge 2^{3k - 3}$ với $1 \le k \le 2$ và $P \ge 3^{3k - 3}$ với $\dfrac{1}{2} \le k \le 1$.
