---
layout: thtt_article
title: "Giải bài kỳ trước (Kỳ 567 — T1–T12, L1–L2)"
slug: "giai-bai-ky-truoc-567"
section: "Giải bài kỳ trước"
author: "Nhiều tác giả"
issue: 571
month: 1
year: 2025
magazine_pages: "20–29"
pages: "20–29"
lang: vi
permalink: /thtt/571/giai-bai-ky-truoc-567/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/571/photos/sec-giai-bai.webp' | relative_url }}" alt="Chuyên mục Giải bài kỳ trước">
</figure>

### Bài T1/567
*Tìm các chữ số $a, b, c, d$ (không nhất thiết khác nhau) sao cho $\overline{ab}$ và $\overline{abcd}$ là các số nguyên tố. Ngoài ra $c$ là chữ số khác $0$ và $b^2 = b + 9c + d$.*

**Lời giải.** Do $\overline{ab}$ và $\overline{abcd}$ là các số nguyên tố nên $b, d \in \{1; 3; 7; 9\}$ $(*)$. Từ $b^2 = b + 9c + d$ suy ra $b(b - 1) = 9c + d > 9 \Rightarrow b > 3$, nên $b \in \{7; 9\}$.
- Nếu $b = 7$: $9c + d = 42 = 36 + 6 \Rightarrow d - 6 = 9(4 - c) \mathrel{\vdots} 9$, không có $d$ thỏa mãn $(*)$.
- Nếu $b = 9$: $9c + d = 72 = 63 + 9 \Rightarrow d - 9 = 9(7 - c) \mathrel{\vdots} 9$, thỏa mãn $(*)$ khi và chỉ khi $d = 9$, suy ra $c = 7$. Số cần tìm có dạng $\overline{a979}$.

Vì $\overline{a9}$ nguyên tố nên $a \in \{1; 2; 5; 7; 8\}$. Nếu $a \in \{2; 5; 8\}$ thì $a + 9 + 7 + 9 = a + 25 \mathrel{\vdots} 3$ (loại). Nếu $a = 7$ thì $7979 = 79 \cdot 101$ là hợp số (loại). Số $1979$ không chia hết cho mọi số nguyên tố từ $3$ đến $43$ (mà $47^2 > 2000$) nên $1979$ nguyên tố và $19$ cũng nguyên tố.

Vậy $a = 1,\ b = 9,\ c = 7,\ d = 9$.

*Nhận xét:* Nhiều bạn viết tắt hoặc chọn ngay $a = 1$ mà không xét đủ các giá trị của $a$. *Các bạn có lời giải đúng tiêu biểu đến từ Phú Thọ, Vĩnh Phúc, Bắc Ninh, Nghệ An, Hà Tĩnh, Quảng Ngãi và Cộng hòa Áo.* — **Nguyễn Việt Hải**

### Bài T2/567
*Cho hình vuông $ABCD$, trên cạnh $CD$ lấy điểm $M$ tùy ý không trùng với $C$ và $D$. Trên cạnh $BC$ lấy điểm $N$ sao cho $CN = DM$. Chứng minh $AM > \dfrac{AN}{2}$.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/571/figures/fig-07-1.svg' | relative_url }}" alt="Hình vẽ lời giải Bài T2/567">
</figure>

Trên tia đối của tia $CB$ lấy điểm $P$ sao cho $CN = CP$. Hai tam giác vuông $ADM$ và $DCP$ có $AD = DC,\ DM = CP$ nên $\triangle ADM = \triangle DCP$ (c.g.c) $\Rightarrow AM = PD$ (1).

Mặt khác $CN = CP$ và $MC \perp NP$ nên $\triangle MNP$ cân tại $M \Rightarrow MN = PM$ (2).

Vì $M$ nằm trên cạnh $CD$ ($M \ne C, D$) nên $CM < CD \Rightarrow PM < PD$ (quan hệ đường xiên và hình chiếu) (3).

Từ (1), (2), (3) suy ra $AM > MN$. Trong $\triangle AMN$ ta có $AM + MN > AN \Rightarrow 2AM > AM + MN > AN \Rightarrow AM > \dfrac{AN}{2}$.

*Nhận xét:* Các bạn có lời giải tốt đến từ Bắc Ninh, Quảng Ngãi và Cộng hòa Áo. — **Hồ Hải**

