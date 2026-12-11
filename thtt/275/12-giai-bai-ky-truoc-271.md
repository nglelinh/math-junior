---
layout: thtt_article
title: "Giải bài kì trước (Các bài của số 271)"
slug: "12-giai-bai-ky-truoc-271"
section: "Giải bài kì trước"
author: "Tòa soạn TH&TT"
issue: 275
month: "05"
year: 2000
magazine_pages: "14–21"
pages: "14–21"
lang: vi
permalink: /thtt/275/12-giai-bai-ky-truoc-271/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/275/photos/banner-giai-bai-ky-truoc.webp' | relative_url }}" alt="Chuyên mục Giải bài kì trước">
</figure>

## Bài T1/271

*Cho dãy số $(a_n)$ ($n = 0, 1, 2, \dots$) được xác định bởi $a_0 = 9$, $a_{n + 1} = 27a_n^{28} + 28a_n^{27}$ với mọi $n = 0, 1, 2, \dots$ Chứng minh rằng số $a_{11}$ viết trong hệ thập phân có tận cùng nhiều hơn $2000$ chữ số $9$.*

**Lời giải** *(của Ngô Quý Hoàn, 9A, THCS Yên Phong, Bắc Ninh).* Theo đề bài ta có:
$$\begin{aligned}
a_{n + 1} + 1 &= 27a_n^{28} + 28a_n^{27} + 1 \\
&= 27a_n^{27}(a_n + 1) + a_n^{27} + 1 \\
&= (a_n + 1)(27a_n^{27} + a_n^{26} - a_n^{25} + a_n^{24} - \dots + a_n^2 - a_n + 1) \\
&= (a_n + 1)\left[27(a_n^{27} + 1) + (a_n^{26} - 1) - (a_n^{25} + 1) + \dots + (a_n^2 - 1) - (a_n + 1)\right].
\end{aligned}$$
Vì ta biết $(a_n^{27} + 1) \vdots (a_n + 1)$; $(a_n^{26} - 1) \vdots (a_n + 1)$; $(a_n^{25} + 1) \vdots (a_n + 1)$; $\dots$; $(a_n^2 - 1) \vdots (a_n + 1)$, nên ta có:
$$a_{n + 1} + 1 \vdots (a_n + 1)^2. \qquad (1)$$
Với $a_0 = 9$ và $(1)$ cho $n$ lấy giá trị từ $0$ đến $10$ ta suy ra
$$(a_{11} + 1) \vdots 10^{2^{11}} \quad \text{hay} \quad (a_{11} + 1) \vdots 10^{2048}.$$
Từ đó suy ra $a_{11}$ có tận cùng nhiều hơn $2000$ chữ số $9$ (đpcm).

*Nhận xét (Bình Phương):* Nhiều bạn ở Bắc Ninh, Phú Thọ, Hà Tây, Vĩnh Phúc, Hà Nội, Hải Phòng, Ninh Bình, Nghệ An, Bạc Liêu... gửi lời giải tốt.

## Bài T2/271

*Giải phương trình $(x - 1)^2\left[1 + 2x + 3x^2 + \dots + (n + 1)x^n\right] = 1$, trong đó $n$ là số nguyên dương.*

