---
layout: thtt_article
title: "Giải bài kì trước (Các bài của Số 461)"
slug: 09-giai-bai-ky-truoc-461
section: "Giải bài kì trước"
author: "Nhiều tác giả"
issue: 465
month: "03"
year: 2016
magazine_pages: "18–26"
pages: [20, 21, 22, 23, 24, 25, 26, 27, 28]
lang: vi
permalink: /thtt/465/09-giai-bai-ky-truoc-461/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/465/photos/header-giai-bai-ky-truoc.webp' | relative_url }}" alt="Chuyên mục Giải bài kì trước">
</figure>

## Bài T1/461
Ký hiệu $1 \cdot 3 \cdot 5 \dots (2n - 1) = (2n - 1)!!$, $2 \cdot 4 \cdot 6 \dots (2n) = (2n)!!$. Chứng minh rằng số $A = (2013)!! + (2014)!!$ chia hết cho $2015$.

**Lời giải.**

*Cách 1.* Ta thấy $2015 = 5 \cdot 13 \cdot 31$. Số hạng $(2013)!!$ chứa các thừa số lẻ $5, 13, 31$ nên chứa tích $5 \cdot 13 \cdot 31 = 2015$, suy ra $(2013)!! = 2015k$ với $k$ là số nguyên dương. Số hạng $(2014)!!$ chứa các thừa số chẵn $10 = 5 \cdot 2$, $26 = 13 \cdot 2$, $62 = 31 \cdot 2$ nên chứa tích $5 \cdot 13 \cdot 31 = 2015$, suy ra $(2014)!! = 2015h$ với $h$ là số nguyên dương. Từ đó $A = (2013)!! + (2014)!! = 2015(k + h)$ chia hết cho $2015$.

*Cách 2.* Ta biến đổi

$$(2014)!! = 2 \cdot 4 \dots 2012 \cdot 2014 = (2015 - 2013)(2015 - 2011) \dots (2015 - 3)(2015 - 1) = 2015k - 1 \cdot 3 \dots 2011 \cdot 2013 = 2015k - (2013)!!$$

với $k$ là số nguyên dương, suy ra $A = (2013)!! + (2014)!! = 2015k$ chia hết cho $2015$. $\square$

*Nhận xét.* 1) Xét bài toán tổng quát: *Chứng minh rằng số $A = (2n - 1)!! + (2n)!!$ chia hết cho $2n + 1$.* Trong trường hợp số chia là hợp số thì sử dụng cách 1, còn khi số chia là số nguyên tố thì sử dụng cách 2 (của tác giả Đoàn Cát Nhơn). 2) Rất nhiều bạn ở Phú Thọ, Nghệ An, Hà Tĩnh, Quảng Ngãi, TP. Hồ Chí Minh, Cần Thơ đã giải đúng và gọn bài này.

*Việt Hải*

---

## Bài T2/461
Cho tam giác $ABC$ cân tại $A$ có $\widehat{A} = 3\widehat{B}$. Trên nửa mặt phẳng bờ $BC$, chứa điểm $A$, vẽ tia $Cy$ sao cho $\widehat{BCy} = 132^\circ$. Tia $Cy$ cắt tia phân giác $Bx$ của góc $B$ tại $D$. Tính số đo góc $ADB$.

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/465/figures/t2-461.svg' | relative_url }}" alt="Hình vẽ Bài T2/461">
</figure>

Từ giả thiết $\triangle ABC$ cân tại $A$ và $\widehat{A} = 3\widehat{B}$ suy ra $\widehat{B} = \widehat{C} = 36^\circ$. Trên tia $BA$ lấy điểm $E$ sao cho $BE = BC$ ($E$ nằm ngoài đoạn $AB$), khi đó $Bx$ là tia phân giác của $\widehat{ABC}$ đồng thời là trung trực của đoạn $EC$.

Tam giác $EBC$ cân tại $B$ có $\widehat{BEC} = \widehat{BCE} = \dfrac{180^\circ - 36^\circ}{2} = 72^\circ$, $\widehat{EAC} = \widehat{ABC} + \widehat{ACB} = 72^\circ \Rightarrow \triangle ACE$ cân tại $C$ nên $CA = CE$ $(1)$.

Ta lại có $\triangle DEC$ cân tại $D$, và $\widehat{ECD} = 132^\circ - 72^\circ = 60^\circ$ nên $\triangle DEC$ là tam giác đều $(2)$.

Từ $(1)$ và $(2)$ suy ra $\triangle CAD$ cân tại $C$, có $\widehat{ACD} = 132^\circ - 36^\circ = 96^\circ \Rightarrow \widehat{ADC} = \dfrac{180^\circ - 96^\circ}{2} = 42^\circ$.

Trong $\triangle BCD$ có $\widehat{BDC} = 180^\circ - 132^\circ - 18^\circ = 30^\circ$, suy ra $\widehat{ADB} = \widehat{ADC} - \widehat{BDC} = 42^\circ - 30^\circ = 12^\circ$.

Vậy $\widehat{ADB} = 12^\circ$. $\square$

*Nhận xét.* Bài toán tương đối quen thuộc và có nhiều cách giải; tất cả các bạn tham gia gửi bài (Hà Nội, Vĩnh Phúc, Phú Thọ, Hà Tĩnh, Quảng Ngãi) đều cho lời giải đúng.

*Nguyễn Xuân Bình*

---

## Bài T3/461
Giải phương trình

$$\frac{1}{\sqrt{x^2 + 3}} + \frac{1}{\sqrt{1 + 3x^2}} = \frac{2}{x + 1}.$$

**Lời giải.** ĐK: $x \ne -1$. PT tương đương với:

$$\frac{x+1}{\sqrt{x^2 + 3}} + \frac{x+1}{\sqrt{1 + 3x^2}} = 2.$$

Áp dụng BĐT Cauchy ta có:

$$\frac{1}{\sqrt{x^2+3}} = \sqrt{\frac{1}{2} \cdot \frac{2}{x^2+3}} \le \frac{1}{2}\left(\frac{1}{2} + \frac{2}{x^2+3}\right),$$

$$\frac{x}{\sqrt{x^2+3}} \le \frac{|x|}{\sqrt{x^2+3}} = \sqrt{\frac{x^2}{x^2+1} \cdot \frac{x^2+1}{x^2+3}} \le \frac{1}{2}\left(\frac{x^2}{x^2+1} + \frac{x^2+1}{x^2+3}\right)$$

