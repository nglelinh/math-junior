---
layout: thtt_article
title: "Giải bài kỳ trước (Kỳ 569 — T1–T12, L1–L2)"
slug: "giai-bai-ky-truoc-569"
section: "Giải bài kỳ trước"
author: "Nhiều tác giả"
issue: 573
month: 3
year: 2025
magazine_pages: "26–35"
pages: "26–35"
lang: vi
permalink: /thtt/573/giai-bai-ky-truoc-569/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/573/photos/sec-giaibaikytruoc.webp' | relative_url }}" alt="Chuyên mục Giải bài kỳ trước">
</figure>

### Bài T1/569

*Tìm tất cả các số nguyên tố $p, q, r$ thỏa mãn: $p^2 = qr + 4$.*

**Lời giải.** Từ giả thiết $q$ và $r$ đều là các số nguyên tố thì $qr \ge 4$ nên $p^2 = qr + 4 \ge 8$, suy ra $p > 2$. Với $p = 3$ thì $qr = 9 - 4 = 5$ nên không tìm được các số nguyên tố $q, r$ thỏa mãn. Vậy số nguyên tố $p \ge 5$. Từ giả thiết có $qr = p^2 - 4 = (p - 2)(p + 2)$, suy ra $p - 2$ và $p + 2$ là các ước số của $qr$ mà $q$ và $r$ là các số nguyên tố nên $p - 2$ và $p + 2$ đều là các số nguyên tố, lúc đó $p - 2,\ p,\ p + 2$ là ba số nguyên tố lẻ liên tiếp.

- **Cách 1.** Giả sử rằng $r \ge q$. Khi chia cho $3$ thì số nguyên tố $p > 3$ chỉ có dạng là $3k + 1$ hoặc $3k + 2$ với $k$ là số nguyên dương. Nếu $p = 3k + 1$ thì $r = p + 2 = 3k + 3 = 3(k + 1)$ là hợp số (loại). Nếu $p = 3k + 2$ thì $q = p - 2 = 3k$ là số nguyên tố, điều này chỉ xảy ra khi $k = 1$, lúc đó $q = 3;\ p = 5$ và $r = 7$. Tương tự, khi $q \ge r$ thì chỉ có thể xảy ra $r = 3,\ p = 5$ và $q = 7$.
- **Cách 2.** Xét ba số lẻ liên tiếp khi chia cho $6$ thì phải có số chia hết cho $3$. Với ba số lẻ liên tiếp $p - 2,\ p,\ p + 2$ mà $p \ge 5$ thì số chia hết cho $3$ và là số nguyên tố chỉ là số $3$, mà $p \ge 5$ nên chỉ xảy ra $p - 2 = 3$, lúc đó $r = 3,\ p = 5$ và $q = 7$ hoặc $q = 3;\ p = 5$ và $r = 7$.

Vậy bài toán có hai nghiệm như trên.

*Nhận xét (Nguyễn Việt Hải):* Một số bạn không loại trừ $p = 2, 3$ nên phải thử nhiều trường hợp hơn. Các bạn lớp 6 có lời giải đúng: Nguyễn Thái Sơn (Bắc Ninh), Nguyễn Vũ Khang, Nguyễn Phương Hoa (Hà Nội), Hoàng Minh Đăng (Thanh Hóa), Trương Đình Quốc Anh (Nghệ An).

### Bài T2/569

*Cho tam giác $ABC$ vuông tại $A$ có đường trung tuyến $AD$, đường phân giác trong $BM$ ($D \in BC,\ M \in AC$). Đường vuông góc hạ từ $C$ xuống $BM$ cắt $BM$ tại $N$. Chứng minh $AN = CN$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/573/figures/fig-07-t2-c1.svg' | relative_url }}" alt="Hình vẽ Bài T2/569 — Cách 1">
</figure>

**Lời giải.**

- **Cách 1.** Tam giác $BNC$ vuông tại $N$, có $D$ là trung điểm cạnh $BC$ (giả thiết) nên $DN = BD = CD$. Do đó tam giác $BDN$ cân tại $D$, dẫn đến $\widehat{DBN} = \widehat{BND}$, mà $\widehat{ABN} = \widehat{DBN}$ (giả thiết) suy ra $\widehat{ABN} = \widehat{BND}$. Từ đó suy ra $DN \parallel AB$.
  Vì $DN \parallel AB$, $D$ là trung điểm cạnh $BC$ nên theo định lí đảo đường trung bình của tam giác $ABC$ ta có $P$ là trung điểm cạnh $AC$ (với $P = DN \cap AC$). Mặt khác, do $DN \parallel AB$ và $AB \perp AC$ nên $DN \perp AC$. Xét tam giác $ANC$ có $NP \perp AC,\ AP = PC$ nên cân tại $N$. Vậy $AN = CN$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/573/figures/fig-07-t2-c2.svg' | relative_url }}" alt="Hình vẽ Bài T2/569 — Cách 2">
</figure>

- **Cách 2** *(của bạn Nguyễn Đăng Khoa, 6C, THCS Phạm Văn Đồng, Nghĩa Hành, Quảng Ngãi).* Gọi $K$ là giao điểm của $AB$ và $NC$. Trong tam giác $KBC$ có $BN$ là đường phân giác đồng thời là đường cao nên là đường trung trực của đoạn thẳng $KC$. Suy ra $NK = NC$. Xét tam giác $ACK$ vuông tại $A$ có $AN$ là đường trung tuyến ứng với cạnh huyền $KC$ nên $AN = KN = NC$. Vậy $AN = CN$.

