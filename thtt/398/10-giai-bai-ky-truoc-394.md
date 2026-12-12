---
layout: thtt_article
title: "Giải bài kì trước (Các bài của số 394)"
slug: "10-giai-bai-ky-truoc-394"
section: "Giải bài kì trước"
author: "Ban Biên tập THTT"
issue: 398
month: "08"
year: 2010
magazine_pages: "18–27"
pages: "18–27"
lang: vi
permalink: /thtt/398/10-giai-bai-ky-truoc-394/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/398/photos/header-giai-bai.webp' | relative_url }}" alt="Giải bài kì trước">
</figure>

### Bài T1/394
*Tìm các số tự nhiên $x, y$ biết rằng $(2^x + 1)(2^x + 2)(2^x + 3)(2^x + 4) - 5^y = 11879$.*

**Lời giải.** Đặt $A = (2^x + 1)(2^x + 2)(2^x + 3)(2^x + 4)$. Năm số tự nhiên liên tiếp $2^x, 2^x + 1, 2^x + 2, 2^x + 3, 2^x + 4$ có một số chia hết cho 5, mà $2^x \not\vdots 5$, vậy $A \vdots 5$.

Nếu $y \ge 1$ thì $A - 5^y \vdots 5$ nhưng $11879 \not\vdots 5$, mâu thuẫn. Vậy $y = 0$, ta có

$$(2^x + 1)(2^x + 2)(2^x + 3)(2^x + 4) = 11880 = 9\cdot 10\cdot 11\cdot 12 \implies 2^x + 1 = 9 \implies x = 3.$$

Vậy $x = 3, y = 0$. $\square$

*Nhận xét (Việt Hải):* Cũng có thể nhóm $(2^{2x} + 5\cdot 2^x + 5)^2 = 11880 + 5^y$, suy ra $y = 0$ và $2^{2x} + 5\cdot 2^x + 5 = 109 \Rightarrow x = 3$. Tuyên dương 20 bạn đến từ Phú Thọ, Vĩnh Phúc, Hà Nội, Nghệ An, Hà Tĩnh, Quảng Ngãi.

---

### Bài T2/394
*Cho $n$ là số nguyên dương và kí hiệu $U(n) = \{d_1; d_2; \dots; d_m\}$ là tập hợp tất cả các ước số nguyên dương của $n$. Chứng minh rằng*

$$d_1^2 + d_2^2 + \dots + d_m^2 \le n^2\sqrt{n}.$$

**Lời giải.** Nếu $d_1, \dots, d_m$ là các ước của $n$ thì $\dfrac{n}{d_1}, \dots, \dfrac{n}{d_m}$ cũng là các ước của $n$.
- Với $n = 1$: $1^2 = 1^2\sqrt{1}$ (đúng).
- Với $n = 2$: $1^2 + 2^2 < 2^2\sqrt{2}$ (đúng).
- Với $n = 3$: $1^2 + 3^2 < 3^2\sqrt{3}$ (đúng).
- Với $n \ge 4$: giả sử $1 = d_1 < d_2 < \dots < d_m$, khi đó $d_k \ge k$. Do đó

$$d_1^2 + d_2^2 + \dots + d_m^2 = n^2\left(\frac{1}{d_1^2} + \frac{1}{d_2^2} + \dots + \frac{1}{d_m^2}\right) \le n^2\left(1 + \frac{1}{2^2} + \dots + \frac{1}{m^2}\right)$$

$$< n^2\left(1 + \frac{1}{1\cdot 2} + \frac{1}{2\cdot 3} + \dots + \frac{1}{(m-1)m}\right) = n^2\left(2 - \frac{1}{m}\right) < 2n^2 \le n^2\sqrt{n}.$$

Đẳng thức xảy ra khi và chỉ khi $n = 1$. $\square$

*Nhận xét (Nguyễn Xuân Bình):* Tuyên dương 4 bạn đến từ Ninh Bình, Nghệ An, Quảng Ngãi.

---

### Bài T3/394
*Chứng minh rằng*

$$\frac{1}{a^4(a+b)} + \frac{1}{b^4(b+c)} + \frac{1}{c^4(c+a)} \ge \frac{3}{2}, \tag{1}$$

*trong đó $a, b, c$ là ba số dương thỏa mãn $abc = 1$.*

