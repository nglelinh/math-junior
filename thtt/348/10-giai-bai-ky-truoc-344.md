---
layout: thtt_article
title: "Giải bài kì trước (Các bài của số 344)"
slug: "10-giai-bai-ky-truoc-344"
section: "Giải bài kì trước"
author: "Tòa soạn THTT"
issue: 348
month: "06"
year: 2006
magazine_pages: "18–28"
pages: "18–28"
lang: vi
permalink: /thtt/348/10-giai-bai-ky-truoc-344/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/348/photos/banner-giai-bai-ky-truoc.webp' | relative_url }}" alt="Chuyên mục Giải bài kì trước">
</figure>

## Bài T1/344 (Lớp 6)
*Tìm số tự nhiên $n$ sao cho tổng của $2n$ số hạng*
$$\frac{1}{1\cdot 3} + \frac{1}{2\cdot 4} + \frac{1}{3\cdot 5} + \dots + \frac{1}{(2n - 1)(2n + 1)} + \frac{1}{2n(2n + 2)} = \frac{14651}{19800}.$$

**Lời giải.** Đặt vế trái là $A$. Dùng $\dfrac{2}{k(k + 2)} = \dfrac{1}{k} - \dfrac{1}{k + 2}$:

$$2A = \left(1 - \frac{1}{2n + 1}\right) + \left(\frac{1}{2} - \frac{1}{2n + 2}\right) = \frac{3}{2} - \left(\frac{1}{2n + 1} + \frac{1}{2n + 2}\right).$$

Do $A = \dfrac{14651}{19800}$ nên:

$$\frac{1}{2n + 1} + \frac{1}{2n + 2} = \frac{199}{9900} \iff \frac{4n + 3}{(2n + 1)(2n + 2)} = \frac{199}{9900}. \qquad (*)$$

Vì $(4n + 3, 2n + 1) = (4n + 3, 2n + 2) = 1$ nên phân số vế trái tối giản, suy ra $4n + 3 = 199$ và $(2n + 1)(2n + 2) = 9900 \Rightarrow n = 49$. *(Việt Hải)*

## Bài T2/344 (Lớp 7)
*Cho $\triangle ABC$ vuông cân tại $A$, $M$ là trung điểm $BC$, $G \in AB$ với $AG = \dfrac{1}{3}AB$, $E$ là hình chiếu của $M$ trên $CG$, $D = MG \cap AC$. So sánh $DE$ và $BC$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/348/figures/giai-t2-344.svg' | relative_url }}" alt="Hình vẽ lời giải Bài T2/344">
  <figcaption>Hình vẽ Bài T2/344</figcaption>
</figure>

**Lời giải.** Lấy $D'$ trên tia $CA$ sao cho $A$ là trung điểm $CD'$. Hai trung tuyến $BA$ và $D'M$ của $\triangle BD'C$ cắt nhau tại $G$ (vì $AG = \dfrac{1}{3}AB$) nên $D' \equiv D$. Do $BA \perp DC$ và $\widehat{BCD} = 45^\circ$ nên $\triangle BDC$ vuông cân tại $B \Rightarrow BD = BC$ $(1)$.

Gọi $N = CG \cap BD$. Vì $G$ là trọng tâm $\triangle BDC$ nên $N$ là trung điểm $BD$, suy ra $BN = CM = BM$. Kẻ $BK \perp NC \Rightarrow KM = BM = CM$, kéo theo $\triangle KMC$ cân tại $M$ nên $KE = CE$ $(2)$.

Lại có $\widehat{BNK} = \widehat{CME}$ nên $\triangle BNK = \triangle CME \Rightarrow BK = CE$ $(3)$. Từ $(2), (3)$ suy ra $\triangle BKE$ vuông cân tại $K$, nên $\widehat{BEK} = 45^\circ$. Hai tam giác $BKD$ và $CEB$ bằng nhau (c.g.c) nên $\widehat{DKB} = \widehat{BEC} = 135^\circ \Rightarrow \widehat{DKC} = 135^\circ$, suy ra $\triangle DKB = \triangle DKE$ (c.g.c) $\Rightarrow DB = DE$ $(4)$. Từ $(1)$ và $(4)$ suy ra $DE = BC$. *(Nguyễn Xuân Bình)*