**Lời giải.** Đặt $S = 1 + 2x + 3x^2 + \dots + (n + 1)x^n \quad (1)$ thì $xS = x + 2x^2 + 3x^3 + \dots + nx^n + (n + 1)x^{n + 1} \quad (2)$.
Từ $(1)$ và $(2)$ ta có:
$$S(x - 1) = (n + 1)x^{n + 1} - (1 + x + x^2 + \dots + x^n)$$
$$\iff S(x - 1)^2 = (x - 1)\left[(n + 1)x^{n + 1} - (1 + x + x^2 + \dots + x^n)\right].$$
Phương trình đã cho chính là:
$$S(x - 1)^2 = 1 \iff (x - 1)\left[(n + 1)x^{n + 1} - (1 + x + x^2 + \dots + x^n)\right] = 1$$
$$\iff x^{n + 1}\left[(n + 1)x - (n + 2)\right] = 0 \iff \left[\begin{aligned} &x = 0 \\ &x = \frac{n + 2}{n + 1}. \end{aligned}\right.$$

*Nhận xét (Lê Thống Nhất):* Rất nhiều bạn tham gia giải và giải đúng nhờ đã quen với tổng $S$. Một số bạn viết $1 + x + \dots + x^n = \frac{x^{n + 1} - 1}{x - 1}$ mà chưa nhận xét $x = 1$ không phải nghiệm. Nhiều bạn ở Quảng Ninh, Vĩnh Phúc, Khánh Hòa, Nghệ An, Bạc Liêu, Hà Tĩnh, Ninh Thuận, Quảng Ngãi, Hải Phòng, Hưng Yên, Thanh Hóa, TP Hồ Chí Minh, Kon Tum, Đồng Tháp, Bắc Ninh, Nam Định, Phú Thọ, Hà Giang, Tây Ninh, Hà Nội, Bắc Giang, Bến Tre... trình bày tốt.

## Bài T3/271

*Cho các số thực $a, b$ thỏa mãn $a^2 + b^2 \le 1$. Chứng minh rằng*
$$(ac + bd - 1)^2 \ge (a^2 + b^2 - 1)(c^2 + d^2 - 1)$$
*với mọi số thực $c, d$.*

**Lời giải.** Ta xét bài toán tổng quát hơn: *Cho các số thực $a, b$ thỏa mãn $a^2 + b^2 \le m^2$. Chứng minh rằng*
$$(ac + bd - mn)^2 \ge (a^2 + b^2 - m^2)(c^2 + d^2 - n^2) \qquad (1)$$
*với mọi số thực $c, d, n$.*

Chú ý rằng nếu $a^2 + b^2 = m^2$ thì $(1)$ đúng nên ta chỉ cần xét với $a^2 + b^2 < m^2$.

*Cách 1.* $(1) \iff (an - cm)^2 + (bn - dm)^2 \ge (ad - bc)^2 \qquad (2)$.
Áp dụng bất đẳng thức Bunhiacôpxki và giả thiết ta có:
$$m^2\left[(an - cm)^2 + (bn - dm)^2\right] \ge (b^2 + (-a)^2)\left[(an - cm)^2 + (bn - dm)^2\right]$$
$$\ge \left[b(an - cm) - a(bn - dm)\right]^2 = m^2(ad - bc)^2 \implies (2).$$

*Cách 2.* Xét tam thức bậc hai
$$f(x) = (a^2 + b^2 - m^2)x^2 + 2(ac + bd - mn)x + (c^2 + d^2 - n^2) = (ax - c)^2 + (bx - d)^2 - (mx - n)^2.$$
Ta có $f\left(\frac{n}{m}\right) = \left(\frac{an}{m} - c\right)^2 + \left(\frac{bn}{m} - d\right)^2 \ge 0$, suy ra $(a^2 + b^2 - m^2)f\left(\frac{n}{m}\right) \le 0$ nên phương trình $f(x) = 0$ có nghiệm
$$\implies \Delta' = (ac + bd - mn)^2 - (a^2 + b^2 - m^2)(c^2 + d^2 - n^2) \ge 0 \implies (1).$$

Đẳng thức xảy ra trong các trường hợp sau:
1) $a^2 + b^2 = m^2$ và $ac + bd = mn$;
2) $a^2 + b^2 < m^2$ và $ad = bc$.

*Nhận xét (Phi Phi):* Các bài gửi đến đều đúng; một số bạn sau khi giải theo cách 2 đã phát biểu bài toán tổng quát cho $n$ biến: nếu $a_1^2 + \dots + a_n^2 \le m^2$ thì $(a_1b_1 + \dots + a_nb_n - mn)^2 \ge (a_1^2 + \dots + a_n^2 - m^2)(b_1^2 + \dots + b_n^2 - n^2)$. Nhiều bạn ở Phú Thọ, Vĩnh Phúc, Bắc Ninh, Hà Tây, Hà Nội, Nam Định, Hải Dương, Thanh Hóa, Quảng Ngãi, Ninh Thuận, Ninh Bình... có lời giải tốt.

## Bài T4/271

*Cho hình vuông $ABCD$. Lấy điểm $N$ trên cạnh $BC$ sao cho $BN = 2NC$. Xét các điểm $E$ và $F$ tương ứng trên các cạnh $AB$ và $CD$. Tìm điều kiện của biểu thức $AE - DF$ để tồn tại điểm $M$ trên $AD$ sao cho $\dfrac{S_{NEMF}}{S_{ABCD}} = \dfrac{5}{9}$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/275/figures/giai-t4-271.svg' | relative_url }}" alt="Hình vuông ABCD và tứ giác NEMF bài T4/271">
</figure>

