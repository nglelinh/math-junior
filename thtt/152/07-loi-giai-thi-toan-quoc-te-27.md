---
layout: thtt_article
title: "Lời giải các bài thi Toán quốc tế lần thứ 27"
slug: "07-loi-giai-thi-toan-quoc-te-27"
section: "Các kỳ thi toán"
author: "Nguyễn Văn Mậu"
issue: 152
month: "11–12"
year: 1986
magazine_pages: "13–16"
lang: vi
permalink: /thtt/152/07-loi-giai-thi-toan-quoc-te-27/
---

## Bài 1 (CHLB Đức)

**Đề bài.** $d$ là một số nguyên dương khác $2, 5, 13$. Chứng minh rằng trong tập hợp $\{2, 5, 13, d\}$ có thể tìm được hai số phân biệt $a$ và $b$ sao cho $ab - 1$ không phải là bình phương của một số nguyên.

*Cách giải 1 (của Nguyễn Hùng Sơn).*

Giả sử $\forall d \in \mathbb{N}$ khác $2, 5, 13$ ta đều có: $13d - 1 = a^2$; $5d - 1 = b^2$; $2d - 1 = c^2$ ($a, b, c \in \mathbb{N}$). Khi đó $c$ lẻ, $c = 2c_1 + 1 \implies c^2 = 4c_1(c_1 + 1) + 1$ và $a^2 - b^2 = 8d = 4(c^2 + 1) = 8[2c_1(c_1 + 1) + 1]$. Vậy $a^2 - b^2 \vdots 8$, $a^2 - b^2$ không chia hết cho $16$ và $a, b$ cùng tính chẵn lẻ.

1. Xét $a, b$ cùng chẵn: $a = 2a_1$, $b = 2b_1$ thì $a^2 - b^2 = 4(a_1^2 - b_1^2)$. Nếu $a_1, b_1$ không cùng chẵn lẻ thì $a^2 - b^2$ không chia hết cho $8$; nếu $a_1, b_1$ cùng chẵn hoặc cùng lẻ thì $a_1^2 - b_1^2 \vdots 4$ nên $a^2 - b^2 \vdots 16$. Vậy cả hai trường hợp đều mâu thuẫn.
2. Xét $a, b$ cùng lẻ. Nếu $d = 2d_1$ thì $c^2 = 4c_1(c_1 + 1) + 1 = 4d_1 - 1$ hay $4[c_1(c_1 + 1) - d_1] = -2$, mâu thuẫn vì vế trái chia hết cho $4$. Nếu $d = 2d_1 + 1$ thì $5d - 1 = 10d_1 + 4 = 2(5d_1 + 2) = b^2$, mâu thuẫn vì vế trái chẵn, vế phải lẻ.

*Cách giải 2 (Nguyễn Tuấn Trung).*

Giả sử $2d - 1 = m^2$; $5d - 1 = n^2$; $13d - 1 = p^2$ thì $4m^2 = 8d - 4$ và

$$p^2 - 4m^2 = (13d - 1) - (8d - 4) = (5d - 1) + 4 = n^2 + 4$$

hay $p^2 - n^2 = 4(m^2 + 1) \iff (p - n)(p + n) = 4(m^2 + 1)$ $(*)$.

Do $2d - 1 = m^2$ nên $m$ lẻ, $m = 2m_1 + 1$ nên vế phải của $(*)$ chia hết cho $8$ và không chia hết cho $16$. Vế trái của $(*)$ là tích 2 số chẵn (vì $(p + n) - (p - n) = 2n$ và vế phải chẵn) mà vế phải chia hết cho $8$ nên trong hai thừa số của vế trái phải có $1$ thừa số chia hết cho $4$, vậy thừa số còn lại chỉ chia hết cho $2$ mà không chia hết cho $4$. Vậy $(p + n) - (p - n) = 2n$ không chia hết cho $4$ hay $n$ không chia hết cho $2$? *(Cụ thể: $p + n \equiv 0 \pmod 4$ và $p - n \equiv 2 \pmod 4$, hoặc ngược lại, nên $2n = (p+n)-(p-n) \equiv 2 \pmod 4$, suy ra $n$ lẻ — tức $n$ không chia hết cho $2$, hay $n^2 + 1 = 5d \vdots 2$, suy ra $d \vdots 2$, do đó $2d = m^2 + 1 \equiv 0 \pmod 4$, mâu thuẫn vì $m^2 + 1$ không bao giờ chia hết cho $4$.)*

