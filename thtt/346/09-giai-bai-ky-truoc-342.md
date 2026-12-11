---
layout: thtt_article
title: "Giải bài kì trước (Các bài của số 342) & Đính chính T11/341"
issue: 346
order: 9
section: "Giải bài kì trước"
author: "Ban Biên tập THTT"
magazine_pages: "18–27"
lang: vi
permalink: /thtt/346/09-giai-bai-ky-truoc-342/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/346/photos/banner-giai-bai-ky-truoc.webp' | relative_url }}" alt="Tiêu mục Giải bài kì trước">
</figure>

## Bài T1/342 (Lớp 6)

*Tìm tất cả các số tự nhiên $n$ sao cho $A = 2005^n + n^{2005} + 2005n$ chia hết cho $3$.*

**Lời giải.** Ta thấy

$$(3a + 1)(3b + 1) = 9ab + 3(a + b) + 1 = 3c + 1 \tag{1}$$

với $a, b, c$ là các số tự nhiên.

Sử dụng (1) ta có

$$2005^n = (3 \cdot 668 + 1)^n = 3d + 1 \tag{2}$$

với $d \in \mathbb{N}$.

Từ đó

$$A = 2005^n + n^{2005} + 2004n + n = 3d + 1 + n^{2005} + 3 \cdot 668n + n$$

nên $A$ chia hết cho $3$ khi và chỉ khi

$$B = 1 + n + n^{2005} \text{ chia hết cho } 3. \tag{3}$$

Xét ba trường hợp sau:

- Với $n = 3a$ thì $B = 1 + n + n^{2005}$ chia cho $3$ dư $1$.
- Với $n = 3a + 1$, sử dụng (1) có (với $a, c \in \mathbb{N}$):

$$B = 1 + 3a + 1 + (3a + 1)^{2005} = 2 + 3a + 3c + 1 = 3(a + c + 1)$$

nên $B$ chia hết cho $3$.
- Với $n = 3a + 2$. Chú ý rằng $(3a + 2)^2 = 9a^2 + 12a + 4 = 3b + 1$ và theo (1) ta có

$$(3a + 2)^{2004} = (3a + 2)^{2 \cdot 1002} = (3b + 1)^{1002} = 3c + 1 \quad (a, b, c \in \mathbb{N}).$$

Từ đó

$$B = 1 + n + n^{2005} = 1 + 3a + 2 + (3a + 2)^{2004}(3a + 2) = 3(a + 1) + (3c + 1)(3a + 2) = 3d + 2$$

với $d \in \mathbb{N}$ nên $B$ không chia hết cho $3$.

Từ (3) và kết quả xét ba trường hợp đối với $n$ ta kết luận được $A$ chia hết cho $3$ khi và chỉ khi $n - 1$ chia hết cho $3$.

*Nhận xét.* Trong lời giải trên ta tìm được cả số dư khi chia $A$ cho $3$. Một số bạn trình bày chưa gọn hoặc lập luận chưa chặt chẽ (từ $A \vdots 3$ suy ra $B \vdots 3$ rồi tìm được $n$ nhưng không làm phần ngược lại). Nhiều bạn học sinh lớp 6 ở Phú Thọ, Hà Nội, Vĩnh Phúc, Hải Dương, Nghệ An, Quảng Bình, Quảng Trị, Bình Định có lời giải tốt. *(Việt Hải)*

## Bài T2/342 (Lớp 7)

*Cho tam giác $ABC$ với $\widehat{ABC} = \widehat{ACB} = 36^\circ$. Trên tia phân giác của góc $ABC$ lấy điểm $N$ sao cho $\widehat{BCN} = 12^\circ$. Hãy so sánh độ dài của $CN$ và $CA$.*

**Lời giải.** Trên tia $BA$ lấy điểm $D$ sao cho $BD = BC$, ta có $\triangle BCD$ cân tại $B$. Vì $\widehat{ABC} = 36^\circ$ nên

$$\widehat{BCD} = \widehat{BDC} = \frac{180^\circ - 36^\circ}{2} = 72^\circ.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/346/figures/t2-342.svg' | relative_url }}" alt="Hình vẽ lời giải Bài T2/342">
  <figcaption>Hình vẽ lời giải Bài T2/342</figcaption>
</figure>

Ta lại có $\widehat{DAC} = \widehat{ABC} + \widehat{ACB} = 36^\circ + 36^\circ = 72^\circ$ (tính chất góc ngoài của tam giác) $\Rightarrow \widehat{BDC} = \widehat{DAC} (= 72^\circ)$. Suy ra $\triangle ACD$ cân tại $C$, do đó $CA = CD$ (1).

Xét hai tam giác $BDN$ và $BCN$, có cạnh $BN$ chung, $BD = BC$, $\widehat{B_1} = \widehat{B_2}$ (gt), suy ra $\triangle BDN = \triangle BCN$ (c.g.c) $\Rightarrow CN = DN \Rightarrow \triangle NCD$ cân tại $N$. Lại có $\widehat{NCD} = \widehat{BCD} - \widehat{BCN} = 72^\circ - 12^\circ = 60^\circ \Rightarrow \triangle NCD$ là tam giác đều $\Rightarrow CN = CD$ (2).

Từ (1) và (2) ta có $CA = CN$.

*Nhận xét.* Rất đông các bạn tham gia giải và đều cho lời giải đúng; ngoài cách trên có bạn vẽ tia phân giác góc $NCA$ cắt $AB$ tại $E$ rồi chứng minh $\triangle EAC = \triangle ENC$. Bạn Nguyễn Nguyệt Anh (7A11, THCS Giảng Võ, Hà Nội) còn đề xuất bài toán ngược lại: cho $\triangle ABC$ có $\widehat{ABC} = \widehat{ACB} = 36^\circ$, lấy $N$ trên phân giác góc $ABC$ sao cho $CN = CA$, tính $\widehat{BCN}$ (lưu ý có hai trường hợp). Nhiều bạn ở Vĩnh Phúc, Hà Nội, Hà Tây, Hải Dương, Thanh Hóa, Nghệ An, Hà Tĩnh, Quảng Ngãi, Khánh Hòa, Bạc Liêu, Kiên Giang có lời giải ngắn gọn. *(Nguyễn Xuân Bình)*

