---
layout: thtt_article
title: "Giải bài kì trước (Các bài của số 317)"
slug: "14-giai-bai-ky-truoc-317"
section: "Giải bài kì trước"
author: "Ban biên tập THTT"
issue: 321
month: "03"
year: 2004
magazine_pages: "16–24, tiếp tr. 7"
pages: "16–24, tiếp tr. 7"
lang: vi
permalink: /thtt/321/14-giai-bai-ky-truoc-317/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/321/photos/banner-giai-bai-ky-truoc.webp' | relative_url }}" alt="Chuyên mục Giải bài kì trước">
</figure>

### Bài T1/317. (Lớp 6)

*Tính các tổng sau:*
1) $A = 1 \cdot 2 + 2 \cdot 3 + \dots + n(n + 1) + \dots + 98 \cdot 99$
2) $B = 1 \cdot 99 + 2 \cdot 98 + \dots + n(100 - n) + \dots + 98 \cdot 2 + 99 \cdot 1$

**Lời giải.**

1) Ta có:
$$A = 1 \cdot 2 + 2 \cdot 3 + 3 \cdot 4 + \dots + 98 \cdot 99$$
Nhân cả hai vế của đẳng thức trên với $3$:
$$\begin{aligned}
3A &= 1 \cdot 2 \cdot 3 + 2 \cdot 3 \cdot 3 + 3 \cdot 4 \cdot 3 + \dots + 98 \cdot 99 \cdot 3 \\
&= 1 \cdot 2 \cdot (3 - 0) + 2 \cdot 3 \cdot (4 - 1) + 3 \cdot 4 \cdot (5 - 2) + \dots + 98 \cdot 99 \cdot (100 - 97) \\
&= (1 \cdot 2 \cdot 3 + 2 \cdot 3 \cdot 4 + 3 \cdot 4 \cdot 5 + \dots + 97 \cdot 98 \cdot 99 + 98 \cdot 99 \cdot 100) \\
&\quad - (0 \cdot 1 \cdot 2 + 1 \cdot 2 \cdot 3 + 2 \cdot 3 \cdot 4 + \dots + 96 \cdot 97 \cdot 98 + 97 \cdot 98 \cdot 99) = 98 \cdot 99 \cdot 100.
\end{aligned}$$
Ta được $A = 323400$.

2) Ta có:
$$\begin{aligned}
B &= 1 \cdot 99 + 2 \cdot 98 + 3 \cdot 97 + \dots + 98 \cdot 2 + 99 \cdot 1 \\
&= 1 \cdot 99 + 2 \cdot (99 - 1) + 3 \cdot (99 - 2) + \dots + 98 \cdot (99 - 97) + 99 \cdot (99 - 98) \\
&= (1 \cdot 99 + 2 \cdot 99 + 3 \cdot 99 + \dots + 98 \cdot 99 + 99 \cdot 99) - (1 \cdot 2 + 2 \cdot 3 + 3 \cdot 4 + \dots + 97 \cdot 98 + 98 \cdot 99) \\
&= 99 \cdot (1 + 2 + 3 + \dots + 98 + 99) - A \\
&= 99 \cdot \frac{99 \cdot 100}{2} - A = 490050 - 323400.
\end{aligned}$$
Ta được $B = 166650$.

*Nhận xét.*
1. Một số bạn đã chứng minh các bài toán tổng quát sau:
   $$1 \cdot 2 + 2 \cdot 3 + 3 \cdot 4 + \dots + n(n + 1) = \frac{n(n + 1)(n + 2)}{3}$$
   $$1 \cdot n + 2 \cdot (n - 1) + 3 \cdot (n - 2) + \dots + (n - 1) \cdot 2 + n \cdot 1 = \frac{n(n + 1)(n + 2)}{6}.$$
2. *Tuyên dương:* Đông đảo bạn đọc có lời giải tốt đến từ Nghệ An, Phú Thọ, Vĩnh Phúc, Thái Bình, Nam Định, Thanh Hóa, Hà Nội, Hà Tây. — *NGUYỄN ANH DŨNG*

### Bài T2/317. (Lớp 7)

*Tìm tất cả các cặp số hữu tỉ $x, y$ sao cho hai số $x + y$ và $\dfrac{1}{x} + \dfrac{1}{y}$ đều là số nguyên.*

**Lời giải.** Do $x, y \in \mathbb{Q}$; $x, y \neq 0$, nên đặt $x = \dfrac{a}{b}, y = \dfrac{c}{d}$ trong đó $a, b, c, d \in \mathbb{Z}$; $a, c \neq 0$; $b, d > 0$; $(a, b) = (c, d) = 1$.

- Vì $x + y = \dfrac{a}{b} + \dfrac{c}{d} = \dfrac{ad + bc}{bd} \in \mathbb{Z} \Rightarrow (ad + bc) \ \vdots \ bd$
  $$\Rightarrow \begin{cases} (ad + bc) \ \vdots \ b \\ (ad + bc) \ \vdots \ d \end{cases} \Rightarrow \begin{cases} ad \ \vdots \ b \\ bc \ \vdots \ d \end{cases} \Rightarrow \begin{cases} d \ \vdots \ b \\ b \ \vdots \ d \end{cases}$$
  Vì $(a, b) = (c, d) = 1$ nên $b = d \qquad (1)$

- Lại có $\dfrac{1}{x} + \dfrac{1}{y} = \dfrac{b}{a} + \dfrac{d}{c} = \dfrac{bc + ad}{ac} \in \mathbb{Z} \Rightarrow (bc + ad) \ \vdots \ ac \Rightarrow \begin{cases} (bc + ad) \ \vdots \ a \\ (bc + ad) \ \vdots \ c \end{cases} \Rightarrow \begin{cases} bc \ \vdots \ a \\ ad \ \vdots \ c \end{cases}$
  Do $(a, b) = (c, d) = 1$ nên $\begin{cases} c \ \vdots \ a \\ a \ \vdots \ c \end{cases} \Rightarrow a = \pm c \qquad (2)$

Từ $(1)$ và $(2)$ suy ra $\dfrac{a}{b} = \pm \dfrac{c}{d}$ hay $x = \pm y$.

a) Nếu $x = -y$ thì $x + y = 0$, $\dfrac{1}{x} + \dfrac{1}{y} = 0$.

b) Xét $x = y = \dfrac{a}{b}$. Khi đó:
$$x + y = \frac{2a}{b} \in \mathbb{Z} \Rightarrow 2 \ \vdots \ b \Rightarrow b \in \{1, 2\}.$$
$$\frac{1}{x} + \frac{1}{y} = \frac{2b}{a} \in \mathbb{Z} \Rightarrow 2 \ \vdots \ a \Rightarrow a \in \{\pm 1, \pm 2\}.$$
Suy ra $x = y = \dfrac{a}{b} \in \left\{\pm 1, \pm 2, \pm\dfrac{1}{2}\right\}$.

