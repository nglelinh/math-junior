---
layout: thtt_article
title: "Giải bài kì trước (Các bài của số 352)"
slug: "14-giai-bai-ky-truoc-352"
section: "Giải bài kì trước"
author: "THTT"
issue: 356
month: "02"
year: 2007
magazine_pages: "18–27"
pages: "18–27"
lang: vi
permalink: /thtt/356/14-giai-bai-ky-truoc-352/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/356/photos/banner-giai-bai-ky-truoc.webp' | relative_url }}" alt="Chuyên mục Giải bài kì trước">
</figure>

### Bài T1/352

*Tìm số có năm chữ số, biết rằng nếu đem số đó nhân với $2$ thì được một số có sáu chữ số đôi một khác nhau và khác chữ số $0$; nếu đem số đó nhân lần lượt với $5, 6, 7, 8, 11$ thì cũng được tích là các số có sáu chữ số được viết bởi các chữ số như số nhận được khi nhân với $2$ nhưng theo thứ tự khác.*

**Lời giải.** Gọi số phải tìm là $N = \overline{abcde}$ và $2N = \overline{mpqrst}$. Vì $2N \le 2 \cdot 99999 = 199998$ nên $m = 1$.

1) *Xét chữ số $e$:*
   - Nếu $e$ chẵn hoặc $e = 5$ thì $5N$ hoặc $2N$ có tận cùng là $0$, trái giả thiết.
   - Nếu $e = 1$ thì $2N, 5N, 6N, 7N, 8N, 11N$ có tận cùng lần lượt là $2, 5, 6, 7, 8, 1$. Số $6N$ viết bởi các chữ số này và chia hết cho $3$, nhưng $2 + 5 + 6 + 7 + 8 + 1 = 29$ không chia hết cho $3$, mâu thuẫn.
   - Nếu $e = 7$ thì tận cùng là $4, 5, 2, 9, 6, 7$ (không có $m = 1$), mâu thuẫn.
   - Nếu $e = 9$ thì tận cùng là $8, 5, 2, 3, 2, 9$ (không có $m = 1$), mâu thuẫn.
   - Vậy chỉ có thể $e = 3$, lúc đó $2N, 5N, 6N, 7N, 8N, 11N$ có tận cùng lần lượt là $6, 5, 8, 1, 4, 3$ và $t = 6, m = 1$.

2) *Xét chữ số $p$:* Do $2N < 5N < 6N < 7N < 8N < 11N$ nên chữ số đầu bên trái của chúng theo thứ tự phải là $1, 3, 4, 5, 6, 8$. Từ $8N > 610000 \Rightarrow 2N > 152500$ và $11N < 870000 \Rightarrow 2N < 159000$. Do đó $p = 5$.

3) *Xét chữ số $s$:* Nếu $s = 3$ thì $2N = \overline{15qr36} \Rightarrow 6N$ tận cùng là $\overline{08}$ (loại). Nếu $s = 8$ thì $2N = \overline{15qr86} \Rightarrow 8N$ tận cùng là $\overline{44}$ (loại). Vậy $s = 4$ và $2N = \overline{15qr46}$.

4) *Xét các chữ số $q$ và $r$:* Nếu $q = 8, r = 3$ thì $8N = 4 \cdot 158346 = 633384$ (loại). Vậy chỉ có thể $q = 3, r = 8$. Ta có $2N = 153846$ và $N = 76923$. Thử lại thấy thỏa mãn đề bài. $\square$

**Nhận xét.** Ba bạn có lời giải tốt đến từ Nam Định, Khánh Hòa và Bình Định.

*VIỆT HẢI*

### Bài T2/352

*Cho $a, b, c, d, m, n$ là các số nguyên dương sao cho $ab = cd$. Chứng minh rằng số $A = a^{2n+1} + b^{2m+1} + c^{2n+1} + d^{2m+1}$ là hợp số.*

**Lời giải.** Áp dụng hằng đẳng thức mở rộng $x^n + y^n = (x + y)(x^{n-1} - x^{n-2}y + \dots - xy^{n-2} + y^{n-1})$ ($n$ lẻ), suy ra $(x^n + y^n) \mathbin{\vdots} (x + y)$.

Ta có $(a^{2n+1} + c^{2n+1}) \mathbin{\vdots} (a + c)$, $(b^{2m+1} + d^{2m+1}) \mathbin{\vdots} (b + d)$. Đặt $A = (a + c)s + (b + d)t$ ($s, t \in \mathbb{N}^*$).

