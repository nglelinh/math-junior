---
layout: thtt_article
title: "Giải bài kỳ trước (Kỳ 563 — T1–T12, L1–L2)"
slug: "giai-bai-ky-truoc-563"
section: "Giải bài kỳ trước"
author: "Nhiều tác giả"
issue: 567
month: 9
year: 2024
magazine_pages: "24–32"
pages: "24–32"
lang: vi
permalink: /thtt/567/giai-bai-ky-truoc-563/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/567/photos/sec-giai-bai-ky-truoc.webp' | relative_url }}" alt="Chuyên mục Giải bài kỳ trước">
</figure>

## CÁC LỚP THCS

### Bài T1/563
*Cho $A = n^4 + 2n^3 + 3n^2 + 2n + 1$ với $n$ là số tự nhiên. Tìm số dư khi chia $A$ cho $4$.*

**Lời giải.** *Nhận xét:* Trong hai số nguyên liên tiếp thì có một số chẵn, do đó tích hai số nguyên liên tiếp chia hết cho $2$. Theo nhận xét trên ta có $2n^2 + 2n = 2n(n+1)$ chia hết cho $4$.
Theo nhận xét trên ta có:
$$n^4 + 2n^3 + n^2 = n^2(n^2 + 2n + 1) = n^2(n+1)^2 = [n(n+1)]^2$$
chia hết cho $4$. Từ hai kết quả trên thì
$$A = n^4 + 2n^3 + 3n^2 + 2n + 1 = (n^4 + 2n^3 + n^2) + (2n^2 + 2n) + 1$$
chia cho $4$ dư $1$.

*Nhận xét.* Có thể giải bài trên bằng cách xét $n$ là số chẵn và $n$ là số lẻ. Tuyên dương các bạn có lời giải đúng ở Thái Bình, Nghệ An, Quảng Ngãi và Cộng hòa Áo.

*NGUYỄN VIỆT HẢI*

---

### Bài T2/563
*Cho tam giác $ABC$ có $\widehat{A} = 110^\circ$, $\widehat{C} = 30^\circ$. Trên cạnh $BC$ lấy điểm $M$ sao cho $\widehat{AMC} = 100^\circ$. Chứng minh rằng $CM = AB$.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/567/figures/fig-06-1.svg' | relative_url }}" alt="Hình vẽ Bài T2/563 — Tam giác ABC, điểm M trên BC, tam giác đều BCD và điểm E">
  <figcaption>Hình minh họa Bài T2/563</figcaption>
</figure>

Dựng tam giác đều $BCD$ sao cho các điểm $A, D$ cùng thuộc nửa mặt phẳng bờ $BC$. Xét $\triangle ACB$ và $\triangle ACD$ có: $AC$ chung, $\widehat{ACB} = \widehat{ACD} = 30^\circ$, $CD = CB \Rightarrow \triangle ACD = \triangle ACB \Rightarrow AD = AB$.
Vậy $\triangle ABD$ cân tại $A$. Ta có:
$$\widehat{BAD} = 360^\circ - \widehat{BAC} - \widehat{DAC} = 360^\circ - 110^\circ - 110^\circ = 140^\circ.$$
Trên tia đối của tia $BC$ lấy điểm $E$ sao cho $BE = BA$. Khi đó:
$$\widehat{ABE} = \widehat{ACB} + \widehat{BAC} = 30^\circ + 110^\circ = 140^\circ = \widehat{BAD}.$$
Từ đó $\triangle BAD = \triangle EBA$ (c.g.c), suy ra $AE = BD = BC$ $(1)$.
Lại có $\widehat{AEB} = \dfrac{180^\circ - \widehat{ABE}}{2} = \dfrac{180^\circ - 140^\circ}{2} = 20^\circ \Rightarrow \widehat{EAM} = \widehat{AMC} - \widehat{AEB} = 100^\circ - 20^\circ = 80^\circ$.
Mặt khác $\widehat{EMA} = 180^\circ - \widehat{AMC} = 80^\circ = \widehat{EAM}$ nên $\triangle EAM$ cân tại $E$, suy ra $EM = EA$ $(2)$.
Từ $(1)$ và $(2)$ ta thấy $BC = EM$. Do đó $CM = BE = AB$, ta được điều phải chứng minh.

*Nhận xét.* Bạn Huỳnh Diễm Quỳnh (6B, THCS Phạm Văn Đồng, Nghĩa Hành, Quảng Ngãi) cũng đưa ra một cách giải tốt bằng cách lấy điểm $N$ đối xứng với $M$ qua $AC$.

*HỒ HẢI*

---

### Bài T3/563
*Tìm các số nguyên dương $a, b$ thỏa mãn $a^4 - 21a^2b^2 + 4b^4$ là ước của $25137$.*

