---
layout: thtt_article
title: "Giải bài kì trước (Các bài của số 333)"
slug: "12-giai-bai-ky-truoc-333"
section: "Giải bài kì trước"
author: "Ban Biên tập THTT"
issue: 337
month: "07"
year: 2005
magazine_pages: "18–26"
pages: "18–26"
lang: vi
permalink: /thtt/337/12-giai-bai-ky-truoc-333/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/337/photos/banner-giai-bai-ky-truoc.webp' | relative_url }}" alt="Chuyên mục Giải bài kì trước">
</figure>

## Bài T1/333 (Lớp 6)

*Viết các phân số với tử số, mẫu số dương theo thứ tự như sau:*

$$\frac{1}{1},\ \frac{2}{1},\ \frac{1}{2},\ \frac{3}{1},\ \frac{1}{3},\ \frac{4}{1},\ \frac{3}{2},\ \frac{2}{3},\ \frac{1}{4},\ \dots,\ \frac{n}{1},\ \frac{n-1}{2},\ \dots,\ \frac{n-k}{k+1},\ \dots,\ \frac{2}{n-1},\ \frac{1}{n},\ \dots,$$

*sao cho trong dãy không có phân số $\dfrac{m}{m}$ với mọi $m > 1$. Hỏi trong dãy trên phân số $\dfrac{2004}{2005}$ đứng ở vị trí thứ bao nhiêu?*

**Lời giải.** Ta chia dãy trên ra thành các nhóm như sau:

$$\left(\frac{1}{1}\right),\ \left(\frac{2}{1}, \frac{1}{2}\right),\ \left(\frac{3}{1}, \frac{1}{3}\right),\ \left(\frac{4}{1}, \frac{3}{2}, \frac{2}{3}, \frac{1}{4}\right),\ \dots,\ \left(\frac{n}{1}, \frac{n-1}{2}, \dots, \frac{n-k}{k+1}, \dots, \frac{2}{n-1}, \frac{1}{n}\right),\ \dots$$

- Nhóm thứ nhất gồm $1$ phân số có tổng của tử số và mẫu số bằng $2$.
- Nhóm thứ hai gồm $2$ phân số có tổng của tử số và mẫu số bằng $3$.
- Nhóm thứ ba gồm $2$ phân số có tổng của tử số và mẫu số bằng $4$.
- Nhóm thứ tư gồm $4$ phân số có tổng của tử số và mẫu số bằng $5$.
- $\dots$
- Nhóm thứ $n$ gồm các phân số có tổng của tử số và mẫu số bằng $n + 1$. Trong đó:
  - Nếu $n$ chẵn thì nhóm thứ $n$ có $n$ phân số.
  - Nếu $n > 1$ và $n$ lẻ thì nhóm thứ $n$ có $n - 1$ phân số.

Phân số $\dfrac{2004}{2005}$ thuộc nhóm thứ $4008$. Để ý rằng trong dãy $2, 3, 4, 5, \dots, 4007$ có $2003$ số lẻ. Do đó, tổng số phân số có trong các nhóm thứ $1, 2, 3, 4, 5, \dots, 4007$ là:

$$1 + 2 + (3 - 1) + 4 + (5 - 1) + \dots + 4006 + (4007 - 1) = (1 + 2 + 3 + \dots + 4007) - 2003 = \frac{4007 \cdot 4008}{2} - 2003 = 8028025.$$

Trong nhóm thứ $4008$, mẫu số của các phân số lần lượt là $1, 2, 3, \dots, 2005, \dots$ nên phân số $\dfrac{2004}{2005}$ đứng ở vị trí thứ $2005$ trong nhóm này. Vậy số thứ tự của $\dfrac{2004}{2005}$ trong dãy đã cho là $8028025 + 2005 = 8030030$.

*Nhận xét.* Hầu hết các bạn có lời giải đúng đều theo cách trên. Một số bạn chỉ quan sát hai nhóm đầu nên nhầm số phân số trong nhóm $n$ là $n$, hoặc cho rằng mẫu số của mỗi phân số luôn là số thứ tự của nó trong nhóm (thực ra chỉ đúng với nhóm thứ nhất và các nhóm thứ chẵn). *(Tòa soạn biểu dương các bạn có lời giải tốt từ Nghệ An, Hà Nội, Phú Thọ, Khánh Hòa, Nam Định, Thái Nguyên, Hải Phòng, Hòa Bình, Hà Tây, Hà Tĩnh, Hưng Yên, Hải Dương, Vĩnh Phúc.)*

*Nguyễn Anh Dũng*

---

## Bài T2/333 (Lớp 7)

*Cho tam giác $ABC$ với đường cao $AH$. Gọi $M$ và $N$ lần lượt là chân đường vuông góc hạ từ $H$ đến $AB$ và $AC$. Chứng minh rằng nếu $BM = CN$ thì tam giác $ABC$ cân với đáy $BC$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/337/figures/giai-t2-333.svg' | relative_url }}" alt="Hình vẽ giải bài T2/333">
  <figcaption>Hình vẽ Bài T2/333</figcaption>
</figure>

**Lời giải.** Giả sử tam giác $ABC$ không cân. Không ảnh hưởng đến tính tổng quát, ta có thể giả sử $AB > AC$. Khi đó $HB > HC$ (liên hệ giữa hình chiếu và đường xiên).

Ta có $BH^2 = BM^2 + HM^2$ (định lí Pi-ta-go trong tam giác vuông $BMH$); $CH^2 = CN^2 + HN^2$ (định lí Pi-ta-go), mà $BM = CN$ (giả thiết), suy ra $HM > HN$ $(1)$.

Ta lại có $\begin{cases} AH^2 = AM^2 + HM^2 \\ AH^2 = AN^2 + HN^2 \end{cases}$, mà từ $(1)$ có $HM > HN$ nên $AM < AN$.