Thử lại thấy các cặp số $(x, y)$ tương ứng thỏa mãn yêu cầu bài toán. Vậy các cặp số $(x, y)$ cần tìm là:
$$(1, 1); \; (-1, -1); \; (2, 2); \; (-2, -2); \; \left(\frac{1}{2}, \frac{1}{2}\right); \; \left(-\frac{1}{2}, -\frac{1}{2}\right)$$
và các cặp số dạng $(t, -t)$ với $t \in \mathbb{Q}, t \neq 0$.

*Nhận xét.* Bài toán này không khó nhưng một số bạn giải sai hoặc thiếu đáp số, có bạn viết thiếu chính xác "$\frac{1}{x} + \frac{1}{y} \in \mathbb{Z} \Rightarrow (x + y) \ \vdots \ xy$" (quan hệ chia hết chỉ xét trên tập số nguyên mà $x, y$ là số hữu tỉ). *Tuyên dương* các bạn có lời giải tốt đến từ Vĩnh Phúc, Hà Tây, Nghệ An, Quảng Ngãi. — *NGUYỄN XUÂN BÌNH*

### Bài T3/317

*Tìm số dư khi chia số $13376^{2003!}$ cho số $2000$, trong đó $n!$ là tích của $n$ số tự nhiên liên tiếp từ $1$ đến $n$.*

**Lời giải.** *(Dựa theo bạn Lê Ngọc Tuấn, 9B, THCS Nhữ Bá Sỹ, Hoằng Hóa, Thanh Hóa).*

Giả sử $A$ và $B$ là hai số tự nhiên đều có tận cùng là $376$ thì:
$$A \cdot B = (1000a + 376)(1000b + 376) = 376000(a + b) + 10^6 ab + 376^2 = 2000t + 1376$$
với các số tự nhiên $a, b, t$, nghĩa là tích $A \cdot B$ chia cho $2000$ có dư là $1376$.

Với $k > 1$ khi chia số $13376^k$ cho $2000$ (thực hiện $k - 1$ lần phép nhân hai số đều có tận cùng $376$ rồi chia cho $2000$) thì được dư là $1376$. Đề bài ứng với $k = 2003!$.

*Nhận xét.* Nhiều bạn có nhận xét là trong đề bài có thể thay $13376$ bằng số tự nhiên nào đó có tận cùng là $376$ và số mũ là số nguyên dương lớn hơn $1$. Một số bạn tìm số dư trong phép chia cho $125$ và $16$ nên lời giải dài. Một số bạn chứng minh bằng quy nạp theo số mũ. *Tuyên dương* đông đảo các bạn có lời giải đúng và gọn đến từ Phú Thọ, Vĩnh Phúc, Bắc Ninh, Hải Dương, Hải Phòng, Hà Tây, Hà Nội, Nam Định, Thanh Hóa, Nghệ An, Đak Lăk, Bình Định, Phú Yên, Khánh Hòa, Bà Rịa – Vũng Tàu, An Giang. — *VIỆT HẢI*

### Bài T4/317

*Chứng minh rằng*
$$\frac{1}{a^2 + 2b^2 + 3} + \frac{1}{b^2 + 2c^2 + 3} + \frac{1}{c^2 + 2a^2 + 3} \le \frac{1}{2}$$
*trong đó các số thực dương $a, b, c$ thỏa mãn điều kiện $abc = 1$. Đẳng thức xảy ra khi nào?*

**Lời giải.** Áp dụng bất đẳng thức Cô-si ta có $a^2 + b^2 \ge 2ab$ và $b^2 + 1 \ge 2b$. Suy ra $a^2 + 2b^2 + 3 \ge 2(ab + b + 1)$ và ta có:
$$\frac{1}{a^2 + 2b^2 + 3} \le \frac{1}{2(ab + b + 1)}.$$
Tương tự:
$$\frac{1}{b^2 + 2c^2 + 3} \le \frac{1}{2(bc + c + 1)}; \qquad \frac{1}{c^2 + 2a^2 + 3} \le \frac{1}{2(ac + a + 1)}.$$

Đặt vế trái của BĐT cần chứng minh là $A$, ta có:
$$\begin{aligned}
A &\le \frac{1}{2}\left(\frac{1}{ab + b + 1} + \frac{1}{bc + c + 1} + \frac{1}{ac + a + 1}\right) \\
&= \frac{1}{2}\left(\frac{1}{ab + b + 1} + \frac{ab}{b + 1 + ab} + \frac{b}{1 + ab + b}\right) \qquad (\text{vì } abc = 1) \\
&= \frac{1}{2} \cdot \frac{ab + b + 1}{ab + b + 1} = \frac{1}{2}.
\end{aligned}$$
Đẳng thức xảy ra khi và chỉ khi $a = b = c = 1$.

*Nhận xét.* Hầu hết các bạn dùng bất đẳng thức Cô-si và giải đúng. Một số có tổng quát hóa hay. Lưu ý rằng khi giả thiết $a \ge b \ge c > 0$ thì các kết quả thu được không còn là tương tự nữa, chính điều đó dẫn đến một số sai lầm trong chứng minh. *Tuyên dương* các bạn có lời giải đơn giản, đúng và ngắn gọn đến từ Thừa Thiên – Huế, Bình Định, Vĩnh Phúc, Quảng Ngãi, Hưng Yên, Nghệ An, Hòa Bình, Thanh Hóa, Phú Thọ, Tp. Hồ Chí Minh. — *PHAN DOÃN THOẠI*

### Bài T5/317

*Cho các số thực $a, b, c, x, y, z$ thỏa mãn các điều kiện: $ax^{2003} = by^{2003} = cz^{2003}$ và $xy + yz + zx = xyz \neq 0$. Chứng minh rằng:*
$$\sqrt[2003]{ax^{2002} + by^{2002} + cz^{2002}} = \sqrt[2003]{a} + \sqrt[2003]{b} + \sqrt[2003]{c}.$$

**Lời giải.** *(Của bạn Nguyễn Bá Tuấn Anh, 9E, THCS Lê Quý Đôn, Bỉm Sơn, Thanh Hóa).*

Ta xét bài toán tổng quát hơn: Cho các số thực $a_1, a_2, \dots, a_n, x_1, x_2, \dots, x_n$ thỏa mãn:
$$a_1 x_1^{2k+1} = a_2 x_2^{2k+1} = \dots = a_n x_n^{2k+1}$$
và
$$x_2 x_3 \dots x_n + x_1 x_3 \dots x_n + \dots + x_1 x_2 \dots x_{n-1} = x_1 x_2 \dots x_n \neq 0, \qquad (*)$$
trong đó $k, n \in \mathbb{N}^*$. Chứng minh rằng:
$$\sqrt[2k+1]{a_1 x_1^{2k} + a_2 x_2^{2k} + \dots + a_n x_n^{2k}} = \sqrt[2k+1]{a_1} + \sqrt[2k+1]{a_2} + \dots + \sqrt[2k+1]{a_n}.$$

*Chứng minh:* Từ $(*)$ suy ra $\dfrac{1}{x_1} + \dfrac{1}{x_2} + \dots + \dfrac{1}{x_n} = 1$.

