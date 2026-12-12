---
layout: thtt_article
title: "Giải bài kì trước (Các bài của số 368)"
slug: "10-giai-bai-ky-truoc-368"
section: "Giải bài kì trước"
author: "Ban Biên tập & Cộng tác viên THTT"
issue: 372
month: "06"
year: 2008
magazine_pages: "18–27"
pages: "18–27"
lang: vi
permalink: /thtt/372/10-giai-bai-ky-truoc-368/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/372/photos/banner-giaibai.webp' | relative_url }}" alt="Chuyên mục Giải bài kì trước">
</figure>

### Bài T1/368

*Xét $n$ điểm liên tiếp $A_1, A_2, A_3, \ldots, A_n$ cùng thuộc một đường thẳng sao cho $A_1A_2 = A_2A_3 = A_3A_4 = \cdots = A_{n-1}A_n$. Tìm $n$, biết rằng trên đường thẳng đó có tất cả $2025$ đoạn thẳng nhận một trong các điểm đã cho làm trung điểm.*

**Lời giải.** Ta thấy trong $n$ điểm thỏa mãn đề bài (hình vẽ) thì:
- $A_1$ và $A_n$ không là trung điểm của đoạn thẳng nào;
- $A_2$ và $A_{n-1}$ là trung điểm của $1$ đoạn thẳng;
- $A_3$ và $A_{n-2}$ là trung điểm của $2$ đoạn thẳng;
- ...
- $A_i$ và $A_{n-i+1}$ là trung điểm của $i - 1$ đoạn thẳng với mọi $i = 2, 3, \ldots$ mà $2i \le n$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/372/figures/giai-t1-368.svg' | relative_url }}" alt="Hình vẽ Bài T1/368 — Các điểm cách đều trên đường thẳng">
</figure>

Xét hai trường hợp sau:
- Nếu $n$ lẻ, $n = 2k + 1$ ($k \in \mathbb{N}^*$) thì $k < k + 1 = n - k < n - k + 1$ nên có một điểm chính giữa $A_{k+1}$ là trung điểm của $k$ đoạn thẳng, do đó số đoạn thẳng nhận một trong các điểm đã cho làm trung điểm bằng
  $$S = 1 + 2 + \cdots + (k - 2) + (k - 1) + k + (k - 1) + (k - 2) + \cdots + 2 + 1 = k(k - 1) + k = k^2.$$
  Theo giả thiết $k^2 = 2025$ nên $k = 45$ và $n = 2k + 1 = 91$.
- Nếu $n$ chẵn, $n = 2k$ ($k \in \mathbb{N}^*$) thì $k < k + 1 = n - k + 1$ nên không có điểm chính giữa, do đó số đoạn thẳng thỏa mãn yêu cầu bằng $S = k(k - 1)$. Ta thấy $S$ là số chẵn mà $2025$ là số lẻ, do đó không có $n$ điểm như thế. $\square$

*Nhận xét (Việt Hải):* Một số bạn nhầm lẫn khi cho đáp số là $n = 89$, hoặc $n = 90$, hoặc $n = 2027$. Các bạn có lời giải tốt đến từ Phú Thọ, Lạng Sơn, Bắc Ninh, Thanh Hóa, Hà Tĩnh.

### Bài T2/368

*Cho tam giác $ABC$ vuông ở $A$. Trên nửa mặt phẳng bờ $BC$ không chứa điểm $A$ vẽ các điểm $D, E$ sao cho $BD$ vuông góc và bằng $BA$, $BE$ vuông góc và bằng $BC$. Gọi $M$ là trung điểm của đoạn thẳng $CE$. Chứng minh rằng ba điểm $A, D, M$ thẳng hàng.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/372/figures/giai-t2-368.svg' | relative_url }}" alt="Hình vẽ Bài T2/368">
</figure>

**Lời giải.**
- Nếu $AB = AC$ thì $M \equiv D$, bài toán đúng.
- Với $AB \ne AC$: $\triangle ABC$ và $\triangle DBE$ có $AB = BD$, $BC = BE$ (gt), $\widehat{ABC} = \widehat{DBE}$ (cùng phụ với $\widehat{CBD}$), do đó $\triangle ABC = \triangle DBE$ (c.g.c) $\Rightarrow \widehat{BDE} = \widehat{BAC} = 90^\circ$. Gọi $F$ là giao điểm của $ED$ và $AC$. Ta có $AB \parallel DF$ (cùng vuông góc với $BD$), $AF \parallel BD$ (cùng vuông góc với $AB$) nên $\triangle ABD = \triangle DFA$ (g.c.g). Kết hợp với $AB = BD$ ta có $AB = BD = DF = AF$ (1).

  Trong các tam giác vuông $BEC$ và $FEC$ ta có $BM = FM = \dfrac{1}{2}EC$ (2).

  Từ (1) và (2) suy ra $A, D, M$ cùng thuộc đường trung trực của đoạn $BF$. Vậy ba điểm $A, D, M$ thẳng hàng. $\square$

*Nhận xét (Nguyễn Xuân Bình):* Bài toán có nhiều cách giải (có thể lấy giao điểm $M_1$ của $AD$ và $EC$ rồi chứng minh $M_1$ là trung điểm của $EC$; hoặc chứng minh $\widehat{ADB} + \widehat{BDE} + \widehat{EDM} = 180^\circ$) và vẫn đúng khi $D, E$ cùng thuộc nửa mặt phẳng bờ $BC$ chứa $A$. Nhiều bạn từ Vĩnh Phúc, Hà Nội, Hải Phòng, Thanh Hóa, Nghệ An, Hà Tĩnh, Quảng Bình, Quảng Ngãi, Khánh Hòa, Bạc Liêu có lời giải tốt.

### Bài T3/368

*Tìm các số $x, y, z$ nguyên dương sao cho $2xy - 1 = z(x - 1)(y - 1) \quad (1)$.*

