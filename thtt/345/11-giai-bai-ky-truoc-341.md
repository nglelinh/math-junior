---
layout: thtt_article
title: "Giải bài kì trước (Các bài của số 341)"
slug: "11-giai-bai-ky-truoc-341"
section: "Giải bài kì trước"
author: "Ban Biên tập THTT"
issue: 345
month: "03"
year: 2006
magazine_pages: "18–27"
pages: "18–27"
lang: vi
permalink: /thtt/345/11-giai-bai-ky-truoc-341/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/345/photos/banner-giai-bai-ky-truoc.webp' | relative_url }}" alt="Chuyên mục Giải bài kì trước">
</figure>

### Bài T1/341 (Lớp 6)

*Tìm chữ số tận cùng của tổng gồm 502 số hạng:*

$$S = 2^1 + 3^5 + 4^9 + \dots + n^{4n-7} + \dots + 503^{2005}.$$

**Lời giải.** Với mọi số nguyên $n \ge 2$ ta có:

$$n^5 - n = n(n^2 - 1)(n^2 + 1) = n(n - 1)(n + 1)(n^2 - 4 + 5) = 5n(n - 1)(n + 1) + n(n - 1)(n + 1)(n - 2)(n + 2)$$

nên $n^5 - n$ chia hết cho $2 \cdot 5 = 10$. Do đó $n^5 = 10k + n$ ($k \in \mathbb{N}$), và bằng quy nạp ta được $n^{4s+1} = 10v + n$ ($s, v \in \mathbb{N}$), tức $n$ và $n^{4s+1}$ có cùng chữ số tận cùng.

Vì số mũ của mỗi số hạng đều có dạng $4(n - 2) + 1$ nên chữ số tận cùng của $S$ trùng với chữ số tận cùng của tổng 502 số hạng:

$$R = \underbrace{(2 + 3 + \dots + 9 + 0 + 1) + \dots + (2 + 3 + \dots + 9 + 0 + 1)}_{50 \text{ nhóm}} + 2 + 3.$$

Mỗi nhóm có tổng bằng $45 = 10t + 5$, suy ra $R = 50 \cdot 45 + 5 = 10v + 5$. Vậy chữ số tận cùng của $S$ là $5$. *(Nhận xét: Việt Hải — tuyên dương các bạn có lời giải tốt từ Phú Thọ, Vĩnh Phúc, Hải Dương, Quảng Ninh, Hà Nội, Thanh Hóa, Nghệ An, Quảng Trị, Bình Định, TP. Hồ Chí Minh).*

### Bài T2/341 (Lớp 7)

*Cho tam giác $ABC$ cân. Trên cạnh đáy $BC$ lấy điểm $D$ sao cho $CD = 2BD$. So sánh số đo hai góc $\widehat{BAD}$ và $\dfrac{1}{2}\widehat{CAD}$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/345/figures/t2-341.svg' | relative_url }}" alt="Hình vẽ Bài T2/341">
</figure>

**Lời giải.** Gọi $M$ là trung điểm của $DC$. Trên tia đối của tia $MA$ lấy $E$ sao cho $ME = MA$. Khi đó $\triangle AMC = \triangle EMD$ (c.g.c), suy ra $DE = AC$ và $\widehat{A_3} = \widehat{E}$.

Vì $\widehat{D_1} > \widehat{B} = \widehat{C}$ nên $AC > AD$, do đó $DE > DA \Rightarrow \widehat{A_2} > \widehat{E} = \widehat{A_3}$. Mặt khác $\triangle ABD = \triangle ACM$ (c.g.c) nên $\widehat{A_1} = \widehat{A_3}$. Từ đó $\widehat{A_2} + \widehat{A_3} > \widehat{A_1} + \widehat{A_3}$, tức $2\widehat{A_1} < \widehat{A_2} + \widehat{A_3}$. Vậy $\widehat{BAD} < \dfrac{1}{2}\widehat{CAD}$.

*Nhận xét:* Có thể tổng quát cho trường hợp $BD = \dfrac{1}{n}DC$ ($n \ge 2$) để được $\widehat{BAD} < \dfrac{1}{n}\widehat{CAD}$. *(Nguyễn Xuân Bình — tuyên dương các bạn từ Vĩnh Phúc, Thanh Hóa, Nghệ An, Khánh Hòa, Quảng Ngãi, Bình Định, TP. Hồ Chí Minh).*

