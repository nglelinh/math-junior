---
layout: thtt_article
title: "Giải bài kì trước (Các bài của số 366)"
slug: "10-giai-bai-ky-truoc-366"
section: "Giải bài kì trước"
author: "Việt Hải, Nguyễn Xuân Bình, Phạm Thị Bạch Ngọc, Trần Hữu Nam, Hồ Quang Vinh, Nguyễn Thanh Hồng, Nguyễn Anh Dũng, Nguyễn Đăng Phất, Đặng Hùng Thắng, Nguyễn Văn Mậu, Nguyễn Minh Đức, Nguyễn Minh Hà, Nguyễn Xuân Quang, Nguyễn Văn Thuận"
issue: 370
month: "04"
year: 2008
magazine_pages: "18–27"
pages: "18–27"
lang: vi
permalink: /thtt/370/10-giai-bai-ky-truoc-366/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/370/photos/banner-giai-bai.webp' | relative_url }}" alt="Chuyên mục Giải bài kỳ trước">
</figure>

## Bài T1/366

*Cho dãy số $(a_n)$ với $a_1 = 3, a_2 = 8, a_3 = 13, a_4 = 24, a_5 = 31, a_6 = 48, \ldots$,*

$$a_{n+2} = \begin{cases} a_n + 4n + 8, & \text{khi } n \text{ chẵn} \\ a_n + 4n + 6, & \text{khi } n \text{ lẻ.} \end{cases}$$

a) *Hỏi số $2007$, số $2024$ có thuộc dãy số trên không?*

b) *Số thứ $2007$ của dãy số trên là số nào?*

**Lời giải.** Ta thấy $a_1 = 3 = 1 \cdot 2 + 1$, $a_2 = 8 = 2 \cdot 4$, $a_3 = 13 = 3 \cdot 4 + 1$, $a_4 = 24 = 4 \cdot 6$, $a_5 = 31 = 5 \cdot 6 + 1$, $a_6 = 48 = 6 \cdot 8, \ldots$

Từ đó ta dự đoán công thức $a_n$ theo $n$ như sau:

$$a_n = \begin{cases} n(n + 2) & \text{khi } n \text{ chẵn} \\ n(n + 1) + 1 & \text{khi } n \text{ lẻ.} \end{cases}$$

Ta chứng minh công thức trên:

- Với $n$ chẵn, theo đề bài có $a_4 = a_2 + 4 \cdot 2 + 8$, $a_6 = a_4 + 4 \cdot 4 + 8$, $\ldots$, $a_{2k} = a_{2k-2} + 4(2k - 2) + 8$. Cộng theo từng vế được:

$$a_{2k} = 8(1 + 2 + \cdots + (k - 1)) + 8k = 8 \cdot \frac{(k - 1)k}{2} + 8k = 4k^2 + 4k = 2k(2k + 2).$$

- Với $n$ lẻ, theo đề bài có $a_3 = a_1 + 4 \cdot 1 + 6$, $a_5 = a_3 + 4 \cdot 3 + 6$, $\ldots$, $a_{2k+1} = a_{2k-1} + 4(2k - 1) + 6$. Cộng theo từng vế và dùng $1 + 3 + \cdots + (2k - 1) = k^2$, ta được:

$$a_{2k+1} = 3 + 4k^2 + 6k = 4k^2 + 2k + 4k + 2 + 1 = (2k + 1)(2k + 2) + 1.$$

Từ công thức trên thấy $a_n$ lẻ khi $n$ lẻ và $a_n$ chẵn khi $n$ chẵn.

a) Nếu $a_n = 2007$ thì $n$ lẻ và $2006 = n(n + 1)$, nhưng $43 \cdot 44 < 2006 < 45 \cdot 46$, do đó $2007$ không thuộc dãy. Nếu $a_n = 2024$ thì $n$ chẵn và $2024 = n(n + 2) = 44 \cdot 46$, do đó $2024$ là số thứ $44$ trong dãy.

b) Số thứ $2007$ của dãy là $a_{2007} = 2007 \cdot 2008 + 1 = 4030057$. $\square$

*Nhận xét.* Đề bài cũ in nhầm $n$ lẻ thành $n$ chẵn và ngược lại, lần này đã sửa lại. Nhiều học sinh THCS (như Hoàng Minh Phương, Vũ Ngọc Nhật Minh, Hoàng Phương Linh,...) có lời giải tốt. *(Việt Hải)*

## Bài T2/366

*Cho tam giác $ABC$ với $\widehat{BAC} = 40^\circ$ và $\widehat{ABC} = 60^\circ$. Gọi $D$ và $E$ theo thứ tự là các điểm nằm trên cạnh $AB$ và $AC$ sao cho $\widehat{DCB} = 70^\circ$ và $\widehat{EBC} = 40^\circ$; $F$ là giao điểm của $DC$ và $EB$. Chứng minh rằng $AF$ vuông góc với $BC$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/370/figures/giai-t2-366.svg' | relative_url }}" alt="Hình vẽ lời giải Bài T2/366">
</figure>

