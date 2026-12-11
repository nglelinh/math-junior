---
layout: thtt_article
title: "Giải bài kì trước (Các bài của số 265, T7–T8/THCS và T7–T8/THPT)"
slug: "14-giai-bai-ky-truoc-265"
section: "Giải bài kì trước"
author: "Tòa soạn"
issue: 269
month: "11"
year: 1999
magazine_pages: "16–27"
pages: "16–27"
lang: vi
permalink: /thtt/269/14-giai-bai-ky-truoc-265/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/269/photos/banner-giai-bai-ky-truoc.webp' | relative_url }}" alt="Chuyên mục Giải bài kì trước">
</figure>

## Bài T1/265

Xét dãy số $a_1 = 1$, $a_2 = 3$ và $a_{n+2} = 2a_{n+1} - a_n + 1$ với mọi số nguyên dương $n$. Chứng minh rằng số
$$A = 4a_n \cdot a_{n+2} + 1$$
là số chính phương.

**Lời giải.**

*Cách 1* (của Hoàng Ngọc Minh, 8C, THCS Việt Trì, Phú Thọ). Ta sẽ chứng minh:
$$a_n = \frac{n(n + 1)}{2} \quad (*)$$
với mọi số nguyên dương.

Với $n = 1, 2$ dễ thấy $(*)$ đúng. Giả sử $(*)$ đã đúng với mọi $n \le k + 1$, ta sẽ chứng minh nó cũng đúng với $n = k + 2$. Thật vậy, ta có:
$$a_{k+2} = 2a_{k+1} - a_k + 1 = 2\cdot\frac{(k + 1)(k + 2)}{2} - \frac{k(k + 1)}{2} + 1 = \frac{(k + 2)(k + 3)}{2}.$$
Vậy $(*)$ cũng đúng với $k + 2$. Nghĩa là $(*)$ đúng với mọi $n$. Từ đó:
$$A = 4a_n a_{n+2} + 1 = n(n + 1)(n + 2)(n + 3) + 1 = (n^2 + 3n + 1)^2.$$
Điều này chứng tỏ $A$ là số chính phương.

*Cách 2* (của Hoàng Nghĩa, 9 tạo nguồn, chuyên Hà Giang). Ta chứng minh:
$$A = (2a_{n+1} - 1)^2 \quad (**).$$
Với $n = 1$ ta có $A = 4a_1 a_3 + 1 = 4 \cdot 1(2 \cdot 3 - 1 + 1) + 1 = 25 = (2a_2 - 1)^2$.

Giả sử $(**)$ đúng với $n = k$, tức có $A_k = 4a_k a_{k+2} + 1 = (2a_{k+1} - 1)^2$. Vậy:
$$\begin{aligned}
A_{k+1} &= 4a_{k+1} a_{k+3} + 1 = 4a_{k+1}(2a_{k+2} - a_{k+1} + 1) + 1 \\
&= 8a_{k+1} a_{k+2} - 4a_{k+1}^2 + 4a_{k+1} + 1 \\
&= 4a_{k+2}(a_{k+2} + a_k - 1) - 4a_{k+1}^2 + 4a_{k+1} + 1 \\
&= 4a_{k+2}^2 - 4a_{k+2} + 4a_k a_{k+2} - (2a_{k+1} - 1)^2 + 2 \\
&= 4a_{k+2}^2 - 4a_{k+2} + 1 = (2a_{k+2} - 1)^2.
\end{aligned}$$
Nghĩa là $(**)$ đúng với mọi $n$. Từ đó có $A$ là một số chính phương.

**Nhận xét.** Rất nhiều bạn ở các tỉnh thành trên cả nước có lời giải đúng và tốt.

*TỐ NGUYÊN*

## Bài T2/265

Các số dương $x, y, z, t$ thỏa mãn $x + y + z + t = 2$. Tìm giá trị nhỏ nhất của biểu thức:
$$P = \frac{x^4 + y^4 + z^4 + t^4}{x^3 + y^3 + z^3 + t^3}.$$

**Lời giải.** Do vai trò bình đẳng của $x, y, z, t$ nên có thể giả sử $x \ge y \ge z \ge t$. Từ đó ta có:
$$\begin{aligned}
(x - y)(x^3 - y^3) \ge 0 &\implies x^4 + y^4 \ge xy^3 + yx^3 \quad (1) \\
&\text{Tương tự: } x^4 + z^4 \ge xz^3 + zx^3 \quad (2) \\
&\qquad x^4 + t^4 \ge xt^3 + tx^3 \quad (3) \\
&\qquad y^4 + z^4 \ge yz^3 + zy^3 \quad (4) \\
&\qquad y^4 + t^4 \ge yt^3 + ty^3 \quad (5) \\
&\qquad z^4 + t^4 \ge zt^3 + tz^3 \quad (6)
\end{aligned}$$
Cộng từng vế của $6$ bất đẳng thức trên ta có:
$$3(x^4 + y^4 + z^4 + t^4) \ge x(z^3 + y^3 + t^3) + y(x^3 + z^3 + t^3) + z(x^3 + y^3 + t^3) + t(x^3 + y^3 + z^3).$$
Cộng $x^4 + y^4 + z^4 + t^4$ vào $2$ vế ta có:
$$4(x^4 + y^4 + z^4 + t^4) \ge (x + y + z + t)(x^3 + y^3 + z^3 + t^3) \implies P = \frac{x^4 + y^4 + z^4 + t^4}{x^3 + y^3 + z^3 + t^3} \ge \frac{x + y + z + t}{4} = \frac{1}{2}.$$
Đẳng thức xảy ra khi và chỉ khi $x = y = z = t$. Do đó $P$ nhỏ nhất là $\dfrac{1}{2}$.

**Nhận xét.**
1) Cách trên chính là phương pháp chứng minh bất đẳng thức Trêbưsep với $n = 4$.
2) Đa số các bạn dùng bất đẳng thức Trêbưsep, Bunhiacôpski, Côsi để giải bài toán trên và cho kết quả đúng.
3) Một số bạn sai lầm khi dẫn tới $P \ge Q$ với $Q$ chứa $x, y, z, t$ rồi lí luận đẳng thức xảy ra khi $x = y = z = t$ để kết luận $P$ nhỏ nhất là $\dfrac{1}{2}$. Các bạn chỉ được kết luận nếu trước đó $Q$ là hằng số!
4) Dựa vào lời giải của mình, nhiều bạn đã dễ dàng tổng quát hóa bài toán.
5) Một số bạn nhận xét đúng: không cần tới mức $x, y, z, t > 0$, mà chỉ cần $x^3 + y^3 + z^3 + t^3 > 0$.