### Bài T3/341

*Tìm mọi nghiệm nguyên dương của phương trình $x^y + x^z + x^t = x^{2005}$.*

**Lời giải.** Dễ thấy $x \ge 2$. Giả sử $y \ge z \ge t$, rõ ràng $y < 2005$. Ta có $x^{2005} \le 3x^y \Rightarrow x^{2005-y} \le 3$ $(1)$. Vì $x \ge 2$ nên $2005 - y < 2 \Rightarrow y = 2004$, và từ (1) suy ra $x \in \{2, 3\}$.

- Với $x = 2$: $2^z + 2^t = 2^{2004} \Rightarrow 2^{2004} \le 2 \cdot 2^z \Rightarrow z \ge 2003$. Vì $z < 2004$ nên $z = 2003$, kéo theo $t = 2003$.
- Với $x = 3$: $3^z + 3^t = 2 \cdot 3^{2004} \Rightarrow z \ge 2004$, suy ra $z = 2004$ và $t = 2004$.

Hoán vị vai trò $y, z, t$, phương trình có 4 nghiệm: $(2; 2004; 2003; 2003)$, $(2; 2003; 2004; 2003)$, $(2; 2003; 2003; 2004)$, $(3; 2004; 2004; 2004)$.

*Nhận xét:* Cách khác: chia hai vế cho $x^t$ được $x^{z-t}(x^{2005-z} - x^{y-z} - 1) = 1$, suy ra $z = t$ và $x^{y-z}(x^{2005-y} - 1) = 2$. *(Nguyễn Anh Dũng — tuyên dương các bạn từ Phú Thọ, Thái Nguyên, Vĩnh Phúc, Hà Nội, Hà Tây, Hưng Yên, Hải Phòng, Thanh Hóa, Nghệ An, Hà Tĩnh, Khánh Hòa).*

### Bài T4/341

*Giải phương trình $(x^2 - 12x - 64)(x^2 + 30x + 125) + 8000 = 0$ $(1)$.*

**Lời giải.** Phân tích thành nhân tử rồi ghép cặp:

$$(1) \iff (x + 4)(x - 16)(x + 5)(x + 25) + 8000 = 0 \iff (x^2 + 9x + 20)(x^2 + 9x - 400) + 8000 = 0$$

$$\iff (x^2 + 9x)^2 - 380(x^2 + 9x) = 0 \iff (x^2 + 9x)(x^2 + 9x - 380) = 0.$$

Giải ra 4 nghiệm: $x = 0$, $x = -9$, $x = \dfrac{-9 - \sqrt{1601}}{2}$, $x = \dfrac{-9 + \sqrt{1601}}{2}$. *(Nhận xét: Trần Hữu Nam — dạng quen thuộc $(x-a)(x-b)(x-c)(x-d)+e=0$ với $a+b=c+d$; tuyên dương các bạn từ Hà Nội, Phú Thọ, Vĩnh Phúc, Hải Dương, Nam Định, Ninh Bình, Nghệ An, Hà Tĩnh, Quảng Trị, Bình Định).*

### Bài T5/341

*Tìm giá trị nhỏ nhất của tổng $S = \dfrac{xy}{z} + \dfrac{yz}{x} + \dfrac{zx}{y}$ trong đó $x, y, z$ là các số thực dương thỏa mãn $x^2 + y^2 + z^2 = 1$.*

**Lời giải.** Ta có $S^2 = \dfrac{x^2 y^2}{z^2} + \dfrac{y^2 z^2}{x^2} + \dfrac{z^2 x^2}{y^2} + 2(x^2 + y^2 + z^2)$. Áp dụng BĐT Cauchy cho từng cặp:

$$\frac{x^2 y^2}{z^2} + \frac{y^2 z^2}{x^2} \ge 2y^2, \qquad \frac{y^2 z^2}{x^2} + \frac{z^2 x^2}{y^2} \ge 2z^2, \qquad \frac{z^2 x^2}{y^2} + \frac{x^2 y^2}{z^2} \ge 2x^2.$$

