---
layout: thtt_article
title: "Giải bài kì trước (Các bài của số 426)"
slug: "10-giai-bai-ky-truoc-426"
section: "Giải bài kì trước"
author: "Việt Hải, Nguyễn Xuân Bình, Trần Hữu Nam, Phạm Thị Bạch Ngọc, Hồ Quang Vinh, Phùng Hạnh Giang, Nguyễn Anh Dũng, Nguyễn Thanh Hồng, Đặng Hùng Thắng, Nguyễn Văn Mậu, Nguyễn Minh Đức, Nguyễn Minh Hà, Nguyễn Xuân Quang, Nguyễn Văn Thuận"
issue: 430
month: "04"
year: 2013
magazine_pages: "18–26"
pages: "18–26"
lang: vi
permalink: /thtt/430/10-giai-bai-ky-truoc-426/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/430/photos/header-giai-bai-ky-truoc.webp' | relative_url }}" alt="Giải bài kì trước">
</figure>

### Bài T1/426

*Chứng minh rằng với mỗi số tự nhiên $n > 4$ thì tồn tại cặp số tự nhiên $x, y$ với $\dfrac{n}{2} \le x < n$ và $\dfrac{n}{2} \le y < n$, thỏa mãn $x^2 - y$ chia hết cho $n$.*

**Lời giải.** Đặt điều kiện $\dfrac{n}{2} \le x < n$ và $\dfrac{n}{2} \le y < n$ là $(*)$. Xét ba trường hợp:

- Với $5 \le n \le 8$: chọn $y = 4$ và $x = n - 2$. Cả $x, y$ thỏa $(*)$ và $x^2 - y = (n - 2)^2 - 4 = n(n - 4) \mathrel{\vdots} n$.
- Với $n = 9$: chọn $x = 5, y = 7$, ta có $x^2 - y = 18 \mathrel{\vdots} 9$.
- Với $n \ge 10$: tồn tại số chính phương $k^2$ sao cho $k^2 + 1 \le n \le (k + 1)^2$ ($k \ge 3$). Do $2k < k^2 < n$ nên $k < \dfrac{n}{2}$. Chọn $y = k^2$ và $x = n - k$. Khi đó $\dfrac{n}{2} < n - k < n$, $y < n$ và $2y - n \ge 2k^2 - (k + 1)^2 = k(k - 2) - 1 > 0 \Rightarrow y \ge \dfrac{n}{2}$. Hơn nữa $x^2 - y = (n - k)^2 - k^2 = n(n - 2k) \mathrel{\vdots} n$. $\blacksquare$

*Nhận xét (Việt Hải):* Tuyên dương các bạn có lời giải đúng ở Vĩnh Phúc (THCS Yên Lạc).

### Bài T2/426

*Cho tam giác $ABC$ vuông cân tại $A$. Trên tia $AC$ lấy hai điểm $E$ và $F$ sao cho $\widehat{ABE} = 15^\circ$ và $CE = CF$. Tính số đo góc $CBF$.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/430/figures/fig-10-t2.svg' | relative_url }}" alt="Hình vẽ Bài T2/426">
</figure>

Trên nửa mặt phẳng bờ $BE$ chứa $F$, dựng tam giác đều $BED$. Ta có $\widehat{EBC} = 45^\circ - 15^\circ = 30^\circ \Rightarrow \widehat{CBD} = 30^\circ$. Suy ra $BC$ là phân giác $\widehat{EBD}$, nên $CD = CE = CF$, do đó $\triangle DEF$ vuông cân tại $D$. Lại có $\widehat{DEF} = 180^\circ - 75^\circ - 60^\circ = 45^\circ$, suy ra $BC \parallel DF$ (vì $\widehat{BCA} = \widehat{DFE} = 45^\circ$). Tam giác $DBF$ cân tại $D$ ($DB = DE = DF$) với $\widehat{BDF} = 60^\circ + 90^\circ = 150^\circ$, nên $\widehat{DFB} = \widehat{DBF} = 15^\circ$, suy ra $\widehat{CBF} = \widehat{DFB} = 15^\circ$. $\blacksquare$

*Nhận xét (Nguyễn Xuân Bình):* Tuyên dương các bạn có lời giải ngắn gọn ở Phú Thọ, Thanh Hóa, Quảng Ngãi, Hà Tĩnh, Vĩnh Phúc.

### Bài T3/426

*Tìm nghiệm nguyên dương của phương trình $65(x^3y^3 + x^2 + y^2) = 81(xy^3 + 1)$.*