*Nhận xét (Trần Thị Kim Thanh):* Tuyên dương các bạn có lời giải ngắn gọn từ Hà Nội, Nghệ An, Quảng Ngãi, Đồng Tháp và Cộng hòa Áo (Lê Bạch Hải Đăng).

### Bài T3/569

*Tìm các số nguyên $x, y$ thỏa mãn:*
$$27x^3 y^3 + 4xy = x^2 + 4y^2 + 2x - 4y \quad (*).$$

**Lời giải.** Biến đổi $(*)$ thành:
$$\begin{aligned}
27x^3 y^3 &= (x^2 - 4xy + 4y^2) + (2x - 4y) \\
\Leftrightarrow 27x^3 y^3 + 1 &= (x - 2y)^2 + 2(x - 2y) + 1 \\
\Leftrightarrow (a + 1)(a^2 - a + 1) &= (x - 2y + 1)^2 \quad (**),\quad a = 3xy.
\end{aligned}$$
Do $x, y$ là các số nguyên nên $a + 1,\ a^2 - a + 1,\ x - 2y + 1$ cũng là các số nguyên.
Đặt $\text{ƯCLN}(a + 1, a^2 - a + 1) = d$, suy ra $(a + 1) \vdots d$ và $(a^2 - a + 1) \vdots d$.
Dẫn đến $(a + 1)^2 - (a^2 - a + 1) = 3a \vdots d \Rightarrow 3(a + 1) - 3a = 3 \vdots d$. Vì $a = 3xy$ nên $a \vdots d$, kết hợp với $(a + 1) \vdots d$ suy ra $1 \vdots d$, vậy $d = 1$.
Kết hợp với $(**)$ suy ra:
$$\begin{cases} a + 1 = u^2 \\ a^2 - a + 1 = v^2 \end{cases} \quad (u, v \in \mathbb{N};\ (u, v) = 1).$$
Xét phương trình $v^2 = a^2 - a + 1$ (với $a = u^2 - 1 \ge -1,\ a \in \mathbb{Z}$):
- Với $a = -1$ thì $3xy = -1$, vô lí do $x, y \in \mathbb{Z}$.
- Với $a = 0$ thì $3xy = 0$, suy ra $x = 0$ hoặc $y = 0$.
  - Nếu $x = 0$: thay vào $(*)$ ta có $4y^2 - 4y = 0 \Leftrightarrow y = 0$ hoặc $y = 1$.
  - Nếu $y = 0$: thay vào $(*)$ ta có $x^2 + 2x = 0 \Leftrightarrow x = 0$ hoặc $x = -2$.
- Với $a \ge 1$ thì $(a - 1)^2 < a^2 - a + 1 < (a + 1)^2 \Rightarrow (a - 1)^2 < v^2 < (a + 1)^2 \Rightarrow v^2 = a^2 \Rightarrow a^2 - a + 1 = a^2 \Rightarrow a = 1$. Suy ra $3xy = 1$, vô lí do $x, y \in \mathbb{Z}$.

Tóm lại, có ba cặp số nguyên $(x; y)$ là $(0; 0),\ (0; 1),\ (-2; 0)$ thỏa mãn điều kiện đã cho.

*Nhận xét (Phạm Thị Bạch Ngọc):* Đa số các bạn tham gia đều có lời giải đúng; tuyên dương các bạn từ Hà Nội, Hưng Yên, Quảng Ngãi, Lâm Đồng, Nghệ An và Hà Tĩnh.

### Bài T4/569

*Xét tam giác $ABC$ vuông tại $A$ có $B, C$ thay đổi. Gọi $G$ là trọng tâm và $r$ là bán kính đường tròn nội tiếp tam giác $ABC$. Tìm giá trị nhỏ nhất của biểu thức $\dfrac{GB^2 + GC^2}{r^2}$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/573/figures/fig-07-t4.svg' | relative_url }}" alt="Hình vẽ Bài T4/569 — Tam giác vuông ABC với trọng tâm G và đường tròn nội tiếp bán kính r">
</figure>

**Lời giải.** Đặt $BC = a,\ CA = b,\ AB = c$. Áp dụng định lí Pythagore ta có $a = \sqrt{b^2 + c^2}$. Gọi $M, N$ lần lượt là trung điểm của cạnh $AC, AB$. Ta có:
$$GB^2 + GC^2 = \frac{4}{9}(BM^2 + CN^2) = \frac{4}{9}(AB^2 + AM^2 + AC^2 + AN^2) = \frac{5}{9}(b^2 + c^2).$$
Lại có $b^2 + c^2 \ge 2bc$. Suy ra $GB^2 + GC^2 \ge \dfrac{10bc}{9}\ (1)$.
Vì tam giác $ABC$ vuông tại $A$ và $r$ là bán kính đường tròn nội tiếp, ta có $S_{ABC} = \dfrac{bc}{2} = \dfrac{(a + b + c)r}{2}$. Suy ra:
$$\frac{1}{r} = \frac{a + b + c}{bc} = \frac{\sqrt{b^2 + c^2} + b + c}{bc} \ge \frac{\sqrt{2bc} + 2\sqrt{bc} }{bc} = \frac{\sqrt{2} + 2}{\sqrt{bc} } \quad (2).$$
Từ $(1)$ và $(2)$ suy ra:
$$\frac{GB^2 + GC^2}{r^2} \ge \frac{10bc}{9} \cdot \frac{(\sqrt{2} + 2)^2}{bc} = \frac{60 + 40\sqrt{2} }{9}.$$
Đẳng thức xảy ra khi và chỉ khi $b = c$, hay tam giác $ABC$ vuông cân tại $A$.

