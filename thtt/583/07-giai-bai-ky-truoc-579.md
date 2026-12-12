---
layout: thtt_article
title: "Giải bài kỳ trước (Kỳ 579 — T1–T12, L1–L2)"
slug: "giai-bai-ky-truoc-579"
section: "Giải bài kỳ trước"
author: "Nhiều tác giả"
issue: 583
month: 1
year: 2026
magazine_pages: "23–31"
pages: "23–31"
lang: vi
permalink: /thtt/583/giai-bai-ky-truoc-579/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/583/photos/sec-giai-bai-ky-truoc.webp' | relative_url }}" alt="Chuyên mục Giải bài kỳ trước">
</figure>

## Bài T1/579

*Tìm số nguyên tố $$p$$ để số $$\dfrac{3^p + 2026(p - 1)}{2025}$$ là một số chính phương.*

**Lời giải.** Với $$p = 2$$ thì $$\dfrac{3^2 + 2026(2 - 1)}{2025} = \dfrac{2035}{2025}$$ không là số nguyên.

Xét số nguyên tố $$p > 2$$ (nên $$p$$ lẻ). Chú ý bình phương của một số lẻ chia cho $$4$$ dư $$1$$ vì $$(2n + 1)^2 = 4(n^2 + n) + 1$$.

Giả sử $$\dfrac{3^p + 2026(p - 1)}{2025} = a^2$$ ($$a \in \mathbb{Z}$$), suy ra $$3^p + 2026(p - 1) = (45a)^2$$ $$(*)$$. Vì $$p$$ lẻ nên $$2026(p - 1)$$ chia hết cho $$4$$, còn $$3^p$$ lẻ nên vế trái $$(*)$$ lẻ, kéo theo $$45a$$ lẻ và $$(45a)^2 \equiv 1 \pmod{4}$$.

Mặt khác đặt $$p = 2m + 1$$ ($$m \in \mathbb{N}^*$$), ta có $$3^p = 3 \cdot 9^m = 3(4 \cdot 2 + 1)^m \equiv 3 \pmod{4}$$. Suy ra vế trái $$(*)$$ chia cho $$4$$ dư $$3$$, mâu thuẫn. Vậy không tồn tại số nguyên tố $$p$$ thỏa mãn.

*Tác giả lời giải: Nguyễn Việt Hải. (Các bạn giải đúng: Lê Như Quỳnh, Lê Văn Minh, Trần Văn Phụng).*

## Bài T2/579

*Tìm chữ số tận cùng của số $$A = 1^1 + 2^2 + 3^3 + \cdots + 2025^{2025}$$.*

**Lời giải.** Chia $$A$$ thành $$203$$ nhóm: $$202$$ nhóm đầu mỗi nhóm gồm $$10$$ số hạng liên tiếp (từ $$10k + 1$$ đến $$10k + 10$$) và nhóm thứ $$203$$ gồm $$5$$ số hạng cuối ($$2021^{2021}$$ đến $$2025^{2025}$$).

Trong mỗi nhóm $$10$$ số hạng, chữ số tận cùng lần lượt là $$1; 4; 7; 6; 5; 6; 3; 6; 9; 0$$, có tổng là $$47$$ (tận cùng là $$7$$). Nhóm cuối có chữ số tận cùng lần lượt là $$1; 4; 7; 6; 5$$, tổng là $$23$$ (tận cùng là $$3$$). Do đó chữ số tận cùng của $$A$$ là chữ số tận cùng của $$202 \cdot 7 + 3 = 1417$$, tức là $$7$$.

*Tác giả lời giải: Trần Thị Kim Thanh. (Tuyên dương các bạn có lời giải tốt ở Hà Nội, Phú Thọ, Quảng Ngãi, Nghệ An).*

## Bài T3/579

*Tìm tất cả các cặp số tự nhiên $$(a, b)$$ thỏa mãn $$(a + b + 2)(a^2 + b^2 + 2)(a^4 + b^4 + 2)$$ là lũy thừa với số mũ nguyên dương của một số nguyên tố.*

