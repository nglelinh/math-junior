---
layout: thtt_article
title: "Giải bài kì trước (Các bài T1/253 – T10/253 và L1/253 – L2/253)"
slug: "03-giai-bai-ky-truoc-253"
section: "Giải bài kì trước"
author: "Nhiều tác giả"
issue: 257
month: "11"
year: 1998
magazine_pages: "4–14"
pages: "4–14"
lang: vi
permalink: /thtt/257/03-giai-bai-ky-truoc-253/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/257/photos/banner-giai-bai-ki-truoc.webp' | relative_url }}" alt="Chuyên mục Giải bài kì trước">
</figure>

## Bài T1/253

**Đề bài.** Tìm số nguyên dương $n$ bé nhất để $n^3 + 4n^2 - 20n - 48$ chia hết cho $125$.

**Lời giải.** Ta có:
$$A = n^3 + 4n^2 - 20n - 48 = (n - 4)(n + 2)(n + 6).$$
Thử với $n = 1, 2, 3$ ta thấy $A \not\vdots 125$.

Với $n = 4$ thì $A = 0$ chia hết cho $125$.

Thành thử số nguyên dương bé nhất cần tìm là $n = 4$.

**Nhận xét.** Đây là một bài toán dễ như nhiều bạn đã nhận xét. Một số bạn như *Nguyễn Văn Phúc* (8A, Vĩnh Tường, Vĩnh Phúc), *Nguyễn Trung Hòa* (9I, Nguyễn Chí Diểu, Thừa Thiên – Huế), *Doãn Hoan* (Thị trấn Ân Thi, Hưng Yên) đề nghị thêm điều kiện: *Tìm $n > 4$ nhỏ nhất để $A \vdots 125$*. Khi đó ta xét các trường hợp sau:
- Nếu $n \equiv 3 \pmod{5} \Rightarrow n - 4 \not\vdots 5,\; n + 6 \not\vdots 5 \Rightarrow n + 2 \vdots 125 \Rightarrow n$ nhỏ nhất là $123$.
- Nếu $n \equiv 4 \pmod{5} \Rightarrow n + 6 \vdots 5$ và $n + 2 \not\vdots 5$, do đó phải có $n + 6 \vdots 25$ hoặc $n - 4 \vdots 25 \Rightarrow n$ nhỏ nhất là $19$.

Các bạn tham gia giải bài này rất đông; một số bạn có lời giải tốt tiêu biểu: *Ngô Việt Dũng* (9B Hải Đình, Đồng Hới, Quảng Bình), *Nguyễn Hoàng Long* (9A THCS Hồng Bàng, Hải Phòng), *Nguyễn Tuấn Sơn* (8A PTCS Thị xã, Phú Thọ), *Nguyễn Anh Chiến* (8A THCS Dệt Việt Trì, Phú Thọ), *Đỗ Trung Tiến* (8C Hà Nội – Amsterdam, Hà Nội)...

*Đặng Hùng Thắng*

## Bài T2/253

**Đề bài.** Các số dương $x, y, z$ thỏa mãn: $x^2 + y^2 + z^2 = 1$. Chứng minh rằng:
$$\frac{x}{y^2 + z^2} + \frac{y}{z^2 + x^2} + \frac{z}{x^2 + y^2} \ge \frac{3\sqrt{3}}{2}.$$

**Lời giải** *(của Trần Tất Đạt, lớp 8/2 – THCS Nguyễn Khuyến, Đà Nẵng và nhiều bạn)*.

Từ giả thiết suy ra $0 < x, y, z < 1$. Áp dụng bất đẳng thức Cô-si cho $3$ số dương $2x^2;\; 1 - x^2;\; 1 - x^2$ ta có:
$$\frac{2x^2 + (1 - x^2) + (1 - x^2)}{3} \ge \sqrt[3]{2x^2(1 - x^2)^2}$$
$$\Rightarrow \frac{2}{3} \ge \sqrt[3]{2x^2(1 - x^2)^2} \Rightarrow x(1 - x^2) \le \frac{2}{3\sqrt{3}}$$
$$\Rightarrow \frac{x}{1 - x^2} \ge \frac{3\sqrt{3}}{2}x^2 \Rightarrow \frac{x}{y^2 + z^2} \ge \frac{3\sqrt{3}}{2}x^2. \tag{1}$$

Tương tự ta có:
$$\frac{y}{z^2 + x^2} \ge \frac{3\sqrt{3}}{2}y^2, \tag{2}$$
$$\frac{z}{x^2 + y^2} \ge \frac{3\sqrt{3}}{2}z^2. \tag{3}$$

Cộng từng vế của $(1), (2), (3)$ ta được:
$$\frac{x}{y^2 + z^2} + \frac{y}{z^2 + x^2} + \frac{z}{x^2 + y^2} \ge \frac{3\sqrt{3}}{2}(x^2 + y^2 + z^2) = \frac{3\sqrt{3}}{2} \quad (\text{đpcm}).$$

**Nhận xét.**
1. Đây là một bài toán quen thuộc đối với các bạn THPT (đã có trong đề 26, Bộ đề thi tuyển sinh vào ĐHCĐ). TH&TT muốn giới thiệu với các bạn THCS để các bạn có thể giải không dùng đến kiến thức về đạo hàm của các anh chị lớp 12; tuy nhiên rất nhiều bạn (kể cả lớp 7, 8, 9) đã "chơi" rất "ngon lành" bằng công cụ này! Nên khen hay nên chê những lời giải như vậy?
2. Một số bạn đã không dùng bất đẳng thức Cô-si để chứng minh $(1)$ mà biến đổi tương đương:
$$\frac{x}{1 - x^2} \ge \frac{3\sqrt{3}}{2}x^2 \Leftrightarrow 3\sqrt{3}x^3 - 3\sqrt{3}x + 2 \ge 0 \Leftrightarrow (\sqrt{3}x)^3 - 3(\sqrt{3}x) + 2 \ge 0 \Leftrightarrow (\sqrt{3}x - 1)^2(\sqrt{3}x + 2) \ge 0$$
(hiển nhiên đúng với $x \in (0;\, 1)$).
3. Một vài bạn sai lầm khi viết $\dfrac{x}{y^2 + z^2} \ge \dfrac{x}{2yz}$ (thực ra bất đẳng thức phải đổi chiều lại).
4. Có bạn dẫn đến $A \ge \dfrac{27}{2}xyz$ (với $A$ là vế trái của bất đẳng thức) rồi lí luận đẳng thức xảy ra khi $x = y = z = \dfrac{1}{\sqrt{3}}$ và suy ra $A \ge \dfrac{27}{2}\cdot\dfrac{1}{\sqrt{3}}\cdot\dfrac{1}{\sqrt{3}}\cdot\dfrac{1}{\sqrt{3}} = \dfrac{3\sqrt{3}}{2}$ (?!).
5. Rất nhiều bạn đã tổng quát hóa bài toán theo nhiều hướng:
   - a) Với $a_1, a_2, \dots, a_n$ là các số dương thỏa mãn $\sum_{i=1}^n a_i^{2k} = 1$ (hoặc $\sum_{i=1}^n a_i^2 = 1$ trong bản in, dạng tổng quát tương ứng) thì:
     $$\frac{a_1}{1 - a_1^{2k}} + \frac{a_2}{1 - a_2^{2k}} + \dots + \frac{a_n}{1 - a_n^{2k}} \ge \frac{2k + 1}{2k}\sqrt[2k]{2k + 1} \quad (k \in \mathbb{N}^*).$$
     Bạn *Lê Nguyên Minh* (9A, THCS Nhữ Bá Sỹ, Hoằng Hóa, Thanh Hóa) còn chỉ ra điều tổng quát này chính là bài T7/187.
   - b) Với $n + 1$ số dương $a_1, a_2, \dots, a_{n+1}$ ($n \in \mathbb{N}^*$) thỏa mãn $a_1^n + a_2^n + \dots + a_{n+1}^n = 1$ thì:
     $$\frac{a_1^{n-1}}{1 - a_1^n} + \frac{a_2^{n-1}}{1 - a_2^n} + \dots + \frac{a_{n+1}^{n-1}}{1 - a_{n+1}^n} \ge \frac{n + 1}{n}\sqrt[n]{n + 1}.$$
   - c) Với $n$ số dương $a_1, a_2, \dots, a_n$ ($n \ge 3$) thỏa mãn $a_1^{n-1} + a_2^{n-1} + \dots + a_n^{n-1} = k > 0$ thì:
     $$\frac{a_1^{n-2}}{k - a_1^{n-1}} + \frac{a_2^{n-2}}{k - a_2^{n-1}} + \dots + \frac{a_n^{n-2}}{k - a_n^{n-1}} \ge \frac{\sqrt[n-1]{n^n}}{(n - 1)\sqrt[n-1]{k}}.$$
