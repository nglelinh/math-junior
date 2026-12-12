---
layout: thtt_article
title: "Đại số trong hình học"
slug: "07-dai-so-trong-hinh-hoc"
section: "Phương pháp giải toán"
author: "Phan Đại Pháp (SV Lớp K70CLC, Khoa Toán Tin, ĐHSP Hà Nội)"
issue: 554
month: 8
year: 2023
magazine_pages: "31–40"
pages: "31–40"
lang: vi
permalink: /thtt/554/07-dai-so-trong-hinh-hoc/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/554/photos/sec-phuong-phap-giai-toan.webp' | relative_url }}" alt="Chuyên mục Phương pháp giải toán">
</figure>

## 1. Mở đầu

Các bài toán về hình học trong các đề thi tự luận hay trắc nghiệm, ngoài hướng giải hình học thông thường và phương pháp tọa độ hóa, thì một hướng giải nữa chúng ta có thể nghĩ đến là phương pháp dùng công cụ Đại số. Với phương pháp này, dựa trên cơ sở những nhận xét và đánh giá hình học, để từ đó giải quyết yêu cầu bài toán bằng các phương tiện đại số như: giải phương trình, giải hệ phương trình, chứng minh bất đẳng thức, tìm cực trị,... Đây là phương pháp rất hữu ích đối với những bạn học sinh có tư duy đại số tốt; thông qua hướng giải này, các bạn học sinh sẽ rèn luyện hài hòa giữa tư duy đại số và hình học, hỗ trợ đáng kể trong việc giải toán.

Trong bài viết này, không thể đưa ra một mô hình chung để giải quyết, vì phương tiện đại số rất đa dạng và phong phú. Tuy nhiên, qua các thí dụ dưới đây, chúng ta có thể ít nhiều trang bị kinh nghiệm cho mình để giải quyết các bài toán tương tự.

## 2. Một số thí dụ

### Thí dụ 1

Cho đường tròn $(O)$, $A$ nằm ngoài $(O)$. Vẽ tiếp tuyến $AB$ tới đường tròn với $B$ nằm trên $(O)$. $AO$ cắt $(O)$ tại $I$ thỏa mãn $A, I$ cùng phía đối với $BO$. Biết $IA = \sqrt{5},\; IB = 3$. Tính độ dài $AB$.

**Phương pháp.** Với tam giác vuông $ABO$ từ hình vẽ, có thể đặt ẩn phụ đối với $AB$ và $BO$, rồi áp dụng định lý Pythagore để lập hệ phương trình đối với $2$ ẩn này.

**Lời giải.** Đặt $OI = OB = x,\; BA = y$ ($x, y > 0$). Áp dụng định lý Pythagore cho tam giác vuông $OAB$ ta có $OA^2 = x^2 + y^2 = (x + \sqrt{5})^2$.

Kẻ $IE \perp AB$ tại $E$, $IF \perp BO$ tại $F$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/554/figures/fig-07-1.svg' | relative_url }}" alt="Hình vẽ Thí dụ 1 với đường tròn (O), tiếp tuyến AB và hình chữ nhật IFBE">
  <figcaption>Hình vẽ Thí dụ 1.</figcaption>
</figure>

Áp dụng định lý Thales ta có:

$$
\dfrac{IE}{OB} = \dfrac{IA}{OA} \implies \dfrac{IE}{x} = \dfrac{\sqrt{5} }{x + \sqrt{5} } \implies IE = \dfrac{\sqrt{5}\,x}{x + \sqrt{5} };
$$

$$
\dfrac{IF}{AB} = \dfrac{IO}{AO} \implies \dfrac{IF}{y} = \dfrac{x}{x + \sqrt{5} } \implies IF = \dfrac{xy}{x + \sqrt{5} } = EB
$$

(do tứ giác $IFBE$ là hình chữ nhật). Áp dụng định lý Pythagore cho tam giác vuông $IEB$ ta có:

$$
\dfrac{5x^2}{(x + \sqrt{5})^2} + \dfrac{x^2 y^2}{(x + \sqrt{5})^2} = 9.
$$

Vậy ta có hệ phương trình $2$ ẩn $x, y > 0$:

$$
\begin{cases}
x^2 + y^2 = (x + \sqrt{5})^2 & (1) \\
\dfrac{5x^2 + x^2 y^2}{(x + \sqrt{5})^2} = 9 & (2).
\end{cases}
$$

Từ $(1)$ có $y^2 = 2\sqrt{5}\,x + 5$. Thay vào $(2)$:

$$
\dfrac{5x^2 + x^2(2\sqrt{5}\,x + 5)}{(x + \sqrt{5})^2} = 9 \implies 2\sqrt{5}\,x^2(x + \sqrt{5}) = 9(x + \sqrt{5})^2 \implies 2\sqrt{5}\,x^2 = 9(x + \sqrt{5}) \quad (\text{do } x + \sqrt{5} > 0).
$$

Giải phương trình bậc hai $2\sqrt{5}\,x^2 - 9x - 9\sqrt{5} = 0$ với $x > 0$ ta được $x = \dfrac{3\sqrt{5} }{2}$. Thay lại vào $y^2 = 2\sqrt{5}\,x + 5$ được $y^2 = 20 \implies y = 2\sqrt{5}$. Vậy $AB = 2\sqrt{5}$.

*Nhận xét.* Khi thiết lập phương trình đầu tiên, ta mới chỉ vận dụng được giả thiết $IA = \sqrt{5}$ mà chưa dùng giả thiết $IB = 3$. Để vận dụng giả thiết còn lại này ta kẻ thêm các đường song song như trên để ghép $IB$ vào tam giác vuông, từ đó vận dụng được định lý Pythagore.

### Thí dụ 2

Tam giác $ABC$ nhọn có $3$ đường cao $AI, BJ, CK$ ($I \in BC,\; J \in CA,\; K \in AB$) và trực tâm $H$. Chứng minh:
a) $\dfrac{HI}{HA} + \dfrac{HJ}{HB} + \dfrac{HK}{HC} \ge \dfrac{3}{2}$;
b) $\dfrac{AB \cdot AC}{HB \cdot HC} + \dfrac{BC \cdot BA}{HC \cdot HA} + \dfrac{CA \cdot CB}{HA \cdot HB} \ge 9$.

**Phương pháp.** Ở câu a nhìn vào vế phải ta có thể liên tưởng tới bất đẳng thức Nesbitt. Ở câu b rõ ràng ở mỗi phân thức, tử thức và mẫu thức gần như không có liên hệ gì nên có thể nghĩ đến một đại lượng trung gian để biến đổi.

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/554/figures/fig-07-2.svg' | relative_url }}" alt="Tam giác nhọn ABC với ba đường cao AI, BJ, CK và trực tâm H">
  <figcaption>Hình vẽ Thí dụ 2.</figcaption>
</figure>

Đặt diện tích tam giác $ABC$ là $S$; diện tích các tam giác $HBC, HCA, HAB$ lần lượt là $S_1, S_2, S_3$.

a) Ta có $\dfrac{HI}{HA} = \dfrac{HI}{AI - HI} = \dfrac{S_1}{S - S_1} = \dfrac{S_1}{S_2 + S_3}$. Chứng minh tương tự: $\dfrac{HJ}{HB} = \dfrac{S_2}{S_3 + S_1},\; \dfrac{HK}{HC} = \dfrac{S_3}{S_1 + S_2}$.

Với $S_1, S_2, S_3 > 0$, theo bất đẳng thức Nesbitt cho $3$ số dương:

$$
\dfrac{S_1}{S_2 + S_3} + \dfrac{S_2}{S_3 + S_1} + \dfrac{S_3}{S_1 + S_2} \ge \dfrac{3}{2}.
$$

Dấu bằng xảy ra $\iff S_1 = S_2 = S_3 \iff H$ là trọng tâm tam giác $ABC \iff$ tam giác $ABC$ đều.

b) $\triangle BKH \sim \triangle BJA$ (g.g) nên $\dfrac{BK}{BH} = \dfrac{BJ}{BA} \implies \dfrac{AB}{HB} = \dfrac{BJ}{BK} \implies \dfrac{AB \cdot AC}{HB \cdot HC} = \dfrac{BJ \cdot AC}{BK \cdot HC} = \dfrac{S}{S_1}$.

