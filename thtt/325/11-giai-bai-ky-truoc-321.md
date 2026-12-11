---
layout: thtt_article
title: "Giải bài kì trước (Các bài của số 321 & Cuộc thi kỉ niệm 40 năm THTT)"
slug: "11-giai-bai-ky-truoc-321"
section: "Giải bài kì trước"
author: "Nhiều tác giả"
issue: 325
month: "07"
year: 2004
magazine_pages: "16–24"
pages: "16–24"
lang: vi
permalink: /thtt/325/11-giai-bai-ky-truoc-321/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/325/photos/banner-giai-bai-ky-truoc.webp' | relative_url }}" alt="Chuyên mục Giải bài kì trước">
</figure>

## I. Giải các bài của số 321

### Bài T1/321 (Lớp 6)

*Viết số $2003^{2004}$ thành tổng các số nguyên dương. Đem tổng các lập phương tất cả các số hạng đó chia cho $3$ thì được dư là bao nhiêu?*

**Lời giải.** Giả sử $A = 2003^{2004} = a_1 + a_2 + \dots + a_k$, $B = a_1^3 + a_2^3 + \dots + a_k^3$, trong đó $a_1, a_2, \dots, a_k$ là các số nguyên dương.

Ta thấy $a^3 - a = a(a^2 - 1) = a(a - 1)(a + 1)$ là tích ba số nguyên liên tiếp nên chia hết cho $3$, do đó:
$$B - A = a_1^3 + a_2^3 + \dots + a_k^3 - (a_1 + a_2 + \dots + a_k) = (a_1^3 - a_1) + (a_2^3 - a_2) + \dots + (a_k^3 - a_k)$$
phải chia hết cho $3$, nghĩa là $A$ và $B$ có cùng số dư khi chia cho $3$.

Ta có $2003^2 = (3u + 2)^2 = 3v + 1$, trong đó $u, v$ là các số nguyên dương, suy ra $A = 2003^{2004} = (2003^2)^{1002} = (3v + 1)^{1002}$ chia cho $3$ dư $1$. Vậy số $B$ chia cho $3$ cũng có số dư là $1$.

*Nhận xét (Việt Hải):* Có thể tổng quát hóa bài toán này bằng cách thay $2003^{2004}$ bởi $a^{2n}$, trong đó $a$ không chia hết cho $3$. *(Bảng vàng khen ngợi các bạn ở Yên Bái, Phú Thọ, Vĩnh Phúc, Hà Nội, Nam Định, Hải Phòng, Nghệ An, Bình Định, TP Hồ Chí Minh.)*

### Bài T2/321 (Lớp 7)

*Đơn giản biểu thức:*
$$\frac{(a - 2)(a - 1002)}{a(a - b)(a - c)} + \frac{(b - 2)(b - 1002)}{b(b - a)(b - c)} + \frac{(c - 2)(c - 1002)}{c(c - a)(c - b)}$$
*trong đó các số $a, b, c$ đều khác nhau và khác $0$.*

**Lời giải.** *(Của bạn Nguyễn Tuấn Anh, 7B, THCS Lê Quý Đôn, TX Bỉm Sơn, Thanh Hóa).*

Ta xét bài toán khái quát hơn: Đơn giản biểu thức
$$P = \frac{(a - x)(a - y)}{a(a - b)(a - c)} + \frac{(b - x)(b - y)}{b(b - a)(b - c)} + \frac{(c - x)(c - y)}{c(c - a)(c - b)}$$
trong đó $a, b, c$ khác nhau và khác $0$.

Ta có:
$$P = \frac{a[a - (x + y)] + xy}{a(a - b)(a - c)} + \frac{b[b - (x + y)] + xy}{b(b - a)(b - c)} + \frac{c[c - (x + y)] + xy}{c(c - a)(c - b)}$$
$$= \frac{[a - (x + y)](c - b) + [b - (x + y)](a - c) + [c - (x + y)](b - a)}{(a - b)(b - c)(c - a)} + xy \cdot \left[\frac{bc(c - b) + ac(a - c) + ab(b - a)}{abc(a - b)(b - c)(c - a)}\right]$$
$$= \frac{xy(a - b)(b - c)(c - a)}{abc(a - b)(b - c)(c - a)} = \frac{xy}{abc}.$$

Trường hợp riêng của bài toán ứng với $x = 2$, $y = 1002$. Kết quả, sau khi rút gọn biểu thức đã cho bằng $\dfrac{2004}{abc}$.

*Nhận xét (Hồ Quang Vinh):* Nhiều bạn nhận xét bài toán tương tự câu 9 Đề thi tuyển sinh lớp 10 chuyên Toán – Tin ĐHSP Hà Nội 2003 (THTT số 321). *(Bảng vàng khen ngợi các bạn ở Bắc Ninh, Vĩnh Phúc, Hà Tây, Thanh Hóa, Hà Tĩnh, Quảng Trị, Thừa Thiên – Huế, Gia Lai, Khánh Hòa.)*

### Bài T3/321

*Chứng minh rằng:*

1) $\dfrac{a}{b} + \dfrac{b}{c} + \dfrac{c}{a} \ge \dfrac{a + b + c}{\sqrt[3]{abc}}$

2) $\dfrac{a^2}{b^2} + \dfrac{b^2}{c^2} + \dfrac{c^2}{d^2} + \dfrac{d^2}{a^2} \ge \dfrac{a + b + c + d}{\sqrt[4]{abcd}}$

*trong đó $a, b, c, d$ là các số dương.*

**Lời giải.** *(Của nhiều bạn).*

