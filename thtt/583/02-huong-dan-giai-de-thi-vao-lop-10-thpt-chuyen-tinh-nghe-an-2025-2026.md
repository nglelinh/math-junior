---
layout: thtt_article
title: "Hướng dẫn giải đề thi vào lớp 10 THPT chuyên tỉnh Nghệ An, năm học 2025 – 2026"
slug: "huong-dan-giai-de-thi-vao-lop-10-thpt-chuyen-tinh-nghe-an-2025-2026"
section: "Chuẩn bị thi vào lớp 10 THPT"
author: "Nguyễn Trần Hoàng (SV Khoa Toán Tin, ĐHSP Hà Nội — giới thiệu)"
issue: 583
month: 1
year: 2026
magazine_pages: "5–9"
pages: "5–9"
lang: vi
permalink: /thtt/583/huong-dan-giai-de-thi-vao-lop-10-thpt-chuyen-tinh-nghe-an-2025-2026/
---

**Câu I.**

a) Biết rằng $$(1^2 + 1)(2^2 + 1)(3^2 + 1)\cdots(n^2 + 1)$$ chia hết cho $$1297^2$$, với $$n$$ là số nguyên dương. Chứng minh $$n \ge 649$$.

b) Tìm các số nguyên dương $$a, b$$ thoả mãn các điều kiện sau: $$a - b$$ là số nguyên tố, $$a, b$$ là số chính phương và $$a + b - 3$$ chia hết cho $$5$$.

**Lời giải.**

a) Giả sử $$n \le 648$$. Chú ý rằng $$1297$$ là số nguyên tố. Với mọi số nguyên dương $$a \in \{1; 2; 3; \ldots; n\}$$, ta có:

$$a^2 + 1 \le n^2 + 1 < 4n^2 < 1297^2,$$

suy ra $$a^2 + 1$$ không chia hết cho $$1297^2$$. Theo giả thiết ta có:

$$1297^2 \mid (1^2 + 1)(2^2 + 1)\cdots(n^2 + 1),$$

do đó tồn tại hai số $$b, c$$ khác nhau thuộc $$\{1; 2; 3; \ldots; n\}$$ thoả mãn $$b^2 + 1$$ và $$c^2 + 1$$ cùng chia hết cho $$1297$$. Khi đó:

$$1297 \mid (b^2 + 1) - (c^2 + 1) = (b - c)(b + c).$$

Suy ra $$1297$$ là ước của $$b - c$$ hoặc $$b + c$$. Trong cả hai trường hợp thì $$1297 \le b + c \le 647 + 648 = 1295$$, vô lí. Vậy $$n \ge 649$$.

b) Đặt $$p = a - b$$ và $$d = (a, b)$$, suy ra $$d \mid a - b = p$$.

- *TH1:* $$d = p$$, đặt $$a = dx^2$$, $$b = dy^2$$ với $$x, y$$ nguyên dương và $$(x, y) = 1$$. Ta có:

$$p = a - b = d(x^2 - y^2) = d(x - y)(x + y) \Leftrightarrow (x - y)(x + y) = 1.$$

Vì $$x + y > x - y > 0$$ (vô lí) nên không tồn tại $$x, y$$ thoả mãn.

- *TH2:* $$d = 1$$, đặt $$a = x^2$$, $$b = y^2$$ với $$x, y$$ nguyên dương và $$(x, y) = 1$$. Ta có $$p = a - b = (x - y)(x + y)$$, suy ra $$x - y = 1$$ và $$x + y = p$$. Khi đó $$x = \dfrac{p + 1}{2}$$, $$y = \dfrac{p - 1}{2}$$. Do đó:

$$a + b = x^2 + y^2 = \left(\frac{p + 1}{2}\right)^2 + \left(\frac{p - 1}{2}\right)^2 = \frac{p^2 + 1}{2}.$$

Mà $$5 \mid a + b - 3 = \dfrac{p^2 + 1}{2} - 3 = \dfrac{p^2 - 5}{2}$$ thì $$5 \mid p^2 - 5$$. Do vậy $$p = 5$$, suy ra $$x = 3, y = 2$$, nên $$a = 9, b = 4$$.

