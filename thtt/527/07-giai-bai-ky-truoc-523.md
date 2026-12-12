---
layout: thtt_article
title: "Giải bài kỳ trước (Bài T1/523 – T12/523, L1/523 – L2/523)"
slug: "07-giai-bai-ky-truoc-523"
section: "Giải bài kỳ trước"
author: "Nhiều tác giả"
issue: 527
month: 5
year: 2021
magazine_pages: "23–31"
pages: "23–31"
lang: vi
permalink: /thtt/527/07-giai-bai-ky-truoc-523/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/527/photos/sec-giai-bai-ky-truoc.webp' | relative_url }}" alt="Chuyên mục Giải bài kỳ trước">
</figure>

## Bài T1/523

**Đề bài.** *Tìm các số nguyên tố $p, q$ và số nguyên dương $n$ sao cho $p(p + 1) + q(q + 1) = n(n + 1)$.*

**Lời giải.** Do $p, q$ là các số nguyên tố nên đều lớn hơn $1$. Do đó từ đẳng thức ở đề bài suy ra $n > p$ và $n > q$, vì $n, p, q$ đều là các số nguyên nên $n \ge p + 1$ và $n \ge q + 1$ (1).

*Cách giải 1.* Khi đổi chỗ $p$ và $q$ cho nhau thì đẳng thức trên vẫn giữ nguyên nên ta có thể giả sử rằng $p \ge q$, lúc đó $n > p \ge q$. Biến đổi như sau:
$$p(p + 1) = n(n + 1) - q(q + 1) = n^2 + n - q^2 - q = (n - q)(n + q) + n - q = (n - q)(n + q + 1),$$
tức là có $p(p + 1) = (n - q)(n + q + 1)$ (2).

Vì $p$ là số nguyên tố nên từ (2) suy ra rằng: hoặc $p$ là ước số của $n - q$, hoặc $p$ là ước số của $n + q + 1$.

Nếu $n - q = pt$ với số nguyên $t \ge 1$, thay hệ thức này vào (2) được: $p(p + 1) = pt(n + q + 1)$, giản ước cho $p$ được $p + 1 = t(n + q + 1) \ge n + q + 1$, nhưng điều này không xảy ra vì $n > p$ theo (1).

Vậy $p$ là ước của $n + q + 1$ hay $n + q + 1 = pk$ (3) với $k$ là số nguyên dương và $k \ge 2$ do (1). Thay hệ thức (3) vào (2) được $p(p + 1) = pk(n - q)$, giản ước cho $p$ được $p + 1 = k(n - q)$ (4).

Từ (3) và (4) có $n + q + 1 + p + 1 = pk + k(n - q)$, hay là $n + q + p + 2 = k(n - q + p)$ (5). Mặt khác:
$$3(n - q + p) = n + q + p + 2 + 2(n - q - 1) + 2(p - q) \ge n + q + p + 2 \quad \text{do (1)}.$$
Từ đó và (5) suy ra $k \le 3$.
- Với $k = 2$ từ (3) có $n + q + 1 = 2p$, thay vào (2) và (4) được $p + 1 = 2n - 2q = 4p - 4q - 2$, hay là $4q = 3(p - 1)$, từ đó $3$ là ước số của số nguyên tố $q$ nên $q = 3$ và $p = 5,\ n = 6$.
- Với $k = 3$ từ (3) có $n + q + 1 = 3p$, thay vào (2) và (4) được $p + 1 = 3n - 3q = 9p - 6q - 3$, hay là $3q = 2(2p - 1)$, từ đó $2$ là ước số của số nguyên tố $q$ nên $q = 2$ và $p = 2,\ n = 3$.

Thử lại, kể cả $q \ge p$, ta thấy bài toán có $3$ nghiệm $(p, q, n)$ là $(3, 5, 6);\ (5, 3, 6);\ (2, 2, 3)$.

*Cách giải 2.* Biến đổi như sau:
$$n(n + 1) = p(p + 1) + q(q + 1) = p^2 + p + q^2 + q + 2pq - 2pq = (p + q)^2 + p + q - 2pq,$$
hay là $2pq = (p + q)^2 - n^2 + p + q - n = (p + q - n)(p + q + n + 1)$ (6).

Do (1) có $p + q - n < p$ nên số nguyên tố $p$ không là ước số của $p + q - n$, tương tự số nguyên tố $q$ không là ước số của $p + q - n$, do đó từ (6) suy ra $p + q + n + 1$ là bội số của $p$ và $q$, mà $(p, q) = 1$ nên $p + q + n + 1 = pqt$ (7) với số nguyên dương $t$. Thay (7) vào (6) được $2pq = (p + q - n)pqt$, hay là $2 = (p + q - n)t$, suy ra $p + q - n = 1$ hoặc $p + q - n = 2$.
- Với $p + q - n = 1$, thay vào (6) được $2pq = p + q + n + 1 = 2(p + q) \Rightarrow (p - 1)(q - 1) = 1 \Rightarrow p = q = 2,\ n = 3$.
- Với $p + q - n = 2$, thay vào (6) được $pq = 2(p + q) - 1 \Rightarrow (p - 2)(q - 2) = 3 \Rightarrow (p, q, n) = (3, 5, 6)$ hoặc $(5, 3, 6)$.

