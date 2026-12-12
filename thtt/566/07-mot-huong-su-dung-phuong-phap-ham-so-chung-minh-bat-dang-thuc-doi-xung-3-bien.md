---
layout: thtt_article
title: "Một hướng sử dụng phương pháp hàm số trong chứng minh bất đẳng thức đối xứng 3 biến"
slug: "mot-huong-su-dung-phuong-phap-ham-so-chung-minh-bat-dang-thuc-doi-xung-3-bien"
section: "Phương pháp giải toán"
author: "Nguyễn Hà Trang (GV THPT Đô Lương 2, Nghệ An)"
issue: 566
month: 8
year: 2024
magazine_pages: "32–41"
pages: "32–41"
lang: vi
permalink: /thtt/566/mot-huong-su-dung-phuong-phap-ham-so-chung-minh-bat-dang-thuc-doi-xung-3-bien/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/566/photos/sec-phuong-phap.webp' | relative_url }}" alt="Chuyên mục Phương pháp giải toán">
</figure>

Bất đẳng thức đối xứng là dạng toán quen thuộc trong các kỳ thi học sinh giỏi các cấp, các kỳ thi Olympic,... Trong chuyên đề này tôi trình bày một hướng chứng minh các bất đẳng thức đối xứng ba biến bằng phương pháp hàm số kết hợp với định lý Viète và đặc điểm xảy ra dấu bằng ở các bất đẳng thức đối xứng ba biến.

## A. CƠ SỞ CỦA PHƯƠNG PHÁP

### 1. Định lý 1 (Định lí Viète đối với phương trình bậc ba)
Gọi ba nghiệm thực của phương trình bậc ba $ax^3 + bx^2 + cx + d = 0$ là $x_1, x_2, x_3$. Khi đó ta có hệ thức:
$$\begin{cases} x_1 + x_2 + x_3 = -\dfrac{b}{a} \\ x_1x_2 + x_2x_3 + x_3x_1 = \dfrac{c}{a} \\ x_1x_2x_3 = -\dfrac{d}{a}. \end{cases}$$
Điều ngược lại cũng đúng. Nghĩa là nếu có $p = a + b + c$, $q = ab + bc + ac$, $r = abc$ thì $a, b, c$ là ba nghiệm của phương trình $x^3 - px^2 + qx - r = 0$.

### 2. Định lý 2
Mọi đa thức đối xứng bậc ba đều có thể biểu diễn qua các đa thức $p, q, r$.

### 3. Bài toán
*Cho $a, b, c$ là các số thực không âm thỏa mãn $q = ab + bc + ac$ ($q \ge 0$), $p = a + b + c$ ($p \ge \sqrt{3q}$). Khi đó giá trị lớn nhất hay giá trị nhỏ nhất của biểu thức $r = abc$ đạt được khi có một biến bằng $0$ hoặc có hai biến bằng nhau.*

**Chứng minh.** Theo định lý Viète, $a, b, c$ là ba nghiệm của phương trình $x^3 - px^2 + qx - r = 0$ (1). Xét hàm số $f(x) = x^3 - px^2 + qx - r$, có:
$$f'(x) = 3x^2 - 2px + q = 0 \Leftrightarrow x_2 = \frac{p - \sqrt{p^2 - 3q} }{3}, \quad x_1 = \frac{p + \sqrt{p^2 - 3q} }{3}.$$
Dễ thấy $0 \le x_2 \le x_1$. Đặt $g(x) = x^3 - px^2 + qx$.
- Điều kiện cần và đủ để (1) có ba nghiệm thực là $f(x_2) \ge 0$ và $f(x_1) \le 0 \Leftrightarrow g(x_1) \le r \le g(x_2)$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/566/figures/fig-07-1.svg' | relative_url }}" alt="Bảng biến thiên f(x) có ba nghiệm thực">
</figure>

- Điều kiện cần và đủ để ba nghiệm không âm là $r \ge 0, p \ge 0, q \ge 0$.

Suy ra $\max\{0; g(x_1)\} \le r \le g(x_2)$.
- **GTLN của $r$** là $g(x_2)$, đạt được $\Leftrightarrow f(x_2) = 0 \Leftrightarrow$ tồn tại hai số bằng nhau.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/566/figures/fig-07-2.svg' | relative_url }}" alt="Bảng biến thiên khi r đạt GTLN g(x2)">
</figure>

