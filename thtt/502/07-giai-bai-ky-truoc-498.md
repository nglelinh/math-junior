---
layout: thtt_article
title: "Giải bài kỳ trước (Bài T1/498 – T12/498, L1/498 – L2/498)"
slug: "07-giai-bai-ky-truoc-498"
section: "Giải bài kỳ trước"
author: "Nhiều tác giả"
issue: 502
month: "04"
year: 2019
magazine_pages: "16–23"
lang: vi
permalink: /thtt/502/07-giai-bai-ky-truoc-498/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/502/photos/sec-giai-bai-ky-truoc.webp' | relative_url }}" alt="Chuyên mục Giải bài kỳ trước">
</figure>

### Bài T1/498
*Cho $A = 1^{2016} + 2^{2016} + 3^{2016} + \dots + 2015^{2016} + 2016^{2016}$. Chứng minh rằng $A$ không phải là số chính phương.*

**Lời giải.** Gọi số dư trong phép chia số tự nhiên $x$ cho số tự nhiên $m > 0$ là $T_m(x)$. Ta có $T_m(ab) = T_m(rs)$ và $T_m(a^n) = T_m(r^n)$ với $r = T_m(a)$, $s = T_m(b)$.

- **Cách 1 (Xét số dư khi chia cho 9).** Số chính phương $a^2$ khi chia cho $9$ chỉ có thể dư $0, 1, 4, 7$. Trong dãy từ $1$ đến $2016$ có $672$ số chia hết cho $3$ (nên $a^{2016} \equiv 0 \pmod 9$) và $1344$ số không chia hết cho $3$. Với mỗi số $b$ không chia hết cho $3$, ta có $b^6 \equiv 1 \pmod 9 \Rightarrow b^{2016} = (b^6)^{336} \equiv 1 \pmod 9$. Do đó $T_9(A) = T_9(1344 \cdot 1) = 3$, suy ra $A$ có dạng $9h + 3$, không thể là số chính phương.
- **Cách 2 (Xét số dư khi chia cho 5).** Áp dụng bổ đề $r^4 - 1$ chia hết cho $5$ với $r \in \{1, 2, 3, 4\}$: trong dãy từ $1$ đến $2016$ có $403$ số chia hết cho $5$ và $1613$ số không chia hết cho $5$. Mỗi số không chia hết cho $5$ thỏa mãn $b^{2016} = (b^4)^{504} \equiv 1 \pmod 5$. Suy ra $T_5(A) = T_5(1613) = 3$, nên $A$ có dạng $5h + 3$, không thể là số chính phương.
- **Cách 3 (Xét số dư khi chia cho 10).** Các số tận cùng là $0$ hoặc $5$ đóng góp $T_{10}(202 \cdot 5) = 0$. Trong $1613$ số còn lại có $806$ số lẻ (mũ $2016$ tận cùng bằng $1$) và $807$ số chẵn (mũ $2016$ tận cùng bằng $6$). Do đó $T_{10}(A) = T_{10}(806 \cdot 1 + 807 \cdot 6) = 8$, nên $A$ có tận cùng là $8$, không phải số chính phương.

*Nhận xét:* Các bạn có lời giải đúng gồm học sinh từ Phú Thọ, Hà Nội, Hưng Yên, Nghệ An, Sóc Trăng. — *NGUYỄN VIỆT HẢI*

---

### Bài T2/498
*Tìm các số tự nhiên $k, m, n$ thỏa mãn $2 \cdot k! = m! - 2 \cdot n!$ (với kí hiệu $n! = 1 \cdot 2 \cdot 3 \dots n$; $0! = 1$).*

