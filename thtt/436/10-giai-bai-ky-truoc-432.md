---
layout: thtt_article
title: "Giải bài kì trước (Các bài của số 432)"
slug: "10-giai-bai-ky-truoc-432"
section: "Giải bài kì trước"
author: "Ban Biên tập THTT"
issue: 436
month: "10"
year: 2013
magazine_pages: "18–27"
pages: "18–27"
lang: vi
permalink: /thtt/436/10-giai-bai-ky-truoc-432/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/436/photos/header-giaibaikytruoc.webp' | relative_url }}" alt="Giải bài kì trước">
</figure>

### Bài T1/432
*Cho $2013$ số tự nhiên từ $1$ đến $2013$ xếp theo thứ tự tùy ý. Lấy số thứ nhất trừ $1$, số thứ hai trừ $2$, ..., số thứ $2013$ trừ $2013$. Hỏi tích của $2013$ số mới lập được là số lẻ hay số chẵn?*

**Lời giải.** Trong các số từ $1$ đến $2013$ có $1006$ số chẵn ($2, 4, \dots, 2012$) và $1007$ số lẻ ($1, 3, \dots, 2013$) $(*)$.

Gọi $a_1, a_2, \dots, a_{2013}$ là hoán vị của $1, 2, \dots, 2013$. Nếu tích $A = (a_1 - 1)(a_2 - 2)\cdots(a_{2013} - 2013)$ là số lẻ thì mọi thừa số đều lẻ, kéo theo $a_2, a_4, \dots, a_{2012}$ ($1006$ số) là số lẻ và $a_1, a_3, \dots, a_{2013}$ ($1007$ số) là số chẵn — trái với $(*)$. Do đó $A$ có ít nhất một thừa số chẵn, tức $A$ là số chẵn. $\blacksquare$

*Nhận xét.* Cách khác: xét tổng $B = \sum_{k=1}^{2013} (a_k - k) = 0$; tổng $2013$ số lẻ phải là số lẻ nên ít nhất một số hạng chẵn. Tuyên dương các bạn có lời giải đúng ở Phú Thọ, Vĩnh Phúc, Nghệ An, Quảng Ngãi. *(Việt Hải)*

### Bài T2/432
*Cho tam giác nhọn $ABC$ có tâm đường tròn ngoại tiếp $O$. Tia $AO$ cắt cạnh $BC$ tại $D$. Trên $AB, AC$ lần lượt lấy $E, F$ sao cho $DE = DB, \; DF = DC$. Chứng minh $DA$ là tia phân giác của góc $EDF$.*

**Lời giải.** (Hình vẽ)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/436/figures/fig-10-t2.svg' | relative_url }}" alt="Hình vẽ Bài T2/432">
  <figcaption>Hình vẽ Bài T2/432</figcaption>
</figure>

Ta có $OA = OB = OC$. Tam giác $DFC$ cân tại $D$ nên $\widehat{DFC} = \widehat{DCF}$ $(1)$.

Lại có $\widehat{DFC} = \widehat{DAC} + \widehat{ADF} = \widehat{OAC} + \widehat{ADF} = \widehat{OCA} + \widehat{ADF}$ $(2)$, và $\widehat{DCF} = \widehat{OCA} + \widehat{OCD} = \widehat{OCA} + \widehat{OCB}$ $(3)$.

Từ $(1), (2), (3)$ suy ra $\widehat{ADF} = \widehat{OCB}$ $(4)$. Tương tự $\widehat{ADE} = \widehat{OBC}$ $(5)$.

Vì $\triangle OBC$ cân tại $O$ nên $\widehat{ADE} = \widehat{ADF}$, và tia $DA$ nằm giữa hai tia $DE, DF$ nên $DA$ là tia phân giác của $\widehat{EDF}$. $\blacksquare$

*Nhận xét.* Tuyên dương các bạn có lời giải đúng và ngắn gọn ở Phú Thọ, Thanh Hóa, Nghệ An, Quảng Ngãi, Tiền Giang, Bình Định. *(Nguyễn Xuân Bình)*

### Bài T3/432
*Tìm tất cả các số nguyên dương $a, b$ ($a \ge 2, b \ge 2$) với $a + b \vdots 4$ thỏa mãn*