**Lời giải.** Giả sử $$(a + b + 2)(a^2 + b^2 + 2)(a^4 + b^4 + 2) = p^n$$ $$(*)$$ với $$p$$ nguyên tố, $$n \in \mathbb{N}^*$$. Tồn tại $$x, y, z \in \mathbb{N}^*$$ sao cho $$a + b + 2 = p^x$$, $$a^2 + b^2 + 2 = p^y$$, $$a^4 + b^4 + 2 = p^z$$ và $$z \ge y \ge x \ge 1$$.

Từ $$p^x \mid p^y$$ ta có $$(a^2 + b^2 + 2) \vdots (a + b + 2)$$, biến đổi:

$$(a + b)^2 - 4 - 2(ab - 3) = (a + b - 2)(a + b + 2) - 2(ab - 3) \Rightarrow 2(ab - 3) \vdots (a + b + 2) \quad (1).$$

Tương tự từ $$p^y \mid p^z$$ có $$2(a^2 b^2 - 3) \vdots (a^2 + b^2 + 2)$$, suy ra $$2(a^2 b^2 - 3) \vdots (a + b + 2)$$, tức $$[2(ab - 3)(ab + 3) + 12] \vdots (a + b + 2)$$ $$(2)$$. Từ $$(1)$$ và $$(2)$$ suy ra $$12 \vdots p^x$$.

- *Xét $$p = 2$$:*
  - $$x = 1 \Rightarrow a + b + 2 = 2 \Rightarrow a = b = 0$$, thay vào $$(*)$$ được $$2^n = 8 \Rightarrow n = 3$$ (thỏa mãn).
  - $$x = 2 \Rightarrow a + b = 2$$: nếu $$a = b = 1$$ thì $$2^n = 64 \Rightarrow n = 6$$ (thỏa mãn); nếu $$(a, b) \in \{(0, 2), (2, 0)\}$$ thì $$2^n = 432$$ (loại).
- *Xét $$p = 3$$:* $$x = 1 \Rightarrow a + b = 1$$, nên $$(a, b) \in \{(0, 1), (1, 0)\}$$, thay vào $$(*)$$ được $$3^n = 27 \Rightarrow n = 3$$ (thỏa mãn).
- *Xét $$p \ge 5$$:* vô lí vì $$12 \not\vdots p^x$$.

Vậy $$(a; b) \in \{(0; 0), (1; 1), (0; 1), (1; 0)\}$$.

*Tác giả lời giải: Nguyễn Anh Dũng. (Ghi nhận nhiều bạn giải đúng ở Nghệ An, Hà Tĩnh, Thanh Hóa).*

## Bài T4/579

*Cho tam giác $$ABC$$ cân tại $$A$$, $$O$$ là trung điểm của $$BC$$. Trên cạnh $$AB$$ lấy điểm $$D$$, trên cạnh $$AC$$ lấy điểm $$E$$ sao cho $$\widehat{DOE} = \widehat{ABC}$$. Đặt $$AB = b$$, $$BC = 2a$$ ($$b > a > 0$$). Tìm giá trị nhỏ nhất của đoạn thẳng $$DE$$.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/583/figures/art07-fig01.svg' | relative_url }}" alt="Hình vẽ Bài T4/579">
</figure>

Vì $$\widehat{ABC} = \widehat{DOE}$$ nên $$\widehat{BDO} = 180^\circ - \widehat{DOB} - \widehat{DBO} = \widehat{EOC}$$, suy ra $$\triangle BDO \sim \triangle COE$$ (g.g). Dẫn tới $$\dfrac{OD}{EO} = \dfrac{BD}{CO} = \dfrac{BD}{OB} \Rightarrow \dfrac{OD}{BD} = \dfrac{OE}{OB}$$, từ đó $$\triangle DOE \sim \triangle DBO$$ (c.g.c), suy ra $$\triangle ODE \sim \triangle BDO \sim \triangle COE$$.

