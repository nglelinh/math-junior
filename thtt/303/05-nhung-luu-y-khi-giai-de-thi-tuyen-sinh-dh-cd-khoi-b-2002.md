---
layout: thtt_article
title: "Những lưu ý khi giải đề thi tuyển sinh đại học, cao đẳng khối B năm 2002 (Phần Đại số, Giải tích)"
slug: "05-nhung-luu-y-khi-giai-de-thi-tuyen-sinh-dh-cd-khoi-b-2002"
section: "Chuẩn bị thi vào Đại học"
author: "Nguyễn Anh Dũng"
issue: 303
month: "09"
year: 2002
magazine_pages: "6–8"
pages: "6–8"
lang: vi
permalink: /thtt/303/05-nhung-luu-y-khi-giai-de-thi-tuyen-sinh-dh-cd-khoi-b-2002/
---

**Câu I.** *Cho hàm số:*
$$y = mx^4 + (m^2 - 9)x^2 + 10 \qquad (1)$$
*($m$ là tham số).*

1/ Khảo sát sự biến thiên và vẽ đồ thị của hàm số $(1)$ khi $m = 1$.

2/ Tìm $m$ để hàm số $(1)$ có ba điểm cực trị.

**Giải:**

1/ Các bạn tự giải.

2/ $y' = 2x(2mx^2 + m^2 - 9)$.
$$y' = 0 \iff \begin{bmatrix} x = 0 \\ 2mx^2 + m^2 - 9 = 0 \quad (2) \end{bmatrix}$$

- Nếu $m = 0$: PT $(2)$ vô nghiệm, dễ thấy hàm số có $1$ cực trị.
- Nếu $m \ne 0$: Hàm số $(1)$ có $3$ điểm cực trị nếu PT $(2)$ có $2$ nghiệm phân biệt khác $0$ và $y'$ đổi dấu qua mỗi nghiệm, nghĩa là khi $m < -3$ hoặc $0 < m < 3$.

*Lưu ý:* Xét hàm số $y = ax^4 + bx^2 + c\;(a \ne 0)$. Ta có $y' = 2x(2ax^2 + b)$.
- Nếu $ab \ge 0$ thì $2ax^2 + b$ không đổi dấu, hàm số có một cực trị tại $x = 0$.
- Nếu $ab < 0$ thì PT $y' = 0$ có $3$ nghiệm phân biệt và $y'$ đổi dấu khi qua mỗi nghiệm của nó, hàm số có $3$ cực trị.

**Bài luyện tập 1:** *Tìm tất cả các giá trị $m$ để đồ thị hàm số $y = x^2 - 3x + \dfrac{m}{x} + 3$ có ba điểm cực trị. Chứng minh rằng khi đó cả ba điểm cực trị này đều nằm trên đường cong $y = 3(x - 1)^2$.* *(Đề thi ĐH Luật – ĐH Dược HN 2001).*

*Hướng dẫn:* $y' = \dfrac{2x^3 - 3x^2 - m}{x^2}$. Hàm số có ba cực trị khi PT $y' = 0$ có $3$ nghiệm phân biệt khác $0 \iff$ PT $2x^3 - 3x^2 = m$ có $3$ nghiệm phân biệt khác $0$. Bằng phương pháp đạo hàm ta tìm được $-1 < m < 0$.

Khi $y' = 0$ thì tọa độ $3$ điểm cực trị thỏa mãn:
$$y = x^2 - 3x + \frac{2x^3 - 3x^2}{x} + 3 = 3x^2 - 6x + 3 = 3(x - 1)^2.$$
Vậy $3$ điểm cực trị thuộc đường cong $y = 3(x - 1)^2$.

---

**Câu II.**

**1/ Giải phương trình:**
$$\sin^2 3x - \cos^2 4x = \sin^2 5x - \cos^2 6x \qquad (1)$$

**Giải.** Sử dụng công thức hạ bậc ta có:
$$\begin{aligned}
\text{PT }(1) &\iff \frac{1 - \cos 6x}{2} - \frac{1 + \cos 8x}{2} = \frac{1 - \cos 10x}{2} - \frac{1 + \cos 12x}{2} \\
&\iff \cos 6x + \cos 8x = \cos 10x + \cos 12x \\
&\iff 2\cos 7x \cdot \cos x = 2\cos 11x \cdot \cos x \\
&\iff \cos x(\cos 11x - \cos 7x) = 0 \\
&\iff \begin{bmatrix} \cos x = 0 \\ \cos 11x = \cos 7x \end{bmatrix} \iff \begin{bmatrix} x = \dfrac{\pi}{2} + k\pi \\ x = \dfrac{k\pi}{2} \\ x = \dfrac{k\pi}{9} \end{bmatrix} \iff \begin{bmatrix} x = \dfrac{k\pi}{2} \\ x = \dfrac{k\pi}{9} \end{bmatrix} \quad (k \in \mathbb{Z}).
\end{aligned}$$

