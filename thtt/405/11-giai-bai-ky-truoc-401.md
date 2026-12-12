---
layout: thtt_article
title: "Giải bài kì trước (Các bài của số 401) & Đính chính cho mục Đề ra kì này"
slug: "11-giai-bai-ky-truoc-401"
section: "Giải bài kì trước"
author: "Nhiều tác giả"
issue: 405
month: "03"
year: 2011
magazine_pages: "18–26"
pages: "18–26"
lang: vi
permalink: /thtt/405/11-giai-bai-ky-truoc-401/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/405/photos/header-giai-bai.webp' | relative_url }}" alt="Giải bài kì trước">
</figure>

### ★ Bài T1/401
*Cho số tự nhiên $n$ lớn hơn $11$. Hỏi có tồn tại hay không số tự nhiên $x$ sao cho $n^{2010} < x < n^{2011}$ và $x$ có ít nhất $2011$ chữ số tận cùng là $0$?*

**Lời giải.** Do $n > 11$ nên

$$n^{2011} - n^{2010} = n^{2010}(n - 1) > 11^{2010} \times 10 > 10^{2011},$$

nghĩa là có ít nhất $10^{2011}$ số tự nhiên liên tiếp nằm giữa hai số $n^{2010}$ và $n^{2011}$. Trong $10^{2011}$ số tự nhiên liên tiếp đó có một số chia hết cho $10^{2011}$, đó chính là số $x$ cần tìm. $\square$

*Nhận xét (Việt Hải):* Trong $10^{2011}$ số tự nhiên liên tiếp có đúng một số chia hết cho $10^{2011}$. Các bạn có lời giải gọn: Lê Huyền Trâm, Ngô Thị Phương Anh (Vĩnh Phúc), Nguyễn Văn Phát, Cao Thanh Nam, Lưu Nhật Thông (Nghệ An),...

---

### ★ Bài T2/401
*Giả sử $p$ là số nguyên tố, $a$ và $b$ là các số tự nhiên ($a < b$) thỏa mãn điều kiện: Tổng các phân số tối giản có mẫu số $p$ nằm giữa $a$ và $b$ bằng $2011$. Tìm các số $p, a, b$.*

**Lời giải.** Tổng của $k$ số tự nhiên đầu tiên là

$$1 + 2 + \dots + k = \frac{k(k + 1)}{2}. \qquad (1)$$

Mỗi phân số tối giản có giá trị nằm giữa $a$ và $b$ với mẫu số $p$ có dạng $a + m + \dfrac{n}{p}$ với $m, n \in \mathbb{N}$, $0 \le m \le b - a - 1$; $1 \le n \le p - 1$. Số phân số tối giản thỏa mãn là $(b - a)(p - 1)$. Tổng của chúng là

$$2011 = (b - a) \cdot \frac{1 + 2 + \dots + (p - 1)}{p} + (b - a)(p - 1)a + (p - 1)\big(1 + 2 + \dots + (b - a - 1)\big). \qquad (2)$$

Áp dụng $(1)$ ta có

$$2011 = \frac{(b - a)(p - 1)}{2} + (b - a)(p - 1)a + \frac{(p - 1)(b - a - 1)(b - a)}{2} = \frac{(b - a)(p - 1)(b + a)}{2},$$

hay $(b - a)(p - 1)(b + a) = 2 \cdot 2011$ $(3)$.

Do $2011$ là số nguyên tố, $b - a$ và $b + a$ cùng tính chẵn lẻ và $b - a \le b + a$ nên

$$(3) \Leftrightarrow \begin{cases} b - a = 1 \\ b + a = 2011 \\ p - 1 = 2. \end{cases}$$

Từ đó suy ra $p = 3$; $a = 1005$; $b = 1006$. $\square$

*Nhận xét (Nguyễn Anh Dũng):* Các bạn có kết quả đúng: Nguyễn Thị Thanh Hà, Nguyễn Hiền Linh, Trương Thị Hoài Thu (Vĩnh Phúc), Phạm Quang Toàn (Nghệ An).

---

### ★ Bài T3/401
*Cho $a$ là số tự nhiên có $n$ chữ số (viết trong hệ thập phân) và $a^3$ có $m$ chữ số. Hỏi $n + m$ có thể bằng $2011$ được không?*

**Lời giải.** Giả sử tồn tại $a$ sao cho $a$ có $n$ chữ số, $a^3$ có $m$ chữ số và $n + m = 2011$. Khi đó

$$10^{n-1} \le a < 10^n, \qquad 10^{m-1} \le a^3 < 10^m.$$

Suy ra $10^{m+n-2} \le a^4 < 10^{m+n}$ hay $10^{2009} \le a^4 < 10^{2011}$.

Lại có $10^{2009} > (10^{502})^4$ và $10^{2011} < (10^{503})^4$, suy ra $10^{502} < a < 10^{503}$. Do đó $a$ có $503$ chữ số ($n = 503$), suy ra $m = 1508$.

