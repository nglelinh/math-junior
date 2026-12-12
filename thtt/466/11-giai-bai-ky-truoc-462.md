---
layout: thtt_article
title: "Giải bài kì trước (Các bài của Số 462)"
slug: 11-giai-bai-ky-truoc-462
section: "Giải bài kì trước"
author: "Ban Biên tập & Cộng tác viên"
issue: 466
month: "04"
year: 2016
magazine_pages: "18–26"
pages: [20, 21, 22, 23, 24, 25, 26, 27, 28]
lang: vi
permalink: /thtt/466/11-giai-bai-ky-truoc-462/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/466/photos/header-giai-bai-ky-truoc.webp' | relative_url }}" alt="Chuyên mục Giải bài kì trước">
</figure>

### Bài T1/462
Tìm chữ số tận cùng của tổng gồm $2015$ số hạng sau:

$$A = 1^{2015} + 2^{2015} + 3^{2015} + \dots + 2014^{2015} + 2015^{2015}.$$

**Lời giải.**

- Gọi chữ số tận cùng bên phải của số $x$ là $t(x)$. Giả sử $a = 10b + c$ và $d = 10g + e$ với các số nguyên dương $a, b, c, d, g, e$ thì $a + d = 10(b + g) + c + e$ nên $t(a + d) = t(c + e)$. Từ $ad = (10b + c)(10g + e) = 10(10bg + be + cg) + ce$ suy ra $t(ad) = t(ce)$. Nói riêng $t(a^n) = t(c^n)$ với số nguyên dương $n$.
- Xét chữ số tận cùng của mỗi số hạng trong tổng $A = 1^{2015} + 2^{2015} + \dots + 2014^{2015} + 2015^{2015}$ ta có $t(A) = t(B)$ với tổng $B$ gồm $201$ tổng có $10$ số hạng trong ngoặc và $5$ số hạng cuối cùng như sau:

$$B = (1^{2015} + 2^{2015} + \dots + 9^{2015} + 0^{2015}) + \dots + (1^{2015} + 2^{2015} + \dots + 9^{2015} + 0^{2015}) + 1^{2015} + 2^{2015} + 3^{2015} + 4^{2015} + 5^{2015}$$

$$= 201(1 + 2^{2015} + 3^{2015} + \dots + 9^{2015}) + 1 + 2^{2015} + 3^{2015} + 4^{2015} + 5^{2015}.$$

- Với số nguyên dương $n$ thì: $t(5^n) = 5$; $t(6^n) = 6$; $t(9^2) = 1$ nên $t(9^{2n}) = 1$, $t(9^{2n+1}) = 9$; $t(3^{4n}) = t(9^{2n}) = 1$; $t(7^{4n}) = t(49^{2n}) = t(9^{2n}) = 1$; $t(4^{2n}) = t(16^n) = t(6^n) = 6$; $t(2^{4n}) = t(4^{2n}) = 6$; $t(8^{4n}) = t(64^{2n}) = t(4^{2n}) = 6$.
- Từ đó và $2015 = 4 \cdot 503 + 3$ nên $t(9^{2015}) = t(9^{4 \cdot 503} \cdot 9^3) = t(1 \cdot 9) = 9$ suy ra $t(1 + 9^{2015}) = t(1 + 9) = 0$; $t(2^{2015}) = t(2^{4 \cdot 503} \cdot 2^3) = t(6 \cdot 8) = 8$; $t(8^{2015}) = t(8^{4 \cdot 503} \cdot 8^3) = t(6 \cdot 2) = 2$ suy ra $t(2^{2015} + 8^{2015}) = t(8 + 2) = 0$; $t(4^{2015}) = t(4^{4 \cdot 503} \cdot 4^3) = t(6 \cdot 4) = 4$ suy ra $t(4^{2015} + 6^{2015}) = t(4 + 6) = 0$; $t(3^{2015}) = t(3^{4 \cdot 503} \cdot 3^3) = t(1 \cdot 7) = 7$; $t(7^{2015}) = t(7^{4 \cdot 503} \cdot 7^3) = t(1 \cdot 3) = 3$ suy ra $t(3^{2015} + 7^{2015}) = t(7 + 3) = 0$.

Do vậy $t(A) = t(B) = t(201 \cdot 5 + 1 + 2^{2015} + 3^{2015} + 4^{2015} + 5^{2015}) = t(5 + 1 + 8 + 7 + 4 + 5) = 0$. Vậy tổng $A$ có chữ số tận cùng bằng $0$. $\square$

*Nhận xét.* 1) Chú ý rằng có thể $t(c) + t(e) > 9$ nên $t(c + e)$ không chắc bằng $t(c) + t(e)$. Tương tự có thể $t(c)t(e) > 9$ nên $t(c)t(e)$ không chắc bằng $t(ce)$.

2) Cách giải khác: $a^5 - a = a(a^4 - 1) = a(a - 1)(a + 1)(a - 2)(a + 2) + 5a(a - 1)(a + 1)$ chia hết cho $2 \cdot 5 = 10$, suy ra $a^{2015} - a^3 = a^3(a^{4 \cdot 503} - 1) = a(a^4 - 1)k$ chia hết cho $10$ (với số nguyên dương $k$). Từ đó $t(A) = t(C)$ với $C = 1^3 + 2^3 + \dots + 2014^3 + 2015^3$, sau đó xét $t(C) = t(D)$ với $D = 201(1 + 2^{2015} + 3^{2015} + \dots + 9^{2015}) + 1 + 2^{2015} + 3^{2015} + 4^{2015} + 5^{2015}$.

3) Nhiều bạn học sinh lớp 6 từ Phú Thọ, Vĩnh Phúc, Nghệ An, Hà Tĩnh, TP. Hồ Chí Minh, Cần Thơ gửi lời giải đầy đủ.

