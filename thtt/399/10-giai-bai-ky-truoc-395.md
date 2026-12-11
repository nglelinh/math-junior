---
layout: thtt_article
title: "Giải bài kì trước (Các bài của số 395)"
slug: "10-giai-bai-ky-truoc-395"
section: "Giải bài kì trước"
author: "Nhiều tác giả"
issue: 399
month: "09"
year: 2010
magazine_pages: "18–27"
pages: "18–27"
lang: vi
permalink: /thtt/399/10-giai-bai-ky-truoc-395/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/399/photos/header-gbkt.webp' | relative_url }}" alt="Giải bài kỳ trước">
</figure>

### Bài T1/395

*So sánh hai số:*

$$A = \frac{2^{2009} + 1}{2^{2010} + 1} \quad \text{và} \quad B = \frac{2^{2010} + 1}{2^{2011} + 1}.$$

**Lời giải.** Đặt $n = 2^{2009}$, khi đó ta có

$$A = \frac{n + 1}{2n + 1} \Rightarrow 2A = \frac{2n + 2}{2n + 1} = 1 + \frac{1}{2n + 1},$$

$$B = \frac{2n + 1}{4n + 1} \Rightarrow 2B = \frac{4n + 2}{4n + 1} = 1 + \frac{1}{4n + 1}.$$

Vì $2n + 1 < 4n + 1$ nên $\dfrac{1}{2n + 1} > \dfrac{1}{4n + 1}$, suy ra $2A > 2B$, do đó $A > B$. $\square$

*Nhận xét.* 1) Một số cách giải khác:
- $\dfrac{A}{B} = \dfrac{(n + 1)(4n + 1)}{(2n + 1)(2n + 1)} = \dfrac{4n^2 + 4n + 1 + n}{4n^2 + 4n + 1} = 1 + \dfrac{n}{4n^2 + 4n + 1} > 1 \Rightarrow A > B$.
- $\dfrac{1}{A} = \dfrac{2n + 1}{n + 1} = 2 - \dfrac{1}{n + 1}$ và $\dfrac{1}{B} = \dfrac{4n + 1}{2n + 1} = 2 - \dfrac{1}{2n + 1}$, suy ra $\dfrac{1}{A} < \dfrac{1}{B}$ nên $A > B$.

2) Có thể tổng quát hóa bài toán bằng cách so sánh hai số sau với $n, m$ là các số nguyên dương: $A = \dfrac{a^n + m}{a^{n+1} + m}$ và $B = \dfrac{a^{n+1} + m}{a^{n+2} + m}$.

3) Rất nhiều bạn giải đúng từ Phú Thọ, Vĩnh Phúc, Quảng Ninh, Nghệ An, Quảng Ngãi, TP. Hồ Chí Minh. *(VIỆT HẢI)*

### Bài T2/395

*Cho tam giác $ABC$ có $\widehat{BAC} = 45^\circ$, $AM$ là trung tuyến, $AD$ là phân giác trong của tam giác $MAC$, kẻ $DK$ vuông góc với $AB$ ($K$ thuộc $AB$). Gọi giao điểm của $AM$ với $DK$ là $I$. Chứng minh rằng nếu $AM$ là tia phân giác của góc $\widehat{BAD}$ thì $BI$ là tia phân giác của góc $\widehat{ABD}$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/399/figures/10-t2-395.svg' | relative_url }}" alt="Hình vẽ Bài T2/395">
  <figcaption>Hình vẽ Bài T2/395</figcaption>
</figure>

**Lời giải.** Nếu $AM$ là tia phân giác của góc $\widehat{BAD}$ thì từ giả thiết ta có $\widehat{BAM} = \widehat{MAD} = \widehat{DAC} = 15^\circ$.

Trên nửa mặt phẳng bờ $AC$ chứa $B$ ta dựng tam giác đều $ACE$, khi đó $AM$ là tia phân giác của $\widehat{EAC}$.

Do đó $\triangle ACM = \triangle AEM$ (c.g.c), suy ra $MC = ME$. Do $MC = MB$ nên $MC = MB = ME$. Suy ra tam giác $BEC$ vuông tại $E$ $(1)$.

Vì tam giác $ACE$ đều nên $AM \perp EC \Rightarrow AM \parallel EB \Rightarrow \widehat{EBA} = \widehat{MAB} = 15^\circ$. Lại có $\widehat{EAB} = 60^\circ - 45^\circ = 15^\circ$, từ đó $\widehat{EAB} = \widehat{EBA} \Rightarrow EB = EA = EC$ $(2)$.

Từ $(1)$ và $(2)$ suy ra tam giác $BCE$ vuông cân tại $E$. Vậy $\widehat{ABC} = \widehat{EBC} - \widehat{EBA} = 45^\circ - 15^\circ = 30^\circ = \widehat{BAD}$ nên tam giác $ABD$ cân tại $D$. Do đó $DK$ là phân giác trong của góc $\widehat{ADB}$ (vì $DK \perp AB$). Dẫn đến $BI$ là tia phân giác của góc $\widehat{ABD}$ (đpcm). $\square$

*Nhận xét.* Bài toán có nhiều cách vẽ thêm hình phụ (như kẻ $BP \perp AC$). Tuyên dương các bạn có lời giải ngắn gọn từ Phú Thọ, Nghệ An, Quảng Ngãi. *(NGUYỄN XUÂN BÌNH)*

### Bài T3/395

*Tìm tất cả các số nguyên dương $a$ và $b$ sao cho $\dfrac{a^2 + b}{b^2 - a}$ và $\dfrac{b^2 + a}{a^2 - b}$ đều là số nguyên.*

