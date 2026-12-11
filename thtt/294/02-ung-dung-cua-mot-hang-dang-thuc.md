---
layout: thtt_article
title: "Ứng dụng của một hằng đẳng thức"
slug: "02-ung-dung-cua-mot-hang-dang-thuc"
section: "Dành cho Trung học cơ sở"
author: "Đoàn Quang Vụ (GV THCS Nam Giang, Nam Trực, Nam Định)"
issue: 294
month: "12"
year: 2001
magazine_pages: "2–3"
pages: "2–3"
lang: vi
permalink: /thtt/294/02-ung-dung-cua-mot-hang-dang-thuc/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/294/photos/banner-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho các bạn Trung học cơ sở">
</figure>

Chúng ta biết hằng đẳng thức quen thuộc:
$$a^3 + b^3 + c^3 - 3abc = (a + b + c)(a^2 + b^2 + c^2 - ab - ac - bc).$$

Vậy $a^3 + b^3 + c^3 = 3abc \iff a + b + c = 0$ hoặc $a = b = c$.

**Hệ quả:** Nếu $a + b + c = 0$ thì
$$a^3 + b^3 + c^3 = 3abc. \qquad (*)$$

Trên THTT số 272 (2/2000) đã nêu một số bài tập vận dụng hằng đẳng thức này trong bài *Một hằng đẳng thức đẹp*. Bài viết này xin nêu tiếp ứng dụng của hệ quả $(*)$ vào việc giải một số bài toán khác mà trong giả thiết có tổng ba số hạng bằng $0$ (hoặc phải làm xuất hiện giả thiết này), còn trong kết luận có mặt tổng các lũy thừa bậc 3 của mỗi số hạng ở giả thiết, hoặc tích của ba số hạng đó.

**Bài toán 1.** *Cho $xy + yz + zx = 0$ và $xyz \ne 0$, hãy tính $A = \dfrac{yz}{x^2} + \dfrac{zx}{y^2} + \dfrac{xy}{z^2}$.*

**Lời giải.** Từ giả thiết suy ra $\dfrac{1}{x} + \dfrac{1}{y} + \dfrac{1}{z} = 0$ nên theo $(*)$ ta có:
$$\frac{1}{x^3} + \frac{1}{y^3} + \frac{1}{z^3} = \frac{3}{xyz}.$$
Từ đó:
$$A = \frac{xyz}{x^3} + \frac{xyz}{y^3} + \frac{xyz}{z^3} = xyz\left(\frac{1}{x^3} + \frac{1}{y^3} + \frac{1}{z^3}\right) = 3.$$

**Bài toán 2.** *Giải phương trình $\sqrt[3]{x + 1} + \sqrt[3]{x + 2} + \sqrt[3]{x + 3} = 0$.*

**Lời giải.** Áp dụng $(*)$ có:
$$\begin{aligned}
&(x + 1) + (x + 2) + (x + 3) = 3\sqrt[3]{(x + 1)(x + 2)(x + 3)} \\
&\iff 3(x + 2) = 3\sqrt[3]{(x + 1)(x + 2)(x + 3)} \\
&\iff (x + 2)\left[(x + 2)^2 - (x + 1)(x + 3)\right] = 0 \\
&\iff x = -2.
\end{aligned}$$
Phương trình có nghiệm $x = -2$.

**Bài toán 3.** *Cho $x, y, z$ nguyên thỏa mãn điều kiện $x + y + z = (x - y)(y - z)(z - x)$. Chứng minh rằng $M = (x - y)^3 + (y - z)^3 + (z - x)^3$ chia hết cho $81$.*

**Lời giải.** Vì $(x - y) + (y - z) + (z - x) = 0$ nên theo $(*)$ ta có:
$$(x - y)^3 + (y - z)^3 + (z - x)^3 = 3(x - y)(y - z)(z - x).$$
Xét $3$ số dư của phép chia $x, y, z$ cho $3$:
a) Nếu cả $3$ số dư là khác nhau (là $0, 1, 2$) thì $(x + y + z) \vdots 3$ khi đó $(x - y)(y - z)(z - x)$ không chia hết cho $3$, trái với giả thiết.
b) Nếu có $2$ số dư bằng nhau thì $x + y + z$ không chia hết cho $3$ trong khi đó một trong ba hiệu $(x - y); (y - z); (z - x)$ chia hết cho $3$, trái với giả thiết.
c) Vậy chỉ còn trường hợp cả $3$ số $x, y, z$ đều có cùng số dư khi chia cho $3$.
Lúc đó $3(x - y)(y - z)(z - x) \vdots 3 \cdot 3 \cdot 3 \cdot 3$ nên $M$ chia hết cho $81$.

**Bài toán 4.** *Tìm nghiệm nguyên của hệ phương trình sau:*
$$(\text{I}) \begin{cases} x + 2y + 3z = 6 \\ (x - 1)^3 + (2y - 3)^3 + (3z - 2)^3 = 18. \end{cases}$$

