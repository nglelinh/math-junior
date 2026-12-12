---
layout: thtt_article
title: "Giải bài kì trước (Số 510 – tháng 12/2019)"
slug: 07-giai-bai-ki-truoc-so-510
section: "Giải bài kì trước"
author: "Ban Biên tập & Cộng tác viên"
issue: 514
month: "04"
year: 2020
magazine_pages: "23–30"
pages: [25, 26, 27, 28, 29, 30, 31, 32]
lang: vi
permalink: /thtt/514/07-giai-bai-ki-truoc-so-510/
---

<figure class="thtt-fig thtt-header">
<img src="{{ '/public/thtt/514/photos/header-giai-bai-ky-truoc.webp' | relative_url }}" alt="Chuyên mục Giải bài kì trước">
</figure>

## Bài T1/510 (Lớp 6)

*Tìm các số tự nhiên $x, y, z$ sao cho $3^x + 5^y - 2^z = (2z + 3)^3$.*

**Lời giải.** Ta thấy $3^x, 5^y$ và $2z + 3$ đều là số nguyên lẻ với mọi số tự nhiên $x, y, z$. Do đó $3^x + 5^y$ chẵn và $(2z + 3)^3$ lẻ, suy ra $2^z = 3^x + 5^y - (2z + 3)^3$ phải là số lẻ. Vậy $2^z = 1 \Rightarrow z = 0$.

Thay $z = 0$ vào phương trình ta được $3^x + 5^y = 28 \Rightarrow 5^y < 28 \Rightarrow y \le 2$.
- Nếu $y = 0$: $3^x = 27 \Rightarrow x = 3$.
- Nếu $y = 1$: $3^x = 23$ (vô nghiệm).
- Nếu $y = 2$: $3^x = 3 \Rightarrow x = 1$.

Vậy có hai bộ số tự nhiên thỏa mãn là $(x; y; z) = (3; 0; 0)$ và $(1; 2; 0)$.

*Nhận xét (Nguyễn Việt Hải):* Nhiều bạn học sinh lớp 6 trên cả nước (Thái Nguyên, Vĩnh Phúc, Hà Nội, Nghệ An, Quảng Trị, Quảng Ngãi, Sóc Trăng...) có lời giải đúng.

## Bài T2/510 (Lớp 7)

*Cho tam giác $ABC$ vuông tại $A$, $\widehat{B} = 75^\circ$. Trên tia đối của tia $AB$ lấy điểm $H$ sao cho $BH = 2AC$. Tính số đo $\widehat{BHC}$.*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/514/figures/hinh-18-t2-510.svg' | relative_url }}" alt="Hình vẽ lời giải Bài T2/510">
<figcaption>Hình vẽ Bài T2/510.</figcaption>
</figure>

**Lời giải.** Gọi $M$ là trung điểm $BH$ thì $BM = MH = AC$. Vẽ tam giác đều $BCO$ (nằm cùng phía với $H$ so với $BC$, sao cho $O$ nằm trong góc $\widehat{HBC}$), tức $BO = BC = CO$.

Vì $\triangle ABC$ vuông tại $A$ và $\widehat{B} = 75^\circ$ nên $\widehat{BCA} = 15^\circ$ và $\widehat{MBO} = \widehat{ABC} - \widehat{OBC} = 75^\circ - 60^\circ = 15^\circ$.

Xét $\triangle BMO$ và $\triangle CAB$ có $BM = CA$, $\widehat{MBO} = \widehat{ACB} = 15^\circ$, $BO = CB$, nên $\triangle BMO = \triangle CAB$ (c.g.c). Suy ra $\widehat{BMO} = \widehat{CAB} = 90^\circ$, hay $OM \perp BH$.

Trong $\triangle BOH$, $OM$ vừa là đường cao vừa là đường trung tuyến nên $\triangle BOH$ cân tại $O$, suy ra $BO = OH$ và $\widehat{BHO} = \widehat{HBO} = 15^\circ$, dẫn tới $\widehat{BOH} = 150^\circ$.

