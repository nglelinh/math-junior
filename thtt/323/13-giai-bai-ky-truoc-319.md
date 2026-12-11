---
layout: thtt_article
title: "Giải bài kì trước (Các bài của số 319)"
slug: "13-giai-bai-ky-truoc-319"
section: "Giải bài kì trước"
author: "Nhiều tác giả"
issue: 323
month: "05"
year: 2004
magazine_pages: "16–24"
pages: "16–24"
lang: vi
permalink: /thtt/323/13-giai-bai-ky-truoc-319/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/323/photos/banner-giai-bai-ky-truoc.webp' | relative_url }}" alt="Chuyên mục Giải bài kì trước">
</figure>

### Bài T1/319. *(Lớp 6)*
*Tìm nghiệm nguyên dương của phương trình sau:*
$$3^x + 1 = (y + 1)^2.$$

**Lời giải.** Biến đổi phương trình, ta được:
$$3^x = (y + 1)^2 - 1 \iff 3^x = y(y + 2) \qquad (1)$$
Vì $3^x$ là một số lẻ nên $y$ và $y + 2$ là hai số lẻ liên tiếp, do đó $(y, y + 2) = 1$ $(2)$.

Từ $(1)$ suy ra $y$ và $y + 2$ cùng là lũy thừa của $3$, nghĩa là:
$$\begin{cases} y = 3^m & (3) \\ y + 2 = 3^n & (4) \end{cases}$$
với $m, n$ là các số tự nhiên và $m + n = x$.

Thay $(3)$ vào $(4)$, ta được $3^m + 2 = 3^n \Rightarrow m < n$.
- Nếu $m = 0$ thì từ $(3)$ có $y = 1$. Thay vào $(4)$ được $n = 1$. Do đó $x = m + n = 1$.
- Nếu $m \ge 1$ thì $n > 1$. Từ $(3), (4)$ suy ra $y$ và $y + 2$ cùng chia hết cho $3$, trái với $(2)$.

Vậy hệ có nghiệm nguyên dương duy nhất $(x, y) = (1, 1)$.

*Nhận xét.* Đây là một bài toán đơn giản nên hầu hết các bạn có lời giải đúng (biểu dương các bạn có lời giải tốt đến từ Thừa Thiên – Huế, Nam Định, Vĩnh Phúc, Bình Định, Thái Bình, Hà Tĩnh, Nghệ An).
*NGUYỄN ANH DŨNG*

---

### Bài T2/319. *(Lớp 7)*
*Tam giác $ABC$ có $BC = 2AB$. Gọi $M$ là trung điểm của $BC$ và $D$ là trung điểm của $BM$. Chứng minh rằng $AC = 2AD$.*

**Lời giải.** *(Của bạn Vũ Diệu Linh, 7B, THCS Phong Châu, TX. Phú Thọ)*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/323/figures/t2-319-tam-giac-abc.svg' | relative_url }}" alt="Hình vẽ Bài T2/319 — Tam giác ABC với M là trung điểm BC, D là trung điểm BM">
</figure>

Trên tia $AD$ lấy điểm $E$ sao cho $DE = AD$. Ta có $\widehat{D_1} = \widehat{D_2}$ (đối đỉnh), $AD = DE$, $DB = DM$ (gt) $\Rightarrow \triangle ADB = \triangle EDM$ (c.g.c) $\Rightarrow AB = ME$ và $\widehat{B} = \widehat{M_2}$ $(1)$.

Vì $AB = MC = \dfrac{1}{2}BC$ nên $ME = MC$ $(2)$.

Lại có $\widehat{M_3} = \widehat{B} + \widehat{BAM}$ (mà $\widehat{B} = \widehat{M_2}$, $\widehat{BAM} = \widehat{M_1}$ do $\triangle BAM$ cân tại $B$) suy ra $\widehat{M_3} = \widehat{M_2} + \widehat{M_1} = \widehat{AME}$ $(3)$.

Hai tam giác $AME$ và $AMC$ có cạnh $AM$ chung, $\widehat{AME} = \widehat{AMC}$ (theo $(3)$), $ME = MC$ (theo $(2)$) do đó $\triangle AME = \triangle AMC$ (c.g.c), suy ra $AC = AE$ hay $AC = 2AD$.

*Nhận xét.* Đây là bài toán dễ, rất đông bạn tham gia giải và có lời giải đúng, giải bằng nhiều cách. Tuy nhiên, hầu hết các bạn sử dụng kiến thức về đường trung bình của tam giác (không có trong chương trình lớp 7 hiện hành). Biểu dương các bạn ở Hà Nội, Hải Phòng, Hà Tây, Hải Dương, Thái Bình, Thanh Hóa, Nghệ An, Quảng Ngãi, Thừa Thiên – Huế có lời giải tốt chỉ dùng kiến thức lớp 7.
*NGUYỄN XUÂN BÌNH*

---

### Bài T3/319.
*Tìm ước số nguyên tố $p$ của số $2^{37} - 1 = 137\,438\,953\,471$, biết rằng $p < 300$.*

**Lời giải.** Ta sẽ chứng minh *Bổ đề* sau:

> *Nếu $2^m - 1$ và $2^n - 1$ đều chia hết cho số nguyên tố $p$, mà $n$ là số nguyên dương nhỏ nhất, thì $m$ chia hết cho $n$.*

Thật vậy, giả sử $m = nt + r$ với số nguyên dương $t$, $0 \le r < n$ thì có
$$2^m - 1 = 2^{nt + r} - 1 = 2^r(2^{nt} - 1) + 2^r - 1.$$
Vì $2^{nt} - 1$ chia hết cho $2^n - 1$, mà $2^n - 1$ chia hết cho $p$ nên $2^{nt} - 1$ chia hết cho $p$, suy ra $2^r - 1$ chia hết cho $p$. Theo giả thiết và do $0 \le r < n$ nên $r = 0$, suy ra $m = nt$ (đpcm).

- Áp dụng bổ đề lấy $m = 37$ thì $37 = nt$, mà $37$ là số nguyên tố nên có $n = 37$.
- Áp dụng định lí Phec-ma nhỏ có $2^{p - 1} - 1$ chia hết cho $p$. Theo bổ đề lấy $m = p - 1$ và $n = 37$ thì có $p - 1 = 37t$.

Vì $p$ là số lẻ nên có $p = 74t + 1$ với số nguyên dương $t$. Do $p < 300$ nên số nguyên tố $p$ chỉ có thể là $149$ hoặc $223$. Thử thấy số $149$ không là ước của $2^{37} - 1$.

