---
layout: thtt_article
title: "Từ một bài toán đơn giản về hình vuông"
slug: "01-tu-mot-bai-toan-don-gian-ve-hinh-vuong"
section: "Dành cho các bạn Trung học cơ sở"
author: "Phạm Thành Luân (TP Hồ Chí Minh)"
issue: 212
month: "2"
year: 1995
magazine_pages: "1–2"
pages: "1–2"
lang: vi
permalink: /thtt/212/01-tu-mot-bai-toan-don-gian-ve-hinh-vuong/
---

Nếu biết cách suy nghĩ thì từ một bài toán đơn giản, chúng ta có thể đặt ra nhiều bài toán khá phong phú. Xin lấy thí dụ từ bài toán khá đơn giản sau đây.

### Bài toán 1

Cho hình vuông $ABCD$. Lấy một điểm $M$ bất kì trong hình vuông đó. Đường thẳng $d_1$ qua $M$ cắt $AB$ tại $E$, cắt $CD$ tại $G$, đường thẳng $d_2$ qua $M$ vuông góc với $d_1$ cắt $BC$ tại $F$, cắt $AD$ tại $H$. Chứng minh rằng $EG = FH$.

Bài toán có nhiều cách giải. Sau đây là ý chính của 2 cách:

- **Cách 1:** Hạ $ES \perp CD$ và $FT \perp AD$. Ta có $\triangle ESG = \triangle FTH$ (c.g.c) *(hình 1)*.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/212/figures/fig-01-hinh-vuong-h1.svg' | relative_url }}" alt="Hình 1 — Hạ ES vuông góc CD và FT vuông góc AD">
  <figcaption>Hình 1</figcaption>
</figure>

- **Cách 2:** Dựng $CC_1 \parallel HF$ ($C_1$ trên $AD$) và $DD_1 \parallel EG$ ($D_1$ trên $AB$). Ta có $\triangle AD_1D = \triangle DC_1C$ *(hình 2)*.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/212/figures/fig-02-hinh-vuong-h2.svg' | relative_url }}" alt="Hình 2 — Dựng CC1 song song HF và DD1 song song EG">
  <figcaption>Hình 2</figcaption>
</figure>

---

### Xét bài toán với một số vị trí đặc biệt của điểm $M$

#### 1) Khi $M \equiv O$ (tâm hình vuông), ta có:

**Bài toán 2.** Cho hình vuông $ABCD$. Hai đường thẳng $d_1$ và $d_2$ qua tâm $O$ của hình vuông và vuông góc với nhau, cắt các cạnh hình vuông tại các điểm tương ứng $E, G, F, H$ *(hình 3)*. Chứng minh rằng:

a) $S(AEOH) = S(EBFO) = S(FCGO) = S(OGDH) = \dfrac{1}{4} S(ABCD)$.

b) $EFGH$ là hình vuông.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/212/figures/fig-03-hinh-vuong-h3.svg' | relative_url }}" alt="Hình 3 — Hai đường thẳng vuông góc qua tâm O của hình vuông">
  <figcaption>Hình 3</figcaption>
</figure>

#### 2) Nếu $M \equiv I$, trung điểm của $BC$, và đường thẳng $d_2$ qua $A$ thì $F \equiv I$ và $H \equiv A$. Ta đặt được bài toán 3:

**Bài toán 3.** Dựng hình vuông $ABCD$ biết đỉnh $A$ và trung điểm $M$ của $BC$.

*Gợi ý giải:* Qua $M$ dựng $d_1 \perp AM$. Trên $d_1$ dựng $ME = MG = \dfrac{AM}{2}$. Hạ $MB \perp AE$ *(hình 4)*.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/212/figures/fig-04-hinh-vuong-h4.svg' | relative_url }}" alt="Hình 4 — Dựng hình vuông biết đỉnh A và trung điểm M của BC">
  <figcaption>Hình 4</figcaption>
</figure>

#### 3) Nếu $M$ là một điểm bất kì $J$ trên cạnh $BC$ và đường thẳng $d_2$ qua $A$ thì $F \equiv J$ và $H \equiv A \equiv E$. Ta đặt được các bài toán 4 và 5:

**Bài toán 4.** Cho hình vuông $ABCD$ và điểm $M$ bất kì thuộc cạnh $BC$ (khác $B$ và $C$). Gọi $N$ là giao của hai đường thẳng $AM$ và $CD$. Chứng minh rằng:

$$\frac{1}{AB^2} = \frac{1}{AM^2} + \frac{1}{AN^2}.$$

*Gợi ý giải:* Qua $A$ dựng $d_1 \perp AN$, cắt $CD$ tại $G$. Áp dụng hệ thức trong tam giác vuông $AGN$ *(hình 6)*.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/212/figures/fig-06-hinh-vuong-h6.svg' | relative_url }}" alt="Hình 6 — Hệ thức nghịch đảo bình phương trong hình vuông">
  <figcaption>Hình 6</figcaption>
</figure>