Theo giả thiết, $ab = cd$ nên $\dfrac{a}{c} = \dfrac{d}{b} = \dfrac{u}{v}$ *(bản in gốc xét trường hợp $\dfrac{a}{c} = \dfrac{d}{b} = k \in \mathbb{N}^*$, suy ra $a = kc, d = kb$, khi đó $A = (kc + c)s + (b + kb)t = (sc + tb)(k + 1)$; tổng quát với phân số tối giản $u/v$ ta có $A = (u + v)(sc_1 + tb_1)$ với $c = vc_1, b = vb_1$)*. Vì $k + 1 \ge 2$ và $sc + tb \ge 2$, vậy $A$ là hợp số. $\square$

**Nhận xét.** Nhiều bạn ở Vĩnh Phúc, Hải Phòng, Nam Định, Nghệ An, Hà Tĩnh, Quảng Ngãi và Bình Định có lời giải tốt.

*NGUYỄN XUÂN BÌNH*

### Bài T3/352

*Giải phương trình nghiệm nguyên $x^5 - y^5 - xy = 32$ $(1)$.*

**Lời giải.** Từ (1), ta có $x, y$ là hai số chẵn vì trong các trường hợp ngược lại, vế trái là số lẻ còn vế phải là số chẵn (!). Ta có

$$(1) \Leftrightarrow (x - y)(x^4 + x^3y + x^2y^2 + xy^3 + y^4) = 32 + xy. \qquad (2)$$

Vì $x^4 + x^3y + x^2y^2 + xy^3 + y^4 = (x^3 + y^3)(x + y) + x^2y^2 \ge 0$ nên từ (2) ta có

$$|x - y|(x^4 + x^3y + x^2y^2 + xy^3 + y^4) = |32 + xy|. \qquad (3)$$

Với $x = y$ phương trình (3) không thỏa mãn. Với $x \ne y$ thì $|x - y| \ge 1$, từ (3) suy ra

$$x^4 + x^3y + x^2y^2 + xy^3 + y^4 \le |32 + xy|. \qquad (4)$$

Nếu $32 + xy < 0$ thì từ (4) suy ra $(x^3 + y^3)(x + y) + (x^2y^2 + xy + 32) \le 0$, vô lí vì $(x^3 + y^3)(x + y) \ge 0$ và $x^2y^2 + xy + 32 = \left(xy + \dfrac{1}{2}\right)^2 + \dfrac{127}{4} > 0$. Do đó $32 + xy \ge 0$.

Từ (4) suy ra $(x^3 + y^3)(x + y) + xy(xy - 1) \le 32$. Vì $(x^3 + y^3)(x + y) \ge 0$ nên $xy(xy - 1) \le 32$ *(5)*. Nếu $xy \ge 7$ hoặc $xy \le -6$ thì $xy(xy - 1) > 32$, do đó $-6 < xy < 7$. Lại vì $x, y$ là hai số chẵn khác nhau nên $xy \in \{0; -4\}$.

- Nếu $xy = 0$: thay $x = 0$ được $(0; -2)$; thay $y = 0$ được $(2; 0)$.
- Nếu $xy = -4$: $(2; -2)$ và $(-2; 2)$ đều không thỏa mãn (1).

Vậy PT (1) có hai nghiệm là $(0; -2)$ và $(2; 0)$. $\square$

**Nhận xét.** Nhiều bạn ở Vĩnh Phúc, Hà Nội, Thanh Hóa và Nghệ An có bài giải tốt.

*NGUYỄN ANH DŨNG*

### Bài T4/352

*Cho các số dương $a, b, c$ thỏa mãn $abc \ge 1$. Chứng minh rằng*

$$\frac{a}{\sqrt{b + \sqrt{ac}}} + \frac{b}{\sqrt{c + \sqrt{ab}}} + \frac{c}{\sqrt{a + \sqrt{bc}}} \ge \frac{3}{\sqrt{2}}. \qquad (1)$$

**Lời giải.** Áp dụng các bất đẳng thức Bunhiacovski và Cauchy, ta có

$$\frac{a}{\sqrt{b + \sqrt{ac}}} + \frac{b}{\sqrt{c + \sqrt{ab}}} + \frac{c}{\sqrt{a + \sqrt{bc}}} \ge \frac{(\sqrt{a} + \sqrt{b} + \sqrt{c})^2}{\sqrt{b + \sqrt{ac}} + \sqrt{c + \sqrt{ab}} + \sqrt{a + \sqrt{bc}}}$$

$$= \frac{2\sqrt{2}(\sqrt{a} + \sqrt{b} + \sqrt{c})^2}{2\sqrt{2}\sqrt{b + \sqrt{ac}} + 2\sqrt{2}\sqrt{c + \sqrt{ab}} + 2\sqrt{2}\sqrt{a + \sqrt{bc}}} \ge \frac{2\sqrt{2}(\sqrt{a} + \sqrt{b} + \sqrt{c})^2}{a + b + c + \sqrt{ab} + \sqrt{bc} + \sqrt{ca} + 6}.$$

