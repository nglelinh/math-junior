---
layout: thtt_article
title: "Giải bài kì trước (Các bài của số 314)"
slug: "11-giai-bai-ky-truoc-314"
section: "Giải bài kì trước"
author: "Ban Biên tập THTT"
issue: 318
month: "12"
year: 2003
magazine_pages: "12–20"
pages: "12–20"
lang: vi
permalink: /thtt/318/11-giai-bai-ky-truoc-314/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/318/photos/banner-giai-bai-ky-truoc.webp' | relative_url }}" alt="Chuyên mục Giải bài kì trước">
</figure>

### Bài T1/314. (Lớp 6)

*Tính $\dfrac{A}{B}$ biết*
$$A = \frac{1}{2 \cdot 32} + \frac{1}{3 \cdot 33} + \dots + \frac{1}{n(n+30)} + \dots + \frac{1}{1973 \cdot 2003},$$
$$B = \frac{1}{2 \cdot 1974} + \frac{1}{3 \cdot 1975} + \dots + \frac{1}{n(n+1972)} + \dots + \frac{1}{31 \cdot 2003}.$$

**Lời giải.** Với các số nguyên dương $n, k$ ta có
$$\frac{1}{n} - \frac{1}{n+k} = \frac{n+k}{n(n+k)} - \frac{n}{n(n+k)} = \frac{k}{n(n+k)} \qquad (1)$$
Áp dụng $(1)$ với $k = 30$ ta tính được
$$\begin{aligned}
30A &= \frac{30}{2(2+30)} + \frac{30}{3(3+30)} + \dots + \frac{30}{1973(1973+30)} \\
&= \left(\frac{1}{2} - \frac{1}{32}\right) + \left(\frac{1}{3} - \frac{1}{33}\right) + \dots + \left(\frac{1}{1973} - \frac{1}{2003}\right) \\
&= \left(\frac{1}{2} + \frac{1}{3} + \dots + \frac{1}{31}\right) - \left(\frac{1}{1974} + \frac{1}{1975} + \dots + \frac{1}{2003}\right) \qquad (2)
\end{aligned}$$
Áp dụng $(1)$ với $k = 1972$ ta tính được
$$\begin{aligned}
1972B &= \frac{1972}{2(2+1972)} + \frac{1972}{3(3+1972)} + \dots + \frac{1972}{31(31+1972)} \\
&= \left(\frac{1}{2} - \frac{1}{1974}\right) + \left(\frac{1}{3} - \frac{1}{1975}\right) + \dots + \left(\frac{1}{31} - \frac{1}{2003}\right) \\
&= \left(\frac{1}{2} + \frac{1}{3} + \dots + \frac{1}{31}\right) - \left(\frac{1}{1974} + \frac{1}{1975} + \dots + \frac{1}{2003}\right) \qquad (3)
\end{aligned}$$
Từ $(2)$ và $(3)$ có $30A = 1972B$ hay $\dfrac{A}{B} = \dfrac{1972}{30} = \dfrac{986}{15}$.

**Nhận xét.** Các bạn đều biết sử dụng hệ thức $(1)$ để giải bài này. Một số bạn đã khái quát hóa bài toán trên khi đặt $a = 2, b = 30, c = 1972, a + b + c - 1 = 2003$. *(Tòa soạn tuyên dương đông đảo bạn đọc có lời giải đúng, trình bày tốt từ Thái Nguyên, Phú Thọ, Vĩnh Phúc, Hòa Bình, Hà Tây, Hà Nội, Bắc Giang, Hưng Yên, Hải Dương, Hải Phòng, Nam Định, Thái Bình, Thanh Hóa, Nghệ An, Hà Tĩnh, Thừa Thiên – Huế, Quảng Nam, Quảng Ngãi, Gia Lai, Đak Lak, Bình Định, Khánh Hòa, TP. Hồ Chí Minh.)*

*VÂN KHANH*

---

### Bài T2/314. (Lớp 7)

*Tìm giá trị của biểu thức $S = x^4 + y^4 + z^4$ biết $x + y + z = 0$ và $x^2 + y^2 + z^2 = 1$.*

**Lời giải.** Từ giả thiết $x + y + z = 0$, suy ra $(x + y + z)^2 = 0 \Leftrightarrow x^2 + y^2 + z^2 + 2(xy + yz + zx) = 0$, mà $x^2 + y^2 + z^2 = 1$ $(1)$ nên $xy + yz + zx = -\dfrac{1}{2}$.

Bình phương hai vế của đẳng thức này ta được:
$$x^2 y^2 + y^2 z^2 + z^2 x^2 + 2xyz(x + y + z) = \frac{1}{4} \Rightarrow x^2 y^2 + y^2 z^2 + z^2 x^2 = \frac{1}{4} \qquad (2)$$
Từ đó
$$S = x^4 + y^4 + z^4 = (x^2 + y^2 + z^2)^2 - 2(x^2 y^2 + y^2 z^2 + z^2 x^2) = 1 - \frac{1}{2} = \frac{1}{2} \quad (\text{theo } (1) \text{ và } (2)).$$
Tóm lại $S = \dfrac{1}{2}$.

**Nhận xét.** Các bạn có nhiều cách giải đồng thời có lời giải gọn hơn cả được tuyên dương từ Vĩnh Phúc, Hà Nội, Hải Phòng, Hà Tây, Thái Bình, Thanh Hóa, Nghệ An, Hà Tĩnh, Thừa Thiên – Huế, Quảng Ngãi, Bình Định, Khánh Hòa, Đắc Lắc.

*NGUYỄN PHÚC*

---

### Bài T3/314

*Chứng minh rằng với số nguyên bất kì $n > 1$ luôn có*
$$\frac{1}{3\sqrt{2}} + \frac{1}{4\sqrt{3}} + \dots + \frac{1}{(n+1)\sqrt{n}} < \sqrt{2}.$$

**Lời giải.** *(Của bạn Dương Bảo Nhân, 9, THCS Đại Hòa, Quảng Trị).*