*Nhận xét (Nguyễn Thanh Hồng):* Tuyên dương các bạn có lời giải tốt: Nguyễn Thành Nam (Hà Nội), Hoàng Văn Duy (Nghệ An), Đặng Đình Minh Trí (Hải Phòng).

### Bài T5/569

*Cho $a, b, c$ là các số thực dương thỏa mãn $a + b + c = 1$. Tìm giá trị lớn nhất của biểu thức:*
$$P = \frac{bc}{a^2(b + c)} + \frac{ca}{b^2(c + a)} + \frac{ab}{c^2(a + b)} - \left(\frac{1}{a^2} + \frac{1}{b^2} + \frac{1}{c^2}\right).$$

**Lời giải.** Sử dụng giả thiết $a + b + c = 1$ và áp dụng bất đẳng thức quen thuộc
$$4bc \le (b + c)^2 \Leftrightarrow \frac{bc}{b + c} \le \frac{b + c}{4} = \frac{1 - a}{4}$$
suy ra $\dfrac{bc}{a^2(b + c)} \le \dfrac{1 - a}{4a^2} = \dfrac{1}{4a^2} - \dfrac{1}{4a}$.
Tương tự: $\dfrac{ca}{b^2(c + a)} \le \dfrac{1}{4b^2} - \dfrac{1}{4b}$; $\dfrac{ab}{c^2(a + b)} \le \dfrac{1}{4c^2} - \dfrac{1}{4c}$.
Cộng theo vế ba bất đẳng thức trên ta được:
$$\frac{bc}{a^2(b + c)} + \frac{ca}{b^2(c + a)} + \frac{ab}{c^2(a + b)} \le \frac{1}{4}\left(\frac{1}{a^2} + \frac{1}{b^2} + \frac{1}{c^2}\right) - \frac{1}{4}\left(\frac{1}{a} + \frac{1}{b} + \frac{1}{c}\right).$$
Do đó:
$$P \le -\frac{3}{4}\left(\frac{1}{a^2} + \frac{1}{b^2} + \frac{1}{c^2}\right) - \frac{1}{4}\left(\frac{1}{a} + \frac{1}{b} + \frac{1}{c}\right).$$
Áp dụng bất đẳng thức Cauchy cho ba số dương, ta có $1 = a + b + c \ge 3\sqrt[3]{abc} \Leftrightarrow \dfrac{1}{\sqrt[3]{abc} } \ge 3$, suy ra:
$$\frac{1}{a} + \frac{1}{b} + \frac{1}{c} \ge \frac{3}{\sqrt[3]{abc} } \ge 9;\qquad \frac{1}{a^2} + \frac{1}{b^2} + \frac{1}{c^2} \ge \frac{3}{\sqrt[3]{(abc)^2} } \ge 27.$$
Do đó $P \le -\dfrac{3}{4} \cdot 27 - \dfrac{1}{4} \cdot 9 = -\dfrac{45}{2}$. Dấu đẳng thức xảy ra khi và chỉ khi $a = b = c = \dfrac{1}{3}$.
Vậy $\max P = -\dfrac{45}{2}$, đạt được khi và chỉ khi $a = b = c = \dfrac{1}{3}$.

*Nhận xét (Nguyễn Anh Dũng):* Cũng có thể dùng $(a + b + c)\left(\dfrac{1}{a} + \dfrac{1}{b} + \dfrac{1}{c}\right) \ge 9$ và $(a + b + c)^2 \le 3(a^2 + b^2 + c^2)$ để đánh giá hai tổng. Tuyên dương các bạn có lời giải tốt từ Hải Phòng, Hưng Yên, Nghệ An, Hà Nội và Thái Bình.

### Bài T6/569

*Cho hai số thực $a, b$ thay đổi và luôn thỏa mãn $2a^2 + 2ab + b^2 = \dfrac{4}{5}$. Tìm giá trị lớn nhất và giá trị nhỏ nhất của biểu thức $T = \dfrac{7a - 2b - 3}{4a + b + 3}$.*

**Lời giải.** Ta có:
$$2a^2 + 2ab + b^2 = \frac{4}{5} \Leftrightarrow (3a + 2b)^2 + (a - b)^2 = 4.$$
Đặt $x = 3a + 2b,\ y = a - b$ thì ta có $x^2 + y^2 = 4$; $7a - 2b = (3a + 2b) + 4(a - b) = x + 4y$; $4a + b = (3a + 2b) + (a - b) = x + y$. Do đó:
$$T = \frac{x + 4y - 3}{x + y + 3} \Leftrightarrow (T - 1)x + (T - 4)y + 3T + 3 = 0.$$
Trong mặt phẳng tọa độ $Oxy$, xét đường tròn $(C)$ tâm $O$, bán kính $R = 2$: $x^2 + y^2 = 4$ và đường thẳng $(d)$: $(T - 1)x + (T - 4)y + 3T + 3 = 0\ (*)$.
Tồn tại $a, b \Leftrightarrow$ đường tròn $(C)$ và đường thẳng $(d)$ có điểm chung $\Leftrightarrow d(O, (d)) \le R$:
$$\begin{aligned}
\frac{|3T + 3|}{\sqrt{(T - 1)^2 + (T - 4)^2} } \le 2 &\Leftrightarrow 9(T^2 + 2T + 1) \le 4(2T^2 - 10T + 17) \\
&\Leftrightarrow T^2 + 58T - 59 \le 0 \Leftrightarrow -59 \le T \le 1.
\end{aligned}$$
- $T = 1 \Leftrightarrow \begin{cases} x^2 + y^2 = 4 \\ -3y + 6 = 0 \end{cases} \Leftrightarrow \begin{cases} x = 0 \\ y = 2 \end{cases} \Rightarrow a = \dfrac{4}{5},\ b = -\dfrac{6}{5}$.
- $T = -59 \Leftrightarrow \begin{cases} x^2 + y^2 = 4 \\ 20x + 21y + 58 = 0 \end{cases} \Rightarrow \begin{cases} x = -\dfrac{40}{29} \\ y = -\dfrac{42}{29} \end{cases} \Rightarrow a = -\dfrac{124}{145},\ b = \dfrac{86}{145}$.

