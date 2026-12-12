---
layout: thtt_article
title: "Giải bài kỳ trước (Số 551)"
slug: "06-giai-bai-ky-truoc-551"
section: "Giải bài kỳ trước"
author: "Nhiều tác giả"
issue: 555
month: 9
year: 2023
magazine_pages: "20–28"
pages: "20–28"
lang: vi
permalink: /thtt/555/06-giai-bai-ky-truoc-551/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/555/photos/sec-giai-bai-ky-truoc.webp' | relative_url }}" alt="Chuyên mục Giải bài kỳ trước">
</figure>

**Bài T1/551.** *Tìm số nguyên $n$ lớn nhất sao cho số $Q = 4^{27} + 4^{1017} + 4^n$ là số chính phương.*

**Lời giải.** *(Nguyễn Việt Hải)*
Xét $n > 27$, viết $Q = 4^{27}(1 + 4^{990} + 4^{n-27}) = (2^{27})^2(1 + 4^{990} + 4^{n-27})$. Để $Q$ chính phương thì $1 + 4^{990} + 4^{n-27} = a^2$ ($a \in \mathbb{N}^*$).

- **Cách 1.** Vì $a^2 > (2^{n-27})^2$ nên $a^2 \ge (2^{n-27} + 1)^2 = 4^{n-27} + 2^{n-26} + 1$, suy ra $4^{990} \ge 2^{n-26} \Leftrightarrow n \le 2006$. Với $n = 2006$, $1 + 4^{990} + 4^{1979} = (1 + 2^{1979})^2$. Vậy $n = 2006$.
- **Cách 2.** Viết $a^2 = (2^{n-27} + 1)^2 + 2^{1980} - 2^{n-26}$. Với $n \ge 2007$ thì $2^{1980} - 2^{n-26} < 0$, nên $(2^{n-27})^2 < a^2 < (2^{n-27}+1)^2$, vô lí. Với $n = 2006$, $a = 2^{1979}+1$.

*Nhận xét:* Bạn Nguyễn Bảo An (7C, THCS Nguyễn Quang Bích, Phú Thọ) giải đúng.

**Bài T2/551.** *Tìm các số tự nhiên $x, y$ thỏa mãn $x^2 + 2021x + 2022y^2 + y = xy + 2022xy^2 + 2023$.*

**Lời giải.** *(Vũ Đình Hòa)*
Chuyển vế và phân tích thành nhân tử:
$$(x - 1)(x + 2022 - y - 2022y^2) = 1.$$
Do $x, y \in \mathbb{N}$, xét hai trường hợp $(x - 1 = 1,\ x + 2022 - y - 2022y^2 = 1)$ và $(x - 1 = -1,\ x + 2022 - y - 2022y^2 = -1)$, tìm được $(x; y) \in \{(2; 1), (0; 1)\}$.

*Nhận xét:* Có 6 bạn từ TP. Hồ Chí Minh, Hưng Yên, Nghệ An giải đúng.

**Bài T3/551.** *Cho $a, b, c \in \mathbb{Q}^+$ thỏa mãn $\dfrac{1}{a} + \dfrac{1}{b} + \dfrac{1}{c} = 2$. Chứng minh $A = \sqrt{\dfrac{abc}{(a + 2bc)(b + 2ca)(c + 2ab)} } \in \mathbb{Q}$.*

**Lời giải.** *(Nguyễn Tiến Lâm)*
Từ giả thiết suy ra $ab + bc + ca = 2abc$, nên $2bc = \dfrac{ab + bc + ca}{a}$, do đó:
$$a + 2bc = \frac{a^2 + ab + bc + ca}{a} = \frac{(a + b)(a + c)}{a}.$$
Tương tự $b + 2ca = \dfrac{(b + c)(b + a)}{b}$ và $c + 2ab = \dfrac{(c + a)(c + b)}{c}$. Suy ra:
$$A = \sqrt{\left(\frac{abc}{(a + b)(b + c)(c + a)}\right)^2} = \frac{abc}{(a + b)(b + c)(c + a)} \in \mathbb{Q}.$$