**1)** Áp dụng BĐT Cô-si cho 3 số dương, ta được:
$$\frac{a}{b} + \frac{a}{b} + \frac{b}{c} \ge 3\sqrt[3]{\frac{a^2}{bc}} = \frac{3a}{\sqrt[3]{abc}},$$
$$\frac{b}{c} + \frac{b}{c} + \frac{c}{a} \ge 3\sqrt[3]{\frac{b^2}{ac}} = \frac{3b}{\sqrt[3]{abc}},$$
$$\frac{c}{a} + \frac{c}{a} + \frac{a}{b} \ge 3\sqrt[3]{\frac{c^2}{ab}} = \frac{3c}{\sqrt[3]{abc}}.$$

Cộng từng vế của các BĐT trên ta suy ra $\dfrac{a}{b} + \dfrac{b}{c} + \dfrac{c}{a} \ge \dfrac{a + b + c}{\sqrt[3]{abc}}$. Đẳng thức xảy ra khi và chỉ khi $a = b = c$.

**2)** Đặt vế trái của BĐT cần chứng minh là $A$, vế phải là $B$. Áp dụng BĐT Cô-si cho 8 số dương: $3$ số $\dfrac{a^2}{b^2}$, $2$ số $\dfrac{b^2}{c^2}$, $1$ số $\dfrac{c^2}{d^2}$ và $2$ số $1$, ta có:
$$3\frac{a^2}{b^2} + 2\frac{b^2}{c^2} + \frac{c^2}{d^2} + 2 \ge 8\sqrt[8]{\frac{a^6}{b^2 c^2 d^2}} = \frac{8a}{\sqrt[4]{abcd}}.$$

Tương tự, ta cũng có:
$$3\frac{b^2}{c^2} + 2\frac{c^2}{d^2} + \frac{d^2}{a^2} + 2 \ge \frac{8b}{\sqrt[4]{abcd}},$$
$$3\frac{c^2}{d^2} + 2\frac{d^2}{a^2} + \frac{a^2}{b^2} + 2 \ge \frac{8c}{\sqrt[4]{abcd}},$$
$$3\frac{d^2}{a^2} + 2\frac{a^2}{b^2} + \frac{b^2}{c^2} + 2 \ge \frac{8d}{\sqrt[4]{abcd}}.$$

Cộng từng vế của các BĐT trên, ta được $6A + 8 \ge 8B$.

Cũng theo BĐT Cô-si thì $B = \dfrac{a + b + c + d}{\sqrt[4]{abcd}} \ge \dfrac{4\sqrt[4]{abcd}}{\sqrt[4]{abcd}} = 4$. Do đó $6A + 8 \ge 8B = 6B + 2B \ge 6B + 8$. Vậy $A \ge B$. Đẳng thức xảy ra khi và chỉ khi $a = b = c = d$.

*Nhận xét (Trần Hữu Nam):* Một số bạn đã chứng minh chính xác BĐT tổng quát $\left(\dfrac{a_1}{a_2}\right)^k + \left(\dfrac{a_2}{a_3}\right)^k + \dots + \left(\dfrac{a_n}{a_1}\right)^k \ge \dfrac{a_1 + a_2 + \dots + a_n}{\sqrt[n]{a_1 a_2 \dots a_n}}$ với $a_i > 0$ và $n \ge 2$, $k \ge \dfrac{n - 1}{2}$. *(Bảng vàng khen ngợi các bạn ở Phú Thọ, Vĩnh Phúc, Bắc Giang, Hà Nội, Nghệ An, Hà Tĩnh, Đắk Lắk, Khánh Hòa.)*

### Bài T4/321

*Tìm điều kiện cần và đủ của $m$ để hệ phương trình sau có nghiệm duy nhất:*
$$\begin{cases} x^2 = (2 + m)y^3 - 3y^2 + my & (1) \\ y^2 = (2 + m)z^3 - 3z^2 + mz & (2) \\ z^2 = (2 + m)x^3 - 3x^2 + mx & (3) \end{cases}$$

**Lời giải.** Để viết gọn ta đặt $F(t) = (2 + m)t^2 - 3t + m$ và $G(t) = (2 + m)t^2 - 4t + m$.

*Điều kiện cần.* Nếu $(x_0, y_0, z_0)$ là một nghiệm của hệ thì $(z_0, x_0, y_0)$ cũng là nghiệm, do đó, từ giả thiết nghiệm duy nhất, ta có $x_0 = y_0 = z_0$. Vậy nghiệm của hệ đang xét cũng là nghiệm của phương trình sau:
$$x^2 = (2 + m)x^3 - 3x^2 + mx \quad \text{hay} \quad x G(x) = 0. \tag{4}$$

Dễ thấy $(x, y, z) = (0, 0, 0)$ là nghiệm của hệ. Từ tính duy nhất của nghiệm và từ $(4)$ suy ra $G(x) \ne 0$ với mọi $x$ vì nếu $0 = G(0) = m$ thì $G(x)$ còn có nghiệm $x = 2$ nữa. Suy ra $\Delta'_G = 4 - m(m + 2) < 0$. Giải BPT này ta được:
$$m < -1 - \sqrt{5} \quad \text{hoặc} \quad m > -1 + \sqrt{5}. \tag{*}$$

