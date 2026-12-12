---
layout: thtt_article
title: "Giải bài kỳ trước (Kỳ 577 — T1–T12, L1–L2)"
slug: "giai-bai-ky-truoc-577"
section: "Giải bài kỳ trước"
author: "Nhiều tác giả"
issue: 581
month: 11
year: 2025
magazine_pages: "20–28"
pages: "20–28"
lang: vi
permalink: /thtt/581/giai-bai-ky-truoc-577/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/581/photos/sec-giai-bai.webp' | relative_url }}" alt="Chuyên mục Giải bài kỳ trước">
</figure>

### Bài T1/577

*Tìm số tự nhiên $$x$$ nhỏ nhất biết $$x$$ chia cho $$7$$ dư $$1$$, $$2x$$ chia cho $$11$$ dư $$3$$, $$3x$$ chia cho $$13$$ dư $$4$$.*

**Lời giải.** Từ giả thiết đề bài ta có $$x-1$$ chia hết cho $$7$$; $$2x-3$$ chia hết cho $$11$$; $$3x-4$$ chia hết cho $$13$$; hay là $$6x-6$$ chia hết cho $$7$$; $$6x-9$$ chia hết cho $$11$$; $$6x-8$$ chia hết cho $$13$$. Ta đi tìm số nguyên $$m$$ sao cho $$6x+m$$ chia hết cho cả ba số $$7;\; 11;\; 13$$. Số $$m$$ như thế cần có dạng:

$$m = -6 + 7t = -9 + 11u = -8 + 13v,$$

trong đó $$t, u, v$$ đều là các số nguyên.

Ta xét đẳng thức $$-6 + 7t = -8 + 13v$$ $$(*)$$, hay là $$7t + 2 = 13v$$ hay $$v = 7(2v-t) - 2$$. Chọn được $$v=5$$ và $$2v-t=1$$ thỏa mãn đẳng thức $$(*)$$, từ đó $$t = 2v-1 = 9$$, còn xét $$-6+7t = -9+11u$$, hay là $$11u = 7t+3$$, với $$t=9$$ thì $$11u=66$$, nên $$u=6$$, dẫn đến $$m = -6+7t = -9+11u = -8+13v = 57$$. Từ đó $$6x+57$$ chia hết cho cả ba số $$7, 11, 13$$, mà ba số $$7, 11, 13$$ là ba số nguyên tố nên ba số này nguyên tố cùng nhau, do đó $$6x+57$$ chia hết cho tích $$7 \cdot 11 \cdot 13 = 1001$$, hay là $$6x+57 = 1001k$$ $$(**)$$ với $$k$$ là số nguyên dương vì $$6x+57 \ge 57$$.

Ta thấy $$3(2x+19) = 1001k$$ mà $$\text{ƯCLN}(3, 1001) = 1$$ nên $$k$$ chia hết cho $$3$$, số nguyên dương $$k$$ nhỏ nhất là $$k=3$$, suy ra $$2x+19 = 1001$$, hay là $$2x = 982$$ và $$x = 491$$ là số tự nhiên nhỏ nhất thỏa mãn $$(**)$$. Thử lại cho kết quả đúng.

*Nhận xét.* Có thể thay việc xét đẳng thức $$(*)$$ đầu tiên bằng cách xét các cặp đẳng thức còn lại; một số bạn chứng tỏ $$x-1 \vdots 7$$, $$x+4 \vdots 11$$, $$x+3 \vdots 13$$, dẫn đến $$x+510 \vdots 1001$$, cũng cho kết quả đúng. — *Nguyễn Việt Hải*

### Bài T2/577

*Tìm số nguyên dương $$n$$ sao cho $$2n+9$$ là số nguyên tố và $$\dfrac{2n+1}{3n+1}$$ là bình phương của một số hữu tỷ.*

**Lời giải.** Do $$n$$ là số nguyên dương nên dễ thấy $$2n+1$$ và $$3n+1$$ cũng là các số nguyên dương. Giả sử tồn tại số nguyên dương $$n$$ để $$\dfrac{2n+1}{3n+1}$$ là bình phương của một số hữu tỉ, khi đó tồn tại hai số nguyên dương $$a$$ và $$b$$ sao cho $$(a,b) = 1$$ và:

$$\frac{2n+1}{3n+1} = \left(\frac{a}{b}\right)^2 \Leftrightarrow \frac{2n+1}{3n+1} = \frac{a^2}{b^2} \quad (1).$$

Vì $$(a,b) = 1$$ nên $$(a^2, b^2) = 1$$ $$(2)$$. Gọi $$d$$ là ước chung lớn nhất của $$2n+1$$ và $$3n+1$$ ($$d \in \mathbb{N}^*$$). Suy ra $$2n+1 \vdots d$$ và $$3n+1 \vdots d \Rightarrow [3(2n+1) - 2(3n+1)] \vdots d \Rightarrow 1 \vdots d$$. Do đó $$d=1$$ hay $$(2n+1, 3n+1) = 1$$ $$(3)$$.

Từ $$(1), (2)$$ và $$(3)$$ suy ra $$2n+1 = a^2$$ và $$3n+1 = b^2$$ $$(4)$$. Từ $$(4)$$ suy ra $$n = b^2 - a^2$$ $$(5)$$, mặt khác $$\begin{cases} 6n+3 = 3a^2 \\ 6n+2 = 2b^2 \end{cases} \Rightarrow 1 = 3a^2 - 2b^2$$ $$(6)$$. Từ $$(5)$$ và $$(6)$$ suy ra:

$$2n+9 = 2(b^2-a^2) + 9(3a^2-2b^2) = (5a)^2 - (4b)^2 = (5a-4b)(5a+4b).$$

Do $$a, b$$ nguyên dương nên $$5a-4b < 5a+4b$$, kết hợp $$2n+9$$ là số nguyên tố suy ra $$5a-4b = 1$$ hay $$b = \dfrac{5a-1}{4}$$ $$(7)$$. Thay $$(7)$$ vào $$(6)$$ ta được:

$$3a^2 - 2\left(\frac{5a-1}{4}\right)^2 = 1 \Leftrightarrow a^2 - 10a + 9 = 0 \Leftrightarrow a = 1 \text{ hoặc } a = 9.$$

- Với $$a=1$$ thì $$n=0$$ (loại).
- Với $$a=9$$ thì $$n=40$$, khi đó $$2n+9 = 89$$ là số nguyên tố, $$3n+1 = 121 = 11^2$$, $$2n+1 = 81 = 9^2$$ nên thỏa mãn.

Vậy chỉ có $$n=40$$ là số nguyên dương cần tìm. — *Trần Thị Kim Thanh*

### Bài T3/577

*Tìm tất cả các cặp số nguyên dương $$(m, n)$$ sao cho $$\dfrac{m}{n} + \dfrac{n}{m} + \dfrac{m}{n^2}$$ là một số nguyên.*

**Lời giải.** Gọi $$\text{ƯCLN}(m, n) = d$$ ($$d \in \mathbb{N}^*$$), khi đó tồn tại $$a, b \in \mathbb{N}^*$$ sao cho $$m = ad,\; n = bd$$ với $$\text{ƯCLN}(a, b) = 1$$. Ta có:

$$\frac{m}{n} + \frac{n}{m} + \frac{m}{n^2} = \frac{a}{b} + \frac{b}{a} + \frac{a}{b^2d} = \frac{a^2bd + b^3d + a^2}{ab^2d} \in \mathbb{N} \quad (1).$$

Suy ra $$(a^2bd + b^3d + a^2) \vdots b \Rightarrow a^2 \vdots b$$. Mà $$(a,b) = 1$$ nên $$b=1$$, kết hợp với $$(1)$$ ta có $$(a^2d + d + a^2) \vdots ad$$ $$(2) \Rightarrow (a^2d + d + a^2) \vdots a \Rightarrow d \vdots a$$.

Đặt $$d = ak$$ ($$k \in \mathbb{N}^*$$), kết hợp với $$(2)$$ thì được:

$$(a^3k + ak + a^2) \vdots a^2k \Rightarrow (a^2k + k + a) \vdots ak \quad (3) \Rightarrow \begin{cases} k \vdots a \\ a \vdots k \end{cases} \Rightarrow k = a.$$

