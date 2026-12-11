---
layout: thtt_article
title: "Cùng lượng giác hành hương về cội nguồn \"Thánh địa Hình học phẳng Euclide\""
slug: "01-cung-luong-giac-hanh-huong-ve-coi-nguon-thanh-dia-hinh-hoc-phang-euclide"
section: "Dành cho Trung học cơ sở"
author: "Lê Quốc Hán (GV ĐH Vinh, Nghệ An)"
issue: 373
month: "07"
year: 2008
magazine_pages: "1–3"
pages: "1–3"
lang: vi
permalink: /thtt/373/01-cung-luong-giac-hanh-huong-ve-coi-nguon-thanh-dia-hinh-hoc-phang-euclide/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/373/photos/banner-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho Trung học cơ sở">
</figure>

Lượng giác có nguồn gốc từ Hình học, điều này ai cũng biết. Nhưng càng học lên, đặc biệt là khi thiết lập được các công thức liên hệ giữa các hàm số lượng giác, người học cảm thấy Lượng giác như một bộ phận của Đại số (và Giải tích). Các dạng toán cơ bản của Lượng giác hoàn toàn mất đi hình ảnh đặc trưng của Hình học phẳng, vốn là cội nguồn của chúng. Hơn nữa, chúng ta dường như chỉ thấy vai trò quan trọng của việc sử dụng công cụ lượng giác để giải các bài toán hình học, mà ít thấy vai trò của hình học trong việc giải các bài toán lượng giác. Dưới đây, chúng ta với hành trang là các bài toán lượng giác sẽ trở về "Thánh địa Hình học phẳng Euclide". Một cuộc trở về nguồn khá thú vị, vì các bạn sẽ thấy một loạt bài toán lượng giác không đơn giản được giải bằng công cụ chính là các kiến thức hình học phẳng với một kiến thức lượng giác duy nhất: *Định nghĩa hàm số lượng giác của các góc nhọn.*

## 1. Tính giá trị hàm số lượng giác của một số góc gần đặc biệt

Khi mới tiếp xúc với môn Lượng giác, các bạn đã biết cách tính hàm số lượng giác của các góc nhọn đặc biệt như $30^\circ, 45^\circ, 60^\circ, \dots$ Với những góc có mối liên quan với các góc đó (chẳng hạn: $15^\circ = 45^\circ - 30^\circ$; $18^\circ = 90^\circ : 5$; ...), ta tạm gọi là góc *gần đặc biệt*.

### Bài toán 1

*a) Tính $\sin 18^\circ$.*

*b) Chứng minh đẳng thức $\cos 36^\circ \cdot \cos 72^\circ = \dfrac{1}{4}$.*

**Lời giải.**

a) *Nhận xét.* $18^\circ = \dfrac{36^\circ}{2}$ và $36^\circ = \dfrac{180^\circ}{5}$.

Dựng tam giác $ABC$ có $AB = AC = b$ và $\widehat{BAC} = 36^\circ$. Khi đó $\widehat{ABC} = \widehat{ACB} = 72^\circ$. Dựng đường phân giác $BM$ của tam giác $ABC$. Khi đó $\triangle BCM$ cân tại $B$ (do $\widehat{BMC} = \widehat{ABM} + \widehat{BAM} = 36^\circ + 36^\circ = 72^\circ = \widehat{BCA}$), từ đó $BM = BC = a$ (h. 1).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/373/figures/fig-01-hinh-1.svg' | relative_url }}" alt="Hình 1 — Tam giác cân ABC góc A = 36 độ và phân giác BM">
  <figcaption>Hình 1</figcaption>
</figure>

Hơn nữa $\triangle ABM$ cân tại $M$, vì có $\widehat{ABM} = \widehat{BAM} = 36^\circ$ nên $AM = BM = a$.

Vì $BM$ là phân giác trong của $\triangle ABC$ nên

$$\frac{AM}{MC} = \frac{BA}{BC} \quad \text{hay} \quad \frac{a}{b - a} = \frac{b}{a},$$

suy ra $a^2 + ab - b^2 = 0$, từ đó $\dfrac{a}{b} = \dfrac{\sqrt{5} - 1}{2}$.

Kẻ $AH \perp BC$, khi đó $BH = HC = \dfrac{a}{2}$ và $\widehat{BAH} = \widehat{HAC} = 18^\circ$ nên

$$\sin 18^\circ = \frac{BH}{AB} = \frac{a}{2b} = \frac{\sqrt{5} - 1}{4}.$$

b) Kẻ $MK \perp AB$, khi đó $AK = KB = \dfrac{b}{2}$ nên

$$\cos 36^\circ = \cos \widehat{KAM} = \frac{AK}{AM} = \frac{b}{2a}.$$

*(Lưu ý: Trên bản in gốc viết nhầm $\dfrac{MK}{AM} = \dfrac{b}{2a}$, đúng phải là $\dfrac{AK}{AM} = \dfrac{b}{2a}$.)*