Cộng lại và chia đôi rồi thay $x^2 + y^2 + z^2 = 1$ ta được $S^2 \ge 3(x^2 + y^2 + z^2) = 3 \Rightarrow S \ge \sqrt{3}$. Dấu bằng xảy ra khi và chỉ khi $x = y = z = \dfrac{1}{\sqrt{3}}$. Vậy $\min S = \sqrt{3}$. *(Phạm Thị Bạch Ngọc — tuyên dương các bạn từ Vĩnh Phúc, Hà Tây, Hà Nội, Thái Bình, Phú Thọ, Bắc Ninh, Nam Định, Nghệ An, Thanh Hóa, Đà Nẵng, Quảng Ngãi).*

### Bài T6/341

*Cho tam giác đều $ABC$. Gọi $D$ là điểm đối xứng của $B$ qua đường thẳng $AC$. Đường thẳng $d$ qua $B$ cắt các đường thẳng $AD, CD$ lần lượt tại $M, N$. Các đường thẳng $AN$ và $CM$ cắt nhau tại điểm $E$. Chứng minh rằng bốn điểm $A, C, D, E$ cùng nằm trên một đường tròn.*

**Lời giải.** Tứ giác $ABCD$ là hình thoi cạnh $a$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/345/figures/t6-341-h1.svg' | relative_url }}" alt="Hình vẽ Bài T6/341 — Trường hợp 1">
</figure>

1) Nếu $d$ cắt tia $DA$ và tia $DC$: Theo định lí Thales, $\dfrac{NC}{ND} = \dfrac{BC}{DM}$ và $\dfrac{AM}{MD} = \dfrac{AB}{DN}$, suy ra $CN \cdot AM = a^2 \Rightarrow \dfrac{CA}{AM} = \dfrac{NC}{CA}$. Cùng với $\widehat{NCA} = \widehat{CAM} = 120^\circ$ ta được $\triangle CAM \sim \triangle NCA \Rightarrow \widehat{ACM} = \widehat{CNA}$. Do $\widehat{CAN} \equiv \widehat{EAC}$ nên $\triangle CAN \sim \triangle EAC \Rightarrow \widehat{AEC} = 120^\circ$. Vì $\widehat{AEC} + \widehat{ADC} = 180^\circ$ nên $A, C, D, E$ đồng viên.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/345/figures/t6-341-h2.svg' | relative_url }}" alt="Hình vẽ Bài T6/341 — Trường hợp 2">
</figure>

2) Nếu $d$ cắt đoạn $CD$ và tia $AD$: Tương tự có $\dfrac{CA}{NC} = \dfrac{AM}{CA}$ và $\widehat{CAM} = \widehat{NCA} = 60^\circ \Rightarrow \triangle CAM \sim \triangle NCA \Rightarrow \widehat{CNA} = \widehat{ACM}$. Do đó $\triangle ACN \sim \triangle AEC \Rightarrow \widehat{AEC} = \widehat{ACN} = 60^\circ = \widehat{ADC}$, nên $A, C, E, D$ đồng viên.

3) Trường hợp $d$ cắt đoạn $AD$ và tia $CD$ chứng minh tương tự. 4) Nếu $d \equiv BD$ thì $E \equiv N \equiv M \equiv D$, bốn điểm suy biến thành ba đỉnh tam giác. *(Vũ Kim Thủy — tuyên dương các bạn từ Hưng Yên, Yên Bái, Bắc Giang, Hà Tây, Hà Nội, Thanh Hóa, Nghệ An, Bình Định).*

### Bài T7/341

*Cho tam giác đều $ABC$. Gọi $D$ là điểm đối xứng của $B$ qua $AC$. Trên tia $BC$ lấy điểm $M$ sao cho $BM = \dfrac{4}{3}BC$. Đường thẳng $AM$ cắt $CD$ tại $N$. Trên các đoạn $AB, AD$ lấy $E, F$ sao cho $CE \parallel NF$. Tính số đo $\widehat{EOF}$, với $O$ là trung điểm $AC$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/345/figures/t7-341.svg' | relative_url }}" alt="Hình vẽ Bài T7/341">
</figure>

**Lời giải** *(Theo bạn Trịnh Trung Thanh, THCS Hàm Rồng, TP. Thanh Hóa).*

Hình thoi $ABCD$ có tâm $O = AC \cap BD$. Vì $EC \parallel NF$ nên $\triangle BEC \sim \triangle DNF \Rightarrow BE \cdot DF = BC \cdot DN$ $(1)$. Do $AD \parallel CM$ và $BM = \dfrac{4}{3}BC$ nên $\dfrac{DN}{CN} = \dfrac{DA}{CM} = 3 \Rightarrow DN = \dfrac{3}{4}DC \Rightarrow BC \cdot DN = \dfrac{3}{4}BC^2$ $(2)$. Theo Pythagore, $BO^2 = BC^2 - CO^2 = \dfrac{3}{4}BC^2$ $(3)$.

