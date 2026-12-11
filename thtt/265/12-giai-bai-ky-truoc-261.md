---
layout: thtt_article
title: "Giải bài kì trước (Các bài của số 261 và T3, T4/THCS; T3, T4/THPT)"
slug: "12-giai-bai-ky-truoc-261"
section: "Giải bài kì trước"
author: "Ban biên tập THTT"
issue: 265
month: "07"
year: 1999
magazine_pages: "14–24"
pages: "14–24"
lang: vi
permalink: /thtt/265/12-giai-bai-ky-truoc-261/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/265/photos/banner-giai-bai-ky-truoc.webp' | relative_url }}" alt="Chuyên mục Giải bài kì trước">
</figure>

## Bài T1/261

**Đề bài.** Giải phương trình nghiệm nguyên:
$$(x+1999)(x+1975) = 3^y - 81.$$

**Lời giải** *(Hoàng Ngọc Minh, 8C, THCS Việt Trì, Phú Thọ)*. Đặt $t = x + 1987$ ($t \in \mathbb{Z}$), phương trình trở thành:
$$(t + 12)(t - 12) = 3^y - 81 \iff t^2 = 3^y + 63. \tag{2}$$

- Nếu $y < 0$: vế phải không nguyên nên phương trình vô nghiệm.
- Nếu $y$ lẻ: $3^y \equiv -1 \pmod{4} \implies t^2 \equiv 2 \pmod{4}$, vô lí.
- Nếu $y$ chẵn: đặt $y = 2k$ ($k \in \mathbb{N}$).
  - Với $k = 0 \implies y = 0$: $(2) \implies t^2 = 64 \implies t = \pm 8$, cho hai nghiệm $(x, y) \in \{(-1979, 0),\ (-1995, 0)\}$.
  - Với $k \ge 1$: $(2) \implies t^2 = 3^2(3^{2k-2} + 7)$, suy ra $3^{2k-2} + 7 = a^2$ ($a \in \mathbb{Z}$), hay:
    $$(|a| + 3^{k-1})(|a| - 3^{k-1}) = 7 \implies \begin{cases} |a| + 3^{k-1} = 7, \\ |a| - 3^{k-1} = 1. \end{cases}$$
    Từ đó $3^{k-1} = 3 \implies k = 2 \implies y = 4$. Thay vào $(2)$ được $t = \pm 12$, cho $x = -1999$ hoặc $x = -1975$.

Vậy phương trình có $4$ nghiệm nguyên: $(-1979, 0)$, $(-1995, 0)$, $(-1999, 4)$ và $(-1975, 4)$.

*Nhận xét:* Có nhiều học sinh từ Sơn La, Yên Bái, Thái Nguyên, Bắc Ninh, Hà Tây, Vĩnh Phúc, Hà Nội, Hải Phòng, Nam Định, Thanh Hóa, Khánh Hòa, Đồng Tháp gửi lời giải tốt. *(Tố Nguyên)*

## Bài T2/261

**Đề bài.** Xét các tổng
$$S_n = \frac{1}{n+1} + \frac{2}{2n+1} + \dots + \frac{n+1}{(n+1)n+1} \qquad (n \in \mathbb{N}^*).$$
Tìm số thực $a$ lớn nhất thỏa mãn $S_n > a$ với mọi $n \in \mathbb{N}^*$.

**Lời giải.** Với mọi $n, k \in \mathbb{N}^*$, ta luôn có:
$$\frac{k}{kn+k} \le \frac{k}{kn+1} < \frac{k}{kn} \iff \frac{1}{n+1} \le \frac{k}{kn+1} < \frac{1}{n}, \tag{1}$$
trong đó dấu bằng bên trái xảy ra khi và chỉ khi $k = 1$.

Cho $k$ chạy từ $1$ đến $n+1$ rồi cộng từng vế $n+1$ bất đẳng thức $(1)$ ta được:
$$1 < S_n < 1 + \frac{1}{n} \qquad \forall n \in \mathbb{N}^*. \tag{2}$$

Từ $(2)$ suy ra $a = 1$ thỏa mãn, nên giá trị lớn nhất của $a$ thỏa mãn $a \ge 1$. Với mọi số thực $a_0 > 1$, ta có $a_0 - 1 > 0$ nên chọn được số nguyên dương $N > \dfrac{1}{a_0 - 1}$, tức $\dfrac{1}{N} < a_0 - 1$. Kết hợp với $(2)$ ta có $S_N < 1 + \dfrac{1}{N} < a_0$, trái với yêu cầu bài toán. Do đó $a \le 1$, suy ra giá trị lớn nhất cần tìm là $a = 1$.

*Nhận xét:* Chỉ có 28 bài giải đúng; nhiều bạn quên chứng minh loại trừ trường hợp $a > 1$. Một số lời giải tốt đến từ Khánh Hòa, Hà Nội, Hải Dương. *(Đặng Viễn)*

## Bài T3/261

**Đề bài.** Cho hình thang $ABCD$ với $AD \parallel BC$. Gọi $M, P, Q$ lần lượt là trung điểm các đoạn thẳng $CD, AM, BM$. Tìm điều kiện về độ dài hai đáy hình thang để giao điểm của hai đường thẳng $DP$ và $CQ$ nằm trong tam giác $ABM$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/265/figures/fig-12-t3.svg' | relative_url }}" alt="Hình vẽ lời giải Bài T3/261">
  <figcaption>Hình vẽ Bài T3/261</figcaption>
