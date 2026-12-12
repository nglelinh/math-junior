---
layout: thtt_article
title: "Bài toán viết phương trình mặt phẳng và phương trình đường thẳng trong không gian"
slug: "05-bai-toan-viet-phuong-trinh-mat-phang-va-duong-thang-trong-khong-gian"
section: "Chuẩn bị thi vào đại học"
author: "Hà Văn Thắng (GV THPT Ngô Sĩ Liên, Bắc Giang)"
issue: 417
month: "03"
year: 2012
magazine_pages: "5–8"
pages: "5–8"
lang: vi
permalink: /thtt/417/05-bai-toan-viet-phuong-trinh-mat-phang-va-duong-thang-trong-khong-gian/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/417/photos/header-chuan-bi-dh.webp' | relative_url }}" alt="Chuẩn bị cho kì thi tốt nghiệp THPT và thi vào Đại học">
</figure>

Để tiện trình bày ta quy ước cách viết: $\overrightarrow{u_\Delta}$ là vectơ chỉ phương (VTCP) của đường thẳng $\Delta$; $\overrightarrow{n_\alpha}$ là vectơ pháp tuyến (VTPT) của mặt phẳng $(\alpha)$. Các thí dụ, bài tập trong bài viết này đều xét trong hệ trục tọa độ Descartes vuông góc $Oxyz$. Chúng ta bắt đầu bằng mối liên hệ giữa quan hệ hình học và quan hệ vectơ sau đây:

1) $a \parallel b \Rightarrow \overrightarrow{u_a}; \overrightarrow{u_b}$ cùng phương.
2) $\left[\begin{aligned} a &\parallel (\alpha) \\ a &\subset (\alpha) \end{aligned}\right. \Rightarrow \overrightarrow{u_a} \perp \overrightarrow{n_\alpha}$.
3) $(\alpha) \parallel (\beta) \Rightarrow \overrightarrow{n_\alpha}$ và $\overrightarrow{n_\beta}$ cùng phương.
4) $a \perp b \Rightarrow \overrightarrow{u_a} \perp \overrightarrow{u_b}$.
5) $a \perp (\alpha) \Rightarrow \overrightarrow{u_a}$ và $\overrightarrow{n_\alpha}$ cùng phương.
6) $(\alpha) \perp (\beta) \Rightarrow \overrightarrow{n_\alpha} \perp \overrightarrow{n_\beta}$.

---

## I. VIẾT PHƯƠNG TRÌNH MẶT PHẲNG

### DẠNG 1. Viết phương trình mặt phẳng $(\alpha)$ đi qua điểm $M$, $\overrightarrow{n_\alpha} \perp \overrightarrow{a}$; $\overrightarrow{n_\alpha} \perp \overrightarrow{b}$ ($\overrightarrow{a}$ và $\overrightarrow{b}$ không cùng phương)

**Cách giải.** Đưa về viết phương trình (PT) mặt phẳng $(\alpha)$ đi qua $M$ và có VTPT $\overrightarrow{n_\alpha} = \left[\overrightarrow{u_a}, \overrightarrow{u_b}\right]$.

**Thí dụ 1.** *Cho mặt phẳng $(P): x + y + z - 1 = 0$; $(Q): x - y - z - 2 = 0$, các đường thẳng*

$$a: \frac{x - 1}{1} = \frac{y + 2}{1} = \frac{z - 3}{2}; \quad b: \frac{x + 1}{1} = \frac{y - 1}{1} = \frac{z}{2}; \quad c: \frac{x - 1}{1} = \frac{y}{2} = \frac{z}{3}$$

*và điểm $M(1; 2; 1)$. Viết phương trình mặt phẳng $(\alpha)$:*
a) *Qua điểm $M$, vuông góc với $(P)$ và $(Q)$.*
b) *Qua điểm $M$, vuông góc với $(P)$ và song song với $a$.*
c) *Qua điểm $M$, song song với $a$ và $c$.*
d) *Chứa điểm $M$ và đường thẳng $b$.*
e) *Chứa hai đường thẳng song song $a$ và $b$.*

**Hướng dẫn giải.**