Vậy chỉ có một ước số nguyên tố $p < 300$ của $2^{37} - 1$ là $p = 223$.

*Nhận xét.* Một số bạn phân tích số $2^{37} - 1$ thành tích của $223$ với một thừa số nữa, như thế chưa chứng minh được $223$ là ước số nguyên tố duy nhất phải tìm. Một vài bạn không thử lại nên chưa loại trừ số $149$. Biểu dương các bạn ở Phú Thọ, Vĩnh Phúc, Bắc Giang, Hưng Yên, Thanh Hóa có lời giải tốt.
*VIỆT HẢI*

---

### Bài T4/319.
*Giải phương trình sau với $n$ là số nguyên dương đã cho:*
$$(16x^{4n} + 1)(y^{4n} + 1)(z^{4n} + 1) = 32x^{2n}y^{2n}z^{2n}.$$

**Lời giải.** Áp dụng bất đẳng thức Cô-si cho hai số không âm, ta có:
$$\begin{aligned} 16x^{4n} + 1 &\ge 2\sqrt{16x^{4n} \cdot 1} = 8x^{2n} \ge 0 \\ y^{4n} + 1 &\ge 2\sqrt{y^{4n} \cdot 1} = 2y^{2n} \ge 0 \\ z^{4n} + 1 &\ge 2\sqrt{z^{4n} \cdot 1} = 2z^{2n} \ge 0. \end{aligned}$$
Nhân theo từng vế các bất đẳng thức cùng chiều trên, ta được:
$$(16x^{4n} + 1)(y^{4n} + 1)(z^{4n} + 1) \ge 32x^{2n}y^{2n}z^{2n} \qquad (2)$$
Đẳng thức xảy ra trong $(2)$
$$\iff \begin{cases} 16x^{4n} = 1 \\ y^{4n} = 1 \\ z^{4n} = 1 \end{cases} \iff \begin{cases} x = \pm \dfrac{1}{\sqrt[n]{2}} \\ y = \pm 1 \\ z = \pm 1. \end{cases}$$
Vậy phương trình $(1)$ có $8$ nghiệm $(x, y, z)$ là:
$$\left(\frac{1}{\sqrt[n]{2}}, 1, 1\right),\ \left(\frac{1}{\sqrt[n]{2}}, 1, -1\right),\ \left(\frac{1}{\sqrt[n]{2}}, -1, 1\right),\ \left(\frac{1}{\sqrt[n]{2}}, -1, -1\right),$$
$$\left(\frac{-1}{\sqrt[n]{2}}, 1, 1\right),\ \left(\frac{-1}{\sqrt[n]{2}}, -1, 1\right),\ \left(\frac{-1}{\sqrt[n]{2}}, 1, -1\right),\ \left(\frac{-1}{\sqrt[n]{2}}, -1, -1\right).$$

*Nhận xét.*
1) Đây là bài toán dễ, thuộc dạng bài giải phương trình bằng cách đánh giá bất đẳng thức. Có $230$ bạn tham gia giải bài này, tuy nhiên có tới $70$ bạn không ra đúng kết quả (mà phần lớn là thiếu nghiệm) do khi tìm căn bậc chẵn của một số dương chỉ lấy một giá trị dương.
2) Một số bạn đã có nhận xét đúng: bài toán đã cho là một mở rộng của bài toán T4/311, và có thể mở rộng thành phương trình
$$(a_1^2 x_1^{2kn} + b_1^2)(a_2^2 x_2^{2kn} + b_2^2)\ldots(a_n^2 x_n^{2kn} + b_n^2) = 2^n(a_1 a_2 \ldots a_n)(b_1 b_2 \ldots b_n) x_1^{kn} x_2^{kn} \ldots x_n^{kn}$$
trong đó $k, n$ là các số nguyên dương, $a_i$ và $b_i$ là các số dương ($i = 1, 2, \ldots, n$).
3) Biểu dương các bạn ở Hà Tây, Phú Thọ, Bắc Ninh, Nam Định, Thanh Hóa, Nghệ An, Bạc Liêu có lời giải tốt.
*TRẦN HỮU NAM*

---

### Bài T5/319.
*Giả sử $a, b, c$ là các số thực thỏa mãn $abc > 0$ và $|ab + bc + ca| = 2\sqrt{2004abc}$. Chứng minh rằng*
$$(a + b - 2004)(b + c - 2004)(c + a - 2004) \le 0.$$

**Lời giải.** Bình phương hai vế của đẳng thức ở giả thiết ta có:
$$2004 = \frac{(ab + bc + ca)^2}{4abc}.$$
Suy ra:
$$a + b - 2004 = a + b - \frac{(ab + bc + ca)^2}{4abc} = -\frac{(ab - bc - ca)^2}{4abc} \le 0.$$
Tương tự:
$$b + c - 2004 = -\frac{(bc - ca - ab)^2}{4abc} \le 0, \qquad c + a - 2004 = -\frac{(ca - ab - bc)^2}{4abc} \le 0.$$
Tích ba số âm (không dương) là một số âm (không dương), do đó ta có bất đẳng thức cần chứng minh.

*Nhận xét.*
1) Trong lời giải trên số $2004$ không có vai trò gì đặc biệt, do đó có thể thay bằng số thực $m > 0$ và ta thu được bài toán tổng quát hơn.
2) Để có đẳng thức, các số $a, b, c$ phải là bộ ba số dạng $t$, $2004 - t$, $\dfrac{t(2004 - t)}{2004}$, với $t$ là một số thực tùy ý.
3) Rất nhiều bạn có lời giải đúng (biểu dương các bạn lớp 7, lớp 8 ở Phú Thọ, Hà Nội, Đắk Lắk, Khánh Hòa, Thanh Hóa, Hà Tĩnh).
*PHAN DOÃN THOẠI*

---

### Bài T6/319.
*Cho tam giác $ABC$ có góc không nhọn với $AB = c$, $BC = a$, $CA = b$. Tìm giá trị nhỏ nhất của biểu thức*
$$\frac{(a + b)(b + c)(c + a)}{abc}.$$

**Lời giải.** *(Của đa số các bạn)*