</figure>

**Lời giải.** Đặt $BC = a$, $AD = b$. Gọi $J = CQ \cap AD$, $K = DP \cap BC$, $N = DP \cap CQ$, $H = DP \cap AB$ và $I = CQ \cap AB$. Qua $M$ kẻ đường thẳng song song với $AD$ cắt $CQ$ tại $E$ và cắt $DK$ tại $F$.

Ta có $ADMF$ và $BCME$ là các hình bình hành, suy ra:
$$DJ = 2ME = 2a, \qquad CK = 2MF = 2b.$$

Để $N$ nằm trong $\triangle AMB$ thì $N$ phải thuộc đoạn $[PH]$ và đoạn $[QI]$, tức là:
$$\frac{DP}{DN} \le 1 \le \frac{DH}{DN}, \tag{1}$$
$$\frac{CQ}{CN} \le 1 \le \frac{CI}{CN}. \tag{2}$$

Vì $\dfrac{DN}{NK} = \dfrac{DJ}{CK} = \dfrac{2a}{2b} = \dfrac{a}{b}$ nên $\dfrac{DN}{DK} = \dfrac{a}{a+b} = \dfrac{2a}{2a+2b}$. Lại có $\dfrac{DP}{DK} = \dfrac{1}{4}$ (do $P$ là trung điểm $AM$ và $MF \parallel AD$, $M$ là trung điểm $CD$), suy ra:
$$\frac{DP}{DN} = \frac{DP}{DK} : \frac{DN}{DK} = \frac{1}{4} : \frac{2a}{2a+2b} = \frac{a+b}{4a}.$$
Do đó $\dfrac{DP}{DN} \le 1 \iff a+b \le 4a \iff a \ge \dfrac{b}{3}$.

Mặt khác, từ $\dfrac{DH}{HK} = \dfrac{AD}{BK} = \dfrac{b}{2b - a}$ (với $2b > a$, hay tính tỉ số $\dfrac{DH}{DK} = \dfrac{b}{3b - a}$), ta có:
$$\frac{DH}{DN} = \frac{DH}{DK} : \frac{DN}{DK} = \frac{b}{3b - a} : \frac{2a}{2a + 2b} = \frac{b(a+b)}{a(3b-a)}.$$
Ta thấy $\dfrac{DH}{DN} \ge 1 \iff ab + b^2 \ge 3ab - a^2 \iff (a-b)^2 \ge 0$, luôn đúng.

Vậy điều kiện $(1)$ tương đương với $a \ge \dfrac{b}{3}$. Hoàn toàn tương tự, $(2)$ tương đương với $b \ge \dfrac{a}{3}$. Kết hợp lại, $N$ nằm trong $\triangle ABM$ khi và chỉ khi:
$$\frac{1}{3} \le \frac{BC}{AD} \le 3.$$

*Nhận xét:* Đa số thí sinh chỉ chứng minh được một chiều bất đẳng thức. Các lời giải tốt đến từ Sơn La, Hải Phòng, Thanh Hóa, Phú Thọ, Hải Dương, Hà Nội, Nam Định, Quảng Ngãi. *(Vũ Kim Thủy)*

## Bài T4/261

**Đề bài.** Cho tam giác $ABC$ với các đường phân giác trong $BE$ và $CF$. Lấy điểm $M$ trên đoạn thẳng $EF$. Gọi $S_A, S_B, S_C$ là diện tích các tam giác $MBC, MCA, MAB$ tương ứng. Chứng minh rằng:
$$\frac{\sqrt{S_B} + \sqrt{S_C}}{\sqrt{S_A}} \le \sqrt{\frac{AC + AB}{BC}}.$$
Đẳng thức xảy ra khi nào?

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/265/figures/fig-12-t4.svg' | relative_url }}" alt="Hình vẽ lời giải Bài T4/261">
  <figcaption>Hình vẽ Bài T4/261</figcaption>
</figure>

**Lời giải.** Đặt $BC = a$, $CA = b$, $AB = c$. Kẻ $MH, MI, MK$ lần lượt vuông góc với $BC, CA, AB$ tại $H, I, K$. Kẻ $FP, FQ$ lần lượt vuông góc với $BC, CA$ tại $P, Q$. Đoạn $EP$ cắt $MH$ tại $N$. Theo định lí Talet:
$$\frac{MN}{FP} = \frac{EM}{EF} = \frac{MI}{FQ}.$$
Vì $CF$ là phân giác nên $FP = FQ$, suy ra $MN = MI$. Tương tự (kẻ đường vuông góc từ $E$ xuống $BC, BA$) ta được $NH = MK$. Do đó:
$$MI + MK = MN + NH = MH.$$

Áp dụng bất đẳng thức Bunhiacôpxki:
$$\sqrt{2S_B} + \sqrt{2S_C} = \sqrt{b \cdot MI} + \sqrt{c \cdot MK} \le \sqrt{(b+c)(MI+MK)} = \sqrt{(b+c) \cdot MH} = \sqrt{\frac{b+c}{a}} \cdot \sqrt{2S_A}.$$
Suy ra:
$$\frac{\sqrt{S_B} + \sqrt{S_C}}{\sqrt{S_A}} \le \sqrt{\frac{b+c}{a}}.$$

