---
layout: thtt_article
title: "Quy tắc X"
slug: "08-quy-tac-x"
section: "Phương pháp giải toán"
author: "La Đại Cương (GV THPT Cam Lộ, Quảng Trị)"
issue: 576
month: 6
year: 2025
magazine_pages: "35–40, 41"
lang: vi
permalink: /thtt/576/08-quy-tac-x/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/576/photos/sec-ppgiaitoan.webp' | relative_url }}" alt="Chuyên mục Phương pháp giải toán">
</figure>

Trong quá trình học hình thì không ít lần chúng ta bắt gặp bài toán tính tỉ số đoạn thẳng hay xác định tọa độ điểm. Nếu giải quyết các bài toán này bằng cách dựng thêm các đường kẻ phụ thì nhiều trường hợp hình vẽ sẽ rối rắm và đòi hỏi nhiều thời gian để giải quyết. Nhằm giúp học sinh nhanh chóng chinh phục các khó khăn đó thì chúng tôi đã biên soạn và tập hợp lại các quy tắc (QT) hình học liên quan đến các dạng toán như thế. Tạm gọi các quy tắc trong bài viết dưới đây là quy tắc X vì khi thực hiện ta phải nhân chéo các số liệu. Hi vọng rằng quy tắc X cũng như nhân tố bí ẩn X sẽ giúp chúng ta giải quyết được các bài hình học một cách bất ngờ.

**Bài toán 1.** *Cho điểm $I$ chia đoạn thẳng $AB$ theo tỉ lệ $\dfrac{IA}{IB} = \dfrac{a}{b}$. Khi đó với mọi điểm $X$ trong không gian thì ta có:*
$$\overrightarrow{XI} = \frac{a\cdot\overrightarrow{XB} + b\cdot\overrightarrow{XA}}{a + b} \quad \text{(QT1)}.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/576/figures/fig-08-bt1.svg' | relative_url }}" alt="Minh họa Bài toán 1 — Quy tắc QT1">
</figure>

**Chứng minh.** Vì điểm $I$ thuộc đoạn $AB$ và $\dfrac{IA}{IB} = \dfrac{a}{b}$ nên ta có:
$$b\cdot\overrightarrow{IA} + a\cdot\overrightarrow{IB} = \vec{0} \iff b\left(\overrightarrow{IX} + \overrightarrow{XA}\right) + a\left(\overrightarrow{IX} + \overrightarrow{XB}\right) = \vec{0}$$
$$\iff (a + b)\overrightarrow{XI} = b\cdot\overrightarrow{XA} + a\cdot\overrightarrow{XB} \iff \overrightarrow{XI} = \frac{b\cdot\overrightarrow{XA} + a\cdot\overrightarrow{XB}}{a + b}.$$

- Xét trên hệ trục $Oxy$ và cho $X$ trùng $O$ thì dựa vào **QT1** ta có $\overrightarrow{OI} = \dfrac{a\cdot\overrightarrow{OB} + b\cdot\overrightarrow{OA}}{a + b}$. Suy ra:
$$x_I = \frac{a\cdot x_B + b\cdot x_A}{a + b} \quad \text{và} \quad y_I = \frac{a\cdot y_B + b\cdot y_A}{a + b}.$$

*Chú ý.* Để việc trình bày gọn gàng, trong công thức tính hoành độ và tung độ điểm $I$ trên ta kí hiệu:
$$I = \frac{a\cdot B + b\cdot A}{a + b} \quad \text{(QT2)},$$
với các chữ cái in hoa $I, A, B$ trong công thức chỉ tọa độ tương ứng các điểm $I, A, B$. Điều này cũng được áp dụng cho các công thức tương tự trong bài viết này.

**Thí dụ 1.** *Cho tam giác $ABC$ với $\widehat{A} = 60^\circ,\; AB = 7,\; AC = 8$. Điểm $D$ thuộc cạnh $BC$ sao cho $DB = 9\cdot DC$. Hãy xác định độ dài đoạn $AD$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/576/figures/fig-08-td1.svg' | relative_url }}" alt="Hình vẽ Thí dụ 1">
</figure>

