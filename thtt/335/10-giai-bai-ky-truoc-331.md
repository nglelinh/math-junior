---
layout: thtt_article
title: "Giải bài kì trước (Các bài của số 331)"
slug: "10-giai-bai-ky-truoc-331"
section: "Giải bài kì trước"
author: "Ban biên tập THTT và bạn đọc"
issue: 335
month: "05"
year: 2005
magazine_pages: "16–25"
pages: "16–25"
lang: vi
permalink: /thtt/335/10-giai-bai-ky-truoc-331/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/335/photos/banner-giai-bai-ky-truoc.webp' | relative_url }}" alt="Chuyên mục Giải bài kì trước">
</figure>

### Bài T1/330. (Lớp 6)

*Hỏi có thể phân tích một số viết trong hệ thập phân bởi $n$ chữ số $9$ thành hai số $x$ và $y$ sao cho khi thay đổi vị trí các chữ số của số $x$ ta được số $y$ trong mỗi trường hợp sau hay không: a) $n = 2004$? b) $n = 2005$?*

**Lời giải.** Theo giả thiết ta có $x + y = \overline{99\dots 9}$, trong đó ở vế phải của đẳng thức có $n$ chữ số $9$ (1).

a) Với $n = 2004$ có thể phân tích được bằng nhiều cách, chẳng hạn:
$$\overline{9\dots 99\dots 9} = \overline{3\dots 36\dots 6} + \overline{6\dots 63\dots 3}$$
trong đó $x = \overline{3\dots 36\dots 6}$ và $y = \overline{6\dots 63\dots 3}$ đều có $1002$ chữ số $3$ và $1002$ chữ số $6$. Tổng quát với $n$ chẵn thì phân tích được.

b) Với $n = 2005$ là số lẻ. Đặt $x = \overline{a_n a_{n-1}\dots a_1}$ và $y = \overline{b_n b_{n-1}\dots b_1}$ trong đó $a_1, \dots, a_n, b_1, \dots, b_n$ là các chữ số nào đó trong tập hợp $\{0, 1, \dots, 9\}$.
Vì $a_1 + b_1 \le 9 + 9 = 18$ nên từ (1) có $a_1 + b_1 = 9$. Lập luận tương tự đối với $n$ lần lượt bằng $2, 3, \dots, n$ ta có $a_1 + b_1 = a_2 + b_2 = \dots = a_n + b_n = 9$.
Tổng các chữ số của $x$ và $y$ là $S = (a_1 + b_1) + (a_2 + b_2) + \dots + (a_n + b_n) = 9n$ là một số lẻ (2).
Mặt khác theo giả thiết các chữ số của $x$ khi thay đổi thì được các chữ số của $y$ nên $a_1 + a_2 + \dots + a_n = b_1 + b_2 + \dots + b_n$, do đó $S = 2(a_1 + a_2 + \dots + a_n)$ là một số chẵn, mâu thuẫn với (2).
Vậy không phân tích được số $\overline{9\dots 9}$ gồm một số lẻ chữ số $9$ theo yêu cầu của đề bài.

**Nhận xét.** Nhiều bạn gửi lời giải đã lập luận không chặt chẽ; một số bạn không chỉ ra sự phân tích cụ thể khi $n = 2004$. Các bạn có lời giải đúng tiêu biểu đến từ Vĩnh Phúc, Hà Nội, Hải Dương, Nghệ An. — **VIỆT HẢI**

---

### Bài T2/331. (Lớp 7)

*Chứng minh rằng $\sqrt{(ab - cd)(bc - da)(ca - bd)}$ là số hữu tỉ, trong đó $a, b, c, d$ là các số hữu tỉ thỏa mãn điều kiện $a + b + c + d = 0$.*

**Lời giải.** Vì $a + b + c + d = 0$ nên $a + b + c = -d$, do đó:
$$bc - ad = bc + a(a + b + c) = bc + a(a + b) + ac = (a + b)(a + c).$$
Tương tự, $ca - bd = (b + c)(b + a)$ và $ab - cd = (c + a)(c + b)$. Từ đó:
$$(ab - cd)(bc - ad)(ca - bd) = [(a + b)(b + c)(c + a)]^2.$$
Vì $a, b, c$ là các số hữu tỉ nên $(a + b)(b + c)(c + a)$ là số hữu tỉ và $[(a + b)(b + c)(c + a)]^2$ là số không âm nên:
$$\sqrt{(ab - cd)(bc - ad)(ca - bd)} = |(a + b)(b + c)(c + a)|.$$
Vậy $\sqrt{(ab - cd)(bc - da)(ca - bd)}$ là số hữu tỉ.

**Nhận xét.** Bài này tương đối dễ, có khá đông bạn tham gia giải; một số bạn thiếu dấu giá trị tuyệt đối ở kết quả sau cùng. Các bạn có lời giải chính xác, ngắn gọn đến từ Vĩnh Phúc, Hải Dương, Thái Bình, Thanh Hóa, Nghệ An, Hà Tĩnh, Quảng Bình, Quảng Ngãi, Quảng Trị. — **NGUYỄN XUÂN BÌNH**

---

### Bài T3/331

*Tìm mọi nghiệm nguyên của phương trình $x^2 + 2003x + 2004y^2 + y = xy + 2004xy^2 + 2005$.*

**Lời giải.** Phương trình có thể biến đổi như sau:
$$(x^2 + 2003x - 2004) + (2004y^2 - 2004xy^2) + (y - xy) = 1$$
$$\Leftrightarrow (x - 1)(x + 2004) - 2004y^2(x - 1) - y(x - 1) = 1 \Leftrightarrow (x - 1)(x + 2004 - 2004y^2 - y) = 1.$$
Vì $x, y$ nguyên nên hai thừa số trong vế trái của PT đều là ước của $1$. Xảy ra hai trường hợp sau:
- **TH1.** $\begin{cases} x - 1 = 1 & (1) \\ x + 2004 - 2004y^2 - y = 1 & (2) \end{cases}$. Từ (1) có $x = 2$, thay vào (2) được $2004y^2 + y - 2005 = 0 \Rightarrow y_1 = 1,\; y_2 = -\dfrac{2005}{2004}$. Loại giá trị không nguyên $y_2$, ta được nghiệm nguyên $(2; 1)$.
- **TH2.** $\begin{cases} x - 1 = -1 & (3) \\ x + 2004 - 2004y^2 - y = -1 & (4) \end{cases}$. Từ (3) có $x = 0$, thay vào (4) được $2004y^2 + y - 2005 = 0$, được nghiệm nguyên $(0; 1)$.

