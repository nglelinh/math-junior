---
layout: thtt_article
title: "Giải bài kì trước (Bài T1/200 – Bài T10/200 và L1/200 – L2/200)"
slug: "02-giai-bai-ky-truoc-200"
section: "Giải bài kì trước"
author: "Nhiều tác giả"
issue: 204
month: "6"
year: 1994
magazine_pages: "3–8"
pages: "3–8"
lang: vi
permalink: /thtt/204/02-giai-bai-ky-truoc-200/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/204/photos/giai-bai-ky-truoc-banner.webp' | relative_url }}" alt="Giải bài kì trước">
</figure>

## Bài T1/200

*Có tồn tại hay không một số nguyên dương là bội của $1993$ và có $4$ chữ số cuối cùng là $1994$.*

**Lời giải:**

- **Cách 1** *(Bùi Ngọc Anh 9T Trần Đăng Ninh, Nam Hà; Phan Huy Hải 6C Amsterdam, Hà Nội; Mai Thanh Trung 6T Nghi Lộc, Nghệ An; Lưu Văn Thịnh, Thiệu Yên, Thanh Hóa)*:

Có tồn tại, chẳng hạn số:

$$9681994 = 1993 \cdot 4858.$$

- **Cách 2** *(của hầu hết các bạn)*:

Xét $1994$ số sau:

$$1994,\quad 19941994,\quad \dots,\quad \underbrace{1994\,1994\dots 1994}_{1994 \text{ số } 1994}.$$

Tồn tại hai số khi chia cho $1993$ sẽ cho cùng một số dư. Giả sử hai số đó là

$$a = \underbrace{1994\dots 1994}_{i \text{ số } 1994}, \qquad b = \underbrace{1994\dots 1994}_{j \text{ số } 1994}$$

với $1 \le i < j \le 1994$. Khi đó

$$b - a = \underbrace{1994\dots 1994}_{(j - i) \text{ số } 1994} \cdot 10^{4i} \;\vdots\; 1993.$$

Vì $10^{4i}$ và $1993$ nguyên tố cùng nhau nên suy ra $\underbrace{1994\dots 1994}_{(j - i) \text{ số } 1994}$ chia hết cho $1993$.

- **Cách 3** *(của bạn Đỗ Mạnh Cường, lớp 9 Toán trường NK Ninh Bình)*:

Giả sử số $\overline{A1994}$ là bội của $1993$. Suy ra

$$10000A + 1994 \;\vdots\; 1993 \iff 35A + 1 \;\vdots\; 1993$$

$$\iff 35A = 1993B + 1992 \iff 2B + 3 = 1995B + 1995 - 35A$$

$$\iff 2B + 3 \;\vdots\; 35 \iff 2B \equiv 32 \pmod{35} \iff B \equiv 16 \pmod{35}.$$

Đặt $B = 16 + 35k$ ta tính được

$$A = 1993k + 968 \quad \text{với } k = 0, 1, 2, \dots$$

Số $A$ nhỏ nhất là $A = 968$ ứng với $k = 0$ và số nhỏ nhất thỏa mãn điều kiện bài toán là số $9681994$.

- **Cách 4** *(bạn Trần Đức Quyền 9 Trần Đăng Ninh, Nam Định)*:

Ta phải tìm số $\overline{b_n b_{n-1}\dots b_1}$ sao cho $\overline{b_n b_{n-1}\dots b_1} \cdot 1993$ có tận cùng là $1994$. Đặt tính nhân và phân tích dễ dàng thấy được

$$\overline{b_n b_{n-1}\dots b_1} = \overline{b_n b_{n-1}\dots 4858}.$$

**Nhận xét:**
a) Bài này được rất đông bạn tham gia giải (gần 200 bài), đặc biệt có nhiều bạn lớp 6 gửi lời giải.
b) Cách 1 có ưu điểm là cực ngắn. Cách 2 có cái hay là từ cách giải đó có thể đề ra và giải bài toán tổng quát (của bạn Lê Văn An 9T Phan Bội Châu): *"Cho trước số tự nhiên $n$ và $m = \overline{a_1\dots a_k}$ với $(n, 10) = 1$. Luôn luôn tồn tại số tự nhiên là bội của $n$ và có $k$ chữ số tận cùng là $\overline{a_1 a_2\dots a_k}$."* Nhược điểm của cách này là chỉ đơn thuần chứng minh sự tồn tại.
c) Cách 3 và cách 4 có ưu điểm là đã *mô tả tất cả các số* là bội của $1993$ và có $4$ chữ số tận cùng là $1994$.

*ĐẶNG HÙNG THẮNG*

---

## Bài T2/200

*Tìm tất cả các đa thức $P(x)$ có tất cả các hệ số nguyên không âm, nhỏ hơn $6$ thỏa mãn $P(6) = 1994$.*

