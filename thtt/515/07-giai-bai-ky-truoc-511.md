---
layout: thtt_article
title: "Giải bài kỳ trước (Bài T1/511 – T12/511, L1/511 – L2/511)"
slug: "07-giai-bai-ky-truoc-511"
section: "Giải bài kỳ trước"
author: "Nhiều tác giả"
issue: 515
month: 5
year: 2020
magazine_pages: "23–31"
lang: vi
permalink: /thtt/515/07-giai-bai-ky-truoc-511/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/515/photos/sec-giai-bai-ky-truoc.webp' | relative_url }}" alt="Chuyên mục Giải bài kỳ trước">
</figure>

**Bài T1/511.** *Tìm tất cả các số tự nhiên có $6$ chữ số sao cho nó là bình phương của một số nguyên đồng thời là lập phương của một số nguyên khác.*

*Lời giải (Nguyễn Việt Hải).* Gọi số cần tìm là $n = x^2 = y^3$ ($x, y \in \mathbb{Z}$). Suy ra $y = \left(\frac{x}{y}\right)^2$. Đặt $t = \frac{x}{y} = \frac{r}{s}$ với $(r, s) = 1$, suy ra $r^2 = s^2 t^2 \implies s = 1$, nên $t \in \mathbb{Z}$ và $n = t^6$.
Vì $100000 \le t^6 < 1000000$ nên $46 < t^2 < 100$, suy ra $t^2 \in \{49, 64, 81\}$, tức $t \in \{\pm 7, \pm 8, \pm 9\}$. Vậy có ba số thỏa mãn:
$$117649 = 343^2 = 49^3, \qquad 262144 = 512^2 = 64^3, \qquad 531441 = 729^2 = 81^3.$$

**Bài T2/511.** *Cho $\triangle ABC$ có $\widehat{A} = 30^\circ, \; \widehat{B} = 20^\circ$. Trên cạnh $AB$ lấy điểm $D$ sao cho $AD = BC$. Tính số đo góc $\widehat{BCD}$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/515/figures/fig-07-t2.svg' | relative_url }}" alt="Hình vẽ Bài T2/511">
</figure>

*Lời giải (Vũ Đình Hòa).* Gọi $E$ là giao điểm đường trung trực cạnh $BC$ và cạnh $AB$, suy ra $\widehat{AEC} = 2\widehat{EBC} = 40^\circ$ và $\widehat{BEC} = 140^\circ$. Trên nửa mặt phẳng bờ $CE$ không chứa $A$ dựng tam giác đều $CEM$. Khi đó $\widehat{BEM} = 80^\circ$ và $EB = EC = EM = CM$. Trong tam giác cân $EBM$ có $\widehat{EBM} = 50^\circ \implies \widehat{CBM} = 30^\circ$. Suy ra $\triangle CBM = \triangle EAC$ (g.c.g) $\implies AE = BC = AD$, do đó $D \equiv E$ và $\widehat{BCD} = \widehat{BCE} = 20^\circ$.

**Bài T3/511.** *Cho $a^2 + b^2 + 16 = 8a + 6b$ ($a, b \in \mathbb{R}$). Chứng minh: a) $10 \le 4a + 3b \le 40$; b) $7b \le 24a$.*

*Lời giải (Phạm Thị Bạch Ngọc).* Viết lại giả thiết: $(a - 4)^2 + (b - 3)^2 = 9$.
a) Theo BĐT Bunyakovsky: $(4a + 3b - 25)^2 = [4(a-4) + 3(b-3)]^2 \le (4^2 + 3^2)[(a-4)^2 + (b-3)^2] = 25 \cdot 9$, suy ra $10 \le 4a + 3b \le 40$.
b) Tương tự: $(-24a + 7b + 75)^2 = [-24(a-4) + 7(b-3)]^2 \le (24^2 + 7^2) \cdot 9 = 625 \cdot 9 = 75^2$, suy ra $-24a + 7b + 75 \le 75 \iff 7b \le 24a$.