Đẳng thức xảy ra khi và chỉ khi $\dfrac{MI}{MK} = \dfrac{b}{c}$, hay $MI \cdot c = MK \cdot b$. Lấy $M'$ đối xứng với $M$ qua đường phân giác $AD$, kẻ $M'I' \perp AB$, $M'K' \perp AC$ thì $M'I' = MI$ và $M'K' = MK$. Khi đó:
$$S_{M'AB} = \frac{1}{2}M'I' \cdot c = \frac{1}{2}MI \cdot c = \frac{1}{2}MK \cdot b = \frac{1}{2}M'K' \cdot b = S_{M'AC},$$
suy ra $M'$ nằm trên trung tuyến xuất phát từ $A$ của $\triangle ABC$. Vậy đẳng thức xảy ra khi $M$ là giao điểm của $EF$ với tia $Ax$ (đường đối trung kẻ từ $A$, tức đường đối xứng của trung tuyến qua phân giác $AD$).

*Nhận xét:* Tất cả 69 bài gửi về đều chứng minh được bất đẳng thức, song nhiều bạn chưa chỉ ra cách dựng tường minh điểm $M$ để đẳng thức xảy ra. Một số cách xác định khác được các bạn nêu: dựng $T = FP \cap EH$ với $\dfrac{PT}{PF} = \dfrac{c}{b}$; hoặc lấy $J = AM \cap BC$ với $BJ = \dfrac{ab^2}{b^2+c^2}$; hoặc xác định $M \in EF$ theo tỉ số $\dfrac{ME}{MF} = \dfrac{b(a+b)}{c(a+c)}$. *(Việt Hải)*

## Bài T5/261

**Đề bài.** Cho các số thực $x_1, x_2, x_3, x_4$ thỏa mãn $x_1 + x_2 + x_3 + x_4 = 0$ và $|x_1| + |x_2| + |x_3| + |x_4| = 1$. Tìm giá trị lớn nhất của $\displaystyle\prod_{1 \le i < j \le 4} (x_j - x_i)$ *(tích các hiệu dương)*.

**Lời giải** *(Phạm Ngọc Lợi, lớp 11 Toán, PTNK Hải Dương)*. Không mất tổng quát giả sử $x_4 \ge x_3 \ge x_2 \ge x_1$ và đặt $S = \displaystyle\prod_{4 \ge i > j \ge 1} (x_i - x_j)$. Áp dụng bất đẳng thức Côsi cho $6$ số không âm:
$$\sqrt{2}(x_4 - x_3) + \sqrt{2}(x_2 - x_1) + (x_4 - x_2) + (x_3 - x_1) + (2 - \sqrt{2})(x_4 - x_1) + (2 + \sqrt{2})(x_3 - x_2) \ge 6\sqrt[6]{4S}.$$
Thu gọn vế trái ta được $3(x_4 + x_3 - x_2 - x_1) \ge 6\sqrt[6]{4S}$, hay:
$$2\sqrt[6]{4S} \le x_4 + x_3 - x_2 - x_1 \le |x_4| + |x_3| + |x_2| + |x_1| = 1.$$
Từ đó $S \le \dfrac{1}{256}$. Đẳng thức đạt được khi:
$$x_4 = \frac{2+\sqrt{2}}{8}, \quad x_3 = \frac{2-\sqrt{2}}{8}, \quad x_2 = \frac{\sqrt{2}-2}{8}, \quad x_1 = \frac{-2-\sqrt{2}}{8}.$$
Vậy $\max S = \dfrac{1}{256}$.

*Nhận xét:* Các lời giải tốt đến từ Hải Dương, Khánh Hòa, Hà Nội, Vĩnh Phúc. *(Nguyễn Văn Mậu)*

## Bài T6/261

**Đề bài.** Giả sử $x \ge 1$ là số hữu tỉ mà tồn tại dãy số nguyên $(a_n)$ ($n = 0, 1, 2, \dots$) và hằng số $c \neq 0$ sao cho $\displaystyle\lim_{n \to +\infty}(cx^n - a_n) = 0$. Chứng minh rằng $x$ là số nguyên.

**Lời giải.** Viết $x = \dfrac{p}{q}$ với $p, q \in \mathbb{N}^*$ và $(p, q) = 1$. Từ giả thiết giới hạn, tồn tại $m \in \mathbb{N}^*$ sao cho với mọi $n \ge m$:
$$|cx^n - a_n| < \frac{1}{p+q}.$$
Do $x \ge 1$, $c \neq 0$ và $\lim(cx^n - a_n) = 0$, không thể có vô hạn $n$ mà $a_n = 0$; do đó có thể chọn $m$ sao cho $a_m \neq 0$.

Với mọi $n \ge m$, từ $pcx^n = qcx^{n+1}$ ta có:
$$|pa_n - qa_{n+1}| \le |pcx^n - pa_n| + |qcx^{n+1} - qa_{n+1}| < \frac{p}{p+q} + \frac{q}{p+q} = 1.$$
Vì $pa_n - qa_{n+1} \in \mathbb{Z}$, suy ra $pa_n - qa_{n+1} = 0$, hay $a_{n+1} = \dfrac{p}{q}a_n$. Do đó với mọi $n \ge m$:
$$a_n = \left(\frac{p}{q}\right)^{n-m} a_m.$$
Vì $a_n \in \mathbb{Z}$ và $(p, q) = 1$ nên $a_m \vdots q^{n-m}$ với mọi $n \ge m$. Kết hợp $a_m \neq 0$ suy ra $q = 1$, tức $x \in \mathbb{Z}$.