**Lời giải.** Ta có $25137 = 3^3 \cdot 7^2 \cdot 19$. Giả sử $a^4 - 21a^2b^2 + 4b^4$ là ước của $25137$.
- Ta chứng minh $a^4 - 21a^2b^2 + 4b^4$ không chia hết cho $3$. Thật vậy, nếu $a^4 - 21a^2b^2 + 4b^4 \;\vdots\; 3 \Rightarrow a^4 + b^4 \;\vdots\; 3$. Vì mỗi số $a^4, b^4$ chia cho $3$ chỉ có các số dư $0, 1$ nên $a^4 + b^4 \;\vdots\; 3 \Leftrightarrow a \;\vdots\; 3, b \;\vdots\; 3 \Rightarrow a^4 - 21a^2b^2 + 4b^4 \;\vdots\; 81$. Mà $25137 = 3^3 \cdot 7^2 \cdot 19$ không chia hết cho $81$ (mâu thuẫn). Do đó $a^4 - 21a^2b^2 + 4b^4$ không chia hết cho $3$.
- Tương tự, nếu $a^4 - 21a^2b^2 + 4b^4 \;\vdots\; 7 \Rightarrow a^4 + 4b^4 \;\vdots\; 7$. Vì mỗi số $a^4, b^4$ chia cho $7$ chỉ có các số dư $0, 1, 2, 4$ nên $a^4 + 4b^4 \;\vdots\; 7 \Leftrightarrow a \;\vdots\; 7, b \;\vdots\; 7 \Rightarrow a^4 - 21a^2b^2 + 4b^4 \;\vdots\; 7^4$, mâu thuẫn với $25137 = 3^3 \cdot 7^2 \cdot 19$ không chia hết cho $7^4$. Do đó $a^4 - 21a^2b^2 + 4b^4$ không chia hết cho $7$.