Suy ra $$\widehat{ODE} = \widehat{ODB}$$ và $$\widehat{OED} = \widehat{OEC}$$. Hạ $$OG, OH, OI$$ lần lượt vuông góc với $$AB, DE, AC$$. Khi đó $$\triangle DGO = \triangle DHO$$ và $$\triangle EHO = \triangle EIO$$ (g.c.g), nên $$DE = DG + EI$$ $$(1)$$.

Trong tam giác vuông $$AOB$$ có đường cao $$OG$$, ta có $$BG = \dfrac{BO^2}{BA} = \dfrac{a^2}{b} = CI$$ $$(2)$$. Hơn nữa từ $$\triangle BDO \sim \triangle COE$$ có $$BD \cdot CE = a^2$$, suy ra $$BD + CE \ge 2\sqrt{BD \cdot CE} = 2a$$ $$(3)$$. Từ $$(1), (2), (3)$$:

$$DE = DG + EI = BD + CE - 2BG \ge 2a - \frac{2a^2}{b} = \frac{2a(b - a)}{b}.$$

Đẳng thức xảy ra khi $$BD = CE = a$$. Vậy $$\min DE = \dfrac{2a(b - a)}{b}$$.

*Tác giả lời giải: Nguyễn Thanh Hồng. (Các bạn có lời giải tốt: Lưu Minh Vĩ, Nguyễn Mai Trâm, Trương Mỹ Linh).*

## Bài T5/579

*Cho $$a, b, c$$ là độ dài ba cạnh của một tam giác và thỏa mãn $$a^2 + b^2 + c^2 = 1$$. Chứng minh rằng:*

$$\frac{1}{a + b - c} + \frac{1}{b + c - a} + \frac{1}{c + a - b} \ge 3\sqrt{3}.$$

**Lời giải.** Theo bất đẳng thức Bunyakovsky ta có $$(a + b + c)^2 \le 3(a^2 + b^2 + c^2) = 3$$, suy ra $$0 < a + b + c \le \sqrt{3}$$ $$(1)$$. Do $$a, b, c$$ là ba cạnh tam giác nên $$a + b - c > 0$$, $$b + c - a > 0$$, $$c + a - b > 0$$. Áp dụng bất đẳng thức Schwarz và $$(1)$$:

$$\frac{1}{a + b - c} + \frac{1}{b + c - a} + \frac{1}{c + a - b} \ge \frac{(1 + 1 + 1)^2}{(a + b - c) + (b + c - a) + (c + a - b)} = \frac{9}{a + b + c} \ge \frac{9}{\sqrt{3}} = 3\sqrt{3}.$$

Dấu bằng xảy ra khi $$a = b = c = \dfrac{1}{\sqrt{3}}$$.

*Tác giả lời giải: Trần Hữu Nam. (Tuyên dương nhiều bạn giải đúng ở Nghệ An, Phú Thọ, Hà Tĩnh, Hà Nội, TP. Hồ Chí Minh, Thanh Hóa, An Giang và Cộng hòa Áo).*

## Bài T6/579

*Giải phương trình trên tập số thực:*

$$(x^3 - 4)^3 = \left(\sqrt[3]{(x^2 + 4)^2} + 4\right)^2.$$

**Lời giải.** Điều kiện $$x^3 - 4 > 0 \Leftrightarrow x > \sqrt[3]{4}$$. Đặt $$y = \sqrt{x^3 - 4} > 0$$ và $$z = \sqrt[3]{x^2 + 4} > 0$$. Phương trình trở thành $$(y^2)^3 = (z^2 + 4)^2 \Leftrightarrow y^3 = z^2 + 4$$. Ta thu được hệ hoán vị vòng quanh:

$$\begin{cases} x^3 = y^2 + 4 \\ y^3 = z^2 + 4 \\ z^3 = x^2 + 4. \end{cases}$$

