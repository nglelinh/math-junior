---
layout: thtt_article
title: "Giải bài kỳ trước (Bài T1/541 – T12/541, L1/541 – L2/541)"
slug: "06-giai-bai-ky-truoc-541"
section: "Giải bài kỳ trước"
author: "Nhiều tác giả"
issue: 545
month: 11
year: 2022
magazine_pages: "18–26"
lang: vi
permalink: /thtt/545/06-giai-bai-ky-truoc-541/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/545/photos/sec-giai-bai.webp' | relative_url }}" alt="Chuyên mục Giải bài kỳ trước">
</figure>

### Bài T1/541
*Tìm các số tự nhiên $x, y$ thỏa mãn:*
$$(xy + 3)(xy + 2) = 2007^{77} + 1930.$$

**Lời giải.** Số $2007$ là số lẻ mà lũy thừa của số lẻ lại là số lẻ nên $2007^{77}$ là số lẻ; còn số $1930$ là số chẵn. Do tổng một số lẻ và một số chẵn là số lẻ nên $2007^{77} + 1930$ là số lẻ. Hai số $xy + 3$ và $xy + 2$ là hai số nguyên liên tiếp nên có một số chẵn và một số lẻ, do đó tích của chúng $(xy + 3)(xy + 2)$ là một số chẵn. Vế trái của hệ thức
$$(xy + 3)(xy + 2) = 2007^{77} + 1930$$
là số chẵn, còn vế phải của hệ thức này là số lẻ, do đó không tồn tại các số tự nhiên $x, y$ thỏa mãn hệ thức này.

*Nhận xét.* Cách khác: Xét phép chia mỗi vế của hệ thức trên cho $3$ ta thấy hai vế có số dư khác nhau nên không có các số tự nhiên $x, y$ nào thỏa mãn hệ thức này.

Các bạn sau có lời giải đúng: **Hà Nội:** *Nhữ Đại Thành*, 6C, Trường Hanoi-Amsterdam; **Nghệ An:** *Hoàng Văn Nhân*, 6C, THCS Lý Nhật Quang, Đô Lương; **TP. Hồ Chí Minh:** *Nguyễn Trịnh Phương Minh*, 6/14, THCS Lê Quý Đôn, Q. 3.

*— Nguyễn Việt Hải*

---

### Bài T2/541
*Cho tam giác $ABC$ ($AB < AC$) có $\widehat{BAC} = \alpha$. $M$ là trung điểm của cạnh $BC$. $D$ là điểm trên cạnh $AC$ sao cho $AD = \dfrac{AB + AC}{2}$. Tính số đo góc $\widehat{ADM}$ theo $\alpha$.*

**Lời giải.** *(Của bạn Lê Tuấn Hiệp)* Trên $AC$ lấy $E$ sao cho $AE = AB$. Vì $AD = \dfrac{AB + AC}{2}$ nên $D$ nằm giữa $E$ và $C$, ta có:
$$ED = AD - AE = AD - AB = \frac{AB + AC}{2} - AB = \frac{AC - AB}{2} = \frac{AC - AE}{2} = \frac{EC}{2}.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/545/figures/fig-06-t2-541.svg' | relative_url }}" alt="Hình vẽ Bài T2/541">
</figure>

Vậy $MD$ là đường trung bình tam giác $CEB$, cho nên $MD \parallel BE$ và do đó:
$$\widehat{ADM} = \widehat{AEB} = \frac{180^\circ - \widehat{BAE}}{2} = 90^\circ - \frac{\alpha}{2}.$$

*Nhận xét.* Các bạn sau đây có đáp số đúng: **Hưng Yên:** *Lê Tuấn Hiệp*, 7C, THCS Đoàn Thị Điểm, Yên Mỹ; **TP. Hồ Chí Minh:** *Nguyễn Chánh Thiện*, 8/14, THCS Lê Quý Đôn.

*— Vũ Đình Hòa*

---

### Bài T3/541
*Tìm tất cả các số thực dương $x$ thỏa mãn phương trình:*
$$\frac{1945}{6x + 3} + \frac{1954}{4x + 5} + \frac{1975}{3x + 9} + \frac{2023}{2x + 14} = 15.$$

**Lời giải.** Với $x$ dương, phương trình luôn xác định và tương đương với:
$$\frac{1945}{6x + 3} - 2 + \frac{1954}{4x + 5} - 3 + \frac{1975}{3x + 9} - 4 + \frac{2023}{2x + 14} - 6 = 0$$
$$\Leftrightarrow \frac{1939 - 12x}{6x + 3} + \frac{1939 - 12x}{4x + 5} + \frac{1939 - 12x}{3x + 9} + \frac{1939 - 12x}{2x + 14} = 0$$
$$\Leftrightarrow (1939 - 12x)\left(\frac{1}{6x + 3} + \frac{1}{4x + 5} + \frac{1}{3x + 9} + \frac{1}{2x + 14}\right) = 0$$
$$\Leftrightarrow 1939 - 12x = 0 \Leftrightarrow x = \frac{1939}{12} > 0$$
(vì $\dfrac{1}{6x + 3} + \dfrac{1}{4x + 5} + \dfrac{1}{3x + 9} + \dfrac{1}{2x + 14} > 0$ khi $x > 0$).

Vậy phương trình có nghiệm duy nhất $x = \dfrac{1939}{12} > 0$.

*Nhận xét.* Tất cả các bạn làm đúng đều giải như trên. Điều then chốt của bài toán là biến đổi phương trình về dạng tích
$$(1939 - 12x)\left(\frac{1}{6x + 3} + \frac{1}{4x + 5} + \frac{1}{3x + 9} + \frac{1}{2x + 14}\right) = 0.$$
Các bạn sẽ thấy thú vị hơn nếu biết ý nghĩa của các con số trong đầu bài toán này.

