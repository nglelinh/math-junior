---
layout: thtt_article
title: "Giải bài kì trước (Các bài của số 318)"
slug: "13-giai-bai-ky-truoc-318"
section: "Giải bài kì trước"
author: "Tòa soạn THTT"
issue: 322
month: "04"
year: 2004
magazine_pages: "16–24"
pages: "16–24"
lang: vi
permalink: /thtt/322/13-giai-bai-ky-truoc-318/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/322/photos/banner-giai-bai-ky-truoc.webp' | relative_url }}" alt="Chuyên mục Giải bài kì trước">
</figure>

### Bài T1/318. (Lớp 6)

*Tổng các chữ số của một số chính phương có thể bằng một trong các số sau không: a) 2003; b) 2004; c) 2007?*

**Lời giải.** Một số nguyên dương $a$ khi chia cho $3$ có các dạng sau:
- $a = 3t$ thì $a^2 = 9k$ với $k$ nguyên dương $(1)$;
- $a = 3t + 1$ hoặc $a = 3t + 2$ thì $a^2 = 3k + 1$ với $k$ nguyên không âm $(2)$.

a) Giả sử số $N = a^2$ có tổng chữ số là $2003 = 3k + 2$, không có dạng $(1), (2)$ nên $N$ không là số chính phương.

b) Giả sử số $N = a^2$ có tổng chữ số là $2004 = 3k$ nên $a^2$ chia hết cho $3$ nhưng $a^2$ không chia hết cho $9$, nên cũng không có dạng $(1)$, suy ra $N$ không là số chính phương.

c) Giả sử số $N = a^2$ có tổng các chữ số là $2007 = 9k$, có dạng $(1)$. Ta cần tìm ít nhất một số chính phương thỏa mãn đề bài. Từ nhận xét $99^2 = 9801$, $999^2 = 998001$, ta có thể chọn số
$$N = a^2 = \underbrace{9\dots 9}_{223\text{ chữ số}}^2 = \underbrace{9\dots 9}_{222\text{ chữ số}}\,8\,\underbrace{0\dots 0}_{222\text{ chữ số}}\,1$$
có tổng các chữ số bằng $9 \cdot 222 + 8 + 1 = 2007$.

*Nhận xét.* Khi trả lời câu (c) nhiều bạn chỉ nói là có thể có mà không tìm ra số cụ thể. Hai bạn ở lớp 6 có lời giải đầy đủ là Tăng Văn Bình (6B, THCS Lý Nhật Quang, Đô Lương, Nghệ An) và Tăng Bửu Vinh (6/1, THCS Chu Văn An, Q. 11, Tp. HCM). — *VIỆT HẢI*

### Bài T2/318. (Lớp 7)

*Cho tam giác $ABC$ có $AB = AC$, $\widehat{BAC} = 90^\circ$ và $M$ là trung điểm của $BC$. Trên tia $BC$ lấy điểm $D$ với $D$ khác $B, M$. Kẻ $BK$ vuông góc với $AD$ tại $K$. Chứng minh rằng $KM$ là phân giác trong hoặc phân giác ngoài của $\triangle BKD$ tại đỉnh $K$.*

**Lời giải.** Khi $D$ trùng với $C$ thì $K$ trùng với $A$ và dễ thấy $MA \perp MB$ nên kết luận đúng. Từ $M$ hạ $MH \perp KB$ tại $H$ và $MI \perp KD$ tại $I$. Ta có $MH \perp MI$ vì $MH \parallel KD$ và $MI \perp KD$. Từ đó $\widehat{AMI} = 90^\circ - \widehat{AMH} = \widehat{BMH}$ khi $M$ nằm trong $BD$ (hình 1, các bạn tự vẽ trường hợp điểm $D$ nằm trong $MC$) và $\widehat{AMI} = 90^\circ - \widehat{BMI} = \widehat{BMH}$ khi $M$ nằm ngoài $BD$ (hình 2).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/322/figures/t2-318-h1.svg' | relative_url }}" alt="Bài T2/318 Hình 1: Điểm M nằm trong đoạn BD">
  <figcaption>Bài T2/318 — Hình 1</figcaption>
</figure>

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/322/figures/t2-318-h2.svg' | relative_url }}" alt="Bài T2/318 Hình 2: Điểm M nằm ngoài đoạn BD">
  <figcaption>Bài T2/318 — Hình 2</figcaption>
</figure>

Hai tam giác vuông $AMI$ và $BMH$ có $\widehat{AMI} = \widehat{BMH}$ và $AM = BM$ nên $\triangle AMI = \triangle BMH$, suy ra $MI = MH$. Như vậy $M$ cách đều hai đường thẳng $KB$ và $KD$, do đó $KM$ là phân giác trong của $\triangle BKD$ khi $M$ nằm trong $BD$ hoặc $KM$ là phân giác ngoài của $\triangle BKD$ khi $M$ nằm ngoài $BD$.

*Nhận xét.* Nhiều bạn dùng đến kiến thức tứ giác nội tiếp hoặc tam giác đồng dạng; tuy lời giải đúng nhưng những kiến thức này vượt ra ngoài chương trình lớp 7. *(Các bạn có lời giải tốt đến từ Hà Tây, Hải Phòng, Thanh Hóa, Nghệ An, Bình Định, Quảng Ngãi, Đăk Lăk.)* — *NGUYỄN XUÂN BÌNH*

### Bài T3/318

*Chứng minh rằng nếu số $2n$ là tổng của hai số chính phương (lớn hơn 1) phân biệt thì $n^2 + 2n$ viết được thành tổng của bốn số chính phương (lớn hơn 1) phân biệt.*

**Lời giải.** Giả sử $2n = a^2 + b^2$ với $a, b$ là các số tự nhiên thỏa mãn $a > b > 1$. Ta có:
$$4n^2 = (a^2 + b^2)^2 = (a^2 - b^2)^2 + 4a^2 b^2 \implies n^2 = \left(\frac{a^2 - b^2}{2}\right)^2 + (ab)^2.$$
Ta được:
$$n^2 + 2n = \left(\frac{a^2 - b^2}{2}\right)^2 + (ab)^2 + a^2 + b^2 \qquad (1)$$