### Bài T3/567
*Tìm các số nguyên dương $a, b$ thỏa mãn $(a + b + 1)(a^2 + b^2 + 1)(a^3 + b^3 + 1)$ là lũy thừa với số mũ nguyên dương của một số nguyên tố.*

**Lời giải.** Giả sử tích trên là lũy thừa của số nguyên tố $p$. Khi đó $a + b + 1,\ a^2 + b^2 + 1,\ a^3 + b^3 + 1$ đều là các lũy thừa của $p$. Vì $a + b + 1 \le a^2 + b^2 + 1 \le a^3 + b^3 + 1$ nên $a^3 + b^3 + 1$ và $a^2 + b^2 + 1$ đều chia hết cho $a + b + 1$.

Mặt khác:
$$a^3 + b^3 + 1 - 3ab = (a + b + 1)(a^2 + b^2 + 1 - ab - a - b),$$
$$a^2 + b^2 + 1 = (a + b + 1)(a + b - 1) + 2 - 2ab.$$

Do đó $3ab$ và $2 - 2ab$ đều chia hết cho $a + b + 1 \Rightarrow 6 = 3(2 - 2ab) + 2 \cdot 3ab \mathrel{\vdots} (a + b + 1)$. Vì $a + b + 1 \ge 3$ là lũy thừa của số nguyên tố $p$ nên $a + b + 1 = 3 \Rightarrow a = b = 1$. Thử lại thỏa mãn. Vậy $(a; b) = (1; 1)$.

*Nhận xét:* Các bạn có lời giải tốt đến từ Phú Thọ, Vĩnh Phúc, Bắc Ninh và Nghệ An. — **Hoàng Ngọc Minh**

### Bài T4/567
*Cho tam giác nhọn $ABC$ và $H$ là điểm thuộc miền trong tam giác. Gọi $D, E, F$ lần lượt là hình chiếu vuông góc của $H$ trên các cạnh $AB, BC, CA$. Dựng đường tròn ngoại tiếp tam giác $DEF$. Đường tròn này cắt cạnh $BC$ tại điểm thứ hai $M$. Gọi $P, Q$ lần lượt là trung điểm của $AB, BC$; $N$ là giao điểm của $PQ$ và $MF$. Chứng minh tam giác $NDF$ là tam giác cân.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/571/figures/fig-07-2.svg' | relative_url }}" alt="Hình vẽ lời giải Bài T4/567">
</figure>

Gọi $I$ là giao điểm của $MF$ với đường qua $D$ vuông góc với $DF$. Dễ thấy các tứ giác $DFEM$ và $HDBE$ nội tiếp nên $\widehat{DEM} = \widehat{DFM},\ \widehat{DHB} = \widehat{DEB}$. Suy ra $\widehat{DHB} = \widehat{DFM}$, dẫn tới $\triangle IDF \sim \triangle BDH$ (g.g) $\Rightarrow \dfrac{DF}{DH} = \dfrac{DI}{DB} \iff \dfrac{DF}{DI} = \dfrac{DH}{DB}$.

Lại có $\widehat{BDI} = \widehat{FDH}$ (cùng phụ $\widehat{IDH}$), suy ra $\triangle DBI \sim \triangle HDF \Rightarrow \widehat{DBI} = \widehat{DHF} = 180^\circ - \widehat{DAF}$. Mà $\widehat{DBI}$ và $\widehat{DAF}$ ở vị trí trong cùng phía nên $BI \parallel AC$.

Vì $PQ$ là đường trung bình $\triangle ABC$ nên $PQ \parallel AC$, suy ra $PN$ là đường trung bình hình thang $BIFA$, do đó $N$ là trung điểm $FI$. Tam giác $FDI$ vuông tại $D$ có $N$ là trung điểm cạnh huyền $IF$ nên $ND = NF$, tức $\triangle DNF$ cân tại $N$ (đpcm).

*Nhận xét:* Không có bạn nào có lời giải đúng cho bài toán trên. — **Nguyễn Thanh Hồng**

### Bài T5/567
*Giải hệ phương trình*
$$\begin{cases} x + y + z = 1 \\ x^2 y + y^2 z + z^2 x = \dfrac{4}{27} \\ x, y, z \ge 0. \end{cases}$$