Các bạn sau đây có bài giải tốt: **Điện Biên:** *Nguyễn Ngọc Diệp*, 8C3, THCS xã Pom Lót, H. Điện Biên; **Hà Nội:** *Trần Việt Anh*, 9C1, TH, THCS&THPT Archimedes Đông Anh; **Hà Tĩnh:** *Trần Minh Hoàng*, 9E, THCS Nguyễn Trãi, Nghi Xuân, *Trần Diệu Linh*, 9A, THCS Nguyễn Du, TP. Hà Tĩnh; **Vĩnh Phúc:** *Trần Thị Hạnh, Nguyễn Quỳnh Hương, Lê Thị Bảo Ngọc*, 8A2, THCS Yên Lạc, Yên Lạc; **Thanh Hóa:** *Nguyễn Văn Đức Quảng*, 9K, THCS Trần Mai Ninh, TP. Thanh Hóa; **Nghệ An:** *Nguyễn Thị Băng Tâm*, 7C, *Thái Minh Quân, Nguyễn Thái Hoàng Anh, Nguyễn Văn Việt*, 8B, THCS Lý Nhật Quang, Đô Lương; **TP. Hồ Chí Minh:** *Nguyễn Trịnh Phương Minh*, 6/14, *Nguyễn Chánh Thiện*, 8/14, THCS Lê Quý Đôn, Quận 3; **Sơn La:** *Lương Hữu Bách*, 8A1, THCS Nguyễn Trãi, TP. Sơn La; **Bình Định:** *Nguyễn Nguyên Thịnh*, 9A4, THCS P. Bình Định, An Nhơn; **Phú Thọ:** *Hà Phương Anh*, 9A, THCS Nguyễn Quang Bích, Tam Nông.

*— Nguyễn Anh Dũng*

---

### Bài T4/541
*Về phía ngoài của tam giác $ABC$ vẽ các tam giác $ABD, BCE, CAF$ thỏa mãn $\widehat{ADB} = \widehat{BEC} = \widehat{CFA} = 90^\circ$, $\widehat{ABD} = \widehat{CBE} = \widehat{CAF} = \alpha$. Chứng minh $DF = AE$.*

**Lời giải.** *(Dựa theo bạn Nguyễn Văn Đức Quảng, 9K, THCS Trần Mai Ninh, Thanh Hóa)*

Gọi $M, N, P$ thứ tự là trung điểm của $BC, CA, AB$. Từ giả thiết suy ra:
$$\widehat{APD} = \widehat{CME}.$$

Dễ thấy $\widehat{APN} = \widehat{ABC} = \widehat{CMN}$. Từ đó suy ra $\widehat{DPN} = \widehat{NME}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/545/figures/fig-06-t4-541.svg' | relative_url }}" alt="Hình vẽ Bài T4/541">
</figure>

Xét hai tam giác $DPN$ và tam giác $NME$ có:
$$DP = NM = \frac{AB}{2}; \quad \widehat{DPN} = \widehat{NME}; \quad PN = ME = \frac{BC}{2}$$
nên $\triangle DPN = \triangle NME$ (c.g.c) $\Rightarrow DN = NE$.

Mặt khác, ta có:
$$\begin{aligned}
\widehat{DNE} &= \widehat{DNP} + \widehat{PNM} + \widehat{MNE} \\
&= \widehat{ABC} + 180^\circ - \widehat{DPN} \\
&= \widehat{ABC} + 180^\circ - (\widehat{DPA} + \widehat{APN}) \\
&= 180^\circ - 2\alpha = \widehat{ANF}.
\end{aligned}$$

Suy ra: $\widehat{DNF} = \widehat{ENA}$. Từ đó suy ra $\triangle DNF = \triangle ENA$ (c.g.c). Do đó $DF = AE$.

*Nhận xét.* Ngoài bạn *Quảng*, còn có bạn *Lương Hữu Bách*, 8A1, THCS Nguyễn Trãi, **Sơn La** cũng có lời giải tốt.

*— Nguyễn Thanh Hồng*

---

### Bài T5/541
*$x, y$ là các số thực dương thỏa mãn $xy \ge 1$. Tìm giá trị nhỏ nhất của biểu thức:*
$$A = \frac{x}{y + 1} + \frac{y}{x + 1} + \frac{1}{xy + 1}.$$

**Lời giải.** Nhận thấy:
$$A = \left(\frac{x}{y + 1} + 1\right) + \left(\frac{y}{x + 1} + 1\right) + \frac{1}{xy + 1} - 2 = (x + y + 1)\left(\frac{1}{x + 1} + \frac{1}{y + 1}\right) + \frac{1}{xy + 1} - 2.$$

Ta có BĐT: Với $a, b$ dương ta có: $\dfrac{1}{a} + \dfrac{1}{b} \ge \dfrac{4}{a + b}$. Đẳng thức xảy ra $\Leftrightarrow a = b$.

Áp dụng BĐT trên ta có: $\dfrac{1}{x + 1} + \dfrac{1}{y + 1} \ge \dfrac{4}{x + y + 2}$. Đẳng thức xảy ra khi $x = y$. Do đó:
$$A \ge \frac{4(x + y + 1)}{x + y + 2} + \frac{1}{xy + 1} - 2 = 4\left(1 - \frac{1}{x + y + 2}\right) + \frac{1}{xy + 1} - 2 = 2 + \frac{1}{xy + 1} - \frac{4}{x + y + 2}.$$

Đặt $t = \sqrt{xy}, t \ge 1$ và áp dụng BĐT $x + y \ge 2\sqrt{xy}$ ta được:
$$A \ge 2 + \frac{1}{t^2 + 1} - \frac{2}{t + 1} = \frac{3}{2} + \left(\frac{1}{2} + \frac{1}{t^2 + 1} - \frac{2}{t + 1}\right) = \frac{3}{2} + \frac{(t - 1)^3}{2(t + 1)(t^2 + 1)} \ge \frac{3}{2} \quad (\text{do } t \ge 1).$$