Để chứng minh (1), ta chỉ cần chứng minh

$$\frac{2\sqrt{2}(\sqrt{a} + \sqrt{b} + \sqrt{c})^2}{a + b + c + \sqrt{ac} + \sqrt{bc} + \sqrt{ca} + 6} \ge \frac{3}{\sqrt{2}} \Leftrightarrow a + b + c + 5(\sqrt{ab} + \sqrt{bc} + \sqrt{ca}) \ge 18. \qquad (3)$$

Áp dụng BĐT Cauchy và $abc \ge 1$, ta có $a + b + c \ge 3\sqrt[3]{abc} \ge 3$ và $5(\sqrt{ab} + \sqrt{bc} + \sqrt{ca}) \ge 15\sqrt[3]{abc} \ge 15$. Vậy (3) đúng, suy ra (1) đúng. Dấu "$=$" xảy ra $\Leftrightarrow a = b = c = 1$. $\square$

**Nhận xét.** Hầu hết các bạn đã giải đúng; các bạn có lời giải tốt đến từ Vĩnh Phúc, Thái Bình, Nghệ An và Hà Tĩnh.

*TRẦN HỮU NAM*

### Bài T5/352

*Tìm các số thực $x$ và $y$ thỏa mãn $\begin{cases} x + y \ge 4 \\ (x^3 + y^3)(x^7 + y^7) = x^{11} + y^{11}. \end{cases}$*

**Lời giải.** Trước hết ta chứng minh rằng: Nếu $x + y \ge 0$ và $m, n$ là hai số nguyên dương thì

$$(x^m + y^m)(x^n + y^n) \le 2(x^{m+n} + y^{m+n}). \qquad (1)$$

Thật vậy, (1) tương đương với $(x^m - y^m)(x^n - y^n) \ge 0$ *(2)*. Do vai trò $x, y$ như nhau nên giả sử $x \ge y$. Mặt khác $x + y \ge 0 \Rightarrow x \ge -y \Rightarrow x \ge |y| \ge 0$, vì vậy $x^m \ge |y|^m \ge y^m$ và $x^n \ge |y|^n \ge y^n$, suy ra (2) đúng.

Áp dụng hai lần BĐT (1) ta có

$$(x + y)(x^3 + y^3)(x^7 + y^7) \le 2(x^4 + y^4)(x^7 + y^7) \le 4(x^{11} + y^{11}). \qquad (3)$$

Từ $x \ge |y| \ge 0$ suy ra $x^n + y^n \ge 0$ ($\forall n \in \mathbb{N}$). Do đó $x^3 + y^3 \ge 0, x^7 + y^7 \ge 0, x^{11} + y^{11} \ge 0$. Lại có $x + y \ge 4$ nên từ (3) suy ra $(x^3 + y^3)(x^7 + y^7) \le x^{11} + y^{11}$, đẳng thức xảy ra khi và chỉ khi $x = y$ và $x + y = 4$, tức $x = y = 2$. $\square$

**Nhận xét.** Bài toán có thể tổng quát cho $(x^m + y^m)(x^n + y^n) = x^{m+n+1} + y^{m+n+1}$ với $x + y \ge 4$. Nhiều bạn ở Vĩnh Phúc, Phú Thọ, Thái Bình, Thanh Hóa và Nghệ An có lời giải tốt.

*PHẠM THỊ BẠCH NGỌC*

### Bài T6/352

*Cho tứ giác lồi $ABCD$. Gọi $E, F$ theo thứ tự là trung điểm của $AD, BC$. $AF$ cắt $BE$ tại $M$, $CE$ cắt $DF$ tại $N$. Tìm giá trị nhỏ nhất của*

$$P = \frac{MA}{MF} + \frac{MB}{ME} + \frac{NC}{NE} + \frac{ND}{NF}.$$

**Lời giải** *(Theo nhiều bạn).* Dựng $BB_1, FF_1, CC_1$ vuông góc với đường thẳng $AD$ (hình vẽ). Do $F$ là trung điểm của $BC$ nên $FF_1$ là đường trung bình của hình thang vuông $BB_1C_1C$, từ đó $2FF_1 = BB_1 + CC_1$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/356/figures/giai-352-t6.svg' | relative_url }}" alt="Hình vẽ lời giải Bài T6/352 — tứ giác lồi ABCD và trung điểm E, F">
  <figcaption>Hình vẽ Bài T6/352</figcaption>
</figure>

Suy ra $S_{BAD} + S_{CAD} = 2S_{FAD}$ *(1)*. Tương tự $S_{ABC} + S_{DBC} = 2S_{EBC}$ *(2)*.

Từ (1), (2) và áp dụng BĐT Cauchy ta thấy

