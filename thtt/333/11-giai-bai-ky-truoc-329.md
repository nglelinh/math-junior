---
layout: thtt_article
title: "Giải bài kì trước (Các bài của số 329)"
slug: "11-giai-bai-ky-truoc-329"
section: "Giải bài kì trước"
author: "Nhiều tác giả"
issue: 333
month: "03"
year: 2005
magazine_pages: "16–23"
pages: "16–23"
lang: vi
permalink: /thtt/333/11-giai-bai-ky-truoc-329/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/333/photos/banner-giai-bai-ky-truoc.webp' | relative_url }}" alt="Chuyên mục Giải bài kì trước">
</figure>

## Bài T1/329 (Lớp 6)

*Giả sử $p, q$ là hai số nguyên tố thỏa mãn $p > q > 3$ và $p - q = 2$. Chứng minh rằng $p + q$ chia hết cho $12$.*

**Lời giải.** Xét các số $p, q$ dạng $6k + r$ với $r \in \{0, 1, 2, 3, 4, 5\}$ ta thấy $6k$, $6k+2 = 2(3k+1)$, $6k+3 = 3(2k+1)$, $6k+4 = 2(3k+2)$ đều là hợp số khi $p, q > 5$. Với $p = 5$ thì $q = 3$ trái giả thiết.

Như vậy $p$ chỉ có thể có hai dạng $6k+1$ và $6k+5$ với $k \ge 1$. Nếu $p = 6k+5$ thì $q = p - 2 = 6k + 3$ là hợp số. Nếu $p = 6k+1$ thì $q = p - 2 = 6k - 1$, lúc đó $p + q = (6k+1) + (6k-1) = 12k$ chia hết cho $12$.

*Nhận xét:* Nhiều bạn thiếu sót khi chỉ xét một dạng của $p$; một số bạn khác xét dạng $4k+r$ hoặc $3k+r$ để lập luận $p+q$ chia hết cho $4$ và cho $3$ nên dài hơn. *(Nhiều bạn học sinh từ Phú Thọ, Vĩnh Phúc, Hà Nội, Hà Tây, Bắc Ninh, Thanh Hóa, Nghệ An, Gia Lai, TP. Hồ Chí Minh có lời giải gọn.)* — *Việt Hải*

## Bài T2/329 (Lớp 7)

*Tìm giá trị lớn nhất của biểu thức $P = (a-b)^4 + (b-c)^4 + (c-a)^4$, trong đó $a, b, c$ là các số thực không nhỏ hơn $1$ và không lớn hơn $2$.*

**Lời giải.** Nhận thấy nếu đổi vị trí hai trong ba chữ $a, b, c$ cho nhau thì $P$ không thay đổi nên có thể giả thiết

$$2 \ge a \ge b \ge c \ge 1 \qquad (1).$$

Khi đó $0 \le a - b \le 1 \Rightarrow (a-b)^4 \le a - b$ (vì $(a-b)(1 - (a-b)^3) \ge 0$). Đẳng thức xảy ra khi $a = b$ hoặc $a = 2, b = 1$. Tương tự:

$$0 \le b - c \le 1 \Rightarrow (b-c)^4 \le b - c, \qquad 0 \le a - c \le 1 \Rightarrow (c-a)^4 = (a-c)^4 \le a - c.$$

Do đó

$$P = (a-b)^4 + (b-c)^4 + (c-a)^4 \le (a-b) + (b-c) + (a-c) = 2(a-c) \le 2 \qquad (2).$$

Ta có $P = 2$ khi $a = b = 2, c = 1$ hoặc $a = 2, b = c = 1$. Vậy giá trị lớn nhất của $P$ là $2$, đạt được khi trong ba số $a, b, c$ có hai số bằng $2$ và một số bằng $1$, hoặc có hai số bằng $1$ và một số bằng $2$.

*Nhận xét:* Điểm mấu chốt của lời giải là giả thiết thứ tự (1) để suy ra (2); một số bạn tìm được $P \le 2$ nhưng chưa chỉ ra đủ các trường hợp dấu bằng. *(Biểu dương các bạn ở Nam Định, Quảng Ngãi, Nghệ An, Phú Thọ.)* — *Nguyễn Anh Dũng*

## Bài T3/329

*Chứng minh rằng tổng số (gồm 1999 số hạng)*

$$S = 1^{100} - 2^{100} + 3^{100} - 4^{100} + \dots + n^{100} - (n+1)^{100} + \dots - 1998^{100} + 1999^{100}$$

*chia hết cho $201899$.*

