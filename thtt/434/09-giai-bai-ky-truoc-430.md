---
layout: thtt_article
title: "Giải bài kì trước (Các bài của số 430)"
slug: "09-giai-bai-ky-truoc-430"
section: "Giải bài kì trước"
author: "Các cộng tác viên TH&TT"
issue: 434
month: "8"
year: 2013
magazine_pages: "18–26"
pages: "18–26"
lang: vi
permalink: /thtt/434/09-giai-bai-ky-truoc-430/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/434/photos/header-giai-bai-ky-truoc.webp' | relative_url }}" alt="Giải bài kì trước số 430">
</figure>

### ★ Bài T1/430.
*Hỏi có tồn tại các số tự nhiên $x, y, z$ thỏa mãn $5x^2 + 2016^{y+1} = 2017^z$ hay không?*

**Lời giải.** Xét modulo $3$: $2016^{y+1} \equiv 0 \pmod{3}$ và $2017^z = (3k+1)^z \equiv 1 \pmod{3}$, nên $5x^2 \equiv 1 \pmod{3}$ (1). Mặt khác mọi số chính phương $x^2$ chỉ có thể đồng dư $0$ hoặc $1 \pmod{3}$, suy ra $5x^2 \equiv 0$ hoặc $2 \pmod{3}$ (2). Từ (1) và (2) suy ra vô nghiệm. $\blacksquare$ *(Việt Hải)*

---

### ★ Bài T2/430.
*Cho $\triangle ABC$ vuông tại $A$. Lấy điểm $O$ nằm trong tam giác sao cho $\widehat{ABO} = 30^\circ$, $OA = OC$, và điểm $E \in BC$ sao cho $\widehat{EOB} = 60^\circ$. Biết $CO$ đi qua trung điểm $I$ của $AE$, tính các góc của $\triangle ABC$.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/434/figures/fig-09-t2-430.svg' | relative_url }}" alt="Hình vẽ lời giải Bài T2/430">
</figure>

Kẻ đường thẳng qua $A$ song song với $OE$ cắt $CO$ tại $K$. Trên tia $OE$ lấy $D$ với $OD = OB$. Vì $\widehat{BOD} = 2\widehat{ABO} = 60^\circ$ nên $\triangle BOD$ đều, suy ra $\widehat{OBD} = 60^\circ \Rightarrow \widehat{ABD} = 90^\circ \Rightarrow AC // BD$. Đường trung trực của $AC$ đi qua $O$ cắt $BD$ tại $H$; ta có $\widehat{HOB} = \widehat{OBA} = 30^\circ$ nên $OH$ cũng là trung trực của $BD$, dẫn đến $CD // AB$ và $AC = BD = OB$ (1).

Hai tam giác $ACK$ và $OBE$ có $AC = OB$, $\widehat{CAK} = \widehat{ODB} = \widehat{BOE} = 60^\circ$ và $AK = OE$ (do $\triangle AKI = \triangle EOI$), nên $\triangle ACK = \triangle OBE$ (c.g.c), suy ra $\widehat{AKC} = \widehat{OEB}$ (2). Lại có $\widehat{AKC} = \widehat{KOE}$ (so le trong) (3), nên $\widehat{CEO} = \widehat{COE}$, tức $\triangle COE$ cân tại $C$.

- Nếu $AB > OB$ thì $\widehat{AOB} > \widehat{OAB} \Rightarrow \widehat{AOB} > 75^\circ \Rightarrow \widehat{BAO} < 75^\circ$ (4). Mặt khác $AB > OB = AC \Rightarrow \widehat{ABC} < 45^\circ \Rightarrow \widehat{OBE} < 15^\circ$. Nhưng $\widehat{OAC} = \widehat{OCA} = \widehat{KCA} = \widehat{EBO} < 15^\circ$, suy ra $\widehat{BAO} > 75^\circ$ (5), mâu thuẫn với (4).
- Trường hợp $AB < OB$ suy ra mâu thuẫn tương tự.

