---
layout: thtt_article
title: "Giải bài kì trước (Các bài của số 367)"
slug: "10-giai-bai-ky-truoc-367"
section: "Giải bài kì trước"
author: "Ban Biên tập THTT"
issue: 371
month: "05"
year: 2008
magazine_pages: "18–25"
pages: "18–25"
lang: vi
permalink: /thtt/371/10-giai-bai-ky-truoc-367/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/371/photos/banner-giaibai.webp' | relative_url }}" alt="Chuyên mục Giải bài kì trước">
</figure>

### Bài T1/367

*So sánh tổng $S$ gồm $100$ số hạng*

$$S = \frac{1}{1 \cdot 1 \cdot 3} + \frac{1}{2 \cdot 3 \cdot 5} + \frac{1}{3 \cdot 5 \cdot 7} + \frac{1}{4 \cdot 7 \cdot 9} + \cdots + \frac{1}{100 \cdot 199 \cdot 201}$$

*với $\dfrac{2}{3}$.*

**Lời giải.** Ta so sánh tổng $S$ với một tổng dễ tính hơn mà mỗi số hạng của $S$ đều không lớn hơn số hạng tương ứng. Do

$$\frac{1}{n(2n - 1)(2n + 1)} < \frac{1}{(2n - 1)(2n + 1)}$$

với mọi $n = 1, 2, 3, \ldots, 100$ nên $S < P$ với

$$P = \frac{1}{1 \cdot 3} + \frac{1}{3 \cdot 5} + \frac{1}{5 \cdot 7} + \cdots + \frac{1}{197 \cdot 199} + \frac{1}{199 \cdot 201}.$$

Áp dụng đẳng thức $\dfrac{2}{m(m + 2)} = \dfrac{1}{m} - \dfrac{1}{m + 2}$ với mọi $m = 1, 3, 5, \ldots, 199$ ta có:

$$2P = \left(\frac{1}{1} - \frac{1}{3}\right) + \left(\frac{1}{3} - \frac{1}{5}\right) + \cdots + \left(\frac{1}{199} - \frac{1}{201}\right) = 1 - \frac{1}{201} < 1.$$

Từ đó $S < P < \dfrac{1}{2}$, suy ra $S < \dfrac{2}{3}$. $\square$

*Nhận xét.* 1) Một cách khác: từ $\dfrac{1}{n(2n - 1)(2n + 1)} < \dfrac{1}{n(n + 1)(n + 2)} = \dfrac{1}{2}\left(\dfrac{1}{n(n + 1)} - \dfrac{1}{(n + 1)(n + 2)}\right)$ suy ra $S < \dfrac{5}{12} < \dfrac{2}{3}$ (đúng cho tổng quát $n$ số hạng). Nhiều bạn ở Phú Thọ, Vĩnh Phúc, Hải Dương, Bắc Ninh, Nghệ An, Hà Tĩnh, Đắk Lắk có lời giải ngắn gọn, rõ ràng. *(Việt Hải)*

---

### Bài T2/367

*Cho tam giác $ABC$ cân ở $A$ với $\widehat{BAC} < 90^\circ$ và các đường cao $BD, AH$. Trên tia $BD$ lấy điểm $K$ sao cho $BK = BA$. Tính số đo của góc $HAK$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/371/figures/giai-t2-367.svg' | relative_url }}" alt="Hình vẽ lời giải Bài T2/367">
</figure>

**Lời giải.** Vì tam giác $ABC$ cân tại $A$ nên đường cao $AH$ đồng thời là đường phân giác góc $\widehat{BAC}$, suy ra $\widehat{A_2} = \widehat{A_3}$. Mặt khác, $BA = BK$ (gt) nên $\triangle ABK$ cân tại $B$, suy ra $\widehat{BKA} = \widehat{BAK}$ hay

$$\widehat{BKA} = \widehat{A_1} + 2\widehat{A_2} \tag{1}$$

Trong tam giác vuông $ADK$ có

$$\widehat{K} + \widehat{A_1} = 90^\circ \tag{2}$$

Thay (1) vào (2) ta được $2\widehat{A_1} + 2\widehat{A_2} = 90^\circ$, suy ra $\widehat{A_1} + \widehat{A_2} = 45^\circ$. Vậy $\widehat{HAK} = 45^\circ$. $\square$

