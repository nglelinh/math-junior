---
layout: thtt_article
title: "Giải bài kì trước (Số 508 – tháng 10/2019)"
slug: 07-giai-bai-ki-truoc-so-508
section: "Giải bài kì trước"
author: "Ban Biên tập & Cộng tác viên"
issue: 512
month: "02"
year: 2020
magazine_pages: "22–31"
pages: [24, 25, 26, 27, 28, 29, 30, 31, 32, 33]
lang: vi
permalink: /thtt/512/07-giai-bai-ki-truoc-so-508/
---

<figure class="thtt-fig thtt-header">
<img src="{{ '/public/thtt/512/photos/header-giai-bai-ki-truoc.webp' | relative_url }}" alt="Chuyên mục Giải bài kì trước">
</figure>

### Bài T1/508 (Lớp 6)

*Cho $A = 11 \cdot 13 \cdot 15 + 13 \cdot 15 \cdot 17 + \cdots + 91 \cdot 93 \cdot 95 + 93 \cdot 95 \cdot 97$. Hỏi $A$ có chia hết cho $5$ không?*

**Lời giải.** Ta chứng minh kết luận mạnh hơn: *Chứng minh rằng số $A$ chia hết cho $180 = 4 \cdot 5 \cdot 9$.*

Mỗi số hạng của tổng $A$ có dạng $a_n = (2n + 1)(2n + 3)(2n + 5)$, trong đó $n$ lấy các giá trị là các số nguyên liên tiếp từ $5$ đến $46$, tức là có $42$ số hạng.

*Cách 1.* Ta thấy:

$$8a_n = 8(2n + 1)(2n + 3)(2n + 5) = (2n + 1)(2n + 3)(2n + 5)[2n + 7 - (2n - 1)]$$

$$= (2n + 1)(2n + 3)(2n + 5)(2n + 7) - (2n - 1)(2n + 1)(2n + 3)(2n + 5).$$

Cho $n$ lấy giá trị các số nguyên liên tiếp từ $5$ đến $46$ ta được:

$$8A = 93 \cdot 95 \cdot 97 \cdot 99 - 9 \cdot 11 \cdot 13 \cdot 15 = 99 \cdot 5(93 \cdot 19 \cdot 97 - 13 \cdot 3) = 11 \cdot 9 \cdot 5 \cdot 171360 = 11 \cdot 9 \cdot 25 \cdot 4 \cdot 8 \cdot 1071 = 8 \cdot 900 \cdot 11781,$$

suy ra $A = 900 \cdot 11781 = 180 \cdot 58905$, tức là số $A$ chia hết cho $180$.

*Cách 2.*
- Tổng $A$ có $42$ số hạng. Tổng hai số hạng liên tiếp của $A$ là:

$$a_n + a_{n+1} = (2n + 1)(2n + 3)(2n + 5) + (2n + 3)(2n + 5)(2n + 7) = 4(n + 2)(2n + 3)(2n + 5) \;\vdots\; 4,$$

mà $A$ có $21$ tổng hai số hạng liên tiếp nên $A$ chia hết cho $4$.
- Chia $42$ số hạng của $A$ thành $9$ bộ, $8$ bộ đầu mỗi bộ có $5$ số hạng liên tiếp, bộ thứ $9$ có hai số hạng. Xét năm số hạng liên tiếp của mỗi bộ (trong $8$ bộ) là $a_n, a_{n+1}, a_{n+2}, a_{n+3}, a_{n+4}$ trong đó $n = 5k$ với $k = 1, 2, \ldots, 8$, thì ba số hạng đầu $a_n, a_{n+1}, a_{n+2}$ đều chứa thừa số $2n + 5 = 5(2k + 1)$ chia hết cho $5$. Tổng hai số hạng còn lại $a_{n+3} + a_{n+4} = (2n + 9)(2n + 11)(4n + 20)$ cũng chia hết cho $5$ vì $4n + 20 = 4 \cdot 5k + 20 = 5 \cdot 4(k + 1)$. Bộ thứ $9$ có hai số hạng cuối $91 \cdot 93 \cdot 95$ và $93 \cdot 95 \cdot 97$ đều chia hết cho $5$. Do đó $A \;\vdots\; 5$.
- Chia $42$ số hạng của $A$ thành $14$ bộ ba số hạng liên tiếp dạng $a_n, a_{n+1}, a_{n+2}$, trong đó mỗi số hạng đều chứa thừa số $2n + 5$ chia hết cho $3$ (ứng với $n = 5, 8, 11, \ldots, 44$). Xét tổng ba số hạng liên tiếp:

$$a_n + a_{n+1} + a_{n+2} = (2n + 5)[(4n + 8)(2n + 3) + (2n + 7)(2n + 9)] = 3(2n + 5)(4n^2 + 20n + 29) \;\vdots\; 9.$$

Do đó $A \;\vdots\; 9$. Vì $4, 5, 9$ đôi một nguyên tố cùng nhau nên $A \;\vdots\; 4 \cdot 5 \cdot 9 = 180$.

*(Nhận xét & tổng hợp lời giải đúng từ các tỉnh Hà Nội, Nghệ An, Quảng Trị, Phú Yên, Quảng Ngãi — Nguyễn Việt Hải).*

---

### Bài T2/508 (Lớp 7)

