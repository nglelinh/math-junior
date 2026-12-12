---
layout: thtt_article
title: "Giải bài kỳ trước (Kỳ 582 — T1–T12, L1–L2)"
slug: "giai-bai-ky-truoc-582"
section: "Giải bài kỳ trước"
author: "Nhiều tác giả"
issue: 586
month: 4
year: 2026
magazine_pages: "25–34"
pages: "25–34"
lang: vi
permalink: /thtt/586/giai-bai-ky-truoc-582/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/586/photos/sec-giai-bai-ky-truoc.webp' | relative_url }}" alt="Chuyên mục Giải bài kỳ trước">
</figure>

## Bài T1/582

*Tìm tất cả các số tự nhiên $\overline{ab}$ (có hai chữ số) sao cho thỏa mãn:*

$$\overline{ab} + 5ab = (a + 3b)^2.$$

**Lời giải.** Giả sử các chữ số $a, b$ thỏa mãn $\overline{ab} + 5ab = (a + 3b)^2 \quad (*)$. Chữ số $a > 0$ vì nếu $a = 0$ thì số $\overline{ab}$ chỉ có một chữ số, trái giả thiết. Nếu $b = 0$ thì đẳng thức trên trở thành $10a = a^2$ với $a > 0$, suy ra $a = 10$ (loại). Vậy $b > 0$. Ta biến đổi $(*)$ như sau:

$$10a + b + 5ab = a^2 + 6ab + 9b^2,$$

$$\text{hay là } 9a - 9b^2 = a^2 + ab - a - b,$$

$$\text{hay là } 9(a - b^2) = a(a + b) - (a + b),$$

$$\text{hay là } 9(a - b^2) = (a + b)(a - 1) \quad (**).$$

- Nếu $a = 1$ thì $(**)$ trở thành $9(a - b^2) = 0$ nên $1 = b^2$, suy ra $b = 1$.
- Nếu $a > 1$ thì vế phải của $(**)$ lớn hơn $0$, do đó $a - b^2 > 0$ nên $b^2 < a \le 9$, suy ra $b$ chỉ có thể là $1$ hoặc $2$.
  - Với $b = 1$ thì từ $(**)$ có $9(a - 1) = (a + 1)(a - 1)$, do $a > 1$ nên $9 = a + 1$, suy ra $a = 8$.
  - Với $b = 2$ thì từ $(**)$ có $9(a - 4) = (a + 2)(a - 1)$, do $a > 1$ nên $a > 4$, mà $3$ là ước số của $a + 2$ hoặc $a - 1$, từ đó $a = 7$, nhưng số này không thỏa mãn $9(a - 4) = (a + 2)(a - 1)$.

Thử lại với cặp số $(a; b)$ bằng $(1; 1)$ và $(8; 1)$ ta thấy đều thỏa mãn. Vậy bài toán có hai nghiệm là $\overline{ab}$ bằng $11$ và $81$.

*Nhận xét.* Việc biến đổi đẳng thức ở giả thiết về dạng $(**)$ giúp giảm bớt phép thử các giá trị của các chữ số thập phân $a, b$. Tuyên dương các bạn có lời giải đúng (Hà Nội, Nghệ An, Đà Nẵng, Quảng Ngãi).
*(Nguyễn Việt Hải)*

## Bài T2/582

*Số Palindrome là số nguyên dương đọc xuôi hay đọc ngược đều giống nhau. Ví dụ: $323$ là số Palindrome có $3$ chữ số; $2552$ là số Palindrome có $4$ chữ số; $47974$ là số Palindrome có $5$ chữ số. Hỏi số Palindrome có $5$ chữ số nhỏ nhất là bội số của $99$ là bao nhiêu?*

**Lời giải.** Theo định nghĩa số Palindrome, ta viết số cần tìm dưới dạng: $X = \overline{abcba}$.

Và theo định nghĩa về cấu tạo số, ta có:

$$X = 10000a + 1000b + 100c + 10b + a = 99(101a + 10b + c) + 20b + 2a + c.$$

Theo giả thiết của bài toán $X \;\vdots\; 99$, do $99(101a + 10b + c) \;\vdots\; 99$ nên $20b + 2a + c$ phải là một bội số của $99$ sao cho $a \in \{1; 2; 3; \ldots; 9\}$ và càng bé càng tốt.

Ta có: $20b + 2a + c \le 20 \cdot 9 + 2 \cdot 9 + 9 = 207$ và $20b + 2a + c > 0$ nên để $20b + 2a + c$ là một bội số của $99$ thì $20b + 2a + c = 99$ hoặc $20b + 2a + c = 198$.

- Khi $20b + 2a + c = 99$, suy ra $b = 4$. Khi đó $2a + c = 19$, tìm được $a \ne 0$ nhỏ nhất là $a = 5$, suy ra $c = 9$. Vậy tìm được số Palindrome là $X = \overline{abcba} = 54945$.
- Khi $20b + 2a + c = 198$, suy ra $b = 9$. Khi đó $2a + c = 18$. Vì $a \ne 0$ nhỏ nhất có thể nên có $a = 5$, suy ra $c = 8$. Vậy tìm được số Palindrome là $X = \overline{abcba} = 59895$.

So sánh hai số Palindrome trên ta được số cần tìm là $54945$.

*Nhận xét.* Mấu chốt của bài toán này là chuyển đổi các đặc điểm ngôn ngữ (số Palindrome, bội số) thành mối quan hệ giữa các chữ số (cấu tạo số) sau đó dùng phương pháp thử chọn có hệ thống để tìm kết quả tối ưu. Tuyên dương các bạn có lời giải tốt (Quảng Ngãi, Nghệ An, Hà Nội).
*(Trần Thị Kim Thanh)*

## Bài T3/582

*Cho đa thức $f(x)$ bậc ba có hệ số cao nhất là một số nguyên dương thỏa mãn $f(2024) = 3$ và $f(2025) = 5$. Chứng minh $f(2026) - f(2023)$ là hợp số.*

**Lời giải.** *(Của Hồ Đại Việt và nhiều bạn)* Đặt $g(x) = f(x) + ax + b$ với $g(2024) = g(2025) = 0$.

Khi ấy:

$$\begin{cases} g(2024) = f(2024) + 2024a + b = 0 \\ g(2025) = f(2025) + 2025a + b = 0 \end{cases}$$

Vì $f(2024) = 3;\; f(2025) = 5$ nên

$$\begin{cases} 3 + 2024a + b = 0 \\ 5 + 2025a + b = 0 \end{cases}$$