**Lời giải.** Do vai trò $x, y, z$ hoán vị vòng quanh, không giảm tổng quát giả sử $x \ge y \ge 0$ và $x \ge z \ge 0$. Khi đó $y^2 z \le xyz$ và $z^2 x = \dfrac{1}{2} z^2 x + \dfrac{1}{2} z^2 x \le \dfrac{1}{2} x^2 z + \dfrac{1}{2} z^2 x$. Suy ra:
$$x^2 y + y^2 z + z^2 x \le x^2 y + xyz + \frac{1}{2} x^2 z + \frac{1}{2} z^2 x = xy(x + z) + \frac{1}{2} xz(x + z) = x(x + z)\left(y + \frac{z}{2}\right) = 4 \cdot \frac{x}{2} \cdot \frac{x + z}{2} \cdot \left(y + \frac{z}{2}\right).$$

Áp dụng BĐT Cauchy cho ba số không âm:
$$\frac{x}{2} \cdot \frac{x + z}{2} \cdot \left(y + \frac{z}{2}\right) \le \frac{1}{27}\left(\frac{x}{2} + \frac{x + z}{2} + y + \frac{z}{2}\right)^3 = \frac{1}{27}(x + y + z)^3 = \frac{1}{27}.$$

Do đó $x^2 y + y^2 z + z^2 x \le \dfrac{4}{27}$. Đẳng thức xảy ra khi và chỉ khi
$$\begin{cases} x + y + z = 1 \\ \dfrac{x}{2} = \dfrac{x + z}{2} = y + \dfrac{z}{2} \\ xyz = y^2 z,\ x^2 z = z^2 x \end{cases} \iff (x; y; z) = \left(\frac{2}{3}; \frac{1}{3}; 0\right).$$

Hoán vị vòng quanh thu được ba nghiệm $(x; y; z)$ là $\left(\dfrac{2}{3}; \dfrac{1}{3}; 0\right),\ \left(\dfrac{1}{3}; 0; \dfrac{2}{3}\right),\ \left(0; \dfrac{2}{3}; \dfrac{1}{3}\right)$.

*Nhận xét:* Cần chú ý hệ chỉ bất biến theo hoán vị vòng quanh, không đối xứng hoàn toàn. Tuyên dương Nguyễn Thanh Mai (Phú Thọ) và Lê Bạch Hải Đăng (Cộng hòa Áo). — **Phạm Thị Bạch Ngọc**

### Bài T6/567
*Cho $a, b, c$ là các số thực dương thỏa mãn $ab + bc + ca = 3abc$. Chứng minh rằng*
$$\frac{ab}{a^3 + b^3 + a^2 c + b^2 c} + \frac{bc}{b^3 + c^3 + b^2 a + c^2 a} + \frac{ca}{c^3 + a^3 + c^2 b + a^2 b} \le \frac{3}{4}.$$

**Lời giải.** Giả thiết tương đương $\dfrac{1}{a} + \dfrac{1}{b} + \dfrac{1}{c} = 3$. Áp dụng $a^3 + b^3 \ge ab(a + b),\ a^2 + b^2 \ge 2ab$ và $\dfrac{1}{x} + \dfrac{1}{y} \ge \dfrac{4}{x + y}$:
$$\frac{ab}{a^3 + b^3 + a^2 c + b^2 c} \le \frac{ab}{ab(a + b) + c(a^2 + b^2)} \le \frac{ab}{4}\left(\frac{1}{ab(a + b)} + \frac{1}{2abc}\right) = \frac{1}{4} \cdot \frac{1}{a + b} + \frac{1}{8c} \le \frac{1}{16}\left(\frac{1}{a} + \frac{1}{b}\right) + \frac{1}{8c}.$$

Thiết lập hai bất đẳng thức tương tự rồi cộng vế theo vế, ta được:
$$\text{VT} \le \frac{1}{4}\left(\frac{1}{a} + \frac{1}{b} + \frac{1}{c}\right) = \frac{3}{4}.$$
Đẳng thức xảy ra khi và chỉ khi $a = b = c = 1$.

*Nhận xét:* Có thể đánh giá cách khác từ $(a + b + c)\left(\dfrac{1}{a} + \dfrac{1}{b} + \dfrac{1}{c}\right) \ge 9 \Rightarrow a + b \ge 3 - c$, suy ra $a^3 + b^3 + a^2 c + b^2 c \ge ab(3 + c)$ và dùng $\dfrac{1}{1 + 1 + 1 + c} \le \dfrac{1}{16}\left(3 + \dfrac{1}{c}\right)$. *Các bạn có lời giải tốt đến từ TP. Hồ Chí Minh, Sóc Trăng, Long An, Hưng Yên, Phú Yên, Nghệ An, Hà Tĩnh và CH Áo.* — **Nguyễn Anh Dũng**