*Tìm $2019$ số mà mỗi số có giá trị tuyệt đối không lớn hơn $0{,}5$ và tổng của ba số bất kỳ là một số nguyên.*

**Lời giải.** Gọi các số cần tìm là $x_1, x_2, \ldots, x_{2019}$. Theo đề bài ta có $-0{,}5 \le x_1, x_2, \ldots, x_{2019} \le 0{,}5$.

Giả sử trong $2019$ số này có ít nhất hai số khác nhau. Không mất tính tổng quát, gọi hai số đó là $x_1, x_2$ ($x_1 > x_2$). Ta có $x_1 + x_3 + x_4$, $x_2 + x_3 + x_4$ là các số nguyên nên $(x_1 + x_3 + x_4) - (x_2 + x_3 + x_4) = x_1 - x_2$ là số nguyên. Mà $0 < x_1 - x_2 \le 1$ nên $x_1 - x_2 = 1$. Do đó $x_1 = 0{,}5; x_2 = -0{,}5$.

Ta lại có $x_1 + x_2 + x_3 = x_3$ là số nguyên. Mà $-0{,}5 \le x_3 \le 0{,}5$ nên $x_3 = 0$. Tương tự $x_4 = 0$. Khi đó $x_1 + x_3 + x_4 = 0{,}5$ không là số nguyên (mâu thuẫn).

Vậy giả sử trên là sai, suy ra $x_1 = x_2 = \cdots = x_{2019}$. Mà $-1{,}5 \le x_1 + x_2 + x_3 \le 1{,}5$ và $3x_1 = x_1 + x_2 + x_3$ là số nguyên, do đó:

$$3x_1 \in \{-1; 0; 1\} \Rightarrow x_1 \in \left\{-\frac{1}{3}; 0; \frac{1}{3}\right\}.$$

Vậy $x_1 = x_2 = \cdots = x_{2019} = 0$, hoặc $x_1 = x_2 = \cdots = x_{2019} = -\dfrac{1}{3}$, hoặc $x_1 = x_2 = \cdots = x_{2019} = \dfrac{1}{3}$.

*(Nhận xét & tuyên dương các bạn có kết quả đúng — Nguyễn Thị Thùy Linh).*

---

### Bài T3/508

*Cho $x, y, z$ là các số thực dương, tìm giá trị nhỏ nhất của biểu thức:*

$$P = x^2 + y^2 + z^2 + \frac{x^3}{x^2 + y^2} + \frac{y^3}{y^2 + z^2} + \frac{z^3}{z^2 + x^2} - \frac{7}{6}(x + y + z).$$

**Lời giải.** Nhận thấy $x^2 + y^2 \ge 2xy > 0$ nên $\dfrac{1}{x^2 + y^2} \le \dfrac{1}{2xy}$, dấu "=" xảy ra khi $x = y$. Do đó:

$$\frac{x^3}{x^2 + y^2} = \frac{x(x^2 + y^2) - xy^2}{x^2 + y^2} = x - \frac{xy^2}{x^2 + y^2} \ge x - \frac{xy^2}{2xy} \Rightarrow \frac{x^3}{x^2 + y^2} \ge x - \frac{y}{2} \quad (1).$$

Tương tự ta có $\dfrac{y^3}{y^2 + z^2} \ge y - \dfrac{z}{2}$ (2) và $\dfrac{z^3}{z^2 + x^2} \ge z - \dfrac{x}{2}$ (3). Cộng theo vế (1), (2), (3) ta có:

$$\frac{x^3}{x^2 + y^2} + \frac{y^3}{y^2 + z^2} + \frac{z^3}{z^2 + x^2} \ge \frac{x + y + z}{2}.$$

Do đó:

$$P \ge x^2 + y^2 + z^2 + \frac{x + y + z}{2} - \frac{7}{6}(x + y + z) = x^2 + y^2 + z^2 - \frac{2}{3}(x + y + z) = \left(x - \frac{1}{3}\right)^2 + \left(y - \frac{1}{3}\right)^2 + \left(z - \frac{1}{3}\right)^2 - \frac{1}{3} \ge -\frac{1}{3}.$$

Đẳng thức xảy ra khi $x = y = z = \dfrac{1}{3}$. Vậy $\min P = -\dfrac{1}{3}$ khi $x = y = z = \dfrac{1}{3}$.

*(Nhận xét & tuyên dương lời giải tốt — Phạm Thị Bạch Ngọc).*

---

### Bài T4/508

*Cho tam giác $ABC$ có $\widehat{ABC}$ và $\widehat{ACB}$ là các góc nhọn. Gọi $M$ là trung điểm cạnh $AB$. Trên tia đối của tia $BC$ lấy điểm $D$ sao cho $\widehat{DAB} = \widehat{BCM}$. Qua $B$ kẻ đường thẳng vuông góc với $CD$, đường thẳng này cắt đường trung trực của đoạn thẳng $AB$ ở $E$. Chứng minh đường thẳng $DE$ và đường thẳng $AC$ vuông góc với nhau.*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/512/figures/hinh-13-t4-508.svg' | relative_url }}" alt="Hình vẽ Bài T4/508">
<figcaption>Hình vẽ Bài T4/508.</figcaption>
</figure>

