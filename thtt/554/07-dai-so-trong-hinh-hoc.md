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
lang: vi
permalink: /thtt/554/07-dai-so-trong-hinh-hoc/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/554/photos/sec-phuong-phap-giai-toan.webp' | relative_url }}" alt="Chuyên mục Phương pháp giải toán">
</figure>

### 1. Mở đầu

Các bài toán về hình học trong các đề thi tự luận hay trắc nghiệm, ngoài hướng giải hình học thông thường và phương pháp tọa độ hóa, thì một hướng giải nữa chúng ta có thể nghĩ đến là phương pháp dùng công cụ Đại số. Với phương pháp này, dựa trên cơ sở những nhận xét và đánh giá hình học, để từ đó giải quyết yêu cầu bài toán bằng các phương tiện đại số như: giải phương trình, giải hệ phương trình, chứng minh bất đẳng thức, tìm cực trị, ... Đây là phương pháp rất hữu ích đối với những bạn học sinh có tư duy đại số tốt, thông qua hướng giải này, các bạn học sinh sẽ rèn luyện hài hòa giữa tư duy đại số và hình học, hỗ trợ đáng kể trong việc giải toán.

Cũng trong bài viết này, không thể đưa ra một mô hình chung để giải quyết, vì phương tiện đại số rất đa dạng và phong phú. Tuy nhiên, qua các thí dụ dưới đây, chúng ta có thể ít nhiều trang bị kinh nghiệm cho mình để giải quyết các bài toán tương tự.

### 2. Một số thí dụ

#### Thí dụ 1
*Cho đường tròn $(O)$. $A$ nằm ngoài $(O)$. Vẽ tiếp tuyến $AB$ tới đường tròn với $B$ nằm trên $(O)$. $AO$ cắt $(O)$ tại $I$ thỏa mãn $A, I$ cùng phía đối với $BO$. Biết $IA = \sqrt{5}, IB = 3$. Tính độ dài $AB$.*

**Phương pháp.** Với tam giác vuông $ABO$ từ hình vẽ, có thể đặt ẩn phụ đối với $AB$ và $BO$, rồi áp dụng định lý Pythagore để lập hệ phương trình đối với $2$ ẩn này.

**Lời giải.** Đặt $OI = OB = x, BA = y \ (x, y > 0)$.

Áp dụng định lý Pythagore cho tam giác vuông $OAB$ ta có: $OA^2 = x^2 + y^2 = (x + \sqrt{5})^2$.

Kẻ $IE$ vuông góc với $AB$ tại $E$, $IF$ vuông góc với $BO$ tại $F$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/554/figures/fig-07-td1.svg' | relative_url }}" alt="Thí dụ 1 — Đường tròn (O), tiếp tuyến AB, giao điểm I và hình chiếu E, F">
  <figcaption>Hình vẽ Thí dụ 1</figcaption>
</figure>

Áp dụng định lý Thales ta có:
$$\frac{IE}{OB} = \frac{IA}{OA} \Rightarrow \frac{IE}{x} = \frac{\sqrt{5}}{x + \sqrt{5}} \Rightarrow IE = \frac{\sqrt{5}x}{x + \sqrt{5}};$$
$$\frac{IF}{AB} = \frac{IO}{AO} \Rightarrow \frac{IF}{y} = \frac{x}{x + \sqrt{5}} \Rightarrow IF = \frac{xy}{x + \sqrt{5}} = EB$$
(do tứ giác $IFBE$ là hình chữ nhật).

Áp dụng định lý Pythagore cho tam giác vuông $IEB$ ta có: $\dfrac{5x^2}{(x + \sqrt{5})^2} + \dfrac{x^2 y^2}{(x + \sqrt{5})^2} = 9$.

Vậy ta có hệ phương trình $2$ ẩn $x, y$ sau (với $x, y > 0$):
$$\begin{cases} x^2 + y^2 = (x + \sqrt{5})^2 \quad (1) \\ \dfrac{5x^2 + x^2 y^2}{(x + \sqrt{5})^2} = 9 \quad (2). \end{cases}$$
Từ $(1)$ có: $y^2 = 2\sqrt{5}x + 5$. Thay vào $(2)$ có:
$$\frac{5x^2 + x^2(2\sqrt{5}x + 5)}{(x + \sqrt{5})^2} = 9 \Rightarrow 2\sqrt{5}x^2(x + \sqrt{5}) = 9(x + \sqrt{5})^2$$
$$\Rightarrow 2\sqrt{5}x^2 = 9(x + \sqrt{5}) \quad (\text{do } x + \sqrt{5} > 0 \text{ với } x > 0) \Rightarrow x = \frac{3\sqrt{5}}{2}.$$
Thay vào $(1)$ được: $y^2 = 20 \Rightarrow y = 2\sqrt{5}$. Vậy $AB = 2\sqrt{5}$.

*Nhận xét.* Khi thiết lập phương trình đầu tiên, ta mới chỉ vận dụng được giả thiết $IA = \sqrt{5}$ mà chưa dùng giả thiết $IB = 3$. Để vận dụng giả thiết còn lại này ta kẻ thêm các đường song song như trên để ghép $IB$ vào tam giác vuông, từ đó vận dụng được định lý Pythagore.

#### Thí dụ 2
*Tam giác $ABC$ nhọn có $3$ đường cao $AI, BJ, CK$ ($I$ thuộc $BC$, $J$ thuộc $CA$, $K$ thuộc $AB$) và trực tâm $H$. Chứng minh:*

a) $\dfrac{HI}{HA} + \dfrac{HJ}{HB} + \dfrac{HK}{HC} \ge \dfrac{3}{2}$;

b) $\dfrac{AB \cdot AC}{HB \cdot HC} + \dfrac{BC \cdot BA}{HC \cdot HA} + \dfrac{CA \cdot CB}{HA \cdot HB} \ge 9$.

