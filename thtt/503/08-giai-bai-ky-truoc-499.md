---
layout: thtt_article
title: "Giải bài kỳ trước (T1/499 – T12/499, L1/499 – L2/499)"
slug: 08-giai-bai-ky-truoc-499
section: "Giải bài kỳ trước"
author: "Nhiều tác giả"
issue: 503
month: "05"
year: 2019
magazine_pages: "22–29"
pages: [24, 25, 26, 27, 28, 29, 30, 31]
lang: vi
permalink: /thtt/503/08-giai-bai-ky-truoc-499/
---

<figure class="thtt-fig">
<img src="{{ '/public/thtt/503/photos/header-giai-bai-ky-truoc.webp' | relative_url }}" alt="Tiêu đề mục Giải bài kỳ trước">
</figure>

**Bài T1/499.** *Tìm các số nguyên dương $x, y$ sao cho $x^y + y^x = 100$.*

**Lời giải.** Do biểu thức $x^y + y^x$ đối xứng với $x, y$ nên giả sử $1 \le x \le y$. Nếu $x \ge 4$ thì $x^y \ge x^x \ge 4^4 = 256 > 100$, do đó $x \le 3$.
- Với $x = 1$: $1 + y = 100 \Rightarrow y = 99$ (thỏa mãn).
- Với $x = 2$: $2^y + y^2 = 100$. Nếu $y \le 5 \Rightarrow 2^y + y^2 \le 57 < 100$; nếu $y = 6 \Rightarrow 2^6 + 6^2 = 100$ (thỏa mãn); nếu $y \ge 7 \Rightarrow 2^y + y^2 \ge 177 > 100$.
- Với $x = 3$: $3^y + y^3 = 100$. Nếu $y = 3 \Rightarrow 54 < 100$; nếu $y \ge 4 \Rightarrow 3^y + y^3 \ge 145 > 100$.

Vậy bài toán có 4 nghiệm $(x; y) \in \{(1; 99), (99; 1), (2; 6), (6; 2)\}$.
— *Nguyễn Việt Hải* *(nhiều bạn học sinh ở Phú Thọ, Hà Nội, Hưng Yên, Nghệ An, TP. Hồ Chí Minh giải đúng).*

---

**Bài T2/499.** *Cho tam giác $ABC$ có ba góc nhọn. Vẽ phía ngoài tam giác các tam giác vuông cân tại $A$ là $ABD$ và $ACE$. Gọi $J$ và $K$ lần lượt là hình chiếu vuông góc của $D$ và $E$ trên đường thẳng $BC$. Chứng minh tam giác $AJK$ vuông cân.*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/503/figures/hinh-27-t2-499.svg' | relative_url }}" alt="Hình vẽ Bài T2/499: Tam giác AJK vuông cân tại A">
<figcaption>Hình vẽ Bài T2/499.</figcaption>
</figure>

**Lời giải.** Gọi $O$ và $Q$ thứ tự là trung điểm của $BD$ và $CE$. Vì $\triangle ADB$ vuông cân tại $A$, $\triangle JBD$ vuông tại $J$ nên các tam giác $OAD, ODJ, OJB, OAB$ cân tại $O$. Do đó:

$$2\widehat{ODJ} + 2\widehat{ODA} + 2\widehat{OBA} + 2\widehat{OJB} = 360^\circ \Leftrightarrow \widehat{JOB} + 2\widehat{OJA} + 2\widehat{AJB} = 180^\circ.$$

Mà $\widehat{JOB} + 2\widehat{OJA} + \widehat{AOB} = 180^\circ$ (vì $\triangle JOA$ cân tại $O$) $\Rightarrow 2\widehat{AJB} = \widehat{AOB} = 90^\circ \Rightarrow \widehat{AJB} = 45^\circ$. (1)

Tương tự tại $Q$: $\widehat{QAE} + \widehat{AEQ} + \widehat{QCK} + \widehat{QKC} + \widehat{QKA} + \widehat{QAK} = 360^\circ \Leftrightarrow \widehat{AKC} + \widehat{AEQ} = 180^\circ \Rightarrow \widehat{AKC} = 135^\circ \Rightarrow \widehat{AKJ} = 45^\circ$. (2)