Đặt $a_1 x_1^{2k+1} = a_2 x_2^{2k+1} = \dots = a_n x_n^{2k+1} = q$. Khi đó:
$$\sqrt[2k+1]{a_1 x_1^{2k} + a_2 x_2^{2k} + \dots + a_n x_n^{2k}} = \sqrt[2k+1]{q\left(\frac{1}{x_1} + \frac{1}{x_2} + \dots + \frac{1}{x_n}\right)} = \sqrt[2k+1]{q} \qquad (1)$$
$$\sqrt[2k+1]{a_1} + \sqrt[2k+1]{a_2} + \dots + \sqrt[2k+1]{a_n} = \sqrt[2k+1]{q}\left(\frac{1}{x_1} + \frac{1}{x_2} + \dots + \frac{1}{x_n}\right) = \sqrt[2k+1]{q} \qquad (2)$$
Từ $(1)$ và $(2)$ suy ra điều phải chứng minh.

*Nhận xét.* Đề bài đã cho ứng với trường hợp $n = 3, k = 1001$. Rất đông các bạn tham gia giải bài toán này và hầu hết đều giải đúng. *Tuyên dương* các bạn có bài toán mở rộng tốt đến từ Phú Thọ, Hải Dương, Hòa Bình, Thanh Hóa, Nghệ An, Hà Tĩnh, Bình Định, Quảng Ngãi, Tiền Giang. — *TRẦN HỮU NAM*

### Bài T6/317

*Cho $\triangle ABC$. Dựng ra phía ngoài tam giác đó các hình bình hành $ABEF$ và $ACPQ$ sao cho $AF = AC, AQ = AB$ và $F, A, C$ thẳng hàng, $Q, A, B$ thẳng hàng. Gọi $D$ là giao điểm của $BP$ và $CE$. Các đường thẳng $QD$ và $FD$ cắt $BC$ lần lượt tại $M$ và $N$. Tính tỉ số $MN : BC$.*

**Lời giải.** Dễ thấy $APCB$ và $ACBE$ đều là các hình bình hành. Do đó $BS, CT$ là đường trung tuyến của $\triangle ABC$. Suy ra $AL$ là trung tuyến của $\triangle ABC$. Nên $DL = \dfrac{1}{2} DA$. Mặt khác $\triangle QAF = \triangle BAC$ và $KL \parallel QC$ nên $K$ là trung điểm của $FQ$ và $BC = FQ$. Ta có $DL = \dfrac{1}{5} DK$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/321/figures/t6-317-hinh-binh-hanh.svg' | relative_url }}" alt="Hình vẽ bài T6/317: Tam giác ABC và hai hình bình hành ABEF, ACPQ">
  <figcaption>Hình vẽ bài T6/317</figcaption>
</figure>

Do $\triangle QDK \sim \triangle MDL$ nên $\dfrac{QD}{MD} = \dfrac{DK}{DL} = 5$.

Mặt khác $\triangle QDF \sim \triangle MDN$ nên $\dfrac{QF}{MN} = \dfrac{QD}{MD} = 5$.

Do vậy $MN = \dfrac{1}{5} QF = \dfrac{1}{5} BC$ hay $MN : BC = 1 : 5$.

*Nhận xét.* Đề bài bị thiếu một dữ kiện, xin sửa lại như trên. Thành thật xin lỗi tác giả và độc giả. Có hai bạn sửa lại đề và làm theo dữ kiện mới là $Q, A, B$ thẳng hàng, $F, A, C$ thẳng hàng dù không nói rõ như vậy. — *VŨ KIM THỦY*

### Bài T7/317

*Tứ giác $ABCD$ có $AB > BC$ và ngoại tiếp đường tròn tâm $O$. Gọi $E, F$ là giao điểm của $BD$ với đường tròn. Đường thẳng qua $O$ vuông góc với $AC$ tại $H$. Chứng minh rằng $\widehat{BHE} = \widehat{DHF}$.*

**Lời giải.** *(Theo bạn Lại Nguyễn Thanh, 9/3, THCS Lê Quý Đôn, Hải Dương).*

Để giải bài toán này ta cần hai bổ đề sau:

- **Bổ đề 1.** Cho $\triangle ABC$ và hai điểm $M, N$ trên cạnh $BC$ sao cho $\dfrac{BM \cdot BN}{CM \cdot CN} = \dfrac{AB^2}{AC^2}$, lúc đó $\widehat{BAM} = \widehat{CAN}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/321/figures/t7-317-bo-de-1.svg' | relative_url }}" alt="Hình 1: Minh họa Bổ đề 1 bài T7/317">
  <figcaption>Hình 1 (Bổ đề 1)</figcaption>
</figure>

*Chứng minh.* Thật vậy, qua $B$ kẻ đường thẳng song song với $AC$ cắt $AM, AN$ lần lượt tại $E, F$. Theo định lí Ta-let có: $\dfrac{BE}{AC} = \dfrac{BM}{CM}$; $\dfrac{BF}{AC} = \dfrac{BN}{CN}$, suy ra:
$$\frac{BE \cdot BF}{AC^2} = \frac{BM \cdot BN}{CM \cdot CN} = \frac{AB^2}{AC^2} \Rightarrow \frac{BE}{AB} = \frac{AB}{BF}.$$
Từ đó $\triangle EAB \sim \triangle AFB \Rightarrow \widehat{BFA} = \widehat{BAE}$, mà $\widehat{BFA} = \widehat{CAF}$, vậy $\widehat{BAM} = \widehat{CAN}$ (đpcm).

- **Bổ đề 2.** Cho điểm $A$ nằm ngoài đường tròn $(O)$, cát tuyến $ABC$. Các tiếp tuyến với đường tròn $(O)$ tại $B, C$ cắt nhau tại $K$; $AE, AF$ là các tiếp tuyến kẻ từ $A$ đến $(O)$ ($E, F$ là các tiếp điểm) khi đó $3$ điểm $K, E, F$ thẳng hàng.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/321/figures/t7-317-bo-de-2.svg' | relative_url }}" alt="Hình 2: Minh họa Bổ đề 2 bài T7/317">
  <figcaption>Hình 2 (Bổ đề 2)</figcaption>
</figure>

*Chứng minh.* Dựng $KH \perp OA$ ($H \in OA$). Vì tứ giác $BHOC$ nội tiếp đường tròn đường kính $OK$, suy ra $AH \cdot OA = AB \cdot AC = AF^2 \ (1)$. Gọi $H'$ là giao điểm của $EF$ với $OA$ thì $AH' \cdot OA = AF^2 \ (2)$. Từ $(1), (2) \Rightarrow H \equiv H'$, nghĩa là $K, E, F$ thẳng hàng (đpcm).

**Trở lại bài toán**, giả sử $AB > BC$; $M, N, P, Q$ lần lượt là các tiếp điểm của đường tròn $(O)$ với các cạnh $AB, BC, CD, DA$. Lấy $D'$ đối xứng với $D$ qua $AC$, $BD'$ cắt $AC$ tại $H'$. Mục tiêu chính của ta là chứng minh $H \equiv H'$ (với $OH \perp AC$).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/321/figures/t7-317-tu-giac-ngoai-tiep.svg' | relative_url }}" alt="Hình 3: Tứ giác ABCD ngoại tiếp đường tròn tâm O">
  <figcaption>Hình 3</figcaption>
