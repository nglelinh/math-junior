---
layout: thtt_article
title: "Hệ phương trình đặc trưng của một dạng bất đẳng thức và ứng dụng"
slug: "05-he-phuong-trinh-dac-trung-cua-mot-dang-bat-dang-thuc-va-ung-dung"
section: "Chuẩn bị thi vào Đại học"
author: "Thái Văn Tài (GV THPT Phúc Trạch, Hương Khê, Hà Tĩnh)"
issue: 448
month: "10"
year: 2014
magazine_pages: "7–10"
pages: "7–10"
lang: vi
permalink: /thtt/448/05-he-phuong-trinh-dac-trung-cua-mot-dang-bat-dang-thuc-va-ung-dung/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/448/photos/header-dai-hoc.webp' | relative_url }}" alt="Chuẩn bị cho kì thi tốt nghiệp THPT và thi vào Đại học">
</figure>

Trong quá trình giải toán bất đẳng thức (BĐT) ta hay gặp dạng toán: Cho $x_i \in D$ ($i = 1, 2, \dots, n$) thỏa mãn $F_1(x_1, x_2, \dots, x_n) = r$. Chứng minh $F_2(x_1, x_2, \dots, x_n) \ge s$ $(*)$, trong đó $F_1(x_1, x_2, \dots, x_n) = \sum\limits_{i=1}^n f_1(x_i)$; $F_2(x_1, x_2, \dots, x_n) = \sum\limits_{i=1}^n f_2(x_i)$; $r, s \in \mathbb{R}$. Đẳng thức ở $(*)$ xảy ra $\Leftrightarrow x_1 = x_2 = \dots = x_n$ (điểm rơi: $x_1 = x_2 = \dots = x_n = x_0$).

BĐT $(*)$ sẽ được chứng minh nếu ta tìm được $\lambda, \mu \in \mathbb{R}$ sao cho:

$$F_2(x_1, x_2, \dots, x_n) \ge \lambda F_1(x_1, x_2, \dots, x_n) + \mu. \tag{1}$$

Nhưng bản chất của việc tìm $\lambda, \mu$ ở $(1)$ là việc xác định $\alpha, \beta \in \mathbb{R}$ sao cho: $f_2(x_i) \ge \alpha f_1(x_i) + \beta$ $(2)$, $\forall x_i \in D; i = 1, 2, \dots, n$.

Ta sẽ nghĩ tới việc đưa BĐT $(2)$ về dạng tương đương: $(2) \Leftrightarrow f(x_i) \ge 0$ ($\forall x_i \in D; i = 1, 2, \dots, n$). Và ta xét BĐT $f(x) \ge 0$ $(3)$ với điểm rơi $x = x_0$. BĐT $(3)$ là BĐT một biến được chứng minh thông dụng, thường dùng phương pháp biến đổi tương đương đưa $(3)$ về dạng $(x - x_0)^2 h(x) \ge 0$. Tuy nhiên sẽ khó khăn khi $\alpha, \beta$ là hai số thực chưa biết trong biểu thức $f(x)$. Bài viết này trình bày cách xác định $\alpha, \beta$ trong BĐT $(3)$.

Ta sẽ sử dụng tính chất quan trọng sau có trong sách Giải tích 12: *Nếu hàm số $f(x)$ có đạo hàm trên khoảng $(a; b)$ và đạt cực đại hoặc cực tiểu tại $x_0 \in (a; b)$ thì $f'(x_0) = 0$.*

Trở lại BĐT $(3)$: $f(x) \ge 0$ với điểm rơi $x = x_0$, kết hợp với tính chất trên ta thu được hệ sau:

$$\begin{cases} f(x_0) = 0 \\ f'(x_0) = 0. \end{cases} \tag{I}$$

Ta gọi hệ $(I)$ là *hệ phương trình đặc trưng (HPTĐT)* của BĐT $(3)$. Ta sẽ sử dụng hệ $(I)$ để giải một số bài toán BĐT sau.

