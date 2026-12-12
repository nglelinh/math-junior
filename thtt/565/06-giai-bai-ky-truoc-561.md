---
layout: thtt_article
title: "Giải bài kỳ trước (Kỳ 561 — T1–T12, L1–L2)"
slug: "giai-bai-ky-truoc-561"
section: "Giải bài kỳ trước"
author: "Nhiều tác giả"
issue: 565
month: 7
year: 2024
magazine_pages: "23–31"
pages: "23–31"
lang: vi
permalink: /thtt/565/giai-bai-ky-truoc-561/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/565/photos/sec-giai-bai-ky-truoc.webp' | relative_url }}" alt="Chuyên mục Giải bài kỳ trước">
</figure>

### Bài T1/561
*Cho biểu thức $S = \dfrac{1}{4} + \dfrac{2}{4^2} + \dfrac{3}{4^3} + \dots + \dfrac{2025}{4^{2025}}$. Chứng minh rằng $S < \dfrac{1}{2}$.*

**Lời giải.** Ta giải bài toán tổng quát hơn khi đặt $a = 4$, tức là cho $S = \dfrac{1}{a} + \dfrac{2}{a^2} + \dfrac{3}{a^3} + \dots + \dfrac{2025}{a^{2025}}$ với số nguyên dương $a \ge 4$ và chứng minh rằng $S < \dfrac{1}{2}$. Tính:
$$aS - S = a\left(\frac{1}{a} + \frac{2}{a^2} + \frac{3}{a^3} + \dots + \frac{2025}{a^{2025}}\right) - S = 1 + \frac{1}{a} + \frac{1}{a^2} + \frac{1}{a^3} + \dots + \frac{1}{a^{2024}} - \frac{2025}{a^{2025}} \quad (*).$$
Đặt $P = 1 + \dfrac{1}{a} + \dfrac{1}{a^2} + \dfrac{1}{a^3} + \dots + \dfrac{1}{a^{2024}}$, theo đẳng thức $(*)$ trên với $a \ge 4$ có $(a-1)S < P \quad (**)$.
Tính $aP - P = a - \dfrac{1}{a^{2024}} < a$ với $a \ge 4$, hay $(a-1)P < a$. Từ đó và $(**)$ có:
$$(a-1)^2 S < (a-1)P < a \implies S < \frac{a}{(a-1)^2}.$$
Nói riêng khi $a = 4$ thì $S < \dfrac{4}{9} < \dfrac{1}{2}$. Chú ý rằng $2a < (a-1)^2$ khi $a(a-4) + 1 > 0$, đúng với mọi $a \ge 4$, và khi thay $2025$ bởi bất kì $k \ge 1$ nào lập luận vẫn đúng.

*Nhận xét (Nguyễn Việt Hải):* Nhiều bạn ở Phú Thọ, Thái Bình, Nghệ An, Quảng Ngãi và CH Áo (Lê Bạch Hải Đăng) có lời giải đúng; bạn Lưu Diệp Chi (Thái Bình) đã giải dạng tổng quát.

---

### Bài T2/561
*Cho $a, b$ là các số nguyên thỏa mãn $M = 4a^2 + b^2 + 2ab + 4b + 2$ chia hết cho $5$. Tìm số dư khi chia $2023(a - b) + 2024$ cho $5$.*

**Lời giải.** Biến đổi $M$:
$$M = 4a^2 + b^2 + 2ab + 4b + 2 = 5a^2 + b^2 + 2b(a+2) + (a+2)^2 - (a+2)^2 + 2 - a^2 = 5a^2 + (a+b+2)^2 - 2(a+1)^2.$$
Do $a, b \in \mathbb{Z}$ và $5a^2 \vdots 5$, để $M \vdots 5$ cần $(a+b+2)^2 - 2(a+1)^2 \vdots 5$. Đặt $x = a + b + 2$, $y = a + 1$ ($x, y \in \mathbb{Z}$), ta có $x^2 - 2y^2 \vdots 5 \ (*)$.
Một số chính phương chia cho $5$ dư $0, 1, 4$:
- Nếu $y^2 \equiv 1 \pmod 5$ thì $x^2 \equiv 2 \pmod 5$ (loại).
- Nếu $y^2 \equiv 4 \pmod 5$ thì $x^2 \equiv 3 \pmod 5$ (loại).
- Nếu $y^2 \vdots 5$ thì $x^2 \vdots 5$, suy ra $x, y$ cùng chia hết cho $5$.

