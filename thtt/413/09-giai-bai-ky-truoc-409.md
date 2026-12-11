---
layout: thtt_article
title: "Giải bài kì trước (Các bài của số 409)"
slug: "09-giai-bai-ky-truoc-409"
section: "Giải bài kì trước"
author: "Ban Biên tập THTT"
issue: 413
month: "11"
year: 2011
magazine_pages: "18–26"
pages: "18–26"
lang: vi
permalink: /thtt/413/09-giai-bai-ky-truoc-409/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/413/photos/header-giai-bai-ky-truoc.webp' | relative_url }}" alt="Giải bài kì trước">
</figure>

### Bài T1/409

*Không quy đồng mẫu số biểu thức trong ngoặc, tìm số nguyên $x$ biết rằng*

$$\left(\frac{2009}{2010} + \frac{2010}{2011} + \frac{2011}{2009}\right)(x - 2011) > 3x - 6033.$$

**Lời giải.** Đặt

$$A = \frac{2009}{2010} + \frac{2010}{2011} + \frac{2011}{2009} = 1 - \frac{1}{2010} + 1 - \frac{1}{2011} + 1 + \frac{2}{2009} = 3 + \left(\frac{1}{2009} - \frac{1}{2010}\right) + \left(\frac{1}{2009} - \frac{1}{2011}\right).$$

Suy ra $A > 3$ hay $A - 3 > 0 \quad (1)$. Từ giả thiết có

$$A(x - 2011) > 3(x - 2011) \Leftrightarrow (A - 3)(x - 2011) > 0 \Leftrightarrow x - 2011 > 0 \text{ (theo (1))} \Leftrightarrow x > 2011.$$

Vậy ta tìm được các số nguyên $x \ge 2012$ thỏa mãn đề bài. $\blacksquare$

*Nhận xét.* Rất nhiều bạn cho được kết quả $x \ge 2012$ nhưng chỉ dùng kí hiệu $\Rightarrow$ nên lời giải chưa chặt chẽ; để chặt chẽ cần biến đổi tương đương ($\Leftrightarrow$) hoặc thử lại. *(Tuyên dương các bạn có lời giải đúng ở Phú Thọ, Bắc Ninh, Thanh Hóa, Nghệ An, Quảng Ngãi.)* — *VIỆT HẢI*

---

### Bài T2/409

*Cho tam giác $ABC$ có $M, N, P$ thứ tự là trung điểm của các cạnh $BC, CA, AB$. Trên tia đối của các tia $BA, CA, CB, AB, AC, BC$ theo thứ tự lấy các điểm $A_1, A_2, B_1, B_2, C_1, C_2$ sao cho $BA_1 = CA_2$, $CB_1 = AB_2$, $AC_1 = BC_2$. Gọi $A_0, B_0, C_0$ thứ tự là trung điểm của $A_1A_2, B_1B_2, C_1C_2$. Chứng minh rằng các đường thẳng $A_0M, B_0N, C_0P$ đồng quy.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/413/figures/09-bai-t2-409.svg' | relative_url }}" alt="Hình vẽ Bài T2/409">
  <figcaption>Bài T2/409</figcaption>
</figure>

**Lời giải.** Trước hết, dễ dàng chứng minh được tính chất: *"Trong tam giác, đoạn thẳng nối trung điểm của hai cạnh thì song song với cạnh còn lại và bằng nửa độ dài cạnh ấy"*.

Bây giờ ta chứng minh tia đối của tia $MA_0$ là tia phân giác của góc $PMN$. Thật vậy, gọi $E, F$ lần lượt là trung điểm của $BA_2$ và $CA_1$. Ta có $P, M, E$ thẳng hàng; $N, M, F$ thẳng hàng. Hơn nữa, theo tính chất nêu trên ta có

$$ME = \frac{1}{2} CA_2, \quad EA_0 = \frac{1}{2} BA_1, \quad \text{mà } BA_1 = CA_2 \text{ (gt) nên } ME = EA_0 = \frac{1}{2} BA_1.$$

Tương tự, $MF = FA_0 = \dfrac{1}{2} BA_1$. Suy ra $\triangle EMA_0 = \triangle FMA_0$ (c.c.c) $\Rightarrow \widehat{EMA_0} = \widehat{FMA_0}$.

Vậy $MA_0$ là tia phân giác của góc $EMF$, mà $\widehat{PMN}$ và $\widehat{EMF}$ là hai góc đối đỉnh nên tia đối của tia $MA_0$ là tia phân giác của góc $PMN$. Tương tự ta có tia đối của tia $NB_0$ là tia phân giác của góc $PNM$, tia đối của tia $PC_0$ là tia phân giác của góc $MPN$. Trong tam giác $PMN$, ba tia phân giác của các góc $M, N, P$ phải đồng quy. Vậy các đường thẳng $A_0M, B_0N, C_0P$ đồng quy. $\blacksquare$

