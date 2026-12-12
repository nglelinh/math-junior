---
layout: thtt_article
title: "Giải bài kì trước (Các bài của số 375)"
slug: "10-giai-bai-ky-truoc-375"
section: "Giải bài kì trước"
author: "Tòa soạn THTT"
issue: 379
month: "01"
year: 2009
magazine_pages: "18–27"
pages: "18–27"
lang: vi
permalink: /thtt/379/10-giai-bai-ky-truoc-375/
---

### Bài T1/375

*Tìm số tự nhiên $x$ và các chữ số $y, z$ sao cho với mỗi số tự nhiên $n > 1$ đều có $(5 \cdot 10^n - 2)x = 3.\overline{y\dots yz}$, trong đó số $\overline{y\dots yz}$ (viết trong hệ thập phân) có $n - 1$ chữ số $y$.*

**Lời giải.** Nếu $x \ge 1$ thì

$$(5 \cdot 10^n - 2)x \ge 5(10^n - 1) > 3(10^n - 1) > 3.\overline{y\dots yz}$$

(vì $0 \le y \le 9$, $0 \le z \le 9$), nên không có $y, z$ nào thỏa mãn.

Vậy chỉ có thể $x = 0$, khi đó $y = z = 0$, thỏa mãn đề bài.

*Nhận xét (Việt Hải):* Nhiều bạn tính chi tiết hai vế nên lời giải dài hơn. Các bạn có lời giải ngắn gọn: Nguyễn Thành Công, Nguyễn Văn Hải A, Nguyễn Văn Hải B (Vĩnh Phúc), Nguyễn Văn Cường (Nghệ An), Huỳnh Thúy Cúc (TP. Cần Thơ).

---

### Bài T2/375

*Chứng minh rằng*

$$\frac{|x|}{2008 + |x|} + \frac{|y|}{2008 + |y|} \ge \frac{|x - y|}{2008 + |x - y|}$$

*với các số $x, y$ bất kì.*

**Lời giải.** Trước hết chứng minh bổ đề: với $|a| \ge |b|$ thì $\dfrac{|a|}{2008 + |a|} \ge \dfrac{|b|}{2008 + |b|}$. Thật vậy:

$$2008 + |a| \ge 2008 + |b| > 0 \Rightarrow \frac{2008}{2008 + |a|} \le \frac{2008}{2008 + |b|} \Rightarrow 1 - \frac{2008}{2008 + |a|} \ge 1 - \frac{2008}{2008 + |b|}.$$

Áp dụng bổ đề với $|x| + |y| \ge |x - y| \ge 0$:

$$\frac{|x|}{2008 + |x| + |y|} + \frac{|y|}{2008 + |x| + |y|} = \frac{|x| + |y|}{2008 + |x| + |y|} \ge \frac{|x - y|}{2008 + |x - y|}. \qquad (1)$$

Mặt khác, $\dfrac{|x|}{2008 + |x|} \ge \dfrac{|x|}{2008 + |x| + |y|}$ và $\dfrac{|y|}{2008 + |y|} \ge \dfrac{|y|}{2008 + |x| + |y|}$. Cộng lại cùng $(1)$ ta được đpcm. Đẳng thức xảy ra khi $x = 0$ hoặc $y = 0$.

*Nhận xét (Nguyễn Xuân Bình):* Tất cả các bạn gửi bài đều giải đúng nhưng nhiều bạn quên nêu điều kiện xảy ra đẳng thức. Một số bạn có lời giải tốt đến từ Bắc Giang, Bắc Ninh, Phú Thọ, Hà Nội, Hải Dương, Cần Thơ, Vĩnh Phúc.

---

### Bài T3/375

*Xét số nguyên $n > 2008$ sao cho hai số $2n - 4015$ và $3n - 6023$ đều là số chính phương. Hãy tìm số dư khi chia $n$ cho $40$.*

**Lời giải.** *(Theo bạn Nguyễn Văn Hoàng, 8B, THCS Lý Nhật Quang, Đô Lương, Nghệ An)*

Ta dùng hai nhận xét: (1) Số chính phương lẻ chia $8$ dư $1$; (2) Số chính phương chia $5$ dư $0, 1$ hoặc $4$.

- Vì $2n - 4015$ là số chính phương lẻ nên $2n - 4015 - 1 \vdots 8 \Rightarrow n \vdots 4 \Rightarrow 3n - 6023$ cũng là số chính phương lẻ. Do đó $3n - 6023 - 1 \vdots 8 \Rightarrow n \vdots 8$ $(*)$.
- Xét theo modulo $5$: $2n - 4015 \equiv 0, 1, 4 \pmod 5 \Rightarrow 6n \equiv 0, 3, 2 \pmod 5$. Tương tự $3n - 6023 \equiv 0, 1, 4 \pmod 5 \Rightarrow 6n \equiv 1, 3, 4 \pmod 5$. Suy ra $6n \equiv 3 \pmod 5 \Rightarrow n - 3 \vdots 5$ $(**)$.