*Nhận xét:* Ghi nhớ các đồng nhất thức $ab + bc + ca = k \Rightarrow k + a^2 = (a+b)(a+c)$; $a+b+c=k \Rightarrow ka+bc=(a+b)(a+c)$; $ab+bc+ca=kabc \Rightarrow a+kbc=\dfrac{(a+b)(a+c)}{a}$. Nhiều bạn giải đúng.

**Bài T4/551.** *Cho tam giác nhọn $ABC$ không cân có hai đường cao $BE, CF$ cắt nhau tại $H$; $M$ là trung điểm $BC$. Gọi $K$ là hình chiếu của $H$ trên $AM$, $I = AH \cap BK$. Chứng minh $IH$ là phân giác góc $\widehat{KIF}$.*

**Lời giải.** *(Nguyễn Thanh Hồng)*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/555/figures/fig-06-1.svg' | relative_url }}" alt="Hình vẽ Bài T4/551">
</figure>

Giả sử $AB < AC$. Gọi $D = AH \cap BC,\ P = CF \cap AM$. Các tứ giác $BFHD, DHKM$ nội tiếp nên $AF \cdot AB = AH \cdot AD = AK \cdot AM$, suy ra $BFKM$ nội tiếp, kéo theo $\widehat{IKP} = \widehat{BFM}$. Vì $\triangle BFC$ vuông nên $\widehat{BFM} = \widehat{FBM} = \widehat{DHP}$, do đó $\widehat{IKP} = \widehat{IHP}$, nên $HIPK$ nội tiếp. Suy ra $\widehat{HIP} = 90^\circ$ và $AFIP$ nội tiếp. Từ hai tứ giác nội tiếp $AFIP, HIPK$ ta có $\widehat{FIA} = \widehat{FPA} = \widehat{HPK} = \widehat{HIK}$, vậy $IH$ là phân giác $\widehat{KIF}$.

*Nhận xét:* Các bạn có lời giải tốt đến từ Thanh Hóa, Quảng Bình, Nghệ An.

**Bài T5/551.** *Cho $a, b, c > 0$ thỏa mãn $ab + bc + ca = 1$. Chứng minh $\dfrac{a}{1 + a^2} + \dfrac{b}{1 + b^2} + \dfrac{c}{1 + c^2} \le \dfrac{3\sqrt{3} }{4}$.*

**Lời giải.** *(Nguyễn Anh Dũng)*
Thay $1 = ab + bc + ca$, ta có $1 + a^2 = (a + b)(a + c)$, tương tự cho $b, c$. Khi đó:
$$\text{VT} = \frac{2(ab + bc + ca)}{(a+b)(b+c)(c+a)} = \frac{2}{a + b + c - abc}.$$
Ta cần chứng minh $a + b + c - abc \ge \dfrac{8}{3\sqrt{3} }$. Áp dụng $(a + b + c)^2 \ge 3(ab + bc + ca) = 3 \Rightarrow a + b + c \ge \sqrt{3}$ và $1 = ab + bc + ca \ge 3\sqrt[3]{(abc)^2} \Rightarrow -abc \ge -\dfrac{1}{3\sqrt{3} }$. Cộng hai bất đẳng thức này ta được:
$$a + b + c - abc \ge \sqrt{3} - \frac{1}{3\sqrt{3} } = \frac{8}{3\sqrt{3} }.$$
Đẳng thức xảy ra khi $a = b = c = \dfrac{1}{\sqrt{3} }$.

*Nhận xét:* Nhiều bạn từ Phú Thọ, Quảng Trị, Thanh Hóa, Nghệ An, Bà Rịa – Vũng Tàu, TP. Hồ Chí Minh, Sơn La giải tốt.

**Bài T6/551.** *Tìm tham số $m$ để phương trình $(x - 1)^2(x^2 - 2x) - (m + 1)(x^2 - 2x - 1) - 4 = 0$ (1) có 4 nghiệm phân biệt, trong đó có hai nghiệm $x_1, x_2$ thỏa mãn $x_1 x_2 + 1 = x_1 + x_2 + \sqrt{2}$.*

