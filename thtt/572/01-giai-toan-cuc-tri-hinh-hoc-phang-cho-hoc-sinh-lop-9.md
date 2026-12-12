---
layout: thtt_article
title: "Giải toán cực trị hình học phẳng cho học sinh lớp 9"
slug: "giai-toan-cuc-tri-hinh-hoc-phang-cho-hoc-sinh-lop-9"
section: "Dành cho Trung học Cơ sở"
author: "Chử Văn Tới (GV THCS Lâm Thao, Lâm Thao, Phú Thọ)"
issue: 572
month: 2
year: 2025
magazine_pages: "1–7"
pages: "1–7"
lang: vi
permalink: /thtt/572/giai-toan-cuc-tri-hinh-hoc-phang-cho-hoc-sinh-lop-9/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/572/photos/sec-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho Trung học Cơ sở">
</figure>

Cực trị hình học là nội dung quan trọng và thường xuyên có mặt trong các đề thi học sinh giỏi Toán lớp 9 cũng như đề thi tuyển sinh vào lớp 10 THPT và THPT chuyên. Vì vậy việc rèn luyện kĩ năng giải toán cực trị hình học phẳng cho học sinh là điều cần thiết và hữu ích. Có nhiều phương pháp để giải toán cực trị hình học phẳng như: Vận dụng quan hệ giữa đường vuông góc và đường xiên, đường xiên và hình chiếu; Vận dụng các bất đẳng thức trong tam giác; Vận dụng các bất đẳng thức trong đường tròn; Vận dụng các bất đẳng thức đại số cổ điển; ... Tuy nhiên phương pháp sử dụng bất đẳng thức cổ điển là một trong những chìa khóa quan trọng giúp chúng ta giải quyết các bài toán cực trị hình học phẳng cho học sinh lớp 9.

## 1. Phương pháp sử dụng bất đẳng thức Bunyakovsky (B.C.S)

### a) Kiến thức cần nhớ

**Bất đẳng thức Bunyakovsky:** Cho hai dãy $a_1; a_2; \dots; a_n$ và $b_1; b_2; \dots; b_n$ bất kì, ta có:
$$(a_1 b_1 + a_2 b_2 + \dots + a_n b_n)^2 \le (a_1^2 + a_2^2 + \dots + a_n^2)(b_1^2 + b_2^2 + \dots + b_n^2).$$
Dấu "$=$" xảy ra $\Leftrightarrow \exists t \in \mathbb{R} : a_i = t b_i \ (i = 1, 2, \dots, n) \Leftrightarrow \dfrac{a_1}{b_1} = \dfrac{a_2}{b_2} = \dots = \dfrac{a_n}{b_n} \ (b_i \ne 0)$.

### b) Dấu hiệu các bài toán cực trị hình học phẳng giải bằng phương pháp sử dụng bất đẳng thức Bunyakovsky

- Tìm giá trị lớn nhất của biểu thức có dạng $a \cdot MA + b \cdot MB$ trong đó $a, b \in \mathbb{R}$ và $MA^2 + MB^2 = \text{const}$ (hằng số). Khi đó dùng bất đẳng thức Bunyakovsky ta có:
$$(a \cdot MA + b \cdot MB)^2 \le (a^2 + b^2)(MA^2 + MB^2),$$
từ đó tìm được giá trị lớn nhất của biểu thức $a \cdot MA + b \cdot MB$.
- Tìm giá trị nhỏ nhất của biểu thức $MA^2 + MB^2$, trong đó $a \cdot MA + b \cdot MB = \text{const}$ và $a, b \in \mathbb{R}$. Khi đó sử dụng bất đẳng thức Bunyakovsky ta có:
$$(a \cdot MA + b \cdot MB)^2 \le (a^2 + b^2)(MA^2 + MB^2) \Rightarrow MA^2 + MB^2 \ge \frac{(a \cdot MA + b \cdot MB)^2}{a^2 + b^2},$$
từ đó ta tìm được giá trị nhỏ nhất của biểu thức $MA^2 + MB^2$.
- Tìm giá trị lớn nhất của chu vi tam giác, giá trị lớn nhất chu vi tứ giác, ...