Từ $(*)$ và $(**)$ suy ra $n$ chia cho $40$ dư $8$. (Có tồn tại $n$, chẳng hạn $n = 2048$ cho $2n - 4015 = 9^2$ và $3n - 6023 = 11^2$.)

*Nhận xét (Trần Hữu Nam):* Các bạn đều tìm ra đáp số đúng; một số bạn có lời giải gọn gàng ở Vĩnh Phúc, Nghệ An, Bạc Liêu.

---

### Bài T4/375

*Giải phương trình*

$$\sqrt{x - \frac{1}{x}} - \sqrt{1 - \frac{1}{x}} = \frac{x - 1}{x}. \qquad (1)$$

**Lời giải.** Điều kiện: $x \ge 1$ hoặc $-1 \le x < 0$.

**Cách 1.** Biến đổi $(1)$ thành:

$$\sqrt{\frac{x - 1}{x}}\left(\sqrt{x + 1} - \sqrt{\frac{x - 1}{x}} - 1\right) = 0 \Leftrightarrow \left[\begin{array}{l} x = 1 \text{ (thỏa mãn)} \\ \sqrt{x + 1} = \sqrt{\dfrac{x - 1}{x}} + 1. \quad (2) \end{array}\right.$$

Bình phương hai vế của $(2)$ được $x + \dfrac{1}{x} - 1 = 2\sqrt{\dfrac{x - 1}{x}}$ $(3)$. Nếu $-1 \le x < 0$ thì vế trái $(3)$ âm, vế phải không âm (vô nghiệm). Với $x \ge 1$:

$$(3) \Leftrightarrow x^2 + 1 - x = 2\sqrt{x(x - 1)} \Leftrightarrow x^4 - 2x^3 - x^2 + 2x + 1 = 0$$

$$\Leftrightarrow \left(x - \frac{1}{x} - 1\right)^2 = 0 \Leftrightarrow x^2 - x - 1 = 0 \Leftrightarrow x = \frac{1 + \sqrt{5}}{2} \quad (\text{do } x \ge 1).$$

**Cách 2.** Nhận thấy $x = 1$ là nghiệm. Với $x > 1$ hoặc $-1 \le x < 0$, đặt $a = \sqrt{x - \dfrac{1}{x}} \ge 0$, $b = \sqrt{1 - \dfrac{1}{x}} > 0$. Khi đó $a^2 - b^2 = x - 1$ và $a - b = \dfrac{x - 1}{x}$, suy ra $a + b = x$, kéo theo $x > 1$. Cộng lại:

$$2a = x + \frac{x - 1}{x} = x - \frac{1}{x} + 1 = a^2 + 1 \Leftrightarrow (a - 1)^2 = 0 \Leftrightarrow a = 1.$$

Giải $x - \dfrac{1}{x} = 1$ với $x > 1$ được $x = \dfrac{1 + \sqrt{5}}{2}$.

Vậy tập nghiệm của phương trình là $\left\{1;\; \dfrac{1 + \sqrt{5}}{2}\right\}$.

*Nhận xét (Phạm Thị Bạch Ngọc):* Một số bạn đặt thiếu điều kiện hoặc nhân căn sai dấu khi $x < 0$ nên lấy nhầm nghiệm $\dfrac{1 - \sqrt{5}}{2}$. Nhiều bạn ở Phú Thọ, Nghệ An, Vĩnh Phúc, Hải Dương, Bắc Ninh, Hà Tĩnh, Khánh Hòa có lời giải tốt.

---

### Bài T5/375

*Cho tam giác $ABC$ cân tại $A$ và $\widehat{BAC} = 150^\circ$. Dựng các tam giác $AMB$ và $ANC$ sao cho các tia $AM, AN$ nằm trong góc $BAC$ với $\widehat{ABM} = \widehat{ACN} = 90^\circ$, $\widehat{MAB} = 30^\circ$, $\widehat{NAC} = 60^\circ$. Trên đoạn thẳng $MN$ lấy điểm $D$ sao cho $ND = 3MD$. Đường thẳng $BD$ cắt đường thẳng $AM$ và $AN$ theo thứ tự tại $K$ và $E$. Gọi $F$ là giao điểm của $BC$ với $AN$. Chứng minh rằng:*
1. *Tam giác $NCE$ cân;*
2. *$KF$ song song với $CD$.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/379/figures/10-t5-375.svg' | relative_url }}" alt="Hình vẽ Bài T5/375 — Tam giác ABC cân tại A góc 150 độ">
  <figcaption>Hình vẽ Bài T5/375</figcaption>
</figure>

1. Vì $\widehat{BAE} = \widehat{BAC} - \widehat{CAN} = 150^\circ - 60^\circ = 90^\circ$ nên $BM \parallel AE$. Theo định lí Thales:
   $$\frac{NE}{BM} = \frac{DN}{DM} = 3 \Rightarrow NE = 3BM.$$
   Trong hai tam giác vuông $ABM$ và $CAN$:
   $$BM = AB\tan 30^\circ = \frac{AB}{\sqrt{3}}, \qquad CN = AC\tan 60^\circ = AC\sqrt{3}.$$
   Vì $AB = AC$ nên $CN = 3BM = NE$, suy ra $\triangle NCE$ cân tại $N$.

2. Tam giác cân $NCE$ có $\widehat{ANC} = 30^\circ$ nên $\widehat{NEC} = 15^\circ$. Mặt khác $\triangle ABC$ cân tại $A$ có $\widehat{BAC} = 150^\circ$ nên $\widehat{ABC} = 15^\circ = \widehat{AEC}$, suy ra tứ giác $ABEC$ nội tiếp.
   Từ đó $\widehat{CBE} = \widehat{CAE} = 60^\circ$. Kết hợp $\widehat{KAF} = 90^\circ - 30^\circ = 60^\circ$ ta được tứ giác $ABKF$ nội tiếp; mà $\widehat{FAB} = 90^\circ$ nên $\widehat{FKB} = 90^\circ$, hay $FK \perp BE$.
   Cũng do $ABEC$ nội tiếp nên $\widehat{BCE} = \widehat{BAE} = 90^\circ$. Trong tam giác vuông $BCE$ có $\widehat{CBE} = 60^\circ$ nên $BE = 2BC$. Mặt khác $\dfrac{BD}{BE} = \dfrac{DM}{MN} = \dfrac{1}{4}$, suy ra $BC = 2BD$. Do đó $\triangle BDC \backsim \triangle BCE$, dẫn đến $\widehat{CDB} = 90^\circ$, tức $CD \perp BD$. Vậy $KF \parallel CD$.

*Nhận xét (Phan Thị Minh Nguyệt):* Rất nhiều bạn tham gia và hầu hết đều giải đúng; các bạn có lời giải tốt đến từ Kiên Giang, Đà Nẵng, Thanh Hóa, Bắc Ninh, Bình Định, Vĩnh Phúc, Hà Nội, Nghệ An, Phú Thọ, Hải Phòng, Hà Tĩnh.

---

### Bài T6/375

*Tìm tất cả các cặp số nguyên $m, n$ lớn hơn $1$ sao cho với các số thực $a, b, c$ mà $a + b + c = 0$ thì đẳng thức sau đúng:*

$$\frac{a^{m+n} + b^{m+n} + c^{m+n}}{m + n} = \frac{a^m + b^m + c^m}{m} \cdot \frac{a^n + b^n + c^n}{n}. \qquad (1)$$

**Lời giải.**

**1) Điều kiện cần.** Thay $a = 1, b = -1, c = 0$ vào $(1)$ được:

$$\frac{1 + (-1)^{m+n}}{m + n} = \frac{1 + (-1)^m}{m} \cdot \frac{1 + (-1)^n}{n}. \qquad (2)$$

- Nếu $m, n$ cùng lẻ thì $\text{VT}(2) \ne 0$, $\text{VP}(2) = 0$ (loại).
- Nếu $m, n$ cùng chẵn thì $(2) \Leftrightarrow \dfrac{1}{m + n} = \dfrac{2}{mn} \Leftrightarrow (m - 2)(n - 2) = 4 \Rightarrow m = n = 4$. Tuy nhiên thử với $a = 1, b = -1, c = 2$ (hoặc bộ đối xứng $a=b=-1, c=2$) cho $\text{VT} = \dfrac{129}{4} \ne \dfrac{81}{4} = \text{VP}$ (loại).
- Xét $m, n$ khác tính chẵn lẻ; không mất tổng quát giả sử $m$ chẵn, $n$ lẻ. Thay $a = b = -1, c = 2$ vào $(1)$:
  $$mn(-2 + 2^{m+n}) = (m + n)(2 + 2^m)(-2 + 2^n). \qquad (3)$$
  Vì $(2 + 2^m)(-2 + 2^n) = 2^{m+n} - 2 \cdot 2^m + 2 \cdot 2^n - 4 < 2(-2 + 2^{m+n})$ (với $m \ge 2, n \ge 3$? Thực ra $-2\cdot 2^m + 2\cdot 2^n < 2^{m+n}$ luôn đúng với $m \ge 2$), nên $mn < 2(m + n) \Rightarrow (m - 2)(n - 2) < 4$.
  Do $m$ chẵn $\ge 2$, $n$ lẻ $\ge 3$ nên hoặc $m = 2$, hoặc $(m, n) = (4, 3)$ (thử $(4, 3)$ không thỏa $(3)$).
  Với $m = 2$, thay vào $(3)$ được $4n + 12 = (6 - n)2^n \Rightarrow n < 6$, suy ra $n = 3$ hoặc $n = 5$.

Do vai trò đối xứng của $m, n$, chỉ có thể $(m; n) \in \{(2; 3), (3; 2), (2; 5), (5; 2)\}$. *(Lưu ý: bản in tạp chí in nhầm $(3; 5)$ ở cuối, thực tế theo chứng minh $m = 2, n \in \{3, 5\}$ là $(2; 3), (3; 2), (2; 5), (5; 2)$.)*