Vậy $\max T = 1,\ \min T = -59$.

*Nhận xét (Trần Hữu Nam):* Ngoài cách giải hình học trên, có thể dùng BĐT Bunyakovsky hoặc điều kiện có nghiệm phương trình bậc hai. Tuyên dương các bạn có lời giải tốt từ Hà Nội, Hưng Yên, Kiên Giang và TP. Hồ Chí Minh.

### Bài T7/569

*Tìm tất cả các số nguyên dương $n$ sao cho $26^n + 1$ là lũy thừa của một số nguyên dương với số mũ nguyên dương lớn hơn $1$.*

**Lời giải.** Giả sử $26^n + 1 = a^m$ với $a, m$ là các số nguyên dương lớn hơn $1$ và $a$ lẻ. Ta thấy $26^n + 1$ có chữ số tận cùng là $7$ nên không thể là số chính phương. Suy ra $m$ lẻ. Đặt $m = 2k + 1$ với $k$ nguyên dương. Khi đó:
$$2^n \cdot 13^n = 26^n = (a - 1)(a^{2k} + a^{2k - 1} + \dots + a + 1).$$
Suy ra $a - 1 \vdots 2^n$ vì $a^{2k} + a^{2k - 1} + \dots + a + 1$ là số lẻ. Suy ra $a - 1 \ge 2^n$ hay $a \ge 2^n + 1$. Do đó:
$$(2^n + 1)^m \le a^m = 26^n + 1 < 32^n + 1 < (2^n + 1)^5.$$
Suy ra $m < 5$. Do đó $m = 3$. Khi đó $26^n = a^3 - 1$ hay $(a - 1)(a^2 + a + 1) = 2^n \cdot 13^n$.
Đặt $d = (a - 1, a^2 + a + 1)$ thì $d \mid (a - 1)$ và $d \mid (a^2 + a + 1) = (a - 1)(a + 2) + 3$ nên $d \mid 3$. Hơn nữa $d \mid 26^n = 2^n \cdot 13^n$ nên phải có $d = 1$.
Vì $a^2 + a + 1 > 1$ và là số lẻ nên phải có $a^2 + a + 1 = 13^n$ và $a - 1 = 2^n$. Suy ra $a = 2^n + 1$ và
$$(2^n + 1)^2 + 2^n + 1 + 1 = 13^n \quad \text{hay} \quad 4^n + 3 \cdot 2^n + 3 = 13^n.$$
Suy ra $n = 1,\ a = 3$ (vì nếu $n \ge 2$ thì $4^n + 3 \cdot 2^n + 3 \equiv 3 \pmod{4}$ trong khi $13^n \equiv 1 \pmod{4}$).
Vậy $n = 1$ là số nguyên dương duy nhất thỏa mãn đề bài.

*Nhận xét (Hoàng Ngọc Minh):* Bạn Trương Khánh Chi (7A8, THCS Vĩnh Yên, Vĩnh Phúc) là học sinh nhỏ tuổi nhất có lời giải đúng; cùng các bạn từ Quảng Bình, Phú Yên, Phú Thọ, Hà Nội và Nghệ An.

### Bài T8/569

*Cho tam giác $ABC$ nội tiếp đường tròn $(O)$. Kẻ các đường cao $BK, CL$ của tam giác ($K \in AC,\ L \in AB$). $H$ là trực tâm tam giác $ABC$. Đường thẳng qua $H$ vuông góc với $KL$ cắt $BC$ tại $E$. $AO$ cắt $BC$ tại $S$. Chứng minh rằng tam giác $OES$ cân.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/573/figures/fig-07-t8.svg' | relative_url }}" alt="Hình vẽ Bài T8/569 — Tam giác ABC, trực tâm H và định lý Con Bướm">
</figure>

**Lời giải.** Ta chứng minh bài toán trong trường hợp tam giác $ABC$ có ba góc nhọn. Các trường hợp góc $A$ tù, góc $B$ tù, góc $C$ tù phép chứng minh hoàn toàn tương tự.

Gọi $M$ là trung điểm của $BC$. $AM$ cắt lại đường tròn $(O)$ tại $D$. $AS$ cắt lại đường tròn $(O)$ tại $J$. Đường tròn đường kính $AH$ cắt đường tròn $(O)$ tại $F$ ($F \ne A$). Ta có:
$$JC \perp AC,\ BH \perp AC \Rightarrow BH \parallel CJ, \qquad CH \perp AB,\ JB \perp AB \Rightarrow JB \parallel CH.$$
Từ đó tứ giác $BHCJ$ là hình bình hành, suy ra ba điểm $H, M, J$ thẳng hàng. Lại có $\widehat{AFH} = 90^\circ,\ \widehat{AFJ} = 90^\circ$ suy ra bốn điểm $F, H, M, J$ thẳng hàng. Ta sẽ chứng tỏ rằng ba điểm $D, E, F$ thẳng hàng.

