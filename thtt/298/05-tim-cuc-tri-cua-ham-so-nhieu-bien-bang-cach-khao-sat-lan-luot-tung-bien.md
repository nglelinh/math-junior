---
layout: thtt_article
title: "Tìm cực trị của hàm số nhiều biến bằng cách khảo sát lần lượt từng biến"
slug: "05-tim-cuc-tri-cua-ham-so-nhieu-bien-bang-cach-khao-sat-lan-luot-tung-bien"
section: "Tìm hiểu sâu thêm toán học sơ cấp"
author: "Nguyễn Văn Thông (GV THPT chuyên Lê Quý Đôn, Đà Nẵng)"
issue: 298
month: "04"
year: 2002
magazine_pages: "7–8"
pages: "7–8"
lang: vi
permalink: /thtt/298/05-tim-cuc-tri-cua-ham-so-nhieu-bien-bang-cach-khao-sat-lan-luot-tung-bien/
---

Trong các cuộc thi chọn học sinh giỏi thường có bài toán tìm giá trị lớn nhất (GTLN) hay giá trị nhỏ nhất (GTNN) của hàm số nhiều biến phụ thuộc lẫn nhau. Ở đáp án thường sử dụng các bất đẳng thức để ước lượng giá trị hàm số rồi xác định giá trị của các biến khi các dấu đẳng thức xảy ra đồng thời.

Để tìm cực trị hàm số nhiều biến có thể dùng *phương pháp khảo sát lần lượt từng biến*, nghĩa là: tìm GTLN (hoặc GTNN) của hàm số với biến thứ nhất và các biến còn lại coi là tham số, rồi tìm GTLN (GTNN) của hàm số với biến thứ hai và ứng với giá trị đã xác định của biến thứ nhất mà các biến còn lại coi là tham số...

Để thấy rõ hiệu lực của phương pháp này ta thử áp dụng nó vào giải một số bài toán dạng này trong đề thi chọn học sinh giỏi toàn quốc một số năm gần đây.

**Bài toán 1.** *Xét hàm số $f(x, y) = (1 - x)(2 - y)(4x - 2y)$ trên miền $D = \{(x, y) \mid 0 \le x \le 1, 0 \le y \le 2\}$. Tìm giá trị nhỏ nhất của hàm số $f$ trên miền $D$.*

**Lời giải.** Biến đổi hàm số đã cho thành $f(x, y) = 2(1 - x)(2 - y)\big[(2 - y) - 2(1 - x)\big]$.
Đặt $v = 1 - x$ và $u = 2 - y$, ta chuyển về tìm GTNN của hàm số $F(u, v) = -2uv^2 + u^2 v$ trên miền $E = \{(u, v) \mid 0 \le u \le 2, 0 \le v \le 1\}$, nghĩa là
$$\min_E F(u, v) = \min_{0 \le u \le 2}\left[\min_{0 \le v \le 1}(-2uv^2 + u^2 v)\right].$$
Xét hàm $g(v) = -2uv^2 + u^2 v$ với $0 \le v \le 1$ và coi $u$ là tham số thỏa mãn $0 \le u \le 2$. Ta có $g'(v) = -4uv + u^2 = u(-4v + u)$. Ta thấy $g'(v) = 0$ khi $v_0 = \dfrac{u}{4}$ mà $0 \le \dfrac{u}{4} \le \dfrac{1}{2}$ và qua $v_0$ thì $g'(v)$ đổi dấu từ dương sang âm, suy ra
$$\min_{0 \le v \le 1} g(v) = \min\{g(0); g(1)\} = \min\{0; u^2 - 2u\} = u^2 - 2u \quad (\text{do } u^2 - 2u = u(u - 2) \le 0).$$
Vậy $\min_E F(u, v) = \min_{0 \le u \le 2}(u^2 - 2u) = -1$ khi $u = 1, v = 1$.
Từ đó $\min_D f(x, y) = 2\min_E F(u, v) = -2$ khi $x = 0, y = 1$.

**Bài toán 2.** *Xét các số thực dương $a, b, c$ thỏa mãn điều kiện $abc + a + c = b$. Tìm giá trị lớn nhất của biểu thức*
$$P = \frac{2}{a^2 + 1} - \frac{2}{b^2 + 1} + \frac{3}{c^2 + 1}.$$
*(Đề thi HS giỏi THPT toàn quốc bảng A – 1999)*

