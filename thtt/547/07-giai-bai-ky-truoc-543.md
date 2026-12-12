---
layout: thtt_article
title: "Giải bài kỳ trước (Số 543)"
slug: "07-giai-bai-ky-truoc-543"
section: "Giải bài kỳ trước"
author: "Nhiều tác giả"
issue: 547
month: 1
year: 2023
magazine_pages: "25–33"
pages: "25–33"
lang: vi
permalink: /thtt/547/07-giai-bai-ky-truoc-543/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/547/photos/sec-giai-bai-ky-truoc.webp' | relative_url }}" alt="Chuyên mục Giải bài kỳ trước">
</figure>

## Các lớp THCS

### Bài T1/543
*Tính $S = \dfrac{1}{2!} + \dfrac{2}{3!} + \dfrac{3}{4!} + \cdots + \dfrac{2020}{2021!} + \dfrac{2022}{2022!}$ với $n! = 1\cdot 2\cdot 3 \cdots n$.*

**Lời giải.** Với mỗi số nguyên dương $n$ ta có $(n + 1)! = (n!)(n + 1)$. Từ đó:
$$\frac{n}{(n + 1)!} = \frac{n + 1 - 1}{(n + 1)!} = \frac{n + 1}{(n + 1)!} - \frac{1}{(n + 1)!} = \frac{1}{n!} - \frac{1}{(n + 1)!}.$$
Cho số nguyên dương $n$ lấy các giá trị nguyên liên tiếp từ $1$ đến $2020$ có:
$$S = \frac{1}{2!} + \frac{2}{3!} + \frac{3}{4!} + \cdots + \frac{2020}{2021!} + \frac{2022}{2022!} = \frac{1}{1!} - \frac{1}{2!} + \frac{1}{2!} - \frac{1}{3!} + \cdots + \frac{1}{2020!} - \frac{1}{2021!} + \frac{1}{2021!} = 1.$$

*Nhận xét:* Có 6 bạn gửi lời giải đúng (tiêu biểu từ Nghệ An, Hà Tĩnh, Quảng Ngãi, TP. Hồ Chí Minh). — **Nguyễn Việt Hải**

### Bài T2/543
*Cho hai đa thức $f(x) = ax^2 + bx + c$ và $g(x) = (c - b)x^2 + (c - a)x + a + b$, trong đó $a, b, c$ là các số nguyên và $b \ne c$. Biết rằng $f(x)$ và $g(x)$ có một nghiệm chung. Chứng minh rằng $a + b + 2009c$ chia hết cho $3$.*

**Lời giải.** Ta có:
$$f(x) - g(x) = (a + b - c)x^2 + (a + b - c)x - (a + b - c) = (a + b - c)(x^2 + x - 1).$$

Xét $2$ trường hợp:
1) Nếu $a + b - c = 0$ thì $a + b + 2009c = 2010c$ chia hết cho $3$.
2) Nếu $a + b - c \ne 0$ thì nghiệm chung $x_0$ của $f(x)$ và $g(x)$ là nghiệm của $x^2 + x - 1 = 0$ là số vô tỷ. Chia $f(x)$ cho $x^2 + x - 1$ ta được thương là $q$ và dư là $mx + n$. Thay $x_0$ vào $f(x) = (x^2 + x - 1)q + (mx + n)$ ta có $0 = (x_0^2 + x_0 - 1)q + (mx_0 + n) = mx_0 + n$. Do $x_0$ là số vô tỷ ta có $m = n = 0$. Vậy $f(x) = (x^2 + x - 1)q$. Vì $f(x) = ax^2 + bx + c$ cho nên $a = b = -c$. Khi đó $a + b + 2009c = 2007c$ là bội của $3$.

*Nhận xét:* Chỉ có bạn Lê Tuấn Hiệp (7C, THCS Đoàn Thị Điểm, Yên Mỹ, Hưng Yên) có lời giải đúng. — **Vũ Đình Hòa**

### Bài T3/543
*Giải hệ*
$$\begin{cases} 8x^4 = y(16 + 3x^4) & (1) \\ 8y^4 = z(16 + 3y^4) & (2) \\ 8z^4 = x(16 + 3z^4) & (3). \end{cases}$$

**Lời giải.** Từ hệ suy ra $x, y, z \ge 0$. Dễ thấy nếu một trong ba số $x, y, z$ bằng $0$ thì hai số còn lại cũng bằng $0$. Nhận thấy $(x, y, z) = (0, 0, 0)$ thỏa mãn hệ.

