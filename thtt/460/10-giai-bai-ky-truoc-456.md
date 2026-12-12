---
layout: thtt_article
title: "Giải bài kì trước (Các bài của Số 456)"
slug: "10-giai-bai-ky-truoc-456"
section: "Giải bài kì trước"
author: "THTT"
issue: 460
month: "10"
year: 2015
magazine_pages: "18–25"
pages: "18–25"
lang: vi
permalink: /thtt/460/10-giai-bai-ky-truoc-456/
---

## Bài T1/456
*Tìm tất cả các bộ số nguyên tố sao cho tích của chúng bằng $10$ lần tổng của chúng.*

**Lời giải.** Vì tích các số nguyên tố chia hết cho $10$ nên trong bộ phải có hai số nguyên tố $2$ và $5$. Gọi các số nguyên tố còn lại là $p_1 \le p_2 \le \dots \le p_n$. Theo giả thiết:

$$2 \cdot 5 \cdot p_1 p_2 \cdots p_n = 10(2 + 5 + p_1 + p_2 + \dots + p_n) \iff p_1 p_2 \cdots p_n = 7 + p_1 + p_2 + \dots + p_n. \tag{1}$$

Từ $(1)$ suy ra $n \ge 2$.
- Với $n = 2$: $p_1 p_2 = 7 + p_1 + p_2 \iff (p_1 - 1)(p_2 - 1) = 8$. Vì $p_1 \le p_2$ nguyên tố nên $p_1 = 3,\; p_2 = 5$.
- Với $n \ge 3$:
  - Nếu $p_n = 2$, $(1)$ trở thành $2^n = 7 + 2n$, vô lí vì vế trái chẵn còn vế phải lẻ.
  - Nếu $p_n \ge 3$, đặt $s = p_1 + p_2 + \dots + p_{n-1} \ge 4$. Dùng liên tiếp bất đẳng thức $pq \ge p + q$ (với $p, q \ge 2$), ta có $p_1 p_2 \cdots p_{n-1} \ge s$. Kết hợp với $(1)$:
    $$s \cdot p_n \le 7 + s + p_n \iff (p_n - 1)(s - 1) \le 8.$$
    Do $p_n \ge 3,\; s \ge 4$ nên chỉ có thể $p_n = 3,\; s \le 5$, suy ra $(p_1; p_2) \in \{(2; 2), (2; 3)\}$; thử lại vào $(1)$ đều không thỏa mãn.

Vậy bộ số nguyên tố duy nhất thỏa mãn đề bài là $(2;\; 5;\; 3;\; 5)$.

*Nhận xét (VIỆT HẢI):* Nhiều bạn lập được đẳng thức $(1)$ và ra kết quả đúng nhưng lập luận chưa chặt chẽ; bạn Trần Minh Huy (6A, THCS Lý Tự Trọng, Vĩnh Phúc) trình bày chặt chẽ.

---

## Bài T2'/456
*Cho tam giác $ABC$ cân tại $A$ có $\widehat{BAC} = 80^\circ$. Các điểm $D, E$ theo thứ tự thuộc các cạnh $BC, CA$ sao cho $\widehat{CAD} = \widehat{ABE} = 30^\circ$. Tính số đo $\widehat{BED}$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/460/figures/fig-10-t2.svg' | relative_url }}" alt="Hình vẽ Bài T2'/456">
  <figcaption>Hình vẽ lời giải Bài T2'/456.</figcaption>
</figure>

**Lời giải.** Trên tia $BE$ lấy điểm $F$ sao cho $\triangle DBF$ cân tại $D$. Vì $\widehat{ABC} = \widehat{ACB} = 50^\circ$ và $\widehat{ABE} = 30^\circ$ nên $\widehat{DBF} = \widehat{DFB} = 20^\circ$, suy ra $\widehat{BDF} = 140^\circ$.

Mặt khác, trong $\triangle DAB$ có $\widehat{DAB} = 80^\circ - 30^\circ = 50^\circ = \widehat{DBA}$ nên $\triangle DAB$ cân tại $D$ ($DA = DB$) và $\widehat{BDA} = 80^\circ$.

Do đó $\widehat{ADF} = 140^\circ - 80^\circ = 60^\circ$ và $DF = DB = DA$, suy ra $\triangle ADF$ đều. Vì $\widehat{DAE} = 30^\circ$ nên $\widehat{FAE} = 30^\circ$, tức $AE$ là phân giác góc $DAF$ và cũng là trung trực của $DF$. Suy ra $\triangle EDF$ cân tại $E$, nên $\widehat{EDF} = \widehat{EFD} = 20^\circ$. Vậy:

$$\widehat{BED} = \widehat{EDF} + \widehat{EFD} = 40^\circ.$$

*Nhận xét (HỒ QUANG VINH):* Bài T2'/456 thay giả thiết $\widehat{BAD} = \widehat{ABE} = 30^\circ$ của Bài T2/456 bằng $\widehat{CAD} = \widehat{ABE} = 30^\circ$. Với giả thiết ban đầu, có thể tính $\cos\widehat{BED}$ bằng định lí sin và côsin (vượt chương trình lớp 7); Tòa soạn mong nhận được lời giải thuần hình học lớp 7 cho bài gốc.

---

## Bài T3/456 *(in trên tạp chí là T3/455)*
*Giải phương trình:*

$$\frac{1}{\sqrt{x}} + \frac{1}{\sqrt{2x - 1}} = \sqrt{5}\left(\frac{1}{\sqrt{6x - 1}} + \frac{1}{\sqrt{9x - 4}}\right). \tag{1}$$

**Lời giải.** Điều kiện: $x > \dfrac{1}{2}$. Chia hai vế cho $\sqrt{5}$ rồi chuyển vế:

$$\frac{1}{\sqrt{10x - 5}} - \frac{1}{\sqrt{9x - 4}} = \frac{1}{\sqrt{6x - 1}} - \frac{1}{\sqrt{5x}}.$$

Quy đồng và trục căn thức ở tử hai vế:

$$\frac{1 - x}{\sqrt{10x - 5}\sqrt{9x - 4}(\sqrt{9x - 4} + \sqrt{10x - 5})} = \frac{1 - x}{\sqrt{6x - 1}\sqrt{5x}(\sqrt{5x} + \sqrt{6x - 1})}. \tag{2}$$

- $x = 1$ là một nghiệm của $(1)$.
- Với $x \ne 1$, $(2)$ tương đương với:
  $$\sqrt{10x - 5}\sqrt{9x - 4}(\sqrt{9x - 4} + \sqrt{10x - 5}) = \sqrt{6x - 1}\sqrt{5x}(\sqrt{5x} + \sqrt{6x - 1}). \tag{3}$$
  - Nếu $x > 1$ thì $10x - 5 > 6x - 1$ và $9x - 4 > 5x$, nên vế trái $(3)$ lớn hơn vế phải $(3)$ (vô nghiệm).
  - Nếu $\dfrac{1}{2} < x < 1$ thì $10x - 5 < 6x - 1$ và $9x - 4 < 5x$, nên vế trái $(3)$ nhỏ hơn vế phải $(3)$ (vô nghiệm).

Vậy phương trình có nghiệm duy nhất $x = 1$.

*Nhận xét (NGUYỄN ANH QUÂN):* Nhiều bạn giải đúng bằng cách đặt ẩn phụ hoặc dùng bất đẳng thức Cauchy, Bunyakovsky (một số bạn ghi nhầm điều kiện $x \ge \frac{1}{2}$). Tòa soạn khen thưởng nhiều bạn học sinh THCS ở Nghệ An, Hà Nội, Quảng Ngãi, Phú Thọ, Vĩnh Phúc, Thanh Hóa, Hải Dương, Khánh Hòa, Quảng Trị, Kon Tum.

---

## Bài T4/456
*Cho hình vuông $ABCD$ cạnh $a$. Trên cạnh $AB, BC$ lần lượt lấy các điểm $M, N$ sao cho $\widehat{MDN} = 45^\circ$. Tìm vị trí của $M, N$ để độ dài đoạn thẳng $MN$ ngắn nhất.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/460/figures/fig-10-t4.svg' | relative_url }}" alt="Hình vẽ Bài T4/456">
  <figcaption>Hình vẽ lời giải Bài T4/456.</figcaption>
</figure>

**Lời giải.** Trên tia đối của tia $CB$ lấy điểm $K$ sao cho $CK = AM$. Vì $\triangle DAM = \triangle DCK$ (c.g.c) nên $DK = DM$ và $\widehat{KDC} = \widehat{MDA}$, suy ra:

$$\widehat{KDN} = \widehat{KDC} + \widehat{CDN} = \widehat{MDA} + \widehat{CDN} = 90^\circ - 45^\circ = 45^\circ = \widehat{MDN}.$$

