---
layout: thtt_article
title: "Giải bài kì trước (Các bài của số 410)"
slug: "11-giai-bai-ky-truoc-410"
section: "Giải bài kì trước"
author: "Ban Biên tập Toán học và Tuổi trẻ"
issue: 414
month: "12"
year: 2011
magazine_pages: "18–26"
pages: "18–26"
lang: vi
permalink: /thtt/414/11-giai-bai-ky-truoc-410/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/414/photos/header-giai-bai-ky-truoc.webp' | relative_url }}" alt="Giải bài kì trước">
</figure>

## Bài T1/410

**Đề bài.** Tìm các cặp số nguyên dương $x, y$ nguyên tố cùng nhau sao cho

$$\frac{x + y}{x^2 + y^2} = \frac{7}{25}.$$

**Lời giải.** Vì $(7, 25) = 1$ nên đặt $x + y = 7k$ thì $x^2 + y^2 = 25k$, với $k$ là số nguyên dương.

Ta có

$$(x + y)^2 + (x - y)^2 = 2(x^2 + y^2) \tag{1}$$

Suy ra $(x + y)^2 \le 2(x^2 + y^2)$ hay $49k^2 \le 50k \Leftrightarrow 49k \le 50$.

Do đó chỉ có thể là $k = 1$, nên $x + y = 7$ và $x^2 + y^2 = 25$. Thay vào $(1)$ được $(x - y)^2 = 1$.

- Với $x - y = 1$ và $x + y = 7$ thì $x = 4, y = 3$.
- Với $x - y = -1$ và $x + y = 7$ thì $x = 3, y = 4$.

Bài toán có hai nghiệm như trên. $\square$

**Nhận xét.** 1) Trong cách giải trên không cần đến giả thiết hai số $x$ và $y$ nguyên tố cùng nhau. 2) Nhiều bạn ở Vĩnh Phúc, Nghệ An, Quảng Ngãi đã có lời giải đúng và gọn. — *Việt Hải*

## Bài T2/410

**Đề bài.** Cho tam giác đều $ABC$, các đường cao $AH, BK$ cắt nhau tại điểm $G$. Tia phân giác góc $BKH$ cắt các đoạn thẳng $CG, AH, BC$ lần lượt tại các điểm $M, N, P$. Chứng minh rằng $KM = NP$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/414/figures/11-bai-t2-410.svg' | relative_url }}" alt="Hình vẽ lời giải Bài T2/410">
  <figcaption>Hình vẽ lời giải Bài T2/410</figcaption>
</figure>

**Lời giải.** Ta thấy $CG$ là tia phân giác của góc $C$, suy ra $\widehat{ACG} = 30^\circ$. Vì $K, H$ là trung điểm của $AC, BC$ nên $KH \parallel AB$ và tam giác $CHK$ đều.

Suy ra $\widehat{HKB} = 90^\circ - 60^\circ = 30^\circ$. Do $KP$ là phân giác của $\widehat{HKB}$ nên $\widehat{BKP} = 15^\circ$, từ đó $\widehat{CKP} = 75^\circ$.

Ta có $\widehat{MCK} = 30^\circ$, $\widehat{MKC} = 75^\circ \Rightarrow \widehat{KMC} = 75^\circ$, nên tam giác $CMK$ cân tại $C$, do đó $CK = CM$.

Ta có $AK = CM$ (cùng bằng $CK$); $\widehat{KAN} = \widehat{MCP}$ (cùng bằng $30^\circ$); $\widehat{AKN} = \widehat{CMP}$ (cùng bằng $105^\circ$). Vậy $\triangle AKN = \triangle CMP$ (g.c.g), suy ra $KN = MP$ hay $KM + MN = MN + NP$. Từ đó ta có $KM = NP$ (đpcm). $\square$

**Nhận xét.** Tất cả các bạn tham gia gửi bài đều cho lời giải đúng; nhiều bạn ở Phú Thọ, Vĩnh Phúc, Bình Định, Trà Vinh, Quảng Ngãi có lời giải tốt. — *Nguyễn Xuân Bình*

## Bài T3/410

**Đề bài.** Tìm giá trị nhỏ nhất của biểu thức $S = 2011ca - ab - bc$, trong đó $a, b, c$ là các số thỏa mãn $a^2 + b^2 + c^2 \le 2$.

**Lời giải.** Áp dụng bất đẳng thức $xy \le \dfrac{x^2 + y^2}{2}$ (dấu bằng xảy ra khi $x = y$) và $a^2 + b^2 + c^2 \le 2$, ta có:

**Cách 1.**

$$ab + bc = b(a + c) \le \frac{b^2 + (a + c)^2}{2} = \frac{a^2 + b^2 + c^2 + 2ac}{2} \le 1 + ac.$$

$$|ac| \le \frac{a^2 + c^2}{2} \le \frac{a^2 + b^2 + c^2}{2} \le 1 \Rightarrow ac \ge -1 \Rightarrow 2010ac \ge -2010.$$

Do đó

$$S = 2011ac - (ab + bc) \ge 2011ac - (1 + ac) = 2010ac - 1 \ge -2011.$$

$S = -2011$ khi và chỉ khi

