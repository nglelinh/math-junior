---
layout: thtt_article
title: "Giải bài kì trước (Các bài của số 325 và Cuộc thi kỉ niệm 40 năm THTT)"
slug: "10-giai-bai-ky-truoc-325"
section: "Giải bài kì trước"
author: "Nhiều tác giả"
issue: 329
month: "11"
year: 2004
magazine_pages: "14–22"
pages: "14–22"
lang: vi
permalink: /thtt/329/10-giai-bai-ky-truoc-325/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/329/photos/banner-giai-bai-ky-truoc.webp' | relative_url }}" alt="Chuyên mục Giải bài kì trước">
</figure>

## Các bài của số 325

### Bài T1/325 (Lớp 6)

*Chứng tỏ rằng tổng*

$$A = \frac{2004}{2003^2 + 1} + \frac{2004}{2003^2 + 2} + \dots + \frac{2004}{2003^2 + n} + \dots + \frac{2004}{2003^2 + 2003} \quad (2003 \text{ số hạng})$$

*không phải là số nguyên dương.*

**Lời giải.** Trước hết ta giải bài toán tổng quát: *"Chứng minh rằng tổng ($n$ số hạng, $n > 1$)*

$$A = \frac{n + 1}{n^2 + 1} + \frac{n + 1}{n^2 + 2} + \dots + \frac{n + 1}{n^2 + n}$$

*không phải là số nguyên dương."*

Ta có

$$A < \frac{n + 1}{n^2} + \frac{n + 1}{n^2} + \dots + \frac{n + 1}{n^2} \quad (n \text{ số hạng}) = \frac{n + 1}{n^2} \cdot n = 1 + \frac{1}{n} < 2.$$

Mặt khác

$$A > \frac{n + 1}{n^2 + n} + \frac{n + 1}{n^2 + n} + \dots + \frac{n + 1}{n^2 + n} \quad (n \text{ số hạng}) = \frac{n + 1}{n^2 + n} \cdot n = 1.$$

Do đó $1 < A < 2$. Vậy $A$ không phải là số nguyên dương. Với $n = 2003$ thì ta có bài toán đã cho.

*Nhận xét:* Đây là bài toán dễ nên hầu hết các bạn đều giải đúng. *(Bình luận: TRẦN HỮU NAM)*

### Bài T2/325 (Lớp 7)

*Cho hình chữ nhật $ABCD$ với $AB = 2AD$, $M$ là trung điểm của đoạn $AB$. Trên cạnh $AB$ lấy điểm $H$ sao cho $\widehat{ADH} = 15^\circ$. Hai đường thẳng $CH$ và $DM$ cắt nhau tại $K$. Hãy so sánh độ dài các đoạn thẳng $DH$ và $DK$.*

**Lời giải.** Trên nửa mặt phẳng chứa $C$, bờ là đường thẳng $DH$, dựng tam giác đều $DHN$. Gọi $Q$ là trung điểm cạnh $DC$, ta có (hình 1):

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/329/figures/giai-t2-325-hinh-1.svg' | relative_url }}" alt="Hình 1 — Bài T2/325">
  <figcaption>Hình 1</figcaption>
</figure>

$$\begin{cases} AD = DQ = QC \\ \widehat{ADH} = \widehat{QDN} = 15^\circ \\ DH = DN \text{ ($\triangle DHN$ đều)} \end{cases} \Rightarrow \triangle ADH = \triangle QDN \text{ (c.g.c)} \Rightarrow \widehat{NQD} = \widehat{HAD} = 90^\circ \Rightarrow \widehat{NQC} = 90^\circ.$$

Suy ra $\triangle NQD = \triangle NQC$ (c.g.c) $\Rightarrow \widehat{NCQ} = \widehat{NDQ} = 15^\circ \Rightarrow \widehat{DNC} = 180^\circ - (15^\circ + 15^\circ) = 150^\circ$.

Từ đó, $\widehat{HNC} = 360^\circ - (60^\circ + 150^\circ) = 150^\circ$, suy ra $\triangle HNC = \triangle DNC$ (c.g.c) $\Rightarrow CH = CD$, tức là $\triangle CHD$ cân tại $C$, mà $\widehat{HDC} = 90^\circ - 15^\circ = 75^\circ$ nên $\widehat{DHC} = 75^\circ$ (1).

Do tam giác $ADM$ vuông cân tại $A$ nên $\widehat{ADM} = 45^\circ$, suy ra $\widehat{HDM} = 45^\circ - 15^\circ = 30^\circ$ (2).

Xét tam giác $DHK$, từ (1) và (2) suy ra $\widehat{HKD} = 75^\circ$ (3). Từ (1) và (3) suy ra $\triangle DHK$ cân tại $D$, tức là $DH = DK$.

