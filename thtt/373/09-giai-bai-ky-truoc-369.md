---
layout: thtt_article
title: "Giải bài kì trước (Các bài của số 369)"
slug: "09-giai-bai-ky-truoc-369"
section: "Giải bài kì trước"
author: "Ban Biên tập THTT"
issue: 373
month: "07"
year: 2008
magazine_pages: "18–26"
pages: "18–26"
lang: vi
permalink: /thtt/373/09-giai-bai-ky-truoc-369/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/373/photos/banner-giai-bai-ky-truoc.webp' | relative_url }}" alt="Chuyên mục Giải bài kì trước">
</figure>

### Bài T1/369

*Với mỗi số tự nhiên $n$ lớn hơn $6$, gọi $A_n$ là tập hợp các số tự nhiên nhỏ hơn $n$ và không nhỏ hơn $\dfrac{n}{2}$. Hãy tìm $n$ sao cho trong $A_n$ không có số chính phương nào.*

**Lời giải.** Giả sử $A_n$ là tập hợp các số thỏa mãn đề bài. Gọi số chính phương lớn nhất mà nhỏ hơn $\dfrac{n}{2}$ là $m^2$ thì theo giả thiết có

$$m^2 < \frac{n}{2} < n \le (m + 1)^2 \tag{1}$$

Vì $n > 6$ nên từ $(1)$ có $m \ge 2$ $(2)$.

Lại từ $(1)$ có $2m^2 < n \le (m + 1)^2$, do đó $2m^2 < m^2 + 2m + 1$, hay $m^2 < 2m + 1$, suy ra $m^2 \le 2m$, hay $m(2 - m) \ge 0$.

Vì $m \ge 2$ theo $(2)$ nên bất đẳng thức trên chỉ xảy ra khi $m = 2$. Thay $m = 2$ vào $(1)$ có $4 < \dfrac{n}{2} < n \le 9$, suy ra $8 < n \le 9$.

Vậy chỉ có thể $n = 9$. Thử lại thấy $A_9 = \{5, 6, 7, 8\}$ thỏa mãn điều kiện đề bài. $\square$

**Nhận xét.** Một số bạn lập luận không chặt chẽ, có bạn xét quá nhiều trường hợp hoặc không thử lại để thấy tồn tại tập $A_n$ như thế. Có bạn viết không chuẩn xác như sau: $\dfrac{n}{2} \le A_n < n$. (Các bạn giải đúng đến từ Vĩnh Phúc, Thanh Hóa, Hà Tĩnh.) — *Việt Hải*

### Bài T2/369

*Cho tam giác nhọn $ABC$ có góc $\widehat{BAC} = 60^\circ$. Trên các cạnh $AC$ và $AB$ theo thứ tự lấy các điểm $E$ và $F$ sao cho $\widehat{EBC} = \widehat{FCB} = 30^\circ$. Chứng minh rằng*

$$BF = FE = EC \ge \frac{BC}{2}.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/373/figures/fig-09-t2-369.svg' | relative_url }}" alt="Hình vẽ lời giải bài T2/369">
  <figcaption>Hình vẽ bài T2/369</figcaption>
</figure>

**Lời giải.** Ta có $\widehat{ABC} + \widehat{ACB} = 120^\circ \Rightarrow \widehat{ABE} + \widehat{ACF} = 60^\circ = \widehat{FEB} + \widehat{EFC}$ $(1)$.

Từ $C$ dựng tia vuông góc với $BC$, cắt $BE$ tại $K$, ta có $\triangle OCK$ đều (vì $\widehat{KOC} = \widehat{KCO} = 60^\circ$), do đó $BO = OC = CK$. Mặt khác, $\widehat{FBO} = \widehat{ECK} (= 60^\circ - \widehat{ACF})$ nên $\triangle FBO = \triangle ECK$ (g.c.g) $\Rightarrow BF = CE$.

Bây giờ giả sử $BF = CE > FE$ (trường hợp ngược lại chứng minh tương tự). Khi đó $\widehat{FEB} > \widehat{FBE}$ và $\widehat{EFC} > \widehat{ECF}$, nên $\widehat{FEB} + \widehat{EFC} > \widehat{FBE} + \widehat{ECF} = 60^\circ$, trái với $(1)$.

Vậy ta có $BF = CE = FE$ $(2)$.

Hạ $BH \perp CF$ ($H$ thuộc $FC$). Trong tam giác vuông $BCH$ có $\widehat{BCH} = 30^\circ$, nên $BH = \dfrac{1}{2}BC$. Vì $BF \ge BH$ nên $BF \ge \dfrac{1}{2}BC$ $(3)$.

Đẳng thức xảy ra khi $F \equiv H \Leftrightarrow ABC$ là tam giác đều. Từ $(2)$ và $(3)$ ta có điều phải chứng minh. $\square$

**Nhận xét.** Đây là bài toán hay và tương đối khó. Ngoài cách giải trên đây, một số bạn dựng thêm tam giác đều $BCM$ (nằm trong nửa mặt phẳng bờ $BC$, chứa $A$) và chứng minh $\triangle MEF$ đều, cũng dẫn đến kết quả cần chứng minh. Ta còn có kết quả: điểm $O$ cách đều ba đỉnh của $\triangle ABC$. (Các bạn có lời giải tốt đến từ Hà Nội, Vĩnh Phúc, Bắc Ninh, Nghệ An, Quảng Ngãi, Khánh Hòa, Bạc Liêu.) — *Nguyễn Xuân Bình*

### Bài T3/369

*Tìm bốn số nguyên $a, b, c, d$ phân biệt trong tập hợp $\{10 ; 21 ; 37 ; 51\}$ sao cho*

$$ab + bc - ad = 637. \tag{1}$$

**Lời giải.** Trong bốn số $a, b, c, d$ có ba số lẻ và một số chẵn. Xét các trường hợp:

- $d = 10$ thì $a, b, c$ lẻ $\Rightarrow ab + bc - 10a$ là số chẵn, mâu thuẫn với $(1)$. Trường hợp này bị loại.
- $c = 10$ thì $a, b, d$ lẻ $\Rightarrow ab + 10b - ad$ là số chẵn, mâu thuẫn với $(1)$. Trường hợp này bị loại.
- $b = 10$ thì $10(a + c) - ad = 637$ suy ra $ad$ có tận cùng là $3$. Trường hợp này cũng bị loại vì trong ba số $21; 37; 51$ không có hai số nào mà tích có tận cùng là $3$.
- $a = 10$ thì $10(b - d) = 637 - bc \Rightarrow bc$ có tận cùng là $7 \Rightarrow b, c \in \{21 ; 37 ; 51\}$.
  Do $bc \ge 21 \cdot 37 = 777 > 637$ nên $637 - bc < 0$. Vậy $b < d$. Suy ra $b \in \{21 ; 37\}$.
  - Với $b = 21$ thì $c = 37; d = 51$: không thỏa mãn $(1)$.
  - Với $b = 37$ thì $c = 21; d = 51$: thỏa mãn $(1)$.

Vậy $a = 10, b = 37, c = 21, d = 51$ là bốn số cần tìm. $\square$

**Nhận xét.** Có rất nhiều cách khác nhau để giải bài này. Tất cả các bạn đều tìm đúng kết quả, tuy nhiên một số bạn lập luận còn dài và không chặt chẽ. (Các bạn giải ngắn gọn đến từ Phú Thọ, Vĩnh Phúc, Bắc Ninh, Thái Bình, Nghệ An, Bạc Liêu.) — *Trần Hữu Nam*

### Bài T4/369

*Giải phương trình*

$$(x + 3)\sqrt{(4 - x)(12 + x)} = 28 - x. \tag{1}$$

**Lời giải.**

*Cách 1. (Theo đa số các bạn).* Điều kiện để PT $(1)$ có nghiệm là

$$\begin{cases} (4 - x)(12 + x) \ge 0 \\ (x + 3)(28 - x) \ge 0 \end{cases} \Leftrightarrow \begin{cases} -12 \le x \le 4 \\ -3 \le x \le 28 \end{cases} \Leftrightarrow -3 \le x \le 4. \tag{*}$$

Với điều kiện $(*)$:

$$(1) \Leftrightarrow (x + 3)^2(4 - x)(12 + x) = (28 - x)^2 \Leftrightarrow x^4 + 14x^3 + 10x^2 - 272x + 352 = 0$$