- **GTNN của $r$** là $\max\{0; g(x_1)\}$: nếu $r_{\min} = 0$ thì có một biến bằng $0$; nếu $r_{\min} = g(x_1)$ thì $f(x_1) = 0 \Leftrightarrow$ có hai biến bằng nhau.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/566/figures/fig-07-3.svg' | relative_url }}" alt="Bảng biến thiên khi r đạt GTNN g(x1)">
</figure>

*Nhận xét.* Nếu $a, b, c$ là các số thực tùy ý thì giá trị lớn nhất hay nhỏ nhất của $r = abc$ đạt được khi có hai biến bằng nhau.

### 4. Bổ đề
*Nếu $f(x)$ là hàm lồi trên $[a; b]$ ($f''(x) \ge 0$) thì $\max\limits_{x \in [a;b]} f(x) = \max\{f(a), f(b)\}$. Nếu $f(x)$ là hàm lõm trên $[a; b]$ ($f''(x) \le 0$) thì $\min\limits_{x \in [a;b]} f(x) = \min\{f(a), f(b)\}$.*

**Quy trình 3 bước:**
- *Bước 1:* Biểu diễn đa thức đối xứng $f(a, b, c)$ về $g(p, q, r)$ với $p = a + b + c$, $q = ab + bc + ac$, $r = abc$.
- *Bước 2:* Xem $g(p, q, r)$ là hàm theo biến $r$ (coi $p, q$ là hằng số), chứng minh nó lồi, lõm hoặc đơn điệu.
- *Bước 3:* Suy ra cực trị đạt được tại $r_{\min}$ hoặc $r_{\max}$ (có hai biến bằng nhau hoặc một biến bằng $0$), đưa về bất đẳng thức hai biến.

*Chú ý:* Hàm bậc nhất, hàm phân thức bậc nhất trên bậc nhất đạt cả min và max trên $[a; b]$ tại hai đầu mút; hàm bậc hai đạt min tại đầu mút nếu hệ số bậc hai âm, đạt max tại đầu mút nếu hệ số bậc hai dương.

## B. ÁP DỤNG VÀO CHỨNG MINH BẤT ĐẲNG THỨC

**Bài toán 1 (BĐT Schur).** *Chứng minh với mọi số thực không âm $a, b, c$ ta luôn có:*
$$a^3 + b^3 + c^3 + 3abc \ge ab(a + b) + bc(b + c) + ac(a + c).$$

**Lời giải.** Viết lại thành $f(r) = 9r + p^3 - 4pq \ge 0$. Đây là hàm bậc nhất theo $r$ có hệ số dương nên đạt min khi $r$ đạt GTNN (một biến bằng $0$ hoặc hai biến bằng nhau):
- TH1: $a = 0 \Rightarrow b^3 + c^3 \ge bc(b + c) \Leftrightarrow (b + c)(b - c)^2 \ge 0$ (đúng).
- TH2: $b = c \Rightarrow a^3 + 2b^3 + 3ab^2 \ge 2ab(a + b) + 2b^3 \Leftrightarrow a(a - b)^2 \ge 0$ (đúng).

Dấu bằng xảy ra khi $a = b = c$ hoặc $a = 0, b = c$ và các hoán vị.

---

**Bài toán 2 (Iran 1996).** *Chứng minh với mọi số thực không âm $a, b, c$ ta luôn có:*
$$\frac{1}{(a + b)^2} + \frac{1}{(b + c)^2} + \frac{1}{(a + c)^2} \ge \frac{9}{4(ab + bc + ac)}.$$

**Chứng minh.** Chuẩn hóa $ab + bc + ac = 3$. BĐT tương đương:
$$4(p^2 - 3)^2 + 34pr - 27p^2 - 3r^2 \ge 0.$$
Hàm $f(r) = -3r^2 + 34pr + 4(p^2 - 3)^2 - 27p^2$ có hệ số của $r^2$ bằng $-3 < 0$ nên đạt min tại $r_{\max}$ hoặc $r_{\min}$:
- TH1 ($a = 0$): Cần chứng minh $\dfrac{b^2 + c^2}{bc} + \dfrac{bc}{(b + c)^2} \ge \dfrac{9}{4}$. Ta có $\text{VT} \ge \dfrac{(b+c)^2}{2bc} + \dfrac{bc}{(b+c)^2} = \dfrac{t}{2} + \dfrac{1}{t} \ge \dfrac{9}{4}$ với $t = \dfrac{(b+c)^2}{bc} \ge 4$.
- TH2 ($b = c$): Cần chứng minh $\dfrac{2}{(a+b)^2} + \dfrac{1}{4b^2} \ge \dfrac{9}{4(2ab+b^2)} \Leftrightarrow ab(a - b)^2 \ge 0$ (đúng).

