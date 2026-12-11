---
layout: thtt_article
title: "Giải bài kì trước (Các bài của số 384)"
slug: "10-giai-bai-ky-truoc-384"
section: "Giải bài kì trước"
author: "Tòa soạn Toán học và Tuổi trẻ"
issue: 388
month: "10"
year: 2009
magazine_pages: "18–24"
pages: "18–24"
lang: vi
permalink: /thtt/388/10-giai-bai-ky-truoc-384/
---

### ★ Bài T1/384

*Hãy thay các chữ khác nhau trong đẳng thức sau bởi các chữ số khác nhau để được một đẳng thức đúng:*

$$\text{VỀ} + \text{TRƯỜNG} + \text{SA} = 22 \times 12 \times 2009.$$

**Lời giải.** Chú ý: Số tự nhiên $n$ và tổng các chữ số của nó $s(n)$ có cùng số dư khi chia cho $9$, nên $n - s(n)$ luôn chia hết cho $9$.

Giả sử có $530376 = \text{VỀ} + \text{TRƯỜNG} + \text{SA}$, trong đó các chữ được thay bằng các chữ số $0, 1, 2, 3, 4, 5, 6, 7, 8, 9$. Sử dụng chú ý trên đối với ba số hạng của tổng trên được

$$530376 - (0 + 1 + 2 + 3 + 4 + 5 + 6 + 7 + 8 + 9)$$

chia hết cho $9$ hay $530376 - 45 = 530331$ chia hết cho $9$, nhưng điều này không xảy ra, nghĩa là điều giả sử không đúng. Vậy không thể thay các chữ khác nhau trong đẳng thức đã cho bởi các chữ số khác nhau để được một đẳng thức đúng. $\square$

*Nhận xét (Việt Hải):* Bạn Nguyễn Thị Kiều Duyên (Quảng Ngãi) nhận xét nếu thay dấu cộng trước chữ SA bằng dấu trừ thì có các đẳng thức đúng như $27 + 530418 - 69 = 530376$, ... Nhiều bạn có lời giải đúng đến từ Phú Thọ, Vĩnh Phúc, Hải Phòng, Nghệ An.

---

### ★ Bài T2/384

*Ta đã biết hai tam giác vuông có độ dài các cạnh là các số nguyên dương như $(5, 12, 13)$ và $(6, 8, 10)$ đồng thời số đo diện tích của mỗi tam giác bằng số đo chu vi của mỗi tam giác đó. Hỏi còn tam giác vuông nào có tính chất như vậy nữa không?*

**Lời giải.** Gọi $b, c$ là độ dài các cạnh góc vuông, $a$ là độ dài cạnh huyền của tam giác vuông đang xét ($a, b, c$ nguyên dương, $b \ge c$). Theo định lí Pythagore ta có

$$b^2 + c^2 = a^2, \qquad (1)$$

$$bc = 2(a + b + c) \quad (\text{giả thiết}). \qquad (2)$$

Từ $(1)$ suy ra $(b + c)^2 - 2bc = a^2 \Rightarrow (b + c)^2 - 4(a + b + c) = a^2 \Rightarrow (b + c - 2)^2 = (a + 2)^2 \Rightarrow b + c - 2 = a + 2$ (do $b + c \ge 2$) $\Rightarrow a = b + c - 4$. $(3)$

Thay $(3)$ vào $(2)$ ta được $bc = 4(b + c - 2) \Rightarrow (b - 4)(c - 4) = 8 = 4 \cdot 2 = 8 \cdot 1$ (lưu ý $b - 4 > -4, c - 4 > -4$). Suy ra

$$\begin{cases} b = 8 \\ c = 6 \\ a = 10 \end{cases} \quad \text{hoặc} \quad \begin{cases} b = 12 \\ c = 5 \\ a = 13. \end{cases}$$

Như vậy, ngoài hai tam giác vuông đã cho trong bài toán, không còn tam giác vuông nào có tính chất như vậy nữa. $\square$

