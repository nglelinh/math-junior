---
layout: thtt_article
title: "Giải bài Cuộc thi kỉ niệm 40 năm Tạp chí Toán học và Tuổi trẻ"
slug: "11-cuoc-thi-ki-niem-40-nam-tap-chi-thtt"
section: "Cuộc thi kỉ niệm 40 năm THTT"
author: "Việt Hải, Vũ Kim Thủy, Đặng Hùng Thắng, Nguyễn Minh Hà"
issue: 328
month: "10"
year: 2004
magazine_pages: "20–21 & 23"
pages: "20–21, 23"
lang: vi
permalink: /thtt/328/11-cuoc-thi-ki-niem-40-nam-tap-chi-thtt/
---

### Bài T7/THCS

*Cho các số thực dương $a, b, c$ thỏa mãn điều kiện*

$$6\left(\frac{1}{a^2} + \frac{1}{b^2} + \frac{1}{c^2}\right) \le 1 + \frac{1}{a} + \frac{1}{b} + \frac{1}{c}.$$

*Chứng minh rằng:*

$$\frac{1}{10a + b + c} + \frac{1}{a + 10b + c} + \frac{1}{a + b + 10c} \le \frac{1}{12}.$$

**Lời giải.** Từ $\left(\dfrac{1}{a} - \dfrac{1}{3}\right)^2 + \left(\dfrac{1}{b} - \dfrac{1}{3}\right)^2 + \left(\dfrac{1}{c} - \dfrac{1}{3}\right)^2 \ge 0$ có:

$$6\left(\frac{1}{a^2} + \frac{1}{b^2} + \frac{1}{c^2}\right) \ge 4\left(\frac{1}{a} + \frac{1}{b} + \frac{1}{c}\right) - 2.$$

Từ đó và giả thiết $6\left(\dfrac{1}{a^2} + \dfrac{1}{b^2} + \dfrac{1}{c^2}\right) \le 1 + \dfrac{1}{a} + \dfrac{1}{b} + \dfrac{1}{c}$ suy ra $4\left(\dfrac{1}{a} + \dfrac{1}{b} + \dfrac{1}{c}\right) \le \dfrac{1}{a} + \dfrac{1}{b} + \dfrac{1}{c} + 3$ hay $\dfrac{1}{a} + \dfrac{1}{b} + \dfrac{1}{c} \le 1$ (1).

Từ (1) và BĐT $(a + b + c)\left(\dfrac{1}{a} + \dfrac{1}{b} + \dfrac{1}{c}\right) \ge 9$ ta có $a + b + c \ge 9$ (2).

Sử dụng BĐT $\dfrac{4}{x + y} \le \dfrac{1}{x} + \dfrac{1}{y}$ ta có:

$$\frac{4}{10a + b + c} = \frac{4}{6a + (4a + b + c)} \le \frac{1}{6a} + \frac{1}{3a + (a + b + c)} \le \frac{1}{6a} + \frac{1}{12a} + \frac{1}{4(a + b + c)}$$
$$\implies \frac{1}{10a + b + c} \le \frac{1}{16a} + \frac{1}{16(a + b + c)}.$$

Tương tự có $\dfrac{1}{a + 10b + c} \le \dfrac{1}{16b} + \dfrac{1}{16(a + b + c)}$ và $\dfrac{1}{a + b + 10c} \le \dfrac{1}{16c} + \dfrac{1}{16(a + b + c)}$. Cộng theo từng vế ba BĐT trên có:

$$M = \frac{1}{10a + b + c} + \frac{1}{a + 10b + c} + \frac{1}{a + b + 10c} \le \frac{1}{16}\left(\frac{1}{a} + \frac{1}{b} + \frac{1}{c}\right) + \frac{3}{16(a + b + c)}.$$

Áp dụng (1), (2) vào BĐT trên được $M \le \dfrac{1}{16} + \dfrac{3}{16 \cdot 9} \Rightarrow M \le \dfrac{1}{12}$. Đẳng thức xảy ra khi và chỉ khi $a = b = c = 3$.

