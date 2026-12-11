---
layout: thtt_article
title: "Toàn ánh, đơn ánh, song ánh với bài toán phương trình hàm chứa tham số"
slug: "05-toan-anh-don-anh-song-anh-voi-bai-toan-phuong-trinh-ham-chua-tham-so"
section: "Phương pháp giải toán"
author: "Nguyễn Văn Mến (GV THPT chuyên Nguyễn Tất Thành, Kon Tum)"
issue: 553
month: 7
year: 2023
magazine_pages: "16–23"
lang: vi
permalink: /thtt/553/05-toan-anh-don-anh-song-anh-voi-bai-toan-phuong-trinh-ham-chua-tham-so/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/553/photos/sec-phuong-phap.webp' | relative_url }}" alt="Chuyên mục Phương pháp giải toán">
</figure>

Phương trình hàm là một chủ đề khó và thường xuyên xuất hiện trong các kỳ thi chọn học sinh giỏi cấp Tỉnh, trong các kỳ thi cấp Khu vực và học sinh giỏi cấp Quốc gia môn toán. Ta xét một bài tập cụ thể như sau:

**Bài 1.** *Tìm tất cả các hàm số $f$ xác định trên $\mathbb{R}$ thỏa mãn điều kiện*
$$f(3x + f(y)) = 2x + f(x + y), \quad \forall x, y \in \mathbb{R}.$$

Với đẳng thức hoàn toàn xác định như trên, học sinh hoàn toàn có thể xác định được nghiệm hàm của bài tập bằng kỹ thuật "thế triệt tiêu" thích hợp là thay $x$ bởi $\frac{y - f(y)}{2}$. Tuy nhiên để khai thác sâu bài toán này, dưới góc độ của người giáo viên, có thể đặt ra câu hỏi *"Bài toán có thể giải bằng kỹ thuật tương tự hay không nếu ta thay đổi một số hệ số trong đẳng thức hàm?"* chẳng hạn, xét bài 2 sau:

**Bài 2.** *Tìm tất cả giá trị thực của số $a$ để tồn tại hàm số $f$ xác định trên $\mathbb{R}$ thỏa mãn điều kiện*
$$f(3x + f(y)) = 2x + af(x + y), \quad \forall x, y \in \mathbb{R}.$$

Khi đó, tất cả học sinh đều nhận ra được với $a = 1$ ta đã giải quyết được ở Bài 1. Với bài tập 2 này giáo viên cần hướng dẫn học sinh tìm các cách giải để trả lời cho các câu hỏi: *"Còn giá trị $a$ nào khác hay không để tồn tại nghiệm hàm thỏa mãn đẳng thức hàm?"*, *"Phải chăng mỗi giá trị của $a$ ta có thể xác định được một hàm số tương ứng với nó?"* hay *"Có bao nhiêu hàm số như vậy ứng với mỗi giá trị của $a$?"*, ... Trong bài viết này chúng tôi đưa ra một hướng giải phương trình hàm chứa tham số bằng cách sử dụng các tính chất của đơn ánh, toàn ánh và song ánh.

### I. Bài toán mở đầu về toàn ánh, đơn ánh, song ánh

#### 1. Bài toán 1
*Cho hàm số $f : \mathbb{R} \to \mathbb{R}$ thỏa mãn điều kiện*
$$f(A\cdot f(x) + B\cdot x + C) = D\cdot x + E, \quad \forall x \in \mathbb{R} \text{ với } D \neq 0.$$
*Chứng minh rằng $f$ là một toàn ánh.*

**Chứng minh.** Với mọi số thực $y$, do $D \neq 0$ nên tồn tại số thực $x = A\cdot f\!\left(\frac{y-E}{D}\right) + B\cdot\left(\frac{y-E}{D}\right) + C$.

Khi đó:
$$f(x) = f\!\left(A\cdot f\!\left(\frac{y-E}{D}\right) + B\cdot\left(\frac{y-E}{D}\right) + C\right) = D\cdot\left(\frac{y-E}{D}\right) + E = y.$$
Vậy $f$ là một toàn ánh.

#### 2. Bài toán 2
*Cho hàm số $f : \mathbb{R} \to \mathbb{R}$ thỏa mãn điều kiện*
$$f(A\cdot f(x) + B) = C\cdot f(x) + D\cdot x + E, \quad \forall x \in \mathbb{R} \text{ với } D \neq 0.$$
*Chứng minh rằng $f$ là một đơn ánh.*

**Chứng minh.** Với mọi số thực $x_1, x_2$ sao cho $f(x_1) = f(x_2)$. Khi đó:
$$C\cdot f(x_1) + D\cdot x_1 + E = f(A\cdot f(x_1) + B) = f(A\cdot f(x_2) + B) = C\cdot f(x_2) + D\cdot x_2 + E \Rightarrow D\cdot x_1 = D\cdot x_2.$$
Mà $D \neq 0$ nên $x_1 = x_2$ hay $f$ là một đơn ánh.

