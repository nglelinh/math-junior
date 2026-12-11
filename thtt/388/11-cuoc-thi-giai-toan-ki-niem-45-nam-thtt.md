---
layout: thtt_article
title: "Cuộc thi giải toán Kỉ niệm 45 năm tạp chí Toán học và Tuổi trẻ (T7/THCS, T8/THCS, T7/THPT, T8/THPT)"
slug: "11-cuoc-thi-giai-toan-ki-niem-45-nam-thtt"
section: "Cuộc thi Kỉ niệm 45 năm THTT"
author: "Ban Giám khảo Cuộc thi Kỉ niệm 45 năm THTT"
issue: 388
month: "10"
year: 2009
magazine_pages: "24–28"
pages: "24–28"
lang: vi
permalink: /thtt/388/11-cuoc-thi-giai-toan-ki-niem-45-nam-thtt/
---

### ★ Bài T7/THCS

*Giải hệ phương trình*

$$\begin{cases} \left(x + \sqrt{x^2 + 1}\right)\left(y + \sqrt{y^2 + 1}\right) = 1 \qquad (1) \\ y + \dfrac{y}{\sqrt{x^2 - 1}} + \dfrac{35}{12} = 0. \qquad (2) \end{cases}$$

**Lời giải.** Điều kiện $x^2 - 1 > 0 \iff x < -1$ hoặc $x > 1$. Lưu ý rằng với mọi số thực $x, y$ luôn có $\left(x + \sqrt{x^2 + 1}\right)\left(-x + \sqrt{x^2 + 1}\right) = 1$ và $\left(y + \sqrt{y^2 + 1}\right)\left(-y + \sqrt{y^2 + 1}\right) = 1$. Kết hợp với PT $(1)$ được

$$\begin{cases} x + \sqrt{x^2 + 1} = -y + \sqrt{y^2 + 1} \\ y + \sqrt{y^2 + 1} = -x + \sqrt{x^2 + 1}. \end{cases}$$

Cộng theo vế hai đẳng thức trên và rút gọn, suy ra $y = -x$. Thay vào PT $(2)$ ta có

$$x + \frac{x}{\sqrt{x^2 - 1}} = \frac{35}{12}. \qquad (3)$$

- Nếu $x < -1$ thì $\text{VT}(3) < 0$, phương trình không thỏa mãn.
- Nếu $x > 1$, bình phương hai vế thì được

$$x^2 + \frac{2x^2}{\sqrt{x^2 - 1}} + \frac{x^2}{x^2 - 1} = \left(\frac{35}{12}\right)^2 \iff \frac{x^4}{x^2 - 1} + \frac{2x^2}{\sqrt{x^2 - 1}} - \frac{1225}{144} = 0.$$

Đặt $t = \dfrac{x^2}{\sqrt{x^2 - 1}}$, $t > 0$. PT trở thành $t^2 + 2t - \dfrac{1225}{144} = 0 \iff t = \dfrac{25}{12}$ (nhận) hoặc $t = -\dfrac{49}{12}$ (loại). Từ $\dfrac{x^2}{\sqrt{x^2 - 1}} = \dfrac{25}{12}$, bình phương hai vế được

$$144x^4 - 625x^2 + 625 = 0 \iff x^2 = \frac{25}{9} \text{ hoặc } x^2 = \frac{25}{16}.$$

Vì $x > 1; y = -x$ nên hệ phương trình có hai nghiệm $(x; y)$ là $\left(\dfrac{5}{3}; -\dfrac{5}{3}\right)$ và $\left(\dfrac{5}{4}; -\dfrac{5}{4}\right)$. $\square$

*Nhận xét (Nguyễn Anh Dũng):* Các bạn có lời giải tốt đến từ Vĩnh Phúc, Bắc Ninh, Nghệ An, Quảng Trị, Quảng Ngãi, Kon Tum.

---

### ★ Bài T8/THCS

