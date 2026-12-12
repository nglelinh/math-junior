---
layout: thtt_article
title: "Giải bài kỳ trước (Bài T1/531 – T12/531, L1/531 – L2/531)"
slug: "06-giai-bai-ky-truoc-531"
section: "Giải bài kỳ trước"
author: "Nhiều tác giả"
issue: 535
month: 1
year: 2022
magazine_pages: "23–30"
pages: "23–30"
lang: vi
permalink: /thtt/535/06-giai-bai-ky-truoc-531/
---

<figure class="thtt-fig thtt-sec">
  <img src="{{ '/public/thtt/535/photos/sec-giai-bai-ky-truoc.webp' | relative_url }}" alt="Giải bài kỳ trước — Số 535">
</figure>

**Bài T1/531 (Lớp 6).** *Chứng tỏ rằng $(2^{m+1} + 1) \cdot (2^m + 1) \vdots 3$ với số tự nhiên $m$ tùy ý.*

**Lời giải.** Rõ ràng $2^m$ không chia hết cho $3$ với số tự nhiên $m$ tùy ý.

*Cách 1.* Nếu với số tự nhiên $m$ mà $2^m$ chia cho $3$ dư $2$, tức là $2^m = 3h + 2$ thì $2^m + 1 = 3h + 3 = 3(h + 1)$ chia hết cho $3$; nếu với số tự nhiên $m$ mà $2^m$ chia cho $3$ dư $1$, tức là $2^m = 3k + 1$ thì $2^{m+1} + 1 = 2 \cdot 2^m + 1 = 2(3k + 1) + 1 = 3(2k + 1)$ chia hết cho $3$, với $h, k$ là các số tự nhiên. Vậy tích $(2^{m+1} + 1)(2^m + 1)$ chia hết cho $3$ với số tự nhiên $m$ tùy ý.

*Cách 2.* Với số tự nhiên chẵn $m = 2v$ ta thấy $2^{m+1} = 2^{2v+1} = 2 \cdot 4^v \equiv 2 \pmod{3} \Rightarrow 2^{m+1} + 1 \equiv 0 \pmod{3} \Rightarrow (2^{m+1} + 1)(2^m + 1) \vdots 3$. Với số tự nhiên lẻ $m = 2v + 1$ thì $2^m = 2^{2v+1} = 2 \cdot 4^v \equiv 2 \pmod{3} \Rightarrow 2^m + 1 \equiv 0 \pmod{3} \Rightarrow (2^{m+1} + 1)(2^m + 1) \vdots 3$.

*Nhận xét.* 1) Sử dụng Cách 1 các bạn hãy chứng minh rằng: Tích $(2^m + 1)(2^{m+1} + 1)(2^{m+2} + 1)(2^{m+3} + 1)$ chia hết cho $45$ với số tự nhiên $m$ tùy ý.
2) Nhiều bạn ở Hà Nội, Hưng Yên, Nghệ An, Sóc Trăng có lời giải đúng.

*Nguyễn Việt Hải*

**Bài T2/531 (Lớp 7).** *Tìm tất cả các số nguyên dương $n$ sao cho khi viết $6^n + 1$ trong hệ thập phân ta được một số có tất cả các chữ số bằng nhau.*

**Lời giải.** *(Dựa trên lời giải của một số bạn).* Ta thử vài giá trị đầu tiên của $n$:
$$6^1 + 1 = 7,\quad 6^2 + 1 = 37,\quad 6^3 + 1 = 217,\quad 6^4 + 1 = 1297,\quad 6^5 + 1 = 7777,\quad 6^6 + 1 = 46657.$$

Ta thấy có $n = 1$ và $n = 5$ thỏa mãn bài toán. Bây giờ ta sẽ chứng minh $n \ge 6$ không thỏa mãn bài toán. Thật vậy, giả sử tồn tại giá trị $n \ge 6$ sao cho $6^n + 1 = \underbrace{a.a\dots a}_{k}$ thì $a = 7$ vì dễ thấy là $6^n$ luôn tận cùng bởi $6$ với mọi $n$ nguyên dương. Khi đó ta có:
$$(6^n + 1) - (6^5 + 1) = \underbrace{7.7\dots 7}_{k} - 7777.$$

