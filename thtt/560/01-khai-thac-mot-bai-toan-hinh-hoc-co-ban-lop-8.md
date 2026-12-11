---
layout: thtt_article
title: "Khai thác một bài toán hình học cơ bản lớp 8"
slug: "01-khai-thac-mot-bai-toan-hinh-hoc-co-ban-lop-8"
section: "Dành cho Trung học cơ sở"
author: "Lê Văn Tuấn (GV THCS Bạch Liêu, Yên Thành, Nghệ An) & Nguyễn Anh Tuấn (GV THCS Hòa Hiếu 2, TX. Thái Hòa, Nghệ An)"
issue: 560
month: 2
year: 2024
magazine_pages: "1–6"
lang: vi
permalink: /thtt/560/01-khai-thac-mot-bai-toan-hinh-hoc-co-ban-lop-8/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/560/photos/sec-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho Trung học cơ sở">
</figure>

Trong Tạp chí Toán học và Tuổi trẻ có bài toán sau:

*“Cho hình vuông $ABCD$ có cạnh $a$. Trên cạnh $AB, BC$ lần lượt lấy các điểm $M, N$ sao cho $\widehat{MDN} = 45^\circ$. Tìm vị trí của $M, N$ để độ dài đoạn thẳng $MN$ ngắn nhất”* (Bài T4/456, TH&TT, tháng 6/2015).

Để thuận tiện cho việc quan sát và so sánh, chúng tôi xin phép đưa ra hai lời giải như sau:

**Cách 1.** (Hình 1.1)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/560/figures/fig-01-h1-1.svg' | relative_url }}" alt="Hình 1.1 — Cách giải 1 cho bài toán T4/456">
  <figcaption>Hình 1.1</figcaption>
</figure>

Ta có:
$$\widehat{MDN} = 45^\circ \Rightarrow \widehat{MDN} = \widehat{ADM} + \widehat{NDC} = 45^\circ.$$

Trên tia đối của tia $CB$ lấy điểm $K$ sao cho $CK = AM$. Vì $AD = DC$ (cạnh hình vuông), $\widehat{DAM} = \widehat{DCK} = 90^\circ$ nên $\triangle DAM = \triangle DCK$ (c.g.c) suy ra:
$$\begin{cases} DK = DM \\ \widehat{KDC} = \widehat{MDA} \Rightarrow \widehat{KDM} = 90^\circ \Rightarrow \widehat{KDN} = \widehat{MDN} = 45^\circ \end{cases} \quad (1).$$

$\triangle KDN$ và $\triangle MDN$ có $DN$ chung, kết hợp với $(1)$ suy ra: $\triangle KDN = \triangle MDN$ (c.g.c) $\Rightarrow KN = MN$
$$\Rightarrow MN + BN + MB = (KC + CN) + BN + MB = (AM + MB) + (CN + NB) = 2a \text{ (không đổi).}$$

Đặt $MN = x$, $MB = y$, $BN = z$. Áp dụng bất đẳng thức $2(a^2 + b^2) \ge (a + b)^2$ và định lý Pythagore vào $\triangle BMN$ ta có:
$$2(y^2 + z^2) \ge (y + z)^2 \Rightarrow 2x^2 \ge (2a - x)^2 \Rightarrow \sqrt{2}\,x \ge 2a - x \Rightarrow x \ge \frac{2a}{1 + \sqrt{2}} = (2\sqrt{2} - 2)a.$$

Vậy $\min MN = (2\sqrt{2} - 2)a$ đạt được khi $y = z = \dfrac{x}{\sqrt{2}} = a(2 - \sqrt{2})$, khi đó $DM, DN$ thứ tự là phân giác của các góc $\widehat{ADB}, \widehat{CDB}$.

**Cách 2.** (Hình 1.2)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/560/figures/fig-01-h1-2.svg' | relative_url }}" alt="Hình 1.2 — Cách giải 2 cho bài toán T4/456">
  <figcaption>Hình 1.2</figcaption>