Vì $a > b > 1$ nên $(ab)^2, a^2, b^2$ là các số chính phương phân biệt và cùng lớn hơn $1$. Ta phải chứng minh $\left(\dfrac{a^2 - b^2}{2}\right)^2$ là số chính phương lớn hơn $1$ và khác với cả ba số trên.

Thật vậy, vì $2n = a^2 + b^2$ là một số chẵn nên hai số $a, b$ có cùng tính chẵn lẻ. Do đó $\dfrac{a^2 - b^2}{2}$ là một số nguyên dương.
- Nếu $\dfrac{a^2 - b^2}{2} = 1 \implies a^2 = b^2 + 2 < b^2 + 2b + 1 \implies b^2 < a^2 < (b + 1)^2$: vô lí.
- Nếu $\dfrac{a^2 - b^2}{2} = a \implies b^2 = a^2 - 2a$. Vì $a > 2$ nên $a^2 - 4a + 4 < a^2 - 2a \implies (a - 2)^2 < b^2 < (a - 1)^2$: vô lí.
- Nếu $\dfrac{a^2 - b^2}{2} = b \implies a^2 = b^2 + 2b \implies b^2 < a^2 < (b + 1)^2$: vô lí.
- Nếu $\dfrac{a^2 - b^2}{2} = ab \implies (a - b)^2 = 2b^2 \implies a - b = b\sqrt{2}$. Điều này không thể xảy ra vì $a - b$ là một số tự nhiên còn $b\sqrt{2}$ là số vô tỉ.

Vậy từ $(1)$, ta được $n^2 + 2n$ là tổng của bốn số chính phương phân biệt và cùng lớn hơn $1$.

*Nhận xét.* Rất nhiều bạn không chứng minh hoặc chứng minh thiếu chặt chẽ các số hạng trong vế phải của $(1)$ là phân biệt và cùng lớn hơn $1$. *(Nhiều bạn có bài giải tốt đến từ Hà Nội, Đà Nẵng, Nghệ An, Thanh Hóa, Nam Định, Vĩnh Phúc, Hải Dương, Phú Thọ, An Giang, Đăk Lăk.)* — *NGUYỄN ANH DŨNG*

### Bài T4/318

*Giải hệ phương trình:*
$$\begin{cases} x^2(y + z)^2 = (3x^2 + x + 1)y^2 z^2 & (1) \\ y^2(z + x)^2 = (4y^2 + y + 1)z^2 x^2 & (2) \\ z^2(x + y)^2 = (5z^2 + z + 1)x^2 y^2 & (3) \end{cases}$$

**Lời giải.**
- **Trường hợp $xyz = 0 \iff x = 0$, hoặc $y = 0$, hoặc $z = 0$.**
  - Nếu $x = 0$ thì từ $(1)$ suy ra $y = 0$ hoặc $z = 0$. Khi đó hệ có nghiệm $(x, y, z)$ là $(0, 0, z)$ và $(0, y, 0)$.
  - Tương tự nếu $y = 0$ hoặc $z = 0$, ta tìm thêm được nghiệm $(x, y, z)$ của hệ là $(x, 0, 0)$.
