---
layout: thtt_article
title: "Hướng dẫn giải đề thi vào lớp 10 Trường THPT chuyên Bắc Ninh, năm học 2022–2023"
slug: "02-huong-dan-giai-de-thi-lop-10-chuyen-bac-ninh-2022-2023"
section: "Hướng dẫn giải đề thi"
author: "Nguyễn Văn Xá (GV THPT Yên Phong số 2, Bắc Ninh) giới thiệu"
issue: 544
month: 10
year: 2022
magazine_pages: "7–10"
pages: "7–10"
lang: vi
permalink: /thtt/544/02-huong-dan-giai-de-thi-lop-10-chuyen-bac-ninh-2022-2023/
---

## Câu 1

1. *Trong mặt phẳng $Oxy$, cho hai điểm $A(2; -3),\ B(7; 7)$. Tìm điểm $M$ trên trục $Ox$ để ba điểm $M, A, B$ thẳng hàng.*
2. *Cho $a$ là nghiệm của phương trình $6x^2 + \sqrt{3}x - \sqrt{3} = 0$. Tính giá trị của biểu thức $T = 12a^4 - a^2 + 2a$.*

**Lời giải.**

1. Tìm được $M\left(\dfrac{7}{2}; 0\right)$.
2. Ta có $6a^2 = \sqrt{3} - \sqrt{3}a \Rightarrow 36a^4 = 3(1 - a)^2 \Rightarrow 12a^4 = 1 - 2a + a^2 \Rightarrow T = 12a^4 - a^2 + 2a = 1$.

## Câu 2

1. *Giải phương trình*
$$\left(\sqrt{x + 5} - \sqrt{x - 2}\right)\left(1 + \sqrt{x^2 + 3x - 10}\right) = 7.$$
2. *Giải hệ phương trình*
$$\begin{cases} x + y + z = 6 \\ xy + yz + zx = 11 \\ xyz = 6. \end{cases}$$

**Lời giải.**