Chẳng hạn chọn $a = 3\underbrace{0\dots 0}_{502 \text{ chữ số } 0}$ thì $a^3 = 27\underbrace{0\dots 0}_{1506 \text{ chữ số } 0}$, có $n = 503$, $m = 1508$ nên $n + m = 2011$.

Vậy tồn tại những số tự nhiên $a$ thỏa mãn điều kiện bài toán. $\square$

*Nhận xét (Phạm Thị Bạch Ngọc):* Cần chỉ ra ví dụ cụ thể thay vì chỉ chặn số chữ số. Bạn Phạm Lan Hương (Vĩnh Phúc) còn tổng quát thành bài toán $a$ có $n$ chữ số giống nhau. Các bạn khác có lời giải tốt: Phạm Thị Khánh Linh (Vĩnh Phúc), Nguyễn Nhật Minh (Hà Nội), Lương Thế Sơn (Hải Phòng), Lê Hồng Đức (Nghệ An), Hồ Đức Khánh (Quảng Bình),...

---

### ★ Bài T4/401
*Giải phương trình $x + y + z + \sqrt{xyz} = 2\left(\sqrt{xy} + \sqrt{yz} + \sqrt{zx} - 2\right)$.*

**Lời giải.** ĐK: $x \ge 0, y \ge 0, z \ge 0$. Theo nguyên tắc Dirichlet, tồn tại ít nhất hai trong ba số $\sqrt{x}, \sqrt{y}, \sqrt{z}$ cùng $\ge 2$ hoặc cùng $\le 2$. Giả sử là $\sqrt{x}$ và $\sqrt{y}$, khi đó $(\sqrt{x} - 2)(\sqrt{y} - 2) \ge 0$.

PT đã cho tương đương với

$$(\sqrt{x} - \sqrt{y})^2 + (\sqrt{z} - 2)^2 + \sqrt{z}(\sqrt{x} - 2)(\sqrt{y} - 2) = 0. \qquad (1)$$

Vì mỗi số hạng ở vế trái đều không âm nên

$$\begin{cases} \sqrt{x} = \sqrt{y} \\ \sqrt{z} - 2 = 0 \\ \sqrt{z}(\sqrt{x} - 2)(\sqrt{y} - 2) = 0 \end{cases} \Leftrightarrow \sqrt{x} = \sqrt{y} = \sqrt{z} = 2 \Leftrightarrow x = y = z = 4.$$

Vậy PT có nghiệm duy nhất $(x; y; z) = (4; 4; 4)$. $\square$

*Nhận xét (Trần Hữu Nam):* Có thể giải cách khác bằng cách viết PT thành $(\sqrt{x} - 2)^2 + (\sqrt{y} - 2)^2 + (\sqrt{z} - 2)^2 + (\sqrt{x} - 2)(\sqrt{y} - 2)(\sqrt{z} - 2) = 0$, đặt $a = \sqrt{x} - 2, b = \sqrt{y} - 2, c = \sqrt{z} - 2 \ge -2$ đưa về $a^2 + b^2 + c^2 + abc = 0$ và xét 3 trường hợp $abc > 0$, $abc < 0$ (nếu $a < 0, bc > 0$ thì $a^2 + b^2 + c^2 + abc \ge a^2 + (b - c)^2 > 0$), $abc = 0 \Rightarrow a = b = c = 0$. Các bạn có lời giải tốt: Phạm Lan Hương (Vĩnh Phúc), Lương Thế Sơn (Hải Phòng), Trần Bảo Trung, Đậu Hồng Quân, Nguyễn Tất Khánh (Nghệ An).

---

### ★ Bài T5/401
*Cho hình bình hành $ABCD$. Tia phân giác góc $BAD$ cắt các đường thẳng $BC, DC$ lần lượt tại $M, N$. Gọi $E$ là giao điểm thứ hai của các đường tròn ngoại tiếp tam giác $BCD$ và $CMN$. Tính số đo góc $AEC$.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/405/figures/11-hinh-t5.svg' | relative_url }}" alt="Hình vẽ Bài T5/401">
  <figcaption>Hình vẽ Bài T5/401</figcaption>
</figure>

Gọi $I, K$ lần lượt là tâm các đường tròn ngoại tiếp các tam giác $CMN$ và $BCD$. Dễ thấy $\widehat{A_1} = \widehat{M_1} = \widehat{A_2}$ nên $\triangle ABM$ cân tại $B$, suy ra $AB = BM$ hay $BM = DC$. Mà $\widehat{M_2} = \widehat{N_1} = \widehat{A_1}$ nên $\triangle CMN$ cân tại $C$, suy ra $CM = CN$.