Suy ra $a = -2$ và $b = 4045$. Vậy $g(x) = f(x) - 2x + 4045$.

Vì $f(x)$ là đa thức bậc ba nên $g(x)$ cũng là đa thức bậc ba. Vì $g(2024) = g(2025) = 0$ nên $g(x) = k(x - 2024)(x - 2025)(x - x_0)$, trong đó $k \in \mathbb{Z}^+$ là hệ số cao nhất của $f(x)$ và $x_0$ là nghiệm còn lại của $g(x)$. Ta có:

$$f(x) = g(x) + 2x - 4045 = k(x - 2024)(x - 2025)(x - x_0) + 2x - 4045.$$

Vậy:

$$\begin{cases} f(2026) = k \cdot 2 \cdot 1 \cdot (2026 - x_0) + 2 \cdot 2026 - 4045 \\ f(2023) = k \cdot (-1)(-2)(2023 - x_0) + 2 \cdot 2023 - 4045 \end{cases}$$

Do đó: $f(2026) - f(2023) = 2k(2026 - 2023) + 6 = 6(k + 1)$.

Do $k \in \mathbb{Z}^+$ nên $(k + 1) \in \mathbb{Z}^+$ và $f(2026) - f(2023) = 6(k + 1)$ là hợp số.

*Nhận xét.* Bài này tương đối dễ nên đa số bạn THCS tham gia giải và giải đúng. Tuyên dương các bạn có lời giải đúng (Cộng hòa Áo, Hà Nội, Lâm Đồng, Nghệ An, Phú Thọ, Quảng Ngãi, Thanh Hóa, TP. Hồ Chí Minh).
*(Tạ Duy Phượng)*

## Bài T4/582

*Cho đường tròn $(O; R)$ có hai đường kính $AB \perp CD$. Gọi $E$ là điểm di động trên cung nhỏ $BC$. $AE$ cắt $DB$ tại $F$, $DE$ cắt $AC$ tại $G$, $BE$ cắt $OC$ tại $H$, $CE$ cắt $OB$ tại $I$, $HG$ cắt $IF$ tại $K$. Chứng minh:*
a) *Tích $FI \cdot GH$ luôn không đổi.*
b) *$EK$ luôn đi qua một điểm cố định.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/586/figures/art07-fig01.svg' | relative_url }}" alt="Hình vẽ Bài T4/582">
</figure>

a) Ta có $ABCD$ là hình vuông, và $BC = R\sqrt{2}$. Theo tính chất góc nội tiếp, ta có $\widehat{AEC} = \widehat{ABD} = 45^\circ$. Do đó $\triangle AEI \backsim \triangle ABF$ (g.g), suy ra $\dfrac{AE}{AB} = \dfrac{AI}{AF}$, dẫn tới $\dfrac{AE}{AI} = \dfrac{AB}{AF}$.

Từ đó suy ra $\triangle AEB \backsim \triangle AIF$ (c.g.c), nên $\widehat{AIF} = \widehat{AEB} = 90^\circ$.

Hoàn toàn tương tự: $\widehat{DHG} = 90^\circ$. Do đó các tam giác $HCG, IBF$ vuông cân, suy ra $IF = IB$ và $GH = CH$.

Tứ giác $OEID$ nội tiếp đường tròn đường kính $ID$ nên $\widehat{EIO} = \widehat{EDO}$, kết hợp với $\widehat{CBI} = \widehat{DOE} = 135^\circ$ ta có $\triangle CBI \backsim \triangle EOD$, dẫn tới $BI = BC = R\sqrt{2}$. Tương tự $CH = CB = R\sqrt{2}$.

Vậy $IF \cdot GH = BI \cdot CH = 2R^2$ (không đổi).

b) Hạ $EP \perp AB$ tại $P$, $EQ \perp CD$ tại $Q$. Tiếp tuyến tại $B$ của đường tròn $(O)$ cắt $EK$ tại $M$.

Ta có: $MB \parallel EP \parallel IK$, do đó $\dfrac{PB}{PI} = \dfrac{EM}{EK}$.

Lại có: $\dfrac{PB}{PI} = \dfrac{\cot \widehat{EBP}}{\cot \widehat{EIP}} = \dfrac{\cot \widehat{HEQ}}{\cot \widehat{CEQ}} = \dfrac{CQ}{QH}$. Từ đó $\dfrac{EM}{EK} = \dfrac{QC}{QH}$.

Suy ra $MC \parallel QE$, nên $MC \perp CD$. Vậy điểm $M$ là giao hai tiếp tuyến tại $B$ và $C$ của đường tròn $(O)$, nên $M$ cố định. Do đó $EK$ luôn đi qua điểm $M$ cố định.

*Nhận xét.* Lời giải trên dựa theo bạn Mai Phú Khang (TP. Hồ Chí Minh); ngoài ra bạn Trịnh Tuấn Kiệt (Quảng Ninh) cũng cho lời giải tốt.
*(Nguyễn Thanh Hồng)*

## Bài T5/582

*Cho $x, y, z$ là ba số thực thỏa mãn $\lvert x \rvert \le 3,\; \lvert y \rvert \le 3,\; \lvert z \rvert \le 3$. Tìm giá trị lớn nhất của biểu thức*

$$P = \left\lvert \frac{x}{x^2 + 16} + \frac{y}{y^2 + 16} + \frac{z}{z^2 + 16} \right\rvert.$$

**Lời giải.** Ta có:

$$\left\lvert \frac{x}{x^2 + 16} + \frac{y}{y^2 + 16} + \frac{z}{z^2 + 16} \right\rvert \le \left\lvert \frac{x}{x^2 + 16} \right\rvert + \left\lvert \frac{y}{y^2 + 16} \right\rvert + \left\lvert \frac{z}{z^2 + 16} \right\rvert$$

hay

$$P \le \frac{\lvert x \rvert}{x^2 + 16} + \frac{\lvert y \rvert}{y^2 + 16} + \frac{\lvert z \rvert}{z^2 + 16} \quad (*).$$

Dấu bằng xảy ra khi $x, y, z$ cùng dấu.

Ta có: $\lvert x \rvert \le 3 \Rightarrow \lvert x \rvert - 3 \le 0$ và $3\lvert x \rvert - 16 < 0$

$$\Rightarrow (\lvert x \rvert - 3)(3\lvert x \rvert - 16) \ge 0 \Rightarrow 3(x^2 + 16) \ge 25\lvert x \rvert$$

hay $\dfrac{\lvert x \rvert}{x^2 + 16} \le \dfrac{3}{25} \quad (1)$. Dấu bằng xảy ra khi $\lvert x \rvert = 3$.