**Lời giải.** Phương trình tương đương với

$$65x^2(xy^3 + 1) + 65y^2 = 81(xy^3 + 1) \Leftrightarrow 65y^2 = (xy^3 + 1)(81 - 65x^2).$$

Vì $x, y \in \mathbb{N}^*$ nên $81 - 65x^2 > 0 \Leftrightarrow x^2 < \dfrac{81}{65} \Rightarrow x = 1$. Thay $x = 1$ thu được

$$16y^3 - 65y^2 + 16 = 0 \Leftrightarrow (y - 4)(16y^2 - y - 4) = 0 \Leftrightarrow y = 4.$$

Vậy nghiệm nguyên dương duy nhất là $(x; y) = (1; 4)$. $\blacksquare$

*Nhận xét (Trần Hữu Nam):* Có thể giải bằng liên phân số: $x^2 + \dfrac{1}{xy + \dfrac{1}{y^2}} = 1 + \dfrac{1}{4 + \dfrac{1}{16}}$. Tuyên dương các bạn ở Phú Thọ, Vĩnh Phúc, Bắc Ninh, Hà Nội, Thanh Hóa, Nghệ An, Hà Tĩnh, Phú Yên, Quảng Ngãi.

### Bài T4/426

*Giải hệ phương trình*

$$\begin{cases} 9x^2 + 9xy + 5x - 4y + 9\sqrt{y} = 7 \\ \sqrt{x - y + 2} + 1 = 9(x - y)^2 + \sqrt{7x - 7y}. \end{cases}$$

**Lời giải.** Điều kiện $x \ge y \ge 0$. Đặt $t = x - y \ge 0$, PT thứ hai trở thành

$$9t^2 - 1 + \sqrt{7t} - \sqrt{t + 2} = 0 \Leftrightarrow (3t - 1)\left(3t + 1 + \frac{2}{\sqrt{7t} + \sqrt{t + 2}}\right) = 0 \Leftrightarrow t = \frac{1}{3}.$$

Suy ra $y = x - \dfrac{1}{3}$. Thế vào PT thứ nhất:

$$18x^2 - 8x + 6x - \frac{8}{3} + 9\sqrt{x - \frac{1}{3}} - 3 = 0 \Leftrightarrow (9x - 4)\left(2x + \frac{2}{3} + \frac{3}{\sqrt{9x - 3} + 1}\right) = 0.$$

Vì $x \ge \dfrac{1}{3}$ nên nhân tử thứ hai dương, suy ra $x = \dfrac{4}{9}$, $y = \dfrac{1}{9}$. Hệ có nghiệm duy nhất $(x; y) = \left(\dfrac{4}{9}; \dfrac{1}{9}\right)$. $\blacksquare$

*Nhận xét (Phạm Thị Bạch Ngọc):* Tuyên dương các bạn có lời giải tốt ở Phú Thọ, Vĩnh Phúc, Nam Định, Nghệ An, Hà Tĩnh, Hà Nam, Thanh Hóa, Quảng Ngãi, TP. Hồ Chí Minh, Đồng Nai, Bến Tre, Trà Vinh.

### Bài T5/426

*Cho tam giác $ABC$ cân tại $A$ có góc $BAC$ tù. Trên cạnh $AB$ có điểm $D$ sao cho $BC = CD\sqrt{2}$. Qua $D$ vẽ đường thẳng vuông góc với $AB$ cắt $CA$ tại $E$. Chứng minh đường thẳng $CD$ đi qua trung điểm của $BE$.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/430/figures/fig-10-t5.svg' | relative_url }}" alt="Hình vẽ Bài T5/426">
</figure>

Trên cùng nửa mặt phẳng bờ $BC$ chứa $A$, dựng $\triangle IBC$ vuông cân tại $I$. Kẻ $BJ \perp CE$ và gọi $K = CD \cap BE$. Vì $\triangle ABC$ cân tại $A$ và $\triangle IBC$ vuông cân tại $I$ nên $IA$ là phân giác $\widehat{BIC}$. Tứ giác $CIJB$ nội tiếp nên $\widehat{IJC} = \widehat{IBC} = \widehat{CIA} = 45^\circ$. Suy ra $\triangle CAI \backsim \triangle CIJ$ (g.g) $\Rightarrow CI^2 = CA \cdot CJ$. Do $CD = CI = \dfrac{BC\sqrt{2}}{2}$ nên $CD^2 = CA \cdot CJ$, suy ra $\triangle CAD \backsim \triangle CDJ$ (c.g.c) $\Rightarrow \widehat{CJD} = \widehat{ADC} = \widehat{BDK}$. Lại có tứ giác $BDJE$ nội tiếp nên $\widehat{CJD} = \widehat{DBE}$. Vậy $\widehat{BDK} = \widehat{DBK}$, tức $\triangle KBD$ cân tại $K$. Kết hợp $ED \perp AB$ suy ra $K$ là trung điểm $BE$. $\blacksquare$