*Nhận xét.* Nhiều bạn ở Hà Nội, Nghệ An, Sóc Trăng có lời giải đúng. — *NGUYỄN VIỆT HẢI*

## Bài T2/523 (Lớp 7)

**Đề bài.** *Tìm các số nguyên tố $a, b, c, d$ thỏa mãn: $\begin{cases} a + b^2 = cd \\ c + d^2 = 17b. \end{cases}$*

**Lời giải.** Từ hệ đã cho ta có $c = 17b - d^2$ (1). Thay (1) vào vế đầu của hệ đã cho, ta có:
$$a = -b^2 + d(17b - d^2) \quad (2).$$

Đẳng thức (1) cho thấy một trong $3$ số $c, d, b$ là chẵn, và do nó là số nguyên tố, nên phải bằng $2$.
- *Trường hợp $c = 2$:* hệ đã cho trở thành $\begin{cases} a + b^2 = 2d \\ 2 + d^2 = 17b. \end{cases}$
  - Nếu $d \ne 3$ thì $d^2 \equiv 1 \pmod 3$, suy ra $2 + d^2 = 17b$ chia hết cho $3$, và ta có $b = 3$. Thay $b = 3$ vào (1) ta có $d = 7$. Từ (2) ta có $a = 5$. Bộ $(a, b, c, d)$ nguyên tố thỏa mãn điều kiện đầu bài là $(5, 3, 2, 7)$.
  - Nếu $d = 3$ thì do $c = 2$ nên không thỏa mãn (1).
- *Trường hợp $d = 2$:* Từ (2) ta có $a = -b^2 + 34b - 8 > 0$, suy ra $b \le 17 + \sqrt{17^2 - 8} < 34$. Thử với $b$ là các số nguyên tố từ $2$ đến $31$ ta thấy $a = -b^2 + 34b - 8$ hoặc $c = 17b - 4$ không phải là số nguyên tố.
- *Trường hợp $b = 2$:* Trong trường hợp này (1) trở thành $c = 34 - d^2 \Rightarrow d \le 5$. Thử trực tiếp với các số nguyên tố $d = 2, 3, 5$ ta thấy trường hợp này $c$ không là số nguyên tố.

*Nhận xét.* Nhiều bạn ở Điện Biên, Phú Thọ, Hà Nội, Sóc Trăng, Hưng Yên có đáp số đúng. — *VŨ ĐÌNH HÒA*

## Bài T3/523

**Đề bài.** *Tìm nghiệm nguyên tố của phương trình $x^y + y^x + (x + y + 1)^3 = x^3 + y^3 + z + 1$.*

**Lời giải.** Áp dụng hằng đẳng thức $(a + b + c)^3 = a^3 + b^3 + c^3 + 3(a + b)(b + c)(c + a)$ vào biến đổi phương trình đã cho, ta thu được:
$$x^y + y^x + 3(x + y)(y + 1)(1 + x) = z \quad (1).$$

*Cách 1.* Vai trò của $x, y$ bình đẳng nên giả sử $x \le y$. Do $x, y$ là các số nguyên tố nên có thể xảy ra các khả năng sau:
- Nếu $x = 2,\ y = 2$ thì thay vào PT (1) tìm được $z = 116$ (loại vì không là số nguyên tố).
- Nếu $x = 2,\ y = 3$ thì thay vào PT (1) tìm được $z = 197$ (thỏa mãn là số nguyên tố).
- Nếu $x \ge 3;\ y \ge 3$ thì $x$ và $y$ đều lẻ (do $x, y$ là số nguyên tố). Suy ra vế trái của (1) là số chẵn lớn hơn $3$. Mâu thuẫn với $z$ là số nguyên tố.

Vậy phương trình đã cho có hai nghiệm nguyên tố $(x, y, z)$ là $(2, 3, 197)$ và $(3, 2, 197)$.

*Cách 2.* Do $x, y$ là các số nguyên tố, nên vế trái của (1) lớn hơn $3$. Suy ra $z > 3$, mà $z$ là số nguyên tố nên $z$ phải là số lẻ. Trong ba số $x, y, 1$ luôn có ít nhất hai số hoặc cùng chẵn hoặc cùng lẻ, mà tổng của hai số cùng chẵn hoặc cùng lẻ luôn là số chẵn, suy ra $3(x + y)(y + 1)(1 + x)$ là số chẵn. Kết hợp với $z$ là số nguyên tố lẻ suy ra $x^y + y^x$ là số lẻ, do đó $x$ và $y$ khác tính chẵn lẻ.

Vai trò của $x, y$ bình đẳng nên giả sử $x$ chẵn, $y$ lẻ. Suy ra $x = 2$ và $y$ là số nguyên tố lẻ lớn hơn $2$.
- Với $x = 2,\ y = 3$ thì (1) trở thành $2^3 + 3^2 + 3(2 + 3)(3 + 1)(1 + 2) = z \Leftrightarrow z = 197$ (thỏa mãn là số nguyên tố).
- Với $x = 2,\ y > 3$ thì (1) trở thành $2^y + y^2 + 9(2 + y)(y + 1) = z$ (2). Do $y$ là số nguyên tố lẻ lớn hơn $3$ nên $y$ không chia hết cho $3$, suy ra $y^2$ chia cho $3$ dư $1$; $2^y$ chia cho $3$ dư $2$ nên vế trái của (2) chia hết cho $3$ và lớn hơn $3$, tức là vế trái của (2) là hợp số. Mâu thuẫn với $z$ là số nguyên tố.

