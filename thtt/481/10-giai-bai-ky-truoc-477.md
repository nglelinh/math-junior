---
layout: thtt_article
title: "Giải bài kỳ trước (Các bài của Số 477)"
slug: 10-giai-bai-ky-truoc-477
section: "Giải bài kỳ trước"
author: "Tòa soạn Toán học và Tuổi trẻ"
issue: 481
month: "07"
year: 2017
magazine_pages: "27–34"
pages: [29, 30, 31, 32, 33, 34, 35, 36]
lang: vi
permalink: /thtt/481/10-giai-bai-ky-truoc-477/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/481/photos/header-giai-bai-ky-truoc.webp' | relative_url }}" alt="Chuyên mục Giải bài kỳ trước">
</figure>

## Bài T1/477
**Đề bài.** So sánh $S = \dfrac{1}{1\cdot 2\cdot 3\cdot 4} + \dfrac{1}{2\cdot 3\cdot 4\cdot 5} + \dots + \dfrac{1}{20\cdot 21\cdot 22\cdot 23}$ với $\dfrac{1}{18}$.

**Lời giải.** Dùng đồng nhất thức $\dfrac{1}{m(m+1)(m+2)(m+3)} = \dfrac{1}{3}\left(\dfrac{1}{m(m+1)(m+2)} - \dfrac{1}{(m+1)(m+2)(m+3)}\right)$ ta được
$$3S = \frac{1}{1\cdot 2\cdot 3} - \frac{1}{21\cdot 22\cdot 23} = \frac{1}{6} - \frac{1}{10626} < \frac{1}{6} \Rightarrow S < \frac{1}{18}.$$
*(Việt Hải — tuyên dương các bạn đọc giải đúng từ Phú Thọ, Vĩnh Phúc, Hà Nội, Nghệ An, Phú Yên).*

## Bài T2/477
**Đề bài.** Cho $\triangle ABC$ cân tại $A$, đường phân giác $BD$. Trên tia $BA$ lấy $E$ sao cho $BE = 2CD$. Chứng minh $\widehat{EDB} = 90^\circ$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/481/figures/hinh-14-t2-477.svg' | relative_url }}" alt="Hình vẽ giải Bài T2/477">
  <figcaption>Minh họa Bài T2/477: Lấy trung điểm $F$ của $BE$</figcaption>
</figure>

**Lời giải.** Gọi $F$ là trung điểm $BE$ thì $FB = CD$. Vì $AB = AC$ nên $AF = AD \Rightarrow \triangle AFD$ cân tại $A$, suy ra $\widehat{AFD} = \widehat{ABC} \Rightarrow DF \parallel BC$. Từ đó $\widehat{FBD} = \widehat{FDB}$ (cùng bằng $\widehat{DBC}$), nên $FD = FB = \dfrac{1}{2}BE$. Tam giác $BDE$ có trung tuyến $DF = \dfrac{1}{2}BE$ nên vuông tại $D$, hay $\widehat{EDB} = 90^\circ$. *(Nguyễn Thị Quỳnh Anh — tuyên dương bạn đọc giải tốt từ Vĩnh Phúc, Phú Thọ, Nghệ An, Hà Tĩnh).*

## Bài T3/477
**Đề bài.** Cho $x, y, z > 0$ thỏa $x + y + z = xyz$. Tìm GTNN của $S = \dfrac{x}{y^2} + \dfrac{y}{z^2} + \dfrac{z}{x^2}$.

**Lời giải.**
- **Cách 1.** Theo BĐT Cauchy: $\dfrac{x}{y^2} + \dfrac{1}{x} \ge \dfrac{2}{y}$; cộng ba BĐT tương tự được $S \ge \dfrac{1}{x} + \dfrac{1}{y} + \dfrac{1}{z}$. Khi đó
$$S^2 \ge \left(\frac{1}{x} + \frac{1}{y} + \frac{1}{z}\right)^2 \ge 3\left(\frac{1}{xy} + \frac{1}{yz} + \frac{1}{zx}\right) = 3\cdot\frac{x + y + z}{xyz} = 3 \Rightarrow S \ge \sqrt{3}.$$
- **Cách 2 (Tạ Kim Thanh Hiền, Vĩnh Phúc).** Đặt $a = \dfrac{1}{x}, b = \dfrac{1}{y}, c = \dfrac{1}{z}$ thì $ab + bc + ca = 1 \Rightarrow a + b + c \ge \sqrt{3}$. Theo BĐT Schwarz: $S = \dfrac{b^2}{a} + \dfrac{c^2}{b} + \dfrac{a^2}{c} \ge a + b + c \ge \sqrt{3}$.