</figure>

Kẻ $DH \perp MN$ ($H \in MN$) và qua $D$ kẻ đường thẳng vuông góc với $DB$ cắt các tia $BA, BC$ lần lượt tại $E, F$. Khi đó ta có $\triangle BEF$ vuông cân tại $B$ và $CF = AE = a$, $DE = DF = a\sqrt{2}$.

Ta có $\widehat{FDN} + \widehat{DNF} = \widehat{FDN} + \widehat{EDM}$ (cùng bằng $135^\circ$) $\Rightarrow \widehat{DNF} = \widehat{EDM} \Rightarrow \triangle FDN \sim \triangle EMD$ (g.g)
$$\Rightarrow \frac{DN}{MD} = \frac{FN}{ED} \Rightarrow \frac{DN}{MD} = \frac{FN}{FD} \text{ (vì } ED = FD\text{)}$$
$$\Rightarrow \triangle NDM \sim \triangle NFD \text{ (c.g.c)} \Rightarrow \widehat{DNM} = \widehat{FND} \Rightarrow ND \text{ là tia phân giác của } \widehat{MDF} \Rightarrow NC = NH.$$

Tương tự: $DH = DA$. Suy ra:
$$MN = HN + HM = NC + AM = NF + ME - (CF + AE) = NF + ME - 2a \quad (1).$$

Ta có: $\triangle FDN \sim \triangle EMD \Rightarrow \dfrac{FD}{ME} = \dfrac{FN}{ED} \Rightarrow FN \cdot ME = FD \cdot ED = 2a^2$.

Áp dụng bất đẳng thức $(a + b)^2 \ge 4ab$ ta có:
$$(ME + NF)^2 \ge 4ME \cdot NF = 8a^2 \Rightarrow ME + NF \ge 2a\sqrt{2} \quad (2).$$

Từ $(1)$ và $(2)$ suy ra $MN \ge 2a(\sqrt{2} - 1)$.

Vậy $\min MN = 2a(\sqrt{2} - 1)$, đạt được khi $ME = NF = a\sqrt{2}$.

**Nhận xét.**
- Cách 1 là lời giải trong Tạp chí. Đây là một lời giải hay và cũng khá quen thuộc đối với nhiều người.
- Cách 2 là lời giải mà chúng tôi đã tự tìm ra được trong quá trình tìm tòi khai thác của bài toán cơ bản sau đây:

### Khai thác từ bài toán cơ bản

**Bài toán 1.** *Cho tam giác $ABC$ cân tại $A$ có $O$ là trung điểm $BC$. Trên các cạnh $AB, AC$ lần lượt lấy các điểm $E, F$ sao cho góc $\widehat{EOF} = \widehat{ABC}$. Chứng minh rằng $\triangle BEO \sim \triangle COF$.*

**Lời giải.** (Hình 2)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/560/figures/fig-01-h2.svg' | relative_url }}" alt="Hình 2 — Bài toán 1">
  <figcaption>Hình 2</figcaption>
</figure>

Ta có:
$$\widehat{B} + \widehat{E}_1 + \widehat{O}_1 = \widehat{O}_1 + \widehat{O}_2 + \widehat{O}_3 \text{ (cùng bằng } 180^\circ\text{)}$$
$$\Rightarrow \widehat{B} + \widehat{E}_1 = \widehat{O}_2 + \widehat{O}_3 \Rightarrow \widehat{E}_1 = \widehat{O}_3 \text{ (vì } \widehat{B} = \widehat{O}_2\text{)}.$$

Xét $\triangle BEO$ và $\triangle COF$ có: $\widehat{E}_1 = \widehat{O}_3$ và $\widehat{B} = \widehat{C} \Rightarrow \triangle BEO \sim \triangle COF$ (g.g).