*Nhận xét.* Ngoài cách tính trực tiếp, có thể lấy $I = AK \cap BC$ rồi chứng minh $\triangle AHI$ vuông cân tại $H$, hoặc hạ $KJ \perp AH$ rồi chứng minh $\triangle AJK$ vuông cân tại $J$. Nếu $\widehat{BAC} > 90^\circ$ thì $\widehat{HAK} = 135^\circ$. Nhiều bạn trên cả nước có lời giải đúng, ngắn gọn. *(Nguyễn Xuân Bình)*

---

### Bài T3/367

*Cho $0 < b < a \le 4$ và $2ab \le 3a + 4b$. Tìm giá trị lớn nhất của $a^2 + b^2$.*

**Lời giải.**

*Cách 1.*
- Với $0 < b \le 3$, $0 < b < a \le 4$ thì $a^2 + b^2 \le 4^2 + 3^2 = 25$. Đẳng thức xảy ra khi và chỉ khi $a = 4, b = 3$.
- Với $3 < b < a \le 4$ thì $0 < a - b < 4 - 3 = 1$, do đó $(a - b)^2 < a - b$. Suy ra
  $$a^2 + b^2 < 2ab + a - b \le (3a + 4b) + a - b = 4a + 3b \tag{1}$$
  Mặt khác, áp dụng BĐT Bunyakovski:
  $$(4a + 3b)^2 \le (4^2 + 3^2)(a^2 + b^2) \tag{2}$$
  Từ (1) và (2) suy ra $(a^2 + b^2)^2 < 25(a^2 + b^2)$, tức là $a^2 + b^2 < 25$.

*Cách 2.* Do $0 < b < a \le 4$ nên $(4 - a)(b - a) \le 0 \Leftrightarrow 3a + 4b \le ab + 7a - a^2$. Lại có $2ab \le 3a + 4b$ suy ra $2ab \le ab + 7a - a^2 \Leftrightarrow b \le 7 - a$. Do đó

$$a^2 + b^2 \le a^2 + (7 - a)^2 = 2a^2 - 14a + 49 = 2(a - 4)(a - 3) + 25.$$

- Với $0 < b < a < 3$ thì $a^2 + b^2 < 3^2 + 3^2 = 18$.
- Với $3 \le a \le 4$ thì $(a - 4)(a - 3) \le 0$, suy ra $a^2 + b^2 \le 25$. Đẳng thức xảy ra khi và chỉ khi $a = 4, b = 7 - a = 3$.

*Kết luận.* Giá trị lớn nhất của $a^2 + b^2$ là $25$, đạt được khi và chỉ khi $a = 4, b = 3$. $\square$

*Nhận xét.* Nhiều bạn mắc sai lầm khi đánh giá $a(3 - 2b) \le 4(3 - 2b)$ mà quên xét dấu của $3 - 2b$. Nhiều bạn ở Hà Nội, Bắc Ninh, Vĩnh Phúc, Thái Bình, Nghệ An, Quảng Trị, Khánh Hòa, Phú Yên giải gọn theo hai cách trên. *(Phạm Thị Bạch Ngọc)*

---

### Bài T4/367

*Tìm hai nghiệm có tích bằng $1$ của phương trình*

$$5x^6 - 16x^4 - 33x^3 - 40x^2 + 8 = 0 \tag{1}$$

**Lời giải.** Phân tích vế trái thành nhân tử:

$$(1) \Leftrightarrow (5x^2 + 10x + 4)(x^4 - 2x^3 - 5x + 2) = 0 \Leftrightarrow (5x^2 + 10x + 4)(x^2 - 3x + 1)(x^2 + x + 2) = 0$$

$$\Leftrightarrow (5x^2 + 10x + 4)(x^2 - 3x + 1) = 0 \quad (\text{do } x^2 + x + 2 > 0, \forall x)$$