Tương tự ta có: $\dfrac{\lvert y \rvert}{y^2 + 16} \le \dfrac{3}{25} \quad (2)$ (dấu bằng khi $\lvert y \rvert = 3$) và $\dfrac{\lvert z \rvert}{z^2 + 16} \le \dfrac{3}{25} \quad (3)$ (dấu bằng khi $\lvert z \rvert = 3$).

Từ $(*), (1), (2), (3)$ ta có $P \le \dfrac{9}{25}$. Dấu bằng xảy ra khi $x = y = z = 3$ hoặc $x = y = z = -3$.

Vậy giá trị lớn nhất của biểu thức $P = \dfrac{9}{25}$, đạt được khi $x = y = z = 3$ hoặc $x = y = z = -3$.

*Nhận xét.* Tuyên dương các bạn có lời giải đúng (Cộng hòa Áo, Lâm Đồng, Nghệ An, Thanh Hóa).
*(Trịnh Hoài Dương)*

## Bài T6/582

*Chứng minh rằng trong biểu diễn thập phân của số $(9 + 4\sqrt{5})^{2025}$ thì đằng sau dấu phẩy có ít nhất $2025$ chữ số $9$.*

**Lời giải.** Đặt $a = 9 + 4\sqrt{5};\; b = 9 - 4\sqrt{5}$. Ta có: $0 < b < 1$ và $ab = (9 + 4\sqrt{5})(9 - 4\sqrt{5}) = 81 - 80 = 1$.

Theo công thức khai triển nhị thức Newton, ta có:

$$a^{2025} = (9 + 4\sqrt{5})^{2025} = \sum_{k=0}^{2025} C_{2025}^k \cdot 9^{2025-k} \cdot (4\sqrt{5})^k,$$

$$b^{2025} = (9 - 4\sqrt{5})^{2025} = \sum_{k=0}^{2025} C_{2025}^k \cdot 9^{2025-k} \cdot (-4\sqrt{5})^k.$$

Xét $S = a^{2025} + b^{2025} = \sum_{k=0}^{2025} C_{2025}^k \cdot 9^{2025-k} \cdot \left((4\sqrt{5})^k + (-4\sqrt{5})^k\right)$.

Nhận thấy

$$(4\sqrt{5})^k + (-4\sqrt{5})^k = \begin{cases} 0 & \text{khi } k = 2n + 1 \\ 2 \cdot 80^n & \text{khi } k = 2n \end{cases}$$

với $n$ là số tự nhiên. Do đó $S$ là số nguyên dương. Từ $S = a^{2025} + b^{2025}$ suy ra $a^{2025} = S - b^{2025}$.

Mà $0 < b = 9 - 4\sqrt{5} = \dfrac{1}{9 + 4\sqrt{5}} < \dfrac{1}{10}$ nên $0 < b^{2025} < \dfrac{1}{10^{2025}}$.

Do đó trong biểu diễn thập phân của $b^{2025}$ có ít nhất $2025$ chữ số $0$ đằng sau dấu phẩy.

Lại có $S - \dfrac{1}{10^{2025}} < S - b^{2025} = (9 + 4\sqrt{5})^{2025} < S$ (với $S$ là số nguyên dương). Vậy trong biểu diễn thập phân của $(9 + 4\sqrt{5})^{2025}$ có ít nhất $2025$ chữ số $9$ sau dấu phẩy.

*Nhận xét.* Có thể chứng minh $S_n = a^n + b^n$ là số nguyên dương bằng quy nạp qua $S_{n+2} = 18S_{n+1} - S_n$ với $S_0 = 2, S_1 = 18$, và tổng quát hóa cho mọi $n \in \mathbb{N}^*$. Tuyên dương các bạn có lời giải tốt (Hưng Yên, Hà Nội, Hà Tĩnh, Thanh Hóa, An Giang, Quảng Trị, Lâm Đồng, Cộng hòa Áo).
*(Phạm Thị Bạch Ngọc)*

## Bài T7/582

*Giải phương trình:*

$$2026^{\sqrt{x}} = 2024 + \log_{2025}\!\left(2024 + \sqrt{x}\log_{2025} 2026\right) \quad (1).$$

**Lời giải.** ĐK: $x \ge 0$. Ta thấy $x = 0$ không là nghiệm PT nên ta xét bài toán với điều kiện $x > 0$.

Đặt $u = 2026^{\sqrt{x}} \ge 1$, PT $(1)$ trở thành:

$$u = 2024 + \log_{2025}(2024 + \log_{2025} u) \quad (2).$$

Đặt $v = 2024 + \log_{2025} u \ge 2024$ thì ta có hệ phương trình:

$$\begin{cases} u = 2024 + \log_{2025} v \\ v = 2024 + \log_{2025} u \end{cases}$$

Suy ra: $u - v = \log_{2025} v - \log_{2025} u \Leftrightarrow u + \log_{2025} u = v + \log_{2025} v \Leftrightarrow u = v$ (do hàm $f(t) = t + \log_{2025} t$ đồng biến trên tập xác định).

Do đó $(2)$ tương đương với: $u = 2024 + \log_{2025} u \Leftrightarrow u - \log_{2025} u - 2024 = 0 \quad (3)$.

Xét hàm số $g(t) = t - \log_{2025} t - 2024$ có:

$$g'(t) = 1 - \frac{1}{t \ln 2025} = \frac{t \ln 2025 - 1}{t \ln 2025} > 0, \quad \forall t \ge 1.$$

Do đó hàm số $g(t)$ đồng biến trên nửa khoảng $[1; +\infty)$. Vậy PT $(3)$ có nghiệm duy nhất $u \ge 1$. Hơn nữa ta thấy $g(2025) = 0$ nên PT $(3)$ có nghiệm duy nhất $u = 2025$. Do đó:

$$(1) \Leftrightarrow 2026^{\sqrt{x}} = 2025 \Leftrightarrow \sqrt{x} = \log_{2026} 2025 \Leftrightarrow x = (\log_{2026} 2025)^2.$$

*Nhận xét.* Tuyên dương các bạn có lời giải đúng (Hưng Yên, Nghệ An, Hà Tĩnh, Quảng Trị, TP. Hồ Chí Minh, Lâm Đồng, Vĩnh Long, An Giang).
*(Trần Hữu Nam)*

## Bài T8/582

*Cho điểm $B$ nằm trong đoạn thẳng $AC$. Chứng minh rằng*