*Cho tam giác $ABC$ với trọng tâm $G$ và điểm $O$ nằm trong tam giác đó. Các đường thẳng $AO, BO, CO$ theo thứ tự cắt $BC, CA, AB$ tại $A_1, B_1, C_1$. Gọi $A_2, B_2, C_2$ theo thứ tự là các điểm đối xứng của $O$ qua trung điểm của $B_1 C_1, C_1 A_1, A_1 B_1$. Chứng minh rằng các đường thẳng $AA_2, BB_2, CC_2$ đồng quy tại một điểm thuộc $OG$.*

**Lời giải.** Trước hết, xin giới thiệu và chứng minh hai bổ đề.

**Bổ đề 1.** *Cho tam giác $ABC$ và điểm $O$ nằm trong tam giác. $BO, CO$ theo thứ tự cắt $AC, AB$ tại $M, N$; $E, F$ theo thứ tự là điểm đối xứng của $O$ qua trung điểm của $MN, BC$. Khi đó $A, E, F$ thẳng hàng.*

*Chứng minh (Hình 1).* Đặt $P = NE \cap AC$; $Q = CF \cap AB$. Dễ thấy $OMEN, OBFC$ là các hình bình hành. Suy ra $EM \parallel NC$; $NP \parallel BM \parallel QC$; $BF \parallel NC$. Từ đó, theo định lí Thalès

$$\frac{EN}{EP} = \frac{MC}{MP} = \frac{BQ}{BN} = \frac{FQ}{FC}.$$

Do đó, theo định lí về chùm đường thẳng đồng quy, chú ý rằng $NP \parallel QC$, ta có $A, E, F$ thẳng hàng.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/388/figures/11-hinh-t8-1.svg' | relative_url }}" alt="Hình 1 — Bổ đề 1 của Bài T8/THCS">
  <figcaption>Hình 1 (Bổ đề 1)</figcaption>
</figure>

**Bổ đề 2.** *Cho tam giác $ABC$ với trọng tâm $G$. Điểm $O$ nằm trong tam giác còn $X, Y, Z$ theo thứ tự là điểm đối xứng của $O$ qua trung điểm của các cạnh $BC, CA, AB$. Khi đó $AX, BY, CZ$ đồng quy tại một điểm thuộc $OG$.*

*Chứng minh (Hình 2).* Gọi $M, N, P$ theo thứ tự là trung điểm của $BC, CA, AB$. Chú ý rằng $M, N, P$ theo thứ tự là trung điểm của $OX, OY, OZ$, ta có $BOCX, COAY, AOBZ$ là các hình bình hành. Từ đó suy ra $BCYZ, CAZX, ABXY$ là các hình bình hành. Do đó các đoạn $AX, BY, CZ$ đôi một cắt nhau tại trung điểm mỗi đoạn. Vậy $AX, BY, CZ$ đồng quy tại điểm $K$, trung điểm mỗi đoạn. $(1)$ Mặt khác, vì $G$ là trọng tâm tam giác $ABC$ nên $G$ thuộc đoạn $AM$ và $\dfrac{GA}{GM} = 2$. Chú ý rằng $MO = MX$, ta có $G$ là trọng tâm tam giác $AOX$. Từ $KA = KX$ suy ra $K$ thuộc $OG$. $(2)$ Từ $(1)$ và $(2)$ suy ra kết quả bổ đề 2.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/388/figures/11-hinh-t8-2.svg' | relative_url }}" alt="Hình 2 — Bổ đề 2 của Bài T8/THCS">
  <figcaption>Hình 2 (Bổ đề 2)</figcaption>
</figure>

**Trở lại bài T8/THCS.** Gọi $A_3, B_3, C_3$ theo thứ tự là điểm đối xứng của $O$ qua trung điểm của $BC, CA, AB$. Theo bổ đề 1, các bộ ba điểm $(A, A_2, A_3); (B, B_2, B_3); (C, C_2, C_3)$ thẳng hàng. $(3)$ Theo bổ đề 2, $AA_3, BB_3, CC_3$ đồng quy tại một điểm thuộc $OG$. $(4)$ Từ $(3)$ và $(4)$ suy ra đpcm. $\square$

*Nhận xét (Nguyễn Minh Hà):* Bài toán này khá khó, chỉ có ít bạn tham gia giải. Các bạn có lời giải tốt đến từ Phú Thọ, Vĩnh Phúc, Hà Nội, Hải Dương, Nghệ An, Hà Tĩnh, Bạc Liêu, Đồng Nai.