Khi đó $\widehat{HOC} = 360^\circ - \widehat{BOH} - \widehat{COB} = 360^\circ - 150^\circ - 60^\circ = 150^\circ$. Do $BO = CO$, $\widehat{BOH} = \widehat{COH} = 150^\circ$, $OH$ chung nên $\triangle BOH = \triangle COH$, suy ra $\widehat{CHO} = \widehat{BHO} = 15^\circ$.

Vậy $\widehat{BHC} = 15^\circ + 15^\circ = 30^\circ$.

*Nhận xét (Tạ Duy Phượng):* Đa số bạn đọc giải theo cách trên; bạn Nguyễn Anh Thư (Sóc Trăng) phát triển thêm ba cách giải khác.

## Bài T3/510

*Cho $xy(x + y) + yz(y + z) + zx(z + x) + 2xyz = 0$. Chứng minh $x^{2019} + y^{2019} + z^{2019} = (x + y + z)^{2019}$.*

**Lời giải.** Biến đổi giả thiết:

$$\begin{aligned}
xy(x + y) + yz(y + z) + zx(z + x) + 2xyz &= 0 \\
\Leftrightarrow [xy(x + y) + xyz] + [yz(y + z) + xyz] + zx(z + x) &= 0 \\
\Leftrightarrow xy(x + y + z) + yz(x + y + z) + zx(z + x) &= 0 \\
\Leftrightarrow y(x + y + z)(x + z) + zx(z + x) &= 0 \\
\Leftrightarrow (x + z)[y(x + y) + z(y + x)] &= 0 \\
\Leftrightarrow (x + y)(y + z)(z + x) &= 0.
\end{aligned}$$

Suy ra $x = -y$, hoặc $y = -z$, hoặc $z = -x$. Nếu $x = -y$ thì $x^{2019} = -y^{2019}$ và $x + y + z = z$, nên $x^{2019} + y^{2019} + z^{2019} = z^{2019} = (x + y + z)^{2019}$. Hai trường hợp còn lại hoàn toàn tương tự.

*Nhận xét (Phạm Thị Bạch Ngọc):* Bài toán cơ bản về chứng minh đẳng thức có điều kiện; nhiều bạn gửi lời giải tốt.

## Bài T4/510

*Cho tam giác $ABC$ có $\widehat{ABC} = 30^\circ$. Bên ngoài tam giác $ABC$, dựng tam giác $ACD$ vuông cân tại $D$. Chứng minh rằng $2BD^2 = BA^2 + BC^2 + BA \cdot BC$.*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/514/figures/hinh-19-t4-510.svg' | relative_url }}" alt="Hình vẽ lời giải Bài T4/510">
<figcaption>Hình vẽ Bài T4/510.</figcaption>
</figure>

**Lời giải.** Dựng tam giác $BDK$ vuông cân tại $D$ sao cho $K$ và $A$ nằm khác phía đối với $BD$. Hạ $KE \perp BC$ tại $E$.

Ta có $\widehat{KDC} = \widehat{BDA} = 90^\circ - \widehat{CDB}$, $DK = DB$, $DC = DA$, nên $\triangle ABD = \triangle CKD$ (c.g.c). Suy ra $AB = CK$ và $\widehat{BAD} = \widehat{KCD}$.

Từ đó $\widehat{BCK} = 360^\circ - \widehat{BCD} - \widehat{DCK} = 360^\circ - \widehat{BCD} - \widehat{BAD} = 120^\circ$ (vì trong tứ giác $ABCD$ có $\widehat{B} + \widehat{D} = 30^\circ + 90^\circ = 120^\circ$ nên $\widehat{BCD} + \widehat{BAD} = 240^\circ$).

Suy ra $\widehat{KCE} = 60^\circ$, dẫn đến $KC = 2CE$. Áp dụng định lý Pythagoras:

$$\begin{aligned}
2BD^2 = BK^2 &= BE^2 + EK^2 = (BC + CE)^2 + EK^2 \\
&= BC^2 + CK^2 + BC \cdot CK = BC^2 + AB^2 + BC \cdot AB.
\end{aligned}$$

*Nhận xét (Nguyễn Thanh Hồng):* Ngoài phép quay/dựng tam giác vuông cân trên, có thể hạ đường cao và dùng Pythagoras kết hợp diện tích.

## Bài T5/510

