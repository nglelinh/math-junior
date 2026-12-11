---
layout: thtt_article
title: "Một số dạng toán thường gặp về số phức"
slug: "04-mot-so-dang-toan-thuong-gap-ve-so-phuc"
section: "Chuẩn bị thi vào đại học"
author: "Nguyễn Anh Dũng (Hà Nội)"
issue: 407
month: "05"
year: 2011
magazine_pages: "5–7"
pages: "5–7"
lang: vi
permalink: /thtt/407/04-mot-so-dang-toan-thuong-gap-ve-so-phuc/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/407/photos/header-dh.webp' | relative_url }}" alt="Chuẩn bị cho kì thi tốt nghiệp THPT và thi vào Đại học">
</figure>

### Tóm tắt lí thuyết

- Một số phức là một biểu thức dạng $z = a + bi$, trong đó $a, b \in \mathbb{R}$; $i^2 = -1$.
- Môđun của số phức $z$ là $|z| = \sqrt{a^2 + b^2}$; Số phức liên hợp với $z$ là $\overline{z} = a - bi$.
- Các kết quả thường dùng: với $z_1, z_2 \in \mathbb{C}$

$$|z_1 + z_2| \le |z_1| + |z_2|; \quad |z_1 z_2| = |z_1||z_2|; \quad \left|\frac{z_1}{z_2}\right| = \frac{|z_1|}{|z_2|};$$

$$\overline{z_1 \pm z_2} = \overline{z_1} \pm \overline{z_2}; \quad \overline{z_1 z_2} = \overline{z_1} \cdot \overline{z_2}; \quad \overline{\left(\frac{z_1}{z_2}\right)} = \frac{\overline{z_1}}{\overline{z_2}}.$$

- Trên mặt phẳng tọa độ $Oxy$, số phức $z = a + bi$ có điểm biểu diễn $M(a; b)$ và vectơ tương ứng $\overrightarrow{OM} = (a; b)$.

Trong bài báo này, chúng tôi chỉ đề cập đến một số loại toán thường gặp đối với số phức dạng đại số và bỏ qua các phép biến đổi đơn giản.

### 1. Tìm tập hợp điểm biểu diễn của số phức

*Tìm tập hợp các điểm biểu diễn của số phức $z$ thỏa mãn một điều kiện cho trước.*

**Cách giải.** Giả sử $z = x + yi$; thay vào giả thiết, tìm được một hệ thức nào đó đối với $x$ và $y$. Từ đó suy ra tập hợp các điểm biểu diễn cần tìm.

**Thí dụ 1.** *Tìm tập hợp các điểm biểu diễn của số phức $z$ sao cho $u = \dfrac{z + 2 + 3i}{z - i}$ là một số thuần ảo.*

**Lời giải.** Giả sử $z = x + yi$ ($x, y \in \mathbb{R}$), khi đó

$$u = \frac{x + 2 + yi + 3i}{x + (y - 1)i} = \frac{(x + 2 + (y + 3)i)(x - (y - 1)i)}{x^2 + (y - 1)^2}.$$

Tử số bằng $x^2 + y^2 + 2x + 2y - 3 + 2(2x - y + 1)i$; $u$ là số thuần ảo khi và chỉ khi

$$\begin{cases} x^2 + y^2 + 2x + 2y - 3 = 0 \\ 2x - y + 1 \ne 0 \end{cases} \Leftrightarrow \begin{cases} (x + 1)^2 + (y + 1)^2 = 5 \\ (x; y) \ne (0; 1), \; (x; y) \ne (-2; -3). \end{cases}$$

Vậy tập hợp các điểm biểu diễn của $z$ là một đường tròn tâm $I(-1; -1)$, bán kính $\sqrt{5}$ khuyết hai điểm $(0; 1)$ và $(-2; -3)$. $\blacksquare$

*Lưu ý.* Số phức $z = a + bi$ là một số thực khi $b = 0$ và là số thuần ảo khi $a = 0$ và $b \ne 0$.

