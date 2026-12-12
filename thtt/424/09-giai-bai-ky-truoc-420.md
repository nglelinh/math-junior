---
layout: thtt_article
title: "Giải bài kì trước (Các bài của số 420) & Đọc lại cho đúng"
slug: "09-giai-bai-ky-truoc-420"
section: "Giải bài kì trước"
author: "Việt Hải, Nguyễn Xuân Bình, Trần Hữu Nam, Phạm Thị Bạch Ngọc, Thanh Thanh, Nguyễn Anh Dũng, Nguyễn Thanh Hồng, Hồ Quang Vinh, Nguyễn Minh Đức, Nguyễn Văn Mậu, Đặng Hùng Thắng, Nguyễn Minh Hà, Nguyễn Xuân Quang, Nguyễn Văn Thuận"
issue: 424
month: "10"
year: 2012
magazine_pages: "18–27"
pages: "18–27"
lang: vi
permalink: /thtt/424/09-giai-bai-ky-truoc-420/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/424/photos/header-gbkt.webp' | relative_url }}" alt="Giải bài kỳ trước">
</figure>

## Bài T1/420

**Đề bài.** *Tìm các giá trị nguyên của biểu thức $f(x; y) = \dfrac{x^2 + x + 2}{xy - 1}$, trong đó $x, y$ là các số nguyên dương.*

**Lời giải.** Điều kiện để biểu thức $f(x; y)$ có nghĩa là $xy \neq 1$. Xét các trường hợp sau:

1) Với $x = 1$ và $y \ge 2$ thì $f(1; y) = \dfrac{4}{y - 1}$. Để $f(1; y)$ nguyên thì $y - 1$ phải là ước số của $4$, hay $y$ có thể là $2, 3, 5$. Ta có $f(1; 2) = 4,\; f(1; 3) = 2,\; f(1; 5) = 1$.

2) Với $y = 1$ và $x \ge 2$ thì

$$f(x; 1) = \frac{x^2 + x + 2}{x - 1} = x + 2 + \frac{4}{x - 1}.$$

Để $f(x; 1)$ nguyên thì $x - 1$ phải là ước số nguyên dương của $4$, hay $x$ có thể là $2, 3, 5$. Ta có $f(2; 1) = 8,\; f(3; 1) = 7,\; f(5; 1) = 8$.

3) Với $x \ge 2$ và $y \ge 2$ thì

$$y \cdot f(x; y) = \frac{x^2y + xy + 2y}{xy - 1} = x + 1 + \frac{2y + x + 1}{xy - 1}.$$

Để $f(x; y)$ nguyên thì $\dfrac{2y + x + 1}{xy - 1} = k$ là số nguyên dương (do $xy - 1 \ge 3$).
- Nếu $k = 1$ thì $2y + x + 1 = xy - 1 \Leftrightarrow xy - 2y - (x - 2) = 4 \Leftrightarrow (x - 2)(y - 1) = 4$. Ta có $f(3; 5) = 1,\; f(4; 3) = 2,\; f(6; 2) = 4$.
- Nếu $k \ge 2$ thì $2y + x + 1 \ge 2xy - 2 \Leftrightarrow 2xy - 2y - (x - 1) \le 4 \Leftrightarrow (x - 1)(2y - 1) \le 4$. Với $y \ge 3$ và $x \ge 2$ thì BĐT trên không xảy ra. Với $y = 2$ thì $x = 2$, lúc đó $k$ không nguyên.

Vậy với các số nguyên dương $x, y$ thì biểu thức $f(x; y) = \dfrac{x^2 + x + 2}{xy - 1}$ có thể lấy giá trị nguyên là $1, 2, 4, 7, 8$. $\blacksquare$

*Nhận xét.* Một số bạn không nêu điều kiện $xy \neq 1$, hoặc bỏ qua trường hợp $x = y = 2$. *(Tuyên dương 9 bạn có lời giải tốt ở Quảng Ngãi).*

*VIỆT HẢI*

---

## Bài T2/420

**Đề bài.** *Cho tam giác $ABC$ nhọn, không cân tại $A$. Đường trung trực của các cạnh $AB, AC$ theo thứ tự cắt trung tuyến $AM$ tại $E, F$. Gọi giao điểm của $BE$ và $CF$ là $K$. Chứng minh rằng $\widehat{AKB} = \widehat{AKC},\; \widehat{MAB} = \widehat{KAC}$.*

**Lời giải.** Không mất tính tổng quát giả sử $AB > AC$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/424/figures/fig-09-t2-hinh-1.svg' | relative_url }}" alt="Hình 1 — Bài T2/420">
  <figcaption>Hình 1</figcaption>
</figure>

- Gọi $X, Y$ theo thứ tự là chân đường vuông góc hạ từ $A$ tới $BE, CF$; $Z, T$ theo thứ tự là chân đường vuông góc hạ từ $B, C$ tới $AM$ (h. 1). Tam giác $ABE$ cân tại $E$; $\Delta MBZ = \Delta MCT$; tam giác $ACF$ cân tại $F$, ta có $AX = BZ = CT = AY$. Suy ra $\widehat{AKX} = \widehat{AKY}$. Do đó $\widehat{AKB} = 180^\circ - \widehat{AKX} = 180^\circ - \widehat{AKY} = \widehat{AKC}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/424/figures/fig-09-t2-hinh-2.svg' | relative_url }}" alt="Hình 2 — Bài T2/420">
  <figcaption>Hình 2</figcaption>
</figure>

- Gọi $L$ là giao của $AK$ và trung trực của $AC$ (h. 2). Ta có $\widehat{AKB} = \widehat{AKC}$. Dễ thấy $\widehat{LAF} = \widehat{LCF}$, suy ra $\widehat{AEB} = \widehat{ALC}$. Từ các tam giác $AEB, ALC$ theo thứ tự cân tại $E, L$, suy ra $\widehat{MAB} = \widehat{KAC}$. $\blacksquare$

*Nhận xét.* Bài toán chỉ cần giả thiết góc $A$ nhọn, các kết quả vẫn đúng. Khi góc $A$ nhọn thì $AM > BM,\; AM > CM$, các giao điểm $E, F$ đều thuộc đoạn $AM$. *(Tuyên dương 4 bạn có lời giải tốt ở Nam Định và Quảng Ngãi).*

*NGUYỄN XUÂN BÌNH*

---

## Bài T3/420

**Đề bài.** *Tìm tất cả các bộ ba số nguyên $(x; y; z)$ thỏa mãn đẳng thức*