Như vậy $(a^4 - 21a^2b^2 + 4b^4, 3^3 \cdot 7^2) = 1$.
Lại có:
$$a^4 - 21a^2b^2 + 4b^4 = (a^2 + 2b^2)^2 - (5ab)^2 = (a^2 - 5ab + 2b^2)(a^2 + 5ab + 2b^2)$$
nên nếu $a^4 - 21a^2b^2 + 4b^4$ là ước của $25137$ thì mỗi số $a^2 - 5ab + 2b^2$, $a^2 + 5ab + 2b^2$ là ước của $19$. Vì $a^2 + 5ab + 2b^2 \ge 8$ nên phải có:
$$a^2 + 5ab + 2b^2 = 19 \Rightarrow 2b^2 \le 13 \Rightarrow \left[\begin{aligned} b &= 1 \\ b &= 2. \end{aligned}\right.$$
- Nếu $b = 1 \Rightarrow a^2 + 5a = 17$, không thỏa mãn với $a$ là số nguyên dương.
- Nếu $b = 2 \Rightarrow a^2 + 10a = 11 \Rightarrow a = 1$. Thử lại, bài toán thỏa mãn.

Vậy các số phải tìm là $(a, b) = (1, 2)$.

*Nhận xét.* Điều then chốt là chứng minh $(a^4 - 21a^2b^2 + 4b^4, 3^3 \cdot 7^2) = 1$ (dùng tính chất: nếu $a, b \in \mathbb{N}, p \in \{3; 7\}$ và $a^2 + b^2 \;\vdots\; p$ thì $a \;\vdots\; p$ và $b \;\vdots\; p$). Bạn Hoàng Văn Nhân (8C, THCS Lý Nhật Quang, Đô Lương, Nghệ An) có lời giải tốt.

*NGUYỄN ANH DŨNG*

---

### Bài T4/563
*Cho $BC$ là dây cố định (khác đường kính) của đường tròn $(O)$ và một điểm $A$ di động trên cung lớn $\overset{\frown}{BC}$. Đường phân giác của góc $\widehat{BAC}$ cắt đường tròn $(O)$ tại điểm thứ hai $D$. Gọi $M$ là trung điểm của $AD$. Đường tròn ngoại tiếp tam giác $ABM$ cắt $AC$ tại $E$, kẻ đường kính $AN$ của đường tròn ngoại tiếp tam giác $ABM$. Chứng minh rằng đường thẳng $NE$ luôn đi qua một điểm cố định khi $A$ thay đổi trên cung lớn $\overset{\frown}{BC}$.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/567/figures/fig-06-2.svg' | relative_url }}" alt="Hình vẽ Bài T4/563 — Đường tròn (O), dây BC, phân giác AD, đường kính DF và đường tròn (ABM)">
  <figcaption>Hình minh họa Bài T4/563</figcaption>
</figure>

Kẻ đường kính $DF$ của đường tròn $(O)$ (cắt $BC$ tại trung điểm $I$).
Vì tứ giác $ABDC$ nội tiếp nên $\widehat{BCA} = \widehat{BDA}$. Vì tứ giác $ABME$ nội tiếp nên $\widehat{BEC} = \widehat{BMD}$.
Từ đó suy ra $\triangle DMB \sim \triangle CEA$ (g.g). Ta có:
$$\frac{DM}{CE} = \frac{DB}{CB} \Rightarrow \frac{DA}{CE} = \frac{2DB}{CB} = \frac{DC}{IC} \quad (1).$$
Mặt khác, theo hệ thức trong tam giác vuông, ta có $CD \cdot CF = CI \cdot DF \Rightarrow \dfrac{CD}{CI} = \dfrac{DF}{CF}$ $(2)$.
Từ $(1)$ và $(2)$ suy ra $\dfrac{DA}{CE} = \dfrac{DF}{CF}$. Mặt khác $\widehat{ADF} = \widehat{ACF}$.
Từ đó $\triangle DAF \sim \triangle CEF$ (c.g.c), nên $\widehat{CEF} = 90^\circ$. Lại do $AN$ là đường kính nên $NE \perp AC$. Vậy $N, E, F$ thẳng hàng, nghĩa là $NE$ đi qua điểm $F$ cố định.

*Nhận xét.* Không có bạn nào có lời giải tốt cho bài toán này.

*NGUYỄN THANH HỒNG*

---

### Bài T5/563
*Cho các số dương $a_1, a_2, \dots, a_n$ với $n \in \mathbb{N}, n > 3$. Chứng minh rằng*
$$\frac{4a_1^2 + (a_n - a_2)^2}{2a_1^2 + a_n^2 + a_2^2} + \frac{4a_2^2 + (a_1 - a_3)^2}{2a_2^2 + a_1^2 + a_3^2} + \dots + \frac{4a_n^2 + (a_{n-1} - a_1)^2}{2a_n^2 + a_{n-1}^2 + a_1^2} \ge n \quad (1).$$

**Lời giải.** *Nhận xét:* Với $m$ và $n$ là hai số dương, ta có $\dfrac{x^2}{m} + \dfrac{y^2}{n} \ge \dfrac{(x+y)^2}{m+n}$ $(2)$, vì $(2) \Leftrightarrow (nx - my)^2 \ge 0$. Dấu bằng xảy ra khi và chỉ khi $\dfrac{x}{m} = \dfrac{y}{n}$.

Biến đổi và áp dụng bất đẳng thức $(2)$ ta có:
$$\frac{4a_1^2 + (a_n - a_2)^2}{2a_1^2 + a_n^2 + a_2^2} = \frac{2(2a_1^2 + a_n^2 + a_2^2) - (a_n + a_2)^2}{2a_1^2 + a_n^2 + a_2^2} = 2 - \frac{(a_n + a_2)^2}{2a_1^2 + a_n^2 + a_2^2} \ge 2 - \left(\frac{a_n^2}{a_n^2 + a_1^2} + \frac{a_2^2}{a_1^2 + a_2^2}\right).$$

Lập luận tương tự, ta có:
$$\frac{4a_2^2 + (a_1 - a_3)^2}{2a_2^2 + a_1^2 + a_3^2} \ge 2 - \left(\frac{a_1^2}{a_1^2 + a_2^2} + \frac{a_3^2}{a_2^2 + a_3^2}\right); \quad \dots; \quad \frac{4a_n^2 + (a_{n-1} - a_1)^2}{2a_n^2 + a_{n-1}^2 + a_1^2} \ge 2 - \left(\frac{a_{n-1}^2}{a_{n-1}^2 + a_n^2} + \frac{a_1^2}{a_n^2 + a_1^2}\right).$$

Cộng từng vế $n$ bất đẳng thức trên, ta thu được:
$$\text{VT}(1) \ge 2n - \left(\frac{a_1^2 + a_2^2}{a_1^2 + a_2^2} + \frac{a_2^2 + a_3^2}{a_2^2 + a_3^2} + \dots + \frac{a_n^2 + a_1^2}{a_n^2 + a_1^2}\right) = 2n - n = n = \text{VP}(1).$$
Vậy bất đẳng thức $(1)$ đã được chứng minh. Dấu bằng xảy ra khi và chỉ khi $a_1 = a_2 = \dots = a_n$.

*Nhận xét.* Tuyên dương các bạn có lời giải lập luận chặt chẽ và ngắn gọn ở Thái Bình, Hải Phòng, TP. Hồ Chí Minh và Hưng Yên.

*PHẠM THỊ BẠCH NGỌC*

---

## CÁC LỚP THPT

### Bài T6/563
*Cho $n$ là số nguyên dương nhỏ hơn $11$. Các số $p_1, p_2, p_3, p$ là các số nguyên tố với $p_2 > 9$ và thỏa mãn các điều kiện sau:*
*i) $p_1 + p_3^n$ là một số nguyên tố.*
*ii) $p_1 + p_2 = 3p$.*
*iii) $p_2 + p_3 = p_1^n(p_1 + p_3)$.*
*Hãy tính các giá trị của $L = p_1 p_2 p_3^n + p - n$.*

