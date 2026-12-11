---
layout: thtt_article
title: "Giải bài kì trước (Các bài của số 316)"
slug: "11-giai-bai-ky-truoc-316"
section: "Giải bài kì trước"
author: "Tòa soạn"
issue: 320
month: "02"
year: 2004
magazine_pages: "tr. 16–24, tiếp tr. 7"
pages: "tr. 16–24, tiếp tr. 7"
lang: vi
permalink: /thtt/320/11-giai-bai-ky-truoc-316/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/320/photos/banner-giai-bai-ky-truoc.webp' | relative_url }}" alt="Tiêu mục Giải bài kì trước">
</figure>

## Bài T1/316 (Lớp 6)

*Xét các số gồm $7$ chữ số phân biệt mà các chữ số đó thuộc tập hợp $\{1, 2, 3, 4, 5, 6, 7\}$.*
*1) Hỏi có ba số $a, b, c$ nào mà $a + b = c$?*
*2) Hỏi có hai số khác nhau $a, b$ nào mà $a$ chia hết cho $b$?*

**Lời giải.** Mỗi số gồm $7$ chữ số phân biệt mà các chữ số đó thuộc tập hợp $\{1, 2, 3, 4, 5, 6, 7\}$ khi chia cho $9$ có số dư bằng số dư của tổng các chữ số $1 + 2 + 3 + 4 + 5 + 6 + 7 = 28$ khi chia cho $9$, nghĩa là có số dư bằng $1$.

1) Giả sử có ba số $a, b, c$ mà $a + b = c$. Vì $a, b$ khi chia cho $9$ đều có số dư là $1$ nên $a + b$ khi chia cho $9$ có số dư là $2$, nhưng $c$ chia cho $9$ có số dư $1$. Điều mâu thuẫn này chứng tỏ không tồn tại các số $a, b, c$ mà $a + b = c$.

2) Giả sử $a = b \times n$. Vì $b \times 7 \ge 1234567 \times 7 > 7654321 \ge a$ nên $0 < n < 7$. Với $b = 9k + 1$ thì $a = b \times n = (9k + 1) \times n = 9kn + n$, mà $a$ chia cho $9$ dư $1$ nên $n = 1 \Rightarrow a = b$, trái giả thiết. Vậy không có hai số khác nhau $a, b$ mà $a$ chia hết cho $b$.

*Nhận xét (Việt Hải):* Một số bạn đọc không kĩ đề bài nên chỉ xét các số có một chữ số và nhỏ hơn $8$. Nhiều bạn ở Phú Thọ, Vĩnh Phúc, Hải Dương, Nam Định, Nghệ An, Bình Định có lời giải đúng.

---

## Bài T2/316 (Lớp 7)

*Cho tam giác $ABC$ có $\widehat{ABC} = 30^\circ$ và $\widehat{BAC} = 130^\circ$. Gọi $Ax$ là tia đối của tia $AB$. Đường phân giác của góc $ABC$ cắt đường phân giác của góc $CAx$ tại $D$. Đường thẳng $BA$ cắt đường thẳng $CD$ tại $E$. Hãy so sánh các độ dài $AC$ và $CE$.*

**Lời giải.** Giả sử $Cy$ là tia đối của tia $CB$. Dựng $DH, DI, DK$ lần lượt vuông góc với các đường thẳng $BC, CA, AB$. Từ giả thiết bài ra ta có $DI = DK$ và $DK = DH \Rightarrow DI = DH$. ($I$ phải nằm trên tia $CA$ vì nếu $I$ thuộc tia đối của tia $CA$ thì $DI > DH$.) Vậy $CD$ là tia phân giác của góc $\widehat{ACy}$. Từ đó:
$$\widehat{ACD} = \widehat{DCy} = \frac{130^\circ + 30^\circ}{2} = 80^\circ.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/320/figures/t2-316-tam-giac-abc.svg' | relative_url }}" alt="Hình vẽ Bài T2/316">
  <figcaption>Hình vẽ lời giải Bài T2/316</figcaption>
</figure>

Mặt khác $\widehat{CAE} = 180^\circ - 130^\circ = 50^\circ$. Do đó $\widehat{CEA} = 50^\circ$, suy ra $\triangle CAE$ cân tại $C$, hay $AC = CE$.

*Nhận xét (Hồ Quang Vinh):* Nhiều bạn ở Hà Nội, Vĩnh Phúc, Hà Tây, Thanh Hóa, Nghệ An, Hà Tĩnh, Thừa Thiên – Huế, Đà Nẵng, Đắk Lắk, Khánh Hòa có lời giải gọn.

---

## Bài T3/316

*Tìm tất cả các cặp số nguyên tố $p, q$ biết rằng*
$$p^3 - q^5 = (p + q)^2. \qquad (1)$$

**Lời giải.** Kí hiệu $\mathscr{P}$ là tập hợp các số nguyên tố. Từ (1) và do $p, q \in \mathscr{P}$ nên $p^3 - q^5 > 0$ hay $p^3 > q^5 \ge 2^5$. Vậy $p > 3$ và do đó $p$ không chia hết cho $3$.

- Nếu $q \mathrel{\vdots} 3$ thì $q = 3$ (do $q \in \mathscr{P}$). Thay $q = 3$ vào (1) ta được:
$$p^3 - 3^5 = (p + 3)^2 \Leftrightarrow p^3 - p^2 - 6p - 252 = 0 \Leftrightarrow (p - 7)(p^2 + 6p + 36) = 0 \Rightarrow p - 7 = 0 \Leftrightarrow p = 7.$$
Vậy $p = 7, \; q = 3$ thỏa mãn (1) là một cặp số nguyên tố cần tìm.