- *Cách 1:* Giả sử $$x = \max(x, y, z)$$. Từ $$x \ge y \Rightarrow x^3 \ge y^3 \Rightarrow y^2 + 4 \ge z^2 + 4 \Rightarrow y \ge z$$; tương tự $$z \ge x$$, suy ra $$x = y = z$$. Thay vào hệ được $$x^3 = x^2 + 4 \Leftrightarrow (x - 2)(x^2 + x + 2) = 0 \Leftrightarrow x = 2$$ (thỏa mãn).
- *Cách 2:* Xét hàm $$f(t) = t^2 + 4$$ đồng biến trên $$(0; +\infty)$$. Hệ viết thành $$f(y) = x^3, f(z) = y^3, f(x) = z^3$$. Nếu $$x \ge y$$ thì $$f(x) \ge f(y) \Rightarrow z^3 \ge x^3 \Rightarrow z \ge x \Rightarrow f(z) \ge f(x) \Rightarrow y \ge z$$, nên $$x = y = z = 2$$.

Vậy phương trình có nghiệm duy nhất $$x = 2$$.

*Tác giả lời giải: Phạm Thị Bạch Ngọc. (Tuyên dương các bạn có lời giải tốt ở Phú Thọ, Hưng Yên, Hà Nội, Hà Tĩnh, Nghệ An, Quảng Trị, Vĩnh Long, An Giang, Lâm Đồng, TP. Hồ Chí Minh).*

## Bài T7/579

*Cho các số thực $$x, y$$ thỏa mãn $$\sqrt{\dfrac{x}{y}} + \sqrt{\dfrac{y}{x}} = \sqrt{x - y}$$. Tìm giá trị nhỏ nhất của $$S = \lvert x + y \rvert$$.*

**Lời giải.** Từ giả thiết suy ra $$x, y$$ cùng dấu ($$xy > 0$$) và $$x - y = \dfrac{x}{y} + \dfrac{y}{x} + 2 = \dfrac{(x + y)^2}{xy}$$ $$(1)$$. Áp dụng bất đẳng thức Cauchy cho ba số dương $$2xy, 2xy, (x - y)^2$$:

$$2xy \cdot 2xy \cdot (x - y)^2 \le \left(\frac{2xy + 2xy + (x - y)^2}{3}\right)^3 = \frac{(x + y)^6}{27} \quad (2).$$

Từ $$(1)$$ và $$(2)$$ suy ra $$4(x + y)^4 \le \dfrac{(x + y)^6}{27} \Leftrightarrow (x + y)^2 \ge 108$$, hay $$S = \lvert x + y \rvert \ge 6\sqrt{3}$$.

Dấu bằng xảy ra khi $$x = 3 + 3\sqrt{3}$$, $$y = -3 + 3\sqrt{3}$$ (hoặc $$x = 3 - 3\sqrt{3}, y = -3 - 3\sqrt{3}$$). Vậy $$\min S = 6\sqrt{3}$$.

*Tác giả lời giải: Hoàng Ngọc Minh. (Tuyên dương các bạn có lời giải tốt ở Hưng Yên, TP. Hồ Chí Minh, Hà Tĩnh, Tây Ninh, Vĩnh Long, An Giang).*

## Bài T8/579

*Cho tam giác $$ABC$$ nội tiếp đường tròn $$(O)$$, $$P$$ là điểm bất kỳ trên $$(O)$$. Chứng minh rằng:*

$$2(a^4 PA^4 + b^4 PB^4 + c^4 PC^4) = \left((a^2 + b^2 + c^2) PL^2 + \frac{3a^2 b^2 c^2}{a^2 + b^2 + c^2}\right)^2,$$

*trong đó $$a = BC, b = CA, c = AB$$ và $$L$$ là điểm Lemoine của $$\triangle ABC$$ ($$a^2\overrightarrow{LA} + b^2\overrightarrow{LB} + c^2\overrightarrow{LC} = \overrightarrow{0}$$).*