$$2xy + 6yz + 3zx - |x - 2y - z| = x^2 + 4y^2 + 9z^2 - 1. \tag{1}$$

**Lời giải.** Ta có

$$\begin{aligned}
(1) &\Leftrightarrow 2x^2 + 8y^2 + 18z^2 - 4xy - 12yz - 6zx = 2(1 - |x - 2y - z|) \\
&\Leftrightarrow (x - 2y)^2 + (2y - 3z)^2 + (3z - x)^2 = 2(1 - |x - 2y - z|). \tag{2}
\end{aligned}$$

Vì $(x - 2y)^2 \ge 0,\; (2y - 3z)^2 \ge 0,\; (3z - x)^2 \ge 0$ nên từ (2) suy ra $|x - 2y - z| \le 1$.

Mặt khác, do $x, y, z \in \mathbb{Z}$ nên $|x - 2y - z| = 0$ hoặc $|x - 2y - z| = 1$.

- Với $|x - 2y - z| = 1$, khi đó từ (2) có $x = 2y = 3z$. Suy ra $|z| = 1 \Rightarrow y = \pm \dfrac{3}{2} \notin \mathbb{Z}$ (loại).
- Với $|x - 2y - z| = 0$, tức là $x - 2y - z = 0$, khi đó (2) có dạng

$$z^2 + (2y - 3z)^2 + 4(z - y)^2 = 2. \tag{3}$$

Do $z^2 \ge 0,\; (2y - 3z)^2 \ge 0$ nên $0 \le 4(z - y)^2 \le 2$. Mặt khác $4(z - y)^2 \vdots 4$ nên $4(z - y)^2 = 0$ hay $z = y$. Thay vào (3) ta được $z^2 = 1$.
- Với $z = 1$ suy ra $y = 1, x = 3$.
- Với $z = -1$ suy ra $y = -1, x = -3$.

Thử lại thấy hai bộ số $(x; y; z)$ là $(3; 1; 1)$ và $(-3; -1; -1)$ đều thỏa mãn (1). $\blacksquare$

*Nhận xét.* Có thể viết (3) dưới dạng PT bậc hai theo ẩn $z$ (hoặc $y$). Từ ĐK để PT này có nghiệm là $\Delta \ge 0$, ta sẽ tìm được $z, y$ và $x$. *(Tuyên dương 9 bạn có lời giải tốt ở Bắc Ninh, Vĩnh Phúc, Phú Thọ, Hải Dương, Hà Nội, Hà Nam, Bình Định, Vĩnh Long).*

*TRẦN HỮU NAM*

---

## Bài T4/420

**Đề bài.** *Với mỗi số nguyên dương $n$ ($n = 1, 2, \dots$), đặt $a_n = \dfrac{4n}{n^4 + 4}$. Chứng minh rằng*

$$a_1 + a_2 + \dots + a_n < \frac{3}{2}.$$

**Lời giải.** *(Theo đa số các bạn).* Ta có

$$n^4 + 4 = (n^2 + 2)^2 - (2n)^2 = (n^2 - 2n + 2)(n^2 + 2n + 2)$$

nên

$$a_n = \frac{4n}{n^4 + 4} = \frac{1}{n^2 - 2n + 2} - \frac{1}{n^2 + 2n + 2} = \frac{1}{(n-1)^2 + 1} - \frac{1}{(n+1)^2 + 1}.$$

Kí hiệu $\varphi(x) = \dfrac{1}{x^2 + 1}$ thì $a_k = \varphi(k - 1) - \varphi(k + 1)$ ($k = 1, 2, \dots, n$).

Từ đó cho $k = 1, 2, \dots, n$ rồi cộng theo vế ta được

$$\begin{aligned}
a_1 + a_2 + \dots + a_n &= \varphi(0) - \varphi(2) + \varphi(1) - \varphi(3) + \dots + \varphi(n - 1) - \varphi(n + 1) \\
&= \varphi(0) + \varphi(1) - \varphi(n) - \varphi(n + 1) \\
&= 1 + \frac{1}{2} - \left(\frac{1}{n^2 + 1} + \frac{1}{(n+1)^2 + 1}\right) < \frac{3}{2} \quad (\text{đpcm}). \quad \blacksquare
\end{aligned}$$

*Nhận xét.* Bài này có nhiều bạn gửi bài giải và đa số đều giải theo cách trên. Tuy nhiên, một số bạn còn đánh giá nhầm $a_1 + a_2 + \dots + a_n = \dfrac{3}{2} - \dfrac{1}{n^2 + 2n + 1}$ (!). *(Tuyên dương 17 bạn có lời giải tốt ở Vĩnh Phúc, Phú Thọ, Bắc Ninh, Hải Dương, Hà Tĩnh, Nghệ An, Quảng Ngãi, Phú Yên).*

*PHẠM THỊ BẠCH NGỌC*

---

## Bài T5/420

**Đề bài.** *Cho tam giác nhọn $ABC$, tia phân giác trong của góc $BAC$ cắt $BC$ tại $D$. Gọi $E, F$ thứ tự là hình chiếu vuông góc của $D$ trên $AB$ và $AC$, $K$ là giao điểm của $CE$ và $BF$, $H$ là giao điểm của $BF$ với đường tròn ngoại tiếp tam giác $AEK$. Chứng minh rằng $DH$ vuông góc với $BF$.*

**Lời giải.** *(Theo bạn Chu Văn Trang, 9A, THCS Yên Phong, Bắc Ninh).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/424/figures/fig-09-t5-420.svg' | relative_url }}" alt="Hình vẽ Bài T5/420">
  <figcaption>Hình vẽ Bài T5/420</figcaption>
</figure>

Kẻ $AN$ vuông góc với $BC$ ($N \in BC$), suy ra các tứ giác $AEND$ và $AFDN$ nội tiếp, từ đó $BD \cdot BN = BE \cdot BA;\; CN \cdot CD = CF \cdot CA$

$$\Rightarrow \frac{DB}{DC} \cdot \frac{NB}{NC} = \frac{AB}{AC} \cdot \frac{BE}{CF} \Rightarrow \frac{NB}{NC} = \frac{BE}{CF} \Rightarrow \frac{NB}{NC} \cdot \frac{FC}{FA} \cdot \frac{EA}{EB} = 1 \quad (\text{do } AE = AF).$$