**Lời giải.**
- Giả sử có điểm $M$ trên $AD$ thỏa mãn đề bài. Gọi $a$ là cạnh hình vuông. Đặt $AE = x$, $DF = y$, $AM = u$, $AE - DF = n$ với $0 \le x, y, u \le a$ và $-a \le n \le a$, ta có:
$$S_{ABCD} - S_{NEMF} = S_{AME} + S_{DMF} + S_{CNF} + S_{BNE}$$
hay
$$a^2 - \frac{5}{9}a^2 = \frac{1}{2}ux + \frac{1}{2}(a - u)y + \frac{1}{6}a(a - y) + \frac{1}{3}a(a - x)$$
$$\frac{a^2}{18} = \frac{1}{3}ax + \frac{1}{6}ay - \frac{1}{2}ux - \frac{1}{2}(a - u)y$$
$$a^2 = 6ax + 3ay - 9ux - 9(a - u)y.$$
Thay $x = n + y$ ta được:
$$a^2 = 6a(n + y) + 3ay - 9u(n + y) - 9(a - u)y \implies a^2 = 6an - 9un.$$
Suy ra $n \ne 0$ và $n = \dfrac{a^2}{6a - 9u}$. Kết hợp với $0 \le u \le a$ (hay $0 \le \dfrac{a}{9}\left(6 - \dfrac{a}{n}\right) \le a$) ta có:
$$\left[\begin{aligned} &\frac{a}{6} \le n \le a \\ &-a \le n \le -\frac{a}{3}. \end{aligned}\right. \qquad (*)$$
Đây là điều kiện cần tìm.

- Đảo lại, giả sử có điều kiện $(*)$. Trên tia $AD$ lấy $M$ sao cho $AM = \dfrac{a}{9}\left(6 - \dfrac{a}{n}\right)$. Từ $(*)$ ta chứng minh được $0 \le AM \le a$ suy ra $M$ nằm trên cạnh $AD$. Khi đó $S_{NEMF} = S_{ABCD} - S_{AME} - S_{BNE} - S_{NCF} - S_{MDF}$. Ta có:
$$S_{AME} + S_{BNE} + S_{NCF} + S_{MDF} = \frac{1}{2}\left[a^2 - (AE - DF)\left(AM - \frac{2a}{3}\right)\right] = \frac{4}{9}a^2.$$
Suy ra $S_{NEMF} = \dfrac{5}{9}S_{ABCD}$ hay $\dfrac{S_{NEMF}}{S_{ABCD}} = \dfrac{5}{9}$.

*Nhận xét (Vũ Kim Thủy):* Nhiều bạn ở Yên Bái, Phú Thọ, Hải Dương, Bắc Ninh, Hà Nội, Thanh Hóa, Nghệ An, Đồng Nai, Khánh Hòa... giải tốt bài này.

## Bài T5/271

*Tìm độ dài nhỏ nhất của cạnh một hình vuông sao cho có thể đặt vào trong nó $5$ hình tròn bán kính $r = 1$ mà không có hai hình tròn nào chờm lên nhau.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/275/figures/giai-t5-271.svg' | relative_url }}" alt="Xếp 5 hình tròn bán kính 1 vào hình vuông cạnh 2 + 2 căn 2">
</figure>

**Lời giải.** Giả sử trong hình vuông cạnh $a$ có thể xếp được $5$ hình tròn bán kính $1$ thỏa mãn yêu cầu đầu bài. Xét hình vuông $O_1O_2O_3O_4$ được tạo thành bằng cách lùi các cạnh vào bên trong $1$ đơn vị. Khi đó hình vuông mới được tạo thành này có cạnh bằng $a - 2$ và nó phải chứa tâm của các hình tròn (xem hình).

Đem chia hình vuông cạnh $a - 2$ này ra làm $4$ hình vuông cạnh $\dfrac{a - 2}{2}$ bởi các đường trung trực các cạnh hình vuông. Khi đó theo nguyên tắc Điríchlê phải có một hình vuông con cạnh $\dfrac{a - 2}{2}$ chứa tâm của hai hình tròn bán kính $1$. Do khoảng cách giữa hai tâm hình tròn theo cách xếp của chúng ta không nhỏ hơn $2$, nên ta có độ dài đường chéo của hình vuông nhỏ là
$$\frac{(a - 2)\sqrt{2}}{2} \ge 2 \quad \text{và suy ra } a \ge 2 + 2\sqrt{2}.$$
Mặt khác, trong hình vuông cạnh $2 + 2\sqrt{2}$ ta có thể xếp được $5$ hình tròn bán kính bằng $1$ như hình vẽ.

*Nhận xét (Vũ Đình Hòa):* Đa số các bạn giải đúng nhưng nhiều bạn quên kiểm tra lại xem có thể xếp được $5$ hình tròn vào hình vuông cạnh $2 + 2\sqrt{2}$ hay không. Bạn Đoàn Triệu Khánh (6A, THCS Lý Tự Trọng, Việt Trì, Phú Thọ) đã giải bài toán tổng quát hơn cho $n$-giác đều với $n \le 6$.

## Bài T6/271

*Tìm điều kiện của $m$ để hệ phương trình sau có nghiệm:*
$$\begin{cases} x^2 + y^2 - z^2 + xy - yz - zx = 1 \\ y^2 + z^2 + yz = 2 \\ x^2 + z^2 + xz = m. \end{cases}$$

**Lời giải** *(của bạn Nguyễn Tuấn Dương, 10A Toán, ĐHKHTN–ĐHQG Hà Nội).* Nhận xét rằng $z = 0$ không phải là nghiệm của hệ vì khi đó ta có:
$$\begin{cases} x^2 + y^2 + xy = 1 \\ y^2 = 2 \\ x^2 = m \end{cases} \quad \text{hay} \quad \begin{cases} x^2 \pm \sqrt{2}\,x + 1 = 0 \\ y^2 = 2 \\ x^2 = m \end{cases} \quad \text{vô nghiệm.}$$
Vậy $z \ne 0$. Đặt $x/z = a$, $y/z = b$ và viết hệ đã cho dưới dạng:
$$\begin{cases} a^2 + b^2 - 1 + ab - a - b = \dfrac{1}{z^2} & (1) \\ b^2 + b + 1 = \dfrac{2}{z^2} & (2) \\ a^2 + a + 1 = \dfrac{m}{z^2}. & (3) \end{cases}$$
Trừ theo từng vế $(1)$ và $(2)$ ta có:
$$(a - 2)(a + b + 1) = -\frac{1}{z^2} \quad \text{hay} \quad b = -\left(\frac{1}{z^2(a - 2)} + a + 1\right).$$
Thay vào $(2)$ ta được:
$$\frac{1}{z^4(a - 2)} + \frac{5}{z^2(a - 2)} + a^2 + a + 1 = 0.$$
Thay $a^2 + a + 1 = \dfrac{m}{z^2}$ vào biểu thức vừa nhận được ta thu được đẳng thức:
$$\frac{m}{z^2} = -\left(m^2 a^2 - (4m^2 - 5m)a + 4m^2 - 10m\right).$$
Thay hệ thức này vào $(3)$ ta có phương trình theo $a$:
$$(m^2 + 1)a^2 - (4m^2 - 5m - 1)a + 4m^2 - 10m + 1 = 0. \qquad (4)$$
Rõ ràng hệ có nghiệm khi và chỉ khi $(4)$ có nghiệm, vì khi đó ta sẽ tính được $x, y$ và $z$. Để $(4)$ có nghiệm thì
$$\Delta = (4m^2 - 5m - 1)^2 - 4(m^2 + 1)(4m^2 - 10m + 1) \ge 0 \iff m^2 - \frac{50}{3}m + 1 \le 0$$
$$\iff \frac{25 - \sqrt{616}}{3} \le m \le \frac{25 + \sqrt{616}}{3}.$$

*Nhận xét (Nguyễn Văn Mậu):* Các bạn Trần Tuấn Anh (Khánh Hòa), Bùi Văn Tùng (Nam Định), Nguyễn Việt Đức (Hải Dương), Hoàng Ngọc Minh (Phú Thọ) có lời giải tốt.

## Bài T7/271

*Cho hai số thực dương $a, b$ với $a \le b$. Lập hai dãy số $(u_n)$ và $(v_n)$ ($n = 1, 2, 3, \dots$) như sau:*
$$u_1 = a, \quad v_1 = b, \quad u_{n + 1} = 2(u_n + v_n), \quad v_{n + 1} = \frac{(u_n + v_n)(u_n^2 + v_n^2)}{u_n v_n} \quad \forall n = 1, 2, 3, \dots$$
*Chứng minh rằng:*
$$4^n(a + b) \le u_{n + 1} + v_{n + 1} \le 2^{2n + 1}\sqrt{ab}\left(\frac{a + b}{2\sqrt{ab}}\right)^{3^n}.$$

**Lời giải.** Từ giả thiết, chứng minh bằng quy nạp theo $n = 1, 2, 3, \dots$, ta thấy ngay $u_n > 0, v_n > 0$ với mọi $n \ge 1$.
Nhận xét:
$$v_{n + 1} = \frac{(u_n + v_n)(u_n^2 + v_n^2)}{u_n v_n} \ge \frac{(u_n + v_n)\cdot 2u_n v_n}{u_n v_n} = 2(u_n + v_n).$$
Do đó:
$$u_{n + 1} + v_{n + 1} \ge 4(u_n + v_n) \ge 4^2(u_{n - 1} + v_{n - 1}) \ge \dots \ge 4^n(u_1 + v_1) = 4^n(a + b). \qquad (1)$$
Cũng như thế ta có:
$$u_{n + 1}v_{n + 1} = \frac{2(u_n + v_n)^2(u_n^2 + v_n^2)}{u_n v_n} \ge \frac{2(4u_n v_n)(2u_n v_n)}{u_n v_n} = 16u_n v_n \ge \dots \ge 16^n u_1 v_1 = 16^n ab.$$
Bởi vậy:
$$\begin{aligned}
u_{n + 1} + v_{n + 1} &= \frac{(u_n + v_n)^3}{u_n v_n} \le \frac{(u_n + v_n)^3}{16^{n - 1}ab} \le \frac{(u_{n - 1} + v_{n - 1})^{3^2}}{16^{(n - 1) + (n - 2)\cdot 3}\cdot (ab)^{1 + 3}} \le \dots \\
&\le \frac{(u_1 + v_1)^{3^n}}{16^{(n - 1) + (n - 2)\cdot 3 + \dots + 2\cdot 3^{n - 3} + 3^{n - 2}}\cdot (ab)^{1 + 3 + \dots + 3^{n - 1}}} \\
&= \frac{(a + b)^{3^n}}{16^{\frac{3^n - 2n - 1}{4}}\cdot (ab)^{\frac{3^n - 1}{2}}} = 2^{2n + 1}\sqrt{ab}\left(\frac{a + b}{2\sqrt{ab}}\right)^{3^n}. \qquad (2)
\end{aligned}$$
$(1)$ và $(2)$ là các khẳng định cần phải chứng minh.

*Nhận xét (Nguyễn Minh Đức):* Có 235 bạn tham gia và đều giải đúng; giả thiết $a \le b$ không cần thiết. Bạn Hoàng Ngọc Minh (Phú Thọ), Hoàng Trung Trí và Phạm Thành Trung (Hải Dương) đưa ra cách tính gọn tổng $A = (n - 1)\cdot 3^0 + (n - 2)\cdot 3 + \dots + 1\cdot 3^{n - 2} = \frac{3^n - 2n - 1}{4}$ bằng hiệu $2A = 3A - A$.

## Bài T8/271

*Xét phương trình ($n > 2$): $x^n - x^2 - x - 1 = 0$.*
*a) Chứng minh rằng với mỗi số nguyên $n > 2$ thì phương trình trên có một nghiệm dương duy nhất.*
*b) Tìm $\displaystyle\lim_{n \to \infty} n(x_n - 1)$, trong đó $x_n$ là nghiệm dương của phương trình trên.*

