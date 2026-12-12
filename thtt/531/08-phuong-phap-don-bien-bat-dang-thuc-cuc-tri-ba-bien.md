---
layout: thtt_article
title: "Cách tiếp cận phương pháp dồn biến để chứng minh bất đẳng thức và tìm giá trị lớn nhất, giá trị nhỏ nhất của biểu thức ba biến"
slug: "08-phuong-phap-don-bien-bat-dang-thuc-cuc-tri-ba-bien"
section: "Phương pháp giải toán"
author: "Hoàng Ngọc Hùng"
issue: 531
month: 9
year: 2021
magazine_pages: "33–42"
pages: "33–42"
lang: vi
permalink: /thtt/531/08-phuong-phap-don-bien-bat-dang-thuc-cuc-tri-ba-bien/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/531/photos/sec-phuong-phap.webp' | relative_url }}" alt="Chuyên mục Phương pháp giải toán">
</figure>

*HOÀNG NGỌC HÙNG (GV THPT Kỳ Anh, Hà Tĩnh)*

## 1. Đặt vấn đề

Trong dòng chảy của toán học, đặc biệt là toán học sơ cấp, bài toán *Bất đẳng thức (BĐT)* và bài toán *Tìm giá trị lớn nhất, giá trị nhỏ nhất (GTLN, GTNN)* của một biểu thức luôn tiềm ẩn những nét hay, sự độc đáo và hướng người yêu toán khát khao khám phá. Bài toán này thường xuyên xuất hiện trong các kỳ thi tuyển sinh đại học, các kỳ thi chọn học sinh giỏi Tỉnh, Quốc gia, Khu vực và Olympic Quốc tế.

Có rất nhiều phương pháp giải bài toán BĐT và tìm GTLN, GTNN của một biểu thức. Nhiều nhà toán học nổi tiếng đều có BĐT mang tên mình như: Cauchy, Bunyakovsky, Schwarz, Jensen, Nesbitt,... Trong quá trình công tác, giảng dạy và bồi dưỡng học sinh giỏi, ôn thi tốt nghiệp THPT, tôi thường xuyên hướng đến những lời giải mang tính tự nhiên và có tính giải thuật. Phương pháp dồn biến là một trong những phương pháp đưa ra lời giải có tính giải thuật và rất tự nhiên để chứng minh một BĐT hoặc tìm GTLN, GTNN của biểu thức ba biến.

## 2. Cơ sở lý luận

### a) Điều kiện và phương pháp chuẩn hóa

**Định lý.** *Cho $H(x, y, z)$ là một đa thức đẳng cấp bậc $k$, nghĩa là $H(tx, ty, tz) = t^k H(x, y, z)$ và biểu thức $F(x, y, z)$ thỏa mãn $F(x, y, z) = F(\lambda x, \lambda y, \lambda z)$. Khi đó giá trị của $F(x, y, z)$ trên miền*
$$\{(x, y, z) \mid H(x, y, z) = a,\ a > 0\}$$
*không thay đổi khi $a$ thay đổi.*

