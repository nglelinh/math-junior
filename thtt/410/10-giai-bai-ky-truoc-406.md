---
layout: thtt_article
title: "Giải bài kì trước (Các bài của số 406)"
slug: "10-giai-bai-ky-truoc-406"
section: "Giải bài kì trước"
author: "Tòa soạn & Các tác giả giải bài"
issue: 410
month: "08"
year: 2011
magazine_pages: "18–27"
pages: "18–27"
lang: vi
permalink: /thtt/410/10-giai-bai-ky-truoc-406/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/410/photos/header-giai-bai-ky-truoc.webp' | relative_url }}" alt="Giải bài kỳ trước">
</figure>

### Bài T1/406
*Cho $m$ là một số nguyên dương. Hãy tìm các chữ số $x$ và $y$ ($x \ne 0$) sao cho số $A = \overline{xy5} + 100m(m + 5)$ là số chính phương.*

**Lời giải.** Số $A = \overline{xy5} + 100m(m + 5)$ ($m \in \mathbb{N}^*$) chia hết cho $5$ nên có dạng $A = (10t + 5)^2 = 100t^2 + 100t + 25$ với $t \in \mathbb{N}$. Từ đó có

$$100t^2 + 100t + 25 = 100x + 10y + 5 + 100m^2 + 500m. \tag{1}$$

Do đó $10y + 5 - 25$ phải chia hết cho $100$, suy ra $y = 2$, thay vào $(1)$ được

$$t^2 + t = m^2 + 5m + x. \tag{2}$$

Đặt $t = m + v$, thay vào $(2)$ được $(m + v)^2 + m + v = m^2 + 5m + x \Leftrightarrow 2m(2 - v) = v^2 + v - x$. Đẳng thức này xảy ra với số $m$ bất kì khi và chỉ khi $v = 2$ và $x = v^2 + v = 6$. Các chữ số phải tìm là $x = 6, y = 2$. $\square$

**Nhận xét.** Tuyên dương các bạn có lời giải tốt: Phạm Quang Huy (Nam Định), Trần Thị Như Ý (Hà Tĩnh), Vũ Thị Thi, Nguyễn Thị Kiều Duyên, Trần Thị Mỹ Ninh (Quảng Ngãi). — *Việt Hải*

---

### Bài T2/406
*So sánh hai số $A$ và $B$, biết rằng $A = 4023^2$ và*

$$\frac{B}{12} = \frac{(3^4 + 3^2 + 1)(5^4 + 5^2 + 1)\dots(2011^4 + 2011^2 + 1)}{(2^4 + 2^2 + 1)(4^4 + 4^2 + 1)\dots(2010^4 + 2010^2 + 1)}.$$

**Lời giải.** Với $n \in \mathbb{N}$, ta có $n^4 + n^2 + 1 = (n^2 + 1)^2 - n^2 = (n^2 + 1 - n)(n^2 + 1 + n)$ $(*)$. Cho $n$ nhận các giá trị từ $2$ đến $2011$, đồng thời chú ý $(k + 1)^2 + 1 - (k + 1) = k^2 + 1 + k$, giản ước các nhân tử chung ta được

$$\frac{B}{12} = \frac{2011^2 + 1 + 2011}{2^2 + 1 - 2} \Rightarrow B = \frac{12(2011^2 + 1 + 2011)}{3} = 16184532.$$

Mà $A = 4023^2 = 16184529$, vậy $A < B$. $\square$

**Nhận xét.** Tuyên dương các bạn có lời giải ngắn gọn từ Phú Thọ, Vĩnh Phúc, Nam Định, Hải Phòng, Thanh Hóa, Nghệ An, Hà Tĩnh, Vĩnh Long. — *Nguyễn Xuân Bình*

---

### Bài T3/406
*Cho tam giác nhọn $ABC$. Tìm phần nguyên của*

$$M = \frac{\sin A}{\sin B + \sin C} + \frac{\sin B}{\sin C + \sin A} + \frac{\sin C}{\sin A + \sin B}.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/410/figures/10-t3-406.svg' | relative_url }}" alt="Hình vẽ Bài T3/406">
  <figcaption>Hình vẽ Bài T3/406</figcaption>