**Lời giải** *(của bạn Phạm Đức Hiệp, 10 Toán, PTNK Trần Phú, Hải Phòng).*
a) Xét hàm $f(x) = x^n - x^2 - x - 1$ ($n > 2$). Ta có $f(1) = -2 < 0$, $f(2) = 2^n - 7 > 0 \implies$ phương trình $f(x) = 0$ có ít nhất một nghiệm thuộc $(1, 2)$.
Rõ ràng nếu $x$ là nghiệm dương của phương trình trên thì $x > 1$ (do $x^n = x^2 + x + 1 > 1$). Với $x > 1$ thì $f'(x) = nx^{n - 1} - 2x - 1 > 0$ nên phương trình $f(x) = 0$ chỉ có nhiều nhất một nghiệm. Suy ra điều phải chứng minh. Hơn nữa ta có $x_n \in (1, 2)$.

b) Trước hết ta chứng minh $\displaystyle\lim_{n \to \infty} x_n = 1$. Thật vậy, theo BĐT Côsi:
$$1 < x_n = \sqrt[n]{x_n^2 + x_n + 1} \le \frac{x_n^2 + x_n + n}{n} < 1 + \frac{5}{n}.$$
Suy ra $\displaystyle\lim_{n \to \infty} x_n = 1 \qquad (1)$.