Thay $$k=a$$ vào $$(3)$$, ta được $$(a^3 + 2a) \vdots a^2 \Rightarrow (a^2+2) \vdots a \Rightarrow 2 \vdots a$$. Do $$a \in \mathbb{N}^*$$ nên $$a=1$$ hoặc $$a=2$$.
- Với $$a=1, b=1$$ thì $$k=a=1$$, suy ra $$m=1, n=1$$. Kiểm tra thấy $$\dfrac{m}{n}+\dfrac{n}{m}+\dfrac{m}{n^2} = 3$$ (thoả mãn).
- Với $$a=2, b=1$$ thì $$k=a=2, d=4$$, suy ra $$m=8, n=4$$. Kiểm tra thấy $$\dfrac{m}{n}+\dfrac{n}{m}+\dfrac{m}{n^2} = 3$$ (thoả mãn).

Vậy $$(m, n) = (1, 1)$$ và $$(m, n) = (8, 4)$$. — *Phạm Thị Bạch Ngọc*

### Bài T4/577

*Cho tam giác nhọn $$ABC$$ ($$AB > AC$$) nội tiếp đường tròn $$(O)$$. Các đường cao $$AD, BE, CF$$ của tam giác $$ABC$$ cắt nhau tại $$H$$. Gọi $$M$$ là giao điểm của $$BH$$ và đường tròn $$(O)$$ ($$M$$ khác $$B$$), $$N$$ là giao điểm của $$MD$$ và đường tròn $$(O)$$ ($$N$$ khác $$M$$), $$I$$ là giao điểm của $$AN$$ và $$HF$$, $$K$$ là giao điểm của $$DI$$ và $$AB$$. Chứng minh rằng $$HK$$ song song với $$DF$$.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/581/figures/art07-fig01.svg' | relative_url }}" alt="Hình vẽ Bài T4/577">
</figure>

Dễ thấy $$E$$ là trung điểm $$HM$$. Gọi $$P$$ là giao điểm của hai đường $$DF$$ và $$AN$$. Ta có tứ giác $$ABDE$$ nội tiếp đường tròn đường kính $$AB$$ nên $$\widehat{FAD} = \widehat{HED}$$. Các tứ giác $$CDHE$$ và $$CDFA$$ nội tiếp nên $$\widehat{DHE} = \widehat{DFA} = 180^\circ - \widehat{ACB}$$.

Từ đó $$\triangle AFD \sim \triangle EHD$$ (g.g), ta có:

$$\frac{AF}{EH} = \frac{DF}{DH} \quad (1).$$

Mặt khác, từ $$\widehat{FAP} = \widehat{HMD}$$ và $$\widehat{PFA} = \widehat{DHM}$$, suy ra $$\triangle AFP \sim \triangle MHD$$ (g.g), ta có:

$$\frac{AF}{MH} = \frac{PF}{DH} \Leftrightarrow \frac{AF}{2HE} = \frac{PF}{DH} \quad (2).$$

Từ $$(1)$$ và $$(2)$$ suy ra $$DF = 2PF$$, hay $$P$$ là trung điểm $$DF$$. Áp dụng định lí Ceva cho tam giác $$AFD$$ có $$AP, DK, FH$$ đồng quy tại $$I$$ ta có:

$$\frac{PD}{PF} \cdot \frac{KF}{KA} \cdot \frac{HA}{HD} = 1 \Leftrightarrow \frac{KA}{KF} = \frac{HA}{HD}.$$

Theo định lí Thales đảo ta có $$HK \parallel DF$$. — *Nguyễn Thanh Hồng*

### Bài T5/577

*Cho $$x, y, z$$ là các số thực dương thỏa mãn điều kiện $$x + y + z = xyz$$. Tìm giá trị nhỏ nhất của biểu thức $$S = \dfrac{x}{y^2} + \dfrac{y}{z^2} + \dfrac{z}{x^2}$$.*

**Lời giải.** Giả thiết tương đương với $$\dfrac{1}{xy} + \dfrac{1}{yz} + \dfrac{1}{zx} = 1$$. Đặt $$a = \dfrac{1}{x},\; b = \dfrac{1}{y},\; c = \dfrac{1}{z}$$, ta có $$a, b, c > 0$$, $$ab + bc + ca = 1$$ và $$S = \dfrac{b^2}{a} + \dfrac{c^2}{b} + \dfrac{a^2}{c}$$.

