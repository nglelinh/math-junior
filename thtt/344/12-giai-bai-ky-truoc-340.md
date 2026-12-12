---
layout: thtt_article
title: "Giải bài kì trước (Các bài của số 340)"
issue: 344
section: "Giải bài kì trước"
author: "Tòa soạn"
pages: "18–26"
order: 12
lang: vi
permalink: /thtt/344/12-giai-bai-ky-truoc-340/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/344/photos/banner-giai-bai.webp' | relative_url }}" alt="Tiêu đề mục Giải bài kì trước">
</figure>

## Bài T1/340. (Lớp 6)

*Gọi $x$ là tổng các chữ số của số $a = 3^{2004} + 2005$, gọi $y$ là tổng các chữ số của số $x$ và gọi $z$ là tổng các chữ số của số $y$. Tìm $z$.*

**Lời giải.** Số $2005$ chia cho $9$ dư $7$ nên số $a = 3^{2004} + 2005 = 9^{1002} + 2005$ chia cho $9$ dư $7$, do đó các số $x, y, z$ chia cho $9$ đều có dư là $7$ $(1)$.

Số $a = 9^{1002} + 2005 < 10^{1002} + 2005$ nên $a$ có không quá $1003$ chữ số, do đó $x \le 9 \cdot 1003 \Rightarrow x \le 9027$, nên $y \le 9 \cdot 4 \Rightarrow y \le 36$, suy ra $z < 3 + 9 \Rightarrow z < 12$ $(2)$.

Từ $(1)$ và $(2)$ suy ra $z = 7$.

**Nhận xét.**
1. Đa số các bạn gửi bài có lời giải đúng. Tuy nhiên không ít bạn viết chưa chuẩn xác (chẳng hạn $a : 9$ dư $7$), một số bạn xác định giá trị các số $x, y, z$ chưa sát hoặc chưa đúng (chẳng hạn $x \le 9027$ suy ra $y \le 9 + 0 + 2 + 7$).
2. Các bạn có lời giải tốt hơn đến từ các tỉnh Vĩnh Phúc, Hải Dương, Quảng Ninh, Thanh Hóa, Quảng Bình, Quảng Ngãi, Bình Định (như Nghiêm Thị Yến, Nguyễn Duy Anh, Nguyễn Đức Nguyên, Đỗ Thái Chúng, Cao Thanh Tùng, Nguyễn Phi Hùng, Võ Quang Duyệt, Văn Gia Thi...).

*VIỆT HẢI*

## Bài T2/340. (Lớp 7)

*Tìm giá trị nhỏ nhất của biểu thức*

$$A = |7x - 5y| + |2z - 3x| + |xy + yz + zx - 2000| + t^2 - t + 2005,$$

*trong đó $x, y, z, t$ là các số hữu tỉ.*

**Lời giải.** *(Dựa theo bạn Trần Anh Linh, 6A, THCS Đồng Ích, Lập Thạch, Vĩnh Phúc và nhiều bạn khác).*

Ta có

$$A = |7x - 5y| + |2z - 3x| + |xy + yz + zx - 2000| + \left(t - \frac{1}{2}\right)^2 + 2004\frac{3}{4}.$$

Vì $|\alpha| \ge 0,\ \forall \alpha \in \mathbb{Q}$ và $\left(t - \dfrac{1}{2}\right)^2 \ge 0$ nên

$$A \ge 2004\frac{3}{4}.$$

Dấu đẳng thức xảy ra khi và chỉ khi

$$\begin{cases} 7x - 5y = 0 & (1) \\ 2z - 3x = 0 & (2) \\ xy + yz + zx - 2000 = 0 & (3) \\ \left(t - \dfrac{1}{2}\right)^2 = 0 & (4) \end{cases}$$

Từ $(1)$ ta có $y = \dfrac{7}{5}x$. Từ $(2)$ ta có $z = \dfrac{3}{2}x$. Thay vào $(3)$ ta được

$$\frac{7}{5}x^2 + \frac{21}{10}x^2 + \frac{3}{2}x^2 = 2000 \Leftrightarrow 5x^2 = 2000 \Leftrightarrow x^2 = 400 \Leftrightarrow x = \pm 20.$$

- Với $x = 20$ ta có $y = 28,\ z = 30$.
- Với $x = -20$ ta có $y = -28,\ z = -30$.

Ngoài ra, từ $(4)$ có $t = \dfrac{1}{2}$.

Vậy giá trị nhỏ nhất của $A$ bằng $2004\dfrac{3}{4}$, đạt được khi $(x, y, z, t) = \left(20, 28, 30, \dfrac{1}{2}\right)$ hoặc $(x, y, z, t) = \left(-20, -28, -30, \dfrac{1}{2}\right)$.

**Nhận xét.**
1. Có rất đông các bạn tham gia giải bài này và đều tìm ra kết quả đúng. Tuy nhiên, nhiều bạn còn lập luận thiếu chặt chẽ hoặc sai về lôgic, chẳng hạn cho rằng một tổng đạt giá trị nhỏ nhất khi từng số hạng đạt giá trị nhỏ nhất (!).
2. Tập thể các bạn lớp 7A1, THCS Yên Lạc, huyện Yên Lạc, Vĩnh Phúc có đông đảo các bạn tham gia gửi bài và có lời giải đúng.
3. Các bạn có lời giải ngắn gọn, chặt chẽ đến từ Bắc Giang, Hải Phòng, Hải Dương, Thanh Hóa, Nghệ An, Quảng Trị, Quảng Ngãi, Khánh Hòa (như Thân Văn Chính, Nguyễn Ngọc Huy, Nguyễn Thị Ngọc Ánh, La Hồng Quân, Phạm Thế Hoàng, Võ Văn Tâm, Võ Quang Viễn, Trần Thị Ánh Nguyên...).

*NGUYỄN XUÂN BÌNH*

## Bài T3/340

*Tìm giá trị nhỏ nhất của biểu thức $A = x^2 + y^2$ sao cho $A$ chia hết cho $2004$ với $x, y$ là các số nguyên dương.*

**Lời giải.** Trước hết ta có các nhận xét sau:

1. *Nếu $n$ là một số nguyên thì số $n^2$ chia cho $4$ chỉ có số dư là $0$ hoặc $1$.*

Kí hiệu $a$ chia cho $b$ dư $r$ là $a \equiv r \pmod{b}$.