</figure>

**Lời giải.** Kẻ đường cao $AH$ và đặt $AB = c, BC = a, AC = b$. Trong $\triangle HAB$ có $AH = c\sin B$, trong $\triangle HAC$ có $AH = b\sin C$, suy ra $\sin B = \dfrac{b}{c}\sin C$. Tương tự $\sin A = \dfrac{a}{c}\sin C$. Do đó

$$\frac{\sin A}{\sin B + \sin C} = \frac{\dfrac{a}{c}\sin C}{\dfrac{b}{c}\sin C + \sin C} = \frac{a}{b + c}.$$

Tương tự suy ra $M = \dfrac{a}{b + c} + \dfrac{b}{c + a} + \dfrac{c}{a + b}$ $(*)$.
- Vì $a, b, c > 0$ nên $M > \dfrac{a}{a + b + c} + \dfrac{b}{a + b + c} + \dfrac{c}{a + b + c} = 1$ $(1)$.
- Theo BĐT tam giác $b + c > a \Rightarrow \dfrac{a}{b + c} = \dfrac{2a}{2(b + c)} < \dfrac{2a}{a + b + c}$. Cộng tương tự suy ra $M < 2$ $(2)$.

Từ $(1)$ và $(2)$ có $1 < M < 2$ nên $[M] = 1$. $\square$

**Nhận xét.** Tuyên dương các bạn có lời giải ngắn gọn, chính xác (phù hợp cấp THCS) từ Phú Thọ, Vĩnh Phúc, Hà Nam, Thanh Hóa, Nghệ An, Hà Tĩnh, TP. Hồ Chí Minh, Long An, Bà Rịa – Vũng Tàu. — *Phạm Thị Bạch Ngọc*

---

### Bài T4/406
*Giải hệ phương trình*

$$\begin{cases} 2x^2 + 3xy = 3y - 13 & (1) \\ 3y^2 + 2xy = 2x + 11. & (2) \end{cases}$$

**Lời giải.** *(Theo bạn Lê Hồng Đức, 9B, THCS Lý Nhật Quang, Đô Lương, Nghệ An).*

Rõ ràng $x = 1$ không thỏa mãn $(1)$, vậy $x \ne 1$. Hệ đã cho tương đương với

$$\begin{cases} y = \dfrac{2x^2 + 13}{3(1 - x)} \\ 3\left(\dfrac{2x^2 + 13}{3(x - 1)}\right)^2 + 2x\cdot\dfrac{2x^2 + 13}{3(1 - x)} = 2x + 11 \end{cases} \Leftrightarrow \begin{cases} y = \dfrac{2x^2 + 13}{3(1 - x)} \\ 2x^3 - 5x^2 - 86x - 136 = 0 \end{cases}$$

$$\Leftrightarrow \begin{cases} y = \dfrac{2x^2 + 13}{3(1 - x)} \\ (x + 2)(x + 4)(2x - 17) = 0 \end{cases} \Leftrightarrow (x; y) \in \left\{\left(-2; \frac{7}{3}\right), (-4; 3), \left(\frac{17}{2}; -7\right)\right\}. \quad \square$$

**Nhận xét.** Có thể cộng $(1)$ và $(2)$ được $(2x + 3y)(x + y) = 2x + 3y - 2$, và nhân $(1)$ với $2$, $(2)$ với $3$ rồi cộng lại được $(2x + 3y)^2 = 6(x + y) + 7$. Tuyên dương các bạn từ Phú Thọ, Vĩnh Phúc, Thanh Hóa, Nghệ An, Quảng Ngãi. — *Trần Hữu Nam*

---

### Bài T5/406
*Đường tròn nội tiếp trong tam giác $ABC$ ($AB \ne AC$) tiếp xúc với các cạnh $AB, BC, CA$ lần lượt tại $E, D, F$. Hạ $DP$ vuông góc với $EF$. Đường trung trực của $BC$ cắt đường thẳng $EF$ tại $Q$. Chứng minh rằng tứ giác $BPQC$ nội tiếp.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/410/figures/10-t5-406.svg' | relative_url }}" alt="Hình vẽ Bài T5/406">
  <figcaption>Hình vẽ Bài T5/406</figcaption>