#### 3. Bài toán 3
*Cho hàm số $f : \mathbb{R} \to \mathbb{R}$ thỏa mãn điều kiện*
$$f(A\cdot f(x) + B) = C\cdot x + D, \quad \forall x \in \mathbb{R} \text{ với } C \neq 0.$$
*Chứng minh rằng $f$ là một song ánh.*

**Chứng minh.** Với mọi số thực $x_1, x_2$ sao cho $f(x_1) = f(x_2)$. Khi đó:
$$C\cdot x_1 + D = f(A\cdot f(x_1) + B) = f(A\cdot f(x_2) + B) = C\cdot x_2 + D \Rightarrow C\cdot x_1 = C\cdot x_2.$$
Mà $C \neq 0$ nên $x_1 = x_2$ hay $f$ là một đơn ánh.

Với mọi số thực $y$, do $C \neq 0$ nên tồn tại số thực $x = A\cdot f\!\left(\frac{y-D}{C}\right) + B$. Khi đó:
$$f(x) = f\!\left(A\cdot f\!\left(\frac{y-D}{C}\right) + B\right) = C\cdot\left(\frac{y-D}{C}\right) + D = y.$$
Suy ra $f$ là toàn ánh. Vậy $f$ là song ánh.

**Nhận xét.** Việc nhận dạng được các tính chất đơn ánh, toàn ánh và song ánh của hàm số là đặc biệt quan trọng trong việc giải bài toán phương trình hàm. Qua ba bài toán trên bạn đọc nhận thấy, nếu một vế của đẳng thức hàm có chứa biến tự do $x, y$ ở bên ngoài và vế còn lại không có thì thông thường $f$ là hàm số có tính đơn ánh hoặc toàn ánh.

### II. Sử dụng tính toàn ánh, đơn ánh, song ánh của ánh xạ giải bài toán phương trình hàm chứa tham số

#### 1. Sử dụng tính toàn ánh của ánh xạ giải bài toán phương trình hàm chứa tham số

Nếu $f$ là một toàn ánh ta thường sử dụng các kỹ thuật sau để giải bài toán phương trình hàm:
- Sử dụng tính chất toàn ánh để xác định hàm số nhận giá trị đặc biệt nào đó là tồn tại, tức là phương trình (ẩn $x$) $f(x) = y$ luôn có nghiệm.
- Biến đổi đẳng thức hàm để tạo ra $f(\varphi(f(x))) = \phi(f(x)) \Rightarrow f(x) = \phi(\varphi^{-1}(x))$ (trong đó $\varphi(x)$ là một song ánh). Đặc biệt, ta thường sử dụng kết quả:
$$f(a\cdot f(x) + b) = c\cdot f(x) + d, \quad \forall x \in \mathbb{R}, \; a \neq 0 \quad \text{suy ra } f(x) = c\cdot\frac{x - b}{a} + d, \quad \forall x \in \mathbb{R}.$$

**Thí dụ 1.** *Tìm tất cả giá trị thực của $a$ để tồn tại hàm số $f$ xác định trên $\mathbb{R}$ và thỏa mãn điều kiện*
$$f(3x + f(y)) = 2x + af(x+y), \quad \forall x, y \in \mathbb{R}. \quad (1.1)$$

**Lời giải.** Trong $(1.1)$ cho $y = -x$, ta có $f(3x + f(-x)) = 2x + af(0), \; \forall x \in \mathbb{R}$ nên theo Bài toán 1 ta có $f$ là một toàn ánh. Trong $(1.1)$ lại cho $x = 0$ suy ra $f(f(y)) = af(y), \; \forall y \in \mathbb{R}$, kết hợp với $f$ là một toàn ánh suy ra $f(x) = ax, \; \forall x \in \mathbb{R}$. Thử lại, ta thấy $3ax + a^2y = 2x + a^2x + a^2y, \; \forall x, y \in \mathbb{R}$ nên $a = 1$ hoặc $a = 2$.

Vậy với $a = 1$ tồn tại hàm số $f(x) = x, \; \forall x \in \mathbb{R}$; với $a = 2$ tồn tại hàm số $f(x) = 2x, \; \forall x \in \mathbb{R}$ thỏa mãn yêu cầu bài toán.

**Thí dụ 2.** *Tìm tất cả giá trị thực của $a$ để tồn tại duy nhất hàm số $f : \mathbb{R} \to \mathbb{R}$ thỏa mãn*
$$f(yf(x) + f(y)) = ay + yf(x) + f(xy), \quad \forall x, y \in \mathbb{R}. \quad (1.2)$$

**Lời giải.** Trong $(1.2)$ cho $x = 0$ ta có:
$$f(yf(0) + f(y)) = ay + yf(0) + f(0), \quad \forall y \in \mathbb{R}. \quad (1.2a)$$

Ta xét hai trường hợp:

**TH1:** $f(0) = -a$. Đẳng thức $(1.2a)$ được viết lại:
$$f(-ay + f(y)) = -a, \quad \forall y \in \mathbb{R}. \quad (1.2b)$$

Từ $(1.2b)$ cho $y = 0$ ta có $f(-a) = -a$.