*Nhận xét.* Bài toán xuất phát từ kết quả quen thuộc: trên các cạnh góc $xOy$ lấy $A, B$ và $A', B'$ sao cho $AB = A'B'$ ($O$ nằm ngoài $AB, A'B'$), khi đó đoạn nối trung điểm $AA'$ và $BB'$ song song (hoặc trùng) với tia phân giác góc $xOy$. *(Tuyên dương các bạn có lời giải tốt ở Vĩnh Phúc, Nghệ An, Quảng Ngãi, Bình Định.)* — *NGUYỄN XUÂN BÌNH*

---

### Bài T3/409

*Cho $b$ là một số nguyên dương thỏa mãn hai điều kiện sau:*
*i) $b$ là tổng của ba số chính phương;*
*ii) $b$ có một ước nguyên dương dạng $a = 3k^2 + 3k + 1 \; (k \in \mathbb{N})$.*
*Chứng minh rằng $b^n$ luôn biểu diễn được dưới dạng tổng của ba số chính phương với mỗi số $n$ nguyên dương.*

**Lời giải.** Ta có

$$a^2 = (3k^2 + 3k + 1)^2 = 9k^4 + 18k^3 + 15k^2 + 6k + 1 = (k^2 + k)^2 + (2k^2 + 3k + 1)^2 + (2k^2 + k)^2 = a_1^2 + a_2^2 + a_3^2$$

(với $a_1 = k^2 + k, \; a_2 = 2k^2 + 3k + 1, \; a_3 = 2k^2 + k$).

Từ điều kiện i) ta có $b = b_1^2 + b_2^2 + b_3^2 \; (b_1, b_2, b_3 \in \mathbb{N})$. Từ điều kiện ii) ta có $b = ta \; (t \in \mathbb{N}^*)$, do đó $b^2 = t^2a^2 = t^2(a_1^2 + a_2^2 + a_3^2)$.

- Với $n$ là số nguyên dương chẵn, $n = 2m + 2 \; (m \in \mathbb{N})$, ta có

$$b^n = (b^m)^2 \cdot b^2 = (b^m)^2 t^2 (a_1^2 + a_2^2 + a_3^2) = (b^m t a_1)^2 + (b^m t a_2)^2 + (b^m t a_3)^2.$$

- Với $n$ là số nguyên dương lẻ, $n = 2m + 1 \; (m \in \mathbb{N})$, ta có

$$b^n = (b^m)^2 \cdot b = (b^m)^2 (b_1^2 + b_2^2 + b_3^2) = (b^m b_1)^2 + (b^m b_2)^2 + (b^m b_3)^2.$$

Vậy với mỗi $n$ nguyên dương, $b^n$ luôn biểu diễn được dưới dạng tổng của ba số chính phương. $\blacksquare$

*Nhận xét.* Chú ý rằng với $k = 0$ thì $a = 1$ luôn là ước của mọi $b$, nên điều kiện ii) tự động thỏa mãn; hơn nữa với $n = 2m$ có thể viết ngay $b^{2m} = (b^m)^2 + 0^2 + 0^2$. *(Tuyên dương các bạn ở Phú Thọ, Thanh Hóa, Nghệ An.)* — *TRẦN HỮU NAM*

---

### Bài T4/409

*Cho $a, b, c$ là các số không âm, chứng minh rằng*

$$a + b + c \ge \frac{a - b}{b + 2} + \frac{b - c}{c + 2} + \frac{c - a}{a + 2}. \tag{1}$$

*Đẳng thức xảy ra khi nào?*

**Lời giải.**

*Cách 1 (Xét hiệu).*

$$A = (a + b + c) - \left(\frac{a - b}{b + 2} + \frac{b - c}{c + 2} + \frac{c - a}{a + 2}\right) = \left(a - \frac{a - b}{b + 2}\right) + \left(b - \frac{b - c}{c + 2}\right) + \left(c - \frac{c - a}{a + 2}\right)$$

$$= \frac{ab + a + b}{b + 2} + \frac{bc + b + c}{c + 2} + \frac{ca + c + a}{a + 2}.$$

Do $a, b, c \ge 0$ nên $A \ge 0$ và $A = 0 \Leftrightarrow a = b = c = 0$.

*Cách 2.* Đặt $a + 2 = x, \; b + 2 = y, \; c + 2 = z$ ($x, y, z \ge 2$). BĐT (1) trở thành

$$x + y + z - 6 \ge \frac{x - y}{y} + \frac{y - z}{z} + \frac{z - x}{x} \Leftrightarrow x + y + z \ge \frac{x}{y} + \frac{y}{z} + \frac{z}{x} + 3. \tag{2}$$

