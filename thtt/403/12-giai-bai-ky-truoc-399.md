---
layout: thtt_article
title: "Giải bài kì trước (Các bài của số 399) & Đọc lại cho đúng"
slug: "12-giai-bai-ky-truoc-399"
section: "Giải bài kì trước"
author: "Ban Biên tập Toán học và Tuổi trẻ"
issue: 403
month: "01"
year: 2011
magazine_pages: "18–26, 10"
pages: "18–26, 10"
lang: vi
permalink: /thtt/403/12-giai-bai-ky-truoc-399/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/403/photos/header-giai-bai-ky-truoc.webp' | relative_url }}" alt="Giải bài kỳ trước">
</figure>

### Bài T1/399

*Tìm số chính phương có bốn chữ số khác nhau, biết rằng khi viết số đó theo thứ tự ngược lại thì được số mới có bốn chữ số cũng là số chính phương và chia hết cho số ban đầu.*

**Lời giải.** Gọi số cần tìm là $\overline{abcd} = x^2$. Theo giả thiết ta có $\overline{dcba} = y^2$ và $y^2 = kx^2$ $(1)$, trong đó $a, b, c, d$ là các chữ số khác nhau, $a$ và $d$ đều khác $0$, $k$ khác $1$.

Vì $a, d$ là chữ số tận cùng của số chính phương nên $a, d$ chỉ có thể là số thuộc tập $\{1, 4, 5, 6, 9\}$ $(2)$.

Mặt khác $k \ge 2$ và $y^2$ có bốn chữ số, nên $a$ chỉ có thể là số thuộc tập $\{1; 4\}$.
- Nếu $a = 4$ thì từ $\overline{dcb4} = k \cdot \overline{4bcd}$ suy ra chữ số tận cùng $d$ không thỏa mãn điều kiện $(2)$.
- Nếu $a = 1$ thì từ $\overline{dcb1} = k \cdot \overline{1bcd}$ suy ra $d, k$ đều là số lẻ. Từ đó và $(2)$ suy ra $d = 9$ và $k = 9$.

Từ $\overline{9cb1} = 9 \cdot \overline{1bc9}$ suy ra $c = 89b + 8$, do đó $b = 0, c = 8$.

Số phải tìm là $\overline{abcd} = 1089 = 33^2$, còn $\overline{dcba} = 9801 = 99^2$ và $9801 = 9 \times 1089$. $\blacksquare$

*Nhận xét.* Nhiều bạn không thử lại để xem các số tìm được có thỏa mãn đầy đủ các điều kiện của đề bài không. *(Nhiều bạn tại Vĩnh Phúc, Thanh Hóa, Hà Tĩnh, Bình Định có lời giải tốt — Việt Hải)*

---

### Bài T2/399

*Tìm các số nguyên $x, y, z$ sao cho*

$$x^2 + y^2 + z^2 + 3 < xy + 3y + 2z. \qquad (1)$$

**Lời giải.** Do $x, y, z$ là các số nguyên nên

$$(1) \Leftrightarrow x^2 + y^2 + z^2 + 3 + 1 \le xy + 3y + 2z \Leftrightarrow x^2 + y^2 + z^2 + 4 - xy - 3y - 2z \le 0$$

$$\Leftrightarrow \left(x^2 - xy + \frac{y^2}{4}\right) + \left(\frac{3y^2}{4} - 3y + 3\right) + (z^2 - 2z + 1) \le 0$$

$$\Leftrightarrow \left(x - \frac{y}{2}\right)^2 + 3\left(\frac{y}{2} - 1\right)^2 + (z - 1)^2 \le 0. \qquad (2)$$

Vì $\left(x - \dfrac{y}{2}\right)^2 \ge 0$; $3\left(\dfrac{y}{2} - 1\right)^2 \ge 0$; $(z - 1)^2 \ge 0$ nên

$$(2) \Leftrightarrow \begin{cases} x - \dfrac{y}{2} = 0 \\ \dfrac{y}{2} - 1 = 0 \\ z - 1 = 0 \end{cases} \Leftrightarrow \begin{cases} x = 1 \\ y = 2 \\ z = 1. \end{cases}$$

Vậy các số nguyên cần tìm là $x = 1, y = 2, z = 1$. $\blacksquare$

*Nhận xét.* Bài toán khá đơn giản, chỉ có thủ thuật nhỏ cần lưu ý là việc chuyển từ dấu "$<$" sang dấu "$\le$". *(Các bạn tại Hà Nội, Phú Thọ, Nghệ An, Quảng Ngãi, Quảng Nam có lời giải tốt — Trần Hữu Nam)*

---

### Bài T3/399

*Tính diện tích tam giác $ABC$, biết độ dài đường cao $AH = 6\text{ cm}$, $BH = 3\text{ cm}$ và số đo góc $CAH$ bằng ba lần số đo góc $BAH$.*

**Lời giải.** Có hai trường hợp xảy ra:

**Trường hợp 1.** Điểm $H$ nằm giữa $B$ và $C$ (Hình 1).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/403/figures/12-t3-399-h1.svg' | relative_url }}" alt="Hình 1 — Bài T3/399">
  <figcaption>Hình 1</figcaption>