*L.T.N*

## Bài T3/265

Cho góc vuông $xAy$. Các điểm $B, C$ khác $A$ di động trên các tia $Ax, Ay$ tương ứng. Tìm giá trị nhỏ nhất của biểu thức:
$$\frac{BC}{AB + AC\sqrt{3}}.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/269/figures/fig-t3-265.svg' | relative_url }}" alt="Hình vẽ bài T3/265: góc vuông xAy và đoạn BC">
  <figcaption>Hình bài T3/265</figcaption>
</figure>

**Lời giải.** Áp dụng bất đẳng thức Bunhiacôpxki ta có:
$$(AB + AC\cdot\sqrt{3})^2 \le 4(AB^2 + AC^2) = 4BC^2.$$
Nên $AB + AC\sqrt{3} \le 2BC$. Suy ra:
$$\frac{BC}{AB + AC\sqrt{3}} \ge \frac{1}{2}.$$
Đẳng thức xảy ra khi $\dfrac{AB}{1} = \dfrac{AC}{\sqrt{3}}$ hay $AC = \sqrt{3}\,AB$.

Vậy giá trị nhỏ nhất của biểu thức $\dfrac{BC}{AB + AC\sqrt{3}}$ là $\dfrac{1}{2}$, lúc đó $\triangle ABC$ vuông tại $A$ có $\widehat{C} = 30^\circ$.

**Nhận xét.** Đa số các bạn giải như trên nhưng một số chưa chỉ rõ vị trí của $B, C$ hoặc hình dạng $\triangle ABC$.

*BÍNH NAM HÀ*

## Bài T4/265

Một tứ giác lồi có bốn cạnh đều là số tự nhiên sao cho tổng ba số bất kì trong chúng chia hết cho số còn lại, chứng minh rằng tứ giác đó có hai cạnh bằng nhau.

**Lời giải.**

*Cách 1.* Gọi độ dài các cạnh của tứ giác lần lượt là $a, b, c, d$ trong đó $a, b, c, d \in \mathbb{N}^*$. Giả sử không có $2$ cạnh nào của tứ giác bằng nhau. Không mất tính tổng quát, giả thiết rằng $a > b > c > d$.

Dễ thấy $a < b + c + d < 3a \implies 2a < a + b + c + d < 4a$.  
Từ $a + b + c + d$ chia hết cho các số $a, b, c, d$ suy ra:
$$a + b + c + d = 3a \quad (1).$$
Đặt:
$$a + b + c + d = mb,\quad m \in \mathbb{N} \quad (2),$$
$$a + b + c + d = nc,\quad n \in \mathbb{N} \quad (3).$$
Do $a > b > c$ nên $n > m > 3$, nghĩa là $m \ge 4$, $n \ge 5$. Cộng (1), (2), (3) ta thu được:
$$3(a + b + c + d) = 3a + mb + nc \ge 3a + 4b + 5c \iff (b - d) + 2(c - d) \le 0,$$
mâu thuẫn với giả thiết $a > b > c > d$.

*Cách 2.* Giả sử các cạnh của tứ giác thỏa mãn điều kiện $a < b < c < d$. Theo giả thiết, ta có $a + b + c + d = ma = nb = pc = qd$, với $m, n, p, q \in \mathbb{N}$. Từ $a + b + c + d = qd > 2d$ suy ra $m > n > p > q > 2$. Do đó $q \ge 3, p \ge 4, n \ge 5, m \ge 6$. Như vậy, ta có:
$$\frac{1}{6} + \frac{1}{5} + \frac{1}{4} + \frac{1}{3} \ge \frac{1}{m} + \frac{1}{n} + \frac{1}{p} + \frac{1}{q} = \frac{a}{a + b + c + d} + \frac{b}{a + b + c + d} + \frac{c}{a + b + c + d} + \frac{d}{a + b + c + d} = 1,$$
hay $\dfrac{19}{20} \ge 1$. Điều vô lí này chứng tỏ giả sử trên là sai.

**Chú ý.** Tồn tại tứ giác thỏa mãn điều kiện đề bài, chẳng hạn $a = b = 2c = 2d$ hoặc $a = c = 2b = 2d$, trong đó $a, b, c, d$ là các cạnh liên tiếp.

*NGUYỄN VĂN MẬU*

## Bài T5/265

Biết phương trình $ax^3 + bx^2 + cx + d = 0$ ($a \ne 0$) có $3$ nghiệm số dương là $x_1, x_2, x_3$. Chứng minh rằng:
$$x_1^7 + x_2^7 + x_3^7 \ge -\frac{b^3 c^2}{81 a^5}.$$
Đẳng thức xảy ra khi nào?

**Lời giải.** Theo định lí Viet ta có:
$$x_1 + x_2 + x_3 = -\frac{b}{a} \quad \text{và} \quad x_1 x_2 + x_2 x_3 + x_3 x_1 = \frac{c}{a}.$$
Do đó:
$$-\frac{b^3 c^2}{81 a^5} = \frac{1}{81}(x_1 + x_2 + x_3)^3 (x_1 x_2 + x_2 x_3 + x_3 x_1)^2.$$
Ta sẽ chứng minh:
$$x_1^7 + x_2^7 + x_3^7 \ge \frac{1}{3^6}(x_1 + x_2 + x_3)^7 \quad (1)$$
và
$$\frac{1}{3}(x_1 + x_2 + x_3)^2 \ge x_1 x_2 + x_2 x_3 + x_3 x_1 \quad (2).$$
Khi đó từ (1) và (2) ta được:
$$x_1^7 + x_2^7 + x_3^7 \ge \frac{1}{81}(x_1 + x_2 + x_3)^3 (x_1 x_2 + x_2 x_3 + x_3 x_1)^2.$$

Bất đẳng thức (2) đúng vì:
$$(x_1 + x_2 + x_3)^2 - 3(x_1 x_2 + x_2 x_3 + x_3 x_1) = \frac{1}{2}\big((x_1 - x_2)^2 + (x_2 - x_3)^2 + (x_3 - x_1)^2\big) \ge 0 \quad (3).$$