**Lời giải.** Gọi $H$ là giao điểm của $CM$ và $AD$; $K$ là giao điểm của $DE$ và $AC$. Từ giả thiết $\widehat{BAH} = \widehat{BCH}$ nên tứ giác $ACBH$ nội tiếp, suy ra $\widehat{AHC} = \widehat{ABC}$ (1). Mặt khác, $EM$ là đường trung trực của $AB$ nên theo tính chất đường trung trực ta có:

$$\widehat{AEM} = \widehat{BEM} = 90^\circ - \widehat{EBM} = \widehat{ABC} \quad (2).$$

Từ (1) và (2) suy ra $\widehat{AHM} = \widehat{AEM}$, nên tứ giác $AHEM$ nội tiếp, dẫn đến $\widehat{AHE} = \widehat{AME} = 90^\circ$. Do $\widehat{EHD} = \widehat{EBD} = 90^\circ$ nên tứ giác $BDHE$ nội tiếp, ta có $\widehat{DHB} = \widehat{DEB}$ (3). Lại có tứ giác $ACBH$ nội tiếp nên $\widehat{DHB} = \widehat{ACB}$ (4). Từ (3) và (4) ta có $\widehat{DEB} = \widehat{KCB}$, suy ra tứ giác $BCKE$ nội tiếp, từ đó $\widehat{EKC} = 180^\circ - \widehat{EBC} = 90^\circ$. Vậy $DE \perp AC$.

*(Nhận xét: Chỉ có ba bạn Lê Ngọc Tùng, Triệu Hoàng Ánh Dương, Lê Xuân Hoàng có lời giải đúng — Nguyễn Thanh Hồng).*

---

### Bài T5/508

*Giải phương trình $x^{2010} - 2011x^{670} + \sqrt{2010} = 0$.*

**Lời giải.** Đặt $t = x^{670}$, $t \ge 0$, phương trình trở thành:

$$t^3 - 2011t + \sqrt{2010} = 0 \Leftrightarrow t(t^2 - 2010) - (t - \sqrt{2010}) = 0 \Leftrightarrow (t - \sqrt{2010})(t^2 + \sqrt{2010}\,t - 1) = 0.$$

- Nếu $t - \sqrt{2010} = 0$ ta được $x^{670} = \sqrt{2010} \Leftrightarrow x = \pm \sqrt[1340]{2010}$.
- Nếu $t^2 + \sqrt{2010}\,t - 1 = 0$ ta được $t = \dfrac{-\sqrt{2010} \pm \sqrt{2014}}{2}$. Vì $t = x^{670} \ge 0$ nên:

$$x^{670} = \frac{-\sqrt{2010} + \sqrt{2014}}{2} \Leftrightarrow x = \pm \sqrt[670]{\frac{-\sqrt{2010} + \sqrt{2014}}{2}}.$$

Vậy phương trình có tập nghiệm là $\left\{ -\sqrt[1340]{2010};\; \sqrt[1340]{2010};\; -\sqrt[670]{\dfrac{-\sqrt{2010} + \sqrt{2014}}{2}};\; \sqrt[670]{\dfrac{-\sqrt{2010} + \sqrt{2014}}{2}} \right\}$.

*Nhận xét.* Có thể đặt $a = \sqrt{2010} > 0 \Rightarrow 2011 = a^2 + 1$, phương trình trở thành $x^{670} a^2 - a - x^{2010} + x^{670} = 0$. Coi đây là phương trình bậc hai ẩn $a$, giải ra $a = x^{670} = \sqrt{2010}$ hoặc $a = \dfrac{1 - x^{1340}}{x^{670}} = \sqrt{2010}$, từ đó tìm được $x$. *(Nguyễn Anh Dũng).*

---

### Bài T6/508

*Cho $a, b, c$ là ba số thực không âm và không có hai số nào cùng bằng $0$. Chứng minh rằng với mọi số nguyên dương $n$ thì:*

$$\frac{a^{2^n} + b^{2^n}}{a^{2^n} + c^{2^n}} + \frac{b^{2^n} + c^{2^n}}{b^{2^n} + a^{2^n}} + \frac{c^{2^n} + a^{2^n}}{c^{2^n} + b^{2^n}} \ge \frac{a + b}{a + c} + \frac{b + c}{b + a} + \frac{c + a}{c + b}.$$

**Lời giải.** Trước hết ta nhận xét bất đẳng thức đã cho trong trường hợp $n = 1$:

$$\frac{a^2 + b^2}{a^2 + c^2} + \frac{b^2 + c^2}{b^2 + a^2} + \frac{c^2 + a^2}{c^2 + b^2} \ge \frac{a + b}{a + c} + \frac{b + c}{b + a} + \frac{c + a}{c + b} \quad (*)$$

là **không đúng** với $a = 50, b = 49$ và $c = 0$ (với các giá trị trên, hiệu vế trái trừ vế phải ta thu được số âm gần bằng $-0{,}00382482$).

Tuy nhiên, bất đẳng thức $(*)$ vẫn đúng trong trường hợp có hai trong ba số $a, b, c$ bằng nhau. Chẳng hạn giả sử $a = b$. Như vậy $(*)$ trở thành:

$$\frac{2a^2}{a^2 + c^2} + \frac{a^2 + c^2}{2a^2} \ge \frac{2a}{a + c} + \frac{a + c}{2a}.$$

Chuyển vế và quy đồng mẫu số, ta chỉ cần chứng minh:

$$[2a^2 \cdot 2a^2 + (a^2 + c^2)^2](a + c) - [4a^2 + (a + c)^2]a(a^2 + c^2) \ge 0.$$

Khai triển biểu thức trên ta có:

$$(5a^4 + 2a^2 c^2 + c^4)(a + c) - (5a^3 + 2a^2 c + ac^2)(a^2 + c^2) = 3a^4 c - 4a^3 c^2 + c^5$$

$$= c[3(a^4 - a^3 c) - (a^3 c - c^4)] = c(a - c)^2[a^2 + a(a + c) + (a^2 + ac + c^2)] \ge 0.$$

Bằng quy nạp theo $n$ khi $a = b$: giả sử đúng với $n$, khi đó $b^{2^n} = a^{2^n}$. Áp dụng $(*)$ cho $a^{2^n}, b^{2^n}, c^{2^n}$ và giả thiết quy nạp ta suy ra BĐT đúng với $n + 1$.

*Nhận xét.* Đây là một bất đẳng thức để lại nhiều bài học: trước một bài toán cần xem xét kỹ tính đúng đắn của nó. Nếu BĐT $(*)$ đúng cho một lớp $T$ các giá trị đặc biệt và $a^{2^n}, b^{2^n}, c^{2^n}$ luôn thuộc lớp $T$ thì BĐT thỏa mãn cho mọi $n$. *(Vũ Đình Hòa).*

---

### Bài T7/508

*Tìm tập giá trị của biểu thức $f(A, B, C) = \sin A + \sin B + \sin C - \sin A \sin B \sin C$ với $A, B, C$ là 3 góc của tam giác.*

**Lời giải.**
- Trước hết ta chứng minh $0 < f(A, B, C) < 2$ với mọi $A, B, C$ là 3 góc của tam giác. Thật vậy, $f(A, B, C) = \sin A + \sin B + \sin C(1 - \sin A \sin B) > 0$. Gọi $A$ là góc nhỏ nhất trong 3 góc $A, B, C$, suy ra $0^\circ < A \le 60^\circ$. Ta chứng minh:

$$f(A, B, C) \le \sin A + 2\cos\frac{A}{2} - \sin A \cos^2\frac{A}{2} \quad (1).$$

Thật vậy, (1) tương đương với:

$$\sin B + \sin C - 2\cos\frac{A}{2} \le \sin A\left(\sin B \sin C - \cos^2\frac{A}{2}\right)$$

$$\Leftrightarrow 2\cos\frac{A}{2}\left(\cos\frac{B - C}{2} - 1\right) \le \frac{1}{2}\sin A[\cos(B - C) - \cos(B + C) - 1 - \cos A]$$

$$\Leftrightarrow 1 - \cos\frac{B - C}{2} \ge \frac{1}{2}\sin\frac{A}{2}[1 - \cos(B - C)] \quad (2).$$

Vì $0^\circ < A \le 60^\circ$ nên $\sin\dfrac{A}{2} \le \dfrac{1}{2}$, do đó:

$$\text{VP}(2) \le \frac{1}{4}[1 - \cos(B - C)] = \frac{1}{2}\sin^2\frac{B - C}{2} = \frac{1}{2} - \frac{1}{2}\cos^2\frac{B - C}{2} = 1 - \cos\frac{B - C}{2} - \frac{1}{2}\left(1 - \cos\frac{B - C}{2}\right)^2 \le \text{VT}(2).$$

Vậy $f(A, B, C) \le g(A) = 2\cos\dfrac{A}{2} + \sin A \sin^2\dfrac{A}{2} = 2\cos\dfrac{A}{2} + \dfrac{1}{2}\sin A - \dfrac{1}{4}\sin 2A$ với $0^\circ < A \le 60^\circ$. Ta có:

$$g'(A) = -\sin\frac{A}{2} + \frac{1}{2}(\cos A - \cos 2A) = \sin\frac{A}{2}\left(\sin\frac{3A}{2} - 1\right) \le 0.$$

Suy ra $g$ giảm trên $(0^\circ; 60^\circ] \Rightarrow g(A) < g(0^\circ) = 2 \Rightarrow f(A, B, C) < 2$.

- Bây giờ ta chứng minh với mọi $\alpha \in (0; 2)$ đều tồn tại $A_0, B_0, C_0$ là 3 góc của tam giác để $f(A_0, B_0, C_0) = \alpha$. Chọn $B = C = \dfrac{180^\circ - A}{2}$, ta có $f(A, B, C) = g(A)$ với $0^\circ < A < 180^\circ$. Vì $g$ liên tục và giảm ngặt từ $g(0^\circ) = 2$ xuống $g(180^\circ) = 0$ nên tồn tại $A_0 \in (0^\circ; 180^\circ)$ để $g(A_0) = \alpha$, tức $f(A_0, B_0, C_0) = \alpha$ với $B_0 = C_0 = 90^\circ - \dfrac{A_0}{2}$.

Vậy tập giá trị của $f(A, B, C)$ là $(0; 2)$. *(Nhận xét: Đã không có bạn nào giải được bài này — Trần Hữu Nam).*

---

### Bài T8/508

*Cho tứ diện $OABC$ có $OA, OB, OC$ đôi một vuông góc với nhau và $OA = a, OB = b, OC = c$. Gọi $r$ là bán kính của mặt cầu nội tiếp tứ diện $OABC$. Chứng minh rằng:*

