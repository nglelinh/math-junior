---
layout: thtt_article
title: "Giải bài kì trước (Các bài của số 280)"
slug: "10-giai-bai-ky-truoc-280"
section: "Giải bài kì trước"
author: "THTT"
issue: 284
month: "02"
year: 2001
magazine_pages: "14–21 & 8"
pages: "14–21 & 8"
lang: vi
permalink: /thtt/284/10-giai-bai-ky-truoc-280/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/284/photos/banner-giai-bai-ky-truoc.webp' | relative_url }}" alt="Chuyên mục Giải bài kì trước">
</figure>

## Bài T1/280

*Tìm $m$ để phương trình $(x^2 - 1)(x + 3)(x + 5) = m$ có $4$ nghiệm phân biệt $x_1, x_2, x_3, x_4$ thỏa mãn $\dfrac{1}{x_1} + \dfrac{1}{x_2} + \dfrac{1}{x_3} + \dfrac{1}{x_4} = -1$.*

**Lời giải** *(của Lê Duy Cường, 9D, THCS Vĩnh Yên, Vĩnh Phúc)*.

Viết lại phương trình:
$$(x + 1)(x + 3)(x - 1)(x + 5) = m \iff (x^2 + 4x + 3)(x^2 + 4x - 5) = m. \qquad (2)$$

Đặt $y = x^2 + 4x + 4 = (x + 2)^2 \ge 0$, khi đó (2) trở thành $(y - 1)(y - 9) = m \iff y^2 - 10y + (9 - m) = 0$ (3).

Phương trình đã cho có $4$ nghiệm phân biệt khi và chỉ khi (3) có $2$ nghiệm dương phân biệt $y_1 > y_2 > 0$:
$$\begin{cases} \Delta' = 16 + m > 0 \\ S = y_1 + y_2 = 10 > 0 \\ P = y_1 y_2 = 9 - m > 0 \end{cases} \iff -16 < m < 9. \qquad (4)$$

Gọi $x_1, x_2$ là hai nghiệm phân biệt của $x^2 + 4x + 4 - y_1 = 0$ và $x_3, x_4$ là hai nghiệm phân biệt của $x^2 + 4x + 4 - y_2 = 0$. Theo định lí Viet:
$$\frac{1}{x_1} + \frac{1}{x_2} + \frac{1}{x_3} + \frac{1}{x_4} = \frac{-4}{4 - y_1} + \frac{-4}{4 - y_2} = \frac{4(y_1 + y_2) - 32}{16 - 4(y_1 + y_2) + y_1 y_2} = \frac{40 - 32}{16 - 40 + 9 - m} = \frac{8}{-15 - m} = -1.$$

Suy ra $m = -7$ (thỏa mãn $-16 < -7 < 9$). — *Tố Nguyên*

---

## Bài T2/280

*Cho ba số thực $a, b, c$ với $a \ge 2$, $b \ge 9$, $c \ge 1945$ và thỏa mãn $a + b + c = 2000$. Tìm giá trị lớn nhất của tích $abc$.*

**Lời giải** *(của Lê Thái Hoàng và Nguyễn Lâm Tuyền, Hòa Bình)*.

Từ giả thiết ta có $a + b \le 55$. Áp dụng bất đẳng thức Côsi cho ba số dương $\dfrac{778}{11}a$, $\dfrac{778}{11}b$, $c$:
$$\left(\frac{778}{11}\right)^2 abc = \frac{778}{11}a \cdot \frac{778}{11}b \cdot c \le \left[\frac{\dfrac{778}{11}(a + b) + c}{3}\right]^3 = \left[\frac{\dfrac{767}{11}(a + b) + (a + b + c)}{3}\right]^3 \le \left[\frac{767 \cdot 5 + 2000}{3}\right]^3 = 1945^3$$
suy ra $abc \le \dfrac{1945 \cdot 55^2}{4} = 1\,470\,906{,}25$.