*Nhận xét.* Có thể dùng BĐT Bu-nhi-a-cốp-xki cho 12 cặp số: $(10a + b + c)\left(\dfrac{10}{a} + \dfrac{1}{b} + \dfrac{1}{c}\right) \ge 144$.

*Việt Hải*

---

### Bài T8/THCS

*Cho tam giác $ABC$ vuông tại $A$ với $\widehat{ABC} = 60^\circ$. Một đường thẳng đi qua $B$ cắt đường thẳng $AC$ tại $D$ và cắt đường tròn tâm $A$ bán kính $AC$ tại $E$ và $F$. Chứng minh rằng:*

$$\left|\frac{1}{BE} - \frac{1}{BF}\right| = \frac{1}{BD}.$$

**Lời giải.** Ta cần chứng minh $\dfrac{|BF - BE|}{BE \times BF} = \dfrac{1}{BD}$ (1).

Vì $AB < AC$ nên $B$ nằm trong đường tròn tâm $A$ bán kính $AC$. Nếu $BE = BF$ thì $EF \perp AB$ nên $EF \parallel AC$ (trái giả thiết). Giả sử $BF > BE$ (nếu trái lại chỉ cần thay đổi chữ $E$ và $F$).

Lấy điểm $K$ trên tia $FB$ sao cho $FK = BE$. Ta có $BF - BE = BK$ và $AK = AB$. Khi đó (1) trở thành $BE \times BF = BD \times BK$ (2).

Gọi $M$ là trung điểm của $BC$, $BC$ cắt đường tròn tại $P$, $CA$ cắt đường tròn tại $G$. Từ giả thiết có $\widehat{APC} = \widehat{ACP} = 30^\circ$, $\widehat{ABC} = 60^\circ = \widehat{APB} + \widehat{BAP}$, suy ra $\widehat{APC} = \widehat{BAP} = 30^\circ$. Dễ thấy $AM = BM = CM = AB = AK = BP$ nên $B, M, K$ nằm trên đường tròn tâm $A$ (3).

Để chứng minh (2), xét các trường hợp:

1. Nếu $D$ trùng với $C$ thì $EF$ trùng với $PC$ và $BD = BC$ nên (2) trở thành $BP \times BC = BC \times BK$ mà theo (3), $CM = BP$, điểm $K$ trùng với $M$ nên (2) được chứng minh. Nếu $D$ trùng $G$ thì chứng minh tương tự.
2. Nếu $D$ nằm trong đoạn $CG$. Ta thấy $\triangle BEP \sim \triangle BCF$. Suy ra $\dfrac{BE}{BP} = \dfrac{BC}{BF}$ hay $BE \times BF = BC \times BP$. Từ (3), $BP = BM$ nên (2) $\iff BC \times BM = BD \times BK$ (4).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/328/figures/ct40-t8-thcs-h1.svg' | relative_url }}" alt="Hình 1 bài T8/THCS — Trường hợp D nằm trong đoạn CG">
  <figcaption>Trường hợp D nằm trong đoạn CG</figcaption>
</figure>

Xét $\triangle ABE$ và $\triangle ABF$ có $AB$ chung, $AE = AF$ và $BF > BE$ nên $\widehat{BAF} > \widehat{BAE}$ hay $\widehat{ABF} < \widehat{ABE}$ (5). Vì $\widehat{BAD} = 90^\circ$ nên $B, E$ nằm cùng phía, $B, F$ khác phía đối với $CG$. Ta có $\widehat{BKM} = \dfrac{1}{2}\widehat{BAM} = 30^\circ = \widehat{BCA}$ nên $\triangle BKM \sim \triangle BCD$. Suy ra $\dfrac{BM}{BK} = \dfrac{BD}{BC}$, tức có (4) nghĩa là có (1).

3. Nếu $D$ nằm ngoài đoạn $CG$. Tương tự như trên có (5) và cần chứng minh (4). Từ (5) suy ra $F$ nằm giữa $B$ và $D$. Ta có $\widehat{BKM} = \widehat{BCD}$ (cùng bằng hoặc cùng bù với $\dfrac{1}{2}\widehat{BAM}$) nên $\triangle BKM \sim \triangle BCD$, suy ra $\dfrac{BM}{BK} = \dfrac{BD}{BC}$ tức là có (4), suy ra (1).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/328/figures/ct40-t8-thcs-h2.svg' | relative_url }}" alt="Hình 2 bài T8/THCS — Trường hợp D nằm ngoài đoạn CG">
  <figcaption>Trường hợp D nằm ngoài đoạn CG</figcaption>
