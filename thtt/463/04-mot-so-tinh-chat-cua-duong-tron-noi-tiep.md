---
layout: thtt_article
title: "Một số tính chất của đường tròn nội tiếp"
slug: "04-mot-so-tinh-chat-cua-duong-tron-noi-tiep"
section: "Chuẩn bị cho kỳ thi Trung học phổ thông Quốc gia"
author: "Lê Thế Thông (GV THPT Lê Quang Chí, Kỳ Long, Kỳ Anh, Hà Tĩnh)"
issue: 463
month: "01"
year: 2016
magazine_pages: "6–9"
pages: "6–9"
lang: vi
permalink: /thtt/463/04-mot-so-tinh-chat-cua-duong-tron-noi-tiep/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/463/photos/header-thptqg.webp' | relative_url }}" alt="Chuẩn bị cho kỳ thi Trung học phổ thông Quốc gia">
</figure>

Bài toán tọa độ trong mặt phẳng nằm trong cấu trúc đề thi THPT Quốc gia, nó được xếp vào câu phân loại học sinh ở mức độ vận dụng. Hướng khai thác đề thi là sử dụng các tính chất hình học phẳng vào giải bài toán tọa độ trong mặt phẳng. Vì vậy việc nắm vững các tính chất hình học phẳng là cần thiết. Bài viết nêu ra một số tính chất về đường tròn nội tiếp tam giác với hy vọng giúp các em học sinh ôn tập tốt nội dung này.

## I. Kiến thức cần nhớ

Cho tam giác $ABC$ nội tiếp đường tròn $(I)$, ngoại tiếp đường tròn $(J)$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/463/figures/duong-tron-noi-tiep.svg' | relative_url }}" alt="Hình vẽ các tính chất của đường tròn nội tiếp tam giác ABC">
</figure>

**Nhận xét 1.** Gọi $E$ là giao điểm thứ hai của đường thẳng $AJ$ với đường tròn $(I)$ thì $E$ là điểm chính giữa cung $\widehat{BC}$ không chứa điểm $A$.

**Nhận xét 2.** Gọi $K$ là tâm đường tròn bàng tiếp góc $A$. Khi đó, $EB = EC = EJ = EK$.

*Chứng minh.* Từ nhận xét 1, ta có $EB = EC$.

Từ $\widehat{BJE} = \widehat{BAE} + \widehat{ABJ} = \dfrac{\widehat{BAC}}{2} + \dfrac{\widehat{ABC}}{2}$, và $\widehat{JBE} = \widehat{EBC} + \widehat{JBC} = \widehat{EAC} + \widehat{JBC} = \dfrac{\widehat{BAC}}{2} + \dfrac{\widehat{ABC}}{2}$ suy ra $\widehat{BJE} = \widehat{JBE}$. Do đó $\triangle EBJ$ cân tại $E$.

Ta có $\widehat{EBK} + \widehat{BJE} = \widehat{EBK} + \widehat{JBE} = 90^\circ$, $\widehat{EKB} + \widehat{BJE} = 90^\circ \Rightarrow \widehat{EBK} = \widehat{EKB}$. Do đó $\triangle EBK$ cân tại $E$.

**Nhận xét 3.** Tứ giác $JBKC$ nội tiếp đường tròn đường kính $JK$. *(Phép chứng minh được suy ra từ nhận xét 2).*

**Nhận xét 4.** $\widehat{BJC} = 90^\circ + \dfrac{\widehat{BAC}}{2}$; $\widehat{BKC} = 90^\circ - \dfrac{\widehat{BAC}}{2}$.

*Chứng minh.* Ta có:

$$\widehat{BJC} = 180^\circ - (\widehat{JBC} + \widehat{JCB}) = 90^\circ + \left[90^\circ - \left(\frac{\widehat{ABC}}{2} + \frac{\widehat{ACB}}{2}\right)\right] = 90^\circ + \frac{\widehat{BAC}}{2}.$$

