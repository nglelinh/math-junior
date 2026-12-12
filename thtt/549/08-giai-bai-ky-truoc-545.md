---
layout: thtt_article
title: "Giải bài kỳ trước (Số 545)"
slug: "08-giai-bai-ky-truoc-545"
section: "Giải bài kỳ trước"
author: "Nhiều tác giả"
issue: 549
month: 3
year: 2023
magazine_pages: "25–34"
pages: "25–34"
lang: vi
permalink: /thtt/549/08-giai-bai-ky-truoc-545/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/549/photos/sec-giai-bai-ky-truoc.webp' | relative_url }}" alt="Chuyên mục Giải bài kỳ trước">
</figure>

### Các lớp THCS

#### Bài T1/545
*Tìm các số nguyên dương $m$, $n$ sao cho $\dfrac{m^{12} }{1023m + n}$ và $\dfrac{n^{12} }{1023n + m}$ đều là các số nguyên tố.*

**Lời giải.** Giả sử $\dfrac{m^{12} }{1023m + n} = p$ với $p$ là số nguyên tố thì $m^{12} = p(1023m + n)$ (*).

Từ đó số nguyên tố $p$ phải là ước số của $m^{12}$, suy ra số nguyên tố $p$ phải là ước số của $m$ và $m \ge 2$. Đặt $m = pr$ với số nguyên dương $r$, thay vào đẳng thức (*) được:
$$pr m^{11} = p(1023m + n) \Leftrightarrow r m^{11} = 1023m + n \Leftrightarrow n = m(m^{10}r - 1023) \ge 2 \quad (**) \ (\text{do } m \ge 2).$$
Từ đó có $n \ge m$. Lập luận tương tự khi $\dfrac{n^{12} }{1023n + m} = q$ với $q$ là số nguyên tố, dẫn đến $m \ge n$. Như vậy $m = n$, thay vào đẳng thức (**) được:
$$1 = m^{10}r - 1023 \Leftrightarrow 2^{10} = m^{10}r \ge 2^{10}r \ (\text{do } m \ge 2),$$
suy ra $r = 1$ và $m = 2 = n = p$. Thử lại ta thấy $m = n = 2$ thỏa mãn đề bài.

*Nhận xét:* Một số bạn có hướng giải đúng nhưng viết nhầm hoặc lập luận chưa chặt chẽ. — **Nguyễn Việt Hải**

---

#### Bài T2/545
*Cho hình vuông $ABCD$, điểm $K$ thay đổi trên cạnh $AB$, $K$ không trùng với $A$. Dựng hình vuông $DKIE$, với $I$ cùng phía với $B$ so với bờ $AD$. Tính số đo góc $\widehat{EBI}$.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/549/figures/fig-08-1.svg' | relative_url }}" alt="Hình vẽ minh họa Bài T2/545: Hình vuông ABCD và hình vuông DKIE">
</figure>

Ta có $\widehat{CDE} = \widehat{ADK}$ (cùng phụ với góc $\widehat{CDK}$). Kết hợp với $KD = ED$, $AD = CD$, suy ra $\triangle AKD = \triangle CED$ (c.g.c) $\Rightarrow \widehat{DCE} = 90^\circ$.

Từ $\widehat{DCE} = 90^\circ$ ta suy ra ba điểm $B$, $C$, $E$ thẳng hàng. Gọi $H$ là hình chiếu vuông góc của $I$ trên cạnh $BC$. Xét hai tam giác vuông $IHE$ và $ECD$ có $\widehat{HEI} = \widehat{CDE}$ (cùng phụ với góc $\widehat{CED}$); $EI = DE$, suy ra $\triangle IHE = \triangle ECD$ (cạnh huyền – góc nhọn), dẫn đến $HE = CD$.

Mặt khác $CD = BC$ nên $HE = BC \Rightarrow CE + CH = HB + CH \Rightarrow CE = HB$. Lại có $HI = CE$ (do $\triangle IHE = \triangle ECD$) $\Rightarrow HI = HB$. Chứng tỏ rằng tam giác $HBI$ vuông cân tại $H$, suy ra $\widehat{HBI} = 45^\circ$ hay $\widehat{EBI} = 45^\circ$.

*Nhận xét:* Có thể phát biểu bài toán trên dưới dạng: điểm $I$ luôn thuộc một đường thẳng cố định. (Các bạn giải đúng đến từ Hưng Yên, Nghệ An, TP. Hồ Chí Minh.) — **Hồ Hải**

---

#### Bài T3/545
*Tìm tất cả các số nguyên dương $n$ sao cho $\sqrt{n + 1} + \sqrt{2^n + 1}$ là một số nguyên dương.*

**Lời giải.** Ta cần một bổ đề:

**Bổ đề.** *Nếu $a$ và $b$ là các số nguyên dương sao cho $\sqrt{a} + \sqrt{b}$ là một số nguyên dương thì $a$ và $b$ đồng thời là các số chính phương.*