- Nếu $q \not\equiv 0 \pmod{3}$, ta xét các trường hợp:
  + Nếu $\begin{cases} p \equiv 1 \pmod 3 \\ q \equiv 1 \pmod 3 \end{cases}$ hoặc $\begin{cases} p \equiv 2 \pmod 3 \\ q \equiv 2 \pmod 3 \end{cases}$ thì $p^3 - q^5 \equiv 0 \pmod 3$, $(p + q)^2 \equiv 1 \pmod 3$ nên không thỏa mãn (1).
  + Nếu $\begin{cases} p \equiv 1 \pmod 3 \\ q \equiv 2 \pmod 3 \end{cases}$ hoặc $\begin{cases} p \equiv 2 \pmod 3 \\ q \equiv 1 \pmod 3 \end{cases}$ thì $p^3 - q^5 \equiv \pm 1 \pmod 3$, $(p + q)^2 \equiv 0 \pmod 3$ cũng không thỏa mãn (1).

Vậy $p = 7, \; q = 3$ là cặp số nguyên tố duy nhất thỏa mãn (1).

*Nhận xét (Trần Hữu Nam):* Đa số các bạn tìm được kết quả đúng; nhiều bạn ở Vĩnh Phúc, Phú Thọ, Nam Định, Hải Dương, Thái Nguyên, Thanh Hóa, Nghệ An, Hà Tĩnh, Đắk Lắk, Đồng Nai có lời giải tốt.

---

## Bài T4/316

*Giải hệ phương trình:*
$$\begin{cases} 20 \cdot \dfrac{y}{x^2} + 11y = 2003 & (1) \\ 20 \cdot \dfrac{z}{y^2} + 11z = 2003 & (2) \\ 20 \cdot \dfrac{x}{z^2} + 11x = 2003 & (3). \end{cases}$$

**Lời giải.** Từ (1), ta có $y\!\left(\dfrac{20}{x^2} + 11\right) = 2003 \Rightarrow y > 0$. Tương tự, từ (2), (3) $\Rightarrow z > 0, \; x > 0$. Vì hệ không đổi khi ta hoán vị vòng quanh đối với $x, y, z$ nên không mất tính tổng quát có thể giả thiết $x = \max(x, y, z)$, nghĩa là $x \ge y, \; x \ge z$.

Trừ theo từng vế của (3) cho (1) được:
$$20\!\left(\frac{x}{z^2} - \frac{y}{x^2}\right) + 11(x - y) = 0 \Leftrightarrow 20(x^3 - yz^2) + 11x^2z^2(x - y) = 0. \qquad (4)$$

Vì $x \ge y > 0$, $x \ge z > 0$ nên dễ thấy $x - y \ge 0$ và $x^3 - yz^2 \ge 0$. Do đó PT (4) $\Leftrightarrow \begin{cases} x^3 = yz^2 \\ x = y \end{cases} \Leftrightarrow x = y = z$.

Thay kết quả đó vào PT (1), ta được:
$$\frac{20}{x} + 11x = 2003 \Leftrightarrow 11x^2 - 2003x + 20 = 0.$$
Vậy hệ có nghiệm là
$$x = y = z = \frac{2003 + d\sqrt{4011129}}{22} = \frac{2003 + 3d\sqrt{445681}}{22} \quad \text{với } d = 1, -1.$$

*Nhận xét (Nguyễn Anh Dũng):* Nhiều bạn đã đưa ra giả thiết $x \ge y \ge z$ (!?), điều đó là không đúng vì vai trò của $x, y, z$ trong hệ không như nhau. Một số bạn đặt $\dfrac{1}{x} = a, \dfrac{1}{y} = b, \dfrac{1}{z} = c$ rồi giải tương tự như trên. Nhiều bạn ở Phú Thọ, Vĩnh Phúc, Nam Định, Hải Phòng, Hải Dương, Quảng Ngãi, Khánh Hòa, Đắk Lắk có lời giải tốt.

---

## Bài T5/316

*Tìm giá trị nhỏ nhất của biểu thức*
$$\frac{a}{\sqrt{b}} + \frac{b}{\sqrt{c}} + \frac{c}{\sqrt{a}}$$
*trong đó các số dương $a, b, c$ thỏa mãn điều kiện $a + b + c \ge 3$.*

**Lời giải.** Gọi biểu thức trên là $A$. Ta có:
$$A^2 = \frac{a^2}{b} + \frac{b^2}{c} + \frac{c^2}{a} + 2\frac{a\sqrt{b}}{\sqrt{c}} + 2\frac{b\sqrt{c}}{\sqrt{a}} + 2\frac{c\sqrt{a}}{\sqrt{b}}.$$

Áp dụng BĐT Cô-si cho bốn số dương ta được:
$$\frac{a^2}{b} + \frac{a\sqrt{b}}{\sqrt{c}} + \frac{a\sqrt{b}}{\sqrt{c}} + c \ge 4a \qquad (1)$$
$$\frac{b^2}{c} + \frac{b\sqrt{c}}{\sqrt{a}} + \frac{b\sqrt{c}}{\sqrt{a}} + a \ge 4b \qquad (2)$$
$$\frac{c^2}{a} + \frac{c\sqrt{a}}{\sqrt{b}} + \frac{c\sqrt{a}}{\sqrt{b}} + b \ge 4c. \qquad (3)$$

Cộng theo từng vế của (1), (2) và (3) ta suy ra $A^2 \ge 3(a + b + c) \ge 9 \Rightarrow A \ge 3$.

Có đẳng thức $A = 3$ khi và chỉ khi $a = b = c = 1$. Vậy giá trị nhỏ nhất của $A$ bằng $3$.

*Nhận xét (Phan Doãn Thoại):* Hầu hết các bạn đều sử dụng bất đẳng thức Bu-nhi-a-cốp-xki cho các bộ ba số hoặc kết hợp nhiều bất đẳng thức quen thuộc khác để thu được cách giải ngắn gọn. Rất đông bạn ở nhiều tỉnh thành trên cả nước có lời giải tốt.

---

## Bài T6/316

*Tam giác $ABC$ với $BC = a$, $AB = AC = b$ có đường phân giác góc $ACB$ cắt cạnh $AB$ tại $D$ sao cho $CD + DA = a$. Chứng minh rằng $a^3 + b^3 = 3ab^2$.*