$$\Leftrightarrow (x^2 + 6x - 22)(x^2 + 8x - 16) = 0 \Leftrightarrow \left[\begin{array}{l} x^2 + 6x - 22 = 0 \\ x^2 + 8x - 16 = 0 \end{array}\right. \Leftrightarrow \left[\begin{array}{l} x_1 = -3 + \sqrt{31}, \; x_2 = -3 - \sqrt{31} \\ x_3 = -4 + 4\sqrt{2}, \; x_4 = -4 - 4\sqrt{2}. \end{array}\right.$$

Đối chiếu với điều kiện $(*)$ chỉ có $x_1$ và $x_3$ thỏa mãn.

*Cách 2.* Đặt $u = x + 3$; $v = \sqrt{(4 - x)(12 + x)}$ (với $v \ge 0$). Khi đó PT $(1)$ trở thành

$$2uv = u^2 + v^2 - 1 \Leftrightarrow (u - v)^2 = 1 \Leftrightarrow \left[\begin{array}{l} v = u - 1 \\ v = u + 1. \end{array}\right.$$

- Với $v = u - 1 \ge 0$ ta có $\begin{cases} x + 3 \ge 1 \\ (4 - x)(12 + x) = (x + 2)^2 \end{cases} \Leftrightarrow \begin{cases} x \ge -2 \\ x^2 + 6x - 22 = 0 \end{cases} \Leftrightarrow x = -3 + \sqrt{31}$.
- Với $v = u + 1 \ge 0$ ta có $\begin{cases} x + 3 \ge -1 \\ (4 - x)(12 + x) = (x + 4)^2 \end{cases} \Leftrightarrow \begin{cases} x \ge -4 \\ x^2 + 8x - 16 = 0 \end{cases} \Leftrightarrow x = -4 + 4\sqrt{2}$.

Vậy PT $(1)$ có tập nghiệm là $\{\sqrt{31} - 3 ; 4\sqrt{2} - 4\}$. $\square$

**Nhận xét.** Không ít bạn đặt điều kiện là $-12 \le x \le 4$ rồi đi đến kết luận PT $(1)$ có 4 nghiệm là $-3 \pm \sqrt{31}; -4 \pm 4\sqrt{2}$ (sai). (Các bạn giải gọn và chính xác đến từ Hà Nội, Hà Tây, Bắc Ninh, Vĩnh Phúc, Phú Thọ, Hà Nam, Thanh Hóa, Nghệ An, Quảng Trị, Phú Yên.) — *Phạm Thị Bạch Ngọc*

### Bài T5/369

*Cho tam giác $ABC$ với $\widehat{BAC} \ne 45^\circ$, nội tiếp đường tròn $(O)$ và ngoại tiếp đường tròn $(I)$ sao cho $\widehat{AIO} = 90^\circ$. Trên tia $BC$ lấy điểm $D$ sao cho $BD = AB + AC$. Qua $D$ kẻ đường thẳng tiếp xúc với đường tròn $(O)$ tại $E$. Tiếp tuyến tại $B$ của đường tròn $(O)$ cắt đường thẳng $DE$ ở $F$; $CF$ cắt đường tròn $(O)$ lần nữa tại $K$. Gọi $G$ là trọng tâm của tam giác $ABC$. Chứng minh rằng $IG$ song song với $EK$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/373/figures/fig-09-t5-369.svg' | relative_url }}" alt="Hình vẽ lời giải bài T5/369">
  <figcaption>Hình vẽ bài T5/369</figcaption>
</figure>

**Lời giải.** Giả sử tia $AI$ cắt đường tròn $(O)$ tại $P$. Khi đó $PB = PC = PI$ $(1)$.

Sử dụng *định lí Ptolemy* cho tứ giác nội tiếp $ABPC$, ta thu được

$$AB \cdot PC + AC \cdot PB = BC \cdot PA. \tag{2}$$

Từ $(1)$ và $(2)$ (kết hợp $\widehat{AIO} = 90^\circ \Rightarrow PA = 2PI = 2PB$) suy ra

$$AB + AC = 2BC. \tag{3}$$

Gọi $N$ là giao điểm của $AP$ và $BC$. Theo tính chất đường phân giác, ta thấy

$$\frac{IA}{IN} = \frac{BA}{BN} = \frac{CA}{CN} = \frac{BA + CA}{BN + CN} = \frac{BA + CA}{BC}. \tag{4}$$

Từ $(3)$ và $(4)$ ta có $\dfrac{IA}{IN} = 2$ $(5)$.

Nếu gọi $M$ là trung điểm của $BC$ thì $\dfrac{GA}{GM} = 2$ $(6)$. Từ $(5)$ và $(6)$ suy ra $IG \parallel BC$ $(7)$.

Từ $(3)$ và giả thiết $BD = AB + AC \Rightarrow BC = CD$.

Lại vì $\triangle FBK \sim \triangle FCB$ và $\triangle FEK \sim \triangle FCE$ nên $\dfrac{BK}{BC} = \dfrac{FB}{FC}$; $\dfrac{FE}{FC} = \dfrac{EK}{CE}$, kết hợp với $BC = CD$, $FB = FE$, suy ra $\dfrac{BK}{CD} = \dfrac{EK}{CE}$. Ngoài ra $\widehat{BKE} = \widehat{ECD} \Rightarrow \triangle BKE \sim \triangle DCE$. Dẫn đến $\widehat{CDE} = \widehat{KBE} = \widehat{KEF}$. Do đó $KE \parallel CD$, hay $KE \parallel BC$ $(8)$.

Từ $(7)$ và $(8)$ ta thấy $IG \parallel EK$ (đpcm). $\square$

**Nhận xét.** Để giải bài toán này chúng ta đi qua hai công đoạn: dùng định lí Ptolemy cho tứ giác nội tiếp $ABPC$ và tính chất đường phân giác để chứng minh $IG \parallel BC$; dùng tính chất tứ giác điều hòa $BKEC$ suy ra $\triangle BKE \sim \triangle DCE$, từ đó $KE \parallel BC$. (Các bạn có lời giải tốt đến từ Vĩnh Phúc, Bắc Ninh, Hải Phòng, Hà Nam, Thái Bình, Nam Định, Thanh Hóa, Nghệ An, Phú Yên.) — *Hồ Quang Vinh*

### Bài T6/369

*Cho $a_1, a_2, \dots, a_n$ là các số nguyên dương tuỳ ý thoả mãn hai điều kiện sau:*
*i) $a_i < 2008$ với mọi $i = 1, 2, \dots, n$.*
*ii) Bội số chung nhỏ nhất của hai số bất kì trong chúng đều lớn hơn $2008$.*
*Chứng minh rằng $\displaystyle\sum_{i=1}^n \frac{1}{a_i} < 2$.*

**Lời giải.** Giả sử $k_i$ là số các số nguyên dương, là bội của $a_i$ và không vượt quá $2008$. Các số này là $a_i, 2a_i, \dots, k_i a_i$. Do đó $k_i a_i \le 2008 < (k_i + 1)a_i$. Suy ra $k_i = \left[\dfrac{2008}{a_i}\right]$, ở đây $[a]$ là số nguyên lớn nhất không vượt quá $a$.

Nếu trong các số $1, 2, 3, \dots, 2008$ có một số nào đó chia hết cho đồng thời hai trong các số $a_1, a_2, \dots, a_n$ thì từ giả thiết ii) suy ra số đó phải lớn hơn $2008$, vô lí. Từ đó

$$\sum_{i=1}^n \left[\frac{2008}{a_i}\right] \le 2008.$$

Mặt khác $\left[\dfrac{2008}{a_i}\right] > \dfrac{2008}{a_i} - 1$, với mọi $i = 1, 2, \dots, n$. Do đó

$$\sum_{i=1}^n \left(\frac{2008}{a_i} - 1\right) < 2008.$$

Suy ra $\displaystyle\sum_{i=1}^n \frac{2008}{a_i} < 2008 + n < 2 \cdot 2008$. Vậy $\displaystyle\sum_{i=1}^n \frac{1}{a_i} < 2$. Ta có điều phải chứng minh. $\square$

**Nhận xét.** Một số bạn đã chứng minh bài toán tổng quát hơn khi thay $2008$ bằng $m$: $a_i < m$ và $\text{BCNN}(a_i, a_j) > m$. (Các bạn có lời giải tốt đến từ Nghệ An, Hà Tây, Hà Nội, Hải Dương, TP. Hồ Chí Minh.) — *Thanh Hồng*

### Bài T7/369

*Chứng minh bất đẳng thức*

$$(3a + 2b + c)\left(\frac{1}{a} + \frac{1}{b} + \frac{1}{c}\right) \le \frac{45}{2}$$

*trong đó các số $a, b, c$ thuộc đoạn $[1 ; 2]$. Dấu bằng xảy ra khi nào?*

**Lời giải.** Ta sẽ chứng minh rằng nếu các số $a, b, c$ thuộc đoạn $[1 ; 2]$ thì có:

$$(a + b + c)\left(\frac{1}{a} + \frac{1}{b} + \frac{1}{c}\right) \le 10 \tag{1}$$

