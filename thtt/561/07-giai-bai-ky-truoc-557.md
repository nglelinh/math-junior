---
layout: thtt_article
title: "Giải bài kì trước (Số 557)"
slug: "07-giai-bai-ky-truoc-557"
section: "Giải bài kì trước"
author: "Nhiều tác giả"
issue: 561
month: 3
year: 2024
magazine_pages: "22–30"
pages: "22–30"
lang: vi
permalink: /thtt/561/07-giai-bai-ky-truoc-557/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/561/photos/sec-giai-bai-ky-truoc.webp' | relative_url }}" alt="Chuyên mục Giải bài kì trước">
</figure>

## Bài T1/557

*Tìm các cặp số nguyên $(a; b)$ thỏa mãn $a^4 - 3a^2 = 3 + 2^b$.*

**Lời giải.** Với $a, b \in \mathbb{Z}$ thì $a^4 - 3a^2 - 3 = 2^b$ là số nguyên, suy ra $b \ge 0$.

Nếu $b > 0$ thì $2^b$ chẵn nên $a^2(a^2 - 3) - 3$ chẵn. Tuy nhiên dù $a$ chẵn hay lẻ thì $a^2(a^2 - 3)$ luôn chẵn, suy ra $a^2(a^2 - 3) - 3$ luôn lẻ (vô lí).

Vậy chỉ có thể $b = 0$. Khi đó $a^2(a^2 - 3) = 4$. Do $a^2 > a^2 - 3$ và $a^2 \ge 0$ nên chỉ xảy ra $a^2 = 4$ và $a^2 - 3 = 1$, suy ra $a = 2$ hoặc $a = -2$.

Thử lại ta được hai nghiệm $(a; b) \in \{(2; 0), (-2; 0)\}$.

*Nhận xét:* Nhiều bạn học sinh ở Phú Thọ, Vĩnh Phúc, Nghệ An, Hà Tĩnh và Quảng Ngãi có lời giải đúng. — **Nguyễn Việt Hải**

## Bài T2/557

*Cho tam giác $ABC$. Các điểm $D, E$ lần lượt nằm trên các cạnh $AB, AC$. Gọi $O$ là giao điểm của $BE$ và $CD$. Biết rằng $AE = BD$, $\dfrac{AD}{CE} = \dfrac{10}{9}$, diện tích các tam giác $ABC$ và $OBC$ lần lượt là $10\text{ cm}^2$ và $3\text{ cm}^2$. Tính tỷ số $\dfrac{AD}{BD}$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/561/figures/fig-07-1.svg' | relative_url }}" alt="Hình vẽ minh họa Bài T2/557">
</figure>

**Lời giải.** Đặt $S_{OAC} = x$. Ta có:
$$\frac{AD}{BD} = \frac{S_{OAC} }{S_{OBC} } = \frac{x}{3} \quad \text{và} \quad \frac{AE}{CE} = \frac{S_{OAB} }{S_{OBC} } = \frac{10 - x - 3}{3} = \frac{7 - x}{3}. \quad (*)$$

Do đó $\dfrac{AD}{BD} \cdot \dfrac{AE}{CE} = \dfrac{x}{3} \cdot \dfrac{7 - x}{3}$. Vì $\dfrac{AD}{BD} \cdot \dfrac{AE}{CE} = \dfrac{AE}{BD} \cdot \dfrac{AD}{CE} = 1 \cdot \dfrac{10}{9}$, suy ra:
$$\frac{x(7 - x)}{9} = \frac{10}{9} \Leftrightarrow x^2 - 7x + 10 = 0 \Leftrightarrow (x - 2)(x - 5) = 0.$$

Ta được $x = 2$ hoặc $x = 5$. Thay vào (*) ta có $\dfrac{AD}{BD} = \dfrac{2}{3}$ hoặc $\dfrac{AD}{BD} = \dfrac{5}{3}$. — **Vũ Đình Hòa**

## Bài T3/557

*Tìm hệ thức liên hệ giữa các số $a, b, c$ (không phụ thuộc vào $x, y, z$) biết*
$$a = b\frac{z}{y} + c\frac{y}{z},\quad b = c\frac{y}{x} + a\frac{x}{y},\quad c = a\frac{x}{z} + b\frac{z}{x}.$$