Thật vậy, nếu $n$ là một số chẵn thì $n^2 \equiv 0 \pmod{4}$. Nếu $n$ là một số lẻ thì $n = 2k + 1\ (k \in \mathbb{Z})$ nên $n^2 = 4k^2 + 4k + 1 \equiv 1 \pmod{4}$. Vậy $n^2$ chia cho $4$ chỉ có số dư là $0$ hoặc $1$.

2. *Nếu $x, y$ là các số nguyên sao cho $x^2 + y^2$ chia hết cho một số nguyên tố $p = 4k + 3\ (k \in \mathbb{Z})$ thì $x$ và $y$ cùng chia hết cho $p$.*

Thật vậy, nếu $x \vdots p$ thì $y \vdots p$ hoặc ngược lại.

Giả sử $x, y$ cùng không chia hết cho $p$, áp dụng định lí Fermat ta có:

$$x^{p-1} = x^{4k+2} \equiv 1 \pmod{p}, \qquad y^{p-1} = y^{4k+2} \equiv 1 \pmod{p}.$$

Do đó $x^{4k+2} + y^{4k+2} \equiv 2 \pmod{p}$.

Lại có $x^{4k+2} + y^{4k+2} = (x^2 + y^2)M$ và $x^2 + y^2 \vdots p$ nên $x^{4k+2} + y^{4k+2} \vdots p \Rightarrow 2 \vdots p$. Điều đó không thể được vì $p$ là một số nguyên tố lớn hơn $2$. Vậy phải có $x \vdots p$ và $y \vdots p$.

*Trở lại bài toán.* Ta có $2004 = 4 \cdot 3 \cdot 167$ và $A = x^2 + y^2 \vdots 2004$ nên $A \vdots 4,\ A \vdots 3,\ A \vdots 167$.

Vì $A = x^2 + y^2 \vdots 4$ nên $x, y$ là các số cùng chẵn. Trong trường hợp ngược lại, theo nhận xét 1, $A$ chia cho $4$ chỉ có số dư là $1$ hoặc $2$.

Mặt khác, vì $3$ và $167$ đều là các số nguyên tố dạng $4k + 3$ nên theo nhận xét 2, ta được $x, y$ cùng chia hết cho $3$ và $167$.

Vậy $x, y$ cùng chia hết cho $2 \cdot 3 \cdot 167 = 1002$ nên $A = x^2 + y^2 \vdots 2 \cdot 1002^2$. Do đó $A = x^2 + y^2$ có giá trị nhỏ nhất bằng $2 \cdot 1002^2$ và giá trị đó đạt được khi $x = y = 1002$.

**Nhận xét.**
1. Hầu hết các bạn tham gia giải bài toán này có lời giải đúng và theo cách trên. Các nhận xét 1 và 2 trong bài rất có ích cho các bạn khi giải các bài toán liên quan tới tính chia hết của các số nguyên.
2. Một số bạn đã mắc sai lầm là dùng bất đẳng thức $x^2 + y^2 \ge 2xy$ với dấu đẳng thức xảy ra khi $x = y$ để kết luận về giá trị nhỏ nhất của $x^2 + y^2$ (!). Lưu ý rằng vế phải của bất đẳng thức bằng $2xy$ không phải là một hằng số nên không thể kết luận $x^2 + y^2$ có giá trị nhỏ nhất khi đẳng thức xảy ra.
3. Nhiều bạn có lời giải tốt đến từ Bắc Giang, Vĩnh Phúc, Hà Nội, Hà Tây, Hưng Yên, Hải Phòng, Thanh Hóa, Nghệ An, Quảng Trị, Quảng Bình, Bình Định, Khánh Hòa, Đăk Lăk (như Thân Văn Chính, Mạc Thế Trường, Lê Quang Huy, Phạm Duy Long, Nguyễn Lệnh Dũng, Nguyễn Thị Mai, Phạm Duy Hiệp, Trịnh Quang Thanh, Nguyễn Đức Công, Võ Văn Tuấn...).

*NGUYỄN ANH DŨNG*

## Bài T4/340

*Giải phương trình*

$$13\sqrt{x - 1} + 9\sqrt{x + 1} = 16x. \qquad (1)$$

**Lời giải.** Điều kiện: $x \ge 1$ $(*)$.

**Cách 1.** $(1) \Leftrightarrow$

$$13\left((x - 1) - \sqrt{x - 1} + \frac{1}{4}\right) + 3\left((x + 1) - 3\sqrt{x + 1} + \frac{9}{4}\right) = 0$$

$$\Leftrightarrow 13\left(\sqrt{x - 1} - \frac{1}{2}\right)^2 + 3\left(\sqrt{x + 1} - \frac{3}{2}\right)^2 = 0$$

$$\Leftrightarrow \begin{cases} \sqrt{x - 1} - \dfrac{1}{2} = 0 \\[6pt] \sqrt{x + 1} - \dfrac{3}{2} = 0 \end{cases} \Leftrightarrow x = \frac{5}{4} \quad \text{(thỏa mãn } (*)\text{)}.$$

Vậy PT $(1)$ có nghiệm $x = \dfrac{5}{4}$.

**Cách 2.** Áp dụng bất đẳng thức Cauchy:

$$13\sqrt{x - 1} + 9\sqrt{x + 1} = 13 \cdot 2 \cdot \frac{1}{2}\sqrt{x - 1} + 3 \cdot 2 \cdot \frac{3}{2}\sqrt{x + 1}$$

$$\le 13\left(x - 1 + \frac{1}{4}\right) + 3\left(x + 1 + \frac{9}{4}\right) = 16x. \qquad (2)$$

Dấu "$=$" xảy ra

$$\Leftrightarrow \begin{cases} \sqrt{x - 1} = \dfrac{1}{2} \\[6pt] \sqrt{x + 1} = \dfrac{3}{2} \end{cases} \Leftrightarrow x = \frac{5}{4} \quad \text{(thỏa mãn } (*)\text{)}.$$

Phương trình $(1)$ có nghiệm $\Leftrightarrow$ dấu "$=$" ở $(2)$ xảy ra. Vậy $(1)$ có nghiệm $x = \dfrac{5}{4}$.

**Cách 3.** Áp dụng BĐT Bunhiacovski:

$$A = 13\sqrt{x - 1} + 9\sqrt{x + 1} = \sqrt{13}\cdot\sqrt{13x - 13} + \sqrt{27}\cdot\sqrt{3x + 3}$$