Theo định lí Ceva đảo ta có $AN, CE, BF$ đồng quy tại $K$, hay $AK \perp BC$ tại $N$. Từ đó $BK \cdot BH = BE \cdot BA = BN \cdot BD$ nên tứ giác $KNDH$ nội tiếp, suy ra $\widehat{KHD} = \widehat{KND} = 90^\circ$ do đó $DH \perp BF$ (đpcm). $\blacksquare$

*Nhận xét.* Ngoài bạn Trang còn có 3 bạn ở Phú Thọ và Quảng Ngãi có lời giải ngắn gọn.

*THANH THANH*

---

## Bài T6/420

**Đề bài.** *Giải hệ phương trình*

$$\begin{cases} x + 6\sqrt{xy} - y = 6 & (1) \\ x + \dfrac{6(x^3 + y^3)}{x^2 + xy + y^2} - \sqrt{2(x^2 + y^2)} = 3. & (2) \end{cases}$$

**Lời giải.** Điều kiện $\begin{cases} xy \ge 0 \\ x^2 + xy + y^2 \neq 0. \end{cases}$

Nếu $x = 0$ hoặc $y = 0$ thì hệ vô nghiệm. Nếu $x \le 0, y \le 0$ ($x, y$ không đồng thời bằng $0$) thì vế trái của (2) âm, PT (2) không thỏa mãn. Do đó $x > 0, y > 0$.

Vì $2\sqrt{xy} \le x + y$ nên từ PT (1) suy ra

$$6 = x + 6\sqrt{xy} - y \le x + 3(x + y) - y = 4x + 2y \Rightarrow 2x + y \ge 3. \tag{3}$$

Mặt khác, ta có $xy \le \dfrac{x^2 + y^2}{2} \Rightarrow x^2 + xy + y^2 \le \dfrac{3(x^2 + y^2)}{2}$

$$\Rightarrow \frac{3(x^3 + y^3)}{x^2 + xy + y^2} \ge \frac{2(x^3 + y^3)}{x^2 + y^2}. \tag{4}$$

Ta chứng minh rằng

$$\frac{2(x^3 + y^3)}{x^2 + y^2} \ge \sqrt{2(x^2 + y^2)}. \tag{5}$$

Thật vậy, BĐT (5) tương đương với

$$2(x^3 + y^3)^2 \ge (x^2 + y^2)^3 \Leftrightarrow x^6 + y^6 + 4x^3y^3 \ge 3x^4y^2 + 3x^2y^4. \tag{6}$$

Áp dụng bất đẳng thức Cauchy, ta có

$$x^6 + x^3y^3 + x^3y^3 \ge 3\sqrt[3]{x^{12}y^6} = 3x^4y^2, \qquad y^6 + x^3y^3 + x^3y^3 \ge 3\sqrt[3]{x^6y^{12}} = 3x^2y^4.$$

Cộng theo vế hai BĐT trên ta được (6), từ đó suy ra (5). Từ (4) và (5) suy ra $\dfrac{3(x^3 + y^3)}{x^2 + xy + y^2} \ge \sqrt{2(x^2 + y^2)}$. Kết hợp với PT (2) và lưu ý rằng $\sqrt{2(x^2 + y^2)} \ge x + y$, ta được

$$3 = x + \frac{6(x^3 + y^3)}{x^2 + xy + y^2} - \sqrt{2(x^2 + y^2)} \ge x + \sqrt{2(x^2 + y^2)} \ge x + (x + y) = 2x + y. \tag{7}$$

Từ (3) và (7) suy ra $2x + y = 3$ và $x = y$. Ta được $x = y = 1$ (thỏa mãn các điều kiện của bài toán). Vậy hệ có nghiệm duy nhất là $(x; y) = (1; 1)$. $\blacksquare$

*(Tuyên dương 12 bạn có lời giải tốt ở Hưng Yên, Thái Nguyên, Quảng Trị, Đồng Tháp, Quảng Nam, Đăk Lăk, Nghệ An, Bến Tre, Cà Mau).*

*NGUYỄN ANH DŨNG*

---

## Bài T7/420

**Đề bài.** *Cho $a, b, c$ là các số thực không âm có tổng bằng $1$. Chứng minh rằng*

$$(1 + a^2)(1 + b^2)(1 + c^2) \ge \left(\frac{10}{9}\right)^3.$$

**Lời giải.** Ta có

$$\begin{aligned}
(1 + a^2)(1 + b^2)(1 + c^2) &= a^2 + b^2 + c^2 + a^2b^2 + b^2c^2 + c^2a^2 + a^2b^2c^2 + 1 \\
&= 1 - 2(ab + bc + ca) + (ab + bc + ca)^2 - 2abc + a^2b^2c^2 + 1 \\
&= (ab + bc + ca - 1)^2 + (1 - abc)^2. \tag{1}
\end{aligned}$$

Mặt khác, sử dụng BĐT Cauchy cho các số không âm ta có

$$abc \le \left(\frac{a + b + c}{3}\right)^3 = \frac{1}{27} \Rightarrow (1 - abc)^2 \ge \left(\frac{26}{27}\right)^2, \tag{2}$$

$$ab + bc + ca \le \frac{(a + b + c)^2}{3} = \frac{1}{3} \Rightarrow (1 - ab - bc - ca)^2 \ge \left(\frac{2}{3}\right)^2 = \frac{4}{9}. \tag{3}$$

Từ (1), (2), (3) suy ra

$$(1 + a^2)(1 + b^2)(1 + c^2) \ge \frac{4}{9} + \left(\frac{26}{27}\right)^2 = \left(\frac{10}{9}\right)^3.$$

Đẳng thức xảy ra khi và chỉ khi $a = b = c = \dfrac{1}{3}$. $\blacksquare$

*Nhận xét.*
1) Ngoài cách giải trên, ta có thể đưa BĐT cần chứng minh về dạng $\ln(1 + a^2) + \ln(1 + b^2) + \ln(1 + c^2) \ge 3\ln\dfrac{10}{9}$, sau đó khảo sát hàm số $f(t) = \ln(1 + t^2) - \dfrac{3}{5}t$ ($t \in [0; 1]$).
2) Bài toán này có thể mở rộng: *Chứng minh rằng $(1 + a_1^2)(1 + a_2^2)\dots(1 + a_n^2) \ge \left(1 + \dfrac{1}{n^2}\right)^n$, với $a_i \ge 0,\; i = 1, 2, \dots, n$ và $a_1 + a_2 + \dots + a_n = 1$.*
3) *(Tuyên dương 12 bạn có lời giải tốt ở Hà Nội, Thái Bình, Phú Thọ, Nghệ An).*