**Bài T4/511.** *Cho nửa đường tròn $(O)$ đường kính $BC$ và điểm $G$ bên trong sao cho $\widehat{BGO} = 135^\circ$. Đường vuông góc với $GB$ tại $G$ cắt nửa đường tròn tại $A$. Đường tròn $(I)$ nội tiếp $\triangle ABC$ tiếp xúc $BC, CA$ tại $D, E$. Chứng minh $G$ nằm trên $ED$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/515/figures/fig-07-t4.svg' | relative_url }}" alt="Hình vẽ Bài T4/511">
</figure>

*Lời giải (Nguyễn Thanh Hồng).* Ta có $\widehat{AGO} = 360^\circ - 135^\circ - 90^\circ = 135^\circ$. Dựng $A'$ trên tia $GA$ với $GB = GA'$ suy ra $\triangle OGA' = \triangle OGB \implies OA' = OB \implies A' \equiv A$, nên $\triangle AGB$ vuông cân tại $G$. Do đó $\widehat{GAB} = 45^\circ$, suy ra $A, I, G$ thẳng hàng. Gọi $F$ là tiếp điểm của $(I)$ với $AB$, suy ra $\triangle AGE = \triangle AGF$. Các điểm $B, D, G, I, F$ cùng thuộc đường tròn đường kính $BI$, suy ra $\widehat{IGD} = 180^\circ - \frac{\widehat{B}}{2}$ và $\widehat{IGE} = \widehat{IGF} = \frac{\widehat{B}}{2}$. Do đó $\widehat{IGE} + \widehat{IGD} = 180^\circ$, tức $D, G, E$ thẳng hàng.

**Bài T5/511.** *Cho $x, y, z > 0$ thỏa mãn $x + y \le 2z$. Tìm giá trị nhỏ nhất của $P = \frac{x}{y+z} + \frac{y}{x+z} - \frac{x+y}{2z}$.*

*Lời giải (Nguyễn Anh Dũng).* Từ $z \ge \frac{x+y}{2} \ge \sqrt{xy} \implies z^2 \ge xy$. Biến đổi trực tiếp:
$$P = \frac{z(x - y)^2 + (x + y)(z^2 - xy)}{2z(y + z)(x + z)} \ge 0.$$
Đẳng thức xảy ra khi $x = y = z$, vậy $\min P = 0$.

**Bài T6/511.** *Chứng minh $\left(\frac{x+y}{x-y}\right)^{2020} + \left(\frac{y+z}{y-z}\right)^{2020} + \left(\frac{z+x}{z-x}\right)^{2020} > \frac{2^{2010}}{3^{1009}}$ với $x, y, z$ đôi một khác nhau.*

*Lời giải (Tạ Duy Phượng).* Trước hết $\frac{2^{2010}}{3^{1009}} = \frac{8}{9}\left(\frac{2}{3}\right)^{1007} < 1$ (lưu ý: nếu đề là $\frac{2^{1010}}{3^{1009}}$ thì cũng $< 1$). Nếu một trong ba số bằng $0$, vế trái $\ge 2 > 1$. Nếu $xyz \neq 0$, theo nguyên lí Dirichlet có hai số cùng dấu, giả sử $xy > 0$, khi đó $\left(\frac{x+y}{x-y}\right)^2 = 1 + \frac{4xy}{(x-y)^2} > 1$, nên vế trái $> 1 > \frac{2^{1010}}{3^{1009}}$.

**Bài T7/511.** *Giải hệ phương trình vòng quanh $2020$ ẩn: $x_{k+1} = x_k^3 - 3x_k$ ($k = 1, \dots, 2020$, $x_{2021} = x_1$).*

*Lời giải (Trần Hữu Nam).* Nếu $|x_1| > 2$ thì $|x_2| = |x_1||x_1^2 - 3| > 2$, quy nạp $|x_i| > 2 \; \forall i$, dẫn đến $|x_1 \cdots x_{2020}| = |x_1 \cdots x_{2020}| \prod_{i=1}^{2020}(|x_i|^2 - 3)$ (vô lý). Vậy $|x_1| \le 2$. Đặt $x_1 = 2\cos\alpha$ ($\alpha \in [0; \pi]$), suy ra $x_k = 2\cos(3^{k-1}\alpha)$ và $\cos(3^{2020}\alpha) = \cos\alpha$. Giải ra:
$$\alpha = \frac{k \cdot 2\pi}{3^{2020} + 1} \quad \left(k = 0, 1, \dots, \frac{3^{2020}+1}{2}\right) \qquad \text{hoặc} \qquad \alpha = \frac{k \cdot 2\pi}{3^{2020} - 1} \quad \left(k = 0, 1, \dots, \frac{3^{2020}-1}{2}\right).$$