Đẳng thức xảy ra $\iff a = b = \dfrac{55}{2}$ và $c = 1945$ (thỏa mãn giả thiết).

*Nhận xét:* Có thể giải gọn hơn nhờ $(1945 - b)(1945 - c) \le 0 \implies bc \le 1945(b + c - 1945)$, kết hợp $a(b + c - 1945) \le \left(\dfrac{55}{2}\right)^2$. — *Lê Thống Nhất*

---

## Bài T3/280

*Hàm số $f(x, y)$ xác định với mọi cặp số không âm $(x, y)$ thỏa mãn:*
*a) $f(0, y) = y + 1$;*
*b) $f(x + 1, 0) = f(x, 1)$;*
*c) $f(x + 1, y + 1) = f(x, f(x + 1, y))$.*
*Tìm số nguyên $k$ lớn nhất sao cho $f(4, 2000) - f(3, 2000)$ chia hết cho $2^k$.*

**Lời giải** *(của bạn Vũ Thúy Hà, 9B, THCS Đại Yên, Quảng Ninh)*.

Từ giả thiết có $f(1, 0) = 2$, $f(2, 0) = 3$, $f(3, 0) = 5$, $f(4, 0) = 13$. Ta chứng minh bằng quy nạp theo $n$:
$$f(1, n) = n + 2, \qquad f(2, n) = 2n + 3, \qquad f(3, n) = 2^{n+3} - 3.$$
*(Lưu ý: với $n = 0$, $f(2, 0) = 3 = 2\cdot 0 + 3$; bản in ghi nhầm thành $2n + 1$ ở dòng công thức (2) nhưng chứng minh quy nạp bên dưới dùng đúng $2k + 3$.)*

Thật vậy, cả ba đẳng thức đúng với $n = 0$. Nếu đúng với $n = k$ thì:
- $f(1, k + 1) = f(0, f(1, k)) = f(1, k) + 1 = k + 3$;
- $f(2, k + 1) = f(1, f(2, k)) = f(2, k) + 2 = (2k + 3) + 2 = 2(k + 1) + 3$;
- $f(3, k + 1) = f(2, f(3, k)) = 2f(3, k) + 3 = 2(2^{k+3} - 3) + 3 = 2^{k+4} - 3$.

Dễ thấy theo quy nạp $f(4, y + 1) > f(4, y)$ nên $f(4, 1999) > 2000$, và $f(4, 2000) = f(3, f(4, 1999)) = 2^{f(4, 1999) + 3} - 3$. Do đó:
$$f(4, 2000) - f(3, 2000) = 2^{2003}\left(2^{f(4, 1999) - 2000} - 1\right).$$

Vì $2^{f(4, 1999) - 2000} - 1$ là số lẻ nên số nguyên $k$ lớn nhất bằng **$2003$**. — *Nguyễn Văn Mậu*

---

## Bài T4/280

*Cho tam giác $ABC$ cân ($AB = AC$). Lấy điểm $D$ trên cạnh $BC$ ($D \ne B, C$). Gọi $r_1$ và $r_2$ lần lượt là bán kính đường tròn nội tiếp tam giác $ABD$ và $ACD$. Xác định vị trí của $D$ để tích $r_1 r_2$ đạt giá trị lớn nhất.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/284/figures/fig-10-t4-incircles.svg' | relative_url }}" alt="Tam giác cân ABC với các đường tròn nội tiếp tam giác ABD và ACD">
</figure>

**Lời giải.** Gọi $O$ là tâm đường tròn nội tiếp $\triangle ABC$, $O_1, O_2$ là tâm đường tròn nội tiếp $\triangle ABD, \triangle ACD$. Dễ thấy $O_1 \in OB$, $O_2 \in OC$.