**Lời giải.** Ta có $\overrightarrow{AC}\cdot\overrightarrow{AB} = AC\cdot AB\cdot\cos\widehat{A} = 7 \cdot 8 \cdot \dfrac{1}{2} = 28$. Vì $\dfrac{DB}{DC} = \dfrac{9}{1}$ nên theo **QT1** thì $\overrightarrow{AD} = \dfrac{1\cdot\overrightarrow{AC} + 9\cdot\overrightarrow{AB}}{1 + 9}$. Suy ra:
$$AD^2 = \frac{AC^2 + 81AB^2 + 18\overrightarrow{AC}\cdot\overrightarrow{AB}}{100} = \frac{8^2 + 81\cdot 7^2 + 18\cdot 28}{100} = \frac{4537}{100}.$$
Do đó ta có $AD = \dfrac{\sqrt{4537}}{10}$.

**Thí dụ 2.** *Cho đường thẳng $d\colon 3x - 4y + 1 = 0$ và các điểm $A(1; 2),\; B(2; 1)$. Xác định tọa độ giao điểm của $AB$ với đường thẳng $d$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/576/figures/fig-08-td2.svg' | relative_url }}" alt="Hình vẽ Thí dụ 2">
</figure>

**Lời giải.** Vì $3\cdot 1 - 4\cdot 2 + 1 = -4 < 0$ và $3\cdot 2 - 4\cdot 1 + 1 = 3 > 0$ nên $A, B$ khác phía so với đường thẳng $d$. Gọi $I$ là giao điểm của $AB$ với $d$ thì ta có $I$ thuộc đoạn $AB$ và $\dfrac{IA}{IB} = \dfrac{d(A, d)}{d(B, d)} = \dfrac{4}{3}$. Theo **QT2** thì ta suy ra được:
$$I = \frac{3A + 4B}{3 + 4} = \left(\frac{11}{7};\; \frac{10}{7}\right).$$

**Thí dụ 3.** *Trong hệ trục $Oxy$, cho tam giác $ABC$ với $A(1; 2),\; B(4; 6),\; C(-5; 10)$. Biết $D, K$ lần lượt là chân đường phân giác trong và ngoài góc $A$ của tam giác $ABC$. Tính độ dài đoạn $DK$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/576/figures/fig-08-td3.svg' | relative_url }}" alt="Hình vẽ Thí dụ 3">
</figure>

**Lời giải.** Dễ dàng xác định được $AB = 5,\; AC = 10$. Vì $D$ thuộc đoạn $BC$ và $\dfrac{DB}{DC} = \dfrac{AB}{AC} = \dfrac{1}{2}$ nên theo **QT2** thì ta có:
$$D = \frac{2B + C}{2 + 1} = \left(1;\; \frac{22}{3}\right).$$
Vì $\overrightarrow{KB}, \overrightarrow{KC}$ cùng chiều và $\dfrac{KB}{KC} = \dfrac{AB}{AC} = \dfrac{1}{2}$ nên $\overrightarrow{KC} = 2\overrightarrow{KB}$. Do đó $C - K = 2(B - K)$ hay là $K = 2B - C = (13; 2)$. Từ những kết quả trên thì:
$$DK = \sqrt{(13 - 1)^2 + \left(2 - \frac{22}{3}\right)^2} = \frac{4\sqrt{97}}{3}.$$

**Bài toán 2.** *Cho tam giác $SAB$ với điểm $C$ thuộc đoạn $AB$ sao cho $\dfrac{CA}{CB} = \dfrac{m}{n}$. Trên tia $SA, SB$ lấy các điểm $A', B'$ và $A'B'$ cắt $SC$ tại $C'$. Chứng minh rằng:*
$$\frac{SC}{SC'} = \frac{m\cdot\dfrac{SB}{SB'} + n\cdot\dfrac{SA}{SA'}}{m + n} \quad \text{(QT3)} \qquad \text{và} \qquad C'A' : C'B' = m\frac{SB}{SB'} : n\frac{SA}{SA'} \quad \text{(QT4)}.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/576/figures/fig-08-bt2.svg' | relative_url }}" alt="Hình vẽ Bài toán 2 — Quy tắc QT3, QT4">
</figure>

