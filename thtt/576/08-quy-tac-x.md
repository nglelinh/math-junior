---
layout: thtt_article
title: "Quy tắc X"
slug: "quy-tac-x"
section: "Phương pháp giải toán"
author: "La Đại Cương (GV THPT Cam Lộ, Quảng Trị)"
issue: 576
month: 6
year: 2025
magazine_pages: "35–40, 41"
pages: "35–40, 41"
lang: vi
permalink: /thtt/576/quy-tac-x/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/576/photos/sec-phuong-phap.webp' | relative_url }}" alt="Chuyên mục Phương pháp giải toán">
</figure>

Trong quá trình học hình thì không ít lần chúng ta bắt gặp bài toán tính tỉ số đoạn thẳng hay xác định tọa độ điểm. Nếu giải quyết các bài toán này bằng cách dựng thêm các đường kẻ phụ thì nhiều trường hợp hình vẽ sẽ rối rắm và đòi hỏi nhiều thời gian để giải quyết. Nhằm giúp học sinh nhanh chóng chinh phục các khó khăn đó thì chúng tôi đã biên soạn và tập hợp lại các quy tắc (QT) hình học liên quan đến các dạng toán như thế. Tạm gọi các quy tắc trong bài viết dưới đây là *quy tắc X* vì khi thực hiện ta phải nhân chéo các số liệu. Hi vọng rằng quy tắc X cũng như nhân tố bí ẩn X sẽ giúp chúng ta giải quyết được các bài hình học một cách bất ngờ.

**Bài toán 1.** *Cho điểm $I$ chia đoạn thẳng $AB$ theo tỉ lệ $\dfrac{IA}{IB} = \dfrac{a}{b}$. Khi đó với mọi điểm $X$ trong không gian thì ta có:*

$$\overrightarrow{XI} = \frac{a\overrightarrow{XB} + b\overrightarrow{XA}}{a + b} \qquad \text{(QT1)}.$$

**Chứng minh.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/576/figures/art08-fig01.svg' | relative_url }}" alt="Hình vẽ Bài toán 1">
</figure>

Vì điểm $I$ thuộc đoạn $AB$ và $\dfrac{IA}{IB} = \dfrac{a}{b}$ nên ta có:

$$b\overrightarrow{IA} + a\overrightarrow{IB} = \vec{0} \Leftrightarrow b(\overrightarrow{IX} + \overrightarrow{XA}) + a(\overrightarrow{IX} + \overrightarrow{XB}) = \vec{0} \Leftrightarrow (a + b)\overrightarrow{XI} = b\overrightarrow{XA} + a\overrightarrow{XB} \Leftrightarrow \overrightarrow{XI} = \frac{b\overrightarrow{XA} + a\overrightarrow{XB}}{a + b}.$$

- Xét trên hệ trục $Oxy$ và cho $X$ trùng $O$ thì dựa vào **QT1** ta có $\overrightarrow{OI} = \dfrac{a\overrightarrow{OB} + b\overrightarrow{OA}}{a + b}$. Suy ra:

$$x_I = \frac{a x_B + b x_A}{a + b} \quad \text{và} \quad y_I = \frac{a y_B + b y_A}{a + b}.$$

*Chú ý.* Để việc trình bày gọn gàng, trong công thức tính hoành độ và tung độ điểm $I$ trên ta kí hiệu:

$$I = \frac{a \cdot B + b \cdot A}{a + b} \qquad \text{(QT2)},$$

với các chữ cái in hoa $I, A, B$ trong công thức chỉ tọa độ tương ứng các điểm $I, A, B$. Điều này cũng được áp dụng cho các công thức tương tự trong bài viết này.

**Thí dụ 1.** *Cho tam giác $ABC$ với $\widehat{A} = 60^\circ$, $AB = 7$, $AC = 8$. Điểm $D$ thuộc cạnh $BC$ sao cho $DB = 9DC$. Hãy xác định độ dài đoạn $AD$.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/576/figures/art08-fig02.svg' | relative_url }}" alt="Hình vẽ Thí dụ 1">
</figure>

Ta có $\overrightarrow{AC} \cdot \overrightarrow{AB} = AC \cdot AB \cdot \cos\widehat{A} = 7 \cdot 8 \cdot \dfrac{1}{2} = 28$. Vì $\dfrac{DB}{DC} = \dfrac{9}{1}$ nên theo **QT1** thì $\overrightarrow{AD} = \dfrac{1 \cdot \overrightarrow{AB} + 9 \cdot \overrightarrow{AC}}{1 + 9}$. Suy ra:

$$AD^2 = \frac{AB^2 + 81AC^2 + 18\overrightarrow{AC} \cdot \overrightarrow{AB}}{100} = \frac{7^2 + 81 \cdot 8^2 + 18 \cdot 28}{100} = \frac{5737}{100}$$

*(Lưu ý: với cách viết $9\overrightarrow{AB} + 1\overrightarrow{AC}$ khi $DC = 9DB$ sẽ cho $AD = \dfrac{\sqrt{4537}}{10}$; với $DB = 9DC$ như đề bài ta có $AD = \dfrac{\sqrt{5737}}{10}$).*

**Thí dụ 2.** *Cho đường thẳng $d \colon 3x - 4y + 1 = 0$ và các điểm $A(1; 2)$, $B(2; 1)$. Xác định tọa độ giao điểm của $AB$ với đường thẳng $d$.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/576/figures/art08-fig03.svg' | relative_url }}" alt="Hình vẽ Thí dụ 2">
</figure>

Vì $3 \cdot 1 - 4 \cdot 2 + 1 = -4 < 0$ và $3 \cdot 2 - 4 \cdot 1 + 1 = 3 > 0$ nên $A, B$ khác phía so với đường thẳng $d$. Gọi $I$ là giao điểm của $AB$ với $d$ thì ta có $I$ thuộc đoạn $AB$ và $\dfrac{IA}{IB} = \dfrac{d(A, d)}{d(B, d)} = \dfrac{4}{3}$. Theo **QT2** thì ta suy ra được:

$$I = \frac{3A + 4B}{3 + 4} = \left(\frac{11}{7}; \frac{10}{7}\right).$$

**Thí dụ 3.** *Trong hệ trục $Oxy$, cho tam giác $ABC$ với $A(1; 2)$, $B(4; 6)$, $C(-5; 10)$. Biết $D, K$ lần lượt là chân đường phân giác trong và ngoài góc $A$ của tam giác $ABC$. Tính độ dài đoạn $DK$.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/576/figures/art08-fig04.svg' | relative_url }}" alt="Hình vẽ Thí dụ 3">
</figure>

Dễ dàng xác định được $AB = 5$, $AC = 10$. Vì $D$ thuộc đoạn $BC$ và $\dfrac{DB}{DC} = \dfrac{AB}{AC} = \dfrac{1}{2}$ nên theo **QT2** thì ta có:

$$D = \frac{2B + C}{2 + 1} = \left(1; \frac{22}{3}\right).$$

Vì $\overrightarrow{KB}, \overrightarrow{KC}$ cùng chiều và $\dfrac{KB}{KC} = \dfrac{AB}{AC} = \dfrac{1}{2}$ nên $\overrightarrow{KC} = 2\overrightarrow{KB}$. Do đó $C - K = 2(B - K)$ hay là $K = 2B - C = (13; 2)$. Từ những kết quả trên thì:

$$DK = \sqrt{(13 - 1)^2 + \left(2 - \frac{22}{3}\right)^2} = \frac{4\sqrt{97}}{3}.$$

**Bài toán 2.** *Cho tam giác $SAB$ với điểm $C$ thuộc đoạn $AB$ sao cho $\dfrac{CA}{CB} = \dfrac{m}{n}$. Trên tia $SA, SB$ lấy các điểm $A', B'$ và $A'B'$ cắt $SC$ tại $C'$. Chứng minh rằng:*