Với $r_1 > 0, r_2 > 0$, bất đẳng thức Côsi cho $r_1 r_2 \le \dfrac{r_1^2 + r_2^2}{2}$ *(và trong hình vẽ $r_1, r_2$ đạt cực đại đối xứng khi $r_1 = r_2$)*. Khi $r_1 = r_2$ thì $\triangle O_1 KB = \triangle O_2 NC \implies BK = CN \implies BH = CM \implies AH = AM \implies \triangle AHO_1 = \triangle AMO_2 \implies AO_1 = AO_2$. Kẻ $O_1 I \perp AD$, $O_2 J \perp AD$ thì $I \equiv J$ và $O_1 I = O_2 J$, suy ra $KD = DN$.

Vậy $D$ là **trung điểm của $BC$** thì tích $r_1 r_2$ đạt giá trị lớn nhất (lúc đó $A, O, D$ thẳng hàng). — *Vũ Kim Thủy*

---

## Bài T5/280

*Trong một cuộc đấu cờ giữa các học sinh, mỗi người đấu với mỗi người khác một ván (thắng 1 điểm, hòa 0,5 điểm, thua 0 điểm). Tham gia gồm học sinh lớp A và lớp B, số học sinh lớp B gấp 10 lần lớp A. Sau cuộc đấu, tổng số điểm lớp B bằng 4,5 lần tổng số điểm lớp A. Hỏi kết quả các ván cờ của học sinh lớp A như thế nào?*

**Lời giải.** Gọi $n$ là số học sinh lớp A thì lớp B có $10n$ học sinh; tổng số học sinh là $11n$. Tổng số ván đấu là $\dfrac{11n(11n - 1)}{2}$, cũng bằng tổng số điểm của tất cả học sinh.

Vì tổng điểm lớp B bằng $4{,}5$ lần tổng điểm lớp A nên tổng điểm lớp A bằng:
$$\frac{11n(11n - 1)}{2} : 5{,}5 = n(11n - 1).$$

Số điểm này đúng bằng tổng số ván cờ của tất cả học sinh lớp A (mỗi bạn đấu $11n - 1$ ván), chứng tỏ trong mọi ván cờ, học sinh lớp A đều thắng (được 1 điểm). Do đó lớp A chỉ có thể có đúng $1$ học sinh (vì nếu có từ $2$ học sinh trở lên thì ván giữa họ không thể cả hai cùng thắng), và lớp B có $10$ học sinh. Học sinh duy nhất của lớp A thắng cả $10$ ván (được $10$ điểm), lớp B có tổng điểm $\dfrac{10 \times 9}{2} = 45$ điểm, thỏa mãn đề bài. — *Vũ Đình Hòa*

---

## Bài T6/280

*Tìm tất cả các số nguyên dương $n$ để $5^n + 1$ chia hết cho $7^{2000}$.*

**Lời giải** *(của bạn Nguyễn Việt Hằng, 12A1, THPT chuyên Yên Bái)*.

- **Bước 1:** Đặt $a_k = 6 \cdot 7^{k-1}$ ($k \ge 1$). Chứng minh quy nạp $5^{a_k} - 1$ chia hết cho $7^k$ nhưng không chia hết cho $7^{k+1}$: đúng với $k = 1$; với bước chuyển $k \to k + 1$, viết $5^{a_{k+1}} - 1 = (5^{a_k} - 1)A$ với $A = \sum_{i=0}^{6} (5^{a_k})^i \equiv 7 \pmod{7^2}$, suy ra đpcm.
- **Bước 2:** Chứng minh quy nạp nếu $5^n \equiv 1 \pmod{7^k}$ thì $n \vdots a_k$: đúng với $k = 1$; giả sử đúng với $k$, nếu $5^n \equiv 1 \pmod{7^{k+1}}$ thì $n = t a_k$ và $5^n - 1 = (5^{a_k} - 1)\sum_{i=0}^{t-1} (5^{a_k})^i$. Theo Bước 1 cần $t \equiv 0 \pmod 7 \implies n \vdots 7a_k = a_{k+1}$.
- **Bước 3:** Giả sử $5^n \equiv -1 \pmod{7^k} \implies 5^{2n} \equiv 1 \pmod{7^k} \implies 2n \vdots a_k \iff n = 3 \cdot 7^{k-1} t$ ($t \in \mathbb{N}^*$). Vì $(5^{3\cdot 7^{k-1}})^2 \equiv 1 \pmod{7^k}$ và $5^{3\cdot 7^{k-1}} \not\equiv 1 \pmod{7^k}$ nên $5^{3\cdot 7^{k-1}} \equiv -1 \pmod{7^k}$. Do đó $5^n \equiv (-1)^t \equiv -1 \pmod{7^k} \iff t$ lẻ.