a) $\begin{cases} (\alpha) \perp (P) \\ (\alpha) \perp (Q) \end{cases} \Rightarrow \begin{cases} \overrightarrow{n_\alpha} \perp \overrightarrow{n_P} \\ \overrightarrow{n_\alpha} \perp \overrightarrow{n_Q}. \end{cases}$ Chọn $\overrightarrow{n_\alpha} = [\overrightarrow{n_P}; \overrightarrow{n_Q}] = (0; 2; -2)$ suy ra PT của $(\alpha): y - z - 1 = 0$.

b) $\begin{cases} (\alpha) \perp (P) \\ (\alpha) \parallel a \end{cases} \Rightarrow \begin{cases} \overrightarrow{n_\alpha} \perp \overrightarrow{n_P} \\ \overrightarrow{n_\alpha} \perp \overrightarrow{u_a}. \end{cases}$ Chọn $\overrightarrow{n_\alpha} = [\overrightarrow{n_P}; \overrightarrow{u_a}] = (1; -1; 0)$ suy ra PT của $(\alpha): x - y + 1 = 0$.

c) $\begin{cases} (\alpha) \parallel a \\ (\alpha) \parallel c \end{cases} \Rightarrow \begin{cases} \overrightarrow{n_\alpha} \perp \overrightarrow{u_a} \\ \overrightarrow{n_\alpha} \perp \overrightarrow{u_c}. \end{cases}$ Chọn $\overrightarrow{n_\alpha} = [\overrightarrow{u_a}; \overrightarrow{u_c}] = (-1; -1; 1)$ suy ra PT của $(\alpha): -x - y + z + 2 = 0$.

d) Lấy $B(-1; 1; 0) \in b$. Ta có $\begin{cases} (\alpha) \supset BM \\ (\alpha) \supset b \end{cases} \Rightarrow \begin{cases} \overrightarrow{n_\alpha} \perp \overrightarrow{BM} \\ \overrightarrow{n_\alpha} \perp \overrightarrow{u_b}. \end{cases}$ Chọn $\overrightarrow{n_\alpha} = [\overrightarrow{BM}; \overrightarrow{u_b}]$ suy ra PT của mặt phẳng $(\alpha): x - 3y + z + 4 = 0$.

e) Lấy $A(1; -2; 3) \in a$; $B(-1; 1; 0) \in b$. Ta có $\begin{cases} (\alpha) \supset AB \\ (\alpha) \supset b \end{cases} \Rightarrow \begin{cases} \overrightarrow{n_\alpha} \perp \overrightarrow{AB} \\ \overrightarrow{n_\alpha} \perp \overrightarrow{u_b}. \end{cases}$ Chọn $\overrightarrow{n_\alpha} = [\overrightarrow{AB}; \overrightarrow{u_b}] = (9; 1; -5)$ ta được PT của mặt phẳng $(\alpha): 9x + y - 5z + 8 = 0$. $\blacksquare$

**Thí dụ 2.** *Viết phương trình mặt phẳng $(P)$ đi qua hai điểm $A(1; 1; 1)$, $B(0; 2; 2)$ đồng thời $(P)$ cắt các trục $Ox, Oy$ lần lượt tại hai điểm $M, N$ ($M, N$ không trùng $O$) sao cho $OM = 2ON$.*

**Hướng dẫn giải.** Từ $M \in Ox, N \in Oy$ suy ra $M(m; 0; 0)$, $N(0; n; 0)$ ($m, n \neq 0$). Do $OM = 2ON$ nên $|m| = 2|n|$ suy ra $m = 2n$ hoặc $m = -2n$.
- Với $m = 2n$ suy ra $\overrightarrow{MN}(-2n; n; 0) = n(-2; 1; 0)$. Đặt $\overrightarrow{u_1} = (-2; 1; 0)$. Từ $\begin{cases} (P) \supset MN \\ (P) \supset AB \end{cases} \Rightarrow \begin{cases} \overrightarrow{n_P} \perp \overrightarrow{u_1} \\ \overrightarrow{n_P} \perp \overrightarrow{AB}. \end{cases}$ Chọn $\overrightarrow{n_P} = [\overrightarrow{u_1}; \overrightarrow{AB}] = (1; 2; -1)$ suy ra PT của $(P): x + 2y - z - 2 = 0$.
- Với $m = -2n$ suy ra $\overrightarrow{MN}(2n; n; 0) = n(2; 1; 0)$. Đặt $\overrightarrow{u_2} = (2; 1; 0)$. Ta thấy $\begin{cases} (P) \supset MN \\ (P) \supset AB \end{cases} \Rightarrow \begin{cases} \overrightarrow{n_P} \perp \overrightarrow{u_2} \\ \overrightarrow{n_P} \perp \overrightarrow{AB}. \end{cases}$ Chọn $\overrightarrow{n_P} = [\overrightarrow{u_2}; \overrightarrow{AB}] = (1; -2; 3)$ suy ra PT của mặt phẳng $(P): x - 2y + 3z - 2 = 0$. $\blacksquare$