**Lời giải** *(của Lê Quang Nắm, 8T, Chuyên Đức Phổ, Quảng Ngãi)*:

Giả sử đa thức cần tìm có dạng

$$P(x) = a_n x^n + a_{n-1} x^{n-1} + \dots + a_1 x + a_0.$$

Theo đầu bài ta có:

$$P(6) = a_n 6^n + a_{n-1} 6^{n-1} + \dots + a_1 \cdot 6 + a_0 = 1994 \qquad (1)$$

Vì các $a_i$ ($i = 0, 1, \dots, n$) là các số nguyên không âm và nhỏ hơn $6$ nên từ $(1)$ ta có thể viết:

$$P(6) = a_n 6^n + a_{n-1} 6^{n-1} + \dots + a_1 \cdot 6 + a_0 = \overline{a_n a_{n-1}\dots a_0}_{(6)} = 1994 \qquad (2)$$

trong đó $\overline{a_n a_{n-1}\dots a_0}_{(6)}$ là biểu diễn của $1994$ trong hệ đếm cơ số $6$. Đổi $1994$ sang hệ đếm cơ số $6$ ta được: $1994 = 13122_{(6)}$.

Vậy $\overline{a_n a_{n-1}\dots a_0}_{(6)} = 13122_{(6)}$. Từ đó suy ra $n = 4$ và $a_4 = 1$, $a_3 = 3$, $a_2 = 1$, $a_1 = a_0 = 2$.

Đa thức $P(x)$ cần tìm là:

$$P(x) = x^4 + 3x^3 + x^2 + 2x + 2.$$

Thử lại ta thấy đa thức $P(x)$ là duy nhất và thỏa mãn đề ra.

**Nhận xét:** Hầu hết các lời giải gửi đến đều đúng; trong đó có nhiều bạn trình bày tốt từ Hà Nội, Phú Yên, Hà Bắc, Minh Hải (tiêu biểu như Nguyễn Kiên Cường, Nguyễn Ngọc Tân, Bùi Quang Minh, Đỗ Hồ Nga, Võ Thị Lân, Võ Thị Ly, Phạm Huy Bắc, Nguyễn Lê Lực...).

*TỐ NGUYÊN*

---

## Bài T3/200

*Gọi $I$ là tâm đường tròn nội tiếp tam giác $ABC$. Đặt $BC = a$, $CA = b$, $AB = c$. Chứng minh rằng $a\cdot IA^2 + b\cdot IB^2 + c\cdot IC^2 = abc$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/204/figures/fig-t3-200.svg' | relative_url }}" alt="Hình vẽ bài T3/200: Tam giác ABC và tâm đường tròn nội tiếp I">
  <figcaption>Hình vẽ bài T3/200</figcaption>
</figure>

**Lời giải:**

Theo tính chất đường phân giác ta có:

$$\frac{A'I}{IA} = \frac{BA'}{AB} = \frac{CA'}{AC} = \frac{BC}{AB + CA} = \frac{a}{b + c}.$$

Suy ra

$$\frac{AA'}{AI} = \frac{a + b + c}{b + c} = \frac{2p}{b + c} \quad \left(\text{ở đó } p = \frac{a + b + c}{2}\right) \Rightarrow AI = \frac{AA'(b + c)}{a + b + c}.$$

Mặt khác theo công thức tính đường phân giác ta có:

$$AA' = \frac{2}{b + c}\sqrt{bcp(p - a)} \Rightarrow AI = \frac{2\sqrt{bc(p - a)}}{2\sqrt{p}} = \frac{\sqrt{bc(p - a)}}{\sqrt{p}}$$

$$\Rightarrow a \cdot AI^2 = \frac{abc(p - a)}{p}.$$

Tương tự:

$$b \cdot BI^2 = \frac{abc(p - b)}{p}, \qquad c \cdot CI^2 = \frac{abc(p - c)}{p}.$$

Cộng vế theo vế:

$$a \cdot AI^2 + b \cdot BI^2 + c \cdot CI^2 = abc\left(\frac{3p - 2p}{p}\right) = abc \quad \text{(đpcm)}.$$

**Nhận xét:** Nhiều bạn học sinh THCS ở Hà Nội, Vĩnh Phú, Bắc Thái, Nam Hà, Thanh Hóa, Nghệ An, Thừa Thiên – Huế, Minh Hải giải tốt bài toán (như Nguyễn Ngọc Tân, Nguyễn Đức Phương, Trần Đức Quyền, Lê Vũ Long, Cao Thế Anh...). Riêng bạn NTN đã sai khi cho rằng đề bài sai.

*VŨ KIM THỦY*

---

## Bài T4/200

*Chứng minh rằng, với mọi số tự nhiên $N \ge 1$, ta có:*

$$\sum_{n=1}^{N} \frac{1}{n(n+1)\cdot 2^n} < 1 - \ln 2.$$

**Lời giải:**

Với $k \in \mathbb{N}^*$ và $x \in (0, 1)$ ta có:

$$1 + x + x^2 + \dots + x^k = \frac{1 - x^{k+1}}{1 - x} < \frac{1}{1 - x}.$$

Từ đó suy ra, với $y \in (0, 1)$ ta có:

$$\int_0^y (1 + x + x^2 + \dots + x^k)\,dx < \int_0^y \frac{dx}{1 - x}$$

$$\iff y + \frac{1}{2}y^2 + \frac{1}{3}y^3 + \dots + \frac{1}{k+1}y^{k+1} < -\ln(1 - y).$$

Do vậy, với $z \in (0, 1)$ ta có:

$$\int_0^z \left(y + \frac{1}{2}y^2 + \dots + \frac{1}{k+1}y^{k+1}\right)dy < \int_0^z -\ln(1 - y)\,dy$$

$$\iff \frac{1}{2}z^2 + \frac{1}{2}\cdot\frac{1}{3}z^3 + \dots + \frac{1}{k+1}\cdot\frac{1}{k+2}z^{k+2} < z + (1 - z)\ln(1 - z)$$

$$\iff \frac{1}{1\cdot 2}z + \frac{1}{2\cdot 3}z^2 + \dots + \frac{1}{(k+1)(k+2)}z^{k+1} < 1 + \frac{1 - z}{z}\ln(1 - z) \qquad (1)$$

Cho $z = \dfrac{1}{2}$ và $k = N - 1$, từ $(1)$ ta được:

$$\sum_{n=1}^{N} \frac{1}{n(n+1)\cdot 2^n} < 1 - \ln 2 \quad \text{(đpcm)}.$$

**Nhận xét:** Có $11$ bạn gửi lời giải cho bài toán. Các bạn có lời giải đúng là Đinh Thành Trung, Tô Đông Vũ (PTCT ĐHTH Hà Nội), Nguyễn Thái Hà (10M Marie Curie Hà Nội) và Lê Thời Hữu (11A CT ĐHSP Vinh). Trong số này chỉ có duy nhất bạn Trung không cần sử dụng tới khái niệm chuỗi để giải bài toán.

*NGUYỄN KHẮC MINH*

---

## Bài T5/200

*Tìm tất cả các hàm $f(x)$ có tập xác định và tập giá trị là đoạn $[0, 1]$ thỏa mãn:*
1. $f(x_1) \ne f(x_2)$ *với mọi $x_1 \ne x_2$.*
2. $2x - f(x) \in [0, 1]$ *với mọi $x \in [0, 1]$.*
3. $f(2x - f(x)) = x$.

**Lời giải:**

- **Cách 1** *(của bạn Mai Thanh Bình 7M Marie Curie, Hà Nội; Phan Hoàng Việt 11A Quy Nhơn, Bình Định)*:

Thay $x$ bởi $f(x)$ ta có

$$f\big(2f(x) - f(f(x))\big) = f(x).$$

Vì $f$ là đơn ánh nên ta có

$$2f(x) - f(f(x)) = x.$$

Kí hiệu $f_n(x) = \underbrace{f(f(\dots f(x)))}_{n \text{ lần } f}$, ta thay $x$ bởi $f_n(x)$ thì thu được

$$2f_{n+1}(x) - f_{n+2}(x) = f_n(x).$$

Từ đó

$$f_{n+2}(x) - f_{n+1}(x) = f_{n+1}(x) - f_n(x) = \dots = f(x) - x.$$

Từ đó $f_n(x) = n\big(f(x) - x\big) + x$. Cố định $x_0$:
- Nếu $f(x_0) > x_0$ thì với $n$ khá lớn $f_n(x_0) > 1$.
- Nếu $f(x_0) < x_0$ thì với $n$ khá lớn $f_n(x_0) < 0$.

Vậy $f(x) = x$.

- **Cách 2** *(của bạn Trịnh Việt Hương A$_0$ 11 ĐHTH Hà Nội; Phan Hoàng Việt 11A, Quy Nhơn)*:

Ta chứng minh bằng quy nạp khẳng định sau: với mọi $x \in [0, 1]$, $\forall n = 1, 2, \dots$:

$$(n + 1)x - nf(x) \in [0, 1] \quad \text{và} \quad f\big((n + 1)x - nf(x)\big) = nx - (n - 1)f(x).$$

Thật vậy, với $n = 1$ đúng theo giả thiết. Giả sử đúng với $n$. Đặt $y = (n + 1)x - nf(x)$ ta có

$$2y - f(y) = 2\big((n + 1)x - nf(x)\big) - \big[nx - (n - 1)f(x)\big] = (n + 2)x - (n + 1)f(x) \in [0, 1]$$

do giả thiết. Lại có $f(2y - f(y)) = y = (n + 1)x - nf(x)$. Vậy khẳng định đúng với $n + 1$.

Nếu tồn tại $x_0$ để $f(x_0) \ne x_0$ thì

$$(n + 1)x_0 - nf(x_0) = n\big(x_0 - f(x_0)\big) + x_0 \notin [0, 1]$$

với $n$ đủ lớn. Do đó $f(x) = x$, $\forall x \in [0, 1]$.

Qua cách giải trên ta thấy điều kiện $f$ là đơn ánh là không cần thiết.

**Nhận xét:** Các bạn có lời giải tốt gồm Phạm Đình Trường, Đinh Thành Trung, Phạm Đình Trinh, Nguyễn Thái Hà, Phạm Lê Sơn, Lê Thôi Hữu, Vũ Thành Long... Cũng có không ít lời giải sai hoặc lập luận không chính xác, không chặt chẽ.

*ĐẶNG HÙNG THẮNG*

---

## Bài T6/200

*Cho số nguyên dương $n$. Tìm tất cả các đa thức $P(x)$ bậc $2n + 1$ sao cho $\forall k \in \mathbb{N}$ các đồ thị $y = P^{(2k)}(x)$ ($P^{(2k)}(x)$ là đạo hàm bậc $2k$ của $P(x)$) đều có tâm đối xứng.*

**Lời giải** *(Nguyễn Xuân Thắng, 10T Đông Hà, Quảng Trị; Vũ Thị Bích Hà, 11C, chuyên Thái Bình; Nguyễn Thái Hà, 10M, Marie Curie, Hà Nội)*:

Đồ thị đa thức $y = P(x)$ có tâm đối xứng tại $M(x_0, y_0)$ khi và chỉ khi

$$P(x_0 - x) + P(x_0 + x) = 2y_0 \quad \forall x \qquad (1)$$

Từ $(1)$ suy ra

$$P^{(2k)}(x_0 - x) + P^{(2k)}(x_0 + x) = 0 \quad \forall x.$$

Vậy các đồ thị $y = P^{(2k)}(x)$ đều có tâm đối xứng.

Đặt $P(x_0 + x) - y_0 = Q(x)$ thì từ $(1)$ sẽ có

$$Q(-x) + Q(x) = 0 \quad \forall x.$$

Do vậy

$$Q(x) = a_0 x^{2n+1} + a_1 x^{2n-1} + \dots + a_n x.$$

Suy ra

$$P(x) = a_0 (x - x_0)^{2n+1} + a_1 (x - x_0)^{2n-1} + \dots + a_n (x - x_0) + y_0$$

với $a_0 \ne 0$, và $a_1, a_2, \dots, a_n, x_0, y_0$ tùy ý.

*NGUYỄN VĂN MẬU*

---

## Bài T7/200

*Cho các số nguyên dương $k$ và $n$ thỏa mãn $k \le n$. Xét phép toán sau: mỗi lần, lấy $k$ số nằm ở $k$ vị trí liên tiếp của bộ số có thứ tự $(x_1, x_2, \dots, x_n)$, rồi thay mỗi số bởi số đối của nó. Gọi $T$ là tập gồm tất cả các bộ số có thứ tự $(t_1, t_2, \dots, t_n)$ thỏa mãn đồng thời các điều kiện sau:*
1. *Nếu $(t_1, t_2, \dots, t_n) \in T$ thì $t_i \in \{-1; +1\}$, $\forall i = \overline{1, n}$.*
2. *Nếu $(t_1, t_2, \dots, t_n) \in T$ thì tồn tại một phương án thực hiện liên tiếp phép toán nói trên đối với $(t_1, t_2, \dots, t_n)$ sao cho sau hữu hạn lần ta sẽ nhận được bộ số $(1, 1, \dots, 1)$.*

*Tìm số phần tử của tập $T$.*

**Lời giải** *(Dựa theo Nguyễn Thái Hà, 10M Marie Curie – Hà Nội)*:

Gọi phép toán đã cho là phép toán $f$. Ta có:

- **Nhận xét 1:** Sau một số chẵn lần thực hiện $f$ cho cùng một nhóm $k$ số liên tiếp của bộ $(x_1, x_2, \dots, x_n)$, giá trị của $k$ số đó không thay đổi.
- **Nhận xét 2:** Với mỗi bộ $(x_1, x_2, \dots, x_n)$ đều chỉ có $n - k + 1$ nhóm khác nhau, mà mỗi nhóm gồm đúng $k$ số nằm liên tiếp trong bộ.

Từ các nhận xét trên suy ra, mỗi phương án thực hiện liên tiếp một số hữu hạn lần $f$ đối với bộ số $(x_1, x_2, \dots, x_n)$ sẽ cho ta một bộ có thứ tự các số $(a_1, a_2, \dots, a_{n-k+1})$ thỏa mãn đồng thời các điều kiện sau:
1. $a_i \in \{0; 1\}$, $\forall i = \overline{1, n - k + 1}$.
2. $a_i$ bằng số lần đã thực hiện $f$ cho nhóm $k$ số $x_i, x_{i+1}, \dots, x_{i+k-1}$ (lấy theo modulo $2$).

Hơn nữa, sau khi thực hiện phương án $(a_1, a_2, \dots, a_{n-k+1})$ đối với bộ $(x_1, x_2, \dots, x_n)$ ta sẽ được bộ:

$$\Big(x_1\cdot (-1)^{a_1},\; x_2\cdot (-1)^{a_1 + a_2},\; \dots,\; x_k\cdot (-1)^{a_1 + a_2 + \dots + a_k},\; x_{k+1}\cdot (-1)^{a_2 + a_3 + \dots + a_{k+1}},\; \dots,$$

$$\dots,\; x_{n-k+1}\cdot (-1)^{a_{n-2k+2} + \dots + a_{n-k+1}},\; \dots,\; x_{n-1}\cdot (-1)^{a_{n-k} + a_{n-k+1}},\; x_n\cdot (-1)^{a_{n-k+1}}\Big).$$

Từ các lập luận trên dễ thấy: nếu đặt tương ứng mỗi bộ $(t_1, t_2, \dots, t_n) \in T$ với bộ có thứ tự $(a_1, a_2, \dots, a_{n-k+1})$ thỏa mãn 1), 2) sao cho sau khi thực hiện phương án $(a_1, a_2, \dots, a_{n-k+1})$ đối với $(t_1, t_2, \dots, t_n)$ ta được bộ $(1, 1, \dots, 1)$, thì tương ứng đó xác lập một song ánh từ tập $T$ đến tập $A$ gồm tất cả các bộ có thứ tự $(a_1, a_2, \dots, a_{n-k+1})$ thỏa mãn $a_i \in \{0; 1\}$, $\forall i = \overline{1, n - k + 1}$.