*Nhận xét (Hồ Quang Vinh):* Tuyên dương các bạn ở Hà Nam, Thanh Hóa, TP. Hồ Chí Minh.

### Bài T6/426

*Cho $S = \sqrt{2} + \sqrt[3]{\dfrac{3}{2}} + \sqrt[4]{\dfrac{4}{3}} + \dots + \sqrt[2013]{\dfrac{2013}{2012}}$. Tìm phần nguyên của $S$.*

**Lời giải.** Tổng $S$ gồm 2012 số hạng đều lớn hơn 1 nên $S > 2012$. Áp dụng BĐT Cauchy cho $k + 1$ số dương $\dfrac{k + 1}{k}, 1, \dots, 1$ ($k$ số $1$):

$$\sqrt[k+1]{\frac{k + 1}{k}} < \frac{1}{k + 1}\left(\frac{k + 1}{k} + k\right) = 1 + \frac{1}{k(k + 1)} = 1 + \frac{1}{k} - \frac{1}{k + 1}.$$

Cho $k = 1, 2, \dots, 2012$ rồi cộng theo vế:

$$S < 2012 + 1 - \frac{1}{2013} < 2013.$$

Vậy $2012 < S < 2013$, suy ra $[S] = 2012$. $\blacksquare$

*Nhận xét (Phùng Hạnh Giang):* Bài toán cơ bản, nhiều bạn mở rộng cho $n$ số hạng tổng quát $[S_n] = n$. Tuyên dương đông đảo bạn đọc trên cả nước.

### Bài T7/426

*Giả sử $a, b, c$ là độ dài ba cạnh của một tam giác. Chứng minh rằng*

$$\sqrt{(a + b - c)(b + c - a)(c + a - b)} \le \frac{3\sqrt{3}abc}{(a + b + c)\sqrt{a + b + c}}.$$

**Lời giải.** Gọi $p, S, R$ là nửa chu vi, diện tích và bán kính đường tròn ngoại tiếp tam giác $ABC$. BĐT cần chứng minh tương đương với

$$4(a + b + c)\sqrt{p(p - a)(p - b)(p - c)} \le 3\sqrt{3}abc \Leftrightarrow 4(a + b + c)S \le 3\sqrt{3} \cdot 4RS \Leftrightarrow \sin A + \sin B + \sin C \le \frac{3\sqrt{3}}{2}.$$

Với $x, y \in (0; \pi)$ ta có $\sin x + \sin y = 2\sin\dfrac{x + y}{2}\cos\dfrac{x - y}{2} \le 2\sin\dfrac{x + y}{2}$, suy ra

$$\sin A + \sin B + \sin C + \sin\frac{\pi}{3} \le 2\left(\sin\frac{A + B}{2} + \sin\frac{C + \frac{\pi}{3}}{2}\right) \le 4\sin\frac{\pi}{3},$$

dẫn đến $\sin A + \sin B + \sin C \le \dfrac{3\sqrt{3}}{2}$. Đẳng thức xảy ra khi và chỉ khi tam giác $ABC$ đều. $\blacksquare$

*Nhận xét (Nguyễn Anh Dũng):* Tuyên dương các bạn có lời giải tốt ở Hưng Yên, Thái Nguyên, Hà Nam, Hòa Bình, Bắc Ninh, Nghệ An, Quảng Bình.

### Bài T8/426

*Cho tứ diện $ABCD$ có $AB, AC, AD$ đôi một vuông góc, $AB = 4, AC = 8, AD = 12$. Điểm $M$ di động trong không gian. Tìm giá trị nhỏ nhất của $P = \sqrt{7}MA + \sqrt{11}MB + \sqrt{23}MC + \sqrt{43}MD$.*

**Lời giải.** Chọn hệ trục $Oxyz$ với $O \equiv A$, $B(4; 0; 0)$, $C(0; 8; 0)$, $D(0; 0; 12)$. Trọng tâm $G(1; 2; 3)$ có $GA = \sqrt{14}$, $GB = \sqrt{22}$, $GC = \sqrt{46}$, $GD = \sqrt{86}$. Khi đó