- **Trường hợp $xyz \ne 0$.** Khi đó đặt $\dfrac{1}{x} = a$, $\dfrac{1}{y} = b$, $\dfrac{1}{z} = c$, ta có:
  $$(I) \iff \begin{cases} (b + c)^2 = 3 + a + c^2 & (1') \\ (c + a)^2 = 4 + b + b^2 & (2') \\ (a + b)^2 = 5 + c + c^2 & (3') \end{cases}$$
  *(Lưu ý: vế phải của $(1')$ là $3 + a + a^2$, $(2')$ là $4 + b + b^2$, $(3')$ là $5 + c + c^2$.)*
  Cộng theo từng vế các phương trình $(1'), (2'), (3')$ rồi rút gọn ta được:
  $$(a + b + c)^2 - (a + b + c) - 12 = 0 \iff \left[\begin{array}{l} a + b + c = 4 \\ a + b + c = -3 \end{array}\right.$$
  - Với $a + b + c = 4$ thay lần lượt vào $(1'), (2'), (3')$ ta tính được $x = \dfrac{9}{13}$, $y = \dfrac{3}{4}$, $z = \dfrac{9}{11}$.
  - Với $a + b + c = -3$, làm tương tự như trên ta được $x = -\dfrac{5}{6}$, $y = -1$, $z = -\dfrac{5}{4}$.

Tóm lại, hệ đã cho có các nghiệm sau với $x, y, z$ tùy ý: $(0, 0, z)$, $(0, y, 0)$, $(x, 0, 0)$, $\left(\dfrac{9}{13}, \dfrac{3}{4}, \dfrac{9}{11}\right)$, $\left(-\dfrac{5}{6}, -1, -\dfrac{5}{4}\right)$.

*Nhận xét.* 1) Một nửa số bạn tham gia giải đúng bài này; nhiều bạn chỉ xét $x = y = z = 0$ mà quên các trường hợp $x = y = 0, z \ne 0; \dots$ nên thiếu nghiệm. 2) Có 3 bạn tổng quát thay $3, 4, 5$ bởi $m, n, p \in \mathbb{R}$, điều kiện chính xác để trường hợp $xyz \ne 0$ có nghiệm là $m + n + p \ge -\dfrac{1}{4}$. *(Các bạn có lời giải tốt đến từ Vĩnh Phúc, Phú Thọ, Bắc Ninh, Hải Dương, Thanh Hóa, Nghệ An, Quảng Ngãi, Tp. Hồ Chí Minh, Đồng Nai.)* — *TRẦN HỮU NAM*

### Bài T5/318

*Chứng minh bất đẳng thức*
$$(1 + a^{n+1})(1 + b^{n+1})(1 + c^{n+1}) \ge (1 + ab^n)(1 + bc^n)(1 + ca^n)$$
*trong đó $a, b, c$ là các số dương và $n$ là số nguyên dương ($n \le 4$).*

**Lời giải.** Khai triển hai vế ta được BĐT tương đương:
$$a^{n+1} + b^{n+1} + c^{n+1} + (ab)^{n+1} + (bc)^{n+1} + (ca)^{n+1} \ge ab^n + bc^n + ca^n + a^{n+1}b^n c + ab^{n+1}c^n + a^n bc^{n+1} \qquad (1)$$
Trước hết, chứng minh rằng với mọi $x, y, z$ dương ta có:
$$x^{n+1} + y^{n+1} + z^{n+1} \ge xy^n + yz^n + zx^n \qquad (2)$$
Thật vậy, có thể giả thiết $x \ge y$ và $x \ge z$. Khi đó $(2)$ tương đương với:
$$(x - z)(x^n - y^n) + (y - z)(y^n - z^n) \ge 0 \qquad (3)$$
và $(3)$ là đúng do giả thiết $x \ge y$, $x \ge z$. Vậy $(2)$ được chứng minh.

Áp dụng $(2)$ cho $x = a, y = b, z = c$ và cho $x = ab, y = bc, z = ca$, ta được:
$$a^{n+1} + b^{n+1} + c^{n+1} \ge ab^n + bc^n + ca^n \qquad (4)$$
$$(ab)^{n+1} + (bc)^{n+1} + (ca)^{n+1} \ge a^{n+1}b^n c + ab^{n+1}c^n + a^n bc^{n+1} \qquad (5)$$
Cộng theo từng vế của $(4)$ và $(5)$ ta thu được $(1)$.

*Nhận xét.* Lời giải trên đúng với $n$ là số nguyên dương tùy ý. Hầu hết các bạn đã chứng minh $(2)$ bằng cách dùng BĐT Cô-si cho $n + 1$ số. *(Nhiều bạn có lời giải tốt đến từ Thanh Hóa, Nghệ An, Hà Tây, Vĩnh Phúc, Nam Định, Quảng Ngãi, Tp. HCM.)* — *PHAN DOÃN THOẠI*

### Bài T6/318

*Cho hình thang $ABCD$ với $AB \parallel CD$ và $AB \perp BD$. Hai đường chéo $AC$ và $BD$ cắt nhau tại $G$. Trên đường thẳng $CE$ vuông góc với $AC$ lấy điểm $E$ sao cho $CE = AG$ và đoạn thẳng $GE$ không cắt đường thẳng $CD$. Trên tia $DC$ lấy điểm $F$ sao cho $DF = GB$. Chứng minh rằng $GF$ vuông góc với $EF$.*

**Lời giải.**

**Trường hợp 1.** $F$ thuộc đoạn $DC$. Nếu $F \equiv C$ thì hiển nhiên $GF \perp EF$. Xét $F$ nằm trong $DC$ (h. 1). Do $AB \parallel CD$ nên theo định lí Ta-let ta có $\dfrac{AG}{CG} = \dfrac{BG}{DG}$. Mà $AG = CE$, $BG = DF$ nên $\dfrac{CE}{CG} = \dfrac{DF}{DG}$. Cùng với $\widehat{FDG} = \widehat{ECG}$ suy ra $\triangle FDG \backsim \triangle ECG$. Từ đó $\widehat{DFG} = \widehat{CEG}$. Suy ra $\widehat{CEG} + \widehat{CFG} = 180^\circ$, nghĩa là tứ giác $GFCE$ nội tiếp. Vậy $\widehat{EFG} = \widehat{ECG} = 90^\circ$ hay $GF \perp EF$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/322/figures/t6-318-h1.svg' | relative_url }}" alt="Bài T6/318 Hình 1: Điểm F nằm trong đoạn DC">
  <figcaption>Bài T6/318 — Hình 1</figcaption>
</figure>

**Trường hợp 2.** $F$ không thuộc đoạn $DC$ (hình 2). Tương tự như trên ta cũng có $\triangle FDG \backsim \triangle ECG$. Suy ra $\widehat{DFG} = \widehat{CEG}$ nên tứ giác $CFEG$ nội tiếp. Do đó $\widehat{GCE} = \widehat{GFE} = 90^\circ$ hay $GF \perp EF$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/322/figures/t6-318-h2.svg' | relative_url }}" alt="Bài T6/318 Hình 2: Điểm F nằm ngoài đoạn DC trên tia DC">
  <figcaption>Bài T6/318 — Hình 2</figcaption>
</figure>

*Nhận xét.* Hầu hết các bạn chỉ xét một trường hợp; có bạn xét thêm trường hợp $F$ ở ngoài đoạn $DC$ về phía $D$ là không cần thiết vì bài cho tia $DC$. *(Các bạn có lời giải tốt đến từ Phú Thọ, Hưng Yên, Hà Nam, Nam Định, Thanh Hóa.)* — *VŨ KIM THỦY*

### Bài T7/318

*Hai đường tròn tâm $O$ bán kính $R$ và tâm $O'$ bán kính $R'$ ($R > R'$) tiếp xúc với nhau tại điểm $A$. Tia $Ax$ của góc vuông $xAy$ cắt đường tròn tâm $O$ lần nữa tại $B$ và tia $Ay$ cắt đường tròn tâm $O'$ lần nữa tại $C$. Gọi $H$ là hình chiếu của $A$ trên $BC$. Chứng minh rằng khi góc vuông $xAy$ quay quanh điểm $A$ thì điểm $H$ chạy trên một đường tròn.*

**Lời giải.** Gọi $K$ là giao điểm của $BC$ với $OO'$. Xét hai trường hợp:

1. **Hai đường tròn $(O)$ và $(O')$ tiếp xúc ngoài với nhau tại $A$.** Do $R > R'$ nên $K$ thuộc tia đối của tia $O'O$. Từ giả thiết bài ra ta có $\widehat{CBA} + \widehat{BCA} = 90^\circ$ và $\widehat{BAO} + \widehat{CAO'} = 90^\circ$, suy ra
   $$\widehat{OBC} + \widehat{BCO'} = (\widehat{OBA} + \widehat{CBA}) + (\widehat{BCA} + \widehat{ACO'}) = (\widehat{OAB} + \widehat{CAO'}) + (\widehat{CBA} + \widehat{BCA}) = 180^\circ$$
   $$\implies OB \parallel O'C \implies \frac{KO'}{KO} = \frac{CO'}{BO} \implies \frac{KO'}{KO' + (R + R')} = \frac{R'}{R} \implies KO' = \frac{R'(R + R')}{R - R'}.$$
   Do đó $AK = KO' + R' = \dfrac{2RR'}{R - R'} \implies A, K$ cố định (vì $A$ cố định) mà $\widehat{AHK} = 90^\circ$ nên điểm $H$ chạy trên đường tròn đường kính $AK$. Lưu ý rằng góc vuông $\widehat{BAC}$ chỉ quay đến vị trí $\widehat{B_1AC_1}$ và $\widehat{B_2AC_2}$, lúc đó $B_1C_1$ và $B_2C_2$ là tiếp tuyến chung ngoài của hai đường tròn $(O)$ và $(O')$ (vị trí giới hạn của $BC$). Hai tiếp tuyến này cắt đường tròn đường kính $AK$ tại $D$ và $E$ nên $H$ chỉ thuộc cung $\widehat{DAE}$, một phần đường tròn đường kính $AK$ (hình 1).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/322/figures/t7-318-h1.svg' | relative_url }}" alt="Bài T7/318 Hình 1: Hai đường tròn (O) và (O') tiếp xúc ngoài tại A">
  <figcaption>Bài T7/318 — Hình 1</figcaption>
</figure>

2. **Hai đường tròn $(O)$ và $(O')$ tiếp xúc trong với nhau tại $A$.** Khi đó $K$ nằm trong đoạn $OO'$ (hình 2). Chứng minh tương tự cũng có $BO \parallel CO'$, suy ra:
   $$\frac{KO'}{KO} = \frac{CO'}{BO} \implies \frac{KO'}{(R - R') - KO'} = \frac{R'}{R} \implies KO' = \frac{(R - R') \cdot R'}{R + R'} \implies AK = \frac{2RR'}{R + R'}$$
   mà $A$ cố định, suy ra $K$ cố định. Mặt khác $\widehat{AHK} = 90^\circ$ nên $H$ chạy trên đường tròn đường kính $AK$ cố định.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/322/figures/t7-318-h2.svg' | relative_url }}" alt="Bài T7/318 Hình 2: Hai đường tròn (O) và (O') tiếp xúc trong tại A">
  <figcaption>Bài T7/318 — Hình 2</figcaption>
</figure>

*Tóm lại:* Khi góc vuông $\widehat{xAy}$ quay quanh $A$ thì điểm $H$ luôn chạy trên đường tròn đường kính $AK$ cố định (đpcm).

*Nhận xét.* Một số bạn chỉ xét trường hợp tiếp xúc ngoài mà quên xét tiếp xúc trong hoặc quên bước giới hạn trong TH 1. *(Các bạn có lời giải tốt đến từ Vĩnh Phúc, Nam Định, Nghệ An, Hà Tĩnh, Quảng Ngãi, Khánh Hòa.)* — *HỒ QUANG VINH*

### Bài T8/318

*Tìm tất cả các số nguyên dương $k$ sao cho phương trình $x^3 + y^3 + z^3 = kx^2 y^2 z^2$ có nghiệm nguyên dương và giải các phương trình đó.*

**Lời giải** *(Dựa trên lời giải của bạn Trịnh Thành Kiên, 10T, THPT Lam Sơn, Thanh Hóa).*

Không giảm tính tổng quát giả sử $x \ge y \ge z$. Khi đó:
$$3x^3 \ge x^3 + y^3 + z^3 = kx^2 y^2 z^2 \implies 3x \ge ky^2 z^2 \qquad (1)$$
Mặt khác $kx^2 y^2 z^2 \mathrel{\vdots} x^2 \implies (x^3 + y^3 + z^3) \mathrel{\vdots} x^2 \implies (y^3 + z^3) \mathrel{\vdots} x^2 \implies y^3 + z^3 \ge x^2$ $(2)$.

Suy ra $9y^3 + 9z^3 \ge 9x^2 \ge k^2 y^4 z^4$ (do $(1)$). Vậy $18y^3 \ge k^2 y^4 z^4 \implies 18 \ge k^2 y z^4 \ge z^5 \implies z = 1$. Thay vào ta được:
$$x^3 + y^3 + 1 = kx^2 y^2 \qquad (3)$$

- Nếu $x = y \implies 2x^3 + 1 = kx^4 \implies 1 \mathrel{\vdots} x \implies x = 1 \implies k = 3$. Vậy ta được $(x, y, z, k) = (1, 1, 1, 3)$.
- Nếu $x > y \implies x \ge y + 1 \implies x^3 > y^3 + 1$. Vậy $2x^3 > x^3 + y^3 + 1 = kx^2 y^2 \implies 2x > ky^2 \implies 4x^2 > k^2 y^4$. Do $(2)$ $y^3 + 1 \ge x^2 \implies 4y^3 + 4 \ge 4x^2 > k^2 y^4 \ge y^4 \implies 4 > y^3(y - 4) \implies y \le 4$.

Thử với $y = 1, 2, 3, 4$, chú ý rằng $(y^3 + 1) \mathrel{\vdots} x^2$ và $x > y$ ta thu được $(x, y, z) = (3, 2, 1)$.

**Đáp số:**
- $k = 3$: PT có nghiệm $(1, 1, 1)$;
- $k = 1$: PT có nghiệm $(1, 2, 3)$ và các hoán vị của nó.

*Nhận xét.* Bài toán trên có thể phát biểu dưới dạng tìm tất cả các nghiệm nguyên dương $(x, y, z, t)$ của phương trình $x^3 + y^3 + z^3 = tx^2 y^2 z^2$. *(Nhiều bạn có lời giải tốt đến từ Nghệ An, Phú Thọ, Vĩnh Phúc, Hải Phòng, Hải Dương, Đà Nẵng, Tp. Hồ Chí Minh, Quảng Trị, Bình Định.)* — *ĐẶNG HÙNG THẮNG*

### Bài T9/318

*Chứng minh rằng dãy số sau có giới hạn khi $n$ tăng lên vô hạn và tìm giới hạn đó:*
$$s_n = \sum_{k=1}^n k\sin\frac{k}{n^3} \qquad (n = 1, 2, 3, \dots)$$

**Lời giải** *(Trần Anh Dũng, 12 Toán, THPT chuyên Thăng Long, Lâm Đồng và nhiều bạn khác).*

Nhận xét rằng $s_n > 0$ và $s_{n+1} < s_n$ với mọi $n \in \mathbb{N}^*$. Vậy $\{s_n\}$ là một dãy giảm và bị chặn dưới nên nó có giới hạn.

Để tính giới hạn của dãy, ta sử dụng BĐT sau:
$$x - \frac{x^3}{6} < \sin x < x \qquad (\forall x > 0).$$
Thật vậy, xét hàm số $f(x) = \sin x - x + \dfrac{x^3}{6}$ ($x \ge 0$). Ta có $f'(x) = \cos x - 1 + \dfrac{x^2}{2}$, $f''(x) = x - \sin x \ge 0$ ($\forall x \ge 0$). Vậy nên $f'(x)$ là hàm số đồng biến trong $[0; \infty)$ và $f'(x) \ge f'(0) = 0$ kéo theo $f(x)$ đồng biến trong $[0; \infty)$ và $f(x) \ge f(0) = 0$ với mọi $x > 0$.

Với $x = \dfrac{k}{n^3}$ ta thu được:
$$\frac{k^2}{n^3} - \frac{k^4}{n^9 \cdot 3!} < k\sin\frac{k}{n^3} < \frac{k^2}{n^3},\qquad k = 1, 2, \dots, n.$$
Suy ra:
$$\sum_{k=1}^n \frac{k^2}{n^3} - \sum_{k=1}^n \frac{k^4}{n^9 \cdot 3!} < \sum_{k=1}^n k\sin\frac{k}{n^3} < \sum_{k=1}^n \frac{k^2}{n^3}$$
hay:
$$\frac{1}{n^3}\sum_{k=1}^n k^2 - \frac{1}{n^9 \cdot 3!}\sum_{k=1}^n k^4 < s_n < \frac{1}{n^3}\sum_{k=1}^n k^2 \qquad (2)$$
Sử dụng các đồng nhất thức $\displaystyle\sum_{k=1}^n k^2 = \frac{n(n+1)(2n+1)}{6}$ và $\displaystyle\sum_{k=1}^n k^4 = \frac{n(n+1)(2n+1)(3n^2+3n-1)}{30}$, ta có thể viết $(2)$ dưới dạng:
$$\frac{(n+1)(2n+1)}{6n^2} - \frac{(n+1)(2n+1)(3n^2+3n-1)}{30n^8 \cdot 3!} < s_n < \frac{(n+1)(2n+1)}{6n^2}.$$
Vì
$$\lim_{n\to\infty}\left[\frac{(n+1)(2n+1)}{6n^2} - \frac{(n+1)(2n+1)(3n^2+3n-1)}{30n^8 \cdot 3!}\right] = \lim_{n\to\infty}\frac{(n+1)(2n+1)}{6n^2} = \frac{1}{3}$$
nên suy ra $\displaystyle\lim_{n\to\infty} s_n = \frac{1}{3}$.

*Nhận xét.* Có một số bạn còn dùng cả phương pháp tích phân để ước lượng chuỗi. *(Đông đảo các bạn có lời giải tốt đến từ Bắc Giang, Bình Định, Hải Dương, Tp. HCM, Lâm Đồng, Nam Định, Hải Phòng, Bến Tre, Lào Cai, Quảng Trị, Cần Thơ, Vĩnh Phúc, Phú Thọ, Đà Nẵng, Yên Bái.)* — *NGUYỄN VĂN MẬU*

### Bài T10/318

*Tìm tất cả các hàm $f: \mathbb{R} \to \mathbb{R}$ thỏa mãn điều kiện:*
$$f(x) = \max_{y \in \mathbb{R}}\{xy^{2003} + yx^{2003} - f(y)\} \quad \text{với mọi } x \in \mathbb{R}.$$

**Lời giải.** Giả sử hàm số $f(x)$ thỏa mãn điều kiện trên. Xét $y = x$ ta có $f(x) \ge 2x^{2004} - f(x)$. Suy ra:
$$f(x) \ge x^{2004} \quad (\forall x \in \mathbb{R}) \qquad (1)$$
Do đó với mọi $x, y \in \mathbb{R}$ có:
$$x \cdot y^{2003} + y \cdot x^{2003} - f(y) \le x \cdot y^{2003} + y \cdot x^{2003} - y^{2004} \le x^{2004}$$
vì $x^{2004} + y^{2004} - x \cdot y^{2003} - y \cdot x^{2003} = (x^{2003} - y^{2003})(x - y) \ge 0$ $(2)$.

Bởi vậy:
$$f(x) \le x^{2004} \quad (\forall x \in \mathbb{R}) \qquad (3)$$
Từ $(1)$ và $(3)$ ta suy ra $f(x) = x^{2004}$ ($\forall x \in \mathbb{R}$).

Thử lại: lại dùng bất đẳng thức $(2)$ ta thấy hàm số trên thỏa mãn điều kiện bài toán.

*Nhận xét.* Bài toán này gần như là một hệ quả trực tiếp của bất đẳng thức $(2)$. Tòa soạn nhận được lời giải của hơn 80 bạn. *(Nhiều bạn lớp 10 có bài giải tốt đến từ Bắc Ninh, Vĩnh Phúc, Hà Nội, Hải Dương, Thanh Hóa, Đà Nẵng, Tp. Hồ Chí Minh, Đồng Tháp.)* — *NGUYỄN MINH ĐỨC*

### Bài T11/318

*Cho tứ giác $ABCD$ nội tiếp trong một đường tròn sao cho đường tròn đường kính $CD$ cắt các đường thẳng $AC, AD, BC, BD$ lần lượt tại $A_1, A_2, B_1, B_2$ và đường tròn đường kính $AB$ cắt các đường thẳng $CA, CB, DA, DB$ lần lượt tại $C_1, C_2, D_1, D_2$. Chứng minh rằng tồn tại một đường tròn tiếp xúc với bốn đường thẳng $A_1A_2, B_1B_2, C_1C_2$ và $D_1D_2$.*

**Lời giải** *(của bạn Nguyễn Lệnh Quân, khối PTCT–Tin, ĐHSP Hà Nội).*

Bài toán vẫn đúng khi đường tròn đường kính $CD$ cắt các đường thẳng $AC, AD, BC, BD$ và đường tròn đường kính $AB$ cắt các đường thẳng $CA, CB, DA, DB$ nên đề bài đã sửa lại như trên.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/322/figures/t11-318-tu-giac-noi-tiep.svg' | relative_url }}" alt="Bài T11/318: Tứ giác ABCD nội tiếp và các giao điểm A1, A2, B1, B2, C1, C2, D1, D2">
  <figcaption>Hình vẽ Bài T11/318</figcaption>
</figure>

Trong bài giải này, cụm từ "bốn điểm đồng viên" nghĩa là "bốn điểm nằm trên đường tròn". Kí hiệu $d(X, \Delta)$ chỉ khoảng cách từ điểm $X$ tới đường thẳng $\Delta$.

Theo giả thiết, ta có các bộ bốn điểm đồng viên sau: $(A_2, B_1, C, D)$; $(A, B, C, D)$; $(A, B, C_2, D_1)$. Do đó có hệ thức giữa các góc định hướng:
$$(D_1A_2, B_1A_2) \equiv (DA_2, B_1A_2) \equiv (DC, B_1C) \equiv (DC, BC) \equiv (DA, BA) \equiv (D_1A, BA) \equiv (D_1C_2, BC_2) \equiv (D_1C_2, B_1C_2) \pmod{\pi}$$
$\implies (A_2, B_1, C_2, D_1)$ đồng viên $\implies$ Các đường trung trực của các đoạn $A_2B_1, B_1C_2, C_2D_1, D_1A_2$ đồng quy. Ta gọi điểm đồng quy này là $K$ $(1)$.

Nhờ hai bộ bốn điểm đồng viên $(A_2, B_1, C, D)$ và $(A, B, C, D)$ ta có:
$$(A_2A_1, A_2B_1) \equiv (A_2A_1, A_2D) + (A_2D, A_2B_1) \equiv (CA_1, CD) + (CD, CB_1) \equiv (CA_1, CB_1) \equiv (CA, CB) \equiv (DA, DB)$$
$$\equiv (DA_2, DB_2) \equiv (DA_2, DC) + (DC, DB_2) \equiv (B_1A_2, B_1C) + (B_1C, B_1B_2) \equiv (B_1A_2, B_1B_2) \pmod{\pi}$$
$\implies$ các đường thẳng $A_1A_2, B_1B_2$ đối xứng với nhau qua đường trung trực của đoạn $A_2B_1$ $(2)$.

Từ $(1), (2)$ suy ra $d(K, A_1A_2) = d(K, B_1B_2)$. Tương tự như vậy, ta có $d(K, B_1B_2) = d(K, C_1C_2)$; $d(K, C_1C_2) = d(K, D_1D_2)$; $d(K, D_1D_2) = d(K, A_1A_2)$.

Tóm lại: $K$ cách đều các đường thẳng $A_1A_2, B_1B_2, C_1C_2, D_1D_2$. Từ đó suy ra đpcm.

*Nhận xét.* 1) Bài này chỉ có 22 bạn tham gia giải; ngoài bạn Quân, có ba bạn biết sử dụng góc định hướng: Vũ Văn Quang (Vĩnh Phúc), Đỗ Quốc Khánh và Trương Minh Tiến (Đà Nẵng). 2) Ngoài lời giải trên ta còn có thể giải bằng phép nghịch đảo với chú ý rằng các đường tròn Ơ-le của các tam giác $BCD, CDA, DAB, ABC$ và đường thẳng Sim-sơn của các điểm $A, B, C, D$ đối với các tam giác $BCD, CDA, DAB, ABC$ cùng đi qua một điểm. — *NGUYỄN MINH HÀ*