Ta xét trường hợp $x, y, z > 0$. Áp dụng bất đẳng thức Cauchy cho bốn số dương, ta có:
$$16 + 3x^4 = 16 + x^4 + x^4 + x^4 \ge 4\sqrt[4]{16\cdot x^4\cdot x^4\cdot x^4} = 8x^3.$$
Do đó từ (1) ta có $8x^4 = y(16 + 3x^4) \ge y\cdot 8x^3 \Rightarrow x \ge y$. Dấu đẳng thức xảy ra khi và chỉ khi $x^4 = 16 \Leftrightarrow x = 2$.

Tương tự: (2) $\Rightarrow y \ge z$; (3) $\Rightarrow z \ge x$. Nghĩa là $x \ge y \ge z \ge x$. Suy ra $x = y = z = 2$, thỏa mãn hệ. Vậy hệ đã cho có tập nghiệm là $(x, y, z) \in \{(0, 0, 0); (2, 2, 2)\}$.

*Nhận xét:* Có thể giải bằng cách đặt $a = \dfrac{2}{x},\ b = \dfrac{2}{y},\ c = \dfrac{2}{z}$ đưa về hệ $a^4 + 3 = 4b,\ b^4 + 3 = 4c,\ c^4 + 3 = 4a$, suy ra $a = b = c = 1$ và $x = y = z = 2$. Nhiều bạn gửi lời giải tốt (Nghệ An, Hà Tĩnh, Bình Định, Phú Thọ, TP. HCM, Sơn La, Thanh Hóa). — **Nguyễn Anh Dũng**

### Bài T4/543
*Cho đường tròn $(O; R)$, đường kính $BC$. $A$ là điểm di động trên $(O)$ không trùng với $B, C$. Gọi $H$ là hình chiếu của $A$ trên $BC$, $E$ là trung điểm của $AH$. Đường thẳng qua $H$ và vuông góc với $CE$ cắt đường thẳng $BA$ tại $D$. Chứng minh $CD$ có độ dài không đổi.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/547/figures/fig-07-t4.svg' | relative_url }}" alt="Hình vẽ lời giải Bài T4/543">
</figure>

*Cách 1.* Gọi $F$ là trung điểm của $BH$. Vì $EF$ là đường trung bình của tam giác $AHB$ nên $EF \parallel AB$, suy ra $EF \perp AC$. Tam giác $AFC$ có $FE \perp AC,\ AE \perp CF$ nên $E$ là trực tâm, do đó $CE \perp AF$. Mà $CE \perp DH$ nên $AF \parallel DH$.

Tam giác $DBH$ có $F$ là trung điểm của $BH,\ FA \parallel DH$ nên $FA$ là đường trung bình, do đó $A$ là trung điểm của $BD$. Tam giác $BCD$ có $CA$ là trung tuyến đồng thời là đường cao nên $\triangle BCD$ cân tại $C$, do đó $CD = CB = 2R$ có độ dài không đổi.

*Cách 2.* Gọi $K$ là giao điểm của $HD$ và $CE$. Tứ giác $CKAD$ có $\widehat{CKD} = \widehat{CAD} = 90^\circ$ nên $CKAD$ là tứ giác nội tiếp, ta có $\widehat{ADK} = \widehat{ACK}$. Từ đó suy ra $\triangle DHB \sim \triangle CEA$ (g.g), ta có $\dfrac{DB}{CA} = \dfrac{BH}{AE}$ (1). Lại có $\triangle AHB \sim \triangle CAB$ (g.g), suy ra $\dfrac{BH}{AH} = \dfrac{AB}{AC}$ (2). Từ (1) và (2) suy ra $\dfrac{DB}{2CA} = \dfrac{AB}{AC}$, do đó $DB = 2AB$. Vậy $A$ là trung điểm của $BD$, suy ra $\triangle BCD$ cân tại $C$, do đó $CD = CB = 2R$ (không đổi).

*Nhận xét:* Bài toán có nhiều cách giải; 6 bạn từ Bình Định, Nghệ An, Phú Thọ, Sơn La, Thanh Hóa có lời giải tốt. — **Nguyễn Thanh Hồng**

### Bài T5/543
*Cho $x, y$ là các số thực thỏa mãn $27x^3 + 216y^3 = 16$. Tìm giá trị lớn nhất của biểu thức*
$$A = \frac{(x + 2y + 1)^3}{3(x^2 + y^2) - 2(2x + y) + 3}.$$