**Lời giải.** Trước hết ta có $201899 = 1999 \times 101$ mà $(1999, 101) = 1$ nên ta cần chứng minh $S$ chia hết cho $1999$ và $101$.

- Ta có $S = (1^{100} - 1998^{100}) - (2^{100} - 1997^{100}) + (3^{100} - 1996^{100}) - \dots + (999^{100} - 1000^{100}) + 1999^{100}$. Để ý rằng $a^{100} - b^{100} = (a^2)^{50} - (b^2)^{50} = (a^2 - b^2)M \;\vdots\; (a+b)$ nên $S$ chia hết cho $1999$.
- Trong tổng $S$, có $19$ số hạng chia hết cho $101$ là $101, 202 = 101\times 2, \dots, 1919 = 101\times 19$. Trong các số hạng còn lại, có $990$ số dạng $a^{100}$ ($a$ lẻ, không chia hết cho $101$) và $990$ số dạng $-b^{100}$ ($b$ chẵn, không chia hết cho $101$). Vì $101$ là số nguyên tố nên $(a, 101) = (b, 101) = 1$. Theo định lí Fermat nhỏ: $a^{100} \equiv 1 \pmod{101}$, $b^{100} \equiv 1 \pmod{101}$, suy ra $a^{100} - b^{100} \;\vdots\; 101$. Ghép từng cặp ta có $S \;\vdots\; 101$.

Vậy $S \;\vdots\; 201899$.

*Nhận xét:* Một số bạn chứng minh $S \;\vdots\; 101$ bằng cách viết $S = A - B$ với $A = 1^{100} + 3^{100} + \dots + 1999^{100} \equiv 990 \pmod{101}$ và $B = 2^{100} + 4^{100} + \dots + 1998^{100} \equiv 990 \pmod{101}$. *(Biểu dương các bạn ở Vĩnh Phúc, Thanh Hóa, Nghệ An, Hà Tĩnh, Quảng Trị, Đà Nẵng, TP. Hồ Chí Minh, Đắk Lắk, Bình Định, Bạc Liêu.)* — *Nguyễn Xuân Bình*

## Bài T4/329

*Giải phương trình $x = (2004 + \sqrt{x})(1 - \sqrt{1 - \sqrt{x}})^2$.*

**Lời giải.** *(Của bạn Đào Đức Trung, 9A3, THCS Giấy Phong Châu, Phù Ninh, Phú Thọ)*

Điều kiện để PT có nghĩa: $0 \le x \le 1$ (1).

Đặt $y = \sqrt{1 - \sqrt{x}} \Rightarrow 0 \le y \le 1$. Khi đó $\sqrt{x} = 1 - y^2$, $x = (1 - y^2)^2$. Phương trình trở thành:

$$(1 - y^2)^2 = (2004 + 1 - y^2)(1 - y)^2 \Leftrightarrow (1 - y)^2(1 + y)^2 = (2005 - y^2)(1 - y)^2 \Leftrightarrow 2(1 - y)^2(y^2 + y - 1002) = 0.$$

Vì $0 \le y \le 1$ nên $y^2 + y - 1002 \le 1^2 + 1 - 1002 < 0$. Do đó PT tương đương với $1 - y = 0 \Leftrightarrow y = 1$, suy ra $\sqrt{x} = 0 \Rightarrow x = 0$ (thỏa mãn (1)). Thử lại thấy PT có nghiệm duy nhất $x = 0$.

*Nhận xét:* Bạn Nguyễn Tiến Thanh (Phú Thọ) nhận xét cách giải trên mở rộng được cho phương trình $ax = (b + c\sqrt{x})(d - \sqrt{d^2 - e\sqrt{x}})^2$. *(Biểu dương các bạn ở Vĩnh Phúc, Bắc Ninh, Thanh Hóa, Nghệ An, Hà Tĩnh, TP. Hồ Chí Minh, Bạc Liêu, Đồng Tháp.)* — *Trần Hữu Nam*

## Bài T5/329

*Chứng minh rằng*

$$\frac{a}{a + \sqrt{(a+b)(a+c)}} + \frac{b}{b + \sqrt{(b+c)(b+a)}} + \frac{c}{c + \sqrt{(c+a)(c+b)}} \le 1$$

*trong đó $a, b, c$ là các số thực dương.*

**Lời giải.** Áp dụng bất đẳng thức Bunyakovsky cho hai cặp số $(\sqrt{a}, \sqrt{b})$ và $(\sqrt{c}, \sqrt{a})$, ta có

$$\sqrt{(a+b)(a+c)} \ge \sqrt{(\sqrt{ac} + \sqrt{ab})^2} = \sqrt{ab} + \sqrt{ac}.$$