1. Điều kiện: $x \ge 2$. Với $x \ge 2$ thì:
$$\left(\sqrt{x + 5} - \sqrt{x - 2}\right)\left(1 + \sqrt{x^2 + 3x - 10}\right) = 7 \Leftrightarrow 1 + \sqrt{x^2 + 3x - 10} = \sqrt{x + 5} + \sqrt{x - 2}$$
$$\Leftrightarrow \left(\sqrt{x + 5} - 1\right)\left(\sqrt{x - 2} - 1\right) = 0 \Leftrightarrow \left[\begin{aligned} &\sqrt{x + 5} = 1 \\ &\sqrt{x - 2} = 1 \end{aligned}\right. \Leftrightarrow \left[\begin{aligned} &x = -4 \\ &x = 3. \end{aligned}\right.$$
Đối chiếu với điều kiện $x \ge 2$ suy ra phương trình đã cho có nghiệm duy nhất $x = 3$.

2. Ta có:
$$\begin{cases} x + y = 6 - z \\ xy = 11 - z(6 - z) \\ z(11 - z(6 - z)) = 6 \end{cases} \Leftrightarrow \begin{cases} x + y = 6 - z \\ xy = 11 - z(6 - z) \\ (z - 1)(z - 2)(z - 3) = 0. \end{cases}$$
Giải từng trường hợp $z \in \{1, 2, 3\}$ ta thu được:
$$(x; y; z) \in \{(1; 2; 3); (1; 3; 2); (2; 1; 3); (2; 3; 1); (3; 1; 2); (3; 2; 1)\}.$$

## Câu 3

1. *Tìm tất cả các nghiệm $(x; y; z)$ của phương trình $x(x^2 + x + 1) = z^y - 1$ thỏa mãn $x, y$ là các số nguyên và $z$ là số nguyên tố.*
2. *Tìm các số thực $x$ sao cho $x + \sqrt{2022}$ và $\dfrac{3}{x} - \sqrt{2022}$ đều là số nguyên.*

**Lời giải.**

1. Biến đổi:
$$x(x^2 + x + 1) = z^y - 1 \Leftrightarrow (1 + x)(1 + x^2) = z^y \quad (1).$$
Từ đây suy ra $x, y$ là các số tự nhiên và $\begin{cases} 1 + x = z^k \\ 1 + x^2 = z^m \end{cases}$ $(2)$ với $k, m \in \mathbb{N},\ k + m = y$.
   - Nếu $k = 0$ hoặc $m = 0$ thì $x = 0$, dẫn tới $y = 0$. Suy ra $(x; y; z) = (0; 0; p)$ với $p$ là số nguyên tố bất kì.
   - Với $k \ge 1$ và $m \ge 1$, ta có $(z^k - 1)^2 + 1 = z^m \Leftrightarrow z^{2k} - 2z^k - z^m = -2$ $(3)$. Vì $z^{2k} - 2z^k - z^m \vdots z$ nên $-2 \vdots z \Rightarrow z = 2$.
   Lúc này $(3)$ trở thành $2^{2k} - 2^{k + 1} = 2^m - 2$ $(4)$. Ta có $2^{2k} - 2^{k + 1} \vdots 4$. Nếu $m \ge 2$ thì $2^m - 2$ chia $4$ dư $2$. Nếu $m = 1$ thì $2^m - 2 \vdots 4$. Do đó $m = 1$, tính được $x = 1, y = 2$, suy ra $(x; y; z) = (1; 2; 2)$.

   Vậy nghiệm là $(1; 2; 2)$ và $(0; 0; p)$ với $p$ nguyên tố bất kì.

2. Điều kiện $x \ne 0$. Đặt $a = x + \sqrt{2022}$ và $b = \dfrac{3}{x} - \sqrt{2022}$ ($a, b \in \mathbb{Z}$). Ta có:
$$b = \frac{3}{a - \sqrt{2022} } - \sqrt{2022} \Leftrightarrow ab - 2025 = (b - a)\sqrt{2022}.$$
Nếu $b - a \ne 0$ thì $\sqrt{2022} = \dfrac{ab - 2025}{b - a} \in \mathbb{Q}$ (vô lí). Do đó $b - a = 0$ và $ab = 2025$, suy ra $a = b = 45$ hoặc $a = b = -45$. Tìm được $x = \pm 45 - \sqrt{2022}$.

## Câu 4

1. *Cho đường tròn $(O)$ đường kính $AB$. Lấy điểm $C$ thuộc đoạn $AO$ ($C$ khác $A, O$). Vẽ đường tròn $(I)$ đường kính $BC$. Vẽ tiếp tuyến $AD$ và cát tuyến $AEF$ với đường tròn $(I)$ ($E$ nằm giữa $A$ và $F$) sao cho tia $AO$ nằm giữa hai tia $AD$ và $AE$. Đường thẳng vuông góc với $AB$ vẽ từ $C$ cắt đường tròn $(O)$ tại hai điểm, gọi một trong hai giao điểm đó là $N$ sao cho $N$ và $D$ thuộc hai nửa mặt phẳng đối nhau bờ $AB$. Gọi $S$ là giao điểm của hai đường thẳng $DI$ và $NB$. Gọi $R$ là giao điểm của hai đường thẳng $DN$ và $AS$. Gọi $J$ là trung điểm của $SD$.*
   - a) *Chứng minh rằng $AND$ là tam giác cân.*
   - b) *Gọi $L, T$ lần lượt là tâm đường tròn ngoại tiếp các tam giác $SBC$ và $SEF$. Chứng minh rằng ba điểm $J, L, T$ thẳng hàng.*
2. *Cho hình vuông $ABCD$ có diện tích $S$. Tứ giác $MNPQ$ có bốn đỉnh $M, N, P, Q$ lần lượt thuộc các cạnh $AB, BC, CD, DA$ của hình vuông đã cho và không trùng với đỉnh của hình vuông. Chứng minh rằng*
$$S \le AC \cdot \frac{MN + NP + PQ + QM}{4}.$$

**Lời giải.**

1. <figure class="thtt-fig">
  <img src="{{ '/public/thtt/544/figures/fig-02-1.svg' | relative_url }}" alt="Hình vẽ giải Câu 4.1 đề thi chuyên Bắc Ninh">
</figure>
   - a) Ta có $AD^2 = AB \cdot AC = AN^2 \Rightarrow AD = AN \Rightarrow \triangle AND$ cân tại $A$.
   - b) Hai tam giác vuông $DAS, NAS$ có cạnh huyền $AS$ chung và $AD = AN$ nên $\triangle DAS = \triangle NAS \Rightarrow \widehat{DAS} = \widehat{NAS}$, hay $AS$ là phân giác của $\widehat{DAN}$, tức là $AS \perp ND$.
   Tam giác $ADS$ vuông tại $D$ có $DR \perp AS$ tại $R$ nên $AD^2 = AR \cdot AS$. Do đó:
$$AR \cdot AS = AB \cdot AC \Rightarrow \frac{AC}{AS} = \frac{AR}{AB}.$$
   Hai tam giác $ACR, ASB$ có $\widehat{CAR}$ chung và $\dfrac{AC}{AS} = \dfrac{AR}{AB}$ nên $\triangle ACR \sim \triangle ASB \Rightarrow \widehat{ACR} = \widehat{ASB}$, suy ra $CBSR$ nội tiếp. Tương tự $RSEF$ nội tiếp.
   Vì $RS$ là dây chung của các đường tròn ngoại tiếp hai tứ giác $CBSR, RSEF$ nên $LT$ là đường trung trực của $RS$. Mặt khác $J$ là trung điểm cạnh huyền $SD$ của tam giác vuông $DRS$ nên $JR = JS$, hay $J$ thuộc đường trung trực của $RS$. Vậy ba điểm $J, L, T$ thẳng hàng.