Ta có $x_n^n = x_n^2 + x_n + 1 \implies n = \dfrac{\ln(x_n^2 + x_n + 1)}{\ln x_n} \implies n(x_n - 1) = \dfrac{x_n - 1}{\ln x_n}\ln(x_n^2 + x_n + 1) \qquad (2)$.

Ta chứng minh $\displaystyle\lim_{n \to \infty} \frac{x_n - 1}{\ln x_n} = 1 \qquad (3)$.
Thật vậy đặt $x_n - 1 = y_n$, ta có $\displaystyle\lim_{n \to \infty} \frac{\ln x_n}{x_n - 1} = \lim_{n \to \infty} \ln(1 + y_n)^{\frac{1}{y_n}} = \ln e = 1$ (do $\lim_{n \to \infty} y_n = 0$).
Từ $(1)$, $(2)$ và $(3)$ suy ra $\displaystyle\lim_{n \to \infty} n(x_n - 1) = \ln 3$.

*Nhận xét (Đặng Hùng Thắng):* Nhiều bạn ở Hà Nội, Hải Dương, Nghệ An, TP Hồ Chí Minh, Vĩnh Phúc, Thanh Hóa, Quảng Trị, Thừa Thiên – Huế, Đà Nẵng, Hòa Bình, Khánh Hòa có lời giải tốt.

## Bài T9/271

*Cho tam giác $ABC$. Gọi $(Q, R)$ là đường tròn ngoại tiếp và $(I, r)$ là đường tròn nội tiếp tam giác. Gọi $d_A, d_B, d_C$ lần lượt là khoảng cách từ $Q$ tới tâm đường tròn bàng tiếp các góc trong đỉnh $A, B, C$. Chứng minh rằng:*
$$d_A^2 + d_B^2 + d_C^2 \ge IA^2 + IB^2 + IC^2 + 3R^2 + 12Rr. \qquad (*)$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/275/figures/giai-t9-271.svg' | relative_url }}" alt="Tam giác ABC, đường tròn ngoại tiếp (Q), tâm nội tiếp I và tâm bàng tiếp A1">
</figure>