Với $k \in \mathbb{Z}$, $k \ge 2$, ta có:
$$\begin{aligned}
\frac{1}{(k+1)\sqrt{k}} &= \sqrt{k}\left(\frac{1}{k} - \frac{1}{k+1}\right) \\
&= \sqrt{k}\left(\frac{1}{\sqrt{k}} + \frac{1}{\sqrt{k+1}}\right)\left(\frac{1}{\sqrt{k}} - \frac{1}{\sqrt{k+1}}\right) \\
&= \left(1 + \sqrt{\frac{k}{k+1}}\right)\left(\frac{1}{\sqrt{k}} - \frac{1}{\sqrt{k+1}}\right) < 2\left(\frac{1}{\sqrt{k}} - \frac{1}{\sqrt{k+1}}\right).
\end{aligned}$$
Do đó:
$$\begin{aligned}
\frac{1}{3\sqrt{2}} + \frac{1}{4\sqrt{3}} + \dots + \frac{1}{(n+1)\sqrt{n}} &< 2\left(\frac{1}{\sqrt{2}} - \frac{1}{\sqrt{3}} + \frac{1}{\sqrt{3}} - \frac{1}{\sqrt{4}} + \dots + \frac{1}{\sqrt{n}} - \frac{1}{\sqrt{n+1}}\right) \\
&= 2\left(\frac{1}{\sqrt{2}} - \frac{1}{\sqrt{n+1}}\right) < \sqrt{2} \quad (\text{đpcm}).
\end{aligned}$$

**Nhận xét.**
1) Cũng với cách giải trên bạn Nhân đã đề xuất và giải đúng bài toán khái quát hóa sau: *Cho trước số nguyên $p \ge 2$, khi đó với mỗi số nguyên dương bất kì $n \ge p$ ta có bất đẳng thức:*
$$\sum_{k=p}^{n} \frac{1}{(k+1)\sqrt[p]{k}} < \sqrt[p]{p^{p-1}}.$$
2) Đây là một bài toán thuộc dạng cơ bản, do đó có rất đông các bạn tham gia giải. *(Tòa soạn tuyên dương các bạn có lời giải gọn nhất từ Hà Nội, Hải Phòng, Bắc Giang, Vĩnh Phúc, Phú Thọ, Bắc Ninh, Hòa Bình, Hà Tây, Hà Nam, Thái Bình, Thanh Hóa, Nghệ An, Hà Tĩnh, Phú Yên, Quảng Ngãi, Bình Định, Bình Thuận, Ninh Thuận.)*

*HỒ QUANG VINH*

---

### Bài T4/314

*Giải phương trình*
$$x^2 - 2x + 3 = \sqrt{2x^2 - x} + \sqrt{1 + 3x - 3x^2} \qquad (1)$$

**Lời giải.** Để PT $(1)$ có nghĩa, ta phải có:
$$\begin{cases} 2x^2 - x \ge 0 \\ 1 + 3x - 3x^2 \ge 0 \end{cases} \qquad (2)$$
Vế trái của PT $(1)$ là $x^2 - 2x + 3 = (x - 1)^2 + 2 \ge 2$, $\forall x \in \mathbb{R}$. Đẳng thức xảy ra khi $x = 1$ $(3)$. Theo BĐT Bu-nhi-a-cốp-xki với mọi $x$ thỏa mãn $(2)$ thì vế phải của PT $(1)$ thỏa mãn BĐT sau:
$$\sqrt{2x^2 - x} + \sqrt{1 + 3x - 3x^2} \le \sqrt{(1^2 + 1^2)(2x^2 - x + 1 + 3x - 3x^2)} = \sqrt{2 + 4x - 2x^2} = \sqrt{4 - 2(x-1)^2} \le 2 \qquad (4)$$
Đẳng thức ở $(4)$ xảy ra chỉ khi
$$2x^2 - x = 1 + 3x - 3x^2 \qquad (5)$$
Để đẳng thức xảy ra ở $(1)$ thì cả vế trái và vế phải của PT $(1)$ đều phải bằng $2$, nên phải có $x = 1$ theo $(3)$. Thử lại thấy $x = 1$ thỏa mãn $(5)$ và PT $(1)$. Vậy PT $(1)$ có một nghiệm duy nhất $x = 1$.

**Nhận xét.** Khá đông bạn giải bài toán này và hầu hết đều tìm đúng nghiệm $x = 1$. Tuy vẫn có bạn kết luận sai là phương trình vô nghiệm hoặc là có vô số nghiệm. Một số bạn không đặt điều kiện để căn thức không âm, mặc dù ta không cần phải giải chúng trong trường hợp bài toán này. Việc thử lại nghiệm là cần thiết, vì phương pháp giải của chúng ta không dùng biến đổi tương đương. *(Tòa soạn tuyên dương các bạn có lời giải chính xác, đầy đủ và ngắn gọn từ Nghệ An, Thanh Hóa, Vĩnh Phúc, Hải Dương, Khánh Hòa, Đắc Lắc, Gia Lai, Quảng Trị.)*

*VŨ ĐÌNH HÒA*

---

### Bài T5/314

*Tìm giá trị nhỏ nhất của biểu thức $\dfrac{a}{1 + b - a} + \dfrac{b}{1 + c - b} + \dfrac{c}{1 + a - c}$, trong đó $a, b, c$ là các số dương thỏa mãn $a + b + c = 1$.*

**Lời giải.** Đặt
$$A = \frac{a}{1 + b - a} + \frac{b}{1 + c - b} + \frac{c}{1 + a - c} = \frac{a}{2b + c} + \frac{b}{2c + a} + \frac{c}{2a + b}.$$
Áp dụng BĐT Bu-nhi-a-cốp-xki, ta có:
$$\left(\frac{a}{2b + c} + \frac{b}{2c + a} + \frac{c}{2a + b}\right)\bigl[a(2b + c) + b(2c + a) + c(2a + b)\bigr] \ge (a + b + c)^2$$
$$\Leftrightarrow A \ge \frac{(a + b + c)^2}{3(ab + bc + ca)} \ge \frac{3(ab + bc + ca)}{3(ab + bc + ca)} = 1.$$
$$A = 1 \Leftrightarrow \begin{cases} 2b + c = 2c + a = 2a + b \\ a = b = c \\ a + b + c = 1 \end{cases} \Leftrightarrow a = b = c = \frac{1}{3}.$$
Vậy $\min A = 1$ khi $a = b = c = \dfrac{1}{3}$.