Áp dụng bất đẳng thức Cauchy cho hai số dương:

$$\frac{b^2}{a} + a \ge 2b;\qquad \frac{c^2}{b} + b \ge 2c;\qquad \frac{a^2}{c} + c \ge 2a.$$

Cộng theo vế ba bất đẳng thức trên và rút gọn, ta được $$S = \dfrac{b^2}{a} + \dfrac{c^2}{b} + \dfrac{a^2}{c} \ge a + b + c$$. Do đó:

$$S^2 \ge (a+b+c)^2 \ge 3(ab+bc+ca) = 3 \Rightarrow S \ge \sqrt{3}.$$

Dấu đẳng thức xảy ra khi và chỉ khi $$a = b = c = \dfrac{1}{\sqrt{3}} \Leftrightarrow x = y = z = \sqrt{3}$$. Vậy $$\min S = \sqrt{3}$$ khi $$x = y = z = \sqrt{3}$$. — *Nguyễn Anh Dũng*

### Bài T6/577

*Giải hệ phương trình*

$$\begin{cases} \sqrt{x} - 3\sqrt{y} + \sqrt{2-x} + \sqrt{2-y} = 0 & (1) \\ (x+1)\left(-y + 4\sqrt[4]{xy^3}\right) = x^3 + x^2 + 4 & (2) \end{cases} \quad (I).$$

**Lời giải** *(của Hà Sĩ An và nhiều bạn khác).* Điều kiện: $$0 \le x \le 2;\; 0 \le y \le 2$$ $$(II)$$. Với điều kiện $$(II)$$ ta có:

$$\sqrt{x} + \sqrt{2-x} = \sqrt{x \cdot 1} + \sqrt{(2-x) \cdot 1} \le \frac{x+1}{2} + \frac{(2-x)+1}{2} = 2.$$

Nếu $$2 \ge y > 1$$ thì $$3\sqrt{y} > 3$$ và $$0 \le \sqrt{2-y} < 1$$ nên $$3\sqrt{y} - \sqrt{2-y} > 2$$, suy ra $$(1)$$ không có nghiệm với $$y > 1$$.

Với $$0 \le y \le 1$$ và $$0 \le x \le 2$$, xét $$x + 3y = x + y + y + y \ge 4\sqrt[4]{xy^3}$$. Suy ra:

$$4\sqrt[4]{xy^3} - y \le x + 3y - y = x + 2y \le x + 2 \quad (\text{vì } 0 \le y \le 1).$$

Vậy:

$$(x+1)\left(-y + 4\sqrt[4]{xy^3}\right) \le (x+1)(x+2) = x^2 + 3x + 2 \le x^3 + x^2 + 4.$$

Thật vậy, với mọi $$0 \le x \le 2$$ ta có $$(x^3+x^2+4) - (x^2+3x+2) = x^3 - 3x + 2 = (x+2)(x-1)^2 \ge 0$$. Do đó $$(2)$$ xảy ra khi và chỉ khi $$x = y = 1$$. Thử lại $$(I)$$ nghiệm đúng. Vậy hệ có duy nhất nghiệm $$x=1;\; y=1$$. — *Tạ Duy Phượng*

### Bài T7/577

*Chứng minh rằng với mọi số dương $$a, b, c, d$$ ta luôn có:*

$$\frac{abc+bcd+cda+dab}{a+b+c+d} \le \frac{1}{4}\sqrt[3]{(a+b)(a+c)(a+d)(b+c)(b+d)(c+d)} \le \frac{(a+b+c+d)^2}{16}.$$

**Lời giải.** Đặt $$A = abc+bcd+cda+dab$$, ta có:

$$A = ab(c+d) + cd(a+b) \le \frac{1}{4}(a+b)^2(c+d) + \frac{1}{4}(c+d)^2(a+b) = \frac{1}{4}(a+b)(c+d)(a+b+c+d).$$

Tương tự ta có $$A \le \dfrac{1}{4}(a+c)(b+d)(a+b+c+d)$$ và $$A \le \dfrac{1}{4}(a+d)(b+c)(a+b+c+d)$$. Nhân theo vế các bất đẳng thức trên ta thu được:

$$A^3 \le \frac{1}{64}(a+b)(c+d)(a+c)(b+d)(a+d)(b+c)(a+b+c+d)^3,$$

suy ra bất đẳng thức thứ nhất:

$$\frac{abc+bcd+cda+dab}{a+b+c+d} \le \frac{1}{4}\sqrt[3]{(a+b)(c+d)(a+c)(b+d)(a+d)(b+c)}.$$

Lại có:

$$(a+b)(c+d)(a+c)(b+d)(a+d)(b+c) \le \left(\frac{a+b+c+d}{2}\right)^2 \left(\frac{a+c+b+d}{2}\right)^2 \left(\frac{a+d+b+c}{2}\right)^2 = \left(\frac{a+b+c+d}{2}\right)^6.$$

Suy ra bất đẳng thức thứ hai:

$$\frac{1}{4}\sqrt[3]{(a+b)(c+d)(a+c)(b+d)(a+d)(b+c)} \le \frac{(a+b+c+d)^2}{16}.$$

Chứng minh hoàn tất. — *Hoàng Ngọc Minh*

### Bài T8/577

*Ký hiệu $$a, b, c$$ là độ dài các cạnh và $$S$$ là diện tích tam giác $$ABC$$. Hãy chứng minh rằng:*

$$a^2\cos\frac{A}{2} + b^2\cos\frac{B}{2} + c^2\cos\frac{C}{2} \ge 6S.$$

**Lời giải.**

**Cách 1.** Do $$\sin\dfrac{B+C}{2} > 0$$ nên:

$$\cos\frac{A}{2} = \sin\frac{B+C}{2} \ge \sin\frac{B+C}{2}\cos\frac{B-C}{2} = \frac{1}{2}(\sin B + \sin C).$$

Tương tự ta thu được:

$$\begin{aligned}
a^2\cos\frac{A}{2} + b^2\cos\frac{B}{2} + c^2\cos\frac{C}{2} &\ge \frac{a^2}{2}(\sin B + \sin C) + \frac{b^2}{2}(\sin A + \sin C) + \frac{c^2}{2}(\sin A + \sin B) \\
&= \frac{1}{2}\sin A(b^2+c^2) + \frac{1}{2}\sin B(a^2+c^2) + \frac{1}{2}\sin C(a^2+b^2) \\
&\ge bc\sin A + ac\sin B + ab\sin C = 2S + 2S + 2S = 6S.
\end{aligned}$$

Dấu đẳng thức xảy ra khi và chỉ khi tam giác $$ABC$$ đều.

**Cách 2** *(dựa theo lời giải của bạn Nguyễn Chánh Thiện, 11CT1, THPT chuyên Lê Hồng Phong, TP. Hồ Chí Minh).* Gọi $$l_a, h_a$$ lần lượt là độ dài đường phân giác và đường cao ứng với đỉnh $$A$$. Ta có $$l_a = \dfrac{2bc}{b+c}\cos\dfrac{A}{2}$$ và $$h_a = \dfrac{2S}{a}$$. Mà $$l_a \ge h_a$$ nên $$\cos\dfrac{A}{2} \ge \dfrac{S(b+c)}{abc}$$. Tương tự cho $$B, C$$, bài toán đưa về chứng minh $$a^2(b+c) + b^2(a+c) + c^2(a+b) \ge 6abc$$, hiển nhiên đúng theo bất đẳng thức Cauchy. — *Nguyễn Văn Linh*

### Bài T9/577

*Tìm tất cả các số nguyên $$x, y$$ thỏa mãn $$11x^2 - 3xy + y^2 = 9$$, đồng thời $$x^2 - 3xy + y^2$$ là một số nguyên tố.*

**Lời giải.** Đặt $$x^2 - 3xy + y^2 = p$$ với $$p$$ là số nguyên tố. Ta có $$11x^2 - 3xy + y^2 = 9 \Leftrightarrow 10x^2 + p = 9$$ $$(*)$$.
- Nếu $$x = 0$$ thì từ $$(*)$$ suy ra $$p = 9$$, vô lý vì $$p$$ là số nguyên tố.
- Nếu $$x \ne 0$$ thì $$\text{VT}(*) \ge 10 > 9$$.