$$\frac{1}{r} \ge \frac{\sqrt{3} + 1}{\sqrt{3}}\left(\frac{1}{a} + \frac{1}{b} + \frac{1}{c}\right).$$

<figure class="thtt-fig">
<img src="{{ '/public/thtt/512/figures/hinh-14-t8-508.svg' | relative_url }}" alt="Tứ diện vuông OABC và đường cao OH">
<figcaption>Hình vẽ Bài T8/508.</figcaption>
</figure>

**Lời giải.** Kẻ $OH \perp (ABC)$, đặt $OH = h$. Ta có $V_{OABC} = \dfrac{abc}{6} = \dfrac{1}{3}h \cdot S_{ABC}$; từ đó:

$$r = \frac{3V_{OABC}}{S_{OAB} + S_{OBC} + S_{OCA} + S_{ABC}} = \frac{abc}{2(S_{OAB} + S_{OBC} + S_{OCA} + S_{ABC})} \Rightarrow \frac{1}{r} = \frac{ab + bc + ca + 2\left(\dfrac{3V_{OABC}}{h}\right)}{abc} = \frac{1}{a} + \frac{1}{b} + \frac{1}{c} + \frac{1}{h}.$$

Áp dụng BĐT Bunyakovsky ta được:

$$\frac{1}{h^2} = \frac{1}{a^2} + \frac{1}{b^2} + \frac{1}{c^2} \ge \frac{1}{3}\left(\frac{1}{a} + \frac{1}{b} + \frac{1}{c}\right)^2 \Rightarrow \frac{1}{h} \ge \frac{1}{\sqrt{3}}\left(\frac{1}{a} + \frac{1}{b} + \frac{1}{c}\right).$$

Do đó $\dfrac{1}{r} \ge \dfrac{1}{a} + \dfrac{1}{b} + \dfrac{1}{c} + \dfrac{1}{\sqrt{3}}\left(\dfrac{1}{a} + \dfrac{1}{b} + \dfrac{1}{c}\right) = \dfrac{\sqrt{3} + 1}{\sqrt{3}}\left(\dfrac{1}{a} + \dfrac{1}{b} + \dfrac{1}{c}\right)$. Đẳng thức xảy ra khi và chỉ khi $a = b = c$, hay $OABC$ là tứ diện vuông cân tại $O$. *(Hồ Quang Vinh).*

---

### Bài T9/508

*Cho $a, b, c, d$ là các số thực dương và theo thứ tự đó tạo thành cấp số cộng tăng, công sai $m$. Chứng minh rằng:*

$$e^{a^2}(4m^2 + 2ma + 1) + e^{b^2} \cdot 2ma + e^{c^2}(2m^2 + 2ma) < e^{d^2}.$$

**Lời giải.** Từ giả thiết ta suy ra $b = m + a, c = b + m, d = c + m$ ($m \in \mathbb{R}^+$) $\Rightarrow c = a + 2m$. BĐT cần chứng minh tương đương với:

$$2m[(2m + a)e^{a^2} + a e^{b^2} + (m + a)e^{c^2}] < e^{d^2} - e^{a^2} \Leftrightarrow 2m(c e^{a^2} + a e^{b^2} + b e^{c^2}) < e^{d^2} - e^{a^2} \quad (1).$$

Xét hàm số $f(x) = e^{x^2}, x > 0$. Ta có $f'(x) = 2x e^{x^2}$ là hàm số đồng biến. Áp dụng định lý Lagrange, với $0 < x < y$ tồn tại $t \in (x; y)$ sao cho $f(y) - f(x) = f'(t)(y - x) = 2t e^{t^2}(y - x) > 2x e^{x^2}(y - x)$. Do đó:

$$e^{d^2} - e^{a^2} = [f(d) - f(c)] + [f(c) - f(b)] + [f(b) - f(a)] > 2m(c e^{c^2} + b e^{b^2} + a e^{a^2}) \quad (2).$$

Chú ý:

$$(c e^{c^2} + b e^{b^2} + a e^{a^2}) - (c e^{a^2} + a e^{b^2} + b e^{c^2}) = (c - b)e^{c^2} + (b - a)e^{b^2} - (c - a)e^{a^2} > (c - b)e^{a^2} + (b - a)e^{a^2} - (c - a)e^{a^2} = 0 \quad (3)$$

(do $c > b > a > 0$). Từ (2) và (3) suy ra (1). Vậy BĐT được chứng minh. *(Nhận xét: Chỉ có bạn Nguyễn Xuân Tùng, 10T, THPT chuyên KHTN, ĐHQG Hà Nội giải đúng — Nguyễn Minh Đức).*

---

### Bài T10/508

*Chứng minh rằng với mọi số tự nhiên $n \ge 1$, phương trình $x^{2n+1} = x + 1$ (1) có một nghiệm thực duy nhất, ký hiệu là $x_n$ và tìm $\lim\limits_{n \to +\infty} x_n$.*

**Lời giải.** *(Của bạn Nguyễn Thị Bảo Ngọc, 11 Toán 1, THPT chuyên Quốc học Huế, Thừa Thiên Huế).*

