---
layout: thtt_article
title: "Phương pháp đại số trong lời giải các bài toán hình học"
slug: 01-phuong-phap-dai-so-trong-loi-giai-cac-bai-toan-hinh-hoc
section: "Dành cho Trung học cơ sở"
author: "Đỗ Quang Minh (GV THCS Nguyễn Bá Ngọc, An Xuân, Tuy An, Phú Yên)"
issue: 493
month: "07"
year: 2018
magazine_pages: "1–5"
pages: [3, 4, 5, 6, 7]
lang: vi
permalink: /thtt/493/01-phuong-phap-dai-so-trong-loi-giai-cac-bai-toan-hinh-hoc/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/493/photos/header-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho Trung học cơ sở">
</figure>

Các bài toán hình học thường được giải bằng phương pháp hình học thuần túy. Tuy nhiên ta còn có thể vận dụng phương pháp đại số để giải các bài toán nói trên. Trong bài viết này, chúng tôi xin giới thiệu cách vận dụng phương pháp đại số vào giải một số dạng toán hình học.

## 1. Vận dụng phương pháp đại số vào dạng bài tập tính toán

Trong dạng bài tập này, chúng ta thực hiện các bước sau:

- Chọn ẩn, đặt điều kiện cho ẩn.
- Biểu diễn các đại lượng hình học chưa biết, đã biết thông qua ẩn.
- Dựa vào các hệ thức hình học đã biết để lập phương trình, hệ phương trình.
- Giải PT, hệ PT để tìm nghiệm.
- Chọn nghiệm thích hợp rồi trả lời.

### Thí dụ 1
*Cho đường tròn tâm $O$, đường kính $AB = 2R$, $C$ là một điểm chính giữa cung $\widehat{AB}$. Hai tiếp tuyến với đường tròn $(O)$ tại $A$ và $C$ cắt nhau ở $D$. Trên đoạn $DC$ lấy điểm $E$ sao cho $DE = \dfrac{1}{3}DC$. Trên đoạn $BC$ lấy điểm $F$ sao cho $EF = EA$. Kẻ $FG$ vuông góc với đường thẳng $DC$ ($G \in DC$). Tính độ dài đoạn thẳng $CG$ theo $R$ (Trích đề thi tuyển sinh vào lớp 10 THPT, năm học 2017 – 2018, Tỉnh Phú Yên).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/493/figures/hinh-01-vd1-1-duong-tron-oadc.svg' | relative_url }}" alt="Hình vẽ Thí dụ 1 phần 1">
</figure>

**Lời giải.** Từ giả thiết suy ra tứ giác $OADC$ là hình vuông và tam giác $CGF$ vuông cân tại $G$.

Đặt $CG = GF = x$, với $0 < x < R$. Áp dụng định lý Pythagore vào các tam giác vuông $ADE$, $EGF$ và kết hợp với $AE = EF$ ta có:

$$AE^2 = EF^2 \Leftrightarrow R^2 + \frac{R^2}{9} = \left(\frac{2}{3}R + x\right)^2 + x^2$$

$$\Leftrightarrow 3x^2 + 2Rx - R^2 = 0 \Leftrightarrow x = \frac{R}{3}$$

(loại nghiệm $x = -R$). Vậy $CG = \dfrac{R}{3}$.

### Thí dụ 2
*Cho tam giác $ABC$ cân tại $A$ có đường trung tuyến $AM$ và đường phân giác $BD$ sao cho $BD = 2AM$. Tính số đo $\widehat{BAC}$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/493/figures/hinh-02-vd1-2-tam-giac-can-abc.svg' | relative_url }}" alt="Hình vẽ Thí dụ 2 phần 1">
</figure>

**Lời giải.** Gọi $N$ là trung điểm của $AB$ thì $MN \parallel AC$ và $MN$ cắt $BD$ tại trung điểm $I$ của $BD \Rightarrow ID = AM \Rightarrow$ tứ giác $ADMI$ là hình thang cân $\Rightarrow \widehat{BDA} = \widehat{MAC} = \widehat{MAB} = \dfrac{1}{2}\widehat{BAC}$.

Khi đó, đặt $\widehat{BAC} = 2x$, với $0^\circ < x < 90^\circ$ thì

