---
layout: thtt_article
title: "Giải bài kỳ trước (Kỳ 580)"
issue: 584
order: 7
section: "Giải bài kỳ trước"
author: "Nhiều tác giả"
pages: "23–32"
permalink: /thtt/584/giai-bai-ky-truoc-580/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/584/photos/sec-giai-bai.webp' | relative_url }}" alt="Giải bài kỳ trước">
</figure>

## Bài T1/580

**Đề bài.** Cho $$a$$ và $$b$$ là hai số nguyên dương thỏa mãn $$a^3 + a^2 = b^4 + 1$$. Tìm $$a$$ và $$b$$ để tổng $$A = a^2 + 2a + 2b^2$$ là số nguyên tố.

**Lời giải.** Từ giả thiết $$a^3 + a^2 = b^4 + 1$$ có $$a^3 - 1 = b^4 - a^2$$, hay là

$$(a - 1)(a^2 + a + 1) = (b^2 - a)(b^2 + a) \qquad (*).$$

Với $$a = 1$$ thì vế trái của $$(*)$$ bằng $$0$$ nên $$b^2 - a = b^2 - 1 = 0$$, do đó $$b = 1$$, suy ra $$A = a^2 + 2a + 2b^2 = 1 + 2 + 2 = 5$$ là số nguyên tố. Vậy $$a = b = 1$$ thỏa mãn đề bài.

Với $$a \ge 2$$ thì $$a - 1 > 0$$ nên $$b^2 - a > 0$$, tức là các thừa số ở hai vế của $$(*)$$ đều là số nguyên dương. Từ $$(*)$$ đặt

$$\dfrac{a^2 + a + 1}{b^2 + a} = \dfrac{b^2 - a}{a - 1} = \dfrac{m}{n}$$

với $$\dfrac{m}{n}$$ là phân số tối giản, $$m, n \in \mathbb{N}^*$$ và $$(m, n) = 1$$. Lúc đó $$a^2 + a + 1 = md$$, $$b^2 + a = nd$$, $$b^2 - a = me$$ và $$a - 1 = ne$$ với $$d, e \in \mathbb{N}^*$$. Khi đó:

$$A = a^2 + 2a + 2b^2 = (a^2 + a + 1) + (a - 1) + (b^2 + a) + (b^2 - a) = md + ne + nd + me = (d + e)(m + n)$$

là hợp số vì $$d + e > 1$$ và $$m + n > 1$$, không thỏa mãn đề bài. Vậy chỉ có $$a = b = 1$$ thỏa mãn đề bài (khi đó $$A = 5$$).

*Nhận xét.* Có thể xét bài toán tổng quát với giả thiết $$a^{2r+1} + a^{2s} = b^{2p} + 1$$ ($$r, s, p \in \mathbb{N}^*$$) bằng bổ đề: nếu $$x, y, z, t \in \mathbb{N}^*$$ thỏa mãn $$xy = zt$$ thì $$x + y + z + t$$ là hợp số. Một số bạn mắc lỗi khi đặt $$\dfrac{x}{z} = \dfrac{t}{y} = p$$ nhưng $$p$$ không nguyên, hoặc nhầm $$a^2 \equiv 1 \pmod 4 \Rightarrow a^2 = 1$$. Chỉ có bạn Đặng Văn Hoàng (7A1, THCS Quán Hành, Nghi Lộc, Nghệ An) giải đúng bài này.

*Người chấm bài:* **NGUYỄN VIỆT HẢI**

## Bài T2/580

**Đề bài.** Cho tam giác $$ABC$$ vuông tại $$A$$ có $$\widehat{ABC} = 30^\circ$$. Gọi $$D$$ là trung điểm cạnh $$AB$$, qua $$D$$ dựng $$DH \perp BC$$ ($$H \in BC$$). Trên tia đối của tia $$HD$$ lấy điểm $$E$$ sao cho $$HD = HE$$. Tính tỉ số $$\dfrac{AE}{BC}$$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/584/figures/art07-fig01.svg' | relative_url }}" alt="Hình minh họa Bài T2/580">
  <figcaption>Hình vẽ Bài T2/580</figcaption>
</figure>

**Lời giải.** Hai tam giác vuông $$BDH$$ và $$BHE$$ có $$BH$$ chung, $$\widehat{BHD} = \widehat{BHE} = 90^\circ$$, $$HD = HE$$ nên $$\triangle BHD = \triangle BHE$$ (c.g.c). Do đó $$BD = BE$$, $$\widehat{DBH} = \widehat{EBH} = 30^\circ$$, suy ra

$$\widehat{DBE} = \widehat{DBH} + \widehat{EBH} = 60^\circ.$$

Từ đó tam giác $$BDE$$ đều nên $$DE = EB = BD$$ và $$\widehat{BDE} = 60^\circ$$. Suy ra $$\widehat{ADE} = 180^\circ - 60^\circ = 120^\circ$$.

Tam giác $$ADE$$ cân tại $$D$$ (vì $$DA = DB = DE$$) có $$\widehat{ADE} = 120^\circ$$ nên $$\widehat{AED} = \widehat{DAE} = \dfrac{180^\circ - 120^\circ}{2} = 30^\circ$$. Từ đó $$\widehat{AEB} = \widehat{AED} + \widehat{DEB} = 30^\circ + 60^\circ = 90^\circ$$.