**Lời giải.** Trên $BC$ lấy điểm $E$ sao cho $BE = AD$. Suy ra $DC = EC$. Gọi $DF$ là phân giác góc $\widehat{BDC}$. Từ $CD$ là phân giác góc $\widehat{ACB}$ nên $AC \times BD = BC \times AD$. Từ đó $AB \times BD = BC \times BE$ nên $\triangle BDC \backsim \triangle BEA$. Suy ra $\widehat{BCD} = \widehat{BAE}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/320/figures/t6-316-tam-giac-abc.svg' | relative_url }}" alt="Hình vẽ Bài T6/316">
  <figcaption>Hình vẽ lời giải Bài T6/316</figcaption>
</figure>

Do vậy $ADEC$ là tứ giác nội tiếp. Do đó $\triangle BDE$ là cân. Cùng với $\triangle CDE$ cân suy ra $4\widehat{C} + \dfrac{\widehat{C}}{2} = 180^\circ$ nên $\widehat{C} = 40^\circ$. Ta có $\widehat{BDF} = \widehat{FDC} = \widehat{ADC} \; (= 60^\circ)$. Nên $\triangle DFC = \triangle DAC$. Từ tính chất đường phân giác ta có
$$BD = \frac{ab}{a+b}, \quad AD = \frac{b^2}{a+b} \quad \text{nên} \quad CD = \frac{a^2 + ab - b^2}{a+b}.$$
Suy ra
$$\frac{BD}{DC} = \frac{BF}{FC} \Rightarrow \frac{ab}{a^2 + ab - b^2} = \frac{a - b}{b}; \quad ab^2 = a^3 + b^3 - 2ab^2 \text{ hay } a^3 + b^3 = 3ab^2 \text{ (đpcm).}$$

*Nhận xét (Vũ Kim Thủy):* Các bạn ở Vĩnh Phúc, Bắc Ninh, Nam Định, Thanh Hóa, Nghệ An có lời giải tốt.

---

## Bài T7/316

*Giả sử $D$ là một điểm trên cạnh $BC$ ($D$ khác $B, C$) của tam giác $ABC$. Gọi $E$ và $F$ lần lượt là tâm đường tròn nội tiếp tam giác $ABD$ và tam giác $ACD$. Chứng minh rằng nếu bốn điểm $B, C, E, F$ cùng nằm trên một đường tròn thì*
$$\frac{AD + DB}{AD + DC} = \frac{AB}{AC}.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/320/figures/t7-316-tam-giac-noi-tiep.svg' | relative_url }}" alt="Hình vẽ Bài T7/316">
  <figcaption>Hình vẽ lời giải Bài T7/316</figcaption>
</figure>

**Lời giải.** Gọi $M, N$ lần lượt là giao điểm của $DE, DF$ với $AB, AC$. Theo tính chất đường phân giác ta có:
- $\dfrac{AD}{BD} = \dfrac{AM}{MB} \Rightarrow \dfrac{AD + DB}{AD} = \dfrac{AM + MB}{AM} = \dfrac{AB}{AM} \Rightarrow \dfrac{AD + DB}{AB} = \dfrac{AD}{AM} \qquad (1)$
- $\dfrac{AD}{DC} = \dfrac{AN}{NC} \Rightarrow \dfrac{AD + DC}{AD} = \dfrac{AN + NC}{AN} = \dfrac{AC}{AN} \Rightarrow \dfrac{AD + DC}{AC} = \dfrac{AD}{AN}. \qquad (2)$

Ta sẽ chứng minh $AM = AN$.

Gọi $P, Q$ lần lượt là giao điểm của đường thẳng $EF$ với các cạnh $AB, AC$, và $I$ là giao điểm của $AD$ và $PQ$. Ta có:
$$\widehat{APQ} = \widehat{ABE} + \widehat{PEB} = \widehat{ABE} + \widehat{BCF} \quad (\text{tứ giác } BEFC \text{ nội tiếp}) \Rightarrow \widehat{APQ} = \frac{\widehat{B}}{2} + \frac{\widehat{C}}{2}.$$
Tương tự ta có $\widehat{AQP} = \dfrac{\widehat{B}}{2} + \dfrac{\widehat{C}}{2}$. Như vậy $\triangle APQ$ cân $\Rightarrow AP = AQ$. Qua $A$ kẻ đường thẳng song song với $PQ$, cắt $DM$ và $DN$ lần lượt ở $R$ và $S$. Ta có:
$$\frac{EP}{EI} = \frac{AP}{AI} = \frac{AQ}{AI} = \frac{FQ}{FI} \quad \text{hay} \quad \frac{IE}{IF} = \frac{EP}{FQ}. \qquad (3)$$
Theo định lí Ta-lét ta có:
$$\frac{IE}{IF} = \frac{AR}{AS}. \qquad (4)$$
Từ (3) và (4) suy ra $\dfrac{EP}{FQ} = \dfrac{AR}{AS}$ hay $\dfrac{EP}{AR} = \dfrac{FQ}{AS}$.

Mặt khác, $\dfrac{EP}{AR} = \dfrac{MP}{MA}$; $\dfrac{FQ}{AS} = \dfrac{NQ}{NA}$.

Từ đó $\dfrac{MP}{MA} = \dfrac{NQ}{NA}$, suy ra $MN \parallel PQ$, mà $AP = AQ \Rightarrow AM = AN$. Kết hợp với (1) và (2) suy ra
$$\frac{AD + DB}{AB} = \frac{AD + DC}{AC} \quad \text{hay} \quad \frac{AD + DB}{AD + DC} = \frac{AB}{AC}.$$

*Nhận xét (Nguyễn Xuân Bình):* Đây là bài toán khó, rất ít bạn tham gia gửi bài. Các bạn có lời giải tốt đến từ Vĩnh Phúc, Hải Dương, Thanh Hóa, Khánh Hòa.

---

## Bài T8/316

*Với mỗi số tự nhiên $k > 0$, chứng minh rằng số $(\sqrt{2} + \sqrt{3})^{2k}$ luôn viết được trong dạng $a_k + b_k\sqrt{6}$ với $a_k, b_k$ nguyên dương. Tìm hệ thức xác định dãy $(a_k)$, dãy $(b_k)$ với $k = 1, 2, 3, \dots$ Chứng minh rằng với mọi $k \ge 2$ thì $a_{k-1}a_{k+1} - 6b_k^2$ là một hằng số.*