$$\frac{a(a - 1) + b(b - 1)}{(a + b)(a + b - 1)} = \frac{1}{2}. \tag{1}$$

**Lời giải.** Với $a \ge 2, b \ge 2$, phương trình $(1)$ tương đương với

$$2(a^2 - a + b^2 - b) = (a + b)^2 - a - b \Leftrightarrow (a - b)^2 = a + b. \tag{2}$$

Vì $a + b \vdots 4$ nên đặt $a + b = 4k$ ($k \in \mathbb{N}^*$). Từ $(2)$ suy ra $(a - b)^2 = 4k$, nên $k = t^2$ ($t \in \mathbb{Z}, t \ne 0$). Khi đó $a + b = 4t^2$ và $a - b = \pm 2t$, dẫn đến $(a; b) = (2t^2 + t; \; 2t^2 - t)$ hoặc $(2t^2 - t; \; 2t^2 + t)$.

Điều kiện $a \ge 2, b \ge 2 \Leftrightarrow 2t^2 \pm t \ge 2 \Leftrightarrow t \le -2$ hoặc $t \ge 2$ ($t \in \mathbb{Z}$).

Vậy các cặp $(a; b)$ cần tìm là $(2t^2 + t; \; 2t^2 - t)$ và $(2t^2 - t; \; 2t^2 + t)$ với $t \in \mathbb{Z}, \; |t| \ge 2$. $\blacksquare$

*Nhận xét.* Tuyên dương các bạn có lời giải tốt ở Vĩnh Phúc, Thanh Hóa, Nghệ An, Quảng Ngãi, TP. Hồ Chí Minh, Phú Yên. *(Trần Hữu Nam)*

### Bài T4/432
*Tìm $x, y$ thỏa mãn*

$$\begin{cases} x\sqrt{x} + y\sqrt{y} = 2 & (1) \\ x^3 + 2y^2 \le y^3 + 2x & (2) \end{cases}$$

**Lời giải.** Điều kiện $x \ge 0, y \ge 0$. Bình phương hai vế của $(1)$ được $x^3 = 4 - 2xy\sqrt{xy} - y^3$ $(3)$. Thay $(3)$ vào $(2)$:

$$4 - 2xy\sqrt{xy} - y^3 + 2y^2 \le y^3 + 2x \Leftrightarrow y\sqrt{y}(x\sqrt{x} + y\sqrt{y}) + x \ge 2 + y^2.$$

Kết hợp $(1)$ suy ra $2y\sqrt{y} + x \ge x\sqrt{x} + y\sqrt{y} + y^2 \Leftrightarrow x + y\sqrt{y} \ge x\sqrt{x} + y^2$ $(4)$.

Áp dụng BĐT Cauchy: $(\sqrt{x} + x\sqrt{x}) + (y + y^2) \ge 2x + 2y\sqrt{y} \Leftrightarrow \sqrt{x} + y \ge (x + y\sqrt{y}) + (x + y\sqrt{y} - x\sqrt{x} - y^2) \ge x + y\sqrt{y}$ (do $(4)$).

Do đó $(1 + x) + (1 + y^2) \ge 2\sqrt{x} + 2y \ge 2x + 2y\sqrt{y} \ge x + y\sqrt{y} + x\sqrt{x} + y^2 \Rightarrow x\sqrt{x} + y\sqrt{y} \le 2$.

Đẳng thức xảy ra khi và chỉ khi $x = 1, y = 1$. Thử lại thỏa mãn. Hệ có nghiệm duy nhất $(x; y) = (1; 1)$. $\blacksquare$

*Nhận xét.* Tuyên dương các bạn có lời giải tốt ở Phú Thọ, Nam Định, Quảng Ngãi, TP. Hồ Chí Minh. *(Phạm Thị Bạch Ngọc)*

### Bài T5/432
*Cho đường tròn $(O)$ đường kính $AB$, điểm $C \in (O)$ ($C \ne A, B$). Điểm $P \in AB$ sao cho $BP = AC$. Kẻ $PH \perp AC$ tại $H$. Phân giác góc $CAB$ cắt $(O)$ tại $E$ và cắt $PH$ tại $F$. Đường thẳng $CF$ cắt $(O)$ tại $N$. Chứng minh $CN$ đi qua trung điểm của $AP$.*