*Điều kiện đủ.* Ta sẽ chứng minh $(*)$ cũng là điều kiện đủ. Từ điều kiện $(*)$ suy ra $G(t) \ne 0$ với mọi $t$ và $(2 + m)G(t) > 0$ với mọi $t$ $(5)$. Cũng từ điều kiện $(*)$ có $\Delta_F = 3^2 - 4m(m + 2) < 0$ và $(2 + m)F(t) > 0$ với mọi $t$. Xét PT $(3)$ có $x F(x) = z^2 \ge 0$ với mọi $x$ suy ra $(2 + m)x \ge 0$. Từ đó và $(5)$ suy ra $x G(x) \ge 0$ với mọi $x$.

Tương tự xét PT $(1)$, PT $(2)$ cũng có $y G(y) \ge 0$ và $z G(z) \ge 0$ với mọi $y, z$. Cộng theo từng vế của ba phương trình $(1), (2), (3)$ của hệ ta có:
$$x G(x) + y G(y) + z G(z) = 0. \tag{6}$$

Vế trái của $(6)$ là tổng ba số không âm do đó $x G(x) = y G(y) = z G(z) = 0$. Vì $G(t) \ne 0$ với mọi $t$ nên $x = y = z = 0$ và hệ có nghiệm duy nhất.

*Kết luận.* Điều kiện cần và đủ để hệ có nghiệm duy nhất là $m < -1 - \sqrt{5}$ hoặc $m > -1 + \sqrt{5}$.

*(Phan Doãn Thoại — Bảng vàng khen ngợi các bạn ở Vĩnh Phúc, Phú Thọ, Bắc Giang, Bắc Ninh, Hà Tây, Nam Định, Hải Phòng, Thanh Hóa, Quảng Nam, Khánh Hòa.)*

### Bài T5/321

*Cho hình thang $ABCD$ nội tiếp trong đường tròn bán kính $R = 3\text{ cm}$ với $BC = 2\text{ cm}$ và $AD = 4\text{ cm}$. Lấy điểm $M$ trên cạnh $AB$ sao cho $MB = 3MA$. Gọi $N$ là trung điểm của cạnh $CD$. Đường thẳng $MN$ cắt $AC$ tại điểm $P$. Tính diện tích tứ giác $APND$.*

**Lời giải.** Kí hiệu $S$ là diện tích.

Đường thẳng $MN$ cắt các đường thẳng $BC, AD$ lần lượt ở $K$ và $H$. Áp dụng định lí Ta-lét ta có:
$$\frac{HA}{BK} = \frac{MA}{BM} = \frac{1}{3},\qquad \frac{HD}{CK} = \frac{DN}{CN} = 1. \tag{1}$$

Từ $(1)$ và giả thiết suy ra $2 + CK = 3HA$ và $HA + 4 = CK$, nên $HA = 3\text{ (cm)}$ và $CK = 7\text{ (cm)}$.

Từ $\dfrac{CP}{PA} = \dfrac{CK}{HA} = \dfrac{7}{3}$ suy ra $\dfrac{CP}{AC} = \dfrac{7}{10}$.

Từ đó $\dfrac{S_{CPN}}{S_{CAD}} = \dfrac{CP}{CA} \times \dfrac{CN}{CD} = \dfrac{7}{20}$. Nên $S_{APND} = \dfrac{20 - 7}{20} S_{CAD} = \dfrac{13}{20} S_{CAD}$.

Mà chiều cao $\triangle CAD$ bằng chiều cao hình thang $ABCD$ và có 2 trường hợp:

**1) Tâm $O$ của đường tròn nằm trong $ABCD$ (Hình 1):**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/325/figures/giai-t5-321-hinh-1.svg' | relative_url }}" alt="Hình 1 — Bài T5/321 khi tâm O nằm trong hình thang ABCD">
  <figcaption>Hình 1</figcaption>
</figure>

$$h = \sqrt{BO^2 - \frac{BC^2}{4}} + \sqrt{AO^2 - \frac{AD^2}{4}} = 2\sqrt{2} + \sqrt{5}\text{ (cm)}.$$

Lúc đó $S_{APND} = \dfrac{13}{20}(2\sqrt{2} + \sqrt{5}) \times \dfrac{4}{2} = \dfrac{13}{10}(2\sqrt{2} + \sqrt{5})\text{ (cm}^2\text{)}$.

**2) Tâm $O$ của đường tròn nằm ngoài $ABCD$ (Hình 2):**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/325/figures/giai-t5-321-hinh-2.svg' | relative_url }}" alt="Hình 2 — Bài T5/321 khi tâm O nằm ngoài hình thang ABCD">
  <figcaption>Hình 2</figcaption>
</figure>

$$h = \sqrt{BO^2 - \frac{BC^2}{4}} - \sqrt{AO^2 - \frac{AD^2}{4}} = 2\sqrt{2} - \sqrt{5}\text{ (cm)}.$$

Lúc đó $S_{APND} = \dfrac{13}{20}(2\sqrt{2} - \sqrt{5}) \times \dfrac{4}{2} = \dfrac{13}{10}(2\sqrt{2} - \sqrt{5})\text{ (cm}^2\text{)}$.

*(Vũ Kim Thủy — Lưu ý nhiều bạn chỉ dựa vào hình vẽ nên thiếu một đáp số. Bảng vàng khen ngợi các bạn ở Phú Thọ, Vĩnh Phúc, Hưng Yên, Hà Nam, Nam Định, Thanh Hóa, Nghệ An, Quảng Bình, Quảng Ngãi, Đồng Nai.)*

### Bài T6/321

*Cho ba số nguyên dương $m, n, p$ sao cho $n + 1$ chia hết cho $m$. Hãy tìm công thức tính số các bộ $(x_1, x_2, \dots, x_p)$ gồm $p$ số nguyên dương sao cho tổng $x_1 + x_2 + \dots + x_p$ chia hết cho $m$, trong đó mỗi số $x_1, x_2, \dots, x_p$ đều không lớn hơn $n$.*