**Lời giải.** Với các số $x, y, z$ nguyên dương ta có $2xy - 1$ là số lẻ nên $z(x - 1)(y - 1)$ là số lẻ. Do đó $x$ và $y$ là số chẵn, còn $z$ là số lẻ. Không mất tính tổng quát, ta có thể giả thiết $x \ge y$.

*Cách 1.* Đặt $a = x - 1, b = y - 1$ ($a, b$ lẻ và $a \ge b$), PT (1) trở thành

$$2(a + 1)(b + 1) - 1 = zab \Rightarrow \frac{2}{a} + \frac{2}{b} + \frac{1}{ab} \in \mathbb{N}^* \quad (2).$$

- Nếu $a = b$ thì $\dfrac{4a + 1}{a^2} \in \mathbb{N}^*$, suy ra $\dfrac{a(4a + 1)}{a^2} = 4 + \dfrac{1}{a} \in \mathbb{N}^*$, hay $a = 1$. Tìm được $(x; y; z) = (2; 2; 7)$.
- Nếu $a > b \ge 1$:
  - Xét $b \ge 4$ thì $a \ge 5$. Khi đó $0 < \dfrac{2}{a} + \dfrac{2}{b} + \dfrac{1}{ab} \le \dfrac{2}{5} + \dfrac{2}{4} + \dfrac{1}{20} = \dfrac{19}{20} < 1$, nên $\dfrac{2}{a} + \dfrac{2}{b} + \dfrac{1}{ab} \notin \mathbb{N}^*$. Vậy $b < 4$, $b$ lẻ nên $b \in \{1; 3\}$.
  - Xét $b = 1$, từ (2) suy ra $\dfrac{3}{a} \in \mathbb{N}^*$ và $a > 1$. Do đó $a = 3$. Tìm được $(x; y; z) = (2; 4; 5)$ (hoặc $(4; 2; 5)$).
  - Xét $b = 3$, từ (2) suy ra $\dfrac{2}{3} + \dfrac{7}{3a} \in \mathbb{N}^*$ và $a > 3$. Do đó $a = 7$. Tìm được $(x; y; z) = (8; 4; 3)$ (hoặc $(4; 8; 3)$).

*Cách 2.* Biến đổi PT (1) về dạng

$$\bigl((z - 2)x - z\bigr)\bigl((z - 2)y - z\bigr) = z + 2 \quad (3).$$

- Nếu $z = 1$ thì PT (3) có dạng $(x + 1)(y + 1) = 3$, mâu thuẫn với $x \ge 2, y \ge 2$. Vậy $z \ge 3$. Khi đó $(z - 2)x - z \ge (z - 2)y - z \ge 2(z - 2) - z = z - 4 > 0$ (với $z \ge 5$). Kết hợp với PT (3) suy ra $z + 2 \ge (z - 4)^2 \Leftrightarrow (z - 2)(z - 7) \le 0 \Leftrightarrow 2 \le z \le 7$ mà $z$ lẻ nên $z \in \{3; 5; 7\}$.
- Với $z = 3$ thì $(x - 3)(y - 3) = 5$ và $x \ge y$ nên $\begin{cases} x - 3 = 5 \\ y - 3 = 1 \end{cases} \Leftrightarrow \begin{cases} x = 8 \\ y = 4. \end{cases}$ *(Bản in ghi nhầm $y = 7$, kết luận bên dưới đúng là $(4; 8; 3), (8; 4; 3)$).*
- Với $z = 5$ thì $(3x - 5)(3y - 5) = 7$ và $x \ge y$ nên $\begin{cases} 3x - 5 = 7 \\ 3y - 5 = 1 \end{cases} \Leftrightarrow \begin{cases} x = 4 \\ y = 2. \end{cases}$
- Với $z = 7$ thì $(5x - 7)(5y - 7) = 9$, tìm được $(x; y) = (2; 2)$.

*Kết luận.* Do vai trò $x, y$ như nhau nên PT (1) có $5$ nghiệm $(x; y; z)$ là $(2; 2; 7)$, $(2; 4; 5)$, $(4; 2; 5)$, $(4; 8; 3)$, $(8; 4; 3)$. $\square$

*Nhận xét (Phạm Thị Bạch Ngọc):* Bài toán này là cách phát biểu dưới dạng khác của bài T3/355. Các bạn có lời giải tốt đến từ Hà Nội, Vĩnh Phúc, Phú Thọ, Hà Nam, Bắc Ninh, Thanh Hóa, Nghệ An, Khánh Hòa, Kiên Giang.

### Bài T4/368

*Giải phương trình $4x - x^2 = 3\sqrt{4 - 3\sqrt{10 - 3x}} \quad (1)$.*

**Lời giải.** Điều kiện: $\dfrac{74}{27} \le x \le \dfrac{10}{3}$.
- Ta thấy $x = 3$ là một nghiệm của (1).
- Nếu $\dfrac{74}{27} \le x < 3$ thì $3\sqrt{4 - 3\sqrt{10 - 3x}} < 3$; $(x - 1)(x - 3) < 0 \Rightarrow 4x - x^2 > 3$. Do đó $\text{VT}(1) > \text{VP}(1)$.
- Nếu $3 < x \le \dfrac{10}{3}$ thì $3\sqrt{4 - 3\sqrt{10 - 3x}} > 3$; $(x - 1)(x - 3) > 0 \Rightarrow 4x - x^2 < 3$. Do đó $\text{VT}(1) < \text{VP}(1)$.

Vậy $x = 3$ là nghiệm duy nhất của (1). $\square$