*Chứng minh.* Giả sử $\sqrt{a} + \sqrt{b} = n$ trong đó $n$ là số nguyên dương. Khi đó:
$$b = (n - \sqrt{a})^2 = n^2 - 2n\sqrt{a} + a \Rightarrow \sqrt{a} = \frac{n^2 + a - b}{2n}.$$
Vậy $\sqrt{a}$ là số hữu tỷ, tức là $\sqrt{a} = \dfrac{p}{q}$ với $p, q$ là các số nguyên và $(p; q) = 1$. Do đó $a = \dfrac{p^2}{q^2}$, suy ra $q^2 \mid p^2$. Lại do $(p; q) = 1$ nên $q = 1$. Vậy $a = p^2$ là số chính phương. Tương tự $b$ cũng là số chính phương.

*Quay trở lại bài toán.* Giả sử $\sqrt{n + 1} + \sqrt{2^n + 1}$ là số nguyên dương. Khi đó theo bổ đề trên thì $n + 1$ và $2^n + 1$ là các số chính phương. Đặt $2^n + 1 = m^2$ với $m$ là số nguyên dương, ta được $2^n = (m - 1)(m + 1)$. Điều này tương đương với
$$\begin{cases} m - 1 = 2^x \\ m + 1 = 2^y \end{cases} \quad (\text{với } x, y \in \mathbb{N},\ x < y \text{ và } x + y = n).$$
Từ đây suy ra $2^y - 2^x = 2$. Nếu $x \ge 2$ thì $2^y - 2^x\ \vdots\ 4$ trong khi $2 \not\vdots 4$. Do đó $0 \le x \le 1$.
- Với $x = 0$ thì $2^y = 3$ (loại).
- Với $x = 1$ thì $2^y = 4$, do đó $y = 2$ và $n = 3$.

*Kết luận:* Vậy chỉ có giá trị $n = 3$ thỏa mãn bài toán. *(Các bạn giải tốt đến từ Phú Thọ, Hà Nội, Sơn La, Thanh Hóa, Nghệ An, Hà Tĩnh, TP. Hồ Chí Minh.)* — **Như Hoàng**

---

#### Bài T4/545
*Cho tam giác nhọn $ABC$ có $H$ là trực tâm. Chứng minh*
$$HA + HB + HC < \sqrt{\frac{2}{3} }(AB + BC + CA).$$

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/549/figures/fig-08-2.svg' | relative_url }}" alt="Hình vẽ minh họa Bài T4/545: Tam giác nhọn ABC có trực tâm H và hình bình hành ADHE">
</figure>

Do $\dfrac{2}{3} < \sqrt{\dfrac{2}{3} }$ nên ta chứng minh bài toán với hằng số tốt hơn:
$$HA + HB + HC < \frac{2}{3}(AB + BC + CA).$$
Thật vậy, lấy điểm $D$, $E$ tương ứng thuộc các đoạn $AC$, $AB$ sao cho $HD \parallel AB$ và $HE \parallel AC$. Khi đó $ADHE$ là hình bình hành. Áp dụng bất đẳng thức tam giác ta có:
$$AE + EH > HA \Rightarrow AD + AE > HA \quad (1).$$
Lại do $H$ là trực tâm tam giác $ABC$ nên suy ra $BH \perp HE$ và $CH \perp HD$. Do đó $BH < BE$ và $CH < CD$ (2).

Từ (1) và (2) suy ra $HA + HB + HC < AB + AC$ (3).

Hoàn toàn tương tự, ta có $HA + HB + HC < BC + CA$ (4) và $HA + HB + HC < AB + BC$ (5).

Từ (3), (4) và (5) suy ra $HA + HB + HC < \dfrac{2}{3}(AB + BC + CA)$. *(Các bạn giải tốt đến từ TP. Hồ Chí Minh, Nghệ An, Phú Thọ, Thanh Hóa.)* — **Nguyễn Thanh Hồng**

---

#### Bài T5/545
*Cho $a$, $b$, $c$, $d$ là các số thực dương. Chứng minh bất đẳng thức*
$$a^4 + b^4 + c^4 + d^4 - 4abcd \ge 4(a - b)^2\sqrt{abcd} \quad (*).$$

**Lời giải.**

