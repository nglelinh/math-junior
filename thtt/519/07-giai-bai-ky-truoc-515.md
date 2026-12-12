---
layout: thtt_article
title: "Giải bài kỳ trước (Bài T1/515 – T12/515, L1/515 – L2/515)"
slug: "07-giai-bai-ky-truoc-515"
section: "Giải bài kỳ trước"
author: "Nhiều tác giả"
issue: 519
month: 9
year: 2020
magazine_pages: "25–33"
pages: "25–33"
lang: vi
permalink: /thtt/519/07-giai-bai-ky-truoc-515/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/519/photos/sec-giai-bai-ky-truoc.webp' | relative_url }}" alt="Chuyên mục Giải bài kỳ trước">
</figure>

### Bài T1/515

**Đề bài.** Hai nhà ga $A$ và $B$ cách nhau $999\,\text{km}$. Những cột cây số dọc theo đường sắt nối liền $A$ và $B$ ghi khoảng cách đến $A$ và $B$ theo dạng $0/999;\; 1/998;\; 2/997;\; \dots;\; 999/0$. Hỏi trong các cột trên có bao nhiêu cột chỉ chứa đúng hai chữ số khác nhau?

**Lời giải.** Gọi hai số ghi trên một cột là $a/b$ với $a, b \in \{0, 1, \dots, 999\}$ và $a + b = 999$ (không viết chữ số $0$ ở đầu).
- **Trường hợp $a$ hoặc $b$ có $1$ hoặc $2$ chữ số:**
  Với $a < b$, có $4$ cột thỏa mãn là $0/999;\; 9/990;\; 90/909;\; 99/900$. Đổi vai trò $a > b$ có thêm $4$ cột nữa.
- **Trường hợp cả $a$ và $b$ đều có $3$ chữ số** (chỉ dùng hai chữ số khác nhau $x, y > 0$):
  1) $a = \overline{xxx}$ và $b = \overline{yyy}$ với $x + y = 9$: chọn $x \in \{1, \dots, 8\}$ có $8$ trường hợp.
  2) $a$ chứa cả $x$ và $y$, khi đó $a$ có một trong các dạng $\overline{xxy},\; \overline{xyx},\; \overline{xyy}$ với $x + y = 9$: chọn $x \in \{1, \dots, 8\}$ có $3 \times 8 = 24$ trường hợp.

Tổng cộng có $4 + 4 + 8 + 24 = 40$ cột thỏa mãn.

*Nhận xét (Nguyễn Việt Hải):* Cần xét riêng trường hợp $a, b$ có 1 hoặc 2 chữ số. Bạn Nguyễn Thái Hoàng Anh (6B, THCS Lý Nhật Quang, Nghệ An) giải đúng bài này.

---

### Bài T2/515

**Đề bài.** Cho tam giác $ABC$ có cạnh $BC$ cố định, đỉnh $A$ di động. Kẻ phân giác $AD$ của tam giác. Qua $C$ kẻ đường thẳng vuông góc với $AD$ tại $N$. Gọi $M$ là trung điểm $AC$. Chứng minh rằng khi $A$ di động thì $MN$ luôn đi qua một điểm cố định.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/519/figures/fig-07-t2-515.svg' | relative_url }}" alt="Hình vẽ Bài T2/515 theo hai cách giải">
  <figcaption>Hình vẽ Bài T2/515 (Cách 1 bên trái, Cách 2 bên phải).</figcaption>
</figure>

**Lời giải.** Gọi $O$ là trung điểm cố định của $BC$.
- Nếu $AB = AC$: $\triangle ABC$ cân nên $N \equiv D \equiv O$, suy ra $MN$ đi qua $O$.
- Nếu $AB < AC$ (trường hợp $AB > AC$ tương tự):
  - **Cách 1:** Gọi $K = CN \cap AB$. Trong $\triangle ACK$, $AN$ vừa là phân giác vừa là đường cao nên $\triangle ACK$ cân tại $A$ và $NC = NK$. Trong $\triangle CAK$ có $MC = MA, NC = NK$ nên $MN \parallel AK$. Trong $\triangle ABC$ có $MC = MA, OB = OC$ nên $MO \parallel AB \equiv AK$. Theo tiên đề Euclid, $M, O, N$ thẳng hàng.
  - **Cách 2:** Trong tam giác vuông $ANC$, trung tuyến $NM = MA = MC$, nên $\triangle AMN$ cân tại $M \implies \widehat{MAN} = \widehat{MNA}$. Do $AD$ là phân giác nên $\widehat{BAN} = \widehat{MAN} = \widehat{MNA}$, suy ra $MN \parallel AB$. Mặt khác $MO \parallel AB$ (đường trung bình $\triangle ABC$), nên $M, O, N$ thẳng hàng.