*Nhận xét:* Đây là bài toán rất cơ bản, được giải bằng phương pháp "vẽ thêm hình phụ" và liên hệ trực tiếp với bài toán quen thuộc: *"Cho hình vuông $XYCD$. Bên trong hình vuông lấy điểm $H$ sao cho $\widehat{HXD} = \widehat{HDX} = 15^\circ$. Chứng minh $\triangle YHC$ là tam giác đều"* (hình 2). *(Bình luận: NGUYỄN XUÂN BÌNH)*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/329/figures/giai-t2-325-hinh-2.svg' | relative_url }}" alt="Hình 2 — Bài T2/325">
  <figcaption>Hình 2</figcaption>
</figure>

### Bài T3/325

*Giải hệ phương trình sau*

$$\begin{cases} x^3(2 + 3y) = 1 \\ x(y^3 - 2) = 3. \end{cases} \qquad (1)$$

**Lời giải** *(của nhiều bạn)*. Nhận xét: nếu $(x, y)$ là một nghiệm của hệ phương trình (HPT) (1) thì $x \ne 0$ và nếu đặt $z = \frac{1}{x}$ thì HPT (1) tương đương với HPT sau

$$\begin{cases} z^3 = 3y + 2 \\ y^3 = 3z + 2. \end{cases} \qquad (2)$$

Chú ý $u^3 - 3u - 2 = (u^3 - u) - (2u + 2) = (u + 1)(u(u - 1) - 2) = (u + 1)(u^2 - u - 2) = (u + 1)^2(u - 2)$.

Do đó nếu $(y, z)$ là một nghiệm của HPT (2) thỏa mãn $y = z$ thì hoặc $y = z = -1$ hoặc $y = z = 2$.

Lại nhận xét với $y \ne z$ ta có

$$(z^3 - 3y - 2) - (y^3 - 3z - 2) = (z^3 - y^3) + (3z - 3y) = (z - y)(z^2 + yz + y^2 + 3) \ne 0$$

vì $z^2 + zy + y^2 + 3 = \left(z + \frac{1}{2}y\right)^2 + \frac{3}{4}y^2 + 3 > 0$.

Như vậy HPT (2) chỉ có hai nghiệm $y = z = -1$ và $y = z = 2$. Tức là HPT (1) chỉ có hai nghiệm $x = -1, y = -1$ và $x = \frac{1}{2}, y = 2$. *(Bình luận: NGUYỄN MINH ĐỨC)*

### Bài T4/325

*Giả sử $x, y$ là các số thực dương thỏa mãn $x + y = 1$. Tìm giá trị nhỏ nhất của biểu thức*

$$A = \frac{1}{x^3 + y^3} + \frac{1}{xy}.$$

**Lời giải.** Ta có $1 = (x + y)^3 = x^3 + y^3 + 3xy(x + y) = x^3 + y^3 + 3xy$. Do đó:

$$P = \frac{1}{x^3 + y^3} + \frac{1}{xy} = \frac{x^3 + y^3 + 3xy}{x^3 + y^3} + \frac{x^3 + y^3 + 3xy}{xy} = 4 + \frac{3xy}{x^3 + y^3} + \frac{x^3 + y^3}{xy}.$$

Theo BĐT Cô-si, ta có

$$P \ge 4 + 2\sqrt{\frac{3xy}{x^3 + y^3} \cdot \frac{x^3 + y^3}{xy}} = 4 + 2\sqrt{3}.$$

Có đẳng thức $P = 4 + 2\sqrt{3}$ khi và chỉ khi

$$\begin{cases} x + y = 1 \\ x^3 + y^3 = \sqrt{3} xy \end{cases} \Leftrightarrow \begin{cases} x + y = 1 \\ (x + y)^3 - 3xy(x + y) = \sqrt{3} xy \end{cases} \Leftrightarrow \begin{cases} x + y = 1 \\ xy = \dfrac{3 - \sqrt{3}}{6}. \end{cases}$$

Vậy $x, y$ là hai nghiệm của phương trình $t^2 - t + \frac{3 - \sqrt{3}}{6} = 0$. Suy ra

$$x = \frac{1}{2}\left(1 + \sqrt{\frac{2\sqrt{3} - 3}{3}}\right),\; y = \frac{1}{2}\left(1 - \sqrt{\frac{2\sqrt{3} - 3}{3}}\right)$$

hoặc

$$x = \frac{1}{2}\left(1 - \sqrt{\frac{2\sqrt{3} - 3}{3}}\right),\; y = \frac{1}{2}\left(1 + \sqrt{\frac{2\sqrt{3} - 3}{3}}\right).$$

**Kết luận:** Giá trị nhỏ nhất của biểu thức là $4 + 2\sqrt{3}$, đạt được khi $(x, y)$ nhận một trong hai giá trị đã nêu trên. *(Bình luận: PHAN DOÃN THOẠI)*

### Bài T5/325

*Cho tứ giác lồi $ABCD$. Gọi $O$ là trung điểm của cạnh $BC$ và $E$ là điểm đối xứng của $D$ qua $O$. Một điểm $M$ di động trên cạnh $AD$, đường thẳng $EM$ cắt $OA$ tại $I$. Từ $I$ kẻ đường thẳng song song với $BC$ cắt $AB$ và $AC$ lần lượt tại $K$ và $H$. Chứng minh rằng biểu thức $\frac{AB}{AK} + \frac{AC}{AH} - \frac{AD}{AM}$ có giá trị không đổi.*

