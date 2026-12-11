---
layout: thtt_article
title: "Giải bài kì trước (Các bài của số 364)"
slug: "10-giai-bai-ky-truoc-364"
section: "Giải bài kì trước"
author: "Ban Biên tập THTT"
issue: 368
month: "02"
year: 2008
magazine_pages: "18–27"
pages: "18–27"
lang: vi
permalink: /thtt/368/10-giai-bai-ky-truoc-364/
---

*(Lưu ý số hóa: Trong bản lưu gốc của số 368, trang 18 bị quét trùng trang 16, nên phần lời giải Bài T1/364 và đầu Bài T2/364 không có trong bản scan. Dưới đây là toàn bộ nội dung từ phần tiếp theo của Bài T2/364 ở trang 19 đến hết Bài L2/364 ở trang 27.)*

### Bài T2/364 *(phần tiếp theo)*

$$\frac{2^3}{101^{2^2} + 1} = \frac{2^3}{101^{2^2} - 1} - \frac{2^4}{101^{2^3} - 1},$$

$$\dots$$

$$\frac{2^{n+1}}{101^{2^n} + 1} = \frac{2^{n+1}}{101^{2^n} - 1} - \frac{2^{n+2}}{101^{2^{n+1}} - 1}.$$

Cộng theo vế các đẳng thức trên và rút gọn, ta được

$$S = \frac{2}{100} - \frac{2^{n+2}}{101^{2^{n+1}} - 1} < \frac{2}{100} = 0{,}02.$$

Vậy $S < 0{,}02$. $\square$

**Nhận xét** *(Nguyễn Anh Dũng).* Điểm mấu chốt của lời giải là tìm ra hệ thức (1), hầu hết các bạn tham gia có bài giải đúng và làm theo cách này. Một số bạn có lời giải tốt đến từ Vĩnh Phúc, Bắc Ninh, Hà Nội, Thái Bình, Nghệ An, Đắk Lắk, Quảng Trị.

---

### Bài T3/364

*Cho các số dương $a, b, c$ thỏa mãn $ab + bc + ca = 1$. Chứng minh rằng*

$$\frac{1}{ab} + \frac{1}{bc} + \frac{1}{ca} \ge 3 + \sqrt{\frac{1}{a^2} + 1} + \sqrt{\frac{1}{b^2} + 1} + \sqrt{\frac{1}{c^2} + 1}.$$

*Đẳng thức xảy ra khi nào?*

**Lời giải.** Bất đẳng thức đã cho tương đương với

$$\frac{ab + bc + ca}{ab} - 1 + \frac{ab + bc + ca}{bc} - 1 + \frac{ab + bc + ca}{ca} - 1 \ge \sqrt{\frac{a^2 + 1}{a^2}} + \sqrt{\frac{b^2 + 1}{b^2}} + \sqrt{\frac{c^2 + 1}{c^2}}$$

$$\Leftrightarrow \frac{c(a + b)}{ab} + \frac{a(b + c)}{bc} + \frac{b(c + a)}{ca} \ge \sqrt{\frac{(a + b)(a + c)}{a^2}} + \sqrt{\frac{(b + c)(b + a)}{b^2}} + \sqrt{\frac{(c + a)(c + b)}{c^2}} \qquad (1)$$

(do $ab + bc + ca = 1$).

Đặt $\dfrac{c(a + b)}{ab} = x$, $\dfrac{a(b + c)}{bc} = y$ và $\dfrac{b(c + a)}{ca} = z$, khi đó (1) trở thành bất đẳng thức quen thuộc

$$x + y + z \ge \sqrt{xy} + \sqrt{yz} + \sqrt{zx}$$

(luôn đúng với mọi bộ ba số dương $x, y, z$). Đẳng thức xảy ra khi và chỉ khi $x = y = z \Leftrightarrow a = b = c = \dfrac{\sqrt{3}}{3}$. $\square$

**Nhận xét** *(Nguyễn Thanh Hồng).* 1) Bài toán trên có thể tổng quát cho $n$ số như sau: Với $n$ số dương $a_1, a_2, \dots, a_n$ thoả mãn $\displaystyle \sum_{i=1}^n \prod_{\substack{k=1 \\ k \ne i}}^n a_k \le 1$, ta có bất đẳng thức:

$$\sum_{i=1}^n \frac{1}{\prod_{\substack{k=1 \\ k \ne i}}^n a_k} \ge n + \frac{2}{n - 1} \sum_{\substack{i < j \\ i, j = 1}}^n \sqrt{\frac{1 - \prod_{k \ne i} a_k - \prod_{k \ne j} a_k}{\prod_{k \ne i} a_k \prod_{k \ne j} a_k} + 1}.$$

Khi BĐT điều kiện trở thành đẳng thức và $n = 3$ thì ta thu được bài toán ban đầu. Bài toán tổng quát được chứng minh hoàn toàn tương tự như trên.

2) Rất nhiều bạn tham gia giải và hầu hết đều giải đúng (tiêu biểu từ Lào Cai, Phú Thọ, Vĩnh Phúc, Bắc Ninh, Hà Nội, Hà Tây, Thanh Hoá, Nghệ An, Cần Thơ, Quảng Trị, Phú Yên).

---

### Bài T4/364

*Giải phương trình*

$$\sqrt{7x^2 - 22x + 28} + \sqrt{7x^2 + 8x + 13} + \sqrt{31x^2 + 14x + 4} = 3\sqrt{3}(x + 2).$$