Kết hợp với điều kiện $BM = CN$, suy ra $AB < AC$, mâu thuẫn với điều giả sử trên. Vậy tam giác $ABC$ cân với đáy $BC$.

*Nhận xét.* Bài toán không khó, hầu hết các bạn áp dụng định lí Pi-ta-go và chứng minh phản chứng; một số bạn dùng so sánh cạnh và góc nhưng chưa xét đủ hai trường hợp ($H$ nằm trong và nằm ngoài đoạn $BC$). *(Tòa soạn biểu dương các bạn có lời giải tốt nhất từ Vĩnh Phúc, Hà Nội, Phú Thọ, Nghệ An, Hà Tĩnh.)*

*Nguyễn Xuân Bình*

---

## Bài T3/333

*Tìm mọi cặp số nguyên dương $x, y$ sao cho $\dfrac{x^4 + 2}{x^2y + 1}$ là số nguyên dương.*

**Lời giải** *(của bạn Võ Văn Tuấn, 8A5, THCS Nguyễn Du, Krông Buk, Đăk Lăk)*.

Đặt $\dfrac{x^4 + 2}{x^2y + 1} = a$ với $a$ là số nguyên dương thì $x^4 + 2 = a(x^2y + 1)$ hay

$$x^2(x^2 - ay) = a - 2. \qquad (1)$$

Xét 3 trường hợp sau:
1. Nếu $a = 1$ thì từ $(1)$ có $x^2(x^2 - y) = -1$, suy ra $x^2 = 1$ và $1 - y = -1$ nên có nghiệm $x = 1, y = 2$.
2. Nếu $a = 2$ thì từ $(1)$ có $x^2(x^2 - 2y) = 0$, suy ra $x^2 = 2y$ nên có nghiệm $x = 2k, y = 2k^2$ với $k$ là số nguyên dương.
3. Nếu $a > 2$ thì từ $(1)$ có $a - 2 > 0$ và $(a - 2) \ \vdots\ x^2$ nên $a \ge x^2 + 2 > x^2$, từ đó $0 < x^2 - ay < x^2 - x^2y \le 0$. Điều này không xảy ra.

Vậy cặp số nguyên dương $(x, y)$ thỏa mãn đề bài là $(1, 2)$ và $(2k, 2k^2)$, trong đó $k$ là số nguyên dương.

*Nhận xét.* Nhiều bạn đã dùng tính chất chia hết nhưng chưa kết hợp đánh giá hai vế của $(1)$ nên lập luận dài hơn. *(Tòa soạn biểu dương các bạn có lời giải đúng từ Phú Thọ, Vĩnh Phúc, Bắc Ninh, Hà Tây, Hà Nội, Nam Định, Hải Dương, Thanh Hóa, Nghệ An, Hà Tĩnh, Quảng Trị, Quảng Ngãi, Khánh Hòa, TP Hồ Chí Minh, Bạc Liêu.)*

*Việt Hải*

---

## Bài T4/333

*Giải phương trình*

$$16x^4 + 5 = 6\sqrt[3]{4x^3 + x}. \qquad (1)$$

**Lời giải.** Vì $16x^4 + 5 > 0$ nên $6\sqrt[3]{4x^3 + x} > 0$, do đó $x > 0$. Áp dụng BĐT Cô-si cho 3 số dương $4x,\ 4x^2 + 1,\ 2$, ta có:

$$6\sqrt[3]{4x^3 + x} = 3\sqrt[3]{4x(4x^2 + 1)\cdot 2} \le 4x + 4x^2 + 1 + 2 = 4x^2 + 4x + 3. \qquad (2)$$

Từ $(1)$ và $(2)$ suy ra:

$$16x^4 + 5 \le 4x^2 + 4x + 3 \Leftrightarrow 8x^4 - 2x^2 - 2x + 1 \le 0 \Leftrightarrow (2x - 1)^2(2x^2 + 2x + 1) \le 0 \Leftrightarrow (2x - 1)^2 \le 0 \qquad (3)$$

(do $2x^2 + 2x + 1 > 0$ với mọi $x$). Lại vì $(2x - 1)^2 \ge 0$ với mọi $x$, nên từ $(3)$ suy ra $2x - 1 = 0 \Leftrightarrow x = \dfrac{1}{2}$ (thỏa mãn $(1)$).

Vậy phương trình đã cho có nghiệm duy nhất $x = \dfrac{1}{2}$.

*Nhận xét.* Tất cả các bạn tham gia đều có lời giải đúng, đa số theo cách trên. *(Biểu dương các bạn có lời giải ngắn gọn từ Hà Nội, Bắc Ninh, Vĩnh Phúc, Nam Định, Quảng Bình, Hải Dương, Hà Tây.)*

*Trần Hữu Nam*

---

## Bài T5/333

*Chứng minh bất đẳng thức sau*

$$\frac{a + b}{ab + c^2} + \frac{b + c}{bc + a^2} + \frac{c + a}{ca + b^2} \le \frac{1}{a} + \frac{1}{b} + \frac{1}{c} \qquad (1)$$

*trong đó $a, b, c$ là các số thực dương.*

**Lời giải.** Kí hiệu vế trái của $(1)$ là $A$, vế phải của $(1)$ là $B$. Xét hiệu:

$$A - B = \left(\frac{a + b}{ab + c^2} - \frac{1}{c}\right) + \left(\frac{b + c}{bc + a^2} - \frac{1}{a}\right) + \left(\frac{c + a}{ca + b^2} - \frac{1}{b}\right)$$

$$= \frac{(a - c)(c - b)}{(ab + c^2)c} + \frac{(b - a)(a - c)}{(bc + a^2)a} + \frac{(c - b)(b - a)}{(ca + b^2)b}.$$

