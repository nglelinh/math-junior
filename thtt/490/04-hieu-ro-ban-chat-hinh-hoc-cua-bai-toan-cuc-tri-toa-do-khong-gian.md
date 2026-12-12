---
layout: thtt_article
title: "Hiểu rõ bản chất hình học của bài toán cực trị tọa độ không gian để giải nhanh bài toán trắc nghiệm"
slug: 04-hieu-ro-ban-chat-hinh-hoc-cua-bai-toan-cuc-tri-toa-do-khong-gian
section: "Chuẩn bị cho kỳ thi THPT Quốc gia"
author: "Võ Trọng Trí (GV THPT Anh Sơn 1, Nghệ An)"
issue: 490
month: "04"
year: 2018
magazine_pages: "12–17, 33"
pages: "12–17, 33"
lang: vi
permalink: /thtt/490/04-hieu-ro-ban-chat-hinh-hoc-cua-bai-toan-cuc-tri-toa-do-khong-gian/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/490/photos/header-thptqg.webp' | relative_url }}" alt="Chuẩn bị cho kỳ thi THPT Quốc gia">
</figure>

Để giải nhanh bài toán cực trị trong hình học tọa độ không gian, chúng ta cần tìm được vị trí đặc biệt của nghiệm hình để cực trị (số đo góc, khoảng cách, độ dài) xảy ra. Khi biết vị trí đặc biệt đó, việc tính toán chỉ còn vài dòng đơn giản. Sau đây là các bài toán cực trị thường gặp, bản chất hình học và công thức giải nhanh.

## Bài toán 1

*Viết phương trình mặt phẳng đi qua một đường thẳng $d$ và cách một điểm $M \notin d$ một khoảng lớn nhất.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/490/figures/hinh-04-01.svg' | relative_url }}" alt="Hình minh họa Bài toán 1">
</figure>

**Gợi ý.** Gọi hình chiếu vuông góc của $M$ trên mặt phẳng và $d$ lần lượt là $H, K$. Khoảng cách từ $M$ đến mặt phẳng là $MH \le MK$. Vậy $MH$ lớn nhất khi và chỉ khi $H \equiv K$, hay mặt phẳng thỏa mãn chứa $d$ và vuông góc với mặt phẳng chứa $M$ và $d$. Vectơ pháp tuyến (VTPT):
$$\vec{n} = \bigl[[\vec{u}_d; \overrightarrow{AM}], \vec{u}_d\bigr],$$
trong đó $A \in d$, $\vec{u}_d$ là VTCP của $d$.

**Thí dụ 1.** Viết phương trình mặt phẳng chứa đường thẳng $d: \dfrac{x - 1}{2} = \dfrac{y}{1} = \dfrac{z + 2}{-1}$ và cách điểm $M(2; 1; 1)$ một khoảng lớn nhất.

*Gợi ý.* $\vec{u}_d = (2; 1; -1)$, $A(1; 0; -2) \in d \Rightarrow \overrightarrow{AM} = (1; 1; 3)$. Vậy $\vec{n} = \bigl[[\vec{u}_d; \overrightarrow{AM}], \vec{u}_d\bigr] = (6; 6; 18)$. Phương trình mặt phẳng: $(x - 1) + y + 3(z + 2) = 0 \Leftrightarrow x + y + 3z + 5 = 0$.

**Thí dụ 2.** Viết phương trình mặt phẳng đi qua $A(1; -2; 1)$, song song với đường thẳng $d: \dfrac{x}{2} = \dfrac{y - 1}{2} = \dfrac{z}{1}$ và cách gốc tọa độ một khoảng lớn nhất.

*Gợi ý.* $\vec{n} = \bigl[[\vec{u}_d; \overrightarrow{OA}], \vec{u}_d\bigr]$. PT mặt phẳng: $11x - 16y + 10z - 53 = 0$.

**Thí dụ 3.** Viết PT mặt phẳng $(P)$ đi qua $O$, vuông góc với $(Q): 2x - y + z - 1 = 0$ và cách điểm $M\left(\dfrac{1}{2}; 0; 2\right)$ một khoảng lớn nhất.