### c) Các thí dụ minh họa

**Thí dụ 1.** *Cho nửa đường tròn $(O; R)$ đường kính $AB$. $M$ là một điểm chuyển động trên nửa đường tròn. Xác định vị trí của điểm $M$ để $MA + \sqrt{3} \cdot MB$ đạt giá trị lớn nhất.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/572/figures/a01-fig1.svg' | relative_url }}" alt="Hình vẽ Thí dụ 1 mục 1">
</figure>

*Lời giải.* Ta có $\widehat{AMB} = 90^\circ$ (góc nội tiếp chắn nửa đường tròn). Áp dụng định lí Pythagore cho tam giác $MAB$ vuông tại $M$, ta có:
$$MA^2 + MB^2 = AB^2 = 4R^2.$$
Áp dụng bất đẳng thức Bunyakovsky, ta có:
$$MA + \sqrt{3} \cdot MB \le \sqrt{(1^2 + (\sqrt{3})^2)(MA^2 + MB^2)} = \sqrt{4 \cdot 4R^2} = 4R \quad \text{(không đổi)}.$$
Dấu "$=$" xảy ra khi $\dfrac{MA}{1} = \dfrac{MB}{\sqrt{3}} \Leftrightarrow \dfrac{MB}{MA} = \sqrt{3} \Leftrightarrow \tan A = \sqrt{3} \Leftrightarrow \widehat{A} = 60^\circ$.

Vậy $MA + \sqrt{3} \cdot MB$ đạt giá trị lớn nhất là $4R$ khi $M$ nằm trên nửa đường tròn và $\widehat{A} = 60^\circ$.

**Thí dụ 2.** *Cho đường tròn $(O; R)$ đường kính $AC$, điểm $B$ thay đổi trên đường tròn và $B$ không trùng với $A, C$ sao cho $BC > BA$. Kẻ dây cung $BD \perp AC$ tại $H$. Trên $HC$ lấy điểm $E$ sao cho $E$ đối xứng với $A$ qua $H$. Đường tròn $(O')$ đường kính $EC$ cắt $BC$ tại $I$ ($I \ne C$). Tìm vị trí của điểm $B$ để chu vi tam giác $IHO'$ đạt giá trị lớn nhất.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/572/figures/a01-fig2.svg' | relative_url }}" alt="Hình vẽ Thí dụ 2 mục 1">
</figure>

*Lời giải.* Chứng minh được tứ giác $ABED$ là hình thoi $\Rightarrow DE \parallel AB$, mà $EI \parallel AB$ (cùng $\perp BC$) $\Rightarrow D, E, I$ thẳng hàng $\Rightarrow \widehat{E_1} = \widehat{E_2}$ (đối đỉnh).

Vì $\triangle O'IE$ cân tại $O'$ nên $\widehat{E_1} = \widehat{I_2}$, do đó:
$$\widehat{I_2} = \widehat{E_2} \quad (1).$$
Lại vì $\triangle BID$ vuông tại $I$, $IH$ là đường trung tuyến nên suy ra: $HI = HD \Rightarrow \triangle HID$ cân tại $H \Rightarrow \widehat{I_1} = \widehat{D_1}$ (2).

Từ (1) và (2) suy ra $\widehat{I_1} + \widehat{I_2} = \widehat{D_1} + \widehat{E_2} = 90^\circ \Rightarrow \triangle IHO'$ vuông tại $I$.

Ta có, chu vi $\triangle IHO'$ bằng $C_{\triangle IHO'} = IH + IO' + HO'$, trong đó $HO' = \dfrac{1}{2} AC = R$ (không đổi). Do đó chu vi $\triangle IHO'$ lớn nhất $\Leftrightarrow IH + IO'$ lớn nhất.

