---
layout: thtt_article
title: "Giải bài kỳ trước (T1/491 – T12/491, L1/491 – L2/491)"
slug: 08-giai-bai-ky-truoc-491
section: "Giải bài kỳ trước"
author: "Nhiều tác giả"
issue: 495
month: "09"
year: 2018
magazine_pages: "27–34"
pages: [29, 30, 31, 32, 33, 34, 35, 36]
lang: vi
permalink: /thtt/495/08-giai-bai-ky-truoc-491/
---

<figure class="thtt-fig">
<img src="{{ '/public/thtt/495/photos/header-giai-bai-ky-truoc.webp' | relative_url }}" alt="Mục Giải bài kỳ trước">
</figure>

## Bài T1/491
*Cho $x, y$ là các số tự nhiên lớn hơn $1$ thỏa mãn $x^{2017} = y^{2018}$. Hãy tìm số tự nhiên $x$, biết $y$ là số tự nhiên nhỏ nhất.*

**Lời giải.** Cho $x, y$ là các số tự nhiên lớn hơn $1$ thỏa mãn $x^{2017} = y^{2018}$. Đặt ước chung lớn nhất của $x, y$ là $(x, y) = e$ thì có $x = eu,\ y = ev$ với $e, u, v$ là các số nguyên dương và $(u, v) = 1$. Thay $x, y$ vào đẳng thức ban đầu được $(eu)^{2017} = (ev)^{2018}$, suy ra $u^{2017} = ev^{2018}$ (*), do đó $v^{2018}$ là ước số của $u^{2017}$. Từ $(u, v) = 1$ có $(v^{2018}, u^{2017}) = 1$ mà $v^{2018}$ là ước số của $u^{2017}$ nên chỉ có thể là $v^{2018} = 1$, suy ra $v = 1$. Từ đó và (*) có $y = e = u^{2017}$ và $x = eu = u^{2018}$. Khi $y = u^{2017}$ là số tự nhiên nhỏ nhất lớn hơn $1$ thì $u$ là số tự nhiên nhỏ nhất lớn hơn $1$ nên $u = 2$, lúc đó $y = 2^{2017}$ và $x = 2^{2018}$. $\blacksquare$

**Nhận xét.** Đa số các bạn đều biến đổi từ $x^{2017} = y^{2018}$ thành $y = \left(\dfrac{x}{y}\right)^{2017}$ và nhận xét rằng $y$ là số nguyên dương thì $\dfrac{x}{y}$ là số nguyên dương nhờ kết quả: *Nếu $a^n = b$ với $b, n$ nguyên dương và $a$ hữu tỉ thì $a$ là số nguyên*. *(Việt Hải)*

---

## Bài T2/491
*Cho tam giác $ABC$ cân tại $A$ có $\widehat{A} = 108^\circ$, $BC = a$, $AC = b$. Về phía ngoài tam giác $ABC$ vẽ tam giác $ABD$ cân tại $A$ có $\widehat{BAD} = 36^\circ$. Tính chu vi tam giác $ABD$ theo $a$ và $b$.*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/495/figures/hinh-15-t2-491.svg' | relative_url }}" alt="Hình vẽ giải bài T2/491 với tam giác ABC cân tại A và tam giác ABD">
<figcaption>Hình vẽ Bài T2/491.</figcaption>
</figure>

**Lời giải.** Trên cạnh $BC$ lấy điểm $E$ sao cho $BE = AD$. Khi đó $\triangle ABD = \triangle BAE$ (c.g.c) $\Rightarrow BD = AE;\ \widehat{ADB} = \widehat{BEA}$.

Do đó $\widehat{BEA} = \widehat{ADB} = 72^\circ,\ \widehat{ACE} = 36^\circ \Rightarrow \widehat{EAC} = 36^\circ \Rightarrow \triangle EAC$ cân tại $E \Rightarrow AE = EC$. Vậy ta có

$$BD = AE = EC = BC - BE = BC - AB = a - b.$$

Vậy chu vi tam giác $ABD$ là: $AB + AD + BD = b + b + a - b = a + b$. $\blacksquare$ *(Nguyễn Thị Trường)*

---