**Nhận xét.**
1) Đây là bài toán dễ, có nhiều bạn tham gia giải. Hầu hết các bạn đều giải đúng với những cách giải khác nhau: Sử dụng BĐT Bu-nhi-a-cốp-xki hay BĐT Cô-si,... Một số bạn đã giải bài toán tổng quát hơn:

*Bài toán:* Tìm giá trị nhỏ nhất của biểu thức
$$\frac{a_1}{k + a_2 - a_1} + \frac{a_2}{k + a_3 - a_2} + \dots + \frac{a_n}{k + a_1 - a_n}$$
trong đó $a_1, a_2, \dots, a_n$ là các số dương thỏa mãn $a_1 + a_2 + \dots + a_n = k$.

2) *(Tòa soạn tuyên dương các bạn có lời giải tốt từ Hải Dương, Hà Nội, Nam Định, Phú Thọ, Vĩnh Phúc, Nghệ An, Thanh Hóa, Hà Tĩnh, Thừa Thiên – Huế, TP. Hồ Chí Minh.)*

*TRẦN HỮU NAM*

---

### Bài T6/314

*Đường tròn tâm $I$ bán kính $r$ nội tiếp tam giác $ABC$. Một tiếp tuyến của đường tròn tâm $I$ cắt đường tròn ngoại tiếp $\triangle ABC$ tại $M$ và $N$. Chứng minh rằng $MN > 2r$.*

**Lời giải.** *(Của bạn Nguyễn Phi Yến, 8A, THCS Ngô Sĩ Liên, Bắc Giang).*

Gọi $(O, R)$ là đường tròn ngoại tiếp $\triangle ABC$, đặt $OI = d$. Theo hệ thức Ơ-le ta có $d^2 = R^2 - 2Rr$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/318/figures/giai-t6-314.svg' | relative_url }}" alt="Hình vẽ giải Bài T6/314 — Đường tròn ngoại tiếp (O) và đường tròn nội tiếp (I) tam giác ABC">
  <figcaption>Hình vẽ Bài T6/314</figcaption>
</figure>

Hạ $OH \perp MN$, $IK \perp MN$ ($H, K \in MN$) ta có $H$ là trung điểm của $MN$ và $IK = r$. Do đó
$$MN^2 = 4MH^2 = 4(OM^2 - OH^2) = 4(R^2 - OH^2)$$
mà $OH \le OK \le OI + IK = d + r$ nên
$$MN^2 \ge 4\bigl[R^2 - (d + r)^2\bigr] = 4\bigl[R^2 - (R^2 - 2Rr) - 2dr - r^2\bigr] = 4r(2R - 2d - r).$$
Vì $(O, R)$ chứa $(I, r)$ nên $OI < R - r$ hay $R - d > r \Rightarrow 2R - 2d > 2r$, do đó $MN^2 > 4r^2$. Vậy $MN > 2r$.

**Nhận xét.** Bài này có ít bạn tham gia giải, tất cả đều sử dụng hệ thức Ơ-le. *(Các bạn có lời giải tốt: Phạm Huy, Nguyễn Hoài Nam – Vĩnh Phúc; Phạm Trường Xuân, Hà Hữu Cao Trình, Lại Nguyên Thanh, Nguyễn Tiến Dũng – Hải Dương; Nguyễn Thị Hoài An – Nghệ An; Dương Bảo Nhân – Quảng Trị.)*

*NGUYỄN XUÂN BÌNH*

---

### Bài T7/314

*Cho hình thoi $ABCD$ có $\widehat{BAD} = 60^\circ$. Lấy điểm $P$ trên đường thẳng $AB$ ($P$ khác $A, B$). Các đường thẳng $CP$ và $DA$ cắt nhau tại $E$. Các đường thẳng $DP$ và $BE$ cắt nhau tại $M$. Tìm quỹ tích những điểm $M$ khi $P$ di chuyển trên đường thẳng $AB$.*

**Lời giải.** Xét khi $M$ thuộc cung $BD$ chứa $A$ (Trường hợp $M$ thuộc cung $BD$ không chứa $A$ chứng minh tương tự chỉ khác $\widehat{MBA} + \widehat{MDA} = 180^\circ$).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/318/figures/giai-t7-314.svg' | relative_url }}" alt="Hình vẽ giải Bài T7/314 — Hình thoi ABCD và đường tròn ngoại tiếp tam giác ABD">
  <figcaption>Hình vẽ Bài T7/314</figcaption>
</figure>

**Phần thuận.** Gọi $F$ là giao điểm của $DM$ và $BC$. Vì $BC \parallel AD$ nên
$$\frac{AB}{AE} = \frac{BC}{AE} = \frac{PB}{PA} = \frac{BF}{AD} = \frac{BF}{BD}.$$
Mặt khác $\widehat{FBD} = \widehat{BAE} = 120^\circ$.

Do vậy $\triangle FBD \sim \triangle BAE$. Suy ra $\widehat{EBA} = \widehat{DFB} \Leftrightarrow \widehat{MBA} = \widehat{MDA}$. Như vậy $4$ điểm $M, A, B, D$ đồng viên. Vậy $M$ thuộc đường tròn ngoại tiếp $\triangle ABD$.

