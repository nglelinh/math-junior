---
layout: thtt_article
title: "Tính đối xứng của bài toán cực trị"
slug: "07-tinh-doi-xung-cua-bai-toan-cuc-tri"
section: "Phương pháp giải toán"
author: "Nguyễn Ngọc Khoa"
issue: 339
month: "09"
year: 2005
magazine_pages: "8–10"
pages: "8–10"
lang: vi
permalink: /thtt/339/07-tinh-doi-xung-cua-bai-toan-cuc-tri/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/339/photos/banner-phuong-phap-giai-toan.webp' | relative_url }}" alt="Chuyên mục Phương pháp giải toán">
</figure>

*NGUYỄN NGỌC KHOA (GV THPT chuyên Lê Khiết, Quảng Ngãi)*

Trong lược đồ giải toán bốn bước của G. Pôlia, việc lập kế hoạch giải giữ vai trò then chốt. Để tìm được lời giải tối ưu, cần phân tích kĩ cấu trúc bài toán từ nhiều góc độ, nắm bắt bản chất và khai thác các giả thiết phụ phù hợp. Bài viết này khai thác tính đối xứng của các biểu thức để giải bài toán cực trị. Trong bài, kí hiệu giá trị nhỏ nhất (GTNN) của biểu thức $P$ là $\operatorname{Min} P$, giá trị lớn nhất (GTLN) của $P$ là $\operatorname{Max} P$.

### Thí dụ 1

*Giả sử $A, B, C, D$ là các góc của tứ giác lồi bất kì. Tính giá trị lớn nhất của biểu thức $P = -\sin\dfrac{1}{3}A + \sin B + \sin C + \sin D$.*

**Nhận xét.** Sử dụng BĐT

$$\sin B + \sin C + \sin D \le 3\sin\frac{B + C + D}{3}$$

(bạn đọc tự chứng minh). Dựa vào tính đối xứng của $B, C, D$ ta quy về tìm GTLN của biểu thức một biến $t$ như sau:

Đặt $t = \dfrac{B + C + D}{3}$, ta có $A = 2\pi - 3t$;

$$\frac{\pi}{3} < t < \frac{2\pi}{3}. \qquad (1)$$

$$P \le -\sin\left[\frac{1}{3}(2\pi - 3t)\right] + 3\sin t = -\frac{\sqrt{3}}{2}\cos t + \frac{5}{2}\sin t \le \sqrt{\left(-\frac{\sqrt{3}}{2}\right)^2 + \left(\frac{5}{2}\right)^2} = \sqrt{7}.$$

Đẳng thức xảy ra khi $\cos t = -\sqrt{\dfrac{3}{28}}, \sin t = \dfrac{5}{\sqrt{28}}$ $(2)$ (thỏa mãn $(1)$).

Vậy $\operatorname{Max} P = \sqrt{7}$ đạt được tại $B = C = D = t, A = 2\pi - 3t$ với $t$ xác định bởi $(1)$ và $(2)$ (dễ thấy tứ giác này tồn tại).

### Thí dụ 2

*Cho các số thực $x_1, x_2, x_3$ thỏa mãn $x_1 + x_2 + x_3 = \sqrt{x_1 + 1} + \sqrt{x_2 + 2} + \sqrt{x_3 + 3}$. Tìm GTLN, GTNN của biểu thức $x_1 + x_2 + x_3$.*

**Nhận xét.** Sai lầm thường gặp là bình phương hai vế để khử căn khiến bài toán phức tạp hơn nhiều. Lời giải sau dựa vào tính đối xứng của ba biểu thức $x_1 + 1, x_2 + 2$ và $x_3 + 3$:

$$(x_1 + 1) + (x_2 + 2) + (x_3 + 3) = \sqrt{x_1 + 1} + \sqrt{x_2 + 2} + \sqrt{x_3 + 3} + 6.$$

Đặt $X_1 = \sqrt{x_1 + 1} \ge 0, X_2 = \sqrt{x_2 + 2} \ge 0, X_3 = \sqrt{x_3 + 3} \ge 0$.

Bài toán quy về tìm GTNN, GTLN của biểu thức $S = x_1 + x_2 + x_3 = X_1 + X_2 + X_3$ với

$$X_1^2 + X_2^2 + X_3^2 = X_1 + X_2 + X_3 + 6. \qquad (3)$$

Từ $(3)$ và BĐT $3(X_1^2 + X_2^2 + X_3^2) \ge (X_1 + X_2 + X_3)^2$, ta có $S^2 - 3S - 18 \le 0 \Rightarrow S \le 6$.

Đẳng thức xảy ra khi $X_1 = X_2 = X_3 = 2$. Vậy $\operatorname{Max}(x_1 + x_2 + x_3) = 6$.

- Dự đoán GTNN đạt tại các "điểm biên", ta biến đổi như sau:

$$X_1^2 + X_2^2 + X_3^2 - 6 = X_1 + X_2 + X_3 \Rightarrow S^2 - S - 6 = 2(X_1 X_2 + X_1 X_3 + X_2 X_3) \ge 0 \Rightarrow S \ge 3 \quad (\text{do } S > 0).$$

Đẳng thức xảy ra chẳng hạn tại $X_1 = X_2 = 0, X_3 = 3$. Vậy $\operatorname{Min} S = 3$ do đó $\operatorname{Min}(x_1 + x_2 + x_3) = 3$.

*(Bạn đọc có thể giải bài toán trên bằng phương pháp hình học.)*

### Thí dụ 3

*Cho ba số thực không âm $x, y, z$ thỏa mãn $x + y + z > 0$. Tìm giá trị nhỏ nhất, giá trị lớn nhất của biểu thức $P = \dfrac{x^3 + y^3 + 16z^3}{(x + y + z)^3}$.*

**Nhận xét.** $P(ax; ay; az) = P(x; y; z)$ với mọi $a > 0$. Tính thuần nhất của $P$ cho phép ta "thêm giả thiết" $x + y + z = 1$ mà không mất tính tổng quát. Bài toán quy về tìm GTNN, GTLN của $Q = x^3 + y^3 + 16z^3$ với điều kiện $x + y + z = 1$.

- **Tìm GTNN của $Q$:** Tính đối xứng của $x, y$ định hướng cho ta ước lượng qua BĐT trung gian

$$x^3 + y^3 \ge \frac{(x + y)^3}{4} = \frac{1}{4}(1 - z)^3.$$

Từ đó

$$Q \ge \frac{1}{4}(1 - z)^3 + 16z^3 = \frac{1}{4}\left[(1 - z)^3 + 64z^3\right] = \frac{1}{4}f(z), \quad 0 \le z \le 1.$$

Ta có $f'(z) = 3\left[64z^2 - (1 - z)^2\right]$; $f'(z) = 0 \Leftrightarrow z = \dfrac{1}{9}$ (chú ý $0 \le z \le 1$).

Lập bảng biến thiên của hàm $f(z)$ trên $[0; 1]$ ta thấy $f(z) \ge \dfrac{64}{81} \Rightarrow Q \ge \dfrac{1}{4}f(z) \ge \dfrac{16}{81}$.

Đẳng thức xảy ra khi $x = y = \dfrac{4}{9}, z = \dfrac{1}{9}$. Vậy $\operatorname{Min} P = \dfrac{16}{81}$.

- **Tìm GTLN của $Q$:** Dự đoán GTLN đạt tại "điểm biên" $(0; 0; 1)$. Ta ước lượng như sau:

$$x^3 + y^3 + 16z^3 = x^3 + y^3 + z^3 + 15z^3 \le (x + y + z)^3 + 15z^3 \le 16.$$

Vậy $\operatorname{Max} P = 16$ đạt được, chẳng hạn, tại $x = y = 0, z = 1$.

### Thí dụ 4

*Cho các số thực không âm $x, y, z$. Tìm giá trị nhỏ nhất, giá trị lớn nhất của $P = x^4 + y^4 + z^4$ trong các trường hợp:*

a) $x + y + z = 3$.

b) $x + y + z = 3$ và $xy + xz + yz = 1$.

**Giải.**

a) Áp dụng BĐT Bu-nhi-a-cốp-xki được

$$27(x^4 + y^4 + z^4) \ge 9(x^2 + y^2 + z^2)^2 \ge (x + y + z)^4 \Rightarrow x^4 + y^4 + z^4 \ge 3.$$

Suy ra $\operatorname{Min} P = 3$ đạt được tại $x = y = z = 1$.

Dự đoán GTLN đạt tại các "điểm biên", ta biểu diễn $P$ theo các đa thức đối xứng sơ cấp $s_1 = x + y + z$, $s_2 = xy + xz + yz$, $s_3 = xyz$ để đánh giá (chú ý rằng mọi đa thức đối xứng đều biểu diễn được qua các đa thức đối xứng sơ cấp):

$$P = s_1^4 - 4s_1^2 s_2 + 2s_2^2 + 4s_1 s_3 = 81 - 36(xy + xz + yz) + 2(xy + xz + yz)^2 + 12xyz.$$

Ta có $xy + xz + yz \le \dfrac{1}{3}(x + y + z)^2 = 3 \Rightarrow 0 \le \dfrac{xy + xz + yz}{3} \le 1 \Rightarrow \left(\dfrac{xy + xz + yz}{3}\right)^2 \le \dfrac{xy + xz + yz}{3}$, hay

$$2(xy + xz + yz)^2 - 6(xy + xz + yz) \le 0. \qquad (1)$$

Theo BĐT Cô-si: $x + y + z \ge 3\sqrt[3]{xyz}$, do đó $0 \le xyz \le 1$, dẫn đến

$$xy + xz + yz \ge 3\sqrt[3]{x^2 y^2 z^2} \ge 3xyz. \qquad (2)$$