**Lời giải.** Gọi vế trái của PT là $P$. Ta có

$$\sqrt{7x^2 - 22x + 28} = \sqrt{(2x - 1)^2 + 3(3 - x)^2} \ge \sqrt{3}(3 - x)$$

$$\sqrt{7x^2 + 8x + 13} = \sqrt{(2x - 1)^2 + 3(x + 2)^2} \ge \sqrt{3}(x + 2)$$

$$\sqrt{31x^2 + 14x + 4} = \sqrt{(2x - 1)^2 + 3(3x + 1)^2} \ge \sqrt{3}(3x + 1).$$

Cộng theo từng vế ba BĐT trên ta được $P \ge 3\sqrt{3}(x + 2)$.

Do đó $P = 3\sqrt{3}(x + 2)$ khi và chỉ khi các BĐT trên đều trở thành đẳng thức, tức là

$$\begin{cases} 2x - 1 = 0 \\ 3 - x \ge 0 \\ x + 2 \ge 0 \\ 3x + 1 \ge 0 \end{cases} \Leftrightarrow x = \frac{1}{2}.$$

Vậy PT đã cho có nghiệm duy nhất $x = \dfrac{1}{2}$. $\square$

**Nhận xét** *(Phạm Thị Bạch Ngọc).* Có rất nhiều bạn tham gia giải bài và đều cho đáp số đúng. Tuy nhiên, không ít bạn đã đưa ra các nhận xét chưa đúng, chẳng hạn như: $|a| + |b| + |c| = |a + b + c|$ khi và chỉ khi $abc \ge 0$ (!); hay $A \le m, B \le m$ nên $A = B$ khi $A = m$ và $B = m$ (!). Nhiều bạn có lời giải tốt từ Hà Tây, Vĩnh Phúc, Bắc Ninh, Thái Bình, Phú Thọ, Nam Định, Thanh Hoá, Nghệ An, Bình Định.

---

### Bài T5/364

*Cho hình chữ nhật $ABCD$ với $AB < BC$. Vẽ nửa đường tròn đường kính $AB$ nằm trên nửa mặt phẳng chứa $CD$ bờ là đường thẳng $AB$. $M$ là điểm trên nửa đường tròn ($M$ khác $A$ và $B$). Các đường thẳng $MA, MB$ cắt đường thẳng $CD$ theo thứ tự tại $P, Q$. Các đường thẳng $MC, MD$ cắt đường thẳng $AB$ theo thứ tự tại $E, F$. Xác định vị trí của $M$ trên nửa đường tròn để tổng $PQ + EF$ đạt giá trị nhỏ nhất. Tính giá trị nhỏ nhất đó.*

**Lời giải** *(Theo bạn Vũ Đình Long, 9D, THCS Lý Nhật Quang, Đô Lương, Nghệ An).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/368/figures/fig-10-t5.svg' | relative_url }}" alt="Hình vẽ giải bài T5/364">
</figure>

Đặt $AB = a$; $BC = b$ ($a < b$). Kẻ $MN \perp BC$ ($N \in BC$), khi đó theo định lí Thales ta có

$$\frac{PQ}{AB} = \frac{QM}{MB} = \frac{CN}{NB}; \qquad \frac{EF}{CD} = \frac{EM}{MC} = \frac{NB}{CN}.$$

Suy ra

$$PQ + EF = a\left(\frac{CN}{NB} + \frac{NB}{CN}\right) \qquad (1)$$

Bây giờ ta đặt $S = \dfrac{CN}{NB} + \dfrac{NB}{CN}$, lúc này

$$S = \frac{CN^2 + NB^2}{NB \cdot CN} = \frac{(NB + CN)^2}{NB \cdot CN} - 2.$$

Từ đó $\dfrac{1}{S + 2} = \dfrac{NB \cdot CN}{b^2}$, suy ra

$$1 - \frac{4}{S + 2} = \frac{(NB + CN)^2 - 4NB \cdot CN}{b^2} = \frac{(CN - NB)^2}{b^2}.$$

Vì $M$ thuộc nửa đường tròn đường kính $AB$ nên $NB \le \dfrac{a}{2}$, dẫn đến $CN \ge \dfrac{2b - a}{2}$. Do đó

$$1 - \frac{4}{S + 2} \ge \frac{(b - a)^2}{b^2}, \quad \text{suy ra } \frac{4}{S + 2} \le \frac{2ab - a^2}{b^2}.$$

Vậy

$$S \ge \frac{4b^2 - 4ab + 2a^2}{2ab - a^2} \qquad (2)$$

Từ (1) và (2) ta thu được bất đẳng thức

$$PQ + EF \ge \frac{4b^2 - 4ab + 2a^2}{2b - a}.$$

Đẳng thức xảy ra khi và chỉ khi $NB = \dfrac{a}{2}$.

Tóm lại: Giá trị nhỏ nhất của tổng $PQ + EF$ là $\dfrac{4b^2 - 4ab + 2a^2}{2b - a}$, đạt được khi và chỉ khi $M$ là điểm chính giữa của nửa đường tròn đường kính $AB$. $\square$

**Nhận xét** *(Hồ Quang Vinh).* Ngoài bạn Long, nhiều bạn từ Bắc Ninh, Phú Thọ, Hà Tây, Nam Định, Phú Yên, Khánh Hoà cũng có lời giải tốt.

---

### Bài T6/364