## Bài T3/344
*Giải phương trình $\dfrac{2 + \sqrt{x}}{\sqrt{2} + \sqrt{2 + \sqrt{x}}} + \dfrac{2 - \sqrt{x}}{\sqrt{2} - \sqrt{2 - \sqrt{x}}} = \sqrt{2}$.*

**Lời giải.** Điều kiện $0 < x \le 4$. Đặt $u = \sqrt{2 + \sqrt{x}}$, $v = \sqrt{2 - \sqrt{x}}$ ($\sqrt{2} < u \le 2$, $0 \le v < \sqrt{2}$), ta có $uv = \sqrt{4 - x}$ và $u^2 + v^2 = 4$. Phương trình trở thành:

$$\frac{u^2}{\sqrt{2} + u} + \frac{v^2}{\sqrt{2} - v} = \sqrt{2} \iff (2 + uv)(\sqrt{2} - u + v) = 0.$$

Vì $2 + uv > 0$ nên $u - v = \sqrt{2} \Rightarrow (u - v)^2 = 2 \Rightarrow 4 - 2uv = 2 \Rightarrow uv = 1 \Rightarrow \sqrt{4 - x} = 1 \Rightarrow x = 3$ (thỏa mãn). Vậy nghiệm duy nhất là $x = 3$. *(Nguyễn Anh Dũng)*

## Bài T4/344
*Giải hệ phương trình $\begin{cases} 3x^3 - y^3 = \dfrac{1}{x + y} \\ x^2 + y^2 = 1. \end{cases}$*

**Lời giải.** Từ $(3x^3 - y^3)(x + y) = 1 = (x^2 + y^2)^2$ thu được:

$$2x^4 + 3x^3 y - 2x^2 y^2 - xy^3 - 2y^4 = 0 \iff (x - y)(x + 2y)(2x^2 + xy + y^2) = 0.$$

- $x = y$: thay vào $x^2 + y^2 = 1$ cho $\left(\dfrac{\sqrt{2}}{2}; \dfrac{\sqrt{2}}{2}\right)$ và $\left(-\dfrac{\sqrt{2}}{2}; -\dfrac{\sqrt{2}}{2}\right)$.
- $x = -2y$: cho $\left(-\dfrac{2\sqrt{5}}{5}; \dfrac{\sqrt{5}}{5}\right)$ và $\left(\dfrac{2\sqrt{5}}{5}; -\dfrac{\sqrt{5}}{5}\right)$.
- $2x^2 + xy + y^2 = 0 \iff x = y = 0$ (loại vì $x + y \ne 0$). *(Phạm Thị Bạch Ngọc)*

## Bài T5/344
*Tìm giá trị nhỏ nhất của $M = \dfrac{ab^2 + bc^2 + ca^2}{(ab + bc + ca)^2}$ với $a, b, c > 0$ thỏa mãn $a^2 + b^2 + c^2 = 3$.*

**Lời giải.** Theo BĐT Bunhiacovski:

$$(ab + bc + ca)^2 = \bigl(\sqrt{a}\cdot\sqrt{a}b + \sqrt{b}\cdot\sqrt{b}c + \sqrt{c}\cdot\sqrt{c}a\bigr)^2 \le (a + b + c)(ab^2 + bc^2 + ca^2), \qquad (1)$$

và $(a + b + c)^2 \le 3(a^2 + b^2 + c^2) = 9 \Rightarrow a + b + c \le 3$ $(2)$.

Từ $(1)$ và $(2)$ suy ra $M \ge \dfrac{1}{a + b + c} \ge \dfrac{1}{3}$. Đẳng thức xảy ra khi và chỉ khi $a = b = c = 1$. *(Trần Hữu Nam)*

## Bài T6/344
*Cho điểm $X$ trên cạnh $AB$ của hình bình hành $ABCD$. Đường thẳng qua $X$ song song $AD$ cắt $AC, BD$ tại $M, N$; $XD \cap AC = P$, $XC \cap BD = Q$. Chứng minh $\dfrac{MP}{AC} + \dfrac{NQ}{BD} \ge \dfrac{1}{3}$.*