*Việt Hải*

### Bài T2/462
Cho hình thang vuông $ABCD$ (vuông tại $A$ và $B$), $AD < BC$, $AC \perp BD$. Chứng minh rằng $AC^2 + BD^2 = 3AB^2 + CD^2$.

**Lời giải.** Gọi $O$ là giao điểm của $AC$ và $BD$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/466/figures/hinh-11-t2-462.svg' | relative_url }}" alt="Hình vẽ Bài T2/462 — Hình thang vuông ABCD">
</figure>

Áp dụng định lý Pythagore vào các tam giác vuông $ABC, ABD, AOB, BOC, COD, DOA$, ta có:

$$AC^2 + BD^2 = (AB^2 + BC^2) + (AB^2 + AD^2) = 2AB^2 + (OB^2 + OC^2) + (OA^2 + OD^2)$$

$$= 2AB^2 + (OB^2 + OA^2) + (OC^2 + OD^2) = 3AB^2 + CD^2 \quad \text{(đpcm). } \square$$

*Nhận xét.* Bài toán này quá dễ, tất cả các bạn tham gia gửi bài đều cho lời giải đúng. Giả thiết $AD < BC$ là không cần thiết. Nhiều bạn lớp 7 ở Hải Phòng, Vĩnh Phúc, Phú Thọ, Nghệ An, Hà Tĩnh, Quảng Ngãi có lời giải ngắn gọn, rõ ràng.

*Nguyễn Xuân Bình*

### Bài T3/462
Có tồn tại hay không các cặp số nguyên dương $(a, b)$ sao cho hai phương trình $x^2 + 2ax - b - 2 = 0$ và $x^2 + bx - a = 0$ đồng thời có nghiệm nguyên?

**Lời giải.** Điều kiện cần để hai PT trên đồng thời có nghiệm nguyên là hai biệt thức $\Delta'_1 = a^2 + b + 2$ và $\Delta_2 = b^2 + 4a$ đều là các số chính phương.

Do $a, b$ nguyên dương, khi đó ta có

$$a^2 + b + 2 > a^2 \Rightarrow a^2 + b + 2 \ge (a + 1)^2 \text{ hay } b + 1 \ge 2a; \qquad (1)$$

$$b^2 + 4a > b^2 \Rightarrow b^2 + 4a \ge (b + 1)^2 \text{ hay } 2a \ge b + \frac{1}{2}. \qquad (2)$$

Từ $(1)$ và $(2)$ suy ra $2a = b + 1$ hay $b = 2a - 1$. Thay trở lại $\Delta'_1$ và $\Delta_2$ ta được $\Delta'_1 = (a + 1)^2$ là số chính phương nhưng $\Delta_2 = (2a)^2 + 1$ không phải là số chính phương với mọi $a$ nguyên dương.

Do đó không tồn tại cặp số nguyên dương $(a, b)$ nào thỏa mãn yêu cầu của đề bài. $\square$

*Nhận xét.* Có nhiều bạn tính toán nhầm lẫn hoặc lập luận sai dẫn đến kết luận không đúng. Tòa soạn khen thưởng các bạn có lời giải đúng ở Hà Nội, Vĩnh Phúc, Nghệ An.

*Nguyễn Anh Quân*

### Bài T4/462
Cho tam giác $ABC$ vuông tại $A$. Các cạnh của tam giác thỏa mãn điều kiện: $BC^2 = 2BC \cdot AC + 4AC^2$. Tính số đo góc $\widehat{ABC}$.

**Lời giải.**

*Cách 1.* Gọi $D$ là trung điểm của $BC$, từ giả thiết ta có

$$(2CD)^2 = 4CD \cdot AC + 4AC^2 \Leftrightarrow CD^2 = CD \cdot AC + AC^2 \Leftrightarrow \frac{AC}{CD} = \frac{CD}{CD + AC}. \qquad (1)$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/466/figures/hinh-11-t4-462-c1.svg' | relative_url }}" alt="Hình vẽ Bài T4/462 — Cách 1">
</figure>

Kẻ phân giác trong $AE$ của $\triangle ACD$. Theo tính chất đường phân giác ta có

$$\frac{EC}{ED} = \frac{AC}{AD} = \frac{AC}{DC} \Rightarrow \frac{EC}{CD} = \frac{AC}{AC + CD}. \qquad (2)$$

Từ $(1)$ và $(2)$ suy ra $\dfrac{EC}{AC} = \dfrac{CD}{CD + AC} = \dfrac{AC}{CD}$. Suy ra $\triangle ACE \sim \triangle DCA$, nên $\triangle ACE$ cân tại $A$.

Lại có $\widehat{EAC} = \dfrac{1}{2}\widehat{CAD} = \dfrac{1}{2}\widehat{ACB}$, do đó

$$\frac{1}{2}\widehat{ACB} + \widehat{ACB} + \widehat{ACB} = 180^\circ \Rightarrow \widehat{ACB} = 72^\circ.$$

Vậy $\widehat{ABC} = 90^\circ - 72^\circ = 18^\circ$.

*Cách 2.* (Dựa theo bạn *Đinh Hoàng Nhật Minh*, 8A5, THCS Cầu Giấy, Hà Nội) Lấy điểm $K$ đối xứng với $C$ qua $A$. Từ giả thiết suy ra $CB > 2CA$, hay $BC > CK \Rightarrow \widehat{KCB} > \widehat{CBK}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/466/figures/hinh-11-t4-462-c2.svg' | relative_url }}" alt="Hình vẽ Bài T4/462 — Cách 2">
</figure>