Ta có $\begin{cases} (a+b+2) \vdots 5 \\ (a+1) \vdots 5 \end{cases} \Rightarrow \begin{cases} (b+1) \vdots 5 \\ (a+1) \vdots 5 \end{cases} \Rightarrow (a+1) - (b+1) = (a-b) \vdots 5$.
Vì vậy $2023(a-b) + 2024$ chia cho $5$ dư $4$.

*Nhận xét (Phạm Thị Bạch Ngọc):* Tuyên dương Lưu Diệp Chi (Thái Bình) và Lê Bạch Hải Đăng (CH Áo) có lập luận chặt chẽ.

---

### Bài T3/561
*Gọi $H$ là tập hợp gồm $7$ điểm phân biệt $A_1, A_2, \dots, A_7$ bất kỳ thuộc hình tròn tâm $O$ bán kính $R = 2024$. Với mỗi $i, j \in \{1, 2, \dots, 7\}$, ký hiệu $d(A_i, A_j)$ là khoảng cách giữa hai điểm $A_i, A_j$. Gọi $\mu(H) = \min\{d(A_i, A_j) \mid 1 \le i < j \le 7\}$. Tìm giá trị lớn nhất của $\mu(H)$.*

**Lời giải.** Xét lục giác đều $B_1 B_2 B_3 B_4 B_5 B_6$ nội tiếp đường tròn $(O)$. Hình tròn $(O)$ được chia thành sáu hình quạt tròn $B_1 O B_2, B_2 O B_3, \dots, B_6 O B_1$. Bảy điểm $A_1, \dots, A_7$ thuộc hình tròn $(O)$ nên theo nguyên lý Dirichlet tồn tại hai điểm (giả sử $A_1, A_2$) cùng thuộc một quạt tròn $B_1 O B_2$.
- Nếu một trong hai điểm trùng tâm $O$ (giả sử $A_1$) thì $A_1 A_2 = OA_2 = \max(OA_1, OA_2) \le R$.
- Nếu $A_1, A_2$ không trùng $O$ thì $\widehat{A_1 O A_2} \le \widehat{B_1 O B_2} = 60^\circ$, suy ra $\max(\widehat{OA_1 A_2}, \widehat{OA_2 A_1}) \ge 60^\circ \ge \widehat{A_1 O A_2}$, do đó $A_1 A_2 \le \max(OA_1, OA_2) \le R$.

Vậy $\mu(H) \le A_1 A_2 \le R = 2024$. Hơn nữa khi $A_i \equiv B_i$ ($i = 1, \dots, 6$) và $A_7 \equiv O$ thì $A_i A_j \ge R = 2024$ với mọi $i \ne j$, kéo theo $\mu(H) = 2024$. Vậy $\max \mu(H) = 2024$.

*Nhận xét (Nguyễn Tiến Lâm):* Bài toán áp dụng nguyên lý Dirichlet cơ bản nhưng rất tiếc không có bạn nào gửi lời giải.

---

### Bài T4/561
*Cho tam giác $ABC$ ($AB \ne AC$) ngoại tiếp đường tròn $(O)$. Gọi $D, E, F$ theo thứ tự là tiếp điểm của $(O)$ với các cạnh $BC, AB, AC$. $H$ là giao điểm của $DE$ với $BO$, $I$ là giao điểm của $FE$ với $AO$. Qua $E$ vẽ đường thẳng song song với $BC$ cắt $HI$ tại $K$. Chứng minh ba điểm $A, K, D$ thẳng hàng.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/565/figures/fig-06-1.svg' | relative_url }}" alt="Hình vẽ Bài T4/561">
  <figcaption>Hình vẽ Bài T4/561</figcaption>
</figure>