Áp dụng định lý Pythagore cho tam giác $$AEB$$ vuông tại $$E$$:

$$AE^2 = AB^2 - BE^2 = AB^2 - BD^2 = AB^2 - \left(\dfrac{AB}{2}\right)^2 = \dfrac{3}{4}AB^2 \implies AE = \dfrac{AB\sqrt{3}}{2}. \qquad (1)$$

Tam giác $$ABC$$ là nửa tam giác đều cạnh $$BC$$ nên $$AB = \dfrac{\sqrt{3}}{2}BC \implies BC = \dfrac{2AB}{\sqrt{3}}$$ $$(2)$$. Từ $$(1)$$ và $$(2)$$ suy ra:

$$\dfrac{AE}{BC} = \dfrac{AB\sqrt{3}}{2} : \dfrac{2AB}{\sqrt{3}} = \dfrac{3}{4}.$$

*Nhận xét.* Bài toán không khó, hầu hết các bạn giải đúng và ngắn gọn (tuyên dương các bạn tại Thanh Hóa, Nghệ An, Quảng Ngãi).

*Người chấm bài:* **TRẦN THỊ KIM THANH**

## Bài T3/580

**Đề bài.** Cho $$p_1, p_2, p_3, p_4, p_5, p_6$$ là các số nguyên tố sao cho $$p_{k+1} = 2p_k + 1$$ với $$k = 1, 2, 3, 4, 5$$. Chứng minh rằng $$\sum_{1 \le i < j \le 6} p_i p_j$$ chia hết cho $$15$$.

**Lời giải.** Đặt $$S = \sum_{1 \le i < j \le 6} p_i p_j$$. Tổng $$S$$ có $$\dfrac{5 \cdot 6}{2} = 15$$ số hạng dạng $$p_i p_j$$ ($$1 \le i < j \le 6$$).

- **Chứng minh $$S$$ chia hết cho $$3$$:**
  - Nếu $$p_1 \equiv 0 \pmod 3$$ thì $$p_1 = 3 \implies p_2 = 7, p_3 = 15$$ (hợp số, loại).
  - Nếu $$p_1 \equiv 1 \pmod 3$$ thì $$p_2 \equiv 2 \cdot 1 + 1 \equiv 0 \pmod 3$$ mà $$p_2 > 3$$ (hợp số, loại).
  - Vậy $$p_1 \equiv 2 \pmod 3$$, suy ra $$p_2 \equiv p_3 \equiv p_4 \equiv p_5 \equiv p_6 \equiv 2 \pmod 3$$. Do đó $$p_i p_j \equiv 2 \cdot 2 \equiv 1 \pmod 3$$ với mọi $$1 \le i < j \le 6$$, suy ra $$S \equiv 15 \cdot 1 \equiv 0 \pmod 3$$ $$(1)$$.

- **Chứng minh $$S$$ chia hết cho $$5$$:**
  - Nếu $$p_1 \equiv 0 \pmod 5$$ thì $$p_1 = 5 \implies p_2 = 11, p_3 = 23, p_4 = 47, p_5 = 95$$ (hợp số, loại).
  - Nếu $$p_1 \equiv 1 \pmod 5$$ thì $$p_2 \equiv 3, p_3 \equiv 2, p_4 \equiv 0 \pmod 5$$ mà $$p_4 > 5$$ (loại).
  - Nếu $$p_1 \equiv 2 \pmod 5$$ thì $$p_2 \equiv 0 \pmod 5 \implies p_2 = 5 \implies p_6 = 95$$ (loại).
  - Nếu $$p_1 \equiv 3 \pmod 5$$ thì $$p_2 \equiv 2, p_3 \equiv 0 \pmod 5$$ mà $$p_3 > 5$$ (loại).
  - Vậy $$p_1 \equiv 4 \pmod 5$$, suy ra $$p_k \equiv 4 \pmod 5$$ với mọi $$k = 1, \ldots, 6$$. Do đó $$p_i p_j \equiv 4 \cdot 4 \equiv 1 \pmod 5$$, suy ra $$S \equiv 15 \cdot 1 \equiv 0 \pmod 5$$ $$(2)$$.

Từ $$(1)$$, $$(2)$$ và $$\operatorname{ƯCLN}(3, 5) = 1$$ suy ra $$S \equiv 0 \pmod{15}$$.

*Nhận xét.* Tuyên dương các bạn có lời giải tốt đến từ Phú Thọ, Quảng Trị, Lâm Đồng, Hà Nội, Cộng hòa Áo, Thanh Hóa, Nghệ An và TP. Hồ Chí Minh.

*Người chấm bài:* **PHẠM THỊ BẠCH NGỌC**

## Bài T4/580

**Đề bài.** Cho tam giác $$ABC$$ nội tiếp đường tròn $$(O)$$ và $$AC = 2AB$$. Các đường thẳng tiếp xúc với $$(O)$$ tại $$A$$ và $$C$$ cắt nhau ở $$P$$. Chứng minh rằng $$BP$$ đi qua điểm chính giữa của cung $$\widehat{BAC}$$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/584/figures/art07-fig02.svg' | relative_url }}" alt="Hình minh họa Bài T4/580">
  <figcaption>Hình vẽ Bài T4/580</figcaption>