Do vai trò của $a, b, c$ trong $(1)$ là bình đẳng nên ta giả sử $a \ge b \ge c > 0$. Khi đó $(b - a)(a - c) \le 0$; $(c - b)(b - a) \ge 0$ và $c^3 \le b^3 \Rightarrow abc + c^3 \le abc + b^3 \Rightarrow \dfrac{(c - b)(b - a)}{(ca + b^2)b} \le \dfrac{(c - b)(b - a)}{(ab + c^2)c}$.

Suy ra:

$$A - B \le \frac{(a - c)(c - b)}{(ab + c^2)c} + \frac{(c - b)(b - a)}{(ab + c^2)c} + \frac{(b - a)(a - c)}{(bc + a^2)a} = \frac{-(c - b)^2}{(ab + c^2)c} + \frac{(b - a)(a - c)}{(bc + a^2)a} \le 0.$$

Vậy BĐT $(1)$ đã được chứng minh. Đẳng thức xảy ra khi và chỉ khi $a = b = c$.

*Nhận xét.* Không ít bạn đã mắc sai lầm khi đánh giá sai chiều như $a \ge b \Rightarrow ab + c^2 \ge a^2 + c^2$ hoặc $\dfrac{a^2 + 2ab + b^2}{4ab} \le \dfrac{4ab}{4ab}$. *(Biểu dương các bạn có lời giải tốt từ Nam Định, Thanh Hóa, Hà Nội, Nghệ An, Khánh Hòa.)*

*Phạm Thị Bạch Ngọc*

---

## Bài T6/333

*Cho tam giác $ABC$ với trực tâm $H$ ($H$ khác $A, B, C$) và $M$ là trung điểm của $BC$. Đường thẳng đi qua $H$ vuông góc với $HM$ cắt đường thẳng $AB$ ở $E$ và cắt đường thẳng $AC$ ở $F$. Chứng minh rằng tam giác $MEF$ cân với đáy $EF$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/337/figures/giai-t6-333.svg' | relative_url }}" alt="Hình vẽ giải bài T6/333">
  <figcaption>Hình vẽ Bài T6/333</figcaption>
</figure>

**Lời giải** *(dựa theo bạn Nguyễn Tiến Thanh, 9C, THCS Nguyễn Quang Bích, Tam Nông, Phú Thọ)*.

Xét hai trường hợp sau:
- **Trực tâm $H$ nằm trong $\triangle ABC$:** Gọi $O$ là tâm đường tròn ngoại tiếp $\triangle ABC$. Nối $AO$ cắt đường tròn $(O)$ tại $D$, khi đó $DC \perp AC$, mà $BH \perp AC$, suy ra $BH \parallel CD$. Tương tự có $CH \parallel BD$. Do đó tứ giác $BHCD$ là hình bình hành $\Rightarrow H, M, D$ thẳng hàng và $\widehat{HBD} = \widehat{HCD}$ $(1)$.
  Vì các tứ giác $BEHD$, $CFHD$ nội tiếp được một đường tròn nên $\widehat{HBD} = \widehat{DEH}$; $\widehat{HCD} = \widehat{DFH}$ $(2)$.
  Từ $(1)$, $(2)$ suy ra $\widehat{DEH} = \widehat{DFH}$ hay $\triangle DEF$ cân với đáy $EF$. Do đó $\triangle MEF$ cân với đáy $EF$, suy ra $ME = MF$.
- **Trực tâm $H$ nằm ngoài $\triangle ABC$:** Trong trường hợp này thì $\widehat{HED} = 180^\circ - \widehat{HBD} = 180^\circ - \widehat{HCD} = \widehat{HFD}$. Lập luận tương tự như trên ta cũng có $ME = MF$.

*Nhận xét.* Bài T6/333 tương tự như bài toán "Con bướm" nên có nhiều lời giải (bạn Hồ Minh Tấn, 9C, THCS Lê Thánh Tông, Thọ Xuân, Thanh Hóa đưa ra 4 lời giải khác nhau). Bạn Hoàng Thị Hoài (8C, THCS Anh Sơn, Nghệ An) đề xuất thêm bài toán: *Giả sử $H$ là trực tâm $\triangle ABC$, đường thẳng qua $H$ cắt $AB, AC$ tại $E, F$; đường thẳng vuông góc với $EF$ tại $H$ cắt $BC$ tại $M$. Chứng minh $\triangle MEF$ cân tại $M$ khi và chỉ khi $EH = FH$.* *(Tòa soạn biểu dương các bạn có lời giải tốt từ Hà Nội, Phú Thọ, Hà Tây, Nam Định, Thanh Hóa, Hà Tĩnh, Thừa Thiên – Huế, Quảng Nam, Đà Nẵng, Khánh Hòa, TP Hồ Chí Minh, Nghệ An.)*

*Hồ Quang Vinh*

---

## Bài T7/333

*Lấy điểm $M$ nằm trong hình chữ nhật $ABCD$ cho trước. Kẻ $CE \perp BM$ tại $E$, kẻ $DF \perp AM$ tại $F$. Gọi $N$ là giao điểm của $CE$ và $DF$. Tìm quỹ tích trung điểm của $MN$ khi điểm $M$ di chuyển bên trong hình chữ nhật $ABCD$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/337/figures/giai-t7-333.svg' | relative_url }}" alt="Hình vẽ giải bài T7/333">
  <figcaption>Hình vẽ Bài T7/333</figcaption>
</figure>

**Lời giải.**