### Bài T7/567
*Giải hệ phương trình*
$$\begin{cases} 4x^2 + 9y^2 + \dfrac{48xy}{2x + 3y} = 16 & (1) \\ \sqrt{x^2 + 16} + \dfrac{5}{2}\sqrt{2x + 3y} = 2x + \sqrt{x^2 + 7}. & (2) \end{cases}$$

**Lời giải.** Điều kiện: $2x + 3y > 0$. Ta có:
$$(1) \iff (2x + 3y)\left[(2x + 3y)^2 - 12xy\right] + 48xy = 16(2x + 3y)$$
$$\iff (2x + 3y - 4)\left[4x^2 + 9y^2 + 4(2x + 3y)\right] = 0 \iff 2x + 3y = 4$$
(vì $2x + 3y > 0$ nên $4x^2 + 9y^2 + 4(2x + 3y) > 0$).

Thay $2x + 3y = 4$ vào (2): $\sqrt{x^2 + 16} - \sqrt{x^2 + 7} = 2x - 5$ (3). Do vế trái dương nên $x > \dfrac{5}{2}$. Biến đổi (3):
$$(\sqrt{x^2 + 16} - 5) - (\sqrt{x^2 + 7} - 4) = 2(x - 3) \iff (x - 3)\left(\frac{x + 3}{\sqrt{x^2 + 16} + 5} - \frac{x + 3}{\sqrt{x^2 + 7} + 4} - 2\right) = 0.$$

Với $x > \dfrac{5}{2}$ thì $x + 3 > 0$ và $\sqrt{x^2 + 16} + 5 > \sqrt{x^2 + 7} + 4$, nên biểu thức trong ngoặc luôn âm. Vậy $x = 3 \Rightarrow y = -\dfrac{2}{3}$.

Kết luận: Hệ phương trình có nghiệm duy nhất $(x; y) = \left(3; -\dfrac{2}{3}\right)$.

*Nhận xét:* Các bạn có lời giải tốt đến từ Vĩnh Long, Kiên Giang, Đồng Tháp, Thanh Hóa, Long An, Hưng Yên, Quảng Bình, Sóc Trăng, Phú Thọ, Lâm Đồng, Nghệ An và CH Áo. — **Trần Hữu Nam**

### Bài T8/567
*Cho tam giác $ABC$, đường cao $AH$. Các điểm $M, N$ thuộc đoạn $BC$. Đường thẳng qua $A$ vuông góc với $AM$ cắt đường thẳng qua $N$ vuông góc với $AC$ tại $E$; đường thẳng qua $A$ vuông góc với $AN$ cắt đường thẳng qua $M$ vuông góc với $AB$ tại $F$. Chứng minh $AH, BE, CF$ đồng quy.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/571/figures/fig-07-3.svg' | relative_url }}" alt="Hình vẽ lời giải Bài T8/567">
</figure>

Ta xét trường hợp $\triangle ABC$ nhọn (trường hợp vuông hoặc tù tương tự). Qua $B$ kẻ đường thẳng vuông góc với $CF$ cắt $AH$ tại $I$. Do các cặp góc có cạnh tương ứng vuông góc: $\widehat{AIB} = \widehat{MCF},\ \widehat{ABI} = \widehat{MFC}$, suy ra $\triangle AIB \sim \triangle MCF \Rightarrow AI = \dfrac{AB \cdot MC}{MF}$ (1).

Mặt khác từ $\widehat{AFM} = \widehat{BAN},\ \widehat{AEN} = \widehat{CAM}$ ta có:
$$\frac{NB}{MC} = \frac{S_{ABN} }{S_{ACM} } = \frac{AB \cdot AN \cdot \sin\widehat{BAN} }{AC \cdot AM \cdot \sin\widehat{CAM} } = \frac{AB \cdot AN \cdot \sin\widehat{AFM} }{AC \cdot AM \cdot \sin\widehat{AEN} } \quad (2).$$

Áp dụng định lí sin trong $\triangle AMF, \triangle ANE$ với $\widehat{MAF} = \widehat{NAE}$:
$$\frac{AN \cdot \sin\widehat{AFM} }{AM \cdot \sin\widehat{AEN} } = \frac{AN}{\sin\widehat{AEN} } \cdot \frac{\sin\widehat{AFM} }{AM} = \frac{NE}{\sin\widehat{NAE} } \cdot \frac{\sin\widehat{MAF} }{MF} = \frac{NE}{MF} \quad (3).$$