$$\frac{SC}{SC'} = \frac{m \cdot \dfrac{SB}{SB'} + n \cdot \dfrac{SA}{SA'}}{m + n} \qquad \text{(QT3)}$$

*và*

$$C'A' : C'B' = m\frac{SB}{SB'} : n\frac{SA}{SA'} \qquad \text{(QT4)}.$$

**Chứng minh.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/576/figures/art08-fig05.svg' | relative_url }}" alt="Hình vẽ Bài toán 2">
</figure>

Rõ ràng ta có $\dfrac{S_{SA'B'}}{S_{SAB}} = \dfrac{SA'}{SA} \cdot \dfrac{SB'}{SB}$. Vì $\dfrac{S_{SAC}}{S_{SBC}} = \dfrac{m}{n}$ nên $S_{SAC} = \dfrac{m}{m+n}S_{SAB}$ và $S_{SBC} = \dfrac{n}{m+n}S_{SAB}$. Mặt khác ta có:

$$\frac{S_{SA'C'}}{S_{SAC}} = \frac{SA'}{SA} \cdot \frac{SC'}{SC} \Rightarrow \frac{S_{SA'C'}}{S_{SAB}} = \frac{m}{m+n} \cdot \frac{SA'}{SA} \cdot \frac{SC'}{SC}$$

và

$$\frac{S_{SB'C'}}{S_{SBC}} = \frac{SB'}{SB} \cdot \frac{SC'}{SC} \Rightarrow \frac{S_{SB'C'}}{S_{SAB}} = \frac{n}{m+n} \cdot \frac{SB'}{SB} \cdot \frac{SC'}{SC}.$$

Vì $3$ điểm $A', B', C'$ thẳng hàng nên $S_{SA'B'} = S_{SA'C'} + S_{SB'C'}$. Do đó:

$$\frac{SA'}{SA} \cdot \frac{SB'}{SB} = \frac{m}{m+n} \cdot \frac{SA'}{SA} \cdot \frac{SC'}{SC} + \frac{n}{m+n} \cdot \frac{SB'}{SB} \cdot \frac{SC'}{SC}.$$

Từ đây ta suy ra được $\dfrac{SC}{SC'} = \dfrac{m \cdot \dfrac{SB}{SB'} + n \cdot \dfrac{SA}{SA'}}{m + n}$.

Theo **QT1** thì ta có:

$$\overrightarrow{SC'} = \frac{C'B' \cdot \overrightarrow{SA'} + C'A' \cdot \overrightarrow{SB'}}{C'B' + C'A'} = \frac{C'B' \cdot \dfrac{SA'}{SA}\overrightarrow{SA} + C'A' \cdot \dfrac{SB'}{SB}\overrightarrow{SB}}{C'B' + C'A'}.$$

Mặt khác $\overrightarrow{SC'}$ cùng phương với $\overrightarrow{SC} = \dfrac{n\overrightarrow{SA} + m\overrightarrow{SB}}{n + m}$ nên ta suy ra:

$$\frac{C'B' \cdot \dfrac{SA'}{SA}}{n} = \frac{C'A' \cdot \dfrac{SB'}{SB}}{m}.$$

Do đó $C'A' : C'B' = m\dfrac{SB}{SB'} : n\dfrac{SA}{SA'}$ (đpcm).

**Thí dụ 4.** *Cho tam giác $ABC$ có $M$ là trung điểm của $AB$, $N$ là điểm thuộc cạnh $AC$ sao cho $\dfrac{AN}{AC} = \dfrac{1}{4}$, $E$ là điểm thuộc cạnh $BC$ sao cho $\dfrac{EB}{EC} = \dfrac{3}{1}$, $F$ là giao điểm của $AE$ và $MN$. Biết $H$ là điểm thuộc cạnh $BC$ và $K$ là giao điểm của $MN$ và $AH$.*

a) *Xác định các tỉ số $\dfrac{AF}{AE}$ và $\dfrac{FM}{FN}$.*

b) *Xác định vị trí điểm $H$ sao cho $AH = \dfrac{8}{3}AK$.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/576/figures/art08-fig06.svg' | relative_url }}" alt="Hình vẽ Thí dụ 4">
</figure>

a) Vì $\dfrac{EB}{EC} = \dfrac{3}{1}$ nên theo **QT3** thì ta có:

$$\frac{AE}{AF} = \frac{3 \cdot \dfrac{AC}{AN} + 1 \cdot \dfrac{AB}{AM}}{3 + 1} = \frac{3 \cdot 4 + 1 \cdot 2}{4} = \frac{7}{2} \Rightarrow \frac{AF}{AE} = \frac{2}{7}.$$

Theo **QT4** thì ta có: $FM : FN = \left(3 \cdot \dfrac{AC}{AN}\right) : \left(1 \cdot \dfrac{AB}{AM}\right) = (3 \cdot 4) : (1 \cdot 2) = 6 : 1$.

b) Đặt $\dfrac{HB}{HC} = \dfrac{x}{1}$, khi đó theo **QT3** thì ta suy ra:

$$\frac{AH}{AK} = \frac{x \cdot \dfrac{AC}{AN} + 1 \cdot \dfrac{AB}{AM}}{x + 1} = \frac{4x + 2}{x + 1} = \frac{8}{3} \Leftrightarrow x = \frac{1}{2}.$$