$A = \dfrac{3}{2}$ khi $t = 1$, tức là $x = y = 1$.

Vậy giá trị nhỏ nhất của $A = \dfrac{3}{2}$ khi $x = y = 1$.

*Nhận xét.* Đây là bài toán tìm cực trị có điều kiện. Đa số các bạn tham gia giải bài này đều cho kết quả đúng. Tuyên dương các bạn sau có lời giải có lập luận chặt chẽ và ngắn gọn: **Hà Nội:** *Trần Việt Anh*, 9C1, TH, THCS&THPT Archimedes, Đông Anh; **Hà Tĩnh:** *Trần Minh Hoàng*, 9E, THCS Nguyễn Trãi, Nghi Xuân; **Phú Thọ:** *Hà Phương Anh, Trần Lan Anh*, 9A, THCS Nguyễn Quang Bích, Tam Nông; **Vĩnh Phúc:** *Lê Thị Bảo Ngọc, Nguyễn Quỳnh Hương, Trần Thị Hạnh*, 8A2, THCS Yên Lạc; **Bình Định:** *Nguyễn Nguyên Thịnh*, 9A4, THCS P. Bình Định, An Nhơn.

*— Phạm Thị Bạch Ngọc*

---

### Bài T6/541
*Tìm các số tự nhiên $x, y, n$ lớn hơn $1$ thỏa mãn:*
$$1 + x + x^2 + \dots + x^{n-1} = 5^y \quad (1).$$

**Lời giải.** *(Dựa trên lời giải của tác giả và của bạn Trần Việt Anh, 9C1, THCS Archimedes, Hà Nội)*

Với $n = 2$ ta có $1 + x = 5^y \Rightarrow x = 5^a - 1, y = a$ với $a > 1$ là số tự nhiên.

Xét $n > 2$.

a) $n = 2k$ ($k > 1$). Từ $(1)$ suy ra:
$$x^n - 1 = 5^y(x - 1) \Rightarrow (x^k - 1)(x^k + 1) = 5^y(x - 1) \Rightarrow \frac{x^k - 1}{x - 1}(x^k + 1) = 5^y$$
$$\Rightarrow \frac{x^k - 1}{x - 1} = 5^u; \quad x^k + 1 = 5^v.$$

Hiển nhiên $v > 0$. Vì $k > 1$ nên $u > 0$. Vậy $5 \mid x^k - 1$; $5 \mid x^k + 1 \Rightarrow 5 \mid 2$. Vô lý.

b) $n = 2k + 1$. Ta có $x^n \equiv 1 \pmod 5$. Theo định lý nhỏ Fermat: $x^4 \equiv 1 \pmod 5$. Gọi $h$ là cấp của $x \pmod 5$. Khi đó $h \mid 4, h \mid n$. Vì $n$ là số lẻ nên suy ra $h = 1$. Vậy $x \equiv 1 \pmod 5$.

Khi đó: $1 + x + x^2 + \dots + x^{n-1} \equiv n \pmod 5$. Từ $(1)$ ta có $1 + x + x^2 + \dots + x^{n-1} \equiv 0 \pmod 5$. Suy ra $n \equiv 0 \pmod 5$. Đặt $n = 5t$, ta có:
$$x^n - 1 = 5^y(x - 1) \Rightarrow x^{5t} - 1 = 5^y(x - 1) \Rightarrow z^t - 1 = 5^y(x - 1), \text{ ở đó } z = x^5.$$

Suy ra:
$$(z - 1)(z^{t-1} + \dots + z + 1) = 5^y(x - 1) \Rightarrow \frac{z - 1}{x - 1}(z^{t-1} + \dots + z + 1) = 5^y \Rightarrow \frac{z - 1}{x - 1} = 5^u$$
$$\Rightarrow x^4 + x^3 + x^2 + x + 1 = 5^u.$$

Vì $x > 1$ nên $u > 1$, do đó $x^4 + x^3 + x^2 + x + 1$ chia hết cho $25$. Mặt khác vì
$$x^4 + x^3 + x^2 + x + 1 = (x - 1)^4 + 5(x - 1)^3 + 10(x - 1)^2 + 10(x - 1) + 5$$
và $x - 1$ chia hết cho $5$ nên $x^4 + x^3 + x^2 + x + 1$ không chia hết cho $25$. Ta có mâu thuẫn.

*Kết luận:* $n = 2, x = 5^a - 1, y = a$ ($a > 1$).

*Nhận xét.* Bài này chỉ có $5$ bạn tham gia giải. Các bạn *Trần Minh Hoàng*, 9E, THCS Nghi Xuân, **Hà Tĩnh**, *Lê Tuấn Nghĩa*, 10T1, THPT chuyên Hưng Yên, **Hưng Yên**, *Nguyễn Văn Đức Quảng*, 9K, THCS Trần Mai Ninh, **Thanh Hóa** có lời giải đúng nhưng hơi dài.

*— Đặng Hùng Thắng*

---

### Bài T7/541
*Cho các số thực dương $a, b, c$ thỏa mãn $a + b + c = 1$. Chứng minh rằng:*
$$\frac{2a - 3bc}{2a + 3bc} + \frac{2b - 3ca}{2b + 3ca} + \frac{2c - 3ab}{2c + 3ab} \le 1.$$

**Lời giải.** Ta có:
$$\begin{aligned}
P &= \frac{2a - 3bc}{2a + 3bc} + \frac{2b - 3ca}{2b + 3ca} + \frac{2c - 3ab}{2c + 3ab} \\
&= \left(1 - \frac{6bc}{2a + 3bc}\right) + \left(1 - \frac{6ca}{2b + 3ca}\right) + \left(1 - \frac{6ab}{2c + 3ab}\right) \\
&= 3 - 6\left(\frac{bc}{2a + 3bc} + \frac{ca}{2b + 3ca} + \frac{ab}{2c + 3ab}\right) \quad (1).
\end{aligned}$$