*Cách 1.* Đặt vế trái của BĐT (*) là $L$, ta có:
$$2L = 2a^4 + 2b^4 + 2c^4 + 2d^4 - 8abcd = (a^2 - c^2)^2 + (c^2 - b^2)^2 + (a^2 - d^2)^2 + (d^2 - b^2)^2 + 2(ac - bd)^2 + 2(ad - bc)^2.$$
Áp dụng BĐT $x^2 + y^2 \ge \dfrac{1}{2}(x + y)^2$ (đẳng thức xảy ra khi $x = y$), ta có:
$$(a^2 - c^2)^2 + (c^2 - b^2)^2 \ge \frac{1}{2}(a^2 - b^2)^2;\qquad (a^2 - d^2)^2 + (d^2 - b^2)^2 \ge \frac{1}{2}(a^2 - b^2)^2;$$
$$2(ac - bd)^2 + 2(ad - bc)^2 \ge (ac - bd + ad - bc)^2 = [(a - b)(c + d)]^2.$$
Do đó:
$$2L \ge \frac{1}{2}(a^2 - b^2)^2 + \frac{1}{2}(a^2 - b^2)^2 + [(a - b)(c + d)]^2 = (a - b)^2\left[(a + b)^2 + (c + d)^2\right].$$
Áp dụng BĐT Cauchy ta có $(a + b)^2 + (c + d)^2 \ge 4ab + 4cd \ge 8\sqrt{abcd}$. Suy ra:
$$2L \ge (a - b)^2 \cdot 8\sqrt{abcd} \Leftrightarrow L \ge 4(a - b)^2\sqrt{abcd}.$$
Vậy BĐT (*) đã được chứng minh. Dấu bằng xảy ra khi $a = b = c = d$.

*Cách 2.* Sử dụng BĐT Cauchy và BĐT $|x| \ge x$, ta có:
$$\begin{aligned}
L &= (a - b)^4 + 2(ab - cd)^2 + 4ab(a - b)^2 + (c^2 - d^2)^2 \\
&\ge 2\sqrt{2}(a - b)^2 |ab - cd| + 4ab(a - b)^2 \\
&= (a - b)^2\left[2\sqrt{2}|cd - ab| + 4ab\right] \\
&\ge (a - b)^2\left[2(cd - ab) + 4ab\right] = (a - b)^2\left[2(ab + cd)\right] \ge 4(a - b)^2\sqrt{abcd}.
\end{aligned}$$
Dấu bằng xảy ra khi $a = b = c = d$. *(Tuyên dương Trần Việt Anh – Hà Nội, Lương Thị Hải Yến – Nghệ An.)* — **Phạm Thị Bạch Ngọc**

---

### Các lớp THPT

#### Bài T6/545
*Giải phương trình $(x^2 + 3x + 3)\sqrt{2x^2 + x + 1} - x^3 - 4x^2 - 12x = 9$.*

**Lời giải.** Nhận thấy $2x^2 + x + 1 > 0,\ \forall x$ nên $\sqrt{2x^2 + x + 1}$ luôn xác định. Phương trình tương đương với:
$$\left[x^2 + 4x + 4 - (x + 2) + 1\right]\sqrt{2x^2 + x + 1} - \left[x^3 + 6x^2 + 12x + 8 - (2x^2 + x + 1) + x + 2\right] = 0$$
$$\Leftrightarrow \left[(x + 2)^2 - (x + 2) + 1\right]\sqrt{2x^2 + x + 1} - \left[(x + 2)^3 - (2x^2 + x + 1) + x + 2\right] = 0.$$
Đặt $a = x + 2$; $b = \sqrt{2x^2 + x + 1}$ ($b > 0$). Ta được:
$$(a^2 - a + 1)b - (a^3 - b^2 + a) = 0 \Leftrightarrow a^2(b - a) + b(b - a) + b - a = 0 \Leftrightarrow (b - a)(a^2 + b + 1) = 0 \Leftrightarrow b - a = 0$$
(vì $a^2 + b + 1 > 0$).

Ta có $b - a = 0 \Leftrightarrow \sqrt{2x^2 + x + 1} = x + 2 > 0 \Leftrightarrow 2x^2 + x + 1 = (x + 2)^2 \Leftrightarrow x^2 - 3x - 3 = 0 \Leftrightarrow x = \dfrac{3 \pm \sqrt{21} }{2}$ (thỏa mãn $x + 2 > 0$).

Vậy phương trình có tập hợp nghiệm là $\left\{\dfrac{3 - \sqrt{21} }{2};\ \dfrac{3 + \sqrt{21} }{2}\right\}$.

*Nhận xét:* Có thể giải bằng cách phân tích thành tích:
$$\left(x^2 + 4x + 5 + \sqrt{2x^2 + x + 1}\right)\left(\sqrt{2x^2 + x + 1} - x - 2\right) = 0.$$
*(Nhiều bạn ở Hà Tĩnh, Hưng Yên, Đà Nẵng, Nghệ An, Vĩnh Phúc, Thanh Hóa, Phú Thọ, Thừa Thiên Huế có lời giải tốt.)* — **Nguyễn Anh Dũng**

---

#### Bài T7/545
*Ký hiệu $[x]$ là số nguyên lớn nhất không lớn hơn $x$. Cho $\{x\} = x - [x]$. Tìm tất cả các bộ ba số thực $(x; y; z)$ thỏa mãn hệ phương trình*
$$\begin{cases} x + [y] + \{z\} = 1{,}1 & (1) \\ \{x\} + y + [z] = 2{,}2 & (2) \\ [x] + \{y\} + z = 3{,}3 & (3). \end{cases}$$