$$\Rightarrow \frac{x+1}{\sqrt{x^2+3}} \le \frac{1}{2}\left(\frac{x^2}{x^2+1} + \frac{3}{2}\right) \quad (1);$$

$$\frac{1}{\sqrt{1+3x^2}} = \sqrt{\frac{1}{x^2+1} \cdot \frac{x^2+1}{1+3x^2}} \le \frac{1}{2}\left(\frac{1}{x^2+1} + \frac{x^2+1}{1+3x^2}\right),$$

$$\frac{x}{\sqrt{1+3x^2}} \le \frac{|x|}{\sqrt{1+3x^2}} = \sqrt{\frac{1}{2} \cdot \frac{2x^2}{1+3x^2}} \le \frac{1}{2}\left(\frac{1}{2} + \frac{2x^2}{1+3x^2}\right)$$

$$\Rightarrow \frac{x+1}{\sqrt{1+3x^2}} \le \frac{1}{2}\left(\frac{1}{x^2+1} + \frac{3}{2}\right) \quad (2).$$

Từ $(1)$ và $(2)$ suy ra

$$\frac{x+1}{\sqrt{x^2+3}} + \frac{x+1}{\sqrt{1+3x^2}} \le \frac{1}{2}\left(\frac{x^2}{x^2+1} + \frac{1}{x^2+1} + 3\right) = 2.$$

Đẳng thức xảy ra khi $x = 1$, thỏa mãn ĐK. Vậy PT đã cho có nghiệm duy nhất $x = 1$. $\square$

*Nhận xét.* 1) Bạn Đỗ Hoài Phương (THPT Quốc Oai, Hà Nội) đã phát hiện ra bài toán có ý tưởng giống bài T3/449. 2) Lời giải khác, ngắn gọn của bạn Nguyễn Đình Tuấn (THCS Lý Nhật Quang, Đô Lương, Nghệ An): Dễ nhận thấy để PT có nghiệm thì $x + 1 > 0$. Đặt $\dfrac{x+1}{\sqrt{x^2+3}} = a > 0$; $\dfrac{x+1}{\sqrt{1+3x^2}} = b > 0$ ta có:

$$a^2 + b^2 - 2 = \frac{(x+1)^2}{x^2+3} + \frac{(x+1)^2}{1+3x^2} - 2 = \frac{-2(x-1)^4}{(x^2+3)(1+3x^2)} \le 0 \Rightarrow a^2 + b^2 \le 2 \Rightarrow (a+b)^2 \le 2(a^2+b^2) \le 4 \Rightarrow 0 < a + b \le 2.$$

Đẳng thức xảy ra khi $x = 1$. Thử lại ta được $x = 1$ là nghiệm của PT. 3) Nhiều bạn ở Khánh Hòa, Bình Thuận, Thanh Hóa, Hải Phòng, Quảng Ngãi, Phú Thọ, Nghệ An được khen kì này.

*Nguyễn Anh Quân*

---

## Bài T4/461
Cho tam giác đều $ABC$ và $O$ là một điểm nằm trong tam giác. Gọi $M, N, P$ lần lượt là giao điểm của $AO, BO, CO$ với ba cạnh tam giác. Chứng minh rằng

a) $\dfrac{1}{AM} + \dfrac{1}{BN} + \dfrac{1}{CP} \le \dfrac{1}{3}\left(\dfrac{1}{OM} + \dfrac{1}{ON} + \dfrac{1}{OP}\right)$;

b) $\dfrac{1}{AM} + \dfrac{1}{BN} + \dfrac{1}{CP} \le \dfrac{2}{3}\left(\dfrac{1}{OA} + \dfrac{1}{OB} + \dfrac{1}{OC}\right)$.

**Lời giải.** *(Bạn đọc tự vẽ hình).* Đặt $S_{ABC} = S$, $S_{OBC} = x$, $S_{OCA} = y$, $S_{OAB} = z$. Không giảm tính tổng quát giả sử

$$OA \ge OB \ge OC \quad (1).$$

Từ $OA \ge OB$ suy ra hoặc $O$ thuộc trung trực của $AB$ hoặc $O$ và $B$ nằm cùng phía so với trung trực của $AB$, do đó $\widehat{OCA} \ge \widehat{OCB}$. Gọi $H, K$ lần lượt là hình chiếu của $O$ lên $BC, CA$, ta có $OH = OC \sin\widehat{OCB} \le OC \sin\widehat{OCA} = OK$. Suy ra $x \le y$. Tương tự, ta có

$$x \le y \le z \quad (2).$$

Mặt khác, từ $OA \ge OB \Rightarrow \widehat{OBA} \ge \widehat{OAB}$ $(3)$ $\Rightarrow \widehat{OBM} \le \widehat{OAN}$, suy ra $B$ nằm ngoài (hoặc trên) đường tròn $(AMN)$, và $A$ nằm trong (hoặc trên) đường tròn $(BMN)$, do đó $\widehat{OBA} \le \widehat{OMN}$ và $\widehat{OAB} \ge \widehat{ONM}$. Kết hợp với $(3)$ suy ra $\widehat{OMN} \ge \widehat{ONM} \Rightarrow OM \le ON$. Tương tự, ta có

$$OM \le ON \le OP \quad (4).$$

a) Ta có kết quả quen thuộc $\dfrac{OM}{AM} = \dfrac{x}{S}$, $\dfrac{ON}{BN} = \dfrac{y}{S}$, $\dfrac{OP}{CP} = \dfrac{z}{S}$, suy ra

$$\frac{1}{AM} + \frac{1}{BN} + \frac{1}{CP} = \frac{1}{S}\left(\frac{x}{OM} + \frac{y}{ON} + \frac{z}{OP}\right).$$

Từ $(2), (4)$, áp dụng BĐT Chebyshev, ta có

$$\frac{x}{OM} + \frac{y}{ON} + \frac{z}{OP} \le \frac{1}{3}(x + y + z)\left(\frac{1}{OM} + \frac{1}{ON} + \frac{1}{OP}\right).$$

Suy ra $\dfrac{1}{AM} + \dfrac{1}{BN} + \dfrac{1}{CP} \le \dfrac{1}{3}\left(\dfrac{1}{OM} + \dfrac{1}{ON} + \dfrac{1}{OP}\right)$. Đẳng thức xảy ra khi và chỉ khi $O$ là tâm $\triangle ABC$.