*NGUYỄN THANH HỒNG*

---

## Bài T8/420

**Đề bài.** *Cho tam giác $ABC$ có diện tích $S$. Gọi $x, y, z$ lần lượt là khoảng cách từ một điểm $M$ trong tam giác đến ba đỉnh $A, B, C$. Chứng minh rằng $(x + y + z)^2 \ge 4\sqrt{3}S$. Đẳng thức xảy ra khi nào?*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/424/figures/fig-09-t8-420.svg' | relative_url }}" alt="Hình vẽ Bài T8/420">
  <figcaption>Hình vẽ Bài T8/420</figcaption>
</figure>

*Trường hợp 1.* $\max(A, B, C) < 120^\circ$. Khi đó tồn tại điểm $T$ trong tam giác $ABC$ sao cho $\widehat{BTC} = \widehat{ATC} = \widehat{ATB} = 120^\circ$ (điểm $T$ được gọi là *điểm Torricelli* của tam giác $ABC$) và dễ thấy $\dfrac{\overrightarrow{TA}}{TA} + \dfrac{\overrightarrow{TB}}{TB} + \dfrac{\overrightarrow{TC}}{TC} = \vec{0}$. Từ đó

$$\begin{aligned}
MA + MB + MC &= \frac{TA \cdot MA}{TA} + \frac{TB \cdot MB}{TB} + \frac{TC \cdot MC}{TC} \\
&\ge \frac{\overrightarrow{TA}\cdot\overrightarrow{MA}}{TA} + \frac{\overrightarrow{TB}\cdot\overrightarrow{MB}}{TB} + \frac{\overrightarrow{TC}\cdot\overrightarrow{MC}}{TC} \\
&= \left(\frac{\overrightarrow{TA}}{TA} + \frac{\overrightarrow{TB}}{TB} + \frac{\overrightarrow{TC}}{TC}\right)\overrightarrow{MT} + TA + TB + TC.
\end{aligned}$$

Suy ra $MA + MB + MC \ge TA + TB + TC$. Đẳng thức xảy ra khi và chỉ khi $M \equiv T$. Ta có

$$S = S_{BTC} + S_{CTA} + S_{ATB} = \frac{\sqrt{3}}{4}(TB \cdot TC + TC \cdot TA + TA \cdot TB) \le \frac{\sqrt{3}}{4} \cdot \frac{(TA + TB + TC)^2}{3} = \frac{1}{4\sqrt{3}}(TA + TB + TC)^2.$$

Suy ra $(TA + TB + TC)^2 \ge 4\sqrt{3}S$, do đó $(x + y + z)^2 \ge 4\sqrt{3}S$. Đẳng thức xảy ra khi và chỉ khi tam giác $ABC$ đều và $M$ là tâm của tam giác đều đó.

*Trường hợp 2.* $\max(A, B, C) \ge 120^\circ$. Không mất tính tổng quát, giả sử $\widehat{BAC} \ge 120^\circ$. Lúc đó

$$MA + MB + MC = MA + \frac{MB \cdot AB}{AB} + \frac{MC \cdot AC}{AC} \ge MA + \frac{\overrightarrow{MB}\cdot\overrightarrow{AB}}{AB} + \frac{\overrightarrow{MC}\cdot\overrightarrow{AC}}{AC}.$$

Suy ra

$$MA + MB + MC \ge MA + \overrightarrow{MA}\left(\frac{\overrightarrow{AB}}{AB} + \frac{\overrightarrow{AC}}{AC}\right) + AB + AC. \tag{1}$$

Mặt khác $\left|\dfrac{\overrightarrow{AB}}{AB} + \dfrac{\overrightarrow{AC}}{AC}\right| \le 1$ (do $\widehat{BAC} \ge 120^\circ$), nên

$$MA + \overrightarrow{MA}\left(\frac{\overrightarrow{AB}}{AB} + \frac{\overrightarrow{AC}}{AC}\right) \ge 0. \tag{2}$$

Từ (1) và (2) suy ra $MA + MB + MC \ge AB + AC$. Đẳng thức xảy ra khi $M \equiv A$. Vì $\widehat{BAC} \ge 120^\circ$ nên $\sin A \le \dfrac{\sqrt{3}}{2}$, suy ra

$$4\sqrt{3}S = 4\sqrt{3} \cdot \frac{1}{2} AB \cdot AC \cdot \sin A < 4 AB \cdot AC \le (AB + AC)^2.$$

Do đó $(x + y + z)^2 > 4\sqrt{3}S$.

Từ hai trường hợp trên ta có $(x + y + z)^2 \ge 4\sqrt{3}S$. Đẳng thức xảy ra khi và chỉ khi tam giác $ABC$ đều và $M$ là tâm của tam giác đều đó. $\blacksquare$

*Nhận xét.* Nhiều bạn giải bài T8/420 bằng cách trực tiếp sử dụng Bổ đề: *Nếu $M$ là điểm nằm trong tam giác $ABC$ thì $(MA + MB + MC)^2 \ge \sqrt{3}(a \cdot MA + b \cdot MB + c \cdot MC)$* (đã giới thiệu trên THTT số 415, tr. 24). *(Tuyên dương 23 bạn có lời giải tốt trên cả nước).*

*HỒ QUANG VINH*

---

## Bài T9/420

**Đề bài.** *Cho một tập hợp khác rỗng $S \subseteq \mathbb{Z}$ thỏa mãn các điều kiện sau:*
- *(i) Tồn tại hai phần tử $a, b \in S$ mà $(a, b) = (a - 2, b - 2) = 1$.*
- *(ii) Nếu $x, y \in S$ thì $x^2 - y \in S$ ($x, y$ không nhất thiết khác nhau).*

*Chứng minh rằng $S = \mathbb{Z}$. (Kí hiệu $(a, b)$ chỉ ước chung lớn nhất của hai số nguyên $a$ và $b$).*

**Lời giải.** Kí hiệu $A = \{a \mid a \in \mathbb{Z} \text{ thỏa mãn } \forall y \in S \Rightarrow y + a \in S,\; y - a \in S\}$. Rõ ràng $0 \in A$.
- Nếu $m, n \in A$ thì $m + n \in A,\; m - n \in A$ (suy ra từ định nghĩa của $A$).
- Nếu $m, n \in A$ thì tồn tại $x, y \in \mathbb{Z}$ sao cho $x \cdot m + y \cdot n = d$, với $d = (m, n)$. Do đó suy ra từ nhận xét trên thì $d \in A$.

