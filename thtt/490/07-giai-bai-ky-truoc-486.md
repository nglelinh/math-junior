---
layout: thtt_article
title: "Giải bài kỳ trước (Số 486)"
slug: 07-giai-bai-ky-truoc-486
section: "Giải bài kỳ trước"
author: "Ban Biên tập THTT"
issue: 490
month: "04"
year: 2018
magazine_pages: "25–31"
pages: "25–31"
lang: vi
permalink: /thtt/490/07-giai-bai-ky-truoc-486/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/490/photos/header-giai-bai-ky-truoc.webp' | relative_url }}" alt="Giải bài kỳ trước">
</figure>

## Bài T1/486

*Tìm các số tự nhiên có dạng $\overline{abba}$ thỏa mãn $\overline{abba} = \overline{ab}^2 + \overline{ba}^2 + a - b$.*

**Lời giải.** Ta chỉ xét $a, b$ là các số nguyên dương không lớn hơn $9$.

*Cách 1.* Ta có:
$$\overline{ab}^2 + \overline{ba}^2 = (10a + b)^2 + (10b + a)^2 = 101(a - b)^2 + 242ab, \tag{1}$$
$$\overline{abba} = 1001a + 110b = 1111a - 110(a - b). \tag{2}$$
Từ giả thiết và (1), (2) suy ra:
$$11a(101 - 22b) = (a - b)\bigl[101(a - b) + 111\bigr]. \tag{3}$$
Nếu $11 \mid (a - b)$ thì $a - b = 0 \Rightarrow 11a(101 - 22b) = 0$ (vô lí). Vậy $11 \mid \bigl[101(a - b) + 111\bigr] = 99(a - b) + 110 + 2(a - b) + 1$, suy ra $11 \mid \bigl[2(a - b) + 1\bigr] \Rightarrow a - b = 5$. Khi đó vế phải của (3) chẵn nên $a$ chẵn; thử $(a; b) \in \{(6; 1), (8; 3)\}$ chỉ có $a = 8, b = 3$ thỏa mãn: $8338 = 83^2 + 38^2 + 8 - 3$.

*Cách 2.* Viết lại thành $\overline{ab}^2 + \overline{ba}^2 = \overline{abbb}$ (4). Không xảy ra $a$ lẻ, $b$ chẵn.
- Nếu $a, b$ đều chẵn thì $4 \mid \text{VT}(4) \Rightarrow b \in \{4, 8\}$; thử trực tiếp đều không thỏa mãn.
- Nếu $a$ chẵn, $b$ lẻ thì $\text{VT}(4) \equiv 1 \pmod 4 \Rightarrow b \in \{3, 7\}$. Với $b = 7$ không có $a^2$ tận cùng $8$; với $b = 3$ chỉ có $a = 8$ cho $8338$.
*(Việt Hải)*

## Bài T2/486

*Cho tam giác $ABC$ vuông cân tại $A$, trong tam giác lấy điểm $D$ sao cho $\widehat{ABD} = 15^\circ, \widehat{BAD} = 30^\circ$. Chứng minh rằng: a) $BD = \dfrac{BC}{2}$; b) $\widehat{BCD} > \widehat{ACD}$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/490/figures/hinh-07-01.svg' | relative_url }}" alt="Hình minh họa Bài T2/486">
</figure>

**Lời giải.** Kẻ $AE \perp BC \Rightarrow EA = EB = EC$. Về phía ngoài $\triangle ABC$ vẽ $\triangle BEF$ đều; khi đó $\triangle AEF$ cân tại $E$ có $\widehat{AEF} = 150^\circ \Rightarrow \widehat{EAF} = 15^\circ = \widehat{EAD} \Rightarrow A, D, F$ thẳng hàng.

a) Xét $\triangle BDF$ có $\widehat{DBF} = 30^\circ + 60^\circ = 90^\circ, \widehat{BFD} = 45^\circ$, nên $\triangle BDF$ vuông cân tại $B \Rightarrow BD = BF = BE = \dfrac{BC}{2}$.