</figure>

Trên tia $HC$ lấy điểm $D$ sao cho $\widehat{DAH} = \widehat{BAH}$. Suy ra $AD$ là phân giác của $\widehat{BAC}$ nên $\dfrac{DC}{AC} = \dfrac{DB}{AB}$ và $DB = 2BH = 6\text{ cm}$.

Áp dụng định lí Pythagore trong tam giác vuông $ABH$, ta có $AB^2 = AH^2 + BH^2 = 6^2 + 3^2 = 45 \Rightarrow AB = \sqrt{45} = 3\sqrt{5}\text{ (cm)}$. Đặt $DC = x$ ($x > 0$).

Ta có $\dfrac{DC}{AC} = \dfrac{6}{3\sqrt{5}} = \dfrac{2}{\sqrt{5}} \Rightarrow AC = \dfrac{DC\sqrt{5}}{2} = \dfrac{x\sqrt{5}}{2}$.

Lại có $AH^2 + HC^2 = AC^2$, suy ra

$$6^2 + (3 + x)^2 = \frac{5x^2}{4} \Leftrightarrow x^2 - 24x - 180 = 0 \Leftrightarrow x_1 = 30; \quad x_2 = -6 \text{ (loại)}.$$

Vậy $S_{ABC} = AH \cdot \dfrac{BC}{2} = 3(6 + 30) = 108\text{ (cm}^2\text{)}$.

**Trường hợp 2.** Điểm $B$ nằm giữa $H$ và $C$ (Hình 2).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/403/figures/12-t3-399-h2.svg' | relative_url }}" alt="Hình 2 — Bài T3/399">
  <figcaption>Hình 2</figcaption>
</figure>

Lấy điểm $D$ đối xứng với $B$ qua $H$. Khi đó $AD$ là phân giác ngoài của $\widehat{BAC}$. Tương tự như trường hợp 1 ta tìm được $BC = 30\text{ cm}$ (bằng $DC$ trong trường hợp 1).

Vậy $S_{ABC} = AH \cdot \dfrac{BC}{2} = 3 \cdot 30 = 90\text{ (cm}^2\text{)}$. $\blacksquare$

*Nhận xét.* Nhiều bạn bỏ quên không xét trường hợp 2. *(Nhiều bạn tại Nam Định, Hà Nam, Bắc Ninh, Nghệ An có lời giải chặt chẽ — Nguyễn Xuân Bình)*

---

### Bài T4/399

*Tìm giá trị lớn nhất của biểu thức*

$$M = \frac{232y^3 - x^3}{2xy + 24y^2} + \frac{783z^3 - 8y^3}{6yz + 54z^2} + \frac{29x^3 - 27z^3}{3xz + 6x^2}$$

*trong đó $x, y, z$ là các số dương thỏa mãn điều kiện $x + 2y + 3z = \dfrac{1}{4}$.*

**Lời giải.** Đặt $x = a$, $2y = b$, $3z = c$. Từ giả thiết suy ra $a, b, c$ là các số dương và $a + b + c = \dfrac{1}{4}$. Biểu thức $M$ có dạng

$$M = \frac{29b^3 - a^3}{ab + 6b^2} + \frac{29c^3 - b^3}{bc + 6c^2} + \frac{29a^3 - c^3}{ca + 6a^2}.$$

Ta có $a^3 + b^3 = (a + b)(a^2 + b^2 - ab)$, mà $a^2 + b^2 \ge 2ab$ nên $a^3 + b^3 \ge ab(a + b)$. Do đó

$$29b^3 - a^3 = 30b^3 - (a^3 + b^3) \le 30b^3 - ab(a + b) = (ab + 6b^2)(5b - a).$$

Vì $a > 0, b > 0$ nên $\dfrac{29b^3 - a^3}{ab + 6b^2} \le 5b - a$ $(1)$. Tương tự:

$$\frac{29c^3 - b^3}{bc + 6c^2} \le 5c - b \quad (2), \qquad \frac{29a^3 - c^3}{ca + 6a^2} \le 5a - c \quad (3).$$

Cộng theo vế các BĐT $(1), (2), (3)$ ta được $M \le 4(a + b + c) = 1$.

$M = 1 \Leftrightarrow \begin{cases} a = b = c \\ a + b + c = \dfrac{1}{4} \end{cases} \Leftrightarrow a = b = c = \dfrac{1}{12}$.

Vậy giá trị lớn nhất của $M$ là $1$, đạt được khi và chỉ khi $x = \dfrac{1}{12}$; $y = \dfrac{1}{24}$; $z = \dfrac{1}{36}$. $\blacksquare$