Vế phải bằng $\underbrace{777\dots 7}_{k - 4}0000 = \underbrace{777\dots 7}_{k - 4} \times 5^4 \times 2^4$ là một số không chia hết cho $2^5$, còn vế trái bằng $6^5 \times (6^{n-5} - 1)$ là một số chia hết cho $2^5$, vô lý. Mâu thuẫn đó chứng tỏ hai giá trị $n = 1$ và $n = 5$ là hai giá trị duy nhất thỏa mãn bài toán.

*Nhận xét.* Nhiều bạn ở Sóc Trăng, Nghệ An, Hà Nội, Hà Tĩnh, Bắc Ninh tìm được ít nhất một giá trị $n$ thỏa mãn; trong đó có Đặng Ngọc Duy, Nguyễn Thị Ngân Hà, Đinh A Na và Lê Văn Quang Hiếu tìm thấy đủ hai giá trị $n$.

*Vũ Đình Hòa*

**Bài T3/531.** *Cho các số thực dương $a$ và $b$ thay đổi thỏa mãn đồng thời các điều kiện: $[a] = [b],\, a < b$. Chứng minh $\dfrac{1 + b^2}{1 + a^2} < 2{,}5$. (Trong đó kí hiệu $[x]$ là phần nguyên của $x$).*

**Lời giải.**

- Nếu $0 < a < 1$, do $[a] = [b]$ nên $0 < a < b < 1$. Khi đó $0 < a^2 < b^2 < 1 \Leftrightarrow 1 < 1 + a^2 < 1 + b^2 < 2$. Suy ra $\dfrac{1 + b^2}{1 + a^2} < \dfrac{2}{1} = 2 < 2{,}5$.
- Nếu $b > a \ge 1$. Do $[a] = [b]$ và $a < b$ nên $b - a < 1$, suy ra $b < a + 1 \Leftrightarrow b^2 < a^2 + 2a + 1$. Lại có $(1 - a)^2 \ge 0 \Leftrightarrow 1 + a^2 \ge 2a$ với mọi $a$. Nhận thấy:
$$\frac{1 + b^2}{1 + a^2} = 1 + \frac{b^2 - a^2}{1 + a^2} < 1 + \frac{(a + 1)^2 - a^2}{1 + a^2} = 1 + \frac{1 + 2a}{1 + a^2} < 1 + \frac{1 + 2a}{2a} \le 2 + \frac{1}{2a} < 2 + \frac{1}{2} = 2{,}5.$$

Do đó $\dfrac{1 + b^2}{1 + a^2} < 2{,}5$. Vậy BĐT đã được chứng minh.

*Nhận xét.* Tuyên dương các bạn ở Nghệ An, Sóc Trăng, Phú Thọ, Hà Tĩnh có lời giải tốt.

*Phạm Thị Bạch Ngọc*

**Bài T4/531.** *Cho hình vuông $ABCD$. Một góc vuông $xAy$ quay quanh $A$, có cạnh $Ax$ cắt các đường thẳng $BC$ và $CD$ theo thứ tự tại $M$ và $N$, cạnh $Ay$ cắt hai đường thẳng $BC$ và $CD$ theo thứ tự tại $P$ và $Q$. Đường thẳng $QM$ cắt $NP$ ở $R$. Gọi $I$ và $K$ theo thứ tự là trung điểm của $PN$ và $QM$. Chứng minh bốn điểm $I, B, K, D$ thẳng hàng.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/535/figures/fig-06-t4.svg' | relative_url }}" alt="Hình vẽ Bài T4/531: Hình vuông ABCD và góc vuông xAy quay quanh A">
</figure>

Áp dụng tính chất trung tuyến ứng với cạnh huyền trong tam giác vuông:

Trong tam giác vuông $ANP$ có $AI = \dfrac{NP}{2}$. Trong tam giác vuông $PCN$ có $CI = \dfrac{NP}{2}$. Suy ra $AI = CI$, do đó $I$ thuộc đường trung trực của $AC$.

Tương tự, trong tam giác vuông $AMQ$ có $AK = \dfrac{MQ}{2}$. Trong tam giác vuông $CMQ$ có $CK = \dfrac{MQ}{2}$. Suy ra $AK = CK$, do đó $K$ thuộc đường trung trực của $AC$. Mà theo tính chất hình vuông, $BD$ là trung trực của $AC$. Do đó bốn điểm $I, D, K, B$ thẳng hàng.