Do đó $\widehat{BKC} = 180^\circ - \widehat{BJC} = 180^\circ - \left(90^\circ + \dfrac{\widehat{BAC}}{2}\right) = 90^\circ - \dfrac{\widehat{BAC}}{2}$.

**Nhận xét 5.** Gọi $M, N, P$ lần lượt là điểm tiếp xúc của các cạnh $BC, AC, AB$ với đường tròn $(J)$. Khi đó, $AP = AN = p - a$, $BP = BM = p - b$, $CM = CN = p - c$ (trong đó $p$ là nửa chu vi $\triangle ABC$). *(Chứng minh các nhận xét 1, 5 xin nhường cho bạn đọc).*

## II. Thí dụ áp dụng

**Thí dụ 1.** *Trong mặt phẳng với hệ tọa độ $Oxy$, cho tam giác $ABC$ có $A(2; 6)$, chân đường phân giác góc $A$ là $D\left(2; -\dfrac{3}{2}\right)$, tâm đường tròn ngoại tiếp là $I\left(-\dfrac{1}{2}; 1\right)$. Tìm tọa độ các điểm $B$ và $C$.*

**Lời giải.** Đường thẳng $AD$ có PT: $x - 2 = 0$.

Đường tròn ngoại tiếp tam giác $ABC$ là $(\varepsilon)$ có tâm $I\left(-\dfrac{1}{2}; 1\right)$ và bán kính $R = IA = \dfrac{5\sqrt{5}}{2}$ có PT: $\left(x + \dfrac{1}{2}\right)^2 + (y - 1)^2 = \dfrac{125}{4}$.

Gọi $E$ là giao điểm của $AD$ và $(\varepsilon)$ ($E \ne A$). Tọa độ điểm $E$ là nghiệm của hệ PT:

$$\begin{cases} x = 2 \\ \left(x + \dfrac{1}{2}\right)^2 + (y - 1)^2 = \dfrac{125}{4} \end{cases} \Leftrightarrow \left[\begin{aligned} x &= 2;\; y = -4 \\ x &= 2;\; y = 6 \end{aligned}\right. \Rightarrow E(2; -4).$$

Theo nhận xét 1, ta có $E$ là điểm chính giữa cung $\widehat{BC}$ không chứa $A$. Suy ra $IE \perp BC$. Khi đó đường thẳng $BC$ đi qua $D$ và nhận $\overrightarrow{IE} = \left(\dfrac{5}{2}; -5\right)$ làm VTPT có PT: $x - 2y - 5 = 0$.

Tọa độ điểm $B, C$ là nghiệm của hệ PT:

$$\begin{cases} x - 2y - 5 = 0 \\ \left(x + \dfrac{1}{2}\right)^2 + (y - 1)^2 = \dfrac{125}{4} \end{cases} \Rightarrow B(5; 0),\; C(-3; -4) \text{ hoặc } B(-3; -4),\; C(5; 0).$$

**Thí dụ 2.** *Trong mặt phẳng với hệ tọa độ $Oxy$, cho tam giác $ABC$ có $A(2; 3)$, tâm đường tròn ngoại tiếp và tâm đường tròn nội tiếp lần lượt là $I(6; 6)$, $J(4; 5)$. Tìm tọa độ các đỉnh $B$ và $C$.*

**Lời giải.** Đường thẳng $AJ$ có PT: $x - y + 1 = 0$. Đường tròn ngoại tiếp tam giác $ABC$ là $(\varepsilon)$ có tâm $I(6; 6)$ và bán kính $R = IA = 5$ có PT: $(x - 6)^2 + (y - 6)^2 = 25$.

Gọi $E$ là giao điểm của $AJ$ và $(\varepsilon)$ ($E \ne A$). Tọa độ điểm $E$ là nghiệm của hệ PT:

$$\begin{cases} x - y + 1 = 0 \\ (x - 6)^2 + (y - 6)^2 = 25 \end{cases} \Rightarrow E(9; 10).$$

Theo nhận xét 2, ta có $EC = EB = EJ = 5\sqrt{2}$. Suy ra $B, C$ thuộc đường tròn tâm $E$ bán kính $EJ$ có PT: $(x - 9)^2 + (y - 10)^2 = 50$.

Tọa độ các điểm $B, C$ là nghiệm của hệ PT:

$$\begin{cases} (x - 9)^2 + (y - 10)^2 = 50 \\ (x - 6)^2 + (y - 6)^2 = 25 \end{cases} \Leftrightarrow \left[\begin{aligned} x &= 2;\; y = 9 \\ x &= 10;\; y = 3 \end{aligned}\right. \Rightarrow B(2; 9),\; C(10; 3) \text{ hoặc } B(10; 3),\; C(2; 9).$$

**Thí dụ 3.** *Trong mặt phẳng với hệ tọa độ $Oxy$, cho tam giác $ABC$ có $B(4; -3)$, $J$ là tâm đường tròn nội tiếp. Gọi $P, N, M$ lần lượt là các tiếp điểm của đường tròn $(J)$ với các cạnh $AB, AC, BC$. Gọi $H$ là giao điểm của $PN$ và $BJ$. Tìm tọa độ các đỉnh của tam giác biết rằng $H(-2; 3)$ và đường thẳng $AC$ có PT: $2x - y + 9 = 0$.*

**Lời giải.** *(hình vẽ)* Ta sẽ chứng minh $CH \perp BH$. Xét trường hợp $H$ thuộc tia đối của tia $NP$. Các trường hợp khác xét tương tự. Theo nhận xét 4, ta có $\widehat{BJC} = 90^\circ + \dfrac{\widehat{BAC}}{2} \Rightarrow \widehat{CJH} = 90^\circ - \dfrac{\widehat{BAC}}{2}$.

Mặt khác $\widehat{CNH} = \widehat{ANP} = 90^\circ - \dfrac{\widehat{BAC}}{2}$. Do đó, $JNHC$ là tứ giác nội tiếp. Dẫn đến $\widehat{JHC} = \widehat{JNC} = 90^\circ$. Suy ra $CH \perp BH$.

Đường thẳng $HC$ đi qua $H$ và nhận $\overrightarrow{HB} = (6; -6)$ làm VTPT có PT: $x - y + 5 = 0$. Tọa độ điểm $C$ là nghiệm của hệ PT:

$$\begin{cases} x - y + 5 = 0 \\ 2x - y + 9 = 0 \end{cases} \Leftrightarrow \begin{cases} x = -4 \\ y = 1 \end{cases} \Rightarrow C(-4; 1).$$

Gọi $F$ là điểm đối xứng với $C$ qua $BH$. Suy ra $F(0; 5)$ và $F$ thuộc $AB$. Đường thẳng $AB$ đi qua $B$ và nhận $\overrightarrow{FB} = (4; -8)$ làm VTCP có PT $2x + y - 5 = 0$.

Tọa độ điểm $A$ là nghiệm của hệ PT:

$$\begin{cases} 2x + y - 5 = 0 \\ 2x - y + 9 = 0 \end{cases} \Leftrightarrow \begin{cases} x = -1 \\ y = 7 \end{cases} \Rightarrow A(-1; 7).$$

*Lời bình.* Ở thí dụ trên ta đã xét một ứng dụng của nhận xét 4 là tính chất: Cho tam giác $ABC$ có $J$ là tâm đường tròn nội tiếp. Gọi $M, N, P$ lần lượt là các tiếp điểm của $(J)$ với các cạnh $BC, AC, AB$. Gọi $H$ là giao điểm của $PN$ và $BJ$, khi đó $\widehat{BHC} = 90^\circ$. Từ kết quả này, suy ra năm điểm $C, M, J, N, H$ cùng nằm trên đường tròn đường kính $JC$.

**Thí dụ 4.** *Trong mặt phẳng với hệ tọa độ $Oxy$, cho tam giác $ABC$ có $C(1; 2)$, $J$ là tâm đường tròn nội tiếp. Gọi $M, N, P$ lần lượt là các tiếp điểm của $(J)$ với các cạnh $BC, AC, AB$. Gọi $H$ là giao điểm của $PN$ và $BJ$. Tìm tọa độ các đỉnh của tam giác $ABC$ biết rằng $H\left(\dfrac{8}{5}; \dfrac{16}{5}\right)$, $M(2; 2)$.*

**Lời giải.** Theo tính chất trên thì năm điểm $C, M, J, N, H$ cùng nằm trên đường tròn đường kính $JC$. Gọi $G(a; b)$ là trung điểm $JC$. Khi đó $GC = GM = GH$:

$$\Rightarrow \begin{cases} (a - 1)^2 + (b - 2)^2 = (a - 2)^2 + (b - 2)^2 \\ (a - 1)^2 + (b - 2)^2 = \left(a - \dfrac{8}{5}\right)^2 + \left(b - \dfrac{16}{5}\right)^2 \end{cases} \Leftrightarrow \begin{cases} a = \dfrac{3}{2} \\ b = \dfrac{5}{2} \end{cases} \Rightarrow G\left(\frac{3}{2}; \frac{5}{2}\right).$$

Suy ra $J(2; 3)$. Ta thấy $\overrightarrow{HJ} = \left(\dfrac{2}{5}; -\dfrac{1}{5}\right)$, $\overrightarrow{CM} = (1; 0)$ lần lượt là VTCP của đường thẳng $HJ, BC$. Suy ra $HJ: x + 2y - 8 = 0$; $BC: y - 2 = 0$.

Tọa độ điểm $B$ là nghiệm của hệ PT:

$$\begin{cases} y - 2 = 0 \\ x + 2y - 8 = 0 \end{cases} \Leftrightarrow \begin{cases} x = 4 \\ y = 2 \end{cases} \Rightarrow B(4; 2).$$

Gọi $F$ là điểm đối xứng với $C$ qua $BH$ thì $F\left(\dfrac{11}{5}; \dfrac{22}{5}\right)$ và $F$ thuộc $AB$. Đường thẳng $AB$ đi qua $B$ và nhận $\overrightarrow{FB} = \left(\dfrac{9}{5}; -\dfrac{12}{5}\right)$ làm VTCP có PT: $4x + 3y - 22 = 0$.

Gọi $\vec{n} = (u; v)$ ($u^2 + v^2 \ne 0$) là một VTPT của $AC$. Khi đó phương trình $AC$ có dạng $u(x - 1) + v(y - 2) = 0 \Leftrightarrow ux + vy - u - 2v = 0$.

Ta có $d(J, AC) = JM = 1 \Rightarrow \dfrac{|u + v|}{\sqrt{u^2 + v^2}} = 1 \Leftrightarrow uv = 0 \Rightarrow \left[\begin{aligned} u &= 0 \\ v &= 0. \end{aligned}\right.$

Với $u = 0$ thì PT đường thẳng $AC$ là $y - 2 = 0$ (loại vì trùng $BC$). Với $v = 0$ thì PT đường thẳng $AC$ là $x - 1 = 0$.

Tọa độ điểm $A$ là nghiệm của hệ PT:

$$\begin{cases} x - 1 = 0 \\ 4x + 3y - 22 = 0 \end{cases} \Leftrightarrow \begin{cases} x = 1 \\ y = 6 \end{cases} \Rightarrow A(1; 6).$$

**Thí dụ 5.** *Trong mặt phẳng với hệ tọa độ $Oxy$, cho tam giác $ABC$ có $B\left(\dfrac{1}{2}; 1\right)$. Đường tròn tâm $J$ nội tiếp tam giác $ABC$ tiếp xúc với $AB, AC, BC$ tại $P, N, M$. Cho biết $M(3; 1)$ và đường thẳng đi qua $P, N$ có PT $y - 3 = 0$. Tìm tọa độ đỉnh $A$ biết rằng $A$ có tung độ dương.*

**Lời giải.** Do $P$ thuộc đường thẳng $PN$ nên $P(a; 3)$. Theo nhận xét 5, ta có:

$$BP = BM = \frac{5}{2} \Rightarrow \left(a - \frac{1}{2}\right)^2 + 2^2 = \frac{25}{4} \Leftrightarrow a^2 - a - 2 = 0 \Leftrightarrow a = -1 \text{ hoặc } a = 2.$$

Với $a = -1$ thì $P(-1; 3)$. Đường thẳng $AB$ đi qua $B, P$ có PT $4x + 3y - 5 = 0$. Đường thẳng $PJ$ đi qua $P$ và nhận $\overrightarrow{PB} = \left(\dfrac{3}{2}; -2\right)$ làm VTPT có PT: $3x - 4y + 15 = 0$. Đường thẳng $MJ$ đi qua $M$ và nhận $\overrightarrow{BM} = \left(\dfrac{5}{2}; 0\right)$ làm VTPT có PT $x - 3 = 0$.

Tọa độ điểm $J$ là nghiệm của hệ PT:

$$\begin{cases} x - 3 = 0 \\ 3x - 4y + 15 = 0 \end{cases} \Rightarrow J(3; 6).$$

Đường thẳng $AJ$ đi qua $J$ và vuông góc với $PN$ có PT: $x - 3 = 0$. Tọa độ điểm $A$ là nghiệm của hệ PT:

$$\begin{cases} x - 3 = 0 \\ 4x + 3y - 5 = 0 \end{cases} \Rightarrow A\left(3; -\frac{7}{3}\right).$$

Vì $A$ có tung độ dương nên trường hợp này loại.

Với $a = 2$ giải tương tự thu được $A\left(3; \dfrac{13}{3}\right)$.

**Thí dụ 6.** *Trong mặt phẳng với hệ tọa độ $Oxy$, cho tam giác $ABC$ có $I\left(\dfrac{3}{2}; \dfrac{1}{16}\right)$, $J(1; 0)$, $K(2; -8)$ lần lượt là tâm đường tròn ngoại tiếp, nội tiếp, bàng tiếp góc $A$. Tìm tọa độ các đỉnh của tam giác $ABC$.*

**Lời giải.** Gọi $E$ là giao điểm của $AJ$ với đường tròn $(I)$ ($E \ne A$). Theo nhận xét 2 thì $E$ là trung điểm của $JK$ nên $E\left(\dfrac{3}{2}; -4\right)$. Ta có $IE = \dfrac{65}{16}$. Đường tròn ngoại tiếp có PT: $\left(x - \dfrac{3}{2}\right)^2 + \left(y - \dfrac{1}{16}\right)^2 = \dfrac{4225}{256}$. Đường thẳng $AJ$ đi qua $K(2; -8)$ và $J(1; 0)$ có PT: $8x + y - 8 = 0$.

Tọa độ điểm $A$ là nghiệm của hệ PT:

$$\begin{cases} 8x + y - 8 = 0 \\ \left(x - \dfrac{3}{2}\right)^2 + \left(y - \dfrac{1}{16}\right)^2 = \dfrac{4225}{256} \end{cases} \Leftrightarrow \left[\begin{aligned} x &= \frac{3}{2};\; y = -4 \\ x &= \frac{1}{2};\; y = 4 \end{aligned}\right. \Rightarrow A\left(\frac{1}{2}; 4\right).$$

Theo nhận xét 2, ta có $EC = EB = EJ = \dfrac{\sqrt{65}}{2}$. Suy ra $B, C$ thuộc đường tròn tâm $E$ bán kính $EJ$ có PT: $\left(x - \dfrac{3}{2}\right)^2 + (y + 4)^2 = \dfrac{65}{4}$.

Tọa độ điểm $B, C$ là nghiệm của hệ PT:

$$\begin{cases} \left(x - \dfrac{3}{2}\right)^2 + (y + 4)^2 = \dfrac{65}{4} \\ \left(x - \dfrac{3}{2}\right)^2 + \left(y - \dfrac{1}{16}\right)^2 = \dfrac{4225}{256} \end{cases} \Leftrightarrow \left[\begin{aligned} x &= -2;\; y = -2 \\ x &= 5;\; y = -2 \end{aligned}\right.$$

$$\Rightarrow B(-2; -2),\; C(5; -2) \text{ hoặc } B(5; -2),\; C(-2; -2).$$

*Lời bình.* Để tìm tọa độ $B, C$ chúng ta có thể dùng nhận xét 3.

## III. Bài tập

1. Trong mặt phẳng với hệ tọa độ $Oxy$, cho $\triangle ABC$ có $A(2; 3)$, phân giác trong góc $A$ có PT: $x - y + 1 = 0$. Tâm đường tròn ngoại tiếp là $I(6; 6)$, $S_{ABC} = 3S_{IBC}$. Viết PT đường thẳng $BC$.
2. Trong mặt phẳng với hệ tọa độ $Oxy$, cho điểm $A(-1; -1)$ và đường tròn $(\varepsilon)$ có PT: $(x - 3)^2 + (y - 2)^2 = 25$. Hai điểm $B$ và $C$ cùng thuộc đường tròn $(\varepsilon)$ ($B \ne C$). Lập PT đường thẳng $BC$ biết rằng tâm đường tròn nội tiếp tam giác $ABC$ là $J(1; 1)$.
3. Trong mặt phẳng với hệ tọa độ $Oxy$, cho tam giác $ABC$ có tâm đường tròn nội tiếp, ngoại tiếp lần lượt là $J(1; 0)$, $I\left(-\dfrac{3}{2}; 0\right)$. Gọi $E$ là giao điểm của đường thẳng $BJ$ với đường tròn $(I)$ ($E \ne B$). Tìm tọa độ các đỉnh của tam giác biết rằng $E\left(-\dfrac{13}{2}; \dfrac{5}{2}\right)$.
4. Trong mặt phẳng với hệ tọa độ $Oxy$, cho tam giác $ABC$ có $I(2; -1)$ là tâm đường tròn nội tiếp, $K(-8; -1)$ là tâm đường tròn bàng tiếp góc $A$. Đường thẳng $BC$ có PT: $2x + y + 2 = 0$. Tìm tọa độ các đỉnh của tam giác $ABC$.
5. Trong mặt phẳng với hệ tọa độ $Oxy$, cho tam giác $ABC$ có $C$ trùng với gốc tọa độ, $J$ là tâm đường tròn nội tiếp. Gọi $M, N, P$ là các tiếp điểm của $(J)$ với các cạnh $BC, AC, AB$. Gọi $H$ là giao điểm của $PN$ và $BJ$. Tìm tọa độ các đỉnh của tam giác $ABC$ biết rằng $H\left(\dfrac{6}{5}; \dfrac{3}{5}\right)$, $N(1; 0)$.
6. Trong mặt phẳng với hệ tọa độ $Oxy$, cho tam giác $ABC$ có $J(-3; 6)$ là tâm đường tròn nội tiếp. Gọi $P, N$ là các tiếp điểm của $(J)$ với các cạnh $AB, AC$. Gọi $H$ là giao điểm của $PN$ và $BJ$. Tìm tọa độ các đỉnh của tam giác $ABC$ biết rằng $N(1; -2)$, $H(6; 3)$.