Áp dụng bất đẳng thức Schwarz ta có:
$$\begin{aligned}
\frac{bc}{2a + 3bc} + \frac{ca}{2b + 3ca} + \frac{ab}{2c + 3ab} &= \frac{b^2 c^2}{2abc + 3b^2 c^2} + \frac{c^2 a^2}{2abc + 3c^2 a^2} + \frac{a^2 b^2}{2abc + 3a^2 b^2} \\
&\ge \frac{(bc + ca + ab)^2}{6abc + 3(b^2 c^2 + c^2 a^2 + a^2 b^2)} \\
&= \frac{2abc(a + b + c) + b^2 c^2 + c^2 a^2 + a^2 b^2}{6abc + 3(b^2 c^2 + c^2 a^2 + a^2 b^2)} \\
&= \frac{1}{3} \quad (\text{do } a + b + c = 1) \quad (2).
\end{aligned}$$

Từ $(1)$ và $(2)$ suy ra $P \le 3 - 6 \cdot \dfrac{1}{3} = 1$. $P = 1$ khi và chỉ khi $bc = ca = ab \Leftrightarrow a = b = c = \dfrac{1}{3}$.

Bất đẳng thức đã được chứng minh.

*Nhận xét.* Đây là bài toán bất đẳng thức dạng cơ bản, đơn giản. Các bạn học sinh sau có lời giải đúng: **Bắc Ninh:** *Nguyễn Thị Phương Thảo*, 11A1, THPT Yên Phong số 2, Yên Phong; **Hà Nội:** *Trần Việt Anh*, 9C1, THCS Archimedes Đông Anh; **Hưng Yên:** *Lê Tuấn Nghĩa*, 10T1, *Trần Hữu Dương*, 11T1, THPT chuyên Hưng Yên; **Vĩnh Phúc:** *Phạm Đình Khôi*, 10A2, THPT chuyên Vĩnh Phúc; **Thanh Hoá:** *Nguyễn Văn Đức Quảng*, 9K, THCS Trần Mai Ninh, TP. Thanh Hoá; **Nghệ An:** *Lưu Trọng Phúc*, 8B, THCS Đội Cung, TP. Vinh; **Hà Tĩnh:** *Trần Minh Hoàng*, 9E, THCS Nguyễn Trãi, Nghi Xuân; **Đà Nẵng:** *Huỳnh Bá Tuấn Anh*, 10, THPT Hoàng Hoa Thám, Sơn Trà; **Bình Định:** *Nguyễn Hữu Trí*, 10A1, THPT số 2 Phù Cát, *Nguyễn Huy Hoàng*, 12T, THPT chuyên Lê Quý Đôn, TP. Quy Nhơn; **Bà Rịa – Vũng Tàu:** *Phan Trung Kiên*, 12T1, THPT chuyên Lê Quý Đôn, TP. Vũng Tàu; **TP. Hồ Chí Minh:** *Lê Anh Khoa*, 10CT, *Lê Đình Minh Quân*, 12CT, THPT Gia Định, Bình Thạnh.

*— Nguyễn Minh Đức*

---

### Bài T8/541
*Cho $ABC$ là tam giác đều nội tiếp đường tròn $(O)$ bán kính $R$. Chứng minh rằng với mọi điểm $M$ bất kỳ thuộc $(O)$ ta luôn có:*
$$6\sqrt{2} < \frac{MA^3 + MB^3 + MC^3}{R^3} < 3\sqrt[4]{216}.$$

**Lời giải.** *(Theo bạn Trần Minh Hoàng, 9E, THCS Nguyễn Trãi, Nghi Xuân, Hà Tĩnh)*

Không mất tính tổng quát, giả sử $M$ thuộc cung $\widehat{BC}$ không chứa $A$. Sử dụng định lý Ptolemy cho tứ giác nội tiếp $ABMC$ ta có:
$$AB \cdot MC + AC \cdot MB = BC \cdot MA,$$
suy ra $MA = MB + MC$.

Đặt $MB = b, MC = c$ ($b, c \ge 0$). Từ định lý hàm số côsin cho tam giác $MBC$:
$$MB^2 + MC^2 - 2MB \cdot MC \cdot \cos \widehat{BMC} = BC^2 = 3R^2 \Rightarrow b^2 + c^2 + bc = 3R^2.$$

Đặt $T = MA^3 + MB^3 + MC^3$, ta có:
$$T = (MB + MC)^3 + MB^3 + MC^3 = (b + c)^3 + b^3 + c^3 = (b + c)(2b^2 + bc + 2c^2).$$

Ta thấy $3(2b^2 + bc + 2c^2) - 5(b^2 + c^2 + bc) = (b - c)^2 \ge 0$, suy ra $2b^2 + bc + 2c^2 \ge 5R^2$.

Lại có $(b + c)^2 \ge b^2 + bc + c^2 = 3R^2$ dẫn đến $b + c \ge \sqrt{3}R$.

Do đó: $T \ge \sqrt{3}R \cdot 5R^2 = 5\sqrt{3}R^3 > 6\sqrt{2}R^3$ $(1)$.

Mặt khác, áp dụng BĐT Cauchy cho $3$ số dương ta có:
$$\begin{aligned}
T^2 = (b + c)^2(2b^2 + bc + 2c^2)^2 &= \frac{5(b^2 + 2bc + c^2) \cdot 4(2b^2 + bc + 2c^2) \cdot 4(2b^2 + bc + 2c^2)}{80} \\
&\le \frac{(5b^2 + 10bc + 5c^2 + 16b^2 + 8bc + 16c^2)^3}{27 \cdot 80} \\
&= \frac{(7b^2 + 6bc + 7c^2)^3}{80} \le \frac{(7b^2 + 7bc + 7c^2)^3}{80} \\
&\le \frac{(21R^2)^3}{80} < 9\sqrt{216}R^6.
\end{aligned}$$