Do đó $a + \sqrt{(a+b)(a+c)} \ge a + \sqrt{ab} + \sqrt{ac}$ và

$$\frac{a}{a + \sqrt{(a+b)(a+c)}} \le \frac{a}{\sqrt{a}(\sqrt{a} + \sqrt{b} + \sqrt{c})} = \frac{\sqrt{a}}{\sqrt{a} + \sqrt{b} + \sqrt{c}}.$$

Tương tự:

$$\frac{b}{b + \sqrt{(b+c)(b+a)}} \le \frac{\sqrt{b}}{\sqrt{a} + \sqrt{b} + \sqrt{c}}, \qquad \frac{c}{c + \sqrt{(c+a)(c+b)}} \le \frac{\sqrt{c}}{\sqrt{a} + \sqrt{b} + \sqrt{c}}.$$

Cộng từng vế ba bất đẳng thức trên và rút gọn ta được điều phải chứng minh. Đẳng thức xảy ra khi và chỉ khi $a^2 = bc, b^2 = ac, c^2 = ab \Leftrightarrow a = b = c$.

*(Biểu dương các bạn ở Nam Định, Phú Thọ, Bạc Liêu, Thanh Hóa, Nghệ An, Quảng Trị, Bắc Ninh, Vĩnh Phúc, Bình Định, Hưng Yên.)* — *Phan Doãn Thoại*

## Bài T6/329

*Cho tứ giác $MNPQ$ nội tiếp đường tròn và $MP$ cắt $NQ$ tại $E$. Lấy điểm $K$ nằm trong đoạn $ME$. Tiếp tuyến tại $E$ với đường tròn ngoại tiếp tam giác $NEK$ cắt các đường thẳng $QM$ và $QP$ lần lượt tại $F$ và $G$. Chứng minh rằng $\frac{EG}{EF} = \frac{KP}{KM}$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/333/figures/giai-t6-329.svg' | relative_url }}" alt="Hình vẽ giải bài T6/329">
  <figcaption>Hình vẽ bài T6/329</figcaption>
</figure>

**Lời giải.** Ta có

$$\widehat{GEQ} = \widehat{NEF} = \widehat{MEF} + \widehat{MEN} = \widehat{KNE} + \widehat{MEN} = \widehat{NKM}$$

và $\widehat{EQG} = \widehat{NMK}$ nên $\triangle NKM \sim \triangle GEQ$. Suy ra

$$\frac{KM}{EQ} = \frac{NK}{GE} \qquad (1).$$

Mặt khác $\widehat{FEQ} = \widehat{NEG} = \widehat{NKE}$ (do $\widehat{KNE} = \widehat{KEF}$) và $\widehat{NPK} = \widehat{FQE}$, suy ra $\triangle NPK \sim \triangle FQE$. Nên

$$\frac{KP}{EQ} = \frac{NK}{FE} \qquad (2).$$

Chia theo vế (2) cho (1) ta được $\frac{EG}{EF} = \frac{KP}{KM}$.

*Nhận xét:* Để tồn tại $\triangle NEK$ và đoạn $KM$ thì $K \ne M, K \ne E$. *(Biểu dương các bạn ở Hải Phòng, Bắc Giang, Hải Dương, Phú Thọ, Vĩnh Phúc, Nam Định, Bắc Ninh, Thanh Hóa, Nghệ An, Hà Tĩnh, Quảng Trị, Quảng Nam, Đắk Lắk.)* — *Vũ Kim Thủy*

## Bài T7/329

*Xét các tam giác $ABC$ với $BC = a, CA = b, AB = c$ có chu vi $a + b + c = k$ (không đổi). Tìm giá trị lớn nhất của biểu thức*

$$T = \frac{ab}{a+b+2c} + \frac{bc}{2a+b+c} + \frac{ac}{a+2b+c}.$$

**Lời giải.** *(Của bạn Phạm Phi Điệp, 6A, THCS Yên Thọ, Ý Yên, Nam Định)*

Nhận xét quen thuộc: $\frac{1}{x+y} \le \frac{1}{4}\left(\frac{1}{x} + \frac{1}{y}\right)$ với mọi $x, y > 0$ (đẳng thức khi $x = y$). Áp dụng ta có:

$$\frac{ab}{a+b+2c} = \frac{ab}{(a+c)+(b+c)} \le \frac{1}{4}\left(\frac{ab}{a+c} + \frac{ab}{b+c}\right),$$

và hai bất đẳng thức tương tự cho $\frac{bc}{b+c+2a}$ và $\frac{ca}{c+a+2b}$. Cộng vế theo vế:

$$T \le \frac{1}{4}\left(\frac{bc+ca}{a+b} + \frac{ca+ab}{b+c} + \frac{ab+bc}{c+a}\right) = \frac{1}{4}(c + a + b) = \frac{k}{4}.$$

Đẳng thức xảy ra $\Leftrightarrow a = b = c \Leftrightarrow \triangle ABC$ đều. Vậy giá trị lớn nhất của $T$ là $\frac{k}{4}$.

*(Biểu dương các bạn ở Phú Yên, Vĩnh Phúc, Hà Nam, Hải Dương, Thanh Hóa, Nam Định, Hà Tây, Nghệ An.)* — *Nguyễn Minh Hà*

## Bài T8/329

*Cho $a, b$ là hai số thực khác $0$. Xét dãy số $(u_n)$ ($n = 0, 1, 2, \dots$) xác định bởi $u_0 = 0, u_1 = 1$, $u_{n+2} = a u_{n+1} - b u_n$ với mọi $n \ge 0$. Chứng minh rằng nếu có bốn số hạng liên tiếp của dãy là số nguyên thì mọi số hạng của dãy đều là số nguyên.*

**Lời giải.** *(Của bạn Lăng Đức Tâm, 11A1, chuyên Vĩnh Phúc)*

Bằng quy nạp dễ chứng minh rằng $u_{n+1}^2 - u_n u_{n+2} = b^n$.

Giả sử 4 số hạng liên tiếp $u_m, u_{m+1}, u_{m+2}, u_{m+3} \in \mathbb{Z}$. Khi đó $b^m \in \mathbb{Z}$, $b^{m+1} \in \mathbb{Z} \Rightarrow b \in \mathbb{Q}$. Lại có $b^m \in \mathbb{Z}$ nên suy ra $b \in \mathbb{Z}$.

Ta chứng minh $a \in \mathbb{Z}$. Thật vậy từ hệ $u_{m+2} = a u_{m+1} - b u_m$ và $u_{m+3} = a u_{m+2} - b u_{m+1}$ suy ra $a \in \mathbb{Q}$ (vì nếu $a$ vô tỉ thì $u_{m+1} = u_{m+2} = 0 \Rightarrow b = 0$, trái giả thiết).

Xét dãy đa thức hệ số nguyên $Q_n(x)$ xác định bởi $Q_0(x) = 0, Q_1(x) = 1$, $Q_{n+2}(x) = x Q_{n+1}(x) - b Q_n(x)$. Bằng quy nạp, với $n \ge 1$, $Q_n(x)$ là đa thức hệ số nguyên bậc $n-1$, hệ số cao nhất bằng $1$ và $Q_n(a) = u_n$. Đặc biệt $Q_{m+1}(a) = u_{m+1}$, nên $a$ là nghiệm hữu tỉ của đa thức hệ số nguyên monic $Q_{m+1}(x) - u_{m+1}$. Vậy $a \in \mathbb{Z}$. Vì $a, b \in \mathbb{Z}$ nên $u_n \in \mathbb{Z}$ với mọi $n$.

*Nhận xét:* Sau khi chứng minh $a \in \mathbb{Q}$, bạn Nguyễn Trọng Hòa (Thanh Hóa) đặt $a = \frac{p}{q}$ với $(p, q) = 1$, $v_n = q^{n-1}u_n$ để thấy $v_n \equiv p^{n-1} \pmod q$, suy ra $p^{m+1} \;\vdots\; q \Rightarrow q = 1$. *(Biểu dương các bạn ở Thanh Hóa, Đồng Nai, Vĩnh Phúc, Hải Dương.)* — *Đặng Hùng Thắng*

## Bài T9/329

*Tìm tất cả các giá trị của tham số $p$ sao cho các nghiệm $x_1, x_2, x_3$ của phương trình $x^3 - 3x^2 - px - 1 = 0$ thỏa mãn*

$$\frac{1}{2005} < \frac{1}{(x_1 - 1)^3} + \frac{1}{(x_2 - 1)^3} + \frac{1}{(x_3 - 1)^3} < \frac{1}{2004}.$$

**Lời giải — Cách 1.** *(Của bạn Hoàng Vũ Hạnh và các bạn 10T, THPT chuyên Lam Sơn, Thanh Hóa)*

Theo định lí Vi-ét: $x_1 + x_2 + x_3 = 3$ (1), $x_1 x_2 + x_2 x_3 + x_3 x_1 = -p$ (2), $x_1 x_2 x_3 = 1$ (3). Từ (3) suy ra $x_1, x_2, x_3$ hoặc cùng dương hoặc có 1 số dương và 2 số âm.