*Nhận xét (Nguyễn Xuân Bình):* Tất cả các bạn tham gia giải đều đúng và lập luận chính xác, nhiều bạn có lời giải tốt đến từ Hà Nội, Phú Thọ, Vĩnh Phúc, Bắc Giang, Bắc Ninh, Hà Nam, Nam Định, Nghệ An, Quảng Ngãi, TP. Hồ Chí Minh.

---

### ★ Bài T3/384

*Cho $1003$ số hữu tỉ khác $0$, trong đó bốn số bất kì nào trong chúng cũng có thể lập thành một tỉ lệ thức. Chứng minh rằng trong các số đã cho có ít nhất $1000$ số bằng nhau.*

**Lời giải.** *(Theo bạn Trương Đình Đức, 9B, THCS Lý Nhật Quang, Đô Lương, Nghệ An).*

Từ $1003$ số đã cho, chọn ra ba số bất kì $a, b, c$. Do bốn số bất kì nào cũng có thể lập thành một tỉ lệ thức nên $1000$ số còn lại chỉ nhận một trong ba giá trị là $\dfrac{ab}{c}, \dfrac{ac}{b}, \dfrac{bc}{a}$. Do đó, theo nguyên lí Dirichlet tồn tại ít nhất $334$ *(bài in ghi 333)* số bằng nhau. Lấy bất kì ba số $x = y = z$ trong các số này cùng với lần lượt $1$ trong $1000$ số còn lại, ta cũng được các tỉ lệ thức. Do vậy $1000$ số này bằng nhau và bằng $x = y = z$. Vậy cả $1003$ số đã cho bằng nhau. $\square$

*Nhận xét (Trần Hữu Nam):* Với lời giải trên, ta được kết quả mạnh hơn là cả $1003$ số bằng nhau. Khái quát: với $n$ số hữu tỉ khác $0$ ($n \in \mathbb{N}, n > 7$) mà bốn số bất kì lập thành tỉ lệ thức thì cả $n$ số đó bằng nhau. Ngoài bạn Đức, bạn Hà Nhật Cương (Nghệ An) cũng có lời giải tốt.

---

### ★ Bài T4/384

*Cho $x, y, z$ là các số không âm và thỏa mãn $x + y + z = 1$. Tìm giá trị lớn nhất của biểu thức*

$$P = (x + 2y + 3z)(6x + 3y + 2z).$$

**Lời giải.** Áp dụng BĐT $ab \le \dfrac{1}{4}(a + b)^2$, đẳng thức xảy ra khi và chỉ khi $a = b$.

- **Cách 1.** Ta có

$$2P = (2x + 4y + 6z)(6x + 3y + 2z) \le \frac{\big(8(x + y + z) - y\big)^2}{4} = \frac{(8 - y)^2}{4} \le \frac{8^2}{4} = 16.$$

(Do $x + y + z = 1$ nên $0 \le y \le 1$). Vậy $P \le 8$; $P = 8$ khi và chỉ khi $y = 0, x + z = 1, 2x + 6z = 6x + 2z \iff x = \dfrac{1}{2}, y = 0, z = \dfrac{1}{2}$.

- **Cách 2.**

$$P = 6x^2 + 6y^2 + 6z^2 + 15xy + 13yz + 20zx = 6(x + y + z)^2 + 3xy + yz + 8xz$$

$$= 6(x + y + z)^2 + 3x(y + z) + 5z(x + y) - 4yz \le 6(x + y + z)^2 + 3\frac{(x + y + z)^2}{4} + 5\frac{(x + y + z)^2}{4} = 8(x + y + z)^2 = 8.$$

Vậy giá trị lớn nhất của $P$ là $8$, đạt được khi và chỉ khi $x = \dfrac{1}{2}; y = 0; z = \dfrac{1}{2}$. $\square$