*Gợi ý.* Mặt phẳng cần tìm chứa đường thẳng cố định qua $O$ và vuông góc với $(Q)$, nên VTPT là $\vec{n} = \bigl[[\vec{n}_Q; \overrightarrow{OM}]; \vec{n}_Q\bigr]$.

**Thí dụ 4.** Tìm $a$ để khoảng cách từ điểm $M(1; 2; -2)$ đến mặt phẳng $(P): (1 - a)x + (2 - 3a)y + az + 1 - a = 0$ lớn nhất.

*Gợi ý.* $(P)$ chứa đường thẳng cố định $d: \begin{cases} x + 2y + 1 = 0 \\ -x - 3y + z - 1 = 0 \end{cases}$, có $\vec{u}_d = (2; -1; -1)$ và đi qua $A(-1; 0; 0)$. Khoảng cách lớn nhất khi $\vec{n}_P = \bigl[[\vec{u}_d; \overrightarrow{AM}]; \vec{u}_d\bigr]$, từ đó tìm được $a = 2$.

## Bài toán 2

*Viết phương trình mặt phẳng $(P)$ chứa đường thẳng $d$, tạo với đường thẳng $d'$ ($d'$ không song song với $d$) một góc lớn nhất.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/490/figures/hinh-04-02.svg' | relative_url }}" alt="Hình minh họa Bài toán 2">
</figure>

**Lời giải.** Lấy $K \in d$, vẽ đường thẳng $Kt \parallel d'$. Lấy $M \in Kt$ ($M \ne K$) và gọi $H, I$ lần lượt là hình chiếu vuông góc của $M$ trên $(P)$ và $d$. Khi đó
$$\sin(d'; (P)) = \cos \widehat{KMH} = \frac{MH}{KM} \le \frac{MI}{KM}.$$
Góc lớn nhất khi $H \equiv I$, hay $(P)$ chứa $d$ và vuông góc với mặt phẳng chứa $d$, song song với $d'$. VTPT của $(P)$ là $\vec{n} = \bigl[[\vec{u}_d; \vec{u}_{d'}]; \vec{u}_d\bigr]$.

**Thí dụ 5.** Viết phương trình mặt phẳng $(P)$ chứa $d: \dfrac{x - 1}{2} = \dfrac{y + 1}{1} = \dfrac{z - 2}{2}$ và tạo với $d': \dfrac{x + 1}{1} = \dfrac{y}{2} = \dfrac{z - 1}{1}$ một góc lớn nhất.