**Phần đảo.** Lấy điểm $M$ bất kì thuộc đường tròn ngoại tiếp $\triangle ABD$ ($M \ne A, B$ và $D$). Các đường thẳng $BM$ và $AD$ cắt nhau tại $E$, các đường thẳng $CE$ và $AB$ cắt nhau tại $P$. Ta sẽ chứng minh $M, P, D$ thẳng hàng. Gọi $K$ là giao của $EB$ và $DC$. Ta có $\dfrac{AB}{DK} = \dfrac{EA}{ED} = \dfrac{AP}{CD}$. Do đó $\dfrac{AP}{AD} = \dfrac{BD}{DK}$. Mà $\widehat{PAD} = \widehat{BDK}$. Nên $\triangle APD \sim \triangle DBK$. Do đó $\widehat{ADP} = \widehat{DKB}$. Mà $\widehat{DKB} = \widehat{ABE}$. Suy ra $\widehat{ADP} = \widehat{ABM}$ $(1)$.

Mặt khác $\widehat{ABM} = \widehat{ADM}$ $(2)$ (Vì $M, A, B, D$ đồng viên). Từ $(1)$ và $(2)$ ta có $M, P, D$ thẳng hàng.

**Kết luận:** Khi $P$ di chuyển trên đường thẳng $AB$ thì quỹ tích $M$ là đường tròn ngoại tiếp $\triangle ABD$ trừ $3$ điểm $A, B, D$.

**Nhận xét.**
1. Nếu $P \equiv A$ thì $M \equiv A$ và $P \equiv B$ thì $M \equiv B$. Tuy nhiên đề bài đã hạn chế chỉ xét $P \ne A, P \ne B$.
2. Một bạn hiểu nhầm đề bài là $P$ không thuộc đoạn $AB$.
3. *(Các bạn giải tốt bài này: Đỗ Hoàng Tùng – Vĩnh Phúc; Hà Hữu Cao Trình – Hải Dương; Trần Ngọc Tân, Phan Thị Thanh Thủy – Nam Định; Nguyễn Lưu Bách – Thanh Hóa; Đỗ Phú Thịnh – Khánh Hòa.)*

*VŨ KIM THỦY*

---

### Bài T8/314

*Cho số nguyên $k \ge 2$. Chứng minh rằng $(k^{2003})!$ chia hết cho*
$$(k!)(1 + k + k^2 + \dots + k^{2002})$$
*trong đó kí hiệu $n! = 1 \cdot 2 \cdot 3 \cdots n$.*

**Lời giải.** Ta giải bài toán tổng quát thay $2003$ bởi một số $n \ge 2$.

Ta có
$$(k^n)! = (k^n - 2)! (k^n - 1) k^n \;\vdots\; (k^n - 2)! (k^n - 1) \qquad (1)$$
Vì $k \ge 2, n \ge 2$ nên $k^n - 2 \ge k$.

Vậy $(k^n - 2)! (k^n - 1) \;\vdots\; k! (k^n - 1)$ $(2)$ mà $(k^n - 1) \;\vdots\; (1 + k + \dots + k^{n-1})$ $(3)$. Từ $(1)$, $(2)$, $(3)$ suy ra đpcm.

**Nhận xét.** Đây là một bài toán đơn giản như nhiều bạn đã bình luận. Có rất nhiều bạn tham gia giải tốt bài này *(từ Hải Dương, Vĩnh Phúc, Thanh Hóa, Lạng Sơn, TP. Huế, Quảng Bình, Nghệ An, Phú Thọ, Bắc Ninh, Hà Tây)*.

*ĐẶNG HÙNG THẮNG*

---

### Bài T9/314

*Tìm giá trị lớn nhất của biểu thức $x^3 + y^3 + (9 - x - y)^3$ trong đó cặp số nguyên dương $x, y$ thỏa mãn các điều kiện $y \le x \le 5$, $x + y \le 8$ và $y + \dfrac{x+1}{2} \ge 5$.*

**Lời giải.** Ta giải bài toán tổng quát sau:

Tìm giá trị lớn nhất của biểu thức:
$$P = x^3 + y^3 + (k - x - y)^3,$$
trong đó cặp số nguyên dương $x, y$ thỏa mãn điều kiện: $\dfrac{k - m}{2} \le y \le x \le m$, $x + y \le n$, $2y + x \ge k$, với $m, n, k$ là các số nguyên cho trước thỏa mãn: $m < n < k < 2m$ và $m + k < 2n$.

Xét hàm số $f(x) = x^3 + y^3 + (k - x - y)^3 = 3(k - y)x^2 - 3(k - y)^2 x + (k - y)^3 + y^3$ với $x \in \left[\dfrac{k - m}{2}, m\right]$.

Coi $y$ là tham số, ta có:
$$f'(x) = 6(k - y)x - 3(k - y)^2 = 3(k - y)(2x + y - k).$$
Từ giả thiết $x \ge y$ và $2y + x \ge k$ suy ra $2x + y \ge 2y + x \ge k$.

Hơn nữa, vì $y < k$ nên $f'(x) \ge 0$ và $f(x)$ đồng biến trên $\left[\dfrac{k - m}{2}, m\right]$. Do đó
$$f(x) \le f(m) = 3m^2(k - y) - 3(k - y)^2 m + (k - y)^3 + y^3 = 3(k - m)y^2 - 3(k - m)^2 y + m^3 + (k - m)^3 = g(y).$$
Bài toán đưa về tìm $\max g(y)$ với $\dfrac{k - m}{2} \le y \le m$ và $y \le n - m$, tức là $\dfrac{k - m}{2} \le y \le n - m$. Lại có
$$g'(y) = 6(k - m)y - 3(k - m)^2 = 3(k - m)\bigl[2y - (k - m)\bigr] \ge 0$$
nên $g(y)$ đồng biến trên $\left[\dfrac{k - m}{2}, n - m\right]$. Suy ra
$$g(y) \le g(n - m) = 3(k - m)(n - m)^2 - 3(k - m)^2(n - m) + m^3 + (k - m)^3 = m^3 + (n - m)^3 + (k - n)^3.$$
Vậy $P_{\max} = m^3 + (n - m)^3 + (k - n)^3$ khi và chỉ khi $x = m, y = n - m$.