Vậy không tồn tại các số nguyên $$x, y$$ thỏa mãn đề bài. *(Ghi chú của tác giả: bài toán gốc là $$11x^2 - xy + y^2 = 9$$ và $$x^2 - 3xy + y^2$$ là số nguyên tố.)* — *Trần Hữu Nam*

### Bài T10/577

*Cho dãy số $$(x_n)$$ thỏa mãn $$\begin{cases} x_1 = 5 \\ x_{n+1} = \dfrac{x_n}{2} + \dfrac{8}{x_n},\; \forall n \ge 1 \end{cases}$$. Với mỗi số nguyên dương $$n$$, ta đặt:*

$$a_n = \frac{x_n + \sqrt{x_n^2 - 16}}{2},\qquad b_n = \frac{x_n - \sqrt{x_n^2 - 16}}{2}.$$

*1) Chứng minh dãy số $$(a_n)$$ là dãy số giảm và dãy số $$(b_n)$$ là dãy số tăng.*

*2) Tính $$\displaystyle\lim_{n\to+\infty} a_n,\; \lim_{n\to+\infty} b_n$$.*

**Lời giải** *(của bạn Bùi Tùng Lâm, 10 Toán 1, THPT chuyên Hà Tĩnh).*

1) Bằng quy nạp dễ chứng minh $$x_n \ge 4,\; \forall n \ge 1$$. Từ đó $$x_{n+1} - x_n = \dfrac{8}{x_n} - \dfrac{x_n}{2} \le \dfrac{8}{4} - \dfrac{4}{2} = 0$$. Do đó $$(x_n)$$ là dãy số giảm và bị chặn dưới bởi $$4$$, nên tồn tại $$\lim_{n\to\infty} x_n = L$$. Chuyển qua giới hạn trong hệ thức truy hồi ta được $$L = \dfrac{L}{2} + \dfrac{8}{L} \Rightarrow L = 4$$.

Xét hàm số $$f(x) = \dfrac{x + \sqrt{x^2-16}}{2}$$, ta có $$f'(x) = \dfrac{1}{2} + \dfrac{x}{2\sqrt{x^2-16}} \ge 0,\; \forall x \ge 4$$. Vậy $$f(x)$$ đồng biến trên $$[4; +\infty)$$. Vì $$a_n = f(x_n)$$ và $$(x_n)$$ giảm nên $$a_{n+1} \le a_n$$, tức $$(a_n)$$ là dãy số giảm.

Tương tự xét $$g(x) = \dfrac{x - \sqrt{x^2-16}}{2}$$, có $$g'(x) = \dfrac{1}{2} - \dfrac{x}{2\sqrt{x^2-16}} \le 0,\; \forall x \ge 4$$, nên $$g(x)$$ nghịch biến trên $$[4; +\infty)$$. Do $$b_n = g(x_n)$$ và $$(x_n)$$ giảm nên $$b_{n+1} \ge b_n$$, tức $$(b_n)$$ là dãy số tăng.

2) Ta có:

$$\lim_{n\to\infty} a_n = f\left(\lim_{n\to\infty} x_n\right) = f(4) = 2;\qquad \lim_{n\to\infty} b_n = g\left(\lim_{n\to\infty} x_n\right) = g(4) = 2.$$

— *Đặng Hùng Thắng*

### Bài T11/577

*Cho hàm số $$f(x)$$ xác định và liên tục trên đoạn $$[0, 1]$$ và có đạo hàm trên khoảng $$(0, 1)$$ thỏa mãn điều kiện $$f(0) = f(1) > 0$$. Chứng minh rằng tồn tại số $$c \in (0, 1)$$ sao cho $$f'(c) + 2cf(c) < 2f(1)$$ $$(1)$$.*

**Lời giải.** Xét $$g(x) := f(x)e^{x^2}$$ liên tục trên $$[0,1]$$, có đạo hàm trên $$(0,1)$$ và $$g'(x) = e^{x^2}(f'(x) + 2xf(x))$$. Theo định lý Lagrange, tồn tại $$c \in (0, 1)$$ sao cho:

$$\frac{g(1) - g(0)}{1 - 0} = g'(c) \Leftrightarrow e^{c^2}(f'(c) + 2cf(c)) = f(1)(e-1) \Leftrightarrow f'(c) + 2cf(c) = \frac{f(1)(e-1)}{e^{c^2}} \quad (2).$$