*Gợi ý.* $\vec{n} = \bigl[[\vec{u}_d; \vec{u}_{d'}]; \vec{u}_d\bigr] = (-3; 12; -3)$. $(P)$ qua $A(1; -1; 2)$ nên có phương trình $x - 4y + z - 7 = 0$.

**Thí dụ 6.** Viết PT mặt phẳng đi qua $O$, vuông góc với $(P): 2x + y - z - 1 = 0$ và tạo với trục $Oy$ một góc lớn nhất.

*Gợi ý.* $\vec{n} = \bigl[[\vec{n}_P; \vec{j}]; \vec{n}_P\bigr] = (-2; 5; 1)$ ($\vec{j}$ là VTCP đơn vị của $Oy$). Phương trình: $2x - 5y - z = 0$.

**Thí dụ 7.** Viết PT mặt phẳng đi qua $O$, song song với $d: \dfrac{x - 1}{2} = \dfrac{y}{1} = \dfrac{z - 2}{3}$ và tạo với $(P): x + 2y - z + 1 = 0$ một góc nhỏ nhất.

*Gợi ý.* Tương đương tạo với đường thẳng vuông góc $(P)$ một góc lớn nhất. $\vec{n} = \bigl[[\vec{u}_d; \vec{n}_P]; \vec{u}_d\bigr] = (12; 27; -17)$, phương trình: $12x + 27y - 17z = 0$.

**Thí dụ 8.** Viết PT mặt phẳng đi qua $A(1; 2; -1), B(2; 1; 3)$ và tạo với trục $Ox$ một góc lớn nhất.

*Gợi ý.* $\vec{n} = \bigl[[\overrightarrow{AB}; \vec{i}]; \overrightarrow{AB}\bigr] = (17; 1; -4)$.

## Bài toán 3

*Viết phương trình đường thẳng $d$ đi qua điểm $A$ cho trước, nằm trong mặt phẳng $(P)$ cho trước và cách điểm $M$ một khoảng nhỏ nhất ($AM$ không vuông góc với $(P)$).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/490/figures/hinh-04-03.svg' | relative_url }}" alt="Hình minh họa Bài toán 3">
</figure>

**Gợi ý.** Gọi $H, K$ lần lượt là hình chiếu vuông góc của $M$ trên $(P)$ và $d$. Ta có $d(M; d) = MK \ge MH$. Khoảng cách nhỏ nhất khi $K \equiv H$, hay $d$ đi qua $A$ và $H$. VTCP của $d$ là $\vec{u}_d = \bigl[[\vec{n}_{(P)}; \overrightarrow{AM}]; \vec{n}_{(P)}\bigr]$.

**Thí dụ 9.** Viết PT đường thẳng $d$ qua $O$, nằm trong $(P): 2x - y + z = 0$ và cách $M(1; 2; 1)$ một khoảng nhỏ nhất.

*Gợi ý.* $\vec{u}_d = \bigl[[\vec{n}_{(P)}; \overrightarrow{OM}]; \vec{n}_{(P)}\bigr] = (4; 13; 5)$. PT: $\dfrac{x}{4} = \dfrac{y}{13} = \dfrac{z}{5}$.

**Thí dụ 10.** Viết PT đường thẳng $d$ qua $A(1; 1; 2)$, vuông góc với $a: \dfrac{x + 1}{2} = \dfrac{y}{2} = \dfrac{z - 3}{4}$ và cách $O$ một khoảng nhỏ nhất.

*Gợi ý.* $d$ nằm trong mặt phẳng qua $A$ vuông góc với $a$, nên $\vec{u}_d = \bigl[[\vec{u}_a; \overrightarrow{OA}]; \vec{u}_a\bigr]$.

**Thí dụ 11.** Viết PT đường thẳng $d$ qua $O$, song song với $(P): 2x - y - z + 1 = 0$ và cách $M(1; -1; 2)$ một khoảng nhỏ nhất.

*Gợi ý.* $\vec{u}_d = \bigl[[\vec{n}_P; \overrightarrow{OM}]; \vec{n}_P\bigr]$.

**Thí dụ 12.** Tìm cặp số nguyên dương $(a, b)$ nhỏ nhất để khoảng cách từ $O$ đến đường thẳng $(d): \begin{cases} x = 1 + a + at \\ y = 2 + b + bt \\ z = 1 + 2a - b + (2a - b)t \end{cases}$ ($a \ne 0$) là nhỏ nhất.

*Gợi ý.* $d$ đi qua điểm cố định $A(1; 2; 1)$ và $\vec{u}_d = (a; b; 2a - b) \perp \vec{n}(2; -1; -1)$. Vậy $\vec{u}_d = \bigl[[\vec{n}; \overrightarrow{OA}]; \vec{n}\bigr] = (-8; -11; -5)$, suy ra $\dfrac{a}{8} = \dfrac{b}{11} = \dfrac{2a - b}{5} \Rightarrow a = 8, b = 11$.

## Bài toán 4

*Viết phương trình đường thẳng $d$ đi qua điểm $A$ cho trước, nằm trong mặt phẳng $(P)$ và cách điểm $M$ ($M \ne A$, $MA$ không vuông góc với $(P)$) một khoảng lớn nhất.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/490/figures/hinh-04-04.svg' | relative_url }}" alt="Hình minh họa Bài toán 4">
</figure>

**Gợi ý.** Gọi $H, K$ là hình chiếu vuông góc của $M$ trên $(P)$ và $d$. Ta có $d(M; d) = MK \le MA$; lớn nhất khi $K \equiv A$, hay $d \subset (P)$ qua $A$ và $d \perp AM$. VTCP: $\vec{u}_d = [\vec{n}_P; \overrightarrow{AM}]$.

**Thí dụ 13.** Viết PT đường thẳng $d$ qua $A(1; 1; -1)$, nằm trong $(P): 2x - y - z = 0$ và cách $M(0; 2; 1)$ một khoảng lớn nhất.

*Lời giải.* $\vec{u} = [\overrightarrow{AM}; \vec{n}_P] = (1; 3; -1)$. PT: $\dfrac{x - 1}{1} = \dfrac{y - 1}{3} = \dfrac{z + 1}{-1}$.

**Thí dụ 14.** Viết PT đường thẳng $d$ qua $O$, vuông góc với $d_1: \dfrac{x - 1}{2} = \dfrac{y}{-1} = \dfrac{z}{-2}$ và cách $M(2; 1; 1)$ một khoảng lớn nhất.

*Gợi ý.* $\vec{u} = [\vec{u}_{d_1}; \overrightarrow{OM}]$.

**Thí dụ 15.** Viết PT đường thẳng $d$ qua $A(1; 0; 2)$, song song với $(P): 2x - y + z - 1 = 0$ và cách $O$ một khoảng lớn nhất.

*Gợi ý.* $\vec{u} = [\overrightarrow{OA}; \vec{n}_P]$.

**Thí dụ 16.** Tìm $a$ để đường thẳng $d: \begin{cases} x = 1 - 2a + at \\ y = -2 + 2a + (1 - a)t \\ z = 1 + t \end{cases}$ cách điểm $M\left(\dfrac{1}{2}; 1; 4\right)$ một khoảng lớn nhất.

*Gợi ý.* $d$ qua điểm cố định $A(1; 0; 3)$ (ứng với $t = 2$) và vuông góc với $\vec{u}_1 = (1; 1; -1)$. Vậy $\vec{u}_d = [\vec{u}_1; \overrightarrow{AM}] = \left(2; -\dfrac{1}{2}; \dfrac{3}{2}\right)$, suy ra $\dfrac{a}{2} = \dfrac{1 - a}{-1/2} = \dfrac{1}{3/2} \Leftrightarrow a = \dfrac{4}{3}$.

## Bài toán 5

*Cho mặt phẳng $(P)$, điểm $A \in (P)$ và đường thẳng $d$ cắt $(P)$ (không vuông góc với $(P)$). Viết PT đường thẳng $d'$ đi qua $A$, nằm trong $(P)$ và tạo với $d$ một góc nhỏ nhất.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/490/figures/hinh-04-05.svg' | relative_url }}" alt="Hình minh họa Bài toán 5">
</figure>

**Gợi ý.** Vẽ $At \parallel d$, lấy $M \in At$ ($M \ne A$), gọi $H, I$ là hình chiếu của $M$ trên $(P)$ và $d'$. Ta có $\sin(d; d') = \sin \widehat{MAI} = \dfrac{MI}{AM} \ge \dfrac{MH}{MA}$. Góc nhỏ nhất khi $I \equiv H$, hay $d'$ song song với hình chiếu vuông góc của $d$ trên $(P)$. VTCP: $\vec{u}_{d'} = \bigl[\vec{n}_P; [\vec{n}_P; \vec{u}_d]\bigr]$.