## Bài 2 (Trung Quốc)

**Đề bài.** Trong mặt phẳng, cho $\triangle A_1 A_2 A_3$ và điểm $P_0$. Đặt $A_s = A_{s-3}$ với mọi số nguyên $s \ge 4$. Người ta dựng dãy điểm $P_0, P_1, P_2, \dots$ sao cho $P_{k+1}$ là ảnh của điểm $P_k$ qua phép quay quanh điểm $A_{k+1}$ theo chiều kim đồng hồ với góc quay $120^\circ$, $k = 0, 1, 2, \dots$

Chứng minh rằng nếu $P_{1986} = P_0$ thì $\triangle A_1 A_2 A_3$ là đều.

*Lời giải (Phùng Hồ Hải).*

Tích của 2 phép quay $-120^\circ$ quanh 2 điểm $A, B$ là 1 phép quay $120^\circ$ quanh điểm $O$ là đỉnh của tam giác đều $ABO$ có chiều dương. Tích của 2 phép quay $120^\circ$ và $-120^\circ$ quanh hai điểm $O, C$ là một phép tịnh tiến theo véctơ $\vec{a}$ hợp với $\overrightarrow{OC}$ một góc $-30^\circ$ và có độ dài bằng $OC \cdot \sqrt{3}$. Vì vậy $P_3$ là ảnh của $P_0$ qua phép tịnh tiến với $(\vec{a}, \overrightarrow{OA_3}) = -30^\circ$; $|\vec{a}| = OA_3 \sqrt{3}$. Suy ra $\vec{a}$ không đổi với mọi $P_0$ và do đó $P_6$ là ảnh của $P_3$ qua phép tịnh tiến véctơ $\vec{a}$, nên $P_6$ là ảnh của $P_0$ qua 2 phép tịnh tiến $\vec{a}$. Vậy $P_{1986}$ là ảnh của $P_0$ qua $662$ lần tịnh tiến véctơ $\vec{a}$. Theo giả thiết $P_{1986} = P_0$ nên $|\vec{a}| = 0$, vậy $OA_3 = 0$, ta được $\triangle A_1 A_2 A_3$ đều.

*Nhận xét:* Các bạn Hà Anh Vũ, Nguyễn Phương Tuấn, Nguyễn Tuấn Trung và Nguyễn Hùng Sơn cũng có cách giải tương tự. Bài này còn có thể giải bằng cách dùng số phức như sau: để thuận tiện ta coi $A_1, A_2, A_3, A_4, A_5, \dots$ là dãy các điểm $A, B, C, A, B, \dots$ tương ứng và $P_0$ là gốc tọa độ. Sau $k$ bước, đặt $P_k = A_k + (A_k - P_{k-1})e^{\pi i/3}$ *(với $u = e^{\pi i/3}$, lưu ý $-e^{-2\pi i/3} = e^{\pi i/3}$)*, suy ra:

$$P_k = (1 + u)(A_k - u A_{k-1} + u^2 A_{k-2} - \dots + (-1)^{k-1} u^{k-1} A_1); \qquad u = e^{\pi i/3}.$$

Theo giả thiết $0 = P_0 = P_{1986} = (1 + u)(A_{1986} - u A_{1985} + \dots - u^{1985} A_1)$. Mà $A_1 = A_4 = A_7 = \dots$, nên:

$$0 = (1 - u^3 + u^6 - \dots - u^{1983})(A_3 - u A_2 + u^2 A_1) = 0$$

hay $662(A_3 - u A_2 + u^2 A_1) = 0$, nên $A_3 - A_1 = u(A_2 - A_3)$. Vậy $\triangle ABC$ là tam giác đều.

## Bài 3 (CHDC Đức)

**Đề bài.** Với mỗi đỉnh của một ngũ giác đều đã đặt ứng một số nguyên sao cho tổng của năm số nguyên đó là dương. Với ba đỉnh liên tiếp ứng các số $x, y, z$ mà $y < 0$ thì cho phép thực hiện phép toán sau: thay các số $x, y, z$ theo thứ tự bởi $x + y, -y, z + y$. Phép toán đó cứ được tiếp tục thực hiện khi một trong năm số nhận được vẫn còn là số âm.