Thật vậy, gọi $E'$ là giao điểm của $DF$ với cạnh $BC$. Sử dụng định lý Con Bướm cho dây cung $BC$ với $M$ là trung điểm, hai dây cung $AD, FJ$ cùng đi qua $M$ ta thấy $MS = ME'$, suy ra tứ giác $HE'JS$ là hình bình hành, dẫn đến $HE' \parallel SJ$ hay $HE' \parallel AJ$. Dễ chứng minh $AJ \perp KL$. Từ đó $HE' \perp KL$ suy ra $E$ trùng với $E'$. Nói cách khác $M$ là trung điểm của $ES$. Kết hợp với $OM \perp ES$ ta có tam giác $OES$ cân tại $O$.

*Nhận xét (Hồ Quang Vinh):* Nhiều bạn học sinh từ Hà Nội, Phú Thọ, Hưng Yên, Nam Định, Nghệ An, Hà Tĩnh, Thừa Thiên Huế, Quảng Nam, Lâm Đồng, Đồng Tháp, Bình Định, Long An, Kiên Giang, Sóc Trăng và TP. Hồ Chí Minh có lời giải tốt.

### Bài T9/569

*Giải hệ phương trình trên tập hợp các số thực:*
$$\text{(I)} \begin{cases} y + x^2 = 4x & (1) \\ z + y^2 = 4y & (2) \\ x + z^2 = 4z & (3). \end{cases}$$

**Lời giải 1** *(của Nguyễn Kim Thành, Vương Khánh Toàn, Huỳnh Nguyễn Lê Minh và một số bạn khác).* Ta có:
$$\text{(I)} \Leftrightarrow \begin{cases} (x - 2)^2 = 4 - y \\ (y - 2)^2 = 4 - z \\ (z - 2)^2 = 4 - x \end{cases} \Leftrightarrow \begin{cases} (x - 2)^2 = 2 - y + 2 \\ (y - 2)^2 = 2 - z + 2 \\ (z - 2)^2 = 2 - x + 2 \end{cases} \quad \text{(II)}.$$
Đặt $2 - x = 2X;\ 2 - y = 2Y;\ 2 - z = 2Z$. Khi đó:
$$\text{(II)} \Leftrightarrow \begin{cases} 4X^2 = 2(Y + 1) \\ 4Y^2 = 2(Z + 1) \\ 4Z^2 = 2(X + 1) \end{cases} \Leftrightarrow \begin{cases} 2X^2 = Y + 1 \\ 2Y^2 = Z + 1 \\ 2Z^2 = X + 1 \end{cases} \quad \text{(III)}.$$
Do đó $X \ge -1;\ Y \ge -1;\ Z \ge -1$.

- **TH1:** $X \ge 1$. Khi ấy $Z^2 \ge 1 \Rightarrow Z \ge 1 \Rightarrow Y^2 \ge 1 \Rightarrow Y \ge 1$. Không giảm tổng quát, coi $X \ge Y \ge 1$. Khi đó $Y + 1 = 2X^2 \ge 2Y^2 = Z + 1 \Rightarrow Y \ge Z$, và $Z + 1 = 2Y^2 \ge 2Z^2 = X + 1 \Rightarrow Z \ge X$. Vậy $X \ge Y \ge Z \ge X \Rightarrow X = Y = Z$. Thay vào (III) ta được $X = Y = Z = 1 \Rightarrow x = y = z = 0$.
- **TH2:** $-1 \le X < 1$. Đặt $X = \cos t\ (0 < t \le \pi)$. Thay vào (III) ta được:
  $$Y = 2X^2 - 1 = 2\cos^2 t - 1 = \cos 2t, \qquad Z = 2Y^2 - 1 = 2\cos^2 2t - 1 = \cos 4t.$$
  Do đó $X = \cos t = 2Z^2 - 1 = 2\cos^2 4t - 1 = \cos 8t$. Suy ra $8t = \pm t + 2k\pi \Leftrightarrow t = \dfrac{2k\pi}{7},\ k = 1, 2, 3$ hoặc $t = \dfrac{2l\pi}{9},\ l = 1, 2, 3, 4$.
  Khi $l = 3$ thì $t = \dfrac{2\pi}{3}$ và $X = \cos\dfrac{2\pi}{3} = -\dfrac{1}{2} \Rightarrow x = 2 - 2X = 3 \Rightarrow y = z = 3$.

*Kết luận:* Hệ đã cho có nghiệm $(0, 0, 0)$, $(3, 3, 3)$ và $(2 - 2\cos t,\ 2 - 2\cos 2t,\ 2 - 2\cos 4t)$ với $t = \dfrac{2k\pi}{7},\ k = 1, 2, 3$ và $t = \dfrac{2l\pi}{9},\ l = 1, 2, 4$.