</figure>

Gọi $S$ là giao điểm của $MP$ và $BD$, kẻ $BK \parallel CD$ ($K \in MP$), khi đó $\dfrac{BS}{SD} = \dfrac{BK}{DP}$, mà $\widehat{BKM} = \widehat{CPM} = \widehat{BMK} \Rightarrow BK = BM$. Do đó:
$$\frac{BS}{SD} = \frac{BM}{DP} \qquad (3)$$

Gọi $S'$ là giao điểm của $NQ$ với $BD$. Tương tự như trên có: $\dfrac{BS'}{S'D} = \dfrac{BN}{DQ}$, vì $BM = BN, DP = DQ$ nên từ $(3)$ có $\dfrac{BS}{SD} = \dfrac{BS'}{S'D} \Rightarrow S \equiv S'$ hay $BD, MP, NQ$ đồng quy tại $S$.

Chứng minh tương tự $AC, MP, NQ$ cũng đồng quy tại $S$. Từ cách dựng điểm $H'$ thì $H'C$ là tia phân giác góc $\widehat{BH'D} \Rightarrow \dfrac{BH'}{DH'} = \dfrac{BS}{SD} = \dfrac{BM}{DP}$ (theo $(3)$).

Mặt khác: $BE \cdot BF = BM^2, DE \cdot DF = DP^2 \Rightarrow \dfrac{BH'^2}{DH'^2} = \dfrac{BE \cdot BF}{DE \cdot DF}$, xét $\triangle H'BD$ theo bổ đề 1 có:
$$\widehat{BH'E} = \widehat{DH'F} \qquad (4)$$
và từ đó: $\widehat{FH'C} = \widehat{EH'C} \qquad (5)$.

Gọi $I, I'$ theo thứ tự là giao điểm của $MN, PQ$ với $AC$. Áp dụng định lí Mê-nê-la-uyt thuận cho $\triangle ABC$ với cát tuyến $(MNI)$; $\triangle ADC$ với cát tuyến $(PQI')$ thì được:
$$\frac{AM \cdot BN \cdot CI}{BM \cdot CN \cdot AI} = \frac{AQ \cdot DP \cdot CI'}{DQ \cdot CP \cdot AI'} = 1.$$
Suy ra $\dfrac{CI}{AI} = \dfrac{CI'}{AI'} \Rightarrow I \equiv I'$, nghĩa là $MN, AC, PQ$ đồng quy tại $I$. Giả sử tiếp tuyến với $(O)$ tại $E$ và $F$ cắt nhau tại $I''$, theo bổ đề 2 có $I'' \in MN, I'' \in PQ \Rightarrow I'' \equiv I$.

Tứ giác $HEIF$ nội tiếp đường tròn đường kính $OI \Rightarrow \widehat{EHC} = \widehat{FHC} \ (6)$. Gọi $E'$ là điểm đối xứng của $E$ qua $AC$. Từ $(5), (6)$ suy ra:
$$\begin{cases} \widehat{E'H'C} = \widehat{EH'C} = \widehat{FH'C} \\ \widehat{E'HC} = \widehat{EHC} = \widehat{FHC} \end{cases} \Rightarrow \begin{cases} F, E', H' \text{ thẳng hàng} \\ F, E', H \text{ thẳng hàng} \end{cases}$$
Suy ra $H \equiv H'$, kết hợp với $(4)$ được $\widehat{BHE} = \widehat{DHF}$ (đpcm).

*Nhận xét.* Đây là một bài hình học phẳng tương đối khó nên có rất ít lời giải gửi về Tòa soạn. Ba bạn sau có lời giải đúng: Lại Nguyễn Thanh, Hà Hữu Cao Trình (9/3, THCS Lê Quý Đôn, Hải Dương); Lê Ngọc Tuấn (9B, THCS Nhữ Bá Sỹ, Hoằng Hóa, Thanh Hóa). — *HỒ QUANG VINH*

### Bài T8/317

*Cho các số nguyên dương $m, n, k$ với $n > m$. Chứng minh rằng số các nghiệm nguyên dương của hệ*
$$\begin{cases} x_1 + x_2 + \dots + x_n = y_1 + y_2 + \dots + y_m + 1 \\ x_1 + x_2 + \dots + x_n \le nk \end{cases}$$
*bằng $\displaystyle\sum_{i=0}^{n(k-1)} C_{n-1+i}^{n-1} \cdot C_{n-2+i}^{m-1}$.*

**Lời giải.** *(Dựa theo lời giải của bạn Đỗ Quốc Khánh, 11A1, THPT chuyên Lê Quý Đôn, Đà Nẵng).*

Ta chứng minh bổ đề sau: Số nghiệm nguyên dương của phương trình $x_1 + x_2 + \dots + x_n = a$ (ở đó $a \ge n$) là $C_{a-1}^{n-1}$.

Thật vậy ta xét $n$ cái hộp (khác nhau) $A_1, A_2, \dots, A_n$ và $a$ quả cầu giống nhau. Mỗi nghiệm nguyên dương $(x_1, x_2, \dots, x_n)$ tương ứng với một sự phân bố $a$ quả cầu này vào $n$ hộp trên, trong đó hộp $A_i$ chứa $x_i$ ($i = 1, \dots, n$) quả cầu.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/321/figures/t8-317-vach-ngan.svg' | relative_url }}" alt="Sơ đồ đặt vách ngăn bài T8/317 với a = 10, n = 4">
  <figcaption>Sơ đồ đặt $n-1$ vách ngăn vào $a-1$ khoảng trống với $a = 10, n = 4$ và $(x_1, x_2, x_3, x_4) = (2, 3, 3, 2)$</figcaption>
</figure>

Ta biểu diễn $a$ quả cầu này trên đường thẳng, $a$ quả cầu này tạo ra $a - 1$ khoảng trống giữa chúng. Hai hộp được ngăn cách nhau bởi $n - 1$ vách ngăn (xem hình vẽ với $a = 10, n = 4$ và $(x_1, x_2, x_3, x_4) = (2, 3, 3, 2)$). Số cách đặt $n - 1$ vách ngăn này vào $a - 1$ khoảng trống chính bằng số cách xếp $a$ quả cầu này vào $n$ hộp. Vậy số đó là $C_{a-1}^{n-1}$.

Trở lại bài toán: Hệ phương trình đã cho tương đương với hệ:
$$\begin{cases} x_1 + x_2 + \dots + x_n = a & (1) \\ y_1 + y_2 + \dots + y_m = a - 1 & (2) \\ a \in \{n, n + 1, \dots, nk\} \end{cases}$$
Với mỗi $a \in \{n, n + 1, \dots, nk\}$ số nghiệm nguyên dương của $(1)$ là $C_{a-1}^{n-1}$, của $(2)$ là $C_{a-2}^{m-1}$ và của hệ là $C_{a-1}^{n-1} C_{a-2}^{m-1}$.

Vậy số nghiệm nguyên dương của hệ đã cho là:
$$\sum_{a = n}^{nk} C_{a-1}^{n-1} C_{a-2}^{m-1} = \sum_{i = 0}^{nk - n} C_{n-1+i}^{n-1} \cdot C_{n-2+i}^{m-1}.$$

*Nhận xét.* Nhiều bạn chứng minh bổ đề trên bằng phương pháp quy nạp. *Tuyên dương* các bạn có lời giải tốt đến từ Đồng Tháp, Vĩnh Phúc, Hà Nội, Quảng Trị, Tp. HCM, Hải Phòng, Phú Thọ, Hưng Yên. — *ĐẶNG HÙNG THẮNG*

### Bài T9/317

*Với mỗi số nguyên dương $k$, xét dãy số $(x_n^k)$ ($n = 1, 2, \dots$) được xác định bởi:*
$$x_1^k = 1, \qquad x_n^k = \sum_{i=1}^n \frac{i^k}{i!} \quad \text{với } n = 2, 3, \dots$$
1) *Chứng minh rằng dãy số $(x_n^k)$ ($n = 1, 2, \dots$) có giới hạn hữu hạn với mỗi số nguyên dương $k$.*
2) *Đặt $E_k = \lim_{n \to \infty} x_n^k$. Chứng minh rằng $y_k = E_k / E_1$ là số nguyên dương với mỗi số nguyên dương $k$.*