Không mất tính tổng quát ta có thể giả sử $C \ge 90^\circ$, khi đó $c^2 \ge a^2 + b^2 \ge 2ab \Rightarrow c \ge \sqrt{2ab}$ $(1)$ (dấu đẳng thức xảy ra khi $\triangle ABC$ vuông cân tại $C$). Ta có:
$$P = \frac{(a + b)(b + c)(c + a)}{abc} = \frac{2abc + a^2b + a^2c + b^2a + b^2c + c^2a + c^2b}{abc} = 2 + \left(\frac{a}{b} + \frac{b}{a}\right) + \left(\frac{a + b}{c} + \frac{c}{a} + \frac{c}{b}\right) \qquad (2)$$
Áp dụng BĐT Cô-si cho các số dương ta được:
$$\frac{a}{b} + \frac{b}{a} \ge 2 \qquad (3)$$
$$\frac{a + b}{c} + \frac{c}{a} + \frac{c}{b} \ge 3\sqrt[3]{\frac{(a + b)c}{ab}} \ge 3\sqrt[3]{\frac{2\sqrt{ab} \cdot \sqrt{2ab}}{ab}} = 3\sqrt{2} \qquad (4) \quad (\text{theo } (1)).$$
Do đó từ $(2)$ có $P \ge 4 + 3\sqrt{2}$. Đẳng thức xảy ra khi và chỉ khi các đẳng thức ở $(1), (3), (4)$ đồng thời xảy ra tức là:
$$a = b,\ c = \sqrt{2ab},\ \frac{a + b}{c} = \frac{c}{a} = \frac{c}{b} \iff \triangle ABC \text{ vuông cân tại } C.$$
Tóm lại giá trị nhỏ nhất của biểu thức $\dfrac{(a + b)(b + c)(c + a)}{abc}$ là $4 + 3\sqrt{2}$, đạt được khi $\triangle ABC$ vuông cân.

*Nhận xét.* Một số bạn không để ý đến dữ kiện *tam giác $ABC$ không nhọn* nên đưa ra kết quả thiếu chính xác: GTNN của biểu thức phải tìm là $8$ (!). Biểu dương các bạn ở Phú Thọ, Vĩnh Phúc, Hà Tây, Hải Dương, Thái Bình, Thanh Hóa, Nghệ An, TP. Hồ Chí Minh có lời giải tốt.
*HỒ QUANG VINH*

---

### Bài T7/319.
*Hai đường tròn tâm $O$ bán kính $R$ và tâm $O'$ bán kính $R'$ cắt nhau tại $A$ và $B$. Từ điểm $C$ trên tia đối của tia $AB$ kẻ các tiếp tuyến $CD$ và $CE$ với đường tròn tâm $O$ ($D, E$ là các tiếp điểm và điểm $E$ nằm trong đường tròn tâm $O'$). $AD$ và $AE$ cắt đường tròn tâm $O'$ lần nữa lần lượt tại $M$ và $N$. Chứng minh rằng đường thẳng $DE$ cắt $MN$ tại trung điểm của $MN$.*

**Lời giải.** Đường thẳng $DE$ cắt $MN$ tại $I$. Do $\widehat{NMB} = \widehat{NAB} = \widehat{EDB}$ nên tứ giác $MIBD$ nội tiếp được suy ra $\widehat{MBI} = \widehat{MDI} = \widehat{EBA}$. Nên $\triangle MIB \backsim \triangle AEB$. Suy ra:
$$\frac{MI}{IB} = \frac{AE}{EB} \qquad (1)$$
Từ $\triangle CAE \backsim \triangle CEB$, $\triangle CAD \backsim \triangle CDB$ và $CE = CD$ ta có:
$$\frac{AE}{EB} = \frac{CE}{CB} = \frac{CD}{CB} = \frac{AD}{DB} \qquad (2)$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/323/figures/t7-319-hai-duong-tron.svg' | relative_url }}" alt="Hình vẽ Bài T7/319 — Hai đường tròn (O) và (O') cắt nhau tại A, B">
</figure>

Mặt khác tứ giác $MNBA$ nội tiếp nên $\widehat{INB} = \widehat{BAD}$, tứ giác $MIBD$ nội tiếp nên $\widehat{NIB} = \widehat{ADB}$. Do đó $\triangle INB \backsim \triangle DAB$. Từ đó:
$$\frac{IN}{IB} = \frac{DA}{DB} \qquad (3)$$
So sánh $(1), (2), (3)$ sẽ được $IN = IM$ tức $DE$ cắt $MN$ tại trung điểm của $MN$.

*Nhận xét.* Nhiều bạn phải dùng định lí Mê-nê-la-uyt, Ptô-lê-mê để giải bài này. Biểu dương các bạn ở Hà Nam, Vĩnh Phúc, Nam Định, Hà Tĩnh, Tiền Giang, TP. Hồ Chí Minh có lời giải ngắn gọn, đúng.
*VŨ KIM THỦY*

---

### Bài T8/319.
*Một tờ giấy kẻ ô vuông gồm $m$ hàng $n$ cột ($m + n \ge 3$). Tô màu $k$ ô vuông sao cho một ô bất kì nếu không được tô màu thì có ít nhất một điểm chung với một ô được tô màu. Tìm giá trị nhỏ nhất của $k$.*

**Lời giải.** Bắt đầu từ góc trên bên trái của tờ giấy, lần lượt đánh số các hàng từ $1$ đến $m$ và các cột từ $1$ đến $n$. Kí hiệu $(i, j)$ là ô nằm ở hàng $i$, cột $j$. Đặt $S = \{(i, j) \mid 1 \le i \le m,\ 1 \le j \le n,\ i \equiv j \equiv 1 \pmod 3\}$. Dễ thấy
$$|S| = \left[\frac{m + 2}{3}\right]\left[\frac{n + 2}{3}\right],$$
trong đó $[x]$ chỉ phần nguyên của $x$.

Xét một cách tô màu thỏa mãn yêu cầu bài toán. Gọi $X$ là tập hợp các ô được tô màu. Gọi $S_1$ là tập các ô của $S$ được tô màu ($S_1 = X \cap S$) và $S_0$ là tập các ô của $S$ không được tô màu. Với mỗi $a \in S_0$ có tương ứng với ô $f(a) \in X$ ở đó $f(a)$ và $a$ có điểm chung. Vì hai ô của $S$ cách nhau ít nhất hai hàng hoặc hai cột nên ta có:

1) $f(a) \notin S_1$. Thật vậy nếu $f(a) \in S_1 \Rightarrow f(a) \in S$, $f(a)$ có điểm chung với $a \in S_0$. Mâu thuẫn. Do vậy $f(a) \in X \setminus S_1$.
2) Nếu $a \ne b$ với $a, b \in S_0$ thì $f(a) \ne f(b)$ (do hai ô của $S$ không có điểm chung với cùng một ô).