**Lời giải.** Từ phương trình ta có $2(k! + n!) = m!$, suy ra $k \le n < m$ hoặc $n \le k < m$.
- Nếu $k = n$: $4 \cdot k! = m! \Leftrightarrow 4 = (k + 1)(k + 2) \dots m$. Thử $k + 1 \in \{1, 2, 4\}$: chỉ có $k = 3 \Rightarrow m = 4$, cho nghiệm $(3; 3; 4)$.
- Giả sử $k < n$: $2k!\bigl[1 + (k + 1)(k + 2)\dots n\bigr] = m! \Leftrightarrow 2 + 2(k + 1)(k + 2)\dots n = (k + 1)(k + 2)\dots m$ $(*)$. Vế phải chia hết cho $k + 1$ và $n$ nên $2$ chia hết cho $k + 1$ và $n$, suy ra $k + 1 = n = 2 \Rightarrow k = 1, n = 2, m = 3$. Nghiệm $(1; 2; 3)$.
- Trường hợp $k > n$ tương tự, cho nghiệm $(2; 1; 3)$.

Vậy các bộ số $(k; n; m)$ thỏa mãn là $(1; 2; 3)$, $(2; 1; 3)$, $(3; 3; 4)$. — *NGUYỄN THỊ TRƯỜNG*

---

### Bài T3/498
*Tìm nghiệm nguyên $(x; y)$ của phương trình $(y - \sqrt{y^2 + 2})\sqrt{x} + \sqrt{4 + 2x} = 2$ $(1)$.*

**Lời giải.** Điều kiện $x \ge 0$.
- Với $x = 0$: vế trái bằng $2$, thỏa mãn với mọi $y \in \mathbb{Z}$.
- Với $x > 0$: chuyển vế và bình phương hai lần:
$$\sqrt{x}y + \sqrt{4 + 2x} = 2 + \sqrt{y^2 + 2}\sqrt{x} \Rightarrow y\sqrt{4 + 2x} = 2\sqrt{y^2 + 2} \Rightarrow y^2(4 + 2x) = 4(y^2 + 2) \Leftrightarrow xy^2 = 4.$$
Vì $x, y \in \mathbb{Z}$ nên $y^2 \in \{1, 4\}$. Thử lại vào $(1)$ chỉ nhận $(x; y) = (4; 1)$ và $(1; 2)$.

Vậy các nghiệm nguyên là $(0; t)$ ($t \in \mathbb{Z}$), $(1; 2)$, $(4; 1)$. — *PHẠM THỊ BẠCH NGỌC*

---

### Bài T4/498
*Cho tam giác $ABC$ có các góc thỏa mãn $\widehat{A} : \widehat{B} : \widehat{C} = 8 : 3 : 1$. $AD$ là phân giác của góc $A$ ($D \in BC$). Biết $\dfrac{1}{BD^2} + \dfrac{1}{BC^2} = \dfrac{4}{3}$. Tính độ dài đoạn thẳng $AD$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/502/figures/fig-07-t4.svg' | relative_url }}" alt="Hình vẽ giải Bài T4/498">
  <figcaption>Hình Bài T4/498</figcaption>
</figure>

**Lời giải.** Từ tỉ số các góc suy ra $\widehat{A} = 120^\circ$, $\widehat{B} = 45^\circ$, $\widehat{C} = 15^\circ$.

Hạ $BH \perp AC$ tại $H$ và kẻ $BE \perp BC$ ($E \in AC$). Ta có $\widehat{BAH} = \widehat{BAD} = \widehat{DAC} = 60^\circ$, $\widehat{ABE} = 90^\circ - \widehat{ABC} = 45^\circ$. Suy ra $\triangle ABE = \triangle ABD$ (g.c.g), dẫn đến $AE = AD$, $BD = BE$. Từ giả thiết:
$$\frac{1}{BE^2} + \frac{1}{BC^2} = \frac{4}{3} \Leftrightarrow \frac{1}{BH^2} = \frac{4}{3} \Rightarrow BH = \frac{\sqrt{3}}{2}.$$

Tam giác $ABH$ vuông tại $H$ có $\widehat{BAH} = 60^\circ$ nên $AB = BH \cdot \frac{2}{\sqrt{3}} = 1$. Hạ $EK \perp AB$ tại $K$, ta có:
$$\frac{AB}{EK} = \frac{BK}{EK} + \frac{AK}{EK} = \cot 45^\circ + \cot 60^\circ = 1 + \frac{\sqrt{3}}{3} \Rightarrow EK = \frac{3 - \sqrt{3}}{2}.$$

