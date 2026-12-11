---
layout: thtt_article
title: "Giải bài kì trước (Các bài của số 400)"
slug: "11-giai-bai-ky-truoc-400"
section: "Giải bài kì trước"
author: "Ban Biên tập Toán học và Tuổi trẻ"
issue: 404
month: "02"
year: 2011
magazine_pages: "18–26"
pages: "18–26"
lang: vi
permalink: /thtt/404/11-giai-bai-ky-truoc-400/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/404/photos/header-giai-bai-ky-truoc.webp' | relative_url }}" alt="Giải bài kỳ trước">
</figure>

### Bài T1/400

*Cho $A = \dfrac{1}{4} \cdot \dfrac{3}{6} \cdot \dfrac{5}{8} \cdots \dfrac{995}{998} \cdot \dfrac{997}{1000}$ và $B = \dfrac{2}{5} \cdot \dfrac{4}{7} \cdot \dfrac{6}{9} \cdots \dfrac{996}{999} \cdot \dfrac{998}{1001}$.*
1) *So sánh $A$ và $B$;*
2) *Chứng minh rằng $A < \dfrac{1}{12900}$.*

**Lời giải.**

1) Chú ý rằng với $0 < a < b$, ta có $ab + a < ab + b$ hay $\dfrac{a}{b} < \dfrac{a + 1}{b + 1}$. Các tích $A$ và $B$ đều có $499$ thừa số và theo chú ý trên thì $\dfrac{1}{4} < \dfrac{2}{5};\; \dfrac{3}{6} < \dfrac{4}{7};\; \ldots;\; \dfrac{997}{1000} < \dfrac{998}{1001}$. Do đó $A < B$.

2) Vì $A < B$ nên $A^2 < A \cdot B$. Lại có

$$AB = \frac{1 \times 2 \times 3}{999 \times 1000 \times 1001} < \frac{1}{16650 \times 10000} < \frac{1}{12900^2}.$$

Từ đó thu được $A < \dfrac{1}{12900}$. $\blacksquare$ *(Việt Hải)*

---

### Bài T2/400

*Cho tam giác $ABC$, đường trung tuyến $BM$ và đường phân giác $CD$ cắt nhau tại $J$ thỏa mãn điều kiện $JB = JC$. Từ $A$ kẻ $AH$ vuông góc với cạnh $BC$. Chứng minh rằng $JM = JH$.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/404/figures/11-t2-400.svg' | relative_url }}" alt="Hình vẽ Bài T2/400">
  <figcaption>Hình vẽ Bài T2/400</figcaption>
</figure>

Ta có $MA = MC = MH$ suy ra $\widehat{H_1} = \widehat{C_1} + \widehat{C_2}$ $(1)$.

Vì $\widehat{H_1}$ là góc ngoài của tam giác $BHM$ nên $\widehat{H_1} = \widehat{B_1} + \widehat{M_1}$ $(2)$.

Mặt khác $\widehat{B_1} = \widehat{C_2}$ nên $\widehat{B_1} = \widehat{C_1} = \widehat{C_2}$ $(3)$.

Từ $(1), (2), (3)$ suy ra $\widehat{B_1} = \widehat{M_1}$, dẫn đến $BH = HM = MC$.

Xét hai tam giác $BHJ$ và $CMJ$ có $BJ = CJ$, $\widehat{B_1} = \widehat{C_1}$, $BH = MC$. Do đó $\triangle BHJ = \triangle CMJ$ (c.g.c), suy ra $JH = JM$ (đpcm). $\blacksquare$ *(Nguyễn Xuân Bình)*

---

### Bài T3/400

*Giả sử $n \in \mathbb{N}, n \ge 2$. Xét các số tự nhiên $a_n = \underbrace{11\ldots 1}_{n \text{ chữ số } 1}$. Chứng minh rằng nếu $a_n$ là một số nguyên tố thì $n$ là ước của $a_n - 1$.*

**Lời giải.**