$$\le \sqrt{(13 + 27)(13x - 13 + 3x + 3)} = \sqrt{40(16x - 10)}$$

$$\Rightarrow A \le 2\sqrt{10(16x - 10)} \le 10 + 16x - 10 = 16x \quad \text{(bất đẳng thức Cauchy)}.$$

PT $(1)$ có nghiệm khi và chỉ khi dấu "$=$" ở bất đẳng thức Bunhiacovski và dấu "$=$" ở bất đẳng thức Cauchy xảy ra

$$\Leftrightarrow \begin{cases} \dfrac{\sqrt{13x - 13}}{\sqrt{13}} = \dfrac{\sqrt{3x + 3}}{\sqrt{27}} \\[8pt] 10 = 16x - 10 \end{cases} \Leftrightarrow x = \frac{5}{4} \quad \text{(thỏa mãn } (*)\text{)}.$$

Vậy $(1)$ có nghiệm $x = \dfrac{5}{4}$.

**Nhận xét.** Có 5 bạn giải sai, còn lại đều đúng; cách giải chủ yếu như 3 cách trên. Các bạn có lời giải tốt đến từ Hải Dương, Hưng Yên, Hà Tây, Nghệ An, Quảng Bình (như Nguyễn Huy Hoàng, Đỗ Thu Hà, Lương Xuân Huy, Nguyễn Hữu Ngọc Linh, Phạm Anh Minh, Nguyễn Phi Hùng...).

*TRẦN HỮU NAM*

## Bài T5/340

*Tìm giá trị nhỏ nhất và lớn nhất của biểu thức*

$$P = \frac{x + y}{1 + z} + \frac{y + z}{1 + x} + \frac{z + x}{1 + y},$$

*trong đó $x, y, z$ là các số thực thuộc đoạn $\left[\dfrac{1}{2}; 1\right]$.*

**Lời giải.** *(Dựa theo bạn Phạm Huy Long, 8H, THCS Lê Quý Đôn, Hà Nội).*

- Vì $x, y, z$ thuộc đoạn $\left[\dfrac{1}{2}; 1\right]$ nên $x + y \ge 1,\ y + z \ge 1,\ z + x \ge 1$. Do đó $x + y + z \ge 1 + x;\ x + y + z \ge 1 + y;\ x + y + z \ge 1 + z$.

Vì vậy

$$P \ge \frac{x + y}{x + y + z} + \frac{y + z}{x + y + z} + \frac{z + x}{x + y + z} = \frac{2(x + y + z)}{x + y + z} = 2.$$

$P = 2$ khi và chỉ khi $x + y = y + z = z + x = 1$, suy ra $x = y = z = \dfrac{1}{2}$. Vậy giá trị nhỏ nhất của $P$ là $2$.

- Do $x, y, z$ thuộc đoạn $\left[\dfrac{1}{2}; 1\right]$ nên $\dfrac{1}{2} \le x \le 1;\ \dfrac{1}{2} \le y \le 1;\ \dfrac{1}{2} \le z \le 1$. Suy ra

$$P = \frac{x}{1 + z} + \frac{y}{1 + z} + \frac{y}{1 + x} + \frac{z}{1 + x} + \frac{z}{1 + y} + \frac{x}{1 + y}$$

$$\le \frac{x}{x + z} + \frac{y}{y + z} + \frac{y}{y + z} + \frac{z}{z + x} + \frac{z}{z + y} + \frac{x}{x + y}$$

$$= \left(\frac{x}{x + z} + \frac{z}{z + x}\right) + \left(\frac{y}{y + z} + \frac{z}{z + y}\right) + \left(\frac{y}{y + x} + \frac{x}{x + y}\right) = 3.$$

$P = 3$ khi và chỉ khi $x = y = z = 1$. Vậy giá trị lớn nhất của $P$ là $3$.

**Nhận xét.** Một số bạn đã giải ra đúng đáp số nhưng lại dựa trên những suy luận sai như $z \le 1 \Rightarrow \dfrac{1 + z - x - y}{1 + z} \le \dfrac{1 + z - x - y}{2}$ hay "$P$ nhỏ nhất (lớn nhất) khi và chỉ khi $x + y, y + z, z + x$ nhỏ nhất (lớn nhất)". Các bạn có lời giải tốt đến từ Hà Tây, Hưng Yên, Thanh Hóa, Nghệ An (như Nguyễn Lệnh Dũng, Lương Xuân Huy, Nguyễn Huy Linh, Trần Anh Ngọc, Nguyễn Mạnh Tuấn, Phan Sỹ Quang, Nguyễn Đức Công...).

*PHẠM THỊ BẠCH NGỌC*

## Bài T6/340

*Cho tam giác $ABC$. Lấy điểm $M$ nằm trong tam giác. $AM$ cắt $BC$ tại điểm $E$, $CM$ cắt $AB$ tại điểm $F$. Gọi $N$ là điểm đối xứng của $B$ qua trung điểm của $EF$. Chứng minh rằng đường thẳng $MN$ luôn đi qua một điểm cố định khi điểm $M$ di động bên trong tam giác $ABC$.*

**Lời giải.** Dựng hình bình hành $ABCD$. Gọi $I$ là giao của $AE$ và $FN$, $K$ là giao của $CF$ và $NE$, $H$ là giao của $DN$ và $EF$, $P$ là giao của $DN$ và $BC$ (và $L$ là giao của $FN$ với $CD$). Ta có tứ giác $BENF$ là hình bình hành.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/344/figures/giai-t6-340.svg' | relative_url }}" alt="Hình vẽ lời giải bài T6/340">
</figure>

Suy ra

$$\frac{IF}{IN} = \frac{FA}{EN};\qquad \frac{KN}{KE} = \frac{FN}{EC};\qquad \frac{HE}{HF} = \frac{PE}{FN}. \qquad (1)$$

Mặt khác $\dfrac{PE}{NE} = \dfrac{NL}{DL} = \dfrac{EC}{FA}$ nên

$$PE = \frac{NE \times EC}{FA} \quad \text{hay} \quad \frac{PE}{FN} = \frac{NE \times EC}{FN \times FA}. \qquad (2)$$

Từ $(1)$ và $(2)$ ta suy ra

$$\frac{IF}{IN} \times \frac{KN}{KE} \times \frac{HE}{HF} = 1.$$