**Lời giải.** Theo định lí Ptolemy, tùy vị trí của $$P$$ trên các cung $$BC, CA, AB$$, ta luôn có $$(bPB + cPC - aPA)(cPC + aPA - bPB)(aPA + bPB - cPC) = 0$$. Sử dụng hằng đẳng thức $$(x + y + z)(y + z - x)(z + x - y)(x + y - z) = 2(x^2 y^2 + y^2 z^2 + z^2 x^2) - (x^4 + y^4 + z^4)$$, suy ra:

$$2(a^4 PA^4 + b^4 PB^4 + c^4 PC^4) = (a^2 PA^2 + b^2 PB^2 + c^2 PC^2)^2 \quad (1).$$

Theo công thức Leibniz với tâm tỉ cự $$L$$:

$$a^2 PA^2 + b^2 PB^2 + c^2 PC^2 = (a^2 + b^2 + c^2) PL^2 + T,$$

với $$T = a^2 LA^2 + b^2 LB^2 + c^2 LC^2$$. Cho $$P \equiv A, B, C$$ rồi nhân tương ứng với $$a^2, b^2, c^2$$ và cộng lại:

$$6a^2 b^2 c^2 = (a^2 + b^2 + c^2) T + (a^2 + b^2 + c^2) T \Rightarrow T = \frac{3a^2 b^2 c^2}{a^2 + b^2 + c^2} \quad (2).$$

Từ $$(1)$$ và $$(2)$$ suy ra điều phải chứng minh.

*Nhận xét:* Khi $$\triangle ABC$$ đều nội tiếp $$(O; R)$$ ta thu được kết quả đẹp $$PA^4 + PB^4 + PC^4 = 18R^4$$.

*Tác giả lời giải: Nguyễn Văn Linh. (Các bạn giải đúng ở Tây Ninh, Hà Tĩnh, Lâm Đồng, Hưng Yên, TP. Hồ Chí Minh).*

## Bài T9/579

*Cho $$a, b$$ là hai số thực dương và $$\alpha \ne \dfrac{\pi}{2} + k\pi$$, $$\beta \ne k\pi$$ ($$k \in \mathbb{Z}$$) thỏa mãn $$a \sin\alpha \sin\beta - b \cos\alpha \cos\beta = 0$$. Tìm giá trị nhỏ nhất của biểu thức:*

$$P = (a^2 + b^2)\left(\frac{1}{a \sin^2\alpha + b \cos^2\alpha} + \frac{1}{a \sin^2\beta + b \cos^2\beta}\right).$$

**Lời giải** *(theo bạn Lê Minh Mạnh, 11 Toán 1, THPT chuyên Hà Tĩnh)*. Từ giả thiết suy ra $$\tan\alpha = \dfrac{b}{a}\cot\beta$$. Biến đổi:

$$\frac{1}{a \sin^2\alpha + b \cos^2\alpha} + \frac{1}{a \sin^2\beta + b \cos^2\beta} = \frac{1 + \tan^2\alpha}{a\tan^2\alpha + b} + \frac{1 + \cot^2\beta}{a + b\cot^2\beta}$$

$$= \frac{a^2 + b^2\cot^2\beta}{ab(a + b\cot^2\beta)} + \frac{1 + \cot^2\beta}{a + b\cot^2\beta} = \frac{(a + b)(a + b\cot^2\beta)}{ab(a + b\cot^2\beta)} = \frac{1}{a} + \frac{1}{b}.$$

Do đó $$P = (a^2 + b^2)\left(\dfrac{1}{a} + \dfrac{1}{b}\right) = \dfrac{(a + b)(a^2 + b^2)}{ab}$$. Đặt $$b = ka$$ ($$k > 0$$) thì $$P = \dfrac{a(k + 1)(k^2 + 1)}{k}$$. Cố định $$k$$ và cho $$a \to 0^+$$ thì $$\lim_{a \to 0^+} P = 0$$, mà $$P > 0$$ với mọi $$a, b > 0$$, nên $$P$$ **không có giá trị nhỏ nhất**.

*Nhận xét (Như Hoàng):* Vì đề bài không cho $$a, b$$ cố định nên nhiều bạn đã nhầm khi kết luận $$\min P = 2(a + b)$$ hoặc coi $$P$$ là hằng số. Chỉ có bạn Lê Minh Mạnh có lời giải chặt chẽ.