*Nhận xét (Phạm Thị Bạch Ngọc):* Đa số các bạn giải theo một trong hai cách trên. Tuyên dương các bạn có lời giải tốt đến từ Vĩnh Phúc, Phú Thọ, Bắc Giang, Hà Nam, Thanh Hóa, Thái Bình, Bình Định.

---

### ★ Bài T5/384

*Cho tứ giác $ABCD$ nội tiếp đường tròn $(O)$. Các đường phân giác của các góc $BAD$ và $BCD$ cắt nhau tại điểm $K$ nằm trên đường chéo $BD$. Gọi $M$ là trung điểm của $BD$, $Q$ là giao điểm khác $A$ của đường thẳng $AM$ với đường tròn $(O)$. Đường thẳng qua $C$ song song với $AD$ cắt tia $AM$ tại điểm $P$, $N$ là trung điểm của $CP$. Chứng minh rằng:*

1) $S_{ABQ} = S_{ADQ}$;
2) $DN$ vuông góc với $CP$.

**Lời giải.** *(Theo bạn Trần Đại Dương, 9A, THCS Diễn Hùng, Diễn Châu, Nghệ An).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/388/figures/10-hinh-t5.svg' | relative_url }}" alt="Hình minh họa Bài T5/384 — Tứ giác điều hòa ABCD nội tiếp (O)">
  <figcaption>Hình minh họa Bài T5/384</figcaption>
</figure>

1) Vì $M$ là trung điểm của $BD$ nên $S_{ABQ} = S_{ABM} + S_{MBQ} = S_{ADM} + S_{MDQ} = S_{ADQ}$.
2) Ta chứng minh tam giác $DCP$ cân tại $D$. Vì $AK, CK$ là phân giác của góc $BAD$ và $BCD$ nên $\dfrac{BA}{DA} = \dfrac{BC}{DC}\left(= \dfrac{BK}{DK}\right)$, do đó $AB \cdot CD = BC \cdot DA$. $(1)$ Áp dụng định lí Ptolemy cho tứ giác nội tiếp $ABCD$ ta được $BD \cdot AC = BC \cdot DA + AB \cdot CD$. $(2)$ Từ $(1)$ và $(2)$ suy ra $2BM \cdot AC = 2AB \cdot CD \Rightarrow \dfrac{AB}{BM} = \dfrac{AC}{CD}$.

Kết hợp với $\widehat{ABM} = \widehat{ACD}$, ta có $\triangle ABM \sim \triangle ACD$ (c.g.c) $\Rightarrow \widehat{AMB} = \widehat{ADC}$. $(3)$ Tương tự $\triangle CBM \sim \triangle CAD \Rightarrow \widehat{CMB} = \widehat{CDA}$. $(4)$ Từ $(3)$ chú ý rằng $CP \parallel AD$, ta có $\widehat{PCD} = \widehat{CDA} = \widehat{AMB} = \widehat{PMD}$, do đó tứ giác $CMDP$ nội tiếp $\Rightarrow \widehat{CPD} = \widehat{CMB} \Rightarrow \widehat{CPD} = \widehat{CDA}$ (do $(4)$) $\Rightarrow \widehat{CPD} = \widehat{DCP}$. Vậy tam giác $CPD$ cân tại $D$ có $N$ là trung điểm của $CP$ nên $DN \perp CP$. $\square$

*Nhận xét (Phan Thị Minh Nguyệt):* Bạn Cao Thanh Hà (Kon Tum) đã phát hiện ra $ABCD$ là tứ giác điều hòa và trình bày lời giải theo hướng này rất hay. Nhiều bạn có lời giải tốt đến từ Vĩnh Phúc, Bắc Ninh, Hà Nội, Nghệ An, Hà Tĩnh, Quảng Ngãi.

---

### ★ Bài T6/384

*Với mỗi số tự nhiên $n$, gọi $p(n)$ là ước số lẻ lớn nhất của $n$. Hãy tính tổng $\sum_{n=2006}^{4012} p(n)$.*