**Thí dụ 2.** *Tìm tập hợp các điểm biểu diễn của số phức $z$ thỏa mãn $\left|\dfrac{z + 2 - 3i}{\overline{z} - 4 + i}\right| = 1$.*

**Lời giải.** Giả sử $z = x + yi$, giả thiết tương đương với

$$|x + 2 + (y - 3)i| = |x - 4 - (y - 1)i| \Leftrightarrow (x + 2)^2 + (y - 3)^2 = (x - 4)^2 + (y - 1)^2 \Leftrightarrow 3x - y - 1 = 0.$$

Vậy tập hợp các điểm biểu diễn của $z$ là đường thẳng có PT $3x - y - 1 = 0$. $\blacksquare$

### 2. Tìm số phức có môđun lớn nhất, nhỏ nhất

*Tìm số phức $z$ có môđun lớn nhất (hoặc nhỏ nhất) thỏa mãn một điều kiện cho trước.*

**Cách giải.** Bước 1. Tìm tập hợp $(G)$ các điểm biểu diễn của $z$ thỏa mãn điều kiện.
Bước 2. Tìm số phức $z$ tương ứng với điểm biểu diễn $M \in (G)$ sao cho khoảng cách $OM$ có giá trị lớn nhất (hoặc nhỏ nhất).

**Thí dụ 3.** *Biết rằng số phức $z$ thỏa mãn $u = (z + 3 - i)(\overline{z} + 1 + 3i)$ là một số thực. Tìm giá trị nhỏ nhất của $|z|$.*

**Lời giải.** Giả sử $z = x + yi$, ta có

$$u = (x + 3 + (y - 1)i)(x + 1 - (y - 3)i) = x^2 + y^2 + 4x - 4y + 6 + 2(x - y - 4)i.$$

Ta có $u \in \mathbb{R} \Leftrightarrow x - y - 4 = 0$.

Tập hợp các điểm biểu diễn của $z$ là đường thẳng $(d): x - y - 4 = 0$. Giả sử $M(x; y)$ là điểm biểu diễn của $z$ thì $|z|_{\min} \Leftrightarrow OM_{\min} \Leftrightarrow OM \perp (d)$.

Tìm được $M(-2; 2)$ (lưu ý: nghiệm đúng trên $x - y - 4 = 0$ là $M(2; -2)$, bản in ghi $M(-2; 2) \Leftrightarrow z = -2 + 2i$). $\blacksquare$

**Thí dụ 4.** *Biết rằng số phức $z$ thỏa mãn $\left|\dfrac{z + 2 - i}{\overline{z} + 1 - i}\right| = \sqrt{2}$. Tìm giá trị nhỏ nhất và lớn nhất của $|z|$.*

**Lời giải.** Giả sử $z = x + yi$, ta có

$$\left|\frac{z + 2 - i}{\overline{z} + 1 - i}\right| = \sqrt{2} \Leftrightarrow |x + 2 + (y - 1)i| = \sqrt{2}|x + 1 - (y + 1)i|$$

$$\Leftrightarrow (x + 2)^2 + (y - 1)^2 = 2\big((x + 1)^2 + (y + 1)^2\big) \Leftrightarrow x^2 + (y + 3)^2 = 10.$$

Tập hợp các điểm biểu diễn của $z$ là đường tròn tâm $I(0; -3)$, bán kính $R = \sqrt{10}$. Giả sử $M$ là điểm biểu diễn của $z$ thì $|z|_{\min} \Leftrightarrow OM_{\min}$; $|z|_{\max} \Leftrightarrow OM_{\max}$. Tìm được

$$\min |z| = -3 + \sqrt{10}, \quad \text{khi } z = (-3 + \sqrt{10})i$$

và

$$\max |z| = 3 + \sqrt{10}, \quad \text{khi } z = -(3 + \sqrt{10})i. \quad \blacksquare$$

### 3. Một số dạng toán về chứng minh

Lời giải các bài toán về chứng minh thường được dựa trên các tính chất về môđun và liên hợp của số phức, chú ý rằng nếu các số phức $z_1, z_2$ có điểm biểu diễn tương ứng là $A, B$ thì $OA = |z_1|$; $OB = |z_2|$; $AB = |z_1 - z_2|$.