**Lời giải.** Xét các trường hợp sau:

- Nếu $a = b$ thì $\dfrac{a^2 + b}{b^2 - a} = \dfrac{b^2 + a}{a^2 - b} = \dfrac{a^2 + a}{a^2 - a} = \dfrac{a + 1}{a - 1} = 1 + \dfrac{2}{a - 1}$. Để $\dfrac{a^2 + b}{b^2 - a} \in \mathbb{Z}$ thì $a - 1$ là ước của $2$, mà $a \in \mathbb{N}^*$ nên $a = 2$; $a = 3$. Vậy $(a; b) = (2; 2)$, $(3; 3)$.
- Nếu $a > b$ thì $a \ge b + 1$; $a^2 > b$. Do đó $\dfrac{b^2 + a}{a^2 - b} \ge 1 \Rightarrow b^2 + a \ge a^2 - b \Rightarrow a + b \ge (a - b)(a + b) \Rightarrow a - b \le 1$. Suy ra $a = b + 1$.
  Từ đó ta có
  $$\frac{a^2 + b}{b^2 - a} = \frac{(b + 1)^2 + b}{b^2 - b - 1} = 1 + \frac{4b + 2}{b^2 - b - 1} \in \mathbb{Z} \Leftrightarrow \frac{4b + 2}{b^2 - b - 1} \in \mathbb{Z} \qquad (1)$$
  Nếu $b \ge 6$ thì $b^2 \ge 6b = 5b + b > 5b + 3 \Rightarrow b^2 - b - 1 > 4b + 2 \Rightarrow \dfrac{4b + 2}{b^2 - b - 1} \notin \mathbb{Z}$.
  Vậy $1 \le b \le 5$. Thử trực tiếp với $b = 1, 2, 3, 4, 5$, ta tìm được $b = 1, b = 2$ thỏa mãn $(1)$. Tương ứng tìm được $a = 2, a = 3$. Dễ thấy các cặp $(2; 1)$ và $(3; 2)$ thỏa mãn ĐK bài toán.
- Nếu $a < b$ thì tương tự trường hợp trên, tìm được $(a; b) = (1; 2)$ và $(a; b) = (2; 3)$.

*Kết luận.* Các cặp số nguyên dương $(a; b)$ cần tìm là $(2; 2)$, $(3; 3)$, $(2; 1)$, $(3; 2)$, $(1; 2)$, $(2; 3)$. $\square$

*Nhận xét.* Trường hợp $a > b$ có thể chặn bằng $4b + 2 \ge b^2 - b - 1 \Leftrightarrow b^2 - 5b - 3 \le 0 \Leftrightarrow \dfrac{5 - \sqrt{37}}{2} \le b \le \dfrac{5 + \sqrt{37}}{2}$. Tuyên dương các bạn có lời giải tốt từ Vĩnh Phúc, Phú Thọ, Hà Nội, Quảng Ngãi. *(TRẦN HỮU NAM)*

### Bài T4/395

*Tìm giá trị nhỏ nhất của biểu thức $P = a + b + c$. Biết rằng $a, b, c$ là các số thực thỏa mãn điều kiện $3 \le a, b, c \le 5$ và $a^2 + b^2 + c^2 = 50$.*

**Lời giải.** Vì $3 \le a, b, c \le 5$ nên:
- $(a - 3)(b - 3)(c - 3) \ge 0 \Leftrightarrow abc - 3(ab + bc + ca) + 9(a + b + c) - 27 \ge 0 \qquad (1)$
- $(5 - a)(5 - b)(5 - c) \ge 0 \Leftrightarrow -abc + 5(ab + bc + ca) - 25(a + b + c) + 125 \ge 0 \qquad (2)$

Cộng theo vế hai BĐT $(1)$ và $(2)$ ta được $2(ab + bc + ca) - 16(a + b + c) + 98 \ge 0$.

Lại có $a^2 + b^2 + c^2 = 50$, suy ra

$$(a + b + c)^2 - 16(a + b + c) + 48 \ge 0 \Leftrightarrow P^2 - 16P + 48 \ge 0 \Leftrightarrow (P - 8)^2 \ge 16 \qquad (3)$$

Vì $a, b, c \ge 3$ nên $P \ge 9$, kết hợp với $(3)$ suy ra $P - 8 \ge 4 \Rightarrow P \ge 12$.

$$P = 12 \Leftrightarrow \begin{cases} a + b + c = 12 \\ a^2 + b^2 + c^2 = 50 \\ (a - 3)(b - 3)(c - 3) = 0 \\ (5 - a)(5 - b)(5 - c) = 0 \end{cases}$$

hay $(a; b; c) = (3; 4; 5)$ và các hoán vị của nó. Vậy giá trị nhỏ nhất của $P$ là $12$. $\square$

*Nhận xét.* Lưu ý tránh sai lầm khi cộng $(a - 3)(a - 5) \le 0$ cho $a, b, c$ dẫn tới $P \ge \dfrac{95}{8}$, vì dấu bằng không xảy ra khi $a^2 + b^2 + c^2 = 50$. Tuyên dương các bạn có lời giải đúng, ngắn gọn từ Hà Nội, Phú Thọ, Nam Định, Bắc Ninh, Vĩnh Phúc, Thanh Hóa, Nghệ An, TP. Hồ Chí Minh, Đồng Nai. *(PHẠM THỊ BẠCH NGỌC)*

### Bài T5/395