**Lời giải.** *(Theo bạn Phan Quốc Khánh, 11A1, THPT chuyên Vĩnh Phúc).*

Từ định nghĩa, dễ thấy $p(2n) = p(n)$, $p(2n + 1) = 2n + 1$. Đặt $S_k = \sum_{n=k}^{2k} p(n)$, ta có

$$S_k = S_{k-1} - p(k - 1) + p(2k - 1) + p(2k) = S_{k-1} - p(k - 1) + 2k - 1 + p(k).$$

Vậy $S_k - p(k) = S_{k-1} - p(k - 1) + 2k - 1$. Đặt $u_k = S_k - p(k)$. Khi đó $u_k = u_{k-1} + 2k - 1$. Suy ra

$$u_k = u_1 + (3 + 5 + 7 + \dots + 2k - 1) = 1 + 3 + 5 + \dots + 2k - 1 = k^2.$$

Vậy $S_k = p(k) + k^2$. Do đó

$$\sum_{n=2006}^{4012} p(n) = S_{2006} = 2006^2 + p(2006) = 2006^2 + 1003 = 4025039. \quad \square$$

*Nhận xét (Đặng Hùng Thắng):* Cách giải trên của bạn Khánh là ngắn gọn nhất. Nhiều bạn giải tốt đến từ Phú Thọ, Vĩnh Phúc, Bắc Giang, Hà Nội, Quảng Ninh, Thanh Hóa, Nghệ An, TP. Hồ Chí Minh.

---

### ★ Bài T7/384

*Giải phương trình $\sqrt{3x - 2} = -4x^2 + 21x - 22$.*

**Lời giải.** ĐK $x \ge \dfrac{2}{3}$. Phương trình đã cho tương đương với

$$(3x - 2) - \sqrt{3x - 2} + \frac{1}{4} = 4x^2 - 18x + \frac{81}{4} \iff \left(\sqrt{3x - 2} - \frac{1}{2}\right)^2 = \left(2x - \frac{9}{2}\right)^2$$