Do đó $\triangle KDN = \triangle MDN$ (c.g.c), suy ra $MN = KN = CN + AM$. Từ đây chu vi $\triangle BMN$ không đổi:

$$MN + BM + BN = 2a.$$

Đặt $MN = x,\; BM = y,\; BN = z$. Áp dụng định lí Pythagore và bất đẳng thức $2(y^2 + z^2) \ge (y + z)^2$:

$$2x^2 \ge (2a - x)^2 \implies \sqrt{2}\,x \ge 2a - x \implies x \ge \frac{2a}{1 + \sqrt{2}} = (2\sqrt{2} - 2)a.$$

Vậy $\min MN = (2\sqrt{2} - 2)a$, đạt được khi $y = z = a(2 - \sqrt{2})$, tức $DM, DN$ lần lượt là phân giác của các góc $ADB$ và $CDB$.

*Nhận xét (NGUYỄN XUÂN BÌNH):* Bài toán có nhiều lời giải tốt từ các bạn ở Vĩnh Phúc, Hà Nội, Hải Dương, Thanh Hóa, Nghệ An, Cần Thơ, Quảng Ngãi.

---

## Bài T5/456
*Tìm các số nguyên dương $x, y$ thỏa mãn $x^4 + y^2 + 13y + 1 \le (y - 2)x^2 + 8xy$.*

**Lời giải.**
*Cách 1.* Biến đổi bất phương trình về dạng:

$$(x^2 - y + 1)^2 + y(x - 3)(x - 5) \le 0. \tag{*}$$

Vì $(x^2 - y + 1)^2 \ge 0$ và $y > 0$ nên $(x - 3)(x - 5) \le 0 \iff 3 \le x \le 5$. Do $x \in \mathbb{N}^*$ nên $x \in \{3, 4, 5\}$:
- $x = 3$: $(10 - y)^2 \le 0 \iff y = 10$.
- $x = 4$: $(17 - y)^2 - y \le 0 \iff y^2 - 35y + 289 \le 0 \iff \dfrac{35 - \sqrt{69}}{2} \le y \le \dfrac{35 + \sqrt{69}}{2}$, suy ra $y \in \{14, 15, 16, 17, 18, 19, 20, 21\}$.
- $x = 5$: $(26 - y)^2 \le 0 \iff y = 26$.

Vậy có $10$ cặp số nguyên dương $(x; y)$ thỏa mãn: $(3; 10),\; (4; 14),\; (4; 15),\; (4; 16),\; (4; 17),\; (4; 18),\; (4; 19),\; (4; 20),\; (4; 21),\; (5; 26)$.

*Cách 2.* Viết lại bất phương trình thành $(x^2 + 1)^2 + y^2 + 13y \le x^2y + 8xy$, áp dụng AM–GM cho hai số đầu: $2(x^2 + 1)y + 13y \le x^2y + 8xy \iff (x - 3)(x - 5) \le 0$, rồi giải tiếp như Cách 1.

*Nhận xét (PHẠM THỊ BẠCH NGỌC):* Tuyên dương các bạn có lời giải tốt ở Phú Thọ, Vĩnh Phúc, Hà Nội, Thanh Hóa.

---

## Bài T6/456
*Giải hệ phương trình:*

$$\begin{cases} x + y + z = 3, \\ x^2y + y^2z + z^2x = 4, \\ x^2 + y^2 + z^2 = 5. \end{cases} \tag{I}$$

**Lời giải.** Đặt $a = x - 1,\; b = y - 1,\; c = z - 1$, hệ $(I)$ trở thành:

$$\begin{cases} a + b + c = 0, \\ a^2b + b^2c + c^2a = 1, \\ a^2 + b^2 + c^2 = 2 \end{cases} \iff \begin{cases} c = -(a + b), \\ a - b + 3a^2b = 1, \\ a^2 + b^2 + ab = 1. \end{cases}$$

Từ $a^2 + b^2 + ab = 1 \iff \left(\dfrac{\sqrt{3}}{2}a\right)^2 + \left(\dfrac{1}{2}a + b\right)^2 = 1$, tồn tại $t \in [0; 2\pi)$ sao cho:

$$a = \frac{2}{\sqrt{3}}\cos t, \qquad b = \sin t - \frac{1}{\sqrt{3}}\cos t, \qquad c = -\sin t - \frac{1}{\sqrt{3}}\cos t.$$

Thay vào phương trình $a - b + 3a^2b = 1$ và rút gọn bằng công thức góc nhân ba:

$$\sin 3t - \frac{1}{\sqrt{3}}\cos 3t = 1 \iff \cos\left(3t + \frac{\pi}{3}\right) = -\frac{\sqrt{3}}{2}.$$

Với $t \in [0; 2\pi)$, ta tìm được $6$ giá trị:

$$t \in \left\{\frac{\pi}{6},\; \frac{5\pi}{6},\; \frac{5\pi}{18},\; \frac{17\pi}{18},\; \frac{3\pi}{2},\; \frac{29\pi}{18}\right\}.$$

Vậy hệ có $6$ nghiệm $(x; y; z) = \left(1 + \dfrac{2}{\sqrt{3}}\cos t;\; 1 + \sin t - \dfrac{1}{\sqrt{3}}\cos t;\; 1 - \sin t - \dfrac{1}{\sqrt{3}}\cos t\right)$ ứng với $6$ giá trị $t$ trên (trong đó có $3$ nghiệm nguyên là $(2; 1; 0),\; (0; 2; 1),\; (1; 0; 2)$ và $3$ nghiệm lượng giác).

*Nhận xét (TRẦN HỮU NAM):* Chỉ một số ít bạn giải đúng và đủ nghiệm (hệ chỉ hoán vị vòng quanh chứ không đối xứng hoàn toàn). Tuyên dương các bạn ở Yên Bái, Hưng Yên, Long An, Khánh Hòa, Phú Yên.

---

## Bài T7/456
*Cho hình chóp $S.ABCD$ có đáy $ABCD$ là hình chữ nhật, $SA \perp (ABCD)$ (tam diện $ASBD$ vuông tại $A$). Gọi $G$ là trọng tâm tam giác $SBC$ và $d = d(G, (SBD))$. Đặt $SB = a,\; BD = b,\; SD = c$. Chứng minh rằng $a^2 + b^2 + c^2 \ge 162d^2$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/460/figures/fig-10-t7.svg' | relative_url }}" alt="Hình vẽ Bài T7/456">
  <figcaption>Hình vẽ lời giải Bài T7/456.</figcaption>
</figure>

**Lời giải.** Gọi $M$ là trung điểm $BC$, $I = AM \cap BD$. Kí hiệu $d_M = d(M, (SBD))$ và $d_A = d(A, (SBD))$.
- Vì $MG \cap (SBD) = \{S\}$ nên $d = \dfrac{GS}{MS}d_M = \dfrac{2}{3}d_M$.
- Vì $AM \cap (SBD) = \{I\}$ và $BM \parallel AD,\; BM = \dfrac{1}{2}AD$ nên $\dfrac{IM}{IA} = \dfrac{1}{2} \implies d_M = \dfrac{1}{2}d_A$.

Suy ra $d = \dfrac{1}{3}d_A$. Tứ diện $ASBD$ có ba góc tại $A$ vuông nên:

$$\frac{1}{d_A^2} = \frac{1}{AS^2} + \frac{1}{AB^2} + \frac{1}{AD^2}.$$

Mặt khác $a^2 + b^2 + c^2 = 2(AS^2 + AB^2 + AD^2)$. Áp dụng bất đẳng thức Cauchy–Schwarz:

$$\frac{1}{AS^2} + \frac{1}{AB^2} + \frac{1}{AD^2} \ge \frac{9}{AS^2 + AB^2 + AD^2} = \frac{18}{a^2 + b^2 + c^2}.$$

Do đó $\dfrac{1}{d^2} = \dfrac{9}{d_A^2} \ge \dfrac{162}{a^2 + b^2 + c^2} \implies a^2 + b^2 + c^2 \ge 162d^2$. Đẳng thức xảy ra khi và chỉ khi $AS = AB = AD \iff a = b = c$.

*Nhận xét (NGUYỄN THANH HỒNG):* Tuyên dương các bạn có lời giải gọn tốt ở Hưng Yên, Hải Dương, Hà Nội, Vĩnh Long, Nam Định, Đăk Nông.

---

## Bài T8/456
*Chứng minh rằng phương trình $(x + 1)^{\frac{1}{x+1}} = x^{\frac{1}{x}}$ có nghiệm duy nhất.*

**Lời giải.** Điều kiện: $x > 0$. Lấy logarit tự nhiên hai vế:

$$\frac{1}{x + 1}\ln(x + 1) = \frac{1}{x}\ln x \iff (x + 1)\ln x - x\ln(x + 1) = 0.$$