## Bài T3/491
*Tìm các số nguyên dương $n$ thỏa mãn điều kiện với mọi số nguyên dương $a$ là ước của $n$ thì $a + 2$ là ước của $n + 2$.*

**Lời giải.** Dễ thấy $n = 1$ thỏa mãn bài toán.

**Cách 1.** Xét $n > 1$, gọi $p$ là ước nguyên tố nhỏ nhất của $n$. Theo đề bài thì $n + 2$ chia hết cho $\dfrac{n}{p} + 2$, suy ra $(n + 2p) - (n + 2) = 2(p - 1)$ chia hết cho $\dfrac{n}{p} + 2$ (1).

- Nếu $n$ chẵn thì $p = 2$, từ (1) suy ra $2$ chia hết cho $\dfrac{n}{p} + 2$ (vô lí vì $\dfrac{n}{p} + 2 > 2$).
- Nếu $n$ lẻ thì $\dfrac{n}{p}$ lẻ, từ (1) suy ra $p - 1$ chia hết cho $\dfrac{n}{p} + 2$, nên $p - 1 \ge \dfrac{n}{p} + 2 \Rightarrow n \le p(p-3) < p^2$. Do đó $n = p$. Khi đó vì $1$ là ước của $p$ nên theo giả thiết thì $p + 2$ chia hết cho $3$, nghĩa là $p$ là số nguyên tố có dạng $3k + 1$ ($k \in \mathbb{N}^*$). Rõ ràng các số này thỏa mãn.

**Cách 2.**
- Nếu $n$ là số nguyên tố thì $n + 2$ chia hết cho $1 + 2 = 3$, suy ra $n$ là số nguyên tố dạng $3k + 1$ ($k \in \mathbb{N}^*$).
- Nếu $n$ là hợp số thì $n = ab$ với $1 < a \le b < n$. Do $n + 2 = a(b+2) - (2a-2)$ chia hết cho $b + 2$ và $2a - 2 < 2(b+2)$ nên $2a - 2 = b + 2 \Rightarrow b = 2a - 4$. Thay vào được $n = 2a^2 - 4a$, suy ra $n + 2 = 2a(a+2) - 8(a+2) + 18 \vdots (a+2) \Rightarrow 18 \vdots (a+2) \Rightarrow a \in \{4, 7, 16\}$. Thử cả ba trường hợp ($n = 16, 70, 448$) đều không thỏa mãn.

Vậy các số nguyên dương $n$ cần tìm là $1$ và tất cả các số nguyên tố có dạng $3k + 1$ ($k \in \mathbb{N}^*$). $\blacksquare$ *(Phạm Thị Bạch Ngọc)*

---

## Bài T4/491
*Cho tam giác $ABC$ nội tiếp đường tròn $(O)$ đường kính $AC$. Vẽ đường thẳng vuông góc với $AC$ tại $A$ và cắt đường thẳng $BC$ tại $K$. Lấy điểm $T$ trên cung nhỏ $AB$ ($T$ khác $A$ và $B$). Đường thẳng $KT$ cắt đường tròn $(O)$ tại điểm thứ hai $P$. Trên tiếp tuyến tại $T$ của đường tròn $(O)$ lấy hai điểm $I, J$ sao cho $KIA, KAJ$ là các tam giác cân tại $K$. Chứng minh rằng:*
a) $\widehat{TIP} = \widehat{TKJ}$.
b) Đường tròn $(O)$ và đường tròn ngoại tiếp tam giác $KPJ$ tiếp xúc với nhau.

<figure class="thtt-fig">
<img src="{{ '/public/thtt/495/figures/hinh-16-t4-491.svg' | relative_url }}" alt="Hình vẽ giải bài T4/491 với đường tròn (O) đường kính AC và đường tròn (KPJ)">
<figcaption>Hình vẽ Bài T4/491.</figcaption>
</figure>

**Lời giải.** Ta có $KA \perp AC$ nên $KA$ là tiếp tuyến của đường tròn $(O)$.

a) Xét $\triangle KAT$ và $\triangle KPA$ có góc $K$ chung, và $\widehat{KAT} = \widehat{KPA}$ (cùng chắn $\wideparen{AT}$) $\Rightarrow \triangle KAT \backsim \triangle KPA$ (g.g) $\Rightarrow \dfrac{KA}{KP} = \dfrac{KT}{KA} \Rightarrow \dfrac{KI}{KP} = \dfrac{KT}{KI}$ (vì $KA = KI$).