*Tìm tất cả các bộ hai số nguyên dương $a, b$ sao cho khi chia $a^2 + b^2$ cho $a + b$ được thương là $q$ và số dư $r$ thỏa mãn $q^2 - r = 2007$.*

**Lời giải.** Ta có

$$2(a^2 + b^2) \ge (a + b)^2 \Leftrightarrow \frac{a^2 + b^2}{a + b} \ge \frac{a + b}{2},$$

$$q = \left[\frac{a^2 + b^2}{a + b}\right] \ge \left[\frac{a + b}{2}\right] \ge \frac{a + b - 1}{2} \ge \frac{r}{2} \Rightarrow r \le 2q.$$

Khi đó $2007 = q^2 - r \ge q^2 - 2q = (q - 1)^2 - 1 \Rightarrow (q - 1)^2 \le 2008$.

Vì $q$ là số nguyên dương nên $q - 1 \le 44$ hay $q \le 45$ (1).

Mặt khác, $2007 = q^2 - r \le q^2$, $q$ nguyên dương nên $q \ge 45$ (2).

Từ (1) và (2) suy ra $q = 45$, $r = 45^2 - 2007 = 18$.

Theo giả thiết, ta có

$$a^2 + b^2 = 45(a + b) + 18 \Leftrightarrow (2a - 45)^2 + (2b - 45)^2 = 4122.$$

Để ý rằng $4122$ là số chẵn, chia cho $4$ dư $2$, được phân tích thành tổng của hai số chính phương lẻ, suy ra hai số chính phương đó phải có tận cùng là $1$ hoặc $9$.

Thử với $x = 1, 9, 11, 19, 21, 29, 31, 39, 41$ sao cho $4122 - x^2$ là số chính phương, ta tìm được $x = 39$ và $4122 = 39^2 + 51^2$.

Nếu coi $a \le b$ thì ta có

$$\begin{cases} 2a - 45 = 39 \\ 2b - 45 = 51 \end{cases} \quad \text{hoặc} \quad \begin{cases} 2a - 45 = -39 \\ 2b - 45 = 51. \end{cases}$$

Từ đó tìm được $\begin{cases} a = 42 \\ b = 48 \end{cases}$ hoặc $\begin{cases} a = 3 \\ b = 48. \end{cases}$

Vậy có bốn bộ số cần tìm là $(42;\, 48)$, $(3;\, 48)$, $(48;\, 42)$ và $(48;\, 3)$. $\square$

**Nhận xét** *(Nguyễn Xuân Bình).* Bài toán này tương đối khó, yêu cầu phải biến đổi linh hoạt và nắm chắc các tính chất của số chính phương. Một số bạn bỏ sót trường hợp bình phương của số đối nên tìm thiếu nghiệm. Nhiều bạn có lời giải tốt đến từ Vĩnh Phúc, Hà Nội, Hà Tây, Quảng Ninh, Thanh Hoá, Nghệ An, Hà Tĩnh, Bình Thuận, Bình Định, Phú Yên.

---

### Bài T7/364

*Xét phương trình $ax^3 - x^2 + bx - 1 = 0$ với $a, b$ là các số thực, $a \ne 0$ và $a \ne b$ sao cho các nghiệm đều là số thực dương. Tìm giá trị nhỏ nhất của $P = \dfrac{5a^2 - 3ab + 2}{a^2(b - a)}$.*

**Lời giải.** Gọi $u, v, s$ là ba nghiệm thực dương của đa thức $ax^3 - x^2 + bx - 1$. Theo định lí Viète ta có

$$u + v + s = \frac{1}{a}, \quad uv + vs + su = \frac{b}{a}, \quad uvs = \frac{1}{a} \qquad (1)$$

Từ đó suy ra $a > 0$, $b > 0$.

Đặt $c = \dfrac{1}{a}$. Áp dụng bất đẳng thức Cauchy cho ba số thực dương:

$$c = uvs = u + v + s \ge 3\sqrt[3]{uvs} = 3\sqrt[3]{c} \Rightarrow c^3 \ge 27c \Rightarrow c \ge 3\sqrt{3} \qquad (2)$$

Mặt khác $(u + v + s)^2 - 3(uv + vs + su) = \dfrac{1}{2}\left((u - v)^2 + (v - s)^2 + (s - u)^2\right) \ge 0$. Do đó

$$c^2 = (u + v + s)^2 \ge 3(uv + vs + su) = 3bc \qquad (3)$$

Từ (1), (2) và (3) ta có

$$P = \frac{5a^2 - 3ab + 2}{a^2(b - a)} = \frac{1}{a} \cdot \frac{5 - 3\dfrac{b}{a} + 2\dfrac{1}{a^2}}{\dfrac{b}{a} - 1} = \frac{c(5 - 3bc + 2c^2)}{bc - 1} \ge \frac{c(5 - c^2 + 2c^2)}{\dfrac{c^2}{3} - 1} = \frac{3c(c^2 + 5)}{c^2 - 3} \qquad (4)$$

Chú ý

$$c(c^2 + 5) - 4\sqrt{3}(c^2 - 3) = c^2(c - 3\sqrt{3}) - \sqrt{3}\,c(c - 3\sqrt{3}) - 4(c - 3\sqrt{3}) = (c - 3\sqrt{3})(c^2 - \sqrt{3}\,c - 4) \ge 0 \qquad (5)$$