*Cho tam giác $ABC$. Tia phân giác của góc $\widehat{BAC}$ cắt tia phân giác của góc $\widehat{ABC}$ ở $I$ và cắt cạnh $BC$ ở $E$. Đường vuông góc với $AE$ tại $E$ cắt cung $\widehat{BIC}$ của đường tròn ngoại tiếp tam giác $BIC$ ở $H$. Chứng minh rằng $AH$ tiếp xúc với cung $\widehat{BIC}$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/399/figures/10-t5-395.svg' | relative_url }}" alt="Hình vẽ Bài T5/395">
  <figcaption>Hình vẽ Bài T5/395</figcaption>
</figure>

**Lời giải.** Gọi $M$ là giao điểm thứ hai của $AI$ với đường tròn $(O)$ ngoại tiếp tam giác $ABC$. Vì $AI$ là phân giác của $\widehat{BAC}$ nên $MB = MC$. Mặt khác, vì

$$\widehat{IBM} = \widehat{IBC} + \widehat{CBM} = \widehat{IBA} + \widehat{CAM} = \widehat{IBA} + \widehat{BAI} = \widehat{BIM}$$

nên tam giác $BMI$ cân tại $M$, suy ra $MB = MI = MC$. Do đó $M$ là tâm đường tròn ngoại tiếp tam giác $BIC$, suy ra $MB = MH$ $(*)$.

Hai tam giác $BEM$ và $ABM$ có góc $M$ chung, $\widehat{EBM} = \widehat{BAM}$ nên chúng đồng dạng, suy ra $\dfrac{EM}{BM} = \dfrac{BM}{AM} \Rightarrow EM \cdot AM = BM^2$.

Kết hợp với $(*)$ ta có $EM \cdot AM = MH^2$ mà $HE \perp AM$, và $E$ nằm giữa $A$ và $M$ suy ra $AH \perp MH$ hay $AH$ là tiếp tuyến của đường tròn $(M)$ (đpcm). $\square$

*Nhận xét.* Tuyên dương các bạn có lời giải tốt nhất từ Vĩnh Phúc, Hà Nam, Nghệ An, Phú Thọ, Hà Nội. *(PHAN THỊ MINH NGUYỆT)*

### Bài T6/395

*Gọi $I$ là tâm đường tròn nội tiếp tam giác $ABC$ có độ dài các cạnh $BC = a$, $CA = b$ và $AB = c$. Các đường thẳng $AI, BI, CI$ kéo dài cắt đường tròn ngoại tiếp tam giác $ABC$ lần lượt tại $A', B', C'$. Chứng minh rằng*

$$(p - a)IA'^2 + (p - b)IB'^2 + (p - c)IC'^2 = \frac{1}{2}abc,$$

*trong đó $p = \dfrac{1}{2}(a + b + c)$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/399/figures/10-t6-395.svg' | relative_url }}" alt="Hình vẽ Bài T6/395">
  <figcaption>Hình vẽ Bài T6/395</figcaption>
</figure>

**Lời giải.** Giả sử $O, R, r$ lần lượt là tâm, bán kính đường tròn ngoại tiếp, bán kính đường tròn nội tiếp tam giác $ABC$. Gọi $D$ là tiếp điểm của đường tròn $(I; r)$ với cạnh $AB$. Khi đó $ID = AD \cdot \tan\dfrac{A}{2}$, hay $r = (p - a)\tan\dfrac{A}{2}$.

Vì $S_{ABC} = p \cdot r$ nên $S_{ABC} = p(p - a)\tan\dfrac{A}{2}$. Lại có $S_{ABC} = \dfrac{1}{2}bc\sin A$, suy ra

$$p - a = \frac{bc\cos^2\dfrac{A}{2}}{p} \qquad (1)$$