**Lời giải.** Đặt $AX = x, XB = y, AB = x + y = a$. Theo định lí Thales: $\dfrac{AP}{AC} = \dfrac{x}{a + x}$ và $\dfrac{AM}{AC} = \dfrac{x}{a}$, suy ra $\dfrac{MP}{AC} = \dfrac{x^2}{a(a + x)}$. Tương tự $\dfrac{NQ}{BD} = \dfrac{y^2}{a(a + y)}$. Theo BĐT Bunhiacovski:

$$\frac{MP}{AC} + \frac{NQ}{BD} = \frac{x^2}{a(a + x)} + \frac{y^2}{a(a + y)} \ge \frac{(x + y)^2}{a(a + x) + a(a + y)} = \frac{a^2}{3a^2} = \frac{1}{3}.$$

Đẳng thức xảy ra khi và chỉ khi $X$ là trung điểm $AB$. *(Vũ Kim Thủy)*

## Bài T7/344
*Cho $\triangle ABC$ nội tiếp $(O)$ với các đường cao $AM, BN$. Điểm $D \in (O)$ ($D \ne A, B$; $DA \nparallel BN$); $Q = DA \cap BN$, $P = DB \cap AM$. Chứng minh trung điểm $PQ$ luôn thuộc một đường thẳng cố định.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/348/figures/giai-t7-344.svg' | relative_url }}" alt="Hình vẽ lời giải Bài T7/344">
  <figcaption>Hình vẽ Bài T7/344</figcaption>
</figure>

**Lời giải.** Gọi $H$ là trực tâm $\triangle ABC$. Ta có $\triangle ANH \sim \triangle BMH \Rightarrow \dfrac{AN}{NH} = \dfrac{BM}{MH}$ $(1)$, và $\triangle ANQ \sim \triangle BMP \Rightarrow \dfrac{AN}{NQ} = \dfrac{BM}{MP}$ $(2)$. Từ $(1), (2)$ suy ra $\dfrac{NQ}{NH} = \dfrac{MP}{MH}$ $(3)$.

Trên $AM$ lấy $R$ sao cho $QR \parallel MN$, theo Thales có $\dfrac{NQ}{NH} = \dfrac{MR}{MH}$ $(4)$. Từ $(3), (4)$ suy ra $MP = MR$, nên đường thẳng $MN$ đi qua trung điểm $I$ của $PQ$. Vậy trung điểm $PQ$ luôn chạy trên đường thẳng $MN$ cố định. *(Hồ Quang Vinh)*

## Bài T8/344
*Với số nguyên tố lẻ $p$, chứng minh $\displaystyle\sum_{j=0}^p C_p^j C_{p+j}^j - (2^p + 1)$ chia hết cho $p^2$.*

**Lời giải** *(theo bạn Phùng Hoàng Đức, 11A1, THPT chuyên Vĩnh Phúc).*  
1) Với $1 \le j \le p - 1$: $C_{p+j}^j - 1 = \dfrac{(p+1)\dots(p+j) - j!}{j!}$ có tử chia hết cho $p$ mà $(p, j!) = 1$ nên $(C_{p+j}^j - 1) \;\vdots\; p$.  
2) Đồng nhất hệ số $x^p$ trong $(1 + x)^{2p} = (1 + x)^p(1 + x)^p$: $C_{2p}^p = \displaystyle\sum_{k=0}^p (C_p^k)^2 = 2 + \sum_{k=1}^{p-1} (C_p^k)^2 \equiv 2 \pmod{p^2}$.

Do đó:

$$B = \sum_{j=0}^p C_p^j C_{p+j}^j - 2^p - 1 = \sum_{j=1}^{p-1} C_p^j\bigl(C_{p+j}^j - 1\bigr) + (C_{2p}^p - 2) \;\vdots\; p^2.$$

*(Đặng Hùng Thắng)*