**Lời giải** *(của bạn Nguyễn Hoàng Việt, 10A, PTCT ĐHSP Hà Nội và bạn Nguyễn Hữu Đăng, 10 Toán, THPT chuyên Thái Bình).*

Ta chứng minh $(\sqrt{2} + \sqrt{3})^{2k} = a_k + b_k\sqrt{6}$ bằng phương pháp quy nạp. Với $k = 1$ mệnh đề đúng ($a_1 = 5, b_1 = 2$). Giả sử mệnh đề đúng với $k$.

Ta có:
$$(\sqrt{2} + \sqrt{3})^{2(k+1)} = (\sqrt{2} + \sqrt{3})^{2k}(\sqrt{2} + \sqrt{3})^2 = (a_k + b_k\sqrt{6})(5 + 2\sqrt{6}) = (5a_k + 12b_k) + (2a_k + 5b_k)\sqrt{6}.$$

Do $\sqrt{6}$ là số vô tỉ nên suy ra
$$a_{k+1} = 5a_k + 12b_k \quad (1); \qquad b_{k+1} = 2a_k + 5b_k. \quad (2)$$

Từ (1) và (2) ta có:
$$a_{k+2} = 5a_{k+1} + 12b_{k+1} = 5a_{k+1} + 12(2a_k + 5b_k) = 5a_{k+1} + 12\!\left(2a_k + 5 \cdot \frac{a_{k+1} - 5a_k}{12}\right) = 10a_{k+1} - a_k$$
với $a_1 = 5, \; a_2 = 49$.

Tương tự ta có:
$$b_{k+2} = 10b_{k+1} - b_k \quad \text{với } b_1 = 2, \; b_2 = 20.$$
Đó là các hệ thức truy hồi xác định $(a_k)$ và $(b_k)$.

2) Từ (1) và (2) ta có $a_{k-1} = 5a_k - 12b_k$. Vậy:
$$a_{k-1}a_{k+1} - 6b_k^2 = (5a_k - 12b_k)(5a_k + 12b_k) - 6b_k^2 = 25a_k^2 - 150b_k^2 = 25(a_k^2 - 6b_k^2)$$
$$= 25(a_k + \sqrt{6}b_k)(a_k - \sqrt{6}b_k) = 25(\sqrt{2} + \sqrt{3})^{2k}(\sqrt{3} - \sqrt{2})^{2k} = 25 \cdot 1^{2k} = 25.$$
Thành thử: $a_{k-1}a_{k+1} - 6b_k^2 = 25, \ \forall k \ge 2$.

*Nhận xét (Đặng Hùng Thắng):* Bài này được nhiều bạn tham gia giải với nhiều lời giải khác nhau (Vĩnh Phúc, Nghệ An, Thừa Thiên – Huế, Bình Định, Quảng Trị, Quảng Ngãi).

---

## Bài T9/316

*Tìm giá trị lớn nhất của biểu thức*
$$(x^{a_1} + x^{a_2} + \dots + x^{a_n})\!\left(\frac{1}{x^{a_1}} + \frac{1}{x^{a_2}} + \dots + \frac{1}{x^{a_n}}\right)$$
*trong đó $x$ là số thực dương, $x \ne 1$; $m, n$ là các số tự nhiên, $n$ chẵn và $a_1, a_2, \dots, a_n$ thuộc đoạn $[m, m+1]$.*

**Lời giải** *(của đa số các bạn).*

Đặt $x^{a_i} = t_i$ ($i = 1, 2, \dots, n$). Ta có $t_i$ nằm giữa $x^m$ và $x^{m+1}$ nên $(t_i - x^m)(t_i - x^{m+1}) \le 0$
$$\Leftrightarrow t_i^2 - (x + 1)t_i x^m + x^{2m+1} \le 0 \Rightarrow t_i + x^{2m+1}\frac{1}{t_i} \le (x + 1)x^m.$$

Dấu đẳng thức xảy ra khi và chỉ khi hoặc $t_i = x^m$ hoặc $t_i = x^{m+1}$. Vậy nên, theo bất đẳng thức giữa trung bình cộng và trung bình nhân, ta thu được:
$$(x + 1)nx^m \ge \sum_{i=1}^{n} t_i + x^{2m+1}\sum_{i=1}^{n}\frac{1}{t_i} \ge 2\sqrt{x^{2m+1}\sum_{i=1}^{n} t_i \sum_{i=1}^{n}\frac{1}{t_i}}.$$
Do đó:
$$\frac{(x + 1)^2 n^2 x^{2m}}{2^2 x^{2m+1}} \ge \sum_{i=1}^{n} t_i \sum_{i=1}^{n}\frac{1}{t_i} \quad \text{hay} \quad (x^{a_1} + x^{a_2} + \dots + x^{a_n})\!\left(\frac{1}{x^{a_1}} + \frac{1}{x^{a_2}} + \dots + \frac{1}{x^{a_n}}\right) \le \frac{n^2(x + 1)^2}{4x}.$$

Dấu đẳng thức xảy ra khi và chỉ khi có $k$ số $a_i$ bằng $m$ và $k$ số còn lại bằng $m + 1$ ($n = 2k$).

*Nhận xét (Nguyễn Văn Mậu):* Đây là một bài tập loại dễ nên rất nhiều bạn tham gia giải và gửi bài đến Tòa soạn; các bạn đều giải đúng và theo cách trình bày đã nêu ở trên.

---

## Bài T10/316

*Xét phương trình $x^2 - 2x + \cos\alpha = 0$ với tham số $\alpha$ thuộc $(0; \pi/2)$.*
*1) Chứng minh rằng phương trình trên luôn có $2$ nghiệm thực dương $x_1, x_2$.*
*2) Gọi $f(x)$ là tam thức bậc hai với hệ số bậc cao nhất là $1$, nhận hai số $t_1 = x_1^{x_1} + x_2^{x_1}$ và $t_2 = x_1^{x_2} + x_2^{x_2}$ làm nghiệm. Tìm tất cả các giá trị $c$ sao cho $f(c) < 0$ với mọi $\alpha$ thuộc $(0; \pi/2)$.*