**Lời giải.** Cộng vế với vế của (1), (2), (3) ta được:
$$x + [x] + \{x\} + y + [y] + \{y\} + z + [z] + \{z\} = 6{,}6 \Leftrightarrow 2(x + y + z) = 6{,}6 \Leftrightarrow x + y + z = 3{,}3 \quad (4).$$
Cộng (1) với (2) ta được $x + \{x\} + y + [y] + [z] + \{z\} = 3{,}3 \Leftrightarrow x + y + z + [y] + \{x\} = 3{,}3$.

Kết hợp với (4) ta được $[y] + \{x\} = 0$ hay $\{x\} = -[y]$. Vậy $\{x\}$ là một số nguyên. Nhưng $0 \le \{x\} = x - [x] < 1$ nên $\{x\} = 0$, vậy $x$ là số nguyên. Suy ra $[y] = 0$.

Thay $[y] = 0$ vào (1) ta được $x + \{z\} = 1{,}1$. Vì $x$ là số nguyên nên $\{z\} = 0{,}1$ và $x = [x] = 1$.

Thay $\{x\} = 0$ vào (2) ta được $y + [z] = 2{,}2$. Vì $[y] = 0$ nên $0 \le y < 1$. Suy ra $y = 0{,}2$ và $[z] = 2$. Vậy $z = [z] + \{z\} = 2 + 0{,}1 = 2{,}1$.

**Đáp số:** $x = 1$; $y = 0{,}2$; $z = 2{,}1$.

*Nhận xét:* Đây là bài 3.6.2 trong [1] (*Phần nguyên và ứng dụng trong giải toán*, NXBGDVN 2020). Hai bài tập tương tự: (1) Chứng minh tồn tại vô số số vô tỉ mà $x\{x\} = [x]$ (Crux M475); (2) Giải hệ $x + [y] + \{z\} = 200{,}0$, $\{x\} + y + [z] = 190{,}1$, $[x] + \{y\} + z = 178{,}8$ (Vô địch Australia 1999, đáp số $x = 94{,}65$; $y = 105{,}45$; $z = 84{,}35$). *(Đông đảo bạn đọc cả nước giải đúng.)* — **Tạ Duy Phượng**

---

#### Bài T8/545
*Cho hai đoạn thẳng $AB$ và $CD$ cắt nhau tại $M$. Kẻ $Bx \parallel AC$ và $Cy \parallel BD$, chúng cắt nhau tại $N$. Gọi $E$, $F$ lần lượt là trung điểm của $BC$, $AD$. Chứng minh $EF$ song song với $MN$ hoặc $EF$ trùng $MN$.*

**Lời giải.** *(Theo cách giải của bạn Bạch Thái Sơn, 10A2, THPT chuyên Vĩnh Phúc, Vĩnh Phúc.)*

Gọi $I$ là giao điểm của $AC$ và $BD$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/549/figures/fig-08-3.svg' | relative_url }}" alt="Hình vẽ minh họa Bài T8/545 Trường hợp 1: AD song song BC">
</figure>

- **Trường hợp 1:** $AD \parallel BC$. Theo bổ đề hình thang thì các điểm $M$, $E$, $I$, $F$ thẳng hàng. Mặt khác vì $BN \parallel IC$, $IB \parallel CN$ nên tứ giác $BNCI$ là hình bình hành, suy ra $N$, $E$, $I$ thẳng hàng. Từ đó $MN$ trùng với $EF$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/549/figures/fig-08-4.svg' | relative_url }}" alt="Hình vẽ minh họa Bài T8/545 Trường hợp 2: AD cắt BC, dùng đường thẳng Gauss">
</figure>

- **Trường hợp 2:** $AD$ cắt $BC$. Gọi $K$ là trung điểm của $MI$. Sử dụng định lý về đường thẳng Gauss cho tứ giác toàn phần $BMCI.AD$ với $BM$ cắt $CI$ tại $A$, $CM$ cắt $BI$ tại $D$, ta thu được ba điểm $K$, $E$, $F$ thẳng hàng.

Vì $BN \parallel CI$, $CN \parallel BI$ nên tứ giác $BNCI$ là hình bình hành, suy ra $E$ là trung điểm của $BC$, đồng thời $E$ là trung điểm của $NI$. Lại vì $K$ là trung điểm của $MI$ nên $KE \parallel MN$. Từ đó $EF \parallel MN$. Kết luận của bài toán được chứng minh hoàn toàn.

*Nhận xét:* Định lý về đường thẳng Gauss: cho tứ giác toàn phần $ABCD.EF$ ($AB \cap CD = E$, $AD \cap BC = F$) thì trung điểm của $AC$, $BD$, $EF$ thẳng hàng. *(Các bạn giải đúng khác đến từ Hưng Yên, Thanh Hóa, Nghệ An, Hà Tĩnh, Quảng Nam, Đà Nẵng, Vĩnh Long.)* — **Hồ Quang Vinh**

---

#### Bài T9/545
*Tìm giá trị lớn nhất của biểu thức $\dfrac{3a + 2b + c}{(a + b)(a + c)(b + c)}$, trong đó $a$, $b$, $c$ là ba số thực dương thỏa mãn $3bc + 4ac + 5ba \le 6abc$.*