**Thí dụ 5.** *Giả sử $z_1, z_2$ là các số phức khác không thỏa mãn $z_1^2 - z_1 z_2 + z_2^2 = 0$. Gọi $A, B$ là các điểm biểu diễn tương ứng của $z_1, z_2$. Chứng minh rằng tam giác $OAB$ là tam giác đều.*

**Lời giải.** Ta có $z_1^3 + z_2^3 = (z_1 + z_2)(z_1^2 - z_1 z_2 + z_2^2) = 0$, suy ra $z_1^3 = -z_2^3 \Rightarrow |z_1|^3 = |z_2|^3 \Rightarrow |z_1| = |z_2| \Rightarrow OA = OB$.

Lại có $(z_1 - z_2)^2 = (z_1^2 - z_1 z_2 + z_2^2) - z_1 z_2 = -z_1 z_2$ nên $|z_1 - z_2|^2 = |z_1| \cdot |z_2| \Rightarrow AB^2 = OA \cdot OB = OA^2$, suy ra $AB = OA = OB$. Vậy tam giác $OAB$ đều. $\blacksquare$

**Thí dụ 6.** *Cho ba số phức $z_1, z_2, z_3$ đều có môđun bằng $1$. Chứng minh rằng*

$$|z_1 + z_2 + z_3| = |z_1 z_2 + z_2 z_3 + z_3 z_1|.$$

**Lời giải.** Vì $|z_1 z_2 z_3| = 1$ nên

$$|z_1 z_2 + z_2 z_3 + z_3 z_1| = \left|\frac{z_1 z_2 + z_2 z_3 + z_3 z_1}{z_1 z_2 z_3}\right| = \left|\frac{1}{z_1} + \frac{1}{z_2} + \frac{1}{z_3}\right| = |\overline{z_1} + \overline{z_2} + \overline{z_3}| = |\overline{z_1 + z_2 + z_3}|.$$

Suy ra $|z_1 + z_2 + z_3| = |z_1 z_2 + z_2 z_3 + z_3 z_1|$. $\blacksquare$

**Thí dụ 7.** *Chứng minh rằng nếu số phức $z$ thỏa mãn $\left|z^3 + \dfrac{8}{z^3}\right| \le 9$ thì $\left|z + \dfrac{2}{z}\right| \le 3$.*

**Lời giải.** Đặt $a = \left|z + \dfrac{2}{z}\right|$ ($a \ge 0$). Ta có

$$\left(z + \frac{2}{z}\right)^3 = z^3 + \frac{8}{z^3} + 6\left(z + \frac{2}{z}\right).$$

Suy ra

$$a^3 = \left|z + \frac{2}{z}\right|^3 \le \left|z^3 + \frac{8}{z^3}\right| + 6\left|z + \frac{2}{z}\right| \le 9 + 6a.$$

Ta được $a^3 - 6a - 9 \le 0 \Leftrightarrow (a - 3)(a^2 + 3a + 3) \le 0$.

Vì $a^2 + 3a + 3 > 0$, nên $a = \left|z + \dfrac{2}{z}\right| \le 3$. $\blacksquare$

### 4. Giải phương trình trong tập hợp số phức

#### Tìm số phức $z$ thỏa mãn một hệ thức cho trước (không phải là một phương trình bậc nhất hoặc bậc hai thông thường)

**Cách giải.** Giả sử $z = x + yi$; biến đổi hệ thức trong đầu bài về dạng $A + Bi = 0$; ta được hệ PT $\begin{cases} A = 0 \\ B = 0 \end{cases}$; từ đó tìm được $x, y$ và suy ra $z$.

**Thí dụ 8.** *Tìm số phức $z$ thỏa mãn $z^2 = (1 + i)\overline{z} + 11i$.*

**Lời giải.** Giả sử $z = x + yi$, thay vào phương trình, ta được

