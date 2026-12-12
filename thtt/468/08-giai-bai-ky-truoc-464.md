---
layout: thtt_article
title: "Giải bài kì trước (Các bài của Số 464 & T3/463)"
slug: 08-giai-bai-ky-truoc-464
section: "Giải bài kì trước"
author: "Nhiều tác giả"
issue: 468
month: "06"
year: 2016
magazine_pages: "18–26"
pages: [20, 21, 22, 23, 24, 25, 26, 27, 28]
lang: vi
permalink: /thtt/468/08-giai-bai-ky-truoc-464/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/468/photos/header-giai-bai-ky-truoc.webp' | relative_url }}" alt="Chuyên mục Giải bài kì trước">
</figure>

### Bài T1/464
*Tìm tất cả các cặp số tự nhiên $(m, n)$ thỏa mãn: $3^m - 2^n = 5$.*

**Lời giải.** Xét $3^m = 2^n + 5$. $(1)$

- Với $n = 1$ thì không có số tự nhiên $m$ thỏa mãn.
- Với $n = 2$ thì có $m = 2$ thỏa mãn $3^2 = 2^2 + 5$.
- Với $n \ge 3$ thì $m \ge 3$. Đặt $n = 3 + v$ với số tự nhiên $v \ge 0$ ta chuyển về xét $3^m = 8 \cdot 2^v + 5$ $(2)$.
  - Nếu $m = 2k$ ($k$ là số tự nhiên) thì $3^m = 9^k$ chia cho $8$ luôn có dư bằng $1$ nên không thỏa mãn $(2)$.
  - Nếu $m = 2k + 1$ ($k$ là số tự nhiên) thì $3^m = 3 \cdot 9^k$ chia cho $8$ luôn có dư bằng $3$ nên không thỏa mãn $(2)$.

Vậy chỉ có cặp số tự nhiên $(m; n) = (2; 2)$ thỏa mãn $3^m - 2^n = 5$. $\square$

*Nhận xét.* Nhiều bạn học sinh ở Phú Thọ, Hà Nội, Nghệ An, Quảng Ngãi có lời giải đúng. *(Việt Hải)*

---

### Bài T2/464
*Cho $\triangle ABC$ vuông tại $A$, đường cao $AH$, $AB < AC$. Trên cạnh $AC$ lấy điểm $D$ sao cho $AD = AB$. Gọi $I$ là trung điểm của $BD$. Chứng minh rằng $\widehat{BIH} = \widehat{ACB}$.*

**Lời giải.** Kẻ $DE \perp BC$ tại $E$, $DF \perp AH$ tại $F$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/468/figures/giai-t2-464.svg' | relative_url }}" alt="Hình vẽ giải Bài T2/464">
</figure>

Vì $AI$ và $EI$ là các đường trung tuyến ứng với cạnh huyền của các tam giác vuông $ABD$ và $EBD$ nên $AI = EI = \dfrac{BD}{2}$.

Ta có $\triangle ABH = \triangle DAF$ (cạnh huyền, góc nhọn) $\Rightarrow AH = DF$. $(1)$

$\triangle HED = \triangle DFH$ (cạnh huyền, góc nhọn) $\Rightarrow HE = DF$. $(2)$

Từ $(1)$ và $(2)$ suy ra $AH = HE$.

Từ đó $\triangle IHA = \triangle IHE$ (c.c.c) $\Rightarrow \widehat{IHA} = \widehat{IHE} = 90^\circ : 2 = 45^\circ$.

Ta có $\widehat{BIH} + \widehat{IBH} = \widehat{IHE} = 45^\circ$; $\widehat{ADF} + \widehat{FDI} = \widehat{ADI} = 45^\circ$ (do $\triangle ABD$ vuông cân) mà $\widehat{IBH} = \widehat{FDI}$ (so le trong) $\Rightarrow \widehat{BIH} = \widehat{ADF}$.

Lại có $\widehat{ADF} = \widehat{ACB}$ (đồng vị), suy ra $\widehat{BIH} = \widehat{ACB}$ (đpcm). $\square$

*Nhận xét.* Bài toán không khó và có nhiều cách giải. Ngoài cách giải trên đây các bạn có thể chứng minh trực tiếp $\widehat{BIH} = \widehat{BAH}$ rồi suy ra ngay $\widehat{BIH} = \widehat{ACB}$. Nhiều bạn ở Vĩnh Phúc, Phú Thọ, Nghệ An, Hà Tĩnh, Quảng Ngãi, TP. Hồ Chí Minh có lời giải ngắn gọn, chính xác. *(Nguyễn Xuân Bình)*

---

### Bài T3/463
*Có thể lát kín một cái sân hình vuông cạnh $3{,}5\text{ m}$ bằng những viên gạch hình chữ nhật kích thước $25\text{ cm} \times 100\text{ cm}$ mà không cắt gạch được hay không?*

**Lời giải.** Ta sẽ chứng minh không thể lát được sân theo yêu cầu. Thật vậy:

Trước hết ta vẽ hình cái sân và chia nó thành các ô vuông đơn vị có cạnh bằng $25\text{ cm}$ (gọi tắt là ô), ta được tất cả $14 \times 14 = 196$ ô.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/468/figures/giai-t3-463.svg' | relative_url }}" alt="Hình vẽ giải Bài T3/463 — Bảng 14 x 14 tô màu theo đường chéo">
</figure>