$$\iff \left[\begin{array}{l} \sqrt{3x - 2} = 2x - 4 \qquad (1) \\ \sqrt{3x - 2} = 5 - 2x. \qquad (2) \end{array}\right.$$

- PT $(1) \iff \begin{cases} 3x - 2 = (2x - 4)^2 \\ x \ge 2 \end{cases} \iff \begin{cases} 4x^2 - 19x + 18 = 0 \\ x \ge 2 \end{cases} \iff x = \dfrac{19 + \sqrt{73}}{8}$.
- PT $(2) \iff \begin{cases} 3x - 2 = (5 - 2x)^2 \\ \dfrac{2}{3} \le x \le \dfrac{5}{2} \end{cases} \iff \begin{cases} 4x^2 - 23x + 27 = 0 \\ \dfrac{2}{3} \le x \le \dfrac{5}{2} \end{cases} \iff x = \dfrac{23 - \sqrt{97}}{8}$.

*Đáp số:* Tập nghiệm của phương trình là $\left\{\dfrac{19 + \sqrt{73}}{8}; \; \dfrac{23 - \sqrt{97}}{8}\right\}$. $\square$

*Nhận xét (Nguyễn Thanh Hồng):* Dạng tổng quát của PT trên là $\sqrt{ax + b} = c(mx + n)^2 + dx + e$. Rất nhiều bạn trên cả nước có lời giải tốt.

---

### ★ Bài T8/384

*Cho tam giác $ABC$ nội tiếp đường tròn $(O)$ với $AC < AB$. Tiếp tuyến với đường tròn $(O)$ tại $B, C$ cắt nhau tại $T$. Đường thẳng qua $A$ và vuông góc với $AT$ cắt $BC$ tại $S$. Trên đường thẳng $ST$ lấy các điểm $B_1, C_1$ sao cho $TB_1 = TC_1 = TB$, $C_1$ nằm giữa $S$ và $T$. Chứng minh rằng hai tam giác $ABC$ và $AB_1C_1$ đồng dạng với nhau.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/388/figures/10-hinh-t8.svg' | relative_url }}" alt="Hình minh họa Bài T8/384 — Hai tam giác ABC và AB1C1 đồng dạng">
  <figcaption>Hình minh họa Bài T8/384</figcaption>
</figure>

Ta thấy do $\widehat{CBT} = \widehat{CAB}$ nên $\widehat{TBA} = \widehat{CBT} + \widehat{ABC} = \widehat{CAB} + \widehat{ABC} = 180^\circ - \widehat{BCA}$. Nhận xét rằng, nếu gọi $M$ là giao điểm của $OT$ và $BC$ thì $\widehat{BAT} = \widehat{CAM}$ (tính chất tứ giác điều hòa). Từ đây, áp dụng định lí sin cho các tam giác $BAT$ và $CAM$ ta được

$$\frac{TB}{TA} = \frac{\sin\widehat{BAT}}{\sin\widehat{TBA}} = \frac{\sin\widehat{CAM}}{\sin\widehat{BCA}} = \frac{MC}{MA}. \qquad (1)$$

Để ý rằng $TB = TC_1$ nên từ $(1)$ có $\dfrac{TC_1}{TA} = \dfrac{MC}{MA}$. $(2)$ Mặt khác vì $\widehat{TMS} = \widehat{TAS} = 90^\circ$ nên bốn điểm $T, M, A, S$ cùng nằm trên một đường tròn, suy ra $\widehat{AMC} = \widehat{ATC_1}$. $(3)$ Từ $(2)$ và $(3)$ ta thấy $\triangle MAC \sim \triangle TAC_1$. Từ đó $\dfrac{BC}{B_1 C_1} = \dfrac{MC}{TC_1} = \dfrac{AC}{AC_1}$, kết hợp với $\widehat{ACB} = \widehat{AC_1 B_1}$, ta được $\triangle ABC \sim \triangle AB_1 C_1$ (đpcm). $\square$

*Nhận xét (Hồ Quang Vinh):* Mấu chốt của lời giải là kết quả $\widehat{BAT} = \widehat{CAM}$ (tính chất tứ giác điều hòa $ABDC$). Nhiều bạn giải tốt đến từ Hà Nội, Phú Thọ, Vĩnh Phúc, Bắc Ninh, Quảng Ninh, Nam Định, Thái Bình, Thanh Hóa, Nghệ An, Thừa Thiên – Huế, Quảng Nam, Phú Yên, Đà Nẵng, Bến Tre, Tiền Giang.

---

### ★ Bài L1/384

*Cho mạch điện như hình vẽ với $E_1 = 6\text{V}, E_2 = 3\text{V}, r_2 = 2\Omega$. Điều chỉnh biến trở $R$ để công suất tiêu thụ trên $R$ đạt giá trị cực đại bằng $\dfrac{27}{8}\text{W}$. Tìm $R$ và $r_1$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/388/figures/10-hinh-l1.svg' | relative_url }}" alt="Hình minh họa Bài L1/384 — Mạch điện hai nguồn mắc song song và biến trở R">
  <figcaption>Hình minh họa Bài L1/384</figcaption>
</figure>

**Lời giải.** Ta giải bằng phương pháp nguồn tương đương $(E, r)$. Đặt $r_1 = x$. Khi mạch ngoài hở, cường độ dòng điện qua các nguồn là $I = \dfrac{E_1 + E_2}{r_1 + r_2} = \dfrac{9}{x + 2}$. Hiệu điện thế giữa hai điểm $A$ và $B$:

$$E = U_{AB} = I r_2 - E_2 = \frac{18}{x + 2} - 3 = \frac{12 - 3x}{x + 2}.$$

Điện trở trong của nguồn tương đương: $r = \dfrac{r_1 r_2}{r_1 + r_2} = \dfrac{2x}{x + 2}$. Công suất mạch ngoài:

$$P = I^2 R = \frac{E^2 R}{(r + R)^2} \le \frac{E^2}{4r} = \frac{(12 - 3x)^2}{8x(x + 2)}.$$

Từ $P_{\max} = \dfrac{(12 - 3x)^2}{8x(x + 2)} = \dfrac{27}{8}$ suy ra $x^2 - 8x + 16 = 3x^2 + 6x \iff x^2 + 7x - 8 = 0 \iff x = 1$ (nhận) hoặc $x = -8$ (loại). Khi đó $R = r = \dfrac{2x}{x + 2} = \dfrac{2}{3}\Omega$. Vậy $R = \dfrac{2}{3}\Omega$ và $r_1 = 1\Omega$. $\square$

*Nhận xét (Nguyễn Xuân Quang):* Các bạn có lời giải đúng đến từ Nam Định, Thái Bình, Thanh Hóa, Nghệ An, Quảng Ngãi, Bến Tre.

---

### ★ Bài L2/384

*Đặt một vật sáng $AB$ song song với mặt phẳng của màn ảnh $MN$. Giữa vật sáng $AB$ và màn ảnh $MN$ đặt một thấu kính hội tụ có tiêu cự $f = \dfrac{3}{4}\text{m}$, sao cho trục chính của thấu kính vuông góc với $AB$ và màn ảnh $MN$. Khoảng cách giữa $AB$ và màn ảnh $MN$ là $2\text{m}$.*

1) *Xác định các vị trí của thấu kính để có ảnh rõ nét của $AB$ trên màn ảnh $MN$ và hệ số phóng đại ảnh.*
2) *Phải dùng thấu kính có tiêu cự bằng bao nhiêu để chỉ có một vị trí của thấu kính cho ảnh rõ nét trên màn ảnh $MN$?*
3) *Người ta thay màn ảnh $MN$ bằng một gương phẳng $G$, hướng mặt phản xạ ánh sáng về thấu kính. Điều chỉnh thấu kính để cho mặt phẳng chứa $AB$ trùng với tiêu diện thấu kính. Hãy vẽ và xác định vị trí ảnh của $AB$ cho bởi hệ thống thấu kính và gương phẳng.*