## Bài T3/342

*Tìm mọi nghiệm nguyên của phương trình $(x^2 + y^2 + 1)^2 - 5x^2 - 4y^2 - 5 = 0$.*

**Lời giải.** Phương trình có thể viết thành

$$(x^2 + y^2 + 1)^2 - 5(x^2 + y^2 + 1) = -y^2$$

hay

$$(x^2 + y^2 + 1)(4 - x^2 - y^2) = y^2 \ge 0. \tag{1}$$

Vì $x^2 + y^2 + 1 > 0$ nên $4 - x^2 - y^2 \ge 0$.

Vì $x, y$ là các số nguyên nên các số $x^2 + y^2 + 1$, $4 - x^2 - y^2$ và $y^2$ là các số nguyên.

Nếu $y \ne 0$, từ (1) suy ra $x^2 + y^2 + 1$ là ước của $y^2$. Điều đó không thể được vì $x^2 + y^2 + 1 > y^2$.

Vậy $y = 0$, từ (1) suy ra $x^2 - 4 = 0 \Leftrightarrow x^2 = 4$. Ta được $\begin{cases} x = 2 \\ y = 0 \end{cases}$ hoặc $\begin{cases} x = -2 \\ y = 0. \end{cases}$

Dễ dàng kiểm tra hai nghiệm trên thoả mãn PT đã cho.

*Nhận xét.* 1) Nhiều bạn đặt $t = x^2 + y^2$ và biến đổi về $t^2 - 3t - 4 = -y^2 \le 0 \Rightarrow -1 \le t \le 4$, suy ra $x^2, y^2 \in \{0, 1, 4\}$ rồi thử trực tiếp. 2) Một số bạn biến đổi thành $(x^2 + y^2 - 1)^2 - x^2 = 5 \Leftrightarrow (x^2 + y^2 + |x| - 1)(x^2 + y^2 - |x| - 1) = 5$, suy ra hệ $\begin{cases} x^2 + y^2 + |x| - 1 = 5 \\ x^2 + y^2 - |x| - 1 = 1 \end{cases}$ để tìm nghiệm. Có tới gần 1000 bạn tham gia giải bài này với nhiều lời giải tốt trên cả nước. *(Nguyễn Anh Dũng)*

## Bài T4/342

*Tìm giá trị của biểu thức $P = a^{2005} + b^{2005} + c^{2005}$, trong đó $a, b, c$ là các số thực khác $0$ thỏa mãn các điều kiện:*

$$\begin{cases} \dfrac{1}{a} + \dfrac{1}{b} + \dfrac{1}{c} = \dfrac{1}{a + b + c} & (1) \\ a^3 + b^3 + c^3 = 2^9 & (2) \end{cases}$$

**Lời giải.**

$$(1) \Leftrightarrow \left(\frac{1}{a} + \frac{1}{b}\right) + \left(\frac{1}{c} - \frac{1}{a + b + c}\right) = 0 \Leftrightarrow \frac{a + b}{ab} + \frac{a + b}{c(a + b + c)} = 0$$

