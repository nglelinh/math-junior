---
layout: thtt_article
title: "Một số dạng toán về số phức"
slug: "05-mot-so-dang-toan-ve-so-phuc"
section: "Chuẩn bị thi vào đại học"
author: "Lê Xuân Đại (GV THPT chuyên Vĩnh Phúc)"
issue: 396
month: "06"
year: 2010
magazine_pages: "5–7, 10"
pages: "5–7, 10"
lang: vi
permalink: /thtt/396/05-mot-so-dang-toan-ve-so-phuc/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/396/photos/header-dai-hoc.webp' | relative_url }}" alt="Chuẩn bị cho kì thi tốt nghiệp THPT và thi vào Đại học">
</figure>

Số phức là một vấn đề còn mới ở chương trình toán lớp 12. Do vậy mà các bạn học sinh không thể tránh khỏi lúng túng khi gặp các bài toán về số phức. Bài viết này giới thiệu một số dạng toán về số phức nhằm giúp các bạn ôn thi vào Đại học và Cao đẳng tốt hơn. Do khuôn khổ của bài viết nên tác giả chỉ nêu ra một số dạng toán liên quan đến dạng đại số của số phức.

### DẠNG 1. Bài toán liên quan đến các phép biến đổi số phức

**Thí dụ 1.** *Gọi $z_1$ và $z_2$ là hai nghiệm phức của phương trình $z^2 + 2z + 10 = 0$. Tính $|z_1|^2 + |z_2|^2$; $|z_1|^4 + |z_2|^4$.*

**Lời giải.** Giải PT trên tìm ra hai nghiệm là $z_1 = -1 - 3i$; $z_2 = -1 + 3i$ *(bản in gốc ghi $1 \mp 3i$)*, suy ra $|z_1| = |z_2| = \sqrt{10}$. Do đó $|z_1|^2 + |z_2|^2 = 20$ và $|z_1|^4 + |z_2|^4 = 200$. $\blacksquare$

**Thí dụ 2.** *Cho hai số phức $z_1$ và $z_2$ thỏa mãn $|z_1| = |z_2| = 1$; $|z_1 + z_2| = \sqrt{3}$. Tính $|z_1 - z_2|$.*

**Lời giải.** Đặt $z_1 = a_1 + b_1i$; $z_2 = a_2 + b_2i$. Từ giả thiết ta có
$$\begin{cases} a_1^2 + b_1^2 = a_2^2 + b_2^2 = 1 \\ (a_1 + a_2)^2 + (b_1 + b_2)^2 = 3. \end{cases}$$
Suy ra $2(a_1a_2 + b_1b_2) = 1 \Rightarrow (a_1 - a_2)^2 + (b_1 - b_2)^2 = 1 \Rightarrow |z_1 - z_2| = 1$. $\blacksquare$

*Bài tập tương tự.* Cho hai số phức $z_1$ và $z_2$ thỏa mãn $|z_1| = 3$; $|z_2| = 4$; $|z_1 - z_2| = \sqrt{37}$. Tìm số phức $z = \dfrac{z_1}{z_2}$.

### DẠNG 2. Bài toán liên quan đến phương trình nghiệm phức

**Thí dụ 3.** *Giải phương trình nghiệm phức $z^2 - 8(1 - i)z + 63 - 16i = 0$.*

**Lời giải.** Ta có $\Delta' = 16(1 - i)^2 - (63 - 16i) = -63 - 16i = (1 - 8i)^2$. Từ đó tìm được hai nghiệm $z_1 = 5 - 12i$; $z_2 = 3 + 4i$. $\blacksquare$

**Thí dụ 4.** *Tìm hai số thực $x, y$ thỏa mãn $x(3 + 5i) + y(1 - 2i)^3 = 9 + 14i$.*

