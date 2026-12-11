---
layout: thtt_article
title: "Một số dạng toán cực trị hình học"
slug: "05-mot-so-dang-toan-cuc-tri-hinh-hoc"
section: "Chuẩn bị thi vào Đại học"
author: "Hoàng Đức Nguyên (GV khối THPT chuyên, ĐHSP Hà Nội)"
issue: 380
month: "02"
year: 2009
magazine_pages: "6–7, 13"
pages: "6–7, 13"
lang: vi
permalink: /thtt/380/05-mot-so-dang-toan-cuc-tri-hinh-hoc/
---

Các bài toán cực trị trong không gian $Oxyz$ xuất hiện ngày càng nhiều trong các đề thi tuyển sinh Đại học, Cao đẳng. Dưới đây là một hệ thống bài toán cực trị điển hình kèm lời giải chi tiết *(xem thêm THTT số 366, tháng 12/2007)*.

### I. Bài toán

Trong không gian với hệ tọa độ Descartes vuông góc $Oxyz$, cho hai điểm $A(1; 4; 2)$, $B(-1; 2; 4)$ và đường thẳng

$$d : \frac{x - 1}{-1} = \frac{y + 2}{1} = \frac{z}{2}.$$

1. Tìm tọa độ điểm $M \in d$ sao cho:
   - a) $\bigl|\overrightarrow{MA} + \overrightarrow{MB}\bigr|$ nhỏ nhất;
   - b) $MA^2 + MB^2$ nhỏ nhất;
   - c) $MA + MB$ nhỏ nhất;
   - d) Diện tích tam giác $AMB$ nhỏ nhất.
2. Viết phương trình mặt phẳng $(P)$ chứa $d$ sao cho khoảng cách từ $A$ đến $(P)$ là lớn nhất.
3. Viết phương trình mặt phẳng $(Q)$ chứa $d$ và tạo với mặt phẳng $(xOy)$ một góc nhỏ nhất.
4. Viết phương trình mặt phẳng $(R)$ chứa $d$ và tạo với trục $Oy$ góc lớn nhất.
5. Trong số các đường thẳng đi qua $A$ và cắt $d$, viết phương trình các đường thẳng sao cho khoảng cách từ $B$ đến nó là lớn nhất, nhỏ nhất.
6. Cho đường thẳng $d_1 : \dfrac{x - 1}{2} = \dfrac{y + 1}{1} = \dfrac{z - 1}{1}$. Trong số các đường thẳng đi qua $A$ và cắt $d$, viết phương trình đường thẳng sao cho khoảng cách giữa nó và $d_1$ là lớn nhất.

### Lời giải

**1)** Gọi $M(1 - t; -2 + t; 2t) \in d$.

- **a)** $\overrightarrow{MA} = (t; 6 - t; 2 - 2t)$, $\overrightarrow{MB} = (-2 + t; 4 - t; 4 - 2t)$, suy ra $\overrightarrow{MA} + \overrightarrow{MB} = (-2 + 2t; 10 - 2t; 6 - 4t)$. Do đó:
  $$\bigl|\overrightarrow{MA} + \overrightarrow{MB}\bigr| = \sqrt{24t^2 - 96t + 140} = \sqrt{24(t - 2)^2 + 44}.$$
  Đạt nhỏ nhất khi $t = 2$, tức $M(-1; 0; 4)$.

- **b)** Ta có $MA^2 + MB^2 = 12t^2 - 48t + 76 = 12(t - 2)^2 + 28$, đạt nhỏ nhất khi $t = 2$, tức $M(-1; 0; 4)$.

- **c)** Xem Tạp chí THTT số 366, tháng 12/2007.

- **d)** Với $\overrightarrow{AM} = (-t; -6 + t; -2 + 2t)$ và $\overrightarrow{AB} = (-2; -2; 2)$, ta có $\bigl[\overrightarrow{AM}; \overrightarrow{AB}\bigr] = (6t - 16; -2t + 4; 4t - 12)$. Suy ra:
  $$S_{AMB} = \frac{1}{2}\bigl|\bigl[\overrightarrow{AM}; \overrightarrow{AB}\bigr]\bigr| = \frac{1}{2}\sqrt{56t^2 - 304t + 416}.$$
  Tam thức đạt cực tiểu tại $t = \dfrac{304}{112} = \dfrac{19}{7}$, cho $M\left(-\dfrac{12}{7}; \dfrac{5}{7}; \dfrac{38}{7}\right)$.

**2)** Đường thẳng $d$ là giao tuyến của hai mặt phẳng $x + y + 1 = 0$ và $2y - z + 4 = 0$, nên mọi mặt phẳng $(P)$ chứa $d$ đều có dạng $a(x + y + 1) + b(2y - z + 4) = 0$ ($a^2 + b^2 \ne 0$).
- Nếu $a = 0$: $(P): 2y - z + 4 = 0$, cho $d(A; (P)) = \dfrac{10}{\sqrt{5}} = 2\sqrt{5}$.
- Nếu $a \ne 0$, chọn $a = 1$: $(P): x + (1 + 2b)y - bz + 1 + 4b = 0$, cho $d(A; (P)) = \dfrac{|10b + 6|}{\sqrt{5b^2 + 4b + 2}}$.
  Khảo sát $f(b) = \dfrac{(5b + 3)^2}{5b^2 + 4b + 2}$ có $f'(b) = \dfrac{-50b^2 + 10b + 24}{(5b^2 + 4b + 2)^2} = 0 \Leftrightarrow b = \dfrac{4}{5}$ hoặc $b = -\dfrac{3}{5}$. Ta có $f\left(\dfrac{4}{5}\right) = \dfrac{35}{6}$, $f\left(-\dfrac{3}{5}\right) = 0$, $\lim_{b \to \pm\infty} f(b) = 5$.