Bất đẳng thức (1) đúng vì áp dụng bất đẳng thức Bunhiacốpxki liên tiếp ba lần ta có:
$$(x_1 + x_2 + x_3)(x_1^7 + x_2^7 + x_3^7) \ge (x_1^4 + x_2^4 + x_3^4)^2 \ge \frac{1}{3^2}(x_1^2 + x_2^2 + x_3^2)^4 \ge \frac{1}{3^6}(x_1 + x_2 + x_3)^8.$$

Từ (3) ta thấy dấu bằng xảy ra khi và chỉ khi $x_1 = x_2 = x_3$, lúc đó $ax^3 + bx^2 + cx + d = a(x - x_1)^3$, hay là:
$$x_1 = x_2 = x_3 = -\frac{b}{3a} = \sqrt{\frac{c}{3a}} = \sqrt[3]{-\frac{d}{a}} > 0.$$

**Nhận xét.** Đây là bài toán cơ bản, khá dễ đối với học sinh THPT. Tòa soạn nhận được lời giải của 363 bạn.

*NGUYỄN MINH ĐỨC*

## Bài T6/265

Gọi $AD, BE, CF$ là các đường phân giác trong của tam giác $ABC$. Chứng minh rằng $p(DEF) \le \dfrac{1}{2} p(ABC)$, trong đó kí hiệu $p(XYZ)$ chỉ chu vi của tam giác $XYZ$. Đẳng thức xảy ra khi nào?

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/269/figures/fig-t6-265.svg' | relative_url }}" alt="Hình vẽ bài T6/265: tam giác ABC và các đường phân giác AD, BE, CF">
  <figcaption>Hình bài T6/265</figcaption>
</figure>

**Lời giải.** Đặt $BC = a, CA = b, AB = c$. Từ tính chất của đường phân giác $BE$ có:
$$\frac{CE}{AE} = \frac{a}{c} \implies \frac{AC}{AE} = \frac{a + c}{c} \implies AE = \frac{bc}{a + c}.$$
Tương tự $AF = \dfrac{bc}{a + b}$.

Theo định lí hàm số côsin trong $\triangle AEF$ và $\triangle ABC$ có:
$$\begin{aligned}
EF^2 &= AE^2 + AF^2 - 2AE \cdot AF \cdot \cos A \\
&= \left(\frac{bc}{a + c}\right)^2 + \left(\frac{bc}{a + b}\right)^2 - 2\frac{b^2 c^2}{(a + c)(a + b)}\cdot\frac{b^2 + c^2 - a^2}{2bc} \\
&= \frac{a^2 bc}{(a + c)(a + b)} - \frac{abc(a + b + c)(b - c)^2}{(a + c)^2 (a + b)^2} \\
&\le \frac{a^2 bc}{(a + c)(a + b)} \quad (*).
\end{aligned}$$
Từ đó:
$$EF^2 \le \frac{a^2 bc}{4\sqrt{ac}\cdot\sqrt{ab}} = \frac{1}{4}\cdot\sqrt{ac}\cdot\sqrt{ab} \le \frac{1}{4}\left(\frac{\sqrt{ac} + \sqrt{ab}}{2}\right)^2 \le \frac{1}{16}\left(\frac{a + c}{2} + \frac{a + b}{2}\right)^2 = \frac{1}{16}\left(\frac{2a + b + c}{2}\right)^2,$$
suy ra $EF \le \dfrac{2a + b + c}{8}$.

Tương tự, có $FD \le \dfrac{2b + c + a}{8}$, $DE \le \dfrac{2c + a + b}{8}$.

Cộng theo từng vế ba bất đẳng thức trên được $DE + EF + FD \le \dfrac{a + b + c}{2}$ hay $p(DEF) \le \dfrac{1}{2}p(ABC)$. Dễ thấy đẳng thức xảy ra khi $a = b = c$, nghĩa là $\triangle ABC$ đều.

**Nhận xét.** Đa số các bạn gửi bài đến đều giải đúng và sử dụng nhiều cách biến đổi khác nhau. Chẳng hạn sử dụng bất đẳng thức $(a + b)(b + c)(c + a) \ge 8abc$ vào $(*)$ được $EF^2 \le \dfrac{a^2 bc}{(a + c)(a + b)} \le \dfrac{a(b + c)}{8}$, từ đó $(DE + EF + FD)^2 \le 3(DE^2 + EF^2 + FD^2) \le \dfrac{3}{4}(ab + bc + ca) \le \dfrac{1}{4}(a + b + c)^2$.

*PHI PHI*

## Bài T7/265

Cho hình tứ diện $ABCD$. Các đường thẳng $AM, BM, CM, DM$ đi qua điểm $M$ nằm trong tứ diện, cắt các mặt $BCD, CDA, DAB, ABC$ tại $A_1, B_1, C_1, D_1$ tương ứng. Hãy xác định vị trí điểm $M$ sao cho biểu thức
$$T = \sqrt{\frac{AM}{MA_1}} + \sqrt{\frac{BM}{MB_1}} + \sqrt{\frac{CM}{MC_1}} + \sqrt{\frac{DM}{MD_1}}$$
đạt giá trị nhỏ nhất.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/269/figures/fig-t7-265.svg' | relative_url }}" alt="Hình vẽ bài T7/265: tứ diện ABCD và điểm M nằm trong">
  <figcaption>Hình bài T7/265</figcaption>
</figure>