**Lời giải.** Giả sử $p_1 > 3$, khi đó $3p = p_1 + p_2 > 3 + 9 = 12 \Leftrightarrow p > 4$. Mặt khác $3p = p_1 + p_2$ nên $3p$ là số chẵn, điều này không xảy ra (do $p$ là số nguyên tố lớn hơn $4$ không thể là số chẵn).
Vậy $p_1 = 2$ và do đó $p_2 + 2 = 3p$. Ta có $3p \equiv 0 \pmod{3} \Leftrightarrow p_2 + 2 \equiv 0 \pmod{3}$, kết hợp với iii) ta được:
$$2^n(2 + p_3) - p_3 + 2 \equiv 0 \pmod{3} \Leftrightarrow 2^{n+1} + p_3(2^n - 1) + 2 \equiv 0 \pmod{3} \Leftrightarrow (-1)^{n+1} + \bigl[(-1)^n - 1\bigr]p_3 + 2 \equiv 0 \pmod{3} \quad (*).$$
Nếu $n$ là số chẵn thì $(*) \Leftrightarrow 1 \equiv 0 \pmod{3}$, vô lý. Vậy $n$ phải là số lẻ, lúc đó ta được $(*) \Leftrightarrow p_3 \equiv 0 \pmod{3} \Rightarrow p_3 = 3$.
Với $n = 1, 3, 5, 7, 9$ thì $p_1 + p_3^n = 2 + 3^n$ bằng $5, 29, 245, 2189, 19685$. Chỉ có số $5$ và $29$ là các số nguyên tố nên $n$ chỉ có thể là $1$ hoặc $3$.
Mặt khác $p_2 = p_1^n(p_1 + p_3) - p_3 = 5\cdot 2^n - 3 > 9$, nên ta chọn $n = 3$.
Vậy $n = 3$, $p_1 = 2$, $p_2 = 37$, $p_3 = 3$, $p = 13$. Do đó:
$$L = p_1 p_2 p_3^n + p - n = 2\cdot 37\cdot 3^3 + 13 - 3 = 2008.$$

*Nhận xét.* Nhiều bạn ở Thanh Hóa, Hưng Yên, Vĩnh Phúc, Đồng Tháp, Nghệ An có lời giải đúng tương tự.

*NHƯ HOÀNG*

---

### Bài T7/563
*Cho các số thực $x, y, z$ thỏa mãn $(x-5)^2 + (y-3)^2 = 1$ và $-2 \le z \le 2$. Tìm giá trị lớn nhất và giá trị nhỏ nhất của biểu thức $P = x^2 + y^2 + z^2 - 2yz$.*

**Lời giải.**

**Cách 1.** Ta có $P = x^2 + (y-z)^2$. Do $(x-5)^2 + (y-3)^2 = 1$, suy ra $(y-3)^2 \le 1 \Leftrightarrow -1 \le y - 3 \le 1 \Leftrightarrow 2 \le y \le 4 \Rightarrow 0 \le y - 2 \le y - z \le y + 2$.
Do đó $(y-2)^2 \le (y-z)^2 \le (y+2)^2$, vậy $x^2 + (y-2)^2 \le P \le x^2 + (y+2)^2$.
Đặt $a = x - 5, b = y - 3 \Rightarrow x = a + 5, y = b + 3$. Ta có $a^2 + b^2 = 1$ và $(a+5)^2 + (b+1)^2 \le P \le (a+5)^2 + (b+5)^2$.
- *Tìm giá trị lớn nhất:*
  $$P \le (a+5)^2 + (b+5)^2 = a^2 + b^2 + 10(a+b) + 50 \le 10\sqrt{2(a^2+b^2)} + 51 = 51 + 10\sqrt{2}.$$
  $P = 51 + 10\sqrt{2}$ khi $a = b = \dfrac{1}{\sqrt{2}}$, hay $x = 5 + \dfrac{1}{\sqrt{2}}, y = 3 + \dfrac{1}{\sqrt{2}}, z = -2$. Vậy $\max P = 51 + 10\sqrt{2}$.
- *Tìm giá trị nhỏ nhất:*
  $$P \ge (a+5)^2 + (b+1)^2 = a^2 + b^2 + 2(5a+b) + 26 \ge 27 - 2\sqrt{(25+1)(a^2+b^2)} = 27 - 2\sqrt{26}.$$
  $P = 27 - 2\sqrt{26}$ khi $a = -\dfrac{5}{\sqrt{26}}, b = -\dfrac{1}{\sqrt{26}}$, hay $x = 5 - \dfrac{5}{\sqrt{26}}, y = 3 - \dfrac{1}{\sqrt{26}}, z = 2$. Vậy $\min P = 27 - 2\sqrt{26}$.

**Cách 2.** Trong mặt phẳng tọa độ $Oxy$, gọi $M(x; y)$ thỏa mãn $(x-5)^2 + (y-3)^2 = 1$, suy ra $M$ thuộc đường tròn $(C)$ tâm $I(5; 3)$ bán kính $R = 1$. Gọi $N(0; z)$ thỏa mãn $-2 \le z \le 2$ thì $N$ di động trên $Oy$ với tung độ $z \in [-2; 2]$. Khi đó $P = x^2 + (y-z)^2 = MN^2$. Gọi $N_1(0; 2)$, $N_2(0; -2)$, $M_1 = (C)\cap IN_1$, $M_2 = (C)\cap IN_2$ như hình vẽ.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/567/figures/fig-06-3.svg' | relative_url }}" alt="Hình vẽ Bài T7/563 — Đường tròn (C) tâm I(5;3) bán kính 1 và đoạn N1N2 trên trục Oy">
  <figcaption>Hình minh họa Bài T7/563 (Cách 2)</figcaption>
</figure>