$$\Leftrightarrow (a + b)\left[\frac{c(a + b + c) + ab}{abc(a + b + c)}\right] = 0 \Leftrightarrow \frac{(a + b)(a + c)(b + c)}{abc(a + b + c)} = 0 \Leftrightarrow \left[\begin{aligned} & a + b = 0 \\ & a + c = 0 \\ & b + c = 0 \end{aligned}\right. \quad (*)$$

Do vai trò $a, b, c$ trong các điều kiện (1), (2) là như nhau, nên từ $(*)$ ta có thể giả sử $a = -b$. Khi đó từ (2) suy ra $c = 2^3$.

Vậy $P = a^{2005} + b^{2005} + c^{2005} = c^{2005} = 2^{3 \cdot 2005} = 2^{6015}$.

*Nhận xét.* Với lập luận tương tự, bạn đọc dễ dàng giải được bài toán tổng quát: cho $a, b, c \ne 0$ thỏa mãn $\dfrac{1}{a^{2n+1}} + \dfrac{1}{b^{2n+1}} + \dfrac{1}{c^{2n+1}} = \dfrac{1}{a^{2n+1} + b^{2n+1} + c^{2n+1}}$ và $a^{2m+1} + b^{2m+1} + c^{2m+1} = A$ ($m, n, k \in \mathbb{N}$), khi đó $P = a^{2k+1} + b^{2k+1} + c^{2k+1} = \sqrt[2m+1]{A^{2k+1}}$. Rất đông bạn đọc ở nhiều tỉnh thành đã gửi lời giải đúng và trình bày tốt. *(Trần Hữu Nam)*

## Bài T5/342

*Chứng minh bất đẳng thức sau với $x$ là số thực không âm:*

$$\frac{2\sqrt{2}}{\sqrt{x + 1}} + \sqrt{x} \le \sqrt{x + 9}. \tag{1}$$

*Đẳng thức xảy ra khi nào?*

**Lời giải.**

*Cách 1.* Với $x \ge 0$ thì BĐT (1) luôn có nghĩa và có hai vế luôn dương. Do đó

$$(1) \Leftrightarrow \left(\frac{2\sqrt{2}}{\sqrt{x + 1}} + \sqrt{x}\right)^2 \le (\sqrt{x + 9})^2 \Leftrightarrow \frac{8}{x + 1} + x + 4\sqrt{\frac{2x}{x + 1}} \le x + 9$$

$$\Leftrightarrow \frac{9x + 1}{x + 1} - 4\sqrt{\frac{2x}{x + 1}} \ge 0 \Leftrightarrow \frac{8x}{x + 1} - 4\sqrt{\frac{2x}{x + 1}} + 1 \ge 0 \Leftrightarrow \left(2\sqrt{\frac{2x}{x + 1}} - 1\right)^2 \ge 0. \tag{2}$$

Với $x \ge 0$ BĐT (2) luôn đúng. Đẳng thức xảy ra khi và chỉ khi $2\sqrt{\dfrac{2x}{x + 1}} = 1$ tức là $x = \dfrac{1}{7}$ (thỏa mãn $x \ge 0$).

Như vậy, BĐT (1) đã được chứng minh. Đẳng thức xảy ra khi và chỉ khi $x = \dfrac{1}{7}$.

*Cách 2.* Với $x \ge 0$, áp dụng BĐT Bunhiacovski cho hai cặp $2\sqrt{2}, \sqrt{x + 1}$ và $\dfrac{1}{\sqrt{x + 1}}, \dfrac{\sqrt{x}}{\sqrt{x + 1}}$ ta có

$$\left(\frac{2\sqrt{2}}{\sqrt{x + 1}} + \sqrt{x}\right)^2 = \left(2\sqrt{2} \cdot \frac{1}{\sqrt{x + 1}} + \sqrt{x + 1} \cdot \frac{\sqrt{x}}{\sqrt{x + 1}}\right)^2 \le (8 + x + 1)\left(\frac{1}{x + 1} + \frac{x}{x + 1}\right) = x + 9.$$

Suy ra $\dfrac{2\sqrt{2}}{\sqrt{x + 1}} + \sqrt{x} \le \sqrt{x + 9}$. Đẳng thức xảy ra khi và chỉ khi $\dfrac{2\sqrt{2}}{\sqrt{x + 1}} = \dfrac{1}{\sqrt{x + 1}} : \dfrac{\sqrt{x}}{\sqrt{x + 1}} \Leftrightarrow x = \dfrac{1}{7}$ (thỏa mãn $x \ge 0$).

*Nhận xét.* Một số bạn chưa chú ý đến điều kiện $x \ge 0$. Bạn Võ Nhật Thanh ($7^3$, THCS số 1 Bắc Lý, Đồng Hới, Quảng Bình) đã nêu và chứng minh bài toán tổng quát: *"Với $x \ge 0$ và $a > 1$, luôn có $\dfrac{\sqrt{a}}{\sqrt{x + 1}} + \sqrt{x} \le \sqrt{x + a + 1}$. Đẳng thức xảy ra khi và chỉ khi $x = \dfrac{1}{a - 1}$."* Nhiều bạn ở các tỉnh thành gửi lời giải tốt.

*(Phạm Thị Bạch Ngọc)*

## Bài T6/342

*Cho tam giác $ABC$ cân tại $A$ với $\widehat{BAC} = 80^\circ$. Lấy điểm $M$ nằm trong tam giác sao cho $\widehat{MAC} = 20^\circ$ và $\widehat{MCA} = 30^\circ$. Tính góc $\widehat{MBC}$.*

**Lời giải.** *(Theo bạn Nguyễn Mạnh Tuấn, 8B, THCS Lý Nhật Quang, Đô Lương, Nghệ An).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/346/figures/t6-342.svg' | relative_url }}" alt="Hình vẽ lời giải Bài T6/342">
  <figcaption>Hình vẽ lời giải Bài T6/342</figcaption>
</figure>

Trên đường cao $AH$ của tam giác $ABC$ lấy điểm $P$ sao cho $AP = AB = AC$.

Vẽ tam giác $AMN$ sao cho $MN \perp AH$ tại $K$ và $\widehat{PAN} = \widehat{PAM} = 20^\circ$. Từ đó có $\widehat{BAN} = 20^\circ$ và $\triangle AKN = \triangle AKM$ (g.c.g) nên $AM = AN$.

Từ các điều trên suy ra các tam giác $ABN, APN, APM, ACM$ bằng nhau (c.g.c). Do đó

$$\Rightarrow \begin{cases} BN = PN = PM = MC \\ \widehat{NBA} = \widehat{NPA} = \widehat{MPA} = \widehat{MCA} = 30^\circ. \end{cases}$$

Suy ra $\widehat{NBC} = 20^\circ$ và $\triangle PMN$ đều $\Rightarrow MN = PN$. Vậy $BN = MN$ nên $\widehat{NBM} = \widehat{NMB}$ (1).

Chú ý rằng $MN \parallel BC$ (cùng vuông góc với $AH$) nên $\widehat{NMB} = \widehat{MBC}$ (2).

Từ (1), (2) suy ra $\widehat{NBM} = \widehat{MBC}$. Do đó $\widehat{MBC} = \dfrac{1}{2} \cdot 20^\circ = 10^\circ$.

*Nhận xét.* Bài toán này không khó, đa số các bài giải đều dùng tứ giác nội tiếp (HH9) hoặc tam giác đồng dạng (HH8); số lời giải chỉ dùng tam giác bằng nhau (HH7) như trên không nhiều. Nhiều bạn ở Hà Nội, Hà Tây, Vĩnh Phúc, Thanh Hóa, Nghệ An có lời giải tốt. *(Nguyễn Minh Hà)*

## Bài T7/342

*Cho đường tròn $(O)$, hai dây cung $CA, CB$ không đi qua tâm $O$ và $BA \ne BC$. Đường thẳng qua điểm $A$ vuông góc với đường thẳng $OB$ cắt đường thẳng $CB$ tại điểm $N$. Gọi $M$ là trung điểm của $AN$. Đường thẳng $BM$ cắt đường tròn $(O)$ lần nữa tại $D$. Gọi $OE$ là đường kính của đường tròn đi qua các điểm $B, D, O$. Chứng minh rằng ba điểm $A, C, E$ thẳng hàng.*

**Lời giải.** Xét $BA < BC$. Gọi $F$ là trung điểm của $AC$.

Ta có $MF \parallel NC$. Suy ra $\widehat{AFM} = \widehat{ACB} = \widehat{ADB}$. Nên tứ giác $AMFD$ nội tiếp.

Từ đó $\widehat{MAF} = \widehat{MDF}$ (1).

Mặt khác, ta lại có $OB \perp AM$, $OF \perp AF$. Xét hai trường hợp sau:

a) Nếu $A$ nằm trong góc $BOF$ (như hình vẽ) thì $\widehat{MAF} + \widehat{BOF} = 180^\circ$ (2).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/346/figures/t7-342.svg' | relative_url }}" alt="Hình vẽ lời giải Bài T7/342">
  <figcaption>Hình vẽ lời giải Bài T7/342</figcaption>
</figure>

Từ (1) và (2) suy ra tứ giác $BOFD$ nội tiếp đường tròn đường kính $OE$. Vậy $\widehat{OFE} = 90^\circ = \widehat{OFA}$. Hay $E$ thuộc đường thẳng $AC$, tức $A, C, E$ thẳng hàng.