Từ (1) và (2) suy ra $\triangle AJK$ vuông cân tại $A$.
— *Nguyễn Thị Trường* *(nhiều bạn ở Nghệ An, Quảng Ngãi, Phú Thọ, Vĩnh Phúc, Hà Nội giải đúng sớm).*

---

**Bài T3/499.** *Giải phương trình $\dfrac{1}{\sqrt{3x^2 + x^3}} + 2\sqrt{\dfrac{x}{3x + 1}} = \dfrac{3}{2}$.*

**Lời giải.** Điều kiện: $-3 < x < -\dfrac{1}{3}$ hoặc $x > 0$.
- Với $-3 < x < -\dfrac{1}{3}$: $(x - 1)(x + 2)^2 \le 0$ và $\dfrac{x - 5}{4(3x + 1)} > 0$ nên $3x^2 + x^3 = 4 + (x - 1)(x + 2)^2 \le 4$ và $2\sqrt{\dfrac{x}{3x + 1}} = \sqrt{\dfrac{5}{4} + \dfrac{x - 5}{4(3x + 1)}} > \sqrt{\dfrac{5}{4}} > 1$. Suy ra $\text{VT} > \dfrac{1}{\sqrt{4}} + 1 = \dfrac{3}{2} = \text{VP}$.
- Với $0 < x \le 1$: $x^3 \le x \Rightarrow 3x^2 + x^3 \le 3x^2 + x$ và $\dfrac{(1 - x)(11x + 4)}{4(3x^2 + x)} \ge 0$ nên:
  $$\text{VT} \ge \frac{1 + 2x}{\sqrt{3x^2 + x}} = \sqrt{\frac{9}{4} + \frac{(1 - x)(11x + 4)}{4(3x^2 + x)}} \ge \frac{3}{2}.$$
  Dấu bằng xảy ra khi $x = 1$.
- Với $x > 1$: tương tự, $\text{VT} < \dfrac{3}{2}$.

Vậy phương trình có nghiệm duy nhất $x = 1$.
— *Phạm Thị Bạch Ngọc* *(tuyên dương bạn Lê Ngọc Tùng, Hà Nội).*

---

**Bài T4/499.** *Cho tam giác $ABC$ vuông tại $A$, $AC = 2AB$. Vẽ đường cao $AH$ của tam giác $ABC$. Trên tia đối của tia $AH$ lấy điểm $K$ sao cho $AH = 2AK$. Tính tổng $\widehat{AKB} + \widehat{HAB}$.*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/503/figures/hinh-28-t4-499.svg' | relative_url }}" alt="Hình vẽ Bài T4/499: Tam giác vuông ABC với AC = 2AB và điểm K trên tia đối AH">
<figcaption>Hình vẽ Bài T4/499.</figcaption>
</figure>

**Lời giải.**
- *Cách 1.* Do $\dfrac{AC}{AB} = 2 \Rightarrow \dfrac{HC}{HB} = 4$. Mà $AH^2 = BH\cdot CH \Rightarrow AH = 2BH$. Gọi $D$ là trung điểm $AH$, ta có $BH = HD = DA = AK$. Do đó $\triangle BHD$ vuông cân tại $H \Rightarrow \widehat{BDH} = 45^\circ$. Mặt khác $BD^2 = 2HD^2 = DA\cdot DK \Rightarrow \triangle BDA \backsim \triangle KDB$ (c.g.c) $\Rightarrow \widehat{AKB} = \widehat{ABD}$. Vậy $\widehat{AKB} + \widehat{HAB} = \widehat{ABD} + \widehat{DAB} = \widehat{BDH} = 45^\circ$.
- *Cách 2.* Gọi $M$ là trung điểm $AC \Rightarrow HM = \dfrac{1}{2}AC = AB$ và $\widehat{MHA} = \widehat{HAC}$, suy ra $\widehat{BAK} = \widehat{MHB}$. Lại có $AK = HB \Rightarrow \triangle AKB = \triangle HBM$ (c.g.c) $\Rightarrow \widehat{AKB} = \widehat{HBM}$. Do đó $\widehat{AKB} + \widehat{HAB} = \widehat{HBM} + \widehat{ACB} = \widehat{AMB} = 45^\circ$.
— *Nguyễn Thanh Hồng* *(nhiều bạn ở Nghệ An, Cần Thơ, Vĩnh Phúc, Quảng Ngãi có lời giải tốt).*

---

