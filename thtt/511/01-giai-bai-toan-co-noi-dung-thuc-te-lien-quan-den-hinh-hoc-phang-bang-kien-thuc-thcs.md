---
layout: thtt_article
title: "Giải bài toán có nội dung thực tế liên quan đến hình học phẳng bằng kiến thức Trung học cơ sở"
slug: 01-giai-bai-toan-co-noi-dung-thuc-te-lien-quan-den-hinh-hoc-phang-bang-kien-thuc-thcs
section: "Dành cho Trung học Cơ sở"
author: "Trịnh Phong Quang (GV THCS Quảng Lạc, Nho Quan, Ninh Bình)"
issue: 511
month: "01"
year: 2020
magazine_pages: "1–8"
pages: [3, 4, 5, 6, 7, 8, 9, 10]
lang: vi
permalink: /thtt/511/01-giai-bai-toan-co-noi-dung-thuc-te-lien-quan-den-hinh-hoc-phang-bang-kien-thuc-thcs/
---

<figure class="thtt-fig">
<img src="{{ '/public/thtt/511/photos/header-danh-cho-thcs.webp' | relative_url }}" alt="Mục Dành cho Trung học Cơ sở">
</figure>

## I. Kiến thức cần áp dụng

1. Với ba điểm $A, B, C$ ta có $AB + BC \ge AC$. Đẳng thức xảy ra khi $A, B, C$ thẳng hàng ($B$ nằm giữa $A$ và $C$).

2. $P(x) = [A(x)]^2 + \alpha \ge \alpha, \forall x$. Đẳng thức xảy ra $\Leftrightarrow A(x) = 0$.

   $Q(x) = \beta - [B(x)]^2 \le \beta, \forall x$. Đẳng thức xảy ra $\Leftrightarrow B(x) = 0$.

3. **Bất đẳng thức Cauchy:** Với hai số không âm $a, b$ ta có:

$$\frac{a+b}{2} \ge \sqrt{ab}.$$

Đẳng thức xảy ra $\Leftrightarrow a = b$.

4. **Bất đẳng thức Bunyakovsky:** Với hai cặp số thực $(a_1; a_2)$ và $(b_1; b_2)$ ta có:

$$(a_1 b_1 + a_2 b_2)^2 \le (a_1^2 + a_2^2)(b_1^2 + b_2^2).$$

Đẳng thức xảy ra $\Leftrightarrow \exists k \in \mathbb{R}$ sao cho $a_1 = kb_1, a_2 = kb_2 \Leftrightarrow \dfrac{a_1}{b_1} = \dfrac{a_2}{b_2}$ (với $b_1, b_2 \ne 0$).

5. **Bất đẳng thức Minkowski:** Với mọi số thực $a, b, c, d$ thì

$$\sqrt{a^2 + b^2} + \sqrt{c^2 + d^2} \ge \sqrt{(a+c)^2 + (b+d)^2}.$$

Đẳng thức xảy ra khi $ad = bc$ (và $ac + bd \ge 0$).

## II. Một số thí dụ

**Thí dụ 1.** *Một khu sân trường hình chữ nhật được thiết kế làm khu sân chơi bãi tập có kích thước theo bản vẽ như trong hình. Nhà trường có thiết kế hai khu vệ sinh dành cho giáo viên và học sinh ở hai vị trí $C$ và $H$ như trong hình. Trên cạnh $SE$ người ta muốn chọn một vị trí để khoan giếng cấp nước cho hai khu vệ sinh. Hỏi đoạn đường ống ngắn nhất mà nhà trường có thể thiết kế (đường ống dẫn nước ngầm) cho hai khu vệ sinh là bao nhiêu mét? (làm tròn đến đơn vị mét).*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/511/figures/hinh-01-thidu1.svg' | relative_url }}" alt="Sân trường hình chữ nhật SFHE và điểm đối xứng K của C qua SE">
<figcaption>Hình vẽ Thí dụ 1.</figcaption>
</figure>

**Lời giải.** Gọi $K$ là điểm đối xứng của $C$ qua $SE$, khi đó $SC = SK = 35\text{ m}$ và $MK = MC$ (theo tính chất đối xứng). Khi đó ta có:

$$MC + MH = MH + MK \ge KH = \sqrt{(KS + SC + CF)^2 + FH^2}$$

(theo định lí Pythagore)

$$= \sqrt{(35 + 35 + 45)^2 + 120^2} \approx 166\text{ (m)}.$$

Dấu "$=$" xảy ra khi $M$ là giao điểm của $KH$ và $SE$. Vậy đoạn đường ống ngắn nhất mà nhà trường có thể thiết kế (đường ống dẫn nước ngầm) cho hai khu vệ sinh là $166\text{ (m)}$. *(Chú ý: Bài toán có thể sử dụng BĐT Minkowski để giải).*