*Nhận xét.* Một số bạn đã đưa ra bài toán tổng quát: Tìm giá trị lớn nhất của $N = \dfrac{(k^2 - k - 1)b^3 - a^3}{ab + kb^2} + \dfrac{(k^2 - k - 1)c^3 - b^3}{bc + kc^2} + \dfrac{(k^2 - k - 1)a^3 - c^3}{ca + ka^2}$ với $a, b, c > 0$, $a + b + c = m$ ($k, m > 0$). Đáp số: $\max N = (k - 2)m$, đạt được khi $a = b = c = \dfrac{m}{3}$. *(Nhiều bạn tại Hà Nội, Nam Định, Hải Dương, Bắc Ninh, Hà Nam, Bắc Giang, Thái Bình, Hà Tĩnh, Phú Thọ, Vĩnh Phúc, Nghệ An, Hậu Giang có lời giải tốt — Phạm Thị Bạch Ngọc)*

---

### Bài T5/399

*Cho tam giác $ABC$ vuông tại $A$ và $AB < AC$. Gọi $H$ là hình chiếu của $A$ trên $BC$ và $M$ là điểm đối xứng của $H$ qua $AB$. Tia $MC$ cắt đường tròn ngoại tiếp tam giác $ABH$ tại điểm $P$ ($P \ne M$). Tia $HP$ cắt đường tròn ngoại tiếp tam giác $APC$ tại điểm $N$ ($N \ne P$). Gọi $E$ và $K$ tương ứng là giao điểm của $AB$ và $BC$ với đường tròn ngoại tiếp tam giác $APC$ ($E \ne A, K \ne C$). Chứng minh rằng:*
a) $EN$ song song với $BC$.
b) $H$ là trung điểm của $BK$.

**Lời giải.** *(Theo bạn Lê Hồng Đức, 9B, THCS Lý Nhật Quang, Đô Lương, Nghệ An)*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/403/figures/12-t5-399.svg' | relative_url }}" alt="Hình vẽ Bài T5/399">
  <figcaption>Hình vẽ Bài T5/399</figcaption>
</figure>

Vì $M$ đối xứng với $H$ qua $AB$ nên $M$ thuộc đường tròn ngoại tiếp tam giác vuông $ABH$.

a) Các tứ giác $ABHP$ và $APNE$ nội tiếp nên $\widehat{PHC} = \widehat{PAB} = \widehat{ENP}$, do đó $EN \parallel BC$ (vì có hai góc so le trong bằng nhau).

b) Từ tính chất của các góc nội tiếp cùng chắn một cung và $M$ là điểm đối xứng với $H$ qua $AB$, ta có:
- $\widehat{APC} = \widehat{AKC}$ nên $\widehat{APM} = \widehat{AKH}$.
- $\widehat{ABH} = \widehat{ABM} = \widehat{APM}$.

Suy ra $\widehat{ABH} = \widehat{AKH}$, do đó tam giác $ABK$ cân tại $A$, mà $AH$ là đường cao nên $H$ là trung điểm của $BK$. $\blacksquare$

*(Các bạn tại Phú Thọ, Vĩnh Phúc, Hà Nam, Nghệ An có lời giải tốt — Phan Thị Minh Nguyệt)*

---

### Bài T6/399

*Tìm phần nguyên của $A$, biết rằng*

$$A = \sqrt{2} + \sqrt[3]{\frac{3}{2}} + \sqrt[4]{\frac{4}{3}} + \cdots + \sqrt[2010]{\frac{2010}{2009}}.$$

**Lời giải.** Trước hết ta chứng minh $\sqrt[n]{1 + na} < 1 + a$ ($n \in \mathbb{N}, n > 1; a \in \mathbb{R}, a > 0$) $(1)$.

Thật vậy, ta có $(1 + a)^n = 1 + na + \dfrac{n(n - 1)}{2}a^2 + \cdots + a^n \Rightarrow (1 + a)^n > 1 + na$ và từ đó suy ra $(1)$.

Áp dụng bất đẳng thức $(1)$, ta được

$$\sqrt[n]{\frac{n}{n - 1}} = \sqrt[n]{1 + \frac{n}{n(n - 1)}} < 1 + \frac{1}{n(n - 1)}, \quad \text{hay} \quad \sqrt[n]{\frac{n}{n - 1}} < 1 + \frac{1}{n - 1} - \frac{1}{n}. \qquad (2)$$

Sử dụng bất đẳng thức $(2)$ cho từng số hạng của $A$ tương ứng với $n = 2, 3, 4, \ldots, 2010$, ta có

$$A < 2009 + \frac{1}{1} - \frac{1}{2} + \frac{1}{2} - \frac{1}{3} + \cdots + \frac{1}{2009} - \frac{1}{2010} = 2010 - \frac{1}{2010} < 2010.$$

Mặt khác $A$ là tổng của $2009$ số hạng, mà mỗi số hạng đều lớn hơn $1$, nên $A > 2009$.

Vậy $2009 < A < 2010$, suy ra $[A] = 2009$. $\blacksquare$

*Nhận xét.* Có thể chứng minh $(2)$ bằng BĐT Cauchy cho $n$ số gồm $(n - 1)$ số $1$ và số $\dfrac{n}{n - 1}$. Kết quả tổng quát: Phần nguyên của $A = \sqrt{2} + \sqrt[3]{\dfrac{3}{2}} + \cdots + \sqrt[n+1]{\dfrac{n + 1}{n}}$ bằng $n$. *(Nguyễn Anh Dũng)*