Suy ra:
- $P$ nhỏ nhất $\Leftrightarrow MN$ nhỏ nhất $\Leftrightarrow N \equiv N_1, M \equiv M_1$. Ta có $M_1N_1 = IN_1 - R = \sqrt{(0-5)^2 + (2-3)^2} - 1 = \sqrt{26} - 1 \Rightarrow \min P = M_1N_1^2 = (\sqrt{26}-1)^2 = 27 - 2\sqrt{26}$.
- $P$ lớn nhất $\Leftrightarrow MN$ lớn nhất $\Leftrightarrow N \equiv N_2, M \equiv M_2$. Ta có $M_2N_2 = IN_2 + R = \sqrt{(0-5)^2 + (-2-3)^2} + 1 = 5\sqrt{2} + 1 \Rightarrow \max P = M_2N_2^2 = (5\sqrt{2}+1)^2 = 51 + 10\sqrt{2}$.

*Nhận xét.* Ngoài hai cách trên, có thể đặt $x = 5 + \sin t, y = 3 + \cos t$ để đánh giá bằng lượng giác. Tuyên dương các bạn có lời giải đúng ở Điện Biên, Đồng Tháp, Vĩnh Phúc, Bình Định, Hà Nam, Hưng Yên.

*TRẦN HỮU NAM*

---

### Bài T8/563
*Cho tam giác $ABC$ có $AB = c, BC = a, CA = b$. Gọi $m_a, m_b, m_c$ lần lượt là độ dài các đường trung tuyến xuất phát từ các đỉnh $A, B, C$ của tam giác đó. Chứng minh rằng:*
*a) $\dfrac{a}{m_a} + \dfrac{b}{m_b} + \dfrac{c}{m_c} \ge 2\sqrt{3}$;*
*b) $\dfrac{m_a}{a} + \dfrac{m_b}{b} + \dfrac{m_c}{c} \ge \dfrac{3\sqrt{3}}{2}$.*

**Lời giải.**
a) Với $a, b, c$ là độ dài ba cạnh của một tam giác thì $2b^2 + 2c^2 - a^2 \ge (b+c)^2 - a^2 = (b+c-a)(a+b+c) > 0$.
Sử dụng công thức đường trung tuyến và bất đẳng thức Cauchy cho hai số dương $2b^2 + 2c^2 - a^2$ và $3a^2$ ta có:
$$\frac{a}{m_a} = \frac{a}{\dfrac{\sqrt{2b^2 + 2c^2 - a^2}}{2}} = \frac{2a^2\sqrt{3}}{\sqrt{3a^2(2b^2 + 2c^2 - a^2)}} \ge \frac{2a^2\sqrt{3}}{a^2 + b^2 + c^2}.$$
Tương tự: $\dfrac{b}{m_b} \ge \dfrac{2b^2\sqrt{3}}{a^2 + b^2 + c^2}$; $\dfrac{c}{m_c} \ge \dfrac{2c^2\sqrt{3}}{a^2 + b^2 + c^2}$.
Cộng theo vế các bất đẳng thức trên ta được $\dfrac{a}{m_a} + \dfrac{b}{m_b} + \dfrac{c}{m_c} \ge 2\sqrt{3}$. Đẳng thức xảy ra khi $a = b = c$, hay tam giác $ABC$ đều.

b) Ta có:
$$\frac{m_a}{a} = \frac{\sqrt{2b^2 + 2c^2 - a^2}}{2a} = \frac{2b^2 + 2c^2 - a^2}{2a\sqrt{2b^2 + 2c^2 - a^2}} = \frac{2b^2 + 2c^2 - a^2}{\dfrac{2}{\sqrt{3}}\sqrt{3a^2(2b^2 + 2c^2 - a^2)}} \ge \frac{2b^2 + 2c^2 - a^2}{\dfrac{1}{\sqrt{3}}(2b^2 + 2c^2 + 2a^2)} = \frac{\sqrt{3}(2b^2 + 2c^2 - a^2)}{2(a^2 + b^2 + c^2)}.$$
Tương tự: $\dfrac{m_b}{b} \ge \dfrac{\sqrt{3}(2c^2 + 2a^2 - b^2)}{2(a^2 + b^2 + c^2)}$; $\dfrac{m_c}{c} \ge \dfrac{\sqrt{3}(2a^2 + 2b^2 - c^2)}{2(a^2 + b^2 + c^2)}$.
Cộng theo vế các bất đẳng thức trên ta thu được $\dfrac{m_a}{a} + \dfrac{m_b}{b} + \dfrac{m_c}{c} \ge \dfrac{3\sqrt{3}}{2}$. Đẳng thức xảy ra khi $a = b = c$, hay tam giác $ABC$ đều.

*Nhận xét.* Riêng câu a, bạn Nguyễn Trọng Nhân (11T1, THPT chuyên Long An) dùng bất đẳng thức Ptolemy cho lời giải ngắn gọn. Tuyên dương các bạn có lời giải tốt trên cả nước.

*HỒ QUANG VINH*

---

### Bài T9/563
*Tìm $m$ để hệ sau có nghiệm*
$$\begin{cases} m(x^2 + \sqrt[3]{x^4} + \sqrt[3]{x^2} + 1) = xy \\ m(\sqrt[3]{x^8} + x^2 + \sqrt[3]{x^2} + 1) = (2y + 1 - m)\sqrt[3]{x^4}. \end{cases}$$

