---
layout: thtt_article
title: "Giải bài kỳ trước (Bài T1/521 – T12/521, L1/521 – L2/521)"
slug: "07-giai-bai-ky-truoc-521"
section: "Giải bài kỳ trước"
author: "Nhiều tác giả"
issue: 525
month: 3
year: 2021
magazine_pages: "25–32"
pages: "25–32"
lang: vi
permalink: /thtt/525/07-giai-bai-ky-truoc-521/
---

<figure class="thtt-fig thtt-sec-banner">
  <img src="{{ '/public/thtt/525/photos/sec-giai-bai-ky-truoc.webp' | relative_url }}" alt="Giải bài kỳ trước">
</figure>

### Bài T1/521
*Xét $100$ số nguyên dương $1; 2; 3; \dots; 100$. Hãy tìm số nguyên dương $n$ nhỏ nhất sao cho với mỗi cách lấy $n$ số phân biệt từ $100$ số trên đều tồn tại hai số $a, b$ sao cho $a + b$ là một số nguyên tố.*

**Lời giải.**
- *Nhận xét 1:* Nếu $n = 50$ thì có thể chọn tập $T$ gồm $50$ số chẵn từ $2$ đến $100$ (hoặc $50$ số lẻ từ $1$ đến $99$); tổng hai số bất kỳ trong $T$ đều là số chẵn lớn hơn $2$ nên là hợp số. Do đó cần $n > 50$.
- *Nhận xét 2:* Số $n = 51$ thỏa mãn yêu cầu. Thật vậy, chia $100$ số thành $50$ cặp $(1; 100), (2; 99), \dots, (50; 51)$ có tổng mỗi cặp bằng $101$ (số nguyên tố). Khi chọn $51$ số bất kỳ, theo nguyên lý Dirichlet chắc chắn có ít nhất $2$ số thuộc cùng một cặp nên tổng của chúng bằng $101$ là số nguyên tố.

*Nhận xét (Nguyễn Việt Hải):* Ghi nhận lời giải đúng của các bạn Trần Anh Đức (Hà Nội), Thái Minh Quân (Nghệ An).

---

### Bài T2/521
*Cho $p$ là số nguyên tố lẻ. Tìm tất cả các cặp số nguyên dương $(x; y)$ sao cho $x + y$ và $xy + 1$ đều là lũy thừa của $p$.*

**Lời giải.** Đặt $x + y = p^n$ và $xy + 1 = p^m$. Khi đó:
$$(x - 1)(y - 1) = xy + 1 - (x + y) = p^m - p^n \ge 0 \quad (\text{vì } x, y \ge 1).$$
Suy ra $m \ge n$ và $(x - 1)(y - 1) = p^n(p^{m-n} - 1)$ chia hết cho $p^n$.

Do $x - 1$ và $y - 1$ không đồng thời chia hết cho $p$ (nếu không thì $(x + y) - [(x - 1) + (y - 1)] = 2$ chia hết cho số nguyên tố lẻ $p$, vô lý), nên một trong hai số $x - 1$ hoặc $y - 1$ chia hết cho $p^n$. Vì $0 \le x - 1, y - 1 < x + y = p^n$, suy ra $x - 1 = 0$ hoặc $y - 1 = 0$.

Thử lại ta được các nghiệm $(x; y) = (1; p^n - 1)$ hoặc $(p^n - 1; 1)$ với $n \in \mathbb{N}^*$.

*Nhận xét (Vũ Đình Hòa):* Cần luôn thử lại nghiệm. Tuyên dương các bạn có đáp số đúng từ Nghệ An và Hà Nội.

---

### Bài T3/521
*Tìm tất cả các số nguyên $x, y$ thỏa mãn phương trình*
$$x^2(3y + 1) + y^2(3x + 1) + (x + y)(x^2 - xy + y^2 + 1) + 2xy = 343.$$

**Lời giải.** Rút gọn vế trái:
$$VT = 3x^2y + x^2 + 3xy^2 + y^2 + x^3 + y^3 + x + y + 2xy = (x + y)^3 + (x + y)^2 + (x + y).$$
Đặt $a = x + y \in \mathbb{Z}$, phương trình trở thành $a^3 + a^2 + a = 343 = 7^3$.

Vì $a^3 + a^2 + a = a\left[\left(a + \dfrac{1}{2}\right)^2 + \dfrac{3}{4}\right] > 0$ nên $a$ là số nguyên dương và $a^3 < 7^3 \Rightarrow a \le 6$.
Khi đó $a^3 + a^2 + a \le 6^3 + 6^2 + 6 = 258 < 343$.
Vậy không tồn tại các số nguyên $x, y$ thỏa mãn phương trình.