*Nhận xét:* Các lời giải tốt đến từ Hà Nội, Hải Dương, Hải Phòng, Thanh Hóa, Thừa Thiên – Huế, TP. Hồ Chí Minh, Khánh Hòa. *(Nguyễn Minh Đức)*

## Bài T7/261

**Đề bài.** Cho tam giác $ABC$. Các đường phân giác trong xuất phát từ $A, B, C$ cắt đường tròn ngoại tiếp $\triangle ABC$ tại $A_1, B_1, C_1$ tương ứng. Chứng minh rằng:
$$AA_1 \cdot BB_1 \cdot CC_1 \ge 16R^2 r,$$
trong đó $R$ và $r$ lần lượt là bán kính đường tròn ngoại tiếp và nội tiếp $\triangle ABC$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/265/figures/fig-12-t7.svg' | relative_url }}" alt="Hình vẽ lời giải Bài T7/261">
  <figcaption>Hình vẽ Bài T7/261</figcaption>
</figure>

**Lời giải.** Đặt $BC = a$, $CA = b$, $AB = c$. Áp dụng định lí Ptôlêmê cho tứ giác nội tiếp $ABA_1C$:
$$AA_1 \cdot BC = AB \cdot A_1C + AC \cdot A_1B \implies a \cdot AA_1 = c \cdot A_1C + b \cdot A_1B.$$
Vì $AA_1$ là phân giác góc $A$ nên $A_1$ là trung điểm cung $BC$, do đó $A_1B = A_1C = 2R\sin\dfrac{A}{2}$ (theo định lí hàm số sin). Suy ra:
$$AA_1 = \frac{2R(b+c)}{a}\sin\frac{A}{2}.$$
Tương tự ta có $BB_1 = \dfrac{2R(c+a)}{b}\sin\dfrac{B}{2}$ và $CC_1 = \dfrac{2R(a+b)}{c}\sin\dfrac{C}{2}$. Nhân ba đẳng thức lại:
$$AA_1 \cdot BB_1 \cdot CC_1 = \frac{8R^3(a+b)(b+c)(c+a)}{abc}\sin\frac{A}{2}\sin\frac{B}{2}\sin\frac{C}{2} = \frac{2R^2 r(a+b)(b+c)(c+a)}{abc} \ge 16R^2 r,$$
vì $r = 4R\sin\dfrac{A}{2}\sin\dfrac{B}{2}\sin\dfrac{C}{2}$ và $(a+b)(b+c)(c+a) \ge 8abc$. Đẳng thức xảy ra khi $a = b = c$.

*Nhận xét:* Rất nhiều học sinh trên cả nước giải đúng và gọn bài này. *(Vũ Đình Hòa)*

## Bài T8/261

**Đề bài.** Giả sử một tứ diện đều được phân chia thành một số tứ diện nhỏ sao cho tổng thể tích các hình cầu ngoại tiếp các tứ diện nhỏ bằng thể tích hình cầu ngoại tiếp tứ diện ban đầu. Chứng minh rằng các tứ diện nhỏ là tứ diện đều.

**Lời giải** *(Hoàng Minh Sen, 11G1, PTTH Nghi Lộc I – Nghệ An)*. Dễ dàng chứng minh bổ đề: nếu một tứ diện có thể tích $V$ nội tiếp mặt cầu bán kính $R$ thì
$$V \le \frac{8\sqrt{3}}{27}R^3,$$
và đẳng thức xảy ra khi và chỉ khi tứ diện đó là tứ diện đều.

Gọi $V, V^*, R$ lần lượt là thể tích tứ diện đều ban đầu, thể tích hình cầu ngoại tiếp và bán kính mặt cầu ngoại tiếp của nó; tương tự gọi $V_i, V_i^*, R_i$ ($i = 1, 2, \dots, n$) cho $n$ tứ diện nhỏ. Ta có:
$$V = \sum_{i=1}^n V_i \le \frac{8\sqrt{3}}{27}\sum_{i=1}^n R_i^3 = \frac{8\sqrt{3}}{27}\cdot \frac{3}{4\pi}\sum_{i=1}^n V_i^* = \frac{8\sqrt{3}}{27}\cdot \frac{3}{4\pi}V^* = \frac{8\sqrt{3}}{27}R^3 = V.$$
Suy ra mọi bất đẳng thức đều phải là dấu bằng, tức $V_i = \dfrac{8\sqrt{3}}{27}R_i^3$ với mọi $i = 1, \dots, n$. Theo bổ đề trên, mọi tứ diện nhỏ đều là tứ diện đều.

*Nhận xét:* Có 24 bạn tham gia và tất cả đều giải đúng. Các lời giải tốt đến từ Quảng Trị, Hà Nội, Vĩnh Phúc, Thái Nguyên, Hà Tĩnh. *(Nguyễn Minh Hà)*

## Bài L1/261