*Nhận xét (Trần Hữu Nam):* Nếu đặt $a = x - 2$, $b = \sqrt{10 - 3x} \ge 0$, $c = \sqrt{4 - 3\sqrt{10 - 3x}} \ge 0$, thì từ (1) ta có hệ đối xứng vòng $\begin{cases} a^2 = 4 - 3c \\ b^2 = 4 - 3a \\ c^2 = 4 - 3b \end{cases}$ ($b, c \ge 0$), suy ra $a = b = c = 1$, vậy $x = 3$. Nhiều bạn từ Phú Thọ, Vĩnh Phúc, Bắc Ninh, Thái Bình, Nam Định, Thanh Hóa, Nghệ An có lời giải tốt.

### Bài T5/368

*Cho tam giác $ABC$ vuông ở $A$. Kẻ phân giác $AD$. Gọi $M$ và $N$ lần lượt là hình chiếu của $D$ trên $AB$ và $AC$. $BN$ cắt $CM$ tại $K$, $AK$ cắt $DM$ tại $I$. Tính số đo của góc $\widehat{BID}$.*

**Lời giải.**

*Trường hợp 1.* $AB < AC$, lúc này $I$ nằm giữa $M$ và $D$ (h. 1).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/372/figures/giai-t5-368-h1.svg' | relative_url }}" alt="Hình 1 — Bài T5/368 trường hợp AB < AC">
  <figcaption>Hình 1</figcaption>
</figure>

Gọi $E$ là giao điểm của $BN$ và $MD$, $F$ là giao điểm của $CM$ và $DN$. Từ giả thiết bài ra, ta thấy tứ giác $AMDN$ là hình vuông và

$$\frac{MF}{FC} = \frac{BD}{DC} = \frac{BM}{MA} = \frac{BM}{DN} = \frac{ME}{ED}, \text{ suy ra } EF \parallel CD, \text{ hay } EF \parallel BC \quad (1).$$

Theo định lí Thales, ta có $\dfrac{AN}{AB} = \dfrac{DN}{AB} = \dfrac{NC}{AC} = \dfrac{NF}{AM} = \dfrac{NF}{AN}$, dẫn đến $\triangle NAF \sim \triangle ABN$. Từ đó $\widehat{NAF} = \widehat{NBA} \Rightarrow AF \perp BN$. Lập luận tương tự có $AE \perp CM$. Do đó $K$ là trực tâm tam giác $AEF$, suy ra $AK \perp EF$ (2).

Từ (1) và (2) ta thấy $AI \perp BD$, kết hợp với $DM \perp AB$, suy ra $I$ là trực tâm tam giác $ABD$. Vậy $\widehat{BID} = 180^\circ - \widehat{BAD} = 135^\circ$.

*Trường hợp 2.* $AB > AC$, lúc này $D$ nằm giữa $M$ và $I$ (h. 2).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/372/figures/giai-t5-368-h2.svg' | relative_url }}" alt="Hình 2 — Bài T5/368 trường hợp AB > AC">
  <figcaption>Hình 2</figcaption>
</figure>

Thực hiện công việc tương tự như trường hợp 1 chúng ta tìm được $\widehat{BID} = 45^\circ$.

*Trường hợp 3.* $AB = AC$, lúc này $D$ trùng với $I$ nên góc $\widehat{BID}$ không xác định.

*Tóm lại:* Nếu $AB < AC$ thì $\widehat{BID} = 135^\circ$; nếu $AB > AC$ thì $\widehat{BID} = 45^\circ$. $\square$

*Nhận xét (Hồ Quang Vinh):* Nhiều bạn chỉ xét trường hợp $I$ nằm giữa $M$ và $D$. Điểm mấu chốt là chỉ ra $I$ là trực tâm $\triangle ABD$ (có thể dùng định lí Céva cho $\triangle ABC$ với ba đường đồng quy $BN, CM, AK$). Các bạn giải đúng đến từ Bắc Ninh, Hà Nam, Thái Bình, Nam Định, Thanh Hóa, Nghệ An, Phú Yên.

### Bài T6/368

*Cho đa thức $f(x) = 2009x^5 - x^4 - x^3 - x^2 - 2006x + 1$. Chứng minh rằng, với $n$ là số nguyên tùy ý thì các số $f(n), f(f(n)), f(f(f(n))), \ldots$ đôi một nguyên tố cùng nhau.*

**Lời giải.** Đặt $f_k(x) = f(f(\ldots f(x)\ldots))$ với $f$ có mặt $k$ lần ở vế phải. Giả sử $k \ge 1$ là số tự nhiên bất kì và $p$ là một ước số nguyên tố của $f_k(n)$. Ta có

$$f_{k+1}(n) \equiv f(f_k(n)) \equiv f(0) \equiv 1 \pmod p; \qquad f_{k+2}(n) \equiv f(f_{k+1}(n)) \equiv f(1) \equiv 1 \pmod p.$$

Bằng quy nạp dễ dàng chứng minh được $f_m(n) \equiv 1 \pmod p$ với mọi $m > k$. Tức là $f_k(n)$ và $f_m(n)$ nguyên tố cùng nhau với mọi $m > k$. Do $k$ là một số nguyên tùy ý nên suy ra $f(n), f(f(n)), f(f(f(n))), \ldots$ đôi một nguyên tố cùng nhau. $\square$

*Nhận xét (Thanh Hồng):* Một số bạn đã tổng quát bài toán cho đa thức $f(x) = x(x - 1)Q(x) + 1$ với $Q(x)$ là đa thức hệ số nguyên tùy ý. Các bạn có lời giải tốt đến từ Vĩnh Phúc, Hà Nội, Hải Dương, Hà Nam, Nghệ An, Hà Tĩnh, Quảng Trị.

### Bài T7/368

*Tìm các số $a, b$ để $\displaystyle\max_{0 \le x \le 16}|\sqrt{x} + ax + b|$ đạt giá trị nhỏ nhất. Hãy tính giá trị nhỏ nhất đó.*