$$\begin{aligned}
\sqrt{2}P &= GA \cdot MA + GB \cdot MB + GC \cdot MC + GD \cdot MD \\
&\ge \overrightarrow{GA} \cdot \overrightarrow{MA} + \overrightarrow{GB} \cdot \overrightarrow{MB} + \overrightarrow{GC} \cdot \overrightarrow{MC} + \overrightarrow{GD} \cdot \overrightarrow{MD} \\
&= \overrightarrow{MG}(\overrightarrow{GA} + \overrightarrow{GB} + \overrightarrow{GC} + \overrightarrow{GD}) + GA^2 + GB^2 + GC^2 + GD^2 = 168.
\end{aligned}$$

Suy ra $P \ge 84\sqrt{2}$. Đẳng thức xảy ra khi $M \equiv G$. Vậy $\min P = 84\sqrt{2}$. $\blacksquare$

*Nhận xét (Nguyễn Thanh Hồng):* Tuyên dương 4 bạn có lời giải đúng ở Hưng Yên và Thái Bình.

### Bài T9/426

*Cho dãy số nguyên dương $(a_n)$ với $a_1 = 1, a_2 = 2$ và $a_{n+2} = 4a_{n+1} + a_n$ ($n \ge 1$). Chứng minh:*
*1) $a_n a_{n+2} + (-1)^n \cdot 5$ luôn là số chính phương với mọi $n \ge 1$.*
*2) Phương trình $x^2 - 4xy - y^2 = 5$ có vô số nghiệm nguyên dương.*

**Lời giải.** *(Theo bạn Huỳnh Bảo Trung, 11/1, THPT chuyên Nguyễn Bỉnh Khiêm, Quảng Nam)*

1) Ta có $a_{n+1}^2 - a_n a_{n+2} = a_{n+1}(a_{n+1} - 4a_n) - a_n^2 = -(a_n^2 - a_{n-1}a_{n+1}) = \dots = (-1)^{n-1}(a_2^2 - a_1 a_3)$. Với $a_3 = 9$, ta được $a_{n+1}^2 - a_n a_{n+2} = (-1)^n \cdot 5$, tức $a_n a_{n+2} + (-1)^n \cdot 5 = a_{n+1}^2$.

2) Từ câu 1 suy ra $a_{n+1}^2 - 4a_n a_{n+1} - a_n^2 = (-1)^n \cdot 5 \Rightarrow a_{2k+1}^2 - 4a_{2k}a_{2k+1} - a_{2k}^2 = 5$, $\forall k \in \mathbb{N}^*$. Vì $(a_n)$ tăng nên có vô số nghiệm nguyên dương $(a_{2k+1}, a_{2k})$. $\blacksquare$

*Nhận xét (Đặng Hùng Thắng):* Tuyên dương các bạn ở Cà Mau, Đồng Nai, Thái Bình, Nghệ An, Bắc Ninh, Quảng Bình, Hưng Yên, Quảng Ngãi, Long An.

### Bài T10/426

*Cho $a \in (0; 1)$ và số phức $b$ thỏa mãn $|b| < 1$. Chứng minh $|b| + \left|\dfrac{a - b}{1 - ab}\right| \ge a$.*

**Lời giải.** Với $b = \alpha + i\beta$, $|b|^2 = b\bar{b}$, ta có

$$\left|\frac{a - b}{1 - ab}\right|^2 = \frac{(a - b)(a - \bar{b})}{(1 - ab)(1 - a\bar{b})} = 1 - \frac{(1 - a^2)(1 - |b|^2)}{|1 - ab|^2}.$$

Do $|1 - ab|^2 \ge (1 - a|b|)^2$ (vì $|1 - ab|^2 - (1 - a|b|)^2 = 2a(|b| - \alpha) \ge 0$), suy ra

$$\left|\frac{a - b}{1 - ab}\right|^2 \ge 1 - \frac{(1 - a^2)(1 - |b|^2)}{(1 - a|b|)^2} = \left(\frac{a - |b|}{1 - a|b|}\right)^2 \Rightarrow \left|\frac{a - b}{1 - ab}\right| \ge \frac{|a - |b||}{1 - a|b|} \ge a - |b|,$$

tức $|b| + \left|\dfrac{a - b}{1 - ab}\right| \ge a$. Đẳng thức xảy ra khi $b = 0$ hoặc $b = a$. $\blacksquare$