b) Ta có kết quả quen thuộc $\dfrac{OA}{AM} = \dfrac{y+z}{S}$, $\dfrac{OB}{BN} = \dfrac{z+x}{S}$, $\dfrac{OC}{CP} = \dfrac{x+y}{S}$. Suy ra

$$\frac{1}{AM} + \frac{1}{BN} + \frac{1}{CP} = \frac{1}{S}\left(\frac{y+z}{OA} + \frac{z+x}{OB} + \frac{x+y}{OC}\right).$$

Từ $(1), (2)$, áp dụng BĐT Chebyshev ta có

$$\frac{y+z}{OA} + \frac{z+x}{OB} + \frac{x+y}{OC} \le \frac{2}{3}(x + y + z)\left(\frac{1}{OA} + \frac{1}{OB} + \frac{1}{OC}\right).$$

Vậy $\dfrac{1}{AM} + \dfrac{1}{BN} + \dfrac{1}{CP} \le \dfrac{2}{3}\left(\dfrac{1}{OA} + \dfrac{1}{OB} + \dfrac{1}{OC}\right)$. Đẳng thức xảy ra khi và chỉ khi $O$ là tâm $\triangle ABC$. $\square$

*Nhận xét.* Không có bạn nào cho lời giải đúng bài toán trên.

*Nguyễn Thanh Hồng*

---

## Bài T5/461
Giải hệ phương trình

$$\begin{cases} \sqrt[3]{9(x\sqrt{x} + y^3 + z^3)} = x + y + z & (1) \\ x^2 + \sqrt{y} = 2z & (2) \\ \sqrt{y} + z^2 = \sqrt{1 - x} + 2 & (3). \end{cases}$$

**Lời giải.** Trước hết, ta chứng minh bất đẳng thức: Với $a, b, c$ là các số không âm luôn có

$$(a + b + c)^3 \le 9(a^3 + b^3 + c^3) \quad (*),$$

đẳng thức xảy ra khi và chỉ khi $a = b = c$. Thật vậy, ta có $(a + b + c)^3 = a^3 + b^3 + c^3 + 3(a + b)(b + c)(c + a)$. Mà $(a + b)^3 + (b + c)^3 + (c + a)^3 \ge 3\sqrt[3]{(a+b)^3(b+c)^3(c+a)^3} = 3(a+b)(b+c)(c+a)$ (BĐT Cauchy) nên $(a + b + c)^3 \le a^3 + b^3 + c^3 + (a + b)^3 + (b + c)^3 + (c + a)^3$.

Lại có $4(a^3 + b^3) - (a + b)^3 = 3[a^3 + b^3 - ab(a + b)] = 3(a + b)(a - b)^2 \ge 0$, suy ra $4(a^3 + b^3) \ge (a + b)^3$; tương tự $4(b^3 + c^3) \ge (b + c)^3$; $4(c^3 + a^3) \ge (c + a)^3$. Do đó $(a + b + c)^3 \le 9(a^3 + b^3 + c^3)$. Đẳng thức ở $(*)$ xảy ra khi và chỉ khi $a = b = c$.

Trở về bài T5/461. ĐKXĐ: $0 \le x \le 1; y \ge 0$. Từ PT $(2)$ suy ra $z \ge 0$. Do $0 \le x \le 1$ nên $\sqrt{x} \le x \Leftrightarrow x\sqrt{x} = (\sqrt{x})^3 \ge x^3$. Áp dụng BĐT $(*)$ cho ba số không âm $x, y, z$ ta có

$$9(x\sqrt{x} + y^3 + z^3) \ge 9(x^3 + y^3 + z^3) \ge (x + y + z)^3,$$

suy ra $\sqrt[3]{9(x\sqrt{x} + y^3 + z^3)} \ge x + y + z$.

Do đó, từ PT $(1)$ suy ra đẳng thức xảy ra nên

$$\begin{cases} x = y = z \\ \sqrt{x} = x \end{cases} \Leftrightarrow \left[\begin{aligned} x = y = z = 0 \\ x = y = z = 1. \end{aligned}\right.$$

Với $x = y = z = 0$ không nghiệm đúng PT $(3)$ nên loại. Với $x = y = z = 1$ nghiệm đúng cả PT $(2)$ và $(3)$. Vậy hệ phương trình có nghiệm duy nhất $(x; y; z) = (1; 1; 1)$. $\square$

*Nhận xét.* Các bạn tham gia đều vận dụng bất đẳng thức $(*)$ để giải, tuy nhiên một số bạn đã không chứng minh BĐT $(*)$ là chưa đạt yêu cầu. Tuyên dương các bạn có lời giải tốt ở Vĩnh Phúc, Phú Thọ, Nghệ An, Thanh Hóa.

*Phạm Thị Bạch Ngọc*

---

## Bài T6/461
Giải phương trình:

$$(x + 1)(x + 2)(x + 3) = \frac{720}{(x + 4)(x + 5)(x + 6)}.$$

**Lời giải.** ĐK: $x \notin \{-6, -5, -4\}$.

Khi đó phương trình đã cho tương đương với phương trình:

$$\begin{aligned}
0 &= \big((x+1)(x+6)\big)\big((x+2)(x+5)\big)\big((x+3)(x+4)\big) - 720 \\
&= (x^2 + 7x + 6)(x^2 + 7x + 10)(x^2 + 7x + 12) - 720 \\
&= y(y + 4)(y + 6) - 720 \qquad (y = x^2 + 7x + 6) \\
&= y^3 + 10y^2 + 24y - 720 \\
&= (y^3 - 6y^2) + (16y^2 - 96y) + (120y - 720) \\
&= (y - 6)(y^2 + 16y + 120) \\
&= x(x + 7)\big((y + 8)^2 + 56\big) \Leftrightarrow x \in \{-7, 0\}.
\end{aligned}$$

Vậy phương trình đã cho có hai nghiệm $x = -7; x = 0$. $\square$

*Nhận xét.* Đây là bài toán đơn giản; nhiều bạn lớp 7, lớp 8 ở Phú Thọ, Vĩnh Phúc, Hà Nội, Hải Dương, Nghệ An, Phú Yên có lời giải đúng.

*Nguyễn Minh Đức*

---

## Bài T7/461
Xác định số nghiệm của mỗi phương trình sau:

a) $\sin x = \dfrac{x}{1964} \quad (1)$;

b) $\sin x = \log_{100} x \quad (2)$.

**Lời giải.**

