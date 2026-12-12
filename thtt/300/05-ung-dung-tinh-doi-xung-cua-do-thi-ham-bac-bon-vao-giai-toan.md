---
layout: thtt_article
title: "Ứng dụng tính đối xứng của đồ thị hàm bậc bốn vào giải toán"
slug: "05-ung-dung-tinh-doi-xung-cua-do-thi-ham-bac-bon-vao-giai-toan"
section: "Chuẩn bị thi vào đại học"
author: "Nguyễn Quang Minh – Đỗ Bá Chủ (GV THPT Đông Hưng Hà, Hưng Hà, Thái Bình)"
issue: 300
month: "06"
year: 2002
magazine_pages: "4–5, 13"
pages: "4–5, 13"
lang: vi
permalink: /thtt/300/05-ung-dung-tinh-doi-xung-cua-do-thi-ham-bac-bon-vao-giai-toan/
---

*LTS: Trên tạp chí THTT số 250 (4/1998) đã đăng bài "Một phương pháp giải một số phương trình bậc bốn" của tác giả Trần Xuân Bang (Quảng Bình). Gần đây chúng tôi nhận được bài viết với nội dung phong phú hơn. Xin giới thiệu cùng bạn đọc.*

Tìm trục đối xứng của đồ thị hàm bậc bốn là câu hỏi thường gặp trong các bài toán về hàm bậc bốn. Ngoài ra sử dụng tính chất này còn giải được nhiều bài toán lí thú khác về hàm bậc bốn.

## I. Xét hàm bậc bốn

$$y = ax^4 + bx^3 + cx^2 + dx + e \quad (a \ne 0) \qquad (1)$$

Gọi $f(x)$ là vế phải của $(1)$. Dễ thấy rằng: đồ thị $(C)$ của hàm số bậc bốn $y = f(x)$ nhận trục tung làm trục đối xứng khi và chỉ khi $f(x)$ là một hàm chẵn ($b = d = 0$). Ta tìm điều kiện để hàm số bậc bốn trên nhận đường thẳng $x = \alpha$ làm trục đối xứng.

**Mệnh đề 1:** *Đồ thị $(C)$ của hàm số bậc bốn $y = f(x)$ nhận đường thẳng $x = \alpha$ làm trục đối xứng khi và chỉ khi*
$$\begin{cases} f'(\alpha) = 0 \\ f'''(\alpha) = 0. \end{cases} \qquad (*)$$

**Chứng minh:** Tịnh tiến hệ trục $Oxy$ sang hệ trục $TXY$ theo véctơ $\overrightarrow{OT}$, với $T(\alpha, 0)$. Công thức đổi trục là $\begin{cases} x = X + \alpha \\ y = Y. \end{cases}$

Hàm $y = f(x)$ trở thành:
$$\begin{aligned}
Y &= a(X + \alpha)^4 + b(X + \alpha)^3 + c(X + \alpha)^2 + d(X + \alpha) + e \\
&= aX^4 + (4a\alpha + b)X^3 + (6a\alpha^2 + 3b\alpha + c)X^2 + (4a\alpha^3 + 3b\alpha^2 + 2c\alpha + d)X + (a\alpha^4 + b\alpha^3 + c\alpha^2 + d\alpha + e).
\end{aligned}$$

Từ đó suy ra đồ thị hàm $Y = g(X)$ nhận đường thẳng $x = \alpha$ làm trục đối xứng khi và chỉ khi:
$$\begin{cases} 4a\alpha^3 + 3b\alpha^2 + 2c\alpha + d = 0 \\ 4a\alpha + b = 0 \end{cases} \quad (**) \iff \begin{cases} f'(\alpha) = 0 \\ f'''(\alpha) = 0 \end{cases} \quad (\text{đpcm}).$$