**Thí dụ 5.** *Cho tam giác $SAB$ với $A', B', C$ lần lượt là các điểm trên đoạn thẳng $SA, SB, AB$. Biết $\dfrac{SA'}{SA} = m$, $\dfrac{SB'}{SB} = n$, $\dfrac{CA}{CB} = \dfrac{m}{n}$ với $0 < m, n < 1$, $m + n = 1$ và $A'B'$ cắt $SC$ tại $C'$. Xác định giá trị lớn nhất của tỉ số $\dfrac{SC'}{SC}$.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/576/figures/art08-fig07.svg' | relative_url }}" alt="Hình vẽ Thí dụ 5">
</figure>

Theo **QT3** và bất đẳng thức Cauchy ta có:

$$\frac{SC}{SC'} = \frac{m \cdot \dfrac{SB}{SB'} + n \cdot \dfrac{SA}{SA'}}{m + n} = \frac{m \cdot \dfrac{1}{n} + n \cdot \dfrac{1}{m}}{1} = \frac{m^2 + n^2}{mn} \ge \frac{2mn}{mn} = 2.$$

Từ đây ta suy ra $\dfrac{SC'}{SC} \le \dfrac{1}{2}$ và dấu đẳng thức xảy ra khi $m = n = \dfrac{1}{2}$. Vậy $\max\dfrac{SC'}{SC} = \dfrac{1}{2}$.

**Bài toán 3.** *Nếu $I$ là tâm đường tròn nội tiếp của tam giác $ABC$ thì*

$$I = \frac{BC \cdot A + CA \cdot B + AB \cdot C}{BC + CA + AB} \qquad \text{(QT5)}.$$

**Chứng minh.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/576/figures/art08-fig08.svg' | relative_url }}" alt="Hình vẽ Bài toán 3">
</figure>

Đặt $a = BC, b = CA, c = AB$. Vì $AD$ là phân giác trong của $\triangle ABC$ nên $\dfrac{BD}{DC} = \dfrac{c}{b} \Leftrightarrow \dfrac{BD}{BD + DC} = \dfrac{c}{c + b} \Rightarrow BD = \dfrac{ca}{c + b}$. Theo **QT2** thì ta suy ra $D = \dfrac{b \cdot B + c \cdot C}{b + c}$ (a).

Vì $BI$ là phân giác trong của tam giác $ABD$ nên $\dfrac{IA}{ID} = \dfrac{BA}{BD}$. Theo **QT2** thì:

$$I = \frac{BD \cdot A + BA \cdot D}{BD + BA} = \frac{\dfrac{ca}{c+b} \cdot A + c \cdot D}{\dfrac{ca}{c+b} + c} = \frac{a \cdot A + (b + c) \cdot D}{a + b + c} \qquad \text{(b)}.$$

Từ (a), (b) ta suy ra $I = \dfrac{a \cdot A + b \cdot B + c \cdot C}{a + b + c}$ (đpcm).

**Bài toán 4.** *Cho tam giác $ABC$ không vuông có $AD, BE, CF$ là các đường cao, $H$ là trực tâm. Khi đó*

$$H = \frac{A \cdot \tan A + B \cdot \tan B + C \cdot \tan C}{\tan A + \tan B + \tan C} \qquad \text{(QT6)}.$$

**Chứng minh.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/576/figures/art08-fig09.svg' | relative_url }}" alt="Hình vẽ Bài toán 4">
</figure>

Không mất tính tổng quát, ta giả sử các góc $A, B, C$ nhọn (các trường hợp khác chứng minh tương tự). Từ điểm $C$, ta dựng các đường thẳng $Cx, Cy$ lần lượt song song với $AH, BH$ và cắt $BH, AH$ tại $B', A'$. Khi đó $CB'HA'$ là hình bình hành. Vì $AFHE$ và $CEHD$ là các tứ giác nội tiếp nên $\widehat{CHE} = \widehat{BAC}$, $\widehat{AHE} = \widehat{ACB}$. Do đó ta có:

- $\dfrac{HB'}{HB} = \dfrac{CA'}{HB} = \dfrac{DC}{DB} = \dfrac{AD}{DB} \cdot \dfrac{DC}{AD} = \dfrac{\tan B}{\tan C} \Rightarrow \tan B \cdot \overrightarrow{HB} = -\tan C \cdot \overrightarrow{HB'}$.
- $\dfrac{HA'}{HA} = \dfrac{CB'}{HA} = \dfrac{EC}{EA} = \dfrac{EC}{HE} \cdot \dfrac{HE}{EA} = \dfrac{\tan A}{\tan C} \Rightarrow \tan A \cdot \overrightarrow{HA} = -\tan C \cdot \overrightarrow{HA'}$.

Từ những kết quả trên thì ta suy ra được:

$$\tan A \cdot \overrightarrow{HA} + \tan B \cdot \overrightarrow{HB} = -\tan C(\overrightarrow{HB'} + \overrightarrow{HA'}) = -\tan C \cdot \overrightarrow{HC}.$$

Do đó ta có $\tan A \cdot \overrightarrow{HA} + \tan B \cdot \overrightarrow{HB} + \tan C \cdot \overrightarrow{HC} = \vec{0}$. Từ đây ta dễ dàng suy ra được $H = \dfrac{A \cdot \tan A + B \cdot \tan B + C \cdot \tan C}{\tan A + \tan B + \tan C}$ (đpcm).

**Thí dụ 6.** *Trong hệ trục $Oxy$, cho tam giác $ABC$ với $A(1; 1)$, $B(4; 5)$, $C(-2; 5)$. Xác định tọa độ tâm $I$ của đường tròn nội tiếp tam giác $ABC$.*

**Lời giải.** Dễ dàng xác định được $AB = 5$, $BC = 6$, $CA = 5$. Theo **QT5** thì ta có:

$$I = \frac{6A + 5B + 5C}{6 + 5 + 5} = \left(1; \frac{7}{2}\right).$$

**Thí dụ 7.** *Trong hệ trục $Oxy$, cho tam giác $ABC$ với $A(1; 2)$, $B(3; 7)$, $C(5; -1)$. Xác định tọa độ trực tâm $H$ của tam giác $ABC$.*

**Lời giải.** Vì $\overrightarrow{AB}(2; 5)$, $\overrightarrow{AC}(4; -3)$ nên $\cos A = \dfrac{-7}{5\sqrt{29}}$ và $\tan A = -\sqrt{\dfrac{1}{\cos^2 A} - 1} = -\dfrac{26}{7}$.

Vì $\overrightarrow{BA}(-2; -5)$, $\overrightarrow{BC}(2; -8)$ nên $\cos B = \dfrac{36}{\sqrt{29} \cdot \sqrt{68}}$ và $\tan B = \sqrt{\dfrac{1}{\cos^2 B} - 1} = \dfrac{13}{18}$.

Vì $\overrightarrow{CA}(-4; 3)$, $\overrightarrow{CB}(-2; 8)$ nên $\cos C = \dfrac{32}{5\sqrt{68}}$ và $\tan C = \sqrt{\dfrac{1}{\cos^2 C} - 1} = \dfrac{13}{16}$.

Theo **QT6** thì ta có:

$$H = \frac{-\dfrac{26}{7}A + \dfrac{13}{18}B + \dfrac{13}{16}C}{-\dfrac{26}{7} + \dfrac{13}{18} + \dfrac{13}{16}} = \left(-\frac{15}{13}; \frac{19}{13}\right).$$

**Bài toán 5.** *Cho hình chóp $S.ABC$ với $I$ là điểm nằm trong $\triangle ABC$ và thỏa mãn $x\overrightarrow{IA} + y\overrightarrow{IB} + z\overrightarrow{IC} = \vec{0}$ với $x, y, z$ dương. Các điểm $A', B', C'$ lần lượt thuộc các tia $SA, SB, SC$ sao cho $\dfrac{SA}{SA'} = a$, $\dfrac{SB}{SB'} = b$, $\dfrac{SC}{SC'} = c$. Biết $\text{mp}(A'B'C')$ cắt $SI$ tại điểm $M$. Chứng minh rằng:*

$$\frac{SI}{SM} = \frac{ax + by + cz}{x + y + z} \qquad \text{(QT7)}$$

*và*

$$ax\overrightarrow{MA'} + by\overrightarrow{MB'} + cz\overrightarrow{MC'} = \vec{0} \qquad \text{(QT8)}.$$

**Chứng minh.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/576/figures/art08-fig10.svg' | relative_url }}" alt="Hình vẽ Bài toán 5">
</figure>

Gọi $D$ là giao điểm của $AI, BC$. Vì $x\overrightarrow{IA} + y\overrightarrow{IB} + z\overrightarrow{IC} = \vec{0}$ nên ta có:

$$x\overrightarrow{IA} + y(\overrightarrow{ID} + \overrightarrow{DB}) + z(\overrightarrow{ID} + \overrightarrow{DC}) = \vec{0} \Leftrightarrow x\overrightarrow{IA} + (y + z)\overrightarrow{ID} = -y\overrightarrow{DB} - z\overrightarrow{DC}.$$

Rõ ràng $x\overrightarrow{IA} + (y + z)\overrightarrow{ID}$ có phương $IA$ và $-y\overrightarrow{DB} - z\overrightarrow{DC}$ có phương $BC$. Vì $IA$ cắt $BC$ nên $x\overrightarrow{IA} + (y + z)\overrightarrow{ID} = \vec{0}$ và $-y\overrightarrow{DB} - z\overrightarrow{DC} = \vec{0}$. Suy ra $\dfrac{DB}{DC} = \dfrac{z}{y}$ và $\dfrac{IA}{ID} = \dfrac{y + z}{x}$ (a).

Gọi $D'$ là giao điểm của $SD$ và $B'C'$. Áp dụng **QT3** cho $\triangle SBC$ ta có:

$$\frac{SD}{SD'} = \frac{z \cdot \dfrac{SC}{SC'} + y \cdot \dfrac{SB}{SB'}}{z + y} = \frac{zc + yb}{z + y} \qquad \text{(b)}.$$

Rõ ràng $M$ cũng là giao điểm của $A'D'$ và $SI$. Từ (a), (b) và **QT3** cho $\triangle SAD$ thì ta suy ra:

$$\frac{SI}{SM} = \frac{(y + z)\dfrac{SD}{SD'} + x\dfrac{SA}{SA'}}{(y + z) + x} = \frac{(y + z) \cdot \dfrac{zc + yb}{z + y} + xa}{(y + z) + x} = \frac{ax + by + cz}{x + y + z}.$$

Áp dụng **QT4** cho $\triangle SBC$ thì $D'B' : D'C' = z\dfrac{SC}{SC'} : y\dfrac{SB}{SB'} = cz : by \Rightarrow \overrightarrow{MD'} = \dfrac{cz\overrightarrow{MC'} + by\overrightarrow{MB'}}{cz + by}$ (c).

Áp dụng **QT4** cho $\triangle SAD$ thì $MA' : MD' = (y + z)\dfrac{SD}{SD'} : x\dfrac{SA}{SA'} = (zc + yb) : xa \Rightarrow \overrightarrow{MD'} = -\dfrac{ax}{cz + by}\overrightarrow{MA'}$ (d).

Từ (c) và (d) ta suy ra được $ax\overrightarrow{MA'} + by\overrightarrow{MB'} + cz\overrightarrow{MC'} = \vec{0}$ (đpcm).

**Thí dụ 8.** *Cho khối chóp $S.ABC$ có thể tích $V$ với $ABC$ là tam giác nhọn có trực tâm $H$. Mặt phẳng $(P)$ thay đổi đi qua trung điểm $M$ của $SH$ và cắt các cạnh $SA, SB, SC$ lần lượt tại $A', B', C'$. Xác định giá trị nhỏ nhất của thể tích khối tứ diện $S.A'B'C'$ theo $V$.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/576/figures/art08-fig11.svg' | relative_url }}" alt="Hình vẽ Thí dụ 8">
</figure>

Giả sử $\dfrac{SA}{SA'} = a$, $\dfrac{SB}{SB'} = b$, $\dfrac{SC}{SC'} = c$ với $a, b, c$ là các số dương. Khi đó dựa vào tỉ số thể tích thì ta có:

$$\frac{V_{S.A'B'C'}}{V_{S.ABC}} = \frac{SA'}{SA} \cdot \frac{SB'}{SB} \cdot \frac{SC'}{SC} \Rightarrow \frac{V_{S.A'B'C'}}{V} = \frac{1}{abc}.$$

Ta cần nhận xét sau.

*Nhận xét 1.* Nếu $H$ là trực tâm tam giác nhọn $ABC$ thì ta luôn có:

$$\tan A \cdot \overrightarrow{HA} + \tan B \cdot \overrightarrow{HB} + \tan C \cdot \overrightarrow{HC} = \vec{0} \qquad (*).$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/576/figures/art08-fig12.svg' | relative_url }}" alt="Hình vẽ Nhận xét 1">
</figure>

Thật vậy, gọi $D, E, F$ là chân các đường cao vẽ từ $A, B, C$ tương ứng. Từ $C$ kẻ đường thẳng song song với $AD$ cắt $BE$ tại $B'$; kẻ đường thẳng song song với $BE$ cắt $AD$ tại $A'$. Khi đó $CA'HB'$ là hình bình hành. Suy ra $\overrightarrow{HC} = \overrightarrow{HA'} + \overrightarrow{HB'}$. Ta có:

$$\frac{HB'}{HB} = \frac{DC}{DB} = \frac{AD\cot C}{AD\cot B} = \frac{\tan B}{\tan C} \Rightarrow \overrightarrow{HB'} = -\frac{\tan B}{\tan C}\overrightarrow{HB};$$

$$\frac{HA'}{HA} = \frac{EC}{EA} = \frac{BE\cot C}{BE\cot A} = \frac{\tan A}{\tan C} \Rightarrow \overrightarrow{HA'} = -\frac{\tan A}{\tan C}\overrightarrow{HA}.$$

Do đó $\overrightarrow{HC} = -\dfrac{\tan A}{\tan C}\overrightarrow{HA} - \dfrac{\tan B}{\tan C}\overrightarrow{HB} \Leftrightarrow \tan A \cdot \overrightarrow{HA} + \tan B \cdot \overrightarrow{HB} + \tan C \cdot \overrightarrow{HC} = \vec{0}$. Vậy $(*)$ được chứng minh.

Vì tam giác $ABC$ nhọn nên $\tan A, \tan B, \tan C$ là các số thực dương. Theo **QT7** thì ta có:

$$2 = \frac{SH}{SM} = \frac{a\tan A + b\tan B + c\tan C}{\tan A + \tan B + \tan C} \ge \frac{3\sqrt[3]{abc\tan A\tan B\tan C}}{\tan A + \tan B + \tan C}.$$

Suy ra $\dfrac{1}{abc} \ge \dfrac{27\tan A\tan B\tan C}{8(\tan A + \tan B + \tan C)^3}$. Do đó:

$$V_{S.A'B'C'} \ge \frac{27\tan A\tan B\tan C}{8(\tan A + \tan B + \tan C)^3} \cdot V$$

và đẳng thức xảy ra khi $\dfrac{1}{a} = \dfrac{3\tan A}{2(\tan A + \tan B + \tan C)}$, $\dfrac{1}{b} = \dfrac{3\tan B}{2(\tan A + \tan B + \tan C)}$, $\dfrac{1}{c} = \dfrac{3\tan C}{2(\tan A + \tan B + \tan C)}$.

Vậy $\min V_{S.A'B'C'} = \dfrac{27\tan A\tan B\tan C}{8(\tan A + \tan B + \tan C)^3} \cdot V$.

**Thí dụ 9.** *Cho hình chóp $S.ABC$ với đáy $ABC$ có tâm đường tròn nội tiếp $I$. Mặt phẳng $(P)$ đi qua trung điểm $M$ của $SI$ và cắt các tia $SA, SB, SC$ lần lượt tại $A', B', C'$. Hãy xác định giá trị của $f = \dfrac{SA'}{SA} + \dfrac{SB'}{SB} + \dfrac{SC'}{SC}$, biết rằng $M$ là trọng tâm tam giác $A'B'C'$.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/576/figures/art08-fig13.svg' | relative_url }}" alt="Hình vẽ Thí dụ 9">
</figure>

Giả sử $\dfrac{SA}{SA'} = a$, $\dfrac{SB}{SB'} = b$, $\dfrac{SC}{SC'} = c$ với $a, b, c$ là các số thực dương. Ta cần nhận xét sau.

*Nhận xét 2.* Cho tam giác $ABC$ với các cạnh $BC = a$, $CA = b$, $AB = c$ và $I$ là tâm đường tròn nội tiếp tam giác. Khi đó ta có:

$$a\overrightarrow{IA} + b\overrightarrow{IB} + c\overrightarrow{IC} = \vec{0} \qquad (**).$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/576/figures/art08-fig14.svg' | relative_url }}" alt="Hình vẽ Nhận xét 2">
</figure>

Thật vậy, gọi $D = AI \cap BC$, $E = BI \cap AC$. Từ $C$ kẻ $Cx \parallel AI$ cắt $BI$ tại $B'$, kẻ $Cy \parallel BI$ cắt $AI$ tại $A'$. Khi đó $CA'IB'$ là hình bình hành, do đó $\overrightarrow{IC} = \overrightarrow{IA'} + \overrightarrow{IB'}$. Ta có:

$$\frac{IB'}{IB} = \frac{DC}{DB} = \frac{AC}{AB} = \frac{b}{c} \Rightarrow \overrightarrow{IB'} = -\frac{b}{c}\overrightarrow{IB}; \qquad \frac{IA'}{IA} = \frac{EC}{EA} = \frac{BC}{AB} = \frac{a}{c} \Rightarrow \overrightarrow{IA'} = -\frac{a}{c}\overrightarrow{IA}.$$

Do đó $\overrightarrow{IC} = -\dfrac{a}{c}\overrightarrow{IA} - \dfrac{b}{c}\overrightarrow{IB} \Leftrightarrow a\overrightarrow{IA} + b\overrightarrow{IB} + c\overrightarrow{IC} = \vec{0}$. Vậy $(**)$ được chứng minh.

Theo **QT8** thì $a \cdot BC \cdot \overrightarrow{MA'} + b \cdot CA \cdot \overrightarrow{MB'} + c \cdot AB \cdot \overrightarrow{MC'} = \vec{0}$ (a). Vì $M$ là trọng tâm $\triangle A'B'C'$ nên $\overrightarrow{MA'} + \overrightarrow{MB'} + \overrightarrow{MC'} = \vec{0}$ (b). Từ (a), (b) thì ta suy ra được $a \cdot BC = b \cdot CA = c \cdot AB$.

Mặt khác theo **QT7** thì $2 = \dfrac{SI}{SM} = \dfrac{a \cdot BC + b \cdot CA + c \cdot AB}{AB + BC + CA}$. Từ những kết quả trên thì ta suy ra:

$$a = \frac{2(AB + BC + CA)}{3BC}, \qquad b = \frac{2(AB + BC + CA)}{3CA}, \qquad c = \frac{2(AB + BC + CA)}{3AB}.$$

Do đó ta có:

$$f = \frac{SA'}{SA} + \frac{SB'}{SB} + \frac{SC'}{SC} = \frac{1}{a} + \frac{1}{b} + \frac{1}{c} = \frac{3(BC + CA + AB)}{2(AB + BC + CA)} = \frac{3}{2}.$$

## BÀI TẬP TỰ LUYỆN

**Bài 1.** Trong hệ trục $Oxy$, cho tam giác $ABC$ với $A(1; 2)$, $B(3; 4)$, $C(7; -1)$. Xác định tọa độ điểm $M$ nằm trong tam giác $ABC$ sao cho $S_{MAB} : S_{MBC} : S_{MCA} = 1 : 2 : 3$.

**Bài 2.** Cho tam giác $ABC$ đều với $M, N$ thuộc cạnh $AB$ sao cho $AN = NM = MB$. Điểm $K$ thuộc cạnh $BC$ và $AK$ cắt $CN, CM$ lần lượt tại $N', M'$. Biết $AN' = 2N'M'$, hãy xác định tỉ số $\dfrac{M'A}{M'K}$.

**Bài 3.** Cho tam giác $ABC$ với $M$ thuộc cạnh $BC$ sao cho $MC = 3MB$. Điểm $K$ thuộc đoạn $AM$ sao cho $KA = 3KM$ và điểm $I$ thuộc đoạn $KC$ sao cho $IC = 3IK$. Chứng minh $AI$ không đi qua trung điểm của $BC$.

**Bài 4.** Cho tứ diện gần đều $S.ABC$ với $O$ là tâm đường tròn ngoại tiếp tam giác $ABC$. Mặt phẳng $(P)$ đi qua trung điểm $M$ của $SO$ và cắt các cạnh $SA, SB, SC$ lần lượt tại $A', B', C'$. Hãy xác định mặt phẳng $(P)$ biết rằng tam giác $A'B'C'$ đều.

**Bài 5.** Cho hình chóp $S.ABC$ với các điểm $A', B', C'$ lần lượt thuộc đường thẳng $SA, SB, SC$ sao cho $SA' = BC$, $SB' = CA$, $SC' = AB$. Biết $G'$ là trọng tâm tam giác $A'B'C'$ và $SG'$ cắt mặt phẳng $(ABC)$ tại điểm $G$. Hãy xác định tỉ số diện tích $\dfrac{S_{BGC}}{S_{ABC}}$.