**Lời giải.** Ta có $x(3 + 5i) + y(1 - 2i)^3 = x(3 + 5i) + y(-11 + 2i) = (3x - 11y) + (5x + 2y)i$. Do đó $x$ và $y$ thỏa mãn hệ
$$\begin{cases} 3x - 11y = 9 \\ 5x + 2y = 14. \end{cases}$$
Giải hệ này ta được $x = \dfrac{172}{61}$ và $y = -\dfrac{3}{61}$. $\blacksquare$

**Thí dụ 5.** *Giải phương trình $z^3 - 2(1 + i)z^2 + 4(1 + i)z - 8i = 0$, biết rằng phương trình có một nghiệm thuần ảo.*

**Lời giải.** Gọi nghiệm thuần ảo là $z = bi$ ($b \in \mathbb{R}$). Ta có
$$(bi)^3 - 2(1 + i)(bi)^2 + 4(1 + i)(bi) - 8i = 0 \Leftrightarrow \begin{cases} 2b^2 - 4b = 0 \\ -b^3 + 2b^2 + 4b - 8 = 0 \end{cases} \Leftrightarrow b = 2.$$
PT đã cho tương đương với $(z - 2i)(z^2 - 2z + 4) = 0 \Leftrightarrow \left[\begin{array}{l} z = 2i \\ z^2 - 2z + 4 = 0. \end{array}\right.$

Từ đó tìm ra ba nghiệm của PT là $z_1 = 2i$; $z_{2,3} = 1 \pm i\sqrt{3}$. $\blacksquare$

**Thí dụ 6.** *Giải phương trình nghiệm phức $z^2 = \bar{z}$.*

**Lời giải.** Đặt $z = a + bi$ ($a, b \in \mathbb{R}$), ta có
$$z^2 = \bar{z} \Leftrightarrow (a + bi)^2 = a - bi \Leftrightarrow \begin{cases} a^2 - b^2 = a \\ 2ab = -b. \end{cases}$$
Giải hệ trên tìm được $(a; b) \in \left\{(0; 0); (1; 0); \left(-\dfrac{1}{2}; \dfrac{\sqrt{3}}{2}\right); \left(-\dfrac{1}{2}; -\dfrac{\sqrt{3}}{2}\right)\right\}$. Vậy PT trên có 4 nghiệm là $0$; $1$; $-\dfrac{1}{2} + \dfrac{\sqrt{3}}{2}i$; $-\dfrac{1}{2} - \dfrac{\sqrt{3}}{2}i$. $\blacksquare$

**Thí dụ 7.** *Tìm các số nguyên $x, y$ sao cho số phức $z = x + yi$ thỏa mãn $z^3 = 18 + 26i$.*

**Lời giải.** Ta có
$$(x + yi)^3 = 18 + 26i \Leftrightarrow \begin{cases} x^3 - 3xy^2 = 18 \\ 3x^2y - y^3 = 26 \end{cases} \Rightarrow 18(3x^2y - y^3) = 26(x^3 - 3xy^2).$$
Giải PT bằng cách đặt $y = tx$ ($x \ne 0$) ta được $t = \dfrac{1}{3} \Rightarrow x = 3, y = 1$. Vậy $z = 3 + i$. $\blacksquare$

Trong một số trường hợp, dùng công cụ số phức có thể giải được các hệ PT khó, ta xét thí dụ sau đây.

**Thí dụ 8.** *Giải hệ phương trình*
$$\begin{cases} x + \dfrac{3x - y}{x^2 + y^2} = 3 \\[8pt] y - \dfrac{x + 3y}{x^2 + y^2} = 0 \end{cases} \quad (x, y \in \mathbb{R}).$$

**Lời giải.** Từ hệ suy ra
$$x + yi + \frac{(3x - y) - (x + 3y)i}{x^2 + y^2} = 3 \Rightarrow x + yi + \frac{3(x - yi)}{x^2 + y^2} - \frac{i(x - yi)}{x^2 + y^2} = 3.$$
Đặt $z = x + yi$, ta được PT ẩn $z \in \mathbb{C}$:
$$z + \frac{(3 - i)\bar{z}}{|z|^2} = 3 \Leftrightarrow z + \frac{3 - i}{z} = 3 \Leftrightarrow z^2 - 3z + 3 - i = 0.$$
Giải PT bậc hai tìm được $z = 2 + i$ và $z = 1 - i$. Từ đó tìm ra hai nghiệm $(x; y)$ của hệ là $(2; 1)$; $(1; -1)$. $\blacksquare$

### DẠNG 3. Tìm tập hợp các điểm biểu diễn số phức thỏa mãn điều kiện cho trước

**Thí dụ 9.** *Tìm tập hợp các điểm biểu diễn trong mặt phẳng phức các số phức $z$ thỏa mãn:*
a) $|z| = |z - 3 + 4i|$; &qquad b) $\left|\dfrac{z - i}{z + i}\right| = 1$.