**Bài T5/499.** *Cho các số thực $x, y$ thỏa mãn $y - 2x + 4 < 0$. Tìm giá trị nhỏ nhất của biểu thức $P = x^2 - 4y + \dfrac{4(x^2 - 4y)}{(y - 2x + 4)^2}$.*

**Lời giải.** Ta có $2x - y - 4 > 0$ và $(x - 4)^2 \ge 0 \Rightarrow x^2 - 4y \ge 4(2x - y - 4) > 0$. Do đó:

$$P \ge 4(2x - y - 4) + \frac{16(2x - y - 4)}{(2x - y - 4)^2} = 4\left(2x - y - 4 + \frac{4}{2x - y - 4}\right) \ge 16.$$

Dấu bằng xảy ra khi $x = 4, y = 2$. Vậy $\min P = 16$.
— *Nguyễn Anh Dũng* *(các bạn Lê Ngọc Tùng, Trương Ngọc Tâm, Lê Văn Mạnh, Lê Văn Quang Trung có bài giải tốt).*

---

**Bài T6/499.** *Tìm các số thực dương $x, y, z$ thỏa mãn hệ phương trình*

$$\begin{cases} x^2 + y^2 + z^2 + xyz = 4 \\ \left(\dfrac{1}{x^9} + \dfrac{1}{y^9} + \dfrac{1}{z^9}\right)(1 + 2xyz) = 9. \end{cases}$$

**Lời giải.** Áp dụng bất đẳng thức Cauchy:

$$4 = x^2 + y^2 + z^2 + xyz \ge 4\sqrt[4]{(xyz)^3} \Rightarrow xyz \le 1.$$

Mặt khác:

$$9 = \left(\frac{1}{x^9} + \frac{1}{y^9} + \frac{1}{z^9}\right)(1 + 2xyz) \ge \frac{3(1 + 2xyz)}{(xyz)^3} \Rightarrow 3 \ge \frac{1}{(xyz)^3} + \frac{2}{(xyz)^2} \Rightarrow xyz \ge 1.$$

Suy ra $xyz = 1$ và mọi bất đẳng thức đều xảy ra dấu bằng $\Rightarrow x = y = z = 1$.
— *Nguyễn Minh Đức* *(rất nhiều bạn THPT và bạn THCS Trương Ngọc Tâm, Thanh Hóa giải đúng).*

---

**Bài T7/499.** *Cho $a, b, c$ là các số thực dương thỏa mãn $a^3 + b^3 + c^3 = 3$. Tìm giá trị nhỏ nhất của biểu thức $M = \dfrac{a^2}{b} + \dfrac{b^2}{c} + \dfrac{c^2}{a}$.*

**Lời giải** *(của bạn Nguyễn Quang Minh, Nam Định; Đỗ Cao Bách Tùng, Thanh Hóa và một số bạn khác).* Ta có:

$$M(ab + bc + ca) = 3 + \frac{ca^3}{b} + \frac{ab^3}{c} + \frac{bc^3}{a} + ab^2 + bc^2 + ca^2$$

$$= \left(1 + \frac{ab^3}{c} + ca^2\right) + \left(1 + \frac{bc^3}{a} + ab^2\right) + \left(1 + \frac{ca^3}{b} + bc^2\right) \ge 3ab + 3bc + 3ca.$$

Chia hai vế cho $ab + bc + ca > 0$ ta có $M \ge 3$. Khi $a = b = c = 1$ thì $M = 3$. Vậy $\min M = 3$.
— *Vũ Đình Hòa* *(nhiều bạn ở Bình Định, Hà Nội, Nam Định, Quảng Bình, Quảng Trị, Sóc Trăng, Thanh Hóa, Thừa Thiên Huế, TP. Hồ Chí Minh, Trà Vinh, Vĩnh Long giải đúng).*

---

**Bài T8/499.** *Cho tam giác $ABC$ nội tiếp đường tròn $(O)$ và có tâm đường tròn nội tiếp là $I$. $M$ là trung điểm của $AI$. $K$ thuộc $BC$ sao cho $IK \perp IO$. $Q$ thuộc $(O)$ sao cho $AQ \parallel IK$. $QM$ cắt $BC$ tại $H$. $G$ thuộc $AK$ sao cho $HG \parallel QI$. $QK$ cắt $(O)$ tại $L$ khác $Q$. Chứng minh rằng $\widehat{GIK} = \widehat{IAL}$.*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/503/figures/hinh-29-t8-499.svg' | relative_url }}" alt="Hình vẽ Bài T8/499: Đường tròn (O), (omega) và các góc định hướng">
<figcaption>Hình vẽ Bài T8/499.</figcaption>
</figure>