**Lời giải.** Trên $MD$ lấy $N$ là trung điểm. Nối $O$ với $N$ ta có $ON \parallel MI$. Áp dụng định lí Talét ta có:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/329/figures/giai-t5-325.svg' | relative_url }}" alt="Hình vẽ Bài T5/325">
  <figcaption>Hình vẽ Bài T5/325</figcaption>
</figure>

$$\frac{AB}{AK} = \frac{AO}{AI}; \qquad \frac{AC}{AH} = \frac{AO}{AI}; \qquad \frac{AN}{AM} = \frac{AO}{AI}.$$

Nên $\frac{AB}{AK} + \frac{AC}{AH} = \frac{2AO}{AI} = \frac{2AN}{AM}$. Từ đó

$$\frac{AB}{AK} + \frac{AC}{AH} - \frac{AD}{AM} = \frac{2AN - AN - ND}{AM} = \frac{AN - ND}{AM} = \frac{AN - NM}{AM} = \frac{AM}{AM} = 1$$

*(Biểu thức nói trong bài chỉ có ý nghĩa khi $M \ne A, M \ne D$).*

*Nhận xét:* Nhiều bạn phát hiện ra điểm $O$ có thể là tùy ý trên đoạn $BC$ (đề bài ra thừa dữ kiện). *(Bình luận: VŨ KIM THỦY)*

### Bài T6/325

*Cho $a > 1$, tìm tất cả bộ ba số thực $(x, y, z)$ sao cho $|y| \ge 1$ thỏa mãn phương trình*

$$\log_a^2(xy) + \log_a(x^3 y^3 + xyz)^2 + \frac{8 + \sqrt{4z - y^2}}{2} = 0.$$

**Lời giải.** Điều kiện: $xy > 0$, $x^3 y^3 + xyz \ne 0$, $4z - y^2 \ge 0$ hay $xy > 0$, $xy(x^2 y^2 + z) \ne 0$, $4z - y^2 \ge 0$.

Do $|y| \ge 1$ nên từ điều kiện $4z - y^2 \ge 0$ suy ra $z \ge \frac{1}{4}$ và vì vậy $xy(x^2 y^2 + z) \ne 0$ do $xy > 0$.

Suy ra $x^2 y^2 + z \ge x^2 y^2 + \frac{1}{4} \ge xy$. Từ đây suy ra

$$\begin{aligned}
\log_a^2(xy) + \log_a(x^3 y^3 + xyz)^2 + \frac{8 + \sqrt{4z - y^2}}{2} &\ge \log_a^2(xy) + \log_a(xy)^4 + \frac{8}{2} \\
&\ge \log_a^2(xy) + 4\log_a(xy) + 4 = [\log_a(xy) + 2]^2 \ge 0.
\end{aligned}$$

Dấu đẳng thức xảy ra khi và chỉ khi

$$\begin{cases} z = 1/4 \\ y = \pm 1 \\ xy = 1/2 \\ \log_a(xy) = -2 \end{cases} \Leftrightarrow \begin{cases} z = 1/4 \\ y = 1 \\ x = 1/2 \\ a = \sqrt{2} \end{cases} \quad \text{và} \quad \begin{cases} z = 1/4 \\ y = -1 \\ x = -1/2 \\ a = \sqrt{2}. \end{cases}$$

**Kết luận:** Với $a \ne \sqrt{2}$, bài toán vô nghiệm. Với $a = \sqrt{2}$, bài toán có hai nghiệm $(x, y, z) = \left(\frac{1}{2}, 1, \frac{1}{4}\right)$ và $\left(-\frac{1}{2}, -1, \frac{1}{4}\right)$. *(Bình luận: NGUYỄN VĂN MẬU)*

### Bài T7/325

*Cho các số thực $a, b, c, d$ thỏa mãn các điều kiện $a^2 + b^2 = 4$ và $c + d = 4$. Tìm giá trị lớn nhất của biểu thức $ac + bd + cd$.*

**Lời giải.**

- **Cách 1.** Trên mặt phẳng tọa độ $Oxy$ xét điểm $M(a, b)$ thỏa mãn $a^2 + b^2 = 4$ thì $M$ thuộc đường tròn $(\mathcal{C})$ tâm $O$, bán kính $R = 2$. Xét điểm $N(c, d)$ thỏa mãn $c + d = 4$ thì $N$ thuộc đường thẳng $(D)$ có phương trình $x + y = 4$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/329/figures/giai-t7-325.svg' | relative_url }}" alt="Hình vẽ Bài T7/325">
  <figcaption>Hình vẽ Bài T7/325</figcaption>
</figure>

Ta có:

$$MN = \sqrt{(c - a)^2 + (d - b)^2} = \sqrt{a^2 + b^2 + (c + d)^2 - 2ac - 2bd - 2cd} = \sqrt{20 - 2(ac + bd + cd)}.$$

Đường thẳng $(D)$ cắt $Ox, Oy$ lần lượt tại $J(4, 0)$ và $I(0, 4)$. Dựng $OB \perp IJ$, $OB$ cắt $(\mathcal{C})$ tại $A$ thì thấy $OB = 2\sqrt{2} \Rightarrow AB = 2\sqrt{2} - 2$. Do $MN \ge AB$ với mọi $M \in (\mathcal{C}), N \in (D)$ nên

$$\sqrt{20 - 2(ac + bd + cd)} \ge 2\sqrt{2} - 2 \Rightarrow ac + bd + cd \le 4 + 4\sqrt{2}.$$

Đẳng thức xảy ra khi $M \equiv A$ và $N \equiv B$ hay $(a, b) = (\sqrt{2}, \sqrt{2})$; $(c, d) = (2, 2)$.

Vậy giá trị lớn nhất của biểu thức $ac + bd + cd$ là $4 + 4\sqrt{2}$ khi $a = b = \sqrt{2}$ và $c = d = 2$.

- **Cách 2** *(của bạn Bùi Hữu Đức, 11A1, THPT chuyên Vĩnh Phúc)*. Đặt $P = ac + bd + cd$, ta có

$$ac \le \frac{1}{2}\left(\sqrt{2} a^2 + \frac{c^2}{\sqrt{2}}\right); \qquad bd \le \frac{1}{2}\left(\sqrt{2} b^2 + \frac{d^2}{\sqrt{2}}\right).$$

Suy ra

$$P \le \frac{1}{\sqrt{2}}(a^2 + b^2) + \frac{c^2 + d^2}{2\sqrt{2}} + cd = 2\sqrt{2} + \frac{(c + d)^2}{2\sqrt{2}} + cd\left(1 - \frac{1}{\sqrt{2}}\right) \le (2\sqrt{2} + 4\sqrt{2}) + \frac{(c + d)^2}{4}\left(1 - \frac{1}{\sqrt{2}}\right) = 4 + 4\sqrt{2}.$$

Đẳng thức xảy ra khi $c = a\sqrt{2}, d = b\sqrt{2}, c = d$ nên $a = b = \sqrt{2}; c = d = 2$. Do đó $P_{\max} = 4 + 4\sqrt{2}$ đạt được khi $(a, b, c, d) = (\sqrt{2}, \sqrt{2}, 2, 2)$. *(Bình luận: HỒ QUANG VINH)*

### Bài T8/325

*Giả sử các đường tròn $\mathcal{C}_1, \mathcal{C}_2, \mathcal{C}_3$ cùng tiếp xúc trong với đường tròn $\mathcal{C}$ lần lượt tại $A_1, A_2, A_3$ và đôi một tiếp xúc ngoài với nhau. $B_1, B_2, B_3$ là tiếp điểm của $\mathcal{C}_2$ và $\mathcal{C}_3$, của $\mathcal{C}_3$ và $\mathcal{C}_1$, của $\mathcal{C}_1$ và $\mathcal{C}_2$ theo thứ tự. Chứng minh rằng $A_1B_1, A_2B_2, A_3B_3$ đồng quy.*

**Lời giải.**

- **Cách 1** *(của bạn Nguyễn Thu Hằng, 10T1, THPT Hà Nội – Amsterdam, Hà Nội)*. Giả sử các tiếp tuyến với $(O)$ tại $A_1, A_2$ cắt nhau tại $S$. Các tiếp tuyến với $(O_3)$ tại $B_1, B_2$ cắt nhau tại $T$. Giả sử $A_1A_2$ theo thứ tự lại cắt các đường tròn $(O_1), (O_2)$ tại $M, N$. Ta có (xem hình vẽ):

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/329/figures/giai-t8-325.svg' | relative_url }}" alt="Hình vẽ Bài T8/325">
  <figcaption>Hình vẽ Bài T8/325</figcaption>
</figure>

$$\begin{cases} \widehat{SA_1A_2} = \widehat{SA_2A_1} = \widehat{A_1B_2M} = \widehat{A_2B_1N} = \alpha \\ \widehat{TB_1B_2} = \widehat{TB_2B_1} = \beta \\ \widehat{MA_1B_2} = \widehat{MB_2T} = \gamma \\ \widehat{NA_2B_1} = \widehat{NB_1T} = \delta. \end{cases}$$

Ta thấy:

$$\begin{cases} \widehat{A_2A_1B_2} + \widehat{A_2B_1B_2} = \gamma + (\alpha + \delta + \beta) = \alpha + \beta + \gamma + \delta \\ \widehat{A_1A_2B_1} + \widehat{A_1B_2B_1} = \delta + (\alpha + \gamma + \beta) = \alpha + \beta + \gamma + \delta. \end{cases}$$