Từ đó $f$ là một đơn ánh từ $S_0$ vào $X \setminus S_1$. Do đó $|S_0| \le |X \setminus S_1|$. Vậy:
$$|X| = |S_1| + |X \setminus S_1| \ge |S_1| + |S_0| = |S| = \left[\frac{m + 2}{3}\right]\left[\frac{n + 2}{3}\right].$$

Tiếp theo ta chỉ ra một cách tô màu $\left[\dfrac{m + 2}{3}\right]\left[\dfrac{n + 2}{3}\right]$ ô thỏa mãn yêu cầu đề bài.

Giả sử $m = 3p + r$, $n = 3q + s$ ($0 \le r, s \le 2$). Trước hết tô các ô $(3i + 2, 3j + 2)$ với $0 \le i \le p - 1$, $0 \le j \le q - 1$. Sau đó:
- Nếu $r > 0, s = 0$ tô các ô $(m, 3j + 2)$ với $0 \le j \le q - 1$.
- Nếu $s > 0$, tô các ô $(3i + 2, n)$ với $0 \le i \le p - 1$ và ô $(m, n)$ (nếu $r > 0$, cũng tô thêm các ô $(m, 3j + 2)$ với $0 \le j \le q - 1$).

Rõ ràng cách tô này thỏa mãn yêu cầu đề bài và đã tô màu $\left[\dfrac{m + 2}{3}\right]\left[\dfrac{n + 2}{3}\right]$ ô vuông.

Vậy giá trị nhỏ nhất của $k$ là $\left[\dfrac{m + 2}{3}\right]\left[\dfrac{n + 2}{3}\right]$.

*Nhận xét.* Phần lớn các bạn tham gia giải bài này đều cho đáp số đúng nhưng lập luận còn chưa chặt chẽ, chỉ dựa vào trực giác. Bạn Nguyễn Anh Tuấn, 10 Toán, THPT NK Hải Dương có lời giải tương đối tốt hơn cả.
*ĐẶNG HÙNG THẮNG*

---

### Bài T9/319.
*Chứng minh rằng*
$$x^2y + y^2z + z^2x \le x^3 + y^3 + z^3 \le 1 + \frac{1}{2}(x^4 + y^4 + z^4)$$
*trong đó $x, y, z$ là các số thực không âm thỏa mãn điều kiện $x + y + z = 2$.*

**Lời giải.** Ta chứng minh $x^2y + y^2z + z^2x \le x^3 + y^3 + z^3$.
Vì $x, y, z \ge 0$, nên theo bất đẳng thức giữa trung bình cộng và trung bình nhân, ta có:
$$3x^2y \le x^3 + x^3 + y^3, \qquad 3y^2z \le y^3 + y^3 + z^3, \qquad 3z^2x \le z^3 + z^3 + x^3.$$
Suy ra $x^2y + y^2z + z^2x \le x^3 + y^3 + z^3$. Đẳng thức xảy ra khi và chỉ khi $x = y = z = \dfrac{2}{3}$.

Tiếp theo, ta chứng minh
$$x^3 + y^3 + z^3 \le 1 + \frac{1}{2}(x^4 + y^4 + z^4) \qquad (1)$$
hay $2(x^3 + y^3 + z^3) - (x^4 + y^4 + z^4) \le 2$ $(2)$.

Ta có:
$$\begin{aligned}
2(x^3 + y^3 + z^3) - (x^4 + y^4 + z^4) &= x^3(2 - x) + y^3(2 - y) + z^3(2 - z) \\
&= x^3(y + z) + y^3(z + x) + z^3(x + y) \\
&= xy(x^2 + y^2) + yz(y^2 + z^2) + zx(z^2 + x^2) \\
&\le (xy + yz + zx)(x^2 + y^2 + z^2) \\
&= \frac{1}{2} \cdot 2(xy + yz + zx)(x^2 + y^2 + z^2) \\
&\le \frac{1}{2}\left[\frac{2(xy + yz + zx) + (x^2 + y^2 + z^2)}{2}\right]^2 = \frac{1}{2^3}(x + y + z)^4 = 2.
\end{aligned}$$
Vậy $(2)$ được chứng minh nên $(1)$ đúng. Đẳng thức xảy ra khi và chỉ khi hai số bằng $1$ và số còn lại bằng $0$.

*Nhận xét.* Trên đây là cách giải của đa số các bạn. Một số bạn còn dùng cách khảo sát hàm số thông qua đạo hàm hoặc dùng các bất đẳng thức tương đương khác kiểu Bunhiacôpski, tam thức bậc hai…
*NGUYỄN VĂN MẬU*

---

### Bài T10/319.
*Tìm tất cả các hàm số $f: \mathbb{N}^* \to \mathbb{N}^*$ thỏa mãn điều kiện*
$$2\left(f(m^2 + n^2)\right)^3 = f^2(m)\cdot f(n) + f^2(n)\cdot f(m) \qquad (1)$$
*với mọi $m$ khác $n$.*

**Lời giải.** *(Của bạn Bùi Hữu Đức, 11A1, THPT chuyên Vĩnh Phúc)*

Giả sử $f(n)$ là hàm số thỏa mãn điều kiện của bài toán. Ta sẽ chứng minh $f(n)$ là hàm hằng số (và chúng ta cũng thấy ngay: hàm số $f(n) = a$ với $a \in \mathbb{N}^*$, $\forall n \in \mathbb{N}^*$ thỏa mãn điều kiện của bài toán).

Giả sử tồn tại $m, n \in \mathbb{N}^*$ mà $f(m) \ne f(n)$. Ta xét $m, n \in \mathbb{N}^*$ mà $f(m) - f(n)$ là số nguyên dương nhỏ nhất $(2)$. Vì $f(n) < f(m)$ nên:
$$2f^3(n) < f^2(m)f(n) + f^2(n)f(m) < 2f^3(m).$$
Do đó kết hợp với $(1)$ ta suy ra $f(n) < f(m^2 + n^2) < f(m)$. Từ đó $0 < f(m^2 + n^2) - f(n) < f(m) - f(n)$. Mâu thuẫn với $(2)$.

Vậy các hàm số cần tìm là $f(n) = a$ với $\forall n \in \mathbb{N}^*$ ($a$ là số nguyên dương tùy ý).