**Lời giải.** *(Phạm Thị Bạch Ngọc)*
Đặt $t = (x - 1)^2 \ge 0$, phương trình (1) thành $t^2 - (m + 2)t + 2m - 2 = 0$ (2). Phương trình (1) có 4 nghiệm phân biệt khi (2) có hai nghiệm dương phân biệt $0 < t_1 < t_2$, tương đương $\Delta = (m - 2)^2 + 8 > 0,\ m + 2 > 0,\ 2m - 2 > 0 \Leftrightarrow m > 1$.

Khi đó 4 nghiệm là $1 \pm \sqrt{t_1}$ và $1 \pm \sqrt{t_2}$. Điều kiện $(x_1 - 1)(x_2 - 1) = \sqrt{2}$ cho $x_1 - 1$ và $x_2 - 1$ cùng dấu, nên $\sqrt{t_1 t_2} = \sqrt{2} \Leftrightarrow 2m - 2 = 2 \Leftrightarrow m = 2$ (thỏa mãn).

*Nhận xét:* Tuyên dương các bạn có lời giải gọn từ Hà Nội, Thanh Hóa, Hà Tĩnh, TP. Hồ Chí Minh, Bình Định, Vĩnh Long.

**Bài T7/551.** *Cho $a, b, c > 0$ thỏa mãn $\dfrac{1}{a} + \dfrac{1}{b} + \dfrac{1}{c} \le \dfrac{117}{2023}$. Chứng minh:*
$$\frac{36a^4 + 29b^4}{b^3 + 4a^2 b} + \frac{36b^4 + 29c^4}{c^3 + 4b^2 c} + \frac{36c^4 + 29a^4}{a^3 + 4c^2 a} \ge 2023.$$

**Lời giải.** *(Trần Hữu Nam)*
Chứng minh bổ đề $\dfrac{36x^4 + 29}{1 + 4x^2} \ge 8x + 5\ (\forall x \in \mathbb{R}) \Leftrightarrow (x - 1)^2(9x^2 + 10x + 6) \ge 0$ (đúng). Thay $x = \dfrac{a}{b}, \dfrac{b}{c}, \dfrac{c}{a}$ rồi cộng lại ta được $\text{VT} \ge 13(a + b + c)$. Theo AM-GM, $a + b + c \ge \dfrac{9}{\frac{1}{a} + \frac{1}{b} + \frac{1}{c} } \ge \dfrac{2023}{13}$, suy ra $\text{VT} \ge 2023$. Đẳng thức khi $a = b = c = \dfrac{2023}{39}$.

*Nhận xét:* Nhiều bạn trên cả nước giải đúng.

**Bài T8/551.** *Cho $\triangle ABC$ nội tiếp $(O; R)$, ngoại tiếp $(I; r)$. $IA, IB, IC$ cắt lại $(O)$ tại $A_1, B_1, C_1$. Chứng minh $\dfrac{(A_1 B_1 + B_1 C_1 + C_1 A_1)^2}{A_1 B_1 \cdot B_1 C_1 \cdot C_1 A_1} \le \dfrac{(a + b + c)^2}{abc}$.*

**Lời giải.** *(Hồ Quang Vinh)*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/555/figures/fig-06-2.svg' | relative_url }}" alt="Hình vẽ Bài T8/551">
</figure>