Mặt khác $IM = IN$ nên $CI$ là đường trung trực của $MN$, suy ra $CI$ là phân giác góc $MCN$, tức $\widehat{ICM} = \widehat{ICN}$. Vì $IC = IM$ nên $\widehat{ICM} = \widehat{IMC}$, do đó $\widehat{IMC} = \widehat{ICN}$, suy ra $\widehat{BMI} = \widehat{DCI}$ (cùng bù với hai góc bằng nhau). Từ đó $\triangle BMI = \triangle DCI$ (c.g.c) $\Rightarrow IB = ID$.

Vì đường tròn $(K)$ đi qua $B, D$ nên $KB = KD$, suy ra $IK$ là đường trung trực của $BD$, nên $IK \perp BD$ $(1)$. Lại có $CE$ là dây cung chung của $(I)$ và $(K)$ nên $CE \perp IK$ $(2)$.

Từ $(1), (2)$ suy ra $BD \parallel CE$, do đó $BDCE$ là hình thang cân, nên $BC = DE, BE = CD$. Vì $ABCD$ là hình bình hành nên $BC = AD, CD = AB$, suy ra $DA = DE, BA = BE$. Vậy $DB$ là đường trung trực của $AE$, tức $BD \perp AE$. Vì $BD \parallel CE$ nên $AE \perp CE$. Vậy $\widehat{AEC} = 90^\circ$. $\square$

*Nhận xét (Nguyễn Xuân Bình):* Một số bạn nhận xét thêm điểm $I$ thuộc đường tròn $(K)$ do $\widehat{MBI} = \widehat{CDI}$. Các bạn có lời giải tốt: Lê Bích Ngọc (Bắc Ninh), Hà Hoàng Anh, Nguyễn Bình Nguyên (Thái Bình), Trần Bảo Trung, Lê Hồng Đức (Nghệ An), Lê Thế Hải Âu (Quảng Nam), Lệnh Hồ Xung (Đồng Nai), Bùi Trần Hải Đăng (Đồng Tháp),...

---

### ★ Bài T6/401
*Tìm giá trị nhỏ nhất của*

$$A = \frac{2}{|a - b|} + \frac{2}{|b - c|} + \frac{2}{|c - a|} + \frac{5}{\sqrt{ab + bc + ca}}$$

*trong đó $a, b, c$ là các số thực thỏa mãn $a + b + c = 1$ và $ab + bc + ca > 0$.*

**Lời giải.** Không giảm tính tổng quát giả sử $a > b > c$. Khi đó

$$A = \frac{2}{a - b} + \frac{2}{b - c} + \frac{2}{a - c} + \frac{5}{\sqrt{ab + bc + ca}}.$$

Sử dụng BĐT $\dfrac{1}{m} + \dfrac{1}{n} \ge \dfrac{4}{m + n} \ge \dfrac{2\sqrt{2}}{\sqrt{m^2 + n^2}}$ ($m, n > 0$, đẳng thức khi $m = n$), ta có

$$A = 2\left(\frac{1}{a - b} + \frac{1}{b - c}\right) + \frac{2}{a - c} + \frac{5}{\sqrt{ab + bc + ca}} \ge \frac{10}{a - c} + \frac{10}{2\sqrt{ab + bc + ca}}$$

$$\ge \frac{20\sqrt{2}}{\sqrt{(a - c)^2 + 4(ab + bc + ca)}} = \frac{20\sqrt{2}}{\sqrt{(a + c)(a + c + 4b)}} = \frac{20\sqrt{2}}{\sqrt{(1 - b)(1 + 3b)}}. \qquad (1)$$

Lại có $3(1 - b)(1 + 3b) \le \dfrac{(3 - 3b + 1 + 3b)^2}{4} = 4 \Rightarrow \sqrt{(1 - b)(1 + 3b)} \le \dfrac{2\sqrt{3}}{3}$.

Kết hợp với $(1)$ suy ra $A \ge 10\sqrt{6}$. Đẳng thức xảy ra khi và chỉ khi $a - b = b - c$, $3 - 3b = 1 + 3b$ và $a + b + c = 1 \Leftrightarrow a = \dfrac{2 + \sqrt{6}}{6}, b = \dfrac{1}{3}, c = \dfrac{2 - \sqrt{6}}{6}$ hoặc các hoán vị. $\square$

*Nhận xét (Nguyễn Thanh Hồng):* Các bạn có lời giải tốt: Phan Xuân Trường (Vĩnh Phúc), Lê Văn Huy (Thanh Hoá), Nguyễn Văn Hoàng, Hoàng Viết Ánh (Nghệ An), Nguyễn Anh Quốc (Quảng Trị), Lương Khánh Lộc (Quảng Ngãi), Huỳnh Văn Thống (Phú Yên), Trương Hữu Vạn Lộc (Kiên Giang).

---

### ★ Bài T7/401
*Giải hệ phương trình*