**Lời giải.** 1) Không mất tính tổng quát ta giả sử $x_1 < x_2$. Giải phương trình bậc hai ta có $x_1 = 1 - \sqrt{1 - \cos\alpha}$; $x_2 = 1 + \sqrt{1 - \cos\alpha}$. Rõ ràng $x_2 > x_1 > 0$.

2) Đặt $u = \sqrt{1 - \cos\alpha}$. Do $0 < \alpha < \dfrac{\pi}{2}$ nên $0 < u < 1$ và chú ý $\lim_{\alpha \to 0} u = 0$.

Theo BĐT Béc-nu-li ta có:
$$t_1 = x_1^{x_1} + x_2^{x_1} = (1 - u)^{1 - u} + (1 + u)^{1 - u} < 1 - u(1 - u) + 1 + u(1 - u) = 2,$$
$$t_2 = x_1^{x_2} + x_2^{x_2} = (1 - u)^{1 + u} + (1 + u)^{1 + u} > 1 - u(1 + u) + 1 + u(1 + u) = 2. \qquad (1)$$

Nhận xét $f(c) < 0 \Leftrightarrow t_1 < c < t_2$.

Mặt khác:
$$\lim_{\alpha \to 0} t_1 = \lim_{u \to 0}\big((1 - u)^{1 - u} + (1 + u)^{1 - u}\big) = 2, \qquad \lim_{\alpha \to 0} t_2 = \lim_{u \to 0}\big((1 - u)^{1 + u} + (1 + u)^{1 + u}\big) = 2. \qquad (2)$$

Từ (1) và (2) ta suy ra $t_1 < c < t_2$ đúng với mọi $0 < \alpha < \dfrac{\pi}{2}$ khi và chỉ khi $c = 2$. Vậy $c = 2$ là số duy nhất thỏa mãn $f(c) < 0$ với mọi $0 < \alpha < \dfrac{\pi}{2}$.

*Nhận xét (Nguyễn Minh Đức):* Đây là bài toán giải tích dạng cơ bản; rất nhiều bạn giải sai hoặc giải đúng nhưng lí luận rất dài, lòng vòng. Các bạn ở Bắc Giang, Vĩnh Phúc, Hà Nội, Hà Tây, Ninh Bình, Thanh Hóa, Quảng Trị có lời giải tốt.

---

## Bài T11/316

*Cho tam giác $ABC$ có $BC = a, CA = b, AB = c$. Gọi $O$ và $R$ lần lượt là tâm và bán kính đường tròn ngoại tiếp $\triangle ABC$. Gọi $I_a, I_b, I_c$ lần lượt là tâm đường tròn bàng tiếp ứng với các góc đỉnh $A, B, C$. Gọi $r$ là bán kính đường tròn nội tiếp $\triangle ABC$. Chứng minh rằng:*
$$\frac{1}{2R} \le \frac{OI_a}{(a+b)(a+c)} + \frac{OI_b}{(b+c)(b+a)} + \frac{OI_c}{(c+a)(c+b)} \le \frac{1}{4r}.$$

**Lời giải** *(Dựa theo bạn Nguyễn Trọng Hòa, 11T, THPT Lam Sơn, Thanh Hóa).*

Gọi $AA_1, BB_1, CC_1$ là các đường phân giác của $\triangle ABC$.

Dựng $I_aE \perp AB$ tại $E$; $I_aF \perp AC$ tại $F$; $OM \perp I_aE$ tại $M$; $ON \perp I_aF$ tại $N$; $OP \perp AB$ tại $P$ (h. 1) thế thì ta có
$$\widehat{B_1AC_1} = \widehat{CAB} = \widehat{NOM} \qquad (1)$$
$AE = AF = p$; $OM = PE = p - \dfrac{c}{2} = \dfrac{a+b}{2}$ và $ON = p - \dfrac{b}{2} = \dfrac{c+a}{2} \Rightarrow \dfrac{OM}{ON} = \dfrac{a+b}{c+a} \quad (2)$.

Theo tính chất đường phân giác, ta dễ dàng tính được $AB_1 = \dfrac{bc}{c+a}$ và $AC_1 = \dfrac{bc}{a+b} \Rightarrow \dfrac{AB_1}{AC_1} = \dfrac{a+b}{c+a} \quad (3)$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/320/figures/t11-316-h1-bang-tiep.svg' | relative_url }}" alt="Hình 1 lời giải Bài T11/316">
  <figcaption>Hình 1 (Bài T11/316)</figcaption>
</figure>

Từ (1), (2) và (3) ta có $\triangle AB_1C_1 \backsim \triangle OMN$ nên $\dfrac{B_1C_1}{MN} = \dfrac{AB_1}{OM} = \dfrac{2bc}{(a+b)(a+c)}$
$$\Rightarrow B_1C_1 = \frac{2bc \cdot MN}{(a+b)(a+c)} = \frac{2bc \cdot OI_a \sin\widehat{MON}}{(a+b)(a+c)} = \frac{2bc \cdot OI_a \sin A}{(a+b)(a+c)} = \frac{abc \cdot OI_a}{R(a+b)(a+c)}$$
$$\Rightarrow OI_a = \frac{R(a+b)(a+c)B_1C_1}{abc},$$
tương tự $OI_b = \dfrac{R(b+c)(b+a)C_1A_1}{abc}$, $OI_c = \dfrac{R(c+a)(c+b)A_1B_1}{abc}$.

Vậy:
$$Q = \frac{OI_a}{(a+b)(a+c)} + \frac{OI_b}{(b+c)(b+a)} + \frac{OI_c}{(c+a)(c+b)} = \frac{R}{abc}(A_1B_1 + B_1C_1 + C_1A_1).$$

**a) Chứng minh $Q \ge \dfrac{1}{2R}$.**

