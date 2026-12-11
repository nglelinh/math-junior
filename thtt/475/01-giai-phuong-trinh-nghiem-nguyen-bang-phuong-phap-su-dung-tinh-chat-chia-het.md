---
layout: thtt_article
title: "Giải phương trình nghiệm nguyên bằng phương pháp sử dụng tính chất chia hết"
slug: "01-giai-phuong-trinh-nghiem-nguyen-bang-phuong-phap-su-dung-tinh-chat-chia-het"
section: "Dành cho Trung học cơ sở"
author: "Nguyễn Thị Nhung (GV Toán THCS Lê Văn Thiêm, TP. Hà Tĩnh)"
issue: 475
month: 1
year: 2017
magazine_pages: "1–4"
lang: vi
permalink: /thtt/475/01-giai-phuong-trinh-nghiem-nguyen-bang-phuong-phap-su-dung-tinh-chat-chia-het/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/475/photos/sec-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho Trung học cơ sở">
</figure>

Ngoài những phương trình có quy tắc giải như phương trình bậc nhất, phương trình bậc hai, $\ldots$ thì phương trình nghiệm nguyên thường không có quy tắc giải tổng quát. Mỗi bài toán, với điều kiện riêng của nó đòi hỏi phải tìm ra cách giải riêng phù hợp. Có rất nhiều phương pháp giải phương trình nghiệm nguyên, trong bài viết này tôi giới thiệu một số ví dụ minh họa cho một phương pháp giải thường dùng đó là phương pháp sử dụng tính chất chia hết trên tập hợp số nguyên.

### 1. Sử dụng tính chẵn, lẻ

**Thí dụ 1.** *Tìm nghiệm nguyên của phương trình:*
$$x^2 - 2y^2 = 5 \quad (1)$$

**Lời giải.** Vì $x, y$ nguyên nên từ phương trình $(1)$ suy ra $x$ là số lẻ. Thay $x = 2k + 1$ ($k \in \mathbb{Z}$) vào $(1)$ ta được
$$4k^2 + 4k + 1 - 2y^2 = 5 \iff 2(k^2 + k - 1) = y^2 \implies y \text{ là số chẵn}.$$
Đặt $y = 2t$ ($t \in \mathbb{Z}$) ta có $2(k^2 + k - 1) = 4t^2 \iff k^2 + k - 1 = 2t^2 \iff k(k+1) = 2t^2 + 1$ $(*)$.

Vì $k(k+1)$ là số chẵn mà $2t^2 + 1$ là số lẻ nên phương trình $(*)$ vô nghiệm. Vậy PT $(1)$ vô nghiệm.

---

**Thí dụ 2.** *Tìm nghiệm nguyên của phương trình*
$$(2x + 5y + 1)(2^{|x|} + x^2 + x + y) = 105 \quad (2)$$
*(Trích đề thi HSG lớp 9 TP. Hà Tĩnh, năm học 2006–2007)*

*Nhận xét.* Ở bài này ta thấy vế trái là tích của hai số nguyên mà vế phải là số lẻ nên nó phải là tích của hai số nguyên lẻ nên ta có thể sử dụng tính chẵn lẻ để giải như sau:

**Lời giải.** Vì $105$ là số lẻ nên $2x + 5y + 1$ và $2^{|x|} + x^2 + x + y$ là các số lẻ. Suy ra $y$ là số chẵn, mà $x^2 + x = x(x+1)$ là số chẵn nên $2^{|x|}$ là số lẻ $\iff x = 0$.

Thay $x = 0$ vào $(2)$ ta được $(5y + 1)(y + 1) = 105 \iff 5y^2 + 6y - 104 = 0 \iff y = 4$ (vì $y$ là số chẵn). Do đó $y = 4$. Vậy PT có nghiệm nguyên $(x; y)$ là $(0; 4)$.

---

**Thí dụ 3.** *Giải phương trình nghiệm nguyên*
$$|19x + 5y| + 1975 = |19y + 5x| + 2016^x \quad (3)$$