Lấy điểm $D$ trên đoạn $BK$ sao cho $\widehat{CDK} = \widehat{CKD}$. Suy ra $\triangle BCK \sim \triangle CKD$, ta có $\dfrac{BC}{CK} = \dfrac{CK}{KD} \Rightarrow CK^2 = BC \cdot KD$, hay $4AC^2 = BC(BC - BD)$. Kết hợp với giả thiết, ta có $BC \cdot BD = 2BC \cdot AC$, hay $BD = CK = CD$, nên $\triangle CDB$ cân tại $D$. Vậy $\widehat{BKC} = \widehat{KDC} = 2\widehat{CBK} = 4\widehat{ABC}$, từ đó suy ra $\widehat{ABC} + 4\widehat{ABC} = 90^\circ \Rightarrow \widehat{ABC} = 18^\circ$. $\square$

*Nhận xét.* Có nhiều bạn tham gia giải bài toán trên, một số bạn kết luận $\sin\widehat{ABC} = \dfrac{\sqrt{5} - 1}{4} \Leftrightarrow \widehat{ABC} = 18^\circ$ mà không chứng minh. Ngoài bạn Minh, nhiều bạn ở Vĩnh Phúc, Thanh Hoá, Nghệ An, Khánh Hoà cũng cho lời giải tốt.

*Nguyễn Thanh Hồng*

### Bài T5/462
Giải phương trình $\sqrt[5]{3x - 2} - \sqrt[5]{2x + 1} = \sqrt[5]{x - 3}$.

**Lời giải.** Đặt $u = \sqrt[5]{3x - 2}$, $v = \sqrt[5]{2x + 1}$ thì $u^5 - v^5 = (3x - 2) - (2x + 1) = x - 3$.

Do đó phương trình đã cho trở thành

$$u - v = \sqrt[5]{u^5 - v^5} \Leftrightarrow (u - v)^5 = u^5 - v^5$$

$$\Leftrightarrow (u - v)\left((u - v)^4 - (u^4 + u^3v + u^2v^2 + uv^3 + v^4)\right) = 0$$

$$\Leftrightarrow (u - v)(u^4 - 4u^3v + 6u^2v^2 - 4uv^3 + v^4 - u^4 - u^3v - u^2v^2 - uv^3 - v^4) = 0$$

$$\Leftrightarrow (u - v)(5u^2v^2 - 5u^3v - 5uv^3) = 0 \Leftrightarrow uv(u - v)(u^2 - uv + v^2) = 0$$