Xét hàm số $f(x) = (x + 1)\ln x - x\ln(x + 1)$ trên $(0; +\infty)$. Ta có:

$$f'(x) = \ln\frac{x}{x + 1} + \frac{2x + 1}{x^2 + x}, \qquad f''(x) = -\frac{x^2 + x + 1}{x^2(x + 1)^2} < 0 \quad (\forall x > 0).$$

Do $f'(x)$ nghịch biến trên $(0; +\infty)$ và $\lim_{x \to +\infty} f'(x) = 0$ nên $f'(x) > 0$ với mọi $x > 0$. Vì vậy $f(x)$ liên tục và đồng biến trên $(0; +\infty)$, suy ra phương trình $f(x) = 0$ có không quá một nghiệm.

Lại có $f(1) = -\ln 2 < 0$ và $f(3) = 4\ln 3 - 3\ln 4 = \ln 81 - \ln 64 > 0$, nên tồn tại duy nhất $x_0 \in (1; 3)$ sao cho $f(x_0) = 0$.

*Nhận xét (NGUYỄN ANH DŨNG):* Cũng có thể chứng minh $f'(x) > 0$ nhanh hơn nhờ bất đẳng thức $\ln(1 + t) < t$ ($t > 0$): $f'(x) = -\ln\left(1 + \frac{1}{x}\right) + \frac{2x + 1}{x(x + 1)} > -\frac{1}{x} + \frac{2x + 1}{x(x + 1)} = \frac{1}{x + 1} > 0$. Tuyên dương các bạn ở Bình Định, Yên Bái, Hà Nội.

---

## Bài T9/456
*Cho $a_1, a_2, \dots, a_{15}$ là các số nguyên dương thỏa mãn: a) $a_1 < a_2 < \dots < a_{15}$; b) Với mỗi $k = 1, \dots, 15$, kí hiệu $b_k$ là ước lớn nhất của $a_k$ nhỏ hơn $a_k$, thì $b_1 > b_2 > \dots > b_{15}$. Chứng minh rằng $a_{15} > 2015$.*

**Lời giải** *(theo bạn Vũ Đức Văn, THPT chuyên ĐHSP Hà Nội).* Đặt $a_k = b_k c_k$. Vì $b_k < a_k$ là ước lớn nhất nhỏ hơn $a_k$ nên $c_k \ge 2$ phải là ước nguyên tố nhỏ nhất của $a_k$ (nếu $c_k = m_k n_k$ với $m_k, n_k \ge 2$ thì $b_k m_k$ là ước của $a_k$ lớn hơn $b_k$, vô lí).

Từ $a_k > a_{k-1}$ và $b_k < b_{k-1}$ suy ra $c_k = \dfrac{a_k}{b_k} > \dfrac{a_{k-1}}{b_{k-1}} = c_{k-1}$ với mọi $k = 2, \dots, 15$. Do $c_1 < c_2 < \dots < c_{15}$ là $15$ số nguyên tố tăng dần nên $c_{15}$ lớn hơn hoặc bằng số nguyên tố thứ $15$ là $47$. Vì $c_{15}$ là ước nguyên tố nhỏ nhất của $a_{15}$ nên $b_{15} \ge c_{15}$, suy ra:

$$a_{15} = b_{15} c_{15} \ge c_{15}^2 \ge 47^2 = 2209 > 2015.$$

*Nhận xét (ĐẶNG HÙNG THẮNG):* Tuyên dương các bạn có lời giải ngắn gọn ở Phú Thọ, Vĩnh Phúc, Nam Định, Hà Nội, Nghệ An, Hưng Yên.

---

## Bài T10/456
*Cho đa thức $f(x) = x^3 + 3x^2 + 6x + 1975$. Hỏi trong đoạn $[1; 3^{2015}]$ có bao nhiêu số nguyên $a$ sao cho $f(a)$ chia hết cho $3^{2015}$?*

**Lời giải.** Xét $f(9x - 1) = 729x^3 + 27x + 1971 = 27g(x)$, với $g(x) = 27x^3 + x + 73$. Ta chứng minh tập $\{g(1), g(2), \dots, g(3^n)\}$ là một hệ thặng dư đầy đủ theo modulo $3^n$. Thật vậy, nếu $1 \le i < j \le 3^n$ thỏa mãn $g(i) \equiv g(j) \pmod{3^n}$ thì:

$$(i - j)\bigl[27(i^2 + ij + j^2) + 1\bigr] \equiv 0 \pmod{3^n}.$$