Vì $x, y, z \ge 2$ nên $x + y + z \ge 6$, suy ra

$$\frac{x}{y} + \frac{y}{z} + \frac{z}{x} + 3 \le \frac{x}{2} + \frac{y}{2} + \frac{z}{2} + 3 = \frac{x + y + z}{2} + 3 \le \frac{x + y + z}{2} + \frac{x + y + z}{2} = x + y + z.$$

Vậy BĐT (1) được chứng minh. Đẳng thức xảy ra khi và chỉ khi $x = y = z = 2 \Leftrightarrow a = b = c = 0$. $\blacksquare$

*Nhận xét.* Nhiều bạn đã giải tốt theo cả hai cách; lưu ý không được giả sử $a \ge b \ge c$ vì BĐT chỉ hoán vị vòng quanh chứ không đối xứng hoàn toàn. — *PHẠM THỊ BẠCH NGỌC*

---

### Bài T5/409

*Cho tam giác $ABC$ nội tiếp đường tròn $(O)$, $I$ là trung điểm của cạnh $BC$. Trên đoạn $IC$ lấy điểm $M$ bất kì ($M$ khác $C$ và $I$). $AM$ cắt đường tròn $(O)$ tại điểm thứ hai $D$. Trên đoạn $BD$ lấy điểm $E$ sao cho $\widehat{BME} = \widehat{MAI}$. Hai đường thẳng $EM$ và $DC$ cắt nhau tại $F$. Chứng minh rằng*

$$\frac{CF}{CD} = \frac{BE}{BD}.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/413/figures/09-bai-t5-409.svg' | relative_url }}" alt="Hình vẽ Bài T5/409">
  <figcaption>Bài T5/409</figcaption>
</figure>

**Lời giải.** Theo giả thiết, ta có $\widehat{A_1} = \widehat{M_1}$, suy ra

$$\widehat{BIA} = \widehat{A_1} + \widehat{M_2} = \widehat{M_1} + \widehat{M_2} = \widehat{AME} = \widehat{FMD}.$$

Kết hợp với $\widehat{B_2} = \widehat{D_2}$ (hai góc nội tiếp cùng chắn một cung), suy ra $\triangle ABI \sim \triangle FDM$ (g.g)

$$\Rightarrow \frac{AI}{FM} = \frac{BI}{DM}. \tag{1}$$

Tương tự, $\widehat{MED} = \widehat{M_1} + \widehat{B_1} = \widehat{A_1} + \widehat{A_2} = \widehat{IAC}$. Kết hợp với $\widehat{D_1} = \widehat{ICA}$, suy ra $\triangle MDE \sim \triangle ICA$ (g.g)

$$\Rightarrow \frac{AI}{EM} = \frac{CI}{DM}. \tag{2}$$

Vì $IB = IC$ nên từ (1) và (2) suy ra $EM = FM$.

Kẻ $EK \parallel CD$ cắt $BC$ tại $K$ thì dễ thấy $EK = CF$, theo định lí Thales, ta có

$$\frac{CF}{CD} = \frac{EK}{CD} = \frac{BE}{BD} \quad (\text{đpcm}). \quad \blacksquare$$

*Nhận xét.* Hai bạn Đỗ Nguyễn Hoàng Anh (Bà Rịa – Vũng Tàu) và Nguyễn Văn Cao (Vĩnh Phúc) đã tổng quát hóa bài toán khi thay giả thiết trung điểm $I$ bằng $\dfrac{IB}{IC} = m \; (m > 0)$, thu được $\dfrac{BE}{BD} = m \cdot \dfrac{CF}{CD}$. — *PHAN THỊ MINH NGUYỆT*

---

### Bài T6/409

*Giải phương trình*

$$\sqrt{\frac{x + 2}{2}} - 1 = \sqrt[3]{3(x - 3)^2} + \sqrt[3]{9(x - 3)}.$$

**Lời giải.** Điều kiện $x \ge -2$. Đặt $t = \sqrt[3]{9(x - 3)}$ thì ta có

$$x = \frac{t^3 + 27}{9}; \quad \sqrt{\frac{x + 2}{2}} = \sqrt{\frac{t^3 + 45}{18}}; \quad \sqrt[3]{3(x - 3)^2} = \frac{t^2}{3}.$$

Phương trình đã cho trở thành

$$\sqrt{\frac{t^3 + 45}{18}} - 1 = \frac{t^2}{3} + t \Leftrightarrow \sqrt{\frac{t^3 + 45}{2}} = t^2 + 3t + 3. \tag{1}$$