*Nhận xét (Nguyễn Minh Đức):* Bài toán sử dụng đánh giá bất đẳng thức trên tập số nguyên. Tuyên dương các bạn giải đúng từ Hưng Yên và Nghệ An.

---

### Bài T4/521
*Cho đường tròn $(O)$ và đường tròn $(O')$ cắt nhau tại $A$ và $B$. Kẻ một tiếp tuyến chung ngoài lần lượt tiếp xúc với $(O)$ và $(O')$ tại $C$ và $D$. Chứng minh rằng*
$$\frac{AC}{AD} + \frac{BD}{BC} \ge 2.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/525/figures/fig-07-t4.svg' | relative_url }}" alt="Hình vẽ Bài T4/521: Hai đường tròn (O) và (O') cắt nhau tại A, B và tiếp tuyến chung ngoài CD">
</figure>

**Lời giải.** Gọi $M = AB \cap CD$. Theo tính chất góc tạo bởi tia tiếp tuyến và dây cung: $\widehat{MCA} = \widehat{CBA}$ và $\widehat{MDA} = \widehat{DBA}$.
Suy ra $\triangle MCB \sim \triangle MAC\ (\text{g.g})$ và $\triangle MDB \sim \triangle MAD\ (\text{g.g})$.
Do đó $MC^2 = MA \cdot MB = MD^2 \Rightarrow MC = MD$ ($M$ là trung điểm $CD$)\ $(1)$.

Mặt khác từ các cặp tam giác đồng dạng trên:
$$\frac{BC}{AC} = \frac{MC}{MA} \quad (2), \qquad \frac{BD}{AD} = \frac{MD}{MA} \quad (3).$$
Từ $(1), (2), (3)$ suy ra $\dfrac{BC}{AC} = \dfrac{BD}{AD} \Leftrightarrow \dfrac{AC}{AD} = \dfrac{BC}{BD}$.