**Phương pháp.**
- Ở câu a nhìn vào vế phải ta có thể liên tưởng tới bất đẳng thức Nesbitt.
- Ở câu b rõ ràng ở mỗi phân thức, tử thức và mẫu thức gần như không có liên hệ gì nên có thể nghĩ đến $1$ đại lượng trung gian để biến đổi.

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/554/figures/fig-07-td2.svg' | relative_url }}" alt="Thí dụ 2 — Tam giác nhọn ABC với 3 đường cao AI, BJ, CK và trực tâm H">
  <figcaption>Hình vẽ Thí dụ 2</figcaption>
</figure>

Đặt: diện tích tam giác $ABC = S$; diện tích tam giác $HBC = S_1$; diện tích tam giác $HCA = S_2$; diện tích tam giác $HAB = S_3$.

a) Ta có: $\dfrac{HI}{HA} = \dfrac{HI}{AI - HI} = \dfrac{S_1}{S - S_1} = \dfrac{S_1}{S_2 + S_3}$.

Chứng minh tương tự: $\dfrac{HJ}{HB} = \dfrac{S_2}{S_3 + S_1}$, $\dfrac{HK}{HC} = \dfrac{S_3}{S_1 + S_2}$.

Với $S_1, S_2, S_3 > 0$, ta có:
$$\frac{S_1}{S_2 + S_3} + \frac{S_2}{S_3 + S_1} + \frac{S_3}{S_1 + S_2} \ge \frac{3}{2}$$
(áp dụng bất đẳng thức Nesbitt cho $3$ số dương).

Dấu bằng xảy ra $\Leftrightarrow S_1 = S_2 = S_3 \Leftrightarrow H$ là trọng tâm tam giác $ABC \Leftrightarrow$ tam giác $ABC$ đều.

b) $\triangle BKH \sim \triangle BJA$ (g.g) nên $\dfrac{BK}{BH} = \dfrac{BJ}{BA} \Rightarrow \dfrac{AB}{HB} = \dfrac{BJ}{BK} \Rightarrow \dfrac{AB \cdot AC}{HB \cdot HC} = \dfrac{BJ \cdot AC}{BK \cdot HC} = \dfrac{S}{S_1}$.

Chứng minh tương tự: $\dfrac{BC \cdot BA}{HC \cdot HA} = \dfrac{S}{S_2}$; $\dfrac{CA \cdot CB}{HA \cdot HB} = \dfrac{S}{S_3}$.

Vậy
$$\frac{AB \cdot AC}{HB \cdot HC} + \frac{BC \cdot BA}{HC \cdot HA} + \frac{CA \cdot CB}{HA \cdot HB} = S \cdot \left(\frac{1}{S_1} + \frac{1}{S_2} + \frac{1}{S_3}\right) = (S_1 + S_2 + S_3)\left(\frac{1}{S_1} + \frac{1}{S_2} + \frac{1}{S_3}\right) \quad (*).$$
Áp dụng bất đẳng thức $(a + b + c)\left(\dfrac{1}{a} + \dfrac{1}{b} + \dfrac{1}{c}\right) \ge 9$ với $a, b, c > 0$, thì $(*)$ được chứng minh.

Dấu bằng xảy ra $\Leftrightarrow S_1 = S_2 = S_3 \Leftrightarrow H$ là trọng tâm tam giác $ABC \Leftrightarrow$ tam giác $ABC$ đều.

*Nhận xét.* Bất đẳng thức Nesbitt và bất đẳng thức $(a + b + c)\left(\dfrac{1}{a} + \dfrac{1}{b} + \dfrac{1}{c}\right) \ge 9$ với $a, b, c > 0$ là những bất đẳng thức quen thuộc trong đại số.

#### Thí dụ 3
*Cho hình vuông $ABCD$ có $AB = a$. Lấy $M, N, P, Q$ lần lượt thuộc các cạnh $AB, BC, CD, DA$ sao cho $AM = BN = CP = DQ = x \ (0 < x < a)$. Tìm $x$ theo $a$ để chu vi tứ giác $MNPQ$ đạt giá trị nhỏ nhất.*

**Phương pháp.** Chu vi của tứ giác $MNPQ$ chắc chắn sẽ được biểu thị dưới dạng biểu thức một ẩn $x$. Khi đó ta chỉ cần tìm giá trị nhỏ nhất của biểu thức này là giải quyết xong bài toán.

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/554/figures/fig-07-td3.svg' | relative_url }}" alt="Thí dụ 3 — Hình vuông ABCD và tứ giác nội tiếp MNPQ">
  <figcaption>Hình vẽ Thí dụ 3</figcaption>
</figure>

Vì $AM = BN = CP = DQ = x$ nên $MB = NC = PD = QA = a - x$.

Do đó: $\triangle QAM = \triangle MBN \text{ (c.g.c)} \Rightarrow QM = MN$. Chứng minh tương tự: $MN = NP$ và $NP = PQ$.

Vậy tứ giác $MNPQ$ là hình thoi và có cạnh bằng $\sqrt{x^2 + (a - x)^2} \Rightarrow$ chu vi hình thoi $MNPQ$ bằng
$$4\sqrt{x^2 + (a - x)^2} = 4\sqrt{2x^2 - 2ax + a^2}.$$
Ta có:
$$2x^2 - 2ax + a^2 = \frac{1}{2}(4x^2 - 4ax + 2a^2) = \frac{1}{2}\left[(2x - a)^2 + a^2\right] \ge \frac{1}{2}a^2.$$
Dấu bằng xảy ra $\Leftrightarrow x = \dfrac{a}{2}$. Vậy chu vi hình thoi $MNPQ$ đạt giá trị nhỏ nhất là $2\sqrt{2}a$ khi $M, N, P, Q$ lần lượt là trung điểm $AB, BC, CD, DA$.

*Nhận xét.*
- Tứ giác $MNPQ$ là hình vuông, tuy nhiên không cần thiết phải chỉ ra điều đó, do chu vi tứ giác $MNPQ$ vẫn kết quả như vậy.
- Biến đổi trong bài toán này tương đối đơn giản, do kiến thức chỉ xoay quanh giá trị nhỏ nhất của tam thức bậc $2$.

