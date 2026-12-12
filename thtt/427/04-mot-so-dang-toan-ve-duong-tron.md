---
layout: thtt_article
title: "Một số dạng toán về đường tròn"
slug: "04-mot-so-dang-toan-ve-duong-tron"
section: "Chuẩn bị thi vào đại học"
author: "Nguyễn Thanh Hải (GV THPT Triệu Sơn 4, Thanh Hóa)"
issue: 427
month: "01"
year: 2013
magazine_pages: "7–10"
pages: "7–10"
lang: vi
permalink: /thtt/427/04-mot-so-dang-toan-ve-duong-tron/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/427/photos/header-chuan-bi-thi-dai-hoc.webp' | relative_url }}" alt="Chuẩn bị cho kì thi tốt nghiệp THPT và thi vào Đại học">
</figure>

## Dạng 1. Đường tròn và tiếp tuyến

- Đường tròn tâm $I(a; b)$, bán kính $R$ có PT $(C) : (x - a)^2 + (y - b)^2 = R^2$.
- Tiếp tuyến với $(C)$ tại điểm $M(x_0; y_0) \in (C)$ có PT là $(x_0 - a)(x - a) + (y_0 - b)(y - b) - R^2 = 0$.
- Đường thẳng $\Delta : Ax + By + C = 0$ là tiếp tuyến của $(C) \Leftrightarrow d(I; \Delta) = R$.

**Thí dụ 1.** *Cho đường tròn $(C) : x^2 + y^2 - 2x + 4y - 20 = 0$ và hai đường thẳng $d_1 : 2x + y - 5 = 0$, $d_2 : 2x + y = 0$. Lập phương trình đường thẳng tiếp xúc với $(C)$ tại $A$ và cắt $d_1, d_2$ lần lượt tại $B$ và $C$ sao cho $B$ là trung điểm của đoạn thẳng $AC$.*

**Lời giải.** (h. 1) Lấy đối xứng đường thẳng $d_2$ qua $d_1$ ta được đường thẳng $d_3 : 2x + y - 10 = 0$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/427/figures/fig-04-hinh-1.svg' | relative_url }}" alt="Hình 1 — Thí dụ 1">
  <figcaption>Hình 1</figcaption>
</figure>

Do $d_1 \parallel d_2$ nên suy ra $A \in d_3$. Tọa độ điểm $A$ thỏa mãn hệ PT