Từ (1), (2), (3) suy ra $BE \cdot DF = BO^2 = BO \cdot DO \Rightarrow \dfrac{BE}{BO} = \dfrac{DO}{DF}$. Lại có $\widehat{EBO} = \widehat{ODF} = 30^\circ$ nên $\triangle BEO \sim \triangle DOF \Rightarrow \widehat{BEO} = \widehat{DOF}$ và $\widehat{BOE} = \widehat{DFO}$, từ đó suy ra $\widehat{EOF} = 30^\circ$. *(Nguyễn Minh Hà — tuyên dương các bạn từ Hà Tĩnh, Bắc Giang, Hải Phòng, Hưng Yên, Phú Thọ, Thanh Hóa, Thái Bình, Quảng Trị, Nghệ An).*

### Bài T8/341

*Chứng minh rằng với bất kì số nguyên dương $n > 2$ luôn tồn tại $n$ số nguyên dương phân biệt sao cho tổng và bội chung nhỏ nhất của chúng đều bằng $n!$.*

**Lời giải** *(Theo bạn Vũ Văn Quang, THPT chuyên Vĩnh Phúc).*

- Với $n$ lẻ ($n \ge 3$): chọn $a_i = \dfrac{n!}{i(i + 1)}$ ($1 \le i \le n - 1$) và $a_n = \dfrac{n!}{n}$. Tổng của chúng bằng $n!\left(\sum_{i=1}^{n-1}\dfrac{1}{i(i+1)} + \dfrac{1}{n}\right) = n!$. Mọi $a_i \mid n!$, và $\operatorname{BCNN}(a_1, a_n) = \operatorname{BCNN}\left(\dfrac{n!}{2}, \dfrac{n!}{n}\right) = n!$ (vì $n$ lẻ), nên $\operatorname{BCNN}(a_1, \dots, a_n) = n!$.
- Với $n$ chẵn: $n = 4$ chọn $1, 3, 8, 12$. Với $n \ge 6$ chọn $a_1 = \dfrac{n!}{2}$, $a_2 = \dfrac{n!}{8}$, $a_3 = \dfrac{n!}{24}$, $a_i = \dfrac{n!}{i(i-1)}$ ($4 \le i \le n - 1$) và $a_n = \dfrac{n!}{n - 1}$. Các số phân biệt, có tổng bằng $n!$ và $\operatorname{BCNN}\left(\dfrac{n!}{2}, \dfrac{n!}{n - 1}\right) = n!$ (vì $n - 1$ lẻ). *(Đặng Hùng Thắng — tuyên dương các bạn từ Hà Nội, Hà Tây, Phú Thọ, Thái Bình, Hải Phòng, Thanh Hóa).*

### Bài T9/341

*Chứng minh rằng $2x^2 + y^2 + 5z^2 + 4xy + 7xz + 4yz > 0$ biết $x + y + z < 0$ và $4xz > y^2$.*

**Lời giải.** Phân tích tổng bình phương:

$$2x^2 + y^2 + 5z^2 + 4xy + 7xz + 4yz = (x + y + z)^2 + (x + y)^2 + \left(2z + \frac{y}{2}\right)^2 + \frac{5}{4}(4xz - y^2) \ge \frac{5}{4}(4xz - y^2) > 0.$$

*(Nhận xét: Nguyễn Minh Đức — bài toán chỉ cần dùng giả thiết $4xz > y^2$; tuyên dương các bạn từ Bắc Ninh, Hà Nội, Vĩnh Phúc, Hải Dương, Nam Định, Nghệ An, Quảng Trị,...).*

### Bài T10/341

*Tìm giá trị nhỏ nhất của $P = \sqrt{(x - a)^2 + (y - b)^2} + \sqrt{(x - c)^2 + (y - d)^2}$ biết $a^2 + b^2 + 40 = 8a + 10b$, $c^2 + d^2 + 12 = 4c + 6d$ và $3x = 2y + 13$.*

**Lời giải.**