Vậy phương trình có hai nghiệm nguyên $(x, y)$ là $(2; 1)$ và $(0; 1)$.

**Nhận xét.** Có gần 400 bạn tham gia giải bài toán này và hầu hết có lời giải đúng. Nhiều bạn có lời giải tốt đến từ Nghệ An, Hà Nam, Thái Bình, Yên Bái, Hà Tây, Hải Dương, Bắc Ninh, Hải Phòng, Phú Thọ, Hà Nội, Thanh Hóa, Vĩnh Phúc, Đăk Lăk, Bắc Giang. — **NGUYỄN ANH DŨNG**

---

### Bài T4/331

*Chứng minh rằng*
$$\frac{1}{1 + a + b} + \frac{1}{1 + b + c} + \frac{1}{1 + c + a} \le \frac{1}{2 + a} + \frac{1}{2 + b} + \frac{1}{2 + c} \tag{1}$$
*trong đó $a, b, c$ là các số thực dương thỏa mãn điều kiện $abc = 1$.*

**Lời giải. Cách 1.** Đặt $x = a + b + c$, $y = \dfrac{1}{a} + \dfrac{1}{b} + \dfrac{1}{c} = ab + bc + ca$. Áp dụng BĐT Cô-si cho 3 số dương, ta dễ dàng suy ra $x \ge 3, y \ge 3$. Khi đó (1) trở thành:
$$\frac{3 + 4x + y + x^2}{2x + y + x^2 + xy} \le \frac{12 + 4x + y}{9 + 4x + 2y} \Leftrightarrow 3x^2 y + xy^2 + 6xy - 5x^2 - y^2 - 24x - 3y - 27 \ge 0$$
$$\Leftrightarrow 5x^2\left(\frac{y}{3} - 1\right) + y^2\left(\frac{x}{3} - 1\right) + 3y\left(\frac{xy}{9} - 1\right) + 12x\left(\frac{xy}{9} - 1\right) + 3x\left(\frac{y^2}{9} - 1\right) + 3x(y - 3) + 3(xy - 9) \ge 0.$$
Do $x \ge 3, y \ge 3$ nên bất đẳng thức cuối luôn đúng. Vậy (1) đúng. Đẳng thức xảy ra $\Leftrightarrow x = y = 3 \Leftrightarrow a = b = c = 1$.

**Cách 2.** Do vai trò của $a, b, c$ trong (1) là bình đẳng nên ta có thể giả thiết $0 < a \le b \le c$. Khi đó $0 < 1 + a + b \le 1 + a + c \le 1 + b + c$ và $0 < 2 + a \le 2 + b \le 2 + c$.
Kí hiệu vế trái của (1) là $A$, vế phải của (1) là $B$. Ta có:
$$B - A = \frac{b - 1}{(2 + a)(1 + a + b)} + \frac{c - 1}{(2 + b)(1 + b + c)} + \frac{a - 1}{(2 + c)(1 + c + a)}$$
$$\ge \frac{b - 1}{(2 + c)(1 + b + c)} + \frac{c - 1}{(2 + c)(1 + b + c)} + \frac{a - 1}{(2 + c)(1 + b + c)} = \frac{a + b + c - 3}{(2 + c)(1 + b + c)} \ge \frac{3\sqrt[3]{abc} - 3}{(2 + c)(1 + b + c)} = 0.$$
Đẳng thức xảy ra $\Leftrightarrow a = b = c = 1$.

**Nhận xét.** Không ít bạn đã mắc sai lầm khi khẳng định $a, b, c > 0$ và $abc = 1 \Rightarrow 0 < a, b, c \le 1$. Hoan nghênh bạn *Phạm Mai Phương* (6B, THCS Phong Châu, Phú Thọ) đã đưa ra và chứng minh chính xác bài toán tổng quát: *"Với mọi $n \in \mathbb{N}, n \ge 2$, $a_1, \dots, a_n > 0$, $a_1 a_2 \dots a_n = 1$, $k > 0$, $S = a_1 + \dots + a_n$ thì*
$$\sum_{i=1}^n \frac{1}{S - a_i + k} \le \sum_{i=1}^n \frac{1}{a_i + n - 2 + k}."$$
Các bạn có lời giải tốt đến từ Phú Thọ, Hải Dương, Bắc Ninh, Hà Nam, Hà Tĩnh, Thanh Hóa. — **TRẦN HỮU NAM**

---

### Bài T5/331

*Xét các số dương $a, b, c, x, y, z$ thỏa mãn các điều kiện $a + b + c = 4$ và $ax + by + cz = xyz$. Chứng minh rằng $x + y + z > 4$.*

**Lời giải.** Từ giả thiết ta suy ra $\dfrac{a}{yz} + \dfrac{b}{zx} + \dfrac{c}{xy} = 1$.
Vì $x, y, z$ dương nên $(x + y + z)^2 > (y + z)^2 \ge 4yz$. Suy ra $\dfrac{a}{yz} > \dfrac{4a}{(x + y + z)^2}$.
Tương tự $\dfrac{b}{zx} > \dfrac{4b}{(x + y + z)^2}$, $\dfrac{c}{xy} > \dfrac{4c}{(x + y + z)^2}$.
Cộng theo từng vế của ba bất đẳng thức cùng chiều ta được:
$$1 = \frac{a}{yz} + \frac{b}{zx} + \frac{c}{xy} > \frac{4(a + b + c)}{(x + y + z)^2} = \frac{16}{(x + y + z)^2}.$$
Suy ra $(x + y + z)^2 > 16$ hay $x + y + z > 4$.

**Nhận xét.** Nhiều bạn đã áp dụng Cô-si, Trê-bư-sép, Bu-nhia-cốp-xki; một số bạn chứng minh $x + y + z > \sqrt{a + b} + \sqrt{b + c} + \sqrt{c + a}$. Hoan nghênh các bạn lớp 6E, THCS Mai Lâm, Đông Anh, Hà Nội nhiệt tình tham gia giải toán. Các bạn có lời giải tốt đến từ Thanh Hóa, Khánh Hòa, Hải Dương. — **PHAN DOÃN THOẠI**