Vậy $AD = AE = \dfrac{2S_{ABE}}{BH} = \dfrac{EK \cdot AB}{BH} = \sqrt{3} - 1$. — *NGUYỄN THANH HỒNG*

---

### Bài T5/498
*Giải phương trình: $2x^3 + 20 = 9x\sqrt[3]{x^3 - 7}$.*

**Lời giải.** Lập phương hai vế và đặt $t = x^3$, ta được:
$$8t^3 - 489t^2 + 7503t + 8000 = 0 \Leftrightarrow (t + 1)(8t^2 - 497t + 8000) = 0.$$
Vì $\Delta = 497^2 - 32 \cdot 8000 = -8991 < 0$ nên phương trình chỉ có nghiệm $t = -1 \Leftrightarrow x = -1$.

*Nhận xét:* Có thể viết phương trình thành $x^3 + (\sqrt[3]{x^3 - 7})^3 + 3^3 = 3 \cdot 3 \cdot x\sqrt[3]{x^3 - 7}$ rồi dùng hằng đẳng thức $a^3 + b^3 + c^3 = 3abc$. — *NGUYỄN ANH DŨNG*

---

### Bài T6/498
*Giải hệ phương trình:*
$$\begin{cases} \sqrt{2(x^2 + 4y^2 - 8)} = \left(\sqrt{y^2 + x - 3} + 1 - y\right)\left(\sqrt{y^2 + x - 3} + 1 + y\right) & (1) \\ 2\sqrt[4]{y^4 + 5} = x. & (2) \end{cases}$$

**Lời giải.** Điều kiện: $x^2 + 4y^2 - 8 \ge 0$, $y^2 + x - 3 \ge 0$. Vế phải của $(1)$ bằng $x - 2 + 2\sqrt{y^2 + x - 3}$. Áp dụng BĐT Bunyakovsky:
$$x - 2 + 2\sqrt{y^2 + x - 3} \le \sqrt{2\bigl[(x - 2)^2 + 4(y^2 + x - 3)\bigr]} = \sqrt{2(x^2 + 4y^2 - 8)}.$$
Dấu "$=$" xảy ra khi $x - 2 = 2\sqrt{y^2 + x - 3} \Leftrightarrow \begin{cases} (x - 4)^2 = 4y^2 \\ x \ge 2. \end{cases}$

Thay vào $(2)$ được $x^4 - (x - 4)^4 = 80$. Đặt $t = x - 2 \Rightarrow (t + 2)^4 - (t - 2)^4 = 80 \Leftrightarrow t^3 + 4t - 5 = 0 \Leftrightarrow t = 1 \Rightarrow x = 3 \Rightarrow y = \pm\frac{1}{2}$.

Vậy hệ có hai nghiệm $\left(3; \dfrac{1}{2}\right)$ và $\left(3; -\dfrac{1}{2}\right)$. — *TRẦN HỮU NAM*

---

### Bài T7/498
*Giải phương trình:*
$$\sqrt{1 + 2\log_{16} x^2} + \sqrt{4 - \frac{3}{4}\log_8 x^4} + \frac{\log_2 x^2 - 3}{\log_2^2 x - \dfrac{2}{3}\log_2 x^3 + 2} = 0.$$

**Lời giải.** Điều kiện $\frac{1}{2} \le x \le 16$. Đặt $t = \log_2 x \in [-1; 4]$, phương trình trở thành:
$$\sqrt{1 + t} + \sqrt{4 - t} + \frac{2t - 3}{t^2 - 2t + 2} = 0 \Leftrightarrow (2t - 3)\left(\frac{1}{\sqrt{1 + t} - \sqrt{4 - t}} + \frac{1}{t^2 - 2t + 2}\right) = 0.$$
- Trường hợp $t = \frac{3}{2} \Rightarrow x = 2\sqrt{2}$ (thỏa mãn).
- Trường hợp $\sqrt{1 + t} - \sqrt{4 - t} = -t^2 + 2t - 2 \le -1$: biến đổi dẫn đến $-1 \le t \le 0$ đồng thời $0 \le t \le 1$, suy ra $t = 0$ (thử lại không thỏa mãn).