*Nhận xét.* Lời giải của bài toán này chỉ dựa vào một nhận xét. Không ít bạn giải rất dài dòng, vì không phát hiện ra nhận xét trên và lại dẫn bài toán này đến một bài toán phức tạp hơn rất nhiều. Biểu dương các bạn ở Hải Dương, Hà Nội, Quảng Ninh, Quảng Trị, Đà Nẵng, TP. Hồ Chí Minh có lời giải tốt.
*NGUYỄN MINH ĐỨC*

---

### Bài T11/319.
*Gọi $AD, BE, CF$ là các đường cao của một tam giác nhọn $ABC$. Các cặp đoạn thẳng $AD$ và $EF$, $BE$ và $FD$, $CF$ và $DE$ cắt nhau tại $M, N, P$ theo thứ tự. Kí hiệu $S$ là diện tích tam giác. Chứng minh rằng:*
$$\frac{1}{S_{ABC}} \le \frac{S_{MNP}}{S_{DEF}^2} \le \frac{1}{8\cos A \cdot \cos B \cdot \cos C \cdot S_{ABC}}.$$

**Lời giải.** Ta chứng minh một kết quả tổng quát hơn bất đẳng thức ở bên trái.

**Bổ đề.** *Cho tam giác $ABC$, điểm $P$ nằm trong tam giác. $AP, BP, CP$ theo thứ tự cắt $BC, CA, AB$ tại $A_1, B_1, C_1$ và $AP, BP, CP$ theo thứ tự cắt $B_1C_1, C_1A_1, A_1B_1$ tại $A_2, B_2, C_2$. Khi đó*
$$S^2(A_1B_1C_1) \le S(ABC) \cdot S(A_2B_2C_2).$$

*Chứng minh bổ đề.* Vì $P$ nằm trong $\triangle ABC$ nên tồn tại các số $\alpha, \beta, \gamma > 0$ sao cho
$$\alpha\overrightarrow{PA} + \beta\overrightarrow{PB} + \gamma\overrightarrow{PC} = \overrightarrow{0}.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/323/figures/t11-319-hinh1-bo-de.svg' | relative_url }}" alt="Hình 1 — Bổ đề cho Bài T11/319">
  <figcaption>Hình 1</figcaption>
</figure>

Nhờ phép chiếu véctơ phương $BC$ xuống đường thẳng $AA_1$ (h. 1) ta có:
$$\alpha\overrightarrow{PA} + (\beta + \gamma)\overrightarrow{PA_1} = \overrightarrow{0} \quad (1) \Rightarrow \frac{PA_1}{PA} = \frac{\alpha}{\beta + \gamma}.$$
Tương tự $\dfrac{PB_1}{PB} = \dfrac{\beta}{\gamma + \alpha}$, $\dfrac{PC_1}{PC} = \dfrac{\gamma}{\alpha + \beta}$. Theo nhận xét trên:
$$\frac{S(PB_1C_1)}{S(ABC)} = \frac{S(PB_1C_1)}{S(PBC)} \cdot \frac{S(PBC)}{S(ABC)} = \frac{PB_1}{PB} \cdot \frac{PC_1}{PC} \cdot \frac{PA_1}{AA_1} = \frac{\beta}{\gamma + \alpha} \cdot \frac{\gamma}{\alpha + \beta} \cdot \frac{\alpha}{\alpha + \beta + \gamma} = \frac{\alpha\beta\gamma}{(\alpha + \beta)(\alpha + \gamma)(\alpha + \beta + \gamma)}.$$
Tương tự:
$$\frac{S(PC_1A_1)}{S(ABC)} = \frac{\alpha\beta\gamma}{(\beta + \gamma)(\beta + \alpha)(\alpha + \beta + \gamma)}, \qquad \frac{S(PA_1B_1)}{S(ABC)} = \frac{\alpha\beta\gamma}{(\gamma + \alpha)(\gamma + \beta)(\alpha + \beta + \gamma)}.$$
Từ đó suy ra:
$$\frac{S(A_1B_1C_1)}{S(ABC)} = \frac{S(PB_1C_1)}{S(ABC)} + \frac{S(PC_1A_1)}{S(ABC)} + \frac{S(PA_1B_1)}{S(ABC)} = \frac{2\alpha\beta\gamma}{(\beta + \gamma)(\gamma + \alpha)(\alpha + \beta)} \qquad (*)$$

Tương tự như $(1)$:
$$\beta\overrightarrow{PB} + (\gamma + \alpha)\overrightarrow{PB_1} = \overrightarrow{0} \quad (2), \qquad \gamma\overrightarrow{PC} + (\alpha + \beta)\overrightarrow{PC_1} = \overrightarrow{0} \quad (3).$$
Từ $(1), (2), (3)$ và chú ý tới đẳng thức $\alpha\overrightarrow{PA} + \beta\overrightarrow{PB} + \gamma\overrightarrow{PC} = \overrightarrow{0}$ ta có:
$$(\beta + \gamma)\overrightarrow{PA_1} + (\gamma + \alpha)\overrightarrow{PB_1} + (\alpha + \beta)\overrightarrow{PC_1} = \overrightarrow{0}.$$
Áp dụng $(*)$ cho tam giác $A_1B_1C_1$, ta được:
$$\frac{S(A_2B_2C_2)}{S(A_1B_1C_1)} = \frac{2(\beta + \gamma)(\gamma + \alpha)(\alpha + \beta)}{(2\alpha + \beta + \gamma)(2\beta + \gamma + \alpha)(2\gamma + \alpha + \beta)} \qquad (**)$$
Từ $(*)$ và $(**)$ suy ra:
$$\frac{S^2(A_1B_1C_1)}{S(ABC) \cdot S(A_2B_2C_2)} = \frac{\alpha(2\alpha + \beta + \gamma)}{(\alpha + \beta)(\alpha + \gamma)} \cdot \frac{\beta(2\beta + \gamma + \alpha)}{(\beta + \gamma)(\beta + \alpha)} \cdot \frac{\gamma(2\gamma + \alpha + \beta)}{(\gamma + \alpha)(\gamma + \beta)} = \left(\frac{\alpha}{\alpha + \beta} + \frac{\alpha}{\alpha + \gamma}\right)\left(\frac{\beta}{\beta + \gamma} + \frac{\beta}{\beta + \alpha}\right)\left(\frac{\gamma}{\gamma + \alpha} + \frac{\gamma}{\gamma + \beta}\right).$$
Áp dụng bất đẳng thức Cô-si cho ba số:
$$\frac{S^2(A_1B_1C_1)}{S(ABC) \cdot S(A_2B_2C_2)} \le \frac{1}{27}\left(\frac{\alpha}{\alpha + \beta} + \frac{\alpha}{\alpha + \gamma} + \frac{\beta}{\beta + \gamma} + \frac{\beta}{\beta + \alpha} + \frac{\gamma}{\gamma + \alpha} + \frac{\gamma}{\gamma + \beta}\right)^3 = 1.$$
Tóm lại $S^2(A_1B_1C_1) \le S(ABC) \cdot S(A_2B_2C_2)$. Đẳng thức xảy ra $\iff \alpha = \beta = \gamma$ hay $P$ là trọng tâm $\triangle ABC$. Bổ đề đã được chứng minh.

