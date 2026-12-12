---
layout: thtt_article
title: "Giải bài kì trước (Các bài của số 274)"
slug: "11-giai-bai-ky-truoc-274"
section: "Giải bài kì trước"
author: "Tòa soạn THTT"
issue: 278
month: "08"
year: 2000
magazine_pages: "14–22"
pages: "14–22"
lang: vi
permalink: /thtt/278/11-giai-bai-ky-truoc-274/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/278/photos/banner-giai-bai-ky-truoc.webp' | relative_url }}" alt="Chuyên mục Giải bài kì trước">
</figure>

## Bài T1/274

*Giải hệ phương trình:*

$$\begin{cases} x^3 - xy^2 + 2000y = 0 \\ y^3 - yx^2 - 500x = 0 \end{cases}$$

**Lời giải.** Hệ phương trình trên tương đương với:

$$\begin{cases} x(x^2 - y^2) = -2000y & (1) \\ -y(x^2 - y^2) = 500x & (2) \end{cases}$$

Nếu $x = 0$ thì $y = 0$ và $(0, 0)$ là $1$ nghiệm của hệ.

Nếu $x \ne 0$, từ (1), (2) suy ra $(-y)\left(\dfrac{-2000y}{x}\right) = 500x \Rightarrow y \ne 0$ và $x^2 = 4y^2 \quad (3)$.

Ta có $x^2 - y^2 = 3y^2 > 0$, cùng với (1) suy ra $x, y$ trái dấu. Từ đó và (3) có $x = -2y \ne 0$. Thay vào (1) được $3y^2 = 1000$. Giải ra được $y_1 = \dfrac{10\sqrt{30}}{3}$, $y_2 = \dfrac{-10\sqrt{30}}{3}$ nên $x_1 = \dfrac{-20\sqrt{30}}{3}$, $x_2 = \dfrac{20\sqrt{30}}{3}$.

Vậy hệ phương trình có $3$ nghiệm $(x, y)$ là $(0, 0)$, $\left(\dfrac{-20\sqrt{30}}{3}, \dfrac{10\sqrt{30}}{3}\right)$, $\left(\dfrac{20\sqrt{30}}{3}, \dfrac{-10\sqrt{30}}{3}\right)$.

**Nhận xét.** Một số bạn quên giả sử $x \ne 0$ hoặc viết nghiệm thiếu ràng buộc dấu giữa $x$ và $y$. Tòa soạn biểu dương 36 bạn lớp 6, 7, 8 trên cả nước có lời giải gọn. — *PHI PHI*

## Bài T2/274

*Tìm giá trị nguyên dương nhỏ nhất của biểu thức $\dfrac{x^4 + y^4}{1997 \cdot 1999}$, trong đó $x, y$ là các số nguyên dương.*

**Lời giải.** *(của bạn Đoàn Triệu Thanh, 6A, THCS Lý Tự Trọng, Tp Việt Trì, Phú Thọ và một số bạn khác).*

**Bổ đề:** *Giả sử $p = \dfrac{u \cdot v}{s} + 1$ là một số nguyên tố lẻ, với $u, v, s \in \mathbb{N}^*$ và $v$ là một số lẻ. Khi đó nếu $x, y$ là các số nguyên thỏa mãn $x^u + y^u \;\vdots\; p$ thì suy ra $x \;\vdots\; p$ và $y \;\vdots\; p$.*

*Chứng minh bổ đề:* Giả sử một trong hai số $x, y$ không chia hết cho $p$. Từ $x^u + y^u \;\vdots\; p$ ta có $x \not\vdots p \Leftrightarrow y \not\vdots p$. Do đó hai số $x, y$ đều không chia hết cho $p$. Ta có:

$$x^{u \cdot v} - 1 = \left(x^{s(p - 1)} - 1\right) \;\vdots\; (x^{p-1} - 1), \quad y^{u \cdot v} - 1 = \left(y^{s(p - 1)} - 1\right) \;\vdots\; (y^{p-1} - 1).$$