---

### DẠNG 2. Viết phương trình mặt phẳng $(\alpha)$ khi biết trước (hoặc tìm được) vectơ pháp tuyến

**Cách giải.** Với $\overrightarrow{n_\alpha}(a; b; c)$ ($a^2 + b^2 + c^2 \neq 0$) thì PT $(\alpha)$ có dạng $ax + by + cz + d = 0$. Như vậy, muốn viết PT của $(\alpha)$ ta cần đi tìm $d$.

**Thí dụ 3.** *Cho ba mặt phẳng có phương trình $(P): x + 2y + 2z - 1 = 0$; $(Q): x + 2y + 2z + 3 = 0$; $(R): x + 2y - z - 3 = 0$ và mặt cầu $(S)$ có PT $x^2 + y^2 + z^2 - 2x - 4y - 2z - 3 = 0$. Viết phương trình mặt phẳng $(\alpha)$:*
a) *Song song với $(P)$ và cách gốc tọa độ $O$ một khoảng là $3$.*
b) *Song song với $(P)$ đồng thời khoảng cách giữa $(\alpha)$ và $(P)$ bằng hai lần khoảng cách giữa $(\alpha)$ và $(Q)$.*
c) *Vuông góc với $(P)$ và $(R)$ đồng thời tiếp xúc với mặt cầu $(S)$.*

**Hướng dẫn giải.**

a) Từ $(\alpha) \parallel (P)$ suy ra PT $(\alpha)$ có dạng $x + 2y + 2z + d = 0$ ($d \neq -1$). Do $d(O; (\alpha)) = 3 \Leftrightarrow \dfrac{|d|}{3} = 3 \Leftrightarrow d = \pm 9$, từ đó ta có PT của $(\alpha): x + 2y + 2z + 9 = 0$ hoặc $x + 2y + 2z - 9 = 0$.

b) Vì $(\alpha) \parallel (P)$ và $(\alpha) \parallel (Q)$ nên $(\alpha)$ có PT $x + 2y + 2z + d = 0$ ($d \neq -1; d \neq 3$). Ta lại có

$$d((\alpha); (P)) = 2d((\alpha); (Q)) \Leftrightarrow \frac{|d + 1|}{3} = \frac{2|d - 3|}{3} \Leftrightarrow d = 7 \text{ hoặc } d = \frac{5}{3} \quad (\text{thỏa mãn điều kiện}).$$

Từ đó PT của $(\alpha)$ là $x + 2y + 2z + 7 = 0$ hoặc $x + 2y + 2z + \dfrac{5}{3} = 0$.

c) Chọn $\overrightarrow{n_\alpha} = [\overrightarrow{n_P}; \overrightarrow{n_R}]$. Tương tự trên có PT $(\alpha): 2x - y + 3\sqrt{5} = 0$ hoặc $2x - y - 3\sqrt{5} = 0$. $\blacksquare$

---

### DẠNG 3. Viết phương trình mặt phẳng chắn

**Cách giải.** Nếu mặt phẳng $(P)$ cắt các trục tọa độ tại các điểm $A(a; 0; 0)$, $B(0; b; 0)$, $C(0; 0; c)$ ($a, b, c \neq 0$) thì PT mặt phẳng $(P)$ có dạng $\dfrac{x}{a} + \dfrac{y}{b} + \dfrac{z}{c} = 1$. Như vậy, để viết PT mặt phẳng $(P)$ ta đi tìm $a, b, c$.