Vậy $AB = OB = AC$, do đó $\triangle ABC$ vuông cân tại $A$ ($\widehat{A} = 90^\circ, \widehat{B} = \widehat{C} = 45^\circ$). $\blacksquare$ *(Nguyễn Xuân Bình)*

---

### ★ Bài T3/430.
*Tìm các số tự nhiên $x, y$ thỏa mãn $5^x = y^4 + 4y + 1$ (1).*

**Lời giải.** Vì $5^x$ lẻ nên $y^4+4y+1$ lẻ, kéo theo $y$ chẵn, do đó $y^4 \;\vdots\; 8$ và $4y \;\vdots\; 8$. Suy ra $5^x \equiv 1 \pmod{8}$ (2). Nếu $x = 2k+1$ lẻ thì $5^x = 25^k \cdot 5 \equiv 5 \pmod{8}$, trái với (2). Vậy $x = 2k$ chẵn, nên $y^4 + 4y + 1 = (5^k)^2$ là số chính phương.
- Với $y > 2$: $(y^2)^2 < y^4 + 4y + 1 < y^4 + 2y^2 + 1 = (y^2+1)^2$ (loại).
- Thử $y \in \{0, 1, 2\}$: thu được $(x; y) = (0; 0)$ và $(2; 2)$. $\blacksquare$ *(Trần Hữu Nam)*

---

### ★ Bài T4/430.
*Giải hệ phương trình*

$$\begin{cases} x + \sqrt{y-2} + \sqrt{4-z} = y^2 - 5z + 11 \\ y + \sqrt{z-2} + \sqrt{4-x} = z^2 - 5x + 11 \\ z + \sqrt{x-2} + \sqrt{4-y} = x^2 - 5y + 11. \end{cases}$$

**Lời giải.** Điều kiện $x, y, z \in [2; 4]$.
- *Cách 1:* Nhân $2$ vào mỗi phương trình rồi cộng vế theo vế, đưa về tổng các bình phương không âm:
  $$2(x-3)^2 + 2(y-3)^2 + 2(z-3)^2 + \sum_{\text{cyc}} (\sqrt{x-2}-1)^2 + \sum_{\text{cyc}} (\sqrt{4-x}-1)^2 = 0.$$
  Suy ra $x = y = z = 3$.
- *Cách 2:* Cộng trực tiếp ba phương trình được
  $$\sum_{\text{cyc}} (\sqrt{x-2} + \sqrt{4-x}) = \sum_{\text{cyc}} (x^2 - 6x + 11).$$
  Do $(\sqrt{x-2}+\sqrt{4-x})^2 \le 2(x-2+4-x) = 4 \Rightarrow \text{VT} \le 6$, trong khi $x^2-6x+11 = (x-3)^2+2 \ge 2 \Rightarrow \text{VP} \ge 6$. Đẳng thức xảy ra khi và chỉ khi $x = y = z = 3$. $\blacksquare$ *(Phạm Thị Bạch Ngọc)*

---

### ★ Bài T5/430.
*Cho đoạn $AB = 2a$ có trung điểm $O$. Trên cùng nửa mặt phẳng bờ $AB$, vẽ nửa đường tròn $(O)$ đường kính $AB$ và nửa đường tròn $(O')$ đường kính $AO$. Điểm $M \in (O')$ ($M \ne A, O$); tia $OM$ cắt $(O)$ tại $C$; $CA$ cắt $(O')$ tại $D \ne A$; tiếp tuyến tại $C$ của $(O)$ cắt tia $OD$ tại $E$. Tìm vị trí điểm $M$ để $ME // AB$.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/434/figures/fig-09-t5-430.svg' | relative_url }}" alt="Hình vẽ lời giải Bài T5/430">
</figure>

