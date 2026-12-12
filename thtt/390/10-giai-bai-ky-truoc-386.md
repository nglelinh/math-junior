---
layout: thtt_article
title: "Giải bài kì trước (Các bài của số 386)"
slug: "10-giai-bai-ky-truoc-386"
section: "Giải bài kì trước"
author: "Ban Giải toán THTT (Việt Hải, Nguyễn Xuân Bình, Trần Hữu Nam, Phạm Thị Bạch Ngọc, Phan Thị Minh Nguyệt, Hồ Quang Vinh, Nguyễn Thanh Hồng, Nguyễn Anh Dũng, Nguyễn Minh Hà, Đặng Hùng Thắng, Nguyễn Minh Đức, Nguyễn Văn Mậu, Nguyễn Xuân Quang, Nguyễn Văn Thuận)"
issue: 390
month: "12"
year: 2009
magazine_pages: "18–26"
pages: "18–26"
lang: vi
permalink: /thtt/390/10-giai-bai-ky-truoc-386/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/390/photos/banner-giai-bai-ky-truoc.webp' | relative_url }}" alt="Chuyên mục Giải bài kì trước">
</figure>

### Bài T1/386

*Tìm hai chữ số tận cùng của tổng $2008^{2009} + 2009^{2008}$.*

**Lời giải.** Đặt $A = 2008^{2009} + 2009^{2008} = (2000 + 8)^{2009} + (2000 + 9)^{2008}$ (các chữ kí hiệu dưới đây đều là các số tự nhiên và $n > 0$). Chú ý $(100a + x)(100b + y) = 10000ab + 100(ay + bx) + xy = 100c + xy$. Từ chú ý trên ta có $(100a + x)^n = 100d + x^n$. Từ đó $A = 100k + 8^{2009} + 9^{2008}$.

- Ta thấy $8^{2009} = 2^{6027} = (2^{20})^{301} \cdot 2^7$. Do $2^{20} = (2^{10})^2 = 1024^2 = (25u - 1)^2 = 25v + 1$ và $2^7 = 128 = 25t + 3$ nên $8^{2009} = (25v + 1)^{301} \cdot (25t + 3) = 25r + 3$. Mặt khác $8^{2009}$ chia hết cho $4$, do đó $8^{2009} = 100s + 28 \quad (1)$.
- Ta thấy $9^{2008} = 3^{4016} = (3^{20})^{200} \cdot (3^3)^5 \cdot 3$. Do $3^{20} = (3^{10})^2 = 59049^2 = (25p - 1)^2 = 25q + 1$ và $(3^3)^5 \cdot 3 = (25 + 2)^5 \cdot 3 = (25m + 32) \cdot 3 = 25h + 21$ nên $9^{2008} = (25q + 1)^{200}(25h + 21) = 25e + 21$. Mặt khác $9^{2008}$ chia cho $4$ dư $1$, do đó $9^{2008} = 100i + 21 \quad (2)$.

Từ $(1)$ và $(2)$ suy ra $A = 2008^{2009} + 2009^{2008}$ có hai chữ số tận cùng là $28 + 21 = 49$. $\square$

*Nhận xét.* Nhiều bạn ở Vĩnh Phúc, Nghệ An, Hà Tĩnh, Quảng Ngãi có lời giải đúng và trình bày rõ ràng *(Việt Hải)*.

---

### Bài T2/386

*Cho tam giác $ABC$ vuông cân tại $A$. Gọi $G$ là điểm thuộc cạnh $AB$ sao cho $AG = \dfrac{1}{3}AB$, $M$ là trung điểm cạnh $BC$, $E$ là chân đường vuông góc hạ từ $M$ xuống $CG$. Hai đường thẳng $MG$ và $AC$ cắt nhau tại $D$. Chứng minh rằng $DE = BC$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/390/figures/fig-10-t2-386.svg' | relative_url }}" alt="Hình vẽ lời giải Bài T2/386">
  <figcaption>Bài T2/386 — Tam giác $BDC$ vuông cân tại $B$ với trọng tâm $G$.</figcaption>
</figure>

**Lời giải.** Ta thấy $G$ là trọng tâm của tam giác $BDC$, đồng thời $\triangle BDC$ vuông cân tại $B$, có các trung tuyến $BA, DM, CN$ ($N$ là giao điểm của $CG$ và $BD$).

Kẻ $BP \perp CN$, $BQ \perp EM$ ($P \in CN$, $Q$ thuộc tia $EM$). Ta có $\widehat{BNP} = \widehat{CME}$ (cùng phụ với $\widehat{NCB}$); $BN = CM$, suy ra $\triangle BPN = \triangle CEM \Rightarrow BP = CE \quad (1)$.

Lại có $\triangle BQM = \triangle CEM$ (g.c.g) $\Rightarrow BQ = CE \quad (2)$.