**Lời giải.** Đặt $v_1(MBCD) = a^2$, $v_2(MCDA) = b^2$, $v_3(MDAB) = c^2$, $v_4(MABC) = d^2$ ($a, b, c, d > 0$). Thế thì ta được:
$$\frac{AA_1}{MA_1} = \frac{V(ABCD)}{v(MBCD)} = \frac{a^2 + b^2 + c^2 + d^2}{a^2} \implies \frac{AM}{MA_1} = \frac{b^2 + c^2 + d^2}{a^2}.$$
Tương tự, ta được:
$$\frac{BM}{MB_1} = \frac{c^2 + d^2 + a^2}{b^2}, \qquad \frac{CM}{MC_1} = \frac{d^2 + a^2 + b^2}{c^2}, \qquad \frac{DM}{MD_1} = \frac{a^2 + b^2 + c^2}{d^2}.$$
Mặt khác, vì $3(b^2 + c^2 + d^2) \ge (b + c + d)^2$, nên ta được:
$$\sqrt{\frac{AM}{MA_1}} = \frac{\sqrt{b^2 + c^2 + d^2}}{a} \ge \frac{1}{\sqrt{3}}\cdot\frac{b + c + d}{a}$$
và ba bất đẳng thức tương tự. Từ đó ta được:
$$T \ge \frac{1}{\sqrt{3}}\left[\frac{b + c + d}{a} + \frac{c + d + a}{b} + \frac{d + a + b}{c} + \frac{a + b + c}{d}\right] \ge \frac{1}{\sqrt{3}}\cdot 12 = 4\sqrt{3} \quad \left(\text{vì } \frac{p}{q} + \frac{q}{p} \ge 2\right).$$
Vậy:
$$\begin{aligned}
\min T = 4\sqrt{3} &\iff a^2 = b^2 = c^2 = d^2 \iff v_1 = v_2 = v_3 = v_4 = \frac{1}{4}V(ABCD) \quad (1) \\
&\iff \frac{AM}{AA_1} = \frac{BM}{BB_1} = \frac{CM}{CC_1} = \frac{DM}{DD_1} = \frac{3}{4} \quad (2) \\
&\iff M \equiv G \text{ (trọng tâm tứ diện } ABCD\text{)} \quad (3).
\end{aligned}$$

Thật vậy, có thể có nhiều cách chứng minh khẳng định (3) từ (1) hoặc (2):
- Chẳng hạn gọi $G$ là trọng tâm tứ diện $ABCD$ và $A'$ là trọng tâm tam giác $BCD$, theo tính chất của trọng tâm tứ diện ta được $\dfrac{AG}{AA'} = \dfrac{3}{4} = \dfrac{AM}{AA_1} \implies GM \parallel A'A_1 \implies GM \parallel (BCD)$. Chứng minh tương tự, $GM \parallel (CDA)$, $GM \parallel (DAB)$, $GM \parallel (ABC)$. Suy ra $\overrightarrow{GM}$ song song với tất cả các cạnh của tứ diện, nghĩa là có phương không xác định. Vậy $\overrightarrow{GM} = \vec{0}$, tức $M \equiv G$.
- Hoặc với mọi điểm $M \in$ miền tứ diện $[ABCD]$ ta có đẳng thức véctơ:
$$v_1\overrightarrow{MA} + v_2\overrightarrow{MB} + v_3\overrightarrow{MC} + v_4\overrightarrow{MD} = \vec{0}.$$
Từ (1): $v_1 = v_2 = v_3 = v_4$, ta được $\overrightarrow{MA} + \overrightarrow{MB} + \overrightarrow{MC} + \overrightarrow{MD} = \vec{0}$ (4). Đẳng thức (4) cho ta $M \equiv G$.

**Nhận xét.** Có gần 250 bạn tham gia giải bài toán này. Đa số các bạn không chứng minh (3) mà chỉ đưa ra nhận xét $M \equiv G$, như vậy là thiếu chặt chẽ. Một số bạn tổng quát hóa bài toán bằng cách thay căn bậc $2$ bởi căn bậc $n$, ta cũng được kết quả tương tự.

*NGUYỄN ĐĂNG PHÁT*

## Bài T8/265

Cho những viên ngọc màu xanh, màu đỏ, màu vàng với số lượng không hạn chế.  
a) Nếu đem xâu những viên ngọc ấy theo một dây thành chuỗi sao cho mỗi chuỗi đều có $2$ viên xanh, $2$ viên đỏ, $2$ viên vàng mà không có $2$ viên cùng màu ở cạnh nhau thì được nhiều nhất là bao nhiêu chuỗi ngọc khác loại?  
b) Nếu đem nối hai đầu của mỗi chuỗi ngọc ấy thành một vòng cùng với các điều kiện như trên thì được nhiều nhất là bao nhiêu vòng ngọc khác loại?

**Lời giải.**

a) *(Của bạn Nguyễn Trung Lập, 12A1 Chuyên Vĩnh Phúc)*.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/269/figures/fig-t8-265.svg' | relative_url }}" alt="Sơ đồ cây phân nhánh bài T8/265 với 10 chuỗi bắt đầu từ màu Xanh">
  <figcaption>Sơ đồ cây bài T8/265</figcaption>
</figure>

Để đơn giản ta kí hiệu màu đỏ, vàng và xanh là "Đ", "V" và "X". Ta tính số chuỗi có một đầu màu xanh. Ta xây dựng sơ đồ sau: xuất phát là "X" rồi sơ đồ phân nhánh, hai màu có khả năng tiếp theo trên chuỗi ngọc của ta chỉ có thể là "Đ" hoặc "V"... cứ đi tiếp theo sơ đồ như vậy sao cho số đỉnh "X", "Đ" và "V" đúng bằng $2$, ta có chuỗi ngọc của ta là một đường đi xuất phát từ đỉnh ban đầu tới một đỉnh kết thúc của sơ đồ. Do có $10$ đỉnh kết thúc, cho nên chỉ có $10$ chuỗi ngọc thỏa mãn điều kiện đầu bài với đỉnh xuất phát màu "X".

Suy ra có $30$ chuỗi có đỉnh xuất phát "X", "Đ" và "V", nhưng do mỗi con đường có $2$ đỉnh (đầu và cuối), tức là mỗi chuỗi bị tính lặp đúng hai lần (chẳng hạn, chuỗi đầu bên trái và chuỗi đầu bên phải ở sơ đồ) nên số chuỗi là $30 : 2 = 15$.

b) Không mất tổng quát ta có thể giả sử rằng chuỗi ngọc được tính từ viên ngọc màu xanh. Như vậy mỗi vòng ngọc là do một chuỗi ngọc nối $1$ đầu xanh với $1$ đầu không xanh tạo thành. Do có $8$ chuỗi như vậy (xem sơ đồ) và các chuỗi được đánh số giống nhau (1, 2, 3, 4) cho vòng ngọc giống nhau, cho nên ta có $4$ vòng ngọc đôi một khác nhau.

**Nhận xét.** Phần lớn các bạn giải sai. Các bạn có lời giải đúng: Nguyễn Thanh Sơn, Trương Minh Trung (ĐHSP Vinh), Lâm Hoàng Nguyên (PTNK ĐHQG TP HCM), Nguyễn Trung Lập (Vĩnh Phúc), Nguyễn Văn Thắng (Thái Nguyên), và lớp 11A2 PTTH chuyên Yên Bái.