Vậy $$a = 9, b = 4$$.

**Câu II.**

a) Giải phương trình $$x^2 + \dfrac{4x^2}{(x - 2)^2} = 5$$.

b) Giải hệ phương trình:

$$\begin{cases} x^3 - 9y = 18x - 5y^3 \\ x^2 + 4 = 5(y^2 - 1). \end{cases}$$

**Lời giải.**

a) Với $$x \ne 2$$, phương trình tương đương với:

$$x^2 + 4x \cdot \frac{x}{x - 2} + \frac{4x^2}{(x - 2)^2} = 5 + \frac{4x^2}{x - 2} \Leftrightarrow \left(x + \frac{2x}{x - 2}\right)^2 = 5 + \frac{4x^2}{x - 2}$$

$$\Leftrightarrow \frac{x^4}{(x - 2)^2} = 5 + \frac{4x^2}{x - 2} \Leftrightarrow \left(\frac{x^2}{x - 2} + 1\right)\left(\frac{x^2}{x - 2} - 5\right) = 0.$$

- *TH1:* $$\dfrac{x^2}{x - 2} + 1 = 0 \Leftrightarrow \dfrac{x^2 + x - 2}{x - 2} = 0 \Leftrightarrow \dfrac{(x - 1)(x + 2)}{x - 2} = 0 \Leftrightarrow x = 1$$ hoặc $$x = -2$$.
- *TH2:* $$\dfrac{x^2}{x - 2} - 5 = 0 \Leftrightarrow \dfrac{x^2 - 5x + 10}{x - 2} = 0$$, vô nghiệm vì $$x^2 - 5x + 10 > 0$$.

Vậy $$x = 1, x = -2$$ là các nghiệm của phương trình.

b) Kí hiệu phương trình thứ nhất là $$(1)$$ và phương trình thứ hai là $$(2)$$. Từ $$(2)$$ ta có $$x^2 = 5y^2 - 9$$. Thay vào $$(1)$$:

$$x^3 - 18x + 5y^3 - 9y = 0 \Leftrightarrow x^3 - 18x + x^2 y = 0 \Leftrightarrow x(x^2 + xy - 18) = 0.$$

- *TH1:* $$x = 0 \Rightarrow y^2 = \dfrac{9}{5} \Leftrightarrow y = \pm \dfrac{3}{\sqrt{5}}$$.
- *TH2:* $$x^2 + xy = 18 \Rightarrow 2(5y^2 - x^2) = x^2 + xy$$, hay $$3x^2 + xy - 10y^2 = 0 \Leftrightarrow (x + 2y)(3x - 5y) = 0$$.
  - Nếu $$x = -2y \Rightarrow 9 = 5y^2 - x^2 = y^2$$, suy ra $$(x, y) \in \{(-6, 3), (6, -3)\}$$.
  - Nếu $$3x = 5y \Rightarrow 9 = 5y^2 - \dfrac{25}{9}y^2 = \dfrac{20}{9}y^2 \Rightarrow y^2 = \dfrac{81}{20}$$, suy ra $$(x, y) \in \left\{\left(\dfrac{3\sqrt{5}}{2}, \dfrac{9\sqrt{5}}{10}\right), \left(-\dfrac{3\sqrt{5}}{2}, -\dfrac{9\sqrt{5}}{10}\right)\right\}$$.

Vậy hệ phương trình có $$6$$ nghiệm: $$\left(0, \dfrac{3}{\sqrt{5}}\right)$$, $$\left(0, -\dfrac{3}{\sqrt{5}}\right)$$, $$\left(\dfrac{3\sqrt{5}}{2}, \dfrac{9\sqrt{5}}{10}\right)$$, $$\left(-\dfrac{3\sqrt{5}}{2}, -\dfrac{9\sqrt{5}}{10}\right)$$, $$(-6, 3)$$, $$(6, -3)$$.