$$\widehat{ABC} = \widehat{ACB} = 90^\circ - x \quad \text{và} \quad \widehat{ABD} = \widehat{CBD} = \frac{90^\circ - x}{2}.$$

Kết hợp với tính chất của góc ngoài tam giác, ta có: $\widehat{ADB} = \widehat{CBD} + \widehat{ACB}$

$$\Leftrightarrow \frac{1}{2}\cdot 2x = \frac{90^\circ - x}{2} + 90^\circ - x \Leftrightarrow x = 54^\circ.$$

Vậy $\widehat{BAC} = 2 \times 54^\circ = 108^\circ$.

### Thí dụ 3
*Cho $\triangle ABC$ có diện tích $1\,\text{m}^2$. Trên hai cạnh $AB, AC$ lần lượt lấy hai điểm $M, N$ sao cho $AM = 3BM$ và $AN = 4CN$. Gọi $O$ là giao điểm của $BN$ và $CM$. Tính diện tích các tam giác $AOB$ và $AOC$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/493/figures/hinh-03-vd1-3-dien-tich-abc.svg' | relative_url }}" alt="Hình vẽ Thí dụ 3 phần 1">
</figure>

**Lời giải.** Đặt $S_{AOB} = x$; $S_{AOC} = y$, với $0 < x, y < 1$.

Vì $AM = 3BM$, nên $\dfrac{AM}{AB} = \dfrac{3}{4}$

$$\Rightarrow \frac{S_{AOM}}{S_{AOB}} = \frac{3}{4} \Rightarrow S_{AOM} = \frac{3}{4}S_{AOB} = \frac{3}{4}x.$$

Tương tự, ta cũng tính được $S_{AON} = \dfrac{4}{5}y$. Kết hợp với:

$$S_{ABN} = S_{AOB} + S_{AON} = x + \frac{4}{5}y \quad \text{và} \quad S_{ABN} = \frac{4}{5}S_{ABC} = \frac{4}{5},$$

ta có $x + \dfrac{4}{5}y = \dfrac{4}{5} \Leftrightarrow 5x + 4y = 4 \quad (1)$.

Lập luận tương tự, ta cũng có:

$$S_{AOC} + S_{AOM} = S_{ACM} \Leftrightarrow y + \frac{3}{4}x = \frac{3}{4} \Leftrightarrow 3x + 4y = 3 \quad (2).$$

Từ $(1)$ và $(2)$, ta có hệ PT $\begin{cases} 5x + 4y = 4 \\ 3x + 4y = 3 \end{cases} \quad (*)$.

Giải hệ PT $(*)$, ta được nghiệm $\begin{cases} x = \dfrac{1}{2} \\[4pt] y = \dfrac{3}{8} \end{cases}$ (thỏa mãn).

Vậy $S_{AOB} = \dfrac{1}{2}\,\text{m}^2$, $S_{AOC} = \dfrac{3}{8}\,\text{m}^2$.

## 2. Vận dụng phương pháp đại số vào dạng bài tập chứng minh họ đường thẳng đi qua điểm cố định

**Kiến thức vận dụng:**