## Bài T10/579

*Hãy tìm số tự nhiên lẻ $$n$$ nhỏ nhất sao cho số $$M = p^8 + np^4 + \dfrac{n^2 - 1}{4}$$ có ít nhất $$4$$ ước nguyên tố phân biệt (với $$p$$ là số nguyên tố bất kỳ).*

**Lời giải.** Đặt $$n = 2k + 1$$ ($$k \in \mathbb{N}$$). Dễ thấy $$M = (p^4 + k)(p^4 + k + 1)$$ luôn chẵn (có ước nguyên tố $$2$$).

Với $$k \in \{0, 1, 2, 3\}$$ và $$p = 2$$, trực tiếp kiểm tra thấy $$M$$ có ít hơn $$4$$ ước nguyên tố phân biệt. Do đó $$k \ge 4$$, tức $$n \ge 9$$.

Xét $$n = 9$$ ($$k = 4$$): $$M = (p^4 + 4)(p^4 + 5) = (p^2 + 2p + 2)(p^2 - 2p + 2)(p^4 + 5)$$.
- Với $$p = 2$$: $$M$$ có $$4$$ ước nguyên tố là $$2, 3, 5, 7$$.
- Với $$p = 3$$: $$M$$ có $$4$$ ước nguyên tố là $$2, 5, 17, 43$$.
- Với $$p > 3$$: $$p$$ lẻ và $$3 \nmid p$$ nên $$p^4 + 5$$ chia hết cho cả $$2$$ và $$3$$. Hơn nữa dễ kiểm tra từng cặp trong ba số $$p^2 + 2p + 2$$, $$p^2 - 2p + 2$$, $$p^4 + 5$$ đều nguyên tố cùng nhau (dùng thuật toán Euclid) và $$p^2 \pm 2p + 2 > 1$$ không chia hết cho $$2$$ hay $$3$$. Vậy $$M$$ có ít nhất $$4$$ ước nguyên tố phân biệt.

Kết luận: $$n = 9$$ là giá trị nhỏ nhất cần tìm.

*Tác giả lời giải: Nguyễn Văn Mậu. (Tuyên dương các bạn giải đúng ở An Giang, Cần Thơ, Hà Tĩnh, TP. Hồ Chí Minh, Lâm Đồng, Nghệ An, Quảng Trị, Vĩnh Long).*

## Bài T11/579

*Tìm tất cả các số thực $$x, y, z$$ thỏa mãn hệ phương trình:*

$$\begin{cases} [x] + \{y\} = z \\ [y] + \{z\} = x \\ [z] + \{x\} = y, \end{cases}$$

*trong đó $$[x]$$ là phần nguyên và $$\{x\}$$ là phần phân của $$x$$.*

**Lời giải.** Vì $$t = [t] + \{t\}$$, hệ tương đương với:

$$\begin{cases} [x] - [z] = \{z\} - \{y\} \quad (1) \\ [y] - [x] = \{x\} - \{z\} \quad (2) \\ [z] - [y] = \{y\} - \{x\} \quad (3). \end{cases}$$

Từ $$0 \le \{z\}, \{y\} < 1$$ suy ra $$-1 < \{z\} - \{y\} < 1$$. Mà $$[x] - [z] \in \mathbb{Z}$$ nên từ $$(1)$$ suy ra $$[x] = [z]$$ và $$\{z\} = \{y\}$$. Tương tự từ $$(2), (3)$$ suy ra $$[x] = [y] = [z]$$ và $$\{x\} = \{y\} = \{z\}$$, tức $$x = y = z \in \mathbb{R}$$. Vậy nghiệm của hệ là $$(a, a, a)$$ với $$a \in \mathbb{R}$$.

*Tác giả lời giải: Tạ Duy Phượng. (Tuyên dương nhiều bạn giải đúng ở An Giang, Cần Thơ, Hà Tĩnh, Hưng Yên, Lâm Đồng, Nghệ An, TP. Hồ Chí Minh, Vĩnh Long).*