Áp dụng BĐT Cauchy:
$$\frac{AC}{AD} + \frac{BD}{BC} = \frac{BC}{BD} + \frac{BD}{BC} \ge 2\sqrt{\frac{BC}{BD}\cdot\frac{BD}{BC}} = 2.$$
Đẳng thức xảy ra khi và chỉ khi $BC = BD \Leftrightarrow AB \perp CD \Leftrightarrow$ hai đường tròn $(O)$ và $(O')$ có cùng bán kính.

*Nhận xét (Nguyễn Thanh Hồng):* Tuyên dương các bạn có lời giải tốt từ Nghệ An, Hà Nội và Hà Tĩnh.

---

### Bài T5/521
*Giải hệ phương trình:*
$$\begin{cases} 3x^2y - xy - y = 1 \\ -xy^2 - y + y^2 = 3 \end{cases}.$$

**Lời giải.** Nhận thấy $y = 0$ không thỏa mãn hệ. Chia hai vế phương trình đầu cho $y$, phương trình sau cho $y^2$ và đặt $t = \dfrac{1}{y}$, ta được:
$$\begin{cases} 3x^2 - x - t - 1 = 0 \quad (1) \\ 3t^2 + x + t - 1 = 0 \quad (2) \end{cases}.$$
Trừ vế theo vế $(1)$ cho $(2)$:
$$3(x - t)(x + t) - 2(x + t) = 0 \Leftrightarrow (x + t)(3x - 3t - 2) = 0.$$
- *TH1:* $x + t = 0 \Leftrightarrow t = -x$. Thay vào $(1)$ được $3x^2 - 1 = 0 \Leftrightarrow x = \pm\dfrac{1}{\sqrt{3}}$, tương ứng $y = \mp\sqrt{3}$.
- *TH2:* $3x - 3t - 2 = 0 \Leftrightarrow x = \dfrac{3t + 2}{3}$. Thay vào $(2)$ được $9t^2 + 6t - 1 = 0 \Leftrightarrow t = \dfrac{-1 \pm \sqrt{2}}{3}$, từ đó $x = \dfrac{1 \pm \sqrt{2}}{3}$ và $y = \dfrac{1}{t} = 3(1 \pm \sqrt{2})$.

Vậy hệ có 4 nghiệm $(x; y)$ là: $\left(\dfrac{1}{\sqrt{3}}; -\sqrt{3}\right),\ \left(-\dfrac{1}{\sqrt{3}}; \sqrt{3}\right),\ \left(\dfrac{1 + \sqrt{2}}{3}; 3 + 3\sqrt{2}\right),\ \left(\dfrac{1 - \sqrt{2}}{3}; 3 - 3\sqrt{2}\right)$.

*Nhận xét (Nguyễn Anh Dũng):* Tuyên dương các bạn giải tốt từ Hưng Yên, Hà Nội, Nghệ An và Phú Thọ.

---

### Bài T6/521
*Cho các số thực dương $x, y \in (0; 1)$. Tìm giá trị lớn nhất của biểu thức*
$$P = \sqrt{x} + \sqrt{y} + \sqrt[4]{12}\sqrt{x\sqrt{1 - y^2} + y\sqrt{1 - x^2}}.$$

**Lời giải.** Ta có:
$$P \le 2\sqrt{\frac{x + y}{2}} + 2\sqrt[4]{\frac{3}{4}}\sqrt{x\sqrt{1 - y^2} + y\sqrt{1 - x^2}} = 2\left(\sqrt{\frac{x + y}{2}} + \sqrt[4]{\frac{3}{4}}\sqrt{x\sqrt{1 - y^2} + y\sqrt{1 - x^2}}\right).$$
Áp dụng bất đẳng thức $(a + b)^4 \le 8(a^4 + b^4)$:
$$P^4 \le 2^4 \cdot 8\left[\left(\frac{x + y}{2}\right)^2 + \frac{3}{4}\left(x\sqrt{1 - y^2} + y\sqrt{1 - x^2}\right)^2\right].$$
Lại có $\left(\dfrac{x + y}{2}\right)^2 \le \dfrac{x^2 + y^2}{2}$ và $\left(x\sqrt{1 - y^2} + y\sqrt{1 - x^2}\right)^2 \le (x^2 + y^2)(2 - x^2 - y^2)$.
Đặt $t = x^2 + y^2 \in (0; 2)$, suy ra:
$$P^4 \le 2^4\left[4t + 6t(2 - t)\right] = 2^4\left[-6\left(t - \frac{4}{3}\right)^2 + \frac{32}{3}\right] \le 2^8 \cdot \frac{2}{3}.$$
Do đó $P \le 4\sqrt[4]{\dfrac{2}{3}}$. Dấu "$=$" xảy ra khi $x = y = \sqrt{\dfrac{2}{3}}$. Vậy $\max P = 4\sqrt[4]{\dfrac{2}{3}}$.

*Nhận xét (Trần Hữu Nam):* Ngoài cách dùng BĐT cổ điển, đặt lượng giác $x = \sin a, y = \sin b$ cũng rất hay. Tuyên dương các bạn giải tốt từ Hà Nội, Cao Bằng, Thừa Thiên Huế, Tây Ninh, Phú Yên và Đồng Tháp.

---

### Bài T7/521
*Giải phương trình trên tập số thực:* $(x + 1)(x^2 + 1)(x^3 + 1) = 30x^3$.

**Lời giải.**
*Cách 1.* Viết lại PT thành $(x + 1)^2(x^2 + 1)(x^2 - x + 1) = 30x^3\ (1)$. Do $x = 0$ không phải nghiệm, chia hai vế cho $x^3$:
$$\left(x + 2 + \frac{1}{x}\right)\left(x + \frac{1}{x}\right)\left(x - 1 + \frac{1}{x}\right) = 30.$$
Đặt $t = x + \dfrac{1}{x}\ (|t| \ge 2)$, ta được:
$$(t + 2)t(t - 1) = 30 \Leftrightarrow t^3 + t^2 - 2t - 30 = 0 \Leftrightarrow (t - 3)(t^2 + 4t + 10) = 0 \Leftrightarrow t = 3.$$
Giải $x + \dfrac{1}{x} = 3 \Leftrightarrow x^2 - 3x + 1 = 0 \Leftrightarrow x = \dfrac{3 \pm \sqrt{5}}{2}$.

*Cách 2.* Biến đổi PT thành:
$$(x + 1)\left[(x + 1)^2 - 2x\right]\left[(x + 1)^3 - 3x(x + 1)\right] = 30x^3 \Leftrightarrow \left[(x + 1)^2 - 5x\right]\left[(x + 1)^4 + 6x^2\right] = 0.$$
Vì $(x + 1)^4 + 6x^2 > 0,\ \forall x \in \mathbb{R}$ nên $(x + 1)^2 - 5x = 0 \Leftrightarrow x = \dfrac{3 \pm \sqrt{5}}{2}$.

*Nhận xét (Phạm Thị Bạch Ngọc):* Tuyên dương các bạn có lời giải tốt từ Hà Nội, Bắc Ninh, TP. Hồ Chí Minh, Đồng Tháp, Thừa Thiên Huế, Lâm Đồng, Tiền Giang và Quảng Bình.

---

### Bài T8/521
*Cho tam giác $ABC$ có trọng tâm $G$, $E$ là tâm đường tròn Euler và $R$ là bán kính đường tròn ngoại tiếp. Chứng minh rằng:*
a) $EA + EB + EC \le 3R$;
b) $EA^2 + EB^2 + EC^2 \ge GA^2 + GB^2 + GC^2$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/525/figures/fig-07-t8.svg' | relative_url }}" alt="Hình vẽ Bài T8/521: Tam giác ABC với tâm ngoại tiếp O, trọng tâm G, trực tâm H và tâm Euler E">
</figure>