6. Các bạn tiêu biểu có lời giải đúng và phát triển bài toán tốt: *Đào Thị Bích* (Phú Thọ), *Đỗ Ngọc Kiên* (Hải Phòng), *Lương Thế Nhân* (Bạc Liêu), *Bùi Ngọc Hân* (Thanh Hóa), *Trần Thái An Nghĩa* (Quảng Ngãi), *Lê Tất Thắng* (Hà Tĩnh), *Bùi Quang Minh* (Hà Nam), *Ngô Việt Dũng* (Quảng Bình), *Nguyễn Thị Hương Ly* (Hà Nội), *Nguyễn Thị Hoa*, *Nguyễn Như Phong* (Nghệ An), *Nguyễn Thị Ngừng* (Bắc Ninh), *Nguyễn Trung Kiên* (Thái Nguyên)...

*Lê Thống Nhất*

## Bài T3/253

**Đề bài.** Giải phương trình
$$x^4 - 13x^2 + 18x - 5 = 0.$$

**Lời giải.** Ta có:
$$\begin{aligned}
x^4 - 13x^2 + 18x - 5 = 0 &\iff (x^4 - 4x^2 + 4) - (9x^2 - 18x + 9) = 0 \\
&\iff (x^2 - 2)^2 - (3x - 3)^2 = 0 \\
&\iff (x^2 + 3x - 5)(x^2 - 3x + 1) = 0 \\
&\iff \begin{cases} x^2 + 3x - 5 = 0 \quad (2) \\ \text{hoặc } x^2 - 3x + 1 = 0 \quad (3) \end{cases}
\end{aligned}$$
Giải phương trình $(2)$ ta được $2$ nghiệm:
$$x_{1,2} = \frac{-3 \pm \sqrt{29}}{2}.$$
Giải phương trình $(3)$ ta được $2$ nghiệm:
$$x_{3,4} = \frac{3 \pm \sqrt{5}}{2}.$$
Vậy phương trình đã cho có $4$ nghiệm là $x_{1,2} = \dfrac{-3 \pm \sqrt{29}}{2}$, $x_{3,4} = \dfrac{3 \pm \sqrt{5}}{2}$.

**Nhận xét.** Có trên $500$ lời giải từ $44$ tỉnh và thành phố gửi về tòa soạn; hầu hết các lời giải đều tốt (tiêu biểu: *Nguyễn Đức Cường* – Lào Cai, *Nguyễn Xuân Mạnh* – Yên Bái, *Hoàng Đình Tùng* – Vĩnh Phúc, *Ngô Xuân Bách* – Hải Dương, *Nguyễn Thị Hương Ly* – Hà Nội, *Trần Đức Hiệu* – Nam Định, *Lê Vĩnh Thịnh* – Thanh Hóa, *Nguyễn Như Phong* – Nghệ An, *Trần Huy Lập* – Thừa Thiên – Huế, *Phạm Tuấn Anh* – Quảng Ngãi, *Tô Vũ Khánh Vinh* – TP. Hồ Chí Minh, *Lương Thế Nhân* – Bạc Liêu, *Trần Vũ Khanh* – Cà Mau và rất nhiều bạn khác).

*Tố Nguyên*

## Bài T4/253

**Đề bài.** Các đường phân giác trong $BE$ và $CF$ của các góc $B$ và $C$ cắt đường tròn ngoại tiếp của tam giác $ABC$ lần lượt tại $M$ và $N$. Chứng minh rằng tam giác $ABC$ cân tại $A$ khi $EM = FN$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/257/figures/fig-03-t4-253.svg' | relative_url }}" alt="Hình vẽ lời giải Bài T4/253">
  <figcaption>Hình vẽ Bài T4/253</figcaption>
</figure>

**Lời giải.** Giả sử $\triangle ABC$ không cân tại $A$. Không giảm tổng quát, coi $AB < AC$. Ta có:
$$\angle ABC > \angle ACB \tag{1}$$
suy ra $\angle MBC > \angle NCB$, nên $MC > NB$.

Trên $MC$ lấy $D$ sao cho $MD = NB$.

Dễ thấy $\triangle FNB = \triangle EMD$ (c.g.c) suy ra $\angle NFB = \angle MED < \angle MEC$, hay:
$$\angle ABC + \frac{1}{2}\angle ACB < \angle ACB + \frac{1}{2}\angle ABC.$$
Nên $\angle ABC < \angle ACB$ $(2)$.

Từ $(1)$ và $(2)$ ta thấy mâu thuẫn. Vậy $\triangle ABC$ cân tại $A$.

**Nhận xét.** Bài này còn nhiều cách giải khác. Nhiều bạn trên cả nước có lời giải tốt, tiêu biểu: *Bùi Hiếu* (Hòa Bình), *Nguyễn Văn Thắng* (Thái Nguyên), *Hoàng Xuân Quang* (Vĩnh Phúc), *Triệu Tuấn Đạt* (Hải Phòng), *Vũ Thành Long* (Hải Dương), *Trần Minh Tuấn*, *Phạm Bảo Trung* (Hà Nội), *Đinh Thanh Hiện*, *Trần Đức Hiệu* (Nam Định), *Lê Vĩnh Thịnh*, *Bùi Ngọc Hân* (Thanh Hóa), *Lê Bá Dũng* (Nghệ An), *Phạm Tuấn Anh* (Quảng Ngãi), *Nguyễn Hoa Cương* (Khánh Hòa), *Ngô Quốc Anh* (Đắc Lắc), *Lương Thế Nhân* (Bạc Liêu), *Phạm Chí Thanh* (Cà Mau)...

*Vũ Kim Thủy*

## Bài T5/253