Từ (2) và (3) suy ra $\dfrac{NB}{NE} = \dfrac{AB}{AC} \cdot \dfrac{MC}{MF}$ (4). Kết hợp (1) và (4) thu được $\dfrac{NB}{NE} = \dfrac{AI}{AC}$. Lại có $\widehat{IAC} = \widehat{BNE}$ nên $\triangle AIC \sim \triangle NBE \Rightarrow \widehat{AIC} = \widehat{NBE}$.

Gọi $K = BE \cap CI$, khi đó $\widehat{HIC} = \widehat{CBK} \Rightarrow \widehat{BKC} = 180^\circ - (\widehat{CBK} + \widehat{KCB}) = 180^\circ - (\widehat{HIC} + \widehat{ICH}) = 90^\circ \Rightarrow CI \perp BE$. Vậy $AH, BE, CF$ là ba đường cao của $\triangle BCI$, nên chúng đồng quy.

*Nhận xét:* Có thể giải bằng định lí Ceva dạng lượng giác. Các bạn có lời giải đúng đến từ Quảng Bình, Phú Yên, Long An và Kiên Giang. — **Hồ Quang Vinh**

### Bài T9/567
*Có $9$ giáo viên ngồi chung một bàn tham gia chấm kì thi chọn học sinh giỏi ở tỉnh A. Chứng tỏ rằng luôn có $4$ giáo viên quen biết nhau hoặc có $3$ giáo viên không quen biết nhau.*

**Lời giải.** Ta dùng bổ đề Ramsey quen thuộc ($R(3, 3) = 6$): tô màu các cạnh và đường chéo của $K_6$ bằng hai màu xanh/đỏ thì luôn có một tam giác cùng màu.

Phát biểu lại bằng ngôn ngữ đồ thị: xét $9$ điểm $A, B, C, D, E, F, G, H, K$ (quen biết tô đỏ, không quen tô xanh). Nếu tồn tại tam giác xanh thì xong. Giả sử không có tam giác xanh (mọi $3$ điểm có ít nhất $1$ cạnh đỏ). Xét hai khả năng:
- *(a)* Tồn tại một điểm $A$ có ít nhất $4$ cạnh xanh $AB, AC, AD, AE$. Vì không có tam giác xanh nên mọi đoạn nối hai điểm trong $\{B, C, D, E\}$ đều đỏ, tạo thành $K_4$ đỏ.
- *(b)* Mọi điểm có nhiều nhất $3$ cạnh xanh. Không thể mọi điểm đều có đúng $3$ cạnh xanh vì tổng bậc $9 \cdot 3 = 27$ là số lẻ. Vậy có điểm $A$ có nhiều nhất $2$ cạnh xanh, tức có ít nhất $6$ cạnh đỏ $AB, AC, AD, AE, AF, AG$. Theo bổ đề Ramsey cho $6$ điểm $B, C, D, E, F, G$, tồn tại tam giác cùng màu (phải là tam giác đỏ, giả sử $BCD$). Khi đó $ABCD$ tạo thành $K_4$ đỏ.

Bài toán được chứng minh hoàn toàn.

*Nhận xét:* Các bạn có lời giải đúng: Đặng Thành Trung (Vĩnh Long), Trần Thái Dương và Trương Khánh Chi (Vĩnh Phúc). — **Nguyễn Tiến Lâm**

### Bài T10/567
*Cho phương trình $3x^6 + 3x^5 - 14x^4 - 18x^3 + 3x^2 + 7x + 1 = 0$ (1).*
a) *Chứng minh phương trình (1) có đúng $6$ nghiệm thực $x_1, x_2, x_3, x_4, x_5, x_6$ đôi một phân biệt và đều là số vô tỷ.*
b) *Tính giá trị của biểu thức*
$$T = \prod_{k=1}^{6} \frac{8x_k^4 + 18x_k^3 - 6x_k^2 - 10x_k + 5}{3x_k^2 + 3x_k - 6}.$$

**Lời giải** *(của bạn Đỗ Quang Anh, 10T1, THPT chuyên Hưng Yên).*