**Lời giải.**
a) Đặt $z = x + yi$ ($x, y \in \mathbb{R}$), ta có $|z| = |z - 3 + 4i| \Leftrightarrow x^2 + y^2 = (x - 3)^2 + (y + 4)^2$ *(với đề gốc $|z-3+4i|$ thì $6x-8y=25$; bản in gốc giải theo $|z-3-4i|$ cho $6x + 8y = 25$)*. Tập hợp các điểm cần tìm là đường thẳng.
b) Đặt $z = x + yi$ ($x, y \in \mathbb{R}$), ta có
$$\left|\frac{z - i}{z + i}\right| = 1 \Leftrightarrow |z - i| = |z + i| \Leftrightarrow |x + (y - 1)i| = |x + (y + 1)i| \Leftrightarrow x^2 + (y - 1)^2 = x^2 + (y + 1)^2 \Leftrightarrow y = 0.$$
Vậy tập hợp các điểm cần tìm là trục thực $Ox$. $\blacksquare$

**Thí dụ 10.** *Tìm tập hợp các điểm biểu diễn trong mặt phẳng phức số phức $w = (1 + i\sqrt{3})z + 2$, biết rằng số phức $z$ thỏa mãn $|z - 1| \le 2$.*

**Lời giải.** Đặt $z = a + bi$ ($a, b \in \mathbb{R}$) và $w = x + yi$ ($x, y \in \mathbb{R}$). Ta có $|z - 1| \le 2 \Leftrightarrow (a - 1)^2 + b^2 \le 4 \quad (1)$.

Từ $w = (1 + i\sqrt{3})z + 2$ suy ra
$$x + yi = (1 + i\sqrt{3})(a + bi) + 2 \Leftrightarrow \begin{cases} x = a - b\sqrt{3} + 2 \\ y = \sqrt{3}a + b \end{cases} \Leftrightarrow \begin{cases} x - 3 = a - 1 - b\sqrt{3} \\ y - \sqrt{3} = \sqrt{3}(a - 1) + b. \end{cases}$$
Từ đó $(x - 3)^2 + (y - \sqrt{3})^2 = 4\left((a - 1)^2 + b^2\right) \le 16$ (do $(1)$).

Vậy tập hợp các điểm cần tìm là hình tròn $(x - 3)^2 + (y - \sqrt{3})^2 \le 16$, tâm $I(3; \sqrt{3})$, bán kính $R = 4$. $\blacksquare$

### DẠNG 4. Số phức và bất đẳng thức

**Thí dụ 11.** *Chứng minh rằng với mỗi số phức $z$, có ít nhất một trong hai bất đẳng thức sau xảy ra:*
$$|z + 1| \ge \frac{1}{\sqrt{2}} \quad \text{hoặc} \quad |z^2 + 1| \ge 1.$$