**Lời giải.** Gọi $O, H$ là tâm ngoại tiếp và trực tâm $\triangle ABC$ thì $E$ là trung điểm $OH$. Ta có $\overrightarrow{EA} + \overrightarrow{EB} + \overrightarrow{EC} = \dfrac{1}{2}\overrightarrow{HO}$. Bình phương vô hướng hai vế và biến đổi theo $a = BC, b = AC, c = AB$:
$$3(EA^2 + EB^2 + EC^2) - (a^2 + b^2 + c^2) = \frac{1}{4}HO^2.$$
Mặt khác theo hệ thức quen thuộc $HO^2 = 9R^2 - (a^2 + b^2 + c^2)\ (1)$, suy ra:
$$EA^2 + EB^2 + EC^2 = \frac{a^2 + b^2 + c^2 + 3R^2}{4} \quad (2).$$

a) Từ $(1)$ có $a^2 + b^2 + c^2 \le 9R^2\ (3)$, kết hợp $(2)$ được $EA^2 + EB^2 + EC^2 \le 3R^2$. Theo BĐT Bunyakovsky:
$$EA + EB + EC \le \sqrt{3(EA^2 + EB^2 + EC^2)} \le 3R.$$

b) Từ $(2)$ và $(3)$ suy ra:
$$EA^2 + EB^2 + EC^2 \ge \frac{1}{3}(a^2 + b^2 + c^2) = GA^2 + GB^2 + GC^2.$$

*Nhận xét (Hồ Quang Vinh):* Hệ thức $(1)$ suy ra từ công thức Leibniz. Tuyên dương các bạn có lời giải tốt từ Hà Nội, Hưng Yên, Quảng Bình, Thừa Thiên Huế, Phú Yên, Lâm Đồng, Bình Định, Đồng Tháp, Tiền Giang và Bà Rịa – Vũng Tàu.

---

### Bài T9/521
*Giải phương trình* $\sqrt{4^n\cos^{4n}x + 3} + \sqrt{4^n\sin^{4n}x + 3} = 4\ (1)$ *trong đó $n$ là số tự nhiên bất kỳ.*

**Lời giải.**
*Cách 1.* Với $n = 0$: PT $(1)$ đúng với mọi $x \in \mathbb{R}$.
Với $n \ge 1$: Áp dụng BĐT $a^n + b^n \ge \dfrac{(a + b)^n}{2^{n-1}}$ cho $a = \cos^2 x, b = \sin^2 x$ được $\cos^{2n}x + \sin^{2n}x \ge \dfrac{1}{2^{n-1}}$.
Áp dụng BĐT Minkowski $\sqrt{u^2 + v^2} + \sqrt{p^2 + q^2} \ge \sqrt{(u + p)^2 + (v + q)^2}$:
$$\sqrt{(2^n\cos^{2n}x)^2 + (\sqrt{3})^2} + \sqrt{(2^n\sin^{2n}x)^2 + (\sqrt{3})^2} \ge \sqrt{4^n(\cos^{2n}x + \sin^{2n}x)^2 + 12} \ge \sqrt{4 + 12} = 4.$$
Dấu "$=$" xảy ra $\Leftrightarrow \cos^2 x = \sin^2 x \Leftrightarrow \cos 2x = 0 \Leftrightarrow x = \dfrac{\pi}{4} + k\dfrac{\pi}{2}\ (k \in \mathbb{Z})$.