Vậy phương trình có nghiệm duy nhất $x = 2\sqrt{2}$. — *NGUYỄN VĂN MẬU*

---

### Bài T8/498
*Cho tam giác $ABC$ ($AB < AC$) có điểm $A$ thay đổi và hai điểm $B, C$ cố định nằm trên đường tròn $(O)$ cố định, hai điểm $A$ và $O$ luôn nằm về cùng một phía so với đường thẳng $BC$. Đường tròn $(O')$ tiếp xúc với đường tròn $(O)$ tại điểm $T$ ($T$ nằm bên ngoài tam giác $ABC$) và tiếp xúc với các cạnh $AB, AC$ lần lượt tại $P, Q$. Đường thẳng $PQ$ cắt đường thẳng $BC$ tại $R$. Các đường thẳng $TB, TC$ cắt đường tròn $(O')$ lần lượt tại $E, F$ ($E \ne T, F \ne T$). Chứng minh rằng: a) $EF \parallel BC$; b) Đường thẳng $RT$ luôn đi qua một điểm cố định khi $A$ thay đổi.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/502/figures/fig-07-t8.svg' | relative_url }}" alt="Hình vẽ giải Bài T8/498">
  <figcaption>Hình Bài T8/498</figcaption>
</figure>

**Lời giải.**
- **a)** Xét phép vị tự $\mathcal{H}$ tâm $T$ biến $(O')$ thành $(O)$, khi đó $\mathcal{H}: E \mapsto B, F \mapsto C \Rightarrow EF \parallel BC$.
- **b)** Áp dụng định lý Menelaus cho $\triangle ABC$ với cát tuyến $RPQ$ (chú ý $AP = AQ$): $\frac{RB}{RC} = \frac{PB}{QC}$. Mặt khác, do $EF \parallel BC$ nên $\frac{BP^2}{CQ^2} = \frac{BE \cdot BT}{CF \cdot CT} = \frac{BT^2}{CT^2} \Rightarrow \frac{BP}{CQ} = \frac{BT}{CT}$. Suy ra $\frac{RB}{RC} = \frac{TB}{TC}$, dẫn đến $TR$ là phân giác ngoài của $\widehat{BTC}$, nên $RT$ luôn đi qua điểm chính giữa cung $\overparen{BTC}$ cố định. — *HỒ QUANG VINH*

---

### Bài T9/498
*Cho $a, b, c > 0$ thỏa mãn $a + b + c + 2 = abc$. Chứng minh rằng:*
$$\frac{a + 2}{\sqrt{6(a^2 + 2)}} + \frac{b + 2}{\sqrt{6(b^2 + 2)}} + \frac{c + 2}{\sqrt{6(c^2 + 2)}} \le 2.$$

**Lời giải.** Từ giả thiết $a + b + c + 2 = abc$ suy ra $\frac{1}{a + 1} + \frac{1}{b + 1} + \frac{1}{c + 1} = 1$.

Áp dụng BĐT Cauchy: $6(a^2 + 2) = 4a^2 + 2(a^2 + 4) + 4 \ge 4a^2 + 8a + 4 = 4(a + 1)^2$. Do đó:
$$\frac{a + 2}{\sqrt{6(a^2 + 2)}} \le \frac{a + 2}{2(a + 1)} = \frac{1}{2} + \frac{1}{2(a + 1)}.$$
Cộng ba bất đẳng thức tương tự, vế trái $\le \frac{3}{2} + \frac{1}{2}\left(\frac{1}{a + 1} + \frac{1}{b + 1} + \frac{1}{c + 1}\right) = 2$. Đẳng thức xảy ra khi $a = b = c = 2$. — *NGUYỄN MINH ĐỨC*

---

### Bài T10/498
*a) Cho $a_1, a_2 \in \mathbb{Q}$. Chứng minh rằng nếu với mọi số nguyên dương $m$, $a_1^m + a_2^m \in \mathbb{Z}$ thì $a_1, a_2 \in \mathbb{Z}$. b) Bài toán còn đúng không nếu chỉ giả thiết $a_1, a_2 \in \mathbb{R}$?*