- Nếu cả ba số đều dương thì theo AM–GM: $3 = x_1 + x_2 + x_3 \ge 3\sqrt[3]{x_1 x_2 x_3} = 3$, nên $x_1 = x_2 = x_3 = 1$, biểu thức vô nghĩa.
- Nếu có 1 số dương và 2 số âm (chẳng hạn $x_2 < 0, x_3 < 0$) thì

$$\frac{1}{(x_1 - 1)^3} = \frac{1}{(1 - x_2 + 1 - x_3)^3} < \frac{1}{(1-x_2)^3 + (1-x_3)^3} < \frac{1}{(1-x_2)^3} + \frac{1}{(1-x_3)^3}.$$

Suy ra $\frac{1}{(x_1-1)^3} + \frac{1}{(x_2-1)^3} + \frac{1}{(x_3-1)^3} < 0 < \frac{1}{2005}$. Vậy không tồn tại số thực $p$ thỏa mãn yêu cầu bài ra.

**Cách 2.** *(Của đa số các bạn)* Từ phương trình đã cho suy ra $(x - 1)^3 = (p + 3)x$. Khi đó bất đẳng thức trở thành

$$\frac{1}{2005} < \frac{1}{p+3}\left(\frac{1}{x_1} + \frac{1}{x_2} + \frac{1}{x_3}\right) < \frac{1}{2004} \Leftrightarrow \frac{1}{2005} < \frac{-p}{p+3} < \frac{1}{2004} \Leftrightarrow -\frac{3}{2005} < p < -\frac{3}{2006} \qquad (4).$$

Đặt $x = 1 + 2\sqrt{\frac{p+3}{3}}\,y$, ta thu được $4y^3 - 3y = \frac{3\sqrt{3}}{2\sqrt{p+3}} > 1$, suy ra phương trình chỉ có một nghiệm thực, trái giả thiết.

*Nhận xét:* Nếu xét trên trường số phức thì kết quả (4) thỏa mãn yêu cầu bài ra. Một số bạn dùng đạo hàm khảo sát $f(x) = x^2 - 3x - \frac{1}{x}$ suy ra PT có 3 nghiệm thực khi $p \ge f\left(-\frac{1}{2}\right) = \frac{15}{4}$, không thỏa mãn (4). *(Biểu dương các bạn ở Hà Nội, Bắc Ninh, Hải Dương, Hải Phòng, Hưng Yên, Nam Định, Lạng Sơn, Quảng Bình, Phú Yên, Thái Bình, Thanh Hóa, Ninh Bình, Bắc Giang, Quảng Trị, Quảng Ngãi, Quảng Ninh, Phú Thọ.)* — *Nguyễn Văn Mậu*

## Bài T10/329

*Cho các số dương $a_i, b_i$ ($i = 1, 2, \dots, n$). Chứng minh rằng*

$$\frac{a_1^r}{b_1^s} + \frac{a_2^r}{b_2^s} + \dots + \frac{a_n^r}{b_n^s} \ge \frac{(a_1 + a_2 + \dots + a_n)^r}{n^{r-s-1}(b_1 + b_2 + \dots + b_n)^s}$$

*trong đó $r, s$ là các số hữu tỉ dương và $r \ge s + 1$.*

**Lời giải.** Đặt $A_i = \frac{n a_i}{a_1 + \dots + a_n}$, $B_i = \frac{n b_i}{b_1 + \dots + b_n}$ ($i = 1, \dots, n$). BĐT cần chứng minh tương đương với

$$\frac{A_1^r}{B_1^s} + \frac{A_2^r}{B_2^s} + \dots + \frac{A_n^r}{B_n^s} \ge n \qquad (1).$$

Do $r, s \in \mathbb{Q}^+$ và $r \ge s + 1$ nên viết được $r = \frac{p}{q}, s = \frac{k}{q}$ với $p, q, k \in \mathbb{N}^*$, $p \ge k + q$.

Áp dụng BĐT Cô-si cho $q$ số $\frac{A_i^{p/q}}{B_i^{k/q}}$, $k$ số $B_i$ và $p - k - q$ số $1$, ta có:

$$q\cdot\frac{A_i^{p/q}}{B_i^{k/q}} + k B_i + (p - k - q) \ge p A_i \qquad (i = 1, 2, \dots, n).$$

Cộng theo từng vế:

$$q\sum_{i=1}^{n}\frac{A_i^{p/q}}{B_i^{k/q}} + k\sum_{i=1}^{n} B_i + n(p - k - q) \ge p\sum_{i=1}^{n} A_i \qquad (2).$$