**Lời giải.** *(Của đa số các bạn).*

a) Nhận xét rằng $(x_n^k)$ là một dãy số dương và đơn điệu tăng. Ta có:
$$x_n^1 = \sum_{i=1}^n \frac{i}{i!} = 2 + \sum_{i=2}^{n-1} \frac{1}{i!} < 2 + \sum_{i=2}^{n-1} \left(\frac{1}{i - 1} - \frac{1}{i}\right) = 3 - \frac{1}{n - 1} < 3.$$
Từ đó suy ra dãy $(x_n^k)$ có giới hạn hữu hạn ứng với mỗi số nguyên dương $k$ *(bằng quy nạp theo $k$ kết hợp hệ thức truy hồi ở câu b)*.

b) Ta chứng minh mệnh đề "$y_k = E_k / E_1$ là một số nguyên dương ứng với mỗi số nguyên dương $k$" bằng quy nạp. Thật vậy, với $k = 1$ thì $y_1 = 1$. Giả sử mệnh đề đúng với mọi số nguyên dương $k$ với $k < h \in \mathbb{N}$ cho trước ($h > 2$). Khi đó ta có:
$$\begin{aligned}
x_n^h &= \sum_{i=1}^n \frac{i^h}{i!} = 1 + \sum_{i=2}^n \frac{i^{h-1}}{(i - 1)!} = 1 + \sum_{i=1}^{n-1} \frac{(i + 1)^{h-1}}{i!} \\
&= 1 + \sum_{j=0}^{h-1} C_{h-1}^j \sum_{i=1}^{n-1} \frac{i^j}{i!} = 1 + \sum_{i=1}^{n-1} \frac{1}{i!} + \sum_{j=1}^{h-1} C_{h-1}^j \sum_{i=1}^{n-1} \frac{i^j}{i!} \\
&= x_n^1 + \sum_{j=1}^{h-1} C_{h-1}^j x_{n-1}^j.
\end{aligned}$$
Chuyển qua giới hạn khi $n \to \infty$, ta thu được hệ thức $E_h = E_1 + \displaystyle\sum_{j=1}^{h-1} C_{h-1}^j E_j$ hay $y_h = y_1 + \displaystyle\sum_{j=1}^{h-1} C_{h-1}^j y_j$.

Từ đây, theo giả thiết quy nạp, ta thu được đpcm.

*Nhận xét.* Một số bạn sử dụng công thức khai triển A-bel để chứng minh đồng thời cả hai khẳng định. *Tuyên dương* các bạn có lời giải đúng đến từ Tp. HCM, Đà Nẵng, Hải Phòng, Quảng Trị, Hưng Yên, Ninh Bình, Nghệ An, Bắc Giang, Hòa Bình, Phú Thọ, Thanh Hóa, Hà Nội. — *NGUYỄN VĂN MẬU*

### Bài T10/317

*Cho $a_1, a_2, \dots, a_n$ là các số thực khác $0$ và $u_1, u_2, \dots, u_n$ là các số thực dương sao cho $u_1 < u_2 < \dots < u_n$, và $f(x) = \displaystyle\sum_{i=1}^n a_i \cos(u_i x)$, với $x \in \mathbb{R}$, là hàm số tuần hoàn. Chứng minh rằng $u_i / u_1$ là số hữu tỉ với mỗi $i = 2, 3, \dots, n$.*

**Lời giải.** *(Của các bạn Lê Tiến Triển, 11T, THPT chuyên Lê Quý Đôn, Quảng Trị; Lê Hùng Việt Bảo, 12T, ĐHKHTN, ĐHQG Hà Nội).*

Trước hết, từ định nghĩa của đạo hàm, ta có nhận xét $f(x + T) = f(x) \ (\forall x \in \mathbb{R}) \Rightarrow f'(x + T) = f'(x) \ (\forall x \in \mathbb{R}) \Rightarrow f''(x + T) = f''(x) \ (\forall x \in \mathbb{R})$.

Ta chứng minh bài toán bằng quy nạp theo $n = 2, 3, 4, \dots$

Với $n = 2$, $f(x) = a_1 \cos(u_1 x) + a_2 \cos(u_2 x)$, $f''(x) = -a_1 u_1^2 \cos(u_1 x) - a_2 u_2^2 \cos(u_2 x)$. Do đó nếu $T$ là chu kì của hàm số $f(x)$ thì $T$ cũng là chu kì của các hàm số $u_1^2 \cdot f(x) + f''(x)$, $u_2^2 \cdot f(x) + f''(x)$. Mặt khác:
$$u_1^2 f(x) + f''(x) = a_2(u_1^2 - u_2^2)\cos(u_2 x)$$
là hàm số tuần hoàn có chu kì cơ sở là $\dfrac{2\pi}{u_2}$;
$$u_2^2 f(x) + f''(x) = a_1(u_2^2 - u_1^2)\cos(u_1 x)$$
là hàm số tuần hoàn có chu kì cơ sở là $\dfrac{2\pi}{u_1}$. Suy ra $\dfrac{T \cdot u_2}{2\pi}, \dfrac{T \cdot u_1}{2\pi}$ là các số nguyên dương. Hệ quả là $\dfrac{u_2}{u_1} \in \mathbb{Q}$.