- Phương trình họ đường thẳng $(\Delta_m)$ có dạng $m\cdot f(x, y) + h(x, y) = 0$. Khi đó họ đường thẳng $(\Delta_m)$ luôn đi qua điểm cố định có tọa độ là nghiệm của hệ PT $\begin{cases} f(x, y) = 0 \\ h(x, y) = 0 \end{cases}$.
- Hai đường thẳng $(d): y = ax + b$, $(d'): y = a'x + b'$ vuông góc với nhau $\Leftrightarrow a \cdot a' = -1$.

### Thí dụ 1
*Cho góc vuông $xOy$. Một hình chữ nhật $OABC$ có chu vi không đổi sao cho $A, C$ là hai điểm thay đổi thuộc tia $Ox, Oy$. Chứng minh rằng đường thẳng đi qua $B$ và vuông góc với $AC$ luôn đi qua một điểm cố định.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/493/figures/hinh-04-vd2-1-hcn-oabc.svg' | relative_url }}" alt="Hình vẽ Thí dụ 1 phần 2">
</figure>

**Lời giải.** Giả sử chu vi hình chữ nhật $OABC$ là $2a$ (với $a$ có độ dài không đổi). Ta lập hệ tọa độ vuông góc có trục hoành chứa $Ox$ và trục tung chứa $Oy$. Không mất tính tổng quát, giả sử $a = 1$. Nếu tọa độ điểm $A(m; 0)$ thì tọa độ các điểm $C(0; 1 - m)$; $B(m; 1 - m)$, với $m \neq 0$ và $m \neq 1$. Ta có PT đường thẳng $(AC)$ có dạng:

$$y = -\frac{1 - m}{m}x + 1 - m.$$

$\Rightarrow$ PT đường thẳng $(\Delta_m)$ đi qua $B$ và vuông góc với đường thẳng $(AC)$ là:

$$y = \frac{m}{1 - m}x + \frac{1 - 2m}{1 - m} \Leftrightarrow m(x + y - 2) + (1 - y) = 0, \quad \text{với } m \neq 0 \text{ và } m \neq 1.$$

Từ đó họ đường thẳng $(\Delta_m)$ đi qua $B$ và vuông góc với đường thẳng $(AC)$ luôn đi qua điểm cố định $I$ có tọa độ là nghiệm của hệ PT:

$$\begin{cases} x + y - 2 = 0 \\ 1 - y = 0 \end{cases} \Leftrightarrow \begin{cases} x = 1 \\ y = 1. \end{cases}$$

### Thí dụ 2
*Cho góc vuông $xOy$ và hai điểm $A, B$ chuyển động trên $Ox, Oy$ sao cho $OA + OB = a$ ($a$ là độ dài cho trước). Chứng minh rằng đường trung trực của đoạn $AB$ luôn đi qua một điểm cố định.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/493/figures/hinh-05-vd2-2-trung-truc-ab.svg' | relative_url }}" alt="Hình vẽ Thí dụ 2 phần 2">
</figure>

**Lời giải.** Ta lập hệ tọa độ vuông góc có trục hoành chứa $Ox$ và trục tung chứa $Oy$. Không mất tính tổng quát, giả sử $a = 1$. Nếu tọa độ điểm $A(m; 0)$ thì tọa độ điểm $B(0; 1 - m)$, với $m \neq 0$.

Khi đó PT đường trung trực $(d_m)$ của đoạn thẳng $AB$ có dạng:

$$(x - m)^2 + (y - 0)^2 = (x - 0)^2 + (y - (1 - m))^2 \Leftrightarrow 2m(x + y - 1) + (1 - 2y) = 0.$$

Vậy họ đường thẳng $(d_m)$ luôn đi qua điểm cố định $K$ có tọa độ là nghiệm của hệ PT

$$\begin{cases} x + y - 1 = 0 \\ 1 - 2y = 0 \end{cases} \Leftrightarrow x = y = \frac{1}{2}.$$

## 3. Vận dụng phương pháp đại số vào dạng bài tập cực trị hình học

Kiến thức được vận dụng trong dạng bài tập này là các bất đẳng thức Cauchy, Bunyakovsky, ...

### Thí dụ 1
*Cho hình vuông $ABCD$ có cạnh bằng $a$. Trên các cạnh $AB, BC, CD, DA$ lần lượt lấy các điểm $M, N, P, Q$ sao cho $AM = BN = CP = DQ$. Tìm vị trí của điểm $M$ sao cho tứ giác $MNPQ$ có chu vi nhỏ nhất.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/493/figures/hinh-06-vd3-1-hinh-vuong-mnpq.svg' | relative_url }}" alt="Hình vẽ Thí dụ 1 phần 3">
</figure>

**Lời giải.** Dễ thấy tứ giác $MNPQ$ là hình vuông, suy ra chu vi tứ giác $MNPQ$ có chu vi nhỏ nhất khi và chỉ khi $MQ$ nhỏ nhất. Đặt $AM = x$, với $0 < x < a$. Khi đó $AQ = MB = a - x$.

Áp dụng định lý Pythagore vào tam giác vuông $AMQ$, ta có:

$$MQ^2 = AM^2 + AQ^2 = x^2 + (a - x)^2 \ge \frac{1}{2}[x + (a - x)]^2 = \frac{a^2}{2}$$

$$\Rightarrow MQ \ge \frac{a\sqrt{2}}{2} \text{ (không đổi)}.$$

Đẳng thức xảy ra khi và chỉ khi $x = a - x \Leftrightarrow x = \dfrac{a}{2} \Leftrightarrow M$ là trung điểm của $AB$. Vậy khi $M$ là trung điểm của $AB$ thì chu vi tứ giác $MNPQ$ có giá trị nhỏ nhất là $2a\sqrt{2}$.

### Thí dụ 2
*Cho $\triangle ABC$ có các đường trung tuyến $BE$ và $CF$ cắt nhau ở $G$. Gọi $D$ là một điểm trên cạnh $BC$. Qua $D$ kẻ đường thẳng song song với $CF$, cắt $BE$ và $BA$ theo thứ tự ở $I$ và $M$. Qua $D$ kẻ đường thẳng song song với $BE$, cắt $CF$ và $CA$ theo thứ tự ở $K$ và $N$. Tìm vị trí của điểm $D$ trên cạnh $BC$ để tứ giác $GIDK$ có diện tích lớn nhất.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/493/figures/hinh-07-vd3-2-tu-giac-gidk.svg' | relative_url }}" alt="Hình vẽ Thí dụ 2 phần 3">
</figure>

**Lời giải.** Đặt $\begin{cases} BD = x \\ CD = y \end{cases} \Rightarrow x + y = BC$ (với $0 < x, y < BC$).

Từ giả thiết có $S_{GBC} = \dfrac{1}{3}S_{ABC}$ (không đổi) và các tam giác $IBD, GBC, KDC$ đồng dạng suy ra

$$\frac{S_{GIDK}}{S_{GBC}} = \frac{S_{GBC} - S_{IBD} - S_{KDC}}{S_{GBC}} = 1 - \left(\frac{x}{BC}\right)^2 - \left(\frac{y}{BC}\right)^2 = 1 - \frac{x^2 + y^2}{(x + y)^2}.$$

Từ đó $S_{GIDK}$ lớn nhất $\Leftrightarrow \dfrac{x^2 + y^2}{(x + y)^2}$ nhỏ nhất.

Lại có: $2(x^2 + y^2) \ge (x + y)^2 \Leftrightarrow \dfrac{x^2 + y^2}{(x + y)^2} \ge \dfrac{1}{2}$.

Đẳng thức xảy ra khi và chỉ khi $x = y \Leftrightarrow BD = CD \Leftrightarrow D$ là trung điểm của $BC$. Vậy khi $D$ là trung điểm của $BC$ thì diện tích tứ giác $GIDK$ có giá trị lớn nhất bằng $\dfrac{1}{6}S_{ABC}$.

## 4. Vận dụng phương pháp đại số vào dạng bài tập quỹ tích

**Kiến thức vận dụng:** Cho hai điểm $A(x_A; y_A)$, $B(x_B; y_B)$ và $I(x; y)$ là trung điểm của đoạn thẳng $AB$ thì

$$\begin{cases} x = \dfrac{x_A + x_B}{2} \\[4pt] y = \dfrac{y_A + y_B}{2}. \end{cases}$$

### Thí dụ 1
*Hai điểm $A, B$ di động lần lượt trên hai cạnh $Ox, Oy$ của góc vuông $xOy$, sao cho $OA + OB = 2m$ ($m$ là độ dài cho trước). Tìm quỹ tích các trung điểm $M$ của đoạn thẳng $AB$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/493/figures/hinh-08-vd4-1-quy-tich-trung-diem.svg' | relative_url }}" alt="Hình vẽ Thí dụ 1 phần 4">
</figure>

**Lời giải.** *Phần thuận.* Ta lập hệ tọa độ vuông góc có trục hoành chứa $Ox$ và trục tung chứa $Oy$. Theo đề bài thì có: $A(x_A; 0)$, $B(0; y_B)$ và $x_A + y_B = 2m$ (với $x_A, y_B \ge 0$ và $x_A^2 + y_B^2 \neq 0$).

Gọi $M(x; y)$ là trung điểm của đoạn thẳng $AB$. Khi đó ta có:

$$\begin{cases} x = \dfrac{x_A + 0}{2} = \dfrac{x_A}{2} \\[4pt] y = \dfrac{0 + y_B}{2} = \dfrac{y_B}{2} \end{cases} \Rightarrow x + y = \frac{x_A + y_B}{2} = m \Leftrightarrow y = -x + m.$$

Từ đó trung điểm $M$ thuộc đường thẳng $(d): y = -x + m$.

*Giới hạn.* Khi $B \equiv O$ thì $M \equiv M_1$ thuộc tia $Ox$ sao cho $OM_1 = m$. Khi $A \equiv O$ thì $M \equiv M_2$ thuộc tia $Oy$ sao cho $OM_2 = m$. Do đó trung điểm $M$ thuộc đoạn thẳng $M_1M_2$ của đường thẳng $(d): y = -x + m$.

*Phần đảo.* Trên đoạn thẳng $M_1M_2$ của đường thẳng $(d): y = -x + m$ ta lấy bất kỳ một điểm $M'(x'; y')$. Dựng đường tròn $(M'; M'O)$ cắt $Ox$ tại $A'(x_{A'}; 0)$, cắt $Oy$ tại $B'(0; y_{B'})$. Ta sẽ chứng minh $x_{A'} + y_{B'} = 2m$. Thật vậy, từ cách dựng đường tròn $(M'; M'O)$, suy ra $M'$ là trung điểm của $A'B'$

$$\Rightarrow \begin{cases} x' = \dfrac{x_{A'}}{2} \\[4pt] y' = \dfrac{y_{B'}}{2}. \end{cases}$$

Kết hợp với $x' + y' = m$ (do $M'$ thuộc đường thẳng $(d): y = -x + m$), ta suy ra: $x_{A'} + y_{B'} = 2m$. Tức là $OA' + OB' = 2m$.

*Kết luận.* Quỹ tích các trung điểm $M$ là đoạn thẳng $M_1M_2$, với hai điểm $M_1, M_2$ lần lượt trên hai cạnh $Ox, Oy$ sao cho $OM_1 = OM_2 = m$.

### Thí dụ 2
*Cho $\triangle ABC$ nhọn, $M$ là điểm chuyển động trên cạnh $BC$. Dựng hình chữ nhật $MNPQ$ ($N, P \in AB$, $Q \in AC$). Khi điểm $M$ chuyển động trên cạnh $BC$ thì tâm của hình chữ nhật $MNPQ$ chuyển động trên đường nào?*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/493/figures/hinh-09-vd4-2-tam-hcn-mnpq.svg' | relative_url }}" alt="Hình vẽ Thí dụ 2 phần 4">
</figure>

**Lời giải.** *Phần thuận.* Lập hệ tọa độ vuông góc có hai điểm $A, B$ nằm trên trục hoành $Ox$, điểm $C$ nằm trên trục tung $Oy$, sao cho các điểm $A(a; 0)$, $B(b; 0)$, $C(0; c)$. Giả sử PT đường thẳng $(MQ)$ có dạng: $y = m$, với $0 \le m \le c$. Khi đó:

PT đường thẳng $(AC)$ là: $y = -\dfrac{c}{a}x + c$.

PT đường thẳng $(BC)$ là: $y = -\dfrac{c}{b}x + c$.

Suy ra tọa độ của các điểm $M\left(\dfrac{b}{c}(c - m); m\right)$, $Q\left(\dfrac{a}{c}(c - m); m\right) \Rightarrow P\left(\dfrac{a}{c}(c - m); 0\right)$.

Gọi $I(x; y)$ là trung điểm của đoạn thẳng $MP$, ta có:

$$\begin{cases} x = \dfrac{a + b}{2c}(c - m) \\[4pt] y = \dfrac{m}{2} \end{cases} \Rightarrow y = -\frac{c}{a + b}x + \frac{c}{2}.$$

Suy ra điểm $I$ thuộc đường thẳng $(d): y = -\dfrac{c}{a + b}x + \dfrac{c}{2}$.

*Giới hạn.* Khi $M \equiv B$ thì $I \equiv K$ (với $K$ là trung điểm của $AB$). Khi $M \equiv C$ thì $I \equiv H$ (với $H$ là trung điểm của $OC$).

*Kết luận.* Khi điểm $M$ chuyển động trên cạnh $BC$ thì tâm $I$ của hình chữ nhật $MNPQ$ chuyển động trên đoạn thẳng $HK$ (với $H, K$ lần lượt là trung điểm của $OC, AB$).

## 5. Vận dụng phương pháp đại số vào dạng bài tập dựng hình

### Thí dụ 1
*Từ một điểm $P$ ở ngoài đường tròn $(O; R)$, hãy dựng một cát tuyến $PAB$ ($A$ nằm giữa $P$ và $B$) với đường tròn sao cho $PA = AB$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/493/figures/hinh-10-vd5-1-cat-tuyen-pab.svg' | relative_url }}" alt="Hình vẽ Thí dụ 1 phần 5">
</figure>

**Lời giải.** *Phân tích.* Giả sử đã dựng được cát tuyến $PAB$ sao cho $PA = AB$. Từ $P$ dựng tiếp tuyến $PC$ của đường tròn $(O; R)$, khi đó $PC = a$ (không đổi).

Đặt $PA = AB = x$. Từ kết quả $PA \cdot PB = PC^2 \Leftrightarrow 2x^2 = a^2 \Leftrightarrow x = \sqrt{a \cdot \dfrac{a}{2}}$, ta có cách dựng sau:

*Cách dựng:*

- Từ $P$ dựng tiếp tuyến $PC = a$ của đường tròn $(O; R)$.
- Dựng đoạn trung bình nhân $x$ của $a$ và $\dfrac{a}{2}$.
- Dựng cung tròn tâm $P$ bán kính $x$ cắt đường tròn $(O; R)$ tại $A$.
- Nối $PA$, kéo dài cắt đường tròn $(O; R)$ tại $B$.

Như vậy $PAB$ là cát tuyến cần dựng.

*Chứng minh.* Theo cách dựng trên ta có $x = \sqrt{a \cdot \dfrac{a}{2}}$. Kết hợp với $PA \cdot PB = PC^2 = a^2$, $PA = x$, ta suy ra $AB = x = PA$.

*Biện luận:*

- Vì cung tròn tâm $P$, bán kính $x$ có thể cắt đường tròn $(O; R)$ tại hai điểm nên thông thường bài toán có hai nghiệm hình.
- Khi cung tròn $(P; x)$ tiếp xúc với đường tròn $(O; R)$ thì bài toán có một nghiệm hình và cát tuyến cần dựng đi qua tâm $O$ của đường tròn.
- Khi cung tròn $(P; x)$ không có điểm chung với đường tròn $(O; R)$ thì bài toán vô nghiệm.

### Thí dụ 2
*Hãy dựng đoạn thẳng có độ dài bằng $\dfrac{10}{3}$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/493/figures/hinh-11-vd5-2-dung-doan-10-3.svg' | relative_url }}" alt="Hình vẽ Thí dụ 2 phần 5">
</figure>

**Lời giải.** *Phân tích.* Đặt $x = \dfrac{10}{3}$ thì $\dfrac{x}{5} = \dfrac{2}{3}$, suy ra $x$ là số hạng chưa biết trong tỉ lệ thức chứa các số $2$; $3$ và $5$. Từ đó ta có cách dựng sau:

*Cách dựng:*

- Dựng $2$ tia $Ax, Ay$ sao cho $\widehat{xAy}$ khác góc bẹt. Không mất tính tổng quát, giả sử $\widehat{xAy}$ nhọn.
- Trên tia $Ax$ dựng $AB = 5$; $AC = 3$ (đơn vị độ dài tùy ý).
- Trên tia $Ay$ dựng đoạn thẳng $AM = 2$.
- Qua $B$ dựng $BN$ song song với $CM$, cắt $Ay$ tại $N$. Ta có $x = AN = \dfrac{10}{3}$ chính là độ dài cần dựng.

*Chứng minh.* Theo cách dựng trên ta có $BN \parallel CM$, $AB = 5$, $AC = 3$, $AM = 2$. Áp dụng định lí Thales ta có:

$$\frac{AM}{AN} = \frac{AC}{AB} \Leftrightarrow AN = \frac{AB \cdot AM}{AC} \Leftrightarrow x = \frac{5 \cdot 2}{3} = \frac{10}{3}.$$

*Biện luận.* (Dành cho bạn đọc).

Như vậy phương pháp đại số được chúng ta vận dụng vào giải các bài toán hình học một cách khá hiệu quả. Trong khuôn khổ bài viết có hạn nên chúng tôi chỉ giới thiệu một số dạng như đã trình bày ở trên. Hy vọng các bạn sẽ vận dụng phương pháp này thật hiệu quả khi giải các bài toán hình học, đồng thời phát hiện ra các dạng toán khác nữa mà chúng tôi chưa đề cập đến. Chúc các bạn thành công!