Suy ra $\widehat{A_2A_1B_2} + \widehat{A_2B_1B_2} = \widehat{A_1A_2B_1} + \widehat{A_1B_2B_1} \Rightarrow$ tứ giác $A_1A_2B_1B_2$ nội tiếp.

Tương tự như vậy: các tứ giác $A_2A_3B_2B_3$, $A_3A_1B_3B_1$ cũng nội tiếp.

Ta thấy: $A_1B_1$ là trục đẳng phương của các đường tròn $(A_3A_1B_3B_1)$ và $(A_1A_2B_1B_2)$; $A_2B_2$ là trục đẳng phương của $(A_1A_2B_1B_2)$ và $(A_2A_3B_2B_3)$; $A_3B_3$ là trục đẳng phương của $(A_2A_3B_2B_3)$ và $(A_3A_1B_3B_1)$. Từ đó, với chú ý rằng $A_1B_1, A_2B_2, A_3B_3$ không thể đôi một song song, ta có $A_1B_1, A_2B_2, A_3B_3$ đồng quy.

*(Nhận xét: Nếu các tiếp tuyến với $(O)$ tại $A_1, A_2$ hoặc các tiếp tuyến với $(O_3)$ tại $B_1, B_2$ song song thì hoàn toàn tương tự, ta vẫn có tứ giác $A_1A_2B_1B_2$ nội tiếp.)*

- **Cách 2** *(của bạn Phan Việt Thành, 10T, THPT chuyên Lương Văn Chánh, Phú Yên)*. Gọi $M$ là điểm thỏa mãn điều kiện

$$-\frac{1}{R}\overrightarrow{OM} + \frac{1}{R_1}\overrightarrow{O_1M} + \frac{1}{R_2}\overrightarrow{O_2M} + \frac{1}{R_3}\overrightarrow{O_3M} = \vec{0}. \qquad (1)$$

Chú ý rằng:

$$\begin{cases} -\dfrac{1}{R}\overrightarrow{A_1O} + \dfrac{1}{R_1}\overrightarrow{A_1O_1} = \vec{0} \\[6pt] \dfrac{1}{R_2}\overrightarrow{B_1O_2} + \dfrac{1}{R_3}\overrightarrow{B_1O_3} = \vec{0}. \end{cases} \qquad (2)$$

Từ (1) và (2) suy ra:

$$\left(-\frac{1}{R} + \frac{1}{R_1}\right)\overrightarrow{A_1M} + \left(\frac{1}{R_2} + \frac{1}{R_3}\right)\overrightarrow{B_1M} = \vec{0} \Rightarrow A_1B_1 \text{ đi qua } M.$$

Tương tự $A_2B_2, A_3B_3$ cũng đi qua $M$. Vậy $A_1B_1, A_2B_2, A_3B_3$ đồng quy tại $M$. *(Bình luận: NGUYỄN MINH HÀ)*

### Bài L1/325

*Một bình kín hình trụ đặt thẳng đứng được ngăn đôi bằng một pittông có trọng lượng $P$. Mỗi nửa bình chứa $m$ gam không khí ở cùng nhiệt độ. Cho biết khi khí trong bình có nhiệt độ $T_1 = 300\text{K}$ thì tỉ số $n$ giữa thể tích của khí ở phía trên pittông và thể tích khí ở phía dưới pittông có trị số là $n_1 = \frac{V_t}{V_d} = 4$. Hỏi khi tỉ số đó là $n_2 = \frac{V'_t}{V'_d} = 3$ thì nhiệt độ của khí trong bình là bao nhiêu?*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/329/figures/giai-l1-325-binh-pittong.svg' | relative_url }}" alt="Hình vẽ Bài L1/325">
  <figcaption>Hình vẽ Bài L1/325</figcaption>
</figure>

**Lời giải.** Ta có:

$$V_t + V_d = V'_t + V'_d \Rightarrow V_t\left(1 + \frac{1}{n_1}\right) = V'_t\left(1 + \frac{1}{n_2}\right). \qquad (1)$$

Vì mỗi nửa bình cùng chứa $m$ gam không khí và ở cùng nhiệt độ $T_1$ nên $p_t V_t = p_d V_d \Rightarrow n_1 p_t = p_d$. Tương tự ở nhiệt độ $T_2$ ta cũng có $n_2 p'_t = p'_d$.

Khi pittông nằm cân bằng thì $p_d - p_t = p'_d - p'_t = \frac{P}{S} \Rightarrow (n_1 - 1)p_t = (n_2 - 1)p'_t$ (2).

Ngoài ra đối với khí ở bình trên ta có: $\frac{p_t \cdot V_t}{T_1} = \frac{p'_t \cdot V'_t}{T_2}$ (3).

Từ (1), (2) và (3) tìm được:

$$T_2 = \frac{n_1 - \dfrac{1}{n_1}}{n_2 - \dfrac{1}{n_2}} T_1 \approx 422\,(\text{K}).$$

*(Bình luận: MAI ANH)*

### Bài L2/325