*Nhận xét.* 1) Giả thiết không dùng đến điểm $R$. 2) Bài toán không khó nên khá nhiều bạn lớp 8 ở Nghệ An, Hà Nội, Phú Thọ có lời giải tốt.

*Nguyễn Thanh Hồng*

**Bài T5/531.** *Cho $a, b, c$ là các số thực dương. Chứng minh rằng*
$$a^4 b + b^4 c + c^4 a + abc(a^3 + b^3 + c^3) \ge (a + b + c)(3abc - 1).$$

**Lời giải.** Bất đẳng thức phải chứng minh tương đương với
$$a^4 b + b^4 c + c^4 a + abc(a^3 + b^3 + c^3) + a + b + c \ge 3abc(a + b + c) \quad (1).$$

Trước hết ta chứng minh rằng: $a^3 + b^3 + c^3 \ge ab^2 + bc^2 + ca^2\ (2)$. Thật vậy, áp dụng bất đẳng thức Cauchy ta có: $a^3 + b^3 + b^3 \ge 3\sqrt[3]{a^3 b^3 b^3} = 3ab^2 \Rightarrow a^3 + 2b^3 \ge 3ab^2$. Tương tự: $b^3 + 2c^3 \ge 3bc^2;\, c^3 + 2a^3 \ge 3ca^2$. Cộng theo vế ba BĐT trên suy ra $(2)$, dấu đẳng thức xảy ra khi và chỉ khi $a = b = c$.

Áp dụng BĐT $(2)$, ta có:
$$\text{VT}(1) = a^4 b + b^4 c + c^4 a + abc(a^3 + b^3 + c^3) + a + b + c \ge a^4 b + b^4 c + c^4 a + abc(ab^2 + bc^2 + ca^2) + a + b + c$$
$$= (a^4 b + ab^2 c^3 + a) + (b^4 c + bc^2 a^3 + b) + (c^4 a + ca^2 b^3 + c) \quad (3).$$

Áp dụng bất đẳng thức Cauchy cho ba số dương với mỗi biểu thức trong từng dấu ngoặc của $\text{VP}(3)$, ta có:
$$\text{VT}(1) \ge \text{VP}(3) \ge 3a^2 bc + 3b^2 ca + 3c^2 ab = 3abc(a + b + c).$$

Bất đẳng thức $(1)$ được chứng minh, suy ra bất đẳng thức trong đầu bài được chứng minh. Dễ thấy dấu đẳng thức xảy ra khi và chỉ khi $a = b = c = 1$.

*Nhận xét.* Hầu hết các bạn ở Hà Nội, Phú Thọ, Nghệ An, Hà Tĩnh, Vĩnh Long đều giải bằng bất đẳng thức Cauchy cho ba hoặc sáu số thực dương.

*Nguyễn Anh Dũng*

**Bài T6/531.** *Chứng minh rằng nếu $a, b, c$ là các số thực dương thì trong ba phương trình sau có ít nhất một phương trình vô nghiệm:*
$$\sqrt{a + b}\,x^2 - 2\sqrt{a}\,x + \sqrt{c} = 0;\qquad \sqrt{b + c}\,x^2 - 2\sqrt{b}\,x + \sqrt{a} = 0;\qquad \sqrt{c + a}\,x^2 - 2\sqrt{c}\,x + \sqrt{b} = 0.$$

**Lời giải.**

*Cách 1 (chứng minh phản chứng).* Giả sử cả $3$ phương trình đều có nghiệm. Khi đó:
$$\begin{cases} \Delta'_1 = a - \sqrt{(a + b)c} \ge 0 \\ \Delta'_2 = b - \sqrt{(b + c)a} \ge 0 \\ \Delta'_3 = c - \sqrt{(c + a)b} \ge 0 \end{cases} \Leftrightarrow \begin{cases} a^2 \ge (a + b)c \\ b^2 \ge (b + c)a \\ c^2 \ge (c + a)b \end{cases} \Leftrightarrow \begin{cases} \dfrac{a}{c} \ge \dfrac{a + b}{a} \\ \dfrac{b}{a} \ge \dfrac{b + c}{b} \\ \dfrac{c}{b} \ge \dfrac{c + a}{c} \end{cases} \Rightarrow \frac{a}{c} + \frac{b}{a} + \frac{c}{b} \ge 3 + \frac{b}{a} + \frac{c}{b} + \frac{a}{c} \Leftrightarrow 0 \ge 3 \text{ (vô lý).}$$