**Lời giải.** Giả sử có đồng thời $|z + 1| < \dfrac{1}{\sqrt{2}}$ và $|z^2 + 1| < 1$. Đặt $z = a + bi$ ($a, b \in \mathbb{R}$). Ta có
$$\begin{cases} (1 + a)^2 + b^2 < \dfrac{1}{2} \\[6pt] (1 + a^2 - b^2)^2 + 4a^2b^2 < 1 \end{cases} \Rightarrow \begin{cases} 2(a^2 + b^2) + 4a + 1 < 0 & (1) \\ (a^2 + b^2)^2 + 2(a^2 - b^2) < 0 & (2) \end{cases}$$
Cộng theo vế $(1)$ với $(2)$ ta được $(a^2 + b^2)^2 + (2a + 1)^2 < 0$ (vô lí). Suy ra đpcm. $\blacksquare$

**Thí dụ 12.** *Cho số phức $z \ne 0$ thỏa mãn $\left|z^3 + \dfrac{1}{z^3}\right| \le 2$. Chứng minh rằng $\left|z + \dfrac{1}{z}\right| \le 2$.*

**Lời giải.** Với hai số phức $z_1, z_2$ ta có $|z_1 + z_2| \le |z_1| + |z_2|$. Từ $\left(z + \dfrac{1}{z}\right)^3 = z^3 + \dfrac{1}{z^3} + 3\left(z + \dfrac{1}{z}\right)$, suy ra
$$\left|z + \frac{1}{z}\right|^3 \le \left|z^3 + \frac{1}{z^3}\right| + 3\left|z + \frac{1}{z}\right| \le 2 + 3\left|z + \frac{1}{z}\right|.$$
Đặt $a = \left|z + \dfrac{1}{z}\right|$ ta được $a^3 - 3a - 2 \le 0 \Leftrightarrow (a - 2)(a + 1)^2 \le 0 \Rightarrow a \le 2$ (đpcm). $\blacksquare$

**Thí dụ 13.** *Cho số phức $z$ thỏa mãn $|z - 2 + 2i| = 1$. Tìm giá trị lớn nhất, giá trị nhỏ nhất của $|z|$.*

**Lời giải.** Đặt $z = a + bi$ ($a, b \in \mathbb{R}$). Ta có $|z - 2 + 2i| = 1 \Leftrightarrow a^2 + b^2 + 7 = 4(a - b)$. Đặt $t = |z| = \sqrt{a^2 + b^2}$, ta có $|a - b| \le \sqrt{2(a^2 + b^2)} = \sqrt{2}t$. Suy ra $t^2 + 7 \le 4\sqrt{2}t \Leftrightarrow 2\sqrt{2} - 1 \le t \le 2\sqrt{2} + 1$.
- $t = 2\sqrt{2} + 1 \Leftrightarrow \begin{cases} a - b > 0 \\ a = -b \\ \sqrt{a^2 + b^2} = 2\sqrt{2} + 1 \end{cases} \Leftrightarrow a = \dfrac{4 + \sqrt{2}}{2};\; b = -\dfrac{4 + \sqrt{2}}{2}$. Khi đó $z = \dfrac{4 + \sqrt{2}}{2} - \dfrac{4 + \sqrt{2}}{2}i$.
- $t = 2\sqrt{2} - 1 \Leftrightarrow \begin{cases} a - b > 0 \\ a = -b \\ \sqrt{a^2 + b^2} = 2\sqrt{2} - 1 \end{cases} \Leftrightarrow a = \dfrac{4 - \sqrt{2}}{2};\; b = -\dfrac{4 - \sqrt{2}}{2}$. Khi đó $z = \dfrac{4 - \sqrt{2}}{2} - \dfrac{4 - \sqrt{2}}{2}i$.

Vậy giá trị lớn nhất của $|z|$ bằng $2\sqrt{2} + 1$ và giá trị nhỏ nhất của $|z|$ bằng $2\sqrt{2} - 1$. $\blacksquare$

*Bài tập tương tự.* Cho số phức $z$ thỏa mãn $|z + 1 + 2i| = 1$. Tìm giá trị lớn nhất, giá trị nhỏ nhất của $|z|$.