Áp dụng bất đẳng thức Bunyakovsky, ta có:
$$(IH + IO')^2 = (1 \cdot IH + 1 \cdot IO')^2 \le (1^2 + 1^2)(IH^2 + IO'^2) = 2 \cdot HO'^2 = 2R^2$$
$$\Rightarrow IH + IO' \le R\sqrt{2} \Rightarrow C_{\triangle IHO'} \le R\sqrt{2} + R.$$
Dấu "$=$" xảy ra $\Leftrightarrow IH = IO' \Leftrightarrow \triangle IHO'$ vuông cân tại $I \Rightarrow \widehat{IO'H} = 45^\circ \Rightarrow \widehat{ACB} = 22{,}5^\circ \Rightarrow B$ nằm trên $\overparen{AC}$ sao cho $\text{sđ}\,\overparen{AB} = \dfrac{1}{4}\text{sđ}\,\overparen{AC}$.

Vậy chu vi $\triangle IHO'$ lớn nhất bằng $R\sqrt{2} + R$. Dấu "$=$" xảy ra $\Leftrightarrow B$ nằm trên $\overparen{AC}$ sao cho $\text{sđ}\,\overparen{AB} = \dfrac{1}{4}\text{sđ}\,\overparen{AC}$. Có 2 vị trí của điểm $B$ như vậy.

**Thí dụ 3.** *Một nhà địa chất học đang ở tại điểm $A$ trên sa mạc. Anh ấy muốn đến điểm $B$ và cách $A$ một khoảng là $70\text{ km}$. Trong sa mạc thì xe anh ấy chỉ có thể di chuyển với vận tốc là $30\text{ km/h}$. Nhà địa chất ấy phải đến được điểm $B$ sau $2\text{ h}$. Vì vậy nếu anh ấy đi thẳng từ $A$ đến $B$ sẽ không thể đến đúng giờ. May mắn thay có một con đường nhựa song song với đường nối $A$ và $B$ và cách $AB$ một đoạn $10\text{ km}$. Trên đường nhựa này thì xe của nhà địa chất học này có thể di chuyển với vận tốc $50\text{ km/h}$. Làm thế nào để nhà địa chất học đến sớm nhất (đảm bảo trong khung giờ cho phép).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/572/figures/a01-fig3.svg' | relative_url }}" alt="Hình vẽ Thí dụ 3 mục 1">
</figure>

*Lời giải.* Xét hình vẽ như trên. Chia quãng đường đi được theo ba giai đoạn sau:
- *Giai đoạn 1:* Đi từ $A$ đến $C$ (từ sa mạc đến đường nhựa song song).
- *Giai đoạn 2:* Đi từ $C$ đến $D$ (một quãng đường trên đường nhựa).
- *Giai đoạn 3:* Đi từ $D$ đến $B$ (từ điểm kết thúc $D$ trên đường nhựa đi tiếp đến $B$ qua sa mạc).

Đặt $HC = x$, $DK = y$ ($0 < x, y < 70$).
- Quãng đường đi từ $A \to C$ là $\sqrt{x^2 + 10^2}$ (km), thời gian đi trên sa mạc với vận tốc $30\text{ km/h}$ là $t_1 = \dfrac{\sqrt{x^2 + 10^2}}{30}$ (h).
- Quãng đường đi từ $D \to B$ là $\sqrt{y^2 + 10^2}$ (km), thời gian đi trên sa mạc với vận tốc $30\text{ km/h}$ là $t_2 = \dfrac{\sqrt{y^2 + 10^2}}{30}$ (h).
- Quãng đường đi từ $C \to D$ là $CD = 70 - (x + y)$ (km), thời gian đi với vận tốc $50\text{ km/h}$ là $t_3 = \dfrac{70 - (x + y)}{50}$ (h).

Tổng thời gian mà nhà địa chất học đi từ $A$ đến $B$ là:
$$T = t_1 + t_2 + t_3 = \frac{\sqrt{x^2 + 10^2}}{30} + \frac{\sqrt{y^2 + 10^2}}{30} + \frac{70 - (x + y)}{50}.$$
Áp dụng bất đẳng thức Bunyakovsky, ta có:
$$\sqrt{x^2 + 10^2} = \sqrt{(x^2 + 10^2)\left(\frac{9}{25} + \frac{16}{25}\right)} \ge \frac{3}{5} x + \frac{4}{5} \cdot 10 = \frac{3}{5} x + 8 \Rightarrow \frac{\sqrt{x^2 + 10^2}}{30} \ge \frac{1}{30}\left(\frac{3x}{5} + 8\right).$$
Dấu "$=$" xảy ra khi $\dfrac{3}{5} : x = \dfrac{4}{5} : 10 \Leftrightarrow \dfrac{3}{5} : x = \dfrac{2}{25} \Leftrightarrow x = \dfrac{15}{2}$.

Tương tự, ta cũng có $\dfrac{\sqrt{y^2 + 10^2}}{30} \ge \dfrac{1}{30}\left(\dfrac{3y}{5} + 8\right)$, dấu "$=$" xảy ra khi $y = \dfrac{15}{2}$.

Suy ra:
$$T \ge \frac{1}{30}\left(\frac{3x}{5} + 8\right) + \frac{1}{30}\left(\frac{3y}{5} + 8\right) + \frac{70 - (x + y)}{50} = \frac{x}{50} + \frac{4}{15} + \frac{y}{50} + \frac{4}{15} + \frac{7}{5} - \frac{x}{50} - \frac{y}{50} = \frac{29}{15}.$$
Đẳng thức xảy ra khi và chỉ khi $x = y = \dfrac{15}{2}$. Vậy thời gian mà nhà địa chất đi từ $A$ đến $B$ ít nhất là $\dfrac{29}{15}$ (h).

## 2. Phương pháp sử dụng bất đẳng thức Cauchy

### a) Kiến thức cần nhớ

**Bất đẳng thức Cauchy:** Cho $n$ số $a_1; a_2; \dots; a_n$ không âm, ta có:
$$\frac{a_1 + a_2 + \dots + a_n}{n} \ge \sqrt[n]{a_1 a_2 \dots a_n}.$$
Dấu "$=$" xảy ra khi và chỉ khi $a_1 = a_2 = \dots = a_n$.

### b) Dấu hiệu các bài toán cực trị hình học phẳng giải bằng phương pháp sử dụng bất đẳng thức Cauchy

- Tìm giá trị nhỏ nhất của biểu thức $a \cdot MA + b \cdot MB$, trong đó $a, b > 0$ và $MA \cdot MB = \text{const}$. Khi đó áp dụng bất đẳng thức Cauchy ta có $a \cdot MA + b \cdot MB \ge 2\sqrt{ab \cdot MA \cdot MB}$, từ đó tìm được giá trị nhỏ nhất của $a \cdot MA + b \cdot MB$.
- Tìm giá trị lớn nhất của $MA \cdot MB$, trong đó $MA + MB = \text{const}$. Khi đó áp dụng bất đẳng thức Cauchy ta có $MA \cdot MB \le \dfrac{(MA + MB)^2}{4}$, từ đó tìm được giá trị lớn nhất của $MA \cdot MB$.

### c) Các thí dụ minh họa

**Thí dụ 1.** *Cho điểm $M$ thay đổi bên ngoài đường tròn $(O; R)$, từ $M$ kẻ tiếp tuyến $MA$ với đường tròn ($A$ là tiếp điểm), đường thẳng qua $O$ vuông góc với $OM$ cắt tiếp tuyến $MA$ tại $B$. Tìm vị trí điểm $M$ để tam giác $MOB$ có diện tích nhỏ nhất.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/572/figures/a01-fig4.svg' | relative_url }}" alt="Hình vẽ Thí dụ 1 mục 2">
</figure>

*Lời giải.* Ta có:
$$S_{\triangle MOB} = \frac{1}{2} OA \cdot MB = \frac{1}{2} R \cdot MB = \frac{1}{2} R (MA + AB).$$
Áp dụng hệ thức lượng vào $\triangle MOB$ vuông tại $O$ ta có $MA \cdot AB = OA^2 = R^2$ (không đổi).

Áp dụng bất đẳng thức Cauchy, ta có:
$$MA + AB \ge 2\sqrt{MA \cdot AB} = 2\sqrt{R^2} = 2R.$$
Khi đó $S_{\triangle MOB} \ge \dfrac{1}{2} R \cdot 2R = R^2$. Dấu "$=$" xảy ra $\Leftrightarrow MA = AB = R \Leftrightarrow OM = R\sqrt{2}$ hay $M$ nằm trên đường tròn tâm $O$ bán kính bằng $R\sqrt{2}$.

**Thí dụ 2.** *Cho đường tròn $(O; R)$ đường kính $AB$ cố định và đường kính $CD$ thay đổi không trùng với $AB$, tiếp tuyến tại $A$ của đường tròn cắt các đường thẳng $BC, BD$ lần lượt tại $E, F$. Gọi $P, Q$ lần lượt là trung điểm của $AE, AF$. Xác định vị trí của đường kính $CD$ để tam giác $BPQ$ có diện tích nhỏ nhất.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/572/figures/a01-fig5.svg' | relative_url }}" alt="Hình vẽ Thí dụ 2 mục 2">
</figure>

*Lời giải.* Ta có:
$$S_{\triangle BPQ} = \frac{1}{2} BA \cdot PQ = R (PA + AQ) = \frac{1}{2} R (AE + AF).$$
Áp dụng hệ thức lượng vào $\triangle BEF$ vuông tại $B$ với đường cao $BA$, ta có: $AE \cdot AF = AB^2 = 4R^2$.

Áp dụng bất đẳng thức Cauchy, ta có:
$$AE + AF \ge 2\sqrt{AE \cdot AF} = 2\sqrt{4R^2} = 4R.$$
Khi đó $S_{\triangle BPQ} \ge \dfrac{1}{2} R \cdot 4R = 2R^2$.

Dấu "$=$" xảy ra $\Leftrightarrow AE = AF \Leftrightarrow \triangle BEF$ vuông cân tại $B \Leftrightarrow ACBD$ là hình vuông $\Leftrightarrow CD \perp AB$.

Vậy khi đường kính $CD$ vuông góc với đường kính $AB$ thì $\triangle BPQ$ có diện tích nhỏ nhất bằng $2R^2$.

**Thí dụ 3.** *Một cái ao hình chữ nhật, tại một góc nhỏ của ao người ta đóng một cái cọc ở vị trí $K$ cách bờ $AB$ là $1\text{ m}$ và cách bờ $AC$ là $8\text{ m}$, rồi dùng một cây sào ngăn một góc nhỏ của ao để thả bèo (phần in đậm như hình vẽ). Tính chiều dài ngắn nhất của cây sào để cây sào có thể đồng thời chạm vào hai bờ $AB, AC$ và vào cái cọc $K$ (bỏ qua đường kính của cây sào và của cái cọc).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/572/figures/a01-fig6.svg' | relative_url }}" alt="Hình vẽ Thí dụ 3 mục 2">
</figure>

*Lời giải.* Gọi $P, Q$ lần lượt là giao điểm của cây sào với hai bờ $AB, AC$. $E, F$ lần lượt là hình chiếu của $K$ trên $AB, AC$. Khi đó $KE = AF = 1\text{ m}$, $KF = AE = 8\text{ m}$.

Ta có $KE \parallel AQ \Rightarrow \dfrac{KE}{AQ} = \dfrac{PE}{PA} \Rightarrow \dfrac{KE}{AF + FQ} = \dfrac{PE}{PE + EA} \Rightarrow \dfrac{1}{1 + FQ} = \dfrac{PE}{PE + 8} \Rightarrow 1 + FQ = \dfrac{PE + 8}{PE} = 1 + \dfrac{8}{PE} \Rightarrow FQ = \dfrac{8}{PE}$.

Áp dụng định lí Pythagore cho $\triangle APQ$ vuông tại $A$, ta có:
$$PQ^2 = AP^2 + AQ^2 = (AE + PE)^2 + (AF + QF)^2 = (8 + PE)^2 + \left(1 + \frac{8}{PE}\right)^2$$
$$= 64 + 16PE + PE^2 + 1 + \frac{16}{PE} + \frac{64}{PE^2} = \left(8PE + 8PE + \frac{64}{PE^2}\right) + \left(PE^2 + \frac{8}{PE} + \frac{8}{PE}\right) + 65.$$
Áp dụng bất đẳng thức Cauchy cho 3 số dương, ta có:
$$PQ^2 \ge 3\sqrt[3]{8PE \cdot 8PE \cdot \frac{64}{PE^2}} + 3\sqrt[3]{PE^2 \cdot \frac{8}{PE} \cdot \frac{8}{PE}} + 65 = 3 \cdot 16 + 3 \cdot 4 + 65 = 125 \Rightarrow PQ \ge 5\sqrt{5}.$$
Dấu "$=$" xảy ra $\Leftrightarrow \begin{cases} PE = 2 \\ QF = 4 \end{cases} \Leftrightarrow \begin{cases} AP = 10 \\ AQ = 5 \end{cases}$.

(Dễ kiểm tra với $AP = 10, AQ = 5$ thì $K$ thuộc cạnh $PQ$). Vậy chiều dài ngắn nhất của cây sào để cây sào có thể đồng thời chạm vào hai bờ $AB, AC$ và vào cái cọc $K$ là $5\sqrt{5}\text{ m}$.

## 3. Phương pháp sử dụng bất đẳng thức Minkowski

### a) Kiến thức cần nhớ

**Bất đẳng thức Minkowski:** Cho hai dãy số thực $(a_1, a_2, \dots, a_n)$ và $(b_1, b_2, \dots, b_n)$. Khi đó ta luôn có:
$$\sqrt{a_1^2 + b_1^2} + \sqrt{a_2^2 + b_2^2} + \dots + \sqrt{a_n^2 + b_n^2} \ge \sqrt{(a_1 + a_2 + \dots + a_n)^2 + (b_1 + b_2 + \dots + b_n)^2}.$$
Dấu "$=$" xảy ra $\Leftrightarrow \exists t \in \mathbb{R} : a_i = t b_i \ (i = 1, 2, \dots, n) \Leftrightarrow \dfrac{a_1}{b_1} = \dfrac{a_2}{b_2} = \dots = \dfrac{a_n}{b_n} \ (b_i \ne 0)$.

### b) Dấu hiệu các bài toán cực trị hình học phẳng giải bằng phương pháp sử dụng bất đẳng thức Minkowski

- Tìm giá trị nhỏ nhất của biểu thức có dạng $\sqrt{a^2 + b^2} + \sqrt{c^2 + d^2}$, trong đó $a, b, c, d \in \mathbb{R}$. Khi đó áp dụng bất đẳng thức Minkowski ta có $\sqrt{a^2 + b^2} + \sqrt{c^2 + d^2} \ge \sqrt{(a + c)^2 + (b + d)^2}$, dấu "$=$" xảy ra $\Leftrightarrow ad = bc$.
- Tìm giá trị lớn nhất của biểu thức có dạng $\sqrt{(a + c)^2 + (b + d)^2}$, trong đó $a, b, c, d \in \mathbb{R}$. Khi đó áp dụng bất đẳng thức Minkowski ta có $\sqrt{(a + c)^2 + (b + d)^2} \le \sqrt{a^2 + b^2} + \sqrt{c^2 + d^2}$, dấu "$=$" xảy ra $\Leftrightarrow ad = bc$.

### c) Các thí dụ minh họa

**Thí dụ 1.** *Hai vị trí $A$ và $B$ cách nhau $615\text{ m}$ và cùng nằm về một phía bờ sông. Khoảng cách từ $A, B$ đến bờ sông lần lượt là $118\text{ m}$ và $487\text{ m}$ (như hình vẽ). Một người đi từ $A$ đến bờ sông để lấy nước mang về $B$. Đoạn đường ngắn nhất mà người đó có thể đi được bằng bao nhiêu mét (làm tròn đến mét).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/572/figures/a01-fig7.svg' | relative_url }}" alt="Hình vẽ Thí dụ 1 mục 3">
</figure>

*Lời giải.* Gọi $C, D$ lần lượt là hình chiếu vuông góc của $A, B$ trên bờ sông. Kẻ $AF \perp BD$.

Ta có $BF = 487 - 118 = 369\text{ m}$.

Áp dụng định lí Pythagore cho $\triangle ABF$ vuông tại $F$, ta có: $AF = \sqrt{615^2 - 369^2} = 492\text{ (m)} = CD$.

Đặt $CE = x$ ($0 < x < 492$) $\Rightarrow ED = 492 - x$. Quãng đường người đó di chuyển là:
$$AE + EB = \sqrt{x^2 + 118^2} + \sqrt{(492 - x)^2 + 487^2}.$$
Áp dụng bất đẳng thức Minkowski, ta có:
$$AE + EB \ge \sqrt{(x + 492 - x)^2 + (118 + 487)^2} = \sqrt{608089} \approx 780.$$
Dấu "$=$" xảy ra khi $487x = 118(492 - x) \Leftrightarrow x \approx 96\text{ m}$.

Vậy quãng đường ngắn nhất người đó có thể đi được là $780\text{ m}$.

**Thí dụ 2.** *Có hai chiếc cọc cao $10\text{ m}$ và $30\text{ m}$ lần lượt đặt tại hai vị trí $A$ và $B$. Biết khoảng cách giữa hai cọc bằng $24\text{ m}$. Người ta chọn một cái chốt ở vị trí $M$ trên mặt đất nằm giữa hai chân cột để giăng dây nối đến hai đỉnh $C$ và $D$ của cọc (như hình vẽ). Hỏi ta phải đặt chốt ở vị trí nào để tổng độ dài của hai sợi dây đó là ngắn nhất.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/572/figures/a01-fig8.svg' | relative_url }}" alt="Hình vẽ Thí dụ 2 mục 3">
</figure>

*Lời giải.* Đặt $AM = x$ ($0 < x < 24$) $\Rightarrow MB = 24 - x$. Tổng độ dài của sợi dây là:
$$CM + MD = \sqrt{10^2 + x^2} + \sqrt{30^2 + (24 - x)^2}.$$
Áp dụng bất đẳng thức Minkowski, ta có:
$$CM + MD \ge \sqrt{(10 + 30)^2 + (x + 24 - x)^2} = \sqrt{2176} = 8\sqrt{34}.$$
Dấu "$=$" xảy ra $\Leftrightarrow 10(24 - x) = 30x \Leftrightarrow x = 6$.

Vậy ta phải đặt chốt ở vị trí $M$ sao cho $AM = 6\text{ m}$, $BM = 18\text{ m}$ thì tổng độ dài của sợi dây ngắn nhất bằng $8\sqrt{34}\text{ m}$.

## 4. Bài tập tự luyện

**Bài 1.** Một ngọn hải đăng đặt tại vị trí $A$ có khoảng cách đến bờ biển là $AB = 5\text{ km}$. Trên bờ biển có một cái kho ở vị trí $C$ cách $B$ một khoảng $7\text{ km}$. Người canh hải đăng có thể chèo đò từ $A$ đến $M$ trên bờ biển với vận tốc $4\text{ km/h}$ rồi đi bộ đến $C$ với vận tốc $6\text{ km/h}$. Vị trí của điểm $M$ cách $B$ một khoảng bao nhiêu để người đó đi đến kho nhanh nhất?

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/572/figures/a01-fig9.svg' | relative_url }}" alt="Hình vẽ Bài 1 tự luyện">
</figure>

**Bài 2.** Một người đàn ông muốn chèo thuyền ở vị trí $A$ tới điểm $B$ về phía hạ lưu bờ đối diện, càng nhanh càng tốt, trên một bờ sông thẳng rộng $3\text{ km}$ (như hình vẽ). Anh có thể chèo thuyền của mình trực tiếp qua sông để đến $C$ và sau đó chạy đến $B$, hoặc có thể chèo trực tiếp đến $B$, hoặc anh ta có thể chèo thuyền đến một điểm $D$ nằm giữa $C$ và $B$ và sau đó chạy đến $B$. Biết anh ấy có thể chèo thuyền $6\text{ km/h}$, chạy $8\text{ km/h}$ và quãng đường $BC = 8\text{ km}$. Biết vận tốc của dòng nước là không đáng kể so với tốc độ chèo thuyền của người đàn ông. Tìm khoảng thời gian ngắn nhất (đơn vị là giờ) để người đàn ông đến $B$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/572/figures/a01-fig10.svg' | relative_url }}" alt="Hình vẽ Bài 2 tự luyện">
</figure>

**Bài 3.** Cho đường tròn $(O; R)$ và dây $AB$ cố định sao cho khoảng cách từ $O$ đến $AB$ bằng $\dfrac{R}{2}$. Gọi $H$ là trung điểm của $AB$, tia $HO$ cắt đường tròn tại $C$. Trên cung nhỏ $AB$ lấy điểm $M$ ($M \ne A, B$), $CM$ cắt $AB$ tại $K$. Gọi $R_1, R_2$ lần lượt là bán kính của đường tròn ngoại tiếp $\triangle MAK$ và $\triangle MBK$. Xác định vị trí của điểm $M$ để $R_1 \cdot R_2$ đạt giá trị lớn nhất.

**Bài 4.** Cho đường tròn $(O; R)$ và điểm $A$ nằm ngoài đường tròn sao cho $OA = R\sqrt{2}$. Từ $A$ vẽ các tiếp tuyến $AB, AC$ với đường tròn ($B, C$ là các tiếp điểm), trên cung nhỏ $BC$ lấy điểm $M$, tiếp tuyến tại $M$ của đường tròn cắt $AB$ tại $D$ và cắt $AC$ tại $E$. Tìm vị trí của điểm $M$ để diện tích tam giác $ADE$ đạt giá trị lớn nhất.

**Bài 5.** Hai thành phố $A$ và $B$ cách nhau một con sông. Người ta xây dựng một cây cầu $EF$ bắc qua sông, biết rằng thành phố $A$ cách con sông một khoảng là $5\text{ km}$ và thành phố $B$ cách con sông một khoảng là $7\text{ km}$ (như hình vẽ), biết tổng độ dài $HE + KF = 24\text{ km}$. Hỏi cây cầu cách thành phố $A$ một khoảng là bao nhiêu để đường đi từ thành phố $A$ đến thành phố $B$ là ngắn nhất (đi theo đường $AEFB$).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/572/figures/a01-fig11.svg' | relative_url }}" alt="Hình vẽ Bài 5 tự luyện">
</figure>