## Bài T9/344
*Xét dãy hàm số $f_0(x) = 0$, $f_{n+1}(x) = f_n(x) + \dfrac{1}{2}\bigl(x - (f_n(x))^2\bigr)$ trên $[0; 1]$. Chứng minh $\dfrac{nx}{2 + n\sqrt{x}} \le f_n(x) \le \sqrt{x}$.*

**Lời giải.** Đặt $x = a^2$ ($a \in [0; 1]$), $x_n = f_n(x)$, quy nạp theo $n$ mệnh đề $\dfrac{na^2}{2 + na} \le x_n \le a$ $(1)$.

Với $n = 0$: đúng. Giả sử đúng tới $n = k$:
$$a - x_{k+1} = (a - x_k)\left(1 - \frac{a + x_k}{2}\right) \ge 0 \implies x_{k+1} \le a.$$

Mặt khác:

$$a - x_{k+1} \le \left(a - \frac{ka^2}{2 + ka}\right)\left(1 - \frac{a}{2}\right) = \frac{2a}{2 + ka}\left(1 - \frac{a}{2}\right) \le \frac{2a}{2 + (k + 1)a},$$

suy ra $x_{k+1} \ge \dfrac{(k + 1)a^2}{2 + (k + 1)a}$. Theo quy nạp, $(1)$ đúng với mọi $n \in \mathbb{N}$. *(Nguyễn Minh Đức)*

## Bài T10/344
*Cho $P(x) = x^2 - 1$. Tìm số nghiệm thực phân biệt của phương trình $P(P(\dots P(x)\dots)) = 0$ (2006 lần $P$).*

**Lời giải.** Đặt $P_n(x) = \underbrace{P(P(\dots P(x)\dots))}_{n\text{ lần }P}$. Nhận xét $P_n(x) \ge -1$ với mọi $x \in \mathbb{R}$.
- Quy nạp chứng minh với mọi $a > 0$, phương trình $P_n(x) = a$ có đúng 2 nghiệm thực phân biệt (vì $P_{n+1}(x) = a \iff P_n(x) = \sqrt{a + 1}$, do $P_n(x) + \sqrt{a + 1} > 0$).
- Quy nạp chứng minh $P_n(x) = 0$ có đúng $n + 1$ nghiệm thực phân biệt: đúng với $n = 1, 2$; nếu đúng với $n$ thì $P_{n+2}(x) = 0 \iff P_n^2(x)(P_n(x) - \sqrt{2})(P_n(x) + \sqrt{2}) = 0$, có đúng $(n + 1) + 2 = n + 3$ nghiệm thực phân biệt.

Vậy phương trình $P_{2006}(x) = 0$ có đúng **2007** nghiệm thực phân biệt. *(Nguyễn Văn Mậu)*

## Bài T11/344
*Ba tam giác $A_1B_1C_1, A_2B_2C_2, A_3B_3C_3$ có $\widehat{C_1} = \widehat{C_2} = \widehat{C_3}$, $A_1B_1 = A_2B_2 = A_3B_3$ và $B_1C_1 + C_2A_2 = B_2C_2 + C_3A_3 = B_3C_3 + C_1A_1$ $(*)$. Chứng minh ba tam giác bằng nhau.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/348/figures/giai-t11-h1.svg' | relative_url }}" alt="Hình 1 — Bổ đề hình học Bài T11/344">
  <figcaption>Hình 1 (Bài T11/344)</figcaption>
</figure>

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/348/figures/giai-t11-h2.svg' | relative_url }}" alt="Hình 2 — Dựng ba tam giác trên cùng góc xCy">
  <figcaption>Hình 2 (Bài T11/344)</figcaption>
</figure>

**Lời giải.**  
*Bước 1 (Bổ đề):* Trong tứ giác lồi $ABCD$ có $AD = BC$ nhưng $AD \nparallel BC$ thì $AB > CD$ nếu hai tia $AD, BC$ cắt nhau, và $AB < CD$ nếu hai tia $DA, CB$ cắt nhau (dựng hình bình hành $BCDE$, h. 1).