Dùng định lí nhỏ Phecma suy ra $(x^{u \cdot v} + y^{u \cdot v} - 2) \;\vdots\; p \quad (1)$.

Mặt khác vì $v$ là số lẻ, $(x^{u \cdot v} + y^{u \cdot v}) \;\vdots\; (x^u + y^u)$ nên $x^{u \cdot v} + y^{u \cdot v} \;\vdots\; p \quad (2)$. Từ (1) và (2) dẫn đến mâu thuẫn.

*Chứng minh bài toán:* $(x^4 + y^4) \;\vdots\; 1997 \cdot 1999$ với $x, y \in \mathbb{N}^*$. Biết $1997$ và $1999$ là các số nguyên tố: $1997 = \dfrac{4 \cdot 499}{1} + 1$, $1999 = \dfrac{4 \cdot 999}{2} + 1$. Bởi vậy cả hai số $x$ và $y$ đều chia hết cho $1997 \cdot 1999$.

Hệ quả là $\dfrac{x^4 + y^4}{1997 \cdot 1999} \ge 2 \cdot (1997 \cdot 1999)^3$. Vậy các số nguyên dương $x, y$ nhỏ nhất thỏa mãn đề bài là $x = y = 1997 \cdot 1999$, lúc đó giá trị biểu thức bằng $2 \cdot 1997^3 \cdot 1999^3$.

**Nhận xét.** Có 67 bạn gửi lời giải, 10 bạn giải sai; Tòa soạn nêu tên 13 bạn có lời giải tốt. — *NGUYỄN MINH ĐỨC*

## Bài T3/274

*Các số thực dương $a, b, x, y$ thỏa mãn các điều kiện $a + b = 1$, $ax + by = 2$, $ax^2 + by^2 = 3$. Chứng minh rằng $4 < ax^3 + by^3 < 4{,}5$.*

**Lời giải.** *(của Đoàn Triệu Thanh, 6A, THCS Lý Tự Trọng, Việt Trì, Phú Thọ).*

Áp dụng bất đẳng thức Bunhiacốpxki cho hai dãy số dương $\sqrt{a}, \sqrt{b}$ và $\sqrt{a}\,x, \sqrt{b}\,y$ ta có:

$$\left(\sqrt{a} \cdot \sqrt{a}\,x + \sqrt{b} \cdot \sqrt{b}\,y\right) \le \sqrt{(a + b)(ax^2 + by^2)} \quad \text{hay } 2 = ax + by \le \sqrt{3}.$$

Vậy không tồn tại các số thực dương $a, b, x, y$ thỏa mãn giả thiết đề bài.

**Nhận xét.** Có 40 bạn đã chỉ ra là đề bài ra sai. Tòa soạn biểu dương 21 bạn có lời giải tốt và cảm ơn các bạn đã góp ý về nguồn đề. — *TỐ NGUYÊN*

## Bài T4/274

*Cho tứ giác nội tiếp $ABCD$. Lấy các điểm $M, N, P, Q$ theo thứ tự trên các cạnh $AB, BC, CD, DA$ sao cho $\dfrac{MA}{MB} = \dfrac{PD}{PC} = \dfrac{AD}{BC}$ và $\dfrac{QA}{QD} = \dfrac{NB}{NC} = \dfrac{AB}{CD}$. Chứng minh rằng $MP$ vuông góc với $NQ$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/278/figures/t4-274-tu-giac-noi-tiep.svg' | relative_url }}" alt="Hình vẽ giải Bài T4/274">
</figure>

**Lời giải.** Gọi giao điểm của $AC$ và $BD$ là $I$. Dễ thấy $\triangle AIB \sim \triangle DIC$, suy ra $\dfrac{IA}{ID} = \dfrac{IB}{IC} = \dfrac{AB}{CD}$. Cùng với giả thiết, dẫn đến $\dfrac{IA}{ID} = \dfrac{QA}{QD}$ và $\dfrac{IB}{IC} = \dfrac{NB}{NC}$. Do đó $IQ$ là phân giác của góc $\angle AID$ và $IN$ là phân giác của góc $\angle BIC$. Các góc $\angle AID$ và $\angle BIC$ đối đỉnh nên ta có $Q, I, N$ thẳng hàng (1).