### Bài T12/318

*Trong không gian xét 4 tia $Pa, Pb, Pc, Pd$, trong đó không có 3 tia nào đồng phẳng sao cho $\widehat{aPb} = \widehat{cPd}$, $\widehat{bPc} = \widehat{dPa}$, $\widehat{cPa} = \widehat{bPd}$.*
*1) Chứng minh sự tồn tại bốn tia như thế.*
*2) Gọi $\alpha, \beta, \gamma, \delta$ theo thứ tự là các góc tạo bởi các tia $Pa, Pb, Pc, Pd$ với một tia thứ năm $Pt$ nào đó cho trước. Tìm tập hợp những tia $Px$ sao cho:*
$$\cos\widehat{aPx} + \cos\widehat{bPx} + \cos\widehat{cPx} + \cos\widehat{dPx} = \cos\alpha + \cos\beta + \cos\gamma + \cos\delta \qquad (*)$$

**Lời giải.** Nếu bốn tia đồng phẳng thì chúng được tạo thành từ hai đường thẳng cắt nhau ở điểm $P$.

1. Lấy trên bốn tia $Pa, Pb, Pc, Pd$ đã cho theo thứ tự bốn véctơ đơn vị: $\overrightarrow{PA} = \vec{a}$, $\overrightarrow{PB} = \vec{b}$, $\overrightarrow{PC} = \vec{c}$, $\overrightarrow{PD} = \vec{d}$; $|\vec{a}| = |\vec{b}| = |\vec{c}| = |\vec{d}| = 1$ (Hình 1).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/322/figures/t12-318-h1-tu-dien.svg' | relative_url }}" alt="Bài T12/318 Hình 1: Tứ diện gần đều ABCD">
  <figcaption>Bài T12/318 — Hình 1</figcaption>