---

**Bài toán 1** *(Poland 1997).* *Cho các số thực $a, b, c$ thỏa mãn $a, b, c \ge -\dfrac{3}{4}$ và $a + b + c = 1$. Chứng minh rằng:*

$$\frac{a}{1 + a^2} + \frac{b}{1 + b^2} + \frac{c}{1 + c^2} \le \frac{9}{10}.$$

**Lời giải.** Nhận thấy đẳng thức xảy ra khi $a = b = c = \dfrac{1}{3}$. Ta sẽ tìm $\alpha, \beta$ sao cho:

$$\frac{x}{1 + x^2} \le \alpha x + \beta \quad \left(\text{đúng } \forall x \ge -\frac{3}{4}\right) \Leftrightarrow \alpha x^3 + \beta x^2 + x(\alpha - 1) + \beta \ge 0 \tag{*}$$

(điểm rơi $x = \dfrac{1}{3}$). HPTĐT:

$$\begin{cases} \alpha\left(\dfrac{1}{3}\right)^3 + \beta\left(\dfrac{1}{3}\right)^2 + \dfrac{1}{3}(\alpha - 1) + \beta = 0 \\ 3\alpha\left(\dfrac{1}{3}\right)^2 + 2\beta\left(\dfrac{1}{3}\right) + \alpha - 1 = 0 \end{cases} \Leftrightarrow \begin{cases} \alpha + 3\beta = \dfrac{9}{10} \\ 2\alpha + \beta = \dfrac{3}{2} \end{cases} \Leftrightarrow \begin{cases} \alpha = \dfrac{36}{50} \\ \beta = \dfrac{3}{50}. \end{cases}$$

Khi đó $(*) \Leftrightarrow 36x^3 + 3x^2 - 14x + 3 \ge 0 \Leftrightarrow (3x - 1)^2(4x + 3) \ge 0$ (đúng $\forall x \ge -\dfrac{3}{4}$). Đẳng thức xảy ra $\Leftrightarrow x = \dfrac{1}{3}$ hoặc $x = -\dfrac{3}{4}$.

Do đó ta có $\dfrac{x}{1 + x^2} \le \dfrac{36}{50}x + \dfrac{3}{50}$ ($\forall x \ge -\dfrac{3}{4}$). Thay $x$ lần lượt bởi $a, b, c$ rồi cộng theo vế ta được:

$$\frac{a}{1 + a^2} + \frac{b}{1 + b^2} + \frac{c}{1 + c^2} \le \frac{36}{50}(a + b + c) + 3 \cdot \frac{3}{50} = \frac{9}{10}.$$

Đẳng thức xảy ra $\Leftrightarrow a = b = c = \dfrac{1}{3}$.

---

**Bài toán 2.** *Chứng minh với mọi số thực dương $a, b, c$ ta luôn có:*

$$a\sqrt{\frac{b^4 + c^4}{b(b + c)}} + b\sqrt{\frac{c^4 + a^4}{c(c + a)}} + c\sqrt{\frac{a^4 + b^4}{a(a + b)}} \ge ab + bc + ca.$$

**Lời giải.** Ta tìm $\alpha, \beta \ge 0$ sao cho:

$$\sqrt{\frac{a^4 + b^4}{a^3 b^2(a + b)}} \ge \frac{\alpha}{b} + \frac{\beta}{a} \quad (\text{đúng } \forall a, b > 0)$$

$$\Rightarrow a^4 + b^4 \ge (a^2 + ab)(\alpha^2 a^2 + 2\alpha\beta ab + \beta^2 b^2)$$

$$\Leftrightarrow f(a) = a^4(1 - \alpha^2) - a^3 b(\alpha^2 + 2\alpha\beta) - a^2 b^2(\beta^2 + 2\alpha\beta) - \beta^2 ab^3 + b^4 \ge 0 \tag{*}$$