Vậy $T^2 < 9\sqrt{216}R^6 \Rightarrow T < 3\sqrt[4]{216}R^3$ $(2)$.

Từ $(1)$ và $(2)$ ta có điều cần chứng minh.

*Nhận xét.* Ngoài lời giải trên, ta sử dụng các kết quả $MA^2 + MB^2 + MC^2 = 6R^2$; $MA^4 + MB^4 + MC^4 = 18R^4$ và bất đẳng thức trung bình luỹ thừa:
$$\sqrt{\frac{MA^2 + MB^2 + MC^2}{3}} \le \sqrt[3]{\frac{MA^3 + MB^3 + MC^3}{3}} \le \sqrt[4]{\frac{MA^4 + MB^4 + MC^4}{3}}$$
cũng đi đến các bất đẳng thức cần chứng minh. Ngoài bạn *Hoàng*, các bạn học sinh sau cũng có lời giải tốt: **Vĩnh Phúc:** *Phạm Đình Khôi*, 10A2, THPT chuyên Vĩnh Phúc; **Hà Nội:** *Trần Việt Anh*, 9C1, TH, THCS & THPT Archimedes Đông Anh; **Quảng Bình:** *Nguyễn Trần Hoàng*, 12 Toán 2, *Nguyễn Thị Thu Phương*, 11 Toán 2, THPT chuyên Võ Nguyên Giáp, TP. Đồng Hới; **Phú Yên:** *Đinh Như Phát*, 11A1, THPT Lê Hồng Phong, Tây Hoà; **Bà Rịa – Vũng Tàu:** *Phan Trung Kiên*, 12 Toán 1, THPT chuyên Lê Quý Đôn, TP. Vũng Tàu; **TP. Hồ Chí Minh:** *Lê Đình Minh Quân*, 12CT, THPT Gia Định, Quận Bình Thạnh.

*— Hồ Quang Vinh*

---

### Bài T9/541
*Cho $a, b, c$ là độ dài ba cạnh của một tam giác có chu vi bằng $5$ và $m_a, m_b, m_c$ lần lượt là độ dài các đường trung tuyến ứng với các cạnh $a, b, c$. Tìm giá trị nhỏ nhất của biểu thức:*
$$T = m_a^2 + m_b^2 + 2m_c^2 + 4c.$$

**Lời giải.** *(Của Nguyễn Thị Phương Thảo)* Từ công thức độ dài đường trung tuyến:
$$m_a^2 = \frac{2(b^2 + c^2) - a^2}{4}; \qquad m_b^2 = \frac{2(a^2 + c^2) - b^2}{4}; \qquad m_c^2 = \frac{2(a^2 + b^2) - c^2}{4}$$
ta có:
$$T = m_a^2 + m_b^2 + 2m_c^2 + 4c = \frac{5}{4}a^2 + \frac{5}{4}b^2 + \frac{1}{2}c^2 + 4c.$$

Áp dụng BĐT Cauchy cho hai số, ta được:
$$\frac{5}{4}a^2 + 5 \ge 5a; \qquad \frac{5}{4}b^2 + 5 \ge 5b; \qquad \frac{1}{2}c^2 + \frac{1}{2} \ge c.$$

Từ giả thiết $a + b + c = 5$ ta có:
$$T = \frac{5}{4}a^2 + \frac{5}{4}b^2 + \frac{1}{2}c^2 + 4c \ge (5a - 5) + (5b - 5) + \left(c - \frac{1}{2}\right) + 4c = 5(a + b + c) - \frac{21}{2} = 5 \cdot 5 - \frac{21}{2} = \frac{29}{2}.$$

Vậy giá trị nhỏ nhất của $T$ bằng $\dfrac{29}{2}$. Dấu "$=$" xảy ra khi và chỉ khi $a = b = 2$ và $c = 1$.

*Nhận xét.* Các đại lượng trong biểu thức $T$ có độ đo không tương thích: $m_a^2, m_b^2, m_c^2$ đo bằng mét vuông, còn $c$ được đo bằng mét.

Các bạn dưới đây gửi bài giải đúng với các cách giải khác nhau, tuy nhiên, lời giải của *Nguyễn Thị Phương Thảo* như trình bày ở trên là hay nhất: **Bà Rịa – Vũng Tàu:** *Phan Trung Kiên*, 12 Toán 1, THPT chuyên Lê Quý Đôn, TP. Vũng Tàu; **Bắc Ninh:** *Nguyễn Thị Phương Thảo*, 11A1-K16-YP2, THPT Yên Phong; **Bình Định:** *Vũ Tiến Đạt, Nguyễn Huy Hoàng*, 12T, THPT chuyên Lê Quý Đôn, *Nguyễn Hữu Trí*, 10A1, THPT số 2 Phù Cát; **Đà Nẵng:** *Huỳnh Bá Tuấn Anh*, 10, THPT Hoàng Hoa Thám, Sơn Trà; **Hà Nội:** *Trần Việt Anh*, 9C1, TH, THCS&THPT Archimedes, H. Đông Anh; **Hà Tĩnh:** *Trần Minh Hoàng*, 9E, THCS Nguyễn Trãi, H. Nghi Xuân; **Hưng Yên:** *Lê Tuấn Nghĩa*, 10T1, *Trần Hữu Dương*, 11T1, THPT chuyên Hưng Yên; **Phú Yên:** *Đinh Như Phát*, 11A1, THPT Lê Hồng Phong; **Quảng Bình:** *Nguyễn Trần Hoàng, Nguyễn Thị Thu Phương*, 12 Toán 2, THPT chuyên Võ Nguyên Giáp; **Thanh Hóa:** *Nguyễn Văn Đức Quảng*, 9K, THCS Trần Mai Ninh, TP. Thanh Hóa; **TP. Hồ Chí Minh:** *Lê Đình Minh Quân*, 12CT, THPT Gia Định, Q. Bình Thạnh; **Vĩnh Phúc:** *Phạm Đình Khôi*, 10A2, THPT chuyên Vĩnh Phúc.