Vì $\triangle AOC$ cân tại $O$ và $OD \perp AC$ nên $OD$ phân giác $\widehat{AOC}$, tức $\widehat{AOE} = \widehat{EOM}$ (1). Nếu $ME // AB$ thì $\widehat{AOE} = \widehat{OEM}$ (2). Từ (1) và (2) suy ra $\triangle EMO$ cân tại $M$, nên $ME = MO$. Hai tam giác $OEC$ và $OEA$ bằng nhau (c.g.c) nên $\widehat{OAE} = \widehat{OCE} = 90^\circ$, tức $EA \perp AO$.

Hạ $MP \perp AB$; tứ giác $EMPA$ là hình chữ nhật nên $AP = EM = MO = x > 0$. Trong tam giác vuông $AMO$ có $OM^2 = OP \cdot PA \Leftrightarrow x^2 = a(a-x) \Leftrightarrow x^2 + ax - a^2 = 0 \Leftrightarrow x = \dfrac{\sqrt{5}-1}{2}a$. Vậy $M \in (O')$ sao cho $MO = \dfrac{\sqrt{5}-1}{2}a$. $\blacksquare$ *(Nguyễn Thanh Hồng)*

---

### ★ Bài T6/430.
*Cho tứ giác $ABCD$ có $AC = BD$ và $AC \perp BD$. Dựng ra phía ngoài các tam giác $AMB, BNC, CPD, DQA$ đồng dạng cùng hướng. Gọi $O_1, O_2, O_3, O_4$ là trung điểm của $MN, NP, PQ, QM$. Chứng minh $O_1O_2O_3O_4$ là hình vuông.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/434/figures/fig-09-t6-430.svg' | relative_url }}" alt="Hình vẽ lời giải Bài T6/430">
</figure>

**Bổ đề:** Nếu $X, Y, Z, T$ thuộc các cạnh $AB, BC, CD, DA$ sao cho $\dfrac{AX}{AB} = \dfrac{BY}{BC} = \dfrac{CZ}{CD} = \dfrac{DT}{DA}$ thì $R_{90^\circ}(\overrightarrow{XZ}) = \overrightarrow{YT}$, suy ra $XZ = YT$ và $XZ \perp YT$.

*Áp dụng:* Dựng $QS, MR // AC$; $NS, PR // BD$; hạ các đường cao $MM_1, NN_1, PP_1, QQ_1$ xuống $AB, BC, CD, DA$ và $M_1M'_1, P_1P'_1 \perp PR$; $N_1N'_1, Q_1Q'_1 \perp QS$. Do đồng dạng ta có

$$\frac{MM_1}{AB} = \frac{NN_1}{BC} = \frac{PP_1}{CD} = \frac{QQ_1}{DA} = k, \qquad \frac{AM_1}{AB} = \frac{BN_1}{BC} = \frac{CP_1}{CD} = \frac{DQ_1}{DA}.$$

Theo Bổ đề, $M_1P_1 = N_1Q_1 \Rightarrow M'_1P'_1 = N'_1Q'_1$. Mặt khác $PP'_1 + M'_1R = k(CD\cos\widehat{C_1} + AB\cos\widehat{A_1}) = k \cdot AC$ và $QQ'_1 + N'_1S = k(DA\cos\widehat{D_1} + BC\cos\widehat{B_1}) = k \cdot BD$. Vì $AC = BD$ nên $RP = QS$ và tương tự $MR = SN$. Xét phép quay $90^\circ$ tác động lên $\overrightarrow{MP} = \overrightarrow{MR} + \overrightarrow{RP}$ biến thành $\overrightarrow{NS} + \overrightarrow{SQ} = \overrightarrow{QN}$, suy ra $MP \perp QN$ và $MP = QN$. Do đó tứ giác trung điểm $O_1O_2O_3O_4$ là hình vuông. $\blacksquare$ *(Hồ Quang Vinh)*

---

### ★ Bài T7/430.
*Tìm công thức tính số các số tự nhiên chia hết cho $3$ gồm $2013$ chữ số lập từ tập $X = \{3; 5; 7; 9\}$.*

**Lời giải.** Gọi $S_n$ (tương ứng $P_n$) là số các số tự nhiên có $n$ chữ số lấy từ $X$ chia hết (tương ứng không chia hết) cho $3$. Ta có $S_1 = 2$ và $S_n + P_n = 4^n$. Với mỗi số $A$ gồm $n$ chữ số: nếu $A \;\vdots\; 3$ thì có $2$ cách nối thêm ($3$ hoặc $9$); nếu $A \equiv 1 \pmod 3$ nối thêm $5$; nếu $A \equiv 2 \pmod 3$ nối thêm $7$. Do đó $S_{n+1} = 2S_n + P_n \Rightarrow S_{n+1} - S_n = 4^n$. Cộng dồn ta thu được

$$S_n = 2 + \sum_{k=1}^{n-1} 4^k = \frac{4^n + 2}{3} \implies S_{2013} = \frac{4^{2013} + 2}{3}. \blacksquare$$

*(Nguyễn Anh Dũng)*

---

### ★ Bài T8/430.
*Giải phương trình $\log_2 x = \log_{5-x} 3$.*

**Lời giải.** Điều kiện $0 < x < 5, x \ne 4$. Đặt $t = \log_2 x$ ($t \ne 0$ vì $x = 1$ không phải nghiệm). Khi đó $x = 2^t$ và $\log_3(5-x) = \dfrac{1}{t} \Leftrightarrow 3^{1/t} + 2^t - 5 = 0$ (1). Nếu $t < 0$ thì $\text{VT}(1) < -3 < 0$, nên $t > 0$. Xét $f(t) = 3^{1/t} + 2^t - 5$ trên $(0; +\infty)$:

$$f''(t) = \left(\frac{\ln^2 3}{t^4} + \frac{2\ln 3}{t^3}\right)3^{1/t} + 2^t\ln^2 2 > 0, \quad \forall t > 0.$$

Do đó $f(t) = 0$ có tối đa $2$ nghiệm trên $(0; +\infty)$. Nhận thấy $t = 1$ và $t = \log_2 3$ là hai nghiệm, suy ra $x = 2$ và $x = 3$. $\blacksquare$ *(Tạ Ngọc Trí)*

---

### ★ Bài T9/430.
*Cho $4026$ số nguyên dương $a_1, \dots, a_{2013}, b_1, \dots, b_{2013}$ với $b_k > 1$. Chứng minh tồn tại số nguyên dương $n \le \left(\prod_{i=1}^{2013} a_i\right)\left(\prod_{i=1}^{2013} b_i\right) + 1$ sao cho $a_k b_k^n + 1$ là hợp số với mọi $k \in \{1, \dots, 2013\}$.*

**Lời giải.** Với mỗi $k$, chọn một ước nguyên tố $p_k$ của $a_k b_k + 1$ và đặt $n = 1 + \prod_{i=1}^{2013}(p_i - 1)$. Vì $p_i - 1 \le a_i b_i$ nên $n \le \left(\prod a_i\right)\left(\prod b_i\right) + 1$. Do $(b_k, p_k) = 1$, theo Định lí Fermat nhỏ $b_k^{p_k - 1} \equiv 1 \pmod{p_k} \Rightarrow b_k^n \equiv b_k \pmod{p_k}$, suy ra $a_k b_k^n + 1 \equiv a_k b_k + 1 \equiv 0 \pmod{p_k}$. Mặt khác $a_k b_k^n + 1 > a_k b_k + 1 \ge p_k$, nên $a_k b_k^n + 1$ là hợp số. $\blacksquare$ *(Nguyễn Văn Mậu)*

---

### ★ Bài T10/430.
*Cho $a, b, c \in \left[0; \dfrac{1}{2}\right]$ thỏa mãn $a + b + c = 1$. Chứng minh $a^3 + b^3 + c^3 + 4abc \le \dfrac{9}{32}$.*

**Lời giải.** Vì $a \le \dfrac{1}{2}$ nên $\left(a - \dfrac{1}{4}\right)^2\left(a - \dfrac{1}{2}\right) \le 0 \Leftrightarrow a^3 \le a^2 - \dfrac{5}{16}a + \dfrac{1}{32}$. Cộng ba bất đẳng thức tương tự với $a+b+c = 1$:

$$a^3+b^3+c^3 \le (a^2+b^2+c^2) - \frac{5}{16} + \frac{3}{32} = \frac{25}{32} - 2(ab+bc+ca).$$

Suy ra

$$a^3+b^3+c^3+4abc \le \frac{25}{32} + \frac{1}{2}(2a-1)(2b-1)(2c-1) - (a+b+c) + \frac{1}{2} \le \frac{25}{32} - 1 + \frac{1}{2} = \frac{9}{32}.$$

Đẳng thức xảy ra khi $(a; b; c)$ là hoán vị của $\left(\dfrac{1}{4}; \dfrac{1}{4}; \dfrac{1}{2}\right)$. $\blacksquare$ *(Nguyễn Minh Đức)*

---

### ★ Bài T11/430.
*Cho số nguyên tố $p \equiv 1 \pmod{4}$. Tính $A = \sum_{k=1}^{p-1}\left(\left[\dfrac{2k^2}{p}\right] - 2\left[\dfrac{k^2}{p}\right]\right)$.*

**Lời giải.** *(Theo Trần Thị Mỹ Linh, 11T, THPT chuyên Lam Sơn, Thanh Hóa).*

Sử dụng $2\{x\} - \{2x\} = 0$ nếu $\{x\} < \dfrac{1}{2}$ và bằng $1$ nếu $\{x\} \ge \dfrac{1}{2}$, ta biến đổi

$$A = \sum_{k=1}^{p-1}\left(2\left\{\frac{k^2}{p}\right\} - \left\{\frac{2k^2}{p}\right\}\right),$$

nên $A$ bằng số các chỉ số $k \in \{1, \dots, p-1\}$ có dư $k^2 \bmod p$ lớn hơn $\dfrac{p}{2}$. Vì $p \equiv 1 \pmod 4$, tồn tại $d$ sao cho $d^2 \equiv -1 \pmod p$. Phép ghép cặp $a \leftrightarrow b \equiv da \pmod p$ chia $\{1, \dots, p-1\}$ thành $\dfrac{p-1}{2}$ cặp phân biệt $(a, b)$ thỏa mãn $a^2 + b^2 \equiv 0 \pmod p$. Trong mỗi cặp có đúng một số có bình phương modulo $p$ lớn hơn $\dfrac{p}{2}$. Vậy $A = \dfrac{p-1}{2}$. $\blacksquare$ *(Đặng Hùng Thắng)*

---

### ★ Bài T12/430.
*Cho $\triangle ABC$ nội tiếp $(O)$ và điểm $M$ không nằm trên các cạnh và $(O)$. $AM, BM, CM$ cắt $(O)$ tại $A_1, B_1, C_1$. Gọi $A_2, B_2, C_2$ là tâm đường tròn ngoại tiếp các tam giác $MBC, MCA, MAB$. Chứng minh $A_1A_2, B_1B_2, C_1C_2$ đồng quy tại một điểm trên $(O)$.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/434/figures/fig-09-t12-430.svg' | relative_url }}" alt="Hình vẽ lời giải Bài T12/430">
</figure>

Gọi $P$ là giao điểm thứ hai của $A_1A_2$ với $(O)$. Sử dụng góc định hướng:

$$(A_1C, A_1B_1) \equiv (BC, BB_1) \equiv (BC, BM) \equiv \frac{1}{2}(\overrightarrow{A_2C}, \overrightarrow{A_2M}) \equiv (A_2C, A_2B_2) \pmod{\pi}.$$

Tương tự $(B_1C, B_1A_1) \equiv (B_2C, B_2A_2) \pmod{\pi}$, suy ra $\triangle CA_1B_1 \sim \triangle CA_2B_2$ (cùng hướng), dẫn đến $\triangle CA_1A_2 \sim \triangle CB_1B_2$ (cùng hướng). Từ đó

$$(PA_1, B_2B_1) \equiv (A_2A_1, B_2B_1) \equiv (CA_1, CB_1) \equiv (PA_1, PB_1) \pmod{\pi},$$

chứng tỏ $B_1B_2$ đi qua $P$. Tương tự $C_1C_2$ cũng đi qua $P$. $\blacksquare$ *(Nguyễn Minh Hà)*

---

### ★ Bài L1/430.
*Cho mạch điện gồm nguồn $(E, r)$, cuộn cảm $(L, r_0)$, điện trở $R$ ($r = r_0 = R = R_0$) và hai khóa $k_1, k_2$ như hình vẽ.*
1) *Ban đầu $k_1$ mở, $k_2$ đóng; tìm dòng qua nguồn, cuộn cảm và $R$ ngay sau khi đóng $k_1$ và khi mạch ổn định.*
2) *Ban đầu $k_1, k_2$ đều đóng; ngắt $k_1$, tính điện lượng qua cuộn cảm khi ổn định và chứng minh năng lượng từ trường chuyển hóa toàn bộ thành nhiệt trên $R$ và $r_0$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/434/figures/fig-09-l1-430.svg' | relative_url }}" alt="Sơ đồ mạch điện Bài L1/430">
</figure>