---

### Bài T7/399

*Tìm giá trị nhỏ nhất của biểu thức*

$$A = \frac{x}{1 + y^2} + \frac{y}{1 + x^2} + \frac{z}{1 + t^2} + \frac{t}{1 + z^2}$$

*trong đó $x, y, z, t$ là bốn số không âm thỏa mãn $x + y + z + t = k$ ($k$ là số dương cho trước).*

**Lời giải.**
- Nếu $x = 0$ thì có $\dfrac{x}{1 + y^2} + \dfrac{y}{1 + x^2} = y \ge \dfrac{4(x + y)}{4 + k^2}$ $(1)$. Đẳng thức xảy ra khi và chỉ khi $x = y = 0$.
- Nếu $y = 0$ thì $\dfrac{x}{1 + y^2} + \dfrac{y}{1 + x^2} = x \ge \dfrac{4(x + y)}{4 + k^2}$ $(2)$. Đẳng thức xảy ra khi và chỉ khi $x = y = 0$.
- Nếu $x > 0, y > 0$, sử dụng BĐT Schwarz ta có

  $$\frac{x}{1 + y^2} + \frac{y}{1 + x^2} = \frac{x^2}{x + xy^2} + \frac{y^2}{y + x^2y} \ge \frac{x + y}{1 + xy} \ge \frac{4(x + y)}{4 + k^2} \quad \left(\text{vì } xy \le \frac{1}{4}(x + y)^2 \le \frac{k^2}{4}\right). \qquad (3)$$

  Đẳng thức xảy ra khi $x = y = \dfrac{k}{2}$ và $z = t = 0$.

Tương tự ta có $\dfrac{z}{1 + t^2} + \dfrac{t}{1 + z^2} \ge \dfrac{4(z + t)}{4 + k^2}$ $(4)$. Đẳng thức xảy ra khi $z = t = 0$ hoặc $z = t = \dfrac{k}{2}$ và $x = y = 0$.

Kết hợp $(1), (2), (3), (4)$ ta có $A \ge \dfrac{4(x + y + z + t)}{4 + k^2} = \dfrac{4k}{4 + k^2}$.

Vậy giá trị nhỏ nhất của $A$ bằng $\dfrac{4k}{4 + k^2}$, đạt được khi và chỉ khi $x = y = 0, z = t = \dfrac{k}{2}$ hoặc $x = y = \dfrac{k}{2}, z = t = 0$. $\blacksquare$

*(Nhiều bạn tại Vĩnh Phúc, Phú Thọ, Hưng Yên, Hà Tĩnh, Nghệ An, Bình Định, Kiên Giang, Phú Yên, Bến Tre có lời giải tốt — Nguyễn Thanh Hồng)*

---

### Bài T8/399

*Cho tam giác $ABC$. Điểm $M$ không nằm trên các cạnh và không nằm trên đường tròn ngoại tiếp của tam giác đó. Chứng minh rằng $\mathcal{P}_{A/(MBC)} = \mathcal{P}_{B/(MCA)} = \mathcal{P}_{C/(MAB)}$ khi và chỉ khi $M$ là trọng tâm tam giác $ABC$. (Kí hiệu $\mathcal{P}_{T/(XYZ)}$ là phương tích của điểm $T$ đối với đường tròn đi qua ba điểm $X, Y, Z$).*

**Lời giải.**

**Bổ đề.** *Cho tam giác $ABC$. Điểm $M$ không thuộc các đường thẳng $AB, AC$ và không thuộc đường tròn ngoại tiếp tam giác $ABC$. $A'$ là trung điểm của $BC$. Khi đó $\mathcal{P}_{B/(MAC)} = \mathcal{P}_{C/(MAB)}$ khi và chỉ khi $M$ thuộc $AA'$.*

*Chứng minh bổ đề.* Giả sử các đường tròn ngoại tiếp các tam giác $MAB, MAC$ theo thứ tự cắt $BC$ tại $E, F$ ($E \ne B; F \ne C$). Vì $M$ không thuộc đường tròn ngoại tiếp tam giác $ABC$ nên $E \ne C; F \ne B$ (hình vẽ).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/403/figures/12-t8-399.svg' | relative_url }}" alt="Hình vẽ Bài T8/399">
  <figcaption>Hình vẽ Bài T8/399</figcaption>
</figure>

Chú ý rằng $\overline{BC} = -\overline{CB}$; $\overline{BA'} = -\overline{CA'}$ và $AM$ là trục đẳng phương của các đường tròn ngoại tiếp các tam giác $MAB, MAC$, ta có

$$\mathcal{P}_{B/(MAC)} = \mathcal{P}_{C/(MAB)} \Leftrightarrow \overline{BF} \cdot \overline{BC} = \overline{CE} \cdot \overline{CB} \Leftrightarrow \overline{BF} = -\overline{CE}$$

$$\Leftrightarrow \overline{BA'} + \overline{A'F} = -\overline{CA'} - \overline{A'E} \Leftrightarrow \overline{A'F} = -\overline{A'E}$$