*Cách 2 (Lê Huỳnh Nhật Nguyệt).* Với $n \ge 1$, đặt $t = 1 + \cos 2x \in [0; 2]$, PT thành $f(t) = \sqrt{t^{2n} + 3} + \sqrt{(2 - t)^{2n} + 3} - 4 = 0$.
Khảo sát đạo hàm cấp hai cho thấy $f''(t) > 0$ trên $[0; 2]$ và $f'(1) = 0, f(1) = 0$, nên $t = 1$ là nghiệm duy nhất, tức $\cos 2x = 0 \Leftrightarrow x = \dfrac{\pi}{4} + k\dfrac{\pi}{2}\ (k \in \mathbb{Z})$.

*Nhận xét (Tạ Duy Phượng):* Lưu ý trường hợp $n = 0$ nghiệm là mọi $x \in \mathbb{R}$. Tuyên dương các bạn giải đúng từ Bà Rịa – Vũng Tàu, Lâm Đồng, Đồng Tháp, Hà Nội, Thừa Thiên Huế, Phú Yên và Quảng Bình.

---

### Bài T10/521
*Cho $a, b, c$ là các số nguyên dương. Chứng minh rằng tồn tại số nguyên $k$ sao cho ba số nguyên $a^k + bc,\ b^k + ca,\ c^k + ab$ có ít nhất một ước nguyên tố chung.*

**Lời giải (Phạm Bá Hoàng, 12 Toán 1, THPT chuyên Quốc học Huế).**
Gọi $p$ là một ước nguyên tố của $abc + 1$. Dễ thấy $(p, a) = (p, b) = (p, c) = 1$. Chọn $k = p - 2$. Theo định lý Fermat nhỏ $a^{p-1} \equiv 1 \pmod p$, ta có:
$$a(a^k + bc) = a^{p-1} + abc \equiv 1 + abc \equiv 0 \pmod p.$$
Vì $(a, p) = 1$ nên $a^k + bc \mathrel{\vdots} p$. Tương tự $b^k + ca \mathrel{\vdots} p$ và $c^k + ab \mathrel{\vdots} p$. Vậy $p$ là ước nguyên tố chung cần tìm.

*Nhận xét (Đặng Hùng Thắng):* Mọi $k = (p - 1)t - 1\ (t \in \mathbb{N}^*)$ đều thỏa mãn. Tuyên dương các bạn từ Quảng Bình, Bà Rịa – Vũng Tàu, Hưng Yên và Thừa Thiên Huế.

---

### Bài T11/521
*Tìm tất cả các hàm số $f: \mathbb{Z} \to \mathbb{Z}$ thỏa mãn $f(f(x) + yf(x^2)) = x + x^2 f(y)\ (1)$ với mọi $x, y \in \mathbb{Z}$.*

**Lời giải.**
- Cho $x = 0, y = -1$ vào $(1)$: $f(f(0) - f(0)) = 0 \Rightarrow f(0) = 0$.
- Cho $x = 1, y = -1$: $f(0) = 1 + f(-1) \Rightarrow f(-1) = -1$.
- Cho $x = -1$: $f(-1 + yf(1)) = -1 + f(y),\ \forall y \in \mathbb{Z}\ (2)$.
- Cho $y = 0$: $f(f(x)) = x,\ \forall x \in \mathbb{Z}\ (3)$, suy ra $f$ là đơn ánh.
- Thay $y = f(1)$ vào $(2)$: $f(-1 + f^2(1)) = -1 + f(f(1)) = 0 = f(0) \Rightarrow -1 + f^2(1) = 0 \Rightarrow f(1) = \pm 1$.
Nếu $f(1) = -1 = f(-1)$ thì $1 = -1$ (vô lý vì $f$ đơn ánh). Vậy $f(1) = 1$.

Từ $(2)$ suy ra $f(y - 1) = f(y) - 1,\ \forall y \in \mathbb{Z}$. Đặt $f(y) = y + g(y)$ với $g(0) = 0$, ta có $g(y - 1) = g(y),\ \forall y \in \mathbb{Z} \Rightarrow g(y) \equiv 0$. Vậy $f(y) = y,\ \forall y \in \mathbb{Z}$ (thử lại thỏa mãn).

*Nhận xét (Nguyễn Văn Mậu):* Tuyên dương các bạn có lời giải đúng từ Bà Rịa – Vũng Tàu, Bình Định, Thừa Thiên Huế, Hưng Yên, Lâm Đồng, Sóc Trăng và Thanh Hóa.

