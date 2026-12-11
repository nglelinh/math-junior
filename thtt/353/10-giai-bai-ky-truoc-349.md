---
layout: thtt_article
title: "Giải bài kì trước (Các bài của số 349)"
slug: "10-giai-bai-ky-truoc-349"
section: "Giải bài kì trước"
author: "THTT"
issue: 353
month: "11"
year: 2006
magazine_pages: "18–27, tiếp tr. 8"
pages: "18–27, 8"
lang: vi
permalink: /thtt/353/10-giai-bai-ky-truoc-349/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/353/photos/banner-giai-bai-ky-truoc.webp' | relative_url }}" alt="Chuyên mục Giải bài kì trước">
</figure>

### Bài T1/349 (Lớp 6)

*Xét tổng $S$ gồm $2006$ số hạng sau:*

$$S = \frac{2}{2^1} + \frac{3}{2^2} + \dots + \frac{n + 1}{2^n} + \dots + \frac{2007}{2^{2006}}.$$

*Hãy so sánh $S$ với $3$.*

**Lời giải.** Với mọi $n \ge 2$ ta có:

$$\frac{n + 1}{2^n} = \frac{n + 2}{2^{n-1}} - \frac{n + 3}{2^n}.$$

Từ đó:

$$S = \frac{2}{2^1} + \frac{3}{2^2} + \frac{4}{2^3} + \dots + \frac{2006}{2^{2005}} + \frac{2007}{2^{2006}}$$

$$= 1 + \left(\frac{4}{2^1} - \frac{5}{2^2}\right) + \left(\frac{5}{2^2} - \frac{6}{2^3}\right) + \dots + \left(\frac{2007}{2^{2004}} - \frac{2008}{2^{2005}}\right) + \left(\frac{2008}{2^{2005}} - \frac{2009}{2^{2006}}\right) = 3 - \frac{2009}{2^{2006}} < 3.$$

**Nhận xét.**
1. Đa số các bạn giải dài hơn bằng cách đặt $T = \dfrac{1}{2} + \dfrac{1}{2^2} + \dots + \dfrac{1}{2^{2005}}$ để tính $T = 2T - T = 1 - \dfrac{1}{2^{2005}}$. Sau đó tính $S = 2S - S = 2 + T - \dfrac{2007}{2^{2006}} = 3 - \left(\dfrac{2007}{2^{2006}} + \dfrac{1}{2^{2005}}\right) < 3$.
2. Bạn Nguyễn Hữu Thắng (6B, THCS Yên Phong, Bắc Ninh) đã tính tổng $S = 2x + 3x^2 + \dots + (n + 1)x^n$ với $x \ne 1$ và $n$ nguyên dương bằng cách tính $(x^2 - 2x + 1)S = (x - 1)^2 S$ rồi áp dụng với $x = \dfrac{1}{2}$, $n = 2006$ để suy ra kết quả.
3. Các bạn có lời giải đúng và gọn tiêu biểu: Đỗ Trường Sơn (Hà Nội), Nguyễn Hoàng Hào (Vĩnh Phúc), Lê Thị Thúy, Đinh Thị Dạ Thảo (Thanh Hóa), Nguyễn Phi Hùng, Trần Đức Hòa (Quảng Bình), Nguyễn Thị Xuân Thảo (Bình Định).

*— Việt Hải*

### Bài T2/349 (Lớp 7)

*Cho tam giác $ABC$; trung tuyến $AD$ và $BE$ cắt nhau tại $M$. Chứng minh rằng nếu $\widehat{AMB} \le 90^\circ$ thì $AC + BC > 3AB$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/353/figures/gbkt-t2-349.svg' | relative_url }}" alt="Hình vẽ giải bài T2/349">
  <figcaption>Hình vẽ bài T2/349</figcaption>
</figure>

**Lời giải.** Vẽ trung tuyến $CF$ của $\triangle ABC$. Trên tia đối của tia $FC$ lấy điểm $N$ sao cho $FN = FC$, nối $N$ với $A$.

Dễ thấy $\triangle ANF = \triangle BCF$ (c.g.c) $\implies AN = BC$. Trong tam giác $ANC$ ta có $AN + AC > NC$ hay:

$$AC + BC > NC. \qquad (1)$$

Vì $M$ là trọng tâm tam giác $ABC$ nên:

$$NC = 2FC = 6MF. \qquad (2)$$

Ta sẽ chứng tỏ nếu $\widehat{AMB} \le 90^\circ$ thì $MF \ge \dfrac{AB}{2}$. Thật vậy, giả sử $MF < \dfrac{AB}{2} = AF = BF$ thì $\widehat{FAM} < \widehat{AMF}$ (3); $\widehat{FBM} < \widehat{BMF}$ (4). Từ (3) và (4) suy ra $\widehat{FAM} + \widehat{FBM} < \widehat{AMF} + \widehat{BMF} = \widehat{AMB} \le 90^\circ \implies \widehat{FAM} + \widehat{FBM} + \widehat{AMB} < 90^\circ + 90^\circ = 180^\circ$. Vô lí. Vậy:

$$MF \ge \frac{AB}{2}. \qquad (5)$$

Từ (1), (2) và (5) suy ra $AC + BC > 3AB$. $\blacksquare$

**Nhận xét.**
1. Gợi ý thêm hai cách giải:
   - i) Vẽ các trung tuyến $AH, BG$ của tam giác $ABM$, chúng cắt nhau tại $N$. Chứng tỏ $AH \le AE = \dfrac{1}{2}AC \implies AN \le \dfrac{1}{3}AC$. Tương tự $BN \le \dfrac{1}{3}BC$, suy ra $AC + BC \ge 3(AN + BN) > 3AB$.
   - ii) Sử dụng kết quả: $\widehat{AMB} \le 90^\circ$ thì $AB^2 \le AM^2 + BM^2$. Với cách này ta còn chứng minh được kết quả "mạnh" hơn: $AC + BC \ge AB\sqrt{10}$.