*Tìm giá trị nhỏ nhất của biểu thức $T = \dfrac{5 - 3x}{\sqrt{1 - y^2} } + \dfrac{5 - 3y}{\sqrt{1 - z^2} } + \dfrac{5 - 3z}{\sqrt{1 - x^2} }$.*

**Lời giải.** Điều kiện: $-1 < x, y, z < 1$, suy ra $5 - 3x > 0, 5 - 3y > 0, 5 - 3z > 0$.

Áp dụng BĐT Cauchy cho ba số dương:

$$T \ge 3\sqrt[3]{\frac{5 - 3x}{\sqrt{1 - y^2} } \cdot \frac{5 - 3y}{\sqrt{1 - z^2} } \cdot \frac{5 - 3z}{\sqrt{1 - x^2} } } = 3\sqrt[3]{\frac{5 - 3x}{\sqrt{1 - x^2} } \cdot \frac{5 - 3y}{\sqrt{1 - y^2} } \cdot \frac{5 - 3z}{\sqrt{1 - z^2} } }.$$

Mặt khác, với $-1 < x < 1$, theo BĐT Cauchy:

$$5 - 3x = (1 + x) + 4(1 - x) \ge 2\sqrt{4(1 + x)(1 - x)} = 4\sqrt{1 - x^2} \Rightarrow \frac{5 - 3x}{\sqrt{1 - x^2} } \ge 4.$$

Đẳng thức xảy ra khi $1 + x = 4(1 - x) \Leftrightarrow x = \dfrac{3}{5}$. Tương tự cho $y, z$. Suy ra $T \ge 3\sqrt[3]{4^3} = 12$.

Vậy $\min T = 12$, đạt được khi $x = y = z = \dfrac{3}{5}$.

*Nhận xét (Nguyễn Anh Dũng):* Điều then chốt là đánh giá $\dfrac{5 - 3a}{\sqrt{1 - a^2} } \ge 4$ kết hợp BĐT Cauchy 3 số.

## Bài T6/510

*Tìm tham số $m$ để phương trình $4^x + 2 = m \cdot 2^x(1 - x)x$ có nghiệm duy nhất.*

**Lời giải** *(Nguyễn Anh Thư, 7A1, THCS Kế An, Kế Sách, Sóc Trăng).* Biến đổi tương đương phương trình:

$$4^x + 2 = m \cdot 2^x(1 - x)x \Leftrightarrow 2^x + 2^{1 - x} = m \cdot x(1 - x) \quad (*).$$

Nhận xét rằng nếu $x$ là nghiệm thì $1 - x$ cũng là nghiệm. Do đó, để phương trình có nghiệm duy nhất, cần phải có $x = 1 - x$, hay $x = \dfrac{1}{2}$. Thay vào $(*)$ được $m = 8\sqrt{2}$.

Thử lại với $m = 8\sqrt{2}$, phương trình trở thành $2^x + 2^{1 - x} = 8\sqrt{2}\,x(1 - x)$. Theo BĐT Cauchy:
- Vế trái: $2^x + 2^{1 - x} \ge 2\sqrt{2^x \cdot 2^{1 - x} } = 2\sqrt{2}$.
- Vế phải: $8\sqrt{2}\,x(1 - x) \le 2\sqrt{2}(x + 1 - x)^2 = 2\sqrt{2}$.

Đẳng thức ở cả hai vế xảy ra khi và chỉ khi $x = 1 - x \Leftrightarrow x = \dfrac{1}{2}$. Vậy $m = 8\sqrt{2}$ là giá trị cần tìm.

*Nhận xét (Vũ Đình Hòa):* Ít bạn giải đúng bài toán này; các bạn Nguyễn Anh Thư (Sóc Trăng), Nguyễn Xuân Tùng (Hà Nội), Nguyễn Ngọc Thọ, Nguyễn Xuân Tiến, Ngô Hoàng Thành Đạt (Quảng Trị), Nguyễn Vũ Ngọc Linh (Vĩnh Phúc) có lời giải đúng.

## Bài T7/510

*Cho $a, b, c$ là các số thực không âm thỏa mãn $(a + b)(b + c)(c + a) > 0$. Tìm giá trị nhỏ nhất của biểu thức*