**2) Điều kiện đủ.** Đặt $S_k = a^k + b^k + c^k$. Với $S_1 = a + b + c = 0$, ta có $ab + bc + ca = -\dfrac{1}{2}S_2$ và $abc = \dfrac{S_3}{3}$. Theo định lí Viète, $a, b, c$ là nghiệm của phương trình $x^3 - \dfrac{1}{2}S_2 x - \dfrac{S_3}{3} = 0$. Nhân với $x^k$ rồi cộng theo $a, b, c$:

$$S_{k+3} - \frac{1}{2}S_2 S_{k+1} - \frac{S_3}{3} S_k = 0. \qquad (6)$$

- $k = 1 \Rightarrow S_4 = \dfrac{1}{2}S_2^2$.
- $k = 2 \Rightarrow S_5 = \dfrac{1}{2}S_2 S_3 + \dfrac{1}{3}S_3 S_2 = \dfrac{5}{6}S_2 S_3 \Rightarrow \dfrac{S_5}{5} = \dfrac{S_2}{2}\cdot\dfrac{S_3}{3}$.
- $k = 4 \Rightarrow S_7 = \dfrac{1}{2}S_2 S_5 + \dfrac{1}{3}S_3 S_4 = \dfrac{7}{10}S_2 S_5 \Rightarrow \dfrac{S_7}{7} = \dfrac{S_2}{2}\cdot\dfrac{S_5}{5}$.

*Nhận xét (Nguyễn Anh Dũng):* Đây là bài toán khó, nhiều bạn thiếu phần điều kiện đủ. Một số bạn giải tốt đến từ Ninh Bình, Nam Định, Bắc Giang, Vĩnh Phúc, Hà Nam, Bắc Ninh, Nghệ An, Quảng Nam, Đà Nẵng, Lâm Đồng.

---

### Bài T7/375

*Cho số nguyên dương $k$ và ba số thực dương $a, b, c$ thỏa mãn $abc \le 1$. Chứng minh rằng*

$$\frac{a}{b^k} + \frac{b}{c^k} + \frac{c}{a^k} \ge a + b + c.$$

**Lời giải.**

**Cách 1.** Áp dụng bất đẳng thức Cauchy cho $k$ số dương:

$$\frac{a}{b^k} + (k - 1)a \ge k\sqrt[k]{\frac{a}{b^k}\cdot a^{k-1}} = k\frac{a}{b}.$$

Tương tự cho hai biểu thức còn lại rồi cộng vế theo vế:

$$\frac{a}{b^k} + \frac{b}{c^k} + \frac{c}{a^k} + (k - 1)(a + b + c) \ge k\left(\frac{a}{b} + \frac{b}{c} + \frac{c}{a}\right). \qquad (1)$$

Mặt khác, theo bất đẳng thức Cauchy: $\dfrac{a}{b} + \dfrac{a}{b} + \dfrac{b}{c} \ge 3\sqrt[3]{\dfrac{a^2}{bc}} = \dfrac{3a}{\sqrt[3]{abc}} \ge 3a$ (do $abc \le 1$). Viết hai bất đẳng thức tương tự rồi cộng lại suy ra

$$\frac{a}{b} + \frac{b}{c} + \frac{c}{a} \ge a + b + c. \qquad (2)$$

Từ $(1)$ và $(2)$ suy ra đpcm. Đẳng thức xảy ra khi và chỉ khi $a = b = c = 1$.

**Cách 2.** Xét $f(k) = \dfrac{a}{b^k} + \dfrac{b}{c^k} + \dfrac{c}{a^k}$ ($k \ge 0$). Ta chứng minh quy nạp $f(k + 1) \ge f(k)$ với mọi $k \ge 0$. Với $k = 0$, bất đẳng thức đúng theo $(2)$. Giả sử đúng với $k = n$, khi đó theo bất đẳng thức Cauchy:

$$f(n + 2) + f(n + 1) \ge f(n + 2) + f(n) = \left(\frac{a}{b^{n+2}} + \frac{a}{b^n}\right) + \left(\frac{b}{c^{n+2}} + \frac{b}{c^n}\right) + \left(\frac{c}{a^{n+2}} + \frac{c}{a^n}\right) \ge 2f(n + 1).$$

Suy ra $f(n + 2) \ge f(n + 1)$. Theo quy nạp $f(k) \ge f(0)$ với mọi $k \ge 1$.

*Nhận xét (Nguyễn Thanh Hồng):* Đông đảo bạn đọc gửi lời giải đúng từ Hà Nội, Thanh Hóa, Cần Thơ, Vĩnh Phúc, Quảng Trị, Nam Định, Tuyên Quang, Hải Dương, Nghệ An, Hà Tĩnh, Bắc Ninh, Thái Nguyên, Ninh Bình, Quảng Nam.

---

### Bài T8/375