(điểm rơi $a = b$). HPTĐT $\begin{cases} f(b) = 0 \\ f'(b) = 0 \end{cases}$:

$$\begin{cases} (1 - \alpha^2)b^4 - (\alpha^2 + 2\alpha\beta)b^4 - (\beta^2 + 2\alpha\beta)b^4 - \beta^2 b^4 + b^4 = 0 \\ 4(1 - \alpha^2)b^3 - 3(\alpha^2 + 2\alpha\beta)b^3 - 2(\beta^2 + 2\alpha\beta)b^3 - \beta^2 b^3 = 0 \end{cases} \Rightarrow \begin{cases} \alpha = \dfrac{1}{4} \\ \beta = \dfrac{3}{4}. \end{cases}$$

Khi đó $(*) \Leftrightarrow 15a^4 - 7a^3 b - 15a^2 b^2 - 9ab^3 + 16b^4 \ge 0 \Leftrightarrow (a - b)^2(15a^2 + 23ab + 16b^2) \ge 0$ (đúng $\forall a, b > 0$). Đẳng thức xảy ra $\Leftrightarrow a = b$. Do đó

$$\sqrt{\frac{a^4 + b^4}{a^3 b^2(a + b)}} \ge \frac{1}{4} \cdot \frac{1}{b} + \frac{3}{4} \cdot \frac{1}{a}.$$

Tương tự cho các cặp $(b, c); (c, a)$ rồi cộng theo vế ta được:

$$\sqrt{\frac{b^4 + c^4}{b^3 c^2(b + c)}} + \sqrt{\frac{c^4 + a^4}{c^3 a^2(c + a)}} + \sqrt{\frac{a^4 + b^4}{a^3 b^2(a + b)}} \ge \frac{1}{a} + \frac{1}{b} + \frac{1}{c}$$

$$\Leftrightarrow a\sqrt{\frac{b^4 + c^4}{b(b + c)}} + b\sqrt{\frac{c^4 + a^4}{c(c + a)}} + c\sqrt{\frac{a^4 + b^4}{a(a + b)}} \ge ab + bc + ca.$$

Đẳng thức xảy ra $\Leftrightarrow a = b = c$.

*Nhận xét.* Như vậy ta có thể sử dụng HPTĐT đối với các BĐT với điểm rơi là các biến với điều kiện sau khi biến đổi đưa về BĐT $f(a, b) \ge 0$ thỏa mãn tổng số mũ của $a$ và $b$ ở tất cả các số hạng của $f(a, b)$ đều bằng nhau.

---

**Bài toán 3** *(Đề thi HSG toán 12 tỉnh Hà Tĩnh năm học 2008–2009).* *Cho các số thực không âm $x, y, z$ thỏa mãn $x + y + z = 1$. Tìm giá trị nhỏ nhất của biểu thức:*

$$P = \sqrt{\frac{1 - x}{1 + x}} + \sqrt{\frac{1 - y}{1 + y}} + \sqrt{\frac{1 - z}{1 + z}}.$$

**Lời giải.** Dự đoán $\min P = 2$, đạt được khi $x = y = 0; z = 1$. Ta tìm $\alpha, \beta$ sao cho $\sqrt{\dfrac{1 - x}{1 + x}} \ge \alpha x + \beta$ $(1)$ với mọi $x \in [0; 1]$ và $\alpha x + \beta \ge 0$. Khi đó

$$(1) \Leftrightarrow 1 - x \ge (1 + x)(\alpha^2 x^2 + 2\alpha\beta x + \beta^2) \Leftrightarrow f(x) = -\alpha^2 x^3 - x^2(\alpha^2 + 2\alpha\beta) - x(1 + 2\alpha\beta + \beta^2) + 1 - \beta^2 \ge 0 \tag{*}$$