$$P = \sqrt{\frac{a}{b + c} } + \sqrt{\frac{b}{c + a} } + \sqrt{\frac{c}{a + b} } + \frac{4\sqrt{ab + bc + ca} }{a + b + c}.$$

**Lời giải.** Từ giả thiết suy ra $ab + bc + ca > 0$. Ta có:

$$\frac{a}{b + c} - \frac{a^2}{ab + bc + ca} = \frac{abc}{(b + c)(ab + bc + ca)} \ge 0 \Rightarrow \sqrt{\frac{a}{b + c} } \ge \frac{a}{\sqrt{ab + bc + ca} }.$$

Thiết lập hai bất đẳng thức tương tự cho $b, c$ rồi cộng lại và áp dụng BĐT Cauchy:

$$P \ge \frac{a + b + c}{\sqrt{ab + bc + ca} } + \frac{4\sqrt{ab + bc + ca} }{a + b + c} \ge 2\sqrt{\frac{a + b + c}{\sqrt{ab + bc + ca} } \cdot \frac{4\sqrt{ab + bc + ca} }{a + b + c} } = 4.$$

Đẳng thức xảy ra khi $\begin{cases} abc = 0 \\ (a + b + c)^2 = 4(ab + bc + ca) \end{cases}$, tức hai số bằng nhau (khác 0) và số còn lại bằng 0. Vậy $\min P = 4$.

*Nhận xét (Nguyễn Văn Mậu):* Dạng toán cơ bản về BĐT Cauchy với bộ ba số không âm; nhiều bạn giải tốt.

## Bài T8/510

*Cho tam giác $ABC$ có $\widehat{C} = 45^\circ$. Gọi $G$ là trọng tâm tam giác $ABC$, $\widehat{AGB} = \alpha$. Chứng minh hệ thức $\dfrac{\sqrt{2} }{\sin A \sin B} + 3\cot\alpha = 1$.*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/514/figures/hinh-20-t8-510.svg' | relative_url }}" alt="Hình vẽ lời giải Bài T8/510">
<figcaption>Hình vẽ Bài T8/510.</figcaption>
</figure>

**Lời giải.** Đặt $BC = a, AC = b, AB = c$; gọi $AM, BN$ là các trung tuyến. Áp dụng định lý cosin cho $\triangle AGB$:

$$\cot\alpha = \frac{GA^2 + GB^2 - c^2}{4S_{AGB} } = \frac{4AM^2 + 4BN^2 - 9c^2}{12S_{ABC} } \quad (1).$$

Thay $AM^2 = \dfrac{2b^2 + 2c^2 - a^2}{4}$ và $BN^2 = \dfrac{2c^2 + 2a^2 - b^2}{4}$ vào (1) ta được:

$$\cot\alpha = \frac{a^2 + b^2 - 5c^2}{12S_{ABC} } \quad (2).$$

Lại có $\cot C = \dfrac{a^2 + b^2 - c^2}{4S_{ABC} } = \dfrac{3a^2 + 3b^2 - 3c^2}{12S_{ABC} }$ (3). Trừ (3) cho (2):

$$\cot C - \cot\alpha = \frac{a^2 + b^2 + c^2}{6S_{ABC} } = \frac{2}{3}(\cot A + \cot B + \cot C),$$

vì $\cot A + \cot B + \cot C = \dfrac{a^2 + b^2 + c^2}{4S_{ABC} }$. Suy ra:

$$\cot C - 3\cot\alpha = 2(\cot A + \cot B) = \frac{2\sin(A + B)}{\sin A \sin B} = \frac{2\sin C}{\sin A \sin B}.$$

Vì $\widehat{C} = 45^\circ$ nên $\cot C = 1$ và $2\sin C = \sqrt{2}$, do đó $1 - 3\cot\alpha = \dfrac{\sqrt{2} }{\sin A \sin B}$, hay $\dfrac{\sqrt{2} }{\sin A \sin B} + 3\cot\alpha = 1$.

*Nhận xét (Hồ Quang Vinh):* Tất cả các bài gửi về Tòa soạn đều đúng và trình bày tương tự.

## Bài T9/510