$$\begin{cases} 4 + 9 \cdot 3^{x^2 - 2y} = (4 + 9^{x^2 - 2y}) \cdot 7^{2y - x^2 + 2} & (1) \\ 4^x + 4 = 4x + 4\sqrt{2y - 2x + 4} & (2) \end{cases}$$

**Lời giải.** Điều kiện $y - x + 2 \ge 0$. Đặt $t = x^2 - 2y$. Phương trình $(1)$ tương đương:

$$4 + 3^{t + 2} = (4 + 9^t) \cdot 7^{2 - t} \Leftrightarrow \frac{4 + 3^{t + 2}}{7^{t + 2}} = \frac{4 + 3^{2t}}{7^{2t}} \Leftrightarrow f(t + 2) = f(2t),$$

trong đó $f(x) = \dfrac{4 + 3^x}{7^x} = 4\left(\dfrac{1}{7}\right)^x + \left(\dfrac{3}{7}\right)^x$ là hàm số giảm trên $\mathbb{R}$.

Do đó $t + 2 = 2t \Leftrightarrow t = 2$, tức $2y = x^2 - 2$. Thay vào $(2)$:

$$4^x + 4 = 4x + 4\sqrt{x^2 - 2 - 2x + 4} \Leftrightarrow 4^{x - 1} = x - 1 + \sqrt{(x - 1)^2 + 1}.$$

Đặt $s = x - 1$, ta có $4^s = s + \sqrt{s^2 + 1} \Leftrightarrow 4^{-s} = -s + \sqrt{s^2 + 1}$ $(3)$, suy ra $4^s - 4^{-s} = 2s$.

Xét $g(s) = 4^s - 4^{-s} - 2s$ có $g'(s) = \ln 4 \cdot (4^s + 4^{-s}) - 2 > 0 \; (\forall s \in \mathbb{R})$ (do $4^s + 4^{-s} \ge 2$). Vậy $g(s)$ đồng biến và $g(0) = 0$ nên $s = 0$ là nghiệm duy nhất, tức $x = 1$.

Vậy nghiệm duy nhất của hệ là $(x; y) = \left(1; -\dfrac{1}{2}\right)$. $\square$

*Nhận xét (Nguyễn Minh Đức):* Các bạn có lời giải tốt: Trần Ngọc Tiến (Hưng Yên), Nguyễn Quang Trọng, Phan Thị Mai (Thái Bình), Lê Thị Ngọc (Thanh Hoá), Nguyễn Văn Hoàng, Lê Thị Thảo (Nghệ An), Đinh Thị Kim Thoa (Đăk Lăk), Phạm Văn Minh (Đồng Nai), Nguyễn Danh Nhân (Bình Định), Huỳnh Văn Thống (Phú Yên).

---

### ★ Bài T8/401
*Cho hình vuông $ABCD$ cạnh $4a$. $M, N$ lần lượt là hai điểm nào đó trên các mặt cầu $S(D; a)$, $S'(C; 2a)$. Tìm giá trị nhỏ nhất của biểu thức $MA + 2NB + 4MN$.*

**Lời giải.** *(Theo bạn Võ Văn Huy, 12A1, THPT Lê Hồng Phong, Tây Hòa, Phú Yên).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/405/figures/11-hinh-t8.svg' | relative_url }}" alt="Hình vẽ Bài T8/401">
  <figcaption>Hình vẽ Bài T8/401</figcaption>
</figure>

Trên đoạn $AD, BC$ lần lượt lấy các điểm $E, F$ sao cho $DE = \dfrac{1}{4}a$, $CF = a$. Ta có $\dfrac{MD}{DE} = \dfrac{AD}{DM} = 4$, suy ra $\triangle MDE \backsim \triangle ADM$ (c.g.c) $\Rightarrow MA = 4ME$. Tương tự $\triangle NCF \backsim \triangle BCN$ (c.g.c) với tỉ số $\dfrac{NB}{NF} = \dfrac{CN}{CF} = 2 \Rightarrow NB = 2NF$.

Từ đó

$$MA + 2NB + 4MN = 4(ME + MN + NF) \ge 4EF = a\sqrt{265}.$$

Đẳng thức xảy ra khi $M, N$ lần lượt là giao điểm của đoạn thẳng $EF$ với $S(D; a)$ và $S'(C; 2a)$.

Vậy GTNN của $MA + 2NB + 4MN$ là $a\sqrt{265}$. $\square$

*Nhận xét (Phan Thị Minh Nguyệt):* Tuyên dương bạn Võ Văn Huy là bạn duy nhất giải đúng và trình bày sáng sủa; cũng có thể tìm $E, F$ theo phương pháp vectơ và hàng điểm điều hòa.

---