Do đó điều giả sử là sai. Vậy trong ba phương trình có ít nhất một phương trình vô nghiệm.

*Cách 2 (chứng minh trực tiếp).* Do các phương trình trong bài toán không thay đổi qua phép hoán vị vòng quanh, nên ta có thể giả sử $c = \min\{a; b; c\}$. Khi đó xét phương trình $(3)$: $\sqrt{c + a}\,x^2 - 2\sqrt{c}\,x + \sqrt{b} = 0$. Ta có: $b(a + c) \ge c(c + c) = 2c^2 > c^2 \Rightarrow c < \sqrt{b(a + c)}$. Do đó $\Delta'_3 = c - \sqrt{(c + a)b} < 0$. Vậy $(3)$ vô nghiệm.

*Nhận xét.* Bài toán chỉ bất biến theo phép hoán vị vòng quanh $a \mapsto b \mapsto c \mapsto a$ nên không được giả thiết $a \ge b \ge c$, mà chỉ giả thiết một trong $3$ số là max (hoặc min). Nhiều bạn ở Hưng Yên, Bắc Ninh, Hà Nội, Kiên Giang, Thừa Thiên Huế, Bình Định, Tiền Giang, Đồng Tháp, Bà Rịa – Vũng Tàu, Sóc Trăng có lời giải ngắn gọn.

*Trần Hữu Nam*

**Bài T7/531.** *Cho tam giác $ABC$ có $AB = c,\, BC = a,\, CA = b$. Gọi $G$ là trọng tâm tam giác đó, chứng minh rằng: $\dfrac{GA^2}{bc} + \dfrac{GB^2}{ca} + \dfrac{GC^2}{ab} \ge 1$.*

**Lời giải** *(của bạn Hà Huy Hào).* Giả sử $x, y, z$ là các số thực; $M$ là một điểm bất kì trên mặt phẳng tam giác $ABC$. Ta có:
$$(x\overrightarrow{MA} + y\overrightarrow{MB} + z\overrightarrow{MC})^2 \ge 0 \quad (1).$$