2. Nhiều bạn ở Vĩnh Phúc, Thái Nguyên, Hà Tây, Hải Dương, Nghệ An, Quảng Trị, Phú Yên có lời giải đúng và ngắn gọn.

*— Nguyễn Xuân Bình*

### Bài T3/349

*Chứng minh rằng với mỗi số nguyên dương $r$ nhỏ hơn $59$ đều tồn tại duy nhất số nguyên dương $n$ nhỏ hơn $59$ sao cho $(2^n - r)$ chia hết cho $59$.*

**Lời giải.** Vì $59$ là số nguyên tố nên theo định lí Fermat nhỏ, ta có $2^{58} - 1$ chia hết cho $59$. Giả sử $k$ là số nguyên dương nhỏ nhất sao cho $2^k - 1$ chia hết cho $59$, thế thì $k \le 58$. Ta chứng minh $k$ là ước của $58$. Thật vậy, giả sử $r$ là số dư khi chia $58$ cho $k$, nghĩa là $58 = ak + r$ với $a, r$ là số tự nhiên và $r < k$.

Ta có $2^k \equiv 1 \pmod{59}$ nên $2^{58} = 2^{ak+r} \equiv 2^r \equiv 1 \pmod{59}$, suy ra $2^r - 1$ chia hết cho $59$. Vì giả thiết $k$ là số nguyên dương nhỏ nhất có tính chất trên nên $r = 0$, do đó $k$ là ước của $58$.

Vậy $k$ chỉ có thể nhận giá trị trong tập hợp $\{1, 2, 29, 58\}$. Nếu $k = 1$ hoặc $k = 2$, thì $2^k - 1$ không chia hết cho $59$. Xét $k = 29$: ta có $2^7 = 128 \equiv 10 \pmod{59} \implies 2^{28} \equiv 10^4 \equiv 29 \pmod{59} \implies 2^{29} \equiv 58 \pmod{59} \implies 2^{29} - 1 \equiv 57 \pmod{59}$. Do đó $2^{29} - 1$ không chia hết cho $59$. Vậy số nguyên dương nhỏ nhất $k$ sao cho $2^k - 1$ chia hết cho $59$ là $58$.

Bây giờ giả sử có hai số nguyên dương $a, b$ sao cho $a < b < 59$ và $2^a, 2^b$ có cùng số dư khi chia cho $59$ thì $2^b - 2^a = 2^a(2^{b-a} - 1) \;\vdots\; 59$. Điều đó là không thể vì $b - a$ là số nguyên dương nhỏ hơn $58$ và $(2, 59) = 1$.

Ta được các số $2^1, 2^2, 2^3, \dots, 2^{58}$ khi chia cho $59$ được $58$ số dư khác nhau và khác $0$. Vậy với mỗi số nguyên dương $r$ nhỏ hơn $59$ đều tồn tại duy nhất số nguyên dương $n$ nhỏ hơn $59$ sao cho $2^n$ và $r$ có cùng số dư khi chia cho $59$, nghĩa là số $(2^n - r)$ chia hết cho $59$. $\blacksquare$

**Nhận xét.** Điểm then chốt là dùng định lí Fermat nhỏ để chứng minh $2^1, 2^2, \dots, 2^{58}$ cho $58$ số dư khác nhau và khác $0$ khi chia cho $59$. Nhiều bạn ở Hà Nội, Vĩnh Phúc, Phú Thọ, Yên Bái, Thái Bình có lời giải tốt.

*— Nguyễn Anh Dũng*

### Bài T4/349

*Giải phương trình:*

$$2x^2 - 5x + 2 = 4\sqrt{2(x^3 - 21x - 20)}. \qquad (1)$$