**Lời giải.** (Hình vẽ)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/436/figures/fig-10-t5.svg' | relative_url }}" alt="Hình vẽ Bài T5/432">
  <figcaption>Hình vẽ Bài T5/432</figcaption>
</figure>

Ta có $PH \parallel BC$ (cùng vuông góc $AC$). Gọi $I = CF \cap AB$. Theo định lí Thales trong $\triangle CIB$ có $\dfrac{FI}{FC} = \dfrac{PI}{PB}$ $(1)$.

Mặt khác $AF$ là phân giác góc $CAI$ nên $\dfrac{FI}{FC} = \dfrac{AI}{AC}$ $(2)$.

Từ $(1), (2)$ và $BP = AC$, suy ra $IP = IA$, hay $CN$ đi qua trung điểm của $AP$. $\blacksquare$

*Nhận xét.* Bạn Nguyễn Đức Thuận (Phú Thọ) còn nhận xét $E, P, N$ thẳng hàng. Tuyên dương các bạn có lời giải tốt ở Phú Thọ, Hà Nội, Hà Nam, Quảng Ngãi. *(Nguyễn Thanh Hồng)*

### Bài T6/432
*Cho $a, b, c > 0$. Chứng minh rằng*

$$\left(\frac{1}{a} + \frac{2}{b + c} + \frac{3}{a + b + c}\right)^2 + \left(\frac{1}{b} + \frac{2}{c + a} + \frac{3}{a + b + c}\right)^2 + \left(\frac{1}{c} + \frac{2}{a + b} + \frac{3}{a + b + c}\right)^2 \ge \frac{81}{a^2 + b^2 + c^2}.$$

**Lời giải.** Với mọi $x, y, z > 0$, ta có $x^2 + y^2 + z^2 \ge \dfrac{1}{3}(x + y + z)^2$ $(1)$ và $\dfrac{1}{x} + \dfrac{1}{y} + \dfrac{1}{z} \ge \dfrac{9}{x + y + z}$ $(2)$.

Gọi vế trái là $A$. Áp dụng $(1)$:

$$A \ge \frac{1}{3}\left(\frac{1}{a} + \frac{1}{b} + \frac{1}{c} + \frac{2}{b + c} + \frac{2}{c + a} + \frac{2}{a + b} + \frac{9}{a + b + c}\right)^2. \tag{3}$$

Áp dụng $(2)$: $\dfrac{1}{a} + \dfrac{1}{b} + \dfrac{1}{c} \ge \dfrac{9}{a + b + c}$ và $\dfrac{2}{b + c} + \dfrac{2}{c + a} + \dfrac{2}{a + b} \ge \dfrac{9}{a + b + c}$.

Do đó tổng trong ngoặc $\ge \dfrac{27}{a + b + c}$ $(4)$. Từ $(3), (4)$ và $(1)$ suy ra

$$A \ge \frac{1}{3}\left(\frac{27}{a + b + c}\right)^2 = \frac{243}{(a + b + c)^2} \ge \frac{81}{a^2 + b^2 + c^2}.$$

Đẳng thức xảy ra khi và chỉ khi $a = b = c$. $\blacksquare$

*Nhận xét.* Tuyên dương các bạn có lời giải tốt ở Thanh Hóa, Nghệ An, Hà Tĩnh, Bến Tre, Bình Định, Quảng Nam, Phú Yên, Quảng Bình, Long An. *(Nguyễn Anh Dũng)*