Vậy $MN$ luôn đi qua trung điểm $O$ cố định của $BC$.

*Nhận xét (Phạm Thị Bạch Ngọc):* Đa số bạn đọc giải theo một trong hai cách trên; nhiều học sinh tại Hà Nội, Vĩnh Phúc, Sóc Trăng, Phú Thọ, Hà Tĩnh, Quảng Trị, Hưng Yên, Nghệ An có lời giải tốt.

---

### Bài T3/515

**Đề bài.** Cho các số nguyên dương $a, b$ thỏa mãn $(a, 6) = 1$ và $a + b \vdots 3$. Giả sử $p, q$ là các số nguyên tố sao cho $pq + a$ và $bp + q$ cũng là các số nguyên tố. Chứng minh rằng $a + 6$ là số nguyên tố.

**Lời giải.** Vì $pq + a$ là số nguyên tố lớn hơn $2$ nên $pq + a$ lẻ. Từ $(a, 6) = 1$ suy ra $a$ lẻ và $3 \nmid a$, do đó $pq$ chẵn.
Do $3 \nmid a$ và $a + b \vdots 3$, trong hai số $a, b$ có một số chia $3$ dư $1$ và một số chia $3$ dư $2$, nên $ab \equiv 2 \pmod{3} \implies ab + 1 \vdots 3$.
Giả sử $3 \nmid pq$, khi đó $p^2 - 1 \vdots 3$ và $q^2 - 1 \vdots 3$. Ta có:
$$(pq + a)(bp + q) = bp^2q + pq^2 + abp + aq = bq(p^2 - 1) + p(q^2 - 1) + (a + b)q + p(ab + 1) \vdots 3,$$
mâu thuẫn vì $pq + a$ và $bp + q$ đều là số nguyên tố lớn hơn $3$.
Do đó $pq \vdots 3$. Vì $p, q$ nguyên tố, $pq$ chẵn và $pq \vdots 3$ nên $\{p, q\} = \{2, 3\} \implies pq = 6$. Vậy $a + 6 = a + pq$ là số nguyên tố.

*Nhận xét (Nguyễn Anh Dũng):* Mấu chốt là chứng minh $pq$ chẵn và chia hết cho $3$ để suy ra $pq = 6$. Nhiều bạn đọc trên cả nước đã có lời giải tốt.

---

### Bài T4/515

**Đề bài.** Cho đường tròn $(O, R)$. Từ điểm $A$ ngoài đường tròn kẻ hai tiếp tuyến $AB, AC$ ($B, C$ là tiếp điểm) và cát tuyến $ADE$ ($D$ nằm giữa $A$ và $E$). $BC$ cắt $OA$ tại $H$. Từ $H$ kẻ đường thẳng song song với $BE$ cắt $AB$ tại $K$. Chứng minh rằng $BD$ đi qua trung điểm của $HK$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/519/figures/fig-07-t4-515.svg' | relative_url }}" alt="Hình vẽ Bài T4/515 theo hai cách giải">
  <figcaption>Hình vẽ Bài T4/515 (Cách 1 bên trái, Cách 2 bên phải).</figcaption>
</figure>

**Lời giải.**
- **Cách 1:** Gọi $I = HK \cap BD$. Ta có $\widehat{BHI} = \widehat{HBE}$ (so le trong) và $\widehat{HBE} = \widehat{CDE}$ (cùng chắn cung $EC$), nên $\widehat{BHI} = \widehat{EDC}$. Lại có $\widehat{HBI} = \widehat{CED}$ (cùng chắn cung $CD$), suy ra $\triangle BHI \sim \triangle EDC$ (g.g), dẫn tới:
  $$\frac{HI}{BI} = \frac{CD}{CE}. \quad (1)$$
  Tương tự, $\triangle BKI \sim \triangle EDB$ (g.g) $\implies \dfrac{KI}{BI} = \dfrac{BD}{BE}$ $(2)$.
  Mặt khác, $\triangle ABD \sim \triangle AEB$ (g.g) $\implies \dfrac{BD}{BE} = \dfrac{AB}{AE}$ $(3)$ và $\triangle ADC \sim \triangle ACE$ (g.g) $\implies \dfrac{CD}{CE} = \dfrac{AC}{AE}$ $(4)$.
  Vì $AB = AC$, từ $(3)$ và $(4)$ suy ra $\dfrac{BD}{BE} = \dfrac{CD}{CE}$ $(5)$.
  Kết hợp $(1), (2), (5)$ ta có $\dfrac{HI}{BI} = \dfrac{KI}{BI} \implies HI = KI$, tức $I$ là trung điểm $HK$.

