---
layout: thtt_article
title: "Suy nghĩ từ một hình thất giác đều"
slug: "02-suy-nghi-tu-mot-hinh-that-giac-deu"
section: "Dành cho các bạn Trung học cơ sở"
author: "Mai Xuân Thắng (Thái Bình)"
issue: 220
month: "10"
year: 1995
magazine_pages: "2"
pages: "2"
lang: vi
permalink: /thtt/220/02-suy-nghi-tu-mot-hinh-that-giac-deu/
---

Trong $1$ lần suy nghĩ về các tính chất của hình đa giác đều $7$ cạnh, tôi thấy từ đó có thể suy ra $1$ số bài toán thú vị về các hệ thức trong tam giác. Thật vậy:

Giả sử $ADCBEGF$ là đa giác đều nội tiếp đường tròn tâm $O$. Ta thấy mỗi cạnh của đa giác trương $1$ cung là $\dfrac{2\pi}{7}$ và góc nội tiếp chắn cung này là $\dfrac{\pi}{7}$. Nếu gọi cạnh của đa giác là $a$ và $AB = c$, $AC = b$. Gọi $I$ là giao điểm của $AC$ và $FD$. Nối $OD$ cắt $AC$ ở $N$ và $BF$ ở $M$. Từ đó suy ra $OD \perp AC$, $OD \perp BF$; đồng thời $N, M$ là trung điểm của $AC, BF$. Gọi $K$ là giao điểm của $AB$ và $CF$ suy ra $K \in OD$. Ta thấy tứ giác $ACBF$ là hình thang cân và $\widehat{AKF} = \widehat{KAC} + \widehat{ACK} = \dfrac{2\pi}{7}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/220/figures/fig-02-that-giac-deu.svg' | relative_url }}" alt="Hình thất giác đều ADCBEGF nội tiếp đường tròn tâm O">
  <figcaption>Hình thất giác đều $ADCBEGF$ nội tiếp đường tròn $(O)$</figcaption>
</figure>

Mà $\widehat{AFK} = \dfrac{2\pi}{7} \Rightarrow \triangle AKF$ cân ở $A$ và $AK = KC = AF = a \Rightarrow KF = KB = c - a$ và $BF = CF = AB = c$.

Trong $\triangle KNC$ vuông ta có:

$$\cos\frac{\pi}{7} = \frac{NC}{KC} = \frac{b}{2a} \tag{1}$$

Trong $\triangle KMB$ ta có:

$$\cos\frac{\pi}{7} = \frac{BM}{BK} = \frac{c}{2(c - a)} \tag{2}$$

Từ $(1)$ và $(2)$ suy ra:

$$\frac{b}{2a} = \frac{c}{2(c - a)} \Leftrightarrow bc - ab = ac \Leftrightarrow bc = ab + ac \Leftrightarrow \frac{bc}{abc} = \frac{ab + ac}{abc} \Leftrightarrow \frac{1}{a} = \frac{1}{b} + \frac{1}{c} \tag{3}$$

Vậy ta có bài toán sau:

**Bài 1:** Trong $\triangle ABC$ có $BC = a$, $AC = b$, $BA = c$ và $4\hat{A} = 2\hat{B} = \hat{C}$. Chứng minh rằng:

$$\frac{1}{a} = \frac{1}{b} + \frac{1}{c}$$

*(Đề 137 và đề 107 của bộ đề tuyển sinh môn Toán).*

Tiếp tục suy nghĩ ta có: $CI$ là phân giác của $\widehat{DCF} \Rightarrow \dfrac{ID}{IF} = \dfrac{CD}{CF} = \dfrac{a}{c} \Rightarrow ID = \dfrac{ab}{a + c}$.

Đồng thời $\widehat{CID} = \widehat{DCF} = \dfrac{2\pi}{7} \Rightarrow \triangle IDC \sim \triangle CDF$.

$$\Rightarrow \frac{ID}{CD} = \frac{DC}{DF} \Leftrightarrow DC^2 = ID \cdot DF \text{ hay } a^2 = \frac{ab^2}{a + c} \Leftrightarrow b^2 = a(a + c) \Leftrightarrow \frac{a}{b} = \frac{b}{a} - \frac{c}{b} \tag{4}$$