*Cho đường tròn đường kính $AB = 2R$. Lấy điểm $C$ trên đường tròn ($C$ khác $A$ và $B$). Đường tròn nội tiếp tam giác $ABC$ tiếp xúc với hai cạnh $AB$ và $AC$ lần lượt tại $M$ và $N$. Hãy tìm giá trị lớn nhất của độ dài đoạn thẳng $MN$ khi điểm $C$ chạy trên đường tròn.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/379/figures/10-t8-375.svg' | relative_url }}" alt="Hình vẽ Bài T8/375 — Đường tròn nội tiếp (I) của tam giác vuông ABC">
  <figcaption>Hình vẽ Bài T8/375</figcaption>
</figure>

Gọi $I, r$ là tâm và bán kính đường tròn nội tiếp $\triangle ABC$; $K = MN \cap IA$. Đặt $\widehat{CAB} = \alpha$ ($0 < \alpha < \dfrac{\pi}{2}$). Ta có $MK = IM\cos\dfrac{\alpha}{2} = r\cos\dfrac{\alpha}{2}$, suy ra

$$MN = 2r\cos\frac{\alpha}{2}. \qquad (1)$$

Gọi $P$ là tiếp điểm của $(I)$ với $BC$. Vì $CNIP$ là hình vuông nên

$$2r = CN + CP = AC + BC - AB = AB(\cos\alpha + \sin\alpha - 1). \qquad (2)$$

Từ $(1)$ và $(2)$:

$$MN = AB(\cos\alpha + \sin\alpha - 1)\cos\frac{\alpha}{2} = AB\left(2\sin\frac{\alpha}{2}\cos\frac{\alpha}{2} - 2\sin^2\frac{\alpha}{2}\right)\cos\frac{\alpha}{2} = AB\sin\alpha\left(\cos\frac{\alpha}{2} - \sin\frac{\alpha}{2}\right).$$

Suy ra $MN^2 = AB^2 \sin^2\alpha(1 - \sin\alpha)$, hay

$$MN = 2R\sqrt{\sin^2\alpha - \sin^3\alpha}. \qquad (3)$$

Áp dụng bất đẳng thức Cauchy cho ba số dương $\sin\alpha, \sin\alpha, 2 - 2\sin\alpha$:

$$\sin^2\alpha(2 - 2\sin\alpha) \le \left(\frac{\sin\alpha + \sin\alpha + 2 - 2\sin\alpha}{3}\right)^3 = \frac{8}{27}.$$

Suy ra $MN \le \dfrac{4R\sqrt{3}}{9}$. Đẳng thức xảy ra khi $\sin\alpha = \dfrac{2}{3}$, tức $BC = \dfrac{4R}{3}$ và $AC = \dfrac{2R\sqrt{5}}{3}$ (có hai vị trí điểm $C$ đối xứng qua $AB$).

*Nhận xét (Hồ Quang Vinh):* Tất cả các bài gửi về đều đúng; nhiều bạn dùng đạo hàm, trong khi cách dùng Cauchy gọn đẹp hơn. Nhiều bạn có lời giải tốt đến từ Hà Nội, Phú Thọ, Vĩnh Phúc, Nam Định, Thanh Hóa, Nghệ An, Quảng Nam, Đà Nẵng, Lâm Đồng, Quảng Ngãi, Phú Yên, Vĩnh Long, Cà Mau, Cần Thơ, Bến Tre, TP. Hồ Chí Minh.

---

### Bài T9/375

*Cho dãy $(x_n)$ ($n = 0, 1, 2, \dots$) thỏa mãn $x_0 = 2$ và $x_{n+1} = \dfrac{2x_n + 1}{x_n + 2}$ với mọi $n \ge 0$. Tính $\left[\sum_{k=1}^n x_k\right]$ trong đó $[x]$ kí hiệu số nguyên lớn nhất không vượt quá $x$.*

**Lời giải.** Bằng quy nạp dễ thấy $x_n > 0$ với mọi $n \ge 0$. Ta có:

$$x_{n+1} - 1 = \frac{x_n - 1}{x_n + 2}, \qquad x_{n+1} + 1 = \frac{3(x_n + 1)}{x_n + 2} \Rightarrow \frac{x_{n+1} - 1}{x_{n+1} + 1} = \frac{1}{3} \cdot \frac{x_n - 1}{x_n + 1}. \qquad (1)$$

Từ $(1)$ suy ra với mọi $n \ge 1$:

$$\frac{x_n - 1}{x_n + 1} = \frac{1}{3^n} \cdot \frac{x_0 - 1}{x_0 + 1} = \frac{1}{3^{n+1}} \Rightarrow x_n = \frac{3^{n+1} + 1}{3^{n+1} - 1} = 1 + \frac{2}{3^{n+1} - 1}.$$

Đánh giá:

$$1 < x_n = 1 + \frac{1}{3^n + 3^{n-1} + \dots + 1} < 1 + \frac{1}{3^n} < 1 + \frac{1}{2^n}.$$

Lấy tổng từ $k = 1$ đến $n$:

$$n < \sum_{k=1}^n x_k < n + \frac{1}{2} + \frac{1}{2^2} + \dots + \frac{1}{2^n} = n + 1 - \frac{1}{2^n} < n + 1.$$