**Thí dụ 17.** Viết PT đường thẳng qua $O$, nằm trong $(P): 2x + y - z = 0$ và tạo với $d: \dfrac{x}{2} = \dfrac{y - 1}{-1} = \dfrac{z + 1}{2}$ một góc nhỏ nhất.

*Gợi ý.* $\vec{u}_a = \bigl[\vec{n}_P; [\vec{n}_P; \vec{u}_d]\bigr] = (-10; 7; -13)$. PT: $\dfrac{x}{-10} = \dfrac{y}{7} = \dfrac{z}{-13}$.

**Thí dụ 18.** Viết PT đường thẳng qua $O$, vuông góc với $d: \dfrac{x - 1}{2} = \dfrac{y - 1}{2} = \dfrac{z + 1}{1}$ và tạo với $(P): x - y + 2z - 1 = 0$ một góc lớn nhất.

*Gợi ý.* $\vec{u} = \bigl[[\vec{u}_d; \vec{n}_P]; \vec{u}_d\bigr]$.

**Thí dụ 19.** Viết PT đường thẳng qua $O$, cắt $d: \dfrac{x}{1} = \dfrac{y - 1}{2} = \dfrac{z}{3}$ và tạo với trục $Oy$ một góc nhỏ nhất.

*Gợi ý.* Đường thẳng nằm trong $\text{mp}(O; d)$, nên $\vec{u} = \bigl[[\vec{n}_{(O;d)}; \vec{j}]; \vec{n}_{(O;d)}\bigr]$.