$$d(B, m) \le \max\{d(A, m), d(C, m)\}$$

*với $m$ là đường thẳng bất kỳ trong không gian.*

**Lời giải.**

*Cách 1 (Theo tác giả bài toán).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/586/figures/art07-fig02.svg' | relative_url }}" alt="Hình vẽ Bài T8/582">
</figure>

Gọi $(P)$ là mặt phẳng bất kì chứa đường thẳng $m$. Các điểm $A', B', C'$ theo thứ tự là hình chiếu vuông góc của $A, B, C$ trên $(P)$ và $H, I, K$ theo thứ tự là hình chiếu vuông góc của $A', B', C'$ trên $m$.

Rõ ràng $d(A; m) = AH$, $d(B; m) = BI$, $d(C; m) = CK$.

Qua $A$ dựng đường thẳng $m'$ song song với $m$ và gọi các điểm $I', K'$ thuộc $m'$ sao cho $II', KK'$ đều song song với $HA$.

Ta có $\dfrac{BA}{BC} = \dfrac{B'A'}{B'C'} = \dfrac{IH}{IK} = \dfrac{I'A}{I'K'}$ nên $BI' \parallel CK'$.

Do $B$ nằm trên đoạn thẳng $AC$ nên có thể dựng $T$ trên đoạn thẳng $K'C$ sao cho $BT \parallel AK'$. Khi đó $I'BTK'$ là hình bình hành. Mà $I'K'KI$ cũng là hình bình hành nên $\overrightarrow{BT} = \overrightarrow{I'K'} = \overrightarrow{IK}$. Vậy $BI = KT$.

Xét tam giác $KK'C$ có $T$ nằm trên đoạn thẳng $K'C$ nên $KT \le \max\{KK', KC\}$.

Mà $KT = d(B; m)$, $KK' = AH = d(A; m)$, $KC = d(C; m)$ nên ta có điều phải chứng minh.

*Cách 2 (Theo một số bạn).* Ta sử dụng công thức tính khoảng cách từ một điểm đến một đường thẳng trong không gian: với $P$ là một điểm bất kì nằm trên đường thẳng $m$ và $\vec{u}$ là một vectơ chỉ phương của $m$, khi đó $d(A; m) = \dfrac{\lvert [\overrightarrow{PA}, \vec{u}] \rvert}{\lvert \vec{u} \rvert}$.

Do $B$ nằm giữa $A$ và $C$ nên tồn tại số thực $k \in [0; 1]$ sao cho $\overrightarrow{PB} = k\overrightarrow{PC} + (1 - k)\overrightarrow{PA}$. Ta có:

$$d(B; m) = \frac{\lvert [\overrightarrow{PB}, \vec{u}] \rvert}{\lvert \vec{u} \rvert} = \frac{\lvert [k\overrightarrow{PC} + (1 - k)\overrightarrow{PA}, \vec{u}] \rvert}{\lvert \vec{u} \rvert} = \frac{\lvert [k\overrightarrow{PC}, \vec{u}] + [(1 - k)\overrightarrow{PA}, \vec{u}] \rvert}{\lvert \vec{u} \rvert}.$$

Suy ra:

$$\begin{aligned}
d(B; m) &\le \frac{k\lvert [\overrightarrow{PC}, \vec{u}] \rvert}{\lvert \vec{u} \rvert} + \frac{(1 - k)\lvert [\overrightarrow{PA}, \vec{u}] \rvert}{\lvert \vec{u} \rvert} = k d(C; m) + (1 - k)d(A; m) \\
&\le k\max\{d(C; m), d(A; m)\} + (1 - k)\max\{d(C; m), d(A; m)\} = \max\{d(C; m), d(A; m)\}.
\end{aligned}$$

*Nhận xét.* Tuyên dương các bạn có lời giải đúng (Hưng Yên, Hà Tĩnh).
*(Nguyễn Văn Linh)*

## Bài T9/582

*Cho biểu thức $P = \dfrac{36a}{b + c} + \dfrac{7b}{c + a} + \dfrac{c}{a + b}$, trong đó $a, b, c$ là các số thực thỏa mãn điều kiện $a + b > 0,\; b + c > 0,\; c + a > 0$. Tìm giá trị của $a$ khi biểu thức $P$ đạt giá trị nhỏ nhất và $a + b + c = 1$.*

**Lời giải.**

*Cách 1.* Đặt $b + c = x,\; c + a = y,\; a + b = z$. Khi đó $a = \dfrac{y + z - x}{2},\; b = \dfrac{z + x - y}{2},\; c = \dfrac{x + y - z}{2}$ và biểu thức $P$ trở thành:

$$\begin{aligned}
P &= \frac{18(y + z - x)}{x} + \frac{7(z + x - y)}{2y} + \frac{x + y - z}{2z} \\
&= \left(\frac{18y}{x} + \frac{7x}{2y}\right) + \left(\frac{7z}{2y} + \frac{y}{2z}\right) + \left(\frac{x}{2z} + \frac{18z}{x}\right) - 18 - \frac{7}{2} - \frac{1}{2} \\
&\ge 2\sqrt{\frac{18 \cdot 7}{2}} + 2\sqrt{\frac{7}{2 \cdot 2}} + 2\sqrt{\frac{18}{2}} - 22 = 7\sqrt{7} - 16.
\end{aligned}$$

Đẳng thức xảy ra $\Leftrightarrow \begin{cases} 7x^2 = 36y^2 \\ y^2 = 7z^2 \\ x^2 = 36z^2 \end{cases}$ hay $\dfrac{x}{6} = \dfrac{y}{\sqrt{7}} = \dfrac{z}{1} = \dfrac{x + y + z}{7 + \sqrt{7}} = \dfrac{2}{7 + \sqrt{7}}$.

Nghĩa là $x = \dfrac{12}{7 + \sqrt{7}},\; y = \dfrac{2\sqrt{7}}{7 + \sqrt{7}},\; z = \dfrac{2}{7 + \sqrt{7}}$.

Do đó: $a = \dfrac{\sqrt{7} - 5}{7 + \sqrt{7}} = \dfrac{2}{\sqrt{7}} - 1$, $b = \dfrac{7 - \sqrt{7}}{7 + \sqrt{7}} = \dfrac{4 - \sqrt{7}}{3}$, $c = \dfrac{5 + \sqrt{7}}{7 + \sqrt{7}} = \dfrac{14 + \sqrt{7}}{21}$.

*Cách 2.* Áp dụng BĐT Schwarz ta được:

$$\begin{aligned}
P + 44 &= \frac{36a}{b + c} + 36 + \frac{7b}{c + a} + 7 + \frac{c}{a + b} + 1 \\
&= \frac{36(a + b + c)}{b + c} + \frac{7(a + b + c)}{c + a} + \frac{a + b + c}{a + b} \\
&= (a + b + c)\left(\frac{36}{b + c} + \frac{7}{c + a} + \frac{1}{a + b}\right) \\
&\ge (a + b + c) \cdot \frac{(6 + \sqrt{7} + 1)^2}{(b + c) + (c + a) + (a + b)} = \frac{(7 + \sqrt{7})^2}{2} = 28 + 7\sqrt{7}.
\end{aligned}$$

Từ đây suy ra $P \ge 7\sqrt{7} - 16$. Đẳng thức xảy ra khi và chỉ khi $\dfrac{6}{b + c} = \dfrac{\sqrt{7}}{c + a} = \dfrac{1}{a + b} = \dfrac{7 + \sqrt{7}}{2(a + b + c)} = \dfrac{7 + \sqrt{7}}{2}$, từ đây cũng tìm được bộ $(a, b, c)$ như ở cách 1.

*Nhận xét.* Tuyên dương các bạn có lời giải tốt (Cộng hòa Áo, Hà Nội, TP. Hồ Chí Minh, Thanh Hóa, An Giang, Hưng Yên, Hà Tĩnh, Quảng Trị, Phú Thọ, Tây Ninh, Lâm Đồng).
*(Nguyễn Việt Hùng)*

## Bài T10/582

*Cho dãy các đa thức $(P_n(x))_{n=0}^{+\infty}$ thỏa mãn $P_0(x) = 0,\; P_1(x) = x + 2$ và*

$$P_n(x) = 2P_{n-1}(x)\bigl(P_{n-1}(x) + 1\bigr)\bigl(2P_{n-2}(x) + 1\bigr) + P_{n-2}(x), \quad \forall n \in \mathbb{N},\; n \ge 2.$$

*Chứng minh rằng với mọi số nguyên dương $k, m$, nếu $k \mid m$ thì $P_k(x) \mid P_m(x)$.*

**Lời giải.** *(Dựa theo lời giải của bạn Trần Đức Phát, THPT chuyên Võ Nguyên Giáp, Quảng Trị)*

Đặt $U_n(x) = 2P_n(x) + 1$ với mỗi số tự nhiên $n$ và để cho gọn ta kí hiệu $U_n, P_n$ thay cho $U_n(x), P_n(x)$. Từ cách xác định của $P_n$ ta có: $U_0 = 1$, $U_1 = 2(x + 2) + 1 = 2x + 5$ và

$$\begin{aligned}
U_n &= 2P_n + 1 = 4P_{n-1}(P_{n-1} + 1)(2P_{n-2} + 1) + 2P_{n-2} + 1 \\
&= \left[4P_{n-1}(P_{n-1} + 1) + 1\right](2P_{n-2} + 1) = (2P_{n-1} + 1)^2(2P_{n-2} + 1) = U_{n-1}^2 U_{n-2}.
\end{aligned}$$

Ta chứng minh bằng quy nạp rằng $U_n = (2x + 5)^{a_n} \quad (1)$ với mọi số tự nhiên $n$, trong đó dãy số nguyên $(a_n)$ xác định bởi: $a_0 = 0,\; a_1 = 1,\; a_n = 2a_{n-1} + a_{n-2},\; \forall n \ge 2$.

Thật vậy, $(1)$ đúng với $n = 0$ và $n = 1$. Giả sử $(1)$ đúng đến $n - 1$. Khi đó:

$$U_n = U_{n-1}^2 U_{n-2} = (2x + 5)^{2a_{n-1}}(2x + 5)^{a_{n-2}} = (2x + 5)^{2a_{n-1} + a_{n-2}} = (2x + 5)^{a_n}.$$

Như vậy $(1)$ đúng với mọi số tự nhiên $n$. Suy ra $P_n(x) = \dfrac{(2x + 5)^{a_n} - 1}{2}$ với mọi số tự nhiên $n$.

Đặt $m = qk$ với $q$ là số nguyên dương. Ta chỉ cần chứng minh $a_k \mid a_{qk} \quad (3)$, khi đó $(2x + 5)^{a_k} - 1 \mid (2x + 5)^{a_{qk}} - 1 = (2x + 5)^{a_m} - 1$ nên $P_k(x) \mid P_m(x)$.

Nhận xét rằng: $a_{m+n} = a_m a_{n+1} + a_{m-1} a_n \quad (2)$ với mọi số tự nhiên $m, n$ và $m \ge 1$. Thật vậy, ta chứng minh $(2)$ bằng quy nạp theo $n$.
- Với $n = 0$: $a_{m+0} = a_m \cdot 1 + a_{m-1} \cdot 0 = a_m a_1 + a_{m-1} a_0$.
- Với $n = 1$: $a_{m+1} = 2a_m + a_{m-1} = a_m a_2 + a_{m-1} a_1$.
- Giả sử $(2)$ đúng đến $n$. Khi đó:

$$\begin{aligned}
a_{m+(n+1)} &= 2a_{m+n} + a_{m+n-1} = 2(a_m a_{n+1} + a_{m-1}a_n) + (a_m a_n + a_{m-1}a_{n-1}) \\
&= a_m(2a_{n+1} + a_n) + a_{m-1}(2a_n + a_{n-1}) = a_m a_{n+2} + a_{m-1}a_{n+1}.
\end{aligned}$$

Như vậy $(2)$ được chứng minh.

Bây giờ ta chứng minh $(3)$ bằng quy nạp theo $q$. Hiển nhiên $(3)$ đúng với $q = 1$. Giả sử $(3)$ đúng với $q$, tức là $a_k \mid a_{qk}$. Mà theo $(2)$ ta có $a_{(q+1)k} = a_{qk + k} = a_{qk}a_{k+1} + a_{qk-1}a_k$ nên $a_k \mid a_{(q+1)k}$. Chứng minh hoàn tất.

*Nhận xét.* Tuyên dương các bạn có lời giải đúng (Hà Tĩnh, An Giang, Lâm Đồng, Gia Lai).
*(Hoàng Ngọc Minh)*

## Bài T11/582

*Tìm tất cả các hàm số $f : \mathbb{N}^* \to \mathbb{N}^*$ tăng ngặt thỏa mãn:*

$$n f(f(n)) = (f(n))^2, \quad \forall n \in \mathbb{N}^*.$$

**Lời giải.** *(Của đa số các bạn)* Từ điều kiện bài toán suy ra: $\dfrac{f(f(n))}{f(n)} = \dfrac{f(n)}{n},\; \forall n \in \mathbb{N}^*$.

Xét $g(n) := \dfrac{f(n)}{n}$ ta thu được: $g(n) = g(f(n)) = g(f^2(n)) = g(f^m(n)),\; \forall m, n \in \mathbb{N}^* \quad (1)$.

Ta chứng minh $g(n) \in \mathbb{N}^*,\; \forall n \in \mathbb{N}^*$. Giả sử với $n \in \mathbb{N}^*$ ta có $g(n) = \dfrac{p}{q}$ với $p, q \in \mathbb{N}^*,\; q > 1,\; (p, q) = 1$ thì theo $(1)$ suy ra:

$$f^m(n) = \left(\frac{p}{q}\right)^m n, \quad \forall m \in \mathbb{N}^*.$$

Vì $f^m(n) \in \mathbb{N}^*$ nên $n$ chia hết cho $q^m$ với mọi $m \in \mathbb{N}^*$, điều này là không thể xảy ra. Vậy nên $q = 1$ và $g(n) \in \mathbb{N}^*,\; \forall n \in \mathbb{N}^*$.

- Nếu $g(n) = 1$ với mọi $n \in \mathbb{N}^*$ thì $f(n) = n$ với mọi $n \in \mathbb{N}^*$, thỏa mãn điều kiện bài ra.
- Giả sử xảy ra $g(n) = a$ với $a > 1$ ứng với $n$ nguyên dương nào đó. Gọi $N$ là số nguyên dương nhỏ nhất để $f(N) = aN$. Khi đó, do tính tăng ngặt của $f(n)$ thì $f(n) = n$ ứng với mọi $1 \le n < N$.

Mặt khác, từ đẳng thức $g(n) = g(f(n))$ suy ra $g(n) = a$ với mọi $n \ge N$. Thật vậy, nếu tồn tại $n_1, n_2 \in \mathbb{N}^*,\; n_1 \ne n_2$ và $g(n_1) = b_1,\; g(n_2) = b_2$ với $b_1 < b_2$ thì ta chọn số nguyên $k$ sao cho $b_1^k n_1 > n_2$ thì $f^m(b_1^k n_1) > f^m(n_2)$ nên $b_1^{k+m} n_1 > b_2^m n_2$ với mọi $m \in \mathbb{N}^*$, mâu thuẫn.

Vậy nên $f(n) = an$ với mọi $n \ge N$.

**Kết luận:**

$$f(n) = \begin{cases} n & \text{khi } n < N \\ an & \text{khi } n \ge N \end{cases}$$

với $a, N \in \mathbb{N}^*$.

*Nhận xét.* Tuyên dương các bạn có lời giải đúng (Gia Lai, Hà Tĩnh, Lâm Đồng, Nghệ An).
*(Nguyễn Văn Mậu)*

## Bài T12/582

*Cho tam giác $ABC$ không cân nội tiếp đường tròn $(O)$ và ngoại tiếp đường tròn $(I)$. Các đường thẳng $AI, BI, CI$ cắt lại $(O)$ tương ứng tại $D, E, F$. Gọi $D', E', F'$ lần lượt đối xứng với $D, E, F$ tương ứng qua $BC, CA, AB$.*
a) *Chứng minh các tam giác $ABC$ và $D'E'F'$ có chung tâm đường tròn Euler.*
b) *Giả sử các đường thẳng $ID', IE', IF'$ lần lượt cắt $BC, CA, AB$ tương ứng tại $X, Y, Z$. Chứng minh $X, Y, Z$ cùng nằm trên đường thẳng vuông góc với đường thẳng Euler của tam giác $D'E'F'$.*