Do vậy: $\operatorname{Card} T = \operatorname{Card} A = 2^{n-k+1}$.

**Nhận xét:** Tòa soạn đã nhận được lời giải của 4 bạn (Nguyễn Thái Hà, Nguyễn Tuấn Hải, Phạm Lê Hùng và Nguyễn Xuân Thắng); lời giải của các bạn đều đúng, tuy hoặc quá rườm rà, thiếu sáng sủa hoặc quá vắn tắt, thiếu chính xác.

*NGUYỄN KHẮC MINH*

---

## Bài T8/200

*Cho $3$ vectơ tùy ý, mỗi vectơ có độ dài không vượt quá $1$. Chứng minh rằng có thể tìm được trong chúng $2$ vectơ sao cho vectơ tổng hoặc vectơ hiệu của hai vectơ này có độ dài không vượt quá $1$.*

**Lời giải** *(dựa theo Nguyễn Thái Hà – 10M Marie Curie, Hà Nội)*:

Dễ dàng thấy với ba vectơ đôi một vuông góc (trong không gian) thì bài toán là sai, do đó cần sửa lại thành: *"Cho $3$ vectơ trên mặt phẳng sao cho mỗi vectơ có độ dài..."*.

Ta xét $6$ vectơ gồm $3$ vectơ đã cho và $3$ vectơ đối của chúng. Lấy điểm $O$ trên mặt phẳng làm gốc để dựng $6$ vectơ bằng $6$ vectơ đó. Xét hai vectơ (gọi là $\overrightarrow{OA}, \overrightarrow{OB}$) trong $6$ vectơ này sao cho $\widehat{AOB}$ là bé nhất.