**Cách 1.** Đặt $a_n = p$, ta có $p = \dfrac{10^n - 1}{9}$ suy ra $10^n - 1 \;\vdots\; p$ $(1)$. Vì $(p, 10) = 1$ nên theo định lí Fermat nhỏ ta có $10^{p - 1} - 1 \;\vdots\; p$ $(2)$.

Để ý rằng $p - 1 > n$ nên ta có thể viết $p - 1 = nq + r$ với $q, r \in \mathbb{N}$, $q > 0, r < n$. Nếu $p - 1$ không chia hết cho $n$ thì $r > 0$. Từ $(2)$ có $10^{nq + r} - 1 \;\vdots\; p \Rightarrow 10^r(10^{nq} - 1) + 10^r - 1 \;\vdots\; p$ $(3)$. Do $(1)$ và $10^{nq} - 1 \;\vdots\; (10^n - 1)$ nên $10^{nq} - 1 \;\vdots\; p$. Từ $(3)$ suy ra $10^r - 1 \;\vdots\; p$ hay $9 \cdot \underbrace{11\ldots 1}_{r \text{ chữ số } 1} \;\vdots\; p$, vô lí vì $0 < 9 < p$ và $0 < \underbrace{11\ldots 1}_{r} < p$, $p$ nguyên tố. Vậy $p - 1 \;\vdots\; n$ hay $a_n - 1 \;\vdots\; n$.

**Cách 2.** *(Theo đa số các bạn)* Trước hết ta chứng minh: nếu $a_n$ là số nguyên tố thì $n$ là số nguyên tố (vì nếu $n = bq$ với $1 < b, q < n$ thì $a_n \;\vdots\; a_q$, vô lí). Ta có $a_n - 1 = \dfrac{10^n - 10}{9} \Rightarrow 10^n - 10 \;\vdots\; 9$ $(4)$. Theo định lí Fermat nhỏ thì $10^n - 10 \;\vdots\; n$ $(5)$. Với $n = 3$ thì $a_3 = 111 \;\vdots\; 3$ (loại). Với $n \ne 3$, $n$ nguyên tố nên $(n, 9) = 1$. Từ $(4)$ và $(5)$ suy ra $10^n - 10 \;\vdots\; 9n$, hay $a_n - 1 = \dfrac{10^n - 10}{9} \;\vdots\; n$. $\blacksquare$ *(Trần Hữu Nam)*

---

### Bài T4/400

*Cho bốn số $a, b, c, d$ thuộc $\left(0; \dfrac{1}{2}\right]$. Chứng minh rằng*

$$\left(\frac{a + b + c + d}{4 - a - b - c - d}\right)^4 \ge \frac{abcd}{(1 - a)(1 - b)(1 - c)(1 - d)}. \qquad (*)$$

**Lời giải.** Trước hết ta chứng minh: với $x, y \in \left(0; \dfrac{1}{2}\right]$, ta luôn có

$$\left(\frac{x + y}{2 - x - y}\right)^2 \ge \frac{xy}{(1 - x)(1 - y)}. \qquad (1)$$

Thật vậy, $(1) \Leftrightarrow (x + y)^2(1 - x)(1 - y) \ge xy(2 - x - y)^2 \Leftrightarrow (1 - x - y)(x - y)^2 \ge 0$, luôn đúng vì $1 - x - y \ge 0$ và $(x - y)^2 \ge 0$. Đẳng thức xảy ra khi và chỉ khi $x = y$.

Áp dụng $(1)$ cho $(a, b)$ và $(c, d)$ rồi nhân theo vế ta được

$$\left(\frac{(a + b)(c + d)}{(2 - a - b)(2 - c - d)}\right)^2 \ge \frac{abcd}{(1 - a)(1 - b)(1 - c)(1 - d)}. \qquad (5)$$

Đặt $x = \dfrac{a + b}{2}$, $y = \dfrac{c + d}{2}$ thì $0 < x, y \le \dfrac{1}{2}$. Áp dụng $(1)$ một lần nữa, ta có

$$\left(\frac{a + b + c + d}{4 - a - b - c - d}\right)^4 \ge \left(\frac{(a + b)(c + d)}{(2 - a - b)(2 - c - d)}\right)^2. \qquad (6)$$