Tương tự, $IM$ là phân giác của $\angle AIB$, $IP$ là phân giác của $\angle CID$ và $M, I, P$ thẳng hàng (2). Do $\angle AIB$ và $\angle AID$ là hai góc kề bù nên 2 tia phân giác $IQ$ và $IM$ vuông góc với nhau (3). Từ (1), (2), (3) ta có $MP \perp NQ$.

**Nhận xét.** Số đông các bạn giải bằng cách chứng minh $MP$ và $NQ$ song song với 2 phân giác vẽ từ 2 đỉnh kéo dài của tứ giác toàn phần nên dài dòng hơn. Tòa soạn biểu dương 25 bạn có lời giải tốt. — *VKT*

## Bài T5/274 *(in nhầm T5/275)*

*Một nhóm học sinh đi cắm trại, trong đó có ít nhất $2$ nam và $2$ nữ. Biết rằng mỗi nữ sinh quen ít nhất một nam sinh và không có nam sinh nào quen tất cả nữ sinh. Chứng minh rằng có thể tìm được hai nam sinh $A, B$ và hai nữ sinh $X, Y$ sao cho $A$ quen $X$ và $B$ quen $Y$ nhưng $A$ không quen $Y$ và $B$ không quen $X$.*

**Lời giải.** Theo giả thiết mỗi nữ sinh quen ít nhất $1$ nam sinh nên tìm được nữ sinh $X$ quen ít nam sinh nhất, trong đó có nam sinh $A$. Vì nam sinh $A$ không quen tất cả nữ sinh nên tìm được nữ sinh $Y$ không quen nam sinh $A$.

- Nếu mọi nam sinh quen với nữ sinh $Y$ cũng đều quen nữ sinh $X$ thì số nam sinh mà $X$ quen (có cả nam sinh $A$) nhiều hơn số nam sinh mà $Y$ quen, điều đó trái với việc tìm được $X$.
- Vậy trong tập hợp các nam sinh quen với nữ sinh $Y$ (tập hợp này không rỗng theo giả thiết) ắt tìm được nam sinh $B$ không quen nữ sinh $X$. Ta tìm được hai nữ sinh $X, Y$ và hai nam sinh $A, B$ thỏa mãn yêu cầu đề bài.

**Nhận xét.** Có thể chọn nam sinh $A$ quen ít nữ sinh nhất rồi lập luận tương tự. Tòa soạn tuyên dương 28 bạn có lời giải đúng và gọn. — *VIỆT HẢI*

## Bài T6/274

*Chứng minh bất đẳng thức sau với mọi số thực $x$:*

$$\frac{1 + 2x\operatorname{arctg} x}{2 + \ln(1 + x^2)^2} \ge \frac{1 + e^{x/2}}{3 + e^x} \qquad (*)$$

**Lời giải.** Tất cả các bạn đều chứng minh: $\dfrac{1 + 2x\operatorname{arctg} x}{2 + \ln(1 + x^2)^2} \ge \dfrac{1}{2} \ge \dfrac{1 + e^{x/2}}{3 + e^x}$ với mọi $x$.