**Lời giải** *(theo bạn Nguyễn Đức Toàn, 11A1, THPT chuyên Lê Quý Đôn, Đà Nẵng).*
*Bổ đề (Định lý Reim):* Cho $A, B, C, D$ cùng thuộc 1 đường tròn. Lấy $E, F$ lần lượt nằm trên $AD$ và $BC$ sao cho $A, B, E, F$ cùng nằm trên một đường tròn. Khi đó $EF \parallel DC$.

*Trở lại bài toán:* Gọi $D = AI \cap (O)$, $E = DQ \cap BC$, $G' = EI \cap AK$. Đường tròn $(IQK)$ cắt lại $AK$ tại $J$, $QJ$ cắt lại $AI$ tại $M'$. Bằng góc định hướng $\pmod{\pi}$, ta có $\triangle DBQ \backsim \triangle DEB$ ngược hướng, suy ra $E, Q, K, I$ cùng thuộc đường tròn $(\omega)$ và $DI^2 = DB^2 = DE\cdot DQ \Rightarrow DI$ tiếp xúc với $(\omega)$. Từ đó $K$ là điểm chính giữa cung $\widehat{QI}$ của $(\omega)$. Tiếp tục biến đổi góc định hướng thu được $\triangle M'AJ \backsim \triangle M'QA$ ngược hướng $\Rightarrow M'A^2 = M'J\cdot M'Q = M'I^2 \Rightarrow M' \equiv M$, tức $Q, H, J$ thẳng hàng. Sau đó chứng minh $E, J, H, G'$ đồng viên và áp dụng định lý Reim suy ra $HG' \parallel QI \Rightarrow G' \equiv G$ (hay $E, G, I$ thẳng hàng). Cuối cùng $(IG, IK) \equiv (IE, IK) \equiv (QE, QK) \equiv (QD, QL) \equiv (AD, AL) \pmod{\pi}$, suy ra $\widehat{GIK} = \widehat{IAL}$.
— *Hồ Quang Vinh* *(ngoài bạn Toàn, các bạn Nguyễn Danh Lân, Đà Nẵng và Nguyễn Phúc Thịnh, TP. HCM cũng giải đúng).*

---

**Bài T9/499.** *Với mỗi số tự nhiên $n$, ta đặt $A_n = \left[\dfrac{n + 3}{4}\right] + \left[\dfrac{n + 5}{4}\right] + \left[\dfrac{n}{2}\right]$. Tìm tất cả các số tự nhiên $n$ sao cho số $\dfrac{n^6 - 1}{A_n}$ là một số chính phương.*

**Lời giải** *(của bạn Phan Phước Minh, 11 Toán, THPT chuyên Quốc học Huế, Thừa Thiên Huế).*
Xét 4 trường hợp $n = 4k, 4k + 1, 4k + 2, 4k + 3$, ta luôn có $A_n = n + 1$. Ta có $P = \dfrac{n^6 - 1}{n + 1} = (n^3 - 1)(n^2 - n + 1)$. Đặt $d = (n^2 - n + 1, n^3 - 1) \Rightarrow d \mid 2$, mà $n^2 - n + 1$ lẻ nên $d = 1$. Do đó $n^2 - n + 1 = a^2 \Leftrightarrow (2a - 2n + 1)(2a + 2n - 1) = 3 \Rightarrow n = 1$ hoặc $n = 0$. Thử lại chỉ có $n = 1$ thỏa mãn.
— *Đặng Hùng Thắng* *(các bạn ở Phú Thọ, Hà Nội, Quảng Bình, Nam Định, Thanh Hóa, TP. HCM giải tốt).*

---

**Bài T10/499.** *Ta gọi "vết" của một tam giác là tỉ số giữa độ dài cạnh ngắn nhất và độ dài cạnh dài nhất của tam giác đó. Với một hình vuông có cạnh bằng $2019$ đơn vị dài, tồn tại hay không số nguyên dương $n$ và cách phân hoạch hình vuông này thành $n$ hình tam giác thỏa mãn: i) Không có tam giác nào có cạnh dài hơn cạnh hình vuông; ii) Tổng tất cả các "vết" của $n$ tam giác thu được không vượt quá $\dfrac{n^2 + 6n - 9}{n^2}$.*