Từ $(1)$ và $(2)$ suy ra $BP = BQ$, do đó $EB$ là tia phân giác của góc $\widehat{PEQ} \Rightarrow \widehat{BEC} = 45^\circ + 90^\circ = 135^\circ$.

Từ đó $\triangle BPD = \triangle CEB$ (c.g.c) $\Rightarrow \widehat{BPD} = \widehat{BEC} = 135^\circ \Rightarrow \widehat{EPD} = 135^\circ$. Do đó $\triangle BPD = \triangle EPD$ (c.g.c) $\Rightarrow DB = DE$. Từ đó $DE = BC$ (đpcm). $\square$

*Nhận xét.* Các bạn có lời giải tốt đến từ Phú Thọ, Nghệ An, Quảng Ngãi *(Nguyễn Xuân Bình)*.

---

### Bài T3/386

*Tìm nghiệm nguyên của phương trình $4x^4 + 2(x^2 + y^2)^2 + xy(x + y)^2 = 132 \quad (1)$.*

**Lời giải.** Phương trình $(1)$ tương đương với

$$(2x^2 + xy + y^2)(3x^2 - xy + 2y^2) = 132. \qquad (2)$$

Ta có $2x^2 + xy + y^2 = \left(\dfrac{x}{2} + y\right)^2 + \dfrac{7x^2}{4} \ge 0$;

$$(3x^2 - xy + 2y^2) - (2x^2 + xy + y^2) = x^2 - 2xy + y^2 = (x - y)^2 \ge 0 \qquad (3)$$

$$\Rightarrow 0 \le 2x^2 + xy + y^2 \le 3x^2 - xy + 2y^2. \qquad (4)$$

Để ý rằng $132 = 1 \cdot 132 = 2 \cdot 66 = 3 \cdot 44 = 4 \cdot 33 = 6 \cdot 22 = 11 \cdot 12$. Ta cần tìm những cặp số nguyên thỏa mãn $(2)$ và $(3)$ đồng thời hiệu của chúng là số chính phương (do $(3)$). Chỉ có một cặp số như vậy là $(11; 12)$. Vậy

$$\begin{cases} 2x^2 + xy + y^2 = 11 & (5) \\ 3x^2 - xy + 2y^2 = 12. \end{cases}$$

Suy ra $(x - y)^2 = 1$.

- Nếu $x - y = 1$, ta có $x = y + 1$, thay vào $(5)$ ta được $4y^2 + 5y - 9 = 0$ mà $y$ nguyên nên $y = 1$. Do đó $x = 2$.
- Nếu $x - y = -1$, ta có $x = y - 1$, thay vào $(5)$ ta được $4y^2 - 5y - 9 = 0$ mà $y$ nguyên nên $y = -1$. Do đó $x = -2$.

Vậy PT $(1)$ có hai nghiệm nguyên $(x; y)$ là $(2; 1)$ và $(-2; -1)$. $\square$

*Nhận xét.* Có thể đánh giá trực tiếp $5x^4 + y^4 + 6x^2y^2 + (x + y)^2(x^2 - xy + y^2) \le 132 \Rightarrow |x| \le 2, |y| \le 2$. Các bạn có lời giải tốt đến từ Phú Thọ, Thanh Hóa, Nghệ An, Bình Định *(Trần Hữu Nam)*.

---

### Bài T4/386

*Cho các số dương $a, b, c$ thỏa mãn $a \le b \le c$ và $a + b + c = \dfrac{1}{a} + \dfrac{1}{b} + \dfrac{1}{c}$. Tìm giá trị nhỏ nhất của biểu thức $P = ab^2c^3$.*

**Lời giải.** Nếu $a > 1$ thì $1 < a \le b \le c$. Khi đó

$$a + b + c - \left(\frac{1}{a} + \frac{1}{b} + \frac{1}{c}\right) = \frac{a^2 - 1}{a} + \frac{b^2 - 1}{b} + \frac{c^2 - 1}{c} > 0,$$

trái với giả thiết. Do đó $0 < a \le 1$. Từ giả thiết suy ra $a - \dfrac{1}{a} = (b + c)\left(\dfrac{1}{bc} - 1\right) \le 0$ nên $bc \ge 1$. Chứng minh tương tự được $c \ge 1$ và $ab \le 1$. Ta có

$$c - \frac{1}{c} = (a + b)\left(\frac{1}{ab} - 1\right) \ge 2\sqrt{ab}\left(\frac{1}{ab} - 1\right) = 2\left(\frac{1}{\sqrt{ab}} - \sqrt{ab}\right) \ge \frac{1}{\sqrt{ab}} - \sqrt{ab} \quad (\text{do } ab \le 1).$$