**Câu III.** Kết thúc năm học, thầy giáo chọn ngẫu nhiên bốn trong năm bạn lớp 9A gồm: An, Bình, Cường, Dũng, Thảo để dự hội nghị tuyên dương.

a) Tính xác suất để trong bốn bạn được chọn có bạn An.

b) Ban tổ chức chuẩn bị bốn phần quà khác nhau dành riêng cho mỗi bạn lớp 9A tham dự. Do quên ghi tên nên ban tổ chức đã phát ngẫu nhiên quà cho bốn bạn, mỗi bạn nhận một phần quà. Tính xác suất của biến cố "có ít nhất một bạn nhận đúng phần quà của mình".

**Lời giải.**

a) Số cách chọn $$4$$ bạn bất kì trong $$5$$ bạn chính là số cách chọn $$1$$ bạn ở lại, tức là $$5$$ cách. Trong đó có $$4$$ cách có mặt bạn An. Vậy xác suất cần tìm là $$\dfrac{4}{5}$$.

b) Số cách phát $$4$$ phần quà tuỳ ý cho $$4$$ bạn là $$4 \cdot 3 \cdot 2 \cdot 1 = 24$$. Ta đếm số trường hợp không ai nhận đúng quà của mình. Gọi bốn bạn là $$A, B, C, D$$. Trước tiên $$A$$ nhận quà của một trong ba bạn còn lại (có $$3$$ cách). Giả sử $$A$$ nhận của $$B$$, khi đó có $$3$$ trường hợp:

| Bạn | $$B$$ | $$C$$ | $$D$$ |
|---|---|---|---|
| Nhận của | $$A$$ | $$D$$ | $$C$$ |
| Nhận của | $$C$$ | $$D$$ | $$A$$ |
| Nhận của | $$D$$ | $$A$$ | $$C$$ |

Tương tự nếu $$A$$ nhận của $$C$$ hoặc của $$D$$ đều có $$3$$ trường hợp. Vậy có tất cả $$9$$ trường hợp không ai nhận đúng quà của mình, suy ra số trường hợp có ít nhất một bạn nhận đúng quà là $$24 - 9 = 15$$. Xác suất cần tìm là $$\dfrac{15}{24} = \dfrac{5}{8}$$.

**Câu IV.** Cho tam giác $$\triangle ABC$$ nhọn ($$AB > AC$$) nội tiếp đường tròn tâm $$O$$, bán kính $$R$$. Các đường cao $$AD, BE, CF$$ của $$\triangle ABC$$ cắt nhau tại $$H$$. Đường kính $$AK$$ của đường tròn $$(O)$$ cắt $$EF$$ tại $$N$$.

a) Chứng minh tứ giác $$BKNF$$ nội tiếp và $$\widehat{AKD} = \widehat{AHN}$$.

b) Đường thẳng qua $$C$$ song song với $$AB$$ cắt đường thẳng $$BE$$ tại $$M$$. Gọi $$Q$$ là giao điểm của $$BC$$ và $$HK$$, đường thẳng $$EF$$ cắt $$QM$$ tại $$P$$. Chứng minh $$\triangle BPC$$ vuông.

c) Giả sử $$A, C$$ và đường tròn $$(O)$$ cố định, $$AC < R\sqrt{3}$$, điểm $$B$$ di động trên cung lớn $$AC$$. Xác định vị trí điểm $$B$$ để tổng chu vi của các tam giác $$\triangle AEF, \triangle BFD, \triangle CED$$ lớn nhất.

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/583/figures/art02-fig01.svg' | relative_url }}" alt="Hình vẽ Câu IVa và IVb">
</figure>

a) Vì $$AK$$ là đường kính nên $$\widehat{ACK} = \widehat{ABK} = 90^\circ$$. Ta chứng minh được $$\triangle AEF \sim \triangle ABC$$ (c.g.c) nên $$\widehat{AEF} = \widehat{ABC}$$. Suy ra:

$$\widehat{OAC} + \widehat{AEF} = \frac{180^\circ - \widehat{AOC}}{2} + \widehat{AEF} = \frac{180^\circ - 2\widehat{ABC}}{2} + \widehat{ABC} = 90^\circ.$$

Suy ra $$AK \perp EF$$. Như vậy $$\widehat{KNF} = \widehat{ABK} = 90^\circ$$, do đó tứ giác $$BFNK$$ nội tiếp. Khi đó $$\triangle ANF \sim \triangle ABK$$ (g.g), suy ra:

$$\frac{AN}{AB} = \frac{AF}{AK} \Leftrightarrow AN \cdot AK = AB \cdot AF,$$

và $$\triangle AFH \sim \triangle ADB$$ (g.g) $$\Rightarrow \dfrac{AF}{AD} = \dfrac{AH}{AB} \Leftrightarrow AD \cdot AH = AB \cdot AF = AN \cdot AK$$.

Suy ra $$\dfrac{AN}{AH} = \dfrac{AD}{AK}$$. Mặt khác có $$\widehat{DAK}$$ chung, suy ra $$\triangle AHN \sim \triangle AKD$$ (c.g.c) nên $$\widehat{AHN} = \widehat{AKD}$$.

b) Dễ thấy $$BHCK$$ là hình bình hành nên $$BC, HK$$ cắt nhau tại trung điểm $$Q$$ của mỗi đoạn. Gọi $$I$$ là giao của $$AH$$ và $$EF$$, $$G$$ là trung điểm của $$AH$$. Ta có $$\triangle MBC \sim \triangle CAH$$, từ đó $$\triangle ACG \sim \triangle BMQ$$ (c.g.c) $$(1)$$.

Gọi $$L$$ là giao của $$AD$$ với $$(O)$$. Tứ giác $$NILK$$ nội tiếp do $$\widehat{ILK} = \widehat{INK} = 90^\circ$$ và:

$$AB \cdot AF = AN \cdot AK = AI \cdot AL \Rightarrow \frac{AB}{AI} = \frac{AL}{AF}.$$

Kết hợp với góc $$BAL$$ chung, suy ra $$\triangle BIA \sim \triangle LFA \Rightarrow \widehat{ABI} = \widehat{ALF}$$ $$(2)$$.

Mà $$DQ \parallel LK$$ do cùng vuông với $$AL$$ nên $$D$$ là trung điểm của $$HL$$. Ta có:

$$HF \cdot HC = HA \cdot HD = 2HG \cdot HD = HG \cdot HL \Rightarrow \frac{HF}{HL} = \frac{HG}{HC}.$$

Mà $$\widehat{FHL} = \widehat{GHC}$$ nên $$\triangle FHL \sim \triangle GHC$$ (c.g.c), suy ra $$\widehat{FLH} = \widehat{GCH}$$. Kết hợp với $$(2)$$ được $$\widehat{ABI} = \widehat{GCH}$$. Mà $$\widehat{ABE} = \widehat{ACH}$$ nên $$\widehat{IBE} = \widehat{ACG} = \widehat{BMQ}$$ (do $$(1)$$), suy ra $$BI \parallel MP$$. Theo định lí Thales:

$$\frac{EI}{EP} = \frac{EB}{EM} = \frac{EA}{EC} \Rightarrow AI \parallel CP \Rightarrow \widehat{PCB} = 90^\circ.$$

Vậy $$\triangle BPC$$ vuông tại $$C$$.

c)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/583/figures/art02-fig02.svg' | relative_url }}" alt="Hình vẽ Câu IVc">
</figure>

Tổng chu vi của $$\triangle AEF, \triangle BDF, \triangle CDE$$ là:

$$T = AF + AE + EF + BF + DF + BD + CE + CD + DE = AB + AC + BC + DE + DF + EF.$$

Vì $$OQ$$ là đường trung bình của $$\triangle AHK$$ nên $$AH = 2OQ$$. Ta có $$\widehat{EGF} = 2\widehat{BAC} = \widehat{BOC}$$, suy ra:

$$\triangle EGF \sim \triangle BOC \Rightarrow \frac{EF}{BC} = \frac{GE}{OC} = \frac{GH}{R} = \frac{OQ}{R} \Rightarrow EF = BC \cdot \frac{OQ}{R} = \frac{2S_{\triangle OBC}}{R}.$$

Tương tự:

$$EF + DE + DF = 2 \cdot \frac{S_{\triangle OBC} + S_{\triangle OAB} + S_{\triangle OAC}}{R} = \frac{2S_{\triangle ABC}}{R}.$$

Như vậy $$T = AB + BC + CA + \dfrac{2S_{\triangle ABC}}{R}$$. Diện tích $$\triangle ABC$$ đạt giá trị lớn nhất khi $$B$$ là điểm chính giữa cung lớn $$AC$$.

Trên tia đối tia $$BC$$ lấy $$J$$ sao cho $$BA = BJ$$. Ta có $$\widehat{ABC} = \dfrac{\widehat{AOC}}{2}$$ không đổi. Gọi $$X$$ là trung điểm cung lớn $$AC$$, khi đó $$\widehat{AXC} = \widehat{ABC} = 2\widehat{AJC}$$ nên $$J$$ thuộc đường tròn $$(X; XA)$$ cố định. Do đó $$BC + BA = BC + BJ = JC$$ đạt giá trị lớn nhất khi $$JC$$ là đường kính, hay $$B \equiv X$$. Vì $$AC$$ cố định nên $$T$$ đạt giá trị lớn nhất khi $$B$$ là điểm chính giữa cung lớn $$AC$$.

**Câu V.** Cho hai số thực $$a$$ và $$b$$ thoả mãn:
i) $$a < b \le 420$$;
ii) Với mọi số thực $$x, y, z$$ thoả mãn $$a \le x \le b$$, $$a \le y \le b$$, $$a \le z \le b$$, ta luôn có $$(x + y + z - 420)^2 \le \dfrac{1}{105}xyz$$.

Tính giá trị lớn nhất của biểu thức $$T = b - a$$.

*(Lưu ý: đề bài in nhầm $$T = a - b$$, lời giải tính $$\max(b - a)$$).*

**Lời giải.** Đặt $$x = 105x_1$$, $$y = 105y_1$$, $$z = 105z_1$$ với $$a_1 \le x_1, y_1, z_1 \le b_1$$, trong đó $$a = 105a_1, b = 105b_1$$. Khi đó $$a_1 < b_1 \le 4$$ và $$(x_1 + y_1 + z_1 - 4)^2 \le x_1 y_1 z_1$$ $$(1)$$.

Đặt $$x_1 = 2 + x_2$$, $$y_1 = 2 + y_2$$, $$z_1 = 2 + z_2$$, khi đó $$(1)$$ trở thành:

$$(x_2 + y_2 + z_2 + 2)^2 \le (x_2 + 2)(y_2 + 2)(z_2 + 2) \Leftrightarrow x_2^2 + y_2^2 + z_2^2 \le x_2 y_2 z_2 + 4 \quad (2),$$

với $$m = a_1 - 2 \le x_2, y_2, z_2 \le b_1 - 2 = n$$.

Chọn $$x_2 = y_2 = z_2 = m$$ thay vào $$(2)$$ ta được:

$$3m^2 \le m^3 + 4 \Leftrightarrow (m + 1)(m - 2)^2 \ge 0 \Leftrightarrow m \ge -1.$$

Chọn $$x_2 = y_2 = n$$, $$z_2 = m$$ thay vào $$(2)$$ và để ý $$2 - m = 4 - a_1 = \dfrac{1}{105}(420 - a) > 0$$, ta có:

$$2n^2 + m^2 \le mn^2 + 4 \Leftrightarrow (n^2 - m - 2)(m - 2) \ge 0 \Rightarrow n^2 \le m + 2.$$

- Nếu $$n \ge 1$$ thì $$n \le n^2 \Rightarrow b_1 - a_1 = n - m \le n^2 - m \le 2$$.
- Nếu $$n \le 1$$ và $$m \ge -1$$ thì $$b_1 - a_1 = n - m \le 2$$.

