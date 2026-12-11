---
layout: thtt_article
title: "Giải bài kỳ trước (Bài 1/126 – Bài 10/126)"
slug: "03-giai-bai-ky-truoc-126"
section: "Giải bài kỳ trước"
issue: 129
month: "1–2"
year: 1983
magazine_pages: "7–12"
lang: vi
permalink: /thtt/129/03-giai-bai-ky-truoc-126/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/129/photos/giai-bai-ky-truoc.webp' | relative_url }}" alt="Minh họa tiêu đề chuyên mục Giải bài kỳ trước">
</figure>

## Bài 1/126

*Tìm số điện thoại của một cơ quan biết rằng số đó có dạng $\overline{abcba}$ với*

$$c/2 < a < c \qquad (*)$$

*và tổng các chữ số của số đó bằng $\overline{bb}$.*

**Lời giải** *(của Võ Đức Minh — lớp 10 CT trường Phan Châu Trinh, Đà Nẵng).*

Theo giả thiết ta có

$$2a + 2b + c = \overline{bb} = 11b \iff 2a + c = 9b.$$

Vậy $2a + c$ chia hết cho $9$. Vì $a < c$ nên $2a + c < 27$. Vậy $2a + c$ chỉ có thể bằng $9$ hoặc $18$.

a) Nếu $2a + c = 9$ thì không có $a, c$ thỏa mãn $(*)$.

b) Nếu $2a + c = 18$ thì $2a = 18 - c \ge 18 - 9 \implies a \ge 5$.

Nếu $a \ge 6$ thì $c = 18 - 2a \le 18 - 12 = 6 \implies a, c$ không thỏa mãn $(*)$. Vậy $a = 5 \implies c = 8 \implies b = 2$.

Số điện thoại đó là $52825$ thỏa mãn các điều kiện đã nêu.

## Bài 2/126

*Chứng minh rằng ngoài nghiệm $x = y = 0$ thì phương trình*

$$x^{1964}(x^{1964} + y^{18}) = y^{1982}$$

*không còn nghiệm nguyên $(x, y)$ nào khác.*

**Lời giải.** Dễ thấy $x = y = 0$ là nghiệm của phương trình và một trong hai số $x, y$ bằng không thì số kia cũng bằng không. Mặt khác, ta thấy ngay là nếu phương trình có nghiệm nguyên $(x, y)$ thì $(-x, -y)$ cũng là nghiệm của nó. Nên thay cho việc phải chứng minh phương trình không có nghiệm nguyên $(x, y)$ với $y \ne 0$ ta sẽ chứng minh phương trình không có nghiệm nguyên $(x, y)$ với $y > 0$.

Thực vậy, đặt $m = x^{1964}$, phương trình đã cho trở thành

$$m(m + y^{18}) = y^{1982} \iff m^2 + my^{18} - y^{1982} = 0. \qquad (1)$$

Xét $\Delta = y^{36} + 4y^{1982}$. Do $y > 0$, nguyên, ta có

$$(2y^{991} + 1)^2 = 4y^{1982} + 4y^{991} + 1 > 4y^{1982} + y^{36} > (2y^{991})^2.$$

Vậy $\Delta$ là số tự nhiên không chính phương, do đó $\sqrt{\Delta}$ là số vô tỷ. Từ đó phương trình $(1)$ không có nghiệm nguyên và do vậy phương trình đã cho cũng không có nghiệm nguyên $(x, y)$ với $y > 0$.

Tóm lại, phương trình đã cho chỉ có một nghiệm nguyên $x = y = 0$.

*Nhận xét (Tạ Văn Tự):* Một số bạn ở Bình Lục (Hà Nam Ninh), Núi Thành (Quảng Nam – Đà Nẵng) và khối chuyên ĐHSP I Hà Nội gửi lời giải tốt.

## Bài 3/126

*Tìm nghiệm nguyên của phương trình*

$$x^3 + 2y^3 = 4z^3.$$

**Lời giải** *(của nhiều bạn).*

Cho một trong ba ẩn bất kỳ giá trị bằng $0$, ta chỉ được nghiệm $(0, 0, 0)$. Ta chứng minh phương trình không có nghiệm nguyên khác $0$.

Giả sử ngược lại, phương trình có nghiệm nguyên $(x, y, z)$ mà $x \ne 0, y \ne 0, z \ne 0$. Gọi $d$ là ước chung lớn nhất của ba số $x, y, z$, ta có $x = dx_1$, $y = dy_1$, $z = dz_1$ và

$$x_1^3 + 2y_1^3 = 4z_1^3. \qquad (1)$$