**Lời giải.** Áp dụng BĐT Cauchy, ta có:
$$27x^3 + 8 + 8 \ge 3\sqrt[3]{27x^3\cdot 8\cdot 8} = 36x;\qquad 216y^3 + 8 + 8 \ge 3\sqrt[3]{216y^3\cdot 8\cdot 8} = 72y.$$
Suy ra $16 + 32 = 27x^3 + 216y^3 + 32 \ge 36x + 72y$. Do đó
$$x + 2y \le \frac{4}{3} \quad (*) \Leftrightarrow (x + 2y + 1)^3 \le \left(\frac{4}{3} + 1\right)^3 = \frac{343}{27}.$$

Lại có:
$$3(x^2 + y^2) - 2(2x + y) + 3 = 3\left(x - \frac{2}{3}\right)^2 + 3\left(y - \frac{1}{3}\right)^2 + \frac{4}{3} \ge \frac{4}{3} \quad (**).$$

Do đó $A \le \dfrac{343}{27} : \dfrac{4}{3} = \dfrac{343}{36}$; dấu bằng xảy ra khi và chỉ khi $x = \dfrac{2}{3},\ y = \dfrac{1}{3}$. Vậy $A$ có giá trị lớn nhất bằng $\dfrac{343}{36}$ khi $x = \dfrac{2}{3};\ y = \dfrac{1}{3}$.

*Nhận xét:* Đa số các bạn gửi bài đều cho lời giải đúng (tiêu biểu từ Phú Thọ, Sơn La, Nghệ An). — **Phạm Thị Bạch Ngọc**

## Các lớp THPT

### Bài T6/543
*Tìm số nguyên tố $p$ để tổng $A = 7^p + 9p^6$ là số chính phương.*

**Lời giải.** Theo giả thiết ta có $A = 7^p + 9p^6 = a^2,\ a \in \mathbb{N}^* \Rightarrow 7^p = (a - 3p^3)(a + 3p^3)$
$$\Rightarrow \begin{cases} a - 3p^3 = 7^u \\ a + 3p^3 = 7^v, \end{cases} \text{ với } u, v \in \mathbb{N},\ u < v,\ u + v = p \Rightarrow 6p^3 = 7^u(7^{v - u} - 1) \quad (1).$$

- Nếu $u = 0$ thì $v = p$. Từ (1) ta được $6p^3 = 7^p - 1$. Theo định lý Fermat nhỏ ta có $7^p \equiv 7 \pmod{p} \Rightarrow 7^p - 1 \equiv 6 \pmod{p}$. Mà $6p^3 \equiv 0 \pmod{p}$, suy ra $6 \equiv 0 \pmod{p} \Rightarrow p = 2$ hoặc $p = 3$.
  - Với $p = 2$: $A = 7^2 + 9\cdot 2^6 = 625 = 25^2$ (thỏa mãn).
  - Với $p = 3$: $A = 7^3 + 9\cdot 3^6 = 6904$ không là số chính phương.
- Xét $u \ge 1$ thì $7^u \ge 7$. Từ (1) ta có $7^u \mid 6p^3$, mà $(7^u, 6) = 1$ nên $7^u \mid p^3$. Vì $p$ là số nguyên tố nên $p = 7$. Thử lại $p = 7$: $A = 7^7 + 9\cdot 7^6 = 7^6\cdot 16 = (7^3\cdot 4)^2$ (thỏa mãn).

*Kết luận:* $p = 2,\ p = 7$ là các số nguyên tố cần tìm.

*Nhận xét:* Có nhiều bạn tham gia giải tốt bài này (Hưng Yên, Hà Tĩnh, Quảng Bình, Thanh Hóa, Quảng Nam, Nghệ An, Hà Nội, Đà Nẵng). — **Trần Hữu Nam**

### Bài T7/543
*Cho $x, y, z$ là ba số thực dương. Xét hình chữ nhật $ABCD$ có điểm $P$ nằm trong miền trong thỏa mãn $PA = x,\ PB = y,\ PC = z$. Hỏi diện tích lớn nhất của hình chữ nhật $ABCD$ là bao nhiêu?*

**Lời giải.** Ta sẽ chứng minh diện tích lớn nhất của hình chữ nhật bằng $xz + y\sqrt{x^2 + z^2 - y^2}$.

Đặt $PD = w$. Xét hệ trục tọa độ có gốc $P(0; 0)$ và các điểm $A(r; q),\ B(r; -s),\ C(-t; -s),\ D(-t; q)$ với $q, r, s, t$ là các số thực dương.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/547/figures/fig-07-t7.svg' | relative_url }}" alt="Hình vẽ hệ trục tọa độ lời giải Bài T7/543">
</figure>