b) Sử dụng bổ đề: *Trong $\triangle ABC$ có $AB < AC$ và trung tuyến $AM$ thì $\widehat{BAM} > \widehat{CAM}$.*
Do $\triangle BDE$ cân tại $B$ với $\widehat{DBE} = 30^\circ \Rightarrow \widehat{BED} = 75^\circ \Rightarrow \widehat{DEA} = 15^\circ = \widehat{DAE} \Rightarrow DA = DE$. Gọi $G = DF \cap BE$; $\triangle AGE$ vuông tại $E$ có $\widehat{EAG} = 15^\circ \Rightarrow \widehat{AGE} = 75^\circ = \widehat{DEG} \Rightarrow DE = DG$. Suy ra $DA = DG$. Xét $\triangle CAG$ có trung tuyến $CD$ và $\widehat{CGA} = 75^\circ > \widehat{CAG} = 60^\circ \Rightarrow CA > CG$, theo bổ đề ta có $\widehat{GCD} > \widehat{ACD}$, tức là $\widehat{BCD} > \widehat{ACD}$.
*(Nguyễn Thị Trường)*

## Bài T3/486

*Tìm nghiệm nguyên của phương trình $\sqrt{3x + 4} = \sqrt[3]{y^3 + 5y^2 + 7y + 4}$.*

**Lời giải.** Trước hết, nếu $a \in \mathbb{Z}, a \ge 0$ và $a\sqrt{a} \in \mathbb{Z}$ thì $\sqrt{a} \in \mathbb{Z}$ (vì nếu $a > 0$ và $a\sqrt{a} = b \in \mathbb{Z}$ thì $a = \dfrac{b^2}{a^2} \in \mathbb{Z}$, kéo theo $a \mid b$ nên $\sqrt{a} = \dfrac{b}{a} \in \mathbb{Z}$).

ĐK: $x \ge -\dfrac{4}{3}$. Lập phương hai vế: $(3x + 4)\sqrt{3x + 4} = y^3 + 5y^2 + 7y + 4$. Do $x, y \in \mathbb{Z}$ nên theo nhận xét trên, $\sqrt{3x + 4} = k \in \mathbb{Z}, k \ge 0$. Khi đó:
$$k^3 = y^3 + 5y^2 + 7y + 4.$$
Ta có $y^3 + 5y^2 + 7y + 4 = (y + 1)^3 + 2(y + 1)^2 + 1 > (y + 1)^3$ với mọi $y$, và $y^3 + 5y^2 + 7y + 4 = (y + 2)^3 - (y + 1)(y + 4) < (y + 2)^3$ khi $y < -4$ hoặc $y > -1$.
- Nếu $y < -4$ hoặc $y > -1$: $(y + 1)^3 < k^3 < (y + 2)^3$ (vô nghiệm).
- Thử $y \in \{-4, -3, -2, -1\}$: chỉ có $y = -3$ và $y = -1$ cho $k^3 = 1 \Rightarrow k = 1 \Rightarrow x = -1$.
Vậy phương trình có hai nghiệm nguyên $(x; y) \in \{(-1; -1), (-1; -3)\}$.
*(Phạm Thị Bạch Ngọc)*

## Bài T4/486

*Trên nửa đường tròn tâm $O$ đường kính $AB$ lấy hai điểm $E, F$ ($E$ thuộc cung $BF$). Điểm $P$ di động trên tia đối của tia $EB$, đường tròn ngoại tiếp $\triangle ABP$ cắt $BF$ tại $Q$. Gọi $R$ là trung điểm $PQ$. Chứng minh đường tròn đường kính $AR$ luôn đi qua một điểm cố định.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/490/figures/hinh-07-02.svg' | relative_url }}" alt="Hình minh họa Bài T4/486">
</figure>

