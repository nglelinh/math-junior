---
layout: thtt_article
title: "Định lí Sin, Côsin và những ứng dụng"
slug: "06-dinh-li-sin-cosin-va-nhung-ung-dung"
section: "Bạn đọc tìm tòi"
author: "Cao Minh Quang (GV THPT chuyên Nguyễn Bỉnh Khiêm, Vĩnh Long)"
issue: 385
month: "07"
year: 2009
magazine_pages: "9–11, 29"
pages: "9–11, 29"
lang: vi
permalink: /thtt/385/06-dinh-li-sin-cosin-va-nhung-ung-dung/
---

Định lí sin và định lí côsin là những viên ngọc quí trong hình học sơ cấp. Trên tạp chí THTT số 251, tháng 5 năm 1998, đã giới thiệu hai định lí trên cùng mối quan hệ khá đẹp với các định lí hình học khác. Trong bài viết này, chúng tôi xin tiếp tục gửi đến bạn đọc một vài ý tưởng của việc sử dụng các định lí này trong việc giải các bài toán sơ cấp.

Trước hết xin nêu lại nội dung hai định lí.

*Cho tam giác $ABC$ với $BC = a$, $CA = b$, $AB = c$; gọi $R$ là bán kính đường tròn ngoại tiếp tam giác.*

**ĐỊNH LÍ CÔSIN.** *Với mọi tam giác $ABC$, ta có $a^2 = b^2 + c^2 - 2bc\cos A$.*

**ĐỊNH LÍ SIN.** *Trong mọi tam giác $ABC$, ta có*

$$\frac{a}{\sin A} = \frac{b}{\sin B} = \frac{c}{\sin C} = 2R.$$

Phần tiếp theo chúng tôi xin giới thiệu một số bài toán minh họa. Ý tưởng chính cho các lời giải là sự kết hợp khéo léo việc sử dụng các định lí sin, định lí côsin với các công thức lượng giác cơ bản và phương trình đại số, ...

**✪ Bài toán 1.** *Cho tam giác $ABC$ vuông tại $B$. Kéo dài $AC$ về phía $C$ một đoạn $CD = AB = 1$. Giả sử $\widehat{CBD} = 30^\circ$. Tính độ dài đoạn thẳng $AC$.*

**Lời giải.** *(Bạn đọc tự vẽ hình).* Đặt $AC = x$. Từ định lí côsin cho tam giác $ABD$, ta có

$$BD^2 = AB^2 + AD^2 - 2\cdot AB\cdot AD\cdot \cos A = 1 + (1+x)^2 - 2(1+x)\cdot \frac{1}{x}.$$

Áp dụng định lí sin cho tam giác $BCD$, ta có

$$\frac{BD}{\sin\widehat{BCD}} = \frac{CD}{\sin\widehat{CBD}} \Rightarrow BD = \frac{2}{x}.$$

Từ đó ta được

$$1 + (1+x)^2 - 2(1+x)\cdot\frac{1}{x} = \frac{4}{x^2} \Leftrightarrow x^4 + 2x^3 - 2x - 4 = 0 \Leftrightarrow (x^3 - 2)(x + 2) = 0.$$

Vậy $AC = x = \sqrt[3]{2}$. $\square$

**✪ Bài toán 2.** *Cho các số dương $x, y, z, a, b, c$ thỏa mãn điều kiện $x^2 + xy + y^2 = a^2$, $y^2 + yz + z^2 = b^2$, $z^2 + zx + x^2 = c^2$. Đặt $p = \dfrac{a+b+c}{2}$, chứng minh rằng:*

a) $xy + yz + zx = 4\sqrt{\dfrac{p(p-a)(p-b)(p-c)}{3}}$;

b) $\sqrt{a^2 - 2xy} + \sqrt{c^2 - 2xz} \ge b$. *Đẳng thức xảy ra khi nào?*

**Lời giải.** a) Dựng các đoạn thẳng $OA, OB, OC$ lần lượt có độ dài là $z, x, y$, đôi một hợp với nhau một góc là $120^\circ$ (Hình 1).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/385/figures/06-hinh-1.svg' | relative_url }}" alt="Hình 1 — Điểm O trong tam giác ABC với các góc 120 độ">
  <figcaption>Hình 1</figcaption>