**Đề bài.** Từ một điểm $M$ trên đường tròn nội tiếp tam giác đều $ABC$ cạnh bằng $a$ kẻ các đường thẳng song song với $AB$ và $AC$ cắt $BC$ tại $P$ và $Q$. Chứng minh hệ thức:
$$BP^2 + PQ^2 + QC^2 = \frac{a^2}{2}.$$

**Lời giải.** Gọi $H, E, F$ lần lượt là trung điểm các cạnh $BC, AB, AC$. Đường thẳng qua $M$ song song với $AB$ cắt $BC$ ở $P$ và cắt $AC$ ở $T$, đường thẳng qua $M$ song song với $AC$ cắt $BC$ ở $Q$ và cắt $AB$ ở $J$, đường thẳng qua $M$ song song với $BC$ cắt $AB$ ở $I$ và cắt $AC$ ở $N$ (Hình 1).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/257/figures/fig-03-t5-253-h1.svg' | relative_url }}" alt="Hình 1 lời giải Bài T5/253">
  <figcaption>Hình 1 — Bài T5/253</figcaption>
</figure>

Đặt $BP = x,\; PQ = y,\; QC = z$. Do $\triangle ABC$ đều nên dễ dàng thấy:
$$\begin{aligned}
BP &= AT = MI = MJ = IJ = x, \\
PQ &= MQ = NC = MP = IB = y, \\
QC &= MN = AJ = MT = TN = z.
\end{aligned}$$
Từ đó $BP^2 + PQ^2 + QC^2 = AT^2 + TN^2 + NC^2 = AJ^2 + JI^2 + IB^2$.

Như vậy ta chỉ cần xét trường hợp $M$ nằm trên cung nhỏ $EF$ là đủ.

### Cách 1

$$a^2 = (x + y + z)^2 = x^2 + y^2 + z^2 + 2(xy + yz + zx). \tag{1}$$
Gọi $D$ là giao điểm của $MQ$ với đường tròn nội tiếp $\triangle ABC$, ta có $\triangle MHQ \sim \triangle HDQ$ (góc $Q$ chung, $\angle QMH = \angle QHD$), suy ra $\dfrac{QH}{QM} = \dfrac{QD}{QH}$ hay $QH^2 = QM \cdot QD$. Mà $QD = MJ = x$ (do tính đối xứng của tam giác đều $ABC$ qua trục $BF$) nên:
$$QH^2 = y \cdot x. \tag{2}$$
Mặt khác vì $Q \in HC$ nên:
$$QH = HC - QC = \frac{x + y + z}{2} - z = \frac{x + y - z}{2}. \tag{3}$$
Từ $(2)$ và $(3)$ có $\left(\dfrac{x + y - z}{2}\right)^2 = yx$, khai triển và rút gọn ta được:
$$x^2 + y^2 + z^2 = 2(xy + yz + zx).$$
Thay vào $(1)$ suy ra $x^2 + y^2 + z^2 = \dfrac{a^2}{2}$.

### Cách 2 *(Theo Nguyễn Lê Minh, 9B THCS Hậu Lộc, Thanh Hóa)*

Kí hiệu như ở Hình 1. Giả sử $EF$ cắt $MP$ tại $U$ và cắt $MQ$ tại $V$. Ta có $\angle MEF = \angle MFN = \angle FMV$ và $\angle EMU = \angle MEI = \angle MFE$ nên $\triangle MEU \sim \triangle FMV$, suy ra $\dfrac{MU}{EU} = \dfrac{FV}{MV}$ hay $MU \cdot MV = EU \cdot FV$, tức là:
$$UV^2 = BP \cdot QC. \tag{4}$$
Mặt khác:
$$PQ - UV = MQ - MV = VQ = \frac{a}{2}. \tag{5}$$
Sử dụng $(4), (5)$ để biến đổi biểu thức:
$$\begin{aligned}
A = xy + yz + zx &= BP \cdot PQ + PQ \cdot QC + QC \cdot BP \\
&= PQ(BP + QC) + UV^2 \\
&= PQ(EF - UV) + UV^2 \\
&= PQ \cdot \frac{a}{2} - UV(PQ - UV) \\
&= PQ \cdot \frac{a}{2} - UV \cdot \frac{a}{2} \\
&= \frac{a}{2}(PQ - UV) = \frac{a^2}{4}.
\end{aligned}$$
Thay vào $(1)$ ta có $x^2 + y^2 + z^2 = \dfrac{a^2}{2}$.

### Cách 3 *(Dựa theo Đinh Thanh Thương, 9A THCS Nguyễn Trãi, Tân Kỳ, Nghệ An và Lê Tiến Dũng, 9C THCS CLC Đông Sơn, Thanh Hóa)*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/257/figures/fig-03-t5-253-h2.svg' | relative_url }}" alt="Hình 2 lời giải Cách 3 Bài T5/253">
  <figcaption>Hình 2 — Bài T5/253</figcaption>
</figure>

Gọi $G$ là tâm tam giác đều $ABC$, xét điểm $M$ nằm trên đường tròn tâm $G$ bán kính $GM = r$. Gọi $H$ và $K$ lần lượt là chân đường vuông góc hạ từ $G$ và $M$ đến $BC$. Kẻ $GS$ vuông góc với $MK$ (Hình 2).

Đặt $PQ = 2PK = 2KQ = y$. Giả sử $K \in BH$ (nếu $K \in HC$ thì chứng minh tương tự). Ta có:
$$\begin{aligned}
BP^2 + QC^2 &= (BH - PK - KH)^2 + (CH - KQ + KH)^2 \\
&= \left(\frac{a}{2} - \frac{y}{2} - KH\right)^2 + \left(\frac{a}{2} - \frac{y}{2} + KH\right)^2 \\
&= 2\left(\frac{a}{2} - \frac{y}{2}\right)^2 + 2KH^2. \tag{6}
\end{aligned}$$
Tính $KH^2$:
$$KH^2 = MG^2 - MS^2 = r^2 - (MK - SK)^2 = r^2 - \left(\frac{y\sqrt{3}}{2} - \frac{a\sqrt{3}}{6}\right)^2 = r^2 - \frac{3}{4}\left(y - \frac{a}{3}\right)^2. \tag{7}$$
Từ $(6)$ và $(7)$ có:
$$BP^2 + PQ^2 + QC^2 = \frac{1}{2}(a - y)^2 + y^2 + 2r^2 - \frac{3}{2}\left(y - \frac{a}{3}\right)^2 = \frac{a^2}{3} + 2r^2. \tag{8}$$
Khi $M$ thuộc đường tròn nội tiếp $\triangle ABC$, nghĩa là $r = MG = \dfrac{a\sqrt{3}}{6}$, thì $BP^2 + PQ^2 + QC^2 = \dfrac{a^2}{2}$.