Chú ý $\sum_{i=1}^{n} A_i = \sum_{i=1}^{n} B_i = n$, từ (2) suy ra BĐT (1). Đẳng thức xảy ra khi và chỉ khi $\frac{a_1}{b_1} = \frac{a_2}{b_2} = \dots = \frac{a_n}{b_n}$ nếu $r = s + 1$; và $a_1 = \dots = a_n, b_1 = \dots = b_n$ nếu $r > s + 1$.

*Nhận xét:* Đây là bài toán mở rộng của bài T9/308 (THTT số 312 tháng 6/2003). *(Biểu dương các bạn học sinh THCS ở Bắc Ninh, Phú Thọ, Vĩnh Phúc, Thanh Hóa, Quảng Trị.)* — *Nguyễn Minh Đức*

## Bài T11/329

*Giả sử tứ giác $ABCD$ nội tiếp đường tròn tâm $O$ bán kính $R$ và các tia đối của các tia $BA, DA, CB, CD$ cùng tiếp xúc với một đường tròn tâm $I$ bán kính $r$. Đặt $d = OI$. Chứng minh rằng*

$$\frac{1}{(d+R)^2} + \frac{1}{(d-R)^2} = \frac{1}{r^2} \qquad (*).$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/333/figures/giai-t11-329.svg' | relative_url }}" alt="Hình vẽ giải bài T11/329">
  <figcaption>Hình vẽ bài T11/329</figcaption>
</figure>

**Lời giải.** *(Dựa theo Tô Hồng Sơn, lớp 10A1, THPT Phan Bội Châu, TP. Vinh, Nghệ An)*

Gọi $E$ và $F$ là giao điểm thứ hai của đường tròn $(O, R)$ theo thứ tự với các đường thẳng $IA$ và $IC$. Dễ thấy $E$ và $F$ là trung điểm của hai cung bù nhau của $(O, R)$ cùng căng dây cung $BD$, và do đó $EF$ là đường kính của $(O, R)$ vuông góc với dây $BD$, suy ra $OE = OF = R$. Bởi vậy:

$$IE^2 + IF^2 = 2OI^2 + \frac{1}{2}EF^2 \quad \text{hay} \quad 2(d^2 + R^2) = IE^2 + IF^2 \qquad (1).$$

Mặt khác, phương tích $\mathscr{P}_{I/(O)} = \overline{IA}\cdot\overline{IE} = \overline{IC}\cdot\overline{IF}$, do đó

$$\left[\mathscr{P}_{I/(O)}\right]^2 = IA^2 \cdot IE^2 = IC^2 \cdot IF^2 = (d^2 - R^2)^2 = (d+R)^2(d-R)^2 \qquad (2).$$

Từ (1) và (2) ta được:

$$\frac{1}{(d+R)^2} + \frac{1}{(d-R)^2} = \frac{2d^2 + 2R^2}{(d^2 - R^2)^2} = \frac{IE^2}{IA^2 \cdot IE^2} + \frac{IF^2}{IC^2 \cdot IF^2} = \frac{1}{IA^2} + \frac{1}{IC^2} \qquad (3).$$

Gọi $M, N$ theo thứ tự là tiếp điểm của đường tròn $(I, r)$ với các đường thẳng $AB, CD$ ($M$ trên tia đối của tia $BA$ và $N$ trên tia đối của tia $CD$), và đặt $\widehat{BAD} = 2\alpha$, $\widehat{BCD} = 2\gamma$. Thế thì $\widehat{IAM} = \alpha$, $\widehat{ICN} = \gamma$, $\alpha + \gamma = 90^\circ$ và do đó

$$r = IM = IA\sin\alpha = IN = IC\sin\gamma = IC\cos\alpha.$$

Suy ra $\frac{IM^2}{IA^2} + \frac{IN^2}{IC^2} = 1$ (4). Từ (3) và (4) suy ra hệ thức $(*)$.

*Nhận xét:* Đường tròn $(I, r)$ gọi là đường tròn bàng tiếp các góc đối diện $\widehat{BAD}$ và $\widehat{BCD}$ của tứ giác nội tiếp $ABCD$; hệ thức $(*)$ cũng đúng khi tứ giác lồi $ABCD$ vừa nội tiếp $(O, R)$ vừa ngoại tiếp $(I, r)$. *(Biểu dương các bạn ở Hà Nội, Vĩnh Phúc, Hải Dương, Hưng Yên, Thanh Hóa, Nghệ An, Thừa Thiên – Huế, Đồng Nai, TP. Hồ Chí Minh.)* — *Nguyễn Đăng Phất*