Từ $\triangle IAB \sim \triangle IB_1 A_1$ suy ra $S_{IA_1 B_1} = \dfrac{1}{2}r\dfrac{A_1 B_1^2}{c}$. Cộng ba tam giác tương tự:
$$\frac{S_{A_1 B_1 C_1} }{S_{ABC} } = \frac{1}{a + b + c}\left(\frac{A_1 B_1^2}{c} + \frac{B_1 C_1^2}{a} + \frac{C_1 A_1^2}{b}\right) \Leftrightarrow \frac{A_1 B_1^2}{c} + \frac{B_1 C_1^2}{a} + \frac{C_1 A_1^2}{b} = \frac{a + b + c}{abc} A_1 B_1 \cdot B_1 C_1 \cdot C_1 A_1.$$
Áp dụng bất đẳng thức Bunyakovsky:
$$(A_1 B_1 + B_1 C_1 + C_1 A_1)^2 \le (a + b + c)\left(\frac{A_1 B_1^2}{c} + \frac{B_1 C_1^2}{a} + \frac{C_1 A_1^2}{b}\right) = \frac{(a + b + c)^2}{abc} A_1 B_1 \cdot B_1 C_1 \cdot C_1 A_1.$$
Đẳng thức khi $\triangle ABC$ đều.

*Nhận xét:* Có 3 bạn Trần Việt Anh (Hà Nội), Trần Ngọc Tuyên (Bình Định) và Nguyễn Tuấn Kiệt (Vĩnh Long) giải đúng.

**Bài T9/551.** *Cho $p, q, r \ge 0$ thỏa mãn $p + q + r = 1$. Chứng minh $7(pq + qr + rp) \le 2 + 9pqr$.*

**Lời giải.** *(Tạ Duy Phượng — theo Nguyễn Bảo An)*
Đặt $x = 1 - p,\ y = 1 - q,\ z = 1 - r \in [0; 1]$ thì $x + y + z = 2$. Bất đẳng thức quy về $9xyz \le 2(xy + yz + zx) = (x + y + z)(xy + yz + zx)$, luôn đúng theo AM-GM.

*Nhận xét:* Đông đảo bạn đọc có lời giải tốt.

**Bài T10/551.** *Cho dãy $x_1 = 7,\ x_2 = 29,\ x_{n+2} = 7x_{n+1} - 10x_n$. Chứng minh với mọi $k \in \mathbb{N}^*$, tồn tại $n \in \mathbb{N}^*$ sao cho $x_n + 3 \ \vdots\ 7^k$.*

**Lời giải.** *(Đặng Hùng Thắng — theo Nguyễn Tuấn Kiệt, Vĩnh Long)*
Ta có $x_n = 2^n + 5^n$. Áp dụng bổ đề LTE cho $p = 7$:
$$v_7(2^{3\cdot 7^{k-1}} - 1) = v_7(8^{7^{k-1}} - 1) = k, \qquad v_7(5^{3\cdot 7^{k-1}} + 1) = v_7(125^{7^{k-1}} + 1) = k.$$
Chọn $n = 3 \cdot 7^{k-1} + 1$, ta được $x_n + 3 = 2 \cdot 2^{3\cdot 7^{k-1}} + 5 \cdot 5^{3\cdot 7^{k-1}} + 3 \equiv 2(1) + 5(-1) + 3 \equiv 0 \pmod{7^k}$.

*Nhận xét:* Có 2 bạn Nguyễn Tuấn Kiệt (Vĩnh Long) và Dương Thạnh Duy (Kiên Giang) giải đúng.

**Bài T11/551.** *Tìm tất cả hàm $f: \mathbb{Z} \to \mathbb{Z}$ thỏa mãn $f(2f(a) + f(b)) = 2a + b - 4\ (\forall a, b \in \mathbb{Z})$ (1).*

**Lời giải.** *(Nguyễn Văn Mậu)*
Cho $b = 4$ được $f(2f(a) + f(4)) = 2a$, suy ra $f$ đơn ánh. Do $2a + b - 4 = 2(a - 1) + (b + 2) - 4$ và $f$ đơn ánh nên $2f(a) + f(b) = 2f(a - 1) + f(b + 2)$. Chọn $a = b + 2$ suy ra $f(b + 2) - f(b + 1) = f(b + 1) - f(b)$, do đó $f(n) = pn + q\ (p, q \in \mathbb{Z})$. Thay vào (1) thu được $f(x) = x - 1$ và $f(x) = -x + 2$.

*Nhận xét:* Có 7 bạn từ Bình Định, Hà Tĩnh, Thừa Thiên Huế, Kiên Giang, Quảng Bình, Vĩnh Long giải đúng.