**Nhận xét 1.** Vì $\triangle BEO \sim \triangle COF \Rightarrow \dfrac{BE}{CO} = \dfrac{BO}{CF} \Rightarrow BE \cdot CF = OB \cdot OC = \dfrac{BC^2}{4}$ $(1)$.

Mặt khác: $(BE + CF)^2 - 4BE \cdot CF = (BE - CF)^2 \ge 0 \Rightarrow (BE + CF)^2 \ge 4BE \cdot CF$ $(2)$.

Từ $(1)$ và $(2)$ suy ra:
$$(BE + CF)^2 \ge BC^2 \Rightarrow BE + CF \ge BC \quad (*).$$
Đẳng thức xảy ra $BE = CF = \dfrac{BC}{2}$. Từ đó ta có bài toán sau:

**Bài toán 2.** *Cho tam giác $ABC$ cân tại $A$ có $O$ là trung điểm $BC$. Trên các cạnh $AB, AC$ lần lượt lấy các điểm $E, F$ sao cho góc $\widehat{EOF} = \widehat{ABC}$. Xác định vị trí của các điểm $E, F$ để tổng $BE + CF$ nhỏ nhất.*

**Nhận xét 2.** Ta có $AE + AF = (AB + AC) - (BE + CF)$ (xem hình 2), kết hợp với bất đẳng thức $(*)$ ta được $AE + AF \le (AB + AC) - BC$ (không đổi). Từ đó ta có bài toán sau:

**Bài toán 3.** *Cho tam giác $ABC$ cân tại $A$ có $O$ là trung điểm $BC$. Trên các cạnh $AB, AC$ lần lượt lấy các điểm $E, F$ sao cho góc $\widehat{EOF} = \widehat{ABC}$. Xác định vị trí của các điểm $E, F$ để tổng $AE + AF$ lớn nhất.*

**Nhận xét 3.** Vì $\triangle BEO \sim \triangle COF \Rightarrow \dfrac{BE}{CO} = \dfrac{OE}{OF} \Rightarrow \dfrac{BE}{BO} = \dfrac{OE}{OF}$ (vì $OB = OC$)
$$\Rightarrow \triangle BEO \sim \triangle OEF \text{ (c.g.c)} \Rightarrow \widehat{BEO} = \widehat{OEF}$$
nên $EO$ là phân giác của $\widehat{BEF}$. Tương tự $FO$ là phân giác của $\widehat{CFE}$.

Kẻ $OH, OK, OI$ lần lượt vuông góc với $AB, EF, AC$ ($H \in AB, K \in EF, I \in AC$) (xem hình 3). Khi đó ta có $EH = EK$, $FK = FI$ và các điểm $H, I$ cố định $\Rightarrow BH = CI$ (không đổi); $OH = OK = OI$ (không đổi).

Ta có:
$$EF = EK + KF = EH + FI = (BE + CF) - (BH + CI) = (BE + CF) - 2BH.$$
Kết hợp với bất đẳng thức $(*)$ suy ra $EF \ge BC - 2BH$ (không đổi).

Mặt khác: $\triangle OEF \sim \triangle BEO \Rightarrow \dfrac{OF}{BO} = \dfrac{EF}{EO} \Rightarrow OE \cdot OF = BO \cdot EF = \dfrac{BC \cdot EF}{2} \ge \dfrac{BC(BC - 2BH)}{2}$.

Từ đó ta có bài toán sau:

**Bài toán 4.** *Cho tam giác $ABC$ cân tại $A$ có $O$ là trung điểm $BC$. Trên các cạnh $AB, AC$ lần lượt lấy các điểm $E, F$ sao cho góc $\widehat{EOF} = \widehat{ABC}$. Xác định vị trí của các điểm $E, F$ để:*
a) *Độ dài đoạn thẳng $EF$ ngắn nhất.*
b) *Tích $OE \cdot OF$ nhỏ nhất.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/560/figures/fig-01-h3.svg' | relative_url }}" alt="Hình 3 — Các đường vuông góc OH, OK, OI">
  <figcaption>Hình 3</figcaption>