Vậy phương trình đã cho có hai nghiệm nguyên tố $(x, y, z)$ là $(2, 3, 197)$ và $(3, 2, 197)$.

*Nhận xét.* Nhiều bạn ở Hưng Yên, Phú Thọ, Hà Nội, Sóc Trăng, Thanh Hóa, Nghệ An, Điện Biên có lời giải tốt. — *PHẠM THỊ BẠCH NGỌC*

## Bài T4/523

**Đề bài.** *Cho $M$ là một điểm nằm trong hình vuông $ABCD$, các tia $AM, BM, CM, DM$ lần lượt cắt đường tròn ngoại tiếp hình vuông tại $E, F, G, H$. Giả sử các tiếp tuyến tại $F$ và $H$ cắt nhau tại $K$. Chứng minh rằng ba điểm $K, G, E$ thẳng hàng.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/527/figures/fig-07-t4.svg' | relative_url }}" alt="Hình vẽ Bài T4/523">
  <figcaption>Hình vẽ Bài T4/523</figcaption>
</figure>

**Lời giải.** Dễ chứng minh các cặp tam giác đồng dạng dưới đây: $\triangle HGM \sim \triangle CDM,\ \triangle EHM \sim \triangle DAM,\ \triangle ABM \sim \triangle FEM,\ \triangle BCM \sim \triangle GFM$.

Từ $\triangle EHM \sim \triangle DAM$, ta có $\dfrac{EH}{AD} = \dfrac{MH}{MA}$. Từ $\triangle HGM \sim \triangle CDM$, ta có $\dfrac{GH}{CD} = \dfrac{MH}{MC}$. Suy ra:
$$\frac{EH}{GH} = \frac{MC}{MA} \quad (\text{vì } AD = CD) \quad (1).$$

Tương tự, từ $\triangle FEM \sim \triangle ABM$, ta có $\dfrac{FE}{AB} = \dfrac{MF}{MA}$. Từ $\triangle GFM \sim \triangle BCM$, ta có $\dfrac{FG}{BC} = \dfrac{MF}{MC}$. Suy ra:
$$\frac{FE}{FG} = \frac{MC}{MA} \quad (\text{vì } AB = BC) \quad (2).$$

Từ (1) và (2) suy ra $\dfrac{EH}{GH} = \dfrac{EF}{GF}$ (3).

Gọi $K_1 = HK \cap GE$. Dễ chứng minh $\triangle K_1 EH \sim \triangle K_1 HG$, suy ra $\dfrac{K_1 E}{K_1 H} = \dfrac{EH}{GH} = \dfrac{K_1 H}{K_1 G}$. Từ đó ta có:
$$\frac{K_1 E}{K_1 G} = \frac{K_1 E}{K_1 H}\cdot\frac{K_1 H}{K_1 G} = \frac{EH^2}{GH^2} \quad (4).$$

Tương tự, gọi $K_2 = KF \cap GE$, ta có:
$$\frac{K_2 E}{K_2 G} = \frac{FE^2}{FG^2} \quad (5).$$

Từ (3), (4), (5) suy ra $\dfrac{K_1 E}{K_1 G} = \dfrac{K_2 E}{K_2 G}$, do đó $K_1 \equiv K_2 \equiv K$. Vậy $K, E, G$ thẳng hàng.

*Nhận xét.* Tuyên dương các bạn ở Nghệ An, Hà Nội, Hà Tĩnh có lời giải tốt. — *NGUYỄN THANH HỒNG*

## Bài T5/523

**Đề bài.** *Cho các số dương $a, b, c$ thỏa mãn $a + b + c = 3$. Chứng minh rằng:*
$$\frac{a^3 + b^2 + c^2}{a^2 + 1} + \frac{b^3 + c^2 + a^2}{b^2 + 1} + \frac{c^3 + a^2 + b^2}{c^2 + 1} \ge \frac{9}{2}.$$

**Lời giải.** Sử dụng các bất đẳng thức quen thuộc $2(b^2 + c^2) \ge (b + c)^2$ và $a^2 + 1 \ge 2a$, ta có:
$$\frac{a^3 + b^2 + c^2}{a^2 + 1} = \frac{2a^3 + 2(b^2 + c^2)}{2(a^2 + 1)} \ge \frac{2a^3 + (b + c)^2}{2(a^2 + 1)} = \frac{2a^3 + (3 - a)^2}{2(a^2 + 1)} = \frac{2a^3 + a^2 - 6a + 9}{2(a^2 + 1)}$$
$$= \frac{2a(a^2 + 1) + 9(a^2 + 1) - 8a^2 - 8a}{2(a^2 + 1)} = a + \frac{9}{2} - \frac{4a(a + 1)}{a^2 + 1} \ge a + \frac{9}{2} - \frac{4a(a + 1)}{2a} = \frac{5}{2} - a,$$
nghĩa là $\dfrac{a^3 + b^2 + c^2}{a^2 + 1} \ge \dfrac{5}{2} - a$. Dấu đẳng thức xảy ra khi và chỉ khi $b = c;\ a = 1$.