**Đề bài.** Một mạch điện mắc như hình vẽ, $C_1 = C_2 = C_3 = 6\,\mu\text{F}$, $U_{MN} = 6\,\text{V}$. Tìm điện lượng dịch chuyển qua các khóa $K_1, K_2$ khi đồng thời đóng hai khóa $K_1, K_2$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/265/figures/fig-12-l1.svg' | relative_url }}" alt="Sơ đồ mạch điện 3 tụ điện và 2 khóa K1, K2">
  <figcaption>Sơ đồ mạch điện Bài L1/261</figcaption>
</figure>

**Hướng dẫn giải.** Ban đầu khi $K_1, K_2$ mở, mạch $MN$ gồm $C_1 \text{ nt } C_2 \text{ nt } C_3$, nên tổng điện tích tại các nút cô lập $A$ và $D$ bằng không: $q_A = q_D = 0$.

Khi đồng thời đóng $K_1, K_2$, mạch $MN$ trở thành $C_1 \parallel C_2 \parallel C_3$. Vì $C_1 = C_2 = C_3 = C$ nên $q'_{C1} = q'_{C2} = q'_{C3} = CU = 36\,\mu\text{C}$. Xét dấu bản tụ nối vào nút $A$ và $D$:
$$q'_A = q'_{C2} + q'_{C3} = 2CU = 72\,\mu\text{C}, \qquad q'_D = -q'_{C1} - q'_{C2} = -2CU = -72\,\mu\text{C}.$$

- Điện lượng dịch chuyển qua $K_1$ có chiều từ $D \to C$ với độ lớn $q_{K1} = |q'_D - q_D| = 72\,\mu\text{C}$.
- Điện lượng dịch chuyển qua $K_2$ có chiều từ $B \to A$ với độ lớn $q_{K2} = |q'_A - q_A| = 72\,\mu\text{C}$.

*Nhận xét:* Nhiều bạn ở Nam Định, Nghệ An, Ninh Thuận, Vĩnh Phúc, Quảng Ngãi, Bắc Ninh, Quảng Bình, Quảng Nam giải gọn và đúng. *(Mai Anh)*

## Bài L2/261

**Đề bài.** Một cái nêm có dạng $ABCD$ như hình vẽ (khối lượng $2m$, $\theta_1 = 30^\circ$, $\theta_2 = 45^\circ$) có thể trượt không ma sát trên mặt sàn. Một vật nhỏ $N$ có khối lượng $m$ bắt đầu trượt không ma sát trên mặt nêm $AB$ và $BC$ từ đỉnh $A$ (không vận tốc ban đầu).

a) Xác định gia tốc của nêm.

b) Biết $AB = BC = 0{,}5\,\text{m}$, xác định quãng đường mà nêm trượt được từ khi vật nhỏ bắt đầu trượt đến lúc nó rời khỏi nêm (lấy $g = 10\,\text{m/s}^2$).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/265/figures/fig-12-l2.svg' | relative_url }}" alt="Sơ đồ lực tác dụng lên vật trượt trên nêm ABCD">
  <figcaption>Hình vẽ Bài L2/261</figcaption>
</figure>

**Hướng dẫn giải.**