Ta có $t^2 + 3t + 3 = \left(t + \dfrac{3}{2}\right)^2 + \dfrac{3}{4} > 0$, nên phương trình (1) tương đương với

$$\frac{t^3 + 45}{2} = (t^2 + 3t + 3)^2 \Leftrightarrow 2t^4 + 11t^3 + 30t^2 + 36t - 27 = 0 \Leftrightarrow (2t - 1)(t + 3)(t^2 + 3t + 9) = 0$$

$$\Leftrightarrow t = \frac{1}{2} \quad \text{hoặc} \quad t = -3.$$

- Với $t = \dfrac{1}{2}$ thì $x = \dfrac{t^3 + 27}{9} = \dfrac{217}{72}$.
- Với $t = -3$ thì $x = \dfrac{t^3 + 27}{9} = 0$.

Các nghiệm trên thỏa mãn điều kiện của bài toán. Vậy phương trình đã cho có hai nghiệm $x = 0$; $x = \dfrac{217}{72}$. $\blacksquare$

— *NGUYỄN ANH DŨNG*

---

### Bài T7/409

*Xét các tam giác $ABC$ nội tiếp một đường tròn $(O)$ cho trước. Các trung tuyến xuất phát từ $A, B, C$ cắt đường tròn $(O)$ tương ứng tại $A_1, B_1, C_1$. Hỏi trong số những tam giác đó, tam giác nào làm cho biểu thức*

$$p = \frac{AA_1^2 + BB_1^2 + CC_1^2}{AB^2 + BC^2 + CA^2}$$

*có giá trị nhỏ nhất?*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/413/figures/09-bai-t7-409.svg' | relative_url }}" alt="Hình vẽ Bài T7/409">
  <figcaption>Bài T7/409</figcaption>
</figure>

**Lời giải.** Giả sử $A_0, B_0, C_0$ theo thứ tự là trung điểm các cạnh $BC, CA, AB$. Khi đó

$$AA_0 \cdot A_1A_0 = A_0B \cdot A_0C = \frac{BC^2}{4}.$$

Từ công thức tính độ dài đường trung tuyến trong tam giác, ta có

$$AB^2 + AC^2 = 2AA_0^2 + \frac{BC^2}{2} = 2AA_0 \cdot AA_1.$$

Tương tự ta cũng có $BC^2 + BA^2 = 2BB_1 \cdot BB_0$; $CA^2 + CB^2 = 2CC_1 \cdot CC_0$.

Từ đó, theo bất đẳng thức Bunyakovsky

$$AB^2 + BC^2 + CA^2 = AA_0 \cdot AA_1 + BB_0 \cdot BB_1 + CC_0 \cdot CC_1 \le \sqrt{(AA_1^2 + BB_1^2 + CC_1^2)(AA_0^2 + BB_0^2 + CC_0^2)}.$$

Suy ra

$$(AB^2 + BC^2 + CA^2)^2 \le \frac{3}{4}(AB^2 + BC^2 + CA^2)(AA_1^2 + BB_1^2 + CC_1^2).$$

Do đó $p \ge \dfrac{4}{3}$. Đẳng thức xảy ra khi và chỉ khi tam giác $ABC$ đều.

Tóm lại, với tam giác $ABC$ đều thì biểu thức $p$ có giá trị nhỏ nhất là $\dfrac{4}{3}$. $\blacksquare$

*Nhận xét.* Một số bạn dùng phương tích kết hợp công thức Leibnitz $AB^2 + BC^2 + CA^2 = 9(R^2 - OG^2)$ cũng đi đến kết quả trên. — *HỒ QUANG VINH*

---

### Bài T8/409

*Cho tam giác $ABC$, chứng minh rằng*

$$\frac{\sin A \sin B}{\sin^2 \dfrac{C}{2}} + \frac{\sin B \sin C}{\sin^2 \dfrac{A}{2}} + \frac{\sin C \sin A}{\sin^2 \dfrac{B}{2}} \ge 9.$$

**Lời giải.** *(Theo đa số các bạn).* Sử dụng định lí sin và định lí côsin trong tam giác ta có

$$\frac{\sin A \sin B}{\sin^2 \dfrac{C}{2}} = \frac{4\sin A \sin B \cos^2 \dfrac{C}{2}}{\sin^2 C} = \frac{2ab\left(1 + \dfrac{a^2 + b^2 - c^2}{2ab}\right)}{c^2} = \left(\frac{a + b}{c}\right)^2 - 1.$$

Tương tự ta có $\dfrac{\sin B \sin C}{\sin^2 \frac{A}{2}} = \left(\dfrac{b + c}{a}\right)^2 - 1$; $\dfrac{\sin C \sin A}{\sin^2 \frac{B}{2}} = \left(\dfrac{c + a}{b}\right)^2 - 1$.