**Lời giải.** Đặt $P = \dfrac{3a + 2b + c}{(a + b)(a + c)(b + c)}$. Từ giả thiết và bất đẳng thức Cauchy ta có:
$$6 \ge \frac{3}{a} + \frac{4}{b} + \frac{5}{c} = \left(\frac{1}{a} + \frac{1}{b}\right) + 3\left(\frac{1}{b} + \frac{1}{c}\right) + 2\left(\frac{1}{c} + \frac{1}{a}\right) \ge \frac{4}{a + b} + \frac{12}{b + c} + \frac{8}{c + a}.$$
Suy ra:
$$\frac{1}{a + b} + \frac{3}{b + c} + \frac{2}{c + a} \le \frac{3}{2} \quad (*).$$
Ta có:
$$P = \frac{a + c}{(a + b)(a + c)(b + c)} + \frac{2(a + b)}{(a + b)(a + c)(b + c)} = \frac{1}{b + c}\left(\frac{1}{a + b} + \frac{2}{a + c}\right).$$
Áp dụng bất đẳng thức Cauchy ta có:
$$3P = \frac{3}{b + c}\left(\frac{1}{a + b} + \frac{2}{a + c}\right) \le \left(\frac{\dfrac{3}{b + c} + \dfrac{1}{a + b} + \dfrac{2}{a + c} }{2}\right)^2 \overset{\text{do } (*)}{\le} \left(\frac{\frac{3}{2} }{2}\right)^2 = \frac{9}{16} \Rightarrow P \le \frac{3}{16}.$$
Dấu bằng xảy ra khi $\begin{cases} a = b = c = 2 \\ \dfrac{3}{b + c} = \dfrac{1}{a + b} + \dfrac{2}{a + c} \end{cases} \Leftrightarrow a = b = c = 2$. Vậy $\max P = \dfrac{3}{16}$. *(Nhiều bạn đọc có lời giải ngắn gọn.)* — **Trần Hữu Nam**

---

### Tiến tới Olympic Toán

#### Bài T10/545
*Với $n \in \mathbb{N}^*$, ta viết lên bảng $3n + 1$ số nguyên dương đầu tiên $1, 2, 3, \dots, 3n + 1$. Sau đó, mỗi lượt ta sẽ chọn ra 4 số chẳng hạn là $a$, $b$, $c$, $d$, ta xóa bốn số này và ghi lại số có giá trị là $64(a + b + c + d)$. Sau $n$ lượt như vậy, trên bảng còn đúng một số. Chứng minh rằng dù ta có thực hiện theo bất cứ cách nào thì số còn lại vẫn lớn hơn $\dfrac{64}{625}n^5$.*

**Lời giải.** *(Của bạn Trần Minh Hoàng, 10T1, THPT chuyên Hà Tĩnh, Hà Tĩnh.)*

*Nhận xét:* Với $a, b, c, d > 0$ ta có bất đẳng thức:
$$\sqrt[4]{a} + \sqrt[4]{b} + \sqrt[4]{c} + \sqrt[4]{d} \le \sqrt[4]{64(a + b + c + d)}.$$
Thật vậy, theo bất đẳng thức Hölder ta có:
$$\left(\sqrt[4]{a}\cdot 1\cdot 1\cdot 1 + \sqrt[4]{b}\cdot 1\cdot 1\cdot 1 + \sqrt[4]{c}\cdot 1\cdot 1\cdot 1 + \sqrt[4]{d}\cdot 1\cdot 1\cdot 1\right)^4 \le (a + b + c + d)(1^4 + 1^4 + 1^4 + 1^4)^3$$
$$\Leftrightarrow \sqrt[4]{a} + \sqrt[4]{b} + \sqrt[4]{c} + \sqrt[4]{d} \le \sqrt[4]{64(a + b + c + d)}.$$
Từ đó ta thấy nếu trong một dãy $m$ số dương, ta thay 4 số $a, b, c, d$ bằng 1 số có giá trị là $64(a + b + c + d)$ thì tổng căn bậc 4 của $m - 3$ số này sẽ không giảm. Thành thử ký hiệu $S$ là số cuối cùng thì sau $n$ lượt xóa ta có $\sqrt[4]{S} \ge \sum_{k=1}^{3n+1} \sqrt[4]{k}$ (1).

Xét hàm số $f(x) = \dfrac{4}{5}x^{5/4}$. Với mỗi $0 \le k \le 3n$ theo định lý số gia giới nội (Lagrange) tồn tại $c$ với $k < c < k + 1$ sao cho:
$$f(k + 1) - f(k) = f'(c)(k + 1 - k) \Rightarrow \frac{4}{5}(k + 1)^{5/4} - \frac{4}{5}k^{5/4} = \sqrt[4]{c} < \sqrt[4]{k + 1}$$
$$\Rightarrow \sum_{k=0}^{3n}\left(\frac{4}{5}(k + 1)^{5/4} - \frac{4}{5}k^{5/4}\right) < \sum_{k=0}^{3n}\sqrt[4]{k + 1} \Leftrightarrow \frac{4}{5}(3n + 1)^{5/4} < \sum_{k=1}^{3n+1}\sqrt[4]{k} \quad (2).$$
Từ (1) và (2) suy ra $\sqrt[4]{S} > \dfrac{4}{5}(3n + 1)^{5/4} \Rightarrow S > \dfrac{4^4}{5^4}(3n + 1)^5 > \dfrac{3^5 4^4}{5^4}n^5 = \dfrac{62208}{625}n^5 > \dfrac{64}{625}n^5$.