Khai triển $(1)$ ta được:
$$x^2 MA^2 + y^2 MB^2 + z^2 MC^2 + 2xy\overrightarrow{MA}\cdot\overrightarrow{MB} + 2yz\overrightarrow{MB}\cdot\overrightarrow{MC} + 2zx\overrightarrow{MA}\cdot\overrightarrow{MC} \ge 0 \quad (1').$$

Theo định nghĩa tích vô hướng của hai vectơ và định lí hàm số côsin cho tam giác $AMB$ ta có: $2\overrightarrow{MA}\cdot\overrightarrow{MB} = 2MA \cdot MB\cos\widehat{AMB} = MA^2 + MB^2 - AB^2$. Vậy:
$$(1) \Leftrightarrow (1') \Leftrightarrow x^2 MA^2 + y^2 MB^2 + z^2 MC^2 + xy(MA^2 + MB^2 - AB^2) + yz(MB^2 + MC^2 - BC^2) + zx(MA^2 + MC^2 - AC^2) \ge 0$$
$$\Leftrightarrow (x + y + z)(xMA^2 + yMB^2 + zMC^2) \ge xyc^2 + yza^2 + zxb^2 \quad (2).$$

Chọn $x = a,\, y = b,\, z = c$ và $M \equiv G$, thay vào bất đẳng thức $(2)$ ta được:
$$(a + b + c)(aGA^2 + bGB^2 + cGC^2) \ge abc^2 + bca^2 + cab^2 = abc(c + a + b) \Leftrightarrow \frac{GA^2}{bc} + \frac{GB^2}{ac} + \frac{GC^2}{ab} \ge 1.$$

Dấu bằng xảy ra khi và chỉ khi $ABC$ là tam giác đều.

*Lời bình & Nhận xét.* Bạn Hà Huy Hào (10 Toán, THPT chuyên Bến Tre) đã vận dụng vectơ để chứng minh bất đẳng thức tổng quát; nhiều bạn khác ở Bà Rịa – Vũng Tàu, Đà Lạt, Hà Nội, Hà Tĩnh, Hưng Yên, Phú Thọ, Sóc Trăng, Thừa Thiên Huế, Vĩnh Phúc giải trực tiếp từ $(\overrightarrow{GA} + \overrightarrow{GB} + \overrightarrow{GC})^2 \ge 0$ hoặc công thức trung tuyến.

*Tạ Duy Phượng*

**Bài T8/531.** *Cho tam giác $ABC\ (AB < AC)$ nội tiếp trong đường tròn $(O)$. Tia phân giác góc $A$ cắt $(O)$ tại $D$, cắt $BC$ tại $E$. Gọi $M$ là trung điểm của $BC$, $H$ là hình chiếu của $M$ trên $AD$. Chứng minh $\sqrt{AD \cdot EH} = \dfrac{AC - AB}{2}$.*

**Lời giải** *(theo bạn Trần Minh Hoàng, 9E, THCS Nguyễn Trãi, Nghi Xuân, Hà Tĩnh và bạn Ngô Thị An Bình, 10A1, THPT chuyên Phan Bội Châu, TP. Vinh, Nghệ An).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/535/figures/fig-06-t8.svg' | relative_url }}" alt="Hình vẽ Bài T8/531: Tam giác ABC nội tiếp (O), tia phân giác AD và hình chiếu H của trung điểm M">
</figure>

Áp dụng tính chất đường phân giác trong tam giác $ABC$ ta được:
$$\frac{EB}{EC} = \frac{AB}{AC} \Rightarrow \frac{EB}{BC} = \frac{AB}{AB + AC};\quad \frac{EC}{BC} = \frac{AC}{AB + AC}.$$

Do đó:
$$\frac{AC - AB}{2} = \frac{(AB + AC) \cdot (EC - EB)}{2BC} = \frac{(AB + AC) \cdot EM}{BC} \quad (1).$$

Trong tam giác vuông $EMD$ ta có: $EM = \sqrt{EH \cdot ED}$. Mặt khác từ $\triangle DBE \sim \triangle DAB$ (g.g) suy ra:
$$\frac{S_{DBE}}{S_{DAB}} = \frac{EB^2}{AB^2} \Rightarrow \frac{ED}{AD} = \frac{EB^2}{AB^2} = \frac{BC^2}{(AB + AC)^2} \quad \left(\frac{EB}{AB} = \frac{EC}{AC} = \frac{EB + EC}{AB + AC} = \frac{BC}{AB + AC}\right)$$
$$\Rightarrow \sqrt{ED} = \frac{BC}{AB + AC} \cdot \sqrt{AD} \Rightarrow EM = \frac{BC}{AB + AC} \cdot \sqrt{AD \cdot EH} \quad (2).$$

Từ $(1)$ và $(2)$ suy ra $\sqrt{AD \cdot EH} = \dfrac{AC - AB}{2}$.

*Nhận xét.* Nhiều bạn ở Hà Nội, Hưng Yên, Phú Thọ, Quảng Bình, Thừa Thiên Huế, Lâm Đồng, Đồng Tháp, Bà Rịa – Vũng Tàu, Tây Ninh, Kiên Giang, Sóc Trăng, TP. Hồ Chí Minh có lời giải tốt.

*Hồ Quang Vinh*

**Bài T9/531.** *Giải phương trình $2021^x = 1 + 2019x + \log_{2021}(1 + 2020x)$.*

**Lời giải.** ĐK: $x > -\dfrac{1}{2020}$. Ta có:
$$2021^x = 1 + 2019x + \log_{2021}(1 + 2020x) \Leftrightarrow 2021^x + x = (1 + 2020x) + \log_{2021}(1 + 2020x)$$
$$\Leftrightarrow f(x) = f(\log_{2021}(1 + 2020x)) \quad (1)$$
trong đó $f(x) = 2021^x + x,\, x \in \mathbb{R}$. Chú ý nếu $x, y$ là các số thực thỏa mãn $x > y$ thì ta có $2021^x > 2021^y$, suy ra $f(x) > f(y)$. Do đó $(1)$ tương đương với
$$x = \log_{2021}(1 + 2020x) \Leftrightarrow 2021^x = 1 + 2020x \Leftrightarrow g(x) = 2021^x - 2020x - 1 = 0.$$

Mặt khác $g'(x) = 2021^x \cdot \ln 2021 - 2020,\, x \in \mathbb{R}$ là hàm số đồng biến. Do đó phương trình $g'(x) = 0$ có không quá một nghiệm, suy ra theo định lý Rolle, phương trình $g(x) = 0$ có không quá hai nghiệm. Ta thấy $g(1) = g(0) = 0$. Bởi vậy phương trình đã cho có đúng hai nghiệm $x = 0$ và $x = 1$.

*Nhận xét.* Đây là bài toán cơ bản về ứng dụng đạo hàm trong giải phương trình; đông đảo bạn đọc trên cả nước có lời giải đúng.

*Nguyễn Minh Đức*

**Bài T10/531.** *Tìm tất cả các cặp số nguyên dương $(m, n)$ nguyên tố cùng nhau sao cho $(2^m - 1)(2^n - 1)$ là một số chính phương.*

**Lời giải** *(của bạn Nguyễn Gia Khánh, 10 Toán 1, THPT chuyên Hưng Yên, Hưng Yên).* Do $(m, n)$ nguyên tố cùng nhau nên tồn tại $u, v$ nguyên dương sao cho $mu - nv = 1$. Xét $d = \text{ƯCLN}(2^m - 1; 2^n - 1)$. Ta có: $2^m \equiv 1 \pmod{d} \Rightarrow 2^{mu} \equiv 1 \pmod{d}$; $2^n \equiv 1 \pmod{d} \Rightarrow 2^{nv} \equiv 1 \pmod{d}$. Do đó:
$$2^{mu} - 2^{nv} \equiv 0 \pmod{d} \Rightarrow 2^{nv}(2^{mu - nv} - 1) = 2^{nv} \equiv 0 \pmod{d} \Rightarrow d \mid 2^{nv}.$$

Vì $d$ lẻ nên $d = 1$. Vậy $(2^m - 1; 2^n - 1) = 1$. Do đó $(2^m - 1)(2^n - 1)$ là số chính phương khi và chỉ khi $2^m - 1$ và $2^n - 1$ đều là số chính phương.

Nếu $m > 1$ thì $2^m - 1 \equiv -1 \pmod{4}$ nên không là số chính phương. Vậy $2^m - 1$ là số chính phương chỉ khi $m = 1$. Tương tự $2^n - 1$ là số chính phương chỉ khi $n = 1$. Vậy cặp $(m, n) = (1; 1)$ là cặp duy nhất thỏa mãn đề bài.

*Nhận xét.* Ngoài bạn Khánh, các bạn Trần Hữu Dương (Hưng Yên), Phan Trung Kiên (Bà Rịa – Vũng Tàu), Tô Gia Bảo (Lâm Đồng), Nguyễn Quang Huy (Thừa Thiên Huế), Phạm Mai Uyên (Tuyên Quang), Nguyễn Trần Hoàng (Quảng Bình) có lời giải tốt.

*Đặng Hùng Thắng*

**Bài T11/531.** *Tìm tất cả các hàm số $f : \mathbb{R} \to \mathbb{R}$ thỏa mãn $f(xf(y)) + y + f(x) = f(f(x + y)) + yf(x)\ (1)$ với mọi số thực $x, y$.*

**Lời giải** *(theo đa số các bạn).* Thay lần lượt $x = 0$ và $x = 1$ vào $(1)$, ta thu được:
$$f(0) + y + f(0) = f(f(y)) + yf(0),\ \forall y \in \mathbb{R} \Leftrightarrow f(f(y)) = 2f(0) + y - yf(0),\ \forall y \in \mathbb{R} \quad (2)$$
và
$$f(f(y)) + y + f(1) = f(f(1 + y)) + yf(1),\ \forall y \in \mathbb{R} \quad (3).$$

Thay $f(f(y))$ xác định theo $(2)$ vào $(3)$, ta thu được:
$$2f(0) + y - yf(0) + y + f(1) = f(f(1 + y)) + yf(1),\ \forall y \in \mathbb{R} \quad (4).$$

Thay $y$ bởi $1 + y$ vào $(2)$ ta được:
$$f(f(1 + y)) = 2f(0) + 1 + y - (1 + y)f(0) = f(0) + 1 + y - yf(0),\ \forall y \in \mathbb{R} \quad (5).$$

Thay $f(f(1 + y))$ xác định bởi $(5)$ vào $(4)$ ta có:
$$y[f(1) - 1] - f(1) + 1 - f(0) = 0,\ \forall y \in \mathbb{R} \Leftrightarrow \begin{cases} f(1) - 1 = 0 \\ -f(1) + 1 - f(0) = 0 \end{cases} \Leftrightarrow \begin{cases} f(1) = 1 \\ f(0) = 0 \end{cases}.$$

Thế $f(0) = 0$ vào $(2)$, ta thu được: $f(f(y)) = y,\, \forall y \in \mathbb{R}$ hay $f(f(x + y)) = x + y,\, \forall x, y \in \mathbb{R}$. Thế giá trị này vào $(1)$ ta thu được:
$$f(xf(y)) + y + f(x) = x + y + yf(x),\ \forall x, y \in \mathbb{R} \quad (6).$$

Thế $y = 1$ vào $(6)$ và sử dụng đẳng thức $f(1) = 1$, ta thu được: $f(x) + 1 + f(x) = x + 1 + f(x),\, \forall x \in \mathbb{R} \Leftrightarrow f(x) = x,\, \forall x \in \mathbb{R}$.

Thử lại, ta thấy hàm số $f(x) = x$ thỏa mãn điều kiện bài ra. Kết luận: Tất cả các hàm số $f : \mathbb{R} \to \mathbb{R}$ thỏa mãn điều kiện bài toán là $f(x) = x$.

*Nhận xét.* Nhiều bạn ở Bà Rịa – Vũng Tàu, Bình Định, Lâm Đồng, Hà Tĩnh, TP. Hồ Chí Minh, Thừa Thiên Huế, Hưng Yên, Phú Thọ, Tiền Giang, Tây Ninh có lời giải đúng.

*Nguyễn Văn Mậu*

**Bài T12/531.** *Cho tứ giác lồi $ABCD$. $(I_1), (I_2)$ lần lượt là đường tròn nội tiếp của các tam giác $ADC, BDC$. $T_1 T_2$ là tiếp tuyến chung ngoài khác $CD$ của $(I_1), (I_2)$ (trong đó $T_1$ thuộc $(I_1)$ và $T_2$ thuộc $(I_2)$). Chứng minh rằng $AT_1, BT_2, I_1 I_2$ đồng quy.*

**Lời giải** *(theo bạn Võ Nhật Minh, 12T1, THPT chuyên Quốc học Huế, Thừa Thiên Huế).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/535/figures/fig-06-t12.svg' | relative_url }}" alt="Hình vẽ Bài T12/531: Tứ giác lồi ABCD với hai đường tròn nội tiếp (I1), (I2) và tiếp tuyến chung ngoài T1T2">
</figure>

Gọi $M, E, Q$ theo thứ tự là tiếp điểm của $AD, DC, CA$ và $(I_1)$; $N, F, P$ theo thứ tự là tiếp điểm của $(I_2)$ và $BC, CD, DB$; $S_1, S_2$ theo thứ tự là giao điểm thứ hai của $AT_1, BT_2$ và $(I_1), (I_2)$; $X$ là giao điểm của $AT_1, BT_2$; $Y, Z$ theo thứ tự là hình chiếu của $D, C$ trên $I_1 I_2$.

Dễ thấy $D, I_1, M, E, Y$ cùng thuộc đường tròn đường kính $DI_1$. Dễ thấy các tam giác cân $EDM, EYT_1$ đồng dạng cùng hướng. Do đó $(ED, EY) \equiv (EM, ET_1) \pmod{\pi}$. Vậy
$$(MY, MT_1) \equiv (MY, MD) + (MA, MT_1) \equiv (EY, ED) + (EM, ET_1) \equiv 0 \pmod{\pi}.$$

Do đó $Y, M, T_1$ thẳng hàng. Tương tự các bộ ba điểm $(Y, P, T_2),\, (Z, Q, T_1),\, (Z, N, T_2)$ thẳng hàng.

Dễ thấy các tứ giác $MS_1 QT_1$ và $NS_2 PT_2$ điều hòa. Vậy
$$T_1(T_2 XYZ) = T_1(T_1 S_1 MQ) = (T_1 S_1 MQ) = -1 = (T_2 S_2 PN) = T_2(T_2 S_2 PN) = T_2(T_1 XYZ).$$

Do đó $X, Y, Z$ thẳng hàng. Điều đó có nghĩa là $AT_1, BT_2, I_1 I_2$ đồng quy.

*Nhận xét.* Bài toán này khó, ngoài bạn Minh chỉ có bạn Tô Gia Bảo (12T, THPT chuyên Thăng Long, TP. Đà Lạt, Lâm Đồng) tham gia giải.

*Nguyễn Minh Hà*

**Bài L1/531.** *Có bốn điểm theo thứ tự $O, M, N, P$ cùng nằm trên một sợi dây dài, đàn hồi, căng ngang. Biết $MN = 2NP$. Cho $O$ dao động điều hoà. Trên dây có sóng truyền đi với biên độ không đổi. Biết phương trình sóng tại $M$ và $P$ lần lượt là:*
$$u_M = a\cos\!\left(100t + \frac{2\pi}{3}\right) \quad \text{và} \quad u_P = a\cos\!\left(100t - \frac{2\pi}{3}\right).$$
*Hãy viết phương trình sóng tại $N$.*

**Lời giải.** Độ giảm pha của sóng khi truyền từ $M$ tới $P$ là:
$$\Delta\varphi_{MP} = \frac{2\pi \cdot MP}{\lambda} = \frac{2\pi}{3} - \left(-\frac{2\pi}{3}\right) = \frac{4\pi}{3}.$$

$MN = \dfrac{2}{3}MP$, nên $\Delta\varphi_{MN} = \dfrac{2}{3} \cdot \dfrac{4\pi}{3} = \dfrac{8\pi}{9}$.

Vậy $u_N = a\cos\!\left(100t + \dfrac{2\pi}{3} - \dfrac{8\pi}{9}\right) = a\cos\!\left(100t - \dfrac{2\pi}{9}\right)$.

*Nhận xét.* Chúc mừng các bạn Hồ Phạm Phú An (Đồng Tháp), Nguyễn Quỳnh Anh (Thừa Thiên Huế), Thái Hoàng Yến Nhi (TP. Hồ Chí Minh) đã có lời giải đúng.

*Đinh Thị Thái Quỳnh*

**Bài L2/531.** *Có ba dụng cụ gồm điện trở thuần $R = 30\ \Omega$, cuộn cảm thuần $L$ và tụ điện $C$. Đặt điện áp xoay chiều $u = U_0 \cos(\omega t + \varphi)\text{ (V)}$ lần lượt vào hai đầu đoạn mạch nối tiếp chứa $R, L$ và chứa $R, C$. Khi đó cường độ dòng điện trong mạch:*
$$i_1 = 6\cos\!\left(\omega t + \frac{\pi}{7}\right)\text{ (A)} \quad \text{và} \quad i_2 = 6\cos\!\left(\omega t + \frac{10\pi}{21}\right)\text{ (A)}.$$
*Đặt điện áp trên vào hai đầu đoạn mạch có $R, L, C$ mắc nối tiếp thì công suất tiêu thụ điện trên đoạn mạch lúc đó bằng bao nhiêu?*

**Lời giải.** Do $2$ trường hợp cường độ dòng điện hiệu dụng bằng nhau nên: $R^2 + Z_L^2 = R^2 + Z_C^2 \Rightarrow Z_L = Z_C$.

Như vậy $u_{RL}$ nhanh pha hơn cường độ dòng điện góc $\varphi_1$, còn $u_{RC}$ chậm pha hơn $i$ một góc $\varphi_2$, ta có: $\varphi_1 = \varphi_2 = \dfrac{1}{2}\left(\dfrac{10\pi}{21} - \dfrac{\pi}{7}\right) = \dfrac{\pi}{6}$. Từ công thức $\tan\varphi_1 = \dfrac{Z_L}{R}$, suy ra: $Z_L = \dfrac{R}{\sqrt{3}} = 10\sqrt{3}\ \Omega$.

Hiệu điện thế cực đại hai đầu mạch: $U_0 = 6 \cdot 10\sqrt{3} = 60\sqrt{3}\text{ V}$. Khi cả ba phần tử mắc nối tiếp, xảy ra cộng hưởng dòng nên: $I_0 = \dfrac{U_0}{R} = 2\sqrt{3}\text{ A}$.

Công suất tiêu thụ của đoạn mạch khi đó bằng: $P = \dfrac{U_0 I_0}{2} = 180\text{ W}$.

*Nhận xét.* Chỉ có bạn Hồ Phạm Phú An (12T1, THPT chuyên Nguyễn Quang Diêu, Đồng Tháp) có lời giải đúng.

*Nguyễn Xuân Quang*