- **Cách 2** *(theo bạn Đỗ Ngọc Tiến, 7A3, THCS Lâm Thao, Phú Thọ)*: Gọi $I = HK \cap BD$, $J$ là trung điểm $DE$. Đường thẳng qua $D$ song song $AB$ cắt $BC, BE$ lần lượt tại $F, Q$. Đường thẳng $JF$ cắt $BD, AB$ tại $M, N$; $DN$ cắt $EB$ tại $P$.
  Năm điểm $A, B, J, O, C$ cùng thuộc đường tròn đường kính $OA$, nên $\widehat{JAB} = \widehat{JCB}$ và $\widehat{JAB} = \widehat{JDQ}$ (đồng vị) $\implies \widehat{JDF} = \widehat{JCF}$, suy ra $JFDC$ nội tiếp.
  Do đó $\widehat{JFC} = \widehat{JDC} = \widehat{EBC} \implies JF \parallel BE$.
  Vì $J$ là trung điểm $DE$ nên $F, N$ là trung điểm $DQ, PD \implies PQ = 2NF$, lại có $BN \parallel DQ$ nên $B$ là trung điểm $PQ$. Theo hệ quả định lý Thales trong $\triangle DPQ$ ($FN \parallel PQ$) có $M$ là trung điểm $FN$; áp dụng tiếp cho $\triangle BHK$ ($FN \parallel HK$) suy ra $I$ là trung điểm $HK$.

*Nhận xét (Nguyễn Thanh Hồng):* Biểu dương bạn Đỗ Ngọc Tiến và nhiều học sinh có lời giải tốt từ Phú Thọ, Sóc Trăng, Hà Nội, Thanh Hóa, Nghệ An.

---

### Bài T5/515

**Đề bài.** Giải hệ phương trình:
$$\begin{cases} x^3 + x(y + z)^2 = 26 \\ y^3 + y(z + x)^2 = 40 \\ z^3 + z(x + y)^2 = 54. \end{cases}$$

**Lời giải.** Rõ ràng $(x, y, z) \neq (0, 0, 0)$. Viết lại hệ:
$$\begin{cases} x(x^2 + y^2 + z^2) + 2xyz = 26 \quad (1) \\ y(x^2 + y^2 + z^2) + 2xyz = 40 \quad (2) \\ z(x^2 + y^2 + z^2) + 2xyz = 54. \quad (3) \end{cases}$$
Lấy $(1) + (3) - 2\cdot(2)$ ta được $(x + z - 2y)(x^2 + y^2 + z^2) = 0$.
Vì $x^2 + y^2 + z^2 > 0$, suy ra $y = \dfrac{x + z}{2}$. Thay vào phương trình thứ hai:
$$40 = y^3 + y(x + z)^2 = \left(\frac{x + z}{2}\right)^3 + \frac{x + z}{2}(x + z)^2 = \frac{5}{8}(x + z)^3 \implies x + z = 4,\; y = 2.$$
Thay $z = 4 - x$ và $y = 2$ vào phương trình thứ nhất:
$$x^3 + x(6 - x)^2 - 26 = 0 \iff 2(x^3 - 6x^2 + 18x - 13) = 0 \iff 2(x - 1)(x^2 - 5x + 13) = 0 \iff x = 1.$$
Suy ra $z = 3$. Vậy hệ có nghiệm duy nhất $(x; y; z) = (1; 2; 3)$.

*Nhận xét (Nguyễn Minh Đức):* Bài toán cơ bản, nhiều học sinh THCS trên cả nước gửi lời giải đúng.

---

### Bài T6/515

**Đề bài.** Giải phương trình $\sqrt{x^3 + x + 2} = x^4 - x^3 - 7x^2 - x + 10$.