**Nhận xét.**
1. Trong $105$ bài giải gửi về tòa soạn có $100$ bạn giải đúng, tuy nhiên hơn $60$ bạn chỉ xét trường hợp $M$ thuộc cung nhỏ $EF$ với điều ngộ nhận "không làm giảm tính tổng quát". Một số bạn giải bằng phương pháp tọa độ.
2. Đa số các bạn sử dụng đẳng thức $BP^2 + PQ^2 + QC^2 = \dfrac{4}{3}(MM_1^2 + MM_2^2 + MM_3^2)$, trong đó $MM_1, MM_2, MM_3$ lần lượt là khoảng cách từ điểm $M$ đến các cạnh $BC, CA, AB$, rồi áp dụng kết quả bài toán số 5/248 là $\sqrt{MM_1} = \sqrt{MM_2} + \sqrt{MM_3}$ (khi $M$ thuộc cung $EF$) để dẫn đến $x^2 + y^2 + z^2 = 2(xy + yz + zx)$ và suy ra kết quả.
3. Một số bạn đã đề xuất ra kết luận tương tự hoặc tổng quát với $M$ là điểm bất kì, còn cách xác định $P, Q, M_1, M_2, M_3$ như trên (*Phan Vũ Toàn*, *Nguyễn Thị Hương Ly* – Hà Nội; *Nguyễn Văn Khiêm* – Hải Dương):
   - Khi $M$ chạy trên đường tròn tâm $G$ ($G$ là tâm của tam giác đều $ABC$) bán kính $GM = r$ thì $BP^2 + PQ^2 + QC^2 = \dfrac{a^2}{3} + 2r^2$. Bài này đã được giải theo Cách 3; bạn đọc cũng có thể chứng minh bằng cách dựng $\triangle A'B'C'$ đều, ngoại tiếp đường tròn tâm $G$ và có các cạnh tương ứng song song với $\triangle ABC$ rồi áp dụng kết quả bài toán đã cho đối với $\triangle A'B'C'$.
   - Tìm giá trị cực tiểu của $BP^2 + PQ^2 + QC^2$.
   - Tìm quỹ tích của những điểm $M$ sao cho $MM_1^2 + MM_2^2 + MM_3^2 = c$ (hằng số $c > \dfrac{a^2}{4}$).
   - Khi $M$ nằm trên đường tròn nội tiếp tam giác đều $ABC$ thì $MA^2 + MB^2 + MC^2 = \dfrac{5}{4}a^2$.
4. Các bạn tiêu biểu có lời giải tốt: *Nguyễn Đức Cường* (Lào Cai), *Chu Tiến Dũng* (Sơn La), *Nguyễn Việt Hằng* (Yên Bái), *Đào Mạnh Tùng* (Hòa Bình), *Nguyễn Văn Phúc* (Vĩnh Phúc), *Nguyễn Thành Trung* (Hà Nội), *Đinh Thanh Hiện*, *Trần Quang Vinh* (Nam Định), *Lê Thị Thu Trang* (Hải Dương), *Nguyễn Văn Trung* (Thanh Hóa), *Lê Tâm* (Hà Tĩnh), *Đinh Trung Hiếu*, *Trần Huy Lập* (Thừa Thiên – Huế), *Ngô Quốc Anh* (Đắc Lắc), *Nguyễn Dư Thái* (Quảng Trị), *Nguyễn Hải Viễn*, *Hồ Từ Thuấn* (Quảng Ngãi), *Nguyễn Hoa Cương*, *Trần Trung Dung* (Khánh Hòa).

*Việt Hải*

## Bài T6/253

**Đề bài.** Cho hai số thực $x, y$ thỏa mãn
$$\begin{cases} x^2 + y^2 > 4 \\ x^2 + y^2 - 2x - 2y \le 0. \end{cases}$$
Tìm giá trị lớn nhất và nhỏ nhất của biểu thức $F = 2x + y$.

**Lời giải.**

### Cách 1 *(của bạn Nguyễn Mạnh Hà, 12CT Nguyễn Huệ, Hà Tây)*

Ta có:
$$F - 3 = 2(x - 1) + (y - 1)$$
$$\Rightarrow (F - 3)^2 = [2(x - 1) + (y - 1)]^2 \le 5[(x - 1)^2 + (y - 1)^2] \le 5 \times 2 = 10$$
$$\Rightarrow |F - 3| \le \sqrt{10} \Rightarrow F \le 3 + \sqrt{10}.$$
Dấu bằng xảy ra khi:
$$\begin{cases} \dfrac{(x - 1)^2}{4} = (y - 1)^2 \\ (x - 1)^2 + (y - 1)^2 = 2 \end{cases} \text{ (với } x > 1, y > 1\text{)}.$$
Giải ra ta được:
$$x = \frac{5 + 2\sqrt{10}}{5}, \qquad y = \frac{5 + \sqrt{10}}{5}.$$
Hai số này thỏa mãn điều kiện $x^2 + y^2 > 4$. Vậy $F_{\max} = 3 + \sqrt{10}$.

Ta có:
$$2 \ge (x - 1)^2 + (y - 1)^2 \iff x + y \ge \frac{x^2 + y^2}{2} > 2.$$
Nếu $x \le 0 \Rightarrow y > 2 \Rightarrow \begin{cases} 1 - x \ge 1 \\ y - 1 > 1 \end{cases} \Rightarrow (x - 1)^2 + (y - 1)^2 > 2$ (vô lí).

Vậy $x > 0 \Rightarrow 2x + y > x + y > 2$.

Chọn $y = 2,\; x = \dfrac{\varepsilon}{2}$. Khi đó $x^2 + y^2 = 4 + \dfrac{\varepsilon^2}{4} > 4$ và $x^2 - 2x + y^2 - 2y = \dfrac{\varepsilon^2}{4} - \varepsilon < 0$ nếu $0 < \varepsilon < 4$. Khi đó $F = \varepsilon + 2 > 2$ nhưng có thể gần $2$ tùy ý. Vậy không tồn tại giá trị nhỏ nhất.

### Cách 2 *(của đa số các bạn)*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/257/figures/fig-03-t6-253.svg' | relative_url }}" alt="Hình minh họa miền (C) và các đường thẳng d1, d2 Bài T6/253">
  <figcaption>Hình vẽ Bài T6/253</figcaption>
</figure>

Nếu điểm $M$ có tọa độ $(x, y)$ thỏa mãn hệ điều kiện như đầu bài thì $M$ phải nằm ở miền $(C)$ (nằm ngoài vòng tròn tâm $O$ bán kính $2$ và nằm trong vòng tròn tâm $I(1, 1)$ bán kính $\sqrt{2}$). Xét tất cả các đường thẳng $2x + y = F$. Đường thẳng này cắt $(C)$ khi và chỉ khi nó nằm giữa đường thẳng $(d_1): 2x + y = 2$ và đường thẳng $(d_2)$. Đường thẳng $(d_2)$ có phương trình là:
$$2x + y = 3 + \sqrt{10}.$$
Vậy $2 < F \le 3 + \sqrt{10}$. Suy ra $F_{\max} = 3 + \sqrt{10}$, $F_{\min}$ không tồn tại vì $F$ có thể gần $2$ tùy ý.

**Nhận xét.** Các bạn tiêu biểu có lời giải tốt: *Vũ Văn Phong* (Vĩnh Phúc), *Nguyễn Hoa* (Quảng Bình), *Trần Minh Quang*, *Nguyễn Đình Quân* (Nghệ An), *Lưu Văn Mạnh* (Thanh Hóa), *Huỳnh Công Phước*, *Trần Bá Đôn* (Thừa Thiên – Huế), *Trần Tất Đạt* (Hà Nội), *Nguyễn Danh Quân* (Hải Dương), *Nguyễn Thanh Tùng* (Quảng Ngãi), *Võ Sỹ Nam* (Hà Tĩnh), *Thi Hồng Hạnh* (Long An), *Trần Văn Hà* (Hải Phòng)...