Suy ra $\left[\sum_{k=1}^n x_k\right] = n$.

*Nhận xét (Nguyễn Minh Đức):* Có bốn bạn phát hiện công thức $(1)$ cho lời giải sáng sủa là Nguyễn Thanh Tú (Nghệ An), Đặng Văn Đễ, Nguyễn Đăng Hưng, Nguyễn Ngọc Hưng (Bình Định).

---

### Bài T10/375

*Chứng minh rằng nếu các số dương $a, b, c$ thỏa mãn $abc = 1$ thì*

$$\frac{a}{\sqrt{8c^3 + 1}} + \frac{b}{\sqrt{8a^3 + 1}} + \frac{c}{\sqrt{8b^3 + 1}} \ge 1.$$

**Lời giải.** *(Theo bạn Phạm Tuấn Anh, 11A1, THPT Thái Phúc, Thái Thụy, Thái Bình)*

Áp dụng bất đẳng thức Cauchy:

$$\sqrt{8c^3 + 1} = \sqrt{(2c + 1)(4c^2 - 2c + 1)} \le \frac{(2c + 1) + (4c^2 - 2c + 1)}{2} = 2c^2 + 1.$$

Ta cần chứng minh $\dfrac{a}{2c^2 + 1} + \dfrac{b}{2a^2 + 1} + \dfrac{c}{2b^2 + 1} \ge 1$ $(1)$. Quy đồng mẫu (với $abc = 1$), $(1)$ tương đương với:

$$4(a^3b^2 + b^3c^2 + c^3a^2) + 2(a^3 + b^3 + c^3) + 2(ab^2 + bc^2 + ca^2) + (a + b + c)$$

$$\ge 8a^2b^2c^2 + 4(a^2b^2 + b^2c^2 + c^2a^2) + 2(a^2 + b^2 + c^2) + 1. \qquad (2)$$

Ta có các đánh giá Cauchy sau:
- $2a^3b^2 + 2ab^2 \ge 4a^2b^2$, và hai bất đẳng thức hoán vị tương tự;
- $2(a^3b^2 + b^3c^2 + c^3a^2) \ge 6\sqrt[3]{a^5b^5c^5} = 6 = 6a^2b^2c^2$;
- $a^3 + b^3 + c^3 \ge 3\sqrt[3]{abc} = 3 = 1 + 2a^2b^2c^2$;
- $a^3 + a \ge 2a^2$, $b^3 + b \ge 2b^2$, $c^3 + c \ge 2c^2$.

Cộng tất cả lại ta thu được $(2)$. Đẳng thức xảy ra khi và chỉ khi $a = b = c = 1$.

*Nhận xét (Đặng Hùng Thắng):* Rất đông bạn tham gia và có nhiều cách giải hay; các bạn có lời giải tốt đến từ Vĩnh Phúc, Nam Định, Hà Nội, Nghệ An, Thanh Hóa, Quảng Ninh, Hưng Yên, Bình Định.

---

### Bài T11/375

*Cho hàm số $f : \mathbb{R} \to \mathbb{R}$ thỏa mãn $f(0) = 0$ và $\dfrac{f(t)}{t}$ là hàm đồng biến trên $\mathbb{R} \setminus \{0\}$. Chứng minh rằng với các số dương $x, y, z$ ta luôn có*

$$x f(y^2 - zx) + y f(z^2 - xy) + z f(x^2 - yz) \ge 0. \qquad (1)$$

**Lời giải.** *(Theo đa số các bạn)*

Vì $\dfrac{f(t)}{t}$ đồng biến trên $\mathbb{R} \setminus \{0\}$ nên tồn tại $\lim_{t \to 0^-} \dfrac{f(t)}{t} \le \lim_{t \to 0^+} \dfrac{f(t)}{t}$. Chọn $d$ nằm giữa hai giới hạn đó và định nghĩa

$$g(t) = \begin{cases} \dfrac{f(t)}{t} & \text{nếu } t \ne 0 \\ d & \text{nếu } t = 0. \end{cases}$$

Khi đó $g$ đồng biến trên toàn $\mathbb{R}$ và $f(t) = t g(t)$ với mọi $t \in \mathbb{R}$.

Đặt $a = y^2 - zx$, $b = z^2 - xy$, $c = x^2 - yz$; ta có $xa + yb + zc = 0$ và $a + b + c = x^2 + y^2 + z^2 - xy - yz - zx \ge 0$. Không mất tổng quát, giả sử $a = \max\{a, b, c\}$, suy ra $a \ge 0$. Biểu diễn vế trái $T = xag(a) + ybg(b) + zcg(c)$ theo hai cách (nhờ $yb = -xa - zc$ và $zc = -xa - yb$):

$$T = xa\bigl(g(a) - g(b)\bigr) + zc\bigl(g(c) - g(b)\bigr), \qquad (2)$$

$$T = xa\bigl(g(a) - g(c)\bigr) + yb\bigl(g(b) - g(c)\bigr). \qquad (3)$$