a) Khi vật nhỏ trượt trên $AB$, nêm có gia tốc $\vec{a}_1$ sang trái. Trong hệ quy chiếu gắn với nêm, vật có gia tốc $\vec{a}'_1$ hướng dọc xuống mặt $AB$ và chịu thêm lực quán tính $\vec{F}_{qt} = -m\vec{a}_1$. Chiếu định luật II Niutơn lên phương $AB$:
$$mg\cos\theta_1 + F_{qt}\sin\theta_1 = ma'_1 \implies a'_1 = g\cos\theta_1 + a_1\sin\theta_1. \tag{1}$$
Gia tốc của vật đối với đất theo phương ngang $Ox$ là $a'_{1x} - a_1 = a'_1\sin\theta_1 - a_1$. Vì sàn nhẵn và không có ngoại lực phương ngang:
$$m(a'_{1x} - a_1) - 2ma_1 = 0 \implies a'_{1x} = 3a_1. \tag{2}$$
Từ $(1)$ và $(2)$ suy ra:
$$a_1 = \frac{g\sin\theta_1\cos\theta_1}{3 - \sin^2\theta_1} = \frac{10\sqrt{3}}{11} \approx 1{,}57\,\text{m/s}^2.$$
Tương tự, khi vật trượt trên $BC$ (nghiêng góc $\theta_2 = 45^\circ$ so với phương ngang):
$$a_2 = \frac{g\sin\theta_2\cos\theta_2}{3 - \cos^2\theta_2} = 2\,\text{m/s}^2.$$

b) Gọi $s$ là quãng đường nêm trượt được và $s'_x$ là độ dịch chuyển ngang của vật đối với nêm. Do bảo toàn động lượng theo phương ngang:
$$m(s'_x - s) - 2ms = 0 \implies s = \frac{1}{3}s'_x = \frac{1}{3}DC = \frac{1}{3}(AB\sin\theta_1 + BC\cos\theta_2) \approx 0{,}20\,\text{m}.$$

*Nhận xét:* Các lời giải đầy đủ đến từ Nghệ An, Hà Nam, TP. Hồ Chí Minh, Hà Nội, Vĩnh Phúc, Khánh Hòa, Quảng Bình, Quảng Trị, Đà Nẵng, Thanh Hóa, Tuyên Quang. *(Mai Anh)*

## Các bài toán kỉ niệm 35 năm Tạp chí Toán học và Tuổi trẻ

### Bài T3/THCS

**Đề bài.** Tìm giá trị lớn nhất của biểu thức $A = 13\sqrt{x^2 - x^4} + 9\sqrt{x^2 + x^4}$ với $0 \le x \le 1$.

**Lời giải** *(của nhiều bạn)*. Áp dụng bất đẳng thức Côsi:
$$\sqrt{4(1-x^2)x^2} \le \frac{4(1-x^2) + x^2}{2} = \frac{4 - 3x^2}{2} \implies 13\sqrt{x^2 - x^4} \le \frac{52 - 39x^2}{4}. \tag{1}$$
Tương tự:
$$\sqrt{9x^2 \cdot 4(1+x^2)} \le \frac{9x^2 + 4(1+x^2)}{2} = \frac{13x^2 + 4}{2} \implies 9\sqrt{x^2 + x^4} \le \frac{39x^2 + 12}{4}. \tag{2}$$
Cộng $(1)$ và $(2)$ theo từng vế ta được $A \le 16$. Đẳng thức xảy ra khi và chỉ khi
$$\begin{cases} 4(1-x^2) = x^2, \\ 9x^2 = 4(1+x^2) \end{cases} \iff x = \frac{2\sqrt{5}}{5}.$$
Vậy $\max A = 16$.

*Nhận xét:* Có thể giải bằng bất đẳng thức Bunhiacôpxki:
$$A^2 \le (13+27)\big[13(x^2-x^4) + 3(x^2+x^4)\big] = 80(8x^2 - 5x^4) = 80\!\left[\frac{16}{5} - 5\!\left(x^2 - \frac{4}{5}\right)^2\right] \le 16^2.$$
*(Lê Thống Nhất)*

### Bài T4/THCS

**Đề bài.** Gọi $I$ là tâm đường tròn nội tiếp tam giác $ABC$. Giả sử $BC = a$, $CA = b$, $AB = c$. Chứng minh:
$$\frac{IA^2}{bc} + \frac{IB^2}{ca} + \frac{IC^2}{ab} = 1. \tag{*}$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/265/figures/fig-12-t4thcs-1.svg' | relative_url }}" alt="Hình vẽ Lời giải 1 và 2 Bài T4/THCS">
  <figcaption>Hình vẽ Lời giải 1 và 2 — Bài T4/THCS</figcaption>
</figure>

**Lời giải 1** *(Vũ Tuấn Tài, Lê Đình Tiến, Phan Văn Truyền và một số bạn khác)*. Qua $I$ dựng đường thẳng $MN \perp IC$ cắt $CA, CB$ lần lượt tại $M, N$. Dễ thấy $\angle AMI = \angle INB = \angle AIB$.

- Từ $\triangle AIM \sim \triangle ABI \implies AI^2 = AB \cdot AM \implies \dfrac{AI^2}{AB \cdot AC} = \dfrac{AM}{AC}$. $(1)$
- Từ $\triangle ABI \sim \triangle IBN \implies BI^2 = BA \cdot BN \implies \dfrac{BI^2}{BC \cdot BA} = \dfrac{BN}{BC}$. $(2)$
- Từ $\triangle AIM \sim \triangle IBN \implies IM \cdot IN = AM \cdot BN = IM^2$. $(3)$

Mặt khác:
$$CI^2 + IM^2 = CM^2 = CN^2 = CM \cdot CN = (CA - AM)(CB - BN) = CA \cdot CB + AM \cdot BN - AM \cdot BC - BN \cdot CA. \tag{4}$$
Kết hợp $(3)$ và $(4)$ suy ra $AM \cdot BC + BN \cdot CA + CI^2 = CA \cdot CB$. Chia hai vế cho $CA \cdot CB$ và dùng $(1), (2)$ ta thu được hệ thức $(*)$.

**Lời giải 2** *(Đoàn Duy Hào, Lê Tất Thắng)*. Gọi $P$ là tiếp điểm trên $AB$ của đường tròn nội tiếp $(I)$ và $T$ là tiếp điểm trên tia $AB$ của đường tròn bàng tiếp $(J)$ góc $A$. Đặt $p = \dfrac{a+b+c}{2}$, ta có $AP = p - a$, $AT = p$ và $\dfrac{AI}{AJ} = \dfrac{AP}{AT} = \dfrac{p-a}{p}$.

Mặt khác $\triangle ABI \sim \triangle AJC \implies AI \cdot AJ = AB \cdot AC = bc$. Suy ra:
$$\frac{IA^2}{bc} = \frac{IA^2}{AI \cdot AJ} = \frac{AI}{AJ} = \frac{p-a}{p}.$$
Tương tự $\dfrac{IB^2}{ca} = \dfrac{p-b}{p}$ và $\dfrac{IC^2}{ab} = \dfrac{p-c}{p}$. Cộng ba đẳng thức lại thu được $(*)$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/265/figures/fig-12-t4thcs-2.svg' | relative_url }}" alt="Hình vẽ Lời giải 3 Bài T4/THCS">
  <figcaption>Hình vẽ Lời giải 3 — Bài T4/THCS</figcaption>
</figure>

**Lời giải 3.** Gọi $D, E, F$ là các điểm đối xứng của $I$ qua $BC, CA, AB$. Dễ thấy $\angle FAI = \angle IAE = \angle BAC = \alpha$ và $AF = AE = AI$. Kí hiệu $s(XYZ)$ là diện tích $\triangle XYZ$, ta có:
$$\frac{s(AFI)}{s(ABC)} = \frac{s(AIE)}{s(ABC)} = \frac{AI \cdot AE \sin\alpha}{AB \cdot AC \sin\alpha} \implies \frac{IA^2}{bc} = \frac{s(AFIE)}{2s(ABC)}.$$
Tương tự $\dfrac{IB^2}{ca} = \dfrac{s(BDIF)}{2s(ABC)}$ và $\dfrac{IC^2}{ab} = \dfrac{s(CEID)}{2s(ABC)}$. Cộng ba đẳng thức lại (chú ý tổng diện tích lục giác $AFBDCE$ bằng $2s(ABC)$) ta được $(*)$. *(Nguyễn Đăng Phát)*

### Bài T3/THPT

**Đề bài.** Cho dãy số $(a_n)$ ($n = 1, 2, 3, \dots$) xác định bởi $a_1 > 0$ và $a_{n+1} = ca_n^2 + a_n$ với $n = 1, 2, 3, \dots$ còn $c$ là hằng số dương. Chứng minh rằng với mọi $n$:
$$a_n \ge \sqrt[n]{c^{n-1} n^n a_1^{n+1}} \qquad \text{và} \qquad a_1 + a_2 + \dots + a_n > n\!\left(na_1 - \frac{1}{c}\right).$$

**Lời giải** *(Phạm Quốc Hoàng, Hải Dương; Phạm Gia Vĩnh Anh, Hải Phòng)*. Rõ ràng $a_n > a_{n-1} > 0$.

a) Từ $a_n - a_{n-1} = ca_{n-1}^2 \iff \dfrac{1}{a_{n-1}} - \dfrac{1}{a_n} = \dfrac{ca_{n-1}}{a_n}$, viết lần lượt cho $2, 3, \dots, n$ rồi cộng theo từng vế:
$$\frac{1}{a_1} - \frac{1}{a_n} = \sum_{i=1}^{n-1}\frac{ca_i}{a_{i+1}} \implies \frac{1}{a_1} = \sum_{i=1}^{n-1}\frac{ca_i}{a_{i+1}} + \frac{1}{a_n}.$$
Áp dụng bất đẳng thức Côsi cho $n$ số dương ở vế phải:
$$\frac{1}{a_1} \ge n\sqrt[n]{c^{n-1}\frac{a_1}{a_n^2}} \implies \frac{1}{a_1^n} \ge n^n c^{n-1}\frac{a_1}{a_n^2} \implies a_n^2 \ge c^{n-1}n^n a_1^{n+1} \implies a_n \ge \sqrt{c^{n-1}n^n a_1^{n+1}}$$
*(chú ý trong đề in căn bậc $2$, lời giải rút ra $a_n \ge \sqrt{c^{n-1}n^n a_1^{n+1}}$)*.