$$\begin{cases} |a| = |c| \\ b = a + c \\ a^2 + b^2 + c^2 = 2 \\ ac = -1 \end{cases} \Leftrightarrow \left[\begin{array}{l} a = 1,\ b = 0,\ c = -1 \\ a = -1,\ b = 0,\ c = 1. \end{array}\right.$$

Vậy giá trị nhỏ nhất của $S$ là $-2011$ khi $(a; b; c) \in \{(1; 0; -1),\ (-1; 0; 1)\}$.

**Cách 2.** Ta có

$$2S = 4022ac - 2ab - 2bc = 2010(a + c)^2 + (a + c - b)^2 - 2010(a^2 + c^2) - (a^2 + b^2 + c^2).$$

Do $(a + c)^2 \ge 0$, $(a + c - b)^2 \ge 0$, $a^2 + c^2 \le a^2 + b^2 + c^2 \le 2$ nên

$$2S \ge -2010 \cdot 2 - 2 = -4022 \Rightarrow S \ge -2011.$$

$S = -2011$ khi và chỉ khi

$$\begin{cases} a + c = 0 \\ a + c - b = 0 \\ a^2 + c^2 = a^2 + b^2 + c^2 = 2 \end{cases} \Leftrightarrow \left[\begin{array}{l} a = 1,\ b = 0,\ c = -1 \\ a = -1,\ b = 0,\ c = 1. \end{array}\right.$$

Từ đó ta cũng có kết luận như trên. $\square$

*(Lưu ý đính chính in ấn trên báo giấy: dòng đầu Cách 2 in nhầm $-2ac$ thay cho $-2bc$ và dấu $\le$ thay cho $\ge$; bài trên đã chuẩn hóa đúng dấu đại số.)*

**Nhận xét.** Hầu hết các bạn tham gia đều giải theo cách trên; nhiều bạn ở Bắc Ninh, Vĩnh Phúc, Đồng Nai, Nghệ An, Quảng Ngãi có lời giải tốt. — *Phạm Thị Bạch Ngọc*

## Bài T4/410

**Đề bài.** Cho tam giác $ABC$ vuông cân ở $A$. Gọi $M, N, O$ lần lượt là trung điểm của $AB, AC, BC$. Đường vuông góc với $CM$ kẻ từ $O$ cắt $MN$ tại $G$. So sánh độ dài hai đoạn thẳng $GM$ và $GN$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/414/figures/11-bai-t4-410.svg' | relative_url }}" alt="Hình vẽ lời giải Bài T4/410">
  <figcaption>Hình vẽ lời giải Bài T4/410</figcaption>
</figure>

**Lời giải.** *(Theo bạn Trương Thị Hoài Thu, 7A, THCS Yên Lạc, Vĩnh Phúc).*

Gọi $P$ là giao điểm của $AC$ và $OG$. Từ giả thiết dễ thấy $AMON$ là hình vuông. Tam giác vuông $ONP$ và tam giác vuông $CAM$ có $\widehat{OPN} = \widehat{CMA}$ (cùng phụ với góc $\widehat{ACM}$) nên đồng dạng với nhau.

Suy ra

$$\frac{NP}{AM} = \frac{ON}{AC} = \frac{ON}{AB} = \frac{1}{2}.$$

Vì $NP \parallel OM$ nên theo định lí Thales ta có

$$\frac{NG}{GM} = \frac{NP}{OM} = \frac{NP}{AM} = \frac{1}{2}.$$

Vậy $GM = 2GN$. $\square$

**Nhận xét.** 1) Bài toán có thể giải bằng nhiều cách như tam giác đồng dạng, định lí Thales, chứng minh $G$ là trọng tâm của tam giác... Một vài bạn chỉ chứng minh $GM > GN$ thì kết quả chưa "triệt để". 2) Ngoài bạn Thu, nhiều bạn ở Vĩnh Phúc, Nghệ An, Quảng Ngãi có lời giải tốt. — *Trần Hữu Nam*

## Bài T5/410

**Đề bài.** Giải phương trình

$$\sqrt{7x^2 + 25x + 19} - \sqrt{x^2 - 2x - 35} = 7\sqrt{x + 2}. \tag{1}$$

**Lời giải.** Điều kiện:

$$\begin{cases} 7x^2 + 25x + 19 \ge 0 \\ x^2 - 2x - 35 \ge 0 \\ x + 2 \ge 0 \end{cases} \Leftrightarrow x \ge 7. \tag{*}$$

Khi đó phương trình $(1)$ tương đương với

$$\sqrt{7x^2 + 25x + 19} = 7\sqrt{x + 2} + \sqrt{x^2 - 2x - 35}$$

$$\Leftrightarrow 7x^2 + 25x + 19 = 49(x + 2) + 14\sqrt{(x + 2)(x^2 - 2x - 35)} + x^2 - 2x - 35$$

$$\Leftrightarrow 3x^2 - 11x - 22 = 7\sqrt{(x + 2)(x + 5)(x - 7)}$$

$$\Leftrightarrow 3(x^2 - 5x - 14) + 4(x + 5) = 7\sqrt{(x + 5)(x^2 - 5x - 14)}. \tag{2}$$

Đặt $a = \sqrt{x^2 - 5x - 14}$, $b = \sqrt{x + 5}$ (chú ý rằng với $x \ge 7$ thì $x^2 - 5x - 14 \ge 0$ và $x + 5 > 0$).

Khi đó phương trình $(2)$ trở thành