**Lời giải.** Từ $a = b\dfrac{z}{y} + c\dfrac{y}{z}$, lập phương hai vế ta có:
$$a^3 = \left(b\frac{z}{y}\right)^3 + \left(c\frac{y}{z}\right)^3 + 3bc\left(b\frac{z}{y} + c\frac{y}{z}\right) = a\left(b^2\frac{z^2}{y^2} + c^2\frac{y^2}{z^2} - bc\right) + 3abc.$$

Suy ra $a^3 = ab^2\dfrac{z^2}{y^2} + ac^2\dfrac{y^2}{z^2} + 2abc$ (1). Tương tự:
$$b^3 = bc^2\frac{y^2}{x^2} + ba^2\frac{x^2}{y^2} + 2abc \quad (2), \qquad c^3 = ca^2\frac{x^2}{z^2} + cb^2\frac{z^2}{x^2} + 2abc \quad (3).$$

Cộng theo vế (1), (2), (3):
$$a^3 + b^3 + c^3 = ab^2\frac{z^2}{y^2} + ac^2\frac{y^2}{z^2} + bc^2\frac{y^2}{x^2} + ba^2\frac{x^2}{y^2} + ca^2\frac{x^2}{z^2} + cb^2\frac{z^2}{x^2} + 6abc.$$

Mặt khác, khai triển tích:
$$abc = \left(b\frac{z}{y} + c\frac{y}{z}\right)\left(c\frac{y}{x} + a\frac{x}{y}\right)\left(a\frac{x}{z} + b\frac{z}{x}\right) = 2abc + \left(ab^2\frac{z^2}{y^2} + ac^2\frac{y^2}{z^2} + bc^2\frac{y^2}{x^2} + ba^2\frac{x^2}{y^2} + ca^2\frac{x^2}{z^2} + cb^2\frac{z^2}{x^2}\right).$$

Suy ra tổng $6$ hạng tử trong ngoặc bằng $-abc$. Thay vào trên ta nhận được:
$$a^3 + b^3 + c^3 = 5abc.$$

*Nhận xét:* Tuyên dương hai bạn Lê Tuấn Hiệp (Hưng Yên) và Nguyễn Chánh Thiện (TP. Hồ Chí Minh) có lời giải đúng. — **Phạm Thị Bạch Ngọc**

## Bài T4/557

*Cho tam giác $ABC$ cân tại $A$. Kẻ tia $Bx$ vuông góc với $BA$. Gọi $D$ là điểm đối xứng của $C$ qua $Bx$, $E$ là trung điểm của cạnh $AB$. $CE$ cắt $AD$ tại $F$. Chứng minh tứ giác $BDCF$ nội tiếp trong một đường tròn.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/561/figures/fig-07-2.svg' | relative_url }}" alt="Hình vẽ minh họa Bài T4/557">
</figure>

**Cách 1.** Theo giả thiết $\triangle DBC$ cân tại $B$. Gọi $K$ là trung điểm của $BD$. Ta có:
$$\frac{\widehat{CBD} }{2} = \widehat{CBx} = 90^\circ - \widehat{CBA} = \frac{\widehat{BAC} }{2}.$$

Từ đó $\triangle ABC \sim \triangle BDC$ (g.g). Vì $E, K$ lần lượt là trung điểm của $AB, BD$ nên $\triangle CEA \sim \triangle CKB$, suy ra $\widehat{CKB} = \widehat{CEA}$, tức tứ giác $BKCE$ nội tiếp.

Mặt khác $EK$ là đường trung bình của $\triangle ABD$ nên $KE \parallel AD$, do đó $\widehat{DFC} = \widehat{AFE} = \widehat{FEK}$ (1). Do $BKCE$ nội tiếp nên $\widehat{CEK} = \widehat{CBK}$ (2). Từ (1) và (2) suy ra $\widehat{CFD} = \widehat{CBD}$, vậy $BDCF$ nội tiếp.