**Lời giải.**

1) Từ $d + d' = 2$ $(1)$ và $d' = \dfrac{df}{d - f}$ $(2)$ suy ra $d^2 - 2d + 2f = 0$. $(3)$ Khi $f = \dfrac{3}{4}\text{m}$, $(3)$ trở thành $2d^2 - 4d + 3 = 0$ có $\Delta' = 4 - 6 < 0$ nên vô nghiệm; nghĩa là không có vị trí nào của thấu kính có tiêu cự $f = \dfrac{3}{4}\text{m}$ cho ảnh rõ nét trên màn.
2) Để chỉ có một vị trí cho ảnh rõ nét trên màn thì PT $(3)$ phải có nghiệm kép: $\Delta' = 1 - 2f = 0 \Rightarrow f = 0{,}5\text{m}$.
3) Vật $AB$ ở tiêu diện thì các tia sáng sau khi qua thấu kính sẽ song song với nhau. Các tia sáng gặp gương phẳng $G$ sẽ phản xạ thành chùm tia sáng song song. Các tia phản xạ song song này khi qua thấu kính sẽ hội tụ trên tiêu diện. Như vậy, ảnh $A'B'$ là ảnh thật, ngược chiều và bằng vật (xem hình vẽ).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/388/figures/10-hinh-l2.svg' | relative_url }}" alt="Hình minh họa Bài L2/384 — Đường truyền tia sáng qua thấu kính hội tụ và gương phẳng G">
  <figcaption>Hình minh họa Bài L2/384</figcaption>
</figure>

*Nhận xét (Nguyễn Văn Thuận):* Các bạn có lời giải tốt đến từ Thái Bình, Quảng Ngãi, Vĩnh Phúc, Hà Tĩnh, Nghệ An, Bến Tre, Thanh Hóa.