Vậy $$\max(b_1 - a_1) = 2 \Leftrightarrow m = -1, n = 1$$, hay $$\max(b - a) = 210$$, đạt tại $$a = 105(m + 2) = 105$$ và $$b = 105(n + 2) = 315$$.

Ngược lại, với $$m = -1, n = 1$$ ta có $$-1 \le x_2, y_2, z_2 \le 1$$, suy ra $$x_2^2, y_2^2, z_2^2 \le 1$$ và $$-1 \le x_2 y_2 z_2$$, nên $$x_2^2 + y_2^2 + z_2^2 - x_2 y_2 z_2 - 4 \le 0$$ (đúng). Vậy $$\max T = 210$$ khi $$a = 105, b = 315$$.

**Câu VI.** Trên bảng có dãy số $$1; 2; 3; \ldots; 2025$$. Ta thực hiện thao tác: nếu trên bảng có $$4$$ số $$a, b, c, d$$ sao cho $$d = a + b + c$$ thì xoá $$4$$ số đó và viết $$3$$ số $$a + b; b + c; c + a$$ lên bảng. Giả sử tại một thời điểm trên bảng còn $$n$$ số $$a_1, a_2, \ldots, a_n$$. Chứng minh rằng $$a_1^4 + a_2^4 + \cdots + a_n^4 - 9$$ chia hết cho $$12$$ và $$n \ge 1520$$.

**Hướng dẫn – Đáp số.** Ta nhận xét hai bất biến sau mỗi bước thực hiện:

- Tổng của ba số mới: $$(a + b) + (b + c) + (c + a) = 2(a + b + c) = a + b + c + d$$.
- Tổng bình phương của ba số mới:

$$(a + b)^2 + (b + c)^2 + (c + a)^2 = a^2 + b^2 + c^2 + (a + b + c)^2 = a^2 + b^2 + c^2 + d^2.$$

Do đó tại thời điểm trên bảng còn $$n$$ số $$a_1, a_2, \ldots, a_n$$ ta có:

$$a_1 + a_2 + \cdots + a_n = 1 + 2 + \cdots + 2025 = \frac{2025 \cdot 2026}{2},$$

$$a_1^2 + a_2^2 + \cdots + a_n^2 = 1^2 + 2^2 + \cdots + 2025^2 = \frac{2025 \cdot 2026 \cdot (2 \cdot 2025 + 1)}{6} = 675 \cdot 1013 \cdot 5051.$$

*(Lưu ý: $$2 \cdot 2025 + 1 = 4051$$, giá trị tích vẫn cho ước lượng $$n \ge 1520$$).*

Theo bất đẳng thức Bunyakovsky:

$$(a_1 + a_2 + \cdots + a_n)^2 \le n(a_1^2 + a_2^2 + \cdots + a_n^2) \Rightarrow n \ge \frac{(a_1 + a_2 + \cdots + a_n)^2}{a_1^2 + a_2^2 + \cdots + a_n^2} \ge 1520.$$

Mặt khác $$a_i^4 - a_i^2 = a_i^2(a_i - 1)(a_i + 1)$$ chia hết cho $$6$$; hơn nữa nếu $$a_i$$ chẵn thì $$4 \mid a_i^2$$, còn nếu $$a_i$$ lẻ thì $$4 \mid (a_i - 1)(a_i + 1)$$. Do đó $$a_i^4 - a_i^2$$ chia hết cho $$\operatorname{BCNN}(4, 6) = 12$$, nên $$a_1^4 + a_2^4 + \cdots + a_n^4 - 9$$ và $$a_1^2 + a_2^2 + \cdots + a_n^2 - 9$$ có cùng số dư khi chia cho $$12$$. Vì $$a_1^2 + a_2^2 + \cdots + a_n^2 - 9 \equiv 0 \pmod{12}$$ nên $$a_1^4 + a_2^4 + \cdots + a_n^4 - 9$$ chia hết cho $$12$$ và $$n \ge 1520$$ (đpcm).