**Nhận xét.**
a) Từ $(**)$ ta thấy đồ thị hàm bậc bốn $y = f(x)$ nhận đường thẳng $x = \alpha$ làm trục đối xứng khi và chỉ khi:
$$8a^2 d - 4abc + b^3 = 0. \qquad (***)$$
b) Có thể chứng minh MĐ1 nhờ Bổ đề: Điều kiện cần và đủ để hàm $y = f(x)$ $(1)$ xác định trên $\mathbb{R}$ có trục đối xứng $x = \alpha$ là $f(x) = f(2\alpha - x)$.
c) Nếu có điều kiện $(***)$ thì hàm số bậc bốn đưa về được hàm số trùng phương bằng cách đặt ẩn phụ $t = x^2 + \dfrac{bx}{2a}$.

**Kết quả 1:** *Từ mệnh đề 1 ta suy ra cách giải một dạng phương trình (PT) bậc bốn $f(x) = 0$ thỏa mãn điều kiện $(***)$ như sau: Tìm nghiệm của hệ $(*)$, nếu hệ này có nghiệm $x = \alpha$, đặt $x = X + \alpha$ thì việc giải PT bậc bốn $f(x) = 0$ chuyển về việc giải PT trùng phương*
$$aX^4 + (6a\alpha^2 + 3b\alpha + c)X^2 + f(\alpha) = 0.$$
*Từ đó tính được nghiệm $x = X + \alpha$ của PT $f(x) = 0$.*

**Ví dụ 1.** *Giải phương trình $x^4 - 8x^3 + 16x^2 - 1 = 0$ $(2)$.*

**Lời giải.** Đặt $f(x) = x^4 - 8x^3 + 16x^2 - 1$. Xét hệ:
$$\begin{cases} f'(x) = 0 \\ f'''(x) = 0 \end{cases} \iff \begin{cases} 4x^3 - 24x^2 + 32x = 0 \\ 24x - 48 = 0. \end{cases}$$
Rõ ràng $x = 2$ là nghiệm của hệ, nghĩa là đồ thị hàm số $y = f(x)$ có trục đối xứng $x = 2$. Đặt $x = X + 2$, PT $(2)$ trở thành:
$$(X + 2)^4 - 8(X + 2)^3 + 16(X + 2)^2 - 1 = 0 \iff X^4 - 8X^2 + 15 = 0 \implies X_1 = -\sqrt{5}, \; X_2 = -\sqrt{3}, \; X_3 = \sqrt{3}, \; X_4 = \sqrt{5}.$$
Vậy PT $(2)$ có $4$ nghiệm là $x_1 = 2 - \sqrt{5}, \; x_2 = 2 - \sqrt{3}, \; x_3 = 2 + \sqrt{3}, \; x_4 = 2 + \sqrt{5}$.

**Ví dụ 2.** *Giải PT nghiệm thực $(x + a)^4 + (x + b)^4 = c$ $(3)$.*

Để giải bài toán này nhiều sách tham khảo đã nêu cách giải quyết như sau: Đặt $x = X - \left(\dfrac{a + b}{2}\right)$, thay vào $(3)$ được PT:
$$2X^4 + 3(a - b)^2 X^2 + 2\left(\frac{a - b}{2}\right)^4 - c = 0. \qquad (4)$$
Vì sao chọn được ẩn phụ như thế? Chúng ta có thể giải thích như sau: Đặt $f(x) = (x + a)^4 + (x + b)^4 - c$. Xét hệ:
$$\begin{cases} f'(x) = 0 \\ f'''(x) = 0 \end{cases} \iff \begin{cases} 4(x + a)^3 + 4(x + b)^3 = 0 \\ 24(x + a) + 24(x + b) = 0. \end{cases}$$
Hệ này có nghiệm $x = -\left(\dfrac{a + b}{2}\right)$, từ đó dẫn đến việc giải PT $(4)$.

## II. Ta xét thêm một tính chất đặc biệt của đồ thị hàm bậc bốn có trục đối xứng