*VŨ ĐÌNH HÒA*

## Bài L1/265

Một lò xo độ cứng $K$ khối lượng không đáng kể đặt thẳng đứng như hình vẽ. Đầu trên lò xo gắn đĩa cân khối lượng $M$, đầu dưới gắn chặt vào vật khối lượng $M' = M$ và có thể nảy lên khỏi mặt bàn nằm ngang. Một vật khối lượng $m$ rơi từ độ cao $h$ và dính chặt vào đĩa cân, sau đó vật và đĩa cân cùng dao động điều hòa khi vật $M'$ không nảy lên.

1) Tính quãng đường dịch chuyển của khối tâm của hệ khi vật và đĩa dao động từ điểm thấp nhất đến điểm cao nhất.  
2) Tìm điều kiện về $h$ để vật $M'$ không nảy lên.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/269/figures/fig-l1-265.svg' | relative_url }}" alt="Hình vẽ bài L1/265: hệ lò xo thẳng đứng gắn đĩa M và vật M'">
  <figcaption>Hình bài L1/265</figcaption>
</figure>

**Hướng dẫn giải.**

1) Áp dụng định luật bảo toàn cơ năng (cho vật $m$) suy ra vận tốc vật $m$ trước khi chạm vào đĩa cân:
$$V = \sqrt{2gh} \quad (1).$$
Áp dụng định luật bảo toàn động lượng (cho hệ vật $m + M$): $mV = (m + M)V_0$ (2). Suy ra vận tốc của vật $m$ và đĩa cân ngay sau va chạm:
$$V_0 = \frac{m}{m + M}\sqrt{2gh} \quad (3).$$
Sau va chạm đĩa cân và vật $m$ dao động điều hòa quanh vị trí cân bằng $O$ với biên độ $A$. Chọn trục tọa độ $x'x$ hướng thẳng đứng xuống dưới, có gốc tại vị trí cân bằng $O$. $O$ cách vị trí cân bằng ban đầu của đĩa cân (khi chưa có vật $m$) một khoảng:
$$x_0 = \frac{mg}{K} \quad (4).$$
Cơ năng của hệ vật $m + M$ (khi $M'$ không nảy lên) gồm động năng $\dfrac{(m + M)V_0^2}{2}$ và thế năng lò xo $\dfrac{Kx_0^2}{2}$. Áp dụng định luật bảo toàn cơ năng cho hệ vật dao động điều hòa:
$$\frac{(m + M)V_0^2}{2} + \frac{Kx_0^2}{2} = \frac{KA^2}{2}.$$
Từ đó tìm được:
$$A = \frac{mg}{K}\sqrt{1 + \frac{2Kh}{(M + m)g}} \quad (5).$$
Kí hiệu $L$ là tọa độ của vật $M'$ thì tọa độ khối tâm của hệ (gồm $m + M + M'$), khi đĩa cân ở điểm biên trên và ở điểm biên dưới là:
$$\overline{OG_1} = \frac{ML - (m + M)A}{2M + m}, \qquad \overline{OG_2} = \frac{ML + (m + M)A}{2M + m}.$$
Từ đó tìm được quãng đường dịch chuyển của khối tâm:
$$\overline{G_1 G_2} = \overline{OG_2} - \overline{OG_1} = \frac{2(M + m)A}{2M + m} \quad (6).$$

2) Khi lò xo co lại thì hiển nhiên $M'$ không nảy lên. Ta chỉ xét trường hợp lò xo dãn ra, lực đàn hồi tác dụng vào $M'$, và $M'$ vẫn không bị nảy lên khi:
$$|F_{\text{đh}}|_{\max} \le M'g \implies K(A - \Delta l_0) \le Mg \implies A \le \frac{Mg}{K} + \Delta l_0, \quad \text{với } \Delta l_0 = \frac{(M + m)g}{K}.$$
Suy ra:
$$h \le \frac{2Mg}{K}\left(1 + \frac{M}{m}\right)^2.$$

*MAI ANH*

## Bài L2/265

Một gương lõm có dạng một mặt parabôlôit tròn xoay trong hệ trục tọa độ $Oxyz$ mà tiết diện trong mặt phẳng $Oxy$ là một đường parabol có phương trình $y = ax^2$.  
1) Hãy chứng minh rằng một chùm tia sáng song song với trục đối xứng $Oy$ của parabôlôit chiếu tới gương sẽ cho chùm tia phản xạ tương ứng hội tụ tại một điểm $F$.  
2) Xác định độ dài của $OF$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/269/figures/fig-l2-265.svg' | relative_url }}" alt="Hình vẽ bài L2/265: gương parabol y = at^2 và tia sáng song song trục Oy">
  <figcaption>Hình bài L2/265</figcaption>
</figure>

**Hướng dẫn giải.** Trước hết nhận xét rằng tiết diện của gương trong mặt phẳng bất kì chứa trục $Oy$ đều là một đường parabol, hơn nữa pháp tuyến với gương tại điểm bất kì của gương đều cắt trục $Oy$. Xét một tia tới bất kì $SI$ của chùm tia song song với trục $Oy$, trong mặt phẳng $Oyt$ chứa tia này và $Oy$, tiết diện của gương là một đường parabol có phương trình $y = at^2$ như trên hình vẽ. Vì pháp tuyến $IN$ với gương cắt trục $Oy$, nên mặt phẳng $Oyt$ là mặt phẳng tới, và do đó, tia phản xạ $IR$ nằm trong mặt phẳng $Oyt$, cắt trục $Oy$ tại $F$. Từ hình vẽ ta có:
$$FH = IH\tan\beta = IH\tan(2\alpha - 90^\circ) = -\frac{IH}{\tan 2\alpha} \quad (\alpha \text{ là góc tới}).$$
Kí hiệu $y, t$ là tọa độ của điểm $I$ trong hệ trục tọa độ $Oyt$, ta có:
$$OF = OH - HF \implies OF = y + \frac{t}{\tan 2\alpha}.$$
Mặt khác tiếp tuyến $IK$ của parabol tại $I$ hợp với $Ot$ góc $\alpha$ (góc có cạnh tương ứng vuông góc), do đó $\tan\alpha = \dfrac{dy}{dt} = 2at$. Từ đó ta có:
$$OF = y + \frac{t}{\tan 2\alpha} = y + \frac{t(1 - \tan^2\alpha)}{2\tan\alpha} = at^2 + \frac{t(1 - 4a^2 t^2)}{2\cdot 2at} = \frac{1}{4a}.$$
Điều đó chứng tỏ $OF$ không phụ thuộc $t$, nghĩa là một tia tới bất kì $SI$ đều cho tia phản xạ $IR$ đi qua một điểm $F$ cố định trên trục $Oy$, với $OF = \dfrac{1}{4a}$. Nói cách khác chùm tia sáng tới gương song song với trục $Oy$ sẽ cho chùm tia phản xạ tương ứng hội tụ tại điểm $F$, với $OF = \dfrac{1}{4a}$.