**Bài toán 5.** Cho hình vuông $ABCD$ có cạnh bằng $a$. Qua $A$ dựng hai tia $Ax, Ay$ sao cho $\widehat{xAy} = 45^\circ$, hai tia $Ax$ và $Ay$ cắt $BC$ và $CD$ lần lượt tại $N$ và $E$.

a) Chứng minh rằng tam giác $ANE$ có độ dài đường cao xuất phát từ $A$ không đổi.

b) Xác định vị trí của $N$ và $E$ để $S(ANE)$ là cực tiểu.

*Gợi ý giải:* Coi $Ax$ là $d_2$, dựng $d_1 \perp Ax$, cắt $CD$ tại $P$. Suy ra $AP = AN$ và $\triangle APE = \triangle ANE$ *(hình 5)*.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/212/figures/fig-05-hinh-vuong-h5.svg' | relative_url }}" alt="Hình 5 — Góc 45 độ tại đỉnh A của hình vuông">
  <figcaption>Hình 5</figcaption>
</figure>

### Một số bài toán tương tự đặt ra từ bài toán 1

**Bài toán 6.** Dựng hình vuông $ABCD$ biết 4 điểm nằm trên 4 cạnh của hình vuông.

*Gợi ý giải:* Qua $I$ dựng $Ix \perp LJ$, trên $Ix$ lấy đoạn $IK' = LJ$. Qua $J$ dựng $JC \perp KK'$ *(hình 7)*.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/212/figures/fig-07-hinh-vuong-h7.svg' | relative_url }}" alt="Hình 7 — Dựng hình vuông biết 4 điểm I, J, K, L trên 4 cạnh">
  <figcaption>Hình 7</figcaption>
</figure>

**Bài toán 7.** Dựng hình vuông $ABCD$ biết đỉnh $A$ và hai điểm $M, N$ trên $BC$ và $CD$.

**Bài toán 8.** Cho hình vuông $ABCD$, trên cạnh $BA$ và $CB$ đặt $BP = BQ$. Hạ $BH \perp CP$. Chứng minh rằng $DH \perp HQ$.

*Gợi ý giải:* Kéo dài $BH$ cắt $AD$ tại $I$, suy ra được $IB = CP$, từ đó có $AI = BQ$ và $IQCD$ là hình chữ nhật. Năm đỉnh $I, H, Q, C, D$ cùng nằm trên một đường tròn *(hình 8)*.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/212/figures/fig-08-hinh-vuong-h8.svg' | relative_url }}" alt="Hình 8 — Chứng minh DH vuông góc HQ">
  <figcaption>Hình 8</figcaption>
</figure>

**Bài toán 9.** Cho hình vuông $ABCD$. Lấy $M$ bất kì trên $CD$. Đường tròn đường kính $AM$ và đường tròn đường kính $CD$ cắt nhau ở điểm thứ hai $N$. $DN$ kéo dài cắt $BC$ tại $P$. Chứng minh rằng $PM \perp AC$.

*Gợi ý giải:* Gọi $Q$ là giao điểm của $AB$ và đường tròn đường kính $AM$. Suy ra được $Q, N, C$ thẳng hàng, từ đó chứng minh được $QB = PC = MC$ *(hình 9)*.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/212/figures/fig-09-hinh-vuong-h9.svg' | relative_url }}" alt="Hình 9 — Chứng minh PM vuông góc AC">
  <figcaption>Hình 9</figcaption>
</figure>

**Bài toán 10.** Cho hình vuông $ABCD$. $I$ là một điểm bất kì thuộc $BC$. Hạ $BM \perp AI$. $BM$ cắt $CD$ tại $G$. Dựng $CC_1 \parallel AI$ ($C_1$ trên $AD$), $DD_1 \parallel BG$ ($D_1$ trên $AB$). Xác định vị trí của $I$ để $MNPQ$ là hình vuông *(với $M, N, P, Q$ là các giao điểm của hai cặp đường thẳng song song vừa dựng)*.

**Bài toán 11.** Cho $ABCD$ là hình vuông cạnh $a$, tia $Ax$ bất kì nằm trong góc vuông $BAD$. Đường phân giác của góc $BAx$ cắt $BC$ tại $M$, đường phân giác của góc $DAx$ cắt $CD$ tại $N$. Gọi $E$ là giao điểm của $Ax$ và $MN$. Tìm quỹ tích của điểm $E$.

**Bài toán 12.** Cho hình vuông $ABCD$ có cạnh bằng $a$. Trên $AB, AD$ lấy hai điểm $M, N$ sao cho tam giác $AMN$ có chu vi bằng $2a$. Chứng minh rằng $\widehat{MCN} = 45^\circ$.

**Bài toán 13.** Cho $M, N$ là trung điểm của các cạnh $AB$ và $BC$ của hình vuông $ABCD$. $ND$ và $CM$ cắt nhau ở $P$. Chứng minh rằng $PA = AB$.

Đề nghị bạn đọc tìm lời giải của các bài toán trên, liên hệ với bài toán 1.