**Lời giải.**
- **a)** Nếu $a_1 = -a_2$ thì $2a_1^2 = k \in \mathbb{Z}$ và $2a_1^4 = \frac{k^2}{2} \in \mathbb{Z} \Rightarrow k$ chẵn $\Rightarrow a_1^2 \in \mathbb{Z} \Rightarrow a_1, a_2 \in \mathbb{Z}$. Nếu $a_1 \ne -a_2$, đặt $a_1 = \frac{x}{z}, a_2 = \frac{y}{z'}$ tối giản; từ $a_1 + a_2 \in \mathbb{Z}$ suy ra $z = z'$. Giả sử phản chứng $z > 1$ và $p$ là ước nguyên tố của $z$. Theo giả thiết $z^n \mid (x^n + y^n)$ với mọi $n \in \mathbb{Z}^+$. Dùng bổ đề LTE cho $p = 2$ ($2^m \le v_2(x^{2^m} + y^{2^m}) = 1$) và $p$ lẻ ($p^m \le v_p(x^{p^m} + y^{p^m}) = v_p(x + y) + m$) đều dẫn đến mâu thuẫn khi $m$ đủ lớn. Vậy $z = 1$.
- **b)** Không còn đúng: lấy $a_1 = 1 - \sqrt{2}$, $a_2 = 1 + \sqrt{2}$, dãy $S_m = a_1^m + a_2^m$ thỏa mãn $S_{m+2} - 2S_{m+1} - S_m = 0$ với $S_1 = 2, S_2 = 6 \Rightarrow S_m \in \mathbb{Z}$ mọi $m$. — *ĐẶNG HÙNG THẮNG*

---

### Bài T11/498
*Có một ghế băng có $5$ chỗ ngồi. Có $5$ người lần lượt đi đến và ngồi xuống ghế băng. Người đầu tiên ngồi vào một chỗ tùy ý. Mỗi người đến sau cố gắng chọn chỗ ngồi để không phải ngồi cạnh người đến trước, nếu không thể thì họ chọn một chỗ trống tùy ý để ngồi. Hỏi có bao nhiêu khả năng sắp xếp chỗ ngồi phù hợp với qui tắc như vậy?*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/502/figures/fig-07-t11.svg' | relative_url }}" alt="Các cấu hình ghế ngồi của Bài T11/498">
  <figcaption>Sơ đồ Bài T11/498</figcaption>
</figure>

**Lời giải.** Kí hiệu $A$ là tập hợp các chỗ ngồi mà sau khi có $|A|$ người ngồi, những người đến sau buộc phải ngồi cạnh người đến trước. Ta có $|A| = 3$ hoặc $|A| = 2$:
1. Với $|A| = 3$: chỉ có $1$ cấu hình $\{1, 3, 5\}$, số cách xếp là $3! \cdot 2! = 12$.
2. Với $|A| = 2$: có $3$ cấu hình $\{1, 4\}, \{2, 4\}, \{2, 5\}$, mỗi cấu hình có $2! \cdot 3! = 12$ cách xếp.

Tổng cộng có $4 \cdot 12 = 48$ cách xếp chỗ có thể. — *VŨ ĐÌNH HÒA*

---

### Bài T12/498
*Cho tam giác $ABC$ có trung tuyến $m_a, m_b, m_c$ và cạnh $a, b, c$. Chứng minh rằng:*
$$(ab + bc + ca)\left(\frac{1}{a} + \frac{1}{b} + \frac{1}{c}\right) \ge 2\sqrt{3}(m_a + m_b + m_c).$$