- Nếu $\widehat{AOB} = 0^\circ$ thì hoặc $|\overrightarrow{OA} + \overrightarrow{OB}|$ hoặc $|\overrightarrow{OA} - \overrightarrow{OB}|$ bằng $|OA - OB| \le 1$ và ta có đpcm.
- Nếu $\widehat{AOB} > 0^\circ$, ta có $\widehat{AOB} \le \dfrac{360^\circ}{6} = 60^\circ$. Từ quan hệ giữa cạnh với góc trong $\triangle OAB$, ta có $AB \le \max\{OA, OB\} \le 1$ hay $|\overrightarrow{OB} - \overrightarrow{OA}| \le 1$.

Mà $\overrightarrow{OB} - \overrightarrow{OA}$ hoặc $\overrightarrow{OA} - \overrightarrow{OB}$ chính là hiệu hoặc tổng của $2$ trong $3$ vectơ đã cho, và ta có đpcm.

**Nhận xét:**
1. Có khoảng 10 bạn cũng nêu nhận xét như trên rồi mới giải bài toán sau khi đã sửa lại. Riêng bạn Trần Xuân Vinh (11A, PTTH Hà Nam, Nam Hà) thì chứng minh rằng bài toán là sai mà không sửa lại để chứng minh như trên.
2. Các bạn đều giải đúng nhưng diễn đạt còn chưa ngắn gọn. Các bài giải tốt gồm Nguyễn Hoành, Đỗ Hồ Nga, Nguyễn Vũ Hưng, Vũ Thị Bích Hà, Nguyễn Sinh Chương.