---

### ★ Bài T7/THPT

*Cho hàm số $f : \mathbb{N} \to \mathbb{N}$ thỏa mãn điều kiện:*

$$\begin{cases} \big(f(2n) + f(2n+1) + 1\big)\big(f(2n+1) - f(2n) - 1\big) = 3\big(1 + 2f(n)\big) \\ f(2n) \ge f(n) \end{cases}$$

*với mọi số tự nhiên $n$. Hãy tìm các số tự nhiên $n$ sao cho $f(n) \le 2009$.*

**Lời giải.** Do $3(1 + 2f(n))$ là số nguyên dương lẻ, suy ra $f(2n+1) - f(2n) - 1$ là số nguyên dương lẻ. Do đó $f(2n+1) \ge f(2n) + 2 > f(2n) \ge f(n)$ đúng với mọi số tự nhiên $n$. Bởi vậy $f(2n+1) + f(2n) + 1 \ge 2f(2n) + 3 > 1 + 2f(n), \forall n \in \mathbb{N}$. Từ đó ta có

$$\begin{cases} f(2n+1) - f(2n) - 1 = 1 \\ f(2n+1) + f(2n) + 1 = 3(1 + 2f(n)), \end{cases} \quad \forall n \in \mathbb{N}.$$

Suy ra $\forall n \in \mathbb{N}$ thì $f(2n+1) = f(2n) + 2$; $f(2n) = 3f(n)$. $(1)$

Tiếp theo ta chứng minh bằng quy nạp theo $n \in \mathbb{N}$ rằng $f(n) < f(n+1)$. $(2)$ Từ $(1)$ có $f(0) = 3f(0) \Rightarrow f(0) = 0$ và $f(1) = f(0) + 2 = 2 > f(0)$. Giả sử đã có $f(0) < f(1) < \dots < f(k)$, $k \in \mathbb{N}^*$:
- Nếu $k = 2m$ ($m \in \mathbb{N}^*$) thì $f(k+1) = f(2m+1) = f(2m) + 2 > f(2m) = f(k)$.
- Nếu $k = 2m+1$ ($m \in \mathbb{N}$) thì $f(k+1) = f(2m+2) = 3f(m+1) \ge 3(f(m) + 1) > 3f(m) + 2 = f(2m) + 2 = f(2m+1) = f(k)$.

Như vậy $(2)$ đúng. Từ $(1)$ ta tính được:
$f(0) = 0, f(1) = 2, f(2) = 6, f(3) = 8$,
$f(13) = f(12) + 2 = 3^2 f(3) + 2 = 74$,
$f(27) = 3f(13) + 2 = 224$,
$f(53) = 3^2 f(13) + 2 = 668$,
$f(108) = 3^2 f(27) = 2016$,
$f(107) = 3f(53) + 2 = 2006$.

Bởi vậy $f(107) < 2009 < f(108)$. Kết hợp với $(2)$ ta kết luận $f(n) \le 2009 \iff n \in \{0, 1, 2, \dots, 107\}$. $\square$

*Nhận xét (Nguyễn Minh Đức):* Đây là bài toán hàm số số học hay nhưng không quá khó. Nhiều bạn có lời giải tốt đến từ Bắc Ninh, Quảng Ninh, Hải Dương, Vĩnh Phúc, Hà Nội, Nam Định, Thanh Hóa, Hà Tĩnh, Bình Định, Phú Yên.

---

### ★ Bài T8/THPT

*Cho hai điểm $A, B$ phân biệt và cố định trên đường thẳng $\Delta$, xác định điểm $N$ sao cho $\overrightarrow{BN} = k\overrightarrow{BA}$ với $k = \dfrac{\overline{MA}}{\overline{MB}}$. $(*)$ Trên nửa mặt phẳng bờ $\Delta$, dựng nửa đường tròn $(\alpha)$ đường kính $MN$. Chứng minh rằng khi $M$ di động trên $\Delta$ thì $(\alpha)$ luôn tiếp xúc với một đường tròn cố định.*