**Chứng minh.** Rõ ràng ta có $\dfrac{S_{SA'B'}}{S_{SAB}} = \dfrac{SA'}{SA}\cdot\dfrac{SB'}{SB}$. Vì $\dfrac{S_{SAC}}{S_{SBC}} = \dfrac{m}{n}$ nên $S_{SAC} = \dfrac{m}{m + n}S_{SAB}$ và $S_{SBC} = \dfrac{n}{m + n}S_{SAB}$. Mặt khác ta có:
$$\frac{S_{SA'C'}}{S_{SAC}} = \frac{SA'}{SA}\cdot\frac{SC'}{SC} \implies \frac{S_{SA'C'}}{S_{SAB}} = \frac{m}{m + n}\cdot\frac{SA'}{SA}\cdot\frac{SC'}{SC}$$
và
$$\frac{S_{SB'C'}}{S_{SBC}} = \frac{SB'}{SB}\cdot\frac{SC'}{SC} \implies \frac{S_{SB'C'}}{S_{SAB}} = \frac{n}{m + n}\cdot\frac{SB'}{SB}\cdot\frac{SC'}{SC}.$$
Vì $3$ điểm $A', B', C'$ thẳng hàng nên $S_{SA'B'} = S_{SA'C'} + S_{SB'C'}$. Do đó:
$$\frac{SA'}{SA}\cdot\frac{SB'}{SB} = \frac{m}{m + n}\cdot\frac{SA'}{SA}\cdot\frac{SC'}{SC} + \frac{n}{m + n}\cdot\frac{SB'}{SB}\cdot\frac{SC'}{SC}.$$
Từ đây ta suy ra được $\dfrac{SC}{SC'} = \dfrac{m\cdot\dfrac{SB}{SB'} + n\cdot\dfrac{SA}{SA'}}{m + n}$.

Theo **QT1** thì ta có:
$$\overrightarrow{SC'} = \frac{C'B'\cdot\overrightarrow{SA'} + C'A'\cdot\overrightarrow{SB'}}{C'B' + C'A'} = \frac{C'B'\cdot\dfrac{SA'}{SA}\cdot\overrightarrow{SA} + C'A'\cdot\dfrac{SB'}{SB}\cdot\overrightarrow{SB}}{C'B' + C'A'}.$$
Mặt khác $\overrightarrow{SC'}$ cùng phương với $\overrightarrow{SC} = \dfrac{n\cdot\overrightarrow{SA} + m\cdot\overrightarrow{SB}}{n + m}$ nên ta suy ra:
$$\frac{C'B'\cdot\dfrac{SA'}{SA}}{n} = \frac{C'A'\cdot\dfrac{SB'}{SB}}{m}.$$
Do đó $C'A' : C'B' = m\dfrac{SB}{SB'} : n\dfrac{SA}{SA'}$ (đpcm).

**Thí dụ 4.** *Cho tam giác $ABC$ có $M$ là trung điểm của $AB$, $N$ là điểm thuộc cạnh $AC$ sao cho $\dfrac{AN}{AC} = \dfrac{1}{4}$, $E$ là điểm thuộc cạnh $BC$ sao cho $\dfrac{EB}{EC} = \dfrac{3}{1}$, $F$ là giao điểm của $AE$ và $MN$. Biết $H$ là điểm thuộc cạnh $BC$ và $K$ là giao điểm của $MN$ và $AH$.*
- *a) Xác định các tỉ số $\dfrac{AF}{AE}$ và $\dfrac{FM}{FN}$.*
- *b) Xác định vị trí điểm $H$ sao cho $AH = \dfrac{8}{3}AK$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/576/figures/fig-08-td4.svg' | relative_url }}" alt="Hình vẽ Thí dụ 4">
</figure>

**Lời giải.**
a) Vì $\dfrac{EB}{EC} = \dfrac{3}{1}$ nên theo **QT3** thì ta có:
$$\frac{AE}{AF} = \frac{3\cdot\dfrac{AC}{AN} + 1\cdot\dfrac{AB}{AM}}{3 + 1} = \frac{3\cdot 4 + 1\cdot 2}{4} = \frac{7}{2} \implies \frac{AF}{AE} = \frac{2}{7}.$$
Theo **QT4** thì ta có:
$$FM : FN = \left(3\cdot\frac{AC}{AN}\right) : \left(1\cdot\frac{AB}{AM}\right) = (3\cdot 4) : (1\cdot 2) = 6 : 1.$$