Mặt khác $\cos 72^\circ = \dfrac{BH}{AB} = \dfrac{a}{2b}$ nên

$$\cos 36^\circ \cdot \cos 72^\circ = \frac{b}{2a} \cdot \frac{a}{2b} = \frac{1}{4}. \quad \square$$

Chú ý rằng nếu chỉ sử dụng kiến thức lượng giác thì lời giải của bài toán trên cũng không đơn giản chút nào.

### Bài toán 2

*Tính $\tan 15^\circ$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/373/figures/fig-01-hinh-2.svg' | relative_url }}" alt="Hình 2 — Hình vuông ABCD với điểm M sao cho góc MBC = MCB = 15 độ">
  <figcaption>Hình 2</figcaption>
</figure>

**Lời giải.** Ta sử dụng bài toán quen thuộc sau đây: *"Trong hình vuông $ABCD$ cạnh bằng $a$ lấy điểm $M$ sao cho $\widehat{MBC} = \widehat{MCB} = 15^\circ$. Khi đó tam giác $ADM$ là tam giác đều."*

Gọi $K$ và $H$ thứ tự là trung điểm $AD$ và $BC$ (h. 2). Khi đó $HK$ đi qua $M$, $HK = AB = a$ và $MH \perp BC$ nên

$$\tan 15^\circ = \tan \widehat{MBH} = \frac{MH}{BH}. \tag{1}$$

Vì $\triangle AMD$ là tam giác đều cạnh $a$ và $MK$ là đường cao nên $MK = \dfrac{a\sqrt{3}}{2}$. Do đó

$$MH = KH - MK = a - \frac{a\sqrt{3}}{2} = \frac{a(2 - \sqrt{3})}{2}.$$

Ta lại có $BH = HC = \dfrac{a}{2}$ nên thay vào $(1)$ ta có

$$\tan 15^\circ = 2 - \sqrt{3}. \quad \square$$

## 2. Chứng minh bất đẳng thức và đẳng thức lượng giác

### Bài toán 3

*Cho $x$ và $y$ là hai góc nhọn thoả mãn điều kiện $x + y = 30^\circ$. Chứng minh bất đẳng thức*

$$\cot x + \cot y \ge 2(2 + \sqrt{3}).$$

**Lời giải.** Dựng tam giác $ABC$ có $\widehat{CAB} = x$, $\widehat{CBA} = y$ và $AB = a$ tuỳ ý.

Gọi $M$ là điểm chính giữa của cung $\overparen{ACB}$. Khi đó $\widehat{ACB} = 150^\circ$ (vì $x + y = 30^\circ$) và $\widehat{AMB} = \widehat{ACB} = 150^\circ$, suy ra $\widehat{MAB} = \widehat{MBA} = 15^\circ$ (h. 3).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/373/figures/fig-01-hinh-3.svg' | relative_url }}" alt="Hình 3 — Đường tròn ngoại tiếp tam giác ABC và điểm chính giữa M của cung ACB">
  <figcaption>Hình 3</figcaption>
</figure>

Gọi $H$ và $K$ thứ tự là chân các đường vuông góc hạ từ $C$ và $M$ xuống $AB$. Khi đó

$$CH \le MK = AK \cdot \tan 15^\circ = \frac{a}{2}(2 - \sqrt{3}) \quad \text{(xem kết quả bài toán 2)}.$$

Lại có $AH = CH \cdot \cot x$, $HB = CH \cdot \cot y$ nên

$$AH + HB = CH \cdot (\cot x + \cot y) \le MK(\cot x + \cot y)$$

$$\Rightarrow a \le \frac{a(2 - \sqrt{3})}{2}(\cot x + \cot y).$$

Suy ra

$$\cot x + \cot y \ge 2(2 + \sqrt{3}).$$

Đẳng thức xảy ra khi và chỉ khi $x = y = 15^\circ$. $\square$

**Chú ý.**
1. Từ bài toán 3 có thể suy ra kết quả như sau: Nếu $x$ và $y$ là hai góc nhọn thay đổi nhưng luôn thoả mãn điều kiện $x + y = 30^\circ$ thì giá trị nhỏ nhất của biểu thức $\cot x + \cot y$ bằng $2(2 + \sqrt{3})$ khi $x = y = 15^\circ$.
2. *Tổng quát.* Nếu $x, y$ là hai góc nhọn thay đổi nhưng luôn luôn thoả mãn điều kiện $x + y = \alpha$, trong đó $\alpha$ là góc nhọn cho trước thì $\cot x + \cot y$ đạt giá trị nhỏ nhất là $2\cot\dfrac{\alpha}{2}$ khi $x = y = \dfrac{\alpha}{2}$.

## 3. Chứng minh một số hệ thức trong tam giác

Trước hết, ta đưa vào một khái niệm mới so với sách giáo khoa toán THCS hiện hành.