$$\Leftrightarrow \overline{A'F} \cdot \overline{A'C} = \overline{A'E} \cdot \overline{A'B} \Leftrightarrow \mathcal{P}_{A'/(MAC)} = \mathcal{P}_{A'/(MAB)} \Leftrightarrow A' \in AM \Leftrightarrow M \in AA'.$$

**Trở lại việc giải bài toán T8/399.** Gọi $A', B'$ theo thứ tự là trung điểm của $BC, CA$. Theo bổ đề trên, ta có

$$\mathcal{P}_{A/(MBC)} = \mathcal{P}_{B/(MCA)} = \mathcal{P}_{C/(MAB)} \Leftrightarrow \mathcal{P}_{B/(MAC)} = \mathcal{P}_{C/(MAB)};\; \mathcal{P}_{C/(MBA)} = \mathcal{P}_{A/(MBC)}$$

$$\Leftrightarrow M \in AA';\; M \in BB' \Leftrightarrow M = AA' \cap BB' \Leftrightarrow M \text{ là trọng tâm của tam giác } ABC. \quad \blacksquare$$

*Nhận xét.* Đề toán này có hai lỗi in ấn: in sai $\mathcal{P}_{A/(MAB)}$ (cần sửa đúng $\mathcal{P}_{C/(MAB)}$) và thiếu giả thiết "$M$ không thuộc đường tròn ngoại tiếp tam giác $ABC$". Thành thật xin lỗi bạn đọc. Tập hợp các điểm $M$ sao cho $\mathcal{P}_{A/(MBC)} = \mathcal{P}_{B/(MCA)} = \mathcal{P}_{C/(MAB)}$ chính là hình gồm trọng tâm tam giác $ABC$ và đường tròn ngoại tiếp tam giác $ABC$ (không kể các điểm $A, B, C$). *(Nguyễn Minh Hà)*

---

### Bài T9/399

*Cho tam giác $ABC$. Một đường tròn cắt các cạnh $BC, CA, AB$ lần lượt tại các cặp điểm $(M, N); (P, Q); (S, T)$, biết rằng $M$ nằm giữa $B$ và $N$; $P$ nằm giữa $C$ và $Q$; $S$ nằm giữa $A$ và $T$. Gọi $K, H, L$ lần lượt là giao điểm của $SN$ và $QM$; $QM$ và $TP$; $TP$ và $SN$. Chứng minh rằng các đường thẳng $AK, BH, CL$ đồng quy.*

**Lời giải.** *(Theo đa số các bạn)*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/403/figures/12-t9-399.svg' | relative_url }}" alt="Hình vẽ Bài T9/399">
  <figcaption>Hình vẽ Bài T9/399</figcaption>
</figure>

Sử dụng định lí Ceva dạng lượng giác cho tam giác $ASQ$ với ba đường $AS, AK, AQ$ đồng quy, ta có

$$\frac{\sin\widehat{KAS}}{\sin\widehat{KAQ}} \cdot \frac{\sin\widehat{KSQ}}{\sin\widehat{KSA}} \cdot \frac{\sin\widehat{KQA}}{\sin\widehat{KQS}} = 1. \qquad (1)$$

Tương tự đối với các tam giác $BTM$ và tam giác $CPN$, ta cũng có

$$\frac{\sin\widehat{HBM}}{\sin\widehat{HBT}} \cdot \frac{\sin\widehat{HMT}}{\sin\widehat{HMB}} \cdot \frac{\sin\widehat{HTB}}{\sin\widehat{HTM}} = 1, \qquad (2)$$

$$\frac{\sin\widehat{LCP}}{\sin\widehat{LCN}} \cdot \frac{\sin\widehat{LNC}}{\sin\widehat{LNP}} \cdot \frac{\sin\widehat{LPN}}{\sin\widehat{LPC}} = 1. \qquad (3)$$

Chú ý rằng

$$\sin\widehat{KSA} = \sin\widehat{LPN}; \quad \sin\widehat{KSQ} = \sin\widehat{BMH}; \quad \sin\widehat{KQA} = \sin\widehat{HTM};$$

$$\sin\widehat{KQS} = \sin\widehat{LNC}; \quad \sin\widehat{HMT} = \sin\widehat{LPC}; \quad \sin\widehat{HTB} = \sin\widehat{LNP}. \qquad (4)$$

Nhân theo vế các hệ thức $(1), (2), (3)$, kết hợp với $(4)$ ta được

$$\frac{\sin\widehat{KAS}}{\sin\widehat{KAQ}} \cdot \frac{\sin\widehat{HBM}}{\sin\widehat{HBT}} \cdot \frac{\sin\widehat{LCA}}{\sin\widehat{LCN}} = 1.$$

Áp dụng định lí đảo Ceva dạng lượng giác cho tam giác $ABC$ với ba đường thẳng $AK, BH$ và $CL$ (lưu ý rằng $AK, BH, CL$ không thể đôi một song song) ta nhận thấy ba đường này đồng quy (đpcm). $\blacksquare$

