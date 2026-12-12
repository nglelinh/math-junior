---
layout: thtt_article
title: "Xung quanh câu bất đẳng thức thi chọn đội tuyển HSG Bà Rịa – Vũng Tàu"
issue: 488
section: "Phương pháp giải toán"
author: "Nguyễn Tuấn Anh (GV THPT chuyên Nguyễn Quang Diêu, Đồng Tháp)"
pages: "37–43"
permalink: /thtt/488/11-xung-quanh-cau-bat-dang-thuc-thi-chon-doi-tuyen-hsg-ba-ria-vung-tau/
lang: vi
---

Mặc dù vắng bóng khá lâu trong các đề thi VMO, IMO nhưng trong các đề thi chọn đội tuyển của các tỉnh vẫn giữ lại câu bất đẳng thức (BĐT), lý do đơn giản vì đây là câu có thể đánh giá được kỹ năng cũng như tư duy đại số của mỗi học sinh. Một thực tế là với mảng BĐT gần như có đầy đủ các công cụ để xử lý, nên để có được một câu BĐT vừa không quá nặng nề về kỹ thuật, tính toán vừa có thể đánh giá được mức độ tư duy của học sinh và tránh những tư duy lối mòn là điều không hề dễ.

Một trong số những hướng ra đề đảm bảo được yêu cầu như vậy là xây dựng BĐT với giả thiết ràng buộc các biến là một đẳng thức. Điều này sẽ gây khó cho các công cụ mà ta đã nói ở trên, bởi thông thường nếu áp dụng các công cụ đó thì điều kiện của đẳng thức rất ít khi được đảm bảo và việc chứng minh được bài toán là điều rất khó khăn. Thông qua đề thi chọn đội của tỉnh Bà Rịa – Vũng Tàu năm 2017, bài viết sẽ minh họa cho các cách tiếp cận BĐT dựa trên một đẳng thức. Hy vọng qua đó bạn đọc sẽ thấy được rằng việc học toán sẽ hiệu quả hơn nếu ta xem mỗi bài toán là một hành trình khám phá thay vì là một đề thi.

## 1. Một số kiến thức hỗ trợ

Với $a, b, c$ là các số thực dương thỏa mãn $a^2 + b^2 + c^2 + 2abc = 1$ thì:

- tồn tại $A, B, C$ là ba góc của một tam giác nhọn sao cho $a = \cos A, b = \cos B, c = \cos C$;
- tồn tại $x, y, z > 0$ sao cho:
  $$a = \frac{x}{\sqrt{(x+y)(x+z)}}; \quad b = \frac{y}{\sqrt{(y+z)(y+x)}}; \quad c = \frac{z}{\sqrt{(z+x)(z+y)}};$$
- tồn tại $x, y, z > 0$ sao cho:
  $$a = \sqrt{\frac{xy}{(x+z)(y+z)}}; \quad b = \sqrt{\frac{yz}{(y+x)(z+x)}}; \quad c = \sqrt{\frac{zx}{(z+y)(x+y)}}.$$

**Chứng minh.** Ý tưởng xuất phát từ đẳng thức lượng giác quen thuộc: $\cos^2 A + \cos^2 B + \cos^2 C + 2\cos A\cos B\cos C = 1$.

- Từ giả thiết ta dễ dàng có được $0 < a, b < 1$, do đó tồn tại $0 < A, B < \dfrac{\pi}{2}$ sao cho $a = \cos A, b = \cos B$. Thay vào đẳng thức ta thu được $c = \cos C$ với $0 < C < \dfrac{\pi}{2}$ và $A + B + C = \pi$, hay nói cách khác tồn tại $A, B, C$ là ba góc của một tam giác nhọn sao cho $a = \cos A, b = \cos B, c = \cos C$.
- *(Sử dụng phép thế Ravi)* Giả sử $k, m, n$ là ba cạnh của tam giác nhọn nói trên. Vì tam giác là tam giác nhọn nên $k^2, m^2, n^2$ cũng là ba cạnh của một tam giác, nên tồn tại $x, y, z > 0$ sao cho $k^2 = x + y$, $m^2 = y + z$, $n^2 = z + x$ và ta được:
  $$a = \cos A = \frac{k^2 + n^2 - m^2}{2kn} = \frac{x}{\sqrt{(x+y)(x+z)}}.$$
  Tương tự $b = \dfrac{y}{\sqrt{(y+z)(y+x)}}$, $c = \dfrac{z}{\sqrt{(z+x)(z+y)}}$.