a) Nhận xét: $x = 0$ là nghiệm của $(1)$. Nếu $x_0$ là nghiệm của $(1)$ thì $-x_0$ cũng là nghiệm của $(1)$ $\Rightarrow$ số nghiệm âm của $(1)$ bằng số các nghiệm dương (nếu có) $\Rightarrow$ ta chỉ cần tìm số các nghiệm dương. Số nghiệm của $(1)$ chính là số giao điểm của đồ thị $y = \sin x$ và đường thẳng $y = \dfrac{x}{1964}$. Ta có: $x = 1964\sin x \le 1964 \Rightarrow$ nghiệm lớn nhất của $(1)$ không vượt quá $1964$.

Ta chia trục $Ox$, từ $0$ đến $1964$ thành các khoảng bằng nhau, độ dài mỗi khoảng là $2\pi$ (trừ khoảng cuối có độ dài ngắn hơn). Ta được $312$ khoảng, mỗi khoảng độ dài $2\pi$, và khoảng cuối có độ dài $1964 - 312 \cdot 2\pi > 3{,}64 > \pi$. Dựa vào tính chất đồ thị hàm $y = \dfrac{x}{1964}$ và $y = \sin x$ trên khoảng $(0; 1964)$ ta xác định được số nghiệm của $(1)$ như sau:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/465/figures/t7-461-a.svg' | relative_url }}" alt="Đồ thị y = sin x và y = x/1964 trong Bài T7/461a">
</figure>

- Trên khoảng đầu $(0; 2\pi)$ thì $(1)$ có $1$ nghiệm dương.
- Trên mỗi khoảng tiếp theo (trừ khoảng cuối), $(1)$ có $2$ nghiệm dương.
- Trên khoảng cuối $(312 \cdot 2\pi; 1964)$, vì khoảng này có độ dài lớn hơn $\pi$ nên khoảng này "chứa" đủ phần đồ thị $y = \sin x$ nằm trên $Ox$ ($\sin x > 0$) nên trên khoảng này $(1)$ cũng có $2$ nghiệm dương. Suy ra số nghiệm dương của $(1)$ là: $1 + 311 \cdot 2 + 2 = 625$.

Vậy $(1)$ có tất cả: $1 + 625 \cdot 2 = 1251$ nghiệm.

b) ĐK: $x > 0$. Ta có: $\log_{100} x = \sin x \le 1 \Rightarrow x \le 100$. Tương tự câu a), ta cũng chia trục $Ox$, từ $0$ đến $100$ thành $16$ khoảng, gồm $15$ khoảng có độ dài bằng nhau và bằng $2\pi$, khoảng $16$ có độ dài $100 - 15 \cdot 2\pi > 5{,}75 > \pi$. Từ đồ thị hàm $y = \log_{100} x$ và đồ thị hàm $y = \sin x$ trên khoảng $(0; 100)$ ta xác định được số nghiệm của $(2)$ như sau:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/465/figures/t7-461-b.svg' | relative_url }}" alt="Đồ thị y = sin x và y = log_100 x trong Bài T7/461b">
</figure>

- Trên khoảng đầu $(0; 2\pi)$ thì $(2)$ có $1$ nghiệm dương.
- Trên mỗi khoảng tiếp theo (trừ khoảng cuối), chẳng hạn trên khoảng $(k2\pi; (k+1)2\pi)$, $k = 1, 2, \dots, 14$ ta có: với $x = \dfrac{\pi}{2} + k2\pi \Rightarrow \sin x = 1 > \log_{100} x$, với $x = \pi + k2\pi \Rightarrow \sin x = 0 < \log_{100} x$. Vậy trên mỗi khoảng này $(2)$ có $2$ nghiệm.
- Trên khoảng cuối $(15 \cdot 2\pi; 100)$, khoảng này có độ dài lớn hơn $\pi$ nên khoảng này "chứa" đủ phần đồ thị $y = \sin x$ nằm trên $Ox$ nên trên khoảng này $(2)$ cũng có $2$ nghiệm. Vậy $(2)$ có tất cả: $1 + 14 \cdot 2 + 2 = 31$ nghiệm. $\square$

*Nhận xét.* Bài toán này tương tự một bài trong đề thi Olympic Moscow (Nga) năm 1941. Bài toán không khó nhưng có lẽ "lạ" nên đã không có bạn nào tham gia giải.

*Trần Hữu Nam*

---

## Bài T8/461
Cho tam giác $ABC$ nội tiếp đường tròn $(O)$. Các tia phân giác của các góc $A, B, C$ lần lượt cắt đường tròn tại các điểm $D, E, F$. Ký hiệu $h_a, h_b, h_c, S$ thứ tự là độ dài các đường cao kẻ từ $A, B, C$ và diện tích của tam giác $ABC$. Chứng minh rằng:

$$AD \cdot h_a + BE \cdot h_b + CF \cdot h_c \ge 4\sqrt{3}S.$$

**Lời giải.** Đặt $BC = a, CA = b, AB = c$ và $p = \dfrac{1}{2}(a + b + c)$. Áp dụng định lý côsin cho $\triangle ABC$ ta có

$$\cos A = \frac{b^2 + c^2 - a^2}{2bc}, \quad \text{suy ra} \quad 2\cos^2\frac{A}{2} = 1 + \frac{b^2 + c^2 - a^2}{2bc} = \frac{(b+c+a)(b+c-a)}{2bc} = \frac{2p(p-a)}{bc} \quad (1).$$

Theo định lý Ptolemy: $AD \cdot BC = AB \cdot CD + AC \cdot BD \Rightarrow AD = \dfrac{(b+c)CD}{a} = \dfrac{b+c}{2\cos\frac{A}{2}}$ $(2)$.

Từ $(1)$ và $(2)$ suy ra $AD = \dfrac{(b+c)\sqrt{bc}}{2\sqrt{p(p-a)}}$. Lại vì $h_a = \dfrac{2\sqrt{p(p-a)(p-b)(p-c)}}{a}$ (công thức Héron), nên

$$AD \cdot h_a = \frac{(b+c)\sqrt{bc(p-b)(p-c)}}{a}.$$

Tương tự $BE \cdot h_b = \dfrac{(a+c)\sqrt{ac(p-a)(p-c)}}{b}$; $CF \cdot h_c = \dfrac{(a+b)\sqrt{ab(p-a)(p-b)}}{c}$.

Do đó