**Lời giải.** Trong lời giải này đường tròn đi qua ba điểm $U, V, W$ được kí hiệu là $(UVW)$; tiếp tuyến với đường tròn $(O)$ tại $U$ được kí hiệu là $UU$.

a) Ta cần năm bổ đề, trong đó ta chỉ chứng minh bổ đề 2, các bổ đề còn lại là quen thuộc, không trình bày cách chứng minh ở đây.

- **Bổ đề 1.** *Cho tam giác $ABC$, $(O)$ là đường tròn ngoại tiếp, $I$ là tâm đường tròn nội tiếp. $D, E, F$ theo thứ tự là giao điểm thứ hai của $AI, BI, CI$ và $(O)$. Khi đó $I$ là trực tâm của tam giác $DEF$.*
- **Bổ đề 2.** *Cho tam giác $ABC$, $(O)$ là đường tròn ngoại tiếp. Điểm $M$ không thuộc $(O)$. $B_1, C_1$ theo thứ tự là giao điểm thứ hai của $BM, CM$ và $(O)$. $B_2, C_2$ theo thứ tự là điểm đối xứng của $B_1, C_1$ qua $AC, AB$. Khi đó các tam giác $MB_1C_1, MB_2C_2$ đồng dạng ngược hướng.*

*Chứng minh bổ đề 2.* Dễ thấy các tam giác $MB_1C_1, MCB$ đồng dạng ngược hướng $(1)$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/586/figures/art07-fig03.svg' | relative_url }}" alt="Hình vẽ Bổ đề 2 Bài T12/582">
</figure>