Vậy $\min S = \sqrt{3}$ khi $x = y = z = \sqrt{3}$. *(Trần Hữu Nam).*

## Bài T4/477
**Đề bài.** Cho $\triangle ABC$ cân tại $A$, điểm $M$ nằm trong tam giác sao cho $\widehat{ABM} = \widehat{BCM}$. Gọi $H, I, K$ là hình chiếu của $M$ trên $AB, BC, CA$; $E = MB \cap IH$, $F = MC \cap IK$. Hai đường tròn $(MEH)$ và $(MFK)$ cắt nhau tại $N \neq M$. Chứng minh $NM$ đi qua trung điểm $BC$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/481/figures/hinh-15-t4-477.svg' | relative_url }}" alt="Hình vẽ giải Bài T4/477">
  <figcaption>Minh họa Bài T4/477</figcaption>
</figure>

**Lời giải.** Các tứ giác $HBIM, KCIM$ nội tiếp nên $\widehat{HIM} = \widehat{ABM} = \widehat{BCM}$ và $\widehat{KIM} = \widehat{ACM} = \widehat{CBM}$, suy ra $\widehat{EMF} + \widehat{EIF} = 180^\circ \Rightarrow EMFI$ nội tiếp. Từ đó $\widehat{MFE} = \widehat{MIE} = \widehat{MBH} = \widehat{BCM} \Rightarrow EF \parallel BC$. Gọi $P = MN \cap EF$, $Q = MN \cap BC$. Ta có $\widehat{PNE} = \widehat{MHE} = \widehat{MBC} = \widehat{MEP} \Rightarrow \triangle PNE \sim \triangle PEM \Rightarrow PM \cdot PN = PE^2$. Tương tự $PM \cdot PN = PF^2 \Rightarrow PE = PF$. Do $EF \parallel BC$, theo định lí Thales suy ra $QB = QC$. *(Nguyễn Thanh Hồng).*

## Bài T5/477
**Đề bài.** Giải phương trình $(x^2 + x + 1)\bigl(\sqrt[3]{(3x - 2)^2} + \sqrt[3]{3x - 2} + 1\bigr) = 9$.

**Lời giải.** Thử $x = 1$ là nghiệm. Với $x \neq 1$, nhân hai vế với $\sqrt[3]{3x - 2} - 1 \neq 0$ ta được $(x^2 + x + 1)(x - 1) = 3(\sqrt[3]{3x - 2} - 1) \Leftrightarrow x^3 = 3\sqrt[3]{3x - 2} - 2$. Đặt $y = \sqrt[3]{3x - 2}$, ta có hệ đối xứng $x^3 = 3y - 2$, $y^3 = 3x - 2$. Trừ vế được $(x - y)(x^2 + xy + y^2 + 3) = 0 \Rightarrow x = y \Rightarrow x^3 - 3x + 2 = 0 \Leftrightarrow (x - 1)^2(x + 2) = 0$. Kết hợp được hai nghiệm $x = 1$ và $x = -2$. *(Phạm Thị Bạch Ngọc).*

## Bài T6/477
**Đề bài.** Giả sử $x^3 - ax^2 + bx - c = 0$ có 3 nghiệm thực dương và $2a^3 + 3a^2 - 7ab + 9c - 6b - 3a + 2 = 0$. Chứng minh $1 \le a \le 2$.

**Lời giải (Nguyễn Khánh Linh, Yên Bái).** Gọi $x_1, x_2, x_3 > 0$ là 3 nghiệm. Theo Viète: $x_1 + x_2 + x_3 = a$, $\sum x_1 x_2 = b$, $x_1 x_2 x_3 = c$. Ta có:
- $\sum (x_1 + x_2)(x_1 - x_2)^2 \ge 0 \Leftrightarrow 2a^3 - 7ab + 9c \ge 0$ $(1)$;
- $\sum (x_1 - x_2)^2 \ge 0 \Leftrightarrow 2a^2 - 6b \ge 0$ $(2)$.