**Lời giải.** Điều kiện: $x^3 + x + 2 = (x + 1)(x^2 - x + 2) \ge 0 \iff x \ge -1$ $(*)$.
Biến đổi phương trình:
$$x^3 + x + 2 + \sqrt{x^3 + x + 2} = (3 - x^2)^2 + (3 - x^2)$$
$$\iff (3 - x^2 - \sqrt{x^3 + x + 2})(4 - x^2 + \sqrt{x^3 + x + 2}) = 0.$$

- **TH1:** $3 - x^2 - \sqrt{x^3 + x + 2} = 0 \iff \begin{cases} -1 \le x \le \sqrt{3} \\ x^4 - x^3 - 6x^2 - x + 7 = 0 \quad (1) \end{cases}$.
  Phân tích $(1)$: $(x - 1)(x^3 - 6x - 7) = 0 \iff x = 1$ hoặc $g(x) = x^3 - 6x - 7 = 0$ $(2)$.
  Xét $g'(x) = 3x^2 - 6 = 0 \iff x = \pm\sqrt{2}$. Có $g(-\sqrt{2}) = 4\sqrt{2} - 7 < 0$, $g(\sqrt{2}) = -4\sqrt{2} - 7 < 0$, $g(\sqrt{3}) = -3\sqrt{3} - 7 < 0$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/519/figures/fig-07-t6-515-bbt.svg' | relative_url }}" alt="Bảng biến thiên của hàm g(x) = x^3 - 6x - 7">
  <figcaption>Bảng biến thiên của hàm số $g(x) = x^3 - 6x - 7$.</figcaption>
</figure>

  Từ bảng biến thiên, $(2)$ chỉ có một nghiệm duy nhất $x_0 > \sqrt{3}$ (loại). Vậy TH1 có nghiệm duy nhất $x = 1$.

- **TH2:** $4 - x^2 + \sqrt{x^3 + x + 2} = 0 \iff \begin{cases} x \ge 2 \\ x^4 - x^3 - 8x^2 - x + 14 = 0 \quad (3) \end{cases}$.
  Phương trình bậc bốn $(3)$ có hai nghiệm thực: $x_1 \approx 1{,}2911$ (loại) và $x_2 \approx 3{,}1795$ (thỏa mãn).

Vậy phương trình có hai nghiệm $x = 1$ và $x \approx 3{,}1795$.

*Nhận xét (Trần Hữu Nam):* Biểu dương các bạn Lê Đức Hạnh (Quảng Bình — tìm được công thức căn thức đúng của $x_2$), Phạm Bá Hoàng (Thừa Thiên Huế) và Ngô Văn Thông (Hà Tĩnh).

---

### Bài T7/515

**Đề bài.** Cho $x, y > 0$ thỏa mãn $x + y \le 6$. Tìm GTNN của $P = x^2(6 - x) + y^2(6 - y) + (x + y)\left(\dfrac{1}{xy} - xy\right)$.

**Lời giải.** Biến đổi:
$$P = 6(x^2 + y^2) - (x^3 + y^3 + x^2y + xy^2) + \left(\frac{1}{x} + \frac{1}{y}\right) = (x^2 + y^2)(6 - x - y) + \left(\frac{1}{x} + \frac{1}{y}\right).$$
Vì $x + y \le 6$ nên $6 - x - y \ge 0$, suy ra $P \ge \dfrac{1}{x} + \dfrac{1}{y}$.
Áp dụng bất đẳng thức AM–GM:
$$6\left(\frac{1}{x} + \frac{1}{y}\right) \ge (x + y)\left(\frac{1}{x} + \frac{1}{y}\right) \ge (2\sqrt{xy})\left(\frac{2}{\sqrt{xy}}\right) = 4 \implies P \ge \frac{2}{3}.$$
Dấu bằng xảy ra khi và chỉ khi $x = y = 3$.

*Nhận xét (Tạ Duy Phượng):* Có tới 54 bạn đọc từ nhiều tỉnh thành tham gia giải đúng bài này.

---

### Bài T8/515