**Lời giải — Cách 1.** Kí hiệu vế trái là $P$. Áp dụng BĐT Schwarz, $x^2 + y^2 + z^2 \ge xy + yz + zx$ và BĐT Cauchy:

$$P = \frac{\dfrac{1}{a^4}}{a+b} + \frac{\dfrac{1}{b^4}}{b+c} + \frac{\dfrac{1}{c^4}}{c+a} \ge \frac{\left(\dfrac{1}{a^2} + \dfrac{1}{b^2} + \dfrac{1}{c^2}\right)^2}{2(a+b+c)} \ge \frac{\left(\dfrac{1}{ab} + \dfrac{1}{bc} + \dfrac{1}{ca}\right)^2}{2(a+b+c)} = \frac{a+b+c}{2} \ge \frac{3\sqrt[3]{abc}}{2} = \frac{3}{2}.$$

**Lời giải — Cách 2.** Đặt $x = \dfrac{1}{a},\; y = \dfrac{1}{b},\; z = \dfrac{1}{c}$ ($xyz = 1$), thì $P = \dfrac{x^4}{(x+y)z} + \dfrac{y^4}{(y+z)x} + \dfrac{z^4}{(z+x)y}$. Áp dụng BĐT Cauchy: $\dfrac{x^4}{(x+y)z} + \dfrac{(x+y)z}{4} \ge x^2$ và hai BĐT tương tự, cộng lại suy ra

$$P \ge x^2 + y^2 + z^2 - \frac{xy + yz + zx}{2} \ge \frac{xy + yz + zx}{2} \ge \frac{3\sqrt[3]{x^2y^2z^2}}{2} = \frac{3}{2}.$$

Đẳng thức xảy ra khi và chỉ khi $a = b = c = 1$. $\square$

*Nhận xét (Trần Hữu Nam):* Tổng quát cho $n$ số dương $x_1\dots x_n = 1$ ($n \ge 2$): $\displaystyle\sum_{i=1}^n \frac{1}{x_i^{2n-2}(x_i + x_{i+1})} \ge \frac{n}{2}$ ($x_{n+1} = x_1$). Tuyên dương 12 bạn trên cả nước.

---

### Bài T4/394
*Giải phương trình $3\sqrt{x^3 + 8} = 2x^2 - 6x + 4 \quad (1)$.*

**Lời giải — Cách 1.** ĐK $x \ge -2$. Viết lại PT thành $2(x^2 - 2x + 4) - 2(x + 2) = 3\sqrt{(x+2)(x^2 - 2x + 4)}$. Thử thấy $x = -2$ không là nghiệm. Chia hai vế cho $x + 2 > 0$ và đặt $t = \sqrt{\dfrac{x^2 - 2x + 4}{x + 2}} \ge 0$, ta được

$$2t^2 - 3t - 2 = 0 \Leftrightarrow t = 2 \quad \text{(loại } t = -1/2\text{)}.$$

Với $t = 2 \Rightarrow x^2 - 6x - 4 = 0 \Leftrightarrow x = 3 \pm \sqrt{13}$ (thỏa mãn).

**Cách 2:** Đặt $u = \sqrt{x+2} \ge 0,\; v = \sqrt{x^2-2x+4} > 0 \Rightarrow 2(v^2 - u^2) = 3uv \Leftrightarrow (2v + u)(v - 2u) = 0 \Leftrightarrow v = 2u$, giải ra $x = 3 \pm \sqrt{13}$.

**Cách 3:** Bình phương hai vế kèm điều kiện $2x^2 - 6x + 4 \ge 0$ được $(x^2 - 6x - 4)(4x^2 - 9x + 14) = 0 \Leftrightarrow x = 3 \pm \sqrt{13}$. $\square$

*Nhận xét (Phạm Thị Bạch Ngọc):* Tuyên dương 27 bạn có lời giải ngắn gọn, chặt chẽ.

---

### Bài T5/394
*Cho hình vuông $ABCD$, $M$ là điểm trên cạnh $CD$ ($M \ne C, M \ne D$). Qua $C$ kẻ đường thẳng vuông góc với $AM$ tại $H$, $BH$ cắt $AC$ tại $K$. Chứng minh rằng:*
*a) $MK$ luôn song song với một đường thẳng cố định khi $M$ di động trên cạnh $CD$.*
*b) Tâm đường tròn ngoại tiếp tứ giác $ADMK$ nằm trên một đường thẳng cố định.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/398/figures/10-t5-394.svg' | relative_url }}" alt="Hình vẽ Bài T5/394">
  <figcaption>Hình vẽ Bài T5/394</figcaption>