*ĐẶNG VIỄN*

---

## Bài T9/200

*Cho tam giác $ABC$ có đường tròn ngoại tiếp $K$ tâm $O$, bán kính $R$, đường tròn nội tiếp tâm $I$, bán kính $r$. Một đường tròn $k_0$ khác, tiếp xúc với hai cạnh $CA, CB$ lần lượt tại $D, E$ và tiếp xúc trong với đường tròn $K$. Chứng minh rằng tâm đường tròn nội tiếp $I$ là trung điểm của $DE$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/204/figures/fig-t9-200.svg' | relative_url }}" alt="Hình vẽ bài T9/200: Đường tròn tiếp xúc CA, CB và tiếp xúc trong với đường tròn ngoại tiếp">
  <figcaption>Hình vẽ bài T9/200</figcaption>
</figure>

**Lời giải:**

Gọi $J, R_0$ lần lượt là tâm và bán kính đường tròn $k_0$ và $F$ là tiếp điểm của $k_0$ với $K$; $P, Q$ lần lượt là giao điểm thứ hai của các tia $FD, FE$ với đường tròn $(O)$. Ta có $F, J, O$ thẳng hàng và phép vị tự

$$H_{F}^{\frac{R}{R_0}} : J \to O,\; D \to P,\; E \to Q;\qquad JE \to OQ,\; JD \to OP,\; DE \to PQ.$$

Do đó $OP \parallel JD$, $OQ \parallel JE$, $PQ \parallel DE$.

Mà $JD \perp AC$, $JE \perp BC$ nên $OP \perp AC$, $OQ \perp BC$, hay $P, Q$ lần lượt là điểm chính giữa của các cung $\wideparen{AC}, \wideparen{BC}$, hay $BP, AQ$ là phân giác của các góc tương ứng $\widehat{CBA}, \widehat{CAB}$ $(1)$.