$$\Leftrightarrow \left[\begin{array}{l} u = 0 \\ v = 0 \\ u - v = 0 \\ u^2 - uv + v^2 = 0 \end{array}\right.$$

- Nếu $u = 0$ thì $\sqrt[5]{3x - 2} = 0 \Leftrightarrow x = \dfrac{2}{3}$.
- Nếu $v = 0$ thì $\sqrt[5]{2x + 1} = 0 \Leftrightarrow x = -\dfrac{1}{2}$.
- Nếu $u - v = 0$ thì $\sqrt[5]{3x - 2} = \sqrt[5]{2x + 1} \Leftrightarrow 3x - 2 = 2x + 1 \Leftrightarrow x = 3$.
- Xét trường hợp $u^2 - uv + v^2 = 0 \Leftrightarrow \left(u - \dfrac{v}{2}\right)^2 + \dfrac{3v^2}{4} = 0 \Leftrightarrow \begin{cases} u = 0 \\ v = 0 \end{cases}$. Suy ra $\begin{cases} x = \dfrac{2}{3} \\ x = -\dfrac{1}{2} \end{cases}$. Điều này không thể xảy ra.

Vậy tập nghiệm của phương trình là $S = \left\{-\dfrac{1}{2};\ \dfrac{2}{3};\ 3\right\}$.

*Nhận xét.* Các bạn tham gia đều giải theo cách tương tự như trên. Một số bạn còn thiếu xét trường hợp $u^2 - uv + v^2 = 0$. Tòa soạn tuyên dương các bạn có lời giải tốt ở Hà Nội, Hải Dương, Hà Nam, Bắc Ninh, Phú Thọ, Vĩnh Phúc, Nghệ An, Thanh Hóa.

*Phạm Thị Bạch Ngọc*

### Bài T6/462
Giải hệ phương trình:

$$\begin{cases} x + \sqrt{x^2 + 9} = \sqrt[4]{3^{y+4}} \\ y + \sqrt{y^2 + 9} = \sqrt[4]{3^{z+4}} \\ z + \sqrt{z^2 + 9} = \sqrt[4]{3^{x+4}} \end{cases}.$$

**Lời giải.** Xét các hàm số $f(t) = t + \sqrt{t^2 + 9}$ và $g(t) = \sqrt[4]{3^{t+4}}$ trên $\mathbb{R}$. Ta có:

$$f'(t) = 1 + \frac{t}{\sqrt{t^2 + 9}} = \frac{\sqrt{t^2 + 9} + t}{\sqrt{t^2 + 9}} > \frac{|t| + t}{\sqrt{t^2 + 9}} \ge 0,\ \forall t \in \mathbb{R}$$

nên $f(t)$ đồng biến trên $\mathbb{R}$.

Hàm số $g(t) = \sqrt[4]{3^{t+4}} = 3^{\frac{t}{4} + 1}$ là hàm đồng biến trên $\mathbb{R}$. Hệ đã cho được viết lại dưới dạng $\begin{cases} f(x) = g(y) \\ f(y) = g(z) \\ f(z) = g(x) \end{cases}$. Đây là hệ hoán vị vòng quanh nên có thể giả sử $x = \max\{x, y, z\}$.

Xét trường hợp $x \ge y \ge z \Rightarrow f(x) \ge f(y) \ge f(z) \Rightarrow g(y) \ge g(z) \ge g(x) \Rightarrow y \ge z \ge x \ge y$.

Xét trường hợp $x \ge z \ge y \Rightarrow f(x) \ge f(z) \ge f(y) \Rightarrow g(y) \ge g(x) \ge g(z) \Rightarrow y \ge x \ge z \ge y$.

Cả hai trường hợp ta đều có $x = y = z$. Do đó hệ phương trình đã cho được viết lại thành:

$$\begin{cases} x = y = z \\ x + \sqrt{x^2 + 9} = \sqrt[4]{3^{x+4}} & (1) \end{cases}.$$

Ta có: $(1) \Leftrightarrow 3^{\frac{1}{4}x + 1}(\sqrt{x^2 + 9} - x) = 9 \Leftrightarrow 3^{\frac{1}{4}x}(\sqrt{x^2 + 9} - x) - 3 = 0$.

Xét hàm số $h(x) = 3^{\frac{1}{4}x}(\sqrt{x^2 + 9} - x) - 3$ trên $\mathbb{R}$, có:

$$h'(x) = 3^{\frac{1}{4}x}(\sqrt{x^2 + 9} - x)\left(\frac{\ln 3 \cdot \sqrt{x^2 + 9} - 4}{4\sqrt{x^2 + 9}}\right).$$

Do $3^{\frac{1}{4}x}(\sqrt{x^2 + 9} - x) > 0, \forall x \in \mathbb{R}$ nên phương trình $h'(x) = 0$ có nhiều nhất $2$ nghiệm. Khi đó phương trình $h(x) = 0$ có nhiều nhất $3$ nghiệm. Mặt khác ta nhận thấy $x = -4, x = 0, x = 4$ thỏa mãn phương trình $h(x) = 0$. Vậy phương trình $(1)$ có đúng $3$ nghiệm là $x = -4, x = 0, x = 4$. Vậy hệ đã cho có đúng $3$ nghiệm là: $(-4; -4; -4)$, $(0; 0; 0)$, $(4; 4; 4)$. $\square$

*Nhận xét.* Lập luận trong lời giải trên thực chất đã sử dụng hệ quả của định lý Rolle: *Nếu hàm $f$ có đạo hàm trên khoảng $(a; b)$ và nếu PT $f'(x) = 0$ vô nghiệm trên $(a; b)$ thì PT $f(x) = 0$ có nhiều nhất $1$ nghiệm trên $(a; b)$; còn nếu PT $f'(x) = 0$ có $n$ nghiệm trên $(a; b)$ thì PT $f(x) = 0$ có nhiều nhất $n + 1$ nghiệm trên $(a; b)$.* Như vậy để chứng minh PT $(1)$ có nhiều nhất $3$ nghiệm ta cũng có thể tìm đạo hàm đến cấp $3$ và chứng minh đạo hàm này dương (hoặc âm). Nhiều bạn ở Hà Nội, Nam Định, Bắc Ninh, Quảng Nam, Long An, Bình Phước, Đồng Tháp có lời giải ngắn gọn.

*Trần Hữu Nam*

### Bài T7/462
Cho tam giác $ABC$ có ba góc nhọn (đo bằng radian). Chứng minh rằng

$$\sin A + \sin B + \sin C > \frac{5}{2} - \frac{A^2 + B^2 + C^2}{\pi^2}.$$

**Lời giải.** Xét hàm số $f(x) = \sin x - \dfrac{5x}{2\pi} + \dfrac{x^2}{\pi^2}$ với $x \in \left[0; \dfrac{\pi}{2}\right]$. Ta có:

$$f'(x) = \cos x - \frac{5}{2\pi} + \frac{2x}{\pi^2}; \qquad f''(x) = -\sin x + \frac{2}{\pi^2}; \qquad f'''(x) = -\cos x < 0.$$

Hàm số $f''(x)$ nghịch biến và liên tục trên $\left[0; \dfrac{\pi}{2}\right]$. Có $f''(0) = \dfrac{2}{\pi^2} > 0$; $f''\left(\dfrac{\pi}{2}\right) = -1 + \dfrac{2}{\pi^2} < 0$ nên tồn tại duy nhất số $x_1 \in \left(0; \dfrac{\pi}{2}\right)$ sao cho $f''(x_1) = 0$.

Ta có bảng biến thiên của hàm số $f'(x)$:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/466/figures/hinh-11-t7-462-bbt1.svg' | relative_url }}" alt="Bảng biến thiên của hàm số f'(x) trong Bài T7/462">
</figure>

Lại có $f'(x_1) > f'(0) = 1 - \dfrac{5}{2\pi} > 0$; $f'\left(\dfrac{\pi}{2}\right) = -\dfrac{3}{2\pi} < 0$ nên tồn tại duy nhất $x_2 \in \left(0; \dfrac{\pi}{2}\right)$ (thực chất $x_2 \in \left(x_1; \dfrac{\pi}{2}\right)$ và $f'(x) > 0\ \forall x \in (0; x_1)$) sao cho $f'(x_2) = 0$.

Ta có bảng biến thiên của hàm số $f(x)$:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/466/figures/hinh-11-t7-462-bbt2.svg' | relative_url }}" alt="Bảng biến thiên của hàm số f(x) trong Bài T7/462">
</figure>

Căn cứ bảng biến thiên, ta được $f(x) > 0, \forall x \in \left(0; \dfrac{\pi}{2}\right)$.

Nghĩa là $\sin x > \dfrac{5x}{2\pi} - \dfrac{x^2}{\pi^2}$, $\forall x \in \left(0; \dfrac{\pi}{2}\right)$.

Do đó $\sin A > \dfrac{5A}{2\pi} - \dfrac{A^2}{\pi^2}$; $\sin B > \dfrac{5B}{2\pi} - \dfrac{B^2}{\pi^2}$; $\sin C > \dfrac{5C}{2\pi} - \dfrac{C^2}{\pi^2}$.

Cộng theo vế ba bất đẳng thức trên và thay $A + B + C = \pi$, ta được:

$$\sin A + \sin B + \sin C > \frac{5}{2} - \frac{A^2 + B^2 + C^2}{\pi^2}.$$

Bất đẳng thức trong đầu bài được chứng minh. $\square$

*Nhận xét.* Đây là bài toán khó về ứng dụng hàm số chứng minh bất đẳng thức. Để khảo sát hàm số $f(x)$, xác định dấu của đạo hàm $f'(x)$, ta phải sử dụng đến $f''(x)$ và $f'''(x)$. Điều then chốt là chứng minh mỗi phương trình $f'(x) = 0$; $f''(x) = 0$ có nghiệm duy nhất trong khoảng $\left(0; \dfrac{\pi}{2}\right)$, từ đó suy ra dấu của chúng trong khoảng này. Bạn *Nghiêm Chi* (11A1, THPT Yên Phong số 2, Bắc Ninh) có lời giải tương tự như trên.

*Nguyễn Anh Dũng*

### Bài T8/462
Tìm độ dài các cạnh của khối tứ diện $ABCD$ nội tiếp trong hình cầu bán kính bằng $1$ và có tích độ dài các cạnh là $\dfrac{512}{27}$.

**Lời giải.** Gọi $a_1, a_2, \dots, a_6$ là độ dài các cạnh của khối tứ diện $ABCD$ nội tiếp trong hình cầu tâm $O$, bán kính $1$. Để ý rằng với các điểm $M, N, P$ bất kỳ ta luôn có: $2\overrightarrow{MN} \cdot \overrightarrow{MP} = MN^2 + MP^2 - NP^2$.

Do đó: $(\overrightarrow{OA} + \overrightarrow{OB} + \overrightarrow{OC} + \overrightarrow{OD})^2 \ge 0$

$$\Leftrightarrow 4 + 2\overrightarrow{OA}\cdot\overrightarrow{OB} + 2\overrightarrow{OA}\cdot\overrightarrow{OC} + 2\overrightarrow{OA}\cdot\overrightarrow{OD} + 2\overrightarrow{OB}\cdot\overrightarrow{OC} + 2\overrightarrow{OB}\cdot\overrightarrow{OD} + 2\overrightarrow{OC}\cdot\overrightarrow{OD} \ge 0$$

$$\Leftrightarrow 16 - \sum_{i=1}^6 a_i^2 \ge 0. \qquad (*)$$

Từ đó $16 \ge \displaystyle\sum_{i=1}^6 a_i^2 \ge 6\sqrt[6]{\prod_{i=1}^6 a_i^2} = 16$ (áp dụng BĐT Cauchy cho $6$ số $a_i^2$, $i = \overline{1, 6}$).

Đẳng thức xảy ra khi và chỉ khi $\overrightarrow{OA} + \overrightarrow{OB} + \overrightarrow{OC} + \overrightarrow{OD} = \overrightarrow{0}$ và $a_1 = a_2 = \dots = a_6 = \dfrac{2\sqrt{6}}{3}$.

Vậy các cạnh của tứ diện $ABCD$ có độ dài bằng nhau và bằng $\dfrac{2\sqrt{6}}{3}$. $\square$

*Nhận xét.* Hầu hết các lời giải gửi về Tòa soạn đều sử dụng định lý Lagrange: *Giả sử $G$ là trọng tâm của hệ $m$ điểm $A_1, A_2, \dots, A_m$ và $M$ là một điểm tùy ý trong không gian. Khi đó ta có hệ thức $MG^2 = \dfrac{1}{m}\sum_{i=1}^m MA_i^2 - \dfrac{1}{m^2}\sum_{1 \le i < j \le m} A_iA_j^2$* để đi đến BĐT $(*)$. Tòa soạn khen thưởng các bạn có lời giải tốt ở Hà Nội, Quảng Nam, Đăk Nông, Long An.

*Hồ Quang Vinh*

### Bài T9/462
Cho $a, b, c$ là độ dài ba cạnh của một tam giác, chứng minh rằng

$$\frac{3(a^2 + b^2 + c^2)}{(a + b + c)^2} + \frac{ab + bc + ca}{a^2 + b^2 + c^2} \le 2. \qquad (1)$$

**Lời giải** *(Theo đa số các bạn).* Ta có:

$$(1) \Leftrightarrow 3(a^2 + b^2 + c^2)^2 + (ab + bc + ca)(a + b + c)^2 \le 2(a + b + c)^2(a^2 + b^2 + c^2)$$

$$\Leftrightarrow 3(a^2 + b^2 + c^2)^2 + (ab + bc + ca)\left[(a^2 + b^2 + c^2) + 2(ab + bc + ca)\right] \le 2(a^2 + b^2 + c^2)^2 + 4(ab + bc + ca)(a^2 + b^2 + c^2)$$

$$\Leftrightarrow (a^2 + b^2 + c^2)^2 - 3(ab + bc + ca)(a^2 + b^2 + c^2) + 2(ab + bc + ca)^2 \le 0$$

$$\Leftrightarrow \left[(a^2 + b^2 + c^2) - (ab + bc + ca)\right]\left[(a^2 + b^2 + c^2) - 2(ab + bc + ca)\right] \le 0$$

$$\Leftrightarrow \frac{1}{2}\left[(a - b)^2 + (b - c)^2 + (c - a)^2\right]\left[a(a - b - c) + b(b - c - a) + c(c - a - b)\right] \le 0, \text{ đpcm.}$$

Dấu đẳng thức xảy ra khi và chỉ khi $a = b = c$. $\square$

*Nhận xét.* Đây là bài toán về bất đẳng thức cơ bản trong tam giác thuộc loại dễ của THCS nên có nhiều bạn lớp 7, 8 và 9 cũng giải được. Rất nhiều bạn ở Hà Nội, Phú Thọ, Vĩnh Phúc, Hưng Yên, Nam Định, Nghệ An, Quảng Bình, Thừa Thiên Huế, Phú Yên, Kon Tum, Vĩnh Long, Long An, Tây Ninh gửi lời giải tốt và ngắn gọn.