2. <figure class="thtt-fig">
  <img src="{{ '/public/thtt/544/figures/fig-02-2.svg' | relative_url }}" alt="Hình vẽ giải Câu 4.2 đề thi chuyên Bắc Ninh">
</figure>
   Gọi $I, K, L$ lần lượt là trung điểm của $MQ, MP, NP$. Ta có $MN = 2KL,\ NP = 2LC,\ PQ = 2IK,\ QM = 2AI$. Dẫn tới:
$$MN + NP + PQ + QM = 2(KL + CL + IK + AI) \ge 2AC.$$
   Diện tích hình vuông $ABCD$ là $S = \dfrac{1}{2}AC^2$. Vậy
$$S \le AC \cdot \frac{MN + NP + PQ + QM}{4}.$$
   Dấu "$=$" xảy ra khi $I, K, L$ thuộc $AC$.

## Câu 5

1. *Cho các số thực không âm $x, y, z$ thỏa mãn $x^3 + y^3 + z^3 = 3$. Tìm giá trị nhỏ nhất của biểu thức*
$$P = \frac{x^3}{3y + 1} + \frac{y^3}{3z + 1} + \frac{z^3}{3x + 1}.$$
2. *Có $10$ bạn học sinh tham gia thi đấu bóng bàn. Hai bạn bất kì đều phải đấu với nhau một trận, bạn nào cũng phải gặp đủ $9$ đấu thủ của mình và không có trận đấu nào hòa. Chứng minh rằng có thể sắp xếp $10$ bạn này thành một hàng dọc sao cho bạn đứng trước thắng bạn đứng kề sau.*

**Lời giải.**

1. Áp dụng bất đẳng thức Cauchy, ta có $x^3 + 2 = x^3 + 1 + 1 \ge 3x$, nên $\dfrac{z^3}{3x + 1} \ge \dfrac{z^3}{x^3 + 3}$. Tương tự suy ra:
$$P \ge \frac{x^3}{y^3 + 3} + \frac{y^3}{z^3 + 3} + \frac{z^3}{x^3 + 3} \quad (1).$$
Tiếp tục áp dụng bất đẳng thức Cauchy:
$$\frac{x^3}{y^3 + 3} + \frac{x^3(y^3 + 3)}{16} \ge \frac{x^3}{2}$$
và hai bất đẳng thức tương tự, cộng vế theo vế thu được:
$$\frac{x^3}{y^3 + 3} + \frac{y^3}{z^3 + 3} + \frac{z^3}{x^3 + 3} \ge \frac{15}{16} - \frac{1}{16}(x^3y^3 + y^3z^3 + z^3x^3).$$
Mặt khác $x^3y^3 + y^3z^3 + z^3x^3 \le \dfrac{(x^3 + y^3 + z^3)^2}{3} = 3$, suy ra $P \ge \dfrac{15}{16} - \dfrac{3}{16} = \dfrac{3}{4}$. Vậy $\min P = \dfrac{3}{4}$, đạt được khi $x = y = z = 1$.

2. Xét tất cả các cách sắp xếp một số bạn thành một hàng dọc sao cho bạn đứng trước thắng bạn đứng kề sau. Số cách sắp xếp là hữu hạn nên tồn tại cách sắp xếp có nhiều bạn nhất $A_1, A_2, \ldots, A_k$ $(1)$ với $k \in \{2; 3; \ldots; 10\}$.
Giả sử $k < 10$. Khi đó tồn tại bạn $B$ không thuộc vào hàng trên.
   - Nếu $B$ thắng $A_1$ thì $B, A_1, A_2, \ldots, A_k$ có $k + 1$ bạn thỏa mãn, mâu thuẫn $(1)$. Vậy $B$ thua $A_1$.
   - Nếu $B$ thắng $A_2$ thì $A_1, B, A_2, \ldots, A_k$ có $k + 1$ bạn thỏa mãn, mâu thuẫn $(1)$. Vậy $B$ thua $A_2$.
   - Lập luận tương tự, $B$ thua $A_3, \ldots, A_k$. Khi đó $A_1, A_2, \ldots, A_k, B$ có $k + 1$ bạn thỏa mãn, mâu thuẫn $(1)$.
Chứng tỏ điều giả sử sai. Vậy $k = 10$.