a) Xét hàm liên tục $f(x) = 3x^6 + 3x^5 - 14x^4 - 18x^3 + 3x^2 + 7x + 1$. Ta có:
$$f(-2) > 0,\ f\left(-\frac{8}{5}\right) < 0,\ f(-1) > 0,\ f\left(-\frac{1}{5}\right) < 0,\ f(0) > 0,\ f(1) < 0,\ f(3) > 0.$$
Do đó $f(x)$ có $6$ nghiệm thực phân biệt thuộc $6$ khoảng rời nhau $\left(-2; -\dfrac{8}{5}\right), \left(-\dfrac{8}{5}; -1\right), \left(-1; -\dfrac{1}{5}\right), \left(-\dfrac{1}{5}; 0\right), (0; 1), (1; 3)$.

Nếu $r = \dfrac{a}{b}$ ($(a, b) = 1$) là nghiệm hữu tỷ của (1) thì $a \in \{\pm 1\},\ b \in \{\pm 1, \pm 3\}$, nên $r \in \left\{\pm 1, \pm \dfrac{1}{3}\right\}$. Thử trực tiếp đều không thỏa mãn. Vậy cả $6$ nghiệm đều vô tỷ.

b) Từ $3x_k^6 + 3x_k^5 - 14x_k^4 - 18x_k^3 + 3x_k^2 + 7x_k + 1 = 0$ biến đổi được:
$$8x_k^4 + 18x_k^3 - 6x_k^2 - 10x_k + 5 = (3x_k^2 + 3x_k - 6)(x_k^4 - 1).$$
Suy ra:
$$T = \prod_{k=1}^{6} (x_k^4 - 1) = \prod_{k=1}^{6} (x_k - 1) \prod_{k=1}^{6} (x_k + 1) \prod_{k=1}^{6} (x_k - i) \prod_{k=1}^{6} (x_k + i).$$
Vì $f(x) = 3\prod_{k=1}^{6}(x - x_k)$ nên:
$$\prod_{k=1}^{6}(x_k - 1) = \frac{f(1)}{3} = -\frac{15}{3},\quad \prod_{k=1}^{6}(x_k + 1) = \frac{f(-1)}{3} = \frac{1}{3},$$
$$\prod_{k=1}^{6}(x_k - i) = \frac{f(i)}{3} = \frac{28i - 19}{3},\quad \prod_{k=1}^{6}(x_k + i) = \frac{f(-i)}{3} = \frac{-28i - 19}{3}.$$
Nhân lại thu được $T = -\dfrac{5725}{27}$.

*Nhận xét:* Ngoài Quang Anh, hai bạn Nguyễn Lê Minh (Lâm Đồng) và Nguyễn Chánh Thiện (TP. HCM) có lời giải tốt. — **Đặng Hùng Thắng**

### Bài T11/567
*Cho $f: \mathbb{R} \to \mathbb{R}$ là hàm liên tục tuần hoàn với chu kỳ cơ sở $2\pi$ thỏa mãn $f(x + y)f(x - y) = f^2(x) - f^2(y)$ với mọi $x, y \in \mathbb{R}$ (1). Chứng minh $f(x) \le \left|f\left(\dfrac{\pi}{2}\right)\right|$ với mọi $x \in \mathbb{R}$ $(*)$.*

**Lời giải.** Thay $x = y = 0$ vào (1) được $f(0) = 0 \Rightarrow f(2\pi) = 0$. Thay $y$ bởi $-y$ trong (1) và so sánh suy ra $(f(-y))^2 = (f(y))^2$. Cho $x = 0$ trong (1) được $f(y)f(-y) = -(f(y))^2$, suy ra $f$ là hàm lẻ.

Thay $y = \pi$ vào (1): $(f(x + \pi))^2 - (f(x))^2 = -(f(\pi))^2$ (3). Thay $x$ bởi $x + \pi$ vào (3) và dùng tính tuần hoàn $2\pi$: $f(x + 2\pi)f(x) = (f(x + \pi))^2 - (f(\pi))^2$ (4). Từ (3) và (4) suy ra $(f(\pi))^2 = -(f(\pi))^2 \Rightarrow f(\pi) = 0$.

Chứng minh $f(t) \ne 0$ trên $(0, \pi)$: nếu $f(a) = 0$ với $a \in (0, \pi)$ thì từ (1) có $(f(x + a))^2 = (f(x))^2 = (f(x - a))^2$ và $f(x + a)f(x - a) = (f(x))^2 \ge 0$, suy ra $f(x + a) = f(x - a)$ với mọi $x$, tức $f$ tuần hoàn với chu kỳ $2a < 2\pi$, trái giả thiết chu kỳ cơ sở $2\pi$.