#### Thí dụ 4
*Cho hình vuông $ABCD$. $M$ trên cạnh $CD$ sao cho $CM = \dfrac{2}{3}CD$, $N$ là trung điểm $CB$. $AM$ cắt $BD$ tại $E$. Chứng minh đường thẳng $AM$ vuông góc với đường thẳng $EN$.* *(Tạp chí TH&TT số 504, tháng 6/2019).*

**Phương pháp.** Việc chứng minh vuông góc, nếu sử dụng các phép biến đổi đại số để giải quyết thì ta nghĩ đến áp dụng định lý Pythagore đảo, cụ thể là tính các cạnh của tam giác vuông liên quan rồi chứng minh chúng thỏa mãn định lý Pythagore đảo.

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/554/figures/fig-07-td4.svg' | relative_url }}" alt="Thí dụ 4 — Hình vuông ABCD cạnh 1 với các điểm M, N, E, F, G">
  <figcaption>Hình vẽ Thí dụ 4</figcaption>
</figure>

Đặt cạnh hình vuông $ABCD = 1$. Kẻ đường thẳng qua $E$, song song $CD$ và $AB$, cắt $AD$ tại $F$, cắt $BC$ tại $G$.

Vì $CM = \dfrac{2}{3}CD$, nên $CM = \dfrac{2}{3}$. Suy ra $DM = \dfrac{1}{3}$. Áp dụng định lý Thales, ta có:
$$\frac{DM}{BA} = \frac{ME}{AE} = \frac{1}{3} \Rightarrow \frac{AF}{AD} = \frac{FE}{DM} = \frac{AE}{AM} = \frac{3}{4}$$
$$\Rightarrow AF = \frac{3}{4}, \quad DF = \frac{1}{4} = GC \quad (\text{vì tứ giác } DFGC \text{ là hình chữ nhật})$$
$$\Rightarrow FE = \frac{1}{4} \Rightarrow EG = \frac{3}{4}.$$

Áp dụng định lý Pythagore cho tam giác vuông $AFE$ ta có:
$$AE = \sqrt{AF^2 + FE^2} = \sqrt{\left(\frac{3}{4}\right)^2 + \left(\frac{1}{4}\right)^2} = \frac{\sqrt{10}}{4}. \quad (1)$$
Theo giả thiết: $CN = BN = \dfrac{1}{2}$. Mà $CG = \dfrac{1}{4} \Rightarrow GN = \dfrac{1}{4}$. Tiếp tục áp dụng định lý Pythagore cho tam giác vuông $EGN$:
$$EN = \sqrt{EG^2 + GN^2} = \sqrt{\left(\frac{3}{4}\right)^2 + \left(\frac{1}{4}\right)^2} = \frac{\sqrt{10}}{4}. \quad (2)$$
Tiếp tục áp dụng định lý Pythagore cho tam giác vuông $ABN$:
$$AN = \sqrt{AB^2 + BN^2} = \sqrt{1 + \left(\frac{1}{2}\right)^2} = \frac{\sqrt{5}}{2}. \quad (3)$$
Kết hợp $(1), (2), (3)$ ta có: $AE^2 + EN^2 = AN^2$ nên theo định lý Pythagore đảo, tam giác $AEN$ vuông cân tại $E$ hay $AM$ vuông góc với $EN$ (điều phải chứng minh).

*Nhận xét.*
- Việc tính $EF$ có thể dùng tính chất vuông cân của tam giác $DFE$.
- Trong lời giải này, tính Đại số không thể hiện ở một công cụ đại số đặc trưng nào, chỉ thông qua những tính toán đơn thuần, chỉ có điều với bài toán này, còn nhiều cách giải mang tính hình học hơn, nên có thể tạm gọi cách giải này là cách giải kiểu "Đại số".

#### Thí dụ 5
*Cho hình vuông $ABCD$ cạnh bằng $a$. Lần lượt lấy $M$ thuộc cạnh $CD$, $N$ thuộc cạnh $CB$ sao cho $CM = x \cdot a$, $CN = y \cdot a$ ($x, y \ge 0$) và $x + y + \sqrt{x^2 + y^2} = 2$. Cho $AM$ cắt $BD$ tại $P$.*

a) *Chứng minh $AM$ vuông góc với $PN$.*

b) *Tìm giá trị nhỏ nhất, giá trị lớn nhất của diện tích tam giác $AMN$.*

**Phương pháp.**
- Bài toán này chính là trường hợp tổng quát của bài toán 4 khi ở bài toán trên, $x = \dfrac{2}{3}, y = \dfrac{1}{2}$ và $\dfrac{2}{3} + \dfrac{1}{2} + \sqrt{\left(\dfrac{2}{3}\right)^2 + \left(\dfrac{1}{2}\right)^2} = 2$.
- Giống như thí dụ trên, cách giải câu a vẫn chỉ là những tính toán Đại số thông thường, không sử dụng công cụ đặc trưng nào cả. Tuy nhiên, để việc tính toán thuận lợi hơn thì nên có bước xử lí giả thiết đã cho.
- Ở câu b, công cụ chắc chắn sử dụng là các bất đẳng thức trong đại số.

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/554/figures/fig-07-td5.svg' | relative_url }}" alt="Thí dụ 5 — Hình vuông ABCD cạnh a với CM = xa, CN = ya, giao điểm P và đường thẳng HPK">
  <figcaption>Hình vẽ Thí dụ 5</figcaption>
</figure>

Điều kiện: $\begin{cases} x, y \ge 0 \\ x + y \le 2. \end{cases}$
$$\begin{aligned}
x + y + \sqrt{x^2 + y^2} = 2 &\Leftrightarrow \sqrt{x^2 + y^2} = 2 - x - y \\
&\Leftrightarrow x^2 + y^2 = 4 + x^2 + y^2 - 4x - 4y + 2xy \\
&\Leftrightarrow 2x + 2y = xy + 2 \quad (*) \Leftrightarrow \frac{1 - x}{2 - x} = \frac{y}{2}. \quad (**)
\end{aligned}$$