Gọi $I'$ là giao điểm của $AQ$ với $DE$, ta có $\widehat{DI'A} = \widehat{Q_1}$ (đồng vị), $\widehat{Q_1} = \widehat{F_1}$ (cùng bằng $\frac{1}{2}\operatorname{sđ}\wideparen{AP}$), suy ra $\widehat{DI'A} = \widehat{F_1}$ và tứ giác $ADI'F$ nội tiếp. Hơn nữa, tứ giác $ACBF$ cũng nội tiếp, nên ta có

$$\widehat{EI'F} = 180^\circ - \widehat{DI'F} = \widehat{DAF} = 180^\circ - \widehat{FBE} \qquad (2)$$

Gọi $I''$ là giao điểm của $BP$ với $DE$, một cách tương tự ta cũng có

$$\widehat{EI''F} = 180^\circ - \widehat{FBE} \qquad (3)$$

Kết hợp $(3)$ với $(2)$, ta có $\widehat{EI'F} = \widehat{EI''F}$. Như vậy $I', I''$ cùng nằm trên đoạn $DE$ ($\ne E$) và cùng nhìn $FE$ dưới một góc như nhau nên $I'' = I'$, hay $AQ, BP$ cắt nhau tại $1$ điểm trên $DE$. Kết hợp với $(1)$, ta có tâm đường tròn nội tiếp $\triangle ABC$ nằm trên $DE$. Hơn nữa nó nằm trên phân giác góc $C$, và ta lại có $CE = CD$ nên phân giác đó cũng là đường trung tuyến và qua trung điểm $I$ của $DE$. Ta có đpcm.

**Nhận xét:** Có 57 bài giải, tất cả đều giải đúng; lời giải tốt gồm Phạm Huy Tùng, Hồ Sỹ Hiển, Tô Đông Vũ, Nguyễn Thái Hà.

*ĐẶNG VIỄN*

---

## Bài T10/200

*Cho tứ diện $ABCD$ có các cạnh đối diện bằng nhau: $BC = DA$, $CA = DB$, $AB = DC$. $M$ là một điểm bất kì trong không gian. Chứng minh rằng bình phương khoảng cách từ $M$ đến một trong các đỉnh của tứ diện không lớn hơn tổng bình phương khoảng cách từ $M$ đến ba đỉnh còn lại.*

**Lời giải:**

Trước hết, ta chứng minh rằng: trong một tứ diện gần đều (tứ diện có tất cả các mặt bằng nhau và do đó, các cạnh đối diện bằng nhau) trọng tâm $G$ của tứ diện trùng với tâm $O$ của mặt cầu ngoại tiếp.

Thật vậy, dễ thấy rằng mỗi đường trung tuyến kép (đoạn thẳng nối trung điểm của một cặp cạnh đối diện) của tứ diện gần đều là đường trung trực chung của cặp cạnh đối diện tương ứng. Bởi vậy, các mặt phẳng trung trực của $6$ cạnh của tứ diện đồng quy tại trọng tâm $G$ của tứ diện. Điều đó có nghĩa là, ở tứ diện này, trọng tâm $G$ của tứ diện trùng với tâm $O$ mặt cầu ngoại tiếp tứ diện:

$$\overrightarrow{OA} + \overrightarrow{OB} + \overrightarrow{OC} + \overrightarrow{OD} = \overrightarrow{0} \qquad (1)$$

Sau nữa, ta chứng minh bất đẳng thức:

$$MA^2 + MB^2 + MC^2 - MD^2 \ge 0 \quad (\forall M) \qquad (2)$$

và ba bất đẳng thức tương tự.

Thật vậy, ta có $OA = OB = OC = OD = R$, nên

$$\begin{aligned}
MA^2 + MB^2 + MC^2 - MD^2 &= \overrightarrow{MA}^2 + \overrightarrow{MB}^2 + \overrightarrow{MC}^2 - \overrightarrow{MD}^2 \\
&= (\overrightarrow{OA} - \overrightarrow{OM})^2 + (\overrightarrow{OB} - \overrightarrow{OM})^2 + (\overrightarrow{OC} - \overrightarrow{OM})^2 - (\overrightarrow{OD} - \overrightarrow{OM})^2 \\
&= 2R^2 + 2OM^2 - 2(\overrightarrow{OA} + \overrightarrow{OB} + \overrightarrow{OC} - \overrightarrow{OD})\cdot\overrightarrow{OM} \\
&= 2(OM^2 + OD^2 + 2\overrightarrow{OM}\cdot\overrightarrow{OD}) \\
&= 2(\overrightarrow{OM} + \overrightarrow{OD})^2 \ge 0 \quad (\forall M).
\end{aligned}$$

Đẳng thức xảy ra khi và chỉ khi

$$MA^2 + MB^2 + MC^2 - MD^2 = 0 \iff \overrightarrow{OM} + \overrightarrow{OD} = \overrightarrow{0} \iff M = D' = X_O(D),$$

trong đó $D' = X_O(D)$ là điểm xuyên tâm đối của $D$ trên mặt cầu $(ABCD)$.

**Nhận xét:** Có 40 bạn tham gia giải bài này; nhiều bạn có lời giải tốt (như Tô Đông Vũ, Trịnh Đăng Giang, Nguyễn Tuấn Hải, Nguyễn Vũ Hưng, Kiều Văn Ty, Lê Văn Thông, Nguyễn Quang Hải). Tuy nhiên nhiều bạn chứng minh chưa đầy đủ do vận dụng các phép toán vectơ chưa tốt hoặc chưa chỉ ra điều kiện xảy ra dấu bằng (có 9 bạn chưa đạt). Một vài bạn biết sử dụng hình hộp chữ nhật ngoại tiếp tứ diện gần đều để chứng minh $(1)$ và $(2)$ cũng tương đối đơn giản như Tô Đông Vũ.

*NGUYỄN ĐĂNG PHẤT*

---

## Bài L1/200

*Chùm tia tới kính lúp song song với trục chính sẽ hội tụ tại $F$ trên trục chính ($F$ là tiêu điểm ảnh của kính). Mắt người quan sát đặt tại $M$ trên trục chính ở trước $F$ một đoạn $a$ và điều chỉnh sao cho ảnh của vật phẳng nhỏ $AB$ mà mắt nhìn thấy ở cách mắt một khoảng $l$. Hãy chứng minh là độ bội giác thu được là:*

$$G = \frac{\text{Đ}}{f}\left(1 + \frac{a}{l}\right),$$

*trong đó $\text{Đ}$ là khoảng nhìn rõ ngắn nhất của mắt người quan sát và $f$ là tiêu cự của kính lúp. Suy ra có mấy trường hợp mà độ bội giác bằng $\dfrac{\text{Đ}}{f}$?*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/204/figures/fig-l1-200-de.svg' | relative_url }}" alt="Hình đề bài L1/200: Chùm tia tới kính lúp và vị trí vật AB, mắt M">
  <figcaption>Hình đề bài L1/200</figcaption>
</figure>

**Lời giải:**

Góc trông vật khi không dùng kính: $\alpha = \dfrac{AB}{\text{Đ}}$; góc trông ảnh của vật do kính tạo ra: $\alpha' = \dfrac{A'B'}{l}$.

$A'B'$ tương ứng với $OI = AB$ vì ta vẽ tia $BI \parallel$ trục chính. Hai tam giác $\triangle FOI \sim \triangle FA'B'$ cho:

$$\frac{A'B'}{OI} = \frac{FA'}{FO} \quad \text{hay} \quad \frac{A'B'}{AB} = \frac{l + a}{f}.$$

Từ đó ta được

$$\alpha' = \frac{l + a}{lf} \cdot AB.$$

Độ bội giác thu được sẽ là:

$$G = \frac{\alpha'}{\alpha} = \frac{\text{Đ}}{f}\left(1 + \frac{a}{l}\right).$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/204/figures/fig-l1-200-giai.svg' | relative_url }}" alt="Hình lời giải bài L1/200: Dựng ảnh A'B' và góc trông ảnh alpha'">
  <figcaption>Hình lời giải bài L1/200</figcaption>
</figure>

Có hai trường hợp mà độ bội giác bằng $\dfrac{\text{Đ}}{f}$ là khi $a = 0$ (mắt đặt tại tiêu điểm $F$) và khi $l = \infty$ (ngắm chừng ở vô cực).

**Nhận xét:** Có 16 em gửi bài giải, trong đó có 5 em có lời giải tốt là Bùi Đức Thắng (Cần Thơ), Nguyễn Thanh Hải (Quảng Bình), Trần Hồng Quang (Vĩnh Phú), Nguyễn Đức Kế (Hà Tĩnh) và Vũ Thị Bích Hà (Thái Bình).

*OK*

---

## Bài L2/200

*Cho mạch điện như hình vẽ: $R_1 = R_2 = R_3 = R_4 = R$; $R_5 = R_6 = 3R$; $R_7 = 5R$. Bỏ qua điện trở của dây nối, khóa $K$ và ampe kế. Khi $K$ mở, ampe kế $A_1$ chỉ $2\text{ A}$. Hãy tính:*
1. *Số chỉ của các ampe kế $A_1$ và $A_2$ khi $K$ đóng.*
2. *Với $R = 21\,\Omega$, hãy tính $U_{AB}$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/204/figures/fig-l2-200.svg' | relative_url }}" alt="Mạch điện bài L2/200">
  <figcaption>Sơ đồ mạch điện bài L2/200</figcaption>
</figure>

**Lời giải:**

1) **Khi $K$ mở**, sơ đồ mắc điện trở:

$$\big[(R_2 \parallel R_3) + R_1 + R_4 + R_6\big] \parallel R_7.$$

Suy ra $R_{AB} = \dfrac{55}{21}R$. Số chỉ của ampe kế $A_1$ là

$$I = \frac{U_{AB}}{R_{AB}} = \frac{21 U_{AB}}{55 R}.$$

Theo đề bài $I = 2\text{ A}$, suy ra $\dfrac{U_{AB}}{R} = \dfrac{110}{21}$.

**Khi $K$ đóng**, $V_C = V_E$, do đó sơ đồ mắc điện trở:

$$\Big[\big\{\big[(R_2 \parallel R_3) + R_4\big] \parallel R_5\big\} + R_6 + R_1\Big] \parallel R_7.$$

Suy ra $R_{AB} = \dfrac{5}{2}R$ và từ đó

$$I_{AB} = \frac{U_{AB}}{R_{AB}} = \frac{44}{21}\text{ A}.$$

Số chỉ của ampe kế $A_1$ là $I_{A_1} = I_{AB} = \dfrac{44}{21}\text{ A}$.

Từ hình vẽ:

$$I_7 = \frac{U_{AB}}{R_7} = \frac{22}{21}\text{ A} \Rightarrow I_1 = I_{AB} - I_7 = \frac{22}{21}\text{ A};$$

$$I_4 = I_1 \cdot \frac{R_{2345}}{R_{234}} = \frac{44}{63}\text{ A} \Rightarrow I_2 = I_3 = \frac{I_4}{2} = \frac{22}{63}\text{ A}$$

$$\Rightarrow I_{A_2} = I_1 - I_2 = \frac{44}{63}\text{ A}.$$

Ampe kế $A_2$ chỉ $\dfrac{44}{63}\text{ A}$.

2) Khi $R = 21\,\Omega$, ta có:

$$\frac{U_{AB}}{R} = \frac{110}{21} \Rightarrow U_{AB} = 110\text{ V}.$$

**Nhận xét:** Có 91 em đã gửi bài giải, trong đó có 55 em có lời giải đúng; đặc biệt có nhiều em ở Huế, Nghệ An, Thái Bình, Quảng Trị, Hà Bắc, Hà Nội, Nam Hà, Hải Hưng trình bày rất tốt (như Lê Thanh Minh, Nguyễn Quang Tường, Lê Hồng Nam, Nguyễn Văn Lâm, Lê Việt Hùng, Nguyễn Đức Phương...).

*MT*