Dấu bằng xảy ra khi $a = b = c$ hoặc $a = 0, b = c$ và các hoán vị.

---

**Bài toán 3 (Việt Nam MO 2024).** *Tìm số thực dương $k$ lớn nhất sao cho bất đẳng thức*
$$\frac{1}{kab + c^2} + \frac{1}{kbc + a^2} + \frac{1}{kca + b^2} \ge \frac{k + 3}{a^2 + b^2 + c^2}$$
*đúng với mọi bộ ba số thực dương $a, b, c$ thỏa mãn $a^2 + b^2 + c^2 = 2(ab + bc + ca)$.*

**Lời giải.** Chuẩn hóa $a^2 + b^2 + c^2 = 2 \Rightarrow ab + bc + ca = 1$ và $a + b + c = 2$. Cho $a = b = \dfrac{1}{3}, c = \dfrac{4}{3}$ suy ra $k \le 2$.

Với $k = 2$, biến đổi tương đương theo $p = 2, q = 1, r$ đưa về $f(r) = 27r^2 - 4r \le 0$. Vì hệ số của $r^2$ là $27 > 0$ nên $f(r)$ đạt max khi có hai biến bằng nhau ($b = c$). Khi đó với $a^2 + 2b^2 = 2(2ab + b^2)$ cần chứng minh:
$$\frac{2}{2ab + b^2} + \frac{1}{2b^2 + a^2} \ge \frac{5}{a^2 + 2b^2} \Leftrightarrow \frac{1}{2b^2 + a^2} \ge \frac{1}{a^2 + 2b^2}$$
(luôn đúng). Vậy $k_{\max} = 2$.

---

**Bài toán 4 (VMO 1996).** *Cho $a, b, c > 0$ thỏa mãn $a + b + c + abc = 4$. Chứng minh $a + b + c \ge ab + bc + ac$.*

**Lời giải.** Viết lại $f(r) = r + q - 4 \le 0$. Đây là hàm bậc nhất theo $r$ có hệ số dương nên đạt max khi có hai biến bằng nhau ($b = c$). Với $a = \dfrac{4 - 2b}{1 + b^2}$ ($0 < b < 2$), BĐT trở thành $(b - 1)^2(b - 2) \le 0$ (đúng). Dấu bằng xảy ra khi $a = b = c = 1$.

---

**Bài toán 5 (IMO 1984).** *Cho các số thực không âm $x, y, z$ thỏa $x + y + z = 1$. Chứng minh*
$$0 \le xy + yz + xz - 2xyz \le \frac{7}{27}.$$

**Lời giải.** $f(r) = -2r + q$ là hàm bậc nhất theo $r$ nên đạt min, max khi một biến bằng $0$ hoặc hai biến bằng nhau:
- TH1 ($z = 0$): $0 \le xy \le \dfrac{(x+y)^2}{4} = \dfrac{1}{4} < \dfrac{7}{27}$.
- TH2 ($y = z, x = 1 - 2y, y \in [0; \frac{1}{2}]$): $2xy + y^2 - 2xy^2 = 2xy(1 - y) + y^2 \ge 0$; và $g(y) = 4y^3 - 5y^2 + 2y - \dfrac{7}{27} \le g\left(\dfrac{1}{3}\right) = 0$.

---

**Bài toán 6 (Moldova TST 2005).** *Chứng minh rằng nếu $a, b, c > 0$ và $a^4 + b^4 + c^4 = 3$ thì*
$$\frac{1}{4 - ab} + \frac{1}{4 - bc} + \frac{1}{4 - ac} \le 1.$$