Từ đó suy ra $\triangle KIT \backsim \triangle KPI$ (c.g.c), nên $\widehat{KIT} = \widehat{IPK}$ (1). Mặt khác $KI = KJ (= KA)$ nên $\triangle KIJ$ cân tại $K$, ta có $\widehat{KIJ} = \widehat{KJI}$ (2). Từ (1) và (2) suy ra $\widehat{IPK} = \widehat{IJK}$, nên tứ giác $KIPJ$ nội tiếp. Vậy $\widehat{TIP} = \widehat{TKJ}$.

b) *Cách 1.* Gọi $O'$ là tâm đường tròn ngoại tiếp tam giác $KPJ$. Từ $KI = KJ$ và $O'I = O'J$, ta có $O'K \perp IJ$, mà $IJ \perp OT$ (tính chất tiếp tuyến), dẫn đến $OT \parallel O'K$. Suy ra $\widehat{OTP} = \widehat{O'KP}$ (đồng vị) $\Rightarrow \widehat{TOP} = \widehat{KO'P}$, do đó $O', O, P$ thẳng hàng. Vậy hai đường tròn $(O)$ và $(O')$ tiếp xúc nhau tại $P$.

*Cách 2.* Chứng minh tương tự a) ta có $\triangle KTJ \backsim \triangle KJP \Rightarrow \widehat{KTJ} = \widehat{KJP}$ (3). Kẻ tiếp tuyến $Px$ của đường tròn $(O)$, ta có $\widehat{xPT} = \widehat{ITP}$ (cùng chắn cung $\wideparen{TP}$) (4). Từ (3), (4) suy ra $\widehat{xPK} = \widehat{KJP}$, do đó $Px$ là tiếp tuyến của đường tròn $(O')$. Vậy $(O)$ và $(O')$ tiếp xúc nhau tại $P$. $\blacksquare$ *(Nguyễn Thanh Hồng)*

---

## Bài T5/491
*Tìm các cặp nghiệm nguyên $(x, y)$ thỏa mãn: $y^2 + 2y = 4x^2y + 8x + 7$.*

**Lời giải.** Phương trình tương đương với $y^2 - 2(2x^2 - 1)y - 8x - 7 = 0$. Coi đây là phương trình bậc hai đối với $y$, phương trình có nghiệm nguyên khi $\Delta' = 4(x^4 - x^2 + 2x + 2)$ là một số chính phương. Ta có

$$x^4 - x^2 + 2x + 2 = (x+1)^2\left[(x-1)^2 + 1\right].$$

- Nếu $x = -1$ thay vào phương trình được $y^2 - 2y + 1 = 0 \Leftrightarrow y = 1$; $(x; y) = (-1; 1)$.
- Nếu $x \ne -1$ phải có $(x-1)^2 + 1 = a^2$ ($a \in \mathbb{Z}$) $\Leftrightarrow (a-x+1)(a+x-1) = 1 \Rightarrow x = 1$.
- Với $x = 1$, ta được $y^2 - 2y - 15 = 0 \Leftrightarrow y = 5$ hoặc $y = -3$.

Vậy phương trình có ba cặp nghiệm nguyên là $(x; y) \in \{(-1; 1),\ (1; 5),\ (1; -3)\}$. $\blacksquare$ *(Nguyễn Anh Dũng)*

---

## Bài T6/491
*Giải hệ phương trình:*

$$\begin{cases} \log_2 x + \log_2 y + \log_2 z = 3 \\ \sqrt{x^2+4} + \sqrt{y^2+4} + \sqrt{z^2+4} = \sqrt{2}(x+y+z). \end{cases}$$

**Lời giải.** ĐK: $x, y, z > 0$. Từ phương trình đầu ta có $2^{\log_2 x + \log_2 y + \log_2 z} = 2^3 \Rightarrow xyz = 8$.

Áp dụng bất đẳng thức $(a+b) \le \sqrt{2(a^2+b^2)}$, ta có $\sqrt{x^2+4} + \sqrt{4x} \le \sqrt{2}\cdot\sqrt{x^2+4+4x} = \sqrt{2}(x+2)$. Tương tự với $y$ và $z$, cộng vế theo vế suy ra:

$$\sqrt{x^2+4} + \sqrt{y^2+4} + \sqrt{z^2+4} + 2(\sqrt{x}+\sqrt{y}+\sqrt{z}) \le \sqrt{2}(x+y+z) + 6\sqrt{2}$$

$$\Rightarrow \sqrt{x^2+4} + \sqrt{y^2+4} + \sqrt{z^2+4} \le \sqrt{2}(x+y+z) + \left[6\sqrt{2} - 2(\sqrt{x}+\sqrt{y}+\sqrt{z})\right] \le \sqrt{2}(x+y+z)$$

(vì với $xyz = 8$ thì $\sqrt{x}+\sqrt{y}+\sqrt{z} \ge 3\sqrt[6]{xyz} = 3\sqrt{2}$ theo BĐT Cauchy). Dấu bằng xảy ra khi $x = y = z = 2$. Thử lại thỏa mãn; đây là nghiệm duy nhất của bài toán. $\blacksquare$ *(Vũ Đình Hòa)*

---

## Bài T7/491
*Chứng minh rằng*

$$\lim_{n\to\infty}\sqrt{1 + 2\sqrt{1 + 3\sqrt{1 + \dots + \sqrt{1 + (n-1)\sqrt{n}}}}} = 3.$$

**Lời giải.**
**Cách 1.** Ta có $3 = \sqrt{1 + 2\cdot 4} = \sqrt{1 + 2\sqrt{1 + 3\sqrt{25}}} = \dots$ và bằng quy nạp ta có

$$\sqrt{1 + 2\sqrt{1 + 3\sqrt{1 + \dots \sqrt{1 + n\sqrt{(n+2)^2}}}}} = 3. \quad (1)$$

Từ đó $3 \ge \sqrt{1 + 2\sqrt{1 + 3\sqrt{1 + \dots + \sqrt{1 + (n-1)\sqrt{1+n}}}}}$ (2). Sử dụng bất đẳng thức $\sqrt{1+x\alpha} \le \sqrt{\alpha}\sqrt{x+1}$ ($x \ge 0,\ \alpha \ge 1$) (3) lặp lại $n$ lần từ (1) ta có:

$$3 \le (n+2)^{2^{-n}}\sqrt{1 + 2\sqrt{1 + 3\sqrt{1 + \dots + \sqrt{1 + (n-1)\sqrt{1+n}}}}}. \quad (4)$$

Từ (2), (4) và $\lim_{n\to\infty}(n+2)^{2^{-n}} = 1$, theo nguyên lý kẹp ta thu được giới hạn bằng $3$.

**Cách 2** *(Võ Minh Quân, 11 Toán, THPT chuyên Thăng Long, Đà Lạt, Lâm Đồng)*. Với $2 \le m \le n - 1$, đặt $x_m = \sqrt{1 + m\sqrt{1 + (1+m)\sqrt{1 + \dots + (n-2)\sqrt{1 + (n-1)\sqrt{1+n}}}}}$. Ta có $x_m^2 - (m+1)^2 = m[x_{m+1} - (m+2)]$, suy ra

$$|x_m - (m+1)| = m\frac{|x_{m+1} - (m+2)|}{|x_m + m + 1|} \le \frac{m}{m+2}|x_{m+1} - (m+2)|.$$

Sử dụng liên tiếp ta có $|x_2 - 3| \le \dfrac{2}{4}\cdot\dfrac{3}{5}\cdots\dfrac{n-2}{n}|x_{n-1} - n| = \dfrac{6\left|\sqrt{1+(n-1)\sqrt{1+n}} - n\right|}{n(n-1)} \xrightarrow{n\to\infty} 0$. Vậy $\lim_{n\to\infty} x_2 = 3$. $\blacksquare$ *(Trần Hữu Nam)*

---

## Bài T8/491
*Cho $m_a, m_b, m_c$ là độ dài các đường trung tuyến của một tam giác có chu vi bằng $2$ và bán kính đường tròn nội tiếp bằng $r$. Chứng minh rằng:*

$$\max\left\{1,\ 3\sqrt[3]{r}\right\} \le m_a + m_b + m_c < \frac{3}{\sqrt{2}}.$$

<figure class="thtt-fig">
<img src="{{ '/public/thtt/495/figures/hinh-17-t8-491.svg' | relative_url }}" alt="Tam giác ABC với các trung tuyến AM, BN, CP và hình bình hành ABDC">
<figcaption>Hình vẽ Bài T8/491.</figcaption>
</figure>

**Lời giải.** Xét $\triangle ABC$ với $p = \dfrac{1}{2}(a+b+c) = 1$. Dựng hình bình hành $ABDC$, từ bất đẳng thức tam giác ta có $2m_a < b+c;\ 2m_b < c+a;\ 2m_c < a+b \Rightarrow m_a + m_b + m_c < a + b + c$. Mặt khác $a < \dfrac{2}{3}(m_b+m_c)$, tương tự cho $b, c$, suy ra

$$\frac{3}{4}(a+b+c) < m_a + m_b + m_c < a + b + c \Rightarrow 1 < \frac{3}{2} < m_a + m_b + m_c < 2 < \frac{3}{\sqrt{2}}. \quad (1)$$

Sử dụng công thức Heron với $p = 1$ ta được $S_{ABC} = r = \sqrt{(1-a)(1-b)(1-c)}$. Từ công thức đường trung tuyến và BĐT Cauchy:

$$m_a^2 = \frac{(b^2+c^2-a^2) + (b^2+c^2)}{4} \ge \frac{(b+c)^2 - a^2}{4} = \frac{(a+b+c)(b+c-a)}{4} = 1 - a \Leftrightarrow m_a \ge \sqrt{1-a}.$$

Tương tự $m_b \ge \sqrt{1-b},\ m_c \ge \sqrt{1-c}$, suy ra

$$m_a + m_b + m_c \ge \sqrt{1-a} + \sqrt{1-b} + \sqrt{1-c} \ge 3\sqrt[6]{(1-a)(1-b)(1-c)} = 3\sqrt[3]{r}. \quad (2)$$

Đẳng thức xảy ra khi $a = b = c = \dfrac{2}{3}$. Từ (1) và (2) ta có đpcm. $\blacksquare$ *(Hồ Quang Vinh)*

---

## Bài T9/491
*Cho $a, b, c$ là ba số không âm thỏa mãn $a + b + c = 3$. Tìm giá trị lớn nhất của $P = a\sqrt{b^3+1} + b\sqrt{c^3+1} + c\sqrt{a^3+1}$.*

**Lời giải.** Áp dụng BĐT Cauchy ta có $a\sqrt{b^3+1} = a\sqrt{(b+1)(b^2-b+1)} \le \dfrac{1}{2}a(b^2+2)$. Tương tự cho hai số hạng còn lại, suy ra

$$P \le \frac{Q}{2} + a + b + c = \frac{Q}{2} + 3, \quad \text{với } Q = ab^2 + bc^2 + ca^2. \quad (1)$$

Không mất tính tổng quát giả sử $b$ nằm giữa $a$ và $c$, tức $(b-a)(b-c) \le 0$. Ta có $b(c+a)^2 - Q = abc + a(b-a)(c-b) \ge 0$, và

$$b(c+a)^2 = \frac{1}{2}\cdot 2b\cdot(c+a)^2 \le \frac{1}{2}\left(\frac{2b + 2(c+a)}{3}\right)^3 = 4. \quad (2)$$

Từ (1) và (2) suy ra $P \le \dfrac{4}{2} + 3 = 5$. Đẳng thức xảy ra khi $(a, b, c) \in \{(0,1,2), (1,2,0), (2,0,1)\}$. Vậy $\max P = 5$. $\blacksquare$ *(Nguyễn Minh Đức)*

---

## Bài T10/491
*Cho dãy số $(F_n)$ xác định bởi $F_n = 2^{2^n} + 1,\ \forall n \in \mathbb{N}$.*
a) Với mỗi $n \in \mathbb{N}$, gọi $q$ là một ước nguyên tố của $F_n$, chứng minh rằng $(q-1) \vdots 2^{n+1}$.
b) Với mỗi $n \in \mathbb{N},\ n \ge 2$, gọi $q$ là một ước nguyên tố của $F_n$, chứng minh rằng $(q-1) \vdots 2^{n+2}$.