*— Tạ Duy Phượng*

---

### Bài T10/541
*Cho số nguyên dương $n$. Chứng minh rằng không tồn tại đa giác có $2n + 1$ đỉnh nguyên (tọa độ đỉnh có hoành độ nguyên và tung độ nguyên) và các cạnh bằng nhau.*

**Lời giải.** *(Theo bạn Trần Minh Hoàng, 10T, THPT chuyên Hà Tĩnh, Hà Tĩnh)*

Giả sử tồn tại đa giác có $2n + 1$ đỉnh nguyên có các cạnh bằng nhau thỏa mãn bài toán. Xét một đa giác thỏa mãn bài toán có cạnh là $a$. Sử dụng công thức khoảng cách giữa hai điểm ta dễ thấy $a^2 \in \mathbb{N}^*$.

Do đó trong các đa giác thỏa mãn bài toán, ta chọn được đa giác có cạnh nhỏ nhất. Gọi đa giác này là $A_1 A_2 \dots A_{2n+1}$. Trên mặt phẳng tọa độ $Oxy$, gọi $\vec{i}, \vec{j}$ lần lượt là vectơ đơn vị trên các trục $Ox, Oy$. Đặt:
$$\begin{cases}
\overrightarrow{A_1 A_2} = x_1 \vec{i} + y_1 \vec{j} \\
\overrightarrow{A_2 A_3} = x_2 \vec{i} + y_2 \vec{j} \\
\dots \\
\overrightarrow{A_{2n+1} A_1} = x_{2n+1} \vec{i} + y_{2n+1} \vec{j}
\end{cases}$$
Rõ ràng $x_1, x_2, \dots, x_{2n+1}, y_1, y_2, \dots, y_{2n+1}$ là các số nguyên.

Ta có $\overrightarrow{A_1 A_2} + \overrightarrow{A_2 A_3} + \dots + \overrightarrow{A_{2n+1} A_1} = \vec{0}$ nên:
$$(x_1 + x_2 + \dots + x_{2n+1})\vec{i} + (y_1 + y_2 + \dots + y_{2n+1})\vec{j} = \vec{0} \Leftrightarrow x_1 + x_2 + \dots + x_{2n+1} = y_1 + y_2 + \dots + y_{2n+1} = 0.$$

Đồng thời, do $|\overrightarrow{A_1 A_2}| = |\overrightarrow{A_2 A_3}| = \dots = |\overrightarrow{A_{2n+1} A_1}|$ nên:
$$x_1^2 + y_1^2 = x_2^2 + y_2^2 = \dots = x_{2n+1}^2 + y_{2n+1}^2 = m > 0.$$

Vì $x_i^2 + y_i^2 \equiv x_i + y_i \pmod 2$, $\forall i = \overline{1, 2n+1}$ nên:
$$(2n + 1)m = \sum_{i=1}^{2n+1}(x_i^2 + y_i^2) \equiv \sum_{i=1}^{2n+1}(x_i + y_i) \pmod 2.$$

Mà $\displaystyle\sum_{i=1}^{2n+1}(x_i + y_i) = 0$ nên suy ra $2 \mid (2n + 1)m \Rightarrow 2 \mid m$.

Có $2$ trường hợp:
- **TH1:** $m \;\vdots\; 4$, khi đó với mỗi $i \in \{1, 2, \dots, 2n+1\}$ thì $x_i^2 + y_i^2 \;\vdots\; 4 \Rightarrow x_i \;\vdots\; 2, y_i \;\vdots\; 2$. Do đó hoành độ của các đỉnh của đa giác có cùng tính chẵn lẻ, tung độ của các đỉnh của đa giác có cùng tính chẵn lẻ. Khi đó phép vị tự tâm, chẳng hạn tâm $A_1$, tỷ số $\dfrac{1}{2}$ biến đa giác $A_1 A_2 \dots A_{2n+1}$ thành đa giác mới có các đỉnh nguyên và độ dài cạnh bằng nửa độ dài cạnh đa giác ban đầu. Điều này mâu thuẫn với cách chọn đa giác $A_1 A_2 \dots A_{2n+1}$.
- **TH2:** $m \not\vdots 4$, khi đó $x_1, x_2, \dots, x_{2n+1}, y_1, y_2, \dots, y_{2n+1}$ là các số lẻ, suy ra $x_1 + x_2 + \dots + x_{2n+1}$ là số lẻ, điều này mâu thuẫn với $x_1 + x_2 + \dots + x_{2n+1} = 0$.

Vậy không tồn tại đa giác có $2n + 1$ đỉnh nguyên mà các cạnh bằng nhau.

*Nhận xét.* Đây là một bài toán hay. Cũng có cách giải tương tự như bạn *Trần Minh Hoàng*, bạn *Nguyễn Huy Hoàng*, 12T, THPT chuyên Lê Quý Đôn, **Bình Định** có thêm nhận xét sau: *Từ bài toán trên ta thấy nếu tồn tại đa giác đều có $n$ đỉnh nguyên thì $n$ phải là số chẵn. Hơn nữa, giả sử $n$ có ước là số lẻ $l$ thì đa giác $l$ đỉnh $B_1 B_2 \dots B_l$ với $B_{1 + m\frac{n}{l}}, m \in \{0, 1, 2, \dots, l - 1\}$ sẽ là đa giác đều có lẻ các đỉnh nguyên. Điều này mâu thuẫn với bài toán trên. Do vậy $n$ chỉ có dạng là lũy thừa của $2$, tức là $n = 2^k$ với $k \in \mathbb{N}, k \ge 2$.* Xin hoan nghênh hai bạn.

*— Trần Hữu Nam*

---