---

### Bài T6/331

*Cho tam giác $ABC$ có các góc $\widehat{ABC}$ và $\widehat{ACB}$ đều nhọn với đường phân giác $AM$ (điểm $M$ thuộc $BC$). Đường thẳng qua $M$ vuông góc với $BC$ cắt đường thẳng $AB$ tại $N$. Chứng minh rằng góc $BAC$ vuông khi và chỉ khi $MN = MC$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/335/figures/giai-t6-331-hinh-1.svg' | relative_url }}" alt="Hình 1 bài T6/331">
  <figcaption>Hình 1</figcaption>
</figure>

**Lời giải.** Kẻ $MH \perp AB$ tại $H$ và $MK \perp AC$ tại $K$. Theo tính chất đường phân giác thì $MH = MK \quad (1)$.

- **Điều kiện cần:** Giả sử $\widehat{BAC} = 90^\circ$. Lúc đó các góc $\widehat{ABC}, \widehat{ACB}, \widehat{BNM}$ đều là góc nhọn (h. 1). Ta có $\widehat{MCA} = \widehat{MNA}$ (hai góc nhọn có cạnh tương ứng vuông góc). Từ đó và (1) suy ra $\triangle MKC = \triangle MHN \Rightarrow MC = MN$.
- **Điều kiện đủ:** Giả sử $MC = MN \quad (2)$. Chú ý rằng các góc $\widehat{ABC}$ và $\widehat{ACB}$ đều nhọn (h. 1). Từ (1) và (2) có $\triangle MKC = \triangle MHN$, suy ra $\widehat{MCK} = \widehat{MNH}$, mà $\widehat{MNH} + \widehat{MBH} = 90^\circ$ nên $\widehat{MCK} + \widehat{MBH} = 90^\circ$, do đó $\widehat{BAC} = 180^\circ - (\widehat{MCK} + \widehat{MBH}) = 90^\circ$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/335/figures/giai-t6-331-hinh-2-3.svg' | relative_url }}" alt="Hình 2 và Hình 3 bài T6/331">
  <figcaption>Hình 2 và Hình 3</figcaption>
</figure>

**Nhận xét.** 1) Chứng minh trên đúng cho cả trường hợp $AB = AC$ và $AB \ne AC$. Trường hợp góc $\widehat{ABC}$ tù hoặc góc $\widehat{ACB}$ tù thì có thể $MC = MN$ nhưng góc $\widehat{BAC}$ nhọn nên không vuông (xem hình 2, hình 3). Hoan nghênh bạn *Võ Thái Thông* (9/4, THCS Ngô Gia Tự, Cam Ranh, Khánh Hòa) đã phát hiện ra bài toán không đúng nếu ở điều kiện đủ thiếu giả thiết các góc $\widehat{ABC}, \widehat{ACB}$ đều nhọn. 2) Đáng tiếc là nhiều bạn nhầm lẫn Điều kiện cần, Điều kiện đủ với Trường hợp 1, 2 và với Cách giải 1, 2. — **VŨ KIM THỦY**

---

### Bài T7/331

*Tứ giác $ABCD$ có $AC$ cắt $BD$ tại $K$ sao cho $KA = KD$ và $\widehat{AKD} = 120^\circ$. Từ điểm $M$ trên cạnh $BC$ kẻ $MN \parallel AC$ và $MQ \parallel BD$ ($N$ thuộc $AB$ và $Q$ thuộc $CD$). Tìm quỹ tích tâm đường tròn ngoại tiếp tam giác $MNQ$ khi điểm $M$ di động trên cạnh $BC$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/335/figures/giai-t7-331-tu-giac.svg' | relative_url }}" alt="Hình minh họa bài T7/331">
</figure>