- Nếu $\triangle ABC$ không tù (h. 1), $OA$ cắt $B_1C_1$ tại $D$, khi đó
$$R \cdot B_1C_1 = OA \cdot B_1C_1 \ge OA \cdot B_1C_1 \cdot \sin\widehat{ADC_1} = 2S_{OB_1AC_1},$$
tương tự $R \cdot C_1A_1 \ge 2S_{OC_1BA_1}$, $R \cdot A_1B_1 \ge 2S_{OB_1CA_1}$. Do đó $R(A_1B_1 + B_1C_1 + C_1A_1) \ge 2S_{ABC} \Rightarrow Q \ge \dfrac{1}{2R} \quad (*)$.

- Nếu $\triangle ABC$ tù (giả sử $\widehat{A} > 90^\circ$) (h. 2). Gọi $C_2, C_3$ lần lượt là các điểm đối xứng của $C_1$ qua $BC, AB$ thì $A_1B_1 + B_1C_1 + C_1A_1 \ge C_2C_3$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/320/figures/t11-316-h2-tam-giac-tu.svg' | relative_url }}" alt="Hình 2 lời giải Bài T11/316 (trường hợp tam giác tù)">
  <figcaption>Hình 2 (Bài T11/316 — trường hợp $\triangle ABC$ tù)</figcaption>
</figure>

Dựng $CH \perp C_2C_3$. Vì $C < 90^\circ$ và do $\widehat{C_3CC_2} = 2\widehat{C}$ suy ra $CC_1 = CC_2 = CC_3 > CA = b$ (do $\widehat{CAC_1} > 90^\circ$) $\Rightarrow C_2C_3 = 2CC_3\sin C > 2b\sin C$.

Vậy $A_1B_1 + B_1C_1 + C_1A_1 > 2b\sin C$. Xét tương tự $A_1B_1 + B_1C_1 + C_1A_1 > 2c\sin B$. Suy ra
$$A_1B_1 + B_1C_1 + C_1A_1 > b\sin C + c\sin B = \frac{bc}{2R} + \frac{bc}{2R} = \frac{bc}{R} \ge \frac{2S_{ABC}}{R}$$
nghĩa là $Q > \dfrac{1}{2R} \quad (**)$.

**b) Chứng minh $Q \le \dfrac{1}{4r}$.**

Theo định lí hàm số côsin ta có:
$$B_1C_1^2 = AB_1^2 + AC_1^2 - 2AB_1 \cdot AC_1 \cos A = \left(\frac{bc}{a+c}\right)^2 + \left(\frac{bc}{a+b}\right)^2 - 2\frac{b^2c^2}{(a+c)(a+b)} \cdot \frac{b^2 + c^2 - a^2}{2bc}$$
$$= \frac{b^2c}{c+a}\!\left(\frac{c}{c+a} - \frac{b}{b+a}\right) + \frac{c^2b}{b+a}\!\left(\frac{b}{b+a} - \frac{c}{c+a}\right) + \frac{bca^2}{(b+a)(c+a)}$$
$$= \frac{a^2bc}{(a+c)(a+b)} - \frac{abc(a+b+c)(b-c)^2}{(a+c)^2(a+b)^2} \le \frac{a^2bc}{(a+c)(a+b)} \le \frac{a^2bc}{4\sqrt{ac}\sqrt{ba}} = \frac{\sqrt{ab} \cdot \sqrt{ac}}{4}$$
$$\le \left(\frac{\sqrt{ab} + \sqrt{ac}}{4}\right)^2 \le \left[\frac{1}{4}\!\left(\frac{a+b}{2} + \frac{a+c}{2}\right)\right]^2 = \left(\frac{2a + b + c}{8}\right)^2.$$

Vậy $B_1C_1 \le \dfrac{2a + b + c}{8}$; tương tự $C_1A_1 \le \dfrac{2b + c + a}{8}$, $A_1B_1 \le \dfrac{2c + a + b}{8}$.

Do đó $A_1B_1 + B_1C_1 + C_1A_1 \le \dfrac{1}{2}(a + b + c) = p$ và $Q \le \dfrac{Rp}{abc} = \dfrac{p}{4S_{ABC}} = \dfrac{1}{4r} \quad (***)$.

Từ $(*)$, $(**)$ và $(***)$ ta có điều phải chứng minh. Đẳng thức đồng thời xảy ra khi và chỉ khi $\triangle ABC$ đều.

*Nhận xét (Nguyễn Minh Hà):* Để chứng minh $Q \le \dfrac{1}{4r}$ rất nhiều bạn sử dụng kết quả ở bài T6/265 (THTT tháng 7/1999) hoặc bài toán 4 của tác giả Bùi Tá Long (*Tuyển tập 5 năm THTT*, NXBGD 2003, tr. 122). Nhiều bạn ở Hải Phòng, Đà Nẵng, Đồng Tháp, Phú Thọ, Khánh Hòa, Hà Nam, Nghệ An, TP. HCM, Hà Nội, Hòa Bình, Hải Dương có lời giải tốt.

---

## Bài T12/316

*Xét các tứ diện $ABCD$ có các cặp cạnh đối bằng nhau và số đo các góc nhị diện cạnh $BC, CA, AB$ tương ứng là $\alpha, \beta, \gamma$ đều nhọn. Tìm giá trị nhỏ nhất của biểu thức*
$$T = \sqrt{\cos^2\alpha + \frac{1}{\cos^2\alpha}} + \sqrt{\cos^2\beta + \frac{1}{\cos^2\beta}} + \sqrt{\cos^2\gamma + \frac{1}{\cos^2\gamma}}.$$

**Lời giải.** Theo giả thiết thì $ABCD$ là một *tứ diện gần đều*, có các mặt là những tam giác bằng nhau: $\triangle BCD = \triangle ADC = \triangle DAB = \triangle CBA$ và do đó, các mặt có diện tích bằng nhau (kí hiệu là $S$).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/320/figures/t12-316-tu-dien-abcd.svg' | relative_url }}" alt="Hình vẽ Bài T12/316">
  <figcaption>Hình vẽ lời giải Bài T12/316</figcaption>