</figure>

**Lời giải.**
a) Vì $\widehat{AHC} = \widehat{ABC} = 90^\circ$ nên $AHCB$ nội tiếp $\Rightarrow \widehat{AHB} = \widehat{ACB} = \widehat{ACD} = 45^\circ \Rightarrow$ tứ giác $MHCK$ nội tiếp $\Rightarrow \widehat{MKC} = 180^\circ - \widehat{MHC} = 90^\circ$. Suy ra $MK \perp AC$, mà $BD \perp AC$ nên $MK \parallel BD$ (đường thẳng cố định).

b) Vì $\widehat{ADM} = \widehat{AKM} = 90^\circ$ nên tứ giác $ADMK$ nội tiếp đường tròn đường kính $AM$, tâm $I$ là trung điểm $AM$. Trong $\triangle AMC$, $IO$ là đường trung bình ($O$ là tâm hình vuông $ABCD$) nên $IO \parallel CD$. Vậy $I$ nằm trên đường thẳng cố định đi qua $O$ và song song với $CD$. $\square$

*Nhận xét (Phan Thị Minh Nguyệt):* Quỹ tích điểm $I$ chính xác là đoạn thẳng $OE$ (bỏ hai đầu mút $O, E$, với $E$ là trung điểm $AD$). Tuyên dương các học sinh lớp 6, 7 ở Nghệ An, Hà Nam.

---

### Bài T6/394
*Cho $a, b, c$ là các số thực dương thỏa mãn $abc = 1$. Chứng minh rằng*

$$\frac{1}{\sqrt{a^3 + 2b^3 + 6}} + \frac{1}{\sqrt{b^3 + 2c^3 + 6}} + \frac{1}{\sqrt{c^3 + 2a^3 + 6}} \le 1.$$

**Lời giải — Cách 1.** Đặt vế trái là $A$. Dùng BĐT Cauchy và $\dfrac{9}{x+y+z} \le \dfrac{1}{x} + \dfrac{1}{y} + \dfrac{1}{z}$:

$$\frac{6}{\sqrt{a^3 + 2b^3 + 6}} \le \frac{9}{a^3 + 2b^3 + 6} + 1 = \frac{9}{(a^3+2) + (b^3+2) + (b^3+2)} + 1 \le \frac{1}{a^3+2} + \frac{2}{b^3+2} + 1.$$

Cộng ba BĐT tương tự: $6A \le \dfrac{3}{a^3+2} + \dfrac{3}{b^3+2} + \dfrac{3}{c^3+2} + 3$. Mà $\dfrac{1}{a^3+2} + \dfrac{1}{b^3+2} + \dfrac{1}{c^3+2} \le 1 \Leftrightarrow a^3b^3 + b^3c^3 + c^3a^3 \ge 3$ (đúng theo BĐT Cauchy vì $abc = 1$). Suy ra $A \le 1$.

**Lời giải — Cách 2.** Dùng $x + y + z \le \sqrt{3(x^2 + y^2 + z^2)}$ và $a^3 + 2b^3 + 6 = (a^3 + b^3 + 1) + (b^3 + 1 + 1) + 3 \ge 3(ab + b + 1)$:

$$A^2 \le \frac{1}{ab + b + 1} + \frac{1}{bc + c + 1} + \frac{1}{ca + a + 1} = \frac{1}{ab + b + 1} + \frac{ab}{ab(bc+c+1)} + \frac{b}{b(ca+a+1)} = 1.$$

Đẳng thức xảy ra khi và chỉ khi $a = b = c = 1$. $\square$

*Nhận xét (Nguyễn Thanh Hồng):* Ba mở rộng của bạn đọc: Phan Minh Trí (Phú Yên), Vũ Huy Hoàng (Thái Bình) và Lê Văn Trọng (Vĩnh Phúc), cùng 13 bạn khác có lời giải tốt.

---

### Bài T7/394
*Xét các tam giác $ABC$ có $A < B < C \le \dfrac{\pi}{2}$. Hãy tìm giá trị nhỏ nhất của biểu thức*