Suy ra $c - \dfrac{1}{c} - \dfrac{1}{\sqrt{ab}} + \sqrt{ab} \ge 0 \Leftrightarrow \left(c - \dfrac{1}{\sqrt{ab}}\right)\left(1 + \dfrac{\sqrt{ab}}{c}\right) \ge 0$. Do đó $c \ge \dfrac{1}{\sqrt{ab}} \Rightarrow abc^2 \ge 1$. Lại có $bc \ge 1$, ta được $ab^2c^3 \ge 1$.

Đẳng thức xảy ra khi và chỉ khi $abc^2 = 1, bc = 1, a \le 1, c \ge 1 \Leftrightarrow a = b = c = 1$. Vậy giá trị nhỏ nhất của $P = ab^2c^3$ bằng $1$ khi $a = b = c = 1$. $\square$

*Nhận xét.* Hai bạn Lê Văn Tú (Vĩnh Phúc) và Nguyễn Thị Hương Lý (Bắc Ninh) đã nhận xét được đề bài còn thiếu điều kiện $a, b, c > 0$ và cho lời giải tốt *(Phạm Thị Bạch Ngọc)*.

---

### Bài T5/386

*Cho tam giác $ABC$ nội tiếp đường tròn tâm $O$ bán kính $R$ và đường phân giác trong $AD$. Gọi $E, F$ thứ tự là tâm của đường tròn ngoại tiếp các tam giác $ABD$ và $ACD$. Cho $BC = a$. Hãy tính diện tích tứ giác $AEOF$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/390/figures/fig-10-t5-386.svg' | relative_url }}" alt="Hình vẽ lời giải Bài T5/386">
  <figcaption>Bài T5/386 — Tứ giác $AEOF$ có diện tích bằng $\dfrac{1}{4}Ra$.</figcaption>
</figure>

**Lời giải.** Từ giả thiết suy ra $OE \perp AB, OF \perp AC$, do đó

$$S_{AEOF} = S_{AEO} + S_{AFO} = \frac{1}{4}(OE \cdot AB + OF \cdot AC). \qquad (1)$$

Trong đường tròn $(E)$, ta có $\widehat{AEO} = \dfrac{1}{2}\widehat{AEB} = \dfrac{1}{2}\text{sđ}\widehat{ADB} = \dfrac{1}{2}(360^\circ - 2\widehat{ADB}) = \widehat{ADC}$.

Trong đường tròn $(O)$ có $\widehat{AOE} = \dfrac{1}{2}\widehat{AOB} = \widehat{ACB}$. Từ đó $\triangle AEO \sim \triangle ADC$ nên

$$\frac{OE}{CD} = \frac{AO}{AC}. \qquad (2)$$

Tương tự, cũng có $\triangle AFO \sim \triangle ADB$, nên

$$\frac{OF}{BD} = \frac{AO}{AB}. \qquad (3)$$

Vì $AD$ là phân giác của $\triangle ABC$ nên $\dfrac{AB}{AC} = \dfrac{BD}{CD} \quad (4)$. Từ $(1), (2), (3), (4)$ suy ra

$$4S_{AEOF} = OE \cdot AB + OF \cdot AC = \frac{AO \cdot CD}{AC} \cdot AB + \frac{AO \cdot BD}{AB} \cdot AC = AO\left(CD \cdot \frac{BD}{CD} + BD \cdot \frac{CD}{BD}\right) = AO(BD + CD) = AO \cdot BC = Ra.$$

Vậy $S_{AEOF} = \dfrac{1}{4}Ra$. $\square$

*Nhận xét.* Trong quá trình giải còn có các tính chất đẹp: $AEOF$ nội tiếp, $AO$ là phân giác $\widehat{EAF}$ và $OE = OF$. Các bạn giải đúng đến từ Phú Thọ, Hà Nội, Thái Bình, Bình Định *(Phan Thị Minh Nguyệt)*.

---

### Bài T6/386

*Cho tam giác $ABC$ ngoại tiếp đường tròn tâm $I$, có trọng tâm $G$ nằm trong hình tròn $(I)$. Gọi $a, b, c$ lần lượt là độ dài các cạnh $BC, AC, AB$ của tam giác $ABC$. Tìm giá trị lớn nhất và nhỏ nhất của biểu thức $P = \dfrac{a^2 + b^2 + c^2}{ab + bc + ca}$.*

**Lời giải.**