**Lời giải** *(Dựa trên lời giải của bạn Nguyễn Danh Lân, 11A2, THPT chuyên Lê Quý Đôn, Đà Nẵng)*.
a) Vì $q \mid (2^{2^n}+1)$ nên $q$ lẻ. Gọi $h = \operatorname{ord}_q 2$. Do $2^{q-1} \equiv 1 \pmod q$ nên $h \mid (q-1)$. Vì $2^{2^n} \equiv -1 \pmod q \Rightarrow 2^{2^{n+1}} \equiv 1 \pmod q \Rightarrow h \mid 2^{n+1} \Rightarrow h = 2^m$ ($m \le n+1$). Nếu $m < n+1$ thì $h \mid 2^n \Rightarrow 2^{2^n} \equiv 1 \pmod q \Rightarrow 2 \equiv 0 \pmod q$ (mâu thuẫn). Vậy $h = 2^{n+1} \Rightarrow 2^{n+1} \mid (q-1)$.

b) Do $n \ge 2$ nên $q \equiv 1 \pmod 8$, do đó ký hiệu Legendre $\left(\dfrac{2}{q}\right) = (-1)^{\frac{q^2-1}{8}} = 1$. Vậy tồn tại $a$ lẻ để $a^2 \equiv 2 \pmod q$, suy ra $2^{\frac{q-1}{2}} \equiv a^{q-1} \equiv 1 \pmod q$. Theo câu a) thì $2^{n+1} = \operatorname{ord}_q 2 \mid \dfrac{q-1}{2}$, vậy $(q-1) \vdots 2^{n+2}$. $\blacksquare$ *(Đặng Hùng Thắng)*