**Lời giải.** *(Dựa trên lời giải của bạn Huỳnh Trung Anh, 10T1, Hà Nội–Amsterdam, Hà Nội).*

Giả sử $n = km - 1$. Kí hiệu $E = \{1, 2, \dots, km\}$; $D = \{km\}$. Đặt:
$$A = \left\{(x_1, x_2, \dots, x_p) \mid x_1, x_2, \dots, x_p \in E \setminus D,\; \sum_{i=1}^p x_i \;\vdots\; m\right\},$$
$$B = \left\{(x_1, \dots, x_p) \mid x_1, \dots, x_p \in E \text{ và } \sum_{i=1}^p x_i \;\vdots\; m\right\},$$
$$C_i = \left\{(x_1, \dots, x_p) \mid x_1, \dots, x_p \in E \text{ sao cho } x_i \in D,\; \sum_{j=1}^p x_j \;\vdots\; m\right\}.$$

Ta thấy $|A| = |B| - |C|$ với $C = \bigcup_{i=1}^p C_i$.

- *Tính $|B|$:* Có $km$ cách chọn $x_1$, $km$ cách chọn $x_2$, $\dots$, $km$ cách chọn $x_{p-1}$. Với mỗi cách chọn $(x_1, \dots, x_{p-1})$ thì $x_p \equiv m - \sum_{i=1}^{p-1} x_i \pmod{m}$ và $x_p \le km$. Do đó $x_p$ chỉ có $k$ cách chọn. Vậy $|B| = (km)^{p-1} \cdot k = k^p m^{p-1}$.
- *Tính $|C|$:* Theo công thức tính số phần tử của hợp của $p$ tập hợp ta có:
$$|C| = \sum_{i=1}^p |C_i| - \sum_{1 \le i_1 < i_2 \le p} |C_{i_1} \cap C_{i_2}| + \dots + (-1)^{j-1} \sum_{1 \le i_1 < \dots < i_j \le p} |C_{i_1} \cap \dots \cap C_{i_j}| + \dots + (-1)^{p-1}|C_1 \cap C_2 \cap \dots \cap C_p|. \tag{1}$$

Lí luận tương tự như tính $|B|$ ta có $|C_{i_1} \cap C_{i_2} \cap \dots \cap C_{i_j}| = k^{p-j} m^{p-j-1}$ $(2)$ (với $1 \le j \le p - 1$) và $|C_1 \cap C_2 \cap \dots \cap C_p| = 1$.

Thay $(2)$ vào $(1)$ ta được:
$$|C| = \sum_{j=1}^{p-1} (-1)^{j-1} C_p^j k^{p-j} m^{p-j-1} + (-1)^{p-1} = -\frac{1}{m}\left(\sum_{j=0}^p (-1)^j C_p^j (km)^{p-j} - (km)^p - (-1)^p\right) + (-1)^{p-1}$$
$$= -\frac{1}{m}\left((km - 1)^p - (km)^p - (-1)^p\right) + (-1)^{p-1}. \tag{3}$$

Từ đó:
$$|A| = |B| - |C| = \frac{k^p m^p}{m} + \frac{1}{m}\left((km - 1)^p - (km)^p - (-1)^p\right) + (-1)^p = \frac{1}{m}\left(n^p - (-1)^p\right) + (-1)^p.$$

*(Đặng Hùng Thắng — Bảng vàng khen ngợi các bạn ở Bắc Giang, Vĩnh Phúc, Phú Thọ, Hà Nội, Thanh Hóa, Thừa Thiên – Huế, Đà Nẵng, Đắk Lắk.)*

### Bài T7/321

*Giả sử với hai số dương $a, b$ thì phương trình $x^3 - ax^2 + bx - a = 0$ có ba nghiệm lớn hơn $1$. Xác định giá trị $a, b$ để biểu thức $P = \dfrac{b^n - 3^n}{a^n}$ đạt giá trị nhỏ nhất và tìm giá trị đó ($n$ là số nguyên dương cho trước).*

**Lời giải.** Gọi $x_1, x_2, x_3$ là ba nghiệm của phương trình. Theo định lí Vi-ét thì:
$$\begin{cases} x_1 + x_2 + x_3 = a & (1) \\ x_1 x_2 + x_2 x_3 + x_3 x_1 = b & (2) \\ x_1 x_2 x_3 = a & (3) \end{cases}$$

Theo BĐT về trung bình cộng và trung bình nhân, ta được:
$$x_1 + x_2 + x_3 \ge 3\sqrt[3]{x_1 x_2 x_3} \quad \text{hay} \quad a \ge 3\sqrt[3]{a} \Rightarrow a \ge 3\sqrt{3}.$$

Theo BĐT $(x + y + z)^2 \ge 3(xy + yz + zx)$ thì:
$$b^2 = (x_1 x_2 + x_2 x_3 + x_3 x_1)^2 \ge 3(x_1 x_2 x_3)(x_1 + x_2 + x_3) = 3a^2 \quad \text{hay} \quad b \ge \sqrt{3}a.$$

Vậy nên:
$$P \ge \frac{\sqrt{3}^n a^n - 3^n}{a^n} = (\sqrt{3})^n - \frac{3^n}{a^n} \ge 3^{n/2} - \left(\frac{1}{\sqrt{3}}\right)^n.$$