## Bài toán 6

*Cho mặt phẳng $(P)$, điểm $A \in (P)$ và đường thẳng $d$ cắt $(P)$ tại điểm $M \ne A$. Viết PT đường thẳng $d'$ nằm trong $(P)$, đi qua $A$ và khoảng cách giữa $d$ và $d'$ lớn nhất.*

**Gợi ý.** Gọi $(Q)$ là mặt phẳng chứa $d$ và song song với $d'$. Khi đó $d(d; d') = d((Q); d') = d(A; (Q))$. Theo Bài toán 1, khoảng cách này lớn nhất khi $\vec{n}_{(Q)} = \bigl[\vec{u}_d; [\vec{u}_d; \overrightarrow{AB}]\bigr]$ ($B \in d$). Do $d' \parallel (Q)$ và $d' \subset (P)$ nên VTCP của $d'$ là $\vec{u}_{d'} = [\vec{n}_Q; \vec{n}_P] = \bigl[\vec{n}_P; [\vec{u}_d; [\vec{u}_d; \overrightarrow{AB}]]\bigr]$.

**Thí dụ 20.** Cho $(P): 2x + y + z - 3 = 0$, $A(0; 2; 1)$ và $d': \dfrac{x - 1}{1} = \dfrac{y}{2} = \dfrac{z}{1}$. Viết PT đường thẳng $d$ qua $A$, nằm trong $(P)$ và khoảng cách giữa $d$ và $d'$ lớn nhất.

*Gợi ý.* Lấy $B(1; 0; 0) \in d'$, $\vec{n}_Q = \bigl[\vec{u}_{d'}; [\vec{u}_{d'}; \overrightarrow{AB}]\bigr] = (-10; 4; 2)$, $\vec{u}_d = [\vec{n}_Q; \vec{n}_P] = (2; 14; -18)$. PT đường thẳng $d$: $\dfrac{x}{1} = \dfrac{y - 2}{7} = \dfrac{z - 1}{-9}$.

## Bài toán 7

*Cho mặt phẳng $(P)$ và đường thẳng $d \parallel (P)$. Viết phương trình đường thẳng $d' \subset (P)$ và cách $d$ một khoảng nhỏ nhất.*

**Gợi ý.** Gọi $A \in d$, $A'$ là hình chiếu của $A$ trên $(P)$. Đường thẳng $d'$ đi qua $A'$ và song song với $d$.

**Thí dụ 21.** Cho $(P): 2x - y + z + 1 = 0$. Viết PT đường thẳng $d$ nằm trong $(P)$, song song với $(Q): x - 2y + z + 2 = 0$ và cách gốc tọa độ $O$ một khoảng nhỏ nhất.

*Gợi ý.* $d$ đi qua hình chiếu $O'$ của $O$ trên $(P)$ và có VTCP $\vec{u}_d = [\vec{n}_P; \vec{n}_Q]$.

## Bài toán 8

*Viết phương trình mặt phẳng đi qua điểm $A$ và cách điểm $M$ ($M \ne A$) một khoảng lớn nhất.*

**Gợi ý.** VTPT của mặt phẳng là $\vec{n} = \overrightarrow{AM}$.

**Thí dụ 22.** Viết PT mặt phẳng đi qua $A(1; 0; -2)$ và cách $M(2; 1; 1)$ một khoảng lớn nhất.

*Gợi ý.* $\vec{n} = \overrightarrow{AM} = (1; 1; 3)$ (tác giả in nhầm $(1; 1; -3)$). Phương trình mặt phẳng theo $\overrightarrow{AM} = (1; 1; 3)$ là $(x - 1) + y + 3(z + 2) = 0 \Leftrightarrow x + y + 3z + 5 = 0$.

## Bài toán 9

*Các bài toán khác đòi hỏi trực giác hình học để giải nhanh.*

**Thí dụ 23.** Cho $d: \dfrac{x - 1}{2} = \dfrac{y}{1} = \dfrac{z - 1}{2}$. Viết PT đường thẳng $d' \parallel d$, cách $d$ một khoảng bằng $3$ và cách điểm $K(-3; 4; 3)$ một khoảng lớn nhất, nhỏ nhất.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/490/figures/hinh-04-06.svg' | relative_url }}" alt="Hình minh họa Thí dụ 23">
</figure>

*Gợi ý.* Mặt phẳng $(P)$ qua $K$ vuông góc $d$ cắt $d$ tại $I$, $d'$ tại $M$. Tìm được $I(1; 0; 1)$ và $IK = 6 > 3$. Trong $(P)$, $M$ thuộc đường tròn $(I; 3)$, nên $KM$ nhỏ nhất tại $E$ ($\overrightarrow{IE} = \dfrac{1}{2}\overrightarrow{IK} \Rightarrow E(-1; 2; 2)$) và lớn nhất tại $F$ ($F(3; -2; 0)$). PT $d'$ tương ứng là $\dfrac{x + 1}{2} = \dfrac{y - 2}{1} = \dfrac{z - 2}{2}$ và $\dfrac{x - 3}{2} = \dfrac{y + 2}{1} = \dfrac{z}{2}$.

**Thí dụ 24.** Cho $d: \dfrac{x - 3}{-2} = \dfrac{y - 3}{1} = \dfrac{z - 3}{1}$. Viết PT đường thẳng $d' \parallel d$, cách $d$ một khoảng $\sqrt{3}$ và cách $\Delta: \dfrac{x - 2}{1} = \dfrac{y}{-2} = \dfrac{z - 1}{1}$ một khoảng nhỏ nhất (lớn nhất).

*Lời giải.* $d'$ là đường sinh mặt trụ trục $d$, bán kính $R = \sqrt{3}$. Mặt phẳng $(P)$ chứa $\Delta$, song song $d$ có VTPT $\vec{n}_{(P)} = [\vec{u}_d; \vec{u}_\Delta] = (3; 3; 3) \Rightarrow (P): x + y + z - 3 = 0$. Lấy $I(3; 3; 3) \in d$, hình chiếu của $I$ trên $(P)$ là $H(1; 1; 1)$, $IH = 2\sqrt{3}$. Điểm $M$ trên $IH$ gần $(P)$ nhất thỏa $\overrightarrow{IM} = \dfrac{1}{2}\overrightarrow{IH} \Rightarrow M(2; 2; 2)$. PT $d'$: $\dfrac{x - 2}{-2} = \dfrac{y - 2}{1} = \dfrac{z - 2}{1}$.

**Thí dụ 25.** Cho $d: \begin{cases} x = 2 + t \\ y = 3 + 2t \\ z = 2 + t \end{cases}$. Viết PT mặt phẳng $(P) \parallel d$, cách $d$ một khoảng $R = 2\sqrt{2}$ và cách $M(0; 1; 2)$ một khoảng nhỏ nhất (lớn nhất).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/490/figures/hinh-04-07.svg' | relative_url }}" alt="Hình minh họa Thí dụ 25">
</figure>

*Lời giải.* Gọi $(Q)$ là mặt phẳng qua $M$ vuông góc $d$ tại $I(1; 1; 1)$, ta có $IM = \sqrt{2} < R$. Trong $(Q)$, đường tròn $(I; 2\sqrt{2})$ cắt $IM$ tại $E, F$ ($M$ giữa $I, E$). Khoảng cách nhỏ nhất khi tiếp điểm trùng $E$ ($\overrightarrow{IE} = 2\overrightarrow{IM} \Rightarrow E(-1; 1; 3)$), VTPT $\vec{n} = [\vec{u}_d; \overrightarrow{IM}]$ — chính xác là $\overrightarrow{IM} = (-1; 0; 1)$ nên $(P)$ qua $E$ với VTPT cùng phương $\overrightarrow{IM}$ (tác giả ghi $\vec{n} = (2; -2; 2) \Leftrightarrow x - y + z - 1 = 0$). Khoảng cách lớn nhất khi $(P)$ qua $F$ với cùng VTPT.

**Thí dụ 26.** Cho mặt cầu $(S): (x + 1)^2 + (y - 4)^2 + z^2 = 8$ và $A(3; 0; 0), B(4; 2; 1)$. Gọi $M \in (S)$. Tính giá trị nhỏ nhất của $MA + 2MB$.

*Lời giải.* Với $M(a; b; c) \in (S)$ có $a^2 + b^2 + c^2 + 2a - 8b + 9 = 0$, ta biến đổi:
$$MA = \sqrt{a^2 + b^2 + c^2 - 6a + 9} = 2\sqrt{a^2 + (b - 3)^2 + c^2} = 2MB'$$
với $B'(0; 3; 0)$ nằm trong $(S)$, còn $B$ nằm ngoài $(S)$. Vậy $MA + 2MB = 2(MB' + MB) \ge 2BB' = 6\sqrt{2}$.

