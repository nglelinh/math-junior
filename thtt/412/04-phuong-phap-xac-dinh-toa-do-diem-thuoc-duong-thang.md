---
layout: thtt_article
title: "Phương pháp xác định tọa độ điểm thuộc đường thẳng trong mặt phẳng tọa độ"
slug: "04-phuong-phap-xac-dinh-toa-do-diem-thuoc-duong-thang"
section: "Chuẩn bị cho kì thi tốt nghiệp THPT và thi vào Đại học"
author: "Đậu Thanh Kỳ (GV THPT Diễn Châu IV, Nghệ An)"
issue: 412
month: "10"
year: 2011
magazine_pages: "6–9"
pages: "6–9"
lang: vi
permalink: /thtt/412/04-phuong-phap-xac-dinh-toa-do-diem-thuoc-duong-thang/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/412/photos/header-dai-hoc.webp' | relative_url }}" alt="Chuẩn bị cho kì thi tốt nghiệp THPT và thi vào Đại học">
</figure>

Bài toán xác định tọa độ điểm thuộc đường thẳng xuất hiện rất thường xuyên trong các kì thi tuyển sinh Đại học, Cao đẳng. Dưới đây là phương pháp tham số hóa tọa độ điểm cùng bảy thí dụ điển hình và hệ thống bài luyện tập.

### 1. Phương pháp

- Điểm $A$ thuộc $\Delta : \begin{cases} x = x_0 + bt \\ y = y_0 + at \end{cases}$ ($t \in \mathbb{R}$) có dạng $A(x_0 + bt; y_0 + at)$.
- Điểm $A$ thuộc $\Delta : ax + by + c = 0$ có dạng $A\left(t; \dfrac{-at - c}{b}\right)$ (với $b \ne 0$) hoặc $A\left(\dfrac{-bt - c}{a}; t\right)$ (với $a \ne 0$).

### 2. Các thí dụ

**Thí dụ 1.** *Cho đường thẳng $\Delta : 3x - 4y - 12 = 0$. a) Tìm $A \in \Delta$ sao cho $OA = 4$. b) Tìm hình chiếu $H$ của $M(1; 2)$ lên $\Delta$.*

**Lời giải.** $\Delta$ đi qua $N(0; -3)$ và có VTCP $\vec{u}(4; 3)$ nên có PT tham số $x = 4t, y = -3 + 3t$.
a) Đặt $A(4t; -3 + 3t) \in \Delta$. Từ $OA = 4 \Leftrightarrow 16t^2 + (-3 + 3t)^2 = 16 \Leftrightarrow 25t^2 - 18t - 7 = 0 \Leftrightarrow t = 1$ hoặc $t = -\dfrac{7}{25}$. Ta được $A_1(4; 0)$ và $A_2\left(-\dfrac{28}{25}; -\dfrac{96}{25}\right)$.
b) Đặt $H(4t; -3 + 3t) \in \Delta$. Do $\overrightarrow{HM}(4t - 1; 3t - 5) \perp \vec{u}(4; 3)$ nên $4(4t - 1) + 3(3t - 5) = 0 \Leftrightarrow t = \dfrac{19}{25} \Rightarrow H\left(\dfrac{76}{25}; -\dfrac{18}{25}\right)$. $\blacksquare$

**Thí dụ 2 (ĐH khối B, 2007).** *Cho $A(2; 2)$ và $d_1 : x + y - 2 = 0$, $d_2 : x + y - 8 = 0$. Tìm $B \in d_1, C \in d_2$ để $\triangle ABC$ vuông cân tại $A$.*

**Lời giải.** Đặt $B(a; 2 - a)$, $C(b; 8 - b)$, khi đó $\overrightarrow{AB} = (a - 2; -a)$, $\overrightarrow{AC} = (b - 2; 6 - b)$. Điều kiện $AB = AC$ và $\overrightarrow{AB}\cdot\overrightarrow{AC} = 0$ tương đương với

$$\begin{cases} (a - 1)(b - 4) = 2 \\ (a - 1)^2 - (b - 4)^2 = 3 \end{cases} \Leftrightarrow (a; b) = (-1; 3) \text{ hoặc } (a; b) = (3; 5).$$

Vậy $B(-1; 3), C(3; 5)$ hoặc $B(3; -1), C(5; 3)$. $\blacksquare$

**Thí dụ 3 (ĐH khối A, 2010).** *Cho $\triangle ABC$ cân tại $A(6; 6)$; đường thẳng $\Delta : x + y - 4 = 0$ đi qua trung điểm của $AB, AC$. Tìm $B, C$ biết $E(1; -3)$ nằm trên đường cao kẻ từ $C$.*