Tương tự: $\dfrac{b^3 + c^2 + a^2}{b^2 + 1} \ge \dfrac{5}{2} - b;\ \dfrac{c^3 + a^2 + b^2}{c^2 + 1} \ge \dfrac{5}{2} - c$.

Cộng theo vế ba bất đẳng thức trên, ta được:
$$\frac{a^3 + b^2 + c^2}{a^2 + 1} + \frac{b^3 + c^2 + a^2}{b^2 + 1} + \frac{c^3 + a^2 + b^2}{c^2 + 1} \ge \frac{15}{2} - (a + b + c) = \frac{15}{2} - 3 = \frac{9}{2}.$$
Bất đẳng thức được chứng minh. Dấu đẳng thức xảy ra khi và chỉ khi $a = b = c = 1$.

*Nhận xét.* Ngoài cách giải trên, một số bạn còn tách vế trái thành $\sum \dfrac{a^3 - a^2}{a^2 + 1} + (a^2 + b^2 + c^2)\sum \dfrac{1}{a^2 + 1}$, hoặc đánh giá $\dfrac{a^3}{a^2 + 1} \ge a - \dfrac{1}{2}$ rồi chứng minh $\sum \dfrac{b^2 + c^2}{a^2 + 1} \ge 3$. Nhiều bạn ở Sóc Trăng, Nghệ An, Thanh Hóa, Hà Tĩnh, Hưng Yên, Phú Thọ, Hải Dương, Hà Nội có bài giải tốt. — *NGUYỄN ANH DŨNG*

## Bài T6/523

**Đề bài.** *Giải hệ phương trình:*
$$\begin{cases} x^z + y^z - 2 = z^3 - z & (1) \\ y^x + z^x - 2 = x^3 - x & (2) \\ z^y + x^y - 2 = y^3 - y & (3) \end{cases} \quad (I)$$
*trong đó $x, y, z$ là các số nguyên.*

**Lời giải** *(của bạn Nguyễn Huy Hoàng, 11T, THPT chuyên Lê Quý Đôn, TP. Quy Nhơn, Bình Định).*

