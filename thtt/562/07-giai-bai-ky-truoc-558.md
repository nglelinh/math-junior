---
layout: thtt_article
title: "Giải bài kỳ trước (T1/558 – T12/558, L1/558 – L2/558)"
slug: "07-giai-bai-ky-truoc-558"
section: "Giải bài kỳ trước"
author: "Nhiều tác giả"
issue: 562
month: 4
year: 2024
magazine_pages: "22–30"
lang: vi
permalink: /thtt/562/07-giai-bai-ky-truoc-558/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/562/photos/sec-giaibai.webp' | relative_url }}" alt="Chuyên mục Giải bài kỳ trước">
</figure>

### Bài T1/558

*Tìm các số nguyên $a, b, c$ sao cho $a - bc = 8$ và $ac + b = 6$.*

**Lời giải.**

**Cách 1.** Từ $a - bc = 8$ ta có: $a(a - bc) = 8a$ hay $a^2 - abc = 8a \quad (1)$.
Từ $ac + b = 6$ ta có: $b(ac + b) = 6b$ hay $b^2 + abc = 6b \quad (2)$.
Cộng theo từng vế của $(1)$ và $(2)$ được:
$$a^2 + b^2 = 8a + 6b \iff a^2 - 8a + 16 + b^2 - 6b + 9 = 25 \iff (a - 4)^2 + (b - 3)^2 = 25 \quad (3).$$
Số $25$ phân tích được thành tổng hai số chính phương là:
$$25 = 5^2 + 0^2 = 4^2 + 3^2 = (-5)^2 + 0^2 = (-4)^2 + (-3)^2 = (-4)^2 + 3^2 = 4^2 + (-3)^2 \quad (4).$$
Xét các số nguyên $a, b$ thỏa mãn $(3)$ và $(4)$. Với $a - 4 = 0$ hay $a = 4$ và $b - 3 = -5$ hay $b = -2$, tìm số nguyên $c$ thỏa mãn $a - bc = 8$ tức là $4 + 2c = 8$, và $ac + b = 6$ tức là $4c - 2 = 6$, ta được $c = 2$ và có nghiệm $(a, b, c) = (4; -2; 2)$.
Tương tự như thế ta tìm được $6$ nghiệm $(a, b, c)$ là:
$$(4; -2; 2),\; (8; 6; 0),\; (7; -1; 1),\; (1; 7; -1),\; (1; -1; 7),\; (-1; 3; -3).$$

**Cách 2.** Từ $a - bc = 8$ có $a = bc + 8$, thay vào $ac + b = 6$ được $(bc + 8)c + b = 6$, hay là $bc^2 + b = 6 - 8c$, hay $b(c^2 + 1) = 6 - 8c \quad (5)$.
Từ $ac + b = 6$ có $b = 6 - ac$, thay vào $a - bc = 8$ được $a - (6 - ac)c = 8$, hay là $ac^2 + a = 8 + 6c$, hay $a(c^2 + 1) = 8 + 6c \quad (6)$.
Nhân hai vế của $(5)$ với $3$ và nhân hai vế của $(6)$ với $4$ được:
$$3b(c^2 + 1) = 18 - 24c \quad \text{và} \quad 4a(c^2 + 1) = 32 + 24c.$$
Cộng theo từng vế của hai đẳng thức này được:
$$(4a + 3b)(c^2 + 1) = 50 \quad (7).$$
Số $50$ phân tích được thành tích hai số nguyên là:
$$50 = 1 \cdot 50 = 2 \cdot 25 = 5 \cdot 10 = (-1)(-50) = (-2)(-25) = (-5)(-10) \quad (8).$$
Xét các số nguyên $a, b, c$ thỏa mãn $(7)$ và $(8)$. Với $c^2 + 1 = 1$ hay $c = 0$ và $4a + 3b = 50$, đồng thời xét $a - bc = 8$ và $ac + b = 6$ thì có $a = 8$ và $b = 6$, ta được nghiệm $(a, b, c) = (8; 6; 0)$.
Tương tự như thế ta tìm được $6$ nghiệm $(a, b, c)$ là: $(8; 6; 0),\; (7; -1; 1),\; (4; -2; 2),\; (1; 7; -1),\; (1; -1; 7),\; (-1; 3; -3)$.

*Nhận xét (Nguyễn Việt Hải):* Một số bạn tìm được đẳng thức $(3)$ nhưng tính sai hoặc thiếu nghiệm, hoặc không chú ý trường hợp $a = 0$ hay $b = 0$. Tòa soạn ghi nhận các bạn học sinh có đáp số đúng đến từ Vĩnh Phúc, Nghệ An và Hà Tĩnh.

---

### Bài T2/558

*Cho tam giác nhọn $ABC$ ($AB < AC$) và $O$ là giao điểm của ba đường trung trực của ba cạnh. Kẻ $AH$ vuông góc với cạnh $BC$ tại $H$. Kẻ $BK$ vuông góc với tia $AO$ tại $K$. Gọi $M$ là trung điểm của cạnh $BC$. Chứng minh $MH = MK$.*

**Lời giải.** Kéo dài tia $CO$ và ký hiệu như hình vẽ.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/562/figures/fig-07-t2.svg' | relative_url }}" alt="Hình vẽ giải Bài T2/558">
</figure>

Trước hết xin nêu hai bổ đề quen thuộc sau (bạn đọc tự chứng minh):
- Nếu tam giác $ABC$ vuông tại $A$ và $M$ là trung điểm của cạnh huyền $BC$ thì $AM = \dfrac{BC}{2}$.
- Nếu tam giác $ABC$ có $M, N$ lần lượt là trung điểm của các cạnh $AB$ và $AC$ thì $MN \parallel BC$.