- **Cách 1 (Hình học tọa độ):** Xét $M(x, y) \in (\Delta): 3x = 2y + 13$, $N(a, b) \in (C_1): (a - 4)^2 + (b - 5)^2 = 1$ (tâm $I(4, 5)$, $R_1 = 1$), $Q(c, d) \in (C_2): (c - 2)^2 + (d - 3)^2 = 1$ (tâm $J(2, 3)$, $R_2 = 1$). Lấy $K\left(\dfrac{118}{13}, \dfrac{21}{13}\right)$ đối xứng với $I$ qua $(\Delta)$. Khi đó $P = MQ + MN \ge MJ + MI - (R_1 + R_2) = MJ + MK - 2 \ge JK - 2 = 2(\sqrt{13} - 1)$. Đẳng thức đạt tại $M_1 = JK \cap (\Delta)$, $Q_1 = JK \cap (C_2)$, $N_1 = M_1 I \cap (C_1)$.
- **Cách 2 (Đại số):** Áp dụng BĐT Bunhiacovski cho hai căn thức rồi kết hợp $3b - 2a \ge 7 - \sqrt{13}$ và $9d - 46c \ge -65 - 13\sqrt{13}$ cũng thu được $P \ge 2\sqrt{13} - 2$. Đẳng thức xảy ra tại $x = \dfrac{35}{6}$, $y = \dfrac{9}{4}$, $a = 4 + \dfrac{2\sqrt{13}}{13}$, $b = 5 - \dfrac{3\sqrt{13}}{13}$, $c = 2 + \dfrac{46\sqrt{13}}{169}$, $d = 3 - \dfrac{9\sqrt{13}}{169}$. *(Nguyễn Văn Mậu).*

### Bài T11/341

*Xét các tứ giác lồi $ABCD$ ngoại tiếp đường tròn tâm $I$, với $M, N, P, Q$ là các tiếp điểm trên $AB, BC, CD, DA$. Hãy tìm giá trị nhỏ nhất của*

$$T = \frac{AM^2}{x_1 x_2} + \frac{BN^2}{x_2 x_3} + \frac{CP^2}{x_3 x_4} + \frac{DQ^2}{x_4 x_1}$$

*trong đó $(x_1, x_2, x_3, x_4)$ là một hoán vị của bốn độ dài cạnh $a = AB, b = BC, c = CD, d = DA$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/345/figures/t11-341.svg' | relative_url }}" alt="Hình vẽ Bài T11/341">
</figure>

**Lời giải.** Kí hiệu các đoạn tiếp tuyến $x = AM = AQ$, $y = BM = BN$, $z = CN = CP$, $t = DP = DQ$. Khi đó $x + y + z + t = p = a + c = b + d$, với $2p = a + b + c + d$. Áp dụng bất đẳng thức Cauchy–Schwarz:

$$T(x_1 + x_3)(x_2 + x_4) = \left(\frac{x^2}{x_1 x_2} + \frac{y^2}{x_2 x_3} + \frac{z^2}{x_3 x_4} + \frac{t^2}{x_4 x_1}\right)(x_1 x_2 + x_2 x_3 + x_3 x_4 + x_4 x_1) \ge (x + y + z + t)^2 = p^2.$$

Mặt khác $(x_1 + x_3)(x_2 + x_4) \le \dfrac{1}{4}(x_1 + x_2 + x_3 + x_4)^2 = p^2$, nên $T \ge 1$. Dấu bằng xảy ra khi và chỉ khi $x_1 + x_3 = x_2 + x_4 = p$ và tồn tại $k$ sao cho $\dfrac{x}{x_1 x_2} = \dfrac{y}{x_2 x_3} = \dfrac{z}{x_3 x_4} = \dfrac{t}{x_4 x_1} = k$. Kết hợp với các phương trình cạnh $x + y = a$, $y + z = b$, $z + t = c$, $t + x = d$ suy ra $k = \dfrac{1}{p}$ và $(x_1, x_2, x_3, x_4) = (d, a, b, c)$, ứng với $x = \dfrac{da}{p}, y = \dfrac{ab}{p}, z = \dfrac{bc}{p}, t = \dfrac{cd}{p}$. Vậy $T_{\min} = 1$, đạt được với mọi tứ giác ngoại tiếp đường tròn. *(Nhận xét: Nguyễn Đăng Phất — rút ra đẳng thức $\sum_{\text{cyc}} \dfrac{AQ \cdot AM}{AD \cdot AB} = 1$; tuyên dương các bạn từ Phú Thọ, Hải Dương, Hưng Yên, Thanh Hóa, Cần Thơ, Hà Nội, Nam Định, Nghệ An, Hà Tĩnh, Quảng Bình, Bến Tre).*