**Lời giải.**
- **Phần thuận.** Dựng $NP \parallel BD$ ($P$ thuộc cạnh $AD$). Áp dụng định lí Ta-lét trong tam giác ta có: $\dfrac{PA}{PD} = \dfrac{NA}{NB} = \dfrac{MC}{MB} = \dfrac{QC}{QD}$, suy ra $PQ \parallel MN$. Do $\widehat{NMQ} = 120^\circ$ nên cung đối diện với cung $\widehat{NMQ}$ của đường tròn ngoại tiếp $\triangle MNQ$ có số đo bằng $240^\circ$. Từ đó $\widehat{NOQ} = 120^\circ$ ($O$ là tâm đường tròn ngoại tiếp $\triangle NMQ$). Giả sử $O'$ là giao điểm của đường tròn ngoại tiếp $\triangle NPQ$ với cạnh $AD$ ($O'$ trùng với $P$ khi đường tròn trên tiếp xúc với cạnh $AD$). Khi đó từ tính chất của góc nội tiếp và góc đồng vị suy ra $\widehat{QNO'} = \widehat{QPD} = \widehat{KAD} = 30^\circ$. Lập luận tương tự $\widehat{NQO'} = 30^\circ$. Từ đó $O'N = O'Q$ và $\widehat{NO'Q} = 120^\circ$. Do đó $O' \equiv O$, nói cách khác điểm $O$ thuộc cạnh $AD$.
Gọi $E, F$ lần lượt là giao điểm các đường trung trực của các đoạn $AC, BD$ với cạnh $AD$. Khi $M$ di động trên cạnh $BC$ thì điểm $O$, tâm đường tròn ngoại tiếp $\triangle MNQ$ chạy trên đoạn $EF$ (thuộc đường thẳng $AD$).
- **Phần đảo.** Giả sử $O$ là một điểm bất kì thuộc đoạn $EF$. Gọi $C', D'$ là ảnh của $C, D$ qua phép quay $R_O^{120^\circ}$ tâm $O$. Khi đó giao điểm của $C'D'$ với $AB$ là $N$. Từ đó xác định được điểm $Q$, tạo ảnh của $N$ qua phép quay trên ($Q \in CD$). Đường tròn ngoại tiếp $\triangle ONQ$ cắt cạnh $AD$ tại $P$. Khi đó $\widehat{NPA} = \widehat{NQO} = \widehat{KDA} = 30^\circ$ nên $PN \parallel BD$. Tương tự có $PQ \parallel AC$. Dựng $NM \parallel AC$, $M$ thuộc cạnh $BC$. Theo định lí Ta-lét thì $MQ \parallel BD \Rightarrow \widehat{NMQ} = 120^\circ$, $M$ thuộc cung chứa góc $120^\circ$ dựng trên đoạn $NQ$. Mặt khác $ON = OQ$ và $\widehat{NOQ} = 120^\circ$ nên đường tròn tâm $O$ bán kính $ON$ sẽ đi qua $M$. Tóm lại với mỗi điểm $O$ thuộc đoạn $EF$, tồn tại $\triangle MNQ$ thỏa mãn yêu cầu.
- **Kết luận.** Quỹ tích tâm $O$ của đường tròn ngoại tiếp $\triangle MNQ$ là đoạn thẳng $EF$, thuộc đường thẳng $AD$.

**Nhận xét.** Để tồn tại điểm $N$ cần thêm điều kiện góc giữa hai đường thẳng $AB$ và $CD$ khác $60^\circ$. Có ít bạn tham gia giải bài này; các bạn có lời giải tương đối tốt đến từ Hà Nội, Thanh Hóa, Nam Định, Quảng Nam, Đăk Lăk. — **HỒ QUANG VINH**

---

### Bài T8/331

*Cho hai số nguyên tố $p, q$ thỏa mãn $p > q > 2$. Tìm tất cả các số nguyên $k$ sao cho phương trình $(px - qy)^2 = kxyz \quad (1)$ có nghiệm nguyên $(x, y, z)$ thỏa mãn $xyz \ne 0$.*

**Lời giải.** *(Của bạn Phạm Ngọc Tuân, 11CT THPT Lê Hồng Phong, TP Hồ Chí Minh)*

Ta nhận thấy với mọi $k \in \mathbb{Z}$, (1) luôn có nghiệm $x = q, y = p, z = 0$. Do đó để bài toán không tầm thường cần có điều kiện $xyz \ne 0$.
Gọi $d = (x, y)$ là ƯCLN của $(x, y)$. Nhận thấy rằng nếu $(x, y, z)$ là một nghiệm của (1) thì $(tx, ty, z)$ cũng là nghiệm của (1). Vậy không giảm tổng quát ta giả sử $(x, y) = 1$.
Ta có $(1) \Leftrightarrow p^2 x^2 - 2pqxy + q^2 y^2 = kxyz \Rightarrow q^2 y^2 \mathbin{\vdots} x$ và $p^2 x^2 \mathbin{\vdots} y$. Mà $(x, y) = 1$ nên ta có $x \in \{\pm 1, \pm q, \pm q^2\}$, $y \in \{\pm 1, \pm p, \pm p^2\}$. Không giảm tổng quát ta chỉ cần xét $x > 0$.
1. Với $x = 1$ thì $(p - qy)^2 = kyz$:
   - $y = \pm 1 \Leftrightarrow (p \mp q)^2 = \pm kz \Rightarrow k \mid (p \pm q)^2$.
   - $y = \pm p \Leftrightarrow (p \mp pq)^2 = \pm kpz \Leftrightarrow p(1 \mp q)^2 = \pm kz \Leftrightarrow k \mid p(1 \pm q)^2$.
   - $y = \pm p^2 \Leftrightarrow (p \mp p^2 q)^2 = \pm kp^2 z \Leftrightarrow k \mid (1 \pm pq)^2$.
2. Với $x = q$ thì $(pq - qy)^2 = kyzq \Leftrightarrow q(p - y)^2 = kyz$:
   - $y = \pm 1 \Leftrightarrow q(p \mp 1)^2 = \pm kz \Leftrightarrow k \mid q(p \pm 1)^2$.
   - $y = \pm p \Leftrightarrow p(p \mp p)^2 = \pm kpz \Leftrightarrow k = 0$ (do $z \ne 0$) hoặc $k \mid 4pq$.
   - $y = \pm p^2 \Leftrightarrow q(p \mp p^2)^2 = \pm kp^2 z \Leftrightarrow q(1 \mp p)^2 = \pm kz \Leftrightarrow k \mid q(1 \pm p)^2$.
3. Với $x = q^2$ thì $(1) \Leftrightarrow (pq - y)^2 = kyz$:
   - $y = \mp 1 \Leftrightarrow (pq \mp 1)^2 = \pm kz \Leftrightarrow k \mid (pq \pm 1)^2$.
   - $y = \pm p \Leftrightarrow (pq \mp p)^2 = \pm kpz \Leftrightarrow p(q \mp 1)^2 = \pm kz \Leftrightarrow k \mid p(q \pm 1)^2$.
   - $y = \pm p^2 \Leftrightarrow (pq \mp p^2)^2 = \pm kp^2 z \Leftrightarrow k \mid (p \pm q)^2$.

**Kết luận.** Để phương trình (1) có nghiệm nguyên $(x, y, z)$ với $xyz \ne 0$ điều kiện cần và đủ là $k = 0$ hoặc $k$ là ước của một trong các số $(p \pm q)^2$, $p(q \pm 1)^2$, $q(p \pm 1)^2$, $(pq \pm 1)^2$ và $4pq$.

**Nhận xét.** Ngoài bạn Tuân, nhiều bạn có lời giải tốt đến từ Hà Nội, Quảng Trị, Vĩnh Phúc, Hưng Yên, Đà Nẵng, Thanh Hóa, Hà Tây, Quảng Nam, Quảng Ngãi, Bắc Giang. — **ĐẶNG HÙNG THẮNG**

---

### Bài T9/331

*Xét dãy số $(u_n)$ ($n = 1, 2, 3, \dots$) được xác định bởi $u_n = n^{2^n}$ với mọi $n = 1, 2, \dots$ Đặt $x_n = \dfrac{1}{u_1} + \dfrac{1}{u_2} + \dots + \dfrac{1}{u_n}$. Chứng minh rằng dãy số $(x_n)$ có giới hạn khi $n$ tăng lên vô hạn và giới hạn đó là một số vô tỉ.*

**Lời giải.** *(Của đa số các bạn)*

a) Ta chứng minh dãy số $(x_n)$ có giới hạn. Ta có $x_n = \sum_{k=1}^{n} \dfrac{1}{u_k} < \sum_{k=1}^{n+1} \dfrac{1}{u_k} = x_{n+1}$ nên dãy $(x_n)$ là tăng và $x_n > x_1 = 1$ với $n > 1$. Mặt khác:
$$x_n = \sum_{k=1}^{n} \frac{1}{u_k} < 1 + \sum_{k=2}^{n} \frac{1}{2^k} = \frac{1}{2} + 1 - \frac{1}{2^n} < 2.$$
Suy ra dãy $(x_n)$ là dãy tăng và bị chặn nên có giới hạn hữu hạn $a$ với $1 < a \le 2$.