Trở lại với bài toán đã cho. Do $AB < AC$ nên $\widehat{ACB} < \widehat{ABC}$.
Gọi $N$ là trung điểm của cạnh $AB$, theo các bổ đề trên ta có: $MN \parallel AC,\; HN = KN \left(= \dfrac{1}{2}AB\right)$.
Vì $O$ là giao điểm của ba đường trung trực của ba cạnh tam giác $ABC$ nên $OA = OB = OC$. Do đó các tam giác $OAC, OBC$ cân tại $O$. Theo tính chất góc ngoài ở đỉnh tam giác cân ta có:
$$\widehat{O_1} = 2\widehat{OCA},\quad \widehat{O_2} = 2\widehat{OCB} \Rightarrow \widehat{AOB} = 2\widehat{ACB}.$$
Vì tam giác $OAB$ cũng cân tại $O$ nên:
$$2\widehat{OAB} = 180^\circ - \widehat{AOB} = 180^\circ - 2\widehat{ACB}.$$
Ta cũng có:
$$\widehat{KNH} = \widehat{KNB} - \widehat{HNB} = 2\widehat{OAB} - 2\widehat{HAB} = 180^\circ - 2\widehat{ACB} - 2(90^\circ - \widehat{ABC}) = 2(\widehat{ABC} - \widehat{ACB}) \quad (1).$$
Sử dụng $MN \parallel AC$ và tam giác $NBH$ cân tại $N$, ta có:
$$\widehat{HNM} = \widehat{BNM} - \widehat{BNH} = \widehat{BAC} - (180^\circ - 2\widehat{ABC}) = \widehat{BAC} - (\widehat{BAC} + \widehat{ABC} + \widehat{ACB} - 2\widehat{ABC}) = \widehat{ABC} - \widehat{ACB} \quad (2).$$
Từ $(1)$ và $(2)$ suy ra $\widehat{KNM} = \widehat{HNM}$, dẫn đến $\triangle KNM = \triangle HNM$ (c.g.c), suy ra $MH = MK$.

*Nhận xét (Như Hoàng):* Bài toán không khó nhưng cần một số kết quả bổ trợ. Rất tiếc là Tòa soạn không nhận được lời giải nào của bài này.

---

### Bài T3/558

*Tìm tất cả các cặp số nguyên dương $(x, y)$ thỏa mãn $x^3 + 2x^2 - 7x - 221 = 5^y$.*

**Lời giải.** Ta có:
$$x^3 + 2x^2 - 7x - 221 = 5^y \Leftrightarrow x^3 + 2x^2 - 7x + 4 = 5^y + 225 \Leftrightarrow (x - 1)^2(x + 4) = 5^y + 225.$$
Vì $5^y + 225$ là số nguyên dương chia hết cho $5$ nên $(x - 1)^2(x + 4)$ là số nguyên chia hết cho $5$. Lại có $(x + 4) - (x - 1) = 5$ nên $x + 4$ và $x - 1$ là các số nguyên dương cùng chia hết cho $5$, suy ra $(x - 1)^2(x + 4) = 5^y + 225 \;\vdots\; 5^3$.

Dễ thấy $y = 1$ không thỏa mãn vì $5^1 + 225$ không chia hết cho $5^3$. Do đó $y \ge 2$. Ta được:
$$5^y + 225 = 25(5^{y-2} + 9) \;\vdots\; 5^3 \Rightarrow 5^{y-2} + 9 \;\vdots\; 5 \Rightarrow y - 2 = 0 \text{ hay } y = 2$$
(nếu $y \ge 3$ thì $5^{y-2} + 9$ không chia hết cho $5$).
Thay $y = 2$ vào giả thiết, ta được:
$$x^3 + 2x^2 - 7x - 221 = 25 \Leftrightarrow x^2(x - 6) + 8x(x - 6) + 41(x - 6) = 0 \Leftrightarrow (x - 6)(x^2 + 8x + 41) = 0 \Leftrightarrow x = 6$$
(vì $x^2 + 8x + 41 = (x + 4)^2 + 25 > 0$).
Vậy chỉ có duy nhất cặp số nguyên dương $(x, y) = (6, 2)$ thỏa mãn bài toán.

*Nhận xét (Nguyễn Anh Dũng):*
1. Điều then chốt của lời giải này là phân tích giả thiết thành $(x - 1)^2(x + 4) = 5^y + 225$ và suy luận để được $y = 2$.
2. Cũng có thể biến đổi $(x - 1)^3 + 5(x - 1)^2 = 5^y + 225$, suy ra $x - 1 \;\vdots\; 5$, từ đó suy ra $y = 2$.
Tòa soạn ghi nhận các bài giải tốt từ học sinh các tỉnh/thành: Nghệ An, Hà Tĩnh, TP. Hồ Chí Minh, Hà Nội, Hải Phòng và Hưng Yên.

---

### Bài T4/558

*Cho tam giác $ABC$ có đường cao $AH$ ($H$ thuộc cạnh $BC$). Gọi $M$ là trung điểm cạnh $BC$ ($M \neq H$). Biết $\widehat{BAH} = \widehat{CAM} = 40^\circ$. Tính số đo góc $\widehat{MAH}$.*

**Lời giải.**

- **TH1:** $H$ nằm giữa $B$ và $M$ (hình vẽ).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/562/figures/fig-07-t4.svg' | relative_url }}" alt="Hình vẽ giải Bài T4/558">
</figure>

Gọi $E$ là trung điểm của cạnh $AB$. Khi đó theo tính chất đường trung bình ta có:
$$\widehat{EMA} = \widehat{MAC} = 40^\circ = \widehat{HAB} = \widehat{EHA}.$$
Do đó $\widehat{EHA} = \widehat{EMA}$, suy ra tứ giác $AEMH$ nội tiếp.
Ta có: $\widehat{EHB} = \widehat{EAM} = \widehat{EAH} + \widehat{HAM} \quad (1)$.
Lại có: $\widehat{EHB} = \widehat{EBH} = 90^\circ - \widehat{BAH} = 50^\circ \quad (2)$.
Từ $(1)$ và $(2)$ suy ra: $\widehat{MAH} = \widehat{EHB} - \widehat{BAH} = 10^\circ$.

- **TH2:** $M$ nằm giữa $H$ và $B$ (bạn đọc tự vẽ hình). Ta có $\widehat{AEH} = \widehat{AMH}$. Mà $\widehat{AMH} < 90^\circ$, trong khi $\widehat{AEH} = 100^\circ > 90^\circ$, vô lý.

Như vậy $\widehat{MAH} = 10^\circ$.

*Nhận xét (Nguyễn Thanh Hồng):* Tất cả các bạn tham gia đều cho lời giải đúng, tuy nhiên đều chưa loại trường hợp $M$ nằm giữa $H$ và $B$, dẫn đến lời giải thiếu chặt chẽ, phụ thuộc hình vẽ. Các bạn có lời giải tốt đến từ Nghệ An, Hải Phòng và TP. Hồ Chí Minh.

---

### Bài T5/558