Trong $(1.2)$ lại cho $x = -a$ và kết hợp $f(-a) = -a$ ta có:
$$f(-ay + f(y)) = f(-ay), \quad \forall x, y \in \mathbb{R}. \quad (1.2c)$$

Từ $(1.2b)$ và $(1.2c)$ suy ra $f(-ay) = -a, \; \forall y \in \mathbb{R}$.

Nếu $a \neq 0$ ta có $f(x) = -a, \; \forall x \in \mathbb{R}$. Thử lại, ta thấy hàm số này thỏa mãn bài toán.

Nếu $a = 0$ ta có $f(0) = 0$ và từ $(1.2b)$ ta cũng có $f(f(y)) = 0, \; \forall y \in \mathbb{R}$. Mặt khác, trong $(1.2)$ ta thay $x$ bởi $f(x)$ và vận dụng $f(f(y)) = 0, \; \forall y \in \mathbb{R}$ ta được:
$$f(f(x)\cdot y) = 0, \quad \forall x, y \in \mathbb{R}$$
nên $f(x) = 0, \; \forall x \in \mathbb{R}$ (vì nếu ngược lại có số thực $c$ sao cho $f(c) \neq 0$, ta cho $x = c; y = \frac{c}{f(c)}$ thì $0 = f\!\left(f(c)\cdot\frac{c}{f(c)}\right) = f(c)$ mâu thuẫn).

Tóm lại, trong trường hợp 1 với mọi giá trị của $a$ có duy nhất một hàm số thỏa mãn yêu cầu bài toán là $f(x) = -a, \; \forall x \in \mathbb{R}$.

**TH2:** $f(0) \neq -a$. Từ đẳng thức $(1.2a)$ kết hợp $f(0) \neq -a$ nên theo Bài toán 1 ta có $f$ là một toàn ánh. Khi đó với $y = 1$ đẳng thức $(1.2)$ được viết lại:
$$f(f(x) + f(1)) = a + f(x) + f(x) = 2f(x) + a, \quad \forall x \in \mathbb{R}.$$
Mà $f$ là một toàn ánh nên $f(x) = 2x + b, \; \forall x \in \mathbb{R}$ với $b = a - 2f(1)$. Thử lại, ta thấy:
$$4xy + 2by + 4y + 3b = 4xy + (a+b)y + b, \quad \forall x, y \in \mathbb{R}$$
nên $a = 4$ và $b = 0$.

Tóm lại, trong trường hợp 2 với $a = 4$ thì có duy nhất một hàm số thỏa mãn yêu cầu bài toán là $f(x) = 2x, \; \forall x \in \mathbb{R}$; với $a \neq 4$ không tồn tại hàm số thỏa mãn.

Mặt khác ta nhận thấy $f(x) = -a, \; \forall x \in \mathbb{R}$ là một nghiệm hàm của bài toán nên $a \neq 4$ là tất cả giá trị cần tìm của bài toán.

#### 2. Sử dụng tính đơn ánh của ánh xạ giải bài toán phương trình hàm chứa tham số

Khi $f$ là một đơn ánh ta thường sử dụng các kỹ thuật biến đổi tạo ra biểu thức $f(\varphi(x)) = f(\phi(x)) \Rightarrow \varphi(x) = \phi(x)$ để giải bài toán phương trình hàm.

**Thí dụ 3.** *Tìm tất cả giá trị của $a, b$ để tồn tại hàm số $f : \mathbb{R} \to \mathbb{R}$ thỏa mãn điều kiện:*
$$f(xf(y) + a) + f(xy) = 2xy + b, \quad \forall x, y \in \mathbb{R}. \quad (2.3)$$

**Lời giải.** Trong $(2.3)$ cho $x = 1$ ta được $f(f(y) + a) + f(y) = 2y + b, \; \forall y \in \mathbb{R}$, do đó theo Bài toán 2 ta có $f$ là một đơn ánh.

Mặt khác, trong $(2.3)$ khi hoán vị $x$ và $y$ ta được:
$$f(yf(x) + a) + f(yx) = 2yx + b, \quad \forall x, y \in \mathbb{R}. \quad (2.3a)$$

Từ $(2.3)$ và $(2.3a)$ ta được $f(xf(y) + a) = f(yf(x) + a), \; \forall x, y \in \mathbb{R}$, mà $f$ là một đơn ánh nên ta có:
$$xf(y) + a = yf(x) + a, \quad \forall x, y \in \mathbb{R} \quad \text{hay} \quad f(x) = f(1)\cdot x, \quad \forall x \in \mathbb{R}.$$

Thử lại, ta thấy $f^2(1)\cdot xy + a\cdot f(1) + f(1)\cdot xy = 2xy + b, \; \forall x, y \in \mathbb{R}$ cho nên:
$$\begin{cases} f(1) = 1 \\ a = b \end{cases} \quad \text{hoặc} \quad \begin{cases} f(1) = -2 \\ -2a = b. \end{cases}$$