**Lời giải.** Kí hiệu $f(x) = \sqrt{x} + ax + b$, thế thì $f(0) = b$, $f(4) = 4a + b + 2$, $f(16) = 16a + b + 4$. Do đó

$$4f(4) - f(16) - 3f(0) = 4(4a + b + 2) - (16a + b + 4) - 3b = 4.$$

Đặt $M = \displaystyle\max_{0 \le x \le 16}|f(x)|$, suy ra $8M \ge |f(16)| + 4|f(4)| + 3|f(0)|$ (1).

Lại có $|f(16)| + 4|f(4)| + 3|f(0)| \ge |4f(4) - f(16) - 3f(0)| = 4$ (2).

Đẳng thức ở (2) xảy ra khi $f(16) = f(0) = -f(4)$. Ta được

$$\begin{cases} 16a + b + 4 = b \\ 4a + b + 2 = -b \end{cases} \Leftrightarrow \begin{cases} a = -\dfrac{1}{4} \\[6pt] b = -\dfrac{1}{2}. \end{cases}$$

Ngược lại, với $a = -\dfrac{1}{4}, b = -\dfrac{1}{2}$, ta có $f(x) = \sqrt{x} - \dfrac{1}{4}x - \dfrac{1}{2} = -\dfrac{1}{4}(\sqrt{x} - 2)^2 + \dfrac{1}{2}$ (3).

Khi $0 \le x \le 16 \Rightarrow -2 \le \sqrt{x} - 2 \le 2 \Rightarrow 0 \le (\sqrt{x} - 2)^2 \le 4$. Suy ra $-\dfrac{1}{2} \le -\dfrac{1}{4}(\sqrt{x} - 2)^2 + \dfrac{1}{2} \le \dfrac{1}{2} \Rightarrow |f(x)| \le \dfrac{1}{2}$.

Do đó hàm số (3) có $M = \displaystyle\max_{0 \le x \le 16}|f(x)| = \frac{1}{2}$ và giá trị đó đạt được khi $x = 0, x = 4, x = 16$. Từ (1), (2) suy ra $M \ge \dfrac{1}{2}$ và dấu đẳng thức đạt được với hàm số $f(x) = \sqrt{x} - \dfrac{1}{4}x - \dfrac{1}{2}$. Vậy $\min M = \dfrac{1}{2}$ khi $a = -\dfrac{1}{4}, b = -\dfrac{1}{2}$. $\square$

*Nhận xét (Nguyễn Anh Dũng):* Cần kiểm tra chiều ngược lại sau khi tìm được $a = -\frac{1}{4}, b = -\frac{1}{2}$ thì lời giải mới chặt chẽ. Các bạn có lời giải tốt đến từ Nghệ An, Hải Dương, Hà Nội, TP. Huế.

### Bài T8/368

*Đường tròn nội tiếp tam giác $ABC$ tiếp xúc với các cạnh $BC, CA, AB$ theo thứ tự tại $A', B', C'$. Chứng minh rằng*

$$AB'^2 + BC'^2 + CA'^2 \ge AB'\cdot B'C' + BC'\cdot C'A' + CA'\cdot A'B' \ge B'C'^2 + C'A'^2 + A'B'^2.$$

*Đẳng thức xảy ra khi nào?*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/372/figures/giai-t8-368.svg' | relative_url }}" alt="Hình vẽ Bài T8/368 — Đường tròn nội tiếp tam giác ABC">
</figure>

**Lời giải.** Đặt $AC' = AB' = x$; $BC' = BA' = y$; $CA' = CB' = z$. Khi đó $B'C' = 2x\sin\dfrac{A}{2}$; $A'C' = 2y\sin\dfrac{B}{2}$; $A'B' = 2z\sin\dfrac{C}{2}$. Bất đẳng thức cần chứng minh tương đương với

$$x^2 + y^2 + z^2 \ge x^2\left(2\sin\frac{A}{2}\right) + y^2\left(2\sin\frac{B}{2}\right) + z^2\left(2\sin\frac{C}{2}\right) \ge x^2\left(4\sin^2\frac{A}{2}\right) + y^2\left(4\sin^2\frac{B}{2}\right) + z^2\left(4\sin^2\frac{C}{2}\right) \quad (*).$$

- Nhận xét rằng, nếu $x^2 \ge y^2 \ge z^2$ thì $\sin\dfrac{A}{2} \le \sin\dfrac{B}{2} \le \sin\dfrac{C}{2}$. Từ BĐT Chebyshev cho hai dãy đơn điệu ngược chiều là $x^2; y^2; z^2$ và $2\sin\dfrac{A}{2}; 2\sin\dfrac{B}{2}; 2\sin\dfrac{C}{2}$ ta thu được
  $$x^2\left(2\sin\frac{A}{2}\right) + y^2\left(2\sin\frac{B}{2}\right) + z^2\left(2\sin\frac{C}{2}\right) \le \frac{1}{3}(x^2 + y^2 + z^2)\left(2\sin\frac{A}{2} + 2\sin\frac{B}{2} + 2\sin\frac{C}{2}\right).$$
  Mặt khác do $\sin\dfrac{A}{2} + \sin\dfrac{B}{2} + \sin\dfrac{C}{2} \le \dfrac{3}{2}$, nên
  $$x^2 + y^2 + z^2 \ge x^2\left(2\sin\frac{A}{2}\right) + y^2\left(2\sin\frac{B}{2}\right) + z^2\left(2\sin\frac{C}{2}\right) \quad (1).$$