Từ $(1)$ suy ra $x_1^3 \vdots 2 \implies x_1 \vdots 2$; đặt $x_1 = 2x_2$ thì $(1)$ trở thành

$$4x_2^3 + y_1^3 = 2z_1^3. \qquad (2)$$

Từ $(2)$ suy ra $y_1 \vdots 2$; đặt $y_1 = 2y_2$ thì $(2)$ trở thành

$$2x_2^3 + 4y_2^3 = z_1^3. \qquad (3)$$

Từ $(3)$ suy ra $z_1 \vdots 2$.

Như vậy $x_1, y_1, z_1$ còn một ước chung là $2$, đó là điều vô lý!

## Bài 4/126

*Tìm điều kiện cần và đủ để một số tự nhiên $n$ có thể biểu diễn được dưới dạng:*

$$n = x_1^3 + x_2^3 + x_3^3 - 3x_1x_2x_3,$$

*trong đó $x_1, x_2, x_3$ là những số nguyên không âm.*

**Lời giải.**

a) *Điều kiện cần:* Đặt $S_1 = x_1 + x_2 + x_3$, $S_2 = x_1x_2 + x_2x_3 + x_3x_1$, ta có

$$n = x_1^3 + x_2^3 + x_3^3 - 3x_1x_2x_3 = (x_1 + x_2 + x_3)\big[(x_1 + x_2 + x_3)^2 - 3(x_1x_2 + x_2x_3 + x_3x_1)\big].$$

Vậy $n = S_1(S_1^2 - 3S_2)$.

- Nếu $S_1 = 3k$, với $k$ nguyên không âm thì $n = 3k(9k^2 - 3S_2)$. Vậy $n \vdots 9$.
- Nếu $S_1 = 3k \pm 1$ thì $n = (3k \pm 1)(9k^2 \pm 6k + 1 - 3S_2)$. Vậy $n$ không chia hết cho $3$.

Tóm lại nếu $n$ biểu diễn được dưới dạng trên thì $n$ không chia hết cho $3$ hoặc $n \vdots 9$.

b) *Điều kiện đủ:* Ta sẽ chứng minh khi $n$ không chia hết cho $3$ hoặc $n$ chia hết cho $9$ thì $n$ biểu diễn được dưới dạng trên. Thực vậy:

- Nếu $n = 3k + 1$, với $k$ nguyên không âm thì:

$$n = k^3 + k^3 + (k + 1)^3 - 3k \cdot k \cdot (k + 1),$$

hay $n = x_1^3 + x_2^3 + x_3^3 - 3x_1x_2x_3$ với $x_1 = x_2 = (n - 1)/3$ và $x_3 = (n + 2)/3$ là các số nguyên không âm.

- Nếu $n = 3k + 2$, với $k$ nguyên không âm thì:

$$n = k^3 + (k + 1)^3 + (k + 1)^3 - 3k(k + 1)(k + 1).$$

- Nếu $n = 9k$, với $k$ là số tự nhiên ($k \ge 1$; còn khi $n = 0$ chọn $x_1 = x_2 = x_3 = 0$) thì:

$$n = k^3 + (k + 1)^3 + (k - 1)^3 - 3k(k + 1)(k - 1).$$

*Nhận xét (Tạ Văn Tự):* Các bạn trường Phan Châu Trinh (Đà Nẵng) và Ngô Quyền (Hải Phòng) gửi lời giải tốt.

## Bài 5/126

*Người ta rải $35$ viên bi trên một mặt sàn hình vuông có cạnh bằng $10\text{ m}$. Chứng minh rằng khi các hòn bi đã đứng yên thì có thể tìm được trên mặt sàn ít nhất một hình chữ nhật có diện tích lớn hơn $3\text{ m}^2$ không chứa viên bi nào (tức là không có điểm nào của hình chữ nhật là điểm tiếp xúc của một viên bi với mặt sàn).*

**Lời giải** *(của Nguyễn Thanh Dương — 12/1 Phan Châu Trinh, Đà Nẵng).*

Chia mặt sàn thành các ô vuông $a$ (cạnh $1{,}2\text{ m}$), ô vuông $b$ (cạnh $0{,}4\text{ m}$), và các ô chữ nhật $c$ (kích thước $1{,}2\text{ m} \times 0{,}4\text{ m}$) như hình vẽ.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/129/figures/fig-03-bai5-126.svg' | relative_url }}" alt="Lưới chia mặt sàn hình vuông 10m thành các ô a, b, c trong Bài 5/126">
  <figcaption>Lưới chia mặt sàn $10\text{ m} \times 10\text{ m}$ thành $36$ ô vuông $a$ cùng các ô $b, c$</figcaption>