- Áp dụng bất đẳng thức Côsi cho 2 số dương ta có: $e^x + 1 \ge 2\sqrt{e^x} = 2e^{x/2} \Rightarrow e^x + 3 \ge 2(e^{x/2} + 1) \Rightarrow \dfrac{e^{x/2} + 1}{e^x + 3} \le \dfrac{1}{2} \quad (1)$.
- Xét hàm số $f(x) = 2x\operatorname{arctg} x - \ln(1 + x^2)$ có $f'(x) = 2\operatorname{arctg} x$. Với $x \ge 0$ thì $f'(x) \ge 0$; với $x < 0$ thì $f'(x) < 0$. Do đó $f(x) \ge f(0) = 0$ với mọi $x \Rightarrow 2x\operatorname{arctg} x \ge \ln(1 + x^2)$ với mọi $x$. Suy ra:
$$1 + 2x\operatorname{arctg} x \ge 1 + \ln(1 + x^2) = \frac{1}{2}\left[2 + \ln(1 + x^2)^2\right] \Rightarrow \frac{1 + 2x\operatorname{arctg} x}{2 + \ln(1 + x^2)^2} \ge \frac{1}{2} \qquad (2).$$

Từ (1) và (2) suy ra điều cần phải chứng minh.

**Nhận xét.** Tất cả các bạn đều giải đúng và rất đáng khen. — *LÊ THỐNG NHẤT*

## Bài T7/274 *(in nhầm T7/278)*

*Tìm nghiệm dương của phương trình:*

$$x\ln\left(1 + \frac{1}{x}\right)^{1 + \frac{1}{x}} - x^3\ln\left(1 + \frac{1}{x^2}\right)^{1 + \frac{1}{x^2}} = 1 - x.$$

**Lời giải.** *(của Trần Tuấn Anh, 12 Toán, THPT Lê Quý Đôn, Nha Trang, Khánh Hòa; Trần Đình Nguyên, PTNK ĐHQG TP Hồ Chí Minh và một số bạn khác).*

Với $x > 0$, đưa phương trình đã cho về dạng tương đương sau:

$$(x + 1)\ln\left(1 + \frac{1}{x}\right) - (x^3 + x)\ln\left(1 + \frac{1}{x^2}\right) = 1 - x$$
$$\Leftrightarrow (x + 1)\ln\left(1 + \frac{1}{x}\right) - 1 = x\left[(x^2 + 1)\ln\left(1 + \frac{1}{x^2}\right) - 1\right]$$
$$\Leftrightarrow x\left[(x + 1)\ln\left(1 + \frac{1}{x}\right) - 1\right] = x^2\left[(x^2 + 1)\ln\left(1 + \frac{1}{x^2}\right) - 1\right] \quad (1) \text{ (do } x > 0\text{)}.$$

Đặt $f(x) = x\left[(x + 1)\ln\left(1 + \dfrac{1}{x}\right) - 1\right]$, thì (1) có dạng $f(x) = f(x^2) \quad (2)$.

Ta có:

$$f'(x) = (2x + 1)\ln\left(1 + \frac{1}{x}\right) - 2 = (2x + 1)\left[\ln\left(1 + \frac{1}{x}\right) - \frac{1}{x + \frac{1}{2}}\right] \qquad (3).$$

Đặt $g(x) = \ln\left(1 + \dfrac{1}{x}\right) - \dfrac{1}{x + \frac{1}{2}}$ với $x > 0$. Dễ thấy:

$$g'(x) = \frac{-1}{x(x + 1)} + \frac{1}{x^2 + x + \frac{1}{4}} = -\frac{1}{4x(x + 1)\left(x^2 + x + \frac{1}{4}\right)} < 0 \quad \forall x > 0.$$

Vậy $g(x)$ là hàm giảm khi $x > 0$, mà $\lim_{x \to +\infty} g(x) = 0 \Rightarrow g(x) > 0\;\forall x > 0$. Do $2x + 1 > 0\;\forall x > 0$, nên từ (3) suy ra $f'(x) > 0\;\forall x > 0$, tức là $f(x)$ là hàm tăng khi $x > 0$. Do vậy $(2) \Leftrightarrow x = x^2 \Leftrightarrow x = 1$ (vì $x > 0$). Tóm lại $x = 1$ là nghiệm duy nhất của phương trình đã cho.

**Nhận xét.** Có 64 bạn tham gia giải, trong đó 43 bạn giải đúng. Tòa soạn biểu dương 16 bạn có lời giải tốt. — *PHAN HUY KHẢI*