**Thí dụ 4.** *Cho điểm $M(1; 2; 3)$, $N(1; 1; 1)$. Viết phương trình mặt phẳng $(P)$ cắt các trục $Ox, Oy, Oz$ lần lượt tại các điểm $A, B, C$ ($A, B, C$ không trùng với $O$) thỏa mãn:*
a) *Tam giác $ABC$ nhận $M$ là trọng tâm.*
b) *Tam giác $ABC$ nhận $M$ là trực tâm.*
c) *Tam giác $ABC$ nhận $N$ là tâm đường tròn ngoại tiếp.*
d) *$(P)$ đi qua $M$ sao cho $S = \dfrac{1}{OA^2} + \dfrac{1}{OB^2} + \dfrac{1}{OC^2}$ nhỏ nhất.*
e) *$(P)$ đi qua $M$ sao cho $T = \dfrac{1}{OA^2} + \dfrac{4}{OB^2} + \dfrac{9}{OC^2}$ nhỏ nhất.*

**Hướng dẫn giải.** Giả sử $A(a; 0; 0)$, $B(0; b; 0)$, $C(0; 0; c)$ suy ra PT $(P)$ có dạng $\dfrac{x}{a} + \dfrac{y}{b} + \dfrac{z}{c} = 1$.

a) $M$ là trọng tâm tam giác $ABC$ nên $a = 3$; $b = 6$; $c = 9$. PT mặt phẳng $(P)$ là $\dfrac{x}{3} + \dfrac{y}{6} + \dfrac{z}{9} = 1$.

b)

$$\begin{cases} M \in (P) \\ \overrightarrow{MA} \perp \overrightarrow{BC} \\ \overrightarrow{MB} \perp \overrightarrow{AC} \end{cases} \Leftrightarrow \begin{cases} \dfrac{1}{a} + \dfrac{2}{b} + \dfrac{3}{c} = 1 \\[4pt] \dfrac{3}{b} - \dfrac{2}{c} = 0 \\[4pt] \dfrac{3}{a} - \dfrac{1}{c} = 0 \end{cases} \Leftrightarrow \begin{cases} \dfrac{1}{a} = \dfrac{1}{14} \\[4pt] \dfrac{1}{b} = \dfrac{1}{7} \\[4pt] \dfrac{1}{c} = \dfrac{3}{14}. \end{cases}$$

Từ đó ta có PT của $(P): x + 2y + 3z - 14 = 0$.
*Lưu ý.* Ta có thể chứng minh $OM$ vuông góc với mặt phẳng $(P)$ từ đó viết được PT của $(P)$.

c)

$$\begin{cases} N \in (P) \\ NA = NB \\ NA = NC \end{cases} \Leftrightarrow \begin{cases} \dfrac{1}{a} + \dfrac{1}{b} + \dfrac{1}{c} = 1 \\ |a - 1| = |b - 1| \\ |a - 1| = |c - 1| \end{cases} \Leftrightarrow a = b = c = 3,$$

từ đó có PT của mặt phẳng $(P): x + y + z = 3$.

d) Do $M \in (P)$ nên $\dfrac{1}{a} + \dfrac{2}{b} + \dfrac{3}{c} = 1$. Theo bất đẳng thức Bunyakovsky có

$$1 = \frac{1}{a} + \frac{2}{b} + \frac{3}{c} \le \sqrt{(1^2 + 2^2 + 3^2)\left(\frac{1}{a^2} + \frac{1}{b^2} + \frac{1}{c^2}\right)}.$$

Suy ra $S = \dfrac{1}{a^2} + \dfrac{1}{b^2} + \dfrac{1}{c^2} \ge \dfrac{1}{14}$. Đẳng thức xảy ra khi và chỉ khi $a = 14$; $b = 7$; $c = \dfrac{14}{3}$, suy ra PT mặt phẳng $(P): x + 2y + 3z - 14 = 0$.

e) Theo bất đẳng thức Bunyakovsky ta có

$$1 = \frac{1}{a} + \frac{2}{b} + \frac{3}{c} \le \sqrt{(1^2 + 1^2 + 1^2)\left(\frac{1}{a^2} + \frac{4}{b^2} + \frac{9}{c^2}\right)}.$$

Suy ra $T = \dfrac{1}{a^2} + \dfrac{4}{b^2} + \dfrac{9}{c^2} \ge \dfrac{1}{3}$. Đẳng thức xảy ra khi và chỉ khi $a = 3$; $b = 6$; $c = 9$ nên PT mặt phẳng $(P): \dfrac{x}{3} + \dfrac{y}{6} + \dfrac{z}{9} = 1$. $\blacksquare$