</figure>

Từ định lí côsin cho tam giác $BOC$ có

$$BC^2 = OB^2 + OC^2 - 2\cdot OB\cdot OC\cdot \cos\widehat{BOC} = x^2 + y^2 + xy = a^2.$$

Do đó $BC = a$. Tương tự có $CA = b$, $AB = c$. Vì $S_{ABC} = S_{BOC} + S_{AOB} + S_{COA}$ nên

$$\sqrt{p(p-a)(p-b)(p-c)} = \frac{1}{2}(xy + yz + zx)\sin 120^\circ.$$

Từ đó suy ra hệ thức cần chứng minh.

b) BĐT cần chứng minh được viết lại dưới dạng

$$\sqrt{x^2 + y^2 - xy} + \sqrt{x^2 + z^2 - xz} \ge \sqrt{y^2 + z^2 + yz}.$$

Dựng các đoạn thẳng $IA, IC, IB$ lần lượt có độ dài là $z, x, y$ sao cho $\widehat{AIC} = 60^\circ$, $\widehat{CIB} = 60^\circ$, $\widehat{AIB} = 120^\circ$ (Hình 2).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/385/figures/06-hinh-2.svg' | relative_url }}" alt="Hình 2 — Dựng các đoạn IA, IC, IB tạo các góc 60 độ và 120 độ">
  <figcaption>Hình 2</figcaption>
</figure>

Ta có $BC^2 = IB^2 + IC^2 - 2\cdot IB\cdot IC\cdot \cos\widehat{BIC} = x^2 + y^2 - xy$ hay $BC = \sqrt{x^2 + y^2 - xy}$. Tương tự $AC = \sqrt{x^2 + z^2 - xz}$, $AB = \sqrt{y^2 + z^2 + yz}$.

Vì $AC + CB \ge AB$ nên $\sqrt{x^2 + y^2 - xy} + \sqrt{x^2 + z^2 - xz} \ge \sqrt{y^2 + z^2 + yz}$.

Đẳng thức xảy ra khi và chỉ khi điểm $C$ thuộc đoạn $AB$ hay $S_{IAB} = S_{IAC} + S_{ICB} \Leftrightarrow yz = yx + xz \Leftrightarrow \dfrac{1}{x} = \dfrac{1}{y} + \dfrac{1}{z}$. $\square$

**✪ Bài toán 3.** *Cho tám đường tròn có bán kính bằng nhau, chúng tiếp xúc ngoài với nhau từng đôi một và cùng tiếp xúc ngoài với đường tròn bán kính $1$. Hãy xác định bán kính của tám đường tròn.*

**Lời giải.** (Hình 3) Gọi $O$ là tâm của đường tròn bán kính $1$ và $O_i$ là tâm của đường tròn nhỏ thứ $i$ ($i = 1, 2, \dots, 8$). Kí hiệu $r$ là bán kính của các đường tròn nhỏ.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/385/figures/06-hinh-3.svg' | relative_url }}" alt="Hình 3 — Tám đường tròn bằng nhau tiếp xúc ngoài với đường tròn đơn vị">
  <figcaption>Hình 3</figcaption>
</figure>

Ta có $\widehat{O_1OO_2} = \widehat{O_2OO_3} = \dots = \widehat{O_8OO_1} = \dfrac{360^\circ}{8} = 45^\circ$.

Áp dụng định lí côsin cho tam giác $OO_1O_2$, ta được

$$O_1O_2^2 = OO_1^2 + OO_2^2 - 2\cdot OO_1\cdot OO_2\cdot \cos\widehat{O_1OO_2} \text{ hay } 4r^2 = (2 - \sqrt{2})(1 + r)^2$$

$$\Leftrightarrow 2r = \sqrt{2 - \sqrt{2}}(1 + r) \Leftrightarrow r = \frac{\sqrt{2 - \sqrt{2}}}{2 - \sqrt{2 - \sqrt{2}}}. \qquad \square$$