Vậy với $a = b$ tồn tại hàm số $f(x) = x, \; \forall x \in \mathbb{R}$ hoặc với $-2a = b$ tồn tại hàm số $f(x) = -2x, \; \forall x \in \mathbb{R}$ thỏa mãn yêu cầu bài toán.

**Thí dụ 4.** *Tìm tất cả giá trị của tham số $a, b$ để tồn tại duy nhất hàm số $f : \mathbb{R} \to \mathbb{R}$ thỏa mãn*
$$f(f(x) + af(y)) = f(y) + 4x + b, \quad \forall x, y \in \mathbb{R}. \quad (2.4)$$

**Lời giải.** Trong $(2.4)$ cho $y = 0$, ta được:
$$f(f(x) + af(0)) = f(0) + 4x + b, \quad \forall x \in \mathbb{R}$$
nên theo Bài toán 2 ta có $f$ là một đơn ánh.

Trong $(2.4)$ lại cho $x = -\frac{b}{4}$, ta có $f\!\left(f\!\left(-\frac{b}{4}\right) + af(y)\right) = f(y), \; \forall y \in \mathbb{R}$, mà $f$ là một đơn ánh nên:
$$f\!\left(-\frac{b}{4}\right) + af(y) = y, \quad \forall y \in \mathbb{R}.$$

Do đó, ta nhận thấy $a \neq 0$ và $f(y) = \frac{1}{a}y + c, \; \forall y \in \mathbb{R}$ (với $c = -\frac{1}{a}\cdot f\!\left(-\frac{b}{4}\right)$).

Thử lại, ta thấy:
$$\frac{1}{a^2}x + \frac{1}{a}y + \frac{c}{a} + 2c = 4x + \frac{1}{a}y + c + b, \quad \forall x, y \in \mathbb{R}$$
nên $\begin{cases} a = -\dfrac{1}{2} \\ c = -b \end{cases}$ hoặc $\begin{cases} a = \dfrac{1}{2} \\ c = \dfrac{b}{3}. \end{cases}$

**Kết luận:**
- Với $a = \frac{1}{2}, b \in \mathbb{R}$, tồn tại duy nhất hàm số $f(x) = 2x + \frac{b}{3}, \; \forall x \in \mathbb{R}$.
- Với $a = -\frac{1}{2}, b \in \mathbb{R}$, tồn tại duy nhất hàm số $f(x) = -2x - b, \; \forall x \in \mathbb{R}$.

#### 3. Sử dụng tính song ánh của ánh xạ giải bài toán phương trình hàm chứa tham số

Nếu $f$ là một song ánh, để vận dụng tính chất này vào giải toán ta có thể chỉ sử dụng tính chất đơn ánh hoặc chỉ sử dụng tính chất toàn ánh của $f$ như trong mục II.1 và II.2 hoặc ta có thể kết hợp cả hai tính chất này một cách linh hoạt.

**Thí dụ 5.** *Tìm tất cả giá trị của $a$ để tồn tại hàm số $f : \mathbb{R} \to \mathbb{R}$ thỏa mãn điều kiện*
$$f(xf(y) + x) = xy + \frac{f(ax) + f(f(x))}{2}, \quad \forall x, y \in \mathbb{R}. \quad (3.5)$$

**Lời giải.** Trong đẳng thức $(3.5)$ cho $x = 1$ ta có:
$$f(f(y) + 1) = y + \frac{f(a) + f(f(1))}{2}, \quad \forall y \in \mathbb{R}$$
nên theo Bài toán 3 ta có $f$ là một song ánh.

Trong $(3.5)$ lại cho $x = 0$ suy ra: $f(0) = \frac{f(0) + f(f(0))}{2}$ hay $f(0) = f(f(0))$, mà $f$ là một đơn ánh nên suy ra $f(0) = 0$.

Vì $f$ là một toàn ánh nên tồn tại số $b$ sao cho $f(b) = a - 1$ và thực hiện thế $y = b$ vào đẳng thức $(3.5)$ ta có:
$$f(ax) = xb + \frac{f(ax) + f(f(x))}{2}, \quad \forall x \in \mathbb{R} \quad \text{hay} \quad f(f(x)) = f(ax) - 2bx, \quad \forall x \in \mathbb{R}.$$

Khi đó, đẳng thức $(3.5)$ được viết lại:
$$f(xf(y) + x) = xy + f(ax) - bx, \quad \forall x, y \in \mathbb{R}. \quad (3.5a)$$

Trong $(3.5a)$ cho $y = 0$ suy ra:
$$f(x) = f(ax) - bx, \quad \forall x \in \mathbb{R}. \quad (3.5b)$$

Mặt khác, $f$ là một toàn ánh nên tồn tại số $c$ sao cho $f(c) = -1$. Trong $(3.5a)$ cho $y = c$ vận dụng $f(0) = 0$ ta được:
$$0 = xc + f(ax) - bx, \quad \forall x \in \mathbb{R} \quad \text{hay} \quad f(ax) = (b - c)x, \quad \forall x \in \mathbb{R}.$$