**Cách 2.** Gọi $(O)$ là đường tròn ngoại tiếp $\triangle BCD$, vì $\triangle BCD$ cân tại $B$ nên $O \in Bx$, suy ra $AB, AC$ tiếp xúc với $(O)$ tại $B, C$. Gọi $F_1$ là giao điểm thứ hai của $AD$ với $(O)$, $E_1$ là giao điểm của $CF_1$ với $AB$. Dễ thấy $\triangle E_1BF_1 \sim \triangle E_1CB$ (g.g) $\Rightarrow E_1F_1 \cdot E_1C = E_1B^2$ (3). Mặt khác $\triangle AE_1F_1 \sim \triangle CE_1A$ (g.g) $\Rightarrow E_1F_1 \cdot E_1C = E_1A^2$ (4). Từ (3) và (4) suy ra $E_1A = E_1B \Rightarrow E_1 \equiv E \Rightarrow F_1 \equiv F$, nên $BDCF$ nội tiếp.

*Nhận xét:* Các bạn có lời giải tốt đều đến từ trường THCS Lý Nhật Quang, Đô Lương, Nghệ An. — **Nguyễn Thanh Hồng**

## Bài T5/557

*Cho hai số thực dương $a, b$ thỏa mãn $a < b$ và $\dfrac{1 + ab}{b - a} \le \sqrt{3}$. Tìm giá trị nhỏ nhất của biểu thức $P = \dfrac{(1 + a^2)(1 + b^2)}{a(a + b)}$.*

**Lời giải.** Từ giả thiết suy ra $\sqrt{3}b \ge \sqrt{3}a + ab + 1 \Leftrightarrow \dfrac{\sqrt{3}b}{a} \ge \sqrt{3} + b + \dfrac{1}{a}$.

Áp dụng bất đẳng thức Cauchy cho ba số dương ở vế phải:
$$\frac{\sqrt{3}b}{a} \ge \sqrt{3} + b + \frac{1}{a} \ge 3\sqrt[3]{\sqrt{3}\cdot\frac{b}{a} } \Rightarrow \frac{b}{a} \ge 3.$$

Từ đây suy ra:
$$P = \frac{(1 - ab)^2 + (a + b)^2}{a(a + b)} \ge \frac{(a + b)^2}{a(a + b)} = 1 + \frac{b}{a} \ge 4.$$

Dấu "=" xảy ra khi và chỉ khi $\dfrac{1}{a} = b = \sqrt{3}$ và $1 - ab = 0 \Leftrightarrow a = \dfrac{\sqrt{3} }{3}, b = \sqrt{3}$. Vậy $\min P = 4$.

*Nhận xét:* Ngoài cách trên, có thể rút $\dfrac{1}{a} \ge \dfrac{b + \sqrt{3} }{\sqrt{3}b - 1}$ rồi đánh giá $\dfrac{b}{a} \ge 3$. — **Nguyễn Tiến Lâm**

## Bài T6/557

*Giải phương trình* $\sqrt[3]{x^4 - 4x^3 + 6x^2 - 3x} + 3\sqrt{x - 1} + x = 5 + \sqrt[3]{2}$.

**Lời giải.** Điều kiện $x \ge 1$. Viết lại phương trình thành:
$$\sqrt[3]{(x - 1)^4 + x - 1} + 3\sqrt{x - 1} + x - 1 = 4 + \sqrt[3]{2}.$$

Đặt $t = x - 1$ ($t \ge 0$), phương trình trở thành:
$$\sqrt[3]{t^4 + t} + 3\sqrt{t} + t = 4 + \sqrt[3]{2} \quad (*)$$
$$\Leftrightarrow \left(\sqrt[3]{t^4 + t} - \sqrt[3]{2}\right) + 3(\sqrt{t} - 1) + (t - 1) = 0$$
$$\Leftrightarrow (t - 1)\left(\frac{t^3 + t^2 + t + 2}{\sqrt[3]{(t^4 + t)^2} + \sqrt[3]{2(t^4 + t)} + \sqrt[3]{4} } + \frac{3}{\sqrt{t} + 1} + 1\right) = 0.$$

Vì $t \ge 0$ nên biểu thức trong ngoặc lớn hơn $0$, suy ra $t = 1 \Leftrightarrow x = 2$. Vậy phương trình có nghiệm duy nhất $x = 2$.