### Bài T7/432
*Cho $\triangle ABC$ nội tiếp $(O)$. Đường tròn $(O')$ tiếp xúc với hai cạnh $AB, AC$ tại $P, Q$ và tiếp xúc trong với $(O)$ tại $S$. Hai đường thẳng $SP, SQ$ cắt lại $(O)$ tại $M, N$. Gọi $E, D, F$ lần lượt là hình chiếu vuông góc của $S$ lên $AM, MN, NA$. Chứng minh $DE = DF$.*

**Lời giải.** (Hình vẽ)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/436/figures/fig-10-t7.svg' | relative_url }}" alt="Hình vẽ Bài T7/432">
  <figcaption>Hình vẽ Bài T7/432</figcaption>
</figure>

Từ $\widehat{O'PS} = \widehat{O'SP} = \widehat{OSM} = \widehat{OMS}$ suy ra $O'P \parallel OM$. Do $O'P \perp AB$ nên $OM \perp AB$, tức $M$ là điểm chính giữa cung $\widehat{AB}$ không chứa $C$. Tương tự $N$ là điểm chính giữa cung $\widehat{AC}$ không chứa $B$.

Suy ra $\widehat{MAP} = \widehat{MSB} = \widehat{MSA} \Rightarrow \triangle MSA \sim \triangle MAP$ (g.g) $\Rightarrow \dfrac{SM}{AM} = \dfrac{SA}{AP}$. Tương tự $\dfrac{SN}{AN} = \dfrac{SA}{AQ}$. Vì $AP = AQ$ nên

$$\frac{SM}{SN} = \frac{AM}{AN}. \tag{1}$$

Bốn điểm $M, D, S, E$ cùng nằm trên đường tròn đường kính $SM$, nên $\widehat{DSE} = \widehat{AMN}$. Theo định lí sin trong $\triangle SED$ có $DE = SM \sin\widehat{DSE} = SM \sin\widehat{AMN}$. Tương tự $DF = SN \sin\widehat{ANM}$.

Do đó $\dfrac{DE}{DF} = \dfrac{SM \sin\widehat{AMN}}{SN \sin\widehat{ANM}} = \dfrac{AM \sin\widehat{AMN}}{AN \sin\widehat{ANM}} = 1$ (theo định lí sin trong $\triangle AMN$). Vậy $DE = DF$. $\blacksquare$

*Nhận xét.* Bản chất của bài toán là tính chất tứ giác điều hòa (IMO 2003, Bài 4). Tuyên dương đông đảo bạn đọc trên cả nước có lời giải gọn đẹp. *(Hồ Quang Vinh)*

### Bài T8/432
*Giả sử $a, b, c \in \mathbb{R}$ sao cho đa thức $P(x) = x^4 + ax^3 + bx^2 + cx + 1$ có ít nhất một nghiệm thực. Tìm tất cả các bộ $(a; b; c)$ để $a^2 + b^2 + c^2$ đạt giá trị nhỏ nhất.*

**Lời giải.** Gọi $x$ là một nghiệm thực của $P(x)$. Ta có $x^4 + 1 = -x(ax^2 + bx + c)$. Theo BĐT Cauchy–Schwarz:

$$(x^4 + 1)^2 = x^2(ax^2 + bx + c)^2 \le x^2(a^2 + b^2 + c^2)(x^4 + x^2 + 1) \Rightarrow a^2 + b^2 + c^2 \ge \frac{(x^4 + 1)^2}{x^6 + x^4 + x^2}.$$

Khảo sát $f(x) = \dfrac{(x^4 + 1)^2}{x^6 + x^4 + x^2}$ cho thấy $\min f(x) = \dfrac{4}{3}$, đạt được khi $x = 1$ hoặc $x = -1$.

- Khi $x = 1$: dấu bằng xảy ra khi $a = b = c$ và $2 = -(a + b + c) \Rightarrow a = b = c = -\dfrac{2}{3}$.
- Khi $x = -1$: dấu bằng xảy ra khi $a = -b = c$ và $2 = -(-a + b - c) \Rightarrow a = c = \dfrac{2}{3}, \; b = -\dfrac{2}{3}$.

Vậy các bộ $(a; b; c)$ cần tìm là $\left(-\dfrac{2}{3}; -\dfrac{2}{3}; -\dfrac{2}{3}\right)$ và $\left(\dfrac{2}{3}; -\dfrac{2}{3}; \dfrac{2}{3}\right)$. $\blacksquare$

*Nhận xét.* Tuyên dương các bạn có lời giải tốt ở Bắc Ninh, Nam Định, Thanh Hóa, Hà Tĩnh, Bình Định, TP. Hồ Chí Minh. *(Tạ Ngọc Trí)*

### Bài T9/432
*Cho hai số thực $a, b$ thỏa mãn $a^p - b^p \in \mathbb{N}^*$ với mọi số nguyên tố $p$. Chứng minh $a, b \in \mathbb{Z}$.*

**Lời giải.**

i) Trước hết chứng minh $a, b \in \mathbb{Q}$. Nếu $ab = 0$ thì hiển nhiên. Nếu $ab \ne 0$:

- $(a^5 - b^5)^2 - (a^7 - b^7)(a^3 - b^3) = a^3 b^3 (a^2 - b^2)^2 \Rightarrow a^3 b^3 \in \mathbb{Q}$.
- $(a^7 - b^7)^2 - (a^{11} - b^{11})(a^3 - b^3) = a^3 b^3 (a^2 - b^2)^2(a^2 + b^2)^2 \Rightarrow (a^2 + b^2)^2 \in \mathbb{Q}$.
- Do $(a^2 + b^2)^2 = (a^2 - b^2)^2 + 4a^2 b^2 \in \mathbb{Q} \Rightarrow a^2 b^2 \in \mathbb{Q} \Rightarrow ab = \dfrac{a^3 b^3}{a^2 b^2} \in \mathbb{Q}$.
- $(a^5 - b^5)(a^{11} - b^{11}) - (a^{13} - b^{13})(a^3 - b^3) = a^3 b^3 (a^2 - b^2)^2(a^2 + b^2)(a^4 + b^4) \Rightarrow (a^2 + b^2)(a^4 + b^4) \in \mathbb{Q}$.
- Lại có $(a^3 - b^3)^2 + 2a^3 b^3 + a^2 b^2(a^2 + b^2) = a^6 + b^6 + a^2 b^2(a^2 + b^2) = (a^2 + b^2)(a^4 + b^4) \in \mathbb{Q} \Rightarrow a^2 + b^2 \in \mathbb{Q}$.
- Từ đó $a - b = \dfrac{a^3 - b^3}{a^2 + b^2 + ab} \in \mathbb{Q}$ và $a + b = \dfrac{a^2 - b^2}{a - b} \in \mathbb{Q}$, suy ra $a, b \in \mathbb{Q}$.

ii) Đặt $a = \dfrac{m}{n}, \; b = \dfrac{k}{n}$ ($m, k \in \mathbb{Z}, n \in \mathbb{N}^*$) với $(m, n) = (k, n) = 1$. Khi đó $m^p - k^p \vdots n^p$ với mọi số nguyên tố $p$.

Giả sử $n > 1$ và $q$ là ước nguyên tố của $n$. Từ $(m^3 - k^3)(m^2 + k^2) - (m^3 + k^3)(m^2 - k^2) = 2m^2 k^2(m - k) \vdots q^2$ suy ra $m \equiv k \pmod{q}$. Với mọi số nguyên tố $p > q$: $m^p - k^p = (m - k)(m^{p-1} + \dots + k^{p-1}) \vdots q^p$. Vì $m^{p-1} + \dots + k^{p-1} \equiv pk^{p-1} \not\equiv 0 \pmod{q}$ nên $m - k \vdots q^p$, suy ra $|m - k| \ge q^p$ với vô số số nguyên tố $p > q$, vô lí. Vậy $n = 1$, tức $a, b \in \mathbb{Z}$. $\blacksquare$

*Nhận xét.* Bài toán khó; ba bạn gửi lời giải nhưng đều chưa hoàn chỉnh. *(Đặng Hùng Thắng)*

### Bài T10/432
*Cho dãy $(u_n)$ xác định bởi $u_1 = \dfrac{1}{1 + a}$ và $\dfrac{1}{u_{n+1}} = \dfrac{1}{u_n^2} - \dfrac{1}{u_n} + 1$ ($\forall n \ge 1$), với $a \in \mathbb{R}, a \ne -1$. Đặt $S_n = \sum_{k=1}^n u_k, \; P_n = \prod_{k=1}^n u_k$. Tính $aS_n + P_n$.*

**Lời giải.** *(Theo bạn Đoàn Phú Thiện, 10A1, THPT Lê Hồng Phong, Tây Hòa, Phú Yên)*

Đặt $v_n = \dfrac{1}{u_n} - 1$. Ta có $v_1 = a$ và $v_{n+1} = v_n(v_n + 1)$ $(1)$.

Nếu $a = 0$ thì $u_n = 1 \; (\forall n) \Rightarrow aS_n + P_n = 1$.

Nếu $a \ne 0$ thì $v_n \ne 0 \; (\forall n)$. Từ $(1)$ có $u_n = \dfrac{1}{v_n + 1} = \dfrac{v_n}{v_{n+1}} = \dfrac{1}{v_n} - \dfrac{1}{v_{n+1}}$ $(2)$.

