---
layout: thtt_article
title: "Giải bài kì trước (Các bài của số 346)"
slug: "10-giai-bai-ky-truoc-346"
section: "Giải bài kì trước"
author: "Ban Biên tập THTT"
issue: 350
month: "08"
year: 2006
magazine_pages: "18–28"
pages: "18–28"
lang: vi
permalink: /thtt/350/10-giai-bai-ky-truoc-346/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/350/photos/banner-giai-bai.webp' | relative_url }}" alt="Chuyên mục Giải bài kì trước">
</figure>

### Bài T1/346 (Lớp 6)

*So sánh $\dfrac{1}{1002}$ với tổng $A$ gồm $2006$ số hạng: $A = \dfrac{2}{2005 + 1} + \dfrac{2^2}{2005^2 + 1} + \dots + \dfrac{2^{n+1}}{2005^{2^n} + 1} + \dots + \dfrac{2^{2006}}{2005^{2^{2005}} + 1}$.*

**Lời giải.** Với mọi $m, k > 1$ ta có $\dfrac{m}{k - 1} - \dfrac{m}{k + 1} = \dfrac{2m}{k^2 - 1} \Rightarrow \dfrac{m}{k + 1} = \dfrac{m}{k - 1} - \dfrac{2m}{k^2 - 1} \quad (*)$.

Áp dụng $(*)$ lần lượt cho $k = 2005, 2005^2, 2005^{2^2}, \dots, 2005^{2^{2005}}$ với $m = 2, 2^2, 2^3, \dots, 2^{2006}$ rồi cộng $2006$ đẳng thức theo vế, các số hạng trung gian triệt tiêu nhau còn lại:

$$A = \frac{2}{2005 - 1} - \frac{2^{2007}}{2005^{2^{2006}} - 1} = \frac{1}{1002} - \frac{2^{2007}}{2005^{2^{2006}} - 1} < \frac{1}{1002}. \quad \square$$

*(Việt Hải)*

### Bài T2/346 (Lớp 7)

*Cho ba số nguyên $a, b, c$ đôi một khác nhau và khác $0$, thỏa mãn $a + b + c = 0$. Tính $P = \left(\dfrac{a - b}{c} + \dfrac{b - c}{a} + \dfrac{c - a}{b}\right)\left(\dfrac{c}{a - b} + \dfrac{a}{b - c} + \dfrac{b}{c - a}\right)$.*

**Lời giải.** Đặt $x = \dfrac{a - b}{c}, y = \dfrac{b - c}{a}, z = \dfrac{c - a}{b}$. Khi đó $P = 3 + \dfrac{y + z}{x} + \dfrac{x + z}{y} + \dfrac{x + y}{z}$.

Ta có $y + z = \dfrac{b - c}{a} + \dfrac{c - a}{b} = \dfrac{(b - a)(b + a - c)}{ab} = \dfrac{2c(a - b)}{ab}$ (vì $a + b = -c$), nên $\dfrac{y + z}{x} = \dfrac{2c^2}{ab}$. Tương tự $\dfrac{x + z}{y} = \dfrac{2a^2}{bc}$, $\dfrac{x + y}{z} = \dfrac{2b^2}{ac}$.

Do $a + b + c = 0 \Rightarrow a^3 + b^3 + c^3 = 3abc$, suy ra:

$$P = 3 + 2\frac{a^3 + b^3 + c^3}{abc} = 3 + 2 \cdot 3 = 9. \quad \square$$

*(Nguyễn Xuân Bình — Lưu ý kết quả đúng cho mọi số thực $a, b, c$ đôi một khác nhau, khác $0$ có tổng bằng $0$.)*

### Bài T3/346

*Cho $a, b, c > 0$ thỏa mãn $abc \le 1$. Chứng minh $\dfrac{a}{c} + \dfrac{b}{a} + \dfrac{c}{b} \ge a + b + c$. Đẳng thức xảy ra khi nào?*

**Lời giải.** Theo BĐT Cauchy cho ba số dương và giả thiết $\sqrt[3]{abc} \le 1$:

$$\frac{a}{c} + \frac{a}{c} + \frac{c}{b} \ge 3\sqrt[3]{\frac{a^2}{bc}} = \frac{3a}{\sqrt[3]{abc}} \ge 3a.$$