(điểm rơi $x = 0$). HPTĐT: $\begin{cases} f(0) = 0 \\ f'(0) = 0 \end{cases} \Leftrightarrow \begin{cases} 1 - \beta^2 = 0 \\ 1 + 2\alpha\beta + \beta^2 = 0 \end{cases} \Leftrightarrow \begin{cases} \alpha = -1 \\ \beta = 1 \end{cases}$ hoặc $\begin{cases} \alpha = 1 \\ \beta = -1 \end{cases}$ (loại vì $\alpha x + \beta = x - 1 \le 0$).

Trường hợp $\alpha = -1, \beta = 1$ thỏa mãn vì $\alpha x + \beta = -x + 1 \ge 0, \forall x \in [0; 1]$. Khi đó $(*) \Leftrightarrow -x^3 + x^2 \ge 0 \Leftrightarrow x^2(1 - x) \ge 0$ (đúng $\forall x \in [0; 1]$). Do đó $\sqrt{\dfrac{1 - x}{1 + x}} \ge -x + 1, \forall x \in [0; 1]$. Tương tự cho $y, z$ và cộng theo vế ta được $P \ge -(x + y + z) + 3 = 2$. Vậy $\min P = 2$, đạt được khi $(x, y, z) = (0, 0, 1)$ hoặc các hoán vị.

---

**Bài toán 4.** *Cho $x, y, z$ là các số thực không âm thỏa mãn $x + y + z = 1$. Chứng minh rằng:*

$$\sqrt{\frac{1}{2} + 3x + x^3} + \sqrt{\frac{1}{2} + 3y + y^3} + \sqrt{\frac{1}{2} + 3z + z^3} \ge \frac{5\sqrt{2}}{2}.$$

**Lời giải.** Nhận thấy đẳng thức xảy ra khi $(x, y, z) = (1, 0, 0)$. Ta tìm $\alpha, \beta \ge 0$ sao cho

$$\sqrt{\frac{1}{2} + 3x + x^3} \ge \alpha x + \beta \quad (\forall x \in [0; 1]) \Rightarrow f(x) = x^3 - \alpha^2 x^2 + x(3 - 2\alpha\beta) + \frac{1}{2} - \beta^2 \ge 0 \tag{*}$$

(điểm rơi $x = 1$). HPTĐT:

$$\begin{cases} 1 - \alpha^2 + 3 - 2\alpha\beta + \dfrac{1}{2} - \beta^2 = 0 \\ 3 - 2\alpha^2 + 3 - 2\alpha\beta = 0 \end{cases} \Rightarrow \begin{cases} \alpha = \sqrt{2} \\ \beta = \dfrac{1}{\sqrt{2}}. \end{cases}$$

Khi đó $(*) \Leftrightarrow x^3 - 2x^2 + x \ge 0 \Leftrightarrow x(x - 1)^2 \ge 0$ (đúng $\forall x \in [0; 1]$). Do đó $\sqrt{\dfrac{1}{2} + 3x + x^3} \ge \sqrt{2}x + \dfrac{1}{\sqrt{2}}$ ($\forall x \in [0; 1]$). Tương tự cho $y, z$ rồi cộng theo vế ta được:

$$\sqrt{\frac{1}{2} + 3x + x^3} + \sqrt{\frac{1}{2} + 3y + y^3} + \sqrt{\frac{1}{2} + 3z + z^3} \ge \sqrt{2}(x + y + z) + 3 \cdot \frac{1}{\sqrt{2}} = \frac{5\sqrt{2}}{2}.$$

Đẳng thức xảy ra $\Leftrightarrow (x, y, z) = (0, 0, 1)$ hoặc các hoán vị.

## Bài tập đề nghị