Sau đó tô màu các ô theo đường chéo như trong hình vẽ, các ô còn lại để trắng. Ta nhận thấy, để lát gạch không phải cắt thì hiển nhiên mỗi viên gạch phải đặt trọn trong $4$ ô kề nhau.

Như vậy, khi lát một viên gạch hình chữ nhật có kích thước $25\text{ cm} \times 100\text{ cm}$ vào một vị trí $4$ ô kề nhau bất kì trong sân thì viên gạch đó đều chiếm $1$ ô màu và $3$ ô trắng. Do đó để lát kín được sân mà không cắt gạch số ô trắng phải gấp ba lần số ô màu. Ta dễ dàng kiểm chứng điều kiện này không được thỏa mãn. $\square$

*Nhận xét.* Bài toán không khó, tuy nhiên một vài bạn suy nghĩ quá đơn giản nên đã lập luận sai, thậm chí kết luận là "có thực hiện được" (bạn ấy không chỉ ra cách thực hiện). Nhiều bạn ở Kon Tum, Vĩnh Phúc, Thanh Hóa, Hải Dương, Hà Nội, Nghệ An có lời giải tốt nhất. *(Nguyễn Anh Quân)*

---

### Bài T4/464
*Dựng tam giác $ABC$ biết ba đường thẳng $d_a, d_b, d_c$ chứa ba đường trung trực của tam giác (giả thiết ba đường này đồng quy tại $O$) và biết độ dài đoạn $AH$, ở đây $H$ là trực tâm của tam giác $ABC$.*

**Lời giải.** Gọi $D, E, F$ theo thứ tự là trung điểm của $BC, CA, AB$; $K$ là điểm đối xứng với $A$ qua $O$. Khi đó dễ thấy $BHCK$ là hình bình hành, nên $D$ là trung điểm của $HK$. Từ đó suy ra $OD = \dfrac{1}{2}AH$. Vậy ta dựng được điểm $D$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/468/figures/giai-t4-464.svg' | relative_url }}" alt="Hình vẽ giải Bài T4/464">
</figure>

Mặt khác, dễ thấy $O$ là trực tâm tam giác $DEF$, từ điểm $D$, ta dựng được các đường thẳng $DE, DF$, từ đó xác định được $E, F$.

Từ $D, E, F$ kẻ các đường tương ứng vuông góc với $d_a, d_b, d_c$, ta xác định được tam giác $ABC$.

*Nhận xét.* Vì có hai vị trí của điểm $D$ nên bài toán có hai nghiệm hình. $\square$

*Tuyên dương:* Các bạn ở Nghệ An, Phú Thọ, Hà Nội, Thanh Hóa, Kon Tum có lời giải tốt. *(Nguyễn Thanh Hồng)*

---

### Bài T5/464
*Giải phương trình:*

$$2010 - \sqrt[3]{6 + \sqrt[3]{6 + \sqrt[3]{2016 - x}}} = x.$$

**Lời giải.** *Cách 1.* Đặt $y = 2010 - x$ thì phương trình đã cho trở thành $\sqrt[3]{6 + \sqrt[3]{6 + \sqrt[3]{6 + y}}} = y$.

Đặt $t = \sqrt[3]{6 + y};\; z = \sqrt[3]{6 + t}$, ta được hệ phương trình

$$\begin{cases} y^3 = z + 6 \\ z^3 = t + 6 \\ t^3 = y + 6. \end{cases} \quad (*)$$

Không giảm tổng quát, giả sử $y = \max\{y, z, t\}$.

- Nếu $y \ge z \ge t$ thì $y^3 \ge z^3 \ge t^3$. Kết hợp với $(*)$ ta có $z + 6 \ge t + 6 \ge y + 6 \Leftrightarrow z \ge t \ge y$. Suy ra $y = z = t$.
- Nếu $y \ge t \ge z$ thì $y^3 \ge t^3 \ge z^3$. Kết hợp với hệ $(*)$ ta có $z + 6 \ge y + 6 \ge t + 6 \Leftrightarrow z \ge y \ge t$. Suy ra $y = z = t$.

Vì vậy luôn có $y = z = t$, nên hệ $(*)$ trở thành phương trình $y^3 = y + 6 \Leftrightarrow y^3 - y - 6 = 0 \Leftrightarrow (y - 2)(y^2 + 2y + 3) = 0 \Leftrightarrow y = 2$ (do $y^2 + 2y + 3 = (y + 1)^2 + 2 > 0$ với mọi số thực $y$).

Do đó $x = 2010 - y = 2008$. Vậy phương trình đã cho có nghiệm duy nhất $x = 2008$.

*Cách 2.* Nhận thấy với $a > 0$ thì $a(a^2 + 6a + 11) > 0 \Leftrightarrow (a + 2)^3 > a + 8 \Leftrightarrow a + 2 > \sqrt[3]{6 + a + 2}$.

Tương tự, với $a < 0$ thì $a + 2 < \sqrt[3]{6 + a + 2}$.

Đặt $2008 - x = y$ thì phương trình đã cho trở thành

$$y + 2 = \sqrt[3]{6 + \sqrt[3]{6 + \sqrt[3]{6 + y + 2}}}. \quad (1)$$

- Nếu $y > 0$, theo nhận xét ta có

$$y + 2 > \sqrt[3]{6 + y + 2} > \sqrt[3]{6 + \sqrt[3]{6 + y + 2}} > \sqrt[3]{6 + \sqrt[3]{6 + \sqrt[3]{6 + y + 2}}}. \quad (2)$$