$$\mathscr{P} = (AD \cdot h_a)(BE \cdot h_b)(CF \cdot h_c) = (a+b)(b+c)(c+a)(p-a)(p-b)(p-c) = \frac{(a+b)(b+c)(c+a)S^2}{p}.$$

Sử dụng BĐT Cauchy cho hai số dương, ta được $(a+b)(b+c)(c+a) \ge 8abc$, suy ra $\mathscr{P} \ge \dfrac{8abc \cdot S^2}{p} = 32S^3 \cdot \dfrac{R}{p}$ (với $R$ là bán kính đường tròn ngoại tiếp $\triangle ABC$).

Lại có $p = R(\sin A + \sin B + \sin C) \le \dfrac{3\sqrt{3}R}{2} \Rightarrow \dfrac{R}{p} \ge \dfrac{2}{3\sqrt{3}}$. Vậy $\mathscr{P} \ge 32S^3 \cdot \dfrac{2}{3\sqrt{3}} = \dfrac{64S^3}{3\sqrt{3}}$.

Áp dụng BĐT Cauchy cho ba số dương thu được

$$AD \cdot h_a + BE \cdot h_b + CF \cdot h_c \ge 3\sqrt[3]{AD \cdot h_a \cdot BE \cdot h_b \cdot CF \cdot h_c} \ge 3\sqrt[3]{\frac{64S^3}{3\sqrt{3}}} = 4\sqrt{3}S.$$

Đẳng thức xảy ra khi và chỉ khi $\triangle ABC$ đều. $\square$

*Nhận xét.* Tất cả các lời giải gửi về Tòa soạn đều đúng; nhiều bạn ở Hà Nội, Vĩnh Phúc, Bắc Ninh, Hưng Yên, Nam Định, Nghệ An, Thừa Thiên Huế, Quảng Nam, Phú Yên, Đắk Lắk, Long An, Bình Phước, TP. Hồ Chí Minh, Vĩnh Long có lời giải gọn.

*Hồ Quang Vinh*

---

## Bài T9/461
Cho các số thực $a, b, c, d$ thỏa mãn $a^2 + b^2 + c^2 + d^2 = 1$. Tìm giá trị lớn nhất và giá trị nhỏ nhất của

$$P = ab + ac + ad + bc + bd + 3cd.$$

**Lời giải.**

- **Tìm $\max P$:** Áp dụng bất đẳng thức quen thuộc $2ab \le a^2 + b^2$, với $x$ là số thực dương bất kì, ta có:
  $$\begin{aligned}
  2xP &= (2ab)x + 2a(xc) + 2a(xd) + 2b(xc) + 2b(xd) + (2cd)(3x) \\
  &\le (a^2 + b^2)x + a^2 + (xc)^2 + a^2 + (xd)^2 + b^2 + (xc)^2 + b^2 + (xd)^2 + (c^2 + d^2)(3x) \\
  &\Rightarrow 2xP \le (x + 2)(a^2 + b^2) + (2x^2 + 3x)(c^2 + d^2).
  \end{aligned}$$
  Chọn $x > 0$ sao cho $x + 2 = 2x^2 + 3x \Leftrightarrow x^2 + x - 1 = 0 \Leftrightarrow x = \dfrac{\sqrt{5} - 1}{2}$. Ta được
  $$2xP \le (x + 2)(a^2 + b^2 + c^2 + d^2) = x + 2 \Rightarrow P \le \frac{x + 2}{2x} = \frac{2 + \sqrt{5}}{2}.$$
  Dấu bằng xảy ra khi và chỉ khi
  $$\begin{cases} a = b = xc = xd \\ x = \dfrac{\sqrt{5}-1}{2} \\ a^2 + b^2 + c^2 + d^2 = 1 \end{cases} \Leftrightarrow \begin{cases} a^2 = b^2 = \dfrac{5 - \sqrt{5}}{20} \\ c^2 = d^2 = \dfrac{5 + \sqrt{5}}{20}. \end{cases}$$
  Vậy $\max P = \dfrac{2 + \sqrt{5}}{2}$ khi $\begin{cases} a = b = \sqrt{\dfrac{5-\sqrt{5}}{20}} \\ c = d = \sqrt{\dfrac{5+\sqrt{5}}{20}} \end{cases}$ hoặc $\begin{cases} a = b = -\sqrt{\dfrac{5-\sqrt{5}}{20}} \\ c = d = -\sqrt{\dfrac{5+\sqrt{5}}{20}}. \end{cases}$

- **Tìm $\min P$:** Ta có $(a + b + c + d)^2 \ge 0 \Rightarrow 1 + 2(ab + ac + ad + bc + bd + cd) \ge 0 \Rightarrow ab + ac + ad + bc + bd + cd \ge -\dfrac{1}{2} \Rightarrow P \ge -\dfrac{1}{2} + 2cd$.

  Lại có $(c + d)^2 + a^2 + b^2 \ge 0 \Rightarrow 2cd \ge -(a^2 + b^2 + c^2 + d^2) = -1$. Do đó $P \ge -\dfrac{1}{2} + 2cd \ge -\dfrac{3}{2}$.

  Dấu đẳng thức xảy ra khi và chỉ khi $a = b = 0; c = -d, c^2 + d^2 = 1$.

  Vậy $\min P = -\dfrac{3}{2}$, đạt được khi $a = b = 0; c = \dfrac{1}{\sqrt{2}}; d = -\dfrac{1}{\sqrt{2}}$ hoặc $a = b = 0; c = -\dfrac{1}{\sqrt{2}}; d = \dfrac{1}{\sqrt{2}}$. $\square$

*Nhận xét.* Việc tìm $\min P$ đơn giản, hầu hết các bạn gửi bài làm đúng. Để tìm $\max P$, có thể đặt $t = c^2 + d^2$ và chứng minh $P \le f(t)$ với $f(t) = t + 2\sqrt{t(1 - t)} + \dfrac{1}{2}$, $t \in [0; 1]$ rồi khảo sát hàm số $f(t)$. Nhiều bạn ở Hà Nội, Nghệ An, Hà Tĩnh, Quảng Ngãi, Quảng Bình, Thừa Thiên – Huế có bài giải tốt.

*Nguyễn Anh Dũng*

---

## Bài T10/461
Cho $k \ge 1$ và các số dương $x, y$. Chứng minh rằng với mọi số nguyên dương $n \ge 2$ ta có bất đẳng thức

$$\sqrt{xy} \le \sqrt[n]{\frac{x^n + y^n + k\left[(x + y)^n - x^n - y^n\right]}{2 + k(2^n - 2)}} \le \frac{x + y}{2}.$$