**Đề bài.** Cho tam giác $ABC$ có tâm ngoại tiếp $O$ và tâm nội tiếp $I$. $D$ là giao điểm thứ hai của $AI$ với $(O)$. $P$ là giao điểm của $BC$ với đường thẳng qua $I$ vuông góc $AI$. $Q$ là điểm đối xứng của $I$ qua $O$. Chứng minh rằng $\widehat{PAQ} = \widehat{PDQ} = 90^\circ$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/519/figures/fig-07-t8-515.svg' | relative_url }}" alt="Hình vẽ Bài T8/515">
  <figcaption>Hình vẽ chứng minh $\widehat{PAQ} = \widehat{PDQ} = 90^\circ$ (Bài T8/515).</figcaption>
</figure>

**Lời giải.** Gọi $M, N$ là giao điểm thứ hai của $PA, PD$ với $(O)$; $H, K$ là hình chiếu của $O$ trên $PA, PD$.
Ta có $\widehat{PIB} = \widehat{AIB} - 90^\circ = \widehat{PCI} \implies \triangle PIB \sim \triangle PCI$ (g.g), suy ra:
$$PI^2 = PB \cdot PC = PA \cdot PM \implies \triangle PMI \sim \triangle PIA \text{ (c.g.c)} \implies IM \perp PA.$$
Vì $OH \perp MA$ và $\dfrac{\overline{HM}}{\overline{HA}} = -1 = \dfrac{\overline{OI}}{\overline{OQ}}$, theo định lý Thales đảo (hoặc vị tự/trung bình) suy ra $QA \perp PA$ $(1)$.
Tương tự, $PI^2 = \overline{PA}\cdot\overline{PM} = \overline{PD}\cdot\overline{PN} \implies \triangle PNI \sim \triangle PID \implies IN \perp PD$. Kết hợp $OK \perp ND$ và $\dfrac{\overline{KN}}{\overline{KD}} = -1 = \dfrac{\overline{OI}}{\overline{OQ}}$ suy ra $QD \perp PD$ $(2)$.
Từ $(1)$ và $(2)$ suy ra $\widehat{PAQ} = \widehat{PDQ} = 90^\circ$.

*Nhận xét (Hồ Quang Vinh):* Nhiều bạn đọc từ các trường THPT chuyên trên cả nước gửi lời giải tốt.

---

### Bài T9/515

**Đề bài.** Tìm giới hạn $\lim_{n \to +\infty} \dfrac{\lfloor\sqrt[3]{1}\rfloor + \lfloor\sqrt[3]{2}\rfloor + \dots + \lfloor\sqrt[3]{n^3 + 3n^2 + 3n}\rfloor}{n^4}$.

**Lời giải.** Với mỗi $k \in \mathbb{N}^*$, vì $k^3 \le m \le (k + 1)^3 - 1$ có đúng $(k + 1)^3 - k^3 = 3k^2 + 3k + 1$ số nguyên $m$ và với mọi $m$ đó ta có $\lfloor\sqrt[3]{m}\rfloor = k$, nên tổng tử số là:
$$S_n = \sum_{k=1}^{n} k(3k^2 + 3k + 1) = 3\sum_{k=1}^{n} k^3 + 3\sum_{k=1}^{n} k^2 + \sum_{k=1}^{n} k$$
$$= \frac{3n^2(n + 1)^2}{4} + \frac{3n(n + 1)(2n + 1)}{6} + \frac{n(n + 1)}{2}.$$
Do đó:
$$\lim_{n \to +\infty} \frac{S_n}{n^4} = \frac{3}{4}.$$

*Nhận xét (Nguyễn Văn Mậu):* Đa số bạn đọc giải đúng theo hướng phân nhóm theo giá trị phần nguyên; một số bạn đếm nhầm số hạng dẫn tới sai kết quả.

---

### Bài T10/515

**Đề bài.** Cho số nguyên dương $n$ sao cho $6n + 1$ và $20n + 1$ đều là các số chính phương. Chứng minh rằng $58n + 11$ là hợp số.

**Lời giải** *(của bạn Nguyễn Huy Hoàng, 11T, THPT chuyên Lê Quý Đôn, Bình Định)*:
Giải bài toán tổng quát với $m = 2n$: cho $3m + 1 = a^2$ và $10m + 1 = b^2$ ($a, b, m \in \mathbb{N}^*$), chứng minh $29m + 11$ là hợp số.
Ta có:
$$a^2b^2 = (3m + 1)(10m + 1) = 30m^2 + 13m + 1 = 29m^2 + 11m + (m + 1)^2 \quad (1)$$
$$\iff m(29m + 11) = (ab - m - 1)(ab + m + 1).$$
Giả sử trái lại $29m + 11$ là số nguyên tố. Khi đó $29m + 11 \mid (ab - m - 1)$ hoặc $29m + 11 \mid (ab + m + 1)$.
Trong cả hai trường hợp đều có $ab + m + 1 \ge 29m + 11 \implies ab \ge 28m + 10 \implies a^2b^2 \ge (28m + 10)^2$ $(2)$.
Từ $(1)$ và $(2)$ suy ra $30m^2 + 13m + 1 \ge (28m + 10)^2 \iff 754m^2 + 547m + 99 \le 0$, vô lý. Vậy $29m + 11$ (do đó $58n + 11$) là hợp số.