*Kết luận:* $n = 3 \cdot 7^{1999} t$ với $t \in \mathbb{N}^*$ lẻ. — *Đặng Hùng Thắng*

---

## Bài T7/280

*Chứng minh rằng $\sin x + \dfrac{\sin 2x}{2} + \dots + \dfrac{\sin nx}{n} > \sin nx$ trong đó $n$ là số nguyên lớn hơn $1$ và $0 < x < \dfrac{\pi}{n}$.*

**Lời giải.** Xét hàm số $f(x) = \sin x + \dfrac{\sin 2x}{2} + \dots + \dfrac{\sin nx}{n} - \sin nx$ trên $\left[0; \dfrac{\pi}{n}\right)$. Lấy đạo hàm:
$$f'(x) = \cos x + \cos 2x + \dots + \cos nx - n\cos nx = \sum_{i=1}^{n} (\cos ix - \cos nx).$$

Vì hàm $y = \cos t$ nghịch biến trên $[0, \pi]$ nên với $0 < x < \dfrac{\pi}{n}$ ta có $\cos ix > \cos nx$ ($\forall i < n$), suy ra $f'(x) > 0$. Do đó $f(x)$ tăng thực sự trên $\left(0; \dfrac{\pi}{n}\right)$ và $f(0) = 0$, kéo theo $f(x) > 0$ (đpcm).

*Nhận xét:* Đây là trường hợp riêng của bài toán Olympic châu Á – Thái Bình Dương (3/1999): nếu $a_{i+j} \le a_i + a_j$ thì $a_1 + \dfrac{a_2}{2} + \dots + \dfrac{a_n}{n} \ge a_n$. — *Việt Hải*

---

## Bài T8/280

*Tìm tất cả các hàm liên tục $f: \mathbb{R} \to \mathbb{R}$ thỏa mãn $f(x f(y)) = y f(x)$ với mọi số thực $x, y$ (1).*

**Lời giải.** Với $x = y = 0$ có $f(0) = 0$. Mặt khác với mọi $x, y$:
$$f(y f(x)) = f(1 \cdot f(x f(y))) = x f(y) f(1) \quad \text{và} \quad f(y f(x)) = x f(y)$$
suy ra $x f(y)(f(1) - 1) = 0$ (2).

Hàm $f(x) \equiv 0$ là một nghiệm. Xét $f(x) \not\equiv 0$, từ (2) suy ra $f(1) = 1$. Chọn $t$ sao cho $f(t) \ne 0$; nếu $f(y_1) = f(y_2)$ thì $y_1 f(t) = f(t f(y_1)) = f(t f(y_2)) = y_2 f(t) \implies y_1 = y_2$. Vậy $f$ đơn ánh và liên tục nên đơn điệu; do $f(0) = 0 < f(1) = 1$ nên $f$ đồng biến.

Cho $x = 1$ trong (1) được $f(f(y)) = y\;\forall y \in \mathbb{R}$. Nếu $y < f(y)$ thì $y < f(y) < f(f(y)) = y$ (vô lí); tương tự $y > f(y)$ cũng vô lí. Suy ra $f(y) = y\;\forall y \in \mathbb{R}$.

Thử lại ta được hai hàm thỏa mãn là $f(x) \equiv 0$ và $f(x) \equiv x$. — *Nguyễn Minh Đức*

---

