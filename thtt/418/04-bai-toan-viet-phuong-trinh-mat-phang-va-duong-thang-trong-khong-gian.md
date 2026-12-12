---
layout: thtt_article
title: "Bài toán viết phương trình mặt phẳng và phương trình đường thẳng trong không gian (Tiếp theo kì trước)"
slug: "04-bai-toan-viet-phuong-trinh-mat-phang-va-duong-thang-trong-khong-gian"
section: "Chuẩn bị thi vào đại học"
author: "Hà Văn Thắng (GV THPT Ngô Sĩ Liên, Bắc Giang)"
issue: 418
month: "04"
year: 2012
magazine_pages: "6–8"
pages: "6–8"
lang: vi
permalink: /thtt/418/04-bai-toan-viet-phuong-trinh-mat-phang-va-duong-thang-trong-khong-gian/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/418/photos/header-chuan-bi-thi-dai-hoc.webp' | relative_url }}" alt="Chuẩn bị cho kì thi tốt nghiệp THPT và thi vào Đại học">
</figure>

## II. Viết phương trình đường thẳng trong không gian

### Dạng 1. Viết phương trình đường thẳng $d$ qua điểm $M$, $\vec{u}_d \perp \vec{a};\, \vec{u}_d \perp \vec{b}$ ($\vec{a}$ và $\vec{b}$ không cùng phương)

**Cách giải.** Đưa về viết PT đường thẳng $d$ đi qua $M$ và có VTCP $\vec{u}_d = [\vec{a}, \vec{b}]$.

**Thí dụ 8.** *Cho hai mặt phẳng*

$$(P): x + y - z - 1 = 0;\quad (Q): 2x - y - z - 1 = 0$$

*và đường thẳng $d: x - 1 = \dfrac{y - 1}{2} = \dfrac{z - 1}{2}$. Viết phương trình đường thẳng $a$:*

a) *Đi qua điểm $O$, song song với hai mặt phẳng $(P)$ và $(Q)$.*
b) *Đi qua điểm $O$, song song với $(P)$ và vuông góc với đường thẳng $d$.*
c) *Là giao tuyến của hai mặt phẳng $(P)$ và $(Q)$.*
d) *Nằm trên $(P)$, cắt và vuông góc với đường thẳng $d$.*
e) *Nằm trên $(P)$, vuông góc với $d$ đồng thời cách giao điểm của $d$ và $(P)$ một khoảng là $\sqrt{78}$.*

**Hướng dẫn giải**

a) $\begin{cases} a \parallel (P) \\ a \parallel (Q) \end{cases} \Rightarrow \begin{cases} \vec{u}_a \perp \vec{n}_P \\ \vec{u}_a \perp \vec{n}_Q. \end{cases}$ Chọn $\vec{u}_a = [\vec{n}_P, \vec{n}_Q]$, suy ra PT của đường thẳng $a$ là $\dfrac{x}{2} = \dfrac{y}{1} = \dfrac{z}{3}$.

b) $\begin{cases} a \parallel (P) \\ a \perp d \end{cases} \Rightarrow \begin{cases} \vec{u}_a \perp \vec{n}_P \\ \vec{u}_a \perp \vec{u}_d. \end{cases}$ Chọn $\vec{u}_a = [\vec{n}_P, \vec{u}_d]$, suy ra PT của đường thẳng $a$ là $\dfrac{x}{4} = \dfrac{y}{-3} = \dfrac{z}{1}$.

c) $\begin{cases} a \subset (P) \\ a \subset (Q) \end{cases} \Rightarrow \begin{cases} \vec{u}_a \perp \vec{n}_P \\ \vec{u}_a \perp \vec{n}_Q. \end{cases}$ Chọn $\vec{u}_a = [\vec{n}_P, \vec{n}_Q]$. Điểm $M(0; 0; -1)$ thuộc cả hai mặt phẳng $(P)$ và $(Q)$ nên $M$ thuộc đường thẳng $a$. Từ đó PT của đường thẳng $a$ là $\dfrac{x}{2} = \dfrac{y}{1} = \dfrac{z+1}{3}$.