$$\Leftrightarrow \left[\begin{aligned} &5x^2 + 10x + 4 = 0 \\ &x^2 - 3x + 1 = 0 \end{aligned}\right. \Leftrightarrow \left[\begin{aligned} &x_{1,2} = \frac{-5 \pm \sqrt{5}}{5} \\ &x_{3,4} = \frac{3 \pm \sqrt{5}}{2}. \end{aligned}\right.$$

Chỉ có hai nghiệm $x_{3,4} = \dfrac{3 \pm \sqrt{5}}{2}$ có tích bằng $1$. Đó chính là hai nghiệm cần tìm. $\square$

*Nhận xét.* Không nhiều bạn tham gia giải bài này; các bạn giải tốt gồm đại diện từ Bắc Ninh, Vĩnh Phúc, Thái Bình, Thanh Hóa. *(Trần Hữu Nam)*

---

### Bài T5/367

*Xét tam giác $ABC$ vuông ở $A$ và $AC > AB$. Gọi $O$ là trung điểm của $BC$ và $I$ là tâm đường tròn nội tiếp của tam giác. Tính tỉ số các cạnh của tam giác $ABC$, biết rằng $\widehat{OIB} = 90^\circ$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/371/figures/giai-t5-367.svg' | relative_url }}" alt="Hình vẽ lời giải Bài T5/367">
</figure>

**Lời giải.** Gọi $D$ là giao điểm của $BI$ và $AC$. Ta thấy $\widehat{DIC} = \widehat{IBC} + \widehat{ICB} = 45^\circ$, suy ra $\widehat{OIC} = 45^\circ$. Từ đó $\triangle OIC = \triangle DIC$ (g.c.g), dẫn đến $OC = CD$. Sử dụng tính chất đường phân giác trong tam giác $ABC$, ta có

$$\frac{CD}{BC} = \frac{AD}{AB} = \frac{1}{2}, \quad \text{nên} \quad \frac{AC}{BC + AB} = \frac{1}{2},$$

nghĩa là

$$BC + AB = 2AC \tag{1}$$

Mặt khác, do $AC^2 = BC^2 - AB^2 = 2AC(BC - AB)$ nên $AC = 2(BC - AB)$, hay $AC - 2BC + 2AB = 0$. Từ (1) thu được $AC - 2BC + 2(2AC - BC) = 0$, vậy

$$\frac{AC}{BC} = \frac{4}{5} \tag{2}$$

Lại vì $\dfrac{BC + AB}{2BC} = \dfrac{4}{5}$, suy ra

$$\frac{AB}{BC} = \frac{3}{5} \tag{3}$$

Từ (2) và (3) nhận được tỉ lệ giữa độ dài các cạnh của tam giác $ABC$ là $AB : AC : BC = 3 : 4 : 5$. $\square$

*Nhận xét.* Đây là bài trong Đề thi chọn HSG Toán Quốc gia lớp 9, năm học 1993–1994 (xem THTT số 209). Tất cả các lời giải gửi về đều đúng; một số bạn dùng công thức Euler $OI^2 = R^2 - 2Rr$ nên lời giải dài hơn. *(Hồ Quang Vinh)*

---

### Bài T6/367

*Tìm tất cả các cặp số tự nhiên $(x; y)$ thỏa mãn điều kiện $y^x - 1 = (y - 1)!$ trong đó $y$ là một số nguyên tố.*

**Lời giải.** Ta có $y^x - 1 = (y - 1)! \Leftrightarrow y^{x-1} + y^{x-2} + \cdots + y + 1 = (y - 2)!$.

Trước hết ta chứng minh $y < 7$. Giả sử $(x; y)$ thỏa mãn với $y \ge 7$, do $y$ lẻ nên $\dfrac{y - 1}{2} \in \mathbb{N}^*$ và $2 < \dfrac{y - 1}{2} < y - 2$. Suy ra $(y - 2)! \mathrel{\vdots} 2 \cdot \dfrac{y - 1}{2}$ hay $(y - 2)! \mathrel{\vdots} (y - 1)$.

Lại có $y^i \equiv 1 \pmod{y - 1}$ với $i = 0, 1, 2, \ldots$ nên $y^{x-1} + y^{x-2} + \cdots + y + 1 \equiv x \pmod{y - 1}$. Suy ra $x \ge y - 1$. Điều này không thể xảy ra vì

$$y^{x-1} < y^{x-1} + y^{x-2} + \cdots + y + 1 = (y - 2)! < (y - 2)^{y-2} < y^{y-2} \Rightarrow x - 1 < y - 2 \text{ hay } x < y - 1.$$

Vậy $y < 7$. Do $y$ là số nguyên tố nên $y \in \{2; 3; 5\}$:
- Với $y = 2$, có $2^x - 1 = 1 \Rightarrow x = 1$;
- Với $y = 3$, có $3^x - 1 = 2 \Rightarrow x = 1$;
- Với $y = 5$, có $5^x - 1 = 24 \Rightarrow x = 2$.

Vậy có ba cặp số tự nhiên thỏa mãn là $(1; 2)$, $(1; 3)$ và $(2; 5)$. $\square$

*Nhận xét.* Bài toán không cần giả thiết $y$ là số nguyên tố vì nếu $d < y$ là ước của $y$ thì $(y - 1)! \mathrel{\vdots} d \Rightarrow (y^x - 1) \mathrel{\vdots} d \Rightarrow 1 \mathrel{\vdots} d \Rightarrow d = 1$. Các bạn tham gia đều giải đúng. *(Nguyễn Thanh Hồng)*

---

### Bài T7/367

*Cho $a, b, c$ là các số thực không âm. Chứng minh rằng*

$$(a^2 + b^2 + c^2)^2 \ge 4(a - b)(b - c)(c - a)(a + b + c).$$

*Đẳng thức xảy ra khi nào?*

**Lời giải.** Đặt $f(a, b, c) = (a^2 + b^2 + c^2)^2 - 4(a - b)(b - c)(c - a)(a + b + c)$. Ta cần chứng minh $f(a, b, c) \ge 0$. Vì $f(a, b, c) = f(b, c, a) = f(c, a, b)$ nên không mất tính tổng quát giả sử $c = \min(a, b, c)$.

Nếu $a \ge b \ge c$ thì hiển nhiên $f(a, b, c) \ge 0$. Xét trường hợp $b > a \ge c$: ta có

$$f(a, b, c) - f(a, b, 0) = (a^2 + b^2 + c^2)^2 - (a^2 + b^2)^2 - 4(a - b)\big((b - c)(c - a)(a + b + c) + ab(a + b)\big)$$

$$= \big((a^2 + b^2 + c^2)^2 - (a^2 + b^2)^2\big) + 4c(b - a)(a^2 + b^2 + ab - c^2) \ge 0.$$

Suy ra $f(a, b, c) \ge f(a, b, 0)$ *(1)*. Lại có

$$f(a, b, 0) = (a^2 + b^2)^2 + 4ab(a^2 - b^2) = a^4 + 4a^2 b^2 + b^4 + 4a^3 b - 2a^2 b^2 - 4ab^3 = (a^2 + 2ab - b^2)^2 \ge 0 \tag{2}$$

Từ (1) và (2) suy ra $f(a, b, c) \ge 0$ (đpcm). Đẳng thức xảy ra khi $c = 0$ và $a^2 + 2ab - b^2 = 0$, tức là $a = (\sqrt{2} - 1)b$ (do $a, b \ge 0$).

Vậy đẳng thức xảy ra khi và chỉ khi $(a; b; c)$ là một trong các hoán vị vòng quanh $\big((\sqrt{2} - 1)t;\; t;\; 0\big)$, $\big(t;\; 0;\; (\sqrt{2} - 1)t\big)$, $\big(0;\; (\sqrt{2} - 1)t;\; t\big)$ với $t \ge 0$ bất kì. $\square$

*Nhận xét.* Một số bạn nhầm khi giả thiết $a \ge b \ge c$ vì bài toán chỉ đối xứng vòng quanh, chỉ được giả thiết $c = \min(a, b, c)$. Nhiều bạn từ Vĩnh Phúc, Bắc Ninh, Ninh Bình, Thanh Hóa, Nghệ An, Hà Tĩnh, Đà Nẵng, Phú Yên, Bình Thuận, Bình Phước giải tốt. *(Nguyễn Anh Dũng)*

---

### Bài T8/367

*Cho tam giác $ABC$ cân tại $A$ và $BC \le AC$. Lấy điểm $M$ trên $AB$ và điểm $N$ trên $AC$ ($M$ khác $A, B$) sao cho $MN$ tiếp xúc với đường tròn nội tiếp tam giác đó. Tìm giá trị lớn nhất của biểu thức $p = \dfrac{AM}{BM \cdot CN}$ khi điểm $M$ di động trên cạnh $AB$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/371/figures/giai-t8-367.svg' | relative_url }}" alt="Hình vẽ lời giải Bài T8/367">
</figure>

**Lời giải** *(theo bạn Trịnh Ngọc Dương, 12A1 Toán, khối THPT chuyên ĐHKHTN, ĐHQG Hà Nội)*. Đặt $AM = x$, $AN = y$ ($0 < x < b$, $0 < y < b$), với $BC = a$, $AB = AC = b$ và $a \le b$. Gọi $r$ là bán kính đường tròn $(I, r)$ nội tiếp $\triangle ABC$; do $(I, r)$ cũng nội tiếp tứ giác $BCNM$ nên $BM + CN = BC + MN = (2b - x - y)$.

Tính diện tích $S$ của $\triangle ABC$ theo hai cách:

$$S = \frac{1}{2}b^2 \sin A = \frac{1}{2}(a + 2b)r \tag{1}$$

Mặt khác $S = S_{BCNM} + S_{AMN}$ nên

$$\frac{1}{2}b^2 \sin A = (2b - x - y)r + \frac{1}{2}xy\sin A \tag{2}$$

Khử $\sin A$ và $r$ từ (1) và (2) thu được $(a + 2b)(b^2 - xy) = 2b^2(2b - x - y)$ *(3)*, từ đó:

$$y = \frac{b^2(2x + a - 2b)}{(a + 2b)x - 2b^2} \tag{4}$$

$$CN = b - y = \frac{ab(b - x)}{2b^2 - (a + 2b)x} \tag{5}$$

Thay $b - y$ vào $p = \dfrac{x}{(b - x)(b - y)}$ ta được:

$$p = p(x) = \frac{[2b^2 - (a + 2b)x]x}{ab(b - x)^2} = \frac{b}{a^2} - \frac{1}{b}\left(\frac{x}{b - x} - \frac{b}{a}\right)^2 \le \frac{b}{a^2} \tag{7}$$

Dấu bằng xảy ra khi và chỉ khi $\dfrac{x}{b - x} = \dfrac{b}{a} \Leftrightarrow x = \dfrac{b^2}{a + b} \Leftrightarrow y = b - a \ge 0$.

Tóm lại, $p$ đạt giá trị lớn nhất bằng $\dfrac{b}{a^2}$ khi và chỉ khi $M$ trên cạnh $AB$ và $AM = \dfrac{b^2}{a + b}$. $\square$

*Nhận xét.* Rất ít bạn tham gia giải bài này (chỉ có 3 bạn); bạn Trịnh Ngọc Dương là người duy nhất giải trọn vẹn và ngắn gọn. *(Nguyễn Đăng Phất)*

---

### Bài T9/367

*Cho tam giác $ABC$ nội tiếp đường tròn tâm $O$. Lấy điểm $P$ nào đó trên đường thẳng $BC$ ($P$ khác $B, C$). Đường tròn tâm $O$ cắt đường thẳng $AP$ ở $N$ và cắt đường tròn đường kính $AP$ ở $E$ ($N, E$ đều khác $A$). Gọi $M$ là giao điểm của $BC$ và $AE$. Chứng minh rằng đường thẳng $MN$ luôn đi qua một điểm cố định.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/371/figures/giai-t9-367.svg' | relative_url }}" alt="Hình vẽ lời giải Bài T9/367">
</figure>

**Lời giải.** Xét hai trường hợp:

*Trường hợp 1.* $\widehat{ABC} = 90^\circ$. Ta có $B \equiv E \equiv M$. Suy ra $MN$ luôn đi qua điểm cố định $B$.

*Trường hợp 2.* $\widehat{ABC} \ne 90^\circ$. Gọi $H$ là giao điểm của đường tròn đường kính $AP$ với $BC$. Ta có $\widehat{AHP} = 90^\circ$, suy ra $H$ cố định và $H \ne B$. Gọi $K$ là giao điểm của $MN$ và đường tròn $(O)$ ($K \ne N$), gọi $L$ là giao điểm của $KH$ và đường tròn $(O)$ ($L \ne K$).

Ta có

$$(HM, HE) \equiv (HP, HE) \equiv (AP, AE) \equiv (AN, AE) \equiv (KN, KE) \equiv (KM, KE) \pmod{\pi}.$$

Suy ra $H, M, E, K$ cùng thuộc một đường tròn. Do đó

$$(AL, BC) \equiv (AL, KL) + (KH, MH) \equiv (AE, KE) + (KE, ME) \equiv (AE, ME) \equiv 0 \pmod{\pi}.$$

Vậy $AL \parallel BC$, suy ra $L$ cố định, kéo theo $K$ cố định. Do đó đường thẳng $MN$ luôn đi qua điểm cố định $K$. $\square$

*Nhận xét.* Chỉ có 5 bạn biết dùng góc định hướng để tránh phụ thuộc hình vẽ nhưng còn nhầm lẫn khi viết kí hiệu đồng dư thức góc. *(Nguyễn Minh Hà)*

---

### Bài T10/367

*Cho dãy số $(u_n)$ ($n = 1, 2, \ldots$) được xác định như sau: $u_1 = 1$, $u_{n+1} = \dfrac{16u_n^3 + 27u_n}{48u_n^2 + 9}$. Tìm phần nguyên của tổng $S$ gồm $2008$ số hạng*

$$S = \frac{1}{4u_1 + 3} + \frac{1}{4u_2 + 3} + \cdots + \frac{1}{4u_{2008} + 3}.$$

**Lời giải** *(theo bạn Trần Văn Hạnh, 11A5, THPT Ninh Giang, Hải Dương)*. Bằng quy nạp ta chứng minh $u_n > \dfrac{3}{4}$ ($\forall n \ge 1$). Hiển nhiên $u_1 = 1 > \dfrac{3}{4}$. Giả sử $u_k > \dfrac{3}{4}$, khi đó

$$u_{k+1} - \frac{3}{4} = \frac{16u_k^3 + 27u_k}{48u_k^2 + 9} - \frac{3}{4} = \frac{(4u_k - 3)^3}{4(48u_k^2 + 9)} > 0.$$

Do đó $u_n > \dfrac{3}{4}$ với mọi $n \ge 1$. Vậy $S < \dfrac{2008}{4 \cdot \frac{3}{4} + 3} < 335$.

Mặt khác, $\dfrac{u_{n+1}}{u_n} = \dfrac{16u_n^2 + 27}{48u_n^2 + 9} < 1 \Leftrightarrow u_n > \dfrac{3}{4}$ (đúng), nên dãy giảm. Do đó

$$S > \frac{1}{4u_1 + 3} + \frac{1}{4u_2 + 3} + \frac{2006}{4u_3 + 3}.$$

Tính được $u_1 = 1$, $u_2 = \dfrac{43}{57}$, $u_3 < 0{,}751$, suy ra $S > 334{,}42 > 334$. Thành thử $[S] = 334$. $\square$

*Nhận xét.* Một số bạn tính trực tiếp được $S = \dfrac{2008}{6} - \dfrac{1}{6}\displaystyle\sum_{i=1}^{2007} \left(\dfrac{1}{7}\right)^{3^i}$ và tổng quát hóa với $n$ số hạng: $[S_n] = \left[\dfrac{n}{6}\right]$ nếu $n \not\vdots 6$ và $[S_n] = \left[\dfrac{n}{6}\right] - 1$ nếu $n \mathrel{\vdots} 6$ (bạn Vũ Thị Thu Hà, THPT chuyên Vĩnh Phúc). *(Đặng Hùng Thắng)*

---

### Bài T11/367

*Tìm giá trị nhỏ nhất của biểu thức $P = \dfrac{1}{\cos^6 a} + \dfrac{1}{\cos^6 b} + \dfrac{1}{\cos^6 c}$, trong đó ba số $a, b, c$ lập thành một cấp số cộng với công sai bằng $\dfrac{\pi}{3}$.*

**Lời giải.** Theo giả thiết $a = b - \dfrac{\pi}{3}$ và $c = b + \dfrac{\pi}{3}$. Đặt $\cos^2 b = t$ ($0 < t \le 1$) và $\cos^2 3b = m$ ($0 < m \le 1$) thì

$$\cos^2 3a = \cos^2 3\left(\frac{\pi}{3} - b\right) = \cos^2 3b = m; \qquad \cos^2 3c = \cos^2 3\left(\frac{\pi}{3} + b\right) = \cos^2 3b = m,$$

và $(4\cos^3 b - 3\cos b)^2 = \cos^2 b(4\cos^2 b - 3)^2 = m$, hay phương trình $16t^3 - 24t^2 + 9t - m = 0$ ($0 < m \le 1$) có các nghiệm $t_1 = \cos^2 b$, $t_2 = \cos^2\left(\dfrac{\pi}{3} - b\right)$, $t_3 = \cos^2\left(\dfrac{\pi}{3} + b\right)$.

Suy ra phương trình $mu^3 - 9u^2 + 24u - 16 = 0$ có các nghiệm $u_1 = \dfrac{1}{\cos^2 b}$, $u_2 = \dfrac{1}{\cos^2\left(\frac{\pi}{3} - b\right)}$, $u_3 = \dfrac{1}{\cos^2\left(\frac{\pi}{3} + b\right)}$.

Khi đó $P = u_1^3 + u_2^3 + u_3^3$. Sử dụng định lí Viète và hằng đẳng thức $u_1^3 + u_2^3 + u_3^3 = (u_1 + u_2 + u_3)^3 - 3(u_1 + u_2)(u_2 + u_3)(u_3 + u_1)$, ta thu được

$$P = \left(\frac{9}{m}\right)^3 - 3\left(\frac{9}{m} - u_1\right)\left(\frac{9}{m} - u_2\right)\left(\frac{9}{m} - u_3\right) = x^3 - 8x^2 + \frac{16}{3}x, \quad x = \frac{9}{m} \ge 9.$$

Vì $P'(x) = 3x^2 - 16x + \dfrac{16}{3} > 0, \forall x \ge 9$, nên $P(x)$ đồng biến trên $[9; +\infty)$.

Suy ra $\min P = P(9) = 129$, đạt được khi $m = 1 \Leftrightarrow \sin 3b = 0 \Leftrightarrow b = \dfrac{k\pi}{3}$, $a = (k - 1)\dfrac{\pi}{3}$, $c = (k + 1)\dfrac{\pi}{3}$ ($k \in \mathbb{Z}$). $\square$

*Nhận xét.* Một số bạn giải trực tiếp bằng $\tan 3b = \tan b \tan\left(\dfrac{\pi}{3} - b\right)\tan\left(\dfrac{\pi}{3} + b\right) = \dfrac{3\tan b - \tan^3 b}{1 - 3\tan^2 b}$ và $\dfrac{1}{\cos^2 b} = 1 + \tan^2 b$. *(Nguyễn Văn Mậu)*

---

### Bài T12/367

*Cho hàm số $f(x)$ xác định trên đoạn $[0; 1]$ thỏa mãn ba tính chất sau:*
i) $f(1) = 1$;
ii) $f(x) = \dfrac{1}{3}\left(f\left(\dfrac{x}{3}\right) + f\left(\dfrac{x + 1}{3}\right) + f\left(\dfrac{x + 2}{3}\right)\right)$ với mọi $x \in [0; 1]$;
iii) Với mọi số thực dương $\varepsilon$ nhỏ tùy ý, luôn có một số dương $\delta_\varepsilon$ sao cho: Với mọi $x, y \in [0; 1]$ mà $|x - y| < \delta_\varepsilon$ thì $|f(x) - f(y)| < \varepsilon$.