Ta có $(1) \Leftrightarrow x(x^{2n} - 1) = 1$ (2).
- Với $x \le -1$ thì $x^{2n} - 1 \ge 0 \Rightarrow \text{VT}(2) \le 0$, vô nghiệm.
- Với $-1 < x \le 0$ thì $x + 1 > 0, x^{2n+1} \le 0$, vô nghiệm.
- Với $0 < x \le 1$ thì $x^{2n} - 1 \le 0, x > 0 \Rightarrow \text{VT}(2) \le 0$, vô nghiệm.

Do đó PT (1) nếu có nghiệm thì $x > 1$. Đặt $f_n(x) = x^{2n+1} - x - 1$ thì $f'_n(x) = (2n + 1)x^{2n} - 1 > 0, \forall x \ge 1$, nên $f_n(x)$ đồng biến trên $(1; +\infty)$. Lại có $f_n(1) = -1 < 0; f_n(2) = 2^{2n+1} - 3 > 0$ nên $f_n(x)$ có nghiệm duy nhất $x_n \in (1; 2)$.

Ta có $f_{n+1}(x_n) = x_n^{2n+3} - x_n - 1 > x_n^{2n+1} - x_n - 1 = f_n(x_n) = 0 = f_{n+1}(x_{n+1})$, do đó $x_n > x_{n+1} > 1$. Dãy $(x_n)$ giảm và bị chặn dưới nên tồn tại $\lim\limits_{n \to +\infty} x_n = a \ge 1$. Giả sử $a > 1$, khi đó tồn tại $k$ đủ lớn sao cho $a^{2k+1} > 3$. Vậy $x_k^{2k+1} \ge a^{2k+1} > 3$ và $x_k < 2 \Rightarrow x_k + 1 < 3 \Rightarrow 0 = f_k(x_k) = x_k^{2k+1} - (x_k + 1) > 0$ (mâu thuẫn). Vậy $a = 1$, tức $\lim\limits_{n \to +\infty} x_n = 1$.

*Cách khác tìm giới hạn (theo bạn Lê Chí Cường, 11A8, THPT Cam Lộ, Quảng Trị):*

$$x_n = x_n^{2n+1} - 1 = (x_n - 1)(x_n^{2n} + \cdots + x_n + 1) \Rightarrow 0 < x_n - 1 = \frac{x_n}{x_n^{2n} + \cdots + x_n + 1} < \frac{2}{2n + 1} \Rightarrow \lim_{n \to +\infty} x_n = 1.$$

*(Đặng Hùng Thắng).*

---

### Bài T11/508

*Tìm tất cả các hàm số $f: \mathbb{R} \to \mathbb{R}$ thỏa mãn:*

$$f(x)f(y) + f(x + y) = x f(y) + y f(x) + f(xy) + x + y + 1, \quad \forall x, y \in \mathbb{R} \quad (1).$$

**Lời giải.** *(Theo đa số các bạn).* Thế $(x, y) = (0, 0)$ vào (1) ta thu được $f(0)^2 + f(0) = f(0) + 1 \Leftrightarrow f(0) = 1$ hoặc $f(0) = -1$.
- Nếu $f(0) = 1$: thế $y = 0$ vào (1) thu được $f(x) = x + 1$, thử lại không thỏa mãn (1). Do đó $f(0) = -1$.
- Thế $(x, y) = (1, -1)$ vào (1) ta thu được:

$$f(1)f(-1) + f(0) = f(-1) - f(1) + f(-1) + 1 \Leftrightarrow [f(1) - 2][f(-1) + 1] = 0 \Leftrightarrow f(1) = 2 \text{ hoặc } f(-1) = -1.$$

  - Khi $f(1) = 2$: thế $y = 1$ vào (1) thu được $f(x + 1) = 3x + 2$ hay $f(x) = 3x - 1$ (thỏa mãn).
  - Khi $f(-1) = -1$: thế $y = -1$ vào (1) thu được $f(x - 1) = f(-x), \forall x \in \mathbb{R}$ (2). Suy ra $f(-2) = f(1)$. Thế $(x, y) = (1, -2)$ vào (1) thu được $[f(1)]^2 = 1 \Leftrightarrow f(1) = -1$ hoặc $f(1) = 1$.
    - Khi $f(1) = -1$: thế $y = 1$ vào (1) được $f(x) = 3f(x - 1) + 2$ (3). Kết hợp (2) và (3) có $f(x) = 3f(-x) + 2$ và $f(-x) = 3f(x) + 2$, suy ra $f(x) = 3[3f(x) + 2] + 2 \Rightarrow f(x) \equiv -1, \forall x \in \mathbb{R}$ (thỏa mãn).
    - Khi $f(1) = 1$: thế $y = 1$ vào (1) được $f(x + 1) = f(x) + 2x + 2, \forall x \in \mathbb{R}$ (6). Thay $x$ bởi $x + 1$ trong (1) và dùng (6) rồi trừ cho (1) ta thu được:

$$(2x + 1)f(y) + f(xy) = f(xy + y) + 2xy - 2x - 1, \quad \forall x, y \in \mathbb{R} \quad (8).$$

Thay $y = \dfrac{1}{x}$ ($x \ne 0$) vào (8):

$$(2x + 1)f\left(\frac{1}{x}\right) + 1 = f\left(\frac{1}{x}\right) + \frac{2}{x} + 2 + 2 - 2x - 1 \Leftrightarrow 2x f\left(\frac{1}{x}\right) = \frac{2}{x} + 2 - 2x \Leftrightarrow f\left(\frac{1}{x}\right) = \frac{1}{x^2} + \frac{1}{x} - 1.$$