*Nhận xét:* Có thể giải nhanh bằng tính đơn điệu tăng của $f(t) = \sqrt[3]{t^4 + t} + 3\sqrt{t} + t$ với $f(1) = 4 + \sqrt[3]{2}$. — **Nguyễn Anh Dũng**

## Bài T7/557

*Tính các góc của tam giác $ABC$ biết $5\cot A + 8\cot B + 9\cot C = 12$ (1).*

**Lời giải** *(của Bùi Văn Dũng và Phạm Thị Mỹ Hạnh).*

Trước tiên chứng minh bổ đề quen thuộc: trong mọi tam giác $ABC$, ta luôn có
$$\cot A \cot B + \cot B \cot C + \cot C \cot A = 1.$$
Thật vậy, vì $\widehat{A} + \widehat{B} = 180^\circ - \widehat{C}$ nên $\cot(A + B) = -\cot C \Leftrightarrow \dfrac{\cot A \cot B - 1}{\cot A + \cot B} = -\cot C$, khai triển suy ra đẳng thức.

Bình phương hai vế của (1) và thay $144 = 144(\cot A\cot B + \cot B\cot C + \cot C\cot A)$, ta được:
$$25\cot^2 A + 64\cot^2 B + 81\cot^2 C - 64\cot A\cot B - 54\cot A\cot C = 0$$
$$\Leftrightarrow 16(\cot A - 2\cot B)^2 + 9(\cot A - 3\cot C)^2 = 0 \Leftrightarrow \cot A = 2\cot B = 3\cot C.$$

Kết hợp với (1) suy ra $\cot A = 1, \cot B = \dfrac{1}{2}, \cot C = \dfrac{1}{3}$. Do đó:
$$\widehat{A} = 45^\circ,\quad \widehat{B} = \operatorname{arccot}\frac{1}{2} \approx 63^\circ 26',\quad \widehat{C} = \operatorname{arccot}\frac{1}{3} \approx 71^\circ 34'.$$
— **Tạ Duy Phượng**

## Bài T8/557

*Cho tam giác $ABC$ với $\max\{\widehat{A}, \widehat{B}, \widehat{C}\} < 120^\circ$. $M$ là điểm nằm trong tam giác sao cho $\widehat{BMC} = \widehat{CMA} = \widehat{AMB} = 120^\circ$. Chứng minh rằng:*
$$\left(\frac{MB + MC - MA}{BC}\right)^2 + \left(\frac{MC + MA - MB}{CA}\right)^2 + \left(\frac{MA + MB - MC}{AB}\right)^2 \ge 1.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/561/figures/fig-07-3.svg' | relative_url }}" alt="Hình vẽ minh họa Bài T8/557: Điểm Torricelli M trong tam giác ABC">
</figure>

**Lời giải.** Đặt $MA = x, MB = y, MC = z$. Theo định lý hàm số côsin cho các tam giác $MBC, MCA, MAB$, ta có $BC^2 = y^2 + yz + z^2$, $CA^2 = z^2 + zx + x^2$, $AB^2 = x^2 + xy + y^2$. Bất đẳng thức cần chứng minh trở thành:
$$\frac{(y + z - x)^2}{y^2 + yz + z^2} + \frac{(z + x - y)^2}{z^2 + zx + x^2} + \frac{(x + y - z)^2}{x^2 + xy + y^2} \ge 1.$$

Áp dụng bất đẳng thức Schwarz:
$$\frac{(y + z - x)^2}{y^2 + yz + z^2} + \frac{x^2}{x(x + y + z)} \ge \frac{(y + z)^2}{x^2 + y^2 + z^2 + xy + yz + zx}.$$

Viết hai bất đẳng thức tương tự rồi cộng theo vế:
$$\sum_{\text{cyc} }\frac{(y + z - x)^2}{y^2 + yz + z^2} + 1 \ge \frac{(y + z)^2 + (z + x)^2 + (x + y)^2}{x^2 + y^2 + z^2 + xy + yz + zx} = 2.$$

Từ đó suy ra bất đẳng thức cần chứng minh. Dấu bằng xảy ra khi $x = y = z$, tức $\triangle ABC$ đều và $M$ là tâm của $\triangle ABC$. — **Hồ Quang Vinh**

## Bài T9/557