Chứng minh tương tự: $\dfrac{BC \cdot BA}{HC \cdot HA} = \dfrac{S}{S_2},\; \dfrac{CA \cdot CB}{HA \cdot HB} = \dfrac{S}{S_3}$. Vậy:

$$
\dfrac{AB \cdot AC}{HB \cdot HC} + \dfrac{BC \cdot BA}{HC \cdot HA} + \dfrac{CA \cdot CB}{HA \cdot HB} = S\left(\dfrac{1}{S_1} + \dfrac{1}{S_2} + \dfrac{1}{S_3}\right) = (S_1 + S_2 + S_3)\left(\dfrac{1}{S_1} + \dfrac{1}{S_2} + \dfrac{1}{S_3}\right) \ge 9.
$$

Dấu bằng xảy ra $\iff S_1 = S_2 = S_3 \iff$ tam giác $ABC$ đều.

### Thí dụ 3

Cho hình vuông $ABCD$ có $AB = a$. Lấy $M, N, P, Q$ lần lượt thuộc các cạnh $AB, BC, CD, DA$ sao cho $AM = BN = CP = DQ = x$ ($0 < x < a$). Tìm $x$ theo $a$ để chu vi tứ giác $MNPQ$ đạt giá trị nhỏ nhất.

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/554/figures/fig-07-3.svg' | relative_url }}" alt="Hình vuông ABCD và tứ giác nội tiếp MNPQ trong Thí dụ 3">
  <figcaption>Hình vẽ Thí dụ 3.</figcaption>
</figure>

Vì $AM = BN = CP = DQ = x$ nên $MB = NC = PD = QA = a - x$. Do đó $\triangle QAM = \triangle MBN$ (c.g.c) $\implies QM = MN$. Tương tự $MN = NP = PQ$. Vậy $MNPQ$ là hình thoi có cạnh $\sqrt{x^2 + (a - x)^2}$, chu vi bằng:

$$
4\sqrt{x^2 + (a - x)^2} = 4\sqrt{2x^2 - 2ax + a^2}.
$$

Ta có $2x^2 - 2ax + a^2 = \dfrac{1}{2}\left[(2x - a)^2 + a^2\right] \ge \dfrac{1}{2} a^2$. Dấu bằng xảy ra $\iff x = \dfrac{a}{2}$. Vậy chu vi tứ giác $MNPQ$ đạt giá trị nhỏ nhất là $2\sqrt{2}\,a$ khi $M, N, P, Q$ là trung điểm các cạnh.

### Thí dụ 4

Cho hình vuông $ABCD$. $M$ trên cạnh $CD$ sao cho $CM = \dfrac{2}{3} CD$, $N$ là trung điểm $CB$. $AM$ cắt $BD$ tại $E$. Chứng minh đường thẳng $AM$ vuông góc với đường thẳng $EN$. *(Tạp chí TH&TT số 504, tháng 6/2019)*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/554/figures/fig-07-4.svg' | relative_url }}" alt="Hình vuông ABCD với điểm M trên CD, N trung điểm BC và giao điểm E của AM, BD">
  <figcaption>Hình vẽ Thí dụ 4.</figcaption>
</figure>

Đặt cạnh hình vuông $ABCD = 1$. Kẻ đường thẳng qua $E$ song song $CD$ và $AB$, cắt $AD$ tại $F$, cắt $BC$ tại $G$. Vì $CM = \dfrac{2}{3}$ nên $DM = \dfrac{1}{3}$. Áp dụng định lý Thales:

$$
\dfrac{DM}{BA} = \dfrac{ME}{AE} = \dfrac{1}{3} \implies \dfrac{AF}{AD} = \dfrac{FE}{DM} = \dfrac{AE}{AM} = \dfrac{3}{4} \implies AF = \dfrac{3}{4},\; DF = \dfrac{1}{4} = GC,\; FE = \dfrac{1}{4},\; EG = \dfrac{3}{4}.
$$