Kết hợp với $(3.5b)$ suy ra $f(x) = -cx, \; \forall x \in \mathbb{R}$. Thử lại, ta thấy:
$$c^2 xy - cx = xy + \frac{-acx + c^2 x}{2}, \quad \forall x, y \in \mathbb{R}$$
nên $\begin{cases} c = 1 \\ a = 3 \end{cases}$ hoặc $\begin{cases} c = -1 \\ a = 1. \end{cases}$

Vậy với $a = 1$ tồn tại hàm số $f(x) = x, \; \forall x \in \mathbb{R}$ hoặc với $a = 3$ tồn tại hàm số $f(x) = -x, \; \forall x \in \mathbb{R}$ thỏa mãn yêu cầu bài toán.

**Thí dụ 6.** *Với hai số thực $a, b$, xét hàm số $f : \mathbb{R} \to \mathbb{R}$ thỏa mãn điều kiện*
$$f(xf(y) + x) = axy + f(bx), \quad \forall x, y \in \mathbb{R}. \quad (3.6)$$
*Tìm tất cả giá trị của $a$ và $b$ để tồn tại hàm số $f$ thỏa mãn bài toán.*

**Lời giải.** Rõ ràng ta nhận thấy với $a = 0$ tồn tại hàm số $f(x) = 0$ thỏa mãn yêu cầu bài toán. Do đó ta chỉ cần xét $a \neq 0$.

Trong $(3.6)$ cho $x = 1$ ta được $f(f(y) + 1) = ay + f(b), \; \forall y \in \mathbb{R}$ nên theo Bài toán 3 có $f$ là một song ánh.

Trong $(3.6)$ lại cho $x = 1$ và $y = 0$ ta được $f(f(0) + 1) = f(b)$, kết hợp với $f$ là một đơn ánh nên có $b = f(0) + 1$.

Bây giờ với mọi số thực $x$ khác $0$, ta thay $y$ bởi $\frac{f(0) - f(bx)}{ax}$ ta được:
$$f\!\left(x f\!\left(\frac{f(0) - f(bx)}{ax}\right) + x\right) = f(0)$$
suy ra: $x f\!\left(\frac{f(0) - f(bx)}{ax}\right) + x = 0$, tức là $f\!\left(\frac{f(0) - f(bx)}{ax}\right) = -1 = f(c)$ (do $f$ là toàn ánh nên tồn tại số $c$ thỏa mãn $f(c) = -1$). Từ đó:
$$f(bx) = f(0) - acx, \quad \forall x \neq 0. \quad (3.6a)$$

Mặt khác đẳng thức $(3.6a)$ vẫn đúng với $x = 0$ nên:
$$f(bx) = f(0) - acx, \quad \forall x \in \mathbb{R}. \quad (3.6b)$$

Đến đây, ta sẽ chứng minh hàm số $f$ luôn có dạng $f(x) = Ax + f(0)$ trong hai trường hợp $b = 0$ và $b \neq 0$.

**TH1:** $b \neq 0$. Rõ ràng từ $(3.6b)$ suy ra $f(x) = -\frac{ac}{b}x + f(0), \; \forall x \in \mathbb{R}$ hay $f$ có dạng $f(x) = Ax + f(0)$.

**TH2:** $b = 0$. Từ $(3.6b)$ suy ra $c = 0$ hay $f(0) = -1$. Đẳng thức $(3.6)$ được viết lại:
$$f(xf(y) + x) = axy - 1, \quad \forall x, y \in \mathbb{R}.$$
Vì $f$ là một toàn ánh nên tồn tại số $d$ sao cho $f(d) = 0$. Khi đó với $y = d$ ta được $f(x) = adx - 1, \; \forall x \in \mathbb{R}$ hay $f$ có dạng $f(x) = Ax + f(0)$. Do đó, khẳng định trên được chứng minh.

Thử lại, ta có: $A^2 xy + Axf(0) + Ax + f(0) = axy + Abx + f(0), \; \forall x, y \in \mathbb{R}$ nên:
$$\begin{cases} A^2 = a \\ A\cdot f(0) + A = Ab. \end{cases}$$

Do đó để tồn tại hàm số thỏa mãn yêu cầu bài toán thì $a > 0$.

**Kết luận.** Với $a = 0, b \in \mathbb{R}$ tồn tại hàm số $f(x) = 0, \; \forall x \in \mathbb{R}$ thỏa mãn yêu cầu bài toán. Với $a > 0, b \in \mathbb{R}$ tồn tại hàm số $f(x) = \sqrt{a}\,x + b - 1, \; \forall x \in \mathbb{R}$ hoặc $f(x) = -\sqrt{a}\,x + b - 1, \; \forall x \in \mathbb{R}$ thỏa mãn yêu cầu bài toán.

#### 4. Bài tập tổng hợp

**Bài 1.** *Có hay không số thực $a$ để tồn tại hàm số $f : \mathbb{R} \to \mathbb{R}$ thỏa mãn*
$$f(xf(y) + 2f(x)) = af(x) - xy, \quad \forall x, y \in \mathbb{R}? \quad (4.1)$$