**Thí dụ 5.** *Cho $A(2; 0; 0)$, $M(1; 1; 1)$. Viết phương trình mặt phẳng $(P)$ đi qua $A$ và $M$ sao cho $(P)$ cắt trục $Oy, Oz$ lần lượt tại hai điểm $B, C$ thỏa mãn:*
a) *Diện tích của tam giác $ABC$ bằng $4\sqrt{6}$.*
b) *Thể tích của khối chóp $OABC$ bằng $\dfrac{16}{3}$.*

**Hướng dẫn giải.** Giả sử $B(0; b; 0)$, $C(0; 0; c)$. Khi đó PT $(P)$ có dạng $\dfrac{x}{2} + \dfrac{y}{b} + \dfrac{z}{c} = 1$.

a) Ta có

$$\begin{cases} M \in (P) \\[4pt] S_{ABC} = \dfrac{1}{2}\left|\left[\overrightarrow{AB}; \overrightarrow{AC}\right]\right| = \dfrac{1}{2}\sqrt{AB^2 \cdot AC^2 - \left(\overrightarrow{AB} \cdot \overrightarrow{AC}\right)^2} = 4\sqrt{6} \end{cases}$$

$$\Leftrightarrow \begin{cases} bc = 2(b + c) \\ (bc)^2 + 4(b^2 + c^2) - 384 = 0 \end{cases} \Leftrightarrow b = c = 4 \text{ hoặc } \begin{cases} b = 3 \pm \sqrt{21} \\ c = 3 \mp \sqrt{21}. \end{cases}$$

Suy ra có ba mặt phẳng thỏa mãn đề bài là:
- $(P_1): 2x + y + z - 4 = 0$.
- $(P_2): -6x + (3 - \sqrt{21})y + (3 + \sqrt{21})z + 12 = 0$.
- $(P_3): -6x + (3 + \sqrt{21})y + (3 - \sqrt{21})z + 12 = 0$.

b)

$$\begin{cases} M \in (P) \\[4pt] V_{O.ABC} = \dfrac{16}{3} \end{cases} \Leftrightarrow \begin{cases} bc = 2(b + c) \\ |bc| = 16 \end{cases} \Leftrightarrow b = c = 4 \text{ hoặc } \begin{cases} b = -4 \pm 4\sqrt{2} \\ c = -4 \mp 4\sqrt{2}. \end{cases}$$

Suy ra có ba mặt phẳng thỏa mãn đề bài là:
- $(P_1): 2x + y + z - 4 = 0$.
- $(P_2): 2x + (1 + \sqrt{2})y + (\sqrt{2} - 1)z - 4 = 0$.
- $(P_3): 2x + (\sqrt{2} - 1)y + (1 + \sqrt{2})z - 4 = 0$.

---

**Chú ý.** Để thiết lập PT mặt phẳng $(P)$ ta cũng có thể làm như sau:

Gọi $\overrightarrow{n_P}(a; b; c)$ (với $a^2 + b^2 + c^2 > 0$). Sau đó thiết lập hai PT ba ẩn là $a, b, c$. Lưu ý đây là bài toán tìm VTPT của một mặt phẳng nên không cần thiết lập đủ ba PT ba ẩn, ta chỉ cần tìm $a; b$ theo $c$ (hoặc tìm $b; c$ theo $a$ hoặc tìm $a; c$ theo $b$), sau đó ta có thể chọn một giá trị của $c$ để tìm ra $a$ và $b$. Chẳng hạn $\begin{cases} a = 2c \\ b = 3c \end{cases}$, khi đó $\overrightarrow{n_P} = (2c; 3c; c) = c(2; 3; 1)$. Như vậy với $c \neq 0$ tùy ý, mặt phẳng $(P)$ luôn có một VTPT là $\overrightarrow{n_P} = (2; 3; 1)$. $\blacksquare$

**Thí dụ 6.** *Cho tứ diện $ABCD$ có các đỉnh $A(1; 2; 3)$, $B(-2; 1; 5)$, $C(2; -1; 1)$ và $D(0; 3; 1)$. Viết phương trình mặt phẳng $(P)$ qua $A, B$ sao cho khoảng cách từ $C$ đến $(P)$ bằng hai lần khoảng cách từ $D$ đến $(P)$.*