**Lời giải** *(của bạn Nguyễn Tiến Thịnh, lớp 11A1, THPT chuyên Vĩnh Phúc).* Gọi $A_1$ là tâm đường tròn bàng tiếp góc $A$. Giả sử $AA_1$ cắt $(Q)$ tại $N$ ($N \ne A$). Ta có:
$$\wp_{A_1/(Q)} = A_1N \cdot A_1A = A_1N(AI + IA_1) = IN(AI + 2IN) \quad (\text{vì } A_1N = IN) = IN \cdot IA + 2IN^2.$$
Vì $IN \cdot IA = 2Rr$ (Hệ thức Ơle) và $2IN^2 = 2BN^2 = 2 \cdot 4R^2\sin^2\frac{A}{2} = 8R^2\sin^2\frac{A}{2}$ nên:
$$\wp_{A_1/(Q)} = 2Rr + 8R^2\sin^2\frac{A}{2} \implies d_A^2 - R^2 = 2Rr + 8R^2\sin^2\frac{A}{2}.$$
Tương tự như vậy ta có:
$$\begin{cases} d_B^2 - R^2 = 2Rr + 8R^2\sin^2\dfrac{B}{2} \\ d_C^2 - R^2 = 2Rr + 8R^2\sin^2\dfrac{C}{2}. \end{cases}$$
Mặt khác:
$$\begin{cases} IA = 4R\sin\dfrac{B}{2}\sin\dfrac{C}{2} \\ IB = 4R\sin\dfrac{C}{2}\sin\dfrac{A}{2} \\ IC = 4R\sin\dfrac{A}{2}\sin\dfrac{B}{2} \end{cases} \quad \text{và} \quad r = 4R\sin\frac{A}{2}\sin\frac{B}{2}\sin\frac{C}{2}.$$
Vậy bất đẳng thức $(*)$ tương đương với:
$$\sin^2\frac{A}{2} + \sin^2\frac{B}{2} + \sin^2\frac{C}{2} \ge 2\left(\sin^2\frac{B}{2}\sin^2\frac{C}{2} + \sin^2\frac{C}{2}\sin^2\frac{A}{2} + \sin^2\frac{A}{2}\sin^2\frac{B}{2}\right) + 3\sin\frac{A}{2}\sin\frac{B}{2}\sin\frac{C}{2}. \qquad (1)$$
Dùng công thức hạ bậc và chú ý rằng $\cos A + \cos B + \cos C - 1 = 4\sin\frac{A}{2}\sin\frac{B}{2}\sin\frac{C}{2}$, ta được bất đẳng thức tương đương:
$$\frac{3}{4} \ge \frac{1}{4}(\cos A + \cos B + \cos C) + \frac{1}{2}(\cos B\cos C + \cos C\cos A + \cos A\cos B). \qquad (2)$$
Ta có $0 < \cos A + \cos B + \cos C \le \dfrac{3}{2}$ và
$$\cos B\cos C + \cos C\cos A + \cos A\cos B \le \frac{1}{3}(\cos A + \cos B + \cos C)^2 \le \frac{1}{3}\cdot\frac{3}{2}(\cos A + \cos B + \cos C) = \frac{1}{2}(\cos A + \cos B + \cos C).$$
Từ đó suy ra $(2)$ đúng $\implies (1)$ đúng $\implies (*)$ đúng. Đẳng thức xảy ra $\iff \triangle ABC$ đều.

*Nhận xét (Nguyễn Minh Hà):* Trong 149 bài giải có 4 bạn giải sai. Nhiều bạn ở Hà Nội, Hải Phòng, Vũng Tàu, Nam Định, Phú Thọ, Vĩnh Phúc có lời giải tốt.

## Bài T10/271

*Gọi $S$ là diện tích toàn phần của tứ diện $ABCD$. Chứng minh bất đẳng thức:*
$$(AB + AC + AD)^2 > 2S\sqrt{3} + \frac{1}{2}\left[(BC - CD)^2 + (CD - DB)^2 + (DB - BC)^2\right]. \qquad (*)$$

**Lời giải.** Trước hết, ta chứng minh hai bất đẳng thức sau đây:
Trong tam giác $ABC$, gọi độ dài các cạnh $BC = a, CA = b, AB = c$, diện tích là $S$, ta có các BĐT:
- (i) $a^2 + b^2 + c^2 \ge 4S\sqrt{3} + (b - c)^2 + (c - a)^2 + (a - b)^2$. Đẳng thức xảy ra khi và chỉ khi $ABC$ là tam giác đều.
- (ii) $4bc + b^2 + c^2 - a^2 \ge 4S\sqrt{3}$. Đẳng thức xảy ra khi và chỉ khi $\widehat{A} = 120^\circ$.