Ta sẽ chứng minh $1 \in A$ (và hệ quả là $S = \mathbb{Z}$). Giả sử $x, y, t \in S$. Từ giả thiết (ii) ta có $x^2 - t \in S \Rightarrow y^2 - (x^2 - t) \in S \Rightarrow t - (x^2 - y^2) \in S$. Tương tự có $t + (x^2 - y^2) = x^2 - (y^2 - t) \in S$. Bởi vậy $x^2 - y^2 \in A$ với mọi $x, y \in S$.

Xét $a, b \in S$ thỏa mãn giả thiết (i). Theo nhận xét trên ta có $a^2 - b^2 \in A$. Theo giả thiết $a^2 - b \in S,\; a^2 - a \in S \Rightarrow (a^2 - b)^2 - (a^2 - a)^2 \in A$,

$$(a^2 - b)^2 - (a^2 - a)^2 = (a - b)(2a^2 - a - b) \Rightarrow 2a^2(a - b) = (a - b)(2a^2 - a - b) + (a^2 - b^2) \in A.$$

Tương tự $2b^2(b - a) \in A$. Chú ý rằng $(a, b) = 1$ nên $\bigl(2a^2(a - b),\, 2b^2(b - a)\bigr) = 2(a - b) \in A$.

Vì $(a, b) = 1$ nên trong hai số $a, b$ có ít nhất một số lẻ. Không mất tính tổng quát, giả sử $a$ lẻ. Khi đó $(a^2 - a)^2 - a^2 = a^3(a - 2) \in A$ và

$$\bigl(a^3(a - 2),\, 2(a - b)\bigr) = \bigl(a^3(a - 2),\, a - b\bigr) \quad (\text{do } a \text{ lẻ}) = 1 \in A$$

(do $(a, b) = 1 \Rightarrow (a, a - b) = 1$; $(a - 2, b - 2) = 1 \Rightarrow (a - 2, (a - 2) - (b - 2)) = 1 \Rightarrow (a - 2, a - b) = 1$).

Khẳng định của bài toán đã được chứng minh. $\blacksquare$

*Nhận xét.* Đây là bài toán về Tập hợp – Số học hay, khó. Chỉ có bạn Hoàng Đỗ Kiên, 11A1, THPT chuyên Vĩnh Phúc có lời giải đúng.

*NGUYỄN MINH ĐỨC*

---

## Bài T10/420

**Đề bài.** *Tìm số $k$ lớn nhất sao cho*

$$\sqrt{a + 2b + 3c} + \sqrt{b + 2c + 3a} + \sqrt{c + 2a + 3b} \ge k(\sqrt{a} + \sqrt{b} + \sqrt{c}) \tag{1}$$

*đúng với mọi số dương $a, b, c$.*

**Lời giải.** *(Theo đa số các bạn).* Khi $a = b = c > 0$, từ (1) ta thấy $3\sqrt{6a} \ge 3k\sqrt{a}$. Suy ra $k \le \sqrt{6}$. Ta chứng minh giá trị lớn nhất của $k$ là $\sqrt{6}$.

Áp dụng BĐT Bunyakovsky cho hai bộ số $(1; \sqrt{2}; \sqrt{3})$ và $(\sqrt{a}; \sqrt{2b}; \sqrt{3c})$ ta được

$$(\sqrt{a} + \sqrt{2}\sqrt{2b} + \sqrt{3}\sqrt{3c})^2 \le (1 + 2 + 3)(a + 2b + 3c)$$

hay

$$\sqrt{6(a + 2b + 3c)} \ge \sqrt{a} + 2\sqrt{b} + 3\sqrt{c}. \tag{2}$$

Tương tự, ta cũng có

$$\sqrt{6(b + 2c + 3a)} \ge \sqrt{b} + 2\sqrt{c} + 3\sqrt{a}, \tag{3}$$

$$\sqrt{6(c + 2a + 3b)} \ge \sqrt{c} + 2\sqrt{a} + 3\sqrt{b}. \tag{4}$$

Từ (2), (3) và (4), suy ra

$$\sqrt{a + 2b + 3c} + \sqrt{b + 2c + 3a} + \sqrt{c + 2a + 3b} \ge \sqrt{6}(\sqrt{a} + \sqrt{b} + \sqrt{c}).$$

*Kết luận.* $k = \sqrt{6}$ là số lớn nhất để bất đẳng thức (1) đúng với mọi số dương $a, b, c$. $\blacksquare$

*Nhận xét.* Đa số các bạn đều giải theo cách trình bày ở trên; một số bạn sử dụng trực tiếp BĐT Minkowsky cho ngay kết quả cần tìm. *(Tuyên dương 46 bạn có lời giải đúng trên cả nước).*

*NGUYỄN VĂN MẬU*

---

## Bài T11/420

**Đề bài.** *Cho dãy $(x_n)$ ($n = 1, 2, \dots$) được xác định như sau*

$$\begin{cases} x_1 = \dfrac{1001}{1003} \\ x_{n+1} = x_n - x_n^2 + x_n^3 - x_n^4 + \dots + x_n^{2011} - x_n^{2012}, \quad \forall n \in \mathbb{N}^*. \end{cases}$$

*Hãy tìm $\displaystyle\lim_{n \to +\infty}(nx_n)$.*

**Lời giải.** *(Theo bạn Nguyễn Mậu Thành, 12 Toán, THPT chuyên Hà Tĩnh).* Ta có

$$x_{n+1} = x_n(1 - x_n + x_n^2 - \dots - x_n^{2011}) = \frac{x_n(1 - x_n^{2012})}{1 + x_n}. \tag{1}$$

Ta chứng minh $0 < x_n < 1$. Thật vậy, với $n = 1$ khẳng định đúng. Giả sử khẳng định đúng với $n$. Suy ra $0 < \dfrac{1 - x_n^{2012}}{1 + x_n} < 1$. Vậy từ (1) suy ra

$$x_{n+1} < x_n < 1. \tag{2}$$

Từ (2) ta có dãy $(x_n)$ giảm và bị chặn dưới bởi $0$. Do đó tồn tại $\lim x_n = a$. Qua giới hạn hai vế của (1) ta được $a = \dfrac{a(1 - a^{2012})}{1 + a} \Rightarrow a = 0$. Vậy $\lim x_n = 0$.