- Lý do có cách đặt cuối cùng mời bạn đọc xem trong TH&TT số 484.

**Hệ quả 1.** Với $a, b, c$ là các số thực dương thỏa mãn $a^2 + b^2 + c^2 + abc = 4$ thì:
- tồn tại $A, B, C$ là ba góc của một tam giác nhọn sao cho $a = 2\cos A, b = 2\cos B, c = 2\cos C$;
- tồn tại $x, y, z > 0$ sao cho:
  $$a = \frac{2x}{\sqrt{(x+y)(x+z)}}; \quad b = \frac{2y}{\sqrt{(y+z)(y+x)}}; \quad c = \frac{2z}{\sqrt{(z+x)(z+y)}};$$
- tồn tại $x, y, z > 0$ sao cho:
  $$a = 2\sqrt{\frac{xy}{(x+z)(y+z)}}; \quad b = 2\sqrt{\frac{yz}{(y+x)(z+x)}}; \quad c = 2\sqrt{\frac{zx}{(z+y)(x+y)}}.$$

**Hệ quả 2.** Với $a, b, c$ là các số thực dương thỏa mãn $a + b + c + 2 = abc$ thì tồn tại $x, y, z > 0$ sao cho:
$$a = \frac{y+z}{x}; \quad b = \frac{z+x}{y}; \quad c = \frac{x+y}{z}.$$

**Hệ quả 3.** Với $a, b, c$ là các số thực dương thỏa mãn $ab + bc + ca + 2abc = 1$ thì tồn tại $x, y, z > 0$ sao cho:
$$a = \frac{x}{y+z}; \quad b = \frac{y}{z+x}; \quad c = \frac{z}{x+y}.$$

## 2. Bất đẳng thức trong đề thi tuyển và các hướng suy luận

**Bài toán** *(Chọn đội tuyển HSG, Bà Rịa – Vũng Tàu, năm 2017)*. Cho ba số thực dương $a, b, c$ sao cho $a^2 + b^2 + c^2 + abc = 4$. Chứng minh rằng:
$$\frac{a}{\sqrt{(b+2)(c+2)}} + \frac{b}{\sqrt{(c+2)(a+2)}} + \frac{c}{\sqrt{(a+2)(b+2)}} \ge 1.$$

**Lời giải và phân tích.** Áp dụng BĐT Cauchy ta có:
$$\frac{a}{\sqrt{(b+2)(c+2)}} \ge \frac{2a}{b+c+4}.$$
Tương tự cho hai số hạng còn lại, vậy nên ta cần chứng minh:
$$\frac{2a}{b+c+4} + \frac{2b}{c+a+4} + \frac{2c}{a+b+4} \ge 1.$$
Áp dụng BĐT Schwarz ta có:
$$\frac{2a}{b+c+4} + \frac{2b}{c+a+4} + \frac{2c}{a+b+4} = \frac{2a^2}{a(b+c+4)} + \frac{2b^2}{b(c+a+4)} + \frac{2c^2}{c(a+b+4)} \ge \frac{2(a+b+c)^2}{2(ab+bc+ca) + 4(a+b+c)}.$$
Do đó ta cần chứng minh $2(a+b+c)^2 \ge 2(ab+bc+ca) + 4(a+b+c)$. Theo giả thiết ta có $2(ab+bc+ca) = (a+b+c)^2 - (4 - abc)$, nên BĐT được viết lại là:
$$(a+b+c)^2 + 4 \ge 4(a+b+c) + abc \Leftrightarrow a + b + c - 2 \ge \sqrt{abc} \qquad (1)$$
(vì dễ dàng chứng minh được $a + b + c > 2$).

### a) Khai thác trực tiếp giả thiết