## Bài T9/280

*Trong mặt phẳng cho bốn điểm phân biệt $A_1, A_2, A_3, A_4$ không có ba điểm nào thẳng hàng. Gọi $A_{ij}, A_{ik}, A_{ih}$ là hình chiếu vuông góc của $A_i$ lên các cạnh $A_k A_h, A_h A_j, A_j A_k$ của tam giác $A_j A_k A_h$. Gọi $C_i$ là đường tròn (hoặc đường thẳng) qua $A_{ij}, A_{ik}, A_{ih}$ và $E_i$ là đường tròn Ơle của tam giác $A_j A_k A_h$. Chứng minh rằng các đường tròn (hoặc đường thẳng) $C_i$ và $E_i$ ($i = 1, 2, 3, 4$) cùng đi qua một điểm.*

**Lời giải** *(của Nguyễn Trung Kiên, Kim Đình Thái, 11A1, PTCT ĐHSP Hà Nội)*.

Dùng góc định hướng $(x, y)$ giữa hai đường thẳng theo môđun $\pi$.

- **Bổ đề 1:** Cho hình bình hành $PRQS$ tâm $O$, $M$ bất kì, $N$ đối xứng với $M$ qua $O$. Khi đó các đường tròn $(PRM), (SQM), (PSN), (RQN)$ đồng quy tại một điểm $T$. *(Chứng minh: lấy $T$ là giao điểm thứ hai của $(PRM)$ và $(SQM)$, dùng phép cộng góc định hướng suy ra $(TP, TS) \equiv (NP, NS) \pmod\pi$.)*
- **Bổ đề 2:** Bốn đường tròn Ơle của các tam giác $BCD, CDA, DAB, ABC$ của tứ giác $ABCD$ cùng đi qua một điểm. *(Chứng minh: gọi $P, Q, M, N, R, S$ là trung điểm $AB, CD, AC, BD, AD, BC$ rồi áp dụng Bổ đề 1 cho hình bình hành $PRQS$, Hình 1.)*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/284/figures/fig-10-t9-h1.svg' | relative_url }}" alt="Hình 1 — Bổ đề 2 về bốn đường tròn Ơle đồng quy">
  <figcaption>Hình 1</figcaption>
</figure>

Trở lại bài toán: nếu $A_1, A_2, A_3, A_4$ đồng viên thì kết quả đã chứng minh trong bài T9/232 (THTT 10/1996). Nếu không đồng viên, theo Bổ đề 2 bốn đường tròn Ơle $E_i$ đồng quy tại $T$. Gọi $R, Q, N, M$ là trung điểm $A_1 A_4, A_2 A_4, A_3 A_4, A_1 A_2$ (Hình 2).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/284/figures/fig-10-t9-h2.svg' | relative_url }}" alt="Hình 2 — Các đường tròn Ơle và đường tròn bàn đạp đồng quy tại T">
  <figcaption>Hình 2</figcaption>
</figure>

Vì $(NRA_{12})$ và $(QRA_{13})$ là các đường tròn Ơle của $\triangle A_3 A_4 A_1$ và $\triangle A_4 A_1 A_2$ nên đi qua $T$. Ta có:
$$(TA_{12}, TA_{13}) \equiv (TA_{12}, TR) + (TR, TA_{13}) \equiv (NA_{12}, NR) + (QR, QA_{13}) \pmod\pi.$$

Do $NR \parallel A_3 A_1$, $QR \parallel A_2 A_1$ và các bộ bốn điểm $(A_1, A_3, A_{14}, A_{12})$, $(A_1, A_2, A_{14}, A_{13})$ đồng viên nên:
$$(TA_{12}, TA_{13}) \equiv (A_3 A_{12}, A_3 A_1) + (A_2 A_1, A_2 A_{13}) \equiv (A_{14} A_{12}, A_{14} A_1) + (A_{14} A_1, A_{14} A_{13}) \equiv (A_{14} A_{12}, A_{14} A_{13}) \pmod\pi.$$