$(1)$ và $(2)$ mâu thuẫn với nhau.

- Nếu $y < 0$, theo nhận xét ta có

$$y + 2 < \sqrt[3]{6 + y + 2} < \sqrt[3]{6 + \sqrt[3]{6 + y + 2}} < \sqrt[3]{6 + \sqrt[3]{6 + \sqrt[3]{6 + y + 2}}}. \quad (3)$$

$(1)$ và $(3)$ mâu thuẫn với nhau.

- Xét khi $y = 0$ thì nghiệm đúng $(1)$. Suy ra $x = 2008$ nghiệm đúng phương trình đã cho.

*Nhận xét.* Các bạn tham gia đều giải theo cách tương tự theo hai cách trên. Có nhiều bạn chỉ đưa ra nhận xét $(2)$ và $(3)$ nhưng không chứng minh. Tuyên dương các bạn ở Hà Nội, Phú Thọ, Nghệ An, Phú Yên có lời giải tốt. *(Phạm Thị Bạch Ngọc)*

---

### Bài T6/464
*Giải hệ phương trình*

$$\begin{cases} \dfrac{12y}{x} = 3 + x - 2\sqrt{4y - x} & (1) \\ \sqrt{y + 3} + y = x^2 - x - 3. & (2) \end{cases}$$

**Lời giải.** ĐK: $\begin{cases} x \neq 0 \\ 4y - x \ge 0 \\ y \ge -3. \end{cases}$

Biến đổi phương trình $(1)$:

$$(1) \Leftrightarrow 12y = 3x + x^2 - 2x\sqrt{4y - x}$$

$$\Leftrightarrow 3(4y - x) + 2x\sqrt{4y - x} - x^2 = 0$$

$$\Leftrightarrow \left(3\sqrt{4y - x} - x\right)\left(\sqrt{4y - x} + x\right) = 0$$