b) Ta chứng minh $a$ là một số vô tỉ. Giả sử ngược lại, $a$ hữu tỉ: $a = \dfrac{p}{q}$ với $p, q \in \mathbb{Z}^+$ và $(p, q) = 1, q > 1$.

**Cách 1.** Theo giả thiết thì với mỗi $m > 1$, ta đều có $\displaystyle\lim_{n \to \infty}\sum_{k=m}^{n}\frac{1}{u_k} = \frac{p}{q} - \sum_{k=1}^{m-1}\frac{1}{u_k}$. Suy ra $q u_1 u_2 \dots u_{m-1}\left(\lim_{n\to\infty}\sum_{k=m}^n \frac{1}{u_k}\right)$ là một số nguyên dương và do vậy:
$$u_1 u_2 \dots u_{m-1}\left(\lim_{n\to\infty}\sum_{k=m}^{n}\frac{1}{u_k}\right) \ge \frac{1}{q}, \quad \forall m \ge 2. \tag{1}$$
Mặt khác, nếu gọi $r$ là số nguyên dương nhỏ nhất sao cho $r + j > q + 1, \forall j = 0, 1, \dots$ thì ta có $i^{2^i} < r^{2^i}$, $i = 1, 2, \dots, r - 1$ và vì vậy:
$$\frac{u_1 u_2 \dots u_{r-1}}{u_{r+j}} < \frac{r^{2 + 2^2 + \dots + 2^{r-1}}}{u_{r+j}} < (r + j)^{-2^{j+1}} < (q + 1)^{-2^{j+1}} < (q + 1)^{-(j+1)}, \quad j = 0, 1, \dots$$
Vậy nên:
$$u_1 u_2 \dots u_{r-1}\left(\lim_{n\to\infty}\sum_{j=0}^{n}\frac{1}{u_{r+j}}\right) < \lim_{n\to\infty}\sum_{j=0}^{n}(q + 1)^{-(j+1)} = \frac{1}{q}.$$
Suy ra tồn tại $m = r$ để $u_1 u_2 \dots u_{m-1}\left(\lim_{n\to\infty}\sum_{k=m}^{n}\frac{1}{u_k}\right) < \dfrac{1}{q}$, mâu thuẫn với (1). Vậy $a$ là một số vô tỉ.

**Cách 2.** Đặt $M = \text{BCNN}[u_1, u_2, \dots, u_q]$ thì $aM$ là một số nguyên dương và
$$aM = \sum_{k=1}^{q}\frac{M}{u_k} + \lim_{n\to\infty}\sum_{k=q+1}^{n}\frac{M}{u_k}.$$
Suy ra $\displaystyle\lim_{n\to\infty}\sum_{k=q+1}^{n}\frac{M}{u_k}$ là số nguyên dương (2). Mặt khác $u_{k+1} = (k+1)^{2^{k+1}} > \left(k^{2^k} + C_{2^k}^1 k^{2^k - 1}\right)^2 > 4u_k^2 > 4u_k$. Suy ra $u_{q+1} > 4u_q^2 > 4u_q u_{q-1}^2 > \dots > 4^q u_q u_{q-1}\dots u_1 \ge 4^q M$. Từ đó:
$$0 < \sum_{k=q+1}^{n}\frac{M}{u_k} < \frac{1}{4^q} + \frac{1}{4^{q+1}} + \dots + \frac{1}{4^{n-1}} = \frac{1 - \frac{1}{4^{n-q}}}{3 \cdot 4^{q-1}},$$
nên $0 < \displaystyle\lim_{n\to\infty}\sum_{k=q+1}^{n}\frac{M}{u_k} < 1$, trái với (2).

**Nhận xét.** Nhiều bạn có lời giải đúng đến từ Đà Nẵng, Hưng Yên, Thanh Hóa, Bắc Giang, Bà Rịa – Vũng Tàu, Quảng Trị, Hải Dương, Nghệ An, Quảng Ngãi, Lâm Đồng, Hà Nội, Huế, Lạng Sơn. — **NGUYỄN VĂN MẬU**

---

### Bài T10/331

*Tìm tất cả số nguyên dương $n \ge 3$ sao cho bất đẳng thức sau xảy ra với $n$ số thực bất kì $a_1, a_2, \dots, a_n$ (coi $a_{n+1} = a_1$):*
$$\sum_{1 \le i < j \le n} (a_i - a_j)^2 \le \left(\sum_{i=1}^{n} |a_i - a_{i+1}|\right)^2.$$

**Lời giải.** *(Của nhiều bạn)*

Giả sử $n$ là số nguyên dương thỏa mãn các điều kiện trên. Xét trường hợp $a_1 = a_2 = 1$, $a_3 = a_4 = \dots = a_n = 0$, ta có:
$$\sum_{1 \le i < j \le n} (a_i - a_j)^2 = 2(n - 2) \le \left(\sum_{i=1}^{n} |a_i - a_{i+1}|\right)^2 = 4.$$
Từ đó suy ra $n \le 4$. Ta sẽ chứng minh cả hai trường hợp $n = 3$ và $n = 4$ đều thỏa mãn các điều kiện của bài toán.

- **Trường hợp $n = 3$.** Vì $\sum_{1 \le i < j \le 3}(a_i - a_j)^2 = (a_1 - a_2)^2 + (a_1 - a_3)^2 + (a_2 - a_3)^2$ và
$$\left(\sum_{i=1}^{3} |a_i - a_{i+1}|\right)^2 = (|a_1 - a_2| + |a_2 - a_3| + |a_3 - a_1|)^2 = (a_1 - a_2)^2 + (a_1 - a_3)^2 + (a_2 - a_3)^2 + 2\big(|(a_1-a_2)(a_1-a_3)| + |(a_1-a_3)(a_2-a_3)| + |(a_1-a_2)(a_2-a_3)|\big)$$
nên $\sum_{1 \le i < j \le 3}(a_i - a_j)^2 \le \left(\sum_{i=1}^{3}|a_i - a_{i+1}|\right)^2$.