**Lời giải.** Dễ thấy rằng khi $M \equiv A$ thì $k = 0$ và $N \equiv B$; khi $M \equiv B$ thì $N$ ra vô tận trên $\Delta$ và khi $M$ chạy ra vô tận trên $\Delta$ thì $k = 1$ và $N \equiv A$. Với ba vị trí đặc biệt này ta có nửa đường tròn $\left(O, c = \dfrac{AB}{2}\right)$ và hai tia $Aa, Bb$ vuông góc với $\Delta$ ở $A, B$. Ta dự đoán đường tròn cố định $\mathscr{C}$ tiếp xúc với $Aa, Bb$ và nửa đường tròn $(O, c)$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/388/figures/11-hinh-t8-thpt.svg' | relative_url }}" alt="Hình minh họa Bài T8/THPT — Đường tròn hình bao cố định tiếp xúc với họ nửa đường tròn đường kính MN">
  <figcaption>Hình minh họa Bài T8/THPT</figcaption>
</figure>

*Chứng minh.* Chọn hệ trục tọa độ $Oxy$ với gốc $O$ là trung điểm $AB$, đặt $AB = 2c$ thì $A(-c; 0)$ và $B(c; 0)$, trục $x'Ox$ là $\Delta$, trục $y'Oy$ là trung trực của $AB$. Gọi $C(0; y)$ ($y > 0$), $M(x_1; 0)$, $N(x_2; 0)$. Tâm $D$ của nửa đường tròn $(\alpha)$ có tọa độ $D\left(\dfrac{x_1 + x_2}{2}; 0\right)$ và bán kính $\rho = \dfrac{|x_2 - x_1|}{2}$.

Dễ thấy $(*) \iff \overline{BM} \cdot \overline{BN} + \overline{AB} \cdot \overline{AM} = 0 \iff \overline{BM} \cdot \overline{AN} = -\overline{AB}^2$. $(1)$ Vì vậy $(1)$ tương đương với $x_2 = \dfrac{cx_1 + 3c^2}{-x_1 + c}$, do đó

$$(*) \iff x_1 x_2 + c(x_1 - x_2) + 3c^2 = 0. \qquad (2)$$

Điều kiện cần và đủ để đường tròn $\mathscr{C}(C, R)$ tiếp xúc với $(\alpha)$ là $DC = \rho \pm R$. $(3)$ Tính phương tích $p = \mathscr{P}_{O/(\alpha)}$ bằng hai cách:
- Một mặt, $p = \overline{OM} \cdot \overline{ON} = x_1 x_2 = c(x_2 - x_1) - 3c^2 = \pm 2c\rho - 3c^2$. $(4)$
- Mặt khác, $p = \overline{OD}^2 - \rho^2 = (DC^2 - OC^2) - \rho^2 = (\rho \pm R)^2 - y^2 - \rho^2 = R^2 - y^2 \pm 2\rho R$. $(5)$

Từ $(4)$ và $(5)$ thu được hệ thức

$$2\rho(c \mp R) = 3c^2 - (y^2 - R^2). \qquad (**)$$

Để $(**)$ thỏa mãn với mọi giá trị của $\rho$, cần và đủ là $c \mp R = 0$ và $3c^2 - (y^2 - R^2) = 0$ ($y > 0$), tương đương với $R = c$ và $\overline{OC} = y = 2c$.

Vậy khi điểm $M$ di động trên $\Delta$, nửa đường tròn $(\alpha)$ đường kính $MN$ luôn tiếp xúc với đường tròn cố định $\mathscr{C}(C, R)$ có tâm $C$ nằm trên tia $Oy$ (trung trực $AB$) thỏa mãn $OC = 2c = AB$ và bán kính $R = c = \dfrac{AB}{2}$. $\square$

*Nhận xét (Nguyễn Đăng Phất):* Đường tròn $\mathscr{C}$ gọi là *hình bao* của họ các nửa đường tròn $(\alpha)$. Biểu dương các bạn có lời giải độc đáo: Trần Trọng Huy (Nam Định), Nguyễn Hồng Sơn (Quảng Nam), Nguyễn Đồng Tiến (Bình Định), Huỳnh Công Bằng, Lê Phúc Lữ (Bến Tre).