**Lời giải 2** *(của tác giả Trần Văn Lâm).* Đặt $f(x) = 4x - x^2$. Khi ấy hệ trở thành $f(f(f(x))) = x$. Đây là phương trình đa thức bậc tám, do đó có tối đa $8$ nghiệm (các điểm bất động của hàm $f(f(f(x)))$). Đặt $h(x) = f(x + 2) - 2 = 2 - x^2$ thì ta có $h(h(h(x))) = f(f(f(x))) - 2$, với điểm bất động $x$ của $f(f(f(x))) - x$ liên hệ với điểm bất động $x - 2$ của $h(h(h(x))) - x$.
Vì $h(-2\cos t) = 2 - 4\cos^2 t = -2\cos 2t$, $h(h(-2\cos t)) = -2\cos 4t$, $h(h(h(-2\cos t))) = -2\cos 8t$, nên phương trình $h(h(h(x))) = x$ có nghiệm là $\cos t = \cos 8t$. Đến đây giải theo cách giải 1.

*Nhận xét (Tạ Duy Phượng):* Tuyên dương các bạn có lời giải tốt từ Hà Nội, Kiên Giang, Lâm Đồng, Long An, Phú Thọ, Quảng Bình, Quảng Nam và TP. Hồ Chí Minh.

### Bài T10/569

*Cho dãy số $(u_n)$ được xác định bởi*
$$\begin{cases} u_1 = 3 \\ u_n = 3u_{n - 1} + 2n^3 - 13n^2 + 23n - 6, \quad \text{với } n = 2, 3, \dots \end{cases}$$
*Tìm tất cả các số nguyên tố $p$ thỏa mãn $u_p$ chia hết cho $p$.*

**Lời giải** *(của bạn Nguyễn Trần Ngọc Thiện, 11A1, THPT số 1 Tuy Phước, Bình Định).* Ta có:
$$u_n = 3u_{n - 1} + 2n^3 - 13n^2 + 23n - 6 \Leftrightarrow u_n + n^3 - 2n^2 + n + 3 = 3\big(u_{n - 1} + (n - 1)^3 - 2(n - 1)^2 + (n - 1) + 3\big).$$
Đặt $v_n = u_n + n^3 - 2n^2 + n + 3 \Rightarrow v_n = 3v_{n - 1} \Rightarrow (v_n)$ là cấp số nhân với công bội là $3$, $v_1 = 6$.
Suy ra $v_n = 6 \cdot 3^{n - 1} \Rightarrow u_n = 6 \cdot 3^{n - 1} - (n^3 - 2n^2 + n + 3)$.
Do đó $u_p = 6 \cdot 3^{p - 1} - (p^3 - 2p^2 + p + 3) = 2 \cdot 3^p - (p^3 - 2p^2 + p + 3)$.
Theo định lý Fermat bé ta có: $3^p \equiv 3 \pmod{p}$. Lại có $p^3 - 2p^2 + p + 3 \equiv 3 \pmod{p}$.
Vậy $u_p \equiv 2 \cdot 3 - 3 \equiv 3 \pmod{p}$. Với $u_p \equiv 0 \pmod{p} \Rightarrow 3 \equiv 0 \pmod{p} \Rightarrow p = 3$.

*Nhận xét (Đặng Hùng Thắng):* Bài này được nhiều bạn tham gia giải và có lời giải đúng từ Kiên Giang, Phú Yên, Hưng Yên, Lâm Đồng, Bình Định, Phú Thọ, Long An, Sóc Trăng, Hà Nội, TP. Hồ Chí Minh, Hà Tĩnh, Quảng Nam, Bà Rịa – Vũng Tàu và Nghệ An.

### Bài T11/569

*Xác định tất cả các hàm $f: \mathbb{Z} \to \mathbb{Z}$ thỏa mãn:*
$$f(a - f(b)) = f(f(a)) - f(b) - 1 \quad (1)$$
*với mọi $a, b \in \mathbb{Z}$.*

**Lời giải.** Ký hiệu $P(u, v)$ là phép thế $a = u$ và $b = v$ vào $(1)$.
- Từ $P(a, f(a))$ ta được: $f(a - f(f(a))) = f(f(a)) - f(f(a)) - 1 = -1,\ \forall a \in \mathbb{Z}\ (2)$.
- Từ $P(a, a - f(a))$ kết hợp $(2)$ ta thu được: $f(a + 1) = f(f(a)),\ \forall a \in \mathbb{Z}$.
- Do đó $f(a + 1) = f((f(a) - 1) + 1) = f(f(f(a) - 1))\ (3),\ \forall a \in \mathbb{Z}$.
- Thực hiện $P(f(a) - 1, a)$ và dùng $(3)$ ta có:
  $$f(-1) = f(f(f(a) - 1)) - f(a) - 1 = f(a + 1) - f(a) - 1 \Rightarrow f(a + 1) = f(a) + f(-1) + 1,\ \forall a \in \mathbb{Z}.$$

Xét hai trường hợp:
- Nếu $f(-1) = -1$ thì $f(a + 1) = f(a)$ với mọi $a \in \mathbb{Z}$, suy ra $f(a) = -1,\ \forall a \in \mathbb{Z}$ (thỏa mãn $(1)$).
- Nếu $f(-1) \ne -1$, đặt $p = f(-1) + 1 \in \mathbb{Z} \setminus \{0\}$, ta có $f(a + 1) = f(a) + p,\ \forall a \in \mathbb{Z}$. Bằng quy nạp hai phía với $q = f(0)$, ta thu được $f(a) = pa + q,\ \forall a \in \mathbb{Z}$. Thay lại vào $(1)$:
  $$p(a - pb - q) + q = p(pa + q) + q - bp - q - 1 \Leftrightarrow (p - p^2)a + (p - p^2)b + q + 1 - 2pq = 0,\ \forall a, b \in \mathbb{Z}.$$
  Suy ra $p = 1,\ q = 1$, tức là $f(a) = a + 1,\ \forall a \in \mathbb{Z}$.