**Lời giải.** Quy đồng mẫu số đưa về $f(r) = r^2 - 3rp + 8q - 16 \le 0$. Hệ số của $r^2$ dương nên đạt max khi hai biến bằng nhau ($b = c$, $a^4 + 2b^4 = 3$). Khi đó:
$$\frac{2}{4 - ab} + \frac{1}{4 - b^2} \le \frac{1}{4 - a^2} + \frac{2}{4 - b^2}.$$
Đặt $a^2 = x, b^2 = y$ ($x^2 + 2y^2 = 3$), đưa về khảo sát $g(y) = \sqrt{3 - 2y^2}(y - 2) + 4 - 3y \ge g(1) = 0$. Dấu bằng khi $a = b = c = 1$.

---

**Bài toán 7.** *Cho $a, b, c \ge 0$ có tổng bằng $1$. Tìm giá trị nhỏ nhất của*
$$\frac{a}{1 + b^2 + c^2} + \frac{b}{1 + a^2 + c^2} + \frac{c}{1 + a^2 + b^2}.$$

**Lời giải.** Theo Bunyakovsky, ta tìm GTLN của $P = ab(a + b) + bc(b + c) + ac(a + c) + 1 = -3r + pq + 1$. Hệ số của $r$ âm nên $P$ đạt max khi $r$ đạt GTNN:
- TH1 ($a = 0, b + c = 1$): $P = bc + 1 \le \dfrac{5}{4}$.
- TH2 ($b = c, a = 1 - 2b$): $f(b) = 6b^3 - 6b^2 + 2b + 1 \le f\left(\dfrac{1}{2}\right) = \dfrac{5}{4}$.

Vậy GTNN của biểu thức là $\dfrac{4}{5}$, đạt được khi $a = 0, b = c = \dfrac{1}{2}$ và các hoán vị.

---

**Bài toán 8 (Vietnam TST 1996).** *Xét các số thực $a, b, c$. Tìm giá trị nhỏ nhất của*
$$f(a, b, c) = (a + b)^4 + (b + c)^4 + (c + a)^4 - \frac{4}{7}(a^4 + b^4 + c^4).$$

**Lời giải.** Biểu diễn qua $p, q, r$: $f(a, b, c) = -\dfrac{72}{7}pr + \dfrac{10}{7}p^4 - \dfrac{12}{7}p^2q + \dfrac{6}{7}q^2$. Nếu $p \ge 0$ (tương tự $p \le 0$ bằng đổi dấu), hàm bậc nhất theo $r$ đạt min khi có hai biến bằng nhau ($b = c$). Xét $f(a, b) = 2(a + b)^4 + (2b)^4 - \dfrac{4}{7}(a^4 + 2b^4) \ge 0$, vậy GTNN là $0$ khi $a = b = c = 0$.

---

**Bài toán 9.** *Cho $a, b, c > 0$ thỏa mãn $a^2 + b^2 + c^2 = 1$. Chứng minh*
$$\frac{a}{a^3 + bc} + \frac{b}{b^3 + ac} + \frac{c}{c^3 + ab} \ge 3.$$

**Lời giải.** Đặt $x = \dfrac{bc}{a}, y = \dfrac{ac}{b}, z = \dfrac{ab}{c}$ thì $xy + yz + xz = 1$ và BĐT trở thành $\dfrac{1}{yz + x} + \dfrac{1}{xz + y} + \dfrac{1}{xy + z} \ge 3 \Leftrightarrow f(r) = 3r^2 + r(3p^2 - 7p) + 2 - p \le 0$. Đạt max khi $y = z$ ($2xy + y^2 = 1$), thay $x = \dfrac{1 - y^2}{2y}$ dẫn tới $g(y) = -6y^5 + 15y^4 - 6y^3 - 6y^2 + 4y - 1 < 0$ trên $(0; 1)$. Dấu bằng không xảy ra.

---

**Bài toán 10 (VMO 2015).** *Xét các số thực không âm $a, b, c$. Chứng minh*
$$3(a^2 + b^2 + c^2) \ge (a + b + c)(\sqrt{ab} + \sqrt{bc} + \sqrt{ac}) + (a - b)^2 + (b - c)^2 + (c - a)^2 \ge (a + b + c)^2.$$

**Lời giải.** Đặt $\sqrt{a} = x, \sqrt{b} = y, \sqrt{c} = z$.
- *Vế trái:* tương đương $(x^2 + y^2 + z^2)^2 \ge (x^2 + y^2 + z^2)(xy + yz + xz)$ (hiển nhiên đúng).
- *Vế phải:* khai triển thành $f(r) = 12pr + p^4 - 3p^2q - 4q^2 \ge 0$, đạt min khi một biến bằng $0$ hoặc hai biến bằng nhau ($b = c \Rightarrow t(t - 1)^2(t + 4) \ge 0$ với $t = \sqrt{a/b}$). Có thể chứng minh vế phải trực tiếp bằng BĐT Schur bậc 4.