### Bài T12/341

*Cho tứ diện vuông $OABC$ ($OA, OB, OC$ đôi một vuông góc). Trực tâm $H$ của $\triangle ABC$ có $AH$ cắt $BC$ tại $K$. Đường thẳng nối hai tâm nội tiếp $O_1, O_2$ của $\triangle OBK, \triangle OCK$ cắt $OB, OC$ tại $M, N$. Hai mặt phẳng phân giác của các nhị diện $[B, OA, H]$ và $[C, OA, H]$ cắt $BC$ tại $D, E$. Chứng minh rằng:*

$$V_{OADE} \cdot V_{OAMN} \le \frac{\sqrt{2} - 1}{2} V_{OABC}^2.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/345/figures/t12-341.svg' | relative_url }}" alt="Hình vẽ Bài T12/341">
</figure>

**Lời giải.** Đặt $OB = b, OC = c$. Do $AK \perp BC$, $OD$ và $OE$ lần lượt là phân giác của $\widehat{BOK}$ và $\widehat{COK}$. Các tam giác $BOE, COD$ cân tại $B, C$ nên $BE = b$, $CD = c$, kéo theo $DE = b + c - BC \le (\sqrt{2} - 1)BC$. Do đó:

$$\frac{V_{OABC}}{V_{OADE}} = \frac{BC}{DE} \ge \frac{1}{\sqrt{2} - 1} = 1 + \sqrt{2} \qquad (1)$$

Gọi $P = KO_1 \cap OB$ và $Q = KO_2 \cap OC$. Vì $\widehat{OPQ} = \widehat{OKQ} = 45^\circ$ nên $\triangle OPQ$ vuông cân tại $O$. Dùng tính chất đường phân giác suy ra $\dfrac{O_1 K}{O_1 P} = \dfrac{OK}{OP} = \dfrac{OK}{OQ} = \dfrac{O_2 K}{O_2 Q}$, do vậy $O_1 O_2 \parallel PQ$ và $\triangle OMN$ vuông cân tại $O$ với $OM = ON = OK$. Từ hệ thức đường cao $OK^{-2} = OB^{-2} + OC^{-2} \ge \dfrac{2}{OB \cdot OC}$, ta được:

$$\frac{V_{OABC}}{V_{OAMN}} = \frac{S_{OBC}}{S_{OMN}} = \frac{OB \cdot OC}{OK^2} \ge 2 \qquad (2)$$

Nhân (1) và (2) suy ra $V_{OADE} \cdot V_{OAMN} \le \dfrac{\sqrt{2} - 1}{2} V_{OABC}^2$ (đpcm). Dấu bằng xảy ra khi $b = c$. *(Hồ Quang Vinh — tuyên dương các bạn từ Hà Nội, Bắc Ninh, Hà Tây, Vĩnh Phúc, Hưng Yên, Hải Dương, Nam Định, Thanh Hóa, Nghệ An, Hà Tĩnh, Đắk Lắk, Bạc Liêu, Cần Thơ).*

### Bài L1/341

*Mạch cầu giữa $A(+)$ và $B(-)$ có hiệu điện thế $U_{AB} = 12\text{ V}$, gồm 5 đèn công suất $P_1 = 4\text{ W}$, $P_2 = 16\text{ W}$, $P_3 = 4\text{ W}$, $P_4 = 10\text{ W}$, $P_5 = 1\text{ W}$ và biến trở $R_b$ công suất $P_b = 1\text{ W}$. Tìm điện trở các đèn, $R_b$ và nhận xét độ sáng các đèn khi $R_b$ thay đổi.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/345/figures/l1-341-mach-dien.svg' | relative_url }}" alt="Hình vẽ Bài L1/341 — Mạch điện cầu">
</figure>

**Lời giải.**