*Nhận xét:* Ngoài bạn Hoàng, chỉ có bạn Lê Tuấn Nghĩa (THPT chuyên Hưng Yên) có lời giải tốt. — **Đặng Hùng Thắng**

---

#### Bài T11/545
*Cho dãy số thực dương $(x_n)$ thỏa mãn điều kiện*
$$\frac{2}{x_n + 2} + \frac{1}{x_{n+1} + 2} + \frac{1}{x_{n+1} } = 1,\quad n = 0, 1, 2, \dots$$
*Chứng minh rằng dãy $(x_n)$ có giới hạn hữu hạn và tìm giới hạn đó.*

**Lời giải.** *(Dựa theo đa số các bạn.)* Sử dụng biến đổi:
$$\frac{2}{x_n + 2} + \frac{1}{x_{n+1} + 2} + \frac{1}{x_{n+1} } = 1 \Leftrightarrow \frac{2x_{n+1}(x_{n+1} + 2) + x_{n+1}(x_n + 2) + (x_n + 2)(x_{n+1} + 2)}{x_{n+1}(x_n + 2)(x_{n+1} + 2)} = 1$$
$$\Leftrightarrow x_n x_{n+1}^2 - 4x_{n+1} - 2x_n - 4 = 0 \quad (1).$$
Xét (1) như phương trình bậc hai theo $x_{n+1}$, có nghiệm dương duy nhất:
$$x_{n+1} = \frac{2 + \sqrt{2x_n^2 + 4x_n + 4} }{x_n}.$$
Xét hàm số $f(x) = \dfrac{2 + \sqrt{2x^2 + 4x + 4} }{x}$, $x > 0$. Ta thấy:
$$f'(x) = \frac{-2x - 4 - 2\sqrt{2x^2 + 4x + 4} }{x^2\sqrt{2x^2 + 4x + 4} } < 0,\quad \forall x \in (0; +\infty),$$
tức là $f(x)$ là hàm số nghịch biến trong $(0; +\infty)$ và $f(1 + \sqrt{3}) = 1 + \sqrt{3}$.

Nhận xét rằng $x_n > 1$ với mọi $n \ge 1$ nên $x_{n+1} < f(1),\ \forall n \ge 1$. Xét các trường hợp ứng với giá trị ban đầu $x_0$ của dãy:
- **Trường hợp 1:** Khi $x_0 = 1 + \sqrt{3}$ thì $x_n = 1 + \sqrt{3}$ với mọi $n = 1, 2, 3, \dots$
- **Trường hợp 2:** Khi $0 < x_0 < 1 + \sqrt{3}$:
  - Nếu $x_0 = x_2$ thì $0 < x_0 = x_2 = \dots < 1 + \sqrt{3} < \dots = x_3 = x_1$.
  - Nếu $x_0 > x_2$ thì $0 < \dots < x_2 < x_0 < 1 + \sqrt{3} < x_1 < x_3 < \dots < f(1)$.
  - Nếu $x_0 < x_2$ thì $0 < x_0 < x_2 < \dots < 1 + \sqrt{3} < \dots < x_3 < x_1$.
- **Trường hợp 3:** Khi $x_0 > 1 + \sqrt{3}$ ta cũng có kết luận tương tự.

*Kết luận:* Các dãy $(x_{2n})$ và $(x_{2n+1})$ lần lượt là các dãy đơn điệu bị chặn nên đều hội tụ. Gọi các giới hạn tương ứng là $a$ và $b$, ta có hệ phương trình:
$$\begin{cases} a = \dfrac{2 + \sqrt{2b^2 + 2b + 4} }{b} \\ b = \dfrac{2 + \sqrt{2a^2 + 2a + 4} }{a} \end{cases} \quad (\text{chính xác là } 4b, 4a).$$
Hệ này có nghiệm duy nhất $a = b = 1 + \sqrt{3}$. Vậy $\lim_{n\to\infty} x_n = 1 + \sqrt{3}$. *(Các bạn giải đúng đến từ Bình Định, Hà Tĩnh, Quảng Bình, Quảng Nam.)* — **Nguyễn Văn Mậu**

---