</figure>

Ta chứng minh có ít nhất một hình chữ nhật có diện tích lớn hơn $3\text{ m}^2$, là hình chữ nhật tạo bởi $a + 2b + 3c$ (diện tích $3{,}2\text{ m}^2$) hoặc tạo bởi $2a + c$ (diện tích $3{,}36\text{ m}^2$), không chứa bi.

Gọi tính chất để có hình chữ nhật như thế là $A$, ngược lại là *không $A$*.

Ta có nhận xét:

- Nếu một ô vuông $a$ nào đó trống (không có bi) thì để *không $A$*, các ô $b, c$ xung quanh ô $a$ đó phải có tổng số ít nhất $2$ viên bi và nếu chỉ có hai viên thì hai viên bi đó phải nằm ở hai ô $c$ khác nhau (vì nếu trái lại thì sẽ có hình chữ nhật tạo bởi $a + 2b + 3c$ trống).
- Nếu có hai ô $a$ trống kề nhau (cách nhau $1$ ô $c$) thì để *không $A$*, trong ô $c$ ở giữa đó phải có ít nhất một viên bi (vì nếu trái lại thì hình chữ nhật tạo bởi hai ô $a$ và ô $c$ đó trống).

Từ nhận xét trên suy ra: để *không $A$* thì tổng số bi trên các ô $b, c$ phải lớn hơn số ô $a$ trống.

Gọi $n$ là số ô $a$ trống. Số bi trên các ô $a$ có bi là $x$ thì

$$x \ge 36 - n$$

(vì có tất cả $36$ ô $a$).

Số bi trên các ô $b, c$ là $y$ thì để *không $A$*:

$$y \ge n + 1.$$

Như vậy $x + y \ge 37$.

Ta chỉ có $35$ viên bi nên tất phải có $A$ (đ.p.c.m.).

*Nhận xét:* Có thể thay số bi bằng $36$, xét thêm trường hợp không có ô $a$ trống. Một số bạn khác còn giải theo các cách khác.

## Bài 6/126

*a) Chứng minh rằng với mọi tam giác $ABC$ ta luôn có:*

$$\frac{1}{3}\cos A + \frac{1}{4}\cos B + \frac{1}{5}\cos C \le \frac{5}{12}.$$

*Đối với dạng tam giác $ABC$ như thế nào thì có dấu đẳng thức?*

*b) Chứng minh rằng với mọi tam giác $ABC$ ta luôn có:*

$$\cos A + \frac{1}{2}\cos B + \frac{1}{3}\cos C < \frac{7}{6}.$$

*Ngoài ra, với mỗi số $\varepsilon > 0$ tùy ý luôn tồn tại ít nhất một dạng tam giác $ABC$ để cho:*

$$\cos A + \frac{1}{2}\cos B + \frac{1}{3}\cos C > \frac{7}{6} - \varepsilon.$$

**Lời giải** *(của Đặng Trường Sơn — 12 CT Đại học Tổng hợp Hà Nội).*

Trước hết ta chứng minh bổ đề sau:

*Bổ đề.* Với mọi $\triangle ABC$ và $x, y, z \in \mathbb{R}$; $xyz > 0$, ta luôn có:

$$\frac{1}{x}\cos A + \frac{1}{y}\cos B + \frac{1}{z}\cos C \le \frac{x}{2yz} + \frac{y}{2zx} + \frac{z}{2xy}.$$

Dấu bằng xảy ra khi và chỉ khi $\sin A : \sin B : \sin C = x : y : z$.

*Chứng minh:* Từ $(y\cos A + x\cos B - z)^2 + (y\sin A - x\sin B)^2 \ge 0$, khai triển và rút gọn ta được:

$$x^2 + y^2 + z^2 - 2yz\cos A - 2xz\cos B + 2xy(\cos A\cos B - \sin A\sin B) \ge 0$$

hay gọn hơn:

$$x^2 + y^2 + z^2 - 2yz\cos A - 2xz\cos B - 2xy\cos C \ge 0.$$

Ta viết bất đẳng thức cuối cùng này dưới dạng:

$$2yz\cos A + 2xz\cos B + 2xy\cos C \le x^2 + y^2 + z^2$$

và chia cả $2$ vế cho $2xyz$ ($> 0$) thì có ngay điều phải chứng minh. Dấu bằng xảy ra khi và chỉ khi:

$$\begin{cases}
y\sin A - x\sin B = 0 & (1) \\
y\cos A + x\cos B - z = 0. & (2)
\end{cases}$$