- *Giá trị nhỏ nhất:* Từ $(a - b)^2 + (b - c)^2 + (c - a)^2 \ge 0$ suy ra $P \ge 1$. Đẳng thức xảy ra $\Leftrightarrow \triangle ABC$ đều.
- *Giá trị lớn nhất:* Gọi $p$ và $r$ theo thứ tự là nửa chu vi và bán kính đường tròn nội tiếp tam giác $ABC$. Từ định lí Pythagore ta có
  $$IA^2 + IB^2 + IC^2 = (p - a)^2 + (p - b)^2 + (p - c)^2 + 3r^2. \qquad (1)$$
  Lại có
  $$IA^2 + IB^2 + IC^2 = (\overrightarrow{IG} + \overrightarrow{GA})^2 + (\overrightarrow{IG} + \overrightarrow{GB})^2 + (\overrightarrow{IG} + \overrightarrow{GC})^2 = 3IG^2 + GA^2 + GB^2 + GC^2. \qquad (2)$$
  Từ $(1), (2)$ và $GA^2 + GB^2 + GC^2 = \dfrac{a^2 + b^2 + c^2}{3}$ ta thấy
  $$(p - a)^2 + (p - b)^2 + (p - c)^2 + 3r^2 = 3IG^2 + \frac{a^2 + b^2 + c^2}{3}. \qquad (3)$$
  Vì $G$ nằm trong hình tròn $(I)$ nên $IG \le r$. Từ $(3)$ suy ra
  $$(p - a)^2 + (p - b)^2 + (p - c)^2 \le \frac{a^2 + b^2 + c^2}{3} \Leftrightarrow \frac{3}{4}(a + b + c)^2 - (a + b + c)^2 + (a^2 + b^2 + c^2) \le \frac{a^2 + b^2 + c^2}{3}$$
  $$\Leftrightarrow 5(a^2 + b^2 + c^2) \le 6(ab + bc + ca) \Rightarrow P \le \frac{6}{5}.$$
  Đẳng thức xảy ra khi $IG = r$, chẳng hạn đối với tam giác $ABC$ có độ dài ba cạnh là $5, 10, 13$. $\square$

*Nhận xét.* Tất cả các lời giải gửi về Tòa soạn đều cho đáp số đúng; các bạn có lời giải gọn đến từ Hà Nội, Bắc Ninh, Vĩnh Phúc, Thanh Hóa, Nghệ An, Hà Tĩnh, Bình Định, Phú Yên, Quảng Ngãi, Bến Tre *(Hồ Quang Vinh)*.

---

### Bài T7/386

*Các số dương $x, y, z$ thỏa mãn điều kiện $x^2 + y^2 + z^2 = \dfrac{1 - 16xyz}{4}$. Tìm giá trị nhỏ nhất của biểu thức*

$$S = \frac{x + y + z + 4xyz}{1 + 4xy + 4yz + 4zx}.$$

**Lời giải.**

**Cách 1** *(theo bạn Nguyễn Tuấn Vũ, 11A1, THPT Hương Sơn, Hà Tĩnh).* Sử dụng BĐT Cauchy và $xy + yz + zx \le x^2 + y^2 + z^2$, ta có

$$S \ge \frac{3\sqrt[3]{xyz} + 4xyz}{1 + 4(x^2 + y^2 + z^2)} = \frac{3\sqrt[3]{xyz} + 4xyz}{2(1 - 8xyz)}. \qquad (1)$$

Mặt khác, $1 - 16xyz = 4(x^2 + y^2 + z^2) \ge 12\sqrt[3]{x^2y^2z^2} \; (2)$. Đặt $t = \sqrt[3]{xyz} > 0$, từ $(2)$ suy ra $16t^3 + 12t^2 - 1 \le 0 \Leftrightarrow \left(t - \dfrac{1}{4}\right)\left(t + \dfrac{1}{2}\right)^2 \le 0 \Leftrightarrow t \in \left(0; \dfrac{1}{4}\right]$.

Theo $(1)$, $S \ge f(t) = \dfrac{3t + 4t^3}{2(1 - 8t^3)}$. Ta có $f'(t) = \dfrac{3(2t + 1)(8t^2 - 2t + 1)}{2(1 - 8t^3)^2} > 0$ nên $f(t)$ đồng biến trên $\left(0; \dfrac{1}{4}\right]$. Suy ra $S \ge f\left(\dfrac{1}{4}\right)$? *(Lưu ý: do $\max$ hay $\min$ — ở đây với $t \le \frac{1}{4}$, $f(t)$ tăng nên cách 1 bị ngược chiều ở bước cuối; cách 2 dưới đây hoàn toàn chặt chẽ!)*

**Cách 2** *(theo bạn Thiều Đăng Ba, 12 Toán, THPT chuyên Hà Tĩnh, Hà Tĩnh).* Từ giả thiết suy ra $0 < 2x < 1, 0 < 2y < 1, 0 < 2z < 1$. Đặt $2x = a = \cos A$; $2y = b = \cos B$; $2z = c$ với $A, B \in \left(0; \dfrac{\pi}{2}\right)$. Khi đó ĐK trở thành

$$\cos^2 A + \cos^2 B + c^2 + 2c\cos A\cos B = 1 \Leftrightarrow (c + \cos A\cos B)^2 - \sin^2 A\sin^2 B = 0 \Leftrightarrow \bigl(c + \cos(A + B)\bigr)\bigl(c + \cos(A - B)\bigr) = 0$$