---

## Bài T11/491
*Tìm tất cả các hàm số $f: \mathbb{R} \to \mathbb{R}$ thỏa mãn điều kiện:*

$$f(x)f(y) + f(xy) + f(x) + f(y) = f(x+y) + 2xy, \quad \forall x, y \in \mathbb{R}. \quad (1)$$

**Lời giải.** Thay $x = 0, y = 0$ vào (1) được $f(0) = 0$ hoặc $f(0) = -2$. Đặt $g(t) = f(t) + 1$, phương trình (1) viết thành:

$$g(x)g(y) + g(xy) = g(x+y) + 2xy + 1, \quad \forall x, y \in \mathbb{R}. \quad (2)$$

Thay $y = 0$ vào (2) được $[g(0)-1][g(x)+1] = 0,\ \forall x \in \mathbb{R}$. Nếu $f(0) = -2$ thì $g(x) \equiv -1$ (loại). Vậy $f(0) = 0$ và $g(0) = 1$.

Thay $x = 1, y = -1$ vào (2) được $[g(1)+1]g(-1) = 0 \Leftrightarrow g(1) = -1$ hoặc $g(-1) = 0$.
- Nếu $g(1) = -1$, thay $y = 1$ vào (2) được $g(x+1) = -2x - 1 \Rightarrow g(x) = -2x + 1 \Rightarrow f(x) = -2x$ (thỏa mãn).
- Nếu $g(1) = a \ne -1$ thì $g(-1) = 0$. Thay $y = 1$ vào (2) được $g(x+1) = (a+1)g(x) - 2x - 1$ (4); thay $x$ bởi $-x$ và $y = -1$ vào (2) được $g(x) = g(-x-1) + 2x + 1$ (5). Kết hợp (4), (5) suy ra $g(x) = (a+1)g(-x) + a(2x-1)$ (6) và $g(-x) = (a+1)g(x) + a(-2x-1)$ (7), dẫn đến $(a^2+2a)g(x) = 2a^2x + a^2 + 2a$ (8), nên $a \ne -2$.
  - Nếu $a \ne 0$ thì $g(x) = \dfrac{2a}{a+2}x + 1$. Thế vào (2) được $\dfrac{4(a^2-a-2)}{(a+2)^2}xy = 0,\ \forall x, y \Rightarrow a = 2 \Rightarrow g(x) = x + 1 \Rightarrow f(x) = x$ (thỏa mãn).
  - Nếu $a = 0$ thì từ (7) có $g(-x) = g(x)$. Thay $y = x$ và $y = -x$ vào (2) được $g^2(x) + g(x^2) = -2x^2 + 2$ và $g^2(x) + g(x^2) = g(2x) + 2x^2 + 1$, suy ra $g(2x) = -4x^2 + 1 \Rightarrow g(x) = -x^2 + 1 \Rightarrow f(x) = -x^2$ (thỏa mãn).