**Hướng dẫn giải.** Giả sử tồn tại số $a$ và tồn tại hàm số thỏa mãn yêu cầu bài toán. Trong $(4.1)$ cho $x = 1$ ta có $f(f(y) + 2f(1)) = af(1) - y$ nên theo Bài toán 3 dễ thấy $f$ là một song ánh.

Vì $f$ là một song ánh nên tồn tại số $u$ sao cho $f(u) = 0$. Khi đó, trong $(4.1)$ với $x = y = u$ ta có $f(0) = -u^2$. Trong $(4.1)$ lại cho $x = u, y = 0$ thì:
$$f(-u^3) = 0 = f(u)$$
suy ra $-u^3 = u$ hay $u = 0$ hay $f(0) = 0$.

Khi đó, trong $(4.1)$ cho $y = 0$ ta được:
$$f(2f(x)) = af(x), \quad \forall x \in \mathbb{R}.$$
Mà $f$ là một toàn ánh nên $f(x) = \frac{a}{2}x, \; \forall x \in \mathbb{R}$. Thử lại, ta thấy $\frac{a^2}{4} = -1$ (vô nghiệm).

Vậy không tồn tại số thực $a$ để tồn tại hàm số thỏa mãn yêu cầu bài toán.

**Bài 2.** *Xác định tất cả các giá trị của $a$ để tồn tại hàm số $f : \mathbb{R} \to \mathbb{R}$ thỏa mãn điều kiện*
$$f(f(x) + y) = ax + f(f(y) - x), \quad \forall x, y \in \mathbb{R}. \quad (4.2)$$

**Hướng dẫn giải.** Ta thấy, nếu $a = 0$ thì tồn tại hàm số $f(x) \equiv 0$ thỏa mãn yêu cầu bài toán. Do đó ta chỉ cần xét $a \neq 0$.

Rõ ràng, ta thấy với $a \neq 0$ ta nhận thấy nếu $f$ là một đơn ánh thì bằng cách cho $x = 0$ vào trong $(4.2)$ ta được $f(f(0) + y) = f(f(y)), \; \forall y \in \mathbb{R}$ nên $f(y) = y + f(0), \; \forall y \in \mathbb{R}$. Vấn đề còn lại ta cần chứng minh $f$ là một đơn ánh.

Trước hết ta dễ nhận thấy $f$ là một toàn ánh. Thật vậy, trong $(4.2)$ thay $y$ bởi $-f(x)$ ta được:
$$f(0) = ax + f(f(-f(x)) - x), \quad \forall x \in \mathbb{R}$$
nên theo Bài toán 1 khẳng định $f$ là một toàn ánh. Bây giờ, giả sử tồn tại hai số $p, q$ sao cho $f(p) = f(q)$ ta có:
$$f(f(x) + p) = ax + f(f(p) - x) = ax + f(f(q) - x) = f(f(x) + q).$$
Mà $f$ là một toàn ánh nên:
$$f(x + p) = f(x + q), \quad \forall x \in \mathbb{R}. \quad (4.2a)$$

Mặt khác $(4.2)$ được viết lại:
$$ax = f(f(x) + y) - f(f(y) - x), \quad \forall x, y \in \mathbb{R}. \quad (4.2b)$$

Khi đó, vận dụng $(4.2b)$ lần lượt với $x = p$, $x = q$ và kết hợp $(4.2a)$ ta được:
$$\begin{aligned}
ap &= f(f(p) + y) - f(f(y) - p) \\
&= f(f(q) + y) - f(f(y) - (p + q) + q) \\
&= f(f(q) + y) - f(f(y) - (p + q) + p) \\
&= f(f(q) + y) - f(f(y) - q) = aq.
\end{aligned}$$

Do đó $p = q$, hay $f$ là một đơn ánh. Vậy theo nhận xét ban đầu ta thấy $f(x) = x + b, \; \forall x \in \mathbb{R}$. Thử lại, ta thấy $a = 2$.

Vậy với $a = 0$ hoặc $a = 2$ thì tồn tại hàm số $f$ thỏa mãn yêu cầu bài toán.

**Bài 3.** *Với hai số thực $a, b$, xét hàm số $f : \mathbb{R} \to \mathbb{R}$ thỏa mãn điều kiện*
$$f((a + x)f(y)) = yf(f(x) + b), \quad \forall x, y \in \mathbb{R}. \quad (4.3)$$
*Giải và biện luận theo $a$ và $b$ nghiệm hàm $f$ thỏa mãn bài toán.*

**Hướng dẫn giải.** Nhận thấy bài toán có dạng trong Bài toán 3 nên ý tưởng ta đi chứng minh tính đơn ánh hoặc toàn ánh của hàm số.

Nhận xét rằng nếu $f$ là đơn ánh thì bài toán trở nên dễ dàng. Thật vậy, nếu điều đó xảy ra, với mọi số thực $x$ ta cho $y = 1$ đẳng thức $(4.3)$ được viết lại: $f((a + x)f(1)) = f(f(x) + b), \; \forall x \in \mathbb{R}$.