#### Bài T12/545
*Cho tam giác $ABC$, $(I)$ là đường tròn nội tiếp. $D$, $E$, $F$ theo thứ tự là tiếp điểm của $(I)$ và $BC$, $CA$, $AB$. $A'$, $B'$, $C'$ theo thứ tự là điểm đối xứng của $A$, $B$, $C$ qua $EF$, $FD$, $DE$. $X = EB' \cap FC'$, $Y = FC' \cap DA'$, $Z = DA' \cap EB'$. Chứng minh rằng trực tâm của tam giác $XYZ$ là tâm đường tròn Euler của tam giác $DEF$.*

**Lời giải.** Ta cần có ba bổ đề.

**Bổ đề 1.** *Cho tam giác $ABC$, $(O)$ là đường tròn ngoại tiếp. $BE$, $CF$ là các đường cao. $M$, $N$ theo thứ tự là trung điểm của $AB$, $AC$. $K$ là giao điểm của $MN$ và $EF$. $S$ là giao điểm của các tiếp tuyến với $(O)$ tại $A$, $C$. $T$ là điểm đối xứng của $S$ qua $AC$. Khi đó $B$, $T$, $K$ thẳng hàng.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/549/figures/fig-08-5.svg' | relative_url }}" alt="Hình vẽ minh họa Bổ đề 1 bài T12/545">
</figure>

*Chứng minh.* Gọi $H = BC \cap EF$; $L = BE \cap CT$. Dễ thấy $\triangle AEF \sim \triangle ABC$. Do đó $\widehat{AEF} = \widehat{ABC} = \widehat{ACS}$. Điều đó có nghĩa là $EK \equiv EF \parallel CT$. Vậy các điều kiện sau tương đương:
1) $B$, $T$, $K$ thẳng hàng;
2) $E(BCTK) = C(BETK)$;
3) $E(LCTK) = C(HETK)$;
4) $E(LCTK) = C(EHKT)$;
5) $\dfrac{\overline{TL} }{\overline{TC} } = \dfrac{\overline{KE} }{\overline{KH} }$;
6) $\dfrac{\overline{NE} }{\overline{NC} } = \dfrac{\overline{KE} }{\overline{KH} }$;
7) $KN \parallel HC$ (đúng).

**Bổ đề 2.** *Cho tam giác $ABC$. Các cặp điểm $A_0, A_1$; $B_0, B_1$; $C_0, C_1$ theo thứ tự thuộc $BC$, $CA$, $AB$ sao cho $AA_0$, $BB_0$, $CC_0$ đồng quy và $AA_1$, $BB_1$, $CC_1$ đồng quy. $C_2$ là giao điểm của $A_0B_0$ và $A_1B_1$, $B_2$ là giao điểm của $A_0C_0$ và $A_1C_1$. Khi đó $A$, $C_2$, $B_2$ thẳng hàng.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/549/figures/fig-08-6.svg' | relative_url }}" alt="Hình vẽ minh họa Bổ đề 2 bài T12/545">
</figure>

*Chứng minh.* Dễ thấy $A_0(A_1AB_2C_2) = A_0(A_1AC_0B_0) = -1 = A_1(A_0AC_1B_1) = A_1(A_0AB_2C_2)$. Do đó $A$, $B_2$, $C_2$ thẳng hàng.

**Bổ đề 3.** *Cho tam giác $ABC$; $O$ là tâm đường tròn Euler. $M$, $N$, $P$ theo thứ tự là trung điểm của $BC$, $CA$, $AB$. $D$, $E$, $F$ theo thứ tự là hình chiếu của $A$, $B$, $C$ trên $BC$, $CA$, $AB$. $X = NP \cap EF$; $Y = FD \cap PM$; $Z = MN \cap DE$. Khi đó $O$ là trực tâm của tam giác $XYZ$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/549/figures/fig-08-7.svg' | relative_url }}" alt="Hình vẽ minh họa Bổ đề 3 bài T12/545">
</figure>

*Chứng minh.* Gọi $T = NF \cap PE$. Theo bổ đề 2, $A$, $Y$, $Z$ thẳng hàng. Áp dụng định lí Pascal cho sáu điểm $\begin{pmatrix} M & E & F \\ D & N & P \end{pmatrix}$, ta có $Z$, $T$, $Y$ thẳng hàng. Theo định lí Brocard, $OX \perp AT$. Vậy $OX \perp YZ$. Tương tự $OY \perp ZX$. Tóm lại $O$ là trực tâm của tam giác $XYZ$.

*Trở lại bài toán trên.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/549/figures/fig-08-8.svg' | relative_url }}" alt="Hình vẽ minh họa bài toán chính T12/545">
</figure>

Gọi $M$, $N$, $P$ theo thứ tự là trung điểm của $EF$, $FD$, $DE$; $D'$, $E'$, $F'$ theo thứ tự là hình chiếu của $D$, $E$, $F$ trên $EF$, $FD$, $DE$. Vì $X = EB' \cap FC'$ nên, áp dụng bổ đề 1 cho tam giác $DEF$, $X = NP \cap E'F'$. Tương tự $Y = PM \cap F'D'$; $Z = MN \cap D'E'$. Từ đó, theo bổ đề 3, trực tâm của tam giác $XYZ$ là tâm đường tròn Euler của tam giác $DEF$.