*(Một số bạn dùng định lí Desargues và định lí Pascal. Nhiều bạn tại Hà Nội, Phú Thọ, Hải Phòng, Vĩnh Phúc, Quảng Ninh, Hải Dương, Nam Định, Thanh Hóa, Nghệ An, Hà Tĩnh, Quảng Trị, Quảng Nam, Phú Yên, Đồng Nai, Hậu Giang, Long An có lời giải gọn — Hồ Quang Vinh)*

---

### Bài T10/399

*Cho dãy số $(a_n)$ thỏa mãn*

$$\begin{cases} a_0 = 10 \\ (6 - a_n)(16 + a_{n-1}) = 96, \quad n = 1, 2, \ldots \end{cases}$$

*Hãy tính tổng $S = \dfrac{1}{a_0} + \dfrac{1}{a_1} + \cdots + \dfrac{1}{a_{2010}}$.*

**Lời giải.** *(Theo bạn Phùng Minh Hoàng, 11 Toán, THPT chuyên Nguyễn Trãi, Hải Dương)*

Ta có $(6 - a_n)(16 + a_{n-1}) = 96 \Leftrightarrow a_{n-1}(6 - a_n) = 16a_n \Leftrightarrow \dfrac{6 - a_n}{16a_n} = \dfrac{1}{a_{n-1}}$ ($a_i \ne 0$, với $i = 0, 1, 2, \ldots, n$)

$$\Leftrightarrow \frac{3}{8} \cdot \frac{1}{a_n} - \frac{1}{16} = \frac{1}{a_{n-1}} \Leftrightarrow \frac{3}{8}\left(\frac{1}{a_n} + \frac{1}{10}\right) = \frac{1}{a_{n-1}} + \frac{1}{10}.$$

Đặt $x_i = \dfrac{1}{a_i} + \dfrac{1}{10}$ ($i = 0, 1, 2, \ldots, n$) thì $(x_i)$ lập thành cấp số nhân với công bội $\dfrac{8}{3}$. Thành thử

$$A = \sum_{i=0}^{n} x_i = \frac{x_0\left(1 - \left(\frac{8}{3}\right)^{n+1}\right)}{1 - \frac{8}{3}}.$$

Mặt khác $A = \displaystyle\sum_{i=0}^{n}\left(\frac{1}{a_i} + \frac{1}{10}\right) = S + \frac{n + 1}{10}$. Do đó

$$S = A - \frac{n + 1}{10} = \frac{x_0\left(1 - \left(\frac{8}{3}\right)^{n+1}\right)}{1 - \frac{8}{3}} - \frac{n + 1}{10}.$$

Với $a_0 = 10$ thì $x_0 = \dfrac{1}{5}$. Thay $n = 2010$ ta được

$$S = \frac{3}{25}\left(\left(\frac{8}{3}\right)^{2011} - 1\right) - \frac{2011}{10} = \frac{3}{25}\cdot\left(\frac{8}{3}\right)^{2011} - 201\frac{11}{50}. \quad \blacksquare$$

*(Đặng Hùng Thắng)*

---

### Bài T11/399

*Tìm tất cả các hàm số $f: \mathbb{R}^+ \to \mathbb{R}^+$ thỏa mãn đẳng thức*

$$f(x + y) + f(xy) = x + y + xy, \quad \forall x, y \in \mathbb{R}^+. \qquad (1)$$

**Lời giải.** *(Theo đa số các bạn)*

Thay $x = 2, y = 2$ vào $(1)$, ta được $f(4) = 4$.

Lần lượt thay $x = 1, y = 1$; $x = 2, y = 1$; $x = 3, y = 1$ vào $(1)$, ta thu được

$$\begin{cases} f(2) + f(1) = 3 \\ f(3) + f(2) = 5 \\ f(4) + f(3) = 7. \end{cases}$$

Do $f(4) = 4$, nên $f(3) = 3$, $f(2) = 2$ và $f(1) = 1$.

Thế $x = t$, $y = \dfrac{1}{t}$ vào $(1)$ và sử dụng đẳng thức $f(1) = 1$, ta thu được

$$f\left(t + \frac{1}{t}\right) + f(1) = t + \frac{1}{t} + 1, \quad \forall t \in \mathbb{R}^+, \quad \text{hay} \quad f\left(t + \frac{1}{t}\right) = t + \frac{1}{t}, \quad \forall t \in \mathbb{R}^+. \qquad (2)$$

Do $t + \dfrac{1}{t}$ với $t > 0$ nhận mọi giá trị trong $[2; +\infty)$ nên từ $(2)$ suy ra $f(x) = x$, $\forall x \ge 2$ $(3)$.

Tiếp tục thế $y = 2$ vào $(1)$, ta thu được $f(x + 2) + f(2x) = 3x + 2$, $\forall x \in \mathbb{R}^+$ $(4)$.

Sử dụng hệ thức $(3)$ có $f(x + 2) = x + 2$, $\forall x \in \mathbb{R}^+$, từ $(4)$ ta thu được $f(2x) = 2x$, $\forall x \in \mathbb{R}^+$, hay $f(x) = x$, $\forall x \in \mathbb{R}^+$.