</figure>

*Vũ Kim Thủy*

---

### Bài T7/THPT

*Tìm số thực $c$ lớn nhất thỏa mãn điều kiện: với mọi cặp số nguyên dương $m, n$ luôn tìm được số thực $x$ sao cho $\sin(mx) + \sin(nx) \ge c$.*

**Lời giải.** Với mỗi cặp số nguyên dương $(m, n)$ đặt $f(m, n) = \displaystyle\max_{x \in \mathbb{R}}(\sin(mx) + \sin(nx))$. Dễ thấy $f(m, n) = f\left(\frac{m}{d}, \frac{n}{d}\right)$ nếu $(m, n) = d$ nên ta có thể giả thiết $(m, n) = 1$ và $m \ge n$.

- *Nhận xét 1:* $f(m, n) \ge 1 + \cos\left(\dfrac{\pi}{m}\right)$.
  *Chứng minh:* Do $(m, n) = 1$ nên với mọi số nguyên $s$ tồn tại $k, q \in \mathbb{Z}$ sao cho $s = qm - kn$. Từ tính chất này, ta tìm được $k, q \in \mathbb{Z}$ sao cho $-2 - m + n \le 4s \le 2 - m + n$ hay $|m - n + 4(qm - kn)| \le 2$. Chọn $x = \dfrac{(4k + 1)\pi}{2m}$ thì $\sin(mx) = 1$ và $\sin(nx) = \cos\left(\dfrac{(m - n) + 4(qm - kn)}{2m}\pi\right) \ge \cos\left(\dfrac{\pi}{m}\right)$. Vậy $f(m, n) \ge 1 + \cos\left(\dfrac{\pi}{m}\right)$.
- *Nhận xét 2:* $f(3, 1) = \dfrac{8\sqrt{3}}{9}$.
  Thật vậy $\sin 3x + \sin x = 4\sin x - 4\sin^3 x \le 4\sqrt{\sin^2 x (1 - \sin^2 x)^2} = 8\sqrt{\sin^2 x \left(\frac{1 - \sin^2 x}{2}\right)\left(\frac{1 - \sin^2 x}{2}\right)} \le 8\sqrt{\left(\frac{1}{3}\right)^3} = \dfrac{8\sqrt{3}}{9}$. Đẳng thức xảy ra khi $\sin x = \dfrac{1}{\sqrt{3}}$.

Trở lại bài toán ta chứng minh $c = f(3, 1) = \dfrac{8\sqrt{3}}{9}$ là giá trị cần tìm. Thật vậy: Nếu $m \ge 4$ thì theo nhận xét 1, $f(m, n) \ge 1 + \cos\left(\dfrac{\pi}{4}\right) > c$. Lại có $f(3, 1) = \dfrac{8\sqrt{3}}{9} = c$, $f(3, 2) \ge \sin\dfrac{3\pi}{4} + \sin\dfrac{\pi}{2} > c$; $f(2, 1) \ge \sin\left(\dfrac{\pi}{2}\right) + \sin\left(\dfrac{\pi}{4}\right) > c$ và $f(1, 1) = 2 > c$.

*Đặng Hùng Thắng*

---

### Bài T8/THPT *(tr. 23)*

*Cho hình lập phương $ABCDA'B'C'D'$. Một mặt phẳng tiếp xúc với mặt cầu nội tiếp hình lập phương tại $Q$ và cắt các cạnh $AB, AD, A'B', A'D'$ của hình lập phương theo thứ tự tại $M, N, M', N'$. Chứng minh rằng $\widehat{MQN} + \widehat{M'QN'} = 90^\circ$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/328/figures/ct40-t8-thpt.svg' | relative_url }}" alt="Hình vẽ bài T8/THPT — Hình lập phương ABCDA'B'C'D' và điểm tiếp xúc Q">
  <figcaption>Hình bài T8/THPT</figcaption>