*Cho $a, b, c$ là ba số thực dương thỏa mãn $a^2 + b^2 + c^2 = 3$. Chứng minh rằng*

$$\frac{1}{a + b} + \frac{1}{b + c} + \frac{1}{c + a} \ge \frac{1}{2\sqrt{2} }\left(\sqrt{a^2 + b^2} + \sqrt{b^2 + c^2} + \sqrt{c^2 + a^2}\right).$$

**Lời giải.** Theo BĐT Bunyakovsky: $3 = a^2 + b^2 + c^2 \ge \dfrac{(a + b + c)^2}{3} \Rightarrow a + b + c \le 3$ (1).

Theo BĐT Schwarz:

$$\frac{1}{a + b} + \frac{1}{b + c} + \frac{1}{c + a} \ge \frac{(1 + 1 + 1)^2}{2(a + b + c)} \ge \frac{9}{2 \cdot 3} = \frac{3}{2} \quad (2).$$

Mặt khác, theo BĐT Bunyakovsky:

$$\left(\sqrt{a^2 + b^2} + \sqrt{b^2 + c^2} + \sqrt{c^2 + a^2}\right)^2 \le 3\cdot 2(a^2 + b^2 + c^2) = 18 \Rightarrow \frac{1}{2\sqrt{2} }\left(\sqrt{a^2 + b^2} + \sqrt{b^2 + c^2} + \sqrt{c^2 + a^2}\right) \le \frac{\sqrt{18} }{2\sqrt{2} } = \frac{3}{2} \quad (3).$$

Từ (2) và (3) suy ra điều phải chứng minh. Dấu "$=$" xảy ra khi và chỉ khi $a = b = c = 1$.

*Nhận xét (Trần Hữu Nam):* Bài toán chứng minh bất đẳng thức cơ bản, rất nhiều bạn giải đúng và ngắn gọn.

## Bài T10/510

*Với ba số thực $a, b, c$, kí hiệu $T(a, b, c) = \lvert a - b \rvert + \lvert b - c \rvert + \lvert c - a \rvert$. Xét dãy $(*)$ gồm các số nguyên $x_1, x_2, \dots, x_{12}$ sao cho tồn tại đa thức $f(x)$ hệ số nguyên mà các giá trị $f(x_1), f(x_2), \dots, f(x_{12})$ đôi một phân biệt và*

$$\sum_{1 \le i < j < k \le 12} T\big(f(x_i), f(x_j), f(x_k)\big) \le 3300.$$

*Chứng minh rằng trong $(*)$ luôn chứa một cấp số cộng với ít nhất ba số hạng.*

**Lời giải** *(của tác giả bài toán).*
- **Bước 1:** Chứng minh trong 12 số nguyên đôi một phân biệt $f_1 < f_2 < \dots < f_{12}$ thỏa mãn $\sum_{1 \le i < j < k \le 12} T(f_i, f_j, f_k) \le 3300$ phải có ít nhất ba số nguyên liên tiếp.

Giả sử phản chứng không có ba số nguyên liên tiếp nào.
  + Với $f_i < f_j < f_k$, ta có $T(f_i, f_j, f_k) = 2(f_k - f_i)$ chẵn và $\ge 6$ (vì $f_k - f_i \ge 3$).
  + Với $f_i < f_j < f_k$ và $f_i < f_{j'} < f_{k+1}$, thì $T(f_i, f_{j'}, f_{k+1}) \ge T(f_i, f_j, f_k) + 2$.

Tổng quát, với $1 \le i \le 10$ và $i + 2 \le k \le 12$, ta có $T(f_i, f_j, f_k) \ge 6 + 2(k - i - 2) = 2 + 2k - 2i$ và có đúng $k - i - 1$ chỉ số $j$. Do đó:

$$\sum_{1 \le i < j < k \le 12} T(f_i, f_j, f_k) \ge \sum_{i=1}^{10}\sum_{k=i+2}^{12} (2 + 2k - 2i)(k - i - 1) = 2\sum_{i=1}^{10}\sum_{k=i+2}^{12}(k^2 - 2ki + i^2 - 1) = 3300.$$