$$\Leftrightarrow \left[\begin{array}{l} x = 3\sqrt{4y - x} \\ x = -\sqrt{4y - x}. \end{array}\right.$$

Biến đổi phương trình $(2)$:

$$(2) \Leftrightarrow x^2 - (y + 3) - (x + \sqrt{y + 3}) = 0$$

$$\Leftrightarrow (x + \sqrt{y + 3})(x - \sqrt{y + 3} - 1) = 0$$

$$\Leftrightarrow \left[\begin{array}{l} x = -\sqrt{y + 3} \\ x = \sqrt{y + 3} + 1. \end{array}\right.$$

Ta có các trường hợp:

- **TH1.** $\begin{cases} x = 3\sqrt{4y - x} \ge 0 \\ x = -\sqrt{y + 3} \le 0 \end{cases}$ (loại).
- **TH2.** $\begin{cases} x = 3\sqrt{4y - x} \ge 0 \\ x = \sqrt{y + 3} + 1 \ge 0 \end{cases} \Leftrightarrow \begin{cases} x^2 = 9(4y - x) \\ y = (x - 1)^2 - 3. \end{cases}$

Thay $y$ từ phương trình thứ $2$ vào phương trình thứ nhất và rút gọn, ta được:

$$35x^2 - 81x - 72 = 0 \Leftrightarrow \left[\begin{array}{l} x = 3 \\ x = -\dfrac{24}{35}. \end{array}\right.$$

Vì $x \ge 0$, suy ra: $x = 3 \Rightarrow y = 1$.

- **TH3.** $\begin{cases} x = -\sqrt{4y - x} \le 0 \\ x = -\sqrt{y + 3} \le 0 \end{cases} \Leftrightarrow \begin{cases} 4y = x^2 + x \\ y = x^2 - 3. \end{cases}$

Suy ra $3x^2 - x - 12 = 0 \Leftrightarrow \left[\begin{array}{l} x = \dfrac{1 + \sqrt{145}}{6} \\ x = \dfrac{1 - \sqrt{145}}{6}. \end{array}\right.$

Vì $x < 0$, ta được: $x = \dfrac{1 - \sqrt{145}}{6} \Rightarrow y = \dfrac{19 - \sqrt{145}}{18}$.

- **TH4.** $\begin{cases} x = -\sqrt{4y - x} \Rightarrow x \le 0 \\ x = \sqrt{y + 3} + 1 \Rightarrow x \ge 1 \end{cases}$ (loại).

Vậy hệ phương trình đã cho có hai nghiệm là: $(x; y) = (3; 1)$ và $(x; y) = \left(\dfrac{1 - \sqrt{145}}{6}; \dfrac{19 - \sqrt{145}}{18}\right)$. $\square$

*Nhận xét.* Đây là bài toán không khó nên nhiều bạn gửi bài giải. Số đông các bạn làm theo cách trên. Các bạn ở Hà Tĩnh, Bắc Ninh, Kon Tum, Thanh Hóa, Phú Yên có bài giải tốt. *(Nguyễn Anh Dũng)*

---

### Bài T7/464
*Cho $x, y, z$ là các số thực thỏa mãn $x^2 + y^2 + z^2 = 8$. Tìm giá trị lớn nhất và nhỏ nhất của biểu thức sau*

$$H = |x^3 - y^3| + |y^3 - z^3| + |z^3 - x^3|.$$

**Lời giải.**

- Do $|x^3 - y^3| \ge 0,\; |y^3 - z^3| \ge 0,\; |z^3 - x^3| \ge 0$ nên $H \ge 0$,

$$H = 0 \Leftrightarrow \begin{cases} x = y = z \\ x^2 + y^2 + z^2 = 8 \end{cases} \Leftrightarrow x = y = z = \frac{2\sqrt{6}}{3} \text{ hoặc } x = y = z = -\frac{2\sqrt{6}}{3}.$$

Vậy $\min H = 0$.

- Do vai trò $x, y, z$ là như nhau nên ta có thể giả sử $x \ge y \ge z$. Khi đó

$$H = x^3 - y^3 + y^3 - z^3 - z^3 + x^3 = 2(x^3 - z^3)$$

$$\Rightarrow H^2 = 4(x^3 - z^3)^2 = 4(x - z)^2(x^2 + xz + z^2)^2$$

$$= 4(x^2 - 2xz + z^2)(x^2 + xz + z^2)(x^2 + xz + z^2)$$

$$\le 4\left(\frac{x^2 - 2xz + z^2 + x^2 + xz + z^2 + x^2 + xz + z^2}{3}\right)^3$$

$$= 4\cdot (x^2 + z^2)^3 \le 4\cdot (x^2 + y^2 + z^2)^3 = 4 \cdot 8^3.$$

$$\Rightarrow H \le \sqrt{4 \cdot 8^3} = 32\sqrt{2}.$$

$$H = 32\sqrt{2} \Leftrightarrow \begin{cases} x^2 + y^2 + z^2 = 8 \\ x \ge y \ge z;\; y = 0 \\ x^2 - 2xz + z^2 = x^2 + xz + z^2 \end{cases} \Leftrightarrow \begin{cases} x = 2\sqrt{2} \\ y = z = 0 \end{cases} \text{ hoặc } \begin{cases} x = y = 0 \\ z = -2\sqrt{2}. \end{cases}$$

Vậy $\max H = 32\sqrt{2}$. $\square$

*Nhận xét.* 1) Có thể áp dụng tính chất của giá trị tuyệt đối để tìm $\max H$ như sau: Vì $|a - b| \le |a| + |b|$ nên $H \le 2(|x|^3 + |y|^3 + |z|^3)$. Mặt khác từ $x^2 + y^2 + z^2 = 8$ suy ra $|x| \le 2\sqrt{2},\; |y| \le 2\sqrt{2},\; |z| \le 2\sqrt{2}$. Do đó: $|x|^3 \le 2\sqrt{2}x^2,\; |y|^3 \le 2\sqrt{2}y^2,\; |z|^3 \le 2\sqrt{2}z^2$. Vậy $H \le 4\sqrt{2}(x^2 + y^2 + z^2) = 32\sqrt{2}$. Đẳng thức xảy ra khi $(x; y; z) = (2\sqrt{2}; 0; 0)$ hoặc $(x; y; z) = (-2\sqrt{2}; 0; 0)$ và các hoán vị.

2) Ngoài hai cách giải trên, một số bạn sử dụng những phương pháp khác như phương pháp hàm số, phương pháp lượng giác,... cũng tìm ra $\max H$. Nhiều bạn trên cả nước có lời giải ngắn gọn. *(Trần Hữu Nam)*

---

### Bài T8/464
*Cho tam giác $ABC$ nhọn có tâm đường tròn ngoại tiếp là $O$. $P$ là điểm bất kỳ trên đường tròn ngoại tiếp tam giác $OBC$ và $P$ nằm trong tam giác $ABC$ ($P$ khác $B, C$). Phân giác của góc $\widehat{CPA}$ cắt $CA$ tại $E$, phân giác của góc $\widehat{APB}$ cắt $AB$ tại $F$. Gọi $I, L, K$ lần lượt là tâm đường tròn nội tiếp các tam giác $PEF, PCA, PAB$. Chứng minh rằng $I, K, L$ thẳng hàng.*

**Lời giải.** *(Theo đa số các bạn).* Vì $P$ nằm trên đường tròn ngoại tiếp $\triangle BOC$ và $P$ nằm trong $\triangle ABC$, nên $\widehat{BPC} = \widehat{BOC} = 2\widehat{BAC}$ ($\triangle ABC$ nhọn).

Từ đó

$$\widehat{EPF} = \widehat{EPA} + \widehat{FPA} = \frac{1}{2}\left(\widehat{APC} + \widehat{APB}\right) = \frac{1}{2}\left(360^\circ - \widehat{BPC}\right) = \frac{1}{2}\left(360^\circ - 2\widehat{BAC}\right) = 180^\circ - \widehat{BAC}.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/468/figures/giai-t8-464.svg' | relative_url }}" alt="Hình vẽ giải Bài T8/464">
</figure>

Do đó bốn điểm $A, E, P, F$ cùng nằm trên đường tròn $(\omega)$. Gọi $H, G$ theo thứ tự là điểm chính giữa các cung nhỏ $\overparen{PF}$ và $\overparen{PE}$ của $(\omega)$ thì rõ ràng $AH$ cắt $FP$ tại $K$ là tâm đường tròn nội tiếp $\triangle PAB$; $AG$ cắt $PE$ tại $L$ là tâm đường tròn nội tiếp $\triangle PAC$; $FG$ và $EH$ cắt nhau tại $I$ là tâm đường tròn nội tiếp $\triangle PEF$. Từ đây, áp dụng định lý Pascal cho $6$ điểm $\begin{pmatrix} F & A & E \\ H & P & G \end{pmatrix}$ ta suy ra ba điểm $I, K, L$ thẳng hàng (đpcm). $\square$

*Nhận xét.* Một số bạn sử dụng định lý Menelaus kết hợp với định lý Ptolemy cũng cho lời giải đúng. Nhiều bạn ở Hà Nội, Vĩnh Phúc, Hà Nam, Thanh Hóa, Nghệ An, Vĩnh Long có lời giải gọn. *(Hồ Quang Vinh)*

---

### Bài T9/464
*Tìm các số nguyên dương $x, y$ sao cho $x^3 + y^3 = x^2 + 12xy + y^2$.*

**Lời giải.** *(Của bạn Phùng Văn Nam, 10A1, THPT chuyên Vĩnh Phúc).* Đặt $d = (x, y)$, $x = ad,\; y = bd$ với $(a, b) = 1$, $a, b \in \mathbb{N}^*$.

Ta có

$$x^3 + y^3 = x^2 + 12xy + y^2 \Leftrightarrow d^3(a^3 + b^3) = d^2(a^2 + 12ab + b^2)$$

$$\Leftrightarrow d(a + b)(a^2 - ab + b^2) = a^2 + 12ab + b^2$$

$$\Leftrightarrow (da + db - 1)(a^2 - ab + b^2) = 13ab. \quad (1)$$

Đặt $k = da + db - 1$ ta có $ka^2 - kab + kb^2 = 13ab \Rightarrow \begin{cases} ka^2 \;\vdots\; b \Rightarrow k \;\vdots\; b \\ kb^2 \;\vdots\; a \Rightarrow k \;\vdots\; a \end{cases} \Rightarrow k \;\vdots\; ab$ (do $(a, b) = 1$).

Đặt $k = mab$, ta có $m(a^2 - ab + b^2) = 13 \Rightarrow a^2 - ab + b^2 \mid 13 \Rightarrow \left[\begin{array}{l} a^2 - ab + b^2 = 1 \\ a^2 - ab + b^2 = 13. \end{array}\right.$

- Nếu $a^2 - ab + b^2 = 1 \Leftrightarrow (a - b)^2 = 1 - ab \ge 0$. Vậy suy ra $a = b = 1$. Thay vào $(1)$ ta được $d = 7$. Vậy $x = y = 7$.
- Nếu $a^2 - ab + b^2 = 13$. Giả sử $x \ge y \Rightarrow a \ge b$. Khi đó $13 = a^2 - ab + b^2 \ge ab \ge b^2 \Rightarrow b \in \{1, 2, 3\}$.
  - Nếu $b = 1$ thì $a^2 - a - 12 = 0 \Rightarrow a = 4$.
  - Nếu $b = 2$ thì $a^2 - 2a - 9 = 0 \Rightarrow a \notin \mathbb{N}^*$, loại.
  - Nếu $b = 3$ thì $a^2 - 3a - 4 = 0 \Rightarrow a = 4$.
  - Với $b = 1, a = 4$, thay vào $(1)$ ta được $5d - 1 = 4 \Rightarrow d = 1$. Vậy $x = 4, y = 1$.
  - Với $b = 3, a = 4$, thay vào $(1)$ ta được $7d = 13$, loại.

Vậy tất cả các cặp số $(x; y)$ cần tìm là $(7; 7),\; (4; 1),\; (1; 4)$. $\square$

*Nhận xét.* Bài này được nhiều bạn tham gia giải. Đa số các bạn cho lời giải đúng và đầy đủ với nhiều cách giải khác nhau. *(Đặng Hùng Thắng)*

---

### Bài T10/464
*Cho $n$ số thực $a_1, a_2, \dots, a_n$ ($n > 3$) thỏa mãn điều kiện: $a_1 + a_2 + \dots + a_n \ge n$ và $a_1^2 + a_2^2 + \dots + a_n^2 \ge n^2$. Chứng minh rằng: $\max(a_1, a_2, \dots, a_n) \ge 2$.*

**Lời giải.** *(Theo đa số các bạn).* Giả sử $\max\{a_1, a_2, \dots, a_n\} < 2$. Đặt $2 - a_k = x_k$ thì $x_k > 0,\; k = 1, 2, \dots, n$. Khi đó

$$\sum_{k=1}^n a_k = \sum_{k=1}^n (2 - x_k) \ge n \Leftrightarrow 2n - \sum_{k=1}^n x_k \ge n \Leftrightarrow \sum_{k=1}^n x_k \le n.$$

Vậy nên

$$n^2 \le \sum_{k=1}^n a_k^2 = \sum_{k=1}^n (2 - x_k)^2 = 4n - 4\sum_{k=1}^n x_k + \sum_{k=1}^n x_k^2$$

$$< 4n - 4\sum_{k=1}^n x_k + \left(\sum_{k=1}^n x_k\right)^2 \le 4n - 4\sum_{k=1}^n x_k + n\sum_{k=1}^n x_k$$

$$\Leftrightarrow (n - 4)\left(n - \sum_{k=1}^n x_k\right) < 0.$$

Điều này là vô lý vì $n - 4 \ge 0$ và $n - \displaystyle\sum_{k=1}^n x_k \ge 0$.

Vậy $\max\{a_1, a_2, \dots, a_n\} \ge 2$. $\square$

*Nhận xét.* Đây là bài toán lấy từ đề thi Olympic Mỹ năm 1999. Nhiều bạn trên cả nước có lời giải đúng. *(Nguyễn Văn Mậu)*

---

### Bài T11/464
*Cho dãy số thực $(a_n)$: $\begin{cases} a_1 \ge 0 \\ a_{n+1} = 10^n a_n^2,\; n \ge 1. \end{cases}$ Tìm các giá trị của $a_1$ để $\lim a_n = 0$.*

**Lời giải.** Nếu $a_1 = 0$ ta thấy ngay $a_n = 0,\; \forall n \ge 1$, nên $\lim\limits_{n \to +\infty} a_n = 0$.

Xét trường hợp $a_1 > 0$. Chứng minh bằng quy nạp theo $n$ ta có $a_n > 0,\; \forall n \ge 1$.

Đặt $x_n = \lg a_n$ (logarit cơ số $10$).

Rõ ràng $a_{n+1} = 10^n \cdot a_n^2,\; \forall n \ge 1 \Rightarrow x_{n+1} = n + 2x_n \Rightarrow x_{n+1} + n + 2 = 2(x_n + (n + 1))$.

Do đó

$$x_n + (n + 1) = 2(x_{n-1} + n) = 2^2(x_{n-2} + n - 1) = \dots = 2^{n-1}(x_1 + 2)$$

$$\Rightarrow x_n = 2^{n-1}(x_1 + 2) - n - 1, \quad \forall n \ge 1.$$

Ta có $\lim\limits_{n \to +\infty} a_n = 0 \Leftrightarrow \lim\limits_{n \to +\infty} x_n = -\infty$.

- Nếu $x_1 + 2 \le 0 \Leftrightarrow x_1 \le -2 \Leftrightarrow 0 < a_1 \le \dfrac{1}{100}$ thì $x_n \le -n - 1$ và hệ quả $\lim\limits_{n \to +\infty} x_n = -\infty$.
- Nếu $x_1 + 2 > 0$ ta có

$$x_n = 2^{n-1}(x_1 + 2) - n - 1 = (n + 1)\left(\frac{2^{n-1}}{n + 1}(x_1 + 2) - 1\right) \to +\infty \text{ khi } n \to +\infty$$

vì $\dfrac{2^{n-1}}{n + 1} = \dfrac{C_{n-1}^0 + C_{n-1}^1 + \dots + C_{n-1}^{n-1}}{n + 1} \ge \dfrac{C_{n-1}^2}{n + 1} = \dfrac{(n - 1)(n - 2)}{2(n + 1)} \to +\infty$ khi $n \to +\infty$.

Như vậy $\lim\limits_{n \to +\infty} x_n = -\infty \Leftrightarrow x_1 + 2 \le 0 \Leftrightarrow 0 < a_1 \le \dfrac{1}{100}$.

Do đó các giá trị $a_1$ cần tìm là $0 \le a_1 \le \dfrac{1}{100}$ *(lưu ý: trong bài in có ghi $0 < a_1 \le \frac{1}{100}$ ở dòng kết luận cuối sau khi đã xét riêng $a_1 = 0$ ở đầu lời giải)*. $\square$

*Nhận xét.* Đây là bài toán giới hạn dãy số dạng cơ bản. Nhiều bạn ở Bắc Ninh, Hà Nội, Nam Định, Thái Bình, Thanh Hóa, Phú Yên, Long An có lời giải tốt. *(Nguyễn Minh Đức)*

---

### Bài T12/464
*Cho tam giác nhọn $ABC$. Gọi $E, F$ lần lượt là hình chiếu của $B, C$ trên $AC, AB$; $I, J$ lần lượt là tâm đường tròn bàng tiếp các góc $F, E$ của các tam giác $AFC, AEB$; $BJ$ cắt $CI$ tại $K$. Lấy điểm $Q$ trên đường tròn ngoại tiếp tam giác $BKC$ sao cho $\widehat{AQK} = 90^\circ$. Chứng minh rằng $AQ, BI, CJ$ đồng quy.*

**Lời giải.** Ta cần có ba bổ đề.

- **Bổ đề 1.** Nếu $I_a$ là tâm đường tròn bàng tiếp góc $A$ của tam giác $ABC$ thì $\widehat{BI_aC} = 90^\circ - \dfrac{1}{2}\widehat{BAC}$.
- **Bổ đề 2.** Nếu điểm $O$ thuộc tam giác $ABC$ và $BO, CO$ theo thứ tự cắt $AC, AB$ tại $E, F$ thì trung điểm của $BC, EF, AO$ cùng thuộc một đường thẳng.
- **Bổ đề 3.** Cho hai đường tròn $(O_1), (O_2)$ cắt nhau tại $A, B$ và các đường thẳng $m, n$ cùng đi qua $B$. $M_1, M_2$ theo thứ tự là giao điểm thứ hai của $m$ và $(O_1), (O_2)$. $N_1, N_2$ theo thứ tự là giao điểm thứ hai của $n$ và $(O_1), (O_2)$. Khi đó các tam giác $AM_1M_2, AN_1N_2$ đồng dạng.

Các bạn tự chứng minh các bổ đề trên.

Trở lại giải bài T12/464. Gọi $H$ là giao điểm của $BI$ và $CJ$; $M, N, P$ theo thứ tự là trung điểm của $BC, IJ, KH$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/468/figures/giai-t12-464.svg' | relative_url }}" alt="Hình vẽ giải Bài T12/464">
</figure>

Vì $\widehat{AFC} = 90^\circ = \widehat{AEB}$ và $I, J$ theo thứ tự là tâm đường tròn bàng tiếp các góc $F, E$ của các tam giác $AFC, AEB$ nên, theo bổ đề 1, $\widehat{KIJ} = 45^\circ = \widehat{KJI}$. Do đó $\widehat{BKC} = \widehat{IKJ} = 90^\circ$.

Điều đó có nghĩa là $M, N$ thứ tự là tâm đường tròn ngoại tiếp các tam giác $BKC, IKJ$. Đương nhiên $P$ là tâm đường tròn đường kính $KH$. Theo bổ đề 2, $M, N, P$ thẳng hàng.

Vậy đường tròn ngoại tiếp các tam giác $BKC, IKJ$ và đường tròn đường kính $KH$ cùng đi qua một điểm khác $K$, kí hiệu là $Q'$.

Từ đó, chú ý rằng $\widehat{KIJ} = 45^\circ = \widehat{KJI}$, suy ra $Q'K$ là phân giác ngoài của tam giác $Q'IJ$. $(1)$

Vì $I, J$ theo thứ tự là tâm đường tròn bàng tiếp các góc $F, E$ của các tam giác $AFC, AEB$ nên $\widehat{JAB} = \widehat{IAC}$. Kết hợp với $\widehat{KIJ} = 45^\circ = \widehat{KJI}$, suy ra các tam giác $ABJ, ACI$ đồng dạng.

Theo bổ đề 3, các tam giác $Q'BJ, Q'CI$ đồng dạng. Vậy $\dfrac{AJ}{AI} = \dfrac{BJ}{CI} = \dfrac{Q'J}{Q'I}$. Do đó $Q'A$ là phân giác trong của tam giác $Q'IJ$. $(2)$

Từ $(1)$ và $(2)$ suy ra $\widehat{AQ'K} = 90^\circ$. Kết hợp với $Q'$ thuộc đường tròn ngoại tiếp tam giác $BKC$, suy ra $Q'$ trùng $Q$.

Do đó $\widehat{HQK} = \widehat{HQ'K} = 90^\circ = \widehat{AQK}$. Điều đó có nghĩa là $H$ thuộc $AQ$.

Vậy $AQ, BI, CJ$ đồng quy (tại $H$). $\square$

*Nhận xét.* Bài toán này không khó nhưng chỉ có $7$ bạn tham gia giải (ở Hà Nội, Thanh Hóa, Nghệ An, Long An). *(Nguyễn Minh Hà)*

---

### Bài L1/464
*Một thiên thạch có khối lượng $1600\text{ kg}$ chuyển động quanh Trái Đất theo quỹ đạo tròn ở độ cao $4200\text{ km}$ so với Mặt Đất. Thiên thạch đó bất ngờ va chạm trực diện với một thiên thạch khác bé hơn nhiều và bị mất $2{,}0\%$ động năng, nhưng không bị lệch hướng chuyển động và giữ nguyên khối lượng.*

*1) Mô tả hình dạng quỹ đạo thiên thạch sau va chạm.*

*2) Tìm khoảng cách ngắn nhất của quỹ đạo thiên thạch sau va chạm so với mặt đất.*

*Nhận xét. Cho biết bán kính Trái Đất là $6400\text{ km}$.*

**Lời giải.**

1) Để ban đầu thiên thạch lớn chuyển động tròn thì cơ năng $E < 0$, như vậy sau va chạm ta vẫn có $E < 0$. Sau khi mất $2\%$ động năng, thiên thạch lớn sẽ chuyển động trên quỹ đạo elip.

2) Ta có: $\dfrac{mv^2}{2} = \dfrac{GmM}{r}$ *(lưu ý: vận tốc quỹ đạo tròn $v^2 = \frac{GM}{r}$)*, suy ra động năng của thiên thạch lớn trước va chạm bằng $\dfrac{GmM}{2r}$. Thế năng của thiên thạch lớn không thay đổi trong quá trình va chạm và vẫn bằng $-\dfrac{GmM}{r}$, còn động năng mất $2\%$ và chỉ còn bằng: $0{,}98\dfrac{GmM}{2r}$.

Cơ năng tổng cộng của thiên thạch sau va chạm:

$$E = 0{,}98\frac{GmM}{2r} + \left(-\frac{GmM}{r}\right) = -0{,}51\frac{GmM}{r}. \quad (1)$$

Kí hiệu $a$ là bán trục lớn của quỹ đạo elip của thiên thạch sau va chạm, ta có:

$$E' = -\frac{GmM}{2a}. \quad (2)$$

Từ $(1)$ và $(2)$ ta có:

$$2a = \frac{r}{0{,}51} = \frac{6400 + 4200}{0{,}51} \approx 2{,}08 \cdot 10^4\text{ km}. \quad (3)$$

Sau khi va chạm, vận tốc thiên thạch lớn vẫn vuông góc với bán kính từ tâm Trái Đất nên ở điểm viễn địa của quỹ đạo elip, khoảng cách đến tâm Trái Đất là $6400 + 4200 = 10600\text{ km}$, và khoảng cách của cận điểm tới tâm Trái Đất là

$$r_{\min} = 20800 - 10600 = 10200\text{ km}.$$

Do đó, khoảng cách cực tiểu giữa thiên thạch và mặt đất sau va chạm là $10200 - 6400 = 3800\text{ km}$.

Ta thấy kết quả này không phụ thuộc vào khối lượng thiên thạch. $\square$ *(Nguyễn Xuân Quang)*

---

### Bài L2/464
*Cho mạch điện có sơ đồ như hình dưới. $X, Y$ là hai hộp linh kiện, mỗi hộp chỉ chứa $2$ trong số $3$ linh kiện mắc nối tiếp gồm: điện trở thuần, cuộn cảm thuần, tụ điện. Biết ampe kế có điện trở rất nhỏ, vôn kế có điện trở rất lớn. Ban đầu mắc $2$ điểm $A, M$ vào hai cực của một nguồn không đổi thì $V_1$ chỉ $45\text{ V}$, ampe kế chỉ $1{,}5\text{ A}$. Sau đó mắc $A, B$ vào nguồn xoay chiều có điện áp $U_{AB} = 120\sin 100\pi t\text{ (V)}$ thì ampe kế chỉ $1\text{ A}$, hai vôn kế chỉ cùng một giá trị và $U_{AM}$ lệch pha góc $\dfrac{\pi}{2}$ so với $U_{MB}$.*

*a) Hỏi hộp $X, Y$ chứa các linh kiện nào, tính trị số của chúng? Viết biểu thức của cường độ dòng điện.*