$$3a + 2b + c \le \frac{9}{4}(a + b + c). \tag{2}$$

- *Chứng minh bất đẳng thức $(1)$:* Ta có $(1)$ tương đương với

$$\frac{a}{b} + \frac{b}{a} + \frac{c}{b} + \frac{b}{c} + \frac{a}{c} + \frac{c}{a} \le 7. \tag{3}$$

Vì vai trò của $a, b, c$ như nhau nên không mất tính tổng quát, có thể giả thiết $a \ge b \ge c$. Khi đó, ta có

$$\frac{b}{a} \le 1, \; \frac{c}{b} \le 1 \Rightarrow \left(1 - \frac{b}{a}\right)\left(1 - \frac{c}{b}\right) \ge 0 \Rightarrow \frac{b}{a} + \frac{c}{b} \le 1 + \frac{c}{a} \tag{4}$$

và

$$\frac{a}{b} \ge 1, \; \frac{b}{c} \ge 1 \Rightarrow \left(1 - \frac{a}{b}\right)\left(1 - \frac{b}{c}\right) \ge 0 \Rightarrow \frac{a}{b} + \frac{b}{c} \le 1 + \frac{a}{c}. \tag{5}$$

Cộng theo vế các bất đẳng thức $(4), (5)$ ta được $\dfrac{a}{b} + \dfrac{b}{a} + \dfrac{c}{b} + \dfrac{b}{c} \le 2 + \dfrac{a}{c} + \dfrac{c}{a}$, do đó

$$\frac{a}{b} + \frac{b}{a} + \frac{c}{b} + \frac{b}{c} + \frac{a}{c} + \frac{c}{a} \le 2 + 2\left(\frac{a}{c} + \frac{c}{a}\right). \tag{6}$$

Mặt khác, có $1 \le a \le 2, 1 \le c \le 2 \Rightarrow (a - 2c)(c - 2a) \ge 0 \Rightarrow 2a^2 + 2c^2 \le 5ac \Rightarrow \dfrac{a}{c} + \dfrac{c}{a} \le \dfrac{5}{2}$ $(7)$.

Từ $(6), (7)$, suy ra $\dfrac{a}{b} + \dfrac{b}{a} + \dfrac{c}{b} + \dfrac{b}{c} + \dfrac{a}{c} + \dfrac{c}{a} \le 2 + 2 \cdot \dfrac{5}{2} = 7$. Bất đẳng thức $(1)$ được chứng minh. Đẳng thức xảy ra khi $a = b = 2, c = 1$ hoặc $b = c = 1, a = 2$ và các hoán vị của $a, b, c$.

- *Chứng minh bất đẳng thức $(2)$:* Ta có

$$\frac{9}{4}(a + b + c) - (3a + 2b + c) = \frac{1}{4}(b + 5c - 3a) \ge 0$$

(vì $b + 5c \ge 6 \ge 3a$), suy ra $(2)$ được chứng minh. Đẳng thức xảy ra khi $a = 2, b = c = 1$.

Từ các bất đẳng thức $(1), (2)$ suy ra

$$(3a + 2b + c)\left(\frac{1}{a} + \frac{1}{b} + \frac{1}{c}\right) \le \frac{9}{4}(a + b + c)\left(\frac{1}{a} + \frac{1}{b} + \frac{1}{c}\right) \le \frac{9}{4} \cdot 10 = \frac{45}{2}.$$

Bất đẳng thức trong đầu bài được chứng minh. Dấu bằng xảy ra khi $a = 2, b = c = 1$. $\square$

**Nhận xét.** Có thể giải bài toán bằng cách đặt $f(a, b, c) = (3a + 2b + c)\left(\dfrac{1}{a} + \dfrac{1}{b} + \dfrac{1}{c}\right)$ rồi lần lượt chứng minh rằng $f(a, b, c) \le f(2, b, c)$ và $f(2, b, c) \le \dfrac{45}{2}$. (Các bạn có lời giải tốt đến từ Hà Nội, Thái Nguyên, Bắc Ninh, Thanh Hóa, Nghệ An, Thừa Thiên – Huế, Phú Yên, Đắk Lắk.) — *Nguyễn Anh Dũng*

### Bài T8/369

*Cho tam giác $ABC$ nội tiếp đường tròn $(O)$ và có độ dài các cạnh $BC = a, CA = b, AB = c$. Gọi $A_1, B_1, C_1$ theo thứ tự là trung điểm các cạnh $BC, CA, AB$; $A_2, B_2, C_2$ theo thứ tự là điểm chính giữa các cung $\overparen{BC}$ (không chứa $A$), $\overparen{CA}$ (không chứa $B$), $\overparen{AB}$ (không chứa $C$). Vẽ các đường tròn $(O_1), (O_2), (O_3)$ theo thứ tự có đường kính là $A_1 A_2, B_1 B_2, C_1 C_2$. Chứng minh bất đẳng thức*

$$\mathcal{P}_{A/(O_1)} + \mathcal{P}_{B/(O_2)} + \mathcal{P}_{C/(O_3)} \ge \frac{(a + b + c)^2}{3}.$$

*Đẳng thức xảy ra khi nào?*

**Lời giải.** *(Theo bạn Hoàng Minh Lập, 9E, THCS Quang Trung, Kiến Xương, Thái Bình).*

Trước hết, xin phát biểu không chứng minh bổ đề quen thuộc sau:

- **Bổ đề.** *Cho tam giác $ABC$ nội tiếp đường tròn $(O)$. Đường tròn $(O')$ tiếp xúc với $(O)$ tại điểm $M$ thuộc cung $\overparen{BC}$ không chứa $A$. Các điểm $A', B', C'$ thuộc $(O')$ sao cho $AA', BB', CC'$ tiếp xúc với $(O')$. Khi đó $BC \cdot AA' = CA \cdot BB' + AB \cdot CC'$.* (Có thể tìm thấy phép chứng minh bổ đề trên ở bài T11/359, THTT số 363, tháng 9 năm 2007.)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/373/figures/fig-09-t8-369.svg' | relative_url }}" alt="Hình vẽ lời giải bài T8/369">
  <figcaption>Hình vẽ bài T8/369</figcaption>
</figure>

- *Trở lại việc giải bài toán:* Lấy điểm $X$ thuộc đường tròn $(O_1)$ sao cho $AX$ tiếp xúc với đường tròn $(O_1)$. Áp dụng bổ đề ta có

$$BC \cdot AX = CA \cdot BA_1 + AB \cdot CA_1 = (CA + AB)\frac{BC}{2} \Rightarrow AX = \frac{b + c}{2}.$$

Do đó $\mathcal{P}_{A/(O_1)} = AX^2 = \dfrac{(b + c)^2}{4}$. Tương tự như trên ta có $\mathcal{P}_{B/(O_2)} = \dfrac{(c + a)^2}{4}$; $\mathcal{P}_{C/(O_3)} = \dfrac{(a + b)^2}{4}$.

Suy ra

$$\mathcal{P}_{A/(O_1)} + \mathcal{P}_{B/(O_2)} + \mathcal{P}_{C/(O_3)} = \frac{1}{4}\bigl((b + c)^2 + (c + a)^2 + (a + b)^2\bigr)$$

$$= \frac{(a + b + c)^2}{3} + \frac{1}{12}\bigl((b - c)^2 + (c - a)^2 + (a - b)^2\bigr) \ge \frac{(a + b + c)^2}{3}.$$

Đẳng thức xảy ra khi và chỉ khi tam giác $ABC$ đều. $\square$

**Nhận xét.** Rất nhiều bạn tham gia giải và đều giải đúng, tuy nhiên một số bạn cho lời giải hơi dài (vì không biết sử dụng bổ đề nêu trên). (Các bạn có lời giải tốt đến từ Thái Nguyên, Nghệ An, Thừa Thiên – Huế, Vĩnh Long.) — *Nguyễn Minh Hà*

### Bài T9/369

*Tìm tất cả các số nguyên dương $x, y, z, n$ thỏa mãn điều kiện $x! + y! + z! = 5 \cdot n!$, trong đó kí hiệu $k! = 1 \cdot 2 \cdots k$.*

**Lời giải.** *(Theo bạn Vũ Minh Thắng, 10T, Khối THPT chuyên ĐHSP Hà Nội).*

Không giảm tổng quát giả sử $x \ge y \ge z$. Khi đó $5 \cdot n! \le 3 \cdot x! < 5 \cdot x!$ dẫn đến $n < x \Rightarrow n + 1 \le x$.

Lại có $5 \cdot n! > x! \ge (n + 1)!$ nên $5 > n + 1 \Rightarrow n \in \{1, 2, 3\}$.

- Với $n = 1$ thì $x! + y! + z! = 5$ suy ra $x \le 2$.
  - Nếu $x = 1$ thì $y = 1, z = 1$ (loại).
  - Nếu $x = 2$ thì $y! + z! = 3$ mà $2 \ge y \ge z$ nên $y = 2, z = 1$. Vậy $(x ; y ; z) = (2 ; 2 ; 1)$.
- Với $n = 2$ thì $x! + y! + z! = 10$ suy ra $x \le 3$. Tương tự thử với $x = 1, 2, 3$ với chú ý là $x \ge y \ge z$ ta thu được $(x ; y ; z) = (3 ; 2 ; 2)$.
- Với $n = 3$ thì $x! + y! + z! = 30$ suy ra $x \le 4$. Tương tự thử với $x = 1, 2, 3, 4$ (chú ý $x \ge y \ge z$) ta không tìm được bộ $(x ; y ; z)$ nào thỏa mãn yêu cầu đề bài.

Vậy ta có $(x ; y ; z ; n) = (2 ; 2 ; 1 ; 1), (2 ; 1 ; 2 ; 1), (1 ; 2 ; 2 ; 1), (3 ; 2 ; 2 ; 2), (2 ; 3 ; 2 ; 2), (2 ; 2 ; 3 ; 2)$. $\square$

**Nhận xét.** Một số bạn khi giả thiết $x \ge y \ge z$ và tìm được hai nghiệm $(2 ; 2 ; 1 ; 1)$ và $(3 ; 2 ; 2 ; 2)$ đã kết luận đó là tất cả các nghiệm của bài toán (thiếu các hoán vị). (Các bạn có lời giải tốt đến từ Vĩnh Phúc, Hà Nội, Nam Định, Hải Dương, Thanh Hóa, Nghệ An, Bình Định, Đà Nẵng.) — *Đặng Hùng Thắng*

### Bài T10/369

*Cho hai số thực $a, b$ thuộc khoảng $(0 ; 4)$. Dãy số $(a_n), (n = 0, 1, \dots)$ được xác định bởi:*

$$a_0 = a ; \quad a_1 = b ; \quad a_{n+2} = \frac{2(a_{n+1} + a_n)}{\sqrt{a_{n+1}} + \sqrt{a_n}}.$$

*Chứng minh rằng dãy số $(a_n), (n = 0, 1, \dots)$ có giới hạn và tìm giới hạn đó.*

**Lời giải.** Đặt $x_n = \min\{a_n, a_{n+1}\}$, $n = 0, 1, 2, \dots$ Chú ý rằng với mọi số thực $x, y$ mà $0 < x \le y < 4$ ta có

$$x < 2\sqrt{x} \le \frac{2(x + y)}{\sqrt{x} + \sqrt{y}} \le 2\sqrt{y} < 4. \tag{1}$$

Do đó chứng minh bằng quy nạp theo $n$ ta có $0 < a_n < 4$, với mọi $n \ge 0$. Cũng từ $(1)$ ta suy ra

$$a_{n+2} = \frac{2(a_{n+1} + a_n)}{\sqrt{a_{n+1}} + \sqrt{a_n}} \ge 2\sqrt{x_n} > x_n. \tag{2}$$

Hệ quả là $x_{n+1} \ge x_n$. Như vậy $0 < x_0 \le x_1 \le x_2 \le \dots < 4$. Từ đó suy ra tồn tại $\displaystyle\lim_{n \to +\infty} x_n$ và giới hạn này thuộc khoảng $(0 ; 4]$.

Từ $(2)$ có $a_{n+3} \ge 2\sqrt{x_{n+1}} \ge 2\sqrt{x_n}$. Bởi vậy

$$x_{n+2} = \min\{a_{n+2}, a_{n+3}\} \ge 2\sqrt{x_n}. \tag{3}$$

Đặt $x = \displaystyle\lim_{n \to +\infty} x_n$. Từ $(3)$, cho $n \to +\infty$, ta nhận được $x \ge 2\sqrt{x}$. Suy ra $x \ge 4$, do đó $x = 4$, vì $0 < x \le 4$.

Tóm lại $\displaystyle\lim_{n \to +\infty} x_n = 4$. Trong khi đó $x_n \le a_n < 4$ với mọi $n = 0, 1, \dots$ Theo định lí kẹp ta có kết luận $\displaystyle\lim_{n \to +\infty} a_n = 4$. $\square$

**Nhận xét.** Một số bạn học sinh đã nhận xét: đây là bài toán 1, trang 166 trong quyển sách *"Tuyển tập đề thi Olympic 30-4 lần XII – 2006"* của NXBGD. Lời giải trên gọn gàng hơn lời giải trong quyển sách đó. — *Nguyễn Minh Đức*

### Bài T11/369

*Xác định hàm số $f: \mathbb{R}^+ \to \mathbb{R}^+$ sao cho*

$$f(f(x)) + f(x) = \left(26^{3^{2008}} + \left(26^{3^{2008}}\right)^2\right) x. \tag{1}$$

**Lời giải.** *(Dựa theo ý của nhiều bạn).*

Đặt $26^{3^{2008}} = a$ thì $a > 0$ và $(1)$ có dạng

$$f(f(x)) + f(x) = (a^2 + a)x, \quad \forall x \in \mathbb{R}^+. \tag{2}$$

Kí hiệu $f_n(x) = \underbrace{f(f(\dots f}_{n \text{ lần}}(x)\dots))$, $f_0(x) = x$. Thay $x$ bởi $f_n(x)$, từ $(2)$ ta thu được

$$f_{n+2}(x) + f_{n+1}(x) = (a^2 + a)f_n(x), \quad \forall x \in \mathbb{R}^+$$

hay $(f_{n+2}(x) - a f_{n+1}(x)) + (a + 1)(f_{n+1}(x) - a f_n(x)) = 0$, $\forall x \in \mathbb{R}^+$.

Với mỗi $x = x_0 > 0$ cố định cho trước, xét dãy $u_0 = x_0, u_{n+1} = f(u_n), n = 0, 1, \dots$ ta thu được

$$u_n > 0, \quad u_{n+2} + u_{n+1} - (a^2 + a)u_n = 0, \quad n = 0, 1, 2, 3, \dots \tag{3}$$

Đây là dãy sai phân bậc hai với phương trình đặc trưng tương ứng $\lambda^2 + \lambda - (a^2 + a) = 0$ có hai nghiệm phân biệt $\lambda_1 = a, \lambda_2 = -(a + 1)$ nên dãy $(3)$ có nghiệm dạng

$$u_n = c_1 a^n + c_2 (-1)^n (a + 1)^n, \quad n = 0, 1, 2, \dots$$

Vì $u_n > 0, n = 0, 1, 2, \dots$ nên với $n = 2k, k \in \mathbb{N}$, ta thu được $c_2 > -c_1\left(\dfrac{a}{a + 1}\right)^{2k}$ và với $n = 2k + 1, k \in \mathbb{N}$, ta thu được $c_2 < c_1\left(\dfrac{a}{a + 1}\right)^{2k+1}$. Suy ra

$$-c_1\left(\frac{a}{a + 1}\right)^{2k} < c_2 < c_1\left(\frac{a}{a + 1}\right)^{2k+1}, \quad k \in \mathbb{N}.$$

Cho $k \to +\infty$, ta thu được $c_2 = 0$. Khi đó $u_n = c_1 a^n, n = 0, 1, 2, \dots$ Do đó $u_0 = c_1$ và $u_1 = a u_0$ hay $f(x_0) = a x_0$ với mọi $x_0 > 0$. Ta thu được hàm số $f(x) = a x = 26^{3^{2008}} x$, hàm số này thỏa mãn điều kiện bài ra. $\square$

**Nhận xét.** Đây là một bài toán chứa đựng kiến thức nâng cao về giải tích gắn với phương trình sai phân bậc hai, dáng điệu tiệm cận và hàm hợp. Dựa vào cách giải, một số bạn còn cho các mở rộng của bài toán (thay số $26^{3^{2008}}$ bởi các số dương tùy ý). (Các bạn có lời giải tốt đến từ Hà Nội, Bắc Ninh, Vĩnh Phúc, Hà Nam, Thái Bình, Quảng Ninh, Hải Dương, Thanh Hóa, Nghệ An, Đà Nẵng, Bình Phước, Phú Yên, Đắk Lắk.) — *Nguyễn Văn Mậu*

### Bài T12/369

*Gọi $S$ là diện tích toàn phần của một tứ diện. Chứng minh rằng tổng diện tích tất cả các thiết diện tạo bởi các mặt phẳng phân giác các góc nhị diện của tứ diện đó không lớn hơn $\dfrac{\sqrt{6}}{2}S$.*

**Lời giải.** *(Dựa theo Lê Xuân Thắng, 11A1, THPT Triệu Sơn 3, Thanh Hóa).*

Gọi $s_i$ là diện tích mặt $\alpha_i$ (cũng là mặt tam giác $A_j A_k A_l$) đối diện đỉnh $A_i$ ($i = 1, 2, 3, 4$) của tứ diện $A_1 A_2 A_3 A_4$; $\widehat{A_i A_j}(A_k, A_l) = (\alpha_l, \alpha_k)$ là góc nhị diện cạnh $A_i A_j$ tạo bởi hai mặt $\alpha_k, \alpha_l$ và $\theta_{kl}$ là độ lớn của góc nhị diện này, $\{i, j, k, l\} = \{1, 2, 3, 4\}$. Gọi $A_{kl}$ là giao điểm của mặt phân giác $(A_i A_j A_{kl})$ của nhị diện $\widehat{A_i A_j}$ và cạnh $A_k A_l$, $s_{ij} = s(\triangle A_i A_j A_{kl})$ là diện tích thiết diện của tứ diện được xét, xác định bởi mặt phân giác đó (hình vẽ).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/373/figures/fig-09-t12-369.svg' | relative_url }}" alt="Hình vẽ lời giải bài T12/369 — Tứ diện và thiết diện phân giác nhị diện">
  <figcaption>Hình vẽ bài T12/369</figcaption>
</figure>

Trước hết, dễ dàng chứng minh hai bổ đề sau đây.

- **Bổ đề 1.** Trong một tứ diện, tổng côsin các nhị diện không lớn hơn $2$: $\sum \cos\theta_{ij} \le 2$ $(1)$.
- **Bổ đề 2.** Thể tích $V$ của một tứ diện được tính theo các diện tích $s_1, s_2$ của hai mặt có cạnh chung với độ dài là $a$ và độ lớn nhị diện cạnh đó là $\alpha$ bởi công thức sau:

$$V = \frac{2s_1 s_2 \sin\alpha}{3a}. \tag{2}$$

*Trở lại bài toán:* Dựng $A_k H \perp (A_i A_j A_l) = H$ và $A_k K \perp A_i A_j = K$, ta được $HK \perp A_i A_j$ và do đó $\widehat{HKA_k} = \theta_{kl}$ là độ lớn nhị diện $\widehat{A_i A_j}$. Mặt khác, $\triangle A_i A_j A_{kl}$ là thiết diện phân giác của nhị diện cạnh $\widehat{A_i A_j}$ nên $A_{kl}$ thuộc cạnh $A_k A_l$, vì vậy $v(A_1 A_2 A_3 A_4) = V = v_1(A_k A_i A_j A_{kl}) + v_2(A_l A_i A_j A_{kl}) = v_1 + v_2$, đồng thời độ lớn của hai nhị diện $\widehat{A_i A_j}(A_k, A_{kl})$ và $\widehat{A_i A_j}(A_{kl}, A_l)$ bằng nhau và bằng $\dfrac{1}{2}\theta_{kl}$. Từ đó, theo $(2)$ ta được

$$V = \frac{2s_k s_l \sin\theta_{kl}}{3 A_i A_j} = \frac{2(s_l + s_k) s_{ij} \sin\dfrac{\theta_{kl}}{2}}{3 A_i A_j}.$$

Từ đó

$$s_{ij} = \frac{2s_k s_l \cos\dfrac{\theta_{kl}}{2}}{s_k + s_l}, \tag{3}$$

trong đó $s_i = s(\triangle A_j A_k A_l)$. Từ $(3)$ thu được

$$s_{ij} \le \sqrt{s_k s_l}\cos\frac{\theta_{kl}}{2}. \tag{4}$$

Ngoài ra, để ý rằng ta còn có BĐT:

$$\sum s_k s_l \le \frac{3}{8}\left(\sum_{i=1}^4 s_i\right)^2. \tag{5}$$

Từ các BĐT $(1), (4), (5)$ và áp dụng BĐT Bunyakovski cho hai bộ $6$ số dương ta được:

$$\sum s_{ij} \le \sum \left(\sqrt{s_k s_l}\cos\frac{\theta_{kl}}{2}\right) \le \sqrt{\left(\sum s_k s_l\right)\left(\sum \cos^2\frac{\theta_{kl}}{2}\right)}$$

$$\le \sqrt{\frac{3}{8}\left(\sum_{i=1}^4 s_i\right)^2 \cdot \left(\frac{\sum \cos\theta_{kl}}{2} + 3\right)} \le \frac{S\sqrt{6}}{2} \quad (\text{đpcm}).$$

Đẳng thức xảy ra khi và chỉ khi $\theta_{12} = \theta_{34}, \theta_{13} = \theta_{24}, \theta_{14} = \theta_{23}$; $s_1 = s_2 = s_3 = s_4$ và $\theta_{12} = \theta_{13} = \theta_{14} = \theta_{34} = \theta_{24} = \theta_{23}$, tức là $A_1 A_2 A_3 A_4$ là một tứ diện đều. $\square$

**Nhận xét.** Một số bạn không sử dụng bổ đề 1, mà thay vào đó sử dụng công thức hình chiếu $s_4 = s_1 \cos\theta_{14} + s_2 \cos\theta_{24} + s_3 \cos\theta_{34}$ hoặc sử dụng BĐT lượng giác $\cos\dfrac{x}{2} \le \dfrac{\sqrt{6}}{8}\cos x + \dfrac{7\sqrt{6}}{24}$ (với $x \in [0, \pi]$) cũng thu được BĐT cần tìm. Ngoài bạn Lê Xuân Thắng, các bạn Phạm Đức Nam (Hà Nội), Vũ Thanh Tú (Hải Dương) có lời giải đúng. — *Nguyễn Đăng Phất*

### Bài L1/369

*Một đồng xu có bề dày $d$ và đường kính $D$ chưa được tích điện. Tại một điểm trên trục qua tâm vuông góc với mặt đồng xu và cách tâm một khoảng $L$ có đặt một điện tích điểm $Q$. Cho biết $d \ll D \ll L$ và $\varepsilon = 1$.*

*a) Tính điện tích hưởng ứng trên các mặt đồng xu.*

*b) Tính lực tương tác điện giữa đồng xu với điện tích điểm $Q$.*

**Lời giải.**

a) Giả sử $Q > 0$, do $d \ll D \ll L$ nên điện trường do điện tích $Q$ gây ra trong đồng xu coi là đều và có cường độ $E = \dfrac{kQ}{L^2}$. Đồng xu là vật dẫn cân bằng nên ở hai mặt xuất hiện các điện tích hưởng ứng với điện tích $-q$ và $q$ sao cho điện trường gây bởi các điện tích hưởng ứng triệt tiêu với điện trường gây bởi điện tích $Q$ trong đồng xu. Do vậy