Suy ra $T \in (C_1)$. Tương tự $T \in (C_2), (C_3), (C_4)$ (đpcm). — *Nguyễn Minh Hà*

---

## Bài T10/280

*Cho tứ diện $ABCD$ có bốn đường cao cắt nhau tại điểm $H$. Chứng minh rằng có một và chỉ một điểm $M$ trong không gian thỏa mãn $HG_1 = HG_2 = HG_3 = HG_4$ ($*$), trong đó $G_1, G_2, G_3, G_4$ lần lượt là trọng tâm các tứ diện $MBCD, MCDA, MDAB, MABC$.*

**Lời giải 1.** Gọi $G$ là trọng tâm và $O$ là tâm mặt cầu ngoại tiếp tứ diện $ABCD$. Với mỗi điểm $H$:
$$4\overrightarrow{HG_1} = \overrightarrow{HM} + \overrightarrow{HB} + \overrightarrow{HC} + \overrightarrow{HD} = \overrightarrow{AM} + 4\overrightarrow{HG} = \overrightarrow{AO} + 3\overrightarrow{OM} - 4\overrightarrow{GH} = \vec{v} - \overrightarrow{OA}$$
với $\vec{v} = \overrightarrow{OM} - 4\overrightarrow{GH}$. Tương tự $4\overrightarrow{HG_2} = \vec{v} - \overrightarrow{OB}$, $4\overrightarrow{HG_3} = \vec{v} - \overrightarrow{OC}$, $4\overrightarrow{HG_4} = \vec{v} - \overrightarrow{OD}$.

Vì $OA = OB = OC = OD$ nên $(*)$ tương đương với:
$$\vec{v} \cdot \overrightarrow{OA} = \vec{v} \cdot \overrightarrow{OB} = \vec{v} \cdot \overrightarrow{OC} = \vec{v} \cdot \overrightarrow{OD} \iff \vec{v} \cdot \overrightarrow{DA} = \vec{v} \cdot \overrightarrow{DB} = \vec{v} \cdot \overrightarrow{DC} = 0 \iff \vec{v} = \vec{0} \iff \overrightarrow{OM} = 4\overrightarrow{GH}. \qquad (**)$$

Trong tứ diện trực tâm $ABCD$, $\overrightarrow{OH} = 2\overrightarrow{OG}$ nên $(**) \iff \overrightarrow{HM} = -\overrightarrow{HO}$. Vậy tồn tại duy nhất điểm $M$ là điểm đối xứng của $O$ qua trực tâm $H$.

**Lời giải 2** *(của Nguyễn Việt Hằng, Yên Bái)*. Phép vị tự $V_T^{-1/4}$ biến tứ diện $[ABCD]$ thành $[G_1 G_2 G_3 G_4]$, trong đó $T$ là trọng tâm hệ điểm $\{A, B, C, D, M\}$. Từ đó $(*) \iff H = V_T^{-1/4}(O) \iff \overrightarrow{OM} = 4\overrightarrow{GH}$. — *Nguyễn Đăng Phát*

---

## Bài L1/280

*Thanh $AB$ dài $15\,\text{cm}$, khối lượng không đáng kể, đầu $A$ gắn vật nặng $m_1$ và đầu $B$ gắn vật nặng $m_2 = \dfrac{m_1}{3}$. Buộc sợi dây dài $l = AI + IB = 20\,\text{cm}$ vào hai đầu $A, B$ rồi treo vào đinh $I$ cố định không ma sát để thanh cân bằng. 1) Xác định các góc $\alpha_1, \alpha_2, \alpha$. 2) Cố định hai đoạn dây tại $I$, tính chu kì đung đưa nhỏ của thanh $AB$ trong mặt phẳng thẳng đứng ($g = 10\,\text{m/s}^2$).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/284/figures/fig-10-l1-rod.svg' | relative_url }}" alt="Thanh AB gắn vật m1, m2 treo trên đinh I không ma sát">
</figure>