Áp dụng định lý Pythagore cho tam giác vuông $AFE$: $AE = \sqrt{\left(\dfrac{3}{4}\right)^2 + \left(\dfrac{1}{4}\right)^2} = \dfrac{\sqrt{10} }{4}$ $(1)$.

Theo giả thiết $CN = BN = \dfrac{1}{2}$, mà $CG = \dfrac{1}{4} \implies GN = \dfrac{1}{4}$. Áp dụng định lý Pythagore cho tam giác vuông $EGN$: $EN = \sqrt{\left(\dfrac{3}{4}\right)^2 + \left(\dfrac{1}{4}\right)^2} = \dfrac{\sqrt{10} }{4}$ $(2)$.

Tiếp tục áp dụng định lý Pythagore cho tam giác vuông $ABN$: $AN = \sqrt{1 + \left(\dfrac{1}{2}\right)^2} = \dfrac{\sqrt{5} }{2}$ $(3)$.

Kết hợp $(1), (2), (3)$ ta có $AE^2 + EN^2 = \dfrac{10}{16} + \dfrac{10}{16} = \dfrac{5}{4} = AN^2$. Theo định lý Pythagore đảo, tam giác $AEN$ vuông cân tại $E$, hay $AM \perp EN$ (đpcm).

### Thí dụ 5

Cho hình vuông $ABCD$ cạnh bằng $a$. Lần lượt lấy $M$ thuộc cạnh $CD$, $N$ thuộc cạnh $CB$ sao cho $CM = x \cdot a,\; CN = y \cdot a$ ($x, y \ge 0$) và $x + y + \sqrt{x^2 + y^2} = 2$. Cho $AM$ cắt $BD$ tại $P$.
a) Chứng minh $AM \perp PN$.
b) Tìm giá trị nhỏ nhất, giá trị lớn nhất của diện tích tam giác $AMN$.

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/554/figures/fig-07-5.svg' | relative_url }}" alt="Hình vuông ABCD cạnh a với M trên CD, N trên CB và đường thẳng HK qua P trong Thí dụ 5">
  <figcaption>Hình vẽ Thí dụ 5.</figcaption>
</figure>

Điều kiện $x, y \ge 0$ và $x + y \le 2$. Từ giả thiết:

$$
\sqrt{x^2 + y^2} = 2 - x - y \iff x^2 + y^2 = 4 + x^2 + y^2 - 4x - 4y + 2xy \iff 2x + 2y = xy + 2 \quad (*) \iff \dfrac{1 - x}{2 - x} = \dfrac{y}{2} \quad (**).
$$

a) Kẻ đường thẳng qua $P$ song song với $AB$ và $CD$, cắt $AD$ tại $H$, cắt $BC$ tại $K$. Áp dụng định lý Thales:

$$
\dfrac{DM}{BA} = \dfrac{PM}{PA} = \dfrac{HD}{HA} = 1 - x \implies \dfrac{HD}{AD} = \dfrac{1 - x}{2 - x} = \dfrac{y}{2} \quad (\text{theo } (**)).
$$

Suy ra $HD = \dfrac{y}{2} a = HP$ (do $\triangle DHP$ vuông cân tại $H$), $CK = \dfrac{y}{2} a$, $HA = PK = a\left(1 - \dfrac{y}{2}\right)$ và $KN = CN - CK = \dfrac{y}{2} a$.

Áp dụng định lý Pythagore cho các tam giác vuông $AHP, PKN, ABN$:

$$
AP^2 = PN^2 = a^2\left[\left(1 - \dfrac{y}{2}\right)^2 + \left(\dfrac{y}{2}\right)^2\right] = a^2\left(\dfrac{y^2}{2} - y + 1\right), \qquad AN^2 = a^2\left[1 + (1 - y)^2\right] = a^2(y^2 - 2y + 2).
$$

Do đó $AP^2 + PN^2 = AN^2$, theo định lý Pythagore đảo suy ra $AP \perp PN$ hay $AM \perp PN$.

b) Ta có:

$$
S_{AMN} = S_{ABCD} - S_{ABN} - S_{CMN} - S_{ADM} = a^2\left(1 - \dfrac{1 - y}{2} - \dfrac{xy}{2} - \dfrac{1 - x}{2}\right) = a^2 \cdot \dfrac{x + y - xy}{2}.
$$

Theo $(*)$, $xy = 2x + 2y - 2$, và theo giả thiết $x + y = 2 - \sqrt{x^2 + y^2}$, nên:

$$
S_{AMN} = a^2 \cdot \dfrac{2 - x - y}{2} = a^2 \cdot \dfrac{\sqrt{x^2 + y^2} }{2}.
$$

- **Tìm giá trị nhỏ nhất:** Áp dụng $x^2 + y^2 \ge \dfrac{(x + y)^2}{2} \implies 2 = x + y + \sqrt{x^2 + y^2} \le (\sqrt{2} + 1)\sqrt{x^2 + y^2} \implies \sqrt{x^2 + y^2} \ge \dfrac{2}{\sqrt{2} + 1}$. Dấu bằng xảy ra khi $x = y = 2 - \sqrt{2}$. Vậy $\min S_{AMN} = \dfrac{a^2}{\sqrt{2} + 1}$ khi $CM = CN = (2 - \sqrt{2})a$.
- **Tìm giá trị lớn nhất:** Với $x, y \ge 0$ ta có $x + y \ge \sqrt{x^2 + y^2} \implies 2 \ge 2\sqrt{x^2 + y^2} \implies \sqrt{x^2 + y^2} \le 1$. Dấu bằng xảy ra khi $(x; y) \in \{(0; 1),\; (1; 0)\}$. Vậy $\max S_{AMN} = \dfrac{a^2}{2}$ khi $M \equiv D, N \equiv C$ hoặc $M \equiv C, N \equiv B$.

*Nhận xét:* Từ kết quả câu b ta suy ra khoảng cách từ $A$ đến $MN$ luôn bằng $a$ không đổi, nên $MN$ luôn tiếp xúc với đường tròn cố định tâm $A$ bán kính $a$.

### Thí dụ 6

Cho tam giác $ABC$ có độ dài $3$ cạnh lần lượt là $a, b, c$. Chứng minh:

$$
\dfrac{a}{2b + 2c - a} + \dfrac{b}{2c + 2a - b} + \dfrac{c}{2a + 2b - c} \ge 1.
$$

**Lời giải.** Vì $a, b, c$ là ba cạnh tam giác nên $2b + 2c - a > 0,\; 2c + 2a - b > 0,\; 2a + 2b - c > 0$. Đặt vế trái là $P$ và xét $Q = P \cdot \big[a(2b + 2c - a) + b(2c + 2a - b) + c(2a + 2b - c)\big]$.

Áp dụng bất đẳng thức Bunyakovsky (Cauchy–Schwarz) ta có:

$$
Q \ge \left(\sqrt{\dfrac{a}{2b + 2c - a} } \cdot \sqrt{a(2b + 2c - a)} + \sqrt{\dfrac{b}{2c + 2a - b} } \cdot \sqrt{b(2c + 2a - b)} + \sqrt{\dfrac{c}{2a + 2b - c} } \cdot \sqrt{c(2a + 2b - c)}\right)^2 = (a + b + c)^2.
$$

Mà $(a + b + c)^2 - \big[a(2b + 2c - a) + b(2c + 2a - b) + c(2a + 2b - c)\big] = 2(a^2 + b^2 + c^2 - ab - bc - ca) = (a - b)^2 + (b - c)^2 + (c - a)^2 \ge 0$.

Do đó $Q \ge a(2b + 2c - a) + b(2c + 2a - b) + c(2a + 2b - c) \iff P \ge 1$ (đpcm). Dấu bằng xảy ra $\iff a = b = c \iff \triangle ABC$ đều.

### Thí dụ 7

Chứng minh rằng với một tam giác nhọn, tổng các khoảng cách từ tâm đường tròn ngoại tiếp của tam giác tới các cạnh của nó bằng tổng bán kính đường tròn ngoại tiếp và bán kính đường tròn nội tiếp tam giác đó.

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/554/figures/fig-07-6.svg' | relative_url }}" alt="Tam giác nhọn ABC với tâm ngoại tiếp O, tâm nội tiếp I và các khoảng cách h1, h2, h3">
  <figcaption>Hình vẽ Thí dụ 7 (Định lý Carnot).</figcaption>