*Nguyễn Văn Mậu*

### Bài T10/462
Với các số nguyên dương $a, b, c$ thuộc đoạn $[1; 2015]$, hỏi có tất cả bao nhiêu bộ $(a, b, c)$ sao cho $a^3 + b^3 + c^3$ chia hết cho $9$?

**Lời giải** *(Dựa trên lời giải của bạn Nguyễn Giáp Phương Duy, 12A1, THPT Hậu Nghĩa, Long An và bạn Hoàng Công Minh, 11 Toán, THPT chuyên Phan Ngọc Hiển, Cà Mau).*

Với mỗi số nguyên $x$ đặt $x = 3k + r$, $r \in \{0, 1, 2\}$. Ta có $x^3 = (3k + r)^3 \equiv r^3 \pmod{9}$.

Từ đó $x^3 \equiv 0 \pmod{9} \Leftrightarrow x \equiv 0 \pmod{3}$; $x^3 \equiv 1 \pmod{9} \Leftrightarrow x \equiv 1 \pmod{3}$; $x^3 \equiv -1 \pmod{9} \Leftrightarrow x \equiv 2 \pmod{3}$.

Suy ra $a^3 + b^3 + c^3 \equiv 0 \pmod{9}$ khi và chỉ khi:

- *Trường hợp 1.* Cả ba số $a, b, c$ chia hết cho $3$.
- *Trường hợp 2.* Có một số chia hết cho $3$, một số chia cho $3$ dư $1$ và một số chia cho $3$ dư $2$.

Dễ thấy trong đoạn $[1; 2015]$ có $671$ số chia hết cho $3$, $672$ số chia $3$ dư $1$ và $672$ số chia $3$ dư $2$.

Vậy số bộ $(a, b, c)$ ở trường hợp 1 là $671^3$; số bộ $(a, b, c)$ ở trường hợp 2 là $3!(671)(672)(672) = 6 \cdot 671 \cdot 672^2$.

Thành thử số bộ $(a, b, c)$ thỏa mãn điều kiện đề bài là $671^3 + 6 \cdot 671 \cdot 672^2 = 2\,120\,188\,895$. $\square$

*Nhận xét.* Nhiều bạn tham gia giải bài này. Các bạn học sinh ở Bình Phước, Nam Định, Thừa Thiên Huế, Cà Mau, Tây Ninh, Hà Nam, Vĩnh Phúc, Hà Nội, Hưng Yên có lời giải tốt.

*Đặng Hùng Thắng*

### Bài T11/462
Cho $a, b, c$ là các số thực thỏa mãn $a^2 + b^2 + c^2 = 1$. Tìm giá trị nhỏ nhất của biểu thức $P = |6a^3 + bc| + |6b^3 + ca| + |6c^3 + ab|$.

**Lời giải.** Áp dụng tính chất của giá trị tuyệt đối ta có

$$|6a^3| = |(6a^3 + bc) - bc| \le |6a^3 + bc| + |bc|,$$

đẳng thức xảy ra khi và chỉ khi $(6a^3 + bc) \cdot bc \le 0$.

Suy ra $|6a^3 + bc| \ge |6a^3| - |bc| \ge |6a^3| - \dfrac{b^2 + c^2}{2}$ $(1)$ (theo bất đẳng thức Cauchy cho hai số $b^2, c^2$).

Áp dụng bất đẳng thức Cauchy cho $3$ số $|a|^3, |a|^3, \dfrac{1}{3\sqrt{3}}$ ta có

$$|a|^3 + |a|^3 + \frac{1}{3\sqrt{3}} \ge 3\sqrt[3]{|a|^3 \cdot |a|^3 \cdot \frac{1}{3\sqrt{3}}} = \sqrt{3}a^2. \qquad (2)$$

Từ $(1), (2)$ ta nhận được

$$|6a^3 + bc| \ge 3 \cdot 2|a|^3 - \frac{b^2 + c^2}{2} \ge 3\left(\sqrt{3}a^2 - \frac{1}{3\sqrt{3}}\right) - \frac{b^2 + c^2}{2} = 3\sqrt{3}a^2 - \frac{1}{\sqrt{3}} - \frac{b^2 + c^2}{2}.$$

Tương tự $|6b^3 + ac| \ge 3\sqrt{3}b^2 - \dfrac{1}{\sqrt{3}} - \dfrac{c^2 + a^2}{2}$, $|6c^3 + ab| \ge 3\sqrt{3}c^2 - \dfrac{1}{\sqrt{3}} - \dfrac{a^2 + b^2}{2}$.

Cộng theo vế ba bất đẳng thức trên ta suy ra

$$P = |6a^3 + bc| + |6b^3 + ca| + |6c^3 + ab| \ge (3\sqrt{3} - 1)(a^2 + b^2 + c^2) - \sqrt{3} = 2\sqrt{3} - 1.$$

$P = 2\sqrt{3} - 1$ khi và chỉ khi $(6a^3 + bc)bc \le 0$, $(6b^3 + ca)ca \le 0$, $(6c^3 + ab)ab \le 0$, $|a| = |b| = |c| = \dfrac{1}{\sqrt{3}}$, $a^2 + b^2 + c^2 = 1 \Leftrightarrow (a, b, c) \in \left\{\left(-\dfrac{1}{\sqrt{3}}, -\dfrac{1}{\sqrt{3}}, -\dfrac{1}{\sqrt{3}}\right), \left(-\dfrac{1}{\sqrt{3}}, \dfrac{1}{\sqrt{3}}, \dfrac{1}{\sqrt{3}}\right) \text{ và các hoán vị}\right\}$.