$$M = \cot^2 A + \cot^2 B + \cot^2 C + 2(\cot A - \cot B)(\cot B - \cot C)(\cot C - \cot A).$$

**Lời giải.** Dùng $\cot A\cot B + \cot B\cot C + \cot C\cot A = 1$ (1), đặt $x = \cot A - \cot B,\; y = \cot B - \cot C \Rightarrow x + y = \cot A - \cot C$. Biến đổi:

$$M = \frac{1}{2}\left(x^2 + y^2 + (x+y)^2\right) - 2xy(x+y) + 1 = x^2 + y(x+y) - 2xy(x+y) + 1. \tag{2}$$

Do $A < B < C \le \dfrac{\pi}{2}$ và (1) nên $0 < y \le \cot B,\; 0 < x + y \le \cot A \Rightarrow 0 < y(x+y) \le \cot A\cot B \le 1 \Rightarrow y(x+y) \ge y^2(x+y)^2$ (3).

Từ (2) và (3) suy ra $M \ge x^2 + y^2(x+y)^2 - 2xy(x+y) + 1 = (x - y(x+y))^2 + 1 \ge 1$.

Vậy $\min M = 1$, đạt được khi $\cot A = \dfrac{\sqrt{5}+1}{2},\; \cot B = \dfrac{\sqrt{5}-1}{2},\; C = \dfrac{\pi}{2}$. $\square$

*Nhận xét (Nguyễn Anh Dũng):* Nếu giả thiết là $A \le B \le C \le \dfrac{\pi}{2}$ thì $M_{\min} = 1$ còn đạt tại tam giác đều. Tuyên dương 9 bạn đến từ Thái Bình, Vĩnh Phúc, Nghệ An, Hà Tĩnh, Thừa Thiên – Huế.

---

### Bài T8/394
*Cho tam giác $ABC$ với $BC = a, AC = b, AB = c$. Đường thẳng $d$ đi qua tâm đường tròn nội tiếp của tam giác cắt các đường thẳng $AB, AC, BC$ lần lượt tại các điểm $M, N, P$. Chứng minh hệ thức*

$$\frac{a}{\overline{BP}\cdot\overline{PC}} + \frac{b}{\overline{CN}\cdot\overline{NA}} + \frac{c}{\overline{AM}\cdot\overline{MB}} = \frac{(a+b+c)^2}{abc}.$$

**Lời giải.** Sử dụng hai bổ đề:
- *Bổ đề 1 (Hình 1):* Đường thẳng $d$ qua đỉnh $A$ của hình bình hành $ABCD$ cắt $CB, CD$ tại $M, N$ thì $\dfrac{\overline{CB}}{\overline{CM}} + \dfrac{\overline{CD}}{\overline{CN}} = 1$.
- *Bổ đề 2:* $I$ là tâm nội tiếp $\triangle ABC$, $AI$ cắt $BC$ tại $D$ thì $\dfrac{ID}{AD} = \dfrac{BC}{BC + CA + AB}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/398/figures/10-t8-394-hinh-1.svg' | relative_url }}" alt="Bài T8/394 — Hình 1">
  <figcaption>Hình 1</figcaption>
</figure>

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/398/figures/10-t8-394-hinh-2.svg' | relative_url }}" alt="Bài T8/394 — Hình 2">
  <figcaption>Hình 2</figcaption>
</figure>

Định hướng các đường thẳng $BC, CA, AB$ bởi $\overrightarrow{BC}, \overrightarrow{CA}, \overrightarrow{AB}$. Qua $I$ kẻ các đường song song với $AB, BC, CA$ cắt các cạnh tại $X, Y; Z, T; U, V$ (Hình 2). Các hình bình hành $IVAX, IYBZ, ITCU$ là hình thoi nên $AV = AX,\; BY = BZ,\; CT = CU$. Áp dụng Bổ đề 1 và chú ý chiều các vectơ:

$$\frac{1}{\overline{AM}} - \frac{1}{\overline{AN}} = \frac{1}{AV};\qquad \frac{1}{\overline{BP}} - \frac{1}{\overline{BM}} = \frac{1}{BY};\qquad \frac{1}{\overline{CN}} - \frac{1}{\overline{CP}} = \frac{1}{CT}.$$