</figure>

Gọi $H$ và $K$ là hình chiếu (vuông góc) của đỉnh $D$ lần lượt trên mặt đối diện $ABC$ và trên cạnh $BC$. Các góc nhị diện $\alpha, \beta, \gamma$ đều nhọn nên $H$ nằm trong tam giác $ABC$.

Ta có:
$$\cos\alpha = \frac{HK}{DK} = \frac{BC \cdot HK}{BC \cdot DK} = \frac{S(HBC)}{S(DBC)} = \frac{S(HBC)}{S}.$$
Tương tự, $\cos\beta = \dfrac{S(HCA)}{S}$; $\cos\gamma = \dfrac{S(HAB)}{S}$.

Từ đó suy ra $0 < \cos\alpha, \cos\beta, \cos\gamma < 1$, đồng thời thỏa mãn hệ thức:
$$\cos\alpha + \cos\beta + \cos\gamma = 1. \qquad (1)$$

Áp dụng BĐT Bu-nhi-a-cốp-xki, ta được:
$$(1^2 + 9^2)\!\left(\cos^2\alpha + \frac{1}{\cos^2\alpha}\right) \ge \left(\cos\alpha + \frac{9}{\cos\alpha}\right)^2$$
hay là:
$$\sqrt{82} \cdot \sqrt{\cos^2\alpha + \frac{1}{\cos^2\alpha}} \ge \cos\alpha + \frac{9}{\cos\alpha} \qquad (2)$$
và hai BĐT tương tự (bằng cách thay $\alpha$ bởi $\beta$ hoặc $\gamma$).

Cộng theo từng vế ba BĐT có dạng (2) đối với $\alpha, \beta, \gamma$ ta được:
$$T\sqrt{82} \ge (\cos\alpha + \cos\beta + \cos\gamma) + 9\!\left(\frac{1}{\cos\alpha} + \frac{1}{\cos\beta} + \frac{1}{\cos\gamma}\right). \qquad (3)$$

Mặt khác, ta lại có BĐT quen thuộc:
$$\frac{1}{\cos\alpha} + \frac{1}{\cos\beta} + \frac{1}{\cos\gamma} \ge \frac{9}{\cos\alpha + \cos\beta + \cos\gamma}. \qquad (4)$$

Cuối cùng, từ (1), (3) và (4) ta được $T \ge \sqrt{82}$. Vậy $\min T = \sqrt{82}$.

Dấu đẳng thức đạt được khi và chỉ khi dấu bằng xảy ra ở mọi BĐT trên $\Leftrightarrow \cos\alpha = \cos\beta = \cos\gamma = \dfrac{1}{3} \Leftrightarrow \alpha = \beta = \gamma = \arccos\dfrac{1}{3} \Leftrightarrow ABCD$ là một *tứ diện đều*.

*Nhận xét (Nguyễn Đăng Phất):* Cách khác dùng BĐT Min-cốp-xki:
$$\sqrt{a_1^2 + b_1^2} + \sqrt{a_2^2 + b_2^2} + \sqrt{a_3^2 + b_3^2} \ge \sqrt{(a_1 + a_2 + a_3)^2 + (b_1 + b_2 + b_3)^2} \qquad (5)$$
thu được
$$T \ge \sqrt{(\cos\alpha + \cos\beta + \cos\gamma)^2 + \left(\frac{1}{\cos\alpha} + \frac{1}{\cos\beta} + \frac{1}{\cos\gamma}\right)^2}. \qquad (6)$$
Nếu đặt $\cos\alpha = x, \cos\beta = y, \cos\gamma = z$ thì phần đại số trở thành trường hợp riêng của Câu V Đề thi tuyển sinh đại học khối A năm 2003 (THTT số 314, 8/2003). Ngoài ra, các bạn Phạm Thành Nam (Hà Nội), Lê Viết Ân (Thừa Thiên – Huế), Nguyễn Tiến Dũng (Hải Dương) còn khái quát hóa với
$$T_n = \sqrt[n]{x^n + \frac{1}{x^n}} + \sqrt[n]{y^n + \frac{1}{y^n}} + \sqrt[n]{z^n + \frac{1}{z^n}} \quad (0 < x, y, z < 1;\; x+y+z=1)$$
khi đó $\min T_n = \sqrt[n]{9^n + 1}$.

---

## Bài L1/316

*Hai nêm $A, B$ có cùng khối lượng $M$ đứng sát nhau như hình vẽ nhưng đều có thể di chuyển trên mặt ngang. Một vật có khối lượng $m$ ở con nêm $A$ bên trái trượt từ độ cao $h$ xuống. Hỏi vật $m$ có thể lên đến độ cao nào ở nêm $B$ bên phải. Bỏ qua mọi ma sát.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/320/figures/l1-316-hai-nem.svg' | relative_url }}" alt="Hình vẽ Bài L1/316">
  <figcaption>Hình vẽ Bài L1/316</figcaption>
</figure>

**Lời giải.** Vật $m$ di chuyển từ $C$ đến chân $F$ của nêm $A$ bên trái (đồng thời nêm di chuyển sang bên trái), sau đó vật $m$ tiếp tục di chuyển trên mặt ngang tới nêm $B$ bên phải rồi leo lên nêm đó tới điểm cao nhất $E$ có độ cao $h_{\max}$. Kí hiệu $\vec{u}$ và $\vec{v}$ tương ứng là vận tốc của vật $m$ và nêm $A$ khi vật $m$ tới chân $F$, áp dụng định luật bảo toàn động lượng (xét theo phương ngang) và định luật bảo toàn cơ năng, ta có:
$$\frac{mu^2}{2} + \frac{Mv^2}{2} = mgh; \qquad mu = Mv. \qquad (1)$$

Sau đó vật $m$ chuyển động trên mặt ngang với vận tốc $\vec{u}$ (do bỏ qua ma sát) và leo lên nêm $B$. Tới độ cao $h_{\max}$ vật $m$ dừng lại và cùng với nêm có vận tốc $V$. Áp dụng các định luật bảo toàn động lượng và bảo toàn cơ năng ta lại có:
$$\frac{mu^2}{2} = \frac{(M + m)V^2}{2} + mgh_{\max}; \qquad mu = (M + m)V. \qquad (2)$$