*Giải phương trình $\sqrt{16 - x^2} + \sqrt[3]{19683 - x^3} = 31$.*

**Lời giải.** Điều kiện: $-4 \le x \le 4$.

**Cách 1.** Viết phương trình đã cho thành: $\sqrt{4^2 - x^2} + \sqrt[3]{27^3 - x^3} = 31 \quad (1)$.
Áp dụng bất đẳng thức giữa trung bình cộng và trung bình nhân, ta có:
$$\sqrt{(4^2 - x^2) \cdot 4^2} \le \frac{4^2 - x^2 + 4^2}{2} \Leftrightarrow \sqrt{4^2 - x^2} \le 4 - \frac{x^2}{8} \quad (2);$$
$$\sqrt[3]{(27^3 - x^3) \cdot 27^3 \cdot 27^3} \le \frac{27^3 - x^3 + 27^3 + 27^3}{3} \Leftrightarrow \sqrt[3]{27^3 - x^3} \le 27 - \frac{x^3}{3 \cdot 27^2} \quad (3).$$
Từ $(2)$ và $(3)$ suy ra:
$$\sqrt{4^2 - x^2} + \sqrt[3]{27^3 - x^3} \le 31 - x^2\left(\frac{1}{8} + \frac{x}{3 \cdot 27^2}\right).$$
Lại có $x \ge -4$ nên $-x^2\left(\dfrac{1}{8} + \dfrac{x}{3 \cdot 27^2}\right) \le 0$. Do đó:
$$\sqrt{4^2 - x^2} + \sqrt[3]{27^3 - x^3} \le 31 \quad (4).$$
Dấu "$=$" xảy ra khi tất cả các bất đẳng thức $(2), (3), (4)$ đều xảy ra dấu "$=$", tức là:
$$\begin{cases} 4^2 - x^2 = 4^2 \\ 27^3 - x^3 = 27^3 \\ x^2 = 0 \end{cases} \Leftrightarrow x = 0 \quad (\text{thỏa mãn điều kiện}).$$
Vậy phương trình có nghiệm duy nhất $x = 0$.

**Cách 2.** Viết phương trình đã cho về dạng:
$$\left(4 - \sqrt{16 - x^2}\right) + \left(27 - \sqrt[3]{27^3 - x^3}\right) = 0$$
$$\Leftrightarrow \frac{x^2}{4 + \sqrt{16 - x^2}} + \frac{x^3}{27^2 + 27\sqrt[3]{27^3 - x^3} + \sqrt[3]{(27^3 - x^3)^2}} = 0$$
$$\Leftrightarrow x^2\left(\frac{1}{4 + \sqrt{16 - x^2}} + \frac{x}{27^2 + 27\sqrt[3]{27^3 - x^3} + \sqrt[3]{(27^3 - x^3)^2}}\right) = 0 \quad (*).$$
Xảy ra hai trường hợp:
- Nếu $x = 0$ thì thỏa mãn $(*)$.
- Nếu $x \neq 0$ và $-4 < x < 4$ thì ta chia hai vế của $(*)$ cho $x^2$ và quy đồng mẫu thức biểu thức trong dấu ngoặc, ta sẽ nhận được phương trình:
$$\left(27^2 + 27\sqrt[3]{27^3 - x^3} + \sqrt[3]{(27^3 - x^3)^2}\right) + x\left(4 + \sqrt{16 - x^2}\right) = 0 \quad (**).$$
  - Với $0 < x < 4$ thì $\text{VT}(**)$ luôn dương.
  - Với $-4 < x < 0$ thì đặt $y = -x$ ($0 < y < 4$), khi đó $x^2 = y^2$, $(**)$ trở thành:
$$\left(27^2 + 27\sqrt[3]{27^3 + y^3} + \sqrt[3]{(27^3 + y^3)^2}\right) - y\left(4 + \sqrt{16 - y^2}\right) = 0 \quad (***).$$
Ta có $y\left(\sqrt{16 - y^2} + 4\right) < 4(\sqrt{16} + 4) = 32 < 27^2$ và $27\sqrt[3]{27^3 + y^3} + \sqrt[3]{(27^3 + y^3)^2} > 0$ nên $\text{VT}(***) > 0$. Phương trình $(***)$ vô nghiệm.

Vậy PT đã cho có nghiệm duy nhất $x = 0$.

*Nhận xét (Phạm Thị Bạch Ngọc):* Đa số các bạn tham gia giải đều cho kết quả đúng với hai cách trên. Tòa soạn tuyên dương các bạn có lập luận chặt chẽ, ngắn gọn từ Hà Nội, Phú Thọ, Nghệ An, Sóc Trăng và TP. Hồ Chí Minh.

---

### Bài T6/558

*Giả sử $P(x)$ và $Q(x)$ là các đa thức với hệ số nguyên sao cho $a$ và $a + 2023$ đều là nghiệm của $P(x)$ ($a$ là số nguyên). Biết rằng $Q(2022) = 2024$, chứng minh không tồn tại số nguyên $b$ sao cho $Q(P(b)) = 1$.*

**Lời giải.** Từ giả thiết suy ra:
$$P(x) = (x - a)(x - a - 2023)R(x)$$
với $R(x)$ là đa thức với hệ số nguyên. Giả sử rằng tồn tại số nguyên $b$ sao cho $Q(P(b)) = 1$. Khi đó:
$$Q(x) = (x - P(b)) \cdot S(x) + 1$$
với $S(x)$ là đa thức với hệ số nguyên. Do đó:
$$Q(2022) = (2022 - P(b)) \cdot S(2022) + 1 = 2024 \quad (*).$$
Để ý rằng $P(b) = (b - a)(b - a - 2023)R(b)$ và từ $b - a$ và $b - a - 2023$ là hai số nguyên khác tính chẵn lẻ nên $P(b)$ là số chẵn. Do đó $(2022 - P(b)) \cdot S(2022) + 1$ là số lẻ, điều này mâu thuẫn với $(*)$. Vậy không tồn tại số nguyên $b$ để $Q(P(b)) = 1$.

*Nhận xét (Trần Hữu Nam):* Bài toán không khó, hầu hết các bạn tham gia đều có lời giải tương tự. Các bạn có lời giải ngắn gọn, chặt chẽ đến từ Vĩnh Phúc, Hà Tĩnh, Hải Phòng, Nam Định và Nghệ An.

---

### Bài T7/558