Tương tự $\dfrac{2b}{a} + \dfrac{a}{c} \ge 3b$ và $\dfrac{2c}{b} + \dfrac{b}{a} \ge 3c$. Cộng ba BĐT theo vế rồi chia cho $3$ ta được $\dfrac{a}{c} + \dfrac{b}{a} + \dfrac{c}{b} \ge a + b + c$. Dấu bằng xảy ra khi và chỉ khi $a = b = c = 1$. $\square$

*(Nguyễn Anh Dũng — Tuyên dương bạn Trần Nhật Tân (Hà Tây) đã tổng quát: $\left(\dfrac{a}{c}\right)^n + \left(\dfrac{b}{a}\right)^n + \left(\dfrac{c}{b}\right)^n \ge a^n + b^n + c^n, \ \forall n \in \mathbb{N}$.)*

### Bài T4/346

*Giải phương trình $2\sqrt{2x + 4} + 4\sqrt{2 - x} = \sqrt{9x^2 + 16} \quad (1)$.*

**Lời giải.** Điều kiện $-2 \le x \le 2$. Bình phương hai vế của $(1)$ và rút gọn:

$$8(4 - x^2) + 16\sqrt{2(4 - x^2)} + 16 = x^2 + 8x + 16 \Leftrightarrow \left(2\sqrt{2(4 - x^2)} + 4\right)^2 = (x + 4)^2.$$

Vì $-2 \le x \le 2$ nên cả hai biểu thức trong ngoặc đều dương, suy ra $2\sqrt{2(4 - x^2)} = x \Leftrightarrow \begin{cases} x \ge 0 \\ 8(4 - x^2) = x^2 \end{cases} \Leftrightarrow x = \dfrac{4\sqrt{2}}{3}$ (thỏa mãn).

*(Cách 2: đặt $t = \sqrt{2(4 - x^2)} \ge 0$, giải phương trình $4t^2 + 16t - x^2 - 8x = 0$ theo $t$ thu được $t = \dfrac{x}{2}$ và loại $t = -\dfrac{x}{2} - 4 < 0$.)* *(Phạm Thị Bạch Ngọc)*

### Bài T5/346

*Tìm giá trị nhỏ nhất của biểu thức $(x^2 + 1)\sqrt{x^2 + 1} - x\sqrt{x^4 + 2x^2 + 5} + (x - 1)^2$.*

**Lời giải.** Trước hết chứng minh $(x^2 + 1)\sqrt{x^2 + 1} \ge x\sqrt{x^4 + 2x^2 + 5} \quad (1)$:
- Nếu $x \le 0$: vế trái dương, vế phải $\le 0$, nên $(1)$ đúng.
- Nếu $x > 0$: bình phương hai vế $(1) \Leftrightarrow (x^2 + 1)^3 \ge x^2(x^4 + 2x^2 + 5) \Leftrightarrow (x^2 - 1)^2 \ge 0$ (đúng, dấu bằng tại $x = 1$).

Do đó toàn bộ biểu thức $\ge 0$, đạt GTNN bằng $0$ tại $x = 1$. $\square$

*(Trần Hữu Nam — Bạn Hồ Hữu Quân và Đậu Phi Lực (Nghệ An) mở rộng với hằng số $a > 0$: $P = (x^2 + a)\sqrt{x^2 + a} - x\sqrt{x^4 + 2ax^2 + 5a^2} + (x - \sqrt{a})^2 \ge 0$, đạt tại $x = \sqrt{a}$.)*

### Bài T6/346

*Cho tam giác $ABC$ có góc $\widehat{ABC}$ tù. Đặt $x = \widehat{BAC}$ và $y = \widehat{BCA}$. Chứng minh $\sin(x + y) = \sin x \cos y + \sin y \cos x$.*

**Lời giải.** Dựng đường cao $BK \perp AC$ và $AH \perp BC$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/350/figures/gbkt-t6-346.svg' | relative_url }}" alt="Tam giác tù ABC với hai đường cao BK và AH">
</figure>

Ta có $\sin x = \dfrac{BK}{AB}, \ \sin y = \dfrac{BK}{BC}, \ \cos x = \dfrac{AK}{AB}, \ \cos y = \dfrac{KC}{BC}$. Suy ra:

$$\sin x \cos y + \sin y \cos x = \frac{BK(AK + KC)}{AB \cdot BC} = \frac{BK \cdot AC}{AB \cdot BC} = \frac{2S_{ABC}}{AB \cdot BC} \qquad (1).$$

Vì $\widehat{ABC}$ tù nên góc ngoài $\widehat{ABH} = x + y < 90^\circ$, do đó $\sin(x + y) = \sin\widehat{ABH} = \dfrac{AH}{AB} = \dfrac{2S_{ABC}}{AB \cdot BC} \quad (2)$. Từ $(1)$ và $(2)$ suy ra đpcm. $\square$ *(Hồ Quang Vinh)*

### Bài T7/346

*Cho tứ giác $ABCD$ nội tiếp $(O)$ có $AB \nparallel CD$ và hai đường chéo cắt nhau tại $I$. Gọi $M, N$ lần lượt là trung điểm của $BC, CD$. Chứng minh nếu $NI \perp AB$ thì $MI \perp AD$.*

**Lời giải.** Gọi $H, K$ lần lượt là hình chiếu của $I$ trên $AB, CD$; $P$ là trung điểm $IC$; $Q$ là trung điểm $AC$. Dễ thấy $M, P, N$ thẳng hàng.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/350/figures/gbkt-t7-346.svg' | relative_url }}" alt="Tứ giác nội tiếp ABCD với các trung điểm M, N, P, Q">
</figure>

Ta có $\widehat{HBI} = \widehat{KCI}$, suy ra $\widehat{KIC} = \widehat{HIB} = \widehat{DIN}$ (do $NI \perp AB$). Mặt khác $NP \parallel DI \Rightarrow \widehat{INP} = \widehat{DIN}$, đồng thời $PI = PK \Rightarrow \widehat{IKP} = \widehat{KIP}$.

Từ đó $\widehat{INP} = \widehat{IKP}$, nên bốn điểm $I, K, N, P$ đồng viên $\Rightarrow \widehat{IPN} = 90^\circ$, hay $IP \perp MN$. Mà $MQ \parallel AB \Rightarrow MQ \perp IN$. Vậy $Q$ là trực tâm $\triangle IMN \Rightarrow NQ \perp MI$; vì $NQ \parallel AD$ nên $MI \perp AD$. $\square$ *(Vũ Kim Thủy)*

### Bài T8/346

*Cho sáu số nguyên dương $a, b, c, d, e, f$ thỏa mãn $abc = def$. Chứng minh $a(b^2 + c^2) + d(e^2 + f^2)$ là hợp số.*

**Lời giải** *(theo Vũ Thị Thêu, Bắc Ninh & Nguyễn Đình Tuấn, Quảng Trị).*
*Bổ đề:* Nếu bốn số nguyên dương $x, y, z, t$ thỏa mãn $xy = zt$ thì $x + y + z + t$ là hợp số.
Thật vậy, đặt $d = \gcd(x, z)$, viết $x = dx_1, z = dz_1$ với $\gcd(x_1, z_1) = 1$. Từ $x_1 y = z_1 t$ suy ra $t = mx_1$ và $y = mz_1$ ($m \in \mathbb{N}^*$). Khi đó $x + y + z + t = (x_1 + z_1)(d + m)$ là hợp số vì $x_1 + z_1 \ge 2, d + m \ge 2$.

Áp dụng bổ đề cho $(ab^2)(ac^2) = (abc)^2 = (def)^2 = (de^2)(df^2)$ suy ra $ab^2 + ac^2 + de^2 + df^2 = a(b^2 + c^2) + d(e^2 + f^2)$ là hợp số. $\square$ *(Đặng Hùng Thắng)*

### Bài T9/346

*Xét các tam thức bậc hai $f(x) = ax^2 + bx + c$ ($a, b, c \in \mathbb{Z}, a > 0$) có hai nghiệm phân biệt thuộc $(0; 1)$. Tìm tam thức có hệ số $a$ nhỏ nhất.*

**Lời giải.** Gọi hai nghiệm là $x_1, x_2 \in (0; 1)$. Khi đó $f(0) = ax_1 x_2 > 0$ và $f(1) = a(1 - x_1)(1 - x_2) > 0$ đều là số nguyên dương nên $f(0) \ge 1, f(1) \ge 1$.