d) $\begin{cases} a \subset (P) \\ a \perp d \end{cases} \Rightarrow \begin{cases} \vec{u}_a \perp \vec{n}_P \\ \vec{u}_a \perp \vec{u}_d. \end{cases}$ Chọn $\vec{u}_a = [\vec{n}_P, \vec{u}_d]$. Gọi $M = d \cap a \Rightarrow M = d \cap (P) \Rightarrow M(1; 1; 1)$. Từ đó ta có PT của $a$ là $\dfrac{x-1}{4} = \dfrac{y-1}{-3} = \dfrac{z-1}{1}$.

e) $\begin{cases} a \subset (P) \\ a \perp d \end{cases} \Rightarrow \begin{cases} \vec{u}_a \perp \vec{n}_P \\ \vec{u}_a \perp \vec{u}_d. \end{cases}$ Chọn $\vec{u}_a = [\vec{n}_P, \vec{u}_d] = (4; -3; 1)$.

Gọi $J$ là hình chiếu của $M$ trên $a$. Giả sử $J(a; b; c)$, ta có

$$\begin{cases} J \in (P) \\ \overrightarrow{MJ} \perp \vec{u}_a \\ MJ = \sqrt{78} \end{cases} \Leftrightarrow \begin{cases} a + b - c - 1 = 0 \\ 4a - 3b + c - 2 = 0 \\ (a-1)^2 + (b-1)^2 + (c-1)^2 = 78 \end{cases} \Leftrightarrow \begin{cases} b = \dfrac{5a - 3}{2} \\ c = \dfrac{7a - 5}{2} \\ (a-1)^2 + (b-1)^2 + (c-1)^2 = 78. \end{cases}$$

Tìm được $(a; b; c) = (3; 6; 8)$ và $(-1; -4; -6)$. Từ đó có hai đường thẳng thỏa mãn:

$$a_1: \dfrac{x-3}{4} = \dfrac{y-6}{-3} = \dfrac{z-8}{1};\qquad a_2: \dfrac{x+1}{4} = \dfrac{y+4}{-3} = \dfrac{z+6}{1}. \quad \square$$

### Dạng 2a, 2b, 2c

- **Dạng 2a.** Viết phương trình đường thẳng $d$ qua điểm $M$, $\vec{u}_d \perp \vec{a}$ và $d$ cắt đường thẳng $b$.
- **Dạng 2b.** Viết phương trình đường thẳng $d$ qua điểm $M$ và $d$ cắt hai đường thẳng $a, b$.
- **Dạng 2c.** Viết phương trình đường thẳng $d$ biết trước (hoặc tìm được) $\vec{u}_d$, $d$ cắt hai đường thẳng $a, b$.

**Cách giải.** Cách giải chung của các dạng toán trên là đi tìm tọa độ giao điểm của $d$ với các đường thẳng đã cho.

**Thí dụ 9.** *Cho điểm $M(1; 1; 1)$ và hai đường thẳng $a: \dfrac{x}{1} = \dfrac{y-1}{-2} = \dfrac{z-1}{1};\, b: \dfrac{x}{1} = \dfrac{y}{2} = \dfrac{z}{2}$. Viết phương trình đường thẳng $d$:*

a) *Đi qua điểm $M$ và cắt hai đường thẳng $a, b$.*
b) *Đi qua điểm $M$, vuông góc với $a$ và cắt $b$.*
c) *Vuông góc với mặt phẳng $(P): 3x - y + z - 1 = 0$, đồng thời cắt hai đường thẳng $a$ và $b$.*
d) *Là đường vuông góc chung của $a$ và $b$.*

**Hướng dẫn giải**

a) Giả sử $d$ cắt $a, b$ lần lượt tại $A, B$ suy ra $A(t; 1-2t; 1+t),\, B(k; 2k; 2k)$.