1. *(China MO 2005)* Cho các số thực không âm $a, b, c$ thỏa mãn $a + b + c = 1$. Chứng minh rằng $10(a^3 + b^3 + c^3) - 9(a^5 + b^5 + c^5) \ge 1$.
2. *(Japan MO 2002)* Cho $a, b, c$ là các số thực dương. Chứng minh rằng $\dfrac{(b + c - a)^2}{(b + c)^2 + a^2} + \dfrac{(c + a - b)^2}{(c + a)^2 + b^2} + \dfrac{(a + b - c)^2}{(a + b)^2 + c^2} \ge \dfrac{3}{5}$.
3. Cho $a, b, c$ là các số thực dương. Chứng minh bất đẳng thức $\dfrac{a^4}{a^3 + b^3} + \dfrac{b^4}{b^3 + c^3} + \dfrac{c^4}{c^3 + a^3} \ge \dfrac{a + b + c}{2}$.
4. *(MOP)* Cho các số thực dương $a_1, a_2, \dots, a_n$ thỏa mãn $a_1 + a_2 + \dots + a_n = \dfrac{1}{a_1} + \dfrac{1}{a_2} + \dots + \dfrac{1}{a_n}$. Chứng minh rằng $\dfrac{1}{n - 1 + a_1} + \dfrac{1}{n - 1 + a_2} + \dots + \dfrac{1}{n - 1 + a_n} \le 1$.
5. Cho các số thực không âm $x, y, z$ thỏa mãn $x + y + z = 3$. Tìm giá trị lớn nhất *(hoặc nhỏ nhất, theo biến tương ứng $x, y, z$)* của biểu thức $P = \sqrt{\dfrac{1}{3} + 2x + x^3} + \sqrt{\dfrac{1}{3} + 2y + y^3} + \sqrt{\dfrac{1}{3} + 2z + z^3}$. *(Bản in gốc ghi nhầm cả ba căn là $x$.)*
6. Cho $a, b, c$ là các số thực dương. Chứng minh:
   a) $\sqrt[3]{\dfrac{a^4 + 2b^4}{2a + b}} + \sqrt[3]{\dfrac{b^4 + 2c^4}{2b + c}} + \sqrt[3]{\dfrac{c^4 + 2a^4}{2c + a}} \ge a + b + c$.
   b) $\sqrt{a^2 + \dfrac{1}{c}} + \sqrt{c^2 + \dfrac{1}{b}} + \sqrt{b^2 + \dfrac{1}{a}} \le \sqrt{1 + \dfrac{1}{abc}}(a + b + c)$.
   c) $a\sqrt{1 + b^2 c} + b\sqrt{1 + c^2 a} + c\sqrt{1 + a^2 b} \le \sqrt{1 + abc}(a + b + c)$.
7. *(CWMO 2005)* Cho các số thực dương $a, b, c, d, e$ thỏa mãn $\dfrac{1}{4 + a} + \dfrac{1}{4 + b} + \dfrac{1}{4 + c} + \dfrac{1}{4 + d} + \dfrac{1}{4 + e} = 1$. Chứng minh rằng $\dfrac{a}{4 + a^2} + \dfrac{b}{4 + b^2} + \dfrac{c}{4 + c^2} + \dfrac{d}{4 + d^2} + \dfrac{e}{4 + e^2} \le 1$.
8. Cho $a_i$ với $i = \overline{1, k}$ là các số thực dương; $m, n$ là các số nguyên dương. Chứng minh:
   a) Nếu $m \ge \dfrac{3}{2}n$ thì $\dfrac{a_1^m}{a_1^n + a_2^n} + \dfrac{a_2^m}{a_2^n + a_3^n} + \dots + \dfrac{a_k^m}{a_k^n + a_1^n} \ge \dfrac{1}{2}(a_1^{m-n} + a_2^{m-n} + \dots + a_k^{m-n})$.
   b) Nếu $m \le \dfrac{1}{2}n$ thì $\dfrac{a_1^m}{a_1^n + a_2^n} + \dfrac{a_2^m}{a_2^n + a_3^n} + \dots + \dfrac{a_k^m}{a_k^n + a_1^n} \le \dfrac{1}{2}(a_1^{m-n} + a_2^{m-n} + \dots + a_k^{m-n})$.
