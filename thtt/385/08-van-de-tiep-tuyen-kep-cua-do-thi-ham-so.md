---
layout: thtt_article
title: "Vấn đề tiếp tuyến kép của đồ thị hàm số"
slug: "08-van-de-tiep-tuyen-kep-cua-do-thi-ham-so"
section: "Diễn đàn dạy học toán"
author: "Hoàng Văn Cường (GV THPT chuyên Hùng Vương, Phú Thọ)"
issue: 385
month: "07"
year: 2009
magazine_pages: "14–15, 30"
pages: "14–15, 30"
lang: vi
permalink: /thtt/385/08-van-de-tiep-tuyen-kep-cua-do-thi-ham-so/
---

Khi giải bài toán *"Từ một điểm $A(x_0;\, y_0)$ trên mặt phẳng tọa độ, ta có thể kẻ được bao nhiêu tiếp tuyến đến đồ thị hàm số $y = f(x)$ cho trước?"*, thông thường ta đưa về biện luận số nghiệm của hệ phương trình

$$\begin{cases} f(x) = g(x) \\ f'(x) = g'(x) \end{cases}$$

trong đó $y = g(x)$ là phương trình của đường thẳng nào đó đi qua $A$. Điều này hoàn toàn không đúng trong trường hợp tồn tại tiếp tuyến đi qua $A$ mà tiếp xúc với đồ thị tại ít nhất hai điểm phân biệt và giáo viên thường lúng túng khi học sinh thắc mắc về vấn đề này.

Bài viết này sẽ giúp các thầy cô giáo và các bạn học sinh hiểu đầy đủ hơn về vấn đề trên. Trước hết ta đưa ra định nghĩa sau đây.

> *Đường thẳng $(d)$ được gọi là **tiếp tuyến kép** của đồ thị hàm số $y = f(x)$ nếu đường thẳng $(d)$ tiếp xúc với đồ thị hàm số $y = f(x)$ tại nhiều hơn một tiếp điểm.*

**✪ Bài toán 1.** *Chứng minh rằng đồ thị của hàm số bậc ba không có tiếp tuyến kép, tức là hai tiếp tuyến của nó tại hai tiếp điểm khác nhau là hai đường thẳng khác nhau.*

**Chứng minh.** Cho hàm số bậc ba $f(x) = ax^3 + bx^2 + cx + d$ ($a \neq 0$). Giả sử đồ thị của nó có hai tiếp tuyến tại hai tiếp điểm ứng với các hoành độ $x_1, x_2$ ($x_1 < x_2$), mà hai tiếp tuyến đó trùng nhau.

Ta gọi tiếp tuyến đó là $(d)$, có phương trình là $y = kx + p$, khi đó $x_1, x_2$ là nghiệm của hệ phương trình

$$\begin{cases} ax^3 + bx^2 + cx + d = kx + p \\ 3ax^2 + 2bx + c = k \end{cases} \Leftrightarrow \begin{cases} ax^3 + bx^2 + (c - k)x + d - p = 0 \\ 3ax^2 + 2bx + c - k = 0. \end{cases} \qquad (1)$$

Đặt $P(x) = ax^3 + bx^2 + (c - k)x + d - p$ suy ra

$$P'(x) = 3ax^2 + 2bx + c - k. \qquad (2)$$

Từ $(1)$ và $(2)$ suy ra $x_1, x_2$ vừa là nghiệm của $P(x)$, vừa là nghiệm của $P'(x)$.

Theo Định lí Lagrange thì từ $P(x_1) = P(x_2) = 0$ suy ra $\exists x_0 \in (x_1;\, x_2)$ sao cho $P'(x_0) = 0$. Như vậy $P'(x)$ là một tam thức bậc hai mà có ba nghiệm phân biệt $x_1, x_0, x_2$, điều này vô lí. $\square$

**✪ Bài toán 2.** *Chứng minh rằng đồ thị của hàm số $f(x) = ax^4 + bx^2 + c$ ($a \neq 0$) có duy nhất một tiếp tuyến kép, đó là tiếp tuyến song song với trục hoành và tiếp xúc tại hai điểm cực trị của đồ thị hàm số.* *(Khi $ab < 0$).*

**Chứng minh.** Cho hàm số $f(x) = ax^4 + bx^2 + c$ ($a \neq 0$). Giả sử đồ thị $(C)$ của hàm số có hai tiếp tuyến tại hai tiếp điểm ứng với các hoành độ $x_1, x_2$ ($x_1 < x_2$), mà hai tiếp tuyến đó trùng nhau.

Gọi tiếp tuyến đó là $(d)$ có phương trình là $y = kx + p$, khi đó $x_1, x_2$ là nghiệm của hệ phương trình

$$\begin{cases} ax^4 + bx^2 + c = kx + p \\ 4ax^3 + 2bx = k. \end{cases}$$

Tức là ta có các đẳng thức sau:

$$\begin{cases} ax_1^4 + bx_1^2 + c = kx_1 + p & (1) \\ ax_2^4 + bx_2^2 + c = kx_2 + p & (2) \\ 4ax_1^3 + 2bx_1 = k & (3) \\ 4ax_2^3 + 2bx_2 = k. & (4) \end{cases}$$

Từ $(1)$ và $(2)$ suy ra

$$ax_1^4 + bx_1^2 - kx_1 = ax_2^4 + bx_2^2 - kx_2 \Leftrightarrow a(x_1 + x_2)(x_1^2 + x_2^2) + b(x_1 + x_2) = k. \qquad (5)$$

Từ $(3)$ và $(4)$ suy ra

$$4a(x_1^3 + x_2^3) + 2b(x_1 + x_2) = 2k \Leftrightarrow 2a(x_1 + x_2)(x_1^2 - x_1x_2 + x_2^2) + b(x_1 + x_2) = k. \qquad (6)$$

Từ $(5)$ và $(6)$ suy ra

$$(x_1 + x_2)(x_1^2 + x_2^2) = 2(x_1 + x_2)(x_1^2 - x_1x_2 + x_2^2) \Leftrightarrow (x_1 + x_2)(x_1 - x_2)^2 = 0 \Leftrightarrow x_1 = -x_2.$$

Kết hợp với $(3)$ và $(4)$ suy ra $k = -k \Leftrightarrow k = 0$, khi đó lại từ $(3), (4)$ suy ra $x_1, x_2$ là nghiệm của phương trình $f'(x) = 0$ nên $x_1, x_2$ là các điểm cực trị của hàm số. $\square$

**✪ Bài toán 3.** *Chứng minh rằng đồ thị hàm số $y = \dfrac{ax^2 + bx + c}{dx + e}$ (với $d \neq 0$ và đa thức $ax^2 + bx + c$ không chia hết cho đa thức $dx + e$) không có tiếp tuyến kép.*

**Chứng minh.** Có thể viết

$$y = Ax + B + \frac{C}{x - x_0} \quad \text{với } C \neq 0. \qquad (1)$$

Từ đây suy ra đồ thị của nó có tiệm cận xiên (hoặc tiệm cận ngang nếu $A = 0$) là đường thẳng $y = Ax + B$, tiệm cận đứng là đường thẳng $x = x_0$ và tâm đối xứng là $I(x_0;\, Ax_0 + B)$ $(2)$.

Giả sử hàm số $(1)$ có tiếp tuyến kép là đường thẳng $(d): y = kx + m$ và gọi $x_1, x_2$ lần lượt là hoành độ các tiếp điểm tương ứng ($x_1 < x_2$), khi đó $x_1, x_2$ là nghiệm của hệ phương trình

$$\begin{cases} Ax + B + \dfrac{C}{x - x_0} = kx + m \\ A - \dfrac{C}{(x - x_0)^2} = k. \end{cases}$$

Từ đó suy ra

$$A - \frac{C}{(x_1 - x_0)^2} = A - \frac{C}{(x_2 - x_0)^2} \Leftrightarrow x_1 - x_0 = x_0 - x_2 \; (*)\; (\text{do } x_1 < x_2), \quad \text{hay } \frac{x_1 + x_2}{2} = x_0. \qquad (3)$$

Từ $(1)$ ta lại có $y_1 = Ax_1 + B + \dfrac{C}{x_1 - x_0}$ và $y_2 = Ax_2 + B + \dfrac{C}{x_2 - x_0}$, kết hợp với $(*)$ ta được

$$y_1 + y_2 = Ax_1 + B + Ax_2 + B \Leftrightarrow y_1 + y_2 = A(x_1 + x_2) + 2B \Leftrightarrow \frac{y_1 + y_2}{2} = A\frac{x_1 + x_2}{2} + B = Ax_0 + B. \qquad (4)$$

Từ $(2), (3)$ và $(4)$, chứng tỏ các tiếp điểm $M_1(x_1;\, y_1)$ và $M_2(x_2;\, y_2)$ đối xứng nhau qua tâm đối xứng $I$ của đồ thị, từ đó tiếp tuyến $(d)$ đi qua $I$ $(**)$.

Bây giờ ta chứng minh đồ thị hàm số $(1)$ không có tiếp tuyến đi qua tâm đối xứng của nó. Thật vậy, xét điểm $A$ bất kì trên đồ thị hàm số $(1)$ có hoành độ $x = t$, khi đó phương trình tiếp tuyến của đồ thị tại $A$ là

$$y - \left(At + B + \frac{C}{t - x_0}\right) = \left(A - \frac{C}{(t - x_0)^2}\right)(x - t).$$

Nếu tiếp tuyến này đi qua $I(x_0;\, Ax_0 + B)$ thì