Theo định lí Ceva ta có $NH, FK, EI$ đồng quy, suy ra $D, N, M$ thẳng hàng. Vậy $MN$ luôn đi qua điểm $D$ cố định khi $M$ di động trong tam giác $ABC$.

Chứng minh trên vẫn đúng khi $DN$ cắt $BC$ tại $P$ nằm trong đoạn $BC$.

**Nhận xét.** Giải tốt bài này có các bạn: Trần Việt Hưng (Hà Nội), Nguyễn Huy Hoàng (Hải Dương), Bùi Hoàng Toán (Nghệ An), Nguyễn Phi Hùng (Quảng Bình), Nguyễn Văn Lương (Quảng Trị), Võ Văn Tuấn (Đăk Lăk).

*VŨ KIM THỦY*

## Bài T7/340

*Cho tam giác $ABC$ với $BC = a,\ CA = b,\ AB = c$. Gọi $S$ là diện tích tam giác $ABC$. Chứng minh rằng*

$$S \le \frac{\sqrt{3}}{4}\sqrt[3]{a^2b^2c^2}.$$

*Đẳng thức xảy ra khi nào?*

**Lời giải.** *(Theo bạn Võ Văn Tuấn, 9A5, THCS Nguyễn Du, Krông Buk, Đăk Lăk và Trần Việt Hưng, 9G, THCS TTr Yên Viên, Gia Lâm, Hà Nội).*

Trước hết ta chứng minh hai nhận xét quen thuộc sau.

**Nhận xét 1.** *Với $R$ là bán kính đường tròn ngoại tiếp tam giác $ABC$ thì $S \le \dfrac{3\sqrt{3}}{4}R^2$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/344/figures/giai-t7-340.svg' | relative_url }}" alt="Hình vẽ lời giải bài T7/340">
</figure>

Thật vậy, gọi $O$ là tâm đường tròn ngoại tiếp $\triangle ABC$. Dựng $AH \perp BC$ và $OM \perp BC$ (hình vẽ). Ta có $AH \le AM \le OA + OM = R + x$ ($x = OM$, khi $O$ trùng $M$ ta coi $x = 0$). Mặt khác áp dụng định lí Pythagore cho tam giác vuông $OMB$ ta được $BC = 2\sqrt{R^2 - x^2}$. Do đó theo BĐT Cauchy:

$$S \le (R + x)\sqrt{R^2 - x^2} = \frac{\sqrt{3}}{3}\sqrt{(R + x)^2(3R^2 - 3x^2)}$$

$$\le \frac{\sqrt{3}}{6}\left(R^2 + 2Rx + x^2 + 3R^2 - 3x^2\right)$$

$$= \frac{\sqrt{3}}{3}\left[-\left(x - \frac{R}{2}\right)^2 + \frac{9R^2}{4}\right] \le \frac{3\sqrt{3}}{4}R^2 \quad \text{(đpcm)}.$$

**Nhận xét 2.** *Ta có hệ thức $4RS = abc$.*

Thật vậy, gọi $I$ là điểm đối xứng với $A$ qua $O$ thì $\triangle AHB \backsim \triangle ACI$. Từ đó $AB \cdot AC = AH \cdot AI$, dẫn đến $AB \cdot AC \cdot BC = (AH \cdot BC) \cdot AI$ hay $abc = 4RS$.

*Trở lại bài toán*, theo nhận xét 1:

$$S \le \frac{3\sqrt{3}}{4}R^2 \Rightarrow S^3 \le \frac{3\sqrt{3}}{4}(RS)^2.$$

Kết hợp với nhận xét 2 thì $S^3 \le \dfrac{3\sqrt{3}}{4}\left(\dfrac{abc}{4}\right)^2$. Vậy

$$S \le \frac{\sqrt{3}}{4}\sqrt[3]{a^2b^2c^2} \quad \text{(đpcm)}.$$

Đẳng thức xảy ra khi và chỉ khi tam giác $ABC$ đều.

**Nhận xét.**
1. Tòa soạn nhận được nhiều cách giải khác nhau như dùng $\sin A + \sin B + \sin C \le \dfrac{3\sqrt{3}}{2}$, hoặc dùng $a^2 + b^2 + c^2 \ge 4S\sqrt{3}$ và công thức G.W. Leibniz $MG^2 = \dfrac{1}{3}(MA^2 + MB^2 + MC^2) - \dfrac{1}{9}(a^2 + b^2 + c^2)$ $(1)$. Tuy nhiên nhiều bạn ở bậc THCS sử dụng các công cụ mạnh đó mà không chứng minh!
2. Nếu xuất phát từ $(1)$ và BĐT Bunhiacovski thì ta có BĐT $a + b + c \le 3\sqrt{3}\,R$. Lúc này ta nhận được kết quả tốt hơn như sau: $S \le \left(\dfrac{3\sqrt{3}}{4}\right)\cdot\left(\dfrac{abc}{a + b + c}\right)$. Đẳng thức xảy ra khi tam giác $ABC$ đều.
3. Các bạn có lời giải đúng và gọn: Lê Duy Dũng, Nguyễn Huy Hoàng (Vĩnh Phúc), Lương Xuân Huy (Hưng Yên), Trần Anh Ngọc (Thanh Hóa), Nguyễn Cảnh Thông, Phan Sỹ Quang, Nguyễn Đức Công (Nghệ An).

*HỒ QUANG VINH*

## Bài T8/340

*Cho $f(x)$ là đa thức bậc ba với các hệ số nguyên và hệ số cao nhất bằng $1$. Biết rằng $f(0) + f(1) + f(-1)$ không chia hết cho $3$. Tìm $\lim\left\{\sqrt[3]{f(n)}\right\}$ khi số tự nhiên $n$ dần tới vô hạn, trong đó kí hiệu $\{x\}$ chỉ phần thập phân dương của số thực $x$ ($0 \le \{x\} < 1$).*

**Lời giải.** *(Dựa trên lời giải của bạn Phùng Hoàng Đức, 11A, THPT chuyên Vĩnh Phúc).*

Giả sử $f(x) = x^3 + ax^2 + bx + c$ với $a, b, c \in \mathbb{Z}$.

Ta có $f(0) + f(1) + f(-1) = 2a + 3c \not\vdots 3$ nên $a \not\vdots 3$.

Đặt $a = 3k + r$ ($r \in \{1, 2\}$). Ta có