Nếu đẳng thức xảy ra thì $f_3 - f_1 = 3, f_4 - f_1 = 4, f_5 - f_1 = 5$, suy ra $f_3, f_4, f_5$ là ba số nguyên liên tiếp, mâu thuẫn! Vậy phải tồn tại ba chỉ số $i, j, k$ để $f(x_i), f(x_j), f(x_k)$ là ba số nguyên liên tiếp.

- **Bước 2:** Không mất tổng quát giả sử $f(x_i) = a$, $f(x_j) = a + 1$, $f(x_k) = a + 2$ ($a \in \mathbb{Z}$). Vì $f(x) - a - 1$ có nghiệm nguyên $x_j$ nên $f(x) - a - 1 = (x - x_j)H(x)$ với $H \in \mathbb{Z}[x]$. Thay $x = x_k$ và $x = x_i$ được:

$$\begin{cases} 1 = (x_k - x_j)H(x_k) \\ -1 = (x_i - x_j)H(x_i), \end{cases}$$

suy ra $\lvert x_i - x_j \rvert = \lvert x_k - x_j \rvert = 1$. Do $x_i \ne x_k$ (vì $f(x_i) \ne f(x_k)$) nên $x_i + x_k = 2x_j$. Vậy $(x_i, x_j, x_k)$ lập thành cấp số cộng.

*Nhận xét (Đặng Hùng Thắng):* Đề bài đã được chỉnh sửa so với đề gốc cho chính xác; rất tiếc Tòa soạn không nhận được bài giải nào.

## Bài T11/510

*Tìm tất cả các hàm số $h: \mathbb{R} \to \mathbb{R}$ thỏa mãn:*
i) $h(2019) = 0$;
ii) $h(x + 1) = h(x), \forall x \in \mathbb{R}$;
iii) $3^{x+y}[h(x)h(y) + h(x + y)] = 3^x(y + 1)h(x) + 3^y(x + 1)h(y) + 3^{xy}h(xy), \forall x, y \in \mathbb{R}$.

**Lời giải.** Từ (ii) suy ra $h(x + n) = h(x)$ với mọi $n \in \mathbb{Z}$; kết hợp (i) được $h(n) = 0, \forall n \in \mathbb{Z}$.
- Thay $y = 2$ vào (iii): $3^{x+2}h(x) = 3^{x+1}h(x) + 3^{2x}h(2x) \Rightarrow 6h(x) = 3^x h(2x)$ (1).
- Thay $y = 4$ vào (iii): $3^{x+4}h(x) = 5 \cdot 3^x h(x) + 3^{4x}h(4x) \Rightarrow 76h(x) = 3^{3x}h(4x)$ (2).

Áp dụng (1) hai lần: $6h(2x) = 3^{2x}h(4x)$, suy ra:

$$76h(x) = \frac{38}{3} \cdot 6h(x) = \frac{38}{3} \cdot 3^x h(2x) = \frac{19}{9} \cdot 3^x \cdot 6h(2x) = \frac{19}{9} \cdot 3^{3x}h(4x).$$

Kết hợp với (2) thu được $\dfrac{19}{9}h(4x) = h(4x) \Rightarrow h(4x) = 0, \forall x \in \mathbb{R}$, suy ra $h(x) = 0, \forall x \in \mathbb{R}$. Thử lại thấy thỏa mãn.

*Nhận xét (Nguyễn Minh Đức):* Các bạn Đỗ Xuân Trọng (Hà Nội), Lê Bá Luật (Nghệ An), Phan Trung Kiên (Bà Rịa – Vũng Tàu) có lời giải đúng.

## Bài T12/510

*Cho tam giác $ABC$ nhọn nội tiếp đường tròn $(\Omega)$. Các điểm $E, F$ lần lượt nằm trên cạnh $CA, AB$ sao cho tứ giác $BCEF$ nội tiếp. Trung trực của $CE$ cắt $BC, EF$ tại $N, R$. Trung trực của $BF$ cắt $BC, EF$ tại $M, Q$. $K$ là điểm đối xứng với $E$ qua $RM$; $L$ là điểm đối xứng với $F$ qua $QN$. Gọi $S = RK \cap QB$, $T = QL \cap RC$.*
1) *Chứng minh $Q, R, S, T$ cùng nằm trên một đường tròn $(\omega)$.*
2) *Chứng minh $(\omega)$ và $(\Omega)$ tiếp xúc nhau.*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/514/figures/hinh-21-t12-510.svg' | relative_url }}" alt="Hình vẽ lời giải Bài T12/510">
<figcaption>Hình vẽ Bài T12/510.</figcaption>
</figure>