## Bài T12/579

*Cho tam giác $$ABC$$ nhọn ($$AB < AC$$) nội tiếp đường tròn $$(O)$$, đường cao $$AD$$. Gọi $$M$$ là trung điểm $$BC$$, hai tiếp tuyến của $$(O)$$ tại $$B, C$$ cắt nhau tại $$I$$. Tia đối của tia $$DA$$ cắt đường tròn đường kính $$BC$$ tại $$T$$. Tia $$TM$$ cắt đường tròn $$(I, IB)$$ tại điểm $$X$$.*
a) *Chứng minh $$A, O, X$$ thẳng hàng.*
b) *Đường tròn $$(XMB)$$ cắt đoạn $$AB$$ tại $$E$$, đường tròn $$(XMC)$$ cắt đoạn $$AC$$ tại $$F$$. Chứng minh hai đường tròn $$(AEF)$$ và $$(I, IB)$$ tiếp xúc nhau.*

**Lời giải** *(theo bạn Nguyễn Viết Thế Tài, 11T1, THPT chuyên Hà Tĩnh)*.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/583/figures/art07-fig02.svg' | relative_url }}" alt="Hình vẽ Bài T12/579">
</figure>

a) Gọi $$X', Y$$ là giao điểm của $$AO$$ với cung $$BC$$ chứa $$X$$ và cung $$BC$$ không chứa $$X$$ của đường tròn $$(I, IB)$$; $$T'$$ là giao điểm của tia $$X'M$$ với đường tròn đường kính $$BC$$.