$$Ax_0 + B - \left(At + B + \frac{C}{t - x_0}\right) = \left(A - \frac{C}{(t - x_0)^2}\right)(x_0 - t) \Leftrightarrow \frac{2C}{t - x_0} = 0 \Leftrightarrow C = 0.$$

Điều này mâu thuẫn với $C \neq 0$. Vậy mọi tiếp tuyến của đồ thị hàm số $(1)$ đều không đi qua $I$ $(***)$. Từ $(**)$ và $(***)$ ta thấy mâu thuẫn. Vậy đồ thị hàm số $(1)$ không tồn tại tiếp tuyến kép. $\square$

**Chú ý.** Cách chứng minh trên cũng cho ta kết quả hàm số $y = \dfrac{ax + b}{cx + d}$ (với $ad - bc \neq 0$) không tồn tại tiếp tuyến kép.

**Thí dụ.** *(Tiếp trang 30)* *Cho hàm số $y = x^3 + x^2 - 3x + 1$. Tìm trên trục tung những điểm mà từ đó ta kẻ được:*
1. *Đúng một tiếp tuyến đến đồ thị của hàm số.*
2. *Đúng hai tiếp tuyến đến đồ thị của hàm số.*
3. *Đúng ba tiếp tuyến đến đồ thị của hàm số.*
4. *Ít nhất một tiếp tuyến đến cung của đồ thị hàm số ứng với $x \in [1;\, 3]$.*

**Lời giải.** Xét điểm $M(0;\, b)$ thuộc trục tung, khi đó đường thẳng $(d)$ đi qua $M$ có phương trình dạng $y = kx + b$. Đường thẳng này là tiếp tuyến của đồ thị hàm số $y = x^3 + x^2 - 3x + 1$ khi và chỉ khi hệ phương trình

$$\begin{cases} x^3 + x^2 - 3x + 1 = kx + b & (1) \\ 3x^2 + 2x - 3 = k & (2) \end{cases}$$

có nghiệm, và số nghiệm của hệ chính là số tiếp tuyến kẻ từ điểm $M(0;\, b)$.

Từ hệ thay $(2)$ vào $(1)$ ta được phương trình

$$x^3 + x^2 - 3x + 1 = (3x^2 + 2x - 3)x + b \Leftrightarrow -2x^3 - x^2 + 1 = b. \qquad (*)$$

Ta phải biện luận theo $b$ số nghiệm của phương trình $(*)$. Từ đồ thị các hàm số $y = -2x^3 - x^2 + 1$ và $y = b$ ta có kết luận như sau:

1. Nếu $b < \dfrac{26}{27}$ hoặc $b > 1$ thì phương trình $(*)$ có nghiệm duy nhất, do đó qua điểm $M(0;\, b)$ có thể kẻ được đúng một tiếp tuyến đến đồ thị hàm số $y = x^3 + x^2 - 3x + 1$.
2. Nếu $b = \dfrac{26}{27}$ hoặc $b = 1$ thì phương trình $(*)$ có hai nghiệm, do đó qua điểm $M(0;\, b)$ có thể kẻ được đúng hai tiếp tuyến đến đồ thị hàm số $y = x^3 + x^2 - 3x + 1$.
3. Nếu $\dfrac{26}{27} < b < 1$ thì phương trình $(*)$ có ba nghiệm, do đó qua điểm $M(0;\, b)$ có thể kẻ được đúng ba tiếp tuyến đến đồ thị hàm số $y = x^3 + x^2 - 3x + 1$.
4. Bài toán quy về tìm $b$ để phương trình $(*)$ có ít nhất một nghiệm trong đoạn $[1;\, 3]$. Ta thấy trong đoạn $[1;\, 3]$, hàm số $y = -2x^3 - x^2 + 1$ nghịch biến và đạt giá trị lớn nhất là $y(1) = -2$, đạt giá trị bé nhất là $y(3) = -62$. Từ đây ta có phương trình $-2x^3 - x^2 + 1 = b$ có nghiệm trong đoạn $[1;\, 3]$ khi và chỉ khi $-62 \le b \le -2$. Do đó với $-62 \le b \le -2$ thì qua điểm $M(0;\, b)$ có thể kẻ được ít nhất một tiếp tuyến đến cung của đồ thị hàm số $y = x^3 + x^2 - 3x + 1$ ứng với $x \in [1;\, 3]$.

---

### Thông báo tuyển biên tập viên *(tr. 30)*

Tòa soạn Tạp chí Toán học và Tuổi trẻ cần tuyển $1$ Biên tập viên: Nam, tuổi đời không quá $45$, Nữ tuổi đời không quá $40$ có bằng Thạc sĩ Toán trở lên, ưu tiên những người đã giảng dạy toán cho các lớp chuyên. Hồ sơ gửi trực tiếp về địa chỉ:

- Tòa soạn Tạp chí Toán học và Tuổi trẻ, 187B Phố Giảng Võ, Quận Đống Đa, Hà Nội
- ĐT: 04.35121607 — **THTT**