### Bài T11/541
*Với mỗi số nguyên dương $n$, chứng minh rằng tồn tại duy nhất số nguyên dương $x_n$ thỏa mãn $(2 + \sqrt{7})^n = \sqrt{x_n - 3^n} + \sqrt{x_n}$.*

**Lời giải.** Ứng với mỗi số nguyên dương $n$, ta luôn có cặp số nguyên dương duy nhất $a_n, b_n$ thỏa mãn:
$$(2 + \sqrt{7})^n = a_n + b_n\sqrt{7} \quad (1).$$

Ta có $a_1 = 2, b_1 = 1$ và:
$$a_{n+1} + b_{n+1}\sqrt{7} = (a_n + b_n\sqrt{7})(2 + \sqrt{7}), \quad n = 1, 2, \dots$$
hay $a_{n+1} + b_{n+1}\sqrt{7} = (2a_n + 7b_n) + (a_n + 2b_n)\sqrt{7}$, $n = 1, 2, \dots$

Khi đó các dãy $(a_n), (b_n)$ được xác định bởi $a_1 = 2, b_1 = 1$ và với mọi $n \in \mathbb{N}^*$ thì:
$$\begin{cases}
a_{n+1} = 2a_n + 7b_n \\
b_{n+1} = a_n + 2b_n.
\end{cases}$$

Do đó $a_n, b_n$ ($n \in \mathbb{N}^*$) là các số nguyên dương và:
$$a_n^2 - 7b_n^2 = (a_n + b_n\sqrt{7})(a_n - b_n\sqrt{7}) = (2 + \sqrt{7})^n(2 - \sqrt{7})^n = (-3)^n, \quad n \in \mathbb{N}^*.$$

Với $n$ lẻ ta có $a_n^2 - 7b_n^2 = -3^n$. Đặt $7b_n^2 = x_n$, ta thu được:
$$\sqrt{x_n - 3^n} + \sqrt{x_n} = \sqrt{7b_n^2 - 3^n} + \sqrt{7b_n^2} = \sqrt{a_n^2} + \sqrt{7b_n^2} = a_n + b_n\sqrt{7} = (2 + \sqrt{7})^n.$$

Với $n$ chẵn $a_n^2 - 7b_n^2 = 3^n$. Đặt $a_n^2 = x_n$, ta thu được:
$$\sqrt{x_n - 3^n} + \sqrt{x_n} = \sqrt{a_n^2 - 3^n} + \sqrt{a_n^2} = \sqrt{7b_n^2} + \sqrt{a_n^2} = a_n + b_n\sqrt{7} = (2 + \sqrt{7})^n.$$

Vậy nên với mọi số nguyên dương $n$, luôn tồn tại số nguyên dương $x_n$ thỏa mãn hệ thức:
$$(2 + \sqrt{7})^n = \sqrt{x_n - 3^n} + \sqrt{x_n}.$$

Tiếp theo ta chứng minh tính duy nhất của $x_n$. Thật vậy, ứng với mỗi số nguyên dương $n$, hàm số $f_n(x) := \sqrt{x - 3^n} + \sqrt{x}$ là tổng của hai hàm số đồng biến trên $[3^n, +\infty)$ nên là một hàm số đồng biến trên khoảng đó. Suy ra phương trình $f_n(x) = (2 + \sqrt{7})^n$ có không quá một nghiệm trong $[3^n, +\infty)$.

*Kết luận:* Ứng với mọi số nguyên dương $n$, luôn tồn tại số nguyên dương $x_n$ duy nhất thỏa mãn hệ thức $(2 + \sqrt{7})^n = \sqrt{x_n - 3^n} + \sqrt{x_n}$.

*Nhận xét.* Ta có thể viết đẳng thức $(1)$ dưới dạng tường minh từ công thức khai triển nhị thức Newton. Một số bạn mới chỉ dừng lại ở việc chứng minh tồn tại duy nhất nghiệm mà chưa chỉ ra đó là nghiệm nguyên dương của phương trình. Các bạn sau có lời giải đúng: **Bình Định:** *Nguyễn Huy Hoàng*, 12T, THPT chuyên Lê Quý Đôn; **Quảng Bình:** *Nguyễn Trần Hoàng*, 12 Toán, THPT chuyên Võ Nguyên Giáp.

*— Nguyễn Văn Mậu*

---

### Bài T12/541
*Trong mặt phẳng cho bốn điểm phân biệt cố định $A, B, C, D$ thẳng hàng theo thứ tự đó. Tìm tập hợp các điểm $M$ sao cho $MAC$ và $MBD$ là các tam giác có trực tâm trùng nhau.*

**Lời giải.** *(Theo bạn Phan Trung Kiên, 12T1, THPT chuyên Lê Quý Đôn, TP. Vũng Tàu, Bà Rịa – Vũng Tàu)*

Ta cần có một bổ đề.

*Bổ đề.* Cho tam giác $ABC$, $D$ là hình chiếu của $A$ trên $BC$. Điểm $H$ thuộc đường thẳng $AD$. Khi đó $H$ là trực tâm của tam giác $ABC$ khi và chỉ khi $\overline{DH} \cdot \overline{DA} = -\overline{DB} \cdot \overline{DC}$.

Bổ đề trên rất quen thuộc, không trình bày cách chứng minh ở đây.

Trở lại giải bài toán T12.

Gọi $(O_1), (O_2)$ theo thứ tự là các đường tròn đường kính $AC, BD$; $\Delta$ là trục đẳng phương của $(O_1)$ và $(O_2)$; $K = \Delta \cap O_1 O_2$.

**Thuận.** Giả sử $M$ thỏa mãn điều kiện đề bài. Gọi $H$ là trực tâm chung của các tam giác $MAC, MBD$. Gọi $K'$ là hình chiếu của $M$ trên $O_1 O_2$. Theo bổ đề trên:
$$P_{K'/(O_1)} = \overline{K'A} \cdot \overline{K'C} = -\overline{K'H} \cdot \overline{K'M} = \overline{K'B} \cdot \overline{K'D} = P_{K'/(O_2)}.$$