- **Trường hợp $n = 4$.** Bất đẳng thức $\sum_{1 \le i < j \le 4}(a_i - a_j)^2 \le \left(\sum_{i=1}^{4}|a_i - a_{i+1}|\right)^2$ tương đương với:
$$(a_1 - a_3)^2 + (a_2 - a_4)^2 \le 2|a_1 - a_2||a_2 - a_3| + 2|a_1 - a_2||a_3 - a_4| + 2|a_1 - a_2||a_4 - a_1| + 2|a_2 - a_3||a_3 - a_4| + 2|a_2 - a_3||a_4 - a_1| + 2|a_3 - a_4||a_4 - a_1|. \tag{1}$$
Dùng bất đẳng thức $|a| + |b| \ge |a + b|$ ($\forall a, b \in \mathbb{R}$), đặt vế phải của (1) là $P$, thì:
$$P \ge \big(|a_1 - a_2|(|a_2 - a_3| + |a_3 - a_4|) + |a_4 - a_1|(|a_2 - a_3| + |a_3 - a_4|)\big) + \big(|a_4 - a_1|(|a_1 - a_2| + |a_2 - a_3|) + |a_3 - a_4|(|a_1 - a_2| + |a_2 - a_3|)\big)$$
$$\ge (|a_1 - a_2| + |a_4 - a_1|)|a_2 - a_4| + (|a_4 - a_1| + |a_3 - a_4|)|a_1 - a_3| \ge (a_2 - a_4)^2 + (a_1 - a_3)^2.$$
Bất đẳng thức (1) đã được chứng minh. Vậy các số $n$ cần tìm là $n = 3, n = 4$.

**Nhận xét.** Đây là bài toán cơ bản, hay, không quá khó. Các bạn có lời giải tốt đến từ Bắc Giang, Hà Nội, Hà Tây, Hà Nam, Vĩnh Phúc, Hải Dương, Thanh Hóa, Nghệ An, Hà Tĩnh, Quảng Trị, Đồng Nai... — **NGUYỄN MINH ĐỨC**

---

### Bài T11/331

*Hãy xác định dạng của tam giác $ABC$ nếu các góc của tam giác $ABC$ thỏa mãn đẳng thức sau:*
$$\frac{\operatorname{tg}(A/2)}{1 + \operatorname{tg}(B/2)\operatorname{tg}(C/2)} + \frac{\operatorname{tg}(B/2)}{1 + \operatorname{tg}(C/2)\operatorname{tg}(A/2)} + \frac{\operatorname{tg}(C/2)}{1 + \operatorname{tg}(A/2)\operatorname{tg}(B/2)} = \frac{1}{4\operatorname{tg}(A/2)\operatorname{tg}(B/2)\operatorname{tg}(C/2)}. \tag{1}$$

**Lời giải.** *(Của bạn Mai Xuân Phong, 10A1 Toán – PTCT-Tin, ĐHKHTN – ĐHQG Hà Nội)*

Đặt $x = \operatorname{tg}\dfrac{A}{2}$; $y = \operatorname{tg}\dfrac{B}{2}$; $z = \operatorname{tg}\dfrac{C}{2}$. Ta có $x, y, z > 0$ còn $yz + zx + xy = 1$ (kết quả quen thuộc).
Mặt khác, $\forall a, b > 0$, ta có $\dfrac{1}{a} + \dfrac{1}{b} \ge \dfrac{4}{a + b}$ (đẳng thức xảy ra $\Leftrightarrow a = b$).
Đặt vế trái của (1) là $T$ thì:
$$T = \frac{x}{1 + yz} + \frac{y}{1 + zx} + \frac{z}{1 + xy} = \frac{x}{(xy + yz) + (yz + zx)} + \frac{y}{(yz + zx) + (zx + xy)} + \frac{z}{(zx + xy) + (xy + yz)}$$
$$\le \frac{1}{4}\left(\frac{x}{xy + yz} + \frac{x}{yz + zx}\right) + \frac{1}{4}\left(\frac{y}{yz + zx} + \frac{y}{zx + xy}\right) + \frac{1}{4}\left(\frac{z}{zx + xy} + \frac{z}{xy + yz}\right)$$
$$= \frac{1}{4}\left(\frac{y + z}{zx + xy} + \frac{z + x}{xy + yz} + \frac{x + y}{yz + zx}\right) = \frac{1}{4}\left(\frac{1}{x} + \frac{1}{y} + \frac{1}{z}\right) = \frac{yz + zx + xy}{4xyz} = \frac{1}{4xyz} = \frac{1}{4\operatorname{tg}\frac{A}{2}\operatorname{tg}\frac{B}{2}\operatorname{tg}\frac{C}{2}}. \tag{2}$$
Từ giả thiết suy ra đẳng thức xảy ra ở (2) $\Rightarrow x = y = z \Rightarrow \operatorname{tg}\dfrac{A}{2} = \operatorname{tg}\dfrac{B}{2} = \operatorname{tg}\dfrac{C}{2} \Rightarrow A = B = C \Rightarrow \triangle ABC$ đều.

**Nhận xét.** Đây là bài toán dễ, rất nhiều bạn tham gia giải và tất cả đều giải đúng. Các bạn có lời giải tương đối tốt đến từ Vĩnh Phúc, Thanh Hóa, Đồng Nai, Hà Nam, Nghệ An, Quảng Trị, Đăk Lăk. — **NGUYỄN MINH HÀ**

---

### Bài T12/331

*Xét các hình hộp chữ nhật $ABCD.A_1B_1C_1D_1$ có độ dài các cạnh $AB = a, AD = b, AA_1 = c$ và khoảng cách $d$ giữa hai đường thẳng $AC$ và $BC_1$ đều là các số tự nhiên. Tìm giá trị nhỏ nhất của thể tích các hình hộp đó.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/335/figures/giai-t12-331-hinh-hop.svg' | relative_url }}" alt="Hình minh họa bài T12/331">
</figure>