**Bài T8/511.** *Cho $\triangle ABC$ vuông tại $A$, đường cao $AH$. $I \in AH$, $CI$ cắt $AB$ tại $E$. $F \in AC$ sao cho $EF \parallel BC$. Đường qua $F$ vuông góc $CE$ tại $N$ cắt $BI$ tại $M$. $D = AN \cap BC$. Chứng minh $M, N, D, C$ đồng viên.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/515/figures/fig-07-t8.svg' | relative_url }}" alt="Hình vẽ Bài T8/511">
</figure>

*Lời giải (Hồ Quang Vinh).* Gọi $T = MN \cap AB$, $L = BM \cap AC$, $K = CM \cap AB$. Dễ thấy $F$ là trực tâm $\triangle CET \implies BC \perp CT$, hay $\triangle BCT$ vuông tại $C$. Dùng Ceva cho $\triangle ABC$ với $AH, BL, CE$ đồng quy và Menelaus cho $\triangle ACK$ với hai cát tuyến $TMF, BLM$ thu được $KB = KT$. Do $\triangle BCT$ vuông tại $C$ nên $KB = KC$, tức $\triangle KBC$ cân tại $K$. Biến đổi góc định hướng: $(CB, CK) \equiv (BC, BK) \equiv (CA, CT) \equiv (NA, NT) \pmod{\pi}$ (do $A, N, C, T$ đồng viên), suy ra $M, N, D, C$ đồng viên.

**Bài T9/511.** *Cho $x, y \in \mathbb{R}$. Tìm giá trị nhỏ nhất của $P = \sin^4 x \left(\sin^4 y + \cos^4 y + \frac{9}{8}\cos^2 x \sin^2 2y\right) + \cos^4 x$.*

*Lời giải (Nguyễn Minh Đức).* Đặt $a = \sin^2 x, b = \cos^2 x, c = \sin^2 y, d = \cos^2 y$ ($0 \le a, b, c, d \le 1$, $a+b=c+d=1$). Khi đó:
$$P = a^2 + b^2 + \frac{a^2 cd}{2}(9b - 4) = \frac{1}{2} + \frac{1}{2}(a-b)^2 + \frac{a^2 cd}{2}(9b - 4).$$
- Nếu $9b - 4 \ge 0$ thì $P \ge \frac{1}{2}$.
- Nếu $9b - 4 < 0$, dùng $cd \le \frac{1}{4}$ suy ra $P \ge a^2 + (1-a)^2 + \frac{a^2}{8}[9(1-a) - 4] = \frac{1}{8}(1-a)(2-3a)^2 + \frac{1}{2} \ge \frac{1}{2}$.
Vậy $\min P = \frac{1}{2}$, đạt tại $x = \frac{\pi}{4}, y = 0$.

**Bài T10/511.** *Tìm tất cả hàm số $f: \mathbb{R} \to \mathbb{R}$ thỏa mãn $f(2f(x) + 2y) = x + f(2f(y) + x), \; \forall x, y \in \mathbb{R}$.*

*Lời giải (Nguyễn Văn Mậu).* Thay $y = -f(x)$ suy ra $f(2f(-f(x)) + x) = f(0) - x$, nên $f$ toàn ánh. Chọn $a \in \mathbb{R}$ sao cho $f(a) = 0$; thế $y = a$ được $f(2f(x) + 2a) = x + f(x) \; (2)$, suy ra $f$ đơn ánh. Thế $x = 0$ vào $(2)$ được $f(0) = -a$. Thay $x = 0$ vào PT đầu được $f(2f(0) + 2y) = f(2f(y)) \implies f(y) = y - a$. Thử lại $f(t) = t + c$ ($c \in \mathbb{R}$ tùy ý) thỏa mãn.