b) Nếu $A$ không nằm trong góc $BOF$ thì $\widehat{MAF} = \widehat{BOF}$ và tứ giác $BFOD$ nội tiếp. Sau đó lập luận tương tự. Trường hợp $BA > BC$ xét tương tự.

*Nhận xét.* Nhiều bạn ở Yên Bái, Phú Thọ, Hưng Yên, Hải Dương, Hải Phòng, Nam Định, Nghệ An, Bình Định, Đăk Lăk có lời giải tốt. *(Vũ Kim Thủy)*

## Bài T8/342

*Cho tập hợp $M$ gồm $2005$ số dương: $a_1, a_2, \dots, a_{2005}$. Xét tất cả các tập hợp con $T_i$ khác rỗng của $M$, gọi $s_i$ là tổng các số thuộc một tập hợp con $T_i$ nói trên. Chứng minh rằng có thể chia tập hợp tất cả các số $s_i$ được thành lập như vậy thành $2005$ tập hợp con khác rỗng không giao nhau sao cho tỉ số của hai số bất kì thuộc cùng một tập hợp con vừa được phân chia không vượt quá $2$.*

**Lời giải.** *(Theo bạn Lê Nam Trường, 12 Toán, THPT chuyên Hà Tĩnh).*

Đặt $n = 2005$. Kí hiệu các phần tử của $M$ là $a_1 \le a_2 \le \dots \le a_n$.

Đặt $S_m = a_1 + \dots + a_m$, $S_0 = 0$ ($0 \le m \le n$). Gọi $P = \{s_i, T_i \subseteq M\}$. Kí hiệu $P_m = \{s \in P \mid S_{m-1} < s \le S_m\}$ với $m = 1, 2, \dots, n$.

Ta chứng minh rằng cách chia $P$ thành các tập $P_m$ như trên thỏa mãn điều kiện bài toán. Muốn vậy ta chỉ cần chứng minh nếu $b \in P_m$ thì $2b > S_m$.

Thật vậy do $b > S_{m-1} = a_1 + \dots + a_{m-1}$ và $b = \sum_{k=1}^{h} a_{i_k}$ nên phải tồn tại $i_k$ ($k = 1, \dots, h$) mà $i_k \ge m$. Vậy $b \ge a_{i_k} \ge a_m = S_m - S_{m-1} > S_m - b \Rightarrow 2b > S_m$.

*Nhận xét.* 1) Dù bài toán khá hay nhưng chỉ có 12 bạn gửi lời giải đến Tòa soạn và đều giải đúng (các bạn ở Quảng Bình, Vĩnh Phúc, Nghệ An, Thái Nguyên có lời giải tốt). 2) Bạn Lê Minh Trường nhận xét rằng đây chính là một bài trong đề thi Olympic của Mỹ năm 1996 (USAMO 1996). *(Đặng Hùng Thắng)*

## Bài T9/342

*Dãy số $(x_n)$ ($n = 1, 2, \dots$) được xác định như sau: $x_1 = 1$, và*

$$x_{n+1} = \sqrt{x_n(x_n + 1)(x_n + 2)(x_n + 3) + 1} \quad \text{với } n = 1, 2, \dots$$

*Đặt $y_n = \sum_{i=1}^{n} \dfrac{1}{x_i + 2}$ ($n = 1, 2, \dots$). Tìm $\lim_{n \to \infty} y_n$.*

**Lời giải.** Chú ý $x_2 = 5$ và $x_n > 0$ với mọi $n = 1, 2, \dots$ Ta có

$$x_{n+1} = \sqrt{x_n(x_n + 1)(x_n + 2)(x_n + 3) + 1} = \sqrt{(x_n^2 + 3x_n)(x_n^2 + 3x_n + 2) + 1} = x_n^2 + 3x_n + 1. \tag{1}$$

Do đó từ $x_{k+1} = x_k^2 + 3x_k + 1 > 3x_k \ge 3 \cdot 3^{k-1} = 3^k$, ta dễ chứng minh bằng quy nạp theo $n = 2, 3, \dots$ rằng $x_n > 3^{n-1}$ (2).

Cũng từ (1) suy ra $x_{n+1} + 1 = x_n^2 + 3x_n + 2 = (x_n + 1)(x_n + 2)$. Hệ quả

$$\frac{1}{x_{n+1} + 1} = \frac{1}{(x_n + 1)(x_n + 2)} = \frac{1}{x_n + 1} - \frac{1}{x_n + 2} \Rightarrow \frac{1}{x_n + 2} = \frac{1}{x_n + 1} - \frac{1}{x_{n+1} + 1}.$$

Bởi vậy

$$y_n = \sum_{i=1}^{n} \frac{1}{x_i + 2} = \sum_{i=1}^{n} \left(\frac{1}{x_i + 1} - \frac{1}{x_{i+1} + 1}\right) = \frac{1}{x_1 + 1} - \frac{1}{x_{n+1} + 1} = \frac{1}{2} - \frac{1}{x_{n+1} + 1}$$

dần tới $\dfrac{1}{2}$ khi $n$ tăng vô hạn (do theo (2), $x_{n+1} > 3^n$ với mọi $n \ge 2$). Như vậy $\lim_{n \to +\infty} y_n = \dfrac{1}{2}$.

*Nhận xét.* Tòa soạn nhận được 100 lời giải của các bạn học sinh, tất cả đều giải theo hướng trên, chỉ khác nhau cách giải thích $\lim_{n \to +\infty} \dfrac{1}{x_{n+1} + 1} = 0$. Nhiều bạn lớp 10 ở Lạng Sơn, Bắc Ninh, Vĩnh Phúc, Thanh Hóa, Đăk Lăk, Bà Rịa – Vũng Tàu có lời giải tốt. *(Nguyễn Minh Đức)*

## Bài T10/342

*Chứng minh bất đẳng thức*

$$\left(a^2 + \frac{1}{ab}\right)^\alpha + \left(b^2 + \frac{1}{bc}\right)^\alpha + \left(c^2 + \frac{1}{ca}\right)^\alpha \ge 3 \cdot 2^\alpha$$