Đẳng thức xảy ra khi và chỉ khi $a = 3\sqrt{3}$, $b = \sqrt{3}a = 9$. Khi đó phương trình có 3 nghiệm trùng nhau và đều bằng $\sqrt{3}$. Vậy $P_{\min} = \dfrac{3^n - 1}{3^{n/2}}$ khi $a = 3\sqrt{3}$, $b = 9$.

*(Nguyễn Văn Mậu — Bảng vàng khen ngợi các bạn lớp 10 và THCS ở Hà Nội, Hà Tây, Vĩnh Phúc, Hải Dương, Bắc Giang, Bắc Ninh, Phú Thọ, Hòa Bình, Hưng Yên, Thái Bình, Yên Bái, Quảng Ninh, Nam Định, Thanh Hóa, Nghệ An, Thừa Thiên – Huế, Đà Nẵng, Quảng Ngãi, TP Hồ Chí Minh, Đồng Tháp.)*

### Bài T8/321

*Đường tròn nội tiếp tam giác $ABC$ tiếp xúc với các cạnh $BC, CA, AB$ tương ứng tại $D, E, F$. Chứng minh rằng:*
$$\frac{DE}{\sqrt{BC \cdot CA}} + \frac{EF}{\sqrt{CA \cdot AB}} + \frac{FD}{\sqrt{AB \cdot BC}} \le \frac{3}{2}. \tag{*}$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/325/figures/giai-t8-321-noi-tiep.svg' | relative_url }}" alt="Hình vẽ giải bài T8/321 — Đường tròn nội tiếp tam giác ABC">
  <figcaption>Hình vẽ giải bài T8/321</figcaption>
</figure>

**Lời giải.** *(Của nhiều bạn).* Đặt $BC = a$, $CA = b$, $AB = c$; $a + b + c = 2p$; $\widehat{A} = 2\alpha$, $\widehat{B} = 2\beta$, $\widehat{C} = 2\gamma$. Gọi $I$ là tâm đường tròn nội tiếp tam giác $ABC$, $AI \perp EF$ tại $K$. Thế thì ta được $AE = AF = p - a$, $BF = BD = p - b$, $CD = CE = p - c$, và:
$$EF = 2EK = 2(p - a)\sin\alpha. \tag{1}$$

Tương tự: $FD = 2(p - b)\sin\beta$ và $DE = 2(p - c)\sin\gamma$.

Mặt khác, áp dụng định lí hàm số côsin vào $\triangle ABC$ và công thức $1 - \cos 2\alpha = 2\sin^2\alpha$, ta thu được hệ thức sau (và hai hệ thức tương tự):
$$\sin^2\alpha = \frac{(p - b)(p - c)}{bc}. \tag{2}$$

Từ $(1)$ và $(2)$ ta được:
$$\frac{EF}{\sqrt{CA \cdot AB}} = \frac{2(p - a)\sqrt{(p - b)(p - c)}}{bc}. \tag{3}$$

Áp dụng BĐT về trung bình cộng và trung bình nhân của hai số dương, ta lại được:
$$\begin{cases} b = (p - c) + (p - a) \ge 2\sqrt{(p - c)(p - a)} \\ c = (p - a) + (p - b) \ge 2\sqrt{(p - a)(p - b)} \end{cases}$$
và từ đó suy ra:
$$bc \ge 4(p - a)\sqrt{(p - b)(p - c)}. \tag{4}$$

Cuối cùng, từ $(3)$ và $(4)$ ta thu được BĐT $(5)$ và hai BĐT tương tự:
$$\frac{EF}{\sqrt{bc}} \le \frac{1}{2}. \tag{5}$$

Cũng vậy: $\dfrac{FD}{\sqrt{ca}} \le \dfrac{1}{2}$ và $\dfrac{DE}{\sqrt{ab}} \le \dfrac{1}{2}$.

Dấu đẳng thức xảy ra ở $(5)$ (cũng như ở hai BĐT tương tự) khi và chỉ khi $p - c = p - a$ và $p - a = p - b$, nghĩa là $a = b = c$. Từ đó ta thu được BĐT $(*)$ cần tìm. Đẳng thức xảy ra ở $(*)$ khi và chỉ khi tam giác $ABC$ là đều.

*Nhận xét (Nguyễn Đăng Phất):* Tòa soạn nhận được 346 lời giải đúng. Ngoài ra, bạn Hoàng Vũ Thao (10K1, THPT Lam Sơn, Thanh Hóa) còn đặt thêm một bài toán mới: Chứng minh BĐT $\dfrac{a^2}{a_1^2} + \dfrac{b^2}{b_1^2} + \dfrac{c^2}{c_1^2} \ge 12$, trong đó $a_1 = EF$, $b_1 = FD$, $c_1 = DE$. *(Bảng vàng khen ngợi các bạn trên toàn quốc.)*

### Bài L1/321

*Một khúc gỗ nhỏ khối lượng $m_1 = 100\text{ g}$ gắn vào một lò xo không khối lượng, có chiều dài tự nhiên $l_0 = 40\text{ cm}$, độ cứng $k = 100\text{ N/m}$, một đầu lò xo gắn vào tường. Vật nhỏ khác khối lượng $m_2 = 400\text{ g}$ đặt trên cùng một mặt phẳng nằm ngang với $m_1$ dọc theo trục lò xo và cách $m_1$ một đoạn $a = 2\text{ cm}$. Hai vật có thể chuyển động không ma sát trên mặt phẳng nằm ngang. Tại thời điểm $t = 0$ (lúc $m_1$ đang ở vị trí cân bằng), người ta truyền cho $m_1$ một vận tốc $v_0 = 40\pi\text{ cm/s}$ theo trục lò xo. Sau khi va chạm với $m_2$ thì $m_1$ dao động điều hòa với biên độ $A = \sqrt{7}\text{ cm}$. Chọn trục tọa độ $Ox$ như hình vẽ. Hãy viết phương trình chuyển động của các vật. Lấy $\pi^2 = 10$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/325/figures/giai-l1-321-lo-xo.svg' | relative_url }}" alt="Hình vẽ giải bài L1/321 — Con lắc lò xo va chạm vật m2">
  <figcaption>Hình vẽ bài L1/321</figcaption>