### ★ Bài T9/401
*Cho tam giác nhọn $ABC$ với $AB \ne AC$. Từ điểm $P$ nằm trong tam giác sao cho $\widehat{PBA} = \widehat{PCA}$, ta hạ các đường vuông góc $PM$ và $PN$ thứ tự xuống các cạnh $AB$ và $AC$. Gọi $O$ là trung điểm của $BC$. Phân giác các góc $BAC$ và $MON$ cắt nhau tại $R$. Chứng minh rằng các đường tròn ngoại tiếp hai tam giác $BMR$ và $CNR$ có một điểm chung nằm trên đoạn $BC$.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/405/figures/11-hinh-t9.svg' | relative_url }}" alt="Hình vẽ Bài T9/401">
  <figcaption>Hình vẽ Bài T9/401</figcaption>
</figure>

Gọi $D$ và $E$ thứ tự là trung điểm của $PB$ và $PC$. Khi đó $MD = OE = \dfrac{1}{2}PB$; $NE = OD = \dfrac{1}{2}PC$.

Lại có $\widehat{ODM} = 2\widehat{PBA} + \widehat{ODP} = 2\widehat{PCA} + \widehat{OEP} = \widehat{OEN}$. Từ đó $\triangle ODM = \triangle OEN$ (c.g.c), suy ra $OM = ON$, dẫn đến $RM = RN$.