Kết hợp $(5)$ và $(6)$ ta được $(*)$. Đẳng thức xảy ra khi $a = b = c = d \in \left(0; \dfrac{1}{2}\right]$. $\blacksquare$ *(Phạm Thị Bạch Ngọc)*

---

### Bài T5/400

*Cho hình vuông $ABCD$ cạnh $a$, $M$ là điểm tùy ý trên cạnh $AB$ ($M \ne A, M \ne B$). Nối $MC$ cắt $BD$ tại $P$, $MD$ cắt $AC$ tại $Q$. Tìm giá trị lớn nhất của diện tích tam giác $MPQ$ và giá trị nhỏ nhất của diện tích tứ giác $CPQD$.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/404/figures/11-t5-400.svg' | relative_url }}" alt="Hình vẽ Bài T5/400">
  <figcaption>Hình vẽ Bài T5/400</figcaption>
</figure>

Ta thấy $S_{MCD} = \dfrac{1}{2}a^2$ và $\dfrac{S_{MCD}}{S_{MPQ}} = \dfrac{MD}{MQ} \cdot \dfrac{MC}{MP}$ $(*)$.

Vì $AB \parallel CD$ nên theo định lí Thales:

$$\frac{MD}{MQ} = 1 + \frac{QD}{MQ} = 1 + \frac{DC}{AM} = \frac{AM + a}{AM}; \qquad \frac{MC}{MP} = 1 + \frac{PC}{MP} = 1 + \frac{DC}{MB} = \frac{MB + a}{MB}.$$

Thay vào $(*)$ ta được

$$\frac{S_{MCD}}{S_{MPQ}} = \frac{(AM + a)(MB + a)}{AM \cdot MB} = 1 + \frac{2a^2}{AM \cdot MB} \ge 1 + \frac{2a^2}{\left(\frac{AM + MB}{2}\right)^2} = 9.$$

Do đó $S_{MPQ} \le \dfrac{1}{9}S_{MCD} = \dfrac{1}{18}a^2$, và $S_{CPQD} = S_{MCD} - S_{MPQ} \ge \dfrac{1}{2}a^2 - \dfrac{1}{18}a^2 = \dfrac{4}{9}a^2$.

Dấu bằng xảy ra khi $AM = MB$ hay $M$ là trung điểm của $AB$. Từ đó $\max S_{MPQ} = \dfrac{1}{18}a^2$ và $\min S_{CPQD} = \dfrac{4}{9}a^2$. $\blacksquare$ *(Phan Thị Minh Nguyệt)*

---

### Bài T6/400

*Giải phương trình $25x + 9\sqrt{9x^2 - 4} = \dfrac{2}{x} + \dfrac{18x}{x^2 + 1}$.*

**Lời giải.** Điều kiện $|x| \ge \dfrac{2}{3}$.
- Với $x \ge \dfrac{2}{3}$, PT tương đương $25 + \dfrac{9\sqrt{9x^2 - 4}}{x} = \dfrac{2}{x^2} + \dfrac{18}{x^2 + 1}$ $(1)$. Dễ thấy $\text{VT} > 25$, còn $\text{VP} \le \dfrac{9}{2} + \dfrac{162}{13} < 25$ nên vô nghiệm.
- Với $x \le -\dfrac{2}{3}$, PT tương đương $25 - 9\sqrt{9 - \dfrac{4}{x^2}} = \dfrac{2}{x^2} + \dfrac{18}{x^2 + 1}$ $(2)$. Đặt $\dfrac{1}{x^2} = t$ ($0 < t \le \dfrac{9}{4}$), PT $(2)$ trở thành

$$25 - 9\sqrt{9 - 4t} = 2t + \frac{18t}{1 + t} \Leftrightarrow 9 - 9\sqrt{9 - 4t} = 2t + \frac{18t}{1 + t} - 16$$

$$\Leftrightarrow \frac{36(t - 2)}{\sqrt{9 - 4t} + 1} = \frac{2(t - 2)(t + 4)}{t + 1} \Leftrightarrow (t - 2)\left(\frac{18}{\sqrt{9 - 4t} + 1} - \frac{t + 4}{t + 1}\right) = 0. \qquad (3)$$