Do $M, A, B$ thẳng hàng nên tồn tại số thực $s$ sao cho $\overrightarrow{MA} = s\overrightarrow{MB}$, tức là

$$\begin{cases} t - 1 = s(k - 1) \\ -2t = s(2k - 1) \\ 1 + t = s(2k - 1) \end{cases} \Leftrightarrow \begin{cases} sk = 1 \\ s = 2 \\ t = 0 \end{cases} \Rightarrow \overrightarrow{MA}(-1; 0; 0).$$

Vậy PT của $d$ là $\begin{cases} x = 1 - t \\ y = 1 \\ z = 1 \end{cases}$ ($t \in \mathbb{R}$).

b) Gọi $B = d \cap b$ thì $B(k; 2k; 2k)$. Từ $\overrightarrow{MB} \perp \vec{u}_a \Rightarrow k = 0$. PT đường thẳng $d: \dfrac{x-1}{1} = \dfrac{y-1}{1} = \dfrac{z-1}{1}$.

c) Giả sử $d \cap a = A;\, d \cap b = B$ thì $A(t; 1-2t; 1+t);\, B(k; 2k; 2k) \Rightarrow \overrightarrow{AB}(k-t; 2k+2t-1; 2k-t-1)$.

Do $d \perp (P)$ nên $\vec{u}_d = \vec{n}_P = (3; -1; 1)$. Ta có

$$\overrightarrow{AB} = s\vec{u}_d \Leftrightarrow \begin{cases} k - t - 3s = 0 \\ 2k + 2t + s = 1 \\ 2k - t - s = 1 \end{cases} \Rightarrow k = \dfrac{7}{13},$$

nên $B\left(\dfrac{7}{13}; \dfrac{14}{13}; \dfrac{14}{13}\right)$. PT của $d$: $\begin{cases} x = \dfrac{7}{13} + 3t \\ y = \dfrac{14}{13} - t \\ z = \dfrac{14}{13} + t \end{cases}$ ($t \in \mathbb{R}$).

d) Do $\begin{cases} d \perp a \\ d \perp b \end{cases}$ nên $\vec{u}_d = [\vec{u}_a; \vec{u}_b] = (-6; -1; 4)$, tương tự phần c) ta có $B\left(\dfrac{23}{53}; \dfrac{46}{53}; \dfrac{46}{53}\right)$.

PT của $d$: $\begin{cases} x = \dfrac{23}{53} - 6t \\ y = \dfrac{46}{53} - t \\ z = \dfrac{46}{53} + 4t \end{cases}$ ($t \in \mathbb{R}$). $\square$

### Dạng 3a & 3b. Hình chiếu vuông góc và hình chiếu song song

- **Dạng 3a.** Cho đường thẳng $a$ không vuông góc với mặt phẳng $(P)$. Viết phương trình đường thẳng $a'$ là hình chiếu vuông góc của $a$ lên mặt phẳng $(P)$.
  *Cách giải.* Bước 1: Gọi $(Q)$ là mặt phẳng chứa $a$ và $(Q) \perp (P)$. Viết phương trình $(Q)$. Bước 2: Đường thẳng $a'$ là giao tuyến của $(P)$ và $(Q)$. Viết phương trình đường thẳng $a'$.

- **Dạng 3b.** Cho hai đường thẳng phân biệt $a$ và $b$ không song song với nhau. Viết phương trình đường thẳng $a'$ là hình chiếu song song của $a$ lên mặt phẳng $(P)$ với phương chiếu $b$.
  *Cách giải.* Bước 1: Gọi mặt phẳng $(Q) \supset a$ và $(Q)$ song song (hoặc chứa) $b$. Viết phương trình $(Q)$. Bước 2: $a'$ là giao tuyến của $(P)$ và $(Q)$. Viết phương trình đường thẳng $a'$.