### DẠNG 5. Tính toán các biểu thức tổ hợp

**Thí dụ 14.** *Tính giá trị của $A = C_{2010}^0 - C_{2010}^2 + C_{2010}^4 - \cdots + C_{2010}^{2008} - C_{2010}^{2010}$.*

**Lời giải.** Xét khai triển
$$(1 + i)^{2010} = \sum_{k=0}^{2010} C_{2010}^k i^k = \left(C_{2010}^0 - C_{2010}^2 + C_{2010}^4 - \cdots + C_{2010}^{2008} - C_{2010}^{2010}\right) + \left(C_{2010}^1 - C_{2010}^3 + C_{2010}^5 - \cdots + C_{2010}^{2009}\right)i \quad (1)$$
Mặt khác $(1 + i)^{2010} = \left((1 + i)^2\right)^{1005} = (2i)^{1005} = 2^{1005}i \quad (2)$.

So sánh phần thực của $(1 + i)^{2010}$ ở $(1)$ và $(2)$ ta được $A = 0$. $\blacksquare$

*Nhận xét.*
- Từ trên cũng suy ra kết quả $B = C_{2010}^1 - C_{2010}^3 + C_{2010}^5 - \cdots + C_{2010}^{2009} = 2^{1005}$.
- Xét khai triển $(1 + x)^{2010} = \displaystyle\sum_{k=0}^{2010} C_{2010}^k x^k \quad (*)$. Từ $(*)$ lần lượt thay $x = 1$ và $x = -1$ ta được
$$\begin{cases} C_{2010}^0 + C_{2010}^1 + C_{2010}^2 + \cdots + C_{2010}^{2009} + C_{2010}^{2010} = 2^{2010} \\ C_{2010}^0 - C_{2010}^1 + C_{2010}^2 - \cdots - C_{2010}^{2009} + C_{2010}^{2010} = 0. \end{cases}$$
Suy ra $\begin{cases} C = C_{2010}^0 + C_{2010}^2 + C_{2010}^4 + \cdots + C_{2010}^{2008} + C_{2010}^{2010} = 2^{2009} \\ D = C_{2010}^1 + C_{2010}^3 + C_{2010}^5 + \cdots + C_{2010}^{2007} + C_{2010}^{2009} = 2^{2009}. \end{cases}$
- Từ kết quả của $A$ và $C$ suy ra $P = C_{2010}^0 + C_{2010}^4 + C_{2010}^8 + \cdots + C_{2010}^{2004} + C_{2010}^{2008} = 2^{2008}$.
- Từ kết quả của $B$ và $D$ suy ra $Q = C_{2010}^1 + C_{2010}^5 + C_{2010}^9 + \cdots + C_{2010}^{2005} + C_{2010}^{2009} = 2^{1004} + 2^{2008}$.

### Bài tập luyện tập

1. Giải các phương trình sau trên tập số phức:
   - 1) $z^3 = \bar{z}$;
   - 2) $|z| + z = 3 + 4i$;
   - 3) $(1 + i)z^2 + 2 + 11i = 0$.
2. Tìm số phức $z$ sao cho $A = (z - 2)(\bar{z} + i)$ là một số thực.
3. Tìm tất cả các số phức $z$ thỏa mãn đồng thời các điều kiện $|z| = 5$ và $\dfrac{z + 7i}{z + 1}$ là số thực.
4. Cho $n$ nguyên dương. Chứng minh rằng $1C_{8n}^1 - 3C_{8n}^3 + \cdots - (8n - 1)C_{8n}^{8n-1} = 4n\cdot 2^{4n}$.
5. Giải hệ phương trình
$$\begin{cases} \sqrt{3x}\left(1 + \dfrac{1}{x + y}\right) = 2 \\[8pt] \sqrt{7y}\left(1 - \dfrac{1}{x + y}\right) = 4\sqrt{2} \end{cases} \quad (x, y \in \mathbb{R}).$$