Vì $\gcd\bigl(27(i^2 + ij + j^2) + 1,\; 3\bigr) = 1$, suy ra $i \equiv j \pmod{3^n}$, mâu thuẫn.

Do đó với $n = 2012$, trong mỗi đoạn $[3^{2012}i + 1;\; 3^{2012}(i + 1)]$ có duy nhất một số $x_i$ sao cho $3^{2012} \mid g(x_i)$. Vì vậy trên đoạn $[1;\; 3^{2013}]$ có đúng $3$ số $x$ để $3^{2012} \mid g(x)$, tương ứng trên $[8;\; 3^{2015} - 1]$ có đúng $3$ số $a = 9x - 1$ để $3^{2015} \mid f(a)$. Mặt khác, với mọi số dạng $9m + j$ ($0 \le j \le 7$), $f(9m + j)$ không chia hết cho $27$.

**Kết luận.** Trong đoạn $[1;\; 3^{2015}]$ có đúng **$3$** số nguyên $a$ thỏa mãn yêu cầu.

*Nhận xét (NGUYỄN VĂN MẬU):* Một số bạn áp dụng trực tiếp bổ đề nâng Hensel cho nghiệm đơn modulo $3$. Tuyên dương các bạn có lời giải đúng ở Bắc Giang, Bình Định, Bình Phước, Hà Nội, Khánh Hòa, Nghệ An, Phú Yên, Thanh Hóa, Vĩnh Phúc, Yên Bái.

---

## Bài T11/456
*Tìm tất cả các hàm đơn ánh $f: \mathbb{R} \to \mathbb{R}$ thỏa mãn:*

$$f(x^5) + f(y^5) = (x + y)\bigl[f^4(x) - f^3(x)f(y) + f^2(x)f^2(y) - f(x)f^3(y) + f^4(y)\bigr], \quad \forall x, y \in \mathbb{R}. \tag{1}$$

**Lời giải.** Thay $x = y = 0$ vào $(1)$ được $2f(0) = 0 \Rightarrow f(0) = 0$.

Thay $y = 0$ vào $(1)$ được $f(x^5) = x f^4(x)$ với mọi $x \in \mathbb{R}$. Với $x = 1$ ta có $f(1) = f^4(1)$; do $f$ đơn ánh và $f(0) = 0$ nên $f(1) \ne 0$, suy ra $f(1) = 1$.

Thay $y = 1$ vào $(1)$ và thế $f(x^5) = x f^4(x)$:

$$x f^4(x) + 1 = (x + 1)\bigl(f^4(x) - f^3(x) + f^2(x) - f(x) + 1\bigr).$$

Đặt $a = f(x)$, chuyển vế và phân tích nhân tử:

$$(a - x)(a - 1)(a^2 + 1) = 0.$$

Với mọi $x \ne 1$, do $f$ đơn ánh nên $a = f(x) \ne f(1) = 1$, hơn nữa $a^2 + 1 > 0$, suy ra $f(x) = x$. Kết hợp với $f(1) = 1$, ta có $f(x) = x$ với mọi $x \in \mathbb{R}$. Thử lại thấy đúng nhờ hằng đẳng thức $x^5 + y^5 = (x + y)(x^4 - x^3y + x^2y^2 - xy^3 + y^4)$.

*Nhận xét (NGUYỄN MINH ĐỨC):* Tuyên dương các bạn học sinh lớp 10 có lời giải đúng ở Bắc Giang, Hà Nội, Hưng Yên, Nam Định, Thái Bình, Thanh Hóa, Nghệ An, Quảng Nam, Phú Yên.

---

## Bài T12/456
*Cho tam giác $ABC$ và điểm $M$ nằm trong tam giác không trùng trọng tâm $G$. Nối $AM, BM, CM$ lần lượt cắt $BC, CA, AB$ tại $A_0, B_0, C_0$. Kẻ $A_0A_1 \parallel CA,\; A_0A_2 \parallel AB$ với $A_1, A_2 \in B_0C_0$. Tương tự có $B_1, B_2, C_1, C_2$. Gọi $G_1, G_2$ lần lượt là trọng tâm các tam giác $A_1B_1C_1$ và $A_2B_2C_2$. Chứng minh rằng:*
*a) $A_1B_2 \parallel B_1C_2 \parallel C_1A_2$.*
*b) $MG$ đi qua trung điểm của $G_1G_2$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/460/figures/fig-10-t12.svg' | relative_url }}" alt="Hình vẽ Bài T12/456">
  <figcaption>Hình vẽ lời giải Bài T12/456.</figcaption>