Vì $x_1 \neq x_2$ và $x(1 - x) \le \dfrac{1}{4}$ (đẳng thức chỉ tại $x = \dfrac{1}{2}$):

$$1 \le f(0)f(1) = a^2 x_1(1 - x_1)x_2(1 - x_2) < \frac{a^2}{16} \Rightarrow a > 4 \Rightarrow a \ge 5.$$

Với $a = 5$: $1 \le f(0)f(1) < \dfrac{25}{16} < 2 \Rightarrow f(0) = f(1) = 1$, cho $c = 1, b = -5$. Tam thức $f(x) = 5x^2 - 5x + 1$ có hai nghiệm phân biệt $\dfrac{5 \pm \sqrt{5}}{10} \in (0; 1)$, thỏa mãn. $\square$ *(Nguyễn Minh Đức — đây là bài A3 đề thi Putnam 1967.)*

### Bài T10/346

*Chứng minh $ab + bc + ca \ge 8(a^2 + b^2 + c^2)(a^2 b^2 + b^2 c^2 + c^2 a^2)$ với $a, b, c \ge 0, a + b + c = 1$.*

**Lời giải.** Đặt $x = ab + bc + ca \ge 0$. Khi đó $a^2 + b^2 + c^2 = 1 - 2x$ và $a^2 b^2 + b^2 c^2 + c^2 a^2 = x^2 - 2abc \le x^2$. Suy ra:

$$8(a^2 + b^2 + c^2)(a^2 b^2 + b^2 c^2 + c^2 a^2) \le 8x^2(1 - 2x) \le x,$$

vì $x - 8x^2(1 - 2x) = x(4x - 1)^2 \ge 0$. Dấu bằng xảy ra khi $(a; b; c) = \left(\dfrac{1}{2}; \dfrac{1}{2}; 0\right)$ (hoặc $(1; 0; 0)$) và các hoán vị. $\square$ *(Nguyễn Văn Mậu)*

### Bài T11/346

*Đường tròn $(I; r)$ nội tiếp $\triangle A_1A_2A_3$ tiếp xúc với các cạnh tại $M_1, M_2, M_3$. Các đường tròn $(I_i)$ tiếp xúc hai cạnh tại góc $A_i$ và tiếp xúc ngoài với $(I)$, có tiếp điểm $K_1 \in A_1A_2, K_2 \in A_2A_3, K_3 \in A_3A_1$. Đặt $A_iI_i = a_i, A_iK_i = b_i$. Chứng minh $\dfrac{1}{r}\sum_{i=1}^3 (a_i + b_i) \ge 2 + \sqrt{3}$.*

**Lời giải** *(dựa theo Nguyễn Đình Quốc Bảo, 10T, THPT chuyên Nguyễn Du, Đắk Lắk).* Đặt $\widehat{A_i} = 2\alpha_i$ và $r_i$ là bán kính $(I_i)$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/350/figures/gbkt-t11-346.svg' | relative_url }}" alt="Tam giác A1A2A3 với đường tròn nội tiếp (I) và ba đường tròn (I1), (I2), (I3)">
</figure>

Hạ $I_1 L \perp IM_3$, trong $\triangle II_1 L$ có $\sin\alpha_1 = \dfrac{r - r_1}{r + r_1} \Rightarrow \dfrac{r_1}{r} = \dfrac{1 - \sin\alpha_1}{1 + \sin\alpha_1} \quad (1)$. Lại có $\dfrac{1}{r}(a_1 + b_1) = \dfrac{1 + \cos\alpha_1}{\sin\alpha_1} \cdot \dfrac{r_1}{r} \quad (2)$.

Đặt $t_i = \tan\dfrac{\alpha_i}{2}$ và $x_i = \tan\!\left(45^\circ - \dfrac{\alpha_i}{2}\right) = \dfrac{1 - t_i}{1 + t_i} \in (0; 1)$. Ta biến đổi được:

$$\frac{1}{r}(a_i + b_i) = \tan^2\!\left(45^\circ - \frac{\alpha_i}{2}\right)\cot\frac{\alpha_i}{2} = \frac{x_i^2(1 + x_i)}{1 - x_i} = \frac{x_i^2(1 + x_i)^2}{1 - x_i^2}.$$