a) Kẻ đường thẳng qua $P$, song song với $AB$ và $CD$, cắt $AD$ tại $H$, cắt $BC$ tại $K$. Áp dụng định lý Thales ta có:
$$\frac{DM}{BA} = \frac{PM}{PA} = \frac{HD}{HA} = 1 - x \Rightarrow \frac{HD}{AD} = \frac{1 - x}{2 - x} = \frac{y}{2} \quad (\text{theo } (**))$$
$$\Rightarrow HD = \frac{y}{2} \cdot a = HP \quad (\text{do tam giác } DHP \text{ vuông cân tại } H)$$
$$\Rightarrow CK = \frac{y}{2} \cdot a \quad (\text{do tứ giác } DHKC \text{ là hình chữ nhật nên } DH = KC) \Rightarrow HA = PK = a\left(1 - \frac{y}{2}\right).$$
Theo giả thiết: $CN = y \cdot a$, mà $CK = \dfrac{y}{2} \cdot a$ nên $KN = \dfrac{y}{2} \cdot a$.

Lần lượt áp dụng định lý Pythagore cho các tam giác vuông $AHP, PKN, ABN$ ta có:
$$AP^2 = a^2\left[\left(1 - \frac{y}{2}\right)^2 + \left(\frac{y}{2}\right)^2\right] = a^2\left(\frac{y^2}{2} - y + 1\right);$$
$$PN^2 = a^2\left[\left(1 - \frac{y}{2}\right)^2 + \left(\frac{y}{2}\right)^2\right] = a^2\left(\frac{y^2}{2} - y + 1\right);$$
$$AN^2 = a^2\left[1 + (1 - y)^2\right] = a^2(y^2 - 2y + 2).$$
Do đó: $AP^2 + PN^2 = AN^2$ nên theo định lí Pythagore đảo, $AP$ vuông góc $PN$ hay $AM$ vuông góc $PN$.

b)
$$S_{AMN} = S_{ABCD} - S_{ABN} - S_{CMN} - S_{ADM} = a^2\left(1 - \frac{1 - y}{2} - \frac{xy}{2} - \frac{1 - x}{2}\right) = a^2 \cdot \frac{x + y - xy}{2}.$$
Theo $(*)$, $xy = 2x + 2y - 2$, và theo giả thiết, $x + y = 2 - \sqrt{x^2 + y^2}$ nên:
$$S_{AMN} = a^2 \cdot \frac{x + y - 2x - 2y + 2}{2} = a^2 \cdot \frac{2 - x - y}{2} = a^2 \cdot \frac{\sqrt{x^2 + y^2}}{2}.$$
Do đó để $S_{AMN}$ đạt giá trị nhỏ nhất (lớn nhất) thì $\sqrt{x^2 + y^2}$ đạt giá trị nhỏ nhất (lớn nhất).

Ta có: $x + y + \sqrt{x^2 + y^2} = 2$. Áp dụng bất đẳng thức $x^2 + y^2 \ge \dfrac{(x + y)^2}{2}$ ta được:
$$2 \le \sqrt{2(x^2 + y^2)} + \sqrt{x^2 + y^2} \Leftrightarrow \sqrt{x^2 + y^2} \ge \frac{2}{\sqrt{2} + 1}.$$
Dấu bằng xảy ra $\Leftrightarrow \begin{cases} x = y \\ x + y + \sqrt{x^2 + y^2} = 2 \end{cases} \Leftrightarrow x = y = 2 - \sqrt{2}$.