Trở lại bài toán của ta. Theo bổ đề với $H$ là trực tâm $\triangle ABC$ (h. 2) ta có:
$$S^2(DEF) \le S(ABC) \cdot S(MNP) \Rightarrow \frac{1}{S(ABC)} \le \frac{S(MNP)}{S^2(DEF)}.$$
Đẳng thức xảy ra $\iff H$ là trọng tâm $\triangle ABC \iff \triangle ABC$ đều.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/323/figures/t11-319-hinh2-truc-tam.svg' | relative_url }}" alt="Hình 2 — Tam giác nhọn ABC với trực tâm H và tam giác MNP">
  <figcaption>Hình 2</figcaption>
</figure>

Dưới đây kí hiệu $\Pi\sin A = \sin A \sin B \sin C$; $\Pi\cos A = \cos A \cos B \cos C$; $\Pi\operatorname{tg} A = \operatorname{tg} A \operatorname{tg} B \operatorname{tg} C$; $\Pi(\operatorname{tg} B + \operatorname{tg} C) = (\operatorname{tg} B + \operatorname{tg} C)(\operatorname{tg} C + \operatorname{tg} A)(\operatorname{tg} A + \operatorname{tg} B)$ và các kí hiệu tương tự.

Chú ý đến kết quả quen thuộc $\operatorname{tg} A \cdot \overrightarrow{HA} + \operatorname{tg} B \cdot \overrightarrow{HB} + \operatorname{tg} C \cdot \overrightarrow{HC} = \overrightarrow{0}$ và theo $(*), (**)$ ta có:
$$\begin{aligned}
\frac{S(MNP)}{S(DEF)} \cdot \frac{S(ABC)}{S(DEF)} &= \frac{2\Pi(\operatorname{tg} B + \operatorname{tg} C)}{\Pi(2\operatorname{tg} A + \operatorname{tg} B + \operatorname{tg} C)} \cdot \frac{\Pi(\operatorname{tg} B + \operatorname{tg} C)}{2\Pi\operatorname{tg} A} \\
&= \frac{\Pi(\operatorname{tg} B + \operatorname{tg} C)^2}{\Pi(\operatorname{tg} A + \operatorname{tg} A \operatorname{tg} B \operatorname{tg} C)\Pi\operatorname{tg} A} \qquad (\text{vì } \operatorname{tg} A + \operatorname{tg} B + \operatorname{tg} C = \operatorname{tg} A \operatorname{tg} B \operatorname{tg} C) \\
&= \frac{\Pi\left(\dfrac{\sin A}{\cos B \cos C}\right)^2}{\Pi(1 + \operatorname{tg} B \operatorname{tg} C)\Pi\operatorname{tg}^2 A} = \frac{\dfrac{\Pi\sin^2 A}{\Pi\cos^4 A}}{\dfrac{\Pi\cos(B - C)}{\Pi\cos^2 A} \cdot \dfrac{\Pi\sin^2 A}{\Pi\cos^2 A}} = \frac{1}{\Pi\cos(B - C)} \qquad (4)
\end{aligned}$$
Ta có $8\Pi\sin 2A \le \Pi(\sin 2B + \sin 2C) \Rightarrow 8\Pi\sin A \Pi\cos A \le \Pi\sin A \Pi\cos(B - C) \Rightarrow \dfrac{1}{\Pi\cos(B - C)} \le \dfrac{1}{8\Pi\cos A}$ $(5)$.

Từ $(4), (5)$ suy ra:
$$\frac{S(MNP)}{S^2(DEF)} \le \frac{1}{8\cos A \cos B \cos C \cdot S(ABC)}.$$
Đẳng thức xảy ra $\iff \sin 2A = \sin 2B = \sin 2C \iff A = B = C$ (vì $\triangle ABC$ nhọn) $\iff \triangle ABC$ đều.

*Nhận xét.*
1) Rất nhiều bạn tham gia giải bài toán này, tất cả đều giải đúng.
2) Bất đẳng thức $S^2(A_1B_1C_1) \le S(ABC) \cdot S(A_2B_2C_2)$ là sự làm mạnh bất đẳng thức quen thuộc $S(A_1B_1C_1) \le \dfrac{1}{4}S(ABC)$. Có thể mở rộng bất đẳng thức mạnh trên cho tứ diện.
3) Biểu dương các bạn ở Vĩnh Phúc, Hải Phòng, Đà Nẵng, Quảng Trị, Bà Rịa – Vũng Tàu, Phú Thọ, Hòa Bình, Đồng Tháp, Bình Định, ĐHSP Hà Nội, TP. Hồ Chí Minh có lời giải tốt.
*NGUYỄN MINH HÀ*

---

### Bài T12/319.
*Xét các hình chóp tứ giác đều $S.ABCD$ với góc phẳng ở đỉnh $\widehat{ASB} = \alpha$ ($0 < \alpha \le 60^\circ$). Góc nhị diện cạnh bên bằng $\varphi$. Xác định $\alpha$ để biểu thức $P = \cos 3\varphi - 9\cos\varphi$ đạt giá trị lớn nhất.*

**Lời giải.** Vì chóp tứ giác đã cho là đều nên đáy $ABCD$ là một hình vuông và chân đường cao $SH$ là tâm của đáy, đồng thời mỗi đường chéo của mặt đáy vuông góc với mặt chéo đi qua đường chéo kia. Chẳng hạn, $BD \perp \operatorname{mp}(SAC)$; do đó $BD \perp SC$. Dựng $BE \perp SC$ tại $E$ thì mặt phẳng $(BDE)$ vuông góc với $SC$ và $\widehat{BED} = \varphi$ là góc phẳng nhị diện cạnh $SC$, đồng thời $BE = DE$ do $\triangle SBE = \triangle SED$ (c.g.c).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/323/figures/t12-319-hinh-chop-tu-giac-deu.svg' | relative_url }}" alt="Hình vẽ Bài T12/319 — Hình chóp tứ giác đều S.ABCD">
</figure>