$$3a^2 + 4b^2 = 7ab \Leftrightarrow (a - b)(3a - 4b) = 0 \Leftrightarrow \left[\begin{array}{l} a = b \\ 3a = 4b. \end{array}\right.$$

- Với $a = b$ ta có $\sqrt{x^2 - 5x - 14} = \sqrt{x + 5} \Leftrightarrow x^2 - 5x - 14 = x + 5 \Leftrightarrow x^2 - 6x - 19 = 0 \Leftrightarrow \left[\begin{array}{l} x = 3 + 2\sqrt{7} \quad (\text{thỏa mãn } (*)) \\ x = 3 - 2\sqrt{7} \quad (\text{không thỏa mãn } (*)). \end{array}\right.$
- Với $3a = 4b$ ta có $3\sqrt{x^2 - 5x - 14} = 4\sqrt{x + 5} \Leftrightarrow 9(x^2 - 5x - 14) = 16(x + 5) \Leftrightarrow 9x^2 - 61x - 206 = 0 \Leftrightarrow \left[\begin{array}{l} x = \dfrac{61 + \sqrt{11137}}{18} \quad (\text{thỏa mãn } (*)) \\ x = \dfrac{61 - \sqrt{11137}}{18} \quad (\text{không thỏa mãn } (*)). \end{array}\right.$

Vậy phương trình $(1)$ có hai nghiệm là $x = 3 + 2\sqrt{7}$ và $x = \dfrac{61 + \sqrt{11137}}{18}$. $\square$

**Nhận xét.** Nhiều bạn ở Vĩnh Phúc, Bắc Ninh, Hà Nội, Nghệ An, Hà Tĩnh, Quảng Ngãi, Gia Lai, Bà Rịa – Vũng Tàu, Đồng Tháp có lời giải tốt. — *Trần Hữu Nam*

## Bài T6/410

**Đề bài.** Cho tam giác $ABC$. $AM, BN, CP$ là các đường phân giác trong ($M \in BC, N \in CA, P \in AB$) của tam giác đó. Tìm số đo của góc $BAC$ để $PM$ vuông góc với $NM$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/414/figures/11-bai-t6-410.svg' | relative_url }}" alt="Hình vẽ lời giải Bài T6/410">
  <figcaption>Hình vẽ lời giải Bài T6/410</figcaption>
</figure>

**Lời giải.**

**Cách 1.** *(Theo bạn Nguyễn Thị Quỳnh Loan, 10T1, THPT Đô Lương I, Nghệ An).*

Qua $A$ kẻ đường thẳng song song với $BC$ cắt các đường thẳng $MP$ và $MN$ lần lượt tại $K$ và $Q$. Khi đó

$$\frac{AK}{MB} = \frac{PA}{PB} = \frac{AC}{BC} \tag{1}$$

$$\frac{AQ}{MC} = \frac{NA}{NC} = \frac{AB}{BC}. \tag{2}$$

Từ $(1)$ và $(2)$ suy ra $\dfrac{AK}{AQ}\cdot\dfrac{MC}{MB} = \dfrac{AC}{AB}$. Mà $\dfrac{MC}{MB} = \dfrac{AC}{AB}$ nên $AK = AQ$.

Do $PM \perp NM$ nên tam giác $KMQ$ vuông tại $M$. Lại có $AK = AQ$ nên $AK = AQ = AM$. Do đó $\widehat{AMQ} = \widehat{AQM} = \widehat{QMC}$, nghĩa là $MN$ là tia phân giác của $\widehat{AMC}$. Vậy $N$ là tâm đường tròn bàng tiếp tam giác $ABM$ ứng với đỉnh $B$. Gọi $Ax$ là tia đối của tia $AB$ thì $\widehat{BAM} = \widehat{MAC} = \widehat{CAx} = 60^\circ$. Từ đó $\widehat{BAC} = 120^\circ$.

**Cách 2.** *(Theo bạn Dương Quốc Khánh, 11B1, THPT Lê Hồng Phong, Biên Hòa, Đồng Nai).*

Giả sử $MN \perp MP$. Theo định lí sin, ta có

$$\frac{NA}{NM} = \frac{\sin M_2}{\sin\frac{A}{2}};\quad \frac{NM}{NC} = \frac{\sin C}{\sin M_1};\quad \frac{BC}{BA} = \frac{\sin A}{\sin C}.$$

Nhân ba đẳng thức trên theo vế và để ý rằng $\dfrac{NA}{NC} = \dfrac{BA}{BC}$, suy ra $\dfrac{\sin M_2\cdot\sin A}{\sin M_1\cdot\sin\frac{A}{2}} = 1$, hay

$$\frac{\sin^2 M_2}{\sin^2\frac{A}{2}} = \frac{\sin^2 M_1}{\sin^2 A}. \tag{1}$$

Tương tự

$$\frac{\sin^2 M_3}{\sin^2\frac{A}{2}} = \frac{\sin^2 M_4}{\sin^2 A}. \tag{2}$$

Mặt khác $\sin^2 M_2 + \sin^2 M_3 = \sin^2 M_1 + \sin^2 M_4 = 1 \tag{3}$.

Cộng các đẳng thức $(1)$ và $(2)$ theo vế đồng thời kết hợp với $(3)$ ta suy ra $\sin\dfrac{A}{2} = \sin A$. Từ đó có $\widehat{BAC} = 120^\circ$. $\square$

**Nhận xét.** 1) Nhiều bạn sử dụng phương pháp vectơ hoặc tính chất chùm điều hòa cũng đi đến kết quả như trên. 2) Với giả thiết bài T6/410 ta có kết quả $PM \perp NM \Leftrightarrow \widehat{BAC} = 120^\circ$. 3) Ngoài hai bạn Loan và Khánh, đông đảo học sinh các tỉnh thành trên cả nước có lời giải gọn. — *Hồ Quang Vinh*

## Bài T7/410

**Đề bài.** Giải phương trình

$$(\sin x - 2)(\sin^2 x - \sin x + 1) = 3\sqrt[3]{3\sin x - 1} + 1.$$

**Lời giải.** Phương trình đã cho tương đương với