Với $x, y \ge 0$ thì $x + y \ge \sqrt{x^2 + y^2}$ nên:
$$2 \ge 2\sqrt{x^2 + y^2} \Leftrightarrow \sqrt{x^2 + y^2} \le 1.$$
Dấu bằng xảy ra:
$$\Leftrightarrow \begin{cases} x + y = \sqrt{x^2 + y^2} \\ x + y + \sqrt{x^2 + y^2} = 2 \end{cases} \Leftrightarrow \begin{cases} xy = 0 \\ x + y + \sqrt{x^2 + y^2} = 2 \end{cases} \Leftrightarrow \left[\begin{aligned} x &= 0, y = 1 \\ x &= 1, y = 0. \end{aligned}\right.$$
Vậy:
- Diện tích tam giác $AMN$ đạt giá trị nhỏ nhất bằng $\dfrac{a^2}{\sqrt{2} + 1}$ khi $CM = CN = (2 - \sqrt{2})a$.
- Diện tích tam giác $AMN$ đạt giá trị lớn nhất bằng $\dfrac{a^2}{2}$ khi $M$ trùng $D$, $N$ trùng $C$ hoặc $M$ trùng $C$, $N$ trùng $B$.

*Nhận xét.*
- Việc trình bày câu a sẽ rườm rà hơn nếu không xử lí sớm giả thiết.
- Câu b cũng có thể đưa về hàm số một ẩn $y$ (từ giả thiết ta rút $y$ theo $x$ như câu a) rồi tìm giá trị lớn nhất, giá trị nhỏ nhất trên đoạn $[0; 1]$.
- Chú ý rằng từ kết quả câu b, ta cũng suy ra được khoảng cách từ $A$ đến $MN$ luôn $= a$ không đổi nên với mọi $M, N$ thỏa mãn đề ra thì $MN$ luôn tiếp xúc với một đường tròn cố định là đường tròn tâm $A$, bán kính $a$.

#### Thí dụ 6
*Cho tam giác $ABC$ có độ dài $3$ cạnh lần lượt là $a, b, c$. Chứng minh:*
$$\frac{a}{2b + 2c - a} + \frac{b}{2c + 2a - b} + \frac{c}{2a + 2b - c} \ge 1.$$

**Phương pháp.** Nhìn vào đề bài thấy tam giác $ABC$ không có gì đặc biệt cả nên chỉ có thể khai thác được bất đẳng thức tam giác. Từ đó có các số hạng của vế trái luôn dương với $a, b, c$ dương. Khi đó, có thể áp dụng bất đẳng thức Bunyakovsky bằng cách nhân thêm vào vế trái một lượng phù hợp để đưa về dạng đơn giản hơn.

**Lời giải.** Vì $a, b, c$ là độ dài $3$ cạnh của tam giác nên $\begin{cases} 2b + 2c - a > 0 \\ 2c + 2a - b > 0 \\ 2a + 2b - c > 0. \end{cases}$

Đặt $P = \dfrac{a}{2b + 2c - a} + \dfrac{b}{2c + 2a - b} + \dfrac{c}{2a + 2b - c}$. Khi đó:
$$P\left[a(2b + 2c - a) + b(2c + 2a - b) + c(2a + 2b - c)\right] = \left(\frac{a}{2b + 2c - a} + \frac{b}{2c + 2a - b} + \frac{c}{2a + 2b - c}\right)\left[a(2b + 2c - a) + b(2c + 2a - b) + c(2a + 2b - c)\right].$$
Đặt biểu thức thu được là $Q$. Áp dụng bất đẳng thức Bunyakovsky cho $Q$ ta có:
$$Q \ge \left[\sqrt{\frac{a}{2b + 2c - a}} \cdot \sqrt{a(2b + 2c - a)} + \sqrt{\frac{b}{2c + 2a - b}} \cdot \sqrt{b(2c + 2a - b)} + \sqrt{\frac{c}{2a + 2b - c}} \cdot \sqrt{c(2a + 2b - c)}\right]^2 = (a + b + c)^2.$$
Mà $(a + b + c)^2 = a^2 + b^2 + c^2 + 2ab + 2bc + 2ca \ge -a^2 - b^2 - c^2 + 4ab + 4bc + 4ca \ (*)$.
Thật vậy: $(*) \Leftrightarrow 2a^2 + 2b^2 + 2c^2 - 2ab - 2bc - 2ca \ge 0 \Leftrightarrow (a - b)^2 + (b - c)^2 + (c - a)^2 \ge 0$ (bất đẳng thức cuối hiển nhiên đúng).

Do đó từ $(*)$ ta có: $(a + b + c)^2 \ge a(2b + 2c - a) + b(2c + 2a - b) + c(2a + 2b - c) \ (**)$.

Kết hợp $(*)$ và $(**)$ ta có: $Q \ge a(2b + 2c - a) + b(2c + 2a - b) + c(2a + 2b - c) \Leftrightarrow P \ge 1$ (đpcm).

Dấu bằng xảy ra $\Leftrightarrow \begin{cases} \dfrac{1}{2b + 2c - a} = \dfrac{1}{2c + 2a - b} = \dfrac{1}{2a + 2b - c} \\ a = b = c \end{cases} \Leftrightarrow a = b = c \Leftrightarrow$ tam giác $ABC$ đều.

*Nhận xét.*
- Dạng của đề bài như vậy, không dễ để tìm ra cách sử dụng bất đẳng thức Bunyakovsky.
- Bài toán này, vai trò của hình học rất ít, chỉ có ở việc khai thác bất đẳng thức tam giác, còn lại đều là các biến đổi đại số và công cụ đại số đơn thuần (các bất đẳng thức đại số).

#### Thí dụ 7
*Chứng minh rằng với một tam giác nhọn, tổng các khoảng cách từ tâm đường tròn ngoại tiếp của tam giác tới các cạnh của nó bằng tổng bán kính đường tròn ngoại tiếp và bán kính đường tròn nội tiếp tam giác đó.*

**Phân tích.** Đề bài có liên quan tới bán kính đường tròn ngoại tiếp và bán kính đường tròn nội tiếp, do đó khi giải bài toán có thể sử dụng những hệ thức có liên quan tới $2$ đại lượng này, kết hợp với các biến đổi đại số.

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/554/figures/fig-07-td7.svg' | relative_url }}" alt="Thí dụ 7 — Tam giác nhọn ABC nội tiếp (O) bán kính R, ngoại tiếp (I) bán kính r và các khoảng cách h1, h2, h3">
  <figcaption>Hình vẽ Thí dụ 7</figcaption>
</figure>

Xét tam giác $ABC$ nhọn có $BC = a, AC = b, AB = c$ nội tiếp đường tròn tâm $O$ bán kính $R$, ngoại tiếp đường tròn tâm $I$ bán kính $r$. Lần lượt kẻ $OH, OK, OL$ vuông góc với $BC, CA, AB$ tại $H, K, L$. Đặt $OH = h_1, OK = h_2, OL = h_3 \ (h_1, h_2, h_3 > 0)$. Ta có:
$$\begin{aligned}
R + r = h_1 + h_2 + h_3 &\Leftrightarrow (R + r)(a + b + c) = (h_1 + h_2 + h_3)(a + b + c) \\
&\Leftrightarrow R(a + b + c) + r(a + b + c) = h_1 a + h_2 b + h_3 c + h_1(b + c) + h_2(c + a) + h_3(a + b). \quad (*)
\end{aligned}$$
Nhận thấy: $r(a + b + c) = h_1 a + h_2 b + h_3 c = 2S_{ABC}$ nên:
$$(*) \Leftrightarrow R(a + b + c) = h_1(b + c) + h_2(c + a) + h_3(a + b). \quad (**)$$
Vì $OB = OC = OA$ nên $H, K, L$ lần lượt là trung điểm $BC, CA, AB$. Do đó:
$$\begin{cases} KL = \dfrac{a}{2} \\ LH = \dfrac{b}{2} \\ HK = \dfrac{c}{2}. \end{cases}$$
Áp dụng định lý Ptolemy trong tứ giác nội tiếp $ALOK$ ta có: $AO \cdot KL = AL \cdot OK + AK \cdot OL$
$$\Leftrightarrow R \cdot \frac{a}{2} = \frac{c}{2} \cdot h_2 + \frac{b}{2} \cdot h_3 \Leftrightarrow Ra = h_2 c + h_3 b. \quad (1)$$
Chứng minh tương tự:
$$\begin{cases} Rb = h_3 a + h_1 c \quad (2) \\ Rc = h_1 b + h_2 a \quad (3). \end{cases}$$
Cộng vế theo vế $(1), (2), (3)$ ta được ngay đẳng thức $(**)$. Khi đó đẳng thức $R + r = h_1 + h_2 + h_3$ được chứng minh.

*Nhận xét.*
- Cách làm trên không sử dụng công cụ đại số đặc trưng nào, chỉ là những biến đổi đại số đơn thuần, mặc dù hình thức có vẻ phức tạp, sẽ rất khó nếu không áp dụng định lý Ptolemy.
- Hệ thức liên quan tới bán kính đường tròn nội tiếp được sử dụng là $p \cdot r = S$, với $p$ là nửa chu vi tam giác, $S$ là diện tích tam giác.

#### Thí dụ 8
*Cho tam giác $ABC$ đều nội tiếp đường tròn $(O)$. $D$ là trung điểm $AC$. Kẻ đường thẳng qua $D$, song song $BC$, cắt đường tròn $(O)$ tại $E$ ($D$ và $E$ cùng phía đối với $AB$). Tính $\dfrac{DE}{BC}$.* *(Đề thi MYTS 9 năm 2018)*

**Phương pháp.** $BD$ là đoạn thẳng thuộc đường kính của đường tròn $(O)$, do đó ta có thể vẽ đường kính này và tạo ra tam giác vuông tại $E$. Sau đó có thể tính $BC$ và $DE$ theo một ẩn chung (làm việc với ẩn chung thông qua định lý Pythagore, là định lý hay sử dụng trong các bài toán hình học sử dụng công cụ đại số).

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/554/figures/fig-07-td8.svg' | relative_url }}" alt="Thí dụ 8 — Tam giác đều ABC nội tiếp (O), đường kính BH và tam giác vuông EHB">
  <figcaption>Hình vẽ Thí dụ 8</figcaption>
</figure>

Kẻ đường kính $BH$ của đường tròn $(O)$. Ta có: $O, D$ đều nằm trên $BH$ và $BO = \dfrac{1}{2}BH = \dfrac{2}{3}BD$ (tính chất tam giác đều) $\Rightarrow HD = \dfrac{1}{4}BH$.

Đặt $HD = a \Rightarrow BD = 3a$. Từ đó tính được $BC = 2\sqrt{3}a \ (1)$. Vì $DE \parallel BC$ nên $\widehat{HDE} = \widehat{HBC} = 30^\circ$ (2 góc đồng vị).

Kẻ $EK$ vuông góc với $HB$ tại $K$. Đặt $EK = x \ (x > 0)$. Tam giác $EKD$ vuông tại $K$ có $\widehat{EDK} = 30^\circ$ nên $EK = \dfrac{1}{2}ED \Rightarrow ED = 2x \Rightarrow KD = \sqrt{(2x)^2 - x^2} = \sqrt{3}x$ (định lý Pythagore). Do đó:
$$\begin{cases} HK = HD - KD = a - \sqrt{3}x \\ KB = BD + KD = 3a + \sqrt{3}x. \end{cases}$$
Lần lượt áp dụng định lý Pythagore cho $2$ tam giác vuông $EKH$ và $EKB$ ta có:
$$\begin{cases} EH^2 = EK^2 + KH^2 = 4x^2 - 2\sqrt{3}ax + a^2 \\ EB^2 = EK^2 + KB^2 = 4x^2 + 6\sqrt{3}ax + 9a^2. \end{cases}$$
Áp dụng định lý Pythagore cho tam giác vuông $EHB$ ta có:
$$\begin{aligned}
EH^2 + EB^2 = HB^2 &\Leftrightarrow 8x^2 + 4\sqrt{3}ax + 10a^2 = 16a^2 \\
&\Leftrightarrow 8x^2 = 6a^2 - 4\sqrt{3}ax \\
&\Leftrightarrow 4x^2 = 3a^2 - 2\sqrt{3}ax \\
&\Leftrightarrow 5x^2 = (\sqrt{3}a - x)^2 \\
&\Leftrightarrow \sqrt{5}x = \sqrt{3}a - x \quad (\text{vì } a - \sqrt{3}x > 0 \text{ nên } \sqrt{3}a > 3x > x) \\
&\Leftrightarrow x = \frac{\sqrt{3}a}{\sqrt{5} + 1}.
\end{aligned}$$
Do đó: $DE = 2x = \dfrac{2\sqrt{3}a}{\sqrt{5} + 1} \ (2)$.

Từ $(1)$ và $(2)$ suy ra: $\dfrac{DE}{BC} = \dfrac{1}{\sqrt{5} + 1}$.

*Nhận xét.*
- Việc đặt ẩn như trên chỉ là một cách đặt ẩn, với hình vẽ trên có thể đặt ẩn cách khác, tuy nhiên giải sẽ phức tạp hơn.
- Cách làm trên không thể hiện một công cụ đại số cụ thể nào, mà chỉ là những biến đổi đại số đơn thuần.
- Định lý Pythagore được sử dụng xuyên suốt cách làm trên, đây cũng là định lý thường áp dụng trong những bài toán hình học giải bằng phương pháp đại số, bên cạnh những hệ thức khác.

#### Thí dụ 9
*Cho hình chóp $S.ABCD$ có đáy là hình vuông $ABCD$ cạnh $a$, cạnh bên $SA = h$ và vuông góc mặt đáy. $M$ di động trên cạnh $CD$ sao cho $CM = x \ (0 < x \le a)$. Kẻ $SH$ vuông góc $BM$ tại $H$. Tìm vị trí $M$ trên cạnh $CD$ để thể tích hình chóp $S.ABH$ đạt giá trị lớn nhất và tìm giá trị lớn nhất đó.*

**Phương pháp.** Vì $V_{S.ABH} = \dfrac{1}{3}SA \cdot S_{ABH}$ ($SA$ vuông góc với đáy) nên ta chỉ cần tìm vị trí điểm $M$ trên $CD$ sao cho $S_{ABH}$ đạt giá trị lớn nhất. Vấn đề là phải tìm được cách xác định điểm $H$ dưới khía cạnh hình học phẳng, cụ thể ở đây nếu không xét trong hình học không gian thì điểm $H$ sẽ được xác định thế nào. Sau đó ta đưa về giải hình học phẳng thuần túy, kết hợp công cụ cực trị đại số để giải quyết yêu cầu bài toán.

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/554/figures/fig-07-td9.svg' | relative_url }}" alt="Thí dụ 9 — Hình chóp S.ABCD và hình phẳng mặt đáy ABCD">
  <figcaption>Hình vẽ Thí dụ 9</figcaption>
</figure>

Vì $SA$ vuông góc với $\text{mp}(ABCD)$ và $BM$ nằm trong $\text{mp}(ABCD)$ nên $SA$ vuông góc $BM$. Theo giả thiết, $SH$ vuông góc $BM$. Do đó, $BM$ vuông góc $\text{mp}(SAH)$ nên $BM$ vuông góc với $AH$.

$\triangle AHB \sim \triangle BCM \text{ (g.g)}$ (vì $\widehat{AHB} = \widehat{BCM} = 90^\circ$ và $\widehat{ABH} = \widehat{BMC} = 90^\circ - \widehat{CBM}$)
$$\Rightarrow \frac{AH}{BC} = \frac{HB}{CM} = \frac{AB}{BM} \Rightarrow \frac{AH}{a} = \frac{HB}{x} = \frac{a}{\sqrt{a^2 + x^2}} \Rightarrow \begin{cases} AH = \dfrac{a^2}{\sqrt{a^2 + x^2}} \\ HB = \dfrac{ax}{\sqrt{a^2 + x^2}} \end{cases}$$
$$\Rightarrow S_{ABH} = \frac{AH \cdot HB}{2} = \frac{a^3 x}{2(a^2 + x^2)}.$$
Xét hàm số $f(x) = \dfrac{x}{x^2 + a^2}$. Ta có: $f'(x) = \dfrac{a^2 - x^2}{(x^2 + a^2)^2}$; $f'(x) = 0 \Leftrightarrow a = x$.

Với $0 < x \le a$ thì $f'(x) > 0$ nên $f(x)$ đồng biến trên $(0; a]$. Do đó giá trị lớn nhất của $f(x)$ trên $(0; a]$ là $f(a) = \dfrac{a}{a^2 + a^2} = \dfrac{1}{2a}$.

Vậy thể tích $V_{\max}$ lớn nhất của hình chóp $S.ABH$ bằng
$$V_{\max} = \frac{1}{3} h \cdot \frac{a^3}{2} \cdot \frac{1}{2a} = \frac{a^2 h}{12},$$
đạt được khi $M$ trùng $D$.

*Nhận xét.* Để tìm giá trị lớn nhất của $f(x)$, nếu dùng cách làm chia cả tử cả mẫu của $f(x)$ cho $x$ rồi dùng bất đẳng thức Cauchy dưới mẫu thì kết quả vẫn được như trên, tuy nhiên cách làm này không vận dụng giả thiết $0 < x \le a$, nên không đúng bản chất bài toán.

#### Thí dụ 10
*Xét hình nón ngoại tiếp hình cầu bán kính $r$. Khi thể tích hình nón này đạt giá trị nhỏ nhất, tính bán kính mặt đáy $R$ và đường cao $h$ của nó theo $r$.*

**Phương pháp.** Biểu thức tính thể tích hình nón chắc chắn sẽ được biểu diễn theo hai biến $h, R$ và đại lượng không đổi $r$. Do đó cần phải biểu diễn biến $h$ theo $R$ (hoặc $R$ theo $h$) để đưa về tìm giá trị nhỏ nhất của biểu thức một biến.

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/554/figures/fig-07-td10.svg' | relative_url }}" alt="Thí dụ 10 — Thiết diện qua trục hình nón đỉnh S ngoại tiếp hình cầu (O, r)">
  <figcaption>Hình vẽ Thí dụ 10</figcaption>
</figure>

Xét hình nón đỉnh $S$ ngoại tiếp hình cầu tâm $O$, bán kính $r$. Cắt hình nón bởi một mặt phẳng $(\alpha)$ đi qua trục của hình nón. Khi đó mặt phẳng $(\alpha)$ sẽ cắt hình cầu tâm $O$ theo một đường tròn tâm $O$ bán kính $r$, cắt hình nón theo một tam giác cân có đỉnh cân là $S$, cạnh đáy $AB$ ($A, B$ thuộc mặt phẳng đáy).

Kẻ $OD$ vuông góc với $AB$, $OE$ vuông góc với $SB$, $OF$ vuông góc với $SA$ lần lượt tại $D, E, F$. Khi đó $OD = OE = OF = r$. Vì tam giác $SAB$ cân tại $S$ nên $S, O, D$ thẳng hàng và $SD = h$.

Theo giả thiết: $AD = BD = R$ nên $SA = SB = \sqrt{h^2 + R^2}$ (định lí Pythagore). Ta có:
$$S_{SAB} = \frac{1}{2} SD \cdot AB = \frac{h \cdot 2R}{2} = Rh$$
và
$$S_{SAB} = S_{SAO} + S_{SBO} + S_{ABO} = \frac{1}{2} r\sqrt{h^2 + R^2} + \frac{1}{2} r\sqrt{h^2 + R^2} + \frac{1}{2} r \cdot 2R = \left(R + \sqrt{h^2 + R^2}\right) r.$$
Do đó:
$$\begin{aligned}
Rh = \left(R + \sqrt{h^2 + R^2}\right) r &\Leftrightarrow R(h - r) = r\sqrt{h^2 + R^2} \\
&\Leftrightarrow R^2(h^2 - 2hr + r^2) = r^2(h^2 + R^2) \\
&\Leftrightarrow h(R^2 - r^2) = 2R^2 r \quad \text{(hay } R^2(h - 2r) = hr^2\text{)} \\
&\Leftrightarrow R^2 = \frac{hr^2}{h - 2r} \quad (\text{do } h - 2r > 0) \quad (*).
\end{aligned}$$
Ta có thể tích hình nón ngoại tiếp hình cầu tâm $O$, bán kính $r$ là:
$$V = \frac{1}{3}\pi R^2 h = \frac{1}{3} \cdot \frac{\pi h^2 r^2}{h - 2r} \quad (\text{theo } (*)).$$
Vì $h - 2r > 0$ và $r > 0$ nên ta áp dụng bất đẳng thức Cauchy như sau:
$$\frac{1}{3} \cdot \frac{\pi h^2 r^2}{h - 2r} = \frac{\pi r^2}{3}\left(h - 2r + \frac{4r^2}{h - 2r} + 4r\right) \ge \frac{\pi r^2}{3}\left[2\sqrt{(h - 2r) \cdot \frac{4r^2}{h - 2r}} + 4r\right] = \frac{\pi r^2}{3}(2 \cdot 2r + 4r) = \frac{8\pi r^3}{3}.$$
Dấu bằng xảy ra $\Leftrightarrow h - 2r = \dfrac{4r^2}{h - 2r} \Leftrightarrow h - 2r = 2r \Leftrightarrow h = 4r \Leftrightarrow R^2 = \dfrac{4r^3}{2r} \text{ (theo (*))} \Leftrightarrow R = \sqrt{2}r$.

Vậy khi hình nón ngoại tiếp mặt cầu tâm $O$, bán kính $r$ có bán kính đáy bằng $\sqrt{2}r$ và chiều cao bằng $4r$ thì thể tích của nó đạt giá trị nhỏ nhất và bằng $\dfrac{8\pi r^3}{3}$.

*Nhận xét.*
- Để tìm giá trị nhỏ nhất của $\dfrac{h^2 r^2}{h - 2r}$, ta cũng có thể sử dụng phương pháp hàm số như ở thí dụ 9. Ở đây phương pháp bất đẳng thức Cauchy nhanh hơn, thuận tiện hơn và hoàn toàn có thể chấp nhận sử dụng vì ở đây $h$ không bị chặn trên.
- Ngoài ra ta cũng có thể tính $h$ theo $R$ rồi quy về chỉ còn một ẩn $R$, tuy nhiên căn cứ vào công thức tính thể tích hình nón thì việc tính $R$ theo $h$ cũng sẽ đơn giản và tiện lợi hơn.

### 3. Luyện tập

*Sử dụng phương pháp và công cụ đại số để giải một số bài toán sau:*

**Bài 1.** Tam giác $ABC$ vuông cân tại $A$. $D, E$ lần lượt là trung điểm của $AB, AC$. Kẻ $EH$ vuông góc $CD$ tại $H$. Chứng minh tam giác $ABH$ cân.

**Bài 2.** Tam giác đều $ABC$ có cạnh $a$ và nội tiếp đường tròn tâm $O$. $M$ nằm trên cung nhỏ $\widehat{BC}$ của đường tròn $(O)$. Đặt $MA = x, MB = y, MC = z$. Chứng minh:
a) $x^2 + y^2 + z^2 = 2a^2$;
b) $x^4 + y^4 + z^4 = 2a^4$.