Vậy các hàm số cần tìm là $f(x) = -2x$, $f(x) = x$ và $f(x) = -x^2$. $\blacksquare$ *(Nguyễn Văn Mậu)*

---

## Bài T12/491
*Cho lục giác lồi $ABCDEF$ ngoại tiếp đường tròn $(O)$. Biết rằng tâm $O$ là tâm đường tròn ngoại tiếp của tam giác $ACE$. Chứng minh rằng đường tròn ngoại tiếp của các tam giác $OAD, OBE$ và $OCF$ còn có một điểm chung khác điểm $O$.*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/495/figures/hinh-18-t12-491-bo-de.svg' | relative_url }}" alt="Hình vẽ Bổ đề cho Bài T12/491">
<figcaption>Hình vẽ Bổ đề (Bài T12/491).</figcaption>
</figure>

**Lời giải.** Ta cần một bổ đề: *Nếu lục giác lồi $ABCDEF$ có $DC = DE;\ FE = FA;\ BA = BC$ và $\widehat{CDE} = \widehat{EFA} = \widehat{ABC}$ thì $AD, CF, EB$ đồng quy.*

*Chứng minh bổ đề.* Gọi $M, N, P$ là giao điểm của $AD, CF, EB$ với $CE, EA, AC$. Các tam giác $BAC, DCE, FEA$ cân và đồng dạng nên góc ở đáy đều bằng $\alpha$. Ta có