Thật vậy, đặt $2p = a + b + c$, $p - a = x$, $p - b = y$, $p - c = z$ thì $x > 0, y > 0, z > 0$, $x + y + z = p$ và ta được:
$$a^2 - (b - c)^2 + b^2 - (c - a)^2 + c^2 - (a - b)^2 = 4(yz + zx + xy). \qquad (1)$$
Mặt khác, lại có:
$$(yz + zx + xy)^2 = y^2 z^2 + z^2 x^2 + x^2 y^2 + 2xyz(x + y + z) \ge 3xyz(x + y + z). \qquad (2)$$
Từ $(1)$ và $(2)$ ta được BĐT (i):
$$a^2 + b^2 + c^2 - \left[(b - c)^2 + (c - a)^2 + (a - b)^2\right] \ge 4\sqrt{3xyz(x + y + z)} = 4S\sqrt{3}.$$
Đẳng thức xảy ra khi và chỉ khi $x = y = z$ và do đó $a = b = c$.

Để chứng minh BĐT (ii), chú ý rằng $b^2 + c^2 - a^2 = 2bc\cos A$, $2S = bc\sin A$ và
$$\frac{\sqrt{3}}{2}\sin A - \frac{1}{2}\cos A = \sin(A - 30^\circ) \le 1.$$
Từ các điều trên suy ra BĐT (ii). Đẳng thức xảy ra khi và chỉ khi $\widehat{A} - 30^\circ = 90^\circ$ hay $\widehat{A} = 120^\circ$.

Trở lại bài toán, kí hiệu $s(BCD) = S_1$, $s(CDA) = S_2$, $s(DAB) = S_3$, $s(ABC) = S_4$ thì $S_1 + S_2 + S_3 + S_4 = S$, rồi áp dụng bất đẳng thức (i) vào tam giác $BCD$ và bất đẳng thức (ii) vào các tam giác $CDA, DAB, ABC$ ta lần lượt được các bất đẳng thức sau:
$$\begin{aligned}
2(BC\cdot BD + CD\cdot CB + DB\cdot DC) - (BC^2 + CD^2 + DB^2) &\ge 4S_1\sqrt{3}; \qquad (a) \\
4AC\cdot AD + AC^2 + AD^2 - CD^2 &\ge 4S_2\sqrt{3}; \qquad (b) \\
4AD\cdot AB + AD^2 + AB^2 - DB^2 &\ge 4S_3\sqrt{3}; \qquad (c) \\
4AB\cdot AC + AB^2 + AC^2 - BC^2 &\ge 4S_4\sqrt{3}. \qquad (d)
\end{aligned}$$
Cộng theo từng vế bốn BĐT $(a), (b), (c)$ và $(d)$ ta được:
$$2(AB + AC + AD)^2 - (BC - CD)^2 - (CD - DB)^2 - (DB - BC)^2 \ge 4S\sqrt{3},$$
và từ đó được:
$$(AB + AC + AD)^2 \ge 2S\sqrt{3} + \frac{1}{2}\left[(BC - CD)^2 + (CD - DB)^2 + (DB - BC)^2\right]. \qquad (e)$$
Vì các góc $\angle BAC, \angle CAD$ và $\angle DAB$ là các mặt (góc ở đỉnh) của tam diện đỉnh $A$ nên không thể đồng thời bằng $120^\circ$ (tổng ba mặt nhỏ hơn $360^\circ$), và do đó trong bất đẳng thức trên không thể xảy ra đẳng thức. Vậy ta thu được BĐT $(*)$ cần tìm.

*Nhận xét (Nguyễn Đăng Phát):* Nhiều bạn cho lời giải gọn; tuy nhiên gần mười bạn mắc sai lầm khi kết luận đẳng thức xảy ra ở $(e)$ khi $ABCD$ là chóp tam giác đều đỉnh $A$.

## Bài L1/271

*Vật có khối lượng $m = 0{,}5\text{ kg}$ được treo vào lò xo có độ cứng $k = 100\text{ N/m}$, có chiều dài tự nhiên $l_0 = 30\text{ cm}$ và có khối lượng không đáng kể. Một vật nhỏ có khối lượng $100\text{ g}$, bay theo phương ngang với vận tốc $v_0 = 6\text{ m/s}$ tới va chạm đàn hồi với vật $m$ đang ở vị trí cân bằng. Hãy xác định độ cao (so với vị trí cân bằng) của vật $m$ và độ giãn của lò xo khi vật $m$ lên đến điểm cao nhất. Lấy $g = 10\text{ m/s}^2$.*

**Hướng dẫn giải.** Xét va chạm đàn hồi giữa vật nhỏ (khối lượng $m_0 = 100\text{ g}$) và vật $m$:
$$m_0\vec{v}_0 = m_0\vec{v}'_0 + m\vec{v}; \qquad \frac{m_0 v_0^2}{2} = \frac{m_0 {v'_0}^2}{2} + \frac{mv^2}{2}.$$
Rút ra: $v'_0 = -\dfrac{2}{3}v_0 = -4\text{ m/s}$; $v = \dfrac{v_0}{3} = 2\text{ m/s}$.