Vậy BĐT cần chứng minh tương đương với

$$T = \left(\frac{a + b}{c}\right)^2 + \left(\frac{b + c}{a}\right)^2 + \left(\frac{c + a}{b}\right)^2 \ge 12.$$

Áp dụng BĐT Cauchy cho các số dương ta có

$$T \ge 4\left(\frac{ab}{c^2} + \frac{bc}{a^2} + \frac{ca}{b^2}\right) \ge 4 \cdot 3\sqrt[3]{\frac{ab}{c^2} \cdot \frac{bc}{a^2} \cdot \frac{ca}{b^2}} = 12.$$

Đẳng thức xảy ra khi và chỉ khi $a = b = c$ hay $ABC$ là tam giác đều. $\blacksquare$

— *NGUYỄN THANH HỒNG*

---

### Bài T9/409

*Cho tam giác $ABC$ có các điểm $A', B', C'$ thứ tự thuộc các cạnh $BC, CA, AB$ sao cho $\dfrac{A'B}{A'C} = \dfrac{B'C}{B'A} = \dfrac{C'A}{C'B}$. Gọi $D$ là giao điểm của $AA'$ và $BB'$, $E$ là giao điểm của $BB'$ và $CC'$, $F$ là giao điểm của $CC'$ và $AA'$. Các đường thẳng qua điểm $O$ nằm trong tam giác và song song với $AA', BB', CC'$ tương ứng cắt $BC, CA, AB$ tại $A_1, B_1, C_1$. Chứng minh rằng với điểm $M$ bất kì, ta có*

$$AD(MA_1 - OA_1) + BE(MB_1 - OB_1) + CF(MC_1 - OC_1) \ge 0.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/413/figures/09-bai-t9-409.svg' | relative_url }}" alt="Hình vẽ Bài T9/409">
  <figcaption>Bài T9/409</figcaption>
</figure>

**Lời giải.** Dễ thấy $\overrightarrow{AD}, \overrightarrow{BE}, \overrightarrow{CF}$ theo thứ tự cùng hướng với $\overrightarrow{OA_1}, \overrightarrow{OB_1}, \overrightarrow{OC_1} \quad (1)$.

Đặt $\dfrac{A'B}{A'C} = \dfrac{B'C}{B'A} = \dfrac{C'A}{C'B} = k$. Khi đó, ta có $\dfrac{A'B}{BC} = \dfrac{B'C}{CA} = \dfrac{C'A}{AB} = \dfrac{k}{k + 1}$.

Áp dụng định lí Menelaus cho tam giác $AA'C$ và cát tuyến $BDB'$, ta có

$$\frac{DA}{DA'} \cdot \frac{BA'}{BC} \cdot \frac{B'C}{B'A} = 1.$$

Từ các đẳng thức trên, sau một vài biến đổi đại số đơn giản ta được $\dfrac{DA}{AA'} = \dfrac{k + 1}{k^2 + k + 1}$. Tương tự $\dfrac{BE}{BB'} = \dfrac{CF}{CC'} = \dfrac{k + 1}{k^2 + k + 1}$.

Vậy

$$\overrightarrow{AD} + \overrightarrow{BE} + \overrightarrow{CF} = \frac{k + 1}{k^2 + k + 1}\left(\overrightarrow{AA'} + \overrightarrow{BB'} + \overrightarrow{CC'}\right) = \frac{k + 1}{k^2 + k + 1}\left(\overrightarrow{BA'} + \overrightarrow{CB'} + \overrightarrow{AC'}\right) = \frac{k(k + 1)}{k^2 + k + 1}\left(\overrightarrow{BC} + \overrightarrow{CA} + \overrightarrow{AB}\right) = \vec{0}. \tag{2}$$

Tóm lại, với mọi điểm $M$ ta có

$$AD(MA_1 - OA_1) + BE(MB_1 - OB_1) + CF(MC_1 - OC_1)$$
$$\ge \overrightarrow{AD}\cdot\overrightarrow{MA_1} + \overrightarrow{BE}\cdot\overrightarrow{MB_1} + \overrightarrow{CF}\cdot\overrightarrow{MC_1} - AD\cdot OA_1 - BE\cdot OB_1 - CF\cdot OC_1$$
$$= \overrightarrow{AD}\cdot(\overrightarrow{MA_1} - \overrightarrow{OA_1}) + \overrightarrow{BE}\cdot(\overrightarrow{MB_1} - \overrightarrow{OB_1}) + \overrightarrow{CF}\cdot(\overrightarrow{MC_1} - \overrightarrow{OC_1}) \quad (\text{do (1)})$$
$$= (\overrightarrow{AD} + \overrightarrow{BE} + \overrightarrow{CF})\cdot\overrightarrow{MO} = 0 \quad (\text{theo (2)}).$$

Đẳng thức xảy ra khi và chỉ khi $\overrightarrow{MA_1}, \overrightarrow{MB_1}, \overrightarrow{MC_1}$ theo thứ tự cùng hướng với $\overrightarrow{AD}, \overrightarrow{BE}, \overrightarrow{CF}$, tức là $M$ trùng $O$. $\blacksquare$

— *NGUYỄN MINH HÀ*

---

### Bài T10/409

*Cho $P = (n + 1)^7 - n^7 - 1 \; (n \in \mathbb{N})$. Chứng minh rằng có vô hạn số tự nhiên $n$ để $P$ là một số chính phương.*

**Lời giải.** *(Theo bạn Phan Đức Minh, 12A15, THPT Thái Phiên, Hải Phòng).*

Ta có $P = (n + 1)^7 - n^7 - 1 = 7n(n + 1)(n^2 + n + 1)^2$.

Thành thử ta chỉ cần chỉ ra có vô hạn số tự nhiên $n$ để $7n(n + 1)$ là số chính phương hay để $n(n + 1) = 7y^2 \; (y \in \mathbb{N}^*)$.

Ta có $n(n + 1) = 7y^2 \Leftrightarrow (2n + 1)^2 - 28y^2 = 1 \quad (1)$.

Đặt $x = 2n + 1$ ta được $x^2 - 28y^2 = 1 \quad (2)$.

Ta đã biết phương trình (2) (gọi là *phương trình Pell*) có vô số nghiệm nguyên dương. Ngược lại, nếu $(x; y)$ là nghiệm của PT (2) thì $x$ lẻ, do đó $n = \dfrac{x - 1}{2}$ thỏa mãn (1). Do đó với mỗi nghiệm nguyên dương của (2) thì ứng với một giá trị $n = \dfrac{x - 1}{2}$ để $n(n + 1) = 7y^2 \Leftrightarrow P$ là số chính phương. Vậy bài toán được giải xong. $\blacksquare$

*Nhận xét.* Bạn Minh còn có thêm nhận xét: tất cả các số tự nhiên $n$ cần tìm là các số hạng của dãy $n_1 = 0, \; n_2 = 63, \; n_{k+1} = 254n_k - n_{k-1} + 126 \; (k \ge 2)$. — *ĐẶNG HÙNG THẮNG*

---

### Bài T11/409

*Tìm tất cả các hàm số $f : \mathbb{R} \to \mathbb{R}$ liên tục trên $\mathbb{R}$ và thỏa mãn điều kiện*

$$f(xy) + f(x + y) = f(xy + x) + f(y), \quad \forall x, y \in \mathbb{R}. \tag{1}$$

**Lời giải.** *(Theo đa số các bạn).* Viết lại PT (1) dưới dạng

$$f(xy + x) - f(xy) = f(x + y) - f(y), \quad \forall x, y \in \mathbb{R}. \tag{2}$$

Trong (2) thay $y$ bởi $xy$, ta thu được $f(x^2y + x) - f(x^2y) = f(x + xy) - f(xy) \quad (3)$. Từ (2) và (3) suy ra

$$f(x^2y + x) - f(x^2y) = f(x + y) - f(y), \quad \forall x, y \in \mathbb{R}. \tag{4}$$

Bằng phương pháp quy nạp, ta chứng minh được với mọi $n \in \mathbb{Z}$, có

$$f(x^n y + x) - f(x^n y) = f(x + y) - f(y), \quad \forall x, y \in \mathbb{R}. \tag{6}$$

- Xét $x \in (-1; 1) \setminus \{0\}$. Từ giả thiết $f$ liên tục trên $\mathbb{R}$, cho $n \to +\infty$ trong (6) ta thu được

$$f(x + y) - f(y) = \lim_{n \to +\infty}\bigl(f(x^n y + x) - f(x^n y)\bigr) = f(x) - f(0) \Rightarrow f(x + y) = f(x) + f(y) - f(0). \tag{7}$$

- Khi $x \in \mathbb{R} \setminus [-1; 1]$, cho $n \to -\infty$ trong (6), tương tự ta cũng thu được $f(x + y) = f(x) + f(y) - f(0) \quad (8)$.

Từ (7) và (8), ta có $f(x + y) = f(x) + f(y) - f(0), \; \forall y \in \mathbb{R}, \; x \in \mathbb{R} \setminus \{0; \pm 1\} \quad (9)$.

Nhờ tính liên tục của $f$, chuyển qua giới hạn khi $x \to \pm 1$ và kiểm tra $x = 0$ suy ra $f(x + y) = f(x) + f(y) - f(0), \; \forall x, y \in \mathbb{R} \quad (12)$.

Đặt $g(x) = f(x) - f(0)$ thì $g$ liên tục trên $\mathbb{R}$ và thỏa mãn phương trình hàm Cauchy $g(x + y) = g(x) + g(y), \; \forall x, y \in \mathbb{R}$, nên $g(x) = ax$, suy ra $f(x) = ax + b$. Thử lại thấy $f(x) = ax + b$ thỏa mãn (1) với mọi $a, b \in \mathbb{R}$. $\blacksquare$

— *NGUYỄN VĂN MẬU*

---

### Bài T12/409

*Cho hàm số $f : \mathbb{R} \to \mathbb{R}$ thỏa mãn các điều kiện sau:*
*(i) $f(1) = 2011$;*
*(ii) $f(x + 1) f(x) = (f(x))^2 + f(x) - 1, \; \forall x \in \mathbb{R}$.*
*Đặt $S_1 = \sum_{i=1}^n \dfrac{1}{f(i) - 1}, \; S_2 = \sum_{i=1}^n \dfrac{1}{f(i) + 1}$. Tìm $\lim_{n \to +\infty} (S_1 + S_2)$.*

**Lời giải.** Kí hiệu $a_n = f(n), \; n \in \mathbb{N}^*$. Từ điều kiện bài toán có $a_1 = 2011$, $a_{n+1} a_n = a_n^2 + a_n - 1$, suy ra $a_{n+1} = a_n + 1 - \dfrac{1}{a_n}$.

Bằng quy nạp theo $n$, ta thấy ngay $2011 = a_1 < a_2 < a_3 < \dots$ và $a_n \le 2010 + n, \; \forall n \ge 1$. Chú ý $\lim_{n \to +\infty} a_n = +\infty$ vì PT giới hạn $a = a + 1 - \dfrac{1}{a}$ không có nghiệm thực thuộc $(2011; +\infty)$.

- Ta có $a_i - 1 \le 2009 + i, \; \forall i \ge 1$, do đó $S_1 = \sum_{i=1}^n \dfrac{1}{a_i - 1} \ge \sum_{i=1}^n \dfrac{1}{2009 + i} \to +\infty$ khi $n \to +\infty$. Tương tự $S_2 \to +\infty$ khi $n \to +\infty$. Vậy $\lim_{n \to +\infty}(S_1 + S_2) = +\infty$.

- Kết quả sẽ hay hơn nếu ta xét $\lim_{n \to +\infty}(S_1 - S_2)$. Thật vậy, từ $a_{i+1} - 1 = \dfrac{a_i^2 - 1}{a_i}$ suy ra $\dfrac{1}{a_{i+1} - 1} = \dfrac{a_i}{a_i^2 - 1} = \dfrac{1}{a_i - 1} - \dfrac{1}{a_i^2 - 1} \Rightarrow \dfrac{1}{a_i^2 - 1} = \dfrac{1}{a_i - 1} - \dfrac{1}{a_{i+1} - 1}$. Bởi vậy

$$S_1 - S_2 = 2\sum_{i=1}^n \frac{1}{a_i^2 - 1} = 2\left(\frac{1}{a_1 - 1} - \frac{1}{a_{n+1} - 1}\right) \Rightarrow \lim_{n \to +\infty}(S_1 - S_2) = \frac{2}{a_1 - 1} = \frac{2}{2010} = \frac{1}{1005}. \quad \blacksquare$$

— *NGUYỄN MINH ĐỨC*

---

### Bài L1/409

*Một vật nhỏ $A$ bắt đầu trượt từ đỉnh $B$ của một khối hình nêm $BHC$ có đáy $HC = 2{,}1\text{ m}$ và góc $\widehat{BCH} = \alpha$ (hình vẽ). Hệ số ma sát giữa vật và mặt $BC$ là $k = 0{,}14$. Tính giá trị của góc $\alpha$ ứng với thời gian đi xuống từ $B$ đến $C$ là nhỏ nhất. Hỏi thời gian ấy bằng bao nhiêu? Cho $g = 9{,}8\text{ m/s}^2$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/413/figures/09-bai-l1-409-a.svg' | relative_url }}" alt="Khối nêm BHC Bài L1/409">
  <figcaption>Bài L1/409 — Sơ đồ khối nêm</figcaption>
</figure>

**Lời giải.** Theo định luật II Newton ta có $\vec{P} + \vec{N} + \vec{F}_{\text{ms}} = m\vec{a} \quad (1)$, trong đó $\vec{P} = m\vec{g}$, $F_{\text{ms}} = kN$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/413/figures/09-bai-l1-409-b.svg' | relative_url }}" alt="Phân tích lực Bài L1/409">
  <figcaption>Bài L1/409 — Phân tích lực tác dụng lên vật</figcaption>
</figure>

Chiếu phương trình (1) theo phương vuông góc và song song với mặt phẳng nghiêng, ta được

$$mg\cos\alpha - N = 0 \quad (2), \qquad mg\sin\alpha - kN = ma \quad (3).$$

Suy ra $a = g(\sin\alpha - k\cos\alpha) \quad (4)$. Thời gian đi xuống của vật từ $B$ đến $C$ là

$$t = \sqrt{\frac{2\cdot BC}{a}} = \sqrt{\frac{2\cdot HC}{\cos\alpha \cdot g(\sin\alpha - k\cos\alpha)}} \tag{5}$$

với điều kiện $0 < \alpha < \dfrac{\pi}{2}$ và $\tan\alpha > k \quad (6)$.

Đặt $y = \cos\alpha(\sin\alpha - k\cos\alpha)$. Để $t$ nhỏ nhất thì $y$ lớn nhất. Khảo sát hàm $y$ theo $\alpha$ dưới điều kiện (6), ta tìm được $\alpha \approx 48{,}98^\circ$. Thay $\alpha \approx 48{,}98^\circ$ vào (5) ta có $t_{\min} \approx 0{,}993\text{ s}$. $\blacksquare$

— *NGUYỄN VĂN THUẬN*

---

### Bài L2/409

*Một sợi dây không khối lượng một đầu dây treo vào trần nhà, đầu còn lại buộc vào vật $m$. Phía dưới vật $m$ có nối với vật $2m$ thông qua một lò xo. Ban đầu hệ ở trạng thái cân bằng, độ biến dạng của lò xo khi đó là $3\text{ cm}$. Người ta đem đốt sợi dây.*
*a) Tìm gia tốc của các vật ngay khi vừa đốt dây.*
*b) Sau bao lâu lò xo lại trở về trạng thái ban đầu? Tìm vận tốc của các vật khi đó.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/413/figures/09-bai-l2-409.svg' | relative_url }}" alt="Hệ dây treo và lò xo Bài L2/409">
  <figcaption>Bài L2/409</figcaption>
</figure>

**Lời giải.**

a) Khi chưa đốt dây, lò xo giãn $\Delta l_0$. Điều kiện cân bằng với vật $2m$ là $k\Delta l_0 = 2mg$. Ngay sau khi đốt dây, vị trí các vật chưa thay đổi, gia tốc của các vật $2m$ và $m$ lần lượt bằng