Đặt $k = x/\sin A$, từ $(1)$ ta có $\dfrac{\sin A}{x} = \dfrac{\sin B}{y} = \dfrac{1}{k}$ và kết hợp với $(2)$ ta có:

$$k(\cos A\sin B + \cos B\sin A) - z = 0 \iff k\sin(A + B) - z = 0 \iff \frac{\sin(A + B)}{z} = \frac{\sin C}{z} = \frac{1}{k}.$$

Như vậy dấu bằng xảy ra khi và chỉ khi $\dfrac{\sin A}{x} = \dfrac{\sin B}{y} = \dfrac{\sin C}{z}$ hay $\sin A : \sin B : \sin C = x : y : z$.

Bây giờ ta sử dụng bổ đề trên để giải bài toán của ta.

a) Ở đây $x = 3, y = 4, z = 5$ nên theo bổ đề có:

$$\frac{1}{3}\cos A + \frac{1}{4}\cos B + \frac{1}{5}\cos C \le \frac{3}{2\cdot 4\cdot 5} + \frac{4}{2\cdot 3\cdot 5} + \frac{5}{2\cdot 3\cdot 4} = \frac{5}{12}.$$

Vì rằng $a : b : c = \sin A : \sin B : \sin C$ và theo định lý Pitago, nên đối với $\triangle ABC$ vuông tại $C$, có các cạnh thỏa mãn $a : b : c = 3 : 4 : 5$ thì có dấu bằng.

b) Theo bổ đề ta có:

$$\cos A + \frac{1}{2}\cos B + \frac{1}{3}\cos C \le \frac{1}{2\cdot 2\cdot 3} + \frac{2}{2\cdot 1\cdot 3} + \frac{3}{2\cdot 1\cdot 2} = \frac{7}{6}.$$

Nếu ở đây có dấu bằng thì $\triangle ABC$ phải có $3$ cạnh tỷ lệ với $1, 2, 3$. Điều này không xảy ra vì tổng $2$ cạnh của một tam giác phải lớn hơn cạnh còn lại (mà ở đây $1 + 2 = 3$). Vậy ta phải có:

$$\cos A + \frac{1}{2}\cos B + \frac{1}{3}\cos C < \frac{7}{6}.$$

Với mọi số $\varepsilon > 0$ (chỉ cần xét với các số $\varepsilon > 0$ nhỏ tùy ý), ta xét dạng $\triangle ABC$ cân đỉnh $C$ sao cho $\cos A = 1 - \varepsilon/2 = \cos B$. Lúc đó dễ thấy $\cos C = \cos[\pi - (A + B)] > \cos(\pi - A) = -\cos A = \varepsilon/2 - 1$. Do vậy với dạng $\triangle ABC$ đó thì:

$$\cos A + \frac{1}{2}\cos B + \frac{1}{3}\cos C > \left(1 - \frac{\varepsilon}{2}\right) + \frac{1}{2}\left(1 - \frac{\varepsilon}{2}\right) + \frac{1}{3}\left(\frac{\varepsilon}{2} - 1\right) = \frac{7}{6} - \frac{7}{12}\varepsilon > \frac{7}{6} - \varepsilon \quad \text{(đ.p.c.m.).}$$

*Nhận xét (Tạ Văn Tự):* Một số bạn ở Ngô Quyền (Hải Phòng), Phan Châu Trinh (Đà Nẵng) và ĐHSP Hà Nội cũng có lời giải tốt.

## Bài 7/126

*Cho dãy số $x_1, x_2, \dots, x_{1982}$ với tính chất:*

*1) $x_1 = x_{1982} = 1$, và*

*2) $x_i = \dfrac{x_{i-1} + x_{i+1}}{i(1983 - i)} + 1$, với $i = 2, 3, \dots, 1981$.*

*Chứng minh rằng*

*a) $x_2 = x_{1981},\ x_3 = x_{1980}, \dots,\ x_{991} = x_{992}$;*

*b) $1 \le x_i < 1 + \dfrac{1}{1980}$.*

**Lời giải** *(của Trần Nam Dũng — lớp 11 CT trường Phan Châu Trinh, Đà Nẵng).*

a) Ta chứng minh dãy số thỏa mãn hai tính chất ở đầu bài tồn tại duy nhất: Đặt $x_2 = a + 1$ thì từ tính chất 2) suy ra

$$x_3 = 2 \cdot 1981\,a - 1.$$

Tiếp tục tính được

$$x_4 = 3 \cdot 1980\,(2 \cdot 1981\,a - 2) - a - 1, \quad \dots$$