Từ $(1)$, chú ý rằng $B_2, C_2$ theo thứ tự là điểm đối xứng của $B_1, C_1$ qua $AC, AB$, suy ra $\dfrac{CM}{BM} = \dfrac{CB_1}{BC_1} = \dfrac{CB_2}{BC_2}$ và:

$$\begin{aligned}
(\overrightarrow{CM}, \overrightarrow{CB_2}) - (\overrightarrow{BM}, \overrightarrow{BC_2}) &\equiv (\overrightarrow{CM}, \overrightarrow{CB_1}) + (\overrightarrow{CB_1}, \overrightarrow{CB_2}) - (\overrightarrow{BM}, \overrightarrow{BC_1}) - (\overrightarrow{BC_1}, \overrightarrow{BC_2}) \pmod{2\pi} \\
&\equiv (\overrightarrow{CM}, \overrightarrow{CB_1}) + 2(CB_1, CA) - (\overrightarrow{CB_1}, \overrightarrow{CM}) - 2(BC_1, BA) \pmod{2\pi} \\
&\equiv 2(\overrightarrow{CM}, \overrightarrow{CB_1}) + 2(CB_1, CA) - 2(CC_1, CA) \pmod{2\pi} \\
&\equiv 2(CM, CB_1) + 2(CB_1, CC_1) \equiv 2(CM, CC_1) \equiv 0 \pmod{2\pi}.
\end{aligned}$$