$$f(n) = (n + k)^3 + rn^2 + (b - 3k^2)n + c - k^3.$$

Khi $n$ đủ lớn thì $rn^2 + (b - 3k^2)n + c - k^3 > 0$, do đó $f(n) > (n + k)^3$ khi $n$ đủ lớn.

Lại có

$$f(n) = (n + k + 1)^3 + (r - 3)n^2 + (b - 3(k + 1)^2)n + c - (k + 1)^3.$$

Khi $n$ đủ lớn thì $(r - 3)n^2 + (b - 3(k + 1)^2)n + c - (k + 1)^3 < 0$, do đó nếu $n$ đủ lớn thì

$$(n + k)^3 < f(n) < (n + k + 1)^3.$$

Suy ra $\left[\sqrt[3]{f(n)}\right] = n + k$ khi $n$ đủ lớn, trong đó $[x]$ kí hiệu phần nguyên của số $x$.

Vậy

$$\lim_{n\to\infty}\left\{\sqrt[3]{f(n)}\right\} = \lim_{n\to\infty}\left(\sqrt[3]{f(n)} - (n + k)\right) = \lim_{n\to\infty}\frac{f(n) - (n + k)^3}{\left(\sqrt[3]{f(n)}\right)^2 + \sqrt[3]{f(n)}(n + k) + (n + k)^2}.$$

Thay $f(n) = n^3 + (3k + r)n^2 + bn + c$ vào ta thấy

$$\lim_{n\to\infty}\left\{\sqrt[3]{f(n)}\right\} = \frac{r}{3} = \left\{\frac{a}{3}\right\}.$$

**Nhận xét.** Các bạn tham gia giải bài này đều làm đúng. Các bạn có lời giải tốt đến từ Hà Nội, Hà Tây, Thanh Hóa, Nghệ An, Hà Tĩnh, Quảng Bình, Khánh Hòa, Đăk Lăk, Cần Thơ (như Đào Văn Thịnh, Nguyễn Văn Ngọc, Hoàng Vũ Hạnh, Lê Ngọc Thạch, Nguyễn Nhật Linh, Đặng Ngọc Thanh, Nguyễn Thị Hoàng Oanh, Đỗ Thanh Tùng, Võ Quốc Bá Cẩn).

*ĐẶNG HÙNG THẮNG*

## Bài T9/340

*Có tồn tại chăng hàm số $f : (0; +\infty) \to (0; +\infty)$ thỏa mãn điều kiện*

$$f^2(x) \ge f(x + y)(f(x) + y) \qquad (1)$$

*với mọi số thực dương $x, y$?*

**Lời giải.** *(Đa số các bạn).*

Nhận xét rằng nếu tồn tại $f(x)$ thỏa mãn đề bài thì hàm đó là nghịch biến trong $(0; +\infty)$.

Thật vậy, từ $(1)$ suy ra

$$f(x) - f(x + t) \ge \frac{tf(x)}{f(x) + t}, \quad \forall x, t > 0. \qquad (2)$$

Từ $(2)$ ta thu được $f(x) > f(y)$ khi $0 < x < y$.

Cố định $x > 0$ và chọn số tự nhiên $n$ sao cho $nf(x + 1) \ge 1$. Khi đó, hiển nhiên

$$nf\!\left(x + \frac{k}{n}\right) \ge 1, \quad \forall k = 0, 1, \dots, n - 1.$$

Từ $(2)$, ta có

$$f\!\left(x + \frac{k}{n}\right) - f\!\left(x + \frac{k + 1}{n}\right) \ge \frac{\dfrac{1}{n}f\!\left(x + \dfrac{k}{n}\right)}{f\!\left(x + \dfrac{k}{n}\right) + \dfrac{1}{n}} \ge \frac{1}{2n}, \quad \forall k = 0, 1, \dots, n - 1.$$

Cộng theo vế $n$ bất đẳng thức trên, ta thu được

$$f(x) - f(x + 1) \ge \frac{1}{2}.$$

Tiếp theo, vẫn cố định $x$ và chọn $m \ge 2f(x)$, ta được

$$f(x) - f(x + m) = \sum_{i=0}^{m-1} \left[f(x + i) - f(x + i + 1)\right] \ge \frac{m}{2} \ge f(x),$$

do đó $f(x + m) \le 0$, mâu thuẫn với giả thiết. Vậy không tồn tại hàm $f(x)$ thỏa mãn đề bài.

**Nhận xét.** Bạn Vũ Văn Quang (12A1, THPT chuyên Vĩnh Phúc) phát hiện ra đây chính là đề bài toán thi Olympic Bulgaria 1998 (vòng 3). Có rất nhiều bạn giải được và đa số các bạn đều giải tương tự như cách đã trình bày ở trên, cũng chính là lời giải chính thống đã được đề xuất. Một số bạn sử dụng kiến thức tam thức bậc hai để lập luận sự không tồn tại, nhưng các lập luận đó không áp dụng được cho bài toán dạng phương trình và bất phương trình.

*NGUYỄN VĂN MẬU*

## Bài T10/340

*Chứng minh rằng*

$$\sum_{i=1}^{n}\sum_{j=1}^{n}\frac{a_i a_j}{C_{k+i+j}^{k+2}} \ge 0,$$

*trong đó $n, k$ là các số nguyên không âm, $n > 1$, $\{a_1, a_2, \dots, a_n\}$ là một bộ $n$ số thực bất kì và $C_m^r = \dfrac{m!}{r!(m - r)!}$.*

**Lời giải.** *(Dựa theo bạn Nguyễn Thị Hoàng Oanh, 11T, THPT Lê Quý Đôn, Nha Trang, Khánh Hòa).*

Xét đa thức

$$P_k(x) = \sum_{i=1}^{n}\sum_{j=1}^{n}\frac{a_i a_j}{C_{k+i+j}^{k+2}}\cdot x^{k+i+j}.$$

Chúng ta sẽ chứng minh $P_k(x) \ge 0$ $(1)$ bằng quy nạp theo $k = -1, 0, 1, \dots$ (chú ý với cả $k = -1$) với mọi $x \ge 0$.

Với $k = -1$:

$$P_{-1}(x) = \sum_{i=1}^{n}\sum_{j=1}^{n}\frac{a_i a_j}{i + j - 1}\cdot x^{i+j-1},$$