</figure>

**Lời giải.** Gọi $$D$$ là giao điểm thứ hai của $$PB$$ với đường tròn $$(O)$$. Theo tính chất góc tạo bởi tia tiếp tuyến và dây cung, $$\widehat{DCP} = \widehat{CBD}$$, suy ra $$\triangle PCD \sim \triangle PBC$$, nên $$\dfrac{CD}{BC} = \dfrac{PC}{PB}$$. Tương tự $$\triangle PAD \sim \triangle PBA$$ nên $$\dfrac{AD}{BA} = \dfrac{PA}{PB}$$.

Lại có $$PA = PC$$ (hai tiếp tuyến cắt nhau), suy ra

$$\dfrac{CD}{BC} = \dfrac{AD}{BA} \iff AB \cdot CD = AD \cdot BC. \qquad (1)$$

Mặt khác, theo định lý Ptolemy cho tứ giác nội tiếp $$ABCD$$:

$$AB \cdot CD + AD \cdot BC = AC \cdot BD. \qquad (2)$$

Kết hợp $$(1)$$, $$(2)$$ và $$AC = 2AB$$ ta có $$2AB \cdot CD = 2AB \cdot BD$$, suy ra $$CD = BD$$. Do đó $$D$$ là điểm chính giữa cung $$\widehat{BAC}$$.

*Nhận xét.* Tuyên dương các bạn THCS có lời giải tốt đến từ Hà Nội, Thanh Hóa, Cộng hòa Áo, Quảng Trị, Nghệ An, Ninh Bình, Phú Thọ, Quảng Ninh, TP. Hồ Chí Minh và Lâm Đồng.

*Người chấm bài:* **NGUYỄN THANH HỒNG**

## Bài T5/580

**Đề bài.** Cho $$a, b, c, d$$ là các số thực không âm thỏa mãn $$2a + 3b + 4c + 5d \le 60$$. Tìm giá trị lớn nhất của biểu thức $$P = a^2 + b^2 + c^2 + d^2 - (29a + 19b + 14c + 10d)$$.

**Lời giải.** Do $$a, b, c, d \ge 0$$ và $$2a + 3b + 4c + 5d \le 60$$ $$(1)$$ nên $$0 \le a \le 30$$, $$0 \le b \le 20$$, $$0 \le c \le 15$$, $$0 \le d \le 12$$. Suy ra:

$$a(a - 30) + b(b - 20) + c(c - 15) + d(d - 12) \le 0 \qquad (2)$$

và $$b + 2c + d \ge 0$$ $$(3)$$. Ta biến đổi:

$$P = \left[a(a - 30) + b(b - 20) + c(c - 15) + d(d - 12)\right] - \dfrac{1}{2}(b + 2c + d) + \dfrac{1}{2}(2a + 3b + 4c + 5d). \qquad (4)$$

Từ $$(1)$$, $$(2)$$, $$(3)$$, $$(4)$$ suy ra $$P \le 0 - \dfrac{1}{2} \cdot 0 + \dfrac{1}{2} \cdot 60 = 30$$. Dấu "=" xảy ra khi $$a = 30, b = c = d = 0$$. Vậy $$\max P = 30$$.

*Nhận xét.* Các bạn Nguyễn Phúc An (Cần Thơ), Mai Phú Khang (TP. Hồ Chí Minh), Nguyễn Thành Nam (Hà Nội) đã có lời giải đúng.

*Người chấm bài:* **NHƯ HOÀNG**

## Bài T6/580

**Đề bài.** Giải phương trình sau trên tập số thực:

$$x^5 - 15x^4 + 10x^3 - 30x^2 + 5x - 3 = 0. \qquad (1)$$

**Lời giải.**

*Cách 1* (của Nguyễn Phương Linh, Nguyễn Thanh Mai, Lưu Minh Vĩ và nhiều bạn khác):

$$(1) \iff 2x^5 - 10x^4 + 20x^3 - 20x^2 + 10x - 2 = x^5 + 5x^4 + 10x^3 + 10x^2 + 5x + 1$$

$$\iff 2(x - 1)^5 = (x + 1)^5 \iff \sqrt[5]{2}(x - 1) = x + 1 \iff x\left(\sqrt[5]{2} - 1\right) = \sqrt[5]{2} + 1 \iff x = \dfrac{\sqrt[5]{2} + 1}{\sqrt[5]{2} - 1}.$$

*Cách 2* (của Trần Hoàng Bách và tác giả):

$$(1) \iff x^5 - 5x^4 + 10x^3 - 10x^2 + 5x - 1 = 10x^4 + 20x^2 + 2 \iff (x - 1)^5 = (x + 1)^5 - (x - 1)^5$$

$$\iff 2(x - 1)^5 = (x + 1)^5 \iff x = \dfrac{\sqrt[5]{2} + 1}{\sqrt[5]{2} - 1}.$$

*Nhận xét.* Bài toán nhẹ nhàng, rất nhiều bạn (kể cả THCS) trên cả nước và Cộng hòa Áo gửi lời giải đúng.