**Lời giải.** Điều kiện: $x^3 - 21x - 20 \ge 0 \iff (x + 1)(x + 4)(x - 5) \ge 0 \iff \left[\begin{array}{l} -4 \le x \le -1 \\ x \ge 5 \end{array}\right. (*)$.

Với điều kiện $(*)$ thì $2x^2 - 5x + 2 > 0,\; x + 4 \ge 0,\; 2x^2 - 8x - 10 \ge 0$. Do đó phương trình (1) tương đương với:

$$(2x^2 - 8x - 10) + 3(x + 4) = 4\sqrt{(2x^2 - 8x - 10)}\cdot\sqrt{x + 4}. \qquad (2)$$

Đặt $a = \sqrt{2x^2 - 8x - 10},\; b = \sqrt{x + 4}$ ($a \ge 0,\; b \ge 0$). Khi đó phương trình (2) trở thành:

$$a^2 + 3b^2 = 4ab \iff (a - b)(a - 3b) = 0.$$

- Nếu $a = b$ thì $\sqrt{2x^2 - 8x - 10} = \sqrt{x + 4} \iff 2x^2 - 9x - 14 = 0$. Tìm được $x_1 = \dfrac{9 + \sqrt{193}}{4};\; x_2 = \dfrac{9 - \sqrt{193}}{4}$ (đều thỏa mãn $(*)$).
- Nếu $a = 3b$ thì $\sqrt{2x^2 - 8x - 10} = 3\sqrt{x + 4} \iff 2x^2 - 17x - 46 = 0$. Tìm được $x_3 = \dfrac{17 + 3\sqrt{73}}{4};\; x_4 = \dfrac{17 - 3\sqrt{73}}{4}$ (đều thỏa mãn $(*)$).

Vậy phương trình đã cho có bốn nghiệm là $x_1, x_2, x_3, x_4$ như trên. $\blacksquare$

**Nhận xét.** Bài toán không khó nhưng có tới 20/106 bạn tham gia giải sai. Nhiều bạn ở Bắc Giang, Nam Định, Vĩnh Phúc, Thanh Hóa, Nghệ An, Quảng Ngãi, Tây Ninh giải tốt.

*— Trần Hữu Nam*

### Bài T5/349

*Cho $a, b, c$ là các số thực dương. Chứng minh rằng:*

$$4abc\left[\frac{1}{(a + b)^2 c} + \frac{1}{(b + c)^2 a} + \frac{1}{(c + a)^2 b}\right] + \frac{a + c}{b} + \frac{b + c}{a} + \frac{a + b}{c} \ge 9. \qquad (1)$$

**Lời giải.** Đặt vế trái của BĐT (1) là $A$, ta có:

$$A = \left(\frac{4ab}{(a + b)^2} + \frac{a}{b} + \frac{b}{a}\right) + \left(\frac{4bc}{(b + c)^2} + \frac{b}{c} + \frac{c}{b}\right) + \left(\frac{4ac}{(c + a)^2} + \frac{c}{a} + \frac{a}{c}\right).$$

Nhận thấy:

$$\frac{4ab}{(a + b)^2} + \frac{a}{b} + \frac{b}{a} = \left(\frac{4ab}{(a + b)^2} - 1\right) + \left(\frac{a^2 + b^2}{ab} - 2\right) + 3 = (a - b)^2 \cdot \frac{a^2 + ab + b^2}{ab(a + b)^2} + 3 \ge 3$$

(do $a > 0,\; b > 0$). Dấu "$=$" xảy ra khi và chỉ khi $a = b$.

Tương tự $\dfrac{4bc}{(b + c)^2} + \dfrac{b}{c} + \dfrac{c}{b} \ge 3$; $\dfrac{4ac}{(c + a)^2} + \dfrac{c}{a} + \dfrac{a}{c} \ge 3$. Vì vậy $A \ge 9$; $A = 9$ khi và chỉ khi $a = b = c$. $\blacksquare$

**Nhận xét.**
1. Cách khác: $\dfrac{4ab}{(a + b)^2} + \dfrac{a^2 + b^2}{2ab} \ge 2\sqrt{\dfrac{2(a^2 + b^2)}{(a + b)^2}} \ge 2\sqrt{\dfrac{(a + b)^2}{(a + b)^2}} = 2$ và $\dfrac{a^2 + b^2}{2ab} \ge 1$.
2. Một vài bạn nêu bài toán tổng quát cho $n$ số thực dương $a_1, \dots, a_n$ ($n \ge 3$), $S = a_1 + \dots + a_n$:
   $$(n - 1)^{n-1} a_1 a_2 \dots a_n \left(\frac{1}{(S - a_1)^{n-1} a_1} + \dots + \frac{1}{(S - a_n)^{n-1} a_n}\right) + \frac{S - a_1}{a_1} + \dots + \frac{S - a_n}{a_n} \ge n^2.$$
3. Nhiều bạn ở Hà Tây, Bắc Ninh, Nam Định, Vĩnh Phúc, Hải Phòng, Nghệ An, Thanh Hóa, Khánh Hòa, Kiên Giang, An Giang có lời giải tốt.

*— Phạm Thị Bạch Ngọc*

### Bài T6/349

*Cho tam giác $ABC$ vuông tại $B$ với $AB = 2BC$. Lấy điểm $D$ thuộc cạnh $AC$ sao cho $BC = CD$, điểm $E$ thuộc cạnh $AB$ sao cho $AD = AE$. Chứng minh rằng $AD^2 = AB \cdot BE$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/353/figures/gbkt-t6-349.svg' | relative_url }}" alt="Hình vẽ giải bài T6/349">
  <figcaption>Hình vẽ bài T6/349</figcaption>
</figure>

**Lời giải.** Trên tia đối của tia $AC$ lấy điểm $F$ sao cho $CF = CD = BC$. Suy ra tam giác $BDF$ vuông tại $B$ và $DF = AB$. Xét hai góc vuông tại $B$ ta có $\widehat{ABD} = \widehat{CBF} = \widehat{BFC}$. Từ đó $\triangle ABD \backsim \triangle AFB$.

Nên $\dfrac{AB}{AF} = \dfrac{AD}{AB}$ hay:

$$\frac{DF}{AF} = \frac{AD}{DF} = \frac{DF - AD}{AF - DF} = \frac{AB - AE}{AD} = \frac{BE}{AD} \quad (\text{do } AB = DF,\; AD = AE).$$

Từ $\dfrac{AD}{DF} = \dfrac{BE}{AD}$ ta có $AD^2 = DF \cdot BE = AB \cdot BE$. $\blacksquare$

**Nhận xét.** Một số bạn dùng định lí Pythagore và tính toán ra kết quả. Đông đảo học sinh trên cả nước có lời giải tốt.

*— Vũ Kim Thủy*

### Bài T7/349

*Trong mặt phẳng cho hai đường thẳng $\Delta_1, \Delta_2$ cắt nhau tại $O$. Điểm $M$ thay đổi, không thuộc $\Delta_1, \Delta_2$ sao cho $OM = R$ không đổi. $H, K$ theo thứ tự là hình chiếu vuông góc của $M$ trên $\Delta_1, \Delta_2$. Tìm tập hợp tâm đường tròn nội tiếp của tam giác $MHK$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/353/figures/gbkt-t7-349.svg' | relative_url }}" alt="Hình vẽ giải bài T7/349">
  <figcaption>Hình vẽ bài T7/349</figcaption>
</figure>

**Lời giải.** Giả sử đường tròn tâm $O$ bán kính $R$ cắt đường thẳng $\Delta_1$ tại $A, C$; cắt đường thẳng $\Delta_2$ tại $B, D$ (hình vẽ). Xét trường hợp $M$ nằm trong góc $AOB$.

- **Phần thuận.** Với $I$ là tâm đường tròn nội tiếp tam giác $MHK$, xét khả năng $H$ thuộc đoạn $OA$ và $K$ thuộc đoạn $OB$ (còn các khả năng $K$ thuộc đoạn $OD$ hoặc $H$ thuộc đoạn $OC$ ta tiến hành một cách tương tự). Nhận thấy:
  $$\widehat{IHO} = 90^\circ - \frac{\widehat{MHK}}{2}. \qquad (1)$$
  Mặt khác:
  $$\widehat{AMI} = \widehat{AMH} + \frac{\widehat{HMK}}{2} = \widehat{ACM} + \frac{\widehat{HMK}}{2} = \frac{\widehat{AOM}}{2} + \frac{\widehat{HMK}}{2} = \frac{\widehat{HKM} + \widehat{HMK}}{2} = 90^\circ - \frac{\widehat{MHK}}{2}. \qquad (2)$$
  Từ (1), (2) có $\widehat{IHO} = \widehat{AMI}$, nghĩa là bốn điểm $A, M, I, H$ cùng nằm trên một đường tròn. Từ đó $\widehat{AIM} = \widehat{AHM} = 90^\circ$ (3). Tương tự, bốn điểm $B, M, I, K$ cùng nằm trên một đường tròn, nên $\widehat{MIB} = \widehat{MKB} = 90^\circ$ (4). Từ (3), (4) suy ra $A, I, B$ thẳng hàng, hay $I$ thuộc đoạn $AB$ (trừ hai điểm $A, B$).
- **Phần đảo.** Lấy $I$ tùy ý trên đoạn $AB$ (trừ hai điểm $A, B$). Qua $I$ dựng đường thẳng vuông góc với $AB$ cắt cung nhỏ $AB$ của đường tròn $(O, R)$ tại $M$. Dựng $MH \perp AC,\; MK \perp BD$. Xét các tứ giác nội tiếp $AMIH, BMIK$, ta thấy $\widehat{HMI} = \widehat{OAB} = \widehat{OBA} = \widehat{KMI}$ (5). Chú ý rằng $\widehat{HMI} = \widehat{HAI} = \widehat{KBI} = \widehat{KMI}$, tính góc $AMI$ như ở phần thuận, ta có:
  $$\widehat{MHI} = 90^\circ - \widehat{AMI} = 90^\circ - \left(\frac{\widehat{HMK}}{2} + \frac{\widehat{HKM}}{2}\right) = \frac{\widehat{MHK}}{2}. \qquad (6)$$
  Từ (5), (6) và để ý tới tia $HI$ nằm giữa hai tia $HM$ và $HK$, suy ra $I$ là tâm đường tròn nội tiếp tam giác $MHK$.

Lập luận tương tự trên, khi $M$ nằm trong góc $BOC$ thì $I$ thuộc đoạn $BC$ (trừ $B, C$); khi $M$ nằm trong góc $COD$ thì $I$ thuộc đoạn $CD$ (trừ $C, D$); khi $M$ nằm trong góc $AOD$ thì $I$ thuộc đoạn $AD$ (trừ $A, D$).

- **Kết luận:** Tập hợp các điểm $I$, tâm đường tròn nội tiếp tam giác $MHK$, là biên của hình chữ nhật $ABCD$ (trừ các điểm $A, B, C, D$). $\blacksquare$

**Nhận xét.** Số lời giải gửi về Tòa soạn không nhiều. Các bạn giải hoàn chỉnh tiêu biểu đến từ Bắc Ninh, Phú Thọ, Hà Tĩnh, Thanh Hóa, Quảng Ngãi, Kiên Giang.

*— Hồ Quang Vinh*

### Bài T8/349

*Cho $p_1, p_2, p_3$ (với $p_1 < p_2 < p_3$) là ba số nguyên tố. Gọi tập hợp*

$$A = \{n \mid n \in \mathbb{N}^*,\; 1 \le n \le p_1 p_2 p_3,\; n \not\vdots\, p_1,\; n \not\vdots\, p_2,\; n \not\vdots\, p_3\}.$$

*Chứng minh rằng $|A| \ge 8$ (kí hiệu $|A|$ là số các phần tử của tập hợp $A$). Đẳng thức xảy ra khi nào?*

**Lời giải.**

*Cách 1 (Theo đa số các bạn).* Kí hiệu $B, C, D$ theo thứ tự là tập hợp các số $n \in \mathbb{N}^*,\; n \le p_1 p_2 p_3$ mà $n \;\vdots\; p_1$, $n \;\vdots\; p_2$, $n \;\vdots\; p_3$. Dễ thấy $|B| = p_2 p_3,\; |C| = p_1 p_3,\; |D| = p_1 p_2$, $|B \cap C| = p_3,\; |B \cap D| = p_2,\; |C \cap D| = p_1$ và $|B \cap C \cap D| = 1$.

Do đó:

$$|B \cup C \cup D| = |B| + |C| + |D| - |B \cap C| - |C \cap D| - |B \cap D| + |B \cap C \cap D| = p_1 p_2 + p_2 p_3 + p_3 p_1 - p_1 - p_2 - p_3 + 1.$$

Suy ra $|A| = p_1 p_2 p_3 - |B \cup C \cup D| = (p_1 - 1)(p_2 - 1)(p_3 - 1) \ge (2 - 1)(3 - 1)(5 - 1) = 8$.

$|A| = 8 \iff p_1 = 2,\; p_2 = 3,\; p_3 = 5$ và $A = \{1, 7, 11, 13, 17, 19, 23, 29\}$.

*Cách 2 (Theo bạn Phạm Hồng Hạnh, 11 Toán, THPT chuyên Hoàng Văn Thụ, Hòa Bình).* Rõ ràng $|A| = \varphi(p_1 p_2 p_3)$, ở đó $\varphi$ là hàm Euler. Theo tính chất nhân tính của hàm Euler ta có $|A| = \varphi(p_1)\varphi(p_2)\varphi(p_3) = (p_1 - 1)(p_2 - 1)(p_3 - 1) \ge 8$. $\blacksquare$

**Nhận xét.** Tất cả các bạn đều chỉ dừng lại ở việc chỉ ra dấu bằng khi $p_1 = 2, p_2 = 3, p_3 = 5$ mà quên chỉ ra tập hợp $A$. Nhiều bạn ở Phú Thọ, Bắc Ninh, Vĩnh Phúc, Hà Tây, Đà Nẵng, Bến Tre, TP. Hồ Chí Minh, Đắk Lắk có lời giải tốt.

*— Đặng Hùng Thắng*

### Bài T9/349

*Cho sáu số thực $a, b, c, a_1, b_1, c_1$ (với $a, a_1$ khác $0$) thỏa mãn hệ thức*

$$\left(\frac{c}{a} - \frac{c_1}{a_1}\right)^2 + \left(\frac{b}{a} - \frac{b_1}{a_1}\right) \cdot \frac{b c_1 - c b_1}{a a_1} < 0. \qquad (1)$$

*Chứng minh rằng hai phương trình $ax^2 + bx + c = 0$ và $a_1 x^2 + b_1 x + c_1 = 0$ đều có các nghiệm phân biệt và các nghiệm của chúng nằm xen kẽ nhau khi biểu diễn trên trục số.*

**Lời giải.** Ta có phương trình $ax^2 + bx + c = 0 \iff x^2 + \dfrac{b}{a}x + \dfrac{c}{a} = 0$, và $a_1 x^2 + b_1 x + c_1 = 0 \iff x^2 + \dfrac{b_1}{a_1}x + \dfrac{c_1}{a_1} = 0$.

Đặt $\dfrac{b}{a} = p,\; \dfrac{c}{a} = q,\; \dfrac{b_1}{a_1} = p_1,\; \dfrac{c_1}{a_1} = q_1$. Các phương trình trên trở thành:

$$x^2 + px + q = 0 \quad (2) \qquad \text{và} \qquad x^2 + p_1 x + q_1 = 0. \quad (3)$$

Điều kiện (1) là $(q - q_1)^2 + (p - p_1)(p q_1 - q p_1) < 0$ (4). Suy ra $p - p_1 \ne 0$.

Như ta đã biết trong lí thuyết về tam thức bậc hai: hai phương trình (2) và (3) đều có các nghiệm phân biệt, các nghiệm của chúng nằm xen kẽ nhau khi biểu diễn trên trục số khi và chỉ khi đồ thị các hàm số $y = x^2 + px + q$ $(C)$ và $y = x^2 + p_1 x + q_1$ $(C_1)$ cắt nhau tại một điểm nằm dưới trục hoành (5).

Hoành độ giao điểm của hai đồ thị $(C)$ và $(C_1)$ là nghiệm của phương trình $x^2 + px + q = x^2 + p_1 x + q_1 \iff x = \dfrac{q_1 - q}{p - p_1}$. Ta có tung độ giao điểm của $(C)$ và $(C_1)$ bằng:

$$y = \left(\frac{q_1 - q}{p - p_1}\right)^2 + p\left(\frac{q_1 - q}{p - p_1}\right) + q = \frac{1}{(p - p_1)^2}\left((q_1 - q)^2 + p(q_1 - q)(p - p_1) + q(p - p_1)^2\right)$$

$$= \frac{1}{(p - p_1)^2}\left((q - q_1)^2 + (p - p_1)(p q_1 - q p_1)\right) < 0 \quad (\text{do } (4)).$$

Khẳng định (5) được chứng minh, nên khẳng định ở đề bài được chứng minh. $\blacksquare$

**Nhận xét.** Bài toán thuộc dạng cơ bản, có nhiều lí luận hay. Nhiều bạn lớp 10 ở Phú Thọ, Bắc Ninh, Hà Tây, Thanh Hóa, Nghệ An, Hà Tĩnh, Thừa Thiên – Huế, Hậu Giang giải đúng và gọn.

*— Nguyễn Minh Đức*

### Bài T10/349

*Tìm tất cả các đa thức $P(x)$ có hệ số thực thỏa mãn $P(x) \cdot P(x + 1) = P(x^2 + 2)$ với mọi $x \in \mathbb{R}$.*

**Lời giải (Theo đa số các bạn).** Với đa thức hằng $P(x) \equiv a$, ta có $a^2 = a$ nên $a = 0$ hoặc $a = 1$. Ta thấy $P(x) \equiv 0$ và $P(x) \equiv 1$ thỏa mãn bài ra.

Xét trường hợp $P(x)$ khác hằng số. Ta có các nhận xét sau:
- Đa thức bậc hai $P(x) = x^2 - x + 2$ thỏa mãn bài ra.
- Nếu $P(x)$ thỏa mãn bài toán thì hiển nhiên mọi đa thức dạng $Q(x) = (P(x))^n$ ($n \in \mathbb{N}^*$) cũng thỏa mãn bài ra.
- Đa thức $P(x)$ thỏa mãn bài toán thì hệ số bậc cao nhất bằng $1$.
- Đa thức $P(x)$ thỏa mãn bài toán thì nó không thể có nghiệm thực. Thật vậy, nếu $x_0$ là nghiệm thì dãy số dương tăng $x_1 = x_0^2 + 2,\; x_2 = x_1^2 + 2, \dots$ cũng là nghiệm, mâu thuẫn.

Vậy bậc của $P(x)$ là một số chẵn, $\deg P(x) = 2m$ ($m \in \mathbb{N}^*$). Đặt $P(x) = (x^2 - x + 2)^m + Q(x)$, $\deg Q(x) = q < 2m$. Thế vào điều kiện bài ra, ta thu được:

$$(x^2 - x + 2)^m Q(x + 1) + (x^2 + x + 2)^m Q(x) + Q(x)Q(x + 1) = Q(x^2 + 2). \qquad (1)$$

Ta chứng minh $Q(x) \equiv 0$. Giả sử $Q(x) \not\equiv 0$. Bậc của đa thức ở vế trái của (1) bằng $2m + q$, còn bậc của đa thức ở vế phải bằng $2q$. So sánh bậc của hai vế, ta thu được $q = 2m$. Điều này là vô lí. Vậy $Q(x) \equiv 0$ và $P(x) = (x^2 - x + 2)^m$.

**Kết luận:** Các đa thức thỏa mãn điều kiện bài ra là $P(x) \equiv 0$, $P(x) \equiv 1$, $P(x) = (x^2 - x + 2)^m$, $m \in \mathbb{N}^*$. $\blacksquare$

**Nhận xét.** Bài toán khó, liên quan đến định lí cơ bản của đại số và số phức. Bạn Phan Tiến Dũng (11T, THPT chuyên Hưng Yên) đã nêu ra một loạt bài toán tương tự. Nhiều bạn trên cả nước có lời giải tốt.

*— Nguyễn Văn Mậu*

### Bài T11/349

*Gọi $AA_1, BB_1, CC_1$ là các đường phân giác trong của tam giác $ABC$ và $A_2, B_2, C_2$ theo thứ tự là các tiếp điểm của đường tròn nội tiếp tam giác $ABC$ với các cạnh $BC, CA, AB$. Kí hiệu $S, S_1, S_2$ theo thứ tự là diện tích của các tam giác $ABC, A_1B_1C_1, A_2B_2C_2$. Chứng minh rằng:*

$$\frac{3}{S_1} - \frac{2}{S_2} \le \frac{4}{S}.$$

**Lời giải.**

**Bổ đề 1.** *Cho tam giác $ABC$ và điểm $M$ nằm trong tam giác; $AM, BM, CM$ theo thứ tự cắt $BC, CA, AB$ tại $A', B', C'$. Khi đó*

$$S_{A'B'C'} = \frac{2\prod \alpha}{\prod(\alpha + \beta)} \cdot S_{ABC},$$

*trong đó $\prod \alpha = \alpha\beta\gamma$; $\prod(\beta + \gamma) = (\beta + \gamma)(\gamma + \alpha)(\alpha + \beta)$ (với $\alpha = S_{MBC},\; \beta = S_{MCA},\; \gamma = S_{MAB}$).* (Xem chứng minh trong lời giải bài T10/248, THTT số 252, tháng 6 năm 1998.)

**Bổ đề 2.** *Cho tam giác $ABC$. Ta luôn có $3 + \sum \cos(B - C) \le 4\sum \cos A$.*

*Chứng minh bổ đề 2.* Nếu tam giác $ABC$ không nhọn thì $\prod \cos A \le 0 < \prod(1 - \cos A)$. Nếu tam giác $ABC$ nhọn thì:

$$\prod \cot\frac{A}{2} = \sum \tan\frac{B + C}{2} \le \sum \frac{\tan B + \tan C}{2} = \sum \tan A = \prod \tan A$$

$$\implies \prod \frac{\cos\frac{A}{2}}{\sin\frac{A}{2}} \le \prod \frac{\sin A}{\cos A} \implies \prod \frac{2\cos^2\frac{A}{2}}{\sin A} \le \prod \frac{\sin A}{\cos A} \implies \prod \cos A(1 + \cos A) \le \prod \sin^2 A$$

$$\implies \prod \cos A \cdot \prod(1 + \cos A) \le \prod(1 + \cos A) \cdot \prod(1 - \cos A) \implies \prod \cos A \le \prod(1 - \cos A).$$

Tóm lại, với tam giác $ABC$ bất kì, ta có:

$$\prod \cos A \le \prod(1 - \cos A) \implies 2\prod \cos A \le 1 - \sum \cos A + \sum \cos B\cos C$$

$$\implies 1 - \sum \cos^2 A \le 1 + \sum \cos(B + C) + \sum \cos B\cos C \implies 1 - \sum \cos^2 A \le 1 - \sum \sin B\sin C + 2\sum \cos B\cos C$$

$$\implies \sum \sin B\sin C \le \left(\sum \cos A\right)^2. \qquad (1)$$

Mặt khác, từ bất đẳng thức kép quen thuộc $1 < \sum \cos A \le \dfrac{3}{2}$, ta có:

$$\left(\sum \cos A - \frac{3}{2}\right)\left(\sum \cos A - 1\right) \le 0 \implies \left(\sum \cos A\right)^2 - \frac{5}{2}\sum \cos A + \frac{3}{2} \le 0. \qquad (2)$$

Từ (1), (2) suy ra $\sum \sin B\sin C - \dfrac{5}{2}\sum \cos A + \dfrac{3}{2} \le 0 \implies 2\sum \sin B\sin C + 3 \le 5\sum \cos A \implies \sum(\cos(B - C) - \cos(B + C)) + 3 \le 5\sum \cos A \implies \sum \cos(B - C) + \sum \cos A + 3 \le 5\sum \cos A \implies 3 + \sum \cos(B - C) \le 4\sum \cos A$ (đpcm).

*Chú ý:*
1. Trong chứng minh bổ đề 2 đã dùng $\dfrac{\tan x + \tan y}{2} \ge \tan\dfrac{x + y}{2}$ ($\forall x, y \in [0; \pi/2)$) và $1 - \sum \cos^2 A = 2\prod \cos A$.
2. $\sum \cos(B - C) + 3 \le 4\sum \cos A \iff \sum h_a \le 2R + 5r$.
3. $4\sum \cos A \ge 3 + \sum \cos(B - C) = \sum(1 + \cos(B - C)) = 2\sum \cos^2\dfrac{B - C}{2} \ge 6\sqrt[3]{\prod \cos^2\dfrac{B - C}{2}} \ge 6\prod \cos\dfrac{B - C}{2} \implies \sum \cos A \ge \dfrac{3}{2}\prod \cos\dfrac{B - C}{2}$.

**Trở lại việc giải bài toán T11/349.** Từ bổ đề 1, ta có $\dfrac{S}{S_1} = \dfrac{\prod(b + c)}{2\prod a}$ và $\dfrac{S}{S_2} = \dfrac{\prod((p - b) + (p - c))}{2\prod(p - a)} = \dfrac{\prod a}{2\prod(p - a)}$.

Từ đó, theo định lí sin:

$$\frac{3S}{S_1} - \frac{2S}{S_2} = \frac{\frac{3}{2}\prod \cos\frac{B - C}{2}}{\prod \sin\frac{A}{2}} - \frac{1}{\prod \sin\frac{A}{2}} = \frac{\frac{3}{2}\prod \cos\frac{B - C}{2} - 1}{\prod \sin\frac{A}{2}} \le \frac{\sum \cos A - 1}{\prod \sin\frac{A}{2}} = \frac{4\prod \sin\frac{A}{2}}{\prod \sin\frac{A}{2}} = 4.$$

Suy ra $\dfrac{3}{S_1} - \dfrac{2}{S_2} \le \dfrac{4}{S}$. Đẳng thức xảy ra $\iff \triangle ABC$ đều. $\blacksquare$

**Nhận xét.** Có 37 bạn tham gia giải, 33 bạn giải đúng. Hơn nữa từ bổ đề 2 và $S_2 \le \dfrac{1}{4}S$ còn suy ra bất đẳng thức mạnh hơn $\dfrac{1}{S_1} - \dfrac{1}{2S_2} \le \dfrac{2}{S}$.

*— Nguyễn Minh Hà*

### Bài T12/349

*Cho góc tam diện $Sxyz$ thỏa mãn $\widehat{xSy} = 121^\circ;\; \widehat{xSz} = 59^\circ$. Trên tia $Sx$ lấy điểm $A$ sao cho $SA = a$ cho trước. Trên tia phân giác của góc $\widehat{zSy}$ lấy điểm $B$ thỏa mãn $SB = a\sqrt{3}$. Tính các góc của tam giác $SAB$.*

**Lời giải.** Gọi $\vec{a}, \vec{b}, \vec{c}$ lần lượt là vectơ đơn vị trên các cạnh $Sx, Sy, Sz$. Vì $B$ thuộc tia phân giác của góc $\widehat{ySz}$ và $|\vec{b}| = |\vec{c}| = 1$ nên $\overrightarrow{SB}$ cùng hướng với $\overrightarrow{SC} = \vec{b} + \vec{c}$.

Từ $\vec{a} \cdot \vec{b} = \cos 121^\circ = -\cos 59^\circ = -\vec{a} \cdot \vec{c}$ ta được $\vec{a} \cdot (\vec{b} + \vec{c}) = 0$, cũng tức là $\overrightarrow{SA} \cdot \overrightarrow{SB} = 0$.

Suy ra $SA \perp SB$ hay tam giác $SAB$ vuông ở $S$: $\widehat{ASB} = 90^\circ$. Từ $SA = a,\; SB = a\sqrt{3}$ ta tìm được $AB = 2a$. Suy ra $\widehat{SAB} = 60^\circ$ và $\widehat{SBA} = 30^\circ$. $\blacksquare$

**Nhận xét.** Mệnh đề tổng quát: *Nếu một góc tam diện có hai mặt bù nhau thì cạnh chung của hai mặt đó vuông góc với tia phân giác của mặt thứ ba còn lại.*

*— Nguyễn Đăng Phất*

### Bài L1/349

*Từ độ cao $h_1, h_2$ người ta ném cùng lúc hai vật có khối lượng $m_1, m_2$ (xem như hai chất điểm) theo phương ngang với vận tốc tương ứng là $v_1, v_2$. Vật thứ hai chạm đất tại $B$, va chạm đàn hồi với đất, nảy lên và rơi xuống chạm đất lần thứ hai tại $A$ cùng thời điểm với vật thứ nhất. Biết $h_2 = 20\text{ m}$. Tìm $h_1$ và tỉ số $\dfrac{v_1}{v_2}$ (lấy $g = 10\text{ m/s}^2$).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/353/figures/gbkt-l1-349.svg' | relative_url }}" alt="Hình vẽ giải bài L1/349 — Quỹ đạo hai vật ném ngang">
  <figcaption>Hình vẽ bài L1/349</figcaption>
</figure>

**Lời giải.** Để tìm được $h_1$ và tỉ số $\dfrac{v_1}{v_2}$ dĩ nhiên quỹ đạo của hai vật phải nằm trong cùng một mặt phẳng thẳng đứng (chứa hai điểm ném) và hai vật cùng chạm đất tại $A$ như hình vẽ.

Theo phương ngang hai vật đều chuyển động thẳng đều với vận tốc tương ứng $v_1$ và $v_2$ (vì va chạm của $m_2$ với đất là va chạm đàn hồi nên thành phần nằm ngang của vận tốc của $m_2$ sau va chạm vẫn bằng $v_2$).

Gọi $t$ là khoảng thời gian kể từ lúc bắt đầu ném cho đến khi hai vật cùng chạm đất tại $A$, ta có:

$$HA = v_1 t = v_2 t \implies \frac{v_1}{v_2} = 1.$$

Ngoài ra ta có $h_1 = \dfrac{gt^2}{2}$ (1). Xét chuyển động của vật $m_2$ ta có $BA = 2HB \implies HB = \dfrac{HA}{3} = \dfrac{v_2 t}{3}$. Gọi $t_1$ là khoảng thời gian kể từ lúc ném cho đến khi vật thứ hai chạm đất tại $B$, ta lại có $HB = v_2 t_1 \implies t_1 = \dfrac{t}{3}$.

Từ đó $h_2 = \dfrac{gt_1^2}{2} = \dfrac{gt^2}{18}$ (2). Từ (1) và (2) tìm được $h_1 = 9h_2 = 180\text{ m}$.

*— Mai Anh*

### Bài L2/349

*Một mạch điện xoay chiều như sơ đồ (hình vẽ). Cho $R_1 = Z_L = 5\sqrt{3}\,\Omega;\; R_2 = Z_C = 5\,\Omega$. Hai vôn kế $V_1$ và $V_2$ chỉ cùng một giá trị $U = 20\text{ V}$. Hãy xác định các số chỉ của các ampe kế $A_1, A_2, A$ và số chỉ của vôn kế $V$; tìm giá trị của điện trở $R$. Bỏ qua điện trở của các ampe kế và dây dẫn nối; coi điện trở các vôn kế là vô cùng lớn.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/353/figures/gbkt-l2-349-mach.svg' | relative_url }}" alt="Sơ đồ mạch điện bài L2/349">
  <figcaption>Sơ đồ mạch điện bài L2/349</figcaption>
</figure>

**Lời giải.** Tính tổng trở $Z_1$ và $Z_2$ của các đoạn mạch $R_1 C$ và $R_2 L$:

$$Z_1 = \sqrt{R_1^2 + Z_C^2} = \sqrt{(5\sqrt{3})^2 + 5^2} = 10\,(\Omega); \qquad Z_2 = \sqrt{R_2^2 + Z_L^2} = \sqrt{5^2 + (5\sqrt{3})^2} = 10\,(\Omega).$$

Cường độ dòng điện hiệu dụng qua các đoạn mạch là $I_1 = \dfrac{U}{Z_1} = \dfrac{20}{10} = 2\text{ (A)}$; $I_2 = \dfrac{U}{Z_2} = \dfrac{20}{10} = 2\text{ (A)}$; suy ra $I_1 = I_2$.

Độ lệch pha $U$ so với $I_1$: $\tan\varphi_1 = \dfrac{-Z_C}{R_1} = \dfrac{-5}{5\sqrt{3}} = \dfrac{-1}{\sqrt{3}} \implies \varphi_1 = -30^\circ$ ($U$ trễ pha so với $I_1$ một góc $30^\circ$).

Độ lệch pha $U$ so với $I_2$: $\tan\varphi_2 = \dfrac{Z_L}{R_2} = \dfrac{5\sqrt{3}}{5} = \sqrt{3} \implies \varphi_2 = 60^\circ$ ($U$ sớm pha so với $I_2$ một góc $60^\circ$).

Kết quả tìm được cho thấy $\vec{I}_1 \perp \vec{I}_2$; mặt khác do $I_1 = I_2$ nên $I = I_1\sqrt{2} = 2\sqrt{2}\text{ (A)}$. Từ đây suy ra $R = \dfrac{U}{I} = \dfrac{20}{2\sqrt{2}} = 5\sqrt{2}\,(\Omega)$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/353/figures/gbkt-l2-349-fresnel.svg' | relative_url }}" alt="Giản đồ vectơ Fresnel bài L2/349">
  <figcaption>Giản đồ vectơ Fresnel</figcaption>
</figure>

Trên giản đồ vectơ Fresnel ở hình bên ta biểu diễn $U_{PD}$ bằng vectơ $\overrightarrow{PD}$, $U_{DQ}$ bằng vectơ $\overrightarrow{PE}$, với $PD = PE$, vì $U_{PD} = U_{DQ} = U = 20\text{ (V)}$. Dễ dàng thấy rằng $U_{PD}$ sớm pha so với $U_{DQ}$ một góc $\varphi = 15^\circ$.

$$U_{PQ}^2 = U_{PD}^2 + U_{DQ}^2 + 2 U_{PD} U_{DQ} \cos\varphi = U^2 + U^2 + 2U^2\cos\varphi$$

$$\implies U_{PQ} = U\sqrt{2(1 + \cos\varphi)} = 20\sqrt{2(1 + \cos 15^\circ)} \approx 39{,}7\text{ (V)}.$$

**Kết quả:** Hai ampe kế $A_1, A_2$ chỉ các giá trị $I_1 = I_2 = 2\text{ (A)}$; ampe kế $A$ chỉ giá trị $I = 2\sqrt{2}\text{ (A)}$; vôn kế $V$ chỉ giá trị $U_{PQ} \approx 39{,}7\text{ (V)}$ và $R = 5\sqrt{2}\,(\Omega)$. $\blacksquare$

**Nhận xét.** Các bạn có lời giải tốt: Nguyễn Bình (Thái Bình), Thế Anh (Phú Thọ), Nguyễn Trung Thành (Hà Tĩnh).

*— Nguyễn Văn Thuận*