**Lời giải.** Xét các khả năng:
- Nếu $m = 0$ thì hệ trở thành $\begin{cases} xy = 0 \\ (2y+1)\sqrt[3]{x^4} = 0. \end{cases}$ Dễ thấy $(0, y)$ với $y \in \mathbb{R}$ tùy ý là nghiệm của hệ. Như vậy $m = 0$ thỏa mãn yêu cầu bài toán.
- Xét $m \ne 0$, đặt $t = \sqrt[3]{x}$ thì hệ đã cho trở thành:
  $$\begin{cases} m(t^6 + t^4 + t^2 + 1) = yt^3 \\ m(t^8 + t^6 + t^4 + t^2 + 1) = (2y + 1)t^4. \end{cases}$$
  Dễ thấy $t = 0$ không thỏa mãn hệ nên hệ tương đương với:
  $$\begin{cases} m\left(t^3 + \dfrac{1}{t^3} + t + \dfrac{1}{t}\right) = y \\ m\left(t^4 + \dfrac{1}{t^4} + t^2 + \dfrac{1}{t^2} + 1\right) = 2y + 1. \end{cases}$$
  Đặt $u = t + \dfrac{1}{t}$ thì $|u| \ge 2$ và hệ viết lại thành:
  $$\begin{cases} m(u^3 - 2u) = y \\ m(u^4 - 3u^2 + 1) = 2y + 1. \end{cases}$$
  Thay $y = m(u^3 - 2u)$ vào phương trình thứ hai ta được:
  $$m(u^4 - 3u^2 + 1) = 2m(u^3 - 2u) + 1 \Leftrightarrow u^4 - 2u^3 - 3u^2 + 4u + 1 = \frac{1}{m} \quad (*).$$
  Hệ đã cho có nghiệm khi và chỉ khi phương trình $(*)$ có nghiệm $u$ thỏa mãn $|u| \ge 2$.
  Xét hàm số $f(u) = u^4 - 2u^3 - 3u^2 + 4u + 1$ với $|u| \ge 2$. Ta có $f'(u) = 4u^3 - 6u^2 - 6u + 4 = 2(u+1)(2u^2 - 5u + 2)$, có ba nghiệm phân biệt $-1; \dfrac{1}{2}; 2$.
  Khảo sát $f(u)$ trên miền $D = (-\infty; -2] \cup [2; +\infty)$ ta suy ra tập giá trị của $f(u)$ trên $D$ là $[-3; +\infty)$. Từ đó $(*)$ có nghiệm thỏa mãn $|u| \ge 2$ khi và chỉ khi $\dfrac{1}{m} \ge -3$, tức là $m > 0$ hoặc $m \le -\dfrac{1}{3}$.

Kết hợp cả hai khả năng, các giá trị cần tìm của $m$ là $m \ge 0$ và $m \le -\dfrac{1}{3}$.

*NGUYỄN TIẾN LÂM*

---

## TIẾN TỚI OLYMPIC TOÁN

### Bài T10/563
*Cho dãy số $(u_n)$ được xác định bởi $u_0 = 1$, $u_{n+1} = \dfrac{u_n}{n^2 u_n + u_n^2 + 1}, \; \forall n \in \mathbb{N}$. Tìm $\lim\limits_{n\to\infty} n^3 u_n$.*

**Lời giải.** *(Dựa trên lời giải của bạn Nguyễn Trọng Nhân, 11T1, THPT chuyên Long An, Long An)*

Ta cần đến **Định lý Stolz**: Cho $(x_n)$ và $(y_n)$ là hai dãy số thực sao cho (i) $(y_n)$ là dãy tăng và $\lim y_n = +\infty$; (ii) $\lim \dfrac{x_{n+1} - x_n}{y_{n+1} - y_n} = L$. Khi đó $\lim \dfrac{x_n}{y_n} = L$.

Trở lại bài toán. Dễ thấy $u_n > 0, \; \forall n \in \mathbb{N}$. Đặt $x_n = n^3$, $y_n = \dfrac{1}{u_n}$. Ta có:
$$y_{n+1} = \frac{1}{u_{n+1}} = n^2 + u_n + \frac{1}{u_n} = n^2 + u_n + y_n \Rightarrow y_{n+1} - y_n = n^2 + u_n > 0 \Rightarrow y_{n+1} > y_n.$$
Mặt khác $y_{n+1} = n^2 + u_n + \dfrac{1}{u_n} > n^2 + 2 \Rightarrow \lim y_n = +\infty$.
Vậy $(y_n)$ là dãy tăng và $\lim y_n = +\infty$, suy ra $\lim u_n = \lim \dfrac{1}{y_n} = 0$.
Ta có:
$$\frac{x_{n+1} - x_n}{y_{n+1} - y_n} = \frac{(n+1)^3 - n^3}{n^2 + u_n} = \frac{3n^2 + 3n + 1}{n^2 + u_n} = \frac{3 + \dfrac{3}{n} + \dfrac{1}{n^2}}{1 + \dfrac{1}{n^2}u_n} \to 3.$$
Theo định lý Stolz ta có $\lim \dfrac{x_n}{y_n} = 3 \Leftrightarrow \lim n^3 u_n = 3$.