*trong đó $a, b, c$ là các số dương và $\alpha$ là số hữu tỉ lớn hơn $1$. Đẳng thức xảy ra khi nào?*

**Lời giải.** Sử dụng BĐT giữa trung bình cộng và trung bình nhân, ta có

$$a^2 + \frac{1}{ab} \ge 2\sqrt{\frac{a}{b}}, \quad \text{đẳng thức khi } a^3 b = 1; \tag{1}$$

$$b^2 + \frac{1}{bc} \ge 2\sqrt{\frac{b}{c}}, \quad \text{đẳng thức khi } b^3 c = 1; \tag{2}$$

$$c^2 + \frac{1}{ca} \ge 2\sqrt{\frac{c}{a}}, \quad \text{đẳng thức khi } c^3 a = 1. \tag{3}$$

Từ (1), (2) và (3), ứng với mọi $\alpha > 0$, ta đều có

$$\left(a^2 + \frac{1}{ab}\right)^\alpha \ge \left(2\sqrt{\frac{a}{b}}\right)^\alpha \quad (4), \qquad \left(b^2 + \frac{1}{bc}\right)^\alpha \ge \left(2\sqrt{\frac{b}{c}}\right)^\alpha \quad (5), \qquad \left(c^2 + \frac{1}{ca}\right)^\alpha \ge \left(2\sqrt{\frac{c}{a}}\right)^\alpha \quad (6).$$

Cộng theo từng vế của (4), (5) và (6), ta thu được

$$\left(a^2 + \frac{1}{ab}\right)^\alpha + \left(b^2 + \frac{1}{bc}\right)^\alpha + \left(c^2 + \frac{1}{ca}\right)^\alpha \ge \left(2\sqrt{\frac{a}{b}}\right)^\alpha + \left(2\sqrt{\frac{b}{c}}\right)^\alpha + \left(2\sqrt{\frac{c}{a}}\right)^\alpha.$$

Dấu đẳng thức xảy ra khi và chỉ khi $a = b = c = 1$.

Sử dụng BĐT giữa trung bình cộng và trung bình nhân cho bộ ba số $\left(2\sqrt{\dfrac{a}{b}}\right)^\alpha$, $\left(2\sqrt{\dfrac{b}{c}}\right)^\alpha$, $\left(2\sqrt{\dfrac{c}{a}}\right)^\alpha$, ta thu được

$$\left(2\sqrt{\frac{a}{b}}\right)^\alpha + \left(2\sqrt{\frac{b}{c}}\right)^\alpha + \left(2\sqrt{\frac{c}{a}}\right)^\alpha \ge 3 \cdot 2^\alpha,$$

suy ra điều phải chứng minh. Đẳng thức xảy ra khi và chỉ khi $a = b = c = 1$.

*Nhận xét.* Trên 200 bạn giải được bài này và qua cách giải ta thấy chỉ cần điều kiện $\alpha > 0$ là đủ. *(Nguyễn Văn Mậu)*

## Bài T11/342

*Gọi $r$ và $R$ lần lượt là bán kính đường tròn nội tiếp và ngoại tiếp của tam giác $ABC$. Chứng minh rằng*

$$\cos A \cdot \cos B \cdot \cos C \le \frac{r^2}{2R^2}.$$

*Đẳng thức xảy ra khi nào?*

**Lời giải.** *(Theo nhiều bạn).*

Nếu tam giác $ABC$ vuông (hoặc tù) thì BĐT (1) hiển nhiên đúng.

Xét trường hợp tam giác $ABC$ nhọn: Từ đẳng thức quen thuộc $r = 4R\sin\dfrac{A}{2}\sin\dfrac{B}{2}\sin\dfrac{C}{2}$, ta thấy BĐT đã cho tương đương với

$$\cos A \cdot \cos B \cdot \cos C \le 8\sin^2\frac{A}{2}\sin^2\frac{B}{2}\sin^2\frac{C}{2},$$

hay

$$\operatorname{cotg} A \cdot \operatorname{cotg} B \cdot \operatorname{cotg} C \le \operatorname{tg}\frac{A}{2}\operatorname{tg}\frac{B}{2}\operatorname{tg}\frac{C}{2} \Leftrightarrow \frac{1}{\operatorname{tg}\dfrac{A}{2}\operatorname{tg}\dfrac{B}{2}\operatorname{tg}\dfrac{C}{2}} \le \operatorname{tg} A \cdot \operatorname{tg} B \cdot \operatorname{tg} C. \tag{2}$$

Để ý đến $\operatorname{tg} A \cdot \operatorname{tg} B \cdot \operatorname{tg} C = \operatorname{tg} A + \operatorname{tg} B + \operatorname{tg} C$ và

$$\frac{1}{\operatorname{tg}\dfrac{A}{2}\operatorname{tg}\dfrac{B}{2}\operatorname{tg}\dfrac{C}{2}} = \frac{\operatorname{tg}\dfrac{A}{2}\operatorname{tg}\dfrac{B}{2} + \operatorname{tg}\dfrac{B}{2}\operatorname{tg}\dfrac{C}{2} + \operatorname{tg}\dfrac{C}{2}\operatorname{tg}\dfrac{A}{2}}{\operatorname{tg}\dfrac{A}{2}\operatorname{tg}\dfrac{B}{2}\operatorname{tg}\dfrac{C}{2}} = \operatorname{cotg}\frac{A}{2} + \operatorname{cotg}\frac{B}{2} + \operatorname{cotg}\frac{C}{2}$$

thì BĐT (2) cần chứng minh tương đương với

$$\operatorname{cotg}\frac{A}{2} + \operatorname{cotg}\frac{B}{2} + \operatorname{cotg}\frac{C}{2} \le \operatorname{tg} A + \operatorname{tg} B + \operatorname{tg} C. \tag{3}$$

Ta có

$$\operatorname{tg} A + \operatorname{tg} B = \frac{\sin(A + B)}{\cos A \cos B} = \frac{2\sin C}{\cos(A - B) + \cos(A + B)} \ge \frac{2\sin C}{1 - \cos C} = \frac{2\sin\dfrac{C}{2}\cos\dfrac{C}{2}}{\sin^2\dfrac{C}{2}} = 2\operatorname{cotg}\frac{C}{2}.$$