Gọi độ dài cạnh đáy và cạnh bên của hình chóp theo thứ tự là $a$ và $b$, và đặt $\widehat{ASC} = \widehat{BSD} = x$. Thế thì trong các tam giác $SBD$ và $SBC$ ta được (định lí hàm số côsin):
$$2a^2 = BD^2 = 2b^2 - 2b^2\cos x = 2b^2(1 - \cos x), \qquad a^2 = BC^2 = 2b^2 - 2b^2\cos\alpha = 2b^2(1 - \cos\alpha).$$
Từ các hệ thức trên suy ra:
$$\cos x = 2\cos\alpha - 1 \qquad (1)$$
Trong tam giác $BDE$ cân ở $E$, góc ở đỉnh $\varphi$ ta có:
$$\cos\varphi = \frac{2BE^2 - BD^2}{2BE^2} = \frac{\cos x - \cos^2\alpha}{1 - \cos^2\alpha} \qquad (2)$$
Từ $(1)$ và $(2)$ ta được:
$$\cos\varphi = \frac{\cos\alpha - 1}{\cos\alpha + 1}, \quad (0 < \alpha \le 60^\circ) \qquad (3)$$
Vì $0 < \alpha \le 60^\circ$ nên $\dfrac{1}{2} \le \cos\alpha < 1$. Đặt $\cos\alpha = t$ và $\cos\varphi = y$ thì $y = \dfrac{t - 1}{t + 1}$, trong đó $\dfrac{1}{2} \le t < 1$. Vì $y'(t) = \dfrac{2}{(t + 1)^2} > 0$ nên $y$ đồng biến trong $\left[\dfrac{1}{2}, 1\right)$, suy ra $-\dfrac{1}{3} \le \cos\varphi < 0$ với mọi $\alpha \in (0^\circ; 60^\circ]$.

Bây giờ xét biểu thức $P = \cos 3\varphi - 9\cos\varphi = 4\cos^3\varphi - 12\cos\varphi$. Xét $P(y) = 4y^3 - 12y$, trong đó $-\dfrac{1}{3} \le y < 0$. Ta có $P'(y) = 12y^2 - 12$. Vì $P'(y) < 0$ với mọi $y \in \left[-\dfrac{1}{3}; 0\right)$ nên $P(y)$ nghịch biến trong nửa khoảng $\left[-\dfrac{1}{3}; 0\right)$. Ta suy ra $P$ lớn nhất khi $y = -\dfrac{1}{3}$, tức là $\cos\varphi = -\dfrac{1}{3}$, và do đó từ $(3)$ suy ra khi $\cos\alpha = \dfrac{1}{2}$ hay $\alpha = 60^\circ$.

Vậy giá trị lớn nhất của $P$ là $P = P\left(-\dfrac{1}{3}\right) = \dfrac{104}{27}$.

*Chú ý.* Lúc này để ý thêm đến hệ thức $(1)$ thiết lập ở trên, ta thấy rằng khi $\alpha = 60^\circ$ thì $\widehat{BSD} = \widehat{ASC} = x = 90^\circ$ và do đó, hình chóp tứ giác đều $S.ABCD$ nội tiếp mặt cầu tâm $H$ bán kính $R = SH = \dfrac{AC}{2} = \dfrac{a\sqrt{2}}{2}$. Ngoài ra, hình chóp tứ giác đều $S.ABCD$ lúc này là một nửa khối bát diện đều $K = S.ABCD.S'$ trong đó đỉnh thứ sáu $S'$ đối xứng với $S$ qua $\operatorname{mp}(ABCD)$.

*Nhận xét.* Bài toán này thuộc loại dễ, tìm cực trị một hàm số lượng giác, trong đó đối số $\varphi$ là số đo góc nhị diện của hai mặt bên của một hình chóp tứ giác đều. Đáng tiếc có $20$ lời giải cho đáp số sai do tính toán sai hoặc kết luận sai lầm là hàm $P(\varphi)$ không có cực đại với $0 < \alpha \le 60^\circ$. Biểu dương các bạn ở Hà Nội, Hà Tây, Vĩnh Phúc, Phú Thọ, Hải Phòng, Thanh Hóa, Nghệ An, Quảng Trị, Đà Nẵng, Lâm Đồng, Đồng Nai, Đồng Tháp, Vĩnh Long, An Giang có lời giải đúng, gọn gàng.
*NGUYỄN ĐĂNG PHÁT*

---

### Bài L1/319.
*Một lò xo có độ cứng $k = 80\text{ (N/m)}$. Độ dài tự nhiên $l_0 = 20\text{ (cm)}$, một đầu cố định tại $J$, đầu kia mắc vào một vật khối lượng $M = 200\text{ (g)}$. Trên $M$ đặt thêm vật có khối lượng $m = 600\text{ (g)}$. Đặt hệ thống trên mặt phẳng nằm ngang nhẵn (hình vẽ). Ban đầu giữ vật $M$ sao cho lò xo có độ dài $l_1 = 21\text{cm}$ rồi thả nhẹ nhàng thì hệ dao động điều hòa.*
*1) Hãy viết phương trình dao động của hệ.*
*2) Sau khi dao động được $1,5$ chu kì thì người ta cất đi vật $m$. Hãy viết phương trình dao động của vật còn lại. Mốc thời gian như cũ.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/323/figures/l1-319-lo-xo-hai-vat.svg' | relative_url }}" alt="Hình vẽ Bài L1/319 — Hệ lò xo gắn vật M và vật m trên mặt phẳng ngang nhẵn">
</figure>

**Lời giải.**

1) Tần số góc của hệ $(M + m)$ dao động điều hòa:
$$\omega = \sqrt{\frac{k}{m + M}} = \sqrt{\frac{80}{0,8}} = 10\text{ (rad/s)}.$$
Chu kì dao động: $T = \dfrac{2\pi}{\omega} = \dfrac{2\pi}{10} = \dfrac{\pi}{5} \approx 0,628\text{ (s)}$.