Cộng ba đẳng thức và dùng hệ thức Chasles:

$$\frac{\overline{BC}}{\overline{BP}\cdot\overline{PC}} + \frac{\overline{CA}}{\overline{CN}\cdot\overline{NA}} + \frac{\overline{AB}}{\overline{AM}\cdot\overline{MB}} = \frac{1}{BY} + \frac{1}{CT} + \frac{1}{AV}.$$

Theo Bổ đề 2 và Thales: $BY = \dfrac{ca}{a+b+c},\; CT = \dfrac{ab}{a+b+c},\; AV = \dfrac{bc}{a+b+c}$. Thay vào ta thu được điều phải chứng minh. $\square$

*Nhận xét (Nguyễn Minh Hà):* Tuyên dương 9 bạn đến từ Vĩnh Phúc, Hải Phòng, Thanh Hóa, Hà Tĩnh, Đà Nẵng, Quảng Nam.

---

### Bài T9/394
*Cho $x, y, z$ là các số thực khác 0 thỏa mãn $x + 2y + 3z = 5$ và $2xy + 6yz + 3xz = 8$. Chứng minh rằng*

$$1 \le x \le \frac{7}{3};\qquad \frac{1}{2} \le y \le \frac{7}{6};\qquad \frac{1}{3} \le z \le \frac{7}{9}.$$

**Lời giải.** Đặt $t = 2y,\; s = 3z$. Giả thiết trở thành $x + t + s = 5$ và $xt + ts + sx = 8$. Do vai trò $x, t, s$ như nhau, ta chỉ cần chứng minh $1 \le x \le \dfrac{7}{3}$.

Từ $4ts \le (t+s)^2 = (5-x)^2$, ta có

$$8 = x(t+s) + ts \le x(5-x) + \frac{(5-x)^2}{4} \implies 3x^2 - 10x + 7 \le 0 \Leftrightarrow (x-1)(3x-7) \le 0 \Leftrightarrow 1 \le x \le \frac{7}{3}. \quad \square$$

*Nhận xét (Nguyễn Minh Đức):* Giả thiết $xyz \ne 0$ không cần thiết. Tuyên dương 15 học sinh THCS có lời giải đúng.

---

### Bài T10/394
*Giải hệ phương trình*

$$\begin{cases} \sqrt[3]{x} + \sqrt[3]{y} = \sqrt[3]{3(x+y)} \quad (1) \\ 4x^3 + 6x^2 + 4x + 1 = 15y^4 \quad (2). \end{cases}$$

**Lời giải.** *(Theo bạn Lê Văn Trọng, 10A2, THPT Đội Cấn, Vĩnh Phúc)*
PT (1) tương đương $x + y + 3\sqrt[3]{xy}(\sqrt[3]{x} + \sqrt[3]{y}) = 3(x+y) \Leftrightarrow (\sqrt[3]{x} + \sqrt[3]{y})(2\sqrt[3]{x} - \sqrt[3]{y})(\sqrt[3]{x} - 2\sqrt[3]{y}) = 0 \Leftrightarrow y = -x$ hoặc $y = 8x$ hoặc $y = \dfrac{1}{8}x$.

PT (2) viết lại thành $(x + 1)^4 = 15y^4 + x^4$ (3).
- Với $y = -x$: $(x+1)^4 = 16x^4 \Leftrightarrow x = 1$ hoặc $x = -\dfrac{1}{3}$.
- Với $y = 8x$: $(x+1)^4 = 61441x^4 \Leftrightarrow x = \dfrac{1}{a - 1}$ hoặc $x = -\dfrac{1}{a + 1}$, với $a = \sqrt[4]{61441}$.
- Với $y = \dfrac{1}{8}x$: $(x+1)^4 = \dfrac{4111}{4096}x^4 \Leftrightarrow x = \dfrac{1}{b - 1}$ hoặc $x = -\dfrac{1}{b + 1}$, với $b = \sqrt[4]{\dfrac{4111}{4096}}$.