</figure>

**Lời giải.** Từ $B$ và $C$, kẻ đường thẳng vuông góc với $EF$ cắt $EF$ lần lượt tại $H$ và $K$. Tam giác $AEF$ cân tại $A$ nên $\widehat{HEB} = \widehat{AEF} = \widehat{AFE} = \widehat{KFC}$, mà $\widehat{BHE} = \widehat{CKF} = 90^\circ$ nên $\triangle BHE \backsim \triangle CKF \Rightarrow \dfrac{BH}{CK} = \dfrac{BE}{CF}$, mặt khác $BE = BD; CF = CD$ nên $\dfrac{BH}{CK} = \dfrac{BD}{CD}$.

Lại có $BH \parallel DP \parallel CK$, theo định lí Thales ta có $\dfrac{BD}{CD} = \dfrac{HP}{PK}$. Suy ra $\dfrac{BH}{CK} = \dfrac{HP}{PK} \Rightarrow \triangle BHP \backsim \triangle CKP$ (c.g.c) $\Rightarrow \widehat{P_1} = \widehat{P_2}$.

Giả sử đường tròn ngoại tiếp tam giác $BCP$ cắt đường thẳng $EF$ tại $Q'$. Khi đó $\widehat{P_1} = \widehat{BCQ'}$, $\widehat{P_2} = \widehat{CBQ'}$, suy ra $\widehat{BCQ'} = \widehat{CBQ'}$ hay $Q'B = Q'C$, do đó $Q'$ nằm trên trung trực của $BC$, nghĩa là $Q' \equiv Q$. Do đó $B, P, Q, C$ cùng nằm trên một đường tròn. $\square$

**Nhận xét.** Tuyên dương các bạn có lời giải tốt từ Bắc Ninh, Vĩnh Phúc, Hà Nam, Hải Phòng, Thanh Hóa, Nghệ An, Quảng Ngãi, TP. Hồ Chí Minh, Bà Rịa – Vũng Tàu. — *Phan Thị Minh Nguyệt*

---

### Bài T6/406
*Tìm giá trị nhỏ nhất của biểu thức*

$$P = \sqrt{2x^2 + 2y^2 - 2x + 2y + 1} + \sqrt{2x^2 + 2y^2 + 2x - 2y + 1} + \sqrt{2x^2 + 2y^2 + 4x + 4y + 4}.$$

**Lời giải.** Áp dụng BĐT $(a^2 + b^2)(x^2 + y^2) \ge (ax + by)^2$:
- $2\sqrt{2x^2 + 2y^2 - 2x + 2y + 1} = \sqrt{((-x + y + 1)^2 + (x + y)^2)(3 + 1)} \ge \sqrt{3}(-x + y + 1) - (x + y)$ $(1)$.
- $2\sqrt{2x^2 + 2y^2 + 2x - 2y + 1} = \sqrt{((x - y + 1)^2 + (x + y)^2)(3 + 1)} \ge \sqrt{3}(x - y + 1) - (x + y)$ $(2)$.
- $2\sqrt{2x^2 + 2y^2 + 4x + 4y + 4} = 2\sqrt{(x + y + 2)^2 + (x - y)^2} \ge 2(x + y + 2)$ $(3)$.

Cộng theo vế $(1), (2), (3)$ ta được $2P \ge 4 + 2\sqrt{3} \Rightarrow P \ge 2 + \sqrt{3}$. Đẳng thức xảy ra khi và chỉ khi $x = y = -\dfrac{1}{2\sqrt{3}}$. Vậy $\min P = 2 + \sqrt{3}$. $\square$

**Nhận xét.** Tuyên dương các bạn có lời giải tốt từ Thanh Hóa, Nghệ An, Đà Nẵng, Đồng Nai, Phú Yên, Đồng Tháp, Cà Mau. — *Nguyễn Anh Dũng*

---

### Bài T7/406
*Giải phương trình $f(g(x)) + g(2 + f(x)) = 23$, trong đó $f(x) = \dfrac{x^2}{2} - 4x + 9$ và $g(x) = \begin{cases} 14 & \text{khi } x \ge 3 \\ 2^x + \dfrac{12}{5 - x} & \text{khi } x < 3. \end{cases}$*

**Lời giải.** Ta có $f(x) = \dfrac{1}{2}(x - 4)^2 + 1 \ge 1 \Rightarrow 2 + f(x) \ge 3, \; \forall x \in \mathbb{R}$, suy ra $g(2 + f(x)) = 14, \; \forall x \in \mathbb{R}$. Phương trình trở thành

$$f(g(x)) = 9 \Leftrightarrow \frac{1}{2}(g(x))^2 - 4g(x) + 9 = 9 \Leftrightarrow g(x) = 0 \text{ hoặc } g(x) = 8.$$

- Vì $g(x) > 0, \; \forall x \in \mathbb{R}$ nên $g(x) = 0$ vô nghiệm.
- Xét $g(x) = 8$ (chỉ cần xét $x < 3$). Ta có $g'(x) = 2^x\ln 2 + \dfrac{12}{(5 - x)^2} > 0, \; \forall x < 3$ nên $g(x)$ đồng biến trên $(-\infty; 3)$, suy ra phương trình có tối đa một nghiệm. Dễ thấy $x = 2$ là nghiệm.

Vậy phương trình có nghiệm duy nhất $x = 2$. $\square$

**Nhận xét.** Tuyên dương các bạn có lời giải tốt từ Vĩnh Phúc, Hà Nội, Thanh Hóa, Hà Tĩnh, Nghệ An, Bến Tre, Cà Mau, Bình Định, Yên Bái. — *Nguyễn Thanh Hồng*

---

### Bài T8/406
*Cho tam giác $ABC$. Gọi $h_a, h_b, h_c$ lần lượt là độ dài các đường cao kẻ từ đỉnh $A, B, C$; $R, r$ lần lượt là bán kính đường tròn ngoại tiếp, nội tiếp của tam giác $ABC$. Chứng minh rằng*

$$h_a + h_b + h_c - 9r \le 2(R - 2r).$$

**Lời giải.** **Bổ đề.** *Giả sử $I, H$ thứ tự là tâm đường tròn nội tiếp, trực tâm tam giác $ABC$, $p$ là nửa chu vi thì*

$$IH^2 = 4R^2 + 4Rr + 3r^2 - p^2. \tag{1}$$

*Chứng minh.* Từ $a\overrightarrow{IA} + b\overrightarrow{IB} + c\overrightarrow{IC} = \vec{0}$ suy ra $(a + b + c)\overrightarrow{IH} = a\overrightarrow{AH} + b\overrightarrow{BH} + c\overrightarrow{CH}$. Bình phương vô hướng hai vế và rút gọn (nhờ $AH^2 = 4R^2 - a^2$, $a^3 + b^3 + c^3 = 2p(p^2 - 3r^2 - 6Rr)$, $abc = 4pRr$) ta thu được $(1)$.

Trở lại bài **T8/406**, BĐT cần chứng minh tương đương với $R(h_a + h_b + h_c) - 9Rr \le 2(R^2 - 2Rr)$ $(2)$. Vì $R\cdot h_a = \dfrac{bc}{2}$ nên $R(h_a + h_b + h_c) = \dfrac{1}{2}(ab + bc + ca) = \dfrac{1}{2}(p^2 + r^2 + 4Rr)$. Vậy $(2) \Leftrightarrow p^2 + r^2 \le 4R^2 + 6Rr$ $(3)$. Từ bổ đề và $IH^2 \ge 0$ có $p^2 + r^2 \le 4R^2 + 4Rr + 4r^2 \le 4R^2 + 6Rr$ (do $R \ge 2r$). Đẳng thức xảy ra khi và chỉ khi tam giác $ABC$ đều. $\square$

**Nhận xét.** Tuyên dương các bạn có lời giải đúng và gọn từ Hà Nội, Bắc Ninh, Nam Định, Thái Bình, Nghệ An, Hà Tĩnh, Quảng Nam, Đồng Nai. — *Hồ Quang Vinh*

---

### Bài T9/406
*Cho tứ giác lồi $ABCD$. Gọi $O$ là giao điểm hai đường chéo $AC$ và $BD$. Các đường tròn ngoại tiếp các tam giác $ABC, ACD$ theo thứ tự cắt lại các tia $OD, OB$ tại $E, F$. Chứng minh rằng tứ giác $ABCD$ ngoại tiếp khi và chỉ khi tứ giác $AECF$ ngoại tiếp.*

**Lời giải. Cách 1.** Sử dụng bổ đề quen thuộc: *Nếu tứ giác $ABCD$ ngoại tiếp $(I)$ với các tiếp điểm $M, N, P, Q$ trên $AB, BC, CD, DA$ và $O = AC \cap BD$ thì $\dfrac{OA}{OC} = \dfrac{MA}{MC}$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/410/figures/10-t9-406-h1.svg' | relative_url }}" alt="Hình 1 — Lời giải Cách 1 Bài T9/406">
  <figcaption>Hình 1</figcaption>
</figure>

Đặt $AM = AQ = x$, $BM = BN = y$, $CN = CP = z$, $DP = DQ = t$. Từ các cặp tam giác đồng dạng $\triangle OAE \backsim \triangle OBC$, $\triangle OCE \backsim \triangle OBA$, $\triangle OAF \backsim \triangle ODC$, $\triangle OCF \backsim \triangle ODA$ suy ra

$$AE = \frac{OA}{OB}\cdot CB, \quad CE = \frac{OC}{OB}\cdot AB, \quad AF = \frac{OA}{OD}\cdot CD, \quad CF = \frac{OC}{OD}\cdot AD.$$

Từ đồng nhất thức $(y + z) + \dfrac{z}{x}\cdot\dfrac{y}{t}(t + x) = \dfrac{z}{x}(x + y) + \dfrac{y}{t}(z + t)$ kết hợp bổ đề suy ra $\dfrac{OA}{OB}CB + \dfrac{OC}{OD}AD = \dfrac{OC}{OB}AB + \dfrac{OA}{OD}CD \Leftrightarrow AE + CF = AF + CE$. Vậy $AECF$ ngoại tiếp. Chiều đảo hoàn toàn tương tự. $\square$

**Cách 2.** *(Theo bạn Ong Thế Phương, 10T, THPT chuyên Lương Thế Vinh, Đồng Nai).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/410/figures/10-t9-406-h2.svg' | relative_url }}" alt="Hình 2 — Lời giải Cách 2 Bài T9/406">
  <figcaption>Hình 2</figcaption>
</figure>

Dùng hai bổ đề: (1) $ABCD$ ngoại tiếp $\Leftrightarrow$ tiếp điểm hai đường tròn nội tiếp $\triangle ABD, \triangle CBD$ trên $BD$ trùng nhau; (2) nếu đường tròn nội tiếp $\triangle ABC$ tiếp xúc $BC$ tại $T$ thì $\dfrac{TB}{TC} = \dfrac{\cot(B/2)}{\cot(C/2)}$. Gọi $M, N$ là tiếp điểm đường tròn nội tiếp $\triangle BAC, \triangle DAC$ trên $AC$; $P, Q$ là tiếp điểm đường tròn nội tiếp $\triangle AEF, \triangle CEF$ trên $EF$. Nhờ các góc nội tiếp bằng nhau giữa hai tứ giác nội tiếp $ABCE$ và $ADCF$, suy ra $M \equiv N \Leftrightarrow \dfrac{\cot\widehat{CAB}}{\cot\widehat{ACB}} = \dfrac{\cot\widehat{CAD}}{\cot\widehat{ACD}} \Leftrightarrow \dfrac{\cot\widehat{AEF}}{\cot\widehat{AFE}} = \dfrac{\cot\widehat{CEF}}{\cot\widehat{CFE}} \Leftrightarrow P \equiv Q \Leftrightarrow AECF$ ngoại tiếp. $\square$

**Nhận xét.** Chỉ có 7 bạn giải đúng: Ong Thế Phương, Dương Quốc Khánh, Phạm Vũ Minh (Đồng Nai), Trần Đăng Phúc (Hà Nội), Nguyễn Chí Linh (Hà Nam), Hồ Diên Phúc (Nghệ An), Lê Thị Minh Thảo (Bến Tre). — *Nguyễn Minh Hà*

---

### Bài T10/406
*Cho dãy số $(u_n)$ được xác định bởi $u_1 = a$ và $u_{n+1} = \dfrac{k + u_n}{1 - u_n}$ ($k > 0$) với mọi $n \in \mathbb{N}^*$. Biết rằng $u_{13} = u_1$. Hãy tìm tất cả các giá trị của $k$.*

**Lời giải.** Ta viết $\dfrac{u_{n+1}}{\sqrt{k}} = \dfrac{\sqrt{k} + \dfrac{u_n}{\sqrt{k}}}{1 - \sqrt{k}\cdot\dfrac{u_n}{\sqrt{k}}}$. Đặt $\sqrt{k} = \tan\alpha$, $\dfrac{a}{\sqrt{k}} = \tan\beta$ ($0 < \alpha < \dfrac{\pi}{2}; -\dfrac{\pi}{2} < \beta < \dfrac{\pi}{2}$). Bằng quy nạp có $\dfrac{u_n}{\sqrt{k}} = \tan((n - 1)\alpha + \beta)$. Do đó $u_{13} = u_1 \Leftrightarrow \tan(12\alpha + \beta) = \tan\beta \Leftrightarrow 12\alpha = l\pi$ ($l \in \mathbb{Z}$). Vì $0 < \alpha < \dfrac{\pi}{2}$ nên $l \in \{1, 2, 3, 4, 5\}$, từ đó

$$k \in \left\{7 - 4\sqrt{3},\; \frac{1}{3},\; 1,\; 3,\; 7 + 4\sqrt{3}\right\}. \quad \square$$

**Nhận xét.** Tuyên dương các bạn có lời giải tốt từ Bắc Giang, Hà Nội, Hà Nam, Thái Bình, Thanh Hóa, Hà Tĩnh, Đà Nẵng, TP. Hồ Chí Minh, Đồng Nai. — *Nguyễn Minh Đức*

---

### Bài T11/406
*Cho dãy số $(x_n)$ được xác định như sau: $x_1 = 0$, $x_{n+1} = \left(\dfrac{1}{27}\right)^{x_n}$ với mọi $n \in \mathbb{N}^*$. Chứng minh rằng dãy số $(x_n)$ có giới hạn hữu hạn và tìm giới hạn đó.*

**Lời giải.** Hàm $f(x) = \left(\dfrac{1}{27}\right)^x$ nghịch biến trên $[0, +\infty)$ và $0 \le x_n \le 1$. Ta có $x_1 = 0, x_2 = 1, x_3 = \dfrac{1}{27}$ nên $x_1 \le x_3$ và $x_4 \le x_2$. Bằng quy nạp chứng minh được $x_{2n-1} \le x_{2n+1}$ (dãy con lẻ tăng) và $x_{2n+2} \le x_{2n}$ (dãy con chẵn giảm) trong $[0; 1]$, nên tồn tại $a = \lim x_{2n}$, $b = \lim x_{2n-1}$. Khi đó $a = f(f(a)) = \left(\dfrac{1}{27}\right)^{(1/27)^a} \Rightarrow a = \dfrac{1}{3}$, tương tự $b = \dfrac{1}{3}$. Vậy $\displaystyle\lim_{n \to +\infty} x_n = \dfrac{1}{3}$. $\square$

**Nhận xét.** Tuyên dương các bạn có lời giải đúng từ Phú Thọ, Vĩnh Phúc, Bắc Ninh, Bắc Giang, Hà Nội, Hà Nam, Nam Định, Hải Phòng, Quảng Ninh, Hưng Yên, Thái Bình, Thanh Hóa, Nghệ An, Hà Tĩnh, Bình Định, Quảng Ngãi, Quảng Nam, Bến Tre, Phú Yên. — *Nguyễn Văn Mậu*

---

### Bài T12/406
*Cho tập hợp $X = \{0, 1, 2, 3, \dots, n\}$ với $n$ là số nguyên dương. Với $x = (x_1, x_2, x_3), y = (y_1, y_2, y_3) \in X^3$, ta nói $xRy$ nếu $x_k \le y_k$ với $k = 1, 2, 3$. Hãy xác định số nguyên dương nhỏ nhất $p$ sao cho với bất kì tập con $A$ có $p$ phần tử nào của $X^3$ đều có tồn tại $x, y \in A$ mà $xRy$ hoặc $yRx$.*

**Lời giải.** Với $x = (x_1, x_2, x_3)$, đặt $s(x) = x_1 + x_2 + x_3$ và $A_k = \{a \in X^3 \mid s(a) = k\}$ ($k = 0, \dots, 3n$). Mỗi $A_k$ là một phản xích (loại $F$). Đặt $r = \left[\dfrac{n}{2}\right]$, tập $A_{n+r}$ có số phần tử lớn nhất, kí hiệu $q = |A_{n+r}| = C_{n+r+2}^2 - 3C_{r+1}^2$.

Ta xây dựng một phân hoạch của $X^3$ thành đúng $q$ xích (loại $T$): đặt $B_k = \{(k, a) \mid n - k \ge a \in X\} \cup \{(a, n - k) \mid k \le a \in X\}$; với $k = 0, \dots, r$ và $j = 0, \dots, n$ đặt $B_{kj} = \{(a, b, j) \mid (a, b) \in B_k\}$ (có $(n + 1)(r + 1)$ xích), và với $k = r + 1, \dots, n$ và $(a, b)$ tương ứng tạo $(n - r)^2$ xích. Tổng số xích là $d = (n - r)^2 + (n + 1)(r + 1) = q$.

Theo nguyên lí Dirichlet, mọi tập $A \subset X^3$ có $|A| \ge q + 1$ đều chứa hai phần tử thuộc cùng một xích. Đáp số:

$$p = C_{n+r+2}^2 - 3C_{r+1}^2 + 1 \quad \text{với } r = \left[\frac{n}{2}\right]. \quad \square$$

**Nhận xét.** Đây là bài toán khó và rất tiếc không có bạn nào giải đúng. — *Đặng Hùng Thắng*

---

### Bài L1/406
*Bạn An nhìn thấy quả táo chín trên cành cây. Với thẳng cánh tay lên cao, An vẫn còn thiếu $40\,\text{cm}$. An liền hạ thấp người xuống $30\,\text{cm}$ rồi bật nhảy lên bứt được táo. Tính giá trị tối thiểu của lực $F$ mà An tác dụng xuống mặt đất và công suất trung bình tương ứng, biết $m = 50\,\text{kg}$, $g = 9{,}8\,\text{m/s}^2$.*

**Lời giải.** Để bứt được táo, vận tốc rời đất phải thỏa $v \ge \sqrt{2gh}$ $(1)$. Áp dụng định lí động năng trong giai đoạn bật nhảy trên quãng đường $s$:

$$\frac{mv^2}{2} = (F - mg)s \Rightarrow F = \frac{mv^2}{2s} + mg \ge \frac{mgh}{s} + mg.$$

Với $h = 40\,\text{cm}$, $s = 30\,\text{cm}$, $m = 50\,\text{kg}$, $g = 9{,}8\,\text{m/s}^2$, tính được $F_{\min} = 1143\,\text{N}$. Công suất trung bình trong thời gian bật nhảy: $P = F_{\min}\cdot v_{tb} = F_{\min}\cdot\dfrac{v}{2} \approx 1600\,\text{W}$. $\square$

**Nhận xét.** Các bạn giải đúng: Đinh Ngọc Hải (Hà Nam), Nguyễn Văn Đức (Hưng Yên), Phan Nguyễn Thanh Sơn (Nghệ An). — *Nguyễn Xuân Quang*

---

### Bài L2/406
*Cho mạch điện như hình vẽ: $U_{AB} = 16\,\text{V}$, đèn Đ loại $3\,\text{V} - 3\,\text{W}$, $r = 2\,\Omega$, $R_2 = 4\,\Omega$, $R_3$ là biến trở, ampe kế A lí tưởng, vôn kế V có điện trở rất lớn.*
*a) Đèn Đ sáng bình thường, vôn kế V có cực dương mắc vào $M$ và chỉ $5\,\text{V}$. Tìm $R_1, R_3$ và số chỉ ampe kế.*
*b) Thay đèn Đ bằng điện trở có cùng giá trị. Tìm $R_3$ để công suất tiêu thụ trên $R_3$ lớn nhất, tính giá trị lớn nhất đó và số chỉ vôn kế khi đó.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/410/figures/10-l2-406.svg' | relative_url }}" alt="Sơ đồ mạch điện Bài L2/406">
  <figcaption>Sơ đồ mạch điện Bài L2/406</figcaption>