Từ (1) và (2) rút ra:
$$h_{\max} = \left(\frac{M}{M + m}\right)^2 h < h.$$

*Nhận xét (Mai Anh):* Nhiều bạn không thấy rõ giai đoạn vật $m$ chuyển động đều trên mặt ngang. Nhiều bạn ở Bắc Ninh, Bắc Giang, Đồng Nai, Hà Tây, Bạc Liêu, Thanh Hóa, Thái Nguyên, Ninh Bình, TP. Hồ Chí Minh, Gia Lai, Hà Tĩnh, Phú Thọ, Nghệ An, Vĩnh Phúc, Hưng Yên có lời giải đầy đủ và đúng.

---

## Bài L2/316

*Một lò xo có độ cứng $k = 75\text{ (N/m)}$, độ dài tự nhiên $l_0 = 20\text{ (cm)}$, một đầu cố định, đầu kia mắc vào một vật khối lượng $m = 300\text{ (g)}$ và vật $m$ được nối với vật $M = 450\text{ (g)}$ bằng một sợi dây không giãn qua một ròng rọc. Hai vật nằm trên hai mặt phẳng nghiêng đều có góc nghiêng $\alpha = 53{,}13^\circ$ (xem hình). Lò xo, sợi dây và ròng rọc đều có khối lượng không đáng kể. Giữ vật $M$ sao cho lò xo có độ dài $l_1 = 21\text{ (cm)}$ rồi thả nhẹ nhàng.*

*1. Chứng minh rằng hệ dao động điều hòa. Viết phương trình dao động của vật $M$. (Chọn trục tọa độ có phương trùng với phương dao động của vật. Chiều dương hướng xuống dưới. Lấy gốc thời gian tại thời điểm vật bắt đầu chuyển động).*

*2. Giả sử hệ đang dao động như ở câu trên, khi độ dài lò xo là $21\text{ cm}$ và vật $M$ đang đi xuống thì dây nối hai vật bị đứt. Chứng minh vật $m$ tiếp tục dao động điều hòa. Tìm biên độ dao động của vật $m$ (lấy $g = 10\text{ (m/s}^2\text{)}$ và $\pi^2 = 10$).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/320/figures/l2-316-lo-xo-rong-roc.svg' | relative_url }}" alt="Hình vẽ Bài L2/316">
  <figcaption>Hình vẽ Bài L2/316</figcaption>
</figure>

**Lời giải.** 1) Vì hai vật được nối với nhau bằng một sợi dây không giãn nên chỉ cần xét chuyển động của vật $m$. Xét trục $Ox$ có gốc $O$ tại vị trí cân bằng của $m$ và có phương song song với mặt phẳng nghiêng. Khi $m$ ở vị trí cân bằng, lò xo bị giãn một đoạn
$$\Delta l_0 = \frac{(M - m)g\sin\alpha}{k} \approx 1{,}6\text{ cm}.$$

Tại vị trí $x$, hợp lực tác dụng lên hệ là $F = -mg\sin\alpha - k(x + \Delta l_0) + Mg\sin\alpha = -kx$. Áp dụng định luật II Niutơn ta có:
$$(M + m)x'' = F = -kx \Rightarrow x'' + \omega^2 x = 0, \quad \text{với } \omega^2 = \frac{k}{m + M}.$$

Phương trình này có nghiệm $x = A\sin(\omega t + \varphi)$: chứng tỏ vật $m$ (hệ) dao động điều hòa với tần số góc $\omega = \sqrt{\dfrac{k}{m + M}} = 10\text{ rad/s}$. Theo đề bài, lúc $t = 0$, $x_0 = 21 - (20 + 1{,}6) = -0{,}6\text{ (cm)}$ và $v_0 = 0$. Từ đó, phương trình dao động là:
$$x = 0{,}6\sin\!\left(10t - \frac{\pi}{2}\right) \text{ (cm)}.$$

2) Ngay trước khi dây đứt, vật $m$ có vị trí $x_1 = -0{,}6\text{ cm}$ và vận tốc $v_1 = 0$. Lập luận tương tự như trên, ta thấy tại vị trí $x$ hợp lực tác dụng lên vật $m$ là $F = -kx$. Áp dụng định luật II Niutơn ta có:
$$mx'' = -kx \Rightarrow x'' + \omega_1^2 x = 0, \quad \text{với } \omega_1 = \sqrt{\frac{k}{m}}.$$

Phương trình này có nghiệm $x = A_1\sin(\omega_1 t + \varphi_1)$: chứng tỏ vật $m$ tiếp tục dao động điều hòa. Biên độ dao động của vật $m$ được tính theo hệ thức $\omega_1^2 x_2^2 + v_1^2 = \omega_1^2 A_1^2 \Rightarrow A_1 = |x_2|$, với $x_2$ là tọa độ của vật $m$ đối với gốc tọa độ $O_1$ tại vị trí cân bằng mới. Độ nén của lò xo tại vị trí cân bằng mới $O_1$ là:
$$\Delta l_1 = \frac{mg\sin\alpha}{k} = 3{,}2\text{ (cm)}.$$

Chiều dài của lò xo khi $m$ nằm tại $O_1$ là $l_1 = l_0 - \Delta l_1 = 16{,}8\text{ (cm)}$. Do đó, khi lò xo có chiều dài $21\text{ cm}$ thì $m$ cách $O_1$: $|x_2| = 21 - 16{,}8 = 4{,}2\text{ (cm)}$. Vì vậy ta có: $A_1 = |x_2| = 4{,}2\text{ (cm)}$.

*Nhận xét (Mai Anh):* Các bạn có lời giải đúng và gọn đến từ Phú Thọ, Bắc Ninh, Vĩnh Phúc, Thanh Hóa, Hưng Yên, TP. Hồ Chí Minh, Quảng Ngãi, Nam Định, Đắk Lắk, Ninh Bình, Bình Định, Nghệ An.