Do $$e - 1 < 2$$ và $$e^{c^2} > 1$$ nên từ $$(2)$$ suy ra $$f'(c) + 2cf(c) = \dfrac{f(1)(e-1)}{e^{c^2}} < f(1)(e-1) < 2f(1)$$. Vậy $$(1)$$ được chứng minh. — *Nguyễn Văn Mậu*

### Bài T12/577

*Cho tứ diện $$OXYZ$$ và số $$k > 0$$. Các điểm $$M, N, P$$ theo thứ tự thuộc các đoạn $$YZ, ZX, XY$$. Các điểm $$A, B, C$$ theo thứ tự chạy trên các đoạn $$OX, OY, OZ$$ sao cho $$V_{AXNP} + V_{BYPM} + V_{CZMN} = k$$. Chứng minh rằng tâm mặt cầu ngoại tiếp tứ diện $$OABC$$ chạy trên một mặt phẳng cố định.*

**Lời giải.** Ta cần có hai bổ đề:
- **Bổ đề 1.** Trong không gian cho điểm $$O$$, vectơ $$\vec{a}$$ và số $$k$$. Khi đó tập hợp những điểm $$M$$ sao cho $$\overrightarrow{OM} \cdot \vec{a} = k$$ là một mặt phẳng.
- **Bổ đề 2.** Cho các đường thẳng $$x'x, y'y, z'z$$ không đồng phẳng và đồng quy tại $$O$$, cho các số $$a, b, c$$. Các điểm $$A, B, C$$ theo thứ tự chạy trên $$x'x, y'y, z'z$$ sao cho $$a\overline{OA} + b\overline{OB} + c\overline{OC} = 1$$. Khi đó tâm mặt cầu ngoại tiếp tứ diện $$OABC$$ chạy trên một mặt phẳng cố định.

*Chứng minh bổ đề 2.* Gọi $$I$$ là tâm mặt cầu $$(OABC)$$, gọi $$\vec{e}_1, \vec{e}_2, \vec{e}_3$$ là vectơ đơn vị định hướng các đường thẳng $$x'Ox, y'Oy, z'Oz$$, gọi $$H, K, L$$ là hình chiếu của $$I$$ trên các đường thẳng đó. Theo định lí hình chiếu:

$$\overrightarrow{OI} \cdot (a\vec{e}_1 + b\vec{e}_2 + c\vec{e}_3) = a\overline{OH} + b\overline{OK} + c\overline{OL} = \frac{1}{2}(a\overline{OA} + b\overline{OB} + c\overline{OC}) = \frac{1}{2}.$$

Theo bổ đề 1, $$I$$ chạy trên một mặt phẳng cố định.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/581/figures/art07-fig02.svg' | relative_url }}" alt="Hình vẽ Bài T12/577 — Tứ diện OXYZ">
</figure>

**Trở lại giải bài toán T12.** Dễ thấy:

$$\begin{aligned}
k &= V_{AXNP} + V_{BYPM} + V_{CZMN} \\
&= V_{OXNP}\frac{AX}{OX} + V_{OYPM}\frac{BY}{OY} + V_{OZMN}\frac{CZ}{OZ} \\
&= V_{OXNP}\left(1 - \frac{OA}{OX}\right) + V_{OYPM}\left(1 - \frac{OB}{OY}\right) + V_{OZMN}\left(1 - \frac{OC}{OZ}\right).
\end{aligned}$$

Do đó:

$$\frac{\dfrac{V_{OXNP}}{OX}\cdot OA + \dfrac{V_{OYPM}}{OY}\cdot OB + \dfrac{V_{OZMN}}{OZ}\cdot OC}{V_{OXNP} + V_{OYPM} + V_{OZMN} - k} = 1.$$

Vậy theo bổ đề 2, tâm mặt cầu ngoại tiếp $$I$$ của tứ diện $$OABC$$ chạy trên một mặt phẳng cố định. — *Nguyễn Minh Hà*

### Bài L1/577