**Cách 1.** *(Sử dụng phép thế tận dụng giả thiết bài toán)* Vì $a, b, c > 0$ thỏa mãn $a^2 + b^2 + c^2 + abc = 4$ nên tồn tại ba số thực dương $x, y, z$:
$$a = 2\sqrt{\frac{xy}{(x+z)(y+z)}}; \quad b = 2\sqrt{\frac{yz}{(y+x)(z+x)}}; \quad c = 2\sqrt{\frac{zx}{(z+y)(x+y)}}.$$
BĐT (1) được viết lại là:
$$\sqrt{\frac{xy}{(x+z)(y+z)}} + \sqrt{\frac{yz}{(y+x)(z+x)}} + \sqrt{\frac{zx}{(z+y)(x+y)}} - 1 \ge \sqrt{\frac{2xyz}{(x+y)(y+z)(z+x)}}$$
$$\Leftrightarrow \sqrt{xy(x+y)} + \sqrt{yz(y+z)} + \sqrt{zx(z+x)} \ge \sqrt{(x+y)(y+z)(z+x)} + \sqrt{2xyz}.$$
Bình phương hai vế, BĐT tương đương với:
$$2\sum_{\text{cyc}}\sqrt{xyz}\sqrt{x(x+y)(x+z)} \ge 4xyz + 2\sqrt{2xyz(x+y)(y+z)(z+x)}$$
$$\Leftrightarrow \sum_{\text{cyc}}\sqrt{x(x+y)(x+z)} \ge 2\sqrt{xyz} + \sqrt{2(x+y)(y+z)(z+x)}. \qquad (2)$$

*Hướng 1 (Sử dụng bổ đề quen thuộc).* BĐT (2) tương đương với:
$$\sqrt{\frac{x}{y+z}} + \sqrt{\frac{y}{z+x}} + \sqrt{\frac{z}{x+y}} \ge \sqrt{2} + 2\sqrt{\frac{xyz}{(x+y)(y+z)(z+x)}}.$$
Không mất tính tổng quát giả sử $z$ là số nhỏ nhất trong ba số $x, y, z$. Khi đó theo bổ đề quen thuộc (xem TH&TT số 469):
$$\sqrt{\frac{x}{y+z}} + \sqrt{\frac{y}{x+z}} \ge 2\sqrt{\frac{x+y}{x+y+2z}}.$$
Ta lại có $\dfrac{xy}{(y+z)(x+z)} = \dfrac{1}{\dfrac{z(x+y+z)}{xy} + 1} \le \dfrac{1}{\dfrac{4z(x+y+z)}{(x+y)^2} + 1} = \dfrac{(x+y)^2}{(x+y+2z)^2}$.
Kết hợp lại và đặt $t = \dfrac{z}{x+y} \le \dfrac{1}{2}$, ta cần chứng minh:
$$2\sqrt{\frac{1}{1+2t}} + \sqrt{t} \ge \sqrt{2} + 2\sqrt{\frac{t}{(2t+1)^2}}.$$
Bình phương hai vế, biến đổi tương đương đưa về:
$$\frac{(2t-1)(2t^2 - t - 2)}{(2t+1)^2} \ge 4\sqrt{\frac{2t}{(2t+1)^2}} - 4\sqrt{\frac{t}{1+2t}} = \frac{4t(1-2t)}{(2t+1)^2\left(\sqrt{\dfrac{2t}{(2t+1)^2}} + \sqrt{\dfrac{t}{1+2t}}\right)}.$$
Vì $t \le \dfrac{1}{2}$ nên ta cần chứng minh $(2+t-2t^2)\left(\sqrt{\dfrac{2t}{(2t+1)^2}} + \sqrt{\dfrac{t}{1+2t}}\right) \ge 4t$. Lại có $\sqrt{\dfrac{2t}{(2t+1)^2}} \ge \sqrt{\dfrac{t}{2}}$ và $\sqrt{\dfrac{t}{1+2t}} \ge \sqrt{\dfrac{t}{2}}$, nên chỉ cần $\sqrt{\dfrac{t}{2}}(2+t-2t^2) \ge 2t \Leftrightarrow t\left(t - \dfrac{1}{2}\right)(t-2)(2t^2+3t+2) \ge 0$, luôn đúng.