Tóm lại, mọi $x_i$ là biểu thức bậc nhất của $a$ (với hệ số của $a$ dương). Mà $x_{1982} = 1$ (duy nhất) nên $a$ là duy nhất. Vậy mọi $x_i$ được xác định duy nhất.

Dãy số $x_{1982}, x_{1981}, \dots, x_2, x_1$ thỏa mãn tính chất đầu bài, vậy phải có

$$x_2 = x_{1981},\quad x_3 = x_{1980},\quad \dots,\quad x_{991} = x_{992}.$$

b) Đặt $m = \min\{x_1, x_2, \dots, x_{1982}\}$ thì nếu $m = x_i$ với $1 < i < 1982$ thì

$$m = x_i = \frac{x_{i-1} + x_{i+1}}{i(1983 - i)} + 1 \ge \frac{2m}{i(1983 - i)} + 1 \implies m \ge \frac{i(1983 - i)}{i(1983 - i) - 2} > 1 = x_1.$$

Vô lý! Vậy $m = x_1 = x_{1982} = 1$.

Đặt $M = \max\{x_1, x_2, \dots, x_{1982}\}$ thì dễ thấy $M \ne x_1$ và $x_{1982}$:

$$M = x_i = \frac{x_{i-1} + x_{i+1}}{i(1983 - i)} + 1 \le \frac{2M}{i(1983 - i)} + 1 < \frac{2M}{2 \cdot 1981} + 1$$

(do $2 \cdot 1981 < 3 \cdot 1980 < \dots < 991 \cdot 992$).

Vậy $M < \dfrac{M}{1981} + 1 \iff M < \dfrac{1981}{1980} = 1 + \dfrac{1}{1980}$.

Tóm lại $1 \le x_i < 1 + \dfrac{1}{1980}$ với mọi $i = 1, 2, \dots, 1982$.

*Nhận xét:* Các bạn khối chuyên ĐHSP Hà Nội, Phan Châu Trinh (Đà Nẵng) và ĐH Tổng hợp Hà Nội cũng có lời giải tốt.

## Bài 8/126

*Trong mặt phẳng cho đường tròn $(v)$ và một dây cung $AB$ tùy ý. Gọi $I$ là trung điểm của $AB$, $M$ và $N$ là hai điểm nằm trên $AB$ và đối xứng với nhau qua $I$. Lấy điểm $C$ tùy ý trên đường tròn; các đường thẳng $CM$ và $CN$ theo thứ tự cắt lại đường tròn $(v)$ ở $P$ và $Q$, đường thẳng $PQ$ cắt đường thẳng $AB$ ở $S$. Gọi $R$ là giao điểm thứ hai của $CI$ với đường tròn $(v)$. Chứng minh rằng đường thẳng $SR$ là tiếp tuyến của đường tròn $(v)$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/129/figures/fig-03-bai8-126.svg' | relative_url }}" alt="Hình vẽ Bài 8/126 chứng minh SR là tiếp tuyến của đường tròn (v)">
  <figcaption>Hình vẽ Bài 8/126</figcaption>
</figure>

**Lời giải.** Từ $Q$ kẻ đường thẳng song song với $AB$, cắt $CI$ ở $K$ và $CM$ ở $L$. Như vậy, do $IM = IN$ nên ta có $KL = KQ$. Gọi $T$ là trung điểm của $PQ$, thế thì $KT$ là đường trung bình của tam giác $QPL$, nên ta có $KT \parallel PL$ và do đó:

$$\widehat{MPQ} = \widehat{KTQ}.$$

Mặt khác, ta có $\widehat{CPQ} = \widehat{CRQ}$ do cùng chắn cung $CQ$ trong đường tròn $(v)$. Vậy suy ra $\widehat{KTQ} = \widehat{KRQ}$ và $TKRQ$ là một tứ giác nội tiếp. Trong tứ giác nội tiếp $TKRQ$ ta có:

$$\widehat{TRK} = \widehat{TQK} \quad \text{(góc nội tiếp cùng chắn cung } TK\text{)}.$$

Do $QL \parallel AB$ nên ta có $\widehat{TQK} = \widehat{TSI}$, suy ra $\widehat{TRK} = \widehat{TSI}$ và tứ giác $TRSI$ nội tiếp được. Vì $I$ là trung điểm của $AB$, $T$ là trung điểm của $PQ$ nên $OI \perp AB$, $OT \perp PQ$ và do đó các điểm $I, T$ nằm trên đường tròn đường kính $OS$. Điểm $R$ nằm trên đường tròn ngoại tiếp tam giác $ITS$, nên $R$ cũng nằm trên đường tròn đường kính $SO$, nghĩa là $OR \perp RS$ và vì vậy $SR$ là tiếp tuyến của đường tròn $(v)$ tại $R$.