**✪ Bài toán 4.** *Tam giác $ABC$ có $\widehat{ABC} = 2\widehat{ACB}$ và $\widehat{BAC} > \dfrac{\pi}{2}$. Đường thẳng vuông góc với đường thẳng $AC$ tại $C$ cắt đường thẳng $AB$ tại $D$. Chứng minh rằng $\dfrac{1}{AB} - \dfrac{1}{BD} = \dfrac{2}{BC}$.*

**Lời giải.** (Hình 4) Đặt $\widehat{ACB} = x$. Khi đó $\widehat{ABC} = 2x$, $\widehat{DAC} = 3x$, $\widehat{BAC} = \pi - 3x$, $\widehat{BCD} = \dfrac{\pi}{2} + x$, $\widehat{BDC} = \dfrac{\pi}{2} - 3x$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/385/figures/06-hinh-4.svg' | relative_url }}" alt="Hình 4 — Tam giác ABC với B = 2C và CD vuông góc AC">
  <figcaption>Hình 4</figcaption>
</figure>

Áp dụng định lí sin cho các tam giác $ABC, BCD$:

$$\frac{BC}{AB} - \frac{BC}{BD} = \frac{\sin\widehat{BAC}}{\sin\widehat{ACB}} - \frac{\sin\widehat{BDC}}{\sin\widehat{BCD}} = \frac{\sin(\pi - 3x)}{\sin x} - \frac{\sin\left(\frac{\pi}{2} - 3x\right)}{\sin\left(\frac{\pi}{2} + x\right)} = \frac{\sin 3x}{\sin x} - \frac{\cos 3x}{\cos x}$$

$$= \frac{\sin 3x\cos x - \cos 3x\sin x}{\sin x\cos x} = \frac{\sin(3x - x)}{\sin x\cos x} = 2. \qquad \square$$

**✪ Bài toán 5.** *Hai tam giác $ABC$ và $A'B'C'$ có $AB = A'B'$, $AC = A'C'$, $\widehat{BAC} = 60^\circ$, $\widehat{B'A'C'} = 120^\circ$. Biết rằng $\dfrac{B'C'}{BC} = \sqrt{n}$, trong đó $n$ là số nguyên dương lớn hơn $1$. Hãy tính tỉ số $\dfrac{AB}{AC}$.*

**Lời giải.** Áp dụng định lí côsin cho tam giác $ABC$, ta có

$$BC^2 = AB^2 + AC^2 - 2\cdot AB\cdot AC\cdot \cos A = AB^2 + AC^2 - AB\cdot AC.$$

Áp dụng định lí côsin cho tam giác $A'B'C'$, ta có

$$B'C'^2 = A'B'^2 + A'C'^2 - 2\cdot A'B'\cdot A'C'\cdot \cos A' = AB^2 + AC^2 + AB\cdot AC.$$

Đặt $x = \dfrac{AB}{AC}$, từ điều kiện $\dfrac{B'C'}{BC} = \sqrt{n}$, ta có

$$\frac{x^2 + 1 + x}{x^2 + 1 - x} = n \Leftrightarrow (n - 1)x^2 - (n + 1)x + n - 1 = 0.$$

Phương trình trên có nghiệm khi và chỉ khi

$$(n + 1)^2 - 4(n - 1)^2 \ge 0 \Leftrightarrow -3n^2 + 10n - 3 \ge 0 \Leftrightarrow \frac{1}{3} \le n \le 3.$$

Vì $n > 1$ nên $n = 2$ hoặc $n = 3$.
- Khi $n = 3$, ta có $x = 1$ hay $\dfrac{AB}{AC} = 1$.
- Khi $n = 2$, có $x = \dfrac{3 \pm \sqrt{5}}{2}$ hay $\dfrac{AB}{AC} = \dfrac{3 \pm \sqrt{5}}{2}$. $\square$

**✪ Bài toán 6.** *Cho hình chữ nhật $ABCD$ sao cho $AB = 3AD$. Trong hình chữ nhật, lấy điểm $M$ sao cho $AM = \sqrt{2}$, $DM = 2$, $BM = 4\sqrt{2}$. Tính diện tích hình chữ nhật $ABCD$.*

**Lời giải.** (Hình 5) Đặt $\widehat{BAM} = \alpha$, $AD = x$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/385/figures/06-hinh-5.svg' | relative_url }}" alt="Hình 5 — Điểm M trong hình chữ nhật ABCD với AB = 3AD">
  <figcaption>Hình 5</figcaption>