Từ $(1), (2)$ có:

$$P = 81 + 2(xy + xz + yz)^2 - 6(xy + xz + yz) - 4(xy + xz + yz - 3xyz) - 26(xy + xz + yz) \le 81.$$

Vậy $\operatorname{Max} P = 81$ đạt được, chẳng hạn, tại $x = 3, y = z = 0$.

b) **Nhận xét.** Điều kiện $x = y = z$ không xảy ra, và $x, y$ (hoặc $x, z$ hoặc $y, z$) không thể đồng thời bằng không, vì vậy ta không thể sử dụng phương pháp như ở câu (a). Tính đối xứng của đa thức $P$ và giả thiết của bài toán định hướng cho ta tính $P$ theo các đa thức đối xứng sơ cấp:

$$P = s_1^4 - 4s_1^2 s_2 + 2s_2^2 + 4s_1 s_3 = 47 + 12s_3.$$

Bài toán quy về tìm GTNN, GTLN của $s_3$.

- Rõ ràng $s_3 \ge 0$ nên $\operatorname{Min} P = 47$ đạt được chẳng hạn tại $x = 0$; còn $y, z$ là nghiệm của hệ $\begin{cases} y + z = 3 \\ yz = 1 \end{cases} \Rightarrow (y, z) = \left(\dfrac{3 + \sqrt{5}}{2}, \dfrac{3 - \sqrt{5}}{2}\right)$ hoặc $(y, z) = \left(\dfrac{3 - \sqrt{5}}{2}, \dfrac{3 + \sqrt{5}}{2}\right)$.
- **Tìm GTLN của $s_3$:**

$$s_3 = xyz = x[1 - x(y + z)] = x[1 - x(3 - x)] = x^3 - 3x^2 + x.$$

Ta có $y + z = 3 - x$; $yz = x^2 - 3x + 1$. Theo BĐT Cô-si ta có $(y + z)^2 \ge 4yz \Rightarrow (3 - x)^2 \ge 4(x^2 - 3x + 1) \Leftrightarrow 3x^2 - 6x - 5 \le 0 \Leftrightarrow x \le \dfrac{3 + \sqrt{24}}{3}$ (do $x \ge 0$).

Lập bảng biến thiên của hàm số $s_3 = x^3 - 3x^2 + x$ trên đoạn $\left[0; \dfrac{3 + \sqrt{24}}{3}\right]$ ta có $s_3 \le \dfrac{4\sqrt{6} - 9}{9}$ nên

$$\operatorname{Max} P = 47 + 12\left(\frac{4\sqrt{6} - 9}{9}\right) = \frac{105 + 16\sqrt{6}}{3},$$

đạt được, chẳng hạn, tại $x = \dfrac{3 + \sqrt{24}}{3}, y = z = \dfrac{6 - \sqrt{24}}{6}$.

### Bài tập

1. Cho $a, b, c \ge 0$ thỏa mãn $a + b + c = 1$. Chứng minh:
   $$2 + 9abc \ge 7(ab + bc + ca).$$
   *(Thi Vô địch Anh – 1999)*

2. Cho tam giác $ABC$. Tìm GTLN của mỗi biểu thức sau:
   - a) $\cos A + \cos B + 2004\cos C$;
   - b) $\sin^p A + \sin^p B + \sin^p C$ với $0 \le p \le 2$.

3. Tìm GTLN, GTNN của biểu thức $x_1 + x_2 + \dots + x_n$, trong đó $x_1, x_2, \dots, x_n$ là những số thực tùy ý thỏa mãn
   $$x_1 + x_2 + \dots + x_n = \sqrt{x_1 + 1} + \sqrt{x_2 + 2} + \dots + \sqrt{x_n + n}.$$

4. Tìm GTNN của biểu thức
   $$\frac{1}{12}x^4 + \frac{1}{12}y^4 + \frac{1}{12}z^4 + \frac{1}{7 \cdot 3^7}t^7,$$
   trong đó $x, y, z, t$ là các số thực không âm thỏa mãn $x + y + z + t = 3$.

5. Tìm GTNN, GTLN của $P = x^3 + y^3 + z^3$ trong mỗi trường hợp sau, trong đó $x, y, z$ là các số thực không âm:
   - a) $x + y + z = 6$.
   - b) $x + y + z = 8$ và $xyz = 16$.

6. Tìm GTNN, GTLN của $P = \dfrac{x^4 + y^4 + z^4}{(x + y + z)^4}$ trong mỗi trường hợp sau:
   - a) $x, y, z$ là các số thực không âm thỏa mãn $x + y + z > 0$.
   - b) $x, y, z$ là các số thực không âm thỏa mãn $x^2 + y^2 + z^2 = 7(xy + xz + yz)$.
   - c) $x, y, z$ là các số thực dương thỏa mãn $(x + y + z)^3 = 32xyz$ *(Bài 5, thi HSG Quốc gia THPT bảng A năm 2004)*.