Trở lại với bài toán ban đầu ứng với $m = 5, n = 8, k = 9$, ta thấy biểu thức đạt giá trị lớn nhất bằng $5^3 + 3^3 + 1^3 = 153 \Leftrightarrow x = 5, y = 3$.

**Nhận xét.**
1. Đa số các bạn đều làm theo cách hạn chế miền giá trị của $x, y$ rồi thay vào biểu thức, so sánh các giá trị thu được rồi lấy giá trị lớn nhất. Một số bạn dùng phương pháp hình học để tìm nghiệm.
2. Lời giải trên là của bạn *Phạm Xuân Khoa*, 11A1, THPT chuyên Phan Bội Châu, Vinh, Nghệ An. *(Tòa soạn tuyên dương nhiều bạn đọc có lời giải tốt từ Hà Nội, Hải Dương, Hải Phòng, Bình Định, Đồng Nai, Đà Nẵng, Phú Thọ, Nghệ An, Thanh Hóa, Vĩnh Phúc.)*

*NGUYỄN VĂN MẬU*

---

### Bài T10/314

*Các hàm số tuần hoàn $f(x) : \mathbb{R} \to \mathbb{R}$ và $g(x) : \mathbb{R} \to \mathbb{R}$ thỏa mãn $\displaystyle\lim_{x \to +\infty} (f(x) - g(x)) = 0$. Chứng minh rằng $f(x) = g(x)$ với mọi số thực $x$.*

**Lời giải.** Kí hiệu $T, S$ tương ứng là các chu kì nào đó của các hàm số $f(x), g(x)$. Chú ý với mọi $x \in \mathbb{R}$, $n \in \mathbb{N}^*$ ta có
$$\bigl(f(x + nT + nS) - g(x + nT + nS)\bigr) - \bigl(f(x + nS) - g(x + nS)\bigr) + \bigl(g(x + nT) - f(x + nT)\bigr) = g(x) - f(x).$$
Cố định $x \in \mathbb{R}$, cho số nguyên dương $n$ dần đến $+\infty$, từ giả thiết ta suy ra vế trái của đẳng thức trên dần tới $0$. Bởi vậy $f(x) = g(x)$ với mọi $x \in \mathbb{R}$.

**Nhận xét.** Đây là một tính chất hay của hàm số tuần hoàn. Trong số hơn 50 bạn gửi lời giải đến Tòa soạn có 4 bạn giải theo cách trên. Hầu hết các bạn còn lại chứng minh $T$ cũng là chu kì của hàm số $g(x)$ và do đó hàm số $f(x) - g(x)$ tuần hoàn chu kì $T$, từ đó suy ra $f(x) = g(x)$ ($\forall x \in \mathbb{R}$). Một số ít bạn giải sai do chưa nắm vững kiến thức của giải tích, chứng minh bài toán theo cách phức tạp (chứng minh $|f(x) - g(x)| < \varepsilon$ với mọi $\varepsilon > 0$). *(Các bạn có lời giải tốt: Lê Xuân Thắng – Bắc Ninh; Đỗ Hoàng Khiêm – Hà Nội; Trần Quốc Hoàn – Hải Dương; Trần Văn Thiện – Thanh Hóa; Lưu Viên Tứ – Nghệ An; ...)*

*NGUYỄN MINH ĐỨC*

---

### Bài T11/314

*Gọi $AD, BE, CF$ là các đường cao của tam giác nhọn $ABC$. Gọi $R$ và $r$ lần lượt là bán kính đường tròn ngoại tiếp tam giác $ABC$ và nội tiếp tam giác $DEF$. Chứng minh rằng:*
$$\sin^2 A + \sin^2 B + \sin^2 C = 2 + \frac{r}{R}.$$

**Lời giải.** *(Của bạn Lê Hùng Việt Bảo, 12A Toán, ĐHKH Tự nhiên, ĐHQG Hà Nội).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/318/figures/giai-t11-314.svg' | relative_url }}" alt="Hình vẽ giải Bài T11/314 — Tam giác nhọn ABC với các đường cao AD, BE, CF">
  <figcaption>Hình vẽ Bài T11/314</figcaption>
</figure>

Vì tam giác $ABC$ nhọn nên $D, E, F$ theo thứ tự thuộc các đoạn $BC, CA, AB$ và $\widehat{EDF} = 180^\circ - 2\widehat{A}$; $\widehat{FED} = 180^\circ - 2\widehat{B}$; $\widehat{DFE} = 180^\circ - 2\widehat{C}$, hơn thế, đường tròn ngoại tiếp tam giác $DEF$ chính là đường tròn Ơ-le của tam giác $ABC$ $(1)$.

Từ $(1)$ suy ra bán kính đường tròn ngoại tiếp tam giác $DEF$ bằng $R/2$ $(2)$.

Chú ý: Trong tam giác $ABC$ bất kì, với $R, r$ là bán kính đường tròn ngoại tiếp, nội tiếp, ta có:
$$\frac{r}{R} = 4\sin\frac{A}{2}\sin\frac{B}{2}\sin\frac{C}{2} \qquad (3)$$
$$2(1 + \cos A \cos B \cos C) = \sin^2 A + \sin^2 B + \sin^2 C \qquad (4)$$
Từ $(1)$, $(2)$ và $(3)$ ta có:
$$\frac{r}{R/2} = 4\sin\frac{180^\circ - 2A}{2}\sin\frac{180^\circ - 2B}{2}\sin\frac{180^\circ - 2C}{2}$$
$$\Rightarrow \frac{r}{R} = 2\cos A \cos B \cos C \Rightarrow 2 + \frac{r}{R} = 2(1 + \cos A \cos B \cos C)$$
$$\Rightarrow 2 + \frac{r}{R} = \sin^2 A + \sin^2 B + \sin^2 C \quad (\text{theo } (4)).$$