Kẻ đường kính $A'E$ của đường tròn $(O)$. Ta thấy tam giác $A'IB$ cân tại $A'$ (do $\widehat{A'BI} = \widehat{A'IB} = \dfrac{\widehat{BAC} + \widehat{ABC}}{2}$) nên

$$IA' = BA' = A'E \cdot \sin\frac{A}{2} = 2R\sin\frac{A}{2} = \frac{a}{2\cos\dfrac{A}{2}} \qquad (2)$$

Từ $(1)$ và $(2)$ suy ra $(p - a)IA'^2 = \dfrac{a^2 bc}{4p}$. Tương tự $(p - b)IB'^2 = \dfrac{ab^2 c}{4p}$; $(p - c)IC'^2 = \dfrac{abc^2}{4p}$.

Do đó $(p - a)IA'^2 + (p - b)IB'^2 + (p - c)IC'^2 = \dfrac{abc(a + b + c)}{4p} = \dfrac{1}{2}abc$ (đpcm). $\square$

*Nhận xét.* Rất nhiều bạn gửi lời giải đúng và gọn (từ Hà Nội, Hải Phòng, Phú Thọ, Vĩnh Phúc, Thái Bình, Thanh Hóa, Nghệ An, Hà Tĩnh, Quảng Trị, Đà Nẵng, Quảng Nam, Bình Định, Phú Yên, Cần Thơ, Bến Tre, Tiền Giang). *(HỒ QUANG VINH)*

### Bài T7/395

*Giả sử tam giác $ABC$ ($BC = a, AC = b, AB = c$) có ba góc $A, B, C$ thỏa mãn điều kiện $\cos A + \cos B = 2\cos C$. Chứng minh bất đẳng thức $c \ge \dfrac{8}{9}\max\{a, b\}$. Đẳng thức xảy ra khi nào?*

**Lời giải.** *(Theo đa số các bạn).* Không giảm tính tổng quát có thể giả sử $a \ge b$. Sử dụng định lí côsin trong tam giác $ABC$, điều kiện bài toán tương đương với

$$\frac{b^2 + c^2 - a^2}{2bc} + \frac{a^2 + c^2 - b^2}{2ac} = \frac{a^2 + b^2 - c^2}{ab} \Leftrightarrow \frac{(b + c)^2 - a^2}{2bc} + \frac{(a + c)^2 - b^2}{2ac} = \frac{(a + b)^2 - c^2}{ab}$$

$$\Leftrightarrow \frac{(b + c - a)(a + b + c)}{2bc} + \frac{(a + c - b)(a + b + c)}{2ac} = \frac{(a + b - c)(a + b + c)}{ab}$$

$$\Leftrightarrow a(b + c - a) + b(a + c - b) = 2c(a + b - c) \Leftrightarrow a^2 + b^2 - 2c^2 - 2ab + ac + bc = 0 \qquad (1)$$

*Cách 1.* Từ $(1)$ suy ra $b$ là nghiệm của PT $x^2 - (2a - c)x + a^2 + ac - 2c^2 = 0$. PT này có nghiệm nên $\Delta = 9c^2 - 8ac \ge 0$. Suy ra $c \ge \dfrac{8}{9}a = \dfrac{8}{9}\max\{a, b\}$.

*Cách 2.* Từ $(1)$ suy ra $c$ là nghiệm của PT $2x^2 - (a + b)x + 2ab - a^2 - b^2 = 0$. Từ đó, do $c > 0$ nên $c = \dfrac{a + b + \sqrt{(a + b)^2 + 8(a - b)^2}}{4}$. Khi đó điều phải chứng minh tương đương với

$$c \ge \frac{8}{9}a \Leftrightarrow 9\sqrt{(a + b)^2 + 8(a - b)^2} \ge 23a - 9b \qquad (2)$$

Vì $a \ge b \Rightarrow 23a - 9b \ge 0$, nên $(2)$ tương đương với $81(9a^2 + 9b^2 - 14ab) \ge 529a^2 - 414ab + 81b^2 \Leftrightarrow (5a - 9b)^2 \ge 0$ (luôn đúng).

Đẳng thức xảy ra khi $a : b : c = 9 : 5 : 8$ hoặc $a : b : c = 5 : 9 : 8$. $\square$

*Nhận xét.* Bài toán tổng quát: Với hai số thực $m, n$ thỏa mãn $m\cos A + n\cos B = (m + n)\cos C$, đặt $t = \max\{a, b\}$ ta có $c^2(5m^2 + 4mn) + t^2(m - n)^2 - 2tc(m - n)(m + 2n) \ge 0$. Tuyên dương các bạn có lời giải tốt từ Vĩnh Phúc, Thái Bình, Hải Dương, Thanh Hóa, Nghệ An, Quảng Trị, Bến Tre, Quảng Nam. *(NGUYỄN THANH HỒNG)*

### Bài T8/395

*Giải phương trình $x^{\log_7 11} + 3^{\log_7 x} = 2x$.*

**Lời giải.** Điều kiện $x > 0$. PT có thể viết thành $11^{\log_7 x} + 3^{\log_7 x} = 2 \cdot 7^{\log_7 x}$ $(1)$.

Giả sử PT có nghiệm $x = \alpha$, nghĩa là

$$11^{\log_7 \alpha} + 3^{\log_7 \alpha} = 2 \cdot 7^{\log_7 \alpha} \Leftrightarrow 11^{\log_7 \alpha} - 7^{\log_7 \alpha} = 7^{\log_7 \alpha} - 3^{\log_7 \alpha} \qquad (2)$$

Xét hàm số $f(t) = (t + 4)^{\log_7 \alpha} - t^{\log_7 \alpha}$. Hàm số $f(t)$ liên tục và có $f'(t) = \log_7 \alpha \left((t + 4)^{\log_7 \alpha - 1} - t^{\log_7 \alpha - 1}\right)$ khi $t > 0$. Ta có $(2) \Leftrightarrow f(7) = f(3)$.

Theo định lí Lagrange, tồn tại giá trị $c \in (3; 7)$ sao cho

$$f'(c) = \frac{f(7) - f(3)}{7 - 3} = 0 \Rightarrow \log_7 \alpha \left((c + 4)^{\log_7 \alpha - 1} - c^{\log_7 \alpha - 1}\right) = 0$$

$$\Leftrightarrow \left[\begin{aligned} &\log_7 \alpha = 0 \\ &(c + 4)^{\log_7 \alpha - 1} = c^{\log_7 \alpha - 1} \end{aligned}\right. \Leftrightarrow \left[\begin{aligned} &\log_7 \alpha = 0 \\ &\log_7 \alpha = 1 \end{aligned}\right. \Leftrightarrow \left[\begin{aligned} &\alpha = 1 \\ &\alpha = 7. \end{aligned}\right.$$

Thử lại, ta thấy PT đã cho có hai nghiệm là $x = 1$; $x = 7$. $\square$

*Nhận xét.* Cách khác: Đặt $t = \log_7 x$, PT $(1)$ trở thành $\left(\dfrac{11}{7}\right)^t + \left(\dfrac{3}{7}\right)^t = 2$. Xét $f(t) = \left(\dfrac{11}{7}\right)^t + \left(\dfrac{3}{7}\right)^t - 2$ có $f(0) = f(1) = 0$ và $f''(t) > 0$, nên PT có đúng hai nghiệm $t = 0, t = 1$. Tuyên dương các bạn có lời giải tốt từ Yên Bái, Thái Bình, Quảng Nam, Quảng Ngãi, Cà Mau, Cần Thơ. *(NGUYỄN ANH DŨNG)*

### Bài T9/395

*Giải phương trình $\sqrt[3]{3x + 4} = x^3 + 3x^2 + x - 2$.*

**Lời giải.** Cộng hai vế với $3x + 4$, ta được PT tương đương

$$3x + 4 + \sqrt[3]{3x + 4} = (x + 1)^3 + (x + 1) \Leftrightarrow \sqrt[3]{3x + 4} = x + 1$$

(vì nếu $a < b$ thì $a^3 < b^3 \Rightarrow a^3 + a < b^3 + b$)

$$\Leftrightarrow (x + 1)^3 - 3(x + 1) = 1 \qquad (1)$$

Xét trường hợp $|x + 1| \le 2$. Khi đó tồn tại duy nhất $\varphi \in [0; \pi]$ sao cho $x + 1 = 2\cos\varphi$. Suy ra $(x + 1)^3 - 3(x + 1) = 2(4\cos^3\varphi - 3\cos\varphi) = 2\cos 3\varphi$.

Do đó $(1) \Leftrightarrow 2\cos 3\varphi = 1 \Leftrightarrow \cos 3\varphi = \dfrac{1}{2} \Leftrightarrow 3\varphi = \pm\dfrac{\pi}{3} + 2k\pi \Leftrightarrow \varphi = \pm\dfrac{\pi}{9} + \dfrac{2k\pi}{3}$ ($k \in \mathbb{Z}$).

Kết hợp với $0 \le \varphi \le \pi$, suy ra $\varphi \in \left\{\dfrac{\pi}{9}; \dfrac{5\pi}{9}; \dfrac{7\pi}{9}\right\}$. Chú ý rằng đa thức bậc ba có không quá ba nghiệm thực. Bởi vậy PT $(1)$ có ba nghiệm

$$x \in \left\{2\cos\frac{\pi}{9} - 1;\; 2\cos\frac{5\pi}{9} - 1;\; 2\cos\frac{7\pi}{9} - 1\right\}. \quad \square$$

*Nhận xét.* Tuyên dương các bạn có lời giải tốt từ Phú Thọ, Hưng Yên, Hà Nam, Nam Định, Thanh Hóa, Nghệ An, Quảng Nam, Quảng Ngãi, Bình Định. *(NGUYỄN MINH ĐỨC)*

### Bài T10/395

*Cho $X$ là tập hợp con của tập hợp $\{1, 2, 3, \dots, 2010\}$ thỏa mãn đồng thời các điều kiện sau đây:*
1) $|X| = 62$.
2) *Với mọi $x \in X$ đều tồn tại $a, b \in X \cup \{0; 2011\}$ ($a$ và $b$ đều khác $x$) sao cho $x = \dfrac{a + b}{2}$.*

*Chứng minh rằng có hai phần tử $x, y$ của $X$ sao cho $|x - y| \ge 11$ và $\dfrac{x + y}{2}$ không thuộc $X$.*

**Lời giải.** *(Theo đa số các bạn).* Giả sử $X$ có $62$ phần tử $x_1, x_2, \dots, x_{62}$ đã được sắp thứ tự $x_1 < x_2 < \dots < x_{62}$. Ta chứng minh bài toán bằng phương pháp phản chứng.

Giả sử không tồn tại hai phần tử $x, y$ của $X$ sao cho $|x - y| \ge 11$ và $\dfrac{x + y}{2}$ không thuộc $X$. Ta sẽ chứng minh rằng các phần tử của $X$ đều cùng tính chẵn lẻ.

Vì $X \subset \{1, 2, 3, \dots, 2010\}$ nên $x_{i+1} \ge x_i + 1$ với $i = 1, 2, \dots, 61$. Do đó $x_{62} - x_k \ge 11$, với $k = 1, 2, \dots, 51$. Suy ra $x_k$ ($k = 1, 2, \dots, 51$) cùng tính chẵn lẻ với $x_{62}$, vì nếu không như vậy, tức tồn tại $x_k$ khác tính chẵn lẻ với $x_{62}$, thì $\dfrac{x_k + x_{62}}{2} \notin X$, trái với giả thiết. Lập luận tương tự, ta thấy $x_l$ ($l = 12, 13, \dots, 62$) cùng tính chẵn lẻ với $x_1$. Từ đó suy ra mọi $x_1, x_2, \dots, x_{62}$ cùng tính chẵn lẻ.

Tiếp theo, với giả thiết 2) của bài toán thì tồn tại $a, b \in X \cup \{0; 2011\}$ ($a \ne b$) sao cho $x_{62} = \dfrac{a + b}{2}$. Vì $x_{62} > x_i$, $i = 1, 2, \dots, 61$ nên tồn tại $x_p$, với $p = 1, 2, \dots, 61$ sao cho $x_{62} = \dfrac{x_p + 2011}{2}$, kéo theo $x_p$ là một số lẻ. Tương tự, do $x_1 < x_i$ với $i = 2, 3, \dots, 61$ nên tồn tại $x_q$ với $q = 2, 3, \dots, 61$ sao cho $x_1 = \dfrac{x_q + 0}{2}$, kéo theo $x_q$ là một số chẵn. Như vậy, $x_p$ và $x_q$ là hai phần tử của $X$ khác tính chẵn lẻ, trái với kết quả khẳng định ở trên, tức điều giả sử là sai.

*Kết luận.* Vậy có hai phần tử $x, y$ của $X$ sao cho $|x - y| \ge 11$ và $\dfrac{x + y}{2}$ không thuộc $X$. $\square$

*Nhận xét.* Có thể thay $|X| = 33$, hoặc tổng quát hóa (bạn La Hồng Quân, THPT chuyên Lam Sơn, Thanh Hóa): với $X \subset \{1, \dots, n\}$, $|X| = k \ge 2$, luôn có $x, y \in X$ sao cho $|x - y| \ge \left[\dfrac{k}{2}\right] - 1$ và $\dfrac{x + y}{2} \notin X$. Tuyên dương các bạn có lời giải đúng từ Vĩnh Phúc, Hải Dương, Hà Nam, Nam Định, Thái Bình, Thanh Hóa, Nghệ An, Phú Yên, Quảng Nam, Bến Tre, Đà Nẵng. *(NGUYỄN VĂN MẬU)*

### Bài T11/395

*Người ta dán hai mép đối diện một bàn cờ $n \times n$ ($n \in \mathbb{N}^*$) ô vuông thành một hình trụ và sau đó dán hai mép đối diện của hình trụ lại thành một bàn cờ hình xuyến. Chứng minh rằng có thể xếp $n$ quân Hậu trên bàn cờ hình xuyến $n \times n$ này sao cho chúng đôi một không ăn nhau khi và chỉ khi $(n, 6) = 1$. (Hai quân Hậu ăn được nhau nếu chúng trên cùng một cột, một hàng, hoặc trên cùng một đường chéo).*

**Lời giải.** Ta lập hệ trục tọa độ theo hai cạnh liên tiếp của bàn cờ ban đầu. Như vậy mỗi ô vuông của bàn cờ ứng với mỗi tọa độ $(i; j)$, ($1 \le i, j \le n$). Dễ thấy rằng trên bàn cờ hình xuyến, hai quân Hậu ở hai ô $(x_1; y_1)$ và $(x_2; y_2)$ ăn được nhau khi và chỉ khi xảy ra một trong các điều kiện sau:
- Cùng hàng: $x_1 \equiv x_2 \pmod{n}$ $(1)$
- Cùng cột: $y_1 \equiv y_2 \pmod{n}$ $(2)$
- Cùng đường chéo phụ: $x_1 - y_1 \equiv x_2 - y_2 \pmod{n}$ $(3)$
- Cùng đường chéo chính: $x_1 + y_1 \equiv x_2 + y_2 \pmod{n}$ $(4)$

**Điều kiện đủ.** Nếu $(n, 6) = 1$, ta xếp $n$ quân Hậu theo cách đặt quân Hậu thứ $i$ vào ô tọa độ $(i;\, 2i \bmod n)$. Chẳng hạn, nếu $n = 7$ thì quân Hậu thứ năm được đặt vào ô $(5; 3)$. Dễ kiểm tra thấy hai quân Hậu $(i; 2i)$ và $(j; 2j)$ ($1 \le i, j \le n, i \ne j$) không thể ăn nhau được, vì từ $(n, 6) = 1$ ta có:
- Không cùng hàng do $i \not\equiv j \pmod{n}$;
- Không cùng cột do $2i \not\equiv 2j \pmod{n}$;
- Không cùng đường chéo phụ do $i - 2i \not\equiv j - 2j \pmod{n}$;
- Không cùng đường chéo chính do $i + 2i \not\equiv j + 2j \pmod{n}$.

**Điều kiện cần.** Giả sử có thể xếp $n$ quân Hậu đôi một không ăn nhau trên bàn cờ hình xuyến $n \times n$ ô vuông. Do $(1)$, trên mỗi hàng có đúng một quân Hậu, cho nên ta kí hiệu tọa độ của quân Hậu trên hàng $i$ là $(i; \pi(i))$. Theo $(2)$, $\pi(i) \bmod n$ là một hoán vị của $1, 2, \dots, n$. Theo $(3)$ và $(4)$ ta có:
- $\pi(i) - i \pmod{n}$, $i = 1, 2, \dots, n$, là một hoán vị của $1, 2, \dots, n$ $(5)$
- $\pi(i) + i \pmod{n}$, $i = 1, 2, \dots, n$, là một hoán vị của $1, 2, \dots, n$ $(6)$

Từ $(5)$ ta có

$$\sum_{i=1}^{n}(\pi(i) - i) \equiv \sum_{i=1}^{n} i \pmod{n} \Rightarrow 0 \equiv \frac{n(n + 1)}{2} \pmod{n}.$$

Suy ra $(n + 1) \mathrel{\vdots} 2 \Rightarrow (n, 2) = 1$ $(7)$.

Từ $(5)$ và $(6)$ ta có

$$\sum_{i=1}^{n}\left((\pi(i) - i)^2 + (\pi(i) + i)^2\right) \equiv 2\sum_{i=1}^{n} i^2 \pmod{n}$$

$$\Rightarrow 4\sum_{i=1}^{n} i^2 \equiv 2\sum_{i=1}^{n} i^2 \pmod{n} \Rightarrow 2\sum_{i=1}^{n} i^2 \equiv 0 \pmod{n}$$

$$\Rightarrow \frac{n(n + 1)(2n + 1)}{3} \equiv 0 \pmod{n}.$$

Suy ra $(n + 1)(2n + 1) \mathrel{\vdots} 3 \Rightarrow (n, 3) = 1$ $(8)$.

Từ $(7)$ và $(8)$ suy ra $(n, 6) = 1$ (đpcm). $\square$

*Nhận xét.* Rất ít bạn gửi lời giải tới tòa soạn và không bạn nào cho lời giải đúng. *(VŨ ĐÌNH HÒA)*

### Bài T12/395

*Cho lục giác $ABCDEF$ nội tiếp đường tròn có $AC$ song song với $DF$, $BE$ là đường kính của đường tròn. Gọi $M$ và $N$ theo thứ tự là giao điểm của $AB$ với $EF$ và $BC$ với $DE$; $I$ là giao điểm của $AN$ với $CM$. Chứng minh rằng $EI$ vuông góc với $AC$.*

**Lời giải.**

**Bổ đề.** *Về phía ngoài tam giác $ABC$ ta dựng hai tam giác $ABE, ACF$ đồng dạng và theo thứ tự vuông tại $B, C$; $BF$ cắt $CE$ tại $H$. Khi đó $AH \perp BC$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/399/figures/10-t12-395-hinh-1.svg' | relative_url }}" alt="Hình 1 — Bổ đề Bài T12/395">
  <figcaption>Hình 1</figcaption>
</figure>

*Chứng minh bổ đề (Hình 1).* Trên đường thẳng qua $A$ vuông góc với $BC$ lấy điểm $K$ sao cho $\dfrac{KA}{CB} = \dfrac{BA}{EB}$ $(1)$.

Vì $AK \perp BC$, $AB \perp BE$ và các góc $\widehat{KAB}, \widehat{CBE}$ cùng tù nên $\widehat{KAB} = \widehat{CBE}$ $(2)$.

Từ $(1)$ và $(2)$ suy ra $\triangle KAB \backsim \triangle CBE$. Do đó $\widehat{ABK} = \widehat{BEC}$. Chú ý rằng $\widehat{ABE} = 90^\circ$, suy ra $KB \perp CE$ $(3)$.

Lại có $\triangle ABE \backsim \triangle ACF$ (giả thiết) suy ra $\dfrac{BA}{EB} = \dfrac{CA}{FC}$ $(4)$. Từ $(1)$ và $(4)$ suy ra $\dfrac{KA}{BC} = \dfrac{CA}{FC}$. Hoàn toàn chứng minh tương tự như trên, suy ra $KC \perp BF$ $(5)$.

Từ $(3)$ và $(5)$ suy ra $H$ là trực tâm của tam giác $KBC$. Do đó $KH \perp BC$ mà $KA \perp BC$ (cách vẽ), suy ra ba điểm $K, A, H$ thẳng hàng, dẫn đến $AH \perp BC$ (đpcm).

*Trở lại giải bài toán (Hình 2).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/399/figures/10-t12-395-hinh-2.svg' | relative_url }}" alt="Hình 2 — Bài T12/395">
  <figcaption>Hình 2</figcaption>
</figure>

Vì $AC \parallel FD$ nên $AE = CD$. Do đó $\widehat{MEA} = \widehat{FEA} = \widehat{DEC} = \widehat{NEC}$ $(6)$.

Vì $BE$ là đường kính của đường tròn $(O)$ nên các góc $\widehat{BAE}, \widehat{BCE}$ là góc vuông. Do đó các góc $\widehat{MAE}, \widehat{NCE}$ cũng là góc vuông $(7)$.

Từ $(6)$ và $(7)$ suy ra hai tam giác $EAM$ và $ECN$ đồng dạng với nhau và theo thứ tự vuông tại $A$ và $C$. Áp dụng bổ đề trên ta có $EI \perp AC$. $\square$

*Nhận xét.* Tuyên dương các bạn có lời giải tương đối tốt từ Vĩnh Phúc, Ninh Bình, Hà Nam, Hải Dương, Thanh Hóa, Đà Nẵng, Bến Tre. *(NGUYỄN MINH HÀ)*

### Bài L1/395

*Một sợi dây đồng chất chiều dài $\dfrac{\pi R}{2}$ nằm trên một hình trụ nhẵn bán kính $R$ có trục nằm ngang. Tìm lực căng của sợi dây tại điểm $A$ (xác định bởi góc $\alpha$ như hình vẽ) ngay sau khi thả. Cho khối lượng sợi dây bằng $m$, gia tốc trọng trường bằng $g$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/399/figures/10-l1-395.svg' | relative_url }}" alt="Hình vẽ Bài L1/395">
  <figcaption>Hình vẽ Bài L1/395</figcaption>
</figure>

**Lời giải.** Ở thời điểm ngay sau khi thả dây, gia tốc của các phần tử có phương tiếp tuyến và bằng nhau về độ lớn, ta kí hiệu gia tốc này là $a$.

Xét trong khoảng thời gian $t$ rất ngắn sao cho gia tốc là không đổi, sợi dây dịch chuyển được một đoạn nhỏ $l = \dfrac{at^2}{2}$ và đạt vận tốc $v = at$.

Ta sẽ sử dụng định luật bảo toàn năng lượng để tìm gia tốc $a$ của dây. Xem như đoạn dây độ dài $l$ chuyển xuống đầu dưới, do đó độ cao của phần dây bị giảm một đoạn $R$. Độ giảm thế năng của đoạn dây đó sẽ chuyển thành động năng của toàn bộ sợi dây, ta có

$$\frac{ml}{\dfrac{\pi R}{2}} gR = \frac{mv^2}{2}.$$

Thay các biểu thức của $l$ và $v$ vào đẳng thức trên ta được $a = \dfrac{2g}{\pi}$.

Bây giờ ta xét phần dây phía dưới điểm $A$ có khối lượng $\dfrac{m\alpha}{\dfrac{\pi}{2}}$. Động năng của phần dây này có được bằng tổng công do trọng lực của nó và công của lực căng $T$ của dây tại $A$. Áp dụng định luật bảo toàn năng lượng ta có

$$\frac{ml}{\dfrac{\pi R}{2}} \cdot gR\sin\alpha - Tl = \frac{m\alpha}{\dfrac{\pi}{2}} \cdot \frac{v^2}{2}.$$

Thay $l, v$ ở trên vào đẳng thức này ta được

$$T = \left(\sin\alpha - \frac{2\alpha}{\pi}\right) \cdot \frac{2mg}{\pi}.$$

Từ kết quả này ta thấy lực căng ở hai đầu dây là bằng không (do $\alpha = 0$ hoặc $\alpha = \dfrac{\pi}{2}$). $\square$

*Nhận xét.* Tuyên dương các bạn có lời giải đúng từ Thái Nguyên, Quảng Ngãi. *(NGUYỄN XUÂN QUANG)*

### Bài L2/395

*Cho $N$ điện tích điểm dương $q$ như nhau, nằm cách đều nhau trên một đường tròn tâm $O$ bán kính $R$. Cần đặt tại tâm đường tròn một điện tích bằng bao nhiêu để hệ cân bằng? Khảo sát thêm với các trường hợp riêng $N = 3$ và $N = 4$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/399/figures/10-l2-395.svg' | relative_url }}" alt="Hình vẽ Bài L2/395">
  <figcaption>Hình vẽ Bài L2/395</figcaption>
</figure>

**Lời giải.** Ta khảo sát bài toán trong hai trường hợp $N$ chẵn và $N$ lẻ.

**a) Trường hợp $N$ lẻ.** Gọi điện tích của các điện tích điểm dương là $q$. Xét lực tác dụng lên điện tích điểm dương được đặt tại điểm $C$ bất kì. Trừ điện tích ở $C$, các điện tích còn lại đều có vị trí đối xứng với nhau từng đôi một qua đường kính $C'C$.