*Nhận xét.* Ngoài bạn Nhân, các bạn ở Quảng Nam, Vĩnh Phúc, Hưng Yên, Thanh Hóa, Đồng Tháp cũng có lời giải tốt.

*ĐẶNG HÙNG THẮNG*

---

### Bài T11/563
*Tìm tất cả các hàm số $f: \mathbb{R} \to \mathbb{R}$ thỏa mãn*
$$f(x)f(y) - xy = \frac{2}{3}f(x+y) + \frac{4}{3}(x + y + 2), \quad \forall x, y \in \mathbb{R} \quad (1).$$

**Lời giải.** *(Theo đa số các bạn)*

Giả sử hàm $f(t)$ thỏa mãn $(1)$. Thay $x = 0, y = 0$ vào $(1)$ ta thu được:
$$f^2(0) - \frac{2}{3}f(0) - \frac{8}{3} = 0 \Leftrightarrow \left[\begin{aligned} f(0) &= 2 \\ f(0) &= -\frac{4}{3}. \end{aligned}\right.$$
- *Xét trường hợp $f(0) = -\dfrac{4}{3}$:* Thay $y = 0$ vào $(1)$ ta thu được $f(x) = -\dfrac{2}{3}x - \dfrac{4}{3}$. Thử lại ta thấy hàm số này không thỏa mãn $(1)$.
- *Xét trường hợp $f(0) = 2$:* Trong $(1)$ thay $y = -x$ ta thu được $f(x)f(-x) = -x^2 + 4, \; \forall x \in \mathbb{R}$ $(2)$.
  Trong $(2)$ cho $x = 2$ ta thu được $f(2) = 0$ hoặc $f(-2) = 0$.
  - Xét $f(2) = 0$: trong $(1)$ thay $y = 2$ ta thu được $-2x = \dfrac{2}{3}f(x+2) + \dfrac{4}{3}(x+4) \Leftrightarrow f(x+2) = -5x - 8 \Leftrightarrow f(t) = -5t + 2, \; \forall t \in \mathbb{R}$. Thử lại thấy không thỏa mãn $(1)$.
  - Vậy nên $f(-2) = 0$. Khi đó trong $(1)$ cho $y = -2$ ta thu được $2x = \dfrac{2}{3}f(x-2) + \dfrac{4}{3}x \Leftrightarrow f(x-2) = x \Leftrightarrow f(t) = t + 2, \; \forall t \in \mathbb{R}$. Thử lại thấy hàm số này thỏa mãn điều kiện đầu bài.

*Kết luận:* Tất cả các hàm $f: \mathbb{R} \to \mathbb{R}$ thỏa mãn $(1)$ là $f(x) = x + 2, \; \forall x \in \mathbb{R}$.

*Nhận xét.* Nhiều bạn ở Bình Định, Bình Phước, Hà Nội, Hưng Yên, Long An, Phú Yên, Quảng Nam, Thanh Hóa, Vĩnh Phúc có lời giải đúng.

*NGUYỄN VĂN MẬU*

---

### Bài T12/563
*Cho tam giác $ABC$ nội tiếp đường tròn $(O)$, ngoại tiếp đường tròn $(I)$. $(I)$ tiếp xúc với $BC$ tại $D$. Đường trung trực của đoạn $ID$ cắt $(O)$ tại $U, V$. Gọi $K, L$ lần lượt là các điểm đối xứng với $D$ qua $IU, IV$. Chứng minh rằng đường tròn ngoại tiếp tam giác $AKL$ tiếp xúc với $(O)$.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/567/figures/fig-06-4.svg' | relative_url }}" alt="Hình vẽ Bài T12/563 — Tam giác ABC nội tiếp (O), đường tròn nội tiếp (I), bàng tiếp (J) và các điểm U, V, K, L, X, Y, M, T, Z">
  <figcaption>Hình minh họa Bài T12/563</figcaption>
</figure>

Đặt $BC = a, CA = b, AB = c$ và $p$ là nửa chu vi $\triangle ABC$. Gọi $r$ là bán kính của $(I)$, $E$ là tiếp điểm của $(I)$ và $AB$, $(J)$ là đường tròn bàng tiếp góc $A$ của tam giác $ABC$ có bán kính $r_a$. Gọi $F, M$ theo thứ tự là tiếp điểm của $(J)$ và $AB, BC$. Gọi $X, Y$ là giao điểm của $(J)$ và $(O)$. $MT$ là đường kính của $(J)$, $MT$ cắt $UV$ tại $Z$ (hình vẽ).

Vì $MT \perp BC$ và $UV \parallel BC$ nên $MT \perp UV$. Ta có:
$$MZ \cdot MT = \frac{1}{2}DI \cdot 2MJ = r \cdot r_a = \frac{S_{ABC}^2}{p(p-a)} = (p-b)(p-c) = MB \cdot MC.$$
Đặt $\overline{MZ}\cdot\overline{MT} = \overline{MB}\cdot\overline{MC} := k$. Suy ra phép nghịch đảo $I_M^k$ biến $Z$ thành $T$, biến $UV$ thành đường tròn $(J)$, biến đường tròn $(O)$ thành đường tròn $(O)$. Do đó:
$$I_M^k: UV \cap (O) \mapsto (J) \cap (O).$$
Điều đó có nghĩa $I_M^k: V \mapsto X, \; U \mapsto Y$. Vậy $M, X, V$ thẳng hàng và $M, U, Y$ thẳng hàng.
Dễ thấy $DMVU$ là hình thang cân. Ta có $(IU, UV) \equiv (UV, UD) \equiv (MV, UV) \pmod{\pi}$. Do đó $IU \parallel MV \equiv MX$.
Chú ý rằng $DE \perp IB, \; DK \perp IU, \; IB \parallel MF, \; IU \parallel MX$, ta có:
$$(EA, EK) \equiv (DE, DK) \equiv (IB, IU) \equiv (MF, MX) \equiv (FA, FX) \pmod{\pi}.$$
Điều đó có nghĩa $EK \parallel FX$. Ta có phép vị tự $V_A^{r_a/r}: (I) \mapsto (J), \; E \mapsto F, \; EK \mapsto FX$.
Do đó $V_A^{r_a/r}: K \mapsto X$. Tương tự: $V_A^{r_a/r}: L \mapsto Y$.
Suy ra $V_A^{r_a/r}: (AKL) \mapsto (AXY)$. Từ đó đường tròn $(AKL)$ tiếp xúc với đường tròn $(O)$ tại $A$.

*Nhận xét.* Tuyên dương các bạn có lời giải đúng ở Quảng Nam, Hưng Yên, Thừa Thiên Huế, Phú Yên.

*LƯU CÔNG ĐÔNG*

---

## VẬT LÍ

### Bài L1/563
*Trong thí nghiệm Y-âng về giao thoa ánh sáng, chiếu đồng thời vào hai khe hai bức xạ có bước sóng $\lambda_1 = 0{,}420\ \mu\text{m}$ và $\lambda_2 = 0{,}525\ \mu\text{m}$. Trên màn quan sát, tại điểm $M$ là vân sáng bậc $4$ của bức xạ $\lambda_1$, tại điểm $N$ là vân sáng bậc $11$ của bức xạ $\lambda_2$. Biết $M$ và $N$ nằm cùng về một phía so với vân sáng trung tâm. Số vân sáng trên đoạn $MN$ (kể cả ở $M, N$) là bao nhiêu?*

**Lời giải.** Ta có $\dfrac{i_1}{i_2} = \dfrac{\lambda_1}{\lambda_2} = \dfrac{4}{5} \Rightarrow 5i_1 = 4i_2$;
$$x_M = 4i_1 = 4\cdot\frac{4}{5}i_2 = 3{,}2\,i_2; \qquad x_N = 11i_2 = 11\cdot\frac{5}{4}i_1 = 13{,}75\,i_1.$$
Vị trí hai vân sáng trùng nhau: $\dfrac{k_2}{k_1} = \dfrac{i_1}{i_2} = \dfrac{\lambda_1}{\lambda_2} = \dfrac{4}{5} \Rightarrow i_{\text{trùng}} = 5i_1 = 4i_2$.
- Số vân sáng bức xạ $1$ trong $MN$: $N_1 = 13 - 3 = 10$ (kể cả vân tại $M$).
- Số vân sáng bức xạ $2$ trong $MN$: $N_2 = 11 - 3 = 8$ (kể cả vân tại $N$).
- Số vân trùng trong $MN$: $OM \le k_{\text{trùng}} i_{\text{trùng}} \le ON \Rightarrow 4i_1 \le k_{\text{trùng}} \cdot 5i_1 \le 13{,}75\,i_1 \Rightarrow 0{,}8 \le k_{\text{trùng}} \le 2{,}75 \Rightarrow k_{\text{trùng}} = 1, 2 \Rightarrow$ có $2$ vị trí vân trùng.

Tổng số vân sáng trong $MN$ là: $10 + 8 - 2 = 16$.

*ĐINH THỊ THÁI QUỲNH*

---

### Bài L2/563
*Điện năng được truyền từ một máy tăng áp đặt tại $A$ tới máy hạ áp đặt tại $B$ bằng dây đồng có tiết diện tròn, đường kính $1\text{ cm}$ với tổng chiều dài $200\text{ km}$. Cường độ dòng điện trên dây tải điện là $100\text{ A}$. Biết các công suất hao phí trên đường dây tải điện bằng $5\%$ công suất tiêu thụ ở $B$. Nếu bỏ qua mọi công suất hao phí trong các máy biến áp, coi hệ số công suất của các mạch sơ cấp và thứ cấp đều bằng $1$, điện trở suất của đồng là $1{,}6\cdot 10^{-8}\ \Omega\text{m}$ thì điện áp hiệu dụng ở cuộn thứ cấp của máy tăng áp ở $A$ là bao nhiêu?*

**Lời giải.** Điện trở của đường dây là:
$$R = \rho\frac{l}{S} \approx 41\ \Omega.$$
Công suất hao phí:
$$\Delta P = I^2 R = \frac{5}{100} P_B = \frac{5}{100} U_B I.$$
Mà $U_A = IR + U_B$, suy ra $I^2 R = \dfrac{5}{100} I(U_A - IR)$. Thay số ta tìm được $U_A = 86100\text{ V}$.

*NGUYỄN XUÂN QUANG*