Thử lại, ta thấy hàm này thỏa mãn điều kiện $(1)$.

*Kết luận.* Hàm duy nhất thỏa mãn bài toán là $f(x) = x$, với $x \in \mathbb{R}^+$. $\blacksquare$

*(Nguyễn Văn Mậu)*

---

### Bài T12/399

*Cho tam giác $ABC$. Chứng minh rằng*

$$\cos A \cos B \cos C + 8\sqrt{3}\cos\frac{A}{2}\cos\frac{B}{2}\cos\frac{C}{2} \ge 24\cos^2\frac{A}{2}\cos^2\frac{B}{2}\cos^2\frac{C}{2} - 1.$$

**Lời giải.** Đặt $x = \sin A$, $y = \sin B$, $z = \sin C$, $0 < x, y, z < 1$. Ta có:

$$\cos A \cos B \cos C = \frac{1}{2}(\cos(A + B) + \cos(A - B))\cos C = \frac{1}{2}(-\cos^2 C - \cos(A - B)\cos(A + B))$$

$$= \frac{1}{2}\left(\sin^2 C - 1 - \frac{\cos 2A + \cos 2B}{2}\right) = \frac{1}{2}(\sin^2 A + \sin^2 B + \sin^2 C) - 1 = \frac{x^2 + y^2 + z^2}{2} - 1.$$

$$4\cos\frac{A}{2}\cos\frac{B}{2}\cos\frac{C}{2} = 2\left(\cos\frac{A + B}{2} + \cos\frac{A - B}{2}\right)\cos\frac{C}{2} = 2\left(\sin\frac{C}{2}\cos\frac{C}{2} + \cos\frac{A - B}{2}\sin\frac{A + B}{2}\right) = \sin C + \sin A + \sin B = x + y + z.$$

Do đó bất đẳng thức đã cho tương đương với

$$\frac{x^2 + y^2 + z^2}{2} - 1 + 2\sqrt{3}(x + y + z) \ge \frac{3}{2}(x + y + z)^2 - 1 \Leftrightarrow x^2 + y^2 + z^2 + 4\sqrt{3}(x + y + z) \ge 3(x + y + z)^2. \qquad (2)$$

Chú ý:
- $3(x^2 + y^2 + z^2) - (x + y + z)^2 = (x - y)^2 + (y - z)^2 + (z - x)^2 \ge 0$,
- $x + y + z + \dfrac{\sqrt{3}}{2} = \sin A + \sin B + \sin C + \sin\dfrac{\pi}{3} = 2\sin\dfrac{A + B}{2}\cos\dfrac{A - B}{2} + 2\sin\dfrac{C + \frac{\pi}{3}}{2}\cos\dfrac{C - \frac{\pi}{3}}{2}$
  $$\le 2\left(\sin\frac{A + B}{2} + \sin\frac{C + \frac{\pi}{3}}{2}\right) = 4\sin\frac{A + B + C + \frac{\pi}{3}}{4}\cos\frac{A + B - C - \frac{\pi}{3}}{4} \le 4\sin\frac{\pi}{3} = 2\sqrt{3}.$$
  Suy ra $x + y + z \le \dfrac{3\sqrt{3}}{2}$.

Áp dụng hai bất đẳng thức trên ta có

$$x^2 + y^2 + z^2 + 4\sqrt{3}(x + y + z) \ge \frac{1}{3}(x + y + z)^2 + \frac{8}{3}(x + y + z)^2 = 3(x + y + z)^2.$$

Tức là bất đẳng thức $(2)$ đúng. Đẳng thức xảy ra khi và chỉ khi $A = B = C = \dfrac{\pi}{3}$ hay tam giác $ABC$ đều. $\blacksquare$

*(Nguyễn Minh Đức)*

---

### Bài L1/399

*Một vật chuyển động với gia tốc không đổi. Sau khoảng thời gian $\Delta t = \tau$, kể từ khi vật có vận tốc $v_0$ đến khi vận tốc của vật là $\dfrac{v_0}{2}$. Sau khoảng thời gian $2\tau$ vận tốc của vật là $\dfrac{v_0}{4}$. Xác định gia tốc của vật và vận tốc của nó sau khoảng thời gian $3\tau$.*

**Lời giải.** Kí hiệu $\vec{v}_1, \vec{v}_2, \vec{v}_3$ lần lượt là vận tốc của vật ở các thời điểm $\tau, 2\tau, 3\tau$, ta có gia tốc của vật là

$$\vec{a} = \frac{\vec{v}_1 - \vec{v}_0}{\tau} = \frac{\vec{v}_2 - \vec{v}_1}{\tau} = \frac{\vec{v}_3 - \vec{v}_2}{\tau} = \frac{\Delta\vec{v}}{\tau}.$$

Các vectơ vận tốc được biểu diễn như hình vẽ sau:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/403/figures/12-l1-399.svg' | relative_url }}" alt="Hình vẽ Bài L1/399">
  <figcaption>Biểu diễn các vectơ vận tốc (Bài L1/399)</figcaption>
</figure>