Gọi $R'$ là điểm chính giữa cung $\widehat{MN}$ không chứa $A$ của đường tròn ngoại tiếp $\triangle AMN$. Khi đó $R'M = R'N$ và $\widehat{R'AM} = \widehat{R'AN}$, suy ra $R \equiv R'$. Do đó năm điểm $A, M, P, R, N$ cùng nằm trên đường tròn đường kính $AP$.

Gọi $Q$ là giao điểm của đường tròn ngoại tiếp $\triangle BMR$ với cạnh $BC$. Ta có

$$\widehat{QRN} = 360^\circ - \widehat{MRN} - \widehat{MRQ} = 360^\circ - (180^\circ - \widehat{BAC}) - (180^\circ - \widehat{ABC}) = 180^\circ - \widehat{ACB}.$$

Suy ra tứ giác $CNRQ$ nội tiếp. Ta có đpcm. $\square$

*Nhận xét (Hồ Quang Vinh):* Cũng có thể dùng định lí Miquel cho ba đường tròn $(AMN), (BMR), (CNR)$. Các bạn có lời giải đúng và gọn: Phan Đức Minh (Hải Phòng), Đinh Anh Hoàng (Phú Thọ), Nguyễn Viết An (Hải Dương), Trịnh Thị Việt Hà, Đỗ Thị Thu Hiền (Nam Định), Phạm Viết Quyền, Trần Bảo Trung, Đậu Hồng Quân, Nguyễn Văn Hoàng (Nghệ An), Lê Trần Nhạc Long (Đà Nẵng), Nguyễn Danh Nhân (Bình Định), Võ Văn Huy (Phú Yên), Lê Thị Minh Thảo (Bến Tre).

---

### ★ Bài T10/401
*Cho $a$ là số thực dương tùy ý. Xét dãy số $(x_n)$ ($n = 1, 2, \dots$) xác định bởi*

$$x_1 = a, \qquad x_{n+1} = \frac{x_n\sqrt{2 + \sqrt{2 + \dots + \sqrt{2}}}}{x_n + 1} \quad (\text{ở tử có } n \text{ số } 2).$$

*Chứng minh rằng dãy số $(x_n)$ có giới hạn hữu hạn và tính giới hạn đó.*

**Lời giải.** *(Theo bạn Nguyễn Anh Quang, 11T1, THPT chuyên ĐHSP Hà Nội).*

Đặt $y_n = \sqrt{2 + \sqrt{2 + \dots + \sqrt{2}}}$ (có $n$ số $2$). Bằng quy nạp dễ chứng minh $y_n = 2\cos\dfrac{\pi}{2^{n+1}}$. Thành thử

$$x_{n+1} = \frac{2x_n\cos\dfrac{\pi}{2^{n+1}}}{x_n + 1}. \qquad (1)$$

Đặt $a_n = \dfrac{1}{x_n}$, khi đó $(1) \Leftrightarrow a_{n+1} = \dfrac{a_n}{2\cos\dfrac{\pi}{2^{n+1}}} + \dfrac{1}{2\cos\dfrac{\pi}{2^{n+1}}}$ $(2)$.

Lại đặt $b_n = \dfrac{4a_n}{\sin\dfrac{\pi}{2^n}}$, thì $(2)$ trở thành

$$\frac{\sin\dfrac{\pi}{2^{n+1}} \cdot b_{n+1}}{4} = \frac{\sin\dfrac{\pi}{2^{n+1}} \cdot b_n}{4} + \frac{1}{2\cos\dfrac{\pi}{2^{n+1}}} \Leftrightarrow b_{n+1} = b_n + \frac{4}{\sin\dfrac{\pi}{2^n}}. \qquad (3)$$

Chú ý rằng $\cot\dfrac{\pi}{2^{n+1}} - \cot\dfrac{\pi}{2^n} = \dfrac{1}{\sin\dfrac{\pi}{2^n}}$, nên từ $(3)$ suy ra

$$b_{n+1} - 4\cot\frac{\pi}{2^{n+1}} = b_n - 4\cot\frac{\pi}{2^n} = \dots = b_1 - 4\cot\frac{\pi}{2} = b_1.$$

Từ đó $b_n = b_1 + 4\cot\dfrac{\pi}{2^n}$. Thành thử

$$a_n = \frac{\sin\dfrac{\pi}{2^n}}{4} \cdot b_n = \frac{b_1}{4}\sin\frac{\pi}{2^n} + \cos\frac{\pi}{2^n}.$$

Vậy $\lim a_n = 1$, suy ra $\lim x_n = \dfrac{1}{\lim a_n} = 1$. $\square$

*Nhận xét (Đặng Hùng Thắng):* Chỉ duy nhất bạn Nguyễn Anh Quang có lời giải đúng không dùng kiến thức đại học.

---

### ★ Bài T11/401
*Tìm tất cả các hàm số $f: \mathbb{R} \to \mathbb{R}$ thỏa mãn*

$$f(x + f(y)) = f^4(y) + 4x^3f(y) + 6x^2f^2(y) + 4xf^3(y) + f(-x), \quad \forall x, y \in \mathbb{R}.$$

**Lời giải.** Viết lại điều kiện dưới dạng

$$f(x + f(y)) - f(-x) = (x + f(y))^4 - x^4, \quad \forall x, y \in \mathbb{R}. \qquad (1)$$

Nếu $f(x) \equiv a$ thì từ $(1)$ thu được $a = 0$, và $f(x) \equiv 0$ thỏa mãn.

Xét trường hợp $f(x) \not\equiv 0$, tồn tại $x_0$ để $f(x_0) \ne 0$. Thế $y = x_0$ vào $(1)$:

$$f(x + f(x_0)) - f(-x) = (x + f(x_0))^4 - x^4, \quad \forall x \in \mathbb{R}. \qquad (2)$$

Vế phải là đa thức bậc ba theo $x$ nên có tập giá trị là $\mathbb{R}$. Do đó với mọi $x \in \mathbb{R}$ tồn tại $u, v \in \mathbb{R}$ sao cho $f(u) - f(v) = x$.

Thay $x = 0$ vào $(1)$, đặt $a = f(0)$, ta được $f(f(y)) = (f(y))^4 + a, \; \forall y \in \mathbb{R}$ $(3)$.

Tiếp tục thay $x$ bởi $-f(x)$ vào $(1)$:

$$f(f(y) - f(x)) - f(f(x)) = (f(y) - f(x))^4 - (f(x))^4, \quad \forall x, y \in \mathbb{R}. \qquad (4)$$

Từ $(3)$ và $(4)$ suy ra $f(f(y) - f(x)) = (f(y) - f(x))^4 + a, \; \forall x, y \in \mathbb{R}$. Suy ra với mọi $x \in \mathbb{R}$:

$$f(x) = f(f(u) - f(v)) = (f(u) - f(v))^4 + a = x^4 + a.$$

Thử lại thấy thỏa mãn. *Kết luận:* $f(x) \equiv 0$ và $f(x) = x^4 + a$ ($a \in \mathbb{R}$). $\square$

*Nhận xét (Nguyễn Văn Mậu):* Các bạn có lời giải đúng: Nguyễn Viết An, Mạc Lưu Phong, Trần Quang Thanh (Hải Dương), Nguyễn Anh Thắng (Thanh Hóa), Lương Khánh Lộc (Quảng Ngãi), Huỳnh Văn Thống, Võ Văn Huy (Phú Yên).

---

### ★ Bài T12/401
*Cho tam giác đều $ABC$ với bán kính đường tròn ngoại tiếp $R$ và $P$ là điểm nằm trong tam giác đó. Chứng minh rằng $PA \cdot PB \cdot PC \le \dfrac{9}{8}R^3$.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/405/figures/11-hinh-t12.svg' | relative_url }}" alt="Hình vẽ Bài T12/401">
  <figcaption>Hình vẽ Bài T12/401</figcaption>
</figure>

Không mất tính tổng quát giả sử tam giác đều $ABC$ có cạnh bằng $1$, khi đó $R = \dfrac{\sqrt{3}}{3}$. Gọi $O$ là tâm đường tròn ngoại tiếp $\triangle ABC$ và $M, N$ là trung điểm $AB, AC$. Gọi $\Omega$ là phần hình tròn tâm $A$ bán kính $AO$ vẽ trong $\triangle ABC$. Dễ thấy $M, N \in \Omega$.

Giả sử $P \in \Omega$. Ta có $PA \le OA = \dfrac{1}{\sqrt{3}}$. Đặt $PA = m \in \left[0; \dfrac{1}{\sqrt{3}}\right]$, $\widehat{PAB} = \alpha \in \left[0; \dfrac{\pi}{3}\right]$, $\widehat{PAC} = \dfrac{\pi}{3} - \alpha$. Áp dụng định lí côsin trong $\triangle PAB$ và $\triangle PAC$:

$$PB^2 = 1 + m^2 - 2m\cos\alpha; \qquad PC^2 = 1 + m^2 - 2m\cos\!\left(\frac{\pi}{3} - \alpha\right).$$

Suy ra

$$PB^2 \cdot PC^2 = 4m^2\cos^2\!\left(\frac{\pi}{6} - \alpha\right) - 2\sqrt{3}\,m(1 + m^2)\cos\!\left(\frac{\pi}{6} - \alpha\right) + m^4 + m^2 + 1.$$

Đặt $x = \cos\!\left(\dfrac{\pi}{6} - \alpha\right) \in \left[\dfrac{\sqrt{3}}{2}; 1\right]$ và xét hàm bậc hai $f(x) = 4m^2x^2 - 2\sqrt{3}\,m(1 + m^2)x + m^4 + m^2 + 1$. Ta có

$$f\!\left(\frac{\sqrt{3}}{2}\right) - f(1) = (2\sqrt{3} - 3)m^3 - m^2 + (2\sqrt{3} - 3)m \ge 0, \quad \forall m \in \left[0; \frac{1}{\sqrt{3}}\right].$$

Suy ra $\max\limits_{x \in [\frac{\sqrt{3}}{2}; 1]} f(x) = f\!\left(\dfrac{\sqrt{3}}{2}\right) = m^4 - 3m^3 + 4m^2 - 3m + 1 = (1 - m)^2(m^2 - m + 1)$, đạt được khi $\alpha = 0$ hoặc $\alpha = \dfrac{\pi}{3}$.

Vậy khi $P \in \Omega$:

$$PA^2 \cdot PB^2 \cdot PC^2 \le m^2(1 - m)^2(m^2 - m + 1) = \big(m(1 - m)\big)^2\big(1 - m(1 - m)\big).$$

Hàm bậc ba $g(x) = x^2(1 - x)$ trên $\left[0; \dfrac{1}{4}\right]$ đạt GTLN tại $x = \dfrac{1}{4}$, tương ứng $m = \dfrac{1}{2}$, cho $PA \cdot PB \cdot PC \le \dfrac{\sqrt{3}}{8} = \dfrac{9}{8}R^3$. Đẳng thức xảy ra khi và chỉ khi $P$ là trung điểm một cạnh của $\triangle ABC$. $\square$

*Nhận xét (Nguyễn Minh Hà):* Các bạn có lời giải tương đối tốt: Trương Gia Khang (Bắc Ninh), Lương Hữu Bằng (Hà Nội), Phùng Mạnh Linh, Trần Thị Hồng Nhung (Nam Định), Nguyễn Chí Linh (Hà Nam), Lê Quang Lâm (Thanh Hoá), Nguyễn Duy Tùng, Trần Bảo Trung (Nghệ An), Vũ Huy Quân (TP.HCM), Lệnh Hồ Xung (Đồng Nai).

---

### ★ Bài L1/401
*Trong không gian có điện trường đều $\vec{E}$ nằm ngang và trọng trường với gia tốc $\vec{g}$. Một quả cầu kim loại khối lượng $m$, mang điện tích $q$ ($q > 0$) được ném lên với vận tốc ban đầu $\vec{v}_0$ (hình vẽ). Hãy tìm góc ném $\alpha$ để vận tốc của quả cầu luôn tăng. Bỏ qua sức cản không khí.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/405/figures/11-hinh-l1.svg' | relative_url }}" alt="Hình vẽ Bài L1/401">
  <figcaption>Hình vẽ Bài L1/401</figcaption>
</figure>

**Lời giải.** Theo phương $Ox$ quả cầu chịu lực điện $\vec{F} = q\vec{E}$, theo phương $Oy$ chịu trọng lực $\vec{P}$. Ở thời điểm $t$:

$$v_x = v_0\cos\alpha + \frac{qE}{m}t, \qquad v_y = v_0\sin\alpha - gt.$$

Vận tốc của quả cầu tại thời điểm $t$:

$$v = \sqrt{v_x^2 + v_y^2} = \sqrt{\left(\frac{q^2E^2}{m^2} + g^2\right)t^2 + 2v_0\left(\frac{qE}{m}\cos\alpha - g\sin\alpha\right)t + v_0^2}.$$

Điều kiện để độ lớn vận tốc luôn tăng là $\dfrac{\mathrm{d}v}{\mathrm{d}t} \ge 0$ với mọi $t \ge 0$, tương đương

$$\left(\frac{q^2E^2}{m^2} + g^2\right)t + v_0\left(\frac{qE}{m}\cos\alpha - g\sin\alpha\right) \ge 0, \quad \forall t \ge 0 \Leftrightarrow \frac{qE}{m}\cos\alpha - g\sin\alpha \ge 0 \Leftrightarrow \tan\alpha \le \frac{qE}{mg}.$$

Vậy $0 \le \alpha \le \alpha_0$ với $\tan\alpha_0 = \dfrac{qE}{mg}$. $\square$

*Nhận xét (Nguyễn Xuân Quang):* Các bạn có lời giải đúng: Lê Văn Mạnh (Bắc Ninh), Phạm Thị Yến Nhi, Vũ Toàn Thắng (Hải Dương), Đinh Ngọc Hải (Hà Nam), Phạm Quốc Lâm, Lê Quang Trung (Nam Định), Phan Thị Mai (Thái Bình), Bùi Thị Thúy, Mai Văn Tùng (Thanh Hóa), Nguyễn Thanh Sơn, Nguyễn Văn Hoàng (Nghệ An), Nguyễn Viết Hùng (Hà Tĩnh).

---

### ★ Bài L2/401
*Cho đoạn mạch $RLC$ mắc nối tiếp như hình vẽ. Biết $R = 40\Omega$, ống dây có điện trở thuần $r = 10\Omega$ và hệ số tự cảm $L = \dfrac{1}{2\pi}\text{ H}$, $u_{AB} = 50\sqrt{2}\cos(100\pi t)\text{ V}$. Tụ điện có điện dung thay đổi được.*
*a) Tìm giá trị cực tiểu có thể đạt được của $U_{AM}$ khi điện dung $C$ thay đổi.*
*b) Vẽ dạng đồ thị biểu diễn sự phụ thuộc của $U_{AM}$ theo $Z_C$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/405/figures/11-hinh-l2-mach.svg' | relative_url }}" alt="Sơ đồ mạch điện Bài L2/401">
  <figcaption>Sơ đồ mạch điện Bài L2/401</figcaption>