**Lời giải.** Dựng điểm $F$ sao cho $B$ là trung điểm của $B_1 F$. Kẻ $BM \perp AC$ tại $M$ với $M$ thuộc $AC$. Kẻ $BH \perp MF$ tại $H$ với $H$ thuộc $MF$. Ta thấy $AD_1 CF$ là hình bình hành nên $MF$ thuộc mặt phẳng $(ACD_1)$. Vì $AM \perp BM$ và $AM \perp B_1 F$ nên $AM \perp \text{mp}(BMF)$, suy ra $AM \perp BH$. Hơn nữa $BH \perp MF$ nên $BH \perp \text{mp}(AMF)$, hay là $BH \perp \text{mp}(ACD_1)$. Vì $AD_1 \parallel BC_1$ nên khoảng cách $d$ giữa $AC$ và $BC_1$ cũng bằng khoảng cách từ điểm bất kì của đường thẳng $BC_1$ đến mặt phẳng $(ACD_1)$. Vậy $d = BH$.

Xét tứ diện vuông $BACF$, ta có:
$$\frac{1}{BH^2} = \frac{1}{BF^2} + \frac{1}{BM^2} = \frac{1}{BF^2} + \frac{1}{BA^2} + \frac{1}{BC^2} \quad \text{hay} \quad \frac{1}{d^2} = \frac{1}{a^2} + \frac{1}{b^2} + \frac{1}{c^2} \tag{1}$$
(với $a, b, c, d$ nguyên dương).

Vì $d = BH$ là đường cao của hình chóp tam giác $BACF$ nên $d$ nhỏ hơn các độ dài $a, b$ và $c$ của các cạnh $BA, BC$ và $BF = BB_1$ của góc tam diện $B(ACF)$. Không giảm tổng quát, giả sử $a \ge b \ge c > 0$, hay $\dfrac{1}{a^2} \le \dfrac{1}{b^2} \le \dfrac{1}{c^2}$. Từ $a, b$ và $c$ đều lớn hơn $d$, ta suy ra $d \ge 2$ (vì nếu $d = 1$ thì $a, b, c \ge 2$, đẳng thức (1) không xảy ra).
- Nếu $d = 2$ thì $a, b$ và $c$ đều lớn hơn hoặc bằng $3$. Giả sử $a \ge b \ge c \ge 4$ thì đẳng thức (1) không xảy ra, suy ra $c \le 3$. Mặt khác $\dfrac{1}{c^2} < \dfrac{1}{4} \Rightarrow c > 2$. Vậy $c = 3$. Khi đó $\dfrac{1}{a^2} + \dfrac{1}{b^2} = \dfrac{5}{36}$. Lập luận tương tự, ta có $\dfrac{1}{b^2} < \dfrac{1}{4}$ và $\dfrac{2}{b^2} \ge \dfrac{5}{36} \Rightarrow 2 < b \le 3 \Rightarrow b = 3$, suy ra $a = 6$. Khi đó thể tích $V = 3 \cdot 3 \cdot 6 = 54$ (đơn vị thể tích).
- Sau cùng, giả sử $d \ge 3$ thì $a, b, c \ge 4 \Rightarrow V \ge 4 \cdot 4 \cdot 4 = 64$.

Kết luận: Giá trị nhỏ nhất của thể tích hình hộp chữ nhật thỏa mãn điều kiện bài toán là $V_{\min} = 54$ (đơn vị thể tích) ứng với các kích thước là $3, 3, 6$ và khoảng cách $d = 2$.

**Nhận xét.** Cách khác xác định $d$: mặt phẳng chéo $(ACD_1)$ đi qua $F$ và trung điểm $I$ của $BD$; $B$ và $D$ cách đều $(ACD_1)$, nên $d = DK = d(D, (ACD_1))$. Các bạn có lời giải đúng, gọn đến từ Vĩnh Phúc, Phú Thọ, Thanh Hóa, Nghệ An, Quảng Trị, Bình Định, Đăk Lăk, Cần Thơ, Bà Rịa – Vũng Tàu. — **NGUYỄN ĐĂNG PHẤT**

---

### Bài L1/331

*Cho một hệ gồm hai vật có các khối lượng $M = 200\text{ g}$, $m_1 = 100\text{ g}$ được nối với nhau bởi một lò xo có độ cứng là $K = 40\text{ N/m}$, lấy $g = 10\text{ m/s}^2$ (hình vẽ).*
1. *Ấn $m_1$ xuống dưới vị trí cân bằng một đoạn $x_0$ rồi buông nhẹ, $m_1$ dao động điều hòa, áp lực cực tiểu mà hệ tác dụng lên sàn là $0,6\text{ N}$. Tìm $x_0$ và áp lực cực đại của hệ lên sàn.*
2. *Khi $m_1$ đứng cân bằng, thả một vật khác có khối lượng $m_2 = m_1$ và cách $m_1$ một khoảng bằng $h$ rơi tự do thẳng xuống vật $m_1$. Vật $m_2$ va chạm mềm với $m_1$. Sau va chạm hai vật dính vào nhau và cùng dao động.*
   a) *Tìm điều kiện của $h$ để sau va chạm vật $M$ không rời mặt sàn.*
   b) *Với $h = 20\text{ cm}$, viết phương trình dao động của hệ $(m_1 + m_2)$ sau va chạm, với điều kiện $t = 0, x = 0, v > 0$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/335/figures/giai-l1-331-lo-xo.svg' | relative_url }}" alt="Hình vẽ hệ lò xo Bài L1/331">
</figure>

**Lời giải.**
1) Áp lực lên sàn: $\vec{Q} = \overrightarrow{Mg} + \vec{F}_d$. Vì $Mg = 2\text{ N} > Q_{\min}$ nên $Q_{\min} = Mg - F_d \Rightarrow F_d = Mg - Q_{\min} = K\Delta l \Rightarrow \Delta l = \dfrac{2 - 0,6}{40} = 0,035\text{ m}$ (độ giãn cực đại). Khi $m_1$ cân bằng, lò xo nén $\Delta l_0 = \dfrac{m_1 g}{K} = 0,025\text{ m}$. Vậy $x_0 = \Delta l + \Delta l_0 = 0,06\text{ m} = 6\text{ cm}$ và $Q_{\max} = Mg + K(x_0 + \Delta l_0) = 5,4\text{ N}$.