**Lời giải** *(Theo đa số các bạn).* Nhận xét rằng với các số dương $x, y$ ta luôn có bất đẳng thức $\left(\dfrac{x+y}{2}\right)^n \le \dfrac{x^n + y^n}{2}$, $\forall n \in \mathbb{N}^*$. (Dễ dàng chứng minh bằng quy nạp dựa vào đẳng thức $\dfrac{x^n + y^n}{2} \cdot \dfrac{x + y}{2} = \dfrac{x^{n+1} + y^{n+1}}{2} - \dfrac{(x - y)(x^n - y^n)}{4}$.)

Vậy nên

$$\sqrt[n]{\frac{x^n + y^n + k\left[(x + y)^n - x^n - y^n\right]}{2 + k(2^n - 2)}} = \sqrt[n]{\frac{k(x+y)^n - (k-1)(x^n+y^n)}{2 + k(2^n - 2)}} \le \sqrt[n]{\frac{k(x+y)^n - 2(k-1)\left(\frac{x+y}{2}\right)^n}{2 + k(2^n - 2)}} = \frac{x + y}{2}.$$

Mặt khác, từ khai triển nhị thức Newton, ta thu được

$$(x + y)^n - x^n - y^n = \frac{1}{2}\sum_{i=1}^{n-1}\left(C_n^i x^i y^{n-i} + C_n^{n-i} x^{n-i} y^i\right) = \frac{1}{2}\sum_{i=1}^{n-1} C_n^i (x^i y^{n-i} + x^{n-i} y^i) \ge \frac{1}{2}\sum_{i=1}^{n-1} C_n^i \cdot 2\sqrt{(xy)^n} = (2^n - 2)\sqrt{(xy)^n}.$$

Từ đây suy ra

$$\sqrt[n]{\frac{x^n + y^n + k\left[(x + y)^n - x^n - y^n\right]}{2 + k(2^n - 2)}} \ge \sqrt[n]{\frac{2\sqrt{(xy)^n} + k(2^n - 2)\sqrt{(xy)^n}}{2 + k(2^n - 2)}} = \sqrt{xy}.$$

Dấu đẳng thức xảy ra ở các vế khi và chỉ khi $x = y$. $\square$

*Nhận xét.* Đây là dạng bất đẳng thức cơ bản của đa thức đồng bậc đối xứng hai biến nên có nhiều bạn giải được. Một số bạn sử dụng phương pháp khảo sát tính đơn điệu của hàm $M_p(x, y) = \left(\dfrac{x^p + y^p}{2}\right)^{1/p}$ ($0 \ne p \in \mathbb{R}$, $\lim_{p \to 0} M_p(x, y) = \sqrt{xy}$) cũng cho lời giải ngắn gọn. Rất nhiều bạn trên cả nước có lời giải đúng.

*Nguyễn Văn Mậu*

---

## Bài T11/461
Cho $n$ số nguyên dương khác nhau. Mỗi cặp số được lấy từ $n$ số nguyên dương đã cho được gọi là tốt nếu tỷ số giữa hai số này là $2$ hoặc $3$. Hỏi khi cho $n = 2015^{2016}$ số nguyên dương khác nhau tùy ý thì số cặp số tốt lớn nhất bằng bao nhiêu?

**Lời giải** *(Của bạn Trần Nhật Quang, 11A2 Toán THPT chuyên KHTN, ĐHQG Hà Nội và bạn Trần Bá Khôi, 11T2, THPT chuyên ĐHSP Hà Nội).*

Ta giải bài toán tổng quát với $n$ là số chính phương $n = m^2$. Đặt $a_i = 2^{r_i} 3^{s_i} t_i$, $(t_i, 6) = 1$.

Ta thấy nếu $(a_i, a_j)$ là cặp tốt thì $t_i = t_j$ do đó số cặp tốt trong $n$ số $a_1, \dots, a_n$ không vượt quá số cặp tốt trong $n$ số $2^{r_1} 3^{s_1}, \dots, 2^{r_n} 3^{s_n}$.

Cặp $(2^{r_i} 3^{s_i}, 2^{r_j} 3^{s_j})$ là cặp tốt khi và chỉ khi

$$\begin{cases} r_i = r_j \\ |s_i - s_j| = 1 \end{cases} \quad \text{hoặc} \quad \begin{cases} s_i = s_j \\ |r_i - r_j| = 1. \end{cases}$$

Trên hệ trục tọa độ $Oxy$ xét $n$ điểm $A_i = (r_i, s_i)$. Như vậy cặp $(2^{r_i} 3^{s_i}, 2^{r_j} 3^{s_j})$ là cặp tốt khi và chỉ khi $A_i A_j = 1$ hay $A_i A_j$ là đoạn thẳng đơn vị.

Giả sử $n$ điểm $A_1, \dots, A_n$ nằm trên $k$ đường thẳng song song với trục $Ox$, kí hiệu là $d_1, d_2, \dots, d_k$. Gọi $m_l$ là số điểm $A_i$ ($i = 1, \dots, n$) nằm trên $d_l$ ($l = 1, \dots, k$) và $d_h$ là đường thẳng chứa nhiều điểm $A_i$ nhất. Khi đó

$$n = m_1 + m_2 + \dots + m_k \le k m_h \Rightarrow \frac{n}{k} \le m_h.$$

Ta có nhận xét sau:
1) Số đoạn thẳng đơn vị $A_i A_j$ trên đường thẳng $d_l$ không vượt quá $m_l - 1$.
2) Số đoạn thẳng đơn vị $A_i A_j$ song song với $Oy$ nằm giữa hai đường thẳng $d_l, d_{l+1}$ không vượt quá $\min\{m_l, m_{l+1}\}$.

Vì thế số đoạn thẳng đơn vị $A_i A_j$ không vượt quá

$$\sum_{l=1}^{k} (m_l - 1) + \sum_{l=1}^{k-1} \min\{m_l, m_{l+1}\} \le n - k + \sum_{l=1}^{h-1} m_l + \sum_{l=h}^{k-1} m_{l+1} = n - k + n - m_h = 2n - k - m_h \le 2n - k - \frac{n}{k} \le 2n - 2\sqrt{n} = 2m(m - 1).$$

