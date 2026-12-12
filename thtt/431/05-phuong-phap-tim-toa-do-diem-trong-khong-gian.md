---
layout: thtt_article
title: "Phương pháp tìm tọa độ điểm trong không gian"
slug: "05-phuong-phap-tim-toa-do-diem-trong-khong-gian"
section: "Chuẩn bị thi vào đại học"
author: "Nguyễn Hữu Trung (GV THPT Thuận Thành Số 2, Bắc Ninh)"
issue: 431
month: "05"
year: 2013
magazine_pages: "6–7, tiếp tr. 10"
pages: "6–7, 10"
lang: vi
permalink: /thtt/431/05-phuong-phap-tim-toa-do-diem-trong-khong-gian/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/431/photos/header-daihoc.webp' | relative_url }}" alt="Chuẩn bị cho kì thi tốt nghiệp THPT và thi vào Đại học">
</figure>

Bài toán tìm tọa độ một điểm trong không gian thỏa mãn các điều kiện hình học cho trước xuất hiện rất thường xuyên trong các đề thi tốt nghiệp THPT và tuyển sinh Đại học, Cao đẳng. Dưới đây là hai phương pháp cơ bản thường được áp dụng.

### I. Phương pháp

**Cách 1.** *(Điểm cần tìm nằm trên một đường thẳng cho trước)*
Giả sử đường thẳng $d$ có phương trình tham số

$$\begin{cases} x = x_0 + at, \\ y = y_0 + bt, \quad t \in \mathbb{R} \\ z = z_0 + ct \end{cases}$$

và $M \in d$. Khi đó:
- Viết tọa độ $M(x_0 + at; y_0 + bt; z_0 + ct)$.
- Dùng giả thiết lập phương trình theo ẩn $t$, giải tìm $t$ rồi suy ra tọa độ $M$.

**Cách 2.** *(Điểm cần tìm không nằm trên đường thẳng cho trước mà thuộc mặt phẳng hoặc mặt cầu)*
Giả sử $M(a; b; c)$:
- Từ các điều kiện đề bài thiết lập hệ phương trình theo $a, b, c$.
- Giải hệ tìm $a, b, c$ để xác định $M$.

### II. Các thí dụ

**Thí dụ 1.** *Trong không gian $Oxyz$, cho đường thẳng $d: \dfrac{x-1}{-1} = \dfrac{y+3}{2} = \dfrac{z-3}{1}$ và mặt phẳng $(P): 2x + y - 2z + 9 = 0$.*
a) *Tìm giao điểm $A$ của $d$ và $(P)$.*
b) *Tìm điểm $I \in d$ sao cho $d(I, (P)) = 2$.*

**Lời giải.** a) Phương trình tham số của $d$ là

$$d: \begin{cases} x = 1 - t, \\ y = -3 + 2t, \quad (t \in \mathbb{R}) \\ z = 3 + t. \end{cases}$$

Vì $A \in d$ nên $A(1-t; -3+2t; 3+t)$. Thay vào $(P)$ được $2(1-t) + (-3+2t) - 2(3+t) + 9 = 0 \iff t = 1$. Vậy $A(0; -1; 4)$ *(bản in ghi $M(0;-1;4)$)*.

b) Do $I \in d$ nên $I(1-t; -3+2t; 3+t)$. Ta có

$$d(I, (P)) = 2 \iff \frac{|2 + 2t|}{3} = 2 \iff t = -2 \text{ hoặc } t = 4.$$

Với $t = -2$ được $I(3; -7; 1)$; với $t = 4$ được $I(-3; 5; 7)$. $\blacksquare$

**Thí dụ 2.** *Trong không gian $Oxyz$, cho $A(2; 0; 1)$, $B(0; -2; 3)$ và mặt phẳng $(P): 2x - y - z + 4 = 0$. Tìm $M \in (P)$ sao cho $MA = MB = 3$.*

**Lời giải.** Mặt phẳng trung trực $(Q)$ của $AB$ đi qua trung điểm $I(1; -1; 2)$ và có VTPT $\overrightarrow{IA} = (1; 1; -1)$ nên $(Q): x + y - z + 2 = 0$. Giao tuyến $d = (P) \cap (Q)$ đi qua $K(0; 1; 3)$, có VTCP $\vec{u} = \vec{n}_{(P)} \wedge \vec{n}_{(Q)} = (2; 1; 3)$ nên