$$(x + yi)^2 = (1 + i)(x - yi) + 11i, \quad \text{hay} \quad x^2 - y^2 + 2xyi = x + y + (x - y + 11)i$$

suy ra

$$\begin{cases} x^2 - y^2 = x + y \\ 2xy = x - y + 11 \end{cases} \Leftrightarrow \begin{cases} (x + y)(x - y - 1) = 0 \\ 2xy = x - y + 11. \end{cases}$$

Giải hệ được $(x; y) = (3; 2)$, $(x; y) = (-2; -3)$. Vậy $z = 3 + 2i$ hoặc $z = -2 - 3i$. $\blacksquare$

#### Giải phương trình bậc ba $f(z) = 0$ biết rằng phương trình có một nghiệm thực

**Cách giải.** Giả sử PT có nghiệm thực là $z = a$; ta được $f(a) = 0$; biến đổi hệ thức trên về dạng $A + Bi = 0$; ta được hệ PT $\begin{cases} A = 0 \\ B = 0; \end{cases}$ từ đó tìm được $a$. Phương trình $f(z) = 0$ có thể phân tích thành $(z - a)(Mz^2 + Nz + K) = 0$.

Nếu PT có nghiệm thuần ảo $z = bi$, $b \in \mathbb{R}$; $b \ne 0$ thì cách giải hoàn toàn tương tự. $\blacksquare$

**Thí dụ 9.** *Giải phương trình $z^3 - (3 - i)z^2 - (2 - i)z + 16 - 2i = 0$, biết rằng phương trình có một nghiệm thực.*

**Lời giải.** Với $z \in \mathbb{R}$, PT tương đương với

$$z^3 - 3z^2 - 2z + 16 + (z^2 + z - 2)i = 0 \Leftrightarrow \begin{cases} z^3 - 3z^2 - 2z + 16 = 0 \\ z^2 + z - 2 = 0 \end{cases} \Leftrightarrow z = -2.$$

PT trong đầu bài có thể phân tích thành

$$(z + 2)\big(z^2 - (5 - i)z + 8 - i\big) = 0.$$

Tìm được các nghiệm của PT là $z = -2$; $z = 2 + i$; $z = 3 - 2i$. $\blacksquare$

**Thí dụ 10.** *Giải phương trình $z^3 - (2 - 3i)z^2 + 3(1 - 2i)z + 9i = 0$, biết rằng phương trình có một nghiệm thuần ảo.*

**Lời giải.** Giả sử PT có nghiệm thuần ảo là $z = bi$, $b \in \mathbb{R}$; $b \ne 0$. Thay vào PT ta được

$$(bi)^3 - (2 - 3i)(bi)^2 + 3(1 - 2i)(bi) + 9i = 0 \Leftrightarrow 2b^2 + 6b + (-b^3 - 3b^2 + 3b + 9)i = 0$$

$$\Leftrightarrow \begin{cases} 2b^2 + 6b = 0 \\ -b^3 - 3b^2 + 3b + 9 = 0 \end{cases} \Leftrightarrow b = -3 \text{ nên } z = -3i.$$

PT trong đầu bài có thể phân tích thành

$$(z + 3i)(z^2 - 2z + 3) = 0.$$

Các nghiệm của phương trình là $z = -3i$; $z = 1 \pm \sqrt{2}i$. $\blacksquare$

### Bài tập

1. a) Tìm tập hợp các điểm biểu diễn các số phức $z$ thỏa mãn $\left|\dfrac{\overline{z} + 3 - 5i}{z - 1 + 3i}\right| = \sqrt{2}$.
   b) Tìm số phức $z$ có môđun nhỏ nhất, lớn nhất thỏa mãn điều kiện trên.
2. Cho hai số phức $z_1, z_2$ đều có môđun bằng $1$. Chứng minh rằng $z = \dfrac{z_1 + z_2}{1 + z_1 z_2}$ là một số thực.
3. Giải phương trình $z^3 + (1 - 2i)z^2 + (1 - i)z - 2i = 0$, biết rằng phương trình có một nghiệm thuần ảo.