Viết lại giả thiết: $(2a^3 - 7ab + 9c) + (2a^2 - 6b) + (a^2 - 3a + 2) = 0$. Kết hợp $(1), (2)$ suy ra $a^2 - 3a + 2 \le 0 \Leftrightarrow 1 \le a \le 2$. *(Nguyễn Hiệp — tuyên dương nhiều bạn đọc giải tốt trên cả nước).*

## Bài T7/477
**Đề bài.** Cho $a, b, c, d, e \in \mathbb{R}$ thỏa $\sum \sin a = 0$ và $\sum \cos 2a = -3$. Tìm GTLN, GTNN của $P = \cos a + 2\cos 2b + 3\cos 3c$.

**Lời giải.** Đặt $x = \sin a, y = \sin b, z = \sin c, t = \sin d, s = \sin e \in [-1; 1]$. Từ giả thiết: $x + y + z + t + s = 0$ và $x^2 + y^2 + z^2 + t^2 + s^2 = 4$. Theo nguyên lí Dirichlet có ít nhất 3 số cùng dấu (giả sử $x, y, z$). Khi đó $2 \ge |t| + |s| \ge |t + s| = |x + y + z| = |x| + |y| + |z| \ge x^2 + y^2 + z^2$. Kết hợp $2 \ge t^2 + s^2$ suy ra dấu bằng phải xảy ra: trong 5 số $x, y, z, t, s$ có hai số bằng $1$, hai số bằng $-1$ và một số bằng $0$. Do đó trong 5 số $\cos a, \dots, \cos e$ có bốn số bằng $0$ và một số bằng $\pm 1$. Xét bảng các trường hợp suy ra $\max P = 2$ (khi $\cos b = \pm 1$, các $\cos$ còn lại bằng $0$) và $\min P = -5$ (khi $\cos c = -1$, các $\cos$ còn lại bằng $0$). *(Nguyễn Minh Đức).*

## Bài T8/477
**Đề bài.** Cho $H$ nằm trong $\triangle ABC$, $K$ là trực tâm $\triangle ABH$. Đường thẳng qua $H$ vuông góc $BC$ cắt $AK$ tại $E$; đường thẳng qua $H$ vuông góc $AC$ cắt $BK$ tại $F$. Chứng minh $CH \perp EF$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/481/figures/hinh-16-t8-477.svg' | relative_url }}" alt="Hình vẽ giải Bài T8/477">
  <figcaption>Minh họa Bài T8/477</figcaption>
</figure>

**Lời giải.**
- **Cách 1.** Dùng bổ đề $AC \perp BD \Leftrightarrow AB^2 + CD^2 = AD^2 + BC^2$, áp dụng cho 4 cặp đường vuông góc $(EH, AB)$, $(CF, AH)$, $(AF, BH)$, $(CH, BE)$ rồi cộng vế thu được $CF^2 + EH^2 = FH^2 + CE^2 \Rightarrow CH \perp EF$.
- **Cách 2 (Nguyễn Văn Dũng, Hà Nội).** Gọi $M, N$ là hình chiếu của $H$ trên $CA, BC$; $P = BF \cap AH$, $Q = AE \cap BH$. Ta có $\overline{HM}\cdot\overline{HF} = \overline{HP}\cdot\overline{HA} = \overline{HQ}\cdot\overline{HB} = \overline{HN}\cdot\overline{HE} = k$. Phép nghịch đảo cực $H$, phương tích $k$ biến $EF \mapsto (NMH)$ và $CH \mapsto CH$. Vì $CH$ là đường kính của $(NMH)$ nên $CH \perp EF$. *(Hồ Quang Vinh).*

## Bài T9/477
**Đề bài.** Với $S_n = 1 + \dfrac{1}{2} + \dots + \dfrac{1}{n}$, chứng minh với mỗi $\varepsilon \in (0; 1)$ tồn tại $n \in \mathbb{N}^*$ sao cho $\{S_n\} \le \varepsilon$.