Nếu $(x, y, z)$ là một nghiệm nguyên của hệ phương trình (I) thì $x, y, z$ khác $0$. Thật vậy, giả sử trong ba số $x, y, z$ có một số bằng $0$, thí dụ $z = 0$. Vì $0^n$ có nghĩa khi $n > 0$ nên $x, y > 0$. Thay $z = 0$ vào (2) và (3) ta được hệ:
$$\begin{cases} y^x - 2 = x^3 - x & (2') \\ x^y - 2 = y^3 - y & (3') \end{cases} \quad (II).$$
Thử trực tiếp ta thấy $(1, 1), (1, 2), (2, 1), (2, 2)$ không là nghiệm của hệ (II). Xét trường hợp $x, y \ge 3$. Do tính đối xứng, coi $x \ge y \ge 3$. Khi ấy $x^y \ge y^y \ge y^3$ và $y > 2$, nên $x, y \ge 3$ không là nghiệm của $(3')$. Do đó (II) không có nghiệm. Vậy $x, y, z$ khác $0$. Do tính đối xứng nên có thể coi $x \ge y \ge z$.

- **TH1: $z > 0$.** Do $x \ge y \ge z > 0$ nên từ (1) ta có $z^3 - z = x^z + y^z - 2 \ge 2z^z - 2$. Nếu $z \ge 3$ thì $2z^z > z^3$ và $-2 > -z$, mâu thuẫn. Vậy $z = 1$ hoặc $z = 2$.
  - Với $z = 1$: từ (1) có $x + y = 2 \Rightarrow x = y = 1$. Thử lại $(1, 1, 1)$ là nghiệm.
  - Với $z = 2$: từ (1) có $x^2 + y^2 = 8 \Rightarrow x = y = 2$. Thử lại $(2, 2, 2)$ là nghiệm.
- **TH2: $z < 0$.** Khi ấy (1) trở thành $\dfrac{1}{x^{\lvert z \rvert}} + \dfrac{1}{y^{\lvert z \rvert}} - 2 = z^3 - z$ (1a).
  - Khi $z \le -2$ thì $x^z > -1$ và $y^z > -1$, suy ra $x^z + y^z - 2 \ge -4$. Nhưng khi $z \le -2$ thì $z^2 \ge 4$ nên $z^3 - z = z(z^2 - 1) \le -6$, vô nghiệm.
  - Nếu $z = -1$ thì (1a) trở thành $\dfrac{1}{x} + \dfrac{1}{y} - 2 = 0$ (1b). Nếu $0 > x \ge y$ thì (1b) vô nghiệm. Nếu $x > 0 > y$ thì $\dfrac{1}{x} = 2 - \dfrac{1}{y} > 2$, vô lí. Suy ra $x \ge y > 0$. Khi ấy $2 = \dfrac{1}{x} + \dfrac{1}{y} \le \dfrac{2}{y} \Rightarrow x = y = 1$. Thay $(1, 1, -1)$ vào (I) không thỏa mãn.

Vậy hệ (I) có hai bộ nghiệm là $(1, 1, 1)$ và $(2, 2, 2)$.

*Nhận xét.* Tuyên dương các bạn giải đúng từ Bà Rịa–Vũng Tàu, Bình Định, Lâm Đồng, Quảng Nam, Thừa Thiên Huế. — *TẠ DUY PHƯỢNG*

## Bài T7/523

**Đề bài.** *Giải phương trình trên tập hợp các số thực $x \cdot 2^{x^2} = 2^{2x + 1}$.*

**Lời giải.** Nhận xét: Nếu $x$ là nghiệm của phương trình thì $x > 0$. Với $x > 0$, phương trình:
$$x \cdot 2^{x^2} = 2^{2x + 1} \Leftrightarrow x^2 \cdot 2^{x^2} = 2x \cdot 2^{2x}.$$
Chú ý rằng nếu $0 < a < b$ thì $2^a < 2^b$, suy ra $a \cdot 2^a < b \cdot 2^b$. Bởi vậy phương trình tương đương với $x^2 = 2x,\ x > 0 \Leftrightarrow x = 2$. Do đó phương trình có nghiệm duy nhất $x = 2$.

*Nhận xét.* Nhiều bạn ở Nam Định, Hưng Yên, Hà Nội, Hà Tĩnh, Quảng Bình, Quảng Trị, Thừa Thiên Huế, Lâm Đồng, Đồng Tháp, Tiền Giang, Bình Định, Sóc Trăng có lời giải tốt không cần dùng đạo hàm. — *NGUYỄN MINH ĐỨC*

## Bài T8/523

**Đề bài.** *Cho tam giác $ABC$ nội tiếp đường tròn tâm $O$. $M$ là một điểm di chuyển trên cung $BC$ không chứa $A$ ($M$ khác $B, C$). Kẻ $BE$ vuông góc với $AM$ ($E$ nằm trên $AM$). Gọi $N$ là giao điểm của $AM$ và $BC$, $H$ là trực tâm tam giác $CMN$. Chứng minh rằng đường thẳng $HE$ luôn đi qua một điểm cố định khi $M$ thay đổi trên cung $BC$ không chứa $A$.*

**Lời giải** *(theo bạn Trần Văn Quân, 11 Toán 1, THPT chuyên Hưng Yên, Hưng Yên).*

Kẻ $AI$ vuông góc với $BC$ tại $I$, $BE$ cắt $AC$ tại $K$, $CH$ cắt $MN$ tại $G$. Gọi $J$ là trực tâm của tam giác $ABN$. Qua $B$ kẻ đường thẳng vuông góc với $BC$ cắt $AC$ tại $D$ thì $D$ là điểm cố định.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/527/figures/fig-07-t8.svg' | relative_url }}" alt="Hình vẽ Bài T8/523">
  <figcaption>Hình vẽ Bài T8/523</figcaption>
</figure>

Ta có $\triangle ANB \sim \triangle CNM$ (g.g) $\Rightarrow \dfrac{HC}{HG} = \dfrac{AJ}{IJ} = \dfrac{AB \cdot \sin\widehat{ABE}}{BI \cdot \sin\widehat{JBI}}$ (1).

Theo định lý Thales: $\dfrac{EG}{EA} = \dfrac{KC}{KA} = \dfrac{BC \cdot \sin\widehat{JBI}}{BA \cdot \sin\widehat{ABE}}$ (2).

Từ (1) và (2) suy ra $\dfrac{HC}{HG} \cdot \dfrac{EG}{EA} = \dfrac{BC}{BI} = \dfrac{DC}{DA}$. Từ đó $\dfrac{HC}{HG} \cdot \dfrac{EG}{EA} \cdot \dfrac{DA}{DC} = 1$. Theo định lý Menelaus đảo ta thấy ba điểm $D, E, H$ thẳng hàng. Vậy đường thẳng $HE$ luôn đi qua điểm $D$ cố định.

*Nhận xét.* Bài toán vẫn đúng khi $M$ nằm trên đường tròn $(O)$ (nên thêm giả thiết $\triangle ABC$ không có góc vuông và $AM$ không vuông góc $BC$). Tuyên dương các bạn có lời giải tốt từ Hưng Yên, Bình Định, Hà Nội, Quảng Bình, Gia Lai, Đồng Tháp, Bà Rịa–Vũng Tàu, TP. Hồ Chí Minh. — *HỒ QUANG VINH*

## Bài T9/523

**Đề bài.** *Cho $n$ số thực dương $x_1, x_2, \dots, x_n$. Tìm giá trị nhỏ nhất của biểu thức sau:*
$$S = \frac{(x_1 + x_2 + \dots + x_n)^{1 + 2 + \dots + n}}{x_1 x_2^2 \cdots x_n^n}.$$

**Lời giải.** Áp dụng BĐT Cauchy cho các số dương, ta có:
$$\frac{x_1 + \left(\dfrac{x_2}{2} + \dfrac{x_2}{2}\right) + \left(\dfrac{x_3}{3} + \dfrac{x_3}{3} + \dfrac{x_3}{3}\right) + \dots + \underbrace{\left(\dfrac{x_n}{n} + \dfrac{x_n}{n} + \dots + \dfrac{x_n}{n}\right)}_{n \text{ số}}}{1 + 2 + 3 + \dots + n} \ge \sqrt[1 + 2 + 3 + \dots + n]{x_1 \cdot \frac{x_2^2}{2^2} \cdot \frac{x_3^3}{3^3} \cdots \frac{x_n^n}{n^n}}$$
$$\Leftrightarrow x_1 + x_2 + \dots + x_n \ge \frac{(1 + n)n}{2}\left(x_1 \cdot \frac{x_2^2}{2^2} \cdot \frac{x_3^3}{3^3} \cdots \frac{x_n^n}{n^n}\right)^{\frac{2}{n(n + 1)}}$$
$$\Leftrightarrow \frac{(x_1 + x_2 + \dots + x_n)^{1 + 2 + \dots + n}}{x_1 x_2^2 \cdots x_n^n} \ge \frac{\left(\dfrac{(1 + n)n}{2}\right)^{\frac{n(n + 1)}{2}}}{1 \cdot 2^2 \cdot 3^3 \cdots n^n}.$$

Dấu "$=$" xảy ra khi $x_1 = \dfrac{x_2}{2} = \dfrac{x_3}{3} = \dots = \dfrac{x_n}{n}$. Vậy $\min S = \dfrac{(1 + 2 + \dots + n)^{1 + 2 + \dots + n}}{1 \cdot 2^2 \cdot 3^3 \cdots n^n}$.

*Nhận xét.* Nhiều bạn ở Phú Thọ, Hà Nội, Nam Định, Hưng Yên, Hà Tĩnh, Bình Định, Sóc Trăng, Thừa Thiên Huế, Đồng Tháp, Bà Rịa–Vũng Tàu, Phú Yên, Quảng Bình, Lâm Đồng có lời giải tốt. — *TRẦN HỮU NAM*

## Bài T10/523

**Đề bài.** *Tìm tất cả các hàm số $f : \mathbb{R}^+ \to \mathbb{R}^+$ thỏa mãn điều kiện sau:*
$$f(xf(y)) + f(y^{2021} f(x)) = xy + xy^{2021},\quad \forall x, y \in \mathbb{R}^+ \quad (1).$$

**Lời giải.** Theo (1) với $x = 1,\ y = 1$, ta được $f(f(1)) = 1$. Với $y = 1$, ta được:
$$f(xf(1)) + f(f(x)) = 2x,\quad \forall x \in \mathbb{R}^+ \quad (2).$$

Tiếp theo, cho $y = f(1)$, ta được:
$$f(xf(f(1))) + f(f^{2021}(1)f(x)) = xf(1) + xf^{2021}(1),\quad \forall x \in \mathbb{R}^+$$
$$\Leftrightarrow f(x) + f(f^{2021}(1)f(x)) = xf(1) + xf^{2021}(1),\quad \forall x \in \mathbb{R}^+ \quad (3).$$

Do $f(1) > 0$ nên từ đẳng thức $f(x) = f(y)$, từ (3) suy ra $x = y$. Vậy $f$ là đơn ánh.

Trong (2) cho $x = f(1)$, ta được $f(f^2(1)) + f(f(f(1))) = 2f(1) \Leftrightarrow f(f^2(1)) + f(1) = 2f(1) \Leftrightarrow f(f^2(1)) = f(1)$. Sử dụng tính đơn ánh của $f$ và $f(1) > 0$, ta thu được $f^2(1) = 1 \Leftrightarrow f(1) = 1$.

Kết hợp với (2) ta thu được: $f(x) + f(f(x)) = 2x,\ \forall x \in \mathbb{R}^+$ (4).

Với mỗi $x \in \mathbb{R}^+$ cố định, xét dãy $u_0 = x > 0,\ u_1 = f(x) > 0,\ u_{n+1} = f(u_n),\ n \in \mathbb{N}$. Từ (4) ta thu được $u_{n+2} + u_{n+1} - 2u_n = 0,\ n \in \mathbb{N}$. Phương trình đặc trưng $t^2 + t - 2 = 0$ có nghiệm $t = 1$ và $t = -2$. Suy ra $u_n = a + b(-2)^n$, trong đó $a = \dfrac{2x + f(x)}{3},\ b = \dfrac{x - f(x)}{3}$.
- Nếu $b > 0$, chọn $k$ sao cho $a + b(-2)^{2k+1} < 0$ thì $u_{2k+1} < 0$, trái với $f(x) > 0$.
- Nếu $b < 0$, chọn $k$ sao cho $a + b(-2)^{2k} < 0$ thì $u_{2k} < 0$, trái với $f(x) > 0$.

Vậy nên $b = 0$, tức là $f(x) = x$ với mọi $x \in \mathbb{R}^+$. Thử lại, hàm số này thỏa mãn.

*Nhận xét.* Tuyên dương các bạn có lời giải đúng từ Hưng Yên, Thừa Thiên Huế, Lâm Đồng, Phú Thọ, Quảng Nam. — *NGUYỄN VĂN MẬU*

## Bài T11/523

**Đề bài.** *Cho dãy số $\{a_n\}$ với $a_1 = 1,\ a_2 = \dfrac{1}{2}$ và $na_n = (n - 1)a_{n-1} + (n - 2)a_{n-2}$. Tìm $\lim \dfrac{a_n}{a_{n-1}}$ khi $n \to \infty$.*

**Lời giải** *(của bạn Nguyễn Vĩnh Trí, 11 Toán 1, THPT chuyên Quốc học Huế, Thừa Thiên Huế).*

Đặt $v_n = n \cdot a_n$. Ta có $v_1 = v_2 = 1;\ v_n = v_{n-1} + v_{n-2}$. Vậy $(v_n)$ là dãy Fibonacci. Do đó:
$$v_n = \frac{1}{\sqrt{5}}\left(\left(\frac{1 + \sqrt{5}}{2}\right)^n - \left(\frac{1 - \sqrt{5}}{2}\right)^n\right).$$
Do đó $a_n = \dfrac{1}{n\sqrt{5}}(A^n - B^n)$ ở đó $A = \dfrac{1 + \sqrt{5}}{2};\ B = \dfrac{1 - \sqrt{5}}{2}$. Ta có:
$$\frac{a_n}{a_{n-1}} = \frac{n - 1}{n}\cdot\frac{A^n - B^n}{A^{n-1} - B^{n-1}} = \left(\frac{n - 1}{n}\right)\cdot\frac{1 - \left(\dfrac{B}{A}\right)^n}{\dfrac{1}{A} - \dfrac{1}{B}\left(\dfrac{B}{A}\right)^n}.$$
Ta có $\left\lvert \dfrac{B}{A} \right\rvert = \left\lvert \dfrac{1 - \sqrt{5}}{1 + \sqrt{5}} \right\rvert = \dfrac{\sqrt{5} - 1}{\sqrt{5} + 1} < 1 \Rightarrow \lim \left(\dfrac{B}{A}\right)^n = 0$. Lại có $\lim \dfrac{n - 1}{n} = 1$. Thành thử:
$$\lim \frac{a_n}{a_{n-1}} = \frac{1}{\dfrac{1}{A}} = A = \frac{1 + \sqrt{5}}{2}.$$

*Nhận xét.* Nhiều bạn ở Quảng Bình, Thừa Thiên Huế, Hà Tĩnh, Hà Nội, Đồng Tháp, Bình Định có lời giải tốt. — *ĐẶNG HÙNG THẮNG*

## Bài T12/523

**Đề bài.** *$M$ là một điểm trên đường thẳng $BC$ của tam giác $ABC$ ($M$ khác $B, C$). $K, L$ lần lượt là giao điểm thứ hai của đường tròn $(AMB), (AMC)$ và một đường thẳng qua $M$ nhưng khác $MA$ và $BC$. $P, Q$ lần lượt là hình chiếu vuông góc của $A$ trên $BK, CL$. $R$ là giao điểm của $BK$ và $CL$. $N$ là giao điểm của đường thẳng $PQ$ và $MK$. Chứng minh:*

*a) $\dfrac{NP}{NQ} = \dfrac{MB}{MC}$;*