*Hướng 2.* Áp dụng BĐT Minkowski $\sqrt{a^2+b^2} + \sqrt{c^2+d^2} \ge \sqrt{(a+c)^2 + (b+d)^2}$ cho vế trái của (2):
$$\sum_{\text{cyc}}\sqrt{\left(x\sqrt{x+y+z}\right)^2 + \left(\sqrt{xyz}\right)^2} \ge \sqrt{\left((x+y+z)\sqrt{x+y+z}\right)^2 + \left(3\sqrt{xyz}\right)^2} = \sqrt{(x+y+z)^3 + 9xyz}.$$
Bình phương so sánh với vế phải của (2), ta cần chứng minh:
$$x^3 + y^3 + z^3 + (x+y)(y+z)(z+x) + 5xyz \ge 4\sqrt{2xyz(x+y)(y+z)(z+x)},$$
điều này đúng vì $x^3 + y^3 + z^3 \ge 3xyz$ và $(x+y)(y+z)(z+x) + 8xyz \ge 4\sqrt{2xyz(x+y)(y+z)(z+x)}$ theo BĐT Cauchy.

*Hướng 3.* Bình phương vế trái của (2) và áp dụng BĐT Bunyakovsky rồi BĐT Schur:
$$\text{VT}^2 \ge \sum_{\text{cyc}}\left(x^3 + x^2y + x^2z + xyz + 2\left[xy(x+y+z) + xyz\right]\right) = (x+y+z)^3 + 9xyz \ge 4(x+y+z)(xy+yz+zx).$$
Do đó chỉ cần chứng minh $\sqrt{4(x+y+z)(xy+yz+zx)} \ge 2\sqrt{xyz} + \sqrt{2(x+y)(y+z)(z+x)}$, bình phương rút gọn về $(x+y)(y+z)(z+x) \ge 8xyz$, hiển nhiên đúng theo Cauchy.

### b) Lượng giác hóa

**Cách 2.** Trở lại BĐT (1): $a + b + c - 2 \ge \sqrt{abc}$.

Vì $a, b, c > 0$ thỏa mãn $a^2 + b^2 + c^2 + abc = 4$ nên tồn tại $A, B, C$ là ba góc của một tam giác nhọn sao cho $a = 2\cos A$, $b = 2\cos B$, $c = 2\cos C$. BĐT (1) được viết lại là:
$$\cos A + \cos B + \cos C - 1 \ge \sqrt{2\cos A\cos B\cos C}.$$
Ta có $\cos A + \cos B + \cos C = 1 + 4\sin\dfrac{A}{2}\sin\dfrac{B}{2}\sin\dfrac{C}{2}$, nên ta cần chứng minh:
$$8\sin^2\frac{A}{2}\sin^2\frac{B}{2}\sin^2\frac{C}{2} \ge \cos A\cos B\cos C. \qquad (3)$$

*Hướng 1.* Chia hai vế cho $\sin A\sin B\sin C$ và sử dụng công thức nhân đôi, BĐT (3) tương đương với:
$$\cot A\cot B\cot C \le \tan\frac{A}{2}\tan\frac{B}{2}\tan\frac{C}{2}. \qquad (4)$$
Để chứng minh (4) ta sử dụng đánh giá $\cot A\cot B \le \tan^2\dfrac{C}{2}$ (và làm tương tự cho các đánh giá còn lại). Thật vậy:
$$\frac{\cos A\cos B}{\sin A\sin B} \le \frac{\sin^2\dfrac{C}{2}}{\cos^2\dfrac{C}{2}} \Leftrightarrow \frac{\cos(A+B) + \cos(A-B)}{\cos(A-B) - \cos(A+B)} \le \frac{1 - \cos C}{1 + \cos C} = \frac{1 + \cos(A+B)}{1 - \cos(A+B)}$$
$$\Leftrightarrow 2\cos(A+B) \le 2\cos(A+B)\cos(A-B) \Leftrightarrow \cos C \ge \cos C\cos(A-B),$$
hiển nhiên đúng.