## BÀI TẬP

**Câu 1.** Cho $(P): 2x - y + z - 1 = 0$ và $d: \begin{cases} x = 1 + t \\ y = 1 + t \\ z = 1 - t \end{cases}$. Gọi $d' \subset (P)$, $d' \parallel d$ và khoảng cách giữa $d$ và $d'$ nhỏ nhất. Hỏi $d'$ đi qua điểm nào?
A. $M\left(-\dfrac{1}{3}; \dfrac{2}{3}; -\dfrac{1}{3}\right)$ &emsp; B. $M\left(\dfrac{4}{3}; \dfrac{4}{3}; \dfrac{2}{3}\right)$ &emsp; C. $M\left(\dfrac{2}{3}; \dfrac{7}{6}; \dfrac{5}{6}\right)$ &emsp; D. $M\left(\dfrac{2}{3}; -1; -\dfrac{2}{3}\right)$

**Câu 2.** Gọi $(P)$ là mặt phẳng đi qua $A(1; 0; 1), B(2; 1; 3)$ và cách $O$ một khoảng lớn nhất. $(P)$ đi qua điểm nào?
A. $M(0; 2; -1)$ &emsp; B. $M(1; 1; 1)$ &emsp; C. $M(3; 2; 1)$ &emsp; D. $M(-1; 1; 1)$