Để tìm $\lim(nx_n)$ ta sử dụng bổ đề sau đây (còn gọi là *định lí trung bình Cesaro*).

**Bổ đề.** *Cho dãy $(u_n)$ thỏa mãn $\lim u_n = a$. Khi đó $\lim \dfrac{u_1 + \dots + u_n}{n} = a$.*

*Chứng minh.* Không giảm tổng quát, giả sử $a = 0$ (nếu $a \neq 0$ thì ta xét dãy $u'_n = u_n - a$). Cho $\varepsilon > 0$, $\exists n_0$ sao cho $|u_n| < \varepsilon,\; \forall n \ge n_0$. Ta có

$$\left|\frac{\sum_{i=1}^n u_i}{n}\right| \le \frac{\left|\sum_{i=1}^{n_0-1} u_i\right|}{n} + \frac{\sum_{i=n_0}^n |u_i|}{n} \le \frac{\left|\sum_{i=1}^{n_0-1} u_i\right|}{n} + \varepsilon.$$

Chọn $n$ đủ lớn ($n \ge n_1$) sao cho $\dfrac{\left|\sum_{i=1}^{n_0-1} u_i\right|}{n} < \varepsilon$. Ta được $\left|\dfrac{\sum_{i=1}^n u_i}{n}\right| < 2\varepsilon,\; \forall n \ge \max(n_0, n_1)$. Vậy $\lim \dfrac{\sum_{i=1}^n u_i}{n} = 0$ (đpcm).

Trở lại bài toán, xét dãy $(u_n)$ với $u_n = \dfrac{1}{x_{n+1}} - \dfrac{1}{x_n}$. Ta có

$$u_n = \frac{1}{x_{n+1}} - \frac{1}{x_n} = \frac{1 + x_n}{x_n(1 - x_n^{2012})} - \frac{1}{x_n} = \frac{1}{1 - x_n^{2012}} + \frac{x_n^{2011}}{1 - x_n^{2012}} = \frac{1 + x_n^{2011}}{1 - x_n^{2012}}.$$

Do $\lim x_n = 0$, nên

$$\lim u_n = 1. \tag{3}$$

Theo Bổ đề vừa chứng minh

$$\lim \frac{u_1 + \dots + u_n}{n} = 1 \Leftrightarrow \lim\left(\frac{1}{nx_{n+1}} - \frac{1}{nx_1}\right) = 1 \Leftrightarrow \lim \frac{1}{nx_{n+1}} = 1 \Leftrightarrow \lim \frac{n+1}{n} \cdot \frac{1}{(n+1)x_{n+1}} = 1 \Leftrightarrow \lim \frac{1}{nx_n} = 1 \Leftrightarrow \lim nx_n = 1. \quad \blacksquare$$

*Nhận xét.*
1) Một số bạn phát biểu và chứng minh định lí Stolz, sau đó áp dụng định lí Stolz ta có $\lim \dfrac{(n+1)-n}{\frac{1}{x_{n+1}} - \frac{1}{x_n}} = \dfrac{1}{1} = 1$ (do (3)). Do đó $\lim \dfrac{n}{\frac{1}{x_n}} = \lim(nx_n) = 1$.
2) Nếu không dùng định lí Stolz có thể giải bài toán bằng cách chứng minh $\dfrac{n}{n + 2 + \sqrt{2n}} < nx_n < \dfrac{n}{n+1},\; \forall n = 1, 2, \dots$, từ đó dùng nguyên lí kẹp ta được $\lim(nx_n) = 1$.
3) *(Tuyên dương 7 bạn có lời giải tốt ở Vĩnh Phúc, Hưng Yên, Thừa Thiên – Huế, Đồng Nai, Thái Bình, Hòa Bình).*

*ĐẶNG HÙNG THẮNG*

---

## Bài T12/420

**Đề bài.** *Cho bốn điểm $A, B, C, D$ khác nhau và cùng nằm trên một đường tròn tâm $O$. Gọi $I, J$ theo thứ tự là hình chiếu vuông góc của $C$ xuống đường thẳng $AB$ và $AD$; $K, L$ theo thứ tự là hình chiếu vuông góc của $D$ xuống đường thẳng $BC$ và $BA$; $N$ là trung điểm của $CD$; $M$ là giao điểm của đường thẳng $IJ$ và $KL$. Giả sử đường thẳng $IJ$ và $OD$ cắt nhau tại $E$, đường thẳng $KL$ và $OC$ cắt nhau tại $F$. Chứng minh năm điểm $M, N, O, E$ và $F$ cùng nằm trên một đường tròn.*

**Lời giải.**

**Bổ đề 1.** *Cho tam giác $ABC$ nội tiếp đường tròn $(O)$. Hai điểm $M, N$ thuộc $(O)$. $s_M, s_N$ theo thứ tự là đường thẳng Simson của $M, N$ đối với tam giác $ABC$. Khi đó $(s_M, s_N) \equiv \dfrac{1}{2}(\overrightarrow{ON}, \overrightarrow{OM}) \pmod{\pi}$.*

*Chứng minh.* (h. 1)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/424/figures/fig-09-t12-hinh-1.svg' | relative_url }}" alt="Hình 1 — Bổ đề 1, Bài T12/420">
  <figcaption>Hình 1</figcaption>
</figure>

Gọi $X, Y$ theo thứ tự là hình chiếu vuông góc của $M, N$ trên $AB$; $Z, T$ theo thứ tự là hình chiếu vuông góc của $M, N$ trên $BC$. Dễ thấy các bộ bốn điểm $B, M, X, Z$; $B, N, Y, T$ cùng thuộc một đường tròn.

Vậy

$$\begin{aligned}
(s_M, s_N) &\equiv (XZ, YT) \pmod{\pi} \quad (\text{vì } s_M \equiv XZ;\; s_N \equiv YT) \\
&\equiv (XZ, XB) + (YB, YT) \pmod{\pi} \\
&\equiv (MZ, MB) + (NB, NT) \pmod{\pi} \quad (\text{vì } M \in (XZB);\; N \in (YBT)) \\
&\equiv (NT, MB) + (NB, NT) \pmod{\pi} \quad (\text{vì } MZ \parallel NT) \\
&\equiv (NB, MB) \pmod{\pi} \equiv \frac{1}{2}(\overrightarrow{ON}, \overrightarrow{OM}) \pmod{\pi}.
\end{aligned}$$