*Cho mạch điện như hình vẽ. Biết $u_{AB} = 40\sin 100\pi t\,(\text{V})$ và không đổi. Tụ điện $C_2$ có điện dung thay đổi được. Bỏ qua điện trở dây nối và khóa $K$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/329/figures/giai-l2-325-mach-dien.svg' | relative_url }}" alt="Hình vẽ Bài L2/325">
  <figcaption>Hình vẽ Bài L2/325</figcaption>
</figure>

*a) Khi $C_2 = C_1 = C$ thì thấy khi $K$ mở và khi $K$ đóng hiệu điện thế hiệu dụng giữa $M$ và $B$ không đổi. Khi $K$ mở, công suất tiêu thụ trên đoạn mạch là $P = 16\text{W}$ và hiệu điện thế hiệu dụng ở hai đầu cuộn dây là $U_d = 40\text{V}$. Tính $R, L, C$.*

*b) Khi $K$ mở, điều chỉnh $C_2 = C'$ để hiệu điện thế hiệu dụng giữa hai điểm $M$ và $B$ đạt cực đại. Tính $C'$ và giá trị hiệu điện thế cực đại đó.*

**Lời giải.**

a) Khi $K$ mở và khi $K$ đóng $U_{MB}$ không đổi, nên:

$$\frac{U Z_C}{\sqrt{R^2 + (Z_L - Z_C)^2}} = \frac{U \cdot 2Z_C}{\sqrt{R^2 + (Z_L - 2Z_C)^2}} \Rightarrow Z_C = \frac{3R^2 + 3Z_L^2}{4Z_L}. \qquad (1)$$

Khi $K$ mở, công suất tiêu thụ là

$$P = \left[\frac{U}{\sqrt{R^2 + (Z_L - 2Z_C)^2}}\right]^2 R = 16 \Rightarrow R^2 + (Z_L - 2Z_C)^2 = 50R \qquad (2)$$

và hiệu điện thế hiệu dụng giữa 2 đầu cuộn dây:

$$U_d = \frac{U}{\sqrt{R^2 + (Z_L - 2Z_C)^2}} \sqrt{R^2 + Z_L^2} = 40 \Rightarrow 2\left[R^2 + (Z_L - 2Z_C)^2\right] = R^2 + Z_L^2. \qquad (3)$$

Từ (1), (2) và (3) rút ra: $R = 10\,(\Omega)$; $Z_L = 30\,(\Omega) \Rightarrow L = 0{,}095\,(\text{H})$; $Z_C = 25\,(\Omega) \Rightarrow C = 127\,(\mu\text{F})$.

b)

$$U_{MB} = \frac{U(Z_C + Z'_C)}{\sqrt{R^2 + (Z_L - Z_C - Z'_C)^2}} \qquad \text{với } Z'_C = \frac{1}{\omega C'}.$$

$U_{MB}$ đạt cực đại khi $Z'_C = \frac{35}{3}\,(\Omega) \Rightarrow C' = 382\,(\mu\text{F})$. Khi đó $U_{MB\max} = 89{,}4\,(\text{V})$. *(Bình luận: MAI ANH)*

## Cuộc thi kỉ niệm 40 năm Tạp chí Toán học và Tuổi trẻ

### Bài T9/THCS

*Tìm tất cả các số nguyên dương $x, y$ sao cho $A = x^2 y^4 - y^3 + 1$ là số chính phương.*

**Lời giải.**

1. Nếu $y = 1$ thì $A = x^2$ là số chính phương với số nguyên dương $x$ tùy ý.
2. Xét $y > 1$. Giả sử $A$ là số chính phương thì $4x^2 A$ cũng là số chính phương. Ta có:

$$4x^2(x^2 y^4 - y^3 + 1) = a^2 \qquad (1)$$

với $a > 0$. Đặt $k = x^2$:

$$(1) \Rightarrow (2ky^2 - y)^2 + 4k - y^2 = a^2 \Leftrightarrow 4k - y^2 = (a - 2ky^2 + y)(a + 2ky^2 - y). \qquad (2)$$

Nếu $4k - y^2 \ne 0$ thì từ (2) suy ra $|4k - y^2| \ge 2ky^2 + a - y$ (3). Nhưng ta có (do $y > 1$ và $k \ge 1$):

$$2ky^2 + a - y > 4k - y^2 \Leftrightarrow 2k(y^2 - 2) > -(y^2 - y + a) \quad \text{(đúng)}$$

và

$$2ky^2 + a - y > y^2 - 4k \Leftrightarrow y(2ky - y - 1) + a + 4k > 0 \quad \text{(đúng)}$$

nên (3) không xảy ra. Vậy ta phải có $4k = y^2 \Leftrightarrow 4x^2 = y^2 \Leftrightarrow y = 2x$. Thử lại với $y = 2x$ thì $A = (4x^3 - 1)^2$.

**Kết luận:** Với $y = 1, x \in \mathbb{N}^*$ hoặc $y = 2x, x \in \mathbb{N}^*$ ta có $A$ là số chính phương. *(ĐẶNG HÙNG THẮNG)*