- **Phần thuận:** Gọi $H$ là trung điểm của $MN$. Vẽ $\triangle CM'D = \triangle AMB$ ($M'$ nằm trong hình chữ nhật $ABCD$). Ta có $\widehat{M'CD} = \widehat{MAB} = \widehat{ADF}$, nên $CM' \perp ND$. Tương tự $DM' \perp CN$. Suy ra $M'$ là trực tâm của $\triangle NCD$. Vậy $NM' \perp CD$ tại $Y$. Suy ra $\triangle BMX = \triangle M'DY$ nên $MX = DY$, hay khoảng cách từ $M$ đến $BC$ bằng khoảng cách từ $N$ đến $AD$. Vậy $H$ di chuyển trên đường trung trực của $DC$.
- **Giới hạn:** Gọi trung điểm của $DC$ là $Z$. $N'$ là giao điểm của các đường vuông góc từ $C$ và $D$ theo thứ tự đến $BZ$ và $AZ$. Trung điểm của $ZN'$ là $H'$. Khi đó $H$ thuộc tia $H'N'$.
- **Phần đảo:** Lấy $H$ bất kì thuộc tia $H'N'$. Gọi $E'$ và $F$ là hai điểm thuộc nửa đường tròn đường kính $AD$ (nằm trong $ABCD$) sao cho $HE' = HF$, $E'$ không trùng $F$. Vẽ $E$ đối xứng với $E'$ qua $H'N'$. $M$ là giao của $AF$ và $BE$; $N$ là giao của $DF$ và $CE$. $O$ là trung điểm của $MN$. Suy ra $OE = OF$, $O \in H'N'$ (vì $M, E, F$ thỏa mãn phần thuận). $HE = HF$, $H$ thuộc $H'N'$ nên $H \equiv O$, hoặc $EF \perp H'N'$ (khi đó $E' \equiv F$, vô lí). Vậy $H \equiv O$ hay $H$ là trung điểm của $MN$.

**Kết luận:** Quỹ tích trung điểm $H$ là tia $H'N'$ thuộc trung trực của $DC$.

*Nhận xét.* Giải tốt bài này gồm các bạn Võ Văn Tuấn (Đăk Lăk), Trương Xuân Nhã (Quảng Trị), Hoàng Đức Ý (Thanh Hóa).

*Vũ Kim Thủy*

---

## Bài T8/333

*Chứng minh rằng với bất kì số nguyên dương $n$ thì hiệu*

$$S_n = \left(\sum_{k=1}^n \left[\frac{n}{k}\right]\right) - \left[\sqrt{n}\right]$$

*là số nguyên chẵn, trong đó kí hiệu $[x]$ chỉ phần nguyên của $x$.*

**Lời giải** *(dựa trên lời giải của bạn Trịnh Văn Nam, 10A1, THPT chuyên Phan Bội Châu, Nghệ An và Lê Công Truyền, 11A1, THPT chuyên Vĩnh Phúc)*.

Ta chứng minh bằng quy nạp theo $n$. Với $n = 1$ khẳng định đúng do $S_1 = 0$. Giả sử $S_n$ chẵn.

Dễ thấy:

$$\left[\sqrt{n+1}\right] - \left[\sqrt{n}\right] = \begin{cases} 0 & \text{nếu } n+1 \text{ không chính phương} \\ 1 & \text{nếu } n+1 \text{ chính phương.} \end{cases}$$

Ta có:

$$S = S_{n+1} - S_n = \sum_{k=1}^{n+1} \left(\left[\frac{n+1}{k}\right] - \left[\frac{n}{k}\right]\right) - \left(\left[\sqrt{n+1}\right] - \left[\sqrt{n}\right]\right) = A - \left(\left[\sqrt{n+1}\right] - \left[\sqrt{n}\right]\right)$$

(cùng tính chẵn lẻ với $A + \left[\sqrt{n+1}\right] - \left[\sqrt{n}\right]$), trong đó $A$ là số ước dương của $n + 1$.

Giả sử $n + 1 = p_1^{\alpha_1}p_2^{\alpha_2}\cdots p_t^{\alpha_t} \Rightarrow A = (\alpha_1 + 1)\cdots(\alpha_t + 1)$.
- Nếu $\alpha_i$ chẵn ($\forall i$) thì $n + 1$ là số chính phương, $A$ là số lẻ do đó $S$ chẵn, suy ra $S_{n+1} = S + S_n$ là chẵn.
- Nếu $\exists \alpha_j$ lẻ thì $A$ chẵn và $\left[\sqrt{n+1}\right] - \left[\sqrt{n}\right] = 0$, do đó $S = A$ chẵn, suy ra $S_{n+1} = S + S_n$ là chẵn.

*Nhận xét.* Bài toán có thể giải trực tiếp bằng cách chứng minh $S_n = 2|T_n|$, trong đó $T_n = \{(x, y) \mid x < y,\ xy \le n\}$ (lời giải của bạn Nguyễn Mạnh An, 10A1, THPT chuyên Hà Nam). *(Biểu dương các bạn có lời giải tốt từ Thừa Thiên – Huế, Hải Dương, Quảng Nam, Thanh Hóa, ĐHSP Hà Nội, PTNK ĐHQG TP. HCM.)*

*Đặng Hùng Thắng*

---

## Bài T9/333

*Giải hệ phương trình:*

$$\begin{cases} x^2(x + 1) = 2(y^3 - x) + 1 \\ y^2(y + 1) = 2(z^3 - y) + 1 \\ z^2(z + 1) = 2(x^3 - z) + 1 \end{cases}$$

**Lời giải** *(của đa số các bạn)*.

Viết hệ đã cho dưới dạng:

$$\begin{cases} x^3 + x^2 + 2x = 2y^3 + 1 \\ y^3 + y^2 + 2y = 2z^3 + 1 \\ z^3 + z^2 + 2z = 2x^3 + 1 \end{cases} \quad \text{hay} \quad \begin{cases} f(x) = g(y) & (1) \\ f(y) = g(z) & (2) \\ f(z) = g(x) & (3) \end{cases}$$

trong đó $f(t) = t^3 + t^2 + 2t$ và $g(t) = 2t^3 + 1$. Nhận xét rằng $f(t), g(t)$ là hàm đồng biến trên $\mathbb{R}$ vì $f'(t) = 3t^2 + 2t + 2 > 0$, $g'(t) = 6t^2 \ge 0,\ \forall t \in \mathbb{R}$.

Giả sử $(x, y, z)$ thỏa mãn hệ đã cho và không giảm tổng quát có thể coi $x \ge y$. Khi đó từ $(1)$ và $(2)$ suy ra $g(y) \ge g(z)$ hay $y \ge z$. Từ đó, từ $(2)$ và $(3)$ suy ra $g(z) \ge g(x)$ hay $z \ge x$. Suy ra $x = y = z$.

Vậy hệ đã cho tương đương với hệ

$$\begin{cases} x = y = z \\ h(x) = 0 \end{cases} \qquad (4)$$

trong đó $h(t) = t^3 - t^2 - 2t + 1$. Nhận xét rằng $h(t)$ liên tục trên $\mathbb{R}$ và $h(-2) < 0$, $h(0) > 0$, $h(1) < 0$, $h(2) > 0$ nên phương trình $h(t) = 0$ có cả ba nghiệm phân biệt đều nằm trong $(-2, 2)$. Đặt $x = 2\cos u$ với $u \in (0, \pi)$. Khi đó $\sin u \ne 0$ và $(4)$ có dạng:

$$\begin{cases} x = y = z = 2\cos u,\ u \in (0, \pi) \\ 8\cos^3 u - 4\cos^2 u - 4\cos u + 1 = 0 \end{cases} \Leftrightarrow \begin{cases} x = y = z = 2\cos u,\ u \in (0, \pi) \\ \sin u(8\cos^3 u - 4\cos^2 u - 4\cos u + 1) = 0 \end{cases} \Leftrightarrow \begin{cases} x = y = z = 2\cos u,\ u \in (0, \pi) \\ \sin 4u = \sin 3u \end{cases} \quad (5)$$

Giải hệ $(5)$ ta thu được $u \in \left\{\dfrac{\pi}{7},\ \dfrac{3\pi}{7},\ \dfrac{5\pi}{7}\right\}$ và nghiệm:

$$\begin{cases} x = y = z = 2\cos u \\ u \in \left\{\dfrac{\pi}{7},\ \dfrac{3\pi}{7},\ \dfrac{5\pi}{7}\right\}. \end{cases} \qquad (6)$$

*Nhận xét.* Nhiều bạn giải phương trình $h(x) = 0$ trực tiếp thông qua đặt ẩn phụ để đưa về dạng lượng giác $4t^3 - 3t = -\dfrac{9}{4\sqrt{7}}$. *(Biểu dương các bạn có lời giải tốt từ Đăk Lăk, Hải Dương, Nghệ An, Quảng Trị, Vĩnh Long, Phú Yên.)*

*Nguyễn Văn Mậu*

---

## Bài T10/333

*Chứng minh rằng*

$$\sum_{i=1}^n \sqrt{x_i^2 + \frac{1}{x_i^2}} \ge \left(n + \frac{1}{n}\right)\sqrt{n^2 + \frac{1}{n^2}}\cdot\left(\sum_{i=1}^n \frac{x_i}{1 + x_i^2}\right) \qquad (1)$$

*trong đó $x_1, x_2, \dots, x_n$ là $n$ số dương và thỏa mãn điều kiện $x_1 + x_2 + \dots + x_n \le 1$.*

**Lời giải** *(của bạn Trần Văn Huỳnh, 10A1, THPT Ngô Gia Tự, Lập Thạch, Vĩnh Phúc)*.

Đầu tiên ta có hai nhận xét sau:
1. Nếu $a_1, a_2, \dots, a_n$ là các số thực dương, áp dụng BĐT Bu-nhi-a-cốp-xki cho hai bộ số $\left(\sqrt{a_1}, \dots, \sqrt{a_n}\right)$ và $\left(\dfrac{1}{\sqrt{a_1}}, \dots, \dfrac{1}{\sqrt{a_n}}\right)$, ta có $\left(\sum_{i=1}^n a_i\right)\left(\sum_{i=1}^n \dfrac{1}{a_i}\right) \ge n^2$. Do đó $\sum_{i=1}^n \dfrac{1}{a_i} \ge \dfrac{n^2}{\sum_{i=1}^n a_i}$. Đẳng thức xảy ra khi và chỉ khi $a_1 = a_2 = \dots = a_n$.
2. Với số thực dương $x$:

$$\frac{x}{1 + x^2} = \frac{x}{1 - \dfrac{1}{n^2} + \dfrac{1}{n^2} + x^2} \le \frac{x}{1 - \dfrac{1}{n^2} + 2\dfrac{x}{n}} = \frac{n^2x}{n^2 - 1 + 2nx} = \frac{n}{2}\left(1 - \frac{n^2 - 1}{n^2 - 1 + 2nx}\right).$$

Áp dụng nhận xét 1 và 2:

$$\sum_{i=1}^n \frac{x_i}{1 + x_i^2} \le \frac{n^2}{2} - \frac{n(n^2 - 1)}{2}\sum_{i=1}^n \frac{1}{n^2 - 1 + 2nx_i} \le \frac{n^2}{2} - \frac{n(n^2 - 1)}{2}\cdot\frac{n^2}{\sum_{i=1}^n(n^2 - 1 + 2nx_i)}$$

$$= \frac{n^2}{2} - \frac{n^3(n^2 - 1)}{2\left(n(n^2 - 1) + 2n\sum_{i=1}^n x_i\right)} \le \frac{n^2}{2} - \frac{n^3(n^2 - 1)}{2(n(n^2 - 1) + 2n)} = \frac{n^2}{n^2 + 1}$$

(do $\sum_{i=1}^n x_i \le 1$). Như vậy:

$$\left(n + \frac{1}{n}\right)\sqrt{n^2 + \frac{1}{n^2}}\left(\sum_{i=1}^n \frac{x_i}{1 + x_i^2}\right) \le \left(n + \frac{1}{n}\right)\sqrt{n^2 + \frac{1}{n^2}}\cdot\frac{n^2}{n^2 + 1} = \sqrt{n^4 + 1}. \qquad (2)$$

Cũng theo BĐT Bu-nhi-a-cốp-xki:

$$\sqrt{\left(\frac{1}{n^2} + n^2\right)\left(x_i^2 + \frac{1}{x_i^2}\right)} \ge \frac{x_i}{n} + \frac{n}{x_i} \Rightarrow \sqrt{x_i^2 + \frac{1}{x_i^2}} \ge \frac{n}{\sqrt{n^4 + 1}}\left(\frac{x_i}{n} + \frac{n}{x_i}\right).$$

Do đó:

$$\sum_{i=1}^n \sqrt{x_i^2 + \frac{1}{x_i^2}} \ge \frac{1}{\sqrt{n^4 + 1}}\left(\sum_{i=1}^n x_i + n^2\sum_{i=1}^n \frac{1}{x_i}\right) \ge \frac{1}{\sqrt{n^4 + 1}}\left(\sum_{i=1}^n x_i + \frac{n^4}{\sum_{i=1}^n x_i}\right)$$

$$= \frac{1}{\sqrt{n^4 + 1}}\left(\sum_{i=1}^n x_i + \frac{1}{\sum_{i=1}^n x_i} + \frac{n^4 - 1}{\sum_{i=1}^n x_i}\right) \ge \frac{1}{\sqrt{n^4 + 1}}\left(2 + \frac{n^4 - 1}{1}\right) = \sqrt{n^4 + 1}. \qquad (3)$$

Từ $(2)$ và $(3)$ ta có BĐT $(1)$. Đẳng thức xảy ra khi và chỉ khi $x_1 = x_2 = \dots = x_n = \dfrac{1}{n}$.

*Nhận xét.* Hầu hết các bạn gửi lời giải phải dùng đạo hàm và hàm lồi; lời giải trên hoàn toàn sơ cấp. *(Biểu dương các bạn có lời giải tốt từ Bắc Ninh, Hà Tây, Vĩnh Phúc, Thái Bình, Thanh Hóa.)*

*Nguyễn Minh Đức*

---

## Bài T11/333

*Tìm giá trị lớn nhất của biểu thức $F = \sin A \cdot \sin^2 B \cdot \sin^3 C$, trong đó $A, B, C$ là ba góc của một tam giác.*

**Lời giải** *(của bạn Hoàng Khắc Hiếu, 12A1, THPT Nguyễn Xuân Ôn, Diễn Châu, Nghệ An)*.

Trước hết, xin nhắc lại không chứng minh một nhận xét quen thuộc: *Cho tam giác $ABC$. Với mọi $x, y, z$ dương ta có:*

$$yz\cos 2A + zx\cos 2B + xy\cos 2C \ge -\frac{x^2 + y^2 + z^2}{2}.$$

*Đẳng thức xảy ra $\Leftrightarrow \dfrac{\sin 2A}{x} = \dfrac{\sin 2B}{y} = \dfrac{\sin 2C}{z}$.*

Trở lại việc giải bài toán. Với mọi $x, y, z$ dương, theo BĐT Cô-si và nhận xét trên, ta có:

$$F = \sin A \sin^2 B \sin^3 C = \sqrt{\sin^2 A \sin^4 B \sin^6 C} = \sqrt{\frac{1}{yz}\left(\frac{2}{3x}\right)^2\left(\frac{3}{xy}\right)^3 \cdot yz\sin^2 A \left(\frac{1}{2}zx\sin^2 B\right)^2\left(\frac{1}{3}xy\sin^2 C\right)^3}$$

$$\le \sqrt{\frac{1}{yz}\left(\frac{2}{3x}\right)^2\left(\frac{3}{xy}\right)^3} \cdot \left(\frac{yz\sin^2 A + zx\sin^2 B + xy\sin^2 C}{6}\right)^3$$

$$= \frac{6\sqrt{3}}{x^2\sqrt{x}\cdot y\cdot z\sqrt{3}} \cdot \left(\frac{yz(1 - \cos 2A) + zx(1 - \cos 2B) + xy(1 - \cos 2C)}{12}\right)^3$$

$$\le \frac{6\sqrt{3}}{x^2\sqrt{x}\cdot y\cdot z\sqrt{3}} \cdot \left(\frac{yz + zx + xy + \dfrac{x^2 + y^2 + z^2}{2}}{12}\right)^3 = \frac{6\sqrt{3}}{x^2\sqrt{x}\cdot y\cdot z\sqrt{3}}\cdot\frac{(x + y + z)^6}{24^3}. \qquad (*)$$

Đẳng thức xảy ra ở $(*)$ khi và chỉ khi

$$\begin{cases} yz\sin^2 A = \dfrac{1}{2}zx\sin^2 B = \dfrac{1}{3}xy\sin^2 C & (1) \\ \dfrac{\sin 2A}{x} = \dfrac{\sin 2B}{y} = \dfrac{\sin 2C}{z} & (2) \end{cases}$$

Từ $(1)$, $(2)$ suy ra:

$$\frac{\tan A}{1} = \frac{\tan B}{2} = \frac{\tan C}{3} \qquad (3)$$

$$\Rightarrow \frac{\tan A}{1}\cdot\frac{\tan B}{2}\cdot\frac{\tan C}{3} = \left(\frac{\tan A + \tan B + \tan C}{1 + 2 + 3}\right)^3 \Rightarrow \frac{\tan A\tan B\tan C}{6} = \left(\frac{\tan A\tan B\tan C}{6}\right)^3$$

(vì $\tan A + \tan B + \tan C = \tan A\tan B\tan C$). Suy ra $\tan A\tan B\tan C = 6$ (như bản gốc có in nhầm $1$, thực chất $\tan A = 1, \tan B = 2, \tan C = 3$ thỏa mãn $\tan A\tan B\tan C = 6$). Từ $(3)$ và điều kiện trên suy ra $\tan A = 1,\ \tan B = 2,\ \tan C = 3$ $(5)$.

Từ $(1)$, $(2)$, $(5)$ suy ra $\sin 2A = 1;\ \sin 2B = \dfrac{4}{5};\ \sin 2C = \dfrac{3}{5} \Rightarrow x : y : z = 5 : 4 : 3$ $(6)$.

Có duy nhất một tam giác $ABC$ thỏa mãn $(5)$. Ngược lại, khi tam giác $ABC$ thỏa mãn $(5)$ và $x, y, z$ thỏa mãn $(6)$, thế $(6)$ vào $(*)$ ta có:

$$F \le \frac{27}{25\sqrt{5}}. \qquad (**)$$

Vậy giá trị lớn nhất của $F$ là $\dfrac{27}{25\sqrt{5}}$.

*Nhận xét.* Bằng phương pháp trên, với ba số $m, n, p \in \mathbb{N}^*$, biểu thức tổng quát $F = \sin^m A \sin^n B \sin^p C$ đạt GTLN khi $\dfrac{\tan A}{m} = \dfrac{\tan B}{n} = \dfrac{\tan C}{p} = \sqrt{\dfrac{m + n + p}{mnp}}$, và GTLN đó bằng

$$\sqrt{\frac{m^m n^n p^p (m + n + p)^{m+n+p}}{(m+n)^{m+n}(n+p)^{n+p}(p+m)^{p+m}}}.$$

Đây là bài toán khó (chỉ có 10/22 bạn giải đúng; bạn Nguyễn Quốc Hưng, Phú Yên có lời giải thuần túy đại số khá đẹp). *(Biểu dương 10 bạn giải đúng từ Hưng Yên, Hà Tây, Đăk Lăk, Hải Dương, Thanh Hóa, Phú Thọ, Quảng Bình, Vĩnh Phúc, Cần Thơ.)*

*Nguyễn Minh Hà*

---

## Bài T12/333

*Cho tứ diện $ABCD$ nội tiếp một mặt cầu tâm $O$ và gọi $G$ là trọng tâm của tứ diện. Lấy điểm $M$ nằm bên trong hoặc trên mặt của hình cầu đường kính $OG$. Các đường thẳng $MA, MB, MC, MD$ cắt mặt cầu tâm $O$ lần nữa tại các điểm $A_1, B_1, C_1, D_1$ theo thứ tự. Chứng minh rằng $V(A_1B_1C_1D_1) \ge V(ABCD)$, trong đó kí hiệu $V$ chỉ thể tích của tứ diện.*

**Lời giải.** Trước hết ta nêu Bổ đề sau (chính là bài toán T10/289, THTT 7/2001):

$$\frac{V(ABCD)}{V(A_1B_1C_1D_1)} = \frac{MA \cdot MB \cdot MC \cdot MD}{MA_1 \cdot MB_1 \cdot MC_1 \cdot MD_1}. \qquad (1)$$

Gọi $(Q)$ là mặt cầu đường kính $OG$. Xét phương tích của $M$ đối với mặt cầu $(O)$ bán kính $R$:

$$\left|\mathscr{P}_{M/(O)}\right| = MA \cdot MA_1 = MB \cdot MB_1 = MC \cdot MC_1 = MD \cdot MD_1 = R^2 - OM^2.$$

Từ đó suy ra:

$$\frac{MA}{MA_1} + \frac{MB}{MB_1} + \frac{MC}{MC_1} + \frac{MD}{MD_1} = \frac{MA^2 + MB^2 + MC^2 + MD^2}{R^2 - OM^2}. \qquad (2)$$

Mặt khác, ta có:

$$MA^2 + MB^2 + MC^2 + MD^2 = (\overrightarrow{OA} - \overrightarrow{OM})^2 + (\overrightarrow{OB} - \overrightarrow{OM})^2 + (\overrightarrow{OC} - \overrightarrow{OM})^2 + (\overrightarrow{OD} - \overrightarrow{OM})^2$$

$$= 4(R^2 + OM^2) - 8\overrightarrow{OG}\cdot\overrightarrow{OM} = 4(R^2 - OM^2) + 8\overrightarrow{MO}\cdot\overrightarrow{MG} \qquad (\forall M). \qquad (3)$$

Vì điểm $M$ nằm trong hoặc nằm trên mặt cầu $(Q)$ đường kính $OG$ nên $\overrightarrow{MO}\cdot\overrightarrow{MG} \le 0$ (do $\widehat{OMG} \ge 90^\circ$), thành thử:

$$MA^2 + MB^2 + MC^2 + MD^2 \le 4(R^2 - OM^2). \qquad (3')$$

Từ $(2)$ và $(3')$, áp dụng BĐT trung bình cộng – trung bình nhân ta được:

$$4 \ge \frac{MA}{MA_1} + \frac{MB}{MB_1} + \frac{MC}{MC_1} + \frac{MD}{MD_1} \ge 4\sqrt[4]{\frac{MA \cdot MB \cdot MC \cdot MD}{MA_1 \cdot MB_1 \cdot MC_1 \cdot MD_1}}. \qquad (4)$$

Suy ra $MA_1 \cdot MB_1 \cdot MC_1 \cdot MD_1 \ge MA \cdot MB \cdot MC \cdot MD$ $(5)$. Đối chiếu $(1)$ và $(5)$ ta thu được $V(A_1B_1C_1D_1) \ge V(ABCD)$. Đẳng thức xảy ra khi và chỉ khi $\overrightarrow{MO}\cdot\overrightarrow{MG} = 0$ và $MA = MB = MC = MD$, hay $M \equiv O$.

*Nhận xét.* Quỹ tích các điểm $M$ trong không gian sao cho $T = \dfrac{MA}{MA_1} + \dfrac{MB}{MB_1} + \dfrac{MC}{MC_1} + \dfrac{MD}{MD_1} \le 4$ chính là hình cầu đóng $(Q)$ đường kính $OG$ (bạn Nguyễn Văn Hậu, Bắc Giang chỉ ra; khi $M \equiv G$ ta gặp lại bài T10/277). *(Biểu dương các bạn có lời giải tốt từ Thừa Thiên – Huế, Nghệ An, Cần Thơ, Vĩnh Phúc, Phú Thọ, Hà Tây, Hải Dương, Hưng Yên, Thanh Hóa, Phú Yên, Quảng Ngãi.)*

*Nguyễn Đăng Phất*

---

## Bài L1/333

*Một con kiến bò xa tổ theo một đường thẳng. Vận tốc của nó có độ lớn tỉ lệ nghịch với khoảng cách đến tâm tổ. Khi kiến ở điểm $A$ cách tâm tổ $l_1 = 1\text{ m}$ thì vận tốc của nó là $v_1 = 2\text{ cm/s}$. Sau bao lâu nó đến điểm $B$ cách tâm tổ $l_2 = 2\text{ m}$?*

**Lời giải.** Theo đề bài ta có $v = \dfrac{k}{l}$ với $k$ là hằng số. Tại $A$ có $v_1 = \dfrac{k}{l_1} \Rightarrow k = v_1 l_1$.

Ta có $dl = v\,dt = \dfrac{k}{l}\,dt = \dfrac{v_1 l_1}{l}\,dt$. Từ đó:

$$\int_{l_1}^{l_2} l\,dl = v_1 l_1 \int_0^t dt \Rightarrow t = \frac{l_2^2 - l_1^2}{2v_1 l_1} = 75\text{ (s)}.$$

*(Tòa soạn biểu dương các bạn có lời giải và đáp số đúng từ Vĩnh Phúc, Bắc Giang, Phú Thọ, Nghệ An, Quảng Trị, Hà Tĩnh, Thái Nguyên, Hưng Yên, Hà Nội, Khánh Hòa, Tiền Giang, Yên Bái, Đăk Lăk.)*

*Mai Anh*

---

## Bài L2/333

*Một điểm sáng $S$ đặt dưới nước và cách mặt nước là $SO = y = 2{,}4\text{ m}$. Mắt $M$ đặt ở phía trên mặt nước sao cho chùm tia sáng đi từ $S$ tới mắt $M$ có tia tới trung bình $SI$ ứng với góc tới $\widehat{OSI} = 30^\circ$ ($I$ nằm trên mặt nước). Mắt nhìn thấy ảnh $S'$ của $S$. Hãy xác định vị trí của $S'$ biết rằng mắt chỉ hứng được một chùm tia sáng rất hẹp phát ra từ $S$. Cho chiết suất của nước là $n = 1{,}33$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/337/figures/giai-l2-333.svg' | relative_url }}" alt="Hình vẽ giải bài L2/333 — Khúc xạ chùm tia hẹp qua mặt nước">
  <figcaption>Hình vẽ Bài L2/333</figcaption>
</figure>

**Lời giải.** Xét chùm tia sáng hẹp từ $S$ tới mắt $M$ với 2 tia sáng biên là $SIM_1$ và $SKM_2$, với góc tới $\widehat{OSI} = i_1 = 30^\circ$, $\widehat{OSK} = i_1 + di_1$. Ta có:

$$IK = OK - OI = OS\left[\tan(i_1 + di_1) - \tan i_1\right] = OS \cdot d(\tan i_1) = OS\frac{di_1}{\cos^2 i_1}. \qquad (1)$$

Mặt khác $IK = PK - PI = PS'\dfrac{di_2}{\cos^2 i_2}$ $(2)$. Từ $(1)$ và $(2)$ suy ra:

$$PS' = OS \frac{di_1}{di_2}\cdot\frac{\cos^2 i_2}{\cos^2 i_1}. \qquad (3)$$

Áp dụng định luật khúc xạ $n_1\sin i_1 = n_2\sin i_2$, lấy vi phân hai vế ta có $n_1\cos i_1\,di_1 = n_2\cos i_2\,di_2$. Do đó:

$$PS' = OS\frac{n_2\cos^3 i_2}{n_1\cos^3 i_1}. \qquad (5)$$

Mặt khác $\cos i_2 = \sqrt{1 - \sin^2 i_2} = \dfrac{1}{n_2}\sqrt{n_2^2 - n_1^2\sin^2 i_1}$ và $\cos i_1 = \sqrt{1 - \sin^2 i_1}$. Vì vậy ta có:

$$y_{S'} = PS' = \frac{OS}{n_1}\left(\frac{n_2^2 - n_1^2\sin^2 i_1}{1 - \sin^2 i_1}\right)^{3/2} = 116\text{ (cm)}.$$

Ta có $\sin i_2 = \dfrac{n_1\sin i_1}{n_2} = 0{,}665 \Rightarrow i_2 = 41^\circ{,}68$, và $IP = PS'\tan i_2 = 1{,}031\text{ (m)}$.

Vậy $x_{S'} = OP = OI - IP \approx 35{,}5\text{ (cm)} \approx 36\text{ (cm)}$.

*Nhận xét.* Do đề bài in sót giá trị cụ thể của góc $OSI$ nên chưa bạn nào xác định được vị trí của $S'$. Đề bài lần này đã cho giá trị của góc $OSI$ như trên.

*Mai Anh*