*Bước 2:* Đặt $\widehat{C_i} = \gamma$, $A_iB_i = c$, $B_iC_i = a_i$, $C_iA_i = b_i$, khi đó $a_1 + b_2 = a_2 + b_3 = a_3 + b_1$ $(1)$.
- Nếu $a_1, a_2, a_3$ đôi một khác nhau, giả sử $a_1 < a_2 < a_3 \Rightarrow b_1 < b_3 < b_2$. Dựng góc $\widehat{xCy} = \gamma$, lấy $CA'_i = b_i$, $CB'_i = a_i$ (h. 2) thì $A'_1B'_1 = A'_2B'_2 = A'_3B'_3 = c$. Nhưng $A'_3A'_2 = B'_1B'_2$ và $A'_1A'_3 = B'_2B'_3$; áp dụng Bổ đề cho các tứ giác $A'_2B'_2B'_1A'_3$ và $A'_3B'_3B'_2A'_1$ dẫn đến $A'_1B'_1 < A'_2B'_2$ (khi $a_1 \le b_1$) hoặc $A'_1B'_1 < A'_3B'_3$ (khi $a_1 \ge b_1$), mâu thuẫn.
- Nếu hai trong ba số $a_i$ bằng nhau (giả sử $a_2 = a_3 \Rightarrow b_3 = b_1$), hệ thu về $a_1 + b_2 = a_2 + b_1$, lập luận tương tự bằng Bổ đề suy ra $a_1 = a_2 = a_3$ và $b_1 = b_2 = b_3$. Vậy ba tam giác bằng nhau. *(Nguyễn Đăng Phất)*

## Bài T12/344
*Cho lục giác lồi nội tiếp $ABCDEF$. $BF$ cắt $AE, AC$ tại $M, N$; $BD$ cắt $CA, CE$ tại $P, Q$; $DF$ cắt $EC, EA$ tại $R, S$. Chứng minh $MQ, NR, PS$ đồng quy.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/348/figures/giai-t12-344.svg' | relative_url }}" alt="Hình vẽ lời giải Bài T12/344 — Lục giác nội tiếp ABCDEF">
  <figcaption>Hình 1 (Bài T12/344)</figcaption>
</figure>

**Lời giải.** Dùng hai bổ đề: *(1)* Nếu $\alpha + \beta = \alpha' + \beta' < \pi$ và $\dfrac{\sin\alpha}{\sin\beta} = \dfrac{\sin\alpha'}{\sin\beta'}$ thì $\alpha = \alpha', \beta = \beta'$; *(2)* Định lí Pascal: $S, X, P$ thẳng hàng với $X = BE \cap CF$ (chứng minh bằng Ceva dạng sin).

- *Trường hợp 1 ($AD, BE, CF$ không đồng quy):* Gọi $X = BE \cap CF$, $Y = BE \cap AD$, $Z = AD \cap CF$. Theo Pascal, $PS$ qua $X$, $NR$ qua $Y$, $MQ$ qua $Z$. Áp dụng định lí Ceva dạng sin cho các tam giác $XEF, YAB, ZCD$ rồi nhân lại và rút gọn các góc nội tiếp cùng chắn một cung, ta được:
  $$\frac{\sin X_1}{\sin X_2}\cdot\frac{\sin Y_1}{\sin Y_2}\cdot\frac{\sin Z_1}{\sin Z_2} = 1.$$
  Theo định lí Ceva đảo dạng sin cho $\triangle XYZ$, suy ra $PS, NR, MQ$ đồng quy.
- *Trường hợp 2 ($AD, BE, CF$ đồng quy tại $T$):* Theo Pascal, cả ba đường $PS, NR, MQ$ đều đi qua $T$. *(Nguyễn Minh Hà)*

## Bài L1/344
*Thanh $AB$ cứng rất nhẹ gắn bản lề ở $A$, đầu $B$ gắn vật khối lượng $m$, dây $CD$ độ dài $l$ không giãn nối $C$ trên trần với trung điểm $D$ của $AB$. Kéo $AB$ lệch góc nhỏ vuông góc với $AE$ rồi thả nhẹ. Chứng minh hệ dao động điều hòa và tính chu kì.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/348/figures/giai-l1-h1.svg' | relative_url }}" alt="Hình đề bài L1/344">
  <figcaption>Sơ đồ hệ cơ Bài L1/344</figcaption>