*Có hai bình, mỗi bình đựng một chất lỏng nào đó. Một học sinh lần lượt múc từng ca chất lỏng ở bình 2 trút vào bình 1 và ghi lại nhiệt độ khi cân bằng ở bình 1 sau mỗi lần trút: $$20^\circ\text{C}$$, $$35^\circ\text{C}$$, rồi bỏ sót mất một lần không ghi, rồi $$50^\circ\text{C}$$. Hãy tính nhiệt độ khi có cân bằng nhiệt ở lần bị bỏ sót không ghi, và nhiệt độ của mỗi ca chất lỏng lấy từ bình 2 trút vào. Coi nhiệt độ và khối lượng của mỗi ca chất lỏng lấy từ bình 2 đều như nhau. Bỏ qua sự trao đổi nhiệt với môi trường.*

**Lời giải.** Gọi $$q_1$$ là nhiệt dung tổng cộng của bình 1 và các chất lỏng sau lần trút thứ nhất (ở $$20^\circ\text{C}$$), $$q_2$$ là nhiệt dung của mỗi ca chất lỏng trút vào, $$t_2$$ là nhiệt độ mỗi ca chất lỏng đó và $$t_x$$ là nhiệt độ bị bỏ sót không ghi. Ta có các phương trình cân bằng nhiệt ứng với 3 lần trút cuối:

$$\begin{aligned}
q_1(35 - 20) &= q_2(t_2 - 35) & (1) \\
(q_1 + q_2)(t_x - 35) &= q_2(t_2 - t_x) & (2) \\
(q_1 + 2q_2)(50 - t_x) &= q_2(t_2 - 50) & (3).
\end{aligned}$$

Từ $$(1)$$ có $$q_1 = \dfrac{t_2 - 35}{15}q_2$$ $$(4)$$. Thay $$(4)$$ vào $$(2)$$ và $$(3)$$ ta đi tới hệ:

$$\begin{cases} (t_2 - 20)(t_x - 35) = 15(t_2 - t_x) & (5) \\ (t_2 - 5)(50 - t_x) = 15(t_2 - 50) & (6). \end{cases}$$

Giải hệ $$(5)$$ và $$(6)$$ ta được $$t_2 = 80^\circ\text{C};\; t_x = 44^\circ\text{C}$$. — *Đinh Thị Thái Quỳnh*

### Bài L2/577

*Hạt prôtôn có động năng $$W_{dp} = 2\text{ MeV}$$ bắn vào hạt nhân $${}^7_3\text{Li}$$ đang đứng yên, sau phản ứng thu được hai hạt $$\alpha$$ có cùng động năng $$W_{d\alpha} = 8{,}2\text{ MeV}$$. Cho khối lượng hạt nhân $$m_p = 1{,}007\text{ amu}$$; $$m_{\text{Li}} = 7{,}014\text{ amu}$$; $$m_{\text{He}} = 4{,}002\text{ amu}$$. Tính góc hợp bởi hướng chuyển động của hai hạt $$\alpha$$.*

**Lời giải.** Phương trình phản ứng hạt nhân: $${}^1_1\text{p} + {}^7_3\text{Li} \to 2\,{}^4_2\text{He}$$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/581/figures/art07-fig03.svg' | relative_url }}" alt="Hình vẽ Bài L2/577 — Giản đồ vectơ động lượng">
</figure>

Từ giản đồ vectơ động lượng, ta có $$\vec{p}_p = \vec{p}_\alpha + \vec{p}'_\alpha$$, $$p_\alpha = p'_\alpha$$, $$(\vec{p}_\alpha;\, \vec{p}'_\alpha) = \varphi$$. Do đó:

$$\begin{aligned}
p_p^2 &= 2p_\alpha^2 + 2p_\alpha^2\cos\varphi = 2p_\alpha^2(1 + \cos\varphi) \\
\Rightarrow m_p W_{dp} &= 2m_\alpha W_{d\alpha}(1 + \cos\varphi) \\
\Rightarrow \cos\varphi &= \frac{m_p W_{dp}}{2m_\alpha W_{d\alpha}} - 1 = \frac{1{,}007 \cdot 2}{2 \cdot 4{,}002 \cdot 8{,}2} - 1 \approx -0{,}9693.
\end{aligned}$$

Vậy $$\varphi \approx 165^\circ 46'$$. — *Nguyễn Xuân Quang*