</figure>

**Lời giải.** a) Ta có $I = \dfrac{U}{\sqrt{(r + R)^2 + (Z_L - Z_C)^2}}$, $Z_{AM} = \sqrt{r^2 + (Z_L - Z_C)^2}$, suy ra

$$U_{AM} = \frac{U\sqrt{r^2 + (Z_L - Z_C)^2}}{\sqrt{(r + R)^2 + (Z_L - Z_C)^2}} = \frac{U}{\sqrt{1 + \dfrac{R^2 + 2Rr}{r^2 + (Z_L - Z_C)^2}}}.$$

Dễ thấy $U_{AM}$ cực tiểu khi $Z_L = Z_C = L\omega = \dfrac{1}{2\pi} \cdot 100\pi = 50\,\Omega$, và

$$U_{AM\min} = \frac{U \cdot r}{r + R} = \frac{50 \cdot 10}{40 + 10} = 10\text{ (V)}.$$

b) Khi $Z_C \to 0$ thì $U_{AM} \to 20\sqrt{2}\text{ V}$ (lưu ý: giá trị chính xác tại $Z_C = 0$ là $50\sqrt{\frac{2600}{5000}} = 10\sqrt{13}\text{ V} \approx 36{,}06\text{ V}$; tạp chí in $20\sqrt{2}\text{ V}$). Khi $Z_C \to +\infty$ thì $U_{AM} \to 50\text{ V}$. Đồ thị biểu diễn $U_{AM}$ theo $Z_C$ như hình vẽ. $\square$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/405/figures/11-hinh-l2-dothi.svg' | relative_url }}" alt="Đồ thị U_AM theo Z_C Bài L2/401">
  <figcaption>Đồ thị biểu diễn $U_{AM}$ theo $Z_C$</figcaption>
</figure>

*Nhận xét (Nguyễn Văn Thuận):* Các bạn có lời giải tốt: Ngô Thượng Thủy (Thái Nguyên), Đào Thị Thùy Trang, Lê Văn Mạnh (Bắc Ninh), Bùi Văn Tuấn (Hà Nội), Trần Quốc Đạt, Vũ Bảo Chung (Nam Định), Hoàng Tuấn Anh (Ninh Bình), Phan Thị Mai (Thái Bình), Trương Lê Văn (Nghệ An), Nguyễn Đức Lâm (Quảng Trị), Hoàng Nguyễn Nhật Anh (TP.HCM).

---

### Đính chính cho mục Đề ra kì này

1. Bài **T4/403** bổ sung thêm giả thiết $x, y, z \in \left[0; \dfrac{1}{2}\right]$.
2. Bài **T9/404** điều kiện về đẳng thức sửa thành

$$\frac{x^2 - x + 1}{x + \sqrt{x - 1}} + \frac{2y^2 - 2y + 4}{y + \sqrt{y - 2}} + \frac{3z^2 - 3z + 9}{z + \sqrt{z - 3}} = 12.$$

Thành thật xin lỗi bạn đọc. — *THTT*