</figure>

**Lời giải.** Gọi $O, O', O_1, O_2$ là tâm của các hình vuông $ABCD, A'B'C'D', ABB'A', ADD'A'$. Dễ thấy $O, O', O_1, O_2$ là các tiếp điểm của mặt cầu nội tiếp hình lập phương với các mặt $(ABCD)$; $(A'B'C'D')$; $(ABB'A')$; $(ADD'A')$. Từ đó suy ra:

$$\begin{aligned}
2(\widehat{MQN} + \widehat{M'QN'}) &= (\widehat{MQN} + \widehat{M'QN'}) + (\widehat{MQN} + \widehat{M'QN'}) \\
&= \left[360^\circ - (\widehat{MQM'} + \widehat{NQN'})\right] + (\widehat{MON} + \widehat{M'O'N'}) \\
&= \left[360^\circ - (\widehat{MQM'} + \widehat{NQN'})\right] + \left[180^\circ - (\widehat{MOB} + \widehat{NOD})\right] + \left[180^\circ - (\widehat{M'O'B'} + \widehat{N'O'D'})\right] \\
&= 720^\circ - (\widehat{MO_1M'} + \widehat{NO_2N'}) - (\widehat{MO_1B} + \widehat{NO_2D}) - (\widehat{M'O_1B'} + \widehat{N'O_2D'}) \\
&= 720^\circ - (\widehat{MO_1M'} + \widehat{MO_1B} + \widehat{M'O_1B'}) - (\widehat{NO_2N'} + \widehat{NO_2D} + \widehat{N'O_2D'}) \\
&= 720^\circ - (360^\circ - \widehat{BO_1B'}) - (360^\circ - \widehat{DO_2D'}) \\
&= \widehat{BO_1B'} + \widehat{DO_2D'} = 90^\circ + 90^\circ = 180^\circ.
\end{aligned}$$

Suy ra $\widehat{MQN} + \widehat{M'QN'} = 90^\circ$.

*Nguyễn Minh Hà*

---

### ĐỌC LẠI CHO ĐÚNG *(tr. 23)*

1. Trên THTT số 327 tháng 9 năm 2004 trong lời giải bài T6/THPT, trang 22, cột trái dòng 10, 11, 12 dưới lên đã biến đổi nhầm, xin sửa lại như sau:

$$\sum_{i=1}^{n}(1 + \overrightarrow{MO}\cdot\overrightarrow{OA_i})(1 + \overrightarrow{MO}\cdot\overrightarrow{OA_{i+1}}) = n + MO^2 \cdot \sum_{i=1}^{n}\cos\left(\alpha + \frac{2(i - 1)\pi}{n}\right)\cos\left(\alpha + \frac{2i\pi}{n}\right)$$
$$= n + n \cdot \frac{MO^2}{2}\cos\frac{2\pi}{n} + \frac{MO^2}{2}\sum_{i=1}^{n}\cos\left(2\alpha + \frac{2(2i - 1)\pi}{n}\right) = n + n \cdot \frac{MO^2}{2}\cos\frac{2\pi}{n} \quad (1)$$

(với $\alpha = (\overrightarrow{OM}, \overrightarrow{OA_1})$).

2. Trong lời giải bài T2/322 THTT số 326 tháng 8 năm 2004 trang 14, cột phải dòng 17, 18 dưới lên có sự nhầm lẫn, xin sửa lại như sau: Trên tia $AM$ lấy $AD = 2AM$. Ta có $\triangle ABM = \triangle DCM$ (cgc) nên $AB = CD$ và $\widehat{BAM} = \widehat{CDM}$. Trong $\triangle ACD$ có $CD < AC$ nên $\widehat{CAD} < \widehat{CDA}$. Từ đó $\widehat{CAM} < \widehat{BAM}$. Vì $AB < AC$ thì $\widehat{ACM} < \widehat{ABM}$. Suy ra $\widehat{CAM} + \widehat{ACM} < \widehat{BAM} + \widehat{ABM}$ nên $\widehat{AMB} < \widehat{AMC}$. Thành thật xin lỗi tác giả và bạn đọc. *(THTT)*