## Bài T8/274

*Cho tam giác $ABC$. Chứng minh rằng:*

$$\frac{1 + \cos\dfrac{A}{2}}{A} + \frac{1 + \cos\dfrac{B}{2}}{B} + \frac{1 + \cos\dfrac{C}{2}}{C} > 3\sqrt{3}$$

*trong đó các góc $A, B, C$ đo bằng radian.*

**Lời giải. Cách 1** *(của Tô Minh Hoàng, 11T, THPT chuyên Hải Dương và nhiều bạn khác).*

Xét hàm số $f(t) = \operatorname{tg} t + \sin t - 2t,\; t \in \left[0, \dfrac{\pi}{2}\right),\; f(0) = 0$.

Ta có $f'(t) = \dfrac{1}{\cos^2 t} + \cos t - 2$, $f'(0) = 0$; $f''(t) = \dfrac{2\sin t}{\cos^3 t} - \sin t \ge 0,\; t \in \left[0, \dfrac{\pi}{2}\right)$. Suy ra $f'(t) > f'(0) = 0,\; t \in \left(0, \dfrac{\pi}{2}\right)$ và $f(t)$ đồng biến trong $\left[0, \dfrac{\pi}{2}\right)$. Suy ra $f(t) > f(0) = 0,\; t \in \left(0, \dfrac{\pi}{2}\right)$.

Áp dụng vào bài toán đã cho ta có $\operatorname{tg}\dfrac{A}{2} + \sin\dfrac{A}{2} > A$, hay $\dfrac{1 + \cos\frac{A}{2}}{A} > \operatorname{cotg}\dfrac{A}{2} \quad (*)$. Tương tự với $B, C$. Do vậy:

$$\frac{1 + \cos\frac{A}{2}}{A} + \frac{1 + \cos\frac{B}{2}}{B} + \frac{1 + \cos\frac{C}{2}}{C} > \operatorname{cotg}\frac{A}{2} + \operatorname{cotg}\frac{B}{2} + \operatorname{cotg}\frac{C}{2}. \qquad (1)$$

Mặt khác, trong $\triangle ABC$ ta luôn có $T = \operatorname{cotg}\dfrac{A}{2} + \operatorname{cotg}\dfrac{B}{2} + \operatorname{cotg}\dfrac{C}{2} = \operatorname{cotg}\dfrac{A}{2}\operatorname{cotg}\dfrac{B}{2}\operatorname{cotg}\dfrac{C}{2} \ge 3\sqrt[3]{T}$, nên $T \ge 3\sqrt{3}$. Thay vào (1) ta được đpcm.

**Cách 2** *(của đa số các bạn).* Với $x \in \left(0, \dfrac{\pi}{2}\right)$ thì $\sin x < x$ nên $\cos x = 1 - 2\sin^2\dfrac{x}{2} > 1 - 2\left(\dfrac{x}{2}\right)^2 = 1 - \dfrac{x^2}{2}$. Áp dụng vào bài toán: $\cos\dfrac{A}{2} > 1 - \dfrac{A^2}{8}$, tương tự cho $B, C$. Do vậy:

$$\frac{1 + \cos\frac{A}{2}}{A} + \frac{1 + \cos\frac{B}{2}}{B} + \frac{1 + \cos\frac{C}{2}}{C} > \frac{2}{A} + \frac{2}{B} + \frac{2}{C} - \frac{A + B + C}{8} \ge 2 \cdot \frac{9}{A + B + C} - \frac{\pi}{8} = \frac{144 - \pi^2}{8\pi} > 3\sqrt{3}.$$

**Nhận xét.** Tòa soạn tuyên dương hơn 70 bạn trên cả nước có lời giải tốt. — *NGUYỄN VĂN MẬU*

## Bài T9/274