---

**Bài toán 11.** *Chứng minh với mọi số dương $a, b, c$:*
$$\frac{ab + bc + ac}{a^2 + b^2 + c^2} - \frac{abc}{a^3 + b^3 + c^3} \le \frac{2}{3}.$$

**Lời giải.** Viết lại $f(r) = \dfrac{q}{p^2 - 2q} - \dfrac{r}{3r + p^3 - 3pq} \le \dfrac{2}{3}$. Đây là hàm phân thức bậc nhất trên bậc nhất theo $r$ nên đạt max khi hai biến bằng nhau ($b = c$), quy về $(a - b)^4(a + b) \ge 0$ (đúng). Dấu bằng khi $a = b = c$.

## BÀI TẬP

**Bài toán 1.** Chứng minh với mọi số thực không âm $a, b, c$:
$$\frac{a^2 + b^2 + c^2}{ab + bc + ac} + \frac{8abc}{(a + b)(b + c)(a + c)} \ge 2.$$

**Bài toán 2 (Berkeley Math Circle).** Chứng minh với mọi số thực không âm $a, b, c$ thỏa mãn $ab + bc + ac = 1$:
$$\frac{1}{a + b} + \frac{1}{b + c} + \frac{1}{c + a} \ge \frac{5}{2}.$$

**Bài toán 3 (Marian Tetiva, Mircea Lascu, Gabriel Dospinescu).** Chứng minh với mọi số thực không âm $a, b, c$ thỏa mãn $ab + bc + ac = 1$:
$$a^2 + b^2 + c^2 + 2abc + 3 \ge (1 + a)(1 + b)(1 + c).$$

**Bài toán 4 (Đề thi tuyển sinh ĐH khối B năm 2010).** Xét các số thực không âm $a, b, c$ thỏa mãn $a + b + c = 1$. Tìm GTNN của biểu thức:
$$M = 3(a^2b^2 + b^2c^2 + a^2c^2) + 3(ab + bc + ac) + 2\sqrt{a^2 + b^2 + c^2}.$$

**Bài toán 5 (USA MO 2001).** Xét các số thực không âm $a, b, c$ thỏa mãn $a^2 + b^2 + c^2 + abc = 4$. Chứng minh rằng $abc + 2 \ge ab + bc + ac \ge abc$.

**Bài toán 6 (Singapore MO 2002).** Chứng minh với mọi số dương $a, b, c$ ta có $3(a^3 + b^3 + c^3)^2 \ge (a^2 + b^2 + c^2)^3$.

**Bài toán 7.** Giả sử $a, b, c$ là các số thực không âm thỏa mãn $ab + bc + ac = 3$. Tìm giá trị nhỏ nhất của $S = a + b + c + kabc$ với $k$ là một hằng số dương cho trước.

**Bài toán 8 (THPT chuyên KHTN, ĐHQG Hà Nội).** Chứng minh với mọi số thực dương $a, b, c$ có tổng bằng $3$:
$$\frac{a}{b^2(ca + 1)} + \frac{b}{c^2(ab + 1)} + \frac{c}{a^2(cb + 1)} \ge \frac{9}{(1 + abc)(ab + bc + ac)}.$$

**Bài toán 9.** Chứng minh với mọi số dương $a, b, c$ thỏa mãn $ab + bc + ac = 1$:
$$\sqrt{ab} + \sqrt{bc} + \sqrt{ac} - \frac{9}{4}abc \le \sqrt{2}.$$

**Bài toán 10.** Chứng minh với mọi số thực không âm $a, b, c$:
$$\sqrt{\frac{ab + bc + ac}{3} } \le \sqrt[3]{\frac{(a + b)(b + c)(a + c)}{8} }.$$

**Bài toán 11 (VMO 2002).** Chứng minh với mọi số thực bất kỳ $x, y, z$:
$$6(x + y + z)(x^2 + y^2 + z^2) \le 27xyz + 10(x^2 + y^2 + z^2)^{\frac{3}{2} }.$$
