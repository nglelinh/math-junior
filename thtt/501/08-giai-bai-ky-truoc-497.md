---
layout: thtt_article
title: "Giải bài kỳ trước (T1/497 – T12/497, L1/497 – L2/497)"
slug: 08-giai-bai-ky-truoc-497
section: "Giải bài kỳ trước"
author: "Nhiều tác giả"
issue: 501
month: "03"
year: 2019
magazine_pages: "19–27"
pages: [21, 22, 23, 24, 25, 26, 27, 28, 29]
lang: vi
permalink: /thtt/501/08-giai-bai-ky-truoc-497/
---

<figure class="thtt-fig">
<img src="{{ '/public/thtt/501/photos/header-giai-bai-ky-truoc.webp' | relative_url }}" alt="Mục Giải bài kỳ trước">
</figure>

### Bài T1/497

**Đề bài.** *Tìm tất cả các số nguyên dương $n$ thỏa mãn $1! + 2! + 3! + \dots + n! = p^2 + q^2 + 5895$, trong đó $p, q$ là hai số nguyên tố. Quy ước $n! = 1 \cdot 2 \cdot 3 \cdots n$.*

**Lời giải.** Từ giả thiết suy ra $n > 3$. Khi đó $1! + 2! + 3! + \dots + n! = 3 + 3! + \dots + n!$ chia hết cho $3$ (vì $m!$ chia hết cho $3$ với mọi $m \ge 3$). Mặt khác $5895 \;\vdots\; 3$, nên $p^2 + q^2 \;\vdots\; 3$.

Vì số chính phương chia cho $3$ chỉ dư $0$ hoặc $1$, nên $p^2 + q^2 \;\vdots\; 3$ khi và chỉ khi $p \;\vdots\; 3$ và $q \;\vdots\; 3$. Do $p, q$ nguyên tố nên $p = q = 3$.

Từ đó $1! + 2! + \dots + n! = 3^2 + 3^2 + 5895 = 5913$. Mà $1! + 2! + 3! + 4! + 5! + 6! + 7! = 5913$ nên $n = 7$. $\square$

*Nhận xét (Nguyễn Việt Hải):* Một số bạn quên nêu nhận xét số dư số chính phương chia cho $3$. Tuyên dương các bạn giải đúng từ Phú Thọ, Vĩnh Phúc, Hà Nội, Hưng Yên, Nghệ An.

### Bài T2/497

**Đề bài.** *Cho tam giác nhọn $ABC$ có đường cao $AH$, trung tuyến $BM$, phân giác $CK$ thỏa mãn $\triangle HMK$ đều. Chứng minh $\triangle ABC$ đều.*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/501/figures/hinh-21-giai497-t2.svg' | relative_url }}" alt="Tam giác ABC với đường cao AH, trung tuyến BM, phân giác CK và tam giác đều HMK">
<figcaption>Hình vẽ Bài T2/497.</figcaption>
</figure>

**Lời giải.** Xét tam giác vuông $AHC$ có $HM$ là trung tuyến ứng với cạnh huyền nên $HM = \dfrac{1}{2}AC$. Do $\triangle HMK$ đều nên $KM = HM = \dfrac{1}{2}AC$.

Trong $\triangle AKC$, trung tuyến $KM = \dfrac{1}{2}AC$ nên $\triangle AKC$ vuông tại $K$. Trong $\triangle ABC$, $CK$ vừa là đường cao vừa là đường phân giác nên $\triangle ABC$ cân tại $C$, suy ra $AC = BC$ và $K$ là trung điểm $AB$.

Khi đó trong tam giác vuông $AHB$ có $HK = \dfrac{1}{2}AB$. Lại có $HK = HM = \dfrac{1}{2}AC$ nên $AC = AB$. Vậy $\triangle ABC$ đều. $\square$

*Nhận xét (Nguyễn Thị Trường):* Tuyên dương các bạn có lời giải đúng từ Phú Thọ, Vĩnh Phúc, Hưng Yên, Hà Nội, Nghệ An, Quảng Ngãi.