*b) Khi $M$ là trung điểm $BC$ thì $AKRL$ là tứ giác điều hòa (tứ giác điều hòa là tứ giác nội tiếp có tích các cặp cạnh đối bằng nhau).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/527/figures/fig-07-t12.svg' | relative_url }}" alt="Hình vẽ Bài T12/523">
  <figcaption>Hình vẽ Bài T12/523</figcaption>
</figure>

**Lời giải.**

a) Dễ thấy:
$$(BC, BA) \equiv (BM, BA) \equiv (KM, KA) \equiv (KL, KA) \pmod{\pi};$$
$$(CB, CA) \equiv (CM, CA) \equiv (LM, LA) \equiv (LK, LA) \pmod{\pi}.$$
Do đó các tam giác $ABC, AKL$ đồng dạng cùng hướng (1). Điều đó có nghĩa là các tam giác $ABK, ACL$ đồng dạng cùng hướng. Kết hợp với $AP \perp BK;\ AQ \perp CL$, suy ra các tam giác $APK, AQL$ đồng dạng cùng hướng. Do đó các tam giác $APQ, AKL$ đồng dạng cùng hướng (2). Từ (1) và (2) suy ra các tam giác $APQ, ABC$ đồng dạng cùng hướng (3).

Từ (2) suy ra $(PA, PN) \equiv (PA, PQ) \equiv (KA, KL) \equiv (KA, KN) \pmod{\pi}$. Do đó $A, P, K, N$ cùng thuộc một đường tròn. Từ đó, chú ý rằng $A, B, K, M$ cùng thuộc một đường tròn, suy ra:
$$(AP, AN) \equiv (KP, KN) \equiv (KB, KM) \equiv (AB, AM) \pmod{\pi} \quad (4).$$
Từ (3) và (4) suy ra $\dfrac{NP}{NQ} = \dfrac{MB}{MC}$.