**2/ Giải bất phương trình:**
$$\log_x\left(\log_3(9^x - 72)\right) \le 1 \qquad (2)$$

**Giải.** Điều kiện:
$$\begin{cases} x > 0,\; x \ne 1 \\ \log_3(9^x - 72) > 0 \\ 9^x - 72 > 0 \end{cases} \iff x > \log_9 73.$$

*Cách 1:* Từ điều kiện $x > \log_9 73 > 1$ có:
$$\text{BPT }(2) \iff 0 < \log_3(9^x - 72) \le x \iff \begin{cases} x > \log_9 73 \\ 9^x - 72 \le 3^x \quad (4) \end{cases}$$
$\text{BPT }(4) \iff 9^x - 3^x - 72 \le 0 \iff (3^x - 9)(3^x + 8) \le 0$. Vì $3^x + 8 > 0$ ta được $3^x \le 9$. Vậy nghiệm của BPT $(2)$ là $\log_9 73 < x \le 2$.

*Cách 2:* Trước hết giải PT:
$$\log_x\left(\log_3(9^x - 72)\right) = 1 \qquad (3)$$
$$\iff \log_3(9^x - 72) = x \iff 9^x - 72 = 3^x.$$
Đặt $t = 3^x > 0$, PT này trở thành $t^2 - t - 72 = 0$. Với $t > 0$ có nghiệm $t = 9 \implies 3^x = 9 \implies x = 2$.

Xét dấu hàm số $f(x) = \log_x\left(\log_3(9^x - 72)\right) - 1$ ta thấy $f(x)$ xác định trên $(\log_9 73, +\infty)$ và $f(x) \le 0 \iff x \le 2$. Vậy nghiệm của BPT $(2)$ là $\log_9 73 < x \le 2$.

*Lưu ý:* Giả sử $f(x)$ nói trên là hàm số liên tục trong các khoảng mà nó xác định, nếu việc giải BPT $f(x) > 0$ phức tạp thì ta có thể làm như sau:
- Giải PT $f(x) = 0$.
- Lập bảng xét dấu của $f(x)$ rồi từ đó suy ra nghiệm của BPT $f(x) > 0$.

**Bài luyện tập 2:** *Giải bất phương trình:*
$$\frac{1}{\log_{\frac{1}{3}}\sqrt{2x^2 - 3x + 1}} > \frac{1}{\log_{\frac{1}{3}}(x + 1)}.$$

*Hướng dẫn:* Gọi vế trái, vế phải của BPT lần lượt là $f(x)$ và $g(x)$. Xét phương trình $f(x) = g(x)$. Tập xác định của PT này là $D = \left(-1, \dfrac{1}{2}\right) \cup (1, +\infty)$. PT trên tương đương với $\log_{\frac{1}{3}}\sqrt{2x^2 - 3x + 1} = \log_{\frac{1}{3}}(1 + x)$. Giải PT này ta được nghiệm $x = 0, x = 5$. Lập bảng xét dấu cho hàm số $h(x) = f(x) - g(x)$ trên miền $D$, ta thấy $h(x) > 0$ khi $0 < x < \dfrac{1}{2},\; 1 < x < \dfrac{3}{2},\; x > 5$ và đó là nghiệm của bài toán.

**3/ Giải hệ phương trình:**
$$\begin{cases} \sqrt[3]{x - y} = \sqrt{x - y} \qquad (1) \\ x + y = \sqrt{x + y + 2} \qquad (2) \end{cases}$$

**Giải.** Điều kiện: $\begin{cases} x - y \ge 0 \\ x + y + 2 \ge 0. \end{cases}$

$(1) \iff (x - y)^2 = (x - y)^3 \iff (x - y)^2(1 - x + y) = 0 \iff \begin{bmatrix} x - y = 0 \\ 1 - x + y = 0 \end{bmatrix} \quad (3)$

Đặt $t = \sqrt{x + y + 2} \ge 0 \implies x + y = t^2 - 2$. Thay vào phương trình $(2)$ ta được $t^2 - t - 2 = 0$. Với $t \ge 0$, PT này có nghiệm $t = 2 \implies x + y = 2\;(4)$.

Kết hợp $(3), (4)$ suy ra hệ đã cho có $2$ nghiệm $(x, y)$ là $(1, 1),\; \left(\dfrac{3}{2}, \dfrac{1}{2}\right)$.

---

**Câu III.** *Tính diện tích của hình phẳng giới hạn bởi các đường $y = \sqrt{4 - \dfrac{x^2}{4}}\;(1)$ và $y = \dfrac{x^2}{4\sqrt{2}}\;(2)$.*