*Đặng Hùng Thắng*

## Bài T7/253

**Đề bài.** Cho dãy $\{x_n\}_{n=0}^{+\infty}$ được xác định bởi: $x_0 = 1,\; x_1 = 5$ và $x_{n+1} = 6x_n - x_{n-1}\; (\forall n \ge 1)$. Hãy tìm $\lim_{n \to \infty} x_n\{\sqrt{2}x_n\}$ (kí hiệu $\{a\} = a - [a]$ là phần lẻ của $a$).

**Lời giải** *(của đa số các bạn)*. Phương trình đặc trưng của dãy $\{x_n\}$ là:
$$x^2 - 6x + 1 = 0 \iff x = 3 \pm 2\sqrt{2}.$$
Từ đó, $\forall n \ge 0$ ta có:
$$x_n = a(3 + 2\sqrt{2})^n + b(3 - 2\sqrt{2})^n$$
trong đó $a, b$ được xác định bởi:
$$\begin{cases} a + b = 1 \\ (3 + 2\sqrt{2})a + (3 - 2\sqrt{2})b = 5 \end{cases} \iff \begin{cases} a = \dfrac{\sqrt{2} + 1}{2\sqrt{2}} \\[6pt] b = \dfrac{\sqrt{2} - 1}{2\sqrt{2}}. \end{cases}$$
Vậy $\forall n \ge 0$ thì:
$$x_n = \frac{1}{2\sqrt{2}}\left[(\sqrt{2} + 1)(3 + 2\sqrt{2})^n + (\sqrt{2} - 1)(3 - 2\sqrt{2})^n\right] = \frac{1}{2\sqrt{2}}\left[(\sqrt{2} + 1)^{2n+1} + (\sqrt{2} - 1)^{2n+1}\right].$$
Suy ra:
$$\begin{aligned}
\sqrt{2}\,x_n - (\sqrt{2} - 1)^{2n+1} &= \frac{1}{2}\left[(\sqrt{2} + 1)^{2n+1} - (\sqrt{2} - 1)^{2n+1}\right] \\
&= \frac{1}{2}\left[\sum_{k=0}^{2n+1} (\sqrt{2})^{2n+1-k} C_{2n+1}^k - \sum_{k=0}^{2n+1} (\sqrt{2})^{2n+1-k}(-1)^k C_{2n+1}^k\right] \\
&= \frac{1}{2} \cdot 2\sum_{t=0}^{n} (\sqrt{2})^{2(n-t)} C_{2n+1}^{2t+1} = \sum_{t=0}^{n} 2^{n-t} C_{2n+1}^{2t+1} \in \mathbb{Z}. \tag{1}
\end{aligned}$$
Hơn nữa, dễ thấy $0 < (\sqrt{2} - 1)^{2n+1} < 1,\; \forall n \in \mathbb{N}$ $(2)$.

Từ $(1)$ và $(2)$ suy ra $\{\sqrt{2}x_n\} = (\sqrt{2} - 1)^{2n+1},\; \forall n \in \mathbb{N}$. Do vậy, $\forall n \in \mathbb{N}$ ta có:
$$x_n\{\sqrt{2}x_n\} = \frac{1}{2\sqrt{2}}\left[1 + (\sqrt{2} - 1)^{4n+2}\right].$$
Dẫn tới:
$$\lim_{n \to \infty} x_n\{\sqrt{2}x_n\} = \frac{1}{2\sqrt{2}} + \lim_{n \to \infty} \frac{(\sqrt{2} - 1)^{4n+2}}{2\sqrt{2}} = \frac{1}{2\sqrt{2}}.$$

**Nhận xét.**
1. Một số bạn cho lời giải quá rườm rà do đã sử dụng định nghĩa giới hạn của dãy số để chứng minh rằng $\lim_{n \to \infty} x_n\{\sqrt{2}x_n\} = \dfrac{1}{2\sqrt{2}}$.
2. Không ít bạn cho lời giải sai do tính sai $x_n\{\sqrt{2}x_n\}$ hoặc cho rằng $0 \cdot \infty = 0$ (!).
3. Nhiều bạn trên cả nước có lời giải đúng và ngắn gọn hơn cả, tiêu biểu: *Lê Huyền Đức*, *Lương Anh Hùng* (Bà Rịa – Vũng Tàu), *Phan Hữu Trọng Hiền* (Bình Thuận), *Đặng Ngọc Châu* (Đắc Lắc), *Vũ Đức Hải*, *Hà Minh Ngọc* (Đồng Nai), *Nguyễn Minh Công*, *Đỗ Tuyết Nhung* (Hà Nội), *Phạm Hoàng Hiệp* (Hải Dương), *Trịnh Việt Anh*, *Trần Văn Hà* (Hải Phòng), *Trần Đình Nguyên* (TP. Hồ Chí Minh), *Trần Tuấn Anh*, *Võ Duy* (Khánh Hòa), *Nguyễn Hoa*, *Trần Chí Hòa* (Quảng Bình), *Hoàng Ngọc Dương*, *Lê Đức Hân* (Thanh Hóa), *Huỳnh Công Phước* (Thừa Thiên – Huế), *Nguyễn Đức Toàn*, *Đỗ Trung Kiên* (Vĩnh Phúc), *Tạ Quang Cường*, *Trần Tất Đạt* (ĐHQG Hà Nội)...

*Nguyễn Khắc Minh*

## Bài T8/253

**Đề bài.** Chứng minh rằng hàm $\cos x^3$ không tuần hoàn.

**Lời giải.**

### Cách 1 *(Dựa theo cách giải của Lê Thị Thanh An, $12\text{A}_1$ PTTH Hai Bà Trưng, Mê Linh, Vĩnh Phúc và nhiều bạn khác)*

Nhận xét rằng nếu có $f(x + T) = f(x)\; \forall x \in \mathbb{R}$ và nếu $\exists f'(x)\; \forall x \in \mathbb{R}$ thì $f'(x + T) = f'(x)\; \forall x \in \mathbb{R}$.

Như vậy $f'(x)$ cũng là hàm tuần hoàn. Giả sử hàm số $y = \cos x^3$ tuần hoàn. Khi đó, theo nhận xét trên, hàm $y' = -3x^2\sin x^3$ cũng là một hàm tuần hoàn trên $\mathbb{R}$.

Xét dãy $x_k = \sqrt[3]{\dfrac{\pi}{2} + 2k\pi},\; k = 0, 1, 2, \dots$ thì $y'(x_k) = -3x_k^2 \to -\infty$ khi $x_k \to +\infty$, điều này không thể xảy ra đối với một hàm tuần hoàn xác định và liên tục trên $\mathbb{R}$.

### Cách 2 *(Đặng Hoàng Minh Hiếu, 12A chuyên Thái Bình và một số bạn khác)*

Giả sử $y = \cos x^3$ là hàm tuần hoàn chu kì $T > 0$. Khi đó $\cos x^3 = \cos(x + T)^3\; \forall x$.