*Chứng minh rằng $f(x) = 1$ với mọi $x \in [0; 1]$.*

**Lời giải.** Theo giả thiết, với mọi $\varepsilon > 0$ luôn tồn tại $\delta > 0$ sao cho nếu $|x - y| < \delta$ thì $|f(x) - f(y)| < \varepsilon$.

Xét $x, y \in [0; 1]$ tùy ý mà $|x - y| < 3\delta$, ta có

$$|f(x) - f(y)| = \frac{1}{3}\left|\sum_{i=0}^2 \left(f\left(\frac{x + i}{3}\right) - f\left(\frac{y + i}{3}\right)\right)\right| \le \frac{1}{3}\sum_{i=0}^2 \left|f\left(\frac{x + i}{3}\right) - f\left(\frac{y + i}{3}\right)\right| < \varepsilon$$

do $\left|\dfrac{x + i}{3} - \dfrac{y + i}{3}\right| = \dfrac{|x - y|}{3} < \delta$ với mọi $i = 0, 1, 2$.

Lặp lại tương tự ta suy ra $|f(x) - f(y)| < \varepsilon$ với mọi $x, y \in [0; 1]$, $|x - y| < 3^m \delta$ và mọi $m \in \mathbb{N}$. Như vậy $|f(x) - f(y)| < \varepsilon$ với mọi $x, y \in [0; 1]$ và mọi $\varepsilon > 0$. Do đó $f(x) = f(y)$ với mọi $x, y \in [0; 1]$. Bởi vậy $f(x) = f(1) = 1$ với mọi $x \in [0; 1]$. $\square$