</figure>

Xét tam giác nhọn $ABC$ có $BC = a,\; AC = b,\; AB = c$, tâm ngoại tiếp $O$ bán kính $R$, tâm nội tiếp $I$ bán kính $r$. Kẻ $OH \perp BC,\; OK \perp CA,\; OL \perp AB$ và đặt $OH = h_1,\; OK = h_2,\; OL = h_3$. Ta cần chứng minh $R + r = h_1 + h_2 + h_3$.

Nhân cả hai vế với $a + b + c$:

$$
R(a + b + c) + r(a + b + c) = (h_1 a + h_2 b + h_3 c) + h_1(b + c) + h_2(c + a) + h_3(a + b).
$$

Vì $r(a + b + c) = h_1 a + h_2 b + h_3 c = 2S_{ABC}$, đẳng thức cần chứng minh tương đương với:

$$
R(a + b + c) = h_1(b + c) + h_2(c + a) + h_3(a + b) \quad (**).
$$

Vì $H, K, L$ là trung điểm $BC, CA, AB$ nên $KL = \dfrac{a}{2},\; LH = \dfrac{b}{2},\; HK = \dfrac{c}{2}$. Áp dụng định lý Ptolemy trong tứ giác nội tiếp $ALOK$:

$$
AO \cdot KL = AL \cdot OK + AK \cdot OL \iff R \cdot \dfrac{a}{2} = \dfrac{c}{2} h_2 + \dfrac{b}{2} h_3 \iff R a = h_2 c + h_3 b \quad (1).
$$

Tương tự ta có $Rb = h_3 a + h_1 c$ $(2)$ và $Rc = h_1 b + h_2 a$ $(3)$. Cộng vế theo vế $(1), (2), (3)$ ta thu được $(**)$, từ đó $R + r = h_1 + h_2 + h_3$ được chứng minh.

### Thí dụ 8

Cho tam giác $ABC$ đều nội tiếp đường tròn $(O)$. $D$ là trung điểm $AC$. Kẻ đường thẳng qua $D$ song song $BC$, cắt đường tròn $(O)$ tại $E$ ($D$ và $E$ cùng phía đối với $AB$). Tính $\dfrac{DE}{BC}$. *(Đề thi MYTS 9 năm 2018)*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/554/figures/fig-07-7.svg' | relative_url }}" alt="Tam giác đều ABC nội tiếp (O), đường kính BH và tam giác vuông EHB trong Thí dụ 8">
  <figcaption>Hình vẽ Thí dụ 8.</figcaption>
</figure>

Kẻ đường kính $BH$ của $(O)$. Vì $\triangle ABC$ đều nên $O, D \in BH$ và $BO = \dfrac{1}{2} BH = \dfrac{2}{3} BD \implies HD = \dfrac{1}{4} BH$. Đặt $HD = a \implies BD = 3a \implies BC = 2\sqrt{3}\,a$ $(1)$.

Vì $DE \parallel BC$ nên $\widehat{HDE} = \widehat{HBC} = 30^\circ$. Kẻ $EK \perp HB$ tại $K$, đặt $EK = x > 0$. Trong tam giác vuông $EKD$ có $\widehat{EDK} = 30^\circ$ nên $ED = 2x$ và $KD = \sqrt{3}\,x$. Do đó $HK = a - \sqrt{3}\,x$ và $KB = 3a + \sqrt{3}\,x$.

Áp dụng định lý Pythagore cho các tam giác vuông $EKH, EKB, EHB$:

$$
EH^2 = 4x^2 - 2\sqrt{3}\,ax + a^2, \qquad EB^2 = 4x^2 + 6\sqrt{3}\,ax + 9a^2, \qquad EH^2 + EB^2 = HB^2 = 16a^2.
$$

Suy ra $8x^2 + 4\sqrt{3}\,ax + 10a^2 = 16a^2 \iff 4x^2 = 3a^2 - 2\sqrt{3}\,ax \iff 5x^2 = (\sqrt{3}\,a - x)^2$.