*Nhận xét (Đặng Hùng Thắng):* Biểu dương bạn Nguyễn Huy Hoàng cùng các học sinh tại Hà Tĩnh, Quảng Bình, Đồng Tháp.

---

### Bài T11/515

**Đề bài.** Cho hàm $g: [a, b] \to \mathbb{R}$ liên tục với $g(a) \le g(b)$ và $f: [a, b] \to [g(a), g(b)]$ là hàm tăng. Chứng minh rằng phương trình $f(x) = g(x)$ có nghiệm.

**Lời giải.** Sử dụng phương pháp chia đôi đoạn. Từ giả thiết, $g(a) \le f(a) \le f(b) \le g(b)$.
Đặt $a_0 = a, b_0 = b$. Tại bước thứ $n$, xét trung điểm $c_n = \dfrac{a_n + b_n}{2}$:
- Nếu $f(c_n) \le g(c_n)$ thì đặt $a_{n+1} = a_n,\; b_{n+1} = c_n$.
- Nếu $f(c_n) > g(c_n)$ thì đặt $a_{n+1} = c_n,\; b_{n+1} = b_n$.

Bằng quy nạp, thu được dãy đoạn lồng nhau $I_n = [a_n, b_n]$ có độ dài $b_n - a_n = \dfrac{b - a}{2^n} \to 0$ thỏa mãn $f(a_n) \ge g(a_n)$ và $f(b_n) \le g(b_n)$.
Do $(a_n)$ tăng bị chặn trên và $(b_n)$ giảm bị chặn dưới với $b_n - a_n \to 0$, tồn tại $c = \lim a_n = \lim b_n \in [a, b]$.
Ta có $g(a_n) \le f(a_n) \le f(c) \le f(b_n) \le g(b_n)$ (vì $f$ tăng và $a_n \le c \le b_n$).
Vì $g$ liên tục nên $\lim g(a_n) = \lim g(b_n) = g(c)$. Theo nguyên lý kẹp suy ra $f(c) = g(c)$.

*Nhận xét (Vũ Đình Hòa):* Lưu ý rằng $f$ chỉ giả thiết tăng, không bắt buộc liên tục nên không được dùng định lý giá trị trung gian trực tiếp cho $f - g$.

---

### Bài T12/515

**Đề bài.** Cho tam giác $ABC$ có tâm ngoại tiếp $O$ và trực tâm $H$. $S$ là tâm đường tròn ngoại tiếp tam giác $OBC$. $K, L$ lần lượt là điểm đối xứng của $S$ qua $AB, AC$. Chứng minh rằng $KL$ đi qua trung điểm của $OH$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/519/figures/fig-07-t12-515.svg' | relative_url }}" alt="Hình vẽ Bài T12/515">
  <figcaption>Hình vẽ Bài T12/515.</figcaption>
</figure>

**Lời giải** *(theo bạn Nguyễn Duy Phước, 11T, THPT chuyên Quốc học Huế)*:
Gọi $N$ là trung điểm $OH$; $X, Y$ là giao điểm thứ hai của $AB, AC$ với $(OBC)$; $Z, T$ là giao điểm của $SK, SL$ với $AB, AC$; $M$ là trung điểm $BC$.
Dùng góc định hướng theo modulo $\pi$:
$$(XO, AC) \equiv (XO, XB) + (AB, AC) \equiv (CO, CB) + \frac{1}{2}(\overrightarrow{OB}, \overrightarrow{OC}) \equiv (CO, CM) + (OM, OC) \equiv (OM, CM) \equiv \frac{\pi}{2} \pmod{\pi}.$$
Suy ra $XO \perp AC$, mà $BH \perp AC$ nên $XO \parallel BH$.
Chú ý $Z, N$ lần lượt là trung điểm $XB$ (do $SX = SB$ và $SZ \perp AB$) và $OH$, suy ra $ZN \parallel BH$. Kết hợp $ST \perp AC$ (tức $ST \parallel BH$) ta được $ZN \parallel ST \equiv SL$ $(1)$.
Tương tự $TN \parallel SZ$ $(2)$, nên $SZNT$ là hình bình hành $(3)$.
Vì $Z, T$ là trung điểm $SK, SL$ nên:
$$\frac{\overline{ZN}}{\overline{SL}} = \frac{\overline{ZN}}{2\overline{ST}} = \frac{1}{2} = \frac{\overline{KZ}}{\overline{KS}}.$$
Suy ra $N \in KL$ và $N$ là trung điểm $KL$ (đpcm).