**Câu 3.** Gọi $d$ là đường thẳng qua $O$, nằm trong $(Oyz)$ và cách $M(1; -2; 1)$ một khoảng nhỏ nhất. Tính góc giữa $d$ và trục tung.
A. $\arccos\dfrac{2}{3}$ &emsp; B. $\arccos\dfrac{1}{\sqrt{5}}$ &emsp; C. $\arccos\dfrac{2}{\sqrt{5}}$ &emsp; D. $\arccos\dfrac{3}{\sqrt{5}}$

**Câu 4.** Gọi $(P)$ là mặt phẳng chứa $d: \begin{cases} x = 2 + t \\ y = 1 - t \\ z = 2t \end{cases}$ và tạo với $Oz$ một góc lớn nhất. $(P)$ đi qua điểm nào?
A. $M(1; 3; 2)$ &emsp; B. $M(2; 1; 0)$ &emsp; C. $M(4; 1; 1)$ &emsp; D. $M(1; 1; 1)$

**Câu 5.** Cho $d: \begin{cases} x = at \\ y = bt \\ z = 1 - (a + 2b)t \end{cases}$ ($t \in \mathbb{R}$). Biết khoảng cách giữa $d$ và $Ox$ lớn nhất. Tính $\dfrac{a}{b}$.
A. $0$ &emsp; B. $-\dfrac{5}{2}$ &emsp; C. $\dfrac{3}{2}$ &emsp; D. $-4$