Với $0 < t \le \dfrac{9}{4}$ có $\dfrac{18}{\sqrt{9 - 4t} + 1} \ge \dfrac{18}{4}$ và $\dfrac{t + 4}{t + 1} = 1 + \dfrac{3}{t + 1} < 4 < \dfrac{18}{4}$, nên $(3) \Leftrightarrow t = 2$. Suy ra $x = -\dfrac{\sqrt{2}}{2}$ (vì $x < 0$).

*Kết luận.* PT đã cho có một nghiệm $x = -\dfrac{\sqrt{2}}{2}$. $\blacksquare$ *(Nguyễn Thanh Hồng)*

---

### Bài T7/400

*Cho tam giác $ABC$ có tâm đường tròn nội tiếp là $I$ và trọng tâm là $G$. Gọi $R_1, R_2, R_3$ theo thứ tự là bán kính đường tròn ngoại tiếp các tam giác $IBC, ICA, IAB$. Gọi $R_1', R_2', R_3'$ tương ứng là bán kính đường tròn ngoại tiếp các tam giác $GBC, GCA, GAB$. Chứng minh rằng $R_1' + R_2' + R_3' \ge R_1 + R_2 + R_3$.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/404/figures/11-t7-400.svg' | relative_url }}" alt="Hình vẽ Bài T7/400">
  <figcaption>Hình vẽ Bài T7/400</figcaption>
</figure>

Đặt $BC = a, AC = b, AB = c$ và gọi $R$ là bán kính đường tròn ngoại tiếp tam giác $ABC$. Áp dụng định lí sin cho các tam giác $IBC$ và $ABC$ ta có $R_1 = \dfrac{a}{2\sin\widehat{BIC}} = \dfrac{2R\sin A}{2\sin\frac{B + C}{2}} = 2R\sin\dfrac{A}{2}$. Tương tự $R_2 = 2R\sin\dfrac{B}{2}$; $R_3 = 2R\sin\dfrac{C}{2}$. Từ đó

$$R_1 + R_2 + R_3 = 2R\left(\sin\frac{A}{2} + \sin\frac{B}{2} + \sin\frac{C}{2}\right) \le 3R. \qquad (1)$$

Mặt khác $S_{GBC} = \dfrac{1}{3}S_{ABC}$ nên $\dfrac{GB \cdot GC \cdot a}{4R_1'} = \dfrac{1}{3} \cdot \dfrac{abc}{4R} \Rightarrow \dfrac{R_1'}{3R} = \dfrac{GB \cdot GC}{bc}$. Tương tự, suy ra