**Hướng dẫn giải.** Giả sử $\overrightarrow{n_P} = (a; b; c)$, với $a^2 + b^2 + c^2 > 0$. Do $(P) \supset AB \Rightarrow \overrightarrow{n_P} \perp \overrightarrow{AB} \Rightarrow \overrightarrow{n_P} \cdot \overrightarrow{AB} = 0 \Rightarrow b = 2c - 3a$ $(1)$.

Ta có PT $(P): a(x - 1) + b(y - 2) + c(z - 3) = 0$. Mà $d(C; (P)) = 2d(D; (P)) \Leftrightarrow |a - 3b - 2c| = 2|-a + b - 2c|$ $(2)$.

Thế $(1)$ vào $(2)$ ta được $a = 4c$ hoặc $9a = 4c$.
- Với $a = 4c$, chọn $c = 1$ suy ra $a = 4$ và $b = -10$ nên PT $(P): 4x - 10y + z + 13 = 0$.
- Với $9a = 4c$, chọn $c = 9$ suy ra $a = 4$ và $b = 6$ nên PT $(P): 4x + 6y + 9z - 43 = 0$. $\blacksquare$

**Thí dụ 7.** *Viết phương trình mặt phẳng $(P)$ chứa đường thẳng $d: \dfrac{x - 1}{1} = \dfrac{y - 2}{1} = \dfrac{z - 3}{-1}$ đồng thời $(P)$ cách điểm $M(1; 0; 1)$ một khoảng:*
a) *$\sqrt{2}$.*
b) *Lớn nhất.*

**Hướng dẫn giải.** Giả sử $\overrightarrow{n_P} = (a; b; c)$, với $a^2 + b^2 + c^2 > 0$.
- Do $(P) \supset d \Rightarrow \overrightarrow{n_P} \perp \overrightarrow{u_d} \Rightarrow \overrightarrow{n_P} \cdot \overrightarrow{u_d} = 0 \Rightarrow c = a + b$ $(1)$.
- $N(1; 2; 3) \in d \subset (P)$ nên PT $(P)$ có dạng $a(x - 1) + b(y - 2) + c(z - 3) = 0$.
- $d(M; (P)) = \dfrac{|2b + 2c|}{\sqrt{a^2 + b^2 + c^2}}$ $(2)$.

Thế $(1)$ vào $(2)$ ta được

$$d(M; (P)) = \sqrt{\frac{2a^2 + 8ab + 8b^2}{a^2 + ab + b^2}}.$$

a) Từ giả thiết ta có

$$\frac{2a^2 + 8ab + 8b^2}{a^2 + ab + b^2} = 2 \Leftrightarrow \left[\begin{aligned} b &= 0 \\ a + b &= 0. \end{aligned}\right.$$

- Với $b = 0$, chọn $a = 1$ suy ra $c = 1$, từ đó ta có PT của $(P): x + z - 4 = 0$.
- Với $a + b = 0$, chọn $a = 1$ suy ra $b = -1$ và $c = 0$, ta có PT $(P): x - y + 1 = 0$.

b) Ta có $d^2(M; (P)) = \dfrac{2a^2 + 8ab + 8b^2}{a^2 + ab + b^2}$.
- Nếu $b = 0$ thì $d^2(M; (P)) = 2 \Rightarrow d(M; (P)) = \sqrt{2}$.
- Nếu $b \neq 0$ thì

$$d^2(M; (P)) = \frac{2a^2 + 8ab + 8b^2}{a^2 + ab + b^2} = \frac{2t^2 + 8t + 8}{t^2 + t + 1} \quad \left(\text{với } t = \frac{a}{b}\right).$$

Đặt $f(t) = \dfrac{2t^2 + 8t + 8}{t^2 + t + 1}$ thì $f'(t) = \dfrac{-6t^2 - 12t}{(t^2 + t + 1)^2} = 0 \Leftrightarrow t = 0 \text{ hoặc } t = -2$.

Ta có bảng biến thiên của $f(t)$:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/417/figures/bbt-vi-du-7.svg' | relative_url }}" alt="Bảng biến thiên của f(t) trong Thí dụ 7">
</figure>

Từ bảng biến thiên ta có $\max f(t) = 8$ khi $t = 0$ hay $a = 0$ suy ra $c = b$. Chọn $b = 1$ suy ra $c = 1$. Ta có phương trình $(P): y + z - 5 = 0$. $\blacksquare$

*(Kì sau đăng tiếp)*