*Hướng 2.* Sử dụng công thức hạ bậc, BĐT (3) tương đương với:
$$(1 - \cos A)(1 - \cos B)(1 - \cos C) \ge \cos A\cos B\cos C. \qquad (5)$$
Trước tiên ta chứng minh $\cos A + \cos B + \cos C \le \dfrac{3}{2}$, suy ra theo Cauchy:
$$(1+\cos A)(1+\cos B)(1+\cos C) \le \left(\frac{3+\cos A+\cos B+\cos C}{3}\right)^3 \le \frac{27}{8}.$$
Do đó (5) sẽ được chứng minh nếu $(1-\cos^2 A)(1-\cos^2 B)(1-\cos^2 C) \ge \dfrac{27}{8}\cos A\cos B\cos C$, hay
$$\frac{\cot A\cot B\cot C}{\sin A\sin B\sin C} \le \frac{8}{27}.$$
Sử dụng $\sin(A+B) = \sin C$ ta được:
$$\frac{\cot A\cot B\cot C}{\sin A\sin B\sin C} = \cot A\cot B\cot C(\cot A+\cot B)(\cot B+\cot C)(\cot C+\cot A) \le \frac{\left[2(\cot A\cot B + \cot B\cot C + \cot C\cot A)\right]^3}{27} = \frac{8}{27}$$
vì $\cot A\cot B + \cot B\cot C + \cot C\cot A = 1$ (đẳng thức quen thuộc trong tam giác).

*Nhận xét.* Khi chuyển về lượng giác, với $\cos A + \cos B + \cos C = \dfrac{R+r}{R}$ và $\sum_{\text{cyc}}\cos A\cos B = \dfrac{p^2+r^2-4R^2}{4R^2}$, BĐT cần chứng minh trở thành $p^2 \le 4R^2 + 3r^2 + 4rR$, chính là BĐT Gerretsen.

### c) Dự đoán điểm rơi

**Cách 3.** Điểm rơi là $a = b = c = 1$. BĐT (1) tương đương với $a^2+b^2+c^2 \ge 2(a+b+c) - (ab+bc+ca) \Leftrightarrow (1-a)+(1-b)+(1-c) - (1-a)(1-b)(1-c) \ge 0$.
Từ giả thiết ta có $0 < a, b, c < 2$ nên $2(a+b) > a^2+b^2 \ge 2ab \Rightarrow a+b-ab > 0$, suy ra BĐT tương đương với:
$$2 + abc \ge ab + bc + ca. \qquad (6)$$
Theo nguyên lý Dirichlet, trong ba số $a, b, c$ có hai số cùng $\ge 1$ hoặc cùng $\le 1$; giả sử là $a, b$, khi đó $(1-a)(1-b) \ge 0 \Leftrightarrow a + b \le 1 + ab$. Suy ra:
$$ab + bc + ca - abc = c(a+b) + ab(1-c) \le c(1+ab) + ab(1-c) = c + ab.$$
Mặt khác từ $a^2+b^2+c^2+abc = 4 \Rightarrow c^2 + 2ab + abc \le 4 \Leftrightarrow ab(c+2) \le 4 - c^2 \Leftrightarrow ab \le 2 - c$.
Do đó $ab + bc + ca - abc \le c + 2 - c = 2$, suy ra (6) đúng.

**Cách 4.** *(Dồn biến về biên)* BĐT (1) tương đương với $a^2+b^2+c^2 \ge 2(a+b+c) - (ab+bc+ca)$ (7). Không mất tính tổng quát giả sử $2 > c \ge a \ge b > 0$, đặt $a = m+n$, $b = m-n$ ($m > n \ge 0$). Giả thiết trở thành $n^2 = 2 + c - m^2\cdot\dfrac{2+c}{2-c}$, suy ra $0 < m \le \sqrt{2-c}$.
BĐT (7) quy về $f(m) = \dfrac{4-4c}{2-c}m^2 - 2m(2-c) + 2 - c + c^2 \ge 0$. Vì $c \ge 1$ nên $f'(m) = \dfrac{8-8c}{2-c}m - 2(2-c) < 0$, do đó $f$ nghịch biến và:
$$f(m) \ge f(\sqrt{2-c}) = (2-c)^2 + (2-c) - 2\sqrt{2-c}(2-c) = \left(2 - c - \sqrt{2-c}\right)^2 \ge 0.$$