**Thí dụ 10.** *Cho hai đường thẳng $a: \dfrac{x}{1} = \dfrac{y-1}{2} = \dfrac{z}{1};\, b: \dfrac{x-1}{2} = \dfrac{y}{2} = \dfrac{z-2}{1}$; mặt phẳng $(P): x - 2y - 2z - 1 = 0$. Viết phương trình đường thẳng $a'$ là:*

a) *Hình chiếu vuông góc của $a$ lên $(P)$.*
b) *Hình chiếu song song của $a$ lên $(P)$ với phương chiếu là đường thẳng $b$.*

**Hướng dẫn giải**

a) Gọi $\begin{cases} (Q) \supset a \\ (Q) \perp (P) \end{cases} \Rightarrow \begin{cases} \vec{n}_Q \perp \vec{u}_a \\ \vec{n}_Q \perp \vec{n}_P. \end{cases}$ Chọn $\vec{n}_Q = [\vec{u}_a; \vec{n}_P] = (-2; 3; -4)$, $M(0; 1; 0) \in (Q)$ suy ra PT của $(Q): 2x - 3y + 4z + 3 = 0$. Khi đó $a' = (P) \cap (Q)$ nên mọi điểm thuộc $a'$ có tọa độ thỏa mãn hệ

$$\begin{cases} x - 2y - 2z - 1 = 0 \\ 2x - 3y + 4z + 3 = 0. \end{cases}$$

Từ đó PT của $a'$ là $\begin{cases} x = -9 - 14t \\ y = -5 - 8t \\ z = t \end{cases}$ ($t \in \mathbb{R}$).

b) Gọi $\begin{cases} (R) \supset a \\ (R) \parallel b \end{cases} \Rightarrow \begin{cases} \vec{n}_R \perp \vec{u}_a \\ \vec{n}_R \perp \vec{u}_b. \end{cases}$ Chọn $\vec{n}_R = [\vec{u}_a; \vec{u}_b] = (0; 1; -2)$; $M(0; 1; 0) \in (R)$ suy ra PT của $(R)$ là $y - 2z - 1 = 0$. Từ $a' = (R) \cap (P)$, tương tự phần a) ta có PT đường thẳng $a'$:

$$\begin{cases} x = 3 + 6t \\ y = 1 + 2t \\ z = t \end{cases} \quad (t \in \mathbb{R}). \quad \square$$

*Chú ý.* Để thiết lập phương trình đường thẳng $d$ ta có thể tìm VTCP (tương tự như chú ý ở phần I).

**Thí dụ 11.** *Viết phương trình đường thẳng $\Delta$ qua $A(1; 1; 2)$ và vuông góc với $d: \dfrac{x-1}{2} = \dfrac{y-2}{1} = \dfrac{z}{2}$ đồng thời $\Delta$ tạo với trục $Oz$ một góc $\alpha$ sao cho:*

a) $\alpha = 45^\circ$.
b) $\alpha$ *nhỏ nhất.*

**Hướng dẫn giải**

Giả sử $\vec{u}_\Delta(a; b; c)$ ($a^2 + b^2 + c^2 > 0$). Do $\Delta \perp d$ nên $\vec{u}_\Delta \perp \vec{u}_d \Rightarrow b = -2a - 2c$ (1).

$$\cos(\widehat{\Delta; Oz}) = \dfrac{|c|}{\sqrt{a^2 + b^2 + c^2}} = \cos\alpha. \tag{2}$$

Thế (1) vào (2) được $\cos\alpha = \dfrac{|c|}{\sqrt{5a^2 + 8ac + 5c^2}}$.