Ta chỉ ra trường hợp có dấu đẳng thức. Xét $n = m^2$ số $\{2^i 3^j,\ 1 \le i \le m, 1 \le j \le m\}$. Dễ thấy có $m(m - 1)$ cặp có tỷ số bằng $3$: đó là các cặp $(2^i 3^j, 2^i 3^{j+1})$, ($1 \le i \le m, 1 \le j \le m - 1$) và $m(m - 1)$ cặp có tỷ số bằng $2$: đó là các cặp $(2^i 3^j, 2^{i+1} 3^j)$, ($1 \le i \le m - 1, 1 \le j \le m$).

Do vậy đáp số bài toán là $2m(m - 1)$ (với $m = 2015^{1008}$). $\square$

*Nhận xét.* Bài toán này chỉ có sáu bạn gửi lời giải. Ngoài hai bạn Quang và Khôi, hai bạn Nghiêm Văn Nghĩa (11A1, THPT Lạng Giang 3, Bắc Giang) và Hà Hữu Linh (11A1, THPT chuyên Vĩnh Phúc) cũng có lời giải đúng tuy chưa thật chặt chẽ và ngắn gọn.

*Đặng Hùng Thắng*

---

## Bài T12/461
Cho tam giác $ABC$. Gọi $E, F$ tương ứng là hình chiếu của $B, C$ trên $AC, AB$; $T$ là hình chiếu của $A$ trên $EF$ và $M, N$ lần lượt là trung điểm của $BE, CF$. Giả sử $TM, TN$ cắt $AB, AC$ tương ứng tại $P, Q$. Chứng minh rằng $EF$ đi qua trung điểm của $PQ$.

**Lời giải** *(Của bạn Nguyễn Thu Uyên, 10T2, THPT chuyên, ĐHSP Hà Nội).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/465/figures/t12-461.svg' | relative_url }}" alt="Hình vẽ Bài T12/461">
</figure>

Gọi $S$ là trung điểm của $PQ$. Lấy $K, L$ thuộc $EF$ sao cho $BK \parallel MT$; $CL \parallel NT$. Gọi $D$ là hình chiếu của $A$ trên $BC$. Vì $M, N$ theo thứ tự là trung điểm của $BE, CF$ và $BK \parallel MT; CL \parallel NT$ nên, theo định lí Thales và tính chất của dãy tỉ số bằng nhau, ta có

$$\frac{\overline{TK}}{\overline{TE}} = \frac{\overline{MB}}{\overline{ME}} = -1 = \frac{\overline{NF}}{\overline{NC}} = \frac{\overline{TF}}{\overline{TL}} = \frac{\overline{TK} - \overline{TF}}{\overline{TE} - \overline{TL}} = \frac{\overline{FK}}{\overline{LE}}.$$

Do đó $\overline{EL} = \overline{FK}$ $(1)$.

Vì $E, F$ theo thứ tự là hình chiếu của $B, C$ trên $AC, AB$ nên $B, C, E, F$ cùng thuộc một đường tròn. Do đó $\triangle AEF \sim \triangle ABC$. Kết hợp với $AT \perp EF; AD \perp BC$, suy ra $\dfrac{\overline{ET}}{\overline{FT}} = \dfrac{\overline{BD}}{\overline{CD}}$ $(2)$.

Vì $AD \perp BC; BE \perp CA; CF \perp AB$ nên $AD, BE, CF$ đồng quy. Do đó, theo định lí Ceva, $\dfrac{\overline{DB}}{\overline{DC}} \cdot \dfrac{\overline{EC}}{\overline{EA}} \cdot \dfrac{\overline{FA}}{\overline{FB}} = -1$ $(3)$.

Vậy

$$\begin{aligned}
\frac{\overline{SP}}{\overline{SQ}} \cdot \frac{\overline{EQ}}{\overline{EA}} \cdot \frac{\overline{FA}}{\overline{FP}} &= (-1) \cdot \frac{\overline{EQ}}{\overline{EA}} \cdot \frac{\overline{FA}}{\overline{FP}} \qquad (\text{vì } S \text{ là trung điểm của } PQ) \\
&= -\frac{\overline{EQ}}{\overline{EC}} \cdot \frac{\overline{EC}}{\overline{EA}} \cdot \frac{\overline{FA}}{\overline{FB}} \cdot \frac{\overline{FB}}{\overline{FP}} = -\frac{\overline{ET}}{\overline{EL}} \cdot \frac{\overline{EC}}{\overline{EA}} \cdot \frac{\overline{FA}}{\overline{FB}} \cdot \frac{\overline{FK}}{\overline{FT}} \qquad (\text{vì } QT \parallel CL;\ PT \parallel BK) \\
&= -\frac{\overline{ET}}{\overline{FT}} \cdot \frac{\overline{EC}}{\overline{EA}} \cdot \frac{\overline{FA}}{\overline{FB}} \quad (\text{vì } (1)) = -\frac{\overline{BD}}{\overline{CD}} \cdot \frac{\overline{EC}}{\overline{EA}} \cdot \frac{\overline{FA}}{\overline{FB}} \quad (\text{vì } (2)) \\
&= -\frac{\overline{DB}}{\overline{DC}} \cdot \frac{\overline{EC}}{\overline{EA}} \cdot \frac{\overline{FA}}{\overline{FB}} = -(-1) \quad (\text{vì } (3)) = 1.
\end{aligned}$$

Từ đó, áp dụng định lí Menelaus cho $\triangle APQ$, suy ra $S, E, F$ thẳng hàng (đpcm). $\square$

*Nhận xét.* 1) Bài toán này không khó, khá nhiều bạn tham gia giải, tuy nhiên ngoài bạn Thu Uyên, chỉ có 5 bạn (ở Thái Bình, Nam Định, Long An, Quảng Bình, Thừa Thiên Huế) có ý thức khắc phục tình trạng phép chứng minh phụ thuộc hình vẽ. 2) Một vài bạn đề xuất bài toán tổng quát sau: *Cho tam giác $ABC$ và các điểm $D, E, F$ thứ tự thuộc $BC, CA, AB$ sao cho $AD, BE, CF$ đồng quy. Điểm $T$ thuộc $EF$ sao cho $\dfrac{\overline{TE}}{\overline{TF}} = \dfrac{\overline{DB}}{\overline{DC}}$; $M, N$ theo thứ tự là trung điểm của $BE, CF$; $P, Q$ thứ tự là giao điểm của $TM, TN$ và $AB, AC$. Chứng minh rằng $EF$ đi qua trung điểm của $PQ$.*

*Nguyễn Minh Hà*

---