**Lời giải.** Trên $AC$ lấy điểm $N$ sao cho $\widehat{ABN} = 40^\circ$. Ta có $\widehat{ABN} = \widehat{BAN} = 40^\circ$ nên $\triangle ABN$ cân tại $N$, suy ra $\widehat{BNC} = 80^\circ$ (tính chất góc ngoài của tam giác). Do đó $\widehat{BNC} = \widehat{BCN} = 80^\circ$, suy ra $\triangle BCN$ cân tại $B \Rightarrow BN = BC$ (1).

$\triangle BFC$ có $\widehat{FBC} = 40^\circ, \widehat{FCB} = 70^\circ$ nên $\widehat{BFC} = 70^\circ$, vậy $\triangle BFC$ cân tại $B \Rightarrow BC = BF$ (2). Từ (1) và (2) suy ra $BN = BF$ (3).

Kéo dài $BC$ lấy điểm $M$ sao cho $BM = BA \Rightarrow \triangle ABM$ đều. Xét $\triangle ABN$ và $\triangle MBF$ có $AB = MB$, $BN = BF$ (do (3)), $\widehat{ABN} = \widehat{FBM} = 40^\circ$, do đó $\triangle ABN = \triangle MBF$ (c.g.c). Mà $\triangle ABN$ cân tại $N$, suy ra $\triangle MBF$ cân tại $F$. Từ $AB = AM$ (do $\triangle ABM$ đều), $FB = FM$, suy ra $AF$ là đường trung trực của $BM$. Vậy $AF \perp BC$. $\square$

*Nhận xét.* Ngoài cách giải trên, có thể dựng thêm tam giác đều $BCK$ hoặc tam giác đều $AFH$. Nhiều bạn (Phạm Thu Hà, Hoàng Anh Tú, Nguyễn Như Ngọc,...) có lời giải tốt. *(Nguyễn Xuân Bình)*

## Bài T3/366

*Cho năm số dương $x, y, z, t, u$ thoả mãn điều kiện $x + y + z + t + u = 4$. Tìm giá trị nhỏ nhất của biểu thức*

$$P = \frac{(x + y + z + t)(x + y + z)(x + y)}{xyztu}.$$

**Lời giải.** Áp dụng liên tiếp BĐT $(a + b)^2 \ge 4ab$ (dấu bằng xảy ra khi $a = b$). Ta có:

$$4^2 = (x + y + z + t + u)^2 \ge 4(x + y + z + t)u \qquad (1)$$

$$(x + y + z + t)^2 \ge 4(x + y + z)t \qquad (2)$$

$$(x + y + z)^2 \ge 4(x + y)z \qquad (3)$$

$$(x + y)^2 \ge 4xy \qquad (4)$$

Do $x, y, z, t, u > 0$, nhân từng vế (1)–(4) và rút gọn ta được $16(x + y + z + t)(x + y + z)(x + y) \ge 256xyztu$, suy ra:

$$P = \frac{(x + y + z + t)(x + y + z)(x + y)}{xyztu} \ge 16.$$

Dấu bằng xảy ra khi và chỉ khi $x = y = \dfrac{1}{4}$, $z = \dfrac{1}{2}$, $t = 1$, $u = 2$. Vậy $\min P = 16$. $\square$

*Nhận xét.* Tổng quát: Với $n$ số dương $a_1, \ldots, a_n$ có tổng bằng $k > 0$, giá trị nhỏ nhất của $P = \dfrac{(a_1 + \cdots + a_{n-1})\cdots(a_1 + a_2)}{a_1a_2\cdots a_n}$ bằng $\dfrac{4^{n-1}}{k^2}$ tại $a_1 = a_2 = \dfrac{k}{2^{n-1}}, a_3 = \dfrac{k}{2^{n-2}}, \ldots, a_n = \dfrac{k}{2}$. *(Phạm Thị Bạch Ngọc)*

## Bài T4/366

*Giải phương trình*

$$2\sqrt{x + 1} + 6\sqrt{9 - x^2} + 6\sqrt{(x + 1)(9 - x^2)} = 38 + 10x - 2x^2 - x^3.$$

**Lời giải.** Điều kiện: $-1 \le x \le 3$ $(*)$. Phương trình đã cho tương đương với:

$$2\sqrt{x + 1} + 6\sqrt{9 - x^2} + 6\sqrt{(x + 1)(9 - x^2)} = (x + 1) + (9 - x^2) + (x + 1)(9 - x^2) + 19$$