**Bài T12/551.** *Cho $\triangle ABC$ nhọn, tâm ngoại tiếp $O$; $K = BO \cap AC,\ L = CO \cap AB$. Biết bán kính đường tròn nội tiếp $\triangle OAK$ bằng bán kính đường tròn nội tiếp $\triangle OAL$, chứng minh $AB = AC$.*

**Lời giải.** *(Nguyễn Minh Hà — theo Nguyễn Xuân Minh Đức, Hà Tĩnh)*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/555/figures/fig-06-3.svg' | relative_url }}" alt="Hình vẽ Bài T12/551">
</figure>

Gọi $X, Y$ là tâm nội tiếp $\triangle AOL, \triangle AOK$; $X' = OX \cap AB,\ Y' = OY \cap AC$; $r$ là bán kính nội tiếp chung. Vì $OA = OC$ nên $\widehat{AOX'} = \dfrac{1}{2}\widehat{AOL} = \widehat{OAC} = \widehat{OAY'}$, suy ra $OX' \parallel AY'$. Tương tự $OY' \parallel AX'$, nên $AX'OY'$ là hình bình hành và $S_{AOX'} = S_{AOY'}$. Mặt khác $S_{AOX} = \dfrac{1}{2}r \cdot AO = S_{AOY}$, suy ra $S_{AXX'} = S_{AYY'} \Rightarrow AX' = AY'$. Do đó $AX'OY'$ là hình thoi, suy ra $\widehat{AOB} = \widehat{AOC}$, dẫn đến $\triangle OAB = \triangle OAC$ (c.g.c) và $AB = AC$.

*Nhận xét:* Có 4 bạn tham gia giải.

**Bài L1/551.** *Một sóng dọc truyền theo trục $Ox$ có $f = 15\text{ Hz}$, biên độ $a = 4\text{ cm}$, tốc độ $v = 12\text{ m/s}$. Hai phần tử $B, C$ có vị trí cân bằng cách nhau $40\text{ cm}$. Tính khoảng cách ngắn nhất giữa $B$ và $C$ khi sóng truyền qua.*

**Lời giải.** *(Đinh Thị Thái Quỳnh)*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/555/figures/fig-06-4.svg' | relative_url }}" alt="Hình vẽ Bài L1/551: Sóng dọc truyền theo trục Ox">
</figure>

Bước sóng $\lambda = \dfrac{v}{f} = 0,8\text{ m} = 80\text{ cm}$. Vì $BC = 40\text{ cm} = \dfrac{\lambda}{2}$ nên $B', C'$ dao động ngược pha: $u_1 = a\cos(30\pi t + \varphi),\ u_2 = -a\cos(30\pi t + \varphi)$. Do đó $B'C' = BC + u_1 - u_2 = BC + 2a\cos(30\pi t + \varphi)$, suy ra $(B'C')_{\min} = BC - 2a = 40 - 8 = 32\text{ cm}$.

*Nhận xét:* Bạn Phạm Văn Anh (11 Lý, THPT chuyên Nguyễn Quang Diêu, Đồng Tháp) giải đúng.

**Bài L2/551.** *Trong mạch $RLC$ nối tiếp có $L$ thay đổi được, với $L_1 = 3\text{ mH}$ và $L_2 = 6\text{ mH}$ thì $U_L$ như nhau. Tìm $L$ để $U_L$ đạt cực đại.*

**Lời giải.** *(Nguyễn Xuân Quang)*
Từ $U_{L_1} = U_{L_2}$ suy ra $\dfrac{2Z_1 Z_2}{Z_1 + Z_2} = Z_C + \dfrac{R^2}{Z_C}$. Để $U_{L\max}$ thì $Z_L = Z_C + \dfrac{R^2}{Z_C} = \dfrac{2Z_1 Z_2}{Z_1 + Z_2} \Rightarrow L = \dfrac{2L_1 L_2}{L_1 + L_2} = 4\text{ mH}$.

*Nhận xét:* Bạn Phạm Văn Anh (Đồng Tháp) giải đúng.