*Chú ý.* Bổ đề 1 vẫn đúng khi một trong hai điểm $M, N$ hoặc cả hai điểm $M, N$ là các đỉnh của tam giác $ABC$.

**Bổ đề 2.** *Cho tam giác $ABC$, trực tâm $H$, nội tiếp đường tròn $(O)$. $M$ là một điểm trên $(O)$. $X, Y, Z$ theo thứ tự là ảnh của $M$ qua các phép đối xứng trục $R_{BC}, R_{CA}, R_{AB}$. Khi đó $H, X, Y, Z$ cùng thuộc một đường thẳng.*

*Chứng minh.* (h. 2)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/424/figures/fig-09-t12-hinh-2.svg' | relative_url }}" alt="Hình 2 — Bổ đề 2, Bài T12/420">
  <figcaption>Hình 2</figcaption>
</figure>

Bỏ qua trường hợp tam giác $ABC$ vuông. Giả sử $AH$ cắt $BC$ tại $A_1$; cắt $(O)$ tại điểm thứ hai $A_2$. Tương tự ta có các điểm $B_1, B_2$; $C_1, C_2$. Theo giả thiết,

$$R_{CA}(M) = Y; \quad R_{AB}(M) = Z. \tag{1}$$

Dễ thấy

$$R_{BC}(H) = A_2; \quad R_{CA}(H) = B_2; \quad R_{AB}(H) = C_2. \tag{2}$$

Vậy

$$\begin{aligned}
(HY, HZ) &\equiv (HY, HA) + (HA, HZ) \pmod{\pi} \\
&\equiv (B_2A, B_2M) + (C_2M, C_2A) \pmod{\pi} \quad (\text{vì (1), (2)}) \\
&\equiv (C_2A, C_2M) + (C_2M, C_2A) \pmod{\pi} \quad (\text{vì } C_2 \in (B_2AM)) \equiv 0 \pmod{\pi}.
\end{aligned}$$

Do đó $H, Y, Z$ thẳng hàng. Tương tự $H, Z, X$ thẳng hàng. Tóm lại $H, X, Y, Z$ thẳng hàng.

*Chú ý.*
1) Đường thẳng đi qua các điểm $H, X, Y, Z$ được gọi là *đường thẳng Steiner* của $M$ đối với tam giác $ABC$.
2) Đường thẳng Steiner của $M$ đối với tam giác $ABC$ là ảnh của đường thẳng Simson của $M$ đối với tam giác $ABC$ qua phép vị tự tâm $M$ tỉ số $2$.
3) Đường thẳng Simson của điểm $M$ đối với tam giác $ABC$ đi qua trung điểm của $MH$.

**Trở lại giải bài toán T12/420.** (h. 3)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/424/figures/fig-09-t12-hinh-3.svg' | relative_url }}" alt="Hình 3 — Bài T12/420">
  <figcaption>Hình 3</figcaption>
</figure>

Bỏ qua trường hợp đơn giản $O, C, D$ thẳng hàng.

Rõ ràng $IJ, DL$ theo thứ tự là đường thẳng Simson của $C, D$ với tam giác $ABD$ (1).

$CI, KL$ theo thứ tự là đường thẳng Simson của $C, D$ với tam giác $DAB$ (2).

Từ (1) và (2), chú ý rằng $DL \parallel CI$, theo Bổ đề 1, ta có

$$\begin{aligned}
(ME, MF) &\equiv (IJ, KL) \equiv (IJ, DL) + (DL, CI) + (CI, KL) \pmod{\pi} \\
&\equiv \frac{1}{2}(\overrightarrow{OD}, \overrightarrow{OC}) + 0 + \frac{1}{2}(\overrightarrow{OD}, \overrightarrow{OC}) \equiv (\overrightarrow{OD}, \overrightarrow{OC}) \pmod{\pi} \\
&\equiv (OD, OC) \equiv (OE, OF) \pmod{\pi}.
\end{aligned}$$

Do đó $M, E, F, O$ cùng thuộc một đường tròn (3).

Vì $OC = OD,\; NC = ND$ nên

$$(ON, OD) \equiv \frac{1}{2}(\overrightarrow{OC}, \overrightarrow{OD}) \pmod{\pi}. \tag{4}$$

Gọi $H$ là trực tâm của tam giác $ABD$. Theo chú ý 3 thì $M$ là trung điểm của $CH$. Kết hợp với $N$ là trung điểm của $CD$, suy ra $MN \parallel HD$ hay $MN \parallel LD$ (5).

Vậy

$$\begin{aligned}
(ON, OE) &\equiv (ON, OD) \pmod{\pi} \\
&\equiv \frac{1}{2}(\overrightarrow{OC}, \overrightarrow{OD}) \pmod{\pi} \quad (\text{do (4)}) \\
&\equiv (LD, IJ) \pmod{\pi} \quad (\text{vì (1) và Bổ đề 1}) \\
&\equiv (MN, ME) \pmod{\pi} \quad (\text{vì (5)}).
\end{aligned}$$

Do đó $O, N, E, M$ cùng thuộc một đường tròn (6). Từ (3) và (6) suy ra đpcm. $\blacksquare$

*Nhận xét.* Khá nhiều bạn tham gia giải nhưng chỉ có 5 bạn có ý thức sử dụng góc định hướng trong lời giải (tuy nhiên lời giải vẫn chưa hoàn chỉnh).

*NGUYỄN MINH HÀ*

---

## Bài L1/420

**Đề bài.** *Người ta truyền vận tốc $v_0$ cho một vòng đệm nhỏ $A$ đặt trên mặt phẳng nghiêng góc $\alpha$ với mặt nằm ngang (hình vẽ). Xác định vận tốc của vòng đệm theo góc $\varphi$, biết hệ số ma sát $\mu = \tan\alpha$ và ban đầu $\varphi_0 = \dfrac{\pi}{2}$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/424/figures/fig-09-l1-420.svg' | relative_url }}" alt="Hình vẽ Bài L1/420">
  <figcaption>Sơ đồ chuyển động và phân tích lực — Bài L1/420</figcaption>
</figure>

**Lời giải.** Chọn trục $x$ hướng dọc theo đường dốc chính của mặt phẳng nghiêng như hình vẽ. Trong quá trình chuyển động vật chịu tác dụng của các lực: trọng lực $mg$, phản lực $N$ vuông góc với mặt phẳng nghiêng, và lực ma sát trượt $F_{ms}$ luôn ngược hướng vận tốc.