Tương tự, ta cũng có $\operatorname{tg} B + \operatorname{tg} C \ge 2\operatorname{cotg}\dfrac{A}{2}$; $\operatorname{tg} C + \operatorname{tg} A \ge 2\operatorname{cotg}\dfrac{B}{2}$.

Từ đó BĐT (3) được chứng minh. Suy ra BĐT (1) được chứng minh. Đẳng thức xảy ra khi và chỉ khi tam giác $ABC$ đều.

*Nhận xét.* Ngoài cách trên, một số bạn giải theo hai hướng: (1) dùng BĐT $\operatorname{tg}\dfrac{x + y}{2} \le \dfrac{\operatorname{tg} x + \operatorname{tg} y}{2}$ với $x, y \in \left(0; \dfrac{\pi}{2}\right)$ để chứng minh $\cos A \cos B \cos C \le (1 - \cos A)(1 - \cos B)(1 - \cos C)$; (2) dùng kết quả $(a + b - c)^2(a + c - b)^2 \ge (a^2 + b^2 - c^2)(a^2 + c^2 - b^2)$ kết hợp định lí côsin. Rất nhiều bạn trên cả nước gửi lời giải tốt. *(Hồ Quang Vinh)*

## Bài T12/342

*Trong không gian cho một mặt cầu $(S)$ và một đường thẳng $\Delta$ không cắt $(S)$. Qua một điểm $M$ trên $\Delta$ dựng ba tiếp diện bất kì với mặt cầu $(S)$ và gọi $A, B, C$ là các tiếp điểm. Chứng minh rằng mặt phẳng $(ABC)$ luôn đi qua một đường thẳng cố định khi $M$ di động trên $\Delta$.*

**Lời giải.** *(Dựa theo ý tưởng lời giải của Võ Thị Chung, 11 Toán, THPT chuyên Lê Quý Đôn, Quảng Trị và Nguyễn Trí Dũng, 11A1, THPT Thuận Thành 1, Bắc Ninh).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/346/figures/t12-342.svg' | relative_url }}" alt="Hình vẽ lời giải Bài T12/342">
  <figcaption>Hình vẽ lời giải Bài T12/342</figcaption>
</figure>

- Trước hết, hãy thiết lập Bổ đề sau đây về tính chất của các tiếp tuyến và tiếp diện xuất phát từ một điểm $M$ tới một mặt cầu $(S)$.

Quỹ tích các tiếp tuyến $MT$ xuất phát từ một điểm $M$ tới một mặt cầu $(S)$ tâm $O$ bán kính $R$ (mà tiếp điểm là $T$) là một mặt nón tròn xoay $\mathcal{N}$ đỉnh $M$, trục là đường thẳng $MO$ và ngoại tiếp mặt cầu $(S)$ theo một đường tròn $(v)$ mà $(v)$ là quỹ tích của các tiếp điểm $T$. Mặt phẳng qua $(v)$ vuông góc với trục $MO$ ở tâm $J$ của $(v)$, $J$ được xác định bởi hệ thức $\overline{OM} \cdot \overline{OJ} = R^2$ (1).

- Bây giờ hãy áp dụng bổ đề trên vào bài toán của ta. Với một đường thẳng $\Delta$ không cắt mặt cầu $(S)$ luôn tồn tại hai mặt phẳng $\mathcal{T}_1, \mathcal{T}_2$ qua $\Delta$ và tiếp xúc với $(S)$ tại $T_1, T_2$ theo thứ tự, do đó $T_1$ và $T_2$ là hai điểm cố định. Gọi $M$ là điểm bất kì trên $\Delta$ thì $MT_1 \perp OT_1$ và $MT_2 \perp OT_2$ nên $MT_1, MT_2$ đều là tiếp tuyến của mặt cầu $(S)$.

Theo bổ đề trên thì đường tròn $(v)$, quỹ tích các tiếp điểm $T$ của các tiếp diện xuất phát từ điểm $M$ trên $\Delta$ tới mặt cầu $(S)$ phải chứa cả $5$ điểm $A, B, C$ và $T_1, T_2$. Do đó, mặt phẳng $(ABC)$ chứa đường tròn $(v)$ thì cũng *chứa đường thẳng cố định $T_1 T_2$*.

*Nhận xét.* 1) Mỗi tiếp diện với mặt cầu $(S)$ chứa tiếp tuyến $MT$ cũng là một tiếp diện của nón $\mathcal{N}$ theo tiếp tuyến $MT$ và người ta cũng gọi nón $\mathcal{N}$ là hình bao của tập hợp các tiếp diện xuất phát từ điểm $M$ tới mặt cầu $(S)$. 2) Mặt phẳng $(\delta)$ đi qua $\Delta$ và tâm $O$ là mặt phẳng đối xứng chung của $(S), \mathcal{T}_1, \mathcal{T}_2$, nên $T_1, T_2$ đối xứng nhau qua $\delta$, suy ra đường thẳng $d = T_1 T_2$ và $\Delta$ chéo nhau và vuông góc nhau ($d$ gọi là đường thẳng liên hợp với $\Delta$ đối với mặt cầu $(S)$). 3) Một số bạn chỉ ra cách dựng $d$ qua mặt phẳng $(\pi)$ qua $O$ vuông góc với $\Delta$ tại $I$, hoặc chứng minh $(ABC)$ luôn đi qua điểm cố định $K \in OI$ với $\overline{OI} \cdot \overline{OK} = R^2$ rồi suy ra chứa đường thẳng $d$ qua $K$ vuông góc với $(\delta)$. Nhiều bạn ở các tỉnh thành gửi lời giải tốt. *(Nguyễn Đăng Phất)*

## Bài L1/342

*Hai lò xo nhẹ $L_1, L_2$ giống hệt nhau có cùng độ cứng $k = 20\text{ N/m}$ và độ dài tự nhiên $l_0 = 40\text{ cm}$. Ta bố trí một hệ như hình vẽ: các lò xo luôn luôn thẳng đứng, vật nhỏ nối giữa hai lò xo có khối lượng $m = 100\text{ g}$. Hai đầu còn lại của hai lò xo gắn cố định vào $A$ và $B$ với $AB = l$. Lấy $g = 10\text{ m/s}^2$.*