Vì $\sum_{i=1}^3 \left(45^\circ - \dfrac{\alpha_i}{2}\right) = 90^\circ$ nên $x_1 x_2 + x_2 x_3 + x_3 x_1 = 1$, kéo theo $x_1^2 + x_2^2 + x_3^2 \ge 1$ và $x_1 + x_2 + x_3 \ge \sqrt{3}$. Áp dụng BĐT Bunhiacovski – Schwarz:

$$k = \sum_{i=1}^3 \frac{x_i^2(1 + x_i)^2}{1 - x_i^2} \ge \frac{\left(\sum x_i^2 + \sum x_i\right)^2}{3 - \sum x_i^2} \ge \frac{(1 + \sqrt{3})^2}{3 - 1} = 2 + \sqrt{3}.$$

Dấu bằng xảy ra khi và chỉ khi $x_1 = x_2 = x_3 = \dfrac{\sqrt{3}}{3}$, tức $\triangle A_1A_2A_3$ đều. $\square$ *(Nguyễn Đăng Phất)*

### Bài T12/346

*Cho mặt cầu tâm $O$ và dây $AB$ không đi qua $O$. Các dây $MM', NN', PP'$ đi qua trung điểm $I$ của $AB$. Gọi $E, E'$ lần lượt là giao điểm của $AB$ với $\text{mp}(MNP)$ và $\text{mp}(M'N'P')$. Chứng minh $IE = IE'$.*

**Lời giải** *(dựa theo Trần Hoàng Đại, Thanh Hóa & Lê Đức Quang, Đắk Lắk).*
Dùng hai tính chất tâm tỉ cự (với $\sum \alpha = \alpha + \beta + \gamma = 1$): (1) $T \in \text{mp}(XYZ) \Leftrightarrow \exists \alpha, \beta, \gamma$ để $\sum\alpha = 1, \sum\alpha\overrightarrow{TX} = \overrightarrow{0}$; (2) $\sum\alpha MX^2 = \sum\alpha TX^2 + MT^2$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/350/figures/gbkt-t12-346.svg' | relative_url }}" alt="Mặt cầu tâm O, dây AB, trung điểm I và thiết diện mp(MNP)">
</figure>

Vì $E \in \text{mp}(MNP)$, tồn tại $\alpha, \beta, \gamma$ ($\sum\alpha = 1$) sao cho $\sum\alpha\overrightarrow{EM} = \overrightarrow{0} \Rightarrow \overrightarrow{IE} = \sum\alpha\overrightarrow{IM}$. Với phương tích $\mathscr{P} = \mathscr{P}_{I/(O)} = \overline{IM}\cdot\overline{IM'} = -(R^2 - OI^2)$:

$$\overrightarrow{IE} = \sum\alpha \frac{IM^2}{\mathscr{P}}\overrightarrow{IM'}.$$

Gọi $F$ là điểm đối xứng của $E$ qua $I$, thì $\overrightarrow{IF} = \sum \dfrac{\alpha IM^2}{-\mathscr{P}}\overrightarrow{IM'} \quad (2)$.

Mặt khác, gọi $H$ là hình chiếu của $O$ lên $\text{mp}(MNP)$ và $r$ là bán kính đường tròn thiết diện $(\omega)$. Nhờ tính chất (2) và $\widehat{OHE} = \widehat{OIE} = 90^\circ$:

$$\sum\alpha IM^2 = \sum\alpha EM^2 + IE^2 = \sum\alpha HM^2 - HE^2 + IE^2 = r^2 + OH^2 - OI^2 = R^2 - OI^2 = -\mathscr{P},$$

nên $\sum \dfrac{\alpha IM^2}{-\mathscr{P}} = 1 \quad (3)$. Từ $(2)$ và $(3)$ suy ra $\sum \dfrac{\alpha IM^2}{-\mathscr{P}}\overrightarrow{FM'} = \overrightarrow{0}$, chứng tỏ $F \in \text{mp}(M'N'P')$. Do $F \in AB$ nên $F \equiv E'$, tức $IE = IE'$. $\square$ *(Nguyễn Minh Hà)*

### Bài L1/346

*Ô tô chuyển động nhanh dần đều với gia tốc $a$ trên đường ngang. Người khối lượng $m_1$ đứng trên sàn ô tô kéo hòm khối lượng $m_2$ với hệ số ma sát giữa người, hòm và sàn đều bằng $K$. Tìm lực kéo tối thiểu.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/350/figures/gbkt-l1-346.svg' | relative_url }}" alt="Sơ đồ phân tích các lực trong hệ quy chiếu gắn với sàn ô tô">
</figure>

**Lời giải.** Trong hệ quy chiếu gắn với sàn ô tô (xét lực kéo $\vec{F}$ có thành phần ngang cùng chiều $\vec{a}$, hợp phương ngang góc $\alpha$):
- Để hòm chuyển động: $F\cos\alpha \ge m_2 a + K(m_2 g - F\sin\alpha) \Rightarrow KF\sin\alpha + F\cos\alpha \ge m_2 a + Km_2 g \quad (1)$.
- Để người đứng yên: $m_1 a + F\cos\alpha \le K(m_1 g + F\sin\alpha) \Rightarrow KF\sin\alpha - F\cos\alpha \ge m_1 a - Km_1 g \quad (2)$.

Giải hệ $(1), (2)$ theo $F\sin\alpha$ và $F\cos\alpha$:

$$F\sin\alpha \ge \frac{(m_1 + m_2)a + K(m_2 - m_1)g}{2K}, \qquad F\cos\alpha \ge \frac{(m_2 - m_1)a + K(m_1 + m_2)g}{2}.$$

Bình phương rồi cộng hai vế, đặt $A = [(m_1 + m_2)a + K(m_2 - m_1)g]^2$ và $B = [K(m_2 - m_1)a + K^2(m_1 + m_2)g]^2$, thu được:

$$F_{\min} = \frac{1}{2K}\sqrt{A + B}.$$

Khi kéo ngược chiều $\vec{a}$, thay $a$ bởi $-a$. *(Mai Anh)*

### Bài L2/346

*Xà đồng chất khối lượng $m$, chiều dài $AB = l$ gắn bản lề $A$ vào tường $AC$, đầu $B$ treo vật khối lượng $M$, dây $BC$ giữ xà cân bằng. a) Vẽ sơ đồ lực; b) Tính $T, N_x, N_y, \alpha$ theo $A, B, C, l, m, M$; c) Thay số $M = 20\text{ kg}, m = 10\text{ kg}, l = 4\text{ m}, \widehat{A} = 53^\circ, \widehat{C} = 60^\circ, g = 9{,}8\text{ m/s}^2$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/350/figures/gbkt-l2-346.svg' | relative_url }}" alt="Sơ đồ các lực tác dụng lên xà AB gắn bản lề A">
</figure>

**Lời giải.**
a) Các lực tác dụng lên xà $AB$: trọng lực $\vec{p}$ ($p = mg$), lực căng dây $\vec{T}$ dọc $BC$, lực căng $\vec{T}'$ ($T' = Mg$) và phản lực tường $\vec{N} = (N_x, N_y)$ tại $A$.

b) Điều kiện cân bằng lực và momen đối với điểm $A$:

$$\begin{cases} N_x - T\sin C = 0 \\ N_y + T\cos C - (m + M)g = 0 \\ \dfrac{1}{2}mgl\sin A + Mgl\sin A - Tl\sin B = 0. \end{cases}$$

Giải hệ thu được:

$$T = \frac{(m + 2M)g\sin A}{2\sin B}, \qquad N_x = \frac{(m + 2M)g\sin A \sin C}{2\sin B}, \qquad N_y = (m + M)g - \frac{(m + 2M)g\sin A \cos C}{2\sin B},$$

$$\tan\alpha = \frac{N_x}{N_y} = \frac{(m + 2M)\sin A \sin C}{2(m + M)\sin B - (m + 2M)\sin A \cos C}.$$

c) Với $\widehat{B} = 180^\circ - 53^\circ - 60^\circ = 67^\circ$, tính được: $T \approx 212{,}6\text{ N}$; $N_x \approx 184{,}1\text{ N}$; $N_y \approx 187{,}7\text{ N}$; $\alpha \approx 44{,}44^\circ$. *(Nguyễn Văn Thuận)*