b) Lại có:
$$\frac{1}{a_{n-1}} - \frac{1}{a_n} = \frac{ca_{n-1}}{ca_{n-1}^2 + a_{n-1}} = \frac{1}{a_{n-1} + \frac{1}{c}}.$$
Cộng từ $1$ đến $n$ rồi áp dụng bất đẳng thức Côsi (dạng cộng mẫu):
$$\frac{1}{a_1} > \frac{1}{a_1} - \frac{1}{a_{n+1}} = \sum_{i=1}^n \frac{1}{a_i + \frac{1}{c}} \ge \frac{n^2}{\sum_{i=1}^n a_i + \frac{n}{c}}.$$
Suy ra $\displaystyle\sum_{i=1}^n a_i > n^2 a_1 - \frac{n}{c} = n\!\left(na_1 - \frac{1}{c}\right)$. *(Đặng Hùng Thắng)*

### Bài T4/THPT

**Đề bài.** Gọi $A_1, B_1, C_1$ lần lượt là các điểm đối xứng của $A, B, C$ của tam giác $ABC$ qua các trục $BC, CA, AB$ tương ứng. Chứng minh rằng $A_1, B_1, C_1$ thẳng hàng khi và chỉ khi:
$$\cos A \cdot \cos B \cdot \cos C = -\frac{3}{8}.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/265/figures/fig-12-t4thpt-1.svg' | relative_url }}" alt="Hình vẽ Cách 1 Bài T4/THPT">
  <figcaption>Hình vẽ Cách 1 — Bài T4/THPT</figcaption>
</figure>