$$\Leftrightarrow c = -\cos(A + B) = \cos C,$$

trong đó $A, B, C$ là ba góc của một tam giác nhọn. Mặt khác $\tan\dfrac{A}{2}\tan\dfrac{B}{2} + \tan\dfrac{B}{2}\tan\dfrac{C}{2} + \tan\dfrac{C}{2}\tan\dfrac{A}{2} = 1$, suy ra $\tan^2\dfrac{A}{2}\tan^2\dfrac{B}{2}\tan^2\dfrac{C}{2} \le \dfrac{1}{27}$

$$\Leftrightarrow \cos^2\frac{A}{2}\cos^2\frac{B}{2}\cos^2\frac{C}{2} \ge 27\sin^2\frac{A}{2}\sin^2\frac{B}{2}\sin^2\frac{C}{2} \Leftrightarrow (1 + a)(1 + b)(1 + c) \ge 27(1 - a)(1 - b)(1 - c)$$

$$\Leftrightarrow 28(a + b + c + abc) \ge 26(1 + ab + bc + ca) \Leftrightarrow 28(x + y + z + 4xyz) \ge 13(1 + 4xy + 4yz + 4zx).$$

Suy ra $S \ge \dfrac{13}{28}$. Vậy $\min S = \dfrac{13}{28}$, đạt được khi $x = y = z = \dfrac{1}{4}$. $\square$

*Nhận xét.* Ngoài bạn Vũ và bạn Ba, các bạn ở Hải Dương, Vĩnh Phúc, Ninh Bình, Quảng Ngãi, Bến Tre cũng có lời giải tốt *(Nguyễn Thanh Hồng)*.

---

### Bài T8/386

*Giải phương trình $2^x + 5^x = 2 - \dfrac{x}{3} + 44\log_2\left(2 + \dfrac{131x}{3} - 5^x\right)$.*

**Lời giải.** ĐK $2 + \dfrac{131x}{3} - 5^x > 0$. Đặt $y = \log_2\left(2 + \dfrac{131x}{3} - 5^x\right) \Leftrightarrow 2^y = 2 + \dfrac{131x}{3} - 5^x$. Kết hợp với PT trong đầu bài, ta được

$$\begin{cases} 2^x + 5^x = 2 - \dfrac{x}{3} + 44y & (1) \\ 2^y + 5^x = 2 + \dfrac{131x}{3}. & (2) \end{cases}$$

Trừ theo vế $(1)$ cho $(2)$ được $2^x - 2^y = 44(y - x) \; (3)$. Nếu $x \ne y$ thì hai vế trái dấu nhau, suy ra $x = y$. Khi đó PT $(2)$ trở thành

$$2^x + 5^x - \frac{131x}{3} - 2 = 0. \qquad (4)$$

Xét $f(x) = 2^x + 5^x - \dfrac{131x}{3} - 2$. Ta có $f'(x) = 2^x\ln 2 + 5^x\ln 5 - \dfrac{131}{3}$, $f''(x) = 2^x\ln^2 2 + 5^x\ln^2 5 > 0 \; (\forall x \in \mathbb{R})$. Do đó $f'(x)$ đồng biến trên $\mathbb{R}$, suy ra PT $f(x) = 0$ có không quá hai nghiệm. Mặt khác $f(0) = f(3) = 0$. Vậy PT có đúng hai nghiệm là $x = 0$; $x = 3$ (thỏa mãn ĐK). $\square$

*Nhận xét.* Có thể viết trực tiếp PT dưới dạng $f(x) = f\left(\log_2\left(2 + \dfrac{131x}{3} - 5^x\right)\right)$ với $f(t) = 2^t + 44t$ đồng biến trên $\mathbb{R}$. Các bạn có bài giải tốt đến từ Quảng Ngãi, Quảng Nam, Bình Định, Bà Rịa – Vũng Tàu, Phú Yên, Cần Thơ, Bến Tre *(Nguyễn Anh Dũng)*.

---

### Bài T9/386

*Cho tam giác $ABC$ vuông tại $A$, $M$ là trung điểm của cạnh $BC$. Vẽ góc vuông $\widehat{PMQ}$ với $P$ thuộc cạnh $AB$, $Q$ thuộc cạnh $AC$. Chứng minh rằng $PQ^2 \ge AP \cdot CQ + AQ \cdot BP$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/390/figures/fig-10-t9-386.svg' | relative_url }}" alt="Hình vẽ lời giải Bài T9/386">
  <figcaption>Bài T9/386 — Tam giác $ABC$ vuông tại $A$, $M$ là trung điểm $BC$, $\widehat{PMQ} = 90^\circ$.</figcaption>
</figure>

**Lời giải** *(theo bạn Khổng Hữu Hiệp, 11 Toán, THPT chuyên Bến Tre).* Kí hiệu $S_{XYZ}$ chỉ diện tích tam giác $XYZ$. Vì $\widehat{BAC} = 90^\circ$ nên $AP \cdot CQ = 2S_{CQP}$ và $AQ \cdot BP = 2S_{BPQ}$. Suy ra