*Nhận xét.* Hai bạn có lời giải như trên là Nguyễn Ngọc Trung (ĐHKHTN, ĐHQG Hà Nội) và Võ Thành Văn (PTCT, ĐHKH Huế). *(Nguyễn Minh Đức)*

---

### Bài L1/367

*Hai điện tích điểm $A$ và $B$ có khối lượng và điện tích tương ứng là $(-q, m)$ và $(2q, 2m)$ được nối với nhau bởi một lò xo nhẹ, cách điện có độ cứng $K$, đặt trên mặt phẳng nằm ngang nhẵn cách điện. Người ta tạo ra một điện trường đều có cường độ $E$ hướng từ $A$ đến $B$. Hãy tìm độ giãn lớn nhất của lò xo, biết rằng ở thời điểm ban đầu lò xo không biến dạng. Bỏ qua tương tác điện giữa hai quả cầu.*

**Lời giải.** Gia tốc khối tâm của hệ hướng từ $A$ đến $B$ có độ lớn $a_G = \dfrac{qE}{3m}$. Trong hệ quy chiếu gắn với khối tâm $G$, lực quán tính tác dụng lên hai điện tích $A$ và $B$ có hướng từ $B$ đến $A$, có độ lớn lần lượt bằng $\dfrac{qE}{3}$ và $\dfrac{2qE}{3}$.