Vậy hệ có 6 nghiệm $(x; y)$: $(1; -1),\; \left(-\dfrac{1}{3}; \dfrac{1}{3}\right),\; \left(\dfrac{1}{a-1}; \dfrac{8}{a-1}\right),\; \left(-\dfrac{1}{a+1}; -\dfrac{8}{a+1}\right),\; \left(\dfrac{1}{b-1}; \dfrac{1}{8(b-1)}\right),\; \left(-\dfrac{1}{b+1}; -\dfrac{1}{8(b+1)}\right)$. $\square$

*Nhận xét (Đặng Hùng Thắng):* Tuyên dương 6 bạn đến từ Hà Nội, Lâm Đồng, Vĩnh Long, Bến Tre, Bình Định, Quảng Trị.

---

### Bài T11/394
*Tìm tất cả các hàm $f: \mathbb{R} \to \mathbb{R}$ thỏa mãn $f(f(x) + y) = f(x + y) + xf(y) - xy - x + 1 \quad (1)$.*

**Lời giải.** *(Theo đa số các bạn)*
- Cho $y = 0$ trong (1): $f(f(x)) = f(x) + xf(0) - x + 1$ (2). Cho $x = 0$ trong (2): $f(f(0)) = f(0) + 1$ (3).
- Thay $y$ bởi $f(y)$ trong (1) và dùng (2):
$$f(f(x) + f(y)) = f(x+y) + yf(x) + xyf(0) - 2xy - y + 2, \quad \forall x, y \in \mathbb{R}. \tag{4}$$
- Hoán vị $x, y$ trong (4) rồi so sánh với (4): $yf(x) - y = xf(y) - x$ (6).
- Cho $x = 0, y = 1$ trong (6) được $f(0) = 1$, thay vào (3) được $f(f(0)) = 2 \Rightarrow f(1) = 2$.
- Thay $y = 1$ vào (6) thu được $f(x) = x + 1$. Thử lại thấy thỏa mãn.

Vậy $f(x) = x + 1$. $\square$ *(Nguyễn Văn Mậu)*

---

### Bài T12/394
*Giả sử khối tứ diện $ABCD$ có tất cả các mặt là tam giác nhọn và $BC \perp AD$. Gọi $h_a, h_d$ là độ dài đường cao từ $A, D$ xuống các mặt đối diện, $2\alpha$ ($0^\circ < \alpha < 45^\circ$) là số đo nhị diện cạnh $BC$, $d$ là khoảng cách giữa $BC$ và $AD$. Chứng minh*

$$\frac{1}{h_a} + \frac{1}{h_d} \le \frac{1}{d\sin\alpha}.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/398/figures/10-t12-394.svg' | relative_url }}" alt="Hình vẽ Bài T12/394">
  <figcaption>Hình vẽ Bài T12/394</figcaption>
</figure>

**Lời giải.** *(Theo bạn Nguyễn Mạnh Quân, 11A1, THPT chuyên Vĩnh Phúc)*
Kẻ $AE \perp BC$ và gọi $AH, DK, EF$ là các đường cao của $\triangle ADE$. Từ $BC \perp AD$ suy ra $BC \perp (ADE) \Rightarrow BC \perp DE$ và $\widehat{AED} = 2\alpha$. Lại có $AH \perp (BCD) \Rightarrow AH = h_a$, $DK \perp (ABC) \Rightarrow DK = h_d$, và $EF$ là đoạn vuông góc chung của $BC$ và $AD$ nên $EF = d$. Khi đó

$$d\sin\alpha\left(\frac{1}{h_a} + \frac{1}{h_d}\right) = \sin\alpha\left(\frac{EF}{AH} + \frac{EF}{DK}\right) = \sin\alpha\left(\frac{DE}{AD} + \frac{AE}{AD}\right) = \sin\alpha\cdot\frac{\sin\widehat{DAE} + \sin\widehat{ADE}}{\sin 2\alpha}$$

$$= \frac{1}{\cos\alpha}\left(\sin\frac{\widehat{DAE} + \widehat{ADE}}{2}\cos\frac{\widehat{DAE} - \widehat{ADE}}{2}\right) = \cos\left(\frac{\widehat{DAE} - \widehat{ADE}}{2}\right) \le 1.$$

Suy ra $\dfrac{1}{h_a} + \dfrac{1}{h_d} \le \dfrac{1}{d\sin\alpha}$. Đẳng thức khi $EA = ED$ hay $BA = BD$ và $CA = CD$. $\square$