**Lời giải.**
$$(\text{I}) \iff \begin{cases} (x - 1) + (2y - 3) + (3z - 2) = 0 \\ (x - 1)^3 + (2y - 3)^3 + (3z - 2)^3 = 18. \end{cases}$$
Áp dụng $(*)$ ta có hệ:
$$(\text{II}) \begin{cases} (x - 1) + (2y - 3) + (3z - 2) = 0 \\ (x - 1)(2y - 3)(3z - 2) = 6. \end{cases}$$
Vì $x, y, z$ nguyên nên $x - 1;\; 2y - 3;\; 3z - 2$ nguyên. Do đó mỗi số $(x - 1), (2y - 3), (3z - 2)$ đều là ước của $6$, nghĩa là thuộc tập hợp $\{\pm 1; \pm 2; \pm 3; \pm 6\}$. Từ đó để $z$ nguyên thì chỉ có thể $3z - 2 = 1$ hoặc $3z - 2 = -2$.

a) Với $3z - 2 = 1$ thay vào hệ $(\text{II})$ được hệ:
$$\begin{cases} (x - 1) + (2y - 3) = -1 \\ (x - 1)(2y - 3) = 6. \end{cases}$$
Vậy $(x - 1); (2y - 3)$ là nghiệm của phương trình $t^2 + t + 6 = 0$. Phương trình này vô nghiệm.

b) Với $3z - 2 = -2$ thay vào hệ $(\text{II})$ được hệ:
$$\begin{cases} (x - 1) + (2y - 3) = 2 \\ (x - 1)(2y - 3) = -3. \end{cases}$$
Vậy $x - 1;\; 2y - 3$ là nghiệm của phương trình $t^2 - 2t - 3 = 0$. Phương trình này có $2$ nghiệm $t_1 = -1;\; t_2 = 3$.
Kết hợp với phương trình $3z - 2 = -2$ suy ra hệ phương trình $(\text{I})$ có $2$ nghiệm nguyên $(x, y, z)$ là $(0, 3, 0);\; (4, 1, 0)$.

**Bài toán 5.** *Tìm công thức tính nhanh tổng sau theo số tự nhiên $k$:*
$$S = 1 \cdot 2 \cdot 3 + 3 \cdot 4 \cdot 7 + 7 \cdot 8 \cdot 15 + \dots + (2^k - 1)2^k(2^{k+1} - 1).$$

**Lời giải.** Vì $(2^k - 1) + 2^k + (1 - 2^{k+1}) = 0$ nên theo $(*)$ có:
$$(2^k - 1)^3 + (2^k)^3 - (2^{k+1} - 1)^3 = -3(2^k - 1)2^k(2^{k+1} - 1).$$
Từ đó:
$$\begin{aligned}
-3S &= (-3) \cdot 1 \cdot 2 \cdot 3 + (-3) \cdot 3 \cdot 4 \cdot 7 + (-3) \cdot 7 \cdot 8 \cdot 15 + \dots + (-3)(2^k - 1)2^k(2^{k+1} - 1) \\
&= (1 + 2^3 - 3^3) + (3^3 + 4^3 - 7^3) + (7^3 + 8^3 - 15^3) + \dots + \left[(2^k - 1)^3 + 2^{3k} - (2^{k+1} - 1)^3\right] \\
&= 1 + 2^3 + 4^3 + 8^3 + \dots + 2^{3k} - (2^{k+1} - 1)^3. \qquad (1)
\end{aligned}$$
Nhân (1) với $-8$:
$$24S = -8 - 2^3 \cdot 2^3 - 4^3 \cdot 2^3 - \dots - 2^{3k+3} + 8(2^{k+1} - 1)^3. \qquad (2)$$
*(Tức $24S = -2^3 - 4^3 - 8^3 - \dots - 2^{3k} - 2^{3k+3} + 8(2^{k+1} - 1)^3$.)*
Cộng theo từng vế (1) và (2) được:
$$21S = 1 - 2^{3k+3} + 7(2^{k+1} - 1)^3 \implies S = \frac{1 - 8^{k+1} + 7(2^{k+1} - 1)^3}{21}.$$

## Bài tập

Các bạn hãy tiếp tục khai thác những ứng dụng lí thú khác của hằng đẳng thức đẹp trên và hệ quả của nó, và bắt đầu bằng các bài tập dưới đây.

**Bài tập 1.** Giải phương trình $(ax + b)^3 + (bx + a)^3 = (a + b)^3(x + 1)^3$ với ẩn $x$ và $ab(a + b) \ne 0$.

**Bài tập 2.** Cho $a + b + c = 0$ ($a, b, c \ne 0$). Tính:
$$M = [ab(a - b) + bc(b - c) + ac(c - a)] \times \left[\frac{1}{ab(a - b)} + \frac{1}{bc(b - c)} + \frac{1}{ca(c - a)}\right].$$