a) Khi $\alpha = 45^\circ$ thì $\dfrac{1}{\sqrt{2}} = \dfrac{|c|}{\sqrt{5a^2 + 8ac + 5c^2}} \Leftrightarrow 5a^2 + 8ac + 3c^2 = 0 \Leftrightarrow \left[\begin{array}{l} a = -c \\ 5a = -3c. \end{array}\right.$

- Với $a = -c$, chọn $c = 1$ suy ra $a = -1; b = 0$. Từ đó PT $\Delta$: $\begin{cases} x = 1 - t \\ y = 1 \\ z = 2 + t \end{cases}$ ($t \in \mathbb{R}$).
- Với $5a = -3c$, chọn $c = 5$ suy ra $a = -3; b = -4$. Từ đó PT $\Delta$: $\dfrac{x-1}{-3} = \dfrac{y-1}{-4} = \dfrac{z-2}{5}$.

b) Ta có $\cos^2\alpha = \dfrac{c^2}{5a^2 + 8ac + 5c^2}$.

- Với $c = 0$ ta có $\alpha = 90^\circ$.
- Với $c \ne 0$, đặt $t = \dfrac{a}{c}$. Khi đó

$$\cos^2\alpha = \dfrac{1}{5t^2 + 8t + 5} = \dfrac{1}{5\left(t + \dfrac{4}{5}\right)^2 + \dfrac{9}{5}} \le \dfrac{5}{9}.$$

Với $0^\circ \le \alpha \le 90^\circ$ thì $\alpha$ nhỏ nhất $\Leftrightarrow \cos\alpha$ lớn nhất $\Leftrightarrow \cos^2\alpha$ lớn nhất $\Leftrightarrow t = \dfrac{-4}{5}$ hay $\dfrac{a}{c} = \dfrac{-4}{5}$. Chọn $c = 5 \Rightarrow a = -4;\, b = -2$. Suy ra PT

$$\Delta: \dfrac{x-1}{-4} = \dfrac{y-1}{-2} = \dfrac{z-2}{5}.$$

Khi đó $\alpha = \arccos\dfrac{\sqrt{5}}{3} \approx 41^\circ 48'$. $\square$

## Bài tập tự luyện

**1.** Cho hai đường thẳng $d: \dfrac{x-1}{1} = \dfrac{y-2}{1} = \dfrac{z-3}{-1}$ và $\Delta: \dfrac{x}{-2} = \dfrac{y-1}{1} = \dfrac{z+2}{-1}$. Viết phương trình mặt phẳng $(P)$ chứa đường thẳng $d$ đồng thời tạo với đường thẳng $\Delta$:

a) Một góc $30^\circ$;
b) Một góc nhỏ nhất.

**2.** Viết phương trình mặt phẳng $(P)$ qua điểm $A(1; 2; -1)$, song song với đường thẳng $d: \dfrac{x-2}{-1} = \dfrac{y}{1} = \dfrac{z+1}{1}$ đồng thời $(P)$ tạo với mặt phẳng $(Q): x - z - 1 = 0$ một góc $45^\circ$.

**3.** Lập phương trình đường thẳng $d$ qua $A(1; 0; 1)$, vuông góc với đường thẳng $\Delta: \dfrac{x-1}{1} = \dfrac{y+1}{2} = \dfrac{z-1}{-1}$ đồng thời $d$ cách gốc tọa độ $O$ một khoảng bằng $\sqrt{2}$.

**4.** Cho đường thẳng $a$ là giao tuyến của hai mặt phẳng: $(P): 2x - 3y + z - 1 = 0;\, (Q): x + y + z - 1 = 0$. Lập phương trình hình chiếu của $a$ lên mặt phẳng $(R): 2x - y - z = 0$.

**5.** Lập phương trình mặt phẳng:

a) Chứa hai đường thẳng song song $a: \dfrac{x-1}{1} = \dfrac{y}{2} = \dfrac{z-2}{1};\, b: \dfrac{x}{1} = \dfrac{y-3}{2} = \dfrac{z}{1}$.
b) Đi qua điểm $A(1; 2; 1)$ và chứa đường thẳng $a$.
c) Chứa đường thẳng $a$ và vuông góc với mặt phẳng có phương trình $x + y - z = 0$.