**Lời giải.** Biến đổi phương trình $(3)$ ta được:
$$1975 - 2016^x = (|19y + 5x| + 19y + 5x) - (|19x + 5y| + 19x + 5y) + 14(x - y).$$

Vì $|a| + a$ là số chẵn với mọi giá trị nguyên của $a$ nên vế phải là số chẵn, do đó $1975 - 2016^x$ phải là số chẵn $\implies 2016^x$ là số lẻ $\implies x = 0$.

Thay $x = 0$ vào phương trình $(3)$ ta được
$$|5y| + 1975 = |19y| + 1 \iff 14|y| = 1974 \iff y = 141 \text{ hoặc } y = -141.$$

Vậy PT có hai nghiệm nguyên $(x; y)$ là $(0; 141)$ và $(0; -141)$.

---

**Thí dụ 4.** *Tìm nghiệm nguyên của phương trình*
$$x + x^2 + x^3 = 4y^2 + 4y \quad (4)$$

**Lời giải.** Ta có:
$$(4) \iff 1 + x + x^2 + x^3 = 4y^2 + 4y + 1 \iff (x + 1)(x^2 + 1) = (2y + 1)^2 \quad (*)$$

Dễ thấy $(2y + 1)^2$ lẻ $\implies x + 1$ và $x^2 + 1$ là hai số lẻ. Giả sử $(x + 1, x^2 + 1) = d \implies d$ lẻ.

Mặt khác $x + 1 \vdots d \implies 1 - x^2 \vdots d$, kết hợp với $x^2 + 1 \vdots d$ ta có $1 - x^2 + 1 + x^2 \vdots d \implies 2 \vdots d \implies d = 1$ (vì $d$ lẻ).

Vì $(x + 1)(x^2 + 1)$ là số chính phương (theo $(*)$), và $(x + 1, x^2 + 1) = 1$ nên $x + 1$ và $x^2 + 1$ đều là số chính phương. Dễ thấy $x^2$ và $x^2 + 1$ là $2$ số tự nhiên liên tiếp mà đều là số chính phương nên $x = 0$. Khi đó theo $(4)$ thì $y = 0$ hoặc $y = -1$. Nghiệm của PT là: $(0; 0)$; $(0; -1)$.

*Nhận xét.* Ta đã sử dụng tính chẵn lẻ, tính chất chia hết và tính chất của số chính phương để giải bài toán đã cho.

---

**Thí dụ 5.** *Chứng tỏ phương trình:*
$$x^4 + y^4 + z^4 + t^4 + k^4 = 2015$$
*không có nghiệm nguyên.*

**Lời giải.** Nếu $x$ là số chẵn thì $x^4 \vdots 16$. Nếu $x$ là số lẻ thì $x^2 : 8$ dư $1$ nên $x^4 = (8k + 1)^2 : 16$ dư $1$.

Như vậy mỗi số $x^4, y^4, z^4, t^4, k^4$ chia cho $16$ dư $1$ hoặc $0$ nên $x^4 + y^4 + z^4 + t^4 + k^4$ chia cho $16$ có số dư không lớn hơn $5$, còn vế phải $2015$ chia cho $16$ dư $15$. Vậy PT không có nghiệm nguyên.

---

### 2. Sử dụng tính chất chia hết

**Thí dụ 6.** *Chứng minh rằng không tồn tại các số nguyên $x, y, z$ thỏa mãn*
$$x^3 + y^3 + z^3 = x + y + z + 2017 \quad (6)$$

**Lời giải.** $(6) \iff (x^3 - x) + (y^3 - y) + (z^3 - z) = 2017$.

Vì $x^3 - x = (x - 1)x(x + 1)$ là tích của $3$ số nguyên liên tiếp nên chia hết cho $6$, tương tự $y^3 - y$, $z^3 - z$ cũng chia hết cho $6$ nên vế trái chia hết cho $6$ mà $2017$ không chia hết cho $6$ nên PT $(6)$ vô nghiệm.

Vậy không tồn tại các số nguyên $x, y, z$ thỏa mãn $x^3 + y^3 + z^3 = x + y + z + 2017$.