**Lời giải.** Gọi $K$ là trung điểm $EF$ ($K$ cố định). Tứ giác $ABEF$ và $ABPQ$ nội tiếp nên $\widehat{APQ} = \widehat{ABQ} = \widehat{ABF} = \widehat{AEF}$ và $\widehat{AQP} = 180^\circ - \widehat{ABP} = 180^\circ - \widehat{ABE} = \widehat{AFE}$. Suy ra $\triangle AEF \sim \triangle APQ$ (g.g). Vì $K, R$ là trung điểm $EF, PQ$ nên $\triangle AFK \sim \triangle AQR \Rightarrow \dfrac{AF}{AK} = \dfrac{AQ}{AR}$ và $\widehat{RAK} = \widehat{QAF} \Rightarrow \triangle RAK \sim \triangle QAF$ (c.g.c). Do đó $\widehat{AKR} = \widehat{AFQ} = 90^\circ$, nên $K$ thuộc đường tròn đường kính $AR$.
*(Nguyễn Thanh Hồng)*

## Bài T5/486

*Giải hệ phương trình $\begin{cases} x^3 - 7x + \sqrt{x - 2} = y + 4 \\ y^3 - 7y + \sqrt{y - 2} = z + 4 \\ z^3 - 7z + \sqrt{z - 2} = x + 4. \end{cases}$*

**Lời giải.** ĐK: $x, y, z \ge 2$. Xét $f(t) = t^3 - 7t + \sqrt{t - 2}$ trên $[2; +\infty)$. Với $a, b \ge 2$ phân biệt:
$$f(a) - f(b) = (a - b)\left(a^2 + ab + b^2 - 7 + \frac{1}{\sqrt{a - 2} + \sqrt{b - 2}}\right),$$
vì $a^2 + ab + b^2 \ge 12 > 7$ nên $f$ đồng biến trên $[2; +\infty)$. Giả sử $x = \max(x, y, z)$; nếu $x > y$ thì $f(x) > f(y) \Rightarrow y > z \Rightarrow f(y) > f(z) \Rightarrow z > x$ (vô lí). Vậy $x = y = z$. Thay vào phương trình:
$$x^3 - 8x - 4 + \sqrt{x - 2} = 0 \Leftrightarrow (x - 3)\left(x^2 + 3x + 1 + \frac{1}{\sqrt{x - 2} + 1}\right) = 0 \Leftrightarrow x = 3.$$
Hệ có nghiệm duy nhất $(x; y; z) = (3; 3; 3)$.
*(Nguyễn Anh Dũng)*

## Bài T6/486

*Cho ba số thực không âm $a, b, c$ thỏa mãn $a + b + c = 3, a^2 + b^2 + c^2 = 5$. Chứng minh rằng $a^3b + b^3c + c^3a \le 8$.*

**Lời giải.** Giả sử $a = \max(a, b, c)$. Ta có $ab + bc + ca = \dfrac{3^2 - 5}{2} = 2$. Từ $5 - a^2 = b^2 + c^2 \le (b + c)^2 = (3 - a)^2$ suy ra $a \ge 2$ hoặc $a \le 1$; vì $a$ lớn nhất nên $a \ge 2$, kéo theo $b, c \le 1$. Khi đó:
$$\begin{aligned}
a^3b + b^3c + c^3a &\le a^3b + bc + ca = ab(a^2 - 1) + 2 \\
&\le \frac{1}{4}(a^2 + 4b^2)(a^2 - 1) + 2 \\
&\le \frac{1}{4}(5 + 3b^2)(4 - b^2) + 2 = 8 - \frac{1}{4}(1 - b^2)(4 - 3b^2) \le 8.
\end{aligned}$$
Đẳng thức xảy ra khi $(a, b, c)$ là hoán vị vòng quanh của $(2, 1, 0)$.
*(Vũ Đình Hòa)*

## Bài T7/486

*Giải phương trình $\dfrac{1}{4}\bigl(|\sin x|^n + |\cos x|^n\bigr) = \dfrac{|\sin x|^m + |\cos x|^m}{|\sin 2x|^k + 4|\cos 2x|^k}$ ($m, n, k \in \mathbb{N}, n \ge m, k \ge 2$).*