**Mệnh đề 2.** *Nếu PT $ax^4 + bx^3 + cx^2 + dx + e = 0$ $(a \ne 0)$ $(5)$ có bốn nghiệm phân biệt lập thành một cấp số cộng thì đồ thị hàm số $y = f(x)$ có trục đối xứng, trong đó $f(x)$ là vế trái của $(5)$.*

**Chứng minh:** Giả sử PT $f(x) = 0$ có $4$ nghiệm $x_0, x_0 + \gamma, x_0 + 2\gamma, x_0 + 3\gamma$ ($\gamma \ne 0$) lập thành một cấp số cộng. Khi đó:
$$f(x) = a(x - x_0)(x - x_0 - \gamma)(x - x_0 - 2\gamma)(x - x_0 - 3\gamma).$$
Đặt $x = X + x_0 + \dfrac{3\gamma}{2}$ ta được:
$$f\!\left(X + x_0 + \frac{3\gamma}{2}\right) = a\left[X^2 - \left(\frac{3\gamma}{2}\right)^2\right]\left[X^2 - \left(\frac{\gamma}{2}\right)^2\right]$$
là hàm số chẵn đối với $X$ nên có trục đối xứng là $X = 0$. Suy ra đồ thị hàm số $y = f(x)$ có trục đối xứng là đường thẳng $x = x_0 + \dfrac{3\gamma}{2}$ (đpcm).

**Kết quả 2.** *Nếu PT bậc bốn có $4$ nghiệm phân biệt lập thành một cấp số cộng thì đồ thị hàm số bậc bốn có trục đối xứng. Nếu tìm được trục đối xứng $x = \alpha$ của đồ thị hàm số $y = f(x)$ thì bằng cách đặt $x = X + \alpha$ ta sẽ đưa PT bậc bốn về PT trùng phương $a_1 X^4 + b_1 X^2 + c_1 = 0$. Hơn nữa, PT này có $4$ nghiệm $X_0, X_0 + \gamma, X_0 + 2\gamma, X_0 + 3\gamma$ ($\gamma \ne 0$) lập thành một cấp số cộng $\iff$ PT $f(x) = 0$ có $4$ nghiệm phân biệt $x_1 = X_0 + \alpha, x_2 = X_0 + \alpha + \gamma, x_3 = X_0 + \alpha + 2\gamma, x_4 = X_0 + \alpha + 3\gamma$ cũng lập thành một cấp số cộng. Từ đó ta có thể giải được bài toán tìm điều kiện để PT bậc bốn có $4$ nghiệm phân biệt lập thành một cấp số cộng.*

**Ví dụ 3.** *Tìm $m$ để PT $x^4 - 4\sqrt{2}x^3 + (m + 1)x^2 + 12\sqrt{2}x + m^3 - 8 = 0$ $(6)$ có $4$ nghiệm phân biệt lập thành một cấp số cộng.*

**Lời giải.** Giả sử PT $(6)$ có $4$ nghiệm phân biệt lập thành một cấp số cộng, thì đồ thị hàm số $y = f(x)$ có trục đối xứng. Xét hệ PT:
$$\begin{cases} f'(x) = 0 \\ f'''(x) = 0 \end{cases} \iff \begin{cases} 4x^3 - 12\sqrt{2}x^2 + 2(m + 1)x + 12\sqrt{2} = 0 \\ 24x - 24\sqrt{2} = 0 \end{cases} \iff \begin{cases} x = \sqrt{2} \\ m = 1. \end{cases}$$
Suy ra đồ thị hàm số $y = f(x)$ có trục đối xứng là $x = \sqrt{2}$.