b) Đặt $\dfrac{HB}{HC} = \dfrac{x}{1}$, khi đó theo **QT3** thì ta suy ra:
$$\frac{AH}{AK} = \frac{x\cdot\dfrac{AC}{AN} + 1\cdot\dfrac{AB}{AM}}{x + 1} = \frac{x\cdot 4 + 1\cdot 2}{x + 1} = \frac{8}{3} \iff x = \frac{1}{2}.$$

**Thí dụ 5.** *Cho tam giác $SAB$ với $A', B', C$ lần lượt là các điểm trên đoạn thẳng $SA, SB, AB$. Biết $\dfrac{SA'}{SA} = m,\; \dfrac{SB'}{SB} = n,\; \dfrac{CA}{CB} = \dfrac{m}{n}$ với $0 < m, n < 1,\; m + n = 1$ và $A'B'$ cắt $SC$ tại $C'$. Xác định giá trị lớn nhất của tỉ số $\dfrac{SC'}{SC}$.*

**Lời giải.** Theo **QT3** và bất đẳng thức Cauchy ta có:
$$\frac{SC}{SC'} = \frac{m\cdot\dfrac{SB}{SB'} + n\cdot\dfrac{SA}{SA'}}{m + n} = \frac{m\cdot\dfrac{1}{n} + n\cdot\dfrac{1}{m}}{1} = \frac{m^2 + n^2}{mn} \ge \frac{2mn}{mn} = 2.$$
Từ đây ta suy ra $\dfrac{SC'}{SC} \le \dfrac{1}{2}$ và dấu đẳng thức xảy ra khi $m = n = \dfrac{1}{2}$. Vậy $\max\dfrac{SC'}{SC} = \dfrac{1}{2}$.

**Bài toán 3.** *Nếu $I$ là tâm đường tròn nội tiếp của tam giác $ABC$ thì:*
$$I = \frac{BC\cdot A + CA\cdot B + AB\cdot C}{BC + CA + AB} \quad \text{(QT5)}.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/576/figures/fig-08-bt3.svg' | relative_url }}" alt="Hình vẽ Bài toán 3 — Tâm đường tròn nội tiếp">
</figure>

**Chứng minh.** Đặt $a = BC,\; b = CA,\; c = AB$. Vì $AD$ là phân giác trong của $\triangle ABC$ nên $\dfrac{BD}{DC} = \dfrac{c}{b} \iff \dfrac{BD}{BD + DC} = \dfrac{c}{c + b} \implies BD = \dfrac{c\cdot a}{c + b}$. Theo **QT2** thì ta suy ra $D = \dfrac{b\cdot B + c\cdot C}{b + c}$ (a).

Vì $BI$ là phân giác trong của tam giác $ABD$ nên $\dfrac{IA}{ID} = \dfrac{BA}{BD}$. Theo **QT2** thì:
$$I = \frac{BD\cdot A + BA\cdot D}{BD + BA} = \frac{\dfrac{ca}{c + b}\cdot A + c\cdot D}{\dfrac{ca}{c + b} + c} = \frac{a\cdot A + (b + c)\cdot D}{a + b + c} \quad \text{(b)}.$$
Từ (a), (b) ta suy ra $I = \dfrac{a\cdot A + b\cdot B + c\cdot C}{a + b + c}$ (đpcm).

**Bài toán 4.** *Cho tam giác $ABC$ không vuông có $AD, BE, CF$ là các đường cao, $H$ là trực tâm. Khi đó:*
$$H = \frac{A\cdot\tan A + B\cdot\tan B + C\cdot\tan C}{\tan A + \tan B + \tan C} \quad \text{(QT6)}.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/576/figures/fig-08-bt4.svg' | relative_url }}" alt="Hình vẽ Bài toán 4 — Trực tâm H">
</figure>

**Chứng minh.** Không mất tính tổng quát, ta giả sử các góc $A, B, C$ nhọn (các trường hợp khác chứng minh tương tự). Từ điểm $C$, ta dựng các đường thẳng $Cx, Cy$ lần lượt song song với $AH, BH$ và cắt $BH, AH$ tại $B', A'$. Khi đó $CB'HA'$ là hình bình hành. Vì $AFHE$ và $CEHD$ là các tứ giác nội tiếp nên $\widehat{CHE} = \widehat{BAC},\; \widehat{AHE} = \widehat{ACB}$. Do đó ta có:
- $\dfrac{HB'}{HB} = \dfrac{CA'}{HB} = \dfrac{DC}{DB} = \dfrac{AD}{DB}\cdot\dfrac{DC}{AD} = \dfrac{\tan B}{\tan C} \implies \tan B\cdot\overrightarrow{HB} = -\tan C\cdot\overrightarrow{HB'}$.
- $\dfrac{HA'}{HA} = \dfrac{CB'}{HA} = \dfrac{EC}{EA} = \dfrac{EC}{HE}\cdot\dfrac{HE}{EA} = \dfrac{\tan A}{\tan C} \implies \tan A\cdot\overrightarrow{HA} = -\tan C\cdot\overrightarrow{HA'}$.

Từ những kết quả trên thì ta suy ra được:
$$\tan A\cdot\overrightarrow{HA} + \tan B\cdot\overrightarrow{HB} = -\tan C\left(\overrightarrow{HB'} + \overrightarrow{HA'}\right) = -\tan C\cdot\overrightarrow{HC}.$$
Do đó ta có $\tan A\cdot\overrightarrow{HA} + \tan B\cdot\overrightarrow{HB} + \tan C\cdot\overrightarrow{HC} = \vec{0}$. Từ đây ta dễ dàng suy ra được:
$$H = \frac{A\cdot\tan A + B\cdot\tan B + C\cdot\tan C}{\tan A + \tan B + \tan C} \quad \text{(đpcm)}.$$

**Thí dụ 6.** *Trong hệ trục $Oxy$, cho tam giác $ABC$ với $A(1; 1),\; B(4; 5),\; C(-2; 5)$. Xác định tọa độ tâm $I$ của đường tròn nội tiếp tam giác $ABC$.*

**Lời giải.** Dễ dàng xác định được $AB = 5,\; BC = 6,\; CA = 5$. Theo **QT5** thì ta có:
$$I = \frac{6\cdot A + 5\cdot B + 5\cdot C}{6 + 5 + 5} = \left(1;\; \frac{7}{2}\right).$$

**Thí dụ 7.** *Trong hệ trục $Oxy$, cho tam giác $ABC$ với $A(1; 2),\; B(3; 7),\; C(5; -1)$. Xác định tọa độ trực tâm $H$ của tam giác $ABC$.*

**Lời giải.** Vì $\overrightarrow{AB} = (2; 5),\; \overrightarrow{AC} = (4; -3)$ nên $\cos A = \dfrac{-7}{5\sqrt{29}}$ và $\tan A = -\sqrt{\dfrac{1}{\cos^2 A} - 1} = -\dfrac{26}{7}$.

Vì $\overrightarrow{BA} = (-2; -5),\; \overrightarrow{BC} = (2; -8)$ nên $\cos B = \dfrac{36}{\sqrt{29}\cdot\sqrt{68}}$ và $\tan B = \sqrt{\dfrac{1}{\cos^2 B} - 1} = \dfrac{13}{18}$.

Vì $\overrightarrow{CA} = (-4; 3),\; \overrightarrow{CB} = (-2; 8)$ nên $\cos C = \dfrac{32}{5\sqrt{68}}$ và $\tan C = \sqrt{\dfrac{1}{\cos^2 C} - 1} = \dfrac{13}{16}$.

Theo **QT6** thì ta có:
$$H = \frac{-\dfrac{26}{7}\cdot A + \dfrac{13}{18}\cdot B + \dfrac{13}{16}\cdot C}{-\dfrac{26}{7} + \dfrac{13}{18} + \dfrac{13}{16}} = \left(-\frac{15}{13};\; \frac{19}{13}\right).$$

**Bài toán 5.** *Cho hình chóp $S.ABC$ với $I$ là điểm nằm trong $\triangle ABC$ và thỏa mãn $x\cdot\overrightarrow{IA} + y\cdot\overrightarrow{IB} + z\cdot\overrightarrow{IC} = \vec{0}$ với $x, y, z$ dương. Các điểm $A', B', C'$ lần lượt thuộc các tia $SA, SB, SC$ sao cho $\dfrac{SA}{SA'} = a,\; \dfrac{SB}{SB'} = b,\; \dfrac{SC}{SC'} = c$. Biết $\text{mp}(A'B'C')$ cắt $SI$ tại điểm $M$. Chứng minh rằng:*
$$\frac{SI}{SM} = \frac{ax + by + cz}{x + y + z} \quad \text{(QT7)} \qquad \text{và} \qquad ax\cdot\overrightarrow{MA'} + by\cdot\overrightarrow{MB'} + cz\cdot\overrightarrow{MC'} = \vec{0} \quad \text{(QT8)}.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/576/figures/fig-08-bt5.svg' | relative_url }}" alt="Hình vẽ Bài toán 5 — Hình chóp S.ABC và Quy tắc QT7, QT8">
</figure>

**Chứng minh.** Gọi $D$ là giao điểm của $AI, BC$. Vì $x\cdot\overrightarrow{IA} + y\cdot\overrightarrow{IB} + z\cdot\overrightarrow{IC} = \vec{0}$ nên ta có:
$$x\cdot\overrightarrow{IA} + y\left(\overrightarrow{ID} + \overrightarrow{DB}\right) + z\left(\overrightarrow{ID} + \overrightarrow{DC}\right) = \vec{0} \iff x\cdot\overrightarrow{IA} + (y + z)\cdot\overrightarrow{ID} = -y\cdot\overrightarrow{DB} - z\cdot\overrightarrow{DC}.$$
Rõ ràng $x\cdot\overrightarrow{IA} + (y + z)\cdot\overrightarrow{ID}$ có phương $IA$ và $-y\cdot\overrightarrow{DB} - z\cdot\overrightarrow{DC}$ có phương $BC$. Vì $IA$ cắt $BC$ nên $x\cdot\overrightarrow{IA} + (y + z)\cdot\overrightarrow{ID} = \vec{0}$ và $-y\cdot\overrightarrow{DB} - z\cdot\overrightarrow{DC} = \vec{0}$. Suy ra:
$$\frac{DB}{DC} = \frac{z}{y} \quad \text{và} \quad \frac{IA}{ID} = \frac{y + z}{x} \quad \text{(a)}.$$
Gọi $D'$ là giao điểm của $SD$ và $B'C'$. Áp dụng **QT3** cho $\triangle SBC$ ta có:
$$\frac{SD}{SD'} = \frac{z\cdot\dfrac{SC}{SC'} + y\cdot\dfrac{SB}{SB'}}{z + y} = \frac{zc + yb}{z + y} \quad \text{(b)}.$$
Rõ ràng $M$ cũng là giao điểm của $A'D'$ và $SI$. Từ (a), (b) và **QT3** cho $\triangle SAD$ thì ta suy ra:
$$\frac{SI}{SM} = \frac{(y + z)\dfrac{SD}{SD'} + x\cdot\dfrac{SA}{SA'}}{(y + z) + x} = \frac{(y + z)\cdot\dfrac{zc + yb}{z + y} + x\cdot a}{(y + z) + x} = \frac{ax + by + cz}{x + y + z}.$$
Áp dụng **QT4** cho $\triangle SBC$ thì $D'B' : D'C' = z\dfrac{SC}{SC'} : y\dfrac{SB}{SB'} = cz : by \implies \overrightarrow{MD'} = \dfrac{cz\cdot\overrightarrow{MC'} + by\cdot\overrightarrow{MB'}}{cz + by}$ (c).

Áp dụng **QT4** cho $\triangle SAD$ thì $MA' : MD' = (y + z)\dfrac{SD}{SD'} : x\dfrac{SA}{SA'} = (zc + yb) : xa \implies \overrightarrow{MD'} = -\dfrac{ax}{cz + by}\overrightarrow{MA'}$ (d).

Từ (c) và (d) ta suy ra được $ax\cdot\overrightarrow{MA'} + by\cdot\overrightarrow{MB'} + cz\cdot\overrightarrow{MC'} = \vec{0}$ (đpcm).

**Thí dụ 8.** *Cho khối chóp $S.ABC$ có thể tích $V$ với $ABC$ là tam giác nhọn có trực tâm $H$. Mặt phẳng $(P)$ thay đổi đi qua trung điểm $M$ của $SH$ và cắt các cạnh $SA, SB, SC$ lần lượt tại $A', B', C'$. Xác định giá trị nhỏ nhất của thể tích khối tứ diện $S.A'B'C'$ theo $V$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/576/figures/fig-08-td8.svg' | relative_url }}" alt="Hình vẽ Thí dụ 8">
</figure>

**Lời giải.** Giả sử $\dfrac{SA}{SA'} = a,\; \dfrac{SB}{SB'} = b,\; \dfrac{SC}{SC'} = c$ với $a, b, c$ là các số dương. Khi đó dựa vào tỉ số thể tích thì ta có:
$$\frac{V_{S.A'B'C'}}{V_{S.ABC}} = \frac{SA'}{SA}\cdot\frac{SB'}{SB}\cdot\frac{SC'}{SC} \implies \frac{V_{S.A'B'C'}}{V} = \frac{1}{abc}.$$

*Nhận xét 1.* Nếu $H$ là trực tâm tam giác nhọn $ABC$ thì ta luôn có:
$$\tan A\cdot\overrightarrow{HA} + \tan B\cdot\overrightarrow{HB} + \tan C\cdot\overrightarrow{HC} = \vec{0} \quad (*).$$
(Đã chứng minh ở Bài toán 4: dựng hình bình hành $CA'HB'$ với $CB' \parallel AD$ cắt $BE$ tại $B'$ và $CA' \parallel BE$ cắt $AD$ tại $A'$, ta có $\overrightarrow{HC} = \overrightarrow{HA'} + \overrightarrow{HB'} = -\dfrac{\tan A}{\tan C}\overrightarrow{HA} - \dfrac{\tan B}{\tan C}\overrightarrow{HB}$).

Vì tam giác $ABC$ nhọn nên $\tan A, \tan B, \tan C$ là các số thực dương. Theo **QT7** thì ta có:
$$2 = \frac{SH}{SM} = \frac{a\tan A + b\tan B + c\tan C}{\tan A + \tan B + \tan C} \ge \frac{3\sqrt[3]{abc\tan A\tan B\tan C}}{\tan A + \tan B + \tan C}.$$
Suy ra $\dfrac{1}{abc} \ge \dfrac{27\tan A\cdot\tan B\cdot\tan C}{8(\tan A + \tan B + \tan C)^3}$. Do đó:
$$V_{S.A'B'C'} \ge \frac{27\tan A\cdot\tan B\cdot\tan C}{8(\tan A + \tan B + \tan C)^3}\cdot V$$
và đẳng thức xảy ra khi $\dfrac{1}{a} = \dfrac{3\tan A}{2(\tan A + \tan B + \tan C)},\; \dfrac{1}{b} = \dfrac{3\tan B}{2(\tan A + \tan B + \tan C)},\; \dfrac{1}{c} = \dfrac{3\tan C}{2(\tan A + \tan B + \tan C)}$.

Vậy $\min V_{S.A'B'C'} = \dfrac{27\tan A\cdot\tan B\cdot\tan C}{8(\tan A + \tan B + \tan C)^3}\cdot V$.

**Thí dụ 9.** *Cho hình chóp $S.ABC$ với đáy $ABC$ có tâm đường tròn nội tiếp $I$. Mặt phẳng $(P)$ đi qua trung điểm $M$ của $SI$ và cắt các tia $SA, SB, SC$ lần lượt tại $A', B', C'$. Hãy xác định giá trị của $f = \dfrac{SA'}{SA} + \dfrac{SB'}{SB} + \dfrac{SC'}{SC}$, biết rằng $M$ là trọng tâm tam giác $A'B'C'$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/576/figures/fig-08-td9.svg' | relative_url }}" alt="Hình vẽ Thí dụ 9">
</figure>

**Lời giải.** Giả sử $\dfrac{SA}{SA'} = a,\; \dfrac{SB}{SB'} = b,\; \dfrac{SC}{SC'} = c$ với $a, b, c$ là các số thực dương.

*Nhận xét 2.* Cho tam giác $ABC$ với các cạnh $BC = a,\; CA = b,\; AB = c$ và $I$ là tâm đường tròn nội tiếp tam giác. Khi đó ta có:
$$a\cdot\overrightarrow{IA} + b\cdot\overrightarrow{IB} + c\cdot\overrightarrow{IC} = \vec{0} \quad (**).$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/576/figures/fig-08-nx2.svg' | relative_url }}" alt="Minh họa Nhận xét 2">
</figure>

Thật vậy, gọi $D = AI \cap BC,\; E = BI \cap AC$. Từ $C$ kẻ $Cx \parallel AI$ cắt $BI$ tại $B'$, kẻ $Cy \parallel BI$ cắt $AI$ tại $A'$. Khi đó $CA'IB'$ là hình bình hành, do đó $\overrightarrow{IC} = \overrightarrow{IA'} + \overrightarrow{IB'}$. Ta có:
$$\frac{IB'}{IB} = \frac{DC}{DB} = \frac{AC}{AB} = \frac{b}{c} \implies \overrightarrow{IB'} = -\frac{b}{c}\overrightarrow{IB}; \qquad \frac{IA'}{IA} = \frac{EC}{EA} = \frac{BC}{AB} = \frac{a}{c} \implies \overrightarrow{IA'} = -\frac{a}{c}\overrightarrow{IA}.$$
Do đó $\overrightarrow{IC} = -\dfrac{a}{c}\overrightarrow{IA} - \dfrac{b}{c}\overrightarrow{IB} \iff a\cdot\overrightarrow{IA} + b\cdot\overrightarrow{IB} + c\cdot\overrightarrow{IC} = \vec{0}$. Vậy $(**)$ được chứng minh.

Theo **QT8** thì $a\cdot BC\cdot\overrightarrow{MA'} + b\cdot CA\cdot\overrightarrow{MB'} + c\cdot AB\cdot\overrightarrow{MC'} = \vec{0}$ (a). Vì $M$ là trọng tâm $\triangle A'B'C'$ nên $\overrightarrow{MA'} + \overrightarrow{MB'} + \overrightarrow{MC'} = \vec{0}$ (b). Từ (a), (b) thì ta suy ra được $a\cdot BC = b\cdot CA = c\cdot AB$. Mặt khác theo **QT7** thì:
$$2 = \frac{SI}{SM} = \frac{a\cdot BC + b\cdot CA + c\cdot AB}{AB + BC + CA}.$$
Từ những kết quả trên thì ta suy ra:
$$a = \frac{2(AB + BC + CA)}{3BC}; \qquad b = \frac{2(AB + BC + CA)}{3CA}; \qquad c = \frac{2(AB + BC + CA)}{3AB}.$$
Do đó ta có:
$$f = \frac{SA'}{SA} + \frac{SB'}{SB} + \frac{SC'}{SC} = \frac{1}{a} + \frac{1}{b} + \frac{1}{c} = \frac{3(BC + CA + AB)}{2(AB + BC + CA)} = \frac{3}{2}.$$

### BÀI TẬP TỰ LUYỆN

**Bài 1.** Trong hệ trục $Oxy$, cho tam giác $ABC$ với $A(1; 2),\; B(3; 4),\; C(7; -1)$. Xác định tọa độ điểm $M$ nằm trong tam giác $ABC$ sao cho $S_{MAB} : S_{MBC} : S_{MCA} = 1 : 2 : 3$.

**Bài 2.** Cho tam giác $ABC$ đều với $M, N$ thuộc cạnh $AB$ sao cho $AN = NM = MB$. Điểm $K$ thuộc cạnh $BC$ và $AK$ cắt $CN, CM$ lần lượt tại $N', M'$. Biết $AN' = 2N'M'$, hãy xác định tỉ số $\dfrac{M'A}{M'K}$.

**Bài 3.** Cho tam giác $ABC$ với $M$ thuộc cạnh $BC$ sao cho $MC = 3MB$. Điểm $K$ thuộc đoạn $AM$ sao cho $KA = 3KM$ và điểm $I$ thuộc đoạn $KC$ sao cho $IC = 3IK$. Chứng minh $AI$ không đi qua trung điểm của $BC$.

**Bài 4.** Cho tứ diện gần đều $S.ABC$ với $O$ là tâm đường tròn ngoại tiếp tam giác $ABC$. Mặt phẳng $(P)$ đi qua trung điểm $M$ của $SO$ và cắt các cạnh $SA, SB, SC$ lần lượt tại $A', B', C'$. Hãy xác định mặt phẳng $(P)$ biết rằng tam giác $A'B'C'$ đều.

**Bài 5.** Cho hình chóp $S.ABC$ với các điểm $A', B', C'$ lần lượt thuộc đường thẳng $SA, SB, SC$ sao cho $SA' = BC,\; SB' = CA,\; SC' = AB$. Biết $G'$ là trọng tâm tam giác $A'B'C'$ và $SG'$ cắt mặt phẳng $(ABC)$ tại điểm $G$. Hãy xác định tỉ số diện tích $\dfrac{S_{BGC}}{S_{ABC}}$.