**Lời giải.**
1) Ngay khi đóng $k_1$, do hiện tượng tự cảm $I_L = 0$ nên $I_E = I_R = \dfrac{E}{R+r} = \dfrac{E}{2R_0}$. Khi ổn định, $I_E = \dfrac{2E}{3R_0}$ và $I_L = I_R = \dfrac{E}{3R_0}$.
2) Sau khi ngắt $k_1$, định luật Ôm cho vòng $(L, r_0, R)$ cho $i = \dfrac{e_{tc}}{R+r_0} = -\dfrac{L}{2R_0}\dfrac{di}{dt} \Rightarrow dq = i\,dt = -\dfrac{L}{2R_0}\,di$. Tích phân từ $I_0 = \dfrac{E}{3R_0}$ đến $0$ được $q = \dfrac{LE}{6R_0^2}$. Nhiệt lượng tỏa ra: $dQ = i^2(R+r_0)\,dt = -Li\,di \Rightarrow Q = \int_{I_0}^0 (-Li)\,di = \dfrac{LI_0^2}{2}$, đúng bằng năng lượng từ trường ban đầu. $\blacksquare$ *(Nguyễn Xuân Quang)*

---

### ★ Bài L2/430.
*Một hạt đơtêron chuyển động tròn bán kính $100\text{ cm}$ trong từ trường đều $B$ của máy xyclôtron. Va chạm đàn hồi với bia làm nó vỡ thành một prôton và một nơtron (khối lượng bằng nhau, không mất đáng kể động năng). Biện luận chuyển động tiếp theo của hai hạt.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/434/figures/fig-09-l2-430.svg' | relative_url }}" alt="Quỹ đạo đơtêron, prôton và nơtron Bài L2/430">
</figure>

**Lời giải.** Bảo toàn động lượng $2u\vec{v} = u\vec{v}_1 + u\vec{v}_2$ và bảo toàn động năng $2uv^2 = uv_1^2 + uv_2^2$ suy ra $\vec{v}_1 = \vec{v}_2 = \vec{v}$.
- Nơtron trung hòa điện nên không chịu lực Lorentz, chuyển động thẳng đều theo tiếp tuyến $Oy$ của quỹ đạo $C$ tại điểm vỡ $O$.
- Prôton mang điện $+|e|$ chịu lực Lorentz nên chuyển động tròn trên quỹ đạo $P$ cùng phía với $C$ qua $Oy$, có bán kính $r_p = \dfrac{m_p v}{|e|B} = \dfrac{1}{2}r_D = 50\text{ cm}$. $\blacksquare$ *(Đặng Thanh Hải)*