</figure>

Áp dụng định lí côsin cho tam giác $ABM$, ta có

$$BM^2 = AB^2 + AM^2 - 2\cdot AB\cdot AM\cdot \cos\alpha \text{ hay } 32 = 9x^2 + 2 - 6\sqrt{2}\,x\cos\alpha \Leftrightarrow \cos\alpha = \frac{3x^2 - 10}{2\sqrt{2}\,x}.$$

Áp dụng định lí côsin cho tam giác $AMD$, ta có

$$MD^2 = AD^2 + AM^2 - 2\cdot AD\cdot AM\cdot \cos\left(\frac{\pi}{2} - \alpha\right) = AD^2 + AM^2 - 2\cdot AD\cdot AM\cdot \sin\alpha$$

hay $4 = x^2 + 2 - 2\sqrt{2}\,x\sin\alpha \Leftrightarrow \sin\alpha = \dfrac{x^2 - 2}{2\sqrt{2}\,x}$.

Do $\sin^2\alpha + \cos^2\alpha = 1$ nên

$$\left(\frac{x^2 - 2}{2\sqrt{2}\,x}\right)^2 + \left(\frac{3x^2 - 10}{2\sqrt{2}\,x}\right)^2 = 1 \Leftrightarrow 5x^4 - 36x^2 + 52 = 0 \Leftrightarrow x = \sqrt{2};\; x = \frac{\sqrt{130}}{5}.$$

Với $x = \sqrt{2}$ thì $\sin\alpha = 0$ hay $M$ thuộc đoạn $AB$ (mâu thuẫn). Do đó $x = \dfrac{\sqrt{130}}{5}$ và $S_{ABCD} = 3x^2 = \dfrac{78}{5}$ (đvdt). $\square$

**✪ Bài toán 7.** *Cho tam giác $ABC$ cân tại $A$, $\widehat{A} = 100^\circ$. Giả sử $P$ là một điểm trong tam giác sao cho $\widehat{PBC} = 20^\circ$, $\widehat{PCB} = 30^\circ$. Chứng minh rằng $BP = BA$.*

**Lời giải.** Không mất tính tổng quát, ta có thể giả sử $AB = AC = 1$. Ta chỉ cần chứng minh $BP = 1$. Thật vậy, trong tam giác $ABC$ có

$$BC^2 = AB^2 + AC^2 - 2\cdot AB\cdot AC\cdot \cos A = 2 - 2\cos 100^\circ = 4\sin^2 50^\circ \text{ hay } BC = 2\sin 50^\circ.$$

Từ định lí sin cho tam giác $BPC$, ta có $\dfrac{BP}{\sin\widehat{BCP}} = \dfrac{BC}{\sin\widehat{BPC}}$. Suy ra $BP = 1$. $\square$

**✪ Bài toán 8.** *Cho tam giác $ABC$ cân tại $A$ và $\widehat{A} = 100^\circ$. Giả sử $P$ là một điểm thuộc phần kéo dài của đoạn thẳng $AB$ về phía $B$ sao cho $AP = BC$. Hãy tính số đo $\widehat{APC}$.*

**Lời giải.** (Hình 6) Không mất tính tổng quát, giả sử $AB = AC = 1$. Vì $BC^2 = AB^2 + AC^2 - 2\cdot AB\cdot AC\cdot \cos A = 2 - 2\cos 100^\circ = 4\sin^2 50^\circ$, suy ra $AP = BC = 2x$, trong đó $x = \sin 50^\circ$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/385/figures/06-hinh-6.svg' | relative_url }}" alt="Hình 6 — Tam giác ABC cân tại A (100 độ) và điểm P trên tia đối BA">
  <figcaption>Hình 6</figcaption>
</figure>

Từ định lí côsin cho tam giác $ACP$, ta có

$$CP^2 = AC^2 + AP^2 - 2\cdot AC\cdot AP\cdot \cos 100^\circ = 1 + 4x^2 - 4x(1 - 2x^2) = 8x^3 + 4x^2 - 4x + 1.$$

Tiếp tục áp dụng định lí côsin cho tam giác $ACP$, ta có