</figure>

Vì $\widehat{APB} = \widehat{CPD}$ suy ra $\triangle APB = \triangle CPD$, nên $AB = CD$. Chứng minh tương tự: $BC = DA$ và $CA = BD$. Bởi vậy, có hai trường hợp xảy ra:
- (i) Nếu bốn điểm $A, B, C, D$ không đồng phẳng thì $ABCD$ là một *tứ diện gần đều* (vì các cạnh đối diện bằng nhau). Và do đó:
  $$\vec{a} + \vec{b} + \vec{c} + \vec{d} = \vec{0} \qquad (1)$$
  (Trọng tâm $G$ của tứ diện trùng với tâm mặt cầu ngoại tiếp nó).
- (ii) Nếu bốn điểm $A, B, C, D$ đồng phẳng thì tứ điểm phẳng $\{A, B, C, D\}$ là các đỉnh của một hình chữ nhật (vì $A, B, C, D$ là các đỉnh của một tứ giác có các cạnh đối diện bằng nhau và hai đường chéo cũng bằng nhau). Do đó, $PA, PB, PC$ và $PD$ là các cạnh bên bằng nhau của một hình chóp tứ giác có đáy là một hình chữ nhật và chân đường cao $PH$ trùng với tâm $H$ của đáy (hình 2). Trong trường hợp này ta có:
  $$\vec{a} + \vec{c} = \vec{b} + \vec{d}\ (= 2\vec{h},\ \overrightarrow{PH} = \vec{h}) \qquad (2)$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/322/figures/t12-318-h2-hinh-chop.svg' | relative_url }}" alt="Bài T12/318 Hình 2: Hình chóp tứ giác PABCD đáy hình chữ nhật">
  <figcaption>Bài T12/318 — Hình 2</figcaption>