**Lời giải** *(dùng góc định hướng theo $\bmod \pi$).*
1) Dễ thấy $(MN, MQ) \equiv (BC, BF) + (BF, MQ) \equiv (EC, EF) + \dfrac{\pi}{2} \equiv (EC, RQ) + (RN, EC) \equiv (RN, NQ) \pmod{\pi}$, suy ra $M, N, Q, R$ đồng viên. Do đó:

$$\begin{aligned}
(QT, QS) &\equiv (QT, QF) + (QF, QS) \equiv 2(QN, QF) + 2(QF, QM) \equiv 2(QN, QM) \\
&\equiv 2(RN, RM) \equiv 2(RN, RE) + 2(RE, RM) \equiv (RC, RE) + (RE, RK) \equiv (RC, RK) \equiv (RT, RS) \pmod{\pi}.
\end{aligned}$$

Vậy $Q, R, S, T$ cùng thuộc một đường tròn $(\omega)$.

2) Gọi $W$ là giao điểm thứ hai của $(ABC)$ và $(AEF)$. Biến đổi góc định hướng:

$$\begin{aligned}
(NE, NB) &\equiv (NE, NC) \equiv 2(NE, NR) \equiv 2\big((NR, CA) + (CA, CB)\big) \equiv \pi + 2(CA, CB) \\
&\equiv (AC, AB) + (AB, CB) + (CA, CB) \equiv (AE, AF) + (FB, CB) + (CA, CB) \\
&\equiv (WE, WF) + (FE, CE) + (WA, WB) \equiv (WE, WF) + (FW, AW) + (WA, WB) \equiv (WE, WB) \pmod{\pi},
\end{aligned}$$

nên $N, E, B, W$ đồng viên (1). Lại có $(QB, QE) \equiv (QB, QF) \equiv 2(QM, QF) \equiv 2(QM, QR) \equiv 2(NM, NR) \equiv 2(NM, NE) + 2(NE, NR) \equiv (NM, NE) + (NM, NC) \equiv (NB, NE) \pmod{\pi}$, nên $B, E, N, Q$ đồng viên (2). Từ (1), (2) suy ra $B, E, N, Q, W$ đồng viên (3). Tương tự $C, F, M, R, W$ đồng viên (4).

Dễ thấy $M, N$ lần lượt là tâm nội tiếp $\triangle SQR, \triangle TQR$. Từ (3), (4) và $MQ \perp AB, NR \perp AC$ suy ra:

$$(WQ, WR) \equiv (WQ, WB) + (WB, WC) + (WC, WR) \equiv (NQ, NR) + (MQ, MR) \equiv (TQ, TR) \pmod{\pi}.$$

Vậy $W \in (STRQ) = (\omega)$. Gọi $\Delta$ là tiếp tuyến của $(ABC)$ tại $W$, ta có:

$$(\Delta, WQ) \equiv (\Delta, WB) + (WB, WQ) \equiv (CW, CB) + (NB, NQ) \equiv (CW, CM) + (NM, NQ) \equiv (RW, RM) + (RM, RQ) \equiv (RW, RQ) \pmod{\pi}.$$

Do đó $\Delta$ cũng là tiếp tuyến của $(\omega)$ tại $W$, suy ra $(\Omega)$ và $(\omega)$ tiếp xúc nhau tại $W$.

*Nhận xét (Nguyễn Minh Hà):* Bài toán khó; chỉ có ba bạn Nguyễn Ngọc Khánh (Bắc Ninh), Phan Văn Thanh (Hà Nội), Nguyễn Duy Phước (Thừa Thiên Huế) giải đúng. Phần 2 liên hệ trực tiếp với bổ đề đường tròn tiếp xúc trong $(O)$ và tiếp xúc hai đoạn $EC, ED$ đi qua tâm nội tiếp $\triangle ACD, \triangle BCD$.