Do đó các tam giác $MCB_2, MBC_2$ đồng dạng cùng hướng. Điều đó có nghĩa là các tam giác $MCB, MB_2C_2$ đồng dạng cùng hướng $(2)$. Từ $(1)$ và $(2)$ suy ra các tam giác $MB_1C_1, MB_2C_2$ đồng dạng ngược hướng.

- **Bổ đề 3.** *Cho tam giác $ABC$, $H$ là trực tâm, $(O)$ là đường tròn ngoại tiếp. $D$ là trung điểm của cung $BC$ không chứa $A$ của $(O)$. $D'$ là điểm đối xứng của $D$ qua $BC$. Khi đó $AD \perp HD'$.*
- **Bổ đề 4.** *Cho tam giác $ABC$, $(O)$ là đường tròn ngoại tiếp, $I$ là tâm đường tròn nội tiếp. $D$ là giao điểm thứ hai của $AI$ và $(O)$. $D'$ là điểm đối xứng của $D$ qua $BC$. Khi đó các tam giác $DIO, DD'I$ đồng dạng ngược hướng.*
- **Bổ đề 5.** *Cho tam giác $ABC$, $(O)$ là đường tròn ngoại tiếp, $I$ là tâm đường tròn nội tiếp. $D, E, F$ theo thứ tự là giao điểm thứ hai của $AI, BI, CI$ và $(O)$. $D', E', F'$ theo thứ tự là điểm đối xứng của $D, E, F$ qua $BC, CA, AB$. $K$ là giao điểm thứ hai của $D'I$ và đường tròn $(D'E'F')$. Khi đó $AK \perp BC$.*

*Trở lại giải phần a).* Gọi $J$ là tâm đường tròn $(D'E'F')$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/586/figures/art07-fig04.svg' | relative_url }}" alt="Hình vẽ phần a Bài T12/582">
</figure>

Theo bổ đề 1, $I$ là trực tâm của tam giác $DEF$ $(1)$. Theo bổ đề 2, các tam giác $IEF, IFD, IDE$ theo thứ tự đồng dạng ngược hướng với các tam giác $IE'F', IF'D', ID'E'$. Do đó tam giác $D'E'F'$ là ảnh của tam giác $DEF$ qua phép vị tự đối xứng có tâm là $I$ $(2)$.

Từ $(1)$ và $(2)$ suy ra $I$ là trực tâm của tam giác $D'E'F'$ $(3)$. Từ các bổ đề 1, 3 suy ra $HD', HE', HF'$ theo thứ tự song song với $EF, FD, DE$ $(4)$.

Từ $(2)$ và $(4)$ suy ra:

$$(HE', HF') \equiv (DF, DE) \equiv -(D'F', D'E') \equiv (D'E', D'F') \pmod{\pi}.$$