Cho $x = 0 \Rightarrow 1 = \cos T^3 \iff T^3 = 2k\pi,\; k \in \mathbb{N}^*$. Với $x_l = \sqrt[3]{2l\pi}$ ($l \in \mathbb{Z}$) thì:
$$\cos 2l\pi = \cos\left(x_l + \sqrt[3]{2k\pi}\right)^3 \Rightarrow \exists m \in \mathbb{Z} \text{ sao cho } \left(\sqrt[3]{2l\pi} + \sqrt[3]{2k\pi}\right)^3 = 2m\pi$$
$$\Rightarrow l + k + 3\sqrt[3]{lkm} = m \quad (*).$$
Chọn $l = -(k + 1) < 0$ thì $(*)$ có dạng:
$$-1 - 3\sqrt[3]{k(k + 1)m} = m \quad (**).$$
Rõ ràng $(**)$ không xảy ra vì khi $m \ge 0$ thì $\text{VT} < 0 \le \text{VP}$, còn nếu $m < 0$ thì $\text{VT} > 0 > \text{VP}$.

### Cách 3 *(của đa số các bạn)*

Giả sử hàm số $y = \cos x^3$ là hàm tuần hoàn chu kì $T > 0$. Khi đó $\cos(x + T)^3 = \cos x^3\; \forall x$.

Cho $x = 0$ ta có $\cos T^3 = \cos 0 \iff T^3 = 2k\pi$ ($k \in \mathbb{N}^*$).

Cho $x = \sqrt[3]{2}\,T$ thì:
$$\begin{cases} 2T^3 = T^3(3 + 3\sqrt[3]{2} + 3\sqrt[3]{4}) + m\cdot 2\pi,\; m \in \mathbb{Z} \quad (1) \\ \text{hoặc } 2T^3 = -T^3(3 + 3\sqrt[3]{2} + 3\sqrt[3]{4}) + m\cdot 2\pi,\; m \in \mathbb{Z} \quad (2). \end{cases}$$
- $(1) \Rightarrow 3(\sqrt[3]{2} + \sqrt[3]{4}) = -\dfrac{m}{k} - 1 \in \mathbb{Q}$, vô lí.
- $(2) \Rightarrow \sqrt[3]{2} + \sqrt[3]{4} = \dfrac{1}{3}\left(\dfrac{m}{k} - 5\right) \in \mathbb{Q}$, vô lí.

**Nhận xét.** Rất nhiều bạn đã nhận xét được rằng bài này là trường hợp riêng của bài toán T8/250, nên cũng có thể áp dụng kết quả của bài T8/250 để giải. Tòa soạn nhận được gần $200$ bài giải trong đó gần một nửa có lời giải đúng. Tiêu biểu: *Trịnh Ngọc Nhật Huy* (Quảng Ninh), *Vũ Dũng* (Vĩnh Phúc), *Nguyễn Minh Hoàng* (Bắc Giang), *Trần Diệu Linh* (Bắc Ninh), *Doãn Hoan*, *Nguyễn Tài Thu* (Hưng Yên), *Nguyễn Quang Hải*, *Tạ Quang Cường* (Hà Nội), *Đặng Hoàng Minh Hiếu* (Thái Bình), *Thái Nguyễn Phương* (Nghệ An), *Dương Chí Vinh* (Hà Tĩnh), *Nguyễn Tấn Phong* (Đà Nẵng), *Trần Công Linh* (Quảng Nam), *Trần Tuấn Anh* (Khánh Hòa), *Đặng Duy Quang* (Lâm Đồng), *Dương Quốc Đạt* (Tây Ninh), *Nguyễn Cẩm Thạch* (TP. Hồ Chí Minh), *Nguyễn Anh Tuấn* (An Giang).

*Nguyễn Văn Mậu*

## Bài T9/253

**Đề bài.** Cho hình vuông $ABCD$ cạnh bằng $a$, trung điểm $E$ của $AB$, một điểm $F$ trên cạnh $BC$ sao cho $FB > FC$. Gọi $G$ là giao điểm của tia $EF$ với tia $DC$, $(I)$ là đường tròn tiếp xúc với $BC$ và tiếp xúc với $DC$ tại điểm $G$. Tiếp tuyến thứ hai của $(I)$ kẻ qua $F$ cắt $DC$ tại $K$. Chứng minh $AEGK$ là hình bình hành.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/257/figures/fig-03-t9-253.svg' | relative_url }}" alt="Hình vẽ lời giải Bài T9/253">
  <figcaption>Hình vẽ Bài T9/253</figcaption>
</figure>

**Lời giải** *(Theo Dương Quang Huy, lớp $12\text{A}_1$, PTTH chuyên Yên Bái)*.

Gọi $P$ là tiếp điểm của tiếp tuyến $FK$ với đường tròn $(I)$. Vì $FB > FC$ nên $K$ thuộc đoạn $CD$.

Vì $(I)$ là đường tròn bàng tiếp đối diện với đỉnh $K$ của tam giác $FKC$ nên:
$$S(KFC) = IG \cdot (KG - CF) \quad (\text{vì } KG = KP = \text{nửa chu vi }\triangle KFC)$$
$$\Rightarrow KC \cdot CF = 2CG \cdot (KG - CF)$$
$$\Rightarrow CF(KC + 2CG) = 2CG \cdot KG$$
$$\Rightarrow \frac{CG}{CF} = \frac{KC + 2CG}{2KG} = \frac{KG + CG}{2KG}. \tag{1}$$

Mặt khác theo định lí Ta-lét ta có:
$$\frac{CG}{CF} = \frac{BE}{BF}. \tag{2}$$

Từ $(1)$ và $(2)$ suy ra:
$$\frac{BE}{BF} = \frac{KG + CG}{2KG} \Rightarrow \frac{2BE}{BF} = \frac{2KG + 2CG}{2KG}$$
$$\Rightarrow \frac{BC}{BF} = \frac{2KG + 2CG}{2KG} \Rightarrow \frac{CF}{BF} = \frac{2CG}{2KG} = \frac{CG}{KG}$$
$$\Rightarrow \frac{CG}{CF} = \frac{KG}{BF}. \tag{3}$$

Từ $(2)$ và $(3)$ có $\dfrac{BE}{BF} = \dfrac{KG}{BF} \Rightarrow BE = KG \Rightarrow AE = KG$. Suy ra $AEGK$ là hình bình hành.

**Nhận xét.**
1. Có khoảng $150$ bạn tham gia giải bài này; $1$ bạn giải sai, $1$ bạn chứng minh không khớp kí hiệu.
2. Ngoài cách giải của bạn Huy, còn một số hướng giải khác có sử dụng:
   - Định lí Pi-ta-go;
   - Công thức $\operatorname{tg} 2\alpha = \dfrac{2\operatorname{tg}\alpha}{1 - \operatorname{tg}^2\alpha}$;
   - Phương pháp tọa độ;
   - Phép vị tự tâm $F$ với tỉ số vị tự $k = \dfrac{FC}{FB}$.