**Cách 5.** *(Sử dụng tính chất của hàm bậc nhất)* Từ BĐT (1) ta cần chứng minh $4 - abc + ab + bc + ca \ge 2(a+b+c)$ (8).
Theo giả thiết:
$$(2a+bc)^2 = (4-b^2)(4-c^2) \le \left(\frac{8-b^2-c^2}{2}\right)^2 \Rightarrow 4a + (b+c)^2 \le 8 \Rightarrow a \le 2 - \frac{(b+c)^2}{4}.$$
Viết (8) dưới dạng $f(a) = a(b+c-bc-2) - 2(b+c) + bc + 4 \ge 0$. Vì $b+c-bc-2 < 0$ (do $(2-b)(2-c)+bc > 0$), nên $f(a) \ge f\!\left(2 - \dfrac{(b+c)^2}{4}\right)$. Khai triển rút gọn cần chứng minh:
$$-(b+c)^3 + bc(b+c)^2 + 2(b+c)^2 - 4bc \ge 0.$$
Vì $-4bc \ge -(b+c)^2$, ta chỉ cần $(b+c)^2(1+bc-b-c) \ge 0 \Leftrightarrow (b-1)(c-1)(b+c)^2 \ge 0$. Do tính đối xứng ta có thể giả sử $(b-1)(c-1) \ge 0$, suy ra điều phải chứng minh.

### d) Tách ghép – Thêm bớt

**Cách 6.** BĐT (1) tương đương với $a^2+b^2+c^2+ab+bc+ca \ge 2(a+b+c)$. Kết hợp với giả thiết và kết quả $a+b+c \le 3$:
$$\begin{aligned}
4(a+b+c)^2 &= (a^2+b^2+c^2+abc)(a+b+c)^2 \\
&= (a+b+c)^2(a^2+b^2+c^2) + abc(a+b+c)^2 \\
&\le (a+b+c)^2(a^2+b^2+c^2) + 3abc(a+b+c) \\
&\le (a+b+c)^2(a^2+b^2+c^2) + (ab+bc+ca)^2 \\
&= (a^2+b^2+c^2)^2 + 2(ab+bc+ca)(a^2+b^2+c^2) + (ab+bc+ca)^2 \\
&= (a^2+b^2+c^2+ab+bc+ca)^2.
\end{aligned}$$
Khai căn hai vế ta được điều phải chứng minh.

### e) Sử dụng phép thế Ravi

**Cách 7.** Theo hệ quả 1, tồn tại $A, B, C$ là ba góc của một tam giác nhọn sao cho $a = 2\cos A$, $b = 2\cos B$, $c = 2\cos C$. Gọi $m, n, k$ là ba cạnh tam giác, BĐT được viết lại là:
$$(m+n-k)(m+k-n)(n+k-m) \ge \sqrt{(m^2+n^2-k^2)(m^2+k^2-n^2)(n^2+k^2-m^2)}. \qquad (9)$$
Đặt $m = x+y$, $n = y+z$, $k = z+x$ ($x, y, z > 0$), BĐT (9) tương đương với:
$$(x^2y^2+y^2z^2+z^2x^2)(x+y+z)^2 + 9x^2y^2z^2 \ge xyz(x+y+z)^3 + xyz(x+y+z)(x^2+y^2+z^2). \qquad (10)$$

- *Hướng 1 (Khai triển trực tiếp):*
  $$\text{VT} - \text{VP} = \sum_{\text{cyc}} x^4(y-z)^2 + 2\left[\sum_{\text{cyc}} x^3y^3 + 3x^2y^2z^2 - xyz\sum_{\text{sym}} x^2y\right] \ge 0$$
  theo BĐT Schur bậc $3$ cho bộ $(xy, yz, zx)$.