$$\sin^3 x - 3\sin^2 x + 3\sin x - 2 = 3\sqrt[3]{3\sin x - 1} + 1$$

$$\Leftrightarrow (\sin x - 1)^3 = 3\sqrt[3]{3\sin x - 1} + 2. \tag{1}$$

**Cách 1.** Đặt $\sin x - 1 = u$ và $\sqrt[3]{3\sin x - 1} = v$ ta có hệ

$$\begin{cases} u^3 = 3v + 2 \\ v^3 = 3u + 2. \end{cases} \tag{2}$$

Trừ theo vế hai phương trình của hệ trên ta được

$$(u - v)(u^2 + uv + v^2) = 3(v - u) \Leftrightarrow (u - v)(u^2 + uv + v^2 + 3) = 0 \Leftrightarrow u = v$$

(vì $u^2 + uv + v^2 + 3 = \left(u + \dfrac{v}{2}\right)^2 + \dfrac{3v^2}{4} + 3 > 0$).

Thế vào $(2)$ ta được

$$u^3 = 3u + 2 \Leftrightarrow (u + 1)^2(u - 2) = 0 \Leftrightarrow u = -1 \text{ hoặc } u = 2.$$

- Với $u = -1$, ta có $\sin x - 1 = -1 \Leftrightarrow \sin x = 0 \Leftrightarrow x = k\pi,\ k \in \mathbb{Z}$.
- Với $u = 2$, ta có $\sin x - 1 = 2 \Leftrightarrow \sin x = 3$ (vô nghiệm).

**Cách 2.** Biến đổi phương trình $(1)$ tương đương với

$$(\sin x - 1)^3 + 3(\sin x - 1) = (3\sin x - 1) + 3\sqrt[3]{3\sin x - 1} \Leftrightarrow f(\sin x - 1) = f\left(\sqrt[3]{3\sin x - 1}\right) \tag{3}$$

trong đó $f(t) = t^3 + 3t$.

Ta có $f'(t) = 3t^2 + 3 > 0,\ \forall t$ nên $f(t)$ là hàm đồng biến trên $\mathbb{R}$. Do đó

$$(3) \Leftrightarrow \sin x - 1 = \sqrt[3]{3\sin x - 1} \Leftrightarrow \sin^3 x - 3\sin x = 0 \Leftrightarrow \sin x = 0 \quad (\text{vì } \sin^2 x - 3 < 0)$$

$$\Leftrightarrow x = k\pi,\ k \in \mathbb{Z}.$$

Vậy phương trình đã cho có nghiệm $x = k\pi,\ k \in \mathbb{Z}$. $\square$

**Nhận xét.** Đây là bài toán cơ bản nên rất nhiều bạn tham gia và hầu hết cho lời giải đúng theo hai cách nêu trên. — *Nguyễn Thanh Hồng*

## Bài T8/410

**Đề bài.** Tìm các giá trị của $a, b$ để phương trình

$$x^4 + ax^3 + bx^2 + ax + 1 = 0$$

có nghiệm và tổng $a^2 + b^2$ đạt giá trị nhỏ nhất.

**Lời giải.** Ta thấy $x = 0$ không là nghiệm của phương trình. Với $x \ne 0$, chia cả hai vế của phương trình cho $x^2$, ta được

$$x^2 + \frac{1}{x^2} + a\left(x + \frac{1}{x}\right) + b = 0 \Leftrightarrow \left(x + \frac{1}{x}\right)^2 + a\left(x + \frac{1}{x}\right) + b - 2 = 0.$$

Đặt $t = x + \dfrac{1}{x}$ với $|t| \ge 2$, phương trình trở thành

$$t^2 + at + b - 2 = 0 \Leftrightarrow at + b = 2 - t^2.$$

Áp dụng bất đẳng thức Bunyakovsky, ta được

$$(2 - t^2)^2 = (at + b)^2 \le (a^2 + b^2)(t^2 + 1).$$

Đẳng thức xảy ra khi và chỉ khi $a = bt$. Do đó

$$a^2 + b^2 \ge \frac{t^4 - 4t^2 + 4}{t^2 + 1} = t^2 - 5 + \frac{9}{t^2 + 1}. \tag{1}$$

Đặt $u = t^2$, vì $|t| \ge 2$ nên $u \ge 4$, xét hàm số $f(u) = u - 5 + \dfrac{9}{u + 1}$.

Có $f'(u) = 1 - \dfrac{9}{(u + 1)^2} > 0,\ \forall u \ge 4$ nên hàm số $f(u)$ đồng biến trên $[4; +\infty)$.

Ta được với $u \in [4; +\infty)$ thì

$$a^2 + b^2 \ge f(u) \ge f(4) = \frac{4}{5}.$$

Dấu đẳng thức xảy ra khi và chỉ khi

$$\begin{cases} u = t^2 = 4 \\ a = bt \\ at + b = 2 - t^2. \end{cases}$$

- Với $t = 2$, ta có $\begin{cases} a = 2b \\ 2a + b = -2 \end{cases} \Leftrightarrow a = -\dfrac{4}{5};\ b = -\dfrac{2}{5}$ (phương trình có nghiệm $x = 1$).
- Với $t = -2$, ta có $\begin{cases} a = -2b \\ -2a + b = -2 \end{cases} \Leftrightarrow a = \dfrac{4}{5};\ b = -\dfrac{2}{5}$ (phương trình có nghiệm $x = -1$).

Vậy các giá trị của $a, b$ cần tìm là $\left(a = -\dfrac{4}{5};\ b = -\dfrac{2}{5}\right)$ hoặc $\left(a = \dfrac{4}{5};\ b = -\dfrac{2}{5}\right)$. $\square$