**Hướng dẫn giải.**
1) Do đinh $I$ không ma sát nên $T_1 = T_2$. Thanh cân bằng cho $T_2 AB \sin\alpha_2 = m_2 g AB \cos\alpha$ và $T_1 AB \sin\alpha_1 = m_1 g AB \cos\alpha$. Vì $m_2 = \dfrac{m_1}{3}$ nên $\sin\alpha_1 = 3\sin\alpha_2$. Theo định lí hàm số sin:
$$\frac{BI}{\sin\alpha_1} = \frac{AI}{\sin\alpha_2} \implies BI = 3AI \implies AI = 5\,\text{cm},\; BI = 15\,\text{cm} = AB.$$

Tam giác $ABI$ cân tại $B$ nên $\cos\alpha_2 = \dfrac{2BI^2 - AI^2}{2BI^2} = \dfrac{17}{18} \implies \alpha_2 \approx 19{,}2^\circ$, $\sin\alpha_2 = \dfrac{\sqrt{35}}{18} \implies \sin\alpha_1 = \dfrac{\sqrt{35}}{6} \implies \alpha_1 \approx 80{,}4^\circ$. Từ cân bằng phương ngang $T_1 \cos(\alpha_1 - \alpha) = T_2 \cos(\alpha_2 + \alpha) \implies \alpha = \dfrac{\alpha_1 - \alpha_2}{2} = 30{,}6^\circ$.

2) Khối tâm $G$ của hệ thỏa $BG = 3AG \implies AG = 3{,}75\,\text{cm}$, $BG = 11{,}25\,\text{cm}$, suy ra $IG = \sqrt{BI^2 + BG^2 - 2BI\cdot BG\cos\alpha_2} \approx 5{,}73\,\text{cm}$. Khi cố định dây tại $I$, hệ dao động như con lắc đơn chiều dài $IG$, nên chu kì dao động nhỏ là:
$$T = 2\pi\sqrt{\frac{IG}{g}} \approx 0{,}475\,\text{s}.$$

*Mai Anh*

---

## Bài L2/280

*Tính số chỉ của $2$ điện kế $G_1$ và $G_2$ trong mạch điện dưới đây, biết $R_2 = 2\,\Omega$, $R_3 = 3\,\Omega$, $R_4 = 4\,\Omega$; $2$ điện kế có cùng điện trở $R_1$ nguyên dương (theo $\Omega$); $U_{AB} = 7{,}4\,\text{V}$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/284/figures/fig-10-l2-bridge.svg' | relative_url }}" alt="Mạch điện cầu gồm hai điện kế G1, G2 và các điện trở R2, R3, R4">
</figure>

**Hướng dẫn giải.** Kí hiệu $x$ là điện trở mỗi điện kế. Ta có hệ phương trình:
$$x I_1 + 3 I_3 = U_{AB}, \quad 2 I_2 + 4 I_4 = U_{AB}, \quad x(I_1 + I_5) = 2 I_2, \quad I_1 = I_3 + I_5, \quad I_4 = I_2 + I_5.$$

Giải hệ tìm được:
$$I_1 = \frac{U_{AB} + 3I_5}{x + 3}, \qquad I_2 = \frac{U_{AB} - 4I_5}{6}, \qquad I_5 = U_{AB} \cdot \frac{3 - 2x}{3x^2 + 22x + 12}.$$

Để $I_5 > 0$ cần $x < \dfrac{3}{2}$ *(chú ý: bản in gõ nhầm dấu $>$ thành $x > \frac{3}{2}$, nhưng kết luận đúng $x = 1\,\Omega$ vì $x$ nguyên dương)*. Thay $x = 1\,\Omega$ và $U_{AB} = 7{,}4\,\text{V}$ được $I_{G_2} = I_5 = 0{,}2\,\text{A}$ và $I_{G_1} = I_1 = 2\,\text{A}$. — *Mai Anh*