Vậy $\min P = 2\sqrt{3} - 1$. $\square$

*Nhận xét.* Đây là bài toán bất đẳng thức giá trị tuyệt đối hay, khó. Các bạn học sinh ở Hà Nội, Phú Thọ, Bắc Ninh, Hưng Yên, Thái Bình có lời giải tốt.

*Nguyễn Minh Đức*

### Bài T12/462
Cho tam giác $ABC$ với $(O), H$ theo thứ tự là đường tròn ngoại tiếp và trực tâm tam giác. $P$ là điểm bất kỳ trên $OH$. $A_0, B_0, C_0$ theo thứ tự là giao điểm của $AH, BH, CH$ và $BC, CA, AB$. $A_1, B_1, C_1$ theo thứ tự là giao điểm thứ hai của $AP, BP, CP$ và $(O)$. $A_2, B_2, C_2$ theo thứ tự là điểm đối xứng của $A_1, B_1, C_1$ qua $A_0, B_0, C_0$. Chứng minh rằng $H, A_2, B_2, C_2$ cùng thuộc một đường tròn có tâm thuộc $OH$.

**Lời giải.** Ta cần có một bổ đề.

*Bổ đề.* Cho tam giác $ABC$, $(O)$ là đường tròn ngoại tiếp, $H$ là trực tâm. $P$ là điểm bất kì thuộc $OH$. $B_0, C_0$ theo thứ tự là giao điểm của $BH, CH$ và $AC, AB$. $B_1, C_1$ theo thứ tự là giao điểm thứ hai của $BP, CP$ và $(O)$. $B_2, C_2$ theo thứ tự là điểm đối xứng của $B_1, C_1$ qua $B_0, C_0$. $S$ là giao điểm của đường thẳng qua $B_2$ vuông góc với $HB_2$ và đường thẳng qua $C_2$ vuông góc với $HC_2$. Khi đó $S$ thuộc $OH$.

*Chứng minh.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/466/figures/hinh-11-t12-462.svg' | relative_url }}" alt="Hình vẽ Bài T12/462 — Đường tròn (O) và định lí Pascal">
</figure>

Gọi $B_3, C_3$ theo thứ tự là giao điểm thứ hai của $BH, CH$ và $(O)$; $B_4, C_4$ theo thứ tự là giao điểm thứ hai của $B_1O, C_1O$ và $(O)$; $B_5, C_5$ theo thứ tự là giao điểm thứ hai của $B_3O, C_3O$ và $(O)$; $N = B_3B_4 \cap C_3C_4$; $Q = B_1B_5 \cap C_1C_5$; $R = B_1C_3 \cap C_1B_3$; $M$ là trung điểm của $HN$.

Áp dụng định lí Pascal cho sáu điểm $\begin{pmatrix} B_1 & B_3 & C \\ C_1 & C_3 & B \end{pmatrix}$, chú ý rằng $R = B_1C_3 \cap C_1B_3$; $P = B_1B \cap C_1C$; $H = B_3B \cap C_3C$, suy ra $R, P, H$ thẳng hàng $(1)$.

Áp dụng định lí Pascal cho sáu điểm $\begin{pmatrix} B_1 & B_3 & C_4 \\ C_1 & C_3 & B_4 \end{pmatrix}$, chú ý rằng $R = B_1C_3 \cap C_1B_3$; $O = B_1B_4 \cap C_1C_4$; $N = B_3B_4 \cap C_3C_4$, suy ra $R, O, N$ thẳng hàng $(2)$.

Áp dụng định lí Pascal cho sáu điểm $\begin{pmatrix} B_1 & B_3 & C_5 \\ C_1 & C_3 & B_5 \end{pmatrix}$, chú ý rằng $R = B_1C_3 \cap C_1B_3$; $Q = B_1B_5 \cap C_1C_5$; $O = B_3B_5 \cap C_3C_5$, suy ra $R, Q, O$ thẳng hàng $(3)$.

Từ $(1), (2)$ và $(3)$, chú ý rằng $O, H, P$ thẳng hàng, suy ra $O, H, N, Q$ thẳng hàng $(4)$.

Dễ thấy $B_0, C_0$ theo thứ tự là trung điểm của $HB_3, HC_3$. Kết hợp với $M$ là trung điểm của $HN$, suy ra $B_0M \parallel B_3N$; $C_0M \parallel C_3N$.

Từ đó, chú ý rằng $HB_1B_3B_2$, $HC_1C_3C_2$ là hình bình hành và $B_3N \perp B_3B_1$; $B_1Q \perp B_3B_1$; $B_2S \perp B_2H \parallel B_3B_1$, suy ra $B_0M \parallel B_1Q \parallel B_2S$ $(5)$.

Tương tự $C_0M \parallel C_1Q \parallel C_2S$ $(6)$. Từ $(5)$ và $(6)$, chú ý rằng $B_0, C_0$ theo thứ tự là trung điểm của $B_1B_2, C_1C_2$, suy ra $M, Q, S$ thẳng hàng $(7)$.

Từ $(4)$ và $(7)$, chú ý rằng $H, M, N$ thẳng hàng, suy ra $S$ thuộc $OH$.

*Trở lại bài toán trên.* Gọi $S$ là giao điểm của đường thẳng qua $A_2$ vuông góc với $HA_2$ và đường thẳng qua $B_2$ vuông góc với $HB_2$; $S'$ là giao điểm của đường thẳng qua $A_2$ vuông góc với $HA_2$ và đường thẳng qua $C_2$ vuông góc với $HC_2$. Theo bổ đề trên, $S$ và $S'$ cùng thuộc $OH$ và đường thẳng qua $A_2$ vuông góc với $HA_2$. Điều đó có nghĩa là $S$ trùng $S'$. Vậy $H, A_2, B_2, C_2$ cùng thuộc một đường tròn đường kính $HS$. Nói cách khác $H, A_2, B_2, C_2$ cùng thuộc một đường tròn có tâm thuộc $OH$ (đpcm). $\square$