Nếu $T < 0$ thì vì $xa \ge 0$, $g(a) \ge g(b)$ và $g(a) \ge g(c)$, từ $(2)$ suy ra $c\bigl(g(c) - g(b)\bigr) < 0$ và từ $(3)$ suy ra $b\bigl(g(b) - g(c)\bigr) < 0$. Cộng lại dẫn đến $(b - c)\bigl(g(b) - g(c)\bigr) < 0$, mâu thuẫn vì $g$ đồng biến. Vậy $T \ge 0$. Đẳng thức xảy ra khi $x = y = z$.

*Nhận xét (Nguyễn Văn Mậu):* Các bạn có lời giải đúng: Nguyễn Mạnh Quân (Vĩnh Phúc), Nguyễn Sơn Tùng (Hà Nội), Trần Trung Kiên (Hà Nam), Quang Tài Anh Phú (Nghệ An), Nguyễn Tăng Thành (Đà Nẵng), Nguyễn Văn Phước (An Giang).

---

### Bài T12/375

*Cho tứ diện $A_1 A_2 A_3 A_4$. Gọi $B_i$ ($i = 1, 2, 3, 4$) là hình chiếu vuông góc của điểm $M$ nào đó trong không gian lên đường thẳng $A_i A_{i+1}$ (coi $A_5$ trùng với $A_1$). Tìm giá trị nhỏ nhất của $\sum_{1 \le i \le 4} A_i A_{i+1} \cdot A_i B_i$.*

**Lời giải.** Với quy ước $A_5 \equiv A_1$, ta có:

$$\sum_{1 \le i \le 4} A_i A_{i+1} \cdot A_i B_i \ge \sum_{1 \le i \le 4} \overrightarrow{A_i A_{i+1}} \cdot \overrightarrow{A_i B_i} = \sum_{1 \le i \le 4} \overrightarrow{A_i A_{i+1}} \cdot \overrightarrow{A_i M} \quad (\text{vì } MB_i \perp A_i A_{i+1})$$

$$= \sum_{1 \le i \le 4} \frac{A_i A_{i+1}^2 + A_i M^2 - A_{i+1} M^2}{2} = \sum_{1 \le i \le 4} \frac{A_i A_{i+1}^2}{2}. \qquad (1)$$

Gọi $(P_i)$ là mặt phẳng qua $A_i$ vuông góc với $A_i A_{i+1}$, và $P_i(A_{i+1})$ là nửa không gian đóng bờ $(P_i)$ chứa $A_{i+1}$. Đẳng thức xảy ra khi và chỉ khi $\overrightarrow{A_i A_{i+1}} \uparrow\uparrow \overrightarrow{A_i B_i}$ với mọi $1 \le i \le 4$, tức là $M \in \bigcap_{1 \le i \le 4} P_i(A_{i+1})$. Giao này khác rỗng (chẳng hạn tâm mặt cầu nội tiếp tứ diện thuộc miền này).

Vậy giá trị nhỏ nhất là $\sum_{1 \le i \le 4} \dfrac{A_i A_{i+1}^2}{2}$.

*Nhận xét (Nguyễn Minh Hà):* Các bạn có lời giải tốt: Trần Tuấn Anh, Quách Đăng Hưng (Bắc Ninh), Đào Trọng Anh (Hà Nội), Lương Văn Thiện (Ninh Bình), Lê Phúc Lữ (Bến Tre).

---

### Bài L1/375

*Một quan sát viên ngồi trên tàu hỏa chuyển động với vận tốc $\vec{v}$ nhìn thấy trên thành toa xe một hình tam giác $ABC$ vuông góc tại $B$ mà vectơ $\overrightarrow{AB}$ cùng hướng với chuyển động của toa tàu và góc $\widehat{BAC} = 30^\circ$. Một quan sát viên khác đứng trên mặt đất thấy hình tam giác trên là một hình tam giác vuông cân. Hãy xác định độ lớn của vận tốc $v$ theo tốc độ ánh sáng.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/379/figures/10-l1-375.svg' | relative_url }}" alt="Hình vẽ Bài L1/375 — Sự co ngắn độ dài cạnh AB thành A'B">
  <figcaption>Hình vẽ Bài L1/375</figcaption>
</figure>

Do cạnh $BC$ vuông góc với phương vận tốc nên chiều dài $BC$ không đổi, còn cạnh $AB$ co ngắn thành $A'B$ đối với quan sát viên đứng yên trên mặt đất. Theo thuyết tương đối hẹp:

$$A'B = AB\sqrt{1 - \frac{v^2}{c^2}}.$$

Mặt khác, để tam giác $A'BC$ vuông cân tại $B$ thì $A'B = BC = AB\tan 30^\circ = \dfrac{AB}{\sqrt{3}}$. Do đó

$$\sqrt{1 - \frac{v^2}{c^2}} = \frac{1}{\sqrt{3}} \Leftrightarrow v^2 = \frac{2}{3}c^2 \Rightarrow v = c\sqrt{\frac{2}{3}}.$$