**Lời giải.** ĐK: nếu $m = 0$ thì $\sin x \cos x \ne 0 \Leftrightarrow x \ne k\dfrac{\pi}{2}$ ($k \in \mathbb{Z}$).
Với $0 \le a \le 1$ và $n \ge m$ thì $a^m \ge a^n$. Áp dụng ta có:
$$0 < |\sin x|^n + |\cos x|^n \le |\sin x|^m + |\cos x|^m,$$
$$0 < |\sin 2x|^k + 4|\cos 2x|^k \le 4\bigl(|\sin 2x|^2 + |\cos 2x|^2\bigr) = 4,$$
dấu bằng ở bất đẳng thức thứ hai xảy ra $\Leftrightarrow \sin 2x = 0 \Leftrightarrow x = k\dfrac{\pi}{2}$ ($k \in \mathbb{Z}$). Do đó:
$$\frac{1}{4}\bigl(|\sin x|^n + |\cos x|^n\bigr) \le \frac{|\sin x|^m + |\cos x|^m}{|\sin 2x|^k + 4|\cos 2x|^k}.$$
Vậy phương trình vô nghiệm nếu $m = 0$, và có duy nhất họ nghiệm $x = k\dfrac{\pi}{2}$ ($k \in \mathbb{Z}$) nếu $m > 0$.
*(Nguyễn Minh Đức)*

## Bài T8/486

*Cho tam giác $OAB$ có $\widehat{AOB} = 120^\circ, OA = b, OB = a$. Gọi $H$ là hình chiếu vuông góc của $O$ trên $AB$. Chứng minh rằng $a\cdot HA + b\cdot HB \le \sqrt{3}\,ab$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/490/figures/hinh-07-03.svg' | relative_url }}" alt="Hình minh họa Bài T8/486">
</figure>

**Lời giải.** Bất đẳng thức tương đương với:
$$\frac{HA}{b} + \frac{HB}{a} \le \sqrt{3} \Leftrightarrow \cos A + \cos B \le \sqrt{3} \Leftrightarrow 2\cos\frac{A + B}{2}\cos\frac{A - B}{2} \le \sqrt{3} \Leftrightarrow 2\cdot\frac{\sqrt{3}}{2}\cos\frac{A - B}{2} \le \sqrt{3} \Leftrightarrow \cos\frac{A - B}{2} \le 1.$$
Bất đẳng thức luôn đúng; đẳng thức xảy ra khi $\widehat{A} = \widehat{B} = 30^\circ$, tức $\triangle AOB$ cân tại $O$.
*(Hồ Quang Vinh)*

## Bài T9/486

*Chứng minh rằng tồn tại vô số số nguyên dương $n$ sao cho $2018^{n - 2017} - 1$ chia hết cho $n$.*

**Lời giải.** Chọn $n = 2017p$ với $p$ là số nguyên tố và $p > 2018$. Khi đó $2018^{n - 2017} - 1 = 2018^{2017(p - 1)} - 1$. Theo định lý Fermat nhỏ, $2018^{p - 1} \equiv 1 \pmod p \Rightarrow 2018^{2017(p - 1)} \equiv 1 \pmod p$. Lại có $2018 \equiv 1 \pmod{2017} \Rightarrow 2018^{2017(p - 1)} \equiv 1 \pmod{2017}$. Vì $(p, 2017) = 1$ nên $2018^{2017(p - 1)} - 1$ chia hết cho $2017p = n$. Do có vô số số nguyên tố $p > 2018$ nên có vô số số $n$ thỏa mãn.
*(Đặng Hùng Thắng — theo lời giải bạn Châu Minh Khánh, Vĩnh Long)*

## Bài T10/486

*Tìm tất cả các số tự nhiên $n$ để số $4^n + 15^{2n + 1} + 19^{2n}$ chia hết cho $18^{17} - 1$.*