*Nhận xét:* Bài toán khó, có bốn bạn tham gia giải (Trần Minh Hoàng – Hà Tĩnh, Nguyễn Thị Thu Phương – Quảng Bình, Trần Phạm Minh Đạt – Quảng Nam, Phạm Nguyên Khang – Sóc Trăng). — **Nguyễn Minh Hà**

---

### Vật lí

#### Bài L1/545
*Một người có khối lượng $83\text{ kg}$ treo mình vào sợi dây bungee đàn hồi có độ cứng $k = 270\text{ N/m}$ (hình vẽ). Từ vị trí cân bằng người này được kéo đến vị trí lò xo giãn thêm $5\text{ m}$ so với chiều dài tự nhiên và sau đó bắt đầu dao động điều hoà với tần số góc $\omega = 1{,}8\text{ rad/s}$. Xác định vị trí và vận tốc của người này sau $2\text{ s}$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/549/photos/photo-08-bungee.webp' | relative_url }}" alt="Minh họa nhảy bungee Bài L1/545">
</figure>

**Lời giải.** Chọn trục tọa độ $Ox$ như hình dưới:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/549/figures/fig-08-9.svg' | relative_url }}" alt="Sơ đồ lò xo 3 trạng thái và trục tọa độ Ox Bài L1/545">
</figure>

Ta xác định được lực đàn hồi làm cho lò xo giãn thêm $5\text{ m}$ là:
$$F = k(\Delta l_0 + x) - m \cdot g = 270 \cdot 5 - 83 \cdot 9{,}8 = 536\text{ N}.$$
Suy ra $x = \dfrac{F}{k} = \dfrac{536}{270} = 1{,}98\text{ m}$. Theo đề bài, khi vật bắt đầu dao động ($t = 0$) thì $A = x = 1{,}98\text{ m}$; $\varphi = -\dfrac{\pi}{2}$, do đó phương trình li độ và vận tốc của vật theo thời gian được viết:
$$x = A\sin(\omega t + \varphi) = 1{,}98\sin\left(1{,}8t - \frac{\pi}{2}\right)\text{ (m)};\qquad v = \omega A\sin\left(\omega t + \varphi + \frac{\pi}{2}\right) = 3{,}56\sin(1{,}8t)\text{ (m/s)}.$$
Vậy khi $t = 2\text{ s}$ thì $x = -1{,}8\text{ m}$ và $v = 1{,}6\text{ m/s}$. *(Rất tiếc không có bạn nào giải đúng.)* — **Đinh Thị Thái Quỳnh**

---

#### Bài L2/545
*Đoạn mạch điện $AB$ được mắc nối tiếp theo thứ tự: cuộn dây có điện trở thuần $r = 20\ \Omega$, độ tự cảm $L = \dfrac{3}{5\pi}\text{ (H)}$, tụ điện có điện dung thay đổi được và điện trở thuần $R = 40\ \Omega$. Gọi $M$ là điểm nối giữa tụ điện $C$ và điện trở thuần $R$. Đặt vào hai đầu đoạn mạch $AB$ một điện áp $u = U_0 \cos 100\pi t\text{ (V)}$, trong đó $U_0$ không đổi. Điều chỉnh điện dung khi $C = C_1$ thì điện áp hiệu dụng trên đoạn $AM$ nhỏ nhất bằng $U_1$. Khi $C = C_2$ thì điện áp hiệu dụng giữa hai bản tụ điện cực đại bằng $U_2$. Tính tỉ số giữa $U_2$ và $U_1$.*

**Lời giải.** Ta có:
$$\frac{U_{AM} }{U_{AB} } = \frac{Z_{AM} }{Z_{AB} } = \sqrt{\frac{Z_C^2 - 2Z_L Z_C + Z_L^2 + r^2}{Z_C^2 - 2Z_L Z_C + Z_L^2 + (R + r)^2} } = \sqrt{\frac{1}{1 + \dfrac{R^2 + 2Rr}{Z_C^2 - 2Z_L Z_C + Z_L^2 + r^2} } }.$$
$U_{AM\min}$ khi $Z_C = Z_L = 60\ \Omega \Rightarrow \dfrac{U_{AM\min} }{U_{AB} } = \dfrac{r}{R + r} = \dfrac{1}{3}$.

$U_{C\max}$ khi $(R + r)^2 = Z_L(Z_C - Z_L)$. Giải ra ta được $Z_C = 2Z_L = 120\ \Omega$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/549/figures/fig-08-10.svg' | relative_url }}" alt="Giản đồ vectơ điện áp Bài L2/545">
</figure>

Suy ra:
$$\frac{U_{C\max} }{U_{AB} } = \sqrt{\frac{Z_C^2}{(R + r)^2 + (Z_L - Z_C)^2} } = \sqrt{2} \Rightarrow \frac{U_{C\max} }{U_{AM\min} } = 3\sqrt{2}.$$
*(Rất tiếc không có bạn nào giải đúng.)* — **Nguyễn Xuân Quang**