</figure>

Như vậy, sự tồn tại của bốn tia có gốc $P$ chung thỏa mãn điều kiện đặt ra đã được khẳng định. Tuy nhiên, vì gốc $P$ chung là cho trước, nên ta dễ dàng dựng được bốn tia thỏa mãn điều kiện đặt ra bằng *phương pháp ngược*. Trước hết, dựng một tứ diện gần đều $A_1B_1C_1D_1$ nào đó và gọi $O_1$ là trọng tâm (cũng là tâm mặt cầu ngoại tiếp nó), hoặc dựng một hình chóp $O'A'B'C'D'$ thỏa mãn điều kiện nêu ở (ii). Sau đó, phép tịnh tiến theo véctơ $\overrightarrow{O_1P}$ hoặc $\overrightarrow{O'P}$ sẽ cho ta các tia $Pa, Pb, Pc$ và $Pd$ cần tìm.

2. Trên tia thứ năm $Pt$ cho trước (không trùng với tia nào trong bốn tia $Pa, Pb, Pc, Pd$), lấy véctơ đơn vị $\overrightarrow{PE} = \vec{e}$ ($|\vec{e}| = 1$). Thế thì $\vec{a}\cdot\vec{e} = \cos\alpha$, $\vec{b}\cdot\vec{e} = \cos\beta$, $\vec{c}\cdot\vec{e} = \cos\gamma$ và $\vec{d}\cdot\vec{e} = \cos\delta$.

   Bây giờ trên tia bất kì $Px$, ta cũng lấy véctơ đơn vị $\overrightarrow{PX} = \vec{x}$ ($|\vec{x}| = 1$), ta có $\vec{a}\cdot\vec{x} = \cos\widehat{aPx}$, $\vec{b}\cdot\vec{x} = \cos\widehat{bPx}$, $\vec{c}\cdot\vec{x} = \cos\widehat{cPx}$ và $\vec{d}\cdot\vec{x} = \cos\widehat{dPx}$. Do đó, ta được:
   $$(\vec{a} + \vec{b} + \vec{c} + \vec{d}) \cdot \vec{x} = \cos\widehat{aPx} + \cos\widehat{bPx} + \cos\widehat{cPx} + \cos\widehat{dPx} \qquad (3)$$
   $$(\vec{a} + \vec{b} + \vec{c} + \vec{d}) \cdot \vec{e} = \cos\alpha + \cos\beta + \cos\gamma + \cos\delta \qquad (4)$$
   Đối chiếu với $(3)$ và $(4)$, ta viết lại điều kiện $(*)$ dưới dạng véctơ như sau:
   $$(\vec{a} + \vec{b} + \vec{c} + \vec{d}) \cdot \vec{x} = (\vec{a} + \vec{b} + \vec{c} + \vec{d}) \cdot \vec{e} \qquad (**)$$
   - a) Nếu $ABCD$ là một tứ diện gần đều thỏa mãn $(1)$: $\vec{a} + \vec{b} + \vec{c} + \vec{d} = \vec{0}$ thì $(\vec{a} + \vec{b} + \vec{c} + \vec{d})\cdot\vec{x} = \vec{0}\cdot\vec{x} = 0$ ($\forall \vec{x}$). Vậy trong trường hợp này, *tập hợp những tia $Px$ thỏa mãn $(*)$ là mọi tia gốc $P$*.
   - b) Nếu $ABCD$ là một hình chữ nhật và $PABCD$ là một hình chóp tứ giác thỏa mãn $(2)$: $\vec{a} + \vec{c} = \vec{b} + \vec{d} = 2\vec{h}$ (trong đó $\overrightarrow{PH} = \vec{h}$) thì $\vec{a} + \vec{b} + \vec{c} + \vec{d} = 4\vec{h} = 4\overrightarrow{PH}$. Thay vào $(**)$, ta được:
     $$\overrightarrow{PH} \cdot \overrightarrow{PX} = \overrightarrow{PH} \cdot \overrightarrow{PE} \qquad (5)$$
     Lại vì $|\overrightarrow{PX}| = |\overrightarrow{PE}| = 1$, nên $(5) \iff (\overrightarrow{PH}, \overrightarrow{PX}) = (\overrightarrow{PH}, \overrightarrow{PE}) \pmod{2\pi}$, hay là:
     $$\widehat{HPx} = \widehat{HPe} = \varphi \text{ (không đổi)} \qquad (***)$$
     Vậy, trong trường hợp này ta đi đến kết luận: *Tập hợp những tia $Px$ thỏa mãn $(*)$ cũng tức là thỏa mãn $(***)$, là tập hợp những tia đường sinh $Pm$ của mặt nón tròn xoay đỉnh $P$, trục $PH$ và nửa góc ở đỉnh $\varphi = \widehat{HPt}$ (là góc tạo bởi đường cao $PH$ của hình chóp tứ giác $PABCD$ và tia thứ năm $Pt$ đã cho).*