## Bài T12/329

*Cho tứ diện $ABCD$ có $AB = CD, AC = BD, BC = AD$. Gọi $\varphi_1, \varphi_2, \varphi_3$ lần lượt là số đo nhị diện có cạnh là $BC, CA, AB$ của tứ diện đó. Chứng minh rằng*

$$\cos\frac{\varphi_1}{2}\cdot\cos\frac{\varphi_2}{2}\cdot\cos\frac{\varphi_3}{2} = \frac{\sqrt{\cos A \cdot \cos B \cdot \cos C}}{\sin A \cdot \sin B \cdot \sin C}$$

*trong đó $A, B, C$ là các góc của $\triangle ABC$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/333/figures/giai-t12-329.svg' | relative_url }}" alt="Hình vẽ giải bài T12/329">
  <figcaption>Hình vẽ bài T12/329</figcaption>
</figure>

**Lời giải.** *Bổ đề:* Cho tứ diện $ABCD$. Mặt phẳng phân giác của nhị diện cạnh $AB$ có số đo $\varphi$ cắt $CD$ tại $E$, khi đó

$$S_{ABE} = \frac{2 S_{ABC} \cdot S_{ABD} \cdot \cos\frac{\varphi}{2}}{S_{ABC} + S_{ABD}}.$$

Trở lại bài toán, đặt $AB = CD = a$, $AC = BD = b$, $BC = AD = c$; $S_0$ là diện tích một mặt của tứ diện gần đều $ABCD$. Giả sử các mặt phẳng phân giác của nhị diện cạnh $AB, BC, AC$ cắt các cạnh đối diện lần lượt tại $E, F, G$. Vì các mặt có diện tích bằng nhau nên $E, F, G$ lần lượt là trung điểm của $CD, AD, BD$. Sử dụng bổ đề trên:

$$S_{BCF} = S_0 \cos\frac{\varphi_1}{2}, \qquad S_{ACG} = S_0 \cos\frac{\varphi_2}{2}, \qquad S_{ABE} = S_0 \cos\frac{\varphi_3}{2}.$$

Ta có

$$T = \cos\frac{\varphi_1}{2}\cdot\cos\frac{\varphi_2}{2}\cdot\cos\frac{\varphi_3}{2} = \frac{S_{ABE} \cdot S_{ACG} \cdot S_{BCF}}{S_0^3} \qquad (1).$$

Gọi $I$ là trung điểm $AB$ thì $EI \perp AB$, vậy $S_{ABE} = \frac{1}{2}IE \cdot AB$. Dùng định lí Py-ta-go và công thức đường trung tuyến tính được $IE = \sqrt{\frac{b^2+c^2-a^2}{2}}$, do đó $S_{ABE} = \frac{a}{2}\sqrt{\frac{b^2+c^2-a^2}{2}}$. Tương tự $S_{ACG} = \frac{b}{2}\sqrt{\frac{a^2+c^2-b^2}{2}}$, $S_{BCF} = \frac{c}{2}\sqrt{\frac{a^2+b^2-c^2}{2}}$. Từ (1) có:

$$T = \frac{abc\sqrt{\frac{1}{8}(b^2+c^2-a^2)(a^2+c^2-b^2)(a^2+b^2-c^2)}}{8S_0^3} = \frac{a^2 b^2 c^2 \sqrt{\cos A \cos B \cos C}}{8S_0^3}$$

(áp dụng định lí hàm số côsin cho $\triangle ABC$). Thay $S_0 = \frac{abc}{4R_0}$ với $R_0$ là bán kính đường tròn ngoại tiếp $\triangle ABC$:

$$T = \frac{8R_0^3 \sqrt{\cos A \cos B \cos C}}{abc} = \frac{\sqrt{\cos A \cos B \cos C}}{\sin A \sin B \sin C}.$$

*Nhận xét:* Ngoài cách trên, một số bạn dùng kết quả bài T10/292 (THTT 2/2002) hoặc định lí hàm số côsin thứ nhất cho góc tam diện $\cos\alpha = \cos\beta\cos\gamma + \sin\beta\sin\gamma\cos A$. *(Biểu dương các bạn ở Hà Nội, Phú Thọ, Bắc Ninh, Vĩnh Phúc, Hải Phòng, Hải Dương, Thanh Hóa, Nghệ An, Hà Tĩnh, Quảng Bình, Đà Nẵng, Quảng Ngãi, Đắk Lắk, Lâm Đồng, Đồng Nai, Bà Rịa – Vũng Tàu, TP. Hồ Chí Minh, Cần Thơ.)* — *Hồ Quang Vinh*