$$\frac{R_1' + R_2' + R_3'}{3R} = \frac{GB \cdot GC}{bc} + \frac{GC \cdot GA}{ca} + \frac{GA \cdot GB}{ab}. \qquad (2)$$

Với các số thực $x, y, z$ và mọi điểm $M$, từ $(x\overrightarrow{MA} + y\overrightarrow{MB} + z\overrightarrow{MC})^2 \ge 0$ suy ra $(x + y + z)(xMA^2 + yMB^2 + zMC^2) \ge a^2yz + b^2xz + c^2xy$ $(3)$. Chọn $x = \dfrac{a}{MA}, y = \dfrac{b}{MB}, z = \dfrac{c}{MC}$ và rút gọn ta được

$$\frac{MA \cdot MB}{ab} + \frac{MB \cdot MC}{bc} + \frac{MC \cdot MA}{ca} \ge 1. \qquad (4)$$

Cho $M \equiv G$, kết hợp với $(2)$ ta thấy $R_1' + R_2' + R_3' \ge 3R$ $(5)$. Từ $(1)$ và $(5)$ suy ra $R_1 + R_2 + R_3 \le 3R \le R_1' + R_2' + R_3'$. Đẳng thức xảy ra khi và chỉ khi tam giác $ABC$ đều. $\blacksquare$ *(Hồ Quang Vinh)*

---

### Bài T8/400

*Cho hàm số $f: [a; b] \to \mathbb{R}$ ($0 < a < b$) liên tục trên đoạn $[a; b]$ và có đạo hàm trên khoảng $(a; b)$, $f(x) \ne 0$ với mọi $x \in (a; b)$. Chứng minh rằng tồn tại $c \in (a; b)$ sao cho $\dfrac{2}{a - c} < \dfrac{f'(c)}{f(c)} < \dfrac{2}{b - c}$.*

**Lời giải.** Xét hàm số $g(x) = (x - a)(x - b)f(x)$. Ta thấy $g(x)$ liên tục trên $[a; b]$, có đạo hàm $g'(x) = (x - a)(x - b)f'(x) + (2x - a - b)f(x)$ trên $(a; b)$ và $g(a) = g(b) = 0$.

Theo định lí Rolle, tồn tại $c \in (a; b)$ sao cho $g'(c) = 0 \Leftrightarrow (c - a)(c - b)f'(c) = (a - c + b - c)f(c)$. Từ đó $\dfrac{f'(c)}{f(c)} = \dfrac{1}{a - c} + \dfrac{1}{b - c}$. Mặt khác, vì $a < c < b$ nên $\dfrac{1}{a - c} < \dfrac{1}{b - c}$. Do đó $\dfrac{2}{a - c} < \dfrac{f'(c)}{f(c)} < \dfrac{2}{b - c}$ (đpcm). $\blacksquare$ *(Nguyễn Anh Dũng)*

---

### Bài T9/400

*Cho dãy số $(a_n)$ ($n = 1, 2, \ldots$) thỏa mãn $a_1 = 1$, $a_{n+1} = 1 + \dfrac{1}{a_n + 1}$ với mọi $n \in \mathbb{N}^*$. Chứng minh rằng $a_1^2 + a_2^2 + \cdots + a_{2010}^2 < 4020$.*

**Lời giải.** *(Theo bạn Nguyễn Ngọc Thiện, 11A1, THPT Thanh Miện I, Hải Dương)*

Từ giả thiết ta thấy $a_n \ge 1$ với mọi $n \ge 1$. Ta có công thức "lùi":

$$a_{n+1}^2 - 2 = \left(1 + \frac{1}{a_n + 1}\right)^2 - 2 = \frac{2 - a_n^2}{(a_n + 1)^2}.$$

Bởi vậy $a_{n+1}^2 > 2 \Leftrightarrow a_n^2 < 2$. Do $a_1 = 1$ suy ra $a_n^2 < 2$ nếu $n$ lẻ; $a_n^2 > 2$ nếu $n$ chẵn, và với mọi $n$ lẻ thì

$$a_{n+1}^2 - 2 = \frac{2 - a_n^2}{(a_n + 1)^2} < 2 - a_n^2 \Rightarrow a_n^2 + a_{n+1}^2 < 4.$$

Do đó $a_1^2 + a_2^2 + \cdots + a_{2010}^2 = (a_1^2 + a_2^2) + (a_3^2 + a_4^2) + \cdots + (a_{2009}^2 + a_{2010}^2) < 1005 \cdot 4 = 4020$. $\blacksquare$ *(Nguyễn Minh Đức)*

---

### Bài T10/400

*Cho tập hợp $A \subset \mathbb{R}$, ta định nghĩa tập $A + 1 = \{a + 1 \mid a \in A\}$. Hỏi có bao nhiêu tập con $A$ của tập $\{1, 2, \ldots, n\}$ ($n \ge 1, n \in \mathbb{N}$) sao cho $A \cup (A + 1) = \{1, 2, \ldots, n\}$?*

**Lời giải.** *(Theo bạn Trần Thị Hồng Nhung, 11 Toán 1, THPT chuyên Lê Hồng Phong, Nam Định)*

Với mỗi $n \in \mathbb{N}^*$, đặt $A_n = \{A \mid A \cup (A + 1) = \{1, 2, \ldots, n\}\}$ và $S_n = |A_n|$; dễ thấy $S_1 = 0$, $S_2 = 1$.

Xét $A_{n+1}$ ($n \ge 2$). Với mọi $A \in A_{n+1}$, ta thấy $n + 1 \notin A$ (nếu không thì $n + 2 \in A + 1$, vô lí) và $n \in A$ (nếu không thì $n + 1 \notin A + 1$, vô lí). Đặt $B = A \setminus \{n\} \subset \{1, 2, \ldots, n - 1\}$, thì $B + 1 = (A + 1) \setminus \{n + 1\}$. Vậy

$$A \in A_{n+1} \Leftrightarrow \left[\begin{array}{l} B \cup (B + 1) = \{1, 2, \ldots, n\} \quad (1) \\ B \cup (B + 1) = \{1, 2, \ldots, n - 1\} \quad (2). \end{array}\right.$$

Số tập $B$ thỏa $(1)$ là $S_n$; số tập $B$ thỏa $(2)$ là $S_{n-1}$. Vậy $S_{n+1} = S_n + S_{n-1}$, $S_1 = 0, S_2 = 1$. Từ đó tìm được

$$S_n = \frac{1}{\sqrt{5}}\left[\left(\frac{1 + \sqrt{5}}{2}\right)^{n-1} - \left(\frac{1 - \sqrt{5}}{2}\right)^{n-1}\right]. \quad \blacksquare$$

*(Đặng Hùng Thắng)*

---

### Bài T11/400

*Tìm tất cả các hàm $f: \mathbb{R}^+ \to \mathbb{R}^+$ thỏa mãn: với mọi $x, y \in \mathbb{R}^+$, ta luôn có $f(x) \cdot f(y) = \beta \cdot f(x + yf(x))$ $(1)$ (với $\beta \in \mathbb{R}, \beta > 1$ cho trước).*

**Lời giải.** *(Theo bạn Nguyễn Chí Linh, 11 Toán, THPT chuyên Biên Hòa, Hà Nam)*

Nếu $f(x) \equiv c$ thỏa $(1)$ thì $c = \beta$.

1. Ta chứng minh $f(x) \ge 1, \forall x \in \mathbb{R}^+$. Giả sử tồn tại $x_0 \in \mathbb{R}^+$ mà $f(x_0) \in (0; 1)$, thay $x = x_0, y = \dfrac{x_0}{1 - f(x_0)}$ vào $(1)$ được $f(x_0) = \beta > 1$ (vô lí).
2. Ta chứng minh $f(x) \ge \beta, \forall x \in \mathbb{R}^+$. Giả sử tồn tại $y_0 \in \mathbb{R}^+$ mà $f(y_0) \in (1; \beta)$, xét dãy $x_1 > 0$, $x_{n+1} = x_n + y_0 f(x_n)$. Từ $(1)$ có $f(x_{n+1}) = \left(\dfrac{f(y_0)}{\beta}\right)^n f(x_1) \to 0$ khi $n \to +\infty$, mâu thuẫn với $f(x) \ge 1$.
3. Kết hợp với $(1)$ suy ra $f(x) \le f(x + yf(x))$, tức $f$ không giảm trên $\mathbb{R}^+$. Nếu $f(x) > \beta, \forall x \in \mathbb{R}^+$ thì $f$ tăng ngặt; đổi vai trò $x, y$ trong $(1)$ suy ra $x + yf(x) = y + xf(y) \Rightarrow f(x) = \alpha x + 1$, không thỏa $(1)$.
4. Vậy tồn tại $x_1 \in \mathbb{R}^+$ để $f(x_1) = \beta$. Do $f$ không giảm nên $f(x) \equiv \beta$ với $x \in (0; x_1]$. Thay $x = y = x_1$ vào $(1)$ được $f((\beta + 1)x_1) = \beta$, suy ra $f(x) \equiv \beta$ trên $[x_1; (\beta + 1)x_1]$. Quy nạp suy ra $f(x) \equiv \beta, \forall x \in \mathbb{R}^+$.

*Kết luận.* Hàm duy nhất thỏa mãn bài toán là $f(x) = \beta, x \in \mathbb{R}^+$. $\blacksquare$ *(Nguyễn Văn Mậu)*

---

### Bài T12/400

*Cho tam giác $ABC$ nội tiếp trong một đường tròn và $M$ là điểm chính giữa của cung $BC$. Gọi $I, J, K$ theo thứ tự là chân các đường vuông góc kẻ từ $M$ đến các đường thẳng $AB, BC, CA$; $X$ là giao điểm của $BK$ và $AJ$; $L$ là giao điểm của $CX$ và $IJ$. Vẽ tia $Jy$ vuông góc với $MK$ cắt $AL$ tại $T$. Chứng minh rằng $CT$ vuông góc với $IM$.*

**Lời giải.** *(Theo bạn Nguyễn Tiến Hoàng, 10A1, THPT chuyên Phan Bội Châu, TP. Vinh, Nghệ An)*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/404/figures/11-t12-400.svg' | relative_url }}" alt="Hình vẽ Bài T12/400">
  <figcaption>Hình vẽ Bài T12/400</figcaption>
</figure>

Đặt $S = BC \cap LT$. Theo kết quả về đường thẳng Simson thì ba điểm $I, J, K$ thẳng hàng.

Từ định lí Ceva cho tam giác $AJC$ với sự đồng quy của $AS, CX, JK$, ta có $\dfrac{\overline{SC}}{\overline{SJ}} \cdot \dfrac{\overline{XJ}}{\overline{XA}} \cdot \dfrac{\overline{KA}}{\overline{KC}} = -1$ $(1)$.

Từ định lí Menelaus cho tam giác $AJC$ với sự thẳng hàng của $B, X, K$, ta có $\dfrac{\overline{BC}}{\overline{BJ}} \cdot \dfrac{\overline{XJ}}{\overline{XA}} \cdot \dfrac{\overline{KA}}{\overline{KC}} = 1$ $(2)$.

Từ $(1)$ và $(2)$, chú ý rằng $J$ là trung điểm của $BC$, suy ra $\dfrac{\overline{SC}}{\overline{SJ}} = -\dfrac{\overline{BC}}{\overline{BJ}} = -2$, từ đó $\dfrac{\overline{SB}}{\overline{SC}} = \dfrac{\overline{SC}}{\overline{SJ}} = -2$ $(3)$.

Mặt khác, vì $JT \perp MK$ và $AC \perp MK$ nên $JT \parallel AC$. Theo định lí Thales $\dfrac{\overline{SA}}{\overline{ST}} = \dfrac{\overline{SC}}{\overline{SJ}}$ $(4)$. Từ $(3)$ và $(4)$ suy ra $\dfrac{\overline{SB}}{\overline{SC}} = \dfrac{\overline{SA}}{\overline{ST}} \Rightarrow CT \parallel AB$. Với chú ý rằng $IM \perp AB$, ta có $IM \perp CT$. $\blacksquare$ *(Nguyễn Minh Hà)*

---

### Bài L1/400

*Ba tấm kim loại có diện tích bằng nhau, được đặt song song và đối diện nhau trong không khí. Các tấm kim loại này được nối với hiệu điện thế $U$ như hình vẽ (Hình 1). Khoảng cách giữa các tấm ngoài và tấm giữa là $d_1$ và $d_2$. Hãy xác định lực điện tác dụng lên tấm giữa nếu khoảng cách giữa các tấm nhỏ hơn nhiều so với kích thước các tấm.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/404/figures/11-l1-400-h1.svg' | relative_url }}" alt="Hình 1 — Bài L1/400">
  <figcaption>Hình 1</figcaption>
</figure>

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/404/figures/11-l1-400-h2.svg' | relative_url }}" alt="Hình 2 — Sơ đồ mạch tụ điện tương đương">
  <figcaption>Hình 2</figcaption>
</figure>

**Lời giải.** Từ sơ đồ Hình 1 ta chuyển thành sơ đồ mạch tụ điện tương đương Hình 2 gồm $C_1 = \dfrac{\varepsilon_0 S}{d_1}$ và $C_2 = \dfrac{\varepsilon_0 S}{d_2}$ mắc song song. Điện tích tương ứng: $Q_1 = C_1 U = \dfrac{\varepsilon_0 S}{d_1}U$; $Q_2 = C_2 U = \dfrac{\varepsilon_0 S}{d_2}U$.

Cường độ điện trường ở hai phía tấm giữa là $E_1 = \dfrac{U}{d_1}$; $E_2 = \dfrac{U}{d_2}$. Mỗi bản gây ra cường độ điện trường $E_1' = \dfrac{E_1}{2}$; $E_2' = \dfrac{E_2}{2}$. Do đó lực điện trường của tấm trên và tấm dưới tác dụng lên tấm giữa lần lượt là

$$F_1 = E_1' Q_1 = \frac{\varepsilon_0 S U^2}{2d_1^2}; \qquad F_2 = E_2' Q_2 = \frac{\varepsilon_0 S U^2}{2d_2^2}.$$

Hai lực này ngược chiều nên hợp lực tác dụng lên tấm giữa bằng

$$F = |F_2 - F_1| = \frac{\varepsilon_0 S U^2}{2}\left|\frac{1}{d_2^2} - \frac{1}{d_1^2}\right|. \quad \blacksquare$$

*(Nguyễn Văn Thuận)*

---

### Bài L2/400

*Một cái thước thẳng $MN$ đồng chất, tiết diện đều, có chiều dài $L$ và khối lượng $m$ tiếp xúc đều với một mặt phẳng nằm ngang gồm hai phần: một phần tuyệt đối phẳng (nhẵn), một phần nhám (hệ số ma sát trượt $\mu$). Một lò xo nhẹ, đủ dài, độ cứng $k$, một đầu gắn cố định vào tường tại $Q$, đầu còn lại nối với đầu $M$ của thước. Lúc đầu lò xo không biến dạng, thước nằm hoàn toàn trong phần nhẵn và điểm $N$ vừa chạm vào đường phân cách. Truyền cho thước vận tốc $\vec{v}_0$ dọc theo thước hướng vào phần nhám. Tìm độ giãn cực đại của lò xo sau đó.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/404/figures/11-l2-400.svg' | relative_url }}" alt="Hình vẽ Bài L2/400">
  <figcaption>Hình vẽ Bài L2/400</figcaption>
</figure>

**Lời giải.** Công của lực ma sát tác dụng lên thước khi thước dịch chuyển một đoạn $x \le L$:

$$\mathrm{d}A = F_{ms}\,\mathrm{d}x = \frac{\mu mg}{L}x\,\mathrm{d}x \Rightarrow A_{ms} = \int_{0}^{x} \frac{\mu mg}{L}x\,\mathrm{d}x = \frac{\mu mg}{2L}x^2.$$

- **Trường hợp 1.** Độ giãn cực đại $A \le L$. Áp dụng định luật bảo toàn năng lượng:
  $$\frac{mv_0^2}{2} - \frac{kA^2}{2} = \frac{\mu mg}{2L}A^2 \Rightarrow A = v_0\sqrt{\frac{m}{k + \frac{\mu mg}{L}}}.$$
  Điều kiện: $A \le L \Rightarrow v_0 \le L\sqrt{\dfrac{k}{m} + \dfrac{\mu g}{L}}$.

- **Trường hợp 2.** Độ giãn cực đại $A > L$. Công của lực ma sát là $A_{ms} = \dfrac{\mu mg}{2}L + \mu mg(A - L)$. Áp dụng định luật bảo toàn năng lượng:
  $$\frac{mv_0^2}{2} - \frac{kA^2}{2} = \frac{\mu mg}{2}L + \mu mg(A - L) \Leftrightarrow kA^2 + 2\mu mg A - (mv_0^2 + \mu mg L) = 0.$$
  Loại nghiệm âm ta được
  $$A = \sqrt{\left(\frac{\mu mg}{k}\right)^2 + \frac{m(v_0^2 + \mu g L)}{k}} - \frac{\mu mg}{k}.$$
  Điều kiện: $v_0 > L\sqrt{\dfrac{k}{m} + \dfrac{\mu g}{L}}$. $\blacksquare$ *(Xuân Quang)*