</figure>

**Lời giải.**
a) Gọi $H = B_0B_2 \cap AA_0,\; K = C_0C_1 \cap AA_0,\; D = MB \cap A_0A_1,\; E = MC \cap A_0A_2,\; F = DE \cap MA_0$.

Do tính chất hàng điểm điều hòa, $A_0(B_0, C_0, M, B) = -1$; kết hợp $B_0B_2 \parallel BC$ suy ra $H$ là trung điểm $B_0B_2$. Tương tự $K$ là trung điểm $C_0C_1$. Vì $B_0B_2 \parallel C_0C_1$, theo bổ đề hình thang thì $B_0C_0, B_2C_1, AA_0$ đồng quy tại một điểm $I$.

Vì $AB_0 \parallel A_0D$ và $AC_0 \parallel A_0E$ nên $\dfrac{\overline{MD}}{\overline{MB_0}} = \dfrac{\overline{MA_0}}{\overline{MA}} = \dfrac{\overline{ME}}{\overline{MC_0}} = k$. Phép vị tự $V_M^k$ biến $A, B_0, C_0$ thành $A_0, D, E$, do đó biến $I = MA \cap B_0C_0$ thành $F = MA_0 \cap DE$. Từ $B_0B_2 \parallel C_0C_1$ và $DE \parallel B_0C_0 \equiv A_1A_2$, suy ra:

$$\frac{\overline{IB_2}}{\overline{IC_1}} = \frac{\overline{IB_0}}{\overline{IC_0}} = \frac{\overline{FD}}{\overline{FE}} = \frac{\overline{IA_1}}{\overline{IA_2}},$$

tức $A_1B_2 \parallel B_1C_2 \parallel C_1A_2$.

b) Gọi $T$ là trung điểm của $G_1G_2$, khi đó $T$ là trọng tâm hệ $6$ điểm $\{A_1, A_2, B_1, B_2, C_1, C_2\}$ nên $\sum_{A,B,C}(\overrightarrow{TA_1} + \overrightarrow{TA_2}) = \vec{0}$.

Từ tính chất chùm điều hòa, $D, E$ lần lượt là trung điểm của $A_0A_1, A_0A_2$, nên $\overrightarrow{TA_1} + \overrightarrow{TA_2} = 2(\overrightarrow{TD} + \overrightarrow{TE} - \overrightarrow{TA_0})$. Biểu diễn theo tọa độ tỉ cự $x, y, z > 0$ ($x + y + z = 1$) sao cho $x\overrightarrow{MA} + y\overrightarrow{MB} + z\overrightarrow{MC} = \vec{0}$, ta tính được:

$$\vec{0} = \sum_{A,B,C}(\overrightarrow{TA_1} + \overrightarrow{TA_2}) = \frac{3(xy + yz + zx)}{(x+y)(y+z)(z+x)}\overrightarrow{TM} - \frac{3xyz}{(x+y)(y+z)(z+x)}\overrightarrow{TG}.$$

Suy ra $T, M, G$ thẳng hàng.

*Nhận xét (NGUYỄN MINH HÀ):* Bài toán khó, chỉ có bạn Nguyễn Duy Mạnh (10T, THPT chuyên Lam Sơn, Thanh Hóa) gửi lời giải.

---

## Bài L1/456
*Thí nghiệm giao thoa sóng trên mặt nước với hai nguồn đồng pha $u_1 = u_2 = a\cos\omega t$, bước sóng $\lambda = 4\text{ cm}$, $S_1S_2 = 8\text{ cm}$. Điểm $M$ thuộc đường cong cực đại kề với đường trung trực $S_1S_2$, có phương trình dao động $u_M = 2a\cos\left(\omega t - \dfrac{\pi}{2}\right)$. Điểm $M'$ nằm trên đường trung trực $S_1S_2$, dao động cùng pha với $M$ và gần $S_1$ nhất. Tính khoảng cách nhỏ nhất giữa $M$ và $M'$.*