**Thí dụ 2.** *Có hai ngôi làng $A$ và $B$ nằm về cùng phía đối với bờ sông $(d)$ như hình vẽ. Khoảng cách từ $A$ đến bờ sông là $200\text{ m}$, khoảng cách từ $B$ đến bờ sông là $450\text{ m}$. Khoảng cách giữa $A$ và $B$ là $600\text{ m}$. Người ta muốn xây dựng một trạm bơm nước trên bờ sông để dẫn nước về hai ngôi làng. Họ phải tính toán chọn vị trí xây trạm bơm sao cho tổng khoảng cách từ trạm bơm nước đến hai ngôi làng $A$ và $B$ là ngắn nhất. Hỏi tổng khoảng cách từ trạm bơm nước đến hai ngôi làng $A$ và $B$ ngắn nhất là bao nhiêu? (kết quả làm tròn đến hàng đơn vị).*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/511/figures/hinh-02-thidu2.svg' | relative_url }}" alt="Hai ngôi làng A, B và bờ sông d cùng điểm đối xứng A'">
<figcaption>Hình vẽ Thí dụ 2.</figcaption>
</figure>

**Lời giải.** Gọi $A'$ là điểm đối xứng với $A$ qua $(d)$, $N$ là hình chiếu vuông góc của $B$ trên $(d)$ và $B'$ là hình chiếu vuông góc của $A'$ trên $BN$. Gọi $M$ là điểm thuộc cạnh $ON$ (là vị trí xây trạm bơm nước). Khi đó ta có:

$$\begin{aligned}
AM + MB &= MA' + MB \ge A'B = \sqrt{BB'^2 + A'B'^2} \\
&= \sqrt{(BN + OA')^2 + AB^2 - (BN - AO)^2} \\
&= \sqrt{(450 + 200)^2 + 600^2 - (450 - 200)^2} \\
&= \sqrt{608089} \approx 849\text{ m}.
\end{aligned}$$

Dấu "$=$" xảy ra khi $A', M, B$ thẳng hàng hay $M$ là giao điểm của $A'B$ và $(d)$. Vậy tổng khoảng cách từ trạm bơm nước đến hai ngôi làng $A$ và $B$ ngắn nhất là $849\text{ m}$.

**Thí dụ 3.** *Một miếng bìa hình tam giác đều $ABC$ có cạnh bằng $16$. Học sinh cắt một hình chữ nhật $MNPQ$ từ miếng bìa trên để làm biển trông xe cho lớp trong buổi ngoại khóa (với $M, N$ thuộc cạnh $BC$ và $P, Q$ lần lượt thuộc cạnh $AC$ và $AB$). Diện tích hình chữ nhật $MNPQ$ lớn nhất cần cắt bằng bao nhiêu?*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/511/figures/hinh-03-thidu3.svg' | relative_url }}" alt="Tam giác đều ABC nội tiếp hình chữ nhật MNPQ">
<figcaption>Hình vẽ Thí dụ 3.</figcaption>
</figure>

**Lời giải.** Đặt $MN = x$ ($0 < x < 16$) $\Rightarrow BM = \dfrac{16 - x}{2}$ $\Rightarrow \tan 60^\circ = \dfrac{QM}{BM} \Rightarrow QM = \dfrac{\sqrt{3}}{2}(16 - x)$.

Diện tích hình chữ nhật $MNPQ$ là:

$$S = \frac{\sqrt{3}}{2}x \cdot (16 - x) = \frac{\sqrt{3}}{2}(16x - x^2).$$

Ta có:

$$S = \frac{\sqrt{3}}{2}(16x - x^2) = 32\sqrt{3} - \frac{\sqrt{3}}{2}(x - 8)^2 \le 32\sqrt{3}.$$

Đẳng thức xảy ra khi $x = 8$. Vậy diện tích hình chữ nhật $MNPQ$ lớn nhất cần cắt là $32\sqrt{3}$.

**Thí dụ 4.** *Hai con tàu $A$ và $B$ đang ở cùng một vĩ tuyến và cách nhau $5$ hải lý. Đồng thời cả hai tàu cùng khởi hành, tàu $A$ chạy về hướng Nam với $6$ hải lý/giờ, còn tàu $B$ chạy về vị trí hiện tại phía tàu $A$ với vận tốc $7$ hải lý/giờ (như hình vẽ). Hãy xác định thời điểm mà khoảng cách giữa hai tàu là bé nhất.*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/511/figures/hinh-04-thidu4.svg' | relative_url }}" alt="Sơ đồ chuyển động của hai con tàu A và B">
<figcaption>Hình vẽ Thí dụ 4.</figcaption>
</figure>

**Lời giải.** Gọi $t$ là thời gian mà sau khi xuất phát hai tàu cách nhau một khoảng $d$. Khi đó $d^2 = CD^2 = AC^2 + AD^2$, trong đó $AD$ chính là quãng đường của tàu $A$ đi được và $AC^2 = (5 - BC)^2$. Theo công thức liên hệ giữa quãng đường, vận tốc và thời gian:

$$S = vt \Rightarrow \begin{cases} AD = v_A t \\ BC = v_B t \end{cases}$$

Quãng đường tàu $B$ đi được là $BC = v_B t = 7t$. Quãng đường tàu $A$ đi được là $AD = v_A t = 6t$. Ta có:

$$d^2 = AC^2 + AD^2 = (5 - BC)^2 + AD^2 = (5 - 7t)^2 + (6t)^2 \Rightarrow d = \sqrt{85t^2 - 70t + 25}$$

$$= \sqrt{85\left(t - \frac{7}{17}\right)^2 + \frac{180}{17}} \ge \frac{6\sqrt{85}}{17}.$$

Đẳng thức xảy ra $\Leftrightarrow t = \dfrac{7}{17}$. Vậy thời điểm mà khoảng cách giữa hai tàu là ngắn nhất là $t = \dfrac{7}{17}$ (giờ).

**Thí dụ 5.** *Cho một tấm nhôm hình vuông cạnh $6\text{ cm}$. Người ta muốn cắt một hình thang như hình vẽ. Tìm tổng $x + y$ để diện tích hình thang $EFGH$ đạt giá trị nhỏ nhất.*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/511/figures/hinh-05-thidu5.svg' | relative_url }}" alt="Tấm nhôm hình vuông ABCD cạnh 6 cm và hình thang EFGH">
<figcaption>Hình vẽ Thí dụ 5.</figcaption>
</figure>

**Lời giải.** Ta có: $S_{EFGH}$ nhỏ nhất $\Leftrightarrow S = S_{AEH} + S_{CGF} + S_{DGH}$ lớn nhất.

Tính được:

$$2S = 2x + 3y + (6 - x)(6 - y) = xy - 4x - 3y + 36 \quad (1).$$

Mặt khác $\triangle AEH \backsim \triangle CGF$ (g.g) nên:

$$\frac{AE}{CG} = \frac{AH}{CF} \Rightarrow xy = 6 \quad (2).$$

Từ (1) và (2) suy ra: $2S = 42 - \left(4x + \dfrac{18}{x}\right)$. Ta có $2S$ lớn nhất khi và chỉ khi $4x + \dfrac{18}{x}$ nhỏ nhất. Biểu thức $4x + \dfrac{18}{x}$ nhỏ nhất khi và chỉ khi:

$$4x = \frac{18}{x} \Rightarrow x = \frac{3\sqrt{2}}{2} \Rightarrow y = 2\sqrt{2}.$$

Tổng $x + y$ để diện tích hình thang $EFGH$ đạt giá trị nhỏ nhất là $\dfrac{3\sqrt{2}}{2} + 2\sqrt{2} = \dfrac{7\sqrt{2}}{2}$.

**Thí dụ 6.** *Người ta giăng lưới để nuôi riêng một loại cá trên một góc hồ. Biết rằng lưới được giăng theo một đường thẳng từ một vị trí trên bờ ngang đến một vị trí trên bờ dọc và phải đi qua một cái cọc đã cắm sẵn ở vị trí $A$. Hỏi diện tích nhỏ nhất có thể giăng là bao nhiêu biết rằng khoảng cách từ cọc đến bờ ngang là $5\text{ m}$ và khoảng cách từ cọc đến bờ dọc là $12\text{ m}$.*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/511/figures/hinh-06-thidu6.svg' | relative_url }}" alt="Góc hồ vuông góc với cọc A và đường giăng lưới CB">
<figcaption>Hình vẽ Thí dụ 6.</figcaption>
</figure>

**Lời giải.** Mô tả bài toán như hình vẽ. Đặt $CJ = x$ ($x > 0$). Ta có hai tam giác $\triangle AJC$ và $\triangle BKA$ đồng dạng nên:

$$\frac{CJ}{AK} = \frac{AJ}{BK} \Rightarrow \frac{x}{5} = \frac{12}{BK} \Leftrightarrow BK = \frac{60}{x}.$$

Diện tích của khu nuôi cá là:

$$S = \frac{1}{2}(x + 5)\left(\frac{60}{x} + 12\right) = \frac{1}{2}\left(60 + 12x + \frac{300}{x} + 60\right) \Leftrightarrow S = \left(6x + \frac{150}{x}\right) + 60.$$

Theo bất đẳng thức Cauchy ta có:

$$S \ge 2\sqrt{6x \cdot \frac{150}{x}} + 60 = 120.$$

Đẳng thức xảy ra $\Leftrightarrow 6x = \dfrac{150}{x} \Leftrightarrow x = 5$. Vậy diện tích nhỏ nhất có thể giăng lưới là $S = 120\text{ (m}^2\text{)}$.

**Thí dụ 7.** *Bác nông dân làm một hàng rào trồng rau hình chữ nhật có chiều dài song song với bờ tường. Bác chỉ làm ba mặt vì mặt thứ tư bác tận dụng bờ tường. Bác dự định sẽ dùng $180\text{ m}$ lưới sắt để làm nên toàn bộ hàng rào đó. Hỏi diện tích lớn nhất bác có thể rào là bao nhiêu?*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/511/figures/hinh-07-thidu7.svg' | relative_url }}" alt="Khu trồng rau hình chữ nhật tận dụng một mặt bờ tường">
<figcaption>Hình vẽ Thí dụ 7.</figcaption>
</figure>

**Lời giải.** Gọi $x$ là độ dài cạnh song song với bờ tường, $y$ là độ dài cạnh vuông góc với bờ tường. Theo bài ra ta có:

$$x + 2y = 180 \Leftrightarrow x = 180 - 2y.$$

Diện tích khu trồng rau là $S = xy = (180 - 2y)y$. Áp dụng bất đẳng thức Cauchy ta có:

$$S = \frac{1}{2} \cdot 2y(180 - 2y) \le \frac{1}{2} \cdot \frac{(2y + 180 - 2y)^2}{4} = 4050.$$

Đẳng thức xảy ra khi $2y = 180 - 2y \Leftrightarrow y = 45\text{ (m)}$. Vậy diện tích lớn nhất bác có thể rào là $4050\text{ (m}^2\text{)}$.

**Thí dụ 8** *(Trích đề thi thử TS lớp 10 năm 2017–2018 tỉnh Ninh Bình)*. *Một cái ao hình chữ nhật, tại một góc nhỏ của ao người ta đóng một cái cọc ở vị trí $K$ cách bờ $AB$ là $1\text{ m}$ và cách bờ $AC$ là $8\text{ m}$, rồi dùng một cây sào ngăn một góc nhỏ của ao để thả bèo (như hình vẽ). Tính chiều dài ngắn nhất của cây sào để cây sào có thể đồng thời chạm vào hai bờ $AB, AC$ và vào cái cọc $K$ (bỏ qua đường kính của cây sào và của cái cọc).*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/511/figures/hinh-08-thidu8.svg' | relative_url }}" alt="Ao hình chữ nhật, cọc K và cây sào PQ">
<figcaption>Hình vẽ Thí dụ 8.</figcaption>
</figure>

**Lời giải.** Gọi $P$ và $Q$ lần lượt là điểm giao của cây sào với hai bờ $AB, AC$; $E, F$ lần lượt là hình chiếu vuông góc của $K$ trên $AB$ và $AC$. Khi đó $KE = AF = 1\text{ m}$, $KF = AE = 8\text{ m}$. Ta có:

$$KE \parallel AQ \Rightarrow \frac{EK}{AQ} = \frac{PE}{PA} \Rightarrow \frac{EK}{AF + QF} = \frac{PE}{PE + AE}$$

$$\Rightarrow \frac{1}{QF + 1} = \frac{PE}{PE + 8} \Rightarrow QF + 1 = \frac{PE + 8}{PE} = 1 + \frac{8}{PE} \Rightarrow QF = \frac{8}{PE}.$$

Theo định lý Pythagore ta có:

$$\begin{aligned}
PQ^2 &= AP^2 + AQ^2 = (AE + PE)^2 + (AF + QF)^2 \\
&= (8 + PE)^2 + \left(\frac{8}{PE} + 1\right)^2 \\
&= 64 + 16PE + PE^2 + \frac{64}{PE^2} + \frac{16}{PE} + 1 \\
&= \left(8PE + 8PE + \frac{64}{PE^2}\right) + \left(PE^2 + \frac{8}{PE} + \frac{8}{PE}\right) + 65 \\
&\ge 3 \cdot 16 + 3 \cdot 4 + 65 = 125 \quad (\text{theo BĐT Cauchy cho ba số dương}) \Rightarrow PQ \ge 5\sqrt{5}.
\end{aligned}$$

Đẳng thức xảy ra $\Leftrightarrow \begin{cases} PE = 2 \\ QF = 4 \end{cases} \Leftrightarrow \begin{cases} PA = 10 \\ QA = 5 \end{cases}$.

Vậy chiều dài ngắn nhất của cây sào để cây sào có thể đồng thời chạm vào hai bờ $AB, AC$ và vào cái cọc $K$ là $5\sqrt{5}\text{ (m)}$.

**Thí dụ 9.** *Một ngọn hải đăng đặt tại vị trí $A$ có khoảng cách đến bờ biển $AB = 5\text{ km}$. Trên bờ biển có một cái kho ở vị trí $C$ cách $B$ một khoảng $7\text{ km}$. Người canh hải đăng có thể chèo đò từ $A$ đến $M$ trên bờ biển với vận tốc $4\text{ km/h}$ rồi đi bộ đến $C$ với vận tốc $6\text{ km/h}$. Vị trí của điểm $M$ cách $B$ một khoảng bao nhiêu để người đó đi đến kho nhanh nhất?*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/511/figures/hinh-09-thidu9.svg' | relative_url }}" alt="Ngọn hải đăng A, bờ biển BC và điểm M">
<figcaption>Hình vẽ Thí dụ 9.</figcaption>
</figure>

**Lời giải.** Đặt $BM = x\text{ (km)}$ thì $MC = 7 - x\text{ (km)}$ ($0 < x < 7$). Ta có thời gian chèo đò từ $A$ đến $M$ là $t_{AM} = \dfrac{\sqrt{x^2 + 25}}{4}\text{ (h)}$. Thời gian đi bộ đến $C$ là $t_{MC} = \dfrac{7 - x}{6}\text{ (h)}$. Thời gian từ $A$ đến kho là:

$$t = \frac{\sqrt{x^2 + 25}}{4} + \frac{7 - x}{6}.$$

Áp dụng bất đẳng thức Bunyakovsky ta có:

$$\sqrt{x^2 + 25} = \sqrt{(x^2 + 25)\left(\frac{4}{9} + \frac{5}{9}\right)} \ge \frac{2}{3}x + \frac{\sqrt{5}}{3} \cdot 5$$

$$\Rightarrow \frac{\sqrt{x^2 + 25}}{4} + \frac{7 - x}{6} \ge \frac{2}{12}x + 5 \cdot \frac{\sqrt{5}}{12} + \frac{14 - 2x}{12} = \frac{14 + 5\sqrt{5}}{12}.$$

Đẳng thức xảy ra $\Leftrightarrow \dfrac{3x}{2} = \dfrac{15}{\sqrt{5}} \Leftrightarrow x = 2\sqrt{5}$: thỏa mãn ĐK $0 < x < 7$. Vậy giá trị nhỏ nhất của $t$ là $\dfrac{14 + 5\sqrt{5}}{12}$ tại $x = 2\sqrt{5}$. Khi đó thời gian đi là ít nhất và điểm $M$ cách $B$ một đoạn $BM = x = 2\sqrt{5}\text{ (km)}$.

**Thí dụ 10.** *Một người đàn ông muốn chèo thuyền ở vị trí $A$ tới điểm $B$ về phía hạ lưu bờ đối diện, càng nhanh càng tốt, trên một bờ sông thẳng rộng $3\text{ km}$ (như hình vẽ). Anh có thể chèo thuyền của mình trực tiếp qua sông để đến $C$ và sau đó chạy đến $B$, hoặc có thể chèo trực tiếp đến $B$, hoặc anh ta có thể chèo thuyền đến một điểm $D$ giữa $C$ và $B$ và sau đó chạy đến $B$. Biết anh ấy có thể chèo thuyền $6\text{ km/h}$, chạy $8\text{ km/h}$ và quãng đường $BC = 8\text{ km}$. Biết tốc độ của dòng nước là không đáng kể so với tốc độ chèo thuyền của người đàn ông. Tìm khoảng thời gian ngắn nhất (đơn vị: giờ) để người đàn ông đến $B$.*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/511/figures/hinh-10-thidu10.svg' | relative_url }}" alt="Sơ đồ chèo thuyền qua sông từ A đến D rồi chạy đến B">
<figcaption>Hình vẽ Thí dụ 10.</figcaption>
</figure>

**Lời giải.** Đặt $CD = x$ ($0 < x < 8$). Quãng đường chạy bộ là $DB = 8 - x$, quãng đường chèo thuyền $AD = \sqrt{9 + x^2}$. Khi đó thời gian chèo thuyền là $\dfrac{\sqrt{9 + x^2}}{6}$ và thời gian chạy bộ là $\dfrac{8 - x}{8}$. Tổng thời gian mà người đàn ông cần có là:

$$T = \frac{\sqrt{9 + x^2}}{6} + \frac{8 - x}{8}.$$

Áp dụng BĐT Bunyakovsky ta có:

$$\sqrt{9 + x^2} = \sqrt{\left(\frac{7}{16} + \frac{9}{16}\right)(9 + x^2)} \ge \frac{3}{4}x + \frac{\sqrt{7}}{4} \cdot 3$$

$$\Rightarrow \frac{\sqrt{9 + x^2}}{6} + \frac{8 - x}{8} \ge \frac{3x + 3\sqrt{7}}{24} + \frac{24 - 3x}{24} = 1 + \frac{\sqrt{7}}{8}.$$

Đẳng thức xảy ra $\Leftrightarrow \dfrac{4x}{3} = \dfrac{12}{\sqrt{7}} \Leftrightarrow x = \dfrac{9}{\sqrt{7}}$ (thỏa mãn ĐK $0 < x < 8$). Vậy khoảng thời gian ngắn nhất để người đó tới $B$ là $1 + \dfrac{\sqrt{7}}{8}\text{ (giờ)}$.

**Thí dụ 11.** *Một nhà địa chất học đang ở tại điểm $A$ trên sa mạc. Anh ta muốn đến điểm $B$ và cách $A$ một đoạn là $70\text{ km}$. Trong sa mạc thì xe anh ta chỉ có thể di chuyển với vận tốc là $30\text{ km/h}$. Nhà địa chất ấy phải đến được điểm $B$ sau $2$ giờ. Vì vậy nếu anh ta đi thẳng từ $A$ đến $B$ sẽ không thể đến đúng giờ. May mắn thay có một con đường nhựa song song với đường nối $A$ và $B$ và cách $AB$ một đoạn $10\text{ km}$. Trên đường nhựa này thì xe của nhà địa chất học này có thể di chuyển với vận tốc $50\text{ km/h}$. Làm thế nào để nhà địa chất học đến sớm nhất (đảm bảo trong khung giờ cho phép).*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/511/figures/hinh-11-thidu11.svg' | relative_url }}" alt="Đường đi của nhà địa chất học qua sa mạc và đường nhựa">
<figcaption>Hình vẽ Thí dụ 11.</figcaption>
</figure>

**Lời giải.** Xét $H, K, C, D$ là các điểm như trên hình vẽ. Chia quãng đường đi được theo 3 giai đoạn:
- *Giai đoạn 1:* Đi từ $A$ đến $C$ (từ sa mạc đến đường nhựa song song).
- *Giai đoạn 2:* Đi từ $C$ đến $D$ (một quãng đường trên đường nhựa).
- *Giai đoạn 3:* Đi từ $D$ đến $B$ (từ điểm kết thúc $D$ trên đường nhựa đi tiếp đến $B$ qua sa mạc).

Đặt $HC = x$ ($0 < x < 70$), $DK = y$ ($0 < y < 70$). Quãng đường đi từ $A$ đến $C$ là $\sqrt{x^2 + 10^2}$, thời gian đi là $t_1 = \dfrac{\sqrt{x^2 + 10^2}}{30}$. Quãng đường đi từ $D$ đến $B$ là $\sqrt{y^2 + 10^2}$, thời gian đi là $t_2 = \dfrac{\sqrt{y^2 + 10^2}}{30}$. Quãng đường đi từ $C$ đến $D$ là $CD = 70 - (x + y)$, thời gian đi là $t_3 = \dfrac{70 - (x + y)}{50}$. Vậy tổng thời gian mà nhà địa chất học đi từ $A$ đến $B$ là:

$$T_{(x;y)} = t_1 + t_2 + t_3 = \frac{\sqrt{x^2 + 10^2}}{30} + \frac{\sqrt{y^2 + 10^2}}{30} + \frac{70 - (x + y)}{50}.$$

Áp dụng BĐT Bunyakovsky ta có:

$$\sqrt{x^2 + 10^2} = \sqrt{(x^2 + 10^2)\left(\frac{9}{25} + \frac{16}{25}\right)} \ge \frac{3}{5}x + \frac{4}{5} \cdot 10 \Rightarrow \frac{\sqrt{x^2 + 10^2}}{30} \ge \frac{1}{30}\left(\frac{3x}{5} + 8\right).$$

Tương tự ta có $\dfrac{\sqrt{y^2 + 10^2}}{30} \ge \dfrac{1}{30}\left(\dfrac{3y}{5} + 8\right)$. Suy ra:

$$\begin{aligned}
T_{(x;y)} &\ge \frac{1}{30}\left(\frac{3x}{5} + 8\right) + \frac{1}{30}\left(\frac{3y}{5} + 8\right) + \frac{70 - (x + y)}{50} \\
&= \left(\frac{3x}{150} + \frac{4}{15}\right) + \left(\frac{3y}{150} + \frac{4}{15}\right) + \frac{210 - (3x + 3y)}{150} = \frac{29}{15}.
\end{aligned}$$

Đẳng thức xảy ra $\Leftrightarrow x = y = \dfrac{15}{2}$. Vậy thời gian mà nhà địa chất đi từ $A$ đến $B$ ít nhất là $\dfrac{29}{15}$ giờ.

**Thí dụ 12** *(Trích Đề thi trường THPT Đống Đa Hà Nội – Lần 1)*. *Hai vị trí $A$ và $B$ cách nhau $615\text{ m}$ và cùng nằm về một phía bờ sông. Khoảng cách từ $A, B$ đến bờ sông lần lượt là $118\text{ m}$ và $487\text{ m}$ (như hình vẽ). Một người đi từ $A$ đến bờ sông để lấy nước mang về $B$. Đoạn đường ngắn nhất mà người đó có thể đi được bằng bao nhiêu mét (làm tròn đến đơn vị mét).*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/511/figures/hinh-12-thidu12.svg' | relative_url }}" alt="Hai vị trí A, B cùng phía bờ sông và điểm đối xứng B'">
<figcaption>Hình vẽ Thí dụ 12.</figcaption>
</figure>

**Lời giải.**

*Cách 1.* Gọi $C, D$ lần lượt là hình chiếu của $A, B$ trên bờ sông. Đặt $CE = x$ ($0 < x < 492$). Ta có $CD = \sqrt{615^2 - (487 - 118)^2} = 492$. Quãng đường di chuyển của người đó bằng:

$$AE + EB = \sqrt{x^2 + 118^2} + \sqrt{(492 - x)^2 + 487^2}.$$

Ta có với mọi $a, b, c, d$ thì $\sqrt{a^2 + b^2} + \sqrt{c^2 + d^2} \ge \sqrt{(a+c)^2 + (b+d)^2}$ (1). Thật vậy,

$$(1) \Leftrightarrow a^2 + b^2 + c^2 + d^2 + 2\sqrt{(a^2 + b^2)(c^2 + d^2)} \ge (a+c)^2 + (b+d)^2$$

$$\Leftrightarrow \sqrt{(a^2 + b^2)(c^2 + d^2)} \ge ac + bd \quad (2).$$

Nếu $ac + bd < 0$ thì (2) luôn đúng. Nếu $ac + bd \ge 0$ thì bình phương hai vế ta thấy BĐT (2) tương đương với $(ad - bc)^2 \ge 0$, BĐT này luôn đúng. Đẳng thức xảy ra khi $ad = bc$.

Áp dụng (1) thì:

$$AE + EB \ge \sqrt{(x + 492 - x)^2 + (487 + 118)^2} = \sqrt{608089} \approx 779{,}8\text{ m}.$$

Dấu đẳng thức xảy ra khi $487x = 118(492 - x) \Leftrightarrow x \approx 96\text{ m}$. Vậy quãng đường nhỏ nhất là $780\text{ m}$.

*Cách 2.* Dễ thấy $CD = 492\text{ m}$. Gọi $B'$ là điểm đối xứng của $B$ qua $D$. Ta có $DB = DB'$, khi đó $AE + EB = AE + EB'$, $AE + EB$ ngắn nhất khi $AE + EB'$ ngắn nhất. Theo bất đẳng thức tam giác ta có $AE + EB' \ge AB'$. Đẳng thức xảy ra $\Leftrightarrow A, E, B'$ thẳng hàng. Khi đó ta có:

$$AE + EB' = AB' = \sqrt{492^2 + (487 + 118)^2} = \sqrt{608089} \approx 779{,}8\text{ (m)}.$$

Vậy quãng đường ngắn nhất là $780\text{ m}$.

**Thí dụ 13** *(TH&TT số 473 tháng 11 năm 2016, trang 15)*. *Có hai chiếc cọc cao $10\text{ m}$ và $30\text{ m}$ lần lượt đặt tại hai vị trí $A$ và $B$. Biết khoảng cách giữa hai cọc bằng $24\text{ m}$. Người ta chọn một cái chốt ở vị trí $M$ trên mặt đất nằm giữa hai chân cọc để giăng dây nối đến hai đỉnh $C$ và $D$ của cọc (như hình vẽ). Hỏi ta phải đặt chốt ở vị trí nào để tổng độ dài của hai sợi dây đó là ngắn nhất?*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/511/figures/hinh-13-thidu13.svg' | relative_url }}" alt="Hai chiếc cọc cao 10m và 30m cách nhau 24m và chốt M">
<figcaption>Hình vẽ Thí dụ 13.</figcaption>
</figure>

**Lời giải.** Đặt $AM = x$ ($0 < x < 24$) $\Rightarrow BM = 24 - x$. Tổng độ dài sợi dây cần dùng là:

$$CM + MD = \sqrt{10^2 + x^2} + \sqrt{30^2 + (24 - x)^2}.$$

Áp dụng bất đẳng thức $\sqrt{a^2 + b^2} + \sqrt{c^2 + d^2} \ge \sqrt{(a+c)^2 + (b+d)^2}$ với mọi $a, b, c, d > 0$, ta có:

$$\sqrt{10^2 + x^2} + \sqrt{30^2 + (24 - x)^2} \ge \sqrt{(10 + 30)^2 + (x + 24 - x)^2} = 8\sqrt{34}.$$

Đẳng thức xảy ra khi $\dfrac{10}{30} = \dfrac{x}{24 - x} \Leftrightarrow x = 6 \Rightarrow AM = 6\text{ m}; BM = 18\text{ m}$. Đặt chốt ở vị trí $M$ sao cho $AM = 6\text{ m}; BM = 18\text{ m}$ thì tổng độ dài hai sợi dây là ngắn nhất.

*Chú ý:* Bài toán có thể giải theo phương pháp hình học như thí dụ 12.

**Thí dụ 14.** *Hai thành phố $A$ và $B$ cách nhau một con sông. Người ta xây dựng một cây cầu $EF$ bắc qua sông, biết rằng thành phố $A$ cách con sông một khoảng là $5\text{ km}$ và thành phố $B$ cách con sông một khoảng là $7\text{ km}$ (như hình vẽ), biết tổng độ dài $HE + KF = 24\text{ km}$. Hỏi cây cầu cách thành phố $A$ một khoảng là bao nhiêu để đường đi từ thành phố $A$ đến thành phố $B$ là ngắn nhất (đi theo đường $AEFB$).*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/511/figures/hinh-14-thidu14.svg' | relative_url }}" alt="Cây cầu EF bắc qua sông nối hai thành phố A và B">
<figcaption>Hình vẽ Thí dụ 14.</figcaption>
</figure>

**Lời giải.** Đặt $HE = x$ và $KF = y$, theo giả thiết ta có $HE + KF = x + y = 24$. Áp dụng định lí Pythagore vào các tam giác vuông $AHE$ và $BKF$ ta có:

$$AE = \sqrt{AH^2 + HE^2} = \sqrt{x^2 + 25}; \quad BF = \sqrt{BK^2 + KF^2} = \sqrt{y^2 + 49}.$$

Vì độ dài cầu $EF$ là không đổi nên để đường đi từ thành phố $A$ đến thành phố $B$ là ngắn nhất theo con đường $AEFB$ thì $AE + EF + FB$ ngắn nhất hay $AE + FB$ ngắn nhất. Ta có:

$$P = AE + BF = \sqrt{x^2 + 25} + \sqrt{y^2 + 49}$$

với $x + y = 24, x > 0, y > 0$. Áp dụng bất đẳng thức $\sqrt{a^2 + b^2} + \sqrt{c^2 + d^2} \ge \sqrt{(a+c)^2 + (b+d)^2}$ với mọi $a, b, c, d > 0$ ta có:

$$P = \sqrt{x^2 + 25} + \sqrt{y^2 + 49} \ge \sqrt{(x + y)^2 + (5 + 7)^2} = 12\sqrt{5}.$$

Đẳng thức xảy ra $\Leftrightarrow \dfrac{x}{5} = \dfrac{y}{7}$, kết hợp với $x + y = 24 \Rightarrow x = 10, y = 14$. Khi đó $AE = 5\sqrt{5}$. Vậy cây cầu cách thành phố $A$ một khoảng là $5\sqrt{5}\text{ (km)}$.

## III. Bài tập tương tự

1. Tìm diện tích lớn nhất của hình chữ nhật nội tiếp trong nửa đường tròn bán kính $10\text{ cm}$, biết một cạnh của hình chữ nhật nằm dọc trên đường kính của đường tròn.

2. Bạn Hoa đi từ nhà ở vị trí $A$ đến trường học ở vị trí $C$ phải đi qua cầu từ $A$ đến $B$ tới trường. Trận lũ lụt vừa qua đã làm cây cầu bị ngập nước, do đó bạn Hoa phải đi bằng thuyền từ nhà đến vị trí $D$ nào đó trên đoạn $BC$ với vận tốc $4\text{ km/h}$, sau đó đi với vận tốc $5\text{ km/h}$ đến $C$. Biết độ dài các đoạn đường $AB = 3\text{ km}$, $BC = 5\text{ km}$. Hỏi muộn nhất mấy giờ bạn Hoa phải xuất phát từ nhà để có mặt ở trường lúc $7$ giờ $30$ phút sáng để kịp thời gian vào học.

<figure class="thtt-fig">
<img src="{{ '/public/thtt/511/figures/hinh-15-baitap2.svg' | relative_url }}" alt="Tam giác vuông ABC với AB = 3 km và điểm D trên BC">
<figcaption>Hình vẽ Bài tập 2.</figcaption>
</figure>

3. Nhà của ba bạn $A, B, C$ nằm ở ba vị trí tạo thành một tam giác vuông tại $B$, $AB = 10\text{ km}, BC = 25\text{ km}$ và ba bạn tổ chức họp mặt ở nhà bạn $C$. Bạn $B$ hẹn chờ bạn $A$ tại vị trí $M$ trên đoạn đường $BC$. Từ nhà bạn $A$ đi xe buýt đến điểm hẹn $M$ với tốc độ $30\text{ km/h}$ và từ điểm $M$ hai bạn $A, B$ di chuyển đến nhà bạn $C$ bằng xe máy với tốc độ $50\text{ km/h}$. Hỏi điểm hẹn $M$ cách nhà bạn $B$ bao nhiêu km để bạn $A$ đến nhà bạn $C$ nhanh nhất?