$$\frac{\sigma}{\varepsilon_0} = E \Leftrightarrow \frac{q}{\dfrac{\pi D^2}{4}} = \varepsilon_0 E = \frac{1}{4\pi}\frac{Q}{L^2} \Rightarrow q = \frac{QD^2}{16L^2}.$$

Mặt đồng xu gần điện tích $Q$ hơn sẽ mang điện tích $-q$, mặt xa mang điện tích $+q$.

b) Do đồng xu ở khá xa điện tích $Q$ nên xem tương tác giữa đồng xu và điện tích $Q$ như các điện tích điểm với nhau, đương nhiên lực tổng hợp sẽ là lực hút:

$$F = \frac{kqQ}{\left(L - \dfrac{d}{2}\right)^2} - \frac{kqQ}{\left(L + \dfrac{d}{2}\right)^2} \approx \frac{2kqQd}{L^3} = \frac{1}{32\pi\varepsilon_0}\cdot\frac{Q^2 D^2 d}{L^5}. \quad \square$$

*(Các bạn giải đúng đến từ Hà Tây, Vĩnh Phúc, Hải Phòng, Thanh Hóa, Quảng Ngãi.)* — *Nguyễn Xuân Quang*

### Bài L2/369

*Một vật khối lượng $m = 1\text{ kg}$ được ném thẳng đứng lên từ mặt đất. Hiệu độ lớn vận tốc lúc ném lên và lúc rơi trở lại mặt đất là $\Delta v = 1\text{ m/s}$. Tính công suất trung bình của lực cản không khí trong thời gian chuyển động, nếu lực cản tỉ lệ thuận với vận tốc chuyển động của vật.*