---

### Bài T12/521
*Cho tam giác $ABC$, $M$ là điểm bất kỳ nằm trên cạnh $BC$. Đường tròn $(I)$ nội tiếp $\triangle ABM$ tiếp xúc với $BM, MA, AB$ tại $D, E, F$. Đường tròn $(J)$ nội tiếp $\triangle ACM$ tiếp xúc với $CM, MA, AC$ tại $X, Y, Z$. $H$ là giao điểm của $DF$ và $XZ$. Chứng minh $AH, DE, XY$ đồng quy.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/525/figures/fig-07-t12.svg' | relative_url }}" alt="Hình vẽ Bài T12/521: Tam giác ABC với hai đường tròn nội tiếp (I), (J) và sự đồng quy AH, DE, XY">
</figure>

**Lời giải.** Gọi $K = DE \cap XY$; $P, Q$ thứ tự là giao điểm thứ hai của $AD, AX$ với $(I), (J)$.
Dễ thấy $DEPF$ và $XYQZ$ là các tứ giác điều hòa. Do đó:
$$D(AXKH) = D(PDEF) = -1 = X(QXYZ) = X(ADKH).$$
Suy ra $A, K, H$ thẳng hàng, tức là $AH, DE, XY$ đồng quy.

*Nhận xét (Nguyễn Minh Hà):* Tuyên dương các bạn có lời giải tốt từ Bắc Ninh, Hà Nội, Thừa Thiên Huế và Lâm Đồng.

---

### Bài L1/521
*Hai điểm $A, B$ nằm trên cùng một đường thẳng đi qua nguồn âm $S$ và ở cùng một phía so với nguồn âm. Nguồn âm đẳng hướng, môi trường không hấp thụ âm. Biết $L_A = 50\text{ dB},\ L_B = 30\text{ dB}$ và $C$ nằm trên đoạn $AB$ sao cho $CB = 2CA$. Xác định mức cường độ âm tại $C$.*

**Lời giải.** Ta có:
$$L_A - L_B = 10\lg\frac{I_A}{I_B} = 10\lg\left(\frac{SB}{SA}\right)^2 = 20 \Rightarrow SB = 10SA.$$
Do $C$ nằm trên đoạn $AB$ và $CB = 2CA$ nên $SC = 4SA$. Khi đó:
$$L_A - L_C = 10\lg\left(\frac{SA}{SC}\right)^2 = 10\lg\left(\frac{1}{16}\right) \approx 12\text{ dB} \Rightarrow L_C = L_A - 12 = 38\text{ dB}.$$

*Nhận xét (Nguyễn Xuân Quang):* Tuyên dương các bạn giải đúng từ Thừa Thiên Huế và Đồng Tháp.

---

### Bài L2/521
*Cho đoạn mạch $R, L, C$ mắc nối tiếp với điện áp hiệu dụng $U$ không đổi. Ampe kế chỉ $2\text{ A}$. Nối tắt tụ $C$ thì ampe kế vẫn chỉ $2\text{ A}$; nối tắt cả $L$ và $C$ thì ampe kế chỉ $2{,}5\text{ A}$. Khi nối tắt cuộn cảm thuần $L$ thì ampe kế chỉ bao nhiêu?*

**Lời giải.**
- TH1: $\dfrac{U}{Z} = 2 \Rightarrow Z = \dfrac{U}{2}$.
- TH2 (nối tắt $C$): $\dfrac{U}{Z_{LR}} = 2 \Rightarrow Z_{LR} = Z \Rightarrow Z_C = 2Z_L$.
- TH3 (nối tắt $L, C$): $\dfrac{U}{R} = 2{,}5 \Rightarrow R = \dfrac{2U}{5}$. Từ $Z^2 = R^2 + Z_L^2 = \dfrac{U^2}{4}$ suy ra $Z_L = \dfrac{3R}{4} \Rightarrow Z_C = \dfrac{3R}{2}$.
- TH4 (nối tắt $L$, mạch còn $R, C$):
$$I_4 = \frac{U}{\sqrt{Z_C^2 + R^2}} = \frac{U}{\dfrac{\sqrt{13}}{2}R} = \frac{5}{\sqrt{13}}\text{ A}.$$

*Nhận xét (Đinh Thị Thái Quỳnh):* Chúc mừng các bạn có lời giải đúng từ Quảng Bình và Thừa Thiên Huế.