</figure>

**Lời giải.**

- *Trước khi $m_1$ va chạm vào $m_2$:* $m_2$ có tọa độ $x_{O2} = l_0 + a = 42\text{ (cm)}$ còn $m_1$ có tọa độ $x_{O1} = l_0 = 40\text{ cm}$. Phương trình dao động của $m_1$ là $x_1 = x_{O1} + A\sin(\omega t + \varphi)$, với $\omega = \sqrt{\dfrac{k}{m_1}} = 10\pi\text{ (rad/s)}$.

Từ điều kiện ban đầu (lúc $t = 0$), $x_{O1} = 40\text{ cm}$ và $v_{O1} = 40\pi\text{ (cm/s)}$ tìm được $A = 4\text{ cm}$ và $\varphi = 0$. Phương trình dao động của $m_1$ lúc $t \ge 0$ (trước va chạm) là $x_1 = 40 + 4\sin 10\pi t\text{ (cm)}$.

Thời gian $m_1$ chuyển động từ vị trí cân bằng đến khi va chạm với $m_2$ là: $4\sin 10\pi t = 2 \Rightarrow t = \dfrac{1}{60}\text{ (s)}$.

Sau khi va chạm với $m_2$, $m_1$ chuyển động ngược chiều và dao động với biên độ $\sqrt{7}\text{ (cm)}$, vì vậy phương trình dao động của $m_1$ khi $t > \dfrac{1}{60}\text{ (s)}$ là: $x'_1 = 40 + \sqrt{7}\sin(10\pi t + \varphi)\text{ (cm)}$, với điều kiện khi $t = \dfrac{1}{60}\text{ (s)}$ thì $x'_1 = 42\text{ cm}$. Suy ra $\varphi \approx 1{,}76\text{ rad}$. Như vậy, sau khi va chạm với $m_2$, phương trình dao động của $m_1$ là: $x'_1 = 40 + \sqrt{7}\sin(10\pi t + 1{,}76)\text{ (cm)}$.

- *Xét chuyển động của $m_2$ khi $t > \dfrac{1}{60}\text{ (s)}$:* Vận tốc của $m_1$ trước và sau khi va chạm với $m_2$ tương ứng là: $v = 10\pi\sqrt{4^2 - 2^2} = 20\pi\sqrt{3}\text{ (cm/s)}$ và $v_1 = 10\pi\sqrt{7 - 2^2} = 10\pi\sqrt{3}\text{ (cm/s)}$ (ngược chiều).

Áp dụng định luật bảo toàn động lượng tìm được vận tốc của $m_2$ sau va chạm là: $v_2 = 7{,}5\pi\sqrt{3}\text{ (cm/s)}$. Sau va chạm $m_2$ chuyển động đều. Vậy phương trình chuyển động của $m_2$ sau va chạm là:
$$x'_2 = 42 + 7{,}5\pi\sqrt{3}\left(t - \frac{1}{60}\right) \approx 41{,}3 + 40{,}8t\text{ (cm)}.$$

*(Mai Anh — Khen ngợi các bạn Hoàng Thị Hồng Hạnh ở Vĩnh Phúc và Phạm Quốc Việt ở Hưng Yên.)*

### Bài L2/321

*Hệ thấu kính đồng trục $O_1, O_2$ có thấu kính phân kì $O_1$ và thấu kính hội tụ $O_2$ với $f_2 = 6\text{ cm}$. Trước $O_1$, trên trục chính của hệ có một điểm sáng $S$ cách $O_1$ một đoạn $10\text{ cm}$. Sau $O_2$ đặt màn $E$ vuông góc trục chính cách $O_1$ một đoạn $15\text{ cm}$. Giữ $S, O_1$, màn $E$ cố định, di chuyển $O_2$ dọc theo trục chính người ta thấy ở hai vị trí của nó cách nhau một đoạn $l = 6\text{ cm}$ thì vệt sáng trên màn đều có đường kính bằng $1/3$ đường kính rìa của $O_2$ (nếu dịch màn ra xa kích thước vệt sáng giảm). Hãy tính tiêu cự $f_1$ của thấu kính $O_1$?*

**Lời giải.** Sơ đồ tạo ảnh:
$$S \xrightarrow[d_1 \;\; d'_1]{O_1} S_1 \xrightarrow[d_2 \;\; d'_2]{O_2} S_2.$$

Theo đề bài, $S_2$ là ảnh thật ($d'_2 > 0$). Kí hiệu $x$ là khoảng cách từ $O_2$ đến màn $E$, ta có: $d_2 = 15 - d'_1 - x = a - x$, với $a = 15 - d'_1$ $(1)$ (chú ý là $d'_1 < 0$). Theo đề bài:
$$\frac{d'_2 - x}{d'_2} = \frac{1}{3} \Rightarrow 3x = 2d'_2. \tag{2}$$