**Lời giải.** Gọi $H'$ là chân đường cao từ $A$ và $H = \Delta \cap AH'$. Đặt $H(a; 4 - a) \in \Delta$; $\Delta$ có VTCP $\vec{u}(-1; 1)$. Từ $\overrightarrow{AH}\cdot\vec{u} = 0$ tìm được $a = 2 \Rightarrow H(2; 2)$. Vì $H$ là trung điểm $AH'$ nên $H'(-2; -2)$. Đường thẳng $BC$ qua $H'$ có VTCP $\vec{u}(-1; 1)$ nên $B(-2 - t; t - 2)$ và $C(t - 2; -2 - t)$. Từ $\overrightarrow{EC}\cdot\overrightarrow{AB} = 0 \Leftrightarrow t^2 - 2t - 8 = 0 \Leftrightarrow t = 4$ hoặc $t = -2$. Vậy $B(-6; 2), C(2; -6)$ hoặc $B(0; -4), C(-4; 0)$. $\blacksquare$

**Thí dụ 4 (ĐH khối A, 2005).** *Cho $d_1 : x - y = 0$ và $d_2 : 2x + y - 1 = 0$. Tìm các đỉnh hình vuông $ABCD$ biết $A \in d_1, C \in d_2$ và $B, D \in Ox$.*

**Lời giải.** Đặt $A(a; a), C(c; 1 - 2c), B(b; 0), D(d; 0)$. Do $A, C$ đối xứng qua $Ox$ nên $a = c$ và $a = 2c - 1 \Rightarrow a = c = 1$, tức $A(1; 1), C(1; -1)$. Từ $\overrightarrow{BA}\cdot\overrightarrow{BC} = 0 \Leftrightarrow (1 - b)^2 - 1 = 0 \Leftrightarrow b \in \{0, 2\}$; trung điểm $AC$ trùng trung điểm $BD$ cho $b + d = 2$. Vậy có hai hình vuông: $A(1; 1), B(2; 0), C(1; -1), D(0; 0)$ hoặc hoán đổi $B, D$. $\blacksquare$

**Thí dụ 5.** *Cho hình bình hành $ABCD$ có $D(-6; -6)$, trung trực cạnh $DC$ là $\Delta_1 : 2x + 3y + 17 = 0$ và phân giác $\widehat{BAC}$ là $\Delta_2 : 5x + y - 3 = 0$. Tìm $A, B, C$.*

**Lời giải.** Gọi $I$ là trung điểm $CD$, đặt $I(3a - 1; -2a - 5) \in \Delta_1$. Do $\overrightarrow{DI} \perp \vec{u}_1(-3; 2)$ suy ra $a = -1 \Rightarrow I(-4; -3) \Rightarrow C(-2; 0)$. Đặt $A(a; 3 - 5a) \in \Delta_2$; từ $\overrightarrow{AB} = \overrightarrow{DC} = (4; 6)$ có $B(a + 4; 9 - 5a)$ ($a \ne 0$). Dùng $\cos(\overrightarrow{AB}, \vec{u}_2) = \cos(\overrightarrow{AC}, \vec{u}_2)$ với $\vec{u}_2(-1; 5)$ giải được $a = 1$. Vậy $A(1; -2), B(5; 4)$. *(Cách khác: lấy $C'(3; 1)$ đối xứng với $C$ qua $\Delta_2$, viết đường thẳng $AB$ qua $C'$ có VTCP $\overrightarrow{DC}$.)* $\blacksquare$

**Thí dụ 6 (ĐH khối A, 2002).** *Cho $\triangle ABC$ vuông tại $A$; cạnh $BC$ nằm trên $\Delta : \sqrt{3}x - y - \sqrt{3} = 0$; $A, B \in Ox$. Tìm trọng tâm $G$ biết bán kính nội tiếp $r = 2$.*

**Lời giải.** Có $B(1; 0)$, đặt $C(a; \sqrt{3}(a - 1))$ và $A(a; 0)$ ($a \ne 1$). Ta có $AB = |a - 1|$, $CA = \sqrt{3}|a - 1|$, $BC = 2|a - 1|$. Từ $pr = \dfrac{1}{2}AB\cdot AC \Leftrightarrow 2(3 + \sqrt{3})|a - 1| = \sqrt{3}(a - 1)^2 \Rightarrow a = 3 + 2\sqrt{3}$ hoặc $a = -1 - 2\sqrt{3}$. Tương ứng thu được hai trọng tâm:

$$G_1\left(\frac{7 + 4\sqrt{3}}{3}; \frac{2\sqrt{3} + 6}{3}\right), \qquad G_2\left(\frac{-1 - 4\sqrt{3}}{3}; \frac{-2\sqrt{3} - 6}{3}\right). \blacksquare$$

**Thí dụ 7.** *Cho hình thang cân $ABCD$ ($AB // CD, AB < CD$) có $A(0; 2), D(-2; -2)$ và giao điểm hai đường chéo $I$ nằm trên $x + y - 4 = 0$ sao cho $\widehat{AID} = 45^\circ$. Tìm $B, C$.*

**Lời giải.** Đặt $I(x_0; 4 - x_0)$. Có $AD = 2\sqrt{5}$, $IA = \sqrt{2x_0^2 - 4x_0 + 4}$, $ID = \sqrt{2x_0^2 - 8x_0 + 40}$. Áp dụng định lí côsin cho $\triangle AID$ với $\cos 45^\circ = \dfrac{1}{\sqrt{2}}$:

$$\frac{x_0^2 - 3x_0 + 6}{\sqrt{x_0^2 - 4x_0 + 20}\cdot\sqrt{x_0^2 - 2x_0 + 2}} = \frac{1}{\sqrt{2}} \Leftrightarrow (x_0 - 2)(x_0 - 4)(x_0^2 + 4) = 0 \Leftrightarrow x_0 \in \{2, 4\}.$$

- Với $x_0 = 2$: $I(2; 2)$, $IA = 2, ID = 4\sqrt{2} \Rightarrow \overrightarrow{ID} = -2\sqrt{2}\overrightarrow{IB}$, suy ra $B(2 + \sqrt{2}; 2 + \sqrt{2})$, $C(2 + 4\sqrt{2}; 2 + 4\sqrt{2})$.
- Với $x_0 = 4$: tương tự tìm được $B(4 + 3\sqrt{2}; \sqrt{2})$, $C(4 + 4\sqrt{2}; -2\sqrt{2})$. $\blacksquare$

### 3. Các bài luyện tập

*(Xét trong mặt phẳng tọa độ $Oxy$)*

1. Cho $\triangle ABC$ có $A(2; 1)$, đường cao qua $B$ là $x - 3y - 7 = 0$ và trung tuyến qua $C$ là $x + y + 1 = 0$. Tìm $B, C$.
2. Cho $\triangle ABC$ có trọng tâm $G(-2; 0)$, cạnh $AB : 4x + y + 14 = 0$, $AC : 2x + 5y - 2 = 0$. Tìm $A, B, C$.
3. Cho $A(2; 1)$, lấy $B \in Ox$ ($x_B \ge 0$) và $C \in Oy$ ($y_C \ge 0$) sao cho $\triangle ABC$ vuông tại $A$. Tìm $B, C$ để $S_{ABC}$ lớn nhất.
4. Cho hình vuông $ABCD$ tâm $I\left(\dfrac{5}{2}; \dfrac{5}{2}\right)$, $A$ thuộc $x + y - 3 = 0$, $B$ thuộc $x + y - 4 = 0$. Tìm các đỉnh hình vuông.
5. Cho $\Delta : x - 2y + 3 = 0$ và $A(2; 5), B(-4; 5)$. Tìm $M \in \Delta$ để: a) $2MA^2 + MB^2$ nhỏ nhất; b) $MA + MB$ nhỏ nhất; c) $|MA - MB|$ lớn nhất.
6. Cho hình bình hành $ABCD$ tâm $I$, với $A(0; 1), B(3; 4)$ thuộc $(P) : y = x^2 - 2x + 1$, $I$ thuộc cung $AB$ của $(P)$ sao cho $S_{IAB}$ lớn nhất. Tìm $C, D$.
7. Cho $\triangle ABC$ có $C\left(\dfrac{4}{3}; 2\right)$, phân giác trong $BK : 2x - y + 4 = 0$, phân giác ngoài $Ax : x - y + 10 = 0$. Tìm $A, B$.
8. Cho hình thoi $ABCD$ tâm $I$, cạnh $AB : 2x - y - 1 = 0$, $AD : x - 2y - 5 = 0$, $I$ thuộc parabol $y^2 = x$. Tìm các đỉnh hình thoi.
9. Cho $\triangle ABC$ có $C(-2; 0)$, phân giác trong góc $A$ là $5x + y - 3 = 0$ và $\overrightarrow{AB} = 2\overrightarrow{OM}$ với $M(2; 3)$. Tìm $A, B$.
10. Cho $\triangle ABC$ có diện tích $\dfrac{3}{2}$, $A(2; -3), B(3; -2)$ và trọng tâm $G$ thuộc $3x - y - 8 = 0$. Tìm $C$.