$$\begin{cases} 2x + y - 10 = 0 \\ x^2 + y^2 - 2x + 4y - 20 = 0 \end{cases} \Leftrightarrow \left[\begin{array}{l} x = 4, y = 2 \\ x = 6, y = -2 \end{array}\right. \Rightarrow A(4; 2) \text{ hoặc } A(6; -2).$$

- Với $A(4; 2)$ thì PT tiếp tuyến tại $A$ là $3x + 4y - 20 = 0$.
- Với $A(6; -2)$ thì PT tiếp tuyến tại $A$ là $x - 6 = 0$. $\blacksquare$

**Thí dụ 2.** *Cho đường tròn $(C) : x^2 + y^2 - 6x + 2y + 6 = 0$ và đường thẳng $d : 2x - y + 1 = 0$. Tìm điểm $M \in d$ sao cho từ $M$ kẻ được hai tiếp tuyến đến $(C)$ các tiếp điểm là $A, B$; biết rằng đường thẳng $AB$ đi qua điểm $N(2; -1)$.*

**Lời giải.** Đường tròn $(C)$ có tâm $I(3; -1)$ và $R = 2$. Do $M \in d$ nên $M(a; 2a + 1)$, suy ra $MI^2 = 5a^2 + 2a + 13$. Ta có $MA^2 = MI^2 - IA^2 = 5a^2 + 2a + 9$. Đường tròn tâm $M$ đi qua $A, B$ có PT là

$$(x - a)^2 + (y - 2a - 1)^2 = 5a^2 + 2a + 9.$$

Mặt khác $A, B \in (C)$ nên tọa độ điểm $A, B$ thỏa mãn hệ PT:

$$\begin{cases} (x - a)^2 + (y - 2a - 1)^2 = 5a^2 + 2a + 9 \\ x^2 + y^2 - 6x + 2y + 6 = 0 \end{cases}$$

suy ra $(6 - 2a)x - (4a + 4)y + 2a - 8 = 0$. PT đường thẳng $AB$ có dạng $(6 - 2a)x - (4a + 4)y + 2a - 8 = 0$. Vì $AB$ đi qua $N(2; -1)$ nên tìm được $a = -4$. Vậy $M(-4; -7)$. $\blacksquare$

**Thí dụ 3.** *Cho đường tròn $(C)$ có phương trình $(x - 3)^2 + (y - 1)^2 = 4$ và đường thẳng $d : x + y + 5 = 0$. Tìm điểm $M \in d$ sao cho từ $M$ kẻ được hai tiếp tuyến đến $(C)$ với các tiếp điểm là $A, B$ và đoạn $AB$ có độ dài lớn nhất.*

**Lời giải.** (h. 2)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/427/figures/fig-04-hinh-2.svg' | relative_url }}" alt="Hình 2 — Thí dụ 3">
  <figcaption>Hình 2</figcaption>
</figure>

Đường tròn $(C)$ có tâm $I(3; 1)$ và $R = 2$. Do $M \in d$ nên $M(a; -a - 5)$, $MI^2 = 2a^2 + 6a + 45$. Gọi $H = AB \cap MI$ ta có $MA^2 = MI^2 - IA^2 = 2a^2 + 6a + 41$.

Từ $\dfrac{1}{AH^2} = \dfrac{1}{AI^2} + \dfrac{1}{AM^2} \Rightarrow AH^2 = \dfrac{4(2a^2 + 6a + 41)}{2a^2 + 6a + 45} \Rightarrow AB^2 = 4AH^2 = 16 - \dfrac{64}{2a^2 + 6a + 45}$.

*(Lưu ý: để $AB$ lớn nhất thì $2a^2 + 6a + 45$ lớn nhất hoặc trong nguyên bản tạp chí viết $AH^2 = \frac{2a^2+6a+45}{4(2a^2+6a+41)} \Rightarrow AB^2 = 1 + \frac{4}{2a^2+6a+41}$, để $AB$ lớn nhất thì $2a^2 + 6a + 41$ nhỏ nhất.)* Khi đó $a = -\dfrac{3}{2}$. Vậy $M\left(-\dfrac{3}{2}; -\dfrac{7}{2}\right)$. $\blacksquare$

## Dạng 2. Đường tròn và dây cung

- Giả sử $H$ là trung điểm của dây cung $AB$ thì (h. 3): $IH \perp AB$, $d(I; a) = IH = \sqrt{R^2 - \dfrac{AB^2}{4}}$.
- Phương tích: $\mathscr{P}_{M/(I)} = \overline{MA} \cdot \overline{MB} = IM^2 - R^2$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/427/figures/fig-04-hinh-3.svg' | relative_url }}" alt="Hình 3 — Đường tròn và dây cung">
  <figcaption>Hình 3</figcaption>
</figure>

**Thí dụ 4.** *Cho đường tròn $(C)$ có phương trình $(x + 1)^2 + (y - 2)^2 = 9$ và điểm $M(2; 3)$. Viết phương trình đường thẳng $\Delta$ qua $M$ cắt $(C)$ tại $A$ và $B$ sao cho $MA^2 + MB^2 = 18$.*

**Lời giải.** (h. 3) Đường tròn $(C)$ có tâm $I(-1; 2)$ và $R = 3$. Dễ thấy $M$ nằm ngoài đường tròn nên $MA \cdot MB = MI^2 - R^2 = 10 - 9 = 1$. Theo đề bài có

$$\begin{cases} MA^2 + MB^2 = 18 \\ MA \cdot MB = 1 \end{cases} \Rightarrow (MA - MB)^2 = 16 \Rightarrow AB = 4.$$

PT $\Delta : a(x - 2) + b(y - 3) = 0$ ($a^2 + b^2 > 0$). Từ $d(I; \Delta) = \sqrt{R^2 - \dfrac{AB^2}{4}} = \sqrt{5}$, suy ra

$$\frac{|-3a - b|}{\sqrt{a^2 + b^2}} = \sqrt{5} \quad \text{(nguyên bản: } \frac{|3a + 2b|}{\sqrt{a^2 + b^2}} = \sqrt{5} \Leftrightarrow 2a^2 + 3ab - 2b^2 = 0 \Leftrightarrow \left[\begin{array}{l} a = -2b \\ b = 2a \end{array}\right.\text{)}.$$

PT hai đường thẳng thỏa mãn yêu cầu bài toán là $2x - y - 1 = 0$, $x + 2y - 8 = 0$. $\blacksquare$

**Thí dụ 5.** *Cho hai đường thẳng $d_1 : 4x - 3y + 14 = 0$, $d_2 : 3x + 4y + 13 = 0$ và điểm $M(-2; 2)$. Viết phương trình đường tròn $(C)$ đi qua $M$, tiếp xúc $d_1$ và cắt $d_2$ theo dây cung $AB = 8$.*

**Lời giải.** (h. 4)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/427/figures/fig-04-hinh-4.svg' | relative_url }}" alt="Hình 4 — Thí dụ 5">
  <figcaption>Hình 4</figcaption>
</figure>

Vì $M \in d_1$ nên $M$ là tiếp điểm của $(C)$ và $d_1$. Do $d_1 \perp d_2$ nên

$$d(I; d_2) = d(M; d_2) = \frac{|-6 + 8 + 13|}{\sqrt{9 + 16}} = 3.$$

$$R = IA = \sqrt{\left(\frac{AB}{2}\right)^2 + IH^2} = \sqrt{4^2 + 3^2} = 5.$$

Đường thẳng $IM$ đi qua $M$ và vuông góc với $d_1$ có PT

$$IM : \begin{cases} x = -2 + 4t \\ y = 2 - 3t \end{cases} \Rightarrow I(-2 + 4t; 2 - 3t).$$

Ta có $IM = 5 \Leftrightarrow \sqrt{16t^2 + 9t^2} = 5$. Tìm được $t = 1$ hoặc $t = -1 \Rightarrow I(2; -1)$ hoặc $I(-6; 5)$.

Vậy có hai đường tròn thỏa mãn với PT là $(x - 2)^2 + (y + 1)^2 = 25$; $(x + 6)^2 + (y - 5)^2 = 25$. $\blacksquare$

**Thí dụ 6.** *Cho đường tròn $(C) : x^2 + y^2 - 4x - 4y + 4 = 0$ và đường thẳng $d : x + y - 2 = 0$ cắt đường tròn $(C)$ tại hai điểm phân biệt $A, B$. Tìm điểm $M \in (C)$ sao cho chu vi tam giác $MAB$ lớn nhất.*

**Lời giải.** (h. 5) Đường tròn $(C)$ có tâm $I(2; 2)$ và bán kính $R = 2$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/427/figures/fig-04-hinh-5.svg' | relative_url }}" alt="Hình 5 — Thí dụ 6">
  <figcaption>Hình 5</figcaption>
</figure>

Do $AB$ không đổi nên chu vi tam giác $MAB$ lớn nhất khi $MA + MB$ lớn nhất. Mà $MA + MB \le \sqrt{2(MA^2 + MB^2)}$ nên ta đi xét tổng $MA^2 + MB^2$.

Trước tiên ta thấy $M$ phải thuộc cung lớn $\widehat{AB}$. Lấy $M$ bất kì thuộc cung lớn $\widehat{AB}$ của $(C)$. Đặt $\widehat{MIA} = u$, $\widehat{MIB} = v$ và $\widehat{AIB} \le \pi$ thì $MA^2 = IA^2 + IM^2 - 2IA \cdot IM \cos u \Rightarrow MA^2 = 8 - 8\cos u$. Tương tự $MB^2 = 8 - 8\cos v$.

$$\begin{aligned}
MA^2 + MB^2 &= 16 - 8(\cos u + \cos v) = 16 - 16\cos\frac{u + v}{2}\cos\frac{u - v}{2} \\
&= 16 - 16\cos\frac{2\pi - \widehat{AIB}}{2}\cos\frac{u - v}{2} = 16 + 16\cos\frac{\widehat{AIB}}{2}\cos\frac{u - v}{2} \le 16 + 16\cos\frac{\widehat{AIB}}{2}.
\end{aligned}$$

Đẳng thức xảy ra khi $\cos\dfrac{u - v}{2} = 1 \Leftrightarrow u = v \Leftrightarrow MA = MB$, hay $M$ là điểm chính giữa cung lớn $\widehat{AB}$.

Đường thẳng qua $I(2; 2)$ và vuông góc với $d$ có PT là $x - y = 0$. Tọa độ điểm $M$ cần tìm thỏa mãn hệ PT

$$\begin{cases} x - y = 0 \\ x^2 + y^2 - 4x - 4y + 4 = 0 \end{cases} \Leftrightarrow \left[\begin{array}{l} x = y = 2 + \sqrt{2} \text{ (thỏa mãn do } M \text{ thuộc cung lớn)} \\ x = y = 2 - \sqrt{2} \text{ (loại, do } M \text{ thuộc cung nhỏ).} \end{array}\right.$$

Vậy $M(2 + \sqrt{2}; 2 + \sqrt{2})$. $\blacksquare$

## Dạng 3. Đường tròn và một số vấn đề liên quan đến tam giác

**Thí dụ 7.** *Cho tam giác $ABC$ vuông ở $A$, $B(1; 1)$. Đường tròn đường kính $AB$ có phương trình $(C) : x^2 + y^2 - 4x - 2y + 4 = 0$ cắt cạnh $BC$ tại $H$ sao cho $BC = 4BH$. Tìm tọa độ đỉnh $C$.*

**Lời giải.** (h. 6) Đường tròn $(C)$ có tâm $I(2; 1)$ và bán kính $R = 1$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/427/figures/fig-04-hinh-6.svg' | relative_url }}" alt="Hình 6 — Thí dụ 7">
  <figcaption>Hình 6</figcaption>
</figure>

Vì $A$ và $B$ đối xứng nhau qua $I$ nên có $A(3; 1)$. Do $AC \perp IB$ nên PT $AC : x = 3$.

Gọi $C(3; c)$ thuộc đường thẳng $AC$. Từ $\overrightarrow{BC} = 4\overrightarrow{BH}$ tìm được $H\left(\dfrac{3}{2}; \dfrac{c + 3}{4}\right)$.

Do $H \in (C)$ nên

$$\left(\frac{3}{2}\right)^2 + \left(\frac{c + 3}{4}\right)^2 - 6 - \frac{c + 3}{2} + 4 = 0 \Leftrightarrow \left[\begin{array}{l} c = 1 + 2\sqrt{3} \\ c = 1 - 2\sqrt{3}. \end{array}\right.$$

Vậy có hai điểm $C$ thỏa mãn là $C_1(3; 1 + 2\sqrt{3})$, $C_2(3; 1 - 2\sqrt{3})$. $\blacksquare$

**Thí dụ 8.** *Cho tam giác $ABC$ có đường phân giác trong góc $ABC$ và đường trung tuyến kẻ từ $B$ lần lượt có phương trình $d_1 : x + y - 2 = 0$; $d_2 : 4x + 5y - 9 = 0$. Biết $M\left(2; \dfrac{1}{2}\right)$ thuộc cạnh $AB$ và bán kính đường tròn ngoại tiếp tam giác $ABC$ là $R = \dfrac{15}{6}$. Tìm tọa độ các đỉnh $A, B, C$.*

**Lời giải.** (h. 7)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/427/figures/fig-04-hinh-7.svg' | relative_url }}" alt="Hình 7 — Thí dụ 8">
  <figcaption>Hình 7</figcaption>
</figure>

Tọa độ đỉnh $B$ là nghiệm của hệ PT:

$$\begin{cases} x + y - 2 = 0 \\ 4x + 5y - 9 = 0 \end{cases} \Leftrightarrow \begin{cases} x = 1 \\ y = 1 \end{cases} \Rightarrow B(1; 1).$$

Gọi $M'$ là điểm đối xứng của $M$ qua $d_1$. PT $MM' : 2x - 2y - 3 = 0$. Gọi $H = MM' \cap d_1$, tọa độ điểm $H$ thỏa mãn hệ PT

$$\begin{cases} 2x - 2y - 3 = 0 \\ x + y - 2 = 0 \end{cases} \Rightarrow H\left(\frac{7}{4}; \frac{1}{4}\right).$$

Do $H$ là trung điểm của $MM'$ nên $M'\left(\dfrac{3}{2}; 0\right)$. Đường thẳng $AB$ đi qua $B$ và $M$ nên có PT là $AB : x + 2y - 3 = 0$. Đường thẳng $BC$ đi qua $B$ và $M'$ nên có PT là $BC : 2x + y - 3 = 0$.

Gọi $\alpha$ là góc giữa hai đường thẳng $AB$ và $BC$, ta có $\cos\alpha = \dfrac{|2 \cdot 1 + 1 \cdot 2|}{\sqrt{5} \cdot \sqrt{5}} = \dfrac{4}{5}$, suy ra $\sin\widehat{ABC} = \sqrt{1 - \cos^2\alpha} = \dfrac{3}{5}$.

Từ định lí sin trong tam giác $ABC$ có $2R = \dfrac{AC}{\sin\widehat{ABC}} \Rightarrow AC = 3$.

Do $A \in AB, C \in BC$ nên $A\left(a; \dfrac{3 - a}{2}\right)$, $C(c; 3 - 2c)$. Trung điểm của $AC$ là $N\left(\dfrac{a + c}{2}; \dfrac{9 - a - 4c}{4}\right)$.

$$\begin{cases} N \in d_2 \\ AC = 3 \end{cases} \Leftrightarrow \begin{cases} a - 4c + 3 = 0 \\ (c - a)^2 + \left(\dfrac{a - 4c + 3}{2}\right)^2 = 9 \end{cases} \Leftrightarrow \begin{cases} a - 4c + 3 = 0 \\ (c - a)^2 = 9 \end{cases} \Leftrightarrow \left[\begin{array}{l} a = 5, c = 2 \\ a = -3, c = 0. \end{array}\right.$$

- Khi $a = 5, c = 2$ ta được $A(5; -1), C(2; -1)$ (thỏa mãn).
- Khi $a = -3, c = 0$ ta được $A(-3; 3), C(0; 3)$ (loại, do $M$ nằm ngoài đoạn $AB$).

Vậy $A(5; -1)$, $B(1; 1)$, và $C(2; -1)$. $\blacksquare$

## Bài tập

1. Cho đường tròn $(C) : x^2 + y^2 - 2x - 4y - 4 = 0$, đường thẳng $\Delta : x + y + 5 = 0$ cắt $(C)$ tại hai điểm $A$ và $B$. Viết phương trình đường thẳng $d$ tiếp xúc với $(C)$ tại $M$ và cắt đường thẳng $\Delta$ tại $N$ sao cho $MN = AB$.
2. Cho đường tròn $(C) : (x - 2)^2 + (y - 3)^2 = 10$ nội tiếp hình vuông $ABCD$. Tìm tọa độ các đỉnh của hình vuông, biết cạnh $AB$ đi qua $M(-3; -2)$ và điểm $A$ có hoành độ dương.
3. Cho tam giác $ABC$ nội tiếp đường tròn $(T) : (x - 1)^2 + (y + 2)^2 = 5$, $\widehat{ABC} = 90^\circ$, $A(2; 0)$ và $S_{ABC} = 4$. Tìm tọa độ điểm $B$.
4. Cho đường tròn $(T)$ ngoại tiếp tam giác $ABC$ có $A(0; 5)$, $B(3; -4)$. Trọng tâm $G$ nằm trên đường thẳng $d : x - y - 1 = 0$. Trực tâm $H$ có hoành độ bằng $3$. Tìm tọa độ điểm $C$, biết $C$ có hoành độ dương. Viết phương trình đường tròn $(T)$.
5. Cho đường tròn $(C) : x^2 + (y + 1)^2 = 2$ và đường thẳng $d : x - 2y - 4 = 0$. Tìm tọa độ điểm $M \in d$ sao cho từ $M$ kẻ hai tiếp tuyến $MA, MB$ ($A, B$ là tiếp điểm) tới $(C)$ để $S_{MAB} = 1$.

> **Thông báo tòa soạn (tr. 10):** Mời bạn đọc liên hệ thư từ, bài vở qua địa chỉ Email mới: `toanhoctuoitrevietnam@gmail.com`. Cuốn đóng tập Tạp chí Toán học & Tuổi trẻ năm 2012 gồm 12 số Tạp chí và 2 số đặc san 2 và 3 được phát hành vào tháng 2/2013 (giá bìa: 152.000 đồng).