Mặt khác $d'_2 = \dfrac{d_2 f_2}{d_2 - f_2}$, với $f_2 = 6\text{ (cm)}$. Do đó, chú ý đến $(1)$ và $(2)$, ta có:
$$\frac{3x}{2} = \frac{(a - x) \cdot 6}{a - x - 6} \Rightarrow 3x^2 - (3a - 6)x + 12a = 0. \tag{3}$$

Theo đề bài, có hai vị trí của $O_2$ cách nhau là $l = 6\text{ cm}$ đều cho vệt sáng có cùng kích thước. Muốn vậy hai nghiệm $x_1$ và $x_2$ phải thỏa mãn điều kiện $x_2 - x_1 = l \Rightarrow \Delta = (3a - 6)^2 - 144a = (3 \times 6)^2 = 324 \Rightarrow a^2 - 20a - 32 = 0 \Rightarrow a \approx 21{,}49$ (loại nghiệm âm) $\Rightarrow d'_1 = 15 - a \approx -6{,}49\text{ cm} \Rightarrow f_1 = \dfrac{d_1 d'_1}{d_1 + d'_1} \approx -18{,}6\text{ cm}$.

*(Mai Anh — Bảng vàng khen ngợi các bạn ở Bắc Ninh, Vĩnh Phúc, Bắc Giang, Ninh Bình, Hà Nội, Quảng Ngãi, Hưng Yên, Nam Định, Thanh Hóa.)*

## II. Lời giải Cuộc thi kỉ niệm 40 năm Tạp chí Toán học và Tuổi trẻ

### Bài T1/THCS

*Viết $2004$ số tự nhiên từ $1$ đến $2004$ theo một thứ tự nào đó được dãy số $a_1, a_2, a_3, a_4, \dots, a_{2003}, a_{2004}$. Tìm giá trị lớn nhất của tổng*
$$P = \sqrt{a_1 + a_2} + \sqrt{a_3 + a_4} + \dots + \sqrt{a_{2003} + a_{2004}}$$
*khi thay đổi thứ tự của dãy số.*

**Lời giải.** Trước hết, ta có tổng của $2004$ số tự nhiên liên tiếp đầu tiên bằng:
$$S = 1 + 2 + 3 + 4 + \dots + 2003 + 2004 = (1 + 2004) + (2 + 2003) + \dots + (1002 + 1003) = 1002 \cdot 2005.$$

Áp dụng bất đẳng thức Cô-si cho hai số dương, ta được:
$$\sqrt{2005(a_1 + a_2)} \le \frac{2005 + (a_1 + a_2)}{2} \quad \text{hay} \quad \sqrt{a_1 + a_2} \le \frac{2005 + (a_1 + a_2)}{2\sqrt{2005}}.$$

Cũng tương tự, lần lượt ta có:
$$\sqrt{a_3 + a_4} \le \frac{2005 + (a_3 + a_4)}{2\sqrt{2005}}, \quad \dots, \quad \sqrt{a_{2003} + a_{2004}} \le \frac{2005 + (a_{2003} + a_{2004})}{2\sqrt{2005}}.$$

Cộng theo từng vế tất cả $1002$ bất đẳng thức trên, ta được một bất đẳng thức mà vế trái của nó là tổng $P$ còn trong vế phải có $a_1 + a_2 + \dots + a_{2004} = S = 1002 \cdot 2005$. Nghĩa là:
$$P \le \frac{1002 \cdot 2005 + S}{2\sqrt{2005}} = \frac{1002 \cdot 2005 + 1002 \cdot 2005}{2\sqrt{2005}} = 1002\sqrt{2005}.$$

Đẳng thức xảy ra khi $a_1 + a_2 = a_3 + a_4 = \dots = a_{2003} + a_{2004} = 2005$.

Vậy giá trị lớn nhất của $P$ là $1002\sqrt{2005}$.

*Nhận xét (Nguyễn Anh Dũng):* Nhiều bạn đã sử dụng BĐT Bunhiacôpski tổng quát để giải bài trên nhưng kiến thức này không thuộc chương trình toán cấp THCS.

### Bài T2/THCS

*Cho tứ giác lồi $ABCD$ với $AC = BD$ và $AC$ vuông góc với $BD$. Về phía ngoài tứ giác dựng các tam giác đều $ABX, BCY, CDZ, DAT$. Chứng minh rằng $XZ = YT$ và $XZ$ vuông góc với $YT$.*

**Lời giải.** Trước hết xin phát biểu (không chứng minh) một bổ đề quen thuộc:

*Bổ đề.* Cho tam giác $ABC$. Về phía ngoài nó (hoặc về phía trong) ta dựng các tam giác đều $ABE, ACF$. Các điểm $M, N, P$ theo thứ tự là trung điểm của $BC, AE, AF$. Khi đó, tam giác $MNP$ đều (Hình 1).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/325/figures/giai-40nam-t2-thcs-hinh-1.svg' | relative_url }}" alt="Hình 1 — Bổ đề cho bài T2/THCS Cuộc thi 40 năm THTT">
  <figcaption>Hình 1</figcaption>
</figure>

*Trở lại bài toán của ta (Hình 2):*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/325/figures/giai-40nam-t2-thcs-hinh-2.svg' | relative_url }}" alt="Hình 2 — Chứng minh XZ = YT và XZ vuông góc YT">
  <figcaption>Hình 2</figcaption>
</figure>

Gọi $M, N, P, Q$ lần lượt là trung điểm của $AB, BC, CD, DA$. Từ giả thiết $AC = BD$; $AC \perp BD$, dễ thấy $MNPQ$ là hình vuông $(1)$.

Gọi $H, F, K, E$ lần lượt là trung điểm của $XY, YZ, ZT, TX$. Theo bổ đề trên, các tam giác $MNH, NPF, PQK, QME$ là đều $(2)$.

Từ $(1), (2)$ suy ra: $HFKE$ là hình vuông $\Rightarrow EK = EH$; $EK \perp EH$ $(3)$.

Chú ý rằng: $XZ \parallel EK$ và $XZ = 2EK$; $YT \parallel EH$ và $YT = 2EH$ $(4)$.

Từ $(3), (4)$ suy ra: $XZ = YT$; $XZ \perp YT$.

*NGUYỄN MINH HÀ*

### Bài T1/THPT

*Dãy số $(a_n)$ ($n = 1, 2, 3, \dots$) được xác định bởi $a_1 = \dfrac{1}{2^{1965}}$, $a_n = \dfrac{-1}{2^{1964 + n}}$ với $n = 2, 3, \dots, 40$. Chứng minh rằng với mọi số thực $b_1, b_2, \dots, b_{40}$ thì bất đẳng thức sau đúng:*
$$\sum_{i, j = 1}^{40} a_i a_j |b_i - b_j| \le 0.$$

**Lời giải.** *Nhận xét.* Với mọi $i \ge 2, j \ge 2$, $a_i a_j > 0$ và $|b_i - b_j| \le |b_i - b_1| + |b_j - b_1|$; nếu trong hai số $i, j$ có một số bằng $1$ thì $|b_i - b_j| = |b_i - b_1| + |b_j - b_1|$. Do đó:
$$\sum_{i, j = 1}^{40} a_i a_j |b_i - b_j| \le \sum_{i, j = 1}^{40} a_i a_j \big(|b_i - b_1| + |b_j - b_1|\big) = 2\left(\sum_{i=2}^{40} a_i |b_i - b_1|\right)\left(\sum_{i=1}^{40} a_i\right) = -2a_{40}\left(\sum_{i=2}^{40} a_i |b_i - b_1|\right) \le 0$$
vì $\sum_{i=1}^{40} a_i = -a_{40}$ và $a_i < 0$ với mọi $i = 2, 3, \dots, 40$.

Đẳng thức xảy ra khi và chỉ khi $b_1 = b_2 = \dots = b_{40}$.

*NGUYỄN MINH ĐỨC*

### Bài T2/THPT

*Tìm tất cả các hàm $f : \mathbb{R}^+ \to \mathbb{R}^+$ thỏa mãn điều kiện $f\left(\dfrac{f(x)}{y}\right) = y f(y) f(f(x))$ với mọi số thực dương $x, y$.*

**Lời giải.** Xét hệ thức:
$$f\left(\frac{f(x)}{y}\right) = y f(y) f(f(x)),\quad \forall x > 0,\; \forall y > 0. \tag{1}$$

- Cho $y = 1$, ta có: $f(f(x)) = f(1) f(f(x))$, $\forall x > 0$. Vì $f(f(x)) > 0 \Rightarrow f(1) = 1 \Rightarrow f(f(1)) = f(1) = 1$.
- Cho $x = 1$, ta có: $f\left(\dfrac{f(1)}{y}\right) = y f(y) f(f(1))$, $\forall y > 0$, suy ra:
$$y f(y) = f\left(\frac{1}{y}\right),\quad \forall y > 0. \tag{2}$$

Từ $(2)$ sử dụng $(1)$ ta biến đổi như sau:
$$f(f(y)) = f\left(\frac{f\left(\frac{1}{y}\right)}{y}\right) = y f(y) f\left(f\left(\frac{1}{y}\right)\right) = y f(y) f(y f(y))$$
$$= y f(y) f\left(\frac{f(y)}{\frac{1}{y}}\right) = y f(y) \cdot \frac{1}{y} f\left(\frac{1}{y}\right) f(f(y)) = f(y) f\left(\frac{1}{y}\right) f(f(y))$$
$$\Rightarrow f(y) f\left(\frac{1}{y}\right) = 1. \tag{3}$$

Nhân theo từng vế $(2)$ và $(3)$ rồi giản ước cho $f\left(\dfrac{1}{y}\right) > 0$ ta được:
$$y f^2(y) = 1,\; \forall y > 0 \Rightarrow f(y) = \frac{1}{\sqrt{y}},\; \forall y > 0 \quad \text{hay} \quad f(x) = \frac{1}{\sqrt{x}},\; \forall x > 0.$$

Thử lại dễ thấy hàm $f(x) = \dfrac{1}{\sqrt{x}}$, $x \in \mathbb{R}^+$ thỏa mãn điều kiện bài toán. Vậy hàm số duy nhất thỏa mãn điều kiện bài toán là $f(x) = \dfrac{1}{\sqrt{x}}$, $\forall x > 0$.

*Nhận xét (Đặng Thanh Hải):* Một số bạn mắc sai lầm khi có $(2)$ đặt $z = f(x) \Rightarrow f(z) = \dfrac{1}{\sqrt{z}}$, rồi kết luận luôn $f(x) = \dfrac{1}{\sqrt{x}}$ mà chưa chứng minh $f(x)$ là toàn ánh.

---

**Đón đọc Tuyển tập 30 năm Tạp chí Toán học & Tuổi trẻ:** Nhân kỉ niệm 40 năm báo Toán học và Tuổi trẻ, *Tuyển tập 30 năm Tạp chí Toán học và Tuổi trẻ* (dày 508 trang khổ $19 \times 27$, giá bán lẻ thống nhất toàn quốc 42.000 đồng) sẽ được tái bản và ra mắt bạn đọc vào đầu năm học mới. — *THTT*