$$\Leftrightarrow \left(\sqrt{x + 1} - 1\right)^2 + \left(\sqrt{9 - x^2} - 3\right)^2 + \left(\sqrt{(x + 1)(9 - x^2)} - 3\right)^2 = 0$$

$$\Leftrightarrow \begin{cases} \sqrt{x + 1} = 1 \\ \sqrt{9 - x^2} = 3 \\ \sqrt{(x + 1)(9 - x^2)} = 3 \end{cases} \Leftrightarrow x = 0 \quad (\text{thoả mãn } (*)).$$

Vậy phương trình có nghiệm duy nhất $x = 0$. $\square$ *(Trần Hữu Nam)*

## Bài T5/366

*Từ một điểm $P$ ở ngoài đường tròn tâm $O$ kẻ hai tiếp tuyến $PA, PB$ của đường tròn với $A, B$ là các tiếp điểm. Gọi $M$ là giao điểm của $OP$ và $AB$. Kẻ dây cung $CD$ đi qua $M$ ($CD$ không đi qua $O$). Hai tiếp tuyến của đường tròn tại $C$ và $D$ cắt nhau tại $Q$. Tính độ lớn góc $OPQ$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/370/figures/giai-t5-366.svg' | relative_url }}" alt="Hình vẽ lời giải Bài T5/366">
</figure>

**Lời giải.** Giả sử $N$ là giao điểm của $CD$ và $OQ$ thì $CD \perp OQ$ tại trung điểm $N$ của $CD$. Áp dụng hệ thức lượng trong các tam giác vuông $OAP$ và $OCQ$ ta thấy $OA^2 = OM \cdot OP$, $OC^2 = ON \cdot OQ$.

Vì $OA^2 = OC^2$ nên $OM \cdot OP = ON \cdot OQ$. Từ đó $\dfrac{OM}{ON} = \dfrac{OQ}{OP}$, dẫn đến $\triangle MON \sim \triangle QOP$. Do đó $\widehat{MON} = \widehat{OPQ} = 90^\circ$ (chính xác hơn $\widehat{OPQ} = \widehat{ONM} = 90^\circ$). $\square$

*Nhận xét.* Bài T5/366 tương tự một bài chọn Đội tuyển thi IMO của Hồng Kông, lần 3, năm 1997. *(Hồ Quang Vinh)*

## Bài T6/366

*Tìm các nghiệm nguyên dương của phương trình $x^y + y = y^x + x$.*

**Lời giải.** Dễ thấy $(x; y) = (a; a)$ là nghiệm với mọi $a \in \mathbb{N}^*$.

Với $x \ne y$, có thể giả sử $x > y$. Phương trình tương đương với $x^y - y^x = x - y$. Ta tìm $x > y$ sao cho $x^y - y^x > 0$:

$$x^y - y^x > 0 \Leftrightarrow \frac{\ln x}{x} > \frac{\ln y}{y} \qquad (*)$$

Xét hàm số $f(t) = \dfrac{\ln t}{t}$ có $f'(t) = \dfrac{1 - \ln t}{t^2}$. Suy ra $f(t)$ tăng trên $(0; e)$ và giảm trên $(e; +\infty)$. Vì $2 < e < 3$ và $\dfrac{\ln 2}{2} = \dfrac{\ln 4}{4} < \dfrac{\ln 3}{3}$ nên các cặp $(x; y)$ nguyên dương với $x > y$ thoả mãn $(*)$ là $(3; 2)$ và $(a; 1)$ với $a > 1$.

Thử trực tiếp thấy $(x; 1)$ với $x > 1$ và $(3; 2)$ là nghiệm. Tóm lại, các nghiệm nguyên dương $(x; y)$ là $(a; a); (1; b); (c; 1); (2; 3); (3; 2)$ với $a, b, c \in \mathbb{N}^*$. $\square$ *(Nguyễn Thanh Hồng)*

## Bài T7/366

*Chứng minh rằng nếu phương trình $x^3 + ax^2 + bx + c = 0$ (1) có ba nghiệm thực phân biệt thì phương trình*

$$x^3 + ax^2 + (-a^2 + 4b)x - a^3 + 4ab - 8c = 0 \qquad (2)$$

*cũng có ba nghiệm thực phân biệt.*

**Lời giải.** Giả sử (1) có ba nghiệm thực phân biệt là $x_1, x_2, x_3$. Theo định lí Viète, $x_1 + x_2 + x_3 = -a$, $x_1x_2 + x_2x_3 + x_3x_1 = b$, $x_1x_2x_3 = -c$.

Ta chứng minh (2) có ba nghiệm là $x_1 + x_2 - x_3$, $x_1 - x_2 + x_3$, $-x_1 + x_2 + x_3$. Thật vậy:

- Tổng ba số bằng $x_1 + x_2 + x_3 = -a$.
- Tổng các tích đôi một bằng $-(x_1^2 + x_2^2 + x_3^2) + 2(x_1x_2 + x_2x_3 + x_3x_1) = -(x_1 + x_2 + x_3)^2 + 4(x_1x_2 + x_2x_3 + x_3x_1) = -a^2 + 4b$.
- Tích ba số bằng $(-a - 2x_3)(-a - 2x_2)(-a - 2x_1) = -a^3 - 2a^2(x_1 + x_2 + x_3) - 4a(x_1x_2 + x_2x_3 + x_3x_1) - 8x_1x_2x_3 = a^3 - 4ab + 8c$.

Theo định lí Viète đảo, ba số trên là nghiệm của (2). Vì $x_1, x_2, x_3$ đôi một khác nhau nên ba số đó cũng đôi một khác nhau. Vậy (2) có ba nghiệm thực phân biệt. $\square$ *(Nguyễn Anh Dũng — Lưu ý: đề in cũ nhầm dấu số hạng tự do trong (2), đã sửa lại đúng như trên.)*

## Bài T8/366

*Gọi $I$ là tâm đường tròn nội tiếp của một tam giác nhọn $ABC$. Đường tròn $(I)$ tiếp xúc với các cạnh $BC, CA, AB$ tương ứng ở $D, E, F$. Phân giác của góc $BIC$ cắt $BC$ ở $M$ và $AM$ cắt $EF$ ở $P$. Chứng minh bất đẳng thức:*

$$PD \ge \frac{1}{2}\sqrt{4DE \cdot DF - EF^2} \qquad (*)$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/370/figures/giai-t8-366.svg' | relative_url }}" alt="Hình vẽ lời giải Bài T8/366">
</figure>

**Lời giải.** *(Theo bạn Trần Quang Sự, 11A1, THPT chuyên Vĩnh Phúc, Vĩnh Phúc.)*

Áp dụng định lí sin vào hai tam giác $APE$ và $APF$ ta có $\dfrac{PE}{\sin\widehat{PAE}} = \dfrac{PA}{\sin\widehat{AEF}}$ và $\dfrac{PF}{\sin\widehat{PAF}} = \dfrac{PA}{\sin\widehat{AFE}}$, từ đó:

$$\frac{PE}{PF} = \frac{\sin\widehat{PAE}}{\sin\widehat{PAF}} \qquad (1)$$

Áp dụng định lí sin vào hai tam giác $AMC$ và $AMB$, kết hợp tính chất đường phân giác $IM$ của $\triangle IBC$:

$$\frac{IC}{IB} = \frac{MC}{MB} = \frac{\sin\widehat{MAC}}{\sin\widehat{MAB}} \cdot \frac{\sin B}{\sin C} = \frac{\sin\widehat{PAE}}{\sin\widehat{PAF}} \cdot \frac{\sin B}{\sin C}.$$

Từ đó, theo định lí sin:

$$\frac{\sin\widehat{PAE}}{\sin\widehat{PAF}} = \frac{IC\sin C}{IB\sin B} = \frac{DE}{DF} \qquad (2)$$

Từ (1) và (2) suy ra $\dfrac{PE}{PF} = \dfrac{DE}{DF}$, do đó $DP$ là phân giác của góc $EDF$.

Áp dụng công thức đường phân giác vào $\triangle DEF$, ta có:

$$DP^2 = \frac{DE \cdot DF}{(DE + DF)^2}(DE + DF + EF)(DE + DF - EF) = DE \cdot DF - \frac{DE \cdot DF}{(DE + DF)^2} EF^2 \ge DE \cdot DF - \frac{EF^2}{4} \qquad (3)$$

Đẳng thức ở (3) xảy ra khi và chỉ khi $DE = DF \Leftrightarrow AB = AC$. Từ (3) thu được BĐT $(*)$, đẳng thức xảy ra khi và chỉ khi $\triangle ABC$ cân ở $A$. $\square$ *(Nguyễn Đăng Phất)*

## Bài T9/366

*Giả sử $a_1, a_2, \ldots, a_{2007}$ là những số nguyên phân biệt lớn hơn $1$ và thoả mãn điều kiện $\sum_{i=1}^{2007} a_i = 2017035$. Hỏi số $\sum_{i=1}^{2007} a_i^{a_i}$ có thể là số chính phương không?*

**Lời giải.** *(Theo bạn Phạm Trọng Khôi, 11A2, THPT chuyên Lê Quý Đôn, Đà Nẵng.)*

Ta có các nhận xét: i) Nếu $n = 4k + 1$ thì $n^{2l+1} \equiv 1 \pmod 4$; ii) Nếu $n = 4k + 3$ thì $n^{2l+1} \equiv 3 \pmod 4$; iii) Một số chính phương chia $4$ dư $0$ hoặc $1$.