**Nhận xét.** 1) Nhiều bạn sau khi chứng minh $a^2 + b^2 \ge \dfrac{4}{5}$ chỉ xét hệ $u = t^2 = 4$, $a = bt$, $a^2 + b^2 = \dfrac{4}{5}$ nên bị thừa hai cặp nghiệm $a = \pm\dfrac{4}{5},\ b = \dfrac{2}{5}$. 2) Nhiều bạn ở Hà Nội, Nam Định, Hưng Yên, Thanh Hóa, Nghệ An, Quảng Trị, Quảng Ngãi có lời giải tốt. — *Nguyễn Anh Dũng*

## Bài T9/410

**Đề bài.** Cho ba số dương $a, b, c$. Chứng minh rằng

$$(a^{2012} - a^{2010} + 3)(b^{2012} - b^{2010} + 3)(c^{2012} - c^{2010} + 3) \ge 9(ab + bc + ca). \tag{1}$$

Đẳng thức xảy ra khi nào?

**Lời giải.** Ta có

$$(a^{2010} - 1)(a^2 - 1) \ge 0 \Rightarrow a^{2012} - a^{2010} + 3 \ge a^2 + 2.$$

Tương tự $b^{2012} - b^{2010} + 3 \ge b^2 + 2$, $c^{2012} - c^{2010} + 3 \ge c^2 + 2$. Suy ra

$$(a^{2012} - a^{2010} + 3)(b^{2012} - b^{2010} + 3)(c^{2012} - c^{2010} + 3) \ge (a^2 + 2)(b^2 + 2)(c^2 + 2). \tag{2}$$

Áp dụng bất đẳng thức Bunyakovsky ta có

$$(a + b + c)^2 \le (a^2 + 2)\left(1 + \frac{(b + c)^2}{2}\right).$$

Mặt khác ta có

$$(b^2 + 2)(c^2 + 2) - 3\left(1 + \frac{(b + c)^2}{2}\right) = b^2c^2 + \frac{b^2 + c^2}{2} - 3bc + 1 = (bc - 1)^2 + \frac{(b - c)^2}{2} \ge 0$$

và dùng bất đẳng thức Cauchy cho hai số:

$$(a + b + c)^2 = \frac{a^2 + b^2}{2} + \frac{b^2 + c^2}{2} + \frac{c^2 + a^2}{2} + 2(ab + bc + ca) \ge 3(ab + bc + ca).$$

Từ ba bất đẳng thức trên ta nhận được

$$(a^2 + 2)(b^2 + 2)(c^2 + 2) \ge (a^2 + 2)\cdot 3\left(1 + \frac{(b + c)^2}{2}\right) \ge 3(a + b + c)^2 \ge 9(ab + bc + ca).$$

Kết hợp với $(2)$, bất đẳng thức $(1)$ đã được chứng minh. Đẳng thức xảy ra khi và chỉ khi $a = b = c = 1$. $\square$

**Nhận xét.** Bài toán bất đẳng thức cơ bản nên rất nhiều bạn giải đúng, trong đó có ba bạn học sinh THCS ở Nghệ An và Gia Lai. — *Nguyễn Minh Đức*

## Bài T10/410

**Đề bài.** Cho tam giác $ABC$. Một đường thẳng bất kì cắt các đường thẳng $BC, CA, AB$ tại $M, N, P$ theo thứ tự. Gọi $X, Y, Z$ lần lượt là trọng tâm các tam giác $ANP, BPM, CMN$. Chứng minh rằng

$$S_{XYZ} = \frac{2}{9}S_{ABC}.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/414/figures/11-bai-t10-410.svg' | relative_url }}" alt="Hình vẽ lời giải Bài T10/410">
  <figcaption>Hình vẽ lời giải Bài T10/410</figcaption>
</figure>

**Lời giải.** *Bổ đề.* Nếu $G, G'$ theo thứ tự là trọng tâm của các tam giác $ABC, A'B'C'$ thì $3\overrightarrow{GG'} = \overrightarrow{AA'} + \overrightarrow{BB'} + \overrightarrow{CC'}$.

Trở lại bài toán. Trong lời giải này kí hiệu $S[XYZ]$ chỉ diện tích đại số của tam giác $XYZ$. Theo bổ đề trên, ta có

$$\begin{aligned}
S[XYZ] &= \frac{1}{2}\overrightarrow{XY} \wedge \overrightarrow{XZ} = \frac{1}{2}\cdot\frac{1}{3}(\overrightarrow{AB} + \overrightarrow{NM}) \wedge \frac{1}{3}(\overrightarrow{AC} + \overrightarrow{PM}) \\
&= \frac{1}{9}\left(\frac{1}{2}\overrightarrow{AB} \wedge \overrightarrow{AC} + \frac{1}{2}\overrightarrow{NM} \wedge \overrightarrow{AC} + \frac{1}{2}\overrightarrow{AB} \wedge \overrightarrow{PM} + \frac{1}{2}\overrightarrow{NM} \wedge \overrightarrow{PM}\right) \\
&= \frac{1}{9}\big(S[ABC] + S[AMC] + S[ABM] + S[MNP]\big) \\
&= \frac{1}{9}\big(2S[ABC] + S[MNP]\big). \tag{1}
\end{aligned}$$

Mặt khác, vì $M, N, P$ thẳng hàng nên $S[MNP] = 0 \tag{2}$.

Từ $(1)$ và $(2)$ suy ra $S[XYZ] = \dfrac{2}{9}S[ABC]$. Do đó