**Lời giải** *(theo bạn Nguyễn Bảo Khánh, 9C, THCS Nhữ Bá Sỹ, Hoằng Hóa, Thanh Hóa).*
Gọi $J$ là giao điểm của $DF$ và $AO$. Theo tính chất hai tiếp tuyến cắt nhau, $OA, OB$ lần lượt là trung trực của $EF, ED$, hơn nữa $I, H$ lần lượt là trung điểm của $EF, ED$.
Vì $O$ là tâm đường tròn nội tiếp tam giác $ABC$ nên $\widehat{AOB} = 180^\circ - \dfrac{\widehat{A}}{2} - \dfrac{\widehat{B}}{2} = 90^\circ + \dfrac{\widehat{C}}{2} \ (1)$.
Mặt khác tam giác $DCF$ cân tại $C$ nên $\widehat{BDF} = 90^\circ + \dfrac{\widehat{C}}{2} \ (2)$.
Từ $(1)$ và $(2)$ suy ra tứ giác $OJDB$ nội tiếp, dẫn đến $\widehat{OJB} = \widehat{ODB} = 90^\circ$, suy ra $BJ \parallel EF$. Ta cũng có $HI \parallel DF$ (tính chất đường trung bình).
Gọi $K'$ là giao điểm của $AD$ và $HI$, áp dụng định lí Thales:
- $\triangle ABJ$ có $EI \parallel BJ$: $\dfrac{IA}{IJ} = \dfrac{EA}{EB} \ (3)$;
- $\triangle AJD$ có $K'I \parallel DJ$: $\dfrac{IA}{IJ} = \dfrac{K'A}{K'D} \ (4)$.

Từ $(3)$ và $(4)$ suy ra $\dfrac{EA}{EB} = \dfrac{K'A}{K'D}$, do đó $EK' \parallel BD$ (định lí Thales đảo), suy ra $K' \equiv K$. Vậy $A, K, D$ thẳng hàng.

*Nhận xét (Nguyễn Thanh Hồng):* Chỉ có hai bạn Nguyễn Bảo Khánh (Thanh Hóa) và Nguyễn Văn Đức Thắng (Nghệ An) có lời giải đúng.

---

### Bài T5/561
*Cho $x, y, z$ là các số thực dương thỏa mãn $0 < x \le y < z$. Tìm giá trị lớn nhất của biểu thức $P = \dfrac{1}{x}(y - z) + \dfrac{1}{y}(z + x) + \dfrac{1}{z}(y - x)$.*

**Lời giải.** Ta có $P = \dfrac{y}{x} + \dfrac{z}{y} + \dfrac{x}{y} + \dfrac{y}{z} - \dfrac{z}{x} - \dfrac{x}{z}$.
Từ giả thiết $0 < x \le y < z$ ta có $(x - y)(y - z) \ge 0 \Rightarrow y^2 + xz \le xy + yz \ (1)$ (dấu bằng khi và chỉ khi $x = y < z$).
- Chia hai vế $(1)$ cho $xy > 0$: $\dfrac{y}{x} + \dfrac{z}{y} \le 1 + \dfrac{z}{x} \ (2)$.
- Chia hai vế $(1)$ cho $yz > 0$: $\dfrac{y}{z} + \dfrac{x}{y} \le \dfrac{x}{z} + 1 \ (3)$.

Cộng vế theo vế $(2)$ và $(3)$ ta được $P \le 2$. Vậy $\max P = 2$ đạt được khi và chỉ khi $x = y < z$.

*Nhận xét (Nguyễn Anh Dũng):* Cũng có thể biến đổi trực tiếp thành $P = 2 + \dfrac{(x-y)(x+z)(z-y)}{xyz} \le 2$. Tuyên dương các bạn có lời giải tốt từ Thanh Hóa, Hưng Yên, Thái Bình và TP. Hồ Chí Minh.

---

### Bài T6/561
*Không sử dụng công thức nghiệm cho phương trình bậc ba, giải phương trình sau trên tập số thực: $2x^3 - 6x + 5 = 0 \ (1)$.*

**Lời giải.**
- *Cách 1 (theo bạn Hà Phương Anh, 10 chuyên Toán, THPT chuyên Hùng Vương, Phú Thọ):*
  $(1) \Leftrightarrow x^3 - 3x + \dfrac{5}{2} = 0$. Đặt $x = v - u$. Vì $(v-u)^3 + 3uv(v-u) + u^3 - v^3 = 0 \Rightarrow x^3 + 3uvx + u^3 - v^3 = 0$, đồng nhất hệ số được:
  $$\begin{cases} u^3 - v^3 = \dfrac{5}{2} \\ uv = -1 \end{cases} \Leftrightarrow \begin{cases} u^3 + \dfrac{1}{u^3} = \dfrac{5}{2} \\ v = -\dfrac{1}{u} \end{cases} \Leftrightarrow \begin{cases} 2u^6 - 5u^3 + 2 = 0 \\ uv = -1 \end{cases}.$$
  Giải ra $(u, v) = \left(\sqrt[3]{2}, -\sqrt[3]{\dfrac{1}{2}}\right)$ hoặc $\left(\sqrt[3]{\dfrac{1}{2}}, -\sqrt[3]{2}\right)$, đều cho $x = v - u = -\sqrt[3]{2} - \sqrt[3]{\dfrac{1}{2}}$. Thử lại thấy thỏa mãn.

- *Cách 2 (theo bạn Lưu Diệp Chi, 6A5, THCS Kỳ Bá, Thái Bình):*
  Viết $2x^3 - 6x + 5 = 2(x+2)(x-1)^2 + 1$. Với $x \ge -2$ thì $2x^3 - 6x + 5 \ge 1 > 0$ (vô nghiệm). Với $x < -2$, đặt $x = t + \dfrac{1}{t}$ ($t < 0, t \ne -1$), phương trình trở thành $2t^3 + \dfrac{2}{t^3} + 5 = 0 \Leftrightarrow (2t^3 + 1)(t^3 + 2) = 0 \Leftrightarrow t = -\dfrac{1}{\sqrt[3]{2}}$ hoặc $t = -\sqrt[3]{2}$, đều cho nghiệm duy nhất $x = -\sqrt[3]{2} - \sqrt[3]{\dfrac{1}{2}}$.

*Nhận xét (Hồ Hải):* Cũng có thể dùng hằng đẳng thức $a^3 + b^3 + c^3 - 3abc = (a+b+c)(a^2+b^2+c^2-ab-bc-ac)$. Tuyên dương thêm các bạn ở Vĩnh Phúc, Hưng Yên, Thanh Hóa, Đồng Tháp.

---

### Bài T7/561
*Không dùng máy tính hay bảng số, hãy tính $\sin 3^\circ$.*

**Lời giải** *(của bạn Hà Phương Anh, 10 Toán, THPT chuyên Hùng Vương, Phú Thọ).*
Ta có $\cos 36^\circ = \sin 54^\circ \Leftrightarrow 1 - 2\sin^2 18^\circ = 3\sin 18^\circ - 4\sin^3 18^\circ$. Đặt $x = \sin 18^\circ \in (0; 1)$, ta có:
$$4x^3 - 2x^2 - 3x + 1 = 0 \Leftrightarrow (x - 1)(4x^2 + 2x - 1) = 0 \Rightarrow x = \frac{-1 + \sqrt{5}}{4}.$$
Suy ra $\sin 18^\circ = \dfrac{-1 + \sqrt{5}}{4}$ và $\cos 18^\circ = \sqrt{1 - \sin^2 18^\circ} = \dfrac{\sqrt{10 + 2\sqrt{5}}}{4}$.
Lại có $\sin^2 15^\circ = \dfrac{1 - \cos 30^\circ}{2} = \dfrac{2 - \sqrt{3}}{4} \Rightarrow \sin 15^\circ = \dfrac{\sqrt{2 - \sqrt{3}}}{2}$, $\cos 15^\circ = \dfrac{\sqrt{2 + \sqrt{3}}}{2}$.
Do đó:
$$\sin 3^\circ = \sin(18^\circ - 15^\circ) = \sin 18^\circ \cos 15^\circ - \cos 18^\circ \sin 15^\circ = \frac{(-1 + \sqrt{5})\sqrt{2 + \sqrt{3}} - \sqrt{(10 + 2\sqrt{5})(2 - \sqrt{3})}}{8}.$$

*Nhận xét (Như Hoàng):* Bạn Ngô Văn Trường (Nghệ An) có lời giải tương tự; hai bạn Nguyễn Chánh Thiện (TP.HCM) và Bạch Thái Sơn (Vĩnh Phúc) có cách giải hình học thú vị.

---

### Bài T8/561
*Cho tam giác $ABC$ nhọn ($AB < AC$) với $M$ là trung điểm của $BC$ và đường tròn $(M, MB)$ cắt lại $AB, AM, AC$ lần lượt tại $P, K, Q$. Tia $KP$ cắt lại đường tròn ngoại tiếp tam giác $BMP$ tại $E$ và tia $KQ$ cắt lại đường tròn ngoại tiếp tam giác $CMQ$ tại $F$. Gọi $J$ là trung điểm của $EF$. Chứng minh $JM$ vuông góc với $BC$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/565/figures/fig-06-2.svg' | relative_url }}" alt="Hình vẽ Bài T8/561">
  <figcaption>Hình vẽ Bài T8/561</figcaption>
</figure>

**Lời giải** *(dựa theo bạn Hà Phương Anh, 10 chuyên Toán, THPT chuyên Hùng Vương, Phú Thọ).*
Ta có $\overline{AB}\cdot\overline{AP} = \overline{AC}\cdot\overline{AQ} \Rightarrow \mathcal{P}_{A/(BMP)} = \mathcal{P}_{A/(CMQ)}$, suy ra $A$ thuộc trục đẳng phương của $(BMP)$ và $(CMQ)$, do đó $AM$ là trục đẳng phương của hai đường tròn này.
Vì $K \in AM$ nên $\mathcal{P}_{K/(BMP)} = \mathcal{P}_{K/(CMQ)} \Rightarrow \overline{KP}\cdot\overline{KE} = \overline{KQ}\cdot\overline{KF}$, nên tứ giác $EPQF$ nội tiếp.
Từ các tứ giác nội tiếp $PEBM, EPQF, PQCB, KQCB$ ta có:
$$\widehat{JEM} = \widehat{PEM} - \widehat{PEJ} = \widehat{PBM} - \widehat{KQP} = \widehat{AQP} - \widehat{KQP} = \widehat{KQA} = \widehat{KBC}.$$
Tương tự từ các tứ giác nội tiếp $QFCM, EPQF, PQCB, KPBC$ suy ra $\widehat{JFM} = \widehat{KCB}$.
Do đó $\widehat{JEM} + \widehat{JFM} = \widehat{KBC} + \widehat{KCB} = 90^\circ \Rightarrow \widehat{FME} = 90^\circ$.
Tam giác $FME$ vuông tại $M$ có $J$ là trung điểm $EF \Rightarrow JE = JM = JF \Rightarrow \widehat{JME} = \widehat{JEM} = \widehat{KQA}$.
Mặt khác $\widehat{KQA} = \widehat{FQC} = \widehat{FMC}$, suy ra $\widehat{JMC} = \widehat{JMF} + \widehat{FMC} = \widehat{JMF} + \widehat{JME} = 90^\circ \Rightarrow JM \perp BC$ (đpcm).

*Nhận xét (Hồ Quang Vinh):* Tuyên dương thêm các bạn có lời giải tốt từ Thanh Hóa, Nghệ An, Thừa Thiên Huế, Quảng Nam, Bình Định, Phú Yên.

---

### Bài T9/561
*Cho $a, b, c$ là các số nguyên dương thỏa mãn $a + b + c = 100$. Tìm giá trị lớn nhất và nhỏ nhất của biểu thức $P = a^2 b + b^2 c + c^2 a + abc$.*

**Lời giải** *(của bạn Nguyễn Phương Hoàng Minh, 10E2, TH-THCS-THPT Lê Thánh Tông, TP. Hồ Chí Minh).*
- **Tìm giá trị nhỏ nhất:** Ta có $(a-1)(b-1) \ge 0 \Leftrightarrow ab \ge a + b - 1 \Leftrightarrow a^2 b \ge a^2 + ab - a$. Tương tự $b^2 c \ge b^2 + bc - b$, $c^2 a \ge c^2 + ca - c$. Mặt khác $(a-1)(b-1)(c-1) \ge 0 \Leftrightarrow abc \ge ab + bc + ca - a - b - c + 1$. Cộng vế theo vế:
  $$P \ge a^2 + b^2 + c^2 + 2(ab+bc+ca) - 2(a+b+c) + 1 = (a+b+c-1)^2 = 99^2 = 9801.$$
  Dấu bằng xảy ra khi $(a, b, c) = (1, 1, 98)$ và các hoán vị. Vậy $\min P = 9801$.

- **Tìm giá trị lớn nhất:** Trong ba số $a-b, b-c, c-a$ luôn có hai số cùng dấu; không mất tổng quát giả sử $(a-b)(b-c) \ge 0 \Leftrightarrow b^2 + ca \le b(a+c)$. Suy ra:
  $$P = ab(a+c) + c(b^2 + ca) \le ab(a+c) + bc(a+c) = b(a+c)^2 = b(100 - b)^2.$$
  Ta chứng minh $b(100 - b)^2 \le 33\cdot 67^2 \ (1)$ với $b \in \mathbb{N}^*, 1 \le b \le 98$. Thật vậy:
  $$(1) \Leftrightarrow b^3 - 200b^2 + 10000b - 33\cdot 67^2 \le 0 \Leftrightarrow (b - 33)(b^2 - 167b + 4489) \le 0 \ (2).$$
  Tam thức $b^2 - 167b + 4489$ có hai nghiệm $b_1 = \dfrac{167 - \sqrt{9933}}{2} \approx 33,7$ và $b_2 = \dfrac{167 + \sqrt{9933}}{2} \approx 133,3$. Từ bảng xét dấu, $(2)$ đúng với mọi $b \le 33$ và mọi $34 \le b \le 98$, tức đúng với mọi số nguyên $1 \le b \le 98$.
  Vậy $P \le 33\cdot 67^2 = 148137$; dấu bằng đạt tại $(a, b, c) = (33, 33, 34)$ và các hoán vị. Vậy $\max P = 148137$.

*Nhận xét (Trần Hữu Nam):* Đa số bạn gửi bài đều giải đúng (Vĩnh Phúc, Phú Yên, Thanh Hóa, Bình Định, Nghệ An).

---

### Bài T10/561
*Cho dãy số $(u_n)$ xác định bởi $u_1 = 5$, $u_{n+1} = 3u_n - 2^n$ ($\forall n \in \mathbb{N}^*$). Tìm tất cả các số nguyên tố $p$ sao cho $25 \mid u_p$.*

**Lời giải** *(dựa trên lời giải của bạn Hà Phương Anh, 10 chuyên Toán, THPT chuyên Hùng Vương, Phú Thọ).*
Đặt $v_n = u_n - 2^n$, ta có $v_1 = 3$, $v_{n+1} = 3v_n \Rightarrow v_n = 3^n \Rightarrow u_n = 2^n + 3^n$.
- Với $p = 2$: $u_2 = 13$ không chia hết cho $25$.
- Với $p > 2$ ($p$ lẻ): Áp dụng bổ đề LTE (Lifting the Exponent) cho $2 + 3 = 5$ và $p$ lẻ:
  $$v_5(u_p) = v_5(2^p + 3^p) = v_5(2 + 3) + v_5(p) = 1 + v_5(p).$$
  Do đó $25 \mid u_p \Leftrightarrow v_5(u_p) \ge 2 \Leftrightarrow v_5(p) \ge 1 \Leftrightarrow 5 \mid p$. Vì $p$ nguyên tố nên $p = 5$. Thử lại $u_5 = 275$ chia hết cho $25$. Vậy $p = 5$.

*Nhận xét (Đặng Hùng Thắng):* Tuyên dương thêm các bạn có lời giải tốt ở Hà Tĩnh, Vĩnh Phúc, TP.HCM, Phú Yên, Bình Phước.

---

### Bài T11/561
*Tìm tất cả các hàm số $f: \mathbb{R} \to \mathbb{R}$ thỏa mãn $f\left((x+y)^2\right) = x^2 + 2xf(y) + (f(y))^2 \ (1)$ với mọi $x, y \in \mathbb{R}$.*

**Lời giải** *(theo đa số các bạn).*
Thay $x = 0, y = 0$ vào $(1)$ được $f(0) = (f(0))^2 \Leftrightarrow f(0) = 0$ hoặc $f(0) = 1$.
- *Trường hợp $f(0) = 0$:* Thay $x = -t, y = t$ vào $(1)$ thu được $0 = t^2 - 2tf(t) + (f(t))^2 = (t - f(t))^2, \forall t \in \mathbb{R} \Leftrightarrow f(t) = t, \forall t \in \mathbb{R}$. Thử lại thỏa mãn.
- *Trường hợp $f(0) = 1$:* Thay $y = 0$ vào $(1)$ thu được $f(x^2) = (x+1)^2, \forall x \in \mathbb{R}$, suy ra $f(1) = 4$ và $f((x+1)^2) = (x+2)^2, \forall x \in \mathbb{R} \ (2)$. Thế $y = 1$ vào $(1)$ được $f((x+1)^2) = x^2 + 8x + 16, \forall x \in \mathbb{R}$. Kết hợp với $(2)$ suy ra $(x+2)^2 = x^2 + 8x + 16, \forall x \in \mathbb{R}$ (vô lí).

*Kết luận:* $f(t) = t$ là nghiệm duy nhất của bài toán.

*Nhận xét (Nguyễn Văn Mậu):* Đa số các bạn gửi bài từ Bình Định, Bình Phước, Vĩnh Phúc, Hà Tĩnh, Nghệ An, Phú Thọ, Phú Yên, Quảng Nam, Thanh Hóa đều giải đúng.

---

### Bài T12/561
*Gọi $L$ là điểm Lemoine của tam giác $ABC$. $M, N, P$ theo thứ tự là trung điểm của $BC, CA, AB$. $K$ là điểm đẳng giác của $L$ đối với tam giác $MNP$. Chứng minh $K$ thuộc đường thẳng Euler của tam giác $ABC$.*

**Lời giải.** Ta cần hai bổ đề:

**Bổ đề 1.** *Cho tam giác $ABC$, đường cao $AD$, $L$ là điểm Lemoine, $M$ là trung điểm của $BC$. Khi đó $LM$ đi qua trung điểm của $AD$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/565/figures/fig-06-3.svg' | relative_url }}" alt="Hình vẽ Bổ đề 1 Bài T12/561">
  <figcaption>Hình vẽ Bổ đề 1 — Bài T12/561</figcaption>
</figure>

*Chứng minh.* Gọi $S$ là giao điểm các tiếp tuyến tại $B, C$ của $(O)$ ngoại tiếp $\triangle ABC$; $E = AS \cap BC$; $F = LM \cap AD$; $T$ là giao điểm thứ hai của $BL$ và $(O)$. Vì $L$ là điểm Lemoine nên tứ giác $ABCT$ điều hòa, do đó:
$$M(ADFS) = (AELS) = B(AELS) = B(ACTS) = B(ACTB) = (ACTB) = -1.$$
Chú ý $MS \parallel AD$, suy ra $FA = FD$.

**Bổ đề 2.** *Tâm đường tròn ngoại tiếp và trực tâm của một tam giác là hai điểm đẳng giác của tam giác đó.*

**Trở lại bài toán.** Gọi $O, E$ theo thứ tự là tâm các đường tròn $(ABC), (MNP)$; $B', C'$ là giao điểm thứ hai của $(MNP)$ với $AC, AB$; $Y, Z$ là giao điểm thứ hai của $(MNP)$ với $BB', CC'$; $T, V$ là giao điểm của $MP, MN$ với $BB'$; $U, W$ là giao điểm của $MN, MP$ với $CC'$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/565/figures/fig-06-4.svg' | relative_url }}" alt="Hình vẽ chứng minh Bài T12/561">
  <figcaption>Hình vẽ Bài T12/561</figcaption>
</figure>

Dễ thấy $NM \parallel AB$, $PM \parallel AC$, nên:
$$(YM, YV) \equiv (YM, YB') \equiv (NM, NB') \equiv (AB, AC) \equiv -(AC, AB) \equiv -(PM, PC') \equiv -(ZM, ZC') \equiv -(ZM, ZW) \pmod{\pi}.$$
Dễ thấy $YB' \perp NB'$, $ZC' \perp PC'$, nên $E$ là trung điểm chung của $NY, PZ \ (1)$, suy ra $\widehat{YMV} = \dfrac{\pi}{2} = \widehat{ZMW}$. Vậy $\triangle MYV \sim \triangle MZW$ (ngược hướng). Do $MT \parallel AC \perp BB' \equiv YV$ và $MU \parallel AB \perp CC' \equiv ZW$, suy ra $(TVY) = (UZW) \ (2)$.
Lại có $T, U$ lần lượt là trung điểm của $BB'$ và $CC'$, nên theo Bổ đề 1, $L$ đồng thời thuộc $NT$ và $PU \ (3)$.
Dễ thấy $O$ là trực tâm $\triangle MNP$, $ON \parallel TV$, $OP \parallel UW$, và theo Bổ đề 2 thì $O, E$ là hai điểm liên hợp đẳng giác đối với $\triangle MNP \ (4)$. Từ $(1), (2), (3), (4)$ và tính chất bảo toàn tỉ số kép của phép đối xứng trục:
$$N(KPOE) = N(LMEO) = N(TVYO) = (TVY) = (UZW) = P(UWZO) = P(LMEO) = P(KNOE).$$
Vậy $K$ thuộc $OE$, tức $K$ thuộc đường thẳng Euler của tam giác $ABC$.

*Nhận xét (Nguyễn Minh Hà):* Bài toán khó, chỉ có bốn bạn tham gia giải (Trần Duy Hưng – Hà Tĩnh, Nguyễn Trí Hiển – Quảng Nam, Trần Ngọc Tuyên – Bình Định, Nguyễn Tấn Nguyên Chương – Phú Yên).

---

### Bài L1/561
*Hai điểm $A, B$ nằm trên cùng một đường thẳng đi qua nguồn âm $S$ và ở cùng một phía so với nguồn âm (nguồn đẳng hướng, môi trường không hấp thụ). Biết mức cường độ âm tại $A$ là $L_A = 50\text{ dB}$, tại $B$ là $L_B = 30\text{ dB}$. Cho $C$ là một điểm trên đoạn $AB$ mà $CB = 2CA$. Tính mức cường độ âm tại $C$.*

**Lời giải.** Ta có:
$$L_A - L_B = 10\lg\frac{I_A}{I_B} = 10\lg\left(\frac{SB}{SA}\right)^2 = 20\text{ dB} \Rightarrow SB = 10SA \Rightarrow SC = 4SA.$$
$$L_A - L_C = 10\lg\left(\frac{SC}{SA}\right)^2 = 10\lg 16 \approx 12\text{ dB} \Rightarrow L_C \approx 38\text{ dB}.$$

*Nhận xét (Nguyễn Xuân Quang):* Chúc mừng Phạm Xuân Khánh (Đồng Nai) và Lê Thị Hồng Nga (Đồng Tháp) có lời giải đúng.

---

### Bài L2/561
*Đoạn mạch $AB$ gồm biến trở, cuộn cảm thuần và tụ điện mắc nối tiếp, đặt dưới điện áp $u = U\sqrt{2}\cos\omega t\ (\text{V})$. Khi $R = R_0$ thì công suất tiêu thụ đạt cực đại $P_m$. Khi $R = R_1$ hoặc $R = R_2$ thì công suất tiêu thụ bằng nhau bằng $120\text{ W}$ và hệ số công suất tương ứng là $k_1 = 0,6$ và $k_2 = 0,8$. Tính $P_m$.*

**Lời giải.** Khi $R = R_0$ thì $R_0 = |Z_L - Z_C|$ và $P_m = \dfrac{U^2}{2R_0}$. Khi $R = R_1$ hoặc $R = R_2$ cho cùng công suất $P$, $R_1, R_2$ là hai nghiệm của $R^2 - \dfrac{U^2}{P}R + (Z_L - Z_C)^2 = 0$, suy ra $P = \dfrac{U^2}{R_1 + R_2}$ và $R_1 R_2 = (Z_L - Z_C)^2 = R_0^2$.
Do đó $\dfrac{P_m}{P} = \dfrac{R_1 + R_2}{2R_0} \ (1)$. Hệ số công suất $k = \dfrac{R}{Z} = \dfrac{1}{\sqrt{1 + (R_0/R)^2}}$, suy ra $\dfrac{R_i}{R_0} = \dfrac{k_i}{\sqrt{1 - k_i^2}}$ ($i = 1, 2$). Thay vào $(1)$:
$$\frac{P_m}{P} = \frac{1}{2}\left(\frac{k_1}{\sqrt{1-k_1^2}} + \frac{k_2}{\sqrt{1-k_2^2}}\right) = \frac{1}{2}\left(\frac{0,6}{0,8} + \frac{0,8}{0,6}\right) = \frac{25}{24} \Rightarrow P_m = 120\cdot\frac{25}{24} = 125\text{ W}.$$

*Nhận xét (Đinh Thị Thái Quỳnh):* Chúc mừng Lê Đình Khánh Duy (Tiền Giang), Phạm Xuân Khánh (Đồng Nai) và Trương Đình Phúc (Thừa Thiên Huế) có lời giải đúng.