---

**Thí dụ 7.** *Tìm nghiệm nguyên của phương trình:*
$$x^2 y - 5x^2 - xy - x + y - 1 = 0 \quad (7)$$
*(Trích đề thi HSG lớp 9 huyện Can Lộc, Hà Tĩnh)*

*Nhận xét.* Đây là phương trình $2$ ẩn mà bậc đối với $y$ là bậc nhất nên ta dễ dàng biểu thị $y$ theo $x$ và ta có cách giải như sau:

**Lời giải.** $(7) \iff y = \dfrac{5x^2 + x + 1}{x^2 - x + 1}$ (do $x^2 - x + 1 > 0$) $\implies y = 5 + \dfrac{6x - 4}{x^2 - x + 1}$.

Ta có $y \in \mathbb{Z} \iff (6x - 4) \vdots (x^2 - x + 1) \iff 2(3x - 2) \vdots (x^2 - x + 1) \iff \left[\begin{array}{l} 2 \vdots (x^2 - x + 1) \\ 3x - 2 \vdots (x^2 - x + 1) \end{array}\right.$ (vì $x^2 - x + 1 = x(x - 1) + 1$ là số lẻ).

- **TH1:** $2 \vdots (x^2 - x + 1) \iff x^2 - x + 1 = \pm 1$ (vì $x^2 - x + 1$ lẻ) $\iff x = 0; x = 1$ (thỏa mãn $x$ nguyên).
  + Với $x = 0 \implies y = 1$.
  + Với $x = 1 \implies y = 7$.
- **TH2:** $(3x - 2) \vdots (x^2 - x + 1)$ $(*)$
  $$\implies x(3x - 2) \vdots (x^2 - x + 1) \implies (3x^2 - 2x) \vdots (x^2 - x + 1)$$
  $$\implies (3x^2 - 3x + 3 + x - 3) \vdots (x^2 - x + 1) \implies (x - 3) \vdots (x^2 - x + 1)$$
  $$\implies (3x - 9) \vdots (x^2 - x + 1) \quad (**)$$
  Từ $(*)$ và $(**)$ ta được $7 \vdots (x^2 - x + 1) \implies x^2 - x + 1$ bằng một trong các giá trị $-7; 7; -1; 1$. Từ đây ta được các nghiệm: $(3; 7), (0; 1), (1; 7)$.

Thử lại ta thấy PT $(7)$ có các nghiệm nguyên $(x; y)$ là $(3; 7), (0; 1), (1; 7)$.

---

**Thí dụ 8.** *Tồn tại hay không số nguyên $n$ thỏa mãn $n^3 + 2015n = 2014^{2016} + 1$?*

**Lời giải.** Giả sử tồn tại số nguyên $n$ thỏa mãn phương trình $n^3 + 2015n = 2014^{2016} + 1$, suy ra:
$$n^3 - n + 2016n = 2014^{2016} + 1 \iff (n - 1)n(n + 1) + 2016n = 2014^{2016} + 1.$$

Do $(n - 1)n(n + 1)$ là tích của ba số nguyên liên tiếp nên chia hết cho $3$ và $2016 \vdots 3$ nên $n^3 - n + 2016n \vdots 3$ hay $n^3 + 2015n \vdots 3$.

Mặt khác $2014$ chia $3$ dư $1$ nên $2014^{2016}$ chia $3$ dư $1 \implies 2014^{2016} + 1$ chia $3$ dư $2$.

Từ đó ta thấy điều mâu thuẫn. Vậy không tồn tại số nguyên $n$ thỏa mãn PT $n^3 + 2015n = 2014^{2016} + 1$.

---

**Thí dụ 9.** *Tồn tại hay không hai số nguyên dương $a$ và $b$ thỏa mãn $a^3 + b^3 = 2013$?*

**Lời giải.** Giả sử tồn tại hai số nguyên dương $a$ và $b$ thỏa mãn $a^3 + b^3 = 2013$.

Ta có $(a + b)^3 = a^3 + b^3 + 3ab(a + b)$.

Vì $a^3 + b^3 = 2013 \vdots 3 \implies a^3 + b^3 + 3ab(a + b) \vdots 3 \iff (a + b)^3 \vdots 3 \implies a + b \vdots 3 \implies (a + b)^3 \vdots 9$
$$\implies 2013 = a^3 + b^3 = (a + b)^3 - 3ab(a + b) \vdots 9 \text{ (vô lý).}$$

Vậy không tồn tại hai số nguyên dương $a$ và $b$ thỏa mãn $a^3 + b^3 = 2013$.

---

**Thí dụ 10.** *Giải phương trình nghiệm nguyên*
$$x^2(x - y) = 5(y - 1) \quad (10)$$

**Lời giải.** Ta có $(10) \iff x^2(x - y) = 5(y - x) + 5(x - 1) \iff (x^2 + 5)(x - y) = 5(x - 1)$.

Suy ra $5(x - 1) \vdots (x^2 + 5) \implies 5(x^2 + 5) - 5x(x - 1) - 5(x - 1) \vdots (x^2 + 5)$ hay $30 \vdots (x^2 + 5)$
$$\implies (x^2 + 5) \in \{5; 6; 10; 15; 30\}$$
và $x$ là số nguyên $\implies x \in \{0; \pm 1; \pm 5\}$. Thử lại ta được nghiệm nguyên của PT là $(0; 1); (1; 1); (-5; -4)$.

---

**Thí dụ 11.** *Chứng minh phương trình*
$$x^2 - 2^y = 2015 \quad (11)$$
*không có nghiệm nguyên.*

**Lời giải.** $(11) \iff x^2 = 2015 + 2^y$.

Ta sẽ chứng minh $A = 2015 + 2^y$ không phải là số chính phương với mọi số nguyên $y$. Thật vậy thay $y$ bằng $0; 1; 2$ thì $A$ lần lượt nhận các giá trị là $2016; 2017; 2019$ đều không phải là số chính phương.

Với $y \ge 3$ thì $2^y$ chia hết cho $8$, còn $2015$ chia $8$ dư $7$ nên $A$ chia $8$ dư $7$ mà số chính phương lẻ chia $8$ chỉ có thể dư $1$ do đó $A$ không phải là số chính phương. Vậy PT $(11)$ không có nghiệm nguyên.

---

**Thí dụ 12.** *Tìm các số nguyên dương $a, b$ sao cho*
$$\frac{4}{a} + \sqrt[3]{4 - b} = \sqrt[3]{4 + 4\sqrt{b} + b} + \sqrt[3]{4 - 4\sqrt{b} + b} \quad (12)$$

**Lời giải.** Đặt $\sqrt[3]{2 + \sqrt{b}} = x$; $\sqrt[3]{2 - \sqrt{b}} = y$.

*Nhận xét.* Vì $b > 0$ nên $x > 0$. Ta có
$$xy = \sqrt[3]{2 + \sqrt{b}} \cdot \sqrt[3]{2 - \sqrt{b}} = \sqrt[3]{4 - b}; \quad x^3 + y^3 = 4.$$

Do đó phương trình $(12)$ trở thành:
$$\frac{x^3 + y^3}{a} + xy = x^2 + y^2 \iff \frac{x^3 + y^3}{a} = x^2 + y^2 - xy \iff \frac{(x + y)(x^2 + y^2 - xy)}{a} = x^2 + y^2 - xy$$
mà $x^2 + y^2 - xy = \frac{3}{4}x^2 + \left(\frac{x}{2} - y\right)^2 > 0$ suy ra
$$x + y = a \implies \sqrt[3]{2 + \sqrt{b}} + \sqrt[3]{2 - \sqrt{b}} = a \quad (*)$$
$$\implies 4 + 3\sqrt[3]{4 - b} \cdot a = a^3 \quad (**)$$
$$\iff 4 - b = \left(\frac{a^3 - 4}{3a}\right)^3.$$

Vì $b$ là số nguyên nên $a^3 - 4 \vdots 3a \implies a^3 - 4 \vdots a \implies 4 \vdots a \implies a \in \{1; 2; 4\}$.
- Với $a = 1 \implies b = 5$.
- Với $a = 2$ hoặc $a = 4$ thì $b$ không phải là số nguyên dương.

Thử lại: Với $a = 1; b = 5$ ta có $(**)$ đúng tức là $x^3 + y^3 + 3xya = a^3 \iff a^3 - x^3 - y^3 - 3xya = 0 \iff (a - x - y)[(a + x)^2 + (a + y)^2 + (x - y)^2] = 0$. Do $x > 0; a > 0$ nên $x + a > 0 \implies (a + x)^2 + (a + y)^2 + (x - y)^2 > 0 \implies a - x - y = 0$ hay $a = x + y$, tức là $(*)$ đúng. Vậy $(a; b) = (1; 5)$ là cặp số nguyên dương duy nhất thỏa mãn PT $(12)$.

---

**Thí dụ 13.** *Tìm số tự nhiên $n$ thỏa mãn*
$$361(n^3 + 5n + 1) = 85(n^4 + 6n^2 + n + 5) \quad (13)$$

**Lời giải.** Ta có $(13) \iff \dfrac{n^3 + 5n + 1}{n^4 + 6n^2 + n + 5} = \dfrac{85}{361}$.

Ta sẽ chứng minh $\dfrac{n^3 + 5n + 1}{n^4 + 6n^2 + n + 5}$ là phân số tối giản với mọi giá trị $n \in \mathbb{N}$.

Thật vậy, đặt $d = (n^3 + 5n + 1;\; n^4 + 6n^2 + n + 5)$. Suy ra $n^4 + 6n^2 + n + 5 - n(n^3 + 5n + 1) \vdots d$ hay $n^2 + 5 \vdots d$. Từ đó $(n^3 + 5n + 1) - n(n^2 + 5) \vdots d$ hay $1 \vdots d \implies d = 1$. Vậy phân số $\dfrac{n^3 + 5n + 1}{n^4 + 6n^2 + n + 5}$ là phân số tối giản.

Mặt khác phân số $\dfrac{85}{361}$ cũng là phân số tối giản mà dạng tối giản của một phân số là duy nhất nên ta có
$$\begin{cases} n^3 + 5n + 1 = 85 \\ n^4 + 6n^2 + n + 5 = 361 \end{cases}$$
$$\implies (n^4 + 6n^2 + n + 5) - n(n^3 + 5n + 1) = 361 - 85n \iff n^2 + 85n - 356 = 0 \iff (n - 4)(n + 89) = 0.$$
Vì $n \in \mathbb{N}$ nên $n = 4$. Vậy số tự nhiên cần tìm là $n = 4$.

---

**Thí dụ 14.** *Tìm tất cả các số nguyên dương $m, n$ thỏa mãn $3^m = n^2 + 2n - 8$ $(14)$.*

**Lời giải.** Ta có $(14) \iff 3^m = (n + 4)(n - 2)$.

Đặt $n + 4 = 3^x$; $n - 2 = 3^y$ với $x, y$ là số tự nhiên và $x + y = m$, khi đó $3^x - 3^y = 6$ hay $3^y(3^{x - y} - 1) = 6$.

Vì $3^y$ chỉ có ước là lũy thừa của $3$; $3^{x - y} - 1 \not\vdots 3$ và $6 = 3 \cdot 2$ nên $3^y = 3$ và $3^{x - y} - 1 = 2$ hay $y = 1$ và $x = 2$. Từ đó $m = x + y = 3$ và $n = 3^y + 2 = 5$.

---

**Thí dụ 15.** *Tìm các số nguyên dương $x, y$ thỏa mãn $x^2 - y! = 2015$ $(15)$.*

**Lời giải.** Nếu $y > 5$ thì $y! \vdots 9 \implies y! + 2015$ chia $9$ dư $8$ mà $x^2$ chia $9$ chỉ có thể nhận các số dư là $0; 1; 4; 7$ nên trong trường hợp này không tồn tại nghiệm.

Xét $y$ lần lượt bằng $0; 1; 2; 3; 4; 5$ đều không có giá trị $x$ thỏa mãn. Vậy phương trình $(15)$ vô nghiệm.

---

**Thí dụ 16.** *Tìm tất cả các số tự nhiên $m, n$ để $P = 3^{3m^2 + 6n - 61} + 4$ là số nguyên tố.*
*(Trích đề thi HSG TP. Hà Tĩnh, năm học 2015–2016)*

*Nhận xét.* Để tìm các số tự nhiên $m, n$ sao cho $P$ là số nguyên tố thì ta có thể chứng minh $P$ chia hết cho một số nguyên tố $n$ nào đó và khi đó $P = n$.

**Lời giải.** Đặt $3m^2 + 6n - 61 = 3k + 2$ ($k \in \mathbb{N}$). Ta có $P = 3^{3k + 2} + 4 = 9 \cdot 27^k + 4$.

Vì $27 \equiv 1 \pmod{13}$ nên $27^k \equiv 1 \pmod{13} \implies 9 \cdot 27^k \equiv 9 \pmod{13} \implies 9 \cdot 27^k + 4 \equiv 13 \pmod{13}$ hay $P \vdots 13$, mà $P$ là số nguyên tố nên $P = 13$, điều này xảy ra khi và chỉ khi $k = 0$.

Suy ra $3m^2 + 6n - 61 = 2 \iff m^2 + 2n = 21$.

Vì $m, n$ là các số tự nhiên nên chỉ có $2$ cặp số $(m; n)$ thỏa mãn là $(1; 10)$ và $(3; 6)$.

---

**Thí dụ 17.** *Tìm nghiệm nguyên của phương trình $x^{11} + y^{11} = 11z$ $(17)$.*

**Lời giải.** $(17)$ có nghiệm nguyên khi $x^{11} + y^{11} \vdots 11$.

Vì $11$ là số nguyên tố, theo định lý nhỏ Fermat ta có: $x^{11} - x \vdots 11$ và $y^{11} - y \vdots 11$. Ta viết $(17)$ dưới dạng: $(x^{11} - x) + (y^{11} - y) + (x + y) = 11z$. Suy ra $x + y \vdots 11$. Đặt $x + y = 11k; x = t$ ($k, t \in \mathbb{Z}$). Ta có công thức nghiệm: $x = t;\; y = 11k - t$ và $z = \dfrac{t^{11} + (11k - t)^{11}}{11}$ (với $[t^{11} + (11k - t)^{11}] \vdots 11$).

---

Trên đây là một số ví dụ minh họa cho việc giải phương trình nghiệm nguyên bằng cách sử dụng tính chất chia hết. Chúng ta thấy rằng bài toán giải phương trình nghiệm nguyên là một vấn đề tương đối khó bởi có nhiều cách giải, vì vậy việc nhận dạng và chọn được phương pháp phù hợp là quan trọng nhất. Sau đây là một số bài tập tự luyện:

### Bài tập tự luyện

1. Chứng tỏ rằng các phương trình sau không có nghiệm nguyên:
   a) $2x^2 + y^2 = 1999$.
   b) $7x^2 - 5y^2 = 3$.
   c) $x^4 + y^4 + (x + y)^4 = 4004$.

2. Tìm nghiệm nguyên của mỗi phương trình sau:
   a) $17x^2 + 26y^2 = 846$.
   b) $3x^2 - 3xy = 7x - y - 21$.
   c) $x^3 + 3367 = 2^y$.
   d) $2^x - 3^y = 7$.
   e) $x! + y! = 10z + 9$.
   f) $|x - y| + |y - z| + |z - x| = 2017$.
   g) $x^3 + y^3 + z^4 = 2003$.

3. Tồn tại hay không $4$ số nguyên liên tiếp $a, b, c, d$ thỏa mãn $a^3 + b^2 + c + d = 491$.

4. Cho đa thức $f(x)$ có các hệ số nguyên. Biết rằng $f(1) \cdot f(2) = 45$. Chứng tỏ đa thức $f(x)$ không có nghiệm nguyên.