**Lời giải.** Chọn trục tọa độ $Ox$ thẳng đứng, gốc $O$ tại mặt đất, chiều dương theo chiều chuyển động.

a) *Xét trường hợp vật được ném lên:* Theo định luật II Newton, phương trình chuyển động của vật có dạng:

$$m\frac{\mathrm{d}v}{\mathrm{d}t} = -\alpha v - mg \tag{1}$$

trong đó $\alpha$ là hệ số tỉ lệ. Suy ra $m\,\mathrm{d}v = -\alpha v\,\mathrm{d}t - mg\,\mathrm{d}t = -\alpha\,\mathrm{d}x - mg\,\mathrm{d}t$.

Gọi $t_1$ là khoảng thời gian từ khi bắt đầu ném đến khi vật lên đến độ cao cực đại $H$, ta có:

$$\int_{v_1}^0 m\,\mathrm{d}v = -\int_0^H \alpha\,\mathrm{d}x - \int_0^{t_1} mg\,\mathrm{d}t$$

ở đây $v_1$ là độ lớn vận tốc của vật khi vừa bị ném. Tích phân ta được:

$$-m v_1 = -\alpha H - m g t_1. \tag{2}$$

b) *Xét trường hợp vật rơi xuống:* Khi vật rơi xuống, phương trình chuyển động của vật có dạng:

$$m\frac{\mathrm{d}v}{\mathrm{d}t} = -\alpha v + mg. \tag{3}$$

Suy ra $m\,\mathrm{d}v = -\alpha v\,\mathrm{d}t + mg\,\mathrm{d}t = -\alpha\,\mathrm{d}x + mg\,\mathrm{d}t$.

Gọi $t_2$ là khoảng thời gian khi vật rơi từ độ cao cực đại $H$ tới mặt đất, ta có:

$$\int_0^{v_2} m\,\mathrm{d}v = -\int_H^0 \alpha\,\mathrm{d}x + \int_0^{t_2} mg\,\mathrm{d}t$$

ở đây $v_2$ là độ lớn vận tốc của vật khi rơi tới mặt đất. Tích phân ta được:

$$m v_2 = \alpha H + m g t_2. \tag{4}$$

Từ $(2)$ và $(4)$ suy ra $m(v_1 + v_2) = mg(t_1 + t_2) = mgt$ $(5)$, hay $t = \dfrac{v_1 + v_2}{g}$, trong đó $t$ là thời gian từ khi bắt đầu ném vật đến khi vật rơi trở lại tới mặt đất.

Công của lực cản bằng độ biến thiên động năng của vật:

$$A_c = \frac{m v_1^2}{2} - \frac{m v_2^2}{2} = \frac{m(v_1 - v_2)(v_1 + v_2)}{2}.$$

Công suất trung bình của lực cản là:

$$N = \frac{A_c}{t} = \frac{mg(v_1 - v_2)}{2} = \frac{1 \cdot 10 \cdot 1}{2} = 5\text{ (W)}. \quad \square$$

*(Các bạn có lời giải tốt đến từ Bắc Ninh, Vĩnh Phúc, Quảng Ngãi, Hải Phòng.)* — *Nguyễn Văn Thuận*