Vậy $f(t) = t^2 + t - 1, \forall t \ne 0$, kết hợp $f(0) = -1$ suy ra $f(x) = x^2 + x - 1, \forall x \in \mathbb{R}$ (thỏa mãn).

**Kết luận.** Bài toán có ba nghiệm hàm: $f(x) = -1$, $f(x) = 3x - 1$, $f(x) = x^2 + x - 1$ ($\forall x \in \mathbb{R}$).

*(Nhận xét: Đặt $f(x) = g(x) - 1$ sẽ đưa về phương trình hàm quen thuộc $g(x + y) + g(x)g(y) = (x + 1)g(y) + (y + 1)g(x)$).*

---

### Bài T12/508

*Cho tứ giác điều hòa $ABCD$ (tứ giác nội tiếp có tích các cặp cạnh đối bằng nhau), $(O)$ là đường tròn ngoại tiếp. $M$ là trung điểm của $AC$. $X, Y, Z, T$ theo thứ tự là hình chiếu của $M$ trên $AB, BC, CD, DA$; $E = AB \cap CD, F = AD \cap CB$, $P = AC \cap BD, Q = XZ \cap YT$. Chứng minh rằng $PQ$ đi qua trung điểm của $EF$.*

**Lời giải.** Ta sử dụng các bổ đề quen thuộc:
- **Bổ đề 1:** Cho $\triangle ABC$, $M, N$ là hai điểm đẳng giác, $I$ là trung điểm $MN$. Hình chiếu của $M, N$ trên $BC, CA, AB$ là $X, Y, Z$ và $X', Y', Z'$ cùng thuộc một đường tròn tâm $I$.
- **Bổ đề 2:** Cho tứ giác điều hòa $ABCD$, $M, N$ là trung điểm $AC, BD$, $I$ là trung điểm $MN$. Các hình chiếu $X, Y, Z, T$ của $M$ và $X', Y', Z', T'$ của $N$ trên $AB, BC, CD, DA$ cùng thuộc một đường tròn tâm $I$.

<figure class="thtt-fig">
<img src="{{ '/public/thtt/512/figures/hinh-15-t12-508-bd2.svg' | relative_url }}" alt="Bổ đề 2: 8 hình chiếu của M và N cùng thuộc đường tròn tâm I">
<figcaption>Hình 1. Minh họa Bổ đề 2 (Bài T12/508).</figcaption>
</figure>

*Chứng minh Bổ đề 2:* Vì $ABCD$ điều hòa và $M, N$ là trung điểm $AC, BD$ nên $AM, AN$ đẳng giác với $\widehat{DAB}$. Theo Bổ đề 1, $T, T', X, X'$ cùng thuộc một đường tròn; chú ý $IT = IT', IX = IX'$ nên tâm là $I$. Tương tự cho các bộ còn lại, suy ra cả 8 điểm cùng thuộc một đường tròn tâm $I$.

- **Bổ đề 3:** Nếu $O, H$ là tâm ngoại tiếp và trực tâm $\triangle ABC$ thì $AO, AH$ đẳng giác với $\widehat{BAC}$.
- **Bổ đề 4 (Đường thẳng Gauss):** Cho tứ giác $ABCD$, $E = AB \cap CD, F = AD \cap CB$, khi đó trung điểm của $AC, BD, EF$ thẳng hàng.

**Trở lại bài toán T12/508.** Gọi $H$ là hình chiếu của $M$ trên $EF$; $N$ là trung điểm $BD$, $I$ là trung điểm $MN$; $R = BD \cap MQ$; $S, S', U, V, W$ lần lượt là giao điểm của $PQ, MN, PO, BD, AC$ với $EF$.

<figure class="thtt-fig">
<img src="{{ '/public/thtt/512/figures/hinh-16-t12-508-h2.svg' | relative_url }}" alt="Hình vẽ giải Bài T12/508">
<figcaption>Hình 2. Giải Bài T12/508.</figcaption>
</figure>

Dễ thấy các tứ giác $ABCD, AXMT, BYMX$ nội tiếp và $BP$ là đường đối trung của $\triangle ABC$. Ta tính góc định hướng:

$$(XY, XT) \equiv (XY, XM) + (XM, XT) \equiv (BY, BM) + (AM, AT) \equiv (BC, BM) + (AC, AD)$$

$$\equiv (BP, BA) + (BC, BD) \equiv (BD, BA) + (BC, BD) \equiv (BC, BA) \pmod{\pi}.$$

Tương tự $(ZY, ZT) \equiv (DC, DA) \pmod{\pi}$, suy ra $(XY, XT) \equiv (ZY, ZT) \pmod{\pi}$, tức $XYZT$ nội tiếp. Lại theo định lí sin: $XT = AM \sin\widehat{XAT} = CM \sin\widehat{YCZ} = YZ$, vậy $XYZT$ là hình thang cân ($XY \parallel ZT$) (1).

Vì $M, E, X, Z, H \in (ME)$ và $M, F, Y, T, H \in (MF)$, kết hợp (1) suy ra $\mathcal{P}_{Q/(ME)} = \overline{QX} \cdot \overline{QZ} = \overline{QY} \cdot \overline{QT} = \mathcal{P}_{Q/(MF)}$, nên $Q \in MH$. Theo định lí Brocard, $OP \perp EF$, vậy $MQ \equiv MH \parallel OP$ (2). Từ (1) và Bổ đề 2, $I$ là tâm $(XYZT)$, do đó $IQ \perp XY \parallel ZT$ (3).