*Nhận xét (Nguyễn Văn Mậu):* Tuyên dương các bạn xử lí đúng trường hợp $b$ phức ở Hải Dương, Hà Nam, Nam Định, Thái Bình.

### Bài T11/426

*Cho $0 < \alpha < \dfrac{\pi}{2}$. Chứng minh $(\cot\alpha)^{\cos 2\alpha} \ge \dfrac{1}{\sin 2\alpha}$.*

**Lời giải.** Đặt $a = \cos^2\alpha$, $b = \sin^2\alpha$ ($a, b > 0, a + b = 1$). BĐT cần chứng minh tương đương với

$$2(\cos\alpha)^{2\cos^2\alpha}(\sin\alpha)^{2\sin^2\alpha} \ge 1 \Leftrightarrow 2(\cos^2\alpha)^{1 - \sin^2\alpha}(\sin^2\alpha)^{1 - \cos^2\alpha} \ge 1 \Leftrightarrow 2ab \ge a^b b^a. \tag{1}$$

Với $k, m \in \mathbb{N}^*$, $n = k + m$, theo BĐT Cauchy có $\dfrac{k}{n}a + \dfrac{m}{n}b \ge a^{k/n} b^{m/n}$. Chuyển qua giới hạn thu được BĐT Cauchy suy rộng $xa + yb \ge a^x b^y$ với mọi $x, y > 0, x + y = 1$. Chọn $x = b, y = a$ ta được $2ab \ge a^b b^a$. Đẳng thức xảy ra khi $\alpha = \dfrac{\pi}{4}$. $\blacksquare$

*Nhận xét (Nguyễn Minh Đức):* Tuyên dương các bạn có lời giải đúng ở Hòa Bình, Thái Nguyên, Hưng Yên, Nam Định, Thái Bình, Nghệ An, Hà Tĩnh, Quảng Bình, Đăk Lăk, Quảng Ngãi, Phú Yên.

### Bài T12/426

*Cho tứ diện $ABCD$ nội tiếp mặt cầu $(O)$. Điểm $G$ không thuộc các mặt phẳng $(BCD), (CDA), (DAB), (ABC)$ và mặt cầu $(O)$. Gọi $X, Y, Z, T$ lần lượt là tâm mặt cầu ngoại tiếp $GBCD, GCDA, GDAB, GABC$. Chứng minh $G$ là trọng tâm tứ diện $ABCD$ khi và chỉ khi $O$ là trọng tâm tứ diện $XYZT$.*

**Lời giải.** Sử dụng hai bổ đề:

- *Bổ đề 1:* Nếu mặt cầu nội tiếp $(I)$ của tứ diện $ABCD$ tiếp xúc với các mặt $(BCD), (CDA), (DAB), (ABC)$ tại $X, Y, Z, T$ thì $S_A\overrightarrow{IX} + S_B\overrightarrow{IY} + S_C\overrightarrow{IZ} + S_D\overrightarrow{IT} = \vec{0}$.
- *Bổ đề 2:* Nếu $G, G'$ là trọng tâm các tứ diện $ABCD, A'B'C'D'$ thì $A'G', B'G', C'G', D'G'$ lần lượt vuông góc với $(BCD), (CDA), (DAB), (ABC)$ khi và chỉ khi $AG, BG, CG, DG$ lần lượt vuông góc với $(B'C'D'), (C'D'A'), (D'A'B'), (A'B'C')$.

*Chứng minh chiều thuận Bổ đề 2:* Từ $\overrightarrow{G'A'} + \overrightarrow{G'B'} + \overrightarrow{G'C'} + \overrightarrow{G'D'} = \vec{0}$ và Bổ đề 1 suy ra $\dfrac{G'A'}{S_A} = \dfrac{G'B'}{S_B} = \dfrac{G'C'}{S_C} = \dfrac{G'D'}{S_D} = k$. Khi đó $\overrightarrow{AG} \cdot \overrightarrow{B'C'} = \dfrac{1}{4}(\overrightarrow{AC} \cdot \overrightarrow{G'C'} - \overrightarrow{AB} \cdot \overrightarrow{G'B'}) = \dfrac{k}{4}(S_C h_C - S_B h_B) = \dfrac{k}{4}(3V - 3V) = 0 \Rightarrow AG \perp B'C'$. Tương tự $AG \perp B'D'$, nên $AG \perp (B'C'D')$.

*Áp dụng vào bài toán:* Vì $X, Y, Z, T$ là tâm mặt cầu ngoại tiếp các tứ diện $GBCD, \dots$ nên $AG, BG, CG, DG$ lần lượt vuông góc với $(YZT), (ZTX), (TXY), (XYZ)$ $(*)$; còn $XO, YO, ZO, TO$ lần lượt vuông góc với $(BCD), (CDA), (DAB), (ABC)$ $(**)$. Áp dụng Bổ đề 2 cho cặp tứ diện $ABCD$ và $XYZT$ từ $(*)$ và $(**)$ suy ra ngay điều kiện cần và đủ. $\blacksquare$

*Nhận xét (Nguyễn Minh Hà):* Bài toán khó, không có bạn nào gửi lời giải.

### Bài L1/426

*Cốc 1 đựng $M\text{ g}$ nước đường nồng độ $a\%$ ở $T = 45^\circ\text{C}$, cốc 2 đựng $m\text{ g}$ nước tinh khiết ở $t = 5^\circ\text{C}$. Đổ $n\text{ g}$ từ cốc 1 sang cốc 2, khuấy đều rồi đổ $n\text{ g}$ từ cốc 2 sang cốc 1. Kết quả hiệu nhiệt độ $\Delta t = 15^\circ\text{C}$ và nồng độ cốc 1 gấp $k = 2{,}5$ lần cốc 2. Tìm $x = \dfrac{n}{M}$ và $y = \dfrac{n}{m}$; xét chiều biến thiên chênh lệch nồng độ và nhiệt độ khi tăng $n$.*

**Lời giải.**

- Lần 1 (nhiệt độ cân bằng $t_2$): $nc_0(45 - t_2) = mc_0(t_2 - 5) \Rightarrow y = \dfrac{n}{m} = \dfrac{t_2 - 5}{45 - t_2}$ (1).
- Lần 2 (nhiệt độ cân bằng $t_1$): $nc_0(t_1 - t_2) = (M - n)c_0(45 - t_1)$ (2). Với $t_1 - t_2 = 15$ (3), rút ra $x = \dfrac{n}{M} = \dfrac{30 - t_2}{45 - t_2}$ (4).
- Nồng độ sau 2 lần đổ: $N_2 = \dfrac{ya}{y + 1}$, $N_1 = a - ax + xN_2$. Điều kiện $N_1 = 2{,}5 N_2$ cho $1{,}5y = 1 - x$ (8).

Giải hệ (1), (4), (8) tìm được $x = \dfrac{1}{2}$; $y = \dfrac{1}{3}$; $t_2 = 15^\circ\text{C}$. Khi $n$ tăng thì hiệu nhiệt độ và chênh lệch nồng độ giữa hai cốc đều giảm. $\blacksquare$

*Nhận xét (Nguyễn Xuân Quang):* Tuyên dương các bạn ở Nam Định, Hưng Yên, Vĩnh Phúc.

### Bài L2/426

*Thuyền và người khối lượng $M$ đứng yên trên sông, mang hai viên đá $m_1, m_2$ với $M = 6m_1 = 12m_2$. Ném đá về phía sau với vận tốc $v_t$ so với thuyền. Tính vận tốc thuyền nếu ném: a) đồng thời; b) $m_1$ trước, $m_2$ sau; c) $m_2$ trước, $m_1$ sau.*

**Lời giải.** Ta có $M = 12m_2$, $m_1 = 2m_2$, động lượng ban đầu $P_0 = 0$.

a) Ném đồng thời: $P = MV + (m_1 + m_2)(v_t + V) = 0 \Rightarrow V = -\dfrac{3v_t}{15} = -0{,}2v_t$ (ngược chiều $\vec{v}_t$).

b) Ném $m_1$ trước: $V = -\dfrac{m_1 v_t}{M + m_1 + m_2}$. Ném tiếp $m_2$: bảo toàn động lượng cho

$$V' = -\frac{v_t}{M + m_1 + m_2}\left(m_1 + m_2 + \frac{m_1 m_2}{M + m_2}\right) = -\frac{41}{195}v_t.$$

c) Ném $m_2$ trước, $m_1$ sau (đổi vai trò $m_1, m_2$):

$$V'' = -\frac{v_t}{M + m_1 + m_2}\left(m_2 + m_1 + \frac{m_2 m_1}{M + m_1}\right) = -\frac{22}{105}v_t.$$

*Nhận xét (Nguyễn Văn Thuận):* Tuyên dương các bạn có lời giải tốt ở Nghệ An, Ninh Bình, Thanh Hóa, Hưng Yên, Hà Tĩnh.