b) Theo phần a, các tam giác $ABK, ACL$ đồng dạng cùng hướng. Do đó $\dfrac{AK}{AL} = \dfrac{BK}{CL}$ (1).

Chú ý rằng $M, L, K$ thẳng hàng, áp dụng định lí Menelaus cho tam giác $RBC$, ta có:
$$\frac{MB}{MC}\cdot\frac{LC}{LR}\cdot\frac{KR}{KB} = 1.$$
Kết hợp với $MB = MC$, suy ra $\dfrac{RK}{RL} = \dfrac{BK}{CL}$ (2). Từ (1) và (2) suy ra $\dfrac{AK}{AL} = \dfrac{RK}{RL}$ (3).

Theo phần a, các tam giác $ABK, ACL$ đồng dạng cùng hướng. Do đó $(RK, RL) \equiv (BK, CL) \equiv (AK, AL) \pmod{\pi}$. Điều đó có nghĩa là $A, K, L, R$ cùng thuộc một đường tròn (4). Từ (3) và (4), chú ý rằng $A, R$ thuộc hai nửa mặt phẳng khác nhau bờ $KL$, suy ra tứ giác $AKRL$ điều hòa.

*Nhận xét.* Tuyên dương các bạn có lời giải tương đối tốt từ Hà Nội, Hưng Yên, Sóc Trăng, Đồng Tháp. — *NGUYỄN MINH HÀ*