$$\frac{ME}{MC}\cdot\frac{NC}{NA}\cdot\frac{PA}{PE} = \frac{S(EAD)}{S(CAD)}\cdot\frac{S(CEB)}{S(AEB)}\cdot\frac{S(ACF)}{S(ECF)} = \frac{EA\cdot ED\sin(E+\alpha)}{CA\cdot CD\sin(C+\alpha)}\cdot\frac{CE\cdot CB\sin(C+\alpha)}{AE\cdot AB\sin(A+\alpha)}\cdot\frac{AC\cdot AF\sin(A+\alpha)}{EC\cdot EF\sin(E+\alpha)} = 1.$$

Theo định lí Ceva, $AD, BE, CF$ đồng quy.

<figure class="thtt-fig">
<img src="{{ '/public/thtt/495/figures/hinh-19-t12-491.svg' | relative_url }}" alt="Hình vẽ chính giải Bài T12/491 dùng phép nghịch đảo tâm O">
<figcaption>Hình vẽ Bài T12/491.</figcaption>
</figure>

*Trở lại bài toán T12.* Gọi $R$ là bán kính của $(O)$; $M, N, P, Q, R, S$ là tiếp điểm của $(O)$ với $AB, BC, CD, DE, DF, FA$; $A', B', C', D', E', F'$ là trung điểm của $SM, MN, NP, PQ, QR, RS$. Ta có $\overline{OA}\cdot\overline{OA'} = \dots = \overline{OF}\cdot\overline{OF'} = R^2$ (1), suy ra $(OAD), (OCF), (OEB)$ là ảnh của các đường thẳng $A'D', C'F', E'B'$ qua phép nghịch đảo $N_O^{R^2}$. Do $OA = OC = OE$ nên $OA' = OC' = OE'$, kéo theo $D'C' = D'E';\ F'E' = F'A';\ B'A' = B'C'$ và $\widehat{C'D'E'} = \widehat{E'F'A'} = \widehat{A'B'C'}$. Theo bổ đề, $A'D', C'F', E'B'$ đồng quy, suy ra $(OAD), (OCF), (OEB)$ cùng đi qua một điểm khác $O$. $\blacksquare$ *(Nguyễn Minh Hà)*