Từ hình vẽ ta có

$$v_1^2 = \frac{v_0^2}{4} = v_0^2 + (\Delta v)^2 + 2\vec{v}_0 \cdot \Delta\vec{v};$$

$$v_2^2 = \frac{v_0^2}{16} = v_0^2 + (2\Delta v)^2 + 2\vec{v}_0 \cdot 2\Delta\vec{v};$$

$$v_3^2 = v_0^2 + (3\Delta v)^2 + 2\vec{v}_0 \cdot 3\Delta\vec{v}.$$

Từ ba phương trình trên ta tìm được $\Delta v = \dfrac{3v_0}{4\sqrt{2}}$; $v_3 = \dfrac{v_0\sqrt{7}}{4}$.

Gia tốc của vật bằng $a = \dfrac{\Delta v}{\tau} = \dfrac{3v_0}{4\sqrt{2}\cdot\tau}$. $\blacksquare$

*(Nguyễn Xuân Quang)*

---

### Bài L2/399

*Cho một cơ hệ như hình vẽ. Giá đỡ $C$ có thể trượt dọc theo trục thẳng đứng $AB$. Trên giá đỡ đặt một vật có khối lượng $m = 0,1\text{ kg}$. Vật này được gắn vào một đầu của lò xo có khối lượng không đáng kể, có độ cứng $k = 20\text{ N/m}$. Lúc đầu, lò xo ở trạng thái tự nhiên. Sau đó cho giá đỡ bắt đầu trượt xuống với gia tốc $a = 2\text{ m/s}^2$. Lấy $g = 10\text{ m/s}^2$.*
a) Hỏi sau bao lâu thì giá đỡ rời khỏi vật?
b) Tính biên độ dao động của vật sau đó.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/403/figures/12-l2-399.svg' | relative_url }}" alt="Hình vẽ Bài L2/399">
  <figcaption>Hình vẽ Bài L2/399</figcaption>
</figure>

**Lời giải.**

a) *Thời gian giá đỡ rời khỏi vật.* Tác dụng lên vật có ba lực: trọng lực $m\vec{g}$, phản lực $\vec{N}$ của giá đỡ, lực đàn hồi $\vec{F}_{\text{đh}}$ của lò xo. Áp dụng định luật II Newton, ta có

$$m\vec{g} + \vec{F}_{\text{đh}} + \vec{N} = m\vec{a}. \qquad (1)$$

Nếu chọn chiều dương hướng xuống dưới thì phương trình trên có thể viết $mg - kx - N = ma$ $(2)$.

Khi giá đỡ bắt đầu rời khỏi vật thì $N = 0$, từ $(2)$ suy ra $x = \dfrac{m(g - a)}{k} = 0,04\text{ (m)} = 4\text{ (cm)}$.

Ở đây $x$ là quãng đường vật đi được kể từ lúc giá đỡ bắt đầu trượt đến lúc nó rời khỏi vật. Chuyển động của vật trong trường hợp này là chuyển động nhanh dần đều, không có vận tốc ban đầu. Vì vậy

$$x = \frac{at^2}{2} \Rightarrow t = \sqrt{\frac{2x}{a}} = 0,2\text{ (s)}.$$

b) *Biên độ dao động $A$.* Vận tốc của vật lúc bắt đầu rời khỏi giá đỡ là $v = at = 0,4\text{ (m/s)}$.

Khi giá đỡ rời khỏi vật thì tác dụng lên vật lúc này chỉ còn trọng lực của vật và lực đàn hồi của lò xo. Vì vậy, vật sẽ dao động điều hòa. Ở vị trí cân bằng thì $k\Delta l = mg \Rightarrow \Delta l = \dfrac{mg}{k} = 5\text{ (cm)}$.

Lúc rời khỏi giá đỡ, lò xo đã dãn $4\text{ cm}$. Gọi $X$ là tọa độ của vật đối với vị trí cân bằng, ta có $X = x - \Delta l = 4\text{ cm} - 5\text{ cm} = -1\text{ cm}$.

Hệ thức liên hệ giữa $X, A, \omega$ và $v$ cho bởi biểu thức

$$v^2 = \omega^2(A^2 - X^2) = \frac{k}{m}(A^2 - X^2) \quad \left(\omega^2 = \frac{k}{m}\right).$$

Từ đây ta tìm được $A = 3\text{ cm}$. $\blacksquare$

*(Nguyễn Văn Thuận)*

---

### Đọc lại cho đúng & Nhắn tin

- **Đọc lại cho đúng** *(tr. 10)*: Trên Tạp chí TH&TT số 402 trang 1 dòng 1 và 2 từ dưới lên, bên phải, đã in `"x = 3"` xin đọc lại là `"x = 0"`. Thành thật xin lỗi bạn đọc. — *THTT*
- **Nhắn tin** *(tr. 26)*: Các bạn đoạt giải trong Cuộc thi giải Toán – Vật lí trên Tạp chí THTT năm học 2009–2010 hãy gửi địa chỉ mới về tòa soạn để nhận Giải thưởng và Bằng Chứng nhận. — *THTT*