$$d: \begin{cases} x = 2t, \\ y = 1 + t, \quad (t \in \mathbb{R}) \\ z = 3 + 3t. \end{cases}$$

Vì $M \in (P)$ và $MA = MB$ nên $M \in d$, suy ra $M(2t; 1+t; 3+3t)$. Từ $MA = 3$ ta có

$$(2 - 2t)^2 + (1 + t)^2 + (2 + 3t)^2 = 9 \implies t = 0 \text{ hoặc } t = -\frac{3}{7}.$$

Vậy có hai điểm thỏa mãn là $M_1(0; 1; 3)$ và $M_2\!\left(-\dfrac{6}{7}; \dfrac{4}{7}; \dfrac{12}{7}\right)$. $\blacksquare$

**Thí dụ 3.** *Trong không gian $Oxyz$, cho $\Delta: \dfrac{x-1}{2} = \dfrac{y}{1} = \dfrac{z+2}{-1}$ và mặt phẳng $(P): x - 2y + z = 0$. Gọi $C = \Delta \cap (P)$, $M \in \Delta$ sao cho $MC = \sqrt{6}$. Tính $d(M, (P))$.*

**Lời giải.** Viết tham số $\Delta$: $x = 1 + 2t$, $y = t$, $z = -2 - t$ ($t \in \mathbb{R}$). Tương tự Thí dụ 1 tìm được $C(-1; -1; -1)$.

Vì $M(1+2t; t; -2-t)$ và $MC = \sqrt{6}$ nên