Thử lại thấy cả hai hàm $f(a) = -1$ và $f(a) = a + 1$ ($a \in \mathbb{Z}$) đều thỏa mãn.

*Nhận xét (Nguyễn Văn Mậu):* Tuyên dương các bạn có lời giải đúng từ TP. Hồ Chí Minh, Kiên Giang, Lâm Đồng, Phú Thọ, Quảng Bình và Bà Rịa – Vũng Tàu.

### Bài T12/569

*Cho tam giác không cân $ABC$ có $(I)$ là đường tròn nội tiếp. Gọi $E, F$ thứ tự là tiếp điểm của $(I)$ với $CA, AB$. Đường tròn bàng tiếp trong góc $A$ tiếp xúc với cạnh $BC$ tại $G$. Các tia $IB, IC$ lần lượt cắt $AG$ tại $M, N$. Gọi $L, K$ tương ứng là trung điểm của $AG, BC$.*
a) *Chứng minh các đường tròn ngoại tiếp tam giác $MBF, NCE, BIC$ cùng đi qua một điểm.*
b) *Gọi $J$ là trực tâm tam giác $IMN$. Chứng minh ba điểm $L, K, J$ thẳng hàng.*

**Lời giải.** Ký hiệu $(XY)$ là đường tròn đường kính $XY$. Ta sử dụng hai bổ đề quen thuộc:

- **Bổ đề 1:** Với $(I)$ và $(I_a)$ là đường tròn nội tiếp và bàng tiếp góc $A$ của $\triangle ABC$; $D, E, F$ là các tiếp điểm của $(I)$ trên $BC, CA, AB$; $G$ là tiếp điểm của $(I_a)$ trên $BC$; $D'$ đối xứng với $D$ qua $I$. Khi đó: (a) $DA$ là đường đối trung của $\triangle DEF$; (b) $BD = CG$ và $A, D', G$ thẳng hàng.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/573/figures/fig-07-t12-h1.svg' | relative_url }}" alt="Hình 1 — Bổ đề 1 cho Bài T12/569">
</figure>

- **Bổ đề 2:** Cho bốn điểm $A, B, C, D$ không có ba điểm nào thẳng hàng, $E = AB \cap CD$, $F = AD \cap CB$. Khi đó các đường tròn $(AC), (BD), (EF)$ có chung trục đẳng phương $\Delta$, và trực tâm các tam giác $ABF, ADE, CBE, CDF$ cùng nằm trên $\Delta$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/573/figures/fig-07-t12-h2.svg' | relative_url }}" alt="Hình 2 — Bổ đề 2 về đường thẳng Steiner – trục đẳng phương">
</figure>

Trở lại bài toán T12:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/573/figures/fig-07-t12-h3.svg' | relative_url }}" alt="Hình 3 — Hình vẽ chứng minh Bài T12/569">
</figure>

a) Gọi $D$ là tiếp điểm của $(I)$ trên $BC$ và $P$ là hình chiếu vuông góc của $D$ lên $AG$. Do $NP \perp DP,\ NC \perp DE$ và $EC$ tiếp xúc với $(I)$ nên:
$$(NP, NC) \equiv (DP, DE) \equiv (EP, EC) \pmod{\pi}.$$
Suy ra $P \in (NCE)$. Tương tự $P \in (MBF)$. Gọi $Q \ne P$ là giao điểm thứ hai của $(NCE)$ và $(MBF)$, ta có:
$$(CI, CQ) \equiv (CN, CQ) \equiv (PN, PQ) \equiv (PM, PQ) \equiv (BM, BQ) \equiv (BI, BQ) \pmod{\pi}.$$
Do đó $Q \in (BIC)$, suy ra ba đường tròn $(MBF), (NCE), (BIC)$ cùng đi qua $Q$.

b) Gọi $H$ là trực tâm $\triangle BIC$; $R, O$ lần lượt là trung điểm $EF, MN$; $M', N'$ là hình chiếu của $M, N$ trên $BC$; $D'$ đối xứng với $D$ qua $I$.
Vì $DE \parallel HB,\ DF \parallel HC$ và $DB$ tiếp xúc với $(I)$ nên:
$$(DE, DF) \equiv -(HC, HB) \pmod{\pi}, \qquad (ED, EF) \equiv -(CH, CB) \pmod{\pi},$$
do đó $\triangle HCB$ và $\triangle DEF$ đồng dạng ngược hướng. Suy ra $(HC, HK) \equiv -(DE, DR) \equiv (DR, DE) \equiv (DF, DA) \pmod{\pi}$, kết hợp $HC \parallel DF$ cho ta $HK \parallel DA$. Do $K, L$ là trung điểm $BC, AG$ và theo Bổ đề 1, đường thẳng $HK$ đi qua $L\ (1)$.

Mặt khác theo Bổ đề 1, $IK \parallel D'G \equiv MN$. Vì $O$ là trung điểm $MN$ nên $I(BCOK) = I(MNOK) = -1$. Với $K$ là trung điểm $BC$, ta suy ra $IO \parallel BC$, kết hợp $I$ là trung điểm $DD'$ suy ra $O$ là trung điểm $D'G$. Do $K$ là trung điểm $DG$ nên $OK \parallel D'D \perp BC$, kéo theo $OK \parallel MM' \parallel NN'$, tức $K$ là trung điểm $M'N'$.
Từ đó $P_{K/(BN)} = \overline{KB} \cdot \overline{KN'} = \overline{KC} \cdot \overline{KM'} = P_{K/(CM)}$, nghĩa là $K$ nằm trên trục đẳng phương của hai đường tròn $(BN)$ và $(CM)$. Áp dụng Bổ đề 2 cho bốn điểm $B, I, N, G$ (với $BG \cap IN = C$, $BI \cap GN = M$) ta được $H, K, J$ thẳng hàng $(2)$.
Từ $(1)$ và $(2)$ suy ra $L, J, K$ thẳng hàng.