**Lời giải.** Chọn $k \in \mathbb{N}^*$ sao cho $\dfrac{1}{k+1} < \varepsilon$. Vì $(S_n)$ tăng và $\lim S_n = +\infty$, chọn $m \in \mathbb{N}^*$ với $S_k < m$, tồn tại $n \ge k$ sao cho $S_n < m < S_{n+1}$. Khi đó $[S_{n+1}] \ge m > S_n$, suy ra $\{S_{n+1}\} = S_{n+1} - [S_{n+1}] \le S_{n+1} - S_n = \dfrac{1}{n+1} \le \dfrac{1}{k+1} < \varepsilon$. *(Đặng Hùng Thắng).*

## Bài T10/477
**Đề bài.** Tìm số màu $k$ nhỏ nhất để tô các số $1, 2, \dots, 20$ sao cho không có 3 số cùng màu nào lập thành cấp số cộng.

**Lời giải.** $k = 3$. Cách tô 3 màu: Màu 1: $\{1, 2, 6, 7, 9, 18, 20\}$; Màu 2: $\{3, 4, 11, 12, 15, 16\}$; Màu 3: $\{5, 8, 10, 13, 14, 17, 19\}$. Nếu tô bằng 2 màu, xét 3 số liên tiếp $9, 10, 11$:
- Nếu $10$ khác màu $9$ và $11$: thì $7$ và $13$ cùng màu với $10$, tạo cấp số cộng $7, 10, 13$ (mâu thuẫn).
- Nếu $10$ cùng màu $9$ (khác $11$): thì $8$ cùng màu $11$, $5$ và $14$ cùng màu $9$, $1$ và $6$ cùng màu $11$, tạo cấp số cộng $1, 6, 11$ (mâu thuẫn). *(Vũ Đình Hòa).*

## Bài T11/477
**Đề bài.** Cho $x_1 = -\pi, x_2 = -1$ và $x_{n+2} = x_{n+1} + \log_2\dfrac{9 + 3(\cos x_{n+1} - \cos x_n) - \cos x_{n+1}\cos x_n}{8 + \sin^2 x_n}$. Chứng minh $(x_n)$ hội tụ và tìm giới hạn.

**Lời giải.** Rút gọn biểu thức trong logarit thành $\dfrac{3 + \cos x_{n+1}}{3 + \cos x_n}$, suy ra $x_{n+2} - \log_2(3 + \cos x_{n+1}) = x_2 - \log_2(3 + \cos x_1) = -2$, tức $x_{n+1} = \log_2(3 + \cos x_n) - 2$. Quy nạp được $-\pi \le x_n \le 0$. Hàm $f(x) = \log_2(3 + \cos x) - 2 - x$ nghịch biến trên $(-\pi; 0]$ nên $f(x) \ge f(0) = 0$, suy ra $(x_n)$ tăng và bị chặn trên bởi $0$. Giới hạn $a$ thỏa $f(a) = 0 \Leftrightarrow a = 0$. Vậy $\lim x_n = 0$. *(Nguyễn Văn Mậu).*

## Bài T12/477
**Đề bài.** Cho tứ giác $ABCD$ nội tiếp $(O)$. Phân giác ngoài các góc $\widehat{DAB}, \widehat{ABC}, \widehat{BCD}, \widehat{CDA}$ lần lượt cắt nhau tại $X, Y, Z, T$; $E, F$ là trung điểm $XZ, YT$. Chứng minh: 1) $XYZT$ nội tiếp và $XZ \perp YT$; 2) $O, E, F$ thẳng hàng.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/481/figures/hinh-17-t12-477.svg' | relative_url }}" alt="Hình vẽ giải Bài T12/477">
  <figcaption>Minh họa Bài T12/477</figcaption>
</figure>

**Lời giải.** Gọi $\alpha, \beta, \gamma, \delta$ là số đo các góc $A, B, C, D$.
1. Ta có $\widehat{TXY} = \widehat{AXB} = \dfrac{\alpha + \beta}{2}$ và $\widehat{TZY} = \dfrac{\gamma + \delta}{2}$, cộng lại bằng $180^\circ$, nên $XYZT$ nội tiếp. Gọi $K$ là giao phân giác trong $\widehat{DAB}, \widehat{CBA}$ và $I = XZ \cap YT$. Dễ thấy $X, K, Z$ thẳng hàng (cùng cách đều $AD, BC$) và $XAKB$ nội tiếp, nên $\widehat{IXY} = \widehat{KAB} = \dfrac{\alpha}{2}$; tương tự $\widehat{IYX} = \dfrac{\gamma}{2}$, suy ra $\widehat{IXY} + \widehat{IYX} = \dfrac{\alpha + \gamma}{2} = 90^\circ \Rightarrow XZ \perp YT$.
2. Gọi $M, N, P$ là giao điểm thứ hai của $(O)$ với $XY, YZ, ZT$. Do $M, P$ là trung điểm các cung $ABC, CDA$ nên $O$ là trung điểm $MP$. Từ $XAKB$ nội tiếp suy ra $MN \parallel XZ$; tương tự $NP \parallel YT$. Theo Thales, $\dfrac{XM}{XY} = \dfrac{ZN}{ZY} = \dfrac{ZP}{ZT}$. Áp dụng bổ đề trung điểm đoạn thẳng trong tứ giác $XYZT$, suy ra trung điểm $O$ của $MP$ thuộc $EF$. *(Nguyễn Minh Hà).*