### Bài T3/497

**Đề bài.** *Giả sử $n$ là số nguyên dương sao cho $3^n + 7^n$ chia hết cho $11$. Tìm số dư của $2^n + 17^n + 2018^{n^2}$ khi chia cho $11$.*

**Lời giải.** Đặt $n = 5k + r$ ($k, r \in \mathbb{N}, 0 \le r \le 4$) và $s(n) = 3^n + 7^n$. Ta có:

$$s(n) = (3^5)^k \cdot 3^r + (7^5)^k \cdot 7^r \equiv 3^r + 7^r \cdot (-1)^k \pmod{11}.$$

- Nếu $k$ chẵn, số dư của $s(n)$ khi chia cho $11$ ứng với $r = 0, 1, 2, 3, 4$ lần lượt là $2, 10, 3, 7, 7$ (không chia hết cho $11$).
- Nếu $k$ lẻ, số dư tương ứng là $0, 7, 4, 3, 1$. Do đó $s(n) \;\vdots\; 11 \Leftrightarrow k$ lẻ và $r = 0$ ($n = 5k$, $k$ lẻ).

Khi đó:

$$2^n + 17^n + 2018^{n^2} \equiv 2^n + 6^n + 5^{n^2} = (2^5)^k + (6^5)^k + (5^5)^{5k^2} \equiv (-1)^k + (-1)^k + 1^{5k^2} = -1 \pmod{11}.$$

Vậy số dư cần tìm là $10$. $\square$

*Nhận xét (Vũ Đình Hoà):* Tất cả các bạn gửi bài đều có đáp số đúng (từ Hà Nội, Phú Thọ, Nghệ An, Quảng Ngãi, Vĩnh Phúc, Bình Phước, Thanh Hóa, Hưng Yên).

### Bài T4/497

**Đề bài.** *Cho $(O)$ và dây $BC$ cố định. $A$ di động trên cung lớn $BC$; $M, N$ là trung điểm $AB, AC$. Chứng minh hai đường cao $MM'$ và $NN'$ của $\triangle AMN$ mỗi đường đi qua một điểm cố định.*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/501/figures/hinh-22-giai497-t4.svg' | relative_url }}" alt="Đường tròn (O) với dây BC, đường kính BK, CQ và hai điểm cố định E, I">
<figcaption>Hình vẽ Bài T4/497.</figcaption>
</figure>

**Lời giải.** Kẻ các đường kính $BK$ và $CQ$ của $(O)$. Gọi $E = MM' \cap BQ$, $I = NN' \cap CK$.

Do $BK$ là đường kính nên $BA \perp KA$, suy ra $NN' \parallel AK$ (cùng vuông góc với $AB$). Trong $\triangle ACK$, $N$ là trung điểm $AC$ và $NI \parallel AK$ nên $NI$ là đường trung bình, suy ra $I$ là trung điểm $CK$ (cố định vì $C, K$ cố định).

Tương tự, $E$ là trung điểm $BQ$ nên $E$ cố định. Vậy $MM'$ và $NN'$ lần lượt đi qua hai điểm cố định $E, I$. $\square$

*Nhận xét (Nguyễn Thanh Hồng):* Bài toán không khó, nhiều bạn từ Nghệ An, Thanh Hóa, Cần Thơ, Quảng Ngãi, Phú Thọ, Bắc Ninh, Vĩnh Phúc giải đúng và gọn.

### Bài T5/497

**Đề bài.** *Giải phương trình $13x^2 - 5x - 13 = (16x - 11)\sqrt{2x^2 - 3}$.*

**Lời giải.** ĐK: $2x^2 - 3 \ge 0 \Leftrightarrow x \le -\dfrac{\sqrt{6}}{2}$ hoặc $x \ge \dfrac{\sqrt{6}}{2}$.

Viết lại phương trình: $5(2x^2 - 3) - (16x - 11)\sqrt{2x^2 - 3} + 3x^2 - 5x + 2 = 0$.

Đặt $t = \sqrt{2x^2 - 3} \ge 0$, ta có $5t^2 - (16x - 11)t + 3x^2 - 5x + 2 = 0$.