*Cho tam giác $ABC$. Gọi $p$ là nửa chu vi tam giác $ABC$ và $R$ là bán kính đường tròn ngoại tiếp tam giác đó. Gọi $D, E, F$ theo thứ tự là tâm đường tròn bàng tiếp các góc $A, B, C$. Chứng minh rằng:*

$$DE^2 + EF^2 + FD^2 \ge 8\sqrt{3}\,pR.$$

*Đẳng thức xảy ra khi nào?*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/278/figures/t9-274-tam-giac-bang-tiep.svg' | relative_url }}" alt="Hình vẽ giải Bài T9/274">
</figure>

**Lời giải.** *(Dựa theo Trần Võ Huy, lớp 9/3, Trường Nguyễn Bỉnh Khiêm, Biên Hòa, Đồng Nai).*

Vì $D, E, F$ là tâm đường tròn bàng tiếp các góc $A, B, C$ của tam giác $ABC$ nên $EF, FD, DE$ lần lượt là phân giác ngoài các góc $A, B, C$; đồng thời $AD, BE, CF$ là phân giác trong các góc đó và đồng quy ở tâm $I$ đường tròn nội tiếp tam giác $ABC$, nhưng đối với tam giác $DEF$ thì $AD, BE, CF$ là các đường cao và $I$ là trực tâm. Lấy điểm $J$ đối xứng với $I$ qua tâm $O$ đường tròn ngoại tiếp $\triangle ABC$ thì $J$ là tâm đường tròn ngoại tiếp tam giác $DEF$ (vì đường tròn tâm $O$ là đường tròn Ơle của tam giác $DEF$). Cũng dễ thấy rằng các trung điểm $A_0, B_0$ và $C_0$ của $ID, IE$ và $IF$ lần lượt là trung điểm các cung bù của các cung $\widehat{BAC}, \widehat{CBA}$ và $\widehat{ACB}$ của đường tròn tâm $O$, do đó $JD \parallel OA_0$ và $JD = 2OA_0$, từ đó suy ra $JD = JE = JF = R' = 2R$, và $JD \perp BC,\; JE \perp CA,\; JF \perp AB$. Chú ý rằng dù tam giác $ABC$ là nhọn, vuông hay tù thì $DEF$ bao giờ cũng là tam giác nhọn và do đó tâm $J$ của đường tròn ngoại tiếp $\triangle DEF$ nằm trong tam giác $DEF$. Gọi $S'$ là diện tích tam giác $DEF$ ta có:

$$S' = S(JBDC) + S(JCEA) + S(JAFB) = \frac{1}{2}(BC \cdot JD + CA \cdot JE + AB \cdot JF) = pR' = 2pR \qquad (1)$$

Ngoài ra, đối với tam giác $DEF$ ta có bất đẳng thức quen thuộc:

$$DE^2 + EF^2 + FD^2 \ge 4S'\sqrt{3} \qquad (2)$$

Từ (1) và (2) ta được BĐT cần tìm: $DE^2 + EF^2 + FD^2 \ge 8\sqrt{3}\,pR$. Đẳng thức đạt được khi và chỉ khi tam giác $DEF$ đều, tức là tam giác $ABC$ đều.

*Chú thích:* Chứng minh đơn giản cho (2): $DE^2 + DF^2 + EF^2 = 2AD^2 + AE^2 + AF^2 + EF^2 \ge 2AD^2 + \dfrac{3}{2}EF^2 \ge 2AD \cdot EF\sqrt{3} = 4\sqrt{3}\,S'$.

**Nhận xét.** Có hơn 380 bài gửi về Tòa soạn. Hai bạn *Bùi Việt Dũng* (Hà Nội) và *Nguyễn Hoài Vũ* (Vĩnh Phúc) còn chứng minh BĐT mạnh hơn: $DE \cdot DF + DE \cdot EF + DF \cdot EF \ge 8\sqrt{3}\,pR$. — *NGUYỄN ĐĂNG PHÁT*

## Bài T10/274