$$P = \frac{2S_{ABE}}{2S_{FBE}} + \frac{2S_{BAF}}{2S_{EAF}} + \frac{2S_{CDF}}{2S_{EDF}} + \frac{2S_{DCE}}{2S_{FCE}} = \frac{S_{BAD}}{S_{EBC}} + \frac{S_{ABC}}{S_{FAD}} + \frac{S_{DBC}}{S_{FAD}} + \frac{S_{CAD}}{S_{EBC}} = 2\left(\frac{S_{FAD}}{S_{EBC}} + \frac{S_{EBC}}{S_{FAD}}\right) \ge 4.$$

Đẳng thức xảy ra khi và chỉ khi $S_{FAD} = S_{EBC} \Leftrightarrow 2S_{EAF} = 2S_{EBF}$ và $2S_{FDE} = 2S_{ECF}$, lúc này $AB \parallel CD \parallel EF$. Vậy giá trị nhỏ nhất của $P$ là $4$, đạt được khi và chỉ khi $AB \parallel CD$. $\square$

**Nhận xét.** Rất nhiều bạn đến từ Hà Nội, Thái Nguyên, Vĩnh Phúc, Phú Thọ, Nam Định, Thái Bình, Thanh Hóa, Nghệ An, Phú Yên và Khánh Hòa có lời giải tốt.

*HỒ QUANG VINH*

### Bài T7/352

*Lấy ba điểm $A, B, C$ trên đường tròn tâm $O$ bán kính $R$ sao cho $CB - CA = R$ và $CA \cdot CB = R^2$. Tính số đo các góc của tam giác $ABC$.*

**Lời giải.** Trên đoạn $CB$ lấy điểm $D$ sao cho $BD = R$ thì $CD = CA$. Do đó $CD \cdot CB = CA \cdot CB = CO^2$. Suy ra $\dfrac{CD}{CO} = \dfrac{CO}{CB}$ nên $\triangle COD \sim \triangle COB$. Suy ra $\widehat{COD} = \widehat{CBO} = \widehat{OCB}$, $OD = CD = CA$.

Ta lại có $\widehat{OBD} + 2\widehat{BDO} = 180^\circ$ nên $5\widehat{CBO} = 180^\circ$, tức là $\widehat{CBO} = 36^\circ$, $\widehat{BOC} = 108^\circ$. Mà $\triangle OAC = \triangle BOD$ (c.c.c), suy ra $\widehat{AOC} = \widehat{CBD} = 36^\circ$.

Ta có hai trường hợp:

- **Trường hợp 1.** $A$ và $O$ cùng phía đối với $BC$: $\widehat{CBA} = \dfrac{1}{2}\widehat{COA} = 18^\circ$, $\widehat{BAC} = \dfrac{1}{2}\widehat{BOC} = 54^\circ$, $\widehat{ACB} = 108^\circ$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/356/figures/giai-352-t7-th1.svg' | relative_url }}" alt="Bài T7/352 Trường hợp 1 — A và O cùng phía đối với BC">
  <figcaption>Trường hợp 1</figcaption>
</figure>

- **Trường hợp 2.** $A$ khác phía với $O$ đối với $BC$: $\widehat{ABC} = \dfrac{1}{2}\widehat{COA} = 18^\circ$, $\widehat{BAC} = 180^\circ - 54^\circ = 126^\circ$, $\widehat{ACB} = 36^\circ$. $\square$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/356/figures/giai-352-t7-th2.svg' | relative_url }}" alt="Bài T7/352 Trường hợp 2 — A khác phía O đối với BC">
  <figcaption>Trường hợp 2</figcaption>
</figure>

**Nhận xét.** Các bạn có lời giải tốt đến từ Phú Thọ, Bắc Ninh, Vĩnh Phúc, Thái Bình, Nghệ An và Bình Định.

*VŨ KIM THỦY*

### Bài T8/352

*Dãy số $(a_i)$ ($i = 1, 2, 3, \dots$) được xác định bởi: $a_1 = 1; a_2 = -1; a_n = -a_{n-1} - 2a_{n-2}$ với $n = 3, 4, \dots$. Tính giá trị của biểu thức $A = 2a_{2006}^2 + a_{2006}a_{2007} + a_{2007}^2$.*

**Lời giải** *(Theo bạn Đặng Tuấn Anh, A1, K34, THPT Phan Bội Châu, Vinh, Nghệ An).* Đặt $A_n = 2a_n^2 + a_na_{n+1} + a_{n+1}^2$. Do $a_{n+1} = -a_n - 2a_{n-1}$ nên ta có

$$A_n = 2a_n^2 + a_n(-a_n - 2a_{n-1}) + (-a_n - 2a_{n-1})^2 = 2a_n^2 + 2a_{n-1}a_n + 4a_{n-1}^2 = 2(2a_{n-1}^2 + a_{n-1}a_n + a_n^2) = 2A_{n-1}.$$