Thay $x = \dfrac{\pi}{2}$ vào (1):
$$f\left(\frac{\pi}{2} + y\right) f\left(\frac{\pi}{2} - y\right) = \left(f\left(\frac{\pi}{2}\right)\right)^2 - (f(y))^2,\ \forall y \in \mathbb{R}.$$
Vì $f$ liên tục và không đổi dấu trên $(0, \pi)$ nên $f\left(\dfrac{\pi}{2} + y\right)$ và $f\left(\dfrac{\pi}{2} - y\right)$ cùng dấu với mọi $y \in \left(-\dfrac{\pi}{2}, \dfrac{\pi}{2}\right)$, suy ra $(f(y))^2 \le \left(f\left(\dfrac{\pi}{2}\right)\right)^2$. Kết hợp tính lẻ và tuần hoàn $2\pi$, ta có $(*)$.

*Nhận xét:* Đề bài in thiếu chữ "chu kỳ cơ sở $2\pi$" khiến bước chứng minh không có nghiệm trong $(0, \pi)$ cần bổ sung giả thiết này. — **Nguyễn Văn Mậu**

### Bài T12/567
*Cho tam giác $ABC$ có tâm ngoại tiếp $O$; $A_0, B_0, C_0$ là trung điểm $BC, CA, AB$. Đường tròn $(O_a)$ đi qua $B_0, C_0$ và tiếp xúc trong với $(O)$ tại $A_1 \ne A$; tương tự xác định $(O_b), B_1$ và $(O_c), C_1$. Chứng minh $AA_1, BB_1, CC_1$ đồng quy tại một điểm thuộc đường thẳng Euler của $\triangle ABC$.*

**Lời giải.** Ta dùng bổ đề:

*Bổ đề.* Cho $\triangle ABC$ nội tiếp $(O)$, trung điểm các cạnh là $A_0, B_0, C_0$. Gọi $A_1$ là giao điểm của $B_0C_0$ với tiếp tuyến của $(O)$ tại $A$; tương tự xác định $B_1, C_1$. Khi đó $A_1, B_1, C_1$ cùng thuộc một đường thẳng vuông góc với đường thẳng Euler của $\triangle ABC$.

*Chứng minh bổ đề.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/571/figures/fig-07-4.svg' | relative_url }}" alt="Hình vẽ Bổ đề Bài T12/567">
</figure>

Gọi $(N)$ là đường tròn Euler (ngoại tiếp $\triangle A_0B_0C_0$), $G$ là trọng tâm $\triangle ABC$; $B_2, C_2$ là giao điểm thứ hai của $BG, CG$ với $(O)$. Áp dụng định lí Pascal cho lục giác suy biến $\begin{pmatrix} A & C_2 & B \\ B_2 & A & C \end{pmatrix}$ suy ra $AA \cap B_2C_2$, $B_0 = AC \cap BB_2$, $C_0 = AB \cap CC_2$ thẳng hàng, nên $A_1, B_2, C_2$ thẳng hàng.

Vì $G$ là trọng tâm nên $\overline{GB_0} \cdot \overline{GB_2} = -\dfrac{1}{2}\overline{GB} \cdot \overline{GB_2} = -\dfrac{1}{2}\overline{GC} \cdot \overline{GC_2} = \overline{GC_0} \cdot \overline{GC_2}$, suy ra $B_0C_0C_2B_2$ nội tiếp. Do đó $\mathcal{P}_{A_1/(O)} = \overline{A_1B_2} \cdot \overline{A_1C_2} = \overline{A_1B_0} \cdot \overline{A_1C_0} = \mathcal{P}_{A_1/(N)}$. Tương tự cho $B_1, C_1$, vậy $A_1, B_1, C_1$ nằm trên trục đẳng phương của $(O)$ và $(N)$, tức đường thẳng vuông góc với đường thẳng Euler $ON$.

*Trở lại bài toán T12/567.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/571/figures/fig-07-5.svg' | relative_url }}" alt="Hình vẽ lời giải Bài T12/567">
</figure>