**Giải.** Tập xác định của hàm số $(1)$ là $[-4, 4]$. Phương trình hoành độ giao điểm của đồ thị hàm số $(1)$ và $(2)$ có dạng:
$$\sqrt{4 - \frac{x^2}{4}} = \frac{x^2}{4\sqrt{2}} \iff x^4 + 8x^2 - 128 = 0 \iff (x^2 - 8)(x^2 + 16) = 0 \iff x^2 = 8 \iff x = \pm 2\sqrt{2}.$$
Trong $[-2\sqrt{2}, 2\sqrt{2}]$ dễ thấy $y_1 \ge y_2$ nên diện tích hình phẳng là:
$$S = \int_{-2\sqrt{2}}^{2\sqrt{2}} \sqrt{4 - \frac{x^2}{4}}\,dx - \int_{-2\sqrt{2}}^{2\sqrt{2}} \frac{x^2}{4\sqrt{2}}\,dx = I_1 - I_2.$$

- Tính $I_1 = \dfrac{1}{2}\displaystyle\int_{-2\sqrt{2}}^{2\sqrt{2}} \sqrt{16 - x^2}\,dx$. Đặt $x = 4\sin t$ với $t \in \left[-\dfrac{\pi}{2}; \dfrac{\pi}{2}\right]$; $x = -2\sqrt{2} \implies t = -\dfrac{\pi}{4}$; $x = 2\sqrt{2} \implies t = \dfrac{\pi}{4}$. Ta có $dx = 4\cos t\,dt$. Khi đó:
$$I_1 = \frac{1}{2}\int_{-\pi/4}^{\pi/4} 16\cos^2 t\,dt = 4\int_{-\pi/4}^{\pi/4} (1 + \cos 2t)\,dt = \left. 4\left(t + \frac{1}{2}\sin 2t\right) \right|_{-\pi/4}^{\pi/4} = 2\pi + 4.$$
- Tính $I_2 = \displaystyle\int_{-2\sqrt{2}}^{2\sqrt{2}} \frac{x^2}{4\sqrt{2}}\,dx = \left. \frac{x^3}{12\sqrt{2}} \right|_{-2\sqrt{2}}^{2\sqrt{2}} = \frac{8}{3}$.

Vậy $S = I_1 - I_2 = 2\pi + \dfrac{4}{3}$ (đvdt).

*Lưu ý:* Để tìm $\displaystyle\int_{x_1}^{x_2} f\!\left(x, \sqrt{a^2 - b^2x^2}\right)dx$ có thể đặt $bx = a\sin t$ với $t \in \left[-\dfrac{\pi}{2}, \dfrac{\pi}{2}\right]$.

**Bài luyện tập 3:** Tính $I = \displaystyle\int_0^1 \frac{x^2}{\sqrt{(4 - x^2)^3}}\,dx$. *(Hướng dẫn: Đặt $x = 2\sin t$).*

**Bài luyện tập 4:** Tính $\displaystyle\int_0^1 x^2\sqrt{4 - 3x^2}\,dx$. *(Hướng dẫn: Đặt $\sqrt{3}x = 2\sin t$).*

---

**Câu V** *(chỉ dành cho thí sinh thi đại học).* *Cho đa giác đều $A_1A_2\dots A_{2n}$ ($n \ge 2$, $n$ nguyên) nội tiếp đường tròn $(O)$. Biết rằng số tam giác có các đỉnh là $3$ trong $2n$ điểm $A_1, A_2, \dots, A_{2n}$ nhiều gấp $20$ lần số hình chữ nhật có các đỉnh là $4$ trong $2n$ điểm $A_1, A_2, \dots, A_{2n}$, tìm $n$.*

**Giải.** Vì trong các đỉnh $A_1, A_2, \dots, A_{2n}$, $3$ đỉnh bất kì xác định một tam giác nên số tam giác tạo thành là $C_{2n}^3$.

Mỗi hình chữ nhật có tâm đối xứng $O$ nên nó được xác định duy nhất bởi hai đường chéo trong $n$ đường chéo $A_iA_{n+i}$ ($i = 1, 2, \dots, n$), do đó số hình chữ nhật là $C_n^2$.

Theo giả thiết, ta có phương trình:
$$C_{2n}^3 = 20 \cdot C_n^2 \iff \frac{2n(2n - 1)(2n - 2)}{6} = \frac{20n(n - 1)}{2}.$$
Vì $n(n - 1) \ne 0$ nên ta được $2n - 1 = 15 \iff n = 8$.

*Lưu ý:* Cách tính số các hình chữ nhật khác cách tính số các tam giác. Nói chung để tính được số cách lập nhóm nào đó các phần tử, ta cần phân tích, khai thác đúng tính chất của các phần tử của nhóm đó.

**Bài luyện tập 5:** *Tính số giao điểm (khác đỉnh) của các đường chéo của đa giác lồi $n$ đỉnh nếu bất kì $3$ đường chéo nào cũng không có điểm chung (ngoài đỉnh).*

*Hướng dẫn:* Mỗi giao điểm của $2$ đường chéo được xác định bởi một tứ giác lồi. **Đáp số:** $C_n^4$.