**Nhận xét.**
1) Bài toán này dễ, rất nhiều bạn tham gia giải và đều giải đúng, tuy nhiên, nhiều bạn giải quá dài.
2) *(Các bạn có lời giải tốt: Trần Trọng Quốc Trường – An Giang; Nguyễn Ngọc Anh – Hà Tây; Lưu Như Hòa – Hòa Bình; Bùi Ngọc Quỳnh – Bình Định; Phạm Thanh Huệ, Bùi Quỳnh Mai – Hải Phòng; Võ Thanh Hải, Phạm Hoài Nam – Đà Nẵng; Nguyễn Tuấn Dương – Thanh Hóa.)*

*NGUYỄN MINH HÀ*

---

### Bài T12/314

*Gọi $S_A, S_B, S_C, S_D$ lần lượt là diện tích các mặt đối diện với các đỉnh $A, B, C, D$ của tứ diện $ABCD$. Kí hiệu độ lớn các góc nhị diện cạnh $BC, DA; AC, BD; AB, CD$ theo thứ tự là $\alpha, \alpha'; \beta, \beta'; \gamma, \gamma'$. Chứng minh hệ thức:*
$$S_A^2 + S_B^2 + S_C^2 + S_D^2 = 2T \qquad (*)$$
*với $T = S_A \cdot S_D \cos\alpha + S_B \cdot S_D \cos\beta + S_C \cdot S_D \cos\gamma + S_B \cdot S_C \cos\alpha' + S_A \cdot S_C \cos\beta' + S_A \cdot S_B \cos\gamma'$.*

**Lời giải.**

**Cách 1.** *(Dựa theo Nguyễn Bá Thành, 11 Toán, THPT chuyên Nguyễn Trãi, Hải Dương và một số bạn khác).*

Trước hết ta chứng minh hệ thức sau đây, gọi là *định lí hình chiếu trong tứ diện* (tương tự định lí hình chiếu trong tam giác: $a = b\cos C + c\cos B, \dots$):
$$S_D = S_A \cos\alpha + S_B \cos\beta + S_C \cos\gamma \qquad (1)$$
và $3$ hệ thức nữa tương tự.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/318/figures/giai-t12-314-hinh-1.svg' | relative_url }}" alt="Hình 1 — Tứ diện ABCD với đường cao DD' hạ xuống mặt phẳng (ABC)">
  <figcaption>Hình 1</figcaption>
</figure>

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/318/figures/giai-t12-314-hinh-2.svg' | relative_url }}" alt="Hình 2 — 7 miền của mặt phẳng được chia bởi ba đường thẳng BC, CA, AB">
  <figcaption>Hình 2</figcaption>
</figure>

Thật vậy, gọi $D'$ là chân đường cao hạ từ $D$ xuống mặt đối diện $ABC$ (h. 1). Thế thì $D'$ có thể thuộc vào một trong $7$ miền của mặt phẳng được chia bởi ba đường thẳng $BC, CA$ và $AB$ không đồng quy (h. 2): Miền tam giác $[ABC]$ (kể cả biên), miền góc $\widehat{BAC}$ (không kể miền $[ABC]$ nhưng có biên) được gọi vắn tắt là *miền góc $\widehat{A}$ cụt*, miền góc đối đỉnh của góc $\widehat{BAC}$ được gọi là *miền $\check{A}$*. Bốn miền còn lại được gọi tương tự.