Do đó

$$aS_n + P_n = a\left(\frac{1}{v_1} - \frac{1}{v_{n+1}}\right) + \frac{v_1}{v_{n+1}} = a\left(\frac{1}{a} - \frac{1}{v_{n+1}}\right) + \frac{a}{v_{n+1}} = 1. \quad \blacksquare$$

*Nhận xét.* Tuyên dương các bạn có lời giải đúng ở Phú Thọ, Hưng Yên, Nghệ An, Quảng Bình, TP. Hồ Chí Minh, Bình Định, Tiền Giang, Bến Tre, Long An. *(Nguyễn Minh Đức)*

### Bài T11/432
*Tìm tất cả các hàm số $f : \mathbb{R}^+ \to \mathbb{R}^+$ thỏa mãn: a) $f$ nghịch biến trên $\mathbb{R}^+$; b) $f(2x) = 2012^{-x} f(x), \; \forall x \in \mathbb{R}^+$.*

**Lời giải.** Đặt $h(x) = 2012^x f(x)$ thì phương trình trở thành $h(2x) = h(x), \; \forall x > 0$ $(3)$.

Đặt $x = 2^t$ và $g(t) = 2012^{2^t} f(2^t)$ thì $g(t + 1) = g(t), \; \forall t \in \mathbb{R}$, nên $g$ tuần hoàn chu kì $1$ và bị chặn; suy ra $f$ cũng bị chặn trên $\mathbb{R}^+$.

Với $x > y > 0$, theo $(3)$ ta có $h(x) - h(y) = 2012^{\frac{x}{2^n}} f\!\left(\frac{x}{2^n}\right) - 2012^{\frac{y}{2^n}} f\!\left(\frac{y}{2^n}\right)$. Tách

$$2\bigl(h(x) - h(y)\bigr) = \underbrace{\left(2012^{\frac{x}{2^n}} - 2012^{\frac{y}{2^n}}\right)\left(f\!\left(\frac{x}{2^n}\right) + f\!\left(\frac{y}{2^n}\right)\right)}_{u_n \to 0} + \underbrace{\left(2012^{\frac{x}{2^n}} + 2012^{\frac{y}{2^n}}\right)\left(f\!\left(\frac{x}{2^n}\right) - f\!\left(\frac{y}{2^n}\right)\right)}_{v_n < 0}.$$

Cho $n \to +\infty$ ta được $h(x) \le h(y)$.

Mặt khác, chọn $n = \left[\log_2 \dfrac{x}{y}\right]$ thì $2^n y \le x < 2^{n+1} y \Rightarrow h(y) = h(2^n y) \ge h(x) \ge h(2^{n+1} y) = h(y) \Rightarrow h(x) \equiv c > 0$.

Vậy $f(x) = \dfrac{c}{2012^x}$ ($c > 0$ tùy ý). Thử lại thỏa mãn. $\blacksquare$

*Nhận xét.* Tuyên dương các bạn có lời giải đúng ở Hưng Yên, Thái Bình, Thanh Hóa, Nghệ An. *(Nguyễn Văn Mậu)*

### Bài T12/432
*Cho $\triangle ABC$ nội tiếp $(O)$, đường kính $AD$. Điểm $E$ thuộc tia đối tia $DA$. Đường thẳng qua $E$ vuông góc $AD$ cắt $BC$ tại $T$. Dựng tiếp tuyến $TP$ của $(O)$ sao cho $P$ và $A$ nằm khác phía đối với $BC$; $AP$ cắt $TE$ tại $Q$. Gọi $M$ là trung điểm $AQ$; $TM$ cắt $AB, AC$ lần lượt tại $X, Y$. Chứng minh $M$ là trung điểm $XY$.*

**Lời giải.** (Hình vẽ)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/436/figures/fig-10-t12.svg' | relative_url }}" alt="Hình vẽ Bài T12/432">
  <figcaption>Hình vẽ Bài T12/432</figcaption>
</figure>

Gọi $K, L, R$ lần lượt là giao điểm của $ET$ với $AB, AC$ và đường thẳng qua $A$ song song $XY$.

Vì $\widehat{DCL} = 90^\circ = \widehat{DEL}$ nên tứ giác $DCLE$ nội tiếp. Dùng góc định hướng:

$$(LC, LK) \equiv (LC, LE) \equiv (DC, DE) \equiv (DC, DA) \equiv (BC, BA) \equiv (BC, BK) \pmod{\pi},$$

suy ra tứ giác $BKCL$ nội tiếp. Mặt khác

$$(QP, QT) \equiv (QP, AB) + (AB, QT) \equiv (AP, AB) + (DB, DA) \equiv (PA, BA) + (PB, PA) \equiv (BP, BA) \equiv (PT, PQ) \pmod{\pi},$$

nên $\triangle TPQ$ cân tại $T$. Kết hợp với $TP$ tiếp xúc $(O)$ và $BKCL$ nội tiếp ta có $TQ^2 = TP^2 = \overline{TB} \cdot \overline{TC} = \overline{TK} \cdot \overline{TL}$.

Chú ý $MA = MQ$ và $AR \parallel MT$, suy ra $TQ = TR$. Theo hệ thức Newton, $A(XYMR) = A(KLQR) = (KLQR) = -1$. Vì $XY \parallel AR$ nên $MX = MY$. $\blacksquare$

*Nhận xét.* Bạn Vũ Tuấn Anh (Nam Định) nhận xét không cần giả thiết $A$ và $P$ nằm khác phía đối với $BC$. Tuyên dương các bạn có lời giải tốt ở Hòa Bình, Hưng Yên, Thanh Hóa, Nghệ An, Hà Tĩnh, Quảng Bình, Quảng Trị, Bà Rịa–Vũng Tàu, TP. Hồ Chí Minh. *(Nguyễn Minh Hà)*

### Bài L1/432
*Vật $1$ được thả không vận tốc đầu từ đỉnh $A$ của máng nghiêng $AC$ có góc nghiêng $\alpha$ so với phương ngang. Cùng lúc đó, từ điểm $B$ cùng độ cao với $C$ ($BA \perp BC$) người ta ném vật $2$ với vận tốc đầu $v_0$. Biết hai vật gặp nhau đồng thời tại $C$ với cùng độ lớn vận tốc. Cho $AB = h = 1\text{m}, \; g = 10\text{m/s}^2$, bỏ qua ma sát. Xác định: a) Góc $\alpha$ và góc ném $\beta$ của vật $2$; b) Vận tốc $v_0$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/436/figures/fig-10-l1.svg' | relative_url }}" alt="Hình vẽ Bài L1/432">
  <figcaption>Hình vẽ Bài L1/432</figcaption>
</figure>

**Lời giải.** Theo bảo toàn cơ năng, vận tốc vật $1$ tại $C$ là $v_0 = \sqrt{2gh} = 2\sqrt{5}\text{ (m/s)}$, đây cũng là vận tốc ném của vật $2$.

Thời gian chuyển động của vật $1$ là $t_1 = \sqrt{\dfrac{2h}{g\sin^2\alpha}} = \sqrt{\dfrac{2h}{g}}\cdot\dfrac{1}{\sin\alpha}$; của vật $2$ là $t_2 = \dfrac{2v_0 \sin\beta}{g} = \sqrt{\dfrac{2h}{g}}\cdot 2\sin\beta$.

Từ $t_1 = t_2$ suy ra $\sin\alpha = \dfrac{1}{2\sin\beta}$ $(1)$.

Tầm xa của vật $2$: $s = \dfrac{v_0^2 \sin 2\beta}{g} = h\cot\alpha \Leftrightarrow 2h\sin 2\beta = \dfrac{h\sqrt{1 - \sin^2\alpha}}{\sin\alpha}$ $(2)$.

Thay $(1)$ vào $(2)$: $4\sin\beta\cos\beta = \sqrt{1 - \dfrac{1}{4\sin^2\beta}} \cdot 2\sin\beta \Leftrightarrow 16\sin^4\beta - 12\sin^2\beta - 1 = 0 \Leftrightarrow \sin\beta = \dfrac{1}{2}\sqrt{\dfrac{3 + \sqrt{13}}{2}}$.

Suy ra $\sin\alpha = \sqrt{\dfrac{2}{3 + \sqrt{13}}} \Rightarrow \beta \approx 65,32^\circ; \; \alpha \approx 33,38^\circ$. $\blacksquare$