## Bài L1/477
**Đề bài.** Chất điểm $M$ chuyển động tròn đều bán kính $R$ ngược chiều kim đồng hồ, tốc độ góc $\omega$. Hai trục $Ox, Oy$ tiếp xúc quỹ đạo tại $P, Q$; $M_x, M_y$ là hình chiếu của $M$ trên $Ox, Oy$. Gốc thời gian $t = 0$ tại $P$. Tìm thời điểm đầu tiên để $M_x M_y$ lớn nhất, nhỏ nhất và tính các khoảng cách đó.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/481/figures/hinh-18-l1-477.svg' | relative_url }}" alt="Hình vẽ giải Bài L1/477">
  <figcaption>Minh họa Bài L1/477: Chuyển động tròn đều tiếp xúc trục tọa độ</figcaption>
</figure>

**Lời giải.** Sau thời gian $t$, góc quay $\alpha = \omega t$, tọa độ $x = R(1 + \sin\alpha)$, $y = R(1 - \cos\alpha)$. Khoảng cách:
$$M_x M_y = \sqrt{x^2 + y^2} = R\sqrt{3 + 2(\sin\alpha - \cos\alpha)}.$$
Theo BĐT Bunyakovsky, $-\sqrt{2} \le \sin\alpha - \cos\alpha \le \sqrt{2}$, nên:
- $\max M_x M_y = R\sqrt{3 + 2\sqrt{2}}$, đạt lần đầu tại $\alpha = \dfrac{3\pi}{4} \Rightarrow t = \dfrac{3\pi}{4\omega}$.
- $\min M_x M_y = R\sqrt{3 - 2\sqrt{2}}$, đạt lần đầu tại $\alpha = \dfrac{7\pi}{4} \Rightarrow t = \dfrac{7\pi}{4\omega}$. *(Nguyễn Xuân Quang).*

## Bài L2/477
**Đề bài.** Hai thấu kính hội tụ $L_1, L_2$ đồng trục có $f_1 = 20\text{ cm}$, $f_2 = 30\text{ cm}$, khoảng cách $O_1 O_2 = 100\text{ cm}$. Đặt vật sáng $AB$ trước $L_1$ bao nhiêu cm để ảnh cuối cùng $A_2 B_2$ là ảnh thật và $A_2 B_2 = \dfrac{3}{8} AB$?

**Lời giải.** Ta có $d_1' = \dfrac{20 d_1}{d_1 - 20}$, $d_2 = 100 - d_1' = \dfrac{80 d_1 - 2000}{d_1 - 20}$, và
$$d_2' = \frac{d_2 f_2}{d_2 - f_2} = \frac{48 d_1 - 1200}{d_1 - 28}, \quad K = K_1 K_2 = \frac{d_1'}{d_1}\cdot\frac{d_2'}{d_2} = \frac{12}{d_1 - 28}.$$
Để $A_2 B_2$ là ảnh thật ($d_2' > 0$) thì $d_1 < 25\text{ cm}$ ($d_1 \neq 20$) hoặc $d_1 > 28\text{ cm}$. Từ $|K| = \dfrac{3}{8} \Rightarrow \left|\dfrac{12}{d_1 - 28}\right| = \dfrac{3}{8}$, tìm được $d_1 = 60\text{ cm}$ (nhận) và $d_1 = -4\text{ cm}$ (loại). Vậy đặt vật cách $L_1$ là $60\text{ cm}$. *(Đinh Thị Thái Quỳnh).*