Giả sử bài toán đã đúng với $n = k \ge 2$, ta chứng minh bài toán đúng với $n = k + 1$, $f(x) = \displaystyle\sum_{i=1}^{k+1} a_i \cos(u_i x)$. Ta có:
$$u_{k+1}^2 \cdot f(x) + f''(x) = \sum_{i=1}^k a_i(u_{k+1}^2 - u_i^2)\cos(u_i x)$$
là hàm số tuần hoàn với $a_i(u_{k+1}^2 - u_i^2) \neq 0$ ($\forall i = 1, 2, \dots, k$). Do đó theo giả thiết quy nạp ta suy ra $\dfrac{u_i}{u_1} \in \mathbb{Q}$ ($\forall i = 2, 3, \dots, k$). Nếu ta xét hàm số tuần hoàn:
$$u_1^2 f(x) + f''(x) = \sum_{i=2}^{k+1} a_i(u_1^2 - u_i^2)\cos(u_i x)$$
thì ta lại có $\dfrac{u_i}{u_2} \in \mathbb{Q}$ ($\forall i = 3, 4, \dots, k + 1$).

Từ đó ta có kết luận $\dfrac{u_i}{u_1} \in \mathbb{Q}$ ($\forall i = 2, 3, \dots, k + 1$) (đpcm).

*Nhận xét.* Đây là một kết quả hay của hàm số lượng giác. Tòa soạn nhận được lời giải của hơn 20 bạn học sinh. Một số bạn giải chưa hoàn chỉnh, ví dụ kết luận $\sum_{i=1}^n b_i \sin(u_i x) = 0 \ (\forall x \in \mathbb{R}) \Rightarrow b_1 = b_2 = \dots = b_n = 0$ mà không chứng minh gì (!) hoặc chứng minh bằng quy nạp nhưng "quên" chứng minh trường hợp $n = 2$! — *NGUYỄN MINH ĐỨC*

### Bài T11/317

*Cho đa giác lồi $A_1 A_2 \dots A_n$ với $n \ge 3$ và $M$ là điểm nằm trong đa giác. Gọi $\alpha_i = \widehat{MA_i A_{i+1}}$ ($i = 1, 2, \dots, n$, coi $A_{n+1}$ trùng với $A_1$). Chứng minh rằng:*
$$\min_{1 \le i \le n} \{\alpha_i\} \le \frac{(n - 2)\pi}{2n}.$$

**Lời giải.** *(Của bạn Trương Minh Tiến, 11A1, THPT ch. Lê Quý Đôn, Đà Nẵng).*

Gọi $D_i$ ($i = 1, 2, \dots, n$) là chân đường phân giác xuất phát từ đỉnh $M$ của tam giác $MA_i A_{i+1}$ ($A_{n+1} \equiv A_1$). Đặt $\beta_i = \dfrac{1}{2}\widehat{A_i M A_{i+1}}$ với $\beta_i \in \left(0, \dfrac{\pi}{2}\right)$. Theo công thức tính độ dài đường phân giác, theo bất đẳng thức Cô-si cho hai số, $n$ số và chú ý rằng hàm côsin lồi *(lõm)* trong khoảng $\left(0, \dfrac{\pi}{2}\right)$, ta có:
$$\begin{aligned}
\prod_{1 \le i \le n} \frac{MD_i}{MA_i} &= \frac{\displaystyle\prod_{1 \le i \le n} MD_i}{\displaystyle\prod_{1 \le i \le n} MA_i} = \frac{\displaystyle\prod_{1 \le i \le n} \frac{2 MA_i \cdot MA_{i+1}}{MA_i + MA_{i+1}} \cos\beta_i}{\displaystyle\prod_{1 \le i \le n} MA_i} \\
&= \prod_{1 \le i \le n} \frac{2 MA_i \cos\beta_i}{MA_i + MA_{i+1}} \le \prod_{1 \le i \le n} \frac{2 MA_i \cos\beta_i}{2\sqrt{MA_i \cdot MA_{i+1}}} \\
&= \prod_{1 \le i \le n} \cos\beta_i \le \left(\frac{\displaystyle\sum_{1 \le i \le n} \cos\beta_i}{n}\right)^n \le \cos^n\left(\frac{\displaystyle\sum_{1 \le i \le n} \beta_i}{n}\right) = \cos^n \frac{\pi}{n}.
\end{aligned}$$

Vậy tồn tại $i_0 \in \{1, 2, \dots, n\}$ sao cho:
$$\frac{MD_{i_0}}{MA_{i_0}} \le \cos\frac{\pi}{n} < 1 \qquad (1)$$

Trong tam giác $MA_{i_0} A_{i_0+1}$, ta thấy:
$$MD_{i_0} < MA_{i_0} \Rightarrow \alpha_{i_0} < \widehat{MD_{i_0} A_{i_0}} \Rightarrow \alpha_{i_0} < \frac{\pi}{2} \qquad (2)$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/321/figures/t11-317-tam-giac-phan-giac.svg' | relative_url }}" alt="Hình 1: Tam giác M A_i0 A_{i0+1} với chân phân giác D_i0 và hình chiếu H_i0">
  <figcaption>Hình 1</figcaption>
</figure>

Gọi $H_{i_0}$ là hình chiếu của $M$ trên $A_{i_0} A_{i_0+1}$, ta thấy:
$$\sin\alpha_{i_0} = \frac{MH_{i_0}}{MA_{i_0}} \le \frac{MD_{i_0}}{MA_{i_0}} \le \cos\frac{\pi}{n} \qquad (\text{theo } (1))$$
$$\Rightarrow \sin\alpha_{i_0} \le \sin\left(\frac{\pi}{2} - \frac{\pi}{n}\right) = \sin\frac{(n - 2)\pi}{2n} \qquad (3)$$

Theo $(2)$, $\alpha_{i_0} < \dfrac{\pi}{2}$. Dễ thấy $\dfrac{(n - 2)\pi}{2n} < \dfrac{\pi}{2}$. Từ $(3)$, với nhận xét trên, ta có:
$$\alpha_{i_0} \le \frac{(n - 2)\pi}{2n} \Rightarrow \min_{1 \le i \le n} \{\alpha_i\} \le \frac{(n - 2)\pi}{2n}.$$
Đẳng thức xảy ra $\Leftrightarrow A_1 A_2 \dots A_n$ là đa giác đều và $M$ là tâm của đa giác.

*Nhận xét.*
1. Đây là bài toán hay và khó. Nó là sự mở rộng bài toán số 5 trong kì thi vô địch toán quốc tế lần thứ 32, tổ chức tại Thụy Điển, tháng 7 năm 1991.
2. Có 32 bạn giải sai. Các sai lầm chủ yếu là: không chỉ ra sự tồn tại của $i_0$ sao cho $\alpha_{i_0} < \pi/2$; cho rằng hàm $\sin$ đồng biến trong khoảng $(0, \pi)$; áp dụng bất đẳng thức Cô-si cho những số âm.
3. Bạn Nguyễn Lệnh Quân (11A1, ĐHSP Hà Nội) đã đề xuất một lời giải đúng khác thông qua nhận xét: "Nếu đa giác $n$ cạnh có chu vi $a$ thì diện tích của nó không lớn hơn $\dfrac{a^2}{4n\operatorname{cotg}\frac{(n-2)\pi}{2n}}$".
4. *Tuyên dương* các bạn có lời giải tốt đến từ Hưng Yên, Nghệ An, Hải Phòng, Phú Thọ, Hà Nội. — *NGUYỄN MINH HÀ*