*b) Thay tụ $C$ trong mạch bằng tụ $C'$ thì số chỉ $V_2$ lớn nhất. Tính $C'$ và $U_{2\max}$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/468/figures/giai-l2-464-circuit.svg' | relative_url }}" alt="Sơ đồ mạch điện Bài L2/464">
</figure>

**Lời giải.**

**a)** Khi mắc hai đầu của $AM$ với nguồn điện không đổi, ampe kế chỉ giá trị khác không nên hộp $X$ không thể chứa tụ điện, do đó trong hộp $X$ chỉ có thể chứa điện trở thuần $R_1$ và cuộn cảm thuần.

Theo đề bài ta có: $R_1 = \dfrac{45}{1{,}5} = 30\text{ }(\Omega)$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/468/figures/giai-l2-464-phasor.svg' | relative_url }}" alt="Giản đồ vectơ Bài L2/464">
</figure>

Khi mắc vào $A, B$ một điện áp xoay chiều thì $\vec{U}_{AM}$ vuông pha so với $\vec{U}_{MB}$. Do vậy trong $Y$ chứa tụ điện $C$ và điện trở thuần $R_2$.

Vì $I = 1\text{ A}$, $U_{AB} = 60\sqrt{2}\text{ (V)}$ $\Rightarrow U_{AM} = U_{MB} = 60\text{ V}$; $U_{R1} = IR_1 = 30\text{ (V)}$