Khi đó $x^2 = q^2 + r^2;\ y^2 = r^2 + s^2;\ z^2 = s^2 + t^2;\ w^2 = t^2 + q^2$. Suy ra $x^2 + z^2 = y^2 + w^2 = \alpha^2$, ở đây $w$ và $\alpha$ được hoàn toàn xác định theo $x, y, z$.

Ta có diện tích hình chữ nhật $ABCD$ là $S = (q + s)(t + r) = (qr + st) + (qt + sr)$. Theo BĐT Bunyakovsky ta có:
$$(qt + sr)^2 \le (q^2 + r^2)(t^2 + s^2);\qquad (qr + st)^2 \le (r^2 + s^2)(q^2 + t^2).$$
Đẳng thức xảy ra khi $qs = rt$. Do đó:
$$S \le \sqrt{(q^2 + r^2)(t^2 + s^2)} + \sqrt{(r^2 + s^2)(q^2 + t^2)} = xz + yw = xz + y\sqrt{x^2 + z^2 - y^2}.$$
Hơn nữa, bằng cách đặt $q = \dfrac{wx}{\alpha},\ r = \dfrac{xy}{\alpha},\ s = \dfrac{yz}{\alpha},\ t = \dfrac{zw}{\alpha}$ thì hình chữ nhật thu được có diện tích lớn nhất.

*Nhận xét:* Bạn Lê Tuấn Nghĩa (10 Toán 1, THPT chuyên Hưng Yên) có lời giải đúng. — **Như Hoàng**

### Bài T8/543
*Trong mặt phẳng $(\alpha)$ cho trước lấy ba điểm $A, B, C$ cố định sao cho tam giác $ABC$ đều cạnh $a$. Trong không gian lấy điểm $S$ thay đổi không thuộc mặt phẳng $(\alpha)$ sao cho khoảng cách từ $A$ đến mặt phẳng $(SBC)$ bằng khoảng cách giữa hai đường thẳng $SA$ và $BC$, $SA = a$. Chứng minh điểm $S$ luôn di động trên một đường tròn cố định.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/547/figures/fig-07-t8.svg' | relative_url }}" alt="Hình vẽ không gian lời giải Bài T8/543">
</figure>

Dựng hình bình hành $ABCD$. Gọi $H$ là hình chiếu vuông góc của $S$ trên mặt phẳng $(\alpha)$ và $I$ là trung điểm của cạnh $BC$ thì $AI \perp BC$. Qua $SH$ dựng mặt phẳng vuông góc với đường thẳng $BC$ cắt các đường thẳng $BC, AD$ lần lượt tại $M, N$. Dựng các đường cao $MP, NK$ của tam giác $SMN$.

Trong mặt phẳng $(ABC)$ thì từ $MN \perp BC,\ AI \perp BC \Rightarrow MN \parallel AI$ và $MN = AI = \dfrac{a\sqrt{3} }{2}$.

Ta thấy $BC \perp (SMN) \Rightarrow BC \perp NK$, kết hợp với $NK \perp SM$ suy ra $NK \perp (SBC)$. Vì $AD \parallel (SBC) \Rightarrow d(A, (SBC)) = d(N, (SBC)) = NK$. Mặt khác do $AD \perp (SMN) \Rightarrow AD \perp MP$, mà $MP \perp SN$ nên $MP \perp (SAD)$. Vì $BC \parallel (SAD) \Rightarrow d(SA, BC) = d(BC, (SAD)) = d(M, (SAD)) = MP$.

Từ giả thiết $d(A, (SBC)) = d(SA, BC)$ suy ra $MP = NK \Rightarrow \triangle SMN$ cân tại $S \Rightarrow H$ là trung điểm của đoạn thẳng $MN$. Gọi $O$ là trung điểm đoạn thẳng $AI$. Khi đó $\begin{cases} AI \perp OH \\ AI \perp SH \end{cases} \Rightarrow AI \perp (SOH) \Rightarrow (SOH)$ là mặt phẳng trung trực của đoạn thẳng $AI$. Vì $AI$ cố định nên mặt phẳng $(SOH)$ cố định.

Xét tam giác $OSA$ vuông tại $O$ có:
$$SO = \sqrt{SA^2 - AO^2} = \sqrt{a^2 - \left(\frac{a\sqrt{3} }{4}\right)^2} = \frac{a\sqrt{13} }{4}.$$
Từ đó trong mặt phẳng $(SOH)$ điểm $S$ luôn chuyển động trên đường tròn tâm $O$ cố định, bán kính $R = \dfrac{a\sqrt{13} }{4}$ (không đổi).