- Lưu ý rằng với $\sin\dfrac{A}{2} \le \sin\dfrac{B}{2} \le \sin\dfrac{C}{2}$ thì $x^2\sin\dfrac{A}{2} \ge y^2\sin\dfrac{B}{2} \ge z^2\sin\dfrac{C}{2}$. Lại áp dụng BĐT Chebyshev cho hai dãy đơn điệu ngược chiều là $4x^2\sin\dfrac{A}{2}; 4y^2\sin\dfrac{B}{2}; 4z^2\sin\dfrac{C}{2}$ và $\sin\dfrac{A}{2}; \sin\dfrac{B}{2}; \sin\dfrac{C}{2}$ ta thu được
  $$x^2\left(4\sin^2\frac{A}{2}\right) + y^2\left(4\sin^2\frac{B}{2}\right) + z^2\left(4\sin^2\frac{C}{2}\right) \le \frac{1}{3}\left(4x^2\sin\frac{A}{2} + 4y^2\sin\frac{B}{2} + 4z^2\sin\frac{C}{2}\right)\left(\sin\frac{A}{2} + \sin\frac{B}{2} + \sin\frac{C}{2}\right)$$
  $$\le x^2\left(2\sin\frac{A}{2}\right) + y^2\left(2\sin\frac{B}{2}\right) + z^2\left(2\sin\frac{C}{2}\right) \quad (2).$$

Từ (1) và (2) ta thấy BĐT $(*)$ được chứng minh. Đẳng thức ở (1) hoặc (2) xảy ra khi và chỉ khi tam giác $ABC$ đều. $\square$

*Nhận xét (Hồ Lê Mai):* Bạn Nguyễn Duy Khánh (THPT Lê Quý Đôn, Nam Định) sử dụng kết quả $\sin\dfrac{A}{2} + \sin\dfrac{B}{2} + \sin\dfrac{C}{2} \le \sqrt{2 + \dfrac{r}{2R}}$ để đề xuất BĐT mạnh hơn:

$$AB'^2 + BC'^2 + CA'^2 \ge \frac{3(AB'\cdot B'C' + BC'\cdot C'A' + CA'\cdot A'B')}{2\sqrt{2 + \dfrac{r}{2R}}} \ge \frac{9(B'C'^2 + C'A'^2 + A'B'^2)}{4\left(2 + \dfrac{r}{2R}\right)}.$$

Nhiều bạn từ Hà Nội, Vĩnh Phúc, Hải Dương, Nam Định, Nghệ An, Đà Nẵng, Phú Yên, Vĩnh Long có lời giải gọn đẹp.

### Bài T9/368

*Với số nguyên dương $k$ bất kì, ta phân tích $k$ thành tích các thừa số nguyên tố (không nhất thiết phân biệt, chẳng hạn $k = 18 = 3 \cdot 3 \cdot 2$). Gọi $T(k)$ là tổng của tất cả các thừa số đó. Tìm hằng số $C$ lớn nhất sao cho $T(k) \ge C\ln k$, với mọi số nguyên dương $k$.*

**Lời giải.** *(Theo bạn Nguyễn Văn Hùng, 11 Toán, THPT chuyên Hà Nam).*

Xét $k = 3$ ta có $T(3) \ge C\ln 3 \Rightarrow C \le \dfrac{T(3)}{\ln 3} = \dfrac{3}{\ln 3}$ (1). Ta sẽ chứng minh $T(k) \ge \dfrac{3}{\ln 3}\ln k$ (2).

Thật vậy giả sử $k = p_1^{\alpha_1}\cdots p_n^{\alpha_n} \Rightarrow T(k) = \displaystyle\sum_{i=1}^n \alpha_i p_i$. Chú ý rằng hàm số $\dfrac{x}{\ln x}$ đồng biến trên $(3; +\infty)$, do đó $\dfrac{p_i}{\ln p_i} \ge \dfrac{3}{\ln 3}$ nếu $p_i \ge 3$. Với $p_i = 2$ ta cũng có $\dfrac{2}{\ln 2} = \dfrac{4}{\ln 4} \ge \dfrac{3}{\ln 3}$.

Vậy $\dfrac{p_i}{\ln p_i} \ge \dfrac{3}{\ln 3}$ với mọi $p_i$. Thành thử $\alpha_i p_i \ge \dfrac{3}{\ln 3}\alpha_i \ln p_i \Rightarrow T(k) = \displaystyle\sum_{i=1}^n \alpha_i p_i \ge \frac{3}{\ln 3}\sum_{i=1}^n \alpha_i \ln p_i = \frac{3}{\ln 3}\ln k$.

Vậy BĐT (2) được chứng minh. Từ (1) và (2) suy ra $C_{\max} = \dfrac{3}{\ln 3}$. $\square$

*Nhận xét (Đặng Hùng Thắng):* Bạn Nguyễn Huỳnh Hạc (THPT chuyên Lê Hồng Phong, TP. HCM) nhận xét đúng là cần quy ước $T(1) = 1$, khi đó $T(1) = 1 > \frac{3}{\ln 3}\ln 1 = 0$. Các bạn có lời giải tốt đến từ Vĩnh Phúc, Hà Nội, Hải Dương, Đà Nẵng, Kiên Giang, Tuyên Quang, TP. Hồ Chí Minh.

### Bài T10/368

*Cho các số thực không âm $a, b, c$ có tổng bình phương bằng $3$. Tìm giá trị lớn nhất của biểu thức $P = ab^2 + bc^2 + ca^2 - abc$.*

**Lời giải.** Do vai trò của các số $a, b, c$ trong bài toán có tính hoán vị vòng quanh, nên không mất tính tổng quát ta giả sử $b$ là số ở giữa hai số $a$ và $c$, lúc đó $(b - a)(b - c) \le 0$. Ta có

$$P = ab^2 + bc^2 + ca^2 - abc = (bc^2 + a^2 b) + (ab^2 + ca^2 - a^2 b - abc) = b(c^2 + a^2) + a(b - a)(b - c)$$

$$\le b(c^2 + a^2) = 2\sqrt{b^2 \cdot \frac{c^2 + a^2}{2} \cdot \frac{c^2 + a^2}{2}} \le 2\sqrt{\frac{\left(b^2 + 2\cdot\dfrac{c^2 + a^2}{2}\right)^3}{27}} = 2.$$