Mặt khác, trong $\triangle FDC$ có:

$$\cos\widehat{DFC} = \frac{MF}{DF} \Leftrightarrow \cos\frac{2\pi}{7} = \frac{c}{2b} \tag{5}$$

Gọi $P$ là trung điểm của $AF \Rightarrow BP \perp AF$ và có

$$\cos\widehat{BAP} = \cos\frac{3\pi}{7} = \frac{AP}{AB} = \frac{a}{2c}, \quad \text{vậy } \cos\frac{3\pi}{7} = \frac{a}{2c} \tag{6}$$

Từ $(1)$, $(5)$ và $(6)$ ta có:

$$\cos\frac{\pi}{7} - \cos\frac{2\pi}{7} + \cos\frac{3\pi}{7} = \frac{1}{2}\left(\frac{b}{a} - \frac{c}{b} + \frac{a}{c}\right) \tag{7}$$

Từ $(3)$ và $(4) \Rightarrow \left(\dfrac{b}{a} - \dfrac{c}{b}\right) + \dfrac{a}{c} = \dfrac{a}{b} + \dfrac{a}{c} = a\left(\dfrac{1}{b} + \dfrac{1}{c}\right) = a \cdot \dfrac{1}{a} = 1 \tag{8}$

Từ đó có:

$$\cos\frac{\pi}{7} - \cos\frac{2\pi}{7} + \cos\frac{3\pi}{7} = \frac{1}{2} \tag{9}$$

(Thay $(8)$ vào $(7)$ ta có hệ thức $(9)$). Vậy ta có bài toán:

**Bài 2:** Trong $\triangle ABC$ có $4\hat{A} = 2\hat{B} = \hat{C}$. Chứng minh rằng:

a) $\dfrac{a}{c} - \dfrac{c}{b} + \dfrac{b}{a} = 1$;

b) $\cos\dfrac{\pi}{7} - \cos\dfrac{2\pi}{7} + \cos\dfrac{3\pi}{7} = \dfrac{1}{2}$.

*(Thi vô địch toán quốc tế tại Ba Lan).*

Tiếp tục khai thác các quan hệ giữa $a, b, c$ ta có:

$$(4) \Leftrightarrow b^2 = a(a + c) \Leftrightarrow b^2 - a^2 = ac \Leftrightarrow \frac{a + b}{c} = \frac{a}{b - a} \quad (*)$$

$$(3) \Leftrightarrow ab + ac = bc \Leftrightarrow \frac{a}{b - a} = \frac{c}{b} \quad (**)$$

Từ $(*)$ và $(**)$ ta có $\dfrac{a + b}{c} = \dfrac{c}{b} \Leftrightarrow c^2 = b(a + b) \tag{10}$

Lại thấy:

$$\begin{cases} (10) \Leftrightarrow \dfrac{c - b}{a} = \dfrac{b}{c + b} \\ (3) \Leftrightarrow \dfrac{b}{c + b} = \dfrac{a}{c} \end{cases} \Rightarrow \frac{c - b}{a} = \frac{a}{c} \Leftrightarrow a^2 = c(c - b) \tag{11}$$

Từ $(3) \Leftrightarrow \dfrac{c}{a} = 1 + \dfrac{c}{b} \Leftrightarrow \dfrac{a}{b} = 1 - \dfrac{a}{c}$ và $-\dfrac{b}{c} = -\dfrac{b}{c}$, suy ra:

$$\frac{a}{b} - \frac{b}{c} + \frac{c}{a} = 2 + \left(\frac{c}{b} - \frac{a + b}{c}\right) = 2 + \frac{c^2 - b(a + b)}{bc} = 2 + 0 = 2 \quad (\text{theo } (10))$$

Vậy ta lại có hệ thức:

$$\frac{a}{b} - \frac{b}{c} + \frac{c}{a} = 2 \tag{12}$$

Khi đó $(8) \Leftrightarrow$

$$\left(\frac{a}{c} - \frac{c}{b} + \frac{b}{a}\right)^2 = 1^2 \Leftrightarrow \frac{a^2}{c^2} + \frac{c^2}{b^2} + \frac{b^2}{a^2} - 2\left(\frac{a}{b} - \frac{b}{c} + \frac{c}{a}\right) = 1$$