$$P'_{-1}(x) = \sum_{i=1}^{n}\sum_{j=1}^{n} a_i a_j \cdot x^{i+j-2} = \left(\sum_{i=1}^{n} a_i x^{i-1}\right)^2 \ge 0 \quad \text{với mọi } x > 0. \qquad (2)$$

Do đó $P_{-1}(x)$, với $x \ge 0$, là hàm số đồng biến. Hệ quả: $P_{-1}(x) \ge P_{-1}(0) = 0$ với mọi $x \ge 0$.

Giả sử khẳng định $(1)$ đã đúng với $k = -1, 0, 1, \dots, m$, ta chứng minh nó cũng đúng với $k = m + 1$. Thật vậy:

$$P_{m+1}(x) = \sum_{i=1}^{n}\sum_{j=1}^{n}\frac{a_i a_j}{C_{m+i+j+1}^{m+3}}\cdot x^{m+i+j+1},$$

$$P'_{m+1}(x) = \sum_{i=1}^{n}\sum_{j=1}^{n}\frac{a_i a_j (m + i + j + 1)}{C_{m+i+j+1}^{m+3}}\cdot x^{m+i+j} = (m + 3)\sum_{i=1}^{n}\sum_{j=1}^{n}\frac{a_i a_j}{C_{m+i+j}^{m+2}}\cdot x^{m+i+j} = (m + 3)P_m(x) \ge 0$$

với mọi $x > 0$ theo giả thiết quy nạp. Bởi vậy $P_{m+1}(x)$ với $x \ge 0$ là hàm số đồng biến. Do đó $P_{m+1}(x) \ge P_{m+1}(0) = 0$ với mọi $x \ge 0$.

Như vậy khẳng định $(1)$ đã được chứng minh. Nói riêng ta có $P_k(1) \ge P_k(0) = 0$. Đây là khẳng định của bài toán. Chú ý từ $(2)$ ta thấy $P_{-1}(1) = P_{-1}(0) = 0$ khi và chỉ khi $\sum_{i=1}^{n} a_i x^{i-1} = 0$ với mọi $0 < x < 1$, tương đương với $a_1 = a_2 = \dots = a_n = 0$ (do $\sum_{i=1}^{n} a_i x^{i-1}$ là đa thức). Từ đó suy ra với mọi $k$ nguyên, $k \ge -1$, $P_k(1) = 0$ khi và chỉ khi $a_1 = a_2 = \dots = a_n = 0$.

**Nhận xét.** Bài toán này thuộc phần ứng dụng của đạo hàm trong chứng minh bất đẳng thức. Các bạn có lời giải tốt đến từ Hà Tây, Vĩnh Phúc, Thanh Hóa, Bà Rịa – Vũng Tàu, Bạc Liêu (như Lã Vĩnh Hòa, Dương Minh Hùng, Trịnh Ngọc Tú, Trần Tấn Phong, Vũ Văn Quang, Trịnh Văn Vương, Trần Văn Linh, Trần Mỹ Linh).

*NGUYỄN MINH ĐỨC*

## Bài T11/340

*Cho tam giác $ABC$ với các cạnh $BC = a,\ CA = b,\ AB = c$. Gọi $I$ là tâm đường tròn nội tiếp tam giác $ABC$. Đặt $IA = d_a,\ IB = d_b,\ IC = d_c$. Chứng minh rằng*

$$\sqrt{a(bc - d_a^2)} + \sqrt{b(ca - d_b^2)} + \sqrt{c(ab - d_c^2)} \le \sqrt{6abc}.$$

**Lời giải.** *(Theo bạn Trần Lê Khanh, THPT chuyên Lý Tự Trọng, Cần Thơ).*

Trước hết, xin giới thiệu một bổ đề.

**Bổ đề.** *Cho tam giác $ABC$, $I$ là tâm đường tròn nội tiếp. Ta có*

$$aIA^2 + bIB^2 + cIC^2 = abc.$$

Bổ đề trên khá quen thuộc và có nhiều cách chứng minh. Xin giới thiệu một cách chứng minh khá thú vị sau. Kí hiệu $S(\cdot)$ chỉ diện tích đa giác.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/344/figures/giai-t11-340.svg' | relative_url }}" alt="Hình vẽ lời giải bài T11/340">
</figure>

Giả sử đường tròn nội tiếp $(I)$ tiếp xúc với $BC, CA, AB$ theo thứ tự tại $D, E, F$ (hình vẽ). Gọi $K$ là điểm đối xứng của $I$ qua $AC$. Dễ thấy

$$\frac{S(AFIE)}{S(ABC)} = \frac{S(AIK)}{S(ABC)} = \frac{AI \cdot AK}{AB \cdot AC} = \frac{IA^2}{bc}.$$

Tương tự như vậy, ta có

$$\frac{S(BDIF)}{S(ABC)} = \frac{IB^2}{ca};\qquad \frac{S(CEID)}{S(ABC)} = \frac{IC^2}{ab}.$$

Suy ra

$$\frac{IA^2}{bc} + \frac{IB^2}{ca} + \frac{IC^2}{ab} = \frac{S(AFIE) + S(BDIF) + S(CEID)}{S(ABC)} = 1 \Rightarrow aIA^2 + bIB^2 + cIC^2 = abc.$$

*Trở lại việc giải bài toán.* Theo bất đẳng thức Bunhiacovski ta có

$$\sqrt{a(bc - d_a^2)} + \sqrt{b(ac - d_b^2)} + \sqrt{c(ab - d_c^2)} \le \sqrt{(1 + 1 + 1)\left(a(bc - d_a^2) + b(ca - d_b^2) + c(ab - d_c^2)\right)}$$

$$= \sqrt{3 \cdot (3abc - abc)} = \sqrt{6abc} \quad \text{(theo bổ đề)}.$$

**Nhận xét.**
1. Đây là bài toán dễ, rất nhiều bạn tham gia giải và đều giải đúng. Tuy nhiên, một số bạn giải quá dài.
2. Nhiều bạn không sử dụng bổ đề vẫn giải ngắn gọn nhờ cách biểu diễn sau:

$$a(bc - d_a^2) = \frac{2a^2bc}{a + b + c};\quad b(ca - d_b^2) = \frac{2b^2ac}{a + b + c};\quad c(ab - d_c^2) = \frac{2c^2ab}{a + b + c}.$$