3. Các bạn tiêu biểu có lời giải tốt: *Đỗ Quang Dương* (Hòa Bình), *Nguyễn Thị Hường* (Hải Dương), *Đỗ Trung Kiên* (Vĩnh Phúc), *La Quang Hổ* (Thanh Hóa), *Đỗ Minh Tiến* (Nam Định), *Phạm Gia Vinh Anh* (Hải Phòng), *Nguyễn Thùy Linh* (Thái Bình), *Nguyễn Ninh Thuận* (Đồng Nai).

*Nguyễn Minh Hà*

## Bài T10/253

**Đề bài.** Cho tứ diện $ABCD$, trọng tâm $G$, tâm mặt cầu ngoại tiếp $O$. $I$ là điểm đối xứng của $O$ qua $G$. Biết $O$ nằm trong tứ diện. Chứng minh rằng $I$ cũng nằm trong tứ diện.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/257/figures/fig-03-t10-253.svg' | relative_url }}" alt="Hình vẽ lời giải Bài T10/253">
  <figcaption>Hình vẽ Bài T10/253</figcaption>
</figure>

**Lời giải.**

### Cách 1 *(của Dương Quang Huy, lớp $12\text{A}_1$, PTTH chuyên Yên Bái)*

Gọi $M, N, P, Q, R, S$ lần lượt là trung điểm của $AB, CD, AC, DB, AD, BC$.

Dễ thấy $MN, PQ, RS$ đồng quy tại $G$ và $G$ là trung điểm của mỗi đoạn. Xét phép đối xứng tâm $D_G$ với tâm $G$. Ta có:
$$D_G(M) = N; \qquad D_G(P) = Q; \qquad D_G(R) = S.$$
Suy ra khối tám mặt $MPRNQS$ nhận $G$ làm tâm đối xứng $(*)$.

Vì $\angle OMA = \angle OPA = \angle ORA = 90^\circ$ nên các điểm $M, P, R$ thuộc mặt cầu đường kính $AO \Rightarrow O$ không nằm trong tứ diện $AMPR$. Tương tự như vậy, $O$ không nằm trong các khối tứ diện $BSQM,\; CNSP,\; DQNR$. Theo giả thiết $O$ nằm trong tứ diện $ABCD$, vậy $O$ thuộc khối tám mặt $MPRNQS$.

Suy ra $I = D_G(O) \in MPRNQS$ (theo $(*)$) $\Rightarrow I$ thuộc tứ diện $ABCD$.

### Cách 2 *(của Nguyễn Minh Công, lớp 12T, PTTH Amsterdam – Hà Nội)*

Đặt $V, V_A, V_B, V_C, V_D$ lần lượt là thể tích của các tứ diện $ABCD, OBCD, OCDA, ODAB, OABC$ thì $V = V_A + V_B + V_C + V_D$.

Theo giả thiết $\overrightarrow{IO} = 2\overrightarrow{IG} \Rightarrow V\overrightarrow{IO} = 2V\overrightarrow{IG} \Rightarrow (V_A + V_B + V_C + V_D)\overrightarrow{IO} = 2V\overrightarrow{IG}$:
$$\begin{aligned}
&V_A(\overrightarrow{IA} - \overrightarrow{OA}) + V_B(\overrightarrow{IB} - \overrightarrow{OB}) + V_C(\overrightarrow{IC} - \overrightarrow{OC}) + V_D(\overrightarrow{ID} - \overrightarrow{OD}) \\
&= \frac{V}{2}(\overrightarrow{IA} - \overrightarrow{GA}) + \frac{V}{2}(\overrightarrow{IB} - \overrightarrow{GB}) + \frac{V}{2}(\overrightarrow{IC} - \overrightarrow{GC}) + \frac{V}{2}(\overrightarrow{ID} - \overrightarrow{GD}).
\end{aligned}$$
Ta đã biết $V_A\overrightarrow{OA} + V_B\overrightarrow{OB} + V_C\overrightarrow{OC} + V_D\overrightarrow{OD} = \overrightarrow{0}$ $(1)$ và $\overrightarrow{GA} + \overrightarrow{GB} + \overrightarrow{GC} + \overrightarrow{GD} = \overrightarrow{0}$ nên:
$$\left(\frac{1}{2}V - V_A\right)\overrightarrow{IA} + \left(\frac{1}{2}V - V_B\right)\overrightarrow{IB} + \left(\frac{1}{2}V - V_C\right)\overrightarrow{IC} + \left(\frac{1}{2}V - V_D\right)\overrightarrow{ID} = \overrightarrow{0}. \tag{2}$$

Mặt khác, từ $(1)$ ta có:
$$-V_A\overrightarrow{OA} = V_B\overrightarrow{OB} + V_C\overrightarrow{OC} + V_D\overrightarrow{OD}$$
$$\Rightarrow \left|-V_A\overrightarrow{OA}\right| = \left|V_B\overrightarrow{OB} + V_C\overrightarrow{OC} + V_D\overrightarrow{OD}\right| \Rightarrow V_A R < V_B R + V_C R + V_D R$$
($R$ là bán kính của $(O)$)
$$\Rightarrow V_A < V_B + V_C + V_D \Rightarrow 2V_A < V \Rightarrow \frac{1}{2}V - V_A > 0.$$
Tương tự như vậy ta có:
$$\frac{1}{2}V - V_B > 0; \qquad \frac{1}{2}V - V_C > 0; \qquad \frac{1}{2}V - V_D > 0.$$
Từ đó, theo $(2)$ ta có $I$ nằm trong tứ diện $ABCD$.

**Nhận xét.**
1. Có $8$ bạn giải sai.
2. Những sai lầm cơ bản là:
   - Cho rằng vì $O$ nằm trong tứ diện nên các mặt của tứ diện là các tam giác nhọn (!);
   - Cho rằng vì $O$ nằm trong tứ diện nên hình chiếu của $O$ xuống mỗi mặt của tứ diện thuộc các mặt đó (!).
3. Các bạn có lời giải tốt: *Vũ Duy*, *Trần Tuấn Anh* (Khánh Hòa), *Lương Anh Hùng* (Bà Rịa – Vũng Tàu), *Đỗ Trung Kiên*, *Phạm Hoàng Hà* (Vĩnh Phúc).

*Nguyễn Minh Hà*

## Bài L1/253

**Đề bài.** Một buồng thang máy có khoảng cách giữa trần và sàn là $2{,}7\text{ m}$, bắt đầu từ mặt đất chuyển động đi lên với gia tốc không đổi hướng lên là $1{,}2\text{ m/s}^2$. Sau khi thang xuất phát $2\text{ s}$, một chiếc bulông ở trên trần thang máy bị long ra, rời khỏi trần. Hãy xác định:
a) Khoảng thời gian từ lúc bulông rời trần đến lúc chạm sàn thang máy.
b) Độ dời của bulông trong khoảng thời gian nói trên.
c) Đoạn đường mà bulông đã đi qua từ lúc rời trần đến lúc chạm sàn. Cho biết $g = 9{,}8\text{ m/s}^2$.

**Hướng dẫn giải.**

Thang máy và bulông chỉ tham gia chuyển động thẳng đứng. Chọn trục $Ox$, có gốc $O$ tại mặt đất, hướng thẳng đứng lên trên; gốc thời gian là lúc thang máy bắt đầu chuyển động. Tọa độ sàn thang máy:
$$x_1 = \frac{at^2}{2} = 0{,}6t^2\text{ (m)}.$$
Sau $2$ giây chuyển động, vận tốc của thang máy là $v_0 = at_1 = 2{,}4\text{ m/s}$ và tọa độ trần thang máy là $x_0 = 2{,}7 + 0{,}6t_1^2 = 5{,}1\text{ (m)}$ (cũng là tọa độ của bulông khi đó).