2) a) Điều kiện để $M$ không rời mặt sàn: $F_{d\max} \le Mg \Rightarrow$ độ giãn cực đại của lò xo $\Delta l_2 \le \dfrac{Mg}{K} = 0,05\text{ m}$.
Khi $(m_1 + m_2)$ cân bằng, lò xo nén $\Delta l_3 = \dfrac{(m_1 + m_2)g}{K} = 0,05\text{ m}$. Vậy $A \le \Delta l_2 + \Delta l_3 = 0,1\text{ m}$.
Bảo toàn cơ năng sau va chạm:
$$\frac{(m_1 + m_2)v'^2}{2} + \frac{Kx_1^2}{2} = \frac{KA^2}{2}$$
(điểm va chạm cách vị trí cân bằng của hệ $(m_1 + m_2)$ một đoạn là $x_1 = \dfrac{m_2 g}{K} = 0,025\text{ m}$). Vì phải có $A \le 0,1\text{ m}$ nên:
$$v' \le \sqrt{\frac{(A^2 - x_1^2)K}{m_1 + m_2}} \approx 1,3693\text{ m/s}.$$
Bảo toàn động lượng trong va chạm mềm: $m_2 v_2 = (m_1 + m_2)v' \Rightarrow v_2 = 2v' \le 2,7386\text{ m/s}$.
Bảo toàn cơ năng khi $m_2$ rơi: $m_2 gh = \dfrac{m_2 v_2^2}{2} \Rightarrow h = \dfrac{v_2^2}{2g} \le 0,375\text{ m} = 37,5\text{ cm}$.

b) Vận tốc của $m_2$ ngay trước va chạm: $v_2 = \sqrt{2gh} = 2\text{ m/s}$. Gọi $v'$ là vận tốc của hệ $(m_1 + m_2)$ ngay sau va chạm: $m_2 v_2 = (m_1 + m_2)v' \Rightarrow v' = \dfrac{v_2}{2} = 1\text{ m/s}$.
Bảo toàn cơ năng sau va chạm:
$$\frac{(m_1 + m_2)v'^2}{2} + \frac{Kx_1^2}{2} = \frac{KA^2}{2} \Rightarrow A = 0,075\text{ m} = 7,5\text{ cm}.$$
Tần số góc của dao động: $\omega' = \sqrt{\dfrac{K}{m_1 + m_2}} = 10\sqrt{2}\text{ rad/s}$. Điều kiện ban đầu $x = 0, v > 0 \Rightarrow \varphi = 0$.
Phương trình dao động: $x = 7,5\sin(10\sqrt{2}\,t)\text{ cm}$.

**Nhận xét.** Các bạn có lời giải gọn và đúng đến từ Phú Thọ, Bắc Ninh, Vĩnh Phúc, Hưng Yên, Quảng Ngãi, Nam Định, Khánh Hòa, Thanh Hóa, Bắc Giang, Đăk Lăk, Tiền Giang, Hải Dương. — **MAI ANH**

---

### Bài L2/331

*Một kính hiển vi mà vật kính có tiêu cự $f_1 = 1\text{ cm}$, thị kính có tiêu cự $f_2 = 5\text{ cm}$. Độ dài quang học của kính là $18\text{ cm}$. Người quan sát đặt mắt sát kính để quan sát một vật nhỏ. Để nhìn rõ thì đặt vật trước vật kính trong khoảng từ $\dfrac{119}{113}\text{ cm}$ đến $\dfrac{19}{18}\text{ cm}$. Xác định khoảng nhìn rõ của mắt người đó. Vẽ hình cho trường hợp ngắm chừng ở vô cực. Tính độ bội giác khi người đó ngắm chừng ở điểm cực cận và ở điểm cực viễn.*

**Lời giải.** Khoảng cách giữa vật kính và thị kính: $l = \delta + f_1 + f_2 = 24\text{ cm}$.
Sơ đồ tạo ảnh: $AB \xrightarrow[d_1,\; d'_1]{O_1} A_1B_1 \xrightarrow[d_2,\; d'_2]{O_2} A_2B_2 \longrightarrow \text{mắt}$.
- Với $d_1 = \dfrac{119}{113}\text{ cm}$, $d'_1 = \dfrac{d_1 f_1}{d_1 - f_1} = \dfrac{119}{6}\text{ cm}$, $d_2 = l - d'_1 = \dfrac{25}{6}\text{ cm} \Rightarrow d'_2 = \dfrac{d_2 f_2}{d_2 - f_2} = -25\text{ cm}$.
- Với $d_1 = \dfrac{19}{18}\text{ cm}$, $d'_1 = 19\text{ cm}$, $d_2 = 5\text{ cm} \Rightarrow d'_2 = -\infty$.

Suy ra khoảng nhìn rõ của mắt là từ $25\text{ cm}$ đến vô cực.

Độ bội giác: $G = \dfrac{\alpha}{\alpha_0} = \dfrac{A_2B_2}{AB} \cdot \dfrac{Đ}{|d'_2|} = \left|-\dfrac{d'_1 d'_2}{d_1 d_2}\right| \cdot \dfrac{Đ}{|d'_2|}$.
- Khi ngắm chừng ở điểm cực cận: $d'_2 = -25\text{ cm}$, $d_2 = \dfrac{25}{6}\text{ cm}$, $d'_1 = \dfrac{119}{6}\text{ cm}$, $d_1 = \dfrac{119}{113}\text{ cm} \Rightarrow G_C = 113$.
- Khi ngắm chừng ở vô cực: $d'_2 = -\infty$, $d_2 = 5\text{ cm}$, $d'_1 = 19\text{ cm}$, $d_1 = \dfrac{19}{18}\text{ cm} \Rightarrow G_\infty = \dfrac{\delta Đ}{f_1 f_2} = 90$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/335/figures/giai-l2-331-kinh-hien-vi.svg' | relative_url }}" alt="Sơ đồ tạo ảnh qua kính hiển vi ngắm chừng ở vô cực">
</figure>

**Nhận xét.** Các bạn có lời giải và vẽ hình đúng đến từ Bắc Ninh, Đà Nẵng, Bắc Giang, Tiền Giang, Nghệ An. — **MAI ANH**