*Giải phương trình $4x^3 = \sqrt[3]{8x^3 + \dfrac{72}{x} + \dfrac{54}{x^3}}$.*

**Lời giải.** Điều kiện xác định: $x \neq 0$. Phương trình đã cho tương đương với $(4x^3)^3 = 8x^3 + \dfrac{72}{x} + \dfrac{54}{x^3}$.
Quy đồng ta được: $(4x^4)^3 = 8x^6 + 72x^2 + 54$.
Viết lại phương trình trên dưới dạng:
$$(4x^4)^3 = (2x^2)^3 + 36x^4 + 54x^2 + 27 + (27 + 18x^2 - 36x^4)$$
hay
$$(4x^4)^3 = (2x^2 + 3)^3 - 9(4x^4 - 2x^2 - 3).$$
Như vậy nếu đặt $a = 4x^4,\; b = 2x^2 + 3$ thì phương trình trên trở thành:
$$a^3 = b^3 - 9(a - b) \Leftrightarrow (a - b)(a^2 + ab + b^2 + 9) = 0.$$
Vì $a^2 + ab + b^2 + 9 = \left(a + \dfrac{b}{2}\right)^2 + \dfrac{3}{4}b^2 + 9 > 0$ nên phương trình trên tương đương với phương trình $a - b = 0$, tức là $4x^4 - 2x^2 - 3 = 0$.
Coi phương trình trên là phương trình bậc hai ẩn $x^2$, giải tìm được $x^2 = \dfrac{1 + \sqrt{13}}{4}$. Từ đó, phương trình đã cho có hai nghiệm phân biệt
$$x = \pm\frac{\sqrt{1 + \sqrt{13}}}{2}$$
(chú ý các nghiệm này đều thỏa mãn điều kiện xác định).

*Nhận xét (Nguyễn Tiến Lâm):* Đa số bạn gửi bài đưa về phương trình bậc 12 rồi phân tích nhân tử nhờ công cụ. Tuyên dương bạn Võ Hải Yến (THPT chuyên Nguyễn Quang Diêu, Đồng Tháp) đưa ra lời giải tự nhiên như trên.

---

### Bài T8/558

*Cho tam giác $ABC$ nội tiếp đường tròn tâm $O$ bán kính $R$. Các đường phân giác trong $AA_1, BB_1, CC_1$ của tam giác $ABC$ lần lượt cắt lại đường tròn tâm $O$ tại $A_2, B_2, C_2$. Chứng minh rằng*
$$A_1A_2 + B_1B_2 + C_1C_2 \ge \frac{3R}{2}.$$

**Lời giải.** Đặt $BC = a,\; CA = b,\; AB = c$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/562/figures/fig-07-t8.svg' | relative_url }}" alt="Hình vẽ giải Bài T8/558">
</figure>

Theo tính chất đường phân giác trong tam giác ta có:
$$\frac{BA_1}{BA} = \frac{CA_1}{CA} = \frac{BA_1 + CA_1}{BA + CA} = \frac{BC}{BA + CA} = \frac{a}{b + c}.$$
Từ đó suy ra $BA_1 = \dfrac{ac}{b + c}$ và $CA_1 = \dfrac{ab}{b + c}$.
Sử dụng công thức đường phân giác trong đối với tam giác $ABC$: $AA_1 = \dfrac{2bc\cos\frac{A}{2}}{b + c}$ và kết quả $AA_1 \cdot A_1A_2 = BA_1 \cdot CA_1$, ta thấy:
$$A_1A_2 = \frac{BA_1 \cdot CA_1}{AA_1} = \frac{a^2bc}{(b + c)^2} \cdot \frac{b + c}{2bc\cos\frac{A}{2}} = \frac{a^2}{2(b + c)\cos\frac{A}{2}}.$$
Hoàn toàn tương tự ta cũng có:
$$B_1B_2 = \frac{b^2}{2(c + a)\cos\frac{B}{2}},\quad C_1C_2 = \frac{c^2}{2(a + b)\cos\frac{C}{2}}.$$
Mặt khác:
$$A_1A_2 = \frac{a^2}{2(b + c)\cos\frac{A}{2}} = \frac{16R^2\sin^2\frac{A}{2}\cos^2\frac{A}{2}}{8R\cos\frac{B - C}{2}\cos^2\frac{A}{2}} = \frac{2R\sin^2\frac{A}{2}}{\cos\frac{B - C}{2}} \ge 2R\sin^2\frac{A}{2}.$$
Tương tự: $B_1B_2 \ge 2R\sin^2\dfrac{B}{2},\; C_1C_2 \ge 2R\sin^2\dfrac{C}{2}$.
Từ đó ta được BĐT: $A_1A_2 + B_1B_2 + C_1C_2 \ge 2R\left(\sin^2\dfrac{A}{2} + \sin^2\dfrac{B}{2} + \sin^2\dfrac{C}{2}\right)$.
Vậy ta chỉ cần chứng minh
$$2R\left(\sin^2\frac{A}{2} + \sin^2\frac{B}{2} + \sin^2\frac{C}{2}\right) \ge \frac{3R}{2} \Leftrightarrow \sin^2\frac{A}{2} + \sin^2\frac{B}{2} + \sin^2\frac{C}{2} \ge \frac{3}{4} \Leftrightarrow \cos A + \cos B + \cos C \le \frac{3}{2}.$$
Bất đẳng thức này đúng. Thật vậy:
$$\begin{aligned}
\cos A + \cos B + \cos C &= 2\cos\frac{A + B}{2}\cos\frac{A - B}{2} + 1 - 2\sin^2\frac{C}{2} \\
&= 1 - 2\sin^2\frac{C}{2} + 2\sin\frac{C}{2}\cos\frac{A - B}{2} \\
&= \frac{3}{2} - 2\sin^2\frac{C}{2} + 2\sin\frac{C}{2}\cos\frac{A - B}{2} - \frac{1}{2}\cos^2\frac{A - B}{2} - \frac{1}{2}\sin^2\frac{A - B}{2} \\
&= \frac{3}{2} - 2\left(\sin^2\frac{C}{2} - \sin\frac{C}{2}\cos\frac{A - B}{2} + \frac{1}{4}\cos^2\frac{A - B}{2}\right) - \frac{1}{2}\sin^2\frac{A - B}{2} \\
&= \frac{3}{2} - 2\left(\sin\frac{C}{2} - \frac{1}{2}\cos\frac{A - B}{2}\right)^2 - \frac{1}{2}\sin^2\frac{A - B}{2} \le \frac{3}{2}.
\end{aligned}$$
Dễ thấy đẳng thức xảy ra khi tam giác $ABC$ đều.