*Cho tam giác $ABC$. Đường tròn tiếp xúc với một cạnh của tam giác và hai cạnh kia kéo dài được gọi là đường tròn bàng tiếp của tam giác.* Như vậy, một tam giác $ABC$ có ba đường tròn bàng tiếp ứng với ba góc $A, B, C$ của tam giác đó. Xét đường tròn bàng tiếp góc $A$. Tâm $I_a$ của đường tròn này là giao điểm của đường phân giác trong của góc $BAC$ và hai đường phân giác ngoài của các góc $ABC$ và $ACB$ của tam giác $ABC$. Gọi $H, E, F$ theo thứ tự là chân đường vuông góc hạ từ $I_a$ xuống $BC, AB, AC$. Khi đó $I_a H = I_a E = I_a F = r_a$ là bán kính đường tròn bàng tiếp góc $A$ (h. 4).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/373/figures/fig-01-hinh-4.svg' | relative_url }}" alt="Hình 4 — Đường tròn bàng tiếp góc A của tam giác ABC">
  <figcaption>Hình 4</figcaption>
</figure>

Đặt $AB = c, CA = b, BC = a$ và $2p = a + b + c$. Ta có

$$AE + AF = AB + BE + AC + CF = BC + AC + AB = a + b + c.$$

Do đó $AE = AF = p$.

Trong tam giác vuông $AEI_a$ có $\tan \dfrac{A}{2} = \dfrac{I_a E}{AE} = \dfrac{r_a}{p}$ nên $r_a = p \tan \dfrac{A}{2}$.

Tương tự có $r_b = p \tan \dfrac{B}{2}$, $r_c = p \tan \dfrac{C}{2}$.

Gọi $S$ là diện tích tam giác $ABC$. Theo công thức Heron có $S = \sqrt{p(p - a)(p - b)(p - c)}$.

Mặt khác $S = S_{\triangle AI_a E} + S_{\triangle AI_a F} - S_{\triangle BI_a C}$ nên

$$2S = b \cdot r_a + c \cdot r_a - a \cdot r_a = (b + c - a) r_a = (a + b + c - 2a) r_a = (2p - 2a) r_a.$$

Vậy $S = (p - a) r_a$, hay $r_a = \dfrac{S}{p - a}$.

Tương tự có $r_b = \dfrac{S}{p - b}$, $r_c = \dfrac{S}{p - c}$, từ đó

$$r_a r_b = \frac{S^2}{(p - a)(p - b)} = p(p - c).$$

Tương tự $r_b r_c = p(p - a)$; $r_c r_a = p(p - b)$. Do đó

$$r_a r_b + r_b r_c + r_c r_a = p\bigl((p - a) + (p - b) + (p - c)\bigr) = p\bigl(3p - (a + b + c)\bigr) = p^2. \tag{1}$$

Lại có

$$r_a r_b + r_b r_c + r_c r_a = p\tan\frac{A}{2} \cdot p\tan\frac{B}{2} + p\tan\frac{B}{2} \cdot p\tan\frac{C}{2} + p\tan\frac{C}{2} \cdot p\tan\frac{A}{2}$$

$$= p^2\left(\tan\frac{A}{2}\tan\frac{B}{2} + \tan\frac{B}{2}\tan\frac{C}{2} + \tan\frac{C}{2}\tan\frac{A}{2}\right). \tag{2}$$

Từ $(1)$ và $(2)$ ta đã giải được bài toán sau.

### Bài toán 4

*Chứng minh rằng trong tam giác $ABC$ ta có hệ thức*

$$\tan\frac{A}{2}\cdot\tan\frac{B}{2} + \tan\frac{B}{2}\cdot\tan\frac{C}{2} + \tan\frac{C}{2}\cdot\tan\frac{A}{2} = 1.$$

## Bài tập rèn luyện

1. a) Tính $\sin 15^\circ$ và $\cos 15^\circ$.
   b) Chứng minh rằng $\tan 36^\circ \cdot \tan 72^\circ = \sqrt{5}$.
2. Cho $\alpha$ và $\beta$ là hai góc nhọn thoả mãn điều kiện $\alpha + \beta = 45^\circ$.
   a) Chứng minh hệ thức $\tan\alpha + \tan\beta + \tan\alpha\cdot\tan\beta = 1$.
   b) Chứng minh bất đẳng thức $\tan\alpha + \tan\beta \ge \sqrt{2} - 1$.
3. Chứng minh rằng trong tam giác $ABC$ ta có các hệ thức:
   a) $\cot\dfrac{A}{2} + \cot\dfrac{B}{2} + \cot\dfrac{C}{2} = \cot\dfrac{A}{2}\cdot\cot\dfrac{B}{2}\cdot\cot\dfrac{C}{2}$.
   b) $\cos^2 A + \cos^2 B + \cos^2 C + 2\cos A\cos B\cos C = 1$.