Ta có $$\dfrac{AO}{T'M} = \dfrac{BO}{BM} = \dfrac{1}{\sin\widehat{BOM}} = \dfrac{1}{\sin A}$$. Mặt khác $$OX' \cdot OY = OC^2 = OM \cdot OI$$, nên $$\triangle OX'M \sim \triangle OIY$$, suy ra $$\dfrac{OX'}{X'M} = \dfrac{OI}{IY} = \dfrac{OI}{IC} = \dfrac{1}{\sin\widehat{IOC}} = \dfrac{1}{\sin A}$$.

Do đó $$\dfrac{AO}{T'M} = \dfrac{OX'}{MX'}$$, suy ra $$AT' \parallel OM \Rightarrow AT' \perp BC$$, nên $$T' \equiv T$$ và $$X' \equiv X$$, tức $$A, O, X$$ thẳng hàng.

b) Gọi $$xy$$ là tiếp tuyến tại $$X$$ của $$(I, IB)$$. Vì $$BMXE, CMXF$$ nội tiếp nên:

$$\widehat{EAF} + \widehat{EXF} = \widehat{A} + (360^\circ - \widehat{EXM} - \widehat{FXM}) = \widehat{A} + \widehat{B} + \widehat{C} = 180^\circ,$$

suy ra tứ giác $$AEXF$$ nội tiếp $$(1)$$. Vì $$OB, OC$$ tiếp xúc với $$(I, IB)$$ nên tứ giác $$XBYC$$ điều hòa, kết hợp $$MB = MC$$ cho $$\widehat{YXB} = \widehat{MXC}$$. Từ đó:

$$\widehat{EXB} = 180^\circ - \widehat{AXE} - \widehat{YXB} = 180^\circ - \widehat{AFE} - \widehat{MXC} = 180^\circ - \widehat{AFE} - \widehat{MFC} = \widehat{EFM}.$$

Suy ra $$\widehat{EXx} = \widehat{EXB} - \widehat{xXB} = \widehat{EFM} - \widehat{XCM} = \widehat{EFM} - \widehat{XFM} = \widehat{EFX}$$ $$(2)$$. Từ $$(1)$$ và $$(2)$$ suy ra $$xy$$ tiếp xúc với $$(AEF)$$ tại $$X$$, do đó $$(AEF)$$ và $$(I, IB)$$ tiếp xúc nhau tại $$X$$.

*Tác giả lời giải: Nguyễn Minh Hà. (Tuyên dương 10 bạn giải đúng ở Phú Thọ, Thanh Hóa, Hà Tĩnh, Lâm Đồng, Vĩnh Long, An Giang).*

## Bài L1/579

*Một nhiệt kế khí gồm hai bình giống nhau, dung tích mỗi bình là $$V$$, nối với nhau bởi ống nằm ngang dài $$l$$, tiết diện $$S$$. Trong ống có giọt thủy ngân ngăn cách không khí ở hai bình. Bình bên phải giữ ở nhiệt độ $$T_0$$. Tìm công thức phụ thuộc của nhiệt độ $$T$$ bình bên trái vào độ dời $$x$$ của giọt thủy ngân. Áp dụng với $$V = 5\text{ L}, l = 20\text{ cm}, S = 4\text{ mm}^2, T_0 = 300\text{ K}, x = 5\text{ cm}$$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/583/figures/art07-fig03.svg' | relative_url }}" alt="Hình vẽ Bài L1/579 — Nhiệt kế khí hai bình">
</figure>

**Lời giải.** Lấy gốc $$x = 0$$ tại chính giữa ống (khi nhiệt độ hai bình đều bằng $$T_0$$, áp suất $$p_0$$). Khi bình trái có nhiệt độ $$T$$, áp suất chung là $$p$$, áp dụng phương trình trạng thái cho hai lượng khí:

$$\frac{p_0\left(V + \frac{1}{2}Sl\right)}{T_0} = \frac{p\left(V + \frac{1}{2}Sl + Sx\right)}{T} \quad (1), \qquad \frac{p_0\left(V + \frac{1}{2}Sl\right)}{T_0} = \frac{p\left(V + \frac{1}{2}Sl - Sx\right)}{T_0} \quad (2).$$

Từ $$(1)$$ và $$(2)$$ suy ra:

$$T = T_0 \frac{2V + (l + 2x)S}{2V + (l - 2x)S}.$$

Thay số: $$T = 300(1 + 0{,}8 \cdot 10^{-4}) = 300{,}024\text{ K}$$. Chỉ cần độ chênh lệch $$0{,}024\text{ K}$$ giọt thủy ngân đã dịch chuyển $$5\text{ cm}$$, chứng tỏ nhiệt kế khá nhạy.

*Tác giả lời giải: Đinh Thị Thái Quỳnh. (Các bạn giải đúng: Trần Mai Anh, Nguyễn Lê Khánh Hà, Đặng Văn Lê Mạnh, Trương Khánh Toàn).*

## Bài L2/579

*Hạt nhân $${}^{210}_{84}\text{Po}$$ ban đầu đứng yên, phóng xạ $$\alpha$$ biến đổi thành hạt nhân chì. Động năng hạt $$\alpha$$ chiếm bao nhiêu phần trăm năng lượng phản ứng?*

**Lời giải.** Theo bảo toàn động lượng $$\vec{0} = \vec{p}_\alpha + \vec{p}_{\text{Pb}} \Rightarrow p_\alpha^2 = p_{\text{Pb}}^2 \Leftrightarrow 2m_\alpha W_{\text{đ}\alpha} = 2m_{\text{Pb}} W_{\text{đPb}}$$, suy ra $$\dfrac{W_{\text{đ}\alpha}}{W_{\text{đPb}}} = \dfrac{m_{\text{Pb}}}{m_\alpha} = \dfrac{206}{4} = 51{,}5$$.

Từ $$W = W_{\text{đ}\alpha} + W_{\text{đPb}}$$ suy ra:

$$\frac{W_{\text{đ}\alpha}}{W} = \frac{1}{1 + \dfrac{1}{51{,}5}} \approx 98{,}1\%.$$

*Tác giả lời giải: Nguyễn Xuân Quang. (Các bạn giải đúng ở Hà Tĩnh, TP. Hồ Chí Minh, Hưng Yên).*