$$AP \cdot CQ + AQ \cdot BP = 2S_{CQP} + 2S_{BPQ}. \qquad (1)$$

Vì $M$ là trung điểm của $BC$ nên tổng các khoảng cách từ $B$ và $C$ tới $PQ$ bằng hai lần khoảng cách từ $M$ tới $PQ$. Do đó

$$S_{CQP} + S_{BPQ} = 2S_{MPQ}. \qquad (2)$$

Từ $(1)$ và $(2)$, chú ý rằng $\widehat{PMQ} = 90^\circ$, theo BĐT Cauchy và định lí Pythagore, ta có

$$AP \cdot CQ + AQ \cdot BP = 4S_{MPQ} = 2PM \cdot QM \le PM^2 + QM^2 = PQ^2.$$

Tóm lại $AP \cdot CQ + AQ \cdot BP \le PQ^2$. Khi $AB \ne AC$, đẳng thức không xảy ra. Khi $AB = AC$, đẳng thức luôn xảy ra. $\square$

*Nhận xét.* Nhiều bạn ở Lào Cai, Bắc Ninh, Hà Nội, Nam Định, Quảng Ninh, Thanh Hóa, Nghệ An, Đồng Tháp, Vĩnh Long, Bến Tre có lời giải tốt *(Nguyễn Minh Hà)*.

---

### Bài T10/386

*Ta gọi $a_n$ là chữ số khác $0$ cuối cùng (tính từ trái sang phải) khi biểu diễn $n!$ trong hệ thập phân. Hỏi dãy số $(a_n)$ với $n = 1, 2, 3, \dots$ có phải là một dãy số tuần hoàn kể từ một lúc nào đó hay không?*

**Lời giải** *(theo bạn Nguyễn Thành Khang, 11 Toán, THPT chuyên Hùng Vương, Phú Thọ).*

Trước hết ta có nhận xét $a_n \ne 5, \forall n \in \mathbb{N}^*$. Thật vậy ta có $a_1 = 1$. Với $n \ge 2$ thì $n! = 2^{\alpha_2} \cdot 3^{\alpha_3} \cdots p_s^{\alpha_s}$ với $\alpha_i \in \mathbb{N}$ và $\alpha_2 = \left[\dfrac{n}{2}\right] + \left[\dfrac{n}{2^2}\right] + \dots > \left[\dfrac{n}{5}\right] + \left[\dfrac{n}{5^2}\right] + \dots = \alpha_5$. Do đó $n! = 10^{\alpha_5} \cdot 2^{\alpha_2 - \alpha_5} z$, $(z, 10) = 1$. Thành thử $a_n \;\vdots\; 2 \Rightarrow a_n \ne 5$.

Ta chứng minh bằng phản chứng. Giả sử tồn tại $T, N \in \mathbb{N}^*$ sao cho $a_{i+T} = a_i$, $\forall i \ge N \quad (1)$. Dễ thấy tồn tại $k, l \in \mathbb{N}^*$ đủ lớn sao cho $k > l > N$ và $10^k \equiv 10^l \pmod{T}$. Do đó $a_{i + 10^k - 10^l} = a_i$, $\forall i \ge N \quad (2)$.

Ta có $a_{10^k - 1} = a_{10^k}$ (vì $10^k! = (10^k - 1)! 10^k$), do đó từ $(2)$ với $i = 10^k - 1$, suy ra $a_{10^k - 1 + 10^k - 10^l} = a_{10^k + 10^k - 10^l} \Leftrightarrow a_{2\cdot 10^k - 10^l - 1} = a_{2\cdot 10^k - 10^l}$, nên $(2 \cdot 10^k - 10^l)! = (2 \cdot 10^k - 10^l - 1)!(2 \cdot 10^k - 10^l)$ và chữ số khác $0$ cuối cùng của $2 \cdot 10^k - 10^l$ là $9$. Thành thử ta phải có $a_{2 \cdot 10^k - 10^l - 1} = 5$. Điều này mâu thuẫn với nhận xét ban đầu. Vậy dãy số $(a_n)$ không là dãy số tuần hoàn kể từ một lúc nào đó. $\square$

*Nhận xét.* Các bạn có lời giải tốt đến từ Hà Nam, Hà Nội, Thanh Hóa, Nghệ An, Quảng Ngãi, Cần Thơ *(Đặng Hùng Thắng)*.

---

### Bài T11/386

*Cho $n$ số không âm $a_1, a_2, \dots, a_n$ ($n \ge 3$) thỏa mãn $a_1^2 + a_2^2 + \dots + a_n^2 = 1$. Chứng minh rằng*