**Lời giải.** Chuẩn hóa cạnh hình vuông bằng $1$. Với mỗi tam giác $\Delta_i$ có các cạnh $1 \ge a_i \ge b_i \ge c_i > 0$, ta có "vết" $V_i = \dfrac{c_i}{a_i} \ge c_i a_i \ge 2S(\Delta_i)$. Dấu bằng $c_i a_i = 2S(\Delta_i)$ chỉ xảy ra nếu $\Delta_i$ vuông với hai cạnh góc vuông $a_i, c_i$, vô lý vì $a_i \ge b_i \ge c_i$. Vậy $V_i > 2S(\Delta_i) \Rightarrow \displaystyle\sum_{i=1}^n V_i > 2\sum_{i=1}^n S(\Delta_i) = 2$. Trong khi đó $\dfrac{n^2 + 6n - 9}{n^2} = 2 - \dfrac{(n - 3)^2}{n^2} \le 2$. Vậy không tồn tại cách phân hoạch thỏa mãn.
— *Trần Hữu Nam* *(rất tiếc không có bạn nào giải được bài này).*

---

**Bài T11/499.** *Cho dãy số $\{u_n\}_{n \in \mathbb{N}^*}$ xác định bởi $u_1 = 1,\; u_{n+1} = \sqrt{n(n + 1)}\cdot\dfrac{u_n}{u_n^2 + n}$. a) Tính $\lim_{n \to +\infty} u_n$. b) Tìm $\left[\dfrac{\sqrt{2018}}{u_{2018}}\right]$.*

**Lời giải.** a) Đặt $v_n = \dfrac{\sqrt{n + 1}}{u_{n+1}}$, ta có $v_1 = 1,\; v_{n+1} = v_n + \dfrac{1}{v_n} \Rightarrow v_{k+1}^2 = v_k^2 + \dfrac{1}{v_k^2} + 2$. Cộng từ $k = 1$ đến $n - 1$ thu được $v_n^2 = \displaystyle\sum_{k=1}^{n-1}\frac{1}{v_k^2} + 2n - 1 > 2n - 1$. Từ đó $\displaystyle\sum_{k=1}^{n-1}\frac{1}{v_k^4} < \frac{3}{2}$, áp dụng Cauchy–Schwarz suy ra:

$$2n - 1 < v_n^2 < 2n - 1 + \sqrt{\frac{3}{2}(n - 1)}.$$

Theo nguyên lý kẹp ta có $\lim_{n \to +\infty} u_n = \dfrac{1}{\sqrt{2}}$.

b) Từ câu a) có $\sqrt{4035} < \dfrac{\sqrt{2018}}{u_{2018}} < \sqrt{4035 + \sqrt{\dfrac{3}{2}\cdot 2017}} \Rightarrow \left[\dfrac{\sqrt{2018}}{u_{2018}}\right] = 63$.
— *Như Hoàng* *(hai bạn Nguyễn Danh Lân, Đà Nẵng và Dương Hải Đăng, Đồng Nai giải đúng bằng định lý Stolz–Cesaro).*

---

**Bài T12/499.** *Cho tam giác nhọn $ABC$. Các điểm $M, N$ thuộc đoạn $BC$ và các điểm $P, Q$ theo thứ tự thuộc các đoạn $CA, AB$ sao cho $MNPQ$ là hình vuông. Các đường tròn nội tiếp các tam giác $APQ, BQM, CPN$ theo thứ tự tiếp xúc với $PQ, QM, PN$ tại $X, Y, Z$. Chứng minh rằng $AX \perp YZ$.*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/503/figures/hinh-30-t12-499.svg' | relative_url }}" alt="Hình vẽ Bài T12/499: Hình vuông MNPQ nội tiếp tam giác ABC và ba đường tròn nội tiếp">
<figcaption>Hình vẽ Bài T12/499.</figcaption>
</figure>

**Lời giải** *(của bạn Nguyễn Xuân Huy, 11T1, THPT chuyên ĐHSP Hà Nội).*
Gọi $T$ là tiếp điểm đường tròn nội tiếp $\triangle ABC$ với $BC$; theo bổ đề quen thuộc $AB - AC = TB - TC$. Vì $BC \parallel QP$, phép vị tự tâm $A$ tỉ số $k = \dfrac{AB}{AQ}$ biến $X$ thành $T$, suy ra $A, X, T$ thẳng hàng. Đặt cạnh hình vuông $MNPQ$ bằng $x$. Tính hiệu bình phương khoảng cách:

$$(XY^2 - XZ^2) - (TY^2 - TZ^2) = x\big((AB - AC) - (TB - TC)\big) = 0.$$

Theo định lí bốn điểm, $AX \equiv XT \perp YZ$.
— *Nguyễn Minh Hà* *(ngoài bạn Huy, còn hai bạn Nguyễn Đăng Khoa, Phú Thọ và Nguyễn Đức Toàn, Đà Nẵng giải đúng).*

---

**Bài L1/499.** *Đồ thị li độ theo thời gian của chất điểm 1 (đường 1) và chất điểm 2 (đường 2) như hình vẽ, tốc độ cực đại của chất điểm 2 là $4\pi\text{ (cm/s)}$. Không kể thời điểm $t = 0$, thời điểm hai chất điểm có cùng li độ lần thứ 5 là bao nhiêu?*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/503/figures/hinh-31-l1-499.svg' | relative_url }}" alt="Đồ thị li độ theo thời gian Bài L1/499">
<figcaption>Hình vẽ Bài L1/499.</figcaption>
</figure>

**Lời giải.** Từ đồ thị: $A_1 = A_2 = 6\text{ cm}$, $T_1 = \dfrac{T_2}{2} \Rightarrow \omega_1 = 2\omega_2$. Vì $v_{2\max} = A_2\omega_2 = 4\pi \Rightarrow \omega_2 = \dfrac{2\pi}{3}\text{ rad/s},\; \omega_1 = \dfrac{4\pi}{3}\text{ rad/s}$. Phương trình li độ: $x_1 = 6\cos\left(\dfrac{4\pi}{3}t - \dfrac{\pi}{2}\right),\; x_2 = 6\cos\left(\dfrac{2\pi}{3}t - \dfrac{\pi}{2}\right)$. Giải $x_1 = x_2$ thu được $t = 3k$ hoặc $t = 0{,}5 + k \Rightarrow t \in \{0{,}5;\; 1{,}5;\; 2{,}5;\; 3;\; 3{,}5; \dots\}$. Vậy lần thứ 5 ứng với $t = 3{,}5\text{ s}$.
— *Đinh Thị Thái Quỳnh* *(các bạn ở Thừa Thiên Huế và Hà Nội giải đúng).*

---

**Bài L2/499.** *Cho mạch điện xoay chiều $AB$ gồm hai đoạn mạch $AM$ (điện trở thuần $R$) và $MB$ (cuộn dây $L, r$ nối tiếp tụ $C$ thay đổi được). Đặt điện áp xoay chiều $U$ không đổi, $f = 50\text{ Hz}$. Tăng dần $C$ từ $0$ đến $\infty$ thu được đồ thị $U_{MB}(C)$ như hình vẽ. Tìm $r$.*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/503/figures/hinh-32-l2-499.svg' | relative_url }}" alt="Đồ thị U_MB theo điện dung C Bài L2/499">
<figcaption>Hình vẽ Bài L2/499.</figcaption>
</figure>

**Lời giải.** Ta có $U_{MB} = \dfrac{U\sqrt{r^2 + (Z_L - Z_C)^2}}{\sqrt{(r + R)^2 + (Z_L - Z_C)^2}}$ (1). Khi $C = 0 \Rightarrow U_{MB} = U = 100\text{ V}$. Khi $C = \dfrac{10^{-4}}{\pi}\text{ F}$ thì $U_{MB}$ cực tiểu, tức $Z_L = Z_C = 100\,\Omega \Rightarrow \dfrac{100r}{R + r} = 25 \Rightarrow R = 3r$ (2). Khi $C \to \infty$ ($Z_C \approx 0$) thì $U_{MB} = 50\text{ V} \Rightarrow 50 = \dfrac{100\sqrt{r^2 + 100^2}}{\sqrt{(r + R)^2 + 100^2}}$ (3). Từ (2) và (3) suy ra $r = 50\,\Omega$.
— *Nguyễn Xuân Quang* *(chúc mừng bạn Lê Như Minh, Thừa Thiên Huế giải đúng).*