$$S_{XYZ} = \big|S[XYZ]\big| = \left|\frac{2}{9}S[ABC]\right| = \frac{2}{9}S_{ABC}. \quad \square$$

**Nhận xét.** 1) Kết quả "Cho tam giác $ABC$ và các điểm $M, N, P$ lần lượt thuộc $BC, CA, AB$; khi đó $M, N, P$ thẳng hàng khi và chỉ khi $S[XYZ] = \dfrac{2}{9}S[ABC]$" là đúng, nhưng nếu thay diện tích đại số bằng diện tích hình học $S_{XYZ} = \dfrac{2}{9}S_{ABC}$ thì chiều đảo không còn đúng. 2) Nhiều bạn ở Bắc Giang, Vĩnh Phúc, Hà Nam, Nghệ An, Quảng Trị, Đồng Nai, Lâm Đồng có lời giải tốt. — *Nguyễn Minh Hà*

## Bài T11/410

**Đề bài.** Cho dãy số $(a_n)$ ($n \in \mathbb{N}^*$) được xác định bởi $a_1 = 0$, $a_2 = 38$, $a_3 = -90$ và

$$a_{n+1} = 19a_{n-1} - 30a_{n-2},\quad \forall n \ge 3.$$

Chứng minh rằng $a_{2011}$ chia hết cho $2011$.

**Lời giải.** *(Theo đa số các bạn).*

Xét phương trình đặc trưng của dãy:

$$x^3 - 19x + 30 = 0 \Leftrightarrow (x - 2)(x - 3)(x + 5) = 0$$

có ba nghiệm phân biệt $x_1 = 2$, $x_2 = 3$ và $x_3 = -5$. Vậy $a_n = c_1 \cdot 2^n + c_2 \cdot 3^n + c_3(-5)^n$.

Từ điều kiện ban đầu $a_1 = 0$, $a_2 = 38$, $a_3 = -90$ ta tìm được $c_1 = c_2 = c_3 = 1$. Vậy

$$a_n = 2^n + 3^n + (-5)^n.$$

Với $p$ là số nguyên tố, theo định lí Fermat nhỏ ta có $2^p \equiv 2 \pmod{p}$, $3^p \equiv 3 \pmod{p}$ và $(-5)^p \equiv -5 \pmod{p}$. Do đó

$$a_p \equiv 2 + 3 - 5 = 0 \pmod{p}.$$

Với $p = 2011$ (là số nguyên tố) ta có $a_{2011}$ chia hết cho $2011$. $\square$

**Nhận xét.** Bài này được đông đảo các bạn tham gia và hầu hết cho lời giải đúng như trên. — *Đặng Hùng Thắng*

## Bài T12/410

**Đề bài.** Với số nguyên dương $n$ không nhỏ hơn $2$, tìm số các hàm số $f : \{1, 2, 3, \dots, n\} \to \{1, 2, 3, 4, 5\}$ thỏa mãn tính chất

$$|f(k + 1) - f(k)| \ge 3 \quad \text{với } k \in \{1, 2, \dots, n - 1\}.$$

**Lời giải.** *(Theo đa số các bạn).*

Ta sử dụng nhận xét: Nếu hàm số $f$ thỏa mãn điều kiện bài ra thì với mọi $n \ge 2$ ta luôn có $f(k) \ne 3$ với mọi $k$. Thật vậy, nếu $f(n) = 3$ thì suy ra $f(n - 1) \le 0$ hoặc $f(n - 1) \ge 6$, vô lí.

Kí hiệu $a_n, b_n, d_n, e_n$ là số các hàm $f : \{1, 2, \dots, n\} \to \{1, 2, 3, 4, 5\}$ thỏa mãn tính chất đã cho ứng với $f(n)$ tương ứng bằng $1, 2, 4, 5$.

Khi đó $a_2 = e_2 = 2$ và $b_2 = d_2 = 1$, nên với $n \ge 2$ có

$$a_{n+1} = e_n + d_n,\quad b_{n+1} = e_n,\quad e_{n+1} = a_n + b_n,\quad d_{n+1} = a_n.$$

Ta cần tính tổng $S = a_n + b_n + d_n + e_n,\ \forall n \ge 2$.

Ta có $a_2 = e_2$ và $b_2 = d_2$. Bằng phương pháp quy nạp, ta có $a_n = e_n$ và $b_n = d_n,\ \forall n \ge 2$. Do vậy

$$a_{n+2} = e_{n+1} + d_{n+1} = a_{n+1} + b_{n+1} = a_{n+1} + e_n = a_{n+1} + a_n.$$

Do vậy, $(a_n)$ thỏa mãn hệ thức như dãy Fibonacci $(F_n)$ với cách chọn $F_0 = 0, F_1 = 1$, bởi vì $a_2 = 2 = F_3$? *(Lưu ý: theo cách đánh số của tác giả trong lời giải với $F_0 = 0, F_1 = 1$ thì $a_2 = 2, a_3 = e_2 + d_2 = 3$, nếu chọn $F_1 = 1, F_2 = 2, F_3 = 3$ thì $a_n = F_n$ với $n \ge 2$).* Suy ra

$$S = 2(a_n + b_n) = 2a_{n+1} = 2F_{n+1} \quad \text{với } n \ge 2.$$

*(Với quy ước $F_1 = 1, F_2 = 2, F_3 = 3, \dots$; tương ứng công thức tường minh ở nhận xét bên dưới).* $\square$

**Nhận xét.** 1) Rất nhiều bạn đã sử dụng phương trình đặc trưng của dãy sai phân để viết công thức tường minh của $S$ như sau:

$$S = \left(\frac{5 - 3\sqrt{5}}{5}\right)\left(\frac{1 - \sqrt{5}}{2}\right)^n + \left(\frac{5 + 3\sqrt{5}}{5}\right)\left(\frac{1 + \sqrt{5}}{2}\right)^n.$$

2) Nhiều bạn ở Bắc Giang, Vĩnh Phúc, Hà Nội, Hải Dương, Nam Định, Nghệ An, Quảng Nam, Đồng Nai, Phú Yên, Bà Rịa – Vũng Tàu, Cần Thơ có lời giải đúng. — *Nguyễn Văn Mậu*

## Bài L1/410

**Đề bài.** Trong không gian có trọng trường đều với gia tốc bằng $\vec{g}$. Một vật có khối lượng $m$ được ném thẳng đứng lên từ mặt đất với vận tốc ban đầu $\vec{v}_0$. Biết lực cản không khí tỉ lệ với vận tốc của vật theo công thức $\vec{F}_c = -k\vec{v}$.

1) Hãy xác định độ cao cực đại của vật theo $v_0, k, g$ và $m$.

2) Hãy so sánh công của lực cản không khí khi vật chuyển động đi lên với công của lực cản không khí khi vật rơi xuống.

**Lời giải.**

1) Chọn trục tọa độ $Ox$, gốc tọa độ $O$ tại mặt đất, chiều dương hướng lên trên. Theo Định luật II Newton, phương trình chuyển động của vật có dạng

$$-mg - kv = m\frac{\mathrm{d}v}{\mathrm{d}t} \tag{1}$$

$$\Leftrightarrow -k\left(\frac{mg}{k} + v\right) = m\frac{\mathrm{d}v}{\mathrm{d}t} = m\frac{\mathrm{d}}{\mathrm{d}t}\left(\frac{mg}{k} + v\right) \Leftrightarrow -\mathrm{d}t = \frac{m}{k}\,\frac{\mathrm{d}\left(\dfrac{mg}{k} + v\right)}{\dfrac{mg}{k} + v}. \tag{2}$$

Gọi $\tau$ là khoảng thời gian từ lúc ném vật đến khi vật lên đến độ cao cực đại $H$. Tích phân hai vế biểu thức $(2)$:

$$-\int_0^{\tau}\mathrm{d}t = \frac{m}{k}\int_{v_0}^0 \frac{\mathrm{d}\left(\dfrac{mg}{k} + v\right)}{\dfrac{mg}{k} + v}.$$

Ta tính được

$$\tau = \frac{m}{k}\ln\left(1 + \frac{kv_0}{mg}\right). \tag{3}$$

Mặt khác, từ $(1)$ ta có $-mg\,\mathrm{d}t - kv\,\mathrm{d}t = m\,\mathrm{d}v \Leftrightarrow -mg\,\mathrm{d}t - k\,\mathrm{d}x = m\,\mathrm{d}v$. Tích phân hai vế:

$$-\int_0^{\tau} mg\,\mathrm{d}t - \int_0^{H} k\,\mathrm{d}x = \int_{v_0}^0 m\,\mathrm{d}v \Rightarrow -mg\tau - kH = -mv_0 \Rightarrow H = \frac{mv_0 - mg\tau}{k}. \tag{4}$$

Thế $(3)$ vào $(4)$, ta được

$$H = \frac{m}{k}\left(v_0 - \frac{mg}{k}\ln\left(1 + \frac{kv_0}{mg}\right)\right).$$

2) Chia độ cao $H$ thành $n$ đoạn rất nhỏ ($\Delta x_1, \Delta x_2, \dots, \Delta x_n$) sao cho vận tốc trên các đoạn này coi như không đổi. Xét đoạn $\Delta x_i$ bất kì, gọi vận tốc của vật khi đi lên và khi rơi xuống trên đoạn này lần lượt là $v_i$ và $v'_i$. Khi đó lực cản không khí tương ứng trên đoạn này là $F_i = kv_i$ và $F'_i = kv'_i$.

Khi vật đi từ độ cao $x$ bất kì lên đến độ cao cực đại và rơi xuống độ cao $x$ thì vật chịu lực cản sinh công âm. Vì độ biến thiên cơ năng bằng công của lực cản (lực không phải là lực thế) nên suy ra cơ năng của vật ở độ cao $x$ khi đi lên lớn hơn cơ năng của vật ở độ cao $x$ khi rơi xuống. Suy ra $v_i > v'_i$ hay $F_i > F'_i$.

Từ đó suy ra $\Delta A_i = F_i\Delta x_i > F'_i\Delta x_i = \Delta A'_i$. Gọi $A, A'$ lần lượt là độ lớn công của lực cản không khí khi vật đi lên và khi vật rơi xuống. Vì $\Delta x_i$ được chọn bất kì nên suy ra

$$A = \sum_{i=1}^{n} \Delta A_i > \sum_{i=1}^{n} \Delta A'_i = A'. \quad \square$$

**Nhận xét.** Chỉ có bạn Bùi Xuân Hiển, 12 Lí, THPT chuyên Lê Hồng Phong, Nam Định giải tốt bài này. — *Nguyễn Xuân Quang*

## Bài L2/410