**Câu 6.** Cho $d: \begin{cases} x = 1 + t \\ y = 2 \\ z = 1 + t \end{cases}$. Gọi $d'$ đi qua $I(1; 2; 1)$, tạo với $d$ góc $30^\circ$ và cách $J(0; 0; -2)$ một khoảng nhỏ nhất. Một VTCP của $d'$ là:
A. $\vec{u} = (-1; 1; 0)$ &emsp; B. $\vec{u} = (1; 1; 0)$ &emsp; C. $\vec{u} = (-1; 0; 1)$ &emsp; D. $\vec{u} = (-1; 1; 2)$

**Câu 7.** Cho $A(0; 0; 3), B(1; 4; 0)$ và mặt cầu $(S): x^2 + y^2 + z^2 - 8y + 2z + 9 = 0$. Gọi $M \in (S)$. Tính giá trị nhỏ nhất của $|MA - 2MB|$.
A. $2\sqrt{2}$ &emsp; B. $3\sqrt{2}$ &emsp; C. $\sqrt{6}$ &emsp; D. $3\sqrt{6}$

**Câu 8.** Gọi $d$ là đường thẳng đi qua $O$, song song $(P): 2x + 3y - z + 1 = 0$ và tạo với $Ox$ góc nhỏ nhất. Hỏi $d$ đi qua điểm nào?
A. $M(5; -3; 1)$ &emsp; B. $M(2; -3; -1)$ &emsp; C. $M(4; 6; 2)$ &emsp; D. $M(5; -6; 1)$

**Câu 9.** Gọi $d$ đi qua $A(1; 2; 0)$, nằm trong $(xOy)$ và cách $B(2; 1; 1)$ một khoảng lớn nhất. Tìm VTCP của $d$.
A. $\vec{u} = (1; 2; 0)$ &emsp; B. $\vec{u} = (1; -1; 0)$ &emsp; C. $\vec{u} = (1; 1; 0)$ &emsp; D. $\vec{u} = (-2; 1; 0)$

**Câu 10.** Gọi $(P)$ đi qua $O$, song song $d: \dfrac{x}{2} = \dfrac{y - 1}{2} = \dfrac{z + 1}{1}$ và cách $A(-1; 2; 3)$ một khoảng lớn nhất. $(P)$ song song đường thẳng nào?
A. $\dfrac{x - 1}{2} = \dfrac{y}{-1} = \dfrac{z}{-2}$ &emsp; B. $\dfrac{x + 3}{3} = \dfrac{y}{12} = \dfrac{z + 1}{-4}$ &emsp; C. $\dfrac{x + 2}{1} = \dfrac{y - 1}{1} = \dfrac{z + 1}{-2}$ &emsp; D. $\dfrac{x + 1}{-2} = \dfrac{y}{-2} = \dfrac{z}{-1}$

**Câu 11.** Gọi $d$ qua $A(1; 2; 4)$, nằm trong $(P): 2x + y - 3 = 0$ và tạo với $Oy$ góc nhỏ nhất. $d$ đi qua điểm nào?
A. $M(-1; 6; 4)$ &emsp; B. $M(-1; -6; 4)$ &emsp; C. $M(-1; 6; -4)$ &emsp; D. $M(1; 2; 6)$

**Câu 12.** Cho $(P): 2x + y + z - 4 = 0$, $A(1; 1; 1)$. Gọi $d$ qua $A$, nằm trong $(P)$ và cách $O$ một khoảng nhỏ nhất. $d$ đi qua điểm nào?
A. $M(-1; 6; 0)$ &emsp; B. $M(-1; 3; 3)$ &emsp; C. $M(0; 3; 1)$ &emsp; D. $M(0; 0; 4)$

**Câu 13.** Gọi $d$ đi qua $A(1; -2; 1)$, vuông góc $Oy$, và tạo với $d_1: \begin{cases} x = 2 - t \\ y = 2t \\ z = 1 + t \end{cases}$ một góc nhỏ nhất. $d$ nhận vectơ nào làm VTCP?
A. $\vec{u} = (1; 0; 2)$ &emsp; B. $\vec{u} = (-1; 2; -1)$ &emsp; C. $\vec{u} = (1; 0; 1)$ &emsp; D. $\vec{u} = (-1; 0; 1)$