Kết hợp với $f$ là một đơn ánh ta có:
$$(a + x)f(1) = f(x) + b, \quad \forall x \in \mathbb{R} \quad \text{hay} \quad f(x) = f(1)\cdot x + a\cdot f(1) - b, \quad \forall x \in \mathbb{R}.$$

Mặt khác với $x = 1$ suy ra $a\cdot f(1) - b = 0$ do đó ta có $f(x) = Ax, \; \forall x \in \mathbb{R}$. Thử lại, ta thấy $A^2(a + x)y = y(A^2 x + Ab), \; \forall x, y \in \mathbb{R}$ nên suy ra:
$$\left[\begin{array}{l} A = 0 \\ A\cdot a = b. \end{array}\right.$$

Vấn đề còn lại ta xét $f$ không phải là đơn ánh, tức là tồn tại hai số thực $x_1, x_2$, $x_1 \neq x_2$ sao cho $f(x_1) = f(x_2)$, ta đi chứng minh $f$ là hàm đồng nhất $0$. Đúng vậy, trong $(4.3)$ lần lượt thay $y$ bởi $x_1$ và $x_2$ ta được:
$$x_1 \cdot f(f(x) + b) = x_2 \cdot f(f(x) + b), \quad \forall x \in \mathbb{R}.$$

Do đó $f(f(x) + b) = 0, \; \forall x \in \mathbb{R}$ nên đẳng thức $(4.3)$ được viết lại:
$$f((a + x)f(y)) = 0, \quad \forall x, y \in \mathbb{R}. \quad (4.3a)$$

Rõ ràng chỉ có hàm số $f(x) = 0, \; \forall x \in \mathbb{R}$ thỏa mãn điều kiện $(4.3a)$ vì nếu ngược lại có $f(y_0) \neq 0$ ta có thể thay $x = \frac{y_0}{f(y_0)} - a$ và $y = y_0$ dẫn đến:
$$0 = f\!\left(\left(\frac{y_0}{f(y_0)}\right)f(y_0)\right) = f(y_0), \text{ mâu thuẫn.}$$

Quay lại Nhận xét của bài toán ta có thể kết luận:
- Với $\begin{cases} a = 0 \\ b \neq 0 \end{cases}$ hoặc $\begin{cases} a \neq 0 \\ b = 0 \end{cases}$ có duy nhất hàm số $f(x) = 0, \; \forall x \in \mathbb{R}$ thỏa mãn bài toán.
- Với $\begin{cases} a = 0 \\ b = 0 \end{cases}$ nghiệm hàm của bài toán có dạng $f(x) = Ax, \; \forall x \in \mathbb{R}$, với số thực $A$ tùy ý.
- Với $\begin{cases} a \neq 0 \\ b \neq 0 \end{cases}$ có đúng hai nghiệm hàm của bài toán là $f(x) = 0, \; \forall x \in \mathbb{R}$ và $f(x) = \frac{b}{a}x, \; \forall x \in \mathbb{R}$.

**Bài 4.** *Với hai số thực $a, b$, xét hàm số $f : \mathbb{R} \to \mathbb{R}$ thỏa mãn điều kiện*
$$f(x - y + af(x)) + f(x)f(y) = xy + b, \quad \forall x, y \in \mathbb{R}. \quad (4.4)$$
*Tìm tất cả giá trị của $a$ và $b$ để tồn tại duy nhất nghiệm hàm $f$ thỏa mãn bài toán.*

**Hướng dẫn giải.** Nhận thấy bài toán có $x, y$ tự do nằm ngoài $f$ đưa ra cho ta ý tưởng chứng minh tính đơn ánh, toàn ánh của hàm số. Mặt khác, ta thấy biểu thức $x - y + af(x)$ là biểu thức không đối xứng giữa hai biến $x$ và $y$ còn vế phải là biểu thức đối xứng giữa chúng nên khi hoán đổi vai trò của $x, y$ ta được đẳng thức:
$$f(x - y + af(x)) = f(y - x + af(y)).$$

Từ đó, nếu $f$ là đơn ánh ta có $x - y + af(x) = y - x + af(y), \; \forall x, y \in \mathbb{R}$. Đến đây, ta có thể dễ dàng xác định được hàm số $f$ thỏa mãn bài toán.

Ta bắt đầu đi chứng minh $f$ đơn ánh bằng việc giả sử ngược lại nếu có hai số $x_1, x_2$ với $x_1 \neq x_2$ sao cho $f(x_1) = f(x_2)$.

Trong $(4.4)$ lần lượt cho $x = y = x_1$ và $x = y = x_2$ suy ra $f(af(x_1)) + f^2(x_1) = x_1^2 + b$ và $f(af(x_2)) + f^2(x_2) = x_2^2 + b$ nên $x_1^2 + b = x_2^2 + b$. Do đó $x_1 = -x_2 \neq 0$. Mặt khác, trong $(4.4)$ thay $y = af(x)$ ta có:
$$f(x) + f(x)f(af(x)) = xaf(x) + b, \quad \forall x \in \mathbb{R}. \quad (4.4a)$$

Trong $(4.4a)$ thay $x$ lần lượt bởi $x_1$ và $x_2$ và so sánh hai vế của chúng ta được:
$$a x_2 f(x_2) = a x_1 f(x_1).$$

Do đó $f(x_1) = f(x_2) = 0$ hoặc $a = 0$. Ta đi chứng minh trong hai trường hợp này đều không có hàm số thỏa mãn bài toán. Thật vậy:

**TH1:** $a = 0$. Đẳng thức $(4.4)$ được viết lại:
$$f(x - y) + f(x)f(y) = xy + b, \quad \forall x, y \in \mathbb{R}. \quad (4.4b)$$

Trong $(4.4b)$ cho $y = 0$ ta có $f(x) + f(x)f(0) = b$ và vì hàm số hằng $f(x) = C$ không là nghiệm hàm của bài toán nên $f(0) = -1$ và $b = 0$.

Trong $(4.4b)$ lại cho $x = 0$ ta được $f(-y) + f(0)f(y) = b, \; \forall y \in \mathbb{R}$. Kết hợp với $f(0) = -1$ và $b = 0$ ta được $f(-y) = f(y), \; \forall y \in \mathbb{R}$ hay $f$ là hàm số chẵn. Trong $(4.4b)$ thay $y$ bởi $-y$ và kết hợp $f$ hàm số chẵn ta được:
$$f(x - y) - xy = f(x + y) + xy, \quad \forall x, y \in \mathbb{R}. \quad (4.4c)$$

Trong $(4.4c)$ thay $x, y$ bởi $\frac{x}{2}$ ta được $f(x) = -\frac{x^2}{2} - 1, \; \forall x \in \mathbb{R}$. Thử lại ta thấy hàm số này không thỏa mãn yêu cầu bài toán.

**TH2:** $f(x_1) = f(x_2) = 0$. Trong $(4.4)$ cho $x = x_1$ ta có:
$$f(x_1 - y) = x_1 y + b, \quad \forall y \in \mathbb{R}. \quad (4.4d)$$

Trong $(4.4d)$, nếu cho $y = 0$ suy ra $b = 0$, và nếu thay $y = x_1 - x_2$ suy ra $x_1(x_1 - x_2) = 0 \iff x_1 = 0$, mâu thuẫn. Do đó, đẳng thức $(4.4d)$ cũng không thể xảy ra.

Vậy điều giả sử là không đúng hay $f$ là một đơn ánh. Quay lại bài toán ta có được kết quả:
$$x - y + af(x) = y - x + af(y), \quad \forall x, y \in \mathbb{R}.$$

Rõ ràng với đẳng thức trên thì $a \neq 0$ và $f(x) = -\frac{2}{a}x + f(0), \; \forall x \in \mathbb{R}$. Thử lại, ta có $\begin{cases} a = 2 \\ b = 0 \end{cases}$ hoặc $\begin{cases} a = -2 \\ b = 0. \end{cases}$

**Kết luận:**
- Với $a = 2$ và $b = 0$ tồn tại duy nhất hàm số $f(x) = -x + 1, \; \forall x \in \mathbb{R}$.
- Với $a = -2$ và $b = 0$ tồn tại duy nhất hàm số $f(x) = x + 1, \; \forall x \in \mathbb{R}$.

#### 5. Bài tập tự luyện

1. Tìm tất cả giá trị của tham số $a$ để tồn tại hàm số $f : \mathbb{R} \to \mathbb{R}$ thỏa mãn điều kiện
$$f(xf(y) - 1) + f(xy) = axy - 1, \quad \forall x, y \in \mathbb{R}.$$

2. Tìm tất cả giá trị của tham số $a$ để tồn tại duy nhất hàm số $f$ xác định trên $\mathbb{R}$ và thỏa mãn điều kiện
$$f(y + f(x)f(y)) = f(y - x + a) + yf(x), \quad \forall x, y \in \mathbb{R}.$$

3. Với số thực $a$, cho hàm số $f : \mathbb{R} \to \mathbb{R}$ thỏa mãn điều kiện
$$f(xf(y) + x) + a = xy + f(f(x)), \quad \forall x, y \in \mathbb{R}.$$
Tìm tất cả giá trị của $a$ để tồn tại hàm số $f$ thỏa mãn bài toán.

4. Tìm tất cả các giá trị của $a$ để tồn tại duy nhất một hàm số $f$ xác định trên tập số thực $\mathbb{R}$ và thỏa mãn điều kiện
$$f(x + f(y)) = a + x + f(y) + xf(y), \quad \forall x, y \in \mathbb{R}.$$

5. Với số thực $a$ tùy ý. Cho hàm số $f : \mathbb{R} \to \mathbb{R}$ thỏa mãn điều kiện
$$f(xf(x) + f(x) + f(y)) = f^2(x) + 4y + a, \quad \forall x, y \in \mathbb{R}.$$
Giải và biện luận theo $a$ nghiệm hàm thỏa mãn đẳng thức đã cho.