Hỏi quá trình đó có buộc phải chấm dứt sau một số hữu hạn bước hay không?

*Lời giải 1.*

Gọi 5 số nguyên đó là $x_1, x_2, x_3, x_4, x_5$ và $x_1 + x_2 + x_3 + x_4 + x_5 = S > 0$. Giả sử

$$f(X) = f(x_1, x_2, x_3, x_4, x_5) = (x_2 - x_5)^2 + (x_3 - x_1)^2 + (x_4 - x_2)^2 + (x_5 - x_3)^2 + (x_1 - x_4)^2$$

thì $f(X) \ge 0$. Nếu $x_3 < 0$ thì theo giả thiết, thay véctơ $X = (x_1, x_2, x_3, x_4, x_5)$ bởi $Y = (x_1, x_2 + x_3, -x_3, x_4 + x_3, x_5)$ thì

$$f(Y) = (x_2 + x_3 - x_5)^2 + (-x_3 - x_1)^2 + (x_4 - x_2)^2 + (x_5 + x_3)^2 + (x_1 - x_3 - x_4)^2.$$

Ta được:

$$f(Y) - f(X) = 2x_3(x_1 + x_2 + x_3 + x_4 + x_5) = 2x_3 S \le -2.$$

Do vậy, giá trị của hàm $f(X)$ sau mỗi lần thực hiện phép toán đều giảm đi ít nhất $2$ đơn vị. Do vậy, quá trình đó buộc phải chấm dứt sau hữu hạn bước.

*Lời giải 2 (Hà Anh Vũ).*

Xây dựng hàm $f(X)$ như sau:

$$f(X) = x_1^2 + x_2^2 + x_3^2 + x_4^2 + x_5^2 + (x_1 + x_2)^2 + (x_2 + x_3)^2 + (x_3 + x_4)^2 + (x_4 + x_5)^2 + (x_5 + x_1)^2 \ge 0.$$

Nếu $x_2 < 0$ và $Y = (x_1 + x_2, -x_2, x_3 + x_2, x_4, x_5)$ thì

$$f(X) - f(Y) = -2x_2(x_1 + x_2 + x_3 + x_4 + x_5) \ge 2.$$

Ta được đpcm.

*Nhận xét:* Hầu hết các bạn trong đội tuyển đều định hướng đúng, tức là cần dựng một hàm không âm, bất biến (không thay đổi) khi hoán vị vòng quanh và sau đó chứng minh rằng $f(X) - f(Y) > 0$. Song tất cả đều chọn hàm bậc nhất chứa giá trị tuyệt đối nên việc ước lượng gặp khó khăn và đã không vượt qua được các khó khăn đó. Có một học sinh đoàn Mỹ cũng đi theo hướng này và đã giải quyết trọn vẹn, được ban tổ chức trao giải thưởng đặc biệt. Đó là bài học rất bổ ích đáng để mỗi chúng ta suy xét và tự rút ra kết luận xác đáng.

## Bài 4 (Aixơlen)

**Đề bài.** Giả sử $A$ và $B$ là hai đỉnh kề nhau của một $n$-giác đều ($n \ge 5$) với tâm $O$. Một tam giác $XYZ$ bằng $\triangle OAB$ lúc đầu trùng với $OAB$, sau đó chuyển động trong mặt phẳng của $n$-giác sao cho các điểm $Y$ và $Z$ luôn ở trên biên còn điểm $X$ luôn ở bên trong của hình đa giác đã cho. Hỏi điểm $X$ vạch nên hình gì khi điểm $Y$ cùng với điểm $Z$ chạy hết vòng dọc biên của đa giác?

*Lời giải (Nguyễn Phương Tuấn).*

Ta xét $Y \in AB$ suy ra $Z \in BC$.

Ta có $BYXZ$ là tứ giác nội tiếp nên

$$\widehat{XBZ} = \widehat{XYZ} = \widehat{OBC}.$$

Vậy $B, O, X$ thẳng hàng, do đó $X$ chạy trên đường thẳng qua $O, B$.