$$(2 + 2t)^2 + (1 + t)^2 + (1 + t)^2 = 6 \iff \left[\begin{array}{l} t = 0 \iff M_1(1; 0; -2), \\ t = -2 \iff M_2(-3; -2; 0). \end{array}\right.$$

Vậy $d(M_1, (P)) = d(M_2, (P)) = \dfrac{\sqrt{6}}{6}$. $\blacksquare$

**Thí dụ 4.** *Trong không gian $Oxyz$, cho hai đường thẳng*

$$d_1: \frac{x}{2} = \frac{y-1}{1} = \frac{z-1}{1}, \qquad d_2: \frac{x-1}{1} = \frac{y-1}{-1} = \frac{z-2}{1}$$

*và điểm $A(1; -1; 2)$. Tìm $B \in d_1$, $C \in d_2$ sao cho $BC$ nằm trong mặt phẳng chứa $A$ và $d_1$, đồng thời $AC = 2AB$ và $B$ có hoành độ dương.*

**Lời giải.** Đường thẳng $d_1$ đi qua $M(0; 1; 1)$, có VTCP $\vec{u}_1 = (2; 1; 1)$. Ta có $\overrightarrow{AM} = (-1; 2; -1)$ và $[\vec{u}_1, \overrightarrow{AM}] = (-3; 1; 5)$, suy ra mặt phẳng $(P)$ chứa $A$ và $d_1$ có phương trình $-3x + y + 5z - 6 = 0$.

Vì $C = d_2 \cap (P)$ nên $C(-1; 3; 0)$. Do $B \in d_1$ nên $B(2t; 1+t; 1+t)$. Ta tính được $AC = \sqrt{24}$, $AB = \sqrt{6t^2 - 2t + 6}$. Điều kiện $AC = 2AB$ tương đương

$$6t^2 - 2t + 6 = 6 \iff t = 0 \text{ hoặc } t = \frac{1}{3}.$$

Với $t = 0$ được $B(0; 1; 1)$ (loại vì hoành độ không dương). Với $t = \dfrac{1}{3}$ được $B\!\left(\dfrac{2}{3}; \dfrac{4}{3}; \dfrac{4}{3}\right)$ thỏa mãn. Vậy $C(-1; 3; 0)$ và $B\!\left(\dfrac{2}{3}; \dfrac{4}{3}; \dfrac{4}{3}\right)$. $\blacksquare$

**Thí dụ 5.** *Trong không gian $Oxyz$, cho $d: \dfrac{x-2}{1} = \dfrac{y+1}{-2} = \dfrac{z}{-1}$ và $(P): x + y + z - 3 = 0$. Gọi $I = d \cap (P)$. Tìm $M \in (P)$ sao cho $MI \perp d$ và $MI = 4\sqrt{14}$.*

**Lời giải.** Tìm được $I(1; 1; 1)$. Gọi $M(a; b; c)$; từ $M \in (P)$, $MI \perp d$, $MI = 4\sqrt{14}$ ta có hệ

$$\begin{cases} a + b + c = 3, \\ a - 2b - c + 2 = 0, \\ (a-1)^2 + (b-1)^2 + (c-1)^2 = 224. \end{cases}$$

Giải hệ được $(a; b; c) = (5; 9; -11)$ hoặc $(-3; -7; 13)$. Vậy $M(5; 9; -11)$ hoặc $M(-3; -7; 13)$. $\blacksquare$

**Thí dụ 6.** *Trong không gian $Oxyz$, cho $A(1; -1; 0)$, $B(2; 0; -1)$ và $(P): 2x + y + z + 1 = 0$. Tìm $C \in (P)$ sao cho $(ABC) \perp (P)$ và $S_{ABC} = \sqrt{14}$.*

**Lời giải.** Vì $C \in (P)$ nên $C(x; y; -2x - y - 1)$. Ta có $\overrightarrow{AB} = (1; 1; -1)$, $\overrightarrow{AC} = (x-1; y+1; -2x-y-1)$, $\vec{n}_{(P)} = (2; 1; 1)$, suy ra

$$\vec{n}_{(ABC)} = \overrightarrow{AB} \wedge \overrightarrow{AC} = (-2x; x + y + 2; -x + y + 2).$$

Điều kiện $(ABC) \perp (P) \iff \vec{n}_{(ABC)} \cdot \vec{n}_{(P)} = 0 \iff y = 2x - 2$ $\qquad (1)$.

Mặt khác

$$S_{ABC} = \frac{1}{2}\bigl|\overrightarrow{AB} \wedge \overrightarrow{AC}\bigr| = \frac{1}{2}\sqrt{4x^2 + (x+y+2)^2 + (-x+y+2)^2} = \sqrt{14}$$

$$\iff 4x^2 + (x+y+2)^2 + (-x+y+2)^2 = 56. \tag{2}$$

Giải hệ $(1), (2)$ được $(x; y) = (2; 2)$ hoặc $(-2; -6)$. Vậy $C_1(2; 2; -7)$ và $C_2(-2; -6; 9)$. $\blacksquare$

**Thí dụ 7.** *Cho mặt cầu $(S): x^2 + y^2 + z^2 - 4x - 4y - 4z = 0$ và điểm $A(4; 4; 0)$. Tìm điểm $B \in (S)$ sao cho tam giác $OAB$ đều.*

**Lời giải.** Giả sử $B(a; b; c)$. Vì $B \in (S)$ và $\triangle OAB$ đều nên

$$\begin{cases} a^2 + b^2 + c^2 - 4a - 4b - 4c = 0, \\ OA^2 = OB^2, \\ OA^2 = AB^2 \end{cases} \iff \begin{cases} a^2 + b^2 + c^2 - 4a - 4b - 4c = 0, \\ a^2 + b^2 + c^2 = 32, \\ (4-a)^2 + (4-b)^2 + c^2 = 32. \end{cases}$$

Giải hệ thu được $(a; b; c) = (0; 4; 4)$ hoặc $(4; 0; 4)$. Vậy $B(0; 4; 4)$ hoặc $B(4; 0; 4)$. $\blacksquare$

### Bài tập

1. Cho $A(6; 0; 0)$, $B(0; 3; 0)$ và $(P): x + 2y - 3z - 6 = 0$. Tìm $C \in (P)$ sao cho $\triangle ABC$ vuông cân tại $A$.
2. Cho $(P): -x + 2y - 2z + 10 = 0$, $B(1; 2; -1)$, $C(3; 0; 5)$. Tìm $A \in (P)$ sao cho $\triangle ABC$ cân tại $A$ và có diện tích $11\sqrt{2}$.
3. Cho $A(2; -1; 1)$, $B(1; 0; 1)$, $C(1; 2; -3)$ và $d: \dfrac{x-1}{2} = \dfrac{y-2}{-1} = \dfrac{z}{1}$. Tìm $M \in d$ sao cho $d(M, (ABC)) = 1$.
4. Cho $A(2; 2; 0)$, $B(1; 0; -1)$ và $(P): 3x + 2y - z - 6 = 0$. Tìm $C$ sao cho $OC = BC$ và $AC \perp (P)$.
5. Cho $A(5; 6; 11)$, $B(-1; 3; 14)$ và $d: \dfrac{x}{1} = \dfrac{y-1}{-2} = \dfrac{z-1}{1}$. Tìm $M \in d$ sao cho $\triangle MAB$ có diện tích nhỏ nhất.