Phương trình dao động: $x = A\sin(10t + \varphi)\text{ (cm)}$, vận tốc $v = 10A\cos(10t + \varphi)$. Tọa độ ban đầu của hệ: $x_0 = l_1 - l_0 = 1\text{ (cm)}$, còn vận tốc ban đầu $v_0 = 0$.

Thay $t = 0$ được $\begin{cases} x = x_0 \\ v = v_0 \end{cases} \Rightarrow \begin{cases} A\sin\varphi = 1\text{ (cm)} \\ 10A\cos\varphi = 0 \end{cases} \Rightarrow A = 1\text{ (cm)}$ và $\varphi = \dfrac{\pi}{2}$.

Vậy phương trình dao động là: $x = \sin(10t + \pi/2)\text{ (cm)}$.

2) Sau khi dao động được $1,5$ chu kì ($t = 1,5 \cdot \dfrac{\pi}{5} = 0,3\pi\text{ (s)}$), vật ở vị trí $x_1 = -1\text{ (cm)}$ và vận tốc bằng $0$. Kể từ lúc này trở đi chỉ còn mình $M$ dao động điều hòa, với tần số góc:
$$\omega = \sqrt{\frac{k}{M}} = \sqrt{\frac{80}{0,2}} = 20\text{ (rad/s)}.$$
Phương trình dao động: $x = A\sin(20t + \varphi)\text{ (cm)}$, vận tốc: $v = 20A\cos(20t + \varphi)\text{ (cm/s)}$.

Thay $t = 1,5 \cdot \dfrac{\pi}{5} = 0,3\pi\text{ (s)}$ được:
$$\begin{cases} A\sin(6\pi + \varphi) = -1\text{ (cm)} \\ 20A\cos(6\pi + \varphi) = 0 \end{cases} \Rightarrow \begin{cases} A = 1\text{ (cm)} \\ \varphi = -\dfrac{\pi}{2} - 6\pi. \end{cases}$$
Vậy phương trình dao động là:
$$x = \sin\left(20t - \frac{13\pi}{2}\right)\text{ (cm)}, \quad \text{với } t > \frac{3\pi}{10}\text{ (s)}.$$

*Nhận xét.* Biểu dương các bạn ở Hà Tĩnh, Nam Định, Bắc Ninh, Nghệ An, Phú Thọ, Quảng Ngãi, Thái Bình, Bình Định, Hải Phòng, Yên Bái, Bắc Giang, Vĩnh Phúc có lời giải đúng và đầy đủ.
*MAI ANH*

---

### Bài L2/319.
*Hai thấu kính mỏng $O_1$ và $O_2$ cùng trục chính đặt cách nhau một khoảng $l = 32\text{cm}$. Thấu kính $O_1$ có tiêu cự $f_1 = 20\text{cm}$, $O_2$ có tiêu cự $f_2 = -10\text{cm}$. Một vật phẳng nhỏ $AB$ đặt vuông góc với trục chính và ở trước $O_1$. Một màn hứng ảnh $E$ đặt vuông góc với trục chính và ở sau $O_2$.*
*1) Để có thể hứng được ảnh của vật $AB$ trên màn $E$, phải đặt vật trong khoảng nào?*
*2) Người tìm được một vị trí đặt vật (để cho ảnh rõ trên màn) mà khi giữ vật và màn cố định, đổi chỗ hai thấu kính cho nhau ($O_1$ sang vị trí $O_2$ và $O_2$ sang vị trí $O_1$) thì ảnh các vật vẫn hiện rõ trên màn. Xác định vị trí của vật lúc đó.*
*3) Muốn ảnh của vật $AB$ qua hệ là một ảnh có độ lớn không đổi và không phụ thuộc vào vị trí đặt vật, thì phải dịch chuyển $O_2$ một khoảng bao nhiêu, theo chiều nào so với vị trí ban đầu của nó (khi chưa đổi chỗ)? Hãy cho biết bản chất của ảnh đó (thật hay ảo).*

**Lời giải.**

1) Sơ đồ tạo ảnh:
$$AB \xrightarrow[d_1,\; d'_1]{O_1} A_1B_1 \xrightarrow[d_2,\; d'_2]{O_2} A_2B_2.$$
Ta có $d'_1 = \dfrac{20d_1}{d_1 - 20}$; $d_2 = l - d'_1 = \dfrac{12d_1 - 640}{d_1 - 20}$;
$$d'_2 = \frac{10(640 - 12d_1)}{22d_1 - 840} \qquad (1)$$
Để có ảnh thật, $d'_2 > 0$, suy ra $38,2 < d_1 \le 53,3\text{ (cm)}$.

2) Sơ đồ tạo ảnh:
$$AB \xrightarrow{O_2} A'_1B'_1 \xrightarrow{O_1} A'_2B'_2.$$
Theo nguyên lí về tính thuận nghịch của chiều truyền ánh sáng thì khi đặt vật $AB$ tại vị trí của $A'_2B'_2$ ta sẽ có ảnh tại vị trí của $AB$, nghĩa là $d_1 = d'_2$ $(2)$. Từ $(1)$ và $(2)$ tìm được $d_1 = 40\text{cm}$.

3) Kí hiệu $l_1$ là khoảng cách giữa $O_1$ và $O_2$, tính toán như ở câu 1, ta được:
$$d_2 = l_1 - d'_1 = \frac{(l_1 - 20)d_1 - 20l_1}{d_1 - 20} \quad \text{và} \quad d'_2 = \frac{10[20l_1 - (l_1 - 20)d_1]}{(l_1 - 10)d_1 - (20l_1 + 200)} \qquad (3)$$
Từ đó:
$$k = \frac{d'_1 d'_2}{d_1 d_2} = \frac{200}{(20l_1 + 200) + (10 - l_1)d_1} \qquad (4)$$
Muốn cho độ lớn của ảnh không phụ thuộc vào vị trí đặt vật, theo $(4)$ phải có $l_1 = 10\text{cm}$.

Khi đó $d'_2 = \dfrac{-(d_1 + 20)}{4} < 0$: Ảnh là ảnh ảo.

Phải dịch chuyển $O_2$ một đoạn $l - l_1 = 22\text{ (cm)}$ lại gần $O_1$.

*Nhận xét.* Biểu dương các bạn ở Thanh Hóa, Hà Nội, Hà Tây, Hòa Bình, Bắc Giang, Phú Thọ, Ninh Bình, Quảng Ngãi, Nam Định, Hải Dương, Đắk Lắk, Thái Nguyên, Thái Bình, Nghệ An có lời giải đúng và đầy đủ.
*MAI ANH*