**Lời giải.** Kí hiệu $B(a)$ là bội của $a$. Đặt $A = 4^n + 15^{2n + 1} + 19^{2n} = (2^{2n + 1} + 15^{2n + 1}) + (19^n + 2^n)(19^n - 2^n)$ (1).
Dùng khai triển nhị thức Newton với $15 = 17 - 2$ và $19 = 17 + 2$:
$$15^{2n + 1} + 2^{2n + 1} = 17\bigl[B(17) + (2n + 1)2^{2n}\bigr],$$
$$19^n - 2^n = 17\bigl[B(17) + n2^{n - 1}\bigr], \qquad 19^n + 2^n = B(17) + 2^{n + 1}.$$
Thay vào (1):
$$A = 17\bigl[B(17) + (2n + 1)2^{2n}\bigr] + 17\bigl[B(17) + n2^{2n}\bigr] = 17\bigl[B(17) + (3n + 1)2^{2n}\bigr].$$
Chú ý: nếu $17 \nmid (3n + 1)$ thì $17^2 \nmid A$ (tác giả lập luận $(3n+1, 17)=1$ dựa trên phép chia cho 3, tuy nhiên nếu xét chính xác $3n + 1 \equiv 0 \pmod{17}$ khi $n = 17k + 11$, cần kiểm tra thêm ước khác của $18^{17} - 1$; bản gốc kết luận $18^{17} - 1 = 17[B(17) + 17] \vdots 17^2$ và không tồn tại $n$).
*(Trần Hữu Nam)*

## Bài T11/486

*Tìm tất cả các hàm số $f: \mathbb{R} \to \mathbb{R}$ sao cho $f(0)$ là số hữu tỉ và $f(x + f^2(y)) = f^2(x + y), \forall x, y \in \mathbb{R}$ (1).*

**Lời giải.** Giả sử $f(0) = q \in \mathbb{Q}$. Kí hiệu $P(u, v)$ là phép thế $x = u, y = v$ vào (1).
- $P(x + y - q^2, 0)$ cho $f(x + y) = f^2(x + y - q^2)$ (2), suy ra $f(x) \ge 0, \forall x \in \mathbb{R}$.
- $P(x, y - q^2)$ cho $f(x + f(y)) = f^2(x + y - q^2) = f(x + y), \forall x, y \in \mathbb{R}$ (3).
- Từ (3) với $y = 0$: $f(x + q) = f(x) \Rightarrow f(x + mq) = f(x), \forall m \in \mathbb{N}$ (4).
- Từ (3) với $x = 0$: $f(f(y)) = f(y), \forall y \in \mathbb{R}$ (5).
- $P(x, 0)$ cho $f(x + q^2) = f^2(x) \Rightarrow f(x + nq^2) = (f(x))^{2^n}, \forall n \in \mathbb{N}$ (6).
Vì $q \in \mathbb{Q}$, tồn tại $m, n$ sao cho $mq = nq^2$ (với $q \ne 0$) hoặc $q = 0$, kết hợp (4), (6) suy ra $f(x) \in \{0, 1\}$.
- Nếu $f(0) = 1$: nếu $\exists u$ để $f(u) = 0$ thì $1 = f(0) = f(f(u)) = f(u) = 0$ (vô lí), nên $f(x) \equiv 1$.
- Nếu $f(0) = 0$: giả sử $\exists u$ để $f(u) = 1$, thế $x = y = \dfrac{1}{2}$ vào (3) và xét $f\left(\dfrac{1}{2}\right), f\left(-\dfrac{1}{2}\right) \in \{0, 1\}$ đều dẫn đến mâu thuẫn. Vậy $f(x) \equiv 0$.
Kết luận: $f(x) \equiv 0$ hoặc $f(x) \equiv 1$.
*(Nguyễn Văn Mậu)*

## Bài T12/486

*Cho tam giác $ABC$. Chứng minh rằng:*
$$\cos\frac{A}{2} + \cos\frac{B}{2} + \cos\frac{C}{2} \ge \sqrt{\frac{3}{2}}\left(\sqrt{\sin\frac{A}{2}} + \sqrt{\sin\frac{B}{2}} + \sqrt{\sin\frac{C}{2}}\right).$$