*Nhận xét:* Chỉ có bạn Nguyễn Hữu Trí (11A1, THPT Số 2 Phù Cát, Bình Định) gửi lời giải đúng. — **Hồ Quang Vinh**

### Bài T9/543
*Cho các số $x, y, z$ dương thỏa mãn $xyz = 1$. Tìm giá trị lớn nhất của biểu thức*
$$P = \frac{1}{2x^2 + y^2 + z(x^2 + y^2 + z)} + \frac{1}{2y^2 + z^2 + x(y^2 + z^2 + x)} + \frac{1}{2z^2 + x^2 + y(z^2 + x^2 + y)}.$$

**Lời giải** *(Của bạn Tiết Trọng Khiêm)*. Vì $x^2 + y^2 \ge 2xy$ nên $z(x^2 + y^2) \ge 2xyz = 2$. Vì $1 + z^2 \ge 2z;\ 1 + y^2 \ge 2y$ nên:
$$\frac{1}{2x^2 + y^2 + z(x^2 + y^2 + z)} = \frac{1}{2x^2 + y^2 + z^2 + z(x^2 + y^2)} \le \frac{1}{2x^2 + (1 + y^2) + (1 + z^2)} \le \frac{1}{2x^2 + 2y + 2z}.$$
Tương tự cho hai phân thức còn lại, suy ra:
$$P \le \frac{1}{2}\left(\frac{1}{x^2 + y + z} + \frac{1}{y^2 + x + z} + \frac{1}{z^2 + y + x}\right).$$

Ta có $\dfrac{1}{x^2 + y + z} \le \dfrac{1 + y + z}{(x + y + z)^2}$ (1). Thật vậy, $(1) \Leftrightarrow (x + y + z)^2 \le (1 + y + z)(x^2 + y + z) \Leftrightarrow (y + z)(x - 1)^2 \ge 0$ (luôn đúng). Tương tự cho hai phân thức còn lại, chứng tỏ:
$$P \le \frac{1}{2}\cdot\frac{3 + 2(x + y + z)}{(x + y + z)^2}.$$

Ta lại có:
$$(x + y + z)^2 = x^2 + y^2 + z^2 + 2(xy + yz + zx) \ge x^2 + y^2 + z^2 + 6 = (x^2 + 1) + (y^2 + 1) + (z^2 + 1) + 3 \ge 2(x + y + z) + 3.$$
Suy ra $P \le \dfrac{3 + 2(x + y + z)}{2[3 + 2(x + y + z)]} = \dfrac{1}{2}$. Vậy giá trị lớn nhất của $P = \dfrac{1}{2}$ khi $x = y = z = 1$.

*Nhận xét:* Nhiều bạn gửi bài giải đúng từ Bình Định, Đà Nẵng, Gia Lai, Hà Nội, Hà Tĩnh, Hưng Yên, Lâm Đồng, Nghệ An, Quảng Bình, Quảng Nam, Sóc Trăng, Sơn La, Thanh Hóa, Thừa Thiên Huế; cách giải của bạn Tiết Trọng Khiêm (11A2, THPT chuyên Nguyễn Thị Minh Khai, Sóc Trăng) gọn hơn cả. — **Tạ Duy Phượng**

## Tiến tới Olympic Toán

### Bài T10/543
*Tìm tất cả các đa thức $f$ với hệ số nguyên thỏa mãn: Với mỗi số nguyên tố $p$ và mọi $u, v \in \mathbb{N}$ tùy ý, sao cho $p \mid uv - 1$ thì $p \mid f(u)f(v) - 1$.*

**Lời giải** *(Dựa trên lời giải của bạn Nguyễn Trần Hoàng, 12T, THPT chuyên Võ Nguyên Giáp, Quảng Bình)*.
Nếu $f$ là đa thức bậc $0$ ta dễ thấy $f(x) = 1$ và $f(x) = -1$ là các đa thức thỏa mãn điều kiện bài toán.

Giả sử $f$ là đa thức bậc $n > 0$: $f(x) = a_nx^n + a_{n-1}x^{n-1} + \cdots + a_1x + a_0$. Xét đa thức $g(x) = a_0x^n + a_1x^{n-1} + \cdots + a_{n-1}x + a_n$.