(Ở đây ta dùng bất đẳng thức Cauchy cho ba số $b^2, \dfrac{c^2 + a^2}{2}, \dfrac{c^2 + a^2}{2}$).

Đẳng thức xảy ra khi và chỉ khi

$$\begin{cases} a^2 + b^2 + c^2 = 3 \\ a(b - a)(b - c) = 0 \\ b^2 = \dfrac{c^2 + a^2}{2} \end{cases} \Leftrightarrow \left[\begin{array}{l} a = b = c = 1 \\ a = 0, b = 1, c = \sqrt{2} \text{ (và các hoán vị vòng quanh)}. \end{array}\right.$$

Vậy giá trị lớn nhất của $P$ bằng $2$. $\square$

*Nhận xét (Nguyễn Minh Đức):* Nhiều bạn THCS từ Phú Thọ, Bắc Ninh, Vĩnh Phúc, Hà Tây, Thái Bình, Nghệ An, Phú Yên có lời giải tốt.

### Bài T11/368

*Cho dãy số $(x_n)$ ($n = 1, 2, \ldots$) được xác định bởi*

$$\begin{cases} x_1 = \dfrac{1}{2} \\ x_{n+1} = x_n - x_n^2 + x_n^3 - x_n^4 + \cdots + x_n^{2007} - x_n^{2008} \quad (n \in \mathbb{N}^*) \quad (1). \end{cases}$$

*Tìm $\displaystyle\lim_{n \to +\infty} n x_n$.*

**Lời giải.** *(Theo đa số các bạn).* Trước hết, ta có các kết quả sau:

- **Định lí 1 (Trung bình Cesàro).** *Nếu dãy số $(u_n)$ có giới hạn hữu hạn là $a$ thì dãy số các trung bình cộng $\left(\dfrac{1}{n}(u_1 + u_2 + \cdots + u_n)\right)$ cũng có giới hạn là $a$.*
- **Định lí 2 (Định lí Stolz).** *Nếu $\displaystyle\lim_{n \to +\infty}(u_{n+1} - u_n) = a$ thì $\displaystyle\lim_{n \to +\infty}\frac{u_n}{n} = a$.*

*Chứng minh Định lí 2 (trường hợp $a = 0$):* Vì $\displaystyle\lim_{n \to +\infty}(u_{n+1} - u_n) = 0$ nên với mọi $\varepsilon > 0$ luôn tồn tại $N_0$ sao cho với mọi $n \ge N_0$, ta có $|u_{n+1} - u_n| < \varepsilon$. Khi đó, với mọi $n > N_0$ ta có

$$\left|\frac{u_n}{n}\right| \le \frac{1}{n}\bigl(|u_{N_0}| + |u_{N_0+1} - u_{N_0}| + \cdots + |u_n - u_{n-1}|\bigr) < |u_{N_0}|\frac{1}{n} + (n - N_0)\frac{\varepsilon}{n}.$$

Giữ $N_0$ cố định, ta có thể tìm được $N_1 > N_0$ sao cho $\dfrac{1}{N_1}|u_{N_0}| < \varepsilon$. Khi đó với mọi $n > N_1$ ta sẽ có $\left|\dfrac{u_n}{n}\right| < 2\varepsilon$. Vậy nên $\displaystyle\lim_{n \to +\infty}\frac{u_n}{n} = 0$.

Quay trở lại bài toán. Từ giả thiết suy ra $x_n x_{n+1} = x_n^2 - x_n^3 + \cdots + x_n^{2008} - x_n^{2009}$ (2). Cộng theo vế của (1) và (2), ta được

$$x_{n+1} = \frac{x_n - x_n^{2009}}{1 + x_n}.$$

Vì $0 < x_1 = \dfrac{1}{2} < 1$ nên dễ thấy ngay rằng $x_n > 0$ với mọi $n \in \mathbb{N}^*$. Ta chứng minh bằng quy nạp BĐT $x_n \le \dfrac{1}{n + 1}$ với $\forall n \in \mathbb{N}^*$ (3).

Ta thấy (3) đúng với $n = 1$. Giả sử (3) đúng với $n = k$, ta chứng minh nó cũng đúng với $n = k + 1$, nghĩa là $x_{k+1} \le \dfrac{1}{k + 2}$. Thật vậy:

$$\frac{1}{k + 2} - x_{k+1} = \frac{\bigl(1 - (k + 1)x_k\bigr) + (k + 2)x_k^{2009}}{(k + 2)(x_k + 1)} > 0$$

do $0 < x_k \le \dfrac{1}{k + 1}$ (theo giả thiết quy nạp). Từ đó suy ra $\displaystyle\lim_{n \to +\infty} x_n = 0$.

Xét hiệu $\dfrac{1}{x_{n+1}} - \dfrac{1}{x_n} = \dfrac{x_n - x_{n+1}}{x_n x_{n+1}} = \dfrac{1 + x_n^{2007}}{1 - x_n^{2008}}$. Suy ra $\displaystyle\lim_{n \to +\infty}\left(\frac{1}{x_{n+1}} - \frac{1}{x_n}\right) = 1$.

Từ đó theo định lí trung bình Cesàro thì $\displaystyle\lim_{n \to +\infty}\frac{1}{n x_n} = 1$ hay $\displaystyle\lim_{n \to +\infty}(n x_n) = 1$. $\square$

*Nhận xét (Nguyễn Văn Mậu):* Các bạn có lời giải đúng đến từ Vĩnh Phúc, Hà Nội, Hà Tây, Đà Nẵng, Hải Phòng, Hải Dương, Quảng Ninh, Kiên Giang.

### Bài T12/368

*Giả sử $ABCD$ là một tứ diện có các đường cao đồng quy. Gọi $R$ là bán kính mặt cầu ngoại tiếp tứ diện; $h_1, h_2, h_3, h_4$ theo thứ tự là độ dài các đường cao hạ từ các đỉnh $A, B, C, D$ của tứ diện; $R_1, R_2, R_3, R_4$ theo thứ tự là bán kính đường tròn ngoại tiếp các mặt đối diện các đỉnh $A, B, C, D$ của tứ diện. Chứng minh bất đẳng thức*

$$\frac{1}{h_1 + 2\sqrt{2}R_1} + \frac{1}{h_2 + 2\sqrt{2}R_2} + \frac{1}{h_3 + 2\sqrt{2}R_3} + \frac{1}{h_4 + 2\sqrt{2}R_4} \ge \frac{1}{R} \quad (*).$$

*Đẳng thức xảy ra khi nào?*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/372/figures/giai-t12-368.svg' | relative_url }}" alt="Hình vẽ Bài T12/368 — Tứ diện ABCD và mặt cầu ngoại tiếp">
</figure>

**Lời giải.** *(Theo bạn Nguyễn Đức Công, 11A1, THPT Đô Lương I, Nghệ An).*

Kẻ đường cao $AA_1$, $AA_1 = h_1$. Gọi $O$ và $O_1$ lần lượt là tâm mặt cầu ngoại tiếp tứ diện và đường tròn ngoại tiếp $\triangle BCD$. Thế thì $OO_1 \perp \operatorname{mp}(BCD)$ tại $O_1$, đặt $OO_1 = d_1$. Ta có $O_1B = O_1C = O_1D = R_1$ và $R_1^2 + d_1^2 = R^2$ (1).

Mặt khác, dễ thấy $AA_1 \le AO_1 \le AO + OO_1$, nghĩa là $h_1 \le R + d_1$ (2). Suy ra $h_1 + 2R_1\sqrt{2} \le R + (d_1 + 2\sqrt{2}R_1)$ (3).

Lại theo BĐT Bunyakovski ta có $(d_1 + 2\sqrt{2}R_1)^2 \le \bigl(1^2 + (2\sqrt{2})^2\bigr)(d_1^2 + R_1^2) = 9R^2$ (4).

Và do đó, đối chiếu (3) và (4) ta được BĐT: $h_1 + 2R_1\sqrt{2} \le 4R$ (5).

Dấu đẳng thức xảy ra ở (5) khi và chỉ khi dấu đẳng thức đồng thời xảy ra ở (2), (3) và (4), nghĩa là khi và chỉ khi $O \in (AO_1)$, $O_1 \equiv A_1$ và $R_1 : d_1 = 2\sqrt{2}$ hay $R_1 = 2d_1\sqrt{2}$, trong đó $R_1^2 + d_1^2 = R^2$, do đó $d_1 = \dfrac{1}{3}R$. Vì vậy $ABCD$ là một chóp tam giác "tựa cân" đỉnh $A$ tức là $AB = AC = AD$.

Chứng minh tương tự, ta được ba BĐT nữa như (5), trong đó chỉ số $i \in \{1, 2, 3, 4\}$:

$$h_i + 2R_i\sqrt{2} \le 4R \Leftrightarrow \frac{1}{h_i + 2R_i\sqrt{2}} \ge \frac{1}{4R}.$$

Từ đó ta có BĐT cần chứng minh. Đẳng thức ở $(*)$ xảy ra khi và chỉ khi $ABCD$ là một hình chóp tam giác "tựa cân" ở mọi đỉnh $A, B, C, D$ của nó, có nghĩa $ABCD$ là một tứ diện đều ($AB = AC = AD = BC = BD = CD$). $\square$

*Nhận xét (Nguyễn Đăng Phất):* Lời giải trên hoàn toàn không sử dụng đến giả thiết tứ diện trực tâm, bởi vậy giả thiết đó là *thừa*. Ngoài bạn Nguyễn Đức Công, các bạn từ Hà Nội, Hà Tây, Thanh Hóa, Bà Rịa – Vũng Tàu đều đáng được biểu dương.

### Bài L1/368

*Phía trên của một hình solenoid đặt thẳng đứng có một tấm bìa cứng nằm ngang, trên đó đặt một vòng tròn nhỏ siêu dẫn có đường kính là $D$ làm từ dây kim loại có đường kính tiết diện dây là $d_1$ ($d_1 \ll D$). Nối solenoid với nguồn và tụ điện (hình vẽ), đóng khóa $K$ thì vòng tròn sẽ nảy lên khi hiệu điện thế $U \ge U_0$ ($U_0$ là hiệu điện thế xác định). Thay vòng tròn trên bằng vòng siêu dẫn khác cùng kim loại trên và cùng đường kính $D$ còn đường kính tiết diện dây là $d_2$. Hỏi hiệu điện thế nguồn điện là bao nhiêu để khi đóng khóa $K$ thì vòng vừa được thay nảy lên? Biết độ tự cảm của vòng là $L = kD\ln\left(\dfrac{1{,}4D}{d}\right)$ ($k$ là hằng số), điện trở thuần của solenoid và dây nối được bỏ qua.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/372/figures/giai-l1-368.svg' | relative_url }}" alt="Hình vẽ Bài L1/368 — Ống dây solenoid và vòng tròn siêu dẫn">
</figure>

**Lời giải.** Chọn gốc thời gian $t = 0$ là lúc đóng khóa $K$. Áp dụng định luật Ohm cho mạch: $U = Li' + \dfrac{q}{C}$. Mặt khác $i = q'$ nên ta có $q'' + \dfrac{1}{LC}(q - CU) = 0$.

Phương trình trên có nghiệm $q - CU = A\sin(\omega t + \varphi)$. Sử dụng điều kiện ban đầu $t = 0, q = 0, i' = 0$ ta được $q = CU(1 - \cos\omega t)$ (1). Cường độ dòng điện trong mạch: $i = q' = CU\omega\sin\omega t$ (2).

Gọi $\Phi$ là từ thông do solenoid gửi qua vòng, $i_v$ là cường độ dòng điện chạy trong vòng, $L_v$ là độ tự cảm của vòng. Ta có: $\Phi' = -L_v i_v' \Rightarrow \Phi + L_v i_v = 0 \Rightarrow i_v = -\dfrac{\Phi}{L_v}$. Từ thông $\Phi$ tỉ lệ với cường độ dòng điện cực đại trong solenoid và diện tích của vòng dây: $\Phi \sim I_0 D^2 \sim UD^2$.

Do đó $I_{0v} \sim \dfrac{D^2 U}{L_v}$. Lực tác dụng lên vòng cực đại tỉ lệ với đường kính của vòng và cường độ dòng điện cực đại trong solenoid và trong dây siêu dẫn: $F \sim D I_0 I_{0v} \sim \dfrac{D^3 U^2}{L_v}$.

Trọng lực tác dụng lên vòng tỉ lệ với $D d^2$. Để vòng bắt đầu nảy lên thì

$$\frac{D^3 U^2}{L_v} \sim D d^2 \Rightarrow U \sim \sqrt{L_v}\cdot\frac{d}{D}.$$

Trong trường hợp đầu: $U \sim d_1\left[\ln\left(\dfrac{1{,}4D}{d_1}\right)\right]^{\frac{1}{2}}$. Trường hợp sau: $U' \sim d_2\left[\ln\left(\dfrac{1{,}4D}{d_2}\right)\right]^{\frac{1}{2}}$.

Để vòng nảy lên được thì

$$U' \ge U_0\frac{d_2}{d_1}\left(\frac{\ln\dfrac{1{,}4D}{d_2}}{\ln\dfrac{1{,}4D}{d_1}}\right)^{\frac{1}{2}}. \quad \square$$

*(Bản in ghi nhầm tỉ số $\ln$ bị đảo ngược ở dòng cuối).*

*Nhận xét (Nguyễn Xuân Quang):* Bạn Nguyễn Mạnh Quân, 11 Lí, THPT chuyên Nguyễn Huệ, Hà Tây có lời giải tốt.

### Bài L2/368

*Một ô tô chuyển động với vận tốc không đổi $v = 90\text{ km/h}$ theo một đường kín nằm ngang có dạng elip với bán trục lớn $a = 500\text{ m}$ và bán trục nhỏ $b = 250\text{ m}$. Tìm gia tốc cực đại và gia tốc cực tiểu của ô tô. Hệ số ma sát $k$ giữa mặt đường và lốp ô tô bằng bao nhiêu để ô tô không bị trượt tuyết khi chuyển động theo elip đó?*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/372/figures/giai-l2-368.svg' | relative_url }}" alt="Hình vẽ Bài L2/368 — Quỹ đạo elip bán trục a, b">
</figure>

**Lời giải.** Vì vận tốc của ô tô có độ lớn không đổi khi chuyển động theo elip nên thành phần gia tốc tiếp tuyến của ô tô bằng không. Do đó, tại bất kì điểm nào trên elip, gia tốc của ô tô bằng thành phần gia tốc pháp tuyến: $\vec{a} = \vec{a}_n$, về độ lớn $a = a_n = \dfrac{v^2}{R}$, với $R$ là bán kính cong của quỹ đạo tại điểm đang xét.

Quỹ đạo của ô tô là elip nên bán kính cong của quỹ đạo sẽ nhỏ nhất $R = R_{\min} = \dfrac{b^2}{a} = 125\text{ m}$ tại $A$ và lớn nhất $R = R_{\max} = \dfrac{a^2}{b} = 1000\text{ m}$ tại $B$ (hình vẽ), do đó gia tốc của ô tô sẽ lớn nhất khi ô tô ở $A$ và nhỏ nhất khi ô tô ở $B$ *(với $v = 90\text{ km/h} = 25\text{ m/s}$)*:

- Tại $A$: $a = a_{\max} = \dfrac{v^2}{R_{\min}} = 5\text{ m/s}^2$ *(bản in ghi $2{,}5\text{ m/s}^2$, tại $B$ ghi $1{,}25\text{ m/s}^2$)*.
- Tại $B$: $a = a_{\min} = \dfrac{v^2}{R_{\max}} = 0{,}625\text{ m/s}^2$.

Lực làm cho xe chuyển động theo elip là lực ma sát $f_{ms}$ do mặt đường tác dụng lên lốp xe; lực này gây nên gia tốc pháp tuyến, nên $f_{ms} = \dfrac{mv^2}{R}$ (3).

Vật ở giới hạn trượt khi $f_{ms}$ đạt giá trị cực đại $kN$ (ở đây $N$ là phản lực của mặt đường lên ô tô, $N = mg$). Ta đặt $f_{ms} = kN$ (4). Thay $N = mg$, từ (3) và (4) ta có

$$kmg = \frac{mv^2}{R} \Rightarrow k = \frac{v^2}{gR} \quad (5).$$

Vì $v$ và $g$ không đổi, nên từ (5) ta thấy $k$ có giá trị lớn nhất khi $R = R_{\min}$ (tại điểm $A$): $k_{\max} = \dfrac{v^2}{gR_{\min}}$ (lấy $g = 10\text{ m/s}^2$; bản in ghi $k_{\max} = 0{,}25$, tương ứng với giá trị $a_{\max} = 2{,}5\text{ m/s}^2$ ở trên). Vậy khi hệ số ma sát $k \ge k_{\max}$ thì ô tô không bị trượt khi chuyển động theo elip. $\square$

*Nhận xét (Nguyễn Văn Thuận):* Bạn Nguyễn Mạnh Quân, 11 Lí, THPT chuyên Nguyễn Huệ, Hà Tây có lời giải tốt.