*Nhận xét (Hồ Quang Vinh):* Các bài giải gửi về Tòa soạn đều đúng, nổi bật là các bạn từ Vĩnh Phúc, Nghệ An, Quảng Bình và Bà Rịa – Vũng Tàu.

---

### Bài T9/558

*Giải hệ phương trình:*
$$\text{(I)}\quad \begin{cases} \sqrt{2^{2^x}} = 2(y + 1) & (1) \\ 2^{2^y} = 2x & (2) \end{cases},\quad x, y \in \mathbb{R}.$$

**Lời giải** *(Của Phan Trần Ngọc Hải và nhiều bạn).* Giả sử $(x, y)$ là nghiệm của hệ (I). Với điều kiện $x > 0,\; y > -1$ ta có: $(1) \Leftrightarrow 2^{2^{x-1}} = 2y + 2 \quad (3)$.
Từ $(2)$ và $(3)$ suy ra: $2^{2^{x-1}} - 2^{2^y} = 2y + 2 - 2x$ hay $2^{2^{x-1}} + 2(x - 1) = 2^{2^y} + 2y \quad (4)$.
Xét hàm số $f(t) = 2^{2^t} + 2t$ với $t \in \mathbb{R}$. PT $(4)$ có thể viết lại thành $f(x - 1) = f(y) \quad (5)$.
Vì $f'(t) = (\ln 2)^2 2^t 2^{2^t} + 2 > 0,\; \forall t \in \mathbb{R}$ nên $f(t)$ tăng trên $\mathbb{R}$. Suy ra $(5) \Leftrightarrow x - 1 = y$.

Do đó $(2)$ trở thành: $2^{2^{x-1}} = 2x \quad (6)$. Xét hàm số $g(x) = 2^{2^{x-1}} - 2x$ với $x > 0$, ta có:
$$g'(x) = (\ln 2)^2 2^{x-1} 2^{2^{x-1}} - 2 \quad \text{với } x > 0.$$
Hơn nữa, với mọi $x > 0$ ta có:
$$g''(x) = (\ln 2)^3 2^{x-1} 2^{2^{x-1}}\left(1 + (\ln 2)2^{x-1}\right) > 0.$$
Vậy $g'(x)$ tăng trên $(0, +\infty)$. Ngoài ra, ta có:
$$g'(1) = 2\left((\ln 2)^2 - 1\right) < 0 \quad \text{và} \quad g'(2) = 2\left(4(\ln 2)^2 - 1\right) = 2\left((2\ln 2)^2 - 1\right) = 2\left((\ln 4)^2 - 1\right) > 0.$$
Xét các trường hợp sau:
1) $0 < x < 1$: $g'(x) < g'(1) < 0$. Vậy hàm số $g(x)$ giảm trên khoảng $(0; 1)$. PT $(6)$ vô nghiệm.
2) $x = 1$: $g(1) = 0$. Vậy $x = 1$ là nghiệm của $(6)$.
3) $1 < x < 2$: Ta có $g'(x)$ tăng trên $(1; 2)$; $g'(1) < 0$ và $g'(2) > 0$ nên $g'(x)$ có duy nhất một nghiệm $x_0 \in (1; 2)$. Vì $g'(1) < 0$ nên $g'(x) < 0$ trên $(1; x_0)$, hàm số $g(x)$ giảm trên $(1; x_0)$. Vì $g'(2) > 0$ nên $g'(x) > 0$ trên $(x_0; 2)$, hàm số $g(x)$ tăng trên $(x_0; 2)$. Chứng tỏ hàm số có một cực tiểu duy nhất là $x_0$ trên $(1; 2)$ và $\max_{x \in [1; 2]} g(x) = g(1) = g(2) = 0$. PT $(6)$ vô nghiệm trên khoảng $(1; 2)$.
4) $x = 2$: $g(2) = 0$. Vậy $x = 2$ là nghiệm của $(6)$.
5) $x > 2$: Vì $g'(x) > g'(2) > 0$ nên $g(x)$ tăng trên $(2; +\infty)$. Do đó $g(x) > g(2) = 0$. PT $(6)$ vô nghiệm trên khoảng $(2; +\infty)$.

Tóm lại, PT $(6)$ chỉ có hai nghiệm $x_1 = 1$ và $x_2 = 2$. Suy ra $y_1 = 0$ và $y_2 = 1$. Hệ (I) có hai nghiệm $(1; 0)$ và $(2; 1)$.

*Nhận xét (Tạ Duy Phượng):* Các bạn có lời giải tốt đến từ Đồng Tháp, Gia Lai, Nghệ An và Quảng Bình.

---

### Bài T10/558

*Tìm tất cả các số nguyên dương $n$ sao cho $\varphi(n) = 12$, ở đây ký hiệu $\varphi(n)$ là hàm Euler của $n$.*
*(Nhắc lại rằng hàm số Euler của một số nguyên dương $n$, ký hiệu là $\varphi(n)$, là số các số nguyên dương nhỏ hơn $n$ và nguyên tố cùng nhau với $n$. Ví dụ: $\varphi(9) = 6$ vì có $6$ số $1, 2, 4, 5, 7, 8$ nhỏ hơn $9$ và nguyên tố cùng nhau với $9$).*

**Lời giải** *(Dựa trên lời giải của bạn Bạch Thái Sơn, 11A2, THPT chuyên Vĩnh Phúc, Vĩnh Phúc).*
Dễ thấy $n > 1$. Với $n = 2^s$ thì $\varphi(n) = \varphi(2^s) = 2^{s-1} = 12$ không thỏa mãn.
Giả sử $n = 2^s p_1^{s_1} p_2^{s_2} \cdots p_k^{s_k}$ với $p_i$ ($1 \le i \le k$) là các số nguyên tố lẻ phân biệt. Khi đó:
$$\varphi(n) = \varphi(2^s)\varphi(p_1^{s_1})\varphi(p_2^{s_2})\cdots\varphi(p_k^{s_k}) = \varphi(2^s) p_1^{s_1-1} p_2^{s_2-1} \cdots p_k^{s_k-1}(p_1 - 1)(p_2 - 1)\cdots(p_k - 1).$$