Vì $\widehat{BXM} = \widehat{BYM} = 90^\circ$ nên $BM$ đi qua tâm $(BXY)$, mà $BM, BD$ đẳng giác với $\widehat{XBY}$ nên theo Bổ đề 3 ta có $BD \perp XY$. Kết hợp (3) suy ra $IQ \parallel BD \equiv NR$. Vì $I$ là trung điểm $MN$ nên $Q$ là trung điểm $MR$ (4). Từ (2) và (4) suy ra $(WVSU) = P(WVSU) = P(MRQO) = -1$ (5).

Dễ thấy $EF$ là đường đối cực của $P$ đối với $(O)$ (6). Do $ABCD$ điều hòa nên $WB, WD$ tiếp xúc với $(O)$, suy ra $W \in ON$. Kết hợp (6) có $\widehat{OUW} = 90^\circ$. Vậy $MPNO$ và $MUWO$ nội tiếp các đường tròn đường kính $PO, PW$. Do đó $(MN, MP) \equiv (ON, OP) \equiv (OW, OU) \equiv (MW, MU) \pmod{\pi}$. Chú ý $MV \equiv MO \perp MW$, suy ra $(WVS'U) = M(WVS'U) = M(WVNU) = -1$ (7).

Từ (5) và (7) suy ra $(WVS'U) = (WVSU) \Rightarrow S \equiv S'$. Theo Bổ đề 4, $S'$ là trung điểm $EF$, vậy $S$ là trung điểm $EF$ (đpcm). *(Nguyễn Minh Hà).*

---

### Bài L1/508

*Một chất điểm có khối lượng $m = 300\,\text{g}$ đồng thời thực hiện hai dao động điều hòa cùng phương, cùng tần số. Ở thời điểm $t$ bất kì li độ của dao động thành phần luôn thỏa mãn $16x_1^2 + 9x_2^2 = 25$ ($x_1, x_2$ tính bằng $\text{cm}$). Biết lực phục hồi cực đại tác dụng lên chất điểm trong quá trình dao động là $F_{\max} = 0{,}4\,\text{N}$. Xác định tần số góc của dao động.*

**Lời giải.** Theo đề bài $16x_1^2 + 9x_2^2 = 25 \Leftrightarrow \left(\dfrac{x_1}{1{,}25}\right)^2 + \left(\dfrac{x_2}{\frac{5}{3}}\right)^2 = 1$. Suy ra hai dao động vuông pha nhau, với các biên độ thành phần $A_1 = 1{,}25\,\text{cm}$, $A_2 = \dfrac{5}{3}\,\text{cm}$ *(bản in ghi nhầm $0{,}8$ và $0{,}6$ ở dòng mô tả nhưng thay đúng $1{,}25$ và $5/3$ vào công thức)*. Biên độ dao động tổng hợp:

$$A = \sqrt{A_1^2 + A_2^2} = \sqrt{1{,}25^2 + \left(\frac{5}{3}\right)^2} = \frac{25}{12}\,\text{cm}.$$

Mặt khác $F_{\max} = m\omega^2 A \Rightarrow \omega = \sqrt{\dfrac{F_{\max}}{mA}} = \sqrt{\dfrac{0{,}4}{300 \cdot 10^{-3} \cdot \frac{25}{12} \cdot 10^{-2}}} = 8\,\text{rad/s}$ *(bản in ghi $300 \cdot 10^{-2}$ và $0{,}8\,\text{rad/s}$)*. *(Đinh Thị Thái Quỳnh).*

---

### Bài L2/508

*Đặt điện áp xoay chiều $u = 200\sqrt{2}\cos\left(100\pi t + \dfrac{\pi}{3}\right)\,(\text{V})$ vào hai đầu đoạn mạch $AMNB$. Đoạn $AM$ chứa cuộn dây có độ tự cảm $L$ và điện trở $r = 50\,\Omega$; đoạn $MN$ chỉ chứa bóng đèn dây tóc Đ có công suất định mức $200\,\text{W}$, biết đèn sáng bình thường; đoạn $NB$ chỉ chứa tụ điện có điện dung $C$, tất cả ghép nối tiếp. Xác định biểu thức cường độ dòng điện trong mạch.*

**Lời giải.** Ta có $UI\cos\varphi = I^2 r + 200$, trong đó $0 \le \cos\varphi \le 1$. Thay $U = 200\,(\text{V})$ vào được $50I^2 - 200\cos\varphi \cdot I + 200 = 0$.

Để đèn sáng bình thường thì cường độ dòng điện qua đèn chỉ có một giá trị bằng giá trị định mức, do đó phương trình trên có nghiệm duy nhất:

$$\Delta = (200\cos\varphi)^2 - 4 \cdot 50 \cdot 200 = 0 \Rightarrow \cos\varphi = 1 \Rightarrow I = 2\,(\text{A}).$$

Vậy biểu thức cường độ dòng điện trong mạch là $i = 2\sqrt{2}\cos\left(100\pi t + \dfrac{\pi}{3}\right)\,(\text{A})$. *(Nguyễn Xuân Quang).*