*Nhận xét.* Tuyên dương các bạn ở Hòa Bình, Thanh Hóa, Nghệ An, Quảng Ngãi, Đăk Lăk. *(Nguyễn Xuân Quang)*

### Bài L2/432
*Trên mặt bàn nhẵn nằm ngang đặt hai khối hộp nhỏ cùng khối lượng $m$, nối bằng lò xo nhẹ độ cứng $k$, chiều dài tự nhiên $l_0$. Khối hộp bên phải nối với một vật nặng khối lượng $m$ bằng dây nhẹ không giãn vắt qua ròng rọc nhẹ (hình vẽ). Thả nhẹ vật nặng. Tìm khoảng cách cực tiểu và cực đại giữa hai khối hộp và các thời điểm đạt được.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/436/figures/fig-10-l2-de.svg' | relative_url }}" alt="Hình vẽ đề bài L2/432">
  <figcaption>Hình vẽ Bài L2/432</figcaption>
</figure>

**Lời giải.** Vì dây không giãn, hệ tương đương hai vật $m_2 = m$ và $m_1 = 2m$ nối bởi lò xo $(k, l_0)$ đặt trên mặt phẳng nhẵn, vật $2m$ chịu lực kéo không đổi $F = mg$. Khối tâm $G$ cách $m_1$ đoạn $l_1 = \dfrac{l_0}{3}$, cách $m_2$ đoạn $l_2 = \dfrac{2l_0}{3}$ (h.1). Gia tốc khối tâm $a = \dfrac{mg}{3m} = \dfrac{g}{3}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/436/figures/fig-10-l2-h1.svg' | relative_url }}" alt="Hình 1 — Hệ tương đương bài L2/432">
  <figcaption>Hình 1</figcaption>
</figure>

Trong hệ quy chiếu gắn với khối tâm $G$ (trục $Ox$ dọc lò xo, gốc $O \equiv G$, h.2), hai vật dao động như gắn vào $G$ cố định bằng hai lò xo $k_1 = 3k$ và $k_2 = \dfrac{3k}{2}$:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/436/figures/fig-10-l2-h2.svg' | relative_url }}" alt="Hình 2 — Hệ quy chiếu khối tâm bài L2/432">
  <figcaption>Hình 2</figcaption>
</figure>

- Với vật $m_1 = 2m$: $-k_1(x_1 - l_1) - 2ma + mg = 2m x_1'' \Leftrightarrow x_1'' = -\dfrac{3k}{2m}x_1 + \dfrac{g}{6} + \dfrac{kl_0}{2m}$. Với điều kiện đầu $x_1(0) = \dfrac{l_0}{3}, \; x_1'(0) = 0$, ta được

$$x_1 = \frac{mg}{9k}\sin\left(\omega t - \frac{\pi}{2}\right) + \frac{mg}{9k} + \frac{l_0}{3}, \qquad \omega = \sqrt{\frac{3k}{2m}}.$$

- Với vật $m_2 = m$: $k_2(-x_2 - l_2) - ma = m x_2'' \Leftrightarrow x_2'' = -\dfrac{3k}{2m}x_2 - \dfrac{kl_0}{m} - \dfrac{g}{3}$. Với $x_2(0) = -\dfrac{2l_0}{3}, \; x_2'(0) = 0$, ta được

$$x_2 = \frac{2mg}{9k}\sin\left(\omega t + \frac{\pi}{2}\right) - \frac{2l_0}{3} - \frac{2mg}{9k}.$$

Khoảng cách giữa hai vật là

$$S = x_1 - x_2 = \frac{mg}{3k}\sin\left(\omega t - \frac{\pi}{2}\right) + l_0 + \frac{mg}{3k}.$$

Do đó:
- $S_{\min} = l_0$ tại các thời điểm $t = \dfrac{2\pi}{\omega} k$ ($k \in \mathbb{N}$).
- $S_{\max} = l_0 + \dfrac{2mg}{3k}$ tại các thời điểm $t = (2k + 1)\dfrac{\pi}{\omega}$ ($k \in \mathbb{N}$). $\blacksquare$

*Nhận xét.* Bài toán tương đối khó, rất tiếc chưa có bạn nào gửi lời giải hoàn chỉnh. *(Trần Khánh Hải)*