### Bài T12/317

*Tứ diện $OABC$ có $OA, OB, OC$ vuông góc với nhau từng đôi một. Đường tròn nội tiếp tam giác $ABC$ tiếp xúc với các cạnh $BC, CA, AB$ lần lượt tại $D, E, F$. Gọi $\alpha, \beta, \gamma$ là số đo các góc nhị diện cạnh $BC, CA, AB$ tương ứng của tứ diện đó. Chứng minh rằng:*
1) $V_{ODEF} = \dfrac{1}{3} OA \cdot OB \cdot OC \cdot \sin\dfrac{A}{2} \cdot \sin\dfrac{B}{2} \cdot \sin\dfrac{C}{2}$, trong đó kí hiệu $A, B, C$ là các góc của $\triangle ABC$.
2) $\operatorname{tg}\alpha \cdot \operatorname{tg}\beta \cdot \operatorname{tg}\gamma \ge 2\sqrt{2}$. Đẳng thức xảy ra khi nào?

**Lời giải.**

1) Gọi $I$ là tâm đường tròn nội tiếp tam giác $ABC$, $r$ là bán kính đường tròn đó. Đặt $OA = a, OB = b, OC = c$; $BC = x, CA = y, AB = z$, trong đó $2p = x + y + z$. Áp dụng định lí Ptô-lê-mê vào các tứ giác nội tiếp $AEIF, BFID$ và $CDIE$ ta được:
$$IA \cdot EF = IE \cdot AF + IF \cdot AE = 2r(p - x) \qquad (1)$$
Tương tự, ta có:
$$IB \cdot FD = 2r(p - y) \qquad (2)$$
$$IC \cdot DE = 2r(p - z) \qquad (3)$$

Từ $(1), (2)$ và $(3)$ ta được:
$$\begin{aligned}
IA \cdot IB \cdot IC &= \frac{8r^3 (p - x)(p - y)(p - z)}{EF \cdot FD \cdot DE} = \frac{8r^3 p(p - x)(p - y)(p - z)}{4pr\left(\dfrac{EF \cdot ED \cdot DE}{4r}\right)} \\
&= \frac{2r^3 S^2(ABC)}{S(ABC) \cdot S(DEF)} = \frac{2r^3 S(ABC)}{S(DEF)}.
\end{aligned}$$
Suy ra:
$$\frac{S(DEF)}{S(ABC)} = \frac{2r^3}{IA \cdot IB \cdot IC} = 2\sin\frac{A}{2}\sin\frac{B}{2}\sin\frac{C}{2}.$$
Từ đó ta được:
$$\frac{V(ODEF)}{V(OABC)} = 2\sin\frac{A}{2}\sin\frac{B}{2}\sin\frac{C}{2}.$$
Vì $V(OABC) = \dfrac{1}{6} abc$ nên ta được hệ thức cần tìm:
$$V(ODEF) = \frac{1}{3} abc \sin\frac{A}{2}\sin\frac{B}{2}\sin\frac{C}{2}.$$

2) Gọi $H$ là chân đường cao hạ từ đỉnh $O$ xuống mặt phẳng $(ABC)$. Dễ chứng minh được $H$ là trực tâm tam giác $ABC$ và $H$ nằm trong tam giác $ABC$ (vì $ABC$ là tam giác nhọn). $AH \perp BC$ tại $A'$, $BH \perp CA$ tại $B'$, $CH \perp AB$ tại $C'$. Thế thì: $\widehat{OA'H} = \alpha$, $\widehat{OB'H} = \beta$, $\widehat{OC'H} = \gamma$ trong đó $\alpha, \beta, \gamma$ là số đo các nhị diện cạnh $BC, CA, AB$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/321/figures/t12-317-tu-dien-oabc.svg' | relative_url }}" alt="Hình vẽ bài T12/317: Tứ diện vuông OABC và đường tròn nội tiếp ABC">
  <figcaption>Hình vẽ bài T12/317</figcaption>
</figure>