a) Tổng công suất $P = 36\text{ W} \Rightarrow I = 3\text{ A}$. Từ các phương trình nút tại $A, M, N$ có $3 = \dfrac{4}{U_{AM}} + \dfrac{4}{U_{AN}}$ và $\dfrac{1}{U_{AM} - U_{AN}} = \dfrac{2}{U_{AN}} - \dfrac{5}{12 - U_{AN}}$, suy ra $U_{AM} = 4\text{ V}$, $U_{AN} = 2\text{ V}$. Vậy $R_1 = 4\,\Omega$, $R_2 = 4\,\Omega$, $R_3 = 1\,\Omega$, $R_4 = 10\,\Omega$, $R_5 = 1\,\Omega$, $R_b = 1\,\Omega$.

b) Khi $R_b$ thay đổi: $U_{AN} = \dfrac{12}{11}\left(1 + \dfrac{45}{43 + 11R_b}\right)$ và $U_{AM} = 6 - \dfrac{108}{43 + 11R_b}$. Do đó nếu $R_b$ tăng thì $Đ_1, Đ_4$ sáng hơn còn $Đ_2, Đ_3, Đ_5$ tối hơn; nếu $R_b$ giảm thì chiều thay đổi ngược lại. *(Mai Anh — tuyên dương các bạn từ Vĩnh Phúc, Bắc Ninh, Thái Nguyên, Thanh Hóa, Quảng Ngãi, Hải Dương, Thái Bình, Phú Thọ).*

### Bài L2/341

*Nguồn sáng điểm $A$ đặt trước màn ảnh $E$ với khoảng cách $a = 50\text{ cm}$. Đặt một thấu kính hội tụ $L$ song song màn $E$ trong khoảng giữa $A$ và $E$. Vệt sáng thu được trên màn có bán kính cực tiểu khi thấu kính nằm cách màn một đoạn $b = 20\text{ cm}$.*

1) *Xác định tiêu cự $f$ của thấu kính.*
2) *Tính bán kính cực tiểu $r_{0\min}$ của vệt sáng, biết thấu kính phẳng lồi làm bằng thủy tinh chiết suất $n = 1{,}5$ và độ dày ở tâm $OH = 0{,}2\text{ cm}$.*

**Lời giải.**

1) Do tồn tại vị trí cho vệt sáng nhỏ nhất khác $0$, ảnh thật $A'$ của $A$ tạo bởi $L$ phải nằm phía sau màn $E$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/345/figures/l2-341-h1.svg' | relative_url }}" alt="Hình vẽ Bài L2/341 — Sơ đồ quang học thấu kính">
</figure>

Kí hiệu $r$ là bán kính rìa thấu kính và $r_0$ là bán kính vệt sáng trên màn. Từ hai tam giác đồng dạng và công thức thấu kính $\dfrac{1}{d} + \dfrac{1}{d'} = \dfrac{1}{f}$:

$$\frac{r_0}{r} = \frac{d' - (a - d)}{d'} = 1 - \frac{a - d}{d'} = -\frac{a}{f} + \frac{a}{d} + \frac{d}{f}.$$

Áp dụng bất đẳng thức AM–GM cho hai số dương $\dfrac{a}{d}$ và $\dfrac{d}{f}$:

$$r_0 \ge r\left(-\frac{a}{f} + 2\sqrt{\frac{a}{f}}\right) = r_{0\min}.$$

Dấu bằng xảy ra tại $d = \sqrt{af}$. Theo giả thiết $d = a - b = 30\text{ cm}$, nên $f = \dfrac{(a - b)^2}{a} = \dfrac{900}{50} = 18\text{ cm}$.

2) Với thấu kính phẳng lồi chiết suất $n = 1{,}5$, bán kính cong mặt cầu là $R = (n - 1)f = 0{,}5 \times 18 = 9\text{ cm}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/345/figures/l2-341-h2.svg' | relative_url }}" alt="Hình vẽ Bài L2/341 — Mặt cắt thấu kính phẳng lồi">
</figure>

Từ hệ thức chỏm cầu $r^2 = OH(2R - OH)$ ta tính được $r = \sqrt{0{,}2 \times 17{,}8} \approx 1{,}89\text{ cm}$. Do đó:

$$r_{0\min} \approx 1{,}89\left(-\frac{50}{18} + 2\sqrt{\frac{50}{18}}\right) \approx 1{,}05\text{ cm}.$$

*(Nguyễn Văn Thuận — tuyên dương các bạn từ Nghệ An, Hà Tĩnh, Nam Định, Hải Dương, Yên Bái, Thanh Hóa, Phú Thọ, Vĩnh Phúc, Hưng Yên).*