</figure>

**Nhận xét 4.** Vì $EK = EH$, $KF = FI$ nên ta có:
$$AE + AF + EF = AE + AF + EK + KF = AE + AF + EH + FI = AH + AI = 2AH \text{ (không đổi).}$$
Từ đó ta có bài toán sau:

**Bài toán 5.** *Cho tam giác $ABC$ cân tại $A$ có $O$ là trung điểm $BC$. Trên các cạnh $AB, AC$ lần lượt lấy các điểm $E, F$ sao cho góc $\widehat{EOF} = \widehat{ABC}$. Chứng minh rằng chu vi của tam giác $AEF$ không phụ thuộc vào vị trí của các điểm $E$ và $F$.*

**Nhận xét 5.** Vì $EF = (BE + CF) - 2BH \Rightarrow BC + BE + FC + EF = BC + 2(BE + CF) - 2BH$, kết hợp với bất đẳng thức $(*)$ ta có:
$$BC + BE + FC + EF \ge 3BC - 2BH.$$
Từ đó ta có bài toán sau:

**Bài toán 6.** *Cho tam giác $ABC$ cân tại $A$ có $O$ là trung điểm $BC$. Trên các cạnh $AB, AC$ lần lượt lấy các điểm $E, F$ sao cho góc $\widehat{EOF} = \widehat{ABC}$. Xác định vị trí của các điểm $E, F$ để chu vi tứ giác $BEFC$ nhỏ nhất.*

**Nhận xét 6.** Ta có: $OK = OH$ và $EF \ge BC - 2BH \Rightarrow S_{OEF} = \dfrac{1}{2}OK \cdot EF \ge \dfrac{1}{2}OH(BC - 2BH)$ $(3)$.

Mặt khác: $S_{BEFC} = 2S_{OEF} + S_{BOH} + S_{COI}$ $(4)$.

Từ $(3)$ và $(4)$ suy ra: $S_{BEFC} \ge OK(BC - 2BH) + S_{BOH} + S_{COI}$ $(5)$.

Lại có: $S_{AEF} = S_{ABC} - S_{BEFC}$ $(6)$.

Từ $(5)$ và $(6)$ suy ra:
$$S_{AEF} \le S_{ABC} - OK(BC - 2BH) - S_{BOH} - S_{COI} \text{ (không đổi)} \quad (7).$$
Từ đó ta có bài toán sau:

**Bài toán 7.** *Cho tam giác $ABC$ cân tại $A$ có $O$ là trung điểm $BC$. Trên các cạnh $AB, AC$ lần lượt lấy các điểm $E, F$ sao cho góc $\widehat{EOF} = \widehat{ABC}$. Xác định vị trí của các điểm $E, F$ để:*
a) *Diện tích tam giác $OEF$ nhỏ nhất.*
b) *Diện tích tứ giác $BEFC$ nhỏ nhất.*
c) *Diện tích tam giác $AEF$ lớn nhất.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/560/figures/fig-01-h4.svg' | relative_url }}" alt="Hình 4 — Tỉ số diện tích tam giác AEF và ABC">
  <figcaption>Hình 4</figcaption>
</figure>

**Nhận xét 7.** Ta có $\dfrac{AE}{AB} \cdot \dfrac{AF}{AC} = \dfrac{S_{AEF}}{S_{AFB}} \cdot \dfrac{S_{AFB}}{S_{ABC}} = \dfrac{S_{AEF}}{S_{ABC}}$ (xem hình 4) $\Rightarrow AE \cdot AF = \dfrac{AB \cdot AC \cdot S_{AEF}}{S_{ABC}}$, kết hợp với $(7)$ ta có:
$$AE \cdot AF \le AB \cdot AC \left(1 - \frac{OK(BC - BH - CI) - S_{BOH} - S_{COI}}{S_{ABC}}\right) \text{ (không đổi).}$$
Từ đó ta có bài toán:

**Bài toán 8.** *Cho tam giác $ABC$ cân tại $A$ có $O$ là trung điểm $BC$. Trên các cạnh $AB, AC$ lần lượt lấy các điểm $E, F$ sao cho góc $\widehat{EOF} = \widehat{ABC}$. Xác định vị trí của các điểm $E, F$ để tích $AE \cdot AF$ lớn nhất.*

**Nhận xét 8.** Kẻ $AM \perp EF$ ($M \in EF$), ta có $S_{AEF} = \dfrac{AM \cdot EF}{2} \Rightarrow AM = \dfrac{2S_{AEF}}{EF}$ (xem hình 5).

Ta lại có $S_{AEF} \le S_{ABC} - OK(BC - 2BH) - S_{BOH} - S_{COI}$ (theo nhận xét 6) và $EF \ge BC - 2BH$ (theo nhận xét 3). Từ đó suy ra:
$$AM \le \frac{S_{ABC} - OK(BC - 2BH) - S_{BOH} - S_{COI}}{BC - 2BH} \text{ (không đổi).}$$
Từ đó ta có bài toán sau:

**Bài toán 9.** *Cho tam giác $ABC$ cân tại $A$ có $O$ là trung điểm $BC$. Trên các cạnh $AB, AC$ lần lượt lấy các điểm $E, F$ sao cho góc $\widehat{EOF} = \widehat{ABC}$. Xác định vị trí của các điểm $E, F$ để khoảng cách từ điểm $A$ đến $EF$ lớn nhất.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/560/figures/fig-01-h5.svg' | relative_url }}" alt="Hình 5 — Đường cao AM hạ từ A xuống EF">
  <figcaption>Hình 5</figcaption>
</figure>

**Nhận xét 9.** Vì $OH = OK = OI$ nên $AB, AC, EF$ là các tiếp tuyến của đường tròn tâm $O$ bán kính $OH$ (xem hình 6). Từ đó ta có bài toán sau:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/560/figures/fig-01-h6.svg' | relative_url }}" alt="Hình 6 — Đường tròn tâm O tiếp xúc với AB, AC, EF">
  <figcaption>Hình 6</figcaption>
</figure>

**Bài toán 10** *(Trích đề thi vào lớp 10 THPT Hà Nội năm học 2009–2010).* *Cho đường tròn $(O; R)$ và điểm $A$ nằm bên ngoài đường tròn. Kẻ các tiếp tuyến $AB, AC$ và cát tuyến $ADE$ tới đường tròn ($B, C$ là hai tiếp điểm). Trên cung nhỏ $BC$ của đường tròn $(O; R)$ lấy điểm $K$ bất kì ($K$ khác $B, C$). Tiếp tuyến tại $K$ của đường tròn $(O; R)$ cắt $AB, AC$ theo thứ tự tại $P, Q$. Đường thẳng qua $O$ và vuông góc với $OA$ cắt các đường thẳng $AB, AC$ theo thứ tự tại $M, N$. Chứng minh rằng $PM + QN \ge MN$.*

**Bài 11** *(Đề tuyển sinh vào lớp 10 THPT chuyên Phan Bội Châu, Nghệ An, năm học 2008–2009).* *Cho tam giác $ABC$ cân tại $A$. Gọi $O$ là trung điểm của $BC$. Đường tròn $(O; R)$ tiếp xúc với $AB$ ở $E$, tiếp xúc với $AC$ ở $F$. Điểm $H$ chạy trên cung nhỏ $EF$ ($H$ khác $E, F$). Tiếp tuyến của đường tròn tại $H$ cắt $AB, AC$ lần lượt tại $M, N$. Xác định vị trí điểm $H$ sao cho diện tích tam giác $AMN$ lớn nhất.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/560/figures/fig-01-h7.svg' | relative_url }}" alt="Hình 7 — Trường hợp đặc biệt tam giác ABC vuông cân tại A">
  <figcaption>Hình 7</figcaption>
</figure>