- **a) Nếu $s \in \{0; 1\}$** thì $\varphi(2^s) = 1$, suy ra:
$$\varphi(n) = p_1^{s_1-1} p_2^{s_2-1} \cdots p_k^{s_k-1}(p_1 - 1)(p_2 - 1)\cdots(p_k - 1) = 12 \Rightarrow 1 \le k \le 2.$$
  - Với $k = 1$ thì $n = 2^s p_1^{s_1} \Rightarrow p_1^{s_1-1}(p_1 - 1) = 12$.
    - Nếu $s_1 = 1 \Rightarrow p_1 - 1 = 12 \Rightarrow p_1 = 13$. Với $s = 0$ thì $n = 13$, với $s = 1$ thì $n = 2 \cdot 13 = 26$.
    - Nếu $s_1 > 1$ thì $p_1 \mid 12 \Rightarrow p_1 = 3 \Rightarrow 3^{s_1-1} \cdot 2 = 12 \Rightarrow 3^{s_1-1} = 6$, không thỏa mãn.
  - Với $k = 2$ thì $n = 2^s p_1^{s_1} p_2^{s_2} \Rightarrow p_1^{s_1-1} p_2^{s_2-1}(p_1 - 1)(p_2 - 1) = 12 = 2 \cdot 6$.
    Giả sử $p_1 < p_2 \Rightarrow p_1 - 1 = 2,\; p_2 - 1 = 6 \Rightarrow p_1 = 3,\; p_2 = 7 \Rightarrow 3^{s_1-1} 7^{s_2-1} = 1 \Rightarrow s_1 = s_2 = 1$.
    Với $s = 0$ thì $n = 3 \cdot 7 = 21$; với $s = 1$ thì $n = 2 \cdot 3 \cdot 7 = 42$.

- **b) Nếu $s \ge 2$** ta có:
$$\varphi(n) = 2^{s-1} p_1^{s_1-1} p_2^{s_2-1} \cdots p_k^{s_k-1}(p_1 - 1)(p_2 - 1)\cdots(p_k - 1) = 12 \Rightarrow s - 1 + k \le 2 \Rightarrow s + k \le 3 \Rightarrow s = 2,\; k = 1 \Rightarrow n = 2^2 p_1^{s_1}.$$
Khi đó: $\varphi(n) = 2p_1^{s_1-1}(p_1 - 1) = 12 \Rightarrow p_1^{s_1-1}(p_1 - 1) = 6$.
  - Nếu $s_1 = 1 \Rightarrow p_1 = 7 \Rightarrow n = 2^2 \cdot 7 = 28$.
  - Nếu $s_1 > 1 \Rightarrow p_1 \mid 6 \Rightarrow p_1 = 3 \Rightarrow 3^{s_1-1} \cdot 2 = 6 \Rightarrow s_1 = 2 \Rightarrow n = 2^2 \cdot 3^2 = 36$.

*Đáp số:* $n \in \{13; 21; 26; 28; 36; 42\}$.

*Nhận xét (Đặng Hùng Thắng):* Ngoài bạn Sơn, các bạn có lời giải đúng đến từ Quảng Bình, Hà Tĩnh, Vĩnh Phúc và Nghệ An.

---

### Bài T11/558

*Tìm tất cả các hàm số $f: \mathbb{Z} \to \mathbb{Z}$ thỏa mãn*
$$f(2f(a) + f(b)) = 2a + b - 4 \quad (1),\quad \forall a, b \in \mathbb{Z}.$$