Cố định $u \in \mathbb{N}$, lấy số nguyên tố $p > u$. Khi đó vì $(u, p) = 1$ nên tồn tại $v \in \mathbb{N}$ sao cho $uv \equiv 1 \pmod{p}$. Theo giả thiết suy ra $f(u)f(v) \equiv 1 \pmod{p}$. Theo modulo $p$ ta có:
$$u^n f(v) = a_n(uv)^n + a_{n-1}(uv)^{n-1}u + \cdots + a_1(uv)u^{n-1} + a_0u^n \equiv a_n + a_{n-1}u + \cdots + a_1u^{n-1} + a_0u^n = g(u).$$
Suy ra $f(u)g(u) \equiv f(u)f(v)u^n \equiv u^n \pmod{p}$. Vậy $f(u)g(u) - u^n$ chia hết cho $p$ với mỗi số nguyên tố $p > u$. Lấy $p > u$ và $p > |f(u)g(u) - u^n|$ thì ta phải có $f(u)g(u) = u^n$ với mọi $u \in \mathbb{N}$.

Thành thử $f(x)g(x) = x^n$ với mọi $x$. Vì $f(x)$ là đa thức bậc $n$ nên $g(x)$ phải là đa thức bậc $0$, tức là $a_{n-1} = \cdots = a_0 = 0,\ f(x) = a_nx^n,\ g(x) = a_n$. Từ đó $a_n = \pm 1$. Thử lại ta thấy các đa thức $f(x) = x^n$ và $f(x) = -x^n$ thỏa mãn điều kiện bài toán.

*Nhận xét:* Các bạn từ Thừa Thiên Huế, Quảng Bình, Bình Định, Hà Tĩnh, Lâm Đồng có lời giải tốt. — **Đặng Hùng Thắng**

### Bài T11/543
*Cho dãy số $a_n = \sin nq$, trong đó $n \in \mathbb{N},\ q \in \mathbb{R}$. Hỏi với giá trị nào của $q$ thì tồn tại $\lim\limits_{n \to \infty} a_n$?*

**Lời giải.** Ứng với mỗi $q = k\pi$ ($k \in \mathbb{Z}$) thì $a_n = 0,\ \forall n \in \mathbb{N}$ nên $\lim\limits_{n \to \infty} a_n = 0$.

Xét $q \ne k\pi$ ($k \in \mathbb{Z}$), tức $\sin q \ne 0$. Ta chứng minh không tồn tại $\lim\limits_{n \to \infty} a_n$. Thật vậy, giả sử tồn tại giới hạn $\lim\limits_{n \to \infty} a_n = a$ thì $-1 \le a \le 1$. Khi đó $\sin(n+1)q = \sin nq\cos q + \cos nq\sin q,\ \forall n \in \mathbb{N}$. Suy ra
$$\cos nq = \frac{\sin(n+1)q - \sin nq\cos q}{\sin q}, \quad \forall n \in \mathbb{N} \quad (1).$$
Chuyển qua giới hạn hai vế của (1), ta thu được:
$$b := \lim_{n \to \infty} \cos nq = a\cdot\frac{1 - \cos q}{\sin q} \quad (2).$$
Tương tự, từ $\cos(n+1)q = \cos nq\cos q - \sin nq\sin q$, chuyển qua giới hạn ta thu được:
$$b = b\cos q - a\sin q \Leftrightarrow a = -b\cdot\frac{1 - \cos q}{\sin q} \quad (3).$$
Từ (2) và (3) suy ra $a\left[1 + \left(\dfrac{1 - \cos q}{\sin q}\right)^2\right] = 0 \Leftrightarrow a = 0$, suy ra $b = 0$. Điều này vô lý vì $\sin^2 nq + \cos^2 nq = 1 \Rightarrow a^2 + b^2 = 1$.

*Kết luận:* Chỉ với những giá trị $q = k\pi$ ($k \in \mathbb{Z}$) thì tồn tại $\lim\limits_{n \to \infty} a_n$.

*Nhận xét:* Hai bạn Trần Minh Hoàng (Hà Tĩnh) và Nguyễn Huy Hoàng (Bình Định) gửi bài giải đến Tòa soạn. — **Nguyễn Văn Mậu**

### Bài T12/543
*Cho tam giác $ABC$ có trọng tâm $G$. $D, E, F$ theo thứ tự là hình chiếu của $G$ trên $BC, CA, AB$. Chứng minh rằng điểm Lemoine của tam giác $DEF$ nằm trên đường thẳng Euler của tam giác $ABC$.*