*Ba mặt cầu $(O_1, R_1)$, $(O_2, R_2)$, $(O_3, R_3)$ tiếp xúc với nhau từng đôi một và cùng tiếp xúc với mặt phẳng chứa tam giác $ABC$ tại ba đỉnh $A, B, C$. Gọi $S$ là diện tích tam giác $ABC$ và $R$ là bán kính đường tròn ngoại tiếp tam giác đó. Chứng minh rằng $R_1 + R_2 + R_3 \ge \dfrac{2S}{R}$. Đẳng thức xảy ra khi nào?*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/278/figures/t10-274-ba-mat-cau.svg' | relative_url }}" alt="Hình vẽ giải Bài T10/274">
</figure>

**Lời giải.** *(Dương Mạnh Hồng, 12A, THPT năng khiếu Ngô Sĩ Liên, Bắc Giang).*

Theo giả thiết các tứ giác $BO_2O_3C$, $CO_3O_1A$, $AO_1O_2B$ là các hình thang vuông. Suy ra:

$$\begin{cases} R_2 + R_3 \ge O_2O_3 \ge BC = a \\ R_3 + R_1 \ge O_3O_1 \ge CA = b \\ R_1 + R_2 \ge O_1O_2 \ge AB = c \end{cases}$$

$$\Rightarrow R_1 + R_2 + R_3 \ge \frac{a + b + c}{2} = \frac{S}{r} \ge \frac{2S}{R} \quad (\text{vì } R \ge 2r)$$

với $r$ là bán kính đường tròn nội tiếp $\triangle ABC$.

Đẳng thức xảy ra $\Leftrightarrow R_2 + R_3 = a,\; R_3 + R_1 = b,\; R_1 + R_2 = c,\; R = 2r \Leftrightarrow \triangle ABC$ là đều.

**Nhận xét.** Tòa soạn biểu dương 6 bạn có lời giải tốt từ Sơn La, Quảng Trị, Hà Nam, Vĩnh Phúc, Phú Thọ, Tp Hồ Chí Minh. — *NGUYỄN MINH HÀ*

## Bài L1/274

*Trên một mặt bàn nằm ngang, nhẵn, dọc theo một đường thẳng, người ta đặt ba quả cầu có cùng kích thước, khối lượng của chúng lần lượt là $m$, $M$ và $2M$ (hình vẽ). Quả cầu $m$ bay đến va chạm đàn hồi trực diện vào quả cầu $M$. Hỏi với tỉ số nào của $\dfrac{m}{M}$ thì trong hệ còn xảy ra vừa đúng một va chạm nữa?*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/278/figures/l1-274-ba-qua-cau.svg' | relative_url }}" alt="Ba quả cầu khối lượng m, M, 2M trong Bài L1/274">
</figure>

**Hướng dẫn giải.** Kí hiệu $v_1, v_2$ lần lượt là vận tốc của quả cầu $m$ và $M$ sau va chạm lần 1; áp dụng các định luật bảo toàn động lượng và bảo toàn động năng (thực ra là cơ năng) ta có:

$$mv_0 = mv_1 + Mv_2 \quad (1), \qquad \frac{mv_0^2}{2} = \frac{mv_1^2}{2} + \frac{Mv_2^2}{2} \quad (2).$$

Suy ra $v_1 = -\dfrac{(M - m)v_0}{M + m}$; $v_2 = \dfrac{2mv_0}{m + M}$.

Kí hiệu $v'_2$ là vận tốc của $M$ sau va chạm với $2M$ (va chạm lần 2), áp dụng các định luật bảo toàn nói trên ta được: $v'_2 = -\dfrac{2mv_0}{3(M + m)}$.

Dấu trừ chứng tỏ sau va chạm lần 2, quả cầu $M$ chuyển động theo chiều ngược lại. Để không xảy ra va chạm nào nữa ta phải có các điều kiện:
- $v_1 < 0$ hay $M > m$;
- $|v_1| \ge |v'_2| \Rightarrow \dfrac{2mv_0}{3(M + m)} \le \dfrac{(M - m)v_0}{M + m}$.