(vì $c \ge 3\sqrt{3}$ và $c^2 - \sqrt{3}\,c - 4 = c(c - \sqrt{3}) - 4 \ge 3\sqrt{3} \cdot 2\sqrt{3} - 4 = 14 > 0$).

Từ (4) và (5) ta suy ra $P \ge 3 \cdot 4\sqrt{3} = 12\sqrt{3}$.

Đẳng thức xảy ra khi và chỉ khi $u = v = s = \sqrt{3}$, tức là $a = \dfrac{1}{3\sqrt{3}}$, $b = \sqrt{3}$, hay

$$ax^3 - x^2 + bx - 1 = \frac{1}{3\sqrt{3}}(x - \sqrt{3})^3 = \frac{1}{3\sqrt{3}}x^3 - x^2 + \sqrt{3}\,x - 1.$$

Vậy giá trị nhỏ nhất của $P$ bằng $12\sqrt{3}$. $\square$

**Nhận xét** *(Nguyễn Minh Đức).* Đúng như một số bạn đã nhận xét: đây là Bài số 3 trong Đề thi chọn học sinh giỏi toán Quốc gia THPT, Bảng B, năm 1999. Lời giải trên dựa theo cách giải của bạn Phạm Quang Thịnh, 9I, THCS Hùng Vương, TP. Tuy Hoà, Phú Yên.

---

### Bài T8/364

*Trên mặt cầu bán kính $R$ lấy năm điểm $A, B, C, D, E$ sao cho $\widehat{BAC} = \widehat{CAD} = \widehat{DAE} = \widehat{EAB} = \dfrac{2}{3}\widehat{BAD} = \dfrac{2}{3}\widehat{CAE}$. Chứng minh rằng $AB + AC + AD + AE \le 4\sqrt{2}R$.*

**Lời giải.** Trên các tia $AB, AC, AD, AE$ theo thứ tự lấy các điểm $B_1, C_1, D_1, E_1$ sao cho $AB_1 = AC_1 = AD_1 = AE_1 = a$ và gọi $M, N$ theo thứ tự là trung điểm của $B_1 D_1$ và $C_1 E_1$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/368/figures/fig-10-t8.svg' | relative_url }}" alt="Hình chóp A.B1C1D1E1 trong bài T8/364">
</figure>

Dễ thấy $\begin{cases} \triangle AB_1 C_1 = \triangle AB_1 E_1 \text{ (c.g.c)} \\ \triangle AD_1 C_1 = \triangle AD_1 E_1 \text{ (c.g.c)} \end{cases}$. Từ đó $B_1 C_1 = B_1 E_1$, $D_1 C_1 = D_1 E_1$.

Suy ra $\text{mp}(AB_1 D_1)$ là mặt phẳng trung trực của $C_1 E_1$ nên $N \in \text{mp}(AB_1 D_1)$. Vậy $A, M, N \in \text{mp}(AB_1 D_1)$. Tương tự $A, M, N \in \text{mp}(AC_1 E_1)$ nên $A, M, N$ thẳng hàng (1).

Mặt khác, dễ thấy $\triangle AB_1 D_1 = \triangle AC_1 E_1$ (c.g.c) suy ra $AM = AN$ (2).

Từ (1), (2) ta thấy $M$ trùng $N$. Từ đó với chú ý rằng $B_1 C_1 = B_1 E_1$; $B_1 D_1 = C_1 E_1$ ta có $B_1 C_1 D_1 E_1$ là hình vuông, suy ra $B_1 D_1 = B_1 C_1 \sqrt{2}$ hay $B_1 D_1^2 = 2 B_1 C_1^2$ (3).

Đặt $\widehat{B_1 A C_1} = \alpha$, ta có $\widehat{B_1 A D_1} = \dfrac{3}{2}\alpha$. Theo định lí côsin cho $\triangle B_1 A D_1$ và $\triangle B_1 A C_1$, ta có

$$B_1 D_1^2 = 2a^2\left(1 - \cos\frac{3\alpha}{2}\right); \qquad B_1 C_1^2 = 2a^2(1 - \cos\alpha) \qquad (4)$$

Từ (3), (4) suy ra $1 - \cos\dfrac{3\alpha}{2} = 2(1 - \cos\alpha) \Leftrightarrow 4\cos^3\dfrac{\alpha}{2} - 4\cos^2\dfrac{\alpha}{2} - 3\cos\dfrac{\alpha}{2} + 3 = 0$