**Lời giải** *(Theo bạn Nguyễn Trần Hoàng, 12T2, THPT chuyên Võ Nguyên Giáp, Quảng Bình)*.
Kí hiệu $(UVW)$ là đường tròn ngoại tiếp tam giác $UVW$; $(UV)$ là đường tròn đường kính $UV$; $(U, 0)$ là đường tròn tâm $U$ bán kính bằng $0$; $S(UVW)$ là diện tích của tam giác $UVW$; $XYZ$ là đường thẳng đi qua ba điểm thẳng hàng $X, Y, Z$. Bỏ qua trường hợp đơn giản $AB = AC$.

Gọi $L$ là điểm Lemoine của tam giác $DEF$; $(O)$ là đường tròn ngoại tiếp tam giác $ABC$; $X, Y, Z$ theo thứ tự là giao điểm của $BC, CA, AB$ và tiếp tuyến tại $G$ của các đường tròn $(GBC), (GCA), (GAB)$; $X', Y', Z'$ theo thứ tự là trung điểm của $GX, GY, GZ$; $M, N, P$ theo thứ tự là giao điểm của $EF, FD, DE$ và các đường thẳng qua $G$ vuông góc với $AX, BY, CZ$; $B', C'$ theo thứ tự là giao điểm của $BG, CG$ và $AC, AB$; $U, V$ theo thứ tự là hình chiếu của $B, C$ trên $AC, AB$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/547/figures/fig-07-t12.svg' | relative_url }}" alt="Hình vẽ lời giải Bài T12/543">
</figure>

Chú ý rằng $G$ là trọng tâm của tam giác $ABC$, $XG$ tiếp xúc với $(GBC)$, $GB, GC$ theo thứ tự là đường kính của các đường tròn $(BGF), (CGE)$, ta có:
$$-\frac{\overline{ME} }{\overline{MF} } = \frac{ME}{MF} = \frac{2S(GME)}{2S(GMF)} = \frac{GM\cdot GE\sin\widehat{MGE} }{GM\cdot GF\sin\widehat{MGF} } = \frac{GE}{BU}\cdot\frac{CV}{GF}\cdot\frac{BU\sin\widehat{MGE} }{CV\sin\widehat{MGF} } = \frac{GB'}{BB'}\cdot\frac{CC'}{GC'}\cdot\frac{BU\sin\widehat{XAC} }{CV\sin\widehat{XAB} }$$
$$= \frac{1}{3}\cdot\frac{3}{1}\cdot\frac{BU\sin\widehat{XAC} }{CV\sin\widehat{XAB} } = \frac{AB^2}{AC^2}\cdot\frac{BU\cdot AC}{CV\cdot AB}\cdot\frac{AX\cdot AC\sin\widehat{XAC} }{AX\cdot AB\sin\widehat{XAB} } = \frac{AB^2}{AC^2}\cdot\frac{2S(ABC)}{2S(ABC)}\cdot\frac{2S(AXC)}{2S(AXB)} = \frac{AB^2}{AC^2}\cdot\frac{GC^2}{GB^2}$$
$$= \left(\frac{GC\sin C}{GB\sin B}\right)^2 = \frac{DE^2}{DF^2} \quad (\text{theo định lý sin}).$$

Do đó $DM$ là đường đối trung của tam giác $DEF$. Tương tự, $EN, FP$ cũng là đường đối trung của tam giác $DEF$. Vậy $DM, EN, FP$ đồng quy tại $L$.

Dễ thấy $P_{X/(G, 0)} = XG^2 = \overline{XB}\cdot\overline{XC} = P_{X/(O)}$. Tương tự $P_{Y/(G, 0)} = P_{Y/(O)};\ P_{Z/(G, 0)} = P_{Z/(O)}$. Vậy $X, Y, Z$ thẳng hàng và $XYZ \perp OG$ (1).

Dễ thấy $GM$ là trục đẳng phương của các đường tròn $(GA), (GX)$ và $EF$ là trục đẳng phương của các đường tròn $(GA), (DEF)$. Từ đó, chú ý rằng $M$ thuộc $EF$, suy ra $P_{L/(GX)} = P_{L/(DEF)}$. Tương tự $P_{L/(GY)} = P_{L/(DEF)};\ P_{L/(GZ)} = P_{L/(DEF)}$.

Chú ý rằng $P_{G/(GX)} = P_{G/(GY)} = P_{G/(GZ)} = 0$, suy ra $X'Y'Z' \perp GL$ (2). Từ (1) và (2), chú ý rằng $XYZ \parallel X'Y'Z'$, suy ra $L$ thuộc $OG$ (đpcm).