*Nhận xét (Nguyễn Minh Hà):* Có 10 bạn tham gia giải; bạn Ngô Văn Thông (Hà Tĩnh) trình bày hoàn toàn không phụ thuộc cấu hình hình vẽ.

---

### Bài L1/515

**Đề bài.** Một sóng ngang truyền trên sợi dây với tốc độ và biên độ không đổi, bước sóng $\lambda = 60\,\text{cm}$. Hai phần tử sóng $M, N$ có vị trí cân bằng cách nhau $\Delta x = 10\,\text{cm}$. Tại một thời điểm, li độ của $M, N$ đối nhau và khoảng cách giữa chúng là $d = 12{,}5\,\text{cm}$. Tìm biên độ sóng $A$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/519/figures/fig-07-l1-515.svg' | relative_url }}" alt="Đồ thị truyền sóng và vòng tròn lượng giác Bài L1/515">
  <figcaption>Mô tả truyền sóng và vòng tròn pha (Bài L1/515).</figcaption>
</figure>

**Lời giải.** Gọi $u_M = -u_N = a > 0$. Khoảng cách hai điểm $M, N$ thỏa mãn:
$$d^2 = \Delta x^2 + (2a)^2 \iff 12{,}5^2 = 10^2 + (2a)^2 \implies 2a = 7{,}5 \implies u_M = 3{,}75\,\text{cm}.$$
Độ lệch pha giữa $M$ và $N$:
$$\Delta\varphi = \frac{2\pi \Delta x}{\lambda} = \frac{2\pi \cdot 10}{60} = \frac{\pi}{3}.$$
Từ vòng tròn lượng giác (với $u_M = -u_N$ đối xứng qua trục hoành lệch nhau góc $\dfrac{\pi}{3}$), ta có $u_M = A\sin\dfrac{\pi}{6} = \dfrac{A}{2}$, suy ra:
$$A = 2u_M = 7{,}5\,\text{cm}.$$

*Nhận xét (Đinh Thị Thái Quỳnh):* Chúc mừng 5 bạn đọc tại Bạc Liêu, Hưng Yên, Đồng Tháp, Hà Nội và Cần Thơ có lời giải đúng.

---

### Bài L2/515

**Đề bài.** Điện năng từ trạm phát được truyền đi dưới điện áp $U_1 = 20\,\text{kV}$, hiệu suất truyền tải $H_1 = 80\%$. Với công suất truyền đi không đổi (hoặc theo công thức bài giải), muốn hiệu suất tăng lên $H_2 = 95\%$ thì cần tăng điện áp truyền đi đến bao nhiêu?

**Lời giải.** Ta có công thức hiệu suất:
$$H_1 = 1 - \frac{P_{\text{hp}1}}{P} = 1 - \frac{P^2 R}{U_1^2 P} = 1 - P\frac{R}{U_1^2} \implies 1 - H_1 = P\frac{R}{U_1^2}. \quad (1)$$
Tương tự với điện áp $U_2$:
$$1 - H_2 = P\frac{R}{U_2^2}. \quad (2)$$
Chia $(1)$ cho $(2)$:
$$\frac{1 - H_1}{1 - H_2} = \frac{U_2^2}{U_1^2} \implies U_2 = U_1\sqrt{\frac{1 - H_1}{1 - H_2}} = 20\sqrt{\frac{1 - 0{,}8}{1 - 0{,}95}} = 40\,\text{kV}.$$

*Nhận xét (Nguyễn Xuân Quang):* Bạn Phạm Hữu Đăng (10T1, THPT chuyên Nguyễn Quang Diêu, Đồng Tháp) có lời giải đúng.