*Nhận xét (Nguyễn Minh Hà):* Bài toán khó, chỉ có hai bạn gửi lời giải là Trần Việt Tùng (Phú Thọ) và Trần Đức Phát (Quảng Bình, lời giải của bạn Phát chính là lời giải của tác giả).

### Bài L1/569

*Thả một cục nước đá lạnh vào xô nước. Tổng khối lượng hỗn hợp là $M = 10\text{ kg}$; đồ thị nhiệt độ $t^\circ\text{C}$ theo thời gian $\tau$ (phút) cho như hình vẽ (nhiệt độ giữ $0^\circ\text{C}$ trong $50$ phút đầu rồi tăng tuyến tính lên $2^\circ\text{C}$ tại phút thứ $60$). Biết nhiệt dung riêng của nước $c = 4200\text{ J/(kg}\cdot\text{K)}$ và nhiệt nóng chảy của nước đá $\lambda = 3{,}4 \cdot 10^5\text{ J/kg}$. Bỏ qua mất mát nhiệt, tìm khối lượng nước đá ban đầu.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/573/figures/fig-07-l1.svg' | relative_url }}" alt="Hình vẽ Bài L1/569 — Đồ thị nhiệt độ t theo thời gian tau">
</figure>

**Lời giải.** Trong $\Delta\tau_1 = 50$ phút đầu tiên, nước đá tan hết ở $0^\circ\text{C}$; sau đó toàn bộ lượng nước nóng lên. Gọi $Q$ là công suất thu nhiệt từ môi trường (nhiệt lượng thu được mỗi giây). Ta có:
$$\lambda m = Q\Delta\tau_1 \quad (1), \qquad Mc\Delta t = Q\Delta\tau_2 \quad (2).$$
Từ $(1)$ và $(2)$ suy ra:
$$m = \frac{Mc}{\lambda} \cdot \frac{\Delta t}{\Delta\tau_2} \cdot \Delta\tau_1 \quad (3).$$
Từ đồ thị, ứng với $\Delta\tau_2 = 10$ phút thì $\Delta t = 2^\circ\text{C}$. Thay vào $(3)$:
$$m = \frac{10 \cdot 4200}{3{,}4 \cdot 10^5} \cdot \frac{2 \cdot 50}{10} \approx 1{,}24\text{ kg}.$$
Vậy khối lượng nước đá ban đầu là $1{,}24\text{ kg}$.

*Nhận xét (Đinh Thị Thái Quỳnh):* Chúc mừng các bạn Đỗ Hà Duy Kha, Nguyễn Ngọc Trâm, Lê Thị Hồng Nga (TTGDNN – GDTX quận Ô Môn, Cần Thơ) có lời giải đúng.

### Bài L2/569

*Điện năng truyền từ máy phát đến khu dân cư qua đường dây một pha với hiệu suất $H = 90\%$. Khi nhu cầu tiêu thụ tăng thêm $11\%$ mà công suất máy phát không đổi, người ta dùng máy biến áp tăng điện áp trước khi truyền đi. Coi hệ số công suất $k$ không đổi ($\mathcal{P} = kUI$). Tính tỉ số số vòng dây giữa cuộn thứ cấp và cuộn sơ cấp.*

**Lời giải.** Gọi $\mathcal{P}$ là công suất phát, $\Delta\mathcal{P}$ là công suất hao phí, $\mathcal{P}_t$ là công suất tải và $n$ là tỉ số vòng dây thứ cấp/sơ cấp.
Ban đầu $H = 1 - \dfrac{\Delta\mathcal{P} }{\mathcal{P} } = 90\% \Rightarrow \Delta\mathcal{P} = 0{,}1\mathcal{P}$ và $\mathcal{P}_t = 0{,}9\mathcal{P}$.
Ta có $\Delta\mathcal{P} = RI^2 = R\dfrac{\mathcal{P}^2}{k^2 U^2}$ và $\mathcal{P} = \mathcal{P}_t + \Delta\mathcal{P}\ (1)$.
Khi tăng điện áp lên $n$ lần ($U' = nU$), công suất tải mới là $\mathcal{P}_t' = 1{,}11\mathcal{P}_t$ và công suất hao phí mới là $\Delta\mathcal{P}' = \dfrac{\Delta\mathcal{P} }{n^2}$.
Do đó $\mathcal{P} = 1{,}11\mathcal{P}_t + \dfrac{\Delta\mathcal{P} }{n^2}\ (2)$.
Từ $(1)$ và $(2)$ suy ra $0{,}001\mathcal{P} = \dfrac{0{,}1\mathcal{P} }{n^2} \Rightarrow n^2 = 100 \Rightarrow n = 10$.

*Nhận xét (Nguyễn Xuân Quang):* Hoan nghênh bạn Lê Khánh Duy (10E5, TH, THCS&THPT Lê Thánh Tông, Q. Tân Phú, TP. Hồ Chí Minh) có lời giải đúng.