Gọi $A_2$ là giao điểm hai tiếp tuyến của $(O)$ tại $A$ và $A_1$; tương tự $B_2, C_2$. Gọi $(K_a)$ là đường tròn ngoại tiếp $\triangle AB_0C_0$. Vì $B_0C_0 \parallel BC$ nên $(K_a)$ tiếp xúc với $(O)$ tại $A$. Khi đó $\mathcal{P}_{A_2/(O_a)} = A_2A_1^2 = A_2A^2 = \mathcal{P}_{A_2/(K_a)}$, suy ra $A_2$ thuộc trục đẳng phương $B_0C_0$ của $(O_a)$ và $(K_a)$, tức $A_2$ là giao của $B_0C_0$ với tiếp tuyến của $(O)$ tại $A$.

Theo bổ đề, $A_2, B_2, C_2$ cùng thuộc một đường thẳng $\Delta$ vuông góc với đường thẳng Euler của $\triangle ABC$ (1). Mặt khác $AA_1, BB_1, CC_1$ lần lượt là đường đối cực của $A_2, B_2, C_2$ đối với $(O)$, nên chúng đồng quy tại cực $S$ của $\Delta$ (2). Vì $O$ thuộc đường thẳng Euler và $OS \perp \Delta$ nên $S$ thuộc đường thẳng Euler của $\triangle ABC$ (đpcm).

*Nhận xét:* 4 bạn gửi lời giải: Nguyễn Duy Phúc (Thừa Thiên Huế), Nguyễn Tri Hiển (Quảng Nam), Phan Trình Nguyên (Gia Lai), Đặng Thành Trung (Vĩnh Long). — **Nguyễn Minh Hà**

### Bài L1/567
*Một trạm phát điện có hiệu điện thế $500\text{ V}$ truyền đi công suất $\mathcal{P} = 50\text{ kW}$ trên đường dây có điện trở $R = 4\ \Omega$.*
1. *Tính công suất hao phí, độ giảm thế, hiệu suất truyền tải và hiệu điện thế tại nơi tiêu thụ.*
2. *Nếu dùng máy biến thế lí tưởng tăng áp có tỉ số vòng dây sơ cấp/thứ cấp bằng $0{,}1$, tính lại các đại lượng trên.*

**Lời giải.**
1. Khi $U = 500\text{ V}$:
   - $\mathcal{P}_{\text{hp} } = \dfrac{\mathcal{P}^2}{U^2} R = \dfrac{50000^2}{500^2} \cdot 4 = 40000\text{ W} = 40\text{ kW}$.
   - $H = \dfrac{\mathcal{P} - \mathcal{P}_{\text{hp} } }{\mathcal{P} } = \dfrac{50000 - 40000}{50000} = 20\%$.
   - $\Delta U = RI = \dfrac{\mathcal{P} }{U} R = \dfrac{50000}{500} \cdot 4 = 400\text{ V}$, nên $U' = U - \Delta U = 100\text{ V}$.
2. Khi tăng áp $10$ lần ($U_2 = 5000\text{ V}$):
   - $\mathcal{P}_{\text{hp} } = \dfrac{50000^2}{5000^2} \cdot 4 = 400\text{ W} = 0{,}4\text{ kW}$.
   - $H = \dfrac{50000 - 400}{50000} = 99{,}2\%$.
   - $\Delta U = \dfrac{50000}{5000} \cdot 4 = 40\text{ V}$, nên $U' = 5000 - 40 = 4960\text{ V}$.

*Nhận xét:* Tòa soạn không nhận được lời giải nào cho bài này. — **Nguyễn Xuân Quang**

### Bài L2/567
*Cho mạng tinh thể sắt hình lập phương, mỗi ô lập phương nguyên tố có một nguyên tử sắt. Tìm hằng số mạng tinh thể (khoảng cách gần nhất giữa các nguyên tử sắt), biết nguyên tử lượng sắt là $56$ và khối lượng riêng $\rho = 7{,}9\text{ g/cm}^3$.*

**Lời giải.** Số nguyên tử sắt trong $1\text{ cm}^3$ là:
$$n = \frac{\rho}{\mu} N_A \approx 8{,}5 \cdot 10^{22}\text{ cm}^{-3}.$$
Thể tích một ô lập phương nguyên tố là $V_1 = \dfrac{1}{n}$. Độ dài cạnh ô lập phương là:
$$l = \sqrt[3]{V_1} = \sqrt[3]{\frac{1}{n} } \approx 2{,}3 \cdot 10^{-8}\text{ cm}.$$

*Nhận xét:* Chúc mừng Lê Minh Chánh, Bùi Thị Tường Lam (Cần Thơ) và Trương Minh Phúc (Thừa Thiên Huế). — **Đinh Thị Thái Quỳnh**