### Bài T10/THCS

*Dãy số $\{x_n\}$ ($n = 1, 2, 3, \dots$) được xác định theo công thức*

$$\begin{cases} x_n = 1 \text{ khi } [(n+1)\sqrt{2004}] - [n\sqrt{2004}] \text{ là một số lẻ} \\ x_n = 0 \text{ khi } [(n+1)\sqrt{2004}] - [n\sqrt{2004}] \text{ là một số chẵn} \end{cases}$$

*với mỗi $n = 1, 2, 3, \dots$, trong đó $[x]$ kí hiệu số nguyên lớn nhất không lớn hơn $x$. Tính tổng (41 số hạng) $S = x_{1964} + x_{1965} + \dots + x_{2004}$.*

**Lời giải.** Ta kí hiệu $y_n = [(n+1)\sqrt{2004}] - [n\sqrt{2004}]$ với $n = 1, 2, 3, \dots$. Vì $44^2 < 2004 < 45^2$ nên $[\sqrt{2004}] = 44$.

Đặt $\sqrt{2004} = 44 + \alpha$ với $\alpha$ là số vô tỉ thỏa mãn $0 < \alpha < 1$. Ta được

$$y_n = [(n+1)(44 + \alpha)] - [n(44 + \alpha)] = 44 + [(n+1)\alpha] - [n\alpha].$$

Vì $(n+1)\alpha - n\alpha = \alpha$ là số vô tỉ thỏa mãn $0 < \alpha < 1$ nên $[(n+1)\alpha] - [n\alpha]$ chỉ có thể nhận giá trị bằng $0$ hoặc $1$. Khi $[(n+1)\alpha] - [n\alpha] = 1$ ta có $y_n$ là số lẻ nên $x_n = 1$; khi $[(n+1)\alpha] - [n\alpha] = 0$ ta có $y_n$ là số chẵn nên $x_n = 0$.

Vậy $x_n = [(n+1)\alpha] - [n\alpha]$ với $n = 1, 2, 3, \dots$. Cộng theo vế cho $n = 1964, 1965, \dots, 2004$ và rút gọn, ta được:

$$\begin{aligned}
S &= x_{1964} + x_{1965} + \dots + x_{2004} = [2005\alpha] - [1964\alpha] \\
&= [2005(\sqrt{2004} - 44)] - [1964(\sqrt{2004} - 44)] \\
&= [2005\sqrt{2004}] - [1964\sqrt{2004}] - (2005 - 1964) \cdot 44 \\
&= 89755 - 87920 - 1804 = 31.
\end{aligned}$$

*Nhận xét:* Có thể giải bằng cách chứng minh $y_n \in \{44, 45\}$, tính $y_{1964} + \dots + y_{2004} = [2005\sqrt{2004}] - [1964\sqrt{2004}] = 1835$, rồi giải hệ $\begin{cases} p + q = 41 \\ 44p + 45q = 1835 \end{cases} \Rightarrow p = 10, q = 31$, vậy $S = 31$. *(NGUYỄN ANH DŨNG)*

### Bài T9/THPT

*Cho trước số tự nhiên $n$ và số nguyên tố $p$. Hỏi có tất cả bao nhiêu bộ $p$ số tự nhiên (không kể thứ tự) đôi một khác nhau $(a_0, a_1, \dots, a_{p-1})$ thỏa mãn:*
*a) $1 \le a_i \le n$ với mọi $i = 0, 1, \dots, p-1$.*
*b) $[a_0, a_1, \dots, a_{p-1}] = p \min\{a_0, a_1, \dots, a_{p-1}\}$, trong đó $[a_0, a_1, \dots, a_{p-1}]$ kí hiệu bội số chung nhỏ nhất của các số $a_0, a_1, \dots, a_{p-1}$.*

**Lời giải.** Giả sử bộ số $(a_0, a_1, \dots, a_{p-1})$ thỏa mãn yêu cầu bài toán. Vì không kể thứ tự nên có thể giả sử $1 \le a_0 < a_1 < \dots < a_{p-1} \le n$ (1). Lúc đó $a_0 = \min\{a_0, a_1, \dots, a_{p-1}\}$. Từ yêu cầu bài toán $[a_0, a_1, \dots, a_{p-1}] = p \cdot a_0$ suy ra

$$pa_0 = a_1 t_1 = a_2 t_2 = \dots = a_{p-1} t_{p-1} \qquad (2)$$

trong đó $t_1, t_2, \dots, t_{p-1}$ là các số nguyên dương và $1 \le t_{p-1} < t_{p-2} < \dots < t_2 < t_1 < p$ do (1).

Từ $1$ đến $p-1$ chỉ có $p-1$ số nguyên dương nên $t_{p-1} = 1, t_{p-2} = 2, \dots, t_{p-i} = i, \dots, t_2 = p-2, t_1 = p-1$. Thay vào (2) được