*Chứng minh.* Giả sử $M(x, y, z)$ sao cho $H(x, y, z) = a_1$; $M'(x', y', z')$ sao cho $H(x', y', z') = a_2$ với $a_1, a_2 > 0$. Ta có:
$$H(x, y, z) = a_1 \Leftrightarrow \frac{a_2}{a_1} H(x, y, z) = a_2 \Leftrightarrow \left(\sqrt[k]{\frac{a_2}{a_1}}\right)^k H(x, y, z) = a_2 \Leftrightarrow H\left(\sqrt[k]{\frac{a_2}{a_1}}\,x,\ \sqrt[k]{\frac{a_2}{a_1}}\,y,\ \sqrt[k]{\frac{a_2}{a_1}}\,z\right) = a_2.$$
Đặt $x' = \sqrt[k]{\dfrac{a_2}{a_1}}\,x,\ y' = \sqrt[k]{\dfrac{a_2}{a_1}}\,y,\ z' = \sqrt[k]{\dfrac{a_2}{a_1}}\,z$. Khi đó $H(x', y', z') = a_2$, suy ra $F(x', y', z') = F(x, y, z)$. Mặt khác $M \in \{H(x, y, z) = a_1\} \Leftrightarrow M' \in \{H(x', y', z') = a_2\}$.

*Kết luận:* Để tìm giá trị của $F(x, y, z)$ trên miền $H(x, y, z)$ ta chỉ cần tìm giá trị của $F(x, y, z)$ trên miền $H(x, y, z) = a$ cố định thích hợp.

### b) Kỹ thuật sắp bộ thứ tự
- Nếu $F(x, y, z)$ là một biểu thức đối xứng ba biến, không mất tính tổng quát ta luôn giả sử $x \le y \le z$ hoặc $x \ge y \ge z$.
- Nếu $F(x, y, z)$ là một biểu thức hoán vị vòng quanh, không mất tính tổng quát ta luôn giả sử $x = \max\{x; y; z\}$, $x = \min\{x; y; z\}$ hoặc giả sử $x$ là số nằm giữa $y$ và $z$.

### c) Cơ sở phương pháp dồn biến "đẩy về tâm" của bất đẳng thức ba biến
Phương pháp dồn biến "đẩy về tâm" là cách nói mộc mạc của phương pháp dồn về các biến bằng nhau hoặc $2$ biến bằng nhau, mong muốn đánh giá $F(x; y; z) \ge F(x; t; t)$ với $t$ liên quan đến hai biến còn lại sao cho điều kiện ban đầu vẫn thỏa mãn:
- Nếu $x, y, z \ge 0$ và $x + y + z = a > 0$, đặt $t = \dfrac{y + z}{2}$.
- Nếu $x, y, z \ge 0$ và $xyz = a > 0$, đặt $t = \sqrt{yz}$.
- Nếu $x, y, z \ge 0$ và $x^2 + y^2 + z^2 = a$, đặt $t = \sqrt{\dfrac{y^2 + z^2}{2}}$.
- Nếu $x, y, z \ge 0$ và $xy + yz + zx = a$, chọn $t > 0$ sao cho $t^2 + 2tx = a$.

### d) Cơ sở phương pháp dồn biến "đẩy ra biên" đối với bất đẳng thức ba biến
Phương pháp dồn biến "đẩy ra biên" dùng khi cực trị đạt tại giá trị biên, mong muốn đánh giá $F(x; y; z) \ge F(0; s; t)$:
- Nếu $x, y, z \ge 0$ và $x + y + z = a > 0$, đặt $s = x + y,\ t = z$ hoặc $s = y + \dfrac{x}{2},\ t = z + \dfrac{x}{2}$.
- Nếu $x, y, z \ge 0$ và $xyz = a > 0$, đặt $s = \sqrt{xy},\ t = \sqrt{xz}$.
- Nếu $x, y, z \ge 0$ và $xy + yz + zx = a > 0$, đặt $s = x + y,\ t = \dfrac{a}{x + y}$ (hoặc chọn $t > 0$ sao cho $t^2 + 2tx = a$).

### e) Những lưu ý khi sử dụng phương pháp dồn biến
- Có thể kết hợp các BĐT Cauchy, Schwarz,... để làm đơn giản biểu thức cần chứng minh.
- Các biến $t, s$ lựa chọn phải tồn tại và thỏa mãn điều kiện ban đầu của bài toán.
- Khi đã chứng minh được $F(x; y; z) \ge F(x; t; t)$ hoặc $F(x; y; z) \ge F(0; s; t)$, số biến giảm về $2$ biến; nếu có điều kiện ràng buộc thì chỉ còn khảo sát biểu thức một biến.

## 3. Một số thí dụ

### a) Phương pháp dồn biến "đẩy về tâm"

**Thí dụ 1 (Đề thi HSG Tỉnh Hà Tĩnh lớp 10 năm học 2016–2017).** *Cho $a, b, c$ là các số thực không âm có tổng bằng $3$. Chứng minh rằng*
$$a^2 + b^2 + c^2 + abc \ge 4.$$

*Phân tích.* Dấu bằng xảy ra khi $a = b = c = 1$ nên ta dùng dồn biến "đẩy về tâm" theo trung bình cộng vì $a + b + c = 3$.

*Lời giải.* Đặt $F(a; b; c) = a^2 + b^2 + c^2 + abc - 4$. Do tính đối xứng, giả sử $a \le b \le c$. Đặt $t = \dfrac{b + c}{2}$, ta có $0 \le a \le 1$ và $F(a; t; t) = a^2 + 2t^2 + at^2 - 4$. Xét
$$H = F(a; b; c) - F(a; t; t) = b^2 + c^2 - \frac{(b + c)^2}{2} + abc - a\frac{(b + c)^2}{4} = \frac{(b - c)^2(2 - a)}{4} \ge 0.$$
Ta chỉ cần chứng minh $F(a; t; t) = a^2 + 2t^2 + at^2 - 4 \ge 0$. Do $a = 3 - 2t$ nên $1 \le t \le \dfrac{3}{2}$. Ta có:
$$F(a; t; t) = (3 - 2t)^2 + 2t^2 + (3 - 2t)t^2 - 4 = -2t^3 + 9t^2 - 12t + 5 = (t - 1)^2(-2t + 5) \ge 0.$$
Dấu bằng xảy ra khi $\begin{cases} b = c \\ t = 1 \end{cases} \Leftrightarrow a = b = c = 1$.

**Thí dụ 2.** *Cho $a, b, c > 0$ có $abc = 1$. Chứng minh rằng*
$$\frac{1}{a} + \frac{1}{b} + \frac{1}{c} + \frac{6}{a + b + c} \ge 5.$$

*Phân tích.* Dấu bằng khi $a = b = c = 1$; ta dồn biến theo trung bình nhân.

*Lời giải.* Xét $F(a; b; c) = \dfrac{1}{a} + \dfrac{1}{b} + \dfrac{1}{c} + \dfrac{6}{a + b + c} - 5$. Đặt $t = \sqrt{bc} > 0$, ta có:
$$\begin{aligned}
H = F(a; b; c) - F(a; t; t) &= \frac{1}{b} + \frac{1}{c} - \frac{2}{\sqrt{bc}} + \frac{6}{a + b + c} - \frac{6}{a + 2\sqrt{bc}} \\
&= \frac{(\sqrt{b} - \sqrt{c})^2}{bc} - \frac{6(\sqrt{b} - \sqrt{c})^2}{(a + b + c)(a + 2\sqrt{bc})} \\
&= (\sqrt{b} - \sqrt{c})^2 \cdot \frac{(a + b + c)(a + 2\sqrt{bc}) - 6bc}{bc(a + b + c)(a + 2\sqrt{bc})}.
\end{aligned}$$
Giả sử $a \ge b \ge c$, suy ra $a \ge \dfrac{b + c}{2}$. Khi đó:
$$(a + b + c)(a + 2\sqrt{bc}) - 6bc \ge \frac{3(b + c)}{2}\left(\frac{b + c}{2} + 2\sqrt{bc}\right) - 6bc \ge 3\sqrt{bc} \cdot 3\sqrt{bc} - 6bc = 3bc > 0.$$
Vậy $H \ge 0$. Từ giả thiết $at^2 = 1 \Leftrightarrow a = \dfrac{1}{t^2}$, ta có:
$$F(a; t; t) = t^2 + \frac{2}{t} + \frac{6}{\dfrac{1}{t^2} + 2t} - 5 = \frac{2t^6 - 10t^4 + 11t^3 - 5t + 2}{t(1 + 2t^3)} = \frac{(t - 1)^2(2t^4 + 4t^3 - 4t^2 - t + 2)}{t(1 + 2t^3)} \ge 0.$$
Thật vậy:
$$2t^4 + 4t^3 - 4t^2 - t + 2 = 2t^2\left(t - \frac{1}{2}\right)^2 + 6t\left(t - \frac{1}{2}\right)^2 + \left(\frac{3}{2}t^2 - \frac{5}{2}t + 2\right) > 0,\ \forall t > 0.$$
Dấu bằng xảy ra khi $a = b = c = 1$.

**Thí dụ 3.** *Cho các số thực không âm $a, b, c$ thỏa mãn $a^2 + b^2 + c^2 + abc = 4$. Chứng minh rằng $a + b + c \le 3$.*

*Lời giải.* Chọn $t \ge 0$ thỏa mãn $a^2 + 2t^2 + at^2 = 4 \Leftrightarrow t^2 = 2 - a \le 2$. Do $4 = a^2 + b^2 + c^2 + abc \ge a^2 \Rightarrow 2 - a \ge 0$, nên $t$ luôn tồn tại. Theo cách đặt ta có:
$$2t^2 + at^2 = b^2 + c^2 + abc \ge 2bc + abc \Rightarrow (2 + a)(t^2 - bc) \ge 0 \Rightarrow t^2 \ge bc.$$
Đặt $F(a, b, c) = a + b + c$. Ta chứng minh $F(a, b, c) \le F(a, t, t)$:
$$\begin{aligned}
a + b + c \le a + 2t &\Leftrightarrow b^2 + c^2 + 2bc \le 4t^2 \\
&\Leftrightarrow 2t^2 - (4 - a^2 - abc) + 2t^2 - 2bc \ge 0 \\
&\Leftrightarrow 2t^2 - \left[(a^2 + 2t^2 + at^2) - a^2 - abc\right] + 2t^2 - 2bc \ge 0 \\
&\Leftrightarrow (2 - a)(t^2 - bc) \ge 0 \quad (\text{luôn đúng}).
\end{aligned}$$
Ta chỉ cần chứng minh $F(a, t, t) \le 3 \Leftrightarrow a + 2t - 3 \le 0 \Leftrightarrow (2 - t^2) + 2t - 3 \le 0 \Leftrightarrow -(1 - t)^2 \le 0$ (luôn đúng). Dấu bằng xảy ra khi $a = b = c = 1$.

**Thí dụ 4 (Canada 2002).** *Chứng minh rằng $\dfrac{a^3}{bc} + \dfrac{b^3}{ca} + \dfrac{c^3}{ab} \ge a + b + c$, với mọi $a, b, c$ dương.*

*Lời giải.* Ký hiệu $F(a, b, c) = \dfrac{a^3}{bc} + \dfrac{b^3}{ca} + \dfrac{c^3}{ab}$. Đặt $t = \dfrac{b + c}{2}$. Xét:
$$\begin{aligned}
H = F(a, b, c) - F(a, t, t) &= a^3\left(\frac{1}{bc} - \frac{1}{t^2}\right) + \frac{1}{a}\left(\frac{b^3}{c} + \frac{c^3}{b} - 2t^2\right) \\
&= \frac{a^3(b - c)^2}{bc(b + c)^2} + \frac{1}{2abc}(b - c)^2(2b^2 + 2c^2 + 3bc) \ge 0.
\end{aligned}$$
Ta cần chứng minh $F(a, t, t) = \dfrac{a^3}{t^2} + \dfrac{2t^2}{a} \ge a + 2t$. Thật vậy:
$$\frac{a^3}{t^2} + \frac{2t^2}{a} - a - 2t = \frac{a(a - t)(a + t)}{t^2} + \frac{2t(t - a)}{a} = \frac{1}{t^2 a}(a - t)^2(a^2 + 2at + 2t^2) \ge 0.$$
Dấu bằng xảy ra khi $a = b = c$.

**Thí dụ 5 (Thailand 2003).** *Cho $a, b, c > 0$ thỏa mãn $a + b + c \ge \dfrac{1}{a} + \dfrac{1}{b} + \dfrac{1}{c}$. Chứng minh rằng $a^3 + b^3 + c^3 \ge a + b + c$.*

*Lời giải.* Theo BĐT Cauchy ta có $(a + b + c)^2 \ge \left(\dfrac{1}{a} + \dfrac{1}{b} + \dfrac{1}{c}\right)(a + b + c) \ge 9 \Rightarrow a + b + c \ge 3$.

Ký hiệu $F(a, b, c) = a^3 + b^3 + c^3 - a - b - c$, đặt $t = \dfrac{b + c}{2}$, ta có $a + 2t \ge 3$. Xét:
$$F(a, b, c) - F(a, t, t) = b^3 + c^3 - 2t^3 = b^3 + c^3 - 2\left(\frac{b + c}{2}\right)^3 = \frac{3(b - c)^2(b + c)}{4} \ge 0.$$
Ta cần chứng minh $F(a, t, t) \ge 0$. Ta có:
$$a^3 + 2t^3 + 6 \ge (a^3 + 1 + 1) + (2t^3 + 2 + 2) \ge 3a + 6t = (a + 2t) + 2(a + 2t) \ge a + 2t + 6.$$
Suy ra $a^3 + 2t^3 \ge a + 2t$ hay $F(a, t, t) \ge 0$ (đpcm).

**Thí dụ 6 (Bất đẳng thức Schur).** *Cho $a, b, c \ge 0$, chứng minh rằng*
$$a^3 + b^3 + c^3 + 3abc \ge a^2(b + c) + b^2(c + a) + c^2(a + b).$$

*Lời giải.* Xét $F(a, b, c) = a^3 + b^3 + c^3 + 3abc - a^2(b + c) - b^2(c + a) - c^2(a + b)$. Đặt $t = \dfrac{b + c}{2}$. Xét $H = F(a, b, c) - F(a, t, t)$:
$$\begin{aligned}
H &= \left(b^3 + c^3 - \frac{(b + c)^3}{4}\right) + \left(3abc - 3a\frac{(b + c)^2}{4}\right) + \left[\frac{(b + c)^2}{4}(b + c + 2a) - b^2(c + a) - c^2(a + b)\right] \\
&= \frac{3(b - c)^2(b + c)}{4} - 3a\frac{(b - c)^2}{4} + \frac{(b - c)^2(b + c)}{4} - 2a\frac{(b - c)^2}{4} \\
&= (b - c)^2\left(b + c - \frac{5}{4}a\right).
\end{aligned}$$
Không mất tính tổng quát giả sử $a = \min\{a; b; c\}$. Khi đó $b + c - \dfrac{5}{4}a \ge 0$, suy ra $H \ge 0$ hay $F(a, b, c) \ge F(a, t, t)$.

Ta lại có $F(a, t, t) = a^3 + 2t^3 + 3at^2 - 2a^2 t - 2t^2(t + a) = a(a - t)^2 \ge 0$. Dấu bằng xảy ra khi $a = b = c$ (hoặc $a = 0, b = c$ và các hoán vị).

**Thí dụ 7 (IMO 1984).** *(Bản in đánh số nhầm là Thí dụ 8).* *Cho $x, y, z$ không âm thỏa mãn $x + y + z = 1$. Chứng minh rằng*
$$0 \le xy + yz + zx - 2xyz \le \frac{7}{27}.$$

*Lời giải.* Đặt $F(x, y, z) = xy + yz + zx - 2xyz$.
- Chứng minh $F(x, y, z) \ge 0$:
  $$F(x, y, z) = (x + y + z)(xy + yz + zx) - 2xyz = (x + y)xy + (y + z)yz + (x + z)xz + xyz \ge 0.$$
  Dấu bằng xảy ra khi $x = 1, y = 0, z = 0$ hoặc các hoán vị.
- Chứng minh $F(x, y, z) \le \dfrac{7}{27}$: Đặt $t = \dfrac{y + z}{2}$, suy ra $x + 2t = 1$. Giả sử $x \le y \le z$, khi đó $x \le \dfrac{1}{3}$ và $\dfrac{1}{3} \le t \le \dfrac{1}{2}$. Xét:
  $$H = F(x, y, z) - F(x, t, t) = yz - t^2 - 2x(yz - t^2) = -\frac{(y - z)^2}{4}(1 - 2x) \le 0.$$
  Ta chỉ cần chứng minh $F(x, t, t) = 2xt + t^2 - 2xt^2 \le \dfrac{7}{27} \Leftrightarrow 4t^3 - 5t^2 + 2t \le \dfrac{7}{27} \Leftrightarrow 9\left(t - \dfrac{1}{3}\right)^2(12t - 7) \le 0$, đúng với mọi $\dfrac{1}{3} \le t \le \dfrac{1}{2}$. Dấu bằng khi $x = y = z = \dfrac{1}{3}$.

**Thí dụ 8 (Belarus 1999).** *Cho $a, b, c$ là các số thực dương thỏa mãn $a^2 + b^2 + c^2 = 3$. Chứng minh rằng*
$$\frac{1}{1 + ab} + \frac{1}{1 + bc} + \frac{1}{1 + ca} \ge \frac{3}{2}.$$

*Lời giải.* Ta có $3(a^2 + b^2 + c^2) \ge (a + b + c)^2 \Rightarrow a + b + c \le 3$. Ký hiệu $F(a, b, c) = \dfrac{1}{1 + ab} + \dfrac{1}{1 + bc} + \dfrac{1}{1 + ca}$, đặt $t = \dfrac{b + c}{2}$, ta có $a + 2t \le 3$. Thật vậy:
$$\begin{aligned}
F(a, b, c) - F(a, t, t) &= \frac{a(t - b)}{(1 + ab)(1 + at)} + \frac{a(t - c)}{(1 + ca)(1 + at)} + \frac{t^2 - bc}{(1 + bc)(1 + t^2)} \\
&= \frac{a^2(c - b)^2}{2(1 + at)(1 + ab)(1 + ac)} + \frac{(b - c)^2}{4(1 + bc)(1 + t^2)} \ge 0.
\end{aligned}$$
Ta cần chứng minh $F(a, t, t) = \dfrac{2}{1 + at} + \dfrac{1}{1 + t^2} \ge \dfrac{3}{2}$. Giả sử $a \ge b \ge c$, khi đó $t \le a$ và $0 < t \le 1$. Ta có:
$$F(a, t, t) \ge \frac{2}{1 + (3 - 2t)t} + \frac{1}{1 + t^2} = \frac{3 + 3t}{(1 + 3t - 2t^2)(1 + t^2)} \ge \frac{3}{2} \Leftrightarrow (t - 1)^2(2t^2 + t + 1) \ge 0 \quad (\text{luôn đúng}).$$
Dấu bằng xảy ra khi $a = b = c = 1$.

**Thí dụ 9 (Đề thi HSG lớp 10, tỉnh Hà Tĩnh, năm 2009–2010).** *Cho tam giác $ABC$. Gọi $a, b, c$ theo thứ tự là độ dài các cạnh $BC, CA, AB$ và $m_a, m_b, m_c$ là độ dài các đường trung tuyến xuất phát từ $A, B, C$. Tìm GTNN của $P = \dfrac{a^3}{m_a^3} + \dfrac{b^3}{m_b^3} + \dfrac{c^3}{m_c^3}$.*

*Lời giải.* Dùng công thức trung tuyến $m_a = \sqrt{\dfrac{2(b^2 + c^2) - a^2}{4}}$ ta có:
$$\frac{a}{m_a} = \frac{2\sqrt{3}a^2}{\sqrt{3a^2} \cdot \sqrt{2(b^2 + c^2) - a^2}} \ge \frac{2\sqrt{3}a^2}{b^2 + c^2 + a^2}.$$
Tương tự cho $\dfrac{b}{m_b}$ và $\dfrac{c}{m_c}$. Đặt $x = \dfrac{a}{m_a},\ y = \dfrac{b}{m_b},\ z = \dfrac{c}{m_c}$, ta có $x + y + z \ge 2\sqrt{3}$. Xét $P(x, y, z) = x^3 + y^3 + z^3$ và $t = \dfrac{y + z}{2}$:
$$H = P(x, y, z) - P(x, t, t) = y^3 + z^3 - 2t^3 = \frac{3(y - z)^2(y + z)}{4} \ge 0.$$
Sử dụng BĐT Cauchy cho $P(x, t, t) = x^3 + 2t^3$:
$$P(x, t, t) = \left(x^3 + \left(\frac{2}{\sqrt{3}}\right)^3 + \left(\frac{2}{\sqrt{3}}\right)^3\right) + 2\left(t^3 + \left(\frac{2}{\sqrt{3}}\right)^3 + \left(\frac{2}{\sqrt{3}}\right)^3\right) - 6\left(\frac{2}{\sqrt{3}}\right)^3 \ge 4(x + 2t) - 6\left(\frac{2}{\sqrt{3}}\right)^3 \ge \frac{8\sqrt{3}}{3}.$$
Dấu bằng xảy ra khi $x = y = z$ hay $a = b = c$.

### b) Phương pháp dồn biến "đẩy ra biên"

**Thí dụ 1.** *Cho $a, b, c$ thỏa mãn $\begin{cases} 0 \le a, b, c \le 2 \\ a + b + c = 3. \end{cases}$ Chứng minh rằng $a^2 + b^2 + c^2 \le 5$.*

*Lời giải.* Đặt $F(a, b, c) = a^2 + b^2 + c^2,\ t = a + c,\ s = b$. Xét $F(t, s, 0) - F(a, b, c) = (a + c)^2 + b^2 - (a^2 + b^2 + c^2) = 2ac \ge 0$. Ta chỉ cần chứng minh khi $c = 0$: giả sử $a \ge b$, suy ra $a \ge \dfrac{3}{2}$. Ta có:
$$a^2 + b^2 \le 5 \Leftrightarrow a^2 + (3 - a)^2 \le 5 \Leftrightarrow 2(a - 1)(a - 2) \le 0 \quad (\text{luôn đúng vì } \frac{3}{2} \le a \le 2).$$
Dấu bằng xảy ra khi $a = 2, b = 1, c = 0$ và các hoán vị.

**Thí dụ 2.** *Cho $a, b, c$ không âm. Chứng minh rằng $27(a^2 b + b^2 c + c^2 a + abc) \le 4(a + b + c)^3$.*

*Lời giải.* Đặt $F(a; b; c) = 27(a^2 b + b^2 c + c^2 a + abc) - 4(a + b + c)^3$. Ta có:
$$H = F(a; b; c) - F(a + c; b; 0) = 27(a^2 b + b^2 c + c^2 a + abc) - 27(a + c)^2 b = -27c(a - b)(b - c).$$
Không mất tính tổng quát giả sử $b$ nằm giữa $a$ và $c$, khi đó $(a - b)(b - c) \ge 0 \Rightarrow H \le 0$. Ta cần chứng minh BĐT đúng khi $c = 0$:
$$27a^2 b \le 4(a + b)^3 \Leftrightarrow 4a^3 - 15a^2 b + 12ab^2 + 4b^3 \ge 0 \Leftrightarrow (a - 2b)^2(4a + b) \ge 0 \quad (\text{luôn đúng}).$$
Dấu bằng xảy ra khi $a = b = c$ hoặc $a = 2b, c = 0$ và các hoán vị vòng quanh.

**Thí dụ 3 (Bài 3).** *Cho các số thực không âm $a, b, c$ thỏa mãn $a + b + c = 3$. Tìm giá trị lớn nhất của biểu thức $P = a^2 + a + 2b + 3c$.*

*Lời giải.* Xét $a = 0$, ta có $P = 9 - b \le 9$ (dấu bằng khi $b = 0$). Với $a \ge 0$, đặt $t = a + c,\ s = b$ và $F(a, b, c) = a^2 + a + 2b + 3c$:
$$F(a, b, c) - F(t, s, 0) = a^2 + a + 2b + 3c - \left[(a + c)^2 + (a + c) + 2b\right] = 2c - 2ac - c^2.$$
*(Ghi chú: với $a \ge 1$ thì $2c - 2ac - c^2 \le 0$; còn khi $c = 0$ ta có $P = a^2 - a + 6$ với $a \in [0; 3]$ đạt GTLN là $12$ khi $a = 3, b = 0, c = 0$.)* So sánh các giá trị ta thấy $P$ đạt giá trị lớn nhất bằng $12$ khi $a = 3, b = 0, c = 0$.

**Thí dụ 4 (VMO 2008).** *Cho $x, y, z$ là các số thực không âm đôi một khác nhau. Chứng minh rằng*
$$(xy + yz + zx)\left(\frac{1}{(x - y)^2} + \frac{1}{(y - z)^2} + \frac{1}{(z - x)^2}\right) \ge 4 \quad (*).$$

*Lời giải.* Đặt $F(x, y, z) = (xy + yz + zx)\left(\dfrac{1}{(x - y)^2} + \dfrac{1}{(y - z)^2} + \dfrac{1}{(z - x)^2}\right)$. Giả sử $z = \min\{x, y, z\}$. Xét $H = F(x, y, z) - F(s, t, 0)$ với $s = x - z,\ t = y - z$:
$$F(x, y, z) - F(s, t, 0) = \frac{z(2x + 2y - z)\left[(y - z)^2(z - x)^2 + (x - y)^2(z - x)^2 + (x - y)^2(y - z)^2\right]}{(x - y)^2(y - z)^2(z - x)^2} \ge 0.$$
Ta chỉ cần xét $z = 0$: $F(x, y, 0) = xy\left(\dfrac{1}{(x - y)^2} + \dfrac{1}{y^2} + \dfrac{1}{x^2}\right)$. Đặt $y = ax$ với $a > 0,\ a \ne 1$:
$$F(x, ax, 0) = \frac{a^4 - 2a^3 + 3a^2 - 2a + 1}{a(a - 1)^2} \ge 4 \Leftrightarrow a^4 - 6a^3 + 11a^2 - 6a + 1 \ge 0 \Leftrightarrow a^2\left(a + \frac{1}{a} - 3\right)^2 \ge 0 \quad (\text{luôn đúng}).$$
Dấu bằng xảy ra với các bộ số $(t; at; 0),\ t > 0$ với $a = \dfrac{3 \pm \sqrt{5}}{2}$ hoặc các hoán vị.

**Thí dụ 5.** *Cho $a, b, c$ không âm có ít nhất một số khác $0$ thỏa mãn $a + b + c = 3$. Chứng minh rằng*
$$(a^3 + b^3)(b^3 + c^3)(c^3 + a^3) \le 12(a + b)(b + c)(c + a) \quad (*).$$

*Lời giải.* Nếu $(a + b)(b + c)(c + a) = 0$ thì $(*)$ đúng. Xét $(a + b)(b + c)(c + a) \ne 0$:
$$(*) \Leftrightarrow (a^2 - ab + b^2)(b^2 - bc + c^2)(c^2 - ca + a^2) \le 12.$$
Đặt $F(a, b, c) = (a^2 - ab + b^2)(b^2 - bc + c^2)(c^2 - ca + a^2)$. Giả sử $a \ge b \ge c$, suy ra:
$$(a + c)^2 - (a + c)b + b^2 = a^2 - ab + b^2 + (2ac + c^2 - bc) \ge a^2 - ab + b^2;$$
$$b^2 \ge b^2 - bc + c^2;\qquad (c + a)^2 \ge c^2 - ca + a^2.$$
Suy ra $F(a, b, c) \le F(a + c, b, 0)$. Xét $c = 0$: $(a^2 - ab + b^2)a^2 b^2 \le 12 \Leftrightarrow (9 - 3ab)a^2 b^2 \le 12$. Đặt $t = ab$, ta có $3t^3 - 9t^2 + 12 \ge 0 \Leftrightarrow 3(t - 2)^2(t + 1) \ge 0$ (luôn đúng). Dấu bằng xảy ra khi $a = 2, b = 1, c = 0$ và các hoán vị.

**Thí dụ 6.** *Cho $a, b, c$ không âm thỏa mãn $a + b + c = 3$. Chứng minh rằng*
$$(a^3 + b^3 + c^3)(a^3 b^3 + b^3 c^3 + c^3 a^3) \le 36(ab + bc + ca) \quad (*).$$

*Lời giải.* Giả sử $a \ge b \ge c$. Đặt $F(a, b, c) = (a^3 + b^3 + c^3)(a^3 b^3 + b^3 c^3 + c^3 a^3) - 36(ab + bc + ca)$. Ta chứng minh $F(a, b, c) \le F(a, b + c, 0)$:
- $a^3 + b^3 + c^3 \le a^3 + (b + c)^3$ (1).
- $a^3 b^3 + b^3 c^3 + c^3 a^3 \le a^3 b^3 + a^3 c^3 + c^3 a^3 \le (a^3 b^3 + a^3 b^2 c + c^3 a^3) + 2a^3 b^2 c + 3a^3 bc^2 = a^3(b + c)^3$ (2).
- $-36(ab + bc + ca) \le -36a(b + c)$ (3).

Từ (1), (2), (3) suy ra $F(a, b, c) \le F(a, b + c, 0)$. Xét $c = 0$: $(a^3 + b^3)a^2 b^2 \le 36$ với $a + b = 3$. Đặt $t = ab \in \left[0; \dfrac{9}{4}\right]$, BĐT trở thành $t^2(27 - 9t) \le 36 \Leftrightarrow t^3 + 4 \ge 3t^2 \Leftrightarrow (t - 2)^2(t + 1) \ge 0$ (luôn đúng; cũng có thể chứng minh bằng Cauchy $t^3 + 4 = \dfrac{t^3}{2} + \dfrac{t^3}{2} + 4 \ge 3t^2$ hoặc đạo hàm). Dấu bằng xảy ra khi $a = 2, b = 1, c = 0$ và các hoán vị.

## 4. Kết luận & Bài tập đề nghị

Phương pháp dồn biến đã được nhiều tác giả trình bày như *Phan Thành Việt, Võ Quốc Bá Cẩn, Phạm Kim Hùng, Đinh Ngọc An,...* Để thành thạo phương pháp, bạn đọc có thể làm các bài tập đề nghị sau:

- **Bài 1 (A – 2011).** Cho $x, y, z$ là $3$ số thực thuộc $[1; 4]$ và $x \ge y;\ x \ge z$. Tìm giá trị nhỏ nhất của biểu thức $P = \dfrac{x}{2x + 3y} + \dfrac{y}{y + z} + \dfrac{z}{z + x}$.
- **Bài 2.** Cho $a, b, c$ không âm thỏa mãn $a + b + c = 2$. Chứng minh rằng $(a^2 + ab + b^2)(b^2 + bc + c^2)(c^2 + ca + a^2) \le 3$.
- **Bài 3.** Cho $x, y, z$ là ba số thực thỏa mãn $x + y + z = 0$. Chứng minh rằng $\sqrt{3 + 2^x} + \sqrt{3 + 2^y} + \sqrt{3 + 2^z} \ge 6$.
- **Bài 4.** Cho các số thực không âm $a, b, c$ thỏa mãn $a + b + c = 3$. Tìm giá trị lớn nhất của biểu thức $P = 3a^3 + a + 2b + 3c$.
- **Bài 5.** Cho $x, y, z$ không âm và $x + y + z = 1$. Chứng minh rằng $x^3 + y^3 + z^3 + 6xyz \ge \dfrac{1}{4}$.
- **Bài 6.** Cho $a, b, c$ là các số thực dương có tích bằng $1$. Chứng minh rằng $\dfrac{b + c}{\sqrt{a}} + \dfrac{c + a}{\sqrt{b}} + \dfrac{a + b}{\sqrt{c}} \ge \sqrt{a} + \sqrt{b} + \sqrt{c} + 3$.
- **Bài 7.** Cho ba số thực dương tùy ý $x, y, z$. Chứng minh rằng $\sqrt{\dfrac{x}{x + y}} + \sqrt{\dfrac{y}{y + z}} + \sqrt{\dfrac{z}{z + x}} \le \dfrac{3}{\sqrt{2}}$.
- **Bài 8.** Cho ba số thực dương $a, b, c$. Tìm GTNN của $P = \dfrac{(a + b + c)^6}{ab^2 c^3}$.
- **Bài 9.** Cho các số thực dương $a, b, c$ thỏa mãn $a^2 + b^2 + c^2 = 1$. Chứng minh rằng $\dfrac{1}{1 - ab} + \dfrac{1}{1 - bc} + \dfrac{1}{1 - ca} \le \dfrac{9}{2}$.
- **Bài 10.** Cho $a, b, c$ không âm và thỏa mãn $ab + bc + ca = 1$. Chứng minh rằng $\dfrac{1 + a^2 b^2}{(a + b)^2} + \dfrac{1 + b^2 c^2}{(b + c)^2} + \dfrac{1 + c^2 a^2}{(c + a)^2} \ge \dfrac{5}{2}$.