*Nhận xét.* Chỉ có 32 bạn tham gia giải bài này; đa số thiếu xét trường hợp đồng phẳng hoặc thiếu trình bày cách dựng. Các bạn có lời giải tốt hơn cả: Nguyễn Tuyết Mai (Bắc Giang), Lê Bá Long (Phú Thọ), Phan Anh Tuấn (Đà Nẵng), Châu Văn Linh (Bến Tre). — *NGUYỄN ĐĂNG PHÁT*

### Bài L1/318

*Cho một mạch cầu điện trở như sơ đồ bên. Cho biết $R_1 = 8\,\Omega$, $R_2 = 14\,\Omega$, $R_3 = 15,2\,\Omega$, $R_4 = 3\,\Omega$ và $R_5 = 10\,\Omega$. Hãy tìm $I_1, I_2, I_3, I_4$ và $I_5$ khi: a) $I = 3,4\,\text{A}$; b) $U_{AB} = 74\,\text{V}$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/322/figures/l1-318-mach-cau.svg' | relative_url }}" alt="Bài L1/318: Sơ đồ mạch cầu điện trở R1, R2, R3, R4, R5">
  <figcaption>Sơ đồ mạch cầu Bài L1/318</figcaption>
</figure>

**Lời giải.** Có nhiều cách giải khác nhau (áp dụng định luật Ôm, áp dụng định luật Kiếc-xốp, áp dụng phương pháp điện thế nút, áp dụng công thức chuyển mạch tam giác – sao...). Thuận tiện hơn là dùng công thức chuyển mạch tam giác – sao như hình vẽ. Ta có:
$$R_A = \frac{R_1 R_2}{R_1 + R_2 + R_5} = 3,5\ (\Omega);\qquad R_C = \frac{R_1 R_5}{R_1 + R_2 + R_5} = 2,5\ (\Omega);\qquad R_D = \frac{R_2 R_5}{R_1 + R_2 + R_5} = 4,375\ (\Omega).$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/322/figures/l1-318-chuyen-sao.svg' | relative_url }}" alt="Bài L1/318: Mạch tương đương sau khi chuyển tam giác sang sao">
  <figcaption>Mạch tương đương chuyển tam giác – sao</figcaption>