*Người chấm bài:* **TẠ DUY PHƯỢNG**

## Bài T7/580

**Đề bài.** Cho các số thực $$a, b$$ thỏa mãn

$$a + b = ab + 5 + \dfrac{1}{2}\sqrt{a^2 - 2a + 5}\cdot\sqrt{b^2 - 2b + 5}.$$

Tìm giá trị nhỏ nhất của biểu thức $$P = \lvert a - b \rvert$$.

**Lời giải** (theo đa số các bạn). Điều kiện đã cho viết lại thành:

$$(a - 1)(b - 1) + 4 + \dfrac{1}{2}\sqrt{(a - 1)^2 + 4}\cdot\sqrt{(b - 1)^2 + 4} = 0.$$

Đặt $$a - 1 = x$$, $$b - 1 = y$$ thì $$-2xy - 8 = \sqrt{x^2 + 4}\cdot\sqrt{y^2 + 4}$$. Với chú ý $$xy \le -4$$, bình phương hai vế ta được:

$$(2xy + 8)^2 = (x^2 + 4)(y^2 + 4) \iff 3(xy)^2 + 32xy + 48 = 4(x^2 + y^2)$$

$$\iff 3(xy)^2 + 24xy + 48 = 4(x - y)^2.$$

Mặt khác, từ đẳng thức ban đầu ta có:

$$-2xy - 8 = \sqrt{(x^2 + 4)(y^2 + 4)} = \sqrt{4(x + y)^2 + (xy - 4)^2} \ge 4 - xy \implies xy \le -12.$$

Do đó:

$$4(x - y)^2 = 3(xy)^2 + 24xy + 48 = 3(xy + 12)(xy - 4) + 192 \ge 192 \implies \lvert x - y \rvert \ge 4\sqrt{3}.$$

Đẳng thức xảy ra khi và chỉ khi $$\begin{cases} x + y = 0 \\ xy = -12 \end{cases}$$, tức $$(x, y) \in \left\{(2\sqrt{3}, -2\sqrt{3}), (-2\sqrt{3}, 2\sqrt{3})\right\}$$.

Vậy $$\min P = 4\sqrt{3}$$ khi $$(a, b) = (1 + 2\sqrt{3}, 1 - 2\sqrt{3})$$ hoặc $$(1 - 2\sqrt{3}, 1 + 2\sqrt{3})$$.

*Nhận xét.* Ngoài cách đại số còn có thể tiếp cận bằng tọa độ hoặc hình học. Tuyên dương các bạn có lời giải tốt đến từ Nghệ An, Cộng hòa Áo, Lâm Đồng, TP. Hồ Chí Minh, Hà Tĩnh, Hà Nội, Thanh Hóa, Tây Ninh, Quảng Trị, Hưng Yên và An Giang.

*Người chấm bài:* **NGUYỄN VIỆT HÙNG**

## Bài T8/580

**Đề bài.** Cho tam giác đều $$ABC$$. Trên các cạnh $$BC, CA, AB$$ lần lượt lấy các điểm $$M, N, P$$ sao cho $$MB = MC$$, $$NC = 3NA$$, $$PA = 2PB$$. Đường thẳng qua $$C$$ và song song với $$MN$$ cắt $$PN$$ tại $$D$$. Đường thẳng $$MP$$ cắt $$DA$$ tại $$E$$ và $$DC$$ tại $$F$$. Chứng minh $$DEF$$ là tam giác đều.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/584/figures/art07-fig03.svg' | relative_url }}" alt="Hình minh họa Bài T8/580">
  <figcaption>Hình vẽ Bài T8/580</figcaption>
</figure>

**Lời giải** (của người chấm bài). Ta có $$\dfrac{CN}{CM} = \dfrac{3}{2} = \dfrac{BM}{BP}$$ và $$\widehat{C} = \widehat{B} = 60^\circ$$ nên $$\triangle MCN \sim \triangle PBM$$ (c.g.c) $$(1)$$.

Từ đó $$\widehat{PMB} = \widehat{MNC}$$, suy ra:

$$\widehat{PMN} = 180^\circ - \widehat{PMB} - \widehat{NMC} = 180^\circ - \widehat{MNC} - \widehat{NMC} = 60^\circ.$$

Vì $$CD \parallel MN$$ nên $$\widehat{EFD} = \widehat{PMN} = 60^\circ$$. Mặt khác cũng từ $$(1)$$ ta thu được $$\dfrac{MP}{MN} = \dfrac{MB}{CN} = \dfrac{CM}{CN}$$, kết hợp $$\widehat{PMN} = \widehat{MCN} = 60^\circ$$ suy ra $$\triangle NMP \sim \triangle NCM$$ (c.g.c).

Từ đó $$\widehat{NDC} = \widehat{PNM} = \widehat{MNC} = \widehat{NCD}$$, suy ra $$ND = NC$$ $$(2)$$.