**Lời giải** *(theo bạn Đinh Đoàn Xuân Phương, 11T, THPT chuyên Võ Nguyên Giáp, Quảng Bình).* Sử dụng ba bổ đề: BĐT Schur, BĐT $3\bigl[(a^3 + b^3 + c^3) + 2abc\bigr] \ge \frac{5}{2}\bigl[ab(a + b) + bc(b + c) + ca(c + a)\bigr]$ và BĐT Schwarz $\frac{a^2c^2}{b} + \frac{b^2c^2}{a} \ge (a + b)c^2$. Áp dụng BĐT Bunyakovsky:
$$\begin{aligned}
\bigl[2\sqrt{3}(m_a + m_b + m_c)\bigr]^2
&\le 3\left(\frac{1}{a} + \frac{1}{b} + \frac{1}{c}\right)\bigl[2ab(a + b) + 2bc(b + c) + 2ca(c + a) - a^3 - b^3 - c^3\bigr] \\
&\le \left(\frac{1}{a} + \frac{1}{b} + \frac{1}{c}\right)(ab + bc + ca)^2\left(\frac{1}{a} + \frac{1}{b} + \frac{1}{c}\right).
\end{aligned}$$
Khai căn hai vế được đpcm. Đẳng thức xảy ra khi $a = b = c$. — *NGUYỄN MINH HÀ*

---

### Bài L1/498
*Sóng cơ truyền trên một sợi dây đàn hồi dọc theo trục $Ox$. Vào thời điểm $t$, hình dạng sợi dây như hình bên ($u$ và $x$ tính bằng cm). $O$ là tâm sóng, $M$ là điểm trên dây có chiều chuyển động hướng lên. Khoảng cách giữa hai điểm $O$ và $M$ trên hình bằng bao nhiêu?*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/502/figures/fig-07-l1.svg' | relative_url }}" alt="Đồ thị sóng cơ Bài L1/498">
  <figcaption>Hình Bài L1/498</figcaption>
</figure>

**Lời giải.** Từ đồ thị ta có $\lambda = 40\text{ cm}$. Điểm $N$ có tọa độ $20\text{ cm}$ đang đi qua vị trí cân bằng theo chiều âm, còn điểm $M$ có tọa độ $-6\text{ cm}$ đang đi theo chiều dương. Ta có $\frac{2\pi\Delta x_{MN}}{\lambda} = \frac{5\pi}{6} \Rightarrow \Delta x_{MN} = \frac{50}{3}\text{ cm}$. Do đó $\Delta x_{OM} = \frac{110}{3}\text{ cm}$. Khoảng cách giữa hai điểm $O$ và $M$:
$$OM = \sqrt{6^2 + \left(\frac{110}{3}\right)^2} \approx 37{,}2\text{ cm}.$$

*NGUYỄN XUÂN QUANG*

---

### Bài L2/498
*Hai mạch dao động điện từ $LC$ lí tưởng đang có dao động điện từ tự do với các cường độ dòng điện tức thời $i_1, i_2$ biểu diễn như hình vẽ. Tổng điện tích của hai tụ điện trong hai mạch ở cùng một thời điểm có giá trị lớn nhất bằng bao nhiêu?*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/502/figures/fig-07-l2.svg' | relative_url }}" alt="Đồ thị cường độ dòng điện i1 và i2 Bài L2/498">
  <figcaption>Hình Bài L2/498</figcaption>
</figure>

**Lời giải.** Từ đồ thị ta có:
$$\begin{cases} i_1 = 8 \cdot 10^{-3}\cos\!\left(2000\pi t - \dfrac{\pi}{2}\right)\text{ (A)} \\ i_2 = 6 \cdot 10^{-3}\cos(2000\pi t + \pi)\text{ (A)} \end{cases} \Rightarrow \begin{cases} q_1 = \dfrac{8 \cdot 10^{-3}}{2000\pi}\cos(2000\pi t - \pi)\text{ (C)} \\ q_2 = \dfrac{6 \cdot 10^{-3}}{2000\pi}\cos\!\left(2000\pi t + \dfrac{\pi}{2}\right)\text{ (C)}. \end{cases}$$

Vì $q_1, q_2$ vuông pha nhau nên:
$$\max(q_1 + q_2) = Q_0 = \sqrt{Q_{01}^2 + Q_{02}^2} = \frac{5}{\pi} \cdot 10^{-6}\text{ C} = \frac{5}{\pi}\ \mu\text{C}.$$

*ĐINH THỊ THÁI QUỲNH*