$$a_2 = 0; \qquad a_1 = \frac{k\Delta l_0 + mg}{m} \quad \text{(chú ý bản in ghi } a_1 = \frac{k\Delta l_0}{m} = \frac{2mg}{m} = 2g\text{; theo lực tác dụng tổng hợp lên } m \text{ là } mg + k\Delta l_0 = 3mg \text{ thì } a_1 = 3g\text{)}.$$

*(Ghi chú biên tập: bản in THTT số 413 ghi $a_1 = \dfrac{k\Delta l_0}{m} = 2g$.)*

b) Sau khi đốt dây, khối tâm $G$ của hệ rơi tự do. Trong hệ quy chiếu gắn với $G$, các vật dao động điều hòa như những con lắc lò xo có đầu cố định tại $G$. Khi chiều dài lò xo là $l$, vật $m$ cách $G$ một khoảng $\dfrac{2l}{3}$, còn vật $2m$ cách $G$ một khoảng $\dfrac{l}{3}$. Độ cứng lò xo tương ứng của hai con lắc là

$$k_1 \cdot \frac{2l}{3} = k_2 \cdot \frac{l}{3} = k \cdot l \Rightarrow k_1 = \frac{3k}{2}; \quad k_2 = 3k.$$

Tần số góc của hai con lắc lần lượt là

$$\omega_1 = \sqrt{\frac{k_1}{m}} = \sqrt{\frac{3k}{2m}}; \qquad \omega_2 = \sqrt{\frac{k_2}{2m}} = \sqrt{\frac{3k}{2m}}.$$

Như vậy hai vật dao động cùng tần số góc và ngược pha nhau. Lò xo sẽ trở về trạng thái ban đầu lần đầu tiên sau $1$ chu kì dao động:

$$T = 2\pi\sqrt{\frac{m}{k_1}} = 2\pi\sqrt{\frac{2m}{3k}} = 2\pi\sqrt{\frac{\Delta l_0}{3g}} \approx 0{,}2\text{ s}.$$

Khi đó vận tốc của các vật đối với khối tâm $G$ bằng $0$, vận tốc của các vật đối với đất bằng vận tốc của khối tâm $G$: $v_1 = v_2 = gT = 2\text{ m/s}$. $\blacksquare$

— *NGUYỄN XUÂN QUANG*