*Giới hạn:* Dễ thấy $X$ không thuộc nửa đường thẳng từ $O$ chứa $B$ (do $n \ge 5$). Vậy $X$ thuộc đoạn $[OX_0]$ với $X_0$ là vị trí của $X$ mà $XB$ lớn nhất, ứng với $BY = BZ$:

$$X_0 O = X_0 B - OB = OE - R,$$

$$OE = \frac{OB^2}{OH} = \frac{R}{\cos(\pi/n)}.$$

Vậy

$$X_0 O = R \frac{1 - \cos(\pi/n)}{\cos(\pi/n)}.$$

Khi cho $Y$ chạy trên các đoạn $BC, \dots$ ta cũng được quỹ tích là các đoạn $X_1 O, X_2 O, \dots$ tương ứng có độ dài bằng $R \dfrac{1 - \cos(\pi/n)}{\cos(\pi/n)}$ là phần kéo dài về phía $O$ của các đoạn $BO, CO, \dots$

*Nhận xét:* Đa số các bạn đều giải được bài này nhưng đều tính toán hình thức bằng phương pháp hình học mà không cho biểu thức cụ thể của $OX_n$. Vì vậy chỉ có Nguyễn Phương Tuấn và Nguyễn Tuấn Trung đạt điểm tối đa, số còn lại bị trừ điểm nặng.

## Bài 5 (Anh)

**Đề bài.** Tìm tất cả các hàm số $f(x)$ xác định trên tập các số thực không âm và lấy giá trị trong tập đó, sao cho:

1. $f[x f(y)] \cdot f(y) = f(x + y)$ với mọi $x, y$ không âm.
2. $f(2) = 0$.
3. $f(x) \neq 0$ với mọi $0 \le x < 2$.

*Lời giải 1.*

Thay $y = 2$ vào 1) ta được $f(x + 2) = 0 \;\; \forall x \ge 0$ hay $f(x) = 0$ khi $x \ge 2$. Giả sử $0 \le y < 2$, $x \ge 0$ thì:

- Vế phải của 1) bằng $0 \iff x + y \ge 2$ hay $x \ge 2 - y$ $(1)$.
- Vế trái của 1) bằng $0 \iff x f(y) \ge 2$ hay $\begin{cases} x \ge 2/f(y) \\ f(y) > 0. \end{cases}$ $(2)$

Kết hợp $(1)$ và $(2)$ tương đương $\iff 2/f(y) = 2 - y$ hay:

$$f(y) = \frac{2}{2 - y}, \quad 0 \le y < 2 \qquad \text{và} \qquad f(y) = 0 \text{ khi } y \ge 2.$$

Để kiểm tra hàm $f$ thỏa mãn 1) ta xét các trường hợp:

a) $x + y < 2$, $x f(y) < 2$. Khi đó $0 \le y < 2$; $f(y) = \dfrac{2}{2 - y}$ và $f(x f(y)) = \dfrac{2}{2 - x f(y)} = \dfrac{2}{2 - 2x/(2 - y)}$. Vậy

$$f(x f(y)) f(y) = \frac{2}{2 - 2x/(2 - y)} \cdot \frac{2}{2 - y} = \frac{2}{2 - x - y} = f(x + y).$$

b) $x + y \ge 2$; $x f(y) \ge 2$, khi đó cả 2 vế của 1) bằng $0$.

c) $x + y \ge 2$; $x f(y) < 2$, khi đó $y \ge 2$ và 2 vế của 1) bằng $0$. Thật vậy, nếu $0 \le y < 2$ thì $x f(y) = x \cdot \dfrac{2}{2 - y} < 2 \iff x + y < 2$, không xảy ra.

d) $x + y < 2$, $x f(y) \ge 2$ không xảy ra vì khi đó $f(y) \neq 0$, do vậy $0 \le y < 2$ và $x f(y) = x \cdot \dfrac{2}{2 - y} \ge 2 \iff x + y \ge 2$.

*Lời giải 2 (Hà Anh Vũ).*

Cho $y = 2$ ta được $f(x) = 0$; $x \ge 2$.

Xét $0 \le y < 2$. Lấy $x = 0$ ta được $f(0) = 1$.