Ở thời điểm lò xo giãn cực đại thì độ dịch chuyển của hai điện tích $A$ và $B$ tương ứng là $\Delta l_1$ và $\Delta l_2$, khi đó vận tốc của cả hai điện tích bằng không. Áp dụng định luật bảo toàn năng lượng ta có

$$\left(\frac{qE}{3} + qE\right)\Delta l_1 + \left(2qE - \frac{2qE}{3}\right)\Delta l_2 = \frac{1}{2}K(\Delta l_1 + \Delta l_2)^2$$

$$\Leftrightarrow \frac{4qE}{3}(\Delta l_1 + \Delta l_2) = \frac{1}{2}K(\Delta l_1 + \Delta l_2)^2.$$

Từ phương trình này rút ra $\Delta l_1 + \Delta l_2 = \dfrac{8qE}{3K}$. Vậy độ giãn cực đại của lò xo là $\dfrac{8qE}{3K}$. $\square$

*Nhận xét.* Hai bạn giải đúng là Nguyễn Mạnh Quân (THPT chuyên Nguyễn Huệ, Hà Tây) và Lê Ngọc Sáng (THPT chuyên Quang Trung, Bình Phước). *(Nguyễn Xuân Quang)*

---

### Bài L2/367

*Một sợi dây xích $AOD$ có độ dài $l$, đầu $D$ chạm đất, đầu $A$ được giữ chặt trên mặt bàn nằm ngang $OA$. Cho biết $OD = h$. Khi thả đầu $A$ ra sợi dây xích sẽ tuột xuống đất. Tìm vận tốc của đầu $A$ khi nó tới mép bàn $O$. Áp dụng số: $l = 50\text{ cm}$, $h = 30\text{ cm}$, $g = 9{,}81\text{ m/s}^2$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/371/figures/giai-l2-367-1.svg' | relative_url }}" alt="Hình vẽ đề Bài L2/367 — Dây xích AOD trên mặt bàn">
</figure>