**Lời giải.** Biến đổi giả thiết thành $a + c = b(1 - ac) > 0 \implies a < \dfrac{1}{c}$ và $b = \dfrac{a + c}{1 - ac}$ $(1)$.
Thay $(1)$ vào biểu thức $P$ và biến đổi được:
$$P = \frac{2}{a^2 + 1} + \frac{3}{c^2 + 1} + \frac{2(a + c)^2}{(1 + a^2)(1 + c^2)} - 2. \qquad (2)$$
Xét hàm số $f(x) = \dfrac{1}{x^2 + 1} + \dfrac{(x + c)^2}{(1 + x^2)(1 + c^2)}$ với $0 < x < \dfrac{1}{c}$ và coi $c$ là tham số ($c > 0$).
Ta có $f'(x) = \dfrac{-2c(x^2 + 2cx - 1)}{(1 + x^2)^2(1 + c^2)}$.
Trên $\left(0; \dfrac{1}{c}\right)$ thì $f'(x) = 0$ có nghiệm duy nhất là $x_0 = -c + \sqrt{c^2 + 1}$ $(3)$ với $0 < x_0 < \dfrac{1}{c}$. Qua $x_0$ thì $f'(x)$ đổi dấu từ dương sang âm nên $f(x)$ đạt cực đại tại $x_0 \implies f(x) \le f(x_0) = 1 + \dfrac{c}{\sqrt{c^2 + 1}}$. Từ đó theo $(2)$ có:
$$P = 2f(x) - 2 + \frac{3}{c^2 + 1} \le \frac{2c}{\sqrt{c^2 + 1}} + \frac{3}{c^2 + 1} = g(c).$$
Xét hàm số $g(c)$ với $c > 0$. Ta có
$$g'(c) = \frac{2(1 - 8c^2)}{(c^2 + 1)^2\left(3c + \sqrt{c^2 + 1}\right)}.$$
Với $c > 0$ thì $g'(c) = 0$ tại $c_0 = \dfrac{1}{\sqrt{8}}$ và qua $c_0$ thì $g'(c)$ đổi dấu từ dương sang âm nên $g(c_0)$ là giá trị cực đại, suy ra $P \le g\!\left(\dfrac{1}{\sqrt{8}}\right) = \dfrac{10}{3}$. Giá trị $P = \dfrac{10}{3}$ đạt được khi $c = \dfrac{1}{\sqrt{8}}$, $a = \dfrac{\sqrt{2}}{2}$ và $b = \sqrt{2}$ theo $(1), (3)$.

**Bài toán 3.** *Xét các số thực dương $x, y, z$ thỏa mãn hệ điều kiện sau:*
$$\begin{cases} \dfrac{2}{5} \le z \le \min\{x, y\} & (1) \\ xz \ge \dfrac{4}{15} & (2) \\ yz \ge \dfrac{1}{5}. & (3) \end{cases}$$
*Hãy tìm giá trị lớn nhất của biểu thức $P(x, y, z) = \dfrac{1}{x} + \dfrac{2}{y} + \dfrac{3}{z}$.*
*(Đề thi HS giỏi THPT toàn quốc bảng B – 2001)*

**Lời giải.** Từ điều kiện $(1)$ và $(2)$ suy ra $x \ge \max\left\{z, \dfrac{4}{15z}\right\}$ $(4)$.

a) Xét hàm số $f(x) = \dfrac{1}{x} + \dfrac{1}{z}$ với $x > 0$ và tham số $z \ge \dfrac{2}{5}$. Xảy ra $2$ trường hợp:
- Nếu $z \ge \dfrac{2}{\sqrt{15}}$ thì $x \ge z \ge \dfrac{4}{15z}$ theo $(4)$ nên $f(x) \le \dfrac{1}{z} + \dfrac{1}{z} = \dfrac{2}{z} \le \sqrt{15}$ $(5)$.
- Nếu $\dfrac{2}{5} \le z \le \dfrac{2}{\sqrt{15}}$ theo $(1)$ thì $x \ge \dfrac{4}{15z} \ge z$ theo $(4)$ nên $f(x) \le \dfrac{15z}{4} + \dfrac{1}{z} = g(z)$.
Xét hàm số $g(z)$ với $\dfrac{2}{5} \le z \le \dfrac{2}{\sqrt{15}}$. Ta có $g'(z) = \dfrac{15}{4} - \dfrac{1}{z^2} < 0$ khi $z < \dfrac{2}{\sqrt{15}}$. Từ đó $g(z)$ là hàm giảm và $f(x) \le g(z) \le g\!\left(\dfrac{2}{5}\right) = 4$ $(6)$.

So sánh $(5)$ và $(6)$ rút ra $\dfrac{1}{x} + \dfrac{1}{z} \le 4$, đồng thời $\dfrac{1}{x} + \dfrac{1}{z} = 4$ khi $x = \dfrac{2}{3}, z = \dfrac{2}{5}$ $(7)$.

b) Xét hàm số $h(y) = \dfrac{1}{y} + \dfrac{1}{z}$ với tham số $z \ge \dfrac{2}{5}$. Từ điều kiện $(1)$ và $(3)$ suy ra $y \ge \max\left\{z, \dfrac{1}{5z}\right\}$ $(8)$.
Lập luận như câu (a) ta được:
- Nếu $z \ge \dfrac{1}{\sqrt{5}}$ thì $h(y) \le 2\sqrt{5}$ $(9)$.
- Nếu $\dfrac{2}{5} \le z \le \dfrac{1}{\sqrt{5}}$ thì $h(y) \le \dfrac{9}{2}$ $(10)$.

So sánh $(9)$ và $(10)$ rút ra $\dfrac{1}{y} + \dfrac{1}{z} \le \dfrac{9}{2}$, đồng thời $\dfrac{1}{y} + \dfrac{1}{z} = \dfrac{9}{2}$ khi $z = \dfrac{2}{5}, y = \dfrac{1}{2}$.

Từ các kết quả của (a) và (b) ta có:
$$P(x, y, z) = \left(\frac{1}{x} + \frac{1}{z}\right) + 2\left(\frac{1}{y} + \frac{1}{z}\right) \le 4 + 2 \cdot \frac{9}{2} = 13.$$
Dấu đẳng thức xảy ra khi và chỉ khi $x = \dfrac{2}{3}, y = \dfrac{1}{2}, z = \dfrac{2}{5}$, suy ra $\max P(x, y, z) = 13$.

*(Kì sau đăng tiếp)*