Vì $a - \sqrt{3}\,x > 0$ nên $\sqrt{3}\,a > x$, suy ra $\sqrt{5}\,x = \sqrt{3}\,a - x \iff x = \dfrac{\sqrt{3}\,a}{\sqrt{5} + 1}$.

Do đó $DE = 2x = \dfrac{2\sqrt{3}\,a}{\sqrt{5} + 1}$ $(2)$. Từ $(1)$ và $(2)$ suy ra $\dfrac{DE}{BC} = \dfrac{1}{\sqrt{5} + 1}$.

### Thí dụ 9

Cho hình chóp $S.ABCD$ có đáy là hình vuông $ABCD$ cạnh $a$, cạnh bên $SA = h$ và vuông góc mặt đáy. $M$ di động trên cạnh $CD$ sao cho $CM = x$ ($0 < x \le a$). Kẻ $SH \perp BM$ tại $H$. Tìm vị trí $M$ trên cạnh $CD$ để thể tích hình chóp $S.ABH$ đạt giá trị lớn nhất và tìm giá trị lớn nhất đó.

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/554/figures/fig-07-8.svg' | relative_url }}" alt="Hình chóp S.ABCD và hình chiếu đáy ABCD với AH vuông góc BM trong Thí dụ 9">
  <figcaption>Hình vẽ Thí dụ 9.</figcaption>
</figure>

Vì $SA \perp (ABCD)$ nên $SA \perp BM$, mà $SH \perp BM \implies BM \perp (SAH) \implies BM \perp AH$.

Xét $\triangle AHB \sim \triangle BCM$ (g.g), ta có:

$$
\dfrac{AH}{a} = \dfrac{HB}{x} = \dfrac{a}{\sqrt{a^2 + x^2} } \implies AH = \dfrac{a^2}{\sqrt{a^2 + x^2} }, \quad HB = \dfrac{ax}{\sqrt{a^2 + x^2} } \implies S_{ABH} = \dfrac{AH \cdot HB}{2} = \dfrac{a^3 x}{2(a^2 + x^2)}.
$$

Xét hàm số $f(x) = \dfrac{x}{x^2 + a^2}$ trên $(0; a]$. Ta có $f'(x) = \dfrac{a^2 - x^2}{(x^2 + a^2)^2} > 0$ với mọi $x \in (0; a)$, nên $f(x)$ đồng biến trên $(0; a]$. Do đó $\max_{(0; a]} f(x) = f(a) = \dfrac{1}{2a}$.

Vậy thể tích $V_{S.ABH} = \dfrac{1}{3} h \cdot S_{ABH}$ đạt giá trị lớn nhất là:

$$
V_{\max} = \dfrac{1}{3} h \cdot \dfrac{a^3}{2} \cdot \dfrac{1}{2a} = \dfrac{a^2 h}{12},
$$

đạt được khi $x = a$, tức $M \equiv D$.

### Thí dụ 10

Xét hình nón ngoại tiếp hình cầu bán kính $r$. Khi thể tích hình nón này đạt giá trị nhỏ nhất, tính bán kính mặt đáy $R$ và đường cao $h$ của nó theo $r$.

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/554/figures/fig-07-9.svg' | relative_url }}" alt="Thiết diện qua trục của hình nón ngoại tiếp hình cầu bán kính r trong Thí dụ 10">
  <figcaption>Hình vẽ Thí dụ 10.</figcaption>
</figure>

Cắt hình nón bởi mặt phẳng $(\alpha)$ đi qua trục, ta được tam giác cân $SAB$ ngoại tiếp đường tròn $(O; r)$, với $D, E, F$ là các tiếp điểm trên $AB, SB, SA$. Khi đó $SD = h,\; AD = BD = R,\; SA = SB = \sqrt{h^2 + R^2}$.

Tính diện tích $\triangle SAB$ theo hai cách: $S_{SAB} = R h = \left(R + \sqrt{h^2 + R^2}\right) r$.

Biến đổi:

$$
R(h - r) = r\sqrt{h^2 + R^2} \iff R^2(h^2 - 2hr + r^2) = r^2(h^2 + R^2) \iff h(R^2 - r^2) = 2R^2 r \iff R^2 = \dfrac{h r^2}{h - 2r} \quad (\text{do } h > 2r).
$$

Thể tích hình nón là:

$$
V = \dfrac{1}{3} \pi R^2 h = \dfrac{\pi r^2}{3} \cdot \dfrac{h^2}{h - 2r} = \dfrac{\pi r^2}{3}\left(h - 2r + \dfrac{4r^2}{h - 2r} + 4r\right) \ge \dfrac{\pi r^2}{3}\left(2\sqrt{(h - 2r)\cdot\dfrac{4r^2}{h - 2r} } + 4r\right) = \dfrac{8\pi r^3}{3}.
$$

Dấu bằng xảy ra $\iff h - 2r = 2r \iff h = 4r \implies R^2 = 2r^2 \iff R = \sqrt{2}\,r$.

Vậy thể tích nhỏ nhất là $\dfrac{8\pi r^3}{3}$ khi $R = \sqrt{2}\,r$ và $h = 4r$.

## 3. Luyện tập

Sử dụng phương pháp và công cụ đại số để giải một số bài toán sau:

- **Bài 1.** Tam giác $ABC$ vuông cân tại $A$. $D, E$ lần lượt là trung điểm của $AB, AC$. Kẻ $EH \perp CD$ tại $H$. Chứng minh tam giác $ABH$ cân.
- **Bài 2.** Tam giác đều $ABC$ có cạnh $a$ và nội tiếp đường tròn tâm $O$. $M$ nằm trên cung nhỏ $\widehat{BC}$ của đường tròn $(O)$. Đặt $MA = x,\; MB = y,\; MC = z$. Chứng minh: a) $x^2 + y^2 + z^2 = 2a^2$; b) $x^4 + y^4 + z^4 = 2a^4$.
- **Bài 3.** Cho tam giác có độ dài ba cạnh lần lượt là $a, b, c$. Chứng minh:

$$
\dfrac{a}{\sqrt{b + c - a} } + \dfrac{b}{\sqrt{c + a - b} } + \dfrac{c}{\sqrt{a + b - c} } \ge \sqrt{a} + \sqrt{b} + \sqrt{c}.
$$

- **Bài 4.** Cho hình chóp $S.ABCD$ có $ABCD$ là hình thang cân đáy $AB$ và $CD$, $AD = AB = BC = a,\; CD = 2a$. Hình chiếu của $S$ lên mặt phẳng đáy trùng với trung điểm $M$ của $AB$. Lấy điểm $N$ bất kỳ thuộc đoạn $AM$. Mặt phẳng qua $N$, song song với $SM$ và $BC$, lần lượt cắt $SA, SB$ và $SC$ tại $P, Q, R$. Tìm giá trị lớn nhất của thể tích đa diện $APQBNR$.
- **Bài 5 (Bất đẳng thức Weizenböck mở rộng).** Cho tam giác $ABC$ có $BC = a,\; CA = b,\; AB = c$ và diện tích bằng $S$. Xét các số $x, y, z \in \mathbb{R}$ thỏa mãn $x + y \ge 0,\; y + z \ge 0,\; z + x \ge 0$ và $xy + yz + zx \ge 0$. Chứng minh:

$$
xa^2 + yb^2 + zc^2 \ge 4S\sqrt{xy + yz + zx}.
$$

Từ đó suy ra kết quả sau: Tam giác $ABC$ có điểm $M$ nằm trong tam giác, khi đó $a \cdot MA + b \cdot MB + c \cdot MC \ge 4S_{ABC}$.

## 4. Tạm kết

- Phương pháp đại số trong hình học có thể không phải là phương án tối ưu cho một số bài toán hình học (trừ trường hợp bắt buộc dùng công cụ đại số), nhưng luôn mở ra một góc nhìn bổ trợ hữu ích.
- Trong các bài toán hình học không gian, phương pháp này thường xuất hiện như một hướng đi bắt buộc để xử lý các bài toán cực trị thể tích, khoảng cách.