**Lời giải.** Gọi $M$ là khối lượng của sợi dây xích. Giả sử ở thời điểm $t$, đầu trên $A$ của xích dịch chuyển tới $B$ với $AB = x$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/371/figures/giai-l2-367-2.svg' | relative_url }}" alt="Hình vẽ lời giải Bài L2/367 — Dây xích dịch chuyển đoạn x">
</figure>

Theo định lí biến thiên động lượng:

$$dp = d(mv) = m\,dv + v\,dm = F\,dt \tag{1}$$

trong đó $m$ là khối lượng phần xích $BOD$:

$$m = \frac{M}{l}(l - x) \Rightarrow dm = -\frac{M}{l}\,dx,$$

còn $F$ là trọng lượng của phần xích $OD$: $F = \dfrac{M}{l}hg$. Thay $m, dm$ và $F$ vào (1):

$$\frac{M}{l}(l - x)\,dv - \frac{Mv}{l}\,dx = \frac{M}{l}hg\,dt \tag{2}$$

Từ $v = \dfrac{dx}{dt}$, suy ra $dt = \dfrac{dx}{v}$ *(3)*. Thay (3) vào (2) ta được

$$(l - x)\,dv - v\,dx = \frac{hg}{v}\,dx \tag{4}$$

Biến đổi (4) về dạng $\dfrac{v\,dv}{v^2 + gh} = \dfrac{dx}{l - x}$. Lấy tích phân hai vế:

$$\int_0^v \frac{v\,dv}{v^2 + gh} = \int_0^{l - h} \frac{dx}{l - x}.$$

Cuối cùng ta tìm được

$$v = \sqrt{(l^2 - h^2)\frac{g}{h}}.$$

Áp dụng số: $v = \sqrt{(0{,}5^2 - 0{,}3^2)\dfrac{9{,}81}{0{,}3}} \approx 2{,}3\text{ m/s}$. $\square$

*Nhận xét.* Bạn Phạm Văn Tâm (THPT chuyên Quang Trung, Bình Phước) có lời giải tốt. *(Nguyễn Văn Thuận)*