*Nhận xét (Hồ Quang Vinh):* Kết quả vẫn đúng với mọi tứ diện thỏa mãn $BC \perp AD$. Tuyên dương 21 bạn trên cả nước.

---

### Bài L1/394
*Cho mạch điện như hình vẽ: $r = 10\Omega$, đèn $Đ_1$ có $R_1 = 20\Omega$, đèn $Đ_2$ có $R_2 = 5\Omega$, $R_3$ là biến trở, $U_{AB} = 100\text{V}$. Điều chỉnh $R_3$ để hai đèn sáng bình thường và công suất đoạn mạch $AC$ cực đại. Tìm $R_3$, công suất cực đại đoạn mạch $AC$ và công suất định mức của $Đ_1, Đ_2$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/398/figures/10-l1-394.svg' | relative_url }}" alt="Hình vẽ Bài L1/394 — Mạch điện">
  <figcaption>Hình vẽ Bài L1/394</figcaption>
</figure>

**Lời giải.** Cường độ dòng điện mạch chính $I = \dfrac{U}{r + R_{AC}}$. Công suất trên đoạn mạch $AC$:

$$P_{AC} = I^2 R_{AC} = \left(\frac{U}{r + R_{AC}}\right)^2 R_{AC} \le \frac{U^2}{4r} = 250\text{W},$$

đạt cực đại khi $R_{AC} = r = 10\Omega$. Do $R_{AC} = \dfrac{R_1(R_2 + R_3)}{R_1 + R_2 + R_3} = 10\Omega \Rightarrow R_3 = 15\Omega$.

Cường độ dòng điện qua hai đèn: $I_1 = I\cdot\dfrac{R_{AC}}{R_1} = 2{,}5\text{A}$, $I_2 = I\cdot\dfrac{R_{AC}}{R_2 + R_3} = 2{,}5\text{A}$. Công suất định mức: $P_1 = I_1^2 R_1 = 125\text{W}$; $P_2 = I_2^2 R_2 = 31{,}25\text{W}$. $\square$

*Nhận xét (Nguyễn Xuân Quang):* Tuyên dương 11 bạn có lời giải đúng.

---

### Bài L2/394
*Một vật khối lượng $m_1$ nằm yên trên bàn không ma sát tựa vào tường. Vật $m_2$ đặt giữa $m_1$ và tường chuyển động sang trái với vận tốc $v_2$. Mọi va chạm hoàn toàn đàn hồi, tường khối lượng vô cùng lớn. Tìm $m_2$ theo $m_1$ để cả hai vật chuyển động cùng tốc độ sau khi $m_2$ va chạm một lần với $m_1$ và một lần với tường.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/398/figures/10-l2-394.svg' | relative_url }}" alt="Hình vẽ Bài L2/394">
  <figcaption>Hình vẽ Bài L2/394</figcaption>
</figure>

**Lời giải.** Gọi $v_1, v_2'$ là vận tốc của $m_1, m_2$ sau va chạm thứ nhất. Bảo toàn động năng và động lượng:

$$\frac{1}{2}m_2 v_2^2 = \frac{1}{2}m_2 {v_2'}^2 + \frac{1}{2}m_1 v_1^2 \quad (1), \qquad m_2 v_2 = m_2 v_2' + m_1 v_1 \quad (3).$$

Từ (1) và (3) suy ra $v_2 + v_2' = v_1$ (6). Sau khi $m_2$ va chạm đàn hồi vào tường, vận tốc đổi chiều thành $v_2'' = -v_2'$. Theo đề bài $v_1 = v_2'' = -v_2'$ (7). Thay (7) vào (6) được $v_2 = 2v_1 = -2v_2'$. Thay vào (3):

$$m_2 v_2 = -m_2\frac{v_2}{2} + m_1\frac{v_2}{2} \implies 3m_2 = m_1 \implies m_2 = \frac{m_1}{3}. \qquad \square$$

*Nhận xét (Nguyễn Văn Thuận):* Tuyên dương 16 bạn có lời giải tốt.

---

*Lưu ý khi gửi bài giải Đề ra kì này (THTT):* Lời giải mỗi bài viết trên một tờ giấy riêng, ghi đầy đủ họ tên, lớp, trường, huyện, tỉnh. Học sinh THCS có thể giải bài dành cho THPT; học sinh THPT giải bài THCS không được tính điểm.