*Tìm giá trị nhỏ nhất của hàm số $f(x)$ trên khoảng $(0; +\infty)$:*
$$f(x) = \frac{8(x^2 + x)^3 + (2x + 1)^3}{(2x^2 + 2x + 1)^3}.$$

**Lời giải.**

**Cách 1.** Viết $f(x) = a^3 + b^3$ với $a = \dfrac{2x^2 + 2x}{2x^2 + 2x + 1}, b = \dfrac{2x + 1}{2x^2 + 2x + 1}$. Với $x > 0$ ta có $a, b > 0$ và $a^2 + b^2 = 1$. Theo Bunyakovsky:
$$(a^3 + b^3)(a + b) \ge (a^2 + b^2)^2 = 1 \Rightarrow a^3 + b^3 \ge \frac{1}{a + b}; \qquad a + b \le \sqrt{2(a^2 + b^2)} = \sqrt{2}.$$
Do đó $a^3 + b^3 \ge \dfrac{1}{\sqrt{2} }$. Dấu "=" xảy ra $\Leftrightarrow a = b \Leftrightarrow x = \dfrac{1}{\sqrt{2} }$. Vậy $\min_{x \in (0; +\infty)} f(x) = \dfrac{1}{\sqrt{2} }$.

**Cách 2** *(của Huỳnh Bá Anh Tuấn).* Tính đạo hàm $f'(x) = 0 \Leftrightarrow x \in \left\{-1, -\dfrac{1}{2}, 0, \dfrac{1}{\sqrt{2} }, -\dfrac{1}{\sqrt{2} }\right\}$. Trên $(0; +\infty)$ có nghiệm duy nhất $x = \dfrac{1}{\sqrt{2} }$, với $\lim_{x \to 0^+} f(x) = \lim_{x \to +\infty} f(x) = 1$, lập bảng biến thiên suy ra $\min f(x) = \dfrac{1}{\sqrt{2} }$ tại $x = \dfrac{1}{\sqrt{2} }$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/561/figures/fig-07-4.svg' | relative_url }}" alt="Bảng biến thiên của hàm số f(x) trong Bài T9/557">
</figure>

**Cách 3** *(của Phạm Thị Mỹ Hạnh).* Áp dụng bất đẳng thức Hölder cho $2f^2(x) = (a^3 + b^3)(a^3 + b^3)(1 + 1) \ge (a^2 + b^2)^3 = 1 \Rightarrow f(x) \ge \dfrac{1}{\sqrt{2} }$. — **Trần Hữu Nam**

## Bài T10/557

*Tìm các số nguyên tố $a, b, c, d$ thỏa mãn phương trình*
$$\sqrt[3]{\cos\frac{2\pi}{7} } + \sqrt[3]{\cos\frac{4\pi}{7} } + \sqrt[3]{\cos\frac{6\pi}{7} } = \sqrt[3]{\frac{a - b\sqrt[3]{c} }{d} }.$$

**Lời giải** *(dựa trên lời giải của Đỗ Tiến Dũng, THPT chuyên Lê Quý Đôn, Bà Rịa – Vũng Tàu).*

Xét phương trình $\cos 4x = \cos 3x \Leftrightarrow (\cos x - 1)(8\cos^3 x + 4\cos^2 x - 4\cos x - 1) = 0$. Do $\dfrac{2\pi}{7}, \dfrac{4\pi}{7}, \dfrac{6\pi}{7}$ là nghiệm nên $t_1 = 2\cos\dfrac{2\pi}{7}, t_2 = 2\cos\dfrac{4\pi}{7}, t_3 = 2\cos\dfrac{6\pi}{7}$ là ba nghiệm của $t^3 + t^2 - 2t - 1 = 0$.

Theo định lý Viète: $t_1 + t_2 + t_3 = -1$, $t_1t_2 + t_2t_3 + t_3t_1 = -2$, $t_1t_2t_3 = 1$.

Đặt $A = \sqrt[3]{t_1} + \sqrt[3]{t_2} + \sqrt[3]{t_3}$ và $B = \sqrt[3]{t_1t_2} + \sqrt[3]{t_2t_3} + \sqrt[3]{t_3t_1}$. Khai triển thu được:
$$A^3 = 3AB - 4,\quad B^3 = 3AB - 5 \Rightarrow (AB)^3 = (3AB - 4)(3AB - 5) \Rightarrow (AB - 3)^3 = -7 \Rightarrow AB = 3 - \sqrt[3]{7}.$$