**Lời giải — Cách 1** *(của tác giả)*. Gọi $AA', BB', CC'$ là các đường cao của $\triangle ABC$. Đặt $BC = a$, $CA = b$, $AB = c$, và $\overrightarrow{AB} = \vec{m}$, $\overrightarrow{AC} = \vec{n}$. Ta có:
$$\overrightarrow{AA'} = \vec{m} + \frac{c\cos B}{a}(\vec{n} - \vec{m}) = \frac{c\cos B}{a}\vec{n} + \frac{b\cos C}{a}\vec{m}, \tag{1}$$
$$\implies \overrightarrow{AA_1} = 2\overrightarrow{AA'} = \frac{2c\cos B}{a}\vec{n} + \frac{2b\cos C}{a}\vec{m}.$$
Lại có $\overrightarrow{AB'} = \dfrac{c\cos A}{b}\vec{n} \implies \overrightarrow{BB'} = \dfrac{c\cos A}{b}\vec{n} - \vec{m}$, nên:
$$\overrightarrow{AB_1} = \overrightarrow{AB} + 2\overrightarrow{BB'} = \frac{2c\cos A}{b}\vec{n} - \vec{m}. \tag{2}$$
Tương tự:
$$\overrightarrow{AC_1} = \frac{2b\cos A}{c}\vec{m} - \vec{n}. \tag{3}$$
Từ $(1), (2), (3)$ suy ra:
$$\overrightarrow{B_1A_1} = \left(\frac{2c\cos B}{a} - \frac{2c\cos A}{b}\right)\vec{n} + \left(\frac{2b\cos C}{a} + 1\right)\vec{m},$$
$$\overrightarrow{C_1A_1} = \left(\frac{2c\cos B}{a} + 1\right)\vec{n} + \left(\frac{2b\cos C}{a} - \frac{2b\cos A}{c}\right)\vec{m}.$$
Do đó $A_1, B_1, C_1$ thẳng hàng khi và chỉ khi $\overrightarrow{B_1A_1}$ và $\overrightarrow{C_1A_1}$ cùng phương:
$$\begin{aligned}
&\left(\frac{2c\cos B}{a} - \frac{2c\cos A}{b}\right)\left(\frac{2b\cos C}{a} - \frac{2b\cos A}{c}\right) = \left(\frac{2b\cos C}{a} + 1\right)\left(\frac{2c\cos B}{a} + 1\right) \\
&\iff 4(b\cos B - a\cos A)(c\cos C - a\cos A) = (2b\cos C + a)(2c\cos B + a) \\
&\iff -4a\cos A(b\cos B + c\cos C) + 4a^2\cos^2 A = 2a(b\cos C + c\cos B) + a^2 \\
&\iff -2\cos A(\sin 2B + \sin 2C) + 4\sin A\cos^2 A = 3\sin A \quad (\text{định lí hàm số sin}) \\
&\iff -4\cos A\sin A\cos(B-C) + 4\sin A\cos^2 A = 3\sin A \\
&\iff 4\cos A\big(\cos(B-C) + \cos(B+C)\big) = -3 \\
&\iff 8\cos A\cos B\cos C = -3 \iff \cos A\cos B\cos C = -\frac{3}{8}.
\end{aligned}$$
*(Các biểu diễn vectơ trên vẫn đúng khi $\triangle ABC$ không nhọn.)*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/265/figures/fig-12-t4thpt-2.svg' | relative_url }}" alt="Hình vẽ Cách 2 Bài T4/THPT">
  <figcaption>Hình vẽ Cách 2 — Bài T4/THPT</figcaption>
</figure>

**Cách 2** *(của nhiều bạn)*. Sử dụng hai bổ đề quen thuộc:
- *Bổ đề 1 (Đường thẳng Simson):* Tập hợp các điểm có hình chiếu lên ba cạnh tam giác thẳng hàng là đường tròn ngoại tiếp tam giác đó.
- *Bổ đề 2 (Đường thẳng Ơle):* Với trực tâm $H$, trọng tâm $G$, tâm ngoại tiếp $O$ của $\triangle ABC$ ta có $\overrightarrow{OH} = 3\overrightarrow{OG}$.

Gọi $\triangle A'B'C'$ là ảnh của $\triangle ABC$ qua phép vị tự $V_G^{-2}$, và $\triangle A''B''C''$ là ảnh của $\triangle A'B'C'$ qua $V_G^{-2}$. Khi đó $V_G^4 \colon \triangle ABC \to \triangle A''B''C''$. Gọi $O''$ là tâm ngoại tiếp $\triangle A''B''C''$, ta có:
$$\begin{cases} \overrightarrow{OH} = 3\overrightarrow{OG}, \\ \overrightarrow{GO''} = 4\overrightarrow{GO} \end{cases} \implies \overrightarrow{HO''} = 2\overrightarrow{OH}.$$
Chú ý rằng $AA_1, BB_1, CC_1$ đồng quy tại $H$, còn $A_1, B_1, C_1$ lần lượt là hình chiếu vuông góc của $H$ lên $B''C'', C''A'', A''B''$. Theo Bổ đề 1, $A_1, B_1, C_1$ thẳng hàng khi và chỉ khi $H$ thuộc đường tròn ngoại tiếp $\triangle A''B''C''$ (bán kính $R'' = 4R$):
$$\begin{aligned}
HO'' = 4R &\iff 2OH = 4R \iff OH^2 = 4R^2 \iff 9OG^2 = 4R^2 \\
&\iff 9R^2 - (a^2 + b^2 + c^2) = 4R^2 \iff a^2 + b^2 + c^2 = 5R^2 \\
&\iff 2(\sin^2 A + \sin^2 B + \sin^2 C) = \frac{5}{2} \\
&\iff 1 - \cos 2A + 1 - \cos 2B + 1 - \cos 2C = \frac{5}{2} \\
&\iff -4\cos A\cos B\cos C = \frac{3}{2} \iff \cos A\cos B\cos C = -\frac{3}{8}.
\end{aligned}$$

*Nhận xét:* Có 66 bạn tham gia giải (61 bạn giải đúng). Ngoài hai cách trên còn có thể giải bằng tọa độ, diện tích hoặc tích có hướng. *(Nguyễn Minh Hà)*