*Nhận xét.* Bài toán này khó, chỉ có $4$ bạn tham gia giải: Phạm Ngọc Khánh (Hà Nội), Nguyễn Đức Bảo (Nghệ An), Hoàng Nhật Tuấn (Quảng Bình) và Bùi Công Minh (Bình Phước).

*Nguyễn Minh Hà*

### Bài L1/462
Đặt điện áp $u = U_0\cos\omega t$ ($U_0$ không đổi còn $\omega$ thay đổi) vào hai đầu đoạn mạch gồm điện trở thuần $R$, cuộn cảm thuần có độ tự cảm $\dfrac{4}{5\pi}\text{ H}$ và tụ điện mắc nối tiếp. Khi $\omega = \omega_0$ thì dòng điện hiệu dụng qua đoạn mạch đạt giá trị cực đại $I_m$. Khi $\omega = \omega_1$ hoặc $\omega = \omega_2$ thì cường độ dòng điện qua đoạn mạch bằng nhau và bằng $\dfrac{I_m}{\sqrt{2}}$. Biết $\omega_1 - \omega_2 = 200\pi\text{ rad/s}$. Tính giá trị của $R$.

**Lời giải.** Khi cho biết hai giá trị $\omega_1, \omega_2$ mà $I_1 = I_2 = \dfrac{I_{\max}}{n}$ thì $Z_1 = Z_2 = nR$ hay

$$\sqrt{R^2 + \left(L\omega_1 - \frac{1}{C\omega_1}\right)^2} = \sqrt{R^2 + \left(L\omega_2 - \frac{1}{C\omega_2}\right)^2} = nR.$$

Vì $\omega_1 > \omega_2$ thì chỉ có thể xảy ra trường hợp:

$$\begin{cases} L\omega_1 - \dfrac{1}{C\omega_1} = R\sqrt{n^2 - 1} \\ L\omega_2 - \dfrac{1}{C\omega_2} = -R\sqrt{n^2 - 1} \end{cases}.$$

Vì cho biết $L$ mà không biết $C$ nên khử $C$:

$$\begin{cases} L\omega_1^2 - \dfrac{1}{C} = \omega_1 R\sqrt{n^2 - 1} \\ L\omega_2^2 - \dfrac{1}{C} = -\omega_2 R\sqrt{n^2 - 1} \end{cases} \Rightarrow L(\omega_1^2 - \omega_2^2) = R\sqrt{n^2 - 1}(\omega_1 + \omega_2)$$

$$\Rightarrow R = \frac{L(\omega_1 - \omega_2)}{\sqrt{n^2 - 1}} = \frac{\dfrac{0{,}8}{\pi} \cdot 200\pi}{\sqrt{(\sqrt{2})^2 - 1}} = 160\ (\Omega). \quad \square$$

*Nhận xét.* Nhiều bạn ở Hà Nội, Bạc Liêu, Đồng Nai, Nam Định, Hưng Yên, Thái Bình đã gửi lời giải đúng.

*Đinh Thị Thái Quỳnh*

### Bài L2/462
Một nguồn phát sóng dao động điều hòa tạo ra sóng tròn đồng tâm $O$ truyền trên mặt nước với tần số $f$ và bước sóng $\lambda$. Hai điểm $M$ và $N$ thuộc mặt nước, nằm trên hai phương truyền sóng mà các phần tử nước dao động. Biết $OM = 8{,}5\lambda$; $ON = 12{,}8\lambda$ và $OM$ vuông góc với $ON$. Phương trình dao động của phần tử nước tại $M$ là $u_M = A\cos 2\pi ft\text{ (cm)}$. Cho rằng năng lượng sóng truyền đi không mất mát do sức cản của môi trường nhưng phân bố đều trên mặt sóng tròn làm cho biên độ sóng giảm dần khi truyền ra xa nguồn.

1) Viết phương trình dao động của phần tử nước tại $N$.

2) Trên đoạn $MN$, số điểm mà phần tử nước dao động ngược pha với dao động của phần tử nước tại điểm $I$ là trung điểm của $MN$ là bao nhiêu?

**Lời giải.**

a) Ta có $\dfrac{A_N}{A_M} = \sqrt{\dfrac{r_M}{r_N}} = \dfrac{\sqrt{170}}{16}$;

$$\varphi_M - \varphi_N = -\frac{2\pi}{\lambda}(OM - ON) + k2\pi \Rightarrow \varphi_N = -\frac{3}{5}\pi.$$

Vậy $u_N = \dfrac{\sqrt{170}}{16}A\cos\left(2\pi ft - \dfrac{3\pi}{5}\right)$.

b) Ta có $OI = \dfrac{\sqrt{OM^2 + ON^2}}{2} \approx 7{,}68\lambda$. Khoảng cách từ $O$ đến đoạn thẳng $MN$ là $OH \approx 7{,}08\lambda$.

Để dao động tại điểm $P$ trên đoạn $MN$ ngược pha với dao động tại $I$ thì: $OP - OI = \left(k + \dfrac{1}{2}\right)\lambda$.

- Khi $P \in HN$: $OH \le OP \le ON$, ta tìm được $6$ giá trị của $k$ thỏa mãn.
- Khi $P \in HM$: $OH \le OP \le OM$, ta tìm được $2$ giá trị của $k$ thỏa mãn.

Vậy trên $MN$ có $8$ điểm dao động ngược pha với dao động tại $I$. $\square$

*Nhận xét.* Các bạn Ngô Văn Khoa (Thái Bình), Nguyễn Văn Quân, Phạm Ngọc Nam (Nam Định) có lời giải đúng.

*Nguyễn Xuân Quang*