**Đề bài.** Cho ba tụ điện $C_1 = 2\,\mu\text{F}$ (hai cốt là $A$ và $B$), $C_2 = 3\,\mu\text{F}$ (hai cốt là $D$ và $E$) và $C_3 = 3{,}6\,\mu\text{F}$ (hai cốt là $F$ và $G$) có các điện tích lần lượt là $q_1 = q_A = 10^{-4}\ \text{C}$, $q_2 = q_D = 3\cdot 10^{-4}\ \text{C}$ và $q_3 = q_F = 2{,}16\cdot 10^{-4}\ \text{C}$ (hình vẽ).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/414/figures/11-bai-l2-410-tu.svg' | relative_url }}" alt="Ba tụ điện C1, C2, C3 của Bài L2/410">
  <figcaption>Ba tụ điện tích điện ban đầu của Bài L2/410</figcaption>
</figure>

Mắc các tụ điện trên theo các sơ đồ 1 và 2. Hãy xác định các hiệu điện thế $U_{AB}, U_{DE}$ và $U_{FG}$ trong sơ đồ 1 và $U^*_{AB}, U^*_{DE}$ và $U^*_{FG}$ trong sơ đồ 2.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/414/figures/11-bai-l2-410-sodo1.svg' | relative_url }}" alt="Sơ đồ 1 Bài L2/410">
  <figcaption>Sơ đồ 1</figcaption>
</figure>

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/414/figures/11-bai-l2-410-sodo2.svg' | relative_url }}" alt="Sơ đồ 2 Bài L2/410">
  <figcaption>Sơ đồ 2</figcaption>
</figure>

**Lời giải.** Gọi $Q_A, Q_B, Q_D, Q_E, Q_F, Q_G$ là điện tích của các bản $A, B, D, E, F, G$.

**Mắc theo sơ đồ 1.** Ta có

$$Q_A + Q_F = q_A + q_F = 10^{-4} + 2{,}16\cdot 10^{-4} = 3{,}16\cdot 10^{-4}\ \text{C} \tag{1}$$

$$Q_D + Q_F = q_D + q_F = 3\cdot 10^{-4} + 2{,}16\cdot 10^{-4} = 5{,}16\cdot 10^{-4}\ \text{C}. \tag{2}$$

Mặt khác $U_{AB} + U_{DE} + U_{GF} = 0 \Rightarrow U_{AB} + U_{DE} = -U_{GF} = U_{FG}$

$$\Rightarrow \frac{Q_A}{C_1} + \frac{Q_D}{C_2} = \frac{Q_F}{C_3} \quad \text{hay} \quad \frac{Q_A}{2} + \frac{Q_D}{3} = \frac{Q_F}{3{,}6}.$$

Suy ra

$$9Q_A + 6Q_D - 5Q_F = 0. \tag{3}$$

Giải hệ phương trình $(1), (2), (3)$, ta được $Q_A = 0{,}19\cdot 10^{-4}\ \text{C}$, $Q_D = 2{,}19\cdot 10^{-4}\ \text{C}$, $Q_F = 2{,}97\cdot 10^{-4}\ \text{C}$.

Vậy

$$U_{AB} = \frac{Q_A}{C_1} = \frac{0{,}19\cdot 10^{-4}}{2\cdot 10^{-6}} = 9{,}5\ \text{V};\quad U_{DE} = \frac{Q_D}{C_2} = \frac{2{,}19\cdot 10^{-4}}{3\cdot 10^{-6}} = 73\ \text{V};\quad U_{FG} = \frac{Q_F}{C_3} = \frac{2{,}97\cdot 10^{-4}}{3{,}6\cdot 10^{-6}} = 82{,}5\ \text{V}.$$

**Mắc theo sơ đồ 2.** Ta có

$$Q_A + Q_G = q_A - q_F = 10^{-4} - 2{,}16\cdot 10^{-4} = -1{,}16\cdot 10^{-4}\ \text{C} \tag{4}$$

$$Q_D + Q_G = q_D - q_F = 3\cdot 10^{-4} - 2{,}16\cdot 10^{-4} = 0{,}84\cdot 10^{-4}\ \text{C}. \tag{5}$$

Mặt khác $U^*_{AB} + U^*_{DE} + U^*_{FG} = 0 \Rightarrow \dfrac{Q_A}{C_1} + \dfrac{Q_D}{C_2} + \dfrac{Q_F}{C_3} = 0$ hay $\dfrac{Q_A}{2} + \dfrac{Q_D}{3} + \dfrac{Q_F}{3{,}6} = 0$

$$\Rightarrow 9Q_A + 6Q_D - 5Q_G = 0. \tag{6}$$

Giải hệ phương trình $(4), (5), (6)$, ta được $Q_A = -0{,}89\cdot 10^{-4}\ \text{C}$, $Q_D = 1{,}11\cdot 10^{-4}\ \text{C}$, $Q_G = -0{,}27\cdot 10^{-4}\ \text{C}$ hay $Q_F = 0{,}27\cdot 10^{-4}\ \text{C}$.

Vậy

$$U^*_{AB} = \frac{Q_A}{C_1} = \frac{-0{,}89\cdot 10^{-4}}{2\cdot 10^{-6}} = -44{,}5\ \text{V};\quad U^*_{DE} = \frac{Q_D}{C_2} = \frac{1{,}11\cdot 10^{-4}}{3\cdot 10^{-6}} = 37\ \text{V};\quad U^*_{FG} = \frac{Q_F}{C_3} = \frac{0{,}27\cdot 10^{-4}}{3{,}6\cdot 10^{-6}} = 7{,}5\ \text{V}. \quad \square$$

**Nhận xét.** Nhiều bạn ở Vĩnh Phúc, Nam Định, Nghệ An, Quảng Bình, Đồng Tháp, TP. Hồ Chí Minh có lời giải tốt. — *Nguyễn Văn Thuận*