Suy ra $A^3 = 3(3 - \sqrt[3]{7}) - 4 = 5 - 3\sqrt[3]{7}$, dẫn tới $\left(\dfrac{A}{\sqrt[3]{2} }\right)^3 = \dfrac{5 - 3\sqrt[3]{7} }{2}$. Vậy $a = 5, b = 3, c = 7, d = 2$. — **Đặng Hùng Thắng**

## Bài T11/557

*Tìm tất cả các hàm số $f: \mathbb{R} \to \mathbb{R}$ thỏa mãn $f(2f(x) + y) = 3x + f(f(y) - x)$ (1) với mọi $x, y \in \mathbb{R}$.*

**Lời giải.** Trong (1) thay $y = -2f(x)$ thu được $f(0) - 3x = f(f(-2f(x)) - x),\ \forall x \in \mathbb{R}$ (2), suy ra $f$ toàn ánh.

Giả sử $f(a) = f(b)$. Do $f$ toàn ánh nên tồn tại $c \in \mathbb{R}$ sao cho $f(c) = a + b$. Thay $(x, y) = (a, c)$ và $(b, c)$ vào (1):
$$f(2f(a) + c) = 3a + f(f(c) - a),\qquad f(2f(b) + c) = 3b + f(f(c) - b).$$

Vì $f(f(c) - a) = f(b) = f(a) = f(f(c) - b)$ và $f(2f(a) + c) = f(2f(b) + c)$ nên $3a = 3b \Rightarrow a = b$, tức $f$ đơn ánh.

Cho $x = 0$ trong (1): $f(2f(0) + y) = f(f(y)) \Rightarrow f(y) = y + 2f(0)$. Thế lại vào (1) suy ra $f(0) = 0$, vậy $f(x) = x\ (\forall x \in \mathbb{R})$. — **Nguyễn Văn Mậu**

## Bài T12/557

*Cho tam giác nhọn, không cân $ABC$ nội tiếp đường tròn $(O)$, $H$ là trực tâm và $BE, CF$ là các đường cao. $M, N$ lần lượt là trung điểm của $AH, EF$. $P$ đối xứng với $N$ qua $BC$.*

a) *Chứng minh rằng $\widehat{BMP} = \widehat{NMC}$.*

b) *Gọi $K$ là giao điểm thứ hai của $AN$ và $(O)$. Chứng minh rằng đường tròn ngoại tiếp của các tam giác $PBF, PCE$ cùng đi qua một điểm trên $MK$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/561/figures/fig-07-5.svg' | relative_url }}" alt="Hình vẽ minh họa Bài T12/557">
</figure>

**Lời giải** *(theo Nguyễn Tấn Nguyên Chương, 11T1, THPT chuyên Lương Văn Chánh, Phú Yên).*

Sử dụng hai bổ đề quen thuộc:
- *Bổ đề 1:* Với $X, Y, Z$ là trung điểm $AH, BC, EF$ thì $X, Y, Z$ thẳng hàng, $XYZ \perp EF$ và $\widehat{XEY} = \widehat{XFY} = 90^\circ$.
- *Bổ đề 2:* Nếu $(O_1), (O_2)$ tiếp xúc với $BC$ tại $B, C$ và cắt nhau tại $A, N$; $P$ đối xứng $N$ qua $BC$ thì $N$ thuộc trung tuyến từ $A$ và $P$ thuộc đường đối trung từ $A$ của $\triangle ABC$.

**1)** Gọi $Q$ là trung điểm $BC$. Theo Bổ đề 1, $M, N, Q$ thẳng hàng, $MNQ \perp EF$ và $QB^2 = QF^2 = \overline{QM}\cdot\overline{QN} = QE^2 = QC^2$. Do đó $(MNB), (MNC)$ tiếp xúc với $BC$ tại $B, C$. Theo Bổ đề 2, $MP$ là đường đối trung xuất phát từ $M$ của $\triangle MBC$, suy ra $\widehat{BMP} = \widehat{CMN}$.