Suy ra $\dfrac{m}{M} \le \dfrac{3}{5}$.

**Nhận xét.** Tòa soạn biểu dương 36 bạn trên cả nước có lời giải đúng và gọn. — *MAI ANH*

## Bài L2/274

*Một mạch điện có sơ đồ như hình vẽ: $u_{AB} = u = 200\sqrt{2}\sin 100\pi t\text{ (V)}$. $L_0$ là một cuộn dây thuần cảm có cảm kháng $Z_{L_0} = 30\Omega$; $C_0$ là tụ điện có dung kháng $Z_{C_0} = 50\Omega$; $X$ là đoạn mạch có chứa 2 trong 3 phần tử $R, L, C$ mắc nối tiếp nhau; ampe kế nhiệt chỉ $I = 0{,}8\text{A}$; hệ số công suất của đoạn mạch $AB$ là $k = 0{,}6$.*

*1) Xác định các phần tử của $X$ và độ lớn của chúng.*

*2) Viết biểu thức của $u_{NB} = u_X$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/278/figures/l2-274-mach-dien.svg' | relative_url }}" alt="Sơ đồ mạch điện Bài L2/274">
</figure>

**Hướng dẫn giải.** 1) Tổng trở của mạch $Z = \dfrac{U}{I} = \dfrac{200}{0{,}8} = 250\Omega$. Vì $k = \cos\varphi = \dfrac{R}{Z} \ne 0$ nên mạch phải có $R \Rightarrow X$ chứa $R$, với $R = k \cdot Z = 150\Omega$.

a) Trường hợp mạch có tính cảm kháng: $X$ gồm $R$ nt $L$, ta có:
$$Z^2 = R^2 + (Z_L + Z_{L_0} - Z_{C_0})^2 \Rightarrow Z_L = \sqrt{Z^2 - R^2} + (Z_{C_0} - Z_{L_0}) = 200 + 20 = 220\Omega \Rightarrow L = \frac{11}{5\pi}\text{ (H)}.$$

b) Trường hợp mạch có tính dung kháng: $X$ gồm $R$ nt $C$, ta có:
$$Z_C = \sqrt{Z^2 - R^2} - (Z_{C_0} - Z_{L_0}) = 180\Omega \Rightarrow C = \frac{10^{-3}}{18\pi}\text{ (F)}.$$

2) Góc lệch pha giữa $u$ và $i$ là $\varphi = \pm\arccos(0{,}6) \approx \pm 0{,}927\text{ (rad)}$. Độ lệch pha giữa $u_X$ và $u$ là $(\varphi_X \mp 0{,}927)$.

a) Khi $X$ gồm $R$ nt $L$: $Z_X = \sqrt{R^2 + Z_L^2} \approx 266{,}3\Omega \Rightarrow U_X = IZ_X \approx 213\text{V}$; $\operatorname{tg}\varphi_X = \dfrac{Z_L}{R} = \dfrac{220}{150} \Rightarrow \varphi_X \approx 0{,}972\text{ (rad)}$. Biểu thức: $u_X \approx 213\sqrt{2}\sin(100\pi t + 0{,}045)\text{ (V)}$.

b) Khi $X$ gồm $R$ nt $C$: $Z_X = \sqrt{R^2 + Z_C^2} \approx 234{,}3\Omega \Rightarrow U_X = IZ_X \approx 187{,}4\text{V}$; $\operatorname{tg}\varphi_X = -\dfrac{Z_C}{R} = -\dfrac{180}{150} \Rightarrow \varphi_X \approx -0{,}876\text{ (rad)}$. Biểu thức: $u_X \approx 187\sqrt{2}\sin(100\pi t + 0{,}051)\text{ (V)}$.

**Nhận xét.** Tòa soạn tuyên dương 15 bạn có lời giải đúng và gọn. — *MAI ANH*