## Bài L1/329 (Vật lí)

*Cho mạch điện như hình vẽ: nguồn điện có $E = 18\text{ V}$, $r = 6\,\Omega$; các điện trở $R_1 = 2\,\Omega$, $R_2 = 1\,\Omega$. Bỏ qua điện trở dây nối và khóa $K$. Biết rằng khi $K$ mở và $K$ đóng thì công suất tiêu thụ ở mạch ngoài đều bằng $P = 12\text{ W}$. Tìm các điện trở $R_3$ và $R_4$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/333/figures/giai-l1-329.svg' | relative_url }}" alt="Sơ đồ mạch điện bài L1/329">
  <figcaption>Sơ đồ mạch điện bài L1/329</figcaption>
</figure>

**Lời giải.** Gọi $R_n$ là điện trở tương đương của mạch ngoài, ta có

$$P_n = I^2 R_n = \left(\frac{E}{R_n + r}\right)^2 R_n.$$

Thay số: $12 = \left(\frac{18}{R_n + 6}\right)^2 R_n \Rightarrow R_n^2 - 15R_n + 36 = 0$ (1), suy ra $R_n = 3\,(\Omega)$ hoặc $R_n = 12\,(\Omega)$.

Khi $K$ mở thì $R_n = R_{1n} = R_1 + R_3$ (2). Khi $K$ đóng thì

$$R_n = R_{2n} = \frac{R_{1n}(R_2 + R_4)}{R_{1n} + R_2 + R_4} \qquad (3).$$

Từ (2) và (3) thấy $R_{2n} < R_{1n}$, nên chỉ có thể $R_{1n} = 12\,(\Omega)$ và $R_{2n} = 3\,(\Omega)$. Từ đó tìm được $R_3 = 10\,(\Omega)$ và $R_4 = 3\,(\Omega)$.

*(Biểu dương các bạn ở Bắc Ninh, Bắc Giang, Vĩnh Phúc, Phú Thọ, Hưng Yên, Nghệ An, Hải Phòng, Hải Dương, Bình Định, Hà Nội, Yên Bái, Đắk Lắk, Đồng Tháp, Tiền Giang, Quảng Ngãi, Thanh Hóa, Ninh Bình.)* — *Mai Anh*

## Bài L2/329 (Vật lí)

*Một khối khí có $M = 29\text{ g/mol}$ đựng trong một bình hình hộp chữ nhật với áp suất $p = 1\text{ atm}$ và thể tích $V = 5\text{ lít}$. Đáy dưới $A$ của bình có nhiệt độ $T_0 = 300\text{ K}$, đáy trên $B$ có nhiệt độ $T_B = 350\text{ K}$ và nhiệt độ của khí được duy trì tăng đều đặn từ đáy $A$ tới đáy $B$. Hãy tính khối lượng $m$ của khối khí; cho biết $R = 0{,}082\text{ lít}\cdot\text{atm/K}$.*

**Lời giải.** Xét một lớp mỏng khối khí song song với đáy bình có thể tích $dV$, khối lượng $dm$. Từ phương trình trạng thái $pV = \frac{m}{M}RT$ ta có

$$p\,dV = \frac{RT}{M}\,dm \qquad (1).$$

Nhiệt độ $T$ tại điểm cách đáy $A$ một khoảng $y$ là $T = \frac{T_B - T_0}{l}\,y + T_0$ (2), trong đó $l$ là chiều cao bình. Mặt khác $dV = \frac{V}{l}\,dy$ (3). Thay (2) và (3) vào (1), rút ra:

$$dm = \frac{MpV}{R(T_B - T_0)} \cdot \frac{dy}{y + \dfrac{l T_0}{T_B - T_0}}.$$

Lấy tích phân từ $0$ đến $l$:

$$m = \int_0^m dm = \frac{MpV}{R(T_B - T_0)}\int_0^l \frac{dy}{y + \dfrac{l T_0}{T_B - T_0}} = \frac{MpV}{R(T_B - T_0)}\ln\frac{T_B}{T_0} \approx 5{,}45\text{ g}.$$

*(Biểu dương các bạn ở Bắc Ninh, Vĩnh Phúc, Quảng Ngãi, Hải Dương, Hà Tĩnh, Bắc Giang, Nghệ An, Hưng Yên, Hà Nội, Thanh Hóa, Thái Nguyên, Tiền Giang, Vĩnh Long, Bình Định, Phú Thọ, Gia Lai.)* — *Mai Anh*