**Nhận xét.** Bài giải của đa số các bạn chỉ xét cho trường hợp tiết diện gương trong mặt phẳng $Oxy$.

*MAI ANH*

## Cuộc thi kỉ niệm 35 năm Tạp chí Toán học và Tuổi trẻ

### Bài T7/THCS

Tìm tất cả các nghiệm nguyên dương của phương trình:
$$\frac{x}{y^2 z^2} + \frac{y}{z^2 x^2} + \frac{z}{x^2 y^2} = t \quad (*).$$

**Giải.** Do vai trò bình đẳng của $x, y, z$ nên có thể giả sử $x \le y \le z$. Ta có:
$$(*) \iff x^3 + y^3 + z^3 = tx^2 y^2 z^2.$$
Từ đó dẫn đến:
$$z = tx^2 y^2 - \frac{x^3 + y^3}{z^2} \ge tx^2 y^2 - \frac{x^3}{x^2} - \frac{y^3}{y^2} = tx^2 y^2 - x - y \quad (1).$$
Nếu $tx^2 y^2 - x - y < 0 \implies t < \dfrac{1}{xy^2} + \dfrac{1}{yx^2} \le 2 \implies t = 1 \implies x^2 y^2 - x - y < 0 \implies xy - x - y < 0 \implies (x - 1)(y - 1) - 1 < 0 \implies x = 1 \implies y^2 - y < 0 \implies y(y - 1) < 0$, vô lí vì $y \in \mathbb{N}^*$.

Vậy $tx^2 y^2 - x - y \ge 0$, từ (1) ta có:
$$z^2 \ge (tx^2 y^2 - x - y)^2 \quad (2).$$
Mặt khác $x^3 + y^3 \mathbin{\vdots} z^2 \implies x^3 + y^3 \ge z^2$ (3). Từ (2) và (3) ta có:
$$x^3 + y^3 \ge [tx^2 y^2 - (x + y)]^2 \implies txy \le 2\left(\frac{1}{x} + \frac{1}{y}\right) + \frac{1}{tx^3} + \frac{1}{ty^3} \quad (4).$$
Nếu $x \ge 2$ thì $y \ge 2 \implies txy \ge 4 > 3 > 2\left(\dfrac{1}{2} + \dfrac{1}{2}\right) + \dfrac{1}{t\cdot 8} + \dfrac{1}{t\cdot 8} \ge 2\left(\dfrac{1}{x} + \dfrac{1}{y}\right) + \dfrac{1}{tx^3} + \dfrac{1}{ty^3}$, mâu thuẫn với (4).

Vậy $x = 1$. Khi đó (4) trở thành:
$$ty \le 2 + \frac{2}{y} + \frac{1}{t} + \frac{1}{ty^3} \quad (5).$$
Nếu $y \ge 4$ thì $ty \ge 4 > 2 + \dfrac{2}{4} + \dfrac{1}{t} + \dfrac{1}{t\cdot 4^3} \ge 2 + \dfrac{2}{y} + \dfrac{1}{t} + \dfrac{1}{ty^3}$, mâu thuẫn với (5). Vậy $y \le 3$.

- Nếu $y = 1 \implies x^3 + y^3 = 2 \mathbin{\vdots} z^2 \implies z = 1$.
- Nếu $y = 2 \implies x^3 + y^3 = 9 \mathbin{\vdots} z^2 \implies z = 3$ (vì $z \ge y$).
- Nếu $y = 3 \implies x^3 + y^3 = 28 \mathbin{\vdots} z^2$, vô lí (vì $z \ge 3$).

Thử lại ta thấy $(x; y; z; t)$ bằng $(1; 1; 1; 3)$; $(1; 2; 3; 1)$ thỏa mãn phương trình. Hoán vị $x, y, z$ ta có tất cả $7$ nghiệm thỏa mãn phương trình.

*LÊ THỐNG NHẤT*

### Bài T8/THCS

Mặt phẳng được phân chia thành vô số tam giác đều bằng nhau bởi ba họ đường thẳng song song. Một đường gấp khúc khép kín có $n$ cạnh mà mỗi cạnh của nó là một cạnh của một tam giác đều nói trên. Ta đánh số thứ tự các cạnh liên tiếp của đường gấp khúc là $c_1, c_2, \dots, c_n$. Biết rằng mỗi cạnh $c_{i+2}$ không song song với cạnh $c_i$ ($i = 1, 2, \dots, n$; coi $c_{n+1}$ là $c_1$ và $c_{n+2}$ là $c_2$). Chứng minh rằng $n$ chia hết cho $6$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/269/figures/fig-t8-thcs.svg' | relative_url }}" alt="Phản ví dụ bài T8/THCS: đường gấp khúc khép kín n = 15 cạnh trên lưới tam giác đều">
  <figcaption>Phản ví dụ $n = 15$ cho bài T8/THCS</figcaption>
</figure>

**Lời giải.** Rất tiếc là đề bài như trên thì không chính xác. Phản ví dụ là $n = 15$ như hình vẽ.