3. Bạn Trần Thế Dũng (10/1, THPT Nghèn, Can Lộc, Hà Tĩnh) đã sử dụng nhận xét: *"Với mọi điểm $M \in \triangle ABC$, ta có $aMA^2 + bMB^2 + cMC^2 = aIA^2 + bIB^2 + cIC^2 + (a + b + c)MI^2 \ge abc$"* để chứng minh bất đẳng thức tổng quát: *"Với mọi điểm $M$ trong tam giác $ABC$, ta có $\sqrt{a(bc - MA^2)} + \sqrt{b(ca - MB^2)} + \sqrt{c(ab - MC^2)} \le \sqrt{6abc}$."*
4. Các bạn có lời giải tốt đến từ Vĩnh Phúc, Thanh Hóa, Nghệ An, Bà Rịa – Vũng Tàu, Bến Tre, Vĩnh Long (như Hà Phương Thảo, Nguyễn Văn Thức, Mai Quang Khang, Phan Quỳnh Trang, Ninh Thế Long, Huỳnh Tấn Đạt, Nguyễn Thành Trung).

*NGUYỄN MINH HÀ*

## Bài T12/340

*Cho tứ diện đều $A_1A_2A_3A_4$ có cạnh bằng $c$. Gọi $(P)$ là mặt phẳng quay quanh tâm của tứ diện. Gọi $B_i$ lần lượt là hình chiếu của $A_i\ (i = 1, 2, 3, 4)$ trên mặt phẳng $(P)$. Tìm giá trị lớn nhất của tổng*

$$T = A_1B_1^4 + A_2B_2^4 + A_3B_3^4 + A_4B_4^4$$

*theo $c$ và xác định vị trí của mặt phẳng $(P)$ lúc đó.*

**Lời giải.** *(Dựa theo Phạm Khắc Thành, 11A, THPT Triệu Sơn III, Thanh Hóa).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/344/figures/giai-t12-340.svg' | relative_url }}" alt="Hình vẽ lời giải bài T12/340">
</figure>

Gọi $Q$ là trọng tâm tứ diện $A_1A_2A_3A_4$. Dựng hình lập phương ngoại tiếp tứ diện đều $A_1A_2A_3A_4$, hình lập phương này có độ dài cạnh bằng $a = \dfrac{c}{2}\sqrt{2}$. Chọn hệ tọa độ Descartes vuông góc $Oxyz$ sao cho $A_1 \in Ox,\ A_2 \in Oy,\ A_3 \in Oz$. Khi đó, trong hệ tọa độ này ta có

$$A_1(a; 0; 0),\quad A_2(0; a; 0),\quad A_3(0; 0; a),\quad A_4(a; a; a) \quad \text{và} \quad Q\!\left(\frac{a}{2}; \frac{a}{2}; \frac{a}{2}\right).$$

Mặt phẳng $(P)$ đi qua $Q$ nên phương trình của nó có dạng $\alpha x + \beta y + \gamma z = \dfrac{a}{2}(\alpha + \beta + \gamma)$, với $\alpha^2 + \beta^2 + \gamma^2 > 0$.

Sử dụng công thức tính khoảng cách, ta được

$$A_1B_1^2 = \frac{a^2}{4}\cdot\frac{(\beta + \gamma - \alpha)^2}{\alpha^2 + \beta^2 + \gamma^2}$$

và ba biểu thức tương tự đối với $A_2B_2,\ A_3B_3$ và $A_4B_4$. Từ đó ta được

$$T = \frac{a^4}{16}\cdot\frac{(\alpha + \beta + \gamma)^4 + (\beta + \gamma - \alpha)^4 + (\gamma + \alpha - \beta)^4 + (\alpha + \beta - \gamma)^4}{(\alpha^2 + \beta^2 + \gamma^2)^2}$$

$$= \frac{a^4}{4}\cdot\frac{\alpha^4 + \beta^4 + \gamma^4 + 6(\alpha^2\beta^2 + \beta^2\gamma^2 + \gamma^2\alpha^2)}{(\alpha^2 + \beta^2 + \gamma^2)^2} \qquad (1)$$

$$\le \frac{a^4}{4}\cdot\frac{7}{3}\cdot\frac{\alpha^4 + \beta^4 + \gamma^4 + 2(\alpha^2\beta^2 + \beta^2\gamma^2 + \gamma^2\alpha^2)}{(\alpha^2 + \beta^2 + \gamma^2)^2} = \frac{7a^4}{12} = \frac{7}{48}c^4. \qquad (2)$$

Đẳng thức xảy ra khi và chỉ khi $\alpha^2 = \beta^2 = \gamma^2$.

Vậy $\max T = \dfrac{7}{48}c^4$, đạt được khi và chỉ khi mặt phẳng $(P)$ có phương trình là một trong số các phương trình sau:

$$x + y + z = \frac{3c}{4}\sqrt{2};\qquad -x + y + z = \frac{c}{4}\sqrt{2};\qquad x - y + z = \frac{c}{4}\sqrt{2};\qquad x + y - z = \frac{c}{4}\sqrt{2}.$$

Tóm lại có tất cả $4$ vị trí mặt phẳng $(P)$ để tổng trên đạt giá trị lớn nhất. Đó chính là $4$ mặt phẳng đi qua tâm $Q$ của tứ diện đều và song song với một trong bốn mặt của nó.

**Nhận xét.** Để từ đẳng thức $(1)$ suy ra BĐT $(2)$ ta chỉ cần sử dụng BĐT cơ bản $3(\alpha^2\beta^2 + \beta^2\gamma^2 + \gamma^2\alpha^2) \le (\alpha^2 + \beta^2 + \gamma^2)^2$. Các bạn có lời giải tốt đến từ Vĩnh Phúc, Phú Thọ, Hà Tây, Thanh Hóa, Nghệ An, Thừa Thiên – Huế, Quảng Ngãi, Phú Yên, Đồng Tháp, Cần Thơ (như Nguyễn Xuân Thọ, Nguyễn Quang Huy, Trịnh Ngọc Tú, Nguyễn Hải, Đặng Công Vinh, Nguyễn Tuấn Minh, Đỗ Tiến Vũ, Nguyễn Tuấn Dũng, Phạm Tuấn Khải, Vũ Quốc Bá Cẩn).

*NGUYỄN ĐĂNG PHẤT*

## Bài L1/340