## Bài L1/523

**Đề bài.** *Trong hiện tượng giao thoa sóng nước, hai nguồn sóng kết hợp $A$ và $B$ cách nhau $20\text{ cm}$ dao động điều hòa theo phương thẳng đứng, cùng pha, cùng tần số $50\text{ Hz}$. Tốc độ truyền sóng trên mặt nước là $1{,}5\text{ m/s}$. Xét các điểm trên mặt nước thuộc đường tròn tâm $A$ bán kính $AB$, điểm dao động với biên độ cực đại cách đường trung trực của $AB$ một khoảng ngắn nhất là bao nhiêu?*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/527/figures/fig-07-l1.svg' | relative_url }}" alt="Hình vẽ Bài L1/523 — Giao thoa sóng nước">
  <figcaption>Hình vẽ Bài L1/523</figcaption>
</figure>

**Lời giải.** Bước sóng $\lambda = \dfrac{v}{f} = \dfrac{1{,}5}{50} = 0{,}03\text{ m}$. Trên hình $C$ là điểm dao động với biên độ cực đại trên đường tròn tâm $A$ bán kính $AB$, gần đường trung trực của $AB$ nhất nên thuộc cực đại $k = 1$.

Suy ra $AC - BC = \lambda \Rightarrow BC = AC - \lambda = 17\text{ cm}$.

Xét $\triangle ACB$ cân ở $A$, ta xác định được góc $\widehat{CAB} = 50{,}3^\circ \Rightarrow AH = AC\cos 50{,}3^\circ = 12{,}775\text{ cm} \Rightarrow CI = AH - AO = 12{,}775 - 10 = 2{,}775\text{ cm}$.

Vậy điểm dao động với biên độ cực đại cách đường trung trực của $AB$ một khoảng ngắn nhất là $2{,}775\text{ cm}$.

*Nhận xét.* Chúc mừng các bạn ở Đồng Tháp và Thừa Thiên Huế có lời giải đúng. — *ĐINH THỊ THÁI QUỲNH*

## Bài L2/523

**Đề bài.** *Một học sinh muốn đo hệ số tự cảm của một cuộn dây thuần cảm. Học sinh đó mắc nối tiếp cuộn dây với một biến trở có giá trị thay đổi được. Mạch điện mắc nối tiếp với một am pe kế và mắc vào nguồn điện xoay chiều có điện áp $u = U_0\cos(100\pi t)$, trong đó $U_0$ có giá trị không đổi. Do đo được cường độ dòng điện trong mạch khi $R$ thay đổi nên học sinh đó đã vẽ được đồ thị sự phụ thuộc công suất tiêu thụ của mạch vào điện trở như hình vẽ. Xác định hệ số tự cảm của cuộn dây.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/527/figures/fig-07-l2.svg' | relative_url }}" alt="Đồ thị Bài L2/523 — Công suất tiêu thụ P theo điện trở R">
  <figcaption>Đồ thị Bài L2/523</figcaption>
</figure>

**Lời giải.** Ta có:
$$P = I^2 R = \frac{U^2}{R^2 + Z_L^2} R = \frac{U^2}{R + \dfrac{Z_L^2}{R}}.$$
Ta thấy $P_{\max}$ khi $\left(R + \dfrac{Z_L^2}{R}\right)$ min. Áp dụng bất đẳng thức Cauchy: $R + \dfrac{Z_L^2}{R} \ge 2\sqrt{R\cdot\dfrac{Z_L^2}{R}} = 2Z_L$.

Do đó $P_{\max} = \dfrac{U^2}{2Z_L}$ xảy ra khi $R = Z_L$. Từ đồ thị ta có $P_{\max}$ khi $R = 3\cdot 10^2\ \Omega$ nên $\omega L = 3\cdot 10^2$ hay $L = \dfrac{3}{\pi}\text{ H}$.

*Nhận xét.* Chúc mừng các bạn ở Thừa Thiên Huế và Đồng Tháp có lời giải đúng. — *NGUYỄN XUÂN QUANG*