**Lời giải.** Đặt $x = \cos\dfrac{A}{2}, y = \cos\dfrac{B}{2}, z = \cos\dfrac{C}{2}$ và $m = \sin\dfrac{A}{2}, n = \sin\dfrac{B}{2}, p = \sin\dfrac{C}{2}$.
Ta có $2mx + 2ny + 2pz = \sin A + \sin B + \sin C = 4\cos\dfrac{A}{2}\cos\dfrac{B}{2}\cos\dfrac{C}{2} = 4xyz \Rightarrow \dfrac{m}{yz} + \dfrac{n}{zx} + \dfrac{p}{xy} = 2$.
Theo bất đẳng thức Bunyakovsky và $(x + y + z)^2 \ge 3(yz + zx + xy)$:
$$\frac{2}{3}(x + y + z)^2 \ge 2(yz + zx + xy) = \left(\frac{m}{yz} + \frac{n}{zx} + \frac{p}{xy}\right)(yz + zx + xy) \ge (\sqrt{m} + \sqrt{n} + \sqrt{p})^2.$$
Suy ra $x + y + z \ge \sqrt{\dfrac{3}{2}}(\sqrt{m} + \sqrt{n} + \sqrt{p})$. Đẳng thức xảy ra khi $\triangle ABC$ đều.
*(Nguyễn Minh Hà)*

## Bài L1/486

*Một con lắc lò xo nằm ngang gồm vật nặng $m = 100\text{ g}$, $k = 160\text{ N/m}$, $g = 10\text{ m/s}^2$. Tại vị trí cân bằng truyền cho vật vận tốc $v = 2\text{ m/s}$ theo phương ngang. Hệ số ma sát $\mu = 0{,}01$. Tìm tốc độ trung bình của vật trong suốt quá trình chuyển động.*

**Lời giải.** Bảo toàn năng lượng cho biên độ đầu tiên: $\dfrac{1}{2}kA_0^2 + \mu mg A_0 = \dfrac{1}{2}mv_0^2 \Rightarrow A_0 = 4{,}99\text{ cm}$.
Độ giảm biên độ mỗi nửa chu kì: $\Delta A = \dfrac{2\mu mg}{k} = 0{,}0125\text{ cm}$.
Số nửa chu kì $N$ thỏa $\dfrac{A_0}{\Delta A} - \dfrac{1}{2} \le N < \dfrac{A_0}{\Delta A} + \dfrac{1}{2} \Rightarrow 398{,}7 \le N < 399{,}7 \Rightarrow N = 399$.
Thời gian chuyển động: $t = N\dfrac{T}{2} + \dfrac{T}{4} = 31{,}36\text{ s}$.
Quãng đường: $S = A_0 + N(2A_0 - N\Delta A) = 1996{,}99\text{ cm}$.
Tốc độ trung bình: $\bar{v} = \dfrac{S}{t} = \dfrac{1996{,}99}{31{,}36} \approx 63{,}679\text{ cm/s}$.
*(Đinh Thị Thái Quỳnh)*

## Bài L2/486

*Đoạn mạch $R, L, C$ mắc nối tiếp có cường độ dòng điện $i = I_0\cos\left(100\pi t + \dfrac{\pi}{6}\right)\text{ (A)}$. Tính từ thời điểm cường độ dòng điện triệt tiêu, sau $\dfrac{1}{4}$ chu kì thì điện lượng chuyển qua tiết diện thẳng của mạch là bao nhiêu?*

**Lời giải.** Thời điểm nhỏ nhất $i = 0$: $t_1 = \dfrac{1}{300}\text{ s}$. Sau $\dfrac{T}{4}$: $t_2 = t_1 + \dfrac{T}{4} = \dfrac{1}{120}\text{ s}$.
Điện lượng chuyển qua tiết diện thẳng của mạch:
$$\Delta q = \int_{t_1}^{t_2} i\,dt = -\frac{I_0}{100\pi}\text{ (C)}.$$
*(Nguyễn Xuân Quang)*