Kí hiệu các điện tích ở về hai phía của đường kính qua $C'C$ lần lượt là $1, 2, \dots, i - 1, i, i + 1, \dots, n$ (với $n = \dfrac{N - 1}{2}$), sao cho các cặp điện tích đối xứng nhau qua $C'C$ mang cùng số thứ tự. Hai điện tích dương thứ $i$ (đối xứng nhau qua đường kính $C'C$, xem hình vẽ) tác dụng lên điện tích dương đặt ở $C$ hai lực đẩy $\vec{F}_i$ có độ lớn bằng nhau $F_i = \dfrac{kq^2}{r_i^2}$, với

$$r_i^2 = 2R^2(1 - \cos a_i) = 2R^2\left(1 - \cos\frac{2\pi i}{N}\right) = 4R^2\sin^2\frac{\pi i}{N}.$$

Tổng hai lực của hai điện tích dương thứ $i$ tác dụng lên điện tích dương đặt tại $C$ có phương của đường kính $C'C$ (cũng là phương $Ox$, hình vẽ), và có độ lớn bằng

$$2F_i\cos b_i = \frac{kq^2\cos b_i}{2R^2\sin^2\dfrac{\pi i}{N}} = \frac{kq^2\sin\dfrac{a_i}{2}}{2R^2\sin^2\dfrac{\pi i}{N}} = \frac{kq^2}{2R^2\sin\dfrac{\pi i}{N}} \qquad \left(\text{do } a_i = \frac{2\pi i}{N};\; b_i = \frac{\pi - a_i}{2}\right).$$

Vì vậy, hợp lực mà $(N - 1)$ điện tích dương khác tác dụng lên điện tích dương đặt tại $C$ sẽ có phương của đường kính $C'C$, có chiều hướng ra xa tâm $O$, và có độ lớn bằng

$$F = \frac{kq^2}{2R^2}\sum_{i=1}^{\frac{N-1}{2}}\frac{1}{\sin\dfrac{\pi i}{N}}.$$

Để hệ cân bằng thì tại tâm $O$ phải đặt một điện tích âm $Q$ sao cho lực $\vec{F}'$ mà $Q$ tác dụng lên điện tích dương đặt tại $C$ cân bằng với lực $\vec{F}$, nghĩa là $\vec{F}' = -\vec{F}$. Từ đó suy ra

$$\frac{kqQ}{R^2} = -\frac{kq^2}{2R^2}\sum_{i=1}^{\frac{N-1}{2}}\frac{1}{\sin\dfrac{\pi i}{N}} \quad \text{hay} \quad Q = -\frac{q}{2}\sum_{i=1}^{\frac{N-1}{2}}\frac{1}{\sin\dfrac{\pi i}{N}}.$$

- *Trường hợp $N = 3$* thì $Q = -\dfrac{q}{2\sin\dfrac{\pi}{3}} = -\dfrac{q}{\sqrt{3}}$.

**b) Trường hợp $N$ chẵn.** Xét tương tự như trên, nhưng sẽ còn một điện tích dương $q$ đối xứng với điện tích dương đặt tại $C$ qua tâm $O$. Do đó, lực đẩy tổng hợp lên điện tích đặt tại $C$ cũng có phương của đường kính $C'C$, có chiều ra xa tâm $O$, và có độ lớn bằng

$$F = \frac{kq^2}{4R^2} + \frac{kq^2}{2R^2}\sum_{i=1}^{\frac{N-2}{2}}\frac{1}{\sin\dfrac{\pi i}{N}}.$$

Để hệ cân bằng thì tại $O$ phải đặt một điện tích âm $Q$ sao cho $\vec{F}' = -\vec{F}$. Suy ra

$$Q = -\frac{q}{4} - \frac{q}{2}\sum_{i=1}^{\frac{N-2}{2}}\frac{1}{\sin\dfrac{\pi i}{N}}.$$

- *Trường hợp $N = 4$* thì $Q = -\dfrac{q}{4} - \dfrac{q}{2\sin\dfrac{\pi}{4}} = -\dfrac{q(1 + 2\sqrt{2})}{4}$. $\square$

*Nhận xét.* Tuyên dương các bạn có lời giải tốt từ Hà Nam, Thái Nguyên, Nghệ An, Hưng Yên. *(NGUYỄN VĂN THUẬN)*