*Nhận xét (Nguyễn Đăng Phất):* Số bạn tham gia giải bài này ít; các bạn ở ĐHTH Hà Nội, ĐHSP Hà Nội và Phan Châu Trinh (Đà Nẵng) có lời giải gọn. Phân tích kỹ đề toán ta thấy chỉ dùng trung điểm $I$ để suy ra $OI \perp AB$, do đó có thể tổng quát hóa bằng cách thay dây cung $AB$ bởi đường thẳng $d$ bất kỳ và $I$ là hình chiếu vuông góc của tâm $O$ lên $d$. Ngoài ra, có thể chuyển sang dạng «động» khi $C$ chuyển động trên $(v)$: điểm $S = d \cap PQ$ chuyển động trên $d$, nhưng hai tiếp tuyến $SR, SR'$ kẻ từ $S$ đến $(v)$ có tính chất là đường thẳng nối $C$ với một trong hai tiếp điểm ($R$ hoặc $R'$) luôn đi qua điểm cố định $I$ hoặc song song với $d$. Đề nghị các bạn giải tiếp dạng «động» này.

## Bài 9/126

*Trong mặt phẳng cho bốn điểm phân biệt $A, B, C, D$. Dựng một hình chữ nhật có mỗi cạnh (hoặc phần kéo dài của cạnh đó) đi qua một trong các điểm đã cho và sao cho tỷ số hai kích thước bằng một số (dương) $k$ cho trước.*

*Bài toán có thể có vô số lời giải được không? Trong trường hợp đó hãy tìm quỹ tích tâm của các hình chữ nhật ấy.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/129/figures/fig-03-bai9-126.svg' | relative_url }}" alt="Hình vẽ Bài 9/126 dựng hình chữ nhật MNPQ có tỷ số k=2 đi qua A, B, C, D">
  <figcaption>Hình vẽ Bài 9/126 (minh họa với $k = 2$)</figcaption>
</figure>

**Lời giải.**

a) *Phân tích.* Giả sử đã dựng được một hình chữ nhật $MNPQ$ thỏa mãn đề bài, sao cho $(MN) \ni A$, $(NP) \ni B$, $(PQ) \ni C$, $(QM) \ni D$ và $MQ/MN = k$. (Trong hình vẽ lấy $k = 2$.) Ta dựng đường thẳng $Au \perp BD$, cắt $PQ$ ở $E$, rồi kẻ $AH \perp PQ$, $BK \perp MQ$. Dễ thấy rằng:

$$\triangle AEH \sim \triangle BDK,$$

do đó

$$\frac{AE}{BD} = \frac{AH}{BK} = \frac{MQ}{MN} = k,$$

suy ra $AE = k\,BD$ (xác định), từ đó điểm $E$ được hoàn toàn xác định trên $Au$. Suy ra cách dựng sau.

b) *Cách dựng:*

- Trước hết, dựng $Au \perp BD$.
- Trên $Au$ lấy điểm $E$, xác định bởi $AE = k\,BD$, rồi nối $CE$.
- Qua $A$ dựng $Ax \parallel (CE)$, qua $B$ dựng $By \perp CE$, qua $D$ dựng $Dt \perp CE$.
- Cuối cùng, được các giao điểm:

$$M = Ax \cap Dt,\quad N = Ax \cap By,\quad P = (CE) \cap By,\quad Q = (CE) \cap Dt.$$

c) *Chứng minh.* Dễ dàng chứng minh được rằng nếu $E \ne C$ và nếu $Ax \not\equiv (CE)$ thì $MNPQ$ dựng được như trên là một hình chữ nhật có các cạnh (hoặc cạnh kéo dài) $MN, NP, PQ, QM$ lần lượt đi qua các điểm $A, B, C, D$ cho trước và có tỉ số các kích thước $MQ : MN = k$. (Đề nghị các bạn kiểm tra lại.)

d) *Biện luận.* Bài toán có lời giải hay không tùy thuộc ở tất cả các phép dựng nêu trên có thực hiện được hay không. Phân tích kỹ từng bước dựng ta thấy rằng: Trước hết, đường thẳng $Au$ luôn luôn dựng được và duy nhất, điểm $E$ luôn luôn dựng được và có $2$ điểm như vậy (ở về hai phía của $A$ trên $Au$ và cùng cách $A$ một khoảng bằng $k\,BD$). Sau nữa, đường thẳng $CE$ phải xác định và $Ax$ phải $\not\equiv (CE)$, nghĩa là $E$ phải $\ne C$, hơn nữa $E$ phải $\notin (AC)$. Ta có kết quả sau đây:

1) Nếu $AC$ không vuông góc với $BD$ (suy ra $E \ne C$, $(CE)$ xác định và duy nhất, và cũng suy ra $E \notin (AC)$, từ đó $Ax \not\equiv (CE)$) thì bài toán có $2$ lời giải.

2) Nếu $AC \perp BD$ và $AC \ne k\,BD$ (suy ra $E \in (AC)$, tuy $E \ne C$, nhưng khi đó $Ax \equiv (CE)$), bài toán không có lời giải.

3) Nếu $AC \perp BD$, đồng thời $AC = k\,BD$ (suy ra $E \equiv C$ và do đó bất kỳ đường thẳng nào qua $C$ cũng đóng được vai trò của đường thẳng $(CE)$ và chứa cạnh $PQ$ của hình chữ nhật phải dựng), bài toán có vô số lời giải.

Trong trường hợp này, ta thấy rằng các trục đối xứng của mỗi hình chữ nhật ấy luôn luôn đi qua các điểm cố định là các trung điểm $R$ và $S$ của các đoạn thẳng $AC, BD$ và vì vậy, dễ dàng suy ra quỹ tích giao điểm $O$ của các trục đó (tâm của các hình chữ nhật) là một đường tròn, đó là *đường tròn đường kính $RS$*.

*Nhận xét (Nguyễn Đăng Phất):* Kết quả biện luận trên còn phụ thuộc vào hai sự lựa chọn chủ quan: (1) thứ tự $4$ điểm $A, B, C, D$ nằm trên các cạnh liên tiếp — có $3$ cách chọn hai cặp điểm đối diện: $(A, C; B, D)$, $(A, B; C, D)$, $(A, D; B, C)$; và (2) tỉ số hai kích thước có thể chọn là $k$ hoặc $1/k$ (khi $k \ne 1$). Do đó, khi có hữu hạn lời giải thì số lời giải tối đa có thể đạt được là $12$. Bài toán sẽ vô nghiệm khi $ABCD$ là tứ diện trực tâm phẳng (các cặp cạnh đối diện vuông góc) và tỉ số các cạnh đối diện khác $k$ và khác $1/k$. Các bạn ở ĐHTH Hà Nội và ĐHSP Hà Nội có lời giải tốt nhất.

## Bài 10/126

*Cho tam giác $ABC$. Tìm trong không gian một điểm $D$ sao cho $ABCD$ là một tứ diện trực tâm, đồng thời từ ba đoạn thẳng $DA, DB, DC$ có thể dựng được một tam giác tương đương với tam giác $ABC$.*

**Lời giải.** Trong đề bài đã đăng, đã định nghĩa tứ diện trực tâm là tứ diện có các cạnh đối vuông góc. Còn có thể định nghĩa tứ diện trực tâm là tứ diện mà hình chiếu của mỗi đỉnh trên mặt đối diện trùng với trực tâm của mặt. Các bạn hãy tự chứng minh hai định nghĩa đó là tương đương.

Như vậy để giải xong bài toán là tìm được tất cả các điểm $D$ trên đường thẳng $\Delta$ vuông góc với mặt phẳng của tam giác $ABC$ và đi qua trực tâm $H$ của tam giác, sao cho từ ba đoạn thẳng $DA, DB, DC$ có thể dựng được một tam giác có diện tích bằng diện tích $\triangle ABC$.

Đặt $BC = a$, $CA = b$, $AB = c$, $DA = x$, $DB = y$, $DC = z$, $HA = x'$, $HB = y'$, $HC = z'$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/129/figures/fig-03-bai10-126.svg' | relative_url }}" alt="Tứ diện trực tâm ABCD với trực tâm H của đáy ABC trong Bài 10/126">
  <figcaption>Tứ diện trực tâm $ABCD$</figcaption>
</figure>

Dễ dàng chứng minh được

$$x'^2 + a^2 = y'^2 + b^2 = z'^2 + c^2 = 4R^2. \qquad (1)$$

Từ đó dễ chứng minh được với mọi $D$ trên $\Delta$ thì

$$x^2 + a^2 = y^2 + b^2 = z^2 + c^2. \qquad (2)$$

Nếu từ $x, y, z$ có thể dựng được một tam giác thì diện tích $S$ của tam giác đó thỏa mãn đẳng thức:

$$\begin{aligned}
16S^2 &= (x + y + z)(y + z - x)(z + x - y)(x + y - z) \\
&= (y^2 + z^2 - x^2)x^2 + (z^2 + x^2 - y^2)y^2 + (x^2 + y^2 - z^2)z^2.
\end{aligned}$$

Mặt khác diện tích $S_0$ của tam giác $ABC$ thỏa mãn đẳng thức:

$$16S_0^2 = (b^2 + c^2 - a^2)a^2 + (c^2 + a^2 - b^2)b^2 + (a^2 + b^2 - c^2)c^2.$$

Vậy để hai tam giác có diện tích bằng nhau thì cần và đủ là:

$$\begin{aligned}
&(y^2 + z^2 - x^2)x^2 + (z^2 + x^2 - y^2)y^2 + (x^2 + y^2 - z^2)z^2 \\
&\qquad = (b^2 + c^2 - a^2)a^2 + (c^2 + a^2 - b^2)b^2 + (a^2 + b^2 - c^2)c^2. \qquad (3)
\end{aligned}$$

Sau khi biến đổi thì hệ hai phương trình $(2)$ và $(3)$ tương đương với hệ

$$\begin{cases}
x^2 + a^2 = y^2 + b^2 = z^2 + c^2 \\
x^2 + y^2 + z^2 = a^2 + b^2 + c^2.
\end{cases} \qquad (*)$$

Khi giải hệ này các bạn thấy hệ luôn có nghiệm dương duy nhất:

$$x = \sqrt{\frac{2b^2 + 2c^2 - a^2}{3}}, \qquad y = \sqrt{\frac{2c^2 + 2a^2 - b^2}{3}}, \qquad z = \sqrt{\frac{2a^2 + 2b^2 - c^2}{3}},$$

và nghiệm này thỏa mãn bất đẳng thức tam giác (các bạn có thể chứng minh dễ dàng bằng cách chú ý $x, y, z$ là nghiệm của $(3)$ nên phải có $(x + y + z)(y + z - x)(z + x - y)(x + y - z) > 0$).

Như vậy những điểm $D$ trên $\Delta$ thỏa mãn hệ $(*)$ là những điểm cần tìm và nếu có thì chỉ có hai điểm đối xứng nhau qua $H$ và xác định bởi:

$$\begin{aligned}
DH^2 &= x^2 - x'^2 = x^2 - (4R^2 - a^2) \\
&= \frac{2b^2 + 2c^2 - a^2}{3} + a^2 - 4R^2 \\
&= \frac{2(a^2 + b^2 + c^2)}{3} - 4R^2 \\
\implies DH &= \sqrt{\frac{2(a^2 + b^2 + c^2)}{3} - 4R^2}.
\end{aligned}$$

*Biện luận:* Ta đã có với mọi $D$ trên $\Delta$ thì

$$x^2 + a^2 = y^2 + b^2 = z^2 + c^2,$$

nên điều kiện để có nghiệm là trên $\Delta$ có điểm $D$ không trùng với $H$ thỏa mãn

$$x^2 + y^2 + z^2 = a^2 + b^2 + c^2. \qquad (4)$$

- Nếu $x'^2 + y'^2 + z'^2 \ge a^2 + b^2 + c^2$ thì không thể có $(4)$, bao giờ cũng vô nghiệm.
- Nếu $x'^2 + y'^2 + z'^2 < a^2 + b^2 + c^2$ thì bao giờ cũng có hai điểm $D$ đối xứng nhau qua $H$ thỏa mãn $(4)$, vì tổng $x^2 + y^2 + z^2$ tăng dần từ $x'^2 + y'^2 + z'^2$ đến $\infty$ khi $D$ chạy trên $\Delta$ từ $H$ và xa dần $H$, phải có vị trí để tổng đó bằng $a^2 + b^2 + c^2$.

Điều kiện $x'^2 + y'^2 + z'^2 < a^2 + b^2 + c^2$ tương đương với

$$(4R^2 - a^2) + (4R^2 - b^2) + (4R^2 - c^2) < a^2 + b^2 + c^2$$
$$\iff R^2 < \frac{a^2 + b^2 + c^2}{6} \iff \sin^2 A + \sin^2 B + \sin^2 C > \frac{3}{2}.$$

*Nhận xét (Nguyễn Đăng Phất):* Các bạn Đặng Trường Sơn (12 CT ĐHTH Hà Nội) và Nguyễn Văn Minh (12/1 Phan Châu Trinh, Đà Nẵng) có lời giải tương đối tốt; một số bạn có thiếu sót là không đề cập đến bất đẳng thức tam giác.