$$\Leftrightarrow \left[\begin{array}{l} \cos\dfrac{\alpha}{2} = \dfrac{\sqrt{3}}{2} \\ \cos\dfrac{\alpha}{2} = -\dfrac{\sqrt{3}}{2} \quad (\text{loại}) \\ \cos\dfrac{\alpha}{2} = 1 \quad (\text{loại}). \end{array}\right.$$

Do đó $\alpha = \dfrac{\pi}{3}$. Suy ra $\widehat{B_1 A D_1} = \dfrac{\pi}{2}$ hay $\widehat{BAD} = \dfrac{\pi}{2}$

$$\Rightarrow AB + AD \le \sqrt{2(AB^2 + AD^2)} = \sqrt{2BD^2} = 2\sqrt{2}R.$$

Tương tự $AC + AE \le 2\sqrt{2}R$. Vậy $AB + AC + AD + AE \le 4\sqrt{2}R$.

Đẳng thức xảy ra khi và chỉ khi $AB = AD$; $AC = AE$ hay hình $A.BCDE$ là chóp tứ giác đều. $\square$

**Nhận xét** *(Nguyễn Minh Hà).* Các bạn gửi bài đều giải đúng (tiêu biểu: Trịnh Ngọc Dương, ĐHKHTN – ĐHQG Hà Nội; Nguyễn Duy Bình, THPT Ninh Giang, Hải Dương).

---

### Bài T9/364

*Trên các cạnh $AB, BC, CA$ của tam giác $ABC$ lấy các điểm $M, N, P$ theo thứ tự sao cho $AM + BN + CP = MB + NC + PA$. Chứng minh rằng $S_{MNP} \le \dfrac{1}{4} S_{ABC}$ $(*)$.*

**Lời giải** *(Dựa theo Nguyễn An Tịnh, 10A1, K36, THPT chuyên Phan Bội Châu, Vinh, Nghệ An).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/368/figures/fig-10-t9.svg' | relative_url }}" alt="Hình vẽ giải bài T9/364">
</figure>

Gọi $M_0, N_0, P_0$; $s_0, s_1, s_2, s_3$ và $S$ theo thứ tự là trung điểm các cạnh $AB, BC, CA$; diện tích các tam giác $MNP, AMP, BNM, CPN$ và $ABC$. Kí hiệu $2a_0, 2b_0, 2c_0$; $x_1, y_1, z_1$; $x_2, y_2, z_2$ và $m, n, p$ theo thứ tự là độ dài các đoạn thẳng $BC, CA, AB$; $AM, BN, CP$; $AP, BM, CN$ và $M_0 M, N_0 N, P_0 P$ (xem hình vẽ).

Theo giả thiết ta có

$$x_1 + y_1 + z_1 = x_2 + y_2 + z_2 = a_0 + b_0 + c_0 \qquad (1)$$

Vì $s_0 + s_1 + s_2 + s_3 = S$ nên

$$(*) \Leftrightarrow \frac{s_0}{S} \le \frac{1}{4} \Leftrightarrow \frac{s_1 + s_2 + s_3}{S} \ge \frac{3}{4} \Leftrightarrow \frac{x_1 x_2}{4b_0 c_0} + \frac{y_1 y_2}{4c_0 a_0} + \frac{z_1 z_2}{4a_0 b_0} \ge \frac{3}{4}$$

$$\Leftrightarrow a_0 x_1 x_2 + b_0 y_1 y_2 + c_0 z_1 z_2 \ge 3a_0 b_0 c_0 \qquad (**)$$

Từ (1) ta có

$$(x_1 - y_2) + (y_1 - z_2) + (z_1 - x_2) = 0 \qquad (2)$$

Bởi vậy, từ (2) suy ra trong ba số hạng có dạng hiệu của tổng ở vế trái của (2) bao giờ cũng có hai số hạng đều không âm hoặc đều không dương. Không mất tính tổng quát, ta giả định rằng $x_1 \ge y_2$ và $y_1 \ge z_2$; thế thì từ (2) suy ra $z_1 \le x_2$, và do đó $m + n = p$. Khi đó vế trái $T$ của $(**)$ được viết lại như sau:

$$T = a_0(c_0 + m)(b_0 + p) + b_0(a_0 + n)(c_0 - m) + c_0(b_0 - p)(a_0 - n).$$

Sau khi khai triển và thu gọn (chú ý đến đẳng thức $m + n = p$ và BĐT tam giác $c_0 + a_0 > b_0$) ta được

$$T = 3a_0 b_0 c_0 + a_0 m^2 + c_0 n^2 + (c_0 + a_0 - b_0)mn \ge 3a_0 b_0 c_0 \qquad (3)$$

Dấu đẳng thức ở (3), cũng tức là ở $(*)$ xảy ra khi và chỉ khi $m = n = p = 0$, hay khi và chỉ khi $M, N$ và $P$ lần lượt là trung điểm các cạnh của tam giác $ABC$. $\square$

**Nhận xét** *(Nguyễn Đăng Phất).* Từ BĐT $(*)$ thu được của bài toán trên, ta dễ dàng thiết lập thêm BĐT: $AM \cdot BN \cdot CP + MB \cdot NC \cdot PA \le \dfrac{1}{4} AB \cdot BC \cdot CA$, tức là $x_1 y_1 z_1 + x_2 y_2 z_2 \le 2a_0 b_0 c_0 = \dfrac{1}{4}abc$.

---

### Bài T10/364

*Tính*

$$\lim_{n \to +\infty}\left(\sqrt{2 - \sqrt{2}} \cdot \sqrt{2 - \sqrt{2 + \sqrt{2}}} \cdots \underbrace{\sqrt{2 - \sqrt{2 + \sqrt{2 + \cdots + \sqrt{2}}}}}_{n \text{ dấu căn}}\right).$$

**Lời giải.** Gọi biểu thức cần tìm giới hạn là $P(n)$.

**Cách 1** *(Theo bạn Châu Tuấn Kiệt, 11T1, THPT Nguyễn Bỉnh Khiêm, Vĩnh Long).*

Vì $\underbrace{\sqrt{2 - \sqrt{2 + \sqrt{2 + \cdots + \sqrt{2}}}}}_{n \text{ dấu căn}} > \underbrace{\sqrt{2 - \sqrt{2 + \sqrt{2 + \cdots + \sqrt{2 + 2}}}}}_{n \text{ dấu căn}} = \sqrt{2 - 2} = 0$ nên $P(n) > 0$, $\forall n \in \mathbb{N}^*$ (1).

Vì $0 < \underbrace{\sqrt{2 - \sqrt{2 + \sqrt{2 + \cdots + \sqrt{2}}}}}_{n \text{ dấu căn}} \le \sqrt{2 - \sqrt{2}}$ ($n = 2, 3, \dots$) nên

$$P(n) \le \left(\sqrt{2 - \sqrt{2}}\right)^{n-1} \quad (n = 2, 3, \dots) \qquad (2)$$

Từ (1) và (2) suy ra $0 < P(n) \le \left(\sqrt{2 - \sqrt{2}}\right)^{n-1}$ ($n = 2, 3, \dots$). Mặt khác $\lim_{n \to +\infty} \left(\sqrt{2 - \sqrt{2}}\right)^{n-1} = 0$ (do $0 < \sqrt{2 - \sqrt{2}} < 1$), nên $\lim_{n \to +\infty} P(n) = 0$.

**Cách 2.** Bằng quy nạp dễ chứng minh rằng $\underbrace{\sqrt{2 + \sqrt{2 + \cdots + \sqrt{2}}}}_{n - 1 \text{ dấu căn}} = 2\cos\dfrac{\pi}{2^n}$ ($n = 2, 3, \dots$). Do đó

$$\underbrace{\sqrt{2 - \sqrt{2 + \sqrt{2 + \cdots + \sqrt{2}}}}}_{n \text{ dấu căn}} = \sqrt{2 - 2\cos\frac{\pi}{2^n}} = \sqrt{2 \cdot 2\sin^2\frac{\pi}{2^{n+1}}} = 2\sin\frac{\pi}{2^{n+1}} \qquad (3)$$

Từ (3) và áp dụng bất đẳng thức $\sin x < x$ với mọi $x > 0$, ta có

$$P(n) = 2^{n-1} \sin\frac{\pi}{2^3} \sin\frac{\pi}{2^4} \cdots \sin\frac{\pi}{2^{n+1}} < 2^{n-1} \cdot \frac{\pi^{n-1}}{2^{3 + 4 + \cdots + (n + 1)}} = \frac{\pi^{n-1}}{2^{\frac{(n+2)(n-1)}{2}}} = \left(\frac{\pi}{2^{\frac{n+2}{2}}}\right)^{n-1} \le \left(\frac{\pi}{4}\right)^{n-1} \quad (n = 2, 3, \dots).$$

Như vậy $0 < P(n) < \left(\dfrac{\pi}{4}\right)^{n-1}$. Do $\lim_{n \to +\infty} \left(\dfrac{\pi}{4}\right)^{n-1} = 0$ nên $\lim_{n \to +\infty} P(n) = 0$. $\square$

**Nhận xét** *(Trần Hữu Nam).* Một số bạn mắc sai lầm khi gặp dạng vô định $0 \cdot \infty$ đã kết luận giới hạn bằng $0$, hoặc biến đổi nhầm tích các $\sin$ thành $\sin\dfrac{\pi}{2^2}$. Nhiều bạn có lời giải tốt đến từ Vĩnh Phúc, Bắc Giang, Quảng Ninh, Thanh Hoá, Nghệ An.

---

### Bài T11/364

*Kí hiệu $[x]$ là số nguyên lớn nhất không vượt quá $x$ và kí hiệu $\{x\} = x - [x]$. Hãy tìm $\displaystyle \lim_{n \to +\infty} \left\{(7 + 4\sqrt{3})^n\right\}$.*

**Lời giải** *(Theo đa số các bạn).*

Giả sử $x_1 = 7 + 4\sqrt{3}$, $x_2 = 7 - 4\sqrt{3}$ và $S_n = x_1^n + x_2^n$, $n \in \mathbb{N}$. Ta thấy ngay $S_1 = x_1 + x_2 = 14$, $x_1 x_2 = 1$, $S_0 = 2$, $S_2 = 14S_1 - S_0$ và

$$S_{k+2} = x_1^{k+2} + x_2^{k+2} = (x_1 + x_2)(x_1^{k+1} + x_2^{k+1}) - x_1 x_2(x_1^k + x_2^k) = 14S_{k+1} - S_k,$$

nên bằng quy nạp toán học, ta có hệ thức $S_{n+2} = 14S_{n+1} - S_n$, $n \in \mathbb{N}$.

Do $S_0, S_1 \in \mathbb{Z}$ nên $S_n \in \mathbb{Z}$, $\forall n \in \mathbb{N}$. Do đó $(7 + 4\sqrt{3})^n + (7 - 4\sqrt{3})^n \in \mathbb{Z}$.

Nhận thấy rằng $0 < 7 - 4\sqrt{3} < 1$ nên $0 < (7 - 4\sqrt{3})^n < 1$, $\forall n \in \mathbb{N}^*$. Do vậy

$$\left\{(7 + 4\sqrt{3})^n\right\} = 1 - (7 - 4\sqrt{3})^n, \quad \forall n \in \mathbb{N}^*.$$

Từ đây, ta suy ra $\displaystyle \lim_{n \to +\infty} \left\{(7 + 4\sqrt{3})^n\right\} = 1 - \lim_{n \to +\infty} (7 - 4\sqrt{3})^n = 1$. $\square$

**Nhận xét** *(Nguyễn Văn Mậu).* Đây là bài toán về giới hạn của dãy số sinh bởi phần phân của một cặp biểu thức liên hợp quen thuộc. Đa số các bạn đều giải tương tự như trên.

---

### Bài T12/364

*Cho $n$ là một số nguyên dương và $2n + 2$ số thực $a, b, a_1, a_2, \dots, a_n, b_1, b_2, \dots, b_n$ với $a_i \ne 0$ ($i = 1, 2, \dots, n$) sao cho hàm số $F(x) = \sum_{i=1}^n \sqrt{a_i x + b_i} - (ax + b)$ có tính chất: Tồn tại hai số thực phân biệt $\alpha, \beta$ sao cho $F(\alpha) = F(\beta) = 0$. Chứng minh rằng $\alpha$ và $\beta$ là tất cả các nghiệm thực của phương trình $F(x) = 0$.*

**Lời giải** *(Theo bạn Khổng Hoàng Thao, 11A1, THPT chuyên Vĩnh Phúc).*

Giả sử $\exists \gamma$ với $\gamma \ne \alpha$, $\gamma \ne \beta$ sao cho $F(\gamma) = 0$. Ta có $F(\alpha) = F(\gamma)$

$$\Leftrightarrow \sum_{i=1}^n \left(\sqrt{a_i \alpha + b_i} - \sqrt{a_i \gamma + b_i}\right) = a(\alpha - \gamma) \Leftrightarrow \sum_{i=1}^n \frac{a_i(\alpha - \gamma)}{\sqrt{a_i \alpha + b_i} + \sqrt{a_i \gamma + b_i}} = a(\alpha - \gamma)$$

$$\Leftrightarrow \sum_{i=1}^n \frac{a_i}{\sqrt{a_i \alpha + b_i} + \sqrt{a_i \gamma + b_i}} = a \quad (\text{do } \alpha \ne \gamma) \qquad (1)$$

Tương tự

$$\sum_{i=1}^n \frac{a_i}{\sqrt{a_i \beta + b_i} + \sqrt{a_i \gamma + b_i}} = a \qquad (2)$$

Từ (1) và (2) suy ra

$$0 = \sum_{i=1}^n a_i \left(\frac{1}{\sqrt{a_i \alpha + b_i} + \sqrt{a_i \gamma + b_i}} - \frac{1}{\sqrt{a_i \beta + b_i} + \sqrt{a_i \gamma + b_i}}\right)$$

$$= \sum_{i=1}^n \frac{a_i^2(\beta - \alpha)}{\left(\sqrt{a_i \alpha + b_i} + \sqrt{a_i \gamma + b_i}\right)\left(\sqrt{a_i \beta + b_i} + \sqrt{a_i \gamma + b_i}\right)\left(\sqrt{a_i \beta + b_i} + \sqrt{a_i \alpha + b_i}\right)}.$$

Vì $\beta \ne \alpha$ nên ta suy ra

$$0 = \sum_{i=1}^n \frac{a_i^2}{\left(\sqrt{a_i \alpha + b_i} + \sqrt{a_i \gamma + b_i}\right)\left(\sqrt{a_i \beta + b_i} + \sqrt{a_i \gamma + b_i}\right)\left(\sqrt{a_i \beta + b_i} + \sqrt{a_i \alpha + b_i}\right)}.$$

Do $a_i \ne 0$ nên ta có mâu thuẫn. Vậy $\alpha, \beta$ là tất cả các nghiệm của PT $F(x) = 0$. $\square$

**Nhận xét** *(Đặng Hùng Thắng).* Một số bạn dùng định lí Rolle (giải tích 12): nếu $F(x) = 0$ có ba nghiệm phân biệt thì $F'(x) = 0$ có hai nghiệm phân biệt, suy ra $F''(x) = 0$ có một nghiệm, mâu thuẫn vì $F''(x) < 0$. Nhiều bạn có lời giải tốt đến từ Bắc Giang, Vĩnh Phúc, Hà Nội, Hà Tây, Hải Dương, Thái Bình, Nghệ An, Hà Tĩnh.

---

### Bài L1/364

*Hai đồng xu nhỏ bằng kim loại có bán kính $r$, dày $a = 1\,\text{mm}$, được đặt cách nhau một đoạn $d = 1\,\text{m}$ sao cho mặt phẳng của hai đồng xu vuông góc với đường nối tâm của chúng. Biết điện tích của mỗi đồng xu là $Q$ và $q$ thoả mãn $\dfrac{Q}{q} = 2 \cdot 10^7$ thì lực tương tác điện giữa các đồng xu bằng $0$. Tính bán kính $r$ của mỗi đồng xu. Cho biết $a \ll r \ll d$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/368/figures/fig-10-l1.svg' | relative_url }}" alt="Hai đồng xu kim loại tích điện bài L1/364">
</figure>

**Lời giải.** Giả sử đồng xu thứ nhất tích điện $Q$, đồng xu thứ hai tích điện $q$. Gọi $q_1$ và $q_2$ là điện tích phân bố ở mặt trái và mặt phải của đồng xu thứ hai.

Ta có $q = q_1 + q_2$ (1).

Do khoảng cách giữa hai đồng xu $d \gg a$ (bề dày của mỗi đồng xu) nên

$$E_1 = \frac{kQ}{\left(d - \dfrac{a}{2}\right)^2} \quad \text{và} \quad E_2 = \frac{kQ}{\left(d + \dfrac{a}{2}\right)^2}$$

ở đây $E_1$ và $E_2$ là điện trường do $Q$ gây ra ở mặt trái và mặt phải của đồng xu thứ hai.

Lực điện do đồng xu thứ nhất tác dụng lên đồng xu thứ hai là $F_1 + F_2 = 0$, suy ra $q_1 E_1 + q_2 E_2 = 0$. Ta tìm được

$$q_1 = -q_2 \left(\frac{d - \dfrac{a}{2}}{d + \dfrac{a}{2}}\right)^2 \qquad (2)$$

Từ (1) và (2) ta có

$$q = \frac{2da q_2}{\left(d + \dfrac{a}{2}\right)^2} \qquad (3)$$

Đồng xu là vật dẫn cân bằng điện nên

$$\frac{kQ}{d^2} - \frac{q_1}{2\pi \varepsilon_0 r^2} + \frac{q_2}{2\pi \varepsilon_0 r^2} = 0 \qquad (4)$$

Từ (2), (3), (4) ta tìm được

$$r = \sqrt{\frac{2qd^3}{Qa}} = 0{,}01\,\text{(m)} = 1\,\text{(cm)}. \quad \square$$

**Nhận xét** *(Nguyễn Văn Thuận).* Các bạn có lời giải tốt đến từ Nghệ An, Bắc Ninh, Thanh Hóa, Vĩnh Phúc.

---

### Bài L2/364

*Hai hòn đá được ném theo một mặt phẳng thẳng đứng từ cùng một điểm trên một ngọn tháp cao với cùng góc ném $\alpha$ so với phương ngang (ném chếch lên trên) và cùng vận tốc ban đầu $v_0$ nhưng ném cách nhau một khoảng thời gian là $\Delta t$. Xác định khoảng cách nhỏ nhất giữa hai hòn đá và thời điểm đạt khoảng cách đó. Bỏ qua sức cản của không khí.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/368/figures/fig-10-l2.svg' | relative_url }}" alt="Quỹ đạo chuyển động của hai hòn đá bài L2/364">
</figure>

**Lời giải.** Chọn gốc tọa độ tại điểm ném, gốc thời gian lúc ném hòn đá 2, ta sẽ giải bài toán bằng phương pháp vectơ. Khi hòn đá 2 bắt đầu được ném đi thì hòn đá 1 có độ dời là

$$\Delta\vec{r}_0 = \vec{v}_0 \Delta t + \frac{\vec{g} \Delta t^2}{2}$$

và nó đang có vận tốc $\vec{v} = \vec{v}_0 + \vec{g}\Delta t$.

Các phương trình xác định vectơ độ dời (vectơ vị trí) của hai hòn đá là

$$\Delta\vec{r}_1(t) = \vec{v}_0(t + \Delta t) + \frac{\vec{g}(t + \Delta t)^2}{2}, \qquad \Delta\vec{r}_2(t) = \vec{v}_0 t + \frac{\vec{g}t^2}{2}.$$

Vectơ độ dời của hòn đá 1 so với hòn đá 2 (tức là hệ quy chiếu gắn với hòn đá 2) là

$$\vec{S} = \Delta\vec{r}_1(t) - \Delta\vec{r}_2(t) = \vec{v}_0 \Delta t + \frac{\vec{g}\Delta t^2}{2} + \vec{g}\Delta t \cdot t = \Delta\vec{r}_0 + \vec{g}\Delta t \cdot t.$$

Phương trình này cho thấy hòn đá 1 chuyển động thẳng đứng với vận tốc $\vec{g}\Delta t$ so với hòn đá 2.

- Với $\Delta t$ sao cho khi ném hòn đá 2 mà hòn đá 1 chưa trở lại độ cao ban đầu (điểm ném) thì khoảng cách nhỏ nhất của hai hòn đá sẽ bằng

$$S_1 = (\Delta\vec{r}_0)_x = \left(\vec{v}_0 \Delta t + \frac{\vec{g}\Delta t^2}{2}\right)_x = v_0 \cos\alpha\,\Delta t \qquad (1)$$

Khoảng cách này đạt được khi hai hòn đá có cùng độ cao, tức là

$$S_y = 0 = (\Delta\vec{r}_0)_y - g\Delta t \cdot t = v_0 \sin\alpha\,\Delta t - \frac{g\Delta t^2}{2} - g\Delta t \cdot t.$$

Suy ra

$$t = \frac{v_0 \sin\alpha}{g} - \frac{\Delta t}{2} \qquad (2)$$

Điều kiện để xảy ra trường hợp này là $t > 0$ hay $\Delta t < \dfrac{2v_0 \sin\alpha}{g}$.

- Ngược lại nếu $\Delta t \ge \dfrac{2v_0 \sin\alpha}{g}$ thì khoảng cách nhỏ nhất giữa hai hòn đá bằng:

$$S_2 = |\Delta\vec{r}_0| = \sqrt{(v_0 \cos\alpha\,\Delta t)^2 + \left(v_0 \sin\alpha\,\Delta t - \frac{g\Delta t^2}{2}\right)^2} \qquad (3)$$

và đạt được lúc $t = 0$. $\square$

**Nhận xét** *(Nguyễn Xuân Quang).* Rất nhiều bạn tham gia giải bài toán này. Đa số các bạn chỉ xét được một trường hợp. Nhiều bạn có lời giải đúng và ngắn gọn đến từ Bắc Ninh, Vĩnh Phúc, Hà Tây, Nam Định, Hưng Yên, Thanh Hoá, Nghệ An.