**2)** Gọi $D, G$ là giao điểm của $AH, EF$ với $BC$; $R$ là giao điểm thứ hai của $AH$ với $(O)$; $L$ là giao điểm thứ hai của $MK$ và $(GNQ)$. Vì $\triangle AEF \sim \triangle ABC$ nên $AN$ là đường đối trung của $\triangle ABC$, tức $ABKC$ điều hòa. Do $(GDBC) = -1$ nên $R, K, G$ thẳng hàng. Theo hệ thức Maclaurin: $\overline{GD}\cdot\overline{DQ} = \overline{GB}\cdot\overline{GC} = \overline{GK}\cdot\overline{GR}$, suy ra $D, Q, K, R$ đồng viên, nên $\widehat{GKQ} = \widehat{RKQ} = 90^\circ$. Kết hợp $\widehat{GPQ} = \widehat{GNQ} = 90^\circ$ suy ra $K, P, N, G, Q, L$ đồng viên (1).

Dễ thấy $\overline{ML}\cdot\overline{MK} = \overline{MN}\cdot\overline{MQ} = ME^2 \Rightarrow ME$ tiếp xúc với $(EKL)$ (2), và $(EC, EN) \equiv (KC, KN) \pmod\pi \Rightarrow E, C, N, K$ đồng viên (3). Từ (1), (2), (3) cộng góc định hướng suy ra $(LP, LE) \equiv (CP, CE) \pmod\pi$, nên $L \in (PCE)$. Tương tự $L \in (PBF)$. Vậy $(PBF), (PCE)$ cùng đi qua $L \in MK$. — **Nguyễn Minh Hà**

## Bài L1/557

*Các điểm $A, B, C, D$ trên mặt nước tạo thành hình thang cân $ABCD$ (đáy $AB, CD$). Biết $AB = 50\text{ cm}, CD = 30\text{ cm}$, đường cao $h = 20\text{ cm}$. Tại $A, B$ đặt hai nguồn sóng kết hợp, dao động ngược pha với bước sóng $\lambda = 3\text{ cm}$. Tính số điểm có biên độ dao động cực đại trên đáy nhỏ $CD$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/561/figures/fig-07-6.svg' | relative_url }}" alt="Hình thang cân ABCD trong Bài L1/557">
</figure>

**Lời giải.** Tại các điểm cực đại giao thoa (hai nguồn ngược pha): $\dfrac{\Delta d}{\lambda} = k + \dfrac{1}{2}$.

Từ hình vẽ, $AC = 20\sqrt{5}\text{ cm}$, $BC = 10\sqrt{5}\text{ cm}$, suy ra $\dfrac{AC - BC}{\lambda} \approx 7{,}45$. Do tính đối xứng của $CD$, số nguyên $k$ thỏa mãn $-7{,}95 < k < 6{,}95$, có $14$ giá trị nguyên. Vậy trên $CD$ có $14$ điểm cực đại. — **Đinh Thị Thái Quỳnh**

## Bài L2/557

*Điện năng từ một trạm phát điện được đưa đến khu dân cư bằng đường dây một pha. Nếu điện áp nơi truyền tải tăng từ $U$ lên $2U$ thì số hộ dân được cung cấp đủ điện tăng từ $93$ hộ lên $120$ hộ. Công suất truyền đi, công suất tiêu thụ mỗi hộ và hệ số công suất không đổi. Khi tăng điện áp lên $3U$ thì số hộ dân được cung cấp đủ điện là bao nhiêu?*

**Lời giải.** Công suất hao phí $\Delta P = R\dfrac{P^2}{U^2}$. Ta có hệ:
$$P = \Delta P + 93 P_1 \quad (1), \qquad P = \frac{\Delta P}{4} + 120 P_1 \quad (2), \qquad P = \frac{\Delta P}{9} + x P_1 \quad (3).$$

Từ (1) và (2) suy ra $\dfrac{3}{4}\Delta P = 27 P_1 \Rightarrow \Delta P = 36 P_1$. Thay vào (3) được $x = 93 + 36 - 4 = 125$ (hộ dùng điện). — **Nguyễn Xuân Quang**