Do đó $K' \in \Delta$. Điều đó có nghĩa là $K' \equiv K$. Vậy $M \in \Delta$. Từ đó, chú ý rằng $M \ne K$, suy ra $M \in \Delta \setminus \{K\}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/545/figures/fig-06-t12-541.svg' | relative_url }}" alt="Hình vẽ Bài T12/541">
</figure>

**Đảo.** Giả sử $M \in \Delta \setminus \{K\}$. Gọi $H_1, H_2$ theo thứ tự là trực tâm của các tam giác $MAC, MBD$. Đương nhiên $H_1, H_2$ thuộc $MK$. Do đó, theo bổ đề trên:
$$-\overline{KH_1} \cdot \overline{KM} = \overline{KA} \cdot \overline{KC} = P_{K/(O_1)} = P_{K/(O_2)} = \overline{KB} \cdot \overline{KD} = -\overline{KH_2} \cdot \overline{KM}.$$

Vậy $\overline{KH_1} = \overline{KH_2}$. Điều đó có nghĩa là $H_1 \equiv H_2$. Nói cách khác các tam giác $MAC, MBD$ có cùng trực tâm.

*Kết luận.* Tập hợp những điểm $M$ thỏa mãn điều kiện đề bài là $\Delta \setminus \{K\}$.

*Nhận xét.* 1) Bài toán này dễ nhưng, ngoài bạn *Kiên*, chỉ có ba bạn tham gia giải: **Hà Tĩnh:** *Trần Minh Hoàng*, 9E, THCS Nguyễn Trãi, Nghi Xuân; **Quảng Bình:** *Nguyễn Trần Hoàng*, 11T2, THPT chuyên Võ Nguyên Giáp, TP. Đồng Hới; **Sóc Trăng:** *Phạm Nguyên Khang*, 10A2T, THPT chuyên Nguyễn Thị Minh Khai, TP. Sóc Trăng. 2) Các bạn *Nguyễn Trần Hoàng* và *Phạm Nguyên Khang* quên loại điểm $K$.

*— Nguyễn Minh Hà*

---

### Bài L1/541
*Trên mặt nước có hai nguồn kết hợp $S_1, S_2$ cách nhau $6\sqrt{2}\text{ cm}$ dao động theo phương trình $u = a\cos 20\pi t$, với $t$ đo bằng $\text{s}$. Biết tốc độ truyền sóng trên mặt nước là $40\text{ cm/s}$ và coi biên độ sóng không đổi trong quá trình truyền. Điểm gần nhất dao động ngược pha với các nguồn nằm trên đường trung trực của $S_1 S_2$ và cách $S_1 S_2$ một đoạn bằng bao nhiêu?*

**Lời giải.** Gọi $M$ là điểm dao động ngược pha gần nguồn $S_1$ nhất. Ta có:
$$MS_1 = d; \qquad \lambda = \frac{v}{f} = \frac{40}{10} = 4\text{ cm};$$
$$u_M = 2a\cos\left(20\pi t - \frac{2\pi d}{\lambda}\right).$$

Độ lệch pha của $M$ và nguồn $S_1$ là:
$$\Delta \varphi = \frac{2\pi d}{\lambda} = (2k + 1)\pi \Rightarrow d = \left(k + \frac{1}{2}\right)\lambda = 4k + 2.$$

Với điều kiện $d \ge OS_1 = 3\sqrt{2}\text{ cm} \Rightarrow 4k + 2 \ge 3\sqrt{2} \Rightarrow k \ge 0{,}56$. $d_{\min}$ ứng với $k = 1$. Khi đó $d_{\min} = 6\text{ cm}$.

Vậy $OM = \sqrt{d^2 - OS_1^2} = 3\sqrt{2}\text{ cm}$.

*Nhận xét.* Chúc mừng bạn duy nhất có lời giải đúng cho đề ra kì này: *Nguyễn Huy Hoàng*, 12T, THPT chuyên Lê Quý Đôn, **Bình Định**.

*— Đinh Thị Thái Quỳnh*

---

### Bài L2/541
*Một đoạn mạch $A_1 B_1$ có $R_1, L_1, C_1$ mắc nối tiếp, cộng hưởng điện với tần số $f_1 = 30\text{ Hz}$. Một đoạn mạch khác $A_2 B_2$ có $R_2, L_2, C_2$ mắc nối tiếp, cộng hưởng điện với tần số $f_2 = 40\text{ Hz}$. Biết $C_1 = C_2$. Nếu mắc nối tiếp hai đoạn mạch đó với nhau thì đoạn mạch mới tạo thành sẽ cộng hưởng điện với tần số là bao nhiêu?*

**Lời giải.** Ta có: $\omega_1 = \dfrac{1}{\sqrt{L_1 C}}$; $\omega_2 = \dfrac{1}{\sqrt{L_2 C}}$.

Khi mắc nối tiếp: $L = L_1 + L_2$ và $C_{\text{mới}} = 0{,}5 C$.

Đoạn mạch cộng hưởng điện với:
$$\omega = \sqrt{\frac{1}{(L_1 + L_2)\dfrac{C}{2}}} = \sqrt{\frac{2}{L_1 C + L_2 C}} = \sqrt{\frac{2}{\dfrac{1}{\omega_1^2} + \dfrac{1}{\omega_2^2}}} = \frac{\omega_1 \omega_2 \sqrt{2}}{\sqrt{\omega_1^2 + \omega_2^2}}$$
$$\Rightarrow f = \frac{f_1 f_2 \sqrt{2}}{\sqrt{f_1^2 + f_2^2}} = 24\sqrt{2}\text{ Hz}.$$

*Nhận xét.* Rất tiếc là không có bạn nào tham gia giải bài này.

*— Nguyễn Xuân Quang*