Xét thời điểm vận tốc của vòng đệm lập với trục $x$ góc $\varphi$. Theo phương vuông góc với mặt phẳng nghiêng vật không chuyển động nên

$$N = mg\cos\alpha. \tag{1}$$

PT chuyển động của vật theo phương vận tốc:

$$mg\sin\alpha \cdot \cos\varphi - F_{ms} = ma_t, \tag{2}$$

trong đó

$$F_{ms} = \mu N. \tag{3}$$

Từ (1), (2) và (3) suy ra

$$a_t = g\sin\alpha(\cos\varphi - 1). \tag{4}$$

Phương trình chuyển động dọc theo trục $x$:

$$mg\sin\alpha - F_{ms}\cos\varphi = ma_x. \tag{5}$$

Từ (1), (3) và (5) suy ra

$$a_x = g\sin\alpha(1 - \cos\varphi). \tag{6}$$

Nhận thấy rằng $a_t = -a_x$, nghĩa là $\dfrac{\mathrm{d}v}{\mathrm{d}t} = -\dfrac{\mathrm{d}v_x}{\mathrm{d}t} \Rightarrow \mathrm{d}v = -\mathrm{d}v_x \Rightarrow v = -v_x + c$, trong đó hằng số $c$ xác định từ điều kiện ban đầu, khi $t = 0$ thì $v = v_0$ và $v_x = 0$, do đó

$$v = -v_x + v_0. \tag{7}$$

Mặt khác $v_x = v \cdot \cos\varphi$, thay vào (7) ta tìm được

$$v = \frac{v_0}{1 + \cos\varphi}. \quad \blacksquare$$

*(Tuyên dương 3 bạn có lời giải đúng ở Nghệ An và Đồng Tháp).*

*NGUYỄN XUÂN QUANG*

---

## Bài L2/420

**Đề bài.** *Một thấu kính hội tụ $O_1$ tiêu cự $f_1 = 15\text{ cm}$ đặt trước một thấu kính phân kì $O_2$ tiêu cự $f_2 = -21\text{ cm}$. Hai thấu kính cách nhau $l = O_1O_2 = 18\text{ cm}$ và có cùng trục chính. Một vật $AB$ đặt trước thấu kính hội tụ, vuông góc với trục chính, điểm $A$ nằm trên trục chính.*
- *a) Phải đặt vật $AB$ trong khoảng nào trước $O_1$ để ảnh cuối cùng $A_2B_2$ tạo bởi hệ hai thấu kính này ngược chiều với vật $AB$?*
- *b) Xác định vị trí của $AB$ để ảnh $A_2B_2$ cao gấp đôi vật $AB$.*
- *c) Xác định vị trí của $AB$ để ảnh $A_2B_2$ cao bằng một nửa vật $AB$.*

**Lời giải.** Sơ đồ tạo ảnh:

$$AB \xrightarrow[d_1]{O_1} A_1B_1 \xrightarrow[d_1',\; d_2]{O_2} A_2B_2 \quad (d_2')$$

Gọi $k_1, k_2$ và $k$ lần lượt là độ phóng đại của các thấu kính $O_1, O_2$ và của hệ hai thấu kính $O_1, O_2$. Ta có

$$k_1 = -\frac{d_1'}{d_1} = \frac{f_1 - d_1'}{f_1} = \frac{f_1}{f_1 - d_1}, \qquad k_2 = -\frac{d_2'}{d_2} = \frac{f_2 - d_2'}{f_2} = \frac{f_2}{f_2 - d_2},$$

$$k = k_1k_2 = \frac{f_1 f_2}{(f_1 - d_1)(f_2 - d_2)}. \tag{1}$$

Từ công thức $\dfrac{1}{d_1} + \dfrac{1}{d_1'} = \dfrac{1}{f_1}$ suy ra

$$d_1' = \frac{f_1 d_1}{d_1 - f_1}. \tag{2}$$

Mặt khác thì $l = d_1' + d_2$, suy ra

$$d_2 = l - d_1'. \tag{3}$$

Thay (2), (3) vào (1) và rút gọn ta được

$$k = \frac{f_1 f_2}{d_1(l - f_1 - f_2) + f_1(f_2 - l)}. \tag{4}$$

Thay số vào (4):

$$k = \frac{315}{585 - 24d_1}. \tag{5}$$

a) Để ảnh $A_2B_2$ tạo bởi hệ hai thấu kính ngược chiều với vật $AB$ thì $k < 0$. Từ (5) ta tìm được $k = \dfrac{315}{585 - 24d_1} < 0$ suy ra $d_1 > 24{,}375\text{ cm}$.

b) Để ảnh $A_2B_2$ tạo bởi hệ hai thấu kính cao gấp đôi vật thì $|k| = 2$ hay $k = \pm 2$ và $d_1 > 0$.
- Khi $k = 2$ thì từ (5) suy ra $d_1 = 17{,}8125\text{ cm}$.
- Khi $k = -2$ thì từ (5) suy ra $d_1 = 30{,}9375\text{ cm}$.

c) Để ảnh $A_2B_2$ tạo bởi hệ hai thấu kính cao bằng nửa vật thì $|k| = \dfrac{1}{2}$ hay $k = \pm \dfrac{1}{2}$ và $d_1 > 0$.
- Khi $k = \dfrac{1}{2}$ thì từ (5) suy ra $d_1 = -1{,}875\text{ cm}$, loại vì $d_1 < 0$.
- Khi $k = -\dfrac{1}{2}$ thì từ (5) suy ra $d_1 = 50{,}625\text{ cm}$. $\blacksquare$

*(Tuyên dương 8 bạn có lời giải tốt ở Nghệ An, Hà Nam, Đồng Tháp, Thái Nguyên, Bắc Ninh, Thái Bình, Hà Tĩnh).*

*NGUYỄN VĂN THUẬN*

---

## Đọc lại cho đúng

Trên TH&amp;TT số 423, tháng 9 năm 2012, trong mục *Đề ra kì này* (trang 16) xin đọc lại đề bài **T4/423** như sau:

*Cho hàm số $f$ thỏa mãn*

$$f\!\left(1 + \frac{\sqrt{2}}{x}\right) = \frac{(1 + \sqrt{2011})x^2 + 2\sqrt{2}x + 2}{x^2}$$

*xác định với mọi $x$ khác $0$. Tính $f\!\left(\sqrt{2012} - \sqrt{2011}\right)$.*

Thành thật xin lỗi bạn đọc. *(THTT)*