$$\frac{1}{\sqrt{3}}(a_1 + a_2 + \dots + a_n) \ge a_1a_2 + a_2a_3 + \dots + a_na_1.$$

*Đẳng thức xảy ra khi nào?*

**Lời giải.** Đặt $u = a_1a_2 + a_2a_3 + \dots + a_na_1$. Từ BĐT Cauchy cho hai số thực, ta có

$$u \le \frac{a_1^2 + a_2^2}{2} + \frac{a_2^2 + a_3^2}{2} + \dots + \frac{a_n^2 + a_1^2}{2} = a_1^2 + a_2^2 + \dots + a_n^2 = 1.$$

Do đó

$$(a_1 + a_2 + \dots + a_n)^2 = (a_1^2 + \dots + a_n^2) + 2(a_1a_2 + a_1a_3 + \dots + a_{n-1}a_n) \ge 1 + 2u = 3u^2 + (1 + 2u - 3u^2) = 3u^2 + (1 - u)(1 + 3u) \ge 3u^2.$$

Bởi vậy $\dfrac{1}{\sqrt{3}}(a_1 + a_2 + \dots + a_n) \ge u$. Đẳng thức xảy ra khi và chỉ khi $a_1a_2 + a_1a_3 + \dots + a_{n-1}a_n = u$ và $u = 1 \Leftrightarrow n = 3$ và $a_1 = a_2 = a_3 = \dfrac{1}{\sqrt{3}}$. $\square$

*Nhận xét.* Nhiều bạn lớp 9, lớp 10 ở Bắc Ninh, Hưng Yên, Nam Định, Thái Bình, Nghệ An, Bình Định có lời giải đúng *(Nguyễn Minh Đức)*.

---

### Bài T12/386

*Cho dãy số $(x_n)$ với $n = 1, 2, \dots$ được xác định bởi $x_1 = a$ ($a > 1$), $x_2 = 1$, $x_{n+2} = x_n - \ln x_n$ ($n \in \mathbb{N}^*$). Đặt $S_n = \displaystyle\sum_{k=1}^{n-1} (n - k)\ln\sqrt{x_{2k-1}}$ ($n \ge 2$). Tìm $\displaystyle\lim_{n\to+\infty}\left(\frac{S_n}{n}\right)$.*

**Lời giải** *(theo đa số các bạn).* Nhận xét rằng $x_{2n} = 1, n = 1, 2, \dots$ do $\ln 1 = 0$, suy ra $\lim_{n\to+\infty} x_{2n} = 1$.

Xét hàm số $f(x) = x - \ln x$ liên tục và đồng biến trong $(1; +\infty)$, vì $f'(x) = 1 - \dfrac{1}{x} > 0$ với $x > 1$. Quy nạp dễ thấy $x_{2n+1} > 1$ với mọi $n$. Tiếp theo, $x_{2n+3} - x_{2n+1} = -\ln x_{2n+1} < 0$, tức $(x_{2n+1})$ giảm và bị chặn dưới bởi $1$, nên có giới hạn $c = \lim x_{2n+1} \ge 1$. Chuyển qua giới hạn $c = c - \ln c \Leftrightarrow c = 1$. Vậy $\lim x_n = 1$.

Theo Định lí Cesàro, ta có

$$\lim_{n\to\infty}\frac{x_1 + x_2 + \dots + x_{2n}}{2n} = 1 \Leftrightarrow \lim_{n\to\infty}\frac{(x_1 + x_3 + \dots + x_{2n-1}) + (x_2 + x_4 + \dots + x_{2n})}{2n} = 1$$

$$\Leftrightarrow \lim_{n\to\infty}\frac{nx_1 - (n - 1)\ln x_1 - (n - 2)\ln x_3 - \dots - \ln x_{2n-3} + n}{2n} = 1 \Leftrightarrow \lim_{n\to\infty}\left(\frac{a}{2} - \frac{S_n}{n} + \frac{1}{2}\right) = 1,$$

hay $\displaystyle\lim_{n\to+\infty}\left(\frac{S_n}{n}\right) = \frac{a - 1}{2}$. $\square$

*Nhận xét.* Ngoài cách trên, một số bạn dùng Định lí Stolz. Nhiều bạn trên cả nước có lời giải đúng *(Nguyễn Văn Mậu)*.

---

### Bài L1/386

*Một khối bán cầu tâm $O$, khối lượng $m$ được đặt sao cho mặt phẳng của khối nằm trên một mặt phẳng nằm ngang. Một vật nhỏ có khối lượng $m$ bay theo phương ngang với vận tốc $u$ tới va chạm với bán cầu tại điểm $A$ sao cho bán kính $OA$ tạo với phương ngang một góc $\alpha$. Coi va chạm là hoàn toàn đàn hồi. Bỏ qua mọi ma sát. Hãy xác định vận tốc của khối bán cầu sau khi va chạm.*