So sánh hai trường hợp, $d(A; (P))$ lớn nhất bằng $2\sqrt{\dfrac{35}{6}}$ tại $b = \dfrac{4}{5}$, tương ứng $(P): 5x + 13y - 4z + 21 = 0$.

**3)** Gọi $\alpha$ là góc giữa $(Q)$ chứa $d$ và $(xOy): z = 0$.
- Nếu $a = 0$: $(Q): 2y - z + 4 = 0 \Rightarrow \cos\alpha = \dfrac{1}{\sqrt{5}}$.
- Nếu $a = 1$: $\cos\alpha = \dfrac{|b|}{\sqrt{5b^2 + 4b + 2}}$. Xét $g(b) = \dfrac{b^2}{5b^2 + 4b + 2}$ có $g'(b) = 0 \Leftrightarrow b = 0$ hoặc $b = -1$, với $g(-1) = \dfrac{1}{3}$, $\lim_{b \to \pm\infty} g(b) = \dfrac{1}{5}$.
Vậy $\alpha$ nhỏ nhất ($\cos\alpha = \dfrac{1}{\sqrt{3}}$) khi $b = -1$, tức $(Q): x - y + z - 3 = 0$.

**4)** Gọi $\beta$ là góc giữa $(R)$ chứa $d$ và trục $Oy$ (vectơ chỉ phương $\vec{v} = (0; 1; 0)$).
- Nếu $a = 0$: $(R): 2y - z + 4 = 0 \Rightarrow \sin\beta = \dfrac{2}{\sqrt{5}}$.
- Nếu $a = 1$: $\sin\beta = \dfrac{|1 + 2b|}{\sqrt{5b^2 + 4b + 2}}$. Xét $h(b) = \dfrac{(1 + 2b)^2}{5b^2 + 4b + 2}$ có $h'(b) = \dfrac{-4b^2 + 6b + 4}{(5b^2 + 4b + 2)^2} = 0 \Leftrightarrow b = 2$ hoặc $b = -\dfrac{1}{2}$, với $h(2) = \dfrac{5}{6}$, $h\left(-\dfrac{1}{2}\right) = 0$, $\lim_{b \to \pm\infty} h(b) = \dfrac{4}{5}$.
Do đó $\sin\beta$ lớn nhất bằng $\sqrt{\dfrac{5}{6}}$ tại $b = 2$, ứng với $(R): x + 5y - 2z + 9 = 0$.

**5)** Giả sử $d_2$ qua $A$ và cắt $d$ tại $M(1 - t; -2 + t; 2t)$. Khi đó:

$$d(B; d_2) = \frac{\bigl|\bigl[\overrightarrow{AM}; \overrightarrow{AB}\bigr]\bigr|}{\bigl|\overrightarrow{AM}\bigr|} = \sqrt{\frac{28t^2 - 152t + 208}{3t^2 - 10t + 20}}.$$

Xét $u(t) = \dfrac{28t^2 - 152t + 208}{3t^2 - 10t + 20}$, có $u'(t) = \dfrac{16(11t^2 - 8t - 60)}{(3t^2 - 10t + 20)^2} = 0 \Leftrightarrow t = -2$ hoặc $t = \dfrac{30}{11}$. Ta tính được $u(-2) = 48$, $u\left(\dfrac{30}{11}\right) = \dfrac{4}{35}$ và $\lim_{t \to \pm\infty} u(t) = \dfrac{28}{3}$.

Vậy khoảng cách từ $B$ đến $d_2$ lớn nhất bằng $\sqrt{48} = 4\sqrt{3}$ khi $t = -2$, và nhỏ nhất bằng $\sqrt{\dfrac{4}{35}}$ khi $t = \dfrac{30}{11}$. Hai đường thẳng tương ứng là:

$$d_2 : \frac{x - 1}{1} = \frac{y - 4}{-4} = \frac{z - 2}{-3} \qquad \text{và} \qquad d_2 : \frac{x - 1}{15} = \frac{y - 4}{18} = \frac{z - 2}{-19}.$$

**6)** Dành cho bạn đọc tự giải như bài tập.

### II. Một số bài tập tự luyện

**Bài 1** *(Đề thi ĐH–CĐ khối A, 2008).* Trong không gian $Oxyz$, cho điểm $A(2; 3; 5)$ và đường thẳng $d : \dfrac{x - 1}{2} = \dfrac{y}{1} = \dfrac{z - 2}{2}$.
- a) Tìm tọa độ hình chiếu vuông góc của $A$ trên $d$.
- b) Viết phương trình mặt phẳng $(P)$ chứa $d$ sao cho khoảng cách từ $A$ đến $(P)$ lớn nhất.

**Bài 2** *(ĐH An Giang, khối B, 2001).* Cho hình lập phương $ABCD.A'B'C'D'$ cạnh bằng $1$, gắn hệ trục $Oxyz$ với $A(0; 0; 0)$, $B(1; 0; 0)$, $D(0; 1; 0)$, $A'(0; 0; 1)$.
- a) Viết phương trình chùm mặt phẳng chứa đường thẳng $CD'$.
- b) Gọi $\alpha$ là góc giữa mặt phẳng $(P)$ bất kì chứa $CD'$ và mặt phẳng $BB'D'D$. Tìm giá trị nhỏ nhất của $\alpha$.