Do đó $H$ thuộc đường tròn $(D'E'F')$ $(5)$. Từ $(5)$, theo các bổ đề 3, 4, chú ý rằng $DD' \perp BC$, $DD \parallel BC$, kết hợp với $(2)$ và $(3)$, suy ra:

$$\begin{aligned}
(HJ, OI) &\equiv (HJ, HD') + (HD', AI) + (DI, OI) \pmod{\pi} \\
&\equiv \frac{1}{2}(\overrightarrow{HJ}, \overrightarrow{JD'}) + \frac{\pi}{2} - (DD', ID') \\
&\equiv (F'H, F'D') - (BC, E'F') \equiv (DE, F'D') + (E'F', BC) \pmod{\pi} \\
&\equiv (DE, BC) + (E'F', F'D') \equiv (DE, BC) - (EF, FD) \pmod{\pi} \\
&\equiv (DE, BC) + (FD, EF) \equiv (DE, BC) + (DD, ED) \equiv (DD, BC) \equiv 0 \pmod{\pi}.
\end{aligned}$$

Nói cách khác $HJ \parallel OI$. Từ $(2)$, $(5)$, theo bổ đề 4, suy ra $\dfrac{JH}{OD} = \dfrac{ID'}{ID} = \dfrac{OI}{OD}$. Do đó $JH = OI$.

Vậy $OIHJ$ là hình bình hành. Điều đó có nghĩa là $OH$ và $IJ$ có cùng trung điểm. Từ đó, chú ý rằng $OH, IJ$ theo thứ tự là đường thẳng Euler của các tam giác $ABC, D'E'F'$, suy ra đpcm.

b) Gọi $S$ là giao điểm thứ hai của $YE'$ và đường tròn $(D'E'F')$; $P, N, T$ theo thứ tự là giao điểm của $BS, EE', EI$ và $BC$; $R$ là hình chiếu của $I$ trên $AC$; $R_J$ là bán kính của đường tròn $(D'E'F')$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/586/figures/art07-fig05.svg' | relative_url }}" alt="Hình vẽ phần b Bài T12/582">
</figure>

Theo bổ đề 5, $BP$ đi qua $H$. Do đó $BP \parallel EE' \parallel IR$. Từ đó, theo định lí Thalès, suy ra:

$$\frac{\overline{YS}}{\overline{YI}} = \frac{\overline{PS}}{\overline{RI}}, \quad \frac{\overline{IE'}}{\overline{IS}} = \frac{\overline{IE}}{\overline{IB}}, \quad \frac{\overline{BS}}{\overline{EE'}} = \frac{\overline{BI}}{\overline{EI}}, \quad \frac{\overline{BP}}{\overline{IR}} = \frac{\overline{BT}}{\overline{IT}}, \quad \frac{\overline{EN}}{\overline{IR}} = \frac{\overline{ET}}{\overline{IT}} \quad (6).$$

Dễ thấy các tam giác $EAT, EBA$ đồng dạng và $EI = EA$. Do đó $\dfrac{IE}{EB} = \dfrac{AE}{BE} = \dfrac{AT}{AB} \quad (7)$. Vì $AI$ là phân giác trong của tam giác $ABT$ nên $\dfrac{\overline{TI}}{\overline{BI}} = -\dfrac{AT}{AB} \quad (8)$.

Từ $(6)$, $(7)$ và $(8)$ suy ra:

$$\begin{aligned}
(YJ^2 - R_J^2) - YI^2 &= \overline{YS} \cdot \overline{YE'} - YI^2 = \overline{YS}(\overline{YI} + \overline{IE'}) - YI^2 \\
&= (\overline{YS} - \overline{YI})\overline{YI} + \overline{YS} \cdot \overline{IE'} = \overline{IS} \cdot \overline{YI}\left(1 + \frac{\overline{PS}}{\overline{RI}} \cdot \frac{\overline{IE}}{\overline{IB}}\right) \\
&= \frac{\overline{IS} \cdot \overline{YI}}{\overline{RI} \cdot \overline{IB}} \cdot \frac{\overline{BT}}{\overline{IT}} \cdot \frac{\overline{BI} \cdot \overline{EB}}{\overline{BT} \cdot \overline{BI}}\left(\frac{\overline{IE}}{\overline{EB}} - \frac{\overline{TI}}{\overline{BI}}\right) \\
&= \frac{\overline{IS} \cdot \overline{YI}}{\overline{RI} \cdot \overline{IB}} \cdot \frac{\overline{BT}}{\overline{IT}} \cdot \frac{\overline{BI} \cdot \overline{EB}}{\overline{BT} \cdot \overline{BI}}\left(-\frac{AT}{AB} + \frac{AT}{AB}\right) = 0.
\end{aligned}$$

Tương tự: $(ZJ^2 - R_J^2) - ZI^2 = 0$. Vậy $YJ^2 - ZJ^2 = YI^2 - ZI^2$, do đó $YZ \perp JI$.

Tương tự $ZX \perp JI$. Chú ý rằng $JI$ là đường thẳng Euler của tam giác $D'E'F'$, ta có $X, Y, Z$ cùng thuộc một đường thẳng vuông góc với đường thẳng Euler của tam giác $D'E'F'$.

*Nhận xét.* Bài toán rất khó, có 3 bạn tham gia giải đúng (Thanh Hóa, Gia Lai, An Giang).
*(Nguyễn Minh Hà)*

## Bài L1/582

*Một đứa trẻ bị sốt ở nhiệt độ $101^\circ\text{F}$ được cho dùng thuốc hạ sốt. Giả sử cơ chế bay hơi của mồ hôi là cách duy nhất để làm giảm nhiệt độ cơ thể. Khối lượng của đứa trẻ là $30\text{ kg}$. Nhiệt dung riêng của cơ thể con người bằng nhiệt dung riêng của nước là $1000\text{ cal/(kg}\cdot\text{K)}$ và nhiệt hoá hơi của nước khoảng $580\text{ cal/g}$. Nếu cơn sốt hạ xuống $98^\circ\text{F}$ trong $20$ phút thì tốc độ bay hơi trung bình do thuốc gây ra ước tính khoảng bao nhiêu $\text{g/phút}$? Kết quả làm tròn đến hàng đơn vị.*

**Lời giải.**

Nhiệt độ ban đầu: $T_1 = (101 - 32) \cdot \dfrac{5}{9} \approx 38{,}33^\circ\text{C}$.

Nhiệt độ cuối cùng: $T_2 = (98 - 32) \cdot \dfrac{5}{9} \approx 36{,}67^\circ\text{C}$.

Độ giảm nhiệt độ: $\Delta T = T_1 - T_2 = 1{,}66^\circ\text{C}$.

Nhiệt lượng cơ thể toả ra:

$$Q = mc\Delta T = 30\text{ kg} \cdot 1000\,\frac{\text{cal}}{\text{kg}\cdot\text{K}} \cdot 1{,}66\text{ K} = 49800\text{ cal}.$$

Nhiệt lượng cần thiết để bay hơi nước: $Q_{\text{hh}} = mL$. Theo đề bài toàn bộ nhiệt lượng từ cơ thể được dùng để bay hơi nước:

$$Q_{\text{hh}} = Q \Rightarrow m_{\text{hh}} = \frac{Q}{L} = \frac{49800\text{ cal}}{580\text{ cal/g}} \approx 85{,}86\text{ g}.$$

Tốc độ bay hơi trung bình bằng: $\dfrac{85{,}86\text{ g}}{20\text{ phút}} \approx 4{,}3\text{ g/phút}$ (làm tròn đến hàng đơn vị là $4\text{ g/phút}$).

*Nhận xét.* Chúc mừng các bạn có lời giải đúng (Hưng Yên, Đồng Tháp, Hà Tĩnh, TP. Hồ Chí Minh, Cộng hòa Áo).
*(Nguyễn Xuân Quang)*

## Bài L2/582

*Vào thời điểm hiện tại, uranium tự nhiên chứa hai đồng vị phóng xạ $^{235}_{92}\text{U}$ và $^{238}_{92}\text{U}$, với tỉ lệ số hạt $^{235}_{92}\text{U}$ và số hạt $^{238}_{92}\text{U}$ là $\dfrac{7}{1000}$. Biết chu kì bán rã của hai đồng vị này lần lượt là $0{,}7$ tỉ năm và $4{,}5$ tỉ năm. Hỏi cách đây bao nhiêu tỉ năm, uranium tự nhiên có tỉ lệ số hạt $^{235}_{92}\text{U}$ và số hạt $^{238}_{92}\text{U}$ là $\dfrac{1}{100}$? Làm tròn kết quả đến chữ số thập phân thứ nhất.*

**Lời giải.** Gọi $N_{01}, N_{02}$ lần lượt là số hạt $^{235}_{92}\text{U}$ và $^{238}_{92}\text{U}$ ban đầu. Gọi $N_1, N_2$ lần lượt là số hạt $^{235}_{92}\text{U}$ và $^{238}_{92}\text{U}$ hiện nay. Theo đề bài ta có:

$$\frac{N_{01}}{N_{02}} = \frac{1}{100} \quad (1); \qquad \frac{N_1}{N_2} = \frac{N_{01} \cdot 2^{-\frac{t}{T_1}}}{N_{02} \cdot 2^{-\frac{t}{T_2}}} = \frac{7}{1000}$$

$$\Leftrightarrow \frac{N_{01}}{N_{02}} \cdot 2^{t\left(\frac{1}{T_2} - \frac{1}{T_1}\right)} = \frac{7}{1000} \quad (2).$$

Từ $(1)$ và $(2)$ suy ra:

$$2^{t\left(\frac{1}{4{,}5 \cdot 10^9} - \frac{1}{0{,}7 \cdot 10^9}\right)} = \frac{7}{10} \Rightarrow t \approx 0{,}4 \cdot 10^9\text{ năm} = 0{,}4\text{ tỉ năm}.$$

*Nhận xét.* Chúc mừng các bạn có lời giải đúng (Hưng Yên, Đồng Tháp, Hà Tĩnh).
*(Đinh Thị Thái Quỳnh)*