Vì $a_1, a_2, \ldots, a_{2007}$ là những số nguyên phân biệt lớn hơn $1$ nên $\sum_{i=1}^{2007} a_i \ge 2 + 3 + \cdots + 2008 = 2017035$. Đẳng thức xảy ra nên $\{a_1, a_2, \ldots, a_{2007}\} = \{2, 3, \ldots, 2008\}$.

Trong tập $\{2, 3, \ldots, 2008\}$ có $1004$ số chẵn, $502$ số chia $4$ dư $3$ và $501$ số chia $4$ dư $1$. Thành thử theo nhận xét i) và ii):

$$S = \sum_{i=1}^{2007} a_i^{a_i} \equiv 1004 \cdot 0 + 502 \cdot 3 + 501 \cdot 1 \equiv 3 \pmod 4.$$

Vậy theo nhận xét iii), $S$ không là số chính phương. $\square$ *(Đặng Hùng Thắng)*

## Bài T10/366

*Tìm tất cả các đa thức với hệ số thực $P(x)$ thoả mãn điều kiện $P(P(x) + x) = P(x)P(x + 1)$, với mọi $x \in \mathbb{R}$ (1).*

**Lời giải** *(của đa số các bạn).* Giả sử $\deg P(x) = n$. So sánh bậc lũy thừa của hai vế (1) ta thu được $n^2 = 2n \Leftrightarrow n = 0$ hoặc $n = 2$.

i) Khi $n = 0$, $P(x) \equiv c$. Thế vào (1) được $c = c^2 \Leftrightarrow c = 0$ hoặc $c = 1$. Vậy $P(x) \equiv 0$ và $P(x) \equiv 1$ thoả mãn.

ii) Khi $n = 2$, đặt $P(x) = ax^2 + bx + c$ ($a \ne 0$). So sánh hệ số cao nhất trong (1) thu được $a^3 = a^2 \Leftrightarrow a = 1$. Vậy $P(x) = x^2 + bx + c$ với $b, c \in \mathbb{R}$ (2).

Thử lại với mọi đa thức dạng (2):

$$P(x)P(x + 1) = P(x)(x^2 + bx + c + 2x + b + 1) = P(x)(P(x) + 2x + b + 1)$$

$$= (P(x))^2 + 2xP(x) + bP(x) + P(x) = (P(x) + x)^2 + b(P(x) + x) + (P(x) - (x^2 + bx))$$

$$= (P(x) + x)^2 + b(P(x) + x) + c = P(P(x) + x), \quad \forall x \in \mathbb{R}.$$

Vậy các đa thức cần tìm là $P(x) \equiv 0$, $P(x) \equiv 1$ và $P(x) = x^2 + bx + c$ với $b, c \in \mathbb{R}$. $\square$ *(Nguyễn Văn Mậu)*

## Bài T11/366

*Cho các số thực không âm $a_1, a_2, a_3, a_4$ và $a_5$ có tổng bằng $1$. Chứng minh rằng:*

$$a_2a_3a_4a_5 + a_1a_3a_4a_5 + a_1a_2a_3a_5 + a_1a_2a_3a_4 \le \frac{1}{256} + \frac{3275}{256} a_1a_2a_3a_4a_5.$$

*Đẳng thức xảy ra khi nào?*

**Lời giải.** Đặt $f(a_1, a_2, a_3, a_4, a_5) = a_2a_3a_4a_5 + a_1a_3a_4a_5 + a_1a_2a_3a_5 + a_1a_2a_3a_4 - \dfrac{3275}{256}a_1a_2a_3a_4a_5$. Ta có:

$$f(a_1, a_2, a_3, a_4, a_5) = a_3a_4a_5\left(a_2 + a_1 - \frac{3275}{256}a_1a_2\right) + a_1a_2a_3(a_5 + a_4).$$

- Nếu $a_2 + a_1 - \dfrac{3275}{256}a_1a_2 \le 0$ thì theo BĐT Cauchy cho bốn số không âm:

$$f(a_1, a_2, a_3, a_4, a_5) \le a_1a_2a_3(a_4 + a_5) \le \left(\frac{a_1 + a_2 + a_3 + a_4 + a_5}{4}\right)^4 = \frac{1}{256}.$$

Đẳng thức xảy ra khi $a_1 = a_2 = a_3 = a_4 = \dfrac{1}{4}, a_5 = 0$ hoặc $a_1 = a_2 = a_3 = a_5 = \dfrac{1}{4}, a_4 = 0$.

- Với trường hợp $a_2 + a_1 - \dfrac{3275}{256}a_1a_2 > 0$, đặt $c = \dfrac{a_4 + a_5}{2}$. Dùng BĐT Cauchy cho hai số không âm, $f(a_1, a_2, a_3, a_4, a_5) \le f(a_1, a_2, a_3, c, c)$. Biểu diễn:

$$f(a_1, a_2, a_3, c, c) = (a_2 + a_1)a_3c^2 + a_1a_2a_3\left(2c - \frac{3275}{256}c^2\right).$$

  - Nếu $2c - \dfrac{3275}{256}c^2 \le 0$ thì $f(a_1, a_2, a_3, c, c) \le (a_2 + a_1)a_3c^2 \le \left(\dfrac{a_1 + a_2 + a_3 + 2c}{4}\right)^4 = \dfrac{1}{256}$. Đẳng thức xảy ra khi $a_1 = a_3 = c = \dfrac{1}{4}, a_2 = 0$ hoặc $a_2 = a_3 = c = \dfrac{1}{4}, a_1 = 0$.
  - Nếu $2c - \dfrac{3275}{256}c^2 > 0$, đặt $a = \dfrac{a_1 + a_2}{2}$, ta được $f(a_1, a_2, a_3, c, c) \le f(a, a, a_3, c, c)$.

Lặp lại quá trình trên, đặt $t = \dfrac{a + c}{2}$ ($0 \le t \le \dfrac{1}{4}$), ta có $f(a, a, a_3, c, c) \le \max\left\{\dfrac{1}{256}, f(t, t, a_3, t, t)\right\}$, mà:

$$f(t, t, a_3, t, t) = 4a_3t^3 - \frac{3275}{256}a_3t^4 = 4(1 - 4t)t^3 - \frac{3275}{256}(1 - 4t)t^4 = \frac{1}{256} - t^4 - \frac{1}{256}(1 - 4t)(5t - 1)^2(131t^2 + 14t + 1) < \frac{1}{256}.$$

Vậy trong mọi trường hợp $f(a_1, a_2, a_3, a_4, a_5) \le \dfrac{1}{256}$. Đẳng thức xảy ra khi và chỉ khi có một trong bốn số $a_1, a_2, a_4, a_5$ bằng $0$ và bốn số còn lại bằng $\dfrac{1}{4}$. $\square$

*Nhận xét.* Tương tự có thể chứng minh kết quả mạnh hơn $f(a_1, a_2, a_3, a_4, a_5) + a_1a_2a_4a_5 \le \dfrac{1}{256}$; số $\dfrac{3275}{256}$ ứng với trường hợp có thêm số hạng $a_1a_2a_4a_5$ để đẳng thức xảy ra cả khi năm số bằng $\dfrac{1}{5}$. *(Nguyễn Minh Đức)*

## Bài T12/366

*Giả sử $ABCD$ là một tứ giác nội tiếp có các đường chéo cắt nhau tại $P$ (góc giữa hai đường chéo $AC$ và $BD$ khác $60^\circ$). Chứng minh rằng các đường thẳng Euler của các tam giác $PAB, PBC, PCD, PDA$ đồng quy tại một điểm. (Đường thẳng đi qua trọng tâm và trực tâm của tam giác gọi là đường thẳng Euler của tam giác đó.)*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/370/figures/giai-t12-366.svg' | relative_url }}" alt="Hình vẽ lời giải Bài T12/366">
</figure>

**Lời giải.** Ta cần bốn bổ đề sau:

- **Bổ đề 1.** Cho $\triangle ABC$ có $\widehat{BAC} = \alpha < 90^\circ$, $\Delta$ chứa phân giác trong góc $BAC$, $O, H$ là tâm ngoại tiếp và trực tâm. a) Nếu $\alpha = 60^\circ$ thì $H = \text{Đ}_\Delta(O)$. b) Nếu $\alpha \ne 60^\circ$ thì $H = (V_{(A, 2\cos\alpha)} \circ \text{Đ}_\Delta)(O)$.
- **Bổ đề 2.** Cho $\triangle ABC$ có $\widehat{BAC} = \alpha > 90^\circ$, $\Delta$ chứa phân giác ngoài góc $BAC$. a) Nếu $\alpha = 120^\circ$ thì $H = \text{Đ}_\Delta(O)$. b) Nếu $\alpha \ne 120^\circ$ thì $H = (V_{(A, -2\cos\alpha)} \circ \text{Đ}_\Delta)(O)$.
- **Bổ đề 3.** Mọi phép đồng dạng nghịch có tỉ số khác $1$ đều phân tích duy nhất thành tích một phép đối xứng trục và một phép vị tự có tâm nằm trên trục đối xứng và tỉ số dương (gọi là phép vị tự – đối xứng).
- **Bổ đề 4.** Cho hai cặp điểm phân biệt $A, B$ và $A', B'$ với $AB \ne A'B'$. Tồn tại duy nhất một phép vị tự – đối xứng biến $A, B$ tương ứng thành $A', B'$.