Với $m = 1$, PT $(6)$ có dạng $x^4 - 4\sqrt{2}x^3 + 2x^2 + 12\sqrt{2}x - 7 = 0$. Đặt $x = X + \sqrt{2}$, PT trên trở thành $X^4 - 10X^2 + 9 = 0 \iff X_1 = -3, X_2 = -1, X_3 = 1, X_4 = 3$. Bốn nghiệm này lập thành một cấp số cộng (công sai $\gamma = 2$). Do đó $4$ nghiệm của PT $(6)$ cũng lập thành một cấp số cộng $x_1 = -3 + \sqrt{2}, x_2 = -1 + \sqrt{2}, x_3 = 1 + \sqrt{2}, x_4 = 3 + \sqrt{2}$. Vậy $m = 1$ là giá trị cần tìm.

**Ví dụ 4.** *Với giá trị nào của $m$ thì đường thẳng $y = 2x + 3$ cắt đồ thị hàm số $y = x^4 + 4x^3 + (1 - 3m)x^2 - 2(3m + 2)x + m^2 - m$ tại $4$ điểm phân biệt sao cho các khoảng cách giữa hai điểm gần nhất đều bằng nhau.*

**Lời giải.** Yêu cầu bài toán tương đương với việc tìm $m$ để PT:
$$x^4 + 4x^3 + (1 - 3m)x^2 - 6(m + 1)x + m^2 - m - 3 = 0 \qquad (7)$$
có $4$ nghiệm phân biệt lập thành một cấp số cộng. Gọi vế trái của $(7)$ là $f(x)$. Xét hệ:
$$\begin{cases} f'(x) = 0 \\ f'''(x) = 0 \end{cases} \iff \begin{cases} x = -1 \\ \text{mọi } m \in \mathbb{R}. \end{cases}$$
Đặt $x = X - 1$, PT $(7)$ trở thành:
$$X^4 - (3m + 5)X^2 + (m + 1)^2 = 0. \qquad (8)$$
Đặt $t = X^2$ ($t \ge 0$), PT $(8)$ trở thành:
$$t^2 - (3m + 5)t + (m + 1)^2 = 0. \qquad (9)$$
PT $(8)$ có $4$ nghiệm phân biệt lập thành một cấp số cộng $-3X_0, -X_0, X_0, 3X_0$ (theo yêu cầu của đề bài) khi và chỉ khi PT $(9)$ có $2$ nghiệm dương phân biệt $t_1 < t_2$ và $t_2 = 9t_1$. Điều này tương đương với:
$$\begin{cases}
\Delta_t = (3m + 5)^2 - 4(m + 1)^2 > 0 \\
S = t_1 + t_2 = 10t_1 = 3m + 5 > 0 \\
P = t_1 t_2 = 9t_1^2 = (m + 1)^2 > 0
\end{cases} \iff \left[\begin{aligned} m &= 5 \\ m &= -\frac{25}{19}. \end{aligned}\right.$$
Thử lại ta thấy $m = 5$ và $m = -\dfrac{25}{19}$ là hai giá trị của $m$ cần tìm.

## Bài tập

Mời các bạn hãy sử dụng các kết quả 1 và 2 để giải các bài tập sau nhằm mục đích củng cố phần lí thuyết:

**Bài 1.** Giải các PT:
a) $9x^4 - 36x^3 + 17x^2 + 38x - 24 = 0$;
b) $(x - 3)^4 + (x - 5)^4 = 96$.

**Bài 2.** Với giá trị nào của $m$ thì đồ thị hàm số $y = x^4 + 4mx^3 - x^2 + 3(1 - 4m)x + 4$ cắt parabol $y = x^2 + 3x + 4$ tại $4$ điểm $A, B, C, D$ sao cho $AB = BC = CD$.

**Bài 3.** Tìm $m$ để đồ thị hàm số $y = x^4 + 2(m - 1)x^3 - (m + 1)x^2 + 2mx + 2m - 5$ cắt đồ thị hàm số $y = 2mx^3 - mx^2 + 2m - 5$ tại $4$ điểm phân biệt có hoành độ tương ứng lập thành một cấp số cộng.