Sau khi va chạm $m_0$ bật ngược trở lại, còn vật $m$ có vận tốc $v$ chuyển động lên cao tới độ cao $h$ (so với vị trí cân bằng), khi đó lò xo bị lệch góc $\alpha$ so với phương thẳng đứng. Trước khi hai vật va chạm, lò xo bị giãn một đoạn $x_0 = \dfrac{mg}{k}$ và khi vật $m$ ở độ cao $h$ lò xo bị giãn một đoạn $x$. Áp dụng định luật II Niutơn cho vật $m$ ở độ cao $h$ được $kx - mg\cos\alpha = 0$, với $\cos\alpha = \dfrac{l_0 + x_0 - h}{l_0 + x}$, suy ra:
$$kx(l_0 + x) = (l_0 + x_0 - h)mg. \qquad (1)$$
Áp dụng định luật bảo toàn cơ năng cho vật $m$ ở vị trí cân bằng (ngay sau va chạm) và ở độ cao $h$:
$$\frac{mv^2}{2} + \frac{kx_0^2}{2} = mgh + \frac{kx^2}{2}. \qquad (2)$$
Thay số và giải hệ $(1)$ và $(2)$, tìm được: $x \approx 2\text{ cm}$ và $h \approx 22\text{ cm}$.

*Nhận xét (Mai Anh):* Nhiều bạn ở Hà Tĩnh, Đồng Nai, Hải Dương, Phú Yên, Đà Nẵng, Hà Nội, Khánh Hòa, Bắc Ninh, Vĩnh Phúc, Nghệ An, Tiền Giang, Hà Nam có lời giải gọn và đúng.

## Bài L2/271

*Cho mạch điện xoay chiều như trên hình. $L$ là cuộn dây thuần cảm. Hãy xác định tần số của hiệu điện thế xoay chiều đặt vào hai điểm $A, B$ để tỉ số hiệu điện thế tức thời $\dfrac{u_{AB}}{u_{MB}}$ là hằng số.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/275/figures/giai-l2-271-mach.svg' | relative_url }}" alt="Sơ đồ mạch điện xoay chiều bài L2/271">
</figure>

**Hướng dẫn giải.** Từ $\dfrac{u_{AB}}{u_{MB}} = \text{const}$ suy ra $u_{AB}$ và $u_{MB}$ cùng pha và do đó $u_{AM}$ cũng cùng pha $u_{AB}$. Ta có giản đồ vectơ như trên hình, với $\vec{I} = \vec{I}_1 + \vec{I}_2$; $\vec{U}_{AB} = \vec{U}_{AM} + \vec{U}_{MB}$; $\vec{U}_{AN} = \vec{U}_{AM} + \vec{U}_{MN}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/275/figures/giai-l2-271-vecto.svg' | relative_url }}" alt="Giản đồ vectơ mạch điện bài L2/271">
</figure>

Ta có:
$$I^2 = I_1^2 + I_2^2 - 2I_1I_2\cos(90^\circ + \alpha) = I_1^2 + I_2^2 + 2I_1I_2\sin\alpha \qquad (1)$$
với $\sin\alpha = \dfrac{U_{MN}}{U_{AN}} = \dfrac{Z_L}{\sqrt{R^2 + Z_L^2}}$.
$$U_{AN} = I_1\sqrt{R^2 + Z_L^2} = I_2 Z_L \implies I_1 = \frac{I_2 Z_L}{\sqrt{R^2 + Z_L^2}}.$$
Thay vào $(1)$ ta được:
$$I = I_2\sqrt{\frac{R^2 + 4Z_L^2}{R^2 + Z_L^2}}.$$
Từ hệ thức trong tam giác $AI_1I$:
$$\frac{I}{\sin(90^\circ + \alpha)} = \frac{I_2}{\sin\beta} \implies \frac{I}{\cos\alpha} = \frac{I_2}{\sin\beta} \implies \sin\beta = \frac{I_2 R}{I\sqrt{R^2 + Z_L^2}}.$$
Từ hệ thức trong tam giác $ANB$ ($AN \perp AI_2$; $NB \parallel AI$):
$$\frac{U_{NB}}{\sin\alpha} = \frac{U_{AN}}{\sin\beta} \implies \frac{IR}{\dfrac{Z_L}{\sqrt{R^2 + Z_L^2}}} = \frac{I_2 Z_L}{\dfrac{I_2 R}{I\sqrt{R^2 + Z_L^2}}} \implies Z_L = R \implies f = \frac{R}{2\pi L}.$$

*Nhận xét (Mai Anh):* Các bạn ở TP Hồ Chí Minh, Hải Dương, TP Đà Nẵng, Quảng Trị, Bắc Ninh, Hà Tĩnh, Vĩnh Phúc có lời giải đúng và gọn.