</figure>

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/348/figures/giai-l1-h2.svg' | relative_url }}" alt="Hình vẽ lời giải Bài L1/344">
  <figcaption>Phân tích dao động Bài L1/344</figcaption>
</figure>

**Lời giải.** Khi thanh lệch góc $\alpha$, dây $CD$ lệch góc $\beta$, $D$ lệch đoạn $x$ và $B$ lệch đoạn $2x$. Với góc nhỏ, độ nâng của $B$ là $h = 2l(1 - \cos\beta) \approx l\beta^2 \approx \dfrac{x^2}{l}$, nên thế năng $E_t \approx mg\dfrac{x^2}{l}$ và động năng $E_d = \dfrac{m}{2}(2x')^2 = 2mx'^2$.

Từ bảo toàn cơ năng $2mx'^2 + mg\dfrac{x^2}{l} = \text{const}$, đạo hàm hai vế theo $t$ thu được:

$$x'' + \frac{g}{2l}x = 0.$$

Vậy hệ dao động điều hòa với tần số góc $\omega = \sqrt{\dfrac{g}{2l}}$ và chu kì $T = 2\pi\sqrt{\dfrac{2l}{g}}$. *(Mai Anh)*

## Bài L2/344
*Cho mạch cầu điện trở như hình vẽ với $R_1 = 1\;\Omega$, $U_{PQ} = 2\text{ V}$, $R_A = 0{,}5\;\Omega$. Khi $R_4 = 0$ thì $I_A = 1\text{ A}$; khi $R_4 = 6\;\Omega$ thì $I_A = 0$; khi $R_4 \to \infty$ thì $I_A = \dfrac{1}{7}\text{ A}$. Tính $R_2, R_3, R_5$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/348/figures/giai-l2-de.svg' | relative_url }}" alt="Sơ đồ mạch cầu Bài L2/344">
  <figcaption>Mạch điện Bài L2/344</figcaption>
</figure>

**Lời giải** *(theo bạn Trịnh Văn Vương, 11T, THPT Lam Sơn, Thanh Hóa).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/348/figures/giai-l2-h1.svg' | relative_url }}" alt="Hình 1 — Mạch tương đương khi R4 = 0">
  <figcaption>Hình 1 ($R_4 = 0\;\Omega$)</figcaption>
</figure>

- Khi $R_4 = 0$ (h. 1): $U_{MQ} = I_A(R_A + R_5) = 0{,}5 + R_5$, $I_1 = 1 + \dfrac{0{,}5 + R_5}{R_2} = \dfrac{2 - (0{,}5 + R_5)}{1} = 1{,}5 - R_5$, suy ra:
  $$0{,}5 + R_5 = (0{,}5 - R_5)R_2. \qquad (1)$$
- Khi $R_4 = 6\;\Omega$, $I_A = 0$ (cầu cân bằng): $R_1 R_4 = R_2 R_3 \Rightarrow R_2 R_3 = 6$ $(2)$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/348/figures/giai-l2-h2.svg' | relative_url }}" alt="Hình 2 — Mạch tương đương khi R4 tiến ra vô cùng">
  <figcaption>Hình 2 ($R_4 \to \infty$)</figcaption>
</figure>

- Khi $R_4 \to \infty$ (h. 2): $U_{PM} = \dfrac{1}{7}(R_3 + R_5 + 0{,}5)$, $I_2 = I_1 + I_A = \dfrac{R_3 + R_5 + 1{,}5}{7} = \dfrac{13{,}5 - R_3 - R_5}{7R_2}$, suy ra:
  $$(R_3 + R_5 + 1{,}5)R_2 = 13{,}5 - R_3 - R_5. \qquad (3)$$

Giải hệ $(1), (2), (3)$ thu được hai bộ nghiệm:
- a) $R_2 = 1\;\Omega$, $R_3 = 6\;\Omega$, $R_5 = 0\;\Omega$;
- b) $R_2 = 3\;\Omega$, $R_3 = 2\;\Omega$, $R_5 = 0{,}25\;\Omega$. *(Nguyễn Văn Thuận)*