## Bài L1/510

*Trong môi trường đồng tính, không hấp thụ âm, một nguồn âm đẳng hướng đặt tại $O$. Máy thu tại $A$ đo được mức cường độ âm $50\,\text{dB}$. Dịch chuyển máy thu ra xa $O$ thêm khoảng $d$ thì mức cường độ âm là $30\,\text{dB}$. Dịch chuyển thêm khoảng $d$ nữa theo phương truyền âm thì mức cường độ âm thu được là bao nhiêu?*

**Lời giải.** Gọi khoảng cách lần lượt là $r_1 = r$, $r_2 = r + d$, $r_3 = r + 2d$. Ta có:

$$L_1 - L_2 = 10\lg\frac{I_1}{I_2} = 20\lg\left(\frac{r_2}{r_1}\right) = 20\lg\left(1 + \frac{d}{r}\right) = 20 \Rightarrow 1 + \frac{d}{r} = 10 \Rightarrow d = 9r.$$

Do đó:

$$L_1 - L_3 = 20\lg\left(1 + \frac{2d}{r}\right) = 20\lg 19 \approx 25{,}6\,\text{dB} \Rightarrow L_3 = L_1 - 25{,}6 \approx 24{,}4\,\text{dB}.$$

*Nhận xét (Nguyễn Xuân Quang):* Hai bạn Trần Trung Phúc (Hải Phòng) và Ngô Văn Minh Thắng (Hà Nội) có lời giải đúng.

## Bài L2/510

*Cho đoạn mạch $AB$ mắc nối tiếp gồm $R_1 = 30\,\Omega$ (đoạn $AM$), tụ $C$ (đoạn $MN$), điện trở $R_2$ (đoạn $NO$) và cuộn cảm thuần $L$ (đoạn $OB$). Đặt điện áp xoay chiều $U = 150\,\text{V}$, $f = 50\,\text{Hz}$ thì công suất toàn mạch $P = 500\,\text{W}$. Nối tắt hai đầu cuộn cảm thuần $L$ thì $U_{AM} = U_{MO} = 50\sqrt{3}\,\text{V}$. Tìm độ tự cảm $L$.*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/514/figures/hinh-22-l2-510.svg' | relative_url }}" alt="Sơ đồ mạch điện và giản đồ vectơ Bài L2/510">
<figcaption>Sơ đồ mạch điện và giản đồ vectơ Bài L2/510.</figcaption>
</figure>

**Lời giải.** Khi nối tắt cuộn cảm thuần, từ giản đồ vectơ (tam giác cân với $U_{R_1} = U_{MO} = 50\sqrt{3}\,\text{V}$, cạnh đáy $U = 150\,\text{V}$):

$$\sin\frac{\beta}{2} = \frac{U}{2U_{R_1} } = \frac{150}{100\sqrt{3} } = \frac{\sqrt{3} }{2} \Rightarrow \beta = \frac{2\pi}{3}, \quad \alpha = \frac{\pi}{3}.$$

Từ $U_{R_1} = U_{MO}$ suy ra $Z_{MO} = \sqrt{R_2^2 + Z_C^2} = R_1 = 30\,\Omega$, do đó:

$$R_2 = Z_{MO}\cos\frac{\pi}{3} = 15\,\Omega, \qquad Z_C = 15\sqrt{3}\,\Omega.$$

Khi chưa nối tắt cuộn cảm thuần:

$$I = \sqrt{\frac{P}{R_1 + R_2} } = \sqrt{\frac{500}{45} } = \frac{10}{3}\,\text{A} \Rightarrow Z = \frac{U}{I} = 45\,\Omega.$$

Mà $Z = \sqrt{(R_1 + R_2)^2 + (Z_L - Z_C)^2} = \sqrt{45^2 + (Z_L - Z_C)^2} \Rightarrow Z_L = Z_C = 15\sqrt{3}\,\Omega$.

Suy ra $L = \dfrac{Z_L}{2\pi f} = \dfrac{3\sqrt{3} }{20\pi}\,\text{H}$.

*Nhận xét (Đinh Thị Thái Quỳnh):* Rất tiếc không có bạn nào giải đúng bài này.