Trở lại bài toán, gọi $O_i, H_i$ ($i = 1, 2, 3, 4$) lần lượt là tâm ngoại tiếp và trực tâm các tam giác $PAB, PBC, PCD, PAD$.

- *Trường hợp 1.* $AC \perp BD$: khi đó $H_1 = H_2 = H_3 = H_4 = P$, nên bốn đường thẳng $O_iH_i$ đồng quy tại $P$.
- *Trường hợp 2.* $AC, BD$ không vuông góc. Đặt $\widehat{APD} = \widehat{BPC} = \alpha < 90^\circ$ ($\alpha \ne 60^\circ$). Gọi $\Delta$ là phân giác của $\widehat{APD}$ và $\widehat{BPC}$.

Nhờ bổ đề 1, 2, $H_1, H_2, H_3, H_4$ là ảnh của $O_1, O_2, O_3, O_4$ qua phép vị tự – đối xứng $V_{(P, 2\cos\alpha)} \circ \text{Đ}_\Delta$ (1). Gọi $I$ là giao điểm của $H_1H_3$ và $H_2H_4$; vì $H_1H_2H_3H_4$ là hình bình hành nên $H_3, H_4, H_1, H_2$ là ảnh của $H_1, H_2, H_3, H_4$ qua phép đối xứng tâm $\text{Đ}_I$ (2). Từ (1) và (2), $H_3, H_4, H_1, H_2$ là ảnh của $O_1, O_2, O_3, O_4$ qua phép vị tự – đối xứng $\text{Đ}_I \circ V_{(P, 2\cos\alpha)} \circ \text{Đ}_\Delta$ (3), gọi tâm của nó là $Q$ (4).

Từ (1) suy ra $\text{Đ}_\Delta$ biến $PH_3$ thành $PO_3$ (5). Do $ABCD$ nội tiếp, $\triangle PAB, \triangle PDC$ đồng dạng nghịch, nên phép vị tự – đối xứng $V_{(P, PD/PA)} \circ \text{Đ}_\Delta$ biến $O_1$ thành $O_3$, kéo theo $\text{Đ}_\Delta$ biến $PO_1$ thành $PO_3$ (6). Từ (5) và (6) suy ra $P, O_1, H_3$ thẳng hàng và tương tự $P, O_3, H_1$ thẳng hàng (7).

Từ (7) và $\triangle PO_1H_1, \triangle PO_3H_3$ đồng dạng nghịch, ta có $(H_3O_1, H_3O_3) \equiv (H_3P, H_3O_3) \equiv (H_1O_1, H_1P) \equiv (H_1O_1, H_1O_3) \pmod\pi$, nên bốn điểm $O_1, H_1, O_3, H_3$ đồng viên (8).

Do $O_1O_3 \ne H_1H_3$, $O_1H_1$ và $O_3H_3$ cắt nhau tại $Q'$; từ (8) có $\triangle Q'O_1O_3, \triangle Q'H_3H_1$ đồng dạng nghịch, nên $Q'$ là tâm phép vị tự – đối xứng biến $O_1, O_3$ thành $H_3, H_1$ (9). Theo bổ đề 3, 4 cùng (3), (4), (9) suy ra $Q' \equiv Q$. Tương tự $O_2H_2$ và $O_4H_4$ cắt nhau tại $Q'' \equiv Q$. Vậy bốn đường thẳng Euler $O_1H_1, O_2H_2, O_3H_3, O_4H_4$ đồng quy tại $Q$. $\square$

*Nhận xét.* Nếu góc giữa $AC, BD$ bằng $60^\circ$ thì các đường thẳng Euler song song hoặc trùng nhau. Bài toán được đặt ra năm 2006 bởi kiến trúc sư người Hy Lạp Kostas Vittasko. *(Nguyễn Minh Hà)*

## Bài L1/366

*Cho mạch điện như hình vẽ. Các cuộn dây thuần cảm có hệ số tự cảm $L_1 = \dfrac{1}{2\pi}\text{ (H)}$ và $L_2 = \dfrac{1}{\pi}\text{ (H)}$. Tụ điện $C_2 = \dfrac{10^{-4}}{0{,}5\pi}\text{ (F)}$ và $u = 100\sqrt{2}\sin 100\pi t\text{ (V)}$. Bỏ qua điện trở của ampe kế $A$ và của các dây nối.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/370/figures/giai-l1-366.svg' | relative_url }}" alt="Hình vẽ mạch điện Bài L1/366">
</figure>

1. *Khoá $K$ ngắt, hãy tính $R$ khi công suất tiêu thụ của đoạn mạch trên cực đại.*
2. *Đóng khoá $K$, biết rằng ampe kế $A$ chỉ số $0$. Tính $C_1$ và viết biểu thức của các dòng điện $i_1$ qua $L_1$ và $i_2$ qua $L_2$.*