$$\Rightarrow \cos\varphi_1 = \frac{U_{R1}}{U_{AM}} \Rightarrow \varphi_1 = 60^\circ,\; \varphi_2 = -30^\circ.$$

$$U_L = U_{AM}\cdot\sin\varphi_1 = 30\sqrt{3}\text{ (V)}$$

$$Z_L = \frac{U_L}{I} = 30\sqrt{3}\text{ }\Omega \Rightarrow L = \frac{Z_L}{\omega} = 0{,}165\text{ (H)}$$

$$U_{R2} = U_{MB}\cdot\cos\varphi_2 = 30\sqrt{3}\text{ (V)} \Rightarrow R_2 = \frac{U_{R2}}{I} = 30\sqrt{3}\text{ }(\Omega)$$

$$\tan|\varphi_2| = \frac{U_C}{U_{R2}} \Rightarrow U_C = 30\text{ V},\; Z_C = 30\text{ }(\Omega) \Rightarrow C = \frac{1}{3\pi}\cdot 10^{-4}\text{ (F)}.$$

$U_{AB}$ sớm pha so với $i$ một góc $60^\circ - 45^\circ = 15^\circ$.

Suy ra: $i = \sqrt{2}\sin\left(100\pi t - \dfrac{\pi}{12}\right)\text{ (A)}$.