**Lời giải.** Phương trình sóng tại $M'$ trên trung trực $S_1S_2$ là $u_{M'} = 2a\cos\left(\omega t - \dfrac{2\pi M'S_1}{\lambda}\right)$.

Để $M'$ cùng pha với $M$:

$$\frac{2\pi M'S_1}{\lambda} - \frac{\pi}{2} = 2k\pi \implies M'S_1 = 4k + 1 \text{ (cm)}.$$

Gọi $O$ là trung điểm $S_1S_2$ ($OS_1 = 4\text{ cm}$). Vì $M'S_1 > OS_1 = 4$ nên $k > 0{,}75$. Để $M'$ gần $S_1$ nhất, chọn $k = 1 \Rightarrow M'S_1 = 5\text{ cm}$ và $M'O = \sqrt{5^2 - 4^2} = 3\text{ cm}$.

Khoảng cách $M'M$ nhỏ nhất khi $M$ nằm trên nhánh hypebol cực đại bậc $1$ ($|MS_2 - MS_1| = \lambda = 4\text{ cm}$, phương trình $\dfrac{x^2}{4} - \dfrac{y^2}{12} = 1$ với trục $Ox$ dọc $S_1S_2$ và trục $Oy$ là đường trung trực). Gọi $H$ là hình chiếu của $M$ trên trung trực và $OH = y$; khi đó $x^2 = 4 + \dfrac{y^2}{3}$, nên:

$$M'M = \sqrt{x^2 + (y - 3)^2} = \sqrt{\frac{4}{3}y^2 - 6y + 13} = \sqrt{\frac{4}{3}\left(y - \frac{9}{4}\right)^2 + \frac{25}{4}} \ge \frac{5}{2} = 2{,}5\text{ cm}.$$

Vậy $\min M'M = 2{,}5\text{ cm}$, đạt được khi $y = 2{,}25\text{ cm}$.

*Nhận xét (NGUYỄN XUÂN QUANG):* Rất tiếc các bài giải gửi về Tòa soạn đều chưa chính xác.

---

## Bài L2/456
*Cho mạch cầu điện trở như hình vẽ với $R_1 = R_2 = R_3 = 1\;\Omega,\; R_5 = 3\;\Omega,\; R_4 = 2\;\Omega$. Tìm điện trở tương đương $R_{AB}$ của đoạn mạch $AB$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/460/figures/fig-10-l2.svg' | relative_url }}" alt="Sơ đồ mạch cầu Bài L2/456">
  <figcaption>Sơ đồ mạch điện Bài L2/456.</figcaption>
</figure>

**Lời giải.** Đặt hiệu điện thế $U_{AB} = 1\text{ V}$ vào hai đầu $A, B$.

*Cách 1 (Phương pháp điện thế nút).* Chọn hai ẩn $U_1 = U_{AC}$ và $U_3 = U_{AD}$; khi đó $U_2 = 1 - U_1,\; U_4 = 1 - U_3,\; U_5 = U_{DC} = U_1 - U_3$. Viết phương trình dòng điện tại nút $C$ và nút $D$:

$$\begin{cases} \dfrac{U_1}{1} + \dfrac{U_1 - U_3}{3} = \dfrac{1 - U_1}{1} \iff 7U_1 - U_3 = 3, \\[6pt] \dfrac{U_3}{1} = \dfrac{1 - U_3}{2} + \dfrac{U_1 - U_3}{3} \iff 11U_3 - 2U_1 = 3. \end{cases}$$

Giải hệ thu được $U_1 = 0{,}48\text{ V},\; U_3 = 0{,}36\text{ V}$. Suy ra cường độ dòng mạch chính $I = I_1 + I_3 = \dfrac{0{,}48}{1} + \dfrac{0{,}36}{1} = 0{,}84\text{ A}$, do đó:

$$R_{AB} = \frac{U_{AB}}{I} = \frac{1}{0{,}84} = \frac{25}{21} \approx 1{,}19\;\Omega.$$

*Cách 2 (Phương pháp dòng điện nhánh).* Chọn $I_1$ làm ẩn phụ với $U_{AB} = 1\text{ V}$: $I_2 = 1 - I_1$, $I_5 = I_2 - I_1 = 1 - 2I_1$, $I_3 = I_1 - 3(1 - 2I_1) = 7I_1 - 3$, $I_4 = I_3 - I_5 = 9I_1 - 4$. Từ $U_{AB} = R_3I_3 + R_4I_4 = 1 \iff 25I_1 - 11 = 1 \Rightarrow I_1 = 0{,}48\text{ A},\; I_3 = 0{,}36\text{ A}$, suy ra $R_{AB} = \dfrac{1}{0{,}84} \approx 1{,}19\;\Omega$.

*Nhận xét (ĐINH THỊ THÁI QUỲNH):* Tuyên dương các bạn giải đúng ở Hưng Yên, Nam Định, Nghệ An, Quảng Ninh.