**Lời giải.** Giả sử hàm $f$ thỏa mãn $(1)$. Thay $b = 4$ vào $(1)$ ta thu được:
$$f(2f(a) + f(4)) = 2a,\quad \forall a \in \mathbb{Z} \quad (2).$$
Nhận xét rằng $f$ là đơn ánh. Thật vậy, nếu $f(a_1) = f(a_2)$ với $a_1, a_2 \in \mathbb{Z}$ thì theo $(2)$, ta có:
$$f(2f(a_1) + f(4)) = f(2f(a_2) + f(4)) \Leftrightarrow 2a_1 = 2a_2 \Leftrightarrow a_1 = a_2.$$
Để ý rằng $2a + b - 4 = 2(a - 1) + (b + 2) - 4$ nên theo $(1)$ thì:
$$f(2f(a - 1) + f(b + 2)) = 2a + b - 4,\quad \forall a, b \in \mathbb{Z}.$$
Kết hợp với $(1)$ và tính đơn ánh của $f$ suy ra:
$$f(2f(a) + f(b)) = f(2f(a - 1) + f(b + 2)),\quad \forall a, b \in \mathbb{Z}$$
$$\Leftrightarrow 2f(a) + f(b) = 2f(a - 1) + f(b + 2),\quad \forall a, b \in \mathbb{Z} \quad (3).$$
Thay $a = b + 2$ trong $(3)$, ta thu được:
$$2f(b + 2) + f(b) = 2f(b + 1) + f(b + 2) \Leftrightarrow f(b + 2) - f(b + 1) = f(b + 1) - f(b),\quad \forall b \in \mathbb{Z},$$
tức dãy số $x_n := f(n)$ là một cấp số cộng trên $\mathbb{Z}$ nên $f(n) = pn + q$ với $p, q \in \mathbb{Z}$ (do $f(0), f(1) \in \mathbb{Z}$). Thay $f(n) = pn + q$ vào $(1)$, ta thu được $An + B = 0,\; \forall n \in \mathbb{Z}$, tức $A = 0,\; B = 0$ hay
$$\left[\begin{array}{l} p = 1,\; q = -1 \\ p = -1,\; q = 2. \end{array}\right.$$
*Kết luận:* Tất cả các hàm số $f: \mathbb{Z} \to \mathbb{Z}$ thỏa mãn điều kiện $(1)$ là $f(x) = x - 1$ và $f(x) = -x + 2$.

*Nhận xét (Nguyễn Văn Mậu):* Các bạn có lời giải đúng đến từ Bình Định, Hà Tĩnh, Nghệ An, Quảng Bình và Vĩnh Phúc.

---

### Bài T12/558

*Cho tam giác $ABC$ có trực tâm $H$. $M, N$ lần lượt là trung điểm của $AC, AB$. Đường tròn ngoại tiếp tam giác $HMN$ cắt đường tròn ngoại tiếp tam giác $BHC$ tại $K$ khác $H$. $HK$ cắt $BC$ tại $J$. Giả sử đường tròn ngoại tiếp tam giác $BHN$ tiếp xúc với đường tròn ngoại tiếp tam giác $CHM$. Chứng minh rằng $JA = JK$.*

**Lời giải.** Ta cần có bốn bổ đề.

**Bổ đề 1.** *Cho hai đường tròn $(O_1)$ và $(O_2)$ cùng đi qua $T$. Các điểm $A, B$ thuộc $(O_1)$ và các điểm $C, D$ thuộc $(O_2)$. Khi đó $(O_1)$ và $(O_2)$ tiếp xúc với nhau tại $T$ khi và chỉ khi*
$$(BA, BT) + (CT, CD) \equiv (TA, TD) \pmod \pi.$$

**Bổ đề 2.** *Cho tứ giác $ABCD$ (có thể lõm) và điểm $M$ (có thể nằm ngoài tứ giác). Khi đó tồn tại điểm $N$ sao cho $M$ và $N$ là hai điểm liên hợp đẳng giác đối với $ABCD$ khi và chỉ khi*
$$(MA, MB) + (MC, MD) \equiv 0 \pmod \pi.$$
*(Phép chứng minh các bổ đề 1, 2 rất đơn giản, không trình bày ở đây.)*

**Bổ đề 3.** *Cho tam giác $ABC$ không vuông tại $A$ với trực tâm $H$, nội tiếp đường tròn $(O)$. Các điểm $P, Q$ theo thứ tự thuộc $AC, AB$ sao cho $(HP, HQ) \equiv (AB, AC)$. $J$ là giao điểm của $BC$ và $PQ$. Khi đó $O$ và $H$ là hai điểm liên hợp đẳng giác của các tam giác $JBQ$ và $JCP$.*

*Chứng minh.* Vì $HB, HC$ theo thứ tự vuông góc với $AC, AB$ và $(HP, HQ) \equiv (AB, AC)$ nên:
$$(HP, HQ) + (HB, HC) \equiv (AB, AC) + (AC, AB) \equiv 0 \pmod \pi.$$
Do đó, theo bổ đề 2, $H$ có điểm liên hợp đẳng giác đối với tứ giác (có thể lõm) $BCPQ$.
Dễ thấy $O, H$ là hai điểm liên hợp đẳng giác đối với các góc $(BC, BQ)$ và $(CB, CP)$.
Vậy $O, H$ là hai điểm liên hợp đẳng giác đối với tứ giác $BCPQ$. Do đó $O$ và $H$ là hai điểm liên hợp đẳng giác của các tam giác $JBQ$ và $JCP$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/562/figures/fig-07-t12-bd3.svg' | relative_url }}" alt="Hình vẽ Bổ đề 3 Bài T12/558">
  <figcaption>Hình vẽ Bổ đề 3</figcaption>
</figure>

**Bổ đề 4.** *Cho tam giác $ABC$ không vuông tại $A$, $(O)$ là đường tròn ngoại tiếp, $H$ là trực tâm. Các điểm $P, Q$ theo thứ tự thuộc $AC, AB$ sao cho $(HP, HQ) \equiv (AB, AC) \pmod \pi$. $L$ là điểm đối xứng của $H$ qua $PQ$. Khi đó $L$ thuộc $(O)$.*

*Chứng minh.* Gọi $(O')$ là ảnh đối xứng của $(O)$ qua $BC$; $J = PQ \cap BC$; $(J)$ là đường tròn tâm $J$ đi qua $H$ và $L$. Dễ thấy:
$$2(HB, HC) \equiv 2(AC, AB) \equiv (\overrightarrow{OC}, \overrightarrow{OB}) \equiv (\overrightarrow{OB}, \overrightarrow{O'C}) \pmod \pi.$$
Do đó $H$ thuộc $(O')$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/562/figures/fig-07-t12-bd4.svg' | relative_url }}" alt="Hình vẽ Bổ đề 4 Bài T12/558">
  <figcaption>Hình vẽ Bổ đề 4</figcaption>
</figure>

Gọi $K$ là giao điểm khác $H$ của $(O')$ và $(J)$. Theo bổ đề 3, $JO, JH$ là hai đường liên hợp đẳng giác của góc $(JC, JP)$.
Từ đó, chú ý rằng $L$ và $H$ đối xứng với nhau qua $JP$; $O$ và $O'$ đối xứng với nhau qua $JC$, suy ra:
$$\begin{aligned}
(\overrightarrow{JL}, \overrightarrow{JK}) &\equiv (\overrightarrow{JL}, \overrightarrow{JH}) + (\overrightarrow{JH}, \overrightarrow{JK}) \\
&\equiv 2(JL, JP) + 2(JH, JO') \pmod \pi \\
&\equiv 2(JL, JP) + 2(JH, JC) + 2(JC, JO') \pmod \pi \\
&\equiv 2(JL, JP) + 2(JP, JO) + 2(JO, JC) \\
&\equiv 2(JL, JC) \pmod \pi.
\end{aligned}$$
Kết hợp với $JL = JK$, suy ra $L$ và $K$ đối xứng với nhau qua $BC$. Từ đó, chú ý rằng $(O)$ và $(O')$ đối xứng với nhau qua $BC$, suy ra $L$ thuộc $(O)$.

**Trở lại giải bài toán T12.** Gọi $P, Q$ theo thứ tự là giao điểm thứ hai của đường tròn $(HMN)$ và $AC, AB$; $L$ là điểm đối xứng của $H$ qua $PQ$; $J = PQ \cap BC$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/562/figures/fig-07-t12-main.svg' | relative_url }}" alt="Hình vẽ giải Bài T12/558">
</figure>

Chú ý rằng $H, M, N, P, Q$ cùng thuộc một đường tròn; $(BHN)$ và $(CHM)$ tiếp xúc với nhau tại $H$; $BH, CH$ theo thứ tự vuông góc với $AC, AB$; theo bổ đề 1, ta có:
$$\begin{aligned}
(HP, HQ) + (AB, AC) &\equiv (HP, AC) + (AB, HQ) \pmod \pi \\
&\equiv (HP, MP) + (NQ, HQ) \pmod \pi \\
&\equiv (HN, MN) + (NM, HM) \equiv (HN, HM) \pmod \pi \\
&\equiv (BN, BH) + (CH, CM) \pmod \pi \\
&\equiv (BN, CM) + (CH, BH) \pmod \pi \\
&\equiv (AB, AC) + (AB, AC) \pmod \pi.
\end{aligned}$$
Từ đó, chú ý rằng $L$ là điểm đối xứng của $H$ qua $PQ$, suy ra:
$$(LQ, LP) \equiv (HP, HQ) \equiv (AB, AC) \equiv (AQ, AP) \pmod \pi.$$
Do đó $L$ thuộc đường tròn $(APQ) \quad (1)$.
Vì $(HP, HQ) \equiv (AB, AC) \pmod \pi$ nên, theo bổ đề 4, $L$ thuộc $(O) \quad (2)$.
Chú ý rằng $MN \parallel BC$, ta có:
$$(QB, QP) \equiv (QN, QP) \equiv (MN, MP) \equiv (CB, CP) \pmod \pi \quad (3).$$
Từ $(1), (2)$ và $(3)$ suy ra: $AL, PQ, BC$ đồng quy (xét ba đường tròn $(ALPQ), (O), (BCPQ)$) và $HK, PQ, BC$ đồng quy (xét ba đường tròn $(HKBC), (HKPQ), (BCPQ)$). Vậy $AL$ đi qua $J$. Do đó:
$$JA \cdot JL = JP \cdot JQ = JK \cdot JH \Rightarrow JA = JK.$$

*Nhận xét (Nguyễn Minh Hà):*
1. Bài toán này khó và càng khó hơn khi ta cố gắng tìm một lời giải không phụ thuộc hình vẽ.
2. Không bạn nào tham gia giải.
3. Cần có thêm giả thiết tam giác $ABC$ không vuông.

---

### Bài L1/558

*Trong thí nghiệm giao thoa sóng trên mặt nước với hai nguồn kết hợp, cùng pha $S_1$ và $S_2$ với $S_1S_2 = 4{,}2\text{ cm}$. Khoảng cách giữa hai điểm gần nhất dao động cực đại trên $S_1S_2$ là $0{,}5\text{ cm}$. Điểm $C$ di động trên mặt nước sao cho $CS_1$ luôn vuông góc với $CS_2$. Khoảng cách lớn nhất từ $S_1$ đến $C$ khi $C$ nằm trên một vân giao thoa cực tiểu là bao nhiêu?*

**Lời giải.** Khoảng cách giữa hai cực đại liên tiếp trên $S_1S_2$ là $i = \dfrac{\lambda}{2} \Rightarrow \lambda = 1\text{ cm}$.
Vì điểm $C$ cần tìm có $CS_1$ luôn vuông góc với $CS_2$ nên $d_1^2 + d_2^2 = S_1S_2^2$.
Điểm $C$ nằm trên vân giao thoa cực tiểu nên $d_1 - d_2 = k\lambda$ với $k$ bán nguyên:
$$\begin{cases} d_1 - d_2 = k\lambda \\ d_1^2 + d_2^2 = 4{,}2^2 \end{cases} \quad (1).$$
Vì $C$ xa $S_1$ nhất nên $k$ là số bán nguyên gần $\left[\dfrac{4{,}2}{1}\right] = 4$ nhất $\Rightarrow k = 3{,}5$.
Thay $k$ vào $(1)$:
$$\begin{cases} d_1 - d_2 = 3{,}5 \\ d_1^2 + d_2^2 = 4{,}2^2 \end{cases} \quad (2).$$
Giải $(2)$ ta được $d_1 = 4{,}150\text{ cm}$.

*Nhận xét (Đinh Thị Thái Quỳnh):* Chúc mừng ba bạn học sinh từ Đồng Nai, Thừa Thiên Huế và Quảng Bình đã có lời giải đúng.

---

### Bài L2/558

*Đoạn mạch điện $AB$ mắc nối tiếp theo thứ tự lần lượt gồm cuộn dây thuần cảm, biến trở và tụ điện. Đặt vào hai đầu đoạn mạch điện áp xoay chiều có giá trị hiệu dụng không đổi và tần số góc $\omega$ (với $5\omega^2 LC = 3$). Khi $R = R_0$ thì công suất tiêu thụ trên đoạn mạch đạt cực đại. Gọi $M$ và $N$ lần lượt là điểm nối giữa cuộn cảm thuần với biến trở và biến trở với tụ điện. Biết điện áp ở hai đầu $MB$ có biểu thức là*
$$u_{MB} = 290\sqrt{2}\cos\left(\omega t - \frac{\pi}{4}\right)\text{ (V)}.$$
*Viết biểu thức điện áp ở hai đầu đoạn mạch $AN$.*

**Lời giải.** Sơ đồ mạch điện được biểu diễn như hình a và giản đồ vectơ như hình b.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/562/figures/fig-07-l2.svg' | relative_url }}" alt="Sơ đồ mạch điện và giản đồ vectơ Bài L2/558">
</figure>

Theo giản đồ vectơ hình b: Độ lệch pha giữa $u_{AN}$ và $u_R$ là $\varphi_{AN}$:
$$\tan\varphi_{AN} = \frac{Z_L}{R} = 1{,}5 \Rightarrow \varphi_{AN} \approx 56{,}3^\circ.$$
Độ lệch pha giữa $u_{MB}$ và $u_R$ là:
$$\tan\varphi_{MB} = \frac{-Z_C}{R} = -2{,}5 \Rightarrow \varphi_{MB} \approx -68{,}2^\circ;$$
$$\varphi_{AN} = \varphi_{MB} + 124{,}5^\circ \Rightarrow \text{pha của } u_{AN} \text{ là } \omega t + 0{,}44\pi\text{ (rad)}.$$
$$\frac{U_{AN}}{U_{MB}} = \sqrt{\frac{R^2 + Z_L^2}{R^2 + Z_C^2}} = \sqrt{\frac{1 + 1{,}5^2}{1 + 2{,}5^2}} = \frac{\sqrt{337}}{29}$$
$$\Rightarrow U_{0AN} = U_{0MB}\frac{\sqrt{337}}{29} = 290\sqrt{2} \cdot \frac{\sqrt{337}}{29} = 10\sqrt{674} \approx 259{,}6\text{ (V)}$$
$$\Rightarrow u_{AN} = 259{,}6\cos(\omega t + 0{,}44\pi)\text{ (V)}.$$

*Nhận xét (Nguyễn Xuân Quang):* Rất tiếc là Tòa soạn không nhận được lời giải nào của bài này.