Vậy $(A_n)$ là cấp số nhân với công bội $2$, do đó $A_n = 2^{n-1}A_1 = 2^{n-1} \cdot 2 = 2^n$. Với $n = 2006$ ta có $A = A_{2006} = 2^{2006}$. $\square$

**Nhận xét.** Tòa soạn nhận được một số rất lớn các lời giải đúng, tiêu biểu từ Yên Bái, Bắc Giang, Hà Tây, Hà Tĩnh, Bình Định, Đồng Tháp và Kiên Giang.

*ĐẶNG HÙNG THẮNG*

### Bài T9/352

*Kí hiệu $N_m$ là tập hợp tất cả các số nguyên không bé hơn số nguyên $m$ cho trước. Tìm tất cả các hàm $f: N_m \to N_m$ thỏa mãn $f(x^2 + f(y)) = y + (f(x))^2, \; \forall x, y \in N_m$.*

**Lời giải.** Trước hết ta chứng minh $f$ là một đơn ánh. Nếu $f(y_1) = f(y_2)$ thì $f(x^2 + f(y_1)) = f(x^2 + f(y_2)) \Leftrightarrow y_1 + (f(x))^2 = y_2 + (f(x))^2 \Rightarrow y_1 = y_2$.

Với mỗi $k \in N_m$, đặt $f(k) = l$. Ta chứng minh $l = k$. Từ giả thiết $f(x^2 + f(y)) = y + (f(x))^2$ *(1)*, lần lượt thay $x = k$, $y = k$ và $x = y = k$ vào (1), thu được:

$$f(k^2 + f(y)) = y + l^2, \quad \forall y \in N_m \qquad (2)$$

$$f(x^2 + l) = k + (f(x))^2, \quad \forall x \in N_m \qquad (3)$$

$$f(k^2 + l) = k + l^2. \qquad (4)$$

Thay $y = k^2 + l$ vào (2) và sử dụng (4), ta được $f(k^2 + k + l^2) = k^2 + l + l^2$ *(5)*.

Ta chứng minh bằng quy nạp rằng:

$$f(n(k^2 + l^2) + l - l^2) = n(k^2 + l^2) + k - k^2 \qquad (6)$$

và

$$f(k + n(k^2 + l^2)) = l + n(k^2 + l^2). \qquad (7)$$

Thật vậy, (6) và (7) đúng với $n = 1$ do (4) và (5). Giả sử (6) và (7) đúng đến $n$. Thay $y = k + n(k^2 + l^2)$ vào (2) và dùng (7) ta được $f((n + 1)(k^2 + l^2) + l - l^2) = (n + 1)(k^2 + l^2) + k - k^2$ *(8)*. Tiếp tục thay $y = (n + 1)(k^2 + l^2) - l - l^2$ *(đúng là $+ l - l^2$)* vào (2) và dùng (8) ta được $f(k + (n + 1)(k^2 + l^2)) = l + (n + 1)(k^2 + l^2)$ *(9)*. Vậy (6) và (7) đúng với mọi $n \in \mathbb{N}^*$.

Tiếp theo, thay $x = k^2 + k + l^2$, $y = k$ vào (1) và dùng (5) thu được:

$$f((k^2 + k + l^2)^2 + l) = k - k^2 + (k^2 + l^2)(k^2 + (l + 1)^2). \qquad (10)$$

Nếu trong (6) chọn $n = k^2 + (l + 1)^2$ thì

$$f((k^2 + (l + 1)^2)(k^2 + l^2) + l - l^2) = k - k^2 + (k^2 + l^2)(k^2 + (l + 1)^2). \qquad (11)$$

Từ tính đơn ánh của $f$, (10) và (11) suy ra $k^2 + (l + 1)^2 = l^2 + (k + 1)^2$ hay $l = k$. Vậy $f(x) = x, \; \forall x \in N_m$. $\square$

**Nhận xét.** Đề toán có nguồn gốc từ IMO 1992 trên $\mathbb{R}$, tuy nhiên bài toán rời rạc hóa trên $N_m$ là một bài toán khó.

*NGUYỄN VĂN MẬU*

### Bài T10/352

*Giả sử hệ phương trình $\begin{cases} x^2 + xy + x = 1 & (1) \\ y^2 + xy + x + y = 1 & (2) \end{cases}$ có đúng một nghiệm $(x_0; y_0)$ với $x_0 > 0$ và $y_0 > 0$. Chứng minh rằng $\dfrac{1}{x_0} + \dfrac{1}{y_0} = 8\cos^3\dfrac{\pi}{7}$.*

**Lời giải.** Trước hết $x > 0, y > 0$ là nghiệm của hệ (1), (2) tương đương với