$$\cos\widehat{APC} = \frac{PA^2 + PC^2 - AC^2}{2\cdot PA\cdot PC} = \frac{2x^2 + 2x - 1}{\sqrt{8x^3 + 4x^2 - 4x + 1}}.$$

Vì $3\sin 50^\circ - 4\sin^3 50^\circ = \sin 150^\circ = \dfrac{1}{2}$, nên $x$ là nghiệm thực dương của phương trình $8x^3 - 6x + 1 = 0$. Do đó *(tiếp trang 29)*:

$$\cos\widehat{APC} = \sqrt{\frac{(2x^2 + 2x - 1)^2}{8x^3 + 4x^2 - 4x + 1}} = \sqrt{\frac{4x^4 + 8x^3 - 4x + 1}{8x^3 + 4x^2 - 4x + 1}}$$

$$= \sqrt{\frac{\left(\frac{1}{2}x + 1\right)(8x^3 - 6x + 1) + 3x^2 + \frac{3}{2}x}{(8x^3 - 6x + 1) + (4x^2 + 2x)}} = \sqrt{\frac{3x^2 + \frac{3}{2}x}{4x^2 + 2x}} = \frac{\sqrt{3}}{2}.$$

Vậy $\widehat{APC} = 30^\circ$. $\square$

## Bài tập

1. Cho tam giác $ABC$ có đoạn thẳng nối trung điểm của $AB$ và $BC$ bằng $3$, cạnh $AB = 7$ và $\widehat{C} = 60^\circ$. Hãy tính độ dài cạnh $BC$.
2. Ba cạnh của một tam giác có độ dài lần lượt là $x^2 + x + 1$, $2x + 1$ và $x^2 - 1$. Hãy xác định $x$ để tam giác tồn tại, và trong trường hợp đó, chứng minh rằng có một góc của tam giác bằng $120^\circ$.
3. Cho chín đường tròn nhỏ đều có bán kính bằng $\dfrac{1}{2}$, chúng cùng tiếp xúc với đường tròn bán kính $1$ và tiếp xúc với nhau từng đôi một, nhưng đường tròn đầu tiên và đường tròn cuối cùng không tiếp xúc nhau. Hãy xác định khoảng cách giữa hai tâm của hai đường tròn không tiếp xúc này.
4. Cho đường tròn tâm $O$ và $A, B$ là các điểm nằm trên đường tròn sao cho $\widehat{AOB} = 45^\circ$. Một hình vuông $MNPQ$ nội tiếp trong hình quạt $AOB$ sao cho hai đỉnh $M, N$ theo thứ tự nằm trên $OA, OB$, hai đỉnh $P, Q$ còn lại nằm trên cung $\widehat{AB}$. Biết rằng diện tích của hình vuông $MNPQ$ là $\dfrac{a + b\sqrt{c}}{d}$, trong đó $a, b, c, d$ đều là các số nguyên. Hãy xác định $a, b, c, d$.
5. *[IMO 1975]* Cho tam giác $ABC$. Về phía ngoài tam giác dựng các tam giác $BCP$, $CAQ$, $ABR$ sao cho $\widehat{PBC} = \widehat{CAQ} = 45^\circ$, $\widehat{BCP} = \widehat{QCA} = 30^\circ$, $\widehat{ABR} = \widehat{BAR} = 15^\circ$. Chứng minh rằng $QR \perp RP$ và $QR = RP$.
6. Cho $ABCD$ là hình thang với $AB \parallel CD$, $AD = CD$ và $AC = BC$. Gọi $E$ là giao điểm của $AC$ và $BD$. Kí hiệu $x, y, z$ lần lượt là số đo của các góc $\widehat{ABC}, \widehat{BDC}, \widehat{AED}$. Chứng minh rằng $y \le 30^\circ$, $\tan y = \dfrac{2\tan x}{3 + \tan^2 x}$, $\tan z = \dfrac{2\sin x + \sin 3x}{2\cos x + \cos 3x}$.
7. Tứ giác lồi nội tiếp $ABCD$ ngoại tiếp đường tròn tâm $I$. Gọi $P$ là giao điểm của $AC$ và $BD$. Chứng minh rằng $\dfrac{AP}{CP} = \dfrac{AI^2}{CI^2}$.