## Bài L1/461
Một mạch điện xoay chiều có sơ đồ như hình vẽ. Trong đó $R_1 = R_2 = R_3 = R$. Cuộn dây có điện trở không đáng kể. Độ tự cảm $L$ của cuộn dây và điện dung $C$ của tụ điện được chọn sao cho $LC\omega^2 = 1$. Với $\omega$ là tần số góc của dòng điện xoay chiều. Với giá trị nào của $R$ thì cường độ dòng điện trong mạch chính nhỏ hơn cường độ dòng điện qua mỗi nhánh $n$ lần (giá trị hiệu dụng)? Tính tổng trở đoạn $AB$ và công suất tiêu thụ toàn đoạn mạch trong trường hợp đó. Cho $U_{AB} = U$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/465/figures/l1-461-mach.svg' | relative_url }}" alt="Sơ đồ mạch điện Bài L1/461">
</figure>

**Lời giải.** Theo giả thiết ta có: $R_1 = R_2 = R_3 = R$.

$$LC\omega^2 = 1 \Rightarrow L\omega = \frac{1}{C\omega} \Rightarrow Z_L = Z_C.$$

Gọi $I, I_1, I_2$ là cường độ hiệu dụng qua $R_1, R_2, R_3$.

$$Z_1 = \sqrt{R^2 + Z_C^2}; \quad Z_2 = \sqrt{R^2 + Z_L^2}; \quad Z_3 = Z_2 \Rightarrow I_1 = I_2.$$

Mặt khác: $\begin{cases} \tan\varphi_1 = \dfrac{Z_C}{R} \\ \tan\varphi_2 = -\dfrac{Z_L}{R} \end{cases} \Rightarrow \varphi_1 = -\varphi_2$ (góc lệch pha so với $U_{AB}$) $\Rightarrow I = 2I_1 \cos\varphi_1 = 2I_2 \cos\varphi_2$.

Giản đồ vectơ quay:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/465/figures/l1-461-vector.svg' | relative_url }}" alt="Giản đồ vectơ quay Bài L1/461">
</figure>

$$I = \frac{2n I R}{\sqrt{R^2 + Z_C^2}} \Rightarrow R = \frac{\sqrt{R^2 + Z_C^2}}{2n} \Rightarrow R = \frac{1}{\omega C \sqrt{4n^2 - 1}} \quad \text{hoặc} \quad R = \frac{\omega L}{\sqrt{4n^2 - 1}}.$$

Tổng trở đoạn $AB$:

$$Z_{AB} = \frac{U_{AB}}{I} = \frac{Z_1 I_1}{I}, \quad \text{với } \begin{cases} Z_1 = \sqrt{R^2 + Z_C^2} \\ \dfrac{I_1}{I} = \dfrac{1}{2\cos\varphi_1} = \dfrac{1}{2\dfrac{R}{\sqrt{R^2 + Z_C^2}}} \end{cases}$$

$$Z_{AB} = \frac{R^2 + Z_C^2}{2R} \Rightarrow Z_{AB} = \frac{R^2 + \dfrac{1}{\omega^2 C^2}}{2R} = \frac{R^2 + \omega^2 L^2}{2R}.$$

Công suất tiêu thụ trong mạch:

$$\mathscr{P} = R I^2 + R I_1^2 + R I_2^2 = R(I^2 + 2I_1^2) = R\left(\frac{I_1^2}{n^2} + 2I_1^2\right) = R I_1^2 \left(\frac{1}{n^2} + 2\right) = \frac{R U_{AB}^2}{R^2 + L^2\omega^2}\left(\frac{1}{n^2} + 2\right). \quad \square$$

*Nhận xét.* Chúc mừng hai bạn có lời giải đúng: Trần Hữu Hoàng (11A1 Lý, THPT chuyên KHTN, ĐHQG Hà Nội) và Ngô Văn Khoa (12A2, THPT Bắc Đông Quan, H. Đông Hưng, Thái Bình).

*Đinh Thị Thái Quỳnh*

---

## Bài L2/461
Một vật được treo vào dây tại một điểm cố định, thực hiện một chuyển động tròn đều xuất phát từ $S$. Tại $M$ – góc quay $\theta$ dây đột ngột bị đứt. Xác định li độ $x$ của điểm vật rơi đối với gốc tọa độ theo $\theta$. Các dữ liệu khác cho trong hình vẽ. Giả thiết dây mảnh, không giãn, khối lượng không đáng kể và $h > r$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/465/figures/l2-461.svg' | relative_url }}" alt="Hình vẽ Bài L2/461 — Chuyển động tròn và quỹ đạo rơi">
</figure>

**Lời giải.** Gọi $\alpha$ là góc mà bán kính $OM$ lập với phương thẳng đứng. Đây chính là góc mà vận tốc của vật lập với phương ngang tại $M$. Kí hiệu $C$ là điểm vật chạm đất. Phương trình chuyển động của vật theo hai phương sau khi dây đứt:

$$x = r\sin\alpha + v\cos\alpha \cdot t \quad (1)$$

$$y = (h - r\cos\alpha) + v\sin\alpha \cdot t - \frac{gt^2}{2} \quad (2)$$

*(Lưu ý: trong bản in gốc viết $x = r\cos\alpha + v\cos\alpha \cdot t$ và $y = (h - r\sin\alpha) + v\sin\alpha \cdot t - \dfrac{gt^2}{2}$, sau đó rút $x$ theo $\alpha$ rồi thay $\alpha = \theta - \pi/2$.)*

Từ $(1)$ và $(2)$ cho $y = 0$ và khử $t$ ta được:

$$x = r\sin\alpha + v\cos\alpha\left(\frac{v\sin\alpha}{g} + \frac{\sqrt{v^2\sin^2\alpha + 2gh - 2rg\cos\alpha}}{g}\right) \quad (3).$$

Mà $\alpha = \theta - \pi/2$ nên $\sin\alpha = -\cos\theta$ (bản in viết $\sin\alpha = \cos\theta, \cos\alpha = -\sin\theta$), thay vào $(3)$ theo bản in ta được:

$$x = r\cos\theta - v\sin\theta\left(\frac{v\cos\theta}{g} + \frac{\sqrt{v^2\cos^2\theta + 2gh - 2rg\sin\theta}}{g}\right).$$

*Nhận xét.* Các bạn có lời giải đúng ở Hà Nội, Hưng Yên, Nam Định, Bến Tre.

*Nguyễn Xuân Quang*