**Bài T11/511.** *Có $n \ge 2$ đội bóng đá vòng tròn (thắng 3, hòa 1, thua 0). Sau giải không có hai đội nào bằng điểm nhau. Hỏi khoảng cách tối thiểu về điểm giữa đội đứng đầu và đội đứng cuối là bao nhiêu?*

*Lời giải (Đặng Hùng Thắng).* Khoảng cách tối thiểu là $d(n) = n - 1$ (với mọi $n \ge 2$, trừ $n = 2$ có $d(2) = 3$). Chứng minh bằng quy nạp cho $n \ge 4$: tồn tại giải đấu mà điểm của $n$ đội lập thành dãy số nguyên liên tiếp $n - 2, n - 1, \dots, 2n - 3$ (xét 3 trường hợp $m = 3k, 3k+1, 3k+2$ ở bước quy nạp).

**Bài T12/511.** *Cho $\triangle ABC$ có đường tròn bàng tiếp góc $A$ tâm $I$ tiếp xúc $BC, CA, AB$ tại $M, N, P$. $E = MN \cap BI, \; F = MP \cap CI$. $BC$ cắt $AE, AF$ tại $G, D$. Chứng minh $AI$ song song với đường thẳng qua $M$ và tâm đường tròn Euler của $\triangle AGD$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/515/figures/fig-07-t12.svg' | relative_url }}" alt="Hình vẽ Bài T12/511">
</figure>

*Lời giải (Nguyễn Minh Hà).* Gọi $(S)$ là đường tròn Euler của $\triangle AGD$, $Q = AI \cap BC$. Biến đổi góc thu được $\widehat{PFI} = \frac{\widehat{A}}{2} = \widehat{PAI}$, nên $APIF$ nội tiếp $\implies \widehat{IFA} = 90^\circ$, tức $CF \equiv IF \perp AF \equiv AD$, suy ra $FA = FD$. Tương tự $EA = EG$ và $ME \parallel AD, \; MG = MD$. Do đó $(S)$ chính là đường tròn ngoại tiếp $\triangle MEF$. Tiếp tục biến đổi góc:
$$\widehat{SMC} = 90^\circ - \widehat{MEF} + \widehat{PMB} = 90^\circ - \frac{\widehat{C}}{2} + \frac{\widehat{B}}{2} = \widehat{QAB} + \widehat{QBA} = \widehat{AQC},$$
suy ra $MS \parallel AQ \equiv AI$.

**Bài L1/511.** *Con lắc đơn dao động điều hòa trong không khí với chu kì $T_0 = 2{,}0000\text{ s}$. Tích điện cho con lắc rồi đặt trong điện trường đều nằm ngang, khi cân bằng dây treo lệch góc $\alpha = 3^\circ$. Xác định chu kì $T$ trong điện trường.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/515/figures/fig-07-l1.svg' | relative_url }}" alt="Hình vẽ Bài L1/511">
</figure>

*Lời giải (Đinh Thị Thái Quỳnh).* Ta có $\tan\alpha = \frac{qE}{mg} = \tan 3^\circ$, gia tốc hiệu dụng $g' = \sqrt{g^2 + \left(\frac{qE}{m}\right)^2} = \frac{g}{\cos 3^\circ}$. Do đó:
$$T = T_0 \sqrt{\cos 3^\circ} \approx 1{,}9986\text{ s}.$$

**Bài L2/511.** *Đặt điện áp $u = U_0 \cos\omega t$ vào hai đầu tụ điện. Tại $t_1$: $u_1 = 60\text{ V}, \; i_1 = \sqrt{3}\text{ A}$; tại $t_2$: $u_2 = 60\sqrt{2}\text{ V}, \; i_2 = \sqrt{2}\text{ A}$. Tìm $U_0, I_0$.*

*Lời giải (Nguyễn Xuân Quang).* Vì $u$ và $i$ vuông pha nên $\left(\frac{i}{I_0}\right)^2 + \left(\frac{u}{U_0}\right)^2 = 1$. Thay hai cặp giá trị vào giải hệ thu được $U_0 = 120\text{ V}, \; I_0 = 2\text{ A}$.