$$\Leftrightarrow \frac{a^2}{c^2} + \frac{b^2}{a^2} + \frac{c^2}{b^2} - 2 \times 2 = 1 \; (\text{theo } (12)) \Leftrightarrow \frac{a^2}{c^2} + \frac{b^2}{a^2} + \frac{c^2}{b^2} = 5 \tag{13}$$

$$(13) \Leftrightarrow \left(\frac{b}{2a}\right)^2 + \left(\frac{c}{2b}\right)^2 + \left(\frac{a}{2c}\right)^2 = \frac{5}{4} \Leftrightarrow \cos^2\frac{\pi}{7} + \cos^2\frac{2\pi}{7} + \cos^2\frac{4\pi}{7} = \frac{5}{4} \tag{14}$$

Từ $(14)$ ta có bài toán:

**Bài 3:** Trong $\triangle ABC$ có $4\hat{A} = 2\hat{B} = \hat{C}$ thì $\cos^2 A + \cos^2 B + \cos^2 C = \dfrac{5}{4}$.

*(Đề 137 – Bộ đề tuyển sinh môn Toán).*

Để kết thúc bài viết này, tôi chỉ muốn nói với các bạn rằng: chỉ bằng kiến thức phổ thông cơ sở đôi khi cũng có thể giải được các bài toán của cấp PTTH. Nếu ta chịu khó suy luận toán học và rèn luyện tư duy lôgíc từ một bài toán cụ thể. Tuy nhiên các đẳng thức trên có thể chứng minh dễ dàng bằng lượng giác chẳng hạn:

$$\cos\frac{\pi}{7} = -\cos\frac{8\pi}{7} = 1 - 2\cos^2\frac{4\pi}{7}; \quad \cos\frac{2\pi}{7} = 2\cos^2\frac{\pi}{7} - 1; \quad \cos\frac{3\pi}{7} = -\cos\frac{4\pi}{7} = 1 - 2\cos^2\frac{2\pi}{7}$$

Khi đó:

$$\cos\frac{\pi}{7} - \cos\frac{2\pi}{7} + \cos\frac{3\pi}{7} = 3 - 2\left(\cos^2\frac{\pi}{7} + \cos^2\frac{2\pi}{7} + \cos^2\frac{4\pi}{7}\right) \tag{15}$$

Thay $(9)$ vào $(15)$ ta có: $\cos^2\dfrac{\pi}{7} + \cos^2\dfrac{2\pi}{7} + \cos^2\dfrac{4\pi}{7} = \dfrac{5}{4}$ (kết quả của $(14)$).

**Tóm lại:** Trong tam giác $ABC$ có $4\hat{A} = 2\hat{B} = \hat{C} = \dfrac{4\pi}{7}$ thì ta có các hệ thức giữa các cạnh $a, b, c$ như sau:

1. $\dfrac{1}{a} = \dfrac{1}{b} + \dfrac{1}{c}$
2. $\begin{cases} a^2 = c(c - b) \\ b^2 = a(a + c) \\ c^2 = b(a + b) \end{cases}$
3. $\dfrac{a}{b} - \dfrac{b}{c} + \dfrac{c}{a} = 2$
4. $\dfrac{a}{c} - \dfrac{c}{b} + \dfrac{b}{a} = 1$
5. $\dfrac{a^2}{c^2} + \dfrac{c^2}{b^2} + \dfrac{b^2}{a^2} = 5$

Ngoài các hệ thức trên, các bạn có thể tự chứng minh được các hệ thức sau:

6. $\dfrac{a}{c} + \dfrac{c}{b} + \dfrac{b}{a} + 1 = 2\dfrac{c}{a}$
7. $\dfrac{a}{b} + \dfrac{b}{c} + \dfrac{c}{a} = \dfrac{2b}{a}$
8. $a^3 + b^3 + c^3 = ab^2 + bc^2 + ca^2$.

Với cách suy nghĩ tương tự, chúng ta có thể tìm tòi các hệ thức từ các hình đa giác đều $8$ cạnh, $12$ cạnh, $18$ cạnh...