Tính $\Delta = (16x - 11)^2 - 20(3x^2 - 5x + 2) = 196x^2 - 252x + 81 = (14x - 9)^2$. Do đó $t = \dfrac{x - 1}{5}$ hoặc $t = 3x - 2$.

- **TH1:** $t = \dfrac{x - 1}{5} \ge 0 \Leftrightarrow x \ge 1$ và $25(2x^2 - 3) = (x - 1)^2 \Leftrightarrow 49x^2 + 2x - 76 = 0 \Leftrightarrow x = \dfrac{-1 + 5\sqrt{149}}{49}$ (thỏa mãn).
- **TH2:** $t = 3x - 2 \ge 0 \Leftrightarrow x \ge \dfrac{2}{3}$ và $2x^2 - 3 = (3x - 2)^2 \Leftrightarrow 7x^2 - 12x + 7 = 0$ (vô nghiệm vì $\Delta' = -13 < 0$).

Vậy phương trình có nghiệm duy nhất $x = \dfrac{-1 + 5\sqrt{149}}{49}$. $\square$

*Nhận xét (Nguyễn Anh Dũng):* Cũng có thể bình phương đưa về $(7x^2 - 12x + 7)(49x^2 + 2x - 76) = 0$. Tuyên dương các bạn giải tốt từ Bình Phước, Phú Thọ, Hà Nội.

### Bài T6/497

**Đề bài.** *Giải hệ phương trình:*

$$\begin{cases} \sqrt{4x^2 + 5} + \sqrt{4y^2 + 5} = 6\lvert xy \rvert \\ 2^{\frac{1}{x^8} + \frac{2}{y^4}} + 2^{\frac{1}{y^8} + \frac{2}{x^4}} = 16. \end{cases}$$

**Lời giải.** ĐK: $x \ne 0, y \ne 0$. Đặt $a = \dfrac{1}{x^2} > 0, b = \dfrac{1}{y^2} > 0$, hệ trở thành:

$$\begin{cases} \sqrt{4a + 5ab} + \sqrt{4b + 5ab} = 6 \quad (1) \\ 2^{a^4 + 2b^2} + 2^{b^4 + 2a^2} = 16 \quad (2). \end{cases}$$

Áp dụng BĐT Cauchy cho (2): $16 \ge 2\sqrt{2^{a^4 + b^4 + 2(a^2 + b^2)}} \Leftrightarrow a^4 + b^4 + 2(a^2 + b^2) \le 6$.

Mà $2(a^4 + b^4) \ge (a^2 + b^2)^2$ nên $\dfrac{(a^2 + b^2)^2}{2} + 2(a^2 + b^2) \le 6 \Rightarrow (a^2 + b^2 - 2)(a^2 + b^2 + 6) \le 0 \Rightarrow a^2 + b^2 \le 2$.

Suy ra $ab \le 1$ và $a + b \le 2$. Áp dụng BĐT Bunyakovsky cho (1):

$$36 = \left(\sqrt{4a + 5ab} + \sqrt{4b + 5ab}\right)^2 \le 2\left[4(a + b) + 10ab\right] \le 2(8 + 10) = 36.$$

Dấu bằng xảy ra khi $a = b = 1 \Leftrightarrow x = \pm 1, y = \pm 1$. Hệ có $4$ nghiệm $(1; 1), (1; -1), (-1; 1), (-1; -1)$. $\square$

*Nhận xét (Phạm Thị Bạch Ngọc):* Tuyên dương các bạn có lời giải đúng từ Bình Phước, Nam Định, Hà Nội, Hà Tĩnh, Long An, Lâm Đồng.

### Bài T7/497

**Đề bài.** *Chứng minh với mọi số thực dương $a, b, c$:*

$$a^2 + b^2 + c^2 \ge \frac{1}{2}(ab + bc + ca) + \sqrt{\frac{2(a + b + c)(a^3b^3 + b^3c^3 + c^3a^3)}{(a + b)(b + c)(c + a)}}.$$

**Lời giải.** Với các số thực dương $x, y, z, u, v, \omega$, ta có:

$$(x + y)\omega + (y + z)u + (z + x)v = (x + y + z)(u + v + \omega) - (xu + yv + z\omega).$$

Biểu diễn $(x + y + z)(u + v + \omega) = \sqrt{[(x^2 + y^2 + z^2) + 2(xy + yz + zx)][(u^2 + v^2 + \omega^2) + 2(uv + v\omega + \omega u)]}$ rồi áp dụng BĐT Bunyakovsky:

$$\begin{aligned}
(x + y)\omega + (y + z)u + (z + x)v &\ge \sqrt{(x^2 + y^2 + z^2)(u^2 + v^2 + \omega^2)} + 2\sqrt{(xy + yz + zx)(uv + v\omega + \omega u)} - (xu + yv + z\omega) \\
&\ge 2\sqrt{(xy + yz + zx)(uv + v\omega + \omega u)}. \qquad (1)
\end{aligned}$$

Áp dụng (1) với $(x, y, z) = (a^3, b^3, c^3)$ và $(u, v, \omega) = \left(\dfrac{1}{b + c}, \dfrac{1}{c + a}, \dfrac{1}{a + b}\right)$:

$$\frac{b^3 + c^3}{b + c} + \frac{c^3 + a^3}{c + a} + \frac{a^3 + b^3}{a + b} \ge 2\sqrt{(a^3b^3 + b^3c^3 + c^3a^3)\left(\frac{1}{(a + b)(b + c)} + \frac{1}{(b + c)(c + a)} + \frac{1}{(c + a)(a + b)}\right)}$$

hay

$$2(a^2 + b^2 + c^2) - (ab + bc + ca) \ge 2\sqrt{\frac{2(a + b + c)(a^3b^3 + b^3c^3 + c^3a^3)}{(a + b)(b + c)(c + a)}}.$$

Chia hai vế cho $2$ ta được điều phải chứng minh. $\square$

*Nhận xét (Nguyễn Văn Mậu):* Đa số bạn đọc giải đúng theo hướng trên; tuyên dương các bạn từ Đồng Tháp, Hà Nội, Hà Tĩnh, TP. Hồ Chí Minh, Hưng Yên, Long An, Nam Định, Quảng Bình, Quảng Trị, Thanh Hóa.

### Bài T8/497

**Đề bài.** *Cho $\triangle ABC$ tâm nội tiếp $I$, trọng tâm $G$. Các tia $AG, BG, CG$ cắt $(ABC)$ tại $A_2, B_2, C_2$. Chứng minh $GA_2 + GB_2 + GC_2 \ge IA + IB + IC$.*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/501/figures/hinh-23-giai497-t8.svg' | relative_url }}" alt="Tam giác ABC nội tiếp đường tròn với trọng tâm G và các giao điểm A2, B2, C2">
<figcaption>Hình vẽ Bài T8/497.</figcaption>
</figure>

**Lời giải.** Đặt $BC = a, AC = b, AB = c$. Từ $a\overrightarrow{IA} + b\overrightarrow{IB} + c\overrightarrow{IC} = \vec{0}$, bình phương hai vế và dùng $2\overrightarrow{IA}\cdot\overrightarrow{IB} = IA^2 + IB^2 - c^2$ (tương tự cho các cặp còn lại) ta thu được:

$$aIA^2 + bIB^2 + cIC^2 = abc \Leftrightarrow \frac{IA^2}{bc} + \frac{IB^2}{ca} + \frac{IC^2}{ab} = 1.$$

Theo BĐT Schwarz: $1 = \dfrac{IA^2}{bc} + \dfrac{IB^2}{ca} + \dfrac{IC^2}{ab} \ge \dfrac{(IA + IB + IC)^2}{bc + ca + ab} \Rightarrow IA + IB + IC \le \sqrt{bc + ca + ab} \quad (1)$.

Gọi $M$ là trung điểm $BC$. Theo phương tích $MA \cdot MA_2 = MB \cdot MC = \dfrac{a^2}{4} \Rightarrow MA_2 = \dfrac{a^2}{4MA}$. Do đó theo BĐT Cauchy:

$$GA_2 = GM + MA_2 = \frac{MA}{3} + \frac{a^2}{4MA} \ge \frac{a}{\sqrt{3}}.$$

Tương tự $GB_2 \ge \dfrac{b}{\sqrt{3}}, GC_2 \ge \dfrac{c}{\sqrt{3}}$, suy ra $GA_2 + GB_2 + GC_2 \ge \dfrac{a + b + c}{\sqrt{3}} \ge \sqrt{bc + ca + ab} \ge IA + IB + IC$. Dấu bằng khi $\triangle ABC$ đều. $\square$

*Nhận xét (Hồ Quang Vinh):* Tuyên dương các bạn có lời giải đúng từ Hà Nội, Hà Tĩnh, Đồng Tháp, Long An, TP. Hồ Chí Minh.

### Bài T9/497

**Đề bài.** *Cho $f, g : [a; b] \to [a; b]$ liên tục thỏa mãn $f(g(x)) = g(f(x))$ ($a, b$ hữu hạn). Chứng minh phương trình $f(x) = g(x)$ có nghiệm.*

**Lời giải.** Xét $h(x) = f(x) - g(x)$ liên tục trên $[a; b]$. Giả sử $h(x) \ne 0$ với mọi $x \in [a; b]$. Khi đó $h(x)$ giữ nguyên dấu trên $[a; b]$.

- **TH1:** $h(x) > 0, \forall x \in [a; b]$. Vì $[a; b]$ đóng và bị chặn nên tồn tại $\varepsilon > 0$ sao cho $f(x) \ge g(x) + \varepsilon, \forall x \in [a; b]$. Ta quy nạp chứng minh $f^n(x) \ge g^n(x) + n\varepsilon \quad (*)$: đúng với $n = 1$; nếu đúng với $n = k$ thì

$$f^{k+1}(x) = f^k(f(x)) \ge g^k(f(x)) + k\varepsilon = f(g^k(x)) + k\varepsilon \ge g^{k+1}(x) + (k + 1)\varepsilon.$$

Suy ra $b \ge f^n(x) \ge g^n(x) + n\varepsilon \ge a + n\varepsilon, \forall n \in \mathbb{N}^*$, vô lí khi $n \to \infty$.

- **TH2:** $h(x) < 0, \forall x \in [a; b]$. Tương tự suy ra $a \le f^n(x) \le g^n(x) + n\varepsilon \le b + n\varepsilon$ ($\varepsilon < 0$), vô lí khi $n \to \infty$.

Vậy $f(x) = g(x)$ có nghiệm. $\square$

*Nhận xét (Trần Hữu Nam):* Ít bạn tham gia và chưa có lời giải đúng.

### Bài T10/497

**Đề bài.** *Tìm tất cả các cặp số nguyên $(m, n)$ thỏa mãn $m^5n + 2019$ và $mn^5 + 2019$ đều là lập phương của các số nguyên.*

**Lời giải.** *(Đỗ Nguyễn An Huy, 10 Toán, THPT chuyên Lê Quý Đôn, Quảng Trị).*

Với mọi $a \in \mathbb{Z}$, $a^3 \equiv 0, \pm 1 \pmod{9}$ nên $a^6 \equiv 0, 1 \pmod{9}$. Giả sử $m^5n + 2019 = a^3$ và $mn^5 + 2019 = b^3$.

- Nếu $3 \mid a$: vì $3 \mid 2019$ nên $3 \mid m^5n \Rightarrow 3 \mid m$ hoặc $3 \mid n$. Nếu $3 \mid m$ thì $27 \mid m^5n$ và $27 \mid a^3 \Rightarrow 27 \mid 2019$ (vô lí). Nếu $3 \mid n$ thì $27 \mid mn^5$ và $3 \mid b \Rightarrow 27 \mid b^3 \Rightarrow 27 \mid 2019$ (vô lí).
- Do đó $3 \nmid a$ và $3 \nmid b$, suy ra $a^3, b^3 \equiv \pm 1 \pmod{9}$. Vì $2019 \equiv 3 \pmod{9}$ nên $m^5n \equiv a^3 - 3 \equiv 5$ hoặc $7 \pmod{9}$, tương tự $mn^5 \equiv 5$ hoặc $7 \pmod{9}$.

Suy ra $(mn)^6 = (m^5n)(mn^5) \equiv 25, 35, 49 \equiv 7, 8, 4 \pmod{9}$, mâu thuẫn với $(mn)^6 \equiv 0, 1 \pmod{9}$. Vậy không tồn tại cặp $(m, n)$ nào. $\square$

*Nhận xét (Đặng Hùng Thắng):* Tuyên dương các bạn giải đúng từ TP. Hồ Chí Minh, Nghệ An, Hưng Yên, Trà Vinh, Thanh Hóa.

### Bài T11/497

**Đề bài.** *Cho $S = \{1, 2, \dots, 2019\}$ và $410$ tập con $S_1, \dots, S_{410}$ sao cho mỗi phần tử $i \in S$ thuộc đúng $40$ tập. Chứng minh tồn tại $1 \le j < k < l \le 410$ để $\lvert S_j \cap S_k \cap S_l \rvert \le 1$.*

**Lời giải.** Giả sử phản chứng $\lvert S_j \cap S_k \cap S_l \rvert \ge 2$ với mọi $1 \le j < k < l \le 410$. Đặt $a = \displaystyle\sum_{1 \le j < k < l \le 410} \lvert S_j \cap S_k \cap S_l \rvert$. Khi đó $a \ge 2C_{410}^3 = 22805840$. Mặt khác đếm theo từng phần tử $i \in S$ thì $a = 2019 \cdot C_{40}^3 = 19947720 < 2C_{410}^3$, mâu thuẫn. $\square$

*Nhận xét (Nguyễn Minh Đức):* Hai bạn có lời giải gọn gàng là Ngô Quỳnh Anh (Hà Nội) và Nguyễn Phúc Thịnh (TP. Hồ Chí Minh).

### Bài T12/497

**Đề bài.** *Cho tứ giác nội tiếp $ABCD$ có $E = AC \cap BD$. Đường tròn $(EAD)$ và $(EBC)$ cắt nhau tại $F \ne E$. Trung trực $BD, AC$ cắt $FB, FA$ tại $K, L$. Chứng minh $KL$ chia đôi $AB$.*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/501/figures/hinh-24-giai497-t12.svg' | relative_url }}" alt="Tứ giác nội tiếp ABCD với giao điểm F của (EAD) và (EBC), trung điểm M, P, Q và đường thẳng MKL">
<figcaption>Hình vẽ Bài T12/497.</figcaption>
</figure>

**Lời giải.** Gọi $M, P, Q$ lần lượt là trung điểm $AB, AC, BD$; $X, Y$ là hình chiếu của $F$ lên $AC, BD$. Dễ thấy $FX \parallel LP$ và $FY \parallel KQ$ $(1)$.

Bằng góc định hướng: $(AC, AF) \equiv (AE, AF) \equiv (DE, DF) \equiv (DB, DF) \pmod{\pi}$ và $(CA, CF) \equiv (CE, CF) \equiv (BE, BF) \equiv (BD, BF) \pmod{\pi}$, suy ra $\triangle FAC \backsim \triangle FDB$ cùng hướng $(2)$.

Từ $(1), (2)$ và định lí Thales:

$$\frac{\overline{MA}}{\overline{MB}} \cdot \frac{\overline{KB}}{\overline{KF}} \cdot \frac{\overline{LF}}{\overline{LA}} = (-1) \cdot \frac{\overline{QB}}{\overline{QY}} \cdot \frac{\overline{PX}}{\overline{PA}} = (-1)\left(-\frac{\overline{QD}}{\overline{QY}}\right)\frac{\overline{QY}}{\overline{QD}} = 1.$$

Theo định lí Menelaus, $M, K, L$ thẳng hàng. $\square$

*Nhận xét (Nguyễn Minh Hà):* Tuyên dương các bạn có lời giải tốt từ Hưng Yên, Thừa Thiên Huế, Long An, Trà Vinh, Đồng Tháp.

### Bài L1/497

**Đề bài.** *Nguồn sóng tại $O$ trên mặt nước có $f = 80\text{Hz}$, $v = 1{,}6\text{m/s}$. $\triangle OAB$ vuông tại $O$ với $OA = 9\text{cm}, OB = 12\text{cm}$. Xác định số điểm dao động cùng pha với $A$ trên đoạn $BA$.*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/501/figures/hinh-25-giai497-l1.svg' | relative_url }}" alt="Tam giác vuông OAB với đường cao OH và điểm P trên AB">
<figcaption>Hình vẽ Bài L1/497.</figcaption>
</figure>

**Lời giải.** Đường cao $OH = 7{,}2\text{cm}$, bước sóng $\lambda = \dfrac{v}{f} = 2\text{cm}$. Do $OA = 9\text{cm} = 4{,}5\lambda$ nên $A$ ngược pha với $O$. Điểm $P \in AB$ cùng pha với $A$ khi $OP = \left(k + \dfrac{1}{2}\right)\lambda$ ($k \in \mathbb{Z}$).
- Trên $AH$: $7{,}2 < 2k + 1 < 9 \Rightarrow$ không có $k$ nguyên.
- Trên $BH$: $7{,}2 < 2k + 1 \le 12 \Rightarrow 3{,}1 < k \le 5{,}5 \Rightarrow k \in \{4; 5\}$.

Vậy có $2$ điểm thỏa mãn trên đoạn $BH$. $\square$

*Nhận xét (Nguyễn Xuân Quang):* Tuyên dương các bạn giải đúng từ TP. Hồ Chí Minh và Thừa Thiên Huế.

### Bài L2/497

**Đề bài.** *Đoạn mạch $AB$ gồm $AM$ ($R$ biến trở nối tiếp cuộn cảm thuần $L$) nối tiếp $MB$ (tụ điện $C$). Điện áp $u_{AB} = U\sqrt{2}\cos\left(100\pi t - \dfrac{\pi}{3}\right)\text{(V)}$. Điều chỉnh $R$ để công suất tiêu thụ cực đại $\mathscr{P}_{\max} = 45\text{W}$, khi đó $u_{AM} = 120\sqrt{2}\cos\left(100\pi t + \dfrac{\pi}{4}\right)\text{(V)}$. Xác định điện dung $C$.*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/501/figures/hinh-26-giai497-l2.svg' | relative_url }}" alt="Sơ đồ mạch điện R-L-C (Hình a) và giản đồ vectơ (Hình b) Bài L2/497">
<figcaption>Sơ đồ mạch điện (Hình a) và giản đồ vectơ (Hình b).</figcaption>
</figure>

**Lời giải.** Khi $\mathscr{P}_{AB}$ cực đại thì $R = \lvert Z_L - Z_C \rvert$, suy ra $\widehat{NAB} = 45^\circ$. Từ độ lệch pha $\widehat{MAB} = 105^\circ \Rightarrow \widehat{MAN} = 60^\circ$.

Do đó $U_R = U_{AM}\cos 60^\circ = 60\text{(V)}$, $R = \dfrac{U_R^2}{\mathscr{P}_{\max}} = 80\,(\Omega)$, $U_L = 120\sin 60^\circ = 60\sqrt{3}\text{(V)}$, $U_C = U_L + U_R = 60(\sqrt{3} + 1)\text{(V)}$.

Suy ra $Z_C = R(\sqrt{3} + 1) \approx 218{,}6\,(\Omega)$ và $C = \dfrac{1}{\omega Z_C} \approx 15\,(\mu\text{F})$. $\square$

*Nhận xét (Đinh Thị Thái Quỳnh):* Chúc mừng các bạn từ THPT chuyên Quốc học Huế có lời giải đúng.