Với những giả thiết như đề bài có thể chứng minh $n \mathbin{\vdots} 3$. Viết tắt $c_i \text{ ch } c_j$ là $c_i$ và $c_j$ thuộc cùng một họ đường thẳng song song, và $c_i \text{ kh } c_j$ là $c_i$ và $c_j$ không thuộc cùng một họ đường thẳng song song. Xét $3$ cạnh liên tiếp bất kì $c_k, c_{k+1}, c_{k+2}$ ta có:
$$c_k \text{ kh } c_{k+1}, \qquad c_{k+1} \text{ kh } c_{k+2}, \qquad c_{k+2} \text{ kh } c_k.$$
Nên $c_k, c_{k+1}, c_{k+2}$ thuộc $3$ họ khác nhau. Tương tự $c_{k+1}, c_{k+2}, c_{k+3}$ cũng thuộc $3$ họ khác nhau. Do đó $c_k \text{ ch } c_{k+3}$, suy ra $c_k \text{ ch } c_{k+3a}$ ($a \in \mathbb{N}$).

Giả sử $n \equiv r \pmod{3}$ ($r \in \{0, 1, 2\}$). Ta có $c_{n+1} \text{ ch } c_{r+1}$ suy ra $c_1 \text{ ch } c_{r+1}$. Như vậy $r \ne 1, r \ne 2$. Vậy $r = 0$ tức $n \mathbin{\vdots} 3$.

**Nhận xét.** Nhiều bạn (Kim Đình Thái, Lê Tuấn Thuận, Phạm Thành Trung, Nguyễn Thành Nam, Nguyễn Tuấn Dương, Ngô Xuân Bách, Lê Hải Yến, Vũ Nhân, Vũ Hoàng Hiệp, Mai Văn Hà) đã có nhận xét về đầu bài như nói trên. Nếu hiểu đầu bài: "Mỗi cạnh của nó là một cạnh của tam giác đều nói trên, hai cạnh liên tiếp không cùng thuộc một tam giác" thì sẽ chỉ có duy nhất $n = 6$. Tòa soạn và tác giả thành thật xin lỗi bạn đọc.

*THANH THÀNH*

### Bài T7/THPT

Xét hàm số $f: \mathbb{N}^* \to \mathbb{N}^*$ thỏa mãn các điều kiện:  
a) $f(1) = f(2) = 1$;  
b) $f(n) = f\left(\left[\dfrac{n}{2}\right]\right) + f\left(\left[\dfrac{n + 1}{2}\right]\right)$ với mọi $n \ge 3$,  
trong đó kí hiệu $\mathbb{N}^*$ là tập các số nguyên dương, $[x]$ là số nguyên lớn nhất không vượt quá $x$. Hãy tính:
$$S = f(1) + f(2) + \dots + f(1999).$$

**Lời giải.** Từ bảng giá trị hàm số:

| $n$ | $1$ | $2$ | $3$ | $4$ | $5$ | $6$ | $7$ | $8$ | $9$ | $10$ | $11$ | $12$ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| $f(n)$ | $1$ | $1$ | $2$ | $2$ | $3$ | $4$ | $4$ | $4$ | $5$ | $6$ | $7$ | $8$ |

ta thấy với $n = 2^t + k$ ($0 \le k \le 2^t - 1$ và $t \in \mathbb{N}$) thì:
$$f(2^t + k) = \begin{cases} 2^{t-1} + k & \text{nếu } 0 \le k \le 2^{t-1} \\ 2^t & \text{nếu } 2^{t-1} \le k \le 2^t \end{cases} \quad (*).$$

Ta chứng minh công thức $(*)$ bằng quy nạp theo $t$. Với $t = 0, t = 1$ dễ dàng thấy công thức $(*)$ đúng. Giả sử công thức $(*)$ đúng với mọi số $t \le s$. Xét $t = s + 1$ ta có:
$$f(2^{s+1} + k) = f\left(2^s + \left[\frac{k}{2}\right]\right) + f\left(2^s + \left[\frac{k + 1}{2}\right]\right).$$
- Nếu $0 \le k \le 2^s$ thì $0 \le \left[\dfrac{k}{2}\right] \le \left[\dfrac{k + 1}{2}\right] \le 2^{s-1}$ nên theo giả thiết quy nạp thì:
$$f(2^{s+1} + k) = 2^{s-1} + \left[\frac{k}{2}\right] + 2^{s-1} + \left[\frac{k + 1}{2}\right] = 2^s + \left[\frac{k}{2}\right] + \left[\frac{k + 1}{2}\right] = 2^s + k.$$
- Nếu $2^s \le k \le 2^{s+1}$ thì $2^{s-1} \le \left[\dfrac{k}{2}\right] \le \left[\dfrac{k + 1}{2}\right] \le 2^s$ nên theo giả thiết quy nạp thì:
$$f(2^{s+1} + k) = 2^s + 2^s = 2^{s+1}.$$

Công thức $(*)$ đúng với $s + 1$. Vậy công thức $(*)$ đúng với mọi $t$, nghĩa là với mọi $f(n)$, $n \in \mathbb{N}^*$.

Xét các giá trị của $f(n)$, để ý rằng $f(1) = 1$, với $0 \le k \le 2^{t-1} - 1$ thì $f(n) = 2^{t-1} + k$ lấy $2^{t-1}$ giá trị nguyên dương từ $2^{t-1}$ đến $2^t - 1$, với $2^{t-1} \le k \le 2^t - 1$ thì $f(n) = 2^t$ lấy $2^{t-1}$ giá trị. Từ đó:
$$\sum_{n=1}^{2^{s+1}} f(n) = 1 + \sum_{n=1}^{2^s} n + \sum_{t=1}^s 2^t \cdot 2^{t-1} = 1 + 2^{s-1}(2^s + 1) + 2\cdot\frac{4^s - 1}{4 - 1} = 1 + 2^{s-1} + 2^{2s-1} + \frac{2}{3}(4^s - 1) = \frac{1}{6}(7\cdot 4^s + 3\cdot 2^s + 2).$$
Chú ý rằng $2000 = 1024 + 976 = 2^{10} + 976 < 2^{11} = 2048$ và $2^9 = 512 < 976$. Ta có:
$$S = \sum_{n=1}^{1999} f(n) = \sum_{n=1}^{2^{11}} f(n) - \sum_{n=2000}^{2048} f(n) = 1 + 2^9(2^{10} + 1) + \frac{2}{3}(4^{10} - 1) - 49\cdot 2^{10} = 1173675.$$

*VIỆT HẢI*

### Bài T8/THPT

Cho hình bình hành $ABCD$. Chứng minh rằng có đường elíp duy nhất tiếp xúc với các cạnh của hình bình hành tại trung điểm các cạnh đó. Giả sử elíp đó cắt $AC$ tại $A_1$ và $C_1$, cắt $BD$ tại $B_1$ và $D_1$. Tính độ dài $A_1 C_1$ và $B_1 D_1$ biết $AC = m$; $BD = n$.