$$\begin{cases} y = \dfrac{1}{x} - x - 1 & (1') \\ \left(\dfrac{1}{x} - x\right)\left(\dfrac{1}{x} - 1\right) = 1 & (2') \end{cases}$$

$$(2') \Leftrightarrow \frac{1}{x^2} - \frac{1}{x} - 1 + x = 1 \Leftrightarrow x^3 - 2x^2 - x + 1 = 0.$$

Đặt $f(x) = x^3 - 2x^2 - x + 1$. Với $0 < x < 1$ thì $f'(x) = 3x^2 - 4x - 1 = 3(x^2 - x) - x - 1 < 0$, nên $f$ nghịch biến trên $[0; 1]$. Vì $f(0) = 1, f(1) = -1$ nên $f(x) = 0$ có duy nhất một nghiệm trong $(0; 1)$.

Với nghiệm đó, $y = \dfrac{1}{x} - x - 1 = x - x^2 > 0$ và

$$\frac{1}{x} + \frac{1}{y} = \frac{1}{x} + \frac{1}{x(1 - x)} = \frac{2 - x}{x(1 - x)} = \frac{1}{x^3}. \qquad (3)$$

Đặt $\dfrac{1}{x} = 2\cos\varphi$, $0 < \varphi < \dfrac{\pi}{2}$. Ta có

$$\frac{f(x)}{x^3} = 1 - \frac{2}{x} - \frac{1}{x^2} + \frac{1}{x^3} = 1 - 4\cos\varphi - 4\cos^2\varphi + 8\cos^3\varphi = 2\cos 3\varphi - 2\cos 2\varphi + 2\cos\varphi - 1 = \frac{\sin 4\varphi - \sin 3\varphi}{\sin\varphi} = 0.$$

Giải ra $\varphi = \dfrac{\pi}{7} + \dfrac{2k\pi}{7}$ ($k \in \mathbb{N}$). Vì $0 < \varphi < \dfrac{\pi}{2}$ và $\cos\varphi = \dfrac{1}{2x} > \dfrac{1}{2} = \cos\dfrac{\pi}{3} \Rightarrow \varphi < \dfrac{\pi}{3}$, nên $\varphi = \dfrac{\pi}{7}$. Suy ra $x_0 = \dfrac{1}{2\cos\frac{\pi}{7}}$ và theo (3): $\dfrac{1}{x_0} + \dfrac{1}{y_0} = \dfrac{1}{x_0^3} = 8\cos^3\dfrac{\pi}{7}$. $\square$

**Nhận xét.** Các bạn có lời giải tốt đến từ Hòa Bình, Bắc Ninh, Nam Định, Nghệ An và Hà Tĩnh.

*NGUYỄN MINH ĐỨC*

### Bài T11/352

*Tam giác $ABC$ có độ dài các cạnh $BC = a, CA = b, AB = c$. Gọi $h_a, h_b, h_c$ lần lượt là độ dài các đường cao xuất phát từ $A, B, C$ và $p$ là nửa chu vi của tam giác. Lấy điểm $A_1$ thuộc cạnh $BC$ sao cho đường tròn nội tiếp các tam giác $ABA_1, ACA_1$ bằng nhau và gọi bán kính các đường tròn đó là $r_A$. Định nghĩa tương tự cho $r_B, r_C$. Chứng minh rằng $2(r_A + r_B + r_C) + p \ge h_a + h_b + h_c$ (đề in nhầm dấu $\le$).*

**Lời giải** *(Theo bạn Nguyễn Minh Đức, 11A2, khối PT chuyên, ĐHSP Hà Nội).* Gọi $(I_1), (I_2)$ là đường tròn nội tiếp các tam giác $ABA_1, ACA_1$; $T_1, T_2$ thứ tự là tiếp điểm của $AA_1$ với $(I_1), (I_2)$; $H_1, H_2$ thứ tự là tiếp điểm của $BC$ với $(I_1), (I_2)$; $A_2$ là hình chiếu của $A$ trên $BC$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/356/figures/giai-352-t11.svg' | relative_url }}" alt="Hình vẽ lời giải Bài T11/352 — hai đường tròn nội tiếp (I1), (I2) bằng nhau">
  <figcaption>Hình vẽ Bài T11/352</figcaption>
</figure>

Dễ thấy $\widehat{T_1I_1I_2} = \widehat{T_2I_2I_1} = \widehat{A_1AA_2} = \alpha$. Ta có

$$2r_A = I_1T_1 + I_2T_2 = I_1I_2\cos\alpha = H_1H_2\cos\alpha = (A_1H_1 + A_1H_2)\cos\alpha$$

$$= \left(\frac{A_1B + A_1A - BA}{2} + \frac{A_1C + A_1A - CA}{2}\right)\cos\alpha = \left(AA_1 + \frac{BC - BA - CA}{2}\right)\cos\alpha$$

$$= AA_1\cos\alpha - (p - a)\cos\alpha = AA_2 - (p - a)\cos\alpha \ge h_a - (p - a).$$

Tương tự $2r_B \ge h_b - (p - b)$; $2r_C \ge h_c - (p - c)$. Cộng lại suy ra $2(r_A + r_B + r_C) + p \ge h_a + h_b + h_c$. Đẳng thức xảy ra khi và chỉ khi $\triangle ABC$ đều. $\square$

**Nhận xét.** Ngoài bạn Đức, các bạn ở Hòa Bình, Bình Định, Nam Định, Vĩnh Phúc, Bắc Giang, Hà Nội, Hà Tây, Hải Phòng, Nghệ An và Đắk Lắk có lời giải tốt.

*NGUYỄN MINH HÀ*

### Bài T12/352

*Cho hình chóp tam giác $S.MNP$ có $\widehat{MSN} + \widehat{NSP} + \widehat{PSM} = 180^\circ$ và các góc phẳng nhị diện cạnh $SM, SN, SP$ theo thứ tự là $\alpha, \beta, \gamma$. Chứng minh rằng $\cos\alpha + \cos\beta + \cos\gamma = 1$.*

**Lời giải** *(Dựa theo bạn Nguyễn Quốc Đại, 11 chuyên Toán, THPT Lê Hồng Phong, TP. Nam Định).* Kí hiệu $\widehat{ySz} = a$, $\widehat{zSx} = b$, $\widehat{xSy} = c$; các góc phẳng nhị diện cạnh $Sx, Sy, Sz$ là $\alpha, \beta, \gamma$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/356/figures/giai-352-t12.svg' | relative_url }}" alt="Hình vẽ lời giải Bài T12/352 — hình chóp tam giác S.MNP và góc tam diện Sxyz">
  <figcaption>Hình vẽ Bài T12/352</figcaption>
</figure>

Trước hết ta chứng minh *Định lí cosin thứ nhất trong góc tam diện*:

$$\cos a = \cos b \cos c + \sin b \sin c \cos\alpha. \qquad (*)$$

*Chứng minh.* Trên các cạnh $Sx, Sy, Sz$ lần lượt lấy các vectơ đơn vị $\overrightarrow{SA}, \overrightarrow{SB}, \overrightarrow{SC}$. Gọi $B'$ và $C'$ lần lượt là hình chiếu của $B$ và $C$ trên $Sx$; thế thì $(\overrightarrow{B'B}, \overrightarrow{C'C}) = \alpha$.

Một mặt: $\overrightarrow{B'B} \cdot \overrightarrow{C'C} = \sin b \sin c \cos\alpha$ *(1)*. Mặt khác, từ $\overrightarrow{B'B} = \overrightarrow{SB} - \overrightarrow{SB'}$, $\overrightarrow{C'C} = \overrightarrow{SC} - \overrightarrow{SC'}$ nên

$$\overrightarrow{B'B} \cdot \overrightarrow{C'C} = \overrightarrow{SB}\cdot\overrightarrow{SC} + \overrightarrow{SB'}\cdot\overrightarrow{SC'} - (\overrightarrow{SC}\cdot\overrightarrow{SB'} + \overrightarrow{SB}\cdot\overrightarrow{SC'}) = \cos a - \cos b \cos c. \qquad (2)$$

Từ (1) và (2) suy ra $(*)$. Trở lại bài toán, với giả thiết $a + b + c = 180^\circ$ ta được $\cos a = -\cos(b + c)$, kết hợp với $(*)$ suy ra

$$\cos b \cos c + \sin b \sin c \cos\alpha = -\cos b \cos c + \sin b \sin c \implies \cos\alpha = 1 - 2\cot b \cot c. \qquad (6)$$

Mặt khác với $a + b + c = 180^\circ$ thì $\cot a \cot b + \cot b \cot c + \cot c \cot a = 1$. Từ (6) cùng hai biểu thức tương tự suy ra $\cos\alpha + \cos\beta + \cos\gamma = 1$. $\square$

**Nhận xét.** Các bạn ở Hải Dương, Hải Phòng, Thanh Hóa, Quảng Ninh và Bến Tre có lời giải đúng và gọn gàng hơn cả.

*NGUYỄN ĐĂNG PHẤT*

### Bài L1/352

*Một ôtô có khối lượng $m = 1200\text{ kg}$. Sau khi bị hãm phanh cả bốn bánh, xe chuyển động chậm dần với gia tốc $a = 0{,}5g$ (lấy $g = 9{,}8\text{ m/s}^2$). Cho biết trọng tâm $G$ của ôtô cách mặt đường $75\text{ cm}$ và nằm giữa hai trục trước và sau xe, chúng cách nhau $3{,}0\text{ m}$. Tính độ lớn của lực ma sát mà mặt đường tác dụng lên các bánh trước và các bánh sau. Hỏi phanh trước hay phanh sau chóng hỏng hơn?*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/356/figures/giai-352-l1.svg' | relative_url }}" alt="Hình vẽ lời giải Bài L1/352 — các ngoại lực tác dụng lên ôtô khi hãm phanh">
  <figcaption>Hình vẽ Bài L1/352</figcaption>
</figure>

**Lời giải.** Chiếu phương trình định luật II Newton lên hai trục $Ox$ và $Oy$:

$$Ox: -(F_1 + F_2) = -ma \Rightarrow F_1 + F_2 = 5880\text{ (N)} \qquad (1)$$

$$Oy: N_1 + N_2 - mg = 0 \Rightarrow \frac{F_1 + F_2}{\mu} = mg \qquad (2)$$

($\mu$ là hệ số ma sát). Áp dụng quy tắc momen đối với $G$:

$$1{,}5N_1 = 1{,}5N_2 + 0{,}75F_1 + 0{,}75F_2 \Rightarrow \frac{1{,}5(F_1 - F_2)}{\mu} = 0{,}75(F_1 + F_2). \qquad (3)$$

Từ (1), (2), (3) và thay số ta được $F_1 = 3675\text{ N}$ và $F_2 = 2205\text{ N}$. Vì vậy **phanh trước chóng hỏng hơn**. $\square$

**Nhận xét.** Các bạn có lời giải gọn và đáp số đúng đến từ Vĩnh Phúc, Hưng Yên, Hà Nam, Thanh Hóa, Nghệ An, Quảng Trị và Quảng Ngãi.

*MAI ANH*

### Bài L2/352

*Hai vật I và II có khối lượng thứ tự là $m, 2m$ được nối với nhau và đều nằm trên vật III có khối lượng $5m$ như hình vẽ. Biết dây nhẹ không giãn, khối lượng ròng rọc không đáng kể, bỏ qua ma sát ở ròng rọc và ma sát giữa vật III với sàn. Tác dụng một lực $F$ nằm ngang lên vật II. Hệ số ma sát giữa các vật I, II với vật III là $k$. Tìm gia tốc của mỗi vật.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/356/figures/giai-352-l2-de.svg' | relative_url }}" alt="Hình vẽ đề Bài L2/352 — hệ ba vật I, II, III và ròng rọc">
  <figcaption>Hình vẽ đề Bài L2/352</figcaption>
</figure>

**Lời giải.** Các lực tác dụng theo phương ngang lên mỗi vật như hình vẽ dưới đây.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/356/figures/giai-352-l2-luc.svg' | relative_url }}" alt="Phân tích lực tác dụng lên hệ ba vật trong Bài L2/352">
  <figcaption>Phân tích lực Bài L2/352</figcaption>
</figure>

Tùy theo độ lớn của lực $F$, có thể xảy ra các trường hợp:

1) **Cả hệ đứng yên** khi $F \le 2kmg$ ($a_\text{I} = a_\text{II} = a_\text{III} = 0$).
2) **Vật I trượt trên vật III, còn vật II không trượt trên vật III:** khi ấy $F_{ms1} = kmg$, còn $F_{ms2} < 2kmg$. Ta có