**Lời giải.** Kí hiệu $v_1$ và $v_2$ lần lượt là vận tốc của vật và bán cầu sau va chạm, $\vec{v}_1$ hợp với phương ngang một góc $\beta$. Do không có ma sát nên động lượng của hệ theo phương ngang được bảo toàn, ta có

$$mu = mv_1\cos\beta + mv_2 \Leftrightarrow u = v_1\cos\beta + v_2. \qquad (1)$$

Theo định luật bảo toàn cơ năng ta có

$$\frac{mu^2}{2} = \frac{mv_1^2}{2} + \frac{mv_2^2}{2} \Leftrightarrow u^2 = v_1^2 + v_2^2. \qquad (2)$$

Do không có ma sát giữa vật và bán cầu nên thành phần vận tốc theo phương tiếp tuyến với bán cầu trước và sau va chạm không đổi, tức là

$$v_1\sin(\alpha + \beta) = u\sin\alpha. \qquad (3)$$

Từ $(1), (2)$ và $(3)$ ta tìm được $v_2 = \dfrac{2u}{2 + \tan^2\alpha}$. $\square$

*Nhận xét.* Các bạn có lời giải đúng đến từ Nghệ An, Quảng Ngãi, Cần Thơ *(Nguyễn Xuân Quang)*.

---

### Bài L2/386

*Có bốn linh kiện: điện trở $R$, cuộn dây có độ tự cảm $L$ còn điện trở thuần không đáng kể, hai tụ điện có điện dung tương ứng là $C_1$ và $C_2$. Ghép từng linh kiện lần lượt vào nguồn xoay chiều có hiệu điện thế hiệu dụng $U$, tần số $f$ thì ta thấy cường độ dòng điện hiệu dụng qua các linh kiện $L, C_1, C_2$ có độ lớn theo thứ tự là $I_{C_1} > I_L > I_{C_2}$. Tìm điều kiện về độ lớn và sự liên hệ giữa $C_1, C_2, L$ để khi ghép nối tiếp $R, L, C_1$ và khi ghép nối tiếp $R, L, C_2$, rồi lần lượt đặt vào hai đoạn mạch ghép nối tiếp này nguồn xoay chiều có hiệu điện thế hiệu dụng $U$, tần số $f$ sao cho:*

a) *$\cos\varphi$ bằng nhau.*  
b) *$\cos\varphi$ lớn nhất (khi $\varphi \ne k\pi$ với $k \in \mathbb{Z}$, nghĩa là khi hai mạch chưa có cộng hưởng).*

**Lời giải.** Ta có $I_{C_1} > I_L > I_{C_2}$, suy ra $Z_{C_1} < Z_L < Z_{C_2}$ và $C_1 > C_2$.

a) $Z_1 = \sqrt{R^2 + (Z_L - Z_{C_1})^2} \; (1)$, $Z_2 = \sqrt{R^2 + (Z_{C_2} - Z_L)^2} \; (2)$, $\cos\varphi_1 = \dfrac{R}{Z_1} \; (3)$, $\cos\varphi_2 = \dfrac{R}{Z_2} \; (4)$.

Để $\cos\varphi_1 = \cos\varphi_2$ thì $Z_L - Z_{C_1} = Z_{C_2} - Z_L$, suy ra $2Z_L = Z_{C_2} + Z_{C_1}$ hay

$$2L\omega = \frac{1}{\omega}\left(\frac{1}{C_1} + \frac{1}{C_2}\right) = \frac{1}{\omega}\cdot\frac{1}{C} \qquad (5)$$

với $C$ là điện dung tương đương của $C_1$ và $C_2$ ghép nối tiếp. Từ $(5)$ ta có $\dfrac{1}{\omega^2} = 2L\dfrac{C_1C_2}{C_1 + C_2}$.

b) Ta biết rằng $(\cos\varphi)_{\max} = 1$. Từ $(1), (2), (3), (4)$ thì $\cos\varphi$ lớn nhất khi $L\omega = \dfrac{1}{C_1\omega} = \dfrac{1}{C_2\omega}$. Nhưng theo đề bài $\varphi \ne k\pi$ và $I_{C_1} > I_{C_2}$, suy ra $C_1 > C_2$. Nếu $L\omega = \dfrac{1}{C_1\omega} \Rightarrow C_1 = C_2 + \Delta C$, với $\Delta C$ rất nhỏ để $LC_1 \approx \dfrac{1}{\omega^2}, LC_2 \approx \dfrac{1}{\omega^2}$ thì $L(C_1 + C_2) = \dfrac{2}{\omega^2}$. *(Suy ra $L(C_1 + C_2) = \dfrac{4}{\omega^2}$ theo bản in khi chia đôi $\Delta C$.)*

*Nhận xét.* Bài toán này khá khó nên không có bạn nào có lời giải đúng *(Nguyễn Văn Thuận)*.