a) Phương trình tọa độ của bulông kể từ lúc rời khỏi trần:
$$x_2 = x_0 + v_0(t - 2) - \frac{g(t - 2)^2}{2} = -4{,}9t^2 + 22t - 19{,}3\text{ (m)}.$$
Bulông chạm sàn khi $x_1 = x_2$, suy ra:
$$5{,}5t^2 - 22t + 19{,}3 = 0.$$
Vì $t \ge 2\text{ s}$, ta được $t = 2{,}7\text{ s}$. Vậy thời gian từ lúc bulông rời trần đến lúc chạm sàn là:
$$\Delta t = 2{,}7 - 2 = 0{,}7\text{ (s)}.$$

b) Tọa độ bulông lúc chạm sàn ứng với $t = 2{,}7\text{ s}$ là:
$$x_2 = -4{,}9(2{,}7)^2 + 22(2{,}7) - 19{,}3 \approx 4{,}38\text{ (m)}.$$
Độ dời của bulông ứng với $t = 2{,}7\text{ s}$ là:
$$\Delta x = x_2 - x_0 = -0{,}72\text{ (m)}.$$
Bulông rơi xuống một đoạn là $0{,}72\text{ m}$.

c) Sau khi rời khỏi trần, bulông chuyển động chậm dần đi lên (với gia tốc bằng $g$), đến độ cao cực đại, sau đó rơi tự do cho đến khi chạm sàn. Độ cao cực đại mà bulông đạt tới bằng:
$$\max x_2 = \max(-4{,}9t^2 + 22t - 19{,}3) = 5{,}394\text{ (m)}.$$
Suy ra đoạn đường mà bulông đi được:
$$s = 2(5{,}394 - x_0) + |\Delta x| = 1{,}31\text{ (m)}.$$

**Nhận xét.** Các bạn tiêu biểu có lời giải gọn và đúng: *Đỗ Nguyễn Nam Quân*, *Nguyễn Minh Lực*, *Hoàng Thế Long* (Đà Nẵng), *Nguyễn Tấn Huy* (Đồng Nai), *Dương Quốc Đạt* (Tây Ninh), *Phạm Kim Trung*, *Phạm Quang Huy* (Quảng Ngãi), *Nguyễn Ngọc Minh*, *Phạm Doanh Tuyền* (Vĩnh Phúc), *Phạm Đình Thắng* (Yên Bái), *Phạm Thanh Tuyền* (Quảng Bình), *Ngô Xuân Lợi* (Ninh Bình), *Lê Công Trung* (Phú Thọ), *Nguyễn Văn Chuyển* (Quảng Ninh), *Vũ Xuân* (Bà Rịa – Vũng Tàu), *Trịnh Quốc Chung* (Nghệ An), *Trần Giang Nam* (Hải Dương).

*Mai Anh*

## Bài L2/253

**Đề bài.** Trong "hộp đen" $A, B$ có các pin $e = 1{,}5\text{ V}$; $r = 0{,}5\,\Omega$ và một số điện trở. Để xác định cấu trúc của hộp đen người ta dùng một nguồn $U = 10\text{ V}$, một điện trở $R = 5\,\Omega$ và một ampe kế với $R_A \approx 0$ mắc thành $2$ sơ đồ như hình vẽ.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/257/figures/fig-03-l2-253-h12.svg' | relative_url }}" alt="Hình 1 và Hình 2 sơ đồ mạch điện Bài L2/253">
  <figcaption>Hình 1 và Hình 2 — Bài L2/253</figcaption>
</figure>

- Ở sơ đồ 1, (A) chỉ $2\text{ A}$;
- Ở sơ đồ 2, (A) chỉ $6\text{ A}$.

Bỏ qua điện trở của dây nối. Hãy xác định cấu trúc mạch điện trong hộp đen ở dạng đơn giản nhất.

**Hướng dẫn giải.**

Cấu trúc đơn giản nhất gồm số phần tử (pin, điện trở) ít nhất mắc theo sơ đồ đơn giản nhất. Dễ dàng thấy rằng cấu trúc đó không thể là mạch gồm các phần tử mắc nối tiếp. Gọi $E_b, r_b$ là suất điện động và điện trở trong của bộ pin trong hộp; mạch điện trong hộp đen có thể có dạng 1 (Hình 3) hoặc dạng 2 (Hình 4) (chú ý riêng đầu $B$ của hộp phải là cực dương).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/257/figures/fig-03-l2-253-h34.svg' | relative_url }}" alt="Hình 3 và Hình 4 cấu trúc hộp đen Bài L2/253">
  <figcaption>Hình 3 và Hình 4 — Cấu trúc mạch điện trong hộp đen Bài L2/253</figcaption>
</figure>

**Xét dạng 1.** Áp dụng định luật Ôm cho sơ đồ 1 và sơ đồ 2, ta rút ra các phương trình:
$$E_b = 2(r_b + R_1), \tag{1}$$
$$\frac{10}{R_1 + r_b} + \frac{10}{R_2} = 2. \tag{2}$$
Từ $(2)$ ta thấy phải có $R_1 + r_b > 5$.

Chú ý rằng $E_b = ne = 1{,}5n$, ta thấy theo $(1)$, $n \ge 7$. Theo yêu cầu của đề bài ta chọn $n = 7$, suy ra $R_1 = 1{,}75\,\Omega$ và $R_2 = 105\,\Omega$.

**Xét dạng 2.** Áp dụng định luật Ôm cho sơ đồ 1 và 2, và đặt $E_b = ne,\; r_b = nr$, ta rút ra các phương trình:
$$2R_2\left(\frac{1}{R_1} + \frac{2}{n}\right) = 1 \qquad \text{và} \qquad (10 - 4R_2)\left(\frac{2}{n} + \frac{1}{R_1}\right) = 1.$$
Từ hai phương trình này, suy ra:
$$R_2 = \frac{5}{3}\,\Omega \qquad \text{và} \qquad \frac{2}{n} + \frac{1}{R_1} = \frac{3}{10}. \tag{3}$$
Từ phương trình $(3)$ ta thấy phải có $n \ge 7$. Theo yêu cầu của bài toán ta chọn $n = 7$, suy ra $R_1 = 70\,\Omega$.

Như vậy cấu trúc mạch điện đơn giản nhất trong hộp đen có dạng 1 hoặc 2 (trong đó có tất cả $7$ pin và $2$ điện trở).

**Nhận xét.** Không có bạn nào có lời giải hoàn chỉnh (cả $2$ dạng cấu trúc), chỉ có $3$ bạn tìm được một trong hai dạng trên: *Đỗ Nguyễn Nam Quân* ($12\text{A}_2$, PTTH Lê Quý Đôn, Đà Nẵng), *Lê Tiến Dũng* (11TL, trường chuyên Lê Quý Đôn, Quảng Trị), *Đào Anh Đức* (10 Lí, PTTH Phan Bội Châu, Nghệ An).

*Mai Anh*