$$T - kmg = ma_\text{I}, \qquad F - T - kmg = (2m + 5m)a_\text{II}, \qquad a_\text{I} = a_\text{II} = a_\text{III} = a \implies a = \frac{F - 2kmg}{8m}.$$

Đối với vật III: $F_{ms2} - kmg = 5ma$. Điều kiện $a > 0$ và $F_{ms2} < 2kmg$ cho $a < \dfrac{kg}{5}$, suy ra $2kmg < F < 3{,}6kmg$.
3) **Cả hai vật I và II đều trượt trên vật III** khi $F \ge 3{,}6kmg$. Khi đó:

$$a_\text{I} = a_\text{II} = \frac{F - F_{ms1} - F_{ms2}}{3m} = \frac{F - 3kmg}{3m}, \qquad a_\text{III} = \frac{F_{ms2} - F_{ms1}}{5m} = \frac{2kmg - kmg}{5m} = 0{,}2kg. \quad \square$$

**Nhận xét.** Rất nhiều bạn đến từ Thái Nguyên, Tuyên Quang, Phú Thọ, Vĩnh Phúc, Nghệ An, Hà Nam, Nam Định, Hưng Yên, Thanh Hóa, Hà Tĩnh, Quảng Bình và Cần Thơ có lời giải tốt.

*NGUYỄN VĂN THUẬN*