**Lời giải.** Ta có $Z_{L_1} = L_1\omega = 50\,\Omega$; $Z_{L_2} = L_2\omega = 100\,\Omega$; $Z_{C_2} = \dfrac{1}{C_2\omega} = 50\,\Omega$.

1. Khi $K$ ngắt, đoạn mạch $MQ$ gồm $RL_2C_2$ mắc nối tiếp nên $Z = \sqrt{R^2 + (Z_{L_2} - Z_{C_2})^2}$. Công suất:

$$P = RI^2 = \frac{U^2}{R + \dfrac{(Z_{L_2} - Z_{C_2})^2}{R}}.$$

$P = P_{\max}$ khi $R = |Z_{L_2} - Z_{C_2}| = 100 - 50 = 50\,\Omega$.

2. Đóng $K$: $I_R = I_A = 0$ nhưng $i_A = i_1 + i_2 = 0$ nên $i_1 = -i_2$, tức $i_1$ và $i_2$ ngược pha nhau và $I_1 = I_2$. Suy ra $Z_1 = Z_2 \Rightarrow |Z_{L_1} - Z_{C_1}| = |Z_{L_2} - Z_{C_2}|$. Vì $i_1, i_2$ ngược pha nên $\tan\varphi_1 = -\tan\varphi_2 \Rightarrow Z_{L_1} - Z_{C_1} = -(Z_{L_2} - Z_{C_2})$, suy ra:

$$Z_{C_1} = Z_{L_1} + Z_{L_2} - Z_{C_2} = 50 + 100 - 50 = 100\,\Omega \Rightarrow C_1 = \frac{1}{Z_{C_1}\omega} = \frac{10^{-4}}{\pi}\text{ F}.$$

Vì $I_R = 0$ nên $u_{PQ} = 0 \Rightarrow u_{NP} = u_{NQ} = u = 100\sqrt{2}\sin 100\pi t$. Ta có $Z_1 = Z_2 = 50\,\Omega$, nên $I_1 = I_2 = \dfrac{100}{50} = 2\text{ (A)}$. Mạch $L_1C_1$ có $Z_{C_1} > Z_{L_1}$ và $R_1 = 0$ nên $i_1$ sớm pha $\dfrac{\pi}{2}$ so với $u_{NP}$:

$$i_1 = 2\sqrt{2}\sin\left(100\pi t + \frac{\pi}{2}\right)\text{ (A)}, \qquad i_2 = 2\sqrt{2}\sin\left(100\pi t - \frac{\pi}{2}\right)\text{ (A)}. \quad \square$$

*(Nguyễn Xuân Quang)*

## Bài L2/366

*Một quả cầu đặc đồng chất có bán kính $R$ được đặt trên mặt bàn nằm ngang. Sau khi đẩy nhẹ quả cầu lăn không trượt tới mép bàn.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/370/figures/giai-l2-366.svg' | relative_url }}" alt="Hình vẽ Bài L2/366 — Quả cầu lăn qua mép bàn">
</figure>

1. *Xác định độ lớn góc $\alpha$ hợp giữa đường nối mép bàn và tâm quả cầu với phương thẳng đứng ở thời điểm quả cầu rời khỏi bàn.*
2. *Xác định vận tốc của quả cầu ở thời điểm đó.*

**Lời giải.** 1) Gọi $m$ là khối lượng quả cầu, $\omega$ là vận tốc góc của quả cầu khi vừa rời khỏi bàn. Chọn gốc thế năng ở vị trí trên mặt bàn, áp dụng định luật bảo toàn cơ năng ta có:

$$mgR(1 - \cos\alpha) = \frac{1}{2}I\omega^2 \qquad (1)$$

trong đó mômen quán tính của quả cầu đối với điểm tiếp xúc là:

$$I = \frac{2}{5}mR^2 + mR^2 = \frac{7}{5}mR^2 \qquad (2)$$

Gọi $N$ là phản lực của bàn lên quả cầu, ta có $mg\cos\alpha - N = mR\omega^2$. Khi quả cầu rời khỏi bàn (mất tiếp xúc) thì $N = 0$, do đó:

$$mg\cos\alpha = mR\omega^2 \qquad (3)$$

Từ (1), (2) và (3) ta tính được $\cos\alpha = \dfrac{10}{17}$ (4), suy ra $\alpha \approx 54^\circ$.

2) Từ (3) và (4) ta có $\omega = \sqrt{\dfrac{10g}{17R}}$. Vận tốc của quả cầu khi vừa rời khỏi bàn là:

$$v = R\omega = \sqrt{\frac{10}{17}gR}. \quad \square$$

*(Nguyễn Văn Thuận)*