Dựng điểm $$D'$$ trên $$DF$$ sao cho $$\widehat{D'AC} = \widehat{NMC}$$, ta thu được $$\triangle CAD' \sim \triangle NMC$$, suy ra $$\dfrac{D'A}{D'C} = \dfrac{MC}{NC} = \dfrac{2}{3}$$. Gọi $$R$$ là trung điểm của $$CD'$$; $$RN$$ cắt $$AD'$$ tại $$Q$$. Áp dụng định lý Menelaus cho tam giác $$AD'C$$ với ba điểm thẳng hàng $$Q, N, R$$:

$$\dfrac{QA}{QD'} \cdot \dfrac{RD'}{RC} \cdot \dfrac{NC}{NA} = 1 \implies \dfrac{QA}{QD'} = \dfrac{1}{3}.$$

Ta thu được $$D'Q = \dfrac{3}{2}D'A = D'C$$. Mà $$\widehat{AD'C} = \widehat{MCN} = 60^\circ$$ nên tam giác $$D'QC$$ đều, từ đó $$QR \perp D'C$$, suy ra $$ND' = NC$$ $$(3)$$.

Từ $$(2)$$ và $$(3)$$ suy ra $$D' \equiv D$$. Do đó $$\widehat{EDF} = 60^\circ$$. Kết hợp $$\widehat{EFD} = 60^\circ$$ suy ra tam giác $$DEF$$ đều.

*Nhận xét.* Lời giải thuần túy hình học lớp 8 rất gọn đẹp; phần lớn bạn đọc và đáp án tác giả dùng định lý côsin hoặc tọa độ. Tuyên dương các bạn có lời giải tốt đến từ Hà Tĩnh, Hưng Yên, Thanh Hóa, TP. Hồ Chí Minh, Đà Nẵng và An Giang.

*Người chấm bài:* **NGUYỄN VĂN LINH**

## Bài T9/580

**Đề bài.** Cho hàm số $$f(x) = x^2 - 3\lvert x \rvert + 4$$, gọi $$A$$ là tập hợp hữu hạn các số thực có tính chất: Nếu $$x$$ thuộc $$A$$ thì $$f(x)$$ cũng thuộc $$A$$. Hỏi số phần tử của $$A$$ là bao nhiêu?

**Lời giải.** Xét các phương trình $$f(x) = x$$ $$(1)$$ và $$f(x) = 2$$ $$(2)$$.

- $$(1) \iff x^2 - 3\lvert x \rvert + 4 = x$$ $$(3)$$:
  - Nếu $$x \ge 0$$: $$x^2 - 4x + 4 = 0 \iff x = 2$$.
  - Nếu $$x < 0$$: $$x^2 + 2x + 4 = 0 \iff (x + 1)^2 + 3 = 0$$ (vô nghiệm).
- $$(2) \iff x^2 - 3\lvert x \rvert + 4 = 2$$ $$(4)$$:
  - Nếu $$x \ge 0$$: $$x^2 - 3x + 2 = 0 \iff x \in \{1; 2\}$$.
  - Nếu $$x < 0$$: $$x^2 + 3x + 2 = 0 \iff x \in \{-1; -2\}$$.

Xét hàm số

$$g(x) = f(x) - x = \begin{cases} (x - 2)^2 & \text{với } x \ge 0 \\ (x + 1)^2 + 3 & \text{với } x < 0 \end{cases} \implies g(x) > 0, \quad \forall x \ne 2.$$

Giả sử $$A$$ chứa một phần tử $$x_0 \notin \{-1; 1; -2; 2\}$$. Khi đó $$f(x_0) = \left(\lvert x_0 \rvert - \dfrac{3}{2}\right)^2 + \dfrac{7}{4} \ge \dfrac{7}{4}$$, và $$f(x_0) \ne 2$$ nên $$f(x_0) \notin \{\pm 1; \pm 2\}$$. Theo tính chất của $$A$$, ta có $$f(x_0) \in A$$ và $$g(x_0) > 0 \iff f(x_0) > x_0$$. Tương tự $$f(f(x_0)) > f(x_0) > x_0$$, tiếp tục suy ra $$A$$ có vô hạn phần tử (mâu thuẫn). Chứng tỏ $$A \subset \{-1; 1; -2; 2\}$$.

Mặt khác $$f(-1) = f(1) = f(-2) = f(2) = 2$$, nên kiểm tra trực tiếp cho thấy số phần tử của $$A$$ có thể là:

- $$0$$ nếu $$A = \varnothing$$;
- $$1$$ nếu $$A = \{2\}$$;
- $$2$$ nếu $$A \in \left\{\{-1; 2\}, \{1; 2\}, \{-2; 2\}\right\}$$;
- $$3$$ nếu $$A \in \left\{\{-1; 1; 2\}, \{-1; -2; 2\}, \{-2; 1; 2\}\right\}$$;
- $$4$$ nếu $$A = \{-1; 1; -2; 2\}$$.

*Nhận xét.* Nhiều bạn chỉ kết luận $$A$$ có 4 phần tử mà quên các tập con có 0, 1, 2, 3 phần tử. Tuyên dương các bạn có lời giải chặt chẽ từ THPT chuyên Hà Tĩnh.

*Người chấm bài:* **TRẦN HỮU NAM**

## Bài T10/580

**Đề bài.** Cho dãy số $$(x_n)_{n \ge 1}$$ xác định bởi $$x_1 = 6$$ và

$$x_{n+1} = \dfrac{2n + 3}{2n + 1}x_n - \dfrac{12}{(n + 1)(2n + 1)}, \qquad \forall n \ge 1.$$

Đặt $$y_n = \dfrac{x_n}{n}$$ ($$n = 1, 2, \ldots$$). Tìm giới hạn $$\lim_{n \to +\infty} y_n$$.

**Lời giải** (dựa theo bạn Nguyễn Hoài Nhanh, 11T2, THPT chuyên Huỳnh Mẫn Đạt, An Giang). Viết lại công thức truy hồi:

$$\dfrac{x_{n+1}}{2n + 3} = \dfrac{x_n}{2n + 1} - \dfrac{12}{(n + 1)(2n + 1)(2n + 3)}.$$

Đặt $$u_n = \dfrac{x_n}{2n + 1}$$ ($$n \ge 1$$), ta có $$u_1 = 2$$ và

$$u_{n+1} = u_n + 12\left(\dfrac{1}{n + 1} - \dfrac{1}{2n + 1} - \dfrac{1}{2n + 3}\right).$$

Cộng theo vế từ $$k = 1$$ đến $$n - 1$$ thu được $$u_n = u_1 + 12S_n = 2 + 12S_n$$, trong đó:

$$S_n = \left(\dfrac{1}{2} + \dfrac{1}{3} + \cdots + \dfrac{1}{n}\right) - 2\left(\dfrac{1}{3} + \dfrac{1}{5} + \cdots + \dfrac{1}{2n - 1}\right) + \dfrac{1}{3} - \dfrac{1}{2n + 1}.$$

Sử dụng đồng nhất thức

$$\dfrac{1}{2} + \dfrac{1}{3} + \cdots + \dfrac{1}{n} = 1 + 2\left(\dfrac{1}{3} + \dfrac{1}{5} + \cdots + \dfrac{1}{2n - 1}\right) - 2\left(\dfrac{1}{n + 1} + \dfrac{1}{n + 2} + \cdots + \dfrac{1}{2n}\right),$$

ta rút gọn được:

$$S_n = \dfrac{4}{3} - \dfrac{1}{2n + 1} - 2\left(\dfrac{1}{n + 1} + \dfrac{1}{n + 2} + \cdots + \dfrac{1}{2n}\right).$$

Vì $$\lim_{n \to +\infty}\dfrac{1}{2n + 1} = 0$$ và theo tổng tích phân:

$$\lim_{n \to +\infty}\sum_{k=1}^{n}\dfrac{1}{n + k} = \lim_{n \to +\infty}\dfrac{1}{n}\sum_{k=1}^{n}\dfrac{1}{1 + \dfrac{k}{n}} = \int_0^1 \dfrac{1}{1 + x}\,dx = \left.\ln(1 + x)\right|_0^1 = \ln 2,$$

nên $$\lim_{n \to +\infty} S_n = \dfrac{4}{3} - 2\ln 2$$ và $$\lim_{n \to +\infty} u_n = 18 - 24\ln 2$$. Suy ra:

$$\lim_{n \to +\infty} y_n = \lim_{n \to +\infty}\dfrac{x_n}{n} = \lim_{n \to +\infty}\left(2 + \dfrac{1}{n}\right)u_n = 36 - 48\ln 2.$$

*Nhận xét.* Tuyên dương các bạn có lời giải đúng đến từ An Giang, Nghệ An, Hà Tĩnh và Đồng Tháp.

*Người chấm bài:* **HOÀNG NGỌC MINH**

## Bài T11/580

**Đề bài.** Với $$n$$ là số nguyên dương, tính tổng sau (theo $$n$$):

$$T_n = \sum_{\substack{i, j, k, l \in \mathbb{N} \\ i + j + 2(k + l) = n}} \dfrac{(i + j + k + l)!}{i!\,j!\,k!\,l!}.$$

**Lời giải** (dựa theo ý tưởng đa số các bạn). Dùng các đồng nhất thức $$C_{n-1}^k + C_{n-1}^{k-1} = C_n^k$$ và $$\sum_{k=0}^{n} C_n^k = 2^n$$. Đặt $$i + j = u$$, $$k + l = v$$ ($$u, v \in \mathbb{N}$$), ta biến đổi:

$$T_n = \sum_{\substack{i, j, k, l \in \mathbb{N} \\ i + j + 2(k + l) = n}} \left(\dfrac{(u + v)!}{u!\,v!} \cdot \dfrac{u!}{i!\,j!} \cdot \dfrac{v!}{k!\,l!}\right) = \sum_{\substack{u, v \in \mathbb{N} \\ u + 2v = n}} C_{u+v}^u \cdot 2^u \cdot 2^v.$$

Ta có $$T_1 = 2$$, $$T_2 = 6$$ và với mọi $$n \ge 1$$:

$$T_{n+2} = \sum_{\substack{u, v \in \mathbb{N} \\ u + 2v = n + 2}} \left(C_{u+v-1}^u + C_{u+v-1}^{u-1}\right)2^{u+v}$$

$$= \sum_{\substack{u, v \in \mathbb{N} \\ u + 2(v - 1) = n}} 2\,C_{u+(v-1)}^u 2^{u+(v-1)} + \sum_{\substack{u, v \in \mathbb{N} \\ (u - 1) + 2v = n + 1}} 2\,C_{(u-1)+v}^{u-1} 2^{(u-1)+v} = 2T_n + 2T_{n+1}.$$

Phương trình đặc trưng $$\lambda^2 - 2\lambda - 2 = 0$$ có hai nghiệm $$\lambda_{1,2} = 1 \pm \sqrt{3}$$, từ điều kiện đầu $$T_1 = 2, T_2 = 6$$ ta tìm được:

$$T_n = \dfrac{3 + \sqrt{3}}{6}(1 + \sqrt{3})^n + \dfrac{3 - \sqrt{3}}{6}(1 - \sqrt{3})^n, \qquad n = 1, 2, \ldots$$

*Nhận xét.* Tuyên dương các bạn có lời giải đúng đến từ Đà Nẵng, Hà Tĩnh và Lâm Đồng.

*Người chấm bài:* **NGUYỄN VĂN MẬU**

## Bài T12/580

**Đề bài.** Cho tứ giác $$ABCD$$. Các điểm $$M, N$$ theo thứ tự thuộc $$AC, BD$$ sao cho $$\dfrac{\overline{MA}}{\overline{MC}} = \dfrac{\overline{NB}}{\overline{ND}} \ne 0$$. $$O$$ là giao điểm của $$AN$$ và $$BM$$; $$CO, DO$$ theo thứ tự cắt $$AB$$ tại $$P, Q$$ ($$A, B, P, Q$$ đôi một phân biệt). Đường tròn ngoại tiếp các tam giác $$OAP$$ và $$OBQ$$ cắt nhau tại $$G$$ khác $$O$$. Chứng minh rằng $$OG$$ chia đôi đoạn $$CD$$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/584/figures/art07-fig04.svg' | relative_url }}" alt="Hình minh họa Bài T12/580">
  <figcaption>Hình 1 — Bài T12/580</figcaption>
</figure>

**Lời giải.** Ký hiệu $$S[ABC]$$ là diện tích đại số của tam giác $$ABC$$. Ta sử dụng hai bổ đề:

- *Bổ đề 1.* Cho $$\triangle ABC$$ và điểm $$O$$ không thuộc $$AB, AC$$; $$M = AO \cap BC$$. Khi đó $$\dfrac{S[OAB]}{S[OAC]} = \dfrac{\overline{MB}}{\overline{MC}}$$.
- *Bổ đề 2.* Cho $$\triangle OAB$$; các điểm $$A', B'$$ khác $$O$$ lần lượt thuộc $$OA, OB$$. Khi đó $$\dfrac{S[OAB]}{S[OA'B']} = \dfrac{\overline{OA} \cdot \overline{OB}}{\overline{OA'} \cdot \overline{OB'}}$$. (Chứng minh trực tiếp từ Bổ đề 1 qua tỉ số trung gian $$S[OA'B]$$.)

Trở lại bài toán T12. Gọi $$H$$ là trung điểm $$CD$$; $$R = OH \cap AB$$. Theo Bổ đề 1 và giả thiết $$\dfrac{\overline{MA}}{\overline{MC}} = \dfrac{\overline{NB}}{\overline{ND}}$$:

$$\dfrac{S[OAB]}{S[OCB]} = \dfrac{\overline{MA}}{\overline{MC}} = \dfrac{\overline{NB}}{\overline{ND}} = \dfrac{S[OBA]}{S[ODA]} = -\dfrac{S[OAB]}{S[ODA]} \implies S[OCB] = -S[ODA]. \qquad (1)$$

Lại theo Bổ đề 1 và $$(1)$$, suy ra:

$$\dfrac{\overline{PB}}{\overline{QA}} = \dfrac{S[OPB]}{S[OQA]} = -\dfrac{S[ODA]}{S[OQA]} \cdot \dfrac{S[OPB]}{S[OCB]} = -\dfrac{\overline{OD}}{\overline{OQ}} \cdot \dfrac{\overline{OP}}{\overline{OC}}. \qquad (2)$$

Chú ý $$H$$ là trung điểm $$CD$$ nên $$\dfrac{\overline{HD}}{\overline{HC}} = -1$$, áp dụng Bổ đề 1 và Bổ đề 2:

$$\dfrac{\overline{RP}}{\overline{RQ}} = -\dfrac{\overline{RP}}{\overline{RQ}} \cdot \dfrac{\overline{HD}}{\overline{HC}} = -\dfrac{S[ORP]}{S[OHC]} \cdot \dfrac{S[OHD]}{S[ORQ]} = -\dfrac{\overline{OP} \cdot \overline{OR}}{\overline{OH} \cdot \overline{OC}} \cdot \dfrac{\overline{OH} \cdot \overline{OD}}{\overline{OR} \cdot \overline{OQ}} = -\dfrac{\overline{OP} \cdot \overline{OD}}{\overline{OC} \cdot \overline{OQ}}. \qquad (3)$$

Kết hợp $$(2)$$ và $$(3)$$, theo tính chất dãy tỉ số bằng nhau:

$$\dfrac{\overline{RP}}{\overline{RQ}} = \dfrac{\overline{PB}}{\overline{QA}} = \dfrac{\overline{RP} + \overline{PB}}{\overline{RQ} + \overline{QA}} = \dfrac{\overline{RB}}{\overline{RA}} \implies \overline{RA} \cdot \overline{RP} = \overline{RB} \cdot \overline{RQ},$$

tức $$P_{R/(OAP)} = P_{R/(OBQ)}$$. Vậy $$R$$ thuộc trục đẳng phương $$OG$$ của $$(OAP)$$ và $$(OBQ)$$, nên $$OG$$ đi qua $$H$$ (chia đôi $$CD$$).

*Nhận xét.* Bài toán khó, chỉ có ba bạn giải đúng và đều dùng công cụ diện tích: Vũ Duy Mạnh (Thanh Hóa), Đặng Sỹ Phước Đức (Hà Tĩnh) và Nguyễn Sơn Khánh (An Giang).

*Người chấm bài:* **NGUYỄN MINH HÀ**

## Bài L1/580

**Đề bài.** Một khí cầu có thể tích $$V = 336\text{ m}^3$$ và khối lượng vỏ $$m = 84\text{ kg}$$ được bơm không khí nóng tới áp suất không khí bên ngoài. Không khí nóng phải có nhiệt độ bằng bao nhiêu để khí cầu bắt đầu bay lên? Biết không khí bên ngoài có nhiệt độ $$27^\circ\text{C}$$ và áp suất $$1\text{ atm}$$; khối lượng mol của không khí ở điều kiện chuẩn là $$29 \cdot 10^{-3}\text{ kg/mol}$$.

**Lời giải.** Gọi $$\rho_1$$ và $$\rho_2$$ là khối lượng riêng của không khí ở nhiệt độ $$T_1 = 300\text{ K}$$ và nhiệt độ $$T_2$$ khi khí cầu bắt đầu bay lên. Điều kiện cân bằng:

$$F_{\text{Ác-si-mét}} = P_{\text{vỏ}} + P_{\text{khí nóng}} \implies \rho_1 g V = mg + \rho_2 g V \implies \rho_2 = \rho_1 - \dfrac{m}{V}.$$

Ở điều kiện chuẩn ($$T_0 = 273\text{ K}$$), khối lượng riêng của không khí là $$\rho_0 = \dfrac{29\text{ g}}{22{,}4\text{ L}} = 1{,}295\text{ kg/m}^3$$. Do khối lượng riêng tỉ lệ nghịch với nhiệt độ tuyệt đối khi áp suất không đổi:

$$\rho_1 = \dfrac{T_0}{T_1}\rho_0 \approx 1{,}178\text{ kg/m}^3 \implies \rho_2 = 1{,}178 - \dfrac{84}{336} = 0{,}928\text{ kg/m}^3.$$

Từ $$\rho_2 = \dfrac{T_0}{T_2}\rho_0$$ suy ra:

$$T_2 = \dfrac{T_0\rho_0}{\rho_2} = \dfrac{273 \cdot 1{,}295}{0{,}928} \approx 381\text{ K}, \qquad t_2 \approx 108^\circ\text{C}.$$

*Nhận xét.* Chúc mừng các bạn giải đúng đến từ Hà Tĩnh, Hưng Yên, Lâm Đồng và Đồng Tháp.

*Người chấm bài:* **NGUYỄN XUÂN QUANG**

## Bài L2/580

**Đề bài.** Một mẫu chất phóng xạ có chu kỳ bán rã $$T_1 = 2$$ ngày, gồm $$6{,}4 \cdot 10^{11}$$ hạt nhân nguyên tử. Một mẫu chất phóng xạ khác có chu kỳ bán rã $$T_2 = 3$$ ngày, gồm $$8 \cdot 10^{10}$$ hạt nhân nguyên tử. Sau bao nhiêu ngày số hạt nhân nguyên tử chưa phóng xạ của hai mẫu đó bằng nhau?

**Lời giải.** Tại thời điểm $$t$$, hai mẫu có số hạt nhân còn lại bằng nhau ($$N_1 = N_2$$):

$$N_{01}\cdot 2^{-\frac{t}{T_1}} = N_{02}\cdot 2^{-\frac{t}{T_2}} \implies 2^{-\frac{t}{T_1} + \frac{t}{T_2}} = \dfrac{N_{02}}{N_{01}} = \dfrac{8 \cdot 10^{10}}{6{,}4 \cdot 10^{11}} = \dfrac{1}{8} = 2^{-3}$$

$$\implies t\left(\dfrac{1}{T_1} - \dfrac{1}{T_2}\right) = 3 \implies t = \dfrac{3}{\dfrac{1}{2} - \dfrac{1}{3}} = 18 \text{ (ngày)}.$$

Vậy sau $$18$$ ngày hai mẫu có số hạt nhân còn lại bằng nhau.

*Nhận xét.* Chúc mừng các bạn giải đúng đến từ TP. Hồ Chí Minh, Hà Tĩnh, Đồng Tháp, An Giang và Lâm Đồng.

*Người chấm bài:* **ĐINH THỊ THÁI QUỲNH**