- *Hướng 2 (Phương pháp SOS):* Đưa (10) về dạng $S_x(y-z)^2 + S_y(z-x)^2 + S_z(x-y)^2 \ge 0$ với
  $$S_x = \frac{x^2(x+y+z)^2 - xyz(3x+y+z)}{2}$$
  và tương tự cho $S_y, S_z$. Giả sử $x \ge y \ge z$, dễ thấy $S_y > 0$, $S_x+S_y > 0$, $S_z+S_y > 0$, nên theo tiêu chuẩn SOS bài toán được chứng minh.
- *Nhận xét:* Có thể chứng minh trực tiếp (9) ngắn gọn hơn:
  $$[(m+n-k)(m+k-n)]^2 \ge (m^2+n^2-k^2)(m^2+k^2-n^2) \Leftrightarrow 2(n-k)^2(n^2+k^2-m^2) \ge 0,$$
  đúng do $\triangle ABC$ nhọn ($n^2+k^2-m^2 > 0$). Nhân ba BĐT tương tự ta có (9).

## 3. Nhiều hơn một bài toán

Qua các cách giải trên ta thu được chuỗi BĐT thú vị từ giả thiết $a^2+b^2+c^2+abc = 4$:
$$3abc - 2 \le ab+bc+ca - 2 \le abc \le \sqrt{abc} \le a+b+c - 2 \le 1 \le \frac{a^2+b^2+c^2}{3}.$$

**Một số kết quả liên quan:**
- $abc \le (2-ab)(2-bc)(2-ac) \Leftrightarrow ab+bc+ca-2 \le \dfrac{2abc(a+b+c) - (abc)^2 - abc}{4}$.
- $\dfrac{(a+b)(b+c)(c+a)}{8} \le \sqrt{(2-a)(2-b)(2-c)} = a+b+c-2$.
- $a^2+b^2+c^2+abc(a+b+c) \ge 2(ab+bc+ca)$.
- $a+b+c \le \sqrt{abc + 8}$ (kết hợp BĐT Walker).
- $a+b+c \le \sqrt{2-a} + \sqrt{2-b} + \sqrt{2-c}$ *(Mathematical Reflections 2015)*.
- $\sqrt{1-abc}(3-a-b-c) \ge |(1-a)(1-b)(1-c)|$ *(Mathematical Reflections 2014)*.
- $\dfrac{a}{\sqrt{(2+b)(2+c)}} + \dfrac{b}{\sqrt{(2+c)(2+a)}} + \dfrac{c}{\sqrt{(2+a)(2+b)}} \ge \sqrt{\dfrac{(2-a)(2-b)}{(2+a)(2+b)}} + \sqrt{\dfrac{(2-b)(2-c)}{(2+b)(2+c)}} + \sqrt{\dfrac{(2-c)(2-a)}{(2+c)(2+a)}}$.

## 4. Một số bài toán tương tự qua các đề chọn đội tuyển

1. *(Chọn đội tuyển HSG Đăk Nông, vòng 2, năm 2017)* Cho ba số thực dương $a, b, c$ sao cho $a^2+b^2+c^2+abc = 4$. Chứng minh rằng $a+b+c \ge \sqrt{a} + \sqrt{b} + \sqrt{c}$. Đẳng thức xảy ra khi nào?
2. *(Olympic chuyên KHTN 2016)* Cho ba số thực dương $a, b, c$ sao cho $ab+bc+ca+2abc = 1$. Chứng minh rằng:
   $$\frac{a(a+1)}{(2a+1)^2} + \frac{b(b+1)}{(2b+1)^2} + \frac{c(c+1)}{(2c+1)^2} \le \frac{9}{16}.$$
3. *(HSG lớp 12, Hà Nội, năm 2016)* Cho ba số thực dương $a, b, c$ sao cho $ab+bc+ca+2abc = 1$. Tìm giá trị nhỏ nhất của biểu thức:
   $$P = \frac{1}{a} + \frac{1}{b} + \frac{1}{c} - 2(a+b+c).$$

**Kết luận.** Phía sau mỗi bài toán luôn là một câu chuyện dài, con đường khám phá ra nó là một hành trình mà đến đích đến luôn chứa đựng rất nhiều điều bất ngờ. Hy vọng qua mỗi hành trình như vậy, người học sẽ có những niềm vui và từ đó niềm đam mê học toán sẽ được nhân lên.