*Nhận xét:* Ngoài bạn Hoàng, các bạn từ Hà Tĩnh, Quảng Bình, Sóc Trăng có lời giải tốt. — **Nguyễn Minh Hà**

## Vật lí

### Bài L1/543
*Ba điểm $O, A, B$ cùng nằm trên một nửa đường thẳng xuất phát từ $O$. Tại $O$ đặt một nguồn điểm phát sóng âm đẳng hướng ra không gian, môi trường không hấp thụ âm. Mức cường độ âm tại $A$ là $60\text{ dB}$, tại $B$ là $40\text{ dB}$. Mức cường độ âm tại điểm $M$ trong đoạn $AB$ có $MB = 2MA$ là bao nhiêu?*

**Lời giải.** Ta có:
$$I_A = \frac{P}{4\pi R_A^2} \Leftrightarrow R_A = \frac{\alpha}{\sqrt{I_A} };\quad R_B = \frac{\alpha}{\sqrt{I_B} };\quad R_M = \frac{\alpha}{\sqrt{I_M} }.$$
Từ $MB = 2MA \Leftrightarrow R_B - R_M = 2(R_M - R_A) \Leftrightarrow 3R_M = 2R_A + R_B \Leftrightarrow \dfrac{3}{\sqrt{I_M} } = \dfrac{2}{\sqrt{I_A} } + \dfrac{1}{\sqrt{I_B} }\ (*)$.

Với $L_A = 60\text{ dB} \Rightarrow I_A = 10^{-6}\text{ W/m}^2$ và $L_B = 40\text{ dB} \Rightarrow I_B = 10^{-8}\text{ W/m}^2$:
$$\frac{3}{\sqrt{I_M} } = \frac{2}{\sqrt{10^{-6} } } + \frac{1}{\sqrt{10^{-8} } } \Leftrightarrow I_M = 6{,}25\cdot 10^{-8}\text{ W/m}^2 \Rightarrow L_M = 10\lg\frac{6{,}25\cdot 10^{-8} }{10^{-12} } \approx 48\text{ dB}.$$

*Nhận xét:* Rất tiếc không có bạn nào có lời giải đúng cho đề ra kì này. — **Đinh Thị Thái Quỳnh**

### Bài L2/543
*Đoạn mạch điện $AB$ mắc nối tiếp theo thứ tự lần lượt gồm cuộn dây thuần cảm, điện trở thuần $R = 60\ \Omega$ và tụ điện. Gọi $M$ và $N$ là điểm nối giữa cuộn cảm với điện trở và điện trở với tụ điện. Đặt vào hai đầu đoạn mạch $AB$ điện áp xoay chiều $u = U\sqrt{2}\cos\omega t$ (V) thì thấy điện áp ở hai đầu đoạn mạch $AN$ và điện áp ở hai đầu đoạn mạch $MB$ biến thiên theo thời gian như đồ thị (hình vẽ). Hệ số công suất của mạch $AB$ lúc đó là $k = \dfrac{\sqrt{3} }{2}$. Tính điện dung của tụ điện.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/547/figures/fig-07-l2.svg' | relative_url }}" alt="Đồ thị điện áp uAN và uMB theo thời gian Bài L2/543">
</figure>

**Lời giải.** Điện áp ở $u_{AN}$ và $u_{MB}$ dao động vuông pha với nhau: $\tan\varphi_{AN}\cdot\tan\varphi_{MB} = 1$, suy ra $\dfrac{Z_L}{R}\cdot\dfrac{Z_C}{R} = 1$ (1).

Vì $U_{0AN} > U_{0MB}$ suy ra $Z_L > Z_C$. Ta có:
$$k = \frac{R}{Z} = \frac{1}{\sqrt{1 + \left(\dfrac{Z_L - Z_C}{R}\right)^2} } \Rightarrow Z_L - Z_C = R\sqrt{\frac{1}{k^2} - 1} \quad (2).$$

Từ (1) và (2) suy ra $Z_C^2 + R\sqrt{\dfrac{1}{k^2} - 1}\,Z_C - R^2 = 0$. Thay số: $Z_C = 45\ \Omega \Rightarrow C = \dfrac{2\cdot 10^{-3} }{9\pi}\text{ (F)}$.

*Nhận xét:* Rất tiếc không có bạn nào gửi lời giải đúng cho đề ra kì này. — **Nguyễn Xuân Quang**