*Từ vị trí cân bằng tại thời điểm $t = 0$ người ta truyền cho vật $m$ một vận tốc ban đầu $v_0 = 40\text{ cm/s}$ theo phương thẳng đứng.*

*a) Chứng tỏ vật dao động điều hòa. Viết phương trình dao động đó.*

*b) Khoảng cách $AB = l$ cần thỏa mãn điều kiện gì ở mỗi trường hợp sau để trong quá trình vật dao động thì:*
- *Hai lò xo luôn luôn giãn;*
- *Hai lò xo luôn luôn nén;*
- *Lò xo $L_1$ luôn luôn giãn còn lò xo $L_2$ luôn luôn nén.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/346/figures/l1-342-lo-xo.svg' | relative_url }}" alt="Hình vẽ hệ hai lò xo Bài L1/342">
  <figcaption>Hình vẽ Bài L1/342</figcaption>
</figure>

**Lời giải.**

a) Khi vật ở vị trí cân bằng:

$$\vec{F}_{01} + \vec{F}_{02} + \vec{P} = \vec{0} \Rightarrow (l_0 - l_{01})k + mg + (l_{02} - l_0)k = 0 \Rightarrow l_{01} - l_{02} = \frac{mg}{k}.$$

Theo đề bài $l_{01} + l_{02} = l$, suy ra $l_{01} = \dfrac{l}{2} + \dfrac{mg}{2k}$ và $l_{02} = \dfrac{l}{2} - \dfrac{mg}{2k}$.

Khi vật có li độ $x$:

$$\vec{F}_1 + \vec{F}_2 + \vec{P} = m\vec{a} \Rightarrow (l_0 - l_{01} - x)k + mg + (l_{02} - l_0 - x)k = mx'' \Rightarrow mx'' + 2kx = 0 \Rightarrow x'' + \frac{2k}{m}x = 0:$$

vật dao động điều hòa với tần số góc $\omega = \sqrt{\dfrac{2k}{m}} = 20\text{ rad/s}$.

Phương trình dao động có dạng $x = A\sin(\omega t + \varphi)$. Chọn gốc tọa độ tại vị trí cân bằng. Lúc $t = 0$ ta có $x = 0$ và $v = v_0 = 40\text{ cm/s}$. Suy ra $\varphi = 0$ và $A = \dfrac{v_0}{\omega} = 2\text{ cm}$. Do đó $x = 2\sin 20t\text{ (cm)}$.

b) Ta thấy $l_{01} > l_{02}$ nên:

- Để hai lò xo luôn luôn giãn chỉ cần $L_2$ luôn giãn, hay $\dfrac{l}{2} - \dfrac{mg}{2k} - A > l_0 \Rightarrow l > 89\text{ cm}$.
- Để hai lò xo luôn luôn nén chỉ cần $L_1$ luôn nén, hay $\dfrac{l}{2} + \dfrac{mg}{2k} + A < l_0 \Rightarrow l < 71\text{ cm}$.
- Để $L_1$ luôn luôn giãn còn $L_2$ luôn luôn nén, phải có $l_{01} - A > l_0$ và $l_{02} + A < l_0$ hay $\dfrac{l}{2} + \dfrac{mg}{2k} - A > l_0$ và $\dfrac{l}{2} - \dfrac{mg}{2k} + A < l_0$. Suy ra $79\text{ cm} < l < 81\text{ cm}$.

*Nhận xét.* Nhiều bạn học sinh ở Phú Thọ, Bắc Ninh, Hưng Yên, Yên Bái, Nghệ An, Thanh Hóa, Bình Định, Vĩnh Phúc, Đăk Lăk có lời giải và đáp số đúng. *(Mai Anh)*

## Bài L2/342

*Một ampe kế mắc nối tiếp với một vôn kế rồi mắc vào hai cực của một nguồn điện có suất điện động $E = 6\text{ V}$ (điện trở trong nhỏ không đáng kể) thì ampe kế chỉ $I$ và vôn kế chỉ $U$. Sau đó mắc một điện trở $R$ song song với vôn kế thì ampe kế chỉ $I_1 = 2I$ và vôn kế chỉ $U_1 = 0{,}5U$. Hỏi vôn kế lúc đó chỉ mấy vôn?*

**Lời giải.** *(Dựa theo lời giải của đa số các bạn).*

Gọi $R_A$ là điện trở của ampe kế. Khi ampe kế mắc nối tiếp với vôn kế (h. 1), ta có

$$E = U + IR_A. \tag{1}$$

Khi mắc thêm điện trở $R$ song song với vôn kế (h. 2), ta có

$$E = U_1 + I_1 R_A = \frac{U}{2} + 2IR_A. \tag{2}$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/346/figures/l2-342-h1.svg' | relative_url }}" alt="Sơ đồ mạch điện Hình 1 Bài L2/342">
  <figcaption>Hình 1 — Ampe kế mắc nối tiếp với vôn kế</figcaption>
</figure>

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/346/figures/l2-342-h2.svg' | relative_url }}" alt="Sơ đồ mạch điện Hình 2 Bài L2/342">
  <figcaption>Hình 2 — Mắc thêm điện trở R song song với vôn kế</figcaption>
</figure>

Ở đây ta đã thay $U_1 = \dfrac{U}{2}$ và $I_1 = 2I$ theo đề bài đã cho.

Từ (1) và (2) với $E = 6\text{ V}$, suy ra $U = 4\text{ V}$. Vậy $U_1 = \dfrac{U}{2} = 2\text{ V}$.

*Nhận xét.* Hầu hết các bạn gửi bài đều giải được bài toán này, với rất nhiều lời giải gọn và tốt trên cả nước. *(Nguyễn Văn Thuận)*

## Về lời giải bài toán T11/341, số tháng 3/2006

Sau khi xem xét lại kĩ lưỡng hai mệnh đề nêu trong phần kết luận và nhận xét (Nhận xét 1) của bài viết giới thiệu đáp án và nhận xét lời giải của bạn đọc về bài toán T11/341 (THVTT số 345, tháng 3/2006), tác giả bài viết phát hiện ra rằng hai mệnh đề đó là *không đúng*, do vội vàng, chưa kiểm tra kĩ đã ngộ nhận là đúng. Tác giả bài viết thành thực xin lỗi Tòa soạn và bạn đọc. Xin được *đính chính* như sau:

*Biểu thức $T$ đạt giá trị nhỏ nhất $T_{\min} = 1$ khi và chỉ khi tứ giác $ABCD$ vừa ngoại tiếp đường tròn $(I, r)$ đồng thời nội tiếp một đường tròn $(O, R)$ khác.*

Thật vậy, trong bài viết giới thiệu Đáp án và nhận xét về bài toán T11/341 trong tạp chí THVTT số 345, tháng 3/2006, phần kết luận sau đây là hoàn toàn đúng: "Biểu thức $T$ đạt cực tiểu $T_{\min} = 1$ khi và chỉ khi đồng thời các đẳng thức sau được thỏa mãn:

$$\text{(I)} \begin{cases} x_1 = d,\; x_2 = a,\; x_3 = b,\; x_4 = c; & \text{(v)} \\ x = \dfrac{da}{p},\; y = \dfrac{ab}{p},\; z = \dfrac{bc}{p},\; t = \dfrac{cd}{p}. & \text{(vi)} \end{cases}$$

Như vậy, biểu thức

$$T = \frac{x^2}{x_1 x_2} + \frac{y^2}{x_2 x_3} + \frac{z^2}{x_3 x_4} + \frac{t^2}{x_4 x_1}$$

đạt cực tiểu $T_{\min} = 1$ khi và chỉ khi hoán vị $\{x_1, x_2, x_3, x_4\}$ của tập hợp bốn số $a, b, c$ và $d$ nhất thiết phải là hoán vị $\{x_1, x_2, x_3, x_4\} = \{d, a, b, c\}$" (sắp xếp theo thứ tự tương ứng này thì mới thỏa mãn điều kiện đòi hỏi để $T$ đạt cực tiểu).

Tuy nhiên, *nghiêm túc* mà nói rằng nếu đáp án của bài toán dừng lại ở đây và xem rằng lời giải đã trọn vẹn và kết thúc thì chưa thể chấp nhận được. Vì sao vậy? Bởi một lí do đơn giản: Tuy rằng hệ thống (I) các đẳng thức được tìm ra ở trên là "các điều kiện cần và đủ" để biểu thức $T$ đạt cực tiểu và giá trị $T_{\min} = 1$, nhưng chúng ta vẫn chưa chỉ ra được khi đó tứ giác ngoại tiếp $ABCD$ có thực sự tồn tại hay không và nếu đã tồn tại thì phải dựng được nó (không chỉ tồn tại trên lí thuyết) khi bốn đoạn thẳng có độ dài $a, b, c, d$ thỏa mãn đẳng thức $a + c = b + d (= p)$ là đã cho trước. Bởi vậy, chúng ta vẫn còn phải tiếp tục nghiên cứu kĩ càng hệ thống các điều kiện (I) ở trên chứ không thể vội vàng dẫn đến kết luận ngộ nhận và hồ đồ như đã xảy ra một cách vô cùng đáng tiếc.

Thật vậy, gọi $r$ là bán kính đường tròn $(I)$ nội tiếp tứ giác $ABCD$ được xét và $2\alpha, 2\beta, 2\gamma, 2\delta$, theo thứ tự là độ lớn các góc $\widehat{A}, \widehat{B}, \widehat{C}, \widehat{D}$. Thế thì ta có các hệ thức sau:

$$\alpha + \beta + \gamma + \delta = \pi, \tag{vii}$$

và

$$\frac{1}{r} = \frac{\operatorname{cotg} \alpha}{x} = \frac{\operatorname{cotg} \beta}{y} = \frac{\operatorname{cotg} \gamma}{z} = \frac{\operatorname{cotg} \delta}{t}. \tag{viii}$$

Mặt khác, từ (vi) ta lại có

$$xz = yt = \left(= \frac{abcd}{p^2} = r^2\right). \tag{ix}$$

Do đó, đối chiếu (viii) và (ix) ta suy ra rằng khi biểu thức $T$ đạt cực tiểu $T_{\min} = 1$ thì giữa bốn số $\alpha, \beta, \gamma$ và $\delta$ nhất thiết phải thỏa mãn hệ thức

$$\operatorname{cotg} \alpha \cdot \operatorname{cotg} \gamma = \operatorname{cotg} \beta \cdot \operatorname{cotg} \delta, \quad \text{hay là } \operatorname{tg} \alpha \cdot \operatorname{tg} \gamma = \operatorname{tg} \beta \cdot \operatorname{tg} \delta; \tag{x}$$

Bởi vậy, từ đẳng thức $1 - \operatorname{tg} \alpha \cdot \operatorname{tg} \gamma = 1 - \operatorname{tg} \beta \cdot \operatorname{tg} \delta$ ta suy ra:

$$\frac{\operatorname{tg} \alpha + \operatorname{tg} \gamma}{\operatorname{tg}(\alpha + \gamma)} = \frac{\operatorname{tg} \beta + \operatorname{tg} \delta}{\operatorname{tg}(\beta + \delta)}. \tag{xi}$$

Mặt khác, hệ thức (vii) lại chứng tỏ rằng nếu $\alpha + \gamma \ne \beta + \delta$, cũng tức là $\alpha + \gamma \ne \dfrac{\pi}{2}$, $\beta + \delta \ne \dfrac{\pi}{2}$ và do đó $\operatorname{tg}(\beta + \delta) = -\operatorname{tg}(\alpha + \gamma)$. Điều đó nói lên rằng nếu $1 - \operatorname{tg} \alpha \operatorname{tg} \gamma = 1 - \operatorname{tg} \beta \operatorname{tg} \delta \ne 0$ thì dẫn đến mâu thuẫn (vì hai vế của (xi) trái dấu nhau). Mâu thuẫn đó chứng tỏ rằng $\alpha + \gamma = \beta + \delta = \dfrac{\pi}{2}$, hay $\widehat{A} + \widehat{C} = \widehat{B} + \widehat{D} = \pi$ và $ABCD$ phải là một *tứ giác nội tiếp*. Ta thu được kết luận cần tìm như đã nêu trên.

*Nguyễn Đăng Phất*