Lấy $x = 2 - y$ thì $f[(2 - y) f(y)] f(y) = 0$.

Vậy $(2 - y) f(y) \ge 2$ hay $f(y) \ge \dfrac{2}{2 - y} > 1$ $(*)$ (với $y > 0$, và $\ge 1$ với $y \ge 0$).

Ta chứng minh $f(x)$ là hàm đồng biến trong $[0, 2)$. Giả sử $x > y$; $x, y \in [0, 2)$ thì $f(x) = f(y) f[(x - y) f(y)]$; vì $x < 2$ nên $f(x) > 0$, suy ra $0 < (x - y) f(y) < 2$, do đó $f[(x - y) f(y)] > 1$. Vậy $f(x) > f(y)$.

$\forall x, y \in [0, 2)$ mà $x + y < 2$ ta có:

$$f(x f(y)) f(y) = f(x + y)$$

mà $f(y) \ge 1$ nên $f(x f(y)) \le f(x + y)$ hay $x f(y) \le x + y$ (do $f$ đồng biến).

Vậy $f(y) \le \dfrac{x + y}{x} = 1 + \dfrac{y}{x} \;\; \forall x < 2 - y$.

Cho $x \to 2 - y - 0$ (với $y$ cố định) thì $f(y) \le 1 + \dfrac{y}{2 - y} = \dfrac{2}{2 - y}$. Kết hợp với $(*)$ ta được $f(y) = \dfrac{2}{2 - y}$, $0 \le y < 2$ và $f(y) = 0$ với $y \ge 2$.

Tiếp theo, thực hiện phép thử như trên.

*Nhận xét:* Hầu hết các bạn đều tìm được đáp số của bài toán, nhưng việc chứng minh rằng hàm đã cho thỏa mãn đầu bài thì không được kiểm tra một cách chi tiết.

## Bài 6 (CHDC Đức)

**Đề bài.** Giả sử $M$ là một tập hữu hạn những điểm nào đó có tọa độ nguyên trong một mặt phẳng tọa độ. Hỏi phải chăng luôn có thể tô màu mỗi điểm của tập $M$ bằng màu trắng hay màu đỏ sao cho với mọi đường thẳng $l$ song song với một trong các trục tọa độ, giá trị tuyệt đối của hiệu số giữa số các điểm trắng thuộc $l$ và số các điểm đỏ thuộc $l$ không lớn hơn $1$? Hãy lập luận cho câu trả lời đó.

*Lời giải.*

Trả lời: luôn có thể tô màu được.

Lấy một đường thẳng $l$ tùy ý song song với một trong các trục tọa độ và cắt tập $M$ theo thứ tự tại các điểm $P_1, P_2, \dots, P_k$ (thứ tự từ trái qua phải hoặc từ dưới lên trên). Nối $P_1$ với $P_2$, $P_3$ với $P_4$, ... Cũng làm như vậy đối với mọi đường thẳng $l$ khác. Ta được một họ các đoạn thẳng và mỗi điểm của $M$ đều thuộc không quá hai đoạn. Vì vậy ta được các đường gấp khúc không có đỉnh chung. Các đường gấp khúc đóng gồm số chẵn các đoạn. Ta có thể tô màu xen kẽ: đỏ, trắng, đỏ, trắng,... đối với mỗi đường gấp khúc. Các điểm rời rạc khác không thuộc đường gấp khúc nào thì tô màu tùy ý. Ta được một cách tô màu thỏa mãn điều kiện đầu bài vì các điểm nằm trên các đường song song với các trục tọa độ được nối với nhau với các đoạn mà các điểm đầu và cuối có màu khác nhau.

*Nhận xét:* Bài này cũng có thể giải bằng phương pháp quy nạp. Song thuật toán tô màu của quá trình quy nạp từ tập $M$ gồm $n$ điểm sang tập khác gồm $n + 1$ điểm phải được mô tả chi tiết và đặc biệt phải chỉ ra được rằng mọi trường hợp đều đã được xét hết. Vì không đưa ra được thuật toán cụ thể đó mà các bạn trong đội tuyển đều mắc chung một sai lầm: giải hình thức trên cơ sở hình thức.

Kết quả là: hầu hết đều đạt điểm tối thiểu hoặc gần tối thiểu.