---

## Bài L1/491
*Một vật dao động điều hòa theo phương trình $x = A\cos(5\pi t + \varphi)$. Tại thời điểm $t$, vật nặng đang đi về phía vị trí cân bằng và tỉ số giữa thế năng và động năng của vật bằng $3$ ($\dfrac{W_t}{W_đ} = 3$). Sau đó $\dfrac{1}{60}\text{ s}$ thì tỉ số đó bằng bao nhiêu?*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/495/figures/hinh-20-l1-491.svg' | relative_url }}" alt="Vòng tròn lượng giác giải Bài L1/491">
<figcaption>Hình vẽ Bài L1/491.</figcaption>
</figure>

**Lời giải.** Tại thời điểm $t$, $\dfrac{W_t}{W_đ} = 3 \Rightarrow W_t = \dfrac{3}{4}W \Rightarrow x = \pm\dfrac{A\sqrt{3}}{2}$. Vì vật đang đi về phía vị trí cân bằng, ngọn vectơ quay ở $M$ hoặc $N$ hợp với trục hoành góc $\alpha = \dfrac{\pi}{6}$. Sau $\Delta t = \dfrac{1}{60}\text{ s}$, góc quay là $\Delta\varphi = \omega\Delta t = 5\pi\cdot\dfrac{1}{60} = \dfrac{\pi}{12}$, nên góc hợp với trục hoành là $\alpha' = \dfrac{\pi}{6} + \dfrac{\pi}{12} = \dfrac{\pi}{4}$. Lúc đó $x = \pm\dfrac{A\sqrt{2}}{2}$, suy ra $W_t = \dfrac{W}{2} \Rightarrow \dfrac{W_t}{W_đ} = 1$. $\blacksquare$ *(Đinh Thị Thái Quỳnh)*

---

## Bài L2/491
*Đặt điện áp $u = U_0\cos 2\pi f t$ ($U_0$ không đổi, $f$ thay đổi được) vào hai đầu đoạn mạch như hình vẽ. Khi $f = f_1$ và $f = f_2 = 2f_1$ thì công suất tiêu thụ là $P$ và điện áp tức thời $u_{AN}$ vuông pha với $u_{MB}$. Khi $f = f_3$ thì điện áp hiệu dụng giữa hai đầu cuộn cảm thuần đạt giá trị cực đại và công suất tiêu thụ của đoạn mạch là $140\text{ W}$. Giá trị công suất $P$ là bao nhiêu?*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/495/figures/hinh-21-l2-491.svg' | relative_url }}" alt="Sơ đồ mạch điện xoay chiều RLC của Bài L2/491">
<figcaption>Sơ đồ mạch điện Bài L2/491.</figcaption>
</figure>

**Lời giải.** Khi $f = f_1$ và $f = f_2 = 2f_1 \Rightarrow Z_1 = Z_2 \Leftrightarrow (Z_{L_1} - Z_{C_1})^2 = (Z_{L_2} - Z_{C_2})^2 \Rightarrow Z_{L_1} = \dfrac{Z_{C_1}}{3}$ (1).

Mặt khác $u_{AN}$ vuông pha với $u_{MB}$ nên $R^2 = Z_{L_1}\cdot Z_{C_1} \Rightarrow Z_{L_1} = \dfrac{R}{\sqrt{3}},\ Z_{C_1} = \sqrt{3}R$. Công suất tiêu thụ của mạch khi ấy:

$$P = \frac{U^2}{R^2 + (Z_{L_1}-Z_{C_1})^2}R = \frac{3U^2}{7R}. \quad (3)$$

Khi $f = f_3$ thì $U_{L\max}$ nên $Z_{C_3}^2 = Z_{L_3}Z_{C_3} - \dfrac{R^2}{2}$, suy ra $Z_{C_3} = \dfrac{R}{\sqrt{2}},\ Z_{L_3} = \sqrt{2}R$. Công suất của mạch lúc này là $P_0 = \dfrac{2U^2}{3R}$ (4). Từ (3) và (4) suy ra $P = 90\text{ W}$. $\blacksquare$ *(Nguyễn Xuân Quang)*