Áp dụng ĐL Pi-ta-go và BĐT Cô-si ta có:
$$\operatorname{tg}\alpha = \frac{OA}{OA'}, \quad \operatorname{tg}\beta = \frac{OB}{OB'}, \quad \operatorname{tg}\gamma = \frac{OC}{OC'};$$
$$OA'^2 = \frac{OB^2 \cdot OC^2}{BC^2} = \frac{OB^2 \cdot OC^2}{OB^2 + OC^2}.$$
Tương tự với $OB'^2, OC'^2$. Từ đó suy ra:
$$\operatorname{tg}^2\alpha \cdot \operatorname{tg}^2\beta \cdot \operatorname{tg}^2\gamma = \frac{OA^2 \cdot OB^2 \cdot OC^2}{OA'^2 \cdot OB'^2 \cdot OC'^2} = \frac{(OB^2 + OC^2)(OC^2 + OA^2)(OA^2 + OB^2)}{OA^2 \cdot OB^2 \cdot OC^2} \ge 2^3.$$
Và do đó được: $\operatorname{tg}\alpha \cdot \operatorname{tg}\beta \cdot \operatorname{tg}\gamma \ge 2\sqrt{2}$.

Dấu đẳng thức đạt được khi và chỉ khi $OA = OB = OC$, tức là $OABC$ là một chóp tam giác đều có góc tam diện vuông tại $O$, hay $OABC$ là một tứ diện vuông cân.

*Nhận xét.* Các bạn tham gia giải bài toán này khá đông. Tuy nhiên, đa số các bạn cho lời giải phần 1 khá dài vì sử dụng khá nhiều hệ thức lượng giác liên quan đến các yếu tố trong hình tam giác. *Tuyên dương* các bạn có lời giải tương đối gọn gàng đến từ Hà Nội, Bắc Ninh, Hải Dương, Hưng Yên, Hải Phòng, Nam Định, Thanh Hóa, Nghệ An, Quảng Trị, Đà Nẵng, Lâm Đồng, Tp. HCM, Đồng Tháp. — *NGUYỄN ĐĂNG PHẤT*

### Bài L1/317

*Hai vật $A$ và $B$ chuyển động thẳng đều trên hai đường thẳng hợp với nhau một góc $\alpha = 30^\circ$ về phía giao điểm $O$, với các vận tốc tương ứng là $v_1$ và $v_2 = \dfrac{v_1}{\sqrt{3}}$. Khi khoảng cách giữa hai vật là nhỏ nhất thì vật $A$ cách $O$ một đoạn $d_1 = 30\sqrt{3}\text{ (m)}$. Hỏi lúc đó vật $B$ cách $O$ bao nhiêu?*

**Lời giải.** Chọn các trục tọa độ $Ox$ và $Oy$ như trên hình vẽ. Kí hiệu $x_0$ và $y_0$ là tọa độ vị trí ban đầu của $A$ và $B$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/321/figures/l1-317-hai-vat-chuyen-dong.svg' | relative_url }}" alt="Hình vẽ bài L1/317: Hai vật A và B chuyển động về phía O trên hai trục hợp góc alpha">
  <figcaption>Hình vẽ bài L1/317</figcaption>
</figure>

Phương trình chuyển động của $A$ và $B$ là:
$$x = x_0 - v_1 t; \qquad y = y_0 - v_2 t \qquad (1)$$

Khoảng cách giữa hai vật ở thời điểm $t$ là:
$$\begin{aligned}
d^2 &= x^2 + y^2 - 2xy\cos\alpha \\
&= (v_1^2 + v_2^2 - \sqrt{3}v_1 v_2)t^2 - \left[2(x_0 v_1 + y_0 v_2) - \sqrt{3}(x_0 v_2 + y_0 v_1)\right]t + x_0^2 + y_0^2 - \sqrt{3}x_0 y_0.
\end{aligned}$$

Khoảng cách $d$ đạt cực tiểu khi:
$$t = t_m = \frac{\sqrt{3}(x_0 \sqrt{3} - y_0)}{2v_1} \qquad (2)$$
(vì $v_2 = \dfrac{v_1}{\sqrt{3}}$). Khi đó vật $A$ và vật $B$ cách $O$ là:
$$x_m = x_0 - v_1 t_m \quad \text{và} \quad y_m = y_0 - v_2 t_m \qquad (3)$$
Theo đề bài $x_m = d_1 = 30\sqrt{3}\text{ (m)}$. Do đó từ $(2)$ và $(3)$ tìm được $y_m = x_m \sqrt{3} = 90\text{ (m)}$: vật $B$ cách $O$ là $90\text{m}$.

*Nhận xét.* *Tuyên dương* đông đảo các bạn có lời giải gọn và đúng đến từ Khánh Hòa, Quảng Nam, Phú Yên, Hà Tây, Hòa Bình, Ninh Bình, Bình Định, Thanh Hóa, Quảng Ngãi, Quảng Bình, Hải Phòng, Hà Tĩnh, Hưng Yên, Bắc Giang, Bắc Ninh, Tp. Hồ Chí Minh, Đak Lăk, Vĩnh Long, Nghệ An, Hà Nam, Phú Thọ, Vĩnh Phúc, Hải Dương. — *MAI ANH*

### Bài L2/317

*Đặt một vật sáng $AB$ vuông góc với trục chính của thấu kính $L$ (tại $O_1$) và gương cầu lõm $G$ (tại $O_2$) (hình vẽ). $L$ có tiêu cự $f_1 = 20\text{cm}$ và $G$ có tiêu cự $f_2 = 12\text{cm}$.*
1) *Xác định giá trị $a = O_1 O_2$ để ảnh của $AB$ tạo bởi hệ có chiều cao không đổi khi dịch chuyển $AB$ dọc theo trục chính của hệ.*
2) *Bỏ thấu kính $L$ đi thì thu được ảnh rõ nét của $AB$ cao $0{,}9\text{cm}$ trên một màn $E$. Sau đó đặt một bản hai mặt song song trong suốt có độ dày $e = 2\text{cm}$ vào thế chỗ của thấu kính, thì phải dịch chuyển màn $E$ ra xa hệ thêm một đoạn $b = 13\text{cm}$ mới thu được ảnh rõ nét của $AB$ cao $1{,}2\text{cm}$. Tính chiết suất $n$ của chất làm bản mặt song song.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/321/figures/l2-317-quang-he-thau-kinh-guong.svg' | relative_url }}" alt="Hình vẽ bài L2/317: Quang hệ thấu kính L và gương cầu lõm G">
  <figcaption>Hình vẽ bài L2/317</figcaption>
</figure>

**Lời giải.**

1) Khi dịch chuyển $AB$ dọc theo trục chính của quang hệ, thì tia tới từ $B$ song song với trục chính tới quang hệ luôn không đổi. Do đó, để ảnh của $AB$ tạo bởi quang hệ có chiều cao không đổi thì tia ló khỏi quang hệ của tia tới nói trên phải song song với trục chính. Như vậy có thể có 2 trường hợp:
- Đỉnh gương $O_2$ trùng với tiêu điểm $F_1$ của $L$. Khi đó $a = f_1 = 20\text{ (cm)}$;
- Quang tâm $C$ của gương $G$ trùng với tiêu điểm $F_1$ của $L$. Khi đó: $a = f_1 + 2f_2 = 44\text{ (cm)}$.

2) Khi chưa đặt bản mặt song song, sơ đồ tạo ảnh: $AB \xrightarrow[d, d']{G} A'B'$. Ta có:
$$d' = \frac{d f_2}{d - f_2} \qquad (1)$$
$$k_1 = \frac{f_2}{f_2 - d}; \qquad |k_1| = \frac{A'B'}{AB} = \frac{0{,}9}{AB} \qquad (2)$$

Khi đặt bản mặt song song, sơ đồ tạo ảnh:
$$AB \xrightarrow{BM} A_1 B_1 \xrightarrow[(d - \Delta d)]{G} A_2 B_2 \xrightarrow[(d' + b - \Delta d)]{BM} A_3 B_3$$
Với $\Delta d$ là độ dịch chuyển so với vật của ảnh tạo bởi bản mặt song song:
$$\Delta d = e\left(1 - \frac{1}{n}\right) \qquad (3)$$

Ta có:
$$d' + b - \Delta d = \frac{(d - \Delta d) f_2}{(d - \Delta d) - f_2} \qquad (4)$$
và
$$k_2 = \frac{f_2}{f_2 - (d - \Delta d)}, \qquad |k_2| = \frac{A_2 B_2}{AB} = \frac{A_3 B_3}{AB} = \frac{1{,}2}{AB} \qquad (5)$$

Từ $(2)$ và $(5)$ ta có:
$$\frac{|k_1|}{|k_2|} = \frac{0{,}9}{1{,}2} = \frac{3}{4} \Rightarrow \frac{f_2 - (d - \Delta d)}{f_2 - d} = \frac{3}{4} \Rightarrow f_2 = d - 4\Delta d \qquad (6)$$

Từ $(1), (4)$ và $(6)$, rút ra:
$$(\Delta d)^2 - 13(\Delta d) + 12 = 0.$$
Phương trình này có 2 nghiệm: $\Delta d = 1\text{cm}$ và $\Delta d = 12\text{cm}$ *(bản in trên báo trang 7 ghi nhầm $13\text{cm}$, thực tế nghiệm thứ hai là $12\text{cm}$)* — nghiệm này bị loại, vì theo $(3)$ thì $\Delta d < e = 2\text{cm}$. Thay $\Delta d = 1\text{cm}$ và $e = 2\text{cm}$ vào $(3)$ tìm được $n = 2$.

*Nhận xét.* *Tuyên dương* các bạn có lời giải gọn và đúng đến từ Đồng Nai, Bắc Ninh, Bắc Giang, Đà Nẵng, Phú Thọ, Vĩnh Phúc, Quảng Bình, Đak Lăk, Quảng Ngãi, Hưng Yên, Bình Định, Nghệ An. — *MAI ANH*