**Lời giải.** Trước hết ta chứng minh hai nhận xét sau.

**Nhận xét 1.** Trong không gian đã cho một hình bình hành thì có thể tìm được mặt phẳng $(Q)$ sao cho hình chiếu vuông góc của hình bình hành đó trên mặt phẳng $(Q)$ là một hình vuông.

*Chứng minh.* Gọi hình bình hành đã cho là $ABCD$ với góc nhọn $ABC$ và $AB = c$, $CB = a$, $AC = b$. Giả sử đã tìm được mặt phẳng $(Q)$ thỏa mãn điều kiện nói trong nhận xét. Không mất tính tổng quát giả sử $(Q)$ đi qua $B$. Ta gọi $A', C', D'$ là hình chiếu của $A, C, D$ trên $(Q)$ (Hình 1).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/269/figures/fig-t8-thpt-h1.svg' | relative_url }}" alt="Hình 1 bài T8/THPT: chiếu vuông góc hình bình hành ABCD lên mặt phẳng Q thành hình vuông A'BC'D'">
  <figcaption>Hình 1 — Bài T8/THPT</figcaption>
</figure>

Ta thấy $A'BC'$ là tam giác vuông cân. Đặt $BA' = BC' = x$. Xét hình thang vuông $AA'C'C$. Ta có $AA' = \sqrt{c^2 - x^2}$; $CC' = \sqrt{a^2 - x^2}$; $A'C' = \sqrt{2}\,x$. Theo định lí Pitago ta có:
$$\left(\sqrt{c^2 - x^2} - \sqrt{a^2 - x^2}\right)^2 + (\sqrt{2}\,x)^2 = b^2.$$
Sau khi rút gọn ta có:
$$x^4 - (a^2 + c^2)x^2 + S^2 = 0 \quad (*),$$
trong đó $S$ là diện tích hình bình hành $ABCD$. Coi $(*)$ như là phương trình bậc hai đối với $x^2$. Tuy nhiên trong hai nghiệm dương này chỉ có nghiệm nhỏ hơn thỏa mãn điều kiện $x^2 < a^2$; $x^2 < c^2$. Giả sử nghiệm nhỏ này là $d^2$ ($d > 0$). Lấy $x = d$. Ta dễ dàng xác định được mặt phẳng $(Q)$ nói trong nhận xét.

**Nhận xét 2.** Nếu cắt mặt trụ tròn xoay bởi một mặt phẳng không song song và không vuông góc với trục của mặt trụ đó thì giao tuyến nhận được là một elíp.

*Chứng minh.* Giả sử mặt trụ và mặt phẳng nói trong nhận xét là $(T)$ và $(P)$. Lấy hai mặt cầu $(O_1)$, $(O_2)$ cùng nội tiếp mặt trụ và tiếp xúc với $(P)$ lần lượt tại $F_1, F_2$ (Hình 2). Gọi $(E)$ là elíp vẽ trong $(P)$ với các tiêu điểm $F_1, F_2$ và độ dài trục lớn là $O_1 O_2$. Ta chứng minh $(T) \cap (P) = (E)$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/269/figures/fig-t8-thpt-h2.svg' | relative_url }}" alt="Hình 2 bài T8/THPT: mặt trụ tròn xoay và hai mặt cầu Dandelin O1, O2">
  <figcaption>Hình 2 — Bài T8/THPT</figcaption>
</figure>

Gọi đường tròn lớn của $(O_1), (O_2)$ thuộc $(T)$ là $(C_1), (C_2)$. Giả sử $M \in (T) \cap (P)$. Giả sử đường sinh của $(T)$ đi qua $M$ lần lượt cắt $(C_1), (C_2)$ tại $A_1$ và $A_2$. Ta có:
$$MF_1 + MF_2 = MA_1 + MA_2 = A_1 A_2 = O_1 O_2 \implies M \in (E).$$
Giả sử $M \notin (T) \cap (P) \implies M \notin (T)$ hoặc $M \notin (P)$. Nếu $M \notin (P)$ thì $M \notin (E)$. Nếu $M \in (P)$ thì $M \notin (T)$. Lấy $M' \in (T) \cap (P)$, $M' \ne M$. Đường thẳng $MM'$ cắt $(T)$ tại $M''$ khác $M, M'$. Đương nhiên $M'' \in (T) \cap (P)$. Theo chứng minh trên $M', M'' \in (E)$. Vì một đường thẳng không thể cắt elíp tại ba điểm nên $M \notin (E)$. Tóm lại $(T) \cap (P) = (E)$.

**Trở lại bài toán đang xét:** Ta chọn mặt phẳng $(Q)$ sao cho hình chiếu vuông góc của $ABCD$ lên $(Q)$ là hình vuông $A'B'C'D'$ (Bổ đề 1).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/269/figures/fig-t8-thpt-h3.svg' | relative_url }}" alt="Hình 3 bài T8/THPT: mặt trụ chứa đường tròn nội tiếp hình vuông cắt mặt phẳng hình bình hành theo elíp">
  <figcaption>Hình 3 — Bài T8/THPT</figcaption>
</figure>

Gọi $(E')$ là đường tròn nội tiếp hình vuông $A'B'C'D'$. Gọi $(T)$ là mặt trụ tròn xoay chứa $(E')$ (Hình 3). Đặt $(P) = \text{mp}(ABCD)$, $(E) = (T) \cap (P)$. Theo Bổ đề 2, $(E)$ là elíp. Do tính chất của phép chiếu, $(E)$ tiếp xúc với các cạnh của $ABCD$ tại trung điểm của chúng. Cũng do tính chất của phép chiếu dễ thấy:
$$A_1 C_1 = \frac{\sqrt{2}}{2}\,m, \qquad B_1 D_1 = \frac{\sqrt{2}}{2}\,n.$$

**Nhận xét.** Thực ra trong lời giải trên chưa đề cập đến tính duy nhất của elíp nói trong đề bài. Để giải quyết vấn đề này một cách chính xác cần có những kiến thức vượt quá chương trình phổ thông. Tòa soạn và tác giả xin chân thành xin lỗi bạn đọc.

*NGUYỄN MINH HÀ*