**Bài 3.** Cho tam giác có độ dài ba cạnh lần lượt là $a, b, c$. Chứng minh:
$$\frac{a}{\sqrt{b + c - a}} + \frac{b}{\sqrt{c + a - b}} + \frac{c}{\sqrt{a + b - c}} \ge \sqrt{a} + \sqrt{b} + \sqrt{c}.$$

**Bài 4.** Cho hình chóp $S.ABCD$ có $ABCD$ là hình thang cân đáy $AB$ và $CD$, $AD = AB = BC = a, CD = 2a$. Hình chiếu của $S$ lên mặt phẳng đáy trùng với trung điểm $M$ của $AB$. Lấy điểm $N$ bất kì thuộc đoạn $AM$. Mặt phẳng qua $N$, song song với $SM$ và $BC$, lần lượt cắt $SA, SB$ và $SC$ tại $P, Q, R$. Tìm giá trị lớn nhất của thể tích đa diện $APQBNR$.

**Bài 5 (Bất đẳng thức Weizenbock).** Cho tam giác $ABC$ có $BC = a, CA = b, AB = c$ và diện tích tam giác bằng $S$. Xét các số $x, y, z \in \mathbb{R}$ thỏa mãn:
$$\begin{cases} x + y \ge 0 \\ y + z \ge 0 \\ z + x \ge 0 \\ xy + yz + zx \ge 0. \end{cases}$$
Chứng minh:
$$xa^2 + yb^2 + zc^2 \ge 4S\sqrt{xy + yz + zx}.$$
Từ đó suy ra kết quả sau: *Tam giác $ABC$ có điểm $M$ nằm trong tam giác, khi đó:*
$$a \cdot MA + b \cdot MB + c \cdot MC \ge 4S_{ABC}.$$

### 4. Tạm kết

- Phương pháp đại số trong hình học có thể không phải là phương án tối ưu cho một số bài toán hình học (trừ trường hợp bài toán đó bắt buộc phải sử dụng phương pháp và công cụ đại số mới có thể giải). Đối với những bài toán như vậy, phương pháp đại số chỉ có ý nghĩa cho ta biết thêm một khía cạnh nữa của lời giải bài toán, chứ không hoàn toàn khuyến khích sử dụng. Và dĩ nhiên, không phải khi nào phương án này cũng luôn đưa đến đáp số trong các bài toán hình học.
- Trong các bài toán hình học không gian, phương pháp này thường áp dụng dưới dạng một cách giải khác là không nhiều, chủ yếu áp dụng dưới dạng một cách giải bắt buộc.
- Đây cũng là một nội dung mà những bạn đọc yêu thích đại số và thường ứng dụng nó để giải toán có thể tham khảo.