</figure>

Từ đó tìm được $R_{OB} = \dfrac{177}{34}\ (\Omega)$ và $R_{AB} = \dfrac{148}{17}\ (\Omega)$.

- a) Với $I = 3,4\,\text{A}$, dễ dàng tìm được: $I_1 = 1,8\,\text{A}$; $I_2 = 1,6\,\text{A}$; $I_3 = 1\,\text{A}$; $I_4 = 2,4\,\text{A}$; $I_5 = 0,8\,\text{A}$.
- b) Với $U_{AB} = 74\,\text{V}$, dễ dàng tìm được: $I_1 = 4,5\,\text{A}$; $I_2 = 4\,\text{A}$; $I_3 = 2,5\,\text{A}$; $I_4 = 6\,\text{A}$; $I_5 = 2\,\text{A}$.

*(Nhiều bạn có lời giải tốt đến từ Vĩnh Phúc, Phú Thọ, Bắc Giang, Đà Nẵng, Hưng Yên, Quảng Ngãi, Đồng Nai, Hà Tĩnh, Thanh Hóa, Hà Nội, Đak Lăk, Yên Bái, Lạng Sơn, Hải Dương, Bắc Ninh, Nghệ An.)* — *MAI ANH*

### Bài L2/318

*Cho hai hộp đen $X, Y$ mắc nối tiếp, mỗi hộp chỉ chứa một trong ba phần tử: $R, L$ (điện trở không đáng kể), $C$. Khi mắc hai điểm $A, M$ vào hai cực của một nguồn điện một chiều thì $I_A = 2\,\text{A}$, $U_{V1} = 60\,\text{V}$. Khi mắc hai điểm $A, B$ vào hai cực của một nguồn điện xoay chiều tần số $50\,\text{Hz}$ thì $I_A = 1\,\text{A}$, $U_{V1} = 60\,\text{V}$, $U_{V2} = 80\,\text{V}$ và $u_{AM}$ lệch pha $u_{MB}$ là $120^\circ$. Hỏi $X, Y$ chứa phần tử nào? Tìm các giá trị của chúng.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/322/figures/l2-318-hop-den.svg' | relative_url }}" alt="Bài L2/318: Mạch điện gồm hai hộp đen X, Y mắc nối tiếp cùng ampe kế A và hai vôn kế V1, V2">
  <figcaption>Sơ đồ mạch điện Bài L2/318</figcaption>
</figure>

**Lời giải.**
- Vì $X$ cho dòng một chiều đi qua nên trong $X$ không chứa tụ điện và chỉ chứa $R_1$ và $L_1$. Theo đề bài $R_1 = \dfrac{U_{V1}}{I_A} = \dfrac{60}{2} = 30\ (\Omega)$.
- Xét đoạn mạch $AM$ khi mắc $A, B$ vào nguồn xoay chiều: Ta có
  $$Z_{AM} = \frac{60}{1} = 60\ (\Omega) = \sqrt{R_1^2 + Z_{L_1}^2} \implies Z_{L_1} = 30\sqrt{3}\ (\Omega) \implies L_1 = \frac{30\sqrt{3}}{100\pi} \approx 0,17\ (\text{H}).$$
  Ngoài ra $u_{AM}$ sớm pha so với $i$ một góc $\varphi_1$ mà $\operatorname{tg}\varphi_1 = \dfrac{Z_{L_1}}{R_1} = \sqrt{3} \implies \varphi_1 = 60^\circ$.
- Xét đoạn mạch $MB$ khi mắc $A, B$ vào nguồn xoay chiều: Vì $u_{AM}$ lệch pha so với $u_{MB}$ góc $120^\circ$, nên có thể kết luận là $u_{MB}$ trễ pha so với $i$ một góc $\varphi_2 = 120^\circ - 60^\circ = 60^\circ$. Như vậy $Y$ chỉ có thể chứa điện trở $R_2$ và tụ điện $C_2$. Ta có $Z_{MB} = \dfrac{80}{1} = 80\ (\Omega) = \sqrt{R_2^2 + Z_{C_2}^2}$. Mặt khác $\operatorname{tg}\varphi_2 = \operatorname{tg}60^\circ = \sqrt{3} = \dfrac{Z_{C_2}}{R_2}$. Từ đó tìm được $R_2 = 40\ (\Omega)$ và $Z_{C_2} = 40\sqrt{3}\ (\Omega) \implies C_2 = \dfrac{\sqrt{3}}{12\pi}\cdot 10^{-3}\ (\text{F}) \approx 46\ (\mu\text{F})$.

*(Các em có lời giải gọn và đúng đến từ Hà Nội, Bắc Ninh, Bắc Giang, Nghệ An, Quảng Trị, Phú Thọ, Thái Bình, Thanh Hóa, Hải Dương, Hà Tây, Đồng Nai, Ninh Bình.)* — *MAI ANH*