</figure>

**Lời giải.** a) Dòng qua đèn $I_D = \dfrac{P_D}{U_D} = 1\,(\text{A})$. Ta có $U_{MB} = U_{MN} + U_{NB} = 5 + 3 = 8\,(\text{V})$, nên $I_2 = \dfrac{U_{MB}}{R_2} = 2\,(\text{A})$, số chỉ ampe kế $I = I_D + I_2 = 3\,(\text{A})$.

Hiệu điện thế trên $r$: $U_r = rI = 6\,(\text{V}) \Rightarrow U_{PB} = 16 - 6 = 10\,(\text{V})$. Suy ra $R_1 + R_2 = \dfrac{U_{PB}}{I_2} = 5\,(\Omega) \Rightarrow R_1 = 1\,(\Omega)$. Điện trở đèn $R_D = \dfrac{U_D^2}{P_D} = 3\,(\Omega)$, và $R_3 + R_D = \dfrac{U_{PB}}{I_D} = 10\,(\Omega) \Rightarrow R_3 = 7\,(\Omega)$.

b) Điện trở nhánh song song $R = \dfrac{5(R_3 + 3)}{R_3 + 8}$, điện trở toàn mạch $r + R = \dfrac{7R_3 + 31}{R_3 + 8}$. Dòng mạch chính $I = \dfrac{16(R_3 + 8)}{7R_3 + 31}$ và $I_D = \dfrac{5I}{8 + R_3} = \dfrac{80}{31 + 7R_3}$. Công suất trên $R_3$:

$$\mathcal{P}_3 = R_3 I_D^2 = \frac{6400 R_3}{(31 + 7R_3)^2} = \frac{6400}{\left(7\sqrt{R_3} + \dfrac{31}{\sqrt{R_3}}\right)^2}.$$

Theo BĐT Cauchy, $\mathcal{P}_3$ cực đại khi $7\sqrt{R_3} = \dfrac{31}{\sqrt{R_3}} \Leftrightarrow R_3 = \dfrac{31}{7} \approx 4{,}43\,(\Omega)$, lúc đó $\mathcal{P}_{3\max} \approx 7{,}37\,\text{W}$. Khi ấy $I_D \approx 1{,}29\,\text{A}$, $I_2 = \dfrac{I_D(R_3 + R_D)}{R_1 + R_2} \approx 1{,}92\,\text{A}$, nên số chỉ vôn kế là $U_{MN} = R_2 I_2 - R_D I_D \approx 4 \cdot 1{,}92 - 3 \cdot 1{,}29 = 3{,}81\,(\text{V})$. $\square$

**Nhận xét.** Tuyên dương các bạn có lời giải tốt từ Bắc Ninh, Hà Nam, Nam Định, Thái Bình, Hưng Yên, Thanh Hóa, Nghệ An, Hà Tĩnh, Quảng Trị, Tiền Giang, Đồng Tháp. — *Nguyễn Văn Thuận*