- Nếu $D' \in \text{miền } [ABC]$ thì ta có:
$$S_D = s(D'BC) + s(D'CA) + s(D'AB) \qquad (2)$$
trong đó $s(XYZ)$ kí hiệu diện tích $\triangle XYZ$. Trong trường hợp này thì cả ba nhị diện cạnh $BC, CA$ và $AB$ đều nhọn, và do đó từ $(2)$ ta thu ngay được $(1)$.
- Nếu $D' \in \text{miền góc } \widehat{A} \text{ cụt}$ thì $(2)$ đổi thành:
$$S_D = -s(D'BC) + s(D'CA) + s(D'AB) \qquad (3)$$
Trong trường hợp này thì trong $3$ nhị diện cạnh $BC, CA, AB$ của tứ diện có nhị diện cạnh $BC$ là tù, do đó $\cos\alpha = -\cos(\pi - \alpha) < 0$, đồng thời $s(D'BC) = S_A \cos(\pi - \alpha)$ nên $s(D'BC) = -S_A \cos\alpha$. Thay vào $(3)$ được hệ thức $(1)$.
- Nếu $D' \in \text{miền } \check{A}$ thì $(2)$ đổi thành:
$$S_D = s(D'BC) - s(D'CA) - s(D'AB) \qquad (4)$$
Trong trường hợp này thì trong $3$ nhị diện cạnh $BC, CA$ và $AB$ có $2$ nhị diện tù cạnh $CA, AB$, do đó $\cos\beta < 0, \cos\gamma < 0$. Thay vào $(4)$ ta cũng thu được hệ thức $(1)$.
- Nếu $D'$ rơi vào một trong $4$ miền còn lại thì lập luận tương tự, ta vẫn thu được hệ thức $(1)$. Vậy định lí hình chiếu đã được chứng minh.

Nhân hai vế của $(1)$ với $S_D$ được:
$$S_D^2 = S_D S_A \cos\alpha + S_D S_B \cos\beta + S_D S_C \cos\gamma.$$
Chứng minh tương tự, được ba hệ thức nữa:
$$\begin{aligned}
S_A^2 &= S_A S_B \cos\gamma' + S_A S_C \cos\beta' + S_A S_D \cos\alpha, \\
S_B^2 &= S_B S_C \cos\alpha' + S_B S_D \cos\beta + S_B S_A \cos\gamma', \\
S_C^2 &= S_C S_D \cos\gamma + S_C S_A \cos\beta' + S_C S_B \cos\alpha'.
\end{aligned}$$
Cuối cùng, cộng theo từng vế bốn đẳng thức vừa nêu trên ta thu được hệ thức $(*)$ cần tìm.

*Chú thích:* Nếu ta đưa vào khái niệm *diện tích đại số của tam giác định hướng* và kí hiệu $\overline{XYZ}$ là diện tích đại số của tam giác $XYZ$ thì $\overline{XYZ} = \pm s(XYZ)$, lấy dấu $+$ hay $-$ tùy theo tam giác $XYZ$ định hướng thuận hay nghịch, $\overline{XYZ} = 0$ khi và chỉ khi $X, Y, Z$ thẳng hàng. Nếu tam giác $ABC$ định hướng thuận (ngược chiều kim đồng hồ) như hình 2 thì $\overline{D'BC} = \pm s(D'BC)$, dấu $+$ hay $-$ tùy theo $D'$ cùng phía hay khác phía với $A$ đối với đường thẳng $BC$. Lập luận tương tự đối với $\overline{D'CA}$ và $\overline{D'AB}$. Cuối cùng, ta nghiệm thấy hệ thức sau đây là đúng dù cho $D'$ thuộc miền nào trong $7$ miền nói trên:
$$\overline{ABC} = \overline{D'BC} + \overline{D'CA} + \overline{D'AB} \quad \text{với mọi } D' \in \text{mp}(ABC) \qquad (5)$$
Hệ thức $(5)$ gọi là hệ thức Sa-lơ (Chasles) về diện tích đại số liên quan đến tam giác định hướng. Với hệ thức Sa-lơ $(5)$, thì ta thu được $(1)$ ngay tức khắc.

**Cách 2.** *(Dựa theo Lê Hải Dương, 11B, THPT Hải Lăng, Quảng Trị; Bùi Ngọc Quỳnh, 11A8, THPT An Nhơn 1, Bình Định và một số bạn khác).*

Để tiện trình bày ta thay đổi kí hiệu: gọi tên lại các đỉnh $A, B, C, D$ lần lượt là $A_1, A_2, A_3, A_4$; $S_i$ là diện tích mặt đối diện với đỉnh $A_i$, $\vec{n}_i$ là véctơ pháp tuyến đơn vị ngoài của mặt đối diện đỉnh $A_i$ (tức mặt có diện tích $S_i$). Để có được hình ảnh trực quan của $\vec{n}_i$, ta có thể chọn $\vec{n}_i$ như sau. Mặt cầu nội tiếp tứ diện $A_1 A_2 A_3 A_4$ tâm $I$ bán kính $r = 1$ (đv dài) tiếp xúc với mặt có diện tích $S_i$ ở $A'_i$. Thế thì $\overrightarrow{IA'_i} = \vec{n}_i$ ($i = 1, 2, 3, 4$). Theo định lí "con nhím" trong tứ diện, ta có hệ thức véctơ sau:
$$\sum_{i=1}^{4} S_i \overrightarrow{IA'_i} = \sum_{i=1}^{4} S_i \vec{n}_i = \vec{0} \qquad (6)$$
Từ $(6)$ ta được $\left(\sum_{i=1}^{4} S_i \vec{n}_i\right)^2 = 0$, hay viết cụ thể là:
$$\begin{aligned}
S_1^2 + S_2^2 + S_3^2 + S_4^2 &+ 2\bigl[S_1 S_2 \cos(\vec{n}_1, \vec{n}_2) + S_1 S_3 \cos(\vec{n}_1, \vec{n}_3) + S_1 S_4 \cos(\vec{n}_1, \vec{n}_4) \\
&+ S_2 S_3 \cos(\vec{n}_2, \vec{n}_3) + S_2 S_4 \cos(\vec{n}_2, \vec{n}_4) + S_3 S_4 \cos(\vec{n}_3, \vec{n}_4)\bigr] = 0 \qquad (7)
\end{aligned}$$
Nhưng $(\vec{n}_1, \vec{n}_2) = \pi - \gamma'$, $(\vec{n}_1, \vec{n}_3) = \pi - \beta'$, $(\vec{n}_1, \vec{n}_4) = \pi - \alpha$, $(\vec{n}_2, \vec{n}_3) = \pi - \alpha'$, $(\vec{n}_2, \vec{n}_4) = \pi - \beta$, và $(\vec{n}_3, \vec{n}_4) = \pi - \gamma$.

Sau cùng, thay vào $(7)$ và trở lại kí hiệu cũ ban đầu thì ta thu được hệ thức $(*)$ cần tìm.

**Nhận xét.**
1) Số các bạn tham gia giải bài này khá đông. Có thể chia ra ba nhóm lời giải: chứng minh hoặc sử dụng công thức hình chiếu $(1)$; sử dụng định lí "con nhím" theo hướng lời giải 2; hoặc sử dụng định lí cosin trong góc tam diện (nhưng tính toán quá dài dòng).
2) Tuy nhiên, công thức hình chiếu $(1)$ không đưa vào SGK, các bạn cần chứng minh cẩn thận cho đủ các trường hợp của $D'$.
3) *(Tòa soạn tuyên dương các bạn có lời giải tốt, gọn gàng và chặt chẽ từ Hà Nội, Bắc Giang, Vĩnh Phúc, Phú Thọ, Lạng Sơn, Hải Dương, Hưng Yên, Hải Phòng, Hòa Bình, Thanh Hóa, Nghệ An, Quảng Trị, Thừa Thiên – Huế, Đà Nẵng, Bình Định, TP. Hồ Chí Minh, Đồng Nai, Bạc Liêu.)*

*NGUYỄN ĐĂNG PHÁT*

---

### Bài L1/314

*Hình vẽ biểu thị sự phụ thuộc vào thời gian của vận tốc hai xe chuyển động trên cùng một đường thẳng và cùng vị trí ban đầu với $t_1, t_2$ là những thời điểm đã biết. Hỏi sau khoảng thời gian bao lâu tính từ khi $2$ xe bắt đầu chuyển động thì chúng gặp nhau?*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/318/figures/giai-l1-314.svg' | relative_url }}" alt="Đồ thị vận tốc – thời gian giải Bài L1/314">
  <figcaption>Đồ thị vận tốc – thời gian Bài L1/314</figcaption>
</figure>

**Lời giải.** Ta giải bài toán dựa theo ý nghĩa hình học của đồ thị vận tốc thời gian. Gọi $t_3$ là thời điểm hai xe gặp nhau (dĩ nhiên xe $1$ có đồ thị là đường $ACE$, còn xe $2$ là đường $ABCD$). Khi hai xe gặp nhau quãng đường đi được cũng bằng nhau. Vì vậy số đo diện tích hình $AEFO$ bằng số đo diện tích hình $ABCDFO$. Từ đồ thị suy ra số đo diện tích tam giác $ABC$ bằng số đo diện tích tam giác $CED$. Hay
$$\frac{t_2\bigl[(t_2 - t_1)\operatorname{tg}\alpha\bigr]}{2} = (t_3 - t_2)\frac{\bigl[(t_3 - t_2)\operatorname{tg}\alpha\bigr]}{2}$$
$$\Rightarrow t_2(t_2 - t_1) = (t_3 - t_2)^2.$$
Từ đó tìm được (vì $t_3 > t_2$):
$$t_3 = t_2 + \sqrt{t_2(t_2 - t_1)}.$$

**Nhận xét.** *(Tòa soạn tuyên dương các bạn có lời giải đầy đủ và gọn từ Hà Nội, Thừa Thiên – Huế, Vĩnh Long, TP. Hồ Chí Minh, Thanh Hóa, Đắk Lắk, Hải Phòng, Hà Tĩnh, Hà Tây, Hòa Bình, Hải Dương, Nam Định, Bắc Ninh, Vĩnh Phúc, Bắc Giang, Nghệ An, Phú Thọ, Đà Nẵng, Quảng Ngãi, Bình Định.)*

*MAI ANH*

---

### Bài L2/314

*Trong sơ đồ mạch điện ở hình bên, ampe kế $A_2$ chỉ $2\,\text{A}$, vôn kế $V$ chỉ $10\,\text{V}$. Các điện trở có giá trị là $1\,\Omega, 2\,\Omega, 3\,\Omega$ và $4\,\Omega$. Hỏi ampe kế $A_1$ chỉ bao nhiêu và vị trí của các điện trở như thế nào? Cho biết dụng cụ đo là lí tưởng.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/318/figures/giai-l2-314.svg' | relative_url }}" alt="Sơ đồ mạch điện cầu giải Bài L2/314">
  <figcaption>Sơ đồ mạch điện Bài L2/314</figcaption>
</figure>

**Lời giải.** Kí hiệu $R_1, R_2, R_3, R_4$ là các vị trí của các điện trở trong mạch. Ta có:
$$R_{AB} = \frac{R_1 R_2}{R_1 + R_2} + \frac{R_3 R_4}{R_3 + R_4}.$$
Cường độ dòng điện qua các điện trở $R_1$ và $R_3$ là:
$$I_1 = \frac{U_{AB}}{R_{AB}} \cdot \frac{R_2}{R_1 + R_2}; \qquad I_3 = \frac{U_{AB}}{R_{AB}} \cdot \frac{R_4}{R_3 + R_4}.$$
Số chỉ ampe kế $A_2$ là:
$$I_{A_2} = |I_1 - I_3| = \frac{U_{AB}}{R_{AB}}\left|\frac{R_2}{R_1 + R_2} - \frac{R_4}{R_3 + R_4}\right| \qquad (1)$$
Theo đề bài $U_{AB} = 10\,(\text{V})$, $I_{A_2} = 2\,(\text{A})$. Thay số vào $(1)$, ta có:
$$10|R_2 R_3 - R_1 R_4| = 2(R_1 R_2 R_3 + R_2 R_3 R_4 + R_1 R_2 R_4 + R_1 R_3 R_4) \qquad (2)$$
Ta nhận thấy $R_1 R_2 R_3 + R_2 R_3 R_4 + R_1 R_2 R_4 + R_1 R_3 R_4 = 50$ không phụ thuộc vào cách chọn các giá trị $1\,\Omega, 2\,\Omega, 3\,\Omega, 4\,\Omega$ cho $R_1, R_2, R_3, R_4$. Do đó từ $(2)$ ta có:
$$|R_2 R_3 - R_1 R_4| = 10 \qquad (3)$$
Từ $(3)$ ta thấy có $8$ cặp giá trị của $(R_1, R_2, R_3, R_4)$ tương ứng với hai số chỉ $I = \dfrac{U_{AB}}{R_{AB}}$ của ampe kế $A_1$ là $I_{A_1} = 5\,(\text{A})$ và $I_{A_1} = 4{,}8\,(\text{A})$. Cụ thể là:

- Có $4$ cặp giá trị của $(R_1, R_2, R_3, R_4)$ cho ta $I_{A_1} = 5\,(\text{A})$ như sau: $\{1, 3, 4, 2\}$; $\{3, 1, 2, 4\}$; $\{2, 4, 3, 1\}$; $\{4, 2, 1, 3\}$.
- Có $4$ cặp giá trị của $(R_1, R_2, R_3, R_4)$ cho ta $I_{A_1} = 4{,}8\,(\text{A})$ như sau: $\{2, 3, 4, 1\}$; $\{1, 4, 3, 2\}$; $\{4, 1, 2, 3\}$; và $\{3, 2, 1, 4\}$.

**Nhận xét.** *(Tòa soạn tuyên dương các bạn có lời giải gọn từ Tiền Giang, TP. Hồ Chí Minh, Nam Định, Hải Dương, Ninh Bình, Thanh Hóa, Đak Lák, Quảng Ngãi, Hà Tây, Bắc Ninh, Phú Yên, Hà Tĩnh, Hòa Bình, Thừa Thiên – Huế, Đà Nẵng, Bắc Giang, Hải Phòng, Hà Nội, Phú Thọ, Bình Định, Nghệ An, Vĩnh Phúc.)*

*MAI ANH*