*Một vệ tinh chuyển động theo một quỹ đạo tròn ở độ cao cách mặt Trái Đất bằng bán kính $R$ của Trái Đất. Tại một thời điểm nào đó, từ vệ tinh phóng ra một trạm thăm dò đi tới một hành tinh khác, sau đó phần còn lại của vệ tinh chuyển động theo một quỹ đạo elip đi tới gần mặt Trái Đất ở điểm đối diện với điểm xuất phát của trạm. Hỏi khối lượng của trạm thăm dò có thể chiếm một phần cực đại bằng bao nhiêu khối lượng của vệ tinh? Cho biết thế năng của một vật khối lượng $m$ trong trường hấp dẫn của một vật khối lượng $M$ bằng $W_t = -G\dfrac{Mm}{R}$.*

**Lời giải.** Kí hiệu $M, m$ tương ứng là khối lượng ban đầu của vệ tinh và khối lượng của trạm. Để có lợi về mặt năng lượng, truyền cho trạm vận tốc $\vec{u}$ cùng hướng với vận tốc $\vec{v_0}$ của vệ tinh, khi đó vệ tinh thu vận tốc $\vec{v}$ hướng ngược lại. Áp dụng định luật bảo toàn động lượng:

$$Mv_0 = mu - (M - m)v, \quad \text{với } v_0 = \sqrt{G\frac{M_{\text{đ}}}{2R}}$$

(vì vệ tinh chuyển động trên quỹ đạo tròn bán kính $2R$; $M_{\text{đ}}$ là khối lượng Trái Đất). Từ đó

$$\frac{m}{M} = \frac{v_0 + v}{u + v}. \qquad (1)$$

Cơ năng toàn phần của trạm lúc phóng bằng không: $\dfrac{mu^2}{2} - G\dfrac{mM_{\text{đ}}}{2R} = 0$, suy ra

$$u = \sqrt{\frac{GM_{\text{đ}}}{R}}. \qquad (2)$$

Theo định luật bảo toàn năng lượng:

$$\frac{(M - m)v^2}{2} - G\frac{(M - m)M_{\text{đ}}}{2R} = \frac{(M - m)v'^2}{2} - G\frac{(M - m)M_{\text{đ}}}{R} \qquad (3)$$

với $v'$ là vận tốc tại điểm tiếp đất. Mặt khác, theo định luật Kepler:

$$2Rv = Rv'. \qquad (4)$$

Từ $(3)$ và $(4)$ tìm được $v = \sqrt{\dfrac{GM_{\text{đ}}}{3R}}$.

Thay các giá trị của $v_0, v$ và $u$ vào $(1)$ ta được:

$$\frac{m}{M} = \frac{\sqrt{2} + \sqrt{3}}{\sqrt{2} + \sqrt{6}} \approx 0{,}81.$$

**Nhận xét.** Các bạn có lời giải đúng và gọn đến từ Vĩnh Phúc, Phú Thọ, Bắc Ninh, Hà Nội, Hải Phòng, Hưng Yên, Thái Bình, Thanh Hóa, Nghệ An, Quảng Ngãi, Bình Định (như Vũ Ngọc Quang, Phạm Đăng Hải, Trần Thái Hà, Trần Đình Vinh, Đào Hải Anh, Trần Khánh Hoàn, Nguyễn Văn Thành, Phạm Khắc Thành, Lê Đình Khiết, Nguyễn Thị Kim Khuyên, Nguyễn Việt Anh).

*MAI ANH*

## Bài L2/340

*Một lăng kính có chiết suất $n\ (n > 1)$ đặt trong không khí, có tiết diện là một tam giác $ABC$ với $\widehat{A} < 90^\circ$. Một tia sáng đơn sắc $SI$ chiếu song song với $AC$, tới mặt $AB$ tại $I$ và khúc xạ, tới $AC$ tại $J$ (xem hình vẽ). Chứng minh rằng tia $IJ$ bị phản xạ toàn phần tại mặt $AC$ với bất kì giá trị nào của góc $A\ (\widehat{A} < 90^\circ)$ và $n\ (n > 1)$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/344/figures/giai-l2-340.svg' | relative_url }}" alt="Hình vẽ bài toán quang học L2/340">
</figure>

**Lời giải.** Để tia $IJ$ bị phản xạ toàn phần tại mặt $AC$, ta phải chứng minh:

$$\sin i' > \sin i_{\text{th}} = \frac{1}{n}, \quad \text{hay } i' > i_{\text{th}},$$

trong đó $i_{\text{th}}$ là góc tới hạn.

Theo định luật khúc xạ ánh sáng:

$$\sin r = \frac{\sin i}{n}.$$

Dễ dàng chứng minh được rằng:

$$i' = r + \widehat{A};\qquad \sin r = \frac{\cos A}{n}.$$

Do đó

$$\sin i' = \sin(r + A) = \sin r \cos A + \sin A \cos r$$

hay

$$\sin i' = \frac{\cos^2 A}{n} + \frac{\sin A}{n}\sqrt{n^2 - \cos^2 A} \Rightarrow \sin i' > \frac{\cos^2 A}{n} + \frac{\sin^2 A}{n}.$$

Vì $\dfrac{\cos^2 A}{n} + \dfrac{\sin^2 A}{n} = \dfrac{1}{n} = \sin i_{\text{th}}$ nên $\sin i' > \sin i_{\text{th}} \Rightarrow i' > i_{\text{th}}$.

Do $i' > i_{\text{th}}$ nên luôn có phản xạ toàn phần tại mặt $AC$.

**Nhận xét.** Hầu hết các bạn có lời giải theo cách trên. Các bạn có lời giải gọn và đúng đến từ Thái Nguyên, Yên Bái, Phú Thọ, Vĩnh Phúc, Bắc Giang, Bắc Ninh, Hải Dương, Hưng Yên, Thanh Hóa, Nghệ An, Hà Tĩnh, Quảng Ngãi, Khánh Hòa (như Trịnh Quang Hưng, Trần Đức Mỹ, Đặng Tiến Sinh, Lê Công Truyền, Đỗ Thủ Khoa, Nguyễn Công Dưỡng, Nguyễn Quang Thắng, Nguyễn Hữu Thịnh, Nguyễn Văn Thương, Nguyễn Đức Tùng, Dương Đức Lâm, Nguyễn Thị Kim Khuyên, Lê Thế Huy...).

*NGUYỄN VĂN THUẬN*