$$pa_0 = a_1(p-1) = a_2(p-2) = \dots = a_i(p-i) = \dots = a_{p-2} \cdot 2 = a_{p-1}. \qquad (3)$$

Từ đó $a_{p-1}$ chia hết cho $[1, 2, \dots, p-1, p] = m$ (4). Ngược lại, với mỗi số $a_{p-1}$ thỏa mãn (4) thì xác định được bộ số $(a_0, a_1, \dots, a_{p-1})$ thỏa mãn (3) nên đúng với yêu cầu bài toán.

Số các số $a_{p-1}$ sao cho $1 \le a_{p-1} \le n$ và chia hết cho $m = [1, 2, \dots, p]$ bằng

$$\left[\frac{n}{m}\right] = \left[\frac{n}{[1, 2, \dots, p]}\right],$$

trong đó $[x]$ là kí hiệu phần nguyên của $x$. *(VIỆT HẢI)*

### Bài T10/THPT

*Xét một lục giác lồi $ABCDEF$ nội tiếp một đường tròn và có các cạnh đối diện song song. Chứng minh rằng tổng độ dài các cạnh đối diện của lục giác đó bằng nhau khi và chỉ khi khoảng cách giữa các cặp cạnh đối diện của nó bằng nhau.*

**Lời giải 1.** Trước hết, từ ba hình thang cân nội tiếp $ABDE, BCEF$ và $CDFA$, ta được $AD = BE = CF$ ($= d$), tức là các đường chéo chính của lục giác bằng nhau.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/329/figures/giai-t10-thpt-luc-giac.svg' | relative_url }}" alt="Hình vẽ Bài T10/THPT">
  <figcaption>Hình vẽ Bài T10/THPT</figcaption>
</figure>

Gọi $G$ là đỉnh thứ tư của hình bình hành $ABEG$ (hình vẽ), theo giả thiết $AB \parallel DE$, $E$ thuộc $DG$ ta được $AB + DE = EG + DE = GD$; đồng thời cũng có $AG = BE = AD$ ($= d$) và tam giác $ADG$ cân ở $A$. Gọi $h_a = AA_1, h_b, h_c$ lần lượt là khoảng cách giữa hai đường thẳng song song $AB$ và $DE$, $CD$ và $AF$, $EF$ và $BC$. Mặt khác, ta đặt $AB + DE = DG = 2a$, $CD + FA = 2b$ và $EF + BC = 2c$. Thế thì $DA_1 = A_1G = a$ và trong tam giác $ADA_1$ vuông ở $A_1$, ta có $DA_1^2 + AA_1^2 = AD^2$, hay là $a^2 + h_a^2 = d^2$. Chứng minh tương tự, ta được các hệ thức:

$$a^2 + h_a^2 = b^2 + h_b^2 = c^2 + h_c^2 \;(= d^2). \qquad (1)$$

Từ các hệ thức (1) suy ra: $a = b = c \Leftrightarrow h_a = h_b = h_c$; ta được đpcm.

**Lời giải 2.** Cũng đưa vào các kí hiệu $a, b, c$ và $h_a, h_b, h_c$ như lời giải 1. Ta xét thêm các đường chéo của hình thang cân nội tiếp $ABDE, BCEF$ và $CDFA$, trong đó độ lớn các góc nhọn giữa cạnh và đường chéo của các hình thang này theo thứ tự là $\alpha, \beta, \gamma$ như đã ghi trên hình vẽ. Để ý rằng $\alpha + \beta + \gamma = 180^\circ$. Thế thì từ tam giác $ADA_1$ vuông ở $A_1$, ta có $\frac{h_a}{\sin\alpha} = \frac{a}{\cos\alpha} = d$. Chứng minh tương tự, ta được:

$$\frac{a}{\cos\alpha} = \frac{b}{\cos\beta} = \frac{c}{\cos\gamma} = \frac{h_a}{\sin\alpha} = \frac{h_b}{\sin\beta} = \frac{h_c}{\sin\gamma} \;(= d). \qquad (2)$$

Vì $\alpha, \beta, \gamma$ đều là các góc nhọn, nên từ các hệ thức (2) ta suy ra:

$$a = b = c \Leftrightarrow \alpha = \beta = \gamma \;(= 60^\circ) \Leftrightarrow h_a = h_b = h_c.$$

*Nhận xét:* Sử dụng vectơ ta còn chứng minh được tồn tại tam giác $\mathcal{T}(h_a, h_b, h_c)$ có các cạnh $h_a, h_b, h_c$, các góc đối diện $\alpha, \beta, \gamma$ và nội tiếp đường tròn đường kính $d$ (do $\overrightarrow{AA_1} + \overrightarrow{CC_1} + \overrightarrow{EE_1} = \vec{0}$). Ngoài ra, nếu một lục giác lồi nội tiếp đường tròn đã có hai cặp cạnh đối diện song song thì cặp cạnh đối diện còn lại cũng song song. *(NGUYỄN ĐĂNG PHÁT)*