*Nhận xét (Nguyễn Xuân Quang):* Các bạn có lời giải tốt đến từ Vĩnh Phúc, Hà Nam, Thanh Hóa, Nghệ An, Quảng Ngãi, Bình Định.

---

### Bài L2/375

*Một mạch điện gồm điện trở $R = 8\,\Omega$, cuộn dây có điện trở thuần $r = 2\,\Omega$, độ tự cảm $L = \dfrac{3}{2\pi}\,\text{H}$ và tụ điện có điện dung $C$ biến đổi mắc nối tiếp (hình vẽ). Biết $U = 10\,\text{V}$, $I = 0{,}704\,\text{A}$, $f = 50\,\text{Hz}$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/379/figures/10-l2-375.svg' | relative_url }}" alt="Hình vẽ Bài L2/375 — Mạch điện RLC với tụ điện biến đổi">
  <figcaption>Hình vẽ Bài L2/375</figcaption>
</figure>

1. *Tính độ lệch pha giữa cường độ dòng điện và hiệu điện thế.*
2. *Tính điện dung $C$ của tụ điện.*
3. *Để dòng điện trong mạch đạt cực đại thì phải tăng hay giảm điện dung $C$ bao nhiêu? Tính hiệu điện thế cực đại ở hai đầu cuộn dây khi đó.*

**Lời giải.**

1. Tổng trở của mạch: $Z = \dfrac{U}{I} = \dfrac{10}{0{,}704} \approx 14{,}2\,\Omega$.
   Hệ số công suất: $\cos\varphi = \dfrac{R + r}{Z} = \dfrac{10}{14{,}2} \approx 0{,}7 \Rightarrow \varphi \approx \dfrac{\pi}{4}$.
   Vậy cường độ dòng điện và hiệu điện thế lệch pha nhau $\dfrac{\pi}{4}$.

2. Cảm kháng $Z_L = L\omega = \dfrac{3}{2\pi} \cdot 100\pi = 150\,\Omega$. Từ $(R + r)^2 + (Z_L - Z_C)^2 = Z^2$:
   $$(8 + 2)^2 + (150 - Z_C)^2 \approx (14{,}2)^2 \Rightarrow Z_{C1} \approx 160\,\Omega \quad \text{hoặc} \quad Z_{C2} \approx 140\,\Omega.$$
   - Với $Z_{C1} \approx 160\,\Omega$ thì $C_1 \approx \dfrac{1}{16\pi}\cdot 10^{-3}\,\text{F}$.
   - Với $Z_{C2} \approx 140\,\Omega$ thì $C_2 \approx \dfrac{1}{14\pi}\cdot 10^{-3}\,\text{F}$.

3. Để đạt $I_{\max}$ (cộng hưởng) thì $Z_C = Z_L = 150\,\Omega \Rightarrow C = \dfrac{1}{15\pi}\cdot 10^{-3}\,\text{F}$.
   - Từ $C_1$ phải tăng thêm $\dfrac{1}{2{,}4\pi}\cdot 10^{-5}\,\text{F}$.
   - Từ $C_2$ phải giảm đi $\dfrac{1}{2{,}1\pi}\cdot 10^{-5}\,\text{F}$.
   Tổng trở cuộn dây $Z_d = \sqrt{r^2 + Z_L^2} = \sqrt{2^2 + 150^2} \approx 150\,\Omega$; cường độ cực đại $I_{\max} = \dfrac{U}{R + r} = 1\,\text{A}$.
   Hiệu điện thế hiệu dụng cực đại hai đầu cuộn dây là $U_{d\max} = I_{\max} Z_d \approx 150\,\text{V}$.

*Nhận xét (Nguyễn Văn Thuân):* Các bạn có lời giải tốt đến từ Vĩnh Phúc, Hà Nội, Bắc Giang, Hà Nam, Hải Dương, Bình Định, Quảng Ngãi.

---

### Đọc lại cho đúng

Lời giải **L2/368** (tr. 27, số 372 tháng 6/2008) có nhầm lẫn từ dòng 10↓, xin đính chính lại:

- Tại điểm $A$, bán kính cong nhỏ nhất $R_{\min} = \dfrac{b^2}{a}$ nên gia tốc pháp tuyến lớn nhất $a_{\max} = \dfrac{v^2}{R_{\min}} = \dfrac{a}{b^2}v^2 = 5\,\text{m/s}^2$.
- Tại điểm $B$, bán kính cong lớn nhất $R_{\max} = \dfrac{a^2}{b}$ nên gia tốc nhỏ nhất $a_{\min} = \dfrac{v^2}{R_{\max}} = \dfrac{b}{a^2}v^2 = 0{,}625\,\text{m/s}^2$.
- Lực ma sát nghỉ tạo ra gia tốc pháp tuyến: $F_{\max} = m a_{\max} = m\dfrac{a}{b^2}v^2 \le kmg \Rightarrow k \ge \dfrac{a v^2}{b^2 g} = 0{,}5$. Vậy nếu hệ số ma sát $k \ge 0{,}5$ thì ôtô không bị trượt khi chạy theo elip. — *THTT*