**Nhận xét 10.** Chúng ta tiếp tục khai thác bài toán 1 bằng cách đặc biệt hóa góc $\widehat{A}$. Chẳng hạn:
- Nếu $\widehat{A} = 90^\circ$ và $AB = 2a$ thì tam giác $ABC$ vuông cân tại $A$ (xem hình 7). Khi đó ta có:
  $OB = a\sqrt{2}$; $BC = 2\sqrt{2}\,a$, $BH = CI = OH = OI = OK = a$. Khi đó:
  - $EF \ge BC - 2BH = 2a\sqrt{2} - 2a = 2a(\sqrt{2} - 1)$ (đây là kết quả của bài toán T4/456).
  - $AE + AF \le (AB + AC) - BC = 4a - 2a\sqrt{2}$.
  - $OE \cdot OF \ge 2a^2(2 - \sqrt{2})$.
  - $AE + AF + EF = 2a$.
  - $BC + BE + FC + EF \ge 3BC - 2BH = 6\sqrt{2}\,a - 2a$.
  - $S_{OEF} \ge \dfrac{1}{2}OH(BC - 2BH) = a^2(\sqrt{2} - 1)$.
  - $S_{BEFC} \ge OK(BC - 2BH) + S_{BOH} + S_{COI} = a^2(2\sqrt{2} - 1)$.
  - $S_{AEF} \le S_{ABC} - OK(BC - 2BH) - S_{BOH} - S_{COI} = a^2(3 - 2\sqrt{2})$.
  - $AE \cdot AF \le AB \cdot AC \left(1 - \dfrac{OK(BC - BH - CI) - S_{BOH} - S_{COI}}{S_{ABC}}\right) = (10 - 4\sqrt{2})a^2$.
  - $AM \le \dfrac{S_{ABC} - OK(BC - 2BH) - S_{BOH} - S_{COI}}{BC - 2BH} = \dfrac{(\sqrt{2} - 1)a}{2}$.

  Từ đây chúng ta có thể tạo ra được một chùm bài toán cực trị về hình vuông giống như bài T4/456 TH&TT, tháng 6/2015.
- Tương tự khi cho góc $\widehat{A}$ nhận một số giá trị đặc biệt như $\widehat{A} = 60^\circ$ hay $\widehat{A} = 120^\circ$ thì chúng ta cũng thu được các bài toán cực trị tương ứng.

**Nhận xét 11.** Vì $\triangle BEO \sim \triangle COF$ (theo bài toán 1) suy ra:
$$\frac{BE}{CO} = \frac{BO}{CF} \Rightarrow BE \cdot CF = BO \cdot CO.$$
Kết quả này hoàn toàn không phụ thuộc vào vị trí của điểm $O$ nằm trên cạnh $BC$.

- Nếu $O$ là điểm cố định thì ta có:
  $$(BE + CF)^2 \ge 4BE \cdot CF = 4BO \cdot CO \Rightarrow BE + CF \ge 2\sqrt{BO \cdot CO} \text{ (không đổi).}$$
  Từ đó ta có bài toán:

**Bài toán 12.** *Cho tam giác $ABC$ cân tại $A$ và một điểm $O$ cố định thuộc cạnh $BC$ ($O$ khác $B, C$). Trên các cạnh $AB, AC$ lần lượt lấy các điểm $E, F$ bất kì sao cho chúng không trùng với các đỉnh của tam giác và $\widehat{EOF} = \widehat{ABC}$. Xác định vị trí của các điểm $E, F$ để tổng $BE + CF$ đạt giá trị nhỏ nhất.*

- Nếu $O$ là một điểm bất kì thì ta có:
  $$BE \cdot CF = BO \cdot CO \le \left(\frac{BO + CO}{2}\right)^2 = \frac{BC^2}{4} \text{ (không đổi).}$$
  Từ đó ta có bài toán:

**Bài toán 13.** *Cho tam giác $ABC$ cân tại $A$. Trên các cạnh $AB, BC, AC$ lần lượt lấy các điểm $E, O, F$ bất kì sao cho chúng không trùng với các đỉnh của tam giác và $\widehat{EOF} = \widehat{ABC}$. Xác định vị trí của điểm $O$ trên cạnh $BC$ để tích $BE \cdot CF$ đạt giá trị lớn nhất.*

### Bài tập vận dụng

1. Cho tam giác $ABC$ đều có $O$ là trung điểm $BC$. Trên các cạnh $AB, AC$ lần lượt lấy các điểm $M, N$ sao cho góc $\widehat{MON} = 60^\circ$. Chứng minh rằng chu vi của tam giác $AMN$ không phụ thuộc vào vị trí của các điểm $M$ và $N$.
2. Cho $O$ là trung điểm đoạn $AB$. Trên cùng một nửa mặt phẳng có bờ là cạnh $AB$ vẽ tia $Ax, By$ cùng vuông góc với $AB$. Trên tia $Ax$ lấy điểm $C$ khác $A$. Qua $O$ vẽ đường thẳng vuông góc với $OC$ cắt $By$ tại $D$. Tìm vị trí điểm $C$ trên tia $Ax$ để diện tích tứ giác $ABDC$ nhỏ nhất.
3. Cho $\triangle ABC$ đều cố định và $M$ là trung điểm của $BC$. Hai điểm $E, F$ theo thứ tự di chuyển trên cạnh $AB, AC$ sao cho góc $\widehat{EMF} = 60^\circ$ ($E \neq A, B$; $F \neq A, C$). Xác định điểm $E$ trên cạnh $AB$ sao cho tổng $AE + AF$ lớn nhất.
4. Cho tam giác $ABC$ vuông cân tại $A$ và trung điểm $M$ của cạnh $BC$. Từ đỉnh $M$ vẽ góc có số đo bằng $45^\circ$, các cạnh của góc này cắt hai cạnh góc vuông $AB, AC$ của tam giác lần lượt tại $E$ và $F$. Hãy xác định vị trí của $E, F$ sao cho diện tích tam giác $MEF$ là nhỏ nhất. Diện tích nhỏ nhất đó bằng bao nhiêu?
5. Cho tam giác đều $ABC$. Trên các cạnh $BC, AB, AC$ theo thứ tự lấy ba điểm bất kỳ $M, N, P$ sao cho $N$ khác $A, B$ và $\widehat{MNP} = 60^\circ$. Chứng minh $AB \ge 2\sqrt{AP \cdot BM}$. Dấu “$=$” xảy ra khi nào? *(Thi HSG lớp 9 tỉnh Bình Phước năm học 2021–2022).*
6. Cho hình vuông $ABCD$ cạnh là $a$. Trên hai cạnh $AB$ và $AD$ lần lượt lấy hai điểm di động $E, F$ sao cho $AE + EF + FA = 2a$. Tìm vị trí của các điểm $E, F$ sao cho diện tích tam giác $CEF$ lớn nhất. Tìm giá trị lớn nhất đó.
7. Cho hình vuông $ABCD$ cạnh là $a$. Trên hai cạnh $AD$ và $CD$ có hai điểm di động $M, N$ tương ứng sao cho $\widehat{MBN} = 45^\circ$. Tìm vị trí của các điểm $M, N$ sao cho diện tích tam giác $MDN$ lớn nhất.
8. Cho tam giác $ABC$ cân ở $B$ và có $\widehat{ABC} = 40^\circ$. Gọi $O$ là trung điểm của $AC$, $K$ là chân đường vuông góc hạ từ $O$ xuống cạnh $AB$, $(\omega)$ là đường tròn tâm $O$ bán kính $OK$, $E$ là một điểm trên cạnh $BA$ sao cho $\widehat{AOE} = \alpha$ ($20^\circ < \alpha < 90^\circ$). Tính $\alpha$ để $AE + CF$ nhỏ nhất.