**b)** Khi thay tụ $C$ bằng tụ $C'$. Ta có: $U_2 = I\sqrt{R_2^2 + Z_c'^2}$. Đặt $Z_c' = x$.

$$\Rightarrow U_2 = I\sqrt{R_2^2 + x^2} = \frac{U_{AB}\sqrt{R_2^2 + x^2}}{\sqrt{(R_1 + R_2)^2 + (Z_L - x)^2}} = \frac{U_{AB}\sqrt{R_2^2 + x^2}}{\sqrt{R_1^2 + R_2^2 + 2R_1R_2 + Z_L^2 + x^2 - 2Z_Lx}}.$$

Đặt $a = R_1^2 + 2R_1R_2 + Z_L^2;\; b = 2Z_L;\; c = R_2^2$. Ta có:

$$U_2 = \frac{U_{AB}}{\sqrt{1 + \dfrac{a - bx}{c + x^2}}}.$$

$U_2$ đạt giá trị cực đại (max) khi mẫu số cực tiểu (min) $\Leftrightarrow \left(\dfrac{a - bx}{c + x^2}\right) = f(x)$ min.

$f'(x) = 0 \Leftrightarrow x = \dfrac{a + \sqrt{a^2 + b^2c}}{b}$ (xét $x > 0$).

Tính đạo hàm $f(x)$ ta suy ra: $Z_c' = 147{,}6\text{ }(\Omega) \Rightarrow C' = 21{,}6\text{ }\mu\text{F} \Rightarrow U_{2\max} \approx 109{,}5\text{ (V)}$. $\square$

*Nhận xét.* Chúc mừng hai bạn có lời giải đúng: Nguyễn Mạnh Hiệp (Hưng Yên), Trần Hữu Hoàng (Hà Nội). *(Đinh Thị Thái Quỳnh)*
